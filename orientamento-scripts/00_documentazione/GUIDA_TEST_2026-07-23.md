# Guida test — nuovi motori ERIC e OPAC SBN

Bundle per provare i motori dal tuo computer (rete diversa). Qui non c'è la venv:
crea un ambiente e installa le dipendenze.

## Setup

```bash
cd orientamento-scripts
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

Windows: usa `.venv\Scripts\python` al posto di `.venv/bin/python`.

## 1. Test ERIC (veloce, API ufficiale gratis)

```bash
.venv/bin/python - <<'PY'
import sys; sys.path.insert(0,'.')
import download_articles as d
row={'engine':'eric','query':'career guidance secondary school',
     'max_results':'5','oa_only':'false','year_from':'2018','year_to':'2026','params':'{}'}
for r in d.query_eric(row):
    print(r['year'], '|', r['title'][:60], '| pdf:', bool(r['oa_pdf_url']))
PY
```

Atteso: 5 righe con titolo/anno. Se errore rete → il tuo firewall blocca `api.ies.ed.gov`.

## 2. Test OPAC SBN (DA VERIFICARE)

```bash
.venv/bin/python - <<'PY'
import sys; sys.path.insert(0,'.')
import download_articles as d
row={'engine':'sbn','query':'Margottini orientamento',
     'max_results':'5','oa_only':'false','year_from':'','year_to':'','params':'{}'}
res=d.query_sbn(row)
print('record:', len(res))
for r in res: print(r['year'], '|', r['authors'][:40], '|', r['title'][:55])
PY
```

**Se torna 0 record ma senza errore**: SBN probabilmente risponde in **UNIMARC**, non
MARC21. Salva il grezzo e mandamelo per aggiungere il parser giusto:

```bash
.venv/bin/python - <<'PY'
import urllib.request, urllib.parse
qs=urllib.parse.urlencode({'version':'1.1','operation':'searchRetrieve',
    'query':'cql.serverChoice all "Margottini"','maximumRecords':2,'recordSchema':'marcxml'})
url='https://opac.sbn.it/c/sru?'+qs
open('sbn_raw.xml','wb').write(urllib.request.urlopen(url,timeout=30).read())
print('salvato sbn_raw.xml — mandami questo file')
PY
```

Se anche l'URL dà errore, l'endpoint SRU di SBN è cambiato: serve trovare quello nuovo.

## 3. Pipeline completa (quando i motori vanno)

```bash
# scarica le query mirate autori italiani (ERIC + SBN)
.venv/bin/python download_articles.py queries_autori_italiani.csv \
    --output results_autori.csv --no-download

# controllo pertinenza (serve Ollama; cambia OLLAMA_BASE_URL se necessario)
.venv/bin/python check_articles.py results_autori.csv --model qwen3.5:9b
```

Ollama: di default punta a `http://192.168.129.14:11434`.

```bash
export OLLAMA_BASE_URL=http://192.168.129.14:11434
export OLLAMA_MODEL=qwen3.5:9b     # o un modello che hai
```

## 4. Test del report (offline, senza rete)

C'è un campione di 80 articoli già catalogati:

```bash
.venv/bin/python report.py results_sample.checked.categorized.csv --model qwen3.5:9b
# genera report_results_sample.md con tutte le sezioni (sintesi, incrocio, Italia, APA)
```

## File nel bundle

| File | Cosa |
|---|---|
| `download_articles.py` | Fase 1 — motori: openalex, crossref, semanticscholar, **eric**, **sbn** |
| `check_articles.py` | Fase 2 — pertinenza + doppioni + problemi (Ollama) |
| `categorize.py` | Fase 3 — metodologia + temi (Ollama) |
| `report.py` | Fase 4 — rapporto Markdown esteso |
| `scholar_author.py` | Extra — singolo autore su Google Scholar |
| `ollama_utils.py` | Scelta modello + chiamate no-think |
| `run.sh` | Runner interattivo (Linux/Mac) |
| `queries_autori_italiani.csv` | Query ERIC + SBN mirate |
| `queries_osservatorio.csv` | Le 85 query dell'osservatorio |
| `results_sample.checked.categorized.csv` | 80 articoli catalogati per testare il report |
| `README.md`, `comandi.md` | Documentazione |
