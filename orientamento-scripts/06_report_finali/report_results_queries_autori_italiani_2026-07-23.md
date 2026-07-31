# Rapporto ricerca bibliografica

**Generato**: 23/07/2026 14:40  
**Dataset**: `results_queries_autori_italiani.checked.categorized.csv`  
**Articoli totali**: 250  

## In sintesi

Su **250** record raccolti (16 doppioni), **230** risultano pertinenti all'orientamento (relevance ≥ 3), di cui **226** molto pertinenti (≥ 4). Gli articoli riferiti al **contesto italiano** sono **0**.  
Provenienza dei pertinenti: eric 230.  
Temi dominanti: Competenze-trasversali (117), Orientamento-scolastico (108), Orientamento-universitario (64), Transizione-lavoro (62).  
Autori più presenti: Maree, J. G. (15), Wang, J. (12), Chen, G. (9), Yang, L. (6), Li, T. (6).  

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
| eric | 250 | 100.0% |

### Query più produttive (prime 25)

| Query | N |
|---|---|
| career guidance secondary school | 50 |
| career adaptability students | 50 |
| vocational guidance counseling | 50 |
| career decision self-efficacy | 50 |
| life design career construction | 50 |

### Copertura dei metadati

| Campo | Presente | % |
|---|---|---|
| DOI | 250 | 100.0% |
| PDF open access | 16 | 6.4% |
| Abstract | 250 | 100.0% |

### Distribuzione per anno

| Anno | N |
|---|---|
| 2015 | 8 |
| 2016 | 11 |
| 2017 | 14 |
| 2018 | 17 |
| 2019 | 26 |
| 2020 | 28 |
| 2021 | 27 |
| 2022 | 39 |
| 2023 | 17 |
| 2024 | 17 |
| 2025 | 33 |
| 2026 | 13 |

### Tipologia di pubblicazione

| Tipo | N | % |
|---|---|---|
| Journal Articles | 236 | 94.4% |
| Dissertations/Theses - Doctoral Dissertations | 6 | 2.4% |
| Reports - Research | 2 | 0.8% |
| Reports - Evaluative | 2 | 0.8% |
| Speeches/Meeting Papers | 2 | 0.8% |
| Reports - Descriptive | 1 | 0.4% |
| Books | 1 | 0.4% |

## Fase 2 — Controllo AI

### Pertinenza (1 = non pertinente, 5 = molto pertinente)

| Relevance | N | % |
|---|---|---|
| 2 | 4 | 1.6% |
| 3 | 4 | 1.6% |
| 4 | 31 | 12.4% |
| 5 | 211 | 84.4% |

Pertinenti (>= 3): **246** (98.4%)  

### Doppioni: 16 (6.4%)

Rilevati per DOI identico o titolo simile (soglia 0.82). I doppioni ereditano la valutazione dell'articolo originale e non vengono rivalutati.

<details><summary>Elenco completo dei doppioni</summary>

| Riga | Duplicato di | Titolo |
|---|---|---|
| 101 | 0 | Counselling Services and Career Choice among Senior Secondary School Students in… |
| 113 | 2 | Career Self-Concept of Students and School-Based Career Guidance and Counseling.… |
| 119 | 24 | The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Voca… |
| 125 | 85 | Efficacy of Online Group Counseling Based on My Career Story (MCS) Approach on C… |
| 132 | 29 | Career Education and Vocational Training in Hong Kong: Implications for School-B… |
| 135 | 8 | Career Guidance Application: A Digital Approach to Career Planning for Secondary… |
| 141 | 9 | Career Counsellors' Perspectives on Educational Mobility in Denmark |
| 151 | 56 | How Protean Career Orientation Affects Career Decidedness: The Mediating Role of… |
| 163 | 87 | Career Maturity and Career Decision-Making Self-Efficacy as Predictors of Career… |
| 181 | 139 | Students&apos; Career Decision-Making during Online Learning: The Mediating Role… |
| 217 | 140 | Construction and Initial Validation of the Scale &quot;Goals for Future Design o… |
| 219 | 137 | The Vocational ID -- Connecting Life Design Counselling and Personality Systems … |
| 222 | 88 | Examining the Career Construction Model of Adaptation among Filipino Senior High… |
| 227 | 134 | The Effects of a 13-Week Career Development Programme on Career-Adapting Thought… |
| 231 | 55 | Career Decision-Making Difficulties and Life Satisfaction: The Role of Career-Re… |
| 243 | 76 | Secondary Students&apos; Academic Engagement through Career Construction: The Ro… |

</details>

### Record mal formati: 2 articoli (0.8%)

Nessun record viene eliminato: i problemi sono segnalati nella colonna `issues` così che ogni esclusione a valle sia una scelta esplicita e documentata.

| Problema | N | % |
|---|---|---|
| autori mancanti | 2 | 0.8% |

<details><summary>autori mancanti (2)</summary>

| Riga | Motore | Titolo | DOI |
|---|---|---|---|
| 26 | eric | Career Readiness in the Pandemic: Insights from New Internat… | https://doi.org/10.1787/8b1215dc-en |
| 45 | eric | How Well Prepared Are Upper Secondary Students to Succeed in… | https://doi.org/10.1787/8c3608e1-en |

</details>

## Fase 3 — Categorizzazione

Articoli classificati: **234** (selezione: relevance >= 2, doppioni esclusi)  

### Metodologia

| Codice | Categoria | Descrizione | N | % |
|---|---|---|---|---|
| M2 | Quantitativo | Questionari, survey, analisi statistiche | 115 | 49.1% |
| M1 | Qualitativo | Interviste, focus group, osservazione | 53 | 22.6% |
| M6 | Case-study | Studio di caso singolo o multiplo | 38 | 16.2% |
| M7 | Sperimentale | RCT, quasi-esperimenti, pre-post | 24 | 10.3% |
| M5 | Teorico-concettuale | Articoli teorici, framework, modelli | 19 | 8.1% |
| M3 | Mixed-methods | Combinazione qualitativo e quantitativo | 13 | 5.6% |
| M4 | Review | Literature review, systematic review, meta-analisi | 11 | 4.7% |
| M8 | Analisi-documentale | Analisi di policy, curricoli, documenti | 9 | 3.8% |

### Temi

| Codice | Categoria | Descrizione | N | % |
|---|---|---|---|---|
| T3 | Competenze-trasversali | Soft skills, 21st century skills | 119 | 50.9% |
| T1 | Orientamento-scolastico | Career guidance nella scuola secondaria | 108 | 46.2% |
| T2 | Orientamento-universitario | Scelta e transizione universitaria | 64 | 27.4% |
| T5 | Transizione-lavoro | School-to-work, employability | 63 | 26.9% |
| T11 | Career-assessment | Strumenti di valutazione career-related | 46 | 19.7% |
| T7 | Green-jobs | Green skills, carriere sostenibili | 22 | 9.4% |
| T9 | Inclusione | BES, DSA, disabilità, equità | 13 | 5.6% |
| T12 | Altro | Non classificabile nelle categorie sopra | 12 | 5.1% |
| T4 | Formazione-docenti | Teacher training per orientamento | 11 | 4.7% |
| T10 | Policy-normativa | Riforme, linee guida, DM 328 | 8 | 3.4% |
| T8 | Dropout | Prevenzione abbandono scolastico | 5 | 2.1% |
| T6 | IA-orientamento | AI, chatbot, recommender per orientamento | 3 | 1.3% |

> I codici (M*, T*) sono assegnati dalla fase di discovery e valgono solo all'interno di questo dataset. Definizioni complete in `results_queries_autori_italiani.checked.categorized.categories.json`.

## Classifiche degli articoli pertinenti (relevance >= 3)

Articoli pertinenti al netto dei doppioni: **230**

### Per pertinenza (primi 25)

1. Bassey, O. J., & Edet, J. I. (2018). Counselling Services and Career Choice among Senior Secondary School Students in Uyo Education Zone in Akwa Ibom State. *Journal on School Educational Technology*. https://eric.ed.gov/?id=EJ1198757  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico</sub>
2. Wichgers, I. J. M., Dijks, M. A., Korpershoek, H., Warrens, M. J., & Bosker, R. J. (2025). Students' Experiences with and Perceptions of Career Guidance in Dutch Secondary Education. *High School Journal*. https://doi.org/10.1353/hsj.2025.a987576  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo, Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
3. Otwine, A., Matagi, L., & Baguma, P. (2025). Career Self-Concept of Students and School-Based Career Guidance and Counseling. A Case Study of Secondary Schools in Ankole Sub-Region Southwestern Uganda. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2422629  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo, Case-study · temi: Orientamento-scolastico, Transizione-lavoro</sub>
4. Dodd, V., Hanson, J., & Hooley, T. (2022). Increasing Students&apos; Career Readiness through Career Guidance: Measuring the Impact with a Validated Measure. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1937515  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
5. Rice, S., & Hooley, T. (2024). How Can and Should Secondary School Teachers Be Involved in Building Students&apos; Career Knowledge and Skills? A Delphi Study of the Expert Community. *Journal of Education and Work*. http://dx.doi.org/10.1080/13639080.2025.2456849  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Competenze-trasversali, Formazione-docenti</sub>
6. John, I. E., Udofia, N., Udoh, N. A., & Anagbogu, M. A. (2016). Development of e-Career Guidance Programme for Secondary Schools in Akwa Ibom State. *Educational Media International*. http://dx.doi.org/10.1080/09523987.2016.1254886  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Sperimentale, Case-study · temi: Orientamento-scolastico, IA-orientamento</sub>
7. Kamm, C., Gebhardt, A., Gonon, P., Brühwiler, C., & Dernbach-Stolz, S. (2020). Learners&apos; Perceptions of a Career Guidance Curriculum in Different School-Based Support Systems in Switzerland. *Journal of Vocational Education and Training*. http://dx.doi.org/10.1080/13636820.2019.1610474  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Mixed-methods · temi: Orientamento-scolastico, Transizione-lavoro</sub>
8. Asrowi, Hanif, M., & Setiawan, B. (2021). Career Development: The Role of Career Counsellor towards Job Counselling. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1282173  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
9. Shiba, S. D., Xavier, R. S., Sneha, J. S., & Shobana, G. (2022). Career Guidance Application: A Digital Approach to Career Planning for Secondary Level Students. *Journal on School Educational Technology*. https://imanagerpublications.com/article/19253/  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Case-study · temi: Orientamento-scolastico, Dropout</sub>
10. Olsen, A., & Thomsen, R. (2026). Career Counsellors' Perspectives on Educational Mobility in Denmark. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09706-2  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Orientamento-scolastico, Inclusione</sub>
11. Yang, L., & Wong, L. P. W. (2020). Career and Life Planning Education: Extending the Self-Concept Theory and Its Multidimensional Model to Assess Career-Related Self-Concept of Students with Diverse Abilities. *ECNU Review of Education*. http://dx.doi.org/10.1177/2096531120930956  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review, Teorico-concettuale · temi: Orientamento-scolastico, Inclusione</sub>
12. Roziqi, M. (2025). Career Guidance and Counseling Strategy Based on Nusantara Culture for the Implementation of the Independent Curriculum in High School: A Narrative Review. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23415  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review · temi: Orientamento-scolastico, Inclusione</sub>
13. Robertson, P. J., Meldrum, S., & Earnshaw, H. (2025). Careers Work in Scottish State Secondary Schools: The Guidance Teacher as Pastoral Firefighter. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2463444  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Orientamento-scolastico, Formazione-docenti, Policy-normativa</sub>
14. Bakke, I. B. (2023). Career and Cultural Context: Collective Individualism, Egalitarianism and Work-Centrality in the Career Thinking of Norwegian Teenagers. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1872767  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
15. Segbenya, M., Dankyi, L. A., Dankyi, J. K., Agyei, P. M., & Minadzi, V. M. (2023). Sixty-Six Years of a Guidance Service Delivery in Ghana: Analysis of Stakeholders&apos; Attitudes and Perceived Relevance on Career Success. *Cogent Education*. http://dx.doi.org/10.1080/2331186X.2023.2188805  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Transizione-lavoro</sub>
16. Carson, R. D., & Reed, P. A. (2015). Pre-College Career Guidance on Student Persistence and Performance at a Small Private University. *Career and Technical Education Research*. https://doi.org/10.5328/cter40.2.99  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Mixed-methods · temi: Orientamento-scolastico, Orientamento-universitario</sub>
17. Draaisma, A., Meijers, F., & Kuijpers, M. (2018). Process Description of a Dialogue-Focused Intervention to Improve Career Guidance Policy in Three Schools. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416217744217  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo, Case-study, Analisi-documentale · temi: Orientamento-scolastico, Formazione-docenti, Policy-normativa</sub>
18. Mudulia, M. A., Ayiro, L. P., & Kipsoi, E. (2017). Relationship between Forms of Career Guidance, Academic Performance and Subsequent Career Choice of High School Girls: A Case of Vihiga County, Kenya. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1143834  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Mixed-methods · temi: Orientamento-scolastico, Transizione-lavoro</sub>
19. Butabayeva, L. A., Ismagulova, S. K., Nogaibayeva, G. A., Nurlanbekovna, U. A., & Zhussip, A. K. (2024). Providing an Inclusive Career Guidance for Students with Special Educational Needs in Kazakhstani Schools. *Novitas-ROYAL (Research on Youth and Language)*. https://eric.ed.gov/?id=EJ1422250  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo, Analisi-documentale · temi: Inclusione, Orientamento-scolastico</sub>
20. Nightingale, M., Iakovidou, E., & Janta, B. (2020). Career Guidance in Schools: Research with Schools and Providers of Career Guidance Services in Cambridgeshire and Peterborough. Research Report. RR-4491-CA. *RAND Europe*. https://doi.org/10.7249/RR4491  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo, Qualitativo · temi: Orientamento-scolastico, Transizione-lavoro</sub>
21. Kuijpers, M. (2019). Career Guidance in Collaboration between Schools and Work Organisations. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1548007  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo, Review, Case-study · temi: Orientamento-scolastico, Transizione-lavoro</sub>
22. Abubakar, I. A. (2019). Career Guidance Services in Public Senior Secondary Schools in Kano, Nigeria. *Asian Journal of University Education*. https://eric.ed.gov/?id=EJ1238726  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Transizione-lavoro</sub>
23. Oomen, A. (2021). Involving Students, Parents and Community in Career Development Services in Secondary Schools. *Journal for Specialists in Group Work*. http://dx.doi.org/10.1080/01933922.2020.1856251  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
24. Suryadi, B., Sawitri, D. R., Hayat, B., & Putra, M. D. K. (2020). The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1249063  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Career-assessment</sub>
25. Agasisti, T., Pastor, J. M., Soler, Á., & Vicente, I. (2025). Career Guidance to Lessen Inequalities in Education: Internal Evidence from OECD-PISA 2018 Data. *Education Economics*. http://dx.doi.org/10.1080/09645292.2024.2343069  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Dropout</sub>

