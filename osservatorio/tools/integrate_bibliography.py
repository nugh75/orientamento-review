#!/usr/bin/env python3
"""
Integrate the old bibliography (bibliography.ts) into the new site format.
Generates: bibliografia.json, bibliografia.csv, bibliografia.html, FEEDBACK.md
"""

import json, csv, re, os, textwrap, io
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
OLD_TS = Path("/home/nugh75/orientamento-review/site/app/bibliography.ts")
NEW_JSON = BASE / "assets/data/bibliografia.json"
NEW_CSV = BASE / "assets/data/bibliografia.csv"
BIB_HTML = BASE / "bibliografia.html"
FEEDBACK_MD = BASE / "FEEDBACK-INTEGRAZIONE.md"

# ── Parse TypeScript array ────────────────────────────────────────
def parse_ts_array(filepath, varname):
    """Extract a const array from TypeScript using a simple approach."""
    text = filepath.read_text(encoding="utf-8")
    pattern = rf"export const {varname}\s*:\s*\w+\[\]\s*=\s*\["
    m = re.search(pattern, text)
    if not m:
        raise ValueError(f"Could not find {varname}")
    start = m.end() - 1  # include opening [
    # Find matching ]
    depth = 1  # opening [ already counted
    in_string = False
    escape = False
    end = start
    for i, ch in enumerate(text[start+1:], start+1):
        if escape:
            escape = False
            continue
        if ch == '\\' and in_string:
            escape = True
            continue
        if ch == '"' and not escape:
            in_string = not in_string
            continue
        if in_string:
            continue
        if ch == '[':
            depth += 1
        elif ch == ']':
            depth -= 1
            if depth == 0:
                end = i + 1
                break
    raw = text[start:end]
    # Clean up TS trailing commas before } and ]
    raw = re.sub(r',\s*}', '}', raw)
    raw = re.sub(r',\s*]', ']', raw)
    return json.loads(raw, strict=False)


def load_old():
    main = parse_ts_array(OLD_TS, "bibliography")
    grey = parse_ts_array(OLD_TS, "greySources")
    return main, grey


def load_existing():
    return json.loads(NEW_JSON.read_text(encoding="utf-8"))


def normalize_title(t):
    return t.strip().lower().rstrip(".").replace("  ", " ")


def title_key(entry):
    return normalize_title(entry.get("title", ""))


def map_authors(old_entry):
    """Convert ', ' separator to '; '"""
    authors = old_entry.get("authors", "") or ""
    return authors.replace(", ", "; ")


def map_type(old_type):
    """Normalize type for new site. Keep original if not in new types."""
    # New site uses: journal-article, article
    # Old types: book, book-chapter, report, conference-paper, monograph,
    #            dissertation, normativa, nota istituzionale, materiale professionale,
    #            documento scolastico, articolo professionale, materiale istituzionale
    return old_type


def map_source(old_entry):
    """New 'source' = old 'publisher' (journal/venue name)"""
    pub = (old_entry.get("publisher") or "").strip()
    if pub:
        return pub
    # Fallback: try to extract from URL domain
    url = old_entry.get("url") or ""
    if url:
        from urllib.parse import urlparse
        parsed = urlparse(url)
        host = parsed.netloc.replace("www.", "")
        if host:
            return host
    return ""


def map_doi_url(old_entry):
    doi = (old_entry.get("doi") or "").strip()
    if doi:
        return f"https://doi.org/{doi}"
    return (old_entry.get("url") or "").strip()


def assign_areas(old_entry, existing_titles):
    """
    Heuristic area assignment:
    - thematic-review -> ["4"]
    - italian-study -> [] (needs review)
    - new-reference -> [] (needs review)
    - grey -> ["G"] (grey literature placeholder)
    """
    rc = old_entry.get("reviewCategory") or ""
    source = old_entry.get("source") or ""
    otype = old_entry.get("type") or ""

    if rc == "thematic-review":
        return ["4"]
    
    # Grey literature has no numeric area
    grey_types = {"normativa", "nota istituzionale", "materiale professionale",
                   "documento scolastico", "articolo professionale", "materiale istituzionale"}
    if otype in grey_types:
        return []  # No area assigned

    # Italian studies and new references need review
    if rc in ("italian-study", "new-reference"):
        return []  # Flagged for review

    # Uncategorized — no area
    return []


def format_areas_display(areas):
    """Format areas for HTML data-area attribute (space-separated) and badges."""
    return " ".join(areas)


def area_badges_html(areas):
    """Generate badge HTML for each area."""
    badges = []
    area_names = {"1": "Area 1", "2": "Area 2", "3": "Area 3", "4": "Area 4"}
    for a in areas:
        if a in area_names:
            badges.append(f'<span class="badge badge--area{a}">{area_names[a]}</span>')
    return "".join(badges)


