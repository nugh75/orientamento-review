import type { Cell, Row } from "../types";

export const fmt = new Intl.NumberFormat("it-IT");

// Etichette leggibili per filtri, tabelle e grafici.
const FIELD_LABELS: Record<string, string> = {
  Anno: "Anno di pubblicazione",
  Rel: "Livello di pertinenza",
  Metodo: "Metodo di ricerca",
  Gruppo: "Ambito della ricerca",
  Motore: "Banca dati o motore di ricerca",
  Anni: "Intervallo temporale",
  "Livello Copertura Scientifica": "Livello di copertura scientifica",
  "Stato nel corpus": "Stato nel corpus",
};

const COLUMN_LABELS: Record<string, string> = {
  Rel: "Pertinenza",
  Metodo: "Metodo di ricerca",
  Motore: "Banca dati / motore",
  Anni: "Intervallo temporale",
  "Max Risultati": "Numero massimo di risultati",
  "Livello Copertura Scientifica": "Copertura scientifica",
  "Codice Metodo": "Codice metodo",
  "Etichetta Metodologica": "Etichetta metodologica",
  "Frequenza nel Master Validated": "Frequenza nel master validato",
  "% sul Totale": "% sul totale",
  "Categorie Tematiche": "Categorie tematiche",
};

export const METHOD_LABELS: Record<string, string> = {
  M1: "Revisione narrativa",
  M2: "Revisione sistematica",
  M3: "Studio qualitativo",
  M4: "Ricerca-azione",
  M5: "Analisi documentale o storica",
  M6: "Indagine con questionario",
  M7: "Analisi bibliografica",
  M8: "Studio di caso",
};

const METHOD_TEXT_LABELS: Record<string, string> = {
  teorico: "Contributo teorico",
  quantitativo: "Studio quantitativo",
  qualitativo: "Studio qualitativo",
  sperimentale: "Studio sperimentale",
  review: "Revisione della letteratura",
  mixed: "Studio a metodi misti",
  "case-study": "Studio di caso",
};

// Tassonomia tematica applicata al corpus dei 449 studi (script `categorize.py`).
// Attenzione: non coincide con i filoni tematici del rapporto, che usano la stessa
// numerazione T1-T10 per categorie diverse.
export const THEME_LABELS: Record<string, string> = {
  T1: "Orientamento scolastico",
  T2: "Orientamento universitario",
  T3: "Competenze trasversali",
  T4: "Formazione dei docenti",
  T5: "Transizione scuola-lavoro",
  T6: "IA nell’orientamento",
  T7: "Green jobs e carriere sostenibili",
  T8: "Abbandono e dispersione",
  T9: "Inclusione ed equità",
  T10: "Politiche e normativa",
  T11: "Strumenti di valutazione della carriera",
  T12: "Altro",
};

// Alcune righe riportano l'etichetta al posto del codice: le ricondurremo alla stessa voce.
const THEME_TEXT_LABELS: Record<string, string> = {
  "orientamento-scolastico": THEME_LABELS.T1,
  "orientamento-universitario": THEME_LABELS.T2,
  "competenze-trasversali": THEME_LABELS.T3,
  "formazione-docenti": THEME_LABELS.T4,
  "transizione-lavoro": THEME_LABELS.T5,
  "ia-orientamento": THEME_LABELS.T6,
  "green-jobs": THEME_LABELS.T7,
  dropout: THEME_LABELS.T8,
  inclusione: THEME_LABELS.T9,
  policy: THEME_LABELS.T10,
  "policy-normativa": THEME_LABELS.T10,
  "career-assessment": THEME_LABELS.T11,
  altro: THEME_LABELS.T12,
};

const ENGINE_LABELS: Record<string, string> = {
  openalex: "OpenAlex",
  crossref: "Crossref",
  sbn: "Servizio Bibliotecario Nazionale (SBN)",
  eric: "ERIC",
  semanticscholar: "Semantic Scholar",
};

const RELEVANCE_LABELS: Record<string, string> = {
  "3": "Pertinenza media",
  "4": "Pertinenza alta",
  "5": "Pertinenza molto alta",
};

export const COVERAGE_LABELS: Record<string, string> = {
  ALTA: "Alta",
  MEDIA: "Media",
  "MEDIA-BASSA": "Medio-bassa",
  BASSA: "Bassa",
  INIZIALE: "Iniziale",
  "BASSA / INIZIALE": "Bassa o iniziale",
};

/** Espande una lista di codici separati da ";" nelle rispettive etichette leggibili. */
function codeListDisplay(
  value: Cell,
  codeLabels: Record<string, string>,
  textLabels: Record<string, string>,
  separator: string,
): string {
  const rank = (code: string) => {
    const n = Number(code.slice(1));
    return /^[A-Z]\d+$/.test(code) && Number.isFinite(n) ? n : 999;
  };
  const parts = String(value ?? "")
    .split(";")
    .map((x) => x.trim())
    .filter(Boolean)
    .sort((a, b) => rank(a) - rank(b) || a.localeCompare(b, "it"));
  const labels: string[] = [];
  for (const part of parts) {
    const label = codeLabels[part] || textLabels[part.toLowerCase()] || part;
    if (!labels.includes(label)) labels.push(label);
  }
  return labels.join(separator);
}

export function methodDisplay(value: Cell): string {
  return codeListDisplay(value, METHOD_LABELS, METHOD_TEXT_LABELS, " + ");
}

export function themeDisplay(value: Cell): string {
  return codeListDisplay(value, THEME_LABELS, THEME_TEXT_LABELS, " · ");
}

export const fieldLabel = (field: string) => FIELD_LABELS[field] || field;
export const columnLabel = (field: string) => COLUMN_LABELS[field] || field;

export function displayValue(field: string, value: Cell): string {
  const raw = String(value ?? "");
  if (field === "Metodo") return methodDisplay(raw);
  if (field === "Categorie Tematiche") return themeDisplay(raw);
  if (field === "Rel" || field === "Pertinenza") return RELEVANCE_LABELS[raw] || raw;
  if (field === "Motore") return ENGINE_LABELS[raw.toLowerCase()] || raw;
  if (field === "Livello Copertura Scientifica") return COVERAGE_LABELS[raw] || raw;
  return raw;
}

export function numericValue(v: Cell): number {
  if (typeof v === "number") return v;
  const s = String(v ?? "")
    .replace(/\./g, "")
    .replace(",", ".")
    .match(/-?\d+(?:\.\d+)?/);
  return s ? Number(s[0]) : 0;
}

export function countBy(
  arr: Row[],
  field: string,
  labelFn: (v: Cell) => string = (v) => String(v ?? ""),
): { label: string; value: number }[] {
  const m = new Map<string, number>();
  for (const item of arr) {
    const label = labelFn(item[field] ?? "");
    if (!label) continue;
    m.set(label, (m.get(label) || 0) + 1);
  }
  return [...m.entries()].map(([label, value]) => ({ label, value }));
}

export function downloadCSV(rows: Row[], name: string) {
  if (!rows.length) return;
  const cols = [...new Set(rows.flatMap((r) => Object.keys(r)))];
  const esc = (v: Cell) => '"' + String(v ?? "").replaceAll('"', '""') + '"';
  const csv =
    "﻿" +
    [cols.map(esc).join(","), ...rows.map((r) => cols.map((c) => esc(r[c])).join(","))].join(
      "\r\n",
    );
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([csv], { type: "text/csv;charset=utf-8" }));
  a.download = name;
  a.click();
  URL.revokeObjectURL(a.href);
}
