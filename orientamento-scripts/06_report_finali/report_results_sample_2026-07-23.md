# Rapporto ricerca bibliografica

**Generato**: 23/07/2026 10:52  
**Dataset**: `results_sample.checked.categorized.csv`  
**Articoli totali**: 80  
**Modello LLM**: `qwen3.5:9b` (no-think mode)  

## In sintesi

Su **80** record raccolti (30 doppioni), **50** risultano pertinenti all'orientamento (relevance ≥ 3), di cui **35** molto pertinenti (≥ 4). Gli articoli riferiti al **contesto italiano** sono **19**.  
Provenienza dei pertinenti: openalex 50.  
Temi dominanti: Orientamento scolastico e universitario (17), Competenze trasversali (Soft Skills) (14), Alternanza Scuola-Lavoro (ASL) (12), Formazione docenti e tutoraggio (10).  
Autori più presenti: Gobbo, G. D. (3), Re, L. D. (2), Meneghetti, C. (2), Bonelli, R. (2), Hu, M. (2).  

## Processo

| Fase | Script | Stato |
|---|---|---|
| 1. Ricerca metadati | `download_articles.py` | eseguita |
| 2. Controllo AI (pertinenza, doppioni, problemi) | `check_articles.py` | eseguita |
| 3. Categorizzazione (metodologia, temi) | `categorize.py` | eseguita |

## Fase 1 — Ricerca

### Risultati per motore

| Motore | N | % |
|---|---|---|
| openalex | 80 | 100.0% |

### Query più produttive (prime 25)

| Query | N |
|---|---|
| didattica orientativa | 18 |
| orientamento formativo | 14 |
| orientamento universitario | 11 |
| career guidance competencies education | 10 |
| orientamento scolastico | 8 |
| linee guida orientamento | 8 |
| docente tutor orientatore | 7 |
| competenze orientative | 4 |

### Copertura dei metadati

| Campo | Presente | % |
|---|---|---|
| DOI | 80 | 100.0% |
| PDF open access | 80 | 100.0% |
| Abstract | 80 | 100.0% |

Citazioni: media **180.3**, mediana **4**, massimo **3850**

### Distribuzione per anno

| Anno | N |
|---|---|
| 2016 | 14 |
| 2017 | 7 |
| 2018 | 8 |
| 2019 | 9 |
| 2020 | 12 |
| 2021 | 12 |
| 2022 | 1 |
| 2023 | 6 |
| 2024 | 3 |
| 2025 | 8 |

### Tipologia di pubblicazione

| Tipo | N | % |
|---|---|---|
| article | 80 | 100.0% |

## Fase 2 — Controllo AI

### Pertinenza (1 = non pertinente, 5 = molto pertinente)

| Relevance | N | % |
|---|---|---|
| 3 | 23 | 28.8% |
| 4 | 24 | 30.0% |
| 5 | 33 | 41.2% |

Pertinenti (>= 3): **80** (100.0%)  

### Doppioni: 30 (37.5%)

Rilevati per DOI identico o titolo simile (soglia 0.82). I doppioni ereditano la valutazione dell'articolo originale e non vengono rivalutati.

<details><summary>Elenco completo dei doppioni</summary>

| Riga | Duplicato di | Titolo |
|---|---|---|
| 21 | 78 | Assessment and guidance: the central role of students |
| 26 | 10 | L’Alternanza Scuola-Lavoro: uno studio qualitativo |
| 27 | 20 | Patrimonio culturale e work-related learning.Un laboratorio per le career manage… |
| 29 | 52 | Verso un modello di self-directed career management: una proposta di tirocinio d… |
| 30 | 1 | Affrontare i primi esami: motivazione, supporto all’autonomia e percezione di co… |
| 31 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 32 | 10 | L’Alternanza Scuola-Lavoro: uno studio qualitativo |
| 33 | 12 | Project design. Core contents for education and training professionals’ educatio… |
| 35 | 20 | Patrimonio culturale e work-related learning.Un laboratorio per le career manage… |
| 38 | 24 | L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata |
| 39 | 133 | Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazio… |
| 40 | 52 | Verso un modello di self-directed career management: una proposta di tirocinio d… |
| 44 | 1 | Affrontare i primi esami: motivazione, supporto all’autonomia e percezione di co… |
| 45 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 47 | 12 | Project design. Core contents for education and training professionals’ educatio… |
| 48 | 171 | Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il T… |
| 49 | 133 | Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazio… |
| 50 | 52 | Verso un modello di self-directed career management: una proposta di tirocinio d… |
| 51 | 186 | Le officine progettuali S-POT: laboratori per il design di servizi socioeducativ… |
| 52 | 194 | I contenuti core dell'offerta formativa dei Corsi di laurea in Scienze dell'educ… |
| 53 | 197 | Pensiero filosofico della Cultura Umanistica come pressupposto alla Pedagogia On… |
| 55 | 61 | Il tirocinio universitario come strumento orientativo/formativo. Il modello dei … |
| 57 | 97 | A vocational education and training to tackle school drop-outs and promote citiz… |
| 62 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 64 | 7 | Evidence Based (Informed?) Education: neopositivismo ingenuo o opportunità epist… |
| 65 | 10 | L’Alternanza Scuola-Lavoro: uno studio qualitativo |
| 66 | 12 | Project design. Core contents for education and training professionals’ educatio… |
| 67 | 164 | Una collaborazione tra museo, enti di ricerca e scuola: l'epigrafia digitale e l… |
| 68 | 20 | Patrimonio culturale e work-related learning.Un laboratorio per le career manage… |
| 69 | 133 | Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazio… |

</details>

### Record mal formati: 3 articoli (3.8%)

Nessun record viene eliminato: i problemi sono segnalati nella colonna `issues` così che ogni esclusione a valle sia una scelta esplicita e documentata.

| Problema | N | % |
|---|---|---|
| titolo tutto maiuscole | 3 | 3.8% |

<details><summary>titolo tutto maiuscole (3)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 4 | openalex | LA PERCEZIONE DELLA MOTIVAZIONE COME STRUMENTO GLOTTODIDATTI… | https://doi.org/10.13130/2037-3597/8803 |
| 9 | openalex | SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MOD… | https://doi.org/10.30557/mt00276 |
| 61 | openalex | L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIOR… | https://doi.org/10.13130/2037-3597/13894 |

</details>

## Fase 3 — Categorizzazione

Articoli classificati: **50** (selezione: relevance >= 2, doppioni esclusi)  

### Metodologia

