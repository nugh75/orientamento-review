import { fmt } from "./labels";

export interface ChartPoint {
  x: number;
  y: number;
  r: number;
  html: string;
}

export interface BarDatum {
  label: string;
  value: number;
}

export interface LineDatum {
  year: number;
  count: number;
  partial?: boolean;
}

export function cssVar(name: string): string {
  return getComputedStyle(document.documentElement).getPropertyValue(name).trim();
}

interface Surface {
  ctx: CanvasRenderingContext2D;
  w: number;
  h: number;
}

function canvasSetup(canvas: HTMLCanvasElement): Surface | null {
  const dpr = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();
  const h = Number(canvas.getAttribute("height")) || 300;
  const w = Math.max(300, rect.width);
  canvas.width = w * dpr;
  canvas.height = h * dpr;
  canvas.style.height = h + "px";
  const ctx = canvas.getContext("2d");
  if (!ctx) return null;
  ctx.scale(dpr, dpr);
  return { ctx, w, h };
}

function wrapText(ctx: CanvasRenderingContext2D, text: string, max: number): string[] {
  const words = String(text).split(/\s+/);
  const lines: string[] = [];
  let line = "";
  for (const word of words) {
    const test = line ? line + " " + word : word;
    if (ctx.measureText(test).width > max && line) {
      lines.push(line);
      line = word;
    } else line = test;
  }
  if (line) lines.push(line);
  return lines;
}

function roundRect(
  ctx: CanvasRenderingContext2D,
  x: number,
  y: number,
  w: number,
  h: number,
  r: number,
) {
  if (w < 0) w = 0;
  r = Math.min(r, w / 2, h / 2);
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

function escapeHtml(s: string): string {
  return String(s).replace(
    /[&<>'"]/g,
    (c) =>
      ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", "'": "&#39;", '"': "&quot;" })[c] as string,
  );
}

const FONT = "12px Inter, ui-sans-serif, system-ui, sans-serif";

export function drawBar(
  canvas: HTMLCanvasElement,
  data: BarDatum[],
  opts: { horizontal?: boolean; colors?: string[] } = {},
): ChartPoint[] {
  const surface = canvasSetup(canvas);
  if (!surface || !data.length) return [];
  const { ctx, w, h } = surface;
  const { horizontal = false, colors = [] } = opts;
  ctx.clearRect(0, 0, w, h);
  const text = cssVar("--ink");
  const muted = cssVar("--muted");
  const line = cssVar("--line");
  const track = cssVar("--pale");
  const fallback = cssVar("--navy");
  ctx.font = FONT;
  const max = Math.max(...data.map((d) => Number(d.value) || 0), 1);
  const points: ChartPoint[] = [];

  if (horizontal) {
    const left = Math.min(300, Math.max(175, w * 0.36));
    const right = 72;
    const top = 12;
    const bottom = 12;
    const row = (h - top - bottom) / data.length;
    data.forEach((d, i) => {
      const y = top + i * row;
      ctx.fillStyle = muted;
      ctx.textAlign = "right";
      ctx.textBaseline = "middle";
      const lines = wrapText(ctx, d.label, left - 20).slice(0, 3);
      lines.forEach((l, j) =>
        ctx.fillText(l, left - 11, y + row / 2 + (j - (lines.length - 1) / 2) * 13),
      );
      const trackW = Math.max(36, w - left - right);
      ctx.fillStyle = track;
      roundRect(ctx, left, y + row * 0.24, trackW, row * 0.52, 6);
      ctx.fill();
      const bw = trackW * (Number(d.value) / max);
      ctx.fillStyle = colors[i % colors.length] || fallback;
      roundRect(ctx, left, y + row * 0.24, bw, row * 0.52, 6);
      ctx.fill();
      ctx.fillStyle = text;
      ctx.textAlign = "right";
      ctx.font = "700 12px Inter, ui-sans-serif, system-ui, sans-serif";
      ctx.fillText(fmt.format(d.value), w - 12, y + row / 2);
      ctx.font = FONT;
      points.push({
        x: left + bw,
        y: y + row / 2,
        r: row * 0.35,
        html: `<strong>${escapeHtml(d.label)}</strong><br>${fmt.format(d.value)}`,
      });
    });
  } else {
    const left = 46;
    const right = 18;
    const top = 18;
    const bottom = 76;
    ctx.strokeStyle = line;
    ctx.beginPath();
    ctx.moveTo(left, top);
    ctx.lineTo(left, h - bottom);
    ctx.lineTo(w - right, h - bottom);
    ctx.stroke();
    const slot = (w - left - right) / data.length;
    data.forEach((d, i) => {
      const bw = Math.min(48, slot * 0.64);
      const bh = (h - top - bottom) * (Number(d.value) / max);
      const x = left + i * slot + (slot - bw) / 2;
      const y = h - bottom - bh;
      ctx.fillStyle = colors[i % colors.length] || fallback;
      roundRect(ctx, x, y, bw, bh, 6);
      ctx.fill();
      ctx.fillStyle = muted;
      ctx.textAlign = "center";
      ctx.save();
      ctx.translate(x + bw / 2, h - bottom + 8);
      ctx.rotate(-0.45);
      ctx.fillText(d.label.slice(0, 18), 0, 0);
      ctx.restore();
      ctx.fillStyle = text;
      ctx.fillText(fmt.format(d.value), x + bw / 2, y - 6);
      points.push({
        x: x + bw / 2,
        y,
        r: Math.max(bw / 2, 12),
        html: `<strong>${escapeHtml(d.label)}</strong><br>${fmt.format(d.value)}`,
      });
    });
  }
  return points;
}

export function drawLine(canvas: HTMLCanvasElement, data: LineDatum[]): ChartPoint[] {
  const surface = canvasSetup(canvas);
  if (!surface || data.length < 2) return [];
  const { ctx, w, h } = surface;
  ctx.clearRect(0, 0, w, h);
  const left = 48;
  const right = 20;
  const top = 20;
  const bottom = 42;
  const muted = cssVar("--muted");
  const line = cssVar("--line");
  const color = cssVar("--navy");
  const vals = data.map((d) => d.count);
  const min = Math.min(...vals);
  const max = Math.max(...vals);
  ctx.strokeStyle = line;
  ctx.fillStyle = muted;
  ctx.font = FONT;
  ctx.textAlign = "right";
  ctx.textBaseline = "alphabetic";
  for (let i = 0; i <= 4; i++) {
    const y = top + ((h - top - bottom) * i) / 4;
    ctx.beginPath();
    ctx.moveTo(left, y);
    ctx.lineTo(w - right, y);
    ctx.stroke();
    ctx.fillText(String(Math.round(max - ((max - min) * i) / 4)), left - 8, y + 4);
  }
  const pts = data.map((d, i) => ({
    x: left + ((w - left - right) * i) / (data.length - 1),
    y: top + ((h - top - bottom) * (max - d.count)) / (max - min || 1),
    d,
  }));
  ctx.strokeStyle = color;
  ctx.lineWidth = 3;
  ctx.beginPath();
  pts.forEach((p, i) => (i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y)));
  ctx.stroke();
  const points: ChartPoint[] = [];
  pts.forEach((p) => {
    ctx.fillStyle = color;
    ctx.beginPath();
    ctx.arc(p.x, p.y, 5, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = muted;
    ctx.textAlign = "center";
    ctx.fillText(p.d.year + (p.d.partial ? "*" : ""), p.x, h - bottom + 22);
    points.push({
      x: p.x,
      y: p.y,
      r: 12,
      html: `<strong>${p.d.year}${p.d.partial ? " (parziale)" : ""}</strong><br>${fmt.format(
        p.d.count,
      )} record`,
    });
  });
  return points;
}
