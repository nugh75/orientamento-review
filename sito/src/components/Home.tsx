import { D } from "../data";
import { fmt } from "../lib/labels";
import type { ViewName } from "../types";

const BAR_COLORS = ["--navy", "--slate", "--blue-light", "--gold"];

const KPIS = [
  { label: "Studi validati", value: 449, note: "Corpus master deduplicato" },
  { label: "Analisi approfondita", value: 94, note: "43 italiani · 51 internazionali" },
  { label: "Query eseguite", value: D.queries.length, note: "Cinque canali di ricerca" },
  {
    label: "Riferimenti collegati",
    value: D.bibliography.length,
    note: "Fonti e integrazioni verificate",
  },
];

const QUICK_LINKS: { view: ViewName; tag: string; title: string; text: string }[] = [
  {
    view: "report",
    tag: "Rapporto",
    title: "Documento integrale",
    text: "Sintesi esecutiva, metodi, risultati e discussione, con 26 tabelle e 18 figure.",
  },
  {
    view: "dashboard",
    tag: "Grafici",
    title: "Otto visualizzazioni",
    text: "Filoni, metodi, produzione italiana e copertura delle aree normative.",
  },
  {
    view: "tables",
    tag: "Tabelle",
    title: "Quattordici dataset",
    text: "Consultabili con ordinamento, filtri ed esportazione in CSV.",
  },
  {
    view: "bibliography",
    tag: "Bibliografia",
    title: `${D.bibliography.length} riferimenti`,
    text: "Collegamento diretto alla fonte quando disponibile.",
  },
];

export function Home({ go }: { go: (view: ViewName) => void }) {
  const areas = D.evidenceAreas.map((a) => ({
    label: String(a["Area"] ?? ""),
    value: parseInt(String(a["Ampiezza"] ?? "0"), 10) || 0,
  }));
  const maxArea = Math.max(...areas.map((a) => a.value), 1);

  return (
    <>
      <section className="hero">
        <div className="hero-copy">
          <p className="eyebrow">Osservatorio sull’orientamento · D.M. 328/2022</p>
          <h1>Mappa sistematica delle evidenze sull’orientamento</h1>
          <span className="gold-rule" />
          <p className="hero-lead">
            Rapporto accademico, corpus bibliografico, grafici interattivi e tabelle consultabili
            in un’unica interfaccia.
          </p>
          <div className="hero-actions">
            <button className="btn-primary" onClick={() => go("report")}>
              Apri il rapporto <span aria-hidden="true">→</span>
            </button>
            <a
              className="btn-secondary"
              href="downloads/review_orientamento_DM328_v37.pdf"
              download
            >
              Scarica il PDF
            </a>
          </div>
        </div>
        <aside className="hero-panel">
          <h2>Il corpus in sintesi</h2>
          <dl>
            {D.metrics.map((m) => (
              <div key={m.label}>
                <dt>
                  {m.label}
                  <small>{m.note}</small>
                </dt>
                <dd>{fmt.format(m.value)}</dd>
              </div>
            ))}
          </dl>
        </aside>
      </section>

      <section className="section">
        <div className="section-heading">
          <p className="eyebrow">Indicatori principali</p>
          <h2>Che cosa contiene questa edizione</h2>
          <p>
            Il corpus validato raccoglie 449 studi; novantaquattro sono stati sottoposti ad
            analisi approfondita.
          </p>
        </div>
        <div className="result-cards">
          {KPIS.map((k) => (
            <article key={k.label}>
              <strong>{fmt.format(k.value)}</strong>
              <span>{k.label}</span>
              <small>{k.note}</small>
            </article>
          ))}
        </div>
      </section>

      <section className="section section--pale">
        <div className="section-heading">
          <p className="eyebrow">Approfondimento internazionale</p>
          <h2>Aree di esito</h2>
          <p>
            Numero di studi associati a ciascuna area; le categorie possono sovrapporsi. La
            direzione è positiva nel breve periodo, con prevalenza di misure autoriferite.
          </p>
        </div>
        <div className="evidence-list">
          {areas.map((a, i) => (
            <div className="evidence-item" key={a.label}>
              <span className="evidence-title">{a.label}</span>
              <span className="evidence-track">
                <span
                  className="evidence-fill"
                  style={
                    {
                      "--value": `${(a.value / maxArea) * 100}%`,
                      "--bar-color": `var(${BAR_COLORS[i % BAR_COLORS.length]})`,
                    } as React.CSSProperties
                  }
                />
              </span>
              <span className="evidence-value">{a.value}</span>
            </div>
          ))}
        </div>
        <p className="window-note">
          <strong>Conclusione centrale.</strong> I dispositivi della riforma sono coerenti con un
          patrimonio scientifico consolidato, ma non dispongono ancora di una valutazione
          nazionale e longitudinale degli esiti.
        </p>
      </section>

      <section className="section">
        <div className="section-heading compact">
          <p className="eyebrow">Percorsi di consultazione</p>
          <h2>Dove andare</h2>
        </div>
        <div className="corpus-grid">
          {QUICK_LINKS.map((q) => (
            <article key={q.view} onClick={() => go(q.view)} role="presentation">
              <span>{q.tag}</span>
              <h3>{q.title}</h3>
              <p>{q.text}</p>
              <button className="btn-secondary btn-small" style={{ marginTop: 16 }}>
                Apri
              </button>
            </article>
          ))}
        </div>
      </section>
    </>
  );
}
