import { useEffect, useRef, useState } from "react";
import reportHtml from "../data/report.html?raw";
import { D } from "../data";

function escapeRegex(s: string) {
  return s.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
}

export function Report() {
  const contentRef = useRef<HTMLElement>(null);
  const [query, setQuery] = useState("");
  const [hits, setHits] = useState<number | null>(null);
  const [activeId, setActiveId] = useState("");

  // Il rapporto è un blocco HTML preservato: lo montiamo una volta sola.
  useEffect(() => {
    const root = contentRef.current;
    if (!root) return;
    root.innerHTML = reportHtml;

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
  }, []);

  // Evidenziazione dei risultati di ricerca nel testo del rapporto.
  useEffect(() => {
    const root = contentRef.current;
    if (!root) return;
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
  }, [query]);

  const goTo = (id: string) => {
    contentRef.current
      ?.querySelector(`#${CSS.escape(id)}`)
      ?.scrollIntoView({ behavior: "smooth", block: "start" });
  };

  return (
    <section className="section">
      <div className="toc-layout">
        <aside className="report-sidebar" aria-label="Indice del rapporto">
          <div className="sidebar-search">
            <input
              type="search"
              placeholder="Cerca nel rapporto…"
              aria-label="Cerca nel rapporto"
              value={query}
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
        <article className="report-content" ref={contentRef} />
      </div>
    </section>
  );
}