### Per citazioni ricevute (primi 25)

1. Bassey, O. J., & Edet, J. I. (2018). Counselling Services and Career Choice among Senior Secondary School Students in Uyo Education Zone in Akwa Ibom State. *Journal on School Educational Technology*. https://eric.ed.gov/?id=EJ1198757  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico</sub>
2. Wichgers, I. J. M., Dijks, M. A., Korpershoek, H., Warrens, M. J., & Bosker, R. J. (2025). Students' Experiences with and Perceptions of Career Guidance in Dutch Secondary Education. *High School Journal*. https://doi.org/10.1353/hsj.2025.a987576  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo, Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
3. Otwine, A., Matagi, L., & Baguma, P. (2025). Career Self-Concept of Students and School-Based Career Guidance and Counseling. A Case Study of Secondary Schools in Ankole Sub-Region Southwestern Uganda. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2422629  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo, Case-study · temi: Orientamento-scolastico, Transizione-lavoro</sub>
4. Dodd, V., Hanson, J., & Hooley, T. (2022). Increasing Students&apos; Career Readiness through Career Guidance: Measuring the Impact with a Validated Measure. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1937515  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
5. Rice, S., & Hooley, T. (2024). How Can and Should Secondary School Teachers Be Involved in Building Students&apos; Career Knowledge and Skills? A Delphi Study of the Expert Community. *Journal of Education and Work*. http://dx.doi.org/10.1080/13639080.2025.2456849  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Competenze-trasversali, Formazione-docenti</sub>
6. John, I. E., Udofia, N., Udoh, N. A., & Anagbogu, M. A. (2016). Development of e-Career Guidance Programme for Secondary Schools in Akwa Ibom State. *Educational Media International*. http://dx.doi.org/10.1080/09523987.2016.1254886  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Sperimentale, Case-study · temi: Orientamento-scolastico, IA-orientamento</sub>
7. Kamm, C., Gebhardt, A., Gonon, P., Brühwiler, C., & Dernbach-Stolz, S. (2020). Learners&apos; Perceptions of a Career Guidance Curriculum in Different School-Based Support Systems in Switzerland. *Journal of Vocational Education and Training*. http://dx.doi.org/10.1080/13636820.2019.1610474  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Mixed-methods · temi: Orientamento-scolastico, Transizione-lavoro</sub>
8. Asrowi, Hanif, M., & Setiawan, B. (2021). Career Development: The Role of Career Counsellor towards Job Counselling. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1282173  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
9. Shiba, S. D., Xavier, R. S., Sneha, J. S., & Shobana, G. (2022). Career Guidance Application: A Digital Approach to Career Planning for Secondary Level Students. *Journal on School Educational Technology*. https://imanagerpublications.com/article/19253/  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Case-study · temi: Orientamento-scolastico, Dropout</sub>
10. Olsen, A., & Thomsen, R. (2026). Career Counsellors' Perspectives on Educational Mobility in Denmark. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09706-2  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Orientamento-scolastico, Inclusione</sub>
11. Yang, L., & Wong, L. P. W. (2020). Career and Life Planning Education: Extending the Self-Concept Theory and Its Multidimensional Model to Assess Career-Related Self-Concept of Students with Diverse Abilities. *ECNU Review of Education*. http://dx.doi.org/10.1177/2096531120930956  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review, Teorico-concettuale · temi: Orientamento-scolastico, Inclusione</sub>
12. Roziqi, M. (2025). Career Guidance and Counseling Strategy Based on Nusantara Culture for the Implementation of the Independent Curriculum in High School: A Narrative Review. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23415  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review · temi: Orientamento-scolastico, Inclusione</sub>
13. Robertson, P. J., Meldrum, S., & Earnshaw, H. (2025). Careers Work in Scottish State Secondary Schools: The Guidance Teacher as Pastoral Firefighter. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2463444  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Orientamento-scolastico, Formazione-docenti, Policy-normativa</sub>
14. Bakke, I. B. (2023). Career and Cultural Context: Collective Individualism, Egalitarianism and Work-Centrality in the Career Thinking of Norwegian Teenagers. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1872767  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
15. Segbenya, M., Dankyi, L. A., Dankyi, J. K., Agyei, P. M., & Minadzi, V. M. (2023). Sixty-Six Years of a Guidance Service Delivery in Ghana: Analysis of Stakeholders&apos; Attitudes and Perceived Relevance on Career Success. *Cogent Education*. http://dx.doi.org/10.1080/2331186X.2023.2188805  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Transizione-lavoro</sub>
16. Carson, R. D., & Reed, P. A. (2015). Pre-College Career Guidance on Student Persistence and Performance at a Small Private University. *Career and Technical Education Research*. https://doi.org/10.5328/cter40.2.99  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Mixed-methods · temi: Orientamento-scolastico, Orientamento-universitario</sub>
17. Draaisma, A., Meijers, F., & Kuijpers, M. (2018). Process Description of a Dialogue-Focused Intervention to Improve Career Guidance Policy in Three Schools. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416217744217  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo, Case-study, Analisi-documentale · temi: Orientamento-scolastico, Formazione-docenti, Policy-normativa</sub>
18. Mudulia, M. A., Ayiro, L. P., & Kipsoi, E. (2017). Relationship between Forms of Career Guidance, Academic Performance and Subsequent Career Choice of High School Girls: A Case of Vihiga County, Kenya. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1143834  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Mixed-methods · temi: Orientamento-scolastico, Transizione-lavoro</sub>
19. Butabayeva, L. A., Ismagulova, S. K., Nogaibayeva, G. A., Nurlanbekovna, U. A., & Zhussip, A. K. (2024). Providing an Inclusive Career Guidance for Students with Special Educational Needs in Kazakhstani Schools. *Novitas-ROYAL (Research on Youth and Language)*. https://eric.ed.gov/?id=EJ1422250  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo, Analisi-documentale · temi: Inclusione, Orientamento-scolastico</sub>
20. Nightingale, M., Iakovidou, E., & Janta, B. (2020). Career Guidance in Schools: Research with Schools and Providers of Career Guidance Services in Cambridgeshire and Peterborough. Research Report. RR-4491-CA. *RAND Europe*. https://doi.org/10.7249/RR4491  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo, Qualitativo · temi: Orientamento-scolastico, Transizione-lavoro</sub>
21. Kuijpers, M. (2019). Career Guidance in Collaboration between Schools and Work Organisations. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1548007  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo, Review, Case-study · temi: Orientamento-scolastico, Transizione-lavoro</sub>
22. Abubakar, I. A. (2019). Career Guidance Services in Public Senior Secondary Schools in Kano, Nigeria. *Asian Journal of University Education*. https://eric.ed.gov/?id=EJ1238726  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Transizione-lavoro</sub>
23. Oomen, A. (2021). Involving Students, Parents and Community in Career Development Services in Secondary Schools. *Journal for Specialists in Group Work*. http://dx.doi.org/10.1080/01933922.2020.1856251  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
24. Suryadi, B., Sawitri, D. R., Hayat, B., & Putra, M. D. K. (2020). The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1249063  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Career-assessment</sub>
25. Agasisti, T., Pastor, J. M., Soler, Á., & Vicente, I. (2025). Career Guidance to Lessen Inequalities in Education: Internal Evidence from OECD-PISA 2018 Data. *Education Economics*. http://dx.doi.org/10.1080/09645292.2024.2343069  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Dropout</sub>

### Più recenti (primi 25)

