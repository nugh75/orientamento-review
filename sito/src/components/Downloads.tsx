const FILES = [
  {
    href: "downloads/review_orientamento_DM328_v39.pdf",
    kind: "Rapporto · PDF",
    title: "Rapporto completo",
    text: "Edizione aggiornata con bibliografia e nota metodologica.",
    primary: true,
  },
  {
    href: "downloads/review_orientamento_DM328_v39.docx",
    kind: "Rapporto · DOCX",
    title: "Documento modificabile",
    text: "Versione Word del rapporto.",
  },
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
    href: "data/integrazioni_manuali_2026.csv",
    kind: "Dataset · CSV",
    title: "Integrazioni verificate",
    text: "Cinque contributi aggiunti con fonte diretta.",
  },
];

export function Downloads() {
  return (
    <section className="section">
      <div className="section-heading">
        <p className="eyebrow">Pacchetto riproducibile</p>
        <h2>Download</h2>
        <p>Rapporto, dati originali e tabelle strutturate utilizzate dal sito.</p>
      </div>

      <div className="download-grid">
        {FILES.map((f) => (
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

      <p className="window-note">
        <strong>Uso offline.</strong> Il sito non richiede installazione né connessione per
        consultare contenuti, grafici e tabelle. I collegamenti bibliografici esterni richiedono
        una connessione.
      </p>
    </section>
  );
}
