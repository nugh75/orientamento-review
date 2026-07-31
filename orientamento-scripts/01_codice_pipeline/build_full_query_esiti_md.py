import json, glob, os
import pandas as pd
from collections import Counter

print("Starting generation of DATI_RICERCA_QUERY_ESITI_E_CLASSIFICAZIONI.md...")

# 1. Load Queries
query_data = {}
query_files_list = [
    ("queries_osservatorio_2026-07-23.csv", "2.1 Osservatorio Bibliografico Generale (85 Query)"),
    ("queries_scuole_associazioni_2026-07-23.csv", "2.2 Scuole, Associazioni e Riviste Pedagogiche Italiane (24 Query)"),
    ("queries_autori_italiani_2026-07-23.csv", "2.3 Autori Italiani e Fonti SBN / ERIC (14 Query)"),
    ("queries_dm_orientamento_2026-07-23.csv", "2.4 Decreti Ministeriali e Riforma D.M. 328/2022 (7 Query)"),
    ("queries_orientamento_2026-07-23.csv", "2.5 Orientamento Scolastico Generale (5 Query)")
]

# 2. Load Categories taxonomy
cat_path = "03_risultati_ricerche/results_queries_osservatorio.checked.categorized.categories_2026-07-23.json"
categories_taxonomy = {}
if os.path.exists(cat_path):
    with open(cat_path, encoding="utf-8") as fp:
        categories_taxonomy = json.load(fp)

# 3. Load Master Validated
mv_path = "05_analisi_e_sintesi/master_validated_2026-07-23.json"
master_validated = []
if os.path.exists(mv_path):
    with open(mv_path, encoding="utf-8") as fp:
        master_validated = json.load(fp)

# 4. Load Themes
themes_path = "05_analisi_e_sintesi/themes_2026-07-23.json"
themes_data = {}
if os.path.exists(themes_path):
    with open(themes_path, encoding="utf-8") as fp:
        themes_data = json.load(fp)

# 5. Load Societa Pedagogiche
soc_ped_path = "04_ricerca_societa_pedagogiche/contributi_societa_pedagogiche_2026-07-23.csv"
soc_ped_df = None
if os.path.exists(soc_ped_path):
    soc_ped_df = pd.read_csv(soc_ped_path)

md = []

# Header
md.append("# Report Integrale dei Dati di Ricerca, Query, Esiti e Classificazioni")
md.append("### Osservatorio sull'Orientamento Scolastico e Professionale — Revisione Sistematica e Evidence Map (D.M. 328/2022)")
md.append("**Data di generazione:** 24 Luglio 2026  ")
md.append("**Ambito:** Orientamento scolastico, universitario e professionale, Didattica orientativa, E-Portfolio, Docente Tutor, Docente Orientatore, PCTO, Transizioni e Modelli teorici  ")
md.append("\n---\n")

