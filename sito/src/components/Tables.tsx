import { useMemo, useState } from "react";
import { D } from "../data";
import { Pagination } from "./Pagination";
import { Linkify } from "./Linkify";
import { reportTables } from "../lib/reportTables";
import { useReport } from "../lib/reportSource";
import { columnLabel, displayValue, downloadCSV, fieldLabel, fmt } from "../lib/labels";
import type { Row } from "../types";

const PER_PAGE = 25;

interface TableConfig {
  key: string;
  tab: string;
  data: Row[];
  columns: string[];
  filters: string[];
}

const keys = (rows: Row[]) => Object.keys(rows[0] ?? {});

const CONFIGS: TableConfig[] = [
  {
    key: "studies",
    tab: "449 studi",
    data: D.studies,
    columns: [
      "#",
      "Titolo dello Studio",
      "Autori",
      "Anno",
      "Rivista / Fonte",
      "Rel",
      "Metodo",
      "Categorie Tematiche",
    ],
    filters: ["Anno", "Rel", "Metodo"],
  },
  {
    key: "queries",
    tab: "135 query",
    data: D.queries,
    columns: [
      "Gruppo",
      "#",
      "Motore",
      "Stringa della Query",
      "Max Risultati",
      "Anni",
      "Parametri / Filtri",
    ],
    filters: ["Gruppo", "Motore", "Anni"],
  },
  {
    key: "keyStudies",
    tab: "Studi chiave ricodificati",
    data: D.keyStudies,
    columns: keys(D.keyStudies),
    filters: [],
  },
  {
    key: "coverage",
    tab: "Aree D.M. 328",
    data: D.coverage,
    columns: keys(D.coverage),
    filters: ["Livello (0-3)", "Etichetta livello"],
  },
  {
    key: "journals",
    tab: "Riviste italiane",
    data: D.journals,
    columns: keys(D.journals),
    filters: [],
  },
  {
    key: "manualIntegrations",
    tab: "Integrazioni verificate",
    data: D.manualIntegrations,
    columns: keys(D.manualIntegrations),
    filters: ["Anno", "Stato nel corpus"],
  },
  {
    key: "volumes",
    tab: "Volumi per gruppo di ricerca",
    data: D.volumes,
    columns: keys(D.volumes),
    filters: [],
  },
  {
    key: "scores",
    tab: "Distribuzione dei punteggi",
    data: D.scores,
    columns: keys(D.scores),
    filters: [],
  },
  {
    key: "evidenceAreas",
    tab: "Aree di esito internazionali",
    data: D.evidenceAreas,
    columns: keys(D.evidenceAreas),
    filters: [],
  },
  {
    key: "italianPriority",
    tab: "Studi italiani prioritari",
    data: D.italianPriority,
    columns: keys(D.italianPriority),
    filters: ["Priorità"],
  },
  {
    key: "closeKey",
    tab: "Studi chiave in analisi approfondita",
    data: D.closeKey,
    columns: keys(D.closeKey),
    filters: ["Peso"],
  },
  {
    key: "italianClose",
    tab: "43 studi italiani analizzati",
    data: D.italianClose,
    columns: keys(D.italianClose),
    filters: ["Pertinenza"],
  },
  {
    key: "foreignClose",
    tab: "51 studi internazionali analizzati",
    data: D.foreignClose,
    columns: keys(D.foreignClose),
    filters: ["Pertinenza"],
  },
  {
    key: "abbreviations",
    tab: "Abbreviazioni",
    data: D.abbreviations,
    columns: keys(D.abbreviations),
    filters: [],
  },
];

