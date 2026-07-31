#!/usr/bin/env python3
"""
build_master_validated.py

Assembla il set unificato dei studi validati (pertinenza >= 3) da tutti i dataset
del corpus principale + i contributi DOAJ delle societa pedagogiche, deduplica per
titolo e precalcola la citazione APA di ciascun record.

Input:
  03_risultati_ricerche/results_queries_*.checked.categorized_*.csv
  04_ricerca_societa_pedagogiche/doaj_relevant.json
Output:
  05_analisi_e_sintesi/master_validated.json   (lista ordinata alfabeticamente, con campo 'apa')
"""
import re, json, html
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "03_risultati_ricerche"
DOAJ_DIR = ROOT / "04_ricerca_societa_pedagogiche"
OUT = ROOT / "05_analisi_e_sintesi"; OUT.mkdir(exist_ok=True)

def pick(folder, stem):
    """Ritorna il file <stem>.json se esiste, altrimenti il piu recente <stem>*.json (snapshot datati)."""
    exact = folder / f"{stem}.json"
    if exact.exists(): return exact
    cands = sorted(folder.glob(f"{stem}*.json"))
    return cands[-1] if cands else None

PART = {'di', 'da', 'de', 'del', 'della', 'dei', 'degli', 'la', 'le', 'lo', 'van', 'von',
        'der', 'den', 'ten', 'ter', 'dos', 'das', 'do', "d'", 'st', 'san'}

def norm(t):
    return re.sub(r'[^a-z0-9]', '', str(t).lower())[:55]

def initials(given):
    return ' '.join(g[0].upper() + '.' for g in re.split(r'[\s\.]+', given) if g and g[0].isalpha())

def one_author(p):
    p = p.strip().strip(',')
    if not p: return ""
    if ',' in p:                                   # "Cognome, Nome" (ERIC/OpenAlex-IT)
        sur, _, giv = p.partition(',')
        ii = initials(giv.strip())
        return f"{sur.strip()}, {ii}".rstrip(', ') if ii else sur.strip()
    toks = p.split()                               # "Nome Cognome"
    if len(toks) == 1: return toks[0]
    sur, i = [toks[-1]], len(toks) - 2
    while i >= 1 and toks[i].lower().strip('.') in PART:
        sur.insert(0, toks[i]); i -= 1
    ii = initials(' '.join(toks[:i + 1]))
    return f"{' '.join(sur)}, {ii}".rstrip(', ') if ii else ' '.join(sur)

def apa_authors(a):
    a = (a or '').strip()
    if not a or a.lower() == 'nan': return ""
    out = [one_author(p) for p in re.split(r';', a) if one_author(p)]
    if not out: return ""
    if len(out) == 1: return out[0]
    return ", ".join(out[:-1]) + ", & " + out[-1]

def clean_doi(d):
    d = (d or '').strip()
    if d.startswith('http'): return d
    if d.startswith('ISBN') or d.lower() == 'nan': return ""
    if d.startswith('10.'): return "https://doi.org/" + d
    return ""

def apa(r):
    au = apa_authors(r['authors'])
    ym = re.match(r'(\d{4})', str(r['year'])); yr = ym.group(1) if ym else "s.d."
    title = str(r['title']).strip().rstrip('.'); jr = str(r['journal']).strip()
    s = f"{au} ({yr}). {title}." if au else f"{title}. ({yr})."
    if jr and jr.lower() != 'nan': s += f" *{jr}*."
    doi = clean_doi(r['doi'])
    if doi: s += f" {doi}"
    return html.unescape(re.sub(r'\s+', ' ', s).strip())

def build():
    frames = []
    for f in RES.glob("results_queries_*.checked.categorized_*.csv"):
        d = pd.read_csv(f); d = d[~d['is_duplicate']]
        frames.append(d)
    alld = pd.concat(frames, ignore_index=True)
    alld['rel'] = pd.to_numeric(alld['relevance'], errors='coerce').fillna(0)
    val = alld[alld['rel'] >= 3].copy()
    val['tkey'] = val['title'].fillna('').map(norm)
    val = val.drop_duplicates('tkey')

    recs = [{"title": str(r['title']), "authors": str(r.get('authors', '')), "year": str(r.get('year', '')),
             "journal": str(r.get('journal', '')), "doi": str(r.get('doi', '')),
             "abstract": str(r.get('abstract', '')), "rel": int(r['rel']),
             "methodology": str(r.get('methodology', '')), "topics": str(r.get('topics', '')), "src": "corpus"}
            for _, r in val.iterrows()]

    existk = set(val['tkey'])
    doaj_file = pick(DOAJ_DIR, "doaj_relevant")
    if doaj_file:
        for r in json.load(doaj_file.open()):
            k = norm(r['title'])
            if k in existk: continue
            existk.add(k)
            recs.append({"title": r['title'], "authors": r['authors'], "year": str(r['year']),
                         "journal": r['journal'], "doi": r['doi'], "abstract": r.get('abstract', ''),
                         "rel": int(r['r']), "methodology": r.get('m', ''), "topics": r.get('t', ''), "src": "doaj"})

    for r in recs:
        r['apa'] = apa(r)
        m = re.match(r'([^,\.(]+)', r['apa']); r['sortkey'] = (m.group(1) if m else r['apa']).strip().lower()
    recs.sort(key=lambda x: (x['sortkey'], str(x['year'])))
    json.dump(recs, (OUT / "master_validated.json").open("w"), ensure_ascii=False)
    print("master_validated.json:", len(recs), "studi validati (>=3)")

if __name__ == "__main__":
    build()
