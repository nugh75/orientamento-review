#!/usr/bin/env python3
"""
Valuta pertinenza, rileva doppioni e segnala problemi in un CSV di risultati
usando un modello locale via Ollama (scelto a runtime, sempre senza thinking).

Usage:
    .venv/bin/python scripts/download-articles/check_articles.py results.csv
    .venv/bin/python scripts/download-articles/check_articles.py results.csv --only-issues
    .venv/bin/python scripts/download-articles/check_articles.py results.csv --model qwen3.5:9b

Input:  CSV generato da download_articles.py
Output: CSV con colonne aggiuntive:
    relevance       — 1..5 (1=non pertinente, 5=molto pertinente)
    judgment        — spiegazione breve del modello
    is_duplicate    — true se doppione
    duplicate_of    — row index dell'articolo originale
    issues          — problemi rilevati (campi vuoti, abstract corto, metadata sospetti)

I doppioni non vengono rivalutati: ereditano relevance e judgment dall'originale.
"""

import csv
import json
import re
import sys
import time
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ollama_utils

RELEVANCE_PROMPT = """Valuta la pertinenza di questo articolo rispetto all'orientamento scolastico e professionale (career guidance, vocational guidance, career counseling, orientamento formativo, transizioni scuola-lavoro).
Pertinenti: career education, career development, competenze orientative, career assessment, career decision-making, career adaptability, didattica orientativa, green jobs+orientamento, AI+orientamento.
NON pertinenti: biologia, medicina clinica, ingegneria, fisica, chimica, food science (senza link esplicito all'orientamento).

T: {title}
A: {abstract}
Y: {year}
K: {keywords}

Scala di pertinenza:
1 = nessun legame con l'orientamento
2 = legame marginale o solo implicito
3 = legame chiaro ma non centrale nell'articolo
4 = l'orientamento è uno dei temi centrali
5 = l'orientamento è IL tema dell'articolo

Rispondi SOLO con JSON (no markdown, no commenti), con i campi in quest'ordine:
prima "j" (la motivazione), poi "r" (il punteggio che ne consegue).
{{"j":"<motivazione in italiano, max 40 parole>","r":1|2|3|4|5}}"""

BATCH_SIZE = 10
SLEEP_BETWEEN = 0.5
LLM_ATTEMPTS = 3

OUTPUT_HEADER = [
    "engine", "query", "title", "authors", "type", "year", "doi",
    "journal", "oa_status", "oa_pdf_url", "citation_count",
    "relevance_score", "abstract", "keywords", "publisher",
    "relevance", "judgment", "is_duplicate", "duplicate_of", "issues",
]


def parse_relevance(text):
    """Estrae (relevance, judgment) dalla risposta. None se non parsabile."""
    decoder = json.JSONDecoder()
    candidates = []
    try:
        candidates.append(json.loads(text))
    except (json.JSONDecodeError, ValueError):
        pass
    for i, ch in enumerate(text):
        if ch == '{':
            try:
                candidates.append(decoder.raw_decode(text[i:])[0])
            except (json.JSONDecodeError, ValueError):
                continue

    for obj in candidates:
        if not isinstance(obj, dict):
            continue
        rel = obj.get("relevance", obj.get("r"))
        if rel is None:
            continue
        try:
            rel = int(rel)
        except (ValueError, TypeError):
            continue
        if rel == 0:
            rel = 1  # alcuni modelli usano 0 per "non pertinente"
        if 1 <= rel <= 5:
            return rel, str(obj.get("judgment", obj.get("j", "")))
    return None


def evaluate(model, prompt):
    """Valuta un articolo, riprovando se il modello non risponde nel formato atteso."""
    last = "nessuna risposta"
    for attempt in range(LLM_ATTEMPTS):
        text = ollama_utils.generate(model, prompt, num_predict=256)
        if not text:
            last = "empty response"
        else:
            parsed = parse_relevance(text)
            if parsed:
                return {"relevance": parsed[0], "judgment": parsed[1]}
            last = f"parse error: {text[:100]}"
        if attempt < LLM_ATTEMPTS - 1:
            time.sleep(SLEEP_BETWEEN)
    return {"relevance": 0, "judgment": last}


