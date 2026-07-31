#!/usr/bin/env python3
"""
Ricerca mirata su Google Scholar per un singolo autore, a basso volume.

NON fa parte della pipeline batch: Google Scholar non ha API ufficiale e blocca
lo scraping (CAPTCHA) dopo poche richieste. Usare per approfondire un autore
specifico, non per le decine di query dell'osservatorio.

Richiede il pacchetto `scholarly`:
    .venv/bin/pip install scholarly

Usage:
    .venv/bin/python scripts/download-articles/scholar_author.py "Massimo Margottini"
    .venv/bin/python scripts/download-articles/scholar_author.py "Margottini" --max 40 --append

Output: un CSV con lo stesso schema della pipeline (colonne mancanti vuote), così
i record possono essere concatenati e ripassati a check_articles.py / categorize.py.
"""

import csv
import sys
import time
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent

OUTPUT_HEADER = [
    "engine", "query", "title", "authors", "type", "year", "doi",
    "journal", "oa_status", "oa_pdf_url", "citation_count",
    "relevance_score", "abstract", "keywords", "publisher",
]


def main():
    if len(sys.argv) < 2 or sys.argv[1].startswith("--"):
        print(f'Usage: {sys.argv[0]} "Nome Autore" [--max N] [--output file.csv] [--append]')
        sys.exit(1)

    author_query = sys.argv[1]
    max_results = 30
    append = "--append" in sys.argv
    output_path = SCRIPT_DIR / f"results_scholar_{author_query.lower().replace(' ', '_')}.csv"
    for i, arg in enumerate(sys.argv):
        if arg == "--max" and i + 1 < len(sys.argv):
            max_results = int(sys.argv[i + 1])
        if arg == "--output" and i + 1 < len(sys.argv):
            output_path = Path(sys.argv[i + 1])

    try:
        from scholarly import scholarly
    except ImportError:
        print("Manca il pacchetto 'scholarly'. Installa con:")
        print("    .venv/bin/pip install scholarly")
        sys.exit(1)

    print(f"Ricerca Google Scholar: '{author_query}' (max {max_results})")
    print("ATTENZIONE: Scholar può bloccare dopo poche richieste. Volume basso consigliato.")

    results = []
    try:
        search = scholarly.search_pubs(author_query)
        for i, pub in enumerate(search):
            if i >= max_results:
                break
            bib = pub.get("bib", {})
            authors = bib.get("author", "")
            if isinstance(authors, list):
                authors = "; ".join(authors)
            else:
                authors = str(authors).replace(" and ", "; ")

            results.append({
                "engine": "scholar",
                "query": author_query,
                "title": bib.get("title", ""),
                "authors": authors,
                "type": bib.get("ENTRYTYPE", ""),
                "year": str(bib.get("pub_year", "")),
                "doi": pub.get("pub_url", ""),
                "journal": bib.get("venue", "") or bib.get("journal", ""),
                "oa_status": "",
                "oa_pdf_url": pub.get("eprint_url", ""),
                "citation_count": str(pub.get("num_citations", "")),
                "relevance_score": "",
                "abstract": bib.get("abstract", ""),
                "keywords": "",
                "publisher": bib.get("publisher", ""),
            })
            print(f"  [{i + 1}] {bib.get('title', '')[:70]}")
            time.sleep(2)  # cortesia: rallenta le richieste
    except Exception as e:
        print(f"Interrotto ({e!r}). Salvo i {len(results)} record già ottenuti.")

    if not results:
        print("Nessun risultato (possibile blocco di Scholar).")
        return

    mode = "a" if append and output_path.exists() else "w"
    with open(output_path, mode, newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_HEADER)
        if mode == "w":
            writer.writeheader()
        for r in results:
            writer.writerow({k: r.get(k, "") for k in OUTPUT_HEADER})

    print(f"\n{len(results)} record salvati in {output_path}")
    print("Poi:  .venv/bin/python scripts/download-articles/check_articles.py " + str(output_path))


if __name__ == "__main__":
    main()