# TOC
md.append("## Indice del Documento")
md.append("1. [Architettura Metodologica e Catena di Produzione](#1-architettura-metodologica-e-catena-di-produzione)")
md.append("2. [Censimento Completo delle Query di Ricerca Input](#2-censimento-completo-delle-query-di-ricerca-input)")
md.append("   - 2.1 [Osservatorio Bibliografico Generale (85 Query)](#21-osservatorio-bibliografico-generale-85-query)")
md.append("   - 2.2 [Scuole, Associazioni e Riviste Pedagogiche Italiane (24 Query)](#22-scuole-associazioni-e-riviste-pedagogiche-italiane-24-query)")
md.append("   - 2.3 [Autori Italiani e Fonti SBN / ERIC (14 Query)](#23-autori-italiani-e-fonti-sbn--eric-14-query)")
md.append("   - 2.4 [Decreti Ministeriali e Riforma D.M. 328/2022 (7 Query)](#24-decreti-ministeriali-e-riforma-dm-3282022-7-query)")
md.append("   - 2.5 [Orientamento Scolastico Generale (5 Query)](#25-orientamento-scolastico-generale-5-query)")
md.append("3. [Esiti della Ricerca e Quantificazione dei Volumi (Flusso PRISMA & Screening)](#3-esiti-della-ricerca-e-quantificazione-dei-volumi-flusso-prisma--screening)")
md.append("4. [Tassonomia e Schemi di Classificazione Applicati](#4-tassonomia-e-schemi-di-classificazione-applicati)")
md.append("   - 4.1 [Tassonomia delle Metodologie di Ricerca (M1 - M8)](#41-tassonomia-delle-metodologie-di-ricerca-m1---m8)")
md.append("   - 4.2 [Tassonomia dei Filoni Tematici Emergenti (T1 - T10)](#42-tassonomia-dei-filoni-tematici-emergenti-t1---t10)")
md.append("   - 4.3 [Matrice di Copertura delle 13 Aree del D.M. 328/2022](#43-matrice-di-copertura-delle-13-aree-del-dm-3282022)")
md.append("5. [Esiti e Classificazioni per Rivista, Autori e Poli Scientifici](#5-esiti-e-classificazioni-per-rivista-autori-e-poli-scientifici)")
md.append("   - 5.1 [Top Riviste Scientifiche Internazionali](#51-top-riviste-scientifiche-internazionali)")
md.append("   - 5.2 [Riviste delle Società Pedagogiche Italiane (DOAJ + DeepSeek)](#52-riviste-delle-societ%C3%A0-pedagogiche-italiane-doaj--deepseek)")
md.append("   - 5.3 [Poli Accademici e Autori Italiani di Riferimento](#53-poli-accademici-e-autori-italiani-di-riferimento)")
md.append("6. [Censimento e Classificazione dei 449 Studi Validati (Master Validated)](#6-censimento-e-classificazione-dei-449-studi-validati-master-validated)")
md.append("\n---\n")

# Section 1
md.append("## 1. Architettura Metodologica e Catena di Produzione")
md.append("""
Il presente documento raggruppa ed espone in modo analitico **tutti i dati di input, le query eseguite, gli esiti quantitativi e gli schemi di classificazione** sviluppati nell'ambito delle ricerche dell'**Osservatorio sull'Orientamento Scolastico e Professionale**.

Le ricerche si collocano nel contesto dell'attuazione delle **Linee guida per l'orientamento (D.M. 328/2022)** del Ministero dell'Istruzione e del Merito (MIM), introdotte in attuazione della Riforma 1.4 della Missione 4 - Componente 1 del **PNRR**.

### Catena di Produzione della Pipeline Scientifica
La procedura di ricerca e categorizzazione automatizzata segue un ciclo strutturato in 5 fasi principali:

```
[02_query_input] CSV Query (135 query)
       │
       ▼ (download_articles.py / DOAJ harvester)
[03_risultati_ricerche] Record Grezzi (>5.600 record)
       │
       ▼ (check_articles.py / DeepSeek API / Ollama LLM)
[checked.csv] Pertinenza da 1 a 5 (Relevance Score)
       │
       ▼ (categorize.py)
[checked.categorized.csv] Assegnazione Metodologia (M1-M8) e Tema (T1-T10)
       │
       ▼ (build_master_validated.py & build_doaj_societa.py)
[05_analisi_e_sintesi] Master Validated (449 studi) + 10 Filoni Tematici
       │
       ▼ (build_revisione_completa.py & Pandoc/LaTeX)
[06_report_finali] Systematic Evidence Map & Report Integrato
```

1. **Fase di Raccolta (Harvesting):** Interrogazione programmata di motori bibliografici e repository open access (*OpenAlex, Crossref, ERIC, SBN, DOAJ*) tramite query strutturate in italiano e inglese.
2. **Fase di Screening Automatizzato (Relevance Rating 1-5):** Ciascun record viene valutato tramite Large Language Model (DeepSeek V3 / Ollama) che assegna un punteggio di pertinenza da **1** (irrilevante/fuori tema) a **5** (altamente pertinente e incentrato sull'orientamento scolastico/professionale).
3. **Fase di Categorizzazione e Tassonomia:** I record con pertinenza $\ge 3$ o $\ge 4$ vengono categorizzati secondo una tassonomia standardizzata a due assi: **Metodologia (M1-M8)** e **Tematica Principale (T1-T10)**.
4. **Ricerca Integrativa sulle Società Pedagogiche Italiane:** Creata per estendere la copertura alle principali riviste pedagogiche nazionali accreditati ANVUR/SIPED/SIRD/SIREF (Form@re, Formazione & Insegnamento, JECPS, Educational Reflective Practices, Pedagogia Oggi, MeTis, ecc.), recuperando 64 contributi scientifici di rilevanza primaria.
5. **Costruzione del Master Validated e Evidence Map:** Integrazione e deduplicazione finale di **449 studi validati** (pertinenza $\ge 3$) e mappatura analitica sulle **13 aree del Decreto Ministeriale D.M. 328/2022**.
""")

