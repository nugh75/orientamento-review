/** Sintesi finale integrata e cautela interpretativa (identica in entrambe le versioni). */
export function IntegritySection() {
  return (
    <section className="integrity section" id="integrita">
      <p className="eyebrow">Sintesi finale integrata e cautela interpretativa</p>
      <h2>Confronto trasversale tra le review: cosa dimostra la ricerca e quali sono le differenze</h2>

      <div className="comparison-grid comparison-grid--spaced">
        <article>
          <span>AREA 1 · RICERCA INTERNAZIONALE</span>
          <h3>Ricerca Internazionale (46 Studi)</h3>
          <p><strong>Cosa dimostra:</strong> Gli interventi strutturati di Life Design e career construction producono effetti causali provati su career adaptability ed autoefficacia (4 RCT, 38 controllati).<br/>
          <strong>Differenza chiave:</strong> Dimostra che l'<em>impianto concettuale</em> delle Linee guida è teoricamente solido ed efficace, ma si basa su letteratura prevalentemente internazionale.</p>
        </article>

        <article>
          <span>AREA 2 · RICERCA ITALIANA</span>
          <h3>Ricerca Italiana (24 Studi)</h3>
          <p><strong>Cosa dimostra:</strong> In Italia esiste 1 solo studio quasi-sperimentale con controllo (Santilli et al. 2026) e 0 RCT, con prevalenza di studi descrittivi e correlazionali.<br/>
          <strong>Differenza chiave:</strong> Rivela il <em>divario tra la spinta istituzionale della riforma e la scarsità di valutazioni d'impatto causale</em> condotte sul campo nelle scuole italiane.</p>
        </article>

        <article>
          <span>AREA 3 · MAPPA EDITORIALE E NORMATIVA</span>
          <h3>Reattività Editoriale (+130,2%)</h3>
          <p><strong>Cosa dimostra:</strong> L'espansione quantitativa della produzione scientifica ed empirica italiana dopo il D.M. 328/2022.<br/>
          <strong>Differenza chiave:</strong> Misura la <em>risposta editoriale e la produzione di studi</em> in Italia, ma non isola l'efficacia diretta sugli studenti. Solo il 15,5%–22,4% del corpus integrato post-decreto richiama esplicitamente la norma.</p>
        </article>
      </div>

      <p className="integrity-note"><strong>Cautela interpretativa sui fattori concomitanti:</strong> L'incremento delle pubblicazioni (+130,2% sul corpus integrato) e la validità teorica del Life Design non costituiscono una prova di causalità diretta del solo D.M. 328/2022. La riforma PNRR 1.4, la formazione massiva dei docenti tutor ed orientatori, la piattaforma Unica, i finanziamenti universitari ed la digitalizzazione post-pandemica agiscono simultaneamente come fattori di contesto sovrapposti. L'Osservatorio raccomanda per la ricerca futura l'avvio di indagini longitudinali e sperimentali controllate su scala nazionale.</p>
    </section>
  );
}
