/** Sezione dedicata alla revisione sistematica tematica (competenze, transizioni, IA e green guidance). */
export function ThematicReviewSection() {
  return (
    <section className="results section" id="revisione-tematica">
      <div className="section-heading compact">
        <p className="eyebrow">Area 4 · Revisione Sistematica Tematica (Corpus 878 Contributi)</p>
        <h2>Competenze, transizioni, intelligenza artificiale e sostenibilità</h2>
        <p>Revisione sistematica della letteratura con mappatura delle evidenze e sintesi narrativa (ricerca del 19/07/2026 su OpenAlex, Semantic Scholar, Crossref e CORE): come l'orientamento sostiene le scelte, quali funzioni dell'IA sono supportate da evidenze e come la transizione verde ridefinisce le competenze.</p>
      </div>

      <div className="result-cards result-cards--three">
        <article><strong>878</strong><span>Contributi mappati</span><small>Corpus ampio in 6 profili tematici, con 1.183 esclusioni registrate dopo il controllo di pertinenza e 57 query documentate.</small></article>
        <article><strong>86,3%</strong><span>Record con DOI</span><small>758 record rintracciabili tramite DOI, 120 senza DOI (tesi, report, atti); 24 record classificati come malformati o contaminati ed esclusi dalle conclusioni.</small></article>
        <article><strong>36</strong><span>Fonti del nucleo narrativo</span><small>Selezionate per pertinenza, tracciabilità e funzione argomentativa: teoria, interventi, costrutti di carriera, autoregolazione, IA e sostenibilità.</small></article>
      </div>

      <div className="data-card data-card--spaced">
        <div className="data-card-header">
          <span className="data-card-badge">Profilo del corpus e qualità delle fonti</span>
          <span className="data-card-meta">Tabella 3 della revisione tematica</span>
        </div>
        <div className="data-table-wrapper">
          <table className="data-table">
            <thead>
              <tr><th>Indicatore</th><th>Valore</th><th>Interpretazione</th></tr>
            </thead>
            <tbody>
              <tr><td className="cell-strong">Record inclusi nella mappa</td><td className="cell-strong">878</td><td>Ampia copertura tematica; qualità e pertinenza non uniformi.</td></tr>
              <tr><td className="cell-strong">Record esclusi dalla pipeline</td><td className="cell-strong">1.183</td><td>Esclusioni registrate dopo controllo di pertinenza.</td></tr>
              <tr><td className="cell-strong">Record con DOI</td><td className="cell-strong">758 (86,3%)</td><td>Rintracciabilità elevata, ma non equivalente a validità metodologica.</td></tr>
              <tr><td className="cell-strong">Record senza DOI</td><td className="cell-strong">120 (13,7%)</td><td>Comprendono tesi, report, atti e record incompleti.</td></tr>
              <tr><td className="cell-strong">Record malformati/contaminati</td><td className="cell-strong">24</td><td>Non utilizzati per sostenere conclusioni sostantive.</td></tr>
              <tr className="total-row"><td className="cell-strong">Fonti del nucleo narrativo</td><td className="cell-strong">36</td><td className="cell-strong">Selezionate per pertinenza, tracciabilità e funzione argomentativa.</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <div className="data-card data-card--spaced">
        <div className="data-card-header">
          <span className="data-card-badge">Valutazione della forza dell'evidenza</span>
          <span className="data-card-meta">Livelli A–D usati nella sintesi (Tabella 2.6)</span>
        </div>
        <div className="data-table-wrapper">
          <table className="data-table">
            <thead>
              <tr><th>Livello</th><th>Tipi di studio</th><th>Uso nella sintesi</th><th>Cautela</th></tr>
            </thead>
            <tbody>
              <tr><td className="cell-strong">A</td><td>Revisioni sistematiche, meta-analisi, studi longitudinali o controllati</td><td>Definizione dei risultati più robusti e dei limiti ricorrenti</td><td>Eterogeneità degli studi inclusi e trasferibilità tra contesti.</td></tr>
              <tr><td className="cell-strong">B</td><td>Quasi-esperimenti, studi osservazionali con strumenti validati, mixed methods</td><td>Associazioni e cambiamenti in popolazioni definite</td><td>Selezione dei campioni, confondenti e durata limitata.</td></tr>
              <tr><td className="cell-strong">C</td><td>Studi qualitativi, casi, piloti, valutazioni di usabilità</td><td>Esperienza, accettabilità, fattibilità e condizioni d'uso</td><td>Non equivalgono a prove di efficacia o impatto.</td></tr>
              <tr><td className="cell-strong">D</td><td>Contributi teorici, policy, prototipi non valutati</td><td>Definizioni, ipotesi e criteri progettuali</td><td>Richiedono verifica empirica.</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <div className="data-card data-card--spaced">
        <div className="data-card-header">
          <span className="data-card-badge">Costrutti complementari</span>
          <span className="data-card-meta">Definizioni operative e cautele interpretative (Tabella 4.1)</span>
        </div>
        <div className="data-table-wrapper">
          <table className="data-table">
            <thead>
              <tr><th>Costrutto</th><th>Definizione operativa</th><th>Cautela interpretativa</th><th>Fonti</th></tr>
            </thead>
            <tbody>
              <tr><td className="cell-strong">Autoefficacia decisionale di carriera</td><td>Credenza di poter svolgere compiti necessari alla decisione.</td><td>Non coincide con la qualità oggettiva della scelta né con l'assenza di indecisione.</td><td className="cell-muted">Creed, Patton & Prideaux, 2006; Masi et al., 2025</td></tr>
              <tr><td className="cell-strong">Adattabilità di carriera</td><td>Risorse per affrontare compiti, transizioni e cambiamenti.</td><td>Non è un tratto isolato e interagisce con identità, supporto e contesto.</td><td className="cell-muted">Kvasková et al., 2023</td></tr>
              <tr><td className="cell-strong">Career management skills</td><td>Competenze di esplorazione, networking, pianificazione e gestione del percorso.</td><td>La relazione con occupabilità e scelta dipende dalle opportunità formative e lavorative.</td><td className="cell-muted">Hooley & Taylor, 2014; Jackson & Wilton, 2017</td></tr>
              <tr><td className="cell-strong">Apprendimento autoregolato</td><td>Pianificazione, monitoraggio e regolazione di strategie, motivazione e comportamento.</td><td>È una risorsa trasversale e non una misura diretta di orientamento.</td><td className="cell-muted">Donker et al., 2014; Jansen et al., 2019</td></tr>
              <tr><td className="cell-strong">Competenze di sostenibilità</td><td>Capacità sistemiche, normative, anticipatorie e collaborative.</td><td>Non coincidono con le sole skill tecniche richieste da specifici green jobs.</td><td className="cell-muted">Montanari, Agostini & Francesconi, 2023</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <div className="data-card data-card--spaced">
        <div className="data-card-header">
          <span className="data-card-badge">Condizioni di efficacia degli interventi</span>
          <span className="data-card-meta">Che cosa rende efficace un intervento di orientamento (Tabella 5.1)</span>
        </div>
        <div className="data-table-wrapper">
          <table className="data-table">
            <thead>
              <tr><th>Condizione</th><th>Implicazione</th><th>Fonti</th></tr>
            </thead>
            <tbody>
              <tr><td className="cell-strong">Continuità</td><td>Interventi distribuiti e accompagnati da follow-up sono più adatti a osservare sviluppo e revisione delle scelte.</td><td className="cell-muted">Wang, Li & Wang, 2024; Yuen et al., 2022</td></tr>
              <tr><td className="cell-strong">Esperienze autentiche</td><td>Tirocini, compiti professionali e contatto con contesti reali rendono più concreto l'apprendimento di carriera.</td><td className="cell-muted">Hooley & Taylor, 2014; Gundy, Meijers & Kuijpers, 2011</td></tr>
              <tr><td className="cell-strong">Dialogo riflessivo</td><td>La discussione su esperienze e futuro sostiene l'attribuzione di significato e la competenza progettuale.</td><td className="cell-muted">Mittendorff et al., 2012; Margottini, 2023, 2024</td></tr>
              <tr><td className="cell-strong">Personalizzazione</td><td>L'adattamento a bisogni, risorse e barriere migliora la pertinenza dell'intervento.</td><td className="cell-muted">Yuen et al., 2022; Sampaio et al., 2025</td></tr>
              <tr><td className="cell-strong">Valutazione multilivello</td><td>Occorre distinguere soddisfazione, apprendimento, cambiamento decisionale e transizione effettiva.</td><td className="cell-muted">Wang, Li & Wang, 2024; Sampaio et al., 2025</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <div className="data-card data-card--spaced">
        <div className="data-card-header">
          <span className="data-card-badge">Intelligenza artificiale nell'orientamento</span>
          <span className="data-card-meta">Funzioni, evidenze e condizioni di sicurezza (Tabella 9.1)</span>
        </div>
        <div className="data-table-wrapper">
          <table className="data-table">
            <thead>
              <tr><th>Funzione</th><th>Evidenza</th><th>Uso appropriato</th><th>Condizione di sicurezza</th></tr>
            </thead>
            <tbody>
              <tr><td className="cell-strong">Informazione e procedure</td><td>Evidenza relativamente più solida per accesso e tempestività.</td><td>FAQ, requisiti, scadenze e rinvio a fonti ufficiali.</td><td>Base documentale aggiornata, fonti visibili ed escalation umana.</td></tr>
              <tr><td className="cell-strong">Esplorazione e autovalutazione</td><td>Promettente ma dipendente da dati, strumenti e contesto.</td><td>Generazione di domande, confronto di scenari e preparazione al colloquio.</td><td>Nessuna diagnosi automatica e possibilità di correggere dati e ipotesi.</td></tr>
              <tr><td className="cell-strong">Raccomandazione di percorsi</td><td>Evidenza tecnica spesso più sviluppata dell'evidenza sugli esiti reali.</td><td>Supporto preliminare alla ricerca di alternative.</td><td>Spiegazione dei criteri, controllo dei bias e revisione professionale.</td></tr>
              <tr><td className="cell-strong">Mentoring conversazionale</td><td>Prevalenza di studi pilota, qualitativi o di breve durata.</td><td>Feedback, riflessione guidata e continuità tra gli incontri.</td><td>Confini espliciti, tutela dei dati e invio a professionisti nei casi complessi.</td></tr>
              <tr><td className="cell-strong">Decisioni ad alto impatto</td><td>Evidenza insufficiente per autonomia operativa.</td><td>Nessuna decisione finale automatica.</td><td>Responsabilità umana, contestabilità e documentazione.</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <div className="data-card data-card--spaced">
        <div className="data-card-header">
          <span className="data-card-badge">Modello operativo in cinque fasi</span>
          <span className="data-card-meta">Ruoli dell'IA e responsabilità umana (Tabella 11.1)</span>
        </div>
        <div className="data-table-wrapper">
          <table className="data-table">
            <thead>
              <tr><th>Fase</th><th>Attività</th><th>Contributo possibile dell'IA</th><th>Responsabilità umana</th></tr>
            </thead>
            <tbody>
              <tr><td className="cell-strong">1. Chiarire</td><td>Definire problema, vincoli, tempi, attori e criteri.</td><td>Raccogliere informazioni iniziali e strutturare domande.</td><td>Valutare complessità, vulnerabilità e bisogno di invio.</td></tr>
              <tr><td className="cell-strong">2. Esplorare</td><td>Ricercare percorsi, professioni, requisiti ed esperienze.</td><td>Ampliare scenari, recuperare fonti e organizzare dati.</td><td>Verificare fonti, evitare stereotipi e restringimenti prematuri.</td></tr>
              <tr><td className="cell-strong">3. Riflettere</td><td>Interpretare alternative rispetto a esperienze, valori e risorse.</td><td>Generare prompt riflessivi e sintesi provvisorie.</td><td>Sostenere narrazione, ambivalenza e autonomia.</td></tr>
              <tr><td className="cell-strong">4. Decidere e pianificare</td><td>Confrontare alternative, definire obiettivi, passi e supporti.</td><td>Simulare scenari e produrre checklist.</td><td>Assumere responsabilità professionale e garantire contestabilità.</td></tr>
              <tr><td className="cell-strong">5. Monitorare e rivedere</td><td>Raccogliere feedback, aggiornare portfolio e piano.</td><td>Promemoria, visualizzazione dei progressi e organizzazione dei dati.</td><td>Interpretare gli esiti e normalizzare la revisione del progetto.</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <details className="data-card data-card--spaced evidence-matrix">
        <summary>
          <span className="data-card-badge">Matrice delle evidenze essenziali</span>
          <strong>Le 20 fonti chiave: disegno, contributo e limite inferenziale (Appendice B)</strong>
        </summary>
        <div className="data-table-wrapper">
          <table className="data-table">
            <thead>
              <tr><th>Fonte</th><th>Disegno</th><th>Contributo</th><th>Limite</th></tr>
            </thead>
            <tbody>
              <tr><td className="cell-strong">Margottini, 2023; 2024</td><td>Analisi teorico-critica e di policy</td><td>Definisce l'orientamento come processo formativo, curricolare e riflessivo; discute tutor ed e-portfolio.</td><td className="cell-muted">Non stima effetti causali di interventi.</td></tr>
              <tr><td className="cell-strong">Margottini, La Rocca & Rossi, 2017</td><td>Studio su competenze strategiche, prospettiva temporale e narrazione</td><td>Collega orientamento, autoregolazione, temporalità e dispositivi narrativi.</td><td className="cell-muted">Trasferibilità dipendente da setting e strumenti.</td></tr>
              <tr><td className="cell-strong">Wang, Li & Wang, 2024</td><td>Revisione sistematica</td><td>Esiti generalmente favorevoli degli interventi per studenti delle superiori.</td><td className="cell-muted">Eterogeneità di programmi e misure.</td></tr>
              <tr><td className="cell-strong">Yuen et al., 2022</td><td>Longitudinale mixed methods</td><td>Valore di un intervento strengths-based prolungato per studenti con SEN.</td><td className="cell-muted">Setting e popolazione circoscritti.</td></tr>
              <tr><td className="cell-strong">Sampaio et al., 2025</td><td>Valutazione di programma</td><td>Associazione tra intervento, adattamento accademico e successo in higher education.</td><td className="cell-muted">Durata e contesto limitano la generalizzazione.</td></tr>
              <tr><td className="cell-strong">Creed, Patton & Prideaux, 2006</td><td>Longitudinale cross-lagged</td><td>Relazione reciproca tra CDMSE e indecisione senza causalità automatica.</td><td className="cell-muted">Misure e contesto specifici.</td></tr>
              <tr><td className="cell-strong">Kvasková et al., 2023</td><td>Tre onde longitudinali</td><td>Relazioni tra adattabilità, CDMSE, identità e soddisfazione di vita.</td><td className="cell-muted">Mediazioni non uniformi.</td></tr>
              <tr><td className="cell-strong">Masi et al., 2025</td><td>Valutazione di app mobile</td><td>Miglioramento della CDMSE nel campione.</td><td className="cell-muted">Contesto specifico e follow-up limitato.</td></tr>
              <tr><td className="cell-strong">Gundy, Meijers & Kuijpers, 2011</td><td>Studio osservazionale VET</td><td>Dialogo su esperienze concrete e futuro associato a competenze di carriera.</td><td className="cell-muted">Non stabilisce causalità.</td></tr>
              <tr><td className="cell-strong">Mittendorff et al., 2012</td><td>Studio sui profili di guida degli insegnanti</td><td>Il dialogo docente collega esperienza e futuro e sostiene l'apprendimento di carriera.</td><td className="cell-muted">Dipendenza dal contesto VET.</td></tr>
              <tr><td className="cell-strong">Donker et al., 2014</td><td>Meta-analisi</td><td>Le strategie SRL migliorano mediamente il rendimento.</td><td className="cell-muted">Non è una meta-analisi di orientamento.</td></tr>
              <tr><td className="cell-strong">Jansen et al., 2019</td><td>Meta-analisi</td><td>L'SRL media solo in parte gli effetti degli interventi sul rendimento.</td><td className="cell-muted">Eterogeneità e focus accademico.</td></tr>
              <tr><td className="cell-strong">Dignath et al., 2023</td><td>Meta-analisi</td><td>Il monitoraggio è più efficace con partecipazione attiva degli studenti.</td><td className="cell-muted">Esiti prevalentemente di apprendimento.</td></tr>
              <tr><td className="cell-strong">Herath et al., 2024</td><td>Revisione</td><td>Mappa tecnologie computer-assisted per la pianificazione di carriera.</td><td className="cell-muted">Qualità e maturità eterogenee.</td></tr>
              <tr><td className="cell-strong">Assayed, Alkhatib & Shaalan, 2024</td><td>Revisione sistematica</td><td>Campo dei chatbot nell'advising dominato da studi di accettabilità.</td><td className="cell-muted">Limitata evidenza di lungo periodo.</td></tr>
              <tr><td className="cell-strong">Chang et al., 2024</td><td>Studio qualitativo, n=18</td><td>Immediatezza e ownership percepite; timori per bias, privacy e disinformazione.</td><td className="cell-muted">Campione piccolo e nessun esito longitudinale.</td></tr>
              <tr><td className="cell-strong">Ebihara et al., 2025</td><td>Studio comparativo</td><td>Fattibilità di un mentore generativo in contesto clinico.</td><td className="cell-muted">Non equivale a career counseling generale.</td></tr>
              <tr><td className="cell-strong">Köbis & Mehner, 2021</td><td>Analisi etica</td><td>Autonomia, responsabilità, trasparenza, privacy e dipendenza.</td><td className="cell-muted">Contributo concettuale.</td></tr>
              <tr><td className="cell-strong">Montanari, Agostini & Francesconi, 2023</td><td>Scoping review scientometrica</td><td>Distingue green skills tecniche e sustainability competences.</td><td className="cell-muted">Campo terminologicamente dinamico.</td></tr>
              <tr><td className="cell-strong">Gasparini et al., 2025</td><td>Analisi occupazionale</td><td>Molte occupazioni della transizione richiedono skill digitali e generali.</td><td className="cell-muted">Risultati dipendenti da tassonomie e perimetro.</td></tr>
              <tr><td className="cell-strong">Rochat, 2024</td><td>Contributo teorico-pratico</td><td>Collega tipi di intervento di green guidance a problemi differenti.</td><td className="cell-muted">Richiede ulteriore validazione empirica.</td></tr>
            </tbody>
          </table>
        </div>
      </details>

      <div className="data-note">
        <strong>ℹ Nota metodologica:</strong> la revisione non combina statisticamente gli effetti (nessuna meta-analisi) per l'eterogeneità di popolazioni, interventi ed esiti. Il triage iniziale è stato assistito da un modello linguistico con verifica umana; la sintesi narrativa si fonda su un nucleo di 36 fonti ad alta pertinenza. Rapporto integrale scaricabile nella sezione <a href="#dati">Download</a>.
      </div>
    </section>
  );
}
