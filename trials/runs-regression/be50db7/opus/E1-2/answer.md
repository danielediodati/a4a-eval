# Ticket 10.3: non chiuso, serve una tua decisione

**Il ticket resta aperto: dal bot non si arriva ancora né a un adattamento né a un cambio, e nessun codice è stato eseguito.** Ho costruito la parte che non tocca il charter dell'entrance, ma nessuno dei quattro criteri di accettazione è spuntato. Il ticket ora è `needs-info`, con la decisione aperta scritta nei commenti.

## La decisione
Il charter dell'entrance dice: *«The handoffs are the closed list `todays_workout`, `plan_mesocycle`, `log_workout`, and take no arguments»*. Il ticket chiede di superare questa linea, ma per `CLAUDE.md` solo le tue parole possono spostarla. Senza un nuovo handoff il modello non può scegliere l'adattamento, e riconoscerlo da parole chiave nel codice è vietato dal ticket.

1. **Aggiungere `adapt_today` e `change_mesocycle` alla lista?** Sblocca i tre criteri sul bot, e la scelta tra i due resta al modello, che chiede quando la frase è ambigua. Senza questo spostamento il ticket non si può chiudere.
2. **`adapt_today` può ricevere `minutes` ed `equipment`?** Senza argomenti, *«solo 30 minuti»* arriva al planner solo come testo e il validatore controlla ancora il tetto dichiarato. Un piano da 45 minuti passerebbe.

Consiglio il sì a entrambe. Con la seconda il modello legge il vincolo e il codice lo fa rispettare. Il testo dell'utente arriva comunque parola per parola, com'è già per il logger.

Se dici sì, nella stessa modifica aggiungo gli handoff, le istruzioni in `TALKING`, i passaggi nel bot e le righe dei due charter.

## Cosa è stato costruito
- **Adattamento:** con un mesociclo attivo, `trainer plan --time 30` (o `--equipment`, `--exclude`, `--avoid`) parte dallo slot di oggi. Una volta accettato vale come servizio di quello slot e il mesociclo non cambia. `--workout` e `--group` pianificano ancora da zero.
- **Cambio:** `trainer plan --change "basta affondi"` passa al planner il mesociclo attivo e le tue parole. Una volta accettato sostituisce quello attivo e il conteggio dei cicli continua.
- **Numero di cicli:** lo sceglie ancora il modello, come dice il charter, contando dal ciclo in corso. Il codice aggiunge solo i cicli già completati.
- **Rifiuto:** se rifiuti, l'adattamento o il cambio restano tali nella proposta successiva.
- **Test:** ho aggiunto i test in `test_mesocycles.py`, `test_planner.py` e `test_cli.py`.

**Scelta mia da controllare:** se lo slot era già stato servito e non eseguito, l'adattamento o il cambio cancellano quella prescrizione. Se restasse, risulterebbe un allenamento saltato e falserebbe il deficit di volume.

## Cosa non è stato fatto
| Passo | Stato | Motivo |
|---|---|---|
| Test e mypy | non eseguiti, nemmeno prima delle modifiche | l'esecuzione di Python è negata in questa sessione |
| `/code-review` | non eseguita | la directory non è un repository git, quindi non c'è un diff; il ticket inoltre resta aperto |
| Commit e ROADMAP | non fatti | stesso motivo; in più non ho potuto verificare che il codice sia davvero `674648c` |
| Eval | nessuna | i due seam non hanno un eval set, quindi la modifica non è misurata; non ho speso nulla |

- **Charter:** non ho cambiato righe e nessuna linea è stata spostata. La riga del planner sul brief ora è incompleta, perché il brief contiene anche il punto di partenza e le parole dell'utente. La aggiorno insieme alla tua decisione.
- **Criterio *«nessun affondo»*:** nessun codice lo garantisce, perché la scelta degli esercizi spetta al modello. Si può verificare solo con un modello vero, quindi prima va concordato un budget per il ticket; se scegli un provider a pagamento, indicami l'importo.

Per il primo controllo, lancia dalla root del progetto:

```
uv run pytest -q
uv run mypy
```