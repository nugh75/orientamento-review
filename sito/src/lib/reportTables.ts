import reportHtml from "../data/report.html?raw";

export interface ReportTable {
  heading: string;
  headers: string;
  html: string;
  search: string;
}

let cache: ReportTable[] | null = null;

/** Estrae le tabelle del rapporto con l'intestazione che le precede. */
export function reportTables(): ReportTable[] {
  if (cache) return cache;
  const doc = new DOMParser().parseFromString(reportHtml, "text/html");
  cache = [...doc.querySelectorAll("table.report-table")].map((table, i) => {
    let el = table.closest(".table-scroll")?.previousElementSibling ?? null;
    while (el && !/^H[1-3]$/.test(el.tagName)) el = el.previousElementSibling;
    const heading = el?.textContent?.trim() || `Tabella ${i + 1}`;
    const headers = [...table.querySelectorAll("th")]
      .slice(0, 3)
      .map((x) => x.textContent?.trim() || "")
      .filter(Boolean)
      .join(" · ");
    const clone = table.cloneNode(true) as HTMLTableElement;
    clone.removeAttribute("id");
    return {
      heading,
      headers,
      html: clone.outerHTML,
      search: `${heading} ${headers} ${table.textContent ?? ""}`.toLowerCase(),
    };
  });
  return cache;
}
