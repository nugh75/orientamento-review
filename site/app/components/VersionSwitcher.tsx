import { versionSwitcherLabels, type Version } from "../content";

interface Props {
  version: Version;
  onChange: (v: Version) => void;
  ariaLabel: string;
}

export function VersionSwitcher({ version, onChange, ariaLabel }: Props) {
  return (
    <div className="version-switcher" aria-label={ariaLabel}>
      {(["2.3", "2.2"] as const).map((v) => (
        <button
          key={v}
          type="button"
          className={version === v ? "active" : ""}
          onClick={() => onChange(v)}
        >
          {versionSwitcherLabels[v]}
        </button>
      ))}
    </div>
  );
}
