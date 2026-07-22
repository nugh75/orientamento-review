import { constructsDetail, workflow } from "../content";

/** Sezioni visibili solo nella versione 2.3: 3 Aree, metodologia PRISMA, costrutti. */
export function V23Sections() {
  return (
    <>
      <section className="results section" id="guida-numeri">
        <div className="section-heading compact">
          <p className="eyebrow">Guida ai dati dell'Osservatorio (Corpus Integrato 105 Contributi + 878 Mappati)</p>
          <h2>Le 4 Aree di Ricerca dell'Osservatorio</h2>
          <p>Per la massima trasparenza, i dati quantitativi del sito sono strutturati nelle quattro aree di ricerca nell'ordine logico di indagine:</p>
        </div>

        <div className="comparison-grid comparison-grid--four">
          <article className="pillar-1">
            <span>AREA 1 · RICERCA INTERNAZIONALE</span>
            <h3>Ricerca Internazionale</h3>
            <p><strong>Cosa misura:</strong> L'efficacia provata e misurata degli interventi di orientamento sullo sviluppo delle competenze di autorientamento (PRISMA 2020, 2000–2026).<br/>
            <strong>Numeri chiave:</strong> 46 studi primari inclusi (su 2.848 recuperati / 2.295 unici). Disegni: 4 RCT (randomizzati), 38 controllati non randomizzati. Certezza evidenze: 2 Alta, 40 Moderata, 4 Bassa.</p>
          </article>

          <article className="pillar-2">
            <span>AREA 2 · RICERCA ITALIANA</span>
            <h3>Ricerca Italiana</h3>
            <p><strong>Cosa misura:</strong> La qualità metodologica ed i costrutti della ricerca empirica condotta nelle scuole ed università italiane (PRISMA 2020, 2020–2026).<br/>
            <strong>Numeri chiave:</strong> 24 studi empirici italiani inclusi (su 374 unici da OpenAlex + Semantic Scholar). Disegni: 1 solo studio quasi-sperimentale controllato (Santilli et al. 2026), 0 RCT, 4 misti, 4 psicometrici, 5 studi di caso, 5 correlazionali, 5 brief report.</p>
          </article>

          <article className="pillar-3">
            <span>AREA 3 · MAPPA PRODUZIONE EDITORIALE E NORMATIVA</span>
            <h3>Mappa della Produzione Editoriale e Normativa Italiana</h3>
            <p><strong>Cosa misura:</strong> Volume, trend e reattività della saggistica ed editoria pedagogica italiana pre/post D.M. 328/2022 (2018–2025).<br/>
            <strong>Numeri chiave:</strong> 71 pubblicazioni incluse (su 146 record esaminati), 12 fonti grigie, media annua da 6,8 a 12,3 (+81,4%). Solo 6 pub (16,2%) citano esplicitamente il decreto nei metadati.</p>
          </article>

          <article className="pillar-4">
            <span>AREA 4 · REVISIONE TEMATICA</span>
            <h3>Competenze, Transizioni, IA e Sostenibilità</h3>
            <p><strong>Cosa misura:</strong> Le evidenze su competenze di carriera, autoregolazione, intelligenza artificiale e green guidance tramite mappatura sistematica e sintesi narrativa (2026).<br/>
            <strong>Numeri chiave:</strong> 878 contributi mappati (758 con DOI, 86,3%) su OpenAlex, Semantic Scholar, Crossref e CORE; 1.183 esclusioni registrate; nucleo di sintesi verificato di 36 fonti; 6 profili tematici e 57 query documentate.</p>
          </article>
        </div>

        <div className="data-card data-card--spaced">
          <div className="data-card-header">
            <span className="data-card-badge">Corpus Integrato Totale · Riconteggio Unificato</span>
            <span className="data-card-meta">105 Pubblicazioni Accademiche + 12 Fonti Grigie</span>
          </div>

          <div className="data-table-wrapper">
            <table className="data-table">
              <thead>
                <tr>
                  <th>Fase del Decreto</th>
                  <th>Finestra Temporale</th>
                  <th>Pubblicazioni Totali (N)</th>
                  <th>Ritmo Annuale (Media Pub/Anno)</th>
                  <th>Crescita Ritmo Annuale (%)</th>
                  <th>Legame con D.M. 328/2022</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td className="cell-strong">Pre-Decreto</td>
                  <td>2018–2022 (5 anni)</td>
                  <td className="cell-strong">42 contributi</td>
                  <td className="cell-strong">8,40 pub/anno</td>
                  <td className="cell-muted">Baseline di confronto</td>
                  <td className="cell-muted">— (precedente alla norma)</td>
                </tr>
                <tr>
                  <td className="cell-strong">Post-Decreto</td>
                  <td>2023–2025 (3 anni)</td>
                  <td className="cell-strong">58 contributi</td>
                  <td className="cell-strong">19,33 pub/anno</td>
                  <td className="cell-positive">+130,2% (ritmo annuo)</td>
                  <td>
                    <span className="badge-tag badge-positive">15,5% diretto (9 doc)</span>
                    <span className="badge-tag badge-neutral">22,4% sostanziale (13 doc)</span>
                  </td>
                </tr>
                <tr>
                  <td className="cell-strong">Completamento</td>
                  <td>2026 (in corso)</td>
                  <td className="cell-strong">5 contributi</td>
                  <td className="cell-muted">—</td>
                  <td className="cell-muted">—</td>
                  <td className="cell-muted">—</td>
                </tr>
                <tr className="total-row">
                  <td className="cell-strong">Totale Corpus Integrato</td>
                  <td className="cell-strong">2018–2026</td>
                  <td className="cell-strong">105 pub + 12 grigie</td>
                  <td className="cell-strong">11,67 pub/anno</td>
                  <td className="cell-positive">+130,2% (ritmo post vs pre)</td>
                  <td className="cell-strong">15,5% (9/58 diretto) · 22,4% (13/58 esteso)</td>
                </tr>
              </tbody>
            </table>
          </div>
          <div className="data-note">
            <strong>ℹ Nota chiarificatrice sul calcolo (+130,2%):</strong> L'incremento misura la variazione del <em>ritmo di pubblicazione annuale</em> (da 8,40 pub/anno nel quinquennio pre-decreto a 19,33 pub/anno nel triennio post-decreto). Poiché il periodo pre-decreto comprende 5 anni e quello post-decreto 3 anni, confrontare unicamente i volumi grezzi (42 vs 58) falserebbe la stima; il confronto omogeneo sulle medie annue dimostra che la produzione è più che raddoppiata (+130,2%).
          </div>
        </div>
      </section>

      <section className="qualitative section" id="metodologia">
        <div className="section-heading">
          <p className="eyebrow">Descrizione metodologica dettagliata</p>
          <h2>I protocolli di ricerca ed il flusso PRISMA 2020</h2>
          <p>Trasparenza sui criteri di selezione, sulle banche dati interrogate e sulla valutazione del rischio di bias nei tre corpora.</p>
        </div>

        <div className="qual-lead">
          <article>
            <span>Protocollo PRISMA 2020 (Aree 1 & 2)</span>
            <h3>Sintesi sistematica delle evidenze</h3>
            <p>Selezione dei contributi guidata dal modello PICO/PECO. Screening su due livelli (titolo/abstract e testo completo), estrazione dei dati e valutazione della certezza delle evidenze senza sintesi quantitativa meta-analitica a causa dell'eterogeneità dei campioni.</p>
          </article>
          <article>
            <span>Rapid Evidence Map (Area 3)</span>
            <h3>Mappatura della produzione editoriale</h3>
            <p>Ricerca bibliografica condotta su Crossref, OpenAlex, OPAC SBN e repository universitari (2018–2025). Deduplicazione probabilistica per titolo, autore e anno, con codifica multilabel dei 6 temi guida dell'orientamento.</p>
          </article>
        </div>

        <div className="method-findings">
          <div>
            <p className="eyebrow">Valutazione del Rischio di Bias e Certezza GRADE</p>
            <h3>Forte eterogeneità nei disegni empirici</h3>
            <p>La Ricerca Internazionale (Area 1) presenta una certezza in prevalenza moderata (40 studi su 46). La Ricerca Italiana (Area 2, 24 studi) evidenzia una certezza complessiva bassa a causa della quasi totale assenza di gruppi di controllo (presenti in 1 solo studio) e della prevalenza di campioni di comodo non rappresentativi.</p>
          </div>
          <div>
            <p className="eyebrow">Trasparenza Human-Led con supporto IA</p>
            <h3>Workflow supervisionato da ricercatori umani</h3>
            <p>La fase di screening ed estrazione della review REVISED ha impiegato l'infrastruttura Analisi+ con supporto di modelli linguistici (gemma3:27b, MiniMax M2, Claude Opus 4) per l'analisi dei full-text, con verifica umana su ogni proposta di inclusione/esclusione.</p>
          </div>
        </div>

        <div className="workflow section">
          <div className="section-heading compact"><p className="eyebrow">Flusso operativo</p><h2>I 5 passaggi del processo di ricerca</h2></div>
          <div className="steps">
            {workflow.map(([n, title, text]) => <article key={n}><span>{n}</span><h3>{title}</h3><p>{text}</p></article>)}
          </div>
        </div>
      </section>

      <section className="themes section" id="costrutti">
        <div className="section-label">Mappa dei costrutti</div>
        <div>
          <h2>I costrutti psicopedagogici indagati nella letteratura</h2>
          <p className="lead-text lead-text--spaced">Definizione operativa dei costrutti misurati negli studi empirici, strumenti di misura utilizzati e riferimenti degli studi italiani che li analizzano.</p>

          <div className="theme-list theme-list--single">
            {constructsDetail.map((c) => (
              <article key={c.name} className="construct-card">
                <h3>{c.name}</h3>
                <p>{c.desc}</p>
                <p className="construct-studies">Studi di riferimento: {c.studies}</p>
              </article>
            ))}
          </div>
        </div>
      </section>
    </>
  );
}
