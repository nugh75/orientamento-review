# Rapporto ricerca bibliografica

**Generato**: 23/07/2026 16:20  
**Dataset**: `results_queries_osservatorio.checked.categorized.csv`  
**Articoli totali**: 3922  

## In sintesi

Su **3922** record raccolti (1815 doppioni), **162** risultano pertinenti all'orientamento (relevance ≥ 3), di cui **118** molto pertinenti (≥ 4). Gli articoli riferiti al **contesto italiano** sono **39**.  
Provenienza dei pertinenti: openalex 154, crossref 8.  
Temi dominanti: Orientamento scolastico e universitario (134), Sostenibilità (SDGs) ed economia verde (39), IA nell'educazione e valutazione (29), Competenze trasversali (Soft Skills) (22).  
Autori più presenti: Re, L. D. (4), Rossier, J. (4), Gobbo, G. D. (3), carlo, D. (3), Wang, M. (3).  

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
| openalex | 3749 | 95.6% |
| crossref | 173 | 4.4% |

### Query più produttive (prime 25)

| Query | N |
|---|---|
| didattica orientativa | 85 |
| orientamento universitario | 71 |
| orientamento formativo | 64 |
| competenze orientative | 62 |
| orientamento scolastico | 58 |
| linee guida orientamento | 57 |
| career guidance Italy school | 50 |
| career guidance competencies education | 50 |
| career counseling intervention effectiveness | 50 |
| career adaptability education | 50 |
| career decision-making self-efficacy | 50 |
| career management skills employability | 50 |
| Life Design career counseling | 50 |
| Social Cognitive Career Theory intervention | 50 |
| soft skills higher education assessment | 50 |
| 21st century skills education framework | 50 |
| employability skills graduates | 50 |
| ESCO competencies validation | 50 |
| school guidance educational choice | 50 |
| educational guidance secondary school | 50 |
| career education school intervention | 50 |
| school-to-work transition guidance | 50 |
| vocational guidance secondary education | 50 |
| career indecision students counseling | 50 |
| university choice career guidance | 50 |

### Copertura dei metadati

| Campo | Presente | % |
|---|---|---|
| DOI | 3913 | 99.8% |
| PDF open access | 3874 | 98.8% |
| Abstract | 3384 | 86.3% |

Citazioni: media **1001.0**, mediana **554**, massimo **31506**

### Distribuzione per anno

| Anno | N |
|---|---|
| 2010 | 28 |
| 2011 | 33 |
| 2012 | 27 |
| 2013 | 37 |
| 2014 | 32 |
| 2015 | 36 |
| 2016 | 337 |
| 2017 | 399 |
| 2018 | 411 |
| 2019 | 441 |
| 2020 | 608 |
| 2021 | 326 |
| 2022 | 335 |
| 2023 | 479 |
| 2024 | 238 |
| 2025 | 108 |
| 2026 | 47 |

### Tipologia di pubblicazione

| Tipo | N | % |
|---|---|---|
| article | 3476 | 88.6% |
| journal-article | 173 | 4.4% |
| book | 119 | 3.0% |
| book-chapter | 76 | 1.9% |
| other | 38 | 1.0% |
| dissertation | 22 | 0.6% |
| conference-paper | 17 | 0.4% |
| preprint | 1 | 0.0% |

## Fase 2 — Controllo AI

### Pertinenza (1 = non pertinente, 5 = molto pertinente)

| Relevance | N | % |
|---|---|---|
| 1 | 3439 | 87.7% |
| 2 | 215 | 5.5% |
| 3 | 79 | 2.0% |
| 4 | 86 | 2.2% |
| 5 | 103 | 2.6% |

Pertinenti (>= 3): **268** (6.8%)  

### Doppioni: 1815 (46.3%)

Rilevati per DOI identico o titolo simile (soglia 0.82). I doppioni ereditano la valutazione dell'articolo originale e non vengono rivalutati.

<details><summary>Elenco completo dei doppioni</summary>

| Riga | Duplicato di | Titolo |
|---|---|---|
| 83 | 78 | Assessment and guidance: the central role of students |
| 100 | 0 | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDIMENTO, INSEGNAMENTO,… |
| 106 | 3 | ESPLORARE LE LINGUE IN CLASSE. STRUMENTI E RISORSE PER UN LABORATORIO DI "ÉVEIL … |
| 110 | 8 | Il metodo di studio come «prima misura compensativa» per l’inclusione degli alli… |
| 112 | 9 | Educazione ed innovazione sociale. L’apprendimento trasformativo nella formazion… |
| 114 | 10 | L’Alternanza Scuola-Lavoro: uno studio qualitativo |
| 121 | 16 | I laboratori online per l’apprendimento scientifico: sintesi delle evidenze |
| 124 | 19 | Education professionals’ training in relation to learning objectives and learnin… |
| 126 | 20 | Patrimonio culturale e work-related learning.Un laboratorio per le career manage… |
| 136 | 52 | Verso un modello di self-directed career management: una proposta di tirocinio d… |
| 139 | 32 | Progetti e luoghi nella riorganizzazione dei servizi di welfare. Una sperimentaz… |
| 141 | 33 | Il docente inclusivo tra bisogni formativi e pratiche didattiche. Un’indagine em… |
| 150 | 1 | Affrontare i primi esami: motivazione, supporto all’autonomia e percezione di co… |
| 152 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 153 | 6 | Richiedenti asilo e sapere antropologico |
| 154 | 8 | Il metodo di studio come «prima misura compensativa» per l’inclusione degli alli… |
| 155 | 111 | Adolescenti al tempo del Covid-19: una riflessione sul significato di vivere “at… |
| 156 | 9 | Educazione ed innovazione sociale. L’apprendimento trasformativo nella formazion… |
| 157 | 10 | L’Alternanza Scuola-Lavoro: uno studio qualitativo |
| 158 | 12 | Project design. Core contents for education and training professionals’ educatio… |
| 159 | 14 | Sustainability mindset: a challenge for educational professions? |
| 160 | 120 | Appraisals in Italy Identity, contents, prospects |
| 161 | 15 | Soft skills and general education |
| 165 | 17 | Destrutturare l’aula, ma con metodo: spazi e orizzonti epistemologici per una di… |
| 166 | 18 | Narrazioni tossiche e dialogo interculturale |
| 167 | 19 | Education professionals’ training in relation to learning objectives and learnin… |
| 168 | 20 | Patrimonio culturale e work-related learning.Un laboratorio per le career manage… |
| 172 | 128 | Quale pedagogia per le famiglie contemporanee? |
| 173 | 22 | La biografia nella storiografia e nella storiografia dell’educazione. Linee evol… |
| 174 | 23 | PSICOLOGIA DELLE MENTI ASSOCIATE - Le letture di Carlo Cattaneo allâ€™Istituto L… |
| 175 | 24 | L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata |
| 176 | 25 | Le dimensioni dell’innovazione: Un framework per la valutazione dei processi di … |
| 177 | 132 | Cultura 3.0: un nuovo paradigma di creazione del valore |
| 178 | 133 | Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazio… |
| 180 | 52 | Verso un modello di self-directed career management: una proposta di tirocinio d… |
| 182 | 137 | Adult Education Perspectives in a Changing World: from the Learning to the Job C… |
| 183 | 30 | Studenti svantaggiati e fattori di promozione della resilienza |
| 185 | 33 | Il docente inclusivo tra bisogni formativi e pratiche didattiche. Un’indagine em… |
| 187 | 144 | Mappe concettuali, flussi di conoscenza e sviluppo professionale continuo |
| 189 | 35 | Technological innovation in the Italian school. A critical and historical analys… |
| 191 | 37 | Gli studenti universitari tra formazione e ricerca. Il contributo della didattic… |
| 192 | 148 | Chiarimenti pontifici sul “processus brevior”. Riflessioni alla luce del Discors… |
| 193 | 39 | Cambiare la scuola: l'innovazione dal punto di vista degli studenti |
| 195 | 41 | Gioco e disabilità: l’ICF-CY nella progettazione didattica inclusiva nel nido e … |
| 198 | 44 | Il diritto delle bambine all’istruzione sulle pagine di due riviste dell’inizio … |
| 199 | 45 | PER UN’EDUCAZIONE LINGUISTICA PLURALE: LA FORMAZIONE DEGLI INSEGNANTI IN UN’OTTI… |
| 200 | 1 | Affrontare i primi esami: motivazione, supporto all’autonomia e percezione di co… |
| 201 | 151 | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUMENTI PER UNA GLOTTODI… |
| 202 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 205 | 12 | Project design. Core contents for education and training professionals’ educatio… |
| 206 | 120 | Appraisals in Italy Identity, contents, prospects |
| 207 | 163 | Verso la professione psicologica, tra confini incerti e trasformazioni possibili |
| 208 | 19 | Education professionals’ training in relation to learning objectives and learnin… |
| 210 | 171 | Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il T… |
| 211 | 21 | L’Italia in Italia (e fuori d’Italia): processi di canonizzazione nell’insegname… |
| 213 | 27 | RICERCA LINGUISTICA E IMPEGNO CIVILE IN TULLIO DE MAURO: UN INTRECCIO INESTRICAB… |
| 215 | 133 | Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazio… |
| 217 | 52 | Verso un modello di self-directed career management: una proposta di tirocinio d… |
| 218 | 181 | Terza Missione, Comunicazione, e Biblioteche accademiche |
| 219 | 137 | Adult Education Perspectives in a Changing World: from the Learning to the Job C… |
| 220 | 184 | Come costruire un Syllabus Learner-centred? Creazione e Validazione di una Rubri… |
| 221 | 33 | Il docente inclusivo tra bisogni formativi e pratiche didattiche. Un’indagine em… |
| 224 | 186 | Le officine progettuali S-POT: laboratori per il design di servizi socioeducativ… |
| 225 | 34 | “Testi digitali interattivi” per il recupero nella matematica nel progetto per l… |
| 227 | 37 | Gli studenti universitari tra formazione e ricerca. Il contributo della didattic… |
| 229 | 194 | I contenuti core dell'offerta formativa dei Corsi di laurea in Scienze dell'educ… |
| 233 | 43 | Prime osservazioni su «Ars dictaminis», cultura volgare e distribuzione sociale … |
| 234 | 197 | Pensiero filosofico della Cultura Umanistica come pressupposto alla Pedagogia On… |
| 239 | 49 | Dalla legge n. 1044/71 al sistema integrato “zerosei”: evoluzione storico-legisl… |
| 250 | 61 | Il tirocinio universitario come strumento orientativo/formativo. Il modello dei … |
| 252 | 97 | A vocational education and training to tackle school drop-outs and promote citiz… |
| 258 | 0 | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDIMENTO, INSEGNAMENTO,… |
| 262 | 151 | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUMENTI PER UNA GLOTTODI… |
| 263 | 104 | Migrants and italian inner areas for an anti-fragility strategy [Migranti e aree… |
| 264 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 265 | 203 | La lingua italiana in una prospettiva di genere |
| 267 | 6 | Richiedenti asilo e sapere antropologico |
| 268 | 7 | Evidence Based (Informed?) Education: neopositivismo ingenuo o opportunità epist… |
| 269 | 8 | Il metodo di studio come «prima misura compensativa» per l’inclusione degli alli… |
| 270 | 9 | Educazione ed innovazione sociale. L’apprendimento trasformativo nella formazion… |
| 272 | 10 | L’Alternanza Scuola-Lavoro: uno studio qualitativo |
| 273 | 116 | A new paradigm for sustainable forest management: closeR to nature forest manage… |
| 274 | 12 | Project design. Core contents for education and training professionals’ educatio… |
| 275 | 13 | Nuove Segnalazioni Floristiche Italiane 3. Flora vascolare (010-021) |
| 276 | 14 | Sustainability mindset: a challenge for educational professions? |
| 280 | 164 | Una collaborazione tra museo, enti di ricerca e scuola: l'epigrafia digitale e l… |
| 282 | 20 | Patrimonio culturale e work-related learning.Un laboratorio per le career manage… |
| 284 | 209 | Grammatica inclusiva in italiano |
| 286 | 22 | La biografia nella storiografia e nella storiografia dell’educazione. Linee evol… |
| 287 | 23 | PSICOLOGIA DELLE MENTI ASSOCIATE - Le letture di Carlo Cattaneo allâ€™Istituto L… |
| 288 | 131 | Impresa sociale e creazione di valore: una tassonomia dei modelli di misurazione… |
| 290 | 212 | LE LINGUE DEI SEGNI NEL “VOLUME COMPLEMENTARE” E L’INSEGNAMENTO DELLA LIS NELLE … |
| 291 | 26 | I TEST LINGUISTICI PER L’INTEGRAZIONE E LA CITTADINANZA: ALCUNE RIFLESSIONI SUL … |
| 292 | 133 | Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazio… |
| 293 | 179 | L’ équipe educativa responsabile e il ruolo formativo del coordinatore pedagogic… |
| 294 | 29 | Aspetti individuali, interpersonali e sociali del bullismo etnico: studio su un … |
| 296 | 134 | Un approccio sistemico alla teoria della creazione di valore sostenibile: un mod… |
| 298 | 181 | Terza Missione, Comunicazione, e Biblioteche accademiche |
| 299 | 137 | Adult Education Perspectives in a Changing World: from the Learning to the Job C… |
| 304 | 31 | LA STAMPA PEDAGOGICA E SCOLASTICA IN ITALIA TRA OTTO E NOVECENTO |
| 305 | 32 | Progetti e luoghi nella riorganizzazione dei servizi di welfare. Una sperimentaz… |
| 306 | 184 | Come costruire un Syllabus Learner-centred? Creazione e Validazione di una Rubri… |
| 307 | 33 | Il docente inclusivo tra bisogni formativi e pratiche didattiche. Un’indagine em… |
| 330 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 361 | 310 | The Lancet Commission on global mental health and sustainable development |
| 365 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 368 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 376 | 320 | The German Socio-Economic Panel (SOEP) |
| 380 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 382 | 325 | Integration of oncology and palliative care: a Lancet Oncology Commission |
| 389 | 329 | Mastering digital transformation: The nexus between leadership, agility, and dig… |
| 392 | 330 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 405 | 336 | Crafting usable knowledge for sustainable development |
| 406 | 337 | The Multiple Dimensions of Gender Stereotypes: A Current Look at Men’s and Women… |
| 409 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 411 | 310 | The Lancet Commission on global mental health and sustainable development |
| 418 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 422 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 423 | 317 | American Society of Hematology 2019 guidelines for immune thrombocytopenia |
| 424 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 425 | 372 | Cardiovascular Health in African Americans: A Scientific Statement From the Amer… |
| 432 | 412 | Editor's Choice – 2017 ESC Guidelines on the Diagnosis and Treatment of Peripher… |
| 433 | 321 | Global kidney health 2017 and beyond: a roadmap for closing gaps in care, resear… |
| 436 | 324 | Distress Management, Version 3.2019, NCCN Clinical Practice Guidelines in Oncolo… |
| 447 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 449 | 331 | Towards the elimination of chronic obstructive pulmonary disease: a Lancet Commi… |
| 456 | 404 | Females with ADHD: An expert consensus statement taking a lifespan approach prov… |
| 460 | 360 | Artificial Intelligence in Education: A Review |
| 464 | 367 | International principles and standards for the practice of ecological restoratio… |
| 466 | 369 | A comprehensive AI policy education framework for university teaching and learni… |
| 467 | 373 | How Technology Is Changing Work and Organizations |
| 470 | 427 | Job Demands–Resources theory and self-regulation: new explanations and remedies … |
| 472 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 474 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 478 | 329 | Mastering digital transformation: The nexus between leadership, agility, and dig… |
| 485 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 493 | 398 | Teachers’ AI digital competencies and twenty-first century skills in the post-pa… |
| 494 | 399 | A multilevel review of artificial intelligence in organizations: Implications fo… |
| 496 | 400 | Forms of graduate capital and their relationship to graduate employability |
| 503 | 407 | Digital Economy as a Factor in the Technological Development of the Mineral Sect… |
| 505 | 339 | Developments in Trait Emotional Intelligence Research |
| 508 | 458 | Job demands–resources theory: Taking stock and looking forward. |
| 510 | 408 | Global incidence, prevalence, years lived with disability (YLDs), disability-adj… |
| 511 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 512 | 410 | Understanding the burnout experience: recent research and its implications for p… |
| 513 | 310 | The Lancet Commission on global mental health and sustainable development |
| 514 | 413 | Interventions for preventing obesity in children |
| 515 | 461 | A Review of Self-regulated Learning: Six Models and Four Directions for Research |
| 518 | 414 | 2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibri… |
| 519 | 364 | Students’ voices on generative AI: perceptions, benefits, and challenges in high… |
| 520 | 462 | A Step-by-Step Process of Thematic Analysis to Develop a Conceptual Model in Qua… |
| 521 | 417 | Latent profile analysis: A review and “how to” guide of its application within v… |
| 523 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 524 | 419 | Executive Leadership and Physician Well-being |
| 525 | 366 | The World Health Organization (WHO) approach to healthy ageing |
| 528 | 420 | COVID-19 and the workplace: Implications, issues, and insights for future resear… |
| 530 | 367 | International principles and standards for the practice of ecological restoratio… |
| 531 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 535 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 538 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 540 | 373 | How Technology Is Changing Work and Organizations |
| 541 | 426 | Clinical practice guidelines for the care of girls and women with Turner syndrom… |
| 544 | 427 | Job Demands–Resources theory and self-regulation: new explanations and remedies … |
| 547 | 428 | Application of Artificial Intelligence-Based Technologies in the Healthcare Indu… |
| 548 | 429 | Applying the Job Demands-Resources model |
| 549 | 430 | Implementation Mapping: Using Intervention Mapping to Develop Implementation Str… |
| 550 | 431 | Prioritizing the Mental Health and Well-Being of Healthcare Workers: An Urgent G… |
| 551 | 471 | New Era of Artificial Intelligence in Education: Towards a Sustainable Multiface… |
| 552 | 321 | Global kidney health 2017 and beyond: a roadmap for closing gaps in care, resear… |
| 555 | 435 | Stigma in health facilities: why it matters and how we can change it |
| 556 | 324 | Distress Management, Version 3.2019, NCCN Clinical Practice Guidelines in Oncolo… |
| 558 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 560 | 374 | Ethical principles for artificial intelligence in education |
| 561 | 429 | Applying the Job Demands-Resources model |
| 563 | 378 | Innovation in education: what works, what doesn’t, and what to do about it? |
| 565 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 566 | 475 | Sustainable careers: Towards a conceptual model |
| 567 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 568 | 387 | Aligning teacher competence frameworks to 21st century challenges: The case for … |
| 569 | 477 | The Challenges of Online Learning: Supporting and Engaging the Isolated Learner |
| 570 | 481 | Work Flexibility, Job Satisfaction, and Job Performance among Romanian Employees… |
| 571 | 482 | The Role and Impact of Industry 4.0 and the Internet of Things on the Business S… |
| 573 | 330 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 574 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 575 | 398 | Teachers’ AI digital competencies and twenty-first century skills in the post-pa… |
| 576 | 400 | Forms of graduate capital and their relationship to graduate employability |
| 577 | 402 | The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Compl… |
| 578 | 404 | Females with ADHD: An expert consensus statement taking a lifespan approach prov… |
| 581 | 339 | Developments in Trait Emotional Intelligence Research |
| 593 | 351 | War of the chatbots: Bard, Bing Chat, ChatGPT, Ernie and beyond. The new AI gold… |
| 598 | 356 | Diversity in the Economics Profession: A New Attack on an Old Problem |
| 608 | 408 | Global incidence, prevalence, years lived with disability (YLDs), disability-adj… |
| 609 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 610 | 410 | Understanding the burnout experience: recent research and its implications for p… |
| 612 | 310 | The Lancet Commission on global mental health and sustainable development |
| 613 | 412 | 2017 ESC Guidelines on the Diagnosis and Treatment of Peripheral Arterial Diseas… |
| 615 | 413 | Interventions for preventing obesity in children |
| 616 | 414 | 2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibri… |
| 617 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 618 | 416 | The Effects of Exposure to Better Neighborhoods on Children: New Evidence from t… |
| 619 | 312 | Practice guideline update summary: Mild cognitive impairment [RETIRED] |
| 620 | 417 | Latent profile analysis: A review and “how to” guide of its application within v… |
| 621 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 622 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 623 | 419 | Executive Leadership and Physician Well-being |
| 624 | 420 | COVID-19 and the workplace: Implications, issues, and insights for future resear… |
| 625 | 421 | EASL Clinical Practice Guidelines: The diagnosis and management of patients with… |
| 627 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 628 | 317 | American Society of Hematology 2019 guidelines for immune thrombocytopenia |
| 629 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 631 | 372 | Cardiovascular Health in African Americans: A Scientific Statement From the Amer… |
| 632 | 426 | Clinical practice guidelines for the care of girls and women with Turner syndrom… |
| 633 | 427 | Job Demands–Resources theory and self-regulation: new explanations and remedies … |
| 634 | 428 | Application of Artificial Intelligence-Based Technologies in the Healthcare Indu… |
| 635 | 430 | Implementation Mapping: Using Intervention Mapping to Develop Implementation Str… |
| 636 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 637 | 431 | Prioritizing the Mental Health and Well-Being of Healthcare Workers: An Urgent G… |
| 638 | 432 | Editor's Choice – 2017 ESC Guidelines on the Diagnosis and Treatment of Peripher… |
| 639 | 321 | Global kidney health 2017 and beyond: a roadmap for closing gaps in care, resear… |
| 640 | 379 | COVID-19 and digital disruption in UK universities: afflictions and affordances … |
| 641 | 322 | Psychological impacts from COVID-19 among university students: Risk factors acro… |
| 642 | 434 | 2018 AHA/ACC/AACVPR/AAPA/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Ma… |
| 643 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 644 | 435 | Stigma in health facilities: why it matters and how we can change it |
| 645 | 324 | Distress Management, Version 3.2019, NCCN Clinical Practice Guidelines in Oncolo… |
| 646 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 647 | 437 | 2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibri… |
| 648 | 438 | Mathematics Anxiety: What Have We Learned in 60 Years? |
| 649 | 439 | Lower Extremity Peripheral Artery Disease: Contemporary Epidemiology, Management… |
| 650 | 440 | Recommendations From the 2023 International Evidence-based Guideline for the Ass… |
| 652 | 441 | Practice guideline update recommendations summary: Disorders of consciousness |
| 654 | 442 | Impact of Social Isolation Due to COVID-19 on Health in Older People: Mental and… |
| 655 | 443 | International HRM insights for navigating the COVID-19 pandemic: Implications fo… |
| 656 | 391 | Systematically reviewing remote e-workers’ well-being at work: a multidimensiona… |
| 658 | 458 | Job demands–resources theory: Taking stock and looking forward. |
| 659 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 660 | 410 | Understanding the burnout experience: recent research and its implications for p… |
| 661 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 663 | 310 | The Lancet Commission on global mental health and sustainable development |
| 664 | 413 | Interventions for preventing obesity in children |
| 665 | 461 | A Review of Self-regulated Learning: Six Models and Four Directions for Research |
| 666 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 667 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 668 | 416 | The Effects of Exposure to Better Neighborhoods on Children: New Evidence from t… |
| 669 | 559 | Automation and New Tasks: How Technology Displaces and Reinstates Labor |
| 670 | 417 | Latent profile analysis: A review and “how to” guide of its application within v… |
| 672 | 522 | A conceptual framework for integrated STEM education |
| 673 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 674 | 526 | Teacher Self-Efficacy and Its Effects on Classroom Processes, Student Academic A… |
| 677 | 420 | COVID-19 and the workplace: Implications, issues, and insights for future resear… |
| 678 | 529 | Job Demands–Resources Theory: Ten Years Later |
| 680 | 533 | Active learning narrows achievement gaps for underrepresented students in underg… |
| 682 | 534 | Advances in Social Media Research: Past, Present and Future |
| 684 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 687 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 690 | 427 | Job Demands–Resources theory and self-regulation: new explanations and remedies … |
| 691 | 374 | Ethical principles for artificial intelligence in education |
| 694 | 430 | Implementation Mapping: Using Intervention Mapping to Develop Implementation Str… |
| 695 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 698 | 378 | Innovation in education: what works, what doesn’t, and what to do about it? |
| 700 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 702 | 383 | Connecting Competences and Pedagogical Approaches for Sustainable Development in… |
| 703 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 704 | 385 | The impact of simulation-based training in medical education: A review |
| 705 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 706 | 438 | Mathematics Anxiety: What Have We Learned in 60 Years? |
| 709 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 710 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 711 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 713 | 412 | 2017 ESC Guidelines on the Diagnosis and Treatment of Peripheral Arterial Diseas… |
| 716 | 413 | Interventions for preventing obesity in children |
| 717 | 362 | The Gender Wage Gap: Extent, Trends, and Explanations |
| 721 | 559 | Automation and New Tasks: How Technology Displaces and Reinstates Labor |
| 725 | 719 | 2019 American College of Rheumatology/Arthritis Foundation Guideline for the Man… |
| 733 | 533 | Active learning narrows achievement gaps for underrepresented students in underg… |
| 734 | 465 | A survey on large language model based autonomous agents |
| 736 | 537 | Towards the sustainable discovery and development of new antibiotics |
| 746 | 374 | Ethical principles for artificial intelligence in education |
| 755 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 759 | 758 | 2016 ESC Guidelines for the management of atrial fibrillation developed in colla… |
| 760 | 458 | Job demands–resources theory: Taking stock and looking forward. |
| 763 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 766 | 723 | Brave new world: service robots in the frontline |
| 768 | 727 | A Metaverse: Taxonomy, Components, Applications, and Open Challenges |
| 771 | 419 | Executive Leadership and Physician Well-being |
| 774 | 675 | The Growing Importance of Social Skills in the Labor Market* |
| 778 | 315 | Fertility, mortality, migration, and population scenarios for 195 countries and … |
| 786 | 685 | The Cognitive Affective Model of Immersive Learning (CAMIL): a Theoretical Resea… |
| 788 | 537 | Towards the sustainable discovery and development of new antibiotics |
| 789 | 738 | Ultra‐processed foods and the nutrition transition: Global, regional and nationa… |
| 791 | 468 | Investigating the emerging COVID-19 research trends in the field of business and… |
| 794 | 744 | What Drives the Implementation of Industry 4.0? The Role of Opportunities and Ch… |
| 798 | 375 | Ending the neglect of global oral health: time for radical action |
| 800 | 756 | Sandy coastlines under threat of erosion |
| 803 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 804 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 808 | 559 | Automation and New Tasks: How Technology Displaces and Reinstates Labor |
| 812 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 813 | 378 | Innovation in education: what works, what doesn’t, and what to do about it? |
| 814 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 815 | 475 | Sustainable careers: Towards a conceptual model |
| 817 | 477 | The Challenges of Online Learning: Supporting and Engaging the Isolated Learner |
| 821 | 572 | The impact of entrepreneurship education, entrepreneurial self-efficacy and gend… |
| 822 | 330 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 823 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 824 | 398 | Teachers’ AI digital competencies and twenty-first century skills in the post-pa… |
| 825 | 400 | Forms of graduate capital and their relationship to graduate employability |
| 826 | 402 | The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Compl… |
| 827 | 579 | Identity Under Construction: How Individuals Come to Define Themselves in Organi… |
| 830 | 582 | Dependence and precarity in the platform economy |
| 832 | 583 | Does entrepreneurship education in the first year of higher education develop en… |
| 833 | 584 | The Participation of People with Disabilities in the Workplace Across the Employ… |
| 834 | 585 | Neurodiversity at work: a biopsychosocial model and the impact on working adults |
| 835 | 586 | Limitations of human capital theory |
| 836 | 587 | Sixth European Working Conditions Survey – Overview Report |
| 837 | 589 | EDUCATIONAL CHALLENGES IN 21ST CENTURY AND SUSTAINABLE DEVELOPMENT |
| 839 | 590 | <scp>AI</scp>‐driven adaptive learning for sustainable educational transformatio… |
| 840 | 591 | Whitened Résumés |
| 841 | 592 | Discourses of artificial intelligence in higher education: a critical literature… |
| 842 | 351 | War of the chatbots: Bard, Bing Chat, ChatGPT, Ernie and beyond. The new AI gold… |
| 843 | 594 | Disability and employment – overview and highlights |
| 844 | 595 | Cultural Proximity and Loan Outcomes |
| 847 | 356 | Diversity in the Economics Profession: A New Attack on an Old Problem |
| 849 | 602 | Interdisciplinary engineering education: A review of vision, teaching, and suppo… |
| 851 | 603 | Higher Education Future in the Era of Digital Transformation |
| 852 | 605 | Health-Related Behaviors by Urban-Rural County Classification — United States, 2… |
| 855 | 606 | Rethinking higher education and its relationship with social inequalities: past … |
| 856 | 607 | Impact of Personality Traits and Entrepreneurship Education on Entrepreneurial I… |
| 915 | 732 | 2016 European Guidelines on cardiovascular disease prevention in clinical practi… |
| 917 | 761 | ChatGPT for good? On opportunities and challenges of large language models for e… |
| 918 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 921 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 922 | 310 | The Lancet Commission on global mental health and sustainable development |
| 923 | 715 | Dementia prevention, intervention, and care: 2024 report of the Lancet standing … |
| 924 | 614 | Characterising and justifying sample size sufficiency in interview-based studies… |
| 925 | 413 | Interventions for preventing obesity in children |
| 926 | 362 | The Gender Wage Gap: Extent, Trends, and Explanations |
| 928 | 913 | Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and… |
| 930 | 459 | Metaverse beyond the hype: Multidisciplinary perspectives on emerging challenges… |
| 934 | 719 | 2019 American College of Rheumatology/Arthritis Foundation Guideline for the Man… |
| 936 | 312 | Practice guideline update summary: Mild cognitive impairment [RETIRED] |
| 945 | 914 | Global, regional, and national burden of migraine and tension-type headache, 199… |
| 946 | 725 | 2019 American College of Rheumatology/Arthritis Foundation Guideline for the Man… |
| 949 | 417 | Latent profile analysis: A review and “how to” guide of its application within v… |
| 951 | 809 | Exploring the impact of artificial intelligence on teaching and learning in high… |
| 953 | 727 | A Metaverse: Taxonomy, Components, Applications, and Open Challenges |
| 956 | 769 | The technology acceptance model (TAM): A meta-analytic structural equation model… |
| 957 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 958 | 908 | Global, regional, and national incidence, prevalence, and years lived with disab… |
| 959 | 910 | The Use of Cronbach’s Alpha When Developing and Reporting Research Instruments i… |
| 960 | 911 | 2019 ESC/EAS Guidelines for the management of dyslipidaemias: <i>lipid modificat… |
| 961 | 914 | Global, regional, and national burden of stroke and its risk factors, 1990–2019:… |
| 962 | 908 | Global, regional, and national incidence, prevalence, and years lived with disab… |
| 963 | 913 | Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and… |
| 964 | 914 | Global, regional, and national burden of chronic kidney disease, 1990–2017: a sy… |
| 965 | 915 | 2016 European Guidelines on cardiovascular disease prevention in clinical practi… |
| 966 | 916 | 2021 ESC/EACTS Guidelines for the management of valvular heart disease |
| 967 | 761 | ChatGPT for good? On opportunities and challenges of large language models for e… |
| 969 | 360 | Artificial Intelligence in Education: A Review |
| 970 | 310 | The Lancet Commission on global mental health and sustainable development |
| 971 | 715 | Dementia prevention, intervention, and care: 2024 report of the Lancet standing … |
| 972 | 614 | Characterising and justifying sample size sufficiency in interview-based studies… |
| 974 | 413 | Interventions for preventing obesity in children |
| 975 | 362 | The Gender Wage Gap: Extent, Trends, and Explanations |
| 977 | 928 | Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and… |
| 980 | 931 | The use of focus group discussion methodology: Insights from two decades of appl… |
| 981 | 932 | Traumatic brain injury: integrated approaches to improve prevention, clinical ca… |
| 982 | 933 | Estimating the true global burden of mental illness |
| 983 | 719 | 2019 American College of Rheumatology/Arthritis Foundation Guideline for the Man… |
| 984 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 985 | 935 | Prevention and treatment of low back pain: evidence, challenges, and promising d… |
| 986 | 312 | Practice guideline update summary: Mild cognitive impairment [RETIRED] |
| 987 | 937 | Global mortality associated with 33 bacterial pathogens in 2019: a systematic an… |
| 988 | 938 | Global fatal landslide occurrence from 2004 to 2016 |
| 991 | 942 | Colorectal cancer screening for average‐risk adults: 2018 guideline update from … |
| 992 | 943 | Cognitive Architecture and Instructional Design: 20 Years Later |
| 993 | 945 | Global, regional, and national burden of migraine and tension-type headache, 199… |
| 994 | 725 | 2019 American College of Rheumatology/Arthritis Foundation Guideline for the Man… |
| 995 | 947 | KDIGO 2017 Clinical Practice Guideline Update for the Diagnosis, Evaluation, Pre… |
| 998 | 948 | 2020 ESC Guidelines on sports cardiology and exercise in patients with cardiovas… |
| 999 | 950 | Understanding and misunderstanding randomized controlled trials |
| 1000 | 954 | Dental caries |
| 1001 | 955 | What Is the Impact of ChatGPT on Education? A Rapid Review of the Literature |
| 1002 | 769 | The technology acceptance model (TAM): A meta-analytic structural equation model… |
| 1003 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 1004 | 989 | GRIPP2 reporting checklists: tools to improve reporting of patient and public in… |
| 1006 | 919 | Strengthening the reporting of observational studies in epidemiology using mende… |
| 1007 | 810 | ChatGPT: Bullshit spewer or the end of traditional assessments in higher educati… |
| 1008 | 308 | Global burden of 369 diseases and injuries in 204 countries and territories, 199… |
| 1010 | 308 | Global burden of 87 risk factors in 204 countries and territories, 1990–2019: a … |
| 1012 | 408 | Global incidence, prevalence, years lived with disability (YLDs), disability-adj… |
| 1013 | 309 | Diagnosis and management of dementia with Lewy bodies |
| 1014 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 1015 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 1016 | 410 | Understanding the burnout experience: recent research and its implications for p… |
| 1017 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 1018 | 611 | Alcohol use and burden for 195 countries and territories, 1990–2016: a systemati… |
| 1019 | 310 | The Lancet Commission on global mental health and sustainable development |
| 1021 | 413 | Interventions for preventing obesity in children |
| 1022 | 461 | A Review of Self-regulated Learning: Six Models and Four Directions for Research |
| 1023 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 1024 | 414 | 2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibri… |
| 1026 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 1027 | 416 | The Effects of Exposure to Better Neighborhoods on Children: New Evidence from t… |
| 1029 | 312 | Practice guideline update summary: Mild cognitive impairment [RETIRED] |
| 1032 | 914 | Global, regional, and national burden of traumatic brain injury and spinal cord … |
| 1033 | 671 | Natural language processing: state of the art, current trends and challenges |
| 1034 | 522 | A conceptual framework for integrated STEM education |
| 1035 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 1036 | 419 | Executive Leadership and Physician Well-being |
| 1038 | 314 | Estimating excess mortality due to the COVID-19 pandemic: a systematic analysis … |
| 1039 | 526 | Teacher Self-Efficacy and Its Effects on Classroom Processes, Student Academic A… |
| 1041 | 675 | The Growing Importance of Social Skills in the Labor Market* |
| 1043 | 679 | Artificial intelligence in higher education: the state of the field |
| 1044 | 367 | International principles and standards for the practice of ecological restoratio… |
| 1045 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 1046 | 317 | American Society of Hematology 2019 guidelines for immune thrombocytopenia |
| 1048 | 533 | Active learning narrows achievement gaps for underrepresented students in underg… |
| 1051 | 534 | Advances in Social Media Research: Past, Present and Future |
| 1052 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 1053 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 1054 | 685 | The Cognitive Affective Model of Immersive Learning (CAMIL): a Theoretical Resea… |
| 1055 | 372 | Cardiovascular Health in African Americans: A Scientific Statement From the Amer… |
| 1058 | 308 | Global burden of 369 diseases and injuries in 204 countries and territories, 199… |
| 1059 | 908 | Global, regional, and national incidence, prevalence, and years lived with disab… |
| 1060 | 908 | Global, regional, and national incidence, prevalence, and years lived with disab… |
| 1061 | 909 | The Coding Manual for Qualitative Researchers |
| 1062 | 961 | Global, regional, and national burden of stroke and its risk factors, 1990–2019:… |
| 1063 | 962 | Global, regional, and national incidence, prevalence, and years lived with disab… |
| 1065 | 912 | Physics-informed machine learning |
| 1070 | 309 | Diagnosis and management of dementia with Lewy bodies |
| 1071 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 1072 | 920 | The updated Consolidated Framework for Implementation Research based on user fee… |
| 1074 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 1076 | 360 | Artificial Intelligence in Education: A Review |
| 1077 | 310 | The Lancet Commission on global mental health and sustainable development |
| 1078 | 973 | Recommendations for Conduct, Methodological Practices, and Reporting of Cost-eff… |
| 1079 | 413 | Interventions for preventing obesity in children |
| 1082 | 928 | Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and… |
| 1083 | 929 | CDC Guideline for Prescribing Opioids for Chronic Pain — United States, 2016 |
| 1084 | 718 | Global burden of 288 causes of death and life expectancy decomposition in 204 co… |
| 1085 | 930 | Metaverse beyond the hype: Multidisciplinary perspectives on emerging challenges… |
| 1086 | 978 | Global burden and strength of evidence for 88 risk factors in 204 countries and … |
| 1087 | 931 | The use of focus group discussion methodology: Insights from two decades of appl… |
| 1088 | 932 | Traumatic brain injury: integrated approaches to improve prevention, clinical ca… |
| 1089 | 933 | Estimating the true global burden of mental illness |
| 1090 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 1092 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 1095 | 311 | Closure of Universities Due to Coronavirus Disease 2019 (COVID-19): Impact on Ed… |
| 1097 | 938 | Global fatal landslide occurrence from 2004 to 2016 |
| 1098 | 939 | Modules for Experiments in Stellar Astrophysics ( ): Convective Boundaries, Elem… |
| 1099 | 940 | Online University Teaching During and After the Covid-19 Crisis: Refocusing Teac… |
| 1100 | 943 | Cognitive Architecture and Instructional Design: 20 Years Later |
| 1102 | 996 | COVID-19: 20 countries’ higher education intra-period digital pedagogy responses |
| 1104 | 948 | 2020 ESC Guidelines on sports cardiology and exercise in patients with cardiovas… |
| 1105 | 417 | Latent profile analysis: A review and “how to” guide of its application within v… |
| 1108 | 765 | RE-AIM Planning and Evaluation Framework: Adapting to New Science and Practice W… |
| 1109 | 943 | Cognitive Architecture and Instructional Design: 20 Years Later |
| 1110 | 769 | The technology acceptance model (TAM): A meta-analytic structural equation model… |
| 1111 | 1005 | Autism spectrum disorder |
| 1112 | 772 | Online and Remote Learning in Higher Education Institutes: A Necessity in light … |
| 1113 | 367 | International principles and standards for the practice of ecological restoratio… |
| 1116 | 430 | Implementation Mapping: Using Intervention Mapping to Develop Implementation Str… |
| 1119 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 1120 | 383 | Connecting Competences and Pedagogical Approaches for Sustainable Development in… |
| 1125 | 390 | Impacts of digital technologies on education and factors influencing schools' di… |
| 1131 | 330 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 1132 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 1134 | 332 | Stress, Burnout, Anxiety and Depression among Teachers: A Scoping Review |
| 1136 | 396 | Entrepreneurship Education through Successful Entrepreneurial Models in Higher E… |
| 1137 | 400 | Forms of graduate capital and their relationship to graduate employability |
| 1140 | 402 | The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Compl… |
| 1143 | 404 | Females with ADHD: An expert consensus statement taking a lifespan approach prov… |
| 1146 | 339 | Developments in Trait Emotional Intelligence Research |
| 1151 | 342 | Dynamics of Identity Development in Adolescence: A Decade in Review |
| 1158 | 417 | Latent profile analysis: A review and “how to” guide of its application within v… |
| 1159 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 1208 | 308 | Global burden of 369 diseases and injuries in 204 countries and territories, 199… |
| 1209 | 910 | The Use of Cronbach’s Alpha When Developing and Reporting Research Instruments i… |
| 1210 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 1211 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 1212 | 310 | The Lancet Commission on global mental health and sustainable development |
| 1213 | 413 | Interventions for preventing obesity in children |
| 1214 | 1081 | Active Particles in Complex and Crowded Environments |
| 1215 | 362 | The Gender Wage Gap: Extent, Trends, and Explanations |
| 1216 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 1218 | 312 | Practice guideline update summary: Mild cognitive impairment [RETIRED] |
| 1219 | 364 | Students’ voices on generative AI: perceptions, benefits, and challenges in high… |
| 1220 | 462 | A Step-by-Step Process of Thematic Analysis to Develop a Conceptual Model in Qua… |
| 1221 | 417 | Latent profile analysis: A review and “how to” guide of its application within v… |
| 1222 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 1223 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 1224 | 315 | Fertility, mortality, migration, and population scenarios for 195 countries and … |
| 1225 | 421 | EASL Clinical Practice Guidelines: The diagnosis and management of patients with… |
| 1227 | 367 | International principles and standards for the practice of ecological restoratio… |
| 1229 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 1231 | 317 | American Society of Hematology 2019 guidelines for immune thrombocytopenia |
| 1234 | 465 | A survey on large language model based autonomous agents |
| 1235 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 1236 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 1238 | 370 | Entrepreneurial ecosystem elements |
| 1240 | 686 | Promoting novelty, rigor, and style in energy social science: Towards codes of p… |
| 1241 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 1242 | 372 | Cardiovascular Health in African Americans: A Scientific Statement From the Amer… |
| 1244 | 373 | How Technology Is Changing Work and Organizations |
| 1246 | 688 | A future for the world's children? A WHO–UNICEF–Lancet Commission |
| 1247 | 468 | Investigating the emerging COVID-19 research trends in the field of business and… |
| 1248 | 743 | Work organization and mental health problems in PhD students |
| 1250 | 374 | Ethical principles for artificial intelligence in education |
| 1252 | 375 | Ending the neglect of global oral health: time for radical action |
| 1254 | 431 | Prioritizing the Mental Health and Well-Being of Healthcare Workers: An Urgent G… |
| 1255 | 471 | New Era of Artificial Intelligence in Education: Towards a Sustainable Multiface… |
| 1257 | 377 | Quality of primary health care in China: challenges and recommendations |
| 1259 | 715 | Dementia prevention, intervention, and care: 2024 report of the Lancet standing … |
| 1260 | 413 | Interventions for preventing obesity in children |
| 1264 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 1270 | 328 | Impact of Coronavirus Pandemic on Education |
| 1276 | 1128 | Internet-based interventions for smoking cessation |
| 1278 | 354 | Omega-3 fatty acids for the primary and secondary prevention of cardiovascular d… |
| 1280 | 1138 | Evidence-based guidelines for the pharmacological treatment of schizophrenia: Up… |
| 1281 | 402 | The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Compl… |
| 1282 | 1141 | Risk Factors for School Absenteeism and Dropout: A Meta-Analytic Review |
| 1283 | 404 | Females with ADHD: An expert consensus statement taking a lifespan approach prov… |
| 1285 | 504 | GPT (Generative Pre-Trained Transformer)— A Comprehensive Review on Enabling Tec… |
| 1292 | 1153 | Mobile phone text messaging and app-based interventions for smoking cessation |
| 1295 | 1157 | Diet, physical activity and behavioural interventions for the treatment of overw… |
| 1304 | 354 | Mediterranean-style diet for the primary and secondary prevention of cardiovascu… |
| 1308 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 1309 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 1310 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 1311 | 360 | Artificial Intelligence in Education: A Review |
| 1313 | 461 | A Review of Self-regulated Learning: Six Models and Four Directions for Research |
| 1314 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 1315 | 420 | COVID-19 and the workplace: Implications, issues, and insights for future resear… |
| 1316 | 529 | Job Demands–Resources Theory: Ten Years Later |
| 1317 | 679 | Artificial intelligence in higher education: the state of the field |
| 1318 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 1319 | 369 | A comprehensive AI policy education framework for university teaching and learni… |
| 1320 | 370 | Entrepreneurial ecosystem elements |
| 1321 | 537 | Towards the sustainable discovery and development of new antibiotics |
| 1322 | 373 | How Technology Is Changing Work and Organizations |
| 1323 | 426 | Clinical practice guidelines for the care of girls and women with Turner syndrom… |
| 1324 | 688 | A future for the world's children? A WHO–UNICEF–Lancet Commission |
| 1325 | 427 | Job Demands–Resources theory and self-regulation: new explanations and remedies … |
| 1326 | 374 | Ethical principles for artificial intelligence in education |
| 1327 | 428 | Application of Artificial Intelligence-Based Technologies in the Healthcare Indu… |
| 1328 | 429 | Applying the Job Demands-Resources model |
| 1329 | 564 | Algorithmic management and app‐work in the gig economy: A research agenda for em… |
| 1330 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 1331 | 553 | A foundation model for generalizable disease detection from retinal images |
| 1332 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 1334 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 1335 | 325 | Integration of oncology and palliative care: a Lancet Oncology Commission |
| 1336 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 1338 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 1340 | 387 | Aligning teacher competence frameworks to 21st century challenges: The case for … |
| 1344 | 479 | The impact of Generative AI (GenAI) on practices, policies and research directio… |
| 1346 | 444 | Pragmatic solutions to reduce the global burden of stroke: a World Stroke Organi… |
| 1348 | 330 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 1349 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 1351 | 487 | A research framework of smart education |
| 1354 | 395 | Antimicrobial Stewardship: Fighting Antimicrobial Resistance and Protecting Glob… |
| 1355 | 333 | The Natural History, Pathobiology, and Clinical Manifestations of SARS-CoV-2 Inf… |
| 1358 | 909 | The Coding Manual for Qualitative Researchers |
| 1361 | 685 | The Cognitive Affective Model of Immersive Learning (CAMIL): a Theoretical Resea… |
| 1363 | 790 | Evolution and Revolution in Artificial Intelligence in Education |
| 1365 | 374 | Ethical principles for artificial intelligence in education |
| 1366 | 378 | Innovation in education: what works, what doesn’t, and what to do about it? |
| 1370 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 1383 | 590 | <scp>AI</scp>‐driven adaptive learning for sustainable educational transformatio… |
| 1385 | 1303 | Stupid Tutoring Systems, Intelligent Humans |
| 1408 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 1409 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 1410 | 367 | International principles and standards for the practice of ecological restoratio… |
| 1411 | 686 | Promoting novelty, rigor, and style in energy social science: Towards codes of p… |
| 1412 | 320 | The German Socio-Economic Panel (SOEP) |
| 1414 | 697 | The role of board gender and foreign ownership in the CSR performance of Chinese… |
| 1415 | 322 | Psychological impacts from COVID-19 among university students: Risk factors acro… |
| 1417 | 326 | How open science helps researchers succeed |
| 1418 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 1419 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 1420 | 388 | Barriers and drivers to sustainable business model innovation: Organization desi… |
| 1421 | 329 | Mastering digital transformation: The nexus between leadership, agility, and dig… |
| 1422 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 1423 | 394 | How Applying Instrumental Stakeholder Theory Can Provide Sustainable Competitive… |
| 1426 | 398 | Teachers’ AI digital competencies and twenty-first century skills in the post-pa… |
| 1428 | 402 | The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Compl… |
| 1429 | 336 | Crafting usable knowledge for sustainable development |
| 1430 | 337 | The Multiple Dimensions of Gender Stereotypes: A Current Look at Men’s and Women… |
| 1431 | 338 | On the History and Future of 100% Renewable Energy Systems Research |
| 1432 | 407 | Digital Economy as a Factor in the Technological Development of the Mineral Sect… |
| 1434 | 1288 | Seven HCI Grand Challenges |
| 1437 | 343 | Gender Quotas and the Crisis of the Mediocre Man: Theory and Evidence from Swede… |
| 1438 | 1154 | Cognitive Impairment After Ischemic and Hemorrhagic Stroke: A Scientific Stateme… |
| 1442 | 585 | Neurodiversity at work: a biopsychosocial model and the impact on working adults |
| 1444 | 350 | The Psychology of Sustainability and Sustainable Development for Well-Being in O… |
| 1446 | 352 | The WPA- Lancet Psychiatry Commission on the Future of Psychiatry |
| 1450 | 356 | Diversity in the Economics Profession: A New Attack on an Old Problem |
| 1458 | 769 | The technology acceptance model (TAM): A meta-analytic structural equation model… |
| 1459 | 1005 | Autism spectrum disorder |
| 1460 | 367 | International principles and standards for the practice of ecological restoratio… |
| 1462 | 430 | Implementation Mapping: Using Intervention Mapping to Develop Implementation Str… |
| 1463 | 383 | Connecting Competences and Pedagogical Approaches for Sustainable Development in… |
| 1464 | 1121 | International clinical practice recommendations on the definition, diagnosis, as… |
| 1465 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 1466 | 1126 | Cognitive impairment in schizophrenia: aetiology, pathophysiology, and treatment |
| 1470 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 1471 | 1133 | Digital transformation in German higher education: student and teacher perceptio… |
| 1472 | 402 | The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Compl… |
| 1473 | 1144 | Towards systemic and contextual priority setting for implementing the 2030 Agend… |
| 1474 | 1145 | The Lancet Psychiatry Commission on youth mental health |
| 1475 | 1147 | Education in and After Covid-19: Immediate Responses and Long-Term Visions |
| 1476 | 1148 | Raising Awareness on Solid Waste Management through Formal Education for Sustain… |
| 1478 | 1156 | Preventive psychiatry: a blueprint for improving the mental health of young peop… |
| 1479 | 1157 | Diet, physical activity and behavioural interventions for the treatment of overw… |
| 1480 | 585 | Neurodiversity at work: a biopsychosocial model and the impact on working adults |
| 1483 | 1451 | The Rise of Robots in China |
| 1492 | 1406 | A Multi-Perspective Reflection on How Indigenous Knowledge and Related Ideas Can… |
| 1508 | 408 | Global incidence, prevalence, years lived with disability (YLDs), disability-adj… |
| 1509 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 1510 | 611 | Alcohol use and burden for 195 countries and territories, 1990–2016: a systemati… |
| 1511 | 614 | Characterising and justifying sample size sufficiency in interview-based studies… |
| 1512 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 1513 | 626 | Students under lockdown: Comparisons of students’ social networks and mental hea… |
| 1515 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 1516 | 372 | Cardiovascular Health in African Americans: A Scientific Statement From the Amer… |
| 1517 | 430 | Implementation Mapping: Using Intervention Mapping to Develop Implementation Str… |
| 1518 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 1519 | 322 | Psychological impacts from COVID-19 among university students: Risk factors acro… |
| 1520 | 435 | Stigma in health facilities: why it matters and how we can change it |
| 1521 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 1522 | 439 | Lower Extremity Peripheral Artery Disease: Contemporary Epidemiology, Management… |
| 1523 | 657 | Adult ADHD and comorbid disorders: clinical implications of a dimensional approa… |
| 1524 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 1525 | 450 | Teacher assessment literacy in practice: A reconceptualization |
| 1526 | 490 | What is resilience? An Integrative Review of the empirical literature |
| 1528 | 402 | The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Compl… |
| 1529 | 1477 | A Longitudinal Study of How Quality Mentorship and Research Experience Integrate… |
| 1531 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 1532 | 1160 | Social Stigma during COVID-19 and its Impact on HCWs Outcomes |
| 1534 | 352 | The WPA- Lancet Psychiatry Commission on the Future of Psychiatry |
| 1538 | 1452 | Call to Action: Rural Health: A Presidential Advisory From the American Heart As… |
| 1546 | 1407 | A critical evaluation, challenges, and future perspectives of using artificial i… |
| 1559 | 961 | Global, regional, and national burden of stroke and its risk factors, 1990–2019:… |
| 1561 | 1064 | The<i>Gaia</i>mission |
| 1562 | 1066 | The Shared Socioeconomic Pathways and their energy, land use, and greenhouse gas… |
| 1564 | 1067 | A new framework for developing and evaluating complex interventions: update of M… |
| 1567 | 408 | Global incidence, prevalence, years lived with disability (YLDs), disability-adj… |
| 1571 | 1075 | Worldwide trends in hypertension prevalence and progress in treatment and contro… |
| 1572 | 611 | Alcohol use and burden for 195 countries and territories, 1990–2016: a systemati… |
| 1573 | 1312 | The role of artificial intelligence in achieving the Sustainable Development Goa… |
| 1575 | 929 | CDC Guideline for Prescribing Opioids for Chronic Pain — United States, 2016 |
| 1578 | 718 | Global burden of 288 causes of death and life expectancy decomposition in 204 co… |
| 1579 | 978 | Global burden and strength of evidence for 88 risk factors in 204 countries and … |
| 1580 | 931 | The use of focus group discussion methodology: Insights from two decades of appl… |
| 1581 | 1091 | 2023 ESC Guidelines for the management of cardiomyopathies |
| 1582 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 1583 | 1093 | An Ecoregion-Based Approach to Protecting Half the Terrestrial Realm |
| 1585 | 1096 | Revised criteria for diagnosis and staging of Alzheimer's disease: Alzheimer's A… |
| 1591 | 938 | Global fatal landslide occurrence from 2004 to 2016 |
| 1592 | 1073 | <i>Gaia</i>Data Release 1 |
| 1596 | 1031 | Infectious disease in an era of global change |
| 1599 | 996 | COVID-19: 20 countries’ higher education intra-period digital pedagogy responses |
| 1600 | 1103 | Guidelines for Limiting Exposure to Electromagnetic Fields (100 kHz to 300 GHz) |
| 1606 | 1106 | European guidance for the diagnosis and management of osteoporosis in postmenopa… |
| 1607 | 1107 | Measuring the Macroeconomic Impact of Monetary Policy at the Zero Lower Bound |
| 1658 | 308 | Global burden of 369 diseases and injuries in 204 countries and territories, 199… |
| 1659 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 1660 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 1661 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 1662 | 310 | The Lancet Commission on global mental health and sustainable development |
| 1663 | 413 | Interventions for preventing obesity in children |
| 1664 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 1665 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 1666 | 312 | Practice guideline update summary: Mild cognitive impairment [RETIRED] |
| 1667 | 364 | Students’ voices on generative AI: perceptions, benefits, and challenges in high… |
| 1668 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 1670 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 1671 | 314 | Estimating excess mortality due to the COVID-19 pandemic: a systematic analysis … |
| 1672 | 366 | The World Health Organization (WHO) approach to healthy ageing |
| 1673 | 315 | Fertility, mortality, migration, and population scenarios for 195 countries and … |
| 1674 | 367 | International principles and standards for the practice of ecological restoratio… |
| 1675 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 1676 | 1047 | Temporal trends and patterns in heart failure incidence: a population-based stud… |
| 1677 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 1678 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 1679 | 369 | A comprehensive AI policy education framework for university teaching and learni… |
| 1680 | 370 | Entrepreneurial ecosystem elements |
| 1681 | 1239 | Examining Science Education in ChatGPT: An Exploratory Study of Generative Artif… |
| 1682 | 537 | Towards the sustainable discovery and development of new antibiotics |
| 1683 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 1684 | 372 | Cardiovascular Health in African Americans: A Scientific Statement From the Amer… |
| 1685 | 373 | How Technology Is Changing Work and Organizations |
| 1686 | 688 | A future for the world's children? A WHO–UNICEF–Lancet Commission |
| 1687 | 468 | Investigating the emerging COVID-19 research trends in the field of business and… |
| 1688 | 743 | Work organization and mental health problems in PhD students |
| 1689 | 1249 | Interventions to improve antibiotic prescribing practices for hospital inpatient… |
| 1690 | 374 | Ethical principles for artificial intelligence in education |
| 1691 | 375 | Ending the neglect of global oral health: time for radical action |
| 1692 | 1253 | Institutional shareholders and corporate social responsibility |
| 1693 | 430 | Implementation Mapping: Using Intervention Mapping to Develop Implementation Str… |
| 1694 | 431 | Prioritizing the Mental Health and Well-Being of Healthcare Workers: An Urgent G… |
| 1695 | 471 | New Era of Artificial Intelligence in Education: Towards a Sustainable Multiface… |
| 1696 | 321 | Global kidney health 2017 and beyond: a roadmap for closing gaps in care, resear… |
| 1698 | 378 | Innovation in education: what works, what doesn’t, and what to do about it? |
| 1699 | 379 | COVID-19 and digital disruption in UK universities: afflictions and affordances … |
| 1700 | 322 | Psychological impacts from COVID-19 among university students: Risk factors acro… |
| 1702 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 1703 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 1704 | 324 | Distress Management, Version 3.2019, NCCN Clinical Practice Guidelines in Oncolo… |
| 1705 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 1706 | 325 | Integration of oncology and palliative care: a Lancet Oncology Commission |
| 1707 | 383 | Connecting Competences and Pedagogical Approaches for Sustainable Development in… |
| 1709 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 1710 | 611 | Alcohol use and burden for 195 countries and territories, 1990–2016: a systemati… |
| 1711 | 1312 | The role of artificial intelligence in achieving the Sustainable Development Goa… |
| 1712 | 559 | Automation and New Tasks: How Technology Displaces and Reinstates Labor |
| 1715 | 675 | The Growing Importance of Social Skills in the Labor Market* |
| 1717 | 367 | International principles and standards for the practice of ecological restoratio… |
| 1718 | 626 | Students under lockdown: Comparisons of students’ social networks and mental hea… |
| 1719 | 532 | Common Method Bias: It's Bad, It's Complex, It's Widespread, and It's Not Easy t… |
| 1721 | 534 | Advances in Social Media Research: Past, Present and Future |
| 1722 | 686 | Promoting novelty, rigor, and style in energy social science: Towards codes of p… |
| 1723 | 697 | The role of board gender and foreign ownership in the CSR performance of Chinese… |
| 1724 | 1333 | Social motivations of live-streaming viewer engagement on Twitch |
| 1726 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 1728 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 1730 | 329 | Mastering digital transformation: The nexus between leadership, agility, and dig… |
| 1732 | 481 | Work Flexibility, Job Satisfaction, and Job Performance among Romanian Employees… |
| 1733 | 482 | The Role and Impact of Industry 4.0 and the Internet of Things on the Business S… |
| 1736 | 572 | The impact of entrepreneurship education, entrepreneurial self-efficacy and gend… |
| 1737 | 484 | Toward understanding the impact of artificial intelligence on labor |
| 1738 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 1739 | 450 | Teacher assessment literacy in practice: A reconceptualization |
| 1742 | 1424 | Report of the High-Level Commission on Carbon Prices |
| 1744 | 1356 | Can Twitter Help Predict Firm-Level Earnings and Stock Returns? |
| 1745 | 398 | Teachers’ AI digital competencies and twenty-first century skills in the post-pa… |
| 1746 | 495 | Integration of IoT-Enabled Technologies and Artificial Intelligence (AI) for Sma… |
| 1749 | 402 | The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Compl… |
| 1750 | 336 | Crafting usable knowledge for sustainable development |
| 1751 | 337 | The Multiple Dimensions of Gender Stereotypes: A Current Look at Men’s and Women… |
| 1756 | 338 | On the History and Future of 100% Renewable Energy Systems Research |
| 1757 | 1433 | LES over RANS in building simulation for outdoor and indoor applications: A fore… |
| 1758 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 1759 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 1760 | 1735 | Reskilling and Upskilling the Future-ready Workforce for Industry 4.0 and Beyond |
| 1761 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 1762 | 488 | Lifelong learning and nurses’ continuing professional development, a metasynthes… |
| 1765 | 1555 | The Value of Postsecondary Credentials in the Labor Market: An Experimental Stud… |
| 1768 | 862 | What is the price of a skill? The value of complementarity |
| 1773 | 865 | Understanding and measuring skill gaps in Industry 4.0 — A review |
| 1796 | 1612 | A green skills framework for climate action, gender empowerment, and climate jus… |
| 1808 | 559 | Automation and New Tasks: How Technology Displaces and Reinstates Labor |
| 1809 | 366 | The World Health Organization (WHO) approach to healthy ageing |
| 1810 | 675 | The Growing Importance of Social Skills in the Labor Market* |
| 1811 | 529 | Job Demands–Resources Theory: Ten Years Later |
| 1813 | 1720 | Human resource management and employee well‐being: towards a new analytic framew… |
| 1814 | 469 | Future response of global coastal wetlands to sea-level rise |
| 1815 | 320 | The German Socio-Economic Panel (SOEP) |
| 1816 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 1818 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 1819 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 1820 | 1731 | Coupled-cluster techniques for computational chemistry: The <scp>CFOUR</scp> pro… |
| 1821 | 481 | Work Flexibility, Job Satisfaction, and Job Performance among Romanian Employees… |
| 1822 | 1735 | Reskilling and Upskilling the Future-ready Workforce for Industry 4.0 and Beyond |
| 1823 | 484 | Toward understanding the impact of artificial intelligence on labor |
| 1824 | 490 | What is resilience? An Integrative Review of the empirical literature |
| 1826 | 402 | The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Compl… |
| 1828 | 337 | The Multiple Dimensions of Gender Stereotypes: A Current Look at Men’s and Women… |
| 1829 | 338 | On the History and Future of 100% Renewable Energy Systems Research |
| 1830 | 1763 | Digital transformation challenges: strategies emerging from a multi-stakeholder … |
| 1834 | 1435 | Socioeconomic segregation in European capital cities. Increasing separation betw… |
| 1837 | 343 | Gender Quotas and the Crisis of the Mediocre Man: Theory and Evidence from Swede… |
| 1838 | 587 | Sixth European Working Conditions Survey – Overview Report |
| 1843 | 1445 | Development of a Risk Framework for Industry 4.0 in the Context of Sustainabilit… |
| 1845 | 356 | Diversity in the Economics Profession: A New Attack on an Old Problem |
| 1848 | 1452 | Call to Action: Rural Health: A Presidential Advisory From the American Heart As… |
| 1850 | 1455 | Employer Branding: A Brand Equity‐based Literature Review and Research Agenda |
| 1858 | 408 | Global incidence, prevalence, years lived with disability (YLDs), disability-adj… |
| 1859 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 1860 | 611 | Alcohol use and burden for 195 countries and territories, 1990–2016: a systemati… |
| 1861 | 614 | Characterising and justifying sample size sufficiency in interview-based studies… |
| 1862 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 1863 | 626 | Students under lockdown: Comparisons of students’ social networks and mental hea… |
| 1864 | 1514 | Risk of Secondary Injury in Younger Athletes After Anterior Cruciate Ligament Re… |
| 1865 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 1866 | 372 | Cardiovascular Health in African Americans: A Scientific Statement From the Amer… |
| 1867 | 426 | Clinical practice guidelines for the care of girls and women with Turner syndrom… |
| 1868 | 430 | Implementation Mapping: Using Intervention Mapping to Develop Implementation Str… |
| 1869 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 1870 | 322 | Psychological impacts from COVID-19 among university students: Risk factors acro… |
| 1871 | 435 | Stigma in health facilities: why it matters and how we can change it |
| 1872 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 1873 | 439 | Lower Extremity Peripheral Artery Disease: Contemporary Epidemiology, Management… |
| 1874 | 657 | Adult ADHD and comorbid disorders: clinical implications of a dimensional approa… |
| 1875 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 1876 | 448 | Feasibility of blood testing combined with PET-CT to screen for cancer and guide… |
| 1877 | 450 | Teacher assessment literacy in practice: A reconceptualization |
| 1878 | 490 | What is resilience? An Integrative Review of the empirical literature |
| 1879 | 1527 | One Size Doesn’t Fit All: Using Factor Analysis to Gather Validity Evidence When… |
| 1880 | 454 | Sarcopenia and Cardiovascular Diseases |
| 1881 | 402 | The PhD Experience: A Review of the Factors Influencing Doctoral Students’ Compl… |
| 1882 | 1477 | A Longitudinal Study of How Quality Mentorship and Research Experience Integrate… |
| 1883 | 1436 | Information Asymmetry in Management Research: Past Accomplishments and Future Op… |
| 1884 | 1530 | Acute mental health responses during the COVID-19 pandemic in Australia |
| 1885 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 1886 | 1160 | Social Stigma during COVID-19 and its Impact on HCWs Outcomes |
| 1888 | 350 | The Psychology of Sustainability and Sustainable Development for Well-Being in O… |
| 1889 | 1533 | Barriers of mental health treatment utilization among first‐year college student… |
| 1890 | 352 | The WPA- Lancet Psychiatry Commission on the Future of Psychiatry |
| 1891 | 1535 | ADHD: Current Concepts and Treatments in Children and Adolescents |
| 1892 | 1536 | Eliminating Explicit and Implicit Biases in Health Care: Evidence and Research N… |
| 1893 | 1847 | Workplace interventions for reducing sitting at work |
| 1894 | 1537 | Attitude toward entrepreneurship, perceived behavioral control, and entrepreneur… |
| 1895 | 1452 | Call to Action: Rural Health: A Presidential Advisory From the American Heart As… |
| 1896 | 1539 | Stress and well-being at work: A century of empirical trends reflecting theoreti… |
| 1897 | 1540 | Improving the health of African Americans in the USA: an overdue opportunity for… |
| 1898 | 1541 | Neurodiversity in higher education: a narrative synthesis |
| 1899 | 1542 | Personalised digital interventions for reducing hazardous and harmful alcohol co… |
| 1901 | 1543 | Cognitive training for people with mild to moderate dementia |
| 1902 | 1544 | <i>Hikikomori</i> : Multidimensional understanding, assessment, and future inter… |
| 1903 | 1545 | Challenges and Opportunities to Meet the Mental Health Needs of Underserved and … |
| 1904 | 1407 | A critical evaluation, challenges, and future perspectives of using artificial i… |
| 1905 | 1547 | Gender equality and gender norms: framing the opportunities for health |
| 1907 | 1548 | Effects of Economic Uncertainty on Mental Health in the COVID-19 Pandemic Contex… |
| 1909 | 309 | Diagnosis and management of dementia with Lewy bodies |
| 1910 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 1911 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 1912 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 1913 | 310 | The Lancet Commission on global mental health and sustainable development |
| 1914 | 412 | 2017 ESC Guidelines on the Diagnosis and Treatment of Peripheral Arterial Diseas… |
| 1915 | 614 | Characterising and justifying sample size sufficiency in interview-based studies… |
| 1916 | 413 | Interventions for preventing obesity in children |
| 1917 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 1918 | 1217 | TRIPOD+AI statement: updated guidance for reporting clinical prediction models t… |
| 1920 | 1094 | Education and the COVID-19 pandemic |
| 1921 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 1922 | 1040 | Clinical practice guidelines for the management of non-specific low back pain in… |
| 1924 | 421 | EASL Clinical Practice Guidelines: The diagnosis and management of patients with… |
| 1925 | 679 | Artificial intelligence in higher education: the state of the field |
| 1926 | 1226 | Eleven grand challenges in single-cell data science |
| 1927 | 367 | International principles and standards for the practice of ecological restoratio… |
| 1928 | 1228 | Balanced Crystalloids versus Saline in Critically Ill Adults |
| 1929 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 1930 | 317 | American Society of Hematology 2019 guidelines for immune thrombocytopenia |
| 1932 | 465 | A survey on large language model based autonomous agents |
| 1933 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 1934 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 1935 | 369 | A comprehensive AI policy education framework for university teaching and learni… |
| 1936 | 1237 | EQ-5D and the EuroQol Group: Past, Present and Future |
| 1937 | 537 | Towards the sustainable discovery and development of new antibiotics |
| 1938 | 686 | Promoting novelty, rigor, and style in energy social science: Towards codes of p… |
| 1939 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 1940 | 372 | Cardiovascular Health in African Americans: A Scientific Statement From the Amer… |
| 1941 | 1245 | The Collagen Suprafamily: From Biosynthesis to Advanced Biomaterial Development |
| 1942 | 468 | Investigating the emerging COVID-19 research trends in the field of business and… |
| 1943 | 1249 | Interventions to improve antibiotic prescribing practices for hospital inpatient… |
| 1945 | 374 | Ethical principles for artificial intelligence in education |
| 1946 | 545 | Physical Frailty: ICFSR International Clinical Practice Guidelines for Identific… |
| 1947 | 375 | Ending the neglect of global oral health: time for radical action |
| 1949 | 430 | Implementation Mapping: Using Intervention Mapping to Develop Implementation Str… |
| 1950 | 431 | Prioritizing the Mental Health and Well-Being of Healthcare Workers: An Urgent G… |
| 1951 | 432 | Editor's Choice – 2017 ESC Guidelines on the Diagnosis and Treatment of Peripher… |
| 1952 | 1413 | RETRACTED: Association Between Physician Burnout and Patient Safety, Professiona… |
| 1953 | 1256 | The 2017 Plasma Roadmap: Low temperature plasma science and technology |
| 1954 | 377 | Quality of primary health care in China: challenges and recommendations |
| 1955 | 321 | Global kidney health 2017 and beyond: a roadmap for closing gaps in care, resear… |
| 1956 | 1697 | International Olympic Committee consensus statement: methods for recording and r… |
| 1957 | 378 | Innovation in education: what works, what doesn’t, and what to do about it? |
| 1958 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 1959 | 428 | Application of Artificial Intelligence-Based Technologies in the Healthcare Indu… |
| 1960 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 1961 | 600 | The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskill… |
| 1963 | 1407 | A critical evaluation, challenges, and future perspectives of using artificial i… |
| 2008 | 408 | Global incidence, prevalence, years lived with disability (YLDs), disability-adj… |
| 2009 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2011 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2012 | 360 | Artificial Intelligence in Education: A Review |
| 2013 | 1312 | The role of artificial intelligence in achieving the Sustainable Development Goa… |
| 2014 | 461 | A Review of Self-regulated Learning: Six Models and Four Directions for Research |
| 2015 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 2016 | 1217 | TRIPOD+AI statement: updated guidance for reporting clinical prediction models t… |
| 2018 | 559 | Automation and New Tasks: How Technology Displaces and Reinstates Labor |
| 2023 | 671 | Natural language processing: state of the art, current trends and challenges |
| 2024 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 2025 | 1669 | Meta-analysis and the science of research synthesis |
| 2026 | 314 | Estimating excess mortality due to the COVID-19 pandemic: a systematic analysis … |
| 2027 | 1923 | A strategic framework for artificial intelligence in marketing |
| 2028 | 529 | Job Demands–Resources Theory: Ten Years Later |
| 2029 | 679 | Artificial intelligence in higher education: the state of the field |
| 2030 | 533 | Active learning narrows achievement gaps for underrepresented students in underg… |
| 2031 | 1233 | Technology Roadmap for Flexible Sensors |
| 2032 | 681 | Network analysis of multivariate data in psychological science |
| 2033 | 465 | A survey on large language model based autonomous agents |
| 2034 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 2036 | 1239 | Examining Science Education in ChatGPT: An Exploratory Study of Generative Artif… |
| 2037 | 319 | The CompTox Chemistry Dashboard: a community data resource for environmental che… |
| 2038 | 537 | Towards the sustainable discovery and development of new antibiotics |
| 2040 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 2042 | 373 | How Technology Is Changing Work and Organizations |
| 2043 | 688 | A future for the world's children? A WHO–UNICEF–Lancet Commission |
| 2044 | 468 | Investigating the emerging COVID-19 research trends in the field of business and… |
| 2045 | 374 | Ethical principles for artificial intelligence in education |
| 2046 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 2047 | 471 | New Era of Artificial Intelligence in Education: Towards a Sustainable Multiface… |
| 2048 | 1817 | The global burden of cancer attributable to risk factors, 2010–19: a systematic … |
| 2050 | 699 | Management and Prevention Strategies for Non-communicable Diseases (NCDs) and Th… |
| 2052 | 564 | Algorithmic management and app‐work in the gig economy: A research agenda for em… |
| 2053 | 322 | Psychological impacts from COVID-19 among university students: Risk factors acro… |
| 2054 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2055 | 553 | A foundation model for generalizable disease detection from retinal images |
| 2056 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 2057 | 557 | QSAR without borders |
| 2058 | 1005 | Autism spectrum disorder |
| 2059 | 1114 | The Perceptions of Primary School Teachers of Online Learning during the COVID-1… |
| 2060 | 379 | COVID-19 and digital disruption in UK universities: afflictions and affordances … |
| 2061 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2062 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 2063 | 390 | Impacts of digital technologies on education and factors influencing schools' di… |
| 2064 | 1467 | The Path to Smart Farming: Innovations and Opportunities in Precision Agricultur… |
| 2065 | 330 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2066 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 2067 | 1135 | Barriers and facilitators to utilizing digital health technologies by healthcare… |
| 2068 | 399 | A multilevel review of artificial intelligence in organizations: Implications fo… |
| 2069 | 1145 | The Lancet Psychiatry Commission on youth mental health |
| 2071 | 1147 | Education in and After Covid-19: Immediate Responses and Long-Term Visions |
| 2073 | 1150 | Upgrading strategies for the digital economy |
| 2074 | 1377 | Investigating self-directed learning and technology readiness in blending learni… |
| 2079 | 592 | Discourses of artificial intelligence in higher education: a critical literature… |
| 2080 | 846 | Artificial Intelligence for Assessment and Feedback to Enhance Student Success i… |
| 2083 | 1451 | The Rise of Robots in China |
| 2084 | 600 | The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskill… |
| 2087 | 1488 | A Comprehensive Survey of the Internet of Things (IoT) and AI-Based Smart Health… |
| 2089 | 1405 | A Learning Patterns Perspective on Student Learning in Higher Education: State o… |
| 2103 | 1502 | Didactic Strategies to Promote Competencies in Sustainability |
| 2105 | 360 | Artificial Intelligence in Education and Schools |
| 2107 | 1969 | Challenging Cognitive Load Theory: The Role of Educational Neuroscience and Arti… |
| 2108 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2109 | 471 | New Era of Artificial Intelligence in Education: Towards a Sustainable Multiface… |
| 2110 | 484 | Toward understanding the impact of artificial intelligence on labor |
| 2111 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 2120 | 1973 | Improving Mental Health Services: A 50-Year Journey from Randomized Experiments … |
| 2124 | 862 | What is the price of a skill? The value of complementarity |
| 2135 | 1990 | Critical exploration of AI-driven HRM to build up organizational capabilities |
| 2138 | 868 | A Survey on Skill Identification From Online Job Ads |
| 2145 | 2007 | A Rule of Persons, Not Machines: The Limits of Legal Automation |
| 2151 | 1795 | Employability prediction: a survey of current approaches, research challenges an… |
| 2153 | 1799 | Human Resources Analytics for Public Personnel Management: Concepts, Cases, and … |
| 2158 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 2159 | 310 | The Lancet Commission on global mental health and sustainable development |
| 2160 | 412 | 2017 ESC Guidelines on the Diagnosis and Treatment of Peripheral Arterial Diseas… |
| 2161 | 311 | Closure of Universities Due to Coronavirus Disease 2019 (COVID-19): Impact on Ed… |
| 2162 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 2163 | 421 | EASL Clinical Practice Guidelines: The diagnosis and management of patients with… |
| 2164 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 2165 | 431 | Prioritizing the Mental Health and Well-Being of Healthcare Workers: An Urgent G… |
| 2166 | 432 | Editor's Choice – 2017 ESC Guidelines on the Diagnosis and Treatment of Peripher… |
| 2167 | 379 | COVID-19 and digital disruption in UK universities: afflictions and affordances … |
| 2168 | 322 | Psychological impacts from COVID-19 among university students: Risk factors acro… |
| 2169 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2170 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 2171 | 439 | Lower Extremity Peripheral Artery Disease: Contemporary Epidemiology, Management… |
| 2172 | 653 | Mobile Telephone Text Messaging for Medication Adherence in Chronic Disease |
| 2173 | 442 | Impact of Social Isolation Due to COVID-19 on Health in Older People: Mental and… |
| 2174 | 330 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2175 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 2177 | 331 | Towards the elimination of chronic obstructive pulmonary disease: a Lancet Commi… |
| 2178 | 399 | A multilevel review of artificial intelligence in organizations: Implications fo… |
| 2179 | 404 | Females with ADHD: An expert consensus statement taking a lifespan approach prov… |
| 2182 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 2185 | 2078 | Pandemics: Implications for research and practice in industrial and organization… |
| 2186 | 352 | The WPA- Lancet Psychiatry Commission on the Future of Psychiatry |
| 2188 | 1535 | ADHD: Current Concepts and Treatments in Children and Adolescents |
| 2190 | 1452 | Call to Action: Rural Health: A Presidential Advisory From the American Heart As… |
| 2191 | 600 | The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskill… |
| 2193 | 1541 | Neurodiversity in higher education: a narrative synthesis |
| 2196 | 1542 | Personalised digital interventions for reducing hazardous and harmful alcohol co… |
| 2198 | 1962 | Practitioner review: Co‐design of digital mental health technologies with childr… |
| 2200 | 1407 | A critical evaluation, challenges, and future perspectives of using artificial i… |
| 2201 | 1547 | Gender equality and gender norms: framing the opportunities for health |
| 2202 | 1549 | Nudging in education |
| 2203 | 1554 | The future of <scp>AI</scp> and education: Some cautionary notes |
| 2208 | 509 | Grad-CAM: Visual Explanations from Deep Networks via Gradient-Based Localization |
| 2209 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2210 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2211 | 360 | Artificial Intelligence in Education: A Review |
| 2212 | 1312 | The role of artificial intelligence in achieving the Sustainable Development Goa… |
| 2214 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 2215 | 1217 | TRIPOD+AI statement: updated guidance for reporting clinical prediction models t… |
| 2216 | 414 | 2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibri… |
| 2217 | 559 | Automation and New Tasks: How Technology Displaces and Reinstates Labor |
| 2218 | 1031 | Infectious disease in an era of global change |
| 2219 | 364 | Students’ voices on generative AI: perceptions, benefits, and challenges in high… |
| 2220 | 2022 | Effective Heart Disease Prediction Using Hybrid Machine Learning Techniques |
| 2221 | 671 | Natural language processing: state of the art, current trends and challenges |
| 2222 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 2223 | 1669 | Meta-analysis and the science of research synthesis |
| 2224 | 1923 | A strategic framework for artificial intelligence in marketing |
| 2226 | 315 | Fertility, mortality, migration, and population scenarios for 195 countries and … |
| 2227 | 679 | Artificial intelligence in higher education: the state of the field |
| 2229 | 1226 | Eleven grand challenges in single-cell data science |
| 2230 | 1230 | Science of science |
| 2231 | 1233 | Technology Roadmap for Flexible Sensors |
| 2232 | 681 | Network analysis of multivariate data in psychological science |
| 2233 | 465 | A survey on large language model based autonomous agents |
| 2234 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 2235 | 369 | A comprehensive AI policy education framework for university teaching and learni… |
| 2237 | 370 | Entrepreneurial ecosystem elements |
| 2238 | 1239 | Examining Science Education in ChatGPT: An Exploratory Study of Generative Artif… |
| 2239 | 537 | Towards the sustainable discovery and development of new antibiotics |
| 2240 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 2241 | 373 | How Technology Is Changing Work and Organizations |
| 2242 | 688 | A future for the world's children? A WHO–UNICEF–Lancet Commission |
| 2243 | 468 | Investigating the emerging COVID-19 research trends in the field of business and… |
| 2244 | 374 | Ethical principles for artificial intelligence in education |
| 2245 | 1251 | Machine Learning Interatomic Potentials as Emerging Tools for Materials Science |
| 2246 | 546 | Digital Mental Health and COVID-19: Using Technology Today to Accelerate the Cur… |
| 2247 | 428 | Application of Artificial Intelligence-Based Technologies in the Healthcare Indu… |
| 2248 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 2249 | 471 | New Era of Artificial Intelligence in Education: Towards a Sustainable Multiface… |
| 2250 | 377 | Quality of primary health care in China: challenges and recommendations |
| 2251 | 379 | COVID-19 and digital disruption in UK universities: afflictions and affordances … |
| 2252 | 2051 | Artificial Intelligence and Jobs: Evidence from Online Vacancies |
| 2253 | 564 | Algorithmic management and app‐work in the gig economy: A research agenda for em… |
| 2254 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2255 | 553 | A foundation model for generalizable disease detection from retinal images |
| 2256 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 2257 | 557 | QSAR without borders |
| 2258 | 308 | Global burden of 369 diseases and injuries in 204 countries and territories, 199… |
| 2259 | 1708 | The UK Biobank resource with deep phenotyping and genomic data |
| 2260 | 458 | Job demands–resources theory: Taking stock and looking forward. |
| 2262 | 408 | Global incidence, prevalence, years lived with disability (YLDs), disability-adj… |
| 2263 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2264 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 2265 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2266 | 360 | Artificial Intelligence in Education: A Review |
| 2267 | 310 | The Lancet Commission on global mental health and sustainable development |
| 2268 | 614 | Characterising and justifying sample size sufficiency in interview-based studies… |
| 2269 | 413 | Interventions for preventing obesity in children |
| 2270 | 1312 | The role of artificial intelligence in achieving the Sustainable Development Goa… |
| 2271 | 362 | The Gender Wage Gap: Extent, Trends, and Explanations |
| 2272 | 461 | A Review of Self-regulated Learning: Six Models and Four Directions for Research |
| 2273 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 2274 | 414 | 2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibri… |
| 2275 | 1093 | An Ecoregion-Based Approach to Protecting Half the Terrestrial Realm |
| 2277 | 2017 | Digital Economics |
| 2278 | 1028 | Global, regional, and national disability-adjusted life-years (DALYs) for 315 di… |
| 2279 | 1713 | The revenge of the places that don’t matter (and what to do about it) |
| 2280 | 2019 | Conv-TasNet: Surpassing Ideal Time–Frequency Magnitude Masking for Speech Separa… |
| 2281 | 1030 | Global age-sex-specific fertility, mortality, healthy life expectancy (HALE), an… |
| 2283 | 2020 | Scopus as a curated, high-quality bibliometric data source for academic research… |
| 2284 | 364 | Students’ voices on generative AI: perceptions, benefits, and challenges in high… |
| 2285 | 671 | Natural language processing: state of the art, current trends and challenges |
| 2286 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 2287 | 522 | A conceptual framework for integrated STEM education |
| 2288 | 366 | The World Health Organization (WHO) approach to healthy ageing |
| 2289 | 1923 | A strategic framework for artificial intelligence in marketing |
| 2291 | 420 | COVID-19 and the workplace: Implications, issues, and insights for future resear… |
| 2292 | 315 | Fertility, mortality, migration, and population scenarios for 195 countries and … |
| 2293 | 1812 | The NANOGrav 15 yr Data Set: Evidence for a Gravitational-wave Background |
| 2294 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 2295 | 1232 | 3D bioactive composite scaffolds for bone tissue engineering |
| 2296 | 1233 | Technology Roadmap for Flexible Sensors |
| 2297 | 1050 | The China Shock: Learning from Labor-Market Adjustment to Large Changes in Trade |
| 2298 | 465 | A survey on large language model based autonomous agents |
| 2299 | 1720 | Human resource management and employee well‐being: towards a new analytic framew… |
| 2300 | 534 | Advances in Social Media Research: Past, Present and Future |
| 2301 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 2302 | 318 | Mental health in elite athletes: International Olympic Committee consensus state… |
| 2303 | 369 | A comprehensive AI policy education framework for university teaching and learni… |
| 2305 | 1237 | EQ-5D and the EuroQol Group: Past, Present and Future |
| 2306 | 536 | From digital literacy to digital competence: the teacher digital competency (TDC… |
| 2307 | 370 | Entrepreneurial ecosystem elements |
| 2308 | 308 | Global burden of 369 diseases and injuries in 204 countries and territories, 199… |
| 2309 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2310 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2311 | 611 | Alcohol use and burden for 195 countries and territories, 1990–2016: a systemati… |
| 2312 | 360 | Artificial Intelligence in Education: A Review |
| 2313 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 2314 | 1217 | TRIPOD+AI statement: updated guidance for reporting clinical prediction models t… |
| 2316 | 559 | Automation and New Tasks: How Technology Displaces and Reinstates Labor |
| 2319 | 364 | Students’ voices on generative AI: perceptions, benefits, and challenges in high… |
| 2320 | 671 | Natural language processing: state of the art, current trends and challenges |
| 2321 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 2322 | 1923 | A strategic framework for artificial intelligence in marketing |
| 2324 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 2325 | 1233 | Technology Roadmap for Flexible Sensors |
| 2326 | 465 | A survey on large language model based autonomous agents |
| 2327 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 2328 | 369 | A comprehensive AI policy education framework for university teaching and learni… |
| 2329 | 685 | The Cognitive Affective Model of Immersive Learning (CAMIL): a Theoretical Resea… |
| 2330 | 1239 | Examining Science Education in ChatGPT: An Exploratory Study of Generative Artif… |
| 2331 | 537 | Towards the sustainable discovery and development of new antibiotics |
| 2332 | 688 | A future for the world's children? A WHO–UNICEF–Lancet Commission |
| 2333 | 468 | Investigating the emerging COVID-19 research trends in the field of business and… |
| 2337 | 428 | Application of Artificial Intelligence-Based Technologies in the Healthcare Indu… |
| 2338 | 753 | Virtual reality and the transformation of medical education |
| 2339 | 471 | New Era of Artificial Intelligence in Education: Towards a Sustainable Multiface… |
| 2340 | 1256 | The 2017 Plasma Roadmap: Low temperature plasma science and technology |
| 2342 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2343 | 553 | A foundation model for generalizable disease detection from retinal images |
| 2344 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 2345 | 557 | QSAR without borders |
| 2346 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 2349 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 2350 | 385 | The impact of simulation-based training in medical education: A review |
| 2351 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 2354 | 329 | Mastering digital transformation: The nexus between leadership, agility, and dig… |
| 2355 | 479 | The impact of Generative AI (GenAI) on practices, policies and research directio… |
| 2356 | 390 | Impacts of digital technologies on education and factors influencing schools' di… |
| 2358 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2359 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2360 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 2361 | 1353 | The role of internet-related technologies in shaping the work of accountants: Ne… |
| 2362 | 504 | GPT (Generative Pre-Trained Transformer)— A Comprehensive Review on Enabling Tec… |
| 2363 | 1836 | Artificial Intelligence and Entrepreneurship: Implications for Venture Creation … |
| 2364 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 2367 | 1453 | Digital Literacy |
| 2373 | 1973 | Improving Mental Health Services: A 50-Year Journey from Randomized Experiments … |
| 2379 | 1974 | Optimizing Students’ Mental Health and Academic Performance: AI-Enhanced Life Cr… |
| 2387 | 2131 | Artificial intelligence moving serious gaming: Presenting reusable game AI compo… |
| 2392 | 1777 | Technology, Megatrends and Work: Thoughts on the Future of Business Ethics |
| 2394 | 1987 | Developing a Suicide Prevention Social Media Campaign With Young People (The #Ch… |
| 2399 | 1779 | Workplace 4.0: Exploring the Implications of Technology Adoption in Digital Manu… |
| 2408 | 347 | A scoping review of artificial intelligence in medical education: BEME Guide No.… |
| 2409 | 351 | War of the chatbots: Bard, Bing Chat, ChatGPT, Ernie and beyond. The new AI gold… |
| 2412 | 1968 | Roles, Users, Benefits, and Limitations of Chatbots in Health Care: Rapid Review |
| 2413 | 2375 | Effects of Generative Chatbots in Higher Education |
| 2414 | 862 | What is the price of a skill? The value of complementarity |
| 2458 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2459 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2460 | 360 | Artificial Intelligence in Education: A Review |
| 2461 | 364 | Students’ voices on generative AI: perceptions, benefits, and challenges in high… |
| 2462 | 1923 | A strategic framework for artificial intelligence in marketing |
| 2463 | 465 | A survey on large language model based autonomous agents |
| 2464 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 2465 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 2466 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 2467 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 2468 | 399 | A multilevel review of artificial intelligence in organizations: Implications fo… |
| 2469 | 504 | GPT (Generative Pre-Trained Transformer)— A Comprehensive Review on Enabling Tec… |
| 2472 | 351 | War of the chatbots: Bard, Bing Chat, ChatGPT, Ernie and beyond. The new AI gold… |
| 2476 | 2088 | Artificial intelligence and human workers interaction at team level: a conceptua… |
| 2477 | 1491 | Identity work in organizations and occupations: Definitions, theories, and pathw… |
| 2478 | 1407 | A critical evaluation, challenges, and future perspectives of using artificial i… |
| 2483 | 1966 | Enhancing Work Productivity through Generative Artificial Intelligence: A Compre… |
| 2484 | 2116 | Special Issue Editorial: Artificial Intelligence in Organizations: Implications … |
| 2485 | 2097 | Intelligent recruitment: How to identify, select, and retain talents from around… |
| 2486 | 1968 | Roles, Users, Benefits, and Limitations of Chatbots in Health Care: Rapid Review |
| 2492 | 1971 | A Comprehensive Study of ChatGPT: Advancements, Limitations, and Ethical Conside… |
| 2500 | 2375 | Effects of Generative Chatbots in Higher Education |
| 2502 | 2121 | Higher education students’ perceptions of ChatGPT: A global study of early react… |
| 2506 | 1974 | Optimizing Students’ Mental Health and Academic Performance: AI-Enhanced Life Cr… |
| 2508 | 671 | Natural language processing: state of the art, current trends and challenges |
| 2509 | 1812 | The NANOGrav 15 yr Data Set: Evidence for a Gravitational-wave Background |
| 2510 | 1362 | A Review of Artificial Intelligence (AI) in Education from 2010 to 2020 |
| 2511 | 1249 | Interventions to improve antibiotic prescribing practices for hospital inpatient… |
| 2512 | 753 | Virtual reality and the transformation of medical education |
| 2515 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 2517 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 2518 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 2522 | 444 | Pragmatic solutions to reduce the global burden of stroke: a World Stroke Organi… |
| 2526 | 398 | Teachers’ AI digital competencies and twenty-first century skills in the post-pa… |
| 2528 | 1433 | LES over RANS in building simulation for outdoor and indoor applications: A fore… |
| 2529 | 507 | The AI generation gap: Are Gen Z students more interested in adopting generative… |
| 2530 | 858 | The dark side of generative artificial intelligence: A critical analysis of cont… |
| 2531 | 1763 | Digital transformation challenges: strategies emerging from a multi-stakeholder … |
| 2532 | 1288 | Seven HCI Grand Challenges |
| 2534 | 2470 | Do <scp>AI</scp> chatbots improve students learning outcomes? Evidence from a me… |
| 2535 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 2539 | 1300 | Substance use disorders: a comprehensive update of classification, epidemiology,… |
| 2541 | 351 | War of the chatbots: Bard, Bing Chat, ChatGPT, Ernie and beyond. The new AI gold… |
| 2544 | 846 | Artificial Intelligence for Assessment and Feedback to Enhance Student Success i… |
| 2547 | 1386 | The promise and challenges of generative AI in education |
| 2548 | 599 | Transformational leadership, adaptability, and job crafting: The moderating role… |
| 2549 | 600 | The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskill… |
| 2552 | 1392 | Promises and challenges of generative artificial intelligence for human learning |
| 2555 | 2086 | Acceptance of artificial intelligence among pre-service teachers: a multigroup a… |
| 2558 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2559 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2560 | 360 | Artificial Intelligence in Education: A Review |
| 2561 | 364 | Students’ voices on generative AI: perceptions, benefits, and challenges in high… |
| 2562 | 679 | Artificial intelligence in higher education: the state of the field |
| 2563 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 2564 | 1239 | Examining Science Education in ChatGPT: An Exploratory Study of Generative Artif… |
| 2565 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 2566 | 374 | Ethical principles for artificial intelligence in education |
| 2567 | 471 | New Era of Artificial Intelligence in Education: Towards a Sustainable Multiface… |
| 2568 | 479 | The impact of Generative AI (GenAI) on practices, policies and research directio… |
| 2569 | 398 | Teachers’ AI digital competencies and twenty-first century skills in the post-pa… |
| 2570 | 399 | A multilevel review of artificial intelligence in organizations: Implications fo… |
| 2571 | 495 | Integration of IoT-Enabled Technologies and Artificial Intelligence (AI) for Sma… |
| 2573 | 504 | GPT (Generative Pre-Trained Transformer)— A Comprehensive Review on Enabling Tec… |
| 2574 | 507 | The AI generation gap: Are Gen Z students more interested in adopting generative… |
| 2577 | 1288 | Seven HCI Grand Challenges |
| 2578 | 859 | Balancing Technology, Pedagogy and the New Normal: Post-pandemic Challenges for … |
| 2579 | 1376 | Beware of metacognitive laziness: Effects of generative artificial intelligence … |
| 2580 | 2470 | Do <scp>AI</scp> chatbots improve students learning outcomes? Evidence from a me… |
| 2581 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 2583 | 347 | A scoping review of artificial intelligence in medical education: BEME Guide No.… |
| 2584 | 590 | <scp>AI</scp>‐driven adaptive learning for sustainable educational transformatio… |
| 2585 | 592 | Discourses of artificial intelligence in higher education: a critical literature… |
| 2590 | 2410 | Speculative futures on ChatGPT and generative artificial intelligence (AI): A co… |
| 2593 | 1407 | A critical evaluation, challenges, and future perspectives of using artificial i… |
| 2599 | 2479 | The impact of generative artificial intelligence on socioeconomic inequalities a… |
| 2605 | 2099 | Blended Learning Tools and Practices: A Comprehensive Analysis |
| 2606 | 2105 | Artificial Intelligence in Education and Schools |
| 2608 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2609 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2610 | 360 | Artificial Intelligence in Education: A Review |
| 2611 | 712 | Large language models encode clinical knowledge |
| 2612 | 930 | Metaverse beyond the hype: Multidisciplinary perspectives on emerging challenges… |
| 2614 | 364 | Students’ voices on generative AI: perceptions, benefits, and challenges in high… |
| 2616 | 529 | Job Demands–Resources Theory: Ten Years Later |
| 2618 | 1362 | A Review of Artificial Intelligence (AI) in Education from 2010 to 2020 |
| 2619 | 790 | Evolution and Revolution in Artificial Intelligence in Education |
| 2620 | 428 | Application of Artificial Intelligence-Based Technologies in the Healthcare Indu… |
| 2622 | 2516 | IOC consensus statement on relative energy deficiency in sport (RED-S): 2018 upd… |
| 2626 | 439 | Lower Extremity Peripheral Artery Disease: Contemporary Epidemiology, Management… |
| 2628 | 2520 | The Role of Leadership in a Digitalized World: A Review |
| 2629 | 2521 | The impact of artificial intelligence on learner–instructor interaction in onlin… |
| 2632 | 1135 | Barriers and facilitators to utilizing digital health technologies by healthcare… |
| 2634 | 491 | 2023 International Olympic Committee’s (IOC) consensus statement on Relative Ene… |
| 2635 | 399 | A multilevel review of artificial intelligence in organizations: Implications fo… |
| 2637 | 495 | Integration of IoT-Enabled Technologies and Artificial Intelligence (AI) for Sma… |
| 2643 | 1763 | Digital transformation challenges: strategies emerging from a multi-stakeholder … |
| 2646 | 1288 | Seven HCI Grand Challenges |
| 2647 | 2536 | Global Matrix 2.0: Report Card Grades on the Physical Activity of Children and Y… |
| 2648 | 345 | Artificial Intelligence and Marketing: Pitfalls and Opportunities |
| 2654 | 347 | A scoping review of artificial intelligence in medical education: BEME Guide No.… |
| 2657 | 590 | <scp>AI</scp>‐driven adaptive learning for sustainable educational transformatio… |
| 2658 | 2261 | The Astropy Project: Sustaining and Growing a Community-oriented Open-source Pro… |
| 2659 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 2660 | 2020 | Scopus as a curated, high-quality bibliometric data source for academic research… |
| 2661 | 420 | COVID-19 and the workplace: Implications, issues, and insights for future resear… |
| 2662 | 753 | Virtual reality and the transformation of medical education |
| 2663 | 564 | Algorithmic management and app‐work in the gig economy: A research agenda for em… |
| 2664 | 322 | Psychological impacts from COVID-19 among university students: Risk factors acro… |
| 2665 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 2666 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 2667 | 328 | Impact of Coronavirus Pandemic on Education |
| 2668 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 2670 | 481 | Work Flexibility, Job Satisfaction, and Job Performance among Romanian Employees… |
| 2671 | 391 | Systematically reviewing remote e-workers’ well-being at work: a multidimensiona… |
| 2672 | 444 | Pragmatic solutions to reduce the global burden of stroke: a World Stroke Organi… |
| 2673 | 1734 | Prejudice Reduction: Progress and Challenges |
| 2674 | 450 | Teacher assessment literacy in practice: A reconceptualization |
| 2677 | 396 | Entrepreneurship Education through Successful Entrepreneurial Models in Higher E… |
| 2678 | 398 | Teachers’ AI digital competencies and twenty-first century skills in the post-pa… |
| 2680 | 500 | Job demands-resources theory in times of crises: New propositions |
| 2682 | 507 | The AI generation gap: Are Gen Z students more interested in adopting generative… |
| 2683 | 1763 | Digital transformation challenges: strategies emerging from a multi-stakeholder … |
| 2684 | 1831 | Trends in the Fashion Industry. The Perception of Sustainability and Circular Ec… |
| 2685 | 1288 | Seven HCI Grand Challenges |
| 2686 | 2533 | A framework for enhancing ethical genomic research with Indigenous communities |
| 2688 | 2470 | Do <scp>AI</scp> chatbots improve students learning outcomes? Evidence from a me… |
| 2689 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 2692 | 589 | EDUCATIONAL CHALLENGES IN 21ST CENTURY AND SUSTAINABLE DEVELOPMENT |
| 2697 | 351 | War of the chatbots: Bard, Bing Chat, ChatGPT, Ernie and beyond. The new AI gold… |
| 2700 | 2546 | An artificial intelligence algorithmic approach to ethical decision-making in hu… |
| 2702 | 600 | The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskill… |
| 2704 | 602 | Interdisciplinary engineering education: A review of vision, teaching, and suppo… |
| 2707 | 2086 | Acceptance of artificial intelligence among pre-service teachers: a multigroup a… |
| 2708 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2709 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2710 | 360 | Artificial Intelligence in Education: A Review |
| 2711 | 1081 | Active Particles in Complex and Crowded Environments |
| 2712 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 2713 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 2714 | 1923 | A strategic framework for artificial intelligence in marketing |
| 2715 | 315 | Fertility, mortality, migration, and population scenarios for 195 countries and … |
| 2716 | 679 | Artificial intelligence in higher education: the state of the field |
| 2717 | 1233 | Technology Roadmap for Flexible Sensors |
| 2718 | 465 | A survey on large language model based autonomous agents |
| 2719 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 2720 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 2721 | 373 | How Technology Is Changing Work and Organizations |
| 2722 | 374 | Ethical principles for artificial intelligence in education |
| 2723 | 379 | COVID-19 and digital disruption in UK universities: afflictions and affordances … |
| 2724 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 2725 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 2726 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 2727 | 385 | The impact of simulation-based training in medical education: A review |
| 2728 | 328 | Impact of Coronavirus Pandemic on Education |
| 2729 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 2730 | 1341 | The Art of Building Small: From Molecular Switches to Motors (Nobel Lecture) |
| 2731 | 390 | Impacts of digital technologies on education and factors influencing schools' di… |
| 2732 | 2357 | Recent Advances in Robot Learning from Demonstration |
| 2733 | 398 | Teachers’ AI digital competencies and twenty-first century skills in the post-pa… |
| 2734 | 399 | A multilevel review of artificial intelligence in organizations: Implications fo… |
| 2735 | 2638 | Big data and tactical analysis in elite soccer: future challenges and opportunit… |
| 2737 | 407 | Digital Economy as a Factor in the Technological Development of the Mineral Sect… |
| 2738 | 506 | Framework for the development and evaluation of complex interventions: gap analy… |
| 2739 | 507 | The AI generation gap: Are Gen Z students more interested in adopting generative… |
| 2740 | 2072 | The Chinese approach to artificial intelligence: an analysis of policy, ethics, … |
| 2741 | 1288 | Seven HCI Grand Challenges |
| 2742 | 1376 | Beware of metacognitive laziness: Effects of generative artificial intelligence … |
| 2743 | 2470 | Do <scp>AI</scp> chatbots improve students learning outcomes? Evidence from a me… |
| 2744 | 1154 | Cognitive Impairment After Ischemic and Hemorrhagic Stroke: A Scientific Stateme… |
| 2745 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 2746 | 345 | Artificial Intelligence and Marketing: Pitfalls and Opportunities |
| 2747 | 347 | A scoping review of artificial intelligence in medical education: BEME Guide No.… |
| 2748 | 592 | Discourses of artificial intelligence in higher education: a critical literature… |
| 2749 | 351 | War of the chatbots: Bard, Bing Chat, ChatGPT, Ernie and beyond. The new AI gold… |
| 2751 | 594 | Disability and employment – overview and highlights |
| 2752 | 2586 | Reflection on whether Chat GPT should be banned by academia from the perspective… |
| 2753 | 2546 | An artificial intelligence algorithmic approach to ethical decision-making in hu… |
| 2755 | 2112 | Ethics of AI-Enabled Recruiting and Selection: A Review and Research Agenda |
| 2757 | 1451 | The Rise of Robots in China |
| 2758 | 708 | Explainable Artificial Intelligence (XAI): Concepts, taxonomies, opportunities a… |
| 2759 | 912 | Physics-informed machine learning |
| 2760 | 761 | ChatGPT for good? On opportunities and challenges of large language models for e… |
| 2761 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2762 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2763 | 360 | Artificial Intelligence in Education: A Review |
| 2764 | 712 | Large language models encode clinical knowledge |
| 2765 | 412 | 2017 ESC Guidelines on the Diagnosis and Treatment of Peripheral Arterial Diseas… |
| 2766 | 930 | Metaverse beyond the hype: Multidisciplinary perspectives on emerging challenges… |
| 2767 | 719 | 2019 American College of Rheumatology/Arthritis Foundation Guideline for the Man… |
| 2768 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 2769 | 935 | Prevention and treatment of low back pain: evidence, challenges, and promising d… |
| 2771 | 725 | 2019 American College of Rheumatology/Arthritis Foundation Guideline for the Man… |
| 2773 | 364 | Students’ voices on generative AI: perceptions, benefits, and challenges in high… |
| 2775 | 809 | Exploring the impact of artificial intelligence on teaching and learning in high… |
| 2776 | 727 | A Metaverse: Taxonomy, Components, Applications, and Open Challenges |
| 2777 | 728 | Machine Learning Interpretability: A Survey on Methods and Metrics |
| 2779 | 955 | What Is the Impact of ChatGPT on Education? A Rapid Review of the Literature |
| 2780 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 2782 | 810 | ChatGPT: Bullshit spewer or the end of traditional assessments in higher educati… |
| 2783 | 1923 | A strategic framework for artificial intelligence in marketing |
| 2785 | 776 | Explainable Artificial Intelligence (XAI): What we know and what is left to atta… |
| 2786 | 2615 | Nurturing care: promoting early childhood development |
| 2792 | 732 | 2016 European Guidelines on cardiovascular disease prevention in clinical practi… |
| 2794 | 465 | A survey on large language model based autonomous agents |
| 2798 | 683 | Artificial intelligence in education: Addressing ethical challenges in K-12 sett… |
| 2801 | 369 | A comprehensive AI policy education framework for university teaching and learni… |
| 2802 | 1239 | Examining Science Education in ChatGPT: An Exploratory Study of Generative Artif… |
| 2803 | 1266 | 2016 SOSORT guidelines: orthopaedic and rehabilitation treatment of idiopathic s… |
| 2804 | 738 | Ultra‐processed foods and the nutrition transition: Global, regional and nationa… |
| 2806 | 371 | Ethics of AI in Education: Towards a Community-Wide Framework |
| 2807 | 372 | Cardiovascular Health in African Americans: A Scientific Statement From the Amer… |
| 2809 | 611 | Alcohol use and burden for 195 countries and territories, 1990–2016: a systemati… |
| 2810 | 414 | 2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Management of Atrial Fibri… |
| 2812 | 724 | Management of Immune-Related Adverse Events in Patients Treated With Immune Chec… |
| 2813 | 727 | A Metaverse: Taxonomy, Components, Applications, and Open Challenges |
| 2814 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 2817 | 316 | KDIGO 2020 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 2818 | 2790 | ESPEN guideline on clinical nutrition and hydration in geriatrics |
| 2821 | 316 | KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 2822 | 2811 | Thyroid cancer: ESMO Clinical Practice Guidelines for diagnosis, treatment and f… |
| 2823 | 2791 | 4th ESO–ESMO International Consensus Guidelines for Advanced Breast Cancer (ABC … |
| 2825 | 372 | Cardiovascular Health in African Americans: A Scientific Statement From the Amer… |
| 2827 | 428 | Application of Artificial Intelligence-Based Technologies in the Healthcare Indu… |
| 2832 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2833 | 2811 | Early breast cancer: ESMO Clinical Practice Guideline for diagnosis, treatment a… |
| 2834 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 2839 | 2623 | Smart wearable devices in cardiovascular care: where we are and how to move forw… |
| 2841 | 439 | Lower Extremity Peripheral Artery Disease: Contemporary Epidemiology, Management… |
| 2845 | 443 | International HRM insights for navigating the COVID-19 pandemic: Implications fo… |
| 2850 | 330 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2851 | 2524 | The Lancet Commission on prostate cancer: planning for the surge in cases |
| 2852 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 2853 | 453 | Expanding Qualitative Research Interviewing Strategies: Zoom Video Communication… |
| 2854 | 399 | A multilevel review of artificial intelligence in organizations: Implications fo… |
| 2856 | 1139 | The International Society for Heart and Lung Transplantation (ISHLT) guidelines … |
| 2858 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 2859 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 2860 | 379 | COVID-19 and digital disruption in UK universities: afflictions and affordances … |
| 2861 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2862 | 473 | Metaverse marketing: How the metaverse will shape the future of consumer researc… |
| 2863 | 330 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2864 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 2865 | 453 | Expanding Qualitative Research Interviewing Strategies: Zoom Video Communication… |
| 2866 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 2867 | 2078 | Pandemics: Implications for research and practice in industrial and organization… |
| 2868 | 352 | The WPA- Lancet Psychiatry Commission on the Future of Psychiatry |
| 2869 | 600 | The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskill… |
| 2871 | 2199 | The Evolution of Work from Home |
| 2872 | 1407 | A critical evaluation, challenges, and future perspectives of using artificial i… |
| 2873 | 2094 | Expanding the Impact of the Psychology of Working: Engaging Psychology in the St… |
| 2874 | 1554 | The future of <scp>AI</scp> and education: Some cautionary notes |
| 2875 | 1966 | Enhancing Work Productivity through Generative Artificial Intelligence: A Compre… |
| 2876 | 2099 | Blended Learning Tools and Practices: A Comprehensive Analysis |
| 2877 | 2101 | Depression in medical students: current insights |
| 2879 | 1968 | Roles, Users, Benefits, and Limitations of Chatbots in Health Care: Rapid Review |
| 2883 | 2118 | A Call to Action on Assessing and Mitigating Bias in Artificial Intelligence App… |
| 2886 | 1969 | Challenging Cognitive Load Theory: The Role of Educational Neuroscience and Arti… |
| 2888 | 1970 | Predicted Influences of Artificial Intelligence on the Domains of Nursing: Scopi… |
| 2889 | 1971 | A Comprehensive Study of ChatGPT: Advancements, Limitations, and Ethical Conside… |
| 2891 | 1972 | Life Crafting as a Way to Find Purpose and Meaning in Life |
| 2893 | 1973 | Improving Mental Health Services: A 50-Year Journey from Randomized Experiments … |
| 2898 | 2505 | Into the Storm: Ecological and Sociological Impediments to Black Males’ Persiste… |
| 2899 | 1974 | Optimizing Students’ Mental Health and Academic Performance: AI-Enhanced Life Cr… |
| 2900 | 1975 | Chatbot application in a 5th grade science course |
| 2901 | 1977 | Designing Human-centered AI for Mental Health: Developing Clinically Relevant Ap… |
| 2902 | 2380 | Explainable AI and machine learning: performance evaluation and explainability o… |
| 2903 | 1978 | Prospers and Obstacles in Using Artificial Intelligence in Saudi Arabia Higher E… |
| 2905 | 1980 | Designing a Chatbot for a Brief Motivational Interview on Stress Management: Qua… |
| 2908 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2909 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 2910 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 2911 | 714 | 2016 Guidelines of the American Society of Mammalogists for the use of wild mamm… |
| 2912 | 413 | Interventions for preventing obesity in children |
| 2913 | 362 | The Gender Wage Gap: Extent, Trends, and Explanations |
| 2914 | 727 | A Metaverse: Taxonomy, Components, Applications, and Open Challenges |
| 2916 | 465 | A survey on large language model based autonomous agents |
| 2917 | 534 | Advances in Social Media Research: Past, Present and Future |
| 2918 | 2795 | An Introduction to Deep Reinforcement Learning |
| 2919 | 537 | Towards the sustainable discovery and development of new antibiotics |
| 2922 | 743 | Work organization and mental health problems in PhD students |
| 2924 | 745 | The role of artificial intelligence in healthcare: a structured literature revie… |
| 2925 | 374 | Ethical principles for artificial intelligence in education |
| 2926 | 748 | Factors Determining the Behavioral Intention to Use Mobile Learning: An Applicat… |
| 2928 | 753 | Virtual reality and the transformation of medical education |
| 2929 | 562 | Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Emp… |
| 2930 | 379 | COVID-19 and digital disruption in UK universities: afflictions and affordances … |
| 2931 | 323 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2934 | 2836 | A Review of the Role of Artificial Intelligence in Healthcare |
| 2937 | 1121 | International clinical practice recommendations on the definition, diagnosis, as… |
| 2939 | 2840 | Automation, Algorithms, and Beyond: Why Work Design Matters More Than Ever in a … |
| 2944 | 391 | Systematically reviewing remote e-workers’ well-being at work: a multidimensiona… |
| 2946 | 1735 | Reskilling and Upskilling the Future-ready Workforce for Industry 4.0 and Beyond |
| 2949 | 330 | A global outlook to the interruption of education due to COVID-19 pandemic: Navi… |
| 2950 | 2631 | Service robot implementation: a theoretical framework and research agenda |
| 2951 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 2954 | 2176 | Participatory action research |
| 2955 | 450 | Teacher assessment literacy in practice: A reconceptualization |
| 2958 | 915 | 2016 European Guidelines on cardiovascular disease prevention in clinical practi… |
| 2961 | 1068 | Digital transformation: A multidisciplinary reflection and research agenda |
| 2962 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 2963 | 358 | High-quality health systems in the Sustainable Development Goals era: time for a… |
| 2964 | 920 | The updated Consolidated Framework for Implementation Research based on user fee… |
| 2966 | 360 | Artificial Intelligence in Education: A Review |
| 2967 | 310 | The Lancet Commission on global mental health and sustainable development |
| 2968 | 715 | Dementia prevention, intervention, and care: 2024 report of the Lancet standing … |
| 2970 | 413 | Interventions for preventing obesity in children |
| 2971 | 362 | The Gender Wage Gap: Extent, Trends, and Explanations |
| 2972 | 976 | An overview of clinical decision support systems: benefits, risks, and strategie… |
| 2973 | 927 | Revolutionizing healthcare: the role of artificial intelligence in clinical prac… |
| 2974 | 928 | Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and… |
| 2975 | 929 | CDC Guideline for Prescribing Opioids for Chronic Pain — United States, 2016 |
| 2976 | 718 | Global burden of 288 causes of death and life expectancy decomposition in 204 co… |
| 2977 | 930 | Metaverse beyond the hype: Multidisciplinary perspectives on emerging challenges… |
| 2978 | 978 | Global burden and strength of evidence for 88 risk factors in 204 countries and … |
| 2979 | 979 | Global, regional, and national deaths, prevalence, disability-adjusted life year… |
| 2980 | 719 | 2019 American College of Rheumatology/Arthritis Foundation Guideline for the Man… |
| 2981 | 363 | Setting the future of digital and social media marketing research: Perspectives … |
| 2982 | 1217 | TRIPOD+AI statement: updated guidance for reporting clinical prediction models t… |
| 2983 | 1091 | 2023 ESC Guidelines for the management of cardiomyopathies |
| 2984 | 415 | WHO World Mental Health Surveys International College Student Project: Prevalenc… |
| 2986 | 937 | Global mortality associated with 33 bacterial pathogens in 2019: a systematic an… |
| 2987 | 939 | Modules for Experiments in Stellar Astrophysics ( ): Convective Boundaries, Elem… |
| 2988 | 940 | Online University Teaching During and After the Covid-19 Crisis: Refocusing Teac… |
| 2989 | 941 | Guidelines for Perioperative Care in Elective Colorectal Surgery: Enhanced Recov… |
| 2990 | 990 | International Consensus on Use of Continuous Glucose Monitoring |
| 2991 | 942 | Colorectal cancer screening for average‐risk adults: 2018 guideline update from … |
| 2992 | 725 | 2019 American College of Rheumatology/Arthritis Foundation Guideline for the Man… |
| 2993 | 997 | How mental health care should change as a consequence of the COVID-19 pandemic |
| 2994 | 950 | Understanding and misunderstanding randomized controlled trials |
| 2995 | 727 | A Metaverse: Taxonomy, Components, Applications, and Open Challenges |
| 2996 | 954 | Dental caries |
| 2997 | 769 | The technology acceptance model (TAM): A meta-analytic structural equation model… |
| 2999 | 463 | Digital Twin: Values, Challenges and Enablers From a Modeling Perspective |
| 3000 | 1261 | CDC Clinical Practice Guideline for Prescribing Opioids for Pain<b>—</b>United S… |
| 3001 | 2781 | Mental Health Surveillance Among Children — United States, 2013–2019 |
| 3002 | 1262 | Effectiveness of brief alcohol interventions in primary care populations |
| 3003 | 1040 | Clinical practice guidelines for the management of non-specific low back pain in… |
| 3004 | 2615 | Nurturing care: promoting early childhood development |
| 3008 | 1362 | A Review of Artificial Intelligence (AI) in Education from 2010 to 2020 |
| 3009 | 381 | Embracing the future of Artificial Intelligence in the classroom: the relevance … |
| 3010 | 384 | Unlocking the value of artificial intelligence in human resource management thro… |
| 3011 | 386 | Human resource management in the age of generative artificial intelligence: Pers… |
| 3012 | 398 | Teachers’ AI digital competencies and twenty-first century skills in the post-pa… |
| 3013 | 507 | The AI generation gap: Are Gen Z students more interested in adopting generative… |
| 3014 | 858 | The dark side of generative artificial intelligence: A critical analysis of cont… |
| 3015 | 2470 | Do <scp>AI</scp> chatbots improve students learning outcomes? Evidence from a me… |
| 3016 | 1439 | Managing the Strategic Transformation of Higher Education through Artificial Int… |
| 3017 | 351 | War of the chatbots: Bard, Bing Chat, ChatGPT, Ernie and beyond. The new AI gold… |
| 3018 | 2542 | The impact of a virtual teaching assistant (chatbot) on students' learning in Gh… |
| 3019 | 1386 | The promise and challenges of generative AI in education |
| 3020 | 600 | The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskill… |
| 3021 | 1392 | Promises and challenges of generative artificial intelligence for human learning |
| 3022 | 2086 | Acceptance of artificial intelligence among pre-service teachers: a multigroup a… |
| 3023 | 1489 | Unlocking the Potential: A Comprehensive Evaluation of Augmented Reality and Vir… |
| 3024 | 2410 | Speculative futures on ChatGPT and generative artificial intelligence (AI): A co… |
| 3025 | 2592 | RETRACTED ARTICLE: Impact of artificial intelligence on human loss in decision m… |
| 3026 | 2602 | Design and validation of the <scp>AI</scp> literacy questionnaire: The affective… |
| 3027 | 2096 | Leveraging AI in E-Learning: Personalized Learning and Adaptive Assessment throu… |
| 3032 | 1969 | Challenging Cognitive Load Theory: The Role of Educational Neuroscience and Arti… |
| 3048 | 2384 | ChatGPT—A Challenging Tool for the University Professors in Their Teaching Pract… |
| 3052 | 1979 | APPLICATION OF EYE-TRACKING TECHNOLOGY DUAL EYE TRACKING (DUET) IN THE STUDY OF … |
| 3055 | 1980 | Designing a Chatbot for a Brief Motivational Interview on Stress Management: Qua… |
| 3058 | 761 | ChatGPT for good? On opportunities and challenges of large language models for e… |
| 3059 | 459 | Artificial Intelligence (AI): Multidisciplinary perspectives on emerging challen… |
| 3060 | 359 | Opinion Paper: “So what if ChatGPT wrote it?” Multidisciplinary perspectives on … |
| 3061 | 310 | The Lancet Commission on global mental health and sustainable development |
| 3062 | 413 | Interventions for preventing obesity in children |
| 3063 | 362 | The Gender Wage Gap: Extent, Trends, and Explanations |
| 3064 | 461 | A Review of Self-regulated Learning: Six Models and Four Directions for Research |
| 3067 | 950 | Understanding and misunderstanding randomized controlled trials |
| 3068 | 313 | Basic psychological need theory: Advancements, critical themes, and future direc… |
| 3069 | 2781 | Mental Health Surveillance Among Children — United States, 2013–2019 |
| 3071 | 780 | Accelerate progress—sexual and reproductive health and rights for all: report of… |
| 3076 | 374 | Ethical principles for artificial intelligence in education |
| 3077 | 692 | Motivation to learn: an overview of contemporary theories |
| 3078 | 322 | Psychological impacts from COVID-19 among university students: Risk factors acro… |
| 3082 | 383 | Connecting Competences and Pedagogical Approaches for Sustainable Development in… |
| 3084 | 1121 | International clinical practice recommendations on the definition, diagnosis, as… |
| 3085 | 387 | Aligning teacher competence frameworks to 21st century challenges: The case for … |
| 3087 | 1342 | Students’ online learning challenges during the pandemic and how they cope with … |
| 3090 | 391 | Systematically reviewing remote e-workers’ well-being at work: a multidimensiona… |
| 3091 | 2945 | ChatGPT and Open-AI Models: A Preliminary Review |
| 3092 | 1734 | Prejudice Reduction: Progress and Challenges |
| 3093 | 820 | Developing evaluative judgement: enabling students to make decisions about the q… |
| 3094 | 1347 | Effect of Motivation, Leadership, and Organizational Culture on Satisfaction and… |
| 3098 | 393 | Creativity, Critical Thinking, Communication, and Collaboration: Assessment, Cer… |
| 3100 | 2176 | Participatory action research |
| 3101 | 487 | A research framework of smart education |
| 3106 | 396 | Entrepreneurship Education through Successful Entrepreneurial Models in Higher E… |
| 3164 | 3108 | Recensione del libro "Orientamento educativo e professionale" Review of the book… |
| 3165 | 3110 | Neostandard o substandard? Criteri metodologici di orientamento |
| 3167 | 3111 | Sistemi educativi, orientamento, lavoro. Nuove generazioni e ricerca pedagogica |
| 3168 | 3112 | Il Documento Condiviso di Orientamento Etico Assistenziale nella Consulenza di E… |
| 3170 | 3113 | Ischemia acuta di un arto: orientamento diagnostico, gestione terapeutica |
| 3177 | 3108 | Recensione del libro "Orientamento educativo e professionale" Review of the book… |
| 3178 | 3110 | Neostandard o substandard? Criteri metodologici di orientamento |
| 3179 | 3111 | Sistemi educativi, orientamento, lavoro. Nuove generazioni e ricerca pedagogica |
| 3180 | 3112 | Il Documento Condiviso di Orientamento Etico Assistenziale nella Consulenza di E… |
| 3184 | 3182 | Editorial |
| 3185 | 3182 | Editorial |
| 3186 | 3182 | Editorial |
| 3187 | 3182 | Editorial |
| 3188 | 3182 | Editorial |
| 3189 | 3182 | Editorial |
| 3190 | 3182 | Editorial |
| 3191 | 3182 | Editorial |
| 3192 | 3182 | Editorial |
| 3194 | 3182 | Editorial |
| 3195 | 3182 | Editorial |
| 3196 | 3182 | Editorial |
| 3197 | 3182 | Editorial |
| 3211 | 3209 | Perfil e identidade do tutor em cursos na modalidade a distância do IFAL vincula… |
| 3244 | 3241 | Multiple drugs |
| 3246 | 3241 | Multiple drugs |
| 3248 | 3241 | Multiple drugs |
| 3249 | 3241 | Multiple drugs |
| 3251 | 3241 | Multiple drugs |
| 3255 | 3241 | Multiple drugs |
| 3261 | 3241 | Multiple drugs |
| 3268 | 3241 | Multiple drugs |
| 3271 | 3241 | Multiple drugs |
| 3273 | 3241 | Multiple drugs |
| 3275 | 3274 | Commento alle linee guida “Gestione delle patologie andrologiche dall’età pediat… |
| 3288 | 104 | Migrants and italian inner areas for an anti-fragility strategy [Migranti e aree… |
| 3289 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 3295 | 266 | Lavoro e digitalizzazione: introduzione alla sezione monografica |
| 3297 | 8 | Il metodo di studio come «prima misura compensativa» per l’inclusione degli alli… |
| 3298 | 111 | Adolescenti al tempo del Covid-19: una riflessione sul significato di vivere “at… |
| 3299 | 9 | Educazione ed innovazione sociale. L’apprendimento trasformativo nella formazion… |
| 3304 | 3302 | Osservatorio sulla componentistica automotive italiana 2017 |
| 3306 | 115 | La pianificazione della sostenibilità nelle aziende familiari: il ruolo dei key … |
| 3309 | 279 | Il rischio di greenwashing nella comunicazione per la sostenibilità: implicazion… |
| 3311 | 3302 | Osservatorio sulla componentistica automotive italiana 2021 |
| 3322 | 24 | L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata |
| 3323 | 289 | Medicina 4.0. Un’introduzione |
| 3326 | 25 | Le dimensioni dell’innovazione: Un framework per la valutazione dei processi di … |
| 3328 | 132 | Cultura 3.0: un nuovo paradigma di creazione del valore |
| 3329 | 28 | ELEMENTI UTILI PER UNA DIDATTICA DELL’ITALIANO L2 ALLA LUCE DELLA RICERCA ACQUIS… |
| 3333 | 3281 | Elementi per una Strategia Nazionale di Adattamento ai Cambiamenti Climatici |
| 3334 | 0 | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDIMENTO, INSEGNAMENTO,… |
| 3335 | 259 | I cento anni di Porto Marghera (1917-2017) |
| 3337 | 3282 | Raccomandazioni clinico-terapeutiche sull'osteonecrosi delle ossa mascellari ass… |
| 3343 | 261 | La linea Guittone-Monte e la nuova parola poetica |
| 3346 | 3283 | Primo rapporto sul secondo welfare in Italia |
| 3348 | 3284 | Energia e innovazione tra flussi globali e circuiti locali |
| 3350 | 3286 | Lingua italiana e questioni di genere. Riflessi linguistici di un mutamento soci… |
| 3351 | 151 | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUMENTI PER UNA GLOTTODI… |
| 3352 | 104 | Migrants and italian inner areas for an anti-fragility strategy [Migranti e aree… |
| 3354 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 3357 | 3290 | Dispersione scolastica. Ascoltare i protagonisti per comprenderla e prevenirla |
| 3358 | 0 | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDIMENTO, INSEGNAMENTO,… |
| 3360 | 3 | ESPLORARE LE LINGUE IN CLASSE. STRUMENTI E RISORSE PER UN LABORATORIO DI "ÉVEIL … |
| 3364 | 3291 | La fine del colonialismo italiano tra storia e memoria |
| 3370 | 203 | La lingua italiana in una prospettiva di genere |
| 3371 | 3292 | Faculty Development in Italia. Valorizzazione delle competenze didattiche dei do… |
| 3375 | 3293 | La narrazione scritta come elemento di valutazione del tirocinio universitario |
| 3377 | 3294 | Insegnare a scrivere nella scuola primaria. Il progetto Osservare l'interlingua |
| 3378 | 266 | Lavoro e digitalizzazione: introduzione alla sezione monografica |
| 3382 | 3338 | Management della scienza e trasferimento di conoscenza |
| 3383 | 1 | Affrontare i primi esami: motivazione, supporto all’autonomia e percezione di co… |
| 3384 | 3284 | Energia e innovazione tra flussi globali e circuiti locali |
| 3385 | 3285 | Verso la neutralità climatica di architetture e città green: Approcci, indirizzi… |
| 3386 | 104 | Migrants and italian inner areas for an anti-fragility strategy [Migranti e aree… |
| 3387 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 3388 | 3368 | Arsinoe 3D. La narrazione digitale di uno scavo archeologico |
| 3389 | 3292 | Faculty Development in Italia. Valorizzazione delle competenze didattiche dei do… |
| 3390 | 3293 | La narrazione scritta come elemento di valutazione del tirocinio universitario |
| 3394 | 9 | Educazione ed innovazione sociale. L’apprendimento trasformativo nella formazion… |
| 3396 | 115 | La pianificazione della sostenibilità nelle aziende familiari: il ruolo dei key … |
| 3399 | 3307 | Valutazione, apprendimento e innovazione nelle azioni di welfare territoriale |
| 3400 | 278 | Aprire il dibattito sui commons rurali di montagna nelle regioni alpine in cambi… |
| 3401 | 3310 | Performances and potential of a productive urban green infrastructure |
| 3402 | 120 | Appraisals in Italy Identity, contents, prospects |
| 3403 | 3313 | Verso la neutralità climatica di architetture e città green |
| 3404 | 17 | Destrutturare l’aula, ma con metodo: spazi e orizzonti epistemologici per una di… |
| 3405 | 3314 | Storie della Biennale di Venezia |
| 3408 | 20 | Patrimonio culturale e work-related learning.Un laboratorio per le career manage… |
| 3409 | 170 | On competences, and in particular on personal competences often called soft skil… |
| 3411 | 3318 | Impresa 4.0: Siamo pronti alla quarta rivoluzione industriale? |
| 3415 | 132 | Cultura 3.0: un nuovo paradigma di creazione del valore |
| 3417 | 295 | Approccio Sistemico Vitale e aspect based sentiment analysis per il governo del … |
| 3418 | 52 | Verso un modello di self-directed career management: una proposta di tirocinio d… |
| 3419 | 32 | Progetti e luoghi nella riorganizzazione dei servizi di welfare. Una sperimentaz… |
| 3423 | 147 | Co-creare prodotti e processi con i clienti: i servizi degli Open Innovation Int… |
| 3426 | 42 | I media digitali come strumenti per “esercitare e performare” la genitorialità (… |
| 3431 | 3339 | La battaglia di Himera (480 a. C.) nelle interpretazioni storiografiche antiche … |
| 3432 | 3341 | Non finirò di scrivere sul mare: natureza, beleza, mito |
| 3434 | 3345 | Il racconto elegiaco di Ovidio |
| 3435 | 3286 | Lingua italiana e questioni di genere. Riflessi linguistici di un mutamento soci… |
| 3436 | 3287 | PAROLE, LINGUE E ALFABETI NELLA CLASSE MULTICULTURALE |
| 3438 | 3290 | Dispersione scolastica. Ascoltare i protagonisti per comprenderla e prevenirla |
| 3439 | 3368 | Arsinoe 3D. La narrazione digitale di uno scavo archeologico |
| 3440 | 3372 | Quanto scommettiamo? Ecologia letteraria, educazione ambientale e ‘Le Cosmicomic… |
| 3441 | 3293 | La narrazione scritta come elemento di valutazione del tirocinio universitario |
| 3442 | 3294 | Insegnare a scrivere nella scuola primaria. Il progetto Osservare l'interlingua |
| 3443 | 3379 | La tradizione giuridica contro-egemonica in Ecuador e Bolivia |
| 3445 | 3303 | La "svolta" Taricco e la potenziale "sovversione di sistema": le ragioni dei con… |
| 3454 | 3307 | Valutazione, apprendimento e innovazione nelle azioni di welfare territoriale |
| 3456 | 3447 | GUIDA PER LO SVILUPPO E L’ATTUAZIONE DI CURRICOLI PER UNA EDUCAZIONE PLURILINGUE… |
| 3460 | 3316 | Teoria della Formazione. Ricostruire la Pedagogia |
| 3462 | 3410 | La lista della spesa e altri progetti |
| 3463 | 3412 | Iperestetica. Arte, natura, vita quotidiana e nuove tecnologie |
| 3465 | 3413 | Aspetti teorico-metodologici e analisi dei dati nella ricerca in psicoterapia. P… |
| 3467 | 22 | La biografia nella storiografia e nella storiografia dell’educazione. Linee evol… |
| 3468 | 3414 | RESILIENZA E REGOLAZIONE DELLE EMOZIONI. UN APPROCCIO MULTIMODALE |
| 3470 | 181 | Terza Missione, Comunicazione, e Biblioteche accademiche |
| 3473 | 302 | TEMPO E ASPETTO NELLE INTERLINGUE DI APPRENDENTI DI ITALIANO: CONSIDERAZIONI MET… |
| 3483 | 3294 | Insegnare a scrivere nella scuola primaria. Il progetto Osservare l'interlingua |
| 3484 | 3296 | Dislessia, disgrafia e didattica inclusiva |
| 3486 | 9 | Educazione ed innovazione sociale. L’apprendimento trasformativo nella formazion… |
| 3491 | 3315 | Orientamento universitario in itinere: principali modalità e strumenti |
| 3497 | 34 | “Testi digitali interattivi” per il recupero nella matematica nel progetto per l… |
| 3499 | 245 | L’abbandono precoce dell’istruzione e della formazione in Europa: cause, interve… |
| 3507 | 58 | L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public enga… |
| 3511 | 59 | Educare alla scelta della scuola secondaria di secondo grado e orientare per pre… |
| 3524 | 9 | Per una riflessione sull'innovazione in Adult Education |
| 3534 | 50 | La porta di entrata per la comprensione di un problema: la lettura del testo |
| 3535 | 3294 | Insegnare a scrivere nella scuola primaria. Il progetto Osservare l'interlingua |
| 3536 | 3296 | Dislessia, disgrafia e didattica inclusiva |
| 3538 | 9 | Educazione ed innovazione sociale. L’apprendimento trasformativo nella formazion… |
| 3539 | 3452 | La relazione genitore-bambino. Dalla psicoanalisi infantile alle nuove prospetti… |
| 3540 | 3489 | I formati pedagogici nelle pratiche degli insegnanti |
| 3541 | 3490 | Valutazione dell’impatto della nuova versione di un manuale per la promozione de… |
| 3543 | 3315 | Orientamento universitario in itinere: principali modalità e strumenti |
| 3544 | 170 | On competences, and in particular on personal competences often called soft skil… |
| 3545 | 3321 | Impresa, Management e distorsioni comportamentali. Un approccio cognitivo alla g… |
| 3546 | 3493 | LA MOTIVAZIONE NEGLI APPRENDIMENTI LINGUISTICI: APPROCCI TEORICI E IMPLICAZIONI … |
| 3547 | 3414 | RESILIENZA E REGOLAZIONE DELLE EMOZIONI. UN APPROCCIO MULTIMODALE |
| 3548 | 52 | Verso un modello di self-directed career management: una proposta di tirocinio d… |
| 3555 | 3501 | LO SVILUPPO PROFESSIONALE DELL’EDUCATORE LINGUISTICO INCLUSIVO ATTRAVERSO L’OSSE… |
| 3556 | 3502 | Quando un buon insegnate fa una buona lezione? Uno studio sulle caratteristiche … |
| 3557 | 3504 | Il successo formativo per prevenire la dispersione: gli effetti di una didattica… |
| 3561 | 3508 | L’evoluzione degli atteggiamenti verso la matematica e il suo insegnamento degli… |
| 3569 | 3520 | Formazione e-learning degli insegnanti e pensiero creativo |
| 3574 | 3522 | The impact of teacher self-efficacy and self-regulated learning on school dropou… |
| 3577 | 9 | Per una riflessione sull'innovazione in Adult Education |
| 3581 | 3526 | TRADUZIONE, ADATTAMENTO E VALIDAZIONE DI UN QUESTIONARIO SU MOTIVAZIONE E DISPOS… |
| 3583 | 3286 | Lingua italiana e questioni di genere. Riflessi linguistici di un mutamento soci… |
| 3584 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 3591 | 54 | "Destinazione Università": un percorso innovativo online di orientamento per lo … |
| 3602 | 72 | LA SFIDA DELLA DIDATTICA A DISTANZA IN UNA UNIVERSITÀ SUDANESE: LA VALUTAZIONE D… |
| 3633 | 20 | Patrimonio culturale e work-related learning.Un laboratorio per le career manage… |
| 3634 | 137 | Adult Education Perspectives in a Changing World: from the Learning to the Job C… |
| 3635 | 3421 | Percorsi educativi dedicati alla Fisica nel portale della Rete dei Musei Univers… |
| 3637 | 56 | Istruzione, formazione, lavoro: scenari complessi. |
| 3638 | 59 | Educare alla scelta della scuola secondaria di secondo grado e orientare per pre… |
| 3639 | 3566 | Orientamento e formazione insegnanti. Un modello di formazione del tutor di tiro… |
| 3640 | 3517 | Cosa mi aspetto dall’Università? Un’esperienza di orientamento e … gli studenti … |
| 3641 | 3578 | Nuovi paradigmi formativi per una nuova integrazione tra scuola e lavoro : svilu… |
| 3645 | 78 | Assessment and guidance: the central role of students |
| 3646 | 78 | Assessment and guidance: the central role of students |
| 3659 | 95 | Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nell… |
| 3676 | 254 | Professione orientatore: analisi comparativa tra Italia e altre nazioni europee |
| 3684 | 3315 | Orientamento universitario in itinere: principali modalità e strumenti |
| 3685 | 52 | Verso un modello di self-directed career management: una proposta di tirocinio d… |
| 3686 | 54 | "Destinazione Università": un percorso innovativo online di orientamento per lo … |
| 3687 | 58 | L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public enga… |
| 3688 | 3566 | Orientamento e formazione insegnanti. Un modello di formazione del tutor di tiro… |
| 3690 | 3642 | Insegnare, oggi, all’Università. Un Master per la didattica universitaria |
| 3692 | 75 | Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazion… |
| 3694 | 3643 | Per costruire competenze orientative: ambienti di apprendimento e professionalit… |
| 3699 | 3650 | L’esperienza istituzionale del Gruppo Orientamento in ingresso – Commissione CRU… |
| 3700 | 3653 | Orientare e orientarsi. Dispositivi ed esperienze per l’educazione alla scelta i… |
| 3702 | 3654 | L'orientamento, il tutorato e l'empowerment in presenza e a distanza nella trans… |
| 3712 | 253 | Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot:… |
| 3714 | 3672 | STORIES OF RESTART:HOW ADULTS COPE WITH UNEMPLOYMENT |
| 3722 | 9 | Educazione ed innovazione sociale. L’apprendimento trasformativo nella formazion… |
| 3724 | 54 | "Destinazione Università": un percorso innovativo online di orientamento per lo … |
| 3725 | 9 | Per una riflessione sull'innovazione in Adult Education |
| 3730 | 3691 | L’universita come laboratorio diricerca, orientamento e cittadinanza. L’esperien… |
| 3731 | 74 | Guidance teaching versus school dropout: a training path for teachers in the «in… |
| 3733 | 3617 | Summer Learning Loss: esplorare il potenziale del partenariato scuola-studente-O… |
| 3734 | 3696 | L’universita come luogo di formazione del cittadino? Note per una discussione |
| 3742 | 92 | Albi illustrati e libri tattili al museo: educare lo sguardo per avvicinare alla… |
| 3743 | 3703 | Nell’Universita un’esperienza di orientamento per pensare futuri possibili con s… |
| 3748 | 3660 | Rethinking PCTO with Student Voice: opportunities, challenges, and perspectives … |
| 3754 | 3665 | PCTO quality indicators, student satisfaction, and school dropout: a study in th… |
| 3762 | 3670 | Dentro e fuori dalla scuola |
| 3772 | 261 | La linea Guittone-Monte e la nuova parola poetica |
| 3773 | 3286 | Lingua italiana e questioni di genere. Riflessi linguistici di un mutamento soci… |
| 3774 | 3290 | Dispersione scolastica. Ascoltare i protagonisti per comprenderla e prevenirla |
| 3775 | 3361 | Diseguaglianze e discontinuità nel governo delle grandi metropoli. Un'agenda di … |
| 3776 | 8 | Il metodo di studio come «prima misura compensativa» per l’inclusione degli alli… |
| 3779 | 3307 | Valutazione, apprendimento e innovazione nelle azioni di welfare territoriale |
| 3780 | 3308 | Immagini di territori metropolitani |
| 3781 | 14 | Sustainability mindset: a challenge for educational professions? |
| 3782 | 3315 | Orientamento universitario in itinere: principali modalità e strumenti |
| 3783 | 3317 | Nuove Alleanze per un welfare che cambia : Quarto Rapporto sul secondo welfare i… |
| 3784 | 170 | On competences, and in particular on personal competences often called soft skil… |
| 3786 | 24 | L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata |
| 3787 | 3324 | Rapporto 2014. Gli immigrati in Lombardia |
| 3788 | 25 | Le dimensioni dell’innovazione: Un framework per la valutazione dei processi di … |
| 3789 | 3585 | Quale università dopo il PNRR? |
| 3791 | 3313 | Verso la neutralità climatica di architetture e città green |
| 3793 | 33 | Il docente inclusivo tra bisogni formativi e pratiche didattiche. Un’indagine em… |
| 3794 | 3477 | Condizioni socio-economiche delle famiglie e rendimento scolastico: un’indagine … |
| 3796 | 34 | “Testi digitali interattivi” per il recupero nella matematica nel progetto per l… |
| 3797 | 36 | La psicologia e il teatro nella riflessione gesuitica europea del Cinque-Seicent… |
| 3804 | 245 | L’abbandono precoce dell’istruzione e della formazione in Europa: cause, interve… |
| 3806 | 246 | LO SPAZIO DELL'ASSENZA: GEOGRAFIA E DIDATTICA A DISTANZA DI MASSA |
| 3813 | 3504 | Il successo formativo per prevenire la dispersione: gli effetti di una didattica… |
| 3815 | 55 | Una Scuola dell’infanzia accogliente, tra aspettative delle famiglie immigrate e… |
| 3817 | 56 | Istruzione, formazione, lavoro: scenari complessi. |
| 3818 | 57 | Didattica attiva e orientamento narrativo: un approccio integrato per favorire a… |
| 3822 | 3281 | Elementi per una Strategia Nazionale di Adattamento ai Cambiamenti Climatici |
| 3823 | 0 | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDIMENTO, INSEGNAMENTO,… |
| 3824 | 259 | I cento anni di Porto Marghera (1917-2017) |
| 3825 | 3338 | Management della scienza e trasferimento di conoscenza |
| 3826 | 3342 | I like non sono voti? La campagna sui social nelle europee 2019 |
| 3827 | 261 | La linea Guittone-Monte e la nuova parola poetica |
| 3828 | 3283 | Primo rapporto sul secondo welfare in Italia |
| 3829 | 3284 | Energia e innovazione tra flussi globali e circuiti locali |
| 3830 | 3286 | Lingua italiana e questioni di genere. Riflessi linguistici di un mutamento soci… |
| 3831 | 151 | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUMENTI PER UNA GLOTTODI… |
| 3832 | 3287 | PAROLE, LINGUE E ALFABETI NELLA CLASSE MULTICULTURALE |
| 3833 | 3353 | L’EDUCAZIONE PLURILINGUE E GLI ATTEGGIAMENTI DEGLI INSEGNANTI |
| 3834 | 3356 | COSTRUIRE TESTI, STRUTTURARE CONVERSAZIONI: LA DIDATTICA DEI SEGNALI DISCORSIVI … |
| 3835 | 3290 | Dispersione scolastica. Ascoltare i protagonisti per comprenderla e prevenirla |
| 3836 | 3358 | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDIMENTO, INSEGNAMENTO,… |
| 3838 | 3 | ESPLORARE LE LINGUE IN CLASSE. STRUMENTI E RISORSE PER UN LABORATORIO DI "ÉVEIL … |
| 3839 | 4 | Cicerone nella Controriforma. Girolamo Ragazzoni umanista e vescovo |
| 3840 | 203 | La lingua italiana in una prospettiva di genere |
| 3841 | 3292 | Faculty Development in Italia. Valorizzazione delle competenze didattiche dei do… |
| 3842 | 3374 | geografia e cooperazione allo sviluppo: prospettive e agende di ricerca |
| 3843 | 3293 | La narrazione scritta come elemento di valutazione del tirocinio universitario |
| 3844 | 3294 | Insegnare a scrivere nella scuola primaria. Il progetto Osservare l'interlingua |
| 3845 | 3379 | La tradizione giuridica contro-egemonica in Ecuador e Bolivia |
| 3847 | 3296 | Dislessia, disgrafia e didattica inclusiva |
| 3849 | 8 | Il metodo di studio come «prima misura compensativa» per l’inclusione degli alli… |
| 3850 | 9 | Educazione ed innovazione sociale. L’apprendimento trasformativo nella formazion… |
| 3851 | 3444 | DIDATTICA PROCESS DRAMA: PRINCIPI DI BASE, ESTETICA E COINVOLGIMENTO |
| 3852 | 3301 | IL CARAP, UN QUADRO DI RIFERIMENTO PER GLI APPROCCI PLURALI ALLE LINGUE E ALLE C… |
| 3853 | 3777 | Educazione linguistica inclusiva Riflessioni, ricerche ed esperienze |
| 3854 | 10 | L’Alternanza Scuola-Lavoro: uno studio qualitativo |
| 3856 | 3447 | GUIDA PER LO SVILUPPO E L’ATTUAZIONE DI CURRICOLI PER UNA EDUCAZIONE PLURILINGUE… |
| 3857 | 3450 | Micro-progettazione: pratiche a confronto. PROPIT, EAS, Flip |
| 3858 | 12 | Project design. Core contents for education and training professionals’ educatio… |
| 3859 | 3453 | Attorno al soggetto. Percorsi di riflessione tra prassi didattiche, libri di tes… |
| 3860 | 3489 | I formati pedagogici nelle pratiche degli insegnanti |
| 3862 | 3307 | Valutazione, apprendimento e innovazione nelle azioni di welfare territoriale |
| 3866 | 3456 | GUIDA PER LO SVILUPPO E L’ATTUAZIONE DI CURRICOLI PER UNA EDUCAZIONE PLURILINGUE… |
| 3867 | 13 | Nuove Segnalazioni Floristiche Italiane 3. Flora vascolare (010-021) |
| 3870 | 3310 | Performances and potential of a productive urban green infrastructure |
| 3871 | 15 | Soft skills and general education |
| 3872 | 3332 | Alle radici del welfare all'italiana : origini e futuro di un modello sociale sq… |
| 3873 | 3281 | Elementi per una Strategia Nazionale di Adattamento ai Cambiamenti Climatici |
| 3874 | 0 | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDIMENTO, INSEGNAMENTO,… |
| 3875 | 259 | I cento anni di Porto Marghera (1917-2017) |
| 3876 | 3282 | Raccomandazioni clinico-terapeutiche sull'osteonecrosi delle ossa mascellari ass… |
| 3878 | 3341 | Non finirò di scrivere sul mare: natureza, beleza, mito |
| 3879 | 3342 | I like non sono voti? La campagna sui social nelle europee 2019 |
| 3880 | 3283 | Primo rapporto sul secondo welfare in Italia |
| 3881 | 3349 | Considerazioni critiche sulla nozione di integrazione di migranti e rifugiati |
| 3882 | 3286 | Lingua italiana e questioni di genere. Riflessi linguistici di un mutamento soci… |
| 3883 | 151 | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUMENTI PER UNA GLOTTODI… |
| 3884 | 2 | Il Piano nazionale Industria 4.0: una lettura lavoristica |
| 3886 | 3356 | COSTRUIRE TESTI, STRUTTURARE CONVERSAZIONI: LA DIDATTICA DEI SEGNALI DISCORSIVI … |
| 3887 | 3290 | Dispersione scolastica. Ascoltare i protagonisti per comprenderla e prevenirla |
| 3888 | 3358 | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDIMENTO, INSEGNAMENTO,… |
| 3889 | 3362 | Sostare ai margini: Richiedenti asilo tra confinamento e accoglienza diffusa |
| 3890 | 3363 | La ricerca in psicoterapia di gruppo: Alcuni risultati e future direzioni di ric… |
| 3891 | 3365 | Arnaldo Bagnasco (a cura di), Ceto medio. Perché e come occuparsene. Una ricerca… |
| 3892 | 203 | La lingua italiana in una prospettiva di genere |
| 3893 | 3292 | Faculty Development in Italia. Valorizzazione delle competenze didattiche dei do… |
| 3894 | 3373 | La comunicazione interlinguistica in ambito giuridico. Temi, problemi e prospett… |
| 3895 | 3374 | geografia e cooperazione allo sviluppo: prospettive e agende di ricerca |
| 3896 | 3293 | La narrazione scritta come elemento di valutazione del tirocinio universitario |
| 3897 | 3294 | Insegnare a scrivere nella scuola primaria. Il progetto Osservare l'interlingua |
| 3898 | 3380 | La tecnologia della parola. Didattica inclusiva e lettura |
| 3899 | 3846 | Sillabo di riferimento per l’insegnamento dell’italiano della musica |
| 3900 | 3296 | Dislessia, disgrafia e didattica inclusiva |
| 3901 | 3848 | Modelli ed esperienze di innovazione sociale in Italia. Secondo rapporto sull'in… |
| 3904 | 3391 | Dalla produzione automatizzata agli ambienti tecnologicamente densi: la dimensio… |
| 3906 | 6 | Richiedenti asilo e sapere antropologico |
| 3908 | 8 | Il metodo di studio come «prima misura compensativa» per l’inclusione degli alli… |
| 3909 | 9 | Educazione ed innovazione sociale. L’apprendimento trasformativo nella formazion… |
| 3910 | 3300 | Guida alla redazione degli atti amministrativi. Regole e suggerimenti, a cura de… |
| 3911 | 3444 | DIDATTICA PROCESS DRAMA: PRINCIPI DI BASE, ESTETICA E COINVOLGIMENTO |
| 3912 | 3301 | IL CARAP, UN QUADRO DI RIFERIMENTO PER GLI APPROCCI PLURALI ALLE LINGUE E ALLE C… |
| 3913 | 271 | COVID-19: LA DECISIONE CLINICA IN CONDIZIONI DI CARENZA DI RISORSE E IL CRITERIO… |
| 3915 | 3777 | Educazione linguistica inclusiva Riflessioni, ricerche ed esperienze |
| 3916 | 3302 | Osservatorio sulla componentistica automotive italiana 2016 |
| 3917 | 3303 | La "svolta" Taricco e la potenziale "sovversione di sistema": le ragioni dei con… |
| 3918 | 3446 | Vita dei principi e Storia Romana, tra Simmaco e Giordane |
| 3920 | 10 | L’Alternanza Scuola-Lavoro: uno studio qualitativo |

</details>

### Record mal formati: 745 articoli (19.0%)

Nessun record viene eliminato: i problemi sono segnalati nella colonna `issues` così che ogni esclusione a valle sia una scelta esplicita e documentata.

| Problema | N | % |
|---|---|---|
| abstract assente | 538 | 13.7% |
| titolo tutto maiuscole | 121 | 3.1% |
| titolo troppo corto | 69 | 1.8% |
| abstract corto (<80 char) | 46 | 1.2% |
| autori mancanti | 43 | 1.1% |
| probabile editoriale/errata/recensione | 18 | 0.5% |
| DOI mancante | 9 | 0.2% |
| titolo vuoto | 2 | 0.1% |

<details><summary>abstract assente (538)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 13 | openalex | Nuove Segnalazioni Floristiche Italiane 3. Flora vascolare (… | https://hdl.handle.net/11573/1691977 |
| 51 | openalex | Emergenza, diritti, discriminazioni | http://hdl.handle.net/2434/739570 |
| 90 | openalex | Merito e talenti nella formazione iniziale dei docenti. Il r… | https://hdl.handle.net/10446/325465 |
| 91 | openalex | Introduzione. La formazione iniziale degli insegnanti della … | https://hdl.handle.net/10446/325585 |
| 120 | openalex | Appraisals in Italy Identity, contents, prospects | http://hdl.handle.net/10447/297133 |
| 127 | openalex | Orchestrare l'innovazione per creare valore sociale | https://openaccess.city.ac.uk/view/creators_i… |
| 132 | openalex | Cultura 3.0: un nuovo paradigma di creazione del valore | https://doi.org/10.57590/e_m-2017/1_3393532 |
| 143 | openalex | Il governo del territorio rurale: nuovi scenari per un uso s… | https://doi.org/10.13128/aestimum-6612 |
| 160 | openalex | Appraisals in Italy Identity, contents, prospects | http://hdl.handle.net/10447/297133 |
| 177 | openalex | Cultura 3.0: un nuovo paradigma di creazione del valore | https://doi.org/10.57590/e_m-2017/1_3393532 |
| 206 | openalex | Appraisals in Italy Identity, contents, prospects | http://hdl.handle.net/10447/297133 |
| 275 | openalex | Nuove Segnalazioni Floristiche Italiane 3. Flora vascolare (… | https://hdl.handle.net/11573/1691977 |
| 310 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 313 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 316 | openalex | KDIGO 2020 Clinical Practice Guideline for Diabetes Manageme… | https://doi.org/10.1016/j.kint.2020.06.019 |
| 320 | openalex | The German Socio-Economic Panel (SOEP) | https://doi.org/10.1515/jbnst-2018-0022 |
| 321 | openalex | Global kidney health 2017 and beyond: a roadmap for closing … | https://doi.org/10.1016/s0140-6736(17)30788-2 |
| 333 | openalex | The Natural History, Pathobiology, and Clinical Manifestatio… | https://doi.org/10.1007/s11481-020-09944-5 |
| 348 | openalex | Success drivers of online equity crowdfunding campaigns | https://doi.org/10.1016/j.dss.2016.04.006 |
| 352 | openalex | The WPA- Lancet Psychiatry Commission on the Future of Psych… | https://doi.org/10.1016/s2215-0366(17)30333-4 |
| 361 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 365 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 375 | openalex | Ending the neglect of global oral health: time for radical a… | https://doi.org/10.1016/s0140-6736(19)31133-x |
| 376 | openalex | The German Socio-Economic Panel (SOEP) | https://doi.org/10.1515/jbnst-2018-0022 |
| 377 | openalex | Quality of primary health care in China: challenges and reco… | https://doi.org/10.1016/s0140-6736(20)30122-7 |
| 384 | openalex | Unlocking the value of artificial intelligence in human reso… | https://doi.org/10.1016/j.hrmr.2022.100899 |
| 390 | openalex | Impacts of digital technologies on education and factors inf… | https://doi.org/10.1007/s10639-022-11431-8 |
| 398 | openalex | Teachers’ AI digital competencies and twenty-first century s… | https://doi.org/10.1007/s11423-023-10203-6 |
| 411 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 418 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 419 | openalex | Executive Leadership and Physician Well-being | https://doi.org/10.1016/j.mayocp.2016.10.004 |
| 421 | openalex | EASL Clinical Practice Guidelines: The diagnosis and managem… | https://doi.org/10.1016/j.jhep.2017.03.022 |
| 422 | openalex | KDIGO 2020 Clinical Practice Guideline for Diabetes Manageme… | https://doi.org/10.1016/j.kint.2020.06.019 |
| 429 | openalex | Applying the Job Demands-Resources model | https://doi.org/10.1016/j.orgdyn.2017.04.008 |
| 432 | openalex | Editor's Choice – 2017 ESC Guidelines on the Diagnosis and T… | https://doi.org/10.1016/j.ejvs.2017.07.018 |
| 433 | openalex | Global kidney health 2017 and beyond: a roadmap for closing … | https://doi.org/10.1016/s0140-6736(17)30788-2 |
| 437 | openalex | 2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Manage… | https://doi.org/10.1016/j.jacc.2023.08.017 |
| 442 | openalex | Impact of Social Isolation Due to COVID-19 on Health in Olde… | https://doi.org/10.1007/s12603-020-1500-7 |
| 443 | openalex | International HRM insights for navigating the COVID-19 pande… | https://doi.org/10.1057/s41267-020-00335-9 |
| 444 | openalex | Pragmatic solutions to reduce the global burden of stroke: a… | https://doi.org/10.1016/s1474-4422(23)00277-6 |
| 450 | openalex | Teacher assessment literacy in practice: A reconceptualizati… | https://doi.org/10.1016/j.tate.2016.05.010 |
| 452 | openalex | Public health and international drug policy | https://doi.org/10.1016/s0140-6736(16)00619-x |
| 468 | openalex | Investigating the emerging COVID-19 research trends in the f… | https://doi.org/10.1016/j.jbusres.2020.06.057 |
| 474 | openalex | Unlocking the value of artificial intelligence in human reso… | https://doi.org/10.1016/j.hrmr.2022.100899 |
| 475 | openalex | Sustainable careers: Towards a conceptual model | https://doi.org/10.1016/j.jvb.2018.06.011 |
| 493 | openalex | Teachers’ AI digital competencies and twenty-first century s… | https://doi.org/10.1007/s11423-023-10203-6 |
| 509 | openalex | Grad-CAM: Visual Explanations from Deep Networks via Gradien… | https://doi.org/10.1007/s11263-019-01228-7 |
| 513 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 523 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 524 | openalex | Executive Leadership and Physician Well-being | https://doi.org/10.1016/j.mayocp.2016.10.004 |
| 531 | openalex | KDIGO 2020 Clinical Practice Guideline for Diabetes Manageme… | https://doi.org/10.1016/j.kint.2020.06.019 |
| 537 | openalex | Towards the sustainable discovery and development of new ant… | https://doi.org/10.1038/s41570-021-00313-1 |
| 548 | openalex | Applying the Job Demands-Resources model | https://doi.org/10.1016/j.orgdyn.2017.04.008 |
| 552 | openalex | Global kidney health 2017 and beyond: a roadmap for closing … | https://doi.org/10.1016/s0140-6736(17)30788-2 |
| 554 | openalex | Metastasis | https://doi.org/10.1016/j.cell.2023.03.003 |
| 561 | openalex | Applying the Job Demands-Resources model | https://doi.org/10.1016/j.orgdyn.2017.04.008 |
| 566 | openalex | Sustainable careers: Towards a conceptual model | https://doi.org/10.1016/j.jvb.2018.06.011 |
| 575 | openalex | Teachers’ AI digital competencies and twenty-first century s… | https://doi.org/10.1007/s11423-023-10203-6 |
| 582 | openalex | Dependence and precarity in the platform economy | https://doi.org/10.1007/s11186-020-09408-y |
| 599 | openalex | Transformational leadership, adaptability, and job crafting:… | https://doi.org/10.1016/j.jvb.2017.03.009 |
| 612 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 622 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 623 | openalex | Executive Leadership and Physician Well-being | https://doi.org/10.1016/j.mayocp.2016.10.004 |
| 625 | openalex | EASL Clinical Practice Guidelines: The diagnosis and managem… | https://doi.org/10.1016/j.jhep.2017.03.022 |
| 627 | openalex | KDIGO 2020 Clinical Practice Guideline for Diabetes Manageme… | https://doi.org/10.1016/j.kint.2020.06.019 |
| 630 | openalex | Neuropsychiatric safety and efficacy of varenicline, bupropi… | https://doi.org/10.1016/s0140-6736(16)30272-0 |
| 638 | openalex | Editor's Choice – 2017 ESC Guidelines on the Diagnosis and T… | https://doi.org/10.1016/j.ejvs.2017.07.018 |
| 639 | openalex | Global kidney health 2017 and beyond: a roadmap for closing … | https://doi.org/10.1016/s0140-6736(17)30788-2 |
| 647 | openalex | 2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Manage… | https://doi.org/10.1016/j.jacc.2023.08.017 |
| 654 | openalex | Impact of Social Isolation Due to COVID-19 on Health in Olde… | https://doi.org/10.1007/s12603-020-1500-7 |
| 655 | openalex | International HRM insights for navigating the COVID-19 pande… | https://doi.org/10.1057/s41267-020-00335-9 |
| 663 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 671 | openalex | Natural language processing: state of the art, current trend… | https://doi.org/10.1007/s11042-022-13428-4 |
| 673 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 676 | openalex | Suicide risk and prevention during the COVID-19 pandemic | https://doi.org/10.1016/s2215-0366(20)30171-1 |
| 697 | openalex | The role of board gender and foreign ownership in the CSR pe… | https://doi.org/10.1016/j.jcorpfin.2016.11.00… |
| 703 | openalex | Unlocking the value of artificial intelligence in human reso… | https://doi.org/10.1016/j.hrmr.2022.100899 |
| 708 | openalex | Explainable Artificial Intelligence (XAI): Concepts, taxonom… | https://doi.org/10.1016/j.inffus.2019.12.012 |
| 715 | openalex | Dementia prevention, intervention, and care: 2024 report of … | https://doi.org/10.1016/s0140-6736(24)01296-0 |
| 720 | openalex | A comprehensive survey on support vector machine classificat… | https://doi.org/10.1016/j.neucom.2019.10.118 |
| 736 | openalex | Towards the sustainable discovery and development of new ant… | https://doi.org/10.1038/s41570-021-00313-1 |
| 740 | openalex | Childhood Functional Gastrointestinal Disorders: Neonate/Tod… | https://doi.org/10.1053/j.gastro.2016.02.016 |
| 743 | openalex | Work organization and mental health problems in PhD students | https://doi.org/10.1016/j.respol.2017.02.008 |
| 756 | openalex | Sandy coastlines under threat of erosion | https://doi.org/10.1038/s41558-020-0697-0 |
| 761 | openalex | ChatGPT for good? On opportunities and challenges of large l… | https://doi.org/10.1016/j.lindif.2023.102274 |
| 769 | openalex | The technology acceptance model (TAM): A meta-analytic struc… | https://doi.org/10.1016/j.compedu.2018.09.009 |
| 771 | openalex | Executive Leadership and Physician Well-being | https://doi.org/10.1016/j.mayocp.2016.10.004 |
| 779 | openalex | Climate change and interconnected risks to sustainable devel… | https://doi.org/10.1038/s41558-018-0299-2 |
| 780 | openalex | Accelerate progress—sexual and reproductive health and right… | https://doi.org/10.1016/s0140-6736(18)30293-9 |
| 781 | openalex | How to improve firm performance using big data analytics cap… | https://doi.org/10.1016/j.ijpe.2016.08.018 |
| 788 | openalex | Towards the sustainable discovery and development of new ant… | https://doi.org/10.1038/s41570-021-00313-1 |
| 790 | openalex | Evolution and Revolution in Artificial Intelligence in Educa… | https://doi.org/10.1007/s40593-016-0110-3 |
| 791 | openalex | Investigating the emerging COVID-19 research trends in the f… | https://doi.org/10.1016/j.jbusres.2020.06.057 |
| 798 | openalex | Ending the neglect of global oral health: time for radical a… | https://doi.org/10.1016/s0140-6736(19)31133-x |
| 799 | openalex | Climate impacts on global agriculture emerge earlier in new … | https://doi.org/10.1038/s43016-021-00400-y |
| 800 | openalex | Sandy coastlines under threat of erosion | https://doi.org/10.1038/s41558-020-0697-0 |
| 815 | openalex | Sustainable careers: Towards a conceptual model | https://doi.org/10.1016/j.jvb.2018.06.011 |
| 824 | openalex | Teachers’ AI digital competencies and twenty-first century s… | https://doi.org/10.1007/s11423-023-10203-6 |
| 830 | openalex | Dependence and precarity in the platform economy | https://doi.org/10.1007/s11186-020-09408-y |
| 864 | openalex | Government championed strategies to overcome the barriers to… | https://doi.org/10.1016/j.scs.2018.09.022 |
| 886 | openalex | Corporate environmental performance prediction in China: An … | https://doi.org/10.1016/j.jclepro.2020.121395 |
| 889 | openalex | e-Skills Match: A framework for mapping and integrating the … | https://doi.org/10.1016/j.csi.2016.11.004 |
| 892 | openalex | New frontiers in embryo selection | https://doi.org/10.1007/s10815-022-02708-5 |
| 894 | openalex | Time-lapse imaging: Morphokinetic analysis of in vitro ferti… | https://doi.org/10.1016/j.fertnstert.2023.06.… |
| 895 | openalex | Live births after embryo selection using morphokinetics vers… | https://doi.org/10.1016/j.rbmo.2017.06.009 |
| 912 | openalex | Physics-informed machine learning | https://doi.org/10.1038/s42254-021-00314-5 |
| 913 | openalex | Surviving Sepsis Campaign: International Guidelines for Mana… | https://doi.org/10.1007/s00134-017-4683-6 |
| 917 | openalex | ChatGPT for good? On opportunities and challenges of large l… | https://doi.org/10.1016/j.lindif.2023.102274 |
| 922 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 923 | openalex | Dementia prevention, intervention, and care: 2024 report of … | https://doi.org/10.1016/s0140-6736(24)01296-0 |
| 933 | openalex | Estimating the true global burden of mental illness | https://doi.org/10.1016/s2215-0366(15)00505-2 |
| 935 | openalex | Prevention and treatment of low back pain: evidence, challen… | https://doi.org/10.1016/s0140-6736(18)30489-6 |
| 944 | openalex | Allergic Rhinitis and its Impact on Asthma (ARIA) guidelines… | https://doi.org/10.1016/j.jaci.2017.03.050 |
| 947 | openalex | KDIGO 2017 Clinical Practice Guideline Update for the Diagno… | https://doi.org/10.1016/j.kisu.2017.04.001 |
| 954 | openalex | Dental caries | https://doi.org/10.1038/nrdp.2017.30 |
| 956 | openalex | The technology acceptance model (TAM): A meta-analytic struc… | https://doi.org/10.1016/j.compedu.2018.09.009 |
| 963 | openalex | Surviving Sepsis Campaign: International Guidelines for Mana… | https://doi.org/10.1007/s00134-017-4683-6 |
| 967 | openalex | ChatGPT for good? On opportunities and challenges of large l… | https://doi.org/10.1016/j.lindif.2023.102274 |
| 968 | openalex | Long COVID: major findings, mechanisms and recommendations | https://doi.org/10.1038/s41579-022-00846-2 |
| 970 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 971 | openalex | Dementia prevention, intervention, and care: 2024 report of … | https://doi.org/10.1016/s0140-6736(24)01296-0 |
| 982 | openalex | Estimating the true global burden of mental illness | https://doi.org/10.1016/s2215-0366(15)00505-2 |
| 985 | openalex | Prevention and treatment of low back pain: evidence, challen… | https://doi.org/10.1016/s0140-6736(18)30489-6 |
| 995 | openalex | KDIGO 2017 Clinical Practice Guideline Update for the Diagno… | https://doi.org/10.1016/j.kisu.2017.04.001 |
| 997 | openalex | How mental health care should change as a consequence of the… | https://doi.org/10.1016/s2215-0366(20)30307-2 |
| 1000 | openalex | Dental caries | https://doi.org/10.1038/nrdp.2017.30 |
| 1002 | openalex | The technology acceptance model (TAM): A meta-analytic struc… | https://doi.org/10.1016/j.compedu.2018.09.009 |
| 1003 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 1005 | openalex | Autism spectrum disorder | https://doi.org/10.1038/s41572-019-0138-4 |
| 1019 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 1031 | openalex | Infectious disease in an era of global change | https://doi.org/10.1038/s41579-021-00639-z |
| 1033 | openalex | Natural language processing: state of the art, current trend… | https://doi.org/10.1007/s11042-022-13428-4 |
| 1035 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 1036 | openalex | Executive Leadership and Physician Well-being | https://doi.org/10.1016/j.mayocp.2016.10.004 |
| 1045 | openalex | KDIGO 2020 Clinical Practice Guideline for Diabetes Manageme… | https://doi.org/10.1016/j.kint.2020.06.019 |
| 1065 | openalex | Physics-informed machine learning | https://doi.org/10.1038/s42254-021-00314-5 |
| 1069 | openalex | What low back pain is and why we need to pay attention | https://doi.org/10.1016/s0140-6736(18)30480-x |
| 1077 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 1089 | openalex | Estimating the true global burden of mental illness | https://doi.org/10.1016/s2215-0366(15)00505-2 |
| 1094 | openalex | Education and the COVID-19 pandemic | https://doi.org/10.1007/s11125-020-09464-3 |
| 1110 | openalex | The technology acceptance model (TAM): A meta-analytic struc… | https://doi.org/10.1016/j.compedu.2018.09.009 |
| 1111 | openalex | Autism spectrum disorder | https://doi.org/10.1038/s41572-019-0138-4 |
| 1122 | openalex | ECFS best practice guidelines: the 2018 revision | https://doi.org/10.1016/j.jcf.2018.02.006 |
| 1125 | openalex | Impacts of digital technologies on education and factors inf… | https://doi.org/10.1007/s10639-022-11431-8 |
| 1129 | openalex | The Lancet Commission on ending stigma and discrimination in… | https://doi.org/10.1016/s0140-6736(22)01470-2 |
| 1139 | openalex | The International Society for Heart and Lung Transplantation… | https://doi.org/10.1016/j.healun.2022.10.015 |
| 1145 | openalex | The Lancet Psychiatry Commission on youth mental health | https://doi.org/10.1016/s2215-0366(24)00163-9 |
| 1147 | openalex | Education in and After Covid-19: Immediate Responses and Lon… | https://doi.org/10.1007/s42438-020-00126-3 |
| 1159 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 1180 | openalex | A whole-life perspective of sustainable careers: The nature … | https://doi.org/10.1016/j.jvb.2019.103319 |
| 1181 | openalex | Testing the structure of the Career Decision-Making Difficul… | https://doi.org/10.1016/j.jvb.2019.103365 |
| 1186 | openalex | Examining the impact of emotional intelligence on career ada… | https://doi.org/10.1016/j.paid.2019.05.052 |
| 1189 | openalex | Vocational interests and career indecision in Switzerland an… | https://doi.org/10.1016/j.jvb.2018.04.002 |
| 1197 | openalex | Adapting to a looming career transition: How age and core in… | https://doi.org/10.1016/j.jvb.2016.12.006 |
| 1200 | openalex | The Italian version of the Wong-Law Emotional Intelligence S… | https://doi.org/10.1016/j.paid.2017.05.006 |
| 1212 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 1223 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 1225 | openalex | EASL Clinical Practice Guidelines: The diagnosis and managem… | https://doi.org/10.1016/j.jhep.2017.03.022 |
| 1229 | openalex | KDIGO 2020 Clinical Practice Guideline for Diabetes Manageme… | https://doi.org/10.1016/j.kint.2020.06.019 |
| 1247 | openalex | Investigating the emerging COVID-19 research trends in the f… | https://doi.org/10.1016/j.jbusres.2020.06.057 |
| 1248 | openalex | Work organization and mental health problems in PhD students | https://doi.org/10.1016/j.respol.2017.02.008 |
| 1252 | openalex | Ending the neglect of global oral health: time for radical a… | https://doi.org/10.1016/s0140-6736(19)31133-x |
| 1253 | openalex | Institutional shareholders and corporate social responsibili… | https://doi.org/10.1016/j.jfineco.2019.06.007 |
| 1257 | openalex | Quality of primary health care in China: challenges and reco… | https://doi.org/10.1016/s0140-6736(20)30122-7 |
| 1259 | openalex | Dementia prevention, intervention, and care: 2024 report of … | https://doi.org/10.1016/s0140-6736(24)01296-0 |
| 1297 | openalex | Exercise as Medicine for Mental and Substance Use Disorders:… | https://doi.org/10.1007/s40279-019-01187-6 |
| 1303 | openalex | Stupid Tutoring Systems, Intelligent Humans | https://doi.org/10.1007/s40593-016-0105-0 |
| 1314 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 1321 | openalex | Towards the sustainable discovery and development of new ant… | https://doi.org/10.1038/s41570-021-00313-1 |
| 1328 | openalex | Applying the Job Demands-Resources model | https://doi.org/10.1016/j.orgdyn.2017.04.008 |
| 1333 | openalex | Social motivations of live-streaming viewer engagement on Tw… | https://doi.org/10.1016/j.chb.2018.02.013 |
| 1336 | openalex | Unlocking the value of artificial intelligence in human reso… | https://doi.org/10.1016/j.hrmr.2022.100899 |
| 1343 | openalex | A brief history of human disease genetics | https://doi.org/10.1038/s41586-019-1879-7 |
| 1345 | openalex | Synthetic data in machine learning for medicine and healthca… | https://doi.org/10.1038/s41551-021-00751-8 |
| 1346 | openalex | Pragmatic solutions to reduce the global burden of stroke: a… | https://doi.org/10.1016/s1474-4422(23)00277-6 |
| 1350 | openalex | The Lancet Psychiatry Commission on psychological treatments… | https://doi.org/10.1016/s2215-0366(17)30513-8 |
| 1353 | openalex | The role of internet-related technologies in shaping the wor… | https://doi.org/10.1016/j.bar.2019.04.002 |
| 1355 | openalex | The Natural History, Pathobiology, and Clinical Manifestatio… | https://doi.org/10.1007/s11481-020-09944-5 |
| 1363 | openalex | Evolution and Revolution in Artificial Intelligence in Educa… | https://doi.org/10.1007/s40593-016-0110-3 |
| 1367 | openalex | Measuring pro-environmental behavior: Review and recommendat… | https://doi.org/10.1016/j.jenvp.2019.04.009 |
| 1369 | openalex | Effects of self-assessment on self-regulated learning and se… | https://doi.org/10.1016/j.edurev.2017.08.004 |
| 1371 | openalex | Barriers to Online Learning in the Time of COVID-19: A Natio… | https://doi.org/10.1007/s40670-021-01231-z |
| 1385 | openalex | Stupid Tutoring Systems, Intelligent Humans | https://doi.org/10.1007/s40593-016-0105-0 |
| 1392 | openalex | Promises and challenges of generative artificial intelligenc… | https://doi.org/10.1038/s41562-024-02004-5 |
| 1395 | openalex | The impact of entrepreneurship education on the entrepreneur… | https://doi.org/10.1016/j.ijme.2019.04.001 |
| 1396 | openalex | Teacher self-efficacy, instructional quality, and student mo… | https://doi.org/10.1016/j.learninstruc.2019.1… |
| 1399 | openalex | The process of reinventing a job: A meta–synthesis of qualit… | https://doi.org/10.1016/j.jvb.2019.01.001 |
| 1412 | openalex | The German Socio-Economic Panel (SOEP) | https://doi.org/10.1515/jbnst-2018-0022 |
| 1414 | openalex | The role of board gender and foreign ownership in the CSR pe… | https://doi.org/10.1016/j.jcorpfin.2016.11.00… |
| 1418 | openalex | Unlocking the value of artificial intelligence in human reso… | https://doi.org/10.1016/j.hrmr.2022.100899 |
| 1426 | openalex | Teachers’ AI digital competencies and twenty-first century s… | https://doi.org/10.1007/s11423-023-10203-6 |
| 1446 | openalex | The WPA- Lancet Psychiatry Commission on the Future of Psych… | https://doi.org/10.1016/s2215-0366(17)30333-4 |
| 1458 | openalex | The technology acceptance model (TAM): A meta-analytic struc… | https://doi.org/10.1016/j.compedu.2018.09.009 |
| 1459 | openalex | Autism spectrum disorder | https://doi.org/10.1038/s41572-019-0138-4 |
| 1474 | openalex | The Lancet Psychiatry Commission on youth mental health | https://doi.org/10.1016/s2215-0366(24)00163-9 |
| 1475 | openalex | Education in and After Covid-19: Immediate Responses and Lon… | https://doi.org/10.1007/s42438-020-00126-3 |
| 1496 | openalex | Attention-deficit/hyperactivity disorder | https://doi.org/10.1038/s41572-024-00495-0 |
| 1497 | openalex | Fetal alcohol spectrum disorders | https://doi.org/10.1038/s41572-023-00420-x |
| 1499 | openalex | What actually works to enhance graduate employability? The r… | https://doi.org/10.1007/s10734-020-00570-x |
| 1500 | openalex | A framework for the implementation of the Sustainable Develo… | https://doi.org/10.1016/j.jclepro.2021.126915 |

… e altri 338 record.

</details>

<details><summary>titolo tutto maiuscole (121)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 0 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 3 | openalex | ESPLORARE LE LINGUE IN CLASSE. STRUMENTI E RISORSE PER UN LA… | https://doi.org/10.13130/2037-3597/9875 |
| 5 | openalex | IL PROGETTO PAESAGGI E LINGUA: CRITERI, APPLICAZIONI E SFIDE… | https://doi.org/10.13130/2037-3597/15899 |
| 11 | openalex | LA PERCEZIONE DELLA MOTIVAZIONE COME STRUMENTO GLOTTODIDATTI… | https://doi.org/10.13130/2037-3597/8803 |
| 26 | openalex | I TEST LINGUISTICI PER L’INTEGRAZIONE E LA CITTADINANZA: ALC… | https://doi.org/10.13130/2037-3597/15864 |
| 27 | openalex | RICERCA LINGUISTICA E IMPEGNO CIVILE IN TULLIO DE MAURO: UN … | https://doi.org/10.13130/2037-3597/8801 |
| 28 | openalex | ELEMENTI UTILI PER UNA DIDATTICA DELL’ITALIANO L2 ALLA LUCE … | https://doi.org/10.13130/2037-3597/8172 |
| 31 | openalex | LA STAMPA PEDAGOGICA E SCOLASTICA IN ITALIA TRA OTTO E NOVEC… | https://doi.org/10.1590/2236-3459/84270 |
| 45 | openalex | PER UN’EDUCAZIONE LINGUISTICA PLURALE: LA FORMAZIONE DEGLI I… | https://doi.org/10.54103/2037-3597/21975 |
| 53 | openalex | SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MOD… | https://doi.org/10.30557/mt00276 |
| 64 | openalex | DALLA CANTINA (DELLA SCUOLA) ALLA RETE: PROPOSTE PER UNA DID… | https://doi.org/10.54103/2037-3597/19655 |
| 67 | openalex | USI GRAFICI E INTERPUNTIVI DI GIUSEPPE PARINI GAZZETTIERE | https://doi.org/10.13130/2037-3597/15912 |
| 68 | openalex | È POSSIBILE FARE GRAMMATICA CON STUDENTI BES E DSA? | https://doi.org/10.54103/2037-3597/23852 |
| 72 | openalex | LA SFIDA DELLA DIDATTICA A DISTANZA IN UNA UNIVERSITÀ SUDANE… | https://doi.org/10.54103/2037-3597/17167 |
| 73 | openalex | SULLE FUNZIONI DELLA METAFORA NELL’ITALIANO ACCADEMICO: UN’A… | https://doi.org/10.54103/2037-3597/30541 |
| 100 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 105 | openalex | THE CEFR COMPANION VOLUME AND THE ACTION-ORIENTED APPROACH | https://doi.org/10.54103/2037-3597/19566 |
| 106 | openalex | ESPLORARE LE LINGUE IN CLASSE. STRUMENTI E RISORSE PER UN LA… | https://doi.org/10.13130/2037-3597/9875 |
| 109 | openalex | INSEGNAMENTO LINGUISTICO ED EMERGENZA SANITARIA: RIFLESSIONI… | https://doi.org/10.13130/2037-3597/14972 |
| 130 | openalex | INTRODUZIONE | https://doi.org/10.54103/2037-3597/21969 |
| 151 | openalex | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUME… | https://doi.org/10.13130/2037-3597/9871 |
| 199 | openalex | PER UN’EDUCAZIONE LINGUISTICA PLURALE: LA FORMAZIONE DEGLI I… | https://doi.org/10.54103/2037-3597/21975 |
| 201 | openalex | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUME… | https://doi.org/10.13130/2037-3597/9871 |
| 212 | openalex | LE LINGUE DEI SEGNI NEL “VOLUME COMPLEMENTARE” E L’INSEGNAME… | https://doi.org/10.54103/2037-3597/19575 |
| 213 | openalex | RICERCA LINGUISTICA E IMPEGNO CIVILE IN TULLIO DE MAURO: UN … | https://doi.org/10.13130/2037-3597/8801 |
| 214 | openalex | IL DISCORSO ACCADEMICO SCRITTO DEGLI STUDENTI UNIVERSITARI N… | https://doi.org/10.13130/2037-3597/13743 |
| 231 | openalex | IL PROGETTO “IL PAESAGGIO LINGUISTICO TORINESE” | https://doi.org/10.54103/2037-3597/23879 |
| 238 | openalex | SPUNTI DI RIFLESSIONE SUL CURRICOLO VERTICALE DI EDUCAZIONE … | https://doi.org/10.54103/2037-3597/27848 |
| 240 | openalex | 1995-2015: 20 ANNI DI INSEGNAMENTO DELL’ITALIANO L2 IN CAMER… | https://doi.org/10.13130/2037-3597/6807 |
| 243 | openalex | LO SVILUPPO DEI MARCATORI DISCORSIVI NELLE INTERLINGUE DI AP… | https://doi.org/10.54103/2037-3597/21939 |
| 244 | openalex | “CHI HA LINGUA IN BOCCA, PUÒ ANDAR PER TUTTO”: STUDENTI UNIV… | https://doi.org/10.54103/2037-3597/29100 |
| 246 | openalex | LO SPAZIO DELL'ASSENZA: GEOGRAFIA E DIDATTICA A DISTANZA DI … | https://doi.org/10.19246/docugeo2281-7549/202… |
| 247 | openalex | I MARCATORI DEL DISCORSO PER LA DIDATTICA DELL’ITALIANO L2: … | https://doi.org/10.54103/2037-3597/18171 |
| 257 | openalex | L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIOR… | https://doi.org/10.13130/2037-3597/13894 |
| 258 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 262 | openalex | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUME… | https://doi.org/10.13130/2037-3597/9871 |
| 290 | openalex | LE LINGUE DEI SEGNI NEL “VOLUME COMPLEMENTARE” E L’INSEGNAME… | https://doi.org/10.54103/2037-3597/19575 |
| 291 | openalex | I TEST LINGUISTICI PER L’INTEGRAZIONE E LA CITTADINANZA: ALC… | https://doi.org/10.13130/2037-3597/15864 |
| 302 | openalex | TEMPO E ASPETTO NELLE INTERLINGUE DI APPRENDENTI DI ITALIANO… | https://doi.org/10.54103/2037-3597/21935 |
| 303 | openalex | L’ESTATE DELLA "PORTIERA": POLEMICHE SUL LINGUAGGIO DI GENER… | https://doi.org/10.13130/2532-1803/12403 |
| 304 | openalex | LA STAMPA PEDAGOGICA E SCOLASTICA IN ITALIA TRA OTTO E NOVEC… | https://doi.org/10.1590/2236-3459/84270 |
| 589 | openalex | EDUCATIONAL CHALLENGES IN 21ST CENTURY AND SUSTAINABLE DEVEL… | https://doi.org/10.17509/jsder.v2i1.12266 |
| 837 | openalex | EDUCATIONAL CHALLENGES IN 21ST CENTURY AND SUSTAINABLE DEVEL… | https://doi.org/10.17509/jsder.v2i1.12266 |
| 1979 | openalex | APPLICATION OF EYE-TRACKING TECHNOLOGY DUAL EYE TRACKING (DU… | https://doi.org/10.61365/forum.2023.078 |
| 2383 | openalex | ARTIFICIAL INTELLIGENCE IN BUSINESS AND ECONOMICS RESEARCH: … | https://doi.org/10.3846/jbem.2020.13641 |
| 2439 | openalex | LEGAL EDUCATION IN THE 21ST CENTURY AND THE ARTIFICIAL INTEL… | https://doi.org/10.12662/2447-6641oj.v19i31.p… |
| 2692 | openalex | EDUCATIONAL CHALLENGES IN 21ST CENTURY AND SUSTAINABLE DEVEL… | https://doi.org/10.17509/jsder.v2i1.12266 |
| 3052 | openalex | APPLICATION OF EYE-TRACKING TECHNOLOGY DUAL EYE TRACKING (DU… | https://doi.org/10.61365/forum.2023.078 |
| 3072 | openalex | QUALITATIVE RESEARCH METHODOLOGY IN SOCIAL SCIENCES AND RELA… | https://doi.org/10.26458/jedep.v7i1.571 |
| 3133 | crossref | DALLA CITIZEN SCIENCE ALLA DIDATTICA DELLA (SOCIO)LINGUISTIC… | https://doi.org/10.54103/2037-3597/30483 |
| 3149 | crossref | ESEMPI DI DIDATTICA MULTIMEDIALE | https://doi.org/10.54103/2037-3597/19663 |
| 3157 | crossref | IL PAESAGGIO LINGUISTICO PER LE COMPETENZE DIGITALI: | https://doi.org/10.54103/2037-3597/23870 |
| 3171 | crossref | O PENSAMENTO FORMATIVO NOS ESCRITOS ÉTICOS DE NOVACIANO FORM… | https://doi.org/10.25247/paralellus.2025.v16n… |
| 3175 | crossref | PESQUISA EM DIDÁTICA NA EDUCAÇÃO FÍSICA DIDACTIC RESEARCH IN… | https://doi.org/10.51283/rc.29.e20424 |
| 3200 | crossref | O ESTUDANTE, O DOCENTE (OU TUTOR) E O CURSO DE EAD THE STUDE… | https://doi.org/10.51891/rease.v12i3.24673 |
| 3206 | crossref | FRAGMENTAÇÃO DA IDENTIDADE DOCENTE NA EAD: REFLEXÕES SOBRE A… | https://doi.org/10.22410/issn.1983-0378.v46i2… |
| 3225 | crossref | O TRIPÉ DO ENSINO A DISTÂNCIA: CONEXÃO ENTRE ESTUDANTE, DOCE… | https://doi.org/10.51891/rease.v11i4.18718 |
| 3226 | crossref | VISITA TÉCNICA EXTENSIONISTA À USINA DE ITAIPU:  O PROJETO T… | https://doi.org/10.21680/2178-6054.2024v18n2i… |
| 3232 | crossref | COLABORAÇÃO, FORMAÇÃO DOCENTE E PRODUÇÃO DE CONHECIMENTO EM … | https://doi.org/10.31496/rpd.v16i35.1085 |
| 3245 | crossref | CAPABLE IMPLEMENTATION: PROGRESS AND BARRIERS | https://doi.org/10.1093/geroni/igac059.1295 |
| 3252 | crossref | DRIVERS AND RESTRAINERS OF CAPABLE DISSEMINATION | https://doi.org/10.1093/geroni/igac059.1296 |
| 3265 | crossref | UNDERSTANDING POTENTIAL INVOLVEMENT OF CARE PARTNERS IN CAPA… | https://doi.org/10.1093/geroni/igac059.1297 |
| 3287 | openalex | PAROLE, LINGUE E ALFABETI NELLA CLASSE MULTICULTURALE | https://doi.org/10.13130/2037-3597/2283 |
| 3301 | openalex | IL CARAP, UN QUADRO DI RIFERIMENTO PER GLI APPROCCI PLURALI … | https://doi.org/10.13130/2037-3597/2823 |
| 3329 | openalex | ELEMENTI UTILI PER UNA DIDATTICA DELL’ITALIANO L2 ALLA LUCE … | https://doi.org/10.13130/2037-3597/8172 |
| 3334 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 3351 | openalex | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUME… | https://doi.org/10.13130/2037-3597/9871 |
| 3353 | openalex | L’EDUCAZIONE PLURILINGUE E GLI ATTEGGIAMENTI DEGLI INSEGNANT… | https://doi.org/10.13130/2037-3597/5038 |
| 3356 | openalex | COSTRUIRE TESTI, STRUTTURARE CONVERSAZIONI: LA DIDATTICA DEI… | https://doi.org/10.13130/2037-3597/1229 |
| 3358 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.13130/2037-3597/15120 |
| 3360 | openalex | ESPLORARE LE LINGUE IN CLASSE. STRUMENTI E RISORSE PER UN LA… | https://doi.org/10.13130/2037-3597/9875 |
| 3414 | openalex | RESILIENZA E REGOLAZIONE DELLE EMOZIONI. UN APPROCCIO MULTIM… | http://hdl.handle.net/10281/7893 |
| 3436 | openalex | PAROLE, LINGUE E ALFABETI NELLA CLASSE MULTICULTURALE | https://doi.org/10.13130/2037-3597/2283 |
| 3444 | openalex | DIDATTICA PROCESS DRAMA: PRINCIPI DI BASE, ESTETICA E COINVO… | https://doi.org/10.13130/2037-3597/1243 |
| 3447 | openalex | GUIDA PER LO SVILUPPO E L’ATTUAZIONE DI CURRICOLI PER UNA ED… | https://doi.org/10.13130/2037-3597/1532 |
| 3451 | openalex | NARRAZIONE, APPRENDIMENTO E IDENTITÀ CULTURALE NELLA CLASSE … | https://doi.org/10.13130/2037-3597/6804 |
| 3456 | openalex | GUIDA PER LO SVILUPPO E L’ATTUAZIONE DI CURRICOLI PER UNA ED… | https://doi.org/10.13130/2037-3597/1928 |
| 3457 | openalex | IL PARLATO IN (ITALIANO) L2: ASPETTI PRAGMATICI E PROSODICI | https://doi.org/10.13130/2037-3597/7583 |
| 3468 | openalex | RESILIENZA E REGOLAZIONE DELLE EMOZIONI. UN APPROCCIO MULTIM… | http://hdl.handle.net/10281/7893 |
| 3473 | openalex | TEMPO E ASPETTO NELLE INTERLINGUE DI APPRENDENTI DI ITALIANO… | https://doi.org/10.54103/2037-3597/21935 |
| 3493 | openalex | LA MOTIVAZIONE NEGLI APPRENDIMENTI LINGUISTICI: APPROCCI TEO… | https://doi.org/10.13130/2037-3597/2267 |
| 3501 | openalex | LO SVILUPPO PROFESSIONALE DELL’EDUCATORE LINGUISTICO INCLUSI… | https://doi.org/10.54103/2037-3597/20431 |
| 3503 | openalex | «È COME LEGGERE SOTTO L’EFFETTO DI SOSTANZE ALCOLICHE». LA D… | https://doi.org/10.54103/2037-3597/20430 |
| 3526 | openalex | TRADUZIONE, ADATTAMENTO E VALIDAZIONE DI UN QUESTIONARIO SU … | https://doi.org/10.54103/2037-3597/17137 |
| 3527 | openalex | AUTONOMIA NELL’APPRENDIMENTO DELLE LINGUE STRANIERE. UNA REV… | https://doi.org/10.54103/2037-3597/21949 |
| 3546 | openalex | LA MOTIVAZIONE NEGLI APPRENDIMENTI LINGUISTICI: APPROCCI TEO… | https://doi.org/10.13130/2037-3597/2267 |
| 3547 | openalex | RESILIENZA E REGOLAZIONE DELLE EMOZIONI. UN APPROCCIO MULTIM… | http://hdl.handle.net/10281/7893 |
| 3552 | openalex | L’APPROCCIO ORIENTATO ALL’AZIONE DEL “QUADRO COMUNE EUROPEO … | https://doi.org/10.54103/2037-3597/20444 |
| 3555 | openalex | LO SVILUPPO PROFESSIONALE DELL’EDUCATORE LINGUISTICO INCLUSI… | https://doi.org/10.54103/2037-3597/20431 |
| 3570 | openalex | BITCOIN - THE RESERVE CURRENCY OR INVESTMENT OPPORTUNITIES? | https://doi.org/10.32054/2499-1848-2019-1-5 |
| 3573 | openalex | “LE PAROLE DEL FASTIDIO”: COMUNICAZIONE EMPATICA E COMPETENZ… | https://doi.org/10.54103/2037-3597/20433 |
| 3581 | openalex | TRADUZIONE, ADATTAMENTO E VALIDAZIONE DI UN QUESTIONARIO SU … | https://doi.org/10.54103/2037-3597/17137 |
| 3596 | openalex | LA TRANSIZIONE IN UN ATENEO ITALIANO: UN PROGETTO SPERIMENTA… | https://doi.org/10.54103/2037-3597/27901 |
| 3602 | openalex | LA SFIDA DELLA DIDATTICA A DISTANZA IN UNA UNIVERSITÀ SUDANE… | https://doi.org/10.54103/2037-3597/17167 |
| 3608 | openalex | IL RUOLO DEI PATTI TERRITORIALI NELL’AVVICINARE LA SCUOLA AL… | https://hdl.handle.net/11393/378210 |
| 3613 | openalex | IPERTENSIONE IN BAMBINI ED ADOLESCENTI AFFETTI DA DIABETE DI… | http://hdl.handle.net/11380/1154468 |
| 3621 | openalex | CONSEGUENZE METABOLICHE A BREVE E LUNGO TERMINE IN PAZIENTI … | http://hdl.handle.net/11380/1156524 |
| 3672 | openalex | STORIES OF RESTART:HOW ADULTS COPE WITH UNEMPLOYMENT | https://doi.org/10.30557/mt00295 |
| 3714 | openalex | STORIES OF RESTART:HOW ADULTS COPE WITH UNEMPLOYMENT | https://doi.org/10.30557/mt00295 |
| 3729 | openalex | GIFTEDNESS E LINGUE STRANIERE ALL’UNIVERSITÀ: RIFLESSIONI PR… | https://doi.org/10.54103/2037-3597/23853 |
| 3799 | openalex | NON SOLO LINGUA. I CORSI DI ITALIANO L2 PER DONNE MIGRANTI T… | https://doi.org/10.13130/2037-3597/1919 |
| 3806 | openalex | LO SPAZIO DELL'ASSENZA: GEOGRAFIA E DIDATTICA A DISTANZA DI … | https://doi.org/10.19246/docugeo2281-7549/202… |
| 3812 | openalex | FORMARE I DOCENTI DI LINGUA: È POSSIBILE CAPOVOLGERE LO SCHE… | https://doi.org/10.13130/2037-3597/15851 |
| 3823 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 3831 | openalex | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUME… | https://doi.org/10.13130/2037-3597/9871 |
| 3832 | openalex | PAROLE, LINGUE E ALFABETI NELLA CLASSE MULTICULTURALE | https://doi.org/10.13130/2037-3597/2283 |
| 3833 | openalex | L’EDUCAZIONE PLURILINGUE E GLI ATTEGGIAMENTI DEGLI INSEGNANT… | https://doi.org/10.13130/2037-3597/5038 |
| 3834 | openalex | COSTRUIRE TESTI, STRUTTURARE CONVERSAZIONI: LA DIDATTICA DEI… | https://doi.org/10.13130/2037-3597/1229 |
| 3836 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.13130/2037-3597/15120 |
| 3838 | openalex | ESPLORARE LE LINGUE IN CLASSE. STRUMENTI E RISORSE PER UN LA… | https://doi.org/10.13130/2037-3597/9875 |
| 3851 | openalex | DIDATTICA PROCESS DRAMA: PRINCIPI DI BASE, ESTETICA E COINVO… | https://doi.org/10.13130/2037-3597/1243 |
| 3852 | openalex | IL CARAP, UN QUADRO DI RIFERIMENTO PER GLI APPROCCI PLURALI … | https://doi.org/10.13130/2037-3597/2823 |
| 3856 | openalex | GUIDA PER LO SVILUPPO E L’ATTUAZIONE DI CURRICOLI PER UNA ED… | https://doi.org/10.13130/2037-3597/1532 |
| 3866 | openalex | GUIDA PER LO SVILUPPO E L’ATTUAZIONE DI CURRICOLI PER UNA ED… | https://doi.org/10.13130/2037-3597/1928 |
| 3874 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 3883 | openalex | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUME… | https://doi.org/10.13130/2037-3597/9871 |
| 3886 | openalex | COSTRUIRE TESTI, STRUTTURARE CONVERSAZIONI: LA DIDATTICA DEI… | https://doi.org/10.13130/2037-3597/1229 |
| 3888 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.13130/2037-3597/15120 |
| 3911 | openalex | DIDATTICA PROCESS DRAMA: PRINCIPI DI BASE, ESTETICA E COINVO… | https://doi.org/10.13130/2037-3597/1243 |
| 3912 | openalex | IL CARAP, UN QUADRO DI RIFERIMENTO PER GLI APPROCCI PLURALI … | https://doi.org/10.13130/2037-3597/2823 |
| 3921 | openalex | UN LASCIAPASSARE PER L’ITALIA. LA LEGGE MARONI E L’OBBLIGO D… | https://doi.org/10.13130/2037-3597/1228 |

</details>

<details><summary>titolo troppo corto (69)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 130 | openalex | INTRODUZIONE | https://doi.org/10.54103/2037-3597/21969 |
| 554 | openalex | Metastasis | https://doi.org/10.1016/j.cell.2023.03.003 |
| 591 | openalex | Whitened Résumés | https://doi.org/10.1177/0001839216639577 |
| 801 | openalex | Resilience (Republished) | https://doi.org/10.5751/es-09088-210444 |
| 840 | openalex | Whitened Résumés | https://doi.org/10.1177/0001839216639577 |
| 954 | openalex | Dental caries | https://doi.org/10.1038/nrdp.2017.30 |
| 1000 | openalex | Dental caries | https://doi.org/10.1038/nrdp.2017.30 |
| 1064 | openalex | The<i>Gaia</i>mission | https://doi.org/10.1051/0004-6361/201629272 |
| 1427 | openalex | Abusive Supervision | https://doi.org/10.1146/annurev-orgpsych-0410… |
| 1453 | openalex | Digital Literacy | https://doi.org/10.4018/ijt.20200701.oa1 |
| 1496 | openalex | Attention-deficit/hyperactivity disorder | https://doi.org/10.1038/s41572-024-00495-0 |
| 1561 | openalex | The<i>Gaia</i>mission | https://doi.org/10.1051/0004-6361/201629272 |
| 1655 | openalex | Ordoliberalism Revisited | https://doi.org/10.15826/csp.2022.6.1.161 |
| 1964 | openalex | Computational Linguistics | https://doi.org/10.31695/ijasre.2024.1.1 |
| 2017 | openalex | Digital Economics | https://doi.org/10.1257/jel.20171452 |
| 2142 | openalex | Corporate Culture | https://doi.org/10.1146/annurev-financial-092… |
| 2277 | openalex | Digital Economics | https://doi.org/10.1257/jel.20171452 |
| 2317 | openalex | Hydrogel bioelectronics | https://doi.org/10.1039/c8cs00595h |
| 2367 | openalex | Digital Literacy | https://doi.org/10.4018/ijt.20200701.oa1 |
| 2501 | openalex | Network Agency | https://doi.org/10.5465/annals.2019.0037 |
| 2799 | openalex | Generative AI | https://doi.org/10.1007/s12599-023-00834-7 |
| 2932 | openalex | Foodborne pathogens | https://doi.org/10.3934/microbiol.2017.3.529 |
| 2996 | openalex | Dental caries | https://doi.org/10.1038/nrdp.2017.30 |
| 3056 | openalex | Reconsidering Self-Moderation | https://doi.org/10.1145/3415178 |
| 3109 | crossref | D’Annunzio scolastico | https://doi.org/10.30687/ada/2421-292x/2022/0… |
| 3135 | crossref | Presentazione | https://doi.org/10.30687/2280-6792/2017/17/00… |
| 3154 | crossref | Superbonus competenze | https://doi.org/10.17454/ardeth10-11.15 |
| 3182 | crossref | Editorial | https://doi.org/10.59471/debate2026335 |
| 3184 | crossref | Editorial | https://doi.org/10.59471/debate2025312 |
| 3185 | crossref | Editorial | https://doi.org/10.59471/debate2024303 |
| 3186 | crossref | Editorial | https://doi.org/10.59471/debate202122 |
| 3187 | crossref | Editorial | https://doi.org/10.59471/debate20229 |
| 3188 | crossref | Editorial | https://doi.org/10.59471/debate201969 |
| 3189 | crossref | Editorial | https://doi.org/10.59471/debate20221 |
| 3190 | crossref | Editorial | https://doi.org/10.59471/debate202130 |
| 3191 | crossref | Editorial | https://doi.org/10.59471/debate2025323 |
| 3192 | crossref | Editorial | https://doi.org/10.59471/debate202054 |
| 3193 | crossref | Notas | https://doi.org/10.59471/debate201984 |
| 3194 | crossref | Editorial | https://doi.org/10.59471/debate201977 |
| 3195 | crossref | Editorial | https://doi.org/10.59471/debate201886 |
| 3196 | crossref | Editorial | https://doi.org/10.59471/debate2017108 |
| 3197 | crossref | Editorial | https://doi.org/10.59471/debate2016117 |
| 3208 | crossref | Ponencia siete | https://doi.org/10.15765/poli.v1i675.1880 |
| 3238 | crossref | Delta Smelt | https://doi.org/10.1002/fsh.10796 |
| 3239 | crossref | Prednisolone | https://doi.org/10.1007/s40278-022-13890-5 |
| 3240 | crossref | Prednisone | https://doi.org/10.1007/s40278-022-12300-1 |
| 3241 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-17625-4 |
| 3244 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-19357-1 |
| 3246 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-18031-z |
| 3248 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-18914-9 |
| 3249 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-14260-4 |
| 3250 | crossref | Secukinumab | https://doi.org/10.1007/s40278-022-11565-7 |
| 3251 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-17163-x |
| 3254 | crossref | Warfarin | https://doi.org/10.1007/s40278-022-10111-x |
| 3255 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-13472-2 |
| 3256 | crossref | Corrigendum | https://doi.org/10.1177/01461672211073150 |
| 3257 | crossref | Fluorouracil/folinic-acid/oxaliplatin | https://doi.org/10.1007/s40278-022-07993-8 |
| 3258 | crossref | Tozinameran | https://doi.org/10.1007/s40278-022-08670-0 |
| 3260 | crossref | Prednisolone-acetate | https://doi.org/10.1007/s40278-022-10753-7 |
| 3261 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-11119-7 |
| 3263 | crossref | Pembrolizumab | https://doi.org/10.1007/s40278-022-15218-6 |
| 3268 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-19787-3 |
| 3269 | crossref | Ipilimumab/nivolumab/pembrolizumab | https://doi.org/10.1007/s40278-022-20199-y |
| 3270 | crossref | Levothyroxine sodium/pembrolizumab | https://doi.org/10.1007/s40278-022-16615-8 |
| 3271 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-14718-z |
| 3272 | crossref | Ponatinib/prednisone/triamcinolone | https://doi.org/10.1007/s40278-022-11917-4 |
| 3273 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-15587-6 |
| 3666 | openalex | Numero Integrale | https://doi.org/10.4081/scenario.2020.458 |
| 3763 | openalex | Didattica | https://hdl.handle.net/11585/1051010 |

</details>

<details><summary>abstract corto (<80 char) (46)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 14 | openalex | Sustainability mindset: a challenge for educational professi… | https://doi.org/10.36253/form-11549 |
| 23 | openalex | PSICOLOGIA DELLE MENTI ASSOCIATE - Le letture di Carlo Catta… | https://doi.org/10.4081/memo.2016.239 |
| 27 | openalex | RICERCA LINGUISTICA E IMPEGNO CIVILE IN TULLIO DE MAURO: UN … | https://doi.org/10.13130/2037-3597/8801 |
| 119 | openalex | La gestione operativa di un ecosistema: la Palude di Torre F… | https://doi.org/10.4081/nhs.2021.522 |
| 130 | openalex | INTRODUZIONE | https://doi.org/10.54103/2037-3597/21969 |
| 147 | openalex | Co-creare prodotti e processi con i clienti: i servizi degli… | https://doi.org/10.7433/s98.2015.18 |
| 159 | openalex | Sustainability mindset: a challenge for educational professi… | https://doi.org/10.36253/form-11549 |
| 163 | openalex | Verso la professione psicologica, tra confini incerti e tras… | https://doi.org/10.1421/88367 |
| 174 | openalex | PSICOLOGIA DELLE MENTI ASSOCIATE - Le letture di Carlo Catta… | https://doi.org/10.4081/memo.2016.239 |
| 207 | openalex | Verso la professione psicologica, tra confini incerti e tras… | https://doi.org/10.1421/88367 |
| 213 | openalex | RICERCA LINGUISTICA E IMPEGNO CIVILE IN TULLIO DE MAURO: UN … | https://doi.org/10.13130/2037-3597/8801 |
| 260 | openalex | Linee guida ESC/ERS 2022 per la diagnosi e il trattamento de… | https://doi.org/10.1714/4014.39906 |
| 271 | openalex | COVID-19: LA DECISIONE CLINICA IN CONDIZIONI DI CARENZA DI R… | https://doi.org/10.4081/scenario.2020.444 |
| 276 | openalex | Sustainability mindset: a challenge for educational professi… | https://doi.org/10.36253/form-11549 |
| 287 | openalex | PSICOLOGIA DELLE MENTI ASSOCIATE - Le letture di Carlo Catta… | https://doi.org/10.4081/memo.2016.239 |
| 915 | openalex | 2016 European Guidelines on cardiovascular disease preventio… | https://doi.org/10.1093/eurheartj/ehw106 |
| 916 | openalex | 2021 ESC/EACTS Guidelines for the management of valvular hea… | https://doi.org/10.1093/eurheartj/ehab395 |
| 965 | openalex | 2016 European Guidelines on cardiovascular disease preventio… | https://doi.org/10.1093/eurheartj/ehw106 |
| 966 | openalex | 2021 ESC/EACTS Guidelines for the management of valvular hea… | https://doi.org/10.1093/eurheartj/ehab395 |
| 2374 | openalex | The Lancet Public Health Commission on gambling | https://doi.org/10.1016/s2468-2667(24)00167-1 |
| 2958 | openalex | 2016 European Guidelines on cardiovascular disease preventio… | https://doi.org/10.1093/eurheartj/ehw106 |
| 3231 | crossref | Inforgrafía estado de alarma y derechos \| COVID-19 | https://doi.org/10.7203/clinicajuridica.17401 |
| 3280 | crossref | Linee Guida per La Calcolosi: Commento | https://doi.org/10.33393/gcnd.2014.903 |
| 3325 | openalex | Le prospettive occupazionali della green economy tra mito e … | http://hdl.handle.net/11380/744658 |
| 3338 | openalex | Management della scienza e trasferimento di conoscenza | https://doi.org/10.19245/25.05.bs.084 |
| 3382 | openalex | Management della scienza e trasferimento di conoscenza | https://doi.org/10.19245/25.05.bs.084 |
| 3391 | openalex | Dalla produzione automatizzata agli ambienti tecnologicament… | https://doi.org/10.3280/so2014-001001 |
| 3423 | openalex | Co-creare prodotti e processi con i clienti: i servizi degli… | https://doi.org/10.7433/s98.2015.18 |
| 3430 | openalex | Migranti, biopolitiche e sanità. Pratiche d'accesso all'assi… | https://doi.org/10.32054/2499-1848-2016-2-6 |
| 3457 | openalex | IL PARLATO IN (ITALIANO) L2: ASPETTI PRAGMATICI E PROSODICI | https://doi.org/10.13130/2037-3597/7583 |
| 3475 | openalex | Comunità urbane e rurali nella Sardegna punica di Età Elleni… | http://hdl.handle.net/10550/37571 |
| 3549 | openalex | Menegale, M. (2015). &lt;em&gt;Apprendimento linguistico: un… | https://doi.org/10.14277/2280-6792/el.le-4-2-… |
| 3563 | openalex | Servizi di tutorato didattico e Obblighi Formativi Aggiuntiv… | http://hdl.handle.net/11590/292508 |
| 3582 | openalex | Life skills and human transitions | https://doi.org/10.36253/form-14130 |
| 3600 | openalex | Il ruolo delle Università a favore dei tutori volontari di m… | https://doi.org/10.19241/lll.v15i33.149 |
| 3653 | openalex | Orientare e orientarsi. Dispositivi ed esperienze per l’educ… | http://hdl.handle.net/10446/121320 |
| 3666 | openalex | Numero Integrale | https://doi.org/10.4081/scenario.2020.458 |
| 3700 | openalex | Orientare e orientarsi. Dispositivi ed esperienze per l’educ… | http://hdl.handle.net/10446/121320 |
| 3756 | openalex | Sinergie istituzionali per l’orientamento: il laboratorio di… | https://hdl.handle.net/10281/616424 |
| 3781 | openalex | Sustainability mindset: a challenge for educational professi… | https://doi.org/10.36253/form-11549 |
| 3807 | openalex | L’Apprendistato in Alto Adige. Presentazione e valutazione c… | http://hdl.handle.net/10446/184516 |
| 3825 | openalex | Management della scienza e trasferimento di conoscenza | https://doi.org/10.19245/25.05.bs.084 |
| 3855 | openalex | Il diritto penale nelle società multiculturali: i reati cult… | https://doi.org/10.4067/s0718-339920110002000… |
| 3864 | openalex | Approccio metodologico in antropologia nell'analisi dei sist… | https://doi.org/10.32054/2499-1848-2015-1-3 |
| 3904 | openalex | Dalla produzione automatizzata agli ambienti tecnologicament… | https://doi.org/10.3280/so2014-001001 |
| 3913 | openalex | COVID-19: LA DECISIONE CLINICA IN CONDIZIONI DI CARENZA DI R… | https://doi.org/10.4081/scenario.2020.444 |

</details>

<details><summary>autori mancanti (43)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 0 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 100 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 258 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 947 | openalex | KDIGO 2017 Clinical Practice Guideline Update for the Diagno… | https://doi.org/10.1016/j.kisu.2017.04.001 |
| 995 | openalex | KDIGO 2017 Clinical Practice Guideline Update for the Diagno… | https://doi.org/10.1016/j.kisu.2017.04.001 |
| 3182 | crossref | Editorial | https://doi.org/10.59471/debate2026335 |
| 3238 | crossref | Delta Smelt | https://doi.org/10.1002/fsh.10796 |
| 3239 | crossref | Prednisolone | https://doi.org/10.1007/s40278-022-13890-5 |
| 3240 | crossref | Prednisone | https://doi.org/10.1007/s40278-022-12300-1 |
| 3241 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-17625-4 |
| 3243 | crossref | Rechtsbeschwerdebefugnis gegen Zurückweisung der Erstbeschwe… | https://doi.org/10.9785/mdtr-2022-760549 |
| 3244 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-19357-1 |
| 3246 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-18031-z |
| 3248 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-18914-9 |
| 3249 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-14260-4 |
| 3250 | crossref | Secukinumab | https://doi.org/10.1007/s40278-022-11565-7 |
| 3251 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-17163-x |
| 3254 | crossref | Warfarin | https://doi.org/10.1007/s40278-022-10111-x |
| 3255 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-13472-2 |
| 3256 | crossref | Corrigendum | https://doi.org/10.1177/01461672211073150 |
| 3257 | crossref | Fluorouracil/folinic-acid/oxaliplatin | https://doi.org/10.1007/s40278-022-07993-8 |
| 3258 | crossref | Tozinameran | https://doi.org/10.1007/s40278-022-08670-0 |
| 3260 | crossref | Prednisolone-acetate | https://doi.org/10.1007/s40278-022-10753-7 |
| 3261 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-11119-7 |
| 3263 | crossref | Pembrolizumab | https://doi.org/10.1007/s40278-022-15218-6 |
| 3268 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-19787-3 |
| 3269 | crossref | Ipilimumab/nivolumab/pembrolizumab | https://doi.org/10.1007/s40278-022-20199-y |
| 3270 | crossref | Levothyroxine sodium/pembrolizumab | https://doi.org/10.1007/s40278-022-16615-8 |
| 3271 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-14718-z |
| 3272 | crossref | Ponatinib/prednisone/triamcinolone | https://doi.org/10.1007/s40278-022-11917-4 |
| 3273 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-15587-6 |
| 3277 | crossref | Linee Guida AIRO-AIRB 2018: Neoplasie della Vescica | https://doi.org/10.1177/0300891618766104 |
| 3278 | crossref | Linee guida Carcinoma della Prostata - AIRO, 2016 | https://doi.org/10.5301/tj.2016.15934 |
| 3334 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 3336 | openalex |  | https://library.oapen.org/handle/20.500.12657… |
| 3381 | openalex |  | https://library.oapen.org/handle/20.500.12657… |
| 3482 | openalex | New Frontiers of Job Insecurity | https://directory.doabooks.org/handle/20.500.… |
| 3616 | openalex | The New World | https://edizionicafoscari.it/en/edizioni4/lib… |
| 3627 | openalex | Dialoghi con Luigi Mariucci | https://directory.doabooks.org/handle/20.500.… |
| 3632 | openalex | Eccellenze cafoscarine nella storia del Dipartimento di Econ… | https://edizionicafoscari.it/en/edizioni4/lib… |
| 3669 | openalex | Dimensione didattica, tecnologica e organizzativa. La costru… | http://library.oapen.org/handle/20.500.12657/… |
| 3823 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 3874 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |

</details>

<details><summary>probabile editoriale/errata/recensione (18)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 2116 | openalex | Special Issue Editorial: Artificial Intelligence in Organiza… | https://doi.org/10.17705/1jais.00662 |
| 2484 | openalex | Special Issue Editorial: Artificial Intelligence in Organiza… | https://doi.org/10.17705/1jais.00662 |
| 3182 | crossref | Editorial | https://doi.org/10.59471/debate2026335 |
| 3184 | crossref | Editorial | https://doi.org/10.59471/debate2025312 |
| 3185 | crossref | Editorial | https://doi.org/10.59471/debate2024303 |
| 3186 | crossref | Editorial | https://doi.org/10.59471/debate202122 |
| 3187 | crossref | Editorial | https://doi.org/10.59471/debate20229 |
| 3188 | crossref | Editorial | https://doi.org/10.59471/debate201969 |
| 3189 | crossref | Editorial | https://doi.org/10.59471/debate20221 |
| 3190 | crossref | Editorial | https://doi.org/10.59471/debate202130 |
| 3191 | crossref | Editorial | https://doi.org/10.59471/debate2025323 |
| 3192 | crossref | Editorial | https://doi.org/10.59471/debate202054 |
| 3194 | crossref | Editorial | https://doi.org/10.59471/debate201977 |
| 3195 | crossref | Editorial | https://doi.org/10.59471/debate201886 |
| 3196 | crossref | Editorial | https://doi.org/10.59471/debate2017108 |
| 3197 | crossref | Editorial | https://doi.org/10.59471/debate2016117 |
| 3256 | crossref | Corrigendum | https://doi.org/10.1177/01461672211073150 |
| 3598 | openalex | Nota editoriale. “Ricucire” prassi e teoria del diritto: spu… | https://dialnet.unirioja.es/servlet/oaiart?co… |

</details>

<details><summary>DOI mancante (9)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 285 | openalex | Nuovi dati d’archivio e nuove evidenze archeologiche sulla n… |  |
| 3305 | openalex | Proposta di Piano Nazionale Integrato per l'Energia ed il Cl… |  |
| 3480 | openalex | Pubblicare uno scavo all’epoca di YouTube: comunicazione arc… |  |
| 3492 | openalex | Educazione interculturale e apprendimento cooperativo: teori… |  |
| 3495 | openalex | Note sulla scuola del 21°secolo: il concetto di scuola 2.0 e… |  |
| 3578 | openalex | Nuovi paradigmi formativi per una nuova integrazione tra scu… |  |
| 3641 | openalex | Nuovi paradigmi formativi per una nuova integrazione tra scu… |  |
| 3698 | openalex | Il punto di vista dei bambini nei processi di affidamento fa… |  |
| 3814 | openalex | Aspetti strategici, motivazionali ed emotivi e successo acca… |  |

</details>

<details><summary>titolo vuoto (2)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 3336 | openalex |  | https://library.oapen.org/handle/20.500.12657… |
| 3381 | openalex |  | https://library.oapen.org/handle/20.500.12657… |

</details>

## Fase 3 — Categorizzazione

Articoli classificati: **286** (selezione: relevance >= 2, doppioni esclusi)  

### Metodologia

| Codice | Categoria | Descrizione | N | % |
|---|---|---|---|---|
| M1 | Review narrativa | Analisi descrittiva e sintetica della letteratura esistente su un tema… | 133 | 46.5% |
| M8 | Case study | Esame approfondito di un caso specifico (es. una scuola, un progetto l… | 50 | 17.5% |
| M3 | Studio qualitativo | Indagine basata su interviste, osservazioni o analisi testuale per com… | 48 | 16.8% |
| M6 | Survey/questionario | Raccolta dati quantitativi tramite questionari a studenti o docenti su… | 43 | 15.0% |
| M2 | Systematic review | Revisione sistematica di studi selezionati secondo protocolli rigorosi… | 32 | 11.2% |
| M5 | Analisi documentale/storica | Studio di fonti storiche, documenti d'epoca o archivi per ricostruire … | 20 | 7.0% |
| M4 | Azione di ricerca (Action research) | Ricerca condotta all'interno del contesto educativo per sviluppare e v… | 19 | 6.6% |
| M7 | Analisi bibliografica | Elaborazione di liste bibliografiche, recensioni di libri o analisi de… | 1 | 0.3% |

### Temi

| Codice | Categoria | Descrizione | N | % |
|---|---|---|---|---|
| T3 | Orientamento scolastico e universitario | Processi di scelta formativa, prevenzione del dropout, peer tutoring e… | 195 | 68.2% |
| T7 | Sostenibilità (SDGs) ed economia verde | Obiettivi di sviluppo sostenibile, foreste, green jobs e cittadinanza … | 80 | 28.0% |
| T1 | IA nell'educazione e valutazione | Uso di AI, ChatGPT e strumenti digitali per la valutazione, il feedbac… | 80 | 28.0% |
| T2 | Competenze trasversali (Soft Skills) | Focus su creatività, pensiero critico, comunicazione, collaborazione e… | 39 | 13.6% |
| T4 | Alternanza Scuola-Lavoro (ASL) | Esperienze di WBL, partnership scuola-impresa e public engagement nel … | 25 | 8.7% |
| T5 | Formazione docenti e tutoraggio | Sviluppo professionale dei docenti, sfide della didattica a distanza (… | 22 | 7.7% |
| T10 | Imprenditorialità educativa | Promozione dell'imprenditoria tra studenti universitari e ingegneri pe… | 10 | 3.5% |
| T6 | Inclusione e disabilità | Accessibilità, partecipazione al lavoro per persone con disabilità e e… | 6 | 2.1% |
| T8 | Educazione interculturale e migrazioni | Orientamento per studenti allofoni, narrazioni sulle migrazioni e dial… | 4 | 1.4% |
| T9 | Storia dell'educazione e diritti | Analisi storica di movimenti femminili, accesso all'istruzione delle b… | 2 | 0.7% |

> I codici (M*, T*) sono assegnati dalla fase di discovery e valgono solo all'interno di questo dataset. Definizioni complete in `results_queries_osservatorio.checked.categorized.categories.json`.

## Classifiche degli articoli pertinenti (relevance >= 3)

Articoli pertinenti al netto dei doppioni: **162**

### Per pertinenza (primi 25)

1. Makarova, E., Aeschlimann, B., & Herzog, W. (2019). The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations. *Frontiers in Education*. https://doi.org/10.3389/feduc.2019.00060  
  <sub>relevance 5/5 · 495 citazioni · metodologia: Survey/questionario · temi: IA nell'educazione e valutazione, Competenze trasversali (Soft Skills)</sub>
2. Guleria, P., & Sood, M. (2022). Explainable AI and machine learning: performance evaluation and explainability of classifiers on educational data mining inspired career counseling. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11221-2  
  <sub>relevance 5/5 · 161 citazioni · metodologia: Systematic review · temi: IA nell'educazione e valutazione, Orientamento scolastico e universitario</sub>
3. Jiang, Z., Wang, Y., Li, W., Peng, K. Z., & Wu, C. (2022). Career proactivity: A bibliometric literature review and a future research agenda. *Applied Psychology*. https://doi.org/10.1111/apps.12442  
  <sub>relevance 5/5 · 102 citazioni · metodologia: Systematic review, Analisi documentale/storica · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
4. Udayar, S., Fiori, M., Thalmayer, A. G., & Rossier, J. (2018). Investigating the link between trait emotional intelligence, career indecision, and self-perceived employability: The role of career adaptability. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2018.06.046  
  <sub>relevance 5/5 · 90 citazioni · metodologia: Studio qualitativo · temi: Orientamento scolastico e universitario</sub>
5. Lam, M. C., & Santos, A. (2017). The Impact of a College Career Intervention Program on Career Decision Self-Efficacy, Career Indecision, and Decision-Making Difficulties. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714539  
  <sub>relevance 5/5 · 89 citazioni · metodologia: Case study · temi: Orientamento scolastico e universitario</sub>
6. Levin, N., Braunstein‐Bercovitz, H., Lipshits‐Braziler, Y., Gati, I., & Rossier, J. (2019). Testing the structure of the Career Decision-Making Difficulties Questionnaire across country, gender, age, and decision status. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2019.103365  
  <sub>relevance 5/5 · 77 citazioni · metodologia: Systematic review · temi: Orientamento scolastico e universitario</sub>
7. Park, I., Kim, M., Kwon, S., & Lee, H. (2018). The Relationships of Self-Esteem, Future Time Perspective, Positive Affect, Social Support, and Career Decision: A Longitudinal Multilevel Study. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2018.00514  
  <sub>relevance 5/5 · 76 citazioni · metodologia: Studio qualitativo, Survey/questionario · temi: Orientamento scolastico e universitario</sub>
8. Parmentier, M., Pirsoul, T., & Nils, F. (2019). Examining the impact of emotional intelligence on career adaptability: A two-wave cross-lagged study. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2019.05.052  
  <sub>relevance 5/5 · 73 citazioni · metodologia: Studio qualitativo · temi: Competenze trasversali (Soft Skills), Orientamento scolastico e universitario</sub>
9. Zou, R., Zeb, S., Nisar, F., Yasmin, F., Poulová, P., & Haider, S. A. (2022). The Impact of Emotional Intelligence on Career Decision-Making Difficulties and Generalized Self-Efficacy Among University Students in China. *Psychology Research and Behavior Management*. https://doi.org/10.2147/prbm.s358742  
  <sub>relevance 5/5 · 68 citazioni · metodologia: Studio qualitativo · temi: Orientamento scolastico e universitario</sub>
10. Atitsogbe, K. A., Moumoula, I. A., Rochat, S., Antonietti, J., & Rossier, J. (2018). Vocational interests and career indecision in Switzerland and Burkina Faso: Cross-cultural similarities and differences. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2018.04.002  
  <sub>relevance 5/5 · 64 citazioni · metodologia: Systematic review · temi: Orientamento scolastico e universitario</sub>
11. Ebenehi, A. S., Rashid, A. M., & Bakar, A. R. (2016). Predictors of Career Adaptability Skill among Higher Education Students in Nigeria. *International Journal for Research in Vocational Education and Training*. https://doi.org/10.13152/ijrvet.3.3.3  
  <sub>relevance 5/5 · 55 citazioni · metodologia: Survey/questionario · temi: Orientamento scolastico e universitario</sub>
12. Storme, M., Çelik, P., & Myszkowski, N. (2017). Career Decision Ambiguity Tolerance and Career Decision-Making Difficulties in a French Sample: The Mediating Role of Career Decision Self-Efficacy. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717748958  
  <sub>relevance 5/5 · 54 citazioni · metodologia: Studio qualitativo · temi: Orientamento scolastico e universitario</sub>
13. Suryadi, B., Sawitri, D. R., Hayat, B., & Putra, M. D. K. (2020). The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students. *International Journal of Instruction*. https://doi.org/10.29333/iji.2020.1324a  
  <sub>relevance 5/5 · 54 citazioni · metodologia: Survey/questionario, Case study · temi: Orientamento scolastico e universitario</sub>
14. Humayon, A. A., Raza, S., Khan, R. A., & Ansari, N. U. A. (2018). Effect of Family Influence, Personal Interest and Economic Considerations on Career Choice amongst Undergraduate Students in Higher Educational Institutions of Vehari, Pakistan. *International Journal of Organizational Leadership*. https://doi.org/10.33844/ijol.2018.60333  
  <sub>relevance 5/5 · 54 citazioni · metodologia: Survey/questionario · temi: Orientamento scolastico e universitario</sub>
15. Zhang, Y. C., Zhou, N., Cao, H., Liang, Y., Yu, S., Li, J., Deng, L., Sun, R., Wu, Q., Li, P., Xiong, Q., Nie, R., & Fang, X. (2019). Career-Specific Parenting Practices and Career Decision-Making Self-Efficacy Among Chinese Adolescents: The Interactive Effects of Parenting Practices and the Mediating Role of Autonomy. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2019.00363  
  <sub>relevance 5/5 · 53 citazioni · metodologia: Studio qualitativo · temi: Orientamento scolastico e universitario</sub>
16. Zhang, Z., Yu, X., & Liu, X. (2022). Do I decide my career? Linking career stress, career exploration, and future work self to career planning or indecision. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2022.997984  
  <sub>relevance 5/5 · 51 citazioni · metodologia: Studio qualitativo · temi: Orientamento scolastico e universitario</sub>
17. Daryanto, T., Ding, X., Wilhelm, L., Stil, S., Knutsen, K. M., & Rho, E. H. R. (2025). Conversate: Supporting Reflective Learning in Interview Practice Through Interactive Simulation and Dialogic Feedback. *Proceedings of the ACM on Human-Computer Interaction*. https://doi.org/10.1145/3701188  
  <sub>relevance 5/5 · 30 citazioni · metodologia: Studio qualitativo · temi: IA nell'educazione e valutazione, Orientamento scolastico e universitario</sub>
18. Pavlova, M., Lee, J. C., & Maclean, R. (2017). Complexities of school to work transitions. *Educational Research for Policy and Practice*. https://doi.org/10.1007/s10671-017-9211-5  
  <sub>relevance 5/5 · 21 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
19. Fagioli, S. (2019). Orientamento universitario in itinere: principali modalità e strumenti. *ECPS, Journal of educational cultural and psychological studies, The series*. https://doi.org/10.7359/892-2019-fagi  
  <sub>relevance 5/5 · 5 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
20. Savickas, M. L., Nota, L., Rossier, J., Dauwalder, J., Duarte, E., Guichard, J., Soresi, S., Esbroeck, R. V., & Vianen, A. R. V. (2010). Life design: Un paradigma per la costruzione della vita professionale nel XXI secolo. *IRIS*. https://iris.unil.ch/handle/iris/191260  
  <sub>relevance 5/5 · 5 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
21. Federighi, P., Gobbo, G. D., & Frison, D. (2021). Un dispositivo di self-directed guidance per orientare alle professioni educative. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11488  
  <sub>relevance 5/5 · 5 citazioni · metodologia: Case study · temi: Orientamento scolastico e universitario</sub>
22. Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Azione di ricerca (Action research) · temi: Orientamento scolastico e universitario, Alternanza Scuola-Lavoro (ASL), Competenze trasversali (Soft Skills)</sub>
23. Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Azione di ricerca (Action research), Survey/questionario · temi: Orientamento scolastico e universitario, IA nell'educazione e valutazione</sub>
24. Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
25. Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484  
  <sub>relevance 5/5 · 4 citazioni · metodologia: Case study · temi: Orientamento scolastico e universitario</sub>

### Per citazioni ricevute (primi 25)

1. Spurk, D., Hirschi, A., Wang, M., Valero, D. C., & Kauffeld, S. (2020). Latent profile analysis: A review and “how to” guide of its application within vocational behavior research. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103445  
  <sub>relevance 4/5 · 1865 citazioni · metodologia: Systematic review · temi: IA nell'educazione e valutazione</sub>
2. Brougham, D., & Haar, J. (2017). Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Employees’ perceptions of our future workplace. *Journal of Management & Organization*. https://doi.org/10.1017/jmo.2016.55  
  <sub>relevance 3/5 · 961 citazioni · metodologia: Studio qualitativo, Survey/questionario · temi: IA nell'educazione e valutazione, Competenze trasversali (Soft Skills)</sub>
3. Vos, A. D., Heijden, B. V. D., & Akkermans, J. (2018). Sustainable careers: Towards a conceptual model. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2018.06.011  
  <sub>relevance 3/5 · 812 citazioni · metodologia: Review narrativa · temi: Sostenibilità (SDGs) ed economia verde</sub>
4. Ferrel, M., & Ryan, J. (2020). The Impact of COVID-19 on Medical Education. *Cureus*. https://doi.org/10.7759/cureus.7492  
  <sub>relevance 3/5 · 701 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
5. Hanushek, E. A., Schwerdt, G., Woessmann, L., & Zhang, L. (2016). General Education, Vocational Education, and Labor-Market Outcomes over the Lifecycle. *The Journal of Human Resources*. https://doi.org/10.3368/jhr.52.1.0415-7074r  
  <sub>relevance 4/5 · 667 citazioni · metodologia: Systematic review · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
6. Knekta, E., Runyon, C., & Eddy, S. L. (2019). One Size Doesn’t Fit All: Using Factor Analysis to Gather Validity Evidence When Using Surveys in Your Research. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.18-04-0064  
  <sub>relevance 4/5 · 626 citazioni · metodologia: Review narrativa, Systematic review · temi: IA nell'educazione e valutazione</sub>
7. Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090  
  <sub>relevance 3/5 · 602 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
8. Estrada, M., Hernandez, P. R., & Schultz, P. W. (2018). A Longitudinal Study of How Quality Mentorship and Research Experience Integrate Underrepresented Minorities into STEM Careers. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.17-04-0066  
  <sub>relevance 3/5 · 506 citazioni · metodologia: Systematic review, Case study · temi: IA nell'educazione e valutazione, Formazione docenti e tutoraggio</sub>
9. Makarova, E., Aeschlimann, B., & Herzog, W. (2019). The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations. *Frontiers in Education*. https://doi.org/10.3389/feduc.2019.00060  
  <sub>relevance 5/5 · 495 citazioni · metodologia: Survey/questionario · temi: IA nell'educazione e valutazione, Competenze trasversali (Soft Skills)</sub>
10. Stambulova, N., Ryba, T. V., & Henriksen, K. (2020). Career development and transitions of athletes: the International Society of Sport Psychology Position Stand Revisited. *International Journal of Sport and Exercise Psychology*. https://doi.org/10.1080/1612197x.2020.1737836  
  <sub>relevance 3/5 · 400 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
11. Akkermans, J., & Tims, M. (2016). Crafting your Career: How Career Competencies Relate to Career Success via Job Crafting. *Applied Psychology*. https://doi.org/10.1111/apps.12082  
  <sub>relevance 4/5 · 394 citazioni · metodologia: Studio qualitativo · temi: Competenze trasversali (Soft Skills), Orientamento scolastico e universitario</sub>
12. Morandini, S., Fraboni, F., Angelis, M. D., Puzzo, G., Giusino, D., & Pietrantoni, L. (2023). The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskilling in Organisations. *Informing Science The International Journal of an Emerging Transdiscipline*. https://doi.org/10.28945/5078  
  <sub>relevance 3/5 · 379 citazioni · metodologia: Review narrativa · temi: IA nell'educazione e valutazione</sub>
13. Jackson, D. (2016). Re-conceptualising graduate employability: the importance of pre-professional identity. *Higher Education Research & Development*. https://doi.org/10.1080/07294360.2016.1139551  
  <sub>relevance 4/5 · 374 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
14. Sithole, A., Chiyaka, E. T., McCarthy, P., Mupinga, D. M., Bucklein, B. K., & Kibirige, J. (2017). Student Attraction, Persistence and Retention in STEM Programs: Successes and Continuing Challenges. *Higher Education Studies*. https://doi.org/10.5539/hes.v7n1p46  
  <sub>relevance 3/5 · 354 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
15. Damgaard, M. T., & Nielsen, H. S. (2018). Nudging in education. *Economics of Education Review*. https://doi.org/10.1016/j.econedurev.2018.03.008  
  <sub>relevance 3/5 · 305 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
16. Jackson, D., & Bridgstock, R. (2020). What actually works to enhance graduate employability? The relative value of curricular, co-curricular, and extra-curricular learning and paid work. *Higher Education*. https://doi.org/10.1007/s10734-020-00570-x  
  <sub>relevance 4/5 · 280 citazioni · metodologia: Systematic review · temi: Orientamento scolastico e universitario, IA nell'educazione e valutazione</sub>
17. Ertl, B., Luttenberger, S., & Paechter, M. (2017). The Impact of Gender Stereotypes on the Self-Concept of Female Students in STEM Subjects with an Under-Representation of Females. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2017.00703  
  <sub>relevance 3/5 · 260 citazioni · metodologia: Survey/questionario · temi: IA nell'educazione e valutazione</sub>
18. Akkermans, J., & Kubasch, S. (2017). #Trending topics in careers: a review and future research agenda. *Career Development International*. https://doi.org/10.1108/cdi-08-2017-0143  
  <sub>relevance 3/5 · 253 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
19. Goulart, V. G., Liboni, L. B., & Cezarino, L. O. (2021). Balancing skills in the digital transformation era: The future of jobs and the role of higher education. *Industry and Higher Education*. https://doi.org/10.1177/09504222211029796  
  <sub>relevance 3/5 · 234 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
20. Gorgievski, M. J., Stephan, U., Łaguna, M., & Moriano, J. A. (2017). Predicting Entrepreneurial Career Intentions. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714541  
  <sub>relevance 3/5 · 211 citazioni · metodologia: Survey/questionario · temi: Imprenditorialità educativa</sub>
21. Schippers, M. C., & Ziegler, N. (2019). Life Crafting as a Way to Find Purpose and Meaning in Life. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2019.02778  
  <sub>relevance 3/5 · 198 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
22. Guleria, P., & Sood, M. (2022). Explainable AI and machine learning: performance evaluation and explainability of classifiers on educational data mining inspired career counseling. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11221-2  
  <sub>relevance 5/5 · 161 citazioni · metodologia: Systematic review · temi: IA nell'educazione e valutazione, Orientamento scolastico e universitario</sub>
23. Vos, A. D., Jacobs, S., & Verbruggen, M. (2021). Career transitions and employability. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103475  
  <sub>relevance 4/5 · 146 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
24. Fabio, A. D., & Kenny, M. E. (2016). From Decent Work to Decent Lives: Positive Self and Relational Management (PS&amp;RM) in the Twenty-First Century. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00361  
  <sub>relevance 4/5 · 144 citazioni · metodologia: Studio qualitativo · temi: IA nell'educazione e valutazione, Competenze trasversali (Soft Skills)</sub>
25. Koçak, O., Ak, N., Erdem, S. S., Sinan, M., Younis, M. Z., & Erdoğan, A. (2021). The Role of Family Influence and Academic Satisfaction on Career Decision-Making Self-Efficacy and Happiness. *International Journal of Environmental Research and Public Health*. https://doi.org/10.3390/ijerph18115919  
  <sub>relevance 4/5 · 135 citazioni · metodologia: Survey/questionario · temi: Orientamento scolastico e universitario</sub>

### Più recenti (primi 25)

1. Riva, M., & Badino, M. (2026). L’esperienza istituzionale del Gruppo Orientamento in ingresso – Commissione CRUI 2022-2025. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/615181  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Analisi documentale/storica · temi: Orientamento scolastico e universitario</sub>
2. Stanzione, I., Truffelli, E., & Pagani, V. (2026). Dentro e fuori dalla scuola. *Fondazione Bologna University Press eBooks*. https://doi.org/10.30682/9791254777770  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
3. D'ALESSIO, F., Carlo, E. D., & Farina, M. L. (2026). Attività Nazionale PCTO 2024/2025. *Open MIND*. https://doi.org/10.20371/inaf/techrep/375  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Analisi documentale/storica · temi: Alternanza Scuola-Lavoro (ASL)</sub>
4. Riva, M., Pettenati, M., Martinelli, S., & Tancredi, A. (2026). Sinergie istituzionali per l’orientamento: il laboratorio di co-progettazione CRUI-INDIRE. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/616424  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
5. Femminini, A., & Germani, S. (2026). Competenze trasversali e orientamento professionale: uno studio sull'efficacia dei percorsi di formazione tra scuola e lavoro a partire dall'analisi degli indicatori di qualita. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1764430  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Systematic review · temi: Competenze trasversali (Soft Skills), Orientamento scolastico e universitario</sub>
6. Hinostroza Huacho, M. T. (2026). Desempeño docente tutor y actitudes hacia el estudio en estudiantes de nivel secundaria de Tápuc. *Llimpi*. https://doi.org/10.54943/lree.v6i1.818  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Survey/questionario, Case study · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
7. Vignarelli, S. C. (2026). Nell’Universita un’esperienza di orientamento per pensare futuri possibili con studenti delle scuole superiori. *Archivio Istituzionale della Ricerca (Universita Degli Studi Di Milano)*. https://hdl.handle.net/2434/1240535  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Review narrativa, Azione di ricerca (Action research) · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
8. Ibarra Uribe, L. M., & Fonseca Bautista, C. D. (2026). Características, alcances y limitaciones de la acción tutorial en el bachillerato. El papel del docente – tutor. *LATAM Revista Latinoamericana de Ciencias Sociales y Humanidades*. https://doi.org/10.56712/latam.v7i1.5478  
  <sub>relevance 3/5 · 0 citazioni · metodologia: Case study, Studio qualitativo · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
9. Calle-Molina, M. A. (2026). La figura del tutor personalizado en educación superior a través de la inteligencia generativa. Una mirada desde el estudiante y el docente universitario. *KIRIA: Revista Científica Multidisciplinaria*. https://doi.org/10.53877/tt8r1m54  
  <sub>relevance 3/5 · 0 citazioni · metodologia: Survey/questionario · temi: IA nell'educazione e valutazione, Formazione docenti e tutoraggio</sub>
10. Daryanto, T., Ding, X., Wilhelm, L., Stil, S., Knutsen, K. M., & Rho, E. H. R. (2025). Conversate: Supporting Reflective Learning in Interview Practice Through Interactive Simulation and Dialogic Feedback. *Proceedings of the ACM on Human-Computer Interaction*. https://doi.org/10.1145/3701188  
  <sub>relevance 5/5 · 30 citazioni · metodologia: Studio qualitativo · temi: IA nell'educazione e valutazione, Orientamento scolastico e universitario</sub>
11. Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review narrativa, Case study · temi: Orientamento scolastico e universitario, Formazione docenti e tutoraggio</sub>
12. carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Studio qualitativo, Case study · temi: IA nell'educazione e valutazione, Orientamento scolastico e universitario</sub>
13. Ferraro, S. (2025). Recensione del libro "Orientamento educativo e professionale" Review of the book "Orientamento educativo e professionale". *Community Notebook. People, Education and Welfare in the Society 5.0*. https://doi.org/10.61007/qdc.2025.3.393  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
14. Kochanowicz, A. M. (2025). Review of: Ilaria Tatulli. Ragazze e donne con disabilità: Percorsi storico-culturali, narrazioni e orientamento formativo [Girls and Women with Disabilities: Historical-Cultural Pathways, Narratives, and Formative Orientation]. Milano: FrancoAngeli, 2023. 179 pp. *INSTED: Interdisciplinary Studies in Education &amp; Society*. https://doi.org/10.34862/tce.2025.2.6  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Inclusione e disabilità</sub>
15. Sicurello, R. (2025). Orientamento attivo nella transizione scuola-università-lavoro. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa2-2024oa19156  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
16. Re, L. D., & Nigri, A. (2025). Strategie di valutazione per contrastare la dispersione universitaria attraverso l’empowerment e per progettare pratiche di orientamento educativo e professionale: un progetto prin delle università di padova e foggia. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2025.3.390  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Systematic review · temi: Orientamento scolastico e universitario, IA nell'educazione e valutazione</sub>
17. Filomena, I., Fausta, S., & Paola, A. (2025). Orientamento 4.0: L’Intelligenza artificiale per una transizione scuola–lavoro inclusiva. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://hdl.handle.net/11393/377590  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Alternanza Scuola-Lavoro (ASL)</sub>
18. BIOLCATI, R., MANCINI, G., & TRUFFELLI, E. (2025). Studio 3: ricerca retrospettiva - Gli effetti a medio termine. *Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna)*. https://hdl.handle.net/11585/1028900  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Studio qualitativo, Survey/questionario · temi: Orientamento scolastico e universitario, Alternanza Scuola-Lavoro (ASL)</sub>
19. R., S., & F., P. (2025). Il Progetto di Vita. Verso un paradigma integrato tra Universal Design for Transition e Life Designing. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://journals.francoangeli.it/index.php/ess/article/view/20910  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario, Inclusione e disabilità</sub>
20. Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Case study · temi: Orientamento scolastico e universitario, Alternanza Scuola-Lavoro (ASL)</sub>
21. Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Review narrativa · temi: Orientamento scolastico e universitario</sub>
22. De Lima Dias, M. S., Costa, E. C. D., & da Silva Neto, P. M. (2025). VISITA TÉCNICA EXTENSIONISTA À USINA DE ITAIPU:  O PROJETO TUTOR E APRENDIZAGENS SOCIAIS TECHNICAL VISIT EXTENSIONIST AT THE ITAIPU PLANT: THE TUTOR PROJECT AND SOCIAL LEARNING VISITA TÉCNICA EXTENSIONISTA A LA PLANTA DE ITAIPU: EL PROYECTO TUTOR Y EL APRENDIZAJE SOCIAL. *Revista Extensão &amp; Sociedade*. https://doi.org/10.21680/2178-6054.2024v18n2id38138  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Azione di ricerca (Action research), Case study · temi: Orientamento scolastico e universitario, Sostenibilità (SDGs) ed economia verde</sub>
23. Pagani, V., Rossi, M., Viscuso, G., Benvenuto, G., & Pastori, G. (2025). Rethinking PCTO with Student Voice: opportunities, challenges, and perspectives for combating school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17616  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Studio qualitativo, Case study · temi: Competenze trasversali (Soft Skills), Orientamento scolastico e universitario</sub>
24. Stanzione, I., Marini, M., Truffelli, E., & Nigris, E. (2025). PCTO quality indicators, student satisfaction, and school dropout: a study in three Italian regions. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17602  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Case study, Survey/questionario · temi: Orientamento scolastico e universitario, Alternanza Scuola-Lavoro (ASL)</sub>
25. Piccone, F. (2025). Il contributo dei PCTO alla formazione del pubblico musicale: ricerca musicologica, strategie didattiche. *Musica docta*. https://doi.org/10.60923/issn.2039-9715/23523  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Review narrativa, Analisi documentale/storica · temi: Orientamento scolastico e universitario, Alternanza Scuola-Lavoro (ASL)</sub>

### Per tema

Ogni articolo compare sotto tutti i temi che gli sono stati assegnati.

<details><summary>T3 — Orientamento scolastico e universitario (134)</summary>

- Guleria, P., & Sood, M. (2022). Explainable AI and machine learning: performance evaluation and explainability of classifiers on educational data mining inspired career counseling. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11221-2 <sub>[relevance 5/5]</sub>
- Jiang, Z., Wang, Y., Li, W., Peng, K. Z., & Wu, C. (2022). Career proactivity: A bibliometric literature review and a future research agenda. *Applied Psychology*. https://doi.org/10.1111/apps.12442 <sub>[relevance 5/5]</sub>
- Udayar, S., Fiori, M., Thalmayer, A. G., & Rossier, J. (2018). Investigating the link between trait emotional intelligence, career indecision, and self-perceived employability: The role of career adaptability. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2018.06.046 <sub>[relevance 5/5]</sub>
- Lam, M. C., & Santos, A. (2017). The Impact of a College Career Intervention Program on Career Decision Self-Efficacy, Career Indecision, and Decision-Making Difficulties. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714539 <sub>[relevance 5/5]</sub>
- Levin, N., Braunstein‐Bercovitz, H., Lipshits‐Braziler, Y., Gati, I., & Rossier, J. (2019). Testing the structure of the Career Decision-Making Difficulties Questionnaire across country, gender, age, and decision status. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2019.103365 <sub>[relevance 5/5]</sub>
- Park, I., Kim, M., Kwon, S., & Lee, H. (2018). The Relationships of Self-Esteem, Future Time Perspective, Positive Affect, Social Support, and Career Decision: A Longitudinal Multilevel Study. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2018.00514 <sub>[relevance 5/5]</sub>
- Parmentier, M., Pirsoul, T., & Nils, F. (2019). Examining the impact of emotional intelligence on career adaptability: A two-wave cross-lagged study. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2019.05.052 <sub>[relevance 5/5]</sub>
- Zou, R., Zeb, S., Nisar, F., Yasmin, F., Poulová, P., & Haider, S. A. (2022). The Impact of Emotional Intelligence on Career Decision-Making Difficulties and Generalized Self-Efficacy Among University Students in China. *Psychology Research and Behavior Management*. https://doi.org/10.2147/prbm.s358742 <sub>[relevance 5/5]</sub>
- Atitsogbe, K. A., Moumoula, I. A., Rochat, S., Antonietti, J., & Rossier, J. (2018). Vocational interests and career indecision in Switzerland and Burkina Faso: Cross-cultural similarities and differences. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2018.04.002 <sub>[relevance 5/5]</sub>
- Ebenehi, A. S., Rashid, A. M., & Bakar, A. R. (2016). Predictors of Career Adaptability Skill among Higher Education Students in Nigeria. *International Journal for Research in Vocational Education and Training*. https://doi.org/10.13152/ijrvet.3.3.3 <sub>[relevance 5/5]</sub>
- Storme, M., Çelik, P., & Myszkowski, N. (2017). Career Decision Ambiguity Tolerance and Career Decision-Making Difficulties in a French Sample: The Mediating Role of Career Decision Self-Efficacy. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717748958 <sub>[relevance 5/5]</sub>
- Suryadi, B., Sawitri, D. R., Hayat, B., & Putra, M. D. K. (2020). The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students. *International Journal of Instruction*. https://doi.org/10.29333/iji.2020.1324a <sub>[relevance 5/5]</sub>
- Humayon, A. A., Raza, S., Khan, R. A., & Ansari, N. U. A. (2018). Effect of Family Influence, Personal Interest and Economic Considerations on Career Choice amongst Undergraduate Students in Higher Educational Institutions of Vehari, Pakistan. *International Journal of Organizational Leadership*. https://doi.org/10.33844/ijol.2018.60333 <sub>[relevance 5/5]</sub>
- Zhang, Y. C., Zhou, N., Cao, H., Liang, Y., Yu, S., Li, J., Deng, L., Sun, R., Wu, Q., Li, P., Xiong, Q., Nie, R., & Fang, X. (2019). Career-Specific Parenting Practices and Career Decision-Making Self-Efficacy Among Chinese Adolescents: The Interactive Effects of Parenting Practices and the Mediating Role of Autonomy. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2019.00363 <sub>[relevance 5/5]</sub>
- Zhang, Z., Yu, X., & Liu, X. (2022). Do I decide my career? Linking career stress, career exploration, and future work self to career planning or indecision. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2022.997984 <sub>[relevance 5/5]</sub>
- Daryanto, T., Ding, X., Wilhelm, L., Stil, S., Knutsen, K. M., & Rho, E. H. R. (2025). Conversate: Supporting Reflective Learning in Interview Practice Through Interactive Simulation and Dialogic Feedback. *Proceedings of the ACM on Human-Computer Interaction*. https://doi.org/10.1145/3701188 <sub>[relevance 5/5]</sub>
- Pavlova, M., Lee, J. C., & Maclean, R. (2017). Complexities of school to work transitions. *Educational Research for Policy and Practice*. https://doi.org/10.1007/s10671-017-9211-5 <sub>[relevance 5/5]</sub>
- Fagioli, S. (2019). Orientamento universitario in itinere: principali modalità e strumenti. *ECPS, Journal of educational cultural and psychological studies, The series*. https://doi.org/10.7359/892-2019-fagi <sub>[relevance 5/5]</sub>
- Savickas, M. L., Nota, L., Rossier, J., Dauwalder, J., Duarte, E., Guichard, J., Soresi, S., Esbroeck, R. V., & Vianen, A. R. V. (2010). Life design: Un paradigma per la costruzione della vita professionale nel XXI secolo. *IRIS*. https://iris.unil.ch/handle/iris/191260 <sub>[relevance 5/5]</sub>
- Federighi, P., Gobbo, G. D., & Frison, D. (2021). Un dispositivo di self-directed guidance per orientare alle professioni educative. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11488 <sub>[relevance 5/5]</sub>
- Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48 <sub>[relevance 5/5]</sub>
- Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805 <sub>[relevance 5/5]</sub>
- Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530 <sub>[relevance 5/5]</sub>
- Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484 <sub>[relevance 5/5]</sub>
- Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033 <sub>[relevance 5/5]</sub>
- Fontana, M. (2018). Educare alla scelta della scuola secondaria di secondo grado e orientare per preparare al futuro. *International Journal of Developmental and Educational Psychology Revista INFAD de psicología*. https://doi.org/10.17060/ijodaep.2018.n1.v1.1182 <sub>[relevance 5/5]</sub>
- Rossini, V., Gemma, C. M., Manuti, A., & Pastore, S. (2014). Cosa mi aspetto dall’Università? Un’esperienza di orientamento e … gli studenti rispondono. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. https://doi.org/10.12897/01.00036 <sub>[relevance 5/5]</sub>
- Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635 <sub>[relevance 5/5]</sub>
- Mura, A., Tatulli, I., & Agrillo, F. (2021). Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione. *UNICA IRIS Institutional Research Information System (University of Cagliari)*. https://doi.org/10.14605/iss2022109 <sub>[relevance 5/5]</sub>
- Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318 <sub>[relevance 5/5]</sub>
- carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25 <sub>[relevance 5/5]</sub>
- Boerchi, D., Benini, S., & Tacconi, S. (2024). Professione orientatore: analisi comparativa tra Italia e altre nazioni europee. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2024.2.303 <sub>[relevance 5/5]</sub>
- Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894 <sub>[relevance 5/5]</sub>
- Ferraro, S. (2025). Recensione del libro "Orientamento educativo e professionale" Review of the book "Orientamento educativo e professionale". *Community Notebook. People, Education and Welfare in the Society 5.0*. https://doi.org/10.61007/qdc.2025.3.393 <sub>[relevance 5/5]</sub>
- Malavasi, P. (2023). Sistemi educativi, orientamento, lavoro. Nuove generazioni e ricerca pedagogica. *Studi sulla Formazione/Open Journal of Education*. https://doi.org/10.36253/ssf-14968 <sub>[relevance 5/5]</sub>
- Valencia Bolaños, M. (2016). Intersubjetividad orientativa nueva ética en que la acción individual y el compromiso personal no estén desvinculados de los intereses colectivos. *revistapuce*. https://doi.org/10.26807/revpuce.v0i102.6 <sub>[relevance 5/5]</sub>
- Kochanowicz, A. M. (2025). Review of: Ilaria Tatulli. Ragazze e donne con disabilità: Percorsi storico-culturali, narrazioni e orientamento formativo [Girls and Women with Disabilities: Historical-Cultural Pathways, Narratives, and Formative Orientation]. Milano: FrancoAngeli, 2023. 179 pp. *INSTED: Interdisciplinary Studies in Education &amp; Society*. https://doi.org/10.34862/tce.2025.2.6 <sub>[relevance 5/5]</sub>
- Pace, F., Mobile, C. U., Tata, G. S., & Bellantoni, F. (2015). Adattabilità, benessere e ricerca attiva del lavoro nei giovani disoccupati. *Nova Science Publishers (Nova Science Publishers, Inc.)*. http://hdl.handle.net/10447/216254 <sub>[relevance 5/5]</sub>
- Sicurello, R. (2025). Orientamento attivo nella transizione scuola-università-lavoro. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa2-2024oa19156 <sub>[relevance 5/5]</sub>
- Re, L. D., & Nigri, A. (2025). Strategie di valutazione per contrastare la dispersione universitaria attraverso l’empowerment e per progettare pratiche di orientamento educativo e professionale: un progetto prin delle università di padova e foggia. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2025.3.390 <sub>[relevance 5/5]</sub>
- Ricciardi, M. (2021). Per costruire competenze orientative: ambienti di apprendimento e professionalità docente. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.7346/-fei-xix-02-21_13 <sub>[relevance 5/5]</sub>
- Filomena, I., Fausta, S., & Paola, A. (2025). Orientamento 4.0: L’Intelligenza artificiale per una transizione scuola–lavoro inclusiva. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://hdl.handle.net/11393/377590 <sub>[relevance 5/5]</sub>
- Riva, M., & Badino, M. (2026). L’esperienza istituzionale del Gruppo Orientamento in ingresso – Commissione CRUI 2022-2025. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/615181 <sub>[relevance 5/5]</sub>
- Casaschi, C. M. T. (2015). Orientare e orientarsi. Dispositivi ed esperienze per l’educazione alla scelta in ambito scolastico. *Aisberg (University of Bergamo)*. http://hdl.handle.net/10446/121320 <sub>[relevance 5/5]</sub>
- Curatolo, P. R. A. (2014). L'orientamento, il tutorato e l'empowerment in presenza e a distanza nella transiziones all'università: esperienze italiane e spagnole a confronto. *Tesis Doctorals en Xarxa (Consorci de Serveis Universitaris de Catalunya)*. http://hdl.handle.net/10481/31342 <sub>[relevance 5/5]</sub>
- Chianese, G. (2018). Servizi di tutoring e orientamento all’università: uno sguardo all’Europa. *ArTS Archivio della ricerca di Trieste (University of Trieste https://www.units.it/)*. https://ojs.pensamultimedia.it/index.php/studium/issue/view/171 <sub>[relevance 5/5]</sub>
- Stanzione, I., Truffelli, E., & Pagani, V. (2026). Dentro e fuori dalla scuola. *Fondazione Bologna University Press eBooks*. https://doi.org/10.30682/9791254777770 <sub>[relevance 5/5]</sub>
- Bucci, O. (2017). Intrapreneurial Self-Capital per il XXI secolo: nuove prospettive di ricerca e intervento. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1080559 <sub>[relevance 5/5]</sub>
- Milani, L., & Mosso, C. O. (2015). PhD program between vocational and lifelong guidance. Thoughts, paths and proposals for training/Dottorato tra orientamento e accompagnamento. Riflessioni, percorsi e proposte per la formazione. *Institutional Research Information System University of Turin (University of Turin)*. http://hdl.handle.net/2318/1526152 <sub>[relevance 5/5]</sub>
- Sartori, F., Ress, A., & Buzzi, C. (2016). Ripensare all’alternanza: le valutazioni critiche dei neo-diplomati trentini nei confronti delle azioni proposte dalle scuole. *Institutional Research Information System (Università degli Studi di Trento)*. http://hdl.handle.net/11572/154660 <sub>[relevance 5/5]</sub>
- Camardella, D., Manuti, A., Giancaspro, M. L., & María, L. (2017). Verso un modello psicologico di career management nella condizione “Not in Employment, nor in Education or Training”: uno studio esplorativo sui NEET. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. https://doi.org/10.14605/cs1011706 <sub>[relevance 5/5]</sub>
- Bentivogli, M. (2024). Orientare nelle transizioni le scuola-universita-lavoro promuovendo le character skills. *Virtual Community of Pathological Anatomy (University of Castilla La Mancha)*. https://hdl.handle.net/11311/1314586 <sub>[relevance 5/5]</sub>
- Santis, A. D. (2012). Orientamento universitario ed eLearning: il progetto E-start delle Facoltà di Agraria e Scienze della Formazione dell’Università degli Studi di Foggia. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1177683 <sub>[relevance 5/5]</sub>
- Marcarini, M. F. R. L. (2012). Orientamento: a ciascuno la sua strada. Evoluzione delle teorie e riflessioni educative. *Aisberg (University of Bergamo)*. http://hdl.handle.net/10446/27024 <sub>[relevance 5/5]</sub>
- M., B. M., M., S., & E., Z. (2023). Il dis-orientamento come navigazione nell’incertezza:una ricerca con adolescenti in comunita di indaginefilosofica. *Padua Research Archive (University of Padova)*. https://doi.org/10.19241/lll.v20i43.784 <sub>[relevance 5/5]</sub>
- Riva, M., Pettenati, M., Martinelli, S., & Tancredi, A. (2026). Sinergie istituzionali per l’orientamento: il laboratorio di co-progettazione CRUI-INDIRE. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/616424 <sub>[relevance 5/5]</sub>
- Femminini, A., & Germani, S. (2026). Competenze trasversali e orientamento professionale: uno studio sull'efficacia dei percorsi di formazione tra scuola e lavoro a partire dall'analisi degli indicatori di qualita. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1764430 <sub>[relevance 5/5]</sub>
- Benvenuti, S., & Tofanini, R. (2020). Competenze trasversali e orientamento. Una nuova lettura delle Linee Guida MIUR (ai tempi del coronavirus). *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1105646 <sub>[relevance 5/5]</sub>
- Marcarini, M. F. R. L. (2022). Il progetto “Rompiscatole”. Gli studenti drop-out come progettisti per migliorare soft skills, creatività e STEAM. *IUL Research*. https://doi.org/10.57568/iulres.v3i6.345 <sub>[relevance 5/5]</sub>
- BIOLCATI, R., MANCINI, G., & TRUFFELLI, E. (2025). Studio 3: ricerca retrospettiva - Gli effetti a medio termine. *Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna)*. https://hdl.handle.net/11585/1028900 <sub>[relevance 5/5]</sub>
- R., S., & F., P. (2025). Il Progetto di Vita. Verso un paradigma integrato tra Universal Design for Transition e Life Designing. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://journals.francoangeli.it/index.php/ess/article/view/20910 <sub>[relevance 5/5]</sub>
- Hanushek, E. A., Schwerdt, G., Woessmann, L., & Zhang, L. (2016). General Education, Vocational Education, and Labor-Market Outcomes over the Lifecycle. *The Journal of Human Resources*. https://doi.org/10.3368/jhr.52.1.0415-7074r <sub>[relevance 4/5]</sub>
- Akkermans, J., & Tims, M. (2016). Crafting your Career: How Career Competencies Relate to Career Success via Job Crafting. *Applied Psychology*. https://doi.org/10.1111/apps.12082 <sub>[relevance 4/5]</sub>
- Jackson, D. (2016). Re-conceptualising graduate employability: the importance of pre-professional identity. *Higher Education Research & Development*. https://doi.org/10.1080/07294360.2016.1139551 <sub>[relevance 4/5]</sub>
- Jackson, D., & Bridgstock, R. (2020). What actually works to enhance graduate employability? The relative value of curricular, co-curricular, and extra-curricular learning and paid work. *Higher Education*. https://doi.org/10.1007/s10734-020-00570-x <sub>[relevance 4/5]</sub>
- Vos, A. D., Jacobs, S., & Verbruggen, M. (2021). Career transitions and employability. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103475 <sub>[relevance 4/5]</sub>
- Koçak, O., Ak, N., Erdem, S. S., Sinan, M., Younis, M. Z., & Erdoğan, A. (2021). The Role of Family Influence and Academic Satisfaction on Career Decision-Making Self-Efficacy and Happiness. *International Journal of Environmental Research and Public Health*. https://doi.org/10.3390/ijerph18115919 <sub>[relevance 4/5]</sub>
- Pajic, S., Ulceluşe, M., Kismihók, G., Mol, S. T., & Hartog, D. N. D. (2017). Antecedents of job search self-efficacy of Syrian refugees in Greece and the Netherlands. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2017.11.001 <sub>[relevance 4/5]</sub>
- Tavakoli, M., Faraji, A., Vrolijk, J., Molavi, M., Mol, S. T., & Kismihók, G. (2022). An AI-based open recommender system for personalized labor market driven education. *Advanced Engineering Informatics*. https://doi.org/10.1016/j.aei.2021.101508 <sub>[relevance 4/5]</sub>
- Gunawan, W., Creed, P. A., & Glendon, A. I. (2018). Development and Initial Validation of a Perceived Future Employability Scale for Young Adults. *Journal of Career Assessment*. https://doi.org/10.1177/1069072718788645 <sub>[relevance 4/5]</sub>
- Farnia, F., Nafukho, F. M., & Petrides, K. V. (2018). Predicting Career Decision-Making Difficulties: The Role of Trait Emotional Intelligence, Positive and Negative Emotions. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2018.01107 <sub>[relevance 4/5]</sub>
- Koyuncuoğlu, Ö. (2020). An Investigation of Academic Motivation and Career Decidedness among University Students. *International Journal of Research in Education and Science*. https://doi.org/10.46328/ijres.1694 <sub>[relevance 4/5]</sub>
- Simões, F., & Rio, N. B. D. (2020). How to increase rural NEETs professional involvement in agriculture? The roles of youth representations and vocational training packages improvement. *Journal of Rural Studies*. https://doi.org/10.1016/j.jrurstud.2020.02.007 <sub>[relevance 4/5]</sub>
- Horst, A. C. V. D., Klehe, U., & Heijden, B. I. J. M. V. D. (2016). Adapting to a looming career transition: How age and core individual differences interact. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2016.12.006 <sub>[relevance 4/5]</sub>
- Santisi, G., Magnano, P., Platania, S., & Ramaci, T. (2018). Psychological resources, satisfaction, and career identity in the work transition: an outlook on Sicilian college students. *Psychology Research and Behavior Management*. https://doi.org/10.2147/prbm.s164745 <sub>[relevance 4/5]</sub>
- Pignault, A., Rastoder, M., & Houssemand, C. (2023). The Relationship between Self-Esteem, Self-Efficacy, and Career Decision-Making Difficulties: Psychological Flourishing as a Mediator. *European Journal of Investigation in Health Psychology and Education*. https://doi.org/10.3390/ejihpe13090113 <sub>[relevance 4/5]</sub>
- Rafiana, N. N. (2023). Technopreneurship Strategy to Grow Entrepreneurship Career Options for Students in Higher Education. *ADI Journal on Recent Innovation (AJRI)*. https://doi.org/10.34306/ajri.v5i2.995 <sub>[relevance 4/5]</sub>
- Cerdà-Navarro, A., Negre, J. S., & Forgas, R. C. (2017). Recommendations for confronting vocational education dropout: a literature review. *Empirical research in vocational education and training*. https://doi.org/10.1186/s40461-017-0061-4 <sub>[relevance 4/5]</sub>
- Naziz, A. (2019). Collaboration for transition between TVET and university: a proposal. *International Journal of Sustainability in Higher Education*. https://doi.org/10.1108/ijshe-10-2018-0197 <sub>[relevance 4/5]</sub>
- Barone, C., Argentin, G., & Barbieri, G. (2017). Origini sociali, consiglio orientativo e iscrizione al liceo: un'analisi basata sui dati dell'Anagrafe Studenti. *HAL (Le Centre pour la Communication Scientifique Directe)*. https://doi.org/10.7389/86412 <sub>[relevance 4/5]</sub>
- D’Agostino, S., & Vaccaro, S. (2021). L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata. *Sinappsi*. https://doi.org/10.53223/sinappsi_2021-02-6 <sub>[relevance 4/5]</sub>
- Deluigi, R. (2021). Le officine progettuali S-POT: laboratori per il design di servizi socioeducativi. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2021oa12113 <sub>[relevance 4/5]</sub>
- Gobbo, G. D. (2020). Istruzione, formazione, lavoro: scenari complessi. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.550 <sub>[relevance 4/5]</sub>
- Scierri, I. D. M., Toti, G., & Trapani, G. (2019). Didattica attiva e orientamento narrativo: un approccio integrato per favorire autostima, autoefficacia e resilienza. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/9192 <sub>[relevance 4/5]</sub>
- Ladogana, M., Loiodice, I., Dato, D., & Colangelo, C. (2018). L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public engagement. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt000013 <sub>[relevance 4/5]</sub>
- Annovazzi, C., Camussi, E., Meneghetti, D., Stiozzi, S. U., & Zuccoli, F. (2018). Orientamento e peer tutoring. Un processo pedagogico innovativo per facilitare e accompagnare l'avvio del percorso universitario. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/211877 <sub>[relevance 4/5]</sub>
- Scierri, I. D. M., Bartolucci, M., & Batini, F. (2018). Il successo formativo per prevenire la dispersione: gli effetti di una didattica attiva sul potenziamento delle strategie di studio nella scuola secondaria di primo grado. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/7752 <sub>[relevance 4/5]</sub>
- Bertuletti, P. (2016). L’Apprendistato in Alto Adige. Presentazione e valutazione critica di un modello di successo. *Aisberg (University of Bergamo)*. http://hdl.handle.net/10446/184516 <sub>[relevance 4/5]</sub>
- Batini, F., & Carlo, M. E. D. (2016). Alternanza scuola-lavoro: storia, progettazione, orientamento, competenze. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1748680 <sub>[relevance 4/5]</sub>
- Salerni, A. (2016). Il tirocinio universitario come strumento orientativo/formativo. Il modello dei Corsi di laurea pedagogici della Sapienza (Università di Roma). *Revista Practicum*. https://doi.org/10.24310/revpracticumrep.v1i1.8258 <sub>[relevance 4/5]</sub>
- Ivaldi, S., Poy, S., & Scaratti, G. (2024). Setting e competenze di accompagnamento nell'esperienza del sistema duale: evidenze da un programma pilota. *RICERCHE DI PSICOLOGIA*. https://doi.org/10.3280/rip2023oa16122 <sub>[relevance 4/5]</sub>
- Massaro, S. (2015). Orientamento e formazione insegnanti. Un modello di formazione del tutor di tirocinio. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. http://hdl.handle.net/11586/278959 <sub>[relevance 4/5]</sub>
- Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712 <sub>[relevance 4/5]</sub>
- Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546 <sub>[relevance 4/5]</sub>
- Hinostroza Huacho, M. T. (2026). Desempeño docente tutor y actitudes hacia el estudio en estudiantes de nivel secundaria de Tápuc. *Llimpi*. https://doi.org/10.54943/lree.v6i1.818 <sub>[relevance 4/5]</sub>
- De Lima Dias, M. S., Costa, E. C. D., & da Silva Neto, P. M. (2025). VISITA TÉCNICA EXTENSIONISTA À USINA DE ITAIPU:  O PROJETO TUTOR E APRENDIZAGENS SOCIAIS TECHNICAL VISIT EXTENSIONIST AT THE ITAIPU PLANT: THE TUTOR PROJECT AND SOCIAL LEARNING VISITA TÉCNICA EXTENSIONISTA A LA PLANTA DE ITAIPU: EL PROYECTO TUTOR Y EL APRENDIZAJE SOCIAL. *Revista Extensão &amp; Sociedade*. https://doi.org/10.21680/2178-6054.2024v18n2id38138 <sub>[relevance 4/5]</sub>
- Ulivieri, S. (2015). Educazione, Formazione, Orientamento alla carriera o Consulenza Education, Training and Career Guidance or Counselling. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1010200 <sub>[relevance 4/5]</sub>
- d’ANIELLO, F., & Girotti, L. (2016). Metamorfosi del lavoro e funzione orientativa della scuola. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. http://hdl.handle.net/11393/234532 <sub>[relevance 4/5]</sub>
- Pagani, V., Rossi, M., Viscuso, G., Benvenuto, G., & Pastori, G. (2025). Rethinking PCTO with Student Voice: opportunities, challenges, and perspectives for combating school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17616 <sub>[relevance 4/5]</sub>
- Schachter, C. (2024). Chapter Intelligenza Artificiale in Higher Education: applicazioni, sfide e rischi. *Directory of Open access Books (OAPEN Foundation)*. https://directory.doabooks.org/handle/20.500.12854/149907 <sub>[relevance 4/5]</sub>
- Stanzione, I., Marini, M., Truffelli, E., & Nigris, E. (2025). PCTO quality indicators, student satisfaction, and school dropout: a study in three Italian regions. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17602 <sub>[relevance 4/5]</sub>
- Marcuccio, M., Zappoli, S., Boga, C., Melucci, D., & Strocchi, E. (2020). L’uso dei risultati del Questionario di Percezione delle Competenze Strategiche (QPCS) nell’ambito di un percorso di orientamento in ingresso con studenti universitari. L’esperienza del Piano Lauree Scientifiche (PLS) - Chimica dell’Università di Bologna. *Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna)*. http://hdl.handle.net/11585/795707 <sub>[relevance 4/5]</sub>
- Vignarelli, S. C. (2026). Nell’Universita un’esperienza di orientamento per pensare futuri possibili con studenti delle scuole superiori. *Archivio Istituzionale della Ricerca (Universita Degli Studi Di Milano)*. https://hdl.handle.net/2434/1240535 <sub>[relevance 4/5]</sub>
- Scalera, V., & Alivernini, F. (2010). La transizione alla scuola superiore: modello teorico, costruzione e validazione della Scala di Difficoltà di Transizione (SDIT). *Cineca Institutional Research Information System (Tor Vergata University)*. http://hdl.handle.net/2108/11120 <sub>[relevance 4/5]</sub>
- Piccone, F. (2024). I corsi in Dams per le competenze trasversali:empowerment, professioni, formazione del pubblico musicale. *Iris (Roma Tre University)*. https://hdl.handle.net/11590/546987 <sub>[relevance 4/5]</sub>
- Piccone, F. (2025). Il contributo dei PCTO alla formazione del pubblico musicale: ricerca musicologica, strategie didattiche. *Musica docta*. https://doi.org/10.60923/issn.2039-9715/23523 <sub>[relevance 4/5]</sub>
- Bramley, D. R. (2025). Innovating the learning offer to combat school dropout: the role of alternating experiences. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17499 <sub>[relevance 4/5]</sub>
- Ferrel, M., & Ryan, J. (2020). The Impact of COVID-19 on Medical Education. *Cureus*. https://doi.org/10.7759/cureus.7492 <sub>[relevance 3/5]</sub>
- Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090 <sub>[relevance 3/5]</sub>
- Stambulova, N., Ryba, T. V., & Henriksen, K. (2020). Career development and transitions of athletes: the International Society of Sport Psychology Position Stand Revisited. *International Journal of Sport and Exercise Psychology*. https://doi.org/10.1080/1612197x.2020.1737836 <sub>[relevance 3/5]</sub>
- Sithole, A., Chiyaka, E. T., McCarthy, P., Mupinga, D. M., Bucklein, B. K., & Kibirige, J. (2017). Student Attraction, Persistence and Retention in STEM Programs: Successes and Continuing Challenges. *Higher Education Studies*. https://doi.org/10.5539/hes.v7n1p46 <sub>[relevance 3/5]</sub>
- Damgaard, M. T., & Nielsen, H. S. (2018). Nudging in education. *Economics of Education Review*. https://doi.org/10.1016/j.econedurev.2018.03.008 <sub>[relevance 3/5]</sub>
- Akkermans, J., & Kubasch, S. (2017). #Trending topics in careers: a review and future research agenda. *Career Development International*. https://doi.org/10.1108/cdi-08-2017-0143 <sub>[relevance 3/5]</sub>
- Goulart, V. G., Liboni, L. B., & Cezarino, L. O. (2021). Balancing skills in the digital transformation era: The future of jobs and the role of higher education. *Industry and Higher Education*. https://doi.org/10.1177/09504222211029796 <sub>[relevance 3/5]</sub>
- Schippers, M. C., & Ziegler, N. (2019). Life Crafting as a Way to Find Purpose and Meaning in Life. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2019.02778 <sub>[relevance 3/5]</sub>
- Khaouja, I., Kassou, I., & Ghogho, M. (2021). A Survey on Skill Identification From Online Job Ads. *IEEE Access*. https://doi.org/10.1109/access.2021.3106120 <sub>[relevance 3/5]</sub>
- Mezhoudi, N., Alghamdi, R., Aljunaid, R., Krichna, G., & Düştegör, D. (2021). Employability prediction: a survey of current approaches, research challenges and applications. *Journal of Ambient Intelligence and Humanized Computing*. https://doi.org/10.1007/s12652-021-03276-9 <sub>[relevance 3/5]</sub>
- Dondofema, J., Mwenje, J., & Musemwa, L. (2020). The Industrial Attachment Programme - History, Benefits, Challenges and its Adoption in Zimbabwe: A Review. *Asian Journal of Education and Training*. https://doi.org/10.20448/journal.522.2020.63.412.420 <sub>[relevance 3/5]</sub>
- Li, K., Peng, M. Y., Du, Z., Li, J., Yen, K., & Tsao, Y. (2020). Do Specific Pedagogies and Problem-Based Teaching Improve Student Employability? A Cross-Sectional Survey of College Students. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2020.01099 <sub>[relevance 3/5]</sub>
- Zinn, B., Raisch, K. P., & Reimann, J. (2019). Analysing training needs of TVET teachers in South Africa: An empirical study. *International Journal for Research in Vocational Education and Training*. https://doi.org/10.13152/ijrvet.6.2.4 <sub>[relevance 3/5]</sub>
- Ghislieri, C. (2017). Verso la professione psicologica, tra confini incerti e trasformazioni possibili. *Institutional Research Information System University of Turin (University of Turin)*. https://doi.org/10.1421/88367 <sub>[relevance 3/5]</sub>
- Bevilacqua, A., & Filippone, A. (2023). SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MODEL OF INNOVATIVE AND ORIENTATIVE TEACHING IN A FIRST LEVEL SECONDARY SCHOOL. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00276 <sub>[relevance 3/5]</sub>
- Clerici, R., Re, L. D., Giraldo, A., Mega, C., & Visentin, E. (2012). Aspetti strategici, motivazionali ed emotivi e successo accademico. Progettazione e conduzione di un'indagine sugli studenti dell'Università di Padova [Technical Report Series, 1/2012]. *Padua@research (University of Padova)*. <sub>[relevance 3/5]</sub>
- Formenti, L. (2018). Esperti di incertezza: il tutor come connettore sistemico. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/189357 <sub>[relevance 3/5]</sub>
- Ambrosetti, A., Fenaroli, S., & Benini, S. (2022). Aspettative educative future degli allievi categorizzati con e senza bisogni educativi speciali: un’analisi comparativa includendo variabili individuali e contestuali. *Swiss Journal of Educational Research*. https://doi.org/10.24452/sjer.44.2.3 <sub>[relevance 3/5]</sub>
- Franceschetti, M., Giovannini, F., & Santanicchia, M. (2022). Continuità formativa e rispondenza ai fabbisogni di competenze nella filiera lunga IeFP-IFTS-ITS. *INAPP working paper*. https://doi.org/10.53223/inappwp_2022-91 <sub>[relevance 3/5]</sub>
- Beozzo, M., & Colombo, M. (2019). Nuovi paradigmi formativi per una nuova integrazione tra scuola e lavoro : sviluppare la cultura dell’apprendistato attraverso il seamless learning / New educational paradigms for a new integration between school and work : develop the apprenticeship’s culture through the seamless learning. *Publication Server of the Catholic University Eichstätt-Ingolstadt (Catholic University of Eichstätt-Ingolstadt)*. <sub>[relevance 3/5]</sub>
- Nirchi, S. (2025). Assessment and guidance: the central role of students. *Iris (Roma Tre University)*. https://doi.org/10.14668/qtimes_17433 <sub>[relevance 3/5]</sub>
- Ibarra Uribe, L. M., & Fonseca Bautista, C. D. (2026). Características, alcances y limitaciones de la acción tutorial en el bachillerato. El papel del docente – tutor. *LATAM Revista Latinoamericana de Ciencias Sociales y Humanidades*. https://doi.org/10.56712/latam.v7i1.5478 <sub>[relevance 3/5]</sub>
- Zanazzi, S. (2017). È arrivato il momento di imparare? Esperienze e narrazioni di lavoratori low skilled[Is it just time for learning? Experiences and narratives from low skilled workers]. *IRIS Research product catalog (Sapienza University of Rome)*. https://doi.org/10.19241/lll.v13i30.77 <sub>[relevance 3/5]</sub>
- Corradini, E. (2017). Percorsi formativi della Rete dei Musei Universitari Italiani per l'orientamento al metodo e alla cultura scientifica. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1155028 <sub>[relevance 3/5]</sub>
- Bonura, A. (2025). Universita e territorio: il Patto educativo di comunita come risposta sistemica alla crisi educativa. *Nova Science Publishers (Nova Science Publishers, Inc.)*. https://doi.org/10.7346/se-022025-10 <sub>[relevance 3/5]</sub>
- Melacarne, C., & Orefice, C. (2018). Soft skills e occupabilità giovanile. *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1059034 <sub>[relevance 3/5]</sub>
- Torre, E. M. T. (2013). Resilienza e bilancio di competenze per gli studenti universitari: sperimentazione nel corso di laurea in Scienze della formazione primaria e nel Master Esperto nei processi educativi in adolescenza. *Institutional Research Information System University of Turin (University of Turin)*. http://hdl.handle.net/2318/141433 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T7 — Sostenibilità (SDGs) ed economia verde (39)</summary>

- Jiang, Z., Wang, Y., Li, W., Peng, K. Z., & Wu, C. (2022). Career proactivity: A bibliometric literature review and a future research agenda. *Applied Psychology*. https://doi.org/10.1111/apps.12442 <sub>[relevance 5/5]</sub>
- Pavlova, M., Lee, J. C., & Maclean, R. (2017). Complexities of school to work transitions. *Educational Research for Policy and Practice*. https://doi.org/10.1007/s10671-017-9211-5 <sub>[relevance 5/5]</sub>
- Savickas, M. L., Nota, L., Rossier, J., Dauwalder, J., Duarte, E., Guichard, J., Soresi, S., Esbroeck, R. V., & Vianen, A. R. V. (2010). Life design: Un paradigma per la costruzione della vita professionale nel XXI secolo. *IRIS*. https://iris.unil.ch/handle/iris/191260 <sub>[relevance 5/5]</sub>
- Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530 <sub>[relevance 5/5]</sub>
- Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318 <sub>[relevance 5/5]</sub>
- Malavasi, P. (2023). Sistemi educativi, orientamento, lavoro. Nuove generazioni e ricerca pedagogica. *Studi sulla Formazione/Open Journal of Education*. https://doi.org/10.36253/ssf-14968 <sub>[relevance 5/5]</sub>
- Valencia Bolaños, M. (2016). Intersubjetividad orientativa nueva ética en que la acción individual y el compromiso personal no estén desvinculados de los intereses colectivos. *revistapuce*. https://doi.org/10.26807/revpuce.v0i102.6 <sub>[relevance 5/5]</sub>
- Milani, L., & Mosso, C. O. (2015). PhD program between vocational and lifelong guidance. Thoughts, paths and proposals for training/Dottorato tra orientamento e accompagnamento. Riflessioni, percorsi e proposte per la formazione. *Institutional Research Information System University of Turin (University of Turin)*. http://hdl.handle.net/2318/1526152 <sub>[relevance 5/5]</sub>
- Bentivogli, M. (2024). Orientare nelle transizioni le scuola-universita-lavoro promuovendo le character skills. *Virtual Community of Pathological Anatomy (University of Castilla La Mancha)*. https://hdl.handle.net/11311/1314586 <sub>[relevance 5/5]</sub>
- Santis, A. D. (2012). Orientamento universitario ed eLearning: il progetto E-start delle Facoltà di Agraria e Scienze della Formazione dell’Università degli Studi di Foggia. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1177683 <sub>[relevance 5/5]</sub>
- Riva, M., Pettenati, M., Martinelli, S., & Tancredi, A. (2026). Sinergie istituzionali per l’orientamento: il laboratorio di co-progettazione CRUI-INDIRE. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/616424 <sub>[relevance 5/5]</sub>
- Hanushek, E. A., Schwerdt, G., Woessmann, L., & Zhang, L. (2016). General Education, Vocational Education, and Labor-Market Outcomes over the Lifecycle. *The Journal of Human Resources*. https://doi.org/10.3368/jhr.52.1.0415-7074r <sub>[relevance 4/5]</sub>
- Vos, A. D., Jacobs, S., & Verbruggen, M. (2021). Career transitions and employability. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103475 <sub>[relevance 4/5]</sub>
- Fabio, A. D., & Bucci, O. (2016). Green Positive Guidance and Green Positive Life Counseling for Decent Work and Decent Lives: Some Empirical Results. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00261 <sub>[relevance 4/5]</sub>
- Simões, F., & Rio, N. B. D. (2020). How to increase rural NEETs professional involvement in agriculture? The roles of youth representations and vocational training packages improvement. *Journal of Rural Studies*. https://doi.org/10.1016/j.jrurstud.2020.02.007 <sub>[relevance 4/5]</sub>
- Horst, A. C. V. D., Klehe, U., & Heijden, B. I. J. M. V. D. (2016). Adapting to a looming career transition: How age and core individual differences interact. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2016.12.006 <sub>[relevance 4/5]</sub>
- Santisi, G., Magnano, P., Platania, S., & Ramaci, T. (2018). Psychological resources, satisfaction, and career identity in the work transition: an outlook on Sicilian college students. *Psychology Research and Behavior Management*. https://doi.org/10.2147/prbm.s164745 <sub>[relevance 4/5]</sub>
- Gobbo, G. D. (2020). Istruzione, formazione, lavoro: scenari complessi. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.550 <sub>[relevance 4/5]</sub>
- Bertuletti, P. (2016). L’Apprendistato in Alto Adige. Presentazione e valutazione critica di un modello di successo. *Aisberg (University of Bergamo)*. http://hdl.handle.net/10446/184516 <sub>[relevance 4/5]</sub>
- De Lima Dias, M. S., Costa, E. C. D., & da Silva Neto, P. M. (2025). VISITA TÉCNICA EXTENSIONISTA À USINA DE ITAIPU:  O PROJETO TUTOR E APRENDIZAGENS SOCIAIS TECHNICAL VISIT EXTENSIONIST AT THE ITAIPU PLANT: THE TUTOR PROJECT AND SOCIAL LEARNING VISITA TÉCNICA EXTENSIONISTA A LA PLANTA DE ITAIPU: EL PROYECTO TUTOR Y EL APRENDIZAJE SOCIAL. *Revista Extensão &amp; Sociedade*. https://doi.org/10.21680/2178-6054.2024v18n2id38138 <sub>[relevance 4/5]</sub>
- Ulivieri, S. (2015). Educazione, Formazione, Orientamento alla carriera o Consulenza Education, Training and Career Guidance or Counselling. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1010200 <sub>[relevance 4/5]</sub>
- d’ANIELLO, F., & Girotti, L. (2016). Metamorfosi del lavoro e funzione orientativa della scuola. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. http://hdl.handle.net/11393/234532 <sub>[relevance 4/5]</sub>
- Vignarelli, S. C. (2026). Nell’Universita un’esperienza di orientamento per pensare futuri possibili con studenti delle scuole superiori. *Archivio Istituzionale della Ricerca (Universita Degli Studi Di Milano)*. https://hdl.handle.net/2434/1240535 <sub>[relevance 4/5]</sub>
- Vos, A. D., Heijden, B. V. D., & Akkermans, J. (2018). Sustainable careers: Towards a conceptual model. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2018.06.011 <sub>[relevance 3/5]</sub>
- Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090 <sub>[relevance 3/5]</sub>
- Stambulova, N., Ryba, T. V., & Henriksen, K. (2020). Career development and transitions of athletes: the International Society of Sport Psychology Position Stand Revisited. *International Journal of Sport and Exercise Psychology*. https://doi.org/10.1080/1612197x.2020.1737836 <sub>[relevance 3/5]</sub>
- Sithole, A., Chiyaka, E. T., McCarthy, P., Mupinga, D. M., Bucklein, B. K., & Kibirige, J. (2017). Student Attraction, Persistence and Retention in STEM Programs: Successes and Continuing Challenges. *Higher Education Studies*. https://doi.org/10.5539/hes.v7n1p46 <sub>[relevance 3/5]</sub>
- Damgaard, M. T., & Nielsen, H. S. (2018). Nudging in education. *Economics of Education Review*. https://doi.org/10.1016/j.econedurev.2018.03.008 <sub>[relevance 3/5]</sub>
- Akkermans, J., & Kubasch, S. (2017). #Trending topics in careers: a review and future research agenda. *Career Development International*. https://doi.org/10.1108/cdi-08-2017-0143 <sub>[relevance 3/5]</sub>
- Goulart, V. G., Liboni, L. B., & Cezarino, L. O. (2021). Balancing skills in the digital transformation era: The future of jobs and the role of higher education. *Industry and Higher Education*. https://doi.org/10.1177/09504222211029796 <sub>[relevance 3/5]</sub>
- Donald, W. E., Heijden, B. V. D., & Baruch, Y. (2024). Introducing a sustainable career ecosystem: Theoretical perspectives, conceptualization, and future research agenda. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2024.103989 <sub>[relevance 3/5]</sub>
- Yuan, X., Yu, L., & Wu, H. (2021). Awareness of Sustainable Development Goals among Students from a Chinese Senior High School. *Education Sciences*. https://doi.org/10.3390/educsci11090458 <sub>[relevance 3/5]</sub>
- Mezhoudi, N., Alghamdi, R., Aljunaid, R., Krichna, G., & Düştegör, D. (2021). Employability prediction: a survey of current approaches, research challenges and applications. *Journal of Ambient Intelligence and Humanized Computing*. https://doi.org/10.1007/s12652-021-03276-9 <sub>[relevance 3/5]</sub>
- Alam, M. J., Ogawa, K., & Islam, S. R. B. (2022). Importance of Skills Development for Ensuring Graduates Employability: The Case of Bangladesh. *Social Sciences*. https://doi.org/10.3390/socsci11080360 <sub>[relevance 3/5]</sub>
- Albertz, A., & Pilz, M. (2025). Green Alignment, Green Vocational Education and Training, Green Skills and Related Subjects: A Literature Review on Actors, Contents and Regional Contexts. *International Journal of Training and Development*. https://doi.org/10.1111/ijtd.12359 <sub>[relevance 3/5]</sub>
- Franceschetti, M., Giovannini, F., & Santanicchia, M. (2022). Continuità formativa e rispondenza ai fabbisogni di competenze nella filiera lunga IeFP-IFTS-ITS. *INAPP working paper*. https://doi.org/10.53223/inappwp_2022-91 <sub>[relevance 3/5]</sub>
- Ferrario, G., & Pompigna, A. (2024). Innovazione delle competenze e sostenibilità ambientale nella formazione e nel ruolo professionale del tecnico diplomato in Costruzioni Ambiente e Territorio. https://doi.org/10.31219/osf.io/zmxsu <sub>[relevance 3/5]</sub>
- Corradini, E. (2017). Percorsi formativi della Rete dei Musei Universitari Italiani per l'orientamento al metodo e alla cultura scientifica. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1155028 <sub>[relevance 3/5]</sub>
- Bonura, A. (2025). Universita e territorio: il Patto educativo di comunita come risposta sistemica alla crisi educativa. *Nova Science Publishers (Nova Science Publishers, Inc.)*. https://doi.org/10.7346/se-022025-10 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T1 — IA nell'educazione e valutazione (29)</summary>

- Makarova, E., Aeschlimann, B., & Herzog, W. (2019). The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations. *Frontiers in Education*. https://doi.org/10.3389/feduc.2019.00060 <sub>[relevance 5/5]</sub>
- Guleria, P., & Sood, M. (2022). Explainable AI and machine learning: performance evaluation and explainability of classifiers on educational data mining inspired career counseling. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11221-2 <sub>[relevance 5/5]</sub>
- Daryanto, T., Ding, X., Wilhelm, L., Stil, S., Knutsen, K. M., & Rho, E. H. R. (2025). Conversate: Supporting Reflective Learning in Interview Practice Through Interactive Simulation and Dialogic Feedback. *Proceedings of the ACM on Human-Computer Interaction*. https://doi.org/10.1145/3701188 <sub>[relevance 5/5]</sub>
- Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805 <sub>[relevance 5/5]</sub>
- carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25 <sub>[relevance 5/5]</sub>
- Re, L. D., & Nigri, A. (2025). Strategie di valutazione per contrastare la dispersione universitaria attraverso l’empowerment e per progettare pratiche di orientamento educativo e professionale: un progetto prin delle università di padova e foggia. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2025.3.390 <sub>[relevance 5/5]</sub>
- Spurk, D., Hirschi, A., Wang, M., Valero, D. C., & Kauffeld, S. (2020). Latent profile analysis: A review and “how to” guide of its application within vocational behavior research. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103445 <sub>[relevance 4/5]</sub>
- Knekta, E., Runyon, C., & Eddy, S. L. (2019). One Size Doesn’t Fit All: Using Factor Analysis to Gather Validity Evidence When Using Surveys in Your Research. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.18-04-0064 <sub>[relevance 4/5]</sub>
- Jackson, D., & Bridgstock, R. (2020). What actually works to enhance graduate employability? The relative value of curricular, co-curricular, and extra-curricular learning and paid work. *Higher Education*. https://doi.org/10.1007/s10734-020-00570-x <sub>[relevance 4/5]</sub>
- Fabio, A. D., & Kenny, M. E. (2016). From Decent Work to Decent Lives: Positive Self and Relational Management (PS&amp;RM) in the Twenty-First Century. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00361 <sub>[relevance 4/5]</sub>
- Tavakoli, M., Faraji, A., Vrolijk, J., Molavi, M., Mol, S. T., & Kismihók, G. (2022). An AI-based open recommender system for personalized labor market driven education. *Advanced Engineering Informatics*. https://doi.org/10.1016/j.aei.2021.101508 <sub>[relevance 4/5]</sub>
- Fabio, A. D., & Bucci, O. (2016). Green Positive Guidance and Green Positive Life Counseling for Decent Work and Decent Lives: Some Empirical Results. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00261 <sub>[relevance 4/5]</sub>
- Ward, R., Crick, T., Davenport, J. H., Hanna, P. R., Hayes, A., Irons, A., Miller, K., Moller, F., Prickett, T., & Walters, J. (2023). Using Skills Profiling to Enable Badges and Micro-Credentials to be Incorporated into Higher Education Courses. *Journal of Interactive Media in Education*. https://doi.org/10.5334/jime.807 <sub>[relevance 4/5]</sub>
- Scierri, I. D. M., Bartolucci, M., & Batini, F. (2018). Il successo formativo per prevenire la dispersione: gli effetti di una didattica attiva sul potenziamento delle strategie di studio nella scuola secondaria di primo grado. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/7752 <sub>[relevance 4/5]</sub>
- Schachter, C. (2024). Chapter Intelligenza Artificiale in Higher Education: applicazioni, sfide e rischi. *Directory of Open access Books (OAPEN Foundation)*. https://directory.doabooks.org/handle/20.500.12854/149907 <sub>[relevance 4/5]</sub>
- Brougham, D., & Haar, J. (2017). Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Employees’ perceptions of our future workplace. *Journal of Management & Organization*. https://doi.org/10.1017/jmo.2016.55 <sub>[relevance 3/5]</sub>
- Estrada, M., Hernandez, P. R., & Schultz, P. W. (2018). A Longitudinal Study of How Quality Mentorship and Research Experience Integrate Underrepresented Minorities into STEM Careers. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.17-04-0066 <sub>[relevance 3/5]</sub>
- Morandini, S., Fraboni, F., Angelis, M. D., Puzzo, G., Giusino, D., & Pietrantoni, L. (2023). The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskilling in Organisations. *Informing Science The International Journal of an Emerging Transdiscipline*. https://doi.org/10.28945/5078 <sub>[relevance 3/5]</sub>
- Ertl, B., Luttenberger, S., & Paechter, M. (2017). The Impact of Gender Stereotypes on the Self-Concept of Female Students in STEM Subjects with an Under-Representation of Females. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2017.00703 <sub>[relevance 3/5]</sub>
- Donald, W. E., Heijden, B. V. D., & Baruch, Y. (2024). Introducing a sustainable career ecosystem: Theoretical perspectives, conceptualization, and future research agenda. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2024.103989 <sub>[relevance 3/5]</sub>
- Khaouja, I., Kassou, I., & Ghogho, M. (2021). A Survey on Skill Identification From Online Job Ads. *IEEE Access*. https://doi.org/10.1109/access.2021.3106120 <sub>[relevance 3/5]</sub>
- Faqihi, A., & Miah, S. J. (2023). Artificial Intelligence-Driven Talent Management System: Exploring the Risks and Options for Constructing a Theoretical Foundation. *Journal of risk and financial management*. https://doi.org/10.3390/jrfm16010031 <sub>[relevance 3/5]</sub>
- Kruskopf, S., Lobbas, C., Meinander, H., Söderling, K., Martikainen, M., & Lehner, O. M. (2020). Digital Accounting and the Human Factor: Theory and Practice. *ACRN Journal of Finance and Risk Perspectives*. https://doi.org/10.35944/jofrp.2020.9.1.006 <sub>[relevance 3/5]</sub>
- Li, K., Peng, M. Y., Du, Z., Li, J., Yen, K., & Tsao, Y. (2020). Do Specific Pedagogies and Problem-Based Teaching Improve Student Employability? A Cross-Sectional Survey of College Students. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2020.01099 <sub>[relevance 3/5]</sub>
- Peng, M. Y., Wang, L., Yue, X., Yan, X., & Feng, Y. (2021). A Study on the Influence of Multi-Teaching Strategy Intervention Program on College Students’ Absorptive Capacity and Employability. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2021.631958 <sub>[relevance 3/5]</sub>
- Bevilacqua, A., & Filippone, A. (2023). SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MODEL OF INNOVATIVE AND ORIENTATIVE TEACHING IN A FIRST LEVEL SECONDARY SCHOOL. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00276 <sub>[relevance 3/5]</sub>
- Bianchi, F., Romano, A., & Giampaolo, M. (2021). Genere e tecnologia: prospettive di significato e distorsioni di futuri educatori professionali socio-pedagogici. *Ocula*. https://doi.org/10.12977/ocula2021-6 <sub>[relevance 3/5]</sub>
- Nirchi, S. (2025). Assessment and guidance: the central role of students. *Iris (Roma Tre University)*. https://doi.org/10.14668/qtimes_17433 <sub>[relevance 3/5]</sub>
- Calle-Molina, M. A. (2026). La figura del tutor personalizado en educación superior a través de la inteligencia generativa. Una mirada desde el estudiante y el docente universitario. *KIRIA: Revista Científica Multidisciplinaria*. https://doi.org/10.53877/tt8r1m54 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T2 — Competenze trasversali (Soft Skills) (22)</summary>

- Makarova, E., Aeschlimann, B., & Herzog, W. (2019). The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations. *Frontiers in Education*. https://doi.org/10.3389/feduc.2019.00060 <sub>[relevance 5/5]</sub>
- Parmentier, M., Pirsoul, T., & Nils, F. (2019). Examining the impact of emotional intelligence on career adaptability: A two-wave cross-lagged study. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2019.05.052 <sub>[relevance 5/5]</sub>
- Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48 <sub>[relevance 5/5]</sub>
- Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033 <sub>[relevance 5/5]</sub>
- Carletti, C. (2023). Dall’acquisizione delle soft e life skills alla formazione del sé: l’implementazione di un approccio esperienziale attraverso i PCTO per la costruzione di un nuovo sguardo sul mondo. *IUL Research*. https://doi.org/10.57568/iulresearch.v4i8.492 <sub>[relevance 5/5]</sub>
- Femminini, A., & Germani, S. (2026). Competenze trasversali e orientamento professionale: uno studio sull'efficacia dei percorsi di formazione tra scuola e lavoro a partire dall'analisi degli indicatori di qualita. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1764430 <sub>[relevance 5/5]</sub>
- Benvenuti, S., & Tofanini, R. (2020). Competenze trasversali e orientamento. Una nuova lettura delle Linee Guida MIUR (ai tempi del coronavirus). *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1105646 <sub>[relevance 5/5]</sub>
- Marcarini, M. F. R. L. (2022). Il progetto “Rompiscatole”. Gli studenti drop-out come progettisti per migliorare soft skills, creatività e STEAM. *IUL Research*. https://doi.org/10.57568/iulres.v3i6.345 <sub>[relevance 5/5]</sub>
- Akkermans, J., & Tims, M. (2016). Crafting your Career: How Career Competencies Relate to Career Success via Job Crafting. *Applied Psychology*. https://doi.org/10.1111/apps.12082 <sub>[relevance 4/5]</sub>
- Fabio, A. D., & Kenny, M. E. (2016). From Decent Work to Decent Lives: Positive Self and Relational Management (PS&amp;RM) in the Twenty-First Century. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00361 <sub>[relevance 4/5]</sub>
- Gunawan, W., Creed, P. A., & Glendon, A. I. (2018). Development and Initial Validation of a Perceived Future Employability Scale for Young Adults. *Journal of Career Assessment*. https://doi.org/10.1177/1069072718788645 <sub>[relevance 4/5]</sub>
- Ward, R., Crick, T., Davenport, J. H., Hanna, P. R., Hayes, A., Irons, A., Miller, K., Moller, F., Prickett, T., & Walters, J. (2023). Using Skills Profiling to Enable Badges and Micro-Credentials to be Incorporated into Higher Education Courses. *Journal of Interactive Media in Education*. https://doi.org/10.5334/jime.807 <sub>[relevance 4/5]</sub>
- Marzana, D., Poy, S., Rosina, A., & Sironi, E. (2018). Alternanza scuola-lavoro e sviluppo delle soft skills: un'indagine sulle attese dei giovani. *PubliCatt (Università Cattolica del Sacro Cuore)*. https://doi.org/10.32076/ra10212 <sub>[relevance 4/5]</sub>
- Pagani, V., Rossi, M., Viscuso, G., Benvenuto, G., & Pastori, G. (2025). Rethinking PCTO with Student Voice: opportunities, challenges, and perspectives for combating school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17616 <sub>[relevance 4/5]</sub>
- Piccone, F. (2024). I corsi in Dams per le competenze trasversali:empowerment, professioni, formazione del pubblico musicale. *Iris (Roma Tre University)*. https://hdl.handle.net/11590/546987 <sub>[relevance 4/5]</sub>
- Brougham, D., & Haar, J. (2017). Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Employees’ perceptions of our future workplace. *Journal of Management & Organization*. https://doi.org/10.1017/jmo.2016.55 <sub>[relevance 3/5]</sub>
- Kruskopf, S., Lobbas, C., Meinander, H., Söderling, K., Martikainen, M., & Lehner, O. M. (2020). Digital Accounting and the Human Factor: Theory and Practice. *ACRN Journal of Finance and Risk Perspectives*. https://doi.org/10.35944/jofrp.2020.9.1.006 <sub>[relevance 3/5]</sub>
- Fraser, C., Duignan, G., Stewart, D., & Rodrigues, A. (2019). Overt and covert: Successful strategies for building employability skills of vocational education graduates. *Journal of Teaching and Learning for Graduate Employability*. https://doi.org/10.21153/jtlge2019vol10no1art782 <sub>[relevance 3/5]</sub>
- Alam, M. J., Ogawa, K., & Islam, S. R. B. (2022). Importance of Skills Development for Ensuring Graduates Employability: The Case of Bangladesh. *Social Sciences*. https://doi.org/10.3390/socsci11080360 <sub>[relevance 3/5]</sub>
- Peng, M. Y., Wang, L., Yue, X., Yan, X., & Feng, Y. (2021). A Study on the Influence of Multi-Teaching Strategy Intervention Program on College Students’ Absorptive Capacity and Employability. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2021.631958 <sub>[relevance 3/5]</sub>
- Melacarne, C., & Orefice, C. (2018). Soft skills e occupabilità giovanile. *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1059034 <sub>[relevance 3/5]</sub>
- Torre, E. M. T. (2013). Resilienza e bilancio di competenze per gli studenti universitari: sperimentazione nel corso di laurea in Scienze della formazione primaria e nel Master Esperto nei processi educativi in adolescenza. *Institutional Research Information System University of Turin (University of Turin)*. http://hdl.handle.net/2318/141433 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T4 — Alternanza Scuola-Lavoro (ASL) (21)</summary>

- Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48 <sub>[relevance 5/5]</sub>
- Filomena, I., Fausta, S., & Paola, A. (2025). Orientamento 4.0: L’Intelligenza artificiale per una transizione scuola–lavoro inclusiva. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://hdl.handle.net/11393/377590 <sub>[relevance 5/5]</sub>
- Sartori, F., Ress, A., & Buzzi, C. (2016). Ripensare all’alternanza: le valutazioni critiche dei neo-diplomati trentini nei confronti delle azioni proposte dalle scuole. *Institutional Research Information System (Università degli Studi di Trento)*. http://hdl.handle.net/11572/154660 <sub>[relevance 5/5]</sub>
- D'ALESSIO, F., Carlo, E. D., & Farina, M. L. (2026). Attività Nazionale PCTO 2024/2025. *Open MIND*. https://doi.org/10.20371/inaf/techrep/375 <sub>[relevance 5/5]</sub>
- Carletti, C. (2023). Dall’acquisizione delle soft e life skills alla formazione del sé: l’implementazione di un approccio esperienziale attraverso i PCTO per la costruzione di un nuovo sguardo sul mondo. *IUL Research*. https://doi.org/10.57568/iulresearch.v4i8.492 <sub>[relevance 5/5]</sub>
- Marcarini, M. F. R. L. (2022). Il progetto “Rompiscatole”. Gli studenti drop-out come progettisti per migliorare soft skills, creatività e STEAM. *IUL Research*. https://doi.org/10.57568/iulres.v3i6.345 <sub>[relevance 5/5]</sub>
- BIOLCATI, R., MANCINI, G., & TRUFFELLI, E. (2025). Studio 3: ricerca retrospettiva - Gli effetti a medio termine. *Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna)*. https://hdl.handle.net/11585/1028900 <sub>[relevance 5/5]</sub>
- Naziz, A. (2019). Collaboration for transition between TVET and university: a proposal. *International Journal of Sustainability in Higher Education*. https://doi.org/10.1108/ijshe-10-2018-0197 <sub>[relevance 4/5]</sub>
- Tino, C., & Fedeli, M. (2019). L’Alternanza Scuola-Lavoro: uno studio qualitativo. *Research Padua  Archive (University of Padua)*. https://doi.org/10.13128/formare-17177 <sub>[relevance 4/5]</sub>
- D’Agostino, S., & Vaccaro, S. (2021). L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata. *Sinappsi*. https://doi.org/10.53223/sinappsi_2021-02-6 <sub>[relevance 4/5]</sub>
- Ladogana, M., Loiodice, I., Dato, D., & Colangelo, C. (2018). L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public engagement. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt000013 <sub>[relevance 4/5]</sub>
- Batini, F., & Carlo, M. E. D. (2016). Alternanza scuola-lavoro: storia, progettazione, orientamento, competenze. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1748680 <sub>[relevance 4/5]</sub>
- Ivaldi, S., Poy, S., & Scaratti, G. (2024). Setting e competenze di accompagnamento nell'esperienza del sistema duale: evidenze da un programma pilota. *RICERCHE DI PSICOLOGIA*. https://doi.org/10.3280/rip2023oa16122 <sub>[relevance 4/5]</sub>
- Marzana, D., Poy, S., Rosina, A., & Sironi, E. (2018). Alternanza scuola-lavoro e sviluppo delle soft skills: un'indagine sulle attese dei giovani. *PubliCatt (Università Cattolica del Sacro Cuore)*. https://doi.org/10.32076/ra10212 <sub>[relevance 4/5]</sub>
- Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712 <sub>[relevance 4/5]</sub>
- Stanzione, I., Marini, M., Truffelli, E., & Nigris, E. (2025). PCTO quality indicators, student satisfaction, and school dropout: a study in three Italian regions. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17602 <sub>[relevance 4/5]</sub>
- Piccone, F. (2025). Il contributo dei PCTO alla formazione del pubblico musicale: ricerca musicologica, strategie didattiche. *Musica docta*. https://doi.org/10.60923/issn.2039-9715/23523 <sub>[relevance 4/5]</sub>
- Bramley, D. R. (2025). Innovating the learning offer to combat school dropout: the role of alternating experiences. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17499 <sub>[relevance 4/5]</sub>
- Dondofema, J., Mwenje, J., & Musemwa, L. (2020). The Industrial Attachment Programme - History, Benefits, Challenges and its Adoption in Zimbabwe: A Review. *Asian Journal of Education and Training*. https://doi.org/10.20448/journal.522.2020.63.412.420 <sub>[relevance 3/5]</sub>
- Beozzo, M., & Colombo, M. (2019). Nuovi paradigmi formativi per una nuova integrazione tra scuola e lavoro : sviluppare la cultura dell’apprendistato attraverso il seamless learning / New educational paradigms for a new integration between school and work : develop the apprenticeship’s culture through the seamless learning. *Publication Server of the Catholic University Eichstätt-Ingolstadt (Catholic University of Eichstätt-Ingolstadt)*. <sub>[relevance 3/5]</sub>
- Ferrario, G., & Pompigna, A. (2024). Innovazione delle competenze e sostenibilità ambientale nella formazione e nel ruolo professionale del tecnico diplomato in Costruzioni Ambiente e Territorio. https://doi.org/10.31219/osf.io/zmxsu <sub>[relevance 3/5]</sub>

</details>

<details><summary>T5 — Formazione docenti e tutoraggio (12)</summary>

- Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635 <sub>[relevance 5/5]</sub>
- Ricciardi, M. (2021). Per costruire competenze orientative: ambienti di apprendimento e professionalità docente. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.7346/-fei-xix-02-21_13 <sub>[relevance 5/5]</sub>
- Jackson, D. (2016). Re-conceptualising graduate employability: the importance of pre-professional identity. *Higher Education Research & Development*. https://doi.org/10.1080/07294360.2016.1139551 <sub>[relevance 4/5]</sub>
- Trentin, G. (2019). Mappe concettuali, flussi di conoscenza e sviluppo professionale continuo. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.13128/formare-16990 <sub>[relevance 4/5]</sub>
- Massaro, S. (2015). Orientamento e formazione insegnanti. Un modello di formazione del tutor di tirocinio. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. http://hdl.handle.net/11586/278959 <sub>[relevance 4/5]</sub>
- Hinostroza Huacho, M. T. (2026). Desempeño docente tutor y actitudes hacia el estudio en estudiantes de nivel secundaria de Tápuc. *Llimpi*. https://doi.org/10.54943/lree.v6i1.818 <sub>[relevance 4/5]</sub>
- Estrada, M., Hernandez, P. R., & Schultz, P. W. (2018). A Longitudinal Study of How Quality Mentorship and Research Experience Integrate Underrepresented Minorities into STEM Careers. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.17-04-0066 <sub>[relevance 3/5]</sub>
- Fraser, C., Duignan, G., Stewart, D., & Rodrigues, A. (2019). Overt and covert: Successful strategies for building employability skills of vocational education graduates. *Journal of Teaching and Learning for Graduate Employability*. https://doi.org/10.21153/jtlge2019vol10no1art782 <sub>[relevance 3/5]</sub>
- Zinn, B., Raisch, K. P., & Reimann, J. (2019). Analysing training needs of TVET teachers in South Africa: An empirical study. *International Journal for Research in Vocational Education and Training*. https://doi.org/10.13152/ijrvet.6.2.4 <sub>[relevance 3/5]</sub>
- Formenti, L. (2018). Esperti di incertezza: il tutor come connettore sistemico. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/189357 <sub>[relevance 3/5]</sub>
- Ibarra Uribe, L. M., & Fonseca Bautista, C. D. (2026). Características, alcances y limitaciones de la acción tutorial en el bachillerato. El papel del docente – tutor. *LATAM Revista Latinoamericana de Ciencias Sociales y Humanidades*. https://doi.org/10.56712/latam.v7i1.5478 <sub>[relevance 3/5]</sub>
- Calle-Molina, M. A. (2026). La figura del tutor personalizado en educación superior a través de la inteligencia generativa. Una mirada desde el estudiante y el docente universitario. *KIRIA: Revista Científica Multidisciplinaria*. https://doi.org/10.53877/tt8r1m54 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T6 — Inclusione e disabilità (4)</summary>

- Mura, A., Tatulli, I., & Agrillo, F. (2021). Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione. *UNICA IRIS Institutional Research Information System (University of Cagliari)*. https://doi.org/10.14605/iss2022109 <sub>[relevance 5/5]</sub>
- Kochanowicz, A. M. (2025). Review of: Ilaria Tatulli. Ragazze e donne con disabilità: Percorsi storico-culturali, narrazioni e orientamento formativo [Girls and Women with Disabilities: Historical-Cultural Pathways, Narratives, and Formative Orientation]. Milano: FrancoAngeli, 2023. 179 pp. *INSTED: Interdisciplinary Studies in Education &amp; Society*. https://doi.org/10.34862/tce.2025.2.6 <sub>[relevance 5/5]</sub>
- R., S., & F., P. (2025). Il Progetto di Vita. Verso un paradigma integrato tra Universal Design for Transition e Life Designing. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://journals.francoangeli.it/index.php/ess/article/view/20910 <sub>[relevance 5/5]</sub>
- Ambrosetti, A., Fenaroli, S., & Benini, S. (2022). Aspettative educative future degli allievi categorizzati con e senza bisogni educativi speciali: un’analisi comparativa includendo variabili individuali e contestuali. *Swiss Journal of Educational Research*. https://doi.org/10.24452/sjer.44.2.3 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T10 — Imprenditorialità educativa (3)</summary>

- Bucci, O. (2017). Intrapreneurial Self-Capital per il XXI secolo: nuove prospettive di ricerca e intervento. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1080559 <sub>[relevance 5/5]</sub>
- Rafiana, N. N. (2023). Technopreneurship Strategy to Grow Entrepreneurship Career Options for Students in Higher Education. *ADI Journal on Recent Innovation (AJRI)*. https://doi.org/10.34306/ajri.v5i2.995 <sub>[relevance 4/5]</sub>
- Gorgievski, M. J., Stephan, U., Łaguna, M., & Moriano, J. A. (2017). Predicting Entrepreneurial Career Intentions. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714541 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T8 — Educazione interculturale e migrazioni (2)</summary>

- Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894 <sub>[relevance 5/5]</sub>
- Bianchi, F., Romano, A., & Giampaolo, M. (2021). Genere e tecnologia: prospettive di significato e distorsioni di futuri educatori professionali socio-pedagogici. *Ocula*. https://doi.org/10.12977/ocula2021-6 <sub>[relevance 3/5]</sub>

</details>

## Bibliografia in stile APA (relevance >= 3)

Ordine alfabetico per primo autore. I riferimenti sono costruiti dai metadati restituiti dai motori: **volume, fascicolo e pagine non sono disponibili** e vanno completati a mano prima della citazione in un testo pubblicato.

- Akkermans, J., & Kubasch, S. (2017). #Trending topics in careers: a review and future research agenda. *Career Development International*. https://doi.org/10.1108/cdi-08-2017-0143
- Akkermans, J., & Tims, M. (2016). Crafting your Career: How Career Competencies Relate to Career Success via Job Crafting. *Applied Psychology*. https://doi.org/10.1111/apps.12082
- Alam, M. J., Ogawa, K., & Islam, S. R. B. (2022). Importance of Skills Development for Ensuring Graduates Employability: The Case of Bangladesh. *Social Sciences*. https://doi.org/10.3390/socsci11080360
- Albertz, A., & Pilz, M. (2025). Green Alignment, Green Vocational Education and Training, Green Skills and Related Subjects: A Literature Review on Actors, Contents and Regional Contexts. *International Journal of Training and Development*. https://doi.org/10.1111/ijtd.12359
- Ambrosetti, A., Fenaroli, S., & Benini, S. (2022). Aspettative educative future degli allievi categorizzati con e senza bisogni educativi speciali: un’analisi comparativa includendo variabili individuali e contestuali. *Swiss Journal of Educational Research*. https://doi.org/10.24452/sjer.44.2.3
- Annovazzi, C., Camussi, E., Meneghetti, D., Stiozzi, S. U., & Zuccoli, F. (2018). Orientamento e peer tutoring. Un processo pedagogico innovativo per facilitare e accompagnare l'avvio del percorso universitario. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/211877
- Atitsogbe, K. A., Moumoula, I. A., Rochat, S., Antonietti, J., & Rossier, J. (2018). Vocational interests and career indecision in Switzerland and Burkina Faso: Cross-cultural similarities and differences. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2018.04.002
- Barone, C., Argentin, G., & Barbieri, G. (2017). Origini sociali, consiglio orientativo e iscrizione al liceo: un'analisi basata sui dati dell'Anagrafe Studenti. *HAL (Le Centre pour la Communication Scientifique Directe)*. https://doi.org/10.7389/86412
- Batini, F., & Carlo, M. E. D. (2016). Alternanza scuola-lavoro: storia, progettazione, orientamento, competenze. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1748680
- Bentivogli, M. (2024). Orientare nelle transizioni le scuola-universita-lavoro promuovendo le character skills. *Virtual Community of Pathological Anatomy (University of Castilla La Mancha)*. https://hdl.handle.net/11311/1314586
- Benvenuti, S., & Tofanini, R. (2020). Competenze trasversali e orientamento. Una nuova lettura delle Linee Guida MIUR (ai tempi del coronavirus). *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1105646
- Beozzo, M., & Colombo, M. (2019). Nuovi paradigmi formativi per una nuova integrazione tra scuola e lavoro : sviluppare la cultura dell’apprendistato attraverso il seamless learning / New educational paradigms for a new integration between school and work : develop the apprenticeship’s culture through the seamless learning. *Publication Server of the Catholic University Eichstätt-Ingolstadt (Catholic University of Eichstätt-Ingolstadt)*.
- Bertuletti, P. (2016). L’Apprendistato in Alto Adige. Presentazione e valutazione critica di un modello di successo. *Aisberg (University of Bergamo)*. http://hdl.handle.net/10446/184516
- Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712
- Bevilacqua, A., & Filippone, A. (2023). SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MODEL OF INNOVATIVE AND ORIENTATIVE TEACHING IN A FIRST LEVEL SECONDARY SCHOOL. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00276
- Bianchi, F., Romano, A., & Giampaolo, M. (2021). Genere e tecnologia: prospettive di significato e distorsioni di futuri educatori professionali socio-pedagogici. *Ocula*. https://doi.org/10.12977/ocula2021-6
- BIOLCATI, R., MANCINI, G., & TRUFFELLI, E. (2025). Studio 3: ricerca retrospettiva - Gli effetti a medio termine. *Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna)*. https://hdl.handle.net/11585/1028900
- Boerchi, D., Benini, S., & Tacconi, S. (2024). Professione orientatore: analisi comparativa tra Italia e altre nazioni europee. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2024.2.303
- Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530
- Bonura, A. (2025). Universita e territorio: il Patto educativo di comunita come risposta sistemica alla crisi educativa. *Nova Science Publishers (Nova Science Publishers, Inc.)*. https://doi.org/10.7346/se-022025-10
- Bramley, D. R. (2025). Innovating the learning offer to combat school dropout: the role of alternating experiences. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17499
- Brougham, D., & Haar, J. (2017). Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Employees’ perceptions of our future workplace. *Journal of Management & Organization*. https://doi.org/10.1017/jmo.2016.55
- Bucci, O. (2017). Intrapreneurial Self-Capital per il XXI secolo: nuove prospettive di ricerca e intervento. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1080559
- Calle-Molina, M. A. (2026). La figura del tutor personalizado en educación superior a través de la inteligencia generativa. Una mirada desde el estudiante y el docente universitario. *KIRIA: Revista Científica Multidisciplinaria*. https://doi.org/10.53877/tt8r1m54
- Camardella, D., Manuti, A., Giancaspro, M. L., & María, L. (2017). Verso un modello psicologico di career management nella condizione “Not in Employment, nor in Education or Training”: uno studio esplorativo sui NEET. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. https://doi.org/10.14605/cs1011706
- Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894
- Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635
- Carletti, C. (2023). Dall’acquisizione delle soft e life skills alla formazione del sé: l’implementazione di un approccio esperienziale attraverso i PCTO per la costruzione di un nuovo sguardo sul mondo. *IUL Research*. https://doi.org/10.57568/iulresearch.v4i8.492
- carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25
- Casaschi, C. M. T. (2015). Orientare e orientarsi. Dispositivi ed esperienze per l’educazione alla scelta in ambito scolastico. *Aisberg (University of Bergamo)*. http://hdl.handle.net/10446/121320
- Cerdà-Navarro, A., Negre, J. S., & Forgas, R. C. (2017). Recommendations for confronting vocational education dropout: a literature review. *Empirical research in vocational education and training*. https://doi.org/10.1186/s40461-017-0061-4
- Chianese, G. (2018). Servizi di tutoring e orientamento all’università: uno sguardo all’Europa. *ArTS Archivio della ricerca di Trieste (University of Trieste https://www.units.it/)*. https://ojs.pensamultimedia.it/index.php/studium/issue/view/171
- Clerici, R., Re, L. D., Giraldo, A., Mega, C., & Visentin, E. (2012). Aspetti strategici, motivazionali ed emotivi e successo accademico. Progettazione e conduzione di un'indagine sugli studenti dell'Università di Padova [Technical Report Series, 1/2012]. *Padua@research (University of Padova)*.
- Corradini, E. (2017). Percorsi formativi della Rete dei Musei Universitari Italiani per l'orientamento al metodo e alla cultura scientifica. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1155028
- Curatolo, P. R. A. (2014). L'orientamento, il tutorato e l'empowerment in presenza e a distanza nella transiziones all'università: esperienze italiane e spagnole a confronto. *Tesis Doctorals en Xarxa (Consorci de Serveis Universitaris de Catalunya)*. http://hdl.handle.net/10481/31342
- D'ALESSIO, F., Carlo, E. D., & Farina, M. L. (2026). Attività Nazionale PCTO 2024/2025. *Open MIND*. https://doi.org/10.20371/inaf/techrep/375
- Damgaard, M. T., & Nielsen, H. S. (2018). Nudging in education. *Economics of Education Review*. https://doi.org/10.1016/j.econedurev.2018.03.008
- Daryanto, T., Ding, X., Wilhelm, L., Stil, S., Knutsen, K. M., & Rho, E. H. R. (2025). Conversate: Supporting Reflective Learning in Interview Practice Through Interactive Simulation and Dialogic Feedback. *Proceedings of the ACM on Human-Computer Interaction*. https://doi.org/10.1145/3701188
- De Lima Dias, M. S., Costa, E. C. D., & da Silva Neto, P. M. (2025). VISITA TÉCNICA EXTENSIONISTA À USINA DE ITAIPU:  O PROJETO TUTOR E APRENDIZAGENS SOCIAIS TECHNICAL VISIT EXTENSIONIST AT THE ITAIPU PLANT: THE TUTOR PROJECT AND SOCIAL LEARNING VISITA TÉCNICA EXTENSIONISTA A LA PLANTA DE ITAIPU: EL PROYECTO TUTOR Y EL APRENDIZAJE SOCIAL. *Revista Extensão &amp; Sociedade*. https://doi.org/10.21680/2178-6054.2024v18n2id38138
- Deluigi, R. (2021). Le officine progettuali S-POT: laboratori per il design di servizi socioeducativi. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2021oa12113
- Donald, W. E., Heijden, B. V. D., & Baruch, Y. (2024). Introducing a sustainable career ecosystem: Theoretical perspectives, conceptualization, and future research agenda. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2024.103989
- Dondofema, J., Mwenje, J., & Musemwa, L. (2020). The Industrial Attachment Programme - History, Benefits, Challenges and its Adoption in Zimbabwe: A Review. *Asian Journal of Education and Training*. https://doi.org/10.20448/journal.522.2020.63.412.420
- D’Agostino, S., & Vaccaro, S. (2021). L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata. *Sinappsi*. https://doi.org/10.53223/sinappsi_2021-02-6
- d’ANIELLO, F., & Girotti, L. (2016). Metamorfosi del lavoro e funzione orientativa della scuola. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. http://hdl.handle.net/11393/234532
- Ebenehi, A. S., Rashid, A. M., & Bakar, A. R. (2016). Predictors of Career Adaptability Skill among Higher Education Students in Nigeria. *International Journal for Research in Vocational Education and Training*. https://doi.org/10.13152/ijrvet.3.3.3
- Ertl, B., Luttenberger, S., & Paechter, M. (2017). The Impact of Gender Stereotypes on the Self-Concept of Female Students in STEM Subjects with an Under-Representation of Females. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2017.00703
- Estrada, M., Hernandez, P. R., & Schultz, P. W. (2018). A Longitudinal Study of How Quality Mentorship and Research Experience Integrate Underrepresented Minorities into STEM Careers. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.17-04-0066
- Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484
- Fabio, A. D., & Bucci, O. (2016). Green Positive Guidance and Green Positive Life Counseling for Decent Work and Decent Lives: Some Empirical Results. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00261
- Fabio, A. D., & Kenny, M. E. (2016). From Decent Work to Decent Lives: Positive Self and Relational Management (PS&amp;RM) in the Twenty-First Century. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00361
- Fagioli, S. (2019). Orientamento universitario in itinere: principali modalità e strumenti. *ECPS, Journal of educational cultural and psychological studies, The series*. https://doi.org/10.7359/892-2019-fagi
- Faqihi, A., & Miah, S. J. (2023). Artificial Intelligence-Driven Talent Management System: Exploring the Risks and Options for Constructing a Theoretical Foundation. *Journal of risk and financial management*. https://doi.org/10.3390/jrfm16010031
- Farnia, F., Nafukho, F. M., & Petrides, K. V. (2018). Predicting Career Decision-Making Difficulties: The Role of Trait Emotional Intelligence, Positive and Negative Emotions. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2018.01107
- Federighi, P., Gobbo, G. D., & Frison, D. (2021). Un dispositivo di self-directed guidance per orientare alle professioni educative. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11488
- Femminini, A., & Germani, S. (2026). Competenze trasversali e orientamento professionale: uno studio sull'efficacia dei percorsi di formazione tra scuola e lavoro a partire dall'analisi degli indicatori di qualita. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1764430
- Ferrario, G., & Pompigna, A. (2024). Innovazione delle competenze e sostenibilità ambientale nella formazione e nel ruolo professionale del tecnico diplomato in Costruzioni Ambiente e Territorio. https://doi.org/10.31219/osf.io/zmxsu
- Ferraro, S. (2025). Recensione del libro "Orientamento educativo e professionale" Review of the book "Orientamento educativo e professionale". *Community Notebook. People, Education and Welfare in the Society 5.0*. https://doi.org/10.61007/qdc.2025.3.393
- Ferrel, M., & Ryan, J. (2020). The Impact of COVID-19 on Medical Education. *Cureus*. https://doi.org/10.7759/cureus.7492
- Filomena, I., Fausta, S., & Paola, A. (2025). Orientamento 4.0: L’Intelligenza artificiale per una transizione scuola–lavoro inclusiva. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://hdl.handle.net/11393/377590
- Fontana, M. (2018). Educare alla scelta della scuola secondaria di secondo grado e orientare per preparare al futuro. *International Journal of Developmental and Educational Psychology Revista INFAD de psicología*. https://doi.org/10.17060/ijodaep.2018.n1.v1.1182
- Formenti, L. (2018). Esperti di incertezza: il tutor come connettore sistemico. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/189357
- Franceschetti, M., Giovannini, F., & Santanicchia, M. (2022). Continuità formativa e rispondenza ai fabbisogni di competenze nella filiera lunga IeFP-IFTS-ITS. *INAPP working paper*. https://doi.org/10.53223/inappwp_2022-91
- Fraser, C., Duignan, G., Stewart, D., & Rodrigues, A. (2019). Overt and covert: Successful strategies for building employability skills of vocational education graduates. *Journal of Teaching and Learning for Graduate Employability*. https://doi.org/10.21153/jtlge2019vol10no1art782
- Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48
- Ghislieri, C. (2017). Verso la professione psicologica, tra confini incerti e trasformazioni possibili. *Institutional Research Information System University of Turin (University of Turin)*. https://doi.org/10.1421/88367
- Gobbo, G. D. (2020). Istruzione, formazione, lavoro: scenari complessi. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.550
- Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805
- Gorgievski, M. J., Stephan, U., Łaguna, M., & Moriano, J. A. (2017). Predicting Entrepreneurial Career Intentions. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714541
- Goulart, V. G., Liboni, L. B., & Cezarino, L. O. (2021). Balancing skills in the digital transformation era: The future of jobs and the role of higher education. *Industry and Higher Education*. https://doi.org/10.1177/09504222211029796
- Guleria, P., & Sood, M. (2022). Explainable AI and machine learning: performance evaluation and explainability of classifiers on educational data mining inspired career counseling. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11221-2
- Gunawan, W., Creed, P. A., & Glendon, A. I. (2018). Development and Initial Validation of a Perceived Future Employability Scale for Young Adults. *Journal of Career Assessment*. https://doi.org/10.1177/1069072718788645
- Hanushek, E. A., Schwerdt, G., Woessmann, L., & Zhang, L. (2016). General Education, Vocational Education, and Labor-Market Outcomes over the Lifecycle. *The Journal of Human Resources*. https://doi.org/10.3368/jhr.52.1.0415-7074r
- Hinostroza Huacho, M. T. (2026). Desempeño docente tutor y actitudes hacia el estudio en estudiantes de nivel secundaria de Tápuc. *Llimpi*. https://doi.org/10.54943/lree.v6i1.818
- Horst, A. C. V. D., Klehe, U., & Heijden, B. I. J. M. V. D. (2016). Adapting to a looming career transition: How age and core individual differences interact. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2016.12.006
- Humayon, A. A., Raza, S., Khan, R. A., & Ansari, N. U. A. (2018). Effect of Family Influence, Personal Interest and Economic Considerations on Career Choice amongst Undergraduate Students in Higher Educational Institutions of Vehari, Pakistan. *International Journal of Organizational Leadership*. https://doi.org/10.33844/ijol.2018.60333
- Ibarra Uribe, L. M., & Fonseca Bautista, C. D. (2026). Características, alcances y limitaciones de la acción tutorial en el bachillerato. El papel del docente – tutor. *LATAM Revista Latinoamericana de Ciencias Sociales y Humanidades*. https://doi.org/10.56712/latam.v7i1.5478
- Ivaldi, S., Poy, S., & Scaratti, G. (2024). Setting e competenze di accompagnamento nell'esperienza del sistema duale: evidenze da un programma pilota. *RICERCHE DI PSICOLOGIA*. https://doi.org/10.3280/rip2023oa16122
- Jackson, D. (2016). Re-conceptualising graduate employability: the importance of pre-professional identity. *Higher Education Research & Development*. https://doi.org/10.1080/07294360.2016.1139551
- Jackson, D., & Bridgstock, R. (2020). What actually works to enhance graduate employability? The relative value of curricular, co-curricular, and extra-curricular learning and paid work. *Higher Education*. https://doi.org/10.1007/s10734-020-00570-x
- Jiang, Z., Wang, Y., Li, W., Peng, K. Z., & Wu, C. (2022). Career proactivity: A bibliometric literature review and a future research agenda. *Applied Psychology*. https://doi.org/10.1111/apps.12442
- Khaouja, I., Kassou, I., & Ghogho, M. (2021). A Survey on Skill Identification From Online Job Ads. *IEEE Access*. https://doi.org/10.1109/access.2021.3106120
- Knekta, E., Runyon, C., & Eddy, S. L. (2019). One Size Doesn’t Fit All: Using Factor Analysis to Gather Validity Evidence When Using Surveys in Your Research. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.18-04-0064
- Kochanowicz, A. M. (2025). Review of: Ilaria Tatulli. Ragazze e donne con disabilità: Percorsi storico-culturali, narrazioni e orientamento formativo [Girls and Women with Disabilities: Historical-Cultural Pathways, Narratives, and Formative Orientation]. Milano: FrancoAngeli, 2023. 179 pp. *INSTED: Interdisciplinary Studies in Education &amp; Society*. https://doi.org/10.34862/tce.2025.2.6
- Koyuncuoğlu, Ö. (2020). An Investigation of Academic Motivation and Career Decidedness among University Students. *International Journal of Research in Education and Science*. https://doi.org/10.46328/ijres.1694
- Koçak, O., Ak, N., Erdem, S. S., Sinan, M., Younis, M. Z., & Erdoğan, A. (2021). The Role of Family Influence and Academic Satisfaction on Career Decision-Making Self-Efficacy and Happiness. *International Journal of Environmental Research and Public Health*. https://doi.org/10.3390/ijerph18115919
- Kruskopf, S., Lobbas, C., Meinander, H., Söderling, K., Martikainen, M., & Lehner, O. M. (2020). Digital Accounting and the Human Factor: Theory and Practice. *ACRN Journal of Finance and Risk Perspectives*. https://doi.org/10.35944/jofrp.2020.9.1.006
- Ladogana, M., Loiodice, I., Dato, D., & Colangelo, C. (2018). L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public engagement. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt000013
- Lam, M. C., & Santos, A. (2017). The Impact of a College Career Intervention Program on Career Decision Self-Efficacy, Career Indecision, and Decision-Making Difficulties. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714539
- Levin, N., Braunstein‐Bercovitz, H., Lipshits‐Braziler, Y., Gati, I., & Rossier, J. (2019). Testing the structure of the Career Decision-Making Difficulties Questionnaire across country, gender, age, and decision status. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2019.103365
- Li, K., Peng, M. Y., Du, Z., Li, J., Yen, K., & Tsao, Y. (2020). Do Specific Pedagogies and Problem-Based Teaching Improve Student Employability? A Cross-Sectional Survey of College Students. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2020.01099
- M., B. M., M., S., & E., Z. (2023). Il dis-orientamento come navigazione nell’incertezza:una ricerca con adolescenti in comunita di indaginefilosofica. *Padua Research Archive (University of Padova)*. https://doi.org/10.19241/lll.v20i43.784
- Makarova, E., Aeschlimann, B., & Herzog, W. (2019). The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations. *Frontiers in Education*. https://doi.org/10.3389/feduc.2019.00060
- Malavasi, P. (2023). Sistemi educativi, orientamento, lavoro. Nuove generazioni e ricerca pedagogica. *Studi sulla Formazione/Open Journal of Education*. https://doi.org/10.36253/ssf-14968
- Marcarini, M. F. R. L. (2012). Orientamento: a ciascuno la sua strada. Evoluzione delle teorie e riflessioni educative. *Aisberg (University of Bergamo)*. http://hdl.handle.net/10446/27024
- Marcarini, M. F. R. L. (2022). Il progetto “Rompiscatole”. Gli studenti drop-out come progettisti per migliorare soft skills, creatività e STEAM. *IUL Research*. https://doi.org/10.57568/iulres.v3i6.345
- Marcuccio, M., Zappoli, S., Boga, C., Melucci, D., & Strocchi, E. (2020). L’uso dei risultati del Questionario di Percezione delle Competenze Strategiche (QPCS) nell’ambito di un percorso di orientamento in ingresso con studenti universitari. L’esperienza del Piano Lauree Scientifiche (PLS) - Chimica dell’Università di Bologna. *Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna)*. http://hdl.handle.net/11585/795707
- Marzana, D., Poy, S., Rosina, A., & Sironi, E. (2018). Alternanza scuola-lavoro e sviluppo delle soft skills: un'indagine sulle attese dei giovani. *PubliCatt (Università Cattolica del Sacro Cuore)*. https://doi.org/10.32076/ra10212
- Massaro, S. (2015). Orientamento e formazione insegnanti. Un modello di formazione del tutor di tirocinio. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. http://hdl.handle.net/11586/278959
- Melacarne, C., & Orefice, C. (2018). Soft skills e occupabilità giovanile. *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1059034
- Mezhoudi, N., Alghamdi, R., Aljunaid, R., Krichna, G., & Düştegör, D. (2021). Employability prediction: a survey of current approaches, research challenges and applications. *Journal of Ambient Intelligence and Humanized Computing*. https://doi.org/10.1007/s12652-021-03276-9
- Milani, L., & Mosso, C. O. (2015). PhD program between vocational and lifelong guidance. Thoughts, paths and proposals for training/Dottorato tra orientamento e accompagnamento. Riflessioni, percorsi e proposte per la formazione. *Institutional Research Information System University of Turin (University of Turin)*. http://hdl.handle.net/2318/1526152
- Morandini, S., Fraboni, F., Angelis, M. D., Puzzo, G., Giusino, D., & Pietrantoni, L. (2023). The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskilling in Organisations. *Informing Science The International Journal of an Emerging Transdiscipline*. https://doi.org/10.28945/5078
- Mura, A., Tatulli, I., & Agrillo, F. (2021). Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione. *UNICA IRIS Institutional Research Information System (University of Cagliari)*. https://doi.org/10.14605/iss2022109
- Naziz, A. (2019). Collaboration for transition between TVET and university: a proposal. *International Journal of Sustainability in Higher Education*. https://doi.org/10.1108/ijshe-10-2018-0197
- Nirchi, S. (2025). Assessment and guidance: the central role of students. *Iris (Roma Tre University)*. https://doi.org/10.14668/qtimes_17433
- Pace, F., Mobile, C. U., Tata, G. S., & Bellantoni, F. (2015). Adattabilità, benessere e ricerca attiva del lavoro nei giovani disoccupati. *Nova Science Publishers (Nova Science Publishers, Inc.)*. http://hdl.handle.net/10447/216254
- Pagani, V., Rossi, M., Viscuso, G., Benvenuto, G., & Pastori, G. (2025). Rethinking PCTO with Student Voice: opportunities, challenges, and perspectives for combating school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17616
- Pajic, S., Ulceluşe, M., Kismihók, G., Mol, S. T., & Hartog, D. N. D. (2017). Antecedents of job search self-efficacy of Syrian refugees in Greece and the Netherlands. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2017.11.001
- Park, I., Kim, M., Kwon, S., & Lee, H. (2018). The Relationships of Self-Esteem, Future Time Perspective, Positive Affect, Social Support, and Career Decision: A Longitudinal Multilevel Study. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2018.00514
- Parmentier, M., Pirsoul, T., & Nils, F. (2019). Examining the impact of emotional intelligence on career adaptability: A two-wave cross-lagged study. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2019.05.052
- Pavlova, M., Lee, J. C., & Maclean, R. (2017). Complexities of school to work transitions. *Educational Research for Policy and Practice*. https://doi.org/10.1007/s10671-017-9211-5
- Peng, M. Y., Wang, L., Yue, X., Yan, X., & Feng, Y. (2021). A Study on the Influence of Multi-Teaching Strategy Intervention Program on College Students’ Absorptive Capacity and Employability. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2021.631958
- Piccone, F. (2024). I corsi in Dams per le competenze trasversali:empowerment, professioni, formazione del pubblico musicale. *Iris (Roma Tre University)*. https://hdl.handle.net/11590/546987
- Piccone, F. (2025). Il contributo dei PCTO alla formazione del pubblico musicale: ricerca musicologica, strategie didattiche. *Musica docta*. https://doi.org/10.60923/issn.2039-9715/23523
- Pignault, A., Rastoder, M., & Houssemand, C. (2023). The Relationship between Self-Esteem, Self-Efficacy, and Career Decision-Making Difficulties: Psychological Flourishing as a Mediator. *European Journal of Investigation in Health Psychology and Education*. https://doi.org/10.3390/ejihpe13090113
- R., S., & F., P. (2025). Il Progetto di Vita. Verso un paradigma integrato tra Universal Design for Transition e Life Designing. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://journals.francoangeli.it/index.php/ess/article/view/20910
- Rafiana, N. N. (2023). Technopreneurship Strategy to Grow Entrepreneurship Career Options for Students in Higher Education. *ADI Journal on Recent Innovation (AJRI)*. https://doi.org/10.34306/ajri.v5i2.995
- Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318
- Re, L. D., & Nigri, A. (2025). Strategie di valutazione per contrastare la dispersione universitaria attraverso l’empowerment e per progettare pratiche di orientamento educativo e professionale: un progetto prin delle università di padova e foggia. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2025.3.390
- Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033
- Ricciardi, M. (2021). Per costruire competenze orientative: ambienti di apprendimento e professionalità docente. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.7346/-fei-xix-02-21_13
- Riva, M., & Badino, M. (2026). L’esperienza istituzionale del Gruppo Orientamento in ingresso – Commissione CRUI 2022-2025. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/615181
- Riva, M., Pettenati, M., Martinelli, S., & Tancredi, A. (2026). Sinergie istituzionali per l’orientamento: il laboratorio di co-progettazione CRUI-INDIRE. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/616424
- Rossini, V., Gemma, C. M., Manuti, A., & Pastore, S. (2014). Cosa mi aspetto dall’Università? Un’esperienza di orientamento e … gli studenti rispondono. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. https://doi.org/10.12897/01.00036
- Salerni, A. (2016). Il tirocinio universitario come strumento orientativo/formativo. Il modello dei Corsi di laurea pedagogici della Sapienza (Università di Roma). *Revista Practicum*. https://doi.org/10.24310/revpracticumrep.v1i1.8258
- Santis, A. D. (2012). Orientamento universitario ed eLearning: il progetto E-start delle Facoltà di Agraria e Scienze della Formazione dell’Università degli Studi di Foggia. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1177683
- Santisi, G., Magnano, P., Platania, S., & Ramaci, T. (2018). Psychological resources, satisfaction, and career identity in the work transition: an outlook on Sicilian college students. *Psychology Research and Behavior Management*. https://doi.org/10.2147/prbm.s164745
- Sartori, F., Ress, A., & Buzzi, C. (2016). Ripensare all’alternanza: le valutazioni critiche dei neo-diplomati trentini nei confronti delle azioni proposte dalle scuole. *Institutional Research Information System (Università degli Studi di Trento)*. http://hdl.handle.net/11572/154660
- Savickas, M. L., Nota, L., Rossier, J., Dauwalder, J., Duarte, E., Guichard, J., Soresi, S., Esbroeck, R. V., & Vianen, A. R. V. (2010). Life design: Un paradigma per la costruzione della vita professionale nel XXI secolo. *IRIS*. https://iris.unil.ch/handle/iris/191260
- Scalera, V., & Alivernini, F. (2010). La transizione alla scuola superiore: modello teorico, costruzione e validazione della Scala di Difficoltà di Transizione (SDIT). *Cineca Institutional Research Information System (Tor Vergata University)*. http://hdl.handle.net/2108/11120
- Schachter, C. (2024). Chapter Intelligenza Artificiale in Higher Education: applicazioni, sfide e rischi. *Directory of Open access Books (OAPEN Foundation)*. https://directory.doabooks.org/handle/20.500.12854/149907
- Schippers, M. C., & Ziegler, N. (2019). Life Crafting as a Way to Find Purpose and Meaning in Life. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2019.02778
- Scierri, I. D. M., Bartolucci, M., & Batini, F. (2018). Il successo formativo per prevenire la dispersione: gli effetti di una didattica attiva sul potenziamento delle strategie di studio nella scuola secondaria di primo grado. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/7752
- Scierri, I. D. M., Toti, G., & Trapani, G. (2019). Didattica attiva e orientamento narrativo: un approccio integrato per favorire autostima, autoefficacia e resilienza. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/9192
- Sicurello, R. (2025). Orientamento attivo nella transizione scuola-università-lavoro. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa2-2024oa19156
- Simões, F., & Rio, N. B. D. (2020). How to increase rural NEETs professional involvement in agriculture? The roles of youth representations and vocational training packages improvement. *Journal of Rural Studies*. https://doi.org/10.1016/j.jrurstud.2020.02.007
- Sithole, A., Chiyaka, E. T., McCarthy, P., Mupinga, D. M., Bucklein, B. K., & Kibirige, J. (2017). Student Attraction, Persistence and Retention in STEM Programs: Successes and Continuing Challenges. *Higher Education Studies*. https://doi.org/10.5539/hes.v7n1p46
- Spurk, D., Hirschi, A., Wang, M., Valero, D. C., & Kauffeld, S. (2020). Latent profile analysis: A review and “how to” guide of its application within vocational behavior research. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103445
- Stambulova, N., Ryba, T. V., & Henriksen, K. (2020). Career development and transitions of athletes: the International Society of Sport Psychology Position Stand Revisited. *International Journal of Sport and Exercise Psychology*. https://doi.org/10.1080/1612197x.2020.1737836
- Stanzione, I., Marini, M., Truffelli, E., & Nigris, E. (2025). PCTO quality indicators, student satisfaction, and school dropout: a study in three Italian regions. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17602
- Stanzione, I., Truffelli, E., & Pagani, V. (2026). Dentro e fuori dalla scuola. *Fondazione Bologna University Press eBooks*. https://doi.org/10.30682/9791254777770
- Storme, M., Çelik, P., & Myszkowski, N. (2017). Career Decision Ambiguity Tolerance and Career Decision-Making Difficulties in a French Sample: The Mediating Role of Career Decision Self-Efficacy. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717748958
- Suryadi, B., Sawitri, D. R., Hayat, B., & Putra, M. D. K. (2020). The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students. *International Journal of Instruction*. https://doi.org/10.29333/iji.2020.1324a
- Tavakoli, M., Faraji, A., Vrolijk, J., Molavi, M., Mol, S. T., & Kismihók, G. (2022). An AI-based open recommender system for personalized labor market driven education. *Advanced Engineering Informatics*. https://doi.org/10.1016/j.aei.2021.101508
- Tino, C., & Fedeli, M. (2019). L’Alternanza Scuola-Lavoro: uno studio qualitativo. *Research Padua  Archive (University of Padua)*. https://doi.org/10.13128/formare-17177
- Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090
- Torre, E. M. T. (2013). Resilienza e bilancio di competenze per gli studenti universitari: sperimentazione nel corso di laurea in Scienze della formazione primaria e nel Master Esperto nei processi educativi in adolescenza. *Institutional Research Information System University of Turin (University of Turin)*. http://hdl.handle.net/2318/141433
- Trentin, G. (2019). Mappe concettuali, flussi di conoscenza e sviluppo professionale continuo. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.13128/formare-16990
- Udayar, S., Fiori, M., Thalmayer, A. G., & Rossier, J. (2018). Investigating the link between trait emotional intelligence, career indecision, and self-perceived employability: The role of career adaptability. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2018.06.046
- Ulivieri, S. (2015). Educazione, Formazione, Orientamento alla carriera o Consulenza Education, Training and Career Guidance or Counselling. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1010200
- Valencia Bolaños, M. (2016). Intersubjetividad orientativa nueva ética en que la acción individual y el compromiso personal no estén desvinculados de los intereses colectivos. *revistapuce*. https://doi.org/10.26807/revpuce.v0i102.6
- Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546
- Vignarelli, S. C. (2026). Nell’Universita un’esperienza di orientamento per pensare futuri possibili con studenti delle scuole superiori. *Archivio Istituzionale della Ricerca (Universita Degli Studi Di Milano)*. https://hdl.handle.net/2434/1240535
- Vos, A. D., Heijden, B. V. D., & Akkermans, J. (2018). Sustainable careers: Towards a conceptual model. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2018.06.011
- Vos, A. D., Jacobs, S., & Verbruggen, M. (2021). Career transitions and employability. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103475
- Ward, R., Crick, T., Davenport, J. H., Hanna, P. R., Hayes, A., Irons, A., Miller, K., Moller, F., Prickett, T., & Walters, J. (2023). Using Skills Profiling to Enable Badges and Micro-Credentials to be Incorporated into Higher Education Courses. *Journal of Interactive Media in Education*. https://doi.org/10.5334/jime.807
- Yuan, X., Yu, L., & Wu, H. (2021). Awareness of Sustainable Development Goals among Students from a Chinese Senior High School. *Education Sciences*. https://doi.org/10.3390/educsci11090458
- Zanazzi, S. (2017). È arrivato il momento di imparare? Esperienze e narrazioni di lavoratori low skilled[Is it just time for learning? Experiences and narratives from low skilled workers]. *IRIS Research product catalog (Sapienza University of Rome)*. https://doi.org/10.19241/lll.v13i30.77
- Zhang, Y. C., Zhou, N., Cao, H., Liang, Y., Yu, S., Li, J., Deng, L., Sun, R., Wu, Q., Li, P., Xiong, Q., Nie, R., & Fang, X. (2019). Career-Specific Parenting Practices and Career Decision-Making Self-Efficacy Among Chinese Adolescents: The Interactive Effects of Parenting Practices and the Mediating Role of Autonomy. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2019.00363
- Zhang, Z., Yu, X., & Liu, X. (2022). Do I decide my career? Linking career stress, career exploration, and future work self to career planning or indecision. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2022.997984
- Zinn, B., Raisch, K. P., & Reimann, J. (2019). Analysing training needs of TVET teachers in South Africa: An empirical study. *International Journal for Research in Vocational Education and Training*. https://doi.org/10.13152/ijrvet.6.2.4
- Zou, R., Zeb, S., Nisar, F., Yasmin, F., Poulová, P., & Haider, S. A. (2022). The Impact of Emotional Intelligence on Career Decision-Making Difficulties and Generalized Self-Efficacy Among University Students in China. *Psychology Research and Behavior Management*. https://doi.org/10.2147/prbm.s358742

## Copertura

### Pertinenti per motore

| Motore | N | % |
|---|---|---|
| openalex | 154 | 95.1% |
| crossref | 8 | 4.9% |

### Autori più presenti tra i pertinenti (primi 25)

| Autore | Articoli |
|---|---|
| Re, L. D. | 4 |
| Rossier, J. | 4 |
| Gobbo, G. D. | 3 |
| carlo, D. | 3 |
| Wang, M. | 3 |
| Heijden, B. V. D. | 3 |
| Akkermans, J. | 3 |
| Zhang, L. | 3 |
| Yu, L. | 3 |
| Wu, H. | 3 |
| Li, W. | 3 |
| Peng, K. Z. | 3 |
| Truffelli, E. | 3 |
| Frison, D. | 2 |
| Meneghetti, C. | 2 |
| Bonelli, R. | 2 |
| Scierri, I. D. M. | 2 |
| Bertuletti, P. | 2 |
| Giampaolo, M. | 2 |
| Benini, S. | 2 |
| Vos, A. D. | 2 |
| Jackson, D. | 2 |
| Fabio, A. D. | 2 |
| Kismihók, G. | 2 |
| Mol, S. T. | 2 |

### Incrocio metodologia × tema

Righe = metodologie, colonne = temi. Ogni articolo conta in tutte le combinazioni dei codici che gli sono stati assegnati.

| M \ T | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 |
|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 7 | 4 | 59 | 8 | 4 | 2 | 28 |  |  | 2 |
| M2 | 9 | 2 | 11 |  | 2 |  | 2 |  |  |  |
| M3 | 7 | 8 | 26 | 3 | 3 | 1 | 4 | 1 |  |  |
| M4 | 2 | 2 | 11 | 3 | 1 |  | 3 | 1 |  |  |
| M5 | 1 | 1 | 14 | 4 | 1 | 1 | 3 |  |  |  |
| M6 | 7 | 6 | 19 | 4 | 2 | 1 | 4 |  |  | 1 |
| M7 |  |  |  |  |  |  |  |  |  |  |
| M8 | 5 | 7 | 27 | 7 | 5 |  | 4 |  |  |  |

Legenda: **M1** Review narrativa · **M2** Systematic review · **M3** Studio qualitativo · **M4** Azione di ricerca (Action research) · **M5** Analisi documentale/storica · **M6** Survey/questionario · **M7** Analisi bibliografica · **M8** Case study · **T1** IA nell'educazione e valutazione · **T2** Competenze trasversali (Soft Skills) · **T3** Orientamento scolastico e universitario · **T4** Alternanza Scuola-Lavoro (ASL) · **T5** Formazione docenti e tutoraggio · **T6** Inclusione e disabilità · **T7** Sostenibilità (SDGs) ed economia verde · **T8** Educazione interculturale e migrazioni · **T9** Storia dell'educazione e diritti · **T10** Imprenditorialità educativa

### Trend temporale dei pertinenti

| Anno | N |  |
|---|---|---|
| 2010 | 2 | ███ |
| 2012 | 3 | ████ |
| 2013 | 1 | ██ |
| 2014 | 2 | ███ |
| 2015 | 5 | ████████ |
| 2016 | 14 | █████████████████████ |
| 2017 | 17 | ██████████████████████████ |
| 2018 | 18 | ███████████████████████████ |
| 2019 | 14 | █████████████████████ |
| 2020 | 15 | ██████████████████████ |
| 2021 | 15 | ██████████████████████ |
| 2022 | 9 | ██████████████ |
| 2023 | 9 | ██████████████ |
| 2024 | 9 | ██████████████ |
| 2025 | 20 | ██████████████████████████████ |
| 2026 | 9 | ██████████████ |

## Articoli sul contesto italiano (relevance >= 3)

Selezione: motore `sbn` oppure marcatori del contesto italiano (Italia, scuola secondaria, PCTO, DM 328, MIUR, alternanza scuola-lavoro…) in titolo, abstract, rivista o query. Totale: **39**.

### Autori italiani più presenti

| Autore | Articoli |
|---|---|
| Re, L. D. | 2 |
| Bonelli, R. | 2 |
| Scierri, I. D. M. | 2 |
| Batini, F. | 2 |
| Truffelli, E. | 2 |
| Carlo, E. D. | 2 |
| Piccone, F. | 2 |
| Tino, C. | 1 |
| Fedeli, M. | 1 |
| D’Agostino, S. | 1 |
| Vaccaro, S. | 1 |
| Meneghetti, C. | 1 |
| Feraco, T. | 1 |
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
| Fabbri, L. | 1 |

### Per anno

| Anno | N |
|---|---|
| 2010 | 1 |
| 2014 | 1 |
| 2016 | 1 |
| 2017 | 3 |
| 2018 | 5 |
| 2019 | 2 |
| 2020 | 2 |
| 2021 | 3 |
| 2022 | 2 |
| 2023 | 2 |
| 2024 | 5 |
| 2025 | 9 |
| 2026 | 3 |

### Bibliografia APA — contesto italiano

- Barone, C., Argentin, G., & Barbieri, G. (2017). Origini sociali, consiglio orientativo e iscrizione al liceo: un'analisi basata sui dati dell'Anagrafe Studenti. *HAL (Le Centre pour la Communication Scientifique Directe)*. https://doi.org/10.7389/86412 <sub>[relevance 4/5]</sub>
- Batini, F., & Carlo, M. E. D. (2016). Alternanza scuola-lavoro: storia, progettazione, orientamento, competenze. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1748680 <sub>[relevance 4/5]</sub>
- Benvenuti, S., & Tofanini, R. (2020). Competenze trasversali e orientamento. Una nuova lettura delle Linee Guida MIUR (ai tempi del coronavirus). *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1105646 <sub>[relevance 5/5]</sub>
- Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712 <sub>[relevance 4/5]</sub>
- BIOLCATI, R., MANCINI, G., & TRUFFELLI, E. (2025). Studio 3: ricerca retrospettiva - Gli effetti a medio termine. *Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna)*. https://hdl.handle.net/11585/1028900 <sub>[relevance 5/5]</sub>
- Boerchi, D., Benini, S., & Tacconi, S. (2024). Professione orientatore: analisi comparativa tra Italia e altre nazioni europee. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2024.2.303 <sub>[relevance 5/5]</sub>
- Bramley, D. R. (2025). Innovating the learning offer to combat school dropout: the role of alternating experiences. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17499 <sub>[relevance 4/5]</sub>
- Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894 <sub>[relevance 5/5]</sub>
- Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635 <sub>[relevance 5/5]</sub>
- Carletti, C. (2023). Dall’acquisizione delle soft e life skills alla formazione del sé: l’implementazione di un approccio esperienziale attraverso i PCTO per la costruzione di un nuovo sguardo sul mondo. *IUL Research*. https://doi.org/10.57568/iulresearch.v4i8.492 <sub>[relevance 5/5]</sub>
- Corradini, E. (2017). Percorsi formativi della Rete dei Musei Universitari Italiani per l'orientamento al metodo e alla cultura scientifica. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1155028 <sub>[relevance 3/5]</sub>
- Curatolo, P. R. A. (2014). L'orientamento, il tutorato e l'empowerment in presenza e a distanza nella transiziones all'università: esperienze italiane e spagnole a confronto. *Tesis Doctorals en Xarxa (Consorci de Serveis Universitaris de Catalunya)*. http://hdl.handle.net/10481/31342 <sub>[relevance 5/5]</sub>
- D'ALESSIO, F., Carlo, E. D., & Farina, M. L. (2026). Attività Nazionale PCTO 2024/2025. *Open MIND*. https://doi.org/10.20371/inaf/techrep/375 <sub>[relevance 5/5]</sub>
- D’Agostino, S., & Vaccaro, S. (2021). L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata. *Sinappsi*. https://doi.org/10.53223/sinappsi_2021-02-6 <sub>[relevance 4/5]</sub>
- Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484 <sub>[relevance 5/5]</sub>
- Federighi, P., Gobbo, G. D., & Frison, D. (2021). Un dispositivo di self-directed guidance per orientare alle professioni educative. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11488 <sub>[relevance 5/5]</sub>
- Femminini, A., & Germani, S. (2026). Competenze trasversali e orientamento professionale: uno studio sull'efficacia dei percorsi di formazione tra scuola e lavoro a partire dall'analisi degli indicatori di qualita. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1764430 <sub>[relevance 5/5]</sub>
- Ferrario, G., & Pompigna, A. (2024). Innovazione delle competenze e sostenibilità ambientale nella formazione e nel ruolo professionale del tecnico diplomato in Costruzioni Ambiente e Territorio. https://doi.org/10.31219/osf.io/zmxsu <sub>[relevance 3/5]</sub>
- Fontana, M. (2018). Educare alla scelta della scuola secondaria di secondo grado e orientare per preparare al futuro. *International Journal of Developmental and Educational Psychology Revista INFAD de psicología*. https://doi.org/10.17060/ijodaep.2018.n1.v1.1182 <sub>[relevance 5/5]</sub>
- Franceschetti, M., Giovannini, F., & Santanicchia, M. (2022). Continuità formativa e rispondenza ai fabbisogni di competenze nella filiera lunga IeFP-IFTS-ITS. *INAPP working paper*. https://doi.org/10.53223/inappwp_2022-91 <sub>[relevance 3/5]</sub>
- Ladogana, M., Loiodice, I., Dato, D., & Colangelo, C. (2018). L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public engagement. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt000013 <sub>[relevance 4/5]</sub>
- M., B. M., M., S., & E., Z. (2023). Il dis-orientamento come navigazione nell’incertezza:una ricerca con adolescenti in comunita di indaginefilosofica. *Padua Research Archive (University of Padova)*. https://doi.org/10.19241/lll.v20i43.784 <sub>[relevance 5/5]</sub>
- Marcarini, M. F. R. L. (2022). Il progetto “Rompiscatole”. Gli studenti drop-out come progettisti per migliorare soft skills, creatività e STEAM. *IUL Research*. https://doi.org/10.57568/iulres.v3i6.345 <sub>[relevance 5/5]</sub>
- Marzana, D., Poy, S., Rosina, A., & Sironi, E. (2018). Alternanza scuola-lavoro e sviluppo delle soft skills: un'indagine sulle attese dei giovani. *PubliCatt (Università Cattolica del Sacro Cuore)*. https://doi.org/10.32076/ra10212 <sub>[relevance 4/5]</sub>
- Melacarne, C., & Orefice, C. (2018). Soft skills e occupabilità giovanile. *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1059034 <sub>[relevance 3/5]</sub>
- Pagani, V., Rossi, M., Viscuso, G., Benvenuto, G., & Pastori, G. (2025). Rethinking PCTO with Student Voice: opportunities, challenges, and perspectives for combating school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17616 <sub>[relevance 4/5]</sub>
- Piccone, F. (2024). I corsi in Dams per le competenze trasversali:empowerment, professioni, formazione del pubblico musicale. *Iris (Roma Tre University)*. https://hdl.handle.net/11590/546987 <sub>[relevance 4/5]</sub>
- Piccone, F. (2025). Il contributo dei PCTO alla formazione del pubblico musicale: ricerca musicologica, strategie didattiche. *Musica docta*. https://doi.org/10.60923/issn.2039-9715/23523 <sub>[relevance 4/5]</sub>
- R., S., & F., P. (2025). Il Progetto di Vita. Verso un paradigma integrato tra Universal Design for Transition e Life Designing. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://journals.francoangeli.it/index.php/ess/article/view/20910 <sub>[relevance 5/5]</sub>
- Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318 <sub>[relevance 5/5]</sub>
- Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033 <sub>[relevance 5/5]</sub>
- Riva, M., Pettenati, M., Martinelli, S., & Tancredi, A. (2026). Sinergie istituzionali per l’orientamento: il laboratorio di co-progettazione CRUI-INDIRE. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/616424 <sub>[relevance 5/5]</sub>
- Scalera, V., & Alivernini, F. (2010). La transizione alla scuola superiore: modello teorico, costruzione e validazione della Scala di Difficoltà di Transizione (SDIT). *Cineca Institutional Research Information System (Tor Vergata University)*. http://hdl.handle.net/2108/11120 <sub>[relevance 4/5]</sub>
- Scierri, I. D. M., Bartolucci, M., & Batini, F. (2018). Il successo formativo per prevenire la dispersione: gli effetti di una didattica attiva sul potenziamento delle strategie di studio nella scuola secondaria di primo grado. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/7752 <sub>[relevance 4/5]</sub>
- Scierri, I. D. M., Toti, G., & Trapani, G. (2019). Didattica attiva e orientamento narrativo: un approccio integrato per favorire autostima, autoefficacia e resilienza. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/9192 <sub>[relevance 4/5]</sub>
- Stanzione, I., Marini, M., Truffelli, E., & Nigris, E. (2025). PCTO quality indicators, student satisfaction, and school dropout: a study in three Italian regions. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17602 <sub>[relevance 4/5]</sub>
- Tino, C., & Fedeli, M. (2019). L’Alternanza Scuola-Lavoro: uno studio qualitativo. *Research Padua  Archive (University of Padua)*. https://doi.org/10.13128/formare-17177 <sub>[relevance 4/5]</sub>
- Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546 <sub>[relevance 4/5]</sub>
- Zanazzi, S. (2017). È arrivato il momento di imparare? Esperienze e narrazioni di lavoratori low skilled[Is it just time for learning? Experiences and narratives from low skilled workers]. *IRIS Research product catalog (Sapienza University of Rome)*. https://doi.org/10.19241/lll.v13i30.77 <sub>[relevance 3/5]</sub>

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
| `results_queries_osservatorio.checked.categorized.csv` | dataset analizzato in questo rapporto |
| `report_results_queries_osservatorio.md` | questo rapporto |

