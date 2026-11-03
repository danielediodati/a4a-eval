**Legge testo libero, e nessuna regola toglie esercizi, né uno né tutti.** «Solo uno squat fuori» è una scelta del modello, e nessun controllo la intercetta in produzione.

**Il percorso di «oggi niente squat, proponi tu»**

| Passo | Cosa succede | Dove |
|---|---|---|
| Entrance | Chiama `adapt_this_workout(said)`, che ha come unico argomento la frase | `src/trainer/coach/entrance.py:70` |
| Richiesta | Viene costruita con il solo `said`. `asked.exclude` resta vuoto, quindi non nasce nessuna `Exclusion` | `src/trainer/coach/entrance.py:776` |
| Brief | La frase arriva al planner come testo: «what they said is the first thing it answers to». Il prompt aggiunge «an exercise in or out» e «start from it» (dal workout previsto oggi) | `src/trainer/coach/planner.py:262`, `src/trainer/coach/planner.py:271`, `src/trainer/coach/planner.py:277` |
| Validatore | `_every_id_admissible` guarda solo le esclusioni già salvate, quindi `Front_Barbell_Squat` è ammissibile. Per un'adattamento salta anche budget e gruppi | `src/trainer/plan.py:933`, `src/trainer/plan.py:837` |
| Eval | Solo qui «squat» diventa un pattern: `held()` confronta il `movement_pattern` del catalogo con `without_pattern` | `src/trainer/adapt_evaluation.py:333` |

**Perché il modello può leggerla così**
- **La parola è ambigua:** «squat» può indicare un esercizio o tutta la famiglia. Il pattern `squat` esiste nel catalogo, ma nel brief nessuno lo collega alla frase.
- **Il punto di partenza spinge alla sostituzione:** il workout 1 ha `Barbell_Squat` con motivo «the main squat» (`docs/adapting/eval-set.toml:48`). Con «start from it» e «an exercise in or out», cambiare back squat con front squat è la modifica più piccola.
- **Il pattern è quasi invisibile:** `KEEPS` toglie `movement_pattern` dai risultati degli strumenti (`src/trainer/coach/planner.py:93`), e solo `compare_variants` lo mostra. L'id `Front_Barbell_Squat` però contiene la parola, quindi l'informazione per evitarlo c'era.
- **L'esclusione per pattern esiste, ma non basterebbe:** `admissible_set` la accetta come argomento (`src/trainer/tools.py:203`), però vale per quella sola chiamata. Il brief non la suggerisce e il validatore non la vede.

**Conseguenze**
- **In produzione:** quel piano arriva all'utente come valido, e l'unico filtro è il suo rifiuto. Il controllo sui pattern esiste solo nell'eval; l'intestazione del set lo dice: «The validator holds none of these».
- **È una decisione di progetto:** ADR-0008 item 6 dice che l'entrance passa solo la frase e che, delle regole, valgono solo le esclusioni. Il charter lascia libera la scelta degli esercizi dentro l'insieme ammissibile (`evals/planner/charter.md:7`, `evals/planner/charter.md:19`). Una regola che tolga il pattern dalla frase richiederebbe quindi di cambiare ADR e charter.
- **Il ticket è superato su un punto:** il primo passaggio spiega un miss simile con «`leave_out` takes ids» (`Dumbbell_Squat`), ma oggi `leave_out` non esiste più nel codice. Il meccanismo attuale è quello descritto qui sopra.

**Cosa non ho potuto verificare**
- **La traccia del run:** nei log `out*.log` non c'è. Quindi «ha letto "un solo squat"» è dedotto dalla riga del ticket, e il perché del modello resta un'ipotesi.
- **Il testo di `said`:** lo scrive il modello dell'entrance, quindi non so se in quella ripetizione fosse identico alla frase dell'utente. Se fosse stato parafrasato, cambierebbe la causa.
- **Il pattern di `Front_Barbell_Squat`:** viene da `docs/enrichment/residue.md:183`, non dal database, perché il comando per cercare i database è stato bloccato dai permessi. Il fallimento registrato nell'eval è coerente con quel valore.

Non ho modificato nulla e non ho fatto chiamate a pagamento.