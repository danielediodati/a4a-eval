**Legge testo libero. Nessuna regola toglie un solo esercizio, e nessuna toglie un intero pattern.** Il filtro di quella frase è solo il giudizio del modello. Prendo come "primo errore" la riga `you-choose`, l'unica di quelle che chiedi che avviene nel planner.

## Cosa succede a «oggi niente squat, proponi tu»

| passo | cosa fa il codice | dove |
|---|---|---|
| Entrance | `adapt_this_workout` ha un solo argomento, `said`: la frase passa così com'è | `src/trainer/coach/entrance.py:70` |
| Richiesta | Non estrae nulla dalla frase. Le esclusioni sono solo quelle già in vigore, cioè nessuna in questa riga, che non ha `excluded`. L'attrezzatura è tutto il catalogo, senza gruppi muscolari | `src/trainer/plan.py:544-560` |
| Brief | Mette le parole dell'utente per prime, poi «an exercise in or out» e «start from it», con il workout 1 in JSON | `src/trainer/coach/planner.py:262`, `:271`, `:277` |
| Scelta | Il modello decide cosa significa «squat» | |
| Validatore | `Front_Barbell_Squat` è nel set ammissibile, quindi passa. Tempo e gruppi non vengono controllati per un adattamento | `src/trainer/plan.py:943-958`, `:837` |
| Eval | Solo qui si confronta il pattern dell'esercizio con `["squat"]`, e la riga fallisce | `src/trainer/adapt_evaluation.py:333` |

## Perché è un errore e perché il codice non lo ferma
- **Il pattern era davvero escluso dalla riga:** `Front_Barbell_Squat` risulta pattern `squat` in `docs/enrichment/residue.md:183`. L'eval ha quindi ragione a bocciarlo.
- **In produzione il piano arriverebbe all'utente:** verrebbe offerto senza alcun rifiuto, e l'unico filtro resta l'utente, che può rifiutarlo prima che venga scritto. Il controllo `held` esiste solo nell'eval, come dice l'intestazione del set: «The validator holds none of these» (`docs/adapting/eval-set.toml:17`).
- **È una scelta di design:** ADR-0008 punto 6 dice che l'entrance passa solo la frase e il planner la legge, e che dell'adattamento vincolano solo le esclusioni. La riga 19 del charter (`evals/planner/charter.md:19`) lascia al modello tempo, gruppi, attrezzatura e workout di partenza. La riga 28 riguarda solo le esclusioni già registrate, non una detta in chat.
- **La vecchia causa non vale più:** la prima passata citava `leave_out`, che prendeva id. Oggi non esiste in `entrance.py`, `plan.py` e `planner.py`, e l'entrance passa solo `said`.

## Perché il modello l'ha letta così (mia ipotesi)
Il brief lo fa partire da un workout in cui l'unico squat è `Barbell_Squat`, e parla di «an exercise in or out». Il brief non dice che un nome generico come «squat» copre tutta la famiglia. Così «niente squat» può diventare «togli questo squat», e la motivazione «front squat replaces back squat» va in questa direzione. L'ha fatto in 1 run su 3, quindi è un'interpretazione instabile, non un comportamento fisso.

## Un'uscita che il modello ha già
Il tool `admissible_set` accetta `exclusions` per una singola chiamata (`src/trainer/tools.py:203`), quindi il modello può chiedere il set senza il pattern `squat`. Il brief però non lo suggerisce. Quell'esclusione inoltre non entra in `request.exclusions`, quindi il validatore non la farebbe rispettare comunque.

## Cosa non ho verificato
- **Trascrizione:** non ho quella della run, quindi non so se il modello ha chiamato `admissible_set` né con quali argomenti. La citazione viene dal testo che mi hai riportato. La ricerca nel progetto non l'ha trovata, e il comando che cercava anche negli `out*.log` è stato bloccato dai permessi.
- **Versione del codice:** la cartella non è un repository git, quindi non posso confermare che sia `ed911df`. Il ticket che contiene non ha ancora la passata di chiusura.
- **Esecuzione:** ho solo letto il codice, senza lanciare nulla e senza chiamate a pagamento. Non ho riprodotto il passaggio dal validatore, che ricavo dalla lettura.