1. Olsen, A., & Thomsen, R. (2026). Career Counsellors' Perspectives on Educational Mobility in Denmark. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09706-2  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Orientamento-scolastico, Inclusione</sub>
2. Karimi, S., Esmaeili, M., & Farani, A. Y. (2026). How Protean Career Orientation Affects Career Decidedness: The Mediating Role of Career Adaptability and Career Decision Self-Efficacy. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09702-6  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-universitario, Competenze-trasversali</sub>
3. Zeng, Q., He, Y., Quan, J., Yang, Y., Li, J., & Chen, P. (2026). Career Maturity and Career Adaptability among Vocational High School Students: A Moderated Mediation Model of Future Time Perspective and Future Work Self. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09708-0  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
4. Wen, Y., Wang, C., Xie, Z., Wen, F., & Zuo, B. (2026). Parental Career-Related Behavior Transitions and Career Adaptability among Chinese Secondary Vocational Students: School Interpersonal Support as a Mediator. *School Psychology International*. http://dx.doi.org/10.1177/01430343261446897  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Competenze-trasversali, Transizione-lavoro</sub>
5. Kara, A. (2026). A Test of the Career Construction Model of Adaptation in a Sample of Turkish Undergraduate Students: A Two-Wave Longitudinal Mediation Study. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09696-1  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Competenze-trasversali, Career-assessment</sub>
6. Wang, F., Jia, J., & Fang, X. (2026). Family Capital, Career-Related Parental Behaviors, and Career Adaptability among Chinese Adolescents: A Three-Wave Longitudinal Study. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251384306  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
7. Sh&#x00E9, & Rochat, K. (2026). "Green Guidance": Which Interventions for Which Problems?. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09703-5  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Teorico-concettuale · temi: Green-jobs, Orientamento-scolastico</sub>
8. Pace, U., Viscuso, E., Buzzai, C., Bellomia, O., Al&#x00F9, A., Cibella, S., & Passanisi, A. (2026). The Complex Role Played by Creativity and Competitive Attitude on Career Self-Efficacy among Adolescents. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2595482  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Competenze-trasversali, Orientamento-scolastico</sub>
9. Maree, J. G. (2026). Integrative Career Construction Counselling with Seriously Disadvantaged, Unemployed Black Youths: Semi-Longitudinal, Exploratory Research. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2606373  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Mixed-methods, Case-study · temi: Transizione-lavoro, Altro</sub>
10. [Autore non disponibile] (2026). How Well Prepared Are Upper Secondary Students to Succeed in Tertiary Education? Education Indicators in Focus. No. 92. *OECD Publishing*. https://doi.org/10.1787/8c3608e1-en  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Review · temi: Orientamento-scolastico, Orientamento-universitario, Dropout</sub>
11. Giacomo, A., Ilaria, B., & Caterina, F. (2026). Parental Interference in Adolescents' Choices and Depressive Symptoms: The Role of Self-Efficacy, School Anxiety, Engagement, and Burnout in a Structural Equation Model. *European Journal of Psychology of Education*. http://dx.doi.org/10.1007/s10212-025-01060-3  
  <sub>relevance 4/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
12. Wichgers, I. J. M., Dijks, M. A., Korpershoek, H., Warrens, M. J., & Bosker, R. J. (2025). Students' Experiences with and Perceptions of Career Guidance in Dutch Secondary Education. *High School Journal*. https://doi.org/10.1353/hsj.2025.a987576  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo, Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
13. Otwine, A., Matagi, L., & Baguma, P. (2025). Career Self-Concept of Students and School-Based Career Guidance and Counseling. A Case Study of Secondary Schools in Ankole Sub-Region Southwestern Uganda. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2422629  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo, Case-study · temi: Orientamento-scolastico, Transizione-lavoro</sub>
14. Roziqi, M. (2025). Career Guidance and Counseling Strategy Based on Nusantara Culture for the Implementation of the Independent Curriculum in High School: A Narrative Review. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23415  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Review · temi: Orientamento-scolastico, Inclusione</sub>
15. Robertson, P. J., Meldrum, S., & Earnshaw, H. (2025). Careers Work in Scottish State Secondary Schools: The Guidance Teacher as Pastoral Firefighter. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2463444  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Qualitativo · temi: Orientamento-scolastico, Formazione-docenti, Policy-normativa</sub>
16. Agasisti, T., Pastor, J. M., Soler, Á., & Vicente, I. (2025). Career Guidance to Lessen Inequalities in Education: Internal Evidence from OECD-PISA 2018 Data. *Education Economics*. http://dx.doi.org/10.1080/09645292.2024.2343069  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Dropout</sub>
17. Magee, M., Kuijpers, M., & Runhaar, P. (2025). What Do We Expect from Career Guidance in Schools? A Comparison of the Intended Results in National and School Policy. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2487491  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Case-study · temi: Orientamento-scolastico, Policy-normativa</sub>
18. Zhang, L., Li, M., & Fan, W. (2025). Thinking Styles and Career Adaptability: The Moderating Role of Perceived Career Support. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09670-x  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Competenze-trasversali, Orientamento-universitario</sub>
19. Chen, W., Yang, L., Li, L., Shao, K., Wang, W., & Wang, F. (2025). Adolescent-Parent Career Congruence and Career Adaptability in High School Students: Learning Factors&apos; Mediation. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251323825  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-scolastico, Competenze-trasversali</sub>
20. Li, X., Tao, W., Zhang, J., Luo, J., Cai, Y., Deng, M., Hou, L., Yang, Y., Xu, D., Wang, G., & Shi, W. (2025). Regression Tree Analysis of Factors Influencing Career Adaptability in College Students. *Education & Training*. https://doi.org/10.1108/ET-03-2024-0108  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-universitario, Competenze-trasversali</sub>
21. Alexander, S. L., Skues, J., Wise, L., & Sharp, J. (2025). An Investigation of Occupational Awareness, Career Adaptability and Career Anxiety amongst Tertiary Education Students: Testing a Moderation Model. *Education & Training*. https://doi.org/10.1108/ET-11-2023-0471  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-universitario, Career-assessment</sub>
22. Wang, D., & Liu, X. (2025). Enhancing Career Adaptability among High School Students: A Systematic Program Approach. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2583362  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Sperimentale, Case-study · temi: Orientamento-scolastico, Competenze-trasversali</sub>
23. Özalp, E., Özen, H., & Turan, S. (2025). Establishing the Connection between Teacher Leadership and Students&apos; Self-Efficacy: Investigating the Mediating Roles of Students&apos; Career Adaptability. *Educational Planning*. https://eric.ed.gov/?id=EJ1466572  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-universitario, Competenze-trasversali</sub>
24. Söner, O. (2025). Mediating Career Transition between Career Decision Competence Expectancy and Career Adaptability and Optimism. *AERA Online Paper Repository*. https://doi.org/10.3102/2194038  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Quantitativo · temi: Orientamento-universitario, Transizione-lavoro</sub>
25. Naderi, M., Esfahani, A. K., & Zahrakar, K. (2025). Efficacy of Online Group Counseling Based on My Career Story (MCS) Approach on Career Adaptability. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09664-9  
  <sub>relevance 5/5 · 0 citazioni · metodologia: Sperimentale · temi: Orientamento-universitario, Competenze-trasversali</sub>

### Per tema

Ogni articolo compare sotto tutti i temi che gli sono stati assegnati.

<details><summary>T3 — Competenze-trasversali (117)</summary>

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
- Ebenehi, A. S., Rashid, A. M., & Bakar, A. R. (2016). Predictors of Career Adaptability Skill among Higher Education Students in Nigeria. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1127728 <sub>[relevance 5/5]</sub>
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
- Chen, Y., Ali, S. K. S., Zulnaidi, H., & Basar, A. (2025). The Influence of Physical Activity on University Students&apos; Career Adaptability: A Chain-Mediated Model. *SAGE Open*. http://dx.doi.org/10.1177/21582440251343940 <sub>[relevance 3/5]</sub>
- Bas, A. U. (2016). Assessment of Positive Psychology Course According to Comments and Life Satisfaction Levels of Counselor Candidates. *Journal of Education and Training Studies*. https://eric.ed.gov/?id=EJ1085045 <sub>[relevance 3/5]</sub>
- Pietkiewicz, I. J. (2016). Reaching a Decision to Change Vocation: A Qualitative Study of Former Priests' Experiences. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9318-2 <sub>[relevance 3/5]</sub>
- Steingrímsdóttir, S. H., & Halldórsdóttir, S. (2016). Exacerbated Vulnerability in Existential Changes: The Essence of Dealing with Reduced Working Capacity. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9297-3 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T1 — Orientamento-scolastico (108)</summary>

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
- Suryadi, B., Sawitri, D. R., Hayat, B., & Putra, M. D. K. (2020). The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1249063 <sub>[relevance 5/5]</sub>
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
- Ebenezer, C. K. (2025). Teachers&apos; Roles and Choice of Subject Combinations in Jinja District, Uganda. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1492782 <sub>[relevance 4/5]</sub>
- [Autore non disponibile] (2026). How Well Prepared Are Upper Secondary Students to Succeed in Tertiary Education? Education Indicators in Focus. No. 92. *OECD Publishing*. https://doi.org/10.1787/8c3608e1-en <sub>[relevance 4/5]</sub>
- Nasir, A., Hashmi, M. A., Siddique, J. A., Adnan, M., & Kanwal, Z. (2017). Perception of Secondary School Students Regarding Guidance and Counseling in Quetta. *Bulletin of Education and Research*. https://eric.ed.gov/?id=EJ1210247 <sub>[relevance 4/5]</sub>
- Kouni, Z., & Koutsoukos, M. (2019). The Counseling Role of the Teacher in Greek Secondary Schools: Investigating Students&apos; Attitudes toward It. *Education Quarterly Reviews*. https://eric.ed.gov/?id=EJ1274508 <sub>[relevance 4/5]</sub>
- Hatunoglu, B. Y. (2021). The Impressions of School Managers on Psychological Counseling and Guidance Services: A Descriptional Study. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1287213 <sub>[relevance 4/5]</sub>
- Babarovic, T., Devic, I., & Burušic, J. (2019). Fitting the STEM Interests of Middle School Children into the RIASEC Structural Space. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9371-8 <sub>[relevance 4/5]</sub>
- Hambali, I. (2019). Examining the Relevance of Indonesian Vocational High School Career Outcomes to the Labor Market. *Journal of Social Studies Education Research*. https://eric.ed.gov/?id=EJ1213205 <sub>[relevance 4/5]</sub>
- Giacomo, A., Ilaria, B., & Caterina, F. (2026). Parental Interference in Adolescents' Choices and Depressive Symptoms: The Role of Self-Efficacy, School Anxiety, Engagement, and Burnout in a Structural Equation Model. *European Journal of Psychology of Education*. http://dx.doi.org/10.1007/s10212-025-01060-3 <sub>[relevance 4/5]</sub>
- Maree, J. G., & Maree, N. (2021). The Influence of Group Life-Design-Based Counselling on Learners&apos; Academic Self-Construction: A Collective Case Study. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1315439 <sub>[relevance 4/5]</sub>

</details>