def build_bib_item_html(entry):
    """Generate a single <article class='bib-item'> element."""
    year = entry["year"]
    title = entry["title"]
    authors = entry.get("authors", "")
    etype = entry.get("type", "")
    source = entry.get("source", "")
    doi = entry.get("doi", "")
    url = entry.get("url", "")
    areas = entry.get("areas", [])
    
    data_area = format_areas_display(areas)
    
    # Source line
    source_parts = [etype]
    if source:
        source_parts.append(source)
    if doi:
        source_parts.append(f"DOI {doi}")
    source_line = " · ".join(source_parts)
    
    # Citation text (hidden, for copy)
    citation = f"{authors} ({year}). {title}"
    if source:
        citation += f". {source}"
    if doi:
        citation += f". https://doi.org/{doi}"
    elif url:
        citation += f". {url}"
    
    # DOI link
    doi_href = f"https://doi.org/{doi}" if doi else (url or "")
    doi_label = "Apri DOI ↗" if doi else ("Apri link ↗" if url else "")
    
    badges = area_badges_html(areas)
    
    parts = [
        f'<article class="bib-item" data-year="{year}" data-type="{etype}" data-area="{data_area}">',
        f'<div>',
        f'<span class="bib-year">{year}</span>',
        f'<span class="bib-title">{title}</span>',
        f'</div>',
    ]
    if authors:
        parts.append(f'<p class="bib-authors">{authors}</p>')
    parts.append(f'<p class="bib-source">{source_line}</p>')
    if badges:
        parts.append(f'<div class="card-meta">{badges}</div>')
    parts.append(f'<p class="bib-citation" hidden>{citation}</p>')
    
    actions = []
    if doi_href and doi_label:
        actions.append(f'<a class="btn btn--small btn--secondary" href="{doi_href}" target="_blank" rel="noopener">{doi_label}</a>')
    actions.append('<button class="btn btn--small btn--ghost" type="button" data-copy-citation>Copia citazione</button>')
    parts.append(f'<div class="bib-actions">{"".join(actions)}</div>')
    parts.append('</article>')
    
    return "\n".join(parts)


