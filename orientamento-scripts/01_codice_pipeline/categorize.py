#!/usr/bin/env python3
"""
Categorizza articoli per metodologia e temi usando un modello locale via Ollama
(scelto a runtime, sempre senza thinking).

Fase 1 — Discovery: campiona il 30% degli abstract e chiede al LLM di individuare
categorie emergenti di metodologia e argomento.

Fase 2 — Classificazione: assegna ogni articolo alle categorie scoperte.

Usage:
    .venv/bin/python scripts/download-articles/categorize.py results_checked.csv
    .venv/bin/python scripts/download-articles/categorize.py results_checked.csv --sample 0.3
    .venv/bin/python scripts/download-articles/categorize.py results_checked.csv --all
    .venv/bin/python scripts/download-articles/categorize.py results_checked.csv --model qwen3.5:9b

Di default classifica solo gli articoli pertinenti (relevance >= 2) e non doppioni;
`--all` classifica tutto. Salvataggio incrementale: rilanciare riprende da dove si era.

Output: CSV con colonne aggiuntive:
    methodology    — categorie metodologiche
    topics         — categorie tematiche
"""

import csv
import json
import random
import re
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ollama_utils

BATCH_SIZE = 15
SLEEP_BETWEEN = 0.3
MAX_CHUNK_CHARS = 60000   # discovery in un solo blocco quando possibile
DISCOVERY_CTX = 32768     # il default di Ollama (4096) troncherebbe il prompt
CLASSIFY_ATTEMPTS = 2
RANDOM_SEED = 42

OUTPUT_HEADER = [
    "engine", "query", "title", "authors", "type", "year", "doi",
    "journal", "oa_status", "oa_pdf_url", "citation_count",
    "relevance_score", "abstract", "keywords", "publisher",
    "relevance", "judgment", "is_duplicate", "duplicate_of", "issues",
    "methodology", "topics",
]


def extract_json_block(text):
    decoder = json.JSONDecoder()
    for opener in ('{', '['):
        for i, ch in enumerate(text):
            if ch == opener:
                try:
                    return decoder.raw_decode(text[i:])[0]
                except json.JSONDecodeError:
                    continue
    return None


# ---------------------------------------------------------------------------
# Fase 1 — Discovery delle categorie
# ---------------------------------------------------------------------------

DISCOVERY_PROMPT = """Analizza questi abstract di articoli accademici e individua categorie emergenti.

Per ogni abstract trovi: [ID] | TITOLO | ABSTRACT

Produci UNICAMENTE questo JSON (senza markdown, senza commenti):
{{
  "methodology": [
    {{"code": "M1", "label": "Nome categoria metodologica", "description": "Descrizione breve (cosa la caratterizza)"}}
  ],
  "topics": [
    {{"code": "T1", "label": "Nome categoria tematica", "description": "Descrizione breve (cosa include)"}}
  ]
}}

Regole:
- Methodology: massimo 15 categorie. Raggruppa per approccio (es. qualitativo-interviste, quantitativo-questionari, mixed-methods, review-narrativa, systematic-review, case-study, sperimentale, analisi-documentale, etc.)
- Topics: massimo 25 categorie. Raggruppa per tema (es. career-guidance-scuola, competenze-trasversali, formazione-docenti, transizione-scuola-lavoro, orientamento-universitario, IA-orientamento, green-jobs, dropout, inclusione, policy-istituzionale, etc.)
- Usa trattini invece di spazi nei code
- Labels in italiano
- Non duplicare le categorie già individuate: riusa la stessa label se il concetto è lo stesso

CATEGORIE GIÀ INDIVIDUATE NEI BLOCCHI PRECEDENTI:
{known}

ABSTRACT DA ANALIZZARE:
{abstracts}"""

DEFAULT_CATEGORIES = {
    "methodology": [
        {"code": "M1", "label": "Qualitativo", "description": "Interviste, focus group, osservazione"},
        {"code": "M2", "label": "Quantitativo", "description": "Questionari, survey, analisi statistiche"},
        {"code": "M3", "label": "Mixed-methods", "description": "Combinazione qualitativo e quantitativo"},
        {"code": "M4", "label": "Review", "description": "Literature review, systematic review, meta-analisi"},
        {"code": "M5", "label": "Teorico-concettuale", "description": "Articoli teorici, framework, modelli"},
        {"code": "M6", "label": "Case-study", "description": "Studio di caso singolo o multiplo"},
        {"code": "M7", "label": "Sperimentale", "description": "RCT, quasi-esperimenti, pre-post"},
        {"code": "M8", "label": "Analisi-documentale", "description": "Analisi di policy, curricoli, documenti"},
    ],
    "topics": [
        {"code": "T1", "label": "Orientamento-scolastico", "description": "Career guidance nella scuola secondaria"},
        {"code": "T2", "label": "Orientamento-universitario", "description": "Scelta e transizione universitaria"},
        {"code": "T3", "label": "Competenze-trasversali", "description": "Soft skills, 21st century skills"},
        {"code": "T4", "label": "Formazione-docenti", "description": "Teacher training per orientamento"},
        {"code": "T5", "label": "Transizione-lavoro", "description": "School-to-work, employability"},
        {"code": "T6", "label": "IA-orientamento", "description": "AI, chatbot, recommender per orientamento"},
        {"code": "T7", "label": "Green-jobs", "description": "Green skills, carriere sostenibili"},
        {"code": "T8", "label": "Dropout", "description": "Prevenzione abbandono scolastico"},
        {"code": "T9", "label": "Inclusione", "description": "BES, DSA, disabilità, equità"},
        {"code": "T10", "label": "Policy-normativa", "description": "Riforme, linee guida, DM 328"},
        {"code": "T11", "label": "Career-assessment", "description": "Strumenti di valutazione career-related"},
        {"code": "T12", "label": "Altro", "description": "Non classificabile nelle categorie sopra"},
    ],
}


CONSOLIDATE_PROMPT = """Queste categorie sono state individuate analizzando blocchi diversi dello stesso corpus, quindi alcune si sovrappongono o dicono la stessa cosa con parole diverse.

Unificale in un elenco finale, fondendo le categorie concettualmente equivalenti.

METHODOLOGY (max {max_meth}):
{methodology}

TOPICS (max {max_top}):
{topics}

Rispondi UNICAMENTE con questo JSON (senza markdown, senza commenti):
{{
  "methodology": [
    {{"label": "Nome categoria", "description": "Descrizione breve"}}
  ],
  "topics": [
    {{"label": "Nome categoria", "description": "Descrizione breve"}}
  ]
}}

Regole: labels in italiano, nessun doppione concettuale, non superare i massimi indicati."""

MAX_METHODOLOGY = 15
MAX_TOPICS = 25


def consolidate_categories(model, categories):
    """Fonde le categorie equivalenti emerse da chunk diversi."""
    prompt = CONSOLIDATE_PROMPT.format(
        max_meth=MAX_METHODOLOGY,
        max_top=MAX_TOPICS,
        methodology="\n".join(f"- {c['label']}: {c['description']}" for c in categories["methodology"]),
        topics="\n".join(f"- {c['label']}: {c['description']}" for c in categories["topics"]),
    )
    try:
        obj = extract_json_block(ollama_utils.generate(model, prompt, num_predict=2048, timeout=600, num_ctx=DISCOVERY_CTX))
    except Exception as e:
        print(f"  ERRORE consolidamento: {e!r}, tengo le categorie originali")
        return categories

    merged = {"methodology": [], "topics": []}
    for k, cap in (("methodology", MAX_METHODOLOGY), ("topics", MAX_TOPICS)):
        seen = set()
        for cat in (obj or {}).get(k) or []:
            if not isinstance(cat, dict):
                continue
            label = str(cat.get("label") or "").strip()
            if not label or re.fullmatch(r"[MT]\d+", label) or label.lower() in seen:
                continue
            seen.add(label.lower())
            merged[k].append({"code": "", "label": label,
                              "description": str(cat.get("description") or "")})
            if len(merged[k]) >= cap:
                break
        if not merged[k]:
            print(f"  Consolidamento fallito su {k}, tengo le categorie originali")
            return categories

    for k, prefix in (("methodology", "M"), ("topics", "T")):
        for i, cat in enumerate(merged[k], 1):
            cat["code"] = f"{prefix}{i}"

    print(f"  Consolidate: methodology {len(categories['methodology'])} -> {len(merged['methodology'])}, "
          f"topics {len(categories['topics'])} -> {len(merged['topics'])}")
    return merged


def format_known(categories):
    labels = [c["label"] for k in ("methodology", "topics") for c in categories[k]]
    return "; ".join(labels) if labels else "(nessuna: questo è il primo blocco)"


def discover_categories(model, articles, indices, sample_ratio=0.3):
    # Stratifica per query per garantire diversità
    by_query = {}
    for i in indices:
        q = articles[i].get("query", "?")
        by_query.setdefault(q, []).append(i)

    rng = random.Random(RANDOM_SEED)
    sampled = []
    for q, items in by_query.items():
        n = max(1, int(len(items) * sample_ratio))
        sampled.extend(rng.sample(items, n))
    rng.shuffle(sampled)

    print(f"Fase 1 — Campione: {len(sampled)}/{len(indices)} articoli ({sample_ratio*100:.0f}%)")

    chunks = []
    chunk = []
    chunk_len = 0
    max_chunk = MAX_CHUNK_CHARS

    for i in sampled:
        a = articles[i]
        title = (a.get("title") or "")[:150]
        abstract = (a.get("abstract") or "")[:400]
        line = f"[{i}] | {title} | {abstract}"
        if chunk_len + len(line) > max_chunk and chunk:
            chunks.append("\n".join(chunk))
            chunk = []
            chunk_len = 0
        chunk.append(line)
        chunk_len += len(line)
    if chunk:
        chunks.append("\n".join(chunk))

    print(f"  Inviati in {len(chunks)} chunk al LLM per discovery...")

    all_categories = {"methodology": [], "topics": []}
    seen_labels = {"methodology": set(), "topics": set()}

    for ci, chunk in enumerate(chunks):
        print(f"  Chunk {ci + 1}/{len(chunks)}...")
        sys.stdout.flush()
        prompt = DISCOVERY_PROMPT.format(abstracts=chunk, known=format_known(all_categories))
        try:
            response = ollama_utils.generate(model, prompt, num_predict=2048, timeout=600, num_ctx=DISCOVERY_CTX)
        except Exception as e:
            print(f"    ERRORE discovery: {e!r}")
            continue
        obj = extract_json_block(response)
        if isinstance(obj, dict):
            for k in ("methodology", "topics"):
                for cat in obj.get(k) or []:
                    if not isinstance(cat, dict):
                        continue
                    label = str(cat.get("label") or "").strip()
                    key = label.lower()
                    # Scarta le categorie senza label vera (es. label uguale al codice "M9")
                    if not label or re.fullmatch(r"[MT]\d+", label) or key in seen_labels[k]:
                        continue
                    seen_labels[k].add(key)
                    # I codici li riassegna lo script: chunk diversi riusano M1/T1
                    all_categories[k].append({
                        "code": "",
                        "label": label,
                        "description": str(cat.get("description") or ""),
                    })
        time.sleep(1)

    if not all_categories["methodology"] or not all_categories["topics"]:
        print("  ERRORE: discovery incompleta, uso categorie di default.")
        all_categories = DEFAULT_CATEGORIES
    else:
        for k, prefix in (("methodology", "M"), ("topics", "T")):
            for i, cat in enumerate(all_categories[k], 1):
                cat["code"] = f"{prefix}{i}"
        # Chunk diversi generano categorie equivalenti con nomi diversi: unificale
        if len(chunks) > 1:
            print("  Consolidamento categorie...")
            sys.stdout.flush()
            all_categories = consolidate_categories(model, all_categories)

    print(f"\n  Categorie scoperte:")
    print(f"    Methodology ({len(all_categories['methodology'])}):")
    for m in all_categories["methodology"]:
        print(f"      {m['code']}: {m['label']}")
    print(f"    Topics ({len(all_categories['topics'])}):")
    for t in all_categories["topics"]:
        print(f"      {t['code']}: {t['label']}")

    return all_categories


