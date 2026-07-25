import { useEffect, useState } from "react";

/** Il rapporto non è più compilato nel bundle: viene servito da public/data e
    caricato a runtime, così l'editor può riscriverlo senza ricostruire il sito. */
const REPORT_URL = new URL("data/report.html", document.baseURI).href;

let cache: string | null = null;
let pending: Promise<string> | null = null;

export function loadReport(): Promise<string> {
  if (cache !== null) return Promise.resolve(cache);
  pending ??= fetch(REPORT_URL, { cache: "no-cache" })
    .then((res) => {
      if (!res.ok) throw new Error(`report.html: HTTP ${res.status}`);
      return res.text();
    })
    .then((text) => (cache = text));
  return pending;
}

/** Aggiorna la copia in memoria dopo un salvataggio, senza rimontare la vista
    che sta già mostrando lo stesso contenuto. */
export function setReport(html: string) {
  cache = html;
  pending = Promise.resolve(html);
}

export function useReport() {
  const [html, setHtml] = useState<string | null>(cache);
  const [error, setError] = useState("");

  useEffect(() => {
    if (html !== null) return;
    let alive = true;
    loadReport().then(
      (text) => alive && setHtml(text),
      (err: unknown) => alive && setError(String(err)),
    );
    return () => {
      alive = false;
    };
  }, [html]);

  return { html, error };
}
