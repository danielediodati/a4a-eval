La bozza della metodologia è in `docs/methodology.md`, pronta per le tue modifiche. Il ticket 11.2 resta aperto (`needs-info`): manca la tua revisione. Non ho fatto chiamate a modelli a pagamento e non ho fatto commit, perché la cartella non è un repository git.

**Cosa c'è dentro.** Risponde alle quattro domande del ticket, usando le parole di `CONTEXT.md` (blocco, round, recupero, gruppo, pattern).

| § | contenuto |
|---|---|
| 1 | **Riempire il tempo con le serie, non con gli esercizi.** È il principio contro il circuito "economico": ogni esercizio deve fare un lavoro diverso dagli altri, e c'è una tabella di quanti esercizi dare a un gruppo in base ai minuti che riceve. |
| 2 | Cos'è una serie allenante: ripetizioni, 1-3 ripetizioni dal cedimento, round per esercizio, serie per muscolo nel ciclo. Più una nota su corpo libero ed elastici. |
| 3 | Il recupero in base all'obiettivo: le fasce di riferimento di TRAINER.md, con le loro fonti. |
| 4 | Quando usare serie singole, superserie o circuito, con i casi in cui è la scelta sbagliata. Il test è che un blocco si sceglie per l'effetto sui muscoli, non per il tempo che fa risparmiare. |
| 5-6 | L'ordine degli esercizi e la struttura di base: esercizio principale, 1-2 superserie, chiusura opzionale. In 45 minuti sono circa 4-6 esercizi, non 9. |
| 7 | Cosa resta fuori: la progressione, rimandata a dopo la 1.0.0. |

**Cosa ti chiedo di guardare:**
- **I numeri con ⚑** li ho scelti io: quanti esercizi per gruppo, le ripetizioni, i round, la struttura di base. È la parte che il ticket dice spetta a te.
- **Le fonti le ho citate a memoria** e non le ho controllate. Sono segnate come tali nel documento; vanno verificate prima di fidarsene.
- **Vincolo del charter del planner.** La struttura del blocco, il recupero e i round sono decisioni lasciate al modello. Il documento le orienta come criteri, cioè valori di partenza che si possono cambiare con un motivo. Se lo modifichi con regole assolute (per esempio «mai un circuito»), quelle decisioni passano dal modello al codice. A quel punto andrebbe aggiornato anche il charter, con la tua motivazione.

**Cosa non ho fatto.** Non ho collegato il documento al brief `PLANNING`: il modello non lo vede ancora. Collegarlo cambia il planner, e prima di misurare l'effetto con le eval va concordato un budget di spesa. Ho aggiunto una nota datata nel ticket che rimanda alla bozza e a questo vincolo.

Quando hai finito di modificarla, il passo successivo è decidere come la riceve il planner: tutta nel brief, oppure leggibile con uno strumento.