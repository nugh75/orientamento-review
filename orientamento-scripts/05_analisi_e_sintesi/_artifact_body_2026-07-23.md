# L'orientamento scolastico e professionale nella ricerca contemporanea

*Modelli, costrutti, qualità metodologica ed effetto della riforma italiana in 286 studi indicizzati (2010-2026)*


### Abstract strutturato

**Contesto.** L'orientamento è tornato al centro della politica educativa italiana con le Linee guida per l'orientamento (DM 328/2022) e i moduli da 30 ore nel secondo ciclo. Manca però una mappatura sistematica di *quali modelli* e *costrutti* la ricerca recente adotti, con *quale qualità*, e se la riforma abbia mosso la produzione nazionale.

**Obiettivo.** Mappare la letteratura 2010-2026 su orientamento scolastico e professionale, quantificando modelli teorici, costrutti, profilo metodologico e qualità, e stimando l'effetto della riforma italiana sulla produzione.

**Metodi.** Ricerca su OpenAlex e Crossref (78 query bilingui); deduplicazione; screening di titolo/abstract con un modello linguistico (LLM, scala pertinenza 1-5); codifica tematica e metodologica secondo schema a priori (8 metodi × 10 temi); estrazione di modelli e costrutti per keyword sugli abstract.

**Risultati.** Dei 3.922 record, 1.815 duplicati rimossi e 2.107 screenati; 1.821 esclusi, **286 inclusi**. Domina l'orientamento scolastico-universitario (68%) e la review narrativa (47%). Nel linguaggio esplicito degli abstract prevalgono *employability*/capitale umano, *self-efficacy* e *Life Design / Career Construction*; i nomi dei modelli trait-factor (Holland, Super, la sigla SCCT) sono raramente citati --- un dato di vocabolario più che di sostanza, dato che la self-efficacy (nucleo della SCCT) è il costrutto più frequente. La distinzione non è di nazionalità (Savickas, come Holland e Super, è statunitense) ma di paradigma: costruzione della carriera e adattabilità più che matching persona-professione. Solo il 45% degli studi è empirico, i disegni sperimentali e longitudinali sono rari. Sul sotto-insieme italiano la produzione pertinente **raddoppia dopo il 2022** (da ~4,6 a ~8,8 studi/anno); degli 8 studi che citano esplicitamente la normativa, il 75% è post-2023.

**Conclusioni.** Campo vivace e accessibile (97,5% open access) ma metodologicamente fragile: molta descrizione, poca evidenza causale. La riforma coincide con un'impennata di studi italiani, di cui va ora alzata la qualità.


\newpage

## 01. Razionale

L'orientamento non è più un servizio accessorio: è diventato un obbligo curricolare. Ma la base di evidenze che dovrebbe guidarlo resta dispersa.

In Italia le **Linee guida per l'orientamento** (DM 328/2022) hanno introdotto moduli di orientamento da 30 ore annue, la figura del docente tutor orientatore e l'E-Portfolio dello studente, dentro un quadro europeo che lega orientamento, *career management skills* e transizioni scuola-lavoro (PCTO). Parallelamente, l'intelligenza artificiale --- chatbot, *recommender*, *career advisor* conversazionali --- sta ridefinendo gli strumenti stessi del counseling orientativo.

Chi progetta interventi ha bisogno di sapere su cosa poggia l'evidenza: *quali modelli teorici* orientano gli studi, *quali costrutti* si misurano, *con quale qualità metodologica*, e se un intervento normativo come la riforma italiana *si traduca in ricerca*. Le rassegne narrative esistenti selezionano gli studi in modo opaco. Serve una ricognizione sistematica e riproducibile --- ciò che il framework **PRISMA 2020** impone.


\newpage

## 02. Obiettivi

La revisione risponde a sei domande, secondo una logica PCC (Population-Concept-Context: studenti e sistemi educativi; orientamento scolastico e professionale; letteratura indicizzata 2010-2026):

1. **Estensione.** Quanti studi pertinenti nell'ultimo quindicennio?
2. **Distribuzione tematica.** Quali aree concentrano la produzione?
3. **Modelli teorici.** Quali framework di orientamento la ricerca adotta esplicitamente?
4. **Costrutti.** Quali variabili psicologiche/professionali sono più studiate?
5. **Qualità metodologica.** Quanto pesano i disegni empirici e a inferenza forte?
6. **Effetto della riforma.** La produzione italiana è cresciuta dopo il DM 328/2022?


\newpage

## 03. Metodi


### Fonti e strategia di ricerca

Interrogati via API due database complementari: **OpenAlex** (multidisciplinare, ampia copertura di letteratura grigia e repository italiani) e **Crossref** (metadati editoriali con DOI). Eseguite **78 query bilingui** (it/en) sui costrutti nucleari e sulle loro estensioni --- dalla career decision-making self-efficacy al DM 328/2022, dai chatbot career counseling alla dispersione scolastica.


### Criteri di eleggibilità


| Criterio | Inclusione | Esclusione |
|---|---|---|
| Tema | Pertinenza ≥ 2/5 all'orientamento | Biologia, medicina, ingegneria, fisica senza aggancio esplicito |
| Periodo | 2010-2026 | Precedente al 2010 |
| Tipo | Articoli, capitoli, tesi, atti, report | --- |
| Duplicati | Record unico | Duplicato di record già presente |


### Selezione, screening e codifica

Dopo deduplicazione (DOI + titolo normalizzato), ogni record è stato sottoposto a screening di **titolo, abstract e keyword** tramite LLM locale (Qwen via Ollama), con punteggio di pertinenza 1-5 e motivazione:

> **1** nessun legame · **2** marginale/implicito · **3** chiaro ma non centrale · **4** tra i temi centrali · **5** l'orientamento È il tema.

Soglia di eleggibilità: **pertinenza ≥ 2**. Gli studi eleggibili sono stati codificati secondo schema a priori --- **8 categorie metodologiche × 10 tematiche**, con etichettatura multipla. Modelli teorici e costrutti sono stati estratti per *keyword matching* su titolo/abstract/keyword (259 dei 286 studi hanno abstract).


\newpage

## 04. Risultati

- **3.922** - Record identificati (78 query)
- **2.107** - Record unici screenati
- **286** - Studi inclusi
- **97,5%** - Inclusi in open access


### Flusso di selezione PRISMA

- **3.922** - record via database --- OpenAlex 3.749 · Crossref 173
- **2.107** - record unici screenati (titolo/abstract)
- **−1.815** - duplicati rimossi
- **286** - eleggibili (pertinenza ≥ 2/5)
- **−1.821** - esclusi: nessun legame (pertinenza = 1)
- **286** - inclusi e codificati --- nucleo forte (≥ 4): 118 · massima (5/5): 64


### Distribuzione tematica