export function Tables() {
  const [activeKey, setActiveKey] = useState("studies");
  const [search, setSearch] = useState("");
  const [selected, setSelected] = useState<Record<string, string>>({});
  const [sort, setSort] = useState<{ col: string | null; dir: number }>({ col: null, dir: 1 });
  const [page, setPage] = useState(1);
  const [tableQuery, setTableQuery] = useState("");

  const config = CONFIGS.find((c) => c.key === activeKey) ?? CONFIGS[0];

  const filtered = useMemo(() => {
    const q = search.trim().toLowerCase();
    const rows = config.data.filter((row) => {
      if (q && !Object.values(row).join(" ").toLowerCase().includes(q)) return false;
      for (const field of config.filters) {
        const wanted = selected[field];
        if (wanted && displayValue(field, row[field]) !== wanted) return false;
      }
      return true;
    });
    if (sort.col) {
      const col = sort.col;
      rows.sort(
        (a, b) =>
          String(a[col] ?? "").localeCompare(String(b[col] ?? ""), "it", { numeric: true }) *
          sort.dir,
      );
    }
    return rows;
  }, [config, search, selected, sort]);

  const pages = Math.max(1, Math.ceil(filtered.length / PER_PAGE));
  const current = Math.min(page, pages);
  const slice = filtered.slice((current - 1) * PER_PAGE, current * PER_PAGE);

  const switchTable = (key: string) => {
    setActiveKey(key);
    setSearch("");
    setSelected({});
    setSort({ col: null, dir: 1 });
    setPage(1);
  };

  const toggleSort = (col: string) => {
    setSort((s) => (s.col === col ? { col, dir: -s.dir } : { col, dir: 1 }));
    setPage(1);
  };

  const { html: reportHtml } = useReport();
  const catalog = useMemo(() => (reportHtml ? reportTables(reportHtml) : []), [reportHtml]);
  const catalogShown = catalog.filter(
    (t) => !tableQuery.trim() || t.search.includes(tableQuery.trim().toLowerCase()),
  );

  return (
    <>
      <section className="section">
        <div className="section-heading">
          <p className="eyebrow">Dati strutturati</p>
          <h2>Tabelle del rapporto</h2>
          <p>
            Dataset interattivi con filtri, ordinamento ed esportazione CSV, più le{" "}
            {D.meta.reportTableCount} tabelle riprodotte dal documento.
          </p>
        </div>

        <div className="tab-row" role="tablist" aria-label="Tabelle dati">
          {CONFIGS.map((c) => (
            <button
              key={c.key}
              role="tab"
              aria-selected={c.key === activeKey}
              className={`tab${c.key === activeKey ? " active" : ""}`}
              onClick={() => switchTable(c.key)}
            >
              {c.tab}
            </button>
          ))}
        </div>

        <div className="bib-tools">
          <input
            type="search"
            placeholder="Cerca nella tabella…"
            aria-label="Cerca nella tabella"
            value={search}
            onChange={(e) => {
              setSearch(e.target.value);
              setPage(1);
            }}
          />
          {config.filters.map((field) => {
            const options = [
              ...new Set(config.data.map((x) => displayValue(field, x[field])).filter(Boolean)),
            ].sort((a, b) => a.localeCompare(b, "it", { numeric: true }));
            return (
              <select
                key={field}
                aria-label={fieldLabel(field)}
                value={selected[field] ?? ""}
                onChange={(e) => {
                  setSelected((s) => ({ ...s, [field]: e.target.value }));
                  setPage(1);
                }}
              >
                <option value="">{fieldLabel(field)}: tutti</option>
                {options.map((o) => (
                  <option key={o} value={o}>
                    {o}
                  </option>
                ))}
              </select>
            );
          })}
          <button
            className="btn-secondary btn-small"
            onClick={() => downloadCSV(filtered, `orientamento_${activeKey}_filtrati.csv`)}
          >
            Esporta CSV
          </button>
          <p className="tools-count">
            <strong>{fmt.format(filtered.length)}</strong> righe
          </p>
        </div>

        <div className="data-card">
          <div className="data-card-header">
            <span className="data-card-badge">{config.tab}</span>
            <span className="data-card-meta">
              Pagina {current} di {pages}
            </span>
          </div>
          {slice.length === 0 ? (
            <p className="empty-state">Nessuna riga corrisponde ai filtri.</p>
          ) : (
            <div className="data-table-wrapper">
              <table className="data-table">
                <thead>
                  <tr>
                    {config.columns.map((c) => (
                      <th key={c} onClick={() => toggleSort(c)} scope="col">
                        {columnLabel(c)}
                        {sort.col === c ? (sort.dir === 1 ? " ↑" : " ↓") : ""}
                      </th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {slice.map((row, i) => (
                    <tr key={i}>
                      {config.columns.map((c) => (
                        <td key={c}>
                          <Linkify text={displayValue(c, row[c])} />
                        </td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          )}
          <Pagination current={current} total={pages} onChange={setPage} />

          {activeKey === "studies" && (
            <p className="data-note">
              <strong>Nota sulle categorie.</strong> I metodi seguono la tassonomia
              metodologica del rapporto (M1–M8). Le categorie tematiche seguono invece la
              codifica automatica del corpus (T1–T12), che non coincide con i dieci filoni
              tematici discussi nel rapporto pur usando una numerazione simile.
            </p>
          )}
        </div>
      </section>

      <section className="section section--pale">
        <div className="section-heading compact">
          <p className="eyebrow">Tabelle originali</p>
          <h2>Le {catalog.length} tabelle del rapporto</h2>
          <p>
            Le tabelle sono duplicate qui per una consultazione autonoma; il contenuto resta
            identico a quello del rapporto.
          </p>
        </div>
        <div className="bib-tools">
          <input
            type="search"
            placeholder="Cerca nelle tabelle del rapporto…"
            aria-label="Cerca nelle tabelle del rapporto"
            value={tableQuery}
            onChange={(e) => setTableQuery(e.target.value)}
          />
          <p className="tools-count">
            <strong>{catalogShown.length}</strong> tabelle
          </p>
        </div>
        {catalogShown.map((t, i) => (
          <details className="report-table-item" key={`${t.heading}-${i}`}>
            <summary>
              <strong>
                Tabella {catalog.indexOf(t) + 1}. {t.heading}
              </strong>
              <span>{t.headers.slice(0, 110)}</span>
            </summary>
            <div
              className="data-table-wrapper"
              dangerouslySetInnerHTML={{ __html: t.html }}
            />
          </details>
        ))}
      </section>
    </>
  );
}
