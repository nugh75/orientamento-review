import { useCallback } from "react";
import { ChartCanvas } from "./ChartCanvas";
import { D } from "../data";
import { COVERAGE_LABELS, METHOD_LABELS, countBy, numericValue } from "../lib/labels";
import { type BarDatum, cssVar, drawBar, drawLine } from "../lib/charts";

function useBar(data: BarDatum[], vars: string[]) {
  return useCallback(
    (canvas: HTMLCanvasElement) =>
      drawBar(canvas, data, { horizontal: true, colors: vars.map(cssVar) }),
    // I dati derivano da un JSON statico: la dipendenza è stabile.
    // eslint-disable-next-line react-hooks/exhaustive-deps
    [],
  );
}

export function Dashboard() {
  const themes = D.themes.map((x) => ({
    label: String(x["Filone Tematico"] ?? ""),
    value: Number(x["Studi Inclusi"] ?? 0),
  }));
  const methods = D.methods.map((x) => ({
    label:
      METHOD_LABELS[String(x["Codice Metodo"] ?? "")] ||
      String(x["Etichetta Metodologica"] ?? ""),
    value: Number(x["Frequenza nel Master Validated"] ?? 0),
  }));
  const evidence = D.evidenceAreas.map((x) => ({
    label: String(x["Area"] ?? ""),
    value: parseInt(String(x["Ampiezza"] ?? "0"), 10) || 0,
  }));
  const volumes = D.volumes
    .filter((x) => !String(x["Dataset / Gruppo di Ricerca"]).includes("TOTALE"))
    .map((x) => ({
      label: String(x["Dataset / Gruppo di Ricerca"] ?? ""),
      value: numericValue(x["Validati Master"]),
    }))
    .sort((a, b) => b.value - a.value);
  const scores = D.scores
    .filter((x) => String(x["Rating Pertinenza"]).toUpperCase() !== "TOTALE")
    .map((x) => ({
      label: String(x["Rating Pertinenza"] ?? ""),
      value: numericValue(x["Totale"]),
    }));
  const coverage = countBy(
    D.coverage,
    "Livello Copertura Scientifica",
    (v) => COVERAGE_LABELS[String(v)] || String(v),
  ).sort((a, b) => b.value - a.value);
  const journals = D.journals
    .map((x) => ({
      label: String(x["Rivista / area"] ?? ""),
      value: String(x["Contributi selezionati"] ?? "")
        .split(";")
        .map((s) => s.trim())
        .filter(Boolean).length,
    }))
    .sort((a, b) => b.value - a.value)
    .slice(0, 10);

  const drawThemes = useBar(themes, ["--navy"]);
  const drawMethods = useBar(methods, ["--slate"]);
  const drawEvidence = useBar(evidence, ["--navy", "--slate", "--blue-light", "--gold"]);
  const drawVolumes = useBar(volumes, ["--navy"]);
  const drawScores = useBar(scores, ["--gold"]);
  const drawCoverage = useBar(coverage, ["--success"]);
  const drawJournals = useBar(journals, ["--blue-light"]);
  const drawTimeline = useCallback(
    (canvas: HTMLCanvasElement) => drawLine(canvas, D.italianTimeline),
    [],
  );

  return (
    <section className="section">
      <div className="section-heading">
        <p className="eyebrow">Esplorazione dei dati</p>
        <h2>Grafici interattivi</h2>
        <p>
          Otto visualizzazioni generate dai dati documentati nel rapporto e nel registro
          integrale di ricerca.
        </p>
      </div>

      <div className="chart-grid">
        <article className="chart-card">
          <div className="chart-title">
            <div>
              <p className="eyebrow">Filoni</p>
              <h3>Distribuzione tematica</h3>
            </div>
          </div>
          <ChartCanvas height={390} label="Studi inclusi per filone tematico" draw={drawThemes} />
        </article>

        <article className="chart-card">
          <div className="chart-title">
            <div>
              <p className="eyebrow">Metodi</p>
              <h3>Tassonomia originaria</h3>
            </div>
            <span className="badge-tag badge-gold">Codifica automatizzata</span>
          </div>
          <ChartCanvas
            height={390}
            label="Frequenza dei metodi di ricerca nel master validato"
            draw={drawMethods}
          />
        </article>

        <article className="chart-card span-2">
          <div className="chart-title">
            <div>
              <p className="eyebrow">Serie temporale</p>
              <h3>Produzione italiana complessiva</h3>
            </div>
            <span className="chart-note">2026: dato parziale</span>
          </div>
          <ChartCanvas height={320} label="Produzione italiana per anno" draw={drawTimeline} />
        </article>

        <article className="chart-card span-2">
          <div className="chart-title">
            <div>
              <p className="eyebrow">Esiti</p>
              <h3>Aree dell’approfondimento internazionale</h3>
            </div>
            <span className="chart-note">Le categorie possono sovrapporsi</span>
          </div>
          <ChartCanvas height={380} label="Studi per area di esito" draw={drawEvidence} />
        </article>

        <article className="chart-card">
          <div className="chart-title">
            <div>
              <p className="eyebrow">Corpus</p>
              <h3>Studi validati per gruppo</h3>
            </div>
          </div>
          <ChartCanvas
            height={360}
            label="Studi validati per gruppo di ricerca"
            draw={drawVolumes}
          />
        </article>

        <article className="chart-card">
          <div className="chart-title">
            <div>
              <p className="eyebrow">Pertinenza</p>
              <h3>Distribuzione dei punteggi</h3>
            </div>
          </div>
          <ChartCanvas height={360} label="Distribuzione dei punteggi" draw={drawScores} />
        </article>

        <article className="chart-card">
          <div className="chart-title">
            <div>
              <p className="eyebrow">Copertura</p>
              <h3>13 aree del D.M. 328/2022</h3>
            </div>
          </div>
          <ChartCanvas
            height={360}
            label="Livello di copertura scientifica delle aree normative"
            draw={drawCoverage}
          />
        </article>

        <article className="chart-card">
          <div className="chart-title">
            <div>
              <p className="eyebrow">Riviste</p>
              <h3>Contributi per area editoriale</h3>
            </div>
          </div>
          <ChartCanvas
            height={390}
            label="Contributi selezionati per rivista"
            draw={drawJournals}
          />
        </article>
      </div>
    </section>
  );
}
