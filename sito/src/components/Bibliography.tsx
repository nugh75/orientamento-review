import { useMemo, useState } from "react";
import { D } from "../data";
import { Pagination } from "./Pagination";
import { Linkify } from "./Linkify";
import { fmt } from "../lib/labels";

const PER_PAGE = 30;
const LETTERS = [..."ABCDEFGHIJKLMNOPQRSTUVWXYZ"];

export function Bibliography() {
  const [search, setSearch] = useState("");
  const [year, setYear] = useState("");
  const [group, setGroup] = useState("");
  const [letter, setLetter] = useState("");
  const [page, setPage] = useState(1);

  const years = useMemo(
    () =>
      [...new Set(D.bibliography.map((x) => x.year).filter(Boolean))].sort((a, b) =>
        b.localeCompare(a, "it", { numeric: true }),
      ),
    [],
  );
  const groups = useMemo(() => [...new Set(D.bibliography.map((x) => x.group))], []);

  const rows = useMemo(() => {
    const q = search.trim().toLowerCase();
    return D.bibliography.filter(
      (x) =>
        (!q || x.citation.toLowerCase().includes(q)) &&
        (!year || x.year === year) &&
        (!group || x.group === group) &&
        (!letter || x.authors.toUpperCase().startsWith(letter)),
    );
  }, [search, year, group, letter]);

  const pages = Math.max(1, Math.ceil(rows.length / PER_PAGE));
  const current = Math.min(page, pages);
  const slice = rows.slice((current - 1) * PER_PAGE, current * PER_PAGE);

  const reset = () => {
    setSearch("");
    setYear("");
    setGroup("");
    setLetter("");
    setPage(1);
  };

  return (
    <section className="section">
      <div className="section-heading">
        <p className="eyebrow">Riferimenti collegati</p>
        <h2>Bibliografia interattiva</h2>
        <p>
          {fmt.format(D.bibliography.length)} riferimenti, con collegamento diretto alla fonte
          quando disponibile e ricerca bibliografica negli altri casi.
        </p>
      </div>

      <div className="bib-tools">
        <input
          type="search"
          placeholder="Autore, titolo, rivista, anno…"
          aria-label="Cerca nella bibliografia"
          value={search}
          onChange={(e) => {
            setSearch(e.target.value);
            setPage(1);
          }}
        />
        <select
          aria-label="Anno"
          value={year}
          onChange={(e) => {
            setYear(e.target.value);
            setPage(1);
          }}
        >
          <option value="">Tutti gli anni</option>
          {years.map((y) => (
            <option key={y} value={y}>
              {y}
            </option>
          ))}
        </select>
        <select
          aria-label="Sezione"
          value={group}
          onChange={(e) => {
            setGroup(e.target.value);
            setPage(1);
          }}
        >
          <option value="">Tutte le sezioni</option>
          {groups.map((g) => (
            <option key={g} value={g}>
              {g}
            </option>
          ))}
        </select>
        <button className="btn-secondary btn-small" onClick={reset}>
          Azzera filtri
        </button>
        <p className="tools-count">
          <strong>{fmt.format(rows.length)}</strong> riferimenti
        </p>
      </div>

      <div className="alphabet-filter" aria-label="Filtro alfabetico">
        <button className={letter === "" ? "active" : ""} onClick={() => setLetter("")}>
          Tutti
        </button>
        {LETTERS.map((l) => (
          <button
            key={l}
            className={letter === l ? "active" : ""}
            onClick={() => {
              setLetter(l);
              setPage(1);
            }}
          >
            {l}
          </button>
        ))}
      </div>

      <div className="results-toolbar">
        <span>
          Pagina {current} di {pages}
        </span>
        <a href="data/bibliografia_con_link.csv" download>
          Scarica CSV ↓
        </a>
      </div>

      {slice.length === 0 ? (
        <p className="empty-state">Nessun riferimento corrisponde ai filtri.</p>
      ) : (
        <div className="publication-list">
          {slice.map((x) => (
            <article key={x.id}>
              <span className="pub-index">{x.id}</span>
              <div>
                <p>
                  <Linkify text={x.citation} />
                </p>
                <div>
                  <span className="badge-tag badge-navy">{x.year || "s.d."}</span>
                  <span className="badge-tag badge-neutral">{x.group}</span>
                  <span className="badge-tag badge-gold">{x.linkType}</span>
                </div>
              </div>
              <a className="pub-arrow" href={x.url} target="_blank" rel="noopener" aria-label={`Apri: ${x.title}`}>
                ↗
              </a>
            </article>
          ))}
        </div>
      )}

      <Pagination current={current} total={pages} onChange={setPage} />
    </section>
  );
}