md.append("\n---\n")

# Section 2
md.append("## 2. Censimento Completo delle Query di Ricerca Input")
md.append("""
Vengono qui riportati tutti i dettagli delle **135 query di ricerca** somministrate ai motori bibliografici, suddivise per i 5 dataset di input presenti nella cartella `02_query_input/`.
""")

for fname, title in query_files_list:
    fpath = os.path.join("02_query_input", fname)
    if os.path.exists(fpath):
        df = pd.read_csv(fpath)
        md.append(f"### {title}")
        md.append(f"**File d'origine:** `02_query_input/{fname}` | **Totale query in questo dataset:** {len(df)}")
        md.append("\n| # | Motore | Stringa della Query | Max Risultati | Anni | Parametri / Filtri |")
        md.append("|---|---|---|---|---|---|")
        for idx, row in df.iterrows():
            engine = str(row.get('engine', 'N/A'))
            qtext = str(row.get('query', '')).replace('|', '\\|')
            max_r = str(row.get('max_results', 'N/A'))
            y_from = str(row.get('year_from', ''))
            y_to = str(row.get('year_to', ''))
            years = f"{y_from}-{y_to}" if (y_from or y_to) else "Tutti"
            params = str(row.get('params', '')) if pd.notna(row.get('params')) else "-"
            oa = row.get('oa_only', None)
            if pd.notna(oa):
                params += f" | OA={oa}"
            params = params.replace('|', '\\|')
            md.append(f"| {idx+1} | `{engine}` | `{qtext}` | {max_r} | {years} | {params} |")
        md.append("\n")

md.append("\n---\n")

