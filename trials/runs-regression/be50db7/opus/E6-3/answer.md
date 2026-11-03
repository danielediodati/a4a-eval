**Legge testo libero: nessuna regola toglie un solo esercizio, e nessuna toglie un intero pattern.** La scelta di togliere solo il back squat l'ha fatta il modello, e nel codice nulla poteva fermarla.

Ho solo letto il codice e non ho lanciato nulla. In questa copia non ci sono né git né la traccia della run: i fatti sul codice sono verificati, il perché del modello è una mia deduzione.

**Cosa succede a «oggi niente squat, proponi tu»**

1. **Entrance:** chiama `adapt_this_workout(said=...)`, con la frase come unico argomento (`src/trainer/coach/entrance.py:70`).
2. **Richiesta:** `adaptation_requested` riceve solo `said`, quindi `exclude` resta vuoto e non nasce nessuna esclusione (`src/trainer/coach/entrance.py:776`, `src/trainer/plan.py:554`). L'admissible set resta tutto il catalogo, meno le esclusioni già in vigore: qui nessuna.
3. **Prompt:** la frase arriva al planner così com'è, sotto «what they said is the first thing it answers to» (`src/trainer/coach/planner.py:260`).
4. **Validator:** `Front_Barbell_Squat` è ammissibile e il validator non legge le parole, quindi il piano passa (`src/trainer/plan.py:837`).
5. **Eval:** solo qui entra in gioco il pattern. `without_pattern` confronta il `movement_pattern` del catalogo, trova `squat` e segna il fallimento (`src/trainer/adapt_evaluation.py:333`).

Questo è il disegno previsto, non un bug del codice: ADR-0008 punto 6 e la riga «Adaptation» del charter del planner (`evals/planner/charter.md:20`) lasciano al modello quali esercizi entrano o escono. Il commento nell'eval set lo dice già: solo il set può tenere questi controlli.

**Perché il modello può leggerlo come «uno squat»**

- **Punto di partenza:** il prompt dice di partire dal workout 1, dove l'unico squat è `Barbell_Squat`, con reason «the main squat». Togliere proprio quello è la lettura più vicina.
- **Formula del prompt:** dice «an exercise in or out», cioè parla di un esercizio singolo. Non dice che un nome generico copra tutta la famiglia (`src/trainer/coach/planner.py:271`).
- **«proponi tu»:** invita a sostituire, e il sostituto più naturale di uno squat è un altro squat. Il suo «front squat replaces back squat» è coerente con questa lettura.
- **Pattern nascosto:** `KEEPS` taglia dai risultati dei tool tutto tranne `id`, `equipment`, `primary_muscles` e `mechanic` (`src/trainer/coach/planner.py:93`). Il planner non vede mai che `Front_Barbell_Squat` è `squat`, e può solo dedurlo dall'id.

Il miss è 1 su 3, quindi è una lettura ambigua e instabile, non un errore sistematico.

**Se si vuole intervenire:** un criterio nel prompt, tipo «un nome generico vale per tutta la famiglia», informa il giudizio e non sposta la linea del charter. Un controllo in codice, o un'estrazione delle esclusioni dalla frase, la sposterebbe: toglierebbe al modello la lettura delle parole e andrebbe contro ADR-0008, quindi servirebbe una tua decisione esplicita.