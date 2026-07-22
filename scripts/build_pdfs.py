#!/usr/bin/env python3
"""Pipeline PDF dell'Osservatorio orientamento.

- Rigenera il Rapporto Master v2.3 da docs/reports/rapporto_master_v2.3.md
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

MASTER_MD = REPORTS / "rapporto_master_v2.3.md"

# (file sorgente in docs/, nome canonico in site/public/, titolo, soggetto)
SOURCES = {
    "integrata": (
        DOCS / "review_sistematica_completa.pdf",
        "review_sistematica_completa.pdf",
        "Review sistematica integrata · Orientamento scolastico e universitario (v2.3)",
        "Evidenza internazionale 2000–2026 (46 studi) e contesto italiano 2020–2026 (24 studi), con mappa rapid-evidence 2018–2025",
    ),
    "area2": (
        DOCS
        / "Systematic_Review_20260322_120000_Efficacia_degli_orientamenti_s_openalex_semantic_scholar_career_development_assessment_REVISED.pdf",
        "Rapporto_Ricerca_Italiana.pdf",
        "Rapporto Area 2 · Revisione sistematica della ricerca empirica italiana (v2.3)",
        "24 studi empirici italiani 2020–2026 (OpenAlex e Semantic Scholar), edizione REVISED",
    ),
    "area3": (
        DOCS / "Rapporto_linee_guida_orientamento_v2.3.pdf",
        "Rapporto_Mappa_Editoriale.pdf",
        "Rapporto Area 3 · Mappa della produzione editoriale e normativa italiana (v2.3)",
        "71 pubblicazioni e 12 fonti grigie 2018–2025, pre/post D.M. 328/2022, audit 94 DOI",
    ),
    "storico": (
        DOCS / "Rapporto_linee_guida_orientamento_v2.2.pdf",
        "Rapporto_Mappa_Editoriale_Storico.pdf",
        "Le pubblicazioni sull'orientamento prima e dopo il D.M. 328/2022 (v2.2, storico)",
        "Edizione precedente del rapporto dell'Osservatorio (31 pagine)",
    ),
}

MASTER_NAME = "Rapporto_Master_Unificato_Orientamento.pdf"
MASTER_TITLE = "Rapporto Master Unificato · I 3 Pilastri della Ricerca sull'Orientamento (v2.3)"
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

CSS = """
@page {
  size: A4;
  margin: 22mm 20mm 20mm 20mm;
  @top-center {
    content: "Osservatorio Linee guida per l'orientamento · Rapporto Master v2.3";
    font-family: "DejaVu Sans"; font-size: 7.5pt; color: #6b7280;
  }
  @bottom-right {
    content: "Pag. " counter(page) " di " counter(pages);
    font-family: "DejaVu Sans"; font-size: 7.5pt; color: #6b7280;
  }
}
@page cover { margin: 0; @top-center { content: none } @bottom-right { content: none } }

