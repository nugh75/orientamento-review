#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

if [[ -f ".venv/bin/python" ]]; then
    PYTHON=".venv/bin/python"
elif [[ -f "../.venv/bin/python" ]]; then
    PYTHON="../.venv/bin/python"
else
    PYTHON="python3"
fi

# Conta i record CSV (non le righe: gli abstract contengono newline)
count_rows() {
    "$PYTHON" -c 'import csv,sys; print(max(sum(1 for _ in csv.reader(open(sys.argv[1], newline="", encoding="utf-8"))) - 1, 0))' "$1" 2>/dev/null || echo 0
}

# Chiede il modello Ollama una volta sola (menu su stderr, scelta su stdout)
pick_model() {
    "$PYTHON" "$SCRIPT_DIR/ollama_utils.py"
}

echo ""
echo "============================================"
echo "DOWNLOAD ARTICOLI"
echo "============================================"
echo " 1) Ricerca + controllo AI + categorizzazione (completo)"
echo " 2) Solo controllo AI su risultati già scaricati"
echo " 3) Solo categorizzazione su risultati già verificati"
echo ""

read -rp "Scegli (1-3): " mode
if [[ "$mode" != "1" && "$mode" != "2" && "$mode" != "3" ]]; then
    echo "Scelta non valida."
    exit 1
fi