Etichettatura multipla: i conteggi non sommano a 286. Domina l'orientamento scolastico-universitario, seguito da due poli emergenti appaiati --- **sostenibilità/green jobs** e **IA nell'educazione**.

- Orientamento scol./univ. T3: **195**
- Sostenibilità · green jobs T7: **80**
- IA in educazione T1: **80**
- Competenze trasversali T2: **39**
- Alternanza scuola-lavoro T4: **25**
- Formazione docenti T5: **22**
- Imprenditorialità T10: **10**
- Inclusione · disabilità T6: **6**
- Intercultura · migrazioni T8: **4**
- Storia educazione · diritti T9: **2**

La parità tra sostenibilità e IA è in parte effetto della soglia permissiva: al cutoff di pertinenza ≥ 4 entrambe si ridimensionano, mentre l'orientamento scolastico cresce (vedi §8.6).


### Modelli teorici di orientamento

Il conteggio misura quante volte il *nome* di ciascun framework compare negli abstract --- non l'uso implicito del costrutto. La ricerca inclusa si appoggia soprattutto al linguaggio di **employability / capitale umano** e di **autoefficacia**, con il **Life Design / Career Construction** di Savickas come modello nominato più di frequente. I nomi dei modelli *trait-factor* --- Holland (RIASEC), Super --- e la sigla *SCCT* compaiono raramente. Due precisazioni importanti: (1) non è una distinzione di nazionalità --- Savickas è statunitense esattamente come Holland, Super e gli autori della SCCT; il Life Design nasce negli USA e viene poi sviluppato da un gruppo internazionale con forte adozione europea e italiana (scuola di Padova); (2) i modelli non sono «assenti»: la self-efficacy, cuore della SCCT, è il costrutto più frequente in assoluto. Ciò che il dato segnala è un **baricentro di paradigma**: il campo parla di costruzione della carriera, adattabilità e competenze più che di corrispondenza persona-professione.

- Employability / capitale umano: **23**
- Self-efficacy (Bandura): **18**
- Life Design / Career Construction: **8**
- Career Adaptability (Savickas): **5**
- Self-Determination Theory: **4**
- Holland · Super · SCCT (trait-factor): **≈0**

Conteggio di menzioni esplicite su 259 abstract disponibili. L'assenza di un termine non esclude che il costrutto sia usato implicitamente.


### Costrutti più studiati

Sul piano delle variabili misurate, il baricentro è la **self-efficacy**, seguita dalle **difficoltà/indecisione di carriera** e da un cluster socio-emotivo (*resilience/grit*, intelligenza emotiva, autoregolazione). Compare anche il costrutto più recente di *decent work* (Psychology of Working).

- Self-efficacy: **18**
- Career indecision / difficoltà: **9**
- Resilienza / grit: **8**
- Intelligenza emotiva: **7**
- Autoregolazione: **7**
- Career adaptability: **5**
- Decent work: **5**
- Career exploration: **3**


### Struttura del campo --- grafo temi × metodi

Il grafo mette in relazione ogni **tema** (blu-petrolio) con i **metodi** (arancio) con cui è studiato; lo spessore dei collegamenti pesa le co-occorrenze nei 286 studi, la dimensione dei nodi la loro frequenza. Emergono due assi portanti: *Orientamento scolastico × review/case study/survey* e *Sostenibilità × review narrativa*. L'IA è l'unico tema con un legame marcato verso la *systematic review*. Trascina i nodi per esplorare.


### Qualità metodologica degli studi

È il risultato più critico. Meno della metà del corpus è empirico; oltre la metà sono rassegne. I disegni a inferenza forte --- sperimentali e longitudinali --- sono quasi assenti, e solo 21 studi dichiarano esplicitamente un campione.

- **45%** - Studi empirici (qualitativo, survey, case, action)
- **56%** - Rassegne (narrative + sistematiche)
- **4** - Studi con segnali sperimentali / gruppo di controllo
- **7** - Studi con segnali longitudinali


| Indicatore di qualità | Valore | Lettura |
|---|---|---|
| Systematic review (M2) | 32 | Solo l'11% applica un protocollo di revisione rigoroso |
| Campione esplicito (n=/participants) | 21 | Rara la trasparenza sulla numerosità |
| Disegni sperimentali | 4 | Quasi nessuna evidenza causale sugli interventi |
| Disegni longitudinali | 7 | Scarso studio dello sviluppo nel tempo |
| Studi con 0 citazioni | 29% | Ampia coda di lavori a bassa risonanza |
| Citazioni (mediana) | 10 | Media 149, trainata da pochi lavori molto citati |

Segnali rilevati per keyword su abstract; sottostimano il valore reale (falsi negativi possibili) ma l'ordine di grandezza è netto: il campo descrive più di quanto sperimenti.


### Effetto della riforma sulla produzione italiana

Isolando i **95 studi italiani** del corpus (individuati da rivista/repository/lingua), la produzione pertinente **raddoppia dopo il DM 328/2022**: da una media di **4,6 studi/anno** nel quinquennio 2018-2022 a **8,8 studi/anno** nel 2023-2026, con un picco nel 2025 (16 studi).

In arancio gli anni post-riforma. La barra 2022 (linea di intervento) è il minimo del periodo; la ripartenza è netta dal 2023. Da leggere con cautela: n piccolo, ritardo di indicizzazione, e trend generale di crescita concorrono al segnale.


### Articoli che citano direttamente la normativa