<details><summary>T2 — Orientamento-universitario (64)</summary>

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
- Chen, Y., Ali, S. K. S., Zulnaidi, H., & Basar, A. (2025). The Influence of Physical Activity on University Students&apos; Career Adaptability: A Chain-Mediated Model. *SAGE Open*. http://dx.doi.org/10.1177/21582440251343940 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T5 — Transizione-lavoro (62)</summary>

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
- Ebenehi, A. S., Rashid, A. M., & Bakar, A. R. (2016). Predictors of Career Adaptability Skill among Higher Education Students in Nigeria. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1127728 <sub>[relevance 5/5]</sub>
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
- Qiao, X., & Huang, J. (2019). Effect of College Students&apos; Entrepreneurial Self-Efficacy on Entrepreneurial Intention: Career Adaptability as a Mediating Variable. *International Journal of Educational Methodology*. https://eric.ed.gov/?id=EJ1225555 <sub>[relevance 4/5]</sub>
- Drabik-Podgórna, V., & Podgórny, M. (2022). Decent Work in Poland: A Preliminary Study. Suggestions for Educational and Counselling Practice. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09548-w <sub>[relevance 4/5]</sub>
- Aisenson, G., Legaspi, L. P. M., Valenzuela, V., Czerniuk, R., Miguelez, V. V., Moulia, L., Larriba, G., Solano, L., & Alonso, D. E. (2022). Guidance and Education, an Analysis of Young Peoples&apos; Discontinuous School Pathways: The Guidance-Oriented Approach of Educational Institutions. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09546-y <sub>[relevance 4/5]</sub>
- Wang, K., Li, L., Li, J., Chen, H., He, B., & Li, L. (2022). An Exploration of Students&apos; Attitudes toward Employment Services in Private Schools: The Case of the Sanya Institute of Technology. *SAGE Open*. http://dx.doi.org/10.1177/21582440221109590 <sub>[relevance 4/5]</sub>
- Hambali, I. (2019). Examining the Relevance of Indonesian Vocational High School Career Outcomes to the Labor Market. *Journal of Social Studies Education Research*. https://eric.ed.gov/?id=EJ1213205 <sub>[relevance 4/5]</sub>
- Haddad, B., & Marx, A. A. (2018). Student Perceptions of Soft Skills &amp; Career Decision Self-Efficacy through Participation in SAE. *Journal of Agricultural Education*. https://eric.ed.gov/?id=EJ1200386 <sub>[relevance 4/5]</sub>
- Kleynhans, R., Nel, P., & Maree, K. (2024). Performing Artists&apos; Career Trajectory from a Career Construction Perspective. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2364599 <sub>[relevance 4/5]</sub>
- Callanan, G., & Perri, D. (2020). Constructing Construction Careers: The Case for the Building Trades. *Education & Training*. http://dx.doi.org/10.1108/ET-06-2019-0117 <sub>[relevance 4/5]</sub>

</details>

<details><summary>T11 — Career-assessment (46)</summary>

- Suryadi, B., Sawitri, D. R., Hayat, B., & Putra, M. D. K. (2020). The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1249063 <sub>[relevance 5/5]</sub>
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

<details><summary>T7 — Green-jobs (20)</summary>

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
- Drabik-Podgórna, V., & Podgórny, M. (2022). Decent Work in Poland: A Preliminary Study. Suggestions for Educational and Counselling Practice. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09548-w <sub>[relevance 4/5]</sub>
- Preble, B. C. (2016). Getting Your Counselor to Support Technology Education. *Technology and Engineering Teacher*. https://www.iteea.org/Publications/Journals/TET/TETSept2016.aspx <sub>[relevance 4/5]</sub>
- Wong, S. (2021). Life Themes of a Slash Worker in Hong Kong Identified through a Career Construction Interview. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1921697 <sub>[relevance 4/5]</sub>
- Zhu, J., Lu, Y., Zhao, Y., Zhang, H., & Ran, F. (2023). International Students&apos; Career Construction from Hospitality Internship: A Qualitative Approach. *SAGE Open*. http://dx.doi.org/10.1177/21582440231216164 <sub>[relevance 4/5]</sub>
- Callanan, G., & Perri, D. (2020). Constructing Construction Careers: The Case for the Building Trades. *Education & Training*. http://dx.doi.org/10.1108/ET-06-2019-0117 <sub>[relevance 4/5]</sub>
- Steingrímsdóttir, S. H., & Halldórsdóttir, S. (2016). Exacerbated Vulnerability in Existential Changes: The Essence of Dealing with Reduced Working Capacity. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9297-3 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T9 — Inclusione (13)</summary>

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

<details><summary>T4 — Formazione-docenti (11)</summary>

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
- Bas, A. U. (2016). Assessment of Positive Psychology Course According to Comments and Life Satisfaction Levels of Counselor Candidates. *Journal of Education and Training Studies*. https://eric.ed.gov/?id=EJ1085045 <sub>[relevance 3/5]</sub>

</details>

<details><summary>T12 — Altro (10)</summary>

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

<details><summary>T10 — Policy-normativa (8)</summary>

- Robertson, P. J., Meldrum, S., & Earnshaw, H. (2025). Careers Work in Scottish State Secondary Schools: The Guidance Teacher as Pastoral Firefighter. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2463444 <sub>[relevance 5/5]</sub>
- Draaisma, A., Meijers, F., & Kuijpers, M. (2018). Process Description of a Dialogue-Focused Intervention to Improve Career Guidance Policy in Three Schools. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416217744217 <sub>[relevance 5/5]</sub>
- Bakke, I. B., & Hooley, T. (2022). I Don&apos;t Think Anyone Here Has Thought about Career Really: What the Concept of &quot;Career&quot; Means to Norwegian Teenagers and School Counsellors. *Scandinavian Journal of Educational Research*. http://dx.doi.org/10.1080/00313831.2020.1833242 <sub>[relevance 5/5]</sub>
- Yuen, M., Yau, F. S. Y., Tsui, J. Y. C., Shao, S. S. Y., Tsang, J. C. T., & Lee, B. S. F. (2019). Career Education and Vocational Training in Hong Kong: Implications for School-Based Career Counselling. *International Journal for the Advancement of Counselling*. http://dx.doi.org/10.1007/s10447-018-9361-z <sub>[relevance 5/5]</sub>
- Rice, S., Hooley, T., & Crebbin, S. (2022). Approaches to Quality Assurance in School-Based Career Development: Policymaker Perspectives from Australia. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1919860 <sub>[relevance 5/5]</sub>
- Magee, M., Kuijpers, M., & Runhaar, P. (2025). What Do We Expect from Career Guidance in Schools? A Comparison of the Intended Results in National and School Policy. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2487491 <sub>[relevance 5/5]</sub>
- Haug, E. H., Plant, P., Valdimarsdóttir, S., Bergmo-Prvulovic, I., Vuorinen, R., Lovén, A., & Vilhjálmsdóttir, G. (2019). Nordic Research on Educational and Vocational Guidance: A Systematic Literature Review of Thematic Features between 2003 and 2016. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9375-4 <sub>[relevance 5/5]</sub>
- Hearne, L., King, P., Geary, T., & Kenny, N. (2018). &quot;Science of the Singular&quot;: An Explanatory Single Case Study of Whole School Guidance Counselling in Ireland. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9363-8 <sub>[relevance 5/5]</sub>

</details>

<details><summary>T8 — Dropout (5)</summary>

- Shiba, S. D., Xavier, R. S., Sneha, J. S., & Shobana, G. (2022). Career Guidance Application: A Digital Approach to Career Planning for Secondary Level Students. *Journal on School Educational Technology*. https://imanagerpublications.com/article/19253/ <sub>[relevance 5/5]</sub>
- Agasisti, T., Pastor, J. M., Soler, Á., & Vicente, I. (2025). Career Guidance to Lessen Inequalities in Education: Internal Evidence from OECD-PISA 2018 Data. *Education Economics*. http://dx.doi.org/10.1080/09645292.2024.2343069 <sub>[relevance 5/5]</sub>
- Yuen, M., Yau, F. S. Y., Tsui, J. Y. C., Shao, S. S. Y., Tsang, J. C. T., & Lee, B. S. F. (2019). Career Education and Vocational Training in Hong Kong: Implications for School-Based Career Counselling. *International Journal for the Advancement of Counselling*. http://dx.doi.org/10.1007/s10447-018-9361-z <sub>[relevance 5/5]</sub>
- [Autore non disponibile] (2026). How Well Prepared Are Upper Secondary Students to Succeed in Tertiary Education? Education Indicators in Focus. No. 92. *OECD Publishing*. https://doi.org/10.1787/8c3608e1-en <sub>[relevance 4/5]</sub>
- Aisenson, G., Legaspi, L. P. M., Valenzuela, V., Czerniuk, R., Miguelez, V. V., Moulia, L., Larriba, G., Solano, L., & Alonso, D. E. (2022). Guidance and Education, an Analysis of Young Peoples&apos; Discontinuous School Pathways: The Guidance-Oriented Approach of Educational Institutions. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09546-y <sub>[relevance 4/5]</sub>

</details>

<details><summary>T6 — IA-orientamento (3)</summary>

- John, I. E., Udofia, N., Udoh, N. A., & Anagbogu, M. A. (2016). Development of e-Career Guidance Programme for Secondary Schools in Akwa Ibom State. *Educational Media International*. http://dx.doi.org/10.1080/09523987.2016.1254886 <sub>[relevance 5/5]</sub>
- Pordelan, N., & Hosseinian, S. (2021). Online Career Counseling Success: The Role of Hardiness and Psychological Capital. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09452-1 <sub>[relevance 5/5]</sub>
- Pordelan, N., Sadeghi, A., Abedi, M. R., & Kaedi, M. (2020). Promoting Student Career Decision-Making Self-Efficacy: An Online Intervention. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-019-10003-7 <sub>[relevance 5/5]</sub>

</details>

## Bibliografia in stile APA (relevance >= 3)

Ordine alfabetico per primo autore. I riferimenti sono costruiti dai metadati restituiti dai motori: **volume, fascicolo e pagine non sono disponibili** e vanno completati a mano prima della citazione in un testo pubblicato.

