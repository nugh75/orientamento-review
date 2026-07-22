"use client";

import { useState } from "react";
import { content, type Version } from "./content";
import { Topbar } from "./components/Topbar";
import { Hero } from "./components/Hero";
import { V23Sections } from "./components/V23Sections";
import { V22Sections } from "./components/V22Sections";
import { ProductionSections } from "./components/ProductionSections";
import { RegisterSection } from "./components/RegisterSection";
import { BibliographySections } from "./components/BibliographySections";
import { IntegritySection } from "./components/IntegritySection";

export default function Home() {
  const [version, setVersion] = useState<Version>("2.3");
  const c = content[version];

  return (
    <main>
      <Topbar version={version} onChange={setVersion} />
      <Hero version={version} />
      {version === "2.3" ? <V23Sections /> : <V22Sections />}
      <ProductionSections version={version} />
      <RegisterSection version={version} />
      <BibliographySections version={version} />
      <IntegritySection />
      <footer>
        <p>Osservatorio Linee guida per l’orientamento</p>
        <p>Modalità consultazione: Versione {version} · {c.footerDetail}</p>
        <a href="#inizio">Torna all’inizio ↑</a>
      </footer>
    </main>
  );
}