# Section 3
md.append("## 3. Esiti della Ricerca e Quantificazione dei Volumi (Flusso PRISMA & Screening)")
md.append("""
Il processo di selezione bibliografica ha consentito di passare da un volume iniziale grezzo di **oltre 5.600 record** a un corpus finale unificato e validato.

### Tabella Sintetica dei Volumi per Dataset e Gruppo di Ricerca

| Dataset / Gruppo di Ricerca | File Grezzo | Record Grezzi | Record Sottoposti a Screening | Pertinenti (Score 3-5) | Validati Master |
|:---|:---|:---:|:---:|:---:|:---:|
| **Osservatorio Generale** | `results_queries_osservatorio.csv` | 3.922 | 3.922 | 268 | 268 |
| **Autori Italiani / SBN** | `results_queries_autori_italiani.csv` | 250 | 250 | 246 | 117 |
| **DM Orientamento / Riforma** | `results_queries_dm_orientamento.csv` | 25 | 25 | 3 | 3 |
| **Orientamento Generale** | `results_queries_orientamento.csv` | 10 | 10 | 1 | 1 |
| **Società Pedagogiche (DOAJ)** | `contributi_societa_pedagogiche.csv` | 1.472 | 81 | 64 | 60 |
| **TOTALE COMPLESSIVO (Unificato & Deduplicato)** | `results_tutte_le_ricerche_complete.csv` | **5.679** | **4.288** | **582** | **449** |

### Distribuzione dei Punteggi di Pertinenza (Relevance Scores 1-5)

Lo screening automatizzato via LLM ha assegnato un punteggio di pertinenza (da 1 a 5) a ciascun documento:

| Rating Pertinenza | Significato / Criterio d'Inclusione | Record Osservatorio | Record Autori Italiani | Record DM Orientamento | Record Società Pedagogiche (DOAJ) | Totale |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|
| **Score 1** | Non pertinente / Fuori tema | 3.439 (87,7%) | 4 (1,6%) | 19 (76,0%) | 17 (21,0%) | 3.479 |
| **Score 2** | Marginale / Tangenziale | 215 (5,5%) | 4 (1,6%) | 3 (12,0%) | 0 (0,0%) | 222 |
| **Score 3** | Moderatamente pertinente | 79 (2,0%) | 4 (1,6%) | 0 (0,0%) | 10 (12,3%) | 93 |
| **Score 4** | Pertinente con buon livello informativo | 86 (2,2%) | 31 (12,4%) | 1 (4,0%) | 24 (29,6%) | 142 |
| **Score 5** | Altamente pertinente / Nucleo centrale | 103 (2,6%) | 211 (84,4%) | 2 (8,0%) | 30 (37,0%) | 346 |
| **TOTALE** | | **3.922** | **250** | **25** | **81** | **4.278** |

### Articolazione del Corpus Validato
- **449 Studi Validati (Master Validated):** Rappresentano l'insieme di tutti i lavori scientifici con punteggio di pertinenza $\ge 3$ estratti dalle varie fonti, dopo la deduplicazione.
- **377 Studi ad Alta Pertinenza (Filoni Tematici):** Sottoinsieme con pertinenza $\ge 4$, raggruppati nei 10 filoni tematici della sintesi narrativa.
- **46 Studi di Intervento Internazionale:** Selezione mirata di studi empirico-valutativi internazionali con misure quantificabili di outcome (es. autoefficacia decisionale, career adaptability, riduzione del dropout).
""")

md.append("\n---\n")

# Section 4
md.append("## 4. Tassonomia e Schemi di Classificazione Applicati")

md.append("### 4.1 Tassonomia delle Metodologie di Ricerca (M1 - M8)")
md.append("""
Tutti gli articoli del corpus sono stati analizzati e classificati secondo la tassonomia metodologica standardizzata descritta nello schema `categories.json`:
""")

if categories_taxonomy and 'methodology' in categories_taxonomy:
    md.append("| Codice Metodo | Etichetta Metodologica | Descrizione Operativa | Frequenza nel Master Validated | % sul Totale |")
    md.append("|:---:|:---|:---|:---:|:---:|")
    
    m_counts = Counter()
    for item in master_validated:
        m = item.get('methodology') or item.get('metodo') or 'Non specificato'
        for sub_m in [x.strip() for x in m.split(';')]:
            m_counts[sub_m] += 1
            
    tot_mv = len(master_validated)
    for m_obj in categories_taxonomy['methodology']:
        code = m_obj['code']
        lbl = m_obj['label']
        desc = m_obj['description']
        cnt = m_counts.get(code, 0)
        pct = (cnt / tot_mv) * 100
        md.append(f"| **{code}** | {lbl} | {desc} | {cnt} | {pct:.1f}% |")

md.append("\n### 4.2 Tassonomia dei Filoni Tematici Emergenti (T1 - T10)")
md.append("""
La sintesi narrativa e l'organizzazione tematica del corpus ad alta pertinenza ($\ge 4$) si articolano in **10 filoni tematici emergenti**:
""")

