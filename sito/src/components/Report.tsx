import { useEffect, useRef, useState } from "react";
import { D, FIGURES } from "../data";
import { setReport, useReport } from "../lib/reportSource";
import type { Figure } from "../types";
import { ImageLightbox } from "./ImageLightbox";
import { EditorToolbar } from "./ReportEditor";

const SAVE_URL = new URL("api/report", document.baseURI).href;
const WHOAMI_URL = new URL("api/report/whoami", document.baseURI).href;
const LOGIN_URL = `https://auth.ai4educ.org/login?rd=${encodeURIComponent(location.href)}`;

function escapeRegex(s: string) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

function prepareReportFigures(root: HTMLElement) {
  for (const image of root.querySelectorAll<HTMLImageElement>("img.report-figure")) {
    const label = image.alt || "Figura del rapporto";
    image.tabIndex = 0;
    image.setAttribute("role", "button");
    image.setAttribute("aria-label", `Apri a schermo intero: ${label}`);
  }
}

function figureFromTarget(target: EventTarget | null): Figure | null {
  if (!(target instanceof Element)) return null;
  const image = target.closest<HTMLImageElement>("img.report-figure");
  if (!image) return null;

  const src = image.getAttribute("src") || image.src;
  const pathname = new URL(src, document.baseURI).pathname;
  const match = FIGURES.figures.find(
    (figure) => new URL(figure.src, document.baseURI).pathname === pathname,
  );

  return (
    match ?? {
      src,
      title: image.alt || "Figura del rapporto",
      caption: "",
      category: "",
      eyebrow: "Figura del rapporto",
    }
  );
}

