/** Barra di formattazione del rapporto, sullo stile dell'editor di Moodle.
    Compilata solo in sviluppo: in produzione il rapporto resta di sola lettura. */

type Tool = { label: string; title: string; run: () => void };

function exec(command: string, value?: string) {
  document.execCommand(command, false, value);
}

const TOOLS: Tool[][] = [
  [
    { label: "G", title: "Grassetto", run: () => exec("bold") },
    { label: "C", title: "Corsivo", run: () => exec("italic") },
  ],
  [
    { label: "T1", title: "Titolo di primo livello", run: () => exec("formatBlock", "h1") },
    { label: "T2", title: "Titolo di secondo livello", run: () => exec("formatBlock", "h2") },
    { label: "T3", title: "Titolo di terzo livello", run: () => exec("formatBlock", "h3") },
    { label: "¶", title: "Paragrafo", run: () => exec("formatBlock", "p") },
  ],
  [
    { label: "•—", title: "Elenco puntato", run: () => exec("insertUnorderedList") },
    { label: "1—", title: "Elenco numerato", run: () => exec("insertOrderedList") },
    { label: "❝", title: "Citazione", run: () => exec("formatBlock", "blockquote") },
  ],
  [
    {
      label: "🔗",
      title: "Inserisci collegamento",
      run: () => {
        const url = window.prompt("Indirizzo del collegamento");
        if (url) exec("createLink", url);
      },
    },
    { label: "⛓", title: "Togli collegamento", run: () => exec("unlink") },
    { label: "✕", title: "Pulisci formattazione", run: () => exec("removeFormat") },
  ],
  [
    { label: "↺", title: "Annulla", run: () => exec("undo") },
    { label: "↻", title: "Ripeti", run: () => exec("redo") },
  ],
];

export function EditorToolbar() {
  return (
    <div className="report-editor-tools" role="toolbar" aria-label="Formattazione del rapporto">
      {TOOLS.map((group, i) => (
        <div className="tool-group" key={i}>
          {group.map((tool) => (
            <button
              key={tool.title}
              type="button"
              title={tool.title}
              aria-label={tool.title}
              // Evita che il pulsante rubi il fuoco e azzeri la selezione nel testo.
              onMouseDown={(e) => e.preventDefault()}
              onClick={tool.run}
            >
              {tool.label}
            </button>
          ))}
        </div>
      ))}
    </div>
  );
}