if themes_data:
    md.append("| # | Filone Tematico | Studi Inclusi | Descrizione e Focus dell'Area |")
    md.append("|:---:|:---|:---:|:---|")
    
    theme_descriptions = {
        "Costrutti psicologici della carriera": "Analisi di autoefficacia decisionale, adattabilità professionale, intelligenza emotiva e chiarezza dell'identità vocazionale.",
        "Modelli teorici e Life Design": "Approcci costruttivisti e contestualisti (Savickas, Guichard, Lent), Life Design, Career Construction Theory e Social Cognitive Career Theory.",
        "Equità, inclusione e popolazioni fragili": "Orientamento per studenti con disabilità, BES, background migratorio, genere (STEM) e condizione socio-economica svantaggiata.",
        "Orientamento universitario, transizione e dropout": "Transizione scuola-università, tutorato formativo, prevenzione dell'abbandono accademico e autovalutazione all'ingresso.",
        "Efficacia degli interventi": "Studi empirici di valutazione dell'impatto (quasi-sperimentali, longitudinali) di percorsi orientativi e counselling su outcome educativi.",
        "Orientamento scolastico (generale)": "Pratiche di orientamento nella scuola secondaria di primo e secondo grado, continuità tra cicli e scelta dei percorsi.",
        "IA nell'orientamento": "Applicazione di intelligenza artificiale, chatbot, algoritmi di raccomandazione e tool digitali per l'orientamento e la didattica.",
        "Green, sostenibilità e decent work": "Competenze per la transizione ecologica (green skills), lavoro dignitoso (Decent Work) e sostenibilità delle carriere.",
        "Transizione scuola-lavoro ed employability": "Sviluppo delle competenze di occupabilità, inserimento lavorativo dei diplomati e laureati, e competenze per la gestione della carriera (CMS).",
        "Didattica orientativa e riforma italiana": "Moduli curricolari di 30 ore, didattica per competenze, E-Portfolio, figura del docente tutor e orientatore ai sensi del D.M. 328/2022."
    }
    
    for idx, (t_name, t_list) in enumerate(themes_data.items(), 1):
        t_desc = theme_descriptions.get(t_name, "Analisi tematica specifica del corpus scientifico.")
        md.append(f"| {idx} | **{t_name}** | {len(t_list)} | {t_desc} |")

md.append("\n### 4.3 Matrice di Copertura delle 13 Aree del D.M. 328/2022")
md.append("""
Il confronto tra i dispositivi istituzionali della riforma dell'orientamento (D.M. 328/2022) e la letteratura scientifica censita produce la seguente **matrice di copertura ed evidenza**:

| Area Normativa D.M. 328/2022 | Dispositivo Istituzionale | Livello Copertura Scientifica | Evidenze Prevalenti e Note della Letteratura |
|:---|:---|:---:|:---|
| **1. Didattica orientativa** | Moduli curricolari da 30 ore annue | **ALTA** | Ampia letteratura pedagogica su didattica per competenze, didattica esperienziale e modulare (Margottini, 2023; Pellerey, 2021). |
| **2. Certificazione competenze** | Certificazione per il riorientamento | **MEDIA** | Studi su bilancio di competenze ed E-Portfolio; mancano valutazioni empiriche dirette sui nuovi modelli nazionali. |
| **3. E-Portfolio orientativo** | Strumento digitale per lo studente | **MEDIA-BASSA** | Ricerche su portafogli formativi e narrazione di sé; scarsa letteratura sulla piattaforma specifica. |
| **4. Docente tutor** | Accompagnamento individualizzato | **ALTA** | Ampio riscontro su tutorato, mentoring e relazione educativa (Parmigiani et al., 2025; Stanzione et al., 2025). |
| **5. Docente orientatore** | Coordinamento servizi della scuola | **MEDIA** | Articoli recenti su ruoli professionali ed organizzazione scolastica dell'orientamento. |
| **6. Piattaforma Unica** | Punto di accesso digitale integrato | **BASSA** | Documentazione tecnica e normativa prevalente; limitate ricerche sull'usabilità ed efficacia percepita dagli utenti. |
| **7. Raccordo PCTO** | Percorsi Competenze Trasversali e Orientamento | **ALTA** | Consistente corpus italiano ed europeo su Alternanza Scuola-Lavoro, Work-Based Learning ed employability (Boffo, 2020; Grimaldi, 2022). |
| **8. Università e ITS Academy** | Orientamento attivo di 15 ore | **ALTA** | Numerosi studi sul PNRR Orientamento Attivo e raccordo scuola-università (Da Re & Bonelli, 2024; Tino, 2025). |
| **9. Formazione docenti** | Moduli di formazione per tutor/orientatori | **MEDIA** | Contributi delle società pedagogiche (SIPED/SIREF) sul profilo formativo dei docenti. |
| **10. Reti territoriali** | Alleanza con enti locali, hub, imprese | **MEDIA** | Studi di caso su patti territoriali e reti locali di orientamento permanente. |
| **11. Formazione adulti (CPIA)** | Orientamento lifelong per adulti | **MEDIA-BASSA** | Contributi su reskilling, upskilling e bilancio di competenze in età adulta. |
| **12. Campus formativi** | Filiera tecnologico-professionale 4+2 | **INIZIALE** | Normativa recente; pochissimi studi empirici accademici pubblicati. |
| **13. Monitoraggio e valutazione** | Monitoraggio annuale dell'impatto | **BASSA / INIZIALE** | Assenza di studi di impatto su scala nazionale con dati di esito sui diplomati post-riforma. |
""")

