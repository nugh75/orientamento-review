# Review sistematica sull’orientamento — sito

Applicazione React (Vite + TypeScript) che pubblica la mappa sistematica delle evidenze
sull’orientamento e sul D.M. 328/2022. Sostituisce i due siti precedenti (`site/` in Next.js
e `osservatorio/` statico), di cui conserva l’identità grafica: palette navy, carattere Inter,
card e badge del precedente Osservatorio.

## Contenuti

Sette viste, tutte alimentate da dati statici inclusi nel bundle:

| Vista | Contenuto |
| --- | --- |
| Home | Indicatori del corpus, aree di esito, percorsi di consultazione |
| Rapporto | Documento integrale con indice laterale e ricerca nel testo |
| Grafici | Otto visualizzazioni su canvas, con tooltip |
| Tabelle | 14 dataset filtrabili ed esportabili, più le 26 tabelle del rapporto |
| Figure | Galleria delle 18 figure con lightbox |
| Bibliografia | 469 riferimenti con filtri per anno, sezione e iniziale |
| Download | Rapporto, registro integrale e dataset CSV |

## Sviluppo

```bash
npm install
npm run dev      # server di sviluppo
npm run build    # controllo dei tipi e build di produzione in dist/
```

## Pubblicazione

```bash
docker compose up -d --build
```

Due servizi: `orientamento-sw` (nginx, `127.0.0.1:8130`) e `report-writer`
(`127.0.0.1:8131`). Entrambi montano `public/data`, quindi il rapporto salvato dall'editor
è servito subito, senza ricostruire l'immagine. Il tunnel instrada
`orientamento-sw.ai4educ.org`.

## Editor del rapporto

Il rapporto non è compilato nel bundle: sta in `public/data/report.html` ed è caricato a
runtime. Questo permette di modificarlo dal sito con un editor HTML in stile Moodle
(grassetto, corsivo, titoli, elenchi, citazioni, collegamenti).

- Il pulsante «✏️ Modifica» compare da solo a chi è autorizzato: all'apertura della vista
  il frontend chiama `GET /api/report/whoami`, che risponde con l'identità riconosciuta da
  ai4auth. Per gli altri la risposta è 401 o 403 e la barra non viene disegnata.
- Il permesso vero è sul salvataggio: `POST /api/report` passa da `auth_request` verso
  ai4auth e `report-writer` accetta solo utenti nei gruppi di `EDITOR_GROUPS`
  (`admins` per impostazione predefinita, modificabile in `docker-compose.yml`).
  Gli utenti e i gruppi si gestiscono dalla console ai4educ.
- Il blocco nginx sull'host va installato una volta sola, con privilegi di amministratore:

  ```bash
  sudo ./deploy/enable-report-auth.sh
  ```

  Lo script fa il backup del vhost, aggiunge le due location e ripristina il file
  precedente se `nginx -t` fallisce. È rilanciabile: riscrive il blocco se l'ha generato
  lui, si ferma se trova un `ai4auth` di altra provenienza. La lettura del sito resta
  pubblica: è protetto solo il prefisso `/api/report`. Se la console rigenera i vhost
  forward-auth, verifica che quel blocco sia ancora presente.

Con `npm run dev` non ci sono né nginx né ai4auth: un middleware di Vite risponde sullo
stesso percorso e scrive direttamente il file, così l'editor è utilizzabile anche in locale.

Le modifiche salvate cambiano un file versionato: dopo una sessione di editing conviene
rivedere il diff e fare commit.

## Origine dei dati

I dati provengono dal pacchetto `sito_review_orientamento_v45` e, a monte, da
`orientamento-scripts.zip`:

- `src/data/site-data.json` — 21 collezioni (studi, query, bibliografia, metodi, copertura…);
- `public/data/report.html` — rapporto integrale, blocco HTML preservato, servito a runtime;
- `src/data/figures.json` — didascalie e categorie delle figure;
- `public/data`, `public/downloads`, `public/media` — CSV, rapporti e immagini.

Per aggiornare i dati occorre rigenerare questi file dal pacchetto di origine: le viste li
leggono senza trasformazioni ulteriori.
