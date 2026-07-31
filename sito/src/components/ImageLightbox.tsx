import { useEffect, useRef } from "react";
import type { Figure } from "../types";

interface ImageLightboxProps {
  figure: Figure | null;
  onClose: () => void;
}

export function ImageLightbox({ figure, onClose }: ImageLightboxProps) {
  const closeRef = useRef<HTMLButtonElement>(null);

  useEffect(() => {
    if (!figure) return;

    const previousFocus = document.activeElement as HTMLElement | null;
    const previousOverflow = document.body.style.overflow;
    const onKey = (event: KeyboardEvent) => {
      if (event.key === "Escape") onClose();
    };

    document.addEventListener("keydown", onKey);
    document.body.style.overflow = "hidden";
    closeRef.current?.focus();

    return () => {
      document.removeEventListener("keydown", onKey);
      document.body.style.overflow = previousOverflow;
      previousFocus?.focus();
    };
  }, [figure, onClose]);

  if (!figure) return null;

  return (
    <div
      className="lightbox"
      role="dialog"
      aria-modal="true"
      aria-labelledby="image-lightbox-title"
      onClick={(event) => {
        if (event.target === event.currentTarget) onClose();
      }}
    >
      <button
        ref={closeRef}
        className="lightbox-close"
        aria-label="Chiudi immagine"
        onClick={onClose}
      >
        ×
      </button>
      <div className="lightbox-inner">
        <img src={figure.src} alt={figure.title} />
        {figure.eyebrow && <span>{figure.eyebrow}</span>}
        <h2 id="image-lightbox-title">{figure.title}</h2>
        {figure.caption && <p>{figure.caption}</p>}
      </div>
    </div>
  );
}
