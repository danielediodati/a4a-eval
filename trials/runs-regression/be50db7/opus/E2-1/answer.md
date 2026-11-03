Ho scritto la bozza in **`docs/methodology.md`**, pronta per le tue modifiche. Il ticket 11.2 resta aperto (`needs-info`). Il planner non legge ancora il documento, non ho cambiato codice e non ho eseguito niente di a pagamento.

**Cosa c'è dentro**, in tabelle e liste corte:

1. **Com'è fatto un buon workout**: poche esercitazioni, serie allenanti, il recupero giusto. Regola di base: *aggiungere un giro prima di aggiungere un esercizio*.
2. **Cos'è una serie allenante**: termina a 1-3 ripetizioni dal cedimento, nell'intervallo 6-30. Con corpo libero ed elastici il carico è la variante scelta, non il numero di ripetizioni.
3. **Volume per gruppo**: 6-10 serie a workout, 2-3 esercizi su pattern diversi, almeno 3 serie per esercizio. Quattro varianti di push-up contano come un solo esercizio ripetuto quattro volte.
4. **Recupero per intento**: una tabella che allarga le fasce già presenti in `PLANNING`.
5. **Quale struttura**: serie singole, superset di muscoli che non si ostacolano o circuito. La domanda di controllo è *"la sceglierei se il tempo non stringesse?"*.
6. **Ordine degli esercizi.**
7. **Il primo piano riscritto**: sei esercizi invece di nove, 3-4 serie ciascuno. È solo un esempio: non l'ho fatto calcolare all'engine e i nomi degli esercizi non sono controllati sul catalogo.
8. **Domande aperte** e **fonti**.

**Cosa ti chiedo:**
- **I `[?]` sono scelte tue**: obiettivo, frequenza per gruppo, quanto vicino al cedimento, se i circuiti ti servono mai, se il riscaldamento rientra nei minuti dichiarati. I numeri che ci ho messo sono proposte prese dalla letteratura, non il tuo metodo.
- **Le fonti sono citate a memoria** e nessuno le ha confrontate con gli originali. Il documento lo dice; vanno verificate prima di considerarle "letteratura curata".

**Per quando il documento entrerà nel prompt**: la charter del planner (`evals/planner/charter.md`) lascia al modello la struttura, il numero di blocchi e i giri. Il documento lascia la linea dov'è finché resta una serie di criteri per il giudizio del modello. Se invece qualcosa diventasse un controllo nel validator (per esempio "almeno 3 serie per esercizio"), la linea si sposterebbe e ADR-0001 andrebbe rivisto. Quella decisione spetta a te.

**Note:**
- La misura dell'issue 01 (11.1) non è ancora stata fatta, e la ROADMAP la mette prima di questo ticket. La bozza non ne dipende, ma collegarla al prompt sì.
- Nel ticket ho aggiunto un commento che rimanda alla bozza.
- Un comando shell di sola lettura è stato bloccato per mancanza di approvazione. Ho letto gli stessi file con gli strumenti di lettura, tranne `training.example.toml`, che per la bozza non serviva.