Ticket scritto in `docs/work/09-the-report-in-the-chat/issues/06-the-contract-the-logger-emits-against.md`.

## Cosa dice

Il titolo è la diagnosi: **il prompt vieta l'etichetta che il documento richiede**. Tre difetti, uno solo di fondo.

| # | difetto |
|---|---|
| 1 | `strict_schema` mette ogni campo in `required`: un blocco emesso porta `amount`, `rest` e le loro provenienze. I numeri che il report non nomina vengono dalla prescrizione, e `assumed` è l'unica etichetta vera. Il set li segna `assumed` (U2-U6, U13-U18), `log.validate` lo permette, la charter lo dice -- e `LOGGING` scrive *"Never `assumed`"*, per poi contraddirsi due punti più sotto. Un modello che obbedisce marca `reported` numeri che l'utente non ha dato: esattamente «the one mistake nothing downstream can catch» della charter. |
| 2 | Di conseguenza `ask_user` non ha più criterio: inventare un numero `reported` è la mossa legale più economica. Il criterio che manca è quello della nota di A1 -- un numero che non è né dell'utente né della prescrizione è una domanda. La metà must-ask ha tenuto **17 su 36**. |
| 3 | `proposed_exclusion.value` è scorato per uguaglianza su una parola del catalogo (`lumbar spine`, `vertical push`), e quella parola non è da nessuna parte nel contesto: `KEEPS` non porta pattern né giunti, e solo `compare_variants` li espone, per due esercizi già nominati. Il vocabolario entra nel brief **letto dai dati** (`catalog.values`, `catalog.joint_values`), non come costante e non come settimo tool. |

In più: `verify` non ha mai passato i documenti attesi dentro `log.validate`, e la frase di rifiuto in `log.py` promette una riparazione che la forma non consente.

**Nessuna linea della charter si muove**, e lo scorer non cambia: il riscore 7→30 è la diagnosi che localizza la causa nella forma, non uno standard nuovo.

## Una decisione è tua

La charter dice, sotto *Constrained*: *«A refusal ends the run. There is no repair turn.»* Il commit la segnala come causa, ma tu non hai chiesto di spostarla, quindi **resta dov'è** e il ticket non la toca.

Vale la pena guardarla, e c'è un effetto da aspettarsi: sistemato il difetto 1, un numero copiato *male* dalla prescrizione passa da «documento sbagliato» a **rifiuto** -- quindi i rifiuti possono salire, e oggi un rifiuto costa la riga intera senza secondo tentativo. Un giro di ritorno al modello come quello del planner (`ATTEMPTS = 3`, `FEEDBACK`) comprerebbe il recupero di quelle righe. Vuoi che lo includa? Se sì, la linea si sposta e la emendo nella stessa modifica con la tua motivazione.

Due note minori: non ho toccato `ROADMAP.md` né la riga `Blocked by:` di 05 perché il ticket è `needs-triage` -- una tua parola e li allineo (session 9 ha 4 issue vive, quindi il quinto sta nella regola di slicing). E un comando di ispezione (`ls` su `snapshots`/`eval-runs`) è stato bloccato dai permessi: cercavo i record della pass su disco, ma i numeri del messaggio di commit bastavano.