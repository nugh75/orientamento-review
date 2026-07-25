#!/usr/bin/env python3
"""Pipeline PDF dell'Osservatorio orientamento.

- Rigenera il Rapporto Master da docs/reports/rapporto_master.md
  (copertina + sintesi via WeasyPrint) e vi allega in appendice i tre rapporti
  integrali con segnalibri.
- Normalizza i metadati PDF (titolo/autore/soggetto in italiano) di tutti i
  rapporti pubblicati.
- Scrive i file canonici in site/public/ e rimuove gli alias duplicati.

Uso: scripts/.venv/bin/python scripts/build_pdfs.py
"""

from __future__ import annotations

import re
import sys
from datetime import date
from io import BytesIO
from pathlib import Path

import markdown
from pypdf import PdfReader, PdfWriter
from weasyprint import HTML

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
REPORTS = DOCS / "reports"
PUBLIC = ROOT / "site" / "public"
BUILD = ROOT / "scripts" / "build"

AUTHOR = "Osservatorio Linee guida per l'orientamento"
TODAY = date.today().strftime("%d/%m/%Y")

MASTER_MD = REPORTS / "rapporto_master.md"
REV_MD = REPORTS / "review_sistematica_integrata.md"
REV_NAME = "review_sistematica_completa.pdf"
REV_TITLE = "Review sistematica integrata · Sintesi degli Studi 1–3 dell'Osservatorio"
REV_SUBJECT = (
    "Evidenza internazionale 2000–2026 (46 studi) e contesto italiano 2020–2026 (24 studi), "
    "con mappa rapid-evidence 2018–2025 e verifica di 94 DOI"
)
MAPPA_MD = REPORTS / "rapporto_mappa_editoriale.md"
MAPPA_NAME = "Rapporto_Mappa_Editoriale.pdf"
MAPPA_TITLE = "Studio 3 · Mappa Editoriale e Normativa — Le pubblicazioni prima e dopo il D.M. 328/2022"
MAPPA_SUBJECT = (
    "Rapid evidence map di riviste, libri, fonti accademiche e letteratura grigia "
    "integrata con revisione sistematica (71 pubblicazioni + 12 fonti grigie)"
)
TEMATICA_MD = REPORTS / "revisione_sistematica_orientamento.md"
TEMATICA_NAME = "Revisione_Sistematica_Orientamento.pdf"
TEMATICA_TITLE = (
    "Revisione sistematica tematica — Orientamento scolastico e professionale: "
    "competenze, transizioni, intelligenza artificiale e sostenibilità"
)
TEMATICA_SUBJECT = (
    "Revisione sistematica della letteratura con mappatura delle evidenze e sintesi narrativa: "
    "878 contributi mappati (OpenAlex, Semantic Scholar, Crossref, CORE), nucleo di sintesi di 36 fonti"
)
INTL_MD = REPORTS / "rapporto_ricerca_internazionale.md"
INTL_NAME = "Rapporto_Ricerca_Internazionale.pdf"
INTL_TITLE = "Studio 1 · Ricerca Internazionale — Efficacia degli interventi di orientamento"
INTL_SUBJECT = (
    "Revisione sistematica PRISMA 2020 dell'evidenza internazionale 2000–2026: "
    "46 studi primari (4 RCT, 38 controllati) su Life Design, career construction e autoefficacia decisionale"
)
QUERY_MD = DOCS / "query-complete-4-ricerche.md"
QUERY_NAME = "Query_Complete_4_Ricerche.pdf"
QUERY_TITLE = "Query complete delle 4 ricerche — Osservatorio Linee guida per l'orientamento"
QUERY_SUBJECT = (
    "Raccolta completa di tutte le query delle 4 ricerche dell'Osservatorio: "
    "103+ operazioni tra Ricerca Internazionale, Empirica Italiana, Mappa Editoriale e Revisione Tematica"
)

# (file sorgente in docs/, nome canonico in site/public/, titolo, soggetto)
SOURCES = {
    "area2": (
        DOCS / "Rapporto_Ricerca_Italiana.pdf",
        "Rapporto_Ricerca_Italiana.pdf",
        "Studio 2 · Ricerca Empirica Italiana — Revisione sistematica",
        "24 studi empirici italiani 2020–2026 (OpenAlex e Semantic Scholar), edizione REVISED",
    ),
    "storico": (
        DOCS / "Rapporto_Mappa_Editoriale_Storico.pdf",
        "Rapporto_Mappa_Editoriale_Storico.pdf",
        "Le pubblicazioni sull'orientamento prima e dopo il D.M. 328/2022 (v2.2, storico)",
        "Edizione precedente del rapporto dell'Osservatorio (31 pagine)",
    ),
}

MASTER_NAME = "Rapporto_Master_Unificato_Orientamento.pdf"
MASTER_TITLE = "Rapporto Master Unificato · I 3 Studi della Ricerca sull'Orientamento"
MASTER_SUBJECT = (
    "Sintesi esecutiva integrata con in appendice i tre rapporti integrali: "
    "Review sistematica integrata, Ricerca empirica italiana, Mappa editoriale e normativa"
)

# Alias storici da rimuovere da site/public/
OBSOLETE = [
    "Rapporto_Master_Unificato_Tre_Revisioni_Orientamento_v2.3.pdf",
    "Rapporto_Area2_Ricerca_Italiana_v2.3.pdf",
    "Rapporto_Area3_Mappa_Editoriale_v2.3.pdf",
    "Rapporto_linee_guida_orientamento_v2.2.pdf",
    "Rapporto_Pilastro_1_Ricerca_Internazionale_v2.3.pdf",
    "Rapporto_Pilastro_1_Ricerca_Empirica_Internazionale_v2.3.pdf",
    "Rapporto_Pilastro_1_Mappa_Editoriale_v2.3.pdf",
    "Rapporto_Pilastro_2_Cosa_Funziona_nel_Mondo_v2.3.pdf",
    "Rapporto_Pilastro_2_Ricerca_Italiana_v2.3.pdf",
    "Rapporto_Pilastro_3_Ricerca_Empirica_Italia_v2.3.pdf",
    "Rapporto_linee_guida_orientamento_v2.3.pdf",
    "Systematic_Review_20260322_120000_Efficacia_degli_orientamenti_s_openalex_semantic_scholar_career_development_assessment_REVISED.pdf",
]

# Stile allineato a docs/Rapporto_Mappa_Editoriale_Storico.pdf (v2.2):
# Noto Serif, header corrente maiuscolo con filetto, copertina centrata su
# bianco, titoli navy/azzurro, tabelle con testata navy.
CSS = """
@page {
  size: A4;
  margin: 25mm 20mm 20mm 20mm;
  @top-center {
    content: "__HEADER__";
    width: 100%;
    text-align: left;
    vertical-align: bottom;
    padding-bottom: 2mm;
    border-bottom: 0.75pt solid #1f4e79;
    font-family: "Noto Serif", "Liberation Serif", serif;
    font-size: 7pt; font-weight: bold; letter-spacing: 1px;
    text-transform: uppercase; color: #1f4e79;
  }
  @bottom-right {
    content: counter(page);
    font-family: "Noto Serif", "Liberation Serif", serif;
    font-size: 9pt; color: #444444;
  }
}

body {
  font-family: "Noto Serif", "Liberation Serif", serif;
  font-size: 9.5pt; line-height: 1.55; color: #1a1a1a;
}

.cover { text-align: center; padding-top: 28mm; page-break-after: always; }
.cover .kicker {
  font-size: 8pt; font-weight: bold; letter-spacing: 1.5px;
  text-transform: uppercase; color: #9b7616;
}
.cover h1 {
  font-size: 21pt; line-height: 1.25; font-weight: bold; color: #17365d;
  margin: 5mm auto 0; padding-bottom: 3mm;
  border-bottom: 2pt solid #17365d; max-width: 150mm;
}
.cover .subtitle {
  font-size: 12pt; color: #2e74a6; margin: 5mm auto 0; max-width: 130mm; line-height: 1.4;
}
.cover .meta { font-size: 8pt; color: #555555; margin-top: 6mm; }
.cover .status-label {
  font-size: 7.5pt; font-weight: bold; letter-spacing: 1px;
  text-transform: uppercase; color: #9b7616; margin-top: 18mm;
}
.cover .status { font-size: 9.5pt; font-weight: bold; color: #17365d; margin-top: 2mm; }

h1 { font-size: 13pt; font-weight: bold; color: #1f4e79; margin: 8mm 0 3mm; page-break-after: avoid; }
h2 { font-size: 11pt; font-weight: bold; color: #2e74a6; margin: 6mm 0 2.5mm; page-break-after: avoid; }
p, li { text-align: justify; }
blockquote {
  margin: 4mm 0; padding: 2.5mm 5mm;
  border: 0.5pt solid #b7c4ce; border-left: 2pt solid #1f4e79;
  page-break-inside: avoid;
}
blockquote p { margin: 0; }
table { border-collapse: collapse; width: 100%; margin: 4mm 0; font-size: 8.5pt; }
th, td { border: 0.5pt solid #8c8c8c; padding: 2mm 2.5mm; text-align: left; vertical-align: top; }
th { background: #1f3864; color: #ffffff; font-weight: bold; }
tr { page-break-inside: avoid; }
ul, ol { padding-left: 6mm; }
a { color: #1f4e79; text-decoration: none; }
"""

COVER_HTML = f"""
<div class="cover">
  <div class="kicker">Rapporto master · Studi 1–3</div>
  <h1>Rapporto Master Unificato<br/>I 3 Studi della Ricerca sull'Orientamento</h1>
  <div class="subtitle">Studio 1 · Ricerca Internazionale (che cosa funziona) — Studio 2 · Ricerca
  Empirica Italiana (lo stato della ricerca sul campo) — Studio 3 · Mappa Editoriale e Normativa
  Italiana (la risposta della letteratura alla riforma)</div>
  <div class="meta">Periodo di osservazione: 2000–2026 &nbsp;|&nbsp; Aggiornato al {TODAY}</div>
  <div class="status-label">Stato del progetto</div>
  <div class="status">46 studi internazionali · 24 studi italiani · 105 pubblicazioni mappate ·
  sintesi esecutiva con i tre rapporti integrali in appendice (A · B · C)</div>
</div>
"""


REV_COVER_HTML = f"""
<div class="cover">
  <div class="kicker">Rapporto di sintesi · Studi 1–3</div>
  <h1>Interventi di orientamento scolastico e universitario:<br/>una revisione sistematica integrata</h1>
  <div class="subtitle">Efficacia sullo sviluppo delle competenze di autorientamento
  e impatto del D.M. 328/2022</div>
  <div class="meta">Periodo di osservazione: 2000–2026 &nbsp;|&nbsp; Aggiornato al {TODAY}</div>
  <div class="status-label">Stato del progetto</div>
  <div class="status">Sintesi di due revisioni sistematiche PRISMA 2020 · 46 studi internazionali ·
  24 studi italiani · mappa rapid-evidence 71 pubblicazioni · 94 DOI verificati</div>
</div>
"""

MAPPA_COVER_HTML = f"""
<div class="cover">
  <div class="kicker">Rapporto di ricerca · Studio 3 di 3</div>
  <h1>Le pubblicazioni sull'orientamento<br/>prima e dopo il D.M. 328/2022</h1>
  <div class="subtitle">Rapid evidence map di riviste, libri, fonti accademiche e
  letteratura grigia integrata con revisione sistematica</div>
  <div class="meta">Periodo di osservazione: 2018–2025 &nbsp;|&nbsp; Aggiornato al {TODAY}</div>
  <div class="status-label">Stato del progetto</div>
  <div class="status">Ricerca completata · 105 pubblicazioni incluse (71 mappa + 34 revisione) ·
  46 studi internazionali + 24 studi italiani · 94 DOI verificati</div>
</div>
"""

