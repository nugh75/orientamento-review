import { useEffect, useState } from "react";

/** Il rapporto scaricabile è rigenerato dall'HTML e il nome porta data e
    versione. I collegamenti si leggono da questo manifest, scritto da
    scripts/build-downloads.sh, così non vanno aggiornati a mano. */
export interface Edizione {
  pdf: string;
  docx: string;
  versione: string;
  data: string;
  pagine: number;
  /** Le edizioni immediatamente precedenti, dalla più recente. */
  precedenti?: Edizione[];
}

const MANIFEST_URL = new URL("downloads/ultima-edizione.json", document.baseURI).href;

let cache: Edizione | null = null;
let pending: Promise<Edizione | null> | null = null;

function carica(): Promise<Edizione | null> {
  if (cache) return Promise.resolve(cache);
  pending ??= fetch(MANIFEST_URL, { cache: "no-cache" })
    .then((res) => (res.ok ? res.json() : null))
    .then((m: Edizione | null) => (cache = m?.pdf ? m : null))
    .catch(() => null);
  return pending;
}

export function useEdizione() {
  const [edizione, setEdizione] = useState<Edizione | null>(cache);

  useEffect(() => {
    if (edizione) return;
    let alive = true;
    carica().then((m) => alive && m && setEdizione(m));
    return () => {
      alive = false;
    };
  }, [edizione]);

  return edizione;
}
