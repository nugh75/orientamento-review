"use client";

import { content } from "./content";
import { Topbar } from "./components/Topbar";
import { Hero } from "./components/Hero";
import { V23Sections } from "./components/V23Sections";
import { ThematicReviewSection } from "./components/ThematicReviewSection";
import { ProductionSections } from "./components/ProductionSections";
import { RegisterSection } from "./components/RegisterSection";
import { BibliographySections } from "./components/BibliographySections";
import { IntegritySection } from "./components/IntegritySection";

export default function Home() {
  const version = "2.3" as const;
  const c = content[version];

  return (
    <main>
      <Topbar />
      <Hero version={version} />
      <V23Sections />
      <ThematicReviewSection />
      <ProductionSections version={version} />
      <RegisterSection version={version} />
      <BibliographySections version={version} />
      <IntegritySection />
      <footer>
        <p>Osservatorio Linee guida per l’orientamento</p>
        <p>{c.footerDetail}</p>
        <a href="#inizio">Torna all’inizio ↑</a>
      </footer>
    </main>
  );
}
