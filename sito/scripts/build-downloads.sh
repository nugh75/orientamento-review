#!/usr/bin/env bash
# Rigenera il DOCX e il PDF scaricabili a partire dal rapporto HTML, che dopo
# l'introduzione dell'editor è la fonte di verità del testo.
#
#   ./scripts/build-downloads.sh            # versione letta da site-data.json
#   ./scripts/build-downloads.sh v40        # versione esplicita
#
# Catena: pandoc produce il DOCX applicando gli stili di un documento di
# riferimento, LibreOffice lo converte in PDF. È la stessa usata per le edizioni
# precedenti, che risultano infatti prodotte da LibreOffice Writer.
set -euo pipefail

cd "$(dirname "$0")/.."

for cmd in pandoc soffice python3; do
  command -v "$cmd" >/dev/null || { echo "manca $cmd" >&2; exit 1; }
done

VERSIONE="${1:-$(python3 -c 'import json; print(json.load(open("src/data/site-data.json"))["meta"]["version"])')}"
DATA=$(date +%Y-%m-%d)
# Quante edizioni restano scaricabili dal sito.
EDIZIONI_TENUTE=4
SORGENTE="public/data/report.html"
USCITA="public/downloads"
# Data e versione nel nome: ogni edizione resta distinguibile e archiviata.
NOME="review_orientamento_${DATA}_${VERSIONE}"

# Documento di riferimento per gli stili: l'ultimo DOCX disponibile. Viene
# copiato a parte perché la generazione potrebbe sovrascriverlo.
# Il glob copre anche le edizioni storiche, che portano DM328 nel nome.
RIFERIMENTO=$(ls -1t "$USCITA"/review_orientamento_*.docx 2>/dev/null | head -1 || true)
TEMP=$(mktemp -d)
trap 'rm -rf "$TEMP"' EXIT

PANDOC_ARGS=(--from html --to docx --resource-path=public
  --metadata title="Review sistematica sull’orientamento")
if [[ -n $RIFERIMENTO ]]; then
  cp "$RIFERIMENTO" "$TEMP/riferimento.docx"
  PANDOC_ARGS+=(--reference-doc="$TEMP/riferimento.docx")
  echo "stili da: $RIFERIMENTO"
fi

echo "→ DOCX"
pandoc "$SORGENTE" "${PANDOC_ARGS[@]}" -o "$TEMP/$NOME.docx"

echo "→ PDF"
# Profilo LibreOffice isolato: evita il conflitto con una sessione interattiva
# aperta e permette l'esecuzione non presidiata da systemd.
soffice --headless -env:UserInstallation="file://$TEMP/profilo" \
  --convert-to pdf --outdir "$TEMP" "$TEMP/$NOME.docx" >/dev/null 2>&1

[[ -s "$TEMP/$NOME.pdf" ]] || { echo "conversione PDF fallita" >&2; exit 1; }

mv "$TEMP/$NOME.docx" "$TEMP/$NOME.pdf" "$USCITA/"

# Manifest letto a runtime dalla vista Download: i nomi cambiano a ogni
# edizione, i collegamenti no. Tiene le quattro edizioni più recenti e cancella
# le eccedenze fra quelle generate; le edizioni storiche non vengono toccate.
python3 - "$USCITA" "$EDIZIONI_TENUTE" <<'PY'
import json, re, subprocess, sys
from datetime import datetime
from pathlib import Path

uscita, tenute = Path(sys.argv[1]), int(sys.argv[2])
MESI = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
DATATA = re.compile(r"^review_orientamento_(\d{4}-\d{2}-\d{2})_(v[\w.]+)$")
STORICA = re.compile(r"^review_orientamento_DM328_(v[\w.]+)$")


def info(pdf):
    """Pagine e istante di creazione, letti dal PDF stesso."""
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    pagine = next((int(r.split()[1]) for r in out.splitlines() if r.startswith("Pages:")), 0)
    creato = None
    for riga in out.splitlines():
        if riga.startswith("CreationDate:"):
            p = riga.split()
            try:
                creato = datetime(int(p[5]), MESI.index(p[2]) + 1, int(p[3]),
                                  *map(int, p[4].split(":")))
            except (ValueError, IndexError):
                creato = None
    return pagine, creato or datetime.fromtimestamp(pdf.stat().st_mtime)


edizioni = []
for pdf in uscita.glob("review_orientamento_*.pdf"):
    docx = pdf.with_suffix(".docx")
    if not docx.exists():
        continue
    base = pdf.stem
    if m := DATATA.match(base):
        data, versione, generata = m.group(1), m.group(2), True
    elif m := STORICA.match(base):
        versione, generata = m.group(1), False
        data = None
    else:
        continue
    pagine, creato = info(pdf)
    edizioni.append({
        "pdf": pdf.name, "docx": docx.name, "versione": versione,
        "data": data or creato.strftime("%Y-%m-%d"), "pagine": pagine,
        "_creato": creato, "_generata": generata,
    })

# La data nel nome è l'informazione voluta; l'istante di creazione dirime le
# edizioni storiche, che nel nome non ce l'hanno.
edizioni.sort(key=lambda e: (e["data"], e["_creato"]), reverse=True)

# Le eccedenze generate vengono rimosse; le storiche restano sul disco.
for e in edizioni[tenute:]:
    if e["_generata"]:
        (uscita / e["pdf"]).unlink(missing_ok=True)
        (uscita / e["docx"]).unlink(missing_ok=True)
        print(f"rimossa edizione eccedente: {e['pdf']}")

edizioni = [{k: v for k, v in e.items() if not k.startswith("_")} for e in edizioni[:tenute]]
manifest = {**edizioni[0], "precedenti": edizioni[1:]}
(uscita / "ultima-edizione.json").write_text(
    json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(f"corrente: {manifest['pdf']} ({manifest['pagine']} pagine)")
for e in manifest["precedenti"]:
    print(f"  precedente: {e['pdf']} — {e['versione']} del {e['data']}, {e['pagine']} pagine")
PY

echo
echo "prodotti in $USCITA:"
ls -la "$USCITA/$NOME.docx" "$USCITA/$NOME.pdf"
