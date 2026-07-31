import { useState } from "react";
import { FIGURES } from "../data";
import type { Figure } from "../types";
import { ImageLightbox } from "./ImageLightbox";

export function Figures() {
  const [category, setCategory] = useState("");
  const [open, setOpen] = useState<Figure | null>(null);

  const shown = FIGURES.figures.filter((f) => !category || f.category === category);

  return (
    <>
      <section className="section">
        <div className="section-heading">
          <p className="eyebrow">Apparato visivo</p>
          <h2>Figure del rapporto</h2>
          <p>
            Galleria completa delle {FIGURES.figures.length} figure. Le immagini possono essere
            filtrate e aperte a piena dimensione.
          </p>
        </div>

        <div className="tab-row" aria-label="Filtro per categoria">
          {FIGURES.categories.map((c) => (
            <button
              key={c.id || "all"}
              className={`tab${category === c.id ? " active" : ""}`}
              onClick={() => setCategory(c.id)}
            >
              {c.label}
            </button>
          ))}
        </div>

        <div className="figure-gallery">
          {shown.map((f) => (
            <button className="figure-card" key={f.src} onClick={() => setOpen(f)}>
              <span className="figure-image-wrap">
                <img src={f.src} alt={f.title} loading="lazy" />
              </span>
              <span className="figure-copy">
                <span>{f.eyebrow}</span>
                <h2>{f.title}</h2>
                <p>{f.caption}</p>
              </span>
            </button>
          ))}
        </div>
      </section>

      <ImageLightbox figure={open} onClose={() => setOpen(null)} />
    </>
  );
}
