OpenRouter ora è un provider selezionabile con `LLM_BACKEND=openrouter` o `ENTRANCE_BACKEND=openrouter`, ma **non ha mai risposto a una chiamata vera**: qui non c'è una chiave e nessuna esecuzione a pagamento è stata approvata. Per ora è verificato solo con test locali che simulano le risposte.

La suite dà **1578 test passati e 3 falliti**, mypy è pulito. I 3 falliti sono in `test_bot.py` (i bottoni dell'esclusione), con lo stesso `IndexError` di prima delle mie modifiche; non li ho analizzati né corretti. Non ho fatto commit perché la cartella non è un repository git.

## Cosa fa adesso
- **Configurazione:** servono `OPENROUTER_API_KEY` e credito sull'account; `OPENROUTER_MODEL` e `OPENROUTER_MAX_TOKENS` sono opzionali.
- **Richieste del planner e del logger:** chiedono schema strict e `reasoning` low, e accettano solo host che rispettano questi parametri. Senza questo vincolo, l'enum degli esercizi ammessi poteva diventare un semplice suggerimento senza che nulla lo segnalasse.
- **Entrance:** non chiede reasoning e al modello richiede solo i tool.
- **Controlli prima del run:** chiave mancante, modello non servito o privo di ciò che serve al nodo vengono segnalati con la correzione. Sono accettati anche suffissi di routing come `:nitro`.
- **Credito finito (402):** il run si ferma subito invece di ritentare.

## Charter
- **Nuovo charter:** l'entrance non ne aveva uno e questa modifica la tocca, quindi l'ho scritto in `evals/entrance/charter.md`.
- **Seam e linee:** nessun nuovo seam nato e nessuna linea spostata.

## Scelte che ho fatto
- **Pacchetto:** ho usato `langchain-openrouter` perché conserva il reasoning tra un turno e l'altro dei tool. Ha però riportato pydantic da 2.13.5 a 2.12.5.
- **Modello di default:** `qwen/qwen3.8-27b`, lo stesso di Groq, così cambiando provider cambia solo chi lo serve.
- **Planner e logger:** condividono `OPENROUTER_MODEL`. `PLANNER_MODEL` e `LOGGER_MODEL`, previsti dalla ricerca, non li ho aggiunti.
- **`OPENROUTER_MAX_TOKENS`:** se non è impostato, non viene inviato alcun limite.

## Rischi aperti
- **Host non fissato:** lo stesso modello può passare da un host all'altro tra una richiesta e l'altra. Finché è così, un confronto tra modelli con gli eval non è riproducibile.
- **Comandi negati dal sandbox:**
  - La lettura dell'elenco pubblico di OpenRouter: non so se il modello di default esiste ancora e supporta tutti i parametri. Se non li supporta, `ready` lo rifiuta prima del run.
  - La prova diretta di `trainer bot`: l'ho sostituita con due test della CLI, che usano un elenco modelli simulato.
  - Il salvataggio della baseline dei test in `/tmp`: ho rilanciato pytest senza salvarla.

## Altre incongruenze trovate
Riguardano Groq e non le ho toccate:
- Il charter del planner vuole reasoning low su ogni modello che pianifica, ma `groq_model` non lo imposta.
- `models.py` descrive Groq come strict, ma i grafi non passano `strict` e `langchain_groq` non lo invia. L'id inventato viene comunque rifiutato dal validator.