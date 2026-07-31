import { D, FIGURES } from "../data";
import { fmt } from "../lib/labels";
import { useEdizione } from "../lib/edizione";
import type { ViewName } from "../types";

// Stadi del funnel di selezione: dai record grezzi all’evidenza analizzata.
// I valori coincidono con D.metrics; i 2.107 record sottoposti a screening sono
// documentati nella sintesi esecutiva del rapporto.
const metric = (label: string, fallback: number) =>
  D.metrics.find((m) => m.label === label)?.value ?? fallback;

const FUNNEL = [
  {
    label: "Record identificati",
    note: "mappa sistematica generale",
    value: metric("Record identificati", 3922),
  },
  { label: "Record unici", note: "sottoposti a screening", value: 2107 },
  { label: "Studi inclusi", note: "corpus generale", value: metric("Studi inclusi", 286) },
  {
    label: "Alta pertinenza",
    note: "sottoinsieme analitico",
    value: metric("Alta pertinenza", 118),
  },
  {
    label: "Analisi approfondita",
    note: "43 italiani · 51 internazionali",
    value: metric("Analisi approfondita", 94),
    gold: true,
  },
];
const FUNNEL_MAX = FUNNEL[0].value;

const TABLES_COUNT = D.meta.reportTableCount;

const KPIS = [
  {
    value: fmt.format(D.meta.studyCount),
    label: "Studi validati",
    note: "Corpus master deduplicato",
  },
  {
    value: fmt.format(D.queries.length),
    label: "Query eseguite",
    note: "Cinque canali di ricerca",
  },
  {
    value: `${TABLES_COUNT} + ${FIGURES.figures.length}`,
    label: "Tabelle e figure",
    note: "Nel rapporto integrale",
  },
  {
    value: fmt.format(D.bibliography.length),
    label: "Riferimenti collegati",
    note: "Riferimenti del dataset e integrazioni manuali",
  },
];

const BAR_COLORS = ["--navy", "--slate", "--blue-light", "--gold"];

const PATHS: { view: ViewName; title: string; text: string }[] = [
  {
    view: "report",
    title: "Rapporto integrale",
    text: `Sintesi esecutiva, metodi, risultati e discussione, con ${TABLES_COUNT} tabelle e ${FIGURES.figures.length} figure.`,
  },
  {
    view: "dashboard",
    title: "Grafici interattivi",
    text: "Otto visualizzazioni: filoni, metodi, produzione italiana, copertura normativa.",
  },
  {
    view: "tables",
    title: "Tabelle dei dati",
    text: "Quattordici dataset con ordinamento, filtri ed esportazione in CSV.",
  },
  {
    view: "bibliography",
    title: "Bibliografia",
    text: `${fmt.format(D.bibliography.length)} riferimenti con collegamento diretto alla fonte quando disponibile.`,
  },
];

export function Home({ go }: { go: (view: ViewName) => void }) {
  const edizione = useEdizione();
  const areas = D.evidenceAreas
    .map((a) => ({
      label: String(a["Area"] ?? ""),
      value: parseInt(String(a["Ampiezza"] ?? "0"), 10) || 0,
    }))
    .sort((a, b) => b.value - a.value);
  const maxArea = Math.max(...areas.map((a) => a.value), 1);

  return (
    <>
      <section className="hero">
        <div>
          <p className="eyebrow eyebrow--on-dark">Mappa sistematica delle evidenze</p>
          <h1>
            Che cosa dice la letteratura sull’<em>orientamento</em>.
          </h1>
          <p className="hero-lead">
            {fmt.format(D.meta.studyCount)} studi validati, {metric("Analisi approfondita", 94)}{" "}
            analisi approfondite e {fmt.format(D.bibliography.length)} riferimenti collegati: il
            rapporto, i grafici e le tabelle della ricerca sul D.M. 328/2022 in un’unica
            interfaccia.
          </p>
          <div className="hero-cta">
            <button className="btn-primary" onClick={() => go("report")}>
              Apri il rapporto <span aria-hidden="true">→</span>
            </button>
            {edizione && (
              <a className="btn-ghost" href={`downloads/${edizione.pdf}`} download>
                Scarica il PDF
              </a>
            )}
          </div>
        </div>

        <div className="funnel" role="img" aria-label="Flusso di selezione del corpus">
          {FUNNEL.map((s) => (
            <div className={`f-stage${s.gold ? " gold" : ""}`} key={s.label}>
              <span className="f-num">{fmt.format(s.value)}</span>
              <span className="f-bar">
                <i
                  style={
                    { "--w": `${Math.max(6.5, (s.value / FUNNEL_MAX) * 100)}%` } as React.CSSProperties
                  }
                />
              </span>
              <span className="f-lbl">
                <b>{s.label}</b> · {s.note}
              </span>
            </div>
          ))}
          <p className="funnel-cap">
            Dai record identificati al corpus analizzato · edizione del {D.meta.edition}
          </p>
        </div>
      </section>

      <section className="kpis" aria-label="Indicatori principali">
        <div className="kpis-grid">
          {KPIS.map((k) => (
            <div className="kpi" key={k.label}>
              <b>{k.value}</b>
              <span>{k.label}</span>
              <small>{k.note}</small>
            </div>
          ))}
        </div>
      </section>

      <section className="section">
        <div className="section-heading">
          <p className="eyebrow">Approfondimento internazionale</p>
          <h2>Aree di esito</h2>
          <p>
            Numero di studi associati a ciascuna area; le categorie possono sovrapporsi. Gli
            esiti riportati sono in prevalenza autoriferiti e rilevati a breve termine: una
            lettura aggregata della direzione degli effetti non sarebbe sostenibile.
          </p>
        </div>
        <div className="areas">
          {areas.map((a, i) => (
            <div className="area" key={a.label}>
              <b>{a.label}</b>
              <output>{a.value}</output>
              <span className="track">
                <i
                  style={
                    {
                      "--w": `${(a.value / maxArea) * 100}%`,
                      "--bar": `var(${BAR_COLORS[i % BAR_COLORS.length]})`,
                    } as React.CSSProperties
                  }
                />
              </span>
            </div>
          ))}
        </div>
      </section>

      <section className="pull">
        <blockquote>
          <p>
            <strong>Dalla sintesi.</strong> I dispositivi della riforma trovano riscontri nella
            letteratura sull’orientamento formativo, ma non dispongono ancora di una valutazione
            nazionale e longitudinale degli esiti.
          </p>
          <cite>Sintesi esecutiva · Rapporto {D.meta.version}</cite>
        </blockquote>
      </section>

      <section className="section">
        <div className="section-heading compact">
          <p className="eyebrow">Percorsi di consultazione</p>
          <h2>Dove andare</h2>
          <p>
            Quattro modi di entrare nella stessa edizione: dal documento ai dati grezzi.
          </p>
        </div>
        <div className="paths">
          {PATHS.map((p, i) => (
            <button className="path" key={p.view} onClick={() => go(p.view)}>
              <span className="idx">{String(i + 1).padStart(2, "0")}</span>
              <span>
                <span className="path-title">{p.title}</span>
                <span className="path-text">{p.text}</span>
              </span>
              <span className="go" aria-hidden="true">
                →
              </span>
            </button>
          ))}
        </div>
      </section>
    </>
  );
}