def main():
    print("[1/5] Caricamento dati esistenti...")
    existing = load_existing()
    existing_titles = {title_key(e): e for e in existing}
    next_id = max(e["id"] for e in existing) + 1

    print("[2/5] Parsing bibliography.ts...")
    old_main, old_grey = load_old()
    print(f"  main: {len(old_main)}, grey: {len(old_grey)}")

    # Merge all old entries, tag with source
    all_old = []
    for e in old_main:
        e["_source_array"] = "main"
        all_old.append(e)
    for e in old_grey:
        e["_source_array"] = "grey"
        all_old.append(e)

    # Build merged list
    merged = list(existing)  # Start with existing 45
    added = []
    skipped_no_title = []

    for old_entry in all_old:
        tkey = title_key(old_entry)
        if not tkey:
            skipped_no_title.append(old_entry.get("title", "???"))
            continue
        if tkey in existing_titles:
            continue  # Already present

        areas = assign_areas(old_entry, existing_titles)
        
        new_entry = {
            "id": next_id,
            "year": old_entry.get("year", 0),
            "title": old_entry.get("title", "").strip(),
            "authors": map_authors(old_entry),
            "type": map_type(old_entry.get("type", "")),
            "source": map_source(old_entry),
            "areas": areas,
            "doi": (old_entry.get("doi") or "").strip(),
            "url": map_doi_url(old_entry),
        }
        merged.append(new_entry)
        added.append({"entry": new_entry, "old": old_entry, "automatic_area": len(areas) > 0})
        next_id += 1

    # ── Remove exact duplicate titles (keep the first occurrence) ──
    seen_titles = {}
    deduped = []
    duplicates_removed = 0
    for e in merged:
        tkey = title_key(e)
        if tkey in seen_titles:
            duplicates_removed += 1
            print(f"  Dedup: rimossa '{e['title'][:60]}' (ID {e['id']}, type={e['type']})")
            continue
        seen_titles[tkey] = e["id"]
        deduped.append(e)
    merged = deduped
    # Reassign IDs
    for i, e in enumerate(merged):
        e["id"] = i + 1

    print(f"[3/5] Risultati integrazione:")
    print(f"  Esistenti:     {len(existing)}")
    print(f"  Nuove aggiunte: {len(added)}")
    print(f"  Duplicati rimossi: {duplicates_removed}")
    print(f"  Totale:         {len(merged)}")

    # ── Write JSON ─────────────────────────────────────────────────
    print("[4/5] Scrittura JSON e CSV...")
    NEW_JSON.write_text(json.dumps(merged, ensure_ascii=False, indent=2), encoding="utf-8")

    # ── Write CSV ─────────────────────────────────────────────────
    with open(NEW_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["anno", "titolo", "autori", "tipologia", "fonte", "aree", "doi"])
        for e in merged:
            areas_str = " ".join(e.get("areas", []))
            writer.writerow([
                e["year"],
                e["title"],
                e.get("authors", ""),
                e.get("type", ""),
                e.get("source", ""),
                areas_str,
                e.get("doi", "")
            ])

    # ── Year/type sets for filters ──────────────────────────────────
    all_years = sorted(set(e["year"] for e in merged if e["year"]))
    all_types = sorted(set(e["type"] for e in merged if e["type"]))

    # ── Rebuild bibliografia.html ───────────────────────────────────
    print("[5/5] Rigenerazione bibliografia.html...")
    html_content = BIB_HTML.read_text(encoding="utf-8")
    
    # Build new bib items block
    bib_items = "\n".join(build_bib_item_html(e) for e in merged)
    
    # Rebuild year options
    year_options = "\n".join(f'<option value="{y}">{y}</option>' for y in all_years)
    # Rebuild type options
    type_options = "\n".join(f'<option value="{t}">{t}</option>' for t in all_types)
    
    # Find and replace the bib items section
    # The bib items are inside <div class="results-toolbar"> ... <div data-bib-list>
    # We need to find and replace everything between data-bib-list div start and its closing </div> before </main>
    
    # Find <div data-bib-list
    list_start_pattern = r'(<div\s+data-bib-list[^>]*>)'
    # Find the matching </div> that appears before <div data-empty>
    # Easier: replace the whole section from filters through bib-list end
    
    # Strategy: find <div class="filters"... up to the </div> before <div data-empty> or </section>
    # Let's use a different approach: replace everything between the lead paragraph and the filters
    
    # Build the full content section
    lead_text = "Una selezione strutturata di 45 riferimenti già inclusi nel nuovo frontend. Il formato JSON/CSV consente di importare il corpus completo senza modificare il layout."
    new_lead = f"Una selezione strutturata di {len(merged)} riferimenti bibliografici, integrati dal corpus completo del sito precedente ({len(old_main)} principali + {len(old_grey)} letteratura grigia). Il formato JSON/CSV consente di esportare il corpus per ulteriori analisi."
    
    html_content = html_content.replace(lead_text, new_lead)
    html_content = html_content.replace(
        "45 record ricostruiti dai dati pubblici e include uno script di importazione per sostituirla con il CSV completo",
        f"{len(merged)} record integrati dal corpus completo del sito precedente. Include letteratura grigia e riferimenti normativi"
    )
    
    # Replace year select options
    year_select_pattern = r'(<select id="bib-year">\s*<option value="">Tutti gli anni</option>)[\s\S]*?(</select>)'
    replacement = f'\\1\n{year_options}\\2'
    html_content = re.sub(year_select_pattern, replacement, html_content)
    
    # Replace type select options
    type_select_pattern = r'(<select id="bib-type">\s*<option value="">Tutte le tipologie</option>)[\s\S]*?(</select>)'
    replacement = f'\\1\n{type_options}\\2'
    html_content = re.sub(type_select_pattern, replacement, html_content)
    
    # Replace bib items list — match <div ... data-bib-list ...>
    bib_list_pattern = r'(<div\s[^>]*\bdata-bib-list[^>]*>)[\s\S]*?(?=\s*<div\s[^>]*\bdata-empty)'
    replacement = f'\\1\n{bib_items}\n'
    html_content = re.sub(bib_list_pattern, replacement, html_content)
    
    # Update the count in the warning callout
    html_content = html_content.replace(
        "Il sito precedente dichiara 138 riferimenti. Questo pacchetto incorpora una selezione verificabile di 45 record ricostruiti dai dati pubblici e include uno script di importazione per sostituirla con il CSV completo.",
        f"Il corpus integrato contiene {len(merged)} riferimenti ({len(old_main)} bibliografia principale + {len(old_grey)} letteratura grigia). I rapporti PDF integrali sono già presenti."
    )
    
    BIB_HTML.write_text(html_content, encoding="utf-8")
    
    # ── Generate FEEDBACK ───────────────────────────────────────────
    print("Generazione FEEDBACK-INTEGRAZIONE.md...")
    
    # Stats
    auto_areas = [a for a in added if a["automatic_area"]]
    needs_review = [a for a in added if not a["automatic_area"]]
    
    all_entry_types = sorted(set(e["type"] for e in merged))
    area_counts = {}
    for e in merged:
        for a in e.get("areas", []):
            area_counts[a] = area_counts.get(a, 0) + 1
    
    without_doi = [e for e in merged if not e.get("doi")]
    without_area = [e for e in merged if not e.get("areas")]
    
    lines = []
    lines.append("# FEEDBACK — Integrazione bibliografia")
    lines.append("")
    lines.append(f"**Data:** {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M')}")
    lines.append("")
    lines.append("## Riepilogo")
    lines.append("")
    lines.append(f"| Voce | Numero |")
    lines.append(f"|------|--------|")
    lines.append(f"| Vecchi riferimenti esistenti (nuovo sito) | 45 |")
    lines.append(f"| Nuove voci integrate | **{len(added)}** |")
    lines.append(f"| - Da bibliografia principale | {sum(1 for a in added if a['old'].get('_source_array') == 'main')} |")
    lines.append(f"| - Da letteratura grigia | {sum(1 for a in added if a['old'].get('_source_array') == 'grey')} |")
    lines.append(f"| **Totale corpus** | **{len(merged)}** |")
    lines.append(f"| Con DOI | {len(merged) - len(without_doi)} |")
    lines.append(f"| Senza DOI | {len(without_doi)} |")
    lines.append("")
    
    lines.append("## Assegnazione automatica aree")
    lines.append("")
    lines.append(f"- **{len(auto_areas)}** voci con area assegnata automaticamente (`thematic-review` → Area 4)")
    lines.append(f"- **{len(needs_review)}** voci **senza area** — da revisionare manualmente")
    lines.append("")

    lines.append("## Distribuzione aree nel corpus")
    lines.append("")
    for a in sorted(area_counts.keys()):
        lines.append(f"- Area {a}: {area_counts[a]} voci")
    if without_area:
        lines.append(f"- *Senza area: {len(without_area)} voci*")
    lines.append("")

    lines.append("## Tipologie presenti")
    lines.append("")
    type_dist = {}
    for e in merged:
        t = e.get("type", "")
        type_dist[t] = type_dist.get(t, 0) + 1
    for t in sorted(type_dist.keys()):
        lines.append(f"- `{t}`: {type_dist[t]}")
    lines.append("")
    
    if needs_review:
        lines.append("## Voci senza area (da revisionare)")
        lines.append("")
        for item in needs_review:
            e = item["entry"]
            o = item["old"]
            lines.append(f"### ID {e['id']}: {e['title']}")
            lines.append(f"- **Anno:** {e['year']}")
            lines.append(f"- **Tipo:** {e['type']}")
            lines.append(f"- **Autori:** {e.get('authors', 'N/D')}")
            lines.append(f"- **Fonte:** {e.get('source', 'N/D')}")
            lines.append(f"- **DOI:** {e.get('doi') or 'assente'}")
            lines.append(f"- **reviewCategory originale:** `{o.get('reviewCategory', '') or '(nessuna)'}`")
            lines.append(f"- **source originale:** `{o.get('source', '')}`")
            if o.get('_source_array') == 'grey':
                lines.append(f"- **Proviene da:** letteratura grigia")
            lines.append(f"- **URL:** {e.get('url') or 'assente'}")
            lines.append("")
    
    if without_doi:
        lines.append("## Voci senza DOI/URL")
        lines.append("")
        for e in without_doi:
            lines.append(f"- **[{e['type']}]** {e['title']} ({e['year']})")
        lines.append("")
    
    lines.append("## Controlli editoriali richiesti (da CHECKLIST-PUBBLICAZIONE.md)")
    lines.append("")
    lines.append("- [ ] Validare conteggi e sovrapposizioni tra i corpus")
    lines.append("- [ ] Riallineare classificazione 46 studi Area 1 (4 RCT + 38 controllati = 42)")
    lines.append("- [ ] Verificare distinzione 36 fonti narrative / 33 riferimenti unici Area 4")
    lines.append("- [ ] Assegnare le aree alle voci senza area (vedi sopra)")
    lines.append("- [ ] Inserire autori, affiliazioni, ORCID, contatti, licenze, finanziamenti")
    lines.append("- [ ] Controllare DOI, titoli e metadati bibliografici")
    lines.append("- [ ] Test WCAG 2.2 AA e cross-browser")
    lines.append("")
    
    lines.append("## File generati")
    lines.append("")
    lines.append(f"- `assets/data/bibliografia.json` — {len(merged)} record JSON")
    lines.append(f"- `assets/data/bibliografia.csv` — {len(merged)} righe CSV")
    lines.append(f"- `bibliografia.html` — pagina aggiornata con filtri e voci")
    lines.append(f"- `FEEDBACK-INTEGRAZIONE.md` — questo file")
    
    FEEDBACK_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nFatto!")
    print(f"  JSON:   {NEW_JSON}")
    print(f"  CSV:    {NEW_CSV}")
    print(f"  HTML:   {BIB_HTML}")
    print(f"  Report: {FEEDBACK_MD}")


if __name__ == "__main__":
    main()