export function Report() {
  const contentRef = useRef<HTMLElement>(null);
  const [query, setQuery] = useState("");
  const [hits, setHits] = useState<number | null>(null);
  const [activeId, setActiveId] = useState("");
  const [editing, setEditing] = useState(false);
  const [status, setStatus] = useState("");
  const [needsLogin, setNeedsLogin] = useState(false);
  const [canEdit, setCanEdit] = useState(false);
  const [openFigure, setOpenFigure] = useState<Figure | null>(null);
  const { html, error } = useReport();

  // Il pulsante compare solo a chi ai4auth riconosce e abilita. Per tutti gli
  // altri la risposta è 401 o 403 e la barra non viene disegnata affatto.
  useEffect(() => {
    let alive = true;
    fetch(WHOAMI_URL, { credentials: "include" })
      .then((res) => (res.ok ? res.json() : null))
      .then((me: { canEdit?: boolean } | null) => alive && setCanEdit(Boolean(me?.canEdit)))
      .catch(() => alive && setCanEdit(false));
    return () => {
      alive = false;
    };
  }, []);

  // Il rapporto è un blocco HTML preservato: lo montiamo quando arriva.
  useEffect(() => {
    const root = contentRef.current;
    if (!root || html === null) return;
    root.innerHTML = html;
    prepareReportFigures(root);

    const observer = new IntersectionObserver(
      (entries) => {
        for (const entry of entries) {
          if (entry.isIntersecting) setActiveId(entry.target.id);
        }
      },
      { rootMargin: "-15% 0px -75% 0px" },
    );
    for (const item of D.toc) {
      const el = root.querySelector(`#${CSS.escape(item.id)}`);
      if (el) observer.observe(el);
    }
    return () => observer.disconnect();
  }, [html]);

  // Evidenziazione dei risultati di ricerca nel testo del rapporto.
  useEffect(() => {
    const root = contentRef.current;
    if (!root || html === null) return;
    for (const mark of [...root.querySelectorAll("mark.search-hit")]) {
      const parent = mark.parentNode;
      if (!parent) continue;
      parent.replaceChild(document.createTextNode(mark.textContent ?? ""), mark);
      parent.normalize();
    }
    const q = query.trim();
    if (q.length < 2) {
      setHits(null);
      return;
    }
    const re = new RegExp(`(${escapeRegex(q)})`, "gi");
    const walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: (n) =>
        ["SCRIPT", "STYLE", "MARK"].includes(n.parentElement?.tagName ?? "")
          ? NodeFilter.FILTER_REJECT
          : NodeFilter.FILTER_ACCEPT,
    });
    const nodes: Text[] = [];
    while (walker.nextNode()) nodes.push(walker.currentNode as Text);
    let count = 0;
    for (const node of nodes) {
      const value = node.nodeValue ?? "";
      re.lastIndex = 0;
      if (!re.test(value)) continue;
      re.lastIndex = 0;
      const frag = document.createDocumentFragment();
      let last = 0;
      for (const m of value.matchAll(re)) {
        const offset = m.index ?? 0;
        frag.append(value.slice(last, offset));
        const mark = document.createElement("mark");
        mark.className = "search-hit";
        mark.textContent = m[0];
        frag.append(mark);
        last = offset + m[0].length;
        count++;
      }
      frag.append(value.slice(last));
      node.replaceWith(frag);
    }
    setHits(count);
    root.querySelector("mark.search-hit")?.scrollIntoView({
      behavior: "smooth",
      block: "center",
    });
  }, [query, html]);

  const goTo = (id: string) => {
    contentRef.current
      ?.querySelector(`#${CSS.escape(id)}`)
      ?.scrollIntoView({ behavior: "smooth", block: "start" });
  };

  const startEditing = () => {
    setQuery("");
    setStatus("");
    setNeedsLogin(false);
    setEditing(true);
  };

  const cancelEditing = () => {
    const root = contentRef.current;
    if (root && html !== null) {
      root.innerHTML = html;
      prepareReportFigures(root);
    }
    setStatus("Modifiche annullate.");
    setEditing(false);
  };

  const save = async () => {
    const root = contentRef.current;
    if (!root) return;
    // Le evidenziazioni di ricerca sono decorazioni: non devono finire nel file.
    const clone = root.cloneNode(true) as HTMLElement;
    for (const mark of [...clone.querySelectorAll("mark.search-hit")]) {
      mark.replaceWith(...mark.childNodes);
    }
    const next = clone.innerHTML;

    setStatus("Salvataggio…");
    try {
      const res = await fetch(SAVE_URL, {
        method: "POST",
        credentials: "include",
        headers: { "Content-Type": "text/html; charset=utf-8" },
        body: next,
      });
      if (res.status === 401) {
        setStatus("Sessione scaduta: le modifiche sono ancora qui, accedi e risalva.");
        setNeedsLogin(true);
        return;
      }
      if (res.status === 403) {
        setStatus("Il tuo gruppo non è abilitato alla modifica del rapporto.");
        return;
      }
      // Solo il servizio di scrittura risponde 204: qualsiasi altro esito, anche
      // un 200, significa che la richiesta non è arrivata a destinazione.
      if (res.status !== 204) {
        setStatus(`Salvataggio non riuscito (HTTP ${res.status}).`);
        return;
      }
      setReport(next);
      setStatus("Salvato.");
      setEditing(false);
    } catch (err) {
      setStatus(`Salvataggio non riuscito: ${err}`);
    }
  };

  return (
    <>
      <section className="section">
        <div className="toc-layout">
        <aside className="report-sidebar" aria-label="Indice del rapporto">
          <div className="sidebar-search">
            <input
              type="search"
              placeholder="Cerca nel rapporto…"
              aria-label="Cerca nel rapporto"
              value={query}
              disabled={editing}
              onChange={(e) => setQuery(e.target.value)}
            />
            <span>{hits === null ? "" : `${hits} occorrenze`}</span>
          </div>
          <nav className="report-toc">
            {D.toc.map((item) => (
              <a
                key={item.id}
                href={`#${item.id}`}
                className={`level-${item.level}${activeId === item.id ? " active" : ""}`}
                onClick={(e) => {
                  e.preventDefault();
                  goTo(item.id);
                }}
              >
                {item.title}
              </a>
            ))}
          </nav>
        </aside>

        <div className="report-main">
          {canEdit && (
            <div className="report-editbar">
              {editing ? (
                <>
                  <EditorToolbar />
                  <div className="editbar-actions">
                    <button type="button" className="btn-primary btn-small" onClick={save}>
                      Salva
                    </button>
                    <button
                      type="button"
                      className="btn-secondary btn-small"
                      onClick={cancelEditing}
                    >
                      Annulla
                    </button>
                  </div>
                </>
              ) : (
                <div className="editbar-actions">
                  <button
                    type="button"
                    className="btn-secondary btn-small editbar-icon"
                    onClick={startEditing}
                    disabled={html === null}
                    title="Modifica il rapporto"
                    aria-label="Modifica il rapporto"
                  >
                    <svg
                      viewBox="0 0 24 24"
                      width="18"
                      height="18"
                      fill="none"
                      stroke="currentColor"
                      strokeWidth="1.8"
                      strokeLinecap="round"
                      strokeLinejoin="round"
                      aria-hidden="true"
                    >
                      <path d="M12 20h9" />
                      <path d="M16.5 3.5a2.12 2.12 0 0 1 3 3L7 19l-4 1 1-4Z" />
                    </svg>
                  </button>
                </div>
              )}
              {status && (
                <p className="editbar-status">
                  {status}
                  {needsLogin && (
                    <>
                      {" "}
                      <a className="editbar-login" href={LOGIN_URL}>
                        Accedi
                      </a>
                    </>
                  )}
                </p>
              )}
            </div>
          )}

          {error && <p className="report-error">Rapporto non caricato — {error}</p>}
          {html === null && !error && <p className="report-loading">Caricamento del rapporto…</p>}

            <article
              className={`report-content${editing ? " editing" : ""}`}
              ref={contentRef}
              contentEditable={editing}
              suppressContentEditableWarning
              onClick={(event) => {
                if (editing) return;
                const figure = figureFromTarget(event.target);
                if (figure) setOpenFigure(figure);
              }}
              onKeyDown={(event) => {
                if (editing || (event.key !== "Enter" && event.key !== " ")) return;
                const figure = figureFromTarget(event.target);
                if (!figure) return;
                event.preventDefault();
                setOpenFigure(figure);
              }}
            />
          </div>
        </div>
      </section>
      <ImageLightbox figure={openFigure} onClose={() => setOpenFigure(null)} />
    </>
  );
}
