Ticket pronto: `docs/work/09-the-report-in-the-chat/issues/06-the-form-cannot-say-the-report-did-not-say.md`

**Il titolo e' la causa**: *The emitted form cannot say "the report did not say"*. Le quattro cose che il pass ha trovato sono una sola: il contratto tra la forma che il modello emette e il documento che il motore scrive.

| cosa | dove |
|---|---|
| `strict_schema` mette ogni proprieta' in `required`, quindi *"solo 2 serie di militari"* costringe a scrivere un `amount` che nessuno ha dato | `tools.strict_schema` |
| il prompt vieta `assumed` e otto righe dopo lo pretende; al numero copiato restano `reported` (lo stato che dice che l'utente l'ha detto) o un `assumed` che il validator rifiuta | `coach/logger.LOGGING` |
| lo scorer confronta il documento emesso, l'asse del volume quello risolto da `to_performed`: una riga, due contratti | `log_evaluation._difference` vs `_produced` |
| il vocabolario delle esclusioni non e' nel contesto, e `classify` confronta carattere per carattere | `coach/logger.LOGGING`, `exclusions.classify` |

**La soluzione in una frase**: sul filo `amount`, `rounds`, `rest` e le loro provenienze diventano nullable, e `null` significa *il report non l'ha detto*; l'aderenza risolve i null e li marca `assumed`; il mezzo determinato si misura sul documento che il motore scriverebbe, che e' il rescore da 7 a 30. Il set resta intoccato riga per riga: gli expected che scrivono `assumed` risolvono esattamente dove arrivano i null del modello.

**Due note sul charter**, perche' sono la parte delicata:

- **Il rifiuto resta come sta.** L'asimmetria con il planner (che rimanda il rifiuto al modello) e' una riga *constrained* del charter e nessuno ha chiesto di spostarla. Il ticket attacca le cause dei rifiuti invece di aggiungere un retry, e dice esplicitamente di non aggiungerlo.
- **Una riga cambia nelle parole, non nella sostanza**: la clausola sulla forma (`amount` >= 1, `rounds` >= 1, ...) va riscritta per dire che un valore non dato e' null. La leggo come il charter messo d'accordo con se stesso -- la riga *free* «A value nobody gave is left out, never filled in» oggi e' impossibile da rispettare proprio per via di quella clausola -- e nessuna decisione cambia mano. Il ticket dice all'agente che se legge questo come uno spostamento di linea si fermi e te lo chieda prima di toccare il codice o il charter.

Ho anche aggiunto una riga a `05-the-log-eval-suite-on-the-graph.md`: `Blocked by: 06`, perche' il suo criterio (il set passa al tasso che dichiara) non e' raggiungibile prima.

Una cosa bloccata: un comando per leggere i run record del pass (`~/.trainer`) e' stato negato dai permessi, quindi nel ticket i numeri sono quelli che il commit registra (24 su 90, 7 -> 30 sui 50 run determinati validi) e non il dettaglio per riga. Per questo i criteri chiedono che il nuovo pass riporti per riga, e nominano U13-U16 e A5/A12: A5 e A12 sono le due righe dove mettere il vocabolario nel contesto potrebbe comprare un'esclusione sbagliata scelta da un menu, e vanno guardate singolarmente.