#!/usr/bin/env python3
"""
Genera il rapporto finale in Markdown della ricerca bibliografica.

Usage:
    .venv/bin/python scripts/download-articles/report.py results.checked.categorized.csv
    .venv/bin/python scripts/download-articles/report.py <csv> --queries queries_osservatorio.csv
    .venv/bin/python scripts/download-articles/report.py <csv> --output report.md --model qwen3.5:9b

Funziona su qualsiasi output della pipeline: le sezioni relative alle fasi
mancanti (check AI, categorizzazione) vengono semplicemente omesse.
"""

import csv
import datetime
import json
import re
import sys
from collections import Counter
from pathlib import Path

MAX_LIST = 25       # righe massime negli elenchi lunghi
PERTINENT_MIN = 3   # soglia di pertinenza per classifiche e bibliografia


def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def pct(n, total):
    return f"{n * 100 / total:.1f}%" if total else "0.0%"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |",
           "|" + "|".join(["---"] * len(header)) + "|"]
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    return "\n".join(out)


def counter_table(counter, label, total, limit=None):
    items = counter.most_common(limit)
    rows = [(k or "(vuoto)", v, pct(v, total)) for k, v in items]
    return table([label, "N", "%"], rows)


def esc(text, limit=90):
    text = (text or "").replace("|", "\\|").replace("\n", " ").strip()
    return text[:limit] + ("…" if len(text) > limit else "")


def initials(given):
    """'Maria Chiara' -> 'M. C.'"""
    parts = [p for p in re.split(r"[\s.]+", given or "") if p]
    return " ".join(f"{p[0].upper()}." for p in parts)


def apa_author(name):
    """Normalizza un autore in stile APA. Accetta 'Rossi, Mario' e 'Mario Rossi'."""
    name = (name or "").strip()
    if not name:
        return ""
    if "," in name:  # Crossref: 'Famiglia, Nome'
        family, _, given = name.partition(",")
        return f"{family.strip()}, {initials(given)}".strip().rstrip(",")
    parts = name.split()
    if len(parts) == 1:  # istituzioni o nomi singoli
        return parts[0]
    return f"{parts[-1]}, {initials(' '.join(parts[:-1]))}"


def apa_authors(raw):
    """Lista autori in stile APA 7: fino a 20 nomi, poi '…' e l'ultimo."""
    names = [apa_author(n) for n in (raw or "").split(";") if n.strip()]
    names = [n for n in names if n]
    if not names:
        return "[Autore non disponibile]"
    if len(names) == 1:
        return names[0]
    if len(names) > 20:
        return ", ".join(names[:19]) + ", … " + names[-1]
    return ", ".join(names[:-1]) + ", & " + names[-1]


def apa_reference(row):
    """Riferimento APA 7 con i campi disponibili (mancano sempre volume/fascicolo/pagine)."""
    authors = apa_authors(row.get("authors"))
    year = (row.get("year") or "").strip() or "s.d."
    title = (row.get("title") or "[Titolo non disponibile]").strip().rstrip(".")
    ref = f"{authors} ({year}). {title}."
    journal = (row.get("journal") or "").strip()
    if journal:
        ref += f" *{journal}*."
    doi = (row.get("doi") or "").strip()
    if doi:
        ref += f" {doi}"
    return ref.replace("|", "\\|").replace("\n", " ")


IT_ENGINES = {"sbn"}
IT_MARKERS = re.compile(
    r"\b(itali[ae]|italian[oaie]|scuola secondaria|liceo|MIUR|INVALSI|PCTO|"
    r"DM ?328|alternanza scuola.?lavoro|indire|istruzione tecnica|IeFP)\b",
    re.IGNORECASE)


def is_italy_related(row):
    """Articolo riferito al contesto italiano: motore italiano, oppure marcatori
    espliciti in titolo/abstract/rivista/query."""
    if (row.get("engine") or "") in IT_ENGINES:
        return True
    blob = " ".join(str(row.get(k) or "") for k in ("title", "abstract", "journal", "query"))
    return bool(IT_MARKERS.search(blob))