def normalize_title(text):
    text = re.sub(r"[^\w\s]", " ", (text or "").lower())
    return re.sub(r"\s+", " ", text).strip()


def title_similarity(a, b):
    return SequenceMatcher(None, a, b).ratio()


def normalize_doi(doi):
    doi = (doi or "").strip().lower()
    # Il '+' regge anche i prefissi ripetuti prodotti dalle prime versioni dello script
    doi = re.sub(r"^(https?://(dx\.)?doi\.org/)+", "", doi)
    return doi if doi.startswith("10.") else ""


def detect_issues(row):
    issues = []
    title = (row.get("title") or "").strip()
    abstract = (row.get("abstract") or "").strip()
    authors = (row.get("authors") or "").strip()
    year = (row.get("year") or "").strip()
    doi = (row.get("doi") or "").strip()

    if not title:
        issues.append("titolo vuoto")
    if not authors:
        issues.append("autori mancanti")
    if not year:
        issues.append("anno mancante")
    if not abstract:
        issues.append("abstract assente")
    elif len(abstract) < 80:
        issues.append("abstract corto (<80 char)")
    if not doi:
        issues.append("DOI mancante")
    if year and not year.isdigit():
        issues.append(f"anno non numerico ({year})")
    if title and len(title.split()) < 3:
        issues.append("titolo troppo corto")
    if title and re.search(r"editorial|erratum|corrigendum|book review|obituary", title, re.IGNORECASE):
        issues.append("probabile editoriale/errata/recensione")
    if title and title.upper() == title and len(title) >= 10:
        issues.append("titolo tutto maiuscole")

    return "; ".join(issues)


def find_duplicates(articles, threshold=0.82):
    """Doppioni per DOI identico o titolo simile. Blocking sui token lunghi
    per evitare il confronto O(n²) di tutte le coppie."""
    dup_map = {}
    by_doi = {}
    index = {}
    norms = [normalize_title(a.get("title", "")) for a in articles]

    for i, article in enumerate(articles):
        doi = normalize_doi(article.get("doi"))
        if doi:
            if doi in by_doi:
                dup_map[i] = by_doi[doi]
                continue
            by_doi[doi] = i

        norm = norms[i]
        if not norm:
            continue
        tokens = sorted({w for w in norm.split() if len(w) > 4}, key=len, reverse=True)[:3]
        if not tokens:
            tokens = [norm[:8]]

        candidates = set()
        for tok in tokens:
            candidates.update(index.get(tok, ()))
        for j in sorted(candidates):
            if title_similarity(norm, norms[j]) >= threshold:
                dup_map[i] = j
                break
        else:
            for tok in tokens:
                index.setdefault(tok, []).append(i)

    return dup_map


def duplicate_root(i, dup_map):
    """Un doppione può puntare a un altro doppione: risale all'originale valutato.
    dup_map[i] < i sempre, quindi la catena termina."""
    while i in dup_map:
        i = dup_map[i]
    return i


