import { useEffect, useRef, useState } from "react";
import type { ChartPoint } from "../lib/charts";

interface Props {
  height: number;
  label: string;
  draw: (canvas: HTMLCanvasElement) => ChartPoint[];
}

interface Tip {
  x: number;
  y: number;
  html: string;
}

export function ChartCanvas({ height, label, draw }: Props) {
  const ref = useRef<HTMLCanvasElement>(null);
  const points = useRef<ChartPoint[]>([]);
  const [tip, setTip] = useState<Tip | null>(null);

  useEffect(() => {
    const canvas = ref.current;
    const host = canvas?.parentElement;
    if (!canvas || !host) return;

    // Il disegno modifica le dimensioni del canvas: osserviamo il contenitore e
    // ridisegniamo solo quando cambia la larghezza, altrimenti si innesca un ciclo.
    let lastWidth = 0;
    let frame = 0;
    const onResize = () => {
      const width = Math.round(host.getBoundingClientRect().width);
      if (width === lastWidth) return;
      lastWidth = width;
      cancelAnimationFrame(frame);
      frame = requestAnimationFrame(() => {
        points.current = draw(canvas);
      });
    };

    onResize();
    const observer = new ResizeObserver(onResize);
    observer.observe(host);
    return () => {
      observer.disconnect();
      cancelAnimationFrame(frame);
    };
  }, [draw]);

  const onMove = (e: React.MouseEvent<HTMLCanvasElement>) => {
    const rect = e.currentTarget.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;
    const hit = points.current.find(
      (p) => Math.hypot(p.x - x, p.y - y) < Math.max(12, p.r || 8),
    );
    setTip(hit ? { x: e.clientX + 12, y: e.clientY + 12, html: hit.html } : null);
  };

  return (
    <>
      <canvas
        ref={ref}
        className="chart-canvas"
        height={height}
        role="img"
        aria-label={label}
        onMouseMove={onMove}
        onMouseLeave={() => setTip(null)}
      />
      {tip && (
        <div
          className="chart-tooltip"
          style={{ left: tip.x, top: tip.y }}
          dangerouslySetInnerHTML={{ __html: tip.html }}
        />
      )}
    </>
  );
}
