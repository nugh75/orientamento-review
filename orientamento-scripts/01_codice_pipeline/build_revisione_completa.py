#!/usr/bin/env python3
"""
build_revisione_completa.py

Assembla il documento "Sintesi narrativa + Bibliografia APA" a partire dai dati
persistenti e lo rende in PDF con pandoc + xelatex.

Input:  05_analisi_e_sintesi/narrative.json
        05_analisi_e_sintesi/master_validated.json
Output: 06_report_finali/SINTESI_NARRATIVA_E_BIBLIOGRAFIA.md / .pdf

Nota: il rapporto esteso REVISIONE_INTEGRATA_DM328 contiene sezioni analitiche
(evidence map, matrice 13 aree, flusso efficacia internazionale) redatte a mano e
NON generate dai dataset di questo repo: quel corpo va aggiornato manualmente,
mentre l'Appendice bibliografica dei 449 riferimenti proviene da master_validated.json.
Richiede: pandoc con motore xelatex nel PATH.
"""
import json, html, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
D = ROOT / "05_analisi_e_sintesi"
OUT = ROOT / "06_report_finali"; OUT.mkdir(exist_ok=True)

def pick(stem):
    exact = D / f"{stem}.json"
    if exact.exists(): return exact
    cands = sorted(D.glob(f"{stem}*.json"))
    return cands[-1] if cands else None

ORDER = ["Modelli teorici e Life Design", "Costrutti psicologici della carriera",
    "Efficacia degli interventi", "Orientamento universitario, transizione e dropout",
    "Transizione scuola-lavoro ed employability", "Didattica orientativa e riforma italiana",
    "IA nell'orientamento", "Green, sostenibilità e decent work",
    "Equità, inclusione e popolazioni fragili", "Orientamento scolastico (generale)"]

def clean(s):
    for a, b in [("‐", "-"), ("‑", "-"), ("–", "-"), ("—", "---"), ("→", "->"),
                 ("↔", "<->"), ("’", "'"), ("“", '"'), ("”", '"')]:
        s = s.replace(a, b)
    return html.unescape(s)

def build_md():
    narr = json.load(pick("narrative").open())
    recs = json.load(pick("master_validated").open())
    M = ['% Orientamento scolastico e professionale: sintesi narrativa e bibliografia',
         '% Revisione della letteratura (2010-2026)', '% 23 luglio 2026', '',
         '\\newpage\n\n# Sintesi narrativa della letteratura\n',
         f'Questa sintesi integra i {len(recs)} studi validati (pertinenza >= 3/5), con attenzione ai '
         'lavori a pertinenza alta (>= 4). Le citazioni rimandano alla bibliografia APA in coda.\n']
    for i, th in enumerate(ORDER, 1):
        if th in narr:
            M.append(f"\n## {i}. {th}\n"); M.append(clean(narr[th]).strip() + "\n")
    M.append("\\newpage\n\n# Bibliografia completa degli studi validati (APA)\n")
    M.append(f"*Elenco alfabetico dei {len(recs)} studi (pertinenza >= 3/5). "
             "Fonti: OpenAlex, Crossref, ERIC, DOAJ.*\n")
    cur = None
    for r in recs:
        f = (r['sortkey'][:1] or '#').upper(); f = f if f.isalpha() else '#'
        if f != cur: cur = f; M.append(f"\n### {f}\n")
        M.append(clean(r['apa']) + "\n")
    md = OUT / "SINTESI_NARRATIVA_E_BIBLIOGRAFIA.md"
    md.write_text("\n".join(M), encoding="utf-8")
    return md

def render(md):
    pdf = md.with_suffix(".pdf")
    r = subprocess.run(["pandoc", str(md), "-o", str(pdf), "--pdf-engine=xelatex",
        "-V", "geometry:margin=2.3cm", "-V", "fontsize=11pt", "-V", "mainfont=Georgia",
        "-V", "colorlinks=true", "-V", "linkcolor=blue", "--toc", "--toc-depth=2"],
        capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stderr[-500:], file=sys.stderr); sys.exit("pandoc fallito")
    print("PDF:", pdf)

if __name__ == "__main__":
    render(build_md())