INTL_COVER_HTML = f"""
<div class="cover">
  <div class="kicker">Rapporto di ricerca · Studio 1 di 3</div>
  <h1>Ricerca Internazionale<br/>Efficacia degli Interventi di Orientamento</h1>
  <div class="subtitle">Revisione sistematica PRISMA 2020 dell'evidenza internazionale
  sull'efficacia degli interventi di orientamento nello sviluppo delle competenze di autorientamento</div>
  <div class="meta">Periodo di osservazione: 2000–2026 &nbsp;|&nbsp; Aggiornato al {TODAY}</div>
  <div class="status-label">Stato del progetto</div>
  <div class="status">Ricerca completata · 2.848 record esaminati · 46 studi inclusi
  (4 RCT, 38 controllati) · certezza alta 2 / moderata 40 / bassa 4</div>
</div>
"""


TEMATICA_COVER_HTML = f"""
<div class="cover">
  <div class="kicker">Rapporto di ricerca · Revisione tematica</div>
  <h1>Orientamento scolastico e professionale<br/>Competenze, transizioni, intelligenza artificiale e sostenibilità</h1>
  <div class="subtitle">Revisione sistematica della letteratura con mappatura delle evidenze
  e sintesi narrativa · A cura di Daniele Dragoni</div>
  <div class="meta">Data della ricerca: 19/07/2026 &nbsp;|&nbsp; Aggiornato al {TODAY}</div>
  <div class="status-label">Stato del progetto</div>
  <div class="status">Ricerca completata · 878 contributi mappati (OpenAlex, Semantic Scholar,
  Crossref, CORE) · nucleo di sintesi verificato di 36 fonti · 6 profili tematici e 57 query documentate</div>
</div>
"""

QUERY_COVER_HTML = f"""
<div class="cover">
  <div class="kicker">Documento tecnico · Registro delle ricerche</div>
  <h1>Query complete<br/>delle 4 ricerche</h1>
  <div class="subtitle">Raccolta integrale di tutte le query eseguite nelle quattro ricerche
  dell'Osservatorio: Internazionale, Empirica Italiana, Mappa Editoriale, Revisione Tematica</div>
  <div class="meta">Periodo di osservazione: 2000–2026 &nbsp;|&nbsp; Aggiornato al {TODAY}</div>
  <div class="status-label">Stato del progetto</div>
  <div class="status">103+ operazioni documentate · 4 ricerche · OpenAlex, ERIC, Semantic Scholar,
  Crossref, CORE, Google Books · citation chasing · letteratura grigia</div>
</div>
"""


def render_report(md_path: Path, cover_html: str, header: str) -> bytes:
    md_text = md_path.read_text(encoding="utf-8")
    body = markdown.markdown(md_text, extensions=["tables"])
    css = CSS.replace("__HEADER__", header)
    html = f"<style>{css}</style>{cover_html}{body}"
    return HTML(string=html, base_url=str(REPORTS)).write_pdf()


def render_master_summary() -> bytes:
    return render_report(
        MASTER_MD, COVER_HTML, "Osservatorio Linee guida per l'orientamento · Rapporto Master"
    )


def set_metadata(writer: PdfWriter, title: str, subject: str) -> None:
    writer.add_metadata(
        {
            "/Title": title,
            "/Author": AUTHOR,
            "/Subject": subject,
            "/Creator": "scripts/build_pdfs.py (WeasyPrint + pypdf)",
        }
    )


def write_with_metadata(src: Path, canonical: str, title: str, subject: str) -> None:
    reader = PdfReader(BytesIO(src.read_bytes()))
    writer = PdfWriter()
    writer.append(reader)
    set_metadata(writer, title, subject)
    for dest in (PUBLIC / canonical, DOCS / canonical):
        with dest.open("wb") as fh:
            writer.write(fh)