# ---------------------------------------------------------------------------
# Fase 2 — Classificazione
# ---------------------------------------------------------------------------

CLASSIFY_PROMPT = """Classifica questo articolo nelle categorie predefinite. Assegna 1+ codici per methodology e 1+ per topics.

CATEGORIE METHODOLOGY:
{methodology_cats}

CATEGORIE TOPICS:
{topic_cats}

ARTICOLO DA CLASSIFICARE:
Titolo: {title}
Abstract: {abstract}
Keywords: {keywords}

Rispondi SOLO con JSON:
{{"methodology": ["M1"], "topics": ["T3", "T7"]}}"""


def classify_articles(model, articles, categories, assigned, to_classify, save):
    methodology_cats = "\n".join(f"{c['code']}: {c['label']} — {c['description']}" for c in categories["methodology"])
    topic_cats = "\n".join(f"{c['code']}: {c['label']} — {c['description']}" for c in categories["topics"])
    valid = {
        "methodology": {c["code"] for c in categories["methodology"]},
        "topics": {c["code"] for c in categories["topics"]},
    }

    total = len(to_classify)
    print(f"\nFase 2 — Da classificare: {total}/{len(articles)}")

    for batch_start in range(0, total, BATCH_SIZE):
        batch = to_classify[batch_start:batch_start + BATCH_SIZE]
        for idx in batch:
            art = articles[idx]
            prompt = CLASSIFY_PROMPT.format(
                methodology_cats=methodology_cats,
                topic_cats=topic_cats,
                title=(art.get("title") or "")[:200],
                abstract=(art.get("abstract") or "")[:800],
                keywords=(art.get("keywords") or "")[:200],
            )
            result = None
            for attempt in range(CLASSIFY_ATTEMPTS):
                try:
                    response = ollama_utils.generate(model, prompt, num_predict=256)
                    obj = extract_json_block(response)
                except Exception as e:
                    print(f"  ERR ({idx}): {e!r}")
                    obj = None
                if isinstance(obj, dict):
                    # Scarta i codici inventati o presi dalla lista sbagliata
                    result = {
                        k: "; ".join(c for c in dict.fromkeys(
                            str(x).strip() for x in obj.get(k) or []) if c in valid[k])
                        for k in ("methodology", "topics")
                    }
                    if result["methodology"] and result["topics"]:
                        break
                if attempt < CLASSIFY_ATTEMPTS - 1:
                    time.sleep(SLEEP_BETWEEN)
            # "n/d" evita che un articolo irrisolvibile venga riprovato a ogni run
            assigned[idx] = {
                "methodology": (result or {}).get("methodology") or "n/d",
                "topics": (result or {}).get("topics") or "n/d",
            }
            time.sleep(SLEEP_BETWEEN)
        done = min(batch_start + BATCH_SIZE, total)
        print(f"  [{done}/{total}] classificati")
        sys.stdout.flush()
        save()

    return assigned