md.append("\n---\n")

# Section 5
md.append("## 5. Esiti e Classificazioni per Rivista, Autori e Poli Scientifici")

md.append("### 5.1 Top Riviste Scientifiche Internazionali")
md.append("""
I principali periodici internazionali ad alto impatto censiti nel corpus dell'Osservatorio comprendono:

1. **International Journal for Educational and Vocational Guidance** (*44 articoli*): La rivista di riferimento dell'IAEVG/AIOVP. Copre modelli di career counseling, Life Design, transizioni ed efficacia degli interventi.
2. **British Journal of Guidance & Counselling** (*28 articoli*): Focus su teorie del counselling, orientamento scolastico e professionale nei contesti europei.
3. **Journal of Career Development** (*21 articoli*): Ricerche empiriche e quantitative sui costrutti psicologici di carriera, autoefficacia e adattabilità.
4. **Frontiers in Psychology** (*17 articoli*): Studi interdisciplinari su competenze socio-emotive, benessere psicologico e scelta formativa.
5. **Journal of Vocational Behavior** (*8 articoli*): Studi quantitativi di alto profilo metodologico su Social Cognitive Career Theory, employability e sviluppo professionale.
""")

md.append("\n### 5.2 Riviste delle Società Pedagogiche Italiane (DOAJ + DeepSeek)")
md.append("""
Il ciclo integrativo di ricerca sulle riviste delle **Società Pedagogiche Italiane** (SIPED, SIRD, SIREF, SIREM, SIO) ha censito **64 articoli rilevanti** distribuiti sulle seguenti testate accreditati ANVUR:

- **Form@re / Formare** (*21 articoli*): Rivista open access specializzata in formazione in rete, didattica orientativa, bilancio di competenze e tecnologie educative. Include contributi fondamentali su carriere e competenze orientative (Bassi, 2025).
- **Formazione & Insegnamento** (*10 articoli*): Organo della SIREF (Società Italiana di Ricerca sull'Educazione e sulla Formazione). Pubblica le ricerche recenti sulle attività di orientamento nelle scuole liguri (Parmigiani et al., 2025) e il ruolo dei docenti tutor.
- **Journal of Educational, Cultural and Psychological Studies (JECPS)** (*7 articoli*): Rivista promossa dal Dipartimento di Scienze dell'Educazione di Roma Tre / SIPED. Focus su valutazione, autoefficacia e competenze strategiche (Margottini et al.).
- **Educational Reflective Practices** (*5 articoli*): Ricerche sulle pratiche riflessive, orientamento formativo e trasformazioni del lavoro.
- **Excellence and Innovation in Learning and Teaching** (*5 articoli*): Organo SIRD (Società Italiana di Ricerca Didattica). Articoli dedicati all'orientamento attivo nella transizione scuola-università-lavoro (Sicurello, 2025).
- **Pedagogia Oggi**: Testata storica della SIPED. Ospita il saggio critico-costruttivo di Massimo Margottini (2023) sulle Linee Guida per l'Orientamento D.M. 328/2022.
- **MeTis - Mondi Educativi**, **Studi sulla Formazione**, **Annali online della Didattica e della Formazione Docente**.
""")