def surname_key(name):
    """Chiave per raggruppare gli autori: cognome minuscolo senza accenti grezzi."""
    name = (name or "").strip()
    if not name:
        return ""
    surname = name.split(",")[0] if "," in name else name.split()[-1]
    return re.sub(r"\s+", " ", surname.lower()).strip()


def author_counter(articles):
    """Conta gli autori (per cognome) e tiene la forma APA più frequente per etichetta."""
    counts = Counter()
    label = {}
    for r in articles:
        seen = set()
        for raw in (r.get("authors") or "").split(";"):
            raw = raw.strip()
            if not raw:
                continue
            key = surname_key(raw)
            if not key or key in seen:
                continue
            seen.add(key)
            counts[key] += 1
            label.setdefault(key, apa_author(raw))
    return counts, label


def category_labels(row, field, lookup):
    """Codici M*/T* di un articolo tradotti in etichette leggibili."""
    out = []
    for code in (row.get(field) or "").split(";"):
        code = code.strip()
        if not code:
            continue
        if code == "n/d":
            out.append("non classificato")
        else:
            out.append(lookup.get(code, {}).get("label", code))
    return ", ".join(out)


def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <results.csv> [--queries queries.csv] [--output report.md] [--model NOME]")
        sys.exit(1)

    input_path = Path(sys.argv[1])
    queries_path = None
    output_path = None
    model = None
    for i, arg in enumerate(sys.argv):
        if arg == "--queries" and i + 1 < len(sys.argv):
            queries_path = Path(sys.argv[i + 1])
        if arg == "--output" and i + 1 < len(sys.argv):
            output_path = Path(sys.argv[i + 1])
        if arg == "--model" and i + 1 < len(sys.argv):
            model = sys.argv[i + 1]

    rows = read_csv(input_path)
    if not rows:
        print("CSV vuoto.")
        return

    if output_path is None:
        stem = input_path.name.split(".")[0]
        output_path = input_path.parent / f"report_{stem}.md"

    total = len(rows)
    cols = set(rows[0].keys())
    has_check = "relevance" in cols
    has_cat = "methodology" in cols

    queries = read_csv(queries_path) if queries_path and queries_path.exists() else []

    # Etichette e descrizioni delle categorie, salvate dalla fase di discovery
    cats = {"methodology": {}, "topics": {}}
    cat_path = input_path.with_suffix(".categories.json")
    if cat_path.exists():
        try:
            raw = json.loads(cat_path.read_text(encoding="utf-8"))
            cats = {k: {c["code"]: c for c in raw.get(k, [])} for k in ("methodology", "topics")}
        except Exception:
            pass

    md = []
    a = md.append

    # --- Intestazione ---
    a(f"# Rapporto ricerca bibliografica")
    a("")
    a(f"**Generato**: {datetime.datetime.now().strftime('%d/%m/%Y %H:%M')}  ")
    a(f"**Dataset**: `{input_path.name}`  ")
    a(f"**Articoli totali**: {total}  ")
    if model:
        a(f"**Modello LLM**: `{model}` (no-think mode)  ")
    a("")

    # --- Sintesi esecutiva ---
    if has_check:
        def relv(r):
            v = (r.get("relevance") or "").strip()
            return int(v) if v.isdigit() else 0
        pert = [r for r in rows if relv(r) >= PERTINENT_MIN and r.get("is_duplicate") != "true"]
        molto = [r for r in pert if relv(r) >= 4]
        dups = sum(1 for r in rows if (r.get("is_duplicate") or "") == "true")
        it_pert = [r for r in pert if is_italy_related(r)]
        eng_pert = Counter(r.get("engine", "") for r in pert)
        acount, alabel = author_counter(pert)
        top_authors = ", ".join(f"{alabel[k]} ({n})" for k, n in acount.most_common(5))

        top_topics = ""
        if has_cat:
            tc = Counter()
            for r in pert:
                for code in (r.get("topics") or "").split(";"):
                    code = code.strip()
                    if code and code != "n/d":
                        tc[code] += 1
            top_topics = ", ".join(
                f"{cats['topics'].get(c, {}).get('label', c)} ({n})" for c, n in tc.most_common(4))

        a("## In sintesi")
        a("")
        a(f"Su **{total}** record raccolti ({dups} doppioni), **{len(pert)}** risultano "
          f"pertinenti all'orientamento (relevance ≥ {PERTINENT_MIN}), di cui **{len(molto)}** "
          f"molto pertinenti (≥ 4). Gli articoli riferiti al **contesto italiano** sono "
          f"**{len(it_pert)}**.  ")
        if eng_pert:
            a("Provenienza dei pertinenti: "
              + ", ".join(f"{e} {n}" for e, n in eng_pert.most_common()) + ".  ")
        if top_topics:
            a(f"Temi dominanti: {top_topics}.  ")
        if top_authors:
            a(f"Autori più presenti: {top_authors}.  ")
        a("")

    # --- Processo ---
    a("## Processo")
    a("")
    a("| Fase | Script | Stato |")
    a("|---|---|---|")
    a("| 1. Ricerca metadati | `download_articles.py` | eseguita |")
    a(f"| 2. Controllo AI (pertinenza, doppioni, problemi) | `check_articles.py` | {'eseguita' if has_check else 'non eseguita'} |")
    a(f"| 3. Categorizzazione (metodologia, temi) | `categorize.py` | {'eseguita' if has_cat else 'non eseguita'} |")
    a("")

    # --- Query ---
    a("## Fase 1 — Ricerca")
    a("")
    engines = Counter(r.get("engine", "") for r in rows)
    a("### Risultati per motore")
    a("")
    a(counter_table(engines, "Motore", total))
    a("")

    per_query = Counter(r.get("query", "") for r in rows)
    if queries:
        vuote = [q for q in queries
                 if per_query.get(q.get("query", ""), 0) == 0]
        a(f"Query eseguite: **{len(queries)}** — con risultati: **{len(queries) - len(vuote)}**, "
          f"senza risultati: **{len(vuote)}**")
        a("")
        if vuote:
            a("<details><summary>Query senza risultati</summary>")
            a("")
            for q in vuote:
                a(f"- `{q.get('engine', '')}` — {esc(q.get('query', ''), 120)}")
            a("")
            a("</details>")
            a("")

    a(f"### Query più produttive (prime {MAX_LIST})")
    a("")
    a(table(["Query", "N"], [(esc(k, 70), v) for k, v in per_query.most_common(MAX_LIST)]))
    a("")

    # --- Copertura metadati ---
    with_doi = sum(1 for r in rows if (r.get("doi") or "").strip())
    with_pdf = sum(1 for r in rows if (r.get("oa_pdf_url") or "").strip())
    with_abs = sum(1 for r in rows if (r.get("abstract") or "").strip())
    cits = [int(r["citation_count"]) for r in rows
            if str(r.get("citation_count") or "").strip().isdigit()]

    a("### Copertura dei metadati")
    a("")
    a(table(["Campo", "Presente", "%"], [
        ("DOI", with_doi, pct(with_doi, total)),
        ("PDF open access", with_pdf, pct(with_pdf, total)),
        ("Abstract", with_abs, pct(with_abs, total)),
    ]))
    a("")
    if cits:
        a(f"Citazioni: media **{sum(cits) / len(cits):.1f}**, mediana **{sorted(cits)[len(cits) // 2]}**, "
          f"massimo **{max(cits)}**")
        a("")

    years = Counter(y for y in (r.get("year", "").strip() for r in rows) if y.isdigit())
    if years:
        a("### Distribuzione per anno")
        a("")
        a(table(["Anno", "N"], sorted(years.items())))
        a("")

    types = Counter((r.get("type") or "sconosciuto") for r in rows)
    a("### Tipologia di pubblicazione")
    a("")
    a(counter_table(types, "Tipo", total))
    a("")

    # --- Fase 2 ---
    if has_check:
        a("## Fase 2 — Controllo AI")
        a("")
        rel = Counter((r.get("relevance") or "").strip() for r in rows)
        valid = {k: v for k, v in rel.items() if k.isdigit()}
        a("### Pertinenza (1 = non pertinente, 5 = molto pertinente)")
        a("")
        a(table(["Relevance", "N", "%"],
                [(k, valid[k], pct(valid[k], total)) for k in sorted(valid)]))
        a("")
        relevant = sum(v for k, v in valid.items() if int(k) >= 3)
        a(f"Pertinenti (>= 3): **{relevant}** ({pct(relevant, total)})  ")
        non_val = total - sum(valid.values())
        if non_val:
            a(f"Non valutati: **{non_val}**  ")
        a("")

        dups = sum(1 for r in rows if (r.get("is_duplicate") or "") == "true")
        a(f"### Doppioni: {dups} ({pct(dups, total)})")
        a("")
        a("Rilevati per DOI identico o titolo simile (soglia 0.82). "
          "I doppioni ereditano la valutazione dell'articolo originale e non vengono rivalutati.")
        a("")

        dup_rows = [(i, r) for i, r in enumerate(rows) if (r.get("is_duplicate") or "") == "true"]
        if dup_rows:
            a("<details><summary>Elenco completo dei doppioni</summary>")
            a("")
            a(table(["Riga", "Duplicato di", "Titolo"],
                    [(i, r.get("duplicate_of", ""), esc(r.get("title", ""), 80)) for i, r in dup_rows]))
            a("")
            a("</details>")
            a("")

        issue_counter = Counter()
        by_issue = {}
        with_issues = 0
        for i, r in enumerate(rows):
            iss = (r.get("issues") or "").strip()
            if iss:
                with_issues += 1
                for x in iss.split(";"):
                    x = x.strip()
                    if x:
                        issue_counter[x] += 1
                        by_issue.setdefault(x, []).append((i, r))
        a(f"### Record mal formati: {with_issues} articoli ({pct(with_issues, total)})")
        a("")
        a("Nessun record viene eliminato: i problemi sono segnalati nella colonna `issues` "
          "così che ogni esclusione a valle sia una scelta esplicita e documentata.")
        a("")
        a(counter_table(issue_counter, "Problema", total))
        a("")
        for issue, items in sorted(by_issue.items(), key=lambda kv: -len(kv[1])):
            a(f"<details><summary>{issue} ({len(items)})</summary>")
            a("")
            a(table(["Riga", "Motore", "Titolo", "DOI"],
                    [(i, r.get("engine", ""), esc(r.get("title", ""), 60), esc(r.get("doi", ""), 45))
                     for i, r in items[:200]]))
            if len(items) > 200:
                a("")
                a(f"… e altri {len(items) - 200} record.")
            a("")
            a("</details>")
            a("")

    # --- Fase 3 ---
    if has_cat:
        a("## Fase 3 — Categorizzazione")
        a("")
        classified = [r for r in rows if (r.get("methodology") or "").strip()]
        nd = sum(1 for r in classified
                 if r.get("methodology") == "n/d" and r.get("topics") == "n/d")
        a(f"Articoli classificati: **{len(classified)}** (selezione: relevance >= 2, doppioni esclusi)  ")
        if nd:
            a(f"Non classificabili dal modello (`n/d`): **{nd}**  ")
        a("")

        for field, title in (("methodology", "Metodologia"), ("topics", "Temi")):
            counter = Counter()
            for r in classified:
                for code in (r.get(field) or "").split(";"):
                    code = code.strip()
                    if code and code != "n/d":
                        counter[code] += 1
            a(f"### {title}")
            a("")
            lookup = cats.get(field, {})
            if lookup:
                rows_ = [(code, esc(lookup.get(code, {}).get("label", ""), 45),
                          esc(lookup.get(code, {}).get("description", ""), 70),
                          n, pct(n, len(classified)))
                         for code, n in counter.most_common()]
                a(table(["Codice", "Categoria", "Descrizione", "N", "%"], rows_))
            else:
                a(counter_table(counter, "Codice", len(classified)))
            a("")
        a("> I codici (M*, T*) sono assegnati dalla fase di discovery e valgono solo "
          f"all'interno di questo dataset. Definizioni complete in `{cat_path.name}`.")
        a("")

    # --- Classifiche e bibliografia ---
    if has_check:
        def cit(r):
            v = str(r.get("citation_count") or "").strip()
            return int(v) if v.isdigit() else 0

        pertinenti = [r for r in rows
                      if (r.get("relevance") or "").strip().isdigit()
                      and int(r["relevance"]) >= PERTINENT_MIN
                      and r.get("is_duplicate") != "true"]

        def annota(r):
            """Riga di classifica: riferimento APA + pertinenza, citazioni, categorie."""
            extra = [f"relevance {r['relevance']}/5", f"{cit(r)} citazioni"]
            if has_cat:
                meth = category_labels(r, "methodology", cats["methodology"])
                top_ = category_labels(r, "topics", cats["topics"])
                if meth:
                    extra.append(f"metodologia: {meth}")
                if top_:
                    extra.append(f"temi: {top_}")
            return f"{apa_reference(r)}  \n  <sub>{' · '.join(extra)}</sub>"

        a(f"## Classifiche degli articoli pertinenti (relevance >= {PERTINENT_MIN})")
        a("")
        a(f"Articoli pertinenti al netto dei doppioni: **{len(pertinenti)}**")
        a("")

        by_rel = sorted(pertinenti, key=lambda r: (-int(r["relevance"]), -cit(r)))
        a(f"### Per pertinenza (primi {MAX_LIST})")
        a("")
        for i, r in enumerate(by_rel[:MAX_LIST], 1):
            a(f"{i}. {annota(r)}")
        a("")

        by_cit = sorted(pertinenti, key=lambda r: (-cit(r), -int(r["relevance"])))
        a(f"### Per citazioni ricevute (primi {MAX_LIST})")
        a("")
        for i, r in enumerate(by_cit[:MAX_LIST], 1):
            a(f"{i}. {annota(r)}")
        a("")

        recenti = [r for r in pertinenti if (r.get("year") or "").strip().isdigit()]
        recenti.sort(key=lambda r: (-int(r["year"]), -int(r["relevance"]), -cit(r)))
        a(f"### Più recenti (primi {MAX_LIST})")
        a("")
        for i, r in enumerate(recenti[:MAX_LIST], 1):
            a(f"{i}. {annota(r)}")
        a("")

        if has_cat:
            a("### Per tema")
            a("")
            a("Ogni articolo compare sotto tutti i temi che gli sono stati assegnati.")
            a("")
            by_topic = {}
            for r in pertinenti:
                for code in (r.get("topics") or "").split(";"):
                    code = code.strip()
                    if code and code != "n/d":
                        by_topic.setdefault(code, []).append(r)
            for code, items in sorted(by_topic.items(), key=lambda kv: -len(kv[1])):
                label = cats["topics"].get(code, {}).get("label", code)
                items.sort(key=lambda r: (-int(r["relevance"]), -cit(r)))
                a(f"<details><summary>{code} — {label} ({len(items)})</summary>")
                a("")
                for r in items:
                    a(f"- {apa_reference(r)} <sub>[relevance {r['relevance']}/5]</sub>")
                a("")
                a("</details>")
                a("")

        a(f"## Bibliografia in stile APA (relevance >= {PERTINENT_MIN})")
        a("")
        a("Ordine alfabetico per primo autore. I riferimenti sono costruiti dai metadati "
          "restituiti dai motori: **volume, fascicolo e pagine non sono disponibili** e vanno "
          "completati a mano prima della citazione in un testo pubblicato.")
        a("")
        for r in sorted(pertinenti, key=lambda r: apa_reference(r).lower()):
            a(f"- {apa_reference(r)}")
        a("")

        # --- Copertura per motore e autore ---
        a("## Copertura")
        a("")
        a("### Pertinenti per motore")
        a("")
        a(counter_table(Counter(r.get("engine", "") for r in pertinenti), "Motore", len(pertinenti)))
        a("")

        acount, alabel = author_counter(pertinenti)
        a(f"### Autori più presenti tra i pertinenti (primi {MAX_LIST})")
        a("")
        a(table(["Autore", "Articoli"],
                [(alabel[k], n) for k, n in acount.most_common(MAX_LIST)]))
        a("")

        # --- Incrocio metodologia × tema ---
        if has_cat:
            def code_num(c):
                m = re.search(r"\d+", c["code"])
                return int(m.group()) if m else 0
            meth_codes = [c["code"] for c in sorted(cats["methodology"].values(), key=code_num)] \
                         if isinstance(cats["methodology"], dict) else []
            top_codes = [c["code"] for c in sorted(cats["topics"].values(), key=code_num)] \
                        if isinstance(cats["topics"], dict) else []
            if meth_codes and top_codes:
                matrix = {(m, t): 0 for m in meth_codes for t in top_codes}
                for r in pertinenti:
                    ms = [c.strip() for c in (r.get("methodology") or "").split(";") if c.strip() and c.strip() != "n/d"]
                    ts = [c.strip() for c in (r.get("topics") or "").split(";") if c.strip() and c.strip() != "n/d"]
                    for m in ms:
                        for t in ts:
                            if (m, t) in matrix:
                                matrix[(m, t)] += 1
                a("### Incrocio metodologia × tema")
                a("")
                a("Righe = metodologie, colonne = temi. Ogni articolo conta in tutte le "
                  "combinazioni dei codici che gli sono stati assegnati.")
                a("")
                header = ["M \\ T"] + top_codes
                body = []
                for m in meth_codes:
                    row_cells = [m] + [(matrix[(m, t)] or "") for t in top_codes]
                    body.append(row_cells)
                a(table(header, body))
                a("")
                a("Legenda: " + " · ".join(
                    f"**{c['code']}** {c['label']}" for c in
                    list(cats["methodology"].values()) + list(cats["topics"].values())))
                a("")

        # --- Trend temporale ---
        def year_of(r):
            y = (r.get("year") or "").strip()
            return int(y) if y.isdigit() else None

        years_p = Counter(y for y in (year_of(r) for r in pertinenti) if y)
        if years_p:
            a("### Trend temporale dei pertinenti")
            a("")
            peak = max(years_p.values())
            rows_ = []
            for y in sorted(years_p):
                bar = "█" * max(1, round(years_p[y] * 30 / peak))
                rows_.append((y, years_p[y], bar))
            a(table(["Anno", "N", ""], rows_))
            a("")

        # --- Report Italia ---
        it = [r for r in pertinenti if is_italy_related(r)]
        a(f"## Articoli sul contesto italiano (relevance >= {PERTINENT_MIN})")
        a("")
        a(f"Selezione: motore `sbn` oppure marcatori del contesto italiano (Italia, scuola "
          f"secondaria, PCTO, DM 328, MIUR, alternanza scuola-lavoro…) in titolo, abstract, "
          f"rivista o query. Totale: **{len(it)}**.")
        a("")
        if it:
            it_acount, it_alabel = author_counter(it)
            if it_acount:
                a("### Autori italiani più presenti")
                a("")
                a(table(["Autore", "Articoli"],
                        [(it_alabel[k], n) for k, n in it_acount.most_common(MAX_LIST)]))
                a("")
            it_years = Counter(y for y in (year_of(r) for r in it) if y)
            if it_years:
                a("### Per anno")
                a("")
                a(table(["Anno", "N"], sorted(it_years.items())))
                a("")
            a("### Bibliografia APA — contesto italiano")
            a("")
            for r in sorted(it, key=lambda r: apa_reference(r).lower()):
                a(f"- {apa_reference(r)} <sub>[relevance {r['relevance']}/5]</sub>")
            a("")

    # --- Dizionario dei dati ---
    a("## Dizionario dei dati")
    a("")
    fields = [
        ("engine", "Motore che ha restituito il record: `openalex`, `crossref`, `semanticscholar`"),
        ("query", "Query che ha prodotto il record (un articolo può comparire sotto più query)"),
        ("title, authors, year, journal, publisher", "Metadati bibliografici come restituiti dal motore"),
        ("type", "Tipo di pubblicazione dichiarato dal motore"),
        ("doi", "DOI in forma di URL `https://doi.org/...`; se assente, la landing page"),
        ("oa_status, oa_pdf_url", "Stato open access e URL del PDF quando disponibile"),
        ("citation_count", "Citazioni ricevute secondo il motore di origine"),
        ("relevance_score", "Punteggio di rilevanza del motore (non comparabile fra motori)"),
        ("abstract, keywords", "Abstract e parole chiave, quando forniti dal motore"),
    ]
    if has_check:
        fields += [
            ("relevance", "Pertinenza 1-5 assegnata dal modello locale (1 = non pertinente)"),
            ("judgment", "Motivazione in linguaggio naturale della valutazione"),
            ("is_duplicate / duplicate_of", "Doppione e indice di riga dell'articolo originale"),
            ("issues", "Problemi rilevati automaticamente sui metadati (vedi sopra)"),
        ]
    if has_cat:
        fields += [("methodology / topics",
                    "Codici di metodologia e tema; `n/d` = il modello non ha saputo classificare")]
    a(table(["Colonna", "Significato"], fields))
    a("")

    # --- Limiti ---
    a("## Limiti noti e scelte metodologiche")
    a("")
    a("- **Copertura non esaustiva.** OpenAlex applica un budget giornaliero (1000 crediti, "
      "10 per ricerca, reset a mezzanotte UTC). Le query esaurite oltre la quota non hanno "
      "prodotto risultati e vanno rilanciate con `--resume`: l'elenco è nella sezione Fase 1.")
    a("- **Doppioni.** Rilevati per DOI identico o similarità del titolo >= 0.82. "
      "Sono marcati, non rimossi, ed ereditano la valutazione dell'originale. "
      "Titoli molto generici possono generare falsi positivi.")
    a("- **Record mal formati.** Segnalati in `issues` e mantenuti nel dataset. "
      "Le cause tipiche sono metadati incompleti alla fonte (abstract assente in Crossref, "
      "autori non normalizzati) e non errori della pipeline.")
    if has_check:
        a("- **Pertinenza automatica.** Assegnata da un modello linguistico locale, non da revisione "
          "umana: va usata per ordinare e filtrare, non come giudizio definitivo. "
          "Il modello valuta solo titolo, abstract, anno e keywords: i record senza abstract "
          "sono valutati su informazione parziale.")
    if has_cat:
        a("- **Categorie emergenti.** Metodologie e temi non vengono da uno schema predefinito: "
          "sono individuati dal modello su un campione stratificato per query, quindi i codici "
          "`M*`/`T*` valgono solo dentro questo dataset e cambiano se la pipeline viene rilanciata.")
        a("- **Selezione per la categorizzazione.** Solo articoli con `relevance >= 2` e non doppioni; "
          "gli altri restano nel CSV con le colonne `methodology`/`topics` vuote.")
    a("")

    # --- File ---
    a("## File della pipeline")
    a("")
    a(table(["File", "Contenuto"], [
        (f"`{input_path.name}`", "dataset analizzato in questo rapporto"),
        (f"`{output_path.name}`", "questo rapporto"),
    ]))
    a("")

    output_path.write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"Rapporto scritto in {output_path} ({len(md)} righe)")


if __name__ == "__main__":
    main()
