import { useMemo, useState } from "react";
import { bibliography, greySources } from "../bibliography";
import { content, keyPublicationsV23, type Version } from "../content";

interface Props {
  version: Version;
}

/** Pubblicazioni chiave + bibliografia completa filtrabile + letteratura grigia. */
export function BibliographySections({ version }: Props) {
  const c = content[version];
  const [bibSearch, setBibSearch] = useState("");
  const [bibPeriod, setBibPeriod] = useState("tutti");
  const [bibYear, setBibYear] = useState("tutti");
  const [bibType, setBibType] = useState("tutti");
  const [bibPublisher, setBibPublisher] = useState("tutti");
  const [bibSort, setBibSort] = useState("anno-asc");

  const bibYearOptions = useMemo(() => [...new Set(bibliography.map(item => item.year))].sort((a, b) => a - b), []);
  const bibTypeOptions = useMemo(() => [...new Set(bibliography.map(item => item.type))].sort((a, b) => a.localeCompare(b, "it")), []);
  const bibPublisherOptions = useMemo(() => [...new Set(bibliography.map(item => item.publisher).filter((p): p is string => Boolean(p)))].sort((a, b) => a.localeCompare(b, "it")), []);

  const visibleBibliography = useMemo(() => bibliography.filter(item => {
    const q = bibSearch.toLowerCase();
    const matchesText = item.title.toLowerCase().includes(q) || (item.publisher || "").toLowerCase().includes(q) || (item.authors || "").toLowerCase().includes(q);
    const matchesPeriod = bibPeriod === "tutti" || (bibPeriod === "pre" ? item.year <= 2022 : item.year >= 2023);
    const matchesYear = bibYear === "tutti" || item.year === Number(bibYear);
    const matchesType = bibType === "tutti" || item.type === bibType;
    const matchesPublisher = bibPublisher === "tutti" || item.publisher === bibPublisher;
    return matchesText && matchesPeriod && matchesYear && matchesType && matchesPublisher;
  }).sort((a, b) => {
    const byAuthor = (dir: 1 | -1) => {
      if (!a.authors && !b.authors) return 0;
      if (!a.authors) return 1;
      if (!b.authors) return -1;
      return dir * a.authors.localeCompare(b.authors, "it");
    };
    switch (bibSort) {
      case "anno-desc": return b.year - a.year || byAuthor(1);
      case "autore-asc": return byAuthor(1) || a.year - b.year;
      case "autore-desc": return byAuthor(-1) || a.year - b.year;
      default: return a.year - b.year || byAuthor(1);
    }
  }), [bibSearch, bibPeriod, bibYear, bibType, bibPublisher, bibSort]);

  return (
    <>
      <section className="bibliography section">
        <div className="section-heading compact">
          <p className="eyebrow">Studi in evidenza</p>
          <h2>Pubblicazioni chiave sull'orientamento e sulla riforma</h2>
        </div>
        <div className="publication-list">
          {keyPublicationsV23.map(p => (
            <a href={p.href} target="_blank" rel="noreferrer" key={p.title}>
              <span>{p.year}</span>
              <div><h3>{p.title}</h3><p>{p.authors} · {p.kind}</p></div>
              <span className="pub-arrow" aria-hidden="true">↗</span>
            </a>
          ))}
        </div>
      </section>

      <section className="full-bibliography section" id="bibliografia">
        <div className="section-heading compact">
          <p className="eyebrow">Corpus bibliografico completo ({c.bibCountLabel})</p>
          <h2>Tutta la bibliografia dell'Osservatorio</h2>
          <p>{c.bibDescription}</p>
        </div>
        <div className="bib-tools" aria-label="Filtri della bibliografia">
          <label><span>Cerca per titolo, autore o fonte</span><input type="search" value={bibSearch} onChange={e => setBibSearch(e.target.value)} placeholder="Es. didattica orientativa" /></label>
          <label><span>Periodo</span><select value={bibPeriod} onChange={e => setBibPeriod(e.target.value)}><option value="tutti">Tutto il periodo</option><option value="pre">2018–2022</option><option value="post">2023–2025</option></select></label>
          <label><span>Anno</span><select value={bibYear} onChange={e => setBibYear(e.target.value)}><option value="tutti">Tutti gli anni</option>{bibYearOptions.map(y => <option key={y} value={y}>{y}</option>)}</select></label>
          <label><span>Tipologia</span><select value={bibType} onChange={e => setBibType(e.target.value)}><option value="tutti">Tutte le tipologie</option>{bibTypeOptions.map(t => <option key={t} value={t}>{t}</option>)}</select></label>
          <label><span>Rivista / editore</span><select value={bibPublisher} onChange={e => setBibPublisher(e.target.value)}><option value="tutti">Tutti</option>{bibPublisherOptions.map(p => <option key={p} value={p}>{p}</option>)}</select></label>
          <label><span>Ordina per</span><select value={bibSort} onChange={e => setBibSort(e.target.value)}><option value="anno-asc">Anno ↑</option><option value="anno-desc">Anno ↓</option><option value="autore-asc">Autore A–Z</option><option value="autore-desc">Autore Z–A</option></select></label>
          <p><strong>{visibleBibliography.length}</strong> risultati visualizzati</p>
        </div>
        <div className="complete-publication-list">
          {visibleBibliography.map((item, i) => (
            <a href={item.url || '#'} target="_blank" rel="noreferrer" key={`${item.year}-${item.title}-${i}`} className={item.doiWarning ? 'doi-warning' : undefined}>
              <span>{item.year}</span>
              <div>
                <h3>{item.title}{item.doiWarning ? ' ⚠' : ''}</h3>
                <p>{item.authors ? `${item.authors} · ` : ""}{item.type}{item.publisher ? ` · ${item.publisher}` : ""}{item.doi ? ` · DOI ${item.doi}` : ""}{item.reviewCategory === 'italian-study' ? ' · Studio italiano (review)' : item.reviewCategory === 'new-reference' ? ' · Nuovo riferimento' : item.reviewCategory === 'thematic-review' ? ' · Revisione tematica' : ""}</p>
                {item.doiWarning ? <small className="doi-warning-text">{item.doiWarning}</small> : null}
              </div>
              <span className="pub-arrow" aria-hidden="true">{item.url ? '↗' : ''}</span>
            </a>
          ))}
        </div>
        <details className="grey-bibliography">
          <summary><span>Letteratura grigia</span><strong>{greySources.length} fonti direttamente collegate alla riforma</strong></summary>
          <div>
            {greySources.map((item, i) => (
              <a href={item.url} target="_blank" rel="noreferrer" key={`${item.year}-${item.title}-${i}`}>
                <span>{item.year}</span>
                <div><h3>{item.title}</h3><p>{item.type}{item.publisher ? ` · ${item.publisher}` : ""}</p></div>
                <span className="pub-arrow" aria-hidden="true">↗</span>
              </a>
            ))}
          </div>
        </details>
      </section>
    </>
  );
}