Cercando le menzioni esplicite della legislazione sull'orientamento (Linee guida MIM, DM 328/2022, «orientamento attivo», PNRR-orientamento) nell'intero corpus, si trovano **solo 8 studi pertinenti**. Il dato che conta è la loro concentrazione temporale: **6 su 8 (75%) sono del 2023 o successivi**. Prima del 2022 solo due lavori citavano la normativa (le Linee guida 2019 per l'orientamento permanente). La legge non è ancora un oggetto di studio diffuso, ma **genera già un nucleo di ricerca che la interroga direttamente** --- con Lorenza Da Re (Padova) e l'asse «orientamento attivo / PNRR» come baricentro emergente.


| Studio che cita la normativa | Autori | Anno |
|---|---|---|
| Guidance teaching versus school dropout: a training path for teachers *(cita le Linee guida per l'orientamento)* | Capobianco | 2025 |
| Orientamento attivo nella transizione scuola-università-lavoro | Sicurello | 2025 |
| «Destinazione Università»: percorso online di orientamento attivo | Da Re, Meneghetti et al. | 2024 |
| Una buona pratica pedagogica: PNRR e orientamento attivo nella transizione | Da Re, Bonelli | 2024 |
| Il dis-orientamento come navigazione nell'incertezza *(cita le Linee guida MIM 2022)* | Barreneche, Santi, Zorzi | 2023 |

Rilevati per keyword (DM 328 · Linee guida orientamento · orientamento attivo · PNRR-orientamento) su titolo/abstract/keyword; pertinenza ≥ 3. Elenco dei 5 studi più pertinenti degli 8 totali.


### Scuole di pensiero e associazioni italiane

Incrociando il corpus con il *Report bibliografico integrato*, la ricerca italiana sull'orientamento si organizza intorno a **tre scuole** con paradigmi distinti, più alcuni poli minori. La comunità di riferimento è la **SIO --- Società Italiana per l'Orientamento**, fondata dagli psicologi della scuola di Padova, che federa gli studiosi del filone psicologico.


| Scuola / sede | Paradigma | Figure di riferimento | Contrib. |
|---|---|---|---|
| **Roma Tre** | Didattica orientativa e autoregolazione dell'apprendimento (base del tutoring digitale + IA) | Margottini, Pellerey, Domenici | 25 |
| **Firenze** | Employability e Psicologia della Sostenibilità / Decent Work | Boffo, Di Fabio | 11 |
| **Padova** (LaRIOS) | Life Design / Career Construction --- nucleo fondatore della SIO | Nota, Soresi, Ginevra, Santilli | 6 |
| **Padova** (orient. attivo) | Orientamento attivo, PNRR, transizione scuola-università | Da Re, Clerici | 6 |
| Perugia | Orientamento narrativo | Batini | 4 |
| INAPP | Policy e sistemi di orientamento | Grimaldi | 2 |

Sul piano delle **sedi**, i repository istituzionali segnalano dove si concentra la produzione: Bologna (37), Firenze (25), Milano-Bicocca (24), Torino (19), Modena-Reggio (15), Macerata (14), Sapienza (12), Bergamo (10), Padova (7), Roma Tre (5). Le ricerche per singolo autore nei metadati OpenAlex/ERIC riflettono in parte il disegno delle query (es. Margottini è sovra-rappresentato per una ricerca dedicata); vanno lette come *presenza nel corpus*, non come classifica di produttività.


#### Ricerca dedicata sulle riviste delle società pedagogiche (DOAJ + DeepSeek)

Poiché il catalogo nazionale SBN (SRU) risulta dismesso e Crossref copre male le testate italiane, la produzione delle **associazioni pedagogiche** è stata raggiunta con un canale dedicato --- harvesting su **DOAJ** e screening di pertinenza con il modello **DeepSeek**. Su 1.472 record grezzi, **64 contributi pertinenti** (≥3/5), di cui **54 nuovi** rispetto al corpus principale.

- Form@re Firenze UP: **17**
- SIREF Formazione&Insegn. · Educ. Reflective Pract.: **11**
- SIPED / Roma Tre JECPS: **8**
- SIRD Excellence&Innov. · Ricerche Ped.: **5**
- M@GM@ orient. narrativo: **3**
- IUL Research: **2**
- Riviste internazionali di psicologia: **18**

> **Scoperta metodologica.** Le riviste delle società sono **più empiriche** del corpus OpenAlex: sui 64 contributi, i metodi *sperimentale* (9) e *quantitativo* (14) pesano quanto il teorico (24) --- contro i soli 4 studi sperimentali dell'intero corpus di 286. La produzione «grigia» delle società italiane regge disegni più robusti di quanto la ricerca su database mostrasse: **escluderla sottostima la qualità metodologica del campo**.

Esempi di contributi nuovi: *«PCTO: caso-studio sull'efficacia dell'esperienza»* (Formazione & Insegnamento, 2025) · *«Scuola e orientamento permanente: indagine campionaria in Calabria»* (2023) · *«Il laboratorio di bilancio di competenze: ricerca qualitativa»* (2024) · *«Progettare video immersivi per l'orientamento al lavoro»* (IUL Research, 2023) · *«Career guidance for life: what skills for a new work culture?»* (Form@re, 2025).


### Accesso aperto e sedi editoriali

Corpus quasi interamente **open access**: solo 7 studi su 286 (2,5%) sono *closed*. Prevalgono le vie *green* (repository, spesso italiani) e *diamond* (riviste ad accesso aperto gratuite per l'autore).


| Stato OA | Studi | Riviste/sedi più frequenti |
|---|---|---|
| Green (repository) | 104 | Frontiers in Psychology (12) · Florence Research - Univ. Firenze (10) · Form@re (9) · Journal of Vocational Behavior (9) · BOA - Univ. Milano-Bicocca (8) · Sustainability (5) · Journal of Career Assessment (5) · IRIS - Univ. Torino / Modena (5) |
| Diamond | 58 |
| Gold | 40 |
| Hybrid | 32 |
| Bronze | 27 |
| Open (altro) | 18 |
| Closed | 7 |


### Studi più citati nel nucleo pertinente


| Studio | Anno | Cit. |
|---|---|---|
| The Gender Gap in STEM Fields: The Impact of the Gender Stereotype of Math and Science --- Makarova et al. | 2019 | 495 |
| Career proactivity: A bibliometric literature review --- Jiang et al. | 2022 | 102 |
| Trait emotional intelligence, career indecision and career decision-making --- Udayar et al. | 2018 | 90 |
| The Impact of a College Career Intervention Program on Career Decision Self-Efficacy --- Lam & Santos | 2017 | 89 |
| Emotional intelligence and career adaptability: a two-wave study --- Parmentier et al. | 2019 | 73 |


\newpage

## 05. Rischio di bias e limiti


### Bias di selezione e copertura

- **Fonti limitate.** Solo OpenAlex e Crossref hanno prodotto record utili; ERIC, Scopus, PsycINFO e il catalogo SBN non sono confluiti. Lingue diverse da it/en sottorappresentate.
- **Bias verso l'open access.** Il 97,5% di studi OA riflette la reperibilità dei full-text aperti, non il campo reale.
- **Dipendenza dalle query.** Le 78 query definiscono i confini del recuperabile: temi non nominati restano invisibili.


### Bias dello screening e dell'estrazione

- **Valutatore singolo non umano.** Pertinenza assegnata da un LLM, senza doppia valutazione né misura di concordanza inter-rater (κ).
- **Screening su soli metadati.** Titolo/abstract/keyword, non full-text: possibili falsi negativi e positivi.
- **Modelli e costrutti per keyword.** Il conteggio delle menzioni sottostima l'uso implicito dei framework: gli «zero» di Holland/Super/SCCT vanno letti come «raramente nominati», non «mai usati».
- **Soglia permissiva.** Pertinenza ≥ 2 include legami marginali; a ≥ 3 il corpus scende a 162 studi, a ≥ 4 a 118.


### Bias nella sintesi e nella stima della riforma

- **Nessuna valutazione di qualità** dei singoli studi (RoB 2 / ROBINS-I): la codifica descrive il tipo di disegno, non la sua conduzione.
- **Sintesi descrittiva**, non meta-analitica: nessun effetto aggregato.
- **Effetto riforma pre/post fragile.** n piccolo (95 studi), nessun gruppo di controllo, ritardo di indicizzazione e trend di crescita generale: correlazione temporale, non prova di causalità.


\newpage

## 06. Discussione

Quattro pattern emergono con nitidezza.

**Un campo largo ma poco profondo.** L'orientamento scolastico-universitario assorbe il 68% degli studi, ma solo il 45% del corpus è empirico e i disegni sperimentali sono 4 su 286. Sappiamo *descrivere* l'orientamento; abbiamo poche prove *causali* su quali interventi funzionino --- un divario che pesa per un ambito ora vincolato per legge a 30 ore annue.

**Un baricentro di paradigma, non di nazionalità.** Il linguaggio dominante è quello di *employability*, *self-efficacy* e *Life Design*, mentre i nomi dei modelli trait-factor (Holland, Super) e la sigla SCCT compaiono di rado. Non è una contrapposizione USA/Europa --- il Life Design di Savickas è di origine statunitense quanto Holland e Super, pur avendo trovato in Europa e in Italia (scuola di Padova) la sua adozione più intensa. La ricerca inclusa concepisce l'orientamento come costruzione di competenze e adattabilità lungo l'arco della vita, più che come *matching* tra tratti e professioni: uno spostamento di paradigma (developmental/costruttivista) più che di scuola nazionale.

**Due frontiere in ascesa.** Sostenibilità/green jobs e IA sono appaiati al secondo posto (80 studi ciascuno). L'IA è anche l'unico tema con un legame forte verso la systematic review, segno di un campo che si sta già auto-mappando.

**La riforma muove la ricerca.** Il raddoppio degli studi italiani dopo il 2022 suggerisce che l'intervento normativo abbia attivato la comunità accademica nazionale. Resta da capire se all'aumento di *quantità* seguirà un aumento di *qualità*: oggi la produzione italiana è visibile (repository di Firenze, Milano-Bicocca, Torino, Modena; Form@re, MeTis) ma dispersa e poco citata sul piano internazionale.

> **Implicazione.** Le lacune più evidenti --- inclusione/disabilità (6 studi), intercultura (4), disegni sperimentali e longitudinali --- indicano dove investire: studi controllati e nel tempo sull'efficacia degli interventi orientativi, con attenzione all'equità.


\newpage

## 07. Sintesi narrativa: cosa dicono gli studi

Oltre ai numeri, cosa *sostengono* gli articoli. Dieci filoni tematici, sintetizzati dai lavori a pertinenza alta e ancorati ai loro abstract; le citazioni rimandano alla bibliografia APA nel PDF di accompagnamento.


### Modelli teorici e Life Design

Il campo si ancora a Life Design e costruzione della carriera

La letteratura esaminata converge nel riconoscere il costrutto di adattabilità di carriera come risorsa centrale nei processi di costruzione della carriera, in linea con il modello di adattamento proposto dalla Career Construction Theory. Diversi studi confermano che l'adattabilità funge da mediatore significativo tra fattori disposizionali e risultati adattivi. Ad esempio, Chen (2025) ha evidenziato come l'adattabilità medi la relazione tra la congruenza percepita con i genitori e le difficoltà decisionali negli studenti delle scuole superiori cinesi, mentre Parola (2022) ha dimostrato che essa media l'influenza dei comportamenti parentali sulla soddisfazione di vita e sulle difficoltà decisionali. Analogamente, Ochoco (2022) ha testato il modello tra studenti filippini, confermando il ruolo di mediazione delle risorse adattive. Emerge tuttavia una tensione rispetto alla specificità dei percorsi causali: mentre Chen (2025) riporta che l'esplorazione di carriera non mostra un effetto diretto significativo sulle difficoltà decisionali, Al-Waqfi (2023) sottolinea l'impatto positivo dell'adattabilità sulla prontezza professionale e sulle intenzioni di ricerca di lavoro nei giovani adulti degli Emirati Arabi Uniti, suggerendo che il ruolo delle risposte adattive possa variare in base al contesto culturale e alla fase di sviluppo.

Un secondo filone di ricerca riguarda l'efficacia degli interventi basati sul Life Design, con risultati complessivamente positivi ma differenziati per popolazione target. Cook (2016) ha dimostrato che un programma basato sulla self-construction ha aiutato studenti di contesti educativi contrastanti a gestire le transizioni professionali, mentre Cadaret (2021) ha riportato l'efficacia di un intervento di gruppo strutturato con il workbook "My Career Story" su giovani di colore in contesti urbani. Ginevra (2017) ha evidenziato che un intervento Life Design per giovani adulti a rischio ha favorito lo sviluppo di risorse per affrontare le transizioni e pianificare il futuro. Tuttavia, emergono differenze metodologiche: Briddick (2018) sottolinea la persistente trascuratezza dell'infanzia nei programmi di career development, mentre Calapa (2020) esplora le narrazioni post-corso di studenti universitari, rilevando che l'esperienza del corso Life Design ha influenzato la costruzione narrativa della carriera anche a distanza di tempo. Questi risultati suggeriscono che l'efficacia degli interventi dipende dalla loro capacità di adattarsi alle specificità evolutive e culturali dei destinatari.

Infine, la ricerca esamina i fattori contestuali e relazionali che modellano i processi di career construction. Charokopaki (2019) ha trovato che l'ottimismo influenza l'indecisione di carriera sia direttamente sia indirettamente attraverso l'autoefficacia decisionale, in linea con la Social Cognitive Career Theory. Sul versante istituzionale, Boffo (2020) e Chianese (2018) discutono il ruolo dei Career Service universitari e dei servizi di tutoring nel sostenere l'employability e l'orientamento, inquadrandoli come risposte strutturali alle sfide del Life Design. Angelini (2025) aggiunge una prospettiva di ricerca-formazione, proponendo modelli di orientamento formativo e l'uso di micro-credenziali per favorire l'apprendimento permanente. Complessivamente, la letteratura converge nell'affermare che l'adattabilità di carriera è una risorsa chiave, ma che il suo sviluppo è influenzato da un intreccio di fattori individuali, familiari e istituzionali che richiedono interventi integrati e culturalmente sensibili.


### Costrutti psicologici della carriera

Self-efficacy, adattabilità e indecisione al centro

La letteratura recente converge nell'identificare la career decision-making self-efficacy come un costrutto centrale nei processi di sviluppo professionale, capace di mediare l'influenza di numerosi fattori individuali e contestuali. Alexander (2025) ha evidenziato come l'occupational awareness e la career adaptability predicano significativamente l'ansia di carriera. In una prospettiva longitudinale, Kim (2015) ha dimostrato che l'incremento di pensieri disfunzionali durante la transizione scuola-lavoro indebolisce la career decision-making self-efficacy, suggerendo un effetto erosivo delle cognizioni negative. Zhang (2021) ha invece rilevato una relazione reciproca positiva tra autenticità e career decision self-efficacy, indicando un circolo virtuoso. Questi risultati trovano riscontro nello studio di Chan (2025), che ha testato il modello social-cognitivo del career self-management su atleti universitari, confermando che la career self-efficacy media l'effetto delle esperienze di apprendimento sulle decisioni di carriera.

Emergono tensioni riguardo ai fattori che potenziano o inibiscono l'adattabilità professionale. LaGree (2021) ha mostrato che l'intelligenza emotiva e il coinvolgimento extracurricolare influenzano positivamente la career adaptability, mentre Ebenehi (2016) ha identificato che quattro variabili predittive spiegano il 33,3% della varianza nell'adattabilità in un campione nigeriano. Gheyassi (2024) ha proposto un modello in cui il capitale sociale spiega le differenze nell'adattabilità attraverso la mediazione del capitale psicologico, mentre Gerçek (2024) ha dimostrato che la career optimism media la relazione tra self-efficacy accademica e decisionale, influenzando la soddisfazione per la scelta del corso.

Un ulteriore filone si concentra sugli interventi. Milot-Lapointe (2020) ha evidenziato che esercizi scritti in sessione, feedback individualizzati e l'alleanza di lavoro riducono il distress durante il career counseling, mentre Fris (2025) ha dimostrato, tramite un trial randomizzato controllato, che il career coaching riduce lo stress decisionale aumentando la career decision self-efficacy. Asrowi (2021) ha sottolineato il ruolo delle competenze del counselor, mentre Cordova (2022) ha rilevato che gli studenti umanistici mostrano livelli variabili di efficacia in relazione ai passi concreti intrapresi. Baglama (2017) ha confermato, nel quadro della social cognitive career theory, che self-efficacy e outcome expectations sono determinanti cruciali, e Gao (2024) ha mostrato come l'efficacia decisionale medi la relazione tra scelta educativa e intenzione di proseguire gli studi.


### Efficacia degli interventi

Gli interventi funzionano quando sono multi-attore

La letteratura converge nell'indicare che gli interventi di orientamento risultano efficaci quando adottano un approccio sistemico e partecipativo, coinvolgendo studenti, famiglie e comunità scolastica. Winga (2021) evidenzia come l'autoefficacia decisionale sia correlata alle fonti di informazione professionale e alle aspirazioni formative, suggerendo che interventi mirati a potenziare l'accesso a informazioni strutturate migliorino la capacità decisionale. In questa direzione, Draaisma (2018) documenta che progetti di innovazione basati sul dialogo e sulla collaborazione tra scuole, docenti e orientatori producono effetti positivi sia nella formulazione delle politiche sia nella loro implementazione.

Emergono tensioni riguardo alla frammentazione dei servizi. Mathiesen (2022) rileva che la separazione tra consulenza educativa e orientamento professionale nelle scuole norvegesi rischia di compromettere una visione olistica dello studente, mentre Valach (2017) propone un ponte tra orientamento professionale e consulenza per la salute mentale. Parallelamente, Oomen (2021) dimostra che interventi che coinvolgono i genitori ("Parents Turn") potenziano l'efficacia dell'orientamento, mentre Humayon (2018) conferma che l'influenza familiare è determinante nelle scelte di carriera.

Un ulteriore risultato riguarda l'importanza di strumenti validati e approcci esperienziali. Atitsogbe (2024) ha sviluppato e testato una scala per i valori professionali degli studenti; Poulsen (2020) evidenzia che attività di career learning basate sull'esperienza ampliano le prospettive degli studenti; Perry (2017) sottolinea il contributo degli psicologi del lavoro attraverso ricerca applicata interdisciplinare; Bassey (2018) mostra che servizi come l'informazione occupazionale e la guida vocazionale correlano con scelte più consapevoli. L'efficacia degli interventi dipende dunque dalla capacità di integrare più attori, superare la frammentazione e adottare metodologie sia valutative sia esperienziali.


### Orientamento universitario, transizione e dropout

Predire e prevenire l'abbandono

La letteratura converge nell'identificare l'orientamento universitario come fattore determinante per facilitare la transizione scuola-università e contrastare il dropout. Biasi (2017) evidenzia l'efficacia dei colloqui di orientamento nel ridurre i ritardi negli studi, mentre Fagioli (2019) sottolinea il valore del supporto in itinere per il benessere e la continuità accademica. Da Re (2024) e Fabbri (2021) si concentrano sulla transizione, proponendo percorsi strutturati (DM 934/2022) e piani di tutoraggio. Emerge una tensione tra interventi individuali (colloqui, bilancio di competenze) e approcci sistemici come i *Careers Hubs* studiati da Percy (2023), che mostrano effetti misurabili sull'aderenza a standard di buona pratica.

Un secondo asse riguarda le competenze trasversali. Boffo (2019) lega la transizione al lavoro alla costruzione di un *career self*, mentre Bucciol (2024) e Federighi (2021) propongono il bilancio di competenze e il *self-directed guidance* per favorire scelte motivate. Biolcati (2025) indaga gli effetti a medio termine dei PCTO sull'adattamento universitario. Tuttavia Carson (2015) introduce una tensione: l'impatto dell'orientamento pre-universitario sulla persistenza non è sempre lineare, in contrasto con l'enfasi di Holt-White (2022) sull'orientamento come strumento di equità per studenti di basso status socioeconomico.

Infine emerge attenzione agli strumenti digitali e alla personalizzazione. Shiba (2022) propone un'applicazione per la pianificazione della carriera, mentre Da Re (2024) descrive un percorso online per lo sviluppo di competenze trasversali. Vera (2015) ricorda però che l'orientamento è una professione multidisciplinare in cui la tecnologia non sostituisce la dimensione relazionale e pedagogica.


### Transizione scuola-lavoro ed employability

Occupabilità come costrutto multidimensionale

La letteratura riconosce che la transizione scuola-lavoro richiede uno spostamento dall'acquisizione di conoscenze teoriche allo sviluppo di competenze trasversali attraverso esperienze pratiche. Carletti (2023) sottolinea come i PCTO mirino a creare un sé più consapevole integrando apprendimento esperienziale e formazione in aula, mentre Galeotti (2016) propone un modello di *work-related learning* per sviluppare le career management skills. Emerge però una tensione tra aspettative istituzionali e percezioni degli studenti: Sartori (2016) rileva valutazioni critiche dei neo-diplomati, che mettono in discussione l'efficacia delle azioni proposte.

Un secondo filone approfondisce le condizioni di efficacia. Tino (2025) analizza a quali condizioni i PCTO risultino realmente efficaci, mentre Bertuletti (2025) riflette sul ruolo cruciale dei tutor nell'istruzione tecnica superiore, e Ivaldi (2024) evidenzia come il setting e le competenze dell'operatore del sistema duale siano fondamentali per il raccordo scuola-azienda. Marcarini (2022) mostra, col progetto "Rompiscatole", come i PCTO possano recuperare studenti drop-out migliorando soft skills e competenze STEAM.

Infine la ricerca esplora le risorse personali che sostengono l'employability nel lungo periodo. Akkermans (2016) dimostra che le career competencies incrementano il successo soggettivo (employability percepita, work-home balance) tramite job crafting, mentre Di Fabio (2019) introduce l'*intrapreneurial self-capital* come risorsa preventiva primaria, collegandolo empiricamente all'employability e ai processi decisionali. La transizione richiede dunque competenze metacognitive e di adattamento per "costruire" attivamente la carriera.


### Didattica orientativa e riforma italiana

L'orientamento dentro l'agire didattico

La letteratura sulla didattica orientativa evidenzia una tensione tra due concezioni: una prospettiva individualistica e meritocratica, che emerge nelle Linee Guida del MIM (2022) legando il successo al merito personale; e una visione narrativa e sociale, che interpreta l'orientamento come costruzione di senso e di progetto di vita. Batini (2006) sottolinea come la domanda di orientamento sia anzitutto una domanda di senso; Ladogana (2007) recupera la dimensione autobiografica come strumento per riscoprire il proprio progetto di vita; Batini (2007) parla di "racconti che fanno esistere", aprendo spazi di recupero identitario nella vulnerabilità. In contrapposizione all'individualismo, la ricerca sul "dis-orientamento" (2023) propone una didattica che insegni ad affrontare comunitariamente l'incertezza.

Le ricerche empiriche confermano l'importanza di attività strutturate e partecipative. Wichgers (2025), nelle scuole olandesi, rileva che le conversazioni con i consulenti e le esperienze pratiche sono percepite come particolarmente significative, con insoddisfazione per attività troppo standardizzate. Giampaolo (2023) descrive l'esperienza italiana "Inside a working place", finanziata dai Piani per l'Orientamento, che usa video immersivi a 360° per far vivere esperienze lavorative reali. Hinostroza Huacho (2026) evidenzia la correlazione tra ruolo del docente tutor e attitudini allo studio.

Complessivamente, gli studi convergono nel riconoscere che la didattica orientativa non può ridursi a supporto alla scelta, ma deve valorizzare narrazione autobiografica, dimensione sociale ed esperienza diretta. La riforma italiana, pur recependo alcune istanze, rischia di enfatizzare il merito individuale trascurando un orientamento comunitario e generatore di senso.


### IA nell'orientamento

Promesse e rischi degli strumenti intelligenti

La letteratura riconosce l'orientamento come processo complesso e permanente, influenzato dalle trasformazioni sociali e tecnologiche. Bentivogli (2024) sottolinea come la pervasività dell'IA e della robotica, unita ai mutamenti demografici e alla precarietà, richieda una riflessione pedagogica sul significato del lavoro e la promozione delle *character skills*. Boerchi (2024) evidenzia il contrasto tra la crescente complessità del contesto e la mancanza in Italia di un percorso formativo strutturato e di una regolamentazione chiara per la professione dell'orientatore, a differenza di altri paesi europei.

Un filone indaga le determinanti delle scelte. Stanzione (2026) interpreta le scelte educative come processi socialmente situati, influenzati dalle risorse informative e culturali dei contesti; Camerlo (2020) conferma questa complessità per gli studenti allofoni. Li (2025) mostra come l'adattabilità di carriera risulti dall'interazione di fattori individuali e ambientali, in linea con il costrutto di *career adaptability* (Pace, 2015) e con l'*Intrapreneurial Self-Capital* (Bucci, 2017), che sposta la responsabilità della carriera dall'organizzazione alla persona.

L'innovazione metodologica emerge con gli strumenti di IA. Carlo (2025) presenta un intervento pilota che integra un chatbot basato su IA generativa (ChatGPT-4) con il *Career Story Interview*, con aumenti significativi nella consapevolezza motivazionale; Daryanto (2025) esplora i *large language models* per simulare colloqui di lavoro; Filomena (2025) inquadra queste sperimentazioni in una visione di "Orientamento 4.0" inclusivo. Tuttavia De Pietro (2023), a otto anni dalle Linee guida, mostra in Calabria un divario persistente tra direttive e implementazione, confermato dai progetti per giovani con background migratorio (La Rocca, 2023) e dalle strategie contro la dispersione universitaria (Da Re, 2025).


### Green, sostenibilità e decent work

Carriere sostenibili e lavoro dignitoso

La letteratura identifica sostenibilità e decent work come pilastri di un orientamento che non si limiti all'inserimento occupazionale ma promuova sviluppo equo e duraturo. Russo (2025) dimostra che il senso di responsabilità verso la comunità influenza il benessere tramite la mediazione del lavoro dignitoso e delle carriere sostenibili; Zambelli (2023) rileva che i professionisti includono nel decent work dimensioni che vanno oltre la Psychology of Working Theory (realizzazione personale, impatto sociale). Emerge una tensione tra l'ideale del lavoro dignitoso e le condizioni reali del mercato: Bassi (2025) sottolinea le contraddizioni di un mondo del lavoro segnato da transizioni rapide e incertezze che rendono l'orientamento permanente una necessità.

Un secondo filone si concentra sulle competenze. Khalid (2021) conferma la relazione tra career adaptability e competenze occupazionali nella Quarta Rivoluzione Industriale; Di Maggio (2020) mostra come l'adattabilità, combinata con l'attenzione alle sfide sistemiche della sostenibilità, alimenti la speranza e l'investimento nell'istruzione superiore; Santilli (2022) evidenzia che interventi di gruppo basati sul Life Design incrementano adattabilità, resilienza e propensione ad azioni inclusive e sostenibili. Ginevra (2024) e Santilli (2025) hanno sviluppato e validato strumenti per misurare l'attivismo e la propensione degli adolescenti verso gli Obiettivi di Sviluppo Sostenibile.

Emerge infine una critica ai modelli tradizionali. Guichard (2022) sostiene che la maggior parte degli interventi si limita a integrare gli individui nei sistemi economici esistenti senza metterne in discussione il ruolo nella crisi dell'Antropocene, e propone un orientamento volto a "progettare vite" per uno sviluppo sostenibile; Carosin (2022) rafforza la necessità di affrontare giustizia sociale e lavoro dignitoso a livello individuale e collettivo. Santilli (2023) mostra come il coraggio nelle narrazioni dei richiedenti asilo sia risorsa per futuri inclusivi. Mudulia (2017) ricorda che l'orientamento per le ragazze resta carente, mentre Andreassen (2019) e Di Fabio (2024) sottolineano rispettivamente la formazione dei professionisti e l'integrazione della psicologia della sostenibilità.


### Equità, inclusione e popolazioni fragili

Disabilità, genere, NEET e allofoni

La letteratura riconosce l'orientamento come strumento cruciale per equità e inclusione, evidenziando al contempo forti disparità di accesso ed efficacia. Falco (2019) dimostra che un intervento di gruppo basato sulle fonti di autoefficacia migliora la self-efficacy decisionale e STEM per ragazze di scuola superiore, con una componente significativa di studentesse latine. In prospettiva storica, Sartorius (2020) documenta come già nei primi decenni del Novecento le decane delle donne sviluppassero pratiche di orientamento vocazionale per la cittadinanza economica femminile. Butabayeva (2024) evidenzia le criticità nel garantire orientamento inclusivo per studenti con bisogni educativi speciali, mentre Capobianco (2025) analizza la dispersione scolastica implicita ed esplicita in Campania, sottolineando la necessità di un approccio multidisciplinare.

Un ulteriore filone si concentra sulle risorse psicologiche in contesti di vulnerabilità. Camardella (2017) esplora capitale psicologico e career commitment mobilitati dai giovani NEET; Jahng (2021) approfondisce attaccamento adulto e perfezionismo disadattivo nell'adattabilità di studenti sudcoreani, con differenze di genere; Maree (2023) documenta come il career construction counselling potenzi il senso di sé in una donna di mezza età, mostrando l'importanza di approcci narrativi e personalizzati.

Infine emergono convergenze e tensioni sui modelli. Canzittu (2022) propone un framework per l'orientamento in un mondo VUCA integrando Life Design e apprendimento permanente, in linea con Bucci (2019) per l'orientamento formativo nella secondaria di primo grado italiana. Restano però criticità implementative: Abubakar (2019) rileva il ruolo dei consulenti in Nigeria, Nwamuo (2015) mostra differenze di genere nell'atteggiamento verso l'orientamento, John (2016) sviluppa un programma di orientamento elettronico, mentre Duru (2022) evidenzia variazioni per genere e tipo di scuola nelle relazioni tra maturità di carriera, autoefficacia e difficoltà decisionali. L'equità richiede attenzione sistematica alle disuguaglianze strutturali.


### Orientamento scolastico (generale)

Scelta, famiglia e contesto

La letteratura internazionale converge nel riconoscere il ruolo cruciale delle attività di esplorazione e riflessione sul futuro lavorativo durante l'adolescenza. Il progetto OECD Career Readiness (2021) ha identificato, tramite dati longitudinali, undici indicatori che associano le esperienze di carriera dei quindicenni a migliori esiti occupazionali da adulti. Emergono tensioni sull'equità di accesso: Agasisti (2025) evidenzia come il background socioeconomico influenzi non solo i risultati cognitivi ma anche aspettative e motivazione, suggerendo che l'orientamento possa mitigare le disuguaglianze solo se mirato; Buckley (2024) conferma che il supporto disponibile varia per contesto socioeconomico e localizzazione della scuola.

Un nodo critico riguarda la concettualizzazione di "carriera". Bakke (2022) rileva una discrepanza tra la comprensione quotidiana del termine da parte degli studenti norvegesi e la definizione accademica; Bakke (2023) mostra come i valori culturali norvegesi (individualismo collettivo, egualitarismo) modellino il pensiero degli adolescenti sul lavoro. Thenmozhi (2018) sottolinea come le aspirazioni genitoriali possano prevalere sulle attitudini individuali, portando a scelte insoddisfacenti; Kamm (2020) evidenzia che la percezione del curriculum di orientamento varia col sistema di supporto scolastico.

Infine la ricerca si concentra sulle competenze e sugli attori scolastici. Kettunen (2020) identifica quattro concezioni delle career management skills tra i consulenti finlandesi, segnalando una mancanza di uniformità; Andrews (2019) analizza il ruolo emergente del "career leader" nelle scuole inglesi dopo la riforma del 2011; Magee (2025) esplora il divario tra aspettative nazionali e implementazione locale nell'istruzione professionale olandese; Blondeau (2017) mostra come le studentesse di matematica ricevano una guida differenziata, con implicazioni per la progressione accademica. Gli studi convergono sull'importanza dell'orientamento ma rivelano tensioni legate a disuguaglianze, cultura e sfide implementative.


\newpage

## 08. Approfondimenti sui dati

Sette sonde mirate nei dati. Alcune confermano, altre **ridimensionano** i risultati principali --- ed è proprio ciò che una revisione onesta deve mostrare.


### 8.1 · Efficacia degli interventi: il vuoto causale

Filtrando gli abstract per segnali di disegno controllato (randomizzazione, gruppo di controllo, pre-post, «effetto di un programma»), sopravvivono **appena 4 studi su 286**. E solo una parte valuta davvero un intervento orientativo:

- **Lam & Santos (2017)** --- *College Career Intervention Program* su *career decision self-efficacy*: l'unico studio d'intervento «classico» ben citato (89 cit.).
- **Carlo F. (2025)** --- chatbot IA per accrescere la consapevolezza orientativa degli studenti.
- **Recommender system IA (2022)** --- raccomandazione formativa personalizzata guidata dal mercato del lavoro.

> **Conclusione.** Non esiste, nel corpus, una sola valutazione controllata dei moduli di orientamento italiani (le 30 ore). È la lacuna più grave e la priorità di ricerca numero uno.


### 8.2 · Mappa costrutto  a  strumento: un campo instrument-poor

Solo **29 studi** nominano una scala o un questionario, e le sole misure validate citate compaiono a frequenze minime. Assenti del tutto gli strumenti trait-factor classici.


| Strumento validato | Menzioni | Costrutto |
|---|---|---|
| Big Five / NEO-PI | 3 | Personalità |
| CDSE --- Career Decision Self-Efficacy Scale | 2 | Autoefficacia decisionale |
| CAAS --- Career Adapt-Abilities Scale | 2 | Adattabilità professionale |
| CDDQ --- Career Decision Difficulties Q. | 2 | Difficoltà decisionali |
| ISC --- Intrapreneurial Self-Capital | 2 | Capitale psicologico (scuola italiana) |
| Holland SDS / RIASEC · Grit Scale | 0 | Interessi · perseveranza |

Manca un inventario di career assessment validato in italiano: la misurazione è il tallone d'Achille del campo.


### 8.3 · Attuazione della riforma: legiferata, non ancora studiata

La sonda più rivelatrice. Tra i 79 studi italiani, i dispositivi *nuovi* introdotti dal DM 328/2022 sono quasi invisibili nella ricerca, mentre i dispositivi *preesistenti* (PCTO, dispersione) sono studiati.

- Dispersione / dropout: **12**
- PCTO / alternanza: **10**
- Orientamento attivo: **2**
- Docente tutor orientatore: **1**
- E-Portfolio dello studente: **0**
- Bilancio di competenze: **1**

> **Conclusione.** Docente tutor ed E-Portfolio --- le due innovazioni-cardine della riforma --- sono **obblighi di legge senza ricerca empirica**. Terreno vergine e ad alta priorità.


### 8.4 · IA nell'orientamento: il cluster più maturo

Contro-intuitivamente, il tema più recente è anche il più metodologicamente riflessivo. Sui **89 studi** del cluster IA (T1):

- **37%** - Cita esplicitamente rischi o etica (bias, equità, privacy)
- **21** - Systematic review --- l'IA si sta già auto-mappando
- **14** - Studi su chatbot, LLM o recommender specifici
- **89** - Studi totali nel cluster IA

Diversamente dal resto del campo, qui la consapevolezza dei limiti è già interna al discorso: la revisione focalizzata su chatbot/recommender troverebbe terreno fertile e questioni di equità già poste.


### 8.5 · Equità: presente ma frammentata

Correzione rispetto alla lettura per singola etichetta (T6 = 6 studi): con una ricerca semantica allargata, i lavori su equità, disabilità, allofoni e NEET salgono a **25**. Il problema non è l'assenza, ma la **dispersione** --- sono sparsi tra temi diversi, senza consolidarsi in un filone riconoscibile.

- Disabilità intellettiva e orientamento formativo (2021) · Progetto di Vita e Universal Design for Learning (2025)
- Modello psicologico di career management nella condizione NEET (2017)
- Ragazze e donne con disabilità: percorsi (2025) · Orientamento degli studenti allofoni (2020)


### 8.6 · Robustezza: quanto reggono i risultati alla soglia

Test di sensibilità: come cambia la distribuzione tematica alzando la soglia di pertinenza. Il risultato è la nota di cautela più importante di tutta la revisione.


| Cutoff pertinenza | N studi | Orient. scol/univ (T3) | IA (T1) | Sostenibilità (T7) |
|---|---|---|---|---|
| ≥ 2 (usato) | 286 | 68% | 27% | 27% |
| ≥ 3 (chiaro) | 162 | 82% | 17% | 24% |
| ≥ 4 (centrale) | 118 | 90% | ~13% | 19% |

> **Conclusione.** Il dominio dell'orientamento scolastico-universitario è **robusto** (anzi cresce restringendo). Le «due frontiere appaiate» di IA e sostenibilità sono invece in parte **gonfiate dagli studi a pertinenza marginale**: al cutoff ≥ 4 l'IA si ridimensiona nettamente. Vanno lette come segnali emergenti, non come secondi pilastri consolidati.


### 8.7 · Copertura delle fonti: cosa manca

Il corpus finale poggia di fatto su OpenAlex (3.749) e Crossref (173): ERIC, Scopus, PsycINFO e il catalogo nazionale SBN non hanno prodotto record confluiti. Questo spiega sia il forte accento italiano-repository sia il bias pro-open-access (97,5%). Integrare queste fonti --- in particolare SBN per libri e capitoli, dove pubblica molta pedagogia italiana --- è l'estensione naturale della ricerca.


\newpage

## 09. Agenda di ricerca

Le sette direzioni prioritarie che i dati rendono attuabili, in ordine di rendimento atteso --- ciascuna ora ancorata a un numero della sezione precedente:

Sette direzioni che i dati rendono prioritarie, in ordine di rendimento atteso:

1. **Efficacia degli interventi (evidenza causale).** Sintesi mirata sui pochi studi con gruppo di controllo/pre-post, per isolare cosa funziona nei moduli di orientamento. È la lacuna più grave.
2. **Focus italiano post-riforma.** Revisione dedicata ai 95 studi italiani (usando anche i dataset *autori italiani* e *DM orientamento*), per leggere l'attuazione del DM 328/2022 sul campo --- docente tutor, E-Portfolio, moduli 30 ore.
3. **Mappa costrutto  a  strumento.** Collegare ogni costrutto (self-efficacy, adaptability, decent work) agli strumenti di misura usati, per un inventario di *career assessment* validati in italiano.
4. **IA nell'orientamento.** Cluster in rapida crescita e già con systematic review: vale una revisione focalizzata su chatbot/recommender e sui loro rischi (bias, equità).
5. **Equità e popolazioni fragili.** Inclusione, disabilità e studenti allofoni sono quasi assenti (≤6 studi): scoping review dedicata per portarli all'agenda.
6. **Robustezza metodologica della review stessa.** Seconda valutazione umana su un campione, calcolo del κ inter-rater, e sensibilità dei risultati alla soglia di pertinenza (2 vs 3 vs 4).
7. **Ampliamento delle fonti.** Integrare ERIC, Scopus/PsycINFO e SBN per capitoli e libri italiani, riducendo il bias pro-open-access.


\newpage

## 10. Conclusioni

La ricerca sull'orientamento scolastico e professionale nell'ultimo quindicennio è **quantitativamente vivace e qualitativamente descrittiva**. Su 3.922 record, 286 studi pertinenti disegnano un campo centrato sulla scelta scolastico-universitaria, ancorato ai framework di employability, self-efficacy e Life Design, in espansione verso IA e sostenibilità, ampiamente open access ma povero di evidenze causali. Sul versante italiano, la riforma del 2022 coincide con un raddoppio della produzione.

Per chi progetta politiche e interventi il messaggio è duplice: esiste una base descrittiva ampia, ma **manca l'evidenza sperimentale su ciò che funziona**. Trasformare l'impulso quantitativo post-riforma in ricerca metodologicamente solida --- controllata, longitudinale, attenta all'equità --- è la priorità che questa mappatura consegna al campo.

**Nota metodologica.** Revisione secondo i principi PRISMA 2020. Dati estratti il 23 luglio 2026 dal corpus `results_queries_osservatorio.checked.categorized.csv` (3.922 record, 78 query, OpenAlex + Crossref). Screening di pertinenza e codifica assistiti da modello linguistico su schema a priori (8 metodi × 10 temi); modelli/costrutti estratti per keyword su 259 abstract; sotto-insieme italiano (n=95) individuato da rivista/repository/lingua. Mappa delle scuole e delle associazioni integrata con il `REPORT_BIBLIOGRAFICO_INTEGRATO.md` e con il dataset dedicato agli autori italiani. Ricerca supplementare sulle riviste delle società pedagogiche condotta via **DOAJ** (1.472 record grezzi) con screening e categorizzazione tramite modello **DeepSeek** (64 contributi pertinenti, esportati in `contributi_societa_pedagogiche.csv`), dopo che il catalogo SBN (SRU) è risultato dismesso. Conteggi per tema/metodo eccedono i 286 studi per etichettatura multipla. Tutti i numeri sono riproducibili dai file di dati sorgente.
