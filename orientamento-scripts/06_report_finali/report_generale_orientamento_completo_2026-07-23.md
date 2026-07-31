# Rapporto ricerca bibliografica

**Generato**: 23/07/2026 16:20  
**Dataset**: `results_tutte_le_ricerche_complete.csv`  
**Articoli totali**: 2389  

## In sintesi

Su **2389** record raccolti (19 doppioni), **394** risultano pertinenti all'orientamento (relevance ≥ 3), di cui **345** molto pertinenti (≥ 4). Gli articoli riferiti al **contesto italiano** sono **41**.  
Provenienza dei pertinenti: eric 228, openalex 155, crossref 11.  
Temi dominanti: T3 (250), T1 (140), T2 (86), T5 (73).  
Autori più presenti: Wang, M. (15), Maree, J. G. (15), Li, W. (9), Chen, G. (9), Zhang, L. (8).  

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
| openalex | 1996 | 83.5% |
| eric | 232 | 9.7% |
| crossref | 161 | 6.7% |

### Query più produttive (prime 25)

| Query | N |
|---|---|
| didattica orientativa | 84 |
| orientamento scolastico | 58 |
| competenze orientative | 51 |
| ESCO competencies validation | 50 |
| green skills TVET guidance | 50 |
| career guidance Italy school | 49 |
| career guidance secondary school | 49 |
| career adaptability students | 49 |
| career indecision students counseling | 48 |
| career decision self-efficacy | 47 |
| transizione scuola università orientamento | 46 |
| chatbot career counseling | 45 |
| LLM career coaching | 45 |
| life design career construction | 44 |
| docente tutor orientatore | 43 |
| vocational guidance counseling | 43 |
| metacognition educational choice | 42 |
| green skills reskilling career | 41 |
| autoefficacia scelta scolastica | 41 |
| career guidance competencies education | 40 |
| NLP career job matching | 39 |
| career counseling intervention effectiveness | 38 |
| orientamento permanente lifelong guidance | 38 |
| PCTO percorsi competenze trasversali orientamento | 38 |
| soft skills higher education assessment | 37 |

### Copertura dei metadati

| Campo | Presente | % |
|---|---|---|
| DOI | 2381 | 99.7% |
| PDF open access | 2120 | 88.7% |
| Abstract | 2094 | 87.7% |

Citazioni: media **707.1**, mediana **320**, massimo **31506**

### Distribuzione per anno

| Anno | N |
|---|---|
| 2008 | 3 |
| 2010 | 18 |
| 2011 | 26 |
| 2012 | 19 |
| 2013 | 24 |
| 2014 | 24 |
| 2015 | 33 |
| 2016 | 210 |
| 2017 | 224 |
| 2018 | 236 |
| 2019 | 246 |
| 2020 | 304 |
| 2021 | 209 |
| 2022 | 225 |
| 2023 | 240 |
| 2024 | 165 |
| 2025 | 121 |
| 2026 | 62 |

### Tipologia di pubblicazione

| Tipo | N | % |
|---|---|---|
| article | 1817 | 76.1% |
| Journal Articles | 218 | 9.1% |
| journal-article | 158 | 6.6% |
| book | 64 | 2.7% |
| book-chapter | 58 | 2.4% |
| other | 24 | 1.0% |
| dissertation | 19 | 0.8% |
| conference-paper | 15 | 0.6% |
| Dissertations/Theses - Doctoral Dissertations | 6 | 0.3% |
| Reports - Research | 2 | 0.1% |
| Reports - Evaluative | 2 | 0.1% |
| Speeches/Meeting Papers | 2 | 0.1% |
| preprint | 1 | 0.0% |
| Reports - Descriptive | 1 | 0.0% |
| Books | 1 | 0.0% |
| reference-entry | 1 | 0.0% |

## Fase 2 — Controllo AI

### Pertinenza (1 = non pertinente, 5 = molto pertinente)

| Relevance | N | % |
|---|---|---|
| 1 | 1865 | 78.1% |
| 2 | 130 | 5.4% |
| 3 | 49 | 2.1% |
| 4 | 86 | 3.6% |
| 5 | 259 | 10.8% |

Pertinenti (>= 3): **394** (16.5%)  

### Doppioni: 19 (0.8%)

Rilevati per DOI identico o titolo simile (soglia 0.82). I doppioni ereditano la valutazione dell'articolo originale e non vengono rivalutati.

<details><summary>Elenco completo dei doppioni</summary>

| Riga | Duplicato di | Titolo |
|---|---|---|
| 311 | 412 | Editor's Choice – 2017 ESC Guidelines on the Diagnosis and Treatment of Peripher… |
| 592 | 913 | Surviving Sepsis Campaign: International Guidelines for Management of Sepsis and… |
| 594 | 459 | Metaverse beyond the hype: Multidisciplinary perspectives on emerging challenges… |
| 607 | 914 | Global, regional, and national burden of migraine and tension-type headache, 199… |
| 614 | 914 | Global, regional, and national burden of stroke and its risk factors, 1990–2019:… |
| 615 | 908 | Global, regional, and national incidence, prevalence, and years lived with disab… |
| 626 | 919 | Strengthening the reporting of observational studies in epidemiology using mende… |
| 628 | 308 | Global burden of 87 risk factors in 204 countries and territories, 1990–2019: a … |
| 635 | 914 | Global, regional, and national burden of traumatic brain injury and spinal cord … |
| 644 | 908 | Global, regional, and national incidence, prevalence, and years lived with disab… |
| 770 | 354 | Omega-3 fatty acids for the primary and secondary prevention of cardiovascular d… |
| 943 | 1073 | <i>Gaia</i>Data Release 1 |
| 1182 | 360 | Artificial Intelligence in Education and Schools |
| 1486 | 316 | KDIGO 2022 Clinical Practice Guideline for Diabetes Management in Chronic Kidney… |
| 1487 | 2811 | Thyroid cancer: ESMO Clinical Practice Guidelines for diagnosis, treatment and f… |
| 1488 | 2791 | 4th ESO–ESMO International Consensus Guidelines for Advanced Breast Cancer (ABC … |
| 1495 | 2811 | Early breast cancer: ESMO Clinical Practice Guideline for diagnosis, treatment a… |
| 1762 | 3302 | Osservatorio sulla componentistica automotive italiana 2017 |
| 1767 | 3302 | Osservatorio sulla componentistica automotive italiana 2021 |

</details>

### Record mal formati: 430 articoli (18.0%)

Nessun record viene eliminato: i problemi sono segnalati nella colonna `issues` così che ogni esclusione a valle sia una scelta esplicita e documentata.

| Problema | N | % |
|---|---|---|
| abstract assente | 295 | 12.3% |
| titolo tutto maiuscole | 76 | 3.2% |
| titolo troppo corto | 41 | 1.7% |
| autori mancanti | 31 | 1.3% |
| abstract corto (<80 char) | 30 | 1.3% |
| DOI mancante | 8 | 0.3% |
| probabile editoriale/errata/recensione | 4 | 0.2% |
| titolo vuoto | 1 | 0.0% |

<details><summary>abstract assente (295)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 13 | openalex | Nuove Segnalazioni Floristiche Italiane 3. Flora vascolare (… | https://hdl.handle.net/11573/1691977 |
| 51 | openalex | Emergenza, diritti, discriminazioni | http://hdl.handle.net/2434/739570 |
| 89 | openalex | Merito e talenti nella formazione iniziale dei docenti. Il r… | https://hdl.handle.net/10446/325465 |
| 90 | openalex | Introduzione. La formazione iniziale degli insegnanti della … | https://hdl.handle.net/10446/325585 |
| 114 | openalex | Appraisals in Italy Identity, contents, prospects | http://hdl.handle.net/10447/297133 |
| 118 | openalex | Orchestrare l'innovazione per creare valore sociale | https://openaccess.city.ac.uk/view/creators_i… |
| 123 | openalex | Cultura 3.0: un nuovo paradigma di creazione del valore | https://doi.org/10.57590/e_m-2017/1_3393532 |
| 131 | openalex | Il governo del territorio rurale: nuovi scenari per un uso s… | https://doi.org/10.13128/aestimum-6612 |
| 207 | openalex | The Lancet Commission on global mental health and sustainabl… | https://doi.org/10.1016/s0140-6736(18)31612-x |
| 210 | openalex | Basic psychological need theory: Advancements, critical them… | https://doi.org/10.1007/s11031-019-09818-1 |
| 213 | openalex | KDIGO 2020 Clinical Practice Guideline for Diabetes Manageme… | https://doi.org/10.1016/j.kint.2020.06.019 |
| 217 | openalex | The German Socio-Economic Panel (SOEP) | https://doi.org/10.1515/jbnst-2018-0022 |
| 218 | openalex | Global kidney health 2017 and beyond: a roadmap for closing … | https://doi.org/10.1016/s0140-6736(17)30788-2 |
| 229 | openalex | The Natural History, Pathobiology, and Clinical Manifestatio… | https://doi.org/10.1007/s11481-020-09944-5 |
| 244 | openalex | Success drivers of online equity crowdfunding campaigns | https://doi.org/10.1016/j.dss.2016.04.006 |
| 248 | openalex | The WPA- Lancet Psychiatry Commission on the Future of Psych… | https://doi.org/10.1016/s2215-0366(17)30333-4 |
| 268 | openalex | Ending the neglect of global oral health: time for radical a… | https://doi.org/10.1016/s0140-6736(19)31133-x |
| 269 | openalex | Quality of primary health care in China: challenges and reco… | https://doi.org/10.1016/s0140-6736(20)30122-7 |
| 274 | openalex | Unlocking the value of artificial intelligence in human reso… | https://doi.org/10.1016/j.hrmr.2022.100899 |
| 279 | openalex | Impacts of digital technologies on education and factors inf… | https://doi.org/10.1007/s10639-022-11431-8 |
| 286 | openalex | Teachers’ AI digital competencies and twenty-first century s… | https://doi.org/10.1007/s11423-023-10203-6 |
| 302 | openalex | Executive Leadership and Physician Well-being | https://doi.org/10.1016/j.mayocp.2016.10.004 |
| 304 | openalex | EASL Clinical Practice Guidelines: The diagnosis and managem… | https://doi.org/10.1016/j.jhep.2017.03.022 |
| 308 | openalex | Applying the Job Demands-Resources model | https://doi.org/10.1016/j.orgdyn.2017.04.008 |
| 311 | openalex | Editor's Choice – 2017 ESC Guidelines on the Diagnosis and T… | https://doi.org/10.1016/j.ejvs.2017.07.018 |
| 314 | openalex | 2023 ACC/AHA/ACCP/HRS Guideline for the Diagnosis and Manage… | https://doi.org/10.1016/j.jacc.2023.08.017 |
| 319 | openalex | Impact of Social Isolation Due to COVID-19 on Health in Olde… | https://doi.org/10.1007/s12603-020-1500-7 |
| 320 | openalex | International HRM insights for navigating the COVID-19 pande… | https://doi.org/10.1057/s41267-020-00335-9 |
| 321 | openalex | Pragmatic solutions to reduce the global burden of stroke: a… | https://doi.org/10.1016/s1474-4422(23)00277-6 |
| 325 | openalex | Teacher assessment literacy in practice: A reconceptualizati… | https://doi.org/10.1016/j.tate.2016.05.010 |
| 327 | openalex | Public health and international drug policy | https://doi.org/10.1016/s0140-6736(16)00619-x |
| 338 | openalex | Investigating the emerging COVID-19 research trends in the f… | https://doi.org/10.1016/j.jbusres.2020.06.057 |
| 342 | openalex | Sustainable careers: Towards a conceptual model | https://doi.org/10.1016/j.jvb.2018.06.011 |
| 368 | openalex | Grad-CAM: Visual Explanations from Deep Networks via Gradien… | https://doi.org/10.1007/s11263-019-01228-7 |
| 379 | openalex | Towards the sustainable discovery and development of new ant… | https://doi.org/10.1038/s41570-021-00313-1 |
| 386 | openalex | Metastasis | https://doi.org/10.1016/j.cell.2023.03.003 |
| 394 | openalex | Dependence and precarity in the platform economy | https://doi.org/10.1007/s11186-020-09408-y |
| 409 | openalex | Transformational leadership, adaptability, and job crafting:… | https://doi.org/10.1016/j.jvb.2017.03.009 |
| 421 | openalex | Neuropsychiatric safety and efficacy of varenicline, bupropi… | https://doi.org/10.1016/s0140-6736(16)30272-0 |
| 426 | openalex | Natural language processing: state of the art, current trend… | https://doi.org/10.1007/s11042-022-13428-4 |
| 428 | openalex | Suicide risk and prevention during the COVID-19 pandemic | https://doi.org/10.1016/s2215-0366(20)30171-1 |
| 439 | openalex | The role of board gender and foreign ownership in the CSR pe… | https://doi.org/10.1016/j.jcorpfin.2016.11.00… |
| 443 | openalex | Explainable Artificial Intelligence (XAI): Concepts, taxonom… | https://doi.org/10.1016/j.inffus.2019.12.012 |
| 446 | openalex | Dementia prevention, intervention, and care: 2024 report of … | https://doi.org/10.1016/s0140-6736(24)01296-0 |
| 449 | openalex | A comprehensive survey on support vector machine classificat… | https://doi.org/10.1016/j.neucom.2019.10.118 |
| 464 | openalex | Childhood Functional Gastrointestinal Disorders: Neonate/Tod… | https://doi.org/10.1053/j.gastro.2016.02.016 |
| 467 | openalex | Work organization and mental health problems in PhD students | https://doi.org/10.1016/j.respol.2017.02.008 |
| 478 | openalex | Sandy coastlines under threat of erosion | https://doi.org/10.1038/s41558-020-0697-0 |
| 481 | openalex | ChatGPT for good? On opportunities and challenges of large l… | https://doi.org/10.1016/j.lindif.2023.102274 |
| 486 | openalex | The technology acceptance model (TAM): A meta-analytic struc… | https://doi.org/10.1016/j.compedu.2018.09.009 |
| 493 | openalex | Climate change and interconnected risks to sustainable devel… | https://doi.org/10.1038/s41558-018-0299-2 |
| 494 | openalex | Accelerate progress—sexual and reproductive health and right… | https://doi.org/10.1016/s0140-6736(18)30293-9 |
| 495 | openalex | How to improve firm performance using big data analytics cap… | https://doi.org/10.1016/j.ijpe.2016.08.018 |
| 501 | openalex | Evolution and Revolution in Artificial Intelligence in Educa… | https://doi.org/10.1007/s40593-016-0110-3 |
| 507 | openalex | Climate impacts on global agriculture emerge earlier in new … | https://doi.org/10.1038/s43016-021-00400-y |
| 537 | openalex | Government championed strategies to overcome the barriers to… | https://doi.org/10.1016/j.scs.2018.09.022 |
| 559 | openalex | Corporate environmental performance prediction in China: An … | https://doi.org/10.1016/j.jclepro.2020.121395 |
| 562 | openalex | e-Skills Match: A framework for mapping and integrating the … | https://doi.org/10.1016/j.csi.2016.11.004 |
| 565 | openalex | New frontiers in embryo selection | https://doi.org/10.1007/s10815-022-02708-5 |
| 567 | openalex | Time-lapse imaging: Morphokinetic analysis of in vitro ferti… | https://doi.org/10.1016/j.fertnstert.2023.06.… |
| 568 | openalex | Live births after embryo selection using morphokinetics vers… | https://doi.org/10.1016/j.rbmo.2017.06.009 |
| 585 | openalex | Physics-informed machine learning | https://doi.org/10.1038/s42254-021-00314-5 |
| 586 | openalex | Surviving Sepsis Campaign: International Guidelines for Mana… | https://doi.org/10.1007/s00134-017-4683-6 |
| 597 | openalex | Estimating the true global burden of mental illness | https://doi.org/10.1016/s2215-0366(15)00505-2 |
| 598 | openalex | Prevention and treatment of low back pain: evidence, challen… | https://doi.org/10.1016/s0140-6736(18)30489-6 |
| 606 | openalex | Allergic Rhinitis and its Impact on Asthma (ARIA) guidelines… | https://doi.org/10.1016/j.jaci.2017.03.050 |
| 608 | openalex | KDIGO 2017 Clinical Practice Guideline Update for the Diagno… | https://doi.org/10.1016/j.kisu.2017.04.001 |
| 612 | openalex | Dental caries | https://doi.org/10.1038/nrdp.2017.30 |
| 616 | openalex | Long COVID: major findings, mechanisms and recommendations | https://doi.org/10.1038/s41579-022-00846-2 |
| 624 | openalex | How mental health care should change as a consequence of the… | https://doi.org/10.1016/s2215-0366(20)30307-2 |
| 625 | openalex | Autism spectrum disorder | https://doi.org/10.1038/s41572-019-0138-4 |
| 634 | openalex | Infectious disease in an era of global change | https://doi.org/10.1038/s41579-021-00639-z |
| 649 | openalex | What low back pain is and why we need to pay attention | https://doi.org/10.1016/s0140-6736(18)30480-x |
| 656 | openalex | Education and the COVID-19 pandemic | https://doi.org/10.1007/s11125-020-09464-3 |
| 667 | openalex | ECFS best practice guidelines: the 2018 revision | https://doi.org/10.1016/j.jcf.2018.02.006 |
| 673 | openalex | The Lancet Commission on ending stigma and discrimination in… | https://doi.org/10.1016/s0140-6736(22)01470-2 |
| 678 | openalex | The International Society for Heart and Lung Transplantation… | https://doi.org/10.1016/j.healun.2022.10.015 |
| 682 | openalex | The Lancet Psychiatry Commission on youth mental health | https://doi.org/10.1016/s2215-0366(24)00163-9 |
| 683 | openalex | Education in and After Covid-19: Immediate Responses and Lon… | https://doi.org/10.1007/s42438-020-00126-3 |
| 713 | openalex | A whole-life perspective of sustainable careers: The nature … | https://doi.org/10.1016/j.jvb.2019.103319 |
| 714 | openalex | Testing the structure of the Career Decision-Making Difficul… | https://doi.org/10.1016/j.jvb.2019.103365 |
| 719 | openalex | Examining the impact of emotional intelligence on career ada… | https://doi.org/10.1016/j.paid.2019.05.052 |
| 722 | openalex | Vocational interests and career indecision in Switzerland an… | https://doi.org/10.1016/j.jvb.2018.04.002 |
| 730 | openalex | Adapting to a looming career transition: How age and core in… | https://doi.org/10.1016/j.jvb.2016.12.006 |
| 733 | openalex | The Italian version of the Wong-Law Emotional Intelligence S… | https://doi.org/10.1016/j.paid.2017.05.006 |
| 753 | openalex | Institutional shareholders and corporate social responsibili… | https://doi.org/10.1016/j.jfineco.2019.06.007 |
| 782 | openalex | Exercise as Medicine for Mental and Substance Use Disorders:… | https://doi.org/10.1007/s40279-019-01187-6 |
| 788 | openalex | Stupid Tutoring Systems, Intelligent Humans | https://doi.org/10.1007/s40593-016-0105-0 |
| 793 | openalex | Social motivations of live-streaming viewer engagement on Tw… | https://doi.org/10.1016/j.chb.2018.02.013 |
| 798 | openalex | A brief history of human disease genetics | https://doi.org/10.1038/s41586-019-1879-7 |
| 799 | openalex | Synthetic data in machine learning for medicine and healthca… | https://doi.org/10.1038/s41551-021-00751-8 |
| 801 | openalex | The Lancet Psychiatry Commission on psychological treatments… | https://doi.org/10.1016/s2215-0366(17)30513-8 |
| 803 | openalex | The role of internet-related technologies in shaping the wor… | https://doi.org/10.1016/j.bar.2019.04.002 |
| 810 | openalex | Measuring pro-environmental behavior: Review and recommendat… | https://doi.org/10.1016/j.jenvp.2019.04.009 |
| 812 | openalex | Effects of self-assessment on self-regulated learning and se… | https://doi.org/10.1016/j.edurev.2017.08.004 |
| 813 | openalex | Barriers to Online Learning in the Time of COVID-19: A Natio… | https://doi.org/10.1007/s40670-021-01231-z |
| 832 | openalex | Promises and challenges of generative artificial intelligenc… | https://doi.org/10.1038/s41562-024-02004-5 |
| 835 | openalex | The impact of entrepreneurship education on the entrepreneur… | https://doi.org/10.1016/j.ijme.2019.04.001 |
| 836 | openalex | Teacher self-efficacy, instructional quality, and student mo… | https://doi.org/10.1016/j.learninstruc.2019.1… |
| 839 | openalex | The process of reinventing a job: A meta–synthesis of qualit… | https://doi.org/10.1016/j.jvb.2019.01.001 |
| 889 | openalex | Attention-deficit/hyperactivity disorder | https://doi.org/10.1038/s41572-024-00495-0 |
| 890 | openalex | Fetal alcohol spectrum disorders | https://doi.org/10.1038/s41572-023-00420-x |
| 892 | openalex | What actually works to enhance graduate employability? The r… | https://doi.org/10.1007/s10734-020-00570-x |
| 893 | openalex | A framework for the implementation of the Sustainable Develo… | https://doi.org/10.1016/j.jclepro.2021.126915 |
| 894 | openalex | Improved models of care for cancer survivors | https://doi.org/10.1016/s0140-6736(22)00306-3 |
| 896 | openalex | 2021 EULAR recommendations regarding lifestyle behaviours an… | https://doi.org/10.1136/annrheumdis-2021-2220… |
| 900 | openalex | Sex and gender in neurodevelopmental conditions | https://doi.org/10.1038/s41582-023-00774-6 |
| 910 | openalex | Neurodiversity in higher education: a narrative synthesis | https://doi.org/10.1007/s10734-020-00513-6 |
| 915 | openalex | Gender equality and gender norms: framing the opportunities … | https://doi.org/10.1016/s0140-6736(19)30651-8 |
| 927 | openalex | Engineering precision nanoparticles for drug delivery | https://doi.org/10.1038/s41573-020-0090-8 |
| 937 | openalex | Reactive astrocyte nomenclature, definitions, and future dir… | https://doi.org/10.1038/s41593-020-00783-4 |
| 938 | openalex | Temporary reduction in daily global CO2 emissions during the… | https://doi.org/10.1038/s41558-020-0797-x |
| 939 | openalex | Long non-coding RNAs: definitions, functions, challenges and… | https://doi.org/10.1038/s41580-022-00566-8 |
| 940 | openalex | A hierarchical approach to defining marine heatwaves | https://doi.org/10.1016/j.pocean.2015.12.014 |
| 950 | openalex | Phylogenetic ctDNA analysis depicts early-stage lung cancer … | https://doi.org/10.1038/nature22364 |
| 951 | openalex | The 2020 report of The Lancet Countdown on health and climat… | https://doi.org/10.1016/s0140-6736(20)32290-x |
| 953 | openalex | Myeloid-derived suppressor cells in the era of increasing my… | https://doi.org/10.1038/s41577-020-00490-y |
| 959 | openalex | How to increase rural NEETs professional involvement in agri… | https://doi.org/10.1016/j.jrurstud.2020.02.00… |
| 964 | openalex | Community Learning Centres (CLCs) for Adult Learning and Edu… | https://doi.org/10.1007/s11159-022-09954-w |
| 987 | openalex | Using refined kano model and decision trees to discover lear… | https://doi.org/10.1007/s11042-021-11744-9 |
| 991 | openalex | Complexities of school to work transitions | https://doi.org/10.1007/s10671-017-9211-5 |
| 1004 | openalex | Meta-analysis and the science of research synthesis | https://doi.org/10.1038/nature25753 |
| 1012 | openalex | Politicizing energy justice and energy system transitions: F… | https://doi.org/10.1016/j.enpol.2017.06.014 |
| 1017 | openalex | Reskilling and Upskilling the Future-ready Workforce for Ind… | https://doi.org/10.1007/s10796-022-10308-y |
| 1020 | openalex | Interventions to reduce unnecessary caesarean sections in he… | https://doi.org/10.1016/s0140-6736(18)31927-5 |
| 1021 | openalex | How Blockchain can impact financial services – The overview,… | https://doi.org/10.1016/j.techfore.2020.12016… |
| 1025 | openalex | Shaped by their daughters: Executives, female socialization,… | https://doi.org/10.1016/j.jfineco.2017.09.003 |
| 1052 | openalex | A Brain Capital Grand Strategy: toward economic reimaginatio… | https://doi.org/10.1038/s41380-020-00918-w |
| 1056 | openalex | Employability prediction: a survey of current approaches, re… | https://doi.org/10.1007/s12652-021-03276-9 |
| 1071 | openalex | Finding Evolutionary Processes Hidden in Cryptic Species | https://doi.org/10.1016/j.tree.2017.11.007 |
| 1081 | openalex | A reconceptualization of fear of failure in entrepreneurship | https://doi.org/10.1016/j.jbusvent.2016.02.00… |
| 1086 | openalex | Environmental effects of ozone depletion, UV radiation and i… | https://doi.org/10.1039/c7pp90043k |
| 1088 | openalex | Semiconductor qubits in practice | https://doi.org/10.1038/s42254-021-00283-9 |
| 1091 | openalex | Integrated records of environmental change and evolution cha… | https://doi.org/10.1038/s41559-019-0821-6 |
| 1094 | openalex | Effects of aging on the male reproductive system | https://doi.org/10.1007/s10815-016-0663-y |
| 1098 | openalex | Clinical features and management of human monkeypox: a retro… | https://doi.org/10.1016/s1473-3099(22)00228-6 |
| 1111 | openalex | Improving Mental Health Services: A 50-Year Journey from Ran… | https://doi.org/10.1007/s10488-020-01065-8 |
| 1132 | openalex | Artificial intelligence and Machine Learning approaches in s… | https://doi.org/10.1016/j.bjpt.2024.101083 |
| 1137 | openalex | Mobile health technology combats COVID-19 in China | https://doi.org/10.1016/j.jinf.2020.07.024 |
| 1138 | openalex | Precision public health in the era of genomics and big data | https://doi.org/10.1038/s41591-024-03098-0 |
| 1150 | openalex | Microglia states and nomenclature: A field at its crossroads | https://doi.org/10.1016/j.neuron.2022.10.020 |
| 1154 | openalex | Method of the Year: spatially resolved transcriptomics | https://doi.org/10.1038/s41592-020-01033-y |
| 1159 | openalex | Artificial intelligence and big data in entrepreneurship: a … | https://doi.org/10.1007/s11187-019-00202-4 |
| 1175 | openalex | Intelligent recruitment: How to identify, select, and retain… | https://doi.org/10.1016/j.techfore.2021.12082… |
| 1187 | openalex | Semantic memory: A review of methods, models, and current ch… | https://doi.org/10.3758/s13423-020-01792-x |
| 1198 | openalex | Collaboration among recruiters and artificial intelligence: … | https://doi.org/10.1007/s10111-022-00716-0 |
| 1199 | openalex | Detection and moderation of detrimental content on social me… | https://doi.org/10.1007/s13278-022-00951-3 |
| 1204 | openalex | Natural experiments in leadership research: An introduction,… | https://doi.org/10.1016/j.leaqua.2019.101338 |
| 1211 | openalex | How safe is our reliance on AI, and should we regulate it? | https://doi.org/10.1007/s43681-020-00010-7 |
| 1223 | openalex | Participatory action research | https://doi.org/10.1038/s43586-023-00214-1 |
| 1225 | openalex | Fostering meaningful work in organizations: A multi-level re… | https://doi.org/10.1016/j.jvb.2018.07.004 |
| 1226 | openalex | Menstruation: science and society | https://doi.org/10.1016/j.ajog.2020.06.004 |
| 1237 | openalex | COVID-19 and Cancer: Current Challenges and Perspectives | https://doi.org/10.1016/j.ccell.2020.09.018 |
| 1244 | openalex | Future climate risk from compound events | https://doi.org/10.1038/s41558-018-0156-3 |
| 1245 | openalex | Bioplastics for a circular economy | https://doi.org/10.1038/s41578-021-00407-8 |
| 1253 | openalex | Pyroptosis versus necroptosis: similarities, differences, an… | https://doi.org/10.1038/s41418-018-0212-6 |
| 1270 | openalex | Learning analytics in European higher education—Trends and b… | https://doi.org/10.1016/j.compedu.2020.103933 |
| 1273 | openalex | Explainable AI and machine learning: performance evaluation … | https://doi.org/10.1007/s10639-022-11221-2 |
| 1327 | openalex | Using AI to Support Education for Collective Intelligence | https://doi.org/10.1007/s40593-024-00437-7 |
| 1343 | openalex | Functional neurological disorder: new subtypes and shared me… | https://doi.org/10.1016/s1474-4422(21)00422-1 |
| 1353 | openalex | Using chatbots to support student goal setting and social pr… | https://doi.org/10.1007/s12528-022-09338-x |
| 1368 | openalex | COVID-19 and digitalization: The great acceleration | https://doi.org/10.1016/j.jbusres.2021.08.011 |
| 1394 | openalex | Open artificial intelligence platforms in nursing education:… | https://doi.org/10.1016/j.nepr.2022.103537 |
| 1406 | openalex | Out of the laboratory and into the classroom: the future of … | https://doi.org/10.1007/s00146-020-01033-8 |
| 1415 | openalex | Nurturing care: promoting early childhood development | https://doi.org/10.1016/s0140-6736(16)31390-3 |
| 1418 | openalex | Smart wearable devices in cardiovascular care: where we are … | https://doi.org/10.1038/s41569-021-00522-7 |
| 1436 | openalex | An overview of and recommendations for more accessible digit… | https://doi.org/10.1038/s44159-021-00003-1 |
| 1452 | openalex | Priorities for cancer research in low- and middle-income cou… | https://doi.org/10.1038/s41591-022-01738-x |
| 1461 | openalex | Algorithms as work designers: How algorithmic management inf… | https://doi.org/10.1016/j.hrmr.2021.100838 |
| 1467 | openalex | Intensive care management of coronavirus disease 2019 (COVID… | https://doi.org/10.1016/s2213-2600(20)30161-2 |
| 1471 | openalex | ESPEN guideline on clinical nutrition and hydration in geria… | https://doi.org/10.1016/j.clnu.2018.05.024 |
| 1478 | openalex | Impact of COVID-19 pandemic on information management resear… | https://doi.org/10.1016/j.ijinfomgt.2020.1022… |
| 1481 | openalex | Early breast cancer: ESMO Clinical Practice Guidelines for d… | https://doi.org/10.1093/annonc/mdz173 |
| 1482 | openalex | Food allergy: A review and update on epidemiology, pathogene… | https://doi.org/10.1016/j.jaci.2017.11.003 |
| 1486 | openalex | KDIGO 2022 Clinical Practice Guideline for Diabetes Manageme… | https://doi.org/10.1016/j.kint.2022.06.008 |
| 1487 | openalex | Thyroid cancer: ESMO Clinical Practice Guidelines for diagno… | https://doi.org/10.1093/annonc/mdz400 |
| 1490 | openalex | Diagnosis and management of spinal muscular atrophy: Part 1:… | https://doi.org/10.1016/j.nmd.2017.11.005 |
| 1495 | openalex | Early breast cancer: ESMO Clinical Practice Guideline for di… | https://doi.org/10.1016/j.annonc.2023.11.016 |
| 1507 | openalex | EULAR recommendations for the management of ANCA-associated … | https://doi.org/10.1136/ard-2022-223764 |
| 1510 | openalex | Integrating Ethics and Career Futures with Technical Learnin… | https://doi.org/10.1007/s40593-022-00293-3 |
| 1514 | openalex | Integrated and patient-centred management of Parkinson's dis… | https://doi.org/10.1016/s1474-4422(20)30064-8 |
| 1520 | openalex | The contribution of organizational culture, structure, and l… | https://doi.org/10.1007/s10111-022-00714-2 |
| 1525 | openalex | Career transitions and employability | https://doi.org/10.1016/j.jvb.2020.103475 |
| 1535 | openalex | A review on sentiment analysis and emotion detection from te… | https://doi.org/10.1007/s13278-021-00776-6 |
| 1539 | openalex | European Resuscitation Council Guidelines 2021: Basic Life S… | https://doi.org/10.1016/j.resuscitation.2021.… |
| 1542 | openalex | Artificial Intelligence and the ‘Good Society’: the US, EU, … | https://doi.org/10.1007/s11948-017-9901-7 |
| 1543 | openalex | An overview of current applications, challenges, and future … | https://doi.org/10.1016/j.jhydrol.2016.03.026 |
| 1544 | openalex | Tackling the plastic problem: A review on perceptions, behav… | https://doi.org/10.1016/j.scitotenv.2019.02.4… |
| 1547 | openalex | A literature-based review on potentials and constraints in t… | https://doi.org/10.1016/j.jclepro.2018.07.102 |
| 1548 | openalex | Multidisciplinary research priorities for the COVID-19 pande… | https://doi.org/10.1016/s2215-0366(20)30168-1 |
| 1554 | openalex | The Lancet Psychiatry Commission: a blueprint for protecting… | https://doi.org/10.1016/s2215-0366(19)30132-4 |
| 1595 | openalex | The contingency theory of management accounting and control:… | https://doi.org/10.1016/j.mar.2016.02.001 |
| 1597 | openalex | Investigating the influence of the most commonly used extern… | https://doi.org/10.1016/j.chb.2016.05.014 |
| 1607 | crossref | D’Annunzio scolastico | https://doi.org/10.30687/ada/2421-292x/2022/0… |
| 1611 | crossref | Ischemia acuta di un arto: orientamento diagnostico, gestion… | https://doi.org/10.1016/s1634-7358(22)46544-2 |
| 1622 | crossref | Recensione: B. Borghi e F. Galletti Un’altra storia del Medi… | https://doi.org/10.60923/issn.2704-8217/23569 |
| 1627 | crossref | João Fabio Bertonha, Fascismo, antifascismo e gli italiani a… | https://doi.org/10.4000/diacronie.4644 |
| 1629 | crossref | DIDATTICA DELLA CHIMICA E TRASPOSIZIONE DIDATTICA Parte prim… | https://doi.org/10.1016/j.pisc.2016.03.010 |
| 1633 | crossref | Presentazione | https://doi.org/10.30687/2280-6792/2017/17/00… |
| 1635 | crossref | The School of Modern Languages of Barcelona University | https://doi.org/10.30687/2280-6792/2017/17/00… |

… e altri 95 record.

</details>

<details><summary>titolo tutto maiuscole (76)</summary>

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
| 103 | openalex | THE CEFR COMPANION VOLUME AND THE ACTION-ORIENTED APPROACH | https://doi.org/10.54103/2037-3597/19566 |
| 106 | openalex | INSEGNAMENTO LINGUISTICO ED EMERGENZA SANITARIA: RIFLESSIONI… | https://doi.org/10.13130/2037-3597/14972 |
| 121 | openalex | INTRODUZIONE | https://doi.org/10.54103/2037-3597/21969 |
| 138 | openalex | ANALIZZARE I MANUALI PER L’INSEGNAMENTO DELLE LINGUE: STRUME… | https://doi.org/10.13130/2037-3597/9871 |
| 157 | openalex | LE LINGUE DEI SEGNI NEL “VOLUME COMPLEMENTARE” E L’INSEGNAME… | https://doi.org/10.54103/2037-3597/19575 |
| 158 | openalex | IL DISCORSO ACCADEMICO SCRITTO DEGLI STUDENTI UNIVERSITARI N… | https://doi.org/10.13130/2037-3597/13743 |
| 165 | openalex | IL PROGETTO “IL PAESAGGIO LINGUISTICO TORINESE” | https://doi.org/10.54103/2037-3597/23879 |
| 170 | openalex | SPUNTI DI RIFLESSIONE SUL CURRICOLO VERTICALE DI EDUCAZIONE … | https://doi.org/10.54103/2037-3597/27848 |
| 171 | openalex | 1995-2015: 20 ANNI DI INSEGNAMENTO DELL’ITALIANO L2 IN CAMER… | https://doi.org/10.13130/2037-3597/6807 |
| 174 | openalex | LO SVILUPPO DEI MARCATORI DISCORSIVI NELLE INTERLINGUE DI AP… | https://doi.org/10.54103/2037-3597/21939 |
| 175 | openalex | “CHI HA LINGUA IN BOCCA, PUÒ ANDAR PER TUTTO”: STUDENTI UNIV… | https://doi.org/10.54103/2037-3597/29100 |
| 177 | openalex | LO SPAZIO DELL'ASSENZA: GEOGRAFIA E DIDATTICA A DISTANZA DI … | https://doi.org/10.19246/docugeo2281-7549/202… |
| 178 | openalex | I MARCATORI DEL DISCORSO PER LA DIDATTICA DELL’ITALIANO L2: … | https://doi.org/10.54103/2037-3597/18171 |
| 186 | openalex | L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIOR… | https://doi.org/10.13130/2037-3597/13894 |
| 203 | openalex | TEMPO E ASPETTO NELLE INTERLINGUE DI APPRENDENTI DI ITALIANO… | https://doi.org/10.54103/2037-3597/21935 |
| 204 | openalex | L’ESTATE DELLA "PORTIERA": POLEMICHE SUL LINGUAGGIO DI GENER… | https://doi.org/10.13130/2532-1803/12403 |
| 401 | openalex | EDUCATIONAL CHALLENGES IN 21ST CENTURY AND SUSTAINABLE DEVEL… | https://doi.org/10.17509/jsder.v2i1.12266 |
| 1117 | openalex | APPLICATION OF EYE-TRACKING TECHNOLOGY DUAL EYE TRACKING (DU… | https://doi.org/10.61365/forum.2023.078 |
| 1276 | openalex | ARTIFICIAL INTELLIGENCE IN BUSINESS AND ECONOMICS RESEARCH: … | https://doi.org/10.3846/jbem.2020.13641 |
| 1323 | openalex | LEGAL EDUCATION IN THE 21ST CENTURY AND THE ARTIFICIAL INTEL… | https://doi.org/10.12662/2447-6641oj.v19i31.p… |
| 1586 | openalex | QUALITATIVE RESEARCH METHODOLOGY IN SOCIAL SCIENCES AND RELA… | https://doi.org/10.26458/jedep.v7i1.571 |
| 1631 | crossref | DALLA CITIZEN SCIENCE ALLA DIDATTICA DELLA (SOCIO)LINGUISTIC… | https://doi.org/10.54103/2037-3597/30483 |
| 1647 | crossref | ESEMPI DI DIDATTICA MULTIMEDIALE | https://doi.org/10.54103/2037-3597/19663 |
| 1655 | crossref | IL PAESAGGIO LINGUISTICO PER LE COMPETENZE DIGITALI: | https://doi.org/10.54103/2037-3597/23870 |
| 1664 | crossref | O PENSAMENTO FORMATIVO NOS ESCRITOS ÉTICOS DE NOVACIANO FORM… | https://doi.org/10.25247/paralellus.2025.v16n… |
| 1668 | crossref | PESQUISA EM DIDÁTICA NA EDUCAÇÃO FÍSICA DIDACTIC RESEARCH IN… | https://doi.org/10.51283/rc.29.e20424 |
| 1676 | crossref | O ESTUDANTE, O DOCENTE (OU TUTOR) E O CURSO DE EAD THE STUDE… | https://doi.org/10.51891/rease.v12i3.24673 |
| 1682 | crossref | FRAGMENTAÇÃO DA IDENTIDADE DOCENTE NA EAD: REFLEXÕES SOBRE A… | https://doi.org/10.22410/issn.1983-0378.v46i2… |
| 1700 | crossref | O TRIPÉ DO ENSINO A DISTÂNCIA: CONEXÃO ENTRE ESTUDANTE, DOCE… | https://doi.org/10.51891/rease.v11i4.18718 |
| 1701 | crossref | VISITA TÉCNICA EXTENSIONISTA À USINA DE ITAIPU:  O PROJETO T… | https://doi.org/10.21680/2178-6054.2024v18n2i… |
| 1707 | crossref | COLABORAÇÃO, FORMAÇÃO DOCENTE E PRODUÇÃO DE CONHECIMENTO EM … | https://doi.org/10.31496/rpd.v16i35.1085 |
| 1719 | crossref | CAPABLE IMPLEMENTATION: PROGRESS AND BARRIERS | https://doi.org/10.1093/geroni/igac059.1295 |
| 1722 | crossref | DRIVERS AND RESTRAINERS OF CAPABLE DISSEMINATION | https://doi.org/10.1093/geroni/igac059.1296 |
| 1733 | crossref | UNDERSTANDING POTENTIAL INVOLVEMENT OF CARE PARTNERS IN CAPA… | https://doi.org/10.1093/geroni/igac059.1297 |
| 1751 | openalex | PAROLE, LINGUE E ALFABETI NELLA CLASSE MULTICULTURALE | https://doi.org/10.13130/2037-3597/2283 |
| 1759 | openalex | IL CARAP, UN QUADRO DI RIFERIMENTO PER GLI APPROCCI PLURALI … | https://doi.org/10.13130/2037-3597/2823 |
| 1794 | openalex | L’EDUCAZIONE PLURILINGUE E GLI ATTEGGIAMENTI DEGLI INSEGNANT… | https://doi.org/10.13130/2037-3597/5038 |
| 1796 | openalex | COSTRUIRE TESTI, STRUTTURARE CONVERSAZIONI: LA DIDATTICA DEI… | https://doi.org/10.13130/2037-3597/1229 |
| 1823 | openalex | RESILIENZA E REGOLAZIONE DELLE EMOZIONI. UN APPROCCIO MULTIM… | http://hdl.handle.net/10281/7893 |
| 1836 | openalex | DIDATTICA PROCESS DRAMA: PRINCIPI DI BASE, ESTETICA E COINVO… | https://doi.org/10.13130/2037-3597/1243 |
| 1838 | openalex | GUIDA PER LO SVILUPPO E L’ATTUAZIONE DI CURRICOLI PER UNA ED… | https://doi.org/10.13130/2037-3597/1532 |
| 1842 | openalex | NARRAZIONE, APPRENDIMENTO E IDENTITÀ CULTURALE NELLA CLASSE … | https://doi.org/10.13130/2037-3597/6804 |
| 1846 | openalex | IL PARLATO IN (ITALIANO) L2: ASPETTI PRAGMATICI E PROSODICI | https://doi.org/10.13130/2037-3597/7583 |
| 1870 | openalex | LA MOTIVAZIONE NEGLI APPRENDIMENTI LINGUISTICI: APPROCCI TEO… | https://doi.org/10.13130/2037-3597/2267 |
| 1876 | openalex | LO SVILUPPO PROFESSIONALE DELL’EDUCATORE LINGUISTICO INCLUSI… | https://doi.org/10.54103/2037-3597/20431 |
| 1878 | openalex | «È COME LEGGERE SOTTO L’EFFETTO DI SOSTANZE ALCOLICHE». LA D… | https://doi.org/10.54103/2037-3597/20430 |
| 1898 | openalex | TRADUZIONE, ADATTAMENTO E VALIDAZIONE DI UN QUESTIONARIO SU … | https://doi.org/10.54103/2037-3597/17137 |
| 1899 | openalex | AUTONOMIA NELL’APPRENDIMENTO DELLE LINGUE STRANIERE. UNA REV… | https://doi.org/10.54103/2037-3597/21949 |
| 1911 | openalex | L’APPROCCIO ORIENTATO ALL’AZIONE DEL “QUADRO COMUNE EUROPEO … | https://doi.org/10.54103/2037-3597/20444 |
| 1924 | openalex | BITCOIN - THE RESERVE CURRENCY OR INVESTMENT OPPORTUNITIES? | https://doi.org/10.32054/2499-1848-2019-1-5 |
| 1927 | openalex | “LE PAROLE DEL FASTIDIO”: COMUNICAZIONE EMPATICA E COMPETENZ… | https://doi.org/10.54103/2037-3597/20433 |
| 1944 | openalex | LA TRANSIZIONE IN UN ATENEO ITALIANO: UN PROGETTO SPERIMENTA… | https://doi.org/10.54103/2037-3597/27901 |
| 1955 | openalex | IL RUOLO DEI PATTI TERRITORIALI NELL’AVVICINARE LA SCUOLA AL… | https://hdl.handle.net/11393/378210 |
| 1960 | openalex | IPERTENSIONE IN BAMBINI ED ADOLESCENTI AFFETTI DA DIABETE DI… | http://hdl.handle.net/11380/1154468 |
| 1968 | openalex | CONSEGUENZE METABOLICHE A BREVE E LUNGO TERMINE IN PAZIENTI … | http://hdl.handle.net/11380/1156524 |
| 2008 | openalex | STORIES OF RESTART:HOW ADULTS COPE WITH UNEMPLOYMENT | https://doi.org/10.30557/mt00295 |
| 2048 | openalex | GIFTEDNESS E LINGUE STRANIERE ALL’UNIVERSITÀ: RIFLESSIONI PR… | https://doi.org/10.54103/2037-3597/23853 |
| 2089 | openalex | NON SOLO LINGUA. I CORSI DI ITALIANO L2 PER DONNE MIGRANTI T… | https://doi.org/10.13130/2037-3597/1919 |
| 2100 | openalex | FORMARE I DOCENTI DI LINGUA: È POSSIBILE CAPOVOLGERE LO SCHE… | https://doi.org/10.13130/2037-3597/15851 |
| 2124 | openalex | UN LASCIAPASSARE PER L’ITALIA. LA LEGGE MARONI E L’OBBLIGO D… | https://doi.org/10.13130/2037-3597/1228 |
| 2382 | openalex | LA PLURIMOBILITÀ IN CONTESTO MIGRATORIO E I SUOI EFFETTI SUL… | https://doi.org/10.54103/2037-3597/32005 |

</details>

<details><summary>titolo troppo corto (41)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 121 | openalex | INTRODUZIONE | https://doi.org/10.54103/2037-3597/21969 |
| 386 | openalex | Metastasis | https://doi.org/10.1016/j.cell.2023.03.003 |
| 403 | openalex | Whitened Résumés | https://doi.org/10.1177/0001839216639577 |
| 508 | openalex | Resilience (Republished) | https://doi.org/10.5751/es-09088-210444 |
| 612 | openalex | Dental caries | https://doi.org/10.1038/nrdp.2017.30 |
| 645 | openalex | The<i>Gaia</i>mission | https://doi.org/10.1051/0004-6361/201629272 |
| 852 | openalex | Abusive Supervision | https://doi.org/10.1146/annurev-orgpsych-0410… |
| 866 | openalex | Digital Literacy | https://doi.org/10.4018/ijt.20200701.oa1 |
| 889 | openalex | Attention-deficit/hyperactivity disorder | https://doi.org/10.1038/s41572-024-00495-0 |
| 1001 | openalex | Ordoliberalism Revisited | https://doi.org/10.15826/csp.2022.6.1.161 |
| 1102 | openalex | Computational Linguistics | https://doi.org/10.31695/ijasre.2024.1.1 |
| 1147 | openalex | Digital Economics | https://doi.org/10.1257/jel.20171452 |
| 1210 | openalex | Corporate Culture | https://doi.org/10.1146/annurev-financial-092… |
| 1249 | openalex | Hydrogel bioelectronics | https://doi.org/10.1039/c8cs00595h |
| 1363 | openalex | Network Agency | https://doi.org/10.5465/annals.2019.0037 |
| 1477 | openalex | Generative AI | https://doi.org/10.1007/s12599-023-00834-7 |
| 1532 | openalex | Foodborne pathogens | https://doi.org/10.3934/microbiol.2017.3.529 |
| 1581 | openalex | Reconsidering Self-Moderation | https://doi.org/10.1145/3415178 |
| 1607 | crossref | D’Annunzio scolastico | https://doi.org/10.30687/ada/2421-292x/2022/0… |
| 1633 | crossref | Presentazione | https://doi.org/10.30687/2280-6792/2017/17/00… |
| 1652 | crossref | Superbonus competenze | https://doi.org/10.17454/ardeth10-11.15 |
| 1671 | crossref | Editorial | https://doi.org/10.59471/debate2026335 |
| 1673 | crossref | Notas | https://doi.org/10.59471/debate201984 |
| 1684 | crossref | Ponencia siete | https://doi.org/10.15765/poli.v1i675.1880 |
| 1713 | crossref | Delta Smelt | https://doi.org/10.1002/fsh.10796 |
| 1714 | crossref | Prednisolone | https://doi.org/10.1007/s40278-022-13890-5 |
| 1715 | crossref | Prednisone | https://doi.org/10.1007/s40278-022-12300-1 |
| 1716 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-17625-4 |
| 1721 | crossref | Secukinumab | https://doi.org/10.1007/s40278-022-11565-7 |
| 1724 | crossref | Warfarin | https://doi.org/10.1007/s40278-022-10111-x |
| 1725 | crossref | Corrigendum | https://doi.org/10.1177/01461672211073150 |
| 1726 | crossref | Fluorouracil/folinic-acid/oxaliplatin | https://doi.org/10.1007/s40278-022-07993-8 |
| 1727 | crossref | Tozinameran | https://doi.org/10.1007/s40278-022-08670-0 |
| 1729 | crossref | Prednisolone-acetate | https://doi.org/10.1007/s40278-022-10753-7 |
| 1731 | crossref | Pembrolizumab | https://doi.org/10.1007/s40278-022-15218-6 |
| 1736 | crossref | Ipilimumab/nivolumab/pembrolizumab | https://doi.org/10.1007/s40278-022-20199-y |
| 1737 | crossref | Levothyroxine sodium/pembrolizumab | https://doi.org/10.1007/s40278-022-16615-8 |
| 1738 | crossref | Ponatinib/prednisone/triamcinolone | https://doi.org/10.1007/s40278-022-11917-4 |
| 2002 | openalex | Numero Integrale | https://doi.org/10.4081/scenario.2020.458 |
| 2073 | openalex | Didattica | https://hdl.handle.net/11585/1051010 |
| 2359 | crossref | Margottini, Jacopo | https://doi.org/10.1093/benz/9780199773787.ar… |

</details>

<details><summary>autori mancanti (31)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 0 | openalex | QUADRO COMUNE EUROPEO DI RIFERIMENTO PER LE LINGUE: APPRENDI… | https://doi.org/10.54103/2037-3597/17187 |
| 608 | openalex | KDIGO 2017 Clinical Practice Guideline Update for the Diagno… | https://doi.org/10.1016/j.kisu.2017.04.001 |
| 1671 | crossref | Editorial | https://doi.org/10.59471/debate2026335 |
| 1713 | crossref | Delta Smelt | https://doi.org/10.1002/fsh.10796 |
| 1714 | crossref | Prednisolone | https://doi.org/10.1007/s40278-022-13890-5 |
| 1715 | crossref | Prednisone | https://doi.org/10.1007/s40278-022-12300-1 |
| 1716 | crossref | Multiple drugs | https://doi.org/10.1007/s40278-022-17625-4 |
| 1718 | crossref | Rechtsbeschwerdebefugnis gegen Zurückweisung der Erstbeschwe… | https://doi.org/10.9785/mdtr-2022-760549 |
| 1721 | crossref | Secukinumab | https://doi.org/10.1007/s40278-022-11565-7 |
| 1724 | crossref | Warfarin | https://doi.org/10.1007/s40278-022-10111-x |
| 1725 | crossref | Corrigendum | https://doi.org/10.1177/01461672211073150 |
| 1726 | crossref | Fluorouracil/folinic-acid/oxaliplatin | https://doi.org/10.1007/s40278-022-07993-8 |
| 1727 | crossref | Tozinameran | https://doi.org/10.1007/s40278-022-08670-0 |
| 1729 | crossref | Prednisolone-acetate | https://doi.org/10.1007/s40278-022-10753-7 |
| 1731 | crossref | Pembrolizumab | https://doi.org/10.1007/s40278-022-15218-6 |
| 1736 | crossref | Ipilimumab/nivolumab/pembrolizumab | https://doi.org/10.1007/s40278-022-20199-y |
| 1737 | crossref | Levothyroxine sodium/pembrolizumab | https://doi.org/10.1007/s40278-022-16615-8 |
| 1738 | crossref | Ponatinib/prednisone/triamcinolone | https://doi.org/10.1007/s40278-022-11917-4 |
| 1741 | crossref | Linee Guida AIRO-AIRB 2018: Neoplasie della Vescica | https://doi.org/10.1177/0300891618766104 |
| 1742 | crossref | Linee guida Carcinoma della Prostata - AIRO, 2016 | https://doi.org/10.5301/tj.2016.15934 |
| 1784 | openalex |  | https://library.oapen.org/handle/20.500.12657… |
| 1863 | openalex | New Frontiers of Job Insecurity | https://directory.doabooks.org/handle/20.500.… |
| 1963 | openalex | The New World | https://edizionicafoscari.it/en/edizioni4/lib… |
| 1974 | openalex | Dialoghi con Luigi Mariucci | https://directory.doabooks.org/handle/20.500.… |
| 1979 | openalex | Eccellenze cafoscarine nella storia del Dipartimento di Econ… | https://edizionicafoscari.it/en/edizioni4/lib… |
| 2005 | openalex | Dimensione didattica, tecnologica e organizzativa. La costru… | http://library.oapen.org/handle/20.500.12657/… |
| 2150 | eric | Career Readiness in the Pandemic: Insights from New Internat… | https://doi.org/10.1787/8b1215dc-en |
| 2169 | eric | How Well Prepared Are Upper Secondary Students to Succeed in… | https://doi.org/10.1787/8c3608e1-en |
| 2359 | crossref | Margottini, Jacopo | https://doi.org/10.1093/benz/9780199773787.ar… |
| 2371 | crossref | Landslide Science and Practice | https://doi.org/10.1007/978-3-642-31427-8 |
| 2374 | crossref | Inside Risk: A Strategy for Sustainable Risk Mitigation | https://doi.org/10.1007/978-88-470-1842-6 |

</details>

<details><summary>abstract corto (<80 char) (30)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 14 | openalex | Sustainability mindset: a challenge for educational professi… | https://doi.org/10.36253/form-11549 |
| 23 | openalex | PSICOLOGIA DELLE MENTI ASSOCIATE - Le letture di Carlo Catta… | https://doi.org/10.4081/memo.2016.239 |
| 27 | openalex | RICERCA LINGUISTICA E IMPEGNO CIVILE IN TULLIO DE MAURO: UN … | https://doi.org/10.13130/2037-3597/8801 |
| 113 | openalex | La gestione operativa di un ecosistema: la Palude di Torre F… | https://doi.org/10.4081/nhs.2021.522 |
| 121 | openalex | INTRODUZIONE | https://doi.org/10.54103/2037-3597/21969 |
| 135 | openalex | Co-creare prodotti e processi con i clienti: i servizi degli… | https://doi.org/10.7433/s98.2015.18 |
| 140 | openalex | Verso la professione psicologica, tra confini incerti e tras… | https://doi.org/10.1421/88367 |
| 188 | openalex | Linee guida ESC/ERS 2022 per la diagnosi e il trattamento de… | https://doi.org/10.1714/4014.39906 |
| 191 | openalex | COVID-19: LA DECISIONE CLINICA IN CONDIZIONI DI CARENZA DI R… | https://doi.org/10.4081/scenario.2020.444 |
| 588 | openalex | 2021 ESC/EACTS Guidelines for the management of valvular hea… | https://doi.org/10.1093/eurheartj/ehab395 |
| 1268 | openalex | The Lancet Public Health Commission on gambling | https://doi.org/10.1016/s2468-2667(24)00167-1 |
| 1706 | crossref | Inforgrafía estado de alarma y derechos \| COVID-19 | https://doi.org/10.7203/clinicajuridica.17401 |
| 1744 | crossref | Linee Guida per La Calcolosi: Commento | https://doi.org/10.33393/gcnd.2014.903 |
| 1779 | openalex | Le prospettive occupazionali della green economy tra mito e … | http://hdl.handle.net/11380/744658 |
| 1785 | openalex | Management della scienza e trasferimento di conoscenza | https://doi.org/10.19245/25.05.bs.084 |
| 1812 | openalex | Dalla produzione automatizzata agli ambienti tecnologicament… | https://doi.org/10.3280/so2014-001001 |
| 1833 | openalex | Migranti, biopolitiche e sanità. Pratiche d'accesso all'assi… | https://doi.org/10.32054/2499-1848-2016-2-6 |
| 1846 | openalex | IL PARLATO IN (ITALIANO) L2: ASPETTI PRAGMATICI E PROSODICI | https://doi.org/10.13130/2037-3597/7583 |
| 1856 | openalex | Comunità urbane e rurali nella Sardegna punica di Età Elleni… | http://hdl.handle.net/10550/37571 |
| 1908 | openalex | Menegale, M. (2015). &lt;em&gt;Apprendimento linguistico: un… | https://doi.org/10.14277/2280-6792/el.le-4-2-… |
| 1918 | openalex | Servizi di tutorato didattico e Obblighi Formativi Aggiuntiv… | http://hdl.handle.net/11590/292508 |
| 1933 | openalex | Life skills and human transitions | https://doi.org/10.36253/form-14130 |
| 1948 | openalex | Il ruolo delle Università a favore dei tutori volontari di m… | https://doi.org/10.19241/lll.v15i33.149 |
| 1990 | openalex | Orientare e orientarsi. Dispositivi ed esperienze per l’educ… | http://hdl.handle.net/10446/121320 |
| 2002 | openalex | Numero Integrale | https://doi.org/10.4081/scenario.2020.458 |
| 2067 | openalex | Sinergie istituzionali per l’orientamento: il laboratorio di… | https://hdl.handle.net/10281/616424 |
| 2095 | openalex | L’Apprendistato in Alto Adige. Presentazione e valutazione c… | http://hdl.handle.net/10446/184516 |
| 2109 | openalex | Il diritto penale nelle società multiculturali: i reati cult… | https://doi.org/10.4067/s0718-339920110002000… |
| 2112 | openalex | Approccio metodologico in antropologia nell'analisi dei sist… | https://doi.org/10.32054/2499-1848-2015-1-3 |
| 2373 | crossref | [Much ado about something: the misterious &lt;i&gt;brontídi&… | https://doi.org/10.7343/as-2024-844 |

</details>

<details><summary>DOI mancante (8)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 197 | openalex | Nuovi dati d’archivio e nuove evidenze archeologiche sulla n… |  |
| 1763 | openalex | Proposta di Piano Nazionale Integrato per l'Energia ed il Cl… |  |
| 1861 | openalex | Pubblicare uno scavo all’epoca di YouTube: comunicazione arc… |  |
| 1869 | openalex | Educazione interculturale e apprendimento cooperativo: teori… |  |
| 1872 | openalex | Note sulla scuola del 21°secolo: il concetto di scuola 2.0 e… |  |
| 1930 | openalex | Nuovi paradigmi formativi per una nuova integrazione tra scu… |  |
| 2025 | openalex | Il punto di vista dei bambini nei processi di affidamento fa… |  |
| 2101 | openalex | Aspetti strategici, motivazionali ed emotivi e successo acca… |  |

</details>

<details><summary>probabile editoriale/errata/recensione (4)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 1188 | openalex | Special Issue Editorial: Artificial Intelligence in Organiza… | https://doi.org/10.17705/1jais.00662 |
| 1671 | crossref | Editorial | https://doi.org/10.59471/debate2026335 |
| 1725 | crossref | Corrigendum | https://doi.org/10.1177/01461672211073150 |
| 1946 | openalex | Nota editoriale. “Ricucire” prassi e teoria del diritto: spu… | https://dialnet.unirioja.es/servlet/oaiart?co… |

</details>

<details><summary>titolo vuoto (1)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 1784 | openalex |  | https://library.oapen.org/handle/20.500.12657… |

</details>

## Fase 3 — Categorizzazione

Articoli classificati: **533** (selezione: relevance >= 2, doppioni esclusi)  
Non classificabili dal modello (`n/d`): **3**  

### Metodologia

| Codice | N | % |
|---|---|---|
| M1 | 194 | 36.4% |
| M2 | 149 | 28.0% |
| M6 | 81 | 15.2% |
| M3 | 61 | 11.4% |
| M8 | 59 | 11.1% |
| M5 | 39 | 7.3% |
| M4 | 30 | 5.6% |
| M7 | 25 | 4.7% |

### Temi

| Codice | N | % |
|---|---|---|
| T3 | 313 | 58.7% |
| T1 | 197 | 37.0% |
| T2 | 106 | 19.9% |
| T7 | 102 | 19.1% |
| T5 | 84 | 15.8% |
| T11 | 45 | 8.4% |
| T4 | 36 | 6.8% |
| T10 | 18 | 3.4% |
| T9 | 15 | 2.8% |
| T12 | 12 | 2.3% |
| T6 | 9 | 1.7% |
| T8 | 9 | 1.7% |

> I codici (M*, T*) sono assegnati dalla fase di discovery e valgono solo all'interno di questo dataset. Definizioni complete in `results_tutte_le_ricerche_complete.categories.json`.

## Classifiche degli articoli pertinenti (relevance >= 3)

Articoli pertinenti al netto dei doppioni: **394**

### Per pertinenza (primi 25)

1. Makarova, E., Aeschlimann, B., & Herzog, W. (2019). The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations. *Frontiers in Education*. https://doi.org/10.3389/feduc.2019.00060  
  <sub>relevance 5/5 · 495 citazioni · metodologia: M6 · temi: T1, T2</sub>
2. Guleria, P., & Sood, M. (2022). Explainable AI and machine learning: performance evaluation and explainability of classifiers on educational data mining inspired career counseling. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11221-2  
  <sub>relevance 5/5 · 161 citazioni · metodologia: M2 · temi: T1, T3</sub>
3. Jiang, Z., Wang, Y., Li, W., Peng, K. Z., & Wu, C. (2022). Career proactivity: A bibliometric literature review and a future research agenda. *Applied Psychology*. https://doi.org/10.1111/apps.12442  
  <sub>relevance 5/5 · 102 citazioni · metodologia: M2, M5 · temi: T3, T7</sub>
4. Udayar, S., Fiori, M., Thalmayer, A. G., & Rossier, J. (2018). Investigating the link between trait emotional intelligence, career indecision, and self-perceived employability: The role of career adaptability. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2018.06.046  
  <sub>relevance 5/5 · 90 citazioni · metodologia: M3 · temi: T3</sub>
5. Lam, M. C., & Santos, A. (2017). The Impact of a College Career Intervention Program on Career Decision Self-Efficacy, Career Indecision, and Decision-Making Difficulties. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714539  
  <sub>relevance 5/5 · 89 citazioni · metodologia: M8 · temi: T3</sub>
6. Levin, N., Braunstein‐Bercovitz, H., Lipshits‐Braziler, Y., Gati, I., & Rossier, J. (2019). Testing the structure of the Career Decision-Making Difficulties Questionnaire across country, gender, age, and decision status. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2019.103365  
  <sub>relevance 5/5 · 77 citazioni · metodologia: M2 · temi: T3</sub>
7. Park, I., Kim, M., Kwon, S., & Lee, H. (2018). The Relationships of Self-Esteem, Future Time Perspective, Positive Affect, Social Support, and Career Decision: A Longitudinal Multilevel Study. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2018.00514  
  <sub>relevance 5/5 · 76 citazioni · metodologia: M3, M6 · temi: T3</sub>
8. Parmentier, M., Pirsoul, T., & Nils, F. (2019). Examining the impact of emotional intelligence on career adaptability: A two-wave cross-lagged study. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2019.05.052  
  <sub>relevance 5/5 · 73 citazioni · metodologia: M3 · temi: T2, T3</sub>
9. Zou, R., Zeb, S., Nisar, F., Yasmin, F., Poulová, P., & Haider, S. A. (2022). The Impact of Emotional Intelligence on Career Decision-Making Difficulties and Generalized Self-Efficacy Among University Students in China. *Psychology Research and Behavior Management*. https://doi.org/10.2147/prbm.s358742  
  <sub>relevance 5/5 · 68 citazioni · metodologia: M3 · temi: T3</sub>
10. Atitsogbe, K. A., Moumoula, I. A., Rochat, S., Antonietti, J., & Rossier, J. (2018). Vocational interests and career indecision in Switzerland and Burkina Faso: Cross-cultural similarities and differences. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2018.04.002  
  <sub>relevance 5/5 · 64 citazioni · metodologia: M2 · temi: T3</sub>
11. Ebenehi, A. S., Rashid, A. M., & Bakar, A. R. (2016). Predictors of Career Adaptability Skill among Higher Education Students in Nigeria. *International Journal for Research in Vocational Education and Training*. https://doi.org/10.13152/ijrvet.3.3.3  
  <sub>relevance 5/5 · 55 citazioni · metodologia: M6 · temi: T3</sub>
12. Storme, M., Çelik, P., & Myszkowski, N. (2017). Career Decision Ambiguity Tolerance and Career Decision-Making Difficulties in a French Sample: The Mediating Role of Career Decision Self-Efficacy. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717748958  
  <sub>relevance 5/5 · 54 citazioni · metodologia: M3 · temi: T3</sub>
13. Suryadi, B., Sawitri, D. R., Hayat, B., & Putra, M. D. K. (2020). The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students. *International Journal of Instruction*. https://doi.org/10.29333/iji.2020.1324a  
  <sub>relevance 5/5 · 54 citazioni · metodologia: M6, M8 · temi: T3</sub>
14. Humayon, A. A., Raza, S., Khan, R. A., & Ansari, N. U. A. (2018). Effect of Family Influence, Personal Interest and Economic Considerations on Career Choice amongst Undergraduate Students in Higher Educational Institutions of Vehari, Pakistan. *International Journal of Organizational Leadership*. https://doi.org/10.33844/ijol.2018.60333  
  <sub>relevance 5/5 · 54 citazioni · metodologia: M6 · temi: T3</sub>
15. Zhang, Y. C., Zhou, N., Cao, H., Liang, Y., Yu, S., Li, J., Deng, L., Sun, R., Wu, Q., Li, P., Xiong, Q., Nie, R., & Fang, X. (2019). Career-Specific Parenting Practices and Career Decision-Making Self-Efficacy Among Chinese Adolescents: The Interactive Effects of Parenting Practices and the Mediating Role of Autonomy. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2019.00363  
  <sub>relevance 5/5 · 53 citazioni · metodologia: M3 · temi: T3</sub>
16. Zhang, Z., Yu, X., & Liu, X. (2022). Do I decide my career? Linking career stress, career exploration, and future work self to career planning or indecision. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2022.997984  
  <sub>relevance 5/5 · 51 citazioni · metodologia: M3 · temi: T3</sub>
17. Daryanto, T., Ding, X., Wilhelm, L., Stil, S., Knutsen, K. M., & Rho, E. H. R. (2025). Conversate: Supporting Reflective Learning in Interview Practice Through Interactive Simulation and Dialogic Feedback. *Proceedings of the ACM on Human-Computer Interaction*. https://doi.org/10.1145/3701188  
  <sub>relevance 5/5 · 30 citazioni · metodologia: M3 · temi: T1, T3</sub>
18. Pavlova, M., Lee, J. C., & Maclean, R. (2017). Complexities of school to work transitions. *Educational Research for Policy and Practice*. https://doi.org/10.1007/s10671-017-9211-5  
  <sub>relevance 5/5 · 21 citazioni · metodologia: M1 · temi: T3, T7</sub>
19. Fagioli, S. (2019). Orientamento universitario in itinere: principali modalità e strumenti. *ECPS, Journal of educational cultural and psychological studies, The series*. https://doi.org/10.7359/892-2019-fagi  
  <sub>relevance 5/5 · 5 citazioni · metodologia: M1 · temi: T3</sub>
20. Savickas, M. L., Nota, L., Rossier, J., Dauwalder, J., Duarte, E., Guichard, J., Soresi, S., Esbroeck, R. V., & Vianen, A. R. V. (2010). Life design: Un paradigma per la costruzione della vita professionale nel XXI secolo. *IRIS*. https://iris.unil.ch/handle/iris/191260  
  <sub>relevance 5/5 · 5 citazioni · metodologia: M1 · temi: T3, T7</sub>
21. Federighi, P., Gobbo, G. D., & Frison, D. (2021). Un dispositivo di self-directed guidance per orientare alle professioni educative. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11488  
  <sub>relevance 5/5 · 5 citazioni · metodologia: M8 · temi: T3</sub>
22. Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48  
  <sub>relevance 5/5 · 4 citazioni · metodologia: M4 · temi: T3, T4, T2</sub>
23. Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805  
  <sub>relevance 5/5 · 4 citazioni · metodologia: M4, M6 · temi: T3, T1</sub>
24. Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530  
  <sub>relevance 5/5 · 4 citazioni · metodologia: M1 · temi: T3, T7</sub>
25. Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484  
  <sub>relevance 5/5 · 4 citazioni · metodologia: M8 · temi: T3</sub>

### Per citazioni ricevute (primi 25)

1. Spurk, D., Hirschi, A., Wang, M., Valero, D. C., & Kauffeld, S. (2020). Latent profile analysis: A review and “how to” guide of its application within vocational behavior research. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103445  
  <sub>relevance 4/5 · 1865 citazioni · metodologia: M2 · temi: T1</sub>
2. Brougham, D., & Haar, J. (2017). Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Employees’ perceptions of our future workplace. *Journal of Management & Organization*. https://doi.org/10.1017/jmo.2016.55  
  <sub>relevance 3/5 · 961 citazioni · metodologia: M3, M6 · temi: T1, T2</sub>
3. Vos, A. D., Heijden, B. V. D., & Akkermans, J. (2018). Sustainable careers: Towards a conceptual model. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2018.06.011  
  <sub>relevance 3/5 · 812 citazioni · metodologia: M1 · temi: T7</sub>
4. Ferrel, M., & Ryan, J. (2020). The Impact of COVID-19 on Medical Education. *Cureus*. https://doi.org/10.7759/cureus.7492  
  <sub>relevance 3/5 · 701 citazioni · metodologia: M1 · temi: T3</sub>
5. Hanushek, E. A., Schwerdt, G., Woessmann, L., & Zhang, L. (2016). General Education, Vocational Education, and Labor-Market Outcomes over the Lifecycle. *The Journal of Human Resources*. https://doi.org/10.3368/jhr.52.1.0415-7074r  
  <sub>relevance 4/5 · 667 citazioni · metodologia: M2 · temi: T3, T7</sub>
6. Knekta, E., Runyon, C., & Eddy, S. L. (2019). One Size Doesn’t Fit All: Using Factor Analysis to Gather Validity Evidence When Using Surveys in Your Research. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.18-04-0064  
  <sub>relevance 4/5 · 626 citazioni · metodologia: M1, M2 · temi: T1</sub>
7. Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090  
  <sub>relevance 3/5 · 602 citazioni · metodologia: M1 · temi: T3, T7</sub>
8. Estrada, M., Hernandez, P. R., & Schultz, P. W. (2018). A Longitudinal Study of How Quality Mentorship and Research Experience Integrate Underrepresented Minorities into STEM Careers. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.17-04-0066  
  <sub>relevance 3/5 · 506 citazioni · metodologia: M2, M8 · temi: T1, T5</sub>
9. Makarova, E., Aeschlimann, B., & Herzog, W. (2019). The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations. *Frontiers in Education*. https://doi.org/10.3389/feduc.2019.00060  
  <sub>relevance 5/5 · 495 citazioni · metodologia: M6 · temi: T1, T2</sub>
10. Stambulova, N., Ryba, T. V., & Henriksen, K. (2020). Career development and transitions of athletes: the International Society of Sport Psychology Position Stand Revisited. *International Journal of Sport and Exercise Psychology*. https://doi.org/10.1080/1612197x.2020.1737836  
  <sub>relevance 3/5 · 400 citazioni · metodologia: M1 · temi: T3, T7</sub>
11. Akkermans, J., & Tims, M. (2016). Crafting your Career: How Career Competencies Relate to Career Success via Job Crafting. *Applied Psychology*. https://doi.org/10.1111/apps.12082  
  <sub>relevance 4/5 · 394 citazioni · metodologia: M3 · temi: T2, T3</sub>
12. Morandini, S., Fraboni, F., Angelis, M. D., Puzzo, G., Giusino, D., & Pietrantoni, L. (2023). The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskilling in Organisations. *Informing Science The International Journal of an Emerging Transdiscipline*. https://doi.org/10.28945/5078  
  <sub>relevance 3/5 · 379 citazioni · metodologia: M1 · temi: T1</sub>
13. Jackson, D. (2016). Re-conceptualising graduate employability: the importance of pre-professional identity. *Higher Education Research & Development*. https://doi.org/10.1080/07294360.2016.1139551  
  <sub>relevance 4/5 · 374 citazioni · metodologia: M1 · temi: T3, T5</sub>
14. Sithole, A., Chiyaka, E. T., McCarthy, P., Mupinga, D. M., Bucklein, B. K., & Kibirige, J. (2017). Student Attraction, Persistence and Retention in STEM Programs: Successes and Continuing Challenges. *Higher Education Studies*. https://doi.org/10.5539/hes.v7n1p46  
  <sub>relevance 3/5 · 354 citazioni · metodologia: M1 · temi: T3, T7</sub>
15. Damgaard, M. T., & Nielsen, H. S. (2018). Nudging in education. *Economics of Education Review*. https://doi.org/10.1016/j.econedurev.2018.03.008  
  <sub>relevance 3/5 · 305 citazioni · metodologia: M1 · temi: T3, T7</sub>
16. Jackson, D., & Bridgstock, R. (2020). What actually works to enhance graduate employability? The relative value of curricular, co-curricular, and extra-curricular learning and paid work. *Higher Education*. https://doi.org/10.1007/s10734-020-00570-x  
  <sub>relevance 4/5 · 280 citazioni · metodologia: M2 · temi: T3, T1</sub>
17. Ertl, B., Luttenberger, S., & Paechter, M. (2017). The Impact of Gender Stereotypes on the Self-Concept of Female Students in STEM Subjects with an Under-Representation of Females. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2017.00703  
  <sub>relevance 3/5 · 260 citazioni · metodologia: M6 · temi: T1</sub>
18. Akkermans, J., & Kubasch, S. (2017). #Trending topics in careers: a review and future research agenda. *Career Development International*. https://doi.org/10.1108/cdi-08-2017-0143  
  <sub>relevance 3/5 · 253 citazioni · metodologia: M1 · temi: T3, T7</sub>
19. Goulart, V. G., Liboni, L. B., & Cezarino, L. O. (2021). Balancing skills in the digital transformation era: The future of jobs and the role of higher education. *Industry and Higher Education*. https://doi.org/10.1177/09504222211029796  
  <sub>relevance 3/5 · 234 citazioni · metodologia: M1 · temi: T3, T7</sub>
20. Gorgievski, M. J., Stephan, U., Łaguna, M., & Moriano, J. A. (2017). Predicting Entrepreneurial Career Intentions. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714541  
  <sub>relevance 3/5 · 211 citazioni · metodologia: M6 · temi: T10</sub>
21. Schippers, M. C., & Ziegler, N. (2019). Life Crafting as a Way to Find Purpose and Meaning in Life. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2019.02778  
  <sub>relevance 3/5 · 198 citazioni · metodologia: M1 · temi: T3</sub>
22. Guleria, P., & Sood, M. (2022). Explainable AI and machine learning: performance evaluation and explainability of classifiers on educational data mining inspired career counseling. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11221-2  
  <sub>relevance 5/5 · 161 citazioni · metodologia: M2 · temi: T1, T3</sub>
23. Vos, A. D., Jacobs, S., & Verbruggen, M. (2021). Career transitions and employability. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103475  
  <sub>relevance 4/5 · 146 citazioni · metodologia: M1 · temi: T3, T7</sub>
24. Fabio, A. D., & Kenny, M. E. (2016). From Decent Work to Decent Lives: Positive Self and Relational Management (PS&amp;RM) in the Twenty-First Century. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00361  
  <sub>relevance 4/5 · 144 citazioni · metodologia: M3 · temi: T1, T2</sub>
25. Koçak, O., Ak, N., Erdem, S. S., Sinan, M., Younis, M. Z., & Erdoğan, A. (2021). The Role of Family Influence and Academic Satisfaction on Career Decision-Making Self-Efficacy and Happiness. *International Journal of Environmental Research and Public Health*. https://doi.org/10.3390/ijerph18115919  
  <sub>relevance 4/5 · 135 citazioni · metodologia: M6 · temi: T3</sub>

### Più recenti (primi 25)

1. Riva, M., & Badino, M. (2026). L’esperienza istituzionale del Gruppo Orientamento in ingresso – Commissione CRUI 2022-2025. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/615181  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M5 · temi: T3</sub>
2. Stanzione, I., Truffelli, E., & Pagani, V. (2026). Dentro e fuori dalla scuola. *Fondazione Bologna University Press eBooks*. https://doi.org/10.30682/9791254777770  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M1 · temi: T3</sub>
3. D'ALESSIO, F., Carlo, E. D., & Farina, M. L. (2026). Attività Nazionale PCTO 2024/2025. *Open MIND*. https://doi.org/10.20371/inaf/techrep/375  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M5 · temi: T4</sub>
4. Riva, M., Pettenati, M., Martinelli, S., & Tancredi, A. (2026). Sinergie istituzionali per l’orientamento: il laboratorio di co-progettazione CRUI-INDIRE. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/616424  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M1 · temi: T3, T7</sub>
5. Femminini, A., & Germani, S. (2026). Competenze trasversali e orientamento professionale: uno studio sull'efficacia dei percorsi di formazione tra scuola e lavoro a partire dall'analisi degli indicatori di qualita. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1764430  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M2 · temi: T2, T3</sub>
6. Olsen, A., & Thomsen, R. (2026). Career Counsellors' Perspectives on Educational Mobility in Denmark. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09706-2  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M1 · temi: T1, T9</sub>
7. Karimi, S., Esmaeili, M., & Farani, A. Y. (2026). How Protean Career Orientation Affects Career Decidedness: The Mediating Role of Career Adaptability and Career Decision Self-Efficacy. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09702-6  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M2 · temi: T2, T3</sub>
8. Zeng, Q., He, Y., Quan, J., Yang, Y., Li, J., & Chen, P. (2026). Career Maturity and Career Adaptability among Vocational High School Students: A Moderated Mediation Model of Future Time Perspective and Future Work Self. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09708-0  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M2 · temi: T1, T3</sub>
9. Wen, Y., Wang, C., Xie, Z., Wen, F., & Zuo, B. (2026). Parental Career-Related Behavior Transitions and Career Adaptability among Chinese Secondary Vocational Students: School Interpersonal Support as a Mediator. *School Psychology International*. http://dx.doi.org/10.1177/01430343261446897  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M2 · temi: T3, T5</sub>
10. Kara, A. (2026). A Test of the Career Construction Model of Adaptation in a Sample of Turkish Undergraduate Students: A Two-Wave Longitudinal Mediation Study. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09696-1  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M2 · temi: T3, T11</sub>
11. Wang, F., Jia, J., & Fang, X. (2026). Family Capital, Career-Related Parental Behaviors, and Career Adaptability among Chinese Adolescents: A Three-Wave Longitudinal Study. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251384306  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M2 · temi: T1, T3</sub>
12. Sh&#x00E9, & Rochat, K. (2026). "Green Guidance": Which Interventions for Which Problems?. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09703-5  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M5 · temi: T7, T1</sub>
13. Pace, U., Viscuso, E., Buzzai, C., Bellomia, O., Al&#x00F9, A., Cibella, S., & Passanisi, A. (2026). The Complex Role Played by Creativity and Competitive Attitude on Career Self-Efficacy among Adolescents. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2595482  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M2 · temi: T3, T1</sub>
14. Maree, J. G. (2026). Integrative Career Construction Counselling with Seriously Disadvantaged, Unemployed Black Youths: Semi-Longitudinal, Exploratory Research. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2606373  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M3, M6 · temi: T5, T12</sub>
15. Hinostroza Huacho, M. T. (2026). Desempeño docente tutor y actitudes hacia el estudio en estudiantes de nivel secundaria de Tápuc. *Llimpi*. https://doi.org/10.54943/lree.v6i1.818  
  <sub>relevance 4/5 · 0 citazioni · metodologia: M6, M8 · temi: T3, T5</sub>
16. Vignarelli, S. C. (2026). Nell’Universita un’esperienza di orientamento per pensare futuri possibili con studenti delle scuole superiori. *Archivio Istituzionale della Ricerca (Universita Degli Studi Di Milano)*. https://hdl.handle.net/2434/1240535  
  <sub>relevance 4/5 · 0 citazioni · metodologia: M1, M4 · temi: T3, T7</sub>
17. [Autore non disponibile] (2026). How Well Prepared Are Upper Secondary Students to Succeed in Tertiary Education? Education Indicators in Focus. No. 92. *OECD Publishing*. https://doi.org/10.1787/8c3608e1-en  
  <sub>relevance 4/5 · 0 citazioni · metodologia: M4 · temi: T1, T2, T8</sub>
18. Giacomo, A., Ilaria, B., & Caterina, F. (2026). Parental Interference in Adolescents' Choices and Depressive Symptoms: The Role of Self-Efficacy, School Anxiety, Engagement, and Burnout in a Structural Equation Model. *European Journal of Psychology of Education*. http://dx.doi.org/10.1007/s10212-025-01060-3  
  <sub>relevance 4/5 · 0 citazioni · metodologia: M2 · temi: T1, T3</sub>
19. Ibarra Uribe, L. M., & Fonseca Bautista, C. D. (2026). Características, alcances y limitaciones de la acción tutorial en el bachillerato. El papel del docente – tutor. *LATAM Revista Latinoamericana de Ciencias Sociales y Humanidades*. https://doi.org/10.56712/latam.v7i1.5478  
  <sub>relevance 3/5 · 0 citazioni · metodologia: M8, M3 · temi: T3, T5</sub>
20. Calle-Molina, M. A. (2026). La figura del tutor personalizado en educación superior a través de la inteligencia generativa. Una mirada desde el estudiante y el docente universitario. *KIRIA: Revista Científica Multidisciplinaria*. https://doi.org/10.53877/tt8r1m54  
  <sub>relevance 3/5 · 0 citazioni · metodologia: M6 · temi: T1, T5</sub>
21. Verduci, C., Balconi, R., Angelini, C., & Ledonne, G. (2026). Le attitudini dei giovani ad intraprendere il Corso di Laurea in Infermieristica: un’indagine qualitativa. *Dissertation Nursing*. https://doi.org/10.54103/dn/24014  
  <sub>relevance 3/5 · 0 citazioni · metodologia: M1 · temi: T1</sub>
22. Daryanto, T., Ding, X., Wilhelm, L., Stil, S., Knutsen, K. M., & Rho, E. H. R. (2025). Conversate: Supporting Reflective Learning in Interview Practice Through Interactive Simulation and Dialogic Feedback. *Proceedings of the ACM on Human-Computer Interaction*. https://doi.org/10.1145/3701188  
  <sub>relevance 5/5 · 30 citazioni · metodologia: M3 · temi: T1, T3</sub>
23. Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M1, M8 · temi: T3, T5</sub>
24. carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M3, M8 · temi: T1, T3</sub>
25. Ferraro, S. (2025). Recensione del libro "Orientamento educativo e professionale" Review of the book "Orientamento educativo e professionale". *Community Notebook. People, Education and Welfare in the Society 5.0*. https://doi.org/10.61007/qdc.2025.3.393  
  <sub>relevance 5/5 · 0 citazioni · metodologia: M1 · temi: T3</sub>

### Per tema

Ogni articolo compare sotto tutti i temi che gli sono stati assegnati.

<details><summary>T3 — T3 (250)</summary>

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
- Wichgers, I. J. M., Dijks, M. A., Korpershoek, H., Warrens, M. J., & Bosker, R. J. (2025). Students' Experiences with and Perceptions of Career Guidance in Dutch Secondary Education. *High School Journal*. https://doi.org/10.1353/hsj.2025.a987576 <sub>[relevance 5/5]</sub>
- Dodd, V., Hanson, J., & Hooley, T. (2022). Increasing Students&apos; Career Readiness through Career Guidance: Measuring the Impact with a Validated Measure. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1937515 <sub>[relevance 5/5]</sub>
- Rice, S., & Hooley, T. (2024). How Can and Should Secondary School Teachers Be Involved in Building Students&apos; Career Knowledge and Skills? A Delphi Study of the Expert Community. *Journal of Education and Work*. http://dx.doi.org/10.1080/13639080.2025.2456849 <sub>[relevance 5/5]</sub>
- Asrowi, Hanif, M., & Setiawan, B. (2021). Career Development: The Role of Career Counsellor towards Job Counselling. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1282173 <sub>[relevance 5/5]</sub>
- Bakke, I. B. (2023). Career and Cultural Context: Collective Individualism, Egalitarianism and Work-Centrality in the Career Thinking of Norwegian Teenagers. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1872767 <sub>[relevance 5/5]</sub>
- Oomen, A. (2021). Involving Students, Parents and Community in Career Development Services in Secondary Schools. *Journal for Specialists in Group Work*. http://dx.doi.org/10.1080/01933922.2020.1856251 <sub>[relevance 5/5]</sub>
- Skovhus, R. B., & Thomsen, R. (2022). Using Critical Psychology in Analysis of Career Guidance and Counselling. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2050672 <sub>[relevance 5/5]</sub>
- Poulsen, B. K. (2020). Insights and Outlooks: Career Learning in the Final Years of Compulsory School. *Education Inquiry*. http://dx.doi.org/10.1080/20004508.2020.1713691 <sub>[relevance 5/5]</sub>
- Wong, L. P. W., Yuen, M., & Chen, G. (2022). Career Guidance and Counselling: The Nature and Types of Career-Related Teacher Social Support in Hong Kong Secondary Schools. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2040005 <sub>[relevance 5/5]</sub>
- Draaisma, A., Meijers, F., & Kuijpers, M. (2018). The Development of Strong Career Learning Environments: The Project &apos;Career Orientation and Guidance&apos; in Dutch Vocational Education. *Journal of Vocational Education and Training*. http://dx.doi.org/10.1080/13636820.2017.1392995 <sub>[relevance 5/5]</sub>
- Modiba, M. R., & Sefotho, M. M. (2019). Life Orientation Teacher Training Needs in Career Guidance at Rural High Schools. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1242882 <sub>[relevance 5/5]</sub>
- Kettunen, J., Lee, J., & Vuorinen, R. (2020). Exploring Finnish Guidance Counselors&apos; Conceptions of Career Management Skills. *SAGE Open*. http://dx.doi.org/10.1177/2158244020968778 <sub>[relevance 5/5]</sub>
- El Mrabet, H., & Ait Moussa, A. (2021). IoT-School Guidance: A Holistic Approach to Vocational Self-Awareness &amp; Career Path. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-021-10548-6 <sub>[relevance 5/5]</sub>
- Li, T., Tien, H. S., Gu, J., & Wang, J. (2023). The Relationship between Social Support and Career Adaptability: The Chain Mediating Role of Perceived Career Barriers and Career Maturity. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09515-x <sub>[relevance 5/5]</sub>
- Wetstone, H., & Rice, K. G. (2023). Enhancing Career Adaptability among University Students: An Intervention Study. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231187910 <sub>[relevance 5/5]</sub>
- Zhang, L., Li, M., & Fan, W. (2025). Thinking Styles and Career Adaptability: The Moderating Role of Perceived Career Support. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09670-x <sub>[relevance 5/5]</sub>
- Jahng, K. E., & Kim, D. (2021). College Students&apos; Adult Attachment and Career Adaptability: Mediation by Maladaptive Perfectionism and Moderation by Gender. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845319869536 <sub>[relevance 5/5]</sub>
- Karimi, S., Esmaeili, M., & Farani, A. Y. (2026). How Protean Career Orientation Affects Career Decidedness: The Mediating Role of Career Adaptability and Career Decision Self-Efficacy. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09702-6 <sub>[relevance 5/5]</sub>
- Parmentier, M., Pirsoul, T., & Nils, F. (2022). Career Adaptability Profiles and Their Relations with Emotional and Decision-Making Correlates among Belgian Undergraduate Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211005553 <sub>[relevance 5/5]</sub>
- Gheyassi, A., & Alambeigi, A. (2024). Social Capital and Career Adaptability: The Mediating Role of Psychological Capital. *Higher Education, Skills and Work-based Learning*. http://dx.doi.org/10.1108/HESWBL-02-2023-0021 <sub>[relevance 5/5]</sub>
- Chen, W., Yang, L., Li, L., Shao, K., Wang, W., & Wang, F. (2025). Adolescent-Parent Career Congruence and Career Adaptability in High School Students: Learning Factors&apos; Mediation. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251323825 <sub>[relevance 5/5]</sub>
- Li, X., Tao, W., Zhang, J., Luo, J., Cai, Y., Deng, M., Hou, L., Yang, Y., Xu, D., Wang, G., & Shi, W. (2025). Regression Tree Analysis of Factors Influencing Career Adaptability in College Students. *Education & Training*. https://doi.org/10.1108/ET-03-2024-0108 <sub>[relevance 5/5]</sub>
- Ma, Y., Bennett, D., & Chen, S. (2023). Perceived Organisational Support and University Students&apos; Career Exploration: The Mediation Role of Career Adaptability. *Higher Education Research and Development*. http://dx.doi.org/10.1080/07294360.2022.2115983 <sub>[relevance 5/5]</sub>
- Kirdök, O., & Bölükbasi, A. (2018). The Role of Senior University Students&apos; Career Adaptability in Predicting Their Subjective Well-Being. *Journal of Education and Training Studies*. https://eric.ed.gov/?id=EJ1175550 <sub>[relevance 5/5]</sub>
- Wang, D., & Liu, X. (2025). Enhancing Career Adaptability among High School Students: A Systematic Program Approach. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2583362 <sub>[relevance 5/5]</sub>
- Ashari, Z. H. M., Azman, N., & Rasul, M. S. (2019). Factors Predicting Career Choice among Malaysian Students in Skills-Based Training Institutions. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9366-5 <sub>[relevance 5/5]</sub>
- Lee, I. H. (2018). The Link between Socioeconomic Status and Career Adaptability among Korean Adolescents: The Mediating Role of Parental Career-Related Support. *Career and Technical Education Research*. https://doi.org/10.5328/cter43.1.57 <sub>[relevance 5/5]</sub>
- Zeng, Q., He, Y., Quan, J., Yang, Y., Li, J., & Chen, P. (2026). Career Maturity and Career Adaptability among Vocational High School Students: A Moderated Mediation Model of Future Time Perspective and Future Work Self. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09708-0 <sub>[relevance 5/5]</sub>
- Ozdemir, N. K. (2019). Qualitative Exploration of Career Adaptability of Turkish Adolescents. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416218821451 <sub>[relevance 5/5]</sub>
- Özalp, E., Özen, H., & Turan, S. (2025). Establishing the Connection between Teacher Leadership and Students&apos; Self-Efficacy: Investigating the Mediating Roles of Students&apos; Career Adaptability. *Educational Planning*. https://eric.ed.gov/?id=EJ1466572 <sub>[relevance 5/5]</sub>
- Shu, X., Shu, X., & Ouyang, W. (2024). Secondary Students&apos; Academic Engagement through Career Construction: The Role of Parental Support and Career Hope. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231213629 <sub>[relevance 5/5]</sub>
- Wen, Y., Wang, C., Xie, Z., Wen, F., & Zuo, B. (2026). Parental Career-Related Behavior Transitions and Career Adaptability among Chinese Secondary Vocational Students: School Interpersonal Support as a Mediator. *School Psychology International*. http://dx.doi.org/10.1177/01430343261446897 <sub>[relevance 5/5]</sub>
- Sahin, I., & Kirdök, O. (2018). Investigation of Relationship between High School Students&apos; Career Adaptability, Subjective Well-Being and Perceived Social Support. *International Education Studies*. https://eric.ed.gov/?id=EJ1186375 <sub>[relevance 5/5]</sub>
- Kurniasih, H., & Salim, R. M. A. (2022). Perceived Peer Support as a Moderator of the Relationship between Core Self-Evaluations and Career Adaptability among University Students from Papua Region. *Electronic Journal of Research in Educational Psychology*. https://ojs.ual.es/ojs/index.php/EJREP/article/view/4812/7471 <sub>[relevance 5/5]</sub>
- Al-Waqfi, M. A., Tlaiss, H., & Ghoudi, K. (2023). Career Adaptability as a Predictor of Job Search Intentions and Career Readiness of Young Adults in the United Arab Emirates. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231157759 <sub>[relevance 5/5]</sub>
- Naderi, M., Esfahani, A. K., & Zahrakar, K. (2025). Efficacy of Online Group Counseling Based on My Career Story (MCS) Approach on Career Adaptability. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09664-9 <sub>[relevance 5/5]</sub>
- Abdul Rahim, N. S., Wan Jaafar, W. M., & Mohamad Arsad, N. (2021). Career Maturity and Career Decision-Making Self-Efficacy as Predictors of Career Adaptability among Students in Foundation Program, Universiti Putra Malaysia. *Asian Journal of University Education*. https://eric.ed.gov/?id=EJ1328494 <sub>[relevance 5/5]</sub>
- Ochoco, M. S. A., & Ty, W. E. G. (2022). Examining the Career Construction Model of Adaptation among Filipino Senior High School Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211037011 <sub>[relevance 5/5]</sub>
- Sharma, Y., Madan, A., Suri, A., Sijariya, R., Lohani, V. J., & Jindal, L. (2024). Building Career Resilience: The Interplay between University Life Satisfaction, Career Decision, and Career Adaptability. *International Journal of Learning and Change*. http://dx.doi.org/10.1504/IJLC.2024.140902 <sub>[relevance 5/5]</sub>
- Khalid, K., & Ahmad, A. M. (2021). The Relationship between Employability Skills and Career Adaptability: A Case of Undergraduate Students of the United Arab Emirates. *Higher Education, Skills and Work-based Learning*. http://dx.doi.org/10.1108/HESWBL-08-2020-0175 <sub>[relevance 5/5]</sub>
- Kara, A. (2026). A Test of the Career Construction Model of Adaptation in a Sample of Turkish Undergraduate Students: A Two-Wave Longitudinal Mediation Study. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09696-1 <sub>[relevance 5/5]</sub>
- Holliday, G. (2023). Exploring the Relationship between Career Adaptability and Transferable Skills: An Intervention Study. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:30571250 <sub>[relevance 5/5]</sub>
- Karacan-Ozdemir, N., & Yerin Guneri, O. (2017). The Factors Contribute to Career Adaptability of High-School Students. *Eurasian Journal of Educational Research*. https://eric.ed.gov/?id=EJ1148889 <sub>[relevance 5/5]</sub>
- Chen, H., Wang, H., Wen, Y., Shen, X., Xu, J., Gu, X., & Song, W. (2025). High School Students&apos; Career Decision-Making Difficulties: A Multi-Factor Analysis Based on Career Construction Theory. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23487 <sub>[relevance 5/5]</sub>
- Murat, M. H., & Ozdemir, N. K. (2020). Career Adaptabilities of Rural Gifted Adolescents in Turkey. *Gifted Education International*. http://dx.doi.org/10.1177/0261429420940812 <sub>[relevance 5/5]</sub>
- LaGree, D., Tefertiller, A., & Olsen, K. (2021). Preparing Mass Communications Students for an Evolving Industry: The Influence of Emotional Intelligence and Extracurricular Involvement on Career Adaptability. *Journalism and Mass Communication Educator*. http://dx.doi.org/10.1177/1077695820924303 <sub>[relevance 5/5]</sub>
- Wang, F., Jia, J., & Fang, X. (2026). Family Capital, Career-Related Parental Behaviors, and Career Adaptability among Chinese Adolescents: A Three-Wave Longitudinal Study. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251384306 <sub>[relevance 5/5]</sub>
- Santilli, S., Di Maggio, I., Ginevra, M. C., Nota, L., & Soresi, S. (2023). Stories of Courage in a Group of Asylum Seekers for an Inclusive and Sustainable Future. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09495-y <sub>[relevance 5/5]</sub>
- Thenmozhi, C. (2018). Vocational Guidance and Its Strategies. *Shanlax International Journal of Education*. https://eric.ed.gov/?id=EJ1245230 <sub>[relevance 5/5]</sub>
- Kouni, Z., & Koutsoukos, M. (2021). Adolescents&apos; Perceptions of Exploring Professional Interests and Preferences Using a Psychometric Tool. *European Journal of Educational Sciences*. https://eric.ed.gov/?id=EJ1293107 <sub>[relevance 5/5]</sub>
- Minta, J., & Kargul, J. (2016). Significance of Educational and Vocational Counselling in Low-Skilled People's Narratives. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2016.1150961 <sub>[relevance 5/5]</sub>
- Lehman, Y. P., Ribeiro, M. A., da Conceição Coropos Uvaldo, M., & da Silva, F. F. (2015). A Psychodynamic Approach on Group Career Counseling: A Brazilian Experience of 40 Years. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-014-9276-0 <sub>[relevance 5/5]</sub>
- Zambelli, C., Marcionetti, J., & Rossier, J. (2023). Representations of Decent Work and Its Antecedents among Vocational Guidance and Career Counselling Specialists. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2124401 <sub>[relevance 5/5]</sub>
- Schreiber, M., Gschwend, A., & Iller, M. S. (2020). The Vocational ID -- Connecting Life Design Counselling and Personality Systems Interaction Theory. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1538495 <sub>[relevance 5/5]</sub>
- Santilli, S., Ginevra, M. C., Maggio, I. D., Soresi, S., & Nota, L. (2025). Construction and Initial Validation of the Scale &quot;Goals for Future Design of the 2030 Agenda&quot;. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-023-09626-7 <sub>[relevance 5/5]</sub>
- Frazier, R., Bendixen, L. D., & Hoskins, W. J. (2019). Exploring the Role of Self-Efficacy in Prospective Teachers&apos; Career Decision-Making. *Journal of Ethnographic & Qualitative Research*. http://www.jeqr.org/previous-volumes-1 <sub>[relevance 5/5]</sub>
- Darmayanti, K. K. H., & Salim, R. M. A. (2020). The Enhanced Career Decision-Making Self-Efficacy by Emotional Intelligence Depended on Proactive Personality. *Electronic Journal of Research in Educational Psychology*. http://ojs.ual.es/ojs/index.php/EJREP/article/view/2685/3454 <sub>[relevance 5/5]</sub>
- Gerçek, M., & Elmas-Atay, S. (2024). Academic Self-Efficacy and Career Decision-Making Self-Efficacy: Effects on Academic Major Satisfaction via Career Optimism. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09568-6 <sub>[relevance 5/5]</sub>
- Ulas-Kilic, O., Peila-Shuster, J. J., Demirtas-Zorbaz, S., & Kizildag, S. (2020). Career Decision-Making Self-Efficacy of Young Adolescent Students in Turkey. *International Journal of School & Educational Psychology*. http://dx.doi.org/10.1080/21683603.2018.1552220 <sub>[relevance 5/5]</sub>
- Huang, J. (2015). Hardiness, Perceived Employability, and Career Decision Self-Efficacy among Taiwanese College Students. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845314562960 <sub>[relevance 5/5]</sub>
- Xing, X., & Rojewski, J. W. (2018). Family Influences on Career Decision-Making Self-Efficacy of Chinese Secondary Vocational Students. *New Waves-Educational Research and Development Journal*. https://eric.ed.gov/?id=EJ1211290 <sub>[relevance 5/5]</sub>
- Jang, H., Smith, C. K., & Duys, D. K. (2021). LGB Identity and Career Decision-Making Self-Efficacy among Sexual Minority College Students. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09428-1 <sub>[relevance 5/5]</sub>
- Sartori, R., Tommasi, F., Hamam, F. A., & Ceschi, A. (2024). Unrevealing the Interplay between Internal and External Factors Leading to Career Decidedness: A Three-Wave Study. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/10384162241263049 <sub>[relevance 5/5]</sub>
- Odaci, H., Çikrikçi, N., & Irem Degerli, F. (2023). The Role of Problem-Solving Skills in Career Decision-Making Self-Efficacy and Vocational Outcome Expectations. *International Journal of Educational Reform*. http://dx.doi.org/10.1177/10567879221076084 <sub>[relevance 5/5]</sub>
- Falco, L. D., & Summers, J. J. (2019). Improving Career Decision Self-Efficacy and STEM Self-Efficacy in High School Girls: Evaluation of an Intervention. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845317721651 <sub>[relevance 5/5]</sub>
- Ogutu, J. P., Odera, P., & Maragia, S. N. (2017). Self-Efficacy as a Predictor of Career Decision Making among Secondary School Students in Busia County, Kenya. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1139690 <sub>[relevance 5/5]</sub>
- Zhou, Z., & Wang, H. (2025). The Influence of University Students&apos; Perceived Teacher Support on Career Decision-Making Self-Efficacy: The Moderating Role of Proactive Personality. *Journal of Pedagogical Research*. https://eric.ed.gov/?id=EJ1489468 <sub>[relevance 5/5]</sub>
- Pordelan, N., Hosseinian, S., & Baei Lashaki, A. (2021). Digital Storytelling: A Tool for Life Design Career Intervention. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-020-10403-0 <sub>[relevance 5/5]</sub>
- Seker, G., & Çapri, B. (2022). The Effect of the Career Psychoeducation Program on the Career Decision Self-Efficacy and Educational Outcome Expectations of Eleventh-Grade Students. *International Journal of Progressive Education*. https://eric.ed.gov/?id=EJ1342685 <sub>[relevance 5/5]</sub>
- Pace, U., Viscuso, E., Buzzai, C., Bellomia, O., Al&#x00F9, A., Cibella, S., & Passanisi, A. (2026). The Complex Role Played by Creativity and Competitive Attitude on Career Self-Efficacy among Adolescents. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2595482 <sub>[relevance 5/5]</sub>
- Guo, T., Lu, K., He, T., Huang, M., Xu, Y., & Ni, Y. (2025). The Effect of Professional Ability on the Craftsman Spirit among Secondary Vocational School Students: The Mediating Role of Career Decision-Making Self-Efficacy and the Moderating Role of Goal Achievement. *European Journal of Education*. http://dx.doi.org/10.1111/ejed.70045 <sub>[relevance 5/5]</sub>
- Canzittu, D. (2022). A Framework to Think of School and Career Guidance in a VUCA World. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2020.1825619 <sub>[relevance 5/5]</sub>
- Barclay, S. R., & Stoltz, K. B. (2016). The Life Design Group: A Case Study Vignette in Group Career Construction Counseling. *Journal of Student Affairs Research and Practice*. http://dx.doi.org/10.1080/19496591.2016.1087859 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2018). Promoting Career Development in the Early Years of a Person&apos;s Life through Self- and Career Construction Counselling (Using an Integrated, Qualitative + Quantitative Approach): A Case Study. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1365361 <sub>[relevance 5/5]</sub>
- Calapa, A. K. (2020). Life Designing in a Collegiate Career Course: The Post-Course Narratives of Students Who Completed a Life Design Career Course. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28332471 <sub>[relevance 5/5]</sub>
- Bullock-Yowell, E., & Reardon, R. C. (2022). Using the Self-Directed Search in the Career Construction Interview. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09478-z <sub>[relevance 5/5]</sub>
- Maree, J. G., & Nortjé, M. (2023). Enhancing the Sense of Self of a Mid-Career Woman through Career Construction Counselling. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09520-0 <sub>[relevance 5/5]</sub>
- Maree, K. (2024). In Search of Career-Life Meaning: Enhancing the Existential Experience of a Gifted Learner. *Gifted Education International*. http://dx.doi.org/10.1177/02614294241254914 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2025). Career Construction Counselling Intervention to Promote the Sense of Calling of a Disadvantaged Black Woman. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2407782 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2020). Career Construction Counselling Aimed at Enhancing the Narratability and Career Resilience of a Young Girl with a Poor Sense of Self-Worth. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2019.1622536 <sub>[relevance 5/5]</sub>
- Cadaret, M. C., & Hartung, P. J. (2021). Efficacy of a Group Career Construction Intervention with Urban Youth of Colour. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2020.1782347 <sub>[relevance 5/5]</sub>
- Cardoso, P., Duarte, M. E., Pacheco, L., & Janeiro, I. N. (2022). Life Design Group-Based Intervention Fostering Vocational Identity, Career Adaptability, and Career Decision-Making Self-Efficacy. *Cypriot Journal of Educational Sciences*. https://eric.ed.gov/?id=EJ1350206 <sub>[relevance 5/5]</sub>
- Peila-Shuster, J. J. (2018). Fostering Hope and Career Adaptability in Children&apos;s Career Development. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1385610 <sub>[relevance 5/5]</sub>
- Briddick, W. C., Sensoy-Briddick, H., & Savickas, S. (2018). Career Construction Materials: The Story of a Career Development Curriculum in a Turkish School. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1423483 <sub>[relevance 5/5]</sub>
- Romero-Rodríguez, S., Moreno-Morilla, C., & García-Jiménez, E. (2022). Career Development Learning in Childhood: A Collaborative Guidance Approach in Spanish Low-Income Contexts. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1943738 <sub>[relevance 5/5]</sub>
- Ginevra, M. C., Di Maggio, I., Nota, L., & Soresi, S. (2017). Stimulating Resources to Cope with Challenging Times and New Realities: Effectiveness of a Career Intervention. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-016-9331-0 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2020). Innovative Career Construction Counselling for a Creative Adolescent. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1504202 <sub>[relevance 5/5]</sub>
- Fabio, A. D., Imbimbo, E., & Svicher, A. (2024). A Latent Profile Analysis in Italian Workers: Crucial Ingredients of Career Construction Counseling for Enhancing Gifted and Talented Learners?. *Gifted Education International*. http://dx.doi.org/10.1177/02614294241268296 <sub>[relevance 5/5]</sub>
- Peila-Shuster, J. J., Tandy, K. N., & Gonzalez-Voller, J. (2021). Turning the Page: A Career Construction Counseling Group Design for Mid-to-Late Career Unemployed Adults. *Journal for Specialists in Group Work*. http://dx.doi.org/10.1080/01933922.2021.1900957 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2017). Mid-Career Construction Counselling to Instill Spiritual Awareness and Allay Fear. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1163260 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2019). Self- And Career Construction Counseling for a Gifted Young Woman in Search of Meaning And Purpose. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9377-2 <sub>[relevance 5/5]</sub>
- Yang, P. (2019). A Life Journal into the Future: Development of a Storytelling Approach for Establishing Career Identity and Agency in Career Counselling. *Innovations in Education and Teaching International*. http://dx.doi.org/10.1080/14703297.2018.1511445 <sub>[relevance 5/5]</sub>
- Carnemolla, P., & Galea, N. (2021). Why Australian Female High School Students Do Not Choose Construction as a Career: A Qualitative Investigation into Value Beliefs about the Construction Industry. *Journal of Engineering Education*. http://dx.doi.org/10.1002/jee.20428 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2022). Using Integrative Career Construction Counselling to Promote Autobiographicity and Transform Tension into Intention and Action. *Education Sciences*. https://eric.ed.gov/?id=EJ1339512 <sub>[relevance 5/5]</sub>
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
- Ebenezer, C. K. (2025). Teachers&apos; Roles and Choice of Subject Combinations in Jinja District, Uganda. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1492782 <sub>[relevance 4/5]</sub>
- Avram, E., Burtaverde, V., & Zanfirescu, A. (2019). The Incremental Validity of Career Adaptability in Predicting Academic Performance. *Social Psychology of Education: An International Journal*. http://dx.doi.org/10.1007/s11218-019-09505-6 <sub>[relevance 4/5]</sub>
- Kumar, D. A., Lau, P. L., Chua, K. H., Idris, M. A., Goh, S. L., & Abdullah, H. S. L. (2025). Perceived Social Support, Resilience and Career Adaptability among Malaysian University Students: A Structural Equation Model. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2586118 <sub>[relevance 4/5]</sub>
- Gao, W., Tang, W., & Wang, J. (2025). Relationship between Career Adaptability and Competitive Attitudes among Chinese College Students. *Journal of Adolescence*. http://dx.doi.org/10.1002/jad.12475 <sub>[relevance 4/5]</sub>
- Yang, S., & Chang, Y. (2025). The Effects of Presence Meaning and Search Meaning on College Students&apos; Career Adaptability. *Educational Research and Reviews*. https://eric.ed.gov/?id=EJ1471249 <sub>[relevance 4/5]</sub>
- Yuen, M., & Chan, R. T. H. (2024). The Influence of Social Connectedness and Meaning in Life on Career Adaptability and Career Self-Efficacy in Students with Special Educational Needs. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09562-y <sub>[relevance 4/5]</sub>
- Soylu, Y., Siyez, D. M., & Ozeren, E. (2021). Gender Perception, Career Optimism and Career Adaptability among University Students: The Mediating Role of Personal Growth Initiative. *International Journal of Progressive Education*. https://eric.ed.gov/?id=EJ1286340 <sub>[relevance 4/5]</sub>
- Preble, B. C. (2016). Getting Your Counselor to Support Technology Education. *Technology and Engineering Teacher*. https://www.iteea.org/Publications/Journals/TET/TETSept2016.aspx <sub>[relevance 4/5]</sub>
- Babarovic, T., Devic, I., & Burušic, J. (2019). Fitting the STEM Interests of Middle School Children into the RIASEC Structural Space. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9371-8 <sub>[relevance 4/5]</sub>
- Rochat, S. (2018). Family Therapy Perspectives on Anxiety Manifestation in Career Counseling: A Case Illustration with an Adolescent. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-017-9348-z <sub>[relevance 4/5]</sub>
- Haddad, B., & Marx, A. A. (2018). Student Perceptions of Soft Skills &amp; Career Decision Self-Efficacy through Participation in SAE. *Journal of Agricultural Education*. https://eric.ed.gov/?id=EJ1200386 <sub>[relevance 4/5]</sub>
- Giacomo, A., Ilaria, B., & Caterina, F. (2026). Parental Interference in Adolescents' Choices and Depressive Symptoms: The Role of Self-Efficacy, School Anxiety, Engagement, and Burnout in a Structural Equation Model. *European Journal of Psychology of Education*. http://dx.doi.org/10.1007/s10212-025-01060-3 <sub>[relevance 4/5]</sub>
- Maree, J. G., & Maree, N. (2021). The Influence of Group Life-Design-Based Counselling on Learners&apos; Academic Self-Construction: A Collective Case Study. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1315439 <sub>[relevance 4/5]</sub>
- Wong, S. (2021). Life Themes of a Slash Worker in Hong Kong Identified through a Career Construction Interview. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1921697 <sub>[relevance 4/5]</sub>
- Kleynhans, R., Nel, P., & Maree, K. (2024). Performing Artists&apos; Career Trajectory from a Career Construction Perspective. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2364599 <sub>[relevance 4/5]</sub>
- Chaiyama, N., & Kaewpila, N. (2022). The Development of Life and Career Skills in 21st Century Test for Undergraduate Students. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1329421 <sub>[relevance 4/5]</sub>
- Zhu, J., Lu, Y., Zhao, Y., Zhang, H., & Ran, F. (2023). International Students&apos; Career Construction from Hospitality Internship: A Qualitative Approach. *SAGE Open*. http://dx.doi.org/10.1177/21582440231216164 <sub>[relevance 4/5]</sub>
- Dogru, M., Celik, M., Koca, C., & Tongal, A. (2022). Development of Life and Career Skills Scale for University Students. *Asian Journal of Contemporary Education*. https://eric.ed.gov/?id=EJ1352012 <sub>[relevance 4/5]</sub>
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
- Chen, Y., Ali, S. K. S., Zulnaidi, H., & Basar, A. (2025). The Influence of Physical Activity on University Students&apos; Career Adaptability: A Chain-Mediated Model. *SAGE Open*. http://dx.doi.org/10.1177/21582440251343940 <sub>[relevance 3/5]</sub>
- Bas, A. U. (2016). Assessment of Positive Psychology Course According to Comments and Life Satisfaction Levels of Counselor Candidates. *Journal of Education and Training Studies*. https://eric.ed.gov/?id=EJ1085045 <sub>[relevance 3/5]</sub>
- Pietkiewicz, I. J. (2016). Reaching a Decision to Change Vocation: A Qualitative Study of Former Priests' Experiences. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9318-2 <sub>[relevance 3/5]</sub>
- Steingrímsdóttir, S. H., & Halldórsdóttir, S. (2016). Exacerbated Vulnerability in Existential Changes: The Essence of Dealing with Reduced Working Capacity. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9297-3 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T1 — T1 (140)</summary>

- Makarova, E., Aeschlimann, B., & Herzog, W. (2019). The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations. *Frontiers in Education*. https://doi.org/10.3389/feduc.2019.00060 <sub>[relevance 5/5]</sub>
- Guleria, P., & Sood, M. (2022). Explainable AI and machine learning: performance evaluation and explainability of classifiers on educational data mining inspired career counseling. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11221-2 <sub>[relevance 5/5]</sub>
- Daryanto, T., Ding, X., Wilhelm, L., Stil, S., Knutsen, K. M., & Rho, E. H. R. (2025). Conversate: Supporting Reflective Learning in Interview Practice Through Interactive Simulation and Dialogic Feedback. *Proceedings of the ACM on Human-Computer Interaction*. https://doi.org/10.1145/3701188 <sub>[relevance 5/5]</sub>
- Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805 <sub>[relevance 5/5]</sub>
- carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25 <sub>[relevance 5/5]</sub>
- Re, L. D., & Nigri, A. (2025). Strategie di valutazione per contrastare la dispersione universitaria attraverso l’empowerment e per progettare pratiche di orientamento educativo e professionale: un progetto prin delle università di padova e foggia. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2025.3.390 <sub>[relevance 5/5]</sub>
- Bassey, O. J., & Edet, J. I. (2018). Counselling Services and Career Choice among Senior Secondary School Students in Uyo Education Zone in Akwa Ibom State. *Journal on School Educational Technology*. https://eric.ed.gov/?id=EJ1198757 <sub>[relevance 5/5]</sub>
- Wichgers, I. J. M., Dijks, M. A., Korpershoek, H., Warrens, M. J., & Bosker, R. J. (2025). Students' Experiences with and Perceptions of Career Guidance in Dutch Secondary Education. *High School Journal*. https://doi.org/10.1353/hsj.2025.a987576 <sub>[relevance 5/5]</sub>
- Otwine, A., Matagi, L., & Baguma, P. (2025). Career Self-Concept of Students and School-Based Career Guidance and Counseling. A Case Study of Secondary Schools in Ankole Sub-Region Southwestern Uganda. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2422629 <sub>[relevance 5/5]</sub>
- Dodd, V., Hanson, J., & Hooley, T. (2022). Increasing Students&apos; Career Readiness through Career Guidance: Measuring the Impact with a Validated Measure. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1937515 <sub>[relevance 5/5]</sub>
- John, I. E., Udofia, N., Udoh, N. A., & Anagbogu, M. A. (2016). Development of e-Career Guidance Programme for Secondary Schools in Akwa Ibom State. *Educational Media International*. http://dx.doi.org/10.1080/09523987.2016.1254886 <sub>[relevance 5/5]</sub>
- Kamm, C., Gebhardt, A., Gonon, P., Brühwiler, C., & Dernbach-Stolz, S. (2020). Learners&apos; Perceptions of a Career Guidance Curriculum in Different School-Based Support Systems in Switzerland. *Journal of Vocational Education and Training*. http://dx.doi.org/10.1080/13636820.2019.1610474 <sub>[relevance 5/5]</sub>
- Asrowi, Hanif, M., & Setiawan, B. (2021). Career Development: The Role of Career Counsellor towards Job Counselling. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1282173 <sub>[relevance 5/5]</sub>
- Shiba, S. D., Xavier, R. S., Sneha, J. S., & Shobana, G. (2022). Career Guidance Application: A Digital Approach to Career Planning for Secondary Level Students. *Journal on School Educational Technology*. https://imanagerpublications.com/article/19253/ <sub>[relevance 5/5]</sub>
- Olsen, A., & Thomsen, R. (2026). Career Counsellors' Perspectives on Educational Mobility in Denmark. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09706-2 <sub>[relevance 5/5]</sub>
- Yang, L., & Wong, L. P. W. (2020). Career and Life Planning Education: Extending the Self-Concept Theory and Its Multidimensional Model to Assess Career-Related Self-Concept of Students with Diverse Abilities. *ECNU Review of Education*. http://dx.doi.org/10.1177/2096531120930956 <sub>[relevance 5/5]</sub>
- Roziqi, M. (2025). Career Guidance and Counseling Strategy Based on Nusantara Culture for the Implementation of the Independent Curriculum in High School: A Narrative Review. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23415 <sub>[relevance 5/5]</sub>
- Robertson, P. J., Meldrum, S., & Earnshaw, H. (2025). Careers Work in Scottish State Secondary Schools: The Guidance Teacher as Pastoral Firefighter. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2463444 <sub>[relevance 5/5]</sub>
- Bakke, I. B. (2023). Career and Cultural Context: Collective Individualism, Egalitarianism and Work-Centrality in the Career Thinking of Norwegian Teenagers. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1872767 <sub>[relevance 5/5]</sub>
- Segbenya, M., Dankyi, L. A., Dankyi, J. K., Agyei, P. M., & Minadzi, V. M. (2023). Sixty-Six Years of a Guidance Service Delivery in Ghana: Analysis of Stakeholders&apos; Attitudes and Perceived Relevance on Career Success. *Cogent Education*. http://dx.doi.org/10.1080/2331186X.2023.2188805 <sub>[relevance 5/5]</sub>
- Carson, R. D., & Reed, P. A. (2015). Pre-College Career Guidance on Student Persistence and Performance at a Small Private University. *Career and Technical Education Research*. https://doi.org/10.5328/cter40.2.99 <sub>[relevance 5/5]</sub>
- Draaisma, A., Meijers, F., & Kuijpers, M. (2018). Process Description of a Dialogue-Focused Intervention to Improve Career Guidance Policy in Three Schools. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416217744217 <sub>[relevance 5/5]</sub>
- Mudulia, M. A., Ayiro, L. P., & Kipsoi, E. (2017). Relationship between Forms of Career Guidance, Academic Performance and Subsequent Career Choice of High School Girls: A Case of Vihiga County, Kenya. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1143834 <sub>[relevance 5/5]</sub>
- Butabayeva, L. A., Ismagulova, S. K., Nogaibayeva, G. A., Nurlanbekovna, U. A., & Zhussip, A. K. (2024). Providing an Inclusive Career Guidance for Students with Special Educational Needs in Kazakhstani Schools. *Novitas-ROYAL (Research on Youth and Language)*. https://eric.ed.gov/?id=EJ1422250 <sub>[relevance 5/5]</sub>
- Nightingale, M., Iakovidou, E., & Janta, B. (2020). Career Guidance in Schools: Research with Schools and Providers of Career Guidance Services in Cambridgeshire and Peterborough. Research Report. RR-4491-CA. *RAND Europe*. https://doi.org/10.7249/RR4491 <sub>[relevance 5/5]</sub>
- Kuijpers, M. (2019). Career Guidance in Collaboration between Schools and Work Organisations. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1548007 <sub>[relevance 5/5]</sub>
- Abubakar, I. A. (2019). Career Guidance Services in Public Senior Secondary Schools in Kano, Nigeria. *Asian Journal of University Education*. https://eric.ed.gov/?id=EJ1238726 <sub>[relevance 5/5]</sub>
- Oomen, A. (2021). Involving Students, Parents and Community in Career Development Services in Secondary Schools. *Journal for Specialists in Group Work*. http://dx.doi.org/10.1080/01933922.2020.1856251 <sub>[relevance 5/5]</sub>
- Agasisti, T., Pastor, J. M., Soler, Á., & Vicente, I. (2025). Career Guidance to Lessen Inequalities in Education: Internal Evidence from OECD-PISA 2018 Data. *Education Economics*. http://dx.doi.org/10.1080/09645292.2024.2343069 <sub>[relevance 5/5]</sub>
- [Autore non disponibile] (2021). Career Readiness in the Pandemic: Insights from New International Research for Secondary Schools. OECD Education Policy Perspectives. No. 44. *OECD Publishing*. https://doi.org/10.1787/8b1215dc-en <sub>[relevance 5/5]</sub>
- Bakke, I. B., & Hooley, T. (2022). I Don&apos;t Think Anyone Here Has Thought about Career Really: What the Concept of &quot;Career&quot; Means to Norwegian Teenagers and School Counsellors. *Scandinavian Journal of Educational Research*. http://dx.doi.org/10.1080/00313831.2020.1833242 <sub>[relevance 5/5]</sub>
- Yuen, M., Yau, F. S. Y., Tsui, J. Y. C., Shao, S. S. Y., Tsang, J. C. T., & Lee, B. S. F. (2019). Career Education and Vocational Training in Hong Kong: Implications for School-Based Career Counselling. *International Journal for the Advancement of Counselling*. http://dx.doi.org/10.1007/s10447-018-9361-z <sub>[relevance 5/5]</sub>
- Poulsen, B. K. (2020). Insights and Outlooks: Career Learning in the Final Years of Compulsory School. *Education Inquiry*. http://dx.doi.org/10.1080/20004508.2020.1713691 <sub>[relevance 5/5]</sub>
- Wong, L. P. W., Yuen, M., & Chen, G. (2022). Career Guidance and Counselling: The Nature and Types of Career-Related Teacher Social Support in Hong Kong Secondary Schools. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2040005 <sub>[relevance 5/5]</sub>
- Kuijpers, M., & Meijers, F. (2017). Professionalising Teachers in Career Dialogue: An Effect Study. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2015.1121203 <sub>[relevance 5/5]</sub>
- Medugorac, V., Šverko, I., & Babarovic, T. (2020). Careers in Sustainability: An Application of Social Cognitive Career Theory. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-019-09413-3 <sub>[relevance 5/5]</sub>
- Holt-White, E., Montacute, R., & Tibbs, L. (2022). Paving the Way: Careers Guidance in Secondary Schools. *Sutton Trust*. https://www.suttontrust.com/wp-content/uploads/2022/03/Paving-the-Way-1.pdf <sub>[relevance 5/5]</sub>
- Buckley, S. (2024). Global Assessment // Local Impact. Snapshots. Issue 18. *Australian Council for Educational Research*. https://research.acer.edu.au/cgi/viewcontent.cgi?article=1019&context=snapshots <sub>[relevance 5/5]</sub>
- Andrews, D., & Hooley, T. (2019). Careers Leadership in Practice: A Study of 27 Careers Leaders in English Secondary Schools. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2019.1600190 <sub>[relevance 5/5]</sub>
- Nwamuo, P. A., & Ugonna, C. E. (2015). Counselling for Occupational Development. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1086326 <sub>[relevance 5/5]</sub>
- Rice, S., Hooley, T., & Crebbin, S. (2022). Approaches to Quality Assurance in School-Based Career Development: Policymaker Perspectives from Australia. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1919860 <sub>[relevance 5/5]</sub>
- Roy, P. (2020). Career Guidance: A Way of Life. *Online Submission*. https://eric.ed.gov/?id=ED613308 <sub>[relevance 5/5]</sub>
- Percy, C., & Tanner, E. (2023). Careers Hubs: Pilot of a Place-Based School Improvement Network in England. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2044014 <sub>[relevance 5/5]</sub>
- Kettunen, J., Lee, J., & Vuorinen, R. (2020). Exploring Finnish Guidance Counselors&apos; Conceptions of Career Management Skills. *SAGE Open*. http://dx.doi.org/10.1177/2158244020968778 <sub>[relevance 5/5]</sub>
- Magee, M., Kuijpers, M., & Runhaar, P. (2025). What Do We Expect from Career Guidance in Schools? A Comparison of the Intended Results in National and School Policy. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2487491 <sub>[relevance 5/5]</sub>
- El Mrabet, H., & Ait Moussa, A. (2021). IoT-School Guidance: A Holistic Approach to Vocational Self-Awareness &amp; Career Path. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-021-10548-6 <sub>[relevance 5/5]</sub>
- Parola, A., & Marcionetti, J. (2022). Career Decision-Making Difficulties and Life Satisfaction: The Role of Career-Related Parental Behaviors and Career Adaptability. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845321995571 <sub>[relevance 5/5]</sub>
- Chen, W., Yang, L., Li, L., Shao, K., Wang, W., & Wang, F. (2025). Adolescent-Parent Career Congruence and Career Adaptability in High School Students: Learning Factors&apos; Mediation. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251323825 <sub>[relevance 5/5]</sub>
- Wang, D., & Liu, X. (2025). Enhancing Career Adaptability among High School Students: A Systematic Program Approach. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2583362 <sub>[relevance 5/5]</sub>
- Ashari, Z. H. M., Azman, N., & Rasul, M. S. (2019). Factors Predicting Career Choice among Malaysian Students in Skills-Based Training Institutions. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9366-5 <sub>[relevance 5/5]</sub>
- Lee, I. H. (2018). The Link between Socioeconomic Status and Career Adaptability among Korean Adolescents: The Mediating Role of Parental Career-Related Support. *Career and Technical Education Research*. https://doi.org/10.5328/cter43.1.57 <sub>[relevance 5/5]</sub>
- Zeng, Q., He, Y., Quan, J., Yang, Y., Li, J., & Chen, P. (2026). Career Maturity and Career Adaptability among Vocational High School Students: A Moderated Mediation Model of Future Time Perspective and Future Work Self. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09708-0 <sub>[relevance 5/5]</sub>
- Ozdemir, N. K. (2019). Qualitative Exploration of Career Adaptability of Turkish Adolescents. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416218821451 <sub>[relevance 5/5]</sub>
- Shu, X., Shu, X., & Ouyang, W. (2024). Secondary Students&apos; Academic Engagement through Career Construction: The Role of Parental Support and Career Hope. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231213629 <sub>[relevance 5/5]</sub>
- Sahin, I., & Kirdök, O. (2018). Investigation of Relationship between High School Students&apos; Career Adaptability, Subjective Well-Being and Perceived Social Support. *International Education Studies*. https://eric.ed.gov/?id=EJ1186375 <sub>[relevance 5/5]</sub>
- Ochoco, M. S. A., & Ty, W. E. G. (2022). Examining the Career Construction Model of Adaptation among Filipino Senior High School Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211037011 <sub>[relevance 5/5]</sub>
- Karacan-Ozdemir, N., & Yerin Guneri, O. (2017). The Factors Contribute to Career Adaptability of High-School Students. *Eurasian Journal of Educational Research*. https://eric.ed.gov/?id=EJ1148889 <sub>[relevance 5/5]</sub>
- Chen, H., Wang, H., Wen, Y., Shen, X., Xu, J., Gu, X., & Song, W. (2025). High School Students&apos; Career Decision-Making Difficulties: A Multi-Factor Analysis Based on Career Construction Theory. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23487 <sub>[relevance 5/5]</sub>
- Wang, F., Jia, J., & Fang, X. (2026). Family Capital, Career-Related Parental Behaviors, and Career Adaptability among Chinese Adolescents: A Three-Wave Longitudinal Study. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251384306 <sub>[relevance 5/5]</sub>
- Martaningsih, S. T., Soenarto, & Istiyono, E. (2019). Evaluation Model of Career Counseling Program in Vocational High School. *International Journal of Evaluation and Research in Education*. https://eric.ed.gov/?id=EJ1220877 <sub>[relevance 5/5]</sub>
- Le, D., Tran-Thi, T., Cao, X., & Giang, T. (2020). A Pilot Result on Applying the Vocational School-Based Program for Vietnamese High School Students Based on a New Individual Guidance Approach. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1262403 <sub>[relevance 5/5]</sub>
- Valach, L., & Young, R. A. (2017). Action: A Bridge between Vocational and Mental Health Counselling. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2017.1370628 <sub>[relevance 5/5]</sub>
- Haug, E. H., Plant, P., Valdimarsdóttir, S., Bergmo-Prvulovic, I., Vuorinen, R., Lovén, A., & Vilhjálmsdóttir, G. (2019). Nordic Research on Educational and Vocational Guidance: A Systematic Literature Review of Thematic Features between 2003 and 2016. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9375-4 <sub>[relevance 5/5]</sub>
- Thenmozhi, C. (2018). Vocational Guidance and Its Strategies. *Shanlax International Journal of Education*. https://eric.ed.gov/?id=EJ1245230 <sub>[relevance 5/5]</sub>
- Sh&#x00E9, & Rochat, K. (2026). "Green Guidance": Which Interventions for Which Problems?. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09703-5 <sub>[relevance 5/5]</sub>
- Sartorius, K. C. (2020). Counseling US Women for Economic Citizenship: Deans of Women and the Beginnings of Vocational Guidance. *Paedagogica Historica: International Journal of the History of Education*. http://dx.doi.org/10.1080/00309230.2020.1818798 <sub>[relevance 5/5]</sub>
- Kouni, Z., & Koutsoukos, M. (2021). Adolescents&apos; Perceptions of Exploring Professional Interests and Preferences Using a Psychometric Tool. *European Journal of Educational Sciences*. https://eric.ed.gov/?id=EJ1293107 <sub>[relevance 5/5]</sub>
- Hearne, L., King, P., Geary, T., & Kenny, N. (2018). &quot;Science of the Singular&quot;: An Explanatory Single Case Study of Whole School Guidance Counselling in Ireland. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9363-8 <sub>[relevance 5/5]</sub>
- Mathiesen, I. H., & Gunnarsdottir, H. M. (2022). Separate Counselling Services in Norwegian Upper Secondary Schools. A Possibility for a Collective Holistic Approach?. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09494-z <sub>[relevance 5/5]</sub>
- Perry, J. C., & Shannon, L. (2017). How Vocational Psychologists Can Make a Difference in K-12 Education. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-016-9335-9 <sub>[relevance 5/5]</sub>
- Carosin, E., Canzittu, D., Loisy, C., Pouyaud, J., & Rossier, J. (2022). Developing Lifelong Guidance and Counselling Prospective by Addressing Individual and Collective Experience of Humanness, Humanity and the World. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09512-0 <sub>[relevance 5/5]</sub>
- Schreiber, M., Gschwend, A., & Iller, M. S. (2020). The Vocational ID -- Connecting Life Design Counselling and Personality Systems Interaction Theory. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1538495 <sub>[relevance 5/5]</sub>
- Sutiman, Sofyan, H., Soenarto, Mutohhari, F., & Nurtanto, M. (2022). Students&apos; Career Decision-Making during Online Learning: The Mediating Roles of Self-Efficacy in Vocational Education. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1352758 <sub>[relevance 5/5]</sub>
- Santilli, S., Ginevra, M. C., Maggio, I. D., Soresi, S., & Nota, L. (2025). Construction and Initial Validation of the Scale &quot;Goals for Future Design of the 2030 Agenda&quot;. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-023-09626-7 <sub>[relevance 5/5]</sub>
- da Silva, R. M., Luna, I. N., Cardoso, P. M. D. S., & Janeiro, I. N. (2023). Effectiveness of Career Construction Counselling in Fostering Career Adaptation Strategies. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09532-4 <sub>[relevance 5/5]</sub>
- Duru, H. (2022). Analysis of Relationships between High School Students&apos; Career Maturity, Career Decision-Making Self-Efficacy, and Career Decision-Making Difficulties. *International Journal of Psychology and Educational Studies*. https://eric.ed.gov/?id=EJ1332191 <sub>[relevance 5/5]</sub>
- Darmayanti, K. K. H., & Salim, R. M. A. (2020). The Enhanced Career Decision-Making Self-Efficacy by Emotional Intelligence Depended on Proactive Personality. *Electronic Journal of Research in Educational Psychology*. http://ojs.ual.es/ojs/index.php/EJREP/article/view/2685/3454 <sub>[relevance 5/5]</sub>
- Charokopaki, A., & Argyropoulou, K. (2019). Optimism, Career Decision Self-Efficacy and Career Indecision among Greek Adolescents. *Education Quarterly Reviews*. https://eric.ed.gov/?id=EJ1292524 <sub>[relevance 5/5]</sub>
- Ulas-Kilic, O., Peila-Shuster, J. J., Demirtas-Zorbaz, S., & Kizildag, S. (2020). Career Decision-Making Self-Efficacy of Young Adolescent Students in Turkey. *International Journal of School & Educational Psychology*. http://dx.doi.org/10.1080/21683603.2018.1552220 <sub>[relevance 5/5]</sub>
- Xing, X., & Rojewski, J. W. (2018). Family Influences on Career Decision-Making Self-Efficacy of Chinese Secondary Vocational Students. *New Waves-Educational Research and Development Journal*. https://eric.ed.gov/?id=EJ1211290 <sub>[relevance 5/5]</sub>
- Sartori, R., Tommasi, F., Hamam, F. A., & Ceschi, A. (2024). Unrevealing the Interplay between Internal and External Factors Leading to Career Decidedness: A Three-Wave Study. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/10384162241263049 <sub>[relevance 5/5]</sub>
- Falco, L. D., & Summers, J. J. (2019). Improving Career Decision Self-Efficacy and STEM Self-Efficacy in High School Girls: Evaluation of an Intervention. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845317721651 <sub>[relevance 5/5]</sub>
- Ogutu, J. P., Odera, P., & Maragia, S. N. (2017). Self-Efficacy as a Predictor of Career Decision Making among Secondary School Students in Busia County, Kenya. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1139690 <sub>[relevance 5/5]</sub>
- El-Hassan, K., & Ghalayini, N. (2020). Parental Attachment Bonds, Dysfunctional Career Thoughts and Career Exploration as Predictors of Career Decision-Making Self-Efficacy of Grade 11 Students. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2019.1645296 <sub>[relevance 5/5]</sub>
- Winga, M. A. (2021). Career Aspirations and Decision Making Self Efficacy: Secondary School Students&apos; Assessment Based on KCSE Exams in Kenya. *Educational Research and Reviews*. https://eric.ed.gov/?id=EJ1296947 <sub>[relevance 5/5]</sub>
- Pordelan, N., Hosseinian, S., & Baei Lashaki, A. (2021). Digital Storytelling: A Tool for Life Design Career Intervention. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-020-10403-0 <sub>[relevance 5/5]</sub>
- Seker, G., & Çapri, B. (2022). The Effect of the Career Psychoeducation Program on the Career Decision Self-Efficacy and Educational Outcome Expectations of Eleventh-Grade Students. *International Journal of Progressive Education*. https://eric.ed.gov/?id=EJ1342685 <sub>[relevance 5/5]</sub>
- Turda, E. S. (2024). The Relationship between Personality Factors, Vocational Identity and Career Decision-Making Self-Efficacy. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1417380 <sub>[relevance 5/5]</sub>
- Pace, U., Viscuso, E., Buzzai, C., Bellomia, O., Al&#x00F9, A., Cibella, S., & Passanisi, A. (2026). The Complex Role Played by Creativity and Competitive Attitude on Career Self-Efficacy among Adolescents. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2595482 <sub>[relevance 5/5]</sub>
- Park, S. H., & Jun, J. (2017). Structural Relationships among Variables Affecting Elementary School Students&apos; Career Preparation Behavior: Using a Multi-Group Structural Equation Approach. *International Electronic Journal of Elementary Education*. https://eric.ed.gov/?id=EJ1165372 <sub>[relevance 5/5]</sub>
- Guo, T., Lu, K., He, T., Huang, M., Xu, Y., & Ni, Y. (2025). The Effect of Professional Ability on the Craftsman Spirit among Secondary Vocational School Students: The Mediating Role of Career Decision-Making Self-Efficacy and the Moderating Role of Goal Achievement. *European Journal of Education*. http://dx.doi.org/10.1111/ejed.70045 <sub>[relevance 5/5]</sub>
- Canzittu, D. (2022). A Framework to Think of School and Career Guidance in a VUCA World. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2020.1825619 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2018). Promoting Career Development in the Early Years of a Person&apos;s Life through Self- and Career Construction Counselling (Using an Integrated, Qualitative + Quantitative Approach): A Case Study. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1365361 <sub>[relevance 5/5]</sub>
- Maree, K. (2024). In Search of Career-Life Meaning: Enhancing the Existential Experience of a Gifted Learner. *Gifted Education International*. http://dx.doi.org/10.1177/02614294241254914 <sub>[relevance 5/5]</sub>
- Cadaret, M. C., & Hartung, P. J. (2021). Efficacy of a Group Career Construction Intervention with Urban Youth of Colour. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2020.1782347 <sub>[relevance 5/5]</sub>
- Cardoso, P., Duarte, M. E., Pacheco, L., & Janeiro, I. N. (2022). Life Design Group-Based Intervention Fostering Vocational Identity, Career Adaptability, and Career Decision-Making Self-Efficacy. *Cypriot Journal of Educational Sciences*. https://eric.ed.gov/?id=EJ1350206 <sub>[relevance 5/5]</sub>
- Peila-Shuster, J. J. (2018). Fostering Hope and Career Adaptability in Children&apos;s Career Development. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1385610 <sub>[relevance 5/5]</sub>
- Briddick, W. C., Sensoy-Briddick, H., & Savickas, S. (2018). Career Construction Materials: The Story of a Career Development Curriculum in a Turkish School. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1423483 <sub>[relevance 5/5]</sub>
- Guichard, J. (2022). From Career Guidance to Designing Lives Acting for Fair and Sustainable Development. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09530-6 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2020). Innovative Career Construction Counselling for a Creative Adolescent. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1504202 <sub>[relevance 5/5]</sub>
- Fidan, T. E. (2019). Vocational Identity and Career Construction in Education. Advances in Educational Marketing, Administration, and Leadership (AEMAL). *IGI Global*. http://dx.doi.org/10.4018/978-1-5225-7772-0 <sub>[relevance 5/5]</sub>
- Cook, A., & Maree, J. G. (2016). Efficacy of Using Career and Self-Construction to Help Learners Manage Career-Related Transitions. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1133705 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2019). Self- And Career Construction Counseling for a Gifted Young Woman in Search of Meaning And Purpose. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9377-2 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2022). Using Integrative Career Construction Counselling to Promote Autobiographicity and Transform Tension into Intention and Action. *Education Sciences*. https://eric.ed.gov/?id=EJ1339512 <sub>[relevance 5/5]</sub>
- Angelini, C., Margottini, M., La Rocca, C., De Carlo, F., Dragoni, D., & Scarpelli, G. (2025). Ricerche in corso. *CADMO*. https://doi.org/10.3280/cad2024-002007 <sub>[relevance 5/5]</sub>
- La Rocca, C., & Margottini, M. (2023). Il Quaderno per riflettere sul Senso della Vita. Orientamento e valori nel progetto di vita di giovani con background migratorio. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp1-2023oa15881 <sub>[relevance 5/5]</sub>
- Spurk, D., Hirschi, A., Wang, M., Valero, D. C., & Kauffeld, S. (2020). Latent profile analysis: A review and “how to” guide of its application within vocational behavior research. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103445 <sub>[relevance 4/5]</sub>
- Knekta, E., Runyon, C., & Eddy, S. L. (2019). One Size Doesn’t Fit All: Using Factor Analysis to Gather Validity Evidence When Using Surveys in Your Research. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.18-04-0064 <sub>[relevance 4/5]</sub>
- Jackson, D., & Bridgstock, R. (2020). What actually works to enhance graduate employability? The relative value of curricular, co-curricular, and extra-curricular learning and paid work. *Higher Education*. https://doi.org/10.1007/s10734-020-00570-x <sub>[relevance 4/5]</sub>
- Fabio, A. D., & Kenny, M. E. (2016). From Decent Work to Decent Lives: Positive Self and Relational Management (PS&amp;RM) in the Twenty-First Century. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00361 <sub>[relevance 4/5]</sub>
- Tavakoli, M., Faraji, A., Vrolijk, J., Molavi, M., Mol, S. T., & Kismihók, G. (2022). An AI-based open recommender system for personalized labor market driven education. *Advanced Engineering Informatics*. https://doi.org/10.1016/j.aei.2021.101508 <sub>[relevance 4/5]</sub>
- Fabio, A. D., & Bucci, O. (2016). Green Positive Guidance and Green Positive Life Counseling for Decent Work and Decent Lives: Some Empirical Results. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00261 <sub>[relevance 4/5]</sub>
- Ward, R., Crick, T., Davenport, J. H., Hanna, P. R., Hayes, A., Irons, A., Miller, K., Moller, F., Prickett, T., & Walters, J. (2023). Using Skills Profiling to Enable Badges and Micro-Credentials to be Incorporated into Higher Education Courses. *Journal of Interactive Media in Education*. https://doi.org/10.5334/jime.807 <sub>[relevance 4/5]</sub>
- Scierri, I. D. M., Bartolucci, M., & Batini, F. (2018). Il successo formativo per prevenire la dispersione: gli effetti di una didattica attiva sul potenziamento delle strategie di studio nella scuola secondaria di primo grado. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/7752 <sub>[relevance 4/5]</sub>
- Dragoni, D., & Margottini, M. (2025). LL’intelligenza artificiale generativa: rischi e opportunità in ambito educativo. Il progetto «CounselorBot» per il supporto tutoriale. *Journal of Educational, Cultural and Psychological Studies (ECPS Journal)*. https://doi.org/10.7358/ecps-2024-030-drma <sub>[relevance 4/5]</sub>
- Schachter, C. (2024). Chapter Intelligenza Artificiale in Higher Education: applicazioni, sfide e rischi. *Directory of Open access Books (OAPEN Foundation)*. https://directory.doabooks.org/handle/20.500.12854/149907 <sub>[relevance 4/5]</sub>
- Ebenezer, C. K. (2025). Teachers&apos; Roles and Choice of Subject Combinations in Jinja District, Uganda. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1492782 <sub>[relevance 4/5]</sub>
- [Autore non disponibile] (2026). How Well Prepared Are Upper Secondary Students to Succeed in Tertiary Education? Education Indicators in Focus. No. 92. *OECD Publishing*. https://doi.org/10.1787/8c3608e1-en <sub>[relevance 4/5]</sub>
- Nasir, A., Hashmi, M. A., Siddique, J. A., Adnan, M., & Kanwal, Z. (2017). Perception of Secondary School Students Regarding Guidance and Counseling in Quetta. *Bulletin of Education and Research*. https://eric.ed.gov/?id=EJ1210247 <sub>[relevance 4/5]</sub>
- Kouni, Z., & Koutsoukos, M. (2019). The Counseling Role of the Teacher in Greek Secondary Schools: Investigating Students&apos; Attitudes toward It. *Education Quarterly Reviews*. https://eric.ed.gov/?id=EJ1274508 <sub>[relevance 4/5]</sub>
- Hatunoglu, B. Y. (2021). The Impressions of School Managers on Psychological Counseling and Guidance Services: A Descriptional Study. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1287213 <sub>[relevance 4/5]</sub>
- Babarovic, T., Devic, I., & Burušic, J. (2019). Fitting the STEM Interests of Middle School Children into the RIASEC Structural Space. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9371-8 <sub>[relevance 4/5]</sub>
- Hambali, I. (2019). Examining the Relevance of Indonesian Vocational High School Career Outcomes to the Labor Market. *Journal of Social Studies Education Research*. https://eric.ed.gov/?id=EJ1213205 <sub>[relevance 4/5]</sub>
- Giacomo, A., Ilaria, B., & Caterina, F. (2026). Parental Interference in Adolescents' Choices and Depressive Symptoms: The Role of Self-Efficacy, School Anxiety, Engagement, and Burnout in a Structural Equation Model. *European Journal of Psychology of Education*. http://dx.doi.org/10.1007/s10212-025-01060-3 <sub>[relevance 4/5]</sub>
- Maree, J. G., & Maree, N. (2021). The Influence of Group Life-Design-Based Counselling on Learners&apos; Academic Self-Construction: A Collective Case Study. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1315439 <sub>[relevance 4/5]</sub>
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
- Verduci, C., Balconi, R., Angelini, C., & Ledonne, G. (2026). Le attitudini dei giovani ad intraprendere il Corso di Laurea in Infermieristica: un’indagine qualitativa. *Dissertation Nursing*. https://doi.org/10.54103/dn/24014 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T2 — T2 (86)</summary>

- Makarova, E., Aeschlimann, B., & Herzog, W. (2019). The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations. *Frontiers in Education*. https://doi.org/10.3389/feduc.2019.00060 <sub>[relevance 5/5]</sub>
- Parmentier, M., Pirsoul, T., & Nils, F. (2019). Examining the impact of emotional intelligence on career adaptability: A two-wave cross-lagged study. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2019.05.052 <sub>[relevance 5/5]</sub>
- Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48 <sub>[relevance 5/5]</sub>
- Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033 <sub>[relevance 5/5]</sub>
- Carletti, C. (2023). Dall’acquisizione delle soft e life skills alla formazione del sé: l’implementazione di un approccio esperienziale attraverso i PCTO per la costruzione di un nuovo sguardo sul mondo. *IUL Research*. https://doi.org/10.57568/iulresearch.v4i8.492 <sub>[relevance 5/5]</sub>
- Femminini, A., & Germani, S. (2026). Competenze trasversali e orientamento professionale: uno studio sull'efficacia dei percorsi di formazione tra scuola e lavoro a partire dall'analisi degli indicatori di qualita. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1764430 <sub>[relevance 5/5]</sub>
- Benvenuti, S., & Tofanini, R. (2020). Competenze trasversali e orientamento. Una nuova lettura delle Linee Guida MIUR (ai tempi del coronavirus). *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1105646 <sub>[relevance 5/5]</sub>
- Marcarini, M. F. R. L. (2022). Il progetto “Rompiscatole”. Gli studenti drop-out come progettisti per migliorare soft skills, creatività e STEAM. *IUL Research*. https://doi.org/10.57568/iulres.v3i6.345 <sub>[relevance 5/5]</sub>
- Carson, R. D., & Reed, P. A. (2015). Pre-College Career Guidance on Student Persistence and Performance at a Small Private University. *Career and Technical Education Research*. https://doi.org/10.5328/cter40.2.99 <sub>[relevance 5/5]</sub>
- Blondeau, L., & Awad, G. H. (2017). Sex Differences in Career Guidance of Undergraduate Math Students and the Relation to Help-Seeking Behaviors. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845316642866 <sub>[relevance 5/5]</sub>
- Wetstone, H., & Rice, K. G. (2023). Enhancing Career Adaptability among University Students: An Intervention Study. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231187910 <sub>[relevance 5/5]</sub>
- Zhang, L., Li, M., & Fan, W. (2025). Thinking Styles and Career Adaptability: The Moderating Role of Perceived Career Support. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09670-x <sub>[relevance 5/5]</sub>
- Jahng, K. E., & Kim, D. (2021). College Students&apos; Adult Attachment and Career Adaptability: Mediation by Maladaptive Perfectionism and Moderation by Gender. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845319869536 <sub>[relevance 5/5]</sub>
- Parola, A., & Marcionetti, J. (2022). Career Decision-Making Difficulties and Life Satisfaction: The Role of Career-Related Parental Behaviors and Career Adaptability. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845321995571 <sub>[relevance 5/5]</sub>
- Karimi, S., Esmaeili, M., & Farani, A. Y. (2026). How Protean Career Orientation Affects Career Decidedness: The Mediating Role of Career Adaptability and Career Decision Self-Efficacy. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09702-6 <sub>[relevance 5/5]</sub>
- Parmentier, M., Pirsoul, T., & Nils, F. (2022). Career Adaptability Profiles and Their Relations with Emotional and Decision-Making Correlates among Belgian Undergraduate Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211005553 <sub>[relevance 5/5]</sub>
- Gheyassi, A., & Alambeigi, A. (2024). Social Capital and Career Adaptability: The Mediating Role of Psychological Capital. *Higher Education, Skills and Work-based Learning*. http://dx.doi.org/10.1108/HESWBL-02-2023-0021 <sub>[relevance 5/5]</sub>
- Li, X., Tao, W., Zhang, J., Luo, J., Cai, Y., Deng, M., Hou, L., Yang, Y., Xu, D., Wang, G., & Shi, W. (2025). Regression Tree Analysis of Factors Influencing Career Adaptability in College Students. *Education & Training*. https://doi.org/10.1108/ET-03-2024-0108 <sub>[relevance 5/5]</sub>
- Alexander, S. L., Skues, J., Wise, L., & Sharp, J. (2025). An Investigation of Occupational Awareness, Career Adaptability and Career Anxiety amongst Tertiary Education Students: Testing a Moderation Model. *Education & Training*. https://doi.org/10.1108/ET-11-2023-0471 <sub>[relevance 5/5]</sub>
- Ma, Y., Bennett, D., & Chen, S. (2023). Perceived Organisational Support and University Students&apos; Career Exploration: The Mediation Role of Career Adaptability. *Higher Education Research and Development*. http://dx.doi.org/10.1080/07294360.2022.2115983 <sub>[relevance 5/5]</sub>
- Kirdök, O., & Bölükbasi, A. (2018). The Role of Senior University Students&apos; Career Adaptability in Predicting Their Subjective Well-Being. *Journal of Education and Training Studies*. https://eric.ed.gov/?id=EJ1175550 <sub>[relevance 5/5]</sub>
- Özalp, E., Özen, H., & Turan, S. (2025). Establishing the Connection between Teacher Leadership and Students&apos; Self-Efficacy: Investigating the Mediating Roles of Students&apos; Career Adaptability. *Educational Planning*. https://eric.ed.gov/?id=EJ1466572 <sub>[relevance 5/5]</sub>
- Kurniasih, H., & Salim, R. M. A. (2022). Perceived Peer Support as a Moderator of the Relationship between Core Self-Evaluations and Career Adaptability among University Students from Papua Region. *Electronic Journal of Research in Educational Psychology*. https://ojs.ual.es/ojs/index.php/EJREP/article/view/4812/7471 <sub>[relevance 5/5]</sub>
- Jia, Y., Hou, Z., Zhang, H., & Xiao, Y. (2022). Future Time Perspective, Career Adaptability, Anxiety, and Career Decision-Making Difficulty: Exploring Mediations and Moderations. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845320941922 <sub>[relevance 5/5]</sub>
- Söner, O. (2025). Mediating Career Transition between Career Decision Competence Expectancy and Career Adaptability and Optimism. *AERA Online Paper Repository*. https://doi.org/10.3102/2194038 <sub>[relevance 5/5]</sub>
- Naderi, M., Esfahani, A. K., & Zahrakar, K. (2025). Efficacy of Online Group Counseling Based on My Career Story (MCS) Approach on Career Adaptability. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09664-9 <sub>[relevance 5/5]</sub>
- Abdul Rahim, N. S., Wan Jaafar, W. M., & Mohamad Arsad, N. (2021). Career Maturity and Career Decision-Making Self-Efficacy as Predictors of Career Adaptability among Students in Foundation Program, Universiti Putra Malaysia. *Asian Journal of University Education*. https://eric.ed.gov/?id=EJ1328494 <sub>[relevance 5/5]</sub>
- Pordelan, N., & Hosseinian, S. (2021). Online Career Counseling Success: The Role of Hardiness and Psychological Capital. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09452-1 <sub>[relevance 5/5]</sub>
- Valach, L., & Young, R. A. (2017). Action: A Bridge between Vocational and Mental Health Counselling. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2017.1370628 <sub>[relevance 5/5]</sub>
- Sartorius, K. C. (2020). Counseling US Women for Economic Citizenship: Deans of Women and the Beginnings of Vocational Guidance. *Paedagogica Historica: International Journal of the History of Education*. http://dx.doi.org/10.1080/00309230.2020.1818798 <sub>[relevance 5/5]</sub>
- Pietrzyk, I., Erdmann, M., Schneider, J., Jacob, M., & Helbig, M. (2025). Guidance Counseling Can Reduce Inequality in University Enrollment in Germany: Results from a Randomized Controlled Trial. *Sociology of Education*. http://dx.doi.org/10.1177/00380407251323888 <sub>[relevance 5/5]</sub>
- Motlova, V., & Honsova, P. (2021). The Effects of a 13-Week Career Development Programme on Career-Adapting Thoughts and Behaviours. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09454-z <sub>[relevance 5/5]</sub>
- Sutiman, Sofyan, H., Soenarto, Mutohhari, F., & Nurtanto, M. (2022). Students&apos; Career Decision-Making during Online Learning: The Mediating Roles of Self-Efficacy in Vocational Education. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1352758 <sub>[relevance 5/5]</sub>
- da Silva, R. M., Luna, I. N., Cardoso, P. M. D. S., & Janeiro, I. N. (2023). Effectiveness of Career Construction Counselling in Fostering Career Adaptation Strategies. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09532-4 <sub>[relevance 5/5]</sub>
- Milot-Lapointe, F., Savard, R., & Le Corff, Y. (2020). Effect of Individual Career Counseling on Psychological Distress: Impact of Career Intervention Components, Working Alliance, and Career Indecision. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-019-09402-6 <sub>[relevance 5/5]</sub>
- Zhang, C., Zhou, J., Dik, B. J., & You, X. (2021). Reciprocal Relation between Authenticity and Career Decision Self-Efficacy: A Longitudinal Study. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845319884641 <sub>[relevance 5/5]</sub>
- Ulas, O., & Yildirim, I. (2019). Influence of Locus of Control, Perceived Career Barriers, Negative Affect, and Hopelessness on Career Decision-Making Self-Efficacy among Turkish University Students. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9370-9 <sub>[relevance 5/5]</sub>
- Gao, W., & Wang, H. (2024). Educational Choice and the Willingness to Apply of Higher Vocational Students in Guangdong Province, China: The Mediating Role of Career Decision-Making Self-Efficacy. *Higher Education Studies*. https://eric.ed.gov/?id=EJ1427319 <sub>[relevance 5/5]</sub>
- Gerçek, M., & Elmas-Atay, S. (2024). Academic Self-Efficacy and Career Decision-Making Self-Efficacy: Effects on Academic Major Satisfaction via Career Optimism. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09568-6 <sub>[relevance 5/5]</sub>
- Ho, K. H., Jaafar, W. M. W., Yusop, Y. M., & T’ng, S. T. (2024). Exploratory Study of Career Decision Self-Efficacy as the Mediator for Decisional Procrastination, Career Exploration and Career Decision Making Difficulties among Malaysian Undergraduates. *International Society for Technology, Education, and Science*. https://eric.ed.gov/?id=ED673072 <sub>[relevance 5/5]</sub>
- Ozlem, U. (2019). The Effects of Career Interventions on University Students&apos; Levels of Career Decision-Making Self-Efficacy: A Meta-Analytic Review. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416219857567 <sub>[relevance 5/5]</sub>
- Huang, J. (2015). Hardiness, Perceived Employability, and Career Decision Self-Efficacy among Taiwanese College Students. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845314562960 <sub>[relevance 5/5]</sub>
- Wang, X., Wang, H., & WenYa, L. (2023). Improving the Quality of Career Decision-Making of Students in Chinese Higher Vocational Colleges. *SAGE Open*. http://dx.doi.org/10.1177/21582440231180105 <sub>[relevance 5/5]</sub>
- Odaci, H., Çikrikçi, N., & Irem Degerli, F. (2023). The Role of Problem-Solving Skills in Career Decision-Making Self-Efficacy and Vocational Outcome Expectations. *International Journal of Educational Reform*. http://dx.doi.org/10.1177/10567879221076084 <sub>[relevance 5/5]</sub>
- Onag, Z., Çevik, S., & Erdem, Y. (2021). Is There a Relationship between the Time Management Skills of Sports Manager Candidates and Career Decision Self-Efficacy?. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1307312 <sub>[relevance 5/5]</sub>
- Cordova, C. G. (2022). The Career Decision-Making Self-Efficacy and Career Action Steps of Humanities Students: A Quantitative Survey Analysis. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:29065062 <sub>[relevance 5/5]</sub>
- Pordelan, N., Sadeghi, A., Abedi, M. R., & Kaedi, M. (2020). Promoting Student Career Decision-Making Self-Efficacy: An Online Intervention. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-019-10003-7 <sub>[relevance 5/5]</sub>
- Zhou, Z., & Wang, H. (2025). The Influence of University Students&apos; Perceived Teacher Support on Career Decision-Making Self-Efficacy: The Moderating Role of Proactive Personality. *Journal of Pedagogical Research*. https://eric.ed.gov/?id=EJ1489468 <sub>[relevance 5/5]</sub>
- Jackson, P. A. (2021). The Predictability of Demographic Academic Factors on the Career Decision Making and Self-Efficacy of African American Freshman College Students. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28492286 <sub>[relevance 5/5]</sub>
- Jang, H. (2017). Testing a Mediation Framework for the Link between LGB Identity and Career Decision-Making Self-Efficacy among Sexual Minority College Students. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:10603118 <sub>[relevance 5/5]</sub>
- Pulliam, N., Ieva, K. P., & Burlew, L. (2017). The Relationship between Perceived Career Barriers and Career Decision Self-Efficacy on Initial Career Choice among Low-Income, First Generation, Pre-Freshman, College-Bound Students. *Journal of College Access*. https://eric.ed.gov/?id=EJ1167471 <sub>[relevance 5/5]</sub>
- Chan, C., & Chen, S. (2025). Social-Cognitive Predictors of College Athletes&apos; Career Decision-Making: A Longitudinal Test of Career Self-Management Model. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251321773 <sub>[relevance 5/5]</sub>
- Fris, D. A. H., Vianen, A. E. M. V., Hooft, E. A. J. V., Hoog, M. D., & Pagter, A. P. J. D. (2025). Career Coaching to Support Medical Student Career Decision-Making: A Randomized Controlled Trial. *Advances in Health Sciences Education*. http://dx.doi.org/10.1007/s10459-025-10409-8 <sub>[relevance 5/5]</sub>
- Canzittu, D. (2022). A Framework to Think of School and Career Guidance in a VUCA World. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2020.1825619 <sub>[relevance 5/5]</sub>
- Barclay, S. R., & Stoltz, K. B. (2016). The Life Design Group: A Case Study Vignette in Group Career Construction Counseling. *Journal of Student Affairs Research and Practice*. http://dx.doi.org/10.1080/19496591.2016.1087859 <sub>[relevance 5/5]</sub>
- Calapa, A. K. (2020). Life Designing in a Collegiate Career Course: The Post-Course Narratives of Students Who Completed a Life Design Career Course. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28332471 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2020). Connecting Conscious Knowledge with Subconscious Advice through Career Construction Counselling to Resolve Career Choice Indecision. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1255519 <sub>[relevance 5/5]</sub>
- Ulas-Kiliç, Ö., & Peila-Shuster, J. J. (2023). A Test of the Career Construction Theory Model of Adaptation with Turkish Final Year Undergraduate Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453221129275 <sub>[relevance 5/5]</sub>
- Merino-Tejedor, E., Serrano-Fernández, M., Boada-Cuerva, M., & Sora, B. (2025). Career Adaptability and Career Construction as Mediating Variables between Hardiness and Vocational Identity. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1462002 <sub>[relevance 5/5]</sub>
- Weinsz, M. M. (2020). Building a Future Career Autobiography: A Mixed Methods Study of the Career Construction and Exploration Processes of NCAA Division I Student-Athletes. *ProQuest LLC*. https://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28154693 <sub>[relevance 5/5]</sub>
- Yang, P. (2019). A Life Journal into the Future: Development of a Storytelling Approach for Establishing Career Identity and Agency in Career Counselling. *Innovations in Education and Teaching International*. http://dx.doi.org/10.1080/14703297.2018.1511445 <sub>[relevance 5/5]</sub>
- Akkermans, J., & Tims, M. (2016). Crafting your Career: How Career Competencies Relate to Career Success via Job Crafting. *Applied Psychology*. https://doi.org/10.1111/apps.12082 <sub>[relevance 4/5]</sub>
- Fabio, A. D., & Kenny, M. E. (2016). From Decent Work to Decent Lives: Positive Self and Relational Management (PS&amp;RM) in the Twenty-First Century. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00361 <sub>[relevance 4/5]</sub>
- Gunawan, W., Creed, P. A., & Glendon, A. I. (2018). Development and Initial Validation of a Perceived Future Employability Scale for Young Adults. *Journal of Career Assessment*. https://doi.org/10.1177/1069072718788645 <sub>[relevance 4/5]</sub>
- Ward, R., Crick, T., Davenport, J. H., Hanna, P. R., Hayes, A., Irons, A., Miller, K., Moller, F., Prickett, T., & Walters, J. (2023). Using Skills Profiling to Enable Badges and Micro-Credentials to be Incorporated into Higher Education Courses. *Journal of Interactive Media in Education*. https://doi.org/10.5334/jime.807 <sub>[relevance 4/5]</sub>
- Marzana, D., Poy, S., Rosina, A., & Sironi, E. (2018). Alternanza scuola-lavoro e sviluppo delle soft skills: un'indagine sulle attese dei giovani. *PubliCatt (Università Cattolica del Sacro Cuore)*. https://doi.org/10.32076/ra10212 <sub>[relevance 4/5]</sub>
- Pagani, V., Rossi, M., Viscuso, G., Benvenuto, G., & Pastori, G. (2025). Rethinking PCTO with Student Voice: opportunities, challenges, and perspectives for combating school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17616 <sub>[relevance 4/5]</sub>
- Piccone, F. (2024). I corsi in Dams per le competenze trasversali:empowerment, professioni, formazione del pubblico musicale. *Iris (Roma Tre University)*. https://hdl.handle.net/11590/546987 <sub>[relevance 4/5]</sub>
- [Autore non disponibile] (2026). How Well Prepared Are Upper Secondary Students to Succeed in Tertiary Education? Education Indicators in Focus. No. 92. *OECD Publishing*. https://doi.org/10.1787/8c3608e1-en <sub>[relevance 4/5]</sub>
- Kumar, D. A., Lau, P. L., Chua, K. H., Idris, M. A., Goh, S. L., & Abdullah, H. S. L. (2025). Perceived Social Support, Resilience and Career Adaptability among Malaysian University Students: A Structural Equation Model. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2586118 <sub>[relevance 4/5]</sub>
- Qiao, X., & Huang, J. (2019). Effect of College Students&apos; Entrepreneurial Self-Efficacy on Entrepreneurial Intention: Career Adaptability as a Mediating Variable. *International Journal of Educational Methodology*. https://eric.ed.gov/?id=EJ1225555 <sub>[relevance 4/5]</sub>
- Cabras, C., & Mondo, M. (2018). Future Orientation as a Mediator between Career Adaptability and Life Satisfaction in University Students. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845317727616 <sub>[relevance 4/5]</sub>
- Gao, W., Tang, W., & Wang, J. (2025). Relationship between Career Adaptability and Competitive Attitudes among Chinese College Students. *Journal of Adolescence*. http://dx.doi.org/10.1002/jad.12475 <sub>[relevance 4/5]</sub>
- Yang, S., & Chang, Y. (2025). The Effects of Presence Meaning and Search Meaning on College Students&apos; Career Adaptability. *Educational Research and Reviews*. https://eric.ed.gov/?id=EJ1471249 <sub>[relevance 4/5]</sub>
- Soylu, Y., Siyez, D. M., & Ozeren, E. (2021). Gender Perception, Career Optimism and Career Adaptability among University Students: The Mediating Role of Personal Growth Initiative. *International Journal of Progressive Education*. https://eric.ed.gov/?id=EJ1286340 <sub>[relevance 4/5]</sub>
- Wang, K., Li, L., Li, J., Chen, H., He, B., & Li, L. (2022). An Exploration of Students&apos; Attitudes toward Employment Services in Private Schools: The Case of the Sanya Institute of Technology. *SAGE Open*. http://dx.doi.org/10.1177/21582440221109590 <sub>[relevance 4/5]</sub>
- Chan, C. (2020). Factors Affecting Career Goals of Taiwanese College Athletes from Perspective of Social Cognitive Career Theory. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845318793234 <sub>[relevance 4/5]</sub>
- Lee, H. (2022). The Influences of College Life Adaptation and Career Decision Self-Efficacy on Career Achievement Stress: Focus on Students Majoring in Piano Performance in South Korea. *International Journal of Music Education*. http://dx.doi.org/10.1177/02557614211050991 <sub>[relevance 4/5]</sub>
- Brougham, D., & Haar, J. (2017). Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Employees’ perceptions of our future workplace. *Journal of Management & Organization*. https://doi.org/10.1017/jmo.2016.55 <sub>[relevance 3/5]</sub>
- Kruskopf, S., Lobbas, C., Meinander, H., Söderling, K., Martikainen, M., & Lehner, O. M. (2020). Digital Accounting and the Human Factor: Theory and Practice. *ACRN Journal of Finance and Risk Perspectives*. https://doi.org/10.35944/jofrp.2020.9.1.006 <sub>[relevance 3/5]</sub>
- Fraser, C., Duignan, G., Stewart, D., & Rodrigues, A. (2019). Overt and covert: Successful strategies for building employability skills of vocational education graduates. *Journal of Teaching and Learning for Graduate Employability*. https://doi.org/10.21153/jtlge2019vol10no1art782 <sub>[relevance 3/5]</sub>
- Alam, M. J., Ogawa, K., & Islam, S. R. B. (2022). Importance of Skills Development for Ensuring Graduates Employability: The Case of Bangladesh. *Social Sciences*. https://doi.org/10.3390/socsci11080360 <sub>[relevance 3/5]</sub>
- Peng, M. Y., Wang, L., Yue, X., Yan, X., & Feng, Y. (2021). A Study on the Influence of Multi-Teaching Strategy Intervention Program on College Students’ Absorptive Capacity and Employability. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2021.631958 <sub>[relevance 3/5]</sub>
- Melacarne, C., & Orefice, C. (2018). Soft skills e occupabilità giovanile. *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1059034 <sub>[relevance 3/5]</sub>
- Torre, E. M. T. (2013). Resilienza e bilancio di competenze per gli studenti universitari: sperimentazione nel corso di laurea in Scienze della formazione primaria e nel Master Esperto nei processi educativi in adolescenza. *Institutional Research Information System University of Turin (University of Turin)*. http://hdl.handle.net/2318/141433 <sub>[relevance 3/5]</sub>
- Chen, Y., Ali, S. K. S., Zulnaidi, H., & Basar, A. (2025). The Influence of Physical Activity on University Students&apos; Career Adaptability: A Chain-Mediated Model. *SAGE Open*. http://dx.doi.org/10.1177/21582440251343940 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T5 — T5 (73)</summary>

- Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635 <sub>[relevance 5/5]</sub>
- Ricciardi, M. (2021). Per costruire competenze orientative: ambienti di apprendimento e professionalità docente. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.7346/-fei-xix-02-21_13 <sub>[relevance 5/5]</sub>
- Otwine, A., Matagi, L., & Baguma, P. (2025). Career Self-Concept of Students and School-Based Career Guidance and Counseling. A Case Study of Secondary Schools in Ankole Sub-Region Southwestern Uganda. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2422629 <sub>[relevance 5/5]</sub>
- Kamm, C., Gebhardt, A., Gonon, P., Brühwiler, C., & Dernbach-Stolz, S. (2020). Learners&apos; Perceptions of a Career Guidance Curriculum in Different School-Based Support Systems in Switzerland. *Journal of Vocational Education and Training*. http://dx.doi.org/10.1080/13636820.2019.1610474 <sub>[relevance 5/5]</sub>
- Segbenya, M., Dankyi, L. A., Dankyi, J. K., Agyei, P. M., & Minadzi, V. M. (2023). Sixty-Six Years of a Guidance Service Delivery in Ghana: Analysis of Stakeholders&apos; Attitudes and Perceived Relevance on Career Success. *Cogent Education*. http://dx.doi.org/10.1080/2331186X.2023.2188805 <sub>[relevance 5/5]</sub>
- Mudulia, M. A., Ayiro, L. P., & Kipsoi, E. (2017). Relationship between Forms of Career Guidance, Academic Performance and Subsequent Career Choice of High School Girls: A Case of Vihiga County, Kenya. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1143834 <sub>[relevance 5/5]</sub>
- Nightingale, M., Iakovidou, E., & Janta, B. (2020). Career Guidance in Schools: Research with Schools and Providers of Career Guidance Services in Cambridgeshire and Peterborough. Research Report. RR-4491-CA. *RAND Europe*. https://doi.org/10.7249/RR4491 <sub>[relevance 5/5]</sub>
- Kuijpers, M. (2019). Career Guidance in Collaboration between Schools and Work Organisations. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1548007 <sub>[relevance 5/5]</sub>
- Abubakar, I. A. (2019). Career Guidance Services in Public Senior Secondary Schools in Kano, Nigeria. *Asian Journal of University Education*. https://eric.ed.gov/?id=EJ1238726 <sub>[relevance 5/5]</sub>
- [Autore non disponibile] (2021). Career Readiness in the Pandemic: Insights from New International Research for Secondary Schools. OECD Education Policy Perspectives. No. 44. *OECD Publishing*. https://doi.org/10.1787/8b1215dc-en <sub>[relevance 5/5]</sub>
- Yuen, M., Yau, F. S. Y., Tsui, J. Y. C., Shao, S. S. Y., Tsang, J. C. T., & Lee, B. S. F. (2019). Career Education and Vocational Training in Hong Kong: Implications for School-Based Career Counselling. *International Journal for the Advancement of Counselling*. http://dx.doi.org/10.1007/s10447-018-9361-z <sub>[relevance 5/5]</sub>
- Holt-White, E., Montacute, R., & Tibbs, L. (2022). Paving the Way: Careers Guidance in Secondary Schools. *Sutton Trust*. https://www.suttontrust.com/wp-content/uploads/2022/03/Paving-the-Way-1.pdf <sub>[relevance 5/5]</sub>
- Buckley, S. (2024). Global Assessment // Local Impact. Snapshots. Issue 18. *Australian Council for Educational Research*. https://research.acer.edu.au/cgi/viewcontent.cgi?article=1019&context=snapshots <sub>[relevance 5/5]</sub>
- Roy, P. (2020). Career Guidance: A Way of Life. *Online Submission*. https://eric.ed.gov/?id=ED613308 <sub>[relevance 5/5]</sub>
- Percy, C., & Tanner, E. (2023). Careers Hubs: Pilot of a Place-Based School Improvement Network in England. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2044014 <sub>[relevance 5/5]</sub>
- Li, T., Tien, H. S., Gu, J., & Wang, J. (2023). The Relationship between Social Support and Career Adaptability: The Chain Mediating Role of Perceived Career Barriers and Career Maturity. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09515-x <sub>[relevance 5/5]</sub>
- Parmentier, M., Pirsoul, T., & Nils, F. (2022). Career Adaptability Profiles and Their Relations with Emotional and Decision-Making Correlates among Belgian Undergraduate Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211005553 <sub>[relevance 5/5]</sub>
- Wen, Y., Wang, C., Xie, Z., Wen, F., & Zuo, B. (2026). Parental Career-Related Behavior Transitions and Career Adaptability among Chinese Secondary Vocational Students: School Interpersonal Support as a Mediator. *School Psychology International*. http://dx.doi.org/10.1177/01430343261446897 <sub>[relevance 5/5]</sub>
- Söner, O. (2025). Mediating Career Transition between Career Decision Competence Expectancy and Career Adaptability and Optimism. *AERA Online Paper Repository*. https://doi.org/10.3102/2194038 <sub>[relevance 5/5]</sub>
- Al-Waqfi, M. A., Tlaiss, H., & Ghoudi, K. (2023). Career Adaptability as a Predictor of Job Search Intentions and Career Readiness of Young Adults in the United Arab Emirates. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231157759 <sub>[relevance 5/5]</sub>
- Monteiro, S., Taveira, M. D. C., & Almeida, L. (2019). Career Adaptability and University-to-Work Transition: Effects on Graduates&apos; Employment Status. *Education & Training*. http://dx.doi.org/10.1108/ET-10-2018-0206 <sub>[relevance 5/5]</sub>
- Sharma, Y., Madan, A., Suri, A., Sijariya, R., Lohani, V. J., & Jindal, L. (2024). Building Career Resilience: The Interplay between University Life Satisfaction, Career Decision, and Career Adaptability. *International Journal of Learning and Change*. http://dx.doi.org/10.1504/IJLC.2024.140902 <sub>[relevance 5/5]</sub>
- Han, H., & Rojewski, J. W. (2015). Gender-Specific Models of Work-Bound Korean Adolescents' Social Supports and Career Adaptability on Subsequent Job Satisfaction. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845314545786 <sub>[relevance 5/5]</sub>
- Khalid, K., & Ahmad, A. M. (2021). The Relationship between Employability Skills and Career Adaptability: A Case of Undergraduate Students of the United Arab Emirates. *Higher Education, Skills and Work-based Learning*. http://dx.doi.org/10.1108/HESWBL-08-2020-0175 <sub>[relevance 5/5]</sub>
- Holliday, G. (2023). Exploring the Relationship between Career Adaptability and Transferable Skills: An Intervention Study. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:30571250 <sub>[relevance 5/5]</sub>
- LaGree, D., Tefertiller, A., & Olsen, K. (2021). Preparing Mass Communications Students for an Evolving Industry: The Influence of Emotional Intelligence and Extracurricular Involvement on Career Adaptability. *Journalism and Mass Communication Educator*. http://dx.doi.org/10.1177/1077695820924303 <sub>[relevance 5/5]</sub>
- Nweze, T., & Okolie, U. C. (2015). Effective Vocational Guidance and Counselling Programmes: Creating Opportunities for Harnessing Potentials of Street Beggars. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1077464 <sub>[relevance 5/5]</sub>
- Martaningsih, S. T., Soenarto, & Istiyono, E. (2019). Evaluation Model of Career Counseling Program in Vocational High School. *International Journal of Evaluation and Research in Education*. https://eric.ed.gov/?id=EJ1220877 <sub>[relevance 5/5]</sub>
- Le, D., Tran-Thi, T., Cao, X., & Giang, T. (2020). A Pilot Result on Applying the Vocational School-Based Program for Vietnamese High School Students Based on a New Individual Guidance Approach. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1262403 <sub>[relevance 5/5]</sub>
- Mathiesen, I. H., & Gunnarsdottir, H. M. (2022). Separate Counselling Services in Norwegian Upper Secondary Schools. A Possibility for a Collective Holistic Approach?. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09494-z <sub>[relevance 5/5]</sub>
- Perry, J. C., & Shannon, L. (2017). How Vocational Psychologists Can Make a Difference in K-12 Education. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-016-9335-9 <sub>[relevance 5/5]</sub>
- Carosin, E., Canzittu, D., Loisy, C., Pouyaud, J., & Rossier, J. (2022). Developing Lifelong Guidance and Counselling Prospective by Addressing Individual and Collective Experience of Humanness, Humanity and the World. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09512-0 <sub>[relevance 5/5]</sub>
- Motlova, V., & Honsova, P. (2021). The Effects of a 13-Week Career Development Programme on Career-Adapting Thoughts and Behaviours. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09454-z <sub>[relevance 5/5]</sub>
- Ebner, K., & Paul, K. I. (2023). The Career Decision-Making Adaptability Score: Exploration and Validation of Its Predictive Power for Subjective and Objective Career Success. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09540-4 <sub>[relevance 5/5]</sub>
- Santilli, S., Ginevra, M. C., Di Maggio, I., Soresi, S., & Nota, L. (2022). In the Same Boat? An Online Group Career Counseling with a Group of Young Adults in the Time of COVID-19. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09505-z <sub>[relevance 5/5]</sub>
- Kim, B., Lee, B. H., Ha, G., Lee, H. K., & Lee, S. M. (2015). Examining Longitudinal Relationships between Dysfunctional Career Thoughts and Career Decision-Making Self-Efficacy in School-to-Work Transition. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845315578903 <sub>[relevance 5/5]</sub>
- Zhou, D., Zhou, H., & Jiang, M. (2025). The Impact of College Students&apos; Learning Engagement on Employability: The Mediating Role of Career Decision-Making Self-Efficacy. *Chinese Education & Society*. http://dx.doi.org/10.1080/10611932.2025.2465524 <sub>[relevance 5/5]</sub>
- Frazier, R., Bendixen, L. D., & Hoskins, W. J. (2019). Exploring the Role of Self-Efficacy in Prospective Teachers&apos; Career Decision-Making. *Journal of Ethnographic & Qualitative Research*. http://www.jeqr.org/previous-volumes-1 <sub>[relevance 5/5]</sub>
- Wang, X., Wang, H., & WenYa, L. (2023). Improving the Quality of Career Decision-Making of Students in Chinese Higher Vocational Colleges. *SAGE Open*. http://dx.doi.org/10.1177/21582440231180105 <sub>[relevance 5/5]</sub>
- Chao, S., Chen, R. K., Grizzell, S. T., Wilson, K. B., & Lewis, T. A. (2022). Factors Influencing the Career Decision Self-Efficacy and Outcome Expectations of College Students with Disabilities. *Rehabilitation Research, Policy, and Education*. http://dx.doi.org/10.1891/RE-21-30 <sub>[relevance 5/5]</sub>
- Chan, C., & Chen, S. (2025). Social-Cognitive Predictors of College Athletes&apos; Career Decision-Making: A Longitudinal Test of Career Self-Management Model. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251321773 <sub>[relevance 5/5]</sub>
- Fris, D. A. H., Vianen, A. E. M. V., Hooft, E. A. J. V., Hoog, M. D., & Pagter, A. P. J. D. (2025). Career Coaching to Support Medical Student Career Decision-Making: A Randomized Controlled Trial. *Advances in Health Sciences Education*. http://dx.doi.org/10.1007/s10459-025-10409-8 <sub>[relevance 5/5]</sub>
- Song, C., Xu, X., & Hashim, S. B. (2025). How Does Perceived Social Support Affect the Career Satisfaction of Chinese College Graduates in Their Early Careers? A Chain Mediation Model. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09667-6 <sub>[relevance 5/5]</sub>
- Canzittu, D. (2022). A Framework to Think of School and Career Guidance in a VUCA World. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2020.1825619 <sub>[relevance 5/5]</sub>
- Hall, M. E. (2018). Dual-Career Couple Counselling: An Elaboration of Life-Design Paradigm. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416218777882 <sub>[relevance 5/5]</sub>
- Maree, J. G., & Nortjé, M. (2023). Enhancing the Sense of Self of a Mid-Career Woman through Career Construction Counselling. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09520-0 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2026). Integrative Career Construction Counselling with Seriously Disadvantaged, Unemployed Black Youths: Semi-Longitudinal, Exploratory Research. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2606373 <sub>[relevance 5/5]</sub>
- Ginevra, M. C., Di Maggio, I., Nota, L., & Soresi, S. (2017). Stimulating Resources to Cope with Challenging Times and New Realities: Effectiveness of a Career Intervention. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-016-9331-0 <sub>[relevance 5/5]</sub>
- Wehmeyer, M. L., Nota, L., Soresi, S., Shogren, K. A., Morningstar, M. E., Ferrari, L., Sgaramella, T. M., & DiMaggio, I. (2019). A Crisis in Career Development: Life Designing and Implications for Transition. *Career Development and Transition for Exceptional Individuals*. http://dx.doi.org/10.1177/2165143417750092 <sub>[relevance 5/5]</sub>
- Fidan, T. E. (2019). Vocational Identity and Career Construction in Education. Advances in Educational Marketing, Administration, and Leadership (AEMAL). *IGI Global*. http://dx.doi.org/10.4018/978-1-5225-7772-0 <sub>[relevance 5/5]</sub>
- Cook, A., & Maree, J. G. (2016). Efficacy of Using Career and Self-Construction to Help Learners Manage Career-Related Transitions. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1133705 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2020). Counselling for Self- and Career Construction Outcomes for an Adolescent Boy with Tourette&apos;s Disorder: Single Participant Intervention Research. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2020.1787401 <sub>[relevance 5/5]</sub>
- Peila-Shuster, J. J., Tandy, K. N., & Gonzalez-Voller, J. (2021). Turning the Page: A Career Construction Counseling Group Design for Mid-to-Late Career Unemployed Adults. *Journal for Specialists in Group Work*. http://dx.doi.org/10.1080/01933922.2021.1900957 <sub>[relevance 5/5]</sub>
- Weinsz, M. M. (2020). Building a Future Career Autobiography: A Mixed Methods Study of the Career Construction and Exploration Processes of NCAA Division I Student-Athletes. *ProQuest LLC*. https://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28154693 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2017). Mid-Career Construction Counselling to Instill Spiritual Awareness and Allay Fear. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1163260 <sub>[relevance 5/5]</sub>
- Jackson, D. (2016). Re-conceptualising graduate employability: the importance of pre-professional identity. *Higher Education Research & Development*. https://doi.org/10.1080/07294360.2016.1139551 <sub>[relevance 4/5]</sub>
- Trentin, G. (2019). Mappe concettuali, flussi di conoscenza e sviluppo professionale continuo. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.13128/formare-16990 <sub>[relevance 4/5]</sub>
- Massaro, S. (2015). Orientamento e formazione insegnanti. Un modello di formazione del tutor di tirocinio. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. http://hdl.handle.net/11586/278959 <sub>[relevance 4/5]</sub>
- Hinostroza Huacho, M. T. (2026). Desempeño docente tutor y actitudes hacia el estudio en estudiantes de nivel secundaria de Tápuc. *Llimpi*. https://doi.org/10.54943/lree.v6i1.818 <sub>[relevance 4/5]</sub>
- Qiao, X., & Huang, J. (2019). Effect of College Students&apos; Entrepreneurial Self-Efficacy on Entrepreneurial Intention: Career Adaptability as a Mediating Variable. *International Journal of Educational Methodology*. https://eric.ed.gov/?id=EJ1225555 <sub>[relevance 4/5]</sub>
- Drabik-Podgórna, V., & Podgórny, M. (2022). Decent Work in Poland: A Preliminary Study. Suggestions for Educational and Counselling Practice. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09548-w <sub>[relevance 4/5]</sub>
- Aisenson, G., Legaspi, L. P. M., Valenzuela, V., Czerniuk, R., Miguelez, V. V., Moulia, L., Larriba, G., Solano, L., & Alonso, D. E. (2022). Guidance and Education, an Analysis of Young Peoples&apos; Discontinuous School Pathways: The Guidance-Oriented Approach of Educational Institutions. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09546-y <sub>[relevance 4/5]</sub>
- Wang, K., Li, L., Li, J., Chen, H., He, B., & Li, L. (2022). An Exploration of Students&apos; Attitudes toward Employment Services in Private Schools: The Case of the Sanya Institute of Technology. *SAGE Open*. http://dx.doi.org/10.1177/21582440221109590 <sub>[relevance 4/5]</sub>
- Hambali, I. (2019). Examining the Relevance of Indonesian Vocational High School Career Outcomes to the Labor Market. *Journal of Social Studies Education Research*. https://eric.ed.gov/?id=EJ1213205 <sub>[relevance 4/5]</sub>
- Haddad, B., & Marx, A. A. (2018). Student Perceptions of Soft Skills &amp; Career Decision Self-Efficacy through Participation in SAE. *Journal of Agricultural Education*. https://eric.ed.gov/?id=EJ1200386 <sub>[relevance 4/5]</sub>
- Kleynhans, R., Nel, P., & Maree, K. (2024). Performing Artists&apos; Career Trajectory from a Career Construction Perspective. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2364599 <sub>[relevance 4/5]</sub>
- Callanan, G., & Perri, D. (2020). Constructing Construction Careers: The Case for the Building Trades. *Education & Training*. http://dx.doi.org/10.1108/ET-06-2019-0117 <sub>[relevance 4/5]</sub>
- Estrada, M., Hernandez, P. R., & Schultz, P. W. (2018). A Longitudinal Study of How Quality Mentorship and Research Experience Integrate Underrepresented Minorities into STEM Careers. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.17-04-0066 <sub>[relevance 3/5]</sub>
- Fraser, C., Duignan, G., Stewart, D., & Rodrigues, A. (2019). Overt and covert: Successful strategies for building employability skills of vocational education graduates. *Journal of Teaching and Learning for Graduate Employability*. https://doi.org/10.21153/jtlge2019vol10no1art782 <sub>[relevance 3/5]</sub>
- Zinn, B., Raisch, K. P., & Reimann, J. (2019). Analysing training needs of TVET teachers in South Africa: An empirical study. *International Journal for Research in Vocational Education and Training*. https://doi.org/10.13152/ijrvet.6.2.4 <sub>[relevance 3/5]</sub>
- Formenti, L. (2018). Esperti di incertezza: il tutor come connettore sistemico. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/189357 <sub>[relevance 3/5]</sub>
- Ibarra Uribe, L. M., & Fonseca Bautista, C. D. (2026). Características, alcances y limitaciones de la acción tutorial en el bachillerato. El papel del docente – tutor. *LATAM Revista Latinoamericana de Ciencias Sociales y Humanidades*. https://doi.org/10.56712/latam.v7i1.5478 <sub>[relevance 3/5]</sub>
- Calle-Molina, M. A. (2026). La figura del tutor personalizado en educación superior a través de la inteligencia generativa. Una mirada desde el estudiante y el docente universitario. *KIRIA: Revista Científica Multidisciplinaria*. https://doi.org/10.53877/tt8r1m54 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T7 — T7 (59)</summary>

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
- Skovhus, R. B., & Thomsen, R. (2022). Using Critical Psychology in Analysis of Career Guidance and Counselling. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2050672 <sub>[relevance 5/5]</sub>
- Draaisma, A., Meijers, F., & Kuijpers, M. (2018). The Development of Strong Career Learning Environments: The Project &apos;Career Orientation and Guidance&apos; in Dutch Vocational Education. *Journal of Vocational Education and Training*. http://dx.doi.org/10.1080/13636820.2017.1392995 <sub>[relevance 5/5]</sub>
- Medugorac, V., Šverko, I., & Babarovic, T. (2020). Careers in Sustainability: An Application of Social Cognitive Career Theory. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-019-09413-3 <sub>[relevance 5/5]</sub>
- Murat, M. H., & Ozdemir, N. K. (2020). Career Adaptabilities of Rural Gifted Adolescents in Turkey. *Gifted Education International*. http://dx.doi.org/10.1177/0261429420940812 <sub>[relevance 5/5]</sub>
- Santilli, S., Di Maggio, I., Ginevra, M. C., Nota, L., & Soresi, S. (2023). Stories of Courage in a Group of Asylum Seekers for an Inclusive and Sustainable Future. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09495-y <sub>[relevance 5/5]</sub>
- Sh&#x00E9, & Rochat, K. (2026). "Green Guidance": Which Interventions for Which Problems?. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09703-5 <sub>[relevance 5/5]</sub>
- Minta, J., & Kargul, J. (2016). Significance of Educational and Vocational Counselling in Low-Skilled People's Narratives. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2016.1150961 <sub>[relevance 5/5]</sub>
- Carosin, E., Canzittu, D., Loisy, C., Pouyaud, J., & Rossier, J. (2022). Developing Lifelong Guidance and Counselling Prospective by Addressing Individual and Collective Experience of Humanness, Humanity and the World. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09512-0 <sub>[relevance 5/5]</sub>
- Zambelli, C., Marcionetti, J., & Rossier, J. (2023). Representations of Decent Work and Its Antecedents among Vocational Guidance and Career Counselling Specialists. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2124401 <sub>[relevance 5/5]</sub>
- Santilli, S., Ginevra, M. C., Maggio, I. D., Soresi, S., & Nota, L. (2025). Construction and Initial Validation of the Scale &quot;Goals for Future Design of the 2030 Agenda&quot;. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-023-09626-7 <sub>[relevance 5/5]</sub>
- Santilli, S., Ginevra, M. C., Di Maggio, I., Soresi, S., & Nota, L. (2022). In the Same Boat? An Online Group Career Counseling with a Group of Young Adults in the Time of COVID-19. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09505-z <sub>[relevance 5/5]</sub>
- Bullock-Yowell, E., & Reardon, R. C. (2022). Using the Self-Directed Search in the Career Construction Interview. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09478-z <sub>[relevance 5/5]</sub>
- Guichard, J. (2022). From Career Guidance to Designing Lives Acting for Fair and Sustainable Development. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09530-6 <sub>[relevance 5/5]</sub>
- Carnemolla, P., & Galea, N. (2021). Why Australian Female High School Students Do Not Choose Construction as a Career: A Qualitative Investigation into Value Beliefs about the Construction Industry. *Journal of Engineering Education*. http://dx.doi.org/10.1002/jee.20428 <sub>[relevance 5/5]</sub>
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
- Drabik-Podgórna, V., & Podgórny, M. (2022). Decent Work in Poland: A Preliminary Study. Suggestions for Educational and Counselling Practice. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09548-w <sub>[relevance 4/5]</sub>
- Preble, B. C. (2016). Getting Your Counselor to Support Technology Education. *Technology and Engineering Teacher*. https://www.iteea.org/Publications/Journals/TET/TETSept2016.aspx <sub>[relevance 4/5]</sub>
- Wong, S. (2021). Life Themes of a Slash Worker in Hong Kong Identified through a Career Construction Interview. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1921697 <sub>[relevance 4/5]</sub>
- Zhu, J., Lu, Y., Zhao, Y., Zhang, H., & Ran, F. (2023). International Students&apos; Career Construction from Hospitality Internship: A Qualitative Approach. *SAGE Open*. http://dx.doi.org/10.1177/21582440231216164 <sub>[relevance 4/5]</sub>
- Callanan, G., & Perri, D. (2020). Constructing Construction Careers: The Case for the Building Trades. *Education & Training*. http://dx.doi.org/10.1108/ET-06-2019-0117 <sub>[relevance 4/5]</sub>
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
- Steingrímsdóttir, S. H., & Halldórsdóttir, S. (2016). Exacerbated Vulnerability in Existential Changes: The Essence of Dealing with Reduced Working Capacity. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9297-3 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T11 — T11 (45)</summary>

- Nwamuo, P. A., & Ugonna, C. E. (2015). Counselling for Occupational Development. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1086326 <sub>[relevance 5/5]</sub>
- Blondeau, L., & Awad, G. H. (2017). Sex Differences in Career Guidance of Undergraduate Math Students and the Relation to Help-Seeking Behaviors. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845316642866 <sub>[relevance 5/5]</sub>
- Parola, A., & Marcionetti, J. (2022). Career Decision-Making Difficulties and Life Satisfaction: The Role of Career-Related Parental Behaviors and Career Adaptability. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845321995571 <sub>[relevance 5/5]</sub>
- Alexander, S. L., Skues, J., Wise, L., & Sharp, J. (2025). An Investigation of Occupational Awareness, Career Adaptability and Career Anxiety amongst Tertiary Education Students: Testing a Moderation Model. *Education & Training*. https://doi.org/10.1108/ET-11-2023-0471 <sub>[relevance 5/5]</sub>
- Jia, Y., Hou, Z., Zhang, H., & Xiao, Y. (2022). Future Time Perspective, Career Adaptability, Anxiety, and Career Decision-Making Difficulty: Exploring Mediations and Moderations. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845320941922 <sub>[relevance 5/5]</sub>
- Monteiro, S., Taveira, M. D. C., & Almeida, L. (2019). Career Adaptability and University-to-Work Transition: Effects on Graduates&apos; Employment Status. *Education & Training*. http://dx.doi.org/10.1108/ET-10-2018-0206 <sub>[relevance 5/5]</sub>
- Han, H., & Rojewski, J. W. (2015). Gender-Specific Models of Work-Bound Korean Adolescents' Social Supports and Career Adaptability on Subsequent Job Satisfaction. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845314545786 <sub>[relevance 5/5]</sub>
- Kara, A. (2026). A Test of the Career Construction Model of Adaptation in a Sample of Turkish Undergraduate Students: A Two-Wave Longitudinal Mediation Study. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09696-1 <sub>[relevance 5/5]</sub>
- Andreassen, I. H., Einarsdóttir, S., Lerkkanen, J., Thomsen, R., & Wikstrand, F. (2019). Diverse Histories, Common Ground and a Shared Future: The Education of Career Guidance and Counselling Professionals in the Nordic Countries. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-09386-9 <sub>[relevance 5/5]</sub>
- Atitsogbe, K. A., & Bernaud, J. (2024). Vocational Values Scale: Initial Development and Testing of the Student Form (VVS-S). *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09561-z <sub>[relevance 5/5]</sub>
- Ebner, K., & Paul, K. I. (2023). The Career Decision-Making Adaptability Score: Exploration and Validation of Its Predictive Power for Subjective and Objective Career Success. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09540-4 <sub>[relevance 5/5]</sub>
- Milot-Lapointe, F., Savard, R., & Le Corff, Y. (2020). Effect of Individual Career Counseling on Psychological Distress: Impact of Career Intervention Components, Working Alliance, and Career Indecision. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-019-09402-6 <sub>[relevance 5/5]</sub>
- Zhang, C., Zhou, J., Dik, B. J., & You, X. (2021). Reciprocal Relation between Authenticity and Career Decision Self-Efficacy: A Longitudinal Study. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845319884641 <sub>[relevance 5/5]</sub>
- Duru, H. (2022). Analysis of Relationships between High School Students&apos; Career Maturity, Career Decision-Making Self-Efficacy, and Career Decision-Making Difficulties. *International Journal of Psychology and Educational Studies*. https://eric.ed.gov/?id=EJ1332191 <sub>[relevance 5/5]</sub>
- Kim, B., Lee, B. H., Ha, G., Lee, H. K., & Lee, S. M. (2015). Examining Longitudinal Relationships between Dysfunctional Career Thoughts and Career Decision-Making Self-Efficacy in School-to-Work Transition. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845315578903 <sub>[relevance 5/5]</sub>
- Zhou, D., Zhou, H., & Jiang, M. (2025). The Impact of College Students&apos; Learning Engagement on Employability: The Mediating Role of Career Decision-Making Self-Efficacy. *Chinese Education & Society*. http://dx.doi.org/10.1080/10611932.2025.2465524 <sub>[relevance 5/5]</sub>
- Ulas, O., & Yildirim, I. (2019). Influence of Locus of Control, Perceived Career Barriers, Negative Affect, and Hopelessness on Career Decision-Making Self-Efficacy among Turkish University Students. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9370-9 <sub>[relevance 5/5]</sub>
- Gao, W., & Wang, H. (2024). Educational Choice and the Willingness to Apply of Higher Vocational Students in Guangdong Province, China: The Mediating Role of Career Decision-Making Self-Efficacy. *Higher Education Studies*. https://eric.ed.gov/?id=EJ1427319 <sub>[relevance 5/5]</sub>
- Charokopaki, A., & Argyropoulou, K. (2019). Optimism, Career Decision Self-Efficacy and Career Indecision among Greek Adolescents. *Education Quarterly Reviews*. https://eric.ed.gov/?id=EJ1292524 <sub>[relevance 5/5]</sub>
- Ho, K. H., Jaafar, W. M. W., Yusop, Y. M., & T’ng, S. T. (2024). Exploratory Study of Career Decision Self-Efficacy as the Mediator for Decisional Procrastination, Career Exploration and Career Decision Making Difficulties among Malaysian Undergraduates. *International Society for Technology, Education, and Science*. https://eric.ed.gov/?id=ED673072 <sub>[relevance 5/5]</sub>
- Rossier, J., Rochat, S., Sovet, L., & Bernaud, J. (2022). Validation of a French Version of the Career Decision-Making Difficulties Questionnaire: Relationships with Self-Esteem and Self-Efficacy. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211009975 <sub>[relevance 5/5]</sub>
- Ozlem, U. (2019). The Effects of Career Interventions on University Students&apos; Levels of Career Decision-Making Self-Efficacy: A Meta-Analytic Review. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416219857567 <sub>[relevance 5/5]</sub>
- Jang, H., Smith, C. K., & Duys, D. K. (2021). LGB Identity and Career Decision-Making Self-Efficacy among Sexual Minority College Students. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09428-1 <sub>[relevance 5/5]</sub>
- Baglama, B., & Uzunboylu, H. (2017). The Relationship between Career Decision-Making Self-Efficacy and Vocational Outcome Expectations of Preservice Special Education Teachers. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1163291 <sub>[relevance 5/5]</sub>
- Onag, Z., Çevik, S., & Erdem, Y. (2021). Is There a Relationship between the Time Management Skills of Sports Manager Candidates and Career Decision Self-Efficacy?. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1307312 <sub>[relevance 5/5]</sub>
- Cheng, S., & Sin, K. F. (2021). Thinking Styles and Career Decision-Making Self-Efficacy among Deaf or Hard of Hearing, and Hearing Students. *Exceptionality*. http://dx.doi.org/10.1080/09362835.2020.1850452 <sub>[relevance 5/5]</sub>
- Cordova, C. G. (2022). The Career Decision-Making Self-Efficacy and Career Action Steps of Humanities Students: A Quantitative Survey Analysis. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:29065062 <sub>[relevance 5/5]</sub>
- Jackson, P. A. (2021). The Predictability of Demographic Academic Factors on the Career Decision Making and Self-Efficacy of African American Freshman College Students. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28492286 <sub>[relevance 5/5]</sub>
- El-Hassan, K., & Ghalayini, N. (2020). Parental Attachment Bonds, Dysfunctional Career Thoughts and Career Exploration as Predictors of Career Decision-Making Self-Efficacy of Grade 11 Students. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2019.1645296 <sub>[relevance 5/5]</sub>
- Winga, M. A. (2021). Career Aspirations and Decision Making Self Efficacy: Secondary School Students&apos; Assessment Based on KCSE Exams in Kenya. *Educational Research and Reviews*. https://eric.ed.gov/?id=EJ1296947 <sub>[relevance 5/5]</sub>
- Jang, H. (2017). Testing a Mediation Framework for the Link between LGB Identity and Career Decision-Making Self-Efficacy among Sexual Minority College Students. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:10603118 <sub>[relevance 5/5]</sub>
- Turda, E. S. (2024). The Relationship between Personality Factors, Vocational Identity and Career Decision-Making Self-Efficacy. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1417380 <sub>[relevance 5/5]</sub>
- Pulliam, N., Ieva, K. P., & Burlew, L. (2017). The Relationship between Perceived Career Barriers and Career Decision Self-Efficacy on Initial Career Choice among Low-Income, First Generation, Pre-Freshman, College-Bound Students. *Journal of College Access*. https://eric.ed.gov/?id=EJ1167471 <sub>[relevance 5/5]</sub>
- Park, S. H., & Jun, J. (2017). Structural Relationships among Variables Affecting Elementary School Students&apos; Career Preparation Behavior: Using a Multi-Group Structural Equation Approach. *International Electronic Journal of Elementary Education*. https://eric.ed.gov/?id=EJ1165372 <sub>[relevance 5/5]</sub>
- Song, C., Xu, X., & Hashim, S. B. (2025). How Does Perceived Social Support Affect the Career Satisfaction of Chinese College Graduates in Their Early Careers? A Chain Mediation Model. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09667-6 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2020). Connecting Conscious Knowledge with Subconscious Advice through Career Construction Counselling to Resolve Career Choice Indecision. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1255519 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2020). Career Construction Counselling Aimed at Enhancing the Narratability and Career Resilience of a Young Girl with a Poor Sense of Self-Worth. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2019.1622536 <sub>[relevance 5/5]</sub>
- Ulas-Kiliç, Ö., & Peila-Shuster, J. J. (2023). A Test of the Career Construction Theory Model of Adaptation with Turkish Final Year Undergraduate Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453221129275 <sub>[relevance 5/5]</sub>
- Merino-Tejedor, E., Serrano-Fernández, M., Boada-Cuerva, M., & Sora, B. (2025). Career Adaptability and Career Construction as Mediating Variables between Hardiness and Vocational Identity. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1462002 <sub>[relevance 5/5]</sub>
- Fabio, A. D., Imbimbo, E., & Svicher, A. (2024). A Latent Profile Analysis in Italian Workers: Crucial Ingredients of Career Construction Counseling for Enhancing Gifted and Talented Learners?. *Gifted Education International*. http://dx.doi.org/10.1177/02614294241268296 <sub>[relevance 5/5]</sub>
- Nasir, A., Hashmi, M. A., Siddique, J. A., Adnan, M., & Kanwal, Z. (2017). Perception of Secondary School Students Regarding Guidance and Counseling in Quetta. *Bulletin of Education and Research*. https://eric.ed.gov/?id=EJ1210247 <sub>[relevance 4/5]</sub>
- Avram, E., Burtaverde, V., & Zanfirescu, A. (2019). The Incremental Validity of Career Adaptability in Predicting Academic Performance. *Social Psychology of Education: An International Journal*. http://dx.doi.org/10.1007/s11218-019-09505-6 <sub>[relevance 4/5]</sub>
- Cabras, C., & Mondo, M. (2018). Future Orientation as a Mediator between Career Adaptability and Life Satisfaction in University Students. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845317727616 <sub>[relevance 4/5]</sub>
- Chan, C. (2020). Factors Affecting Career Goals of Taiwanese College Athletes from Perspective of Social Cognitive Career Theory. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845318793234 <sub>[relevance 4/5]</sub>
- Lee, H. (2022). The Influences of College Life Adaptation and Career Decision Self-Efficacy on Career Achievement Stress: Focus on Students Majoring in Piano Performance in South Korea. *International Journal of Music Education*. http://dx.doi.org/10.1177/02557614211050991 <sub>[relevance 4/5]</sub>

</details>

<details><summary>T4 — T4 (32)</summary>

- Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48 <sub>[relevance 5/5]</sub>
- Filomena, I., Fausta, S., & Paola, A. (2025). Orientamento 4.0: L’Intelligenza artificiale per una transizione scuola–lavoro inclusiva. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://hdl.handle.net/11393/377590 <sub>[relevance 5/5]</sub>
- Sartori, F., Ress, A., & Buzzi, C. (2016). Ripensare all’alternanza: le valutazioni critiche dei neo-diplomati trentini nei confronti delle azioni proposte dalle scuole. *Institutional Research Information System (Università degli Studi di Trento)*. http://hdl.handle.net/11572/154660 <sub>[relevance 5/5]</sub>
- D'ALESSIO, F., Carlo, E. D., & Farina, M. L. (2026). Attività Nazionale PCTO 2024/2025. *Open MIND*. https://doi.org/10.20371/inaf/techrep/375 <sub>[relevance 5/5]</sub>
- Carletti, C. (2023). Dall’acquisizione delle soft e life skills alla formazione del sé: l’implementazione di un approccio esperienziale attraverso i PCTO per la costruzione di un nuovo sguardo sul mondo. *IUL Research*. https://doi.org/10.57568/iulresearch.v4i8.492 <sub>[relevance 5/5]</sub>
- Marcarini, M. F. R. L. (2022). Il progetto “Rompiscatole”. Gli studenti drop-out come progettisti per migliorare soft skills, creatività e STEAM. *IUL Research*. https://doi.org/10.57568/iulres.v3i6.345 <sub>[relevance 5/5]</sub>
- BIOLCATI, R., MANCINI, G., & TRUFFELLI, E. (2025). Studio 3: ricerca retrospettiva - Gli effetti a medio termine. *Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna)*. https://hdl.handle.net/11585/1028900 <sub>[relevance 5/5]</sub>
- Rice, S., & Hooley, T. (2024). How Can and Should Secondary School Teachers Be Involved in Building Students&apos; Career Knowledge and Skills? A Delphi Study of the Expert Community. *Journal of Education and Work*. http://dx.doi.org/10.1080/13639080.2025.2456849 <sub>[relevance 5/5]</sub>
- Robertson, P. J., Meldrum, S., & Earnshaw, H. (2025). Careers Work in Scottish State Secondary Schools: The Guidance Teacher as Pastoral Firefighter. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2463444 <sub>[relevance 5/5]</sub>
- Draaisma, A., Meijers, F., & Kuijpers, M. (2018). Process Description of a Dialogue-Focused Intervention to Improve Career Guidance Policy in Three Schools. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416217744217 <sub>[relevance 5/5]</sub>
- Kuijpers, M., & Meijers, F. (2017). Professionalising Teachers in Career Dialogue: An Effect Study. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2015.1121203 <sub>[relevance 5/5]</sub>
- Andrews, D., & Hooley, T. (2019). Careers Leadership in Practice: A Study of 27 Careers Leaders in English Secondary Schools. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2019.1600190 <sub>[relevance 5/5]</sub>
- Nadon, D., Samson, A., Gazzola, N., & Thériault, A. (2016). Becoming a Guidance Counsellor in Ontario: Formative Influences from Counsellors' Perspective. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9317-3 <sub>[relevance 5/5]</sub>
- Modiba, M. R., & Sefotho, M. M. (2019). Life Orientation Teacher Training Needs in Career Guidance at Rural High Schools. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1242882 <sub>[relevance 5/5]</sub>
- Vera, G. D., & Jiménez, D. (2015). Educating Counseling and Guidance Professionals from a Pedagogy Perspective: Experiences from a Latin American Undergraduate Academic Program. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9310-x <sub>[relevance 5/5]</sub>
- Andreassen, I. H., Einarsdóttir, S., Lerkkanen, J., Thomsen, R., & Wikstrand, F. (2019). Diverse Histories, Common Ground and a Shared Future: The Education of Career Guidance and Counselling Professionals in the Nordic Countries. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-09386-9 <sub>[relevance 5/5]</sub>
- Baglama, B., & Uzunboylu, H. (2017). The Relationship between Career Decision-Making Self-Efficacy and Vocational Outcome Expectations of Preservice Special Education Teachers. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1163291 <sub>[relevance 5/5]</sub>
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
- Bas, A. U. (2016). Assessment of Positive Psychology Course According to Comments and Life Satisfaction Levels of Counselor Candidates. *Journal of Education and Training Studies*. https://eric.ed.gov/?id=EJ1085045 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T9 — T9 (13)</summary>

- Olsen, A., & Thomsen, R. (2026). Career Counsellors' Perspectives on Educational Mobility in Denmark. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09706-2 <sub>[relevance 5/5]</sub>
- Yang, L., & Wong, L. P. W. (2020). Career and Life Planning Education: Extending the Self-Concept Theory and Its Multidimensional Model to Assess Career-Related Self-Concept of Students with Diverse Abilities. *ECNU Review of Education*. http://dx.doi.org/10.1177/2096531120930956 <sub>[relevance 5/5]</sub>
- Roziqi, M. (2025). Career Guidance and Counseling Strategy Based on Nusantara Culture for the Implementation of the Independent Curriculum in High School: A Narrative Review. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23415 <sub>[relevance 5/5]</sub>
- Butabayeva, L. A., Ismagulova, S. K., Nogaibayeva, G. A., Nurlanbekovna, U. A., & Zhussip, A. K. (2024). Providing an Inclusive Career Guidance for Students with Special Educational Needs in Kazakhstani Schools. *Novitas-ROYAL (Research on Youth and Language)*. https://eric.ed.gov/?id=EJ1422250 <sub>[relevance 5/5]</sub>
- Perry, J. C., & Shannon, L. (2017). How Vocational Psychologists Can Make a Difference in K-12 Education. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-016-9335-9 <sub>[relevance 5/5]</sub>
- Pietrzyk, I., Erdmann, M., Schneider, J., Jacob, M., & Helbig, M. (2025). Guidance Counseling Can Reduce Inequality in University Enrollment in Germany: Results from a Randomized Controlled Trial. *Sociology of Education*. http://dx.doi.org/10.1177/00380407251323888 <sub>[relevance 5/5]</sub>
- Cheng, S., & Sin, K. F. (2021). Thinking Styles and Career Decision-Making Self-Efficacy among Deaf or Hard of Hearing, and Hearing Students. *Exceptionality*. http://dx.doi.org/10.1080/09362835.2020.1850452 <sub>[relevance 5/5]</sub>
- Chao, S., Chen, R. K., Grizzell, S. T., Wilson, K. B., & Lewis, T. A. (2022). Factors Influencing the Career Decision Self-Efficacy and Outcome Expectations of College Students with Disabilities. *Rehabilitation Research, Policy, and Education*. http://dx.doi.org/10.1891/RE-21-30 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2025). Career Construction Counselling Intervention to Promote the Sense of Calling of a Disadvantaged Black Woman. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2407782 <sub>[relevance 5/5]</sub>
- Wehmeyer, M. L., Nota, L., Soresi, S., Shogren, K. A., Morningstar, M. E., Ferrari, L., Sgaramella, T. M., & DiMaggio, I. (2019). A Crisis in Career Development: Life Designing and Implications for Transition. *Career Development and Transition for Exceptional Individuals*. http://dx.doi.org/10.1177/2165143417750092 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2020). Counselling for Self- and Career Construction Outcomes for an Adolescent Boy with Tourette&apos;s Disorder: Single Participant Intervention Research. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2020.1787401 <sub>[relevance 5/5]</sub>
- Yuen, M., & Chan, R. T. H. (2024). The Influence of Social Connectedness and Meaning in Life on Career Adaptability and Career Self-Efficacy in Students with Special Educational Needs. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09562-y <sub>[relevance 4/5]</sub>
- Kouni, Z., & Koutsoukos, M. (2019). The Counseling Role of the Teacher in Greek Secondary Schools: Investigating Students&apos; Attitudes toward It. *Education Quarterly Reviews*. https://eric.ed.gov/?id=EJ1274508 <sub>[relevance 4/5]</sub>

</details>

<details><summary>T10 — T10 (11)</summary>

- Bucci, O. (2017). Intrapreneurial Self-Capital per il XXI secolo: nuove prospettive di ricerca e intervento. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1080559 <sub>[relevance 5/5]</sub>
- Robertson, P. J., Meldrum, S., & Earnshaw, H. (2025). Careers Work in Scottish State Secondary Schools: The Guidance Teacher as Pastoral Firefighter. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2463444 <sub>[relevance 5/5]</sub>
- Draaisma, A., Meijers, F., & Kuijpers, M. (2018). Process Description of a Dialogue-Focused Intervention to Improve Career Guidance Policy in Three Schools. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416217744217 <sub>[relevance 5/5]</sub>
- Bakke, I. B., & Hooley, T. (2022). I Don&apos;t Think Anyone Here Has Thought about Career Really: What the Concept of &quot;Career&quot; Means to Norwegian Teenagers and School Counsellors. *Scandinavian Journal of Educational Research*. http://dx.doi.org/10.1080/00313831.2020.1833242 <sub>[relevance 5/5]</sub>
- Yuen, M., Yau, F. S. Y., Tsui, J. Y. C., Shao, S. S. Y., Tsang, J. C. T., & Lee, B. S. F. (2019). Career Education and Vocational Training in Hong Kong: Implications for School-Based Career Counselling. *International Journal for the Advancement of Counselling*. http://dx.doi.org/10.1007/s10447-018-9361-z <sub>[relevance 5/5]</sub>
- Rice, S., Hooley, T., & Crebbin, S. (2022). Approaches to Quality Assurance in School-Based Career Development: Policymaker Perspectives from Australia. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1919860 <sub>[relevance 5/5]</sub>
- Magee, M., Kuijpers, M., & Runhaar, P. (2025). What Do We Expect from Career Guidance in Schools? A Comparison of the Intended Results in National and School Policy. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2487491 <sub>[relevance 5/5]</sub>
- Haug, E. H., Plant, P., Valdimarsdóttir, S., Bergmo-Prvulovic, I., Vuorinen, R., Lovén, A., & Vilhjálmsdóttir, G. (2019). Nordic Research on Educational and Vocational Guidance: A Systematic Literature Review of Thematic Features between 2003 and 2016. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9375-4 <sub>[relevance 5/5]</sub>
- Hearne, L., King, P., Geary, T., & Kenny, N. (2018). &quot;Science of the Singular&quot;: An Explanatory Single Case Study of Whole School Guidance Counselling in Ireland. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9363-8 <sub>[relevance 5/5]</sub>
- Rafiana, N. N. (2023). Technopreneurship Strategy to Grow Entrepreneurship Career Options for Students in Higher Education. *ADI Journal on Recent Innovation (AJRI)*. https://doi.org/10.34306/ajri.v5i2.995 <sub>[relevance 4/5]</sub>
- Gorgievski, M. J., Stephan, U., Łaguna, M., & Moriano, J. A. (2017). Predicting Entrepreneurial Career Intentions. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714541 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T12 — T12 (10)</summary>

- Nadon, D., Samson, A., Gazzola, N., & Thériault, A. (2016). Becoming a Guidance Counsellor in Ontario: Formative Influences from Counsellors' Perspective. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9317-3 <sub>[relevance 5/5]</sub>
- Nweze, T., & Okolie, U. C. (2015). Effective Vocational Guidance and Counselling Programmes: Creating Opportunities for Harnessing Potentials of Street Beggars. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1077464 <sub>[relevance 5/5]</sub>
- Vera, G. D., & Jiménez, D. (2015). Educating Counseling and Guidance Professionals from a Pedagogy Perspective: Experiences from a Latin American Undergraduate Academic Program. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9310-x <sub>[relevance 5/5]</sub>
- Lehman, Y. P., Ribeiro, M. A., da Conceição Coropos Uvaldo, M., & da Silva, F. F. (2015). A Psychodynamic Approach on Group Career Counseling: A Brazilian Experience of 40 Years. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-014-9276-0 <sub>[relevance 5/5]</sub>
- Hall, M. E. (2018). Dual-Career Couple Counselling: An Elaboration of Life-Design Paradigm. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416218777882 <sub>[relevance 5/5]</sub>
- Maree, J. G. (2026). Integrative Career Construction Counselling with Seriously Disadvantaged, Unemployed Black Youths: Semi-Longitudinal, Exploratory Research. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2606373 <sub>[relevance 5/5]</sub>
- Romero-Rodríguez, S., Moreno-Morilla, C., & García-Jiménez, E. (2022). Career Development Learning in Childhood: A Collaborative Guidance Approach in Spanish Low-Income Contexts. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1943738 <sub>[relevance 5/5]</sub>
- Hatunoglu, B. Y. (2021). The Impressions of School Managers on Psychological Counseling and Guidance Services: A Descriptional Study. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1287213 <sub>[relevance 4/5]</sub>
- Rochat, S. (2018). Family Therapy Perspectives on Anxiety Manifestation in Career Counseling: A Case Illustration with an Adolescent. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-017-9348-z <sub>[relevance 4/5]</sub>
- Pietkiewicz, I. J. (2016). Reaching a Decision to Change Vocation: A Qualitative Study of Former Priests' Experiences. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9318-2 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T6 — T6 (7)</summary>

- Mura, A., Tatulli, I., & Agrillo, F. (2021). Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione. *UNICA IRIS Institutional Research Information System (University of Cagliari)*. https://doi.org/10.14605/iss2022109 <sub>[relevance 5/5]</sub>
- Kochanowicz, A. M. (2025). Review of: Ilaria Tatulli. Ragazze e donne con disabilità: Percorsi storico-culturali, narrazioni e orientamento formativo [Girls and Women with Disabilities: Historical-Cultural Pathways, Narratives, and Formative Orientation]. Milano: FrancoAngeli, 2023. 179 pp. *INSTED: Interdisciplinary Studies in Education &amp; Society*. https://doi.org/10.34862/tce.2025.2.6 <sub>[relevance 5/5]</sub>
- R., S., & F., P. (2025). Il Progetto di Vita. Verso un paradigma integrato tra Universal Design for Transition e Life Designing. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://journals.francoangeli.it/index.php/ess/article/view/20910 <sub>[relevance 5/5]</sub>
- John, I. E., Udofia, N., Udoh, N. A., & Anagbogu, M. A. (2016). Development of e-Career Guidance Programme for Secondary Schools in Akwa Ibom State. *Educational Media International*. http://dx.doi.org/10.1080/09523987.2016.1254886 <sub>[relevance 5/5]</sub>
- Pordelan, N., & Hosseinian, S. (2021). Online Career Counseling Success: The Role of Hardiness and Psychological Capital. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09452-1 <sub>[relevance 5/5]</sub>
- Pordelan, N., Sadeghi, A., Abedi, M. R., & Kaedi, M. (2020). Promoting Student Career Decision-Making Self-Efficacy: An Online Intervention. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-019-10003-7 <sub>[relevance 5/5]</sub>
- Ambrosetti, A., Fenaroli, S., & Benini, S. (2022). Aspettative educative future degli allievi categorizzati con e senza bisogni educativi speciali: un’analisi comparativa includendo variabili individuali e contestuali. *Swiss Journal of Educational Research*. https://doi.org/10.24452/sjer.44.2.3 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T8 — T8 (7)</summary>

- Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894 <sub>[relevance 5/5]</sub>
- Shiba, S. D., Xavier, R. S., Sneha, J. S., & Shobana, G. (2022). Career Guidance Application: A Digital Approach to Career Planning for Secondary Level Students. *Journal on School Educational Technology*. https://imanagerpublications.com/article/19253/ <sub>[relevance 5/5]</sub>
- Agasisti, T., Pastor, J. M., Soler, Á., & Vicente, I. (2025). Career Guidance to Lessen Inequalities in Education: Internal Evidence from OECD-PISA 2018 Data. *Education Economics*. http://dx.doi.org/10.1080/09645292.2024.2343069 <sub>[relevance 5/5]</sub>
- Yuen, M., Yau, F. S. Y., Tsui, J. Y. C., Shao, S. S. Y., Tsang, J. C. T., & Lee, B. S. F. (2019). Career Education and Vocational Training in Hong Kong: Implications for School-Based Career Counselling. *International Journal for the Advancement of Counselling*. http://dx.doi.org/10.1007/s10447-018-9361-z <sub>[relevance 5/5]</sub>
- [Autore non disponibile] (2026). How Well Prepared Are Upper Secondary Students to Succeed in Tertiary Education? Education Indicators in Focus. No. 92. *OECD Publishing*. https://doi.org/10.1787/8c3608e1-en <sub>[relevance 4/5]</sub>
- Aisenson, G., Legaspi, L. P. M., Valenzuela, V., Czerniuk, R., Miguelez, V. V., Moulia, L., Larriba, G., Solano, L., & Alonso, D. E. (2022). Guidance and Education, an Analysis of Young Peoples&apos; Discontinuous School Pathways: The Guidance-Oriented Approach of Educational Institutions. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09546-y <sub>[relevance 4/5]</sub>
- Bianchi, F., Romano, A., & Giampaolo, M. (2021). Genere e tecnologia: prospettive di significato e distorsioni di futuri educatori professionali socio-pedagogici. *Ocula*. https://doi.org/10.12977/ocula2021-6 <sub>[relevance 3/5]</sub>

</details>

## Bibliografia in stile APA (relevance >= 3)

Ordine alfabetico per primo autore. I riferimenti sono costruiti dai metadati restituiti dai motori: **volume, fascicolo e pagine non sono disponibili** e vanno completati a mano prima della citazione in un testo pubblicato.

- [Autore non disponibile] (2021). Career Readiness in the Pandemic: Insights from New International Research for Secondary Schools. OECD Education Policy Perspectives. No. 44. *OECD Publishing*. https://doi.org/10.1787/8b1215dc-en
- [Autore non disponibile] (2026). How Well Prepared Are Upper Secondary Students to Succeed in Tertiary Education? Education Indicators in Focus. No. 92. *OECD Publishing*. https://doi.org/10.1787/8c3608e1-en
- Abdul Rahim, N. S., Wan Jaafar, W. M., & Mohamad Arsad, N. (2021). Career Maturity and Career Decision-Making Self-Efficacy as Predictors of Career Adaptability among Students in Foundation Program, Universiti Putra Malaysia. *Asian Journal of University Education*. https://eric.ed.gov/?id=EJ1328494
- Abubakar, I. A. (2019). Career Guidance Services in Public Senior Secondary Schools in Kano, Nigeria. *Asian Journal of University Education*. https://eric.ed.gov/?id=EJ1238726
- Agasisti, T., Pastor, J. M., Soler, Á., & Vicente, I. (2025). Career Guidance to Lessen Inequalities in Education: Internal Evidence from OECD-PISA 2018 Data. *Education Economics*. http://dx.doi.org/10.1080/09645292.2024.2343069
- Aisenson, G., Legaspi, L. P. M., Valenzuela, V., Czerniuk, R., Miguelez, V. V., Moulia, L., Larriba, G., Solano, L., & Alonso, D. E. (2022). Guidance and Education, an Analysis of Young Peoples&apos; Discontinuous School Pathways: The Guidance-Oriented Approach of Educational Institutions. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09546-y
- Akkermans, J., & Kubasch, S. (2017). #Trending topics in careers: a review and future research agenda. *Career Development International*. https://doi.org/10.1108/cdi-08-2017-0143
- Akkermans, J., & Tims, M. (2016). Crafting your Career: How Career Competencies Relate to Career Success via Job Crafting. *Applied Psychology*. https://doi.org/10.1111/apps.12082
- Al-Waqfi, M. A., Tlaiss, H., & Ghoudi, K. (2023). Career Adaptability as a Predictor of Job Search Intentions and Career Readiness of Young Adults in the United Arab Emirates. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231157759
- Alam, M. J., Ogawa, K., & Islam, S. R. B. (2022). Importance of Skills Development for Ensuring Graduates Employability: The Case of Bangladesh. *Social Sciences*. https://doi.org/10.3390/socsci11080360
- Albertz, A., & Pilz, M. (2025). Green Alignment, Green Vocational Education and Training, Green Skills and Related Subjects: A Literature Review on Actors, Contents and Regional Contexts. *International Journal of Training and Development*. https://doi.org/10.1111/ijtd.12359
- Alexander, S. L., Skues, J., Wise, L., & Sharp, J. (2025). An Investigation of Occupational Awareness, Career Adaptability and Career Anxiety amongst Tertiary Education Students: Testing a Moderation Model. *Education & Training*. https://doi.org/10.1108/ET-11-2023-0471
- Ambrosetti, A., Fenaroli, S., & Benini, S. (2022). Aspettative educative future degli allievi categorizzati con e senza bisogni educativi speciali: un’analisi comparativa includendo variabili individuali e contestuali. *Swiss Journal of Educational Research*. https://doi.org/10.24452/sjer.44.2.3
- Andreassen, I. H., Einarsdóttir, S., Lerkkanen, J., Thomsen, R., & Wikstrand, F. (2019). Diverse Histories, Common Ground and a Shared Future: The Education of Career Guidance and Counselling Professionals in the Nordic Countries. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-09386-9
- Andrews, D., & Hooley, T. (2019). Careers Leadership in Practice: A Study of 27 Careers Leaders in English Secondary Schools. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2019.1600190
- Angelini, C., Margottini, M., La Rocca, C., De Carlo, F., Dragoni, D., & Scarpelli, G. (2025). Ricerche in corso. *CADMO*. https://doi.org/10.3280/cad2024-002007
- Annovazzi, C., Camussi, E., Meneghetti, D., Stiozzi, S. U., & Zuccoli, F. (2018). Orientamento e peer tutoring. Un processo pedagogico innovativo per facilitare e accompagnare l'avvio del percorso universitario. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/211877
- Ashari, Z. H. M., Azman, N., & Rasul, M. S. (2019). Factors Predicting Career Choice among Malaysian Students in Skills-Based Training Institutions. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9366-5
- Asrowi, Hanif, M., & Setiawan, B. (2021). Career Development: The Role of Career Counsellor towards Job Counselling. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1282173
- Atitsogbe, K. A., & Bernaud, J. (2024). Vocational Values Scale: Initial Development and Testing of the Student Form (VVS-S). *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09561-z
- Atitsogbe, K. A., Moumoula, I. A., Rochat, S., Antonietti, J., & Rossier, J. (2018). Vocational interests and career indecision in Switzerland and Burkina Faso: Cross-cultural similarities and differences. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2018.04.002
- Avram, E., Burtaverde, V., & Zanfirescu, A. (2019). The Incremental Validity of Career Adaptability in Predicting Academic Performance. *Social Psychology of Education: An International Journal*. http://dx.doi.org/10.1007/s11218-019-09505-6
- Babarovic, T., Devic, I., & Burušic, J. (2019). Fitting the STEM Interests of Middle School Children into the RIASEC Structural Space. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9371-8
- Baglama, B., & Uzunboylu, H. (2017). The Relationship between Career Decision-Making Self-Efficacy and Vocational Outcome Expectations of Preservice Special Education Teachers. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1163291
- Bakke, I. B. (2023). Career and Cultural Context: Collective Individualism, Egalitarianism and Work-Centrality in the Career Thinking of Norwegian Teenagers. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1872767
- Bakke, I. B., & Hooley, T. (2022). I Don&apos;t Think Anyone Here Has Thought about Career Really: What the Concept of &quot;Career&quot; Means to Norwegian Teenagers and School Counsellors. *Scandinavian Journal of Educational Research*. http://dx.doi.org/10.1080/00313831.2020.1833242
- Barclay, S. R., & Stoltz, K. B. (2016). The Life Design Group: A Case Study Vignette in Group Career Construction Counseling. *Journal of Student Affairs Research and Practice*. http://dx.doi.org/10.1080/19496591.2016.1087859
- Barone, C., Argentin, G., & Barbieri, G. (2017). Origini sociali, consiglio orientativo e iscrizione al liceo: un'analisi basata sui dati dell'Anagrafe Studenti. *HAL (Le Centre pour la Communication Scientifique Directe)*. https://doi.org/10.7389/86412
- Bas, A. U. (2016). Assessment of Positive Psychology Course According to Comments and Life Satisfaction Levels of Counselor Candidates. *Journal of Education and Training Studies*. https://eric.ed.gov/?id=EJ1085045
- Bassey, O. J., & Edet, J. I. (2018). Counselling Services and Career Choice among Senior Secondary School Students in Uyo Education Zone in Akwa Ibom State. *Journal on School Educational Technology*. https://eric.ed.gov/?id=EJ1198757
- Batini, F., & Carlo, M. E. D. (2016). Alternanza scuola-lavoro: storia, progettazione, orientamento, competenze. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1748680
- Bentivogli, M. (2024). Orientare nelle transizioni le scuola-universita-lavoro promuovendo le character skills. *Virtual Community of Pathological Anatomy (University of Castilla La Mancha)*. https://hdl.handle.net/11311/1314586
- Benvenuti, S., & Tofanini, R. (2020). Competenze trasversali e orientamento. Una nuova lettura delle Linee Guida MIUR (ai tempi del coronavirus). *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1105646
- Beozzo, M., & Colombo, M. (2019). Nuovi paradigmi formativi per una nuova integrazione tra scuola e lavoro : sviluppare la cultura dell’apprendistato attraverso il seamless learning / New educational paradigms for a new integration between school and work : develop the apprenticeship’s culture through the seamless learning. *Publication Server of the Catholic University Eichstätt-Ingolstadt (Catholic University of Eichstätt-Ingolstadt)*.
- Bertuletti, P. (2016). L’Apprendistato in Alto Adige. Presentazione e valutazione critica di un modello di successo. *Aisberg (University of Bergamo)*. http://hdl.handle.net/10446/184516
- Bertuletti, P., Ghitti, G., & Potestio, A. (2025). Il ruolo dei tutor nell'istruzione tecnica superiore. A partire dall'osservazione di una realtà concreta. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2024oa18712
- Bevilacqua, A., & Filippone, A. (2023). SCIENTIFIC DISSEMINATION AND TEACHING OF MICROBIOLOGY: A MODEL OF INNOVATIVE AND ORIENTATIVE TEACHING IN A FIRST LEVEL SECONDARY SCHOOL. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00276
- Bianchi, F., Romano, A., & Giampaolo, M. (2021). Genere e tecnologia: prospettive di significato e distorsioni di futuri educatori professionali socio-pedagogici. *Ocula*. https://doi.org/10.12977/ocula2021-6
- BIOLCATI, R., MANCINI, G., & TRUFFELLI, E. (2025). Studio 3: ricerca retrospettiva - Gli effetti a medio termine. *Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna)*. https://hdl.handle.net/11585/1028900
- Blondeau, L., & Awad, G. H. (2017). Sex Differences in Career Guidance of Undergraduate Math Students and the Relation to Help-Seeking Behaviors. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845316642866
- Boerchi, D., Benini, S., & Tacconi, S. (2024). Professione orientatore: analisi comparativa tra Italia e altre nazioni europee. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2024.2.303
- Boffo, V. (2020). Sostenere l’Employability dei giovani adulti: il Career Service in Alta Formazione. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.530
- Bonura, A. (2025). Universita e territorio: il Patto educativo di comunita come risposta sistemica alla crisi educativa. *Nova Science Publishers (Nova Science Publishers, Inc.)*. https://doi.org/10.7346/se-022025-10
- Bramley, D. R. (2025). Innovating the learning offer to combat school dropout: the role of alternating experiences. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17499
- Briddick, W. C., Sensoy-Briddick, H., & Savickas, S. (2018). Career Construction Materials: The Story of a Career Development Curriculum in a Turkish School. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1423483
- Brougham, D., & Haar, J. (2017). Smart Technology, Artificial Intelligence, Robotics, and Algorithms (STARA): Employees’ perceptions of our future workplace. *Journal of Management & Organization*. https://doi.org/10.1017/jmo.2016.55
- Bucci, O. (2017). Intrapreneurial Self-Capital per il XXI secolo: nuove prospettive di ricerca e intervento. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1080559
- Buckley, S. (2024). Global Assessment // Local Impact. Snapshots. Issue 18. *Australian Council for Educational Research*. https://research.acer.edu.au/cgi/viewcontent.cgi?article=1019&context=snapshots
- Bullock-Yowell, E., & Reardon, R. C. (2022). Using the Self-Directed Search in the Career Construction Interview. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09478-z
- Butabayeva, L. A., Ismagulova, S. K., Nogaibayeva, G. A., Nurlanbekovna, U. A., & Zhussip, A. K. (2024). Providing an Inclusive Career Guidance for Students with Special Educational Needs in Kazakhstani Schools. *Novitas-ROYAL (Research on Youth and Language)*. https://eric.ed.gov/?id=EJ1422250
- Cabras, C., & Mondo, M. (2018). Future Orientation as a Mediator between Career Adaptability and Life Satisfaction in University Students. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845317727616
- Cadaret, M. C., & Hartung, P. J. (2021). Efficacy of a Group Career Construction Intervention with Urban Youth of Colour. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2020.1782347
- Calapa, A. K. (2020). Life Designing in a Collegiate Career Course: The Post-Course Narratives of Students Who Completed a Life Design Career Course. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28332471
- Callanan, G., & Perri, D. (2020). Constructing Construction Careers: The Case for the Building Trades. *Education & Training*. http://dx.doi.org/10.1108/ET-06-2019-0117
- Calle-Molina, M. A. (2026). La figura del tutor personalizado en educación superior a través de la inteligencia generativa. Una mirada desde el estudiante y el docente universitario. *KIRIA: Revista Científica Multidisciplinaria*. https://doi.org/10.53877/tt8r1m54
- Camardella, D., Manuti, A., Giancaspro, M. L., & María, L. (2017). Verso un modello psicologico di career management nella condizione “Not in Employment, nor in Education or Training”: uno studio esplorativo sui NEET. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. https://doi.org/10.14605/cs1011706
- Camerlo, E. (2020). L’ORIENTAMENTO DEGLI STUDENTI ALLOFONI NELLE SCUOLE SUPERIORI. *Riviste UNIMI (Università degli studi di Milano)*. https://doi.org/10.13130/2037-3597/13894
- Canzittu, D. (2022). A Framework to Think of School and Career Guidance in a VUCA World. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2020.1825619
- Capobianco, R. (2025). Guidance teaching versus school dropout: a training path for teachers in the «infelix» Campania. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17635
- Cardoso, P., Duarte, M. E., Pacheco, L., & Janeiro, I. N. (2022). Life Design Group-Based Intervention Fostering Vocational Identity, Career Adaptability, and Career Decision-Making Self-Efficacy. *Cypriot Journal of Educational Sciences*. https://eric.ed.gov/?id=EJ1350206
- Carletti, C. (2023). Dall’acquisizione delle soft e life skills alla formazione del sé: l’implementazione di un approccio esperienziale attraverso i PCTO per la costruzione di un nuovo sguardo sul mondo. *IUL Research*. https://doi.org/10.57568/iulresearch.v4i8.492
- carlo, D. (2025). Carlo F. (2025). Enhancing students’awareness of guidance through an AI Chatbot: resultsfrom a pilot study in upper secondary education. *Iris (Roma Tre University)*. https://doi.org/10.7346/po-022025-25
- Carnemolla, P., & Galea, N. (2021). Why Australian Female High School Students Do Not Choose Construction as a Career: A Qualitative Investigation into Value Beliefs about the Construction Industry. *Journal of Engineering Education*. http://dx.doi.org/10.1002/jee.20428
- Carosin, E., Canzittu, D., Loisy, C., Pouyaud, J., & Rossier, J. (2022). Developing Lifelong Guidance and Counselling Prospective by Addressing Individual and Collective Experience of Humanness, Humanity and the World. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09512-0
- Carson, R. D., & Reed, P. A. (2015). Pre-College Career Guidance on Student Persistence and Performance at a Small Private University. *Career and Technical Education Research*. https://doi.org/10.5328/cter40.2.99
- Casaschi, C. M. T. (2015). Orientare e orientarsi. Dispositivi ed esperienze per l’educazione alla scelta in ambito scolastico. *Aisberg (University of Bergamo)*. http://hdl.handle.net/10446/121320
- Cerdà-Navarro, A., Negre, J. S., & Forgas, R. C. (2017). Recommendations for confronting vocational education dropout: a literature review. *Empirical research in vocational education and training*. https://doi.org/10.1186/s40461-017-0061-4
- Chaiyama, N., & Kaewpila, N. (2022). The Development of Life and Career Skills in 21st Century Test for Undergraduate Students. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1329421
- Chan, C. (2020). Factors Affecting Career Goals of Taiwanese College Athletes from Perspective of Social Cognitive Career Theory. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845318793234
- Chan, C., & Chen, S. (2025). Social-Cognitive Predictors of College Athletes&apos; Career Decision-Making: A Longitudinal Test of Career Self-Management Model. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251321773
- Chao, S., Chen, R. K., Grizzell, S. T., Wilson, K. B., & Lewis, T. A. (2022). Factors Influencing the Career Decision Self-Efficacy and Outcome Expectations of College Students with Disabilities. *Rehabilitation Research, Policy, and Education*. http://dx.doi.org/10.1891/RE-21-30
- Charokopaki, A., & Argyropoulou, K. (2019). Optimism, Career Decision Self-Efficacy and Career Indecision among Greek Adolescents. *Education Quarterly Reviews*. https://eric.ed.gov/?id=EJ1292524
- Chen, H., Wang, H., Wen, Y., Shen, X., Xu, J., Gu, X., & Song, W. (2025). High School Students&apos; Career Decision-Making Difficulties: A Multi-Factor Analysis Based on Career Construction Theory. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23487
- Chen, W., Yang, L., Li, L., Shao, K., Wang, W., & Wang, F. (2025). Adolescent-Parent Career Congruence and Career Adaptability in High School Students: Learning Factors&apos; Mediation. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251323825
- Chen, Y., Ali, S. K. S., Zulnaidi, H., & Basar, A. (2025). The Influence of Physical Activity on University Students&apos; Career Adaptability: A Chain-Mediated Model. *SAGE Open*. http://dx.doi.org/10.1177/21582440251343940
- Cheng, S., & Sin, K. F. (2021). Thinking Styles and Career Decision-Making Self-Efficacy among Deaf or Hard of Hearing, and Hearing Students. *Exceptionality*. http://dx.doi.org/10.1080/09362835.2020.1850452
- Chianese, G. (2018). Servizi di tutoring e orientamento all’università: uno sguardo all’Europa. *ArTS Archivio della ricerca di Trieste (University of Trieste https://www.units.it/)*. https://ojs.pensamultimedia.it/index.php/studium/issue/view/171
- Clerici, R., Re, L. D., Giraldo, A., Mega, C., & Visentin, E. (2012). Aspetti strategici, motivazionali ed emotivi e successo accademico. Progettazione e conduzione di un'indagine sugli studenti dell'Università di Padova [Technical Report Series, 1/2012]. *Padua@research (University of Padova)*.
- Cook, A., & Maree, J. G. (2016). Efficacy of Using Career and Self-Construction to Help Learners Manage Career-Related Transitions. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1133705
- Cordova, C. G. (2022). The Career Decision-Making Self-Efficacy and Career Action Steps of Humanities Students: A Quantitative Survey Analysis. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:29065062
- Corradini, E. (2017). Percorsi formativi della Rete dei Musei Universitari Italiani per l'orientamento al metodo e alla cultura scientifica. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1155028
- Curatolo, P. R. A. (2014). L'orientamento, il tutorato e l'empowerment in presenza e a distanza nella transiziones all'università: esperienze italiane e spagnole a confronto. *Tesis Doctorals en Xarxa (Consorci de Serveis Universitaris de Catalunya)*. http://hdl.handle.net/10481/31342
- D'ALESSIO, F., Carlo, E. D., & Farina, M. L. (2026). Attività Nazionale PCTO 2024/2025. *Open MIND*. https://doi.org/10.20371/inaf/techrep/375
- da Silva, R. M., Luna, I. N., Cardoso, P. M. D. S., & Janeiro, I. N. (2023). Effectiveness of Career Construction Counselling in Fostering Career Adaptation Strategies. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09532-4
- Damgaard, M. T., & Nielsen, H. S. (2018). Nudging in education. *Economics of Education Review*. https://doi.org/10.1016/j.econedurev.2018.03.008
- Darmayanti, K. K. H., & Salim, R. M. A. (2020). The Enhanced Career Decision-Making Self-Efficacy by Emotional Intelligence Depended on Proactive Personality. *Electronic Journal of Research in Educational Psychology*. http://ojs.ual.es/ojs/index.php/EJREP/article/view/2685/3454
- Daryanto, T., Ding, X., Wilhelm, L., Stil, S., Knutsen, K. M., & Rho, E. H. R. (2025). Conversate: Supporting Reflective Learning in Interview Practice Through Interactive Simulation and Dialogic Feedback. *Proceedings of the ACM on Human-Computer Interaction*. https://doi.org/10.1145/3701188
- De Lima Dias, M. S., Costa, E. C. D., & da Silva Neto, P. M. (2025). VISITA TÉCNICA EXTENSIONISTA À USINA DE ITAIPU:  O PROJETO TUTOR E APRENDIZAGENS SOCIAIS TECHNICAL VISIT EXTENSIONIST AT THE ITAIPU PLANT: THE TUTOR PROJECT AND SOCIAL LEARNING VISITA TÉCNICA EXTENSIONISTA A LA PLANTA DE ITAIPU: EL PROYECTO TUTOR Y EL APRENDIZAJE SOCIAL. *Revista Extensão &amp; Sociedade*. https://doi.org/10.21680/2178-6054.2024v18n2id38138
- Deluigi, R. (2021). Le officine progettuali S-POT: laboratori per il design di servizi socioeducativi. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp2-2021oa12113
- Dodd, V., Hanson, J., & Hooley, T. (2022). Increasing Students&apos; Career Readiness through Career Guidance: Measuring the Impact with a Validated Measure. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1937515
- Dogru, M., Celik, M., Koca, C., & Tongal, A. (2022). Development of Life and Career Skills Scale for University Students. *Asian Journal of Contemporary Education*. https://eric.ed.gov/?id=EJ1352012
- Donald, W. E., Heijden, B. V. D., & Baruch, Y. (2024). Introducing a sustainable career ecosystem: Theoretical perspectives, conceptualization, and future research agenda. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2024.103989
- Dondofema, J., Mwenje, J., & Musemwa, L. (2020). The Industrial Attachment Programme - History, Benefits, Challenges and its Adoption in Zimbabwe: A Review. *Asian Journal of Education and Training*. https://doi.org/10.20448/journal.522.2020.63.412.420
- Draaisma, A., Meijers, F., & Kuijpers, M. (2018). Process Description of a Dialogue-Focused Intervention to Improve Career Guidance Policy in Three Schools. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416217744217
- Draaisma, A., Meijers, F., & Kuijpers, M. (2018). The Development of Strong Career Learning Environments: The Project &apos;Career Orientation and Guidance&apos; in Dutch Vocational Education. *Journal of Vocational Education and Training*. http://dx.doi.org/10.1080/13636820.2017.1392995
- Drabik-Podgórna, V., & Podgórny, M. (2022). Decent Work in Poland: A Preliminary Study. Suggestions for Educational and Counselling Practice. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09548-w
- Dragoni, D., & Margottini, M. (2025). LL’intelligenza artificiale generativa: rischi e opportunità in ambito educativo. Il progetto «CounselorBot» per il supporto tutoriale. *Journal of Educational, Cultural and Psychological Studies (ECPS Journal)*. https://doi.org/10.7358/ecps-2024-030-drma
- Duru, H. (2022). Analysis of Relationships between High School Students&apos; Career Maturity, Career Decision-Making Self-Efficacy, and Career Decision-Making Difficulties. *International Journal of Psychology and Educational Studies*. https://eric.ed.gov/?id=EJ1332191
- D’Agostino, S., & Vaccaro, S. (2021). L’apprendistato in Italia: una misura di politica attiva ancora poco valorizzata. *Sinappsi*. https://doi.org/10.53223/sinappsi_2021-02-6
- d’ANIELLO, F., & Girotti, L. (2016). Metamorfosi del lavoro e funzione orientativa della scuola. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. http://hdl.handle.net/11393/234532
- Ebenehi, A. S., Rashid, A. M., & Bakar, A. R. (2016). Predictors of Career Adaptability Skill among Higher Education Students in Nigeria. *International Journal for Research in Vocational Education and Training*. https://doi.org/10.13152/ijrvet.3.3.3
- Ebenezer, C. K. (2025). Teachers&apos; Roles and Choice of Subject Combinations in Jinja District, Uganda. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1492782
- Ebner, K., & Paul, K. I. (2023). The Career Decision-Making Adaptability Score: Exploration and Validation of Its Predictive Power for Subjective and Objective Career Success. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09540-4
- El Mrabet, H., & Ait Moussa, A. (2021). IoT-School Guidance: A Holistic Approach to Vocational Self-Awareness &amp; Career Path. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-021-10548-6
- El-Hassan, K., & Ghalayini, N. (2020). Parental Attachment Bonds, Dysfunctional Career Thoughts and Career Exploration as Predictors of Career Decision-Making Self-Efficacy of Grade 11 Students. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2019.1645296
- Ertl, B., Luttenberger, S., & Paechter, M. (2017). The Impact of Gender Stereotypes on the Self-Concept of Female Students in STEM Subjects with an Under-Representation of Females. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2017.00703
- Estrada, M., Hernandez, P. R., & Schultz, P. W. (2018). A Longitudinal Study of How Quality Mentorship and Research Experience Integrate Underrepresented Minorities into STEM Careers. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.17-04-0066
- Fabbri, L., & Giampaolo, M. (2021). Prefigurare professionalit&amp;agrave; future: i Piani per l'Orientamento e il Tutorato dei CdL L-19. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11484
- Fabio, A. D., & Bucci, O. (2016). Green Positive Guidance and Green Positive Life Counseling for Decent Work and Decent Lives: Some Empirical Results. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00261
- Fabio, A. D., & Kenny, M. E. (2016). From Decent Work to Decent Lives: Positive Self and Relational Management (PS&amp;RM) in the Twenty-First Century. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2016.00361
- Fabio, A. D., Imbimbo, E., & Svicher, A. (2024). A Latent Profile Analysis in Italian Workers: Crucial Ingredients of Career Construction Counseling for Enhancing Gifted and Talented Learners?. *Gifted Education International*. http://dx.doi.org/10.1177/02614294241268296
- Fagioli, S. (2019). Orientamento universitario in itinere: principali modalità e strumenti. *ECPS, Journal of educational cultural and psychological studies, The series*. https://doi.org/10.7359/892-2019-fagi
- Falco, L. D., & Summers, J. J. (2019). Improving Career Decision Self-Efficacy and STEM Self-Efficacy in High School Girls: Evaluation of an Intervention. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845317721651
- Faqihi, A., & Miah, S. J. (2023). Artificial Intelligence-Driven Talent Management System: Exploring the Risks and Options for Constructing a Theoretical Foundation. *Journal of risk and financial management*. https://doi.org/10.3390/jrfm16010031
- Farnia, F., Nafukho, F. M., & Petrides, K. V. (2018). Predicting Career Decision-Making Difficulties: The Role of Trait Emotional Intelligence, Positive and Negative Emotions. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2018.01107
- Federighi, P., Gobbo, G. D., & Frison, D. (2021). Un dispositivo di self-directed guidance per orientare alle professioni educative. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erpoa1-2021oa11488
- Femminini, A., & Germani, S. (2026). Competenze trasversali e orientamento professionale: uno studio sull'efficacia dei percorsi di formazione tra scuola e lavoro a partire dall'analisi degli indicatori di qualita. *IRIS Research product catalog (Sapienza University of Rome)*. https://hdl.handle.net/11573/1764430
- Ferrario, G., & Pompigna, A. (2024). Innovazione delle competenze e sostenibilità ambientale nella formazione e nel ruolo professionale del tecnico diplomato in Costruzioni Ambiente e Territorio. https://doi.org/10.31219/osf.io/zmxsu
- Ferraro, S. (2025). Recensione del libro "Orientamento educativo e professionale" Review of the book "Orientamento educativo e professionale". *Community Notebook. People, Education and Welfare in the Society 5.0*. https://doi.org/10.61007/qdc.2025.3.393
- Ferrel, M., & Ryan, J. (2020). The Impact of COVID-19 on Medical Education. *Cureus*. https://doi.org/10.7759/cureus.7492
- Fidan, T. E. (2019). Vocational Identity and Career Construction in Education. Advances in Educational Marketing, Administration, and Leadership (AEMAL). *IGI Global*. http://dx.doi.org/10.4018/978-1-5225-7772-0
- Filomena, I., Fausta, S., & Paola, A. (2025). Orientamento 4.0: L’Intelligenza artificiale per una transizione scuola–lavoro inclusiva. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://hdl.handle.net/11393/377590
- Fontana, M. (2018). Educare alla scelta della scuola secondaria di secondo grado e orientare per preparare al futuro. *International Journal of Developmental and Educational Psychology Revista INFAD de psicología*. https://doi.org/10.17060/ijodaep.2018.n1.v1.1182
- Formenti, L. (2018). Esperti di incertezza: il tutor come connettore sistemico. *BOA (University of Milano-Bicocca)*. http://hdl.handle.net/10281/189357
- Franceschetti, M., Giovannini, F., & Santanicchia, M. (2022). Continuità formativa e rispondenza ai fabbisogni di competenze nella filiera lunga IeFP-IFTS-ITS. *INAPP working paper*. https://doi.org/10.53223/inappwp_2022-91
- Fraser, C., Duignan, G., Stewart, D., & Rodrigues, A. (2019). Overt and covert: Successful strategies for building employability skills of vocational education graduates. *Journal of Teaching and Learning for Graduate Employability*. https://doi.org/10.21153/jtlge2019vol10no1art782
- Frazier, R., Bendixen, L. D., & Hoskins, W. J. (2019). Exploring the Role of Self-Efficacy in Prospective Teachers&apos; Career Decision-Making. *Journal of Ethnographic & Qualitative Research*. http://www.jeqr.org/previous-volumes-1
- Fris, D. A. H., Vianen, A. E. M. V., Hooft, E. A. J. V., Hoog, M. D., & Pagter, A. P. J. D. (2025). Career Coaching to Support Medical Student Career Decision-Making: A Randomized Controlled Trial. *Advances in Health Sciences Education*. http://dx.doi.org/10.1007/s10459-025-10409-8
- Galeotti, G. (2016). Patrimonio culturale e work-related learning.Un laboratorio per le career management skills nella secondaria di secondo grado. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v12i28.48
- Gao, W., & Wang, H. (2024). Educational Choice and the Willingness to Apply of Higher Vocational Students in Guangdong Province, China: The Mediating Role of Career Decision-Making Self-Efficacy. *Higher Education Studies*. https://eric.ed.gov/?id=EJ1427319
- Gao, W., Tang, W., & Wang, J. (2025). Relationship between Career Adaptability and Competitive Attitudes among Chinese College Students. *Journal of Adolescence*. http://dx.doi.org/10.1002/jad.12475
- Gerçek, M., & Elmas-Atay, S. (2024). Academic Self-Efficacy and Career Decision-Making Self-Efficacy: Effects on Academic Major Satisfaction via Career Optimism. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09568-6
- Gheyassi, A., & Alambeigi, A. (2024). Social Capital and Career Adaptability: The Mediating Role of Psychological Capital. *Higher Education, Skills and Work-based Learning*. http://dx.doi.org/10.1108/HESWBL-02-2023-0021
- Ghislieri, C. (2017). Verso la professione psicologica, tra confini incerti e trasformazioni possibili. *Institutional Research Information System University of Turin (University of Turin)*. https://doi.org/10.1421/88367
- Giacomo, A., Ilaria, B., & Caterina, F. (2026). Parental Interference in Adolescents' Choices and Depressive Symptoms: The Role of Self-Efficacy, School Anxiety, Engagement, and Burnout in a Structural Equation Model. *European Journal of Psychology of Education*. http://dx.doi.org/10.1007/s10212-025-01060-3
- Ginevra, M. C., Di Maggio, I., Nota, L., & Soresi, S. (2017). Stimulating Resources to Cope with Challenging Times and New Realities: Effectiveness of a Career Intervention. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-016-9331-0
- Gobbo, G. D. (2020). Istruzione, formazione, lavoro: scenari complessi. *Florence Research (University of Florence)*. https://doi.org/10.19241/lll.v16i35.550
- Gobbo, G. D., Frison, D., & Pellegrini, M. (2021). Verso un modello di self-directed career management: una proposta di tirocinio digitale. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1230805
- Gorgievski, M. J., Stephan, U., Łaguna, M., & Moriano, J. A. (2017). Predicting Entrepreneurial Career Intentions. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714541
- Goulart, V. G., Liboni, L. B., & Cezarino, L. O. (2021). Balancing skills in the digital transformation era: The future of jobs and the role of higher education. *Industry and Higher Education*. https://doi.org/10.1177/09504222211029796
- Guichard, J. (2022). From Career Guidance to Designing Lives Acting for Fair and Sustainable Development. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09530-6
- Guleria, P., & Sood, M. (2022). Explainable AI and machine learning: performance evaluation and explainability of classifiers on educational data mining inspired career counseling. *Education and Information Technologies*. https://doi.org/10.1007/s10639-022-11221-2
- Gunawan, W., Creed, P. A., & Glendon, A. I. (2018). Development and Initial Validation of a Perceived Future Employability Scale for Young Adults. *Journal of Career Assessment*. https://doi.org/10.1177/1069072718788645
- Guo, T., Lu, K., He, T., Huang, M., Xu, Y., & Ni, Y. (2025). The Effect of Professional Ability on the Craftsman Spirit among Secondary Vocational School Students: The Mediating Role of Career Decision-Making Self-Efficacy and the Moderating Role of Goal Achievement. *European Journal of Education*. http://dx.doi.org/10.1111/ejed.70045
- Haddad, B., & Marx, A. A. (2018). Student Perceptions of Soft Skills &amp; Career Decision Self-Efficacy through Participation in SAE. *Journal of Agricultural Education*. https://eric.ed.gov/?id=EJ1200386
- Hall, M. E. (2018). Dual-Career Couple Counselling: An Elaboration of Life-Design Paradigm. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416218777882
- Hambali, I. (2019). Examining the Relevance of Indonesian Vocational High School Career Outcomes to the Labor Market. *Journal of Social Studies Education Research*. https://eric.ed.gov/?id=EJ1213205
- Han, H., & Rojewski, J. W. (2015). Gender-Specific Models of Work-Bound Korean Adolescents' Social Supports and Career Adaptability on Subsequent Job Satisfaction. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845314545786
- Hanushek, E. A., Schwerdt, G., Woessmann, L., & Zhang, L. (2016). General Education, Vocational Education, and Labor-Market Outcomes over the Lifecycle. *The Journal of Human Resources*. https://doi.org/10.3368/jhr.52.1.0415-7074r
- Hatunoglu, B. Y. (2021). The Impressions of School Managers on Psychological Counseling and Guidance Services: A Descriptional Study. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1287213
- Haug, E. H., Plant, P., Valdimarsdóttir, S., Bergmo-Prvulovic, I., Vuorinen, R., Lovén, A., & Vilhjálmsdóttir, G. (2019). Nordic Research on Educational and Vocational Guidance: A Systematic Literature Review of Thematic Features between 2003 and 2016. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9375-4
- Hearne, L., King, P., Geary, T., & Kenny, N. (2018). &quot;Science of the Singular&quot;: An Explanatory Single Case Study of Whole School Guidance Counselling in Ireland. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9363-8
- Hinostroza Huacho, M. T. (2026). Desempeño docente tutor y actitudes hacia el estudio en estudiantes de nivel secundaria de Tápuc. *Llimpi*. https://doi.org/10.54943/lree.v6i1.818
- Ho, K. H., Jaafar, W. M. W., Yusop, Y. M., & T’ng, S. T. (2024). Exploratory Study of Career Decision Self-Efficacy as the Mediator for Decisional Procrastination, Career Exploration and Career Decision Making Difficulties among Malaysian Undergraduates. *International Society for Technology, Education, and Science*. https://eric.ed.gov/?id=ED673072
- Holliday, G. (2023). Exploring the Relationship between Career Adaptability and Transferable Skills: An Intervention Study. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:30571250
- Holt-White, E., Montacute, R., & Tibbs, L. (2022). Paving the Way: Careers Guidance in Secondary Schools. *Sutton Trust*. https://www.suttontrust.com/wp-content/uploads/2022/03/Paving-the-Way-1.pdf
- Horst, A. C. V. D., Klehe, U., & Heijden, B. I. J. M. V. D. (2016). Adapting to a looming career transition: How age and core individual differences interact. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2016.12.006
- Huang, J. (2015). Hardiness, Perceived Employability, and Career Decision Self-Efficacy among Taiwanese College Students. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845314562960
- Humayon, A. A., Raza, S., Khan, R. A., & Ansari, N. U. A. (2018). Effect of Family Influence, Personal Interest and Economic Considerations on Career Choice amongst Undergraduate Students in Higher Educational Institutions of Vehari, Pakistan. *International Journal of Organizational Leadership*. https://doi.org/10.33844/ijol.2018.60333
- Ibarra Uribe, L. M., & Fonseca Bautista, C. D. (2026). Características, alcances y limitaciones de la acción tutorial en el bachillerato. El papel del docente – tutor. *LATAM Revista Latinoamericana de Ciencias Sociales y Humanidades*. https://doi.org/10.56712/latam.v7i1.5478
- Ivaldi, S., Poy, S., & Scaratti, G. (2024). Setting e competenze di accompagnamento nell'esperienza del sistema duale: evidenze da un programma pilota. *RICERCHE DI PSICOLOGIA*. https://doi.org/10.3280/rip2023oa16122
- Jackson, D. (2016). Re-conceptualising graduate employability: the importance of pre-professional identity. *Higher Education Research & Development*. https://doi.org/10.1080/07294360.2016.1139551
- Jackson, D., & Bridgstock, R. (2020). What actually works to enhance graduate employability? The relative value of curricular, co-curricular, and extra-curricular learning and paid work. *Higher Education*. https://doi.org/10.1007/s10734-020-00570-x
- Jackson, P. A. (2021). The Predictability of Demographic Academic Factors on the Career Decision Making and Self-Efficacy of African American Freshman College Students. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28492286
- Jahng, K. E., & Kim, D. (2021). College Students&apos; Adult Attachment and Career Adaptability: Mediation by Maladaptive Perfectionism and Moderation by Gender. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845319869536
- Jang, H. (2017). Testing a Mediation Framework for the Link between LGB Identity and Career Decision-Making Self-Efficacy among Sexual Minority College Students. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:10603118
- Jang, H., Smith, C. K., & Duys, D. K. (2021). LGB Identity and Career Decision-Making Self-Efficacy among Sexual Minority College Students. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09428-1
- Jia, Y., Hou, Z., Zhang, H., & Xiao, Y. (2022). Future Time Perspective, Career Adaptability, Anxiety, and Career Decision-Making Difficulty: Exploring Mediations and Moderations. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845320941922
- Jiang, Z., Wang, Y., Li, W., Peng, K. Z., & Wu, C. (2022). Career proactivity: A bibliometric literature review and a future research agenda. *Applied Psychology*. https://doi.org/10.1111/apps.12442
- John, I. E., Udofia, N., Udoh, N. A., & Anagbogu, M. A. (2016). Development of e-Career Guidance Programme for Secondary Schools in Akwa Ibom State. *Educational Media International*. http://dx.doi.org/10.1080/09523987.2016.1254886
- Kamm, C., Gebhardt, A., Gonon, P., Brühwiler, C., & Dernbach-Stolz, S. (2020). Learners&apos; Perceptions of a Career Guidance Curriculum in Different School-Based Support Systems in Switzerland. *Journal of Vocational Education and Training*. http://dx.doi.org/10.1080/13636820.2019.1610474
- Kara, A. (2026). A Test of the Career Construction Model of Adaptation in a Sample of Turkish Undergraduate Students: A Two-Wave Longitudinal Mediation Study. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09696-1
- Karacan-Ozdemir, N., & Yerin Guneri, O. (2017). The Factors Contribute to Career Adaptability of High-School Students. *Eurasian Journal of Educational Research*. https://eric.ed.gov/?id=EJ1148889
- Karimi, S., Esmaeili, M., & Farani, A. Y. (2026). How Protean Career Orientation Affects Career Decidedness: The Mediating Role of Career Adaptability and Career Decision Self-Efficacy. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09702-6
- Kettunen, J., Lee, J., & Vuorinen, R. (2020). Exploring Finnish Guidance Counselors&apos; Conceptions of Career Management Skills. *SAGE Open*. http://dx.doi.org/10.1177/2158244020968778
- Khalid, K., & Ahmad, A. M. (2021). The Relationship between Employability Skills and Career Adaptability: A Case of Undergraduate Students of the United Arab Emirates. *Higher Education, Skills and Work-based Learning*. http://dx.doi.org/10.1108/HESWBL-08-2020-0175
- Khaouja, I., Kassou, I., & Ghogho, M. (2021). A Survey on Skill Identification From Online Job Ads. *IEEE Access*. https://doi.org/10.1109/access.2021.3106120
- Kim, B., Lee, B. H., Ha, G., Lee, H. K., & Lee, S. M. (2015). Examining Longitudinal Relationships between Dysfunctional Career Thoughts and Career Decision-Making Self-Efficacy in School-to-Work Transition. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845315578903
- Kirdök, O., & Bölükbasi, A. (2018). The Role of Senior University Students&apos; Career Adaptability in Predicting Their Subjective Well-Being. *Journal of Education and Training Studies*. https://eric.ed.gov/?id=EJ1175550
- Kleynhans, R., Nel, P., & Maree, K. (2024). Performing Artists&apos; Career Trajectory from a Career Construction Perspective. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2364599
- Knekta, E., Runyon, C., & Eddy, S. L. (2019). One Size Doesn’t Fit All: Using Factor Analysis to Gather Validity Evidence When Using Surveys in Your Research. *CBE—Life Sciences Education*. https://doi.org/10.1187/cbe.18-04-0064
- Kochanowicz, A. M. (2025). Review of: Ilaria Tatulli. Ragazze e donne con disabilità: Percorsi storico-culturali, narrazioni e orientamento formativo [Girls and Women with Disabilities: Historical-Cultural Pathways, Narratives, and Formative Orientation]. Milano: FrancoAngeli, 2023. 179 pp. *INSTED: Interdisciplinary Studies in Education &amp; Society*. https://doi.org/10.34862/tce.2025.2.6
- Kouni, Z., & Koutsoukos, M. (2019). The Counseling Role of the Teacher in Greek Secondary Schools: Investigating Students&apos; Attitudes toward It. *Education Quarterly Reviews*. https://eric.ed.gov/?id=EJ1274508
- Kouni, Z., & Koutsoukos, M. (2021). Adolescents&apos; Perceptions of Exploring Professional Interests and Preferences Using a Psychometric Tool. *European Journal of Educational Sciences*. https://eric.ed.gov/?id=EJ1293107
- Koyuncuoğlu, Ö. (2020). An Investigation of Academic Motivation and Career Decidedness among University Students. *International Journal of Research in Education and Science*. https://doi.org/10.46328/ijres.1694
- Koçak, O., Ak, N., Erdem, S. S., Sinan, M., Younis, M. Z., & Erdoğan, A. (2021). The Role of Family Influence and Academic Satisfaction on Career Decision-Making Self-Efficacy and Happiness. *International Journal of Environmental Research and Public Health*. https://doi.org/10.3390/ijerph18115919
- Kruskopf, S., Lobbas, C., Meinander, H., Söderling, K., Martikainen, M., & Lehner, O. M. (2020). Digital Accounting and the Human Factor: Theory and Practice. *ACRN Journal of Finance and Risk Perspectives*. https://doi.org/10.35944/jofrp.2020.9.1.006
- Kuijpers, M. (2019). Career Guidance in Collaboration between Schools and Work Organisations. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1548007
- Kuijpers, M., & Meijers, F. (2017). Professionalising Teachers in Career Dialogue: An Effect Study. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2015.1121203
- Kumar, D. A., Lau, P. L., Chua, K. H., Idris, M. A., Goh, S. L., & Abdullah, H. S. L. (2025). Perceived Social Support, Resilience and Career Adaptability among Malaysian University Students: A Structural Equation Model. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2586118
- Kurniasih, H., & Salim, R. M. A. (2022). Perceived Peer Support as a Moderator of the Relationship between Core Self-Evaluations and Career Adaptability among University Students from Papua Region. *Electronic Journal of Research in Educational Psychology*. https://ojs.ual.es/ojs/index.php/EJREP/article/view/4812/7471
- La Rocca, C., & Margottini, M. (2023). Il Quaderno per riflettere sul Senso della Vita. Orientamento e valori nel progetto di vita di giovani con background migratorio. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp1-2023oa15881
- Ladogana, M., Loiodice, I., Dato, D., & Colangelo, C. (2018). L'alternanza scuola-lavoro all'Università di Foggia. Un'occasione di public engagement. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt000013
- LaGree, D., Tefertiller, A., & Olsen, K. (2021). Preparing Mass Communications Students for an Evolving Industry: The Influence of Emotional Intelligence and Extracurricular Involvement on Career Adaptability. *Journalism and Mass Communication Educator*. http://dx.doi.org/10.1177/1077695820924303
- Lam, M. C., & Santos, A. (2017). The Impact of a College Career Intervention Program on Career Decision Self-Efficacy, Career Indecision, and Decision-Making Difficulties. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717714539
- Le, D., Tran-Thi, T., Cao, X., & Giang, T. (2020). A Pilot Result on Applying the Vocational School-Based Program for Vietnamese High School Students Based on a New Individual Guidance Approach. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1262403
- Lee, H. (2022). The Influences of College Life Adaptation and Career Decision Self-Efficacy on Career Achievement Stress: Focus on Students Majoring in Piano Performance in South Korea. *International Journal of Music Education*. http://dx.doi.org/10.1177/02557614211050991
- Lee, I. H. (2018). The Link between Socioeconomic Status and Career Adaptability among Korean Adolescents: The Mediating Role of Parental Career-Related Support. *Career and Technical Education Research*. https://doi.org/10.5328/cter43.1.57
- Lehman, Y. P., Ribeiro, M. A., da Conceição Coropos Uvaldo, M., & da Silva, F. F. (2015). A Psychodynamic Approach on Group Career Counseling: A Brazilian Experience of 40 Years. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-014-9276-0
- Levin, N., Braunstein‐Bercovitz, H., Lipshits‐Braziler, Y., Gati, I., & Rossier, J. (2019). Testing the structure of the Career Decision-Making Difficulties Questionnaire across country, gender, age, and decision status. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2019.103365
- Li, K., Peng, M. Y., Du, Z., Li, J., Yen, K., & Tsao, Y. (2020). Do Specific Pedagogies and Problem-Based Teaching Improve Student Employability? A Cross-Sectional Survey of College Students. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2020.01099
- Li, T., Tien, H. S., Gu, J., & Wang, J. (2023). The Relationship between Social Support and Career Adaptability: The Chain Mediating Role of Perceived Career Barriers and Career Maturity. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09515-x
- Li, X., Tao, W., Zhang, J., Luo, J., Cai, Y., Deng, M., Hou, L., Yang, Y., Xu, D., Wang, G., & Shi, W. (2025). Regression Tree Analysis of Factors Influencing Career Adaptability in College Students. *Education & Training*. https://doi.org/10.1108/ET-03-2024-0108
- M., B. M., M., S., & E., Z. (2023). Il dis-orientamento come navigazione nell’incertezza:una ricerca con adolescenti in comunita di indaginefilosofica. *Padua Research Archive (University of Padova)*. https://doi.org/10.19241/lll.v20i43.784
- Ma, Y., Bennett, D., & Chen, S. (2023). Perceived Organisational Support and University Students&apos; Career Exploration: The Mediation Role of Career Adaptability. *Higher Education Research and Development*. http://dx.doi.org/10.1080/07294360.2022.2115983
- Magee, M., Kuijpers, M., & Runhaar, P. (2025). What Do We Expect from Career Guidance in Schools? A Comparison of the Intended Results in National and School Policy. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2487491
- Makarova, E., Aeschlimann, B., & Herzog, W. (2019). The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science on Secondary Students' Career Aspirations. *Frontiers in Education*. https://doi.org/10.3389/feduc.2019.00060
- Malavasi, P. (2023). Sistemi educativi, orientamento, lavoro. Nuove generazioni e ricerca pedagogica. *Studi sulla Formazione/Open Journal of Education*. https://doi.org/10.36253/ssf-14968
- Marcarini, M. F. R. L. (2012). Orientamento: a ciascuno la sua strada. Evoluzione delle teorie e riflessioni educative. *Aisberg (University of Bergamo)*. http://hdl.handle.net/10446/27024
- Marcarini, M. F. R. L. (2022). Il progetto “Rompiscatole”. Gli studenti drop-out come progettisti per migliorare soft skills, creatività e STEAM. *IUL Research*. https://doi.org/10.57568/iulres.v3i6.345
- Marcuccio, M., Zappoli, S., Boga, C., Melucci, D., & Strocchi, E. (2020). L’uso dei risultati del Questionario di Percezione delle Competenze Strategiche (QPCS) nell’ambito di un percorso di orientamento in ingresso con studenti universitari. L’esperienza del Piano Lauree Scientifiche (PLS) - Chimica dell’Università di Bologna. *Archivio istituzionale della ricerca (Alma Mater Studiorum Università di Bologna)*. http://hdl.handle.net/11585/795707
- Maree, J. G. (2017). Mid-Career Construction Counselling to Instill Spiritual Awareness and Allay Fear. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1163260
- Maree, J. G. (2018). Promoting Career Development in the Early Years of a Person&apos;s Life through Self- and Career Construction Counselling (Using an Integrated, Qualitative + Quantitative Approach): A Case Study. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1365361
- Maree, J. G. (2019). Self- And Career Construction Counseling for a Gifted Young Woman in Search of Meaning And Purpose. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9377-2
- Maree, J. G. (2020). Career Construction Counselling Aimed at Enhancing the Narratability and Career Resilience of a Young Girl with a Poor Sense of Self-Worth. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2019.1622536
- Maree, J. G. (2020). Connecting Conscious Knowledge with Subconscious Advice through Career Construction Counselling to Resolve Career Choice Indecision. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1255519
- Maree, J. G. (2020). Counselling for Self- and Career Construction Outcomes for an Adolescent Boy with Tourette&apos;s Disorder: Single Participant Intervention Research. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2020.1787401
- Maree, J. G. (2020). Innovative Career Construction Counselling for a Creative Adolescent. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1504202
- Maree, J. G. (2022). Using Integrative Career Construction Counselling to Promote Autobiographicity and Transform Tension into Intention and Action. *Education Sciences*. https://eric.ed.gov/?id=EJ1339512
- Maree, J. G. (2025). Career Construction Counselling Intervention to Promote the Sense of Calling of a Disadvantaged Black Woman. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2407782
- Maree, J. G. (2026). Integrative Career Construction Counselling with Seriously Disadvantaged, Unemployed Black Youths: Semi-Longitudinal, Exploratory Research. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2606373
- Maree, J. G., & Maree, N. (2021). The Influence of Group Life-Design-Based Counselling on Learners&apos; Academic Self-Construction: A Collective Case Study. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1315439
- Maree, J. G., & Nortjé, M. (2023). Enhancing the Sense of Self of a Mid-Career Woman through Career Construction Counselling. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09520-0
- Maree, K. (2024). In Search of Career-Life Meaning: Enhancing the Existential Experience of a Gifted Learner. *Gifted Education International*. http://dx.doi.org/10.1177/02614294241254914
- Martaningsih, S. T., Soenarto, & Istiyono, E. (2019). Evaluation Model of Career Counseling Program in Vocational High School. *International Journal of Evaluation and Research in Education*. https://eric.ed.gov/?id=EJ1220877
- Marzana, D., Poy, S., Rosina, A., & Sironi, E. (2018). Alternanza scuola-lavoro e sviluppo delle soft skills: un'indagine sulle attese dei giovani. *PubliCatt (Università Cattolica del Sacro Cuore)*. https://doi.org/10.32076/ra10212
- Massaro, S. (2015). Orientamento e formazione insegnanti. Un modello di formazione del tutor di tirocinio. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. http://hdl.handle.net/11586/278959
- Mathiesen, I. H., & Gunnarsdottir, H. M. (2022). Separate Counselling Services in Norwegian Upper Secondary Schools. A Possibility for a Collective Holistic Approach?. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09494-z
- Medugorac, V., Šverko, I., & Babarovic, T. (2020). Careers in Sustainability: An Application of Social Cognitive Career Theory. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-019-09413-3
- Melacarne, C., & Orefice, C. (2018). Soft skills e occupabilità giovanile. *Use Siena air (University of Siena)*. http://hdl.handle.net/11365/1059034
- Merino-Tejedor, E., Serrano-Fernández, M., Boada-Cuerva, M., & Sora, B. (2025). Career Adaptability and Career Construction as Mediating Variables between Hardiness and Vocational Identity. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1462002
- Mezhoudi, N., Alghamdi, R., Aljunaid, R., Krichna, G., & Düştegör, D. (2021). Employability prediction: a survey of current approaches, research challenges and applications. *Journal of Ambient Intelligence and Humanized Computing*. https://doi.org/10.1007/s12652-021-03276-9
- Milani, L., & Mosso, C. O. (2015). PhD program between vocational and lifelong guidance. Thoughts, paths and proposals for training/Dottorato tra orientamento e accompagnamento. Riflessioni, percorsi e proposte per la formazione. *Institutional Research Information System University of Turin (University of Turin)*. http://hdl.handle.net/2318/1526152
- Milot-Lapointe, F., Savard, R., & Le Corff, Y. (2020). Effect of Individual Career Counseling on Psychological Distress: Impact of Career Intervention Components, Working Alliance, and Career Indecision. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-019-09402-6
- Minta, J., & Kargul, J. (2016). Significance of Educational and Vocational Counselling in Low-Skilled People's Narratives. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2016.1150961
- Modiba, M. R., & Sefotho, M. M. (2019). Life Orientation Teacher Training Needs in Career Guidance at Rural High Schools. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1242882
- Monteiro, S., Taveira, M. D. C., & Almeida, L. (2019). Career Adaptability and University-to-Work Transition: Effects on Graduates&apos; Employment Status. *Education & Training*. http://dx.doi.org/10.1108/ET-10-2018-0206
- Morandini, S., Fraboni, F., Angelis, M. D., Puzzo, G., Giusino, D., & Pietrantoni, L. (2023). The Impact of Artificial Intelligence on Workers’ Skills: Upskilling and Reskilling in Organisations. *Informing Science The International Journal of an Emerging Transdiscipline*. https://doi.org/10.28945/5078
- Motlova, V., & Honsova, P. (2021). The Effects of a 13-Week Career Development Programme on Career-Adapting Thoughts and Behaviours. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09454-z
- Mudulia, M. A., Ayiro, L. P., & Kipsoi, E. (2017). Relationship between Forms of Career Guidance, Academic Performance and Subsequent Career Choice of High School Girls: A Case of Vihiga County, Kenya. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1143834
- Mura, A., Tatulli, I., & Agrillo, F. (2021). Disabilità intellettiva e orientamento formativo. Un'indagine esplorativa sui dati dell'integrazione. *UNICA IRIS Institutional Research Information System (University of Cagliari)*. https://doi.org/10.14605/iss2022109
- Murat, M. H., & Ozdemir, N. K. (2020). Career Adaptabilities of Rural Gifted Adolescents in Turkey. *Gifted Education International*. http://dx.doi.org/10.1177/0261429420940812
- Naderi, M., Esfahani, A. K., & Zahrakar, K. (2025). Efficacy of Online Group Counseling Based on My Career Story (MCS) Approach on Career Adaptability. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09664-9
- Nadon, D., Samson, A., Gazzola, N., & Thériault, A. (2016). Becoming a Guidance Counsellor in Ontario: Formative Influences from Counsellors' Perspective. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9317-3
- Nasir, A., Hashmi, M. A., Siddique, J. A., Adnan, M., & Kanwal, Z. (2017). Perception of Secondary School Students Regarding Guidance and Counseling in Quetta. *Bulletin of Education and Research*. https://eric.ed.gov/?id=EJ1210247
- Naziz, A. (2019). Collaboration for transition between TVET and university: a proposal. *International Journal of Sustainability in Higher Education*. https://doi.org/10.1108/ijshe-10-2018-0197
- Nightingale, M., Iakovidou, E., & Janta, B. (2020). Career Guidance in Schools: Research with Schools and Providers of Career Guidance Services in Cambridgeshire and Peterborough. Research Report. RR-4491-CA. *RAND Europe*. https://doi.org/10.7249/RR4491
- Nirchi, S. (2025). Assessment and guidance: the central role of students. *Iris (Roma Tre University)*. https://doi.org/10.14668/qtimes_17433
- Nwamuo, P. A., & Ugonna, C. E. (2015). Counselling for Occupational Development. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1086326
- Nweze, T., & Okolie, U. C. (2015). Effective Vocational Guidance and Counselling Programmes: Creating Opportunities for Harnessing Potentials of Street Beggars. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1077464
- Ochoco, M. S. A., & Ty, W. E. G. (2022). Examining the Career Construction Model of Adaptation among Filipino Senior High School Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211037011
- Odaci, H., Çikrikçi, N., & Irem Degerli, F. (2023). The Role of Problem-Solving Skills in Career Decision-Making Self-Efficacy and Vocational Outcome Expectations. *International Journal of Educational Reform*. http://dx.doi.org/10.1177/10567879221076084
- Ogutu, J. P., Odera, P., & Maragia, S. N. (2017). Self-Efficacy as a Predictor of Career Decision Making among Secondary School Students in Busia County, Kenya. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1139690
- Olsen, A., & Thomsen, R. (2026). Career Counsellors' Perspectives on Educational Mobility in Denmark. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09706-2
- Onag, Z., Çevik, S., & Erdem, Y. (2021). Is There a Relationship between the Time Management Skills of Sports Manager Candidates and Career Decision Self-Efficacy?. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1307312
- Oomen, A. (2021). Involving Students, Parents and Community in Career Development Services in Secondary Schools. *Journal for Specialists in Group Work*. http://dx.doi.org/10.1080/01933922.2020.1856251
- Otwine, A., Matagi, L., & Baguma, P. (2025). Career Self-Concept of Students and School-Based Career Guidance and Counseling. A Case Study of Secondary Schools in Ankole Sub-Region Southwestern Uganda. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2422629
- Ozdemir, N. K. (2019). Qualitative Exploration of Career Adaptability of Turkish Adolescents. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416218821451
- Ozlem, U. (2019). The Effects of Career Interventions on University Students&apos; Levels of Career Decision-Making Self-Efficacy: A Meta-Analytic Review. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416219857567
- Pace, F., Mobile, C. U., Tata, G. S., & Bellantoni, F. (2015). Adattabilità, benessere e ricerca attiva del lavoro nei giovani disoccupati. *Nova Science Publishers (Nova Science Publishers, Inc.)*. http://hdl.handle.net/10447/216254
- Pace, U., Viscuso, E., Buzzai, C., Bellomia, O., Al&#x00F9, A., Cibella, S., & Passanisi, A. (2026). The Complex Role Played by Creativity and Competitive Attitude on Career Self-Efficacy among Adolescents. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2595482
- Pagani, V., Rossi, M., Viscuso, G., Benvenuto, G., & Pastori, G. (2025). Rethinking PCTO with Student Voice: opportunities, challenges, and perspectives for combating school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17616
- Pajic, S., Ulceluşe, M., Kismihók, G., Mol, S. T., & Hartog, D. N. D. (2017). Antecedents of job search self-efficacy of Syrian refugees in Greece and the Netherlands. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2017.11.001
- Park, I., Kim, M., Kwon, S., & Lee, H. (2018). The Relationships of Self-Esteem, Future Time Perspective, Positive Affect, Social Support, and Career Decision: A Longitudinal Multilevel Study. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2018.00514
- Park, S. H., & Jun, J. (2017). Structural Relationships among Variables Affecting Elementary School Students&apos; Career Preparation Behavior: Using a Multi-Group Structural Equation Approach. *International Electronic Journal of Elementary Education*. https://eric.ed.gov/?id=EJ1165372
- Parmentier, M., Pirsoul, T., & Nils, F. (2019). Examining the impact of emotional intelligence on career adaptability: A two-wave cross-lagged study. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2019.05.052
- Parmentier, M., Pirsoul, T., & Nils, F. (2022). Career Adaptability Profiles and Their Relations with Emotional and Decision-Making Correlates among Belgian Undergraduate Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211005553
- Parola, A., & Marcionetti, J. (2022). Career Decision-Making Difficulties and Life Satisfaction: The Role of Career-Related Parental Behaviors and Career Adaptability. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845321995571
- Pavlova, M., Lee, J. C., & Maclean, R. (2017). Complexities of school to work transitions. *Educational Research for Policy and Practice*. https://doi.org/10.1007/s10671-017-9211-5
- Peila-Shuster, J. J. (2018). Fostering Hope and Career Adaptability in Children&apos;s Career Development. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1385610
- Peila-Shuster, J. J., Tandy, K. N., & Gonzalez-Voller, J. (2021). Turning the Page: A Career Construction Counseling Group Design for Mid-to-Late Career Unemployed Adults. *Journal for Specialists in Group Work*. http://dx.doi.org/10.1080/01933922.2021.1900957
- Peng, M. Y., Wang, L., Yue, X., Yan, X., & Feng, Y. (2021). A Study on the Influence of Multi-Teaching Strategy Intervention Program on College Students’ Absorptive Capacity and Employability. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2021.631958
- Percy, C., & Tanner, E. (2023). Careers Hubs: Pilot of a Place-Based School Improvement Network in England. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2044014
- Perry, J. C., & Shannon, L. (2017). How Vocational Psychologists Can Make a Difference in K-12 Education. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-016-9335-9
- Piccone, F. (2024). I corsi in Dams per le competenze trasversali:empowerment, professioni, formazione del pubblico musicale. *Iris (Roma Tre University)*. https://hdl.handle.net/11590/546987
- Piccone, F. (2025). Il contributo dei PCTO alla formazione del pubblico musicale: ricerca musicologica, strategie didattiche. *Musica docta*. https://doi.org/10.60923/issn.2039-9715/23523
- Pietkiewicz, I. J. (2016). Reaching a Decision to Change Vocation: A Qualitative Study of Former Priests' Experiences. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9318-2
- Pietrzyk, I., Erdmann, M., Schneider, J., Jacob, M., & Helbig, M. (2025). Guidance Counseling Can Reduce Inequality in University Enrollment in Germany: Results from a Randomized Controlled Trial. *Sociology of Education*. http://dx.doi.org/10.1177/00380407251323888
- Pignault, A., Rastoder, M., & Houssemand, C. (2023). The Relationship between Self-Esteem, Self-Efficacy, and Career Decision-Making Difficulties: Psychological Flourishing as a Mediator. *European Journal of Investigation in Health Psychology and Education*. https://doi.org/10.3390/ejihpe13090113
- Pordelan, N., & Hosseinian, S. (2021). Online Career Counseling Success: The Role of Hardiness and Psychological Capital. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09452-1
- Pordelan, N., Hosseinian, S., & Baei Lashaki, A. (2021). Digital Storytelling: A Tool for Life Design Career Intervention. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-020-10403-0
- Pordelan, N., Sadeghi, A., Abedi, M. R., & Kaedi, M. (2020). Promoting Student Career Decision-Making Self-Efficacy: An Online Intervention. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-019-10003-7
- Poulsen, B. K. (2020). Insights and Outlooks: Career Learning in the Final Years of Compulsory School. *Education Inquiry*. http://dx.doi.org/10.1080/20004508.2020.1713691
- Preble, B. C. (2016). Getting Your Counselor to Support Technology Education. *Technology and Engineering Teacher*. https://www.iteea.org/Publications/Journals/TET/TETSept2016.aspx
- Pulliam, N., Ieva, K. P., & Burlew, L. (2017). The Relationship between Perceived Career Barriers and Career Decision Self-Efficacy on Initial Career Choice among Low-Income, First Generation, Pre-Freshman, College-Bound Students. *Journal of College Access*. https://eric.ed.gov/?id=EJ1167471
- Qiao, X., & Huang, J. (2019). Effect of College Students&apos; Entrepreneurial Self-Efficacy on Entrepreneurial Intention: Career Adaptability as a Mediating Variable. *International Journal of Educational Methodology*. https://eric.ed.gov/?id=EJ1225555
- R., S., & F., P. (2025). Il Progetto di Vita. Verso un paradigma integrato tra Universal Design for Transition e Life Designing. *U-PAD Unimc - Open Digital Publications (University of Macerata)*. https://journals.francoangeli.it/index.php/ess/article/view/20910
- Rafiana, N. N. (2023). Technopreneurship Strategy to Grow Entrepreneurship Career Options for Students in Higher Education. *ADI Journal on Recent Innovation (AJRI)*. https://doi.org/10.34306/ajri.v5i2.995
- Re, L. D., & Bonelli, R. (2024). Una buona pratica pedagogica per l’orientamento: pnrr e orientamento attivo nella transizione scuola-università nell’a.a. 2023-24 all’Università di Padova. *MeTis - Mondi educativi Temi indagini suggestioni*. https://doi.org/10.30557/mt00318
- Re, L. D., & Nigri, A. (2025). Strategie di valutazione per contrastare la dispersione universitaria attraverso l’empowerment e per progettare pratiche di orientamento educativo e professionale: un progetto prin delle università di padova e foggia. *Community Notebook People Education and Welfare in the Society 5 0*. https://doi.org/10.61007/qdc.2025.3.390
- Re, L. D., Meneghetti, C., Bonelli, R., & Feraco, T. (2024). "Destinazione Università": un percorso innovativo online di orientamento per lo sviluppo di competenze trasversali. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa1-2024oa18033
- Ricciardi, M. (2021). Per costruire competenze orientative: ambienti di apprendimento e professionalità docente. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.7346/-fei-xix-02-21_13
- Rice, S., & Hooley, T. (2024). How Can and Should Secondary School Teachers Be Involved in Building Students&apos; Career Knowledge and Skills? A Delphi Study of the Expert Community. *Journal of Education and Work*. http://dx.doi.org/10.1080/13639080.2025.2456849
- Rice, S., Hooley, T., & Crebbin, S. (2022). Approaches to Quality Assurance in School-Based Career Development: Policymaker Perspectives from Australia. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1919860
- Riva, M., & Badino, M. (2026). L’esperienza istituzionale del Gruppo Orientamento in ingresso – Commissione CRUI 2022-2025. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/615181
- Riva, M., Pettenati, M., Martinelli, S., & Tancredi, A. (2026). Sinergie istituzionali per l’orientamento: il laboratorio di co-progettazione CRUI-INDIRE. *BOA (University of Milano-Bicocca)*. https://hdl.handle.net/10281/616424
- Robertson, P. J., Meldrum, S., & Earnshaw, H. (2025). Careers Work in Scottish State Secondary Schools: The Guidance Teacher as Pastoral Firefighter. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2463444
- Rochat, S. (2018). Family Therapy Perspectives on Anxiety Manifestation in Career Counseling: A Case Illustration with an Adolescent. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-017-9348-z
- Romero-Rodríguez, S., Moreno-Morilla, C., & García-Jiménez, E. (2022). Career Development Learning in Childhood: A Collaborative Guidance Approach in Spanish Low-Income Contexts. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1943738
- Rossier, J., Rochat, S., Sovet, L., & Bernaud, J. (2022). Validation of a French Version of the Career Decision-Making Difficulties Questionnaire: Relationships with Self-Esteem and Self-Efficacy. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211009975
- Rossini, V., Gemma, C. M., Manuti, A., & Pastore, S. (2014). Cosa mi aspetto dall’Università? Un’esperienza di orientamento e … gli studenti rispondono. *CINECA IRIS Institutional Research Information System (University of Bari Aldo Moro)*. https://doi.org/10.12897/01.00036
- Roy, P. (2020). Career Guidance: A Way of Life. *Online Submission*. https://eric.ed.gov/?id=ED613308
- Roziqi, M. (2025). Career Guidance and Counseling Strategy Based on Nusantara Culture for the Implementation of the Independent Curriculum in High School: A Narrative Review. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23415
- Sahin, I., & Kirdök, O. (2018). Investigation of Relationship between High School Students&apos; Career Adaptability, Subjective Well-Being and Perceived Social Support. *International Education Studies*. https://eric.ed.gov/?id=EJ1186375
- Salerni, A. (2016). Il tirocinio universitario come strumento orientativo/formativo. Il modello dei Corsi di laurea pedagogici della Sapienza (Università di Roma). *Revista Practicum*. https://doi.org/10.24310/revpracticumrep.v1i1.8258
- Santilli, S., Di Maggio, I., Ginevra, M. C., Nota, L., & Soresi, S. (2023). Stories of Courage in a Group of Asylum Seekers for an Inclusive and Sustainable Future. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09495-y
- Santilli, S., Ginevra, M. C., Di Maggio, I., Soresi, S., & Nota, L. (2022). In the Same Boat? An Online Group Career Counseling with a Group of Young Adults in the Time of COVID-19. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09505-z
- Santilli, S., Ginevra, M. C., Maggio, I. D., Soresi, S., & Nota, L. (2025). Construction and Initial Validation of the Scale &quot;Goals for Future Design of the 2030 Agenda&quot;. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-023-09626-7
- Santis, A. D. (2012). Orientamento universitario ed eLearning: il progetto E-start delle Facoltà di Agraria e Scienze della Formazione dell’Università degli Studi di Foggia. *IRIS UNIMORE (University of Modena and Reggio Emilia)*. http://hdl.handle.net/11380/1177683
- Santisi, G., Magnano, P., Platania, S., & Ramaci, T. (2018). Psychological resources, satisfaction, and career identity in the work transition: an outlook on Sicilian college students. *Psychology Research and Behavior Management*. https://doi.org/10.2147/prbm.s164745
- Sartori, F., Ress, A., & Buzzi, C. (2016). Ripensare all’alternanza: le valutazioni critiche dei neo-diplomati trentini nei confronti delle azioni proposte dalle scuole. *Institutional Research Information System (Università degli Studi di Trento)*. http://hdl.handle.net/11572/154660
- Sartori, R., Tommasi, F., Hamam, F. A., & Ceschi, A. (2024). Unrevealing the Interplay between Internal and External Factors Leading to Career Decidedness: A Three-Wave Study. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/10384162241263049
- Sartorius, K. C. (2020). Counseling US Women for Economic Citizenship: Deans of Women and the Beginnings of Vocational Guidance. *Paedagogica Historica: International Journal of the History of Education*. http://dx.doi.org/10.1080/00309230.2020.1818798
- Savickas, M. L., Nota, L., Rossier, J., Dauwalder, J., Duarte, E., Guichard, J., Soresi, S., Esbroeck, R. V., & Vianen, A. R. V. (2010). Life design: Un paradigma per la costruzione della vita professionale nel XXI secolo. *IRIS*. https://iris.unil.ch/handle/iris/191260
- Scalera, V., & Alivernini, F. (2010). La transizione alla scuola superiore: modello teorico, costruzione e validazione della Scala di Difficoltà di Transizione (SDIT). *Cineca Institutional Research Information System (Tor Vergata University)*. http://hdl.handle.net/2108/11120
- Schachter, C. (2024). Chapter Intelligenza Artificiale in Higher Education: applicazioni, sfide e rischi. *Directory of Open access Books (OAPEN Foundation)*. https://directory.doabooks.org/handle/20.500.12854/149907
- Schippers, M. C., & Ziegler, N. (2019). Life Crafting as a Way to Find Purpose and Meaning in Life. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2019.02778
- Schreiber, M., Gschwend, A., & Iller, M. S. (2020). The Vocational ID -- Connecting Life Design Counselling and Personality Systems Interaction Theory. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1538495
- Scierri, I. D. M., Bartolucci, M., & Batini, F. (2018). Il successo formativo per prevenire la dispersione: gli effetti di una didattica attiva sul potenziamento delle strategie di studio nella scuola secondaria di primo grado. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/7752
- Scierri, I. D. M., Toti, G., & Trapani, G. (2019). Didattica attiva e orientamento narrativo: un approccio integrato per favorire autostima, autoefficacia e resilienza. *Florence Research (University of Florence)*. https://doi.org/10.6092/issn.1970-2221/9192
- Segbenya, M., Dankyi, L. A., Dankyi, J. K., Agyei, P. M., & Minadzi, V. M. (2023). Sixty-Six Years of a Guidance Service Delivery in Ghana: Analysis of Stakeholders&apos; Attitudes and Perceived Relevance on Career Success. *Cogent Education*. http://dx.doi.org/10.1080/2331186X.2023.2188805
- Seker, G., & Çapri, B. (2022). The Effect of the Career Psychoeducation Program on the Career Decision Self-Efficacy and Educational Outcome Expectations of Eleventh-Grade Students. *International Journal of Progressive Education*. https://eric.ed.gov/?id=EJ1342685
- Sh&#x00E9, & Rochat, K. (2026). "Green Guidance": Which Interventions for Which Problems?. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09703-5
- Sharma, Y., Madan, A., Suri, A., Sijariya, R., Lohani, V. J., & Jindal, L. (2024). Building Career Resilience: The Interplay between University Life Satisfaction, Career Decision, and Career Adaptability. *International Journal of Learning and Change*. http://dx.doi.org/10.1504/IJLC.2024.140902
- Shiba, S. D., Xavier, R. S., Sneha, J. S., & Shobana, G. (2022). Career Guidance Application: A Digital Approach to Career Planning for Secondary Level Students. *Journal on School Educational Technology*. https://imanagerpublications.com/article/19253/
- Shu, X., Shu, X., & Ouyang, W. (2024). Secondary Students&apos; Academic Engagement through Career Construction: The Role of Parental Support and Career Hope. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231213629
- Sicurello, R. (2025). Orientamento attivo nella transizione scuola-università-lavoro. *EXCELLENCE AND INNOVATION IN LEARNING AND TEACHING*. https://doi.org/10.3280/exioa2-2024oa19156
- Simões, F., & Rio, N. B. D. (2020). How to increase rural NEETs professional involvement in agriculture? The roles of youth representations and vocational training packages improvement. *Journal of Rural Studies*. https://doi.org/10.1016/j.jrurstud.2020.02.007
- Sithole, A., Chiyaka, E. T., McCarthy, P., Mupinga, D. M., Bucklein, B. K., & Kibirige, J. (2017). Student Attraction, Persistence and Retention in STEM Programs: Successes and Continuing Challenges. *Higher Education Studies*. https://doi.org/10.5539/hes.v7n1p46
- Skovhus, R. B., & Thomsen, R. (2022). Using Critical Psychology in Analysis of Career Guidance and Counselling. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2050672
- Song, C., Xu, X., & Hashim, S. B. (2025). How Does Perceived Social Support Affect the Career Satisfaction of Chinese College Graduates in Their Early Careers? A Chain Mediation Model. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09667-6
- Soylu, Y., Siyez, D. M., & Ozeren, E. (2021). Gender Perception, Career Optimism and Career Adaptability among University Students: The Mediating Role of Personal Growth Initiative. *International Journal of Progressive Education*. https://eric.ed.gov/?id=EJ1286340
- Spurk, D., Hirschi, A., Wang, M., Valero, D. C., & Kauffeld, S. (2020). Latent profile analysis: A review and “how to” guide of its application within vocational behavior research. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103445
- Stambulova, N., Ryba, T. V., & Henriksen, K. (2020). Career development and transitions of athletes: the International Society of Sport Psychology Position Stand Revisited. *International Journal of Sport and Exercise Psychology*. https://doi.org/10.1080/1612197x.2020.1737836
- Stanzione, I., Marini, M., Truffelli, E., & Nigris, E. (2025). PCTO quality indicators, student satisfaction, and school dropout: a study in three Italian regions. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17602
- Stanzione, I., Truffelli, E., & Pagani, V. (2026). Dentro e fuori dalla scuola. *Fondazione Bologna University Press eBooks*. https://doi.org/10.30682/9791254777770
- Steingrímsdóttir, S. H., & Halldórsdóttir, S. (2016). Exacerbated Vulnerability in Existential Changes: The Essence of Dealing with Reduced Working Capacity. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9297-3
- Storme, M., Çelik, P., & Myszkowski, N. (2017). Career Decision Ambiguity Tolerance and Career Decision-Making Difficulties in a French Sample: The Mediating Role of Career Decision Self-Efficacy. *Journal of Career Assessment*. https://doi.org/10.1177/1069072717748958
- Suryadi, B., Sawitri, D. R., Hayat, B., & Putra, M. D. K. (2020). The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students. *International Journal of Instruction*. https://doi.org/10.29333/iji.2020.1324a
- Sutiman, Sofyan, H., Soenarto, Mutohhari, F., & Nurtanto, M. (2022). Students&apos; Career Decision-Making during Online Learning: The Mediating Roles of Self-Efficacy in Vocational Education. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1352758
- Söner, O. (2025). Mediating Career Transition between Career Decision Competence Expectancy and Career Adaptability and Optimism. *AERA Online Paper Repository*. https://doi.org/10.3102/2194038
- Tavakoli, M., Faraji, A., Vrolijk, J., Molavi, M., Mol, S. T., & Kismihók, G. (2022). An AI-based open recommender system for personalized labor market driven education. *Advanced Engineering Informatics*. https://doi.org/10.1016/j.aei.2021.101508
- Thenmozhi, C. (2018). Vocational Guidance and Its Strategies. *Shanlax International Journal of Education*. https://eric.ed.gov/?id=EJ1245230
- Tino, C., & Fedeli, M. (2019). L’Alternanza Scuola-Lavoro: uno studio qualitativo. *Research Padua  Archive (University of Padua)*. https://doi.org/10.13128/formare-17177
- Tomlinson, M. (2017). Forms of graduate capital and their relationship to graduate employability. *Education + Training*. https://doi.org/10.1108/et-05-2016-0090
- Torre, E. M. T. (2013). Resilienza e bilancio di competenze per gli studenti universitari: sperimentazione nel corso di laurea in Scienze della formazione primaria e nel Master Esperto nei processi educativi in adolescenza. *Institutional Research Information System University of Turin (University of Turin)*. http://hdl.handle.net/2318/141433
- Trentin, G. (2019). Mappe concettuali, flussi di conoscenza e sviluppo professionale continuo. *DOAJ (DOAJ: Directory of Open Access Journals)*. https://doi.org/10.13128/formare-16990
- Turda, E. S. (2024). The Relationship between Personality Factors, Vocational Identity and Career Decision-Making Self-Efficacy. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1417380
- Udayar, S., Fiori, M., Thalmayer, A. G., & Rossier, J. (2018). Investigating the link between trait emotional intelligence, career indecision, and self-perceived employability: The role of career adaptability. *Personality and Individual Differences*. https://doi.org/10.1016/j.paid.2018.06.046
- Ulas, O., & Yildirim, I. (2019). Influence of Locus of Control, Perceived Career Barriers, Negative Affect, and Hopelessness on Career Decision-Making Self-Efficacy among Turkish University Students. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9370-9
- Ulas-Kilic, O., Peila-Shuster, J. J., Demirtas-Zorbaz, S., & Kizildag, S. (2020). Career Decision-Making Self-Efficacy of Young Adolescent Students in Turkey. *International Journal of School & Educational Psychology*. http://dx.doi.org/10.1080/21683603.2018.1552220
- Ulas-Kiliç, Ö., & Peila-Shuster, J. J. (2023). A Test of the Career Construction Theory Model of Adaptation with Turkish Final Year Undergraduate Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453221129275
- Ulivieri, S. (2015). Educazione, Formazione, Orientamento alla carriera o Consulenza Education, Training and Career Guidance or Counselling. *Florence Research (University of Florence)*. http://hdl.handle.net/2158/1010200
- Valach, L., & Young, R. A. (2017). Action: A Bridge between Vocational and Mental Health Counselling. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2017.1370628
- Valencia Bolaños, M. (2016). Intersubjetividad orientativa nueva ética en que la acción individual y el compromiso personal no estén desvinculados de los intereses colectivos. *revistapuce*. https://doi.org/10.26807/revpuce.v0i102.6
- Valentino, G. (2025). Guidance pedagogists, narration and metacognitive teaching: strategies for preventing school dropout. *Form re - Open Journal per la formazione in rete*. https://doi.org/10.36253/form-17546
- Vera, G. D., & Jiménez, D. (2015). Educating Counseling and Guidance Professionals from a Pedagogy Perspective: Experiences from a Latin American Undergraduate Academic Program. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9310-x
- Verduci, C., Balconi, R., Angelini, C., & Ledonne, G. (2026). Le attitudini dei giovani ad intraprendere il Corso di Laurea in Infermieristica: un’indagine qualitativa. *Dissertation Nursing*. https://doi.org/10.54103/dn/24014
- Vignarelli, S. C. (2026). Nell’Universita un’esperienza di orientamento per pensare futuri possibili con studenti delle scuole superiori. *Archivio Istituzionale della Ricerca (Universita Degli Studi Di Milano)*. https://hdl.handle.net/2434/1240535
- Vos, A. D., Heijden, B. V. D., & Akkermans, J. (2018). Sustainable careers: Towards a conceptual model. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2018.06.011
- Vos, A. D., Jacobs, S., & Verbruggen, M. (2021). Career transitions and employability. *Journal of Vocational Behavior*. https://doi.org/10.1016/j.jvb.2020.103475
- Wang, D., & Liu, X. (2025). Enhancing Career Adaptability among High School Students: A Systematic Program Approach. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2583362
- Wang, F., Jia, J., & Fang, X. (2026). Family Capital, Career-Related Parental Behaviors, and Career Adaptability among Chinese Adolescents: A Three-Wave Longitudinal Study. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251384306
- Wang, K., Li, L., Li, J., Chen, H., He, B., & Li, L. (2022). An Exploration of Students&apos; Attitudes toward Employment Services in Private Schools: The Case of the Sanya Institute of Technology. *SAGE Open*. http://dx.doi.org/10.1177/21582440221109590
- Wang, X., Wang, H., & WenYa, L. (2023). Improving the Quality of Career Decision-Making of Students in Chinese Higher Vocational Colleges. *SAGE Open*. http://dx.doi.org/10.1177/21582440231180105
- Ward, R., Crick, T., Davenport, J. H., Hanna, P. R., Hayes, A., Irons, A., Miller, K., Moller, F., Prickett, T., & Walters, J. (2023). Using Skills Profiling to Enable Badges and Micro-Credentials to be Incorporated into Higher Education Courses. *Journal of Interactive Media in Education*. https://doi.org/10.5334/jime.807
- Wehmeyer, M. L., Nota, L., Soresi, S., Shogren, K. A., Morningstar, M. E., Ferrari, L., Sgaramella, T. M., & DiMaggio, I. (2019). A Crisis in Career Development: Life Designing and Implications for Transition. *Career Development and Transition for Exceptional Individuals*. http://dx.doi.org/10.1177/2165143417750092
- Weinsz, M. M. (2020). Building a Future Career Autobiography: A Mixed Methods Study of the Career Construction and Exploration Processes of NCAA Division I Student-Athletes. *ProQuest LLC*. https://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28154693
- Wen, Y., Wang, C., Xie, Z., Wen, F., & Zuo, B. (2026). Parental Career-Related Behavior Transitions and Career Adaptability among Chinese Secondary Vocational Students: School Interpersonal Support as a Mediator. *School Psychology International*. http://dx.doi.org/10.1177/01430343261446897
- Wetstone, H., & Rice, K. G. (2023). Enhancing Career Adaptability among University Students: An Intervention Study. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231187910
- Wichgers, I. J. M., Dijks, M. A., Korpershoek, H., Warrens, M. J., & Bosker, R. J. (2025). Students' Experiences with and Perceptions of Career Guidance in Dutch Secondary Education. *High School Journal*. https://doi.org/10.1353/hsj.2025.a987576
- Winga, M. A. (2021). Career Aspirations and Decision Making Self Efficacy: Secondary School Students&apos; Assessment Based on KCSE Exams in Kenya. *Educational Research and Reviews*. https://eric.ed.gov/?id=EJ1296947
- Wong, L. P. W., Yuen, M., & Chen, G. (2022). Career Guidance and Counselling: The Nature and Types of Career-Related Teacher Social Support in Hong Kong Secondary Schools. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2040005
- Wong, S. (2021). Life Themes of a Slash Worker in Hong Kong Identified through a Career Construction Interview. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1921697
- Xing, X., & Rojewski, J. W. (2018). Family Influences on Career Decision-Making Self-Efficacy of Chinese Secondary Vocational Students. *New Waves-Educational Research and Development Journal*. https://eric.ed.gov/?id=EJ1211290
- Yang, L., & Wong, L. P. W. (2020). Career and Life Planning Education: Extending the Self-Concept Theory and Its Multidimensional Model to Assess Career-Related Self-Concept of Students with Diverse Abilities. *ECNU Review of Education*. http://dx.doi.org/10.1177/2096531120930956
- Yang, P. (2019). A Life Journal into the Future: Development of a Storytelling Approach for Establishing Career Identity and Agency in Career Counselling. *Innovations in Education and Teaching International*. http://dx.doi.org/10.1080/14703297.2018.1511445
- Yang, S., & Chang, Y. (2025). The Effects of Presence Meaning and Search Meaning on College Students&apos; Career Adaptability. *Educational Research and Reviews*. https://eric.ed.gov/?id=EJ1471249
- Yuan, X., Yu, L., & Wu, H. (2021). Awareness of Sustainable Development Goals among Students from a Chinese Senior High School. *Education Sciences*. https://doi.org/10.3390/educsci11090458
- Yuen, M., & Chan, R. T. H. (2024). The Influence of Social Connectedness and Meaning in Life on Career Adaptability and Career Self-Efficacy in Students with Special Educational Needs. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09562-y
- Yuen, M., Yau, F. S. Y., Tsui, J. Y. C., Shao, S. S. Y., Tsang, J. C. T., & Lee, B. S. F. (2019). Career Education and Vocational Training in Hong Kong: Implications for School-Based Career Counselling. *International Journal for the Advancement of Counselling*. http://dx.doi.org/10.1007/s10447-018-9361-z
- Zambelli, C., Marcionetti, J., & Rossier, J. (2023). Representations of Decent Work and Its Antecedents among Vocational Guidance and Career Counselling Specialists. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2124401
- Zanazzi, S. (2017). È arrivato il momento di imparare? Esperienze e narrazioni di lavoratori low skilled[Is it just time for learning? Experiences and narratives from low skilled workers]. *IRIS Research product catalog (Sapienza University of Rome)*. https://doi.org/10.19241/lll.v13i30.77
- Zeng, Q., He, Y., Quan, J., Yang, Y., Li, J., & Chen, P. (2026). Career Maturity and Career Adaptability among Vocational High School Students: A Moderated Mediation Model of Future Time Perspective and Future Work Self. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09708-0
- Zhang, C., Zhou, J., Dik, B. J., & You, X. (2021). Reciprocal Relation between Authenticity and Career Decision Self-Efficacy: A Longitudinal Study. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845319884641
- Zhang, L., Li, M., & Fan, W. (2025). Thinking Styles and Career Adaptability: The Moderating Role of Perceived Career Support. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09670-x
- Zhang, Y. C., Zhou, N., Cao, H., Liang, Y., Yu, S., Li, J., Deng, L., Sun, R., Wu, Q., Li, P., Xiong, Q., Nie, R., & Fang, X. (2019). Career-Specific Parenting Practices and Career Decision-Making Self-Efficacy Among Chinese Adolescents: The Interactive Effects of Parenting Practices and the Mediating Role of Autonomy. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2019.00363
- Zhang, Z., Yu, X., & Liu, X. (2022). Do I decide my career? Linking career stress, career exploration, and future work self to career planning or indecision. *Frontiers in Psychology*. https://doi.org/10.3389/fpsyg.2022.997984
- Zhou, D., Zhou, H., & Jiang, M. (2025). The Impact of College Students&apos; Learning Engagement on Employability: The Mediating Role of Career Decision-Making Self-Efficacy. *Chinese Education & Society*. http://dx.doi.org/10.1080/10611932.2025.2465524
- Zhou, Z., & Wang, H. (2025). The Influence of University Students&apos; Perceived Teacher Support on Career Decision-Making Self-Efficacy: The Moderating Role of Proactive Personality. *Journal of Pedagogical Research*. https://eric.ed.gov/?id=EJ1489468
- Zhu, J., Lu, Y., Zhao, Y., Zhang, H., & Ran, F. (2023). International Students&apos; Career Construction from Hospitality Internship: A Qualitative Approach. *SAGE Open*. http://dx.doi.org/10.1177/21582440231216164
- Zinn, B., Raisch, K. P., & Reimann, J. (2019). Analysing training needs of TVET teachers in South Africa: An empirical study. *International Journal for Research in Vocational Education and Training*. https://doi.org/10.13152/ijrvet.6.2.4
- Zou, R., Zeb, S., Nisar, F., Yasmin, F., Poulová, P., & Haider, S. A. (2022). The Impact of Emotional Intelligence on Career Decision-Making Difficulties and Generalized Self-Efficacy Among University Students in China. *Psychology Research and Behavior Management*. https://doi.org/10.2147/prbm.s358742
- Özalp, E., Özen, H., & Turan, S. (2025). Establishing the Connection between Teacher Leadership and Students&apos; Self-Efficacy: Investigating the Mediating Roles of Students&apos; Career Adaptability. *Educational Planning*. https://eric.ed.gov/?id=EJ1466572

## Copertura

### Pertinenti per motore

| Motore | N | % |
|---|---|---|
| eric | 228 | 57.9% |
| openalex | 155 | 39.3% |
| crossref | 11 | 2.8% |

### Autori più presenti tra i pertinenti (primi 25)

| Autore | Articoli |
|---|---|
| Wang, M. | 15 |
| Maree, J. G. | 15 |
| Li, W. | 9 |
| Chen, G. | 9 |
| Zhang, L. | 8 |
| Rossier, J. | 7 |
| Lee, H. | 7 |
| Nota, L. | 6 |
| Soresi, S. | 6 |
| Yang, L. | 6 |
| Hooley, T. | 5 |
| Kuijpers, M. | 5 |
| Re, L. D. | 4 |
| Rochat, S. | 4 |
| Zhou, N. | 4 |
| Xu, D. | 4 |
| Ginevra, M. C. | 4 |
| Peila-Shuster, J. J. | 4 |
| Gobbo, G. D. | 3 |
| carlo, D. | 3 |
| Heijden, B. V. D. | 3 |
| Akkermans, J. | 3 |
| Jackson, D. | 3 |
| Yu, L. | 3 |
| Wu, H. | 3 |

### Trend temporale dei pertinenti

| Anno | N |  |
|---|---|---|
| 2010 | 2 | █ |
| 2012 | 3 | ██ |
| 2013 | 1 | █ |
| 2014 | 2 | █ |
| 2015 | 13 | ████████ |
| 2016 | 23 | █████████████ |
| 2017 | 31 | ██████████████████ |
| 2018 | 34 | ████████████████████ |
| 2019 | 39 | ██████████████████████ |
| 2020 | 39 | ██████████████████████ |
| 2021 | 40 | ███████████████████████ |
| 2022 | 42 | ████████████████████████ |
| 2023 | 27 | ████████████████ |
| 2024 | 25 | ██████████████ |
| 2025 | 52 | ██████████████████████████████ |
| 2026 | 21 | ████████████ |

## Articoli sul contesto italiano (relevance >= 3)

Selezione: motore `sbn` oppure marcatori del contesto italiano (Italia, scuola secondaria, PCTO, DM 328, MIUR, alternanza scuola-lavoro…) in titolo, abstract, rivista o query. Totale: **41**.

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
| 2023 | 3 |
| 2024 | 5 |
| 2025 | 9 |
| 2026 | 4 |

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
- La Rocca, C., & Margottini, M. (2023). Il Quaderno per riflettere sul Senso della Vita. Orientamento e valori nel progetto di vita di giovani con background migratorio. *EDUCATIONAL REFLECTIVE PRACTICES*. https://doi.org/10.3280/erp1-2023oa15881 <sub>[relevance 5/5]</sub>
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
- Verduci, C., Balconi, R., Angelini, C., & Ledonne, G. (2026). Le attitudini dei giovani ad intraprendere il Corso di Laurea in Infermieristica: un’indagine qualitativa. *Dissertation Nursing*. https://doi.org/10.54103/dn/24014 <sub>[relevance 3/5]</sub>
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
| `results_tutte_le_ricerche_complete.csv` | dataset analizzato in questo rapporto |
| `report_generale_orientamento_completo.md` | questo rapporto |

