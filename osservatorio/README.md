# Osservatorio Orientamento — pacchetto statico

## Contenuto

Il pacchetto comprende un sito multipagina in HTML/CSS/JavaScript puro, i rapporti PDF dell’edizione pubblicata, dati CSV/JSON, configurazioni per Nginx e Apache, Dockerfile e script di anteprima locale.

## Anteprima locale

```bash
cd orientamento-osservatorio
python3 serve.py 8080
```

Aprire `http://localhost:8080`.

## Installazione semplice

Copiare l’intero contenuto della cartella nella document root del dominio. Esempio:

```bash
rsync -av --delete ./orientamento-osservatorio/ utente@server:/var/www/orientamento-sw.ai4educ.org/
```

Prima di usare `--delete`, creare un backup del sito attuale.

## Docker

```bash
docker compose up -d --build
```

Il sito sarà disponibile sulla porta `8080`.

## Nginx

È incluso `deploy/nginx.conf.example`. Adattare `server_name`, percorso e certificati TLS. Se un reverse proxy gestisce già HTTPS, è sufficiente servire la cartella come sito statico.

## Apache

Copiare `deploy/.htaccess` nella root pubblica e verificare che `mod_rewrite`, `mod_headers` e `mod_expires` siano attivi.

## Aggiornare la bibliografia

La versione inclusa contiene una selezione strutturata ricostruita dai dati pubblici. Il sito precedente dichiara 138 riferimenti. Per importare il corpus completo:

1. preparare un CSV con colonne `anno,titolo,autori,tipologia,fonte,aree,doi`;
2. eseguire:

```bash
python3 tools/csv_to_json.py bibliografia-completa.csv assets/data/bibliografia.json
```

3. rigenerare le schede HTML oppure integrare il JSON con un piccolo renderer client/server. Nella versione consegnata le schede sono già presenti in `bibliografia.html` per funzionare anche aprendolo da file locale.

## Controlli editoriali obbligatori

Prima della pubblicazione definitiva:

- validare i conteggi e le sovrapposizioni tra i corpus;
- riallineare la classificazione dei 46 studi dell’Area 1, poiché 4 RCT + 38 controllati = 42;
- verificare la distinzione tra 36 fonti narrative e 33 riferimenti unici dell’Area 4;
- inserire autori, affiliazioni, ORCID, contatti, licenze e finanziamenti;
- controllare DOI, titoli e metadati bibliografici;
- sostituire la selezione bibliografica con il corpus completo;
- eseguire test WCAG 2.2 AA e cross-browser.

## Struttura

- `index.html`: home;
- `risultati.html`: sintesi integrata;
- `aree/`: quattro pagine di area;
- `metodo.html`: metodologia;
- `dati.html`: query e dataset;
- `bibliografia.html`: filtri bibliografici;
- `download.html`: rapporti e dataset;
- `informazioni.html`: autori, licenze e citazione;
- `assets/`: CSS, JS, dati e logo;
- `downloads/`: PDF incorporati;
- `deploy/`: configurazioni server.

## Licenza

Il codice frontend del pacchetto è fornito per l’uso nel progetto. La licenza dei rapporti, dei dataset e dei contenuti scientifici deve essere definita dai titolari prima della redistribuzione pubblica.
