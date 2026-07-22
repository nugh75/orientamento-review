import { useMemo, useState } from "react";
import { content, type Version } from "../content";
import { searchQueries } from "../queries";

interface Props {
  version: Version;
}

/** Sezione dati: riepilogo, download PDF/CSV e registro interattivo delle 24 operazioni di ricerca. */
export function RegisterSection({ version }: Props) {
  const c = content[version];
  const [querySearch, setQuerySearch] = useState("");
  const [querySource, setQuerySource] = useState("tutti");

  const querySourceOptions = useMemo(() => [...new Set(searchQueries.map(q => q.source))].sort((a, b) => a.localeCompare(b, "it")), []);

  const visibleQueries = useMemo(() => searchQueries.filter(q => {
    const qText = querySearch.toLowerCase();
    const matchText = q.query.toLowerCase().includes(qText) || q.id.toLowerCase().includes(qText) || q.notes.toLowerCase().includes(qText) || q.filters.toLowerCase().includes(qText);
    const matchSource = querySource === "tutti" || q.source === querySource;
    return matchText && matchSource;
  }), [querySearch, querySource]);

  return (
    <section className="research-register section" id="dati">
      <div className="section-heading compact">
        <p className="eyebrow">Dati e materiali consultabili</p>
        <h2>Ricerche, dataset CSV e rapporti PDF scaricabili</h2>
        <p>Tutte le interrogazioni, il registro delle ricerche, i dataset CSV ed i rapporti integrali in PDF sono liberamente consultabili e scaricabili.</p>
      </div>
      <div className="register-summary">
        <article><strong>24</strong><h3>operazioni documentate</h3><p>8 query Crossref, 8 OpenAlex, 6 tentativi Google Books e 2 procedure manuali.</p></article>
        <article><strong>384</strong><h3>occorrenze query–risultato</h3><p>Lo stesso documento può comparire più volte se recuperato da interrogazioni diverse.</p></article>
        <article><strong>{c.registerCorpusCount}</strong><h3>pubblicazioni nel corpus</h3><p>{c.registerCorpusDetail}</p></article>
      </div>
      <div className="download-grid">
        <a className="report-download" href="/Rapporto_Master_Unificato_Orientamento.pdf" download>
          <span>PDF · RAPPORTO MASTER · STUDI 1–3</span>
          <h3>Rapporto Master Unificato — I 3 Studi della Ricerca sull'Orientamento</h3>
          <p>Sintesi esecutiva dei tre studi con i rapporti integrali in appendice: Review sistematica integrata (App. A), Studio 2 · Ricerca Italiana (App. B) e Studio 3 · Mappa Editoriale e Normativa (App. C).</p>
          <span className="file-meta">114 pagine · 554 KB</span>
          <span className="download-cta">Scarica il Rapporto Master PDF ↓</span>
        </a>
        <a href="/review_sistematica_completa.pdf" download>
          <span>PDF · SINTESI STUDI 1–3</span>
          <h3>Review Sistematica Integrata — Evidenza Internazionale e Contesto Italiano</h3>
          <p>Sintesi di due revisioni sistematiche PRISMA 2020: evidenza internazionale 2000–2026 (46 studi primari controllati/RCT su Life Design e Career Construction) e contesto italiano, con verifica bibliografica di 94 DOI.</p>
          <span className="file-meta">15 pagine · 96 KB</span>
          <span className="download-cta">Scarica la Review integrata ↓</span>
        </a>
        <a href="/Rapporto_Ricerca_Internazionale.pdf" download>
          <span>PDF · STUDIO 1 · RICERCA INTERNAZIONALE</span>
          <h3>Studio 1 — Ricerca Internazionale: che cosa funziona</h3>
          <p>Revisione sistematica PRISMA 2020 dell'evidenza internazionale 2000–2026: 46 studi primari (4 RCT, 38 controllati) sull'efficacia degli interventi di Life Design e Career Construction (OpenAlex ed ERIC).</p>
          <span className="file-meta">8 pagine · 58 KB</span>
          <span className="download-cta">Scarica il PDF Ricerca Internazionale ↓</span>
        </a>
        <a href="/Rapporto_Ricerca_Italiana.pdf" download>
          <span>PDF · STUDIO 2 · RICERCA ITALIANA</span>
          <h3>Studio 2 — Ricerca Empirica Italiana: lo stato della ricerca sul campo</h3>
          <p>Analisi metodologica dettagliata dei 24 studi primari condotti nelle scuole ed università italiane tra il 2020 ed il 2026 (OpenAlex e Semantic Scholar REVISED).</p>
          <span className="file-meta">83 pagine · 344 KB</span>
          <span className="download-cta">Scarica il PDF Ricerca Italiana ↓</span>
        </a>
        <a href="/Rapporto_Mappa_Editoriale.pdf" download>
          <span>PDF · STUDIO 3 · MAPPA EDITORIALE</span>
          <h3>Studio 3 — Mappa Editoriale e Normativa: la risposta della letteratura alla riforma</h3>
          <p>Analisi bibliometrica ed editoriale sulla reattività della pubblicistica italiana prima e dopo il D.M. 328/2022 (71 pubblicazioni + 12 fonti grigie, audit 94 DOI).</p>
          <span className="file-meta">12 pagine · 77 KB</span>
          <span className="download-cta">Scarica il PDF Mappa Editoriale ↓</span>
        </a>
        <a href="/Revisione_Sistematica_Orientamento.pdf" download>
          <span>PDF · AREA 4 · REVISIONE TEMATICA</span>
          <h3>Area 4 — Revisione Sistematica Tematica: Competenze, Transizioni, IA e Sostenibilità</h3>
          <p>Revisione sistematica della letteratura con mappatura delle evidenze e sintesi narrativa: 878 contributi mappati su OpenAlex, Semantic Scholar, Crossref e CORE, con un nucleo di sintesi verificato di 36 fonti e 57 query documentate.</p>
          <span className="file-meta">24 pagine · 126 KB</span>
          <span className="download-cta">Scarica la Revisione Tematica ↓</span>
        </a>
        <a href="/Rapporto_Mappa_Editoriale_Storico.pdf" download>
          <span>PDF · STORICO</span>
          <h3>Rapporto Storico — Mappa Editoriale Precedente</h3>
          <p>Edizione precedente del report dell'Osservatorio pubblicata prima dell'integrazione delle due revisioni sistematiche PRISMA 2020.</p>
          <span className="file-meta">31 pagine · 202 KB</span>
          <span className="download-cta">Scarica il PDF storico ↓</span>
        </a>
        <a href="/registro_ricerche_effettive_orientamento.csv" download>
          <span>CSV DATASET 1</span>
          <h3>Dataset Query Eseguite — Registro delle 24 Operazioni di Ricerca</h3>
          <p>Stringhe di ricerca, filtri per banca dati, date ed esiti di replicabilità per tutte le 24 interrogazioni bibliografiche.</p>
          <span className="download-cta">Scarica CSV ↓</span>
        </a>
        <a href="/risultati_per_query_orientamento.csv" download>
          <span>CSV DATASET 2</span>
          <h3>Dataset Risultati Grezzi — 384 Occorrenze Query–Risultato</h3>
          <p>Dati grezzi di estrazione per ciascuna interrogazione (384 record inclusi i duplicati prima della deduplicazione).</p>
          <span className="download-cta">Scarica CSV ↓</span>
        </a>
        <a href="/bibliografia_selezionata_orientamento.csv" download>
          <span>CSV DATASET 3</span>
          <h3>Dataset Corpus Bibliografico — 71 Contributi della Mappa Editoriale</h3>
          <p>Database strutturato dei 71 contributi della Rapid Map con DOI, URL, tipo di pubblicazione e legame con la riforma D.M. 328/2022.</p>
          <span className="download-cta">Scarica CSV ↓</span>
        </a>
      </div>

      {/* Registro interattivo delle 24 operazioni di ricerca (CSV 1) */}
      <div className="register-card">
        <div className="register-card-header">
          <span className="register-card-badge">Trasparenza & Replicabilità Metodologica</span>
          <h3>Registro delle 24 Operazioni di Ricerca Bibliografica (Dataset CSV 1)</h3>
          <p>Visualizzazione completa ed interattiva di tutte le 24 interrogazioni eseguite sulle banche dati (Crossref, OpenAlex, Google Books e integrazioni manuali) con parametri, esiti e note di trasparenza.</p>
        </div>

        <div className="register-filters">
          <label>
            <span>Cerca per ID, stringa o note</span>
            <input type="search" value={querySearch} onChange={e => setQuerySearch(e.target.value)} placeholder="Es. orientamento scolastico" />
          </label>
          <label>
            <span>Banca dati / Fonte</span>
            <select value={querySource} onChange={e => setQuerySource(e.target.value)}>
              <option value="tutti">Tutte le fonti ({searchQueries.length})</option>
              {querySourceOptions.map(src => <option key={src} value={src}>{src}</option>)}
            </select>
          </label>
          <div className="filter-count">
            {visibleQueries.length} su {searchQueries.length} operazioni
          </div>
        </div>

        <div className="register-table-wrapper">
          <table className="register-table">
            <thead>
              <tr>
                <th>ID Ricerca</th>
                <th>Fonte</th>
                <th>Query Esatta / Stringa</th>
                <th>Pertinenti</th>
                <th>Candidati</th>
                <th>Stato Operazione</th>
                <th>Note di Trasparenza</th>
              </tr>
            </thead>
            <tbody>
              {visibleQueries.map((q) => (
                <tr key={q.id}>
                  <td className="reg-id">{q.id}</td>
                  <td>
                    <span className={`source-tag ${q.source.includes('Crossref') ? 'src-crossref' : q.source.includes('OpenAlex') ? 'src-openalex' : 'src-other'}`}>
                      {q.source}
                    </span>
                  </td>
                  <td className="reg-query">{q.query}</td>
                  <td className="reg-relevant">{q.relevantResults}</td>
                  <td className="reg-candidates">{q.totalCandidates}</td>
                  <td>
                    <span className={`reg-status ${q.status.includes('completata') ? 'complete' : 'failed'}`}>
                      {q.status}
                    </span>
                  </td>
                  <td className="reg-notes">{q.notes}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </section>
  );
}
