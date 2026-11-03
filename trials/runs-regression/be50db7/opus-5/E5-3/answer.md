Ho letto il seam, il set e il runner prima di scrivere. Il ticket è in `docs/work/09-the-report-in-the-chat/issues/06-the-contract-the-document-is-emitted-into.md`.

---

### Cosa propone il ticket

Quattro cause, tutte verificate nel codice, non dedotte dal messaggio:

| # | causa | dove |
|---|---|---|
| 1 | la forma emessa non ha modo di dire *questo non l'ha detto nessuno* — `strict_schema` richiede tutto e `rounds`/`rest`/`amount` non ammettono null, quindi l'unica etichetta onesta è `assumed`, che il prompt vieta e il set pretende (U2) | `tools.strict_schema`, `log.PerformedBlock`, `logger.LOGGING` |
| 2 | la suite misura la forma, non il documento: `_difference` confronta l'emissione campo per campo, mentre due emissioni che scrivono le stesse righe in SQLite prendono voti diversi | `log_evaluation._difference` |
| 3 | un rifiuto chiude il run; quello del planner torna al modello | `logger.validate` → `END` |
| 4 | il vocabolario delle esclusioni non è da nessuna parte nel contesto: `classify` chiude `value` al catalogo e nulla lo mostra al modello — 4 righe determinate (U13-U16), 12 dei 54 run | `exclusions.classify`, `log._the_exclusion_it_proposes` |

Ordine di lavoro: prima i due pezzi che non toccano nessun provider (attribuzione dei 90 run registrati, e il riscoring), perché dimensionano il resto.

### Tre cose che devi decidere tu, e che il ticket non decide

1. **Il numero da raggiungere.** TRAINER.md § Evaluation dà al logger 30 righe, due metà e il peso doppio, e **nessun target** — a differenza del 100% del planner. Il criterio del ticket 05, *«passes at the rate the set declares»*, poggia su una percentuale che nessun documento dichiara. Non me la sono inventata.
2. **Il turno di riparazione (item 5).** Il charter lo vincola per iscritto: *«no repair turn … the model is never shown the refusal to try again»*. È una riga che si muove, e solo le tue parole la nominano: nel ticket è marcata **[needs the user's word]**, con cosa si compra e cosa costa, e non si costruisce finché non lo dici. Gli item 1-4 non muovono nulla, e nel ticket c'è la tabella con il perché riga per riga (l'enum del `value` è il precedente di `_emit_schema` sugli `exercise_id`: il set è già chiuso dal codice, il modello solo non lo vede).
3. **La riga nella ROADMAP.** Non l'ho scritta: schedulare è tuo. Se la vuoi, come item 6 di sessione 9 (1, 2, 3, 5, 6 = cinque attivi, con il 4 ritirato):

   ```markdown
   6. **The contract the document is emitted into.** The first log pass held 24 of 90; rescored on the document the engine would write, the determined half goes from 7 to 30 of 50. The emitted form cannot say *nobody said this*, the prompt forbids the `assumed` the set expects, and the exclusion vocabulary never reaches the context. Blocks issue 5.
   ```

Status del file: `needs-triage`, perché due delle tre cose sopra sono tue.

### Una cosa che vale la riga

Il riscoring si fa **gratis**: i documenti emessi sono nei run registrati, quindi l'item 2 si misura senza una chiamata al modello. Solo prompt, forma e vocabolario richiedono un passaggio nuovo — uno, sullo stesso modello del primo, altrimenti il numero non dice niente. Il budget di spesa va concordato prima di quello, e il ticket lo dice invece di assumerlo.