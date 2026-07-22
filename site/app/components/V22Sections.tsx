/** Sezioni visibili solo nella versione 2.2 (storico): panoramica, disegno della ricerca, chiavi di lettura. */
export function V22Sections() {
  return (
    <>
      <section className="results section" id="panoramica-v22">
        <div className="result-cards">
          <article>
            <strong>71 (+81,4%)</strong>
            <span>pubblicazioni incluse</span>
            <small>Produzione italiana deduplicata (2018–2025): incremento della media annua da 6,8 a 12,3 pub/anno</small>
          </article>
          <article>
            <strong>12 fonti</strong>
            <span>letteratura grigia</span>
            <small>Documenti normativi, circolari ministeriali, linee guida operative MIM e PTOF scolastici</small>
          </article>
          <article>
            <strong>16,2%</strong>
            <span>legame esplicito</span>
            <small>6 pubblicazioni su 37 post-decreto citano esplicitamente il D.M. 328/2022 o i suoi dispositivi</small>
          </article>
          <article>
            <strong>6 temi</strong>
            <span>mappa tematica</span>
            <small>Didattica orientativa, scuola-università, carriera/lavoro, inclusione, e-Portfolio, linee guida</small>
          </article>
        </div>
      </section>

      <section className="method section" id="metodologia-v22">
        <div className="section-heading">
          <p className="eyebrow">Disegno della ricerca (v2.2)</p>
          <h2>Due corpus per una lettura più rigorosa</h2>
          <p>Mappatura sistematica della produzione italiana integrata da analisi bibliometrica pre e post D.M. 328/2022.</p>
        </div>
        <div className="corpus-grid" id="corpus-v22">
          <article>
            <span>Corpus A</span>
            <h3>Produzione tematica generale</h3>
            <p>Orientamento scolastico, formativo e universitario; didattica e competenze orientative; career education nel contesto italiano.</p>
          </article>
          <article>
            <span>Corpus B</span>
            <h3>Ricezione della riforma</h3>
            <p>Contributi che citano il decreto o affrontano tutor, orientatore, moduli di 30h, E-Portfolio, piattaforma Unica e progetto di vita.</p>
          </article>
        </div>
        <div className="window-note">
          <strong>Confronto principale</strong>
          <span>2020–2022</span><i>rispetto a</i><span>2023–2025</span>
          <small>con il 2023 verificato anche come anno di transizione</small>
        </div>
      </section>

      <section className="reading-keys section">
        <div className="section-label">Chiavi di lettura v2.2</div>
        <div>
          <h2>Come sono stati letti i risultati nel report v2.2</h2>
          <div className="metric-grid">
            <article><span className="metric-index">01</span><h3>Volume annuale</h3><p>Conteggi e medie annue per tipologia documentale (articoli, libri, capitoli, atti).</p></article>
            <article><span className="metric-index">02</span><h3>Legame con la riforma</h3><p>Quota del 16,2% di contributi con collegamento esplicito al D.M. 328/2022.</p></article>
            <article><span className="metric-index">03</span><h3>Temi e contesti</h3><p>Didattica orientativa, tutor, inclusione, E-Portfolio e transizioni scolastiche.</p></article>
            <article><span className="metric-index">04</span><h3>Analisi di sensibilità</h3><p>2023 analizzato sia come post sia come transizione con fonti grigie separate.</p></article>
          </div>
        </div>
      </section>
    </>
  );
}
