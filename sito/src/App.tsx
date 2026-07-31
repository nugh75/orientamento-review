import { useCallback, useEffect, useState } from "react";
import { Home } from "./components/Home";
import { Report } from "./components/Report";
import { Dashboard } from "./components/Dashboard";
import { Figures } from "./components/Figures";
import { Tables } from "./components/Tables";
import { Bibliography } from "./components/Bibliography";
import { Downloads } from "./components/Downloads";
import { D } from "./data";
import { useEdizione } from "./lib/edizione";
import type { ViewName } from "./types";

const NAV: { view: ViewName; label: string }[] = [
  { view: "home", label: "Home" },
  { view: "report", label: "Rapporto" },
  { view: "dashboard", label: "Grafici" },
  { view: "tables", label: "Tabelle" },
  { view: "figures", label: "Figure" },
  { view: "bibliography", label: "Bibliografia" },
  { view: "downloads", label: "Download" },
];

const VIEWS = NAV.map((n) => n.view);

function readHash(): ViewName {
  const hash = location.hash.replace("#", "") as ViewName;
  return VIEWS.includes(hash) ? hash : "home";
}

export default function App() {
  const [view, setView] = useState<ViewName>(readHash);
  const [menuOpen, setMenuOpen] = useState(false);
  const edizione = useEdizione();

  useEffect(() => {
    const onHash = () => setView(readHash());
    window.addEventListener("hashchange", onHash);
    return () => window.removeEventListener("hashchange", onHash);
  }, []);

  const go = useCallback((next: ViewName) => {
    setView(next);
    setMenuOpen(false);
    history.replaceState(null, "", `#${next}`);
    window.scrollTo({ top: 0, behavior: "instant" });
  }, []);

  return (
    <>
      <a className="skip-link" href="#main">
        Vai al contenuto
      </a>

      <header className="topbar">
        <button className="brand" onClick={() => go("home")} aria-label="Home">
          <img className="brand-mark" src="favicon.svg" alt="" />
          <span>Review sistematica sull’orientamento</span>
        </button>

        <nav aria-label="Sezioni del sito">
          <ul className={`nav-list${menuOpen ? " open" : ""}`}>
            {NAV.map((item) => (
              <li key={item.view}>
                <button
                  className="nav-button"
                  aria-current={view === item.view ? "page" : undefined}
                  onClick={() => go(item.view)}
                >
                  {item.label}
                </button>
              </li>
            ))}
          </ul>
        </nav>

        <button
          className="mobile-toggle"
          aria-expanded={menuOpen}
          aria-label="Apri il menu"
          onClick={() => setMenuOpen((o) => !o)}
        >
          <span />
        </button>
      </header>

      <main id="main">
        {view === "home" && <Home go={go} />}
        {view === "report" && <Report />}
        {view === "dashboard" && <Dashboard />}
        {view === "figures" && <Figures />}
        {view === "tables" && <Tables />}
        {view === "bibliography" && <Bibliography />}
        {view === "downloads" && <Downloads />}
      </main>

      <footer>
        <div className="footer-grid">
          <div>
            <h4>Review sistematica sull’orientamento</h4>
            <p>
              {D.meta.subtitle} della letteratura internazionale, con approfondimento sulla
              riforma PNRR e sulle comunità scientifiche italiane.
            </p>
          </div>
          <div>
            <h4>Edizione</h4>
            <p>
              Edizione integrata del {D.meta.edition}
              <br />
              Rapporto {D.meta.version}
            </p>
          </div>
          <div>
            <h4>Risorse</h4>
            {edizione && (
              <a href={`downloads/${edizione.pdf}`} download>
                Rapporto integrale (PDF)
              </a>
            )}
            <a href="downloads/dati_ricerca_query_esiti_classificazioni.md" download>
              Registro integrale di ricerca
            </a>
            <a href="data/studi_validati_449.csv" download>
              Dataset degli studi (CSV)
            </a>
          </div>
        </div>
        <div className="footer-colophon">
          Mappa sistematica delle evidenze · D.M. 328/2022 — i dataset sono riprodotti dal
          pacchetto di ricerca senza rielaborazioni.
        </div>
      </footer>
    </>
  );
}
