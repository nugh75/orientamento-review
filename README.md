# orientamento-review

Review sistematica sull’orientamento — D.M. 328/2022.

Il repository contiene un solo progetto: [`sito/`](sito/), l’applicazione React
che pubblica la mappa sistematica delle evidenze sull’orientamento.

```bash
cd sito
npm install
npm run dev                    # sviluppo
docker compose up -d --build   # pubblicazione su 127.0.0.1:8130
```

Il sito è instradato su `orientamento-sw.ai4educ.org`. Struttura, dati e
procedura di aggiornamento sono descritti in [`sito/README.md`](sito/README.md).

## Materiali storici

I due siti precedenti (`site/` in Next.js e `osservatorio/` statico) sono stati
sostituiti il 25 luglio 2026 e conservati in
`~/ARCHIVIO-siti-orientamento-2026-07-25.zip`.

Rapporti PDF, dati grezzi della ricerca e script della pipeline non più usati
dal sito sono in `~/archivio-orientamento/`, che ne documenta provenienza e
ripristino.
