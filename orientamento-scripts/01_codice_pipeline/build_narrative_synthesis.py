#!/usr/bin/env python3
"""
build_narrative_synthesis.py

Raggruppa gli studi forti (pertinenza >= 4, con abstract) in 10 filoni tematici e
genera con DeepSeek una sintesi narrativa per tema, ancorata agli abstract.

Input:  05_analisi_e_sintesi/master_validated.json
Output: 05_analisi_e_sintesi/themes.json
        05_analisi_e_sintesi/narrative.json
Chiave DeepSeek letta dal .env principale (API_Key_DEEPSEECK).
"""
import re, json, time, sys, urllib.request
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "05_analisi_e_sintesi"

def pick(stem):
    exact = D / f"{stem}.json"
    if exact.exists(): return exact
    cands = sorted(D.glob(f"{stem}*.json"))
    return cands[-1] if cands else None

def load_key():
    for env in (ROOT.parent / ".env", ROOT / ".env"):
        if env.exists():
            for line in env.read_text().splitlines():
                if line.startswith("API_Key_DEEPSEECK"):
                    return line.split("=", 1)[1].strip()
    return ""

ORDER = ["Modelli teorici e Life Design", "Costrutti psicologici della carriera",
    "Efficacia degli interventi", "Orientamento universitario, transizione e dropout",
    "Transizione scuola-lavoro ed employability", "Didattica orientativa e riforma italiana",
    "IA nell'orientamento", "Green, sostenibilità e decent work",
    "Equità, inclusione e popolazioni fragili", "Orientamento scolastico (generale)"]

def theme(r):
    t = (r['title'] + ' ' + r['abstract'] + ' ' + str(r['topics'])).lower()
    if re.search(r'artificial intelligence|chatbot|\bai\b|recommender|machine learning|generativ|intelligenza artificiale', t): return ORDER[6]
    if re.search(r'green|sustainab|sostenibil|decent work|ecolog', t): return ORDER[7]
    if re.search(r'disabilit|inclusi|special needs|allofon|migrant|neet|equit|vulnerab|gender|women|girls', t): return ORDER[8]
    if re.search(r'life design|career construction|savickas|teorico|framework|modello|paradigm', t) and r['rel'] >= 4: return ORDER[0]
    if re.search(r'adaptab|self-efficacy|autoefficacia|indecision|decision-making|emotional intelligence|resilien|identity|adattabil', t): return ORDER[1]
    if re.search(r'dropout|dispersione|abbandono|university|universit|tertiary|college', t): return ORDER[3]
    if re.search(r'employab|school-to-work|transizione scuola-lavoro|pcto|alternanza|labour market|job placement|work-based', t): return ORDER[4]
    if re.search(r'didattica orientativa|competenze orientative|orientamento formativo|orientamento narrativo|autoregolazione|docente|tutor|linee guida|pnrr|orientamento attivo|riforma', t): return ORDER[5]
    if re.search(r'intervention|counseling|counselling|program|efficac|effect of|training path', t): return ORDER[2]
    return ORDER[9]

def surname(a):
    a = (a or '').split(';')[0].strip()
    if not a or a.lower() == 'nan': return "Autore"
    if ',' in a: return a.split(',')[0].strip()
    toks = a.split()
    return toks[-1] if toks else "Autore"

def deepseek(key, msgs):
    body = json.dumps({"model": "deepseek-chat", "messages": msgs, "temperature": 0.3, "max_tokens": 1400}).encode()
    for _ in range(4):
        try:
            req = urllib.request.Request("https://api.deepseek.com/chat/completions", data=body,
                headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.load(r)['choices'][0]['message']['content']
        except Exception as e:
            print("  retry", str(e)[:40], file=sys.stderr); time.sleep(6)
    return ""

SYS = ("Sei un ricercatore che scrive la sintesi narrativa di una systematic review in italiano accademico. "
    "Per il tema dato, scrivi 2-3 paragrafi (250-380 parole) che sintetizzano COSA DICONO e TROVANO gli studi: "
    "convergenze, tensioni, risultati chiave. Cita come (Cognome, anno) usando ESATTAMENTE il cognome e l'anno "
    "forniti tra parentesi quadre a inizio riga. Prosa scorrevole, niente elenchi, niente titoli. Non inventare risultati.")

def build():
    key = load_key()
    if not key: sys.exit("Chiave DeepSeek non trovata (API_Key_DEEPSEECK).")
    recs = json.load(pick("master_validated").open())
    by = defaultdict(list)
    for r in recs:
        if r['rel'] >= 4 and len(r['abstract']) > 120:
            by[theme(r)].append(r)
    json.dump(by, (D / "themes.json").open("w"), ensure_ascii=False)

    res = {}
    for th in ORDER:
        recs_t = sorted(by.get(th, []), key=lambda r: r['rel'], reverse=True)[:14]
        if not recs_t: continue
        lines = []
        for r in recs_t:
            ym = re.match(r'(\d{4})', str(r['year'])); yr = ym.group(1) if ym else 's.d.'
            lines.append(f"[{surname(r['authors'])}, {yr}] {r['title'][:120]}. ABSTRACT: {r['abstract'][:420]}")
        res[th] = deepseek(key, [{"role": "system", "content": SYS},
                                 {"role": "user", "content": f"TEMA: {th}\n\nSTUDI:\n" + "\n\n".join(lines)}]).strip()
        print("OK", th, file=sys.stderr); time.sleep(1)
    json.dump(res, (D / "narrative.json").open("w"), ensure_ascii=False)
    print("narrative.json:", len(res), "sintesi tematiche")

if __name__ == "__main__":
    build()