# ---------------------------------------------------------------------------
# main
# ---------------------------------------------------------------------------

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <results_checked.csv> [--sample 0.3] [--all] [--model NOME]")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    sample_ratio = 0.3
    classify_all = "--all" in sys.argv
    preselected = None
    for i, arg in enumerate(sys.argv):
        if arg == "--sample" and i + 1 < len(sys.argv):
            sample_ratio = float(sys.argv[i + 1])
        if arg == "--model" and i + 1 < len(sys.argv):
            preselected = sys.argv[i + 1]

    with open(input_path, newline="", encoding="utf-8") as f:
        articles = list(csv.DictReader(f))

    if not articles:
        print("CSV vuoto.")
        return

    print(f"Articoli totali: {len(articles)}")
    output_path = input_path.with_suffix(".categorized.csv")

    # Resume: riprende le categorie già assegnate (dall'input o da un run precedente)
    assigned = {}
    sources = [articles]
    if output_path.exists():
        with open(output_path, newline="", encoding="utf-8") as f:
            sources.append(list(csv.DictReader(f)))
    for rows in sources:
        for i, a in enumerate(rows):
            meth = (a.get("methodology") or "").strip()
            top = (a.get("topics") or "").strip()
            if meth and top and i < len(articles):
                assigned[i] = {"methodology": meth, "topics": top}
    if assigned:
        print(f"Ripresa: {len(assigned)} articoli già classificati")

    def is_eligible(i):
        if classify_all:
            return True
        a = articles[i]
        if (a.get("is_duplicate") or "").strip().lower() == "true":
            return False
        rel = (a.get("relevance") or "").strip()
        return rel.isdigit() and int(rel) >= 2

    eligible = [i for i in range(len(articles)) if is_eligible(i)]
    to_classify = [i for i in eligible if i not in assigned]

    if not classify_all:
        print(f"Selezionati (relevance >= 2, no doppioni): {len(eligible)}/{len(articles)}")

    def save():
        with open(output_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=OUTPUT_HEADER)
            writer.writeheader()
            for i, art in enumerate(articles):
                qr = assigned.get(i, {})
                row = dict(art)
                row["methodology"] = qr.get("methodology", art.get("methodology", ""))
                row["topics"] = qr.get("topics", art.get("topics", ""))
                writer.writerow({k: row.get(k, "") for k in OUTPUT_HEADER})

    # Le categorie scoperte vivono in un file a fianco: senza, i codici M*/T* nel
    # CSV sarebbero illeggibili, e ogni rilancio ne inventerebbe di nuovi
    categories_path = output_path.with_suffix(".categories.json")
    categories = None
    if categories_path.exists():
        try:
            categories = json.loads(categories_path.read_text(encoding="utf-8"))
            print(f"Categorie caricate da {categories_path.name} "
                  f"({len(categories['methodology'])} metodologie, {len(categories['topics'])} temi)")
        except Exception as e:
            print(f"ATTENZIONE: {categories_path.name} illeggibile ({e!r}), rifaccio la discovery")
            categories = None

    model = None
    if categories is None or to_classify:
        model = ollama_utils.choose_model(preselected)
        print(f"\nModello: {model}")

    if categories is None:
        categories = discover_categories(model, articles, eligible, sample_ratio)
        categories_path.write_text(
            json.dumps(categories, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"  Categorie salvate in {categories_path.name}")

    if to_classify:
        classify_articles(model, articles, categories, assigned, to_classify, save)
    else:
        print("Tutti già classificati.")
    save()

    # Report
    meth_counter = Counter()
    topic_counter = Counter()
    unresolved = 0
    for v in assigned.values():
        if v.get("methodology") == "n/d" and v.get("topics") == "n/d":
            unresolved += 1
        for m in (v.get("methodology") or "").split(";"):
            if m.strip() and m.strip() != "n/d":
                meth_counter[m.strip()] += 1
        for t in (v.get("topics") or "").split(";"):
            if t.strip() and t.strip() != "n/d":
                topic_counter[t.strip()] += 1

    print(f"\n{'='*60}")
    print(f"REPORT CATEGORIZZAZIONE")
    print(f"{'='*60}")
    print(f"\nMethodology ({len(meth_counter)} categorie):")
    for code, count in meth_counter.most_common():
        label = next((c["label"] for c in categories["methodology"] if c["code"] == code), code)
        print(f"  {code} {label:25s} : {count:4d}")
    print(f"\nTopics ({len(topic_counter)} categorie):")
    for code, count in topic_counter.most_common():
        label = next((c["label"] for c in categories["topics"] if c["code"] == code), code)
        print(f"  {code} {label:30s} : {count:4d}")
    print(f"\nNon classificati (n/d): {unresolved}")
    print(f"Output: {output_path}")
    print(f"{'='*60}")


if __name__ == "__main__":
    main()
