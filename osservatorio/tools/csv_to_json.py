#!/usr/bin/env python3
"""Converte un CSV bibliografico nel JSON usato dal frontend.

Colonne richieste: anno,titolo,autori,tipologia,fonte,aree,doi
Esempio aree: "1 2" oppure "3".
"""
import csv, json, sys
from pathlib import Path

if len(sys.argv) != 3:
    raise SystemExit("Uso: python3 csv_to_json.py bibliografia.csv bibliografia.json")
src, dst = map(Path, sys.argv[1:])
records=[]
with src.open(encoding='utf-8-sig', newline='') as f:
    for i,row in enumerate(csv.DictReader(f),1):
        doi=(row.get('doi') or '').strip()
        records.append({
            'id': i,
            'year': int(row['anno']),
            'title': row['titolo'].strip(),
            'authors': row['autori'].strip(),
            'type': row['tipologia'].strip(),
            'source': row['fonte'].strip(),
            'areas': row['aree'].replace(',', ' ').split(),
            'doi': doi,
            'url': f'https://doi.org/{doi}' if doi else ''
        })
dst.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding='utf-8')
print(f"Scritti {len(records)} record in {dst}")
