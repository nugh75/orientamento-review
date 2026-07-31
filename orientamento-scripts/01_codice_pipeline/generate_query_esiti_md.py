import json, glob, os
import pandas as pd
from collections import Counter

print("Starting generation script...")

# 1. Load Queries
query_data = {}
query_files = [
    ("queries_osservatorio_2026-07-23.csv", "Osservatorio Bibliografico Generale (OpenAlex / Crossref)"),
    ("queries_scuole_associazioni_2026-07-23.csv", "Scuole, Associazioni e Riviste Pedagogiche Italiane"),
    ("queries_autori_italiani_2026-07-23.csv", "Autori Italiani e SBN / ERIC"),
    ("queries_dm_orientamento_2026-07-23.csv", "Decreti Ministeriali e Riforma (D.M. 328/2022)"),
    ("queries_orientamento_2026-07-23.csv", "Orientamento Scolastico Generale")
]

for fname, desc in query_files:
    fpath = os.path.join("02_query_input", fname)
    if os.path.exists(fpath):
        df = pd.read_csv(fpath)
        query_data[fname] = {
            "desc": desc,
            "df": df
        }

# 2. Load Categories taxonomy
cat_path = "03_risultati_ricerche/results_queries_osservatorio.checked.categorized.categories_2026-07-23.json"
categories_taxonomy = {}
if os.path.exists(cat_path):
    with open(cat_path) as fp:
        categories_taxonomy = json.load(fp)

# 3. Load Master Validated
mv_path = "05_analisi_e_sintesi/master_validated_2026-07-23.json"
master_validated = []
if os.path.exists(mv_path):
    with open(mv_path) as fp:
        master_validated = json.load(fp)

# 4. Load Themes
themes_path = "05_analisi_e_sintesi/themes_2026-07-23.json"
themes_data = {}
if os.path.exists(themes_path):
    with open(themes_path) as fp:
        themes_data = json.load(fp)

# 5. Load Societa Pedagogiche
soc_ped_path = "04_ricerca_societa_pedagogiche/contributi_societa_pedagogiche_2026-07-23.csv"
soc_ped_df = None
if os.path.exists(soc_ped_path):
    soc_ped_df = pd.read_csv(soc_ped_path)

print(f"Loaded {len(query_data)} query files, {len(master_validated)} master validated items, {len(themes_data)} theme clusters.")