def write_generated(pdf: bytes, name: str, title: str, subject: str) -> None:
    writer = PdfWriter()
    writer.append(PdfReader(BytesIO(pdf)))
    set_metadata(writer, title, subject)
    for dest in (PUBLIC / name, DOCS / name):
        with dest.open("wb") as fh:
            writer.write(fh)


def build_master(summary_pdf: bytes, rev_pdf: bytes, mappa_pdf: bytes, dest: Path) -> None:
    writer = PdfWriter()
    writer.append(PdfReader(BytesIO(summary_pdf)), outline_item="Sintesi esecutiva (Rapporto Master)")
    writer.append(
        PdfReader(BytesIO(rev_pdf)), outline_item="Appendice A · Review sistematica integrata (Studi 1–3)"
    )
    writer.append(
        PdfReader(str(SOURCES["area2"][0])), outline_item="Appendice B · Studio 2 — Ricerca empirica italiana"
    )
    writer.append(
        PdfReader(BytesIO(mappa_pdf)), outline_item="Appendice C · Studio 3 — Mappa editoriale e normativa"
    )
    set_metadata(writer, MASTER_TITLE, MASTER_SUBJECT)
    with dest.open("wb") as fh:
        writer.write(fh)


def main() -> int:
    for key, (src, *_rest) in SOURCES.items():
        if not src.exists():
            print(f"ERRORE: sorgente mancante per '{key}': {src}", file=sys.stderr)
            return 1

    BUILD.mkdir(exist_ok=True)
    PUBLIC.mkdir(parents=True, exist_ok=True)

    summary_pdf = render_master_summary()
    (BUILD / "master_sintesi.pdf").write_bytes(summary_pdf)

    header_base = "Osservatorio Linee guida per l'orientamento"
    rev_pdf = render_report(REV_MD, REV_COVER_HTML, f"{header_base} · Review sistematica integrata")
    mappa_pdf = render_report(MAPPA_MD, MAPPA_COVER_HTML, f"{header_base} · Mappa editoriale")
    intl_pdf = render_report(INTL_MD, INTL_COVER_HTML, f"{header_base} · Ricerca Internazionale")
    tematica_pdf = render_report(
        TEMATICA_MD, TEMATICA_COVER_HTML, f"{header_base} · Revisione sistematica tematica"
    )
    query_pdf = render_report(
        QUERY_MD, QUERY_COVER_HTML, f"{header_base} · Query 4 ricerche"
    )

    build_master(summary_pdf, rev_pdf, mappa_pdf, PUBLIC / MASTER_NAME)
    (DOCS / MASTER_NAME).write_bytes((PUBLIC / MASTER_NAME).read_bytes())

    write_generated(rev_pdf, REV_NAME, REV_TITLE, REV_SUBJECT)
    write_generated(mappa_pdf, MAPPA_NAME, MAPPA_TITLE, MAPPA_SUBJECT)
    write_generated(intl_pdf, INTL_NAME, INTL_TITLE, INTL_SUBJECT)
    write_generated(tematica_pdf, TEMATICA_NAME, TEMATICA_TITLE, TEMATICA_SUBJECT)
    write_generated(query_pdf, QUERY_NAME, QUERY_TITLE, QUERY_SUBJECT)

    for src, canonical, title, subject in SOURCES.values():
        write_with_metadata(src, canonical, title, subject)

    removed = []
    for name in OBSOLETE:
        target = PUBLIC / name
        if target.exists():
            target.unlink()
            removed.append(name)

    print(f"{'File':62} {'Pagine':>6} {'KB':>7}")
    for name in [MASTER_NAME, INTL_NAME, REV_NAME, MAPPA_NAME, TEMATICA_NAME, QUERY_NAME] + [c for _, c, *_ in SOURCES.values()]:
        path = PUBLIC / name
        pages = len(PdfReader(str(path)).pages)
        print(f"{name:62} {pages:>6} {path.stat().st_size // 1024:>7}")
    if removed:
        print("\nAlias rimossi da site/public/:")
        for name in removed:
            print(f"  - {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
