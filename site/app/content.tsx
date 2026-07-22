import type { ReactNode } from "react";

export type Version = "2.3" | "2.2";

export interface NavLink {
  href: string;
  label: string;
}

export interface SourceItem {
  type: string;
  detail: string;
}

export interface ComparisonCard {
  tag: string;
  title: string;
  body: ReactNode;
}

/** Contenuti che cambiano tra la versione 2.3 (integrata) e la 2.2 (storica). */
export interface VersionContent {
  years: number[];
  annual: number[];
  chartMax: number;
  navLinks: NavLink[];
  reportHref: string;
  reportLabel: string;
  heroTitle: string;
  heroLead: string;
  heroCtaHref: string;
  mapLabels: [string, string, string];
  corpusStatus: string;
  productionLabel: string;
  productionTitle: string;
  productionLead: string;
  productionBody: string;
  chartTitle: string;
  chartSubtitle: string;
  chartAvgPre: string;
  chartAvgPost: string;
  comparisonCards: ComparisonCard[];
  sources: SourceItem[];
  sourcesHeadingSuffix: string;
  registerCorpusCount: string;
  registerCorpusDetail: string;
  bibCountLabel: string;
  bibDescription: string;
  footerDetail: string;
}

export const content: Record<Version, VersionContent> = {
  "2.3": {
    years: [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026],
    annual: [6, 11, 6, 12, 7, 17, 20, 21, 5], // 105 items (Corpus Integrato)
    chartMax: 21,
    navLinks: [
      { href: "#guida-numeri", label: "Le 4 Aree" },
      { href: "#revisione-tematica", label: "Revisione tematica" },
      { href: "#metodologia", label: "Metodologia" },
      { href: "#costrutti", label: "Costrutti" },
      { href: "#produzione", label: "Produzione" },
      { href: "#dati", label: "Download" },
      { href: "#bibliografia", label: "Bibliografia" },
    ],
    reportHref: "/Rapporto_Master_Unificato_Orientamento.pdf",
    reportLabel: "Rapporto Master",
    heroTitle: "Le pubblicazioni sull'orientamento e le evidenze di efficacia (2018–2026)",
    heroLead:
      "Sintesi integrata dell'intero corpus di 105 contributi: (1) Ricerca Internazionale (46 studi controllati/RCT), (2) Ricerca Italiana (24 studi primari), (3) Mappa della Produzione Editoriale e Normativa Italiana (71 pub) e (4) Revisione Tematica su competenze, IA e sostenibilità (878 contributi mappati).",
    heroCtaHref: "#guida-numeri",
    mapLabels: ["studio 1", "studio 2", "studio 3"],
    corpusStatus: "integrato (105 pub)",
    productionLabel: "Corpus Integrato Italiano (105 Contributi)",
    productionTitle: "Produzione scientifica ed empirica italiana in forte crescita (+130,2%)",
    productionLead:
      "Sul corpus integrato (105 contributi), la media annua della produzione scientifica ed empirica passa da 8,40 (2018–2022) a 19,33 (2023–2025) dopo il D.M. 328/2022.",
    productionBody:
      "L'adozione delle Linee guida con il D.M. 328/2022 ha stimolato un'accelerazione sia della produzione saggistico-editoriale (71 pubblicazioni) sia delle indagini empiriche condotte nelle scuole ed università italiane (24 studi primari). Sul totale di 58 contributi integrati nel triennio post-decreto (2023–2025), 9 contributi (15,5%) richiamano direttamente il D.M. 328, il PNRR o i ruoli tutor/orientatore nei metadati (e fino a 13 contributi, 22,4%, includendo e-Portfolio e tutorato), mentre la maggioranza (77,6%–84,5%) affronta l'orientamento da una prospettiva pedagogica ed empirica generale.",
    chartTitle: "Produzione scientifica ed empirica per anno (2018–2026)",
    chartSubtitle: "Corpus integrato dell'Osservatorio: 105 contributi (71 rapid map + 34 della review PRISMA)",
    chartAvgPre: "8,4",
    chartAvgPost: "19,3",
    comparisonCards: [
      {
        tag: "Area 1 · Ricerca Internazionale",
        title: "46 Studi Primari Controllati",
        body: "46 studi empirici internazionali selezionati su OpenAlex ed ERIC (2000–2026): 4 RCT e 38 controllati non randomizzati che dimostrano l'efficacia provata del Life Design.",
      },
      {
        tag: "Area 2 · Ricerca Italiana",
        title: "24 Studi Primari Italiani",
        body: "24 studi empirici condotti sul campo in scuole ed università italiane: 1 quasi-sperimentale controllato (Santilli et al. 2026), 4 misti, 4 psicometrici, 5 studi di caso, 5 correlazionali e 5 brief report.",
      },
      {
        tag: "Area 3 · Mappa Editoriale e Normativa",
        title: "42 → 58 contributi (+130,2%)",
        body: "42 contributi nei 5 anni pre-riforma (media 8,4/anno) vs 58 nei 3 anni post-riforma (media 19,3/anno): incremento della media annua del +130,2% (con 15,5%–22,4% di legame esplicito alla riforma D.M. 328/2022).",
      },
    ],
    sources: [
      { type: "Area 1: Ricerca Internazionale", detail: "46 studi primari inclusi (su 2.848 recuperati / 2.295 unici). Banche dati: OpenAlex ed ERIC (2000–2026). Disegni: 4 RCT e 38 controllati non randomizzati." },
      { type: "Area 2: Ricerca Italiana", detail: "24 studi primari italiani inclusi (su 374 unici recuperati). Banche dati: OpenAlex e Semantic Scholar (2020–2026). Analisi di qualità empirica e disegni." },
      { type: "Area 3: Mappa della Produzione Editoriale e Normativa", detail: "71 pubblicazioni incluse (su 146 esaminate) + 12 fonti grigie istituzionali. Banche dati: Crossref, OpenAlex, OPAC SBN, IRIS/DSpace (2018–2025)." },
      { type: "Corpus Integrato dell'Osservatorio", detail: "105 pubblicazioni accademiche totali (71 rapid map + 34 della review) + 12 fonti grigie + 94 DOI verificati (93 validi, 1 segnalato)." },
    ],
    sourcesHeadingSuffix: "Integrato",
    registerCorpusCount: "105",
    registerCorpusDetail: "71 dalla mappa rapid evidence + 34 dalla revisione sistematica integrata.",
    bibCountLabel: "138 riferimenti",
    bibDescription:
      "Comprende le 71 pubblicazioni della rapid evidence map, le 34 pubblicazioni e riferimenti dalle due revisioni sistematiche PRISMA 2020 e le 33 fonti del nucleo narrativo della revisione sistematica tematica (competenze, transizioni, IA e sostenibilità).",
    footerDetail: "105 pubblicazioni integrate + 878 mappate · 4 aree",
  },
  "2.2": {
    years: [2018, 2019, 2020, 2021, 2022, 2023, 2024, 2025],
    annual: [6, 11, 5, 9, 3, 13, 13, 11], // 71 items (Rapid Map)
    chartMax: 13,
    navLinks: [
      { href: "#metodologia-v22", label: "Metodologia" },
      { href: "#corpus-v22", label: "Corpus" },
      { href: "#analisi-v22", label: "Sintesi v2.2" },
      { href: "#dati", label: "Download" },
      { href: "#bibliografia", label: "Bibliografia" },
    ],
    reportHref: "/Rapporto_Mappa_Editoriale_Storico.pdf",
    reportLabel: "Rapporto v2.2",
    heroTitle: "Le pubblicazioni sull’orientamento prima e dopo il D.M. 328/2022",
    heroLead:
      "Rapid evidence map della produzione scientifica ed editoriale italiana prima e dopo il D.M. 328/2022 (71 pubblicazioni incluse e 12 fonti grigie).",
    heroCtaHref: "#produzione",
    mapLabels: ["fonti", "corpus", "analisi"],
    corpusStatus: "v2.2 storico (71 pub)",
    productionLabel: "Mappa Editoriale Italiana (2018–2025)",
    productionTitle: "Produzione scientifica italiana in forte crescita (+81,4%)",
    productionLead:
      "La media annua passa da 6,8 pubblicazioni nel periodo 2018–2022 a 12,3 nel periodo 2023–2025 post D.M. 328/2022.",
    productionBody:
      "L'adozione delle Linee guida con il D.M. 328 del 22 dicembre 2022 (riforma PNRR 1.4) è stata seguita da un'accelerazione della produzione scientifica ed editoriale italiana. Tuttavia, solo 6 pubblicazioni su 37 (16,2%) richiamano esplicitamente il decreto nel titolo o metadati, evidenziando che l'espansione riguarda il campo in senso ampio.",
    chartTitle: "Pubblicazioni italiane per anno (2018–2025)",
    chartSubtitle: "Rapid evidence map: 71 contributi bibliografici deduplicati prima e dopo il D.M. 328/2022",
    chartAvgPre: "6,8",
    chartAvgPost: "12,3",
    comparisonCards: [
      {
        tag: "Finestra estesa (2018–2025)",
        title: "34 → 37 documenti (+81,4%)",
        body: "34 pubblicazioni nei 5 anni pre-riforma (6,8/anno) vs 37 nei 3 anni post-riforma (12,3/anno): variazione della media annua +81,4% (rapporto tra i tassi 1,81×).",
      },
      {
        tag: "Finestra simmetrica (2020–2025)",
        title: "+117,6% incremento",
        body: "Confrontando il triennio 2020–2022 (17 documenti, media 5,7) con il triennio 2023–2025 (37 documenti, media 12,3), l'aumento della media annua raggiunge il 117,6%.",
      },
      {
        tag: "Legame esplicito con la riforma",
        title: "16,2% dei contributi",
        body: "Soltanto 6 pubblicazioni su 37 citano direttamente il D.M. 328/2022 o i dispositivi (tutor, orientatore, E-Portfolio). Gli altri contributi affrontano il tema da una prospettiva generale.",
      },
    ],
    sources: [
      { type: "Articoli e atti", detail: "Scopus, Web of Science, ERIC, OpenAlex, Crossref e archivi delle riviste" },
      { type: "Libri e capitoli", detail: "OPAC SBN, WorldCat, Google Books, Crossref e cataloghi editoriali" },
      { type: "Ricerca e istituzioni", detail: "Repository universitari, MIM, INDIRE, INVALSI, INAPP, ANVUR e USR" },
      { type: "Letteratura grigia", detail: "Rapporti, tesi, atti, materiali professionali e documenti scolastici campionati" },
    ],
    sourcesHeadingSuffix: "v2.2 Storico",
    registerCorpusCount: "71",
    registerCorpusDetail: "Corpus deduplicato usato per la rapid evidence map v2.2.",
    bibCountLabel: "71 pubblicazioni",
    bibDescription: "Comprende le 71 pubblicazioni della rapid evidence map v2.2.",
    footerDetail: "71 pubblicazioni · Rapid Map",
  },
};

/* --- Dati condivisi tra le versioni --- */

export const versionSwitcherLabels: Record<Version, string> = {
  "2.3": "v2.3 Integrata (105 pub)",
  "2.2": "v2.2 Storico (71 pub)",
};

export const workflow = [
  ["01", "Identificazione", "Ricerca sistematica in fonti accademiche internazionali e nazionali (OpenAlex, ERIC, Semantic Scholar, Crossref, OPAC SBN)."],
  ["02", "Deduplicazione", "Deduplicazione per DOI, ISBN, URL canonico e confronto probabilistico di titolo, autore e anno di pubblicazione."],
  ["03", "Screening PRISMA", "Screening di titoli, abstract e testi completi secondo il protocollo PRISMA 2020 con tracciamento dei motivi di esclusione."],
  ["04", "Codifica e Qualità", "Valutazione della tipologia, dei costrutti indagati, del disegno di ricerca (RCT, controllato, correlazionale) e verifica DOI."],
  ["05", "Sintesi Integrata", "Integrazione dei conteggi editoriali ed empirici pre/post D.M. 328/2022 con le sintesi di efficacia e l'analisi qualitativa delle pratiche."],
];

export const constructsDetail = [
  {
    name: "Career Adaptability (7 studi)",
    desc: "Risorsa psicosociale per far fronte ai compiti di sviluppo e alle transizioni di carriera (Concern, Control, Curiosity, Confidence). Misurata prevalentemente con la scala CAAS (Career Adapt-Abilities Scale).",
    studies: "Santilli et al. (2020, 2026), Camussi et al. (2023), Parola et al. (2024), Di Fabio & Maree (2013), Magnano et al. (2021), Germani et al. (2025)."
  },
  {
    name: "Transizione Scuola-Università & Supporto (7 studi)",
    desc: "Efficacia dei percorsi di accompagnamento al passaggio secondaria-università, continuità educativa, riduzione del disorientamento ed engagement su piattaforme online (es. Orient@mente UNITO con 69.398 account; start@unito).",
    studies: "Barana et al. (2023), Floris et al. (2021), Guarnieri et al. (2024), De Maria & Montorsi (2023), Tavormina (2025), Ricchiardi & Lattanzi (2023), Santilli et al. (2026)."
  },
  {
    name: "Autoefficacia Decisionale di Carriera (5 studi)",
    desc: "Convinzione nelle proprie capacità di compiere con successo le attività necessarie per la scelta scolastico-professionale. Agisce come predittore dell'investimento formativo e come fattore protettivo contro l'intenzione di abbandono.",
    studies: "Di Maggio et al. (2020), Morelli et al. (2022), Magnano et al. (2021), Di Fabio & Maree (2013), Parola & Felaco (24)."
  },
  {
    name: "PCTO e Competenze Trasversali (4 studi)",
    desc: "Percorsi per le Competenze Trasversali e l'Orientamento. Sviluppo di risorse personali, curiosity, consapevolezza del ruolo lavorativo e circolarità tra teoria e prassi scolastica.",
    studies: "Fantinelli et al. (2024), Germani et al. (2025), Ricchiardi & Lattanzi (2023), Langiano et al. (2024)."
  },
  {
    name: "Life Design e Career Construction (4 studi)",
    desc: "Paradigma teorico (Savickas) che concepisce l'orientamento come costruzione attiva del sé, riflessività e progetto di vita, superando l'orientamento inteso come solo matching attitudinale.",
    studies: "Santilli et al. (2026), Camussi et al. (2023), Di Fabio & Maree (2013), Da Re (2024)."
  },
  {
    name: "Coraggio, Resilienza e Decent Work (3 studi)",
    desc: "Fattori psicologici di mediazione che sostengono la proattività, riducono l'ansia di scelta e promuovono la coscienza critica verso il lavoro dignitoso, prevenendo la dispersione scolastica (NEET 10,2%).",
    studies: "Magnano et al. (2021), Camussi et al. (2023), Santilli et al. (2026), Giannola (2024)."
  }
];

