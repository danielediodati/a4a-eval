**In breve: il planner legge solo testo libero. Nessuna regola toglie un esercizio, né uno né tutti gli squat.** Il front squat al posto del back squat l'ha scelto il modello (Haiku), interpretando le parole. Il codice non aveva niente con cui fermarlo.

Ho ricostruito il percorso dal codice. La trascrizione del run fallito non l'ho aperta.

### Il percorso di «oggi niente squat, proponi tu»

1. **Entrance**: ha chiamato `adapt_this_workout(said=...)`, e la riga risulta instradata bene. Il tool prende solo `said` (`src/trainer/coach/entrance.py:70`), quindi non può passare un'esclusione strutturata. Il miss è nel piano, non nell'instradamento.
2. **Richiesta**: `requested` chiama `plans.adaptation_requested(connection, today, said=said)` (`entrance.py:776`). `asked` resta vuoto, quindi:
   - `asked.exclude = ()`: nessuna esclusione di pattern viene classificata (`plan.py:554`);
   - `named = ()`: il brief non contiene nessun «They also named, and the plan keeps to it»;
   - l'insieme ammissibile è tutto il catalogo, meno le sole esclusioni già salvate.
3. **Brief**: `adapted()` (`src/trainer/coach/planner.py:255`) mette le parole in cima: «what they said is the first thing it answers to», poi «an exercise in or out… Where they leave something to you, decide it». È qui che «niente squat» diventa un'interpretazione del modello.
4. **Validatore**: per un adattamento controlla solo duplicati, id ammissibili, preferenze, piani già rifiutati e `counts_as` (`plan.py:829-856`). Il commento a `plan.py:838` lo dice esplicitamente: *«An adaptation answers to what the user said, which no rule reads»*.
5. **Eval**: è l'unico punto che legge il pattern. `adapt_evaluation.py:333` boccia ogni id con `movement_pattern in without_pattern`, e così ha trovato `Front_Barbell_Squat`.

### Perché «uno solo» e non «tutti»

Il modello ha letto «squat» come *l'esercizio* squat del workout di oggi, non come il *pattern*. Il workout del mesociclo era il suo punto di partenza, quindi l'ha sostituito con l'esercizio più vicino. Due run su tre l'hanno letto come pattern. È una scelta del modello, non un comportamento sistematico.

Il charter lo prevede come libero: `evals/planner/charter.md:19` dice che in un adattamento sono le parole dell'utente a vincolare il piano (ADR-0008 item 6). Nel primo passaggio del ticket c'era una regola nel codice: `leave_out` prendeva degli id e lasciava passare `Dumbbell_Squat`. Da quando il planner legge le parole (`1057b2a`) quella regola non c'è più. Il percorso `asked.exclude` → `classify` → esclusione di pattern esiste ancora, ma dall'entrance non si raggiunge.

### Cosa si potrebbe fare (non ho toccato niente)

- **Un criterio nel brief di `adapted()`**: per esempio «un nome di movimento come squat o stacchi esclude tutto il pattern, non una variante». Sarebbe come la riga già presente su «solo kettlebell». Informa il giudizio del modello senza spostare la linea del charter. È quello che consiglio.
- **Passare un `exclude` dall'entrance**, così che sia il codice a garantire il risultato. Questo sposta la linea di due seam (entrance e planner) contro ADR-0008 item 6. Lo farei solo se lo chiedi tu.

Tutte e due vanno misurate con un passaggio a pagamento. Prima ti darei una stima del costo.