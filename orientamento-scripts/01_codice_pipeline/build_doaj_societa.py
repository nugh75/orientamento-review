#!/usr/bin/env python3
"""
build_doaj_societa.py

Canale dedicato alle riviste delle societa pedagogiche italiane, costruito quando
il catalogo SBN (SRU) risulta dismesso e Ollama non ha modelli disponibili.

Pipeline:
  1. Harvest DOAJ per temi e autori          -> doaj_harvest.csv
  2. Filtro riviste-italiane + match d'autore -> doaj_filtered.json
  3. Screening/categorizzazione con DeepSeek   -> doaj_screened.json / doaj_relevant.json
  4. Tabella finale dei contributi pertinenti  -> contributi_societa_pedagogiche.csv

La chiave DeepSeek viene letta dal .env principale del progetto (API_Key_DEEPSEECK).
Output scritti in 04_ricerca_societa_pedagogiche/.
"""
import os, re, csv, json, time, sys, urllib.request, urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]          # orientamento-scripts/
OUT = ROOT / "04_ricerca_societa_pedagogiche"
OUT.mkdir(exist_ok=True)
UA = {"User-Agent": "ai4educ/1.0 (mailto:daniele.dragoni@gmail.com)"}

def load_deepseek_key():
    for env in (ROOT.parent / ".env", ROOT / ".env"):
        if env.exists():
            for line in env.read_text().splitlines():
                if line.startswith("API_Key_DEEPSEECK"):
                    return line.split("=", 1)[1].strip()
    return os.environ.get("DEEPSEEK_API_KEY", "")

# --- 1. DOAJ harvest ---------------------------------------------------------
def doaj(q, page=1, ps=100):
    url = f"https://doaj.org/api/v2/search/articles/{urllib.parse.quote(q)}?" + \
          urllib.parse.urlencode({"pageSize": ps, "page": page})
    for _ in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code in (429, 503): time.sleep(6); continue
            return {"results": [], "total": 0}
        except Exception:
            time.sleep(3)
    return {"results": [], "total": 0}

QUERIES = [
    'title:orientamento', 'bibjson.keywords:orientamento',
    'title:"didattica orientativa"', 'title:"competenze orientative"',
    'title:"orientamento formativo"', 'title:"orientamento scolastico"', 'title:"orientamento narrativo"',
    'title:"career guidance"', 'title:"career adaptability"', 'title:"life design"', 'title:"decent work"',
    'title:"vocational guidance"', 'title:"career counseling"', 'title:"bilancio di competenze"',
    'title:"docente tutor"', 'title:"orientamento attivo"', 'title:"transizione scuola"', 'title:employability',
    'bibjson.author.name:Margottini', 'bibjson.author.name:Pellerey', 'bibjson.author.name:"Di Fabio"',
    'bibjson.author.name:Soresi', 'bibjson.author.name:Nota orientamento', 'bibjson.author.name:Boffo',
    'bibjson.author.name:Batini', 'bibjson.author.name:"Da Re"', 'bibjson.author.name:Grimaldi orientamento',
]

