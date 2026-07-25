import { useEffect, useState } from "react";
import { FIGURES } from "../data";
import type { Figure } from "../types";

export function Figures() {
  const [category, setCategory] = useState("");
  const [open, setOpen] = useState<Figure | null>(null);

  useEffect(() => {
    if (!open) return;
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") setOpen(null);
    };
    document.addEventListener("keydown", onKey);
    document.body.style.overflow = "hidden";
    return () => {
      document.removeEventListener("keydown", onKey);
      document.body.style.overflow = "";
    };
  }, [open]);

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

      {open && (
        <div
          className="lightbox"
          role="dialog"
          aria-modal="true"
          aria-label={open.title}
          onClick={(e) => {
            if (e.target === e.currentTarget) setOpen(null);
          }}
        >
          <button
            className="lightbox-close"
            aria-label="Chiudi immagine"
            onClick={() => setOpen(null)}
          >
            ×
          </button>
          <div className="lightbox-inner">
            <img src={open.src} alt={open.title} />
            <span>{open.eyebrow}</span>
            <h2>{open.title}</h2>
            <p>{open.caption}</p>
          </div>
        </div>
      )}
    </>
  );
}
