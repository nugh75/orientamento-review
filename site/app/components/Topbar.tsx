import { content, type Version } from "../content";
import { VersionSwitcher } from "./VersionSwitcher";

interface Props {
  version: Version;
  onChange: (v: Version) => void;
}

export function Topbar({ version, onChange }: Props) {
  const c = content[version];
  return (
    <header className="topbar">
      <a className="brand" href="#inizio">Osservatorio Linee guida per l’orientamento</a>
      <VersionSwitcher version={version} onChange={onChange} ariaLabel="Selettore versione dell'Osservatorio" />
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
