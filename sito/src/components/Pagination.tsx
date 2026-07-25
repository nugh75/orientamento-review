interface Props {
  current: number;
  total: number;
  onChange: (page: number) => void;
}

export function Pagination({ current, total, onChange }: Props) {
  if (total <= 1) return null;
  const nums: number[] = [];
  for (let i = 1; i <= total; i++) {
    if (i === 1 || i === total || Math.abs(i - current) <= 2) nums.push(i);
  }
  const items: (number | "gap")[] = [];
  let prev = 0;
  for (const n of nums) {
    if (n - prev > 1) items.push("gap");
    items.push(n);
    prev = n;
  }
  return (
    <nav className="pagination" aria-label="Paginazione">
      <button onClick={() => onChange(Math.max(1, current - 1))} aria-label="Pagina precedente">
        ‹
      </button>
      {items.map((n, i) =>
        n === "gap" ? (
          <span key={`gap-${i}`}>…</span>
        ) : (
          <button
            key={n}
            className={n === current ? "active" : ""}
            aria-current={n === current ? "page" : undefined}
            onClick={() => onChange(n)}
          >
            {n}
          </button>
        ),
      )}
      <button onClick={() => onChange(Math.min(total, current + 1))} aria-label="Pagina successiva">
        ›
      </button>
    </nav>
  );
}
