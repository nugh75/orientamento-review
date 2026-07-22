import { content, themes, tensions, type Version } from "../content";

interface Props {
  version: Version;
}

/** Sezioni comuni con contenuti version-dipendenti: produzione, grafico annuale, temi, sintesi qualitativa, fonti. */
export function ProductionSections({ version }: Props) {
  const c = content[version];
  return (
    <>
      <section className="production section" id="produzione">
        <div className="section-label">{c.productionLabel}</div>
        <div>
          <h2>{c.productionTitle}</h2>
          <p className="lead-text">{c.productionLead}</p>
          <p>{c.productionBody}</p>
        </div>
      </section>

      <section className="results section">
        <div className="chart-card" aria-label="Numero di pubblicazioni ed indagini empiriche incluse per anno">
          <div className="chart-title">
            <h3>{c.chartTitle}</h3>
            <p>{c.chartSubtitle}</p>
          </div>
          <div className="bar-chart">
            {c.annual.map((value, index) => {
              const yr = c.years[index];
              return (
                <div className={`bar-item ${yr >= 2023 ? "post" : "pre"}`} key={yr}>
                  <span className="bar-value">{value}</span>
                  <span className="bar-fill" style={{ height: `${(value / c.chartMax) * 100}%` }} />
                  <span className="bar-year">{yr}</span>
                </div>
              );
            })}
          </div>
          <div className="chart-legend">
            <span><span className="legend-dot pre-dot" />Prima delle Linee guida (2018–2022: media {c.chartAvgPre}/anno)</span>
            <span><span className="legend-dot post-dot" />Dopo le Linee guida (2023–2025: media {c.chartAvgPost}/anno)</span>
          </div>
        </div>

        <div className="comparison-grid">
          {c.comparisonCards.map((card) => (
            <article key={card.title}>
              <span>{card.tag}</span>
              <h3>{card.title}</h3>
              <p>{card.body}</p>
            </article>
          ))}
        </div>
      </section>

      <section className="themes section">
        <div className="section-label">Mappa tematica</div>
        <div>
          <h2>I 6 temi emergenti nella produzione italiana</h2>
          <div className="theme-list">
            {themes.map(([label, count]) => (
              <article key={label}>
                <div><h3>{label}</h3><span className="theme-count">{count}</span></div>
                <span className="theme-bar"><span className="theme-bar-fill" style={{ width: `${(count / 30) * 100}%` }} /></span>
              </article>
            ))}
          </div>
          <p className="theme-note">Classificazione multilabel: uno stesso contributo può concorrere a più categorie tematiche.</p>
        </div>
      </section>

      <section className="qualitative section" id="sintesi-qualitativa">
        <div className="section-heading">
          <p className="eyebrow">Sintesi qualitativa e tensioni della riforma</p>
          <h2>Una cornice pedagogica condivisa, tra potenzialità e criticità attuative</h2>
          <p>La letteratura esaminata converge sull'idea che l'orientamento debba essere un processo formativo continuo integrato nella didattica, ma evidenzia 5 tensioni attuative rilevanti.</p>
        </div>
        <div className="qual-lead">
          <article>
            <span>Convergenza pedagogica</span>
            <h3>Orientare significa insegnare a orientarsi</h3>
            <p>Didattica disciplinare orientante, riflessività, conoscenza di sé e progetto di vita sostituiscono la vecchia logica dell'intervento informativo di fine ciclo.</p>
          </article>
          <article>
            <span>Accelerazione istituzionale</span>
            <h3>Formalizzazione di ruoli e strumenti</h3>
            <p>Le Linee guida hanno reso centrali docente tutor e orientatore, moduli di 30 ore, E-Portfolio e piattaforma Unica, stimolando la riflessione professionale.</p>
          </article>
        </div>
        <div className="tension-grid">
          {tensions.map(([title, left, right], i) => (
            <article key={title}>
              <span className="tension-index">0{i + 1}</span>
              <h3>{title}</h3>
              <div>
                <p><strong>Opportunità</strong>{left}</p>
                <p><strong>Criticità</strong>{right}</p>
              </div>
            </article>
          ))}
        </div>
      </section>

      <section className="sources section">
        <div className="section-heading compact">
          <p className="eyebrow">Copertura documentale</p>
          <h2>Fonti accademiche e letteratura grigia consultate ({c.sourcesHeadingSuffix})</h2>
        </div>
        <div className="source-list">
          {c.sources.map((s, i) => <article key={s.type}><span>0{i + 1}</span><h3>{s.type}</h3><p>{s.detail}</p></article>)}
        </div>
      </section>
    </>
  );
}