# --- Solo controllo ---
if [[ "$mode" == "2" ]]; then
    CHECKED_FILES=()
    while IFS= read -r f; do
        [[ -n "$f" ]] && CHECKED_FILES+=("$f")
    done < <(find "$SCRIPT_DIR" -maxdepth 1 -name "results_*.csv" ! -name "*checked*" -exec basename {} \; | sort)
    if [[ ${#CHECKED_FILES[@]} -eq 0 ]]; then
        echo "Nessun results_*.csv trovato. Esegui prima il download."
        exit 1
    fi
    echo ""
    echo "CSV di risultati disponibili:"
    echo "------------------------------"
    for i in "${!CHECKED_FILES[@]}"; do
        n_rows=$(count_rows "$SCRIPT_DIR/${CHECKED_FILES[$i]}")
        printf "  %2d) %-50s (%d articoli)\n" "$((i + 1))" "${CHECKED_FILES[$i]}" "$n_rows"
    done
    echo ""
    read -rp "Scegli il numero (1-${#CHECKED_FILES[@]}): " choice
    if ! [[ "$choice" =~ ^[0-9]+$ ]] || (( choice < 1 || choice > ${#CHECKED_FILES[@]} )); then
        echo "Scelta non valida."
        exit 1
    fi
    RESULTS_CSV="$SCRIPT_DIR/${CHECKED_FILES[$choice - 1]}"
    MODEL=$(pick_model)
    $PYTHON "$SCRIPT_DIR/check_articles.py" "$RESULTS_CSV" --model "$MODEL"
    echo ""
    echo ">>> RAPPORTO FINALE"
    $PYTHON "$SCRIPT_DIR/report.py" "${RESULTS_CSV%.csv}.checked.csv" --model "$MODEL"
    echo ""
    echo "COMPLETATO"
    exit 0
fi

# --- Solo categorizzazione ---
if [[ "$mode" == "3" ]]; then
    CHECKED_FILES=()
    while IFS= read -r f; do
        [[ -n "$f" ]] && CHECKED_FILES+=("$f")
    done < <(find "$SCRIPT_DIR" -maxdepth 1 -name "results_*checked.csv" ! -name "*categorized*" -exec basename {} \; | sort)
    if [[ ${#CHECKED_FILES[@]} -eq 0 ]]; then
        echo "Nessun results_*checked.csv trovato. Esegui prima il controllo AI."
        exit 1
    fi
    echo ""
    echo "CSV verificati disponibili:"
    echo "----------------------------"
    for i in "${!CHECKED_FILES[@]}"; do
        n_rows=$(count_rows "$SCRIPT_DIR/${CHECKED_FILES[$i]}")
        printf "  %2d) %-50s (%d articoli)\n" "$((i + 1))" "${CHECKED_FILES[$i]}" "$n_rows"
    done
    echo ""
    read -rp "Scegli il numero (1-${#CHECKED_FILES[@]}): " choice
    if ! [[ "$choice" =~ ^[0-9]+$ ]] || (( choice < 1 || choice > ${#CHECKED_FILES[@]} )); then
        echo "Scelta non valida."
        exit 1
    fi
    CHECKED_CSV="$SCRIPT_DIR/${CHECKED_FILES[$choice - 1]}"
    MODEL=$(pick_model)
    $PYTHON "$SCRIPT_DIR/categorize.py" "$CHECKED_CSV" --model "$MODEL"
    echo ""
    echo ">>> RAPPORTO FINALE"
    $PYTHON "$SCRIPT_DIR/report.py" "${CHECKED_CSV%.csv}.categorized.csv" --model "$MODEL"
    echo ""
    echo "COMPLETATO"
    exit 0
fi

# --- Flusso completo ---
CSV_FILES=()
while IFS= read -r f; do
    [[ -n "$f" ]] && CSV_FILES+=("$f")
done < <(find "$SCRIPT_DIR" -maxdepth 1 -name "*.csv" ! -name "*results*" ! -name "*checked*" -exec basename {} \; | sort)

if [[ ${#CSV_FILES[@]} -eq 0 ]]; then
    echo "Nessun CSV di query trovato in $SCRIPT_DIR/"
    exit 1
fi

echo ""
echo "CSV di query disponibili:"
echo "--------------------------"
for i in "${!CSV_FILES[@]}"; do
    n_rows=$(count_rows "$SCRIPT_DIR/${CSV_FILES[$i]}")
    printf "  %2d) %-40s (%d query)\n" "$((i + 1))" "${CSV_FILES[$i]}" "$n_rows"
done
echo ""

read -rp "Scegli il numero del CSV (1-${#CSV_FILES[@]}): " choice
if ! [[ "$choice" =~ ^[0-9]+$ ]] || (( choice < 1 || choice > ${#CSV_FILES[@]} )); then
    echo "Scelta non valida."
    exit 1
fi

INPUT_CSV="$SCRIPT_DIR/${CSV_FILES[$choice - 1]}"
BASE_NAME="${CSV_FILES[$choice - 1]%.csv}"
OUTPUT_CSV="$SCRIPT_DIR/results_${BASE_NAME}.csv"

RESUME=""
if [[ -f "$OUTPUT_CSV" ]]; then
    echo ""
    read -rp "$OUTPUT_CSV esiste già. Riprendere da dove si era interrotto? (S/n): " do_resume
    if [[ ! "$do_resume" =~ ^[nN] ]]; then
        RESUME="--resume"
    fi
fi

echo ""
read -rp "Scaricare i PDF? (s/N): " do_pdf
DO_DOWNLOAD="--no-download"
if [[ "$do_pdf" =~ ^[sSyY] ]]; then
    DO_DOWNLOAD=""
fi

read -rp "Eseguire controllo pertinenza AI dopo il download? (S/n): " do_check
NO_CHECK=""
if [[ "$do_check" =~ ^[nN] ]]; then
    NO_CHECK=1
fi

echo ""
echo "============================================"
echo "Input    : $INPUT_CSV"
echo "Output   : $OUTPUT_CSV"
echo "PDF      : $([ -z "$DO_DOWNLOAD" ] && echo sì || echo no)"
echo "Check AI : $([ -z "$NO_CHECK" ] && echo sì || echo no)"
echo "Resume   : $([ -n "$RESUME" ] && echo sì || echo no)"
echo "============================================"
echo ""

echo ">>> FASE 1: Ricerca e download articoli"
$PYTHON "$SCRIPT_DIR/download_articles.py" "$INPUT_CSV" --output "$OUTPUT_CSV" $DO_DOWNLOAD $RESUME

REPORT_INPUT="$OUTPUT_CSV"
MODEL=""
if [[ -z "${NO_CHECK:-}" ]]; then
    MODEL=$(pick_model)
    echo ""
    echo ">>> FASE 2: Controllo pertinenza e doppioni con AI"
    $PYTHON "$SCRIPT_DIR/check_articles.py" "$OUTPUT_CSV" --model "$MODEL"
    CHECKED_CSV="${OUTPUT_CSV%.csv}.checked.csv"
    echo ""
    echo ">>> FASE 3: Categorizzazione metodologica e tematica"
    $PYTHON "$SCRIPT_DIR/categorize.py" "$CHECKED_CSV" --model "$MODEL"
    REPORT_INPUT="${CHECKED_CSV%.csv}.categorized.csv"
fi

echo ""
echo ">>> RAPPORTO FINALE"
REPORT_ARGS=(--queries "$INPUT_CSV")
[[ -n "$MODEL" ]] && REPORT_ARGS+=(--model "$MODEL")
$PYTHON "$SCRIPT_DIR/report.py" "$REPORT_INPUT" "${REPORT_ARGS[@]}"

echo ""
echo "============================================"
echo "COMPLETATO"
echo "Output CSV         : $OUTPUT_CSV"
if [[ -z "$NO_CHECK" ]]; then
    echo "Output verificato  : $CHECKED_CSV"
    echo "Output categorizzato: ${CHECKED_CSV%.csv}.categorized.csv"
fi
echo "Rapporto           : $SCRIPT_DIR/report_$(basename "$REPORT_INPUT" | cut -d. -f1).md"
echo "============================================"
