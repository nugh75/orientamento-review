import { useEdizione } from "../lib/edizione";

interface Scaricabile {
  href: string;
  kind: string;
  title: string;
  text: string;
  primary?: boolean;
}

const FILES: Scaricabile[] = [
  {
    href: "downloads/dati_ricerca_query_esiti_classificazioni.md",
    kind: "Registro · MD",
    title: "Registro integrale",
    text: "Query, esiti, tassonomie e 449 studi.",
  },
  {
    href: "data/studi_validati_449.csv",
    kind: "Dataset · CSV",
    title: "449 studi validati",
    text: "Archivio strutturato e filtrabile.",
  },
  {
    href: "data/query_ricerca_135.csv",
    kind: "Dataset · CSV",
    title: "135 query",
    text: "Motore, stringa, anni e parametri.",
  },
  {
    href: "data/bibliografia_con_link.csv",
    kind: "Dataset · CSV",
    title: "Bibliografia collegata",
    text: "Riferimenti e link alle fonti.",
  },
  {
    href: "data/classificazione_studi_chiave.csv",
    kind: "Dataset · CSV",
    title: "Classificazione corretta",
    text: "Ricodifica manuale degli studi chiave.",
  },
  {
    href: "data/copertura_DM328.csv",
    kind: "Dataset · CSV",
    title: "Copertura D.M. 328",
    text: "Matrice delle tredici aree normative.",
  },
  {
    href: "data/dati_figure_aggregate.csv",
    kind: "Dataset · CSV",
    title: "Dati aggregati delle figure",
    text: "Valori, denominatori, provenienza e cautele.",
  },
  {
    href: "data/integrazioni_manuali_2026.csv",
    kind: "Dataset · CSV",
    title: "Integrazioni verificate",
    text: "Contributi aggiunti a mano e verificati sulla fonte.",
  },
];

export function Downloads() {
  const edizione = useEdizione();

  const rapporto: Scaricabile[] = edizione
    ? [
        {
          href: `downloads/${edizione.pdf}`,
          kind: "Rapporto · PDF",
          title: "Rapporto completo",
          text: `Edizione ${edizione.versione} del ${edizione.data}, ${edizione.pagine} pagine.`,
          primary: true,
        },
        {
          href: `downloads/${edizione.docx}`,
          kind: "Rapporto · DOCX",
          title: "Documento modificabile",
          text: "Versione Word del rapporto.",
        },
      ]
    : [];

  const precedenti: Scaricabile[] = (edizione?.precedenti ?? []).map((e) => ({
    href: `downloads/${e.pdf}`,
    kind: "Edizione precedente · PDF",
    title: `Rapporto ${e.versione}`,
    text: `Del ${e.data}, ${e.pagine} pagine.`,
  }));

  const griglia = (voci: Scaricabile[]) => (
    <div className="download-grid">
      {voci.map((f) => (
        <a
          key={f.href}
          className={f.primary ? "report-download" : undefined}
          href={f.href}
          download
        >
          <span>{f.kind}</span>
          <h3>{f.title}</h3>
          <p>{f.text}</p>
          <span className="download-cta">Scarica ↓</span>
        </a>
      ))}
    </div>
  );

  // Sezioni separate, alternate di sfondo: la spaziatura viene dal padding di
  // .section, come nella vista Tabelle. Un blocco unico le farebbe collidere.
  return (
    <>
      <section className="section">
        <div className="section-heading">
          <p className="eyebrow">Pacchetto riproducibile</p>
          <h2>Download</h2>
          <p>Rapporto, dati originali e tabelle strutturate utilizzate dal sito.</p>
        </div>
        {rapporto.length > 0 && griglia(rapporto)}
      </section>

      <section className="section section--pale">
        <div className="section-heading compact">
          <p className="eyebrow">Dati della ricerca</p>
          <h2>Registri e dataset</h2>
          <p>Query, studi validati, bibliografia e matrici di classificazione, in CSV.</p>
        </div>
        {griglia(FILES)}
      </section>

      {precedenti.length > 0 && (
        <section className="section">
          <div className="section-heading compact">
            <p className="eyebrow">Archivio</p>
            <h2>Edizioni precedenti</h2>
            <p>Le versioni anteriori del rapporto, conservate per confronto.</p>
          </div>
          {griglia(precedenti)}
        </section>
      )}
    </>
  );
}