body { font-family: "DejaVu Sans"; font-size: 9.5pt; line-height: 1.5; color: #1f2937; }

.cover {
  page: cover;
  height: 297mm; width: 210mm;
  box-sizing: border-box; padding: 30mm 24mm;
  background: #f8fafc;
  display: flex; flex-direction: column;
  page-break-after: always;
}
.cover .kicker { font-size: 10pt; letter-spacing: 2.5px; color: #1d4ed8; font-weight: bold; text-transform: uppercase; }
.cover h1 { font-size: 25pt; line-height: 1.2; margin: 10mm 0 4mm; color: #111827; }
.cover .subtitle { font-size: 11.5pt; color: #374151; margin-bottom: 14mm; }
.cover .rule { border: none; border-top: 2.5pt solid #1d4ed8; width: 30mm; margin: 0 0 8mm; }

.kpis { display: flex; gap: 4mm; margin-top: 6mm; }
.kpi {
  flex: 1; border: 0.6pt solid #d1d5db; border-top: 2pt solid #1d4ed8;
  background: #ffffff; padding: 5mm 4mm; border-radius: 2mm;
}
.kpi .value { font-size: 15pt; font-weight: bold; color: #111827; }
.kpi .label { font-size: 8pt; font-weight: bold; color: #374151; margin-top: 1.5mm; }
.kpi .detail { font-size: 7.5pt; color: #6b7280; margin-top: 1mm; }

.cover .meta { margin-top: auto; font-size: 9pt; color: #4b5563; }
.cover .meta strong { color: #111827; }

h1 { font-size: 15pt; color: #111827; margin: 8mm 0 3mm; }
h2 { font-size: 12pt; color: #1d4ed8; margin: 7mm 0 2.5mm; page-break-after: avoid; }
p, li { text-align: justify; }
blockquote {
  margin: 4mm 0; padding: 3mm 5mm; background: #eff6ff;
  border-left: 2.5pt solid #1d4ed8; page-break-inside: avoid;
}
blockquote p { margin: 0; }
table { border-collapse: collapse; width: 100%; margin: 4mm 0; font-size: 8.5pt; page-break-inside: avoid; }
th, td { border: 0.5pt solid #d1d5db; padding: 2mm 2.5mm; text-align: left; vertical-align: top; }
th { background: #f3f4f6; color: #111827; }
ul, ol { padding-left: 6mm; }
"""

COVER_HTML = f"""
<div class="cover">
  <div class="kicker">Osservatorio Linee guida per l'orientamento</div>
  <h1>Rapporto Master Unificato<br/>I 3 Pilastri della Ricerca sull'Orientamento</h1>
  <hr class="rule"/>
  <div class="subtitle">Integrazione unificata ordinata: Pilastro 1 (Ricerca Internazionale),
  Pilastro 2 (Ricerca Italiana) e Pilastro 3 (Mappa della Produzione Editoriale e Normativa Italiana).</div>
  <div class="kpis">
    <div class="kpi"><div class="value">46 studi</div><div class="label">Ricerca internazionale</div><div class="detail">4 RCT, 38 controllati</div></div>
    <div class="kpi"><div class="value">24 studi</div><div class="label">Ricerca italiana</div><div class="detail">1 solo studio controllato</div></div>
    <div class="kpi"><div class="value">105 pubbl.</div><div class="label">Mappa editoriale Italia</div><div class="detail">+130,2% media annua (corpus integrato)</div></div>
    <div class="kpi"><div class="value">15,5–22,4%</div><div class="label">Legame diretto/sostanziale</div><div class="detail">9–13 su 58 documenti post 2023–2025</div></div>
  </div>
  <div class="meta">
    <strong>Versione 2.3 integrata</strong> · rigenerato il {TODAY}<br/>
    Sintesi esecutiva con i tre rapporti integrali in appendice (A · B · C)
  </div>
</div>
"""


def render_master_summary() -> bytes:
    md_text = MASTER_MD.read_text(encoding="utf-8")
    body = markdown.markdown(md_text, extensions=["tables"])
    html = f"<style>{CSS}</style>{COVER_HTML}{body}"
    return HTML(string=html, base_url=str(REPORTS)).write_pdf()


def set_metadata(writer: PdfWriter, title: str, subject: str) -> None:
    writer.add_metadata(
        {
            "/Title": title,
            "/Author": AUTHOR,
            "/Subject": subject,
            "/Creator": "scripts/build_pdfs.py (WeasyPrint + pypdf)",
        }
    )


def write_with_metadata(src: Path, dest: Path, title: str, subject: str) -> None:
    reader = PdfReader(str(src))
    writer = PdfWriter()
    writer.append(reader)
    set_metadata(writer, title, subject)
    with dest.open("wb") as fh:
        writer.write(fh)


def build_master(summary_pdf: bytes, dest: Path) -> None:
    writer = PdfWriter()
    summary = PdfReader(BytesIO(summary_pdf))
    writer.append(summary, outline_item="Sintesi esecutiva (Rapporto Master v2.3)")
    appendices = [
        ("Appendice A · Review sistematica integrata", SOURCES["integrata"][0]),
        ("Appendice B · Area 2 — Ricerca empirica italiana", SOURCES["area2"][0]),
        ("Appendice C · Area 3 — Mappa editoriale e normativa", SOURCES["area3"][0]),
    ]
    for label, src in appendices:
        writer.append(PdfReader(str(src)), outline_item=label)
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
    (BUILD / "master_sintesi_v2.3.pdf").write_bytes(summary_pdf)

    build_master(summary_pdf, PUBLIC / MASTER_NAME)
    for src, canonical, title, subject in SOURCES.values():
        write_with_metadata(src, PUBLIC / canonical, title, subject)

    removed = []
    for name in OBSOLETE:
        target = PUBLIC / name
        if target.exists():
            target.unlink()
            removed.append(name)

    print(f"{'File':62} {'Pagine':>6} {'KB':>7}")
    for name in [MASTER_NAME] + [c for _, c, *_ in SOURCES.values()]:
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