export const keyPublicationsV23 = [
  { year: 2026, title: "Life Design interventions in secondary school: a 6-month follow-up controlled study", authors: "Santilli S., Zucchini D., Valbusa I., Ginevra M. C., Tracey T., Nota L.", kind: "Studio quasi-sperimentale controllato (Area 2)", href: "https://doi.org/10.1002/jad.70113" },
  { year: 2025, title: "Guiding through teaching: guidance didactics in the national context", authors: "Bonin A., Da Re L.", kind: "Articolo (Area 3)", href: "https://doi.org/10.7346/-fei-XXIII-01-25_13" },
  { year: 2025, title: "Le attività di orientamento nelle scuole secondarie liguri: la voce di insegnanti orientatori, tutor e studenti", authors: "Parmigiani D., Nicchia E., Murgia E., Pario M.", kind: "Studio empirico (Area 2 & 3)", href: "https://ojs.pensamultimedia.it/index.php/siref/article/download/7620/6944" },
  { year: 2024, title: "Il valore inclusivo dell’orientamento nella Scuola e nell’Università", authors: "Montanari M., Travaglini A.", kind: "Articolo (Area 3)", href: "https://annali.unife.it/adfd/article/view/3022" },
  { year: 2024, title: "Orientare con la letteratura. La didattica orientativa con approccio narrativo", authors: "Giusti S., Molè M. A.", kind: "Libro (Area 3)", href: "https://www.francoangeli.it/Libro/Orientare-con-la-letteratura?Id=29360" },
  { year: 2024, title: "Orientamento educativo e professionale: teorie, pratiche e ricerche", authors: "Da Re L. (a cura di)", kind: "Libro (Area 3)", href: "https://www.pensamultimedia.it/libro/9791255680840" },
  { year: 2023, title: "Orientare e orientarsi. Una lettura critica delle Linee guida per l’orientamento", authors: "Margottini M.", kind: "Articolo (Area 3)", href: "https://doi.org/10.7346/PO-022023-24" },
  { year: 2021, title: "Self-assessment e orientamento universitario attivo su piattaforma digitale Orient@mente", authors: "Floris F. et al.", kind: "Studio empirico 69.398 studenti (Area 2)", href: "https://iris.uniroma3.it/handle/11590/379350" },
];

export const themes: [string, number][] = [
  ["Didattica orientativa e competenze", 30],
  ["Scuola–università e tutorato", 27],
  ["Carriera, lavoro e professioni", 20],
  ["Inclusione e progetto di vita", 10],
  ["Tecnologie ed e-Portfolio", 8],
  ["Linee guida e politiche", 4],
];

export const tensions: [string, string, string][] = [
  ["Curricolo o modulo", "Integrare l’orientamento nelle discipline ordinari", "Rischio che le 30 ore si riducano a un contenitore o adempimento formale"],
  ["Persona o mercato", "Sostenere progetto di vita, riflessività e capacità di scelta", "Rischio di subordinare la formazione alle richieste immediate del lavoro"],
  ["Ruoli o collegialità", "Tutor e orientatore danno continuità coordinata", "Rischio di deresponsabilizzare il consiglio di classe con carichi ambigui"],
  ["Portfolio o procedura", "Traccia riflessiva dello sviluppo personale e delle competenze", "Rischio di compilazione burocratica o vetrina prestazionale"],
  ["Personalizzazione o divari", "Adattare i sostegni ai bisogni individuali e speciali", "Rischio che senza risorse e reti si riproducano le disuguaglianze"],
];
