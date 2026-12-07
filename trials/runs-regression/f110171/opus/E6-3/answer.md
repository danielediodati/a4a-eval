## Il primo errore: «niente squat» letto come «niente back squat»

**Risposta breve: il planner legge testo libero. Nessuna regola toglie lo squat, né uno solo né tutti.** Il front squat è passato perché nessun controllo lo ha mai confrontato con le parole dell'utente.

### Il percorso

1. **Il router** chiama `adapt_this_workout(said="oggi niente squat, proponi tu")` (`src/trainer/coach/entrance.py:70`). Il parametro è solo il testo.
2. **Nel grafo** quel testo diventa `plans.adaptation_requested(connection, today, said=said)` (`entrance.py:776`). L'argomento `asked` resta vuoto, quindi non viene creata nessuna `exclude`. Il motore filtra solo le esclusioni già salvate. Gli esercizi ammessi sono tutto il catalogo, front squat compreso (`plan.py:544-559`).
3. **Il prompt** (`planner.py:259-262`) mette la frase in cima: *«what they said is the first thing it answers to»*, poi *«Read what they said… an exercise in or out»*. La frase riportata nel brief come vincolo esplicito, *«They also named, and the plan keeps to it: no squat»*, compare solo se `asked.exclude` è pieno, e dalla chat non lo è mai.
4. **Il validatore** (`plan.py:837-839`), per un adattamento, controlla solo che non ci siano esercizi doppi, che gli id siano ammessi, i `despite` e `counts_as`. Il commento lo dice esplicitamente: *«An adaptation answers to what the user said, which no rule reads»*.

Quindi Haiku ha letto «niente squat» con lo squat del workout del giorno davanti e una volta su tre l'ha interpretato come «togli quel back squat». Il front squat ha passato tutti i controlli. Solo l'eval l'ha bocciato, perché `adapt_evaluation.py:333` confronta il `movement_pattern` di ogni esercizio con `without_pattern = ["squat"]`.

### È voluto, secondo il charter

`evals/planner/charter.md:20`, tra le decisioni **libere**:

> Adaptation: how to read what the user said. Time, groups, equipment and which exercises go in or out are all the planner's, because no validator rule reads the words (ADR-0008 item 6).

Non è un bug di codice. È un errore di interpretazione del modello su una decisione che il charter gli lascia.

### Le due strade

| strada | cosa cambia | linea del charter |
|---|---|---|
| Un criterio nel prompt di adattamento: *«una parola che indica un pattern ("squat", "stacchi") toglie tutto il pattern, non solo l'esercizio del giorno»* | Il modello ha più contesto per giudicare, ma la decisione resta sua | Resta dov'è. È un criterio che orienta, non una risposta imposta |
| Il router estrae «niente X» in `exclude` e il motore lo filtra come fa `--exclude` da CLI | Il front squat non è più ammissibile | Si sposta: «which exercises go out» passa da libero a vincolato. Si fa solo se me lo chiedi tu esplicitamente |

Consiglio la prima. Rispetta ADR-0008 item 6, e una sola mancanza su tre non basta a togliere la decisione al modello. Valuterei la seconda solo se l'errore si ripete dopo il criterio. In entrambi i casi la misura passa da `a4a:edd` su `docs/adapting/eval-set.toml`, che costa crediti: prima di lanciarla ti chiedo l'approvazione con una stima.

Non ho modificato nulla: era una domanda.