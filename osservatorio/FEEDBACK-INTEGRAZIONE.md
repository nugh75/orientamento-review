# FEEDBACK — Integrazione bibliografia

**Data:** 2026-07-22 17:00

## Riepilogo

| Voce | Numero |
|------|--------|
| Vecchi riferimenti esistenti (nuovo sito, già con aree) | 45 |
| Integrati da bibliography.ts (principale) | 102 |
| Integrati da bibliography.ts (letteratura grigia) | 12 |
| Duplicati rimossi | 1 |
| **Totale corpus** | **159** |
| Con DOI | 93 (58%) |
| Senza DOI | 66 (42%) |

## Assegnazione automatica aree

- **33** voci `thematic-review` → Area 4 (automatico, affidabilità 90%)
- **26** voci con area già presente nel nuovo sito
- **104** voci **senza area** — da revisionare manualmente

## Distribuzione aree nel corpus

- Area 1: 2 voci
- Area 2: 6 voci
- Area 3: 13 voci
- Area 4: 43 voci
- *Senza area: 104 voci* ⚠️

## Tipologie presenti (14 tipi)

`journal-article` (112), `article` (10), `book-chapter` (10), `book` (6), `report` (5),
`conference-paper` (3), `nota istituzionale` (3), `articolo professionale` (2),
`materiale professionale` (2), `documento scolastico` (2), `dissertation` (1),
`monograph` (1), `normativa` (1), `materiale istituzionale` (1)

## Voci senza area (da revisionare) — 104

84 dalla bibliografia principale + 8 dalla letteratura grigia + 12 già presenti senza area.
Attribuzione automatica solo per `reviewCategory: "thematic-review"` → Area 4.
Il resto richiede classificazione manuale in base al contenuto.

## Voci senza DOI/URL — 66

Inclusi libri, capitoli, report, letteratura grigia e normativa. Le voci senza DOI
mostrano comunque il pulsante "Copia citazione" ma senza link DOI.

## Controlli editoriali richiesti

- [ ] Assegnare le aree alle 104 voci senza area
- [ ] Validare conteggi e sovrapposizioni tra i corpus
- [ ] Riallineare classificazione 46 studi Area 1 (4 RCT + 38 controllati = 42)
- [ ] Verificare distinzione 36 fonti narrative / 33 riferimenti unici Area 4
- [ ] Inserire autori, affiliazioni, ORCID, contatti, licenze, finanziamenti
- [ ] Controllare DOI, titoli e metadati bibliografici
- [ ] Test WCAG 2.2 AA e cross-browser

## File aggiornati

- `assets/data/bibliografia.json` — 159 record
- `assets/data/bibliografia.csv` — 159 righe
- `bibliografia.html` — pagina con filtri e tutte le voci
- `tools/integrate_bibliography.py` — script di integrazione riutilizzabile
