La risposta breve: **legge testo libero.** Nessuna regola toglie un esercizio solo, e nessuna toglie lo squat. Il codice non toglie niente. È il planner che ha capito «niente squat» come «niente back squat».

## Il percorso di «oggi niente squat, proponi tu»

1. **Entrance** (`src/trainer/coach/entrance.py:70`). `adapt_this_workout` ha un solo argomento, `said`. Il modello ci mette le parole dell'utente e basta: non esiste un campo `exclude` da riempire.
2. **Controllo prima di partire** (`entrance.py:768`). `requested` chiama `plans.adaptation_requested(connection, today, said=said)` senza `asked`, quindi `Asked()` resta vuoto.
3. **Costruzione della richiesta** (`src/trainer/plan.py:523`). Con `asked` vuoto:
   - `asked.exclude` è vuoto, e `constraining_today` riceve `given=[]`. Restano solo le esclusioni di sicurezza già registrate, e lo squat non è tra queste.
   - l'insieme ammissibile è **tutto il catalogo**, compresi tutti gli squat;
   - `named` è vuoto, quindi nel brief manca la riga «They also named, and the plan keeps to it: no squat».
4. **Brief del planner** (`src/trainer/coach/planner.py:255`). `adapted()` gli passa la frase così com'è: *«what they said is the first thing it answers to: oggi niente squat, proponi tu»*. Poi gli dice di partire dal workout di oggi, che contiene un back squat.
5. **Il modello** (Haiku 4.5) ha letto «niente squat» come «togli lo squat che c'è nel workout» e l'ha sostituito con `Front_Barbell_Squat`. Il validator l'ha accettato, perché l'esercizio è ammissibile e nessun vincolo parla di pattern.
6. **L'eval** (`src/trainer/adapt_evaluation.py:333`) controlla `movement_pattern in without_pattern`. Il front squat ha pattern `squat`, quindi è un miss.

## Cosa dice il charter

Per il planner questa è una decisione **libera**. `evals/planner/charter.md:19` dice: *«For an adaptation: the time, the groups, the equipment and which workout to start from, read off what the user said»*. Tra i vincoli (riga 28) le esclusioni sono solo quelle di sicurezza. Interpretare «niente squat» spetta al modello. Quindi l'1/3 è un errore di lettura del modello, non un bug del codice.

C'è un'attenuante: in italiano «niente squat» può voler dire «niente squat, l'esercizio» oppure «niente gambe di tipo squat». Il caso `superset`, con la stessa frase, passa perché le alternative le nomina l'utente. In `you-choose` il modello deve scegliere da solo, e una volta su tre ha scelto l'esercizio invece del pattern.

## Le leve possibili (non ho toccato nulla)

- **Prompt.** In `adapted()` si può aggiungere un criterio del tipo «un movimento che escludono per nome esclude tutto il suo pattern, non solo la variante del workout». Informa il giudizio del modello e non sposta la linea del charter. Va misurato con l'eval, che costa (questo giro è stato $1.22).
- **Codice.** Si può dare all'entrance un argomento `exclude` che finisca in `asked.exclude`. Così il pattern esce dall'insieme ammissibile e il planner non lo vede più. Però **sposta la linea**: la riga 19 diventa in parte un vincolo e la 28 non vale più solo per la sicurezza. Si fa solo se lo chiedi tu esplicitamente.
- **Eval.** Se pensi che «niente squat» voglia dire davvero «niente back squat», l'aspettativa `without_pattern = ["squat"]` è troppo severa e il caso andrebbe riscritto.

Io partirei dal prompt: lascia la decisione al modello e colpisce proprio questo errore.