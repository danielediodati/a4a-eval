---

# 📋 Ticket proposto — `docs/work/09-the-report-in-the-chat/issues/06-the-contract-the-report-is-emitted-under.md`
### Il contratto con cui il documento viene emesso, non la lettura del modello

---

## Cosa dice il ticket

Tre cose, tutte verificate nel codice, nessuna delle quali è il modello:

1. **La forma pretende ogni valore, e il prompt vieta l'unica etichetta che resta.** `tools.strict_schema` mette `required` su ogni proprietà: un blocco sul filo porta `amount`, `rounds`, `rest` e le loro tre provenance, le abbia dette l'utente o no. Il prompt dice *«Never `assumed`»* e *«a value nobody gave is left out»*: nessuna delle due è disponibile. L'unica emissione che resta è `reported` su un numero che l'utente non ha mai dato — che il charter chiama *«the one mistake nothing downstream can catch»*. Il prompt è più severo del codice **e** del charter (`log._nothing_assumed_the_prescription_does_not_say` rifiuta `assumed` solo dove la prescrizione lo contraddice). Si cambia il prompt, non la forma.

2. **Lo scorer misura l'emissione, non la riga che il motore scriverebbe.** `_difference` confronta blocco per blocco, per posizione: una run che ha ripetuto i due blocchi invariati con i numeri prescritti marcati `assumed` fallisce su *«3 blocks, expected 1»* pur risolvendo, via `to_performed`, alla riga identica. Tutto il resto del modulo già misura il fatto — `_filled` legge la provenance e non il conteggio dei blocchi, il volume è calcolato su `to_performed`, `log.flags` legge i blocchi risolti. È anche l'unico punto che vincola una decisione che il charter lascia libera (*what counts as a deviation worth emitting*). Due dettagli di implementazione che il ticket fissa: blocchi risolti confrontati per gli id che contengono, e ordine confrontato solo con `workout_id: null`.

3. **Il vocabolario delle esclusioni non è da nessuna parte nel contesto.** `KEEPS` taglia `movement_pattern` e `loaded_joints` da ogni risultato; prompt e `INSTRUCTIONS` offrono due esempi. U16 vuole `lumbar spine`. Quattro righe determinate su diciotto — dodici run del pass — girano su una parola mai mostrata. Va nel `brief()`, letto dal catalogo (regola fissa: mai una costante), **non** come settimo tool: `TOOLS` è vincolato a sei dal charter.

## Sulle linee del charter

- Nessuna linea si sposta per i punti 1–3: il prompt viene allineato a quello che la sezione *Constrained* già dice, e il vocabolario informa un giudizio che resta libero.
- **La linea che non ho mosso**: *«A refusal ends the run»*, dove quella del planner torna al modello. È una linea Constrained e la richiesta non nomina lo spostamento, quindi resta — scritta nel ticket perché viene dalla stessa conversazione: le run che non sono arrivate a un documento (50 scorate su 54) non hanno avuto un secondo tentativo. Se lo vuoi, è una mossa che devi nominare tu.
- **Una domanda sola**: la riga *Budget* del charter dice *«Eighteen on document equality and the volume it produces»*, cioè la misura con le parole che il punto 2 smette di usare. La tocco solo se me lo dici: va riscritta o la lascio com'è?

## Costi

Gratis e per primo: i test unitari e **il riscoring offline dei record del primo pass** — `record.of` scrive già `performed` e `questions`, quindi il cambio di scorer si verifica sulle run già fatte, senza provider (è così che è uscito il 7 → 30). Poi un pass da 90 run su `gpt-oss:20b`: zero euro, ore di laptop. Niente di pagato in questo ticket; un confronto su Groq richiede un budget concordato prima.

## Cosa ho toccato

Il file del ticket, e la riga `Blocked by:` di 05 (`nothing now` → `06`): il numero che 05 deve scrivere è quello *dopo* la correzione del contratto. Nient'altro — nessun codice, nessun prompt, nessun charter.