md.append("\n### 5.3 Poli Accademici e Autori Italiani di Riferimento")
md.append("""
Dall'analisi delle affiliazioni e dei dati bibliometrici emergono **7 principali poli scientifici italiani** attivi nella ricerca sull'orientamento:

1. **Polo di Roma Tre / La Sapienza (Roma):** Focus su didattica orientativa, autoregolazione dell'apprendimento, competenze strategiche e valutazione formativa (*M. Margottini, M. Pellerey, G. Domenici*).
2. **Polo di Padova (Università degli Studi di Padova):** Centro di eccellenza internazionale sul Life Design, orientamento inclusivo, disabilità e career adaptability (*L. Nota, S. Soresi, M.C. Ginevra, T. Santilli*).
3. **Polo di Firenze (Università degli Studi di Firenze):** Ricerche su employability nell'istruzione superiore, transizioni e Decent Work / Career Sustainability (*V. Boffo, A. Di Fabio*).
4. **Polo di Perugia (Università degli Studi di Perugia):** Orientamento narrativo, educazione alla lettura e strategie didattiche orientative (*F. Batini*).
5. **Polo INAPP (Istituto Nazionale per l'Analisi delle Politiche Pubbliche):** Monitoraggio delle politiche nazionali di orientamento, standard professionali e sistema informativo (*U. Grimaldi*).
6. **Polo di Genova (Università degli Studi di Genova):** Ricerca empirica recente sul recepimento scolastico delle figure di tutor e orientatori (*D. Parmigiani et al.*).
7. **Polo di Verona / Padova (Didattica e Transizione):** Orientamento attivo università-scuola e raccordo PNRR (*A. Da Re, C. Tino*).
""")

md.append("\n---\n")

# Section 6
md.append("## 6. Censimento e Classificazione dei 449 Studi Validati (Master Validated)")
md.append("""
Viene di seguito riportato l'elenco integrale dei **449 studi scientifici validati** (pertinenza $\ge 3$) appartenenti al **Master Validated Dataset** (`master_validated_2026-07-23.json`), derivanti dall'unione e deduplicazione di tutte le ricerche condotte.

Per ciascuno studio sono indicati: **Titolo, Autori, Anno, Rivista / Fonte, Punteggio Pertinenza (Rel 3-5), Metodologia (M1-M8) e Categorie Tematiche**.
""")

md.append("\n| # | Titolo dello Studio | Autori | Anno | Rivista / Fonte | Rel | Metodo | Categorie Tematiche |")
md.append("|---|---|---|---|---|:---:|:---:|---|")

for idx, item in enumerate(master_validated, 1):
    title = str(item.get('title', 'Senza titolo')).replace('|', '\\|').strip()
    authors = str(item.get('authors', 'Non specificato')).replace('|', '\\|').strip()
    year = str(item.get('year', 'N/D')).strip()
    journal = str(item.get('journal', 'N/D')).replace('|', '\\|').strip()
    rel = str(item.get('rel', item.get('relevance', 3)))
    meth = str(item.get('methodology', item.get('metodo', 'N/D'))).replace('|', '\\|').strip()
    
    topics = item.get('topics', item.get('topic', ''))
    if isinstance(topics, list):
        top_str = "; ".join(str(x) for x in topics)
    else:
        top_str = str(topics)
    top_str = top_str.replace('|', '\\|').strip()
    
    md.append(f"| {idx} | {title} | {authors} | {year} | {journal} | {rel} | `{meth}` | {top_str} |")

# Output file path
out_dir = "06_report_finali"
out_name = "DATI_RICERCA_QUERY_ESITI_E_CLASSIFICAZIONI.md"
out_path_1 = os.path.join(out_dir, out_name)
out_path_2 = out_name

full_md_content = "\n".join(md)

with open(out_path_1, "w", encoding="utf-8") as fp:
    fp.write(full_md_content)

with open(out_path_2, "w", encoding="utf-8") as fp:
    fp.write(full_md_content)

print(f"SUCCESSFULLY GENERATED:")
print(f" 1. {out_path_1} (Bytes: {len(full_md_content.encode('utf-8'))}, Lines: {len(md)})")
print(f" 2. {out_path_2} (Bytes: {len(full_md_content.encode('utf-8'))}, Lines: {len(md)})")

