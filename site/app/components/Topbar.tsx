import { content } from "../content";

export function Topbar() {
  const c = content["2.3"];
  return (
    <header className="topbar">
      <a className="brand" href="#inizio">Osservatorio Linee guida per l’orientamento</a>
      <nav aria-label="Navigazione principale">
        {c.navLinks.map((link) => (
          <a key={link.href} href={link.href}>{link.label}</a>
        ))}
      </nav>
      <a className="protocol-link" href={c.reportHref} download>
        <span aria-hidden="true">▤</span> Scarica {c.reportLabel}
      </a>
    </header>
  );
}