| Codice | Categoria | Descrizione | N | % |
|---|---|---|---|---|
| M8 | Case study | Esame approfondito di un caso specifico (es. una scuola, un progetto l… | 18 | 36.0% |
| M6 | Survey/questionario | Raccolta dati quantitativi tramite questionari a studenti o docenti su… | 14 | 28.0% |
| M1 | Review narrativa | Analisi descrittiva e sintetica della letteratura esistente su un tema… | 14 | 28.0% |
| M4 | Azione di ricerca (Action research) | Ricerca condotta all'interno del contesto educativo per sviluppare e v… | 9 | 18.0% |
| M2 | Systematic review | Revisione sistematica di studi selezionati secondo protocolli rigorosi… | 7 | 14.0% |
| M5 | Analisi documentale/storica | Studio di fonti storiche, documenti d'epoca o archivi per ricostruire … | 2 | 4.0% |

### Temi

| Codice | Categoria | Descrizione | N | % |
|---|---|---|---|---|
| T3 | Orientamento scolastico e universitario | Processi di scelta formativa, prevenzione del dropout, peer tutoring e… | 17 | 34.0% |
| T2 | Competenze trasversali (Soft Skills) | Focus su creatività, pensiero critico, comunicazione, collaborazione e… | 14 | 28.0% |
| T4 | Alternanza Scuola-Lavoro (ASL) | Esperienze di WBL, partnership scuola-impresa e public engagement nel … | 12 | 24.0% |
| T5 | Formazione docenti e tutoraggio | Sviluppo professionale dei docenti, sfide della didattica a distanza (… | 10 | 20.0% |
| T6 | Inclusione e disabilità | Accessibilità, partecipazione al lavoro per persone con disabilità e e… | 8 | 16.0% |
| T1 | IA nell'educazione e valutazione | Uso di AI, ChatGPT e strumenti digitali per la valutazione, il feedbac… | 6 | 12.0% |
| T8 | Educazione interculturale e migrazioni | Orientamento per studenti allofoni, narrazioni sulle migrazioni e dial… | 5 | 10.0% |
| T7 | Sostenibilità (SDGs) ed economia verde | Obiettivi di sviluppo sostenibile, foreste, green jobs e cittadinanza … | 2 | 4.0% |
| T9 | Storia dell'educazione e diritti | Analisi storica di movimenti femminili, accesso all'istruzione delle b… | 2 | 4.0% |
| T10 | Imprenditorialità educativa | Promozione dell'imprenditoria tra studenti universitari e ingegneri pe… | 1 | 2.0% |

> I codici (M*, T*) sono assegnati dalla fase di discovery e valgono solo all'interno di questo dataset. Definizioni complete in `results_sample.checked.categorized.categories.json`.

## Classifiche degli articoli pertinenti (relevance >= 3)

Articoli pertinenti al netto dei doppioni: **50**

### Per pertinenza (primi 25)

1. Calvani, A. (2019). Evidence Based (Informed?) Education: neopositivismo ingenuo o opportunità epistemologica?. *Florence Research (University of Florence)*. https://doi.org/10.13128/formare-13259  
  <sub>relevance 5/5 · 7 citazioni · metodologia: Review narrativa · temi: non classificato</sub>
2. Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Azione di ricerca (Action research) · temi: Competenze trasversali (Soft Skills), Alternanza Scuola-Lavoro (ASL)</sub>
3. Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Azione di ricerca (Action research), Survey/questionario · temi: Competenze trasversali (Soft Skills), Orientamento scolastico e universitario</sub>
4. Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Case study · temi: Alternanza Scuola-Lavoro (ASL), Inclusione e disabilità</sub>
5. Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Survey/questionario · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
6. Deluigi, R. (2021). Le officine progettuali S-POT: laboratori per il design di servizi socioeducativi. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2021oa12113  
  <sub>relevance 5/5 · 3 citazioni · metodologia: Case study · temi: Competenze trasversali (Soft Skills), Alternanza Scuola-Lavoro (ASL)</sub>
7. Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033  
  <sub>relevance 5/5 · 2 citazioni · metodologia: Case study · temi: Competenze trasversali (Soft Skills), Orientamento scolastico e universitario</sub>
8. Gobbo, G. D. (2020). Istruzione, formazione, lavoro: scenari complessi. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.550  
  <sub>relevance 5/5 · 2 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Alternanza Scuola-Lavoro (ASL), Formazione docenti e tutoraggio</sub>
9. Annovazzi, C., Camussi, E., Meneghetti, D., Stiozzi, S. U., & Zuccoli, F. (2018). Orientamento e peer tutoring. Un processo pedagogico innovativo per facilitare e accompagnare l'avvio del percorso universitario. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/211877  
  <sub>relevance 5/5 · 2 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
10. Fontana, M. (2018). Educare alla scelta della scuola secondaria di secondo grado e orientare per preparare al futuro. *International Journal of Developmental and Educational Psychology Revista INFAD de psicología*. https://doi.org/10.17060/ijodaep.2018.n1.v1.1182  
  <sub>relevance 5/5 · 1 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
11. Salerni, A. (2016). Il tirocinio universitario come strumento orientativo/formativo. Il modello dei Corsi di laurea pedagogici della Sapienza (Università di Roma). *Revista Practicum*. https://doi.org/10.24310/revpracticumrep.v1i1.8258  
  <sub>relevance 5/5 · 1 citazioni · metodologia: Case study · temi: Alternanza Scuola-Lavoro (ASL), Formazione docenti e tutoraggio</sub>
12. Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Survey/questionario, Case study · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
13. Nirchi, S. (2025). Assessment and guidance: the central role of students. *Iris (Roma Tre University)*. https://doi.org/10.14668/qtimes_17433  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
14. Mura, A., Tatulli, I., & Agrillo, F. (2021). Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione. *UNICA IRIS Institutional Research Information System (University of Cagliari)*. https://doi.org/10.14605/iss2022109  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Survey/questionario · temi: Orientamento scolastico e universitario, Educazione interculturale e migrazioni</sub>
15. Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Survey/questionario, Case study · temi: Orientamento scolastico e universitario, Alternanza Scuola-Lavoro (ASL)</sub>
16. carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Survey/questionario, Case study · temi: Orientamento scolastico e universitario, IA nell'educazione e valutazione</sub>
17. Boerchi, D., Benini, S., & Tacconi, S. (2024). Professione orientatore: analisi comparativa tra Italia e altre nazioni europee. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2024.2.303  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Systematic review · temi: Orientamento scolastico e universitario</sub>
18. Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Systematic review, Survey/questionario · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
19. Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Case study · temi: Orientamento scolastico e universitario, Educazione interculturale e migrazioni</sub>
20. Thornhill-Miller, B., Camarda, A., Mercier, M., Burkhardt, J., Morisseau, T., Bourgeois‐Bougrine, S., Vinchon, F., Hayek, S. E., Augereau-Landais, M., Mourey, F., Feybesse, C., Sundquist, D., & Lubart, T. (2023). Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Certification, and Promotion of 21st Century Skills for the Future of Work and Education. *Journal of Intelligence*. https://doi.org/10.3390/jintelligence11030054  
  <sub>relevance 4/5 · 670 citazioni · metodologia: Review narrativa · temi: Competenze trasversali (Soft Skills)</sub>
21. Boldureanu, G., Ionescu, A. M., Bercu, A., Bedrule-Grigoruță, M. V., & Boldureanu, D. (2020). Entrepreneurship Education through Successful Entrepreneurial Models in Higher Education Institutions. *Sustainability*. https://doi.org/10.3390/su12031267  
  <sub>relevance 4/5 · 616 citazioni · metodologia: Systematic review · temi: Alternanza Scuola-Lavoro (ASL), Imprenditorialità educativa</sub>
22. Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090  
  <sub>relevance 4/5 · 602 citazioni · metodologia: Systematic review, Analisi documentale/storica · temi: Inclusione e disabilità, Educazione interculturale e migrazioni</sub>
23. Ong, M., Smith, J. M., & Ko, L. (2017). Counterspaces for women of color in STEM higher education: Marginal and central spaces for persistence and success. *Journal of Research in Science Teaching*. https://doi.org/10.1002/tea.21417  
  <sub>relevance 4/5 · 592 citazioni · metodologia: Case study · temi: Inclusione e disabilità, Storia dell'educazione e diritti</sub>
24. Girelli, L., Alivernini, F., Salvatore, S., Cozzolino, M., Sibilio, M., & Lucidi, F. (2018). Affrontare i primi esami: motivazione, supporto all’autonomia e percezione di controllo predicono il rendimento degli studenti universitari del primo anno. *Journal of Educational Cultural and Psychological Studies (ECPS Journal)*. https://doi.org/10.7358/ecps-2018-018-gire  
  <sub>relevance 4/5 · 17 citazioni · metodologia: Survey/questionario · temi: Orientamento scolastico e universitario</sub>
25. Tino, C., & Fedeli, M. (2019). L’Alternanza Scuola-Lavoro: uno studio qualitativo. *Research Padua  Archive (University of Padua)*. https://doi.org/10.13128/formare-17177  
  <sub>relevance 4/5 · 7 citazioni · metodologia: Case study · temi: Alternanza Scuola-Lavoro (ASL)</sub>

### Per citazioni ricevute (primi 25)

1. Dwivedi, Y. K., Kshetri, N., Hughes, L., Slade, E., Jeyaraj, A., Kar, A. K., Baabdullah, A. M., Koohang, A., Raghavan, V., Ahuja, M., Albanna, H., Albashrawi, M. A., Al-Busaidi, A. S., Balakrishnan, J., Barlette, Y., Basu, S., Bose, I., Brooks, L., Buhalis, D., … Wright, R. (2023). Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on opportunities, challenges and implications of generative conversational AI for research, practice and policy. *International Journal of Information Management*. https://doi.org/10.1016/j.ijinfomgt.2023.102642  
  <sub>relevance 3/5 · 3850 citazioni · metodologia: Review narrativa · temi: IA nell'educazione e valutazione</sub>
2. Chan, C. K. Y., & Hu, W. (2023). Students’ voices on generative AI: perceptions, benefits, and challenges in higher education. *International Journal of Educational Technology in Higher Education*. https://doi.org/10.1186/s41239-023-00411-8  
  <sub>relevance 3/5 · 1912 citazioni · metodologia: Survey/questionario · temi: IA nell'educazione e valutazione</sub>
3. Holmes, W., Porayska‐Pomsta, K., Holstein, K., Sutherland, E., Baker, T. T., Shum, S. B., Santos, O. C., Rodrigo, M. M. T., Cukurova, M., Bittencourt, I. I., & Koedinger, K. R. (2021). Ethics of AI in Education: Towards a Community-Wide Framework. *International Journal of Artificial Intelligence in Education*. https://doi.org/10.1007/s40593-021-00239-1  
  <sub>relevance 3/5 · 1137 citazioni · metodologia: Survey/questionario · temi: IA nell'educazione e valutazione</sub>
4. Nguyen, A., Ngo, H. N., Hong, Y., Dang, B., & Nguyen, B. T. (2022). Ethical principles for artificial intelligence in education. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11316-w  
  <sub>relevance 3/5 · 1039 citazioni · metodologia: Systematic review, Case study · temi: IA nell'educazione e valutazione</sub>
5. Thornhill-Miller, B., Camarda, A., Mercier, M., Burkhardt, J., Morisseau, T., Bourgeois‐Bougrine, S., Vinchon, F., Hayek, S. E., Augereau-Landais, M., Mourey, F., Feybesse, C., Sundquist, D., & Lubart, T. (2023). Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Certification, and Promotion of 21st Century Skills for the Future of Work and Education. *Journal of Intelligence*. https://doi.org/10.3390/jintelligence11030054  
  <sub>relevance 4/5 · 670 citazioni · metodologia: Review narrativa · temi: Competenze trasversali (Soft Skills)</sub>
6. Boldureanu, G., Ionescu, A. M., Bercu, A., Bedrule-Grigoruță, M. V., & Boldureanu, D. (2020). Entrepreneurship Education through Successful Entrepreneurial Models in Higher Education Institutions. *Sustainability*. https://doi.org/10.3390/su12031267  
  <sub>relevance 4/5 · 616 citazioni · metodologia: Systematic review · temi: Alternanza Scuola-Lavoro (ASL), Imprenditorialità educativa</sub>
7. Bankins, S., Ocampo, A. C., Marrone, M., Restubog, S. L. D., & Woo, S. E. (2023). A multilevel review of artificial intelligence in organizations: Implications for organizational behavior research and practice. *Journal of Organizational Behavior*. https://doi.org/10.1002/job.2735  
  <sub>relevance 3/5 · 607 citazioni · metodologia: Systematic review · temi: IA nell'educazione e valutazione</sub>
8. Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090  
  <sub>relevance 4/5 · 602 citazioni · metodologia: Systematic review, Analisi documentale/storica · temi: Inclusione e disabilità, Educazione interculturale e migrazioni</sub>
9. Ong, M., Smith, J. M., & Ko, L. (2017). Counterspaces for women of color in STEM higher education: Marginal and central spaces for persistence and success. *Journal of Research in Science Teaching*. https://doi.org/10.1002/tea.21417  
  <sub>relevance 4/5 · 592 citazioni · metodologia: Case study · temi: Inclusione e disabilità, Storia dell'educazione e diritti</sub>
10. Sverdlik, A., Hall, N. C., McAlpine, L., & Hubbard, K. (2018). The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Completion, Achievement, and Well-Being. *International journal of doctoral studies*. https://doi.org/10.28945/4113  
  <sub>relevance 3/5 · 583 citazioni · metodologia: Review narrativa · temi: non classificato</sub>
11. Girelli, L., Alivernini, F., Salvatore, S., Cozzolino, M., Sibilio, M., & Lucidi, F. (2018). Affrontare i primi esami: motivazione, supporto all’autonomia e percezione di controllo predicono il rendimento degli studenti universitari del primo anno. *Journal of Educational Cultural and Psychological Studies (ECPS Journal)*. https://doi.org/10.7358/ecps-2018-018-gire  
  <sub>relevance 4/5 · 17 citazioni · metodologia: Survey/questionario · temi: Orientamento scolastico e universitario</sub>
12. Tiraboschi, M., & Seghezzi, F. (2016). Il Piano nazionale Industria 4.0: una lettura lavoristica. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.6092/issn.2421-2695/6493  
  <sub>relevance 3/5 · 11 citazioni · metodologia: Review narrativa · temi: Alternanza Scuola-Lavoro (ASL), Sostenibilità (SDGs) ed economia verde</sub>
13. Carreri, A., Gosetti, G., Poggio, B., & Zanoni, P. (2020). Lavoro e digitalizzazione: introduzione alla sezione monografica. *SOCIOLOGIA DEL LAVORO*. https://doi.org/10.3280/sl2020-158003  
  <sub>relevance 3/5 · 8 citazioni · metodologia: Review narrativa · temi: non classificato</sub>
14. Calvani, A. (2019). Evidence Based (Informed?) Education: neopositivismo ingenuo o opportunità epistemologica?. *Florence Research (University of Florence)*. https://doi.org/10.13128/formare-13259  
  <sub>relevance 5/5 · 7 citazioni · metodologia: Review narrativa · temi: non classificato</sub>
15. Tino, C., & Fedeli, M. (2019). L’Alternanza Scuola-Lavoro: uno studio qualitativo. *Research Padua  Archive (University of Padua)*. https://doi.org/10.13128/formare-17177  
  <sub>relevance 4/5 · 7 citazioni · metodologia: Case study · temi: Alternanza Scuola-Lavoro (ASL)</sub>
16. Margottini, M. (2017). Applicazione di strumenti per l’autovalutazione di strategie di apprendimento e prospettiva temporale in ambito universitario. *Journal of Educational Cultural and Psychological Studies (ECPS Journal)*. https://doi.org/10.7358/ecps-2017-015-marg  
  <sub>relevance 4/5 · 7 citazioni · metodologia: Survey/questionario · temi: Competenze trasversali (Soft Skills), Orientamento scolastico e universitario</sub>
17. Cucinotta, G. (2017). LA PERCEZIONE DELLA MOTIVAZIONE COME STRUMENTO GLOTTODIDATTICO. UNO STUDIO EMPIRICO TRA I DOCENTI DI LINGUE ITALIANI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/8803  
  <sub>relevance 3/5 · 6 citazioni · metodologia: Survey/questionario · temi: non classificato</sub>
18. Bonaiuti, G., Gobbo, G. D., & Torlone, F. (2020). Project design. Core contents for education and training professionals’ education. *Florence Research (University of Florence)*. https://doi.org/10.13128/form-9549  
  <sub>relevance 3/5 · 6 citazioni · metodologia: Case study · temi: non classificato</sub>
19. Agodi, S., Cristofaro, S., Noto, V., Prag, J., & Spampinato, D. (2017). Una collaborazione tra museo, enti di ricerca e scuola: l'epigrafia digitale e l'alternanza scuola lavoro. *Oxford University Research Archive (ORA) (University of Oxford)*. https://doi.org/10.6092/issn.2532-8816/7298  
  <sub>relevance 3/5 · 5 citazioni · metodologia: Azione di ricerca (Action research), Case study · temi: Competenze trasversali (Soft Skills), Inclusione e disabilità, Storia dell'educazione e diritti</sub>
20. Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Azione di ricerca (Action research) · temi: Competenze trasversali (Soft Skills), Alternanza Scuola-Lavoro (ASL)</sub>
21. Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Azione di ricerca (Action research), Survey/questionario · temi: Competenze trasversali (Soft Skills), Orientamento scolastico e universitario</sub>
22. Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Case study · temi: Alternanza Scuola-Lavoro (ASL), Inclusione e disabilità</sub>
23. Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Survey/questionario · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
24. D’Agostino, S., & Vaccaro, S. (2021). L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata. *Sinappsi*. https://doi.org/10.53223/sinappsi_2021-02-6  
  <sub>relevance 4/5 · 4 citazioni · metodologia: Systematic review, Analisi documentale/storica · temi: Alternanza Scuola-Lavoro (ASL)</sub>
25. Pellerey, M. (2023). On competences, and in particular on personal competences often called soft skills: their role in the world of work. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-14185  
  <sub>relevance 4/5 · 4 citazioni · metodologia: Review narrativa · temi: Competenze trasversali (Soft Skills)</sub>

### Più recenti (primi 25)

1. Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Survey/questionario, Case study · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
2. Nirchi, S. (2025). Assessment and guidance: the central role of students. *Iris (Roma Tre University)*. https://doi.org/10.14668/qtimes_17433  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
3. carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Survey/questionario, Case study · temi: Orientamento scolastico e universitario, IA nell'educazione e valutazione</sub>
4. Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Systematic review, Survey/questionario · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
5. Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Azione di ricerca (Action research), Case study · temi: Competenze trasversali (Soft Skills), Formazione docenti e tutoraggio, Inclusione e disabilità</sub>
6. Macale, C. (2025). A vocational education and training to tackle school drop-outs and promote citizenship through work. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17591  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Review narrativa · temi: Alternanza Scuola-Lavoro (ASL), Inclusione e disabilità, Educazione interculturale e migrazioni</sub>
7. Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033  
  <sub>relevance 5/5 · 2 citazioni · metodologia: Case study · temi: Competenze trasversali (Soft Skills), Orientamento scolastico e universitario</sub>
8. Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Survey/questionario, Case study · temi: Orientamento scolastico e universitario, Alternanza Scuola-Lavoro (ASL)</sub>
9. Boerchi, D., Benini, S., & Tacconi, S. (2024). Professione orientatore: analisi comparativa tra Italia e altre nazioni europee. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2024.2.303  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Systematic review · temi: Orientamento scolastico e universitario</sub>
10. Thornhill-Miller, B., Camarda, A., Mercier, M., Burkhardt, J., Morisseau, T., Bourgeois‐Bougrine, S., Vinchon, F., Hayek, S. E., Augereau-Landais, M., Mourey, F., Feybesse, C., Sundquist, D., & Lubart, T. (2023). Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Certification, and Promotion of 21st Century Skills for the Future of Work and Education. *Journal of Intelligence*. https://doi.org/10.3390/jintelligence11030054  
  <sub>relevance 4/5 · 670 citazioni · metodologia: Review narrativa · temi: Competenze trasversali (Soft Skills)</sub>
11. Pellerey, M. (2023). On competences, and in particular on personal competences often called soft skills: their role in the world of work. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-14185  
  <sub>relevance 4/5 · 4 citazioni · metodologia: Review narrativa · temi: Competenze trasversali (Soft Skills)</sub>
12. Bevilacqua, A., & Filippone, A. (2023). SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MODEL OF INNOVATIVE AND ORIENTATIVE TEACHING IN A FIRST LEVEL SECONDARY SCHOOL. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00276  
  <sub>relevance 4/5 · 2 citazioni · metodologia: Azione di ricerca (Action research), Case study · temi: Competenze trasversali (Soft Skills), Formazione docenti e tutoraggio</sub>
13. Dwivedi, Y. K., Kshetri, N., Hughes, L., Slade, E., Jeyaraj, A., Kar, A. K., Baabdullah, A. M., Koohang, A., Raghavan, V., Ahuja, M., Albanna, H., Albashrawi, M. A., Al-Busaidi, A. S., Balakrishnan, J., Barlette, Y., Basu, S., Bose, I., Brooks, L., Buhalis, D., … Wright, R. (2023). Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on opportunities, challenges and implications of generative conversational AI for research, practice and policy. *International Journal of Information Management*. https://doi.org/10.1016/j.ijinfomgt.2023.102642  
  <sub>relevance 3/5 · 3850 citazioni · metodologia: Review narrativa · temi: IA nell'educazione e valutazione</sub>
14. Chan, C. K. Y., & Hu, W. (2023). Students’ voices on generative AI: perceptions, benefits, and challenges in higher education. *International Journal of Educational Technology in Higher Education*. https://doi.org/10.1186/s41239-023-00411-8  
  <sub>relevance 3/5 · 1912 citazioni · metodologia: Survey/questionario · temi: IA nell'educazione e valutazione</sub>
15. Bankins, S., Ocampo, A. C., Marrone, M., Restubog, S. L. D., & Woo, S. E. (2023). A multilevel review of artificial intelligence in organizations: Implications for organizational behavior research and practice. *Journal of Organizational Behavior*. https://doi.org/10.1002/job.2735  
  <sub>relevance 3/5 · 607 citazioni · metodologia: Systematic review · temi: IA nell'educazione e valutazione</sub>
16. Nguyen, A., Ngo, H. N., Hong, Y., Dang, B., & Nguyen, B. T. (2022). Ethical principles for artificial intelligence in education. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11316-w  
  <sub>relevance 3/5 · 1039 citazioni · metodologia: Systematic review, Case study · temi: IA nell'educazione e valutazione</sub>
17. Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Azione di ricerca (Action research), Survey/questionario · temi: Competenze trasversali (Soft Skills), Orientamento scolastico e universitario</sub>
18. Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Survey/questionario · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
19. Deluigi, R. (2021). Le officine progettuali S-POT: laboratori per il design di servizi socioeducativi. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2021oa12113  
  <sub>relevance 5/5 · 3 citazioni · metodologia: Case study · temi: Competenze trasversali (Soft Skills), Alternanza Scuola-Lavoro (ASL)</sub>
20. Mura, A., Tatulli, I., & Agrillo, F. (2021). Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione. *UNICA IRIS Institutional Research Information System (University of Cagliari)*. https://doi.org/10.14605/iss2022109  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Survey/questionario · temi: Orientamento scolastico e universitario, Educazione interculturale e migrazioni</sub>
21. D’Agostino, S., & Vaccaro, S. (2021). L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata. *Sinappsi*. https://doi.org/10.53223/sinappsi_2021-02-6  
  <sub>relevance 4/5 · 4 citazioni · metodologia: Systematic review, Analisi documentale/storica · temi: Alternanza Scuola-Lavoro (ASL)</sub>
22. Holmes, W., Porayska‐Pomsta, K., Holstein, K., Sutherland, E., Baker, T. T., Shum, S. B., Santos, O. C., Rodrigo, M. M. T., Cukurova, M., Bittencourt, I. I., & Koedinger, K. R. (2021). Ethics of AI in Education: Towards a Community-Wide Framework. *International Journal of Artificial Intelligence in Education*. https://doi.org/10.1007/s40593-021-00239-1  
  <sub>relevance 3/5 · 1137 citazioni · metodologia: Survey/questionario · temi: IA nell'educazione e valutazione</sub>
23. Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Case study · temi: Alternanza Scuola-Lavoro (ASL), Inclusione e disabilità</sub>
24. Gobbo, G. D. (2020). Istruzione, formazione, lavoro: scenari complessi. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.550  
  <sub>relevance 5/5 · 2 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Alternanza Scuola-Lavoro (ASL), Formazione docenti e tutoraggio</sub>
25. Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Case study · temi: Orientamento scolastico e universitario, Educazione interculturale e migrazioni</sub>

### Per tema

Ogni articolo compare sotto tutti i temi che gli sono stati assegnati.

<details><summary>T3 — Orientamento scolastico e universitario (17)</summary>

- Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805 <sub>[relevance 5/5]</sub>
- Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484 <sub>[relevance 5/5]</sub>
- Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033 <sub>[relevance 5/5]</sub>
- Gobbo, G. D. (2020). Istruzione, formazione, lavoro: scenari complessi. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.550 <sub>[relevance 5/5]</sub>
- Annovazzi, C., Camussi, E., Meneghetti, D., Stiozzi, S. U., & Zuccoli, F. (2018). Orientamento e peer tutoring. Un processo pedagogico innovativo per facilitare e accompagnare l'avvio del percorso universitario. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/211877 <sub>[relevance 5/5]</sub>
- Fontana, M. (2018). Educare alla scelta della scuola secondaria di secondo grado e orientare per preparare al futuro. *International Journal of Developmental and Educational Psychology Revista INFAD de psicología*. https://doi.org/10.17060/ijodaep.2018.n1.v1.1182 <sub>[relevance 5/5]</sub>
- Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635 <sub>[relevance 5/5]</sub>
- Nirchi, S. (2025). Assessment and guidance: the central role of students. *Iris (Roma Tre University)*. https://doi.org/10.14668/qtimes_17433 <sub>[relevance 5/5]</sub>
- Mura, A., Tatulli, I., & Agrillo, F. (2021). Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione. *UNICA IRIS Institutional Research Information System (University of Cagliari)*. https://doi.org/10.14605/iss2022109 <sub>[relevance 5/5]</sub>
- Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318 <sub>[relevance 5/5]</sub>
- carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25 <sub>[relevance 5/5]</sub>
- Boerchi, D., Benini, S., & Tacconi, S. (2024). Professione orientatore: analisi comparativa tra Italia e altre nazioni europee. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2024.2.303 <sub>[relevance 5/5]</sub>
- Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546 <sub>[relevance 5/5]</sub>
- Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894 <sub>[relevance 5/5]</sub>
- Girelli, L., Alivernini, F., Salvatore, S., Cozzolino, M., Sibilio, M., & Lucidi, F. (2018). Affrontare i primi esami: motivazione, supporto all’autonomia e percezione di controllo predicono il rendimento degli studenti universitari del primo anno. *Journal of Educational Cultural and Psychological Studies (ECPS Journal)*. https://doi.org/10.7358/ecps-2018-018-gire <sub>[relevance 4/5]</sub>
- Margottini, M. (2017). Applicazione di strumenti per l’autovalutazione di strategie di apprendimento e prospettiva temporale in ambito universitario. *Journal of Educational Cultural and Psychological Studies (ECPS Journal)*. https://doi.org/10.7358/ecps-2017-015-marg <sub>[relevance 4/5]</sub>
- Scierri, I. D. M., Toti, G., & Trapani, G. (2019). Didattica attiva e orientamento narrativo: un approccio integrato per favorire autostima, autoefficacia e resilienza. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/9192 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T2 — Competenze trasversali (Soft Skills) (14)</summary>

- Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48 <sub>[relevance 5/5]</sub>
- Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805 <sub>[relevance 5/5]</sub>
- Deluigi, R. (2021). Le officine progettuali S-POT: laboratori per il design di servizi socioeducativi. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2021oa12113 <sub>[relevance 5/5]</sub>
- Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033 <sub>[relevance 5/5]</sub>
- Thornhill-Miller, B., Camarda, A., Mercier, M., Burkhardt, J., Morisseau, T., Bourgeois‐Bougrine, S., Vinchon, F., Hayek, S. E., Augereau-Landais, M., Mourey, F., Feybesse, C., Sundquist, D., & Lubart, T. (2023). Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Certification, and Promotion of 21st Century Skills for the Future of Work and Education. *Journal of Intelligence*. https://doi.org/10.3390/jintelligence11030054 <sub>[relevance 4/5]</sub>
- Margottini, M. (2017). Applicazione di strumenti per l’autovalutazione di strategie di apprendimento e prospettiva temporale in ambito universitario. *Journal of Educational Cultural and Psychological Studies (ECPS Journal)*. https://doi.org/10.7358/ecps-2017-015-marg <sub>[relevance 4/5]</sub>
- Pellerey, M. (2023). On competences, and in particular on personal competences often called soft skills: their role in the world of work. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-14185 <sub>[relevance 4/5]</sub>
- Wazlawick, P. (2016). Pensiero filosofico della Cultura Umanistica come pressupposto alla Pedagogia Ontopsicologica: resultati del percorso formativo dei giovani nell’educazione universitaria&lt;br&gt;Philosophical thought of Humanistic Culture as a prerequisite to Ontopsychological Pedagogy: the training of young people in higher education results you. *Saber Humano*. https://doi.org/10.18815/sh.2016v6n8.133 <sub>[relevance 4/5]</sub>
- Bevilacqua, A., & Filippone, A. (2023). SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MODEL OF INNOVATIVE AND ORIENTATIVE TEACHING IN A FIRST LEVEL SECONDARY SCHOOL. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00276 <sub>[relevance 4/5]</sub>
- Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712 <sub>[relevance 4/5]</sub>
- Scacchetti, M., & Fantini, R. (2016). Argilla a Baiso (Reggio Emilia), tra problema e risorsa: un percorso didattico nella scuola secondaria di 1° grado. *Rendiconti online della Società Geologica Italiana*. https://doi.org/10.3301/rol.2016.75 <sub>[relevance 4/5]</sub>
- Agodi, S., Cristofaro, S., Noto, V., Prag, J., & Spampinato, D. (2017). Una collaborazione tra museo, enti di ricerca e scuola: l'epigrafia digitale e l'alternanza scuola lavoro. *Oxford University Research Archive (ORA) (University of Oxford)*. https://doi.org/10.6092/issn.2532-8816/7298 <sub>[relevance 3/5]</sub>
- Scierri, I. D. M., Toti, G., & Trapani, G. (2019). Didattica attiva e orientamento narrativo: un approccio integrato per favorire autostima, autoefficacia e resilienza. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/9192 <sub>[relevance 3/5]</sub>
- Limone, P., Dipace, A., Bellini, C., & Campanaro, F. S. (2017). Professionalità emergenti nella società digitale: l’innovation designer. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1165565 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T4 — Alternanza Scuola-Lavoro (ASL) (12)</summary>

- Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48 <sub>[relevance 5/5]</sub>
- Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530 <sub>[relevance 5/5]</sub>
- Deluigi, R. (2021). Le officine progettuali S-POT: laboratori per il design di servizi socioeducativi. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2021oa12113 <sub>[relevance 5/5]</sub>
- Gobbo, G. D. (2020). Istruzione, formazione, lavoro: scenari complessi. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.550 <sub>[relevance 5/5]</sub>
- Salerni, A. (2016). Il tirocinio universitario come strumento orientativo/formativo. Il modello dei Corsi di laurea pedagogici della Sapienza (Università di Roma). *Revista Practicum*. https://doi.org/10.24310/revpracticumrep.v1i1.8258 <sub>[relevance 5/5]</sub>
- Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318 <sub>[relevance 5/5]</sub>
- Boldureanu, G., Ionescu, A. M., Bercu, A., Bedrule-Grigoruță, M. V., & Boldureanu, D. (2020). Entrepreneurship Education through Successful Entrepreneurial Models in Higher Education Institutions. *Sustainability*. https://doi.org/10.3390/su12031267 <sub>[relevance 4/5]</sub>
- Tino, C., & Fedeli, M. (2019). L’Alternanza Scuola-Lavoro: uno studio qualitativo. *Research Padua  Archive (University of Padua)*. https://doi.org/10.13128/formare-17177 <sub>[relevance 4/5]</sub>
- D’Agostino, S., & Vaccaro, S. (2021). L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata. *Sinappsi*. https://doi.org/10.53223/sinappsi_2021-02-6 <sub>[relevance 4/5]</sub>
- Ladogana, M., Loiodice, I., Dato, D., & Colangelo, C. (2018). L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public engagement. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt000013 <sub>[relevance 4/5]</sub>
- Macale, C. (2025). A vocational education and training to tackle school drop-outs and promote citizenship through work. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17591 <sub>[relevance 4/5]</sub>
- Tiraboschi, M., & Seghezzi, F. (2016). Il Piano nazionale Industria 4.0: una lettura lavoristica. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.6092/issn.2421-2695/6493 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T5 — Formazione docenti e tutoraggio (10)</summary>

- Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484 <sub>[relevance 5/5]</sub>
- Gobbo, G. D. (2020). Istruzione, formazione, lavoro: scenari complessi. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.550 <sub>[relevance 5/5]</sub>
- Salerni, A. (2016). Il tirocinio universitario come strumento orientativo/formativo. Il modello dei Corsi di laurea pedagogici della Sapienza (Università di Roma). *Revista Practicum*. https://doi.org/10.24310/revpracticumrep.v1i1.8258 <sub>[relevance 5/5]</sub>
- Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635 <sub>[relevance 5/5]</sub>
- Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546 <sub>[relevance 5/5]</sub>
- Wazlawick, P. (2016). Pensiero filosofico della Cultura Umanistica come pressupposto alla Pedagogia Ontopsicologica: resultati del percorso formativo dei giovani nell’educazione universitaria&lt;br&gt;Philosophical thought of Humanistic Culture as a prerequisite to Ontopsychological Pedagogy: the training of young people in higher education results you. *Saber Humano*. https://doi.org/10.18815/sh.2016v6n8.133 <sub>[relevance 4/5]</sub>
- Bevilacqua, A., & Filippone, A. (2023). SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MODEL OF INNOVATIVE AND ORIENTATIVE TEACHING IN A FIRST LEVEL SECONDARY SCHOOL. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00276 <sub>[relevance 4/5]</sub>
- Formenti, L. (2018). Esperti di incertezza: il tutor come connettore sistemico. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/189357 <sub>[relevance 4/5]</sub>
- Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712 <sub>[relevance 4/5]</sub>
- Limone, P., Dipace, A., Bellini, C., & Campanaro, F. S. (2017). Professionalità emergenti nella società digitale: l’innovation designer. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1165565 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T6 — Inclusione e disabilità (8)</summary>

- Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530 <sub>[relevance 5/5]</sub>
- Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090 <sub>[relevance 4/5]</sub>
- Ong, M., Smith, J. M., & Ko, L. (2017). Counterspaces for women of color in STEM higher education: Marginal and central spaces for persistence and success. *Journal of Research in Science Teaching*. https://doi.org/10.1002/tea.21417 <sub>[relevance 4/5]</sub>
- Ladogana, M., Loiodice, I., Dato, D., & Colangelo, C. (2018). L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public engagement. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt000013 <sub>[relevance 4/5]</sub>
- Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712 <sub>[relevance 4/5]</sub>
- Macale, C. (2025). A vocational education and training to tackle school drop-outs and promote citizenship through work. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17591 <sub>[relevance 4/5]</sub>
- Scacchetti, M., & Fantini, R. (2016). Argilla a Baiso (Reggio Emilia), tra problema e risorsa: un percorso didattico nella scuola secondaria di 1° grado. *Rendiconti online della Società Geologica Italiana*. https://doi.org/10.3301/rol.2016.75 <sub>[relevance 4/5]</sub>
- Agodi, S., Cristofaro, S., Noto, V., Prag, J., & Spampinato, D. (2017). Una collaborazione tra museo, enti di ricerca e scuola: l'epigrafia digitale e l'alternanza scuola lavoro. *Oxford University Research Archive (ORA) (University of Oxford)*. https://doi.org/10.6092/issn.2532-8816/7298 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T1 — IA nell'educazione e valutazione (6)</summary>

- carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25 <sub>[relevance 5/5]</sub>
- Dwivedi, Y. K., Kshetri, N., Hughes, L., Slade, E., Jeyaraj, A., Kar, A. K., Baabdullah, A. M., Koohang, A., Raghavan, V., Ahuja, M., Albanna, H., Albashrawi, M. A., Al-Busaidi, A. S., Balakrishnan, J., Barlette, Y., Basu, S., Bose, I., Brooks, L., Buhalis, D., … Wright, R. (2023). Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on opportunities, challenges and implications of generative conversational AI for research, practice and policy. *International Journal of Information Management*. https://doi.org/10.1016/j.ijinfomgt.2023.102642 <sub>[relevance 3/5]</sub>
- Chan, C. K. Y., & Hu, W. (2023). Students’ voices on generative AI: perceptions, benefits, and challenges in higher education. *International Journal of Educational Technology in Higher Education*. https://doi.org/10.1186/s41239-023-00411-8 <sub>[relevance 3/5]</sub>
- Holmes, W., Porayska‐Pomsta, K., Holstein, K., Sutherland, E., Baker, T. T., Shum, S. B., Santos, O. C., Rodrigo, M. M. T., Cukurova, M., Bittencourt, I. I., & Koedinger, K. R. (2021). Ethics of AI in Education: Towards a Community-Wide Framework. *International Journal of Artificial Intelligence in Education*. https://doi.org/10.1007/s40593-021-00239-1 <sub>[relevance 3/5]</sub>
- Nguyen, A., Ngo, H. N., Hong, Y., Dang, B., & Nguyen, B. T. (2022). Ethical principles for artificial intelligence in education. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11316-w <sub>[relevance 3/5]</sub>
- Bankins, S., Ocampo, A. C., Marrone, M., Restubog, S. L. D., & Woo, S. E. (2023). A multilevel review of artificial intelligence in organizations: Implications for organizational behavior research and practice. *Journal of Organizational Behavior*. https://doi.org/10.1002/job.2735 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T8 — Educazione interculturale e migrazioni (5)</summary>

- Mura, A., Tatulli, I., & Agrillo, F. (2021). Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione. *UNICA IRIS Institutional Research Information System (University of Cagliari)*. https://doi.org/10.14605/iss2022109 <sub>[relevance 5/5]</sub>
- Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894 <sub>[relevance 5/5]</sub>
- Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090 <sub>[relevance 4/5]</sub>
- Formenti, L. (2018). Esperti di incertezza: il tutor come connettore sistemico. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/189357 <sub>[relevance 4/5]</sub>
- Macale, C. (2025). A vocational education and training to tackle school drop-outs and promote citizenship through work. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17591 <sub>[relevance 4/5]</sub>

</details>

<details><summary>T7 — Sostenibilità (SDGs) ed economia verde (2)</summary>

- Scacchetti, M., & Fantini, R. (2016). Argilla a Baiso (Reggio Emilia), tra problema e risorsa: un percorso didattico nella scuola secondaria di 1° grado. *Rendiconti online della Società Geologica Italiana*. https://doi.org/10.3301/rol.2016.75 <sub>[relevance 4/5]</sub>
- Tiraboschi, M., & Seghezzi, F. (2016). Il Piano nazionale Industria 4.0: una lettura lavoristica. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.6092/issn.2421-2695/6493 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T9 — Storia dell'educazione e diritti (2)</summary>

- Ong, M., Smith, J. M., & Ko, L. (2017). Counterspaces for women of color in STEM higher education: Marginal and central spaces for persistence and success. *Journal of Research in Science Teaching*. https://doi.org/10.1002/tea.21417 <sub>[relevance 4/5]</sub>
- Agodi, S., Cristofaro, S., Noto, V., Prag, J., & Spampinato, D. (2017). Una collaborazione tra museo, enti di ricerca e scuola: l'epigrafia digitale e l'alternanza scuola lavoro. *Oxford University Research Archive (ORA) (University of Oxford)*. https://doi.org/10.6092/issn.2532-8816/7298 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T10 — Imprenditorialità educativa (1)</summary>

- Boldureanu, G., Ionescu, A. M., Bercu, A., Bedrule-Grigoruță, M. V., & Boldureanu, D. (2020). Entrepreneurship Education through Successful Entrepreneurial Models in Higher Education Institutions. *Sustainability*. https://doi.org/10.3390/su12031267 <sub>[relevance 4/5]</sub>

</details>

## Bibliografia in stile APA (relevance >= 3)

Ordine alfabetico per primo autore. I riferimenti sono costruiti dai metadati restituiti dai motori: **volume, fascicolo e pagine non sono disponibili** e vanno completati a mano prima della citazione in un testo pubblicato.

- Agodi, S., Cristofaro, S., Noto, V., Prag, J., & Spampinato, D. (2017). Una collaborazione tra museo, enti di ricerca e scuola: l'epigrafia digitale e l'alternanza scuola lavoro. *Oxford University Research Archive (ORA) (University of Oxford)*. https://doi.org/10.6092/issn.2532-8816/7298
- Annovazzi, C., Camussi, E., Meneghetti, D., Stiozzi, S. U., & Zuccoli, F. (2018). Orientamento e peer tutoring. Un processo pedagogico innovativo per facilitare e accompagnare l'avvio del percorso universitario. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/211877
- Bankins, S., Ocampo, A. C., Marrone, M., Restubog, S. L. D., & Woo, S. E. (2023). A multilevel review of artificial intelligence in organizations: Implications for organizational behavior research and practice. *Journal of Organizational Behavior*. https://doi.org/10.1002/job.2735
- Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712
- Bevilacqua, A., & Filippone, A. (2023). SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MODEL OF INNOVATIVE AND ORIENTATIVE TEACHING IN A FIRST LEVEL SECONDARY SCHOOL. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00276
- Boerchi, D., Benini, S., & Tacconi, S. (2024). Professione orientatore: analisi comparativa tra Italia e altre nazioni europee. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2024.2.303
- Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530
- Boldureanu, G., Ionescu, A. M., Bercu, A., Bedrule-Grigoruță, M. V., & Boldureanu, D. (2020). Entrepreneurship Education through Successful Entrepreneurial Models in Higher Education Institutions. *Sustainability*. https://doi.org/10.3390/su12031267
- Bonaiuti, G., Gobbo, G. D., & Torlone, F. (2020). Project design. Core contents for education and training professionals’ education. *Florence Research (University of Florence)*. https://doi.org/10.13128/form-9549
- Calvani, A. (2019). Evidence Based (Informed?) Education: neopositivismo ingenuo o opportunità epistemologica?. *Florence Research (University of Florence)*. https://doi.org/10.13128/formare-13259
- Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894
- Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635
- Capperucci, D. (2016). L’uso delle rubriche valutative per la certificazione delle competenze: il modello Va.R.C.Co. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1040215
- carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25
- Carreri, A., Gosetti, G., Poggio, B., & Zanoni, P. (2020). Lavoro e digitalizzazione: introduzione alla sezione monografica. *SOCIOLOGIA DEL LAVORO*. https://doi.org/10.3280/sl2020-158003
- Chan, C. K. Y., & Hu, W. (2023). Students’ voices on generative AI: perceptions, benefits, and challenges in higher education. *International Journal of Educational Technology in Higher Education*. https://doi.org/10.1186/s41239-023-00411-8
- Cucinotta, G. (2017). LA PERCEZIONE DELLA MOTIVAZIONE COME STRUMENTO GLOTTODIDATTICO. UNO STUDIO EMPIRICO TRA I DOCENTI DI LINGUE ITALIANI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/8803
- Deluigi, R. (2021). Le officine progettuali S-POT: laboratori per il design di servizi socioeducativi. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2021oa12113
- Dwivedi, Y. K., Kshetri, N., Hughes, L., Slade, E., Jeyaraj, A., Kar, A. K., Baabdullah, A. M., Koohang, A., Raghavan, V., Ahuja, M., Albanna, H., Albashrawi, M. A., Al-Busaidi, A. S., Balakrishnan, J., Barlette, Y., Basu, S., Bose, I., Brooks, L., Buhalis, D., … Wright, R. (2023). Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on opportunities, challenges and implications of generative conversational AI for research, practice and policy. *International Journal of Information Management*. https://doi.org/10.1016/j.ijinfomgt.2023.102642
- D’Agostino, S., & Vaccaro, S. (2021). L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata. *Sinappsi*. https://doi.org/10.53223/sinappsi_2021-02-6
- Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484
- Federighi, P. (2019). I contenuti core dell'offerta formativa dei Corsi di laurea in Scienze dell'educazione e della formazione. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1184961
- Fontana, M. (2018). Educare alla scelta della scuola secondaria di secondo grado e orientare per preparare al futuro. *International Journal of Developmental and Educational Psychology Revista INFAD de psicología*. https://doi.org/10.17060/ijodaep.2018.n1.v1.1182
- Formenti, L. (2018). Esperti di incertezza: il tutor come connettore sistemico. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/189357
- Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48
- Girelli, L., Alivernini, F., Salvatore, S., Cozzolino, M., Sibilio, M., & Lucidi, F. (2018). Affrontare i primi esami: motivazione, supporto all’autonomia e percezione di controllo predicono il rendimento degli studenti universitari del primo anno. *Journal of Educational Cultural and Psychological Studies (ECPS Journal)*. https://doi.org/10.7358/ecps-2018-018-gire
- Gobbo, G. D. (2020). Istruzione, formazione, lavoro: scenari complessi. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.550
- Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805
- Holmes, W., Porayska‐Pomsta, K., Holstein, K., Sutherland, E., Baker, T. T., Shum, S. B., Santos, O. C., Rodrigo, M. M. T., Cukurova, M., Bittencourt, I. I., & Koedinger, K. R. (2021). Ethics of AI in Education: Towards a Community-Wide Framework. *International Journal of Artificial Intelligence in Education*. https://doi.org/10.1007/s40593-021-00239-1
- Ladogana, M., Loiodice, I., Dato, D., & Colangelo, C. (2018). L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public engagement. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt000013
- Limone, P., Dipace, A., Bellini, C., & Campanaro, F. S. (2017). Professionalità emergenti nella società digitale: l’innovation designer. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1165565
- Macale, C. (2025). A vocational education and training to tackle school drop-outs and promote citizenship through work. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17591
- Margottini, M. (2017). Applicazione di strumenti per l’autovalutazione di strategie di apprendimento e prospettiva temporale in ambito universitario. *Journal of Educational Cultural and Psychological Studies (ECPS Journal)*. https://doi.org/10.7358/ecps-2017-015-marg
- Mura, A., Tatulli, I., & Agrillo, F. (2021). Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione. *UNICA IRIS Institutional Research Information System (University of Cagliari)*. https://doi.org/10.14605/iss2022109
- Nguyen, A., Ngo, H. N., Hong, Y., Dang, B., & Nguyen, B. T. (2022). Ethical principles for artificial intelligence in education. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11316-w
- Nirchi, S. (2025). Assessment and guidance: the central role of students. *Iris (Roma Tre University)*. https://doi.org/10.14668/qtimes_17433
- Ong, M., Smith, J. M., & Ko, L. (2017). Counterspaces for women of color in STEM higher education: Marginal and central spaces for persistence and success. *Journal of Research in Science Teaching*. https://doi.org/10.1002/tea.21417
- Pellerey, M. (2023). On competences, and in particular on personal competences often called soft skills: their role in the world of work. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-14185
- Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318
- Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033
- Salerni, A. (2016). Il tirocinio universitario come strumento orientativo/formativo. Il modello dei Corsi di laurea pedagogici della Sapienza (Università di Roma). *Revista Practicum*. https://doi.org/10.24310/revpracticumrep.v1i1.8258
- Scacchetti, M., & Fantini, R. (2016). Argilla a Baiso (Reggio Emilia), tra problema e risorsa: un percorso didattico nella scuola secondaria di 1° grado. *Rendiconti online della Società Geologica Italiana*. https://doi.org/10.3301/rol.2016.75
- Scierri, I. D. M., Toti, G., & Trapani, G. (2019). Didattica attiva e orientamento narrativo: un approccio integrato per favorire autostima, autoefficacia e resilienza. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/9192
- Sverdlik, A., Hall, N. C., McAlpine, L., & Hubbard, K. (2018). The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Completion, Achievement, and Well-Being. *International journal of doctoral studies*. https://doi.org/10.28945/4113
- Thornhill-Miller, B., Camarda, A., Mercier, M., Burkhardt, J., Morisseau, T., Bourgeois‐Bougrine, S., Vinchon, F., Hayek, S. E., Augereau-Landais, M., Mourey, F., Feybesse, C., Sundquist, D., & Lubart, T. (2023). Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Certification, and Promotion of 21st Century Skills for the Future of Work and Education. *Journal of Intelligence*. https://doi.org/10.3390/jintelligence11030054
- Tino, C., & Fedeli, M. (2019). L’Alternanza Scuola-Lavoro: uno studio qualitativo. *Research Padua  Archive (University of Padua)*. https://doi.org/10.13128/formare-17177
- Tiraboschi, M., & Seghezzi, F. (2016). Il Piano nazionale Industria 4.0: una lettura lavoristica. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.6092/issn.2421-2695/6493
- Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090
- Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546
- Wazlawick, P. (2016). Pensiero filosofico della Cultura Umanistica come pressupposto alla Pedagogia Ontopsicologica: resultati del percorso formativo dei giovani nell’educazione universitaria&lt;br&gt;Philosophical thought of Humanistic Culture as a prerequisite to Ontopsychological Pedagogy: the training of young people in higher education results you. *Saber Humano*. https://doi.org/10.18815/sh.2016v6n8.133

## Copertura

### Pertinenti per motore

| Motore | N | % |
|---|---|---|
| openalex | 50 | 100.0% |

### Autori più presenti tra i pertinenti (primi 25)

| Autore | Articoli |
|---|---|
| Gobbo, G. D. | 3 |
| Re, L. D. | 2 |
| Meneghetti, C. | 2 |
| Bonelli, R. | 2 |
| Hu, M. | 2 |
| Girelli, L. | 1 |
| Alivernini, F. | 1 |
| Salvatore, S. | 1 |
| Cozzolino, M. | 1 |
| Sibilio, M. | 1 |
| Lucidi, F. | 1 |
| Tiraboschi, M. | 1 |
| Seghezzi, F. | 1 |
| Calvani, A. | 1 |
| Tino, C. | 1 |
| Fedeli, M. | 1 |
| Cucinotta, G. | 1 |
| Bonaiuti, G. | 1 |
| Torlone, F. | 1 |
| Galeotti, G. | 1 |
| D’Agostino, S. | 1 |
| Vaccaro, S. | 1 |
| Frison, D. | 1 |
| Pellegrini, M. | 1 |
| Bevilacqua, A. | 1 |

### Incrocio metodologia × tema

Righe = metodologie, colonne = temi. Ogni articolo conta in tutte le combinazioni dei codici che gli sono stati assegnati.

| M \ T | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 1 | 3 | 4 | 3 | 2 | 1 | 1 | 1 |  |  |
| M2 | 2 |  | 2 | 2 | 1 | 1 |  | 1 |  | 1 |
| M3 |  |  |  |  |  |  |  |  |  |  |
| M4 |  | 7 | 2 | 1 | 3 | 3 | 1 | 1 | 1 |  |
| M5 |  |  |  | 1 |  | 1 |  | 1 |  |  |
| M6 | 3 | 4 | 10 | 1 | 4 |  |  | 1 |  |  |
| M7 |  |  |  |  |  |  |  |  |  |  |
| M8 | 2 | 7 | 5 | 6 | 5 | 6 | 1 | 1 | 2 |  |

Legenda: **M1** Review narrativa · **M2** Systematic review · **M3** Studio qualitativo · **M4** Azione di ricerca (Action research) · **M5** Analisi documentale/storica · **M6** Survey/questionario · **M7** Analisi bibliografica · **M8** Case study · **T1** IA nell'educazione e valutazione · **T2** Competenze trasversali (Soft Skills) · **T3** Orientamento scolastico e universitario · **T4** Alternanza Scuola-Lavoro (ASL) · **T5** Formazione docenti e tutoraggio · **T6** Inclusione e disabilità · **T7** Sostenibilità (SDGs) ed economia verde · **T8** Educazione interculturale e migrazioni · **T9** Storia dell'educazione e diritti · **T10** Imprenditorialità educativa

### Trend temporale dei pertinenti

| Anno | N |  |
|---|---|---|
| 2016 | 6 | ██████████████████████████████ |
| 2017 | 6 | ██████████████████████████████ |
| 2018 | 6 | ██████████████████████████████ |
| 2019 | 4 | ████████████████████ |
| 2020 | 6 | ██████████████████████████████ |
| 2021 | 6 | ██████████████████████████████ |
| 2022 | 1 | █████ |
| 2023 | 6 | ██████████████████████████████ |
| 2024 | 3 | ███████████████ |
| 2025 | 6 | ██████████████████████████████ |

## Articoli sul contesto italiano (relevance >= 3)

Selezione: motore `sbn` oppure marcatori del contesto italiano (Italia, scuola secondaria, PCTO, DM 328, MIUR, alternanza scuola-lavoro…) in titolo, abstract, rivista o query. Totale: **19**.

### Autori italiani più presenti

| Autore | Articoli |
|---|---|
| Re, L. D. | 2 |
| Bonelli, R. | 2 |
| Tiraboschi, M. | 1 |
| Seghezzi, F. | 1 |
| Calvani, A. | 1 |
| Tino, C. | 1 |
| Fedeli, M. | 1 |
| Cucinotta, G. | 1 |
| D’Agostino, S. | 1 |
| Vaccaro, S. | 1 |
| Meneghetti, C. | 1 |
| Feraco, T. | 1 |
| Scierri, I. D. M. | 1 |
| Toti, G. | 1 |
| Trapani, G. | 1 |
| Ladogana, M. | 1 |
| Loiodice, I. | 1 |
| Dato, D. | 1 |
| Colangelo, C. | 1 |
| Fontana, M. | 1 |
| Capobianco, R. | 1 |
| Bertuletti, P. | 1 |
| Ghitti, G. | 1 |
| Potestio, A. | 1 |
| Macale, C. | 1 |

### Per anno

| Anno | N |
|---|---|
| 2016 | 2 |
| 2017 | 2 |
| 2018 | 2 |
| 2019 | 3 |
| 2020 | 1 |
| 2021 | 2 |
| 2024 | 3 |
| 2025 | 4 |

### Bibliografia APA — contesto italiano

- Agodi, S., Cristofaro, S., Noto, V., Prag, J., & Spampinato, D. (2017). Una collaborazione tra museo, enti di ricerca e scuola: l'epigrafia digitale e l'alternanza scuola lavoro. *Oxford University Research Archive (ORA) (University of Oxford)*. https://doi.org/10.6092/issn.2532-8816/7298 <sub>[relevance 3/5]</sub>
- Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712 <sub>[relevance 4/5]</sub>
- Boerchi, D., Benini, S., & Tacconi, S. (2024). Professione orientatore: analisi comparativa tra Italia e altre nazioni europee. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2024.2.303 <sub>[relevance 5/5]</sub>
- Calvani, A. (2019). Evidence Based (Informed?) Education: neopositivismo ingenuo o opportunità epistemologica?. *Florence Research (University of Florence)*. https://doi.org/10.13128/formare-13259 <sub>[relevance 5/5]</sub>
- Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894 <sub>[relevance 5/5]</sub>
- Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635 <sub>[relevance 5/5]</sub>
- Cucinotta, G. (2017). LA PERCEZIONE DELLA MOTIVAZIONE COME STRUMENTO GLOTTODIDATTICO. UNO STUDIO EMPIRICO TRA I DOCENTI DI LINGUE ITALIANI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/8803 <sub>[relevance 3/5]</sub>
- D’Agostino, S., & Vaccaro, S. (2021). L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata. *Sinappsi*. https://doi.org/10.53223/sinappsi_2021-02-6 <sub>[relevance 4/5]</sub>
- Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484 <sub>[relevance 5/5]</sub>
- Fontana, M. (2018). Educare alla scelta della scuola secondaria di secondo grado e orientare per preparare al futuro. *International Journal of Developmental and Educational Psychology Revista INFAD de psicología*. https://doi.org/10.17060/ijodaep.2018.n1.v1.1182 <sub>[relevance 5/5]</sub>
- Ladogana, M., Loiodice, I., Dato, D., & Colangelo, C. (2018). L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public engagement. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt000013 <sub>[relevance 4/5]</sub>
- Macale, C. (2025). A vocational education and training to tackle school drop-outs and promote citizenship through work. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17591 <sub>[relevance 4/5]</sub>
- Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318 <sub>[relevance 5/5]</sub>
- Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033 <sub>[relevance 5/5]</sub>
- Scacchetti, M., & Fantini, R. (2016). Argilla a Baiso (Reggio Emilia), tra problema e risorsa: un percorso didattico nella scuola secondaria di 1° grado. *Rendiconti online della Società Geologica Italiana*. https://doi.org/10.3301/rol.2016.75 <sub>[relevance 4/5]</sub>
- Scierri, I. D. M., Toti, G., & Trapani, G. (2019). Didattica attiva e orientamento narrativo: un approccio integrato per favorire autostima, autoefficacia e resilienza. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/9192 <sub>[relevance 3/5]</sub>
- Tino, C., & Fedeli, M. (2019). L’Alternanza Scuola-Lavoro: uno studio qualitativo. *Research Padua  Archive (University of Padua)*. https://doi.org/10.13128/formare-17177 <sub>[relevance 4/5]</sub>
- Tiraboschi, M., & Seghezzi, F. (2016). Il Piano nazionale Industria 4.0: una lettura lavoristica. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.6092/issn.2421-2695/6493 <sub>[relevance 3/5]</sub>
- Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546 <sub>[relevance 5/5]</sub>

## Dizionario dei dati

| Colonna | Significato |
|---|---|
| engine | Motore che ha restituito il record: `openalex`, `crossref`, `semanticscholar` |
| query | Query che ha prodotto il record (un articolo può comparire sotto più query) |
| title, authors, year, journal, publisher | Metadati bibliografici come restituiti dal motore |
| type | Tipo di pubblicazione dichiarato dal motore |
| doi | DOI in forma di URL `https://doi.org/...`; se assente, la landing page |
| oa_status, oa_pdf_url | Stato open access e URL del PDF quando disponibile |
| citation_count | Citazioni ricevute secondo il motore di origine |
| relevance_score | Punteggio di rilevanza del motore (non comparabile fra motori) |
| abstract, keywords | Abstract e parole chiave, quando forniti dal motore |
| relevance | Pertinenza 1-5 assegnata dal modello locale (1 = non pertinente) |
| judgment | Motivazione in linguaggio naturale della valutazione |
| is_duplicate / duplicate_of | Doppione e indice di riga dell'articolo originale |
| issues | Problemi rilevati automaticamente sui metadati (vedi sopra) |
| methodology / topics | Codici di metodologia e tema; `n/d` = il modello non ha saputo classificare |

## Limiti noti e scelte metodologiche

- **Copertura non esaustiva.** OpenAlex applica un budget giornaliero (1000 crediti, 10 per ricerca, reset a mezzanotte UTC). Le query esaurite oltre la quota non hanno prodotto risultati e vanno rilanciate con `--resume`: l'elenco è nella sezione Fase 1.
- **Doppioni.** Rilevati per DOI identico o similarità del titolo >= 0.82. Sono marcati, non rimossi, ed ereditano la valutazione dell'originale. Titoli molto generici possono generare falsi positivi.
- **Record mal formati.** Segnalati in `issues` e mantenuti nel dataset. Le cause tipiche sono metadati incompleti alla fonte (abstract assente in Crossref, autori non normalizzati) e non errori della pipeline.
- **Pertinenza automatica.** Assegnata da un modello linguistico locale, non da revisione umana: va usata per ordinare e filtrare, non come giudizio definitivo. Il modello valuta solo titolo, abstract, anno e keywords: i record senza abstract sono valutati su informazione parziale.
- **Categorie emergenti.** Metodologie e temi non vengono da uno schema predefinito: sono individuati dal modello su un campione stratificato per query, quindi i codici `M*`/`T*` valgono solo dentro questo dataset e cambiano se la pipeline viene rilanciata.
- **Selezione per la categorizzazione.** Solo articoli con `relevance >= 2` e non doppioni; gli altri restano nel CSV con le colonne `methodology`/`topics` vuote.

## File della pipeline

| File | Contenuto |
|---|---|
| `results_sample.checked.categorized.csv` | dataset analizzato in questo rapporto |
| `report_results_sample.md` | questo rapporto |

