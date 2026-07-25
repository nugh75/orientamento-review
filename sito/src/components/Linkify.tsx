const URL_RE = /(https?:\/\/[^\s]+)/;

/** Rende cliccabili gli URL contenuti in un testo semplice. */
export function Linkify({ text }: { text: string }) {
  if (!URL_RE.test(text)) return <>{text}</>;
  return (
    <>
      {text.split(URL_RE).map((part, i) =>
        part.startsWith("http") ? (
          <a key={i} href={part} target="_blank" rel="noopener">
            {part}
          </a>
        ) : (
          <span key={i}>{part}</span>
        ),
      )}
    </>
  );
}
