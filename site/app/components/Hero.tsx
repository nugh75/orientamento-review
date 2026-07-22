import { content, type Version } from "../content";

interface Props {
  version: Version;
}

export function Hero({ version }: Props) {
  const c = content[version];
  return (
    <section className="hero" id="inizio">
      <div className="hero-copy">
        <p className="eyebrow">OSSERVATORIO LINEE GUIDA PER L'ORIENTAMENTO</p>
        <h1>{c.heroTitle}</h1>
        <span className="gold-rule" aria-hidden="true" />
        <p className="hero-lead">{c.heroLead}</p>
        <a className="btn-primary" href={c.heroCtaHref}><span aria-hidden="true">→</span> Esplora i dati</a>
      </div>
      <div className="research-map" aria-label="Rappresentazione del percorso tra fonti, analisi e orientamento">
        <div className="arc arc-one" /><div className="arc arc-two" /><div className="arc arc-three" />
        <div className="compass">
          <span className="needle needle-main" />
          <span className="needle needle-gold" />
          <span className="compass-hub" />
        </div>
        <div className="route route-a" /><div className="route route-b" />
        <span className="node n1" /><span className="node n2" /><span className="node n3" /><span className="node n4" />
        <span className="map-label label-a">{c.mapLabels[0]}</span>
        <span className="map-label label-b">{c.mapLabels[1]}</span>
        <span className="map-label label-c">{c.mapLabels[2]}</span>
      </div>
      <div className="timeline" aria-label="Periodo di osservazione dal 2018 al 2026">
        <div className="year-row">
          {c.years.map((year) => (
            <div key={year} className={`year ${year === 2022 ? "turn" : ""}`}>
              <span>{year}</span>
              <span className="year-dot" />
              {year === 2022 && <span className="dm-label">D.M. 328/2022</span>}
            </div>
          ))}
        </div>
        <div className="period-row"><span>Pre 2018–2022</span><span>Post 2023–2026</span></div>
        <p className="corpus-status complete"><span className="status-dot" /> Corpus {c.corpusStatus} aggiornato al 21 luglio 2026</p>
      </div>
    </section>
  );
}