def harvest():
    seen, rows = {}, []
    for q in QUERIES:
        for page in (1, 2):
            d = doaj(q, page)
            res = d.get("results", [])
            if not res: break
            for it in res:
                b = it['bibjson']
                doi = next((i.get('id', '') for i in b.get('identifier', []) if i.get('type') == 'doi'), "")
                title = (b.get('title') or '').strip()
                key = (doi or title[:60]).lower()
                if not title or key in seen: continue
                seen[key] = 1
                rows.append({
                    "query": q, "title": title,
                    "authors": "; ".join(a.get('name', '') for a in b.get('author', [])),
                    "year": b.get('year', ''), "journal": b.get('journal', {}).get('title', ''),
                    "doi": doi, "abstract": (b.get('abstract') or '').replace("\n", " ")[:1500],
                    "keywords": "; ".join(b.get('keywords', [])),
                })
            if len(res) < 100: break
            time.sleep(0.4)
        print(f"  {q[:40]:40s} cum={len(rows)}", file=sys.stderr)
        time.sleep(0.4)
    with (OUT / "doaj_harvest.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
    print("DOAJ record grezzi:", len(rows))
    return rows

# --- 2. Filtro ---------------------------------------------------------------
ITA_J = re.compile(r'form@?re|formare|educational, cultural and psychological|formazione & insegnamento|'
    r'formazione e insegnamento|excellence and innovation|ricerche di pedagogia|\bmetis\b|mondi educativi|'
    r'educational reflective|iul research|m@gm@|q-times|nuova secondaria|lifelong lifewide|studium educationis|'
    r'education sciences & society|encyclopaideia|pedagogia oggi|annali online|cqia|italian journal of educational|'
    r'civitas educationis|research on education and media|scuola democratica', re.I)
AUTHORS = re.compile(r'margottini|pellerey|di fabio|soresi|\bnota\b|ginevra|santilli|boffo|batini|\bda re\b|'
    r'grimaldi|domenici|nirchi', re.I)
ORIENT = re.compile(r'orientament|career|vocational|life design|decent work|employab|didattica orientativa|'
    r'competenze orientative|transizione scuola|bilancio di competenze|counseling|counselling|dispersione|dropout', re.I)

def filter_rows(rows):
    keep = []
    for r in rows:
        blob = r['title'] + ' ' + r['abstract'] + ' ' + r['keywords']
        is_ita = bool(ITA_J.search(r['journal'] or ''))
        is_auth = bool(AUTHORS.search(r['authors']))
        if (is_ita and ORIENT.search(blob)) or (is_auth and ORIENT.search(blob)):
            keep.append(r)
    json.dump(keep, (OUT / "doaj_filtered.json").open("w"), ensure_ascii=False)
    print("Filtrati:", len(keep))
    return keep

# --- 3. DeepSeek screening ---------------------------------------------------
SYS = ("Sei un revisore per una systematic review sull'orientamento scolastico e professionale "
    "(career guidance, orientamento formativo, didattica orientativa, transizioni scuola-lavoro, Life Design, "
    "career adaptability). Per ogni articolo assegna: relevance 1-5 (1=nessun legame; 5=l'orientamento E' il tema); "
    "method tra [qualitativo, quantitativo, mixed, review, teorico, case-study, sperimentale]; "
    "topic tra [orientamento-scolastico, orientamento-universitario, competenze-trasversali, formazione-docenti, "
    "transizione-lavoro, IA-orientamento, dropout, inclusione, career-assessment, policy, altro]. "
    "Rispondi SOLO con array JSON, un oggetto per articolo con campi: i (indice), r (int), m, t.")

def deepseek(key, msgs):
    body = json.dumps({"model": "deepseek-chat", "messages": msgs, "temperature": 0, "max_tokens": 1500}).encode()
    for _ in range(4):
        try:
            req = urllib.request.Request("https://api.deepseek.com/chat/completions", data=body,
                headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)['choices'][0]['message']['content']
        except Exception:
            time.sleep(5)
    return ""

def screen(key, recs, batch=8):
    out = {}
    for s in range(0, len(recs), batch):
        chunk = recs[s:s + batch]
        lines = [f"[{s+k}] T:{r['title'][:160]} | A:{r['authors'][:60]} | Y:{r['year']} | "
                 f"J:{r['journal'][:40]} | ABS:{r['abstract'][:300]}" for k, r in enumerate(chunk)]
        txt = deepseek(key, [{"role": "system", "content": SYS},
                             {"role": "user", "content": "Articoli:\n" + "\n".join(lines)}]).strip().strip("`")
        if txt.startswith("json"): txt = txt[4:]
        try:
            arr = json.loads(txt[txt.find("["):txt.rfind("]") + 1])
            for o in arr: out[int(o["i"])] = {"r": o.get("r"), "m": o.get("m"), "t": o.get("t")}
        except Exception as e:
            print("parse err batch", s, str(e)[:60], file=sys.stderr)
        print(f"  screened {min(s+batch, len(recs))}/{len(recs)}", file=sys.stderr)
        time.sleep(1)
    for i, r in enumerate(recs):
        r.update(out.get(i, {"r": 0, "m": "", "t": ""}))
    json.dump(recs, (OUT / "doaj_screened.json").open("w"), ensure_ascii=False)
    ok = [r for r in recs if (r.get("r") or 0) >= 3]
    json.dump(ok, (OUT / "doaj_relevant.json").open("w"), ensure_ascii=False)
    print("Pertinenti (>=3):", len(ok))
    return ok

def export(ok):
    ok.sort(key=lambda x: (str(x['year']), x['r']), reverse=True)
    with (OUT / "contributi_societa_pedagogiche.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["anno", "relevance", "metodo", "topic", "titolo", "autori", "rivista", "doi"])
        for r in ok:
            w.writerow([r['year'], r['r'], r['m'], r['t'], r['title'], r['authors'], r['journal'], r['doi']])
    print("contributi_societa_pedagogiche.csv:", len(ok))

if __name__ == "__main__":
    key = load_deepseek_key()
    if not key:
        sys.exit("Chiave DeepSeek non trovata in .env (API_Key_DEEPSEECK).")
    rows = harvest()
    keep = filter_rows(rows)
    ok = screen(key, keep)
    export(ok)