- [Autore non disponibile] (2021). Career Readiness in the Pandemic: Insights from New International Research for Secondary Schools. OECD Education Policy Perspectives. No. 44. *OECD Publishing*. https://doi.org/10.1787/8b1215dc-en
- [Autore non disponibile] (2026). How Well Prepared Are Upper Secondary Students to Succeed in Tertiary Education? Education Indicators in Focus. No. 92. *OECD Publishing*. https://doi.org/10.1787/8c3608e1-en
- Abdul Rahim, N. S., Wan Jaafar, W. M., & Mohamad Arsad, N. (2021). Career Maturity and Career Decision-Making Self-Efficacy as Predictors of Career Adaptability among Students in Foundation Program, Universiti Putra Malaysia. *Asian Journal of University Education*. https://eric.ed.gov/?id=EJ1328494
- Abubakar, I. A. (2019). Career Guidance Services in Public Senior Secondary Schools in Kano, Nigeria. *Asian Journal of University Education*. https://eric.ed.gov/?id=EJ1238726
- Agasisti, T., Pastor, J. M., Soler, Á., & Vicente, I. (2025). Career Guidance to Lessen Inequalities in Education: Internal Evidence from OECD-PISA 2018 Data. *Education Economics*. http://dx.doi.org/10.1080/09645292.2024.2343069
- Aisenson, G., Legaspi, L. P. M., Valenzuela, V., Czerniuk, R., Miguelez, V. V., Moulia, L., Larriba, G., Solano, L., & Alonso, D. E. (2022). Guidance and Education, an Analysis of Young Peoples&apos; Discontinuous School Pathways: The Guidance-Oriented Approach of Educational Institutions. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09546-y
- Al-Waqfi, M. A., Tlaiss, H., & Ghoudi, K. (2023). Career Adaptability as a Predictor of Job Search Intentions and Career Readiness of Young Adults in the United Arab Emirates. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231157759
- Alexander, S. L., Skues, J., Wise, L., & Sharp, J. (2025). An Investigation of Occupational Awareness, Career Adaptability and Career Anxiety amongst Tertiary Education Students: Testing a Moderation Model. *Education & Training*. https://doi.org/10.1108/ET-11-2023-0471
- Andreassen, I. H., Einarsdóttir, S., Lerkkanen, J., Thomsen, R., & Wikstrand, F. (2019). Diverse Histories, Common Ground and a Shared Future: The Education of Career Guidance and Counselling Professionals in the Nordic Countries. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-09386-9
- Andrews, D., & Hooley, T. (2019). Careers Leadership in Practice: A Study of 27 Careers Leaders in English Secondary Schools. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2019.1600190
- Ashari, Z. H. M., Azman, N., & Rasul, M. S. (2019). Factors Predicting Career Choice among Malaysian Students in Skills-Based Training Institutions. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9366-5
- Asrowi, Hanif, M., & Setiawan, B. (2021). Career Development: The Role of Career Counsellor towards Job Counselling. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1282173
- Atitsogbe, K. A., & Bernaud, J. (2024). Vocational Values Scale: Initial Development and Testing of the Student Form (VVS-S). *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09561-z
- Avram, E., Burtaverde, V., & Zanfirescu, A. (2019). The Incremental Validity of Career Adaptability in Predicting Academic Performance. *Social Psychology of Education: An International Journal*. http://dx.doi.org/10.1007/s11218-019-09505-6
- Babarovic, T., Devic, I., & Burušic, J. (2019). Fitting the STEM Interests of Middle School Children into the RIASEC Structural Space. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9371-8
- Baglama, B., & Uzunboylu, H. (2017). The Relationship between Career Decision-Making Self-Efficacy and Vocational Outcome Expectations of Preservice Special Education Teachers. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1163291
- Bakke, I. B. (2023). Career and Cultural Context: Collective Individualism, Egalitarianism and Work-Centrality in the Career Thinking of Norwegian Teenagers. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1872767
- Bakke, I. B., & Hooley, T. (2022). I Don&apos;t Think Anyone Here Has Thought about Career Really: What the Concept of &quot;Career&quot; Means to Norwegian Teenagers and School Counsellors. *Scandinavian Journal of Educational Research*. http://dx.doi.org/10.1080/00313831.2020.1833242
- Barclay, S. R., & Stoltz, K. B. (2016). The Life Design Group: A Case Study Vignette in Group Career Construction Counseling. *Journal of Student Affairs Research and Practice*. http://dx.doi.org/10.1080/19496591.2016.1087859
- Bas, A. U. (2016). Assessment of Positive Psychology Course According to Comments and Life Satisfaction Levels of Counselor Candidates. *Journal of Education and Training Studies*. https://eric.ed.gov/?id=EJ1085045
- Bassey, O. J., & Edet, J. I. (2018). Counselling Services and Career Choice among Senior Secondary School Students in Uyo Education Zone in Akwa Ibom State. *Journal on School Educational Technology*. https://eric.ed.gov/?id=EJ1198757
- Blondeau, L., & Awad, G. H. (2017). Sex Differences in Career Guidance of Undergraduate Math Students and the Relation to Help-Seeking Behaviors. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845316642866
- Briddick, W. C., Sensoy-Briddick, H., & Savickas, S. (2018). Career Construction Materials: The Story of a Career Development Curriculum in a Turkish School. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1423483
- Buckley, S. (2024). Global Assessment // Local Impact. Snapshots. Issue 18. *Australian Council for Educational Research*. https://research.acer.edu.au/cgi/viewcontent.cgi?article=1019&context=snapshots
- Bullock-Yowell, E., & Reardon, R. C. (2022). Using the Self-Directed Search in the Career Construction Interview. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09478-z
- Butabayeva, L. A., Ismagulova, S. K., Nogaibayeva, G. A., Nurlanbekovna, U. A., & Zhussip, A. K. (2024). Providing an Inclusive Career Guidance for Students with Special Educational Needs in Kazakhstani Schools. *Novitas-ROYAL (Research on Youth and Language)*. https://eric.ed.gov/?id=EJ1422250
- Cabras, C., & Mondo, M. (2018). Future Orientation as a Mediator between Career Adaptability and Life Satisfaction in University Students. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845317727616
- Cadaret, M. C., & Hartung, P. J. (2021). Efficacy of a Group Career Construction Intervention with Urban Youth of Colour. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2020.1782347
- Calapa, A. K. (2020). Life Designing in a Collegiate Career Course: The Post-Course Narratives of Students Who Completed a Life Design Career Course. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28332471
- Callanan, G., & Perri, D. (2020). Constructing Construction Careers: The Case for the Building Trades. *Education & Training*. http://dx.doi.org/10.1108/ET-06-2019-0117
- Canzittu, D. (2022). A Framework to Think of School and Career Guidance in a VUCA World. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2020.1825619
- Cardoso, P., Duarte, M. E., Pacheco, L., & Janeiro, I. N. (2022). Life Design Group-Based Intervention Fostering Vocational Identity, Career Adaptability, and Career Decision-Making Self-Efficacy. *Cypriot Journal of Educational Sciences*. https://eric.ed.gov/?id=EJ1350206
- Carnemolla, P., & Galea, N. (2021). Why Australian Female High School Students Do Not Choose Construction as a Career: A Qualitative Investigation into Value Beliefs about the Construction Industry. *Journal of Engineering Education*. http://dx.doi.org/10.1002/jee.20428
- Carosin, E., Canzittu, D., Loisy, C., Pouyaud, J., & Rossier, J. (2022). Developing Lifelong Guidance and Counselling Prospective by Addressing Individual and Collective Experience of Humanness, Humanity and the World. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09512-0
- Carson, R. D., & Reed, P. A. (2015). Pre-College Career Guidance on Student Persistence and Performance at a Small Private University. *Career and Technical Education Research*. https://doi.org/10.5328/cter40.2.99
- Chaiyama, N., & Kaewpila, N. (2022). The Development of Life and Career Skills in 21st Century Test for Undergraduate Students. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1329421
- Chan, C. (2020). Factors Affecting Career Goals of Taiwanese College Athletes from Perspective of Social Cognitive Career Theory. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845318793234
- Chan, C., & Chen, S. (2025). Social-Cognitive Predictors of College Athletes&apos; Career Decision-Making: A Longitudinal Test of Career Self-Management Model. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251321773
- Chao, S., Chen, R. K., Grizzell, S. T., Wilson, K. B., & Lewis, T. A. (2022). Factors Influencing the Career Decision Self-Efficacy and Outcome Expectations of College Students with Disabilities. *Rehabilitation Research, Policy, and Education*. http://dx.doi.org/10.1891/RE-21-30
- Charokopaki, A., & Argyropoulou, K. (2019). Optimism, Career Decision Self-Efficacy and Career Indecision among Greek Adolescents. *Education Quarterly Reviews*. https://eric.ed.gov/?id=EJ1292524
- Chen, H., Wang, H., Wen, Y., Shen, X., Xu, J., Gu, X., & Song, W. (2025). High School Students&apos; Career Decision-Making Difficulties: A Multi-Factor Analysis Based on Career Construction Theory. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23487
- Chen, W., Yang, L., Li, L., Shao, K., Wang, W., & Wang, F. (2025). Adolescent-Parent Career Congruence and Career Adaptability in High School Students: Learning Factors&apos; Mediation. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251323825
- Chen, Y., Ali, S. K. S., Zulnaidi, H., & Basar, A. (2025). The Influence of Physical Activity on University Students&apos; Career Adaptability: A Chain-Mediated Model. *SAGE Open*. http://dx.doi.org/10.1177/21582440251343940
- Cheng, S., & Sin, K. F. (2021). Thinking Styles and Career Decision-Making Self-Efficacy among Deaf or Hard of Hearing, and Hearing Students. *Exceptionality*. http://dx.doi.org/10.1080/09362835.2020.1850452
- Cook, A., & Maree, J. G. (2016). Efficacy of Using Career and Self-Construction to Help Learners Manage Career-Related Transitions. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1133705
- Cordova, C. G. (2022). The Career Decision-Making Self-Efficacy and Career Action Steps of Humanities Students: A Quantitative Survey Analysis. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:29065062
- da Silva, R. M., Luna, I. N., Cardoso, P. M. D. S., & Janeiro, I. N. (2023). Effectiveness of Career Construction Counselling in Fostering Career Adaptation Strategies. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09532-4
- Darmayanti, K. K. H., & Salim, R. M. A. (2020). The Enhanced Career Decision-Making Self-Efficacy by Emotional Intelligence Depended on Proactive Personality. *Electronic Journal of Research in Educational Psychology*. http://ojs.ual.es/ojs/index.php/EJREP/article/view/2685/3454
- Dodd, V., Hanson, J., & Hooley, T. (2022). Increasing Students&apos; Career Readiness through Career Guidance: Measuring the Impact with a Validated Measure. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1937515
- Dogru, M., Celik, M., Koca, C., & Tongal, A. (2022). Development of Life and Career Skills Scale for University Students. *Asian Journal of Contemporary Education*. https://eric.ed.gov/?id=EJ1352012
- Draaisma, A., Meijers, F., & Kuijpers, M. (2018). Process Description of a Dialogue-Focused Intervention to Improve Career Guidance Policy in Three Schools. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416217744217
- Draaisma, A., Meijers, F., & Kuijpers, M. (2018). The Development of Strong Career Learning Environments: The Project &apos;Career Orientation and Guidance&apos; in Dutch Vocational Education. *Journal of Vocational Education and Training*. http://dx.doi.org/10.1080/13636820.2017.1392995
- Drabik-Podgórna, V., & Podgórny, M. (2022). Decent Work in Poland: A Preliminary Study. Suggestions for Educational and Counselling Practice. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09548-w
- Duru, H. (2022). Analysis of Relationships between High School Students&apos; Career Maturity, Career Decision-Making Self-Efficacy, and Career Decision-Making Difficulties. *International Journal of Psychology and Educational Studies*. https://eric.ed.gov/?id=EJ1332191
- Ebenehi, A. S., Rashid, A. M., & Bakar, A. R. (2016). Predictors of Career Adaptability Skill among Higher Education Students in Nigeria. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1127728
- Ebenezer, C. K. (2025). Teachers&apos; Roles and Choice of Subject Combinations in Jinja District, Uganda. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1492782
- Ebner, K., & Paul, K. I. (2023). The Career Decision-Making Adaptability Score: Exploration and Validation of Its Predictive Power for Subjective and Objective Career Success. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09540-4
- El Mrabet, H., & Ait Moussa, A. (2021). IoT-School Guidance: A Holistic Approach to Vocational Self-Awareness &amp; Career Path. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-021-10548-6
- El-Hassan, K., & Ghalayini, N. (2020). Parental Attachment Bonds, Dysfunctional Career Thoughts and Career Exploration as Predictors of Career Decision-Making Self-Efficacy of Grade 11 Students. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2019.1645296
- Fabio, A. D., Imbimbo, E., & Svicher, A. (2024). A Latent Profile Analysis in Italian Workers: Crucial Ingredients of Career Construction Counseling for Enhancing Gifted and Talented Learners?. *Gifted Education International*. http://dx.doi.org/10.1177/02614294241268296
- Falco, L. D., & Summers, J. J. (2019). Improving Career Decision Self-Efficacy and STEM Self-Efficacy in High School Girls: Evaluation of an Intervention. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845317721651
- Fidan, T. E. (2019). Vocational Identity and Career Construction in Education. Advances in Educational Marketing, Administration, and Leadership (AEMAL). *IGI Global*. http://dx.doi.org/10.4018/978-1-5225-7772-0
- Frazier, R., Bendixen, L. D., & Hoskins, W. J. (2019). Exploring the Role of Self-Efficacy in Prospective Teachers&apos; Career Decision-Making. *Journal of Ethnographic & Qualitative Research*. http://www.jeqr.org/previous-volumes-1
- Fris, D. A. H., Vianen, A. E. M. V., Hooft, E. A. J. V., Hoog, M. D., & Pagter, A. P. J. D. (2025). Career Coaching to Support Medical Student Career Decision-Making: A Randomized Controlled Trial. *Advances in Health Sciences Education*. http://dx.doi.org/10.1007/s10459-025-10409-8
- Gao, W., & Wang, H. (2024). Educational Choice and the Willingness to Apply of Higher Vocational Students in Guangdong Province, China: The Mediating Role of Career Decision-Making Self-Efficacy. *Higher Education Studies*. https://eric.ed.gov/?id=EJ1427319
- Gao, W., Tang, W., & Wang, J. (2025). Relationship between Career Adaptability and Competitive Attitudes among Chinese College Students. *Journal of Adolescence*. http://dx.doi.org/10.1002/jad.12475
- Gerçek, M., & Elmas-Atay, S. (2024). Academic Self-Efficacy and Career Decision-Making Self-Efficacy: Effects on Academic Major Satisfaction via Career Optimism. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09568-6
- Gheyassi, A., & Alambeigi, A. (2024). Social Capital and Career Adaptability: The Mediating Role of Psychological Capital. *Higher Education, Skills and Work-based Learning*. http://dx.doi.org/10.1108/HESWBL-02-2023-0021
- Giacomo, A., Ilaria, B., & Caterina, F. (2026). Parental Interference in Adolescents' Choices and Depressive Symptoms: The Role of Self-Efficacy, School Anxiety, Engagement, and Burnout in a Structural Equation Model. *European Journal of Psychology of Education*. http://dx.doi.org/10.1007/s10212-025-01060-3
- Ginevra, M. C., Di Maggio, I., Nota, L., & Soresi, S. (2017). Stimulating Resources to Cope with Challenging Times and New Realities: Effectiveness of a Career Intervention. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-016-9331-0
- Guichard, J. (2022). From Career Guidance to Designing Lives Acting for Fair and Sustainable Development. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09530-6
- Guo, T., Lu, K., He, T., Huang, M., Xu, Y., & Ni, Y. (2025). The Effect of Professional Ability on the Craftsman Spirit among Secondary Vocational School Students: The Mediating Role of Career Decision-Making Self-Efficacy and the Moderating Role of Goal Achievement. *European Journal of Education*. http://dx.doi.org/10.1111/ejed.70045
- Haddad, B., & Marx, A. A. (2018). Student Perceptions of Soft Skills &amp; Career Decision Self-Efficacy through Participation in SAE. *Journal of Agricultural Education*. https://eric.ed.gov/?id=EJ1200386
- Hall, M. E. (2018). Dual-Career Couple Counselling: An Elaboration of Life-Design Paradigm. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/1038416218777882
- Hambali, I. (2019). Examining the Relevance of Indonesian Vocational High School Career Outcomes to the Labor Market. *Journal of Social Studies Education Research*. https://eric.ed.gov/?id=EJ1213205
- Han, H., & Rojewski, J. W. (2015). Gender-Specific Models of Work-Bound Korean Adolescents' Social Supports and Career Adaptability on Subsequent Job Satisfaction. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845314545786
- Hatunoglu, B. Y. (2021). The Impressions of School Managers on Psychological Counseling and Guidance Services: A Descriptional Study. *African Educational Research Journal*. https://eric.ed.gov/?id=EJ1287213
- Haug, E. H., Plant, P., Valdimarsdóttir, S., Bergmo-Prvulovic, I., Vuorinen, R., Lovén, A., & Vilhjálmsdóttir, G. (2019). Nordic Research on Educational and Vocational Guidance: A Systematic Literature Review of Thematic Features between 2003 and 2016. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9375-4
- Hearne, L., King, P., Geary, T., & Kenny, N. (2018). &quot;Science of the Singular&quot;: An Explanatory Single Case Study of Whole School Guidance Counselling in Ireland. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9363-8
- Ho, K. H., Jaafar, W. M. W., Yusop, Y. M., & T’ng, S. T. (2024). Exploratory Study of Career Decision Self-Efficacy as the Mediator for Decisional Procrastination, Career Exploration and Career Decision Making Difficulties among Malaysian Undergraduates. *International Society for Technology, Education, and Science*. https://eric.ed.gov/?id=ED673072
- Holliday, G. (2023). Exploring the Relationship between Career Adaptability and Transferable Skills: An Intervention Study. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:30571250
- Holt-White, E., Montacute, R., & Tibbs, L. (2022). Paving the Way: Careers Guidance in Secondary Schools. *Sutton Trust*. https://www.suttontrust.com/wp-content/uploads/2022/03/Paving-the-Way-1.pdf
- Huang, J. (2015). Hardiness, Perceived Employability, and Career Decision Self-Efficacy among Taiwanese College Students. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845314562960
- Jackson, P. A. (2021). The Predictability of Demographic Academic Factors on the Career Decision Making and Self-Efficacy of African American Freshman College Students. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:28492286
- Jahng, K. E., & Kim, D. (2021). College Students&apos; Adult Attachment and Career Adaptability: Mediation by Maladaptive Perfectionism and Moderation by Gender. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845319869536
- Jang, H. (2017). Testing a Mediation Framework for the Link between LGB Identity and Career Decision-Making Self-Efficacy among Sexual Minority College Students. *ProQuest LLC*. http://gateway.proquest.com/openurl?url_ver=Z39.88-2004&rft_val_fmt=info:ofi/fmt:kev:mtx:dissertation&res_dat=xri:pqm&rft_dat=xri:pqdiss:10603118
- Jang, H., Smith, C. K., & Duys, D. K. (2021). LGB Identity and Career Decision-Making Self-Efficacy among Sexual Minority College Students. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09428-1
- Jia, Y., Hou, Z., Zhang, H., & Xiao, Y. (2022). Future Time Perspective, Career Adaptability, Anxiety, and Career Decision-Making Difficulty: Exploring Mediations and Moderations. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845320941922
- John, I. E., Udofia, N., Udoh, N. A., & Anagbogu, M. A. (2016). Development of e-Career Guidance Programme for Secondary Schools in Akwa Ibom State. *Educational Media International*. http://dx.doi.org/10.1080/09523987.2016.1254886
- Kamm, C., Gebhardt, A., Gonon, P., Brühwiler, C., & Dernbach-Stolz, S. (2020). Learners&apos; Perceptions of a Career Guidance Curriculum in Different School-Based Support Systems in Switzerland. *Journal of Vocational Education and Training*. http://dx.doi.org/10.1080/13636820.2019.1610474
- Kara, A. (2026). A Test of the Career Construction Model of Adaptation in a Sample of Turkish Undergraduate Students: A Two-Wave Longitudinal Mediation Study. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09696-1
- Karacan-Ozdemir, N., & Yerin Guneri, O. (2017). The Factors Contribute to Career Adaptability of High-School Students. *Eurasian Journal of Educational Research*. https://eric.ed.gov/?id=EJ1148889
- Karimi, S., Esmaeili, M., & Farani, A. Y. (2026). How Protean Career Orientation Affects Career Decidedness: The Mediating Role of Career Adaptability and Career Decision Self-Efficacy. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09702-6
- Kettunen, J., Lee, J., & Vuorinen, R. (2020). Exploring Finnish Guidance Counselors&apos; Conceptions of Career Management Skills. *SAGE Open*. http://dx.doi.org/10.1177/2158244020968778
- Khalid, K., & Ahmad, A. M. (2021). The Relationship between Employability Skills and Career Adaptability: A Case of Undergraduate Students of the United Arab Emirates. *Higher Education, Skills and Work-based Learning*. http://dx.doi.org/10.1108/HESWBL-08-2020-0175
- Kim, B., Lee, B. H., Ha, G., Lee, H. K., & Lee, S. M. (2015). Examining Longitudinal Relationships between Dysfunctional Career Thoughts and Career Decision-Making Self-Efficacy in School-to-Work Transition. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845315578903
- Kirdök, O., & Bölükbasi, A. (2018). The Role of Senior University Students&apos; Career Adaptability in Predicting Their Subjective Well-Being. *Journal of Education and Training Studies*. https://eric.ed.gov/?id=EJ1175550
- Kleynhans, R., Nel, P., & Maree, K. (2024). Performing Artists&apos; Career Trajectory from a Career Construction Perspective. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2024.2364599
- Kouni, Z., & Koutsoukos, M. (2019). The Counseling Role of the Teacher in Greek Secondary Schools: Investigating Students&apos; Attitudes toward It. *Education Quarterly Reviews*. https://eric.ed.gov/?id=EJ1274508
- Kouni, Z., & Koutsoukos, M. (2021). Adolescents&apos; Perceptions of Exploring Professional Interests and Preferences Using a Psychometric Tool. *European Journal of Educational Sciences*. https://eric.ed.gov/?id=EJ1293107
- Kuijpers, M. (2019). Career Guidance in Collaboration between Schools and Work Organisations. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1548007
- Kuijpers, M., & Meijers, F. (2017). Professionalising Teachers in Career Dialogue: An Effect Study. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2015.1121203
- Kumar, D. A., Lau, P. L., Chua, K. H., Idris, M. A., Goh, S. L., & Abdullah, H. S. L. (2025). Perceived Social Support, Resilience and Career Adaptability among Malaysian University Students: A Structural Equation Model. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2586118
- Kurniasih, H., & Salim, R. M. A. (2022). Perceived Peer Support as a Moderator of the Relationship between Core Self-Evaluations and Career Adaptability among University Students from Papua Region. *Electronic Journal of Research in Educational Psychology*. https://ojs.ual.es/ojs/index.php/EJREP/article/view/4812/7471
- LaGree, D., Tefertiller, A., & Olsen, K. (2021). Preparing Mass Communications Students for an Evolving Industry: The Influence of Emotional Intelligence and Extracurricular Involvement on Career Adaptability. *Journalism and Mass Communication Educator*. http://dx.doi.org/10.1177/1077695820924303
- Le, D., Tran-Thi, T., Cao, X., & Giang, T. (2020). A Pilot Result on Applying the Vocational School-Based Program for Vietnamese High School Students Based on a New Individual Guidance Approach. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1262403
- Lee, H. (2022). The Influences of College Life Adaptation and Career Decision Self-Efficacy on Career Achievement Stress: Focus on Students Majoring in Piano Performance in South Korea. *International Journal of Music Education*. http://dx.doi.org/10.1177/02557614211050991
- Lee, I. H. (2018). The Link between Socioeconomic Status and Career Adaptability among Korean Adolescents: The Mediating Role of Parental Career-Related Support. *Career and Technical Education Research*. https://doi.org/10.5328/cter43.1.57
- Lehman, Y. P., Ribeiro, M. A., da Conceição Coropos Uvaldo, M., & da Silva, F. F. (2015). A Psychodynamic Approach on Group Career Counseling: A Brazilian Experience of 40 Years. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-014-9276-0
- Li, T., Tien, H. S., Gu, J., & Wang, J. (2023). The Relationship between Social Support and Career Adaptability: The Chain Mediating Role of Perceived Career Barriers and Career Maturity. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09515-x
- Li, X., Tao, W., Zhang, J., Luo, J., Cai, Y., Deng, M., Hou, L., Yang, Y., Xu, D., Wang, G., & Shi, W. (2025). Regression Tree Analysis of Factors Influencing Career Adaptability in College Students. *Education & Training*. https://doi.org/10.1108/ET-03-2024-0108
- Ma, Y., Bennett, D., & Chen, S. (2023). Perceived Organisational Support and University Students&apos; Career Exploration: The Mediation Role of Career Adaptability. *Higher Education Research and Development*. http://dx.doi.org/10.1080/07294360.2022.2115983
- Magee, M., Kuijpers, M., & Runhaar, P. (2025). What Do We Expect from Career Guidance in Schools? A Comparison of the Intended Results in National and School Policy. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2487491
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
- Mathiesen, I. H., & Gunnarsdottir, H. M. (2022). Separate Counselling Services in Norwegian Upper Secondary Schools. A Possibility for a Collective Holistic Approach?. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09494-z
- Medugorac, V., Šverko, I., & Babarovic, T. (2020). Careers in Sustainability: An Application of Social Cognitive Career Theory. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-019-09413-3
- Merino-Tejedor, E., Serrano-Fernández, M., Boada-Cuerva, M., & Sora, B. (2025). Career Adaptability and Career Construction as Mediating Variables between Hardiness and Vocational Identity. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1462002
- Milot-Lapointe, F., Savard, R., & Le Corff, Y. (2020). Effect of Individual Career Counseling on Psychological Distress: Impact of Career Intervention Components, Working Alliance, and Career Indecision. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-019-09402-6
- Minta, J., & Kargul, J. (2016). Significance of Educational and Vocational Counselling in Low-Skilled People's Narratives. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2016.1150961
- Modiba, M. R., & Sefotho, M. M. (2019). Life Orientation Teacher Training Needs in Career Guidance at Rural High Schools. *South African Journal of Education*. https://eric.ed.gov/?id=EJ1242882
- Monteiro, S., Taveira, M. D. C., & Almeida, L. (2019). Career Adaptability and University-to-Work Transition: Effects on Graduates&apos; Employment Status. *Education & Training*. http://dx.doi.org/10.1108/ET-10-2018-0206
- Motlova, V., & Honsova, P. (2021). The Effects of a 13-Week Career Development Programme on Career-Adapting Thoughts and Behaviours. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09454-z
- Mudulia, M. A., Ayiro, L. P., & Kipsoi, E. (2017). Relationship between Forms of Career Guidance, Academic Performance and Subsequent Career Choice of High School Girls: A Case of Vihiga County, Kenya. *Journal of Education and Practice*. https://eric.ed.gov/?id=EJ1143834
- Murat, M. H., & Ozdemir, N. K. (2020). Career Adaptabilities of Rural Gifted Adolescents in Turkey. *Gifted Education International*. http://dx.doi.org/10.1177/0261429420940812
- Naderi, M., Esfahani, A. K., & Zahrakar, K. (2025). Efficacy of Online Group Counseling Based on My Career Story (MCS) Approach on Career Adaptability. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09664-9
- Nadon, D., Samson, A., Gazzola, N., & Thériault, A. (2016). Becoming a Guidance Counsellor in Ontario: Formative Influences from Counsellors' Perspective. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9317-3
- Nasir, A., Hashmi, M. A., Siddique, J. A., Adnan, M., & Kanwal, Z. (2017). Perception of Secondary School Students Regarding Guidance and Counseling in Quetta. *Bulletin of Education and Research*. https://eric.ed.gov/?id=EJ1210247
- Nightingale, M., Iakovidou, E., & Janta, B. (2020). Career Guidance in Schools: Research with Schools and Providers of Career Guidance Services in Cambridgeshire and Peterborough. Research Report. RR-4491-CA. *RAND Europe*. https://doi.org/10.7249/RR4491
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
- Pace, U., Viscuso, E., Buzzai, C., Bellomia, O., Al&#x00F9, A., Cibella, S., & Passanisi, A. (2026). The Complex Role Played by Creativity and Competitive Attitude on Career Self-Efficacy among Adolescents. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2595482
- Park, S. H., & Jun, J. (2017). Structural Relationships among Variables Affecting Elementary School Students&apos; Career Preparation Behavior: Using a Multi-Group Structural Equation Approach. *International Electronic Journal of Elementary Education*. https://eric.ed.gov/?id=EJ1165372
- Parmentier, M., Pirsoul, T., & Nils, F. (2022). Career Adaptability Profiles and Their Relations with Emotional and Decision-Making Correlates among Belgian Undergraduate Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211005553
- Parola, A., & Marcionetti, J. (2022). Career Decision-Making Difficulties and Life Satisfaction: The Role of Career-Related Parental Behaviors and Career Adaptability. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845321995571
- Peila-Shuster, J. J. (2018). Fostering Hope and Career Adaptability in Children&apos;s Career Development. *Early Child Development and Care*. http://dx.doi.org/10.1080/03004430.2017.1385610
- Peila-Shuster, J. J., Tandy, K. N., & Gonzalez-Voller, J. (2021). Turning the Page: A Career Construction Counseling Group Design for Mid-to-Late Career Unemployed Adults. *Journal for Specialists in Group Work*. http://dx.doi.org/10.1080/01933922.2021.1900957
- Percy, C., & Tanner, E. (2023). Careers Hubs: Pilot of a Place-Based School Improvement Network in England. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2044014
- Perry, J. C., & Shannon, L. (2017). How Vocational Psychologists Can Make a Difference in K-12 Education. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-016-9335-9
- Pietkiewicz, I. J. (2016). Reaching a Decision to Change Vocation: A Qualitative Study of Former Priests' Experiences. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9318-2
- Pietrzyk, I., Erdmann, M., Schneider, J., Jacob, M., & Helbig, M. (2025). Guidance Counseling Can Reduce Inequality in University Enrollment in Germany: Results from a Randomized Controlled Trial. *Sociology of Education*. http://dx.doi.org/10.1177/00380407251323888
- Pordelan, N., & Hosseinian, S. (2021). Online Career Counseling Success: The Role of Hardiness and Psychological Capital. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-020-09452-1
- Pordelan, N., Hosseinian, S., & Baei Lashaki, A. (2021). Digital Storytelling: A Tool for Life Design Career Intervention. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-020-10403-0
- Pordelan, N., Sadeghi, A., Abedi, M. R., & Kaedi, M. (2020). Promoting Student Career Decision-Making Self-Efficacy: An Online Intervention. *Education and Information Technologies*. http://dx.doi.org/10.1007/s10639-019-10003-7
- Poulsen, B. K. (2020). Insights and Outlooks: Career Learning in the Final Years of Compulsory School. *Education Inquiry*. http://dx.doi.org/10.1080/20004508.2020.1713691
- Preble, B. C. (2016). Getting Your Counselor to Support Technology Education. *Technology and Engineering Teacher*. https://www.iteea.org/Publications/Journals/TET/TETSept2016.aspx
- Pulliam, N., Ieva, K. P., & Burlew, L. (2017). The Relationship between Perceived Career Barriers and Career Decision Self-Efficacy on Initial Career Choice among Low-Income, First Generation, Pre-Freshman, College-Bound Students. *Journal of College Access*. https://eric.ed.gov/?id=EJ1167471
- Qiao, X., & Huang, J. (2019). Effect of College Students&apos; Entrepreneurial Self-Efficacy on Entrepreneurial Intention: Career Adaptability as a Mediating Variable. *International Journal of Educational Methodology*. https://eric.ed.gov/?id=EJ1225555
- Rice, S., & Hooley, T. (2024). How Can and Should Secondary School Teachers Be Involved in Building Students&apos; Career Knowledge and Skills? A Delphi Study of the Expert Community. *Journal of Education and Work*. http://dx.doi.org/10.1080/13639080.2025.2456849
- Rice, S., Hooley, T., & Crebbin, S. (2022). Approaches to Quality Assurance in School-Based Career Development: Policymaker Perspectives from Australia. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1919860
- Robertson, P. J., Meldrum, S., & Earnshaw, H. (2025). Careers Work in Scottish State Secondary Schools: The Guidance Teacher as Pastoral Firefighter. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2463444
- Rochat, S. (2018). Family Therapy Perspectives on Anxiety Manifestation in Career Counseling: A Case Illustration with an Adolescent. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-017-9348-z
- Romero-Rodríguez, S., Moreno-Morilla, C., & García-Jiménez, E. (2022). Career Development Learning in Childhood: A Collaborative Guidance Approach in Spanish Low-Income Contexts. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2021.1943738
- Rossier, J., Rochat, S., Sovet, L., & Bernaud, J. (2022). Validation of a French Version of the Career Decision-Making Difficulties Questionnaire: Relationships with Self-Esteem and Self-Efficacy. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453211009975
- Roy, P. (2020). Career Guidance: A Way of Life. *Online Submission*. https://eric.ed.gov/?id=ED613308
- Roziqi, M. (2025). Career Guidance and Counseling Strategy Based on Nusantara Culture for the Implementation of the Independent Curriculum in High School: A Narrative Review. *Psychology in the Schools*. http://dx.doi.org/10.1002/pits.23415
- Sahin, I., & Kirdök, O. (2018). Investigation of Relationship between High School Students&apos; Career Adaptability, Subjective Well-Being and Perceived Social Support. *International Education Studies*. https://eric.ed.gov/?id=EJ1186375
- Santilli, S., Di Maggio, I., Ginevra, M. C., Nota, L., & Soresi, S. (2023). Stories of Courage in a Group of Asylum Seekers for an Inclusive and Sustainable Future. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09495-y
- Santilli, S., Ginevra, M. C., Di Maggio, I., Soresi, S., & Nota, L. (2022). In the Same Boat? An Online Group Career Counseling with a Group of Young Adults in the Time of COVID-19. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-021-09505-z
- Santilli, S., Ginevra, M. C., Maggio, I. D., Soresi, S., & Nota, L. (2025). Construction and Initial Validation of the Scale &quot;Goals for Future Design of the 2030 Agenda&quot;. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-023-09626-7
- Sartori, R., Tommasi, F., Hamam, F. A., & Ceschi, A. (2024). Unrevealing the Interplay between Internal and External Factors Leading to Career Decidedness: A Three-Wave Study. *Australian Journal of Career Development*. http://dx.doi.org/10.1177/10384162241263049
- Sartorius, K. C. (2020). Counseling US Women for Economic Citizenship: Deans of Women and the Beginnings of Vocational Guidance. *Paedagogica Historica: International Journal of the History of Education*. http://dx.doi.org/10.1080/00309230.2020.1818798
- Schreiber, M., Gschwend, A., & Iller, M. S. (2020). The Vocational ID -- Connecting Life Design Counselling and Personality Systems Interaction Theory. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2018.1538495
- Segbenya, M., Dankyi, L. A., Dankyi, J. K., Agyei, P. M., & Minadzi, V. M. (2023). Sixty-Six Years of a Guidance Service Delivery in Ghana: Analysis of Stakeholders&apos; Attitudes and Perceived Relevance on Career Success. *Cogent Education*. http://dx.doi.org/10.1080/2331186X.2023.2188805
- Seker, G., & Çapri, B. (2022). The Effect of the Career Psychoeducation Program on the Career Decision Self-Efficacy and Educational Outcome Expectations of Eleventh-Grade Students. *International Journal of Progressive Education*. https://eric.ed.gov/?id=EJ1342685
- Sh&#x00E9, & Rochat, K. (2026). "Green Guidance": Which Interventions for Which Problems?. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09703-5
- Sharma, Y., Madan, A., Suri, A., Sijariya, R., Lohani, V. J., & Jindal, L. (2024). Building Career Resilience: The Interplay between University Life Satisfaction, Career Decision, and Career Adaptability. *International Journal of Learning and Change*. http://dx.doi.org/10.1504/IJLC.2024.140902
- Shiba, S. D., Xavier, R. S., Sneha, J. S., & Shobana, G. (2022). Career Guidance Application: A Digital Approach to Career Planning for Secondary Level Students. *Journal on School Educational Technology*. https://imanagerpublications.com/article/19253/
- Shu, X., Shu, X., & Ouyang, W. (2024). Secondary Students&apos; Academic Engagement through Career Construction: The Role of Parental Support and Career Hope. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453231213629
- Skovhus, R. B., & Thomsen, R. (2022). Using Critical Psychology in Analysis of Career Guidance and Counselling. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2050672
- Song, C., Xu, X., & Hashim, S. B. (2025). How Does Perceived Social Support Affect the Career Satisfaction of Chinese College Graduates in Their Early Careers? A Chain Mediation Model. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09667-6
- Soylu, Y., Siyez, D. M., & Ozeren, E. (2021). Gender Perception, Career Optimism and Career Adaptability among University Students: The Mediating Role of Personal Growth Initiative. *International Journal of Progressive Education*. https://eric.ed.gov/?id=EJ1286340
- Steingrímsdóttir, S. H., & Halldórsdóttir, S. (2016). Exacerbated Vulnerability in Existential Changes: The Essence of Dealing with Reduced Working Capacity. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9297-3
- Suryadi, B., Sawitri, D. R., Hayat, B., & Putra, M. D. K. (2020). The Influence of Adolescent-Parent Career Congruence and Counselor Roles in Vocational Guidance on the Career Orientation of Students. *International Journal of Instruction*. https://eric.ed.gov/?id=EJ1249063
- Sutiman, Sofyan, H., Soenarto, Mutohhari, F., & Nurtanto, M. (2022). Students&apos; Career Decision-Making during Online Learning: The Mediating Roles of Self-Efficacy in Vocational Education. *European Journal of Educational Research*. https://eric.ed.gov/?id=EJ1352758
- Söner, O. (2025). Mediating Career Transition between Career Decision Competence Expectancy and Career Adaptability and Optimism. *AERA Online Paper Repository*. https://doi.org/10.3102/2194038
- Thenmozhi, C. (2018). Vocational Guidance and Its Strategies. *Shanlax International Journal of Education*. https://eric.ed.gov/?id=EJ1245230
- Turda, E. S. (2024). The Relationship between Personality Factors, Vocational Identity and Career Decision-Making Self-Efficacy. *International Journal for Research in Vocational Education and Training*. https://eric.ed.gov/?id=EJ1417380
- Ulas, O., & Yildirim, I. (2019). Influence of Locus of Control, Perceived Career Barriers, Negative Affect, and Hopelessness on Career Decision-Making Self-Efficacy among Turkish University Students. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-018-9370-9
- Ulas-Kilic, O., Peila-Shuster, J. J., Demirtas-Zorbaz, S., & Kizildag, S. (2020). Career Decision-Making Self-Efficacy of Young Adolescent Students in Turkey. *International Journal of School & Educational Psychology*. http://dx.doi.org/10.1080/21683603.2018.1552220
- Ulas-Kiliç, Ö., & Peila-Shuster, J. J. (2023). A Test of the Career Construction Theory Model of Adaptation with Turkish Final Year Undergraduate Students. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453221129275
- Valach, L., & Young, R. A. (2017). Action: A Bridge between Vocational and Mental Health Counselling. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2017.1370628
- Vera, G. D., & Jiménez, D. (2015). Educating Counseling and Guidance Professionals from a Pedagogy Perspective: Experiences from a Latin American Undergraduate Academic Program. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-015-9310-x
- Wang, D., & Liu, X. (2025). Enhancing Career Adaptability among High School Students: A Systematic Program Approach. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2025.2583362
- Wang, F., Jia, J., & Fang, X. (2026). Family Capital, Career-Related Parental Behaviors, and Career Adaptability among Chinese Adolescents: A Three-Wave Longitudinal Study. *Journal of Career Development*. http://dx.doi.org/10.1177/08948453251384306
- Wang, K., Li, L., Li, J., Chen, H., He, B., & Li, L. (2022). An Exploration of Students&apos; Attitudes toward Employment Services in Private Schools: The Case of the Sanya Institute of Technology. *SAGE Open*. http://dx.doi.org/10.1177/21582440221109590
- Wang, X., Wang, H., & WenYa, L. (2023). Improving the Quality of Career Decision-Making of Students in Chinese Higher Vocational Colleges. *SAGE Open*. http://dx.doi.org/10.1177/21582440231180105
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
- Yuen, M., & Chan, R. T. H. (2024). The Influence of Social Connectedness and Meaning in Life on Career Adaptability and Career Self-Efficacy in Students with Special Educational Needs. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-022-09562-y
- Yuen, M., Yau, F. S. Y., Tsui, J. Y. C., Shao, S. S. Y., Tsang, J. C. T., & Lee, B. S. F. (2019). Career Education and Vocational Training in Hong Kong: Implications for School-Based Career Counselling. *International Journal for the Advancement of Counselling*. http://dx.doi.org/10.1007/s10447-018-9361-z
- Zambelli, C., Marcionetti, J., & Rossier, J. (2023). Representations of Decent Work and Its Antecedents among Vocational Guidance and Career Counselling Specialists. *British Journal of Guidance & Counselling*. http://dx.doi.org/10.1080/03069885.2022.2124401
- Zeng, Q., He, Y., Quan, J., Yang, Y., Li, J., & Chen, P. (2026). Career Maturity and Career Adaptability among Vocational High School Students: A Moderated Mediation Model of Future Time Perspective and Future Work Self. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09708-0
- Zhang, C., Zhou, J., Dik, B. J., & You, X. (2021). Reciprocal Relation between Authenticity and Career Decision Self-Efficacy: A Longitudinal Study. *Journal of Career Development*. http://dx.doi.org/10.1177/0894845319884641
- Zhang, L., Li, M., & Fan, W. (2025). Thinking Styles and Career Adaptability: The Moderating Role of Perceived Career Support. *International Journal for Educational and Vocational Guidance*. http://dx.doi.org/10.1007/s10775-024-09670-x
- Zhou, D., Zhou, H., & Jiang, M. (2025). The Impact of College Students&apos; Learning Engagement on Employability: The Mediating Role of Career Decision-Making Self-Efficacy. *Chinese Education & Society*. http://dx.doi.org/10.1080/10611932.2025.2465524
- Zhou, Z., & Wang, H. (2025). The Influence of University Students&apos; Perceived Teacher Support on Career Decision-Making Self-Efficacy: The Moderating Role of Proactive Personality. *Journal of Pedagogical Research*. https://eric.ed.gov/?id=EJ1489468
- Zhu, J., Lu, Y., Zhao, Y., Zhang, H., & Ran, F. (2023). International Students&apos; Career Construction from Hospitality Internship: A Qualitative Approach. *SAGE Open*. http://dx.doi.org/10.1177/21582440231216164
- Özalp, E., Özen, H., & Turan, S. (2025). Establishing the Connection between Teacher Leadership and Students&apos; Self-Efficacy: Investigating the Mediating Roles of Students&apos; Career Adaptability. *Educational Planning*. https://eric.ed.gov/?id=EJ1466572

## Copertura

### Pertinenti per motore

| Motore | N | % |
|---|---|---|
| eric | 230 | 100.0% |

### Autori più presenti tra i pertinenti (primi 25)

| Autore | Articoli |
|---|---|
| Maree, J. G. | 15 |
| Wang, J. | 12 |
| Chen, G. | 9 |
| Yang, L. | 6 |
| Li, T. | 6 |
| Hooley, T. | 5 |
| Kuijpers, M. | 5 |
| Lee, B. S. F. | 5 |
| Zhang, L. | 5 |
| Nota, L. | 5 |
| Soresi, S. | 5 |
| Xu, D. | 4 |
| Ginevra, M. C. | 4 |
| Peila-Shuster, J. J. | 4 |
| Rice, S. | 3 |
| Thomsen, R. | 3 |
| Wong, L. P. W. | 3 |
| Meijers, F. | 3 |
| Yuen, M. | 3 |
| Huang, J. | 3 |
| He, Y. | 3 |
| Chan, R. T. H. | 3 |
| Pordelan, N. | 3 |
| Santilli, S. | 3 |
| Di Maggio, I. | 3 |

### Incrocio metodologia × tema

Righe = metodologie, colonne = temi. Ogni articolo conta in tutte le combinazioni dei codici che gli sono stati assegnati.

| M \ T | T1 | T2 | T3 | T4 | T5 | T6 | T7 | T8 | T9 | T10 | T11 | T12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | 24 | 3 | 36 | 6 | 10 |  | 12 | 1 | 3 | 3 | 1 | 5 |
| M2 | 48 | 41 | 61 | 3 | 28 |  | 2 | 1 | 4 |  | 39 |  |
| M3 | 7 | 3 | 5 |  | 8 |  |  |  |  |  | 1 | 1 |
| M4 | 8 | 2 |  | 1 | 4 |  | 1 | 1 | 2 | 2 | 2 |  |
| M5 | 11 | 4 | 6 | 1 | 9 |  | 4 |  | 2 |  | 1 | 3 |
| M6 | 21 | 2 | 20 | 3 | 12 | 1 |  | 2 | 3 | 4 | 2 | 6 |
| M7 | 11 | 11 | 10 | 1 | 7 | 3 | 1 |  | 2 |  | 3 |  |
| M8 | 7 | 1 |  | 2 | 3 |  | 1 | 1 | 1 | 3 | 2 |  |

Legenda: **M1** Qualitativo · **M2** Quantitativo · **M3** Mixed-methods · **M4** Review · **M5** Teorico-concettuale · **M6** Case-study · **M7** Sperimentale · **M8** Analisi-documentale · **T1** Orientamento-scolastico · **T2** Orientamento-universitario · **T3** Competenze-trasversali · **T4** Formazione-docenti · **T5** Transizione-lavoro · **T6** IA-orientamento · **T7** Green-jobs · **T8** Dropout · **T9** Inclusione · **T10** Policy-normativa · **T11** Career-assessment · **T12** Altro

### Trend temporale dei pertinenti

| Anno | N |  |
|---|---|---|
| 2015 | 8 | ███████ |
| 2016 | 10 | █████████ |
| 2017 | 14 | █████████████ |
| 2018 | 16 | ███████████████ |
| 2019 | 25 | ███████████████████████ |
| 2020 | 25 | ███████████████████████ |
| 2021 | 25 | ███████████████████████ |
| 2022 | 33 | ██████████████████████████████ |
| 2023 | 17 | ███████████████ |
| 2024 | 16 | ███████████████ |
| 2025 | 30 | ███████████████████████████ |
| 2026 | 11 | ██████████ |

## Articoli sul contesto italiano (relevance >= 3)

Selezione: motore `sbn` oppure marcatori del contesto italiano (Italia, scuola secondaria, PCTO, DM 328, MIUR, alternanza scuola-lavoro…) in titolo, abstract, rivista o query. Totale: **0**.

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
| `results_queries_autori_italiani.checked.categorized.csv` | dataset analizzato in questo rapporto |
| `report_results_queries_autori_italiani.md` | questo rapporto |

