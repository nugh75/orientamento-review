# Osservatorio sull’orientamento — sito

Applicazione React (Vite + TypeScript) che pubblica la mappa sistematica delle evidenze
sull’orientamento e sul D.M. 328/2022. Sostituisce i due siti precedenti (`site/` in Next.js
e `osservatorio/` statico), di cui conserva l’identità grafica: palette navy, carattere Inter,
card e badge dell’Osservatorio.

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

Il sito risponde su `127.0.0.1:8130`, servito da nginx e instradato dal tunnel su
`orientamento-sw.ai4educ.org`.

## Origine dei dati

I dati provengono dal pacchetto `sito_review_orientamento_v45` e, a monte, da
`orientamento-scripts.zip`:

- `src/data/site-data.json` — 21 collezioni (studi, query, bibliografia, metodi, copertura…);
- `src/data/report.html` — rapporto integrale, blocco HTML preservato;
- `src/data/figures.json` — didascalie e categorie delle figure;
- `public/data`, `public/downloads`, `public/media` — CSV, rapporti e immagini.

Per aggiornare i dati occorre rigenerare questi file dal pacchetto di origine: le viste li
leggono senza trasformazioni ulteriori.