def write_output(output_path, articles, qwen_results, dup_map, issues_cache):
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_HEADER)
        writer.writeheader()
        for i, art in enumerate(articles):
            src = duplicate_root(i, dup_map)
            qr = qwen_results.get(src, {})
            row = dict(art)
            row["relevance"] = qr.get("relevance", "")
            row["judgment"] = qr.get("judgment", "")
            row["is_duplicate"] = "true" if i in dup_map else "false"
            row["duplicate_of"] = str(dup_map[i]) if i in dup_map else ""
            row["issues"] = issues_cache[i]
            writer.writerow({k: row.get(k, "") for k in OUTPUT_HEADER})


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <results.csv> [--only-issues] [--model NOME]")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    only_issues = "--only-issues" in sys.argv
    preselected = None
    if "--model" in sys.argv:
        i = sys.argv.index("--model")
        if i + 1 < len(sys.argv):
            preselected = sys.argv[i + 1]
    output_path = input_path.with_suffix(".checked.csv")

    with open(input_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        articles = list(reader)

    if not articles:
        print("CSV vuoto.")
        return

    total = len(articles)

    # Resume: carica valutazioni già fatte (salta quelle con errori)
    qwen_results = {}
    if output_path.exists():
        with open(output_path, newline="", encoding="utf-8") as f:
            checked_reader = csv.DictReader(f)
            for i, row in enumerate(checked_reader):
                rel = (row.get("relevance") or "").strip()
                jud = (row.get("judgment") or "").strip()
                if row.get("is_duplicate") == "true":
                    continue  # i doppioni ereditano dall'originale
                if rel and jud:
                    try:
                        rv = int(rel)
                    except ValueError:
                        continue
                    # Rivaluta se relevance fuori scala o judgment con errori
                    if not 1 <= rv <= 5:
                        continue
                    if any(x in jud.lower() for x in ("empty response", "parse error", "error:")):
                        continue
                    qwen_results[i] = {"relevance": rv, "judgment": jud}

    already_done = len(qwen_results)
    if already_done:
        print(f"Ripresa: {already_done}/{total} già valutati")

    dup_map = find_duplicates(articles)
    dup_count = len(dup_map)
    print(f"Doppioni trovati (DOI + titolo, threshold 0.82): {dup_count}")

    issues_cache = [detect_issues(a) for a in articles]

    # I doppioni non si rivalutano: ereditano dall'originale
    missing = [(i, a) for i, a in enumerate(articles)
               if i not in qwen_results and i not in dup_map]

    if only_issues:
        missing = [(i, a) for i, a in missing if issues_cache[i]]

    to_do = len(missing)
    if to_do == 0:
        print("Tutti già valutati.")
        write_output(output_path, articles, qwen_results, dup_map, issues_cache)
    else:
        model = ollama_utils.choose_model(preselected)
        print(f"\nModello: {model}")
        print(f"Da valutare: {to_do} (esclusi {dup_count} doppioni)")

        for batch_start in range(0, len(missing), BATCH_SIZE):
            batch = missing[batch_start:batch_start + BATCH_SIZE]
            for idx, art in batch:
                prompt = RELEVANCE_PROMPT.format(
                    title=art.get("title", ""),
                    abstract=(art.get("abstract") or "")[:1500],
                    year=art.get("year", ""),
                    keywords=art.get("keywords", ""),
                )
                try:
                    qwen_results[idx] = evaluate(model, prompt)
                except Exception as e:
                    print(f"  ERRORE ({idx}/{total}): {e!r}")
                    sys.stdout.flush()
                    qwen_results[idx] = {"relevance": 0, "judgment": f"error: {e!r}"}
                time.sleep(SLEEP_BETWEEN)
            done = min(batch_start + BATCH_SIZE, len(missing))
            print(f"  [{already_done + done}/{total}] valutati")
            sys.stdout.flush()

            # Salva incrementale ogni batch
            write_output(output_path, articles, qwen_results, dup_map, issues_cache)

    # Report
    evaluated = sum(1 for v in qwen_results.values() if 1 <= v.get("relevance", 0) <= 5)
    failed = len(qwen_results) - evaluated
    relevant = sum(1 for v in qwen_results.values() if v.get("relevance", 0) >= 3)
    very_relevant = sum(1 for v in qwen_results.values() if v.get("relevance", 0) >= 4)
    issues_found = sum(1 for x in issues_cache if x)
    avg_rel = sum(v.get("relevance", 0) for v in qwen_results.values()) / max(evaluated, 1)

    print(f"\n{'='*60}")
    print(f"REPORT CONTROLLO ARTICOLI")
    print(f"{'='*60}")
    print(f"Articoli totali       : {total}")
    print(f"Valutati              : {evaluated}")
    print(f"Falliti               : {failed}")
    print(f"Pertinenti (>=3/5)    : {relevant} ({relevant*100//max(total,1)}%)")
    print(f"Molto pertinenti (>=4): {very_relevant} ({very_relevant*100//max(total,1)}%)")
    print(f"Relevance media       : {avg_rel:.1f}/5")
    print(f"Doppioni              : {dup_count}")
    print(f"Con problemi          : {issues_found} ({issues_found*100//max(total,1)}%)")
    print(f"Output                : {output_path}")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
