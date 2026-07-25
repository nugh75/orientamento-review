# Report Integrale dei Dati di Ricerca, Query, Esiti e Classificazioni
### Osservatorio sull'Orientamento Scolastico e Professionale — Revisione Sistematica e Evidence Map (D.M. 328/2022)
**Data di generazione:** 24 Luglio 2026  
**Ambito:** Orientamento scolastico, universitario e professionale, Didattica orientativa, E-Portfolio, Docente Tutor, Docente Orientatore, PCTO, Transizioni e Modelli teorici  

---

## Indice del Documento
1. [Architettura Metodologica e Catena di Produzione](#1-architettura-metodologica-e-catena-di-produzione)
2. [Censimento Completo delle Query di Ricerca Input](#2-censimento-completo-delle-query-di-ricerca-input)
   - 2.1 [Osservatorio Bibliografico Generale (85 Query)](#21-osservatorio-bibliografico-generale-85-query)
   - 2.2 [Scuole, Associazioni e Riviste Pedagogiche Italiane (24 Query)](#22-scuole-associazioni-e-riviste-pedagogiche-italiane-24-query)
   - 2.3 [Autori Italiani e Fonti SBN / ERIC (14 Query)](#23-autori-italiani-e-fonti-sbn--eric-14-query)
   - 2.4 [Decreti Ministeriali e Riforma D.M. 328/2022 (7 Query)](#24-decreti-ministeriali-e-riforma-dm-3282022-7-query)
   - 2.5 [Orientamento Scolastico Generale (5 Query)](#25-orientamento-scolastico-generale-5-query)
3. [Esiti della Ricerca e Quantificazione dei Volumi (Flusso PRISMA & Screening)](#3-esiti-della-ricerca-e-quantificazione-dei-volumi-flusso-prisma--screening)
4. [Tassonomia e Schemi di Classificazione Applicati](#4-tassonomia-e-schemi-di-classificazione-applicati)
   - 4.1 [Tassonomia delle Metodologie di Ricerca (M1 - M8)](#41-tassonomia-delle-metodologie-di-ricerca-m1---m8)
   - 4.2 [Tassonomia dei Filoni Tematici Emergenti (T1 - T10)](#42-tassonomia-dei-filoni-tematici-emergenti-t1---t10)
   - 4.3 [Matrice di Copertura delle 13 Aree del D.M. 328/2022](#43-matrice-di-copertura-delle-13-aree-del-dm-3282022)
5. [Esiti e Classificazioni per Rivista, Autori e Poli Scientifici](#5-esiti-e-classificazioni-per-rivista-autori-e-poli-scientifici)
   - 5.1 [Top Riviste Scientifiche Internazionali](#51-top-riviste-scientifiche-internazionali)
   - 5.2 [Riviste delle Società Pedagogiche Italiane (DOAJ + DeepSeek)](#52-riviste-delle-societ%C3%A0-pedagogiche-italiane-doaj--deepseek)
   - 5.3 [Poli Accademici e Autori Italiani di Riferimento](#53-poli-accademici-e-autori-italiani-di-riferimento)
6. [Censimento e Classificazione dei 449 Studi Validati (Master Validated)](#6-censimento-e-classificazione-dei-449-studi-validati-master-validated)

---

## 1. Architettura Metodologica e Catena di Produzione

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


---

## 2. Censimento Completo delle Query di Ricerca Input

Vengono qui riportati tutti i dettagli delle **135 query di ricerca** somministrate ai motori bibliografici, suddivise per i 5 dataset di input presenti nella cartella `02_query_input/`.

### 2.1 Osservatorio Bibliografico Generale (85 Query)
**File d'origine:** `02_query_input/queries_osservatorio_2026-07-23.csv` | **Totale query in questo dataset:** 85

| # | Motore | Stringa della Query | Max Risultati | Anni | Parametri / Filtri |
|---|---|---|---|---|---|
| 1 | `openalex` | `orientamento scolastico` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article", "language": "it"} \| OA=True |
| 2 | `openalex` | `didattica orientativa` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article", "language": "it"} \| OA=True |
| 3 | `openalex` | `competenze orientative` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article", "language": "it"} \| OA=True |
| 4 | `openalex` | `orientamento formativo` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article", "language": "it"} \| OA=True |
| 5 | `openalex` | `orientamento universitario` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article", "language": "it"} \| OA=True |
| 6 | `openalex` | `docente tutor orientatore` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article", "language": "it"} \| OA=True |
| 7 | `openalex` | `linee guida orientamento` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article", "language": "it"} \| OA=True |
| 8 | `openalex` | `career guidance Italy school` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 9 | `openalex` | `career guidance competencies education` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 10 | `openalex` | `career counseling intervention effectiveness` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 11 | `openalex` | `career adaptability education` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 12 | `openalex` | `career decision-making self-efficacy` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 13 | `openalex` | `career management skills employability` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 14 | `openalex` | `Life Design career counseling` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 15 | `openalex` | `Social Cognitive Career Theory intervention` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 16 | `openalex` | `soft skills higher education assessment` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 17 | `openalex` | `21st century skills education framework` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 18 | `openalex` | `employability skills graduates` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 19 | `openalex` | `ESCO competencies validation` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 20 | `openalex` | `school guidance educational choice` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 21 | `openalex` | `educational guidance secondary school` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 22 | `openalex` | `career education school intervention` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 23 | `openalex` | `school-to-work transition guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 24 | `openalex` | `vocational guidance secondary education` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 25 | `openalex` | `career indecision students counseling` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 26 | `openalex` | `university choice career guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 27 | `openalex` | `dropout prevention guidance school` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 28 | `openalex` | `self-regulated learning career decision` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 29 | `openalex` | `metacognition educational choice` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 30 | `openalex` | `green jobs career guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 31 | `openalex` | `green skills vocational guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 32 | `openalex` | `green careers students counseling` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 33 | `openalex` | `green transition school-to-work` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 34 | `openalex` | `green skills TVET guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 35 | `openalex` | `sustainability careers education guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 36 | `openalex` | `green jobs career choice` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 37 | `openalex` | `green skills reskilling career` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 38 | `openalex` | `green occupations career information` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 39 | `openalex` | `green career development counseling` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 40 | `openalex` | `recommender system career guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 41 | `openalex` | `chatbot career counseling` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 42 | `openalex` | `machine learning career assessment` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 43 | `openalex` | `artificial intelligence vocational guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 44 | `openalex` | `NLP career job matching` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 45 | `openalex` | `digital career guidance counseling` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 46 | `openalex` | `career information system artificial intelligence` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 47 | `openalex` | `technology-enhanced career services` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 48 | `openalex` | `AI career development platform` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 49 | `openalex` | `AI career advisor virtual` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 50 | `openalex` | `LLM career coaching` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 51 | `openalex` | `conversational agent career guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 52 | `openalex` | `AI mentoring education` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 53 | `openalex` | `intelligent tutoring system career development` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 54 | `openalex` | `AI coach professional development` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 55 | `openalex` | `virtual mentor career` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 56 | `openalex` | `social robot career guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 57 | `openalex` | `explainable AI education guidance` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 58 | `openalex` | `human-AI collaboration counseling` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 59 | `openalex` | `artificial intelligence career counseling students` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 60 | `openalex` | `soft skills development students education` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 61 | `openalex` | `school guidance programs implementation barriers` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 62 | `openalex` | `academic chatbot limitations mentoring` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 63 | `openalex` | `teacher professional training orientation services` | 50 | 2016-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 64 | `crossref` | `orientamento scolastico` | 50 | 2016-2026 | {"type": "journal-article"} \| OA=True |
| 65 | `crossref` | `didattica orientativa` | 50 | 2016-2026 | {"type": "journal-article"} \| OA=True |
| 66 | `crossref` | `competenze orientative` | 50 | 2016-2026 | {"type": "journal-article"} \| OA=True |
| 67 | `crossref` | `orientamento formativo` | 50 | 2016-2026 | {"type": "journal-article"} \| OA=True |
| 68 | `crossref` | `orientamento universitario` | 50 | 2016-2026 | {"type": "journal-article"} \| OA=True |
| 69 | `crossref` | `docente tutor orientatore` | 50 | 2016-2026 | {"type": "journal-article"} \| OA=True |
| 70 | `crossref` | `DM 328/2022` | 50 | 2016-2026 | {"type": "journal-article"} \| OA=True |
| 71 | `crossref` | `linee guida orientamento` | 50 | 2016-2026 | {"type": "journal-article"} \| OA=True |
| 72 | `openalex` | `bilancio di competenze orientamento` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 73 | `openalex` | `progetto di vita orientamento` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 74 | `openalex` | `life design orientamento` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 75 | `openalex` | `orientamento narrativo` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 76 | `openalex` | `adattabilità professionale career adaptability` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 77 | `openalex` | `autoefficacia scelta scolastica` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 78 | `openalex` | `autoregolazione strategie apprendimento` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 79 | `openalex` | `transizione scuola università orientamento` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 80 | `openalex` | `orientamento permanente lifelong guidance` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 81 | `openalex` | `counseling orientativo` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 82 | `openalex` | `PCTO percorsi competenze trasversali orientamento` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 83 | `openalex` | `dispersione scolastica orientamento` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 84 | `openalex` | `educazione alla scelta orientamento` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |
| 85 | `openalex` | `orientamento professionale formazione` | 50 | 2010-2026 | {"sort": "cited_by_count:desc", "language": "it"} \| OA=False |


### 2.2 Scuole, Associazioni e Riviste Pedagogiche Italiane (24 Query)
**File d'origine:** `02_query_input/queries_scuole_associazioni_2026-07-23.csv` | **Totale query in questo dataset:** 24

| # | Motore | Stringa della Query | Max Risultati | Anni | Parametri / Filtri |
|---|---|---|---|---|---|
| 1 | `openalex` | `Margottini orientamento autoregolazione` | 25 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 2 | `openalex` | `Pellerey competenze orientamento autoregolazione` | 25 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 3 | `openalex` | `Domenici orientamento didattica valutazione` | 20 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 4 | `openalex` | `Nota Soresi Life Design career construction` | 25 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 5 | `openalex` | `Ginevra Santilli career adaptability disability` | 25 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 6 | `openalex` | `Di Fabio decent work career sustainability` | 25 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 7 | `openalex` | `Boffo employability higher education transition guidance` | 25 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 8 | `openalex` | `Batini orientamento narrativo lettura scuola` | 20 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 9 | `openalex` | `Grimaldi orientamento career guidance INAPP` | 20 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 10 | `openalex` | `Da Re orientamento attivo transizione universita PNRR` | 20 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 11 | `openalex` | `La Marca orientamento autoregolazione metacognizione` | 15 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 12 | `openalex` | `Excellence Innovation Learning Teaching orientamento SIRD` | 20 | 2010-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 13 | `openalex` | `Educational Reflective Practices orientamento formazione` | 20 | 2010-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 14 | `openalex` | `Pedagogia Oggi SIPED orientamento` | 20 | 2010-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 15 | `openalex` | `Formazione Insegnamento SIREF orientamento competenze` | 20 | 2010-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 16 | `openalex` | `Italian Journal Educational Research orientamento` | 20 | 2010-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 17 | `openalex` | `MeTis mondi educativi orientamento scuola` | 15 | 2010-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 18 | `openalex` | `Form@re open journal formazione rete orientamento` | 15 | 2010-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 19 | `openalex` | `Nuova Secondaria orientamento didattica` | 15 | 2010-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 20 | `openalex` | `Societa Italiana Orientamento SIO career counseling Italy` | 20 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 21 | `openalex` | `orientamento permanente linee guida MIUR scuola` | 20 | 2010-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 22 | `openalex` | `docente tutor orientatore E-portfolio orientamento scuola` | 25 | 2020-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 23 | `openalex` | `orientamento attivo PNRR universita transizione scuola` | 25 | 2022-2026 | {"sort": "relevance_score:desc"} \| OA=False |
| 24 | `openalex` | `bilancio di competenze orientamento adulti` | 15 | 2005-2026 | {"sort": "relevance_score:desc"} \| OA=False |


### 2.3 Autori Italiani e Fonti SBN / ERIC (14 Query)
**File d'origine:** `02_query_input/queries_autori_italiani_2026-07-23.csv` | **Totale query in questo dataset:** 14

| # | Motore | Stringa della Query | Max Risultati | Anni | Parametri / Filtri |
|---|---|---|---|---|---|
| 1 | `sbn` | `Margottini orientamento` | 30 | 2005-2026 | {} \| OA=False |
| 2 | `sbn` | `Pellerey competenze` | 30 | 2005-2026 | {} \| OA=False |
| 3 | `sbn` | `Grimaldi orientamento` | 30 | 2005-2026 | {} \| OA=False |
| 4 | `sbn` | `Nota Soresi life design` | 30 | 2005-2026 | {} \| OA=False |
| 5 | `sbn` | `Di Fabio orientamento` | 30 | 2005-2026 | {} \| OA=False |
| 6 | `sbn` | `Boffo orientamento` | 30 | 2005-2026 | {} \| OA=False |
| 7 | `sbn` | `Batini orientamento narrativo` | 30 | 2005-2026 | {} \| OA=False |
| 8 | `sbn` | `orientamento formativo scuola` | 40 | 2005-2026 | {} \| OA=False |
| 9 | `sbn` | `bilancio di competenze` | 40 | 2005-2026 | {} \| OA=False |
| 10 | `eric` | `career guidance secondary school` | 50 | 2015-2026 | {} \| OA=False |
| 11 | `eric` | `career adaptability students` | 50 | 2015-2026 | {} \| OA=False |
| 12 | `eric` | `vocational guidance counseling` | 50 | 2015-2026 | {} \| OA=False |
| 13 | `eric` | `career decision self-efficacy` | 50 | 2015-2026 | {} \| OA=False |
| 14 | `eric` | `life design career construction` | 50 | 2015-2026 | {} \| OA=False |


### 2.4 Decreti Ministeriali e Riforma D.M. 328/2022 (7 Query)
**File d'origine:** `02_query_input/queries_dm_orientamento_2026-07-23.csv` | **Totale query in questo dataset:** 7

| # | Motore | Stringa della Query | Max Risultati | Anni | Parametri / Filtri |
|---|---|---|---|---|---|
| 1 | `crossref` | `Massimo Margottini` | 25 | 2005-2026 | {} \| OA=False |
| 2 | `openalex` | `Massimo Margottini` | 25 | 2005-2026 | {} \| OA=False |
| 3 | `crossref` | `Linee guida orientamento DM 328 2022` | 20 | 2020-2026 | {} \| OA=False |
| 4 | `openalex` | `Linee guida per l'orientamento DM 328` | 20 | 2020-2026 | {} \| OA=False |
| 5 | `openalex` | `orientamento attivo scuola università PNRR DM 934` | 20 | 2020-2026 | {} \| OA=False |
| 6 | `crossref` | `docente tutor e docente orientatore PNRR` | 20 | 2020-2026 | {} \| OA=False |
| 7 | `crossref` | `CounselorBot supporto tutoriale orientamento` | 15 | 2020-2026 | {} \| OA=False |


### 2.5 Orientamento Scolastico Generale (5 Query)
**File d'origine:** `02_query_input/queries_orientamento_2026-07-23.csv` | **Totale query in questo dataset:** 5

| # | Motore | Stringa della Query | Max Risultati | Anni | Parametri / Filtri |
|---|---|---|---|---|---|
| 1 | `openalex` | `orientamento scolastico Italia` | 5 | 2026-2026 | {"sort": "relevance_score:desc", "type": "article", "language": "it"} \| OA=True |
| 2 | `openalex` | `career guidance Italy secondary school` | 5 | 2026-2026 | {"sort": "cited_by_count:desc", "type": "article"} \| OA=True |
| 3 | `semanticscholar` | `career guidance Italy education` | 5 | 2026-2026 | - \| OA=True |
| 4 | `crossref` | `orientamento universitario Italia` | 5 | 2026-2026 | {"type": "journal-article"} \| OA=True |
| 5 | `openalex` | `vocational guidance Italy students` | 5 | 2026-2026 | {"sort": "relevance_score:desc", "type": "article", "language": "en"} \| OA=True |



---

## 3. Esiti della Ricerca e Quantificazione dei Volumi (Flusso PRISMA & Screening)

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


---

## 4. Tassonomia e Schemi di Classificazione Applicati
### 4.1 Tassonomia delle Metodologie di Ricerca (M1 - M8)

Tutti gli articoli del corpus sono stati analizzati e classificati secondo la tassonomia metodologica standardizzata descritta nello schema `categories.json`:

| Codice Metodo | Etichetta Metodologica | Descrizione Operativa | Frequenza nel Master Validated | % sul Totale |
|:---:|:---|:---|:---:|:---:|
| **M1** | Review narrativa | Analisi descrittiva e sintetica della letteratura esistente su un tema specifico. | 121 | 26.9% |
| **M2** | Systematic review | Revisione sistematica di studi selezionati secondo protocolli rigorosi (es. PRISMA). | 128 | 28.5% |
| **M3** | Studio qualitativo | Indagine basata su interviste, osservazioni o analisi testuale per comprendere fenomeni complessi. | 45 | 10.0% |
| **M4** | Azione di ricerca (Action research) | Ricerca condotta all'interno del contesto educativo per sviluppare e valutare interventi pratici. | 24 | 5.3% |
| **M5** | Analisi documentale/storica | Studio di fonti storiche, documenti d'epoca o archivi per ricostruire processi passati. | 34 | 7.6% |
| **M6** | Survey/questionario | Raccolta dati quantitativi tramite questionari a studenti o docenti su conoscenze e atteggiamenti. | 65 | 14.5% |
| **M7** | Analisi bibliografica | Elaborazione di liste bibliografiche, recensioni di libri o analisi del contenuto editoriale. | 24 | 5.3% |
| **M8** | Case study | Esame approfondito di un caso specifico (es. una scuola, un progetto locale) per trarre implicazioni generali. | 41 | 9.1% |

### 4.2 Tassonomia dei Filoni Tematici Emergenti (T1 - T10)

La sintesi narrativa e l'organizzazione tematica del corpus ad alta pertinenza ($\ge 4$) si articolano in **10 filoni tematici emergenti**:

| # | Filone Tematico | Studi Inclusi | Descrizione e Focus dell'Area |
|:---:|:---|:---:|:---|
| 1 | **Orientamento scolastico (generale)** | 29 | Pratiche di orientamento nella scuola secondaria di primo e secondo grado, continuità tra cicli e scelta dei percorsi. |
| 2 | **Equità, inclusione e popolazioni fragili** | 57 | Orientamento per studenti con disabilità, BES, background migratorio, genere (STEM) e condizione socio-economica svantaggiata. |
| 3 | **Modelli teorici e Life Design** | 70 | Approcci costruttivisti e contestualisti (Savickas, Guichard, Lent), Life Design, Career Construction Theory e Social Cognitive Career Theory. |
| 4 | **Efficacia degli interventi** | 33 | Studi empirici di valutazione dell'impatto (quasi-sperimentali, longitudinali) di percorsi orientativi e counselling su outcome educativi. |
| 5 | **Transizione scuola-lavoro ed employability** | 9 | Sviluppo delle competenze di occupabilità, inserimento lavorativo dei diplomati e laureati, e competenze per la gestione della carriera (CMS). |
| 6 | **Costrutti psicologici della carriera** | 78 | Analisi di autoefficacia decisionale, adattabilità professionale, intelligenza emotiva e chiarezza dell'identità vocazionale. |
| 7 | **Green, sostenibilità e decent work** | 23 | Competenze per la transizione ecologica (green skills), lavoro dignitoso (Decent Work) e sostenibilità delle carriere. |
| 8 | **Orientamento universitario, transizione e dropout** | 47 | Transizione scuola-università, tutorato formativo, prevenzione dell'abbandono accademico e autovalutazione all'ingresso. |
| 9 | **Didattica orientativa e riforma italiana** | 7 | Moduli curricolari di 30 ore, didattica per competenze, E-Portfolio, figura del docente tutor e orientatore ai sensi del D.M. 328/2022. |
| 10 | **IA nell'orientamento** | 24 | Applicazione di intelligenza artificiale, chatbot, algoritmi di raccomandazione e tool digitali per l'orientamento e la didattica. |

### 4.3 Matrice di Copertura delle 13 Aree del D.M. 328/2022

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


---

## 5. Esiti e Classificazioni per Rivista, Autori e Poli Scientifici
### 5.1 Top Riviste Scientifiche Internazionali

I principali periodici internazionali ad alto impatto censiti nel corpus dell'Osservatorio comprendono:

1. **International Journal for Educational and Vocational Guidance** (*44 articoli*): La rivista di riferimento dell'IAEVG/AIOVP. Copre modelli di career counseling, Life Design, transizioni ed efficacia degli interventi.
2. **British Journal of Guidance & Counselling** (*28 articoli*): Focus su teorie del counselling, orientamento scolastico e professionale nei contesti europei.
3. **Journal of Career Development** (*21 articoli*): Ricerche empiriche e quantitative sui costrutti psicologici di carriera, autoefficacia e adattabilità.
4. **Frontiers in Psychology** (*17 articoli*): Studi interdisciplinari su competenze socio-emotive, benessere psicologico e scelta formativa.
5. **Journal of Vocational Behavior** (*8 articoli*): Studi quantitativi di alto profilo metodologico su Social Cognitive Career Theory, employability e sviluppo professionale.


### 5.2 Riviste delle Società Pedagogiche Italiane (DOAJ + DeepSeek)

Il ciclo integrativo di ricerca sulle riviste delle **Società Pedagogiche Italiane** (SIPED, SIRD, SIREF, SIREM, SIO) ha censito **64 articoli rilevanti** distribuiti sulle seguenti testate accreditati ANVUR:

- **Form@re / Formare** (*21 articoli*): Rivista open access specializzata in formazione in rete, didattica orientativa, bilancio di competenze e tecnologie educative. Include contributi fondamentali su carriere e competenze orientative (Bassi, 2025).
- **Formazione & Insegnamento** (*10 articoli*): Organo della SIREF (Società Italiana di Ricerca sull'Educazione e sulla Formazione). Pubblica le ricerche recenti sulle attività di orientamento nelle scuole liguri (Parmigiani et al., 2025) e il ruolo dei docenti tutor.
- **Journal of Educational, Cultural and Psychological Studies (JECPS)** (*7 articoli*): Rivista promossa dal Dipartimento di Scienze dell'Educazione di Roma Tre / SIPED. Focus su valutazione, autoefficacia e competenze strategiche (Margottini et al.).
- **Educational Reflective Practices** (*5 articoli*): Ricerche sulle pratiche riflessive, orientamento formativo e trasformazioni del lavoro.
- **Excellence and Innovation in Learning and Teaching** (*5 articoli*): Organo SIRD (Società Italiana di Ricerca Didattica). Articoli dedicati all'orientamento attivo nella transizione scuola-università-lavoro (Sicurello, 2025).
- **Pedagogia Oggi**: Testata storica della SIPED. Ospita il saggio critico-costruttivo di Massimo Margottini (2023) sulle Linee Guida per l'Orientamento D.M. 328/2022.
- **MeTis - Mondi Educativi**, **Studi sulla Formazione**, **Annali online della Didattica e della Formazione Docente**.


### 5.3 Poli Accademici e Autori Italiani di Riferimento

Dall'analisi delle affiliazioni e dei dati bibliometrici emergono **7 principali poli scientifici italiani** attivi nella ricerca sull'orientamento:

1. **Polo di Roma Tre / La Sapienza (Roma):** Focus su didattica orientativa, autoregolazione dell'apprendimento, competenze strategiche e valutazione formativa (*M. Margottini, M. Pellerey, G. Domenici*).
2. **Polo di Padova (Università degli Studi di Padova):** Centro di eccellenza internazionale sul Life Design, orientamento inclusivo, disabilità e career adaptability (*L. Nota, S. Soresi, M.C. Ginevra, T. Santilli*).
3. **Polo di Firenze (Università degli Studi di Firenze):** Ricerche su employability nell'istruzione superiore, transizioni e Decent Work / Career Sustainability (*V. Boffo, A. Di Fabio*).
4. **Polo di Perugia (Università degli Studi di Perugia):** Orientamento narrativo, educazione alla lettura e strategie didattiche orientative (*F. Batini*).
5. **Polo INAPP (Istituto Nazionale per l'Analisi delle Politiche Pubbliche):** Monitoraggio delle politiche nazionali di orientamento, standard professionali e sistema informativo (*U. Grimaldi*).
6. **Polo di Genova (Università degli Studi di Genova):** Ricerca empirica recente sul recepimento scolastico delle figure di tutor e orientatori (*D. Parmigiani et al.*).
7. **Polo di Verona / Padova (Didattica e Transizione):** Orientamento attivo università-scuola e raccordo PNRR (*A. Da Re, C. Tino*).


---

## 6. Censimento e Classificazione dei 449 Studi Validati (Master Validated)

Viene di seguito riportato l'elenco integrale dei **449 studi scientifici validati** (pertinenza $\ge 3$) appartenenti al **Master Validated Dataset** (`master_validated_2026-07-23.json`), derivanti dall'unione e deduplicazione di tutte le ricerche condotte.

Per ciascuno studio sono indicati: **Titolo, Autori, Anno, Rivista / Fonte, Punteggio Pertinenza (Rel 3-5), Metodologia (M1-M8) e Categorie Tematiche**.


| # | Titolo dello Studio | Autori | Anno | Rivista / Fonte | Rel | Metodo | Categorie Tematiche |
|---|---|---|---|---|:---:|:---:|---|
| 1 | Career Maturity and Career Decision-Making Self-Efficacy as Predictors of Career Adaptability among Students in Foundation Program, Universiti Putra Malaysia | Abdul Rahim, Nor Syazila; Wan Jaafar, Wan Marzuki; Mohamad Arsad, Nurazidawati | 2021 | Asian Journal of University Education | 5 | `M2` | T2; T3 |
| 2 | Career Guidance Services in Public Senior Secondary Schools in Kano, Nigeria | Abubakar, Isa Ado | 2019 | Asian Journal of University Education | 5 | `M2` | T1; T5 |
| 3 | Career Guidance to Lessen Inequalities in Education: Internal Evidence from OECD-PISA 2018 Data | Tommaso Agasisti; José M. Pastor; Ángel Soler; Iván Vicente | 2025 | Education Economics | 5 | `M2` | T1; T8 |
| 4 | Guidance and Education, an Analysis of Young Peoples&apos; Discontinuous School Pathways: The Guidance-Oriented Approach of Educational Institutions | Aisenson, Gabriela; Legaspi, Leandro Pablo María; Valenzuela, Viviana; Czerniuk, Renee; Miguelez, Violeta Vicente; Moulia, Lourdes; Larriba, Gerardo; Solano, Lila; Alonso, Diego Eduardo | 2022 | International Journal for Educational and Vocational Guidance | 4 | `M1` | T8; T5 |
| 5 | Crafting your Career: How Career Competencies Relate to Career Success via Job Crafting | Jos Akkermans; Maria Tims | 2016 | Applied Psychology | 4 | `M3` | T2; T3 |
| 6 | #Trending topics in careers: a review and future research agenda | Jos Akkermans; Stella Kubasch | 2017 | Career Development International | 3 | `M1` | T3; T7 |
| 7 | Career Adaptability as a Predictor of Job Search Intentions and Career Readiness of Young Adults in the United Arab Emirates | Al-Waqfi, Mohammed A.; Tlaiss, Hayfaa; Ghoudi, Kilani | 2023 | Journal of Career Development | 5 | `M2` | T5; T3 |
| 8 | Importance of Skills Development for Ensuring Graduates Employability: The Case of Bangladesh | Md Jahangir Alam; Keiichi Ogawa; Sheikh Rashid Bin Islam | 2022 | Social Sciences | 3 | `M3; M6` | T2; T7 |
| 9 | Green Alignment, Green Vocational Education and Training, Green Skills and Related Subjects: A Literature Review on Actors, Contents and Regional Contexts | Annabell Albertz; Matthias Pilz | 2025 | International Journal of Training and Development | 3 | `M1` | T7 |
| 10 | An Investigation of Occupational Awareness, Career Adaptability and Career Anxiety amongst Tertiary Education Students: Testing a Moderation Model | Sarah L. Alexander; Jason Skues; Lisa Wise; Jessica Sharp | 2025 | Education & Training | 5 | `M2` | T2; T11 |
| 11 | Aspettative educative future degli allievi categorizzati con e senza bisogni educativi speciali: un’analisi comparativa includendo variabili individuali e contestuali | A. Ambrosetti; Sandra Fenaroli; Sara Benini | 2022 | Swiss Journal of Educational Research | 3 | `M3; M6` | T3; T6 |
| 12 | Diverse Histories, Common Ground and a Shared Future: The Education of Career Guidance and Counselling Professionals in the Nordic Countries | Andreassen, Inga H.; Einarsdóttir, Sif; Lerkkanen, Jukka; Thomsen, Rie; Wikstrand, Frida | 2019 | International Journal for Educational and Vocational Guidance | 5 | `M4; M8` | T4; T11 |
| 13 | Careers Leadership in Practice: A Study of 27 Careers Leaders in English Secondary Schools | Andrews, David; Hooley, Tristram | 2019 | British Journal of Guidance & Counselling | 5 | `M6` | T1; T4 |
| 14 | Ricerche in corso | Angelini, Cinzia; Margottini, Massimo; La Rocca, Concetta; De Carlo, Federica; Dragoni, Daniele; Scarpelli, Giulia | 2025 | CADMO | 5 | `M1` | T1 |
| 15 | Orientamento e peer tutoring. Un processo pedagogico innovativo per facilitare e accompagnare l'avvio del percorso universitario. | C Annovazzi; E Camussi; D Meneghetti; Stefania Ulivieri Stiozzi; Franca Zuccoli | 2018 | BOA (University of Milano-Bicocca) | 4 | `M4; M5` | T3 |
| 16 | Factors Predicting Career Choice among Malaysian Students in Skills-Based Training Institutions | Ashari, Zool Hilmi Mohamed; Azman, Norzaini; Rasul, Mohamad Sattar | 2019 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T1; T3 |
| 17 | Career Development: The Role of Career Counsellor towards Job Counselling | Asrowi; Hanif, Muhammad; Setiawan, Budi | 2021 | International Journal of Instruction | 5 | `M2` | T1; T3 |
| 18 | Vocational interests and career indecision in Switzerland and Burkina Faso: Cross-cultural similarities and differences | Kokou A. Atitsogbe; Issa Abdou Moumoula; Shékina Rochat; Jean‐Philippe Antonietti; Jérôme Rossier | 2018 | Journal of Vocational Behavior | 5 | `M2` | T3 |
| 19 | Vocational Values Scale: Initial Development and Testing of the Student Form (VVS-S) | Kokou A. Atitsogbe; Jean-Luc Bernaud | 2024 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T11 |
| 20 | The Incremental Validity of Career Adaptability in Predicting Academic Performance | Avram, Eugen; Burtaverde, Vlad; Zanfirescu, Andrei-?erban | 2019 | Social Psychology of Education: An International Journal | 4 | `M2` | T3; T11 |
| 21 | Fitting the STEM Interests of Middle School Children into the RIASEC Structural Space | Babarovic, Toni; Devic, Ivan; Burušic, Josip | 2019 | International Journal for Educational and Vocational Guidance | 4 | `M2` | T1; T3 |
| 22 | The Relationship between Career Decision-Making Self-Efficacy and Vocational Outcome Expectations of Preservice Special Education Teachers | Baglama, Basak; Uzunboylu, Huseyin | 2017 | South African Journal of Education | 5 | `M2` | T4; T11 |
| 23 | I Don&apos;t Think Anyone Here Has Thought about Career Really: What the Concept of &quot;Career&quot; Means to Norwegian Teenagers and School Counsellors | Bakke, Ingrid Bårdsdatter; Hooley, Tristram | 2022 | Scandinavian Journal of Educational Research | 5 | `M1; M8` | T1; T10 |
| 24 | Career and Cultural Context: Collective Individualism, Egalitarianism and Work-Centrality in the Career Thinking of Norwegian Teenagers | Bakke, Ingrid Bårdsdatter | 2023 | British Journal of Guidance & Counselling | 5 | `M1` | T1; T3 |
| 25 | The Life Design Group: A Case Study Vignette in Group Career Construction Counseling | Barclay, Susan R.; Stoltz, Kevin B. | 2016 | Journal of Student Affairs Research and Practice | 5 | `M6` | T2; T3 |
| 26 | Origini sociali, consiglio orientativo e iscrizione al liceo: un'analisi basata sui dati dell'Anagrafe Studenti | Carlo Barone; Gianluca Argentin; Gianna Barbieri | 2017 | HAL (Le Centre pour la Communication Scientifique Directe) | 4 | `M5; M6` | T3 |
| 27 | Assessment of Positive Psychology Course According to Comments and Life Satisfaction Levels of Counselor Candidates | Bas, Asli Uz | 2016 | Journal of Education and Training Studies | 3 | `M2; M7` | T3; T4 |
| 28 | Counselling Services and Career Choice among Senior Secondary School Students in Uyo Education Zone in Akwa Ibom State | Bassey, Offiong James; Edet, Jessie Ime | 2018 | Journal on School Educational Technology | 5 | `M2` | T1 |
| 29 | Career guidance for life: what skills for a new work culture? | Miriam Bassi | 2025 | Formare | 5 | `teorico` | policy |
| 30 | L'orientamento narrativo | Federico Batini | 2006 | M@GM@ | 5 | `teorico` | orientamento-scolastico |
| 31 | Racconti che fanno esistere | Federico Batini | 2007 | M@GM@ | 4 | `teorico` | orientamento-scolastico |
| 32 | What steps toward school learning? | Federico Batini | 2015 | Encyclopaideia | 3 | `teorico` | policy |
| 33 | Alternanza scuola-lavoro: storia, progettazione, orientamento, competenze | Federico Batini; Maria Ermelinda De Carlo | 2016 | IRIS Research product catalog (Sapienza University of Rome) | 4 | `M1` | T3; T4 |
| 34 | Élite sport & employability: Theoretical frameworks, policies and educational perspectives | Sergio Bellantonio; Domenico Tafuri | 2019 | Formare | 3 | `teorico` | transizione-lavoro |
| 35 | Re-orientate in prison. A training for a new life project | Caterina Benelli; Roberta Paleani | 2019 | Formare | 4 | `qualitativo` | orientamento-scolastico |
| 36 | Orientare nelle transizioni le scuola-universita-lavoro promuovendo le character skills | Marco Bentivogli | 2024 | Virtual Community of Pathological Anatomy (University of Castilla La Mancha) | 5 | `M1` | T3; T7 |
| 37 | Competenze trasversali e orientamento. Una nuova lettura delle Linee Guida MIUR (ai tempi del coronavirus) | Stefano Benvenuti; Roberto Tofanini | 2020 | Use Siena air (University of Siena) | 5 | `M1` | T2; T3 |
| 38 | Nuovi paradigmi formativi per una nuova integrazione tra scuola e lavoro : sviluppare la cultura dell’apprendistato attraverso il seamless learning / New educational paradigms for a new integration between school and work : develop the apprenticeship’s culture through the seamless learning | Manuel Beozzo; Matteo Colombo | 2019 | Publication Server of the Catholic University Eichstätt-Ingolstadt (Catholic University of Eichstätt-Ingolstadt) | 3 | `M1; M5` | T4; T3 |
| 39 | L’Apprendistato in Alto Adige. Presentazione e valutazione critica di un modello di successo | Paolo Bertuletti | 2016 | Aisberg (University of Bergamo) | 4 | `M1` | T3; T7 |
| 40 | Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta | Paolo Bertuletti; G. Ghitti; Andrea Potestio | 2025 | EDUCATIONAL REFLECTIVE PRACTICES | 4 | `M8` | T3; T4 |
| 41 | SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MODEL OF INNOVATIVE AND ORIENTATIVE TEACHING IN A FIRST LEVEL SECONDARY SCHOOL | Antonio Bevilacqua; Alfonso Filippone | 2023 | MeTis - Mondi educativi Temi indagini suggestioni | 3 | `M5; M8` | T1; T3 |
| 42 | Genere e tecnologia: prospettive di significato e distorsioni di futuri educatori professionali socio-pedagogici | Francesca Bianchi; Alessandra Romano; Mario Giampaolo | 2021 | Ocula | 3 | `M3` | T8; T1 |
| 43 | I colloqui di orientamento per facilitare il successo accademico: una indagine sperimentale | Valeria Biasi; Nazarena Patrizi; Conny De Vincenzo; Mauro Mosca | 2017 | Journal of Educational, Cultural and Psychological Studies | 5 | `sperimentale` | orientamento-universitario |
| 44 | Studio 3: ricerca retrospettiva - Gli effetti a medio termine | ROBERTA BIOLCATI; GIACOMO MANCINI; ELISA TRUFFELLI | 2025 | Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna) | 5 | `M3; M6` | T3; T4 |
| 45 | Sex Differences in Career Guidance of Undergraduate Math Students and the Relation to Help-Seeking Behaviors | Blondeau, Lauren; Awad, Germine H. | 2017 | Journal of Career Development | 5 | `M2` | T2; T11 |
| 46 | Professione orientatore: analisi comparativa tra Italia e altre nazioni europee | Diego Boerchi; Simona Benini; Serena Tacconi | 2024 | Community Notebook People Education and Welfare in the Society 5 0 | 5 | `M1; M5` | T3 |
| 47 | The Transition to Work: Higher Education and Future | Vanna Boffo | 2019 | Formare | 5 | `teorico` | transizione-lavoro |
| 48 | Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione | Vanna Boffo | 2020 | Florence Research (University of Florence) | 5 | `M1` | T3; T7 |
| 49 | The Dimension of Policies to Foster Employability in Higher Education | Vanna Boffo; Letizia Gamberi; Anike Odusanya; Reem Akkeila | 2022 | Sisyphus | 4 | `teorico` | policy |
| 50 | Universita e territorio: il Patto educativo di comunita come risposta sistemica alla crisi educativa | A. Bonura | 2025 | Nova Science Publishers (Nova Science Publishers, Inc.) | 3 | `M8` | T3; T7 |
| 51 | Il modello di orientamento "a stanze" | Marco Brambilla; Stefano Castelli; Luca Vanin | 2006 | Italian Journal of Educational Technology | 4 | `qualitativo` | orientamento-universitario |
| 52 | Innovating the learning offer to combat school dropout: the role of alternating experiences | Davide Richard Bramley | 2025 | Form re - Open Journal per la formazione in rete | 4 | `M1` | T3; T4 |
| 53 | Career Construction Materials: The Story of a Career Development Curriculum in a Turkish School | Briddick, William C.; Sensoy-Briddick, Hande; Savickas, Suzanne | 2018 | Early Child Development and Care | 5 | `M6` | T1; T3 |
| 54 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Employees’ perceptions of our future workplace | David Brougham; Jarrod Haar | 2017 | Journal of Management & Organization | 3 | `M3; M6` | T1; T2 |
| 55 | Intrapreneurial Self-Capital per il XXI secolo: nuove prospettive di ricerca e intervento | Ornella Bucci | 2017 | Florence Research (University of Florence) | 5 | `M1` | T3; T10 |
| 56 | La Bussola e il Cielo. Percorsi di Orientamento formativo per la Scuola Secondaria di primo grado | Ornella Bucci; Giulia Lucchesi; Rossana Mecatti | 2019 | Formazione & Insegnamento | 5 | `teorico` | orientamento-scolastico |
| 57 | Il laboratorio di bilancio di competenze: Una ricerca qualitativa relativa agli apprendimenti e all'utilità percepite dagli studenti | Giulia Bucciol; Cristina Zaggia | 2024 | Formazione & Insegnamento | 5 | `qualitativo` | career-assessment |
| 58 | Global Assessment // Local Impact. Snapshots. Issue 18 | Sarah Buckley | 2024 | Australian Council for Educational Research | 5 | `M8` | T1; T5 |
| 59 | Using the Self-Directed Search in the Career Construction Interview | Bullock-Yowell, Emily; Reardon, Robert C. | 2022 | International Journal for Educational and Vocational Guidance | 5 | `M1` | T3; T7 |
| 60 | Providing an Inclusive Career Guidance for Students with Special Educational Needs in Kazakhstani Schools | Laura A. Butabayeva; Svetlana K. Ismagulova; Gulbarshin A. Nogaibayeva; Umirbekova Akerke Nurlanbekovna; Aidana K. Zhussip | 2024 | Novitas-ROYAL (Research on Youth and Language) | 5 | `M1; M8` | T9; T1 |
| 61 | Future Orientation as a Mediator between Career Adaptability and Life Satisfaction in University Students | Cabras, Cristina; Mondo, Marina | 2018 | Journal of Career Development | 4 | `M2` | T2; T11 |
| 62 | Efficacy of a Group Career Construction Intervention with Urban Youth of Colour | Cadaret, Michael C.; Hartung, Paul J. | 2021 | British Journal of Guidance & Counselling | 5 | `M7` | T1; T3 |
| 63 | Life Designing in a Collegiate Career Course: The Post-Course Narratives of Students Who Completed a Life Design Career Course | Amy K. Calapa | 2020 | ProQuest LLC | 5 | `M1` | T3; T2 |
| 64 | Constructing Construction Careers: The Case for the Building Trades | Callanan, Gerard; Perri, David | 2020 | Education & Training | 4 | `M4` | T5; T7 |
| 65 | La figura del tutor personalizado en educación superior a través de la inteligencia generativa. Una mirada desde el estudiante y el docente universitario | Calle-Molina, Maria Alexandra | 2026 | KIRIA: Revista Científica Multidisciplinaria | 3 | `M6` | T1; T5 |
| 66 | Verso un modello psicologico di career management nella condizione “Not in Employment, nor in Education or Training”: uno studio esplorativo sui NEET | Dominga Camardella; Amelia Manuti; Maria Luisa Giancaspro; Luisa María | 2017 | CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro) | 5 | `M3` | T3 |
| 67 | L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI | Elisabetta Camerlo | 2020 | Riviste UNIMI (Università degli studi di Milano) | 5 | `M4` | T3; T8 |
| 68 | A Framework to Think of School and Career Guidance in a VUCA World | Canzittu, Damien | 2022 | British Journal of Guidance & Counselling | 5 | `M5` | T1; T2; T3; T5 |
| 69 | Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania | Rosaria Capobianco | 2025 | Form re - Open Journal per la formazione in rete | 5 | `M1; M8` | T3; T5 |
| 70 | Life Design Group-Based Intervention Fostering Vocational Identity, Career Adaptability, and Career Decision-Making Self-Efficacy | Cardoso, Paulo; Duarte, Maria Eduarda; Pacheco, Lisandra; Janeiro, Isabel Nunes | 2022 | Cypriot Journal of Educational Sciences | 5 | `M6; M7` | T1; T3 |
| 71 | Career Readiness in the Pandemic: Insights from New International Research for Secondary Schools. OECD Education Policy Perspectives. No. 44 | nan | 2021 | OECD Publishing | 5 | `M2; M4` | T1; T5 |
| 72 | Dall’acquisizione delle soft e life skills alla formazione del sé: l’implementazione di un approccio esperienziale attraverso i PCTO per la costruzione di un nuovo sguardo sul mondo | Chiara Carletti | 2023 | IUL Research | 5 | `M4; M8` | T2; T4 |
| 73 | Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. | de carlo | 2025 | Iris (Roma Tre University) | 5 | `M3; M8` | T1; T3 |
| 74 | Why Australian Female High School Students Do Not Choose Construction as a Career: A Qualitative Investigation into Value Beliefs about the Construction Industry | Carnemolla, Phillippa; Galea, Natalie | 2021 | Journal of Engineering Education | 5 | `M1` | T3; T7 |
| 75 | Developing Lifelong Guidance and Counselling Prospective by Addressing Individual and Collective Experience of Humanness, Humanity and the World | Carosin, Emilie; Canzittu, Damien; Loisy, Catherine; Pouyaud, Jacques; Rossier, Jérôme | 2022 | International Journal for Educational and Vocational Guidance | 5 | `M5` | T1; T5; T7 |
| 76 | Pre-College Career Guidance on Student Persistence and Performance at a Small Private University | Carson, Raymond D.; Reed, Philip A. | 2015 | Career and Technical Education Research | 5 | `M3` | T1; T2 |
| 77 | Orientare e orientarsi. Dispositivi ed esperienze per l’educazione alla scelta in ambito scolastico | Cristina Maria Teresa Casaschi | 2015 | Aisberg (University of Bergamo) | 5 | `M1` | T3 |
| 78 | Recommendations for confronting vocational education dropout: a literature review | Antoni Cerdà-Navarro; Jaume Sureda Negre; Rubén Comas Forgas | 2017 | Empirical research in vocational education and training | 4 | `M2` | T3 |
| 79 | The Development of Life and Career Skills in 21st Century Test for Undergraduate Students | Chaiyama, Nuanphan; Kaewpila, Nimnoul | 2022 | European Journal of Educational Research | 4 | `M3` | T3 |
| 80 | Factors Affecting Career Goals of Taiwanese College Athletes from Perspective of Social Cognitive Career Theory | Chan, Chun-Chen | 2020 | Journal of Career Development | 4 | `M5` | T2; T11 |
| 81 | Social-Cognitive Predictors of College Athletes&apos; Career Decision-Making: A Longitudinal Test of Career Self-Management Model | Chun-Chen Chan; Su-Ching Chen | 2025 | Journal of Career Development | 5 | `M2` | T2; T5 |
| 82 | Factors Influencing the Career Decision Self-Efficacy and Outcome Expectations of College Students with Disabilities | Chao, Si-Yi; Chen, Roy K.; Grizzell, Saara T.; Wilson, Keith B.; Lewis, Terri A. | 2022 | Rehabilitation Research, Policy, and Education | 5 | `M2` | T9; T5 |
| 83 | Optimism, Career Decision Self-Efficacy and Career Indecision among Greek Adolescents | Charokopaki, Argyro; Argyropoulou, Katerina | 2019 | Education Quarterly Reviews | 5 | `M2` | T1; T11 |
| 84 | «Orientamento e apprendimento lungo il corso della vita. Una sfida per la formazione superiore universitaria». «Laicità politica e filosofica ed esercizio del libero pensiero: una tradizione caduta in disuso?». (Un. «Roma Tre», 22-24 ottobre 2012) | Alessia Checchi | 2012 | Journal of Educational, Cultural and Psychological Studies | 4 | `teorico` | orientamento-universitario |
| 85 | Adolescent-Parent Career Congruence and Career Adaptability in High School Students: Learning Factors&apos; Mediation | Wanyu Chen; Lejin Yang; Longji Li; Kaixu Shao; Wei Wang; Feng Wang | 2025 | Journal of Career Development | 5 | `M2` | T1; T3 |
| 86 | The Influence of Physical Activity on University Students&apos; Career Adaptability: A Chain-Mediated Model | Yanlan Chen; Syed Kamaruzaman Syed Ali; Hutkemri Zulnaidi; Annisaa Basar | 2025 | SAGE Open | 3 | `M2` | T3; T2 |
| 87 | High School Students&apos; Career Decision-Making Difficulties: A Multi-Factor Analysis Based on Career Construction Theory | Huaruo Chen; Huadi Wang; Ya Wen; Xueping Shen; Jie Xu; Xueying Gu; Wanru Song | 2025 | Psychology in the Schools | 5 | `M2` | T1; T3 |
| 88 | Thinking Styles and Career Decision-Making Self-Efficacy among Deaf or Hard of Hearing, and Hearing Students | Cheng, Sanyin; Sin, Kuen Fung | 2021 | Exceptionality | 5 | `M2` | T11; T9 |
| 89 | Servizi di tutoring e orientamento all’università: uno sguardo all’Europa | Gina Chianese | 2018 | ArTS Archivio della ricerca di Trieste (University of Trieste https://www.units.it/) | 5 | `M1` | T3 |
| 90 | Aspetti strategici, motivazionali ed emotivi e successo accademico. Progettazione e conduzione di un'indagine sugli studenti dell'Università di Padova [Technical Report Series, 1/2012] | Renata Clerici; Lorenza Da Re; Anna Giraldo; Carolina Mega; Elisa Visentin | 2012 | Padua@research (University of Padova) | 3 | `M3` | T3 |
| 91 | Efficacy of Using Career and Self-Construction to Help Learners Manage Career-Related Transitions | Cook, A.; Maree, J. G. | 2016 | South African Journal of Education | 5 | `M3; M7` | T1; T5 |
| 92 | The Career Decision-Making Self-Efficacy and Career Action Steps of Humanities Students: A Quantitative Survey Analysis | Cordova, Catherine Gorman | 2022 | ProQuest LLC | 5 | `M2` | T2; T11 |
| 93 | Percorsi formativi della Rete dei Musei Universitari Italiani per l'orientamento al metodo e alla cultura scientifica | Elena Corradini | 2017 | IRIS UNIMORE (University of Modena and Reggio Emilia) | 3 | `M5` | T3; T7 |
| 94 | Orientamento e sport: articolazioni pedagogiche | Antonia Cunti | 2017 | Formazione & Insegnamento | 4 | `teorico` | orientamento-scolastico |
| 95 | L'orientamento, il tutorato e l'empowerment in presenza e a distanza nella transiziones all'università: esperienze italiane e spagnole a confronto | Paola Rosa Anna Curatolo | 2014 | Tesis Doctorals en Xarxa (Consorci de Serveis Universitaris de Catalunya) | 5 | `M8` | T3 |
| 96 | Attività Nazionale PCTO 2024/2025 | Francesco D'ALESSIO; E. Di Carlo; Maria Luisa Farina | 2026 | Open MIND | 5 | `M5` | T4 |
| 97 | Loiodice, I. (2004), Non perdere la bussola. Orientamento e formazione in età adulta, Milano, FrancoAngeli. | Rossella D'Ugo | 2006 | Ricerche di Pedagogia e Didattica | 4 | `review` | orientamento-scolastico |
| 98 | Favorire il successo accademico: il Tutorato Formativo fra ricerca e intervento nell’esperienza dell’Università di Padova | Lorenza Da Re | 2018 | Formazione & Insegnamento | 4 | `mixed` | orientamento-universitario |
| 99 | "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali | Lorenza Da Re; Chiara Meneghetti; Roberta Bonelli; Tommaso Feraco | 2024 | EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING | 5 | `M1` | T3; T2 |
| 100 | Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova | Lorenza Da Re; Roberta Bonelli | 2024 | MeTis - Mondi educativi Temi indagini suggestioni | 5 | `M1; M8` | T3; T7 |
| 101 | Strategie di valutazione per contrastare la dispersione universitaria attraverso l’empowerment e per progettare pratiche di orientamento educativo e professionale: un progetto prin delle università di padova e foggia | Lorenza Da Re; Andrea Nigri | 2025 | Community Notebook People Education and Welfare in the Society 5 0 | 5 | `M2` | T3; T1 |
| 102 | University dropout and its determinants: evidence from the University of Padova | Lorenza Da Re; Anna Giraldo; Silvia Meggiolaro; Roberta Bonelli; Claudia Franceschini | 2025 | Formare | 4 | `quantitativo` | dropout |
| 103 | Effectiveness of Career Construction Counselling in Fostering Career Adaptation Strategies | da Silva, Rosana Marques; Luna, Iúri Novaes; Cardoso, Paulo Miguel da Silva; Janeiro, Isabel Nunes | 2023 | International Journal for Educational and Vocational Guidance | 5 | `M7` | T1; T2 |
| 104 | Nudging in education | Mette Trier Damgaard; Helena Skyt Nielsen | 2018 | Economics of Education Review | 3 | `M1` | T3; T7 |
| 105 | The Enhanced Career Decision-Making Self-Efficacy by Emotional Intelligence Depended on Proactive Personality | Darmayanti, Kusumasari K. H.; Salim, Rose Mini Agoes | 2020 | Electronic Journal of Research in Educational Psychology | 5 | `M2` | T1; T3 |
| 106 | Conversate: Supporting Reflective Learning in Interview Practice Through Interactive Simulation and Dialogic Feedback | Taufiq Daryanto; Xiaohan Ding; Lance Wilhelm; Sophia Stil; Kirk McInnis Knutsen; Eugenia Ha Rim Rho | 2025 | Proceedings of the ACM on Human-Computer Interaction | 5 | `M3` | T1; T3 |
| 107 | Orientamento professionale e placement dei cittadini di Paesi Terzi | Federica De Carlo | 2020 | Formazione & Insegnamento | 4 | `teorico` | inclusione |
| 108 | Inclusive practices in time of war: a pedagogical experience with Ukraine women | Federica De Carlo | 2023 | Formare | 4 | `qualitativo` | inclusione |
| 109 | VISITA TÉCNICA EXTENSIONISTA À USINA DE ITAIPU:  O PROJETO TUTOR E APRENDIZAGENS SOCIAIS TECHNICAL VISIT EXTENSIONIST AT THE ITAIPU PLANT: THE TUTOR PROJECT AND SOCIAL LEARNING VISITA TÉCNICA EXTENSIONISTA A LA PLANTA DE ITAIPU: EL PROYECTO TUTOR Y EL APRENDIZAJE SOCIAL | De Lima Dias, Maria Sara; Costa, Ewaldo Cezar da; da Silva Neto, Pedro Moreira | 2025 | Revista Extensão &amp; Sociedade | 4 | `M4; M8` | T3; T7 |
| 110 | Scuola e Orientamento Permanente: Un'indagine campionaria in Calabria | Orlando De Pietro; Michele Capalbo | 2023 | Formazione & Insegnamento | 5 | `quantitativo` | orientamento-scolastico |
| 111 | Orientamento universitario ed eLearning: il progetto E-start delle Facoltà di Agraria e Scienze della Formazione dell’Università degli Studi di Foggia | Annamaria De Santis | 2012 | IRIS UNIMORE (University of Modena and Reggio Emilia) | 5 | `M8` | T3; T7 |
| 112 | Sustainable careers: Towards a conceptual model | Ans De Vos; Béatrice van der Heijden; Jos Akkermans | 2018 | Journal of Vocational Behavior | 3 | `M1` | T7 |
| 113 | Career transitions and employability | Ans De Vos; Sofie Jacobs; Marijke Verbruggen | 2021 | Journal of Vocational Behavior | 4 | `M1` | T3; T7 |
| 114 | Istruzione, formazione, lavoro: scenari complessi. | Giovanna Del Gobbo | 2020 | Florence Research (University of Florence) | 4 | `M1` | T3; T7 |
| 115 | Verso un modello di self-directed career management: una proposta di tirocinio digitale | Giovanna Del Gobbo; Daniela Frison; Marta Pellegrini | 2021 | Florence Research (University of Florence) | 5 | `M4; M6` | T3; T1 |
| 116 | Le officine progettuali S-POT: laboratori per il design di servizi socioeducativi | Rosita Deluigi | 2021 | EDUCATIONAL REFLECTIVE PRACTICES | 4 | `M8` | T3 |
| 117 | From Decent Work to Decent Lives: Positive Self and Relational Management (PS&amp;RM) in the Twenty-First Century | Annamaria Di Fabio; Maureen E. Kenny | 2016 | Frontiers in Psychology | 4 | `M3` | T1; T2 |
| 118 | Green Positive Guidance and Green Positive Life Counseling for Decent Work and Decent Lives: Some Empirical Results | Annamaria Di Fabio; Ornella Bucci | 2016 | Frontiers in Psychology | 4 | `M3` | T7; T1 |
| 119 | EDITORIAL: From meaning of working to meaningful lives: The challenges of expanding decent work | Annamaria Di Fabio; David L. Blustein | 2016 | Frontiers in Psychology | 4 | `teorico` | transizione-lavoro |
| 120 | In an Unpredictable and Changing Environment: Intrapreneurial Self-Capital As a Key Resource for Life Satisfaction and Flourishing | Annamaria Di Fabio; Letizia Palazzeschi; Ornella Bucci | 2017 | Frontiers in Psychology | 4 | `quantitativo` | orientamento-universitario |
| 121 | Intrapreneurial Self-Capital: A Primary Preventive Resource for Twenty-First Century Entrepreneurial Contexts | Annamaria Di Fabio; Mirko Duradoni | 2019 | Frontiers in Psychology | 4 | `teorico` | competenze-trasversali |
| 122 | The Psychology of Sustainability and Sustainable Development: Advancing Decent Work, Inclusivity, and Positive Strength-Based Primary Preventive Interventions for Vulnerable Workers | Annamaria Di Fabio; Andrea Svicher | 2021 | Frontiers in Psychology | 4 | `teorico` | inclusione |
| 123 | A Latent Profile Analysis in Italian Workers: Crucial Ingredients of Career Construction Counseling for Enhancing Gifted and Talented Learners? | Annamaria Di Fabio; Enrico Imbimbo; Andrea Svicher | 2024 | Gifted Education International | 5 | `M2` | T3; T11 |
| 124 | Transitions within the Degree Course in Education: suggestions to re-orient students at university | Diana Carmela Di Gennaro; Francesco Piro; Paola Aiello | 2020 | Formare | 4 | `qualitativo` | orientamento-universitario |
| 125 | The Role of Career Adaptability, the Tendency to Consider Systemic Challenges to Attain a Sustainable Development, and Hope to Improve Investments in Higher Education | Ilaria Di Maggio; Maria Cristina Ginevra; Sara Santilli; Laura Nota; Salvatore Soresi | 2020 | Frontiers in Psychology | 5 | `quantitativo` | orientamento-universitario |
| 126 | Increasing Students&apos; Career Readiness through Career Guidance: Measuring the Impact with a Validated Measure | Dodd, Vanessa; Hanson, Jill; Hooley, Tristram | 2022 | British Journal of Guidance & Counselling | 5 | `M2` | T1; T3 |
| 127 | Development of Life and Career Skills Scale for University Students | Dogru, Mustafa; Celik, Melahat; Koca, Ceren; Tongal, Aysegul | 2022 | Asian Journal of Contemporary Education | 4 | `M2` | T3 |
| 128 | Introducing a sustainable career ecosystem: Theoretical perspectives, conceptualization, and future research agenda | William E. Donald; Béatrice van der Heijden; Yehuda Baruch | 2024 | Journal of Vocational Behavior | 3 | `M1` | T1; T7 |
| 129 | The Industrial Attachment Programme - History, Benefits, Challenges and its Adoption in Zimbabwe: A Review | J. Dondofema; Judy Mwenje; Lovemore Musemwa | 2020 | Asian Journal of Education and Training | 3 | `M1` | T3; T4 |
| 130 | Process Description of a Dialogue-Focused Intervention to Improve Career Guidance Policy in Three Schools | Draaisma, Aniek; Meijers, Frans; Kuijpers, Marinka | 2018 | Australian Journal of Career Development | 5 | `M1; M6; M8` | T1; T4; T10 |
| 131 | The Development of Strong Career Learning Environments: The Project &apos;Career Orientation and Guidance&apos; in Dutch Vocational Education | Draaisma, Aniek; Meijers, Frans; Kuijpers, Marinka | 2018 | Journal of Vocational Education and Training | 5 | `M1` | T3; T7 |
| 132 | Decent Work in Poland: A Preliminary Study. Suggestions for Educational and Counselling Practice | Drabik-Podgórna, Violetta; Podgórny, Marek | 2022 | International Journal for Educational and Vocational Guidance | 4 | `M5; M8` | T5; T7 |
| 133 | LL’intelligenza artificiale generativa: rischi e opportunità in ambito educativo. Il progetto «CounselorBot» per il supporto tutoriale | Dragoni, Daniele; Margottini, Massimo | 2025 | Journal of Educational, Cultural and Psychological Studies (ECPS Journal) | 4 | `M1` | T1 |
| 134 | A Construção da Vida: Um Novo Paradigma para Entender a Carreira no Século XXI | Maria Eduarda Duarte; Maria Célia Lassance; Mark L. Savickas; Laura Nota; Jerome Rossier; Jean-Pierre Dauwalder; Jean Guichard; Salvatore Soresi; Raoul Van Esbroeck; Annelies E. M. van Vianen | 2010 | Interamerican Journal of Psychology | 5 | `teorico` | orientamento-scolastico |
| 135 | Analysis of Relationships between High School Students&apos; Career Maturity, Career Decision-Making Self-Efficacy, and Career Decision-Making Difficulties | Duru, Hazel | 2022 | International Journal of Psychology and Educational Studies | 5 | `M2` | T1; T11 |
| 136 | L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata | Sandra D’Agostino; Silvia Vaccaro | 2021 | Sinappsi | 4 | `M5; M1` | T3; T4 |
| 137 | Metamorfosi del lavoro e funzione orientativa della scuola | Fabrizio d’ANIELLO; Luca Girotti | 2016 | U-PAD Unimc - Open Digital Publications (University of Macerata) | 4 | `M1` | T3; T7 |
| 138 | Predictors of Career Adaptability Skill among Higher Education Students in Nigeria | Amos Shaibu Ebenehi; Abdullah Mat Rashid; Ab. Rahim Bakar | 2016 | International Journal for Research in Vocational Education and Training | 5 | `M6` | T3 |
| 139 | Teachers&apos; Roles and Choice of Subject Combinations in Jinja District, Uganda | Christopher Kisa Ebenezer | 2025 | African Educational Research Journal | 4 | `M3` | T1; T3 |
| 140 | The Career Decision-Making Adaptability Score: Exploration and Validation of Its Predictive Power for Subjective and Objective Career Success | Ebner, Katharina; Paul, Karsten Ingmar | 2023 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T11; T5 |
| 141 | IoT-School Guidance: A Holistic Approach to Vocational Self-Awareness &amp; Career Path | El Mrabet, Hicham; Ait Moussa, Abdelaziz | 2021 | Education and Information Technologies | 5 | `M6` | T1; T3 |
| 142 | Parental Attachment Bonds, Dysfunctional Career Thoughts and Career Exploration as Predictors of Career Decision-Making Self-Efficacy of Grade 11 Students | El-Hassan, Karma; Ghalayini, Nadine | 2020 | British Journal of Guidance & Counselling | 5 | `M2` | T1; T11 |
| 143 | The Impact of Gender Stereotypes on the Self-Concept of Female Students in STEM Subjects with an Under-Representation of Females | Bernhard Ertl; Silke Luttenberger; Manuela Paechter | 2017 | Frontiers in Psychology | 3 | `M6` | T1 |
| 144 | A Longitudinal Study of How Quality Mentorship and Research Experience Integrate Underrepresented Minorities into STEM Careers | Mica Estrada; Paul R. Hernandez; P. Wesley Schultz | 2018 | CBE—Life Sciences Education | 3 | `M2; M8` | T1; T5 |
| 145 | Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19 | Loretta Fabbri; Mario Giampaolo | 2021 | EDUCATIONAL REFLECTIVE PRACTICES | 5 | `M8` | T3 |
| 146 | Orientamento universitario in itinere: principali modalità e strumenti | Sabrina Fagioli | 2019 | ECPS, Journal of educational cultural and psychological studies, The series | 5 | `M1` | T3 |
| 147 | Improving Career Decision Self-Efficacy and STEM Self-Efficacy in High School Girls: Evaluation of an Intervention | Falco, Lia D.; Summers, Jessica J. | 2019 | Journal of Career Development | 5 | `M7` | T1; T3 |
| 148 | Artificial Intelligence-Driven Talent Management System: Exploring the Risks and Options for Constructing a Theoretical Foundation | Ali Faqihi; Shah Jahan Miah | 2023 | Journal of risk and financial management | 3 | `M2` | T1 |
| 149 | Predicting Career Decision-Making Difficulties: The Role of Trait Emotional Intelligence, Positive and Negative Emotions | Forouzan Farnia; Fredrick Muyia Nafukho; K. V. Petrides | 2018 | Frontiers in Psychology | 4 | `M6` | T3 |
| 150 | I Feel Good at School! Reducing School Discomfort Levels through integrated Interventions | Batini Federico; Marco Bartolucci; Ermelinda De Carlo | 2019 | Athens Journal of Education | 3 | `mixed` | dropout |
| 151 | Un dispositivo di self-directed guidance per orientare alle professioni educative | Paolo Federighi; Giovanna Del Gobbo; Daniela Frison | 2021 | EDUCATIONAL REFLECTIVE PRACTICES | 5 | `M8` | T3 |
| 152 | Competenze trasversali e orientamento professionale: uno studio sull'efficacia dei percorsi di formazione tra scuola e lavoro a partire dall'analisi degli indicatori di qualita | Alice Femminini; Sara Germani | 2026 | IRIS Research product catalog (Sapienza University of Rome) | 5 | `M2` | T2; T3 |
| 153 | Innovazione delle competenze e sostenibilità ambientale nella formazione e nel ruolo professionale del tecnico diplomato in Costruzioni Ambiente e Territorio | Gianluigi Ferrario; Andrea Pompigna | 2024 | nan | 3 | `M1; M6` | T7; T4 |
| 154 | Recensione del libro "Orientamento educativo e professionale" Review of the book "Orientamento educativo e professionale" | Ferraro, Speranzina | 2025 | Community Notebook. People, Education and Welfare in the Society 5.0 | 5 | `M1` | T3 |
| 155 | The Impact of COVID-19 on Medical Education | Meganne Ferrel; John Ryan | 2020 | Cureus | 3 | `M1` | T3 |
| 156 | Vocational Identity and Career Construction in Education. Advances in Educational Marketing, Administration, and Leadership (AEMAL) | Fidan, Tuncer, Ed. | 2019 | IGI Global | 5 | `M5` | T1; T5 |
| 157 | Orientamento 4.0: L’Intelligenza artificiale per una transizione scuola–lavoro inclusiva | Izzo Filomena; Sabatano Fausta; Aiello Paola | 2025 | U-PAD Unimc - Open Digital Publications (University of Macerata) | 5 | `M1` | T3; T4 |
| 158 | Educare alla scelta della scuola secondaria di secondo grado e orientare per preparare al futuro | Margherita Fontana | 2018 | International Journal of Developmental and Educational Psychology Revista INFAD de psicología | 5 | `M1` | T3 |
| 159 | Esperti di incertezza: il tutor come connettore sistemico | Laura Formenti | 2018 | BOA (University of Milano-Bicocca) | 3 | `M3` | T3; T5 |
| 160 | Continuità formativa e rispondenza ai fabbisogni di competenze nella filiera lunga IeFP-IFTS-ITS | Massimiliano Franceschetti; Fabrizio Giovannini; Marta Santanicchia | 2022 | INAPP working paper | 3 | `M5` | T3; T7 |
| 161 | Overt and covert: Successful strategies for building employability skills of vocational education graduates | Cath Fraser; Gerard Duignan; Deb Stewart; Agustilia Rodrigues | 2019 | Journal of Teaching and Learning for Graduate Employability | 3 | `M8` | T2; T5 |
| 162 | Exploring the Role of Self-Efficacy in Prospective Teachers&apos; Career Decision-Making | Frazier, Raelynn; Bendixen, Lisa D.; Hoskins, Wendy J. | 2019 | Journal of Ethnographic & Qualitative Research | 5 | `M1` | T3; T5 |
| 163 | Career Coaching to Support Medical Student Career Decision-Making: A Randomized Controlled Trial | Daan A. H. Fris; Annelies E. M. van Vianen; Edwin A. J. van Hooft; Matthijs de Hoog; Anne P. J. de Pagter | 2025 | Advances in Health Sciences Education | 5 | `M7` | T2; T5 |
| 164 | Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. | Glenda Galeotti | 2016 | Florence Research (University of Florence) | 5 | `M4` | T3; T4; T2 |
| 165 | Educational Choice and the Willingness to Apply of Higher Vocational Students in Guangdong Province, China: The Mediating Role of Career Decision-Making Self-Efficacy | Wan-Li Gao; Hsuan-Po Wang | 2024 | Higher Education Studies | 5 | `M2` | T2; T11 |
| 166 | Relationship between Career Adaptability and Competitive Attitudes among Chinese College Students | Wenjuan Gao; Wenhao Tang; Jiang Wang | 2025 | Journal of Adolescence | 4 | `M2` | T3; T2 |
| 167 | Academic Self-Efficacy and Career Decision-Making Self-Efficacy: Effects on Academic Major Satisfaction via Career Optimism | Merve Gerçek; Sevgi Elmas-Atay | 2024 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T2; T3 |
| 168 | Social Capital and Career Adaptability: The Mediating Role of Psychological Capital | Abdolrahim Gheyassi; Amir Alambeigi | 2024 | Higher Education, Skills and Work-based Learning | 5 | `M2` | T3; T2 |
| 169 | Verso la professione psicologica, tra confini incerti e trasformazioni possibili | Chiara Ghislieri | 2017 | Institutional Research Information System University of Turin (University of Turin) | 3 | `M1` | T3 |
| 170 | Parental Interference in Adolescents' Choices and Depressive Symptoms: The Role of Self-Efficacy, School Anxiety, Engagement, and Burnout in a Structural Equation Model | Angelini Giacomo; Buonomo Ilaria; Fiorilli Caterina | 2026 | European Journal of Psychology of Education | 4 | `M2` | T1; T3 |
| 171 | Progettare video immersivi per l’orientamento al lavoro: l’esperienza di Inside a working place | Mario Giampaolo; Caterina Garofano | 2023 | IUL Research | 5 | `sperimentale` | IA-orientamento |
| 172 | Stimulating Resources to Cope with Challenging Times and New Realities: Effectiveness of a Career Intervention | Ginevra, Maria Cristina; Di Maggio, Ilaria; Nota, Laura; Soresi, Salvatore | 2017 | International Journal for Educational and Vocational Guidance | 5 | `M7` | T5; T3 |
| 173 | Development and Validation of an Instrument to Assess Activism towards Environmental and Social Sustainability in Career Counseling | Maria Cristina Ginevra; Ilaria Di Maggio; Sara Santilli; Laura Nota | 2024 | Journal for Social Action in Counseling and Psychology | 5 | `quantitativo` | career-assessment |
| 174 | Predicting Entrepreneurial Career Intentions | Marjan J. Gorgievski; Ute Stephan; Mariola Łaguna; Juan A. Moriano | 2017 | Journal of Career Assessment | 3 | `M6` | T10 |
| 175 | Balancing skills in the digital transformation era: The future of jobs and the role of higher education | Vera G. Goulart; Lara Bartocci Liboni; Luciana Oranges Cezarino | 2021 | Industry and Higher Education | 3 | `M1` | T3; T7 |
| 176 | From Career Guidance to Designing Lives Acting for Fair and Sustainable Development | Guichard, Jean | 2022 | International Journal for Educational and Vocational Guidance | 5 | `M5` | T1; T7 |
| 177 | Explainable AI and machine learning: performance evaluation and explainability of classifiers on educational data mining inspired career counseling | Pratiyush Guleria; Manu Sood | 2022 | Education and Information Technologies | 5 | `M2` | T1; T3 |
| 178 | Development and Initial Validation of a Perceived Future Employability Scale for Young Adults | William Gunawan; Peter A. Creed; A. Ian Glendon | 2018 | Journal of Career Assessment | 4 | `M3; M6` | T3; T2 |
| 179 | The Effect of Professional Ability on the Craftsman Spirit among Secondary Vocational School Students: The Mediating Role of Career Decision-Making Self-Efficacy and the Moderating Role of Goal Achievement | Tengfei Guo; Kexin Lu; Ting He; Maoyong Huang; Yanzhen Xu; Yakun Ni | 2025 | European Journal of Education | 5 | `M2` | T1; T3 |
| 180 | Student Perceptions of Soft Skills &amp; Career Decision Self-Efficacy through Participation in SAE | Haddad, Becky; Marx, Adam A. | 2018 | Journal of Agricultural Education | 4 | `M2` | T3; T5 |
| 181 | Dual-Career Couple Counselling: An Elaboration of Life-Design Paradigm | Hall, Michael E. | 2018 | Australian Journal of Career Development | 5 | `M6; M5` | T5; T12 |
| 182 | Examining the Relevance of Indonesian Vocational High School Career Outcomes to the Labor Market | Hambali, IM | 2019 | Journal of Social Studies Education Research | 4 | `M3` | T5; T1 |
| 183 | Gender-Specific Models of Work-Bound Korean Adolescents' Social Supports and Career Adaptability on Subsequent Job Satisfaction | Han, Hyojung; Rojewski, Jay W. | 2015 | Journal of Career Development | 5 | `M2` | T5; T11 |
| 184 | General Education, Vocational Education, and Labor-Market Outcomes over the Lifecycle | Eric A. Hanushek; Guido Schwerdt; Ludger Woessmann; Lei Zhang | 2016 | The Journal of Human Resources | 4 | `M2` | T3; T7 |
| 185 | The Impressions of School Managers on Psychological Counseling and Guidance Services: A Descriptional Study | Hatunoglu, Bedri Yavuz | 2021 | African Educational Research Journal | 4 | `M1` | T1; T12 |
| 186 | Nordic Research on Educational and Vocational Guidance: A Systematic Literature Review of Thematic Features between 2003 and 2016 | Haug, Erik Hagaseth; Plant, Peter; Valdimarsdóttir, Soffía; Bergmo-Prvulovic, Ingela; Vuorinen, Raimo; Lovén, Anders; Vilhjálmsdóttir, Guðbjörg | 2019 | International Journal for Educational and Vocational Guidance | 5 | `M4` | T1; T10 |
| 187 | &quot;Science of the Singular&quot;: An Explanatory Single Case Study of Whole School Guidance Counselling in Ireland | Hearne, Lucy; King, Paul; Geary, Tom; Kenny, Neil | 2018 | International Journal for Educational and Vocational Guidance | 5 | `M6` | T1; T10 |
| 188 | Desempeño docente tutor y actitudes hacia el estudio en estudiantes de nivel secundaria de Tápuc | Hinostroza Huacho, María Teresa | 2026 | Llimpi | 4 | `M6; M8` | T3; T5 |
| 189 | Exploratory Study of Career Decision Self-Efficacy as the Mediator for Decisional Procrastination, Career Exploration and Career Decision Making Difficulties among Malaysian Undergraduates | Khee Hoong Ho; Wan Marzuki Wan Jaafar; Yusni Mohamad Yusop; Soo Ting T’ng | 2024 | International Society for Technology, Education, and Science | 5 | `M2` | T2; T11 |
| 190 | Exploring the Relationship between Career Adaptability and Transferable Skills: An Intervention Study | Greyson Holliday | 2023 | ProQuest LLC | 5 | `M3` | T3; T5 |
| 191 | Paving the Way: Careers Guidance in Secondary Schools | Holt-White, Erica; Montacute, Rebecca; Tibbs, Lewis | 2022 | Sutton Trust | 5 | `M4` | T1; T5 |
| 192 | How Well Prepared Are Upper Secondary Students to Succeed in Tertiary Education? Education Indicators in Focus. No. 92 | nan | 2026 | OECD Publishing | 4 | `M4` | T1; T2; T8 |
| 193 | Hardiness, Perceived Employability, and Career Decision Self-Efficacy among Taiwanese College Students | Huang, Jie-Tsuen | 2015 | Journal of Career Development | 5 | `M2` | T2; T3 |
| 194 | Effect of Family Influence, Personal Interest and Economic Considerations on Career Choice amongst Undergraduate Students in Higher Educational Institutions of Vehari, Pakistan | Asad Afzal Humayon; Shoaib Raza; Rao Aamir Khan; Noor ul ain Ansari | 2018 | International Journal of Organizational Leadership | 5 | `M6` | T3 |
| 195 | Características, alcances y limitaciones de la acción tutorial en el bachillerato. El papel del docente – tutor | Ibarra Uribe, Luz Marina; Fonseca Bautista, César Darío | 2026 | LATAM Revista Latinoamericana de Ciencias Sociales y Humanidades | 3 | `M8; M3` | T3; T5 |
| 196 | Setting e competenze di accompagnamento nell'esperienza del sistema duale: evidenze da un programma pilota | Silvia Ivaldi; Samuele Poy; Giuseppe Scaratti | 2024 | RICERCHE DI PSICOLOGIA | 4 | `M8` | T3; T4 |
| 197 | Re-conceptualising graduate employability: the importance of pre-professional identity | Denise Jackson | 2016 | Higher Education Research & Development | 4 | `M1` | T3; T5 |
| 198 | What actually works to enhance graduate employability? The relative value of curricular, co-curricular, and extra-curricular learning and paid work | Denise Jackson; Ruth Bridgstock | 2020 | Higher Education | 4 | `M2` | T3; T1 |
| 199 | The Predictability of Demographic Academic Factors on the Career Decision Making and Self-Efficacy of African American Freshman College Students | Patricia A. Jackson | 2021 | ProQuest LLC | 5 | `M2` | T2; T11 |
| 200 | College Students&apos; Adult Attachment and Career Adaptability: Mediation by Maladaptive Perfectionism and Moderation by Gender | Jahng, Kyung Eun; Kim, Daeun | 2021 | Journal of Career Development | 5 | `M2` | T2; T3 |
| 201 | Testing a Mediation Framework for the Link between LGB Identity and Career Decision-Making Self-Efficacy among Sexual Minority College Students | Jang, Hansori | 2017 | ProQuest LLC | 5 | `M2` | T2; T11 |
| 202 | LGB Identity and Career Decision-Making Self-Efficacy among Sexual Minority College Students | Jang, Hansori; Smith, Carol K.; Duys, David K. | 2021 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T3; T11 |
| 203 | Future Time Perspective, Career Adaptability, Anxiety, and Career Decision-Making Difficulty: Exploring Mediations and Moderations | Jia, Yin; Hou, Zhi-Jin; Zhang, Hang; Xiao, Yitao | 2022 | Journal of Career Development | 5 | `M2` | T2; T11 |
| 204 | Career proactivity: A bibliometric literature review and a future research agenda | Zhou Jiang; Ying Wang; Wanlu Li; Kelly Z. Peng; Chia‐Huei Wu | 2022 | Applied Psychology | 5 | `M2; M5` | T3; T7 |
| 205 | Development of e-Career Guidance Programme for Secondary Schools in Akwa Ibom State | John, Imitoro E.; Udofia, Nsikak-Abasi; Udoh, Nsisong A.; Anagbogu, Mercy A. | 2016 | Educational Media International | 5 | `M7; M6` | T1; T6 |
| 206 | Learners&apos; Perceptions of a Career Guidance Curriculum in Different School-Based Support Systems in Switzerland | Kamm, Chantal; Gebhardt, Anja; Gonon, Philipp; Brühwiler, Christian; Dernbach-Stolz, Stefanie | 2020 | Journal of Vocational Education and Training | 5 | `M3` | T1; T5 |
| 207 | A Test of the Career Construction Model of Adaptation in a Sample of Turkish Undergraduate Students: A Two-Wave Longitudinal Mediation Study | Ahmet Kara | 2026 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T3; T11 |
| 208 | The Factors Contribute to Career Adaptability of High-School Students | Karacan-Ozdemir, Nurten; Yerin Guneri, Oya | 2017 | Eurasian Journal of Educational Research | 5 | `M2` | T1; T3 |
| 209 | How Protean Career Orientation Affects Career Decidedness: The Mediating Role of Career Adaptability and Career Decision Self-Efficacy | Saeid Karimi; Mohsen Esmaeili; Ahmad Yaghoubi Farani | 2026 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T2; T3 |
| 210 | Exploring Finnish Guidance Counselors&apos; Conceptions of Career Management Skills | Kettunen, Jaana; Lee, Jeong; Vuorinen, Raimo | 2020 | SAGE Open | 5 | `M1` | T3; T1 |
| 211 | The Relationship between Employability Skills and Career Adaptability: A Case of Undergraduate Students of the United Arab Emirates | Khalid, Khalizani; Ahmad, Abdul Majeed | 2021 | Higher Education, Skills and Work-based Learning | 5 | `M2` | T3; T5 |
| 212 | A Survey on Skill Identification From Online Job Ads | Imane Khaouja; Ismail Kassou; Mounir Ghogho | 2021 | IEEE Access | 3 | `M2` | T1; T3 |
| 213 | Examining Longitudinal Relationships between Dysfunctional Career Thoughts and Career Decision-Making Self-Efficacy in School-to-Work Transition | Kim, Boyoung; Lee, Bo Hyun; Ha, Gyuyoung; Lee, Hong Kwon; Lee, Sang Min | 2015 | Journal of Career Development | 5 | `M2` | T5; T11 |
| 214 | The Role of Senior University Students&apos; Career Adaptability in Predicting Their Subjective Well-Being | Kirdök, Oguzhan; Bölükbasi, Ayten | 2018 | Journal of Education and Training Studies | 5 | `M2` | T2; T3 |
| 215 | Performing Artists&apos; Career Trajectory from a Career Construction Perspective | Ronel Kleynhans; Petrus Nel; Kobus Maree | 2024 | British Journal of Guidance & Counselling | 4 | `M1; M6` | T3; T5 |
| 216 | One Size Doesn’t Fit All: Using Factor Analysis to Gather Validity Evidence When Using Surveys in Your Research | Eva Knekta; Christopher Runyon; Sarah L. Eddy | 2019 | CBE—Life Sciences Education | 4 | `M1; M2` | T1 |
| 217 | Review of: Ilaria Tatulli. Ragazze e donne con disabilità: Percorsi storico-culturali, narrazioni e orientamento formativo [Girls and Women with Disabilities: Historical-Cultural Pathways, Narratives, and Formative Orientation]. Milano: FrancoAngeli, 2023. 179 pp. | Kochanowicz, Aneta M. | 2025 | INSTED: Interdisciplinary Studies in Education &amp; Society | 5 | `M1` | T3; T6 |
| 218 | The Counseling Role of the Teacher in Greek Secondary Schools: Investigating Students&apos; Attitudes toward It | Kouni, Zacharo; Koutsoukos, Marios | 2019 | Education Quarterly Reviews | 4 | `M2` | T1; T9 |
| 219 | Adolescents&apos; Perceptions of Exploring Professional Interests and Preferences Using a Psychometric Tool | Kouni, Zacharo; Koutsoukos, Marios | 2021 | European Journal of Educational Sciences | 5 | `M1` | T1; T3 |
| 220 | An Investigation of Academic Motivation and Career Decidedness among University Students | Özdal Koyuncuoğlu | 2020 | International Journal of Research in Education and Science | 4 | `M6` | T3 |
| 221 | The Role of Family Influence and Academic Satisfaction on Career Decision-Making Self-Efficacy and Happiness | Orhan Koçak; Namık Ak; Sezer Seçkin Erdem; Mehmet Sinan; Mustafa Z Younis; Abdullah Erdoğan | 2021 | International Journal of Environmental Research and Public Health | 4 | `M6` | T3 |
| 222 | Digital Accounting and the Human Factor: Theory and Practice | Shawnie Kruskopf; Charlotta Lobbas; Hanna Meinander; Kira Söderling; Minna Martikainen; Othmar M. Lehner | 2020 | ACRN Journal of Finance and Risk Perspectives | 3 | `M1; M2` | T1; T2 |
| 223 | Professionalising Teachers in Career Dialogue: An Effect Study | Kuijpers, Marinka; Meijers, Frans | 2017 | British Journal of Guidance & Counselling | 5 | `M2; M1` | T4; T1 |
| 224 | Career Guidance in Collaboration between Schools and Work Organisations | Kuijpers, Marinka | 2019 | British Journal of Guidance & Counselling | 5 | `M1; M4; M6` | T1; T5 |
| 225 | Perceived Social Support, Resilience and Career Adaptability among Malaysian University Students: A Structural Equation Model | Divyashine Asok Kumar; Poh Li Lau; Kah Heng Chua; Mohd Awang Idris; Siew Li Goh; Haslee Sharil Lim Abdullah | 2025 | British Journal of Guidance & Counselling | 4 | `M2` | T2; T3 |
| 226 | Perceived Peer Support as a Moderator of the Relationship between Core Self-Evaluations and Career Adaptability among University Students from Papua Region | Kurniasih, Herlina; Salim, Rose Mini Agoes | 2022 | Electronic Journal of Research in Educational Psychology | 5 | `M2` | T2; T3 |
| 227 | Ambienti digitali per lo sviluppo delle competenze trasversali nella didattica universitaria | Concetta La Rocca; Massimo Margottini; Rosa Capobianco | 2014 | Journal of Educational, Cultural and Psychological Studies | 3 | `mixed` | competenze-trasversali |
| 228 | Il Quaderno per riflettere sul Senso della Vita. Orientamento e valori nel progetto di vita di giovani con background migratorio | La Rocca, Concetta; Margottini, Massimo | 2023 | EDUCATIONAL REFLECTIVE PRACTICES | 5 | `M1` | T1 |
| 229 | Narrazioni di narrazioni: orientamento narrativo e progetto di vita (Federico Batini, Gabriel Del Sarto) | Manuela Ladogana | 2007 | M@GM@ | 5 | `review` | orientamento-scolastico |
| 230 | L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public engagement | Manuela Ladogana; Isabella Loiodice; Daniela Dato; Carmen Colangelo | 2018 | MeTis - Mondi educativi Temi indagini suggestioni | 4 | `M4; M8` | T4; T3 |
| 231 | Preparing Mass Communications Students for an Evolving Industry: The Influence of Emotional Intelligence and Extracurricular Involvement on Career Adaptability | LaGree, Danielle; Tefertiller, Alec; Olsen, Katie | 2021 | Journalism and Mass Communication Educator | 5 | `M2` | T3; T5 |
| 232 | The Impact of a College Career Intervention Program on Career Decision Self-Efficacy, Career Indecision, and Decision-Making Difficulties | Michele Chee-Kuan Lam; Angeli Santos | 2017 | Journal of Career Assessment | 5 | `M8` | T3 |
| 233 | A Pilot Result on Applying the Vocational School-Based Program for Vietnamese High School Students Based on a New Individual Guidance Approach | Le, Duy-Hung; Tran-Thi, Thu-Thuy; Cao, Xuan-Hai; Giang, Thien-Vu | 2020 | European Journal of Educational Research | 5 | `M7` | T1; T5 |
| 234 | The Link between Socioeconomic Status and Career Adaptability among Korean Adolescents: The Mediating Role of Parental Career-Related Support | Lee, In Heok | 2018 | Career and Technical Education Research | 5 | `M2` | T1; T3 |
| 235 | The Influences of College Life Adaptation and Career Decision Self-Efficacy on Career Achievement Stress: Focus on Students Majoring in Piano Performance in South Korea | Lee, Heeseung | 2022 | International Journal of Music Education | 4 | `M2` | T2; T11 |
| 236 | A Psychodynamic Approach on Group Career Counseling: A Brazilian Experience of 40 Years | Lehman, Yvette Piha; Ribeiro, Marcelo Afonso; da Conceição Coropos Uvaldo, Maria; da Silva, Fabiano Fonseca | 2015 | International Journal for Educational and Vocational Guidance | 5 | `M1; M6` | T3; T12 |
| 237 | Testing the structure of the Career Decision-Making Difficulties Questionnaire across country, gender, age, and decision status | Nimrod Levin; Hedva Braunstein‐Bercovitz; Yuliya Lipshits‐Braziler; Itamar Gati; Jérôme Rossier | 2019 | Journal of Vocational Behavior | 5 | `M2` | T3 |
| 238 | Do Specific Pedagogies and Problem-Based Teaching Improve Student Employability? A Cross-Sectional Survey of College Students | Kerang Li; Michael Yao‐Ping Peng; Zongmin Du; Jing Li; Ke-Tien Yen; Yu Tsao | 2020 | Frontiers in Psychology | 3 | `M6` | T1; T3 |
| 239 | The Relationship between Social Support and Career Adaptability: The Chain Mediating Role of Perceived Career Barriers and Career Maturity | Li, Tiantian; Tien, Hsiu-Lan Shelley; Gu, Jiyou; Wang, Juanjuan | 2023 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T3; T5 |
| 240 | Regression Tree Analysis of Factors Influencing Career Adaptability in College Students | Xiujun Li; Wanrong Tao; Jing Zhang; Jinxi Luo; Yang Cai; Mianlin Deng; Lulu Hou; Yongyong Yang; Dezhen Xu; Gong Wang; Wendian Shi | 2025 | Education & Training | 5 | `M2` | T2; T3 |
| 241 | Orientamento e inclusione: uno studio di caso nelle scuole secondarie palermitane di primo grado | Leonarda Longo | 2017 | Journal of Educational, Cultural and Psychological Studies | 5 | `case-study` | inclusione |
| 242 | Il dis-orientamento come navigazione nell’incertezza:una ricerca con adolescenti in comunita di indaginefilosofica | Barreneche M. M.; Santi M.; Zorzi E. | 2023 | Padua Research Archive (University of Padova) | 5 | `M3` | T3 |
| 243 | Perceived Organisational Support and University Students&apos; Career Exploration: The Mediation Role of Career Adaptability | Ma, Yin; Bennett, Dawn; Chen, Shih-Chih | 2023 | Higher Education Research and Development | 5 | `M2` | T2; T3 |
| 244 | What Do We Expect from Career Guidance in Schools? A Comparison of the Intended Results in National and School Policy | Martha Magee; Marinka Kuijpers; Piety Runhaar | 2025 | British Journal of Guidance & Counselling | 5 | `M6` | T1; T10 |
| 245 | The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations | Elena Makarova; Belinda Aeschlimann; Walter Herzog | 2019 | Frontiers in Education | 5 | `M6` | T1; T2 |
| 246 | Sistemi educativi, orientamento, lavoro. Nuove generazioni e ricerca pedagogica | Malavasi, Pierluigi | 2023 | Studi sulla Formazione/Open Journal of Education | 5 | `M1` | T3; T7 |
| 247 | La pedagogia, scienza di confine, tra innovazione,  sostenibilità e orientamento efficace | Emiliana Mannese | 2021 | Formazione & Insegnamento | 4 | `teorico` | orientamento-scolastico |
| 248 | Metodologie didattiche innovative nell’orientamento lifelong. L’apprendimento per problemi (PBL) come strumento di orientamento | Francesco Mansolillo | 2012 | Journal of Educational, Cultural and Psychological Studies | 5 | `teorico` | orientamento-scolastico |
| 249 | Orientamento: a ciascuno la sua strada. Evoluzione delle teorie e riflessioni educative | Mariagrazia Francesca Rosa Lucia Marcarini | 2012 | Aisberg (University of Bergamo) | 5 | `M1` | T3 |
| 250 | Il progetto “Rompiscatole”. Gli studenti drop-out come progettisti per migliorare soft skills, creatività e STEAM | Mariagrazia Francesca Rosa Lucia Marcarini | 2022 | IUL Research | 5 | `M8` | T2; T3; T4 |
| 251 | L’uso dei risultati del Questionario di Percezione delle Competenze Strategiche (QPCS) nell’ambito di un percorso di orientamento in ingresso con studenti universitari. L’esperienza del Piano Lauree Scientifiche (PLS) - Chimica dell’Università di Bologna | Massimo Marcuccio; Sergio Zappoli; Carla Boga; Dora Melucci; Elena Strocchi | 2020 | Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna) | 4 | `M6; M8` | T3 |
| 252 | Mid-Career Construction Counselling to Instill Spiritual Awareness and Allay Fear | Maree, J. G. | 2017 | South African Journal of Education | 5 | `M1; M6` | T3; T5 |
| 253 | Promoting Career Development in the Early Years of a Person&apos;s Life through Self- and Career Construction Counselling (Using an Integrated, Qualitative + Quantitative Approach): A Case Study | Maree, Jacobus G. | 2018 | Early Child Development and Care | 5 | `M1; M6` | T1; T3 |
| 254 | Self- And Career Construction Counseling for a Gifted Young Woman in Search of Meaning And Purpose | Maree, Jacobus G. | 2019 | International Journal for Educational and Vocational Guidance | 5 | `M1; M6` | T3; T1 |
| 255 | Career Construction Counselling Aimed at Enhancing the Narratability and Career Resilience of a Young Girl with a Poor Sense of Self-Worth | Maree, Jacobus G. | 2020 | Early Child Development and Care | 5 | `M6; M3` | T3; T11 |
| 256 | Counselling for Self- and Career Construction Outcomes for an Adolescent Boy with Tourette&apos;s Disorder: Single Participant Intervention Research | Maree, Jacobus G. | 2020 | Early Child Development and Care | 5 | `M1; M6` | T9; T5 |
| 257 | Connecting Conscious Knowledge with Subconscious Advice through Career Construction Counselling to Resolve Career Choice Indecision | Maree, Jacobus Gideon | 2020 | South African Journal of Education | 5 | `M1; M6` | T2; T11 |
| 258 | Innovative Career Construction Counselling for a Creative Adolescent | Maree, Jacobus Gideon | 2020 | British Journal of Guidance & Counselling | 5 | `M6; M2` | T1; T3 |
| 259 | The Influence of Group Life-Design-Based Counselling on Learners&apos; Academic Self-Construction: A Collective Case Study | Maree, J. G.; Maree, N. | 2021 | South African Journal of Education | 4 | `M1; M6` | T1; T3 |
| 260 | Using Integrative Career Construction Counselling to Promote Autobiographicity and Transform Tension into Intention and Action | Maree, Jacobus G. | 2022 | Education Sciences | 5 | `M3; M6` | T1; T3 |
| 261 | Enhancing the Sense of Self of a Mid-Career Woman through Career Construction Counselling | Maree, Jacobus G.; Nortjé, Mia | 2023 | International Journal for Educational and Vocational Guidance | 5 | `M1; M2; M6` | T3; T5 |
| 262 | In Search of Career-Life Meaning: Enhancing the Existential Experience of a Gifted Learner | Kobus Maree | 2024 | Gifted Education International | 5 | `M1; M2` | T1; T3 |
| 263 | Career Construction Counselling Intervention to Promote the Sense of Calling of a Disadvantaged Black Woman | J. G. Maree | 2025 | British Journal of Guidance & Counselling | 5 | `M6` | T3; T9 |
| 264 | Integrative Career Construction Counselling with Seriously Disadvantaged, Unemployed Black Youths: Semi-Longitudinal, Exploratory Research | J. G. Maree | 2026 | British Journal of Guidance & Counselling | 5 | `M3; M6` | T5; T12 |
| 265 | Evaluation Model of Career Counseling Program in Vocational High School | Martaningsih, Sri Tutur; Soenarto; Istiyono, Edi | 2019 | International Journal of Evaluation and Research in Education | 5 | `M6; M2` | T1; T5 |
| 266 | Alternanza scuola-lavoro e sviluppo delle soft skills: un'indagine sulle attese dei giovani | Daniela Marzana; Samuele Poy; Alessandro Rosina; Emiliano Sironi | 2018 | PubliCatt (Università Cattolica del Sacro Cuore) | 4 | `M6` | T4; T2 |
| 267 | Orientamento e formazione insegnanti. Un modello di formazione del tutor di tirocinio | Stefania Massaro | 2015 | CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro) | 4 | `M1; M3` | T3; T5 |
| 268 | Separate Counselling Services in Norwegian Upper Secondary Schools. A Possibility for a Collective Holistic Approach? | Mathiesen, Ida Holth; Gunnarsdottir, Hulda Mjöll | 2022 | International Journal for Educational and Vocational Guidance | 5 | `M1` | T1; T5 |
| 269 | Careers in Sustainability: An Application of Social Cognitive Career Theory | Medugorac, Vanja; Šverko, Iva; Babarovic, Toni | 2020 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T1; T7 |
| 270 | Soft skills e occupabilità giovanile | Claudio Melacarne; Carlo Orefice | 2018 | Use Siena air (University of Siena) | 3 | `M1` | T2; T3 |
| 271 | Career Adaptability and Career Construction as Mediating Variables between Hardiness and Vocational Identity | Enrique Merino-Tejedor; María-José Serrano-Fernández; Maria Boada-Cuerva; Beatriz Sora | 2025 | International Journal for Research in Vocational Education and Training | 5 | `M2` | T2; T11 |
| 272 | Employability prediction: a survey of current approaches, research challenges and applications | Nesrine Mezhoudi; Rawan Alghamdi; Rim Aljunaid; Gomathi Krichna; Dilek Düştegör | 2021 | Journal of Ambient Intelligence and Humanized Computing | 3 | `M1` | T3; T7 |
| 273 | PhD program between vocational and lifelong guidance. Thoughts, paths and proposals for training/Dottorato tra orientamento e accompagnamento. Riflessioni, percorsi e proposte per la formazione | Lorena Milani; Cristina Onesta Mosso | 2015 | Institutional Research Information System University of Turin (University of Turin) | 5 | `M1` | T3; T7 |
| 274 | Effect of Individual Career Counseling on Psychological Distress: Impact of Career Intervention Components, Working Alliance, and Career Indecision | Milot-Lapointe, Francis; Savard, Réginald; Le Corff, Yann | 2020 | International Journal for Educational and Vocational Guidance | 5 | `M7` | T2; T11 |
| 275 | Significance of Educational and Vocational Counselling in Low-Skilled People's Narratives | Minta, Joanna; Kargul, Józef | 2016 | British Journal of Guidance & Counselling | 5 | `M1` | T3; T7 |
| 276 | Life Orientation Teacher Training Needs in Career Guidance at Rural High Schools | Modiba, Matabe Rosa; Sefotho, Maximus Monaheng | 2019 | South African Journal of Education | 5 | `M1` | T3; T4 |
| 277 | Career Adaptability and University-to-Work Transition: Effects on Graduates&apos; Employment Status | Monteiro, Sílvia; Taveira, Maria do Céu; Almeida, Leandro | 2019 | Education & Training | 5 | `M2` | T5; T11 |
| 278 | The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskilling in Organisations | Sofia Morandini; Federico Fraboni; Marco De Angelis; Gabriele Puzzo; Davide Giusino; Luca Pietrantoni | 2023 | Informing Science The International Journal of an Emerging Transdiscipline | 3 | `M1` | T1 |
| 279 | The Effects of a 13-Week Career Development Programme on Career-Adapting Thoughts and Behaviours | Motlova, Veronika; Honsova, Pavlina | 2021 | International Journal for Educational and Vocational Guidance | 5 | `M7` | T2; T5 |
| 280 | Relationship between Forms of Career Guidance, Academic Performance and Subsequent Career Choice of High School Girls: A Case of Vihiga County, Kenya | Mudulia, Mabel Ambogo; Ayiro, Laban Peter; Kipsoi, Emmy | 2017 | Journal of Education and Practice | 5 | `M3` | T1; T5 |
| 281 | Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione | Antonello Mura; Ilaria Tatulli; Filomena Agrillo | 2021 | UNICA IRIS Institutional Research Information System (University of Cagliari) | 5 | `M5` | T6; T3 |
| 282 | Career Adaptabilities of Rural Gifted Adolescents in Turkey | Murat, M. Harun; Ozdemir, Nurten Karacan | 2020 | Gifted Education International | 5 | `M1` | T3; T7 |
| 283 | Recensione. Zecchi-Orlandini Sandra, Zappaterra Tamara, Campatelli Gianni (a cura di), Disturbi Specifici di Apprendimento all’Università. Accoglienza, orientamento e supporto alle prassi didattiche nell’Ateneo di Firenze. Pisa: Edizioni ETS (2016) | Anna Nacci | 2017 | Formare | 3 | `review` | orientamento-universitario |
| 284 | Efficacy of Online Group Counseling Based on My Career Story (MCS) Approach on Career Adaptability | Moein Naderi; Abdolrahim Kasaei Esfahani; Kianosh Zahrakar | 2025 | International Journal for Educational and Vocational Guidance | 5 | `M7` | T2; T3 |
| 285 | Becoming a Guidance Counsellor in Ontario: Formative Influences from Counsellors' Perspective | Nadon, Daniel; Samson, André; Gazzola, Nicola; Thériault, Anne | 2016 | International Journal for Educational and Vocational Guidance | 5 | `M1` | T4; T12 |
| 286 | Perception of Secondary School Students Regarding Guidance and Counseling in Quetta | Nasir, Abdul; Hashmi, Muhammad Aamir; Siddique, Jawaid Ahmad; Adnan, Musarrat; Kanwal, Zobia | 2017 | Bulletin of Education and Research | 4 | `M2` | T1; T11 |
| 287 | Collaboration for transition between TVET and university: a proposal | Arjuman Naziz | 2019 | International Journal of Sustainability in Higher Education | 4 | `M3` | T3; T4 |
| 288 | Career Guidance in Schools: Research with Schools and Providers of Career Guidance Services in Cambridgeshire and Peterborough. Research Report. RR-4491-CA | Nightingale, Madeline; Iakovidou, Eleftheria; Janta, Barbara | 2020 | RAND Europe | 5 | `M2; M1` | T1; T5 |
| 289 | Assessment and guidance: the central role of students | S Nirchi | 2025 | Iris (Roma Tre University) | 3 | `M1` | T1; T3 |
| 290 | Counselling for Occupational Development | Nwamuo, P. A.; Ugonna, C. E. | 2015 | Journal of Education and Practice | 5 | `M2` | T1; T11 |
| 291 | Effective Vocational Guidance and Counselling Programmes: Creating Opportunities for Harnessing Potentials of Street Beggars | Nweze, Tina; Okolie, Ugochukwu Chnonso | 2015 | Journal of Education and Practice | 5 | `M5` | T5; T12 |
| 292 | Orientamento universitario in entrata: misurare l’efficacia | Laura Occhini | 2018 | Journal of Educational, Cultural and Psychological Studies | 5 | `quantitativo` | orientamento-universitario |
| 293 | Examining the Career Construction Model of Adaptation among Filipino Senior High School Students | Ochoco, Marc Sherwin A.; Ty, Welison Evenston G. | 2022 | Journal of Career Development | 5 | `M2` | T1; T3 |
| 294 | The Role of Problem-Solving Skills in Career Decision-Making Self-Efficacy and Vocational Outcome Expectations | Odaci, Hatice; Çikrikçi, Neslihan; Irem Degerli, Fatma | 2023 | International Journal of Educational Reform | 5 | `M2` | T2; T3 |
| 295 | Self-Efficacy as a Predictor of Career Decision Making among Secondary School Students in Busia County, Kenya | Ogutu, Joel Peter; Odera, Peter; Maragia, Samuel N. | 2017 | Journal of Education and Practice | 5 | `M2` | T1; T3 |
| 296 | Career Counsellors' Perspectives on Educational Mobility in Denmark | Astrid Olsen; Rie Thomsen | 2026 | International Journal for Educational and Vocational Guidance | 5 | `M1` | T1; T9 |
| 297 | Is There a Relationship between the Time Management Skills of Sports Manager Candidates and Career Decision Self-Efficacy? | Onag, Zeynep; Çevik, Sefa; Erdem, Yesim | 2021 | African Educational Research Journal | 5 | `M2` | T2; T11 |
| 298 | Involving Students, Parents and Community in Career Development Services in Secondary Schools | Oomen, Annemarie | 2021 | Journal for Specialists in Group Work | 5 | `M1` | T1; T3 |
| 299 | Career Self-Concept of Students and School-Based Career Guidance and Counseling. A Case Study of Secondary Schools in Ankole Sub-Region Southwestern Uganda | Anne Otwine; Leonsio Matagi; Peter Baguma | 2025 | British Journal of Guidance & Counselling | 5 | `M2; M6` | T1; T5 |
| 300 | Qualitative Exploration of Career Adaptability of Turkish Adolescents | Ozdemir, Nurten Karacan | 2019 | Australian Journal of Career Development | 5 | `M1` | T1; T3 |
| 301 | The Effects of Career Interventions on University Students&apos; Levels of Career Decision-Making Self-Efficacy: A Meta-Analytic Review | Ozlem, Ulas-Kilic | 2019 | Australian Journal of Career Development | 5 | `M4; M7` | T2; T11 |
| 302 | Adattabilità, benessere e ricerca attiva del lavoro nei giovani disoccupati | Francesco Pace; Cortesía Unam Mobile; Galuh Second Tata; F Bellantoni | 2015 | Nova Science Publishers (Nova Science Publishers, Inc.) | 5 | `M1` | T3 |
| 303 | The Complex Role Played by Creativity and Competitive Attitude on Career Self-Efficacy among Adolescents | Ugo Pace; Elisa Viscuso; Caterina Buzzai; Ornella Bellomia; Azzura Al&#x00F9;; Siria Cibella; Alessia Passanisi | 2026 | British Journal of Guidance & Counselling | 5 | `M2` | T3; T1 |
| 304 | Rethinking PCTO with Student Voice: opportunities, challenges, and perspectives for combating school dropout | Valentina Pagani; Martina Rossi; Giuliana Viscuso; Guido Benvenuto; G Pastori | 2025 | Form re - Open Journal per la formazione in rete | 4 | `M3; M8` | T2; T3 |
| 305 | Antecedents of job search self-efficacy of Syrian refugees in Greece and the Netherlands | Sofija Pajic; Magdalena Ulceluşe; Gábor Kismihók; Stefan T. Mol; Deanne N. Den Hartog | 2017 | Journal of Vocational Behavior | 4 | `M6` | T3 |
| 306 | Structural Relationships among Variables Affecting Elementary School Students&apos; Career Preparation Behavior: Using a Multi-Group Structural Equation Approach | Park, Sun Hee; Jun, JuSung | 2017 | International Electronic Journal of Elementary Education | 5 | `M2` | T1; T11 |
| 307 | The Relationships of Self-Esteem, Future Time Perspective, Positive Affect, Social Support, and Career Decision: A Longitudinal Multilevel Study | In‐Jo Park; Minhee Kim; Seungwoo Kwon; Hae-Gyoung Lee | 2018 | Frontiers in Psychology | 5 | `M3; M6` | T3 |
| 308 | Examining the impact of emotional intelligence on career adaptability: A two-wave cross-lagged study | Michaël Parmentier; Thomas Pirsoul; Frédéric Nils | 2019 | Personality and Individual Differences | 5 | `M3` | T2; T3 |
| 309 | Career Adaptability Profiles and Their Relations with Emotional and Decision-Making Correlates among Belgian Undergraduate Students | Parmentier, Michaël; Pirsoul, Thomas; Nils, Frédéric | 2022 | Journal of Career Development | 5 | `M2` | T2; T3; T5 |
| 310 | Le attività di orientamento nelle scuole secondarie di secondo grado liguri: La voce di insegnanti orientatori, tutor dell’orientamento e studenti | Davide Parmigiani; Elisabetta Nicchia; Emiliana Murgia; Myrna Pario | 2025 | Formazione & Insegnamento | 5 | `qualitativo` | orientamento-scolastico |
| 311 | Career Decision-Making Difficulties and Life Satisfaction: The Role of Career-Related Parental Behaviors and Career Adaptability | Parola, Anna; Marcionetti, Jenny | 2022 | Journal of Career Development | 5 | `M2` | T1; T2; T11 |
| 312 | Complexities of school to work transitions | Margarita Pavlova; John Chi‐Kin Lee; Rupert Maclean | 2017 | Educational Research for Policy and Practice | 5 | `M1` | T3; T7 |
| 313 | Fostering Hope and Career Adaptability in Children&apos;s Career Development | Peila-Shuster, Jacqueline J. | 2018 | Early Child Development and Care | 5 | `M5` | T3; T1 |
| 314 | Turning the Page: A Career Construction Counseling Group Design for Mid-to-Late Career Unemployed Adults | Peila-Shuster, Jacqueline J.; Tandy, Kristen N.; Gonzalez-Voller, Jessica | 2021 | Journal for Specialists in Group Work | 5 | `M5; M6` | T5; T3 |
| 315 | On competences, and in particular on personal competences often called soft skills: their role in the world of work | Michele Pellerey | 2023 | Formare | 4 | `teorico` | competenze-trasversali |
| 316 | A Study on the Influence of Multi-Teaching Strategy Intervention Program on College Students’ Absorptive Capacity and Employability | Michael Yao‐Ping Peng; Lin Wang; Xiaoyao Yue; Xu Yan; Yongjun Feng | 2021 | Frontiers in Psychology | 3 | `M6; M8` | T1; T2 |
| 317 | Innovative teaching and role-play for the job placement of new doctors in specialist training | Claudio Pensieri; Cristiana Cardinali; Rossana Alloni; Maria Cinque | 2025 | Formare | 3 | `sperimentale` | transizione-lavoro |
| 318 | Careers Hubs: Pilot of a Place-Based School Improvement Network in England | Percy, Christian; Tanner, Emily | 2023 | British Journal of Guidance & Counselling | 5 | `M2; M1` | T1; T5 |
| 319 | How Vocational Psychologists Can Make a Difference in K-12 Education | Perry, Justin C.; Shannon, Lisa | 2017 | International Journal for Educational and Vocational Guidance | 5 | `M7; M6` | T1; T5; T9 |
| 320 | L’apprendimento come esperienza. Un metodo di orientamento fenomenologico per comprendere l’apprendimento: la ricerca sulle “scene di senso” | Karl Hans Peterlini | 2018 | Formazione & Insegnamento | 4 | `qualitativo` | orientamento-scolastico |
| 321 | I corsi in Dams per le competenze trasversali:empowerment, professioni, formazione del pubblico musicale | Francesca Piccone | 2024 | Iris (Roma Tre University) | 4 | `M5; M8` | T3; T2 |
| 322 | Il contributo dei PCTO alla formazione del pubblico musicale: ricerca musicologica, strategie didattiche | Francesca Piccone | 2025 | Musica docta | 4 | `M1; M5` | T3; T4 |
| 323 | Reaching a Decision to Change Vocation: A Qualitative Study of Former Priests' Experiences | Pietkiewicz, Igor J. | 2016 | International Journal for Educational and Vocational Guidance | 3 | `M1` | T3; T12 |
| 324 | Guidance Counseling Can Reduce Inequality in University Enrollment in Germany: Results from a Randomized Controlled Trial | Irena Pietrzyk; Melinda Erdmann; Juliana Schneider; Marita Jacob; Marcel Helbig | 2025 | Sociology of Education | 5 | `M7` | T2; T9 |
| 325 | The Relationship between Self-Esteem, Self-Efficacy, and Career Decision-Making Difficulties: Psychological Flourishing as a Mediator | Anne Pignault; Merlin Rastoder; Claude Houssemand | 2023 | European Journal of Investigation in Health Psychology and Education | 4 | `M6` | T3 |
| 326 | Promoting Student Career Decision-Making Self-Efficacy: An Online Intervention | Pordelan, Nooshin; Sadeghi, Ahmad; Abedi, Mohammad Reza; Kaedi, Marjan | 2020 | Education and Information Technologies | 5 | `M7` | T2; T6 |
| 327 | Online Career Counseling Success: The Role of Hardiness and Psychological Capital | Pordelan, Nooshin; Hosseinian, Simin | 2021 | International Journal for Educational and Vocational Guidance | 5 | `M7` | T2; T6 |
| 328 | Digital Storytelling: A Tool for Life Design Career Intervention | Pordelan, Nooshin; Hosseinian, Simin; Baei Lashaki, Abdollah | 2021 | Education and Information Technologies | 5 | `M7` | T1; T3 |
| 329 | Insights and Outlooks: Career Learning in the Final Years of Compulsory School | Poulsen, Bo Klindt | 2020 | Education Inquiry | 5 | `M1; M6` | T1; T3 |
| 330 | Getting Your Counselor to Support Technology Education | Preble, Brian C. | 2016 | Technology and Engineering Teacher | 4 | `M1` | T3; T7 |
| 331 | From Higher Education to work transition. The use of narrative in guidance paths | Alessandra Priore; Francesco Lo Presti | 2019 | Formare | 5 | `qualitativo` | orientamento-universitario |
| 332 | The Relationship between Perceived Career Barriers and Career Decision Self-Efficacy on Initial Career Choice among Low-Income, First Generation, Pre-Freshman, College-Bound Students | Pulliam, Nicole; Ieva, Kara P.; Burlew, Larry | 2017 | Journal of College Access | 5 | `M2` | T2; T11 |
| 333 | Effect of College Students&apos; Entrepreneurial Self-Efficacy on Entrepreneurial Intention: Career Adaptability as a Mediating Variable | Qiao, Xiaoping; Huang, Jian-Hao | 2019 | International Journal of Educational Methodology | 4 | `M2` | T2; T5 |
| 334 | Il Progetto di Vita. Verso un paradigma integrato tra Universal Design for Transition e Life Designing | Sgambelluri R.; Placanica F. | 2025 | U-PAD Unimc - Open Digital Publications (University of Macerata) | 5 | `M1` | T3; T6 |
| 335 | Technopreneurship Strategy to Grow Entrepreneurship Career Options for Students in Higher Education | Nanda Nur Rafiana | 2023 | ADI Journal on Recent Innovation (AJRI) | 4 | `M1` | T3; T10 |
| 336 | Educational, Vocational and Career Orientation Pathways for High School Students | Paola Ricchiardi; Teodora Lattanzi | 2023 | Formare | 5 | `teorico` | policy |
| 337 | Per costruire competenze orientative: ambienti di apprendimento e professionalità docente | Maria Ricciardi | 2021 | DOAJ (DOAJ: Directory of Open Access Journals) | 5 | `M1` | T3; T5 |
| 338 | Approaches to Quality Assurance in School-Based Career Development: Policymaker Perspectives from Australia | Rice, Suzanne; Hooley, Tristram; Crebbin, Sue | 2022 | British Journal of Guidance & Counselling | 5 | `M4` | T1; T10 |
| 339 | How Can and Should Secondary School Teachers Be Involved in Building Students&apos; Career Knowledge and Skills? A Delphi Study of the Expert Community | Suzanne Rice; Tristram Hooley | 2024 | Journal of Education and Work | 5 | `M1` | T3; T4 |
| 340 | L’esperienza istituzionale del Gruppo Orientamento in ingresso – Commissione CRUI 2022-2025 | MG Riva; M Badino | 2026 | BOA (University of Milano-Bicocca) | 5 | `M5` | T3 |
| 341 | Sinergie istituzionali per l’orientamento: il laboratorio di co-progettazione CRUI-INDIRE | MG Riva; MC Pettenati; S Martinelli; A Tancredi | 2026 | BOA (University of Milano-Bicocca) | 5 | `M1` | T3; T7 |
| 342 | Careers Work in Scottish State Secondary Schools: The Guidance Teacher as Pastoral Firefighter | Peter J. Robertson; Susan Meldrum; Heather Earnshaw | 2025 | British Journal of Guidance & Counselling | 5 | `M1` | T1; T4; T10 |
| 343 | Family Therapy Perspectives on Anxiety Manifestation in Career Counseling: A Case Illustration with an Adolescent | Rochat, Shékina | 2018 | International Journal for Educational and Vocational Guidance | 4 | `M6` | T3; T12 |
| 344 | Career Development Learning in Childhood: A Collaborative Guidance Approach in Spanish Low-Income Contexts | Romero-Rodríguez, Soledad; Moreno-Morilla, Celia; García-Jiménez, Eduardo | 2022 | British Journal of Guidance & Counselling | 5 | `M1; M6` | T3; T12 |
| 345 | Data from a three-wave complete longitudinal design survey on career calling and related constructs (N = 6368) | Anna Dalla Rosa; Michelangelo Vianello; Elisa Maria Galliani; Vanna Boffo; Monica Fedeli; Francesco Lo Presti; Claudio Melacarne | 2019 | Data in Brief | 4 | `quantitativo` | orientamento-universitario |
| 346 | Validation of a French Version of the Career Decision-Making Difficulties Questionnaire: Relationships with Self-Esteem and Self-Efficacy | Rossier, Jérôme; Rochat, Shékina; Sovet, Laurent; Bernaud, Jean-Luc | 2022 | Journal of Career Development | 5 | `M2` | T11 |
| 347 | Cosa mi aspetto dall’Università? Un’esperienza di orientamento e … gli studenti rispondono | Valéria Rossini; Chiara Maria Gemma; Amelia Manuti; Serafina Pastore | 2014 | CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro) | 5 | `M4` | T3 |
| 348 | Career Guidance: A Way of Life | Roy, Partha | 2020 | Online Submission | 5 | `M5` | T1; T5 |
| 349 | Career Guidance and Counseling Strategy Based on Nusantara Culture for the Implementation of the Independent Curriculum in High School: A Narrative Review | Masbahur Roziqi | 2025 | Psychology in the Schools | 5 | `M4` | T1; T9 |
| 350 | Sustainable career and decent work as mediators between the sense of community responsibility and well-being | Angela Russo; Andrea Zammitti; Maria Cristina Ginevra; Giuseppe Santisi | 2025 | BMC Psychology | 5 | `quantitativo` | transizione-lavoro |
| 351 | Investigation of Relationship between High School Students&apos; Career Adaptability, Subjective Well-Being and Perceived Social Support | Sahin, Irem; Kirdök, Oguzhan | 2018 | International Education Studies | 5 | `M2` | T1; T3 |
| 352 | Il tirocinio universitario come strumento orientativo/formativo. Il modello dei Corsi di laurea pedagogici della Sapienza (Università di Roma) | Anna Salerni | 2016 | Revista Practicum | 4 | `M8` | T3 |
| 353 | L’orientamento attraverso i Social Network: il progetto “AAA Futuro Cercasi” | Nadia Sansone; Stefania Cucchiara; Maria Beatrice Ligorio | 2013 | Formare | 5 | `sperimentale` | orientamento-universitario |
| 354 | In the Same Boat? An Online Group Career Counseling with a Group of Young Adults in the Time of COVID-19 | Santilli, S.; Ginevra, M. C.; Di Maggio, I.; Soresi, S.; Nota, L. | 2022 | International Journal for Educational and Vocational Guidance | 5 | `M7` | T5; T7 |
| 355 | Stories of Courage in a Group of Asylum Seekers for an Inclusive and Sustainable Future | Santilli, Sara; Di Maggio, Ilaria; Ginevra, Maria Cristina; Nota, Laura; Soresi, Salvatore | 2023 | International Journal for Educational and Vocational Guidance | 5 | `M1` | T3; T7 |
| 356 | Life Satisfaction, Courage, and Career Adaptability in a Group of Italian Workers | Sara Santilli; Isabella Valbusa; Barbara Rinaldi; Maria Cristina Ginevra | 2024 | Social Sciences | 5 | `quantitativo` | transizione-lavoro |
| 357 | Construction and Initial Validation of the Scale &quot;Goals for Future Design of the 2030 Agenda&quot; | Sara Santilli; Maria Cristina Ginevra; Ilaria Di Maggio; Salvatore Soresi; Laura Nota | 2025 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T1; T3; T7 |
| 358 | Psychological resources, satisfaction, and career identity in the work transition: an outlook on Sicilian college students | Giuseppe Santisi; Paola Magnano; Silvia Platania; Tiziana Ramaci | 2018 | Psychology Research and Behavior Management | 4 | `M1; M6` | T3; T7 |
| 359 | Orientamento e crisi economica: la ricerca-intervento con le classi terze di un Istituto Tecnico per Geometri del Nord Italia | Riccardo Sartori; Andrea Ceschi | 2013 | Journal of Educational, Cultural and Psychological Studies | 5 | `sperimentale` | orientamento-scolastico |
| 360 | Ripensare all’alternanza: le valutazioni critiche dei neo-diplomati trentini nei confronti delle azioni proposte dalle scuole | Francesca Sartori; Anna Ress; Carlo Buzzi | 2016 | Institutional Research Information System (Università degli Studi di Trento) | 5 | `M8` | T3; T4 |
| 361 | Unrevealing the Interplay between Internal and External Factors Leading to Career Decidedness: A Three-Wave Study | Riccardo Sartori; Francesco Tommasi; Fatima Abu Hamam; Andrea Ceschi | 2024 | Australian Journal of Career Development | 5 | `M2` | T1; T3 |
| 362 | Counseling US Women for Economic Citizenship: Deans of Women and the Beginnings of Vocational Guidance | Sartorius, Kelly C. | 2020 | Paedagogica Historica: International Journal of the History of Education | 5 | `M8` | T1; T2 |
| 363 | Life design: Un paradigma per la costruzione della vita professionale nel XXI secolo | Mark L. Savickas; Laura Nota; Jérôme Rossier; Jean-Pierre Dauwalder; Esther Duarte; Jean Guichard; Simona Soresi; Raoul Van Esbroeck; A.R. van Vianen | 2010 | IRIS | 5 | `M1` | T3; T7 |
| 364 | La transizione alla scuola superiore: modello teorico, costruzione e validazione della Scala di Difficoltà di Transizione (SDIT) | V Scalera; Fabio Alivernini | 2010 | Cineca Institutional Research Information System (Tor Vergata University) | 4 | `M8` | T3 |
| 365 | Chapter Intelligenza Artificiale in Higher Education: applicazioni, sfide e rischi | Christel Schachter | 2024 | Directory of Open access Books (OAPEN Foundation) | 4 | `M1` | T1; T3 |
| 366 | Life Crafting as a Way to Find Purpose and Meaning in Life | Michaéla C. Schippers; Niklas Ziegler | 2019 | Frontiers in Psychology | 3 | `M1` | T3 |
| 367 | The Vocational ID -- Connecting Life Design Counselling and Personality Systems Interaction Theory | Schreiber, Marc; Gschwend, Adrian; Iller, Marie-Louise Susanne | 2020 | British Journal of Guidance & Counselling | 5 | `M5; M1` | T1; T3 |
| 368 | Il successo formativo per prevenire la dispersione: gli effetti di una didattica attiva sul potenziamento delle strategie di studio nella scuola secondaria di primo grado | Irene Dora María Scierri; Marco Bartolucci; Federico Batini | 2018 | Florence Research (University of Florence) | 4 | `M4; M3` | T3; T1 |
| 369 | Didattica attiva e orientamento narrativo: un approccio integrato per favorire autostima, autoefficacia e resilienza | Irene Dora María Scierri; Giulia Toti; Gabriella Trapani | 2019 | Florence Research (University of Florence) | 4 | `M4; M8` | T3 |
| 370 | Sixty-Six Years of a Guidance Service Delivery in Ghana: Analysis of Stakeholders&apos; Attitudes and Perceived Relevance on Career Success | Segbenya, Moses; Dankyi, Lydia Aframea; Dankyi, Joyce Kwakyewaa; Agyei, Paul Mensah; Minadzi, Vincent Mensah | 2023 | Cogent Education | 5 | `M2` | T1; T5 |
| 371 | The Effect of the Career Psychoeducation Program on the Career Decision Self-Efficacy and Educational Outcome Expectations of Eleventh-Grade Students | Seker, Gürcan; Çapri, Burhan | 2022 | International Journal of Progressive Education | 5 | `M7` | T1; T3 |
| 372 | "Green Guidance": Which Interventions for Which Problems? | Sh&#x00E9;kina Rochat | 2026 | International Journal for Educational and Vocational Guidance | 5 | `M5` | T7; T1 |
| 373 | Building Career Resilience: The Interplay between University Life Satisfaction, Career Decision, and Career Adaptability | Yogesh Sharma; Aarti Madan; Ankit Suri; Rajeev Sijariya; Vaniki Joshi Lohani; Lokesh Jindal | 2024 | International Journal of Learning and Change | 5 | `M2` | T3; T5 |
| 374 | Career Guidance Application: A Digital Approach to Career Planning for Secondary Level Students | Shiba, S. Dini; Xavier, R. Sharwin; Sneha, J. Sherin; Shobana, G. | 2022 | Journal on School Educational Technology | 5 | `M6` | T1; T8 |
| 375 | Secondary Students&apos; Academic Engagement through Career Construction: The Role of Parental Support and Career Hope | Xiaoli Shu; Xiaobing Shu; Weihua Ouyang | 2024 | Journal of Career Development | 5 | `M2` | T1; T3 |
| 376 | Orientamento attivo nella transizione scuola-università-lavoro | Rossana Sicurello | 2025 | EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING | 5 | `M1` | T3 |
| 377 | How to increase rural NEETs professional involvement in agriculture? The roles of youth representations and vocational training packages improvement | Francisco Simões; Nazaré Brito do Rio | 2020 | Journal of Rural Studies | 4 | `M4; M3` | T3; T7 |
| 378 | Student Attraction, Persistence and Retention in STEM Programs: Successes and Continuing Challenges | Alec Sithole; Edward T. Chiyaka; Peter McCarthy; Davison M. Mupinga; Brian K. Bucklein; Joachim Kibirige | 2017 | Higher Education Studies | 3 | `M1` | T3; T7 |
| 379 | Using Critical Psychology in Analysis of Career Guidance and Counselling | Skovhus, Randi Boelskifte; Thomsen, Rie | 2022 | British Journal of Guidance & Counselling | 5 | `M1` | T3; T7 |
| 380 | How Does Perceived Social Support Affect the Career Satisfaction of Chinese College Graduates in Their Early Careers? A Chain Mediation Model | Chunze Song; Xinpeng Xu; Shahabuddin Bin Hashim | 2025 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T5; T11 |
| 381 | Gender Perception, Career Optimism and Career Adaptability among University Students: The Mediating Role of Personal Growth Initiative | Soylu, Yagmur; Siyez, Digdem Müge; Ozeren, Emir | 2021 | International Journal of Progressive Education | 4 | `M2` | T2; T3 |
| 382 | Latent profile analysis: A review and “how to” guide of its application within vocational behavior research | Daniel Spurk; Andreas Hirschi; Mo Wang; Domingo Campillo Valero; Simone Kauffeld | 2020 | Journal of Vocational Behavior | 4 | `M2` | T1 |
| 383 | Career development and transitions of athletes: the International Society of Sport Psychology Position Stand Revisited | Natalia Stambulova; Tatiana V. Ryba; Kristoffer Henriksen | 2020 | International Journal of Sport and Exercise Psychology | 3 | `M1` | T3; T7 |
| 384 | PCTO quality indicators, student satisfaction, and school dropout: a study in three Italian regions | Irene Stanzione; Mara Marini; Elisa Truffelli; E Nigris | 2025 | Form re - Open Journal per la formazione in rete | 4 | `M8; M6` | T3; T4 |
| 385 | Dentro e fuori dalla scuola | Stanzione, I; Truffelli, E; Pagani, V | 2026 | Fondazione Bologna University Press eBooks | 5 | `M1` | T3 |
| 386 | Exacerbated Vulnerability in Existential Changes: The Essence of Dealing with Reduced Working Capacity | Steingrímsdóttir, Sigrún Hulda; Halldórsdóttir, Sigríður | 2016 | International Journal for Educational and Vocational Guidance | 3 | `M1` | T3; T7 |
| 387 | Career Decision Ambiguity Tolerance and Career Decision-Making Difficulties in a French Sample: The Mediating Role of Career Decision Self-Efficacy | Martin Storme; Pınar Çelik; Nils Myszkowski | 2017 | Journal of Career Assessment | 5 | `M3` | T3 |
| 388 | The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students | Bambang Suryadi; Dian Ratna Sawitri; Bahrul Hayat; Muhammad Dwirifqi Kharisma Putra | 2020 | International Journal of Instruction | 5 | `M6; M8` | T3 |
| 389 | Students&apos; Career Decision-Making during Online Learning: The Mediating Roles of Self-Efficacy in Vocational Education | Sutiman; Sofyan, Herminarto; Soenarto; Mutohhari, Farid; Nurtanto, Muhammad | 2022 | European Journal of Educational Research | 5 | `M2` | T1; T2 |
| 390 | Job Crafting: A Challenge to Promote Decent Work for Vulnerable Workers | Andrea Svicher; Annamaria Di Fabio | 2021 | Frontiers in Psychology | 3 | `teorico` | inclusione |
| 391 | Mediating Career Transition between Career Decision Competence Expectancy and Career Adaptability and Optimism | Osman Söner | 2025 | AERA Online Paper Repository | 5 | `M2` | T2; T5 |
| 392 | An AI-based open recommender system for personalized labor market driven education | Mohammadreza Tavakoli; Abdolali Faraji; Jarno Vrolijk; Mohammadreza Molavi; Stefan T. Mol; Gábor Kismihók | 2022 | Advanced Engineering Informatics | 4 | `M1` | T1; T3 |
| 393 | Career Services as an institutional approach to employability | Carlo Terzaroli | 2019 | Formare | 5 | `teorico` | orientamento-universitario |
| 394 | Vocational Guidance and Its Strategies | Thenmozhi, C. | 2018 | Shanlax International Journal of Education | 5 | `M5` | T1; T3 |
| 395 | L’Alternanza Scuola-Lavoro: uno studio qualitativo | Concetta Tino; Monica Fedeli | 2019 | Research Padua  Archive (University of Padua) | 4 | `M3` | T4 |
| 396 | Career planning, proactivity, self-employability, and labour market:  undergraduates’ perceptions | Concetta Tino; Monica Fedeli | 2022 | Formare | 4 | `quantitativo` | transizione-lavoro |
| 397 | PCTO: Caso-studio sull'efficacia dell’esperienza per lo sviluppo delle competenze e l'orientamento di studenti/esse | Concetta Tino | 2025 | Formazione & Insegnamento | 5 | `case-study` | orientamento-scolastico |
| 398 | Forms of graduate capital and their relationship to graduate employability | Michael Tomlinson | 2017 | Education + Training | 3 | `M1` | T3; T7 |
| 399 | Satisfaction with life in workers: A chained mediation model investigating the roles of resilience, career adaptability, self-efficacy, and years of education | Eleonora Topino; Andrea Svicher; Annamaria Di Fabio; Alessio Gori | 2022 | Frontiers in Psychology | 4 | `quantitativo` | transizione-lavoro |
| 400 | Resilienza e bilancio di competenze per gli studenti universitari: sperimentazione nel corso di laurea in Scienze della formazione primaria e nel Master Esperto nei processi educativi in adolescenza | Emanuela Maria Teresa Torre | 2013 | Institutional Research Information System University of Turin (University of Turin) | 3 | `M3` | T3; T2 |
| 401 | Mappe concettuali, flussi di conoscenza e sviluppo professionale continuo | Guglielmo Trentin | 2019 | DOAJ (DOAJ: Directory of Open Access Journals) | 4 | `M4` | T5 |
| 402 | The Relationship between Personality Factors, Vocational Identity and Career Decision-Making Self-Efficacy | Emanuel Sebastian Turda | 2024 | International Journal for Research in Vocational Education and Training | 5 | `M2` | T1; T11 |
| 403 | Investigating the link between trait emotional intelligence, career indecision, and self-perceived employability: The role of career adaptability | Shagini Udayar; Marina Fiori; Amber Gayle Thalmayer; Jérôme Rossier | 2018 | Personality and Individual Differences | 5 | `M3` | T3 |
| 404 | Influence of Locus of Control, Perceived Career Barriers, Negative Affect, and Hopelessness on Career Decision-Making Self-Efficacy among Turkish University Students | Ulas, Ozlem; Yildirim, Ibrahim | 2019 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T2; T11 |
| 405 | Career Decision-Making Self-Efficacy of Young Adolescent Students in Turkey | Ulas-Kilic, Ozlem; Peila-Shuster, Jacqueline J.; Demirtas-Zorbaz, Selen; Kizildag, Seval | 2020 | International Journal of School & Educational Psychology | 5 | `M2` | T1; T3 |
| 406 | A Test of the Career Construction Theory Model of Adaptation with Turkish Final Year Undergraduate Students | Ulas-Kiliç, Özlem; Peila-Shuster, Jacqueline J. | 2023 | Journal of Career Development | 5 | `M2` | T2; T11 |
| 407 | Educazione, Formazione, Orientamento alla carriera o Consulenza Education, Training and Career Guidance or Counselling | Simonetta Ulivieri | 2015 | Florence Research (University of Florence) | 4 | `M1` | T3; T7 |
| 408 | Action: A Bridge between Vocational and Mental Health Counselling | Valach, Ladislav; Young, Richard A. | 2017 | British Journal of Guidance & Counselling | 5 | `M5` | T1; T2 |
| 409 | Intersubjetividad orientativa nueva ética en que la acción individual y el compromiso personal no estén desvinculados de los intereses colectivos | Valencia Bolaños, Mónica | 2016 | revistapuce | 5 | `M1; M3` | T3; T7 |
| 410 | Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout | Giuseppe Valentino | 2025 | Form re - Open Journal per la formazione in rete | 4 | `M1` | T3 |
| 411 | Adapting to a looming career transition: How age and core individual differences interact | Anna C. van der Horst; Ute‐Christine Klehe; B.I.J.M. van der Heijden | 2016 | Journal of Vocational Behavior | 4 | `M1` | T3; T7 |
| 412 | Educating Counseling and Guidance Professionals from a Pedagogy Perspective: Experiences from a Latin American Undergraduate Academic Program | Vera, George Davy; Jiménez, Dorelys | 2015 | International Journal for Educational and Vocational Guidance | 5 | `M5; M6` | T4; T12 |
| 413 | Le attitudini dei giovani ad intraprendere il Corso di Laurea in Infermieristica: un’indagine qualitativa. | Claudia Verduci; Riccardo Balconi; Cristina Angelini; Giuseppina Ledonne | 2026 | Dissertation Nursing | 3 | `M1` | T1 |
| 414 | Nell’Universita un’esperienza di orientamento per pensare futuri possibili con studenti delle scuole superiori | S. Colli Vignarelli | 2026 | Archivio Istituzionale della Ricerca (Universita Degli Studi Di Milano) | 4 | `M1; M4` | T3; T7 |
| 415 | An Exploration of Students&apos; Attitudes toward Employment Services in Private Schools: The Case of the Sanya Institute of Technology | Wang, Kunqiang; Li, Li; Li, Jun; Chen, Huazheng; He, Biao; Li, Long | 2022 | SAGE Open | 4 | `M3` | T5; T2 |
| 416 | Improving the Quality of Career Decision-Making of Students in Chinese Higher Vocational Colleges | Xin-Hai Wang; Hsuan-Po Wang; Laiv WenYa | 2023 | SAGE Open | 5 | `M2` | T2; T5 |
| 417 | Enhancing Career Adaptability among High School Students: A Systematic Program Approach | Danqi Wang; Xiping Liu | 2025 | British Journal of Guidance & Counselling | 5 | `M7; M6` | T1; T3 |
| 418 | Family Capital, Career-Related Parental Behaviors, and Career Adaptability among Chinese Adolescents: A Three-Wave Longitudinal Study | Fan Wang; Jichao Jia; Xiaoyi Fang | 2026 | Journal of Career Development | 5 | `M2` | T1; T3 |
| 419 | Using Skills Profiling to Enable Badges and Micro-Credentials to be Incorporated into Higher Education Courses | Rupert Ward; Tom Crick; James H. Davenport; Paul R. Hanna; Alan Hayes; Alastair Irons; Keith Miller; Faron Moller; Tom Prickett; Julie Walters | 2023 | Journal of Interactive Media in Education | 4 | `M8` | T1; T2 |
| 420 | A Crisis in Career Development: Life Designing and Implications for Transition | Wehmeyer, Michael L.; Nota, Laura; Soresi, Salvatore; Shogren, Karrie A.; Morningstar, Mary E.; Ferrari, Lea; Sgaramella, Teresa Maria; DiMaggio, Ilaria | 2019 | Career Development and Transition for Exceptional Individuals | 5 | `M5` | T5; T9 |
| 421 | Building a Future Career Autobiography: A Mixed Methods Study of the Career Construction and Exploration Processes of NCAA Division I Student-Athletes | Melissa Mansfield Weinsz | 2020 | ProQuest LLC | 5 | `M3` | T2; T5 |
| 422 | Parental Career-Related Behavior Transitions and Career Adaptability among Chinese Secondary Vocational Students: School Interpersonal Support as a Mediator | Yiyuan Wen; Caimei Wang; Zhaoyang Xie; Fangfang Wen; Bin Zuo | 2026 | School Psychology International | 5 | `M2` | T3; T5 |
| 423 | Enhancing Career Adaptability among University Students: An Intervention Study | Wetstone, Hannah; Rice, Kenneth G. | 2023 | Journal of Career Development | 5 | `M7` | T2; T3 |
| 424 | Students' Experiences with and Perceptions of Career Guidance in Dutch Secondary Education | Inge J. M. Wichgers; Monique A. Dijks; Hanke Korpershoek; Matthijs J. Warrens; Roel J. Bosker | 2025 | High School Journal | 5 | `M1; M2` | T1; T3 |
| 425 | Career Aspirations and Decision Making Self Efficacy: Secondary School Students&apos; Assessment Based on KCSE Exams in Kenya | Winga, Maureen Adhiambo | 2021 | Educational Research and Reviews | 5 | `M2; M8` | T1; T11 |
| 426 | Life Themes of a Slash Worker in Hong Kong Identified through a Career Construction Interview | Wong, Shui-wai | 2021 | British Journal of Guidance & Counselling | 4 | `M1` | T3; T7 |
| 427 | Career Guidance and Counselling: The Nature and Types of Career-Related Teacher Social Support in Hong Kong Secondary Schools | Wong, Lawrence P. W.; Yuen, Mantak; Chen, Gaowei | 2022 | British Journal of Guidance & Counselling | 5 | `M1` | T1; T3 |
| 428 | Family Influences on Career Decision-Making Self-Efficacy of Chinese Secondary Vocational Students | Xing, Xue; Rojewski, Jay W. | 2018 | New Waves-Educational Research and Development Journal | 5 | `M2` | T1; T3 |
| 429 | A Life Journal into the Future: Development of a Storytelling Approach for Establishing Career Identity and Agency in Career Counselling | Yang, Peter | 2019 | Innovations in Education and Teaching International | 5 | `M1; M5` | T2; T3 |
| 430 | Career and Life Planning Education: Extending the Self-Concept Theory and Its Multidimensional Model to Assess Career-Related Self-Concept of Students with Diverse Abilities | Yang, Lan; Wong, Lawrence P. W. | 2020 | ECNU Review of Education | 5 | `M4; M5` | T1; T9 |
| 431 | The Effects of Presence Meaning and Search Meaning on College Students&apos; Career Adaptability | Suwen Yang; Yuan-Cheng Chang | 2025 | Educational Research and Reviews | 4 | `M2` | T2; T3 |
| 432 | Awareness of Sustainable Development Goals among Students from a Chinese Senior High School | Xinqun Yuan; Le Yu; Hao Wu | 2021 | Education Sciences | 3 | `M6` | T7 |
| 433 | Career Education and Vocational Training in Hong Kong: Implications for School-Based Career Counselling | Yuen, Mantak; Yau, Flora S. Y.; Tsui, Joe Y. C.; Shao, Shirley S. Y.; Tsang, Joseph C. T.; Lee, Brian S. F. | 2019 | International Journal for the Advancement of Counselling | 5 | `M6; M8` | T1; T5; T8; T10 |
| 434 | The Influence of Social Connectedness and Meaning in Life on Career Adaptability and Career Self-Efficacy in Students with Special Educational Needs | Mantak Yuen; Ryder Tsz Hong Chan | 2024 | International Journal for Educational and Vocational Guidance | 4 | `M2` | T9; T3 |
| 435 | Representations of Decent Work and Its Antecedents among Vocational Guidance and Career Counselling Specialists | Zambelli, Camilla; Marcionetti, Jenny; Rossier, Jérôme | 2023 | British Journal of Guidance & Counselling | 5 | `M1` | T3; T7 |
| 436 | “Imagine Your Career after the COVID-19 Pandemic”: An Online Group Career Counseling Training for University Students | Andrea Zammitti; Angela Russo; Maria Cristina Ginevra; Paola Magnano | 2023 | Behavioral Sciences | 5 | `sperimentale` | orientamento-universitario |
| 437 | È arrivato il momento di imparare? Esperienze e narrazioni di lavoratori low skilled[Is it just time for learning? Experiences and narratives from low skilled workers] | Silvia Zanazzi | 2017 | IRIS Research product catalog (Sapienza University of Rome) | 3 | `M3` | T3 |
| 438 | Quality of life and professional orientation for people with intellectual disability: a case study in Lombardy | Emanuela Zappella | 2018 | Formare | 5 | `case-study` | orientamento-scolastico |
| 439 | Career Maturity and Career Adaptability among Vocational High School Students: A Moderated Mediation Model of Future Time Perspective and Future Work Self | Qing Zeng; Yingshi He; Jiaxin Quan; Yang Yang; Jia Li; Ping Chen | 2026 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T1; T3 |
| 440 | Career-Specific Parenting Practices and Career Decision-Making Self-Efficacy Among Chinese Adolescents: The Interactive Effects of Parenting Practices and the Mediating Role of Autonomy | Yu Chi Zhang; Nan Zhou; Hongjian Cao; Yue Liang; Shulin Yu; Jian Li; Linyuan Deng; Ruixi Sun; Qinglu Wu; Ping Li; Qing Xiong; Ruihong Nie; Xiaoyi Fang | 2019 | Frontiers in Psychology | 5 | `M3` | T3 |
| 441 | Reciprocal Relation between Authenticity and Career Decision Self-Efficacy: A Longitudinal Study | Zhang, Chunyu; Zhou, Jia; Dik, Bryan J.; You, Xuqun | 2021 | Journal of Career Development | 5 | `M7` | T2; T11 |
| 442 | Do I decide my career? Linking career stress, career exploration, and future work self to career planning or indecision | Zemei Zhang; Xuan Yu; Xuhong Liu | 2022 | Frontiers in Psychology | 5 | `M3` | T3 |
| 443 | Thinking Styles and Career Adaptability: The Moderating Role of Perceived Career Support | Li-fang Zhang; Mengting Li; Weiqiao Fan | 2025 | International Journal for Educational and Vocational Guidance | 5 | `M2` | T3; T2 |
| 444 | The Impact of College Students&apos; Learning Engagement on Employability: The Mediating Role of Career Decision-Making Self-Efficacy | Daleng Zhou; Hongling Zhou; Man Jiang | 2025 | Chinese Education & Society | 5 | `M2` | T5; T11 |
| 445 | The Influence of University Students&apos; Perceived Teacher Support on Career Decision-Making Self-Efficacy: The Moderating Role of Proactive Personality | Zhiyong Zhou; Hsuan-Po Wang | 2025 | Journal of Pedagogical Research | 5 | `M2` | T2; T3 |
| 446 | International Students&apos; Career Construction from Hospitality Internship: A Qualitative Approach | Jinsheng Zhu; Ying Lu; Yun Zhao; Hailin Zhang; Fang Ran | 2023 | SAGE Open | 4 | `M1` | T3; T7 |
| 447 | Analysing training needs of TVET teachers in South Africa: An empirical study | Bernd Zinn; Kevin P. Raisch; Jennifer Reimann | 2019 | International Journal for Research in Vocational Education and Training | 3 | `M2; M5` | T5; T3 |
| 448 | The Impact of Emotional Intelligence on Career Decision-Making Difficulties and Generalized Self-Efficacy Among University Students in China | Ran Zou; Sadaf Zeb; Faiza Nisar; Fakhra Yasmin; Petra Poulová; Syed Arslan Haider | 2022 | Psychology Research and Behavior Management | 5 | `M3` | T3 |
| 449 | Establishing the Connection between Teacher Leadership and Students&apos; Self-Efficacy: Investigating the Mediating Roles of Students&apos; Career Adaptability | Erkan Özalp; Hamit Özen; Selahattin Turan | 2025 | Educational Planning | 5 | `M2` | T2; T3 |