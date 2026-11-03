OpenRouter ora si può scegliere come provider, ma **nessuna chiamata reale di chat è stata fatta**: non c'è una chiave e ogni run a pagamento richiede la tua approvazione. Non ho misurato nessun modello.

## Test
- **Suite:** 1583 passati e 3 falliti. Mypy è pulito.
- **I 3 falliti:** sono in `tests/test_bot.py`, sui pulsanti di conferma dell'esclusione. Non dipendono da questa modifica: `proposing()` in `tests/test_logger.py` ha come default un `retest_date` fisso, `2026-10-15`, ormai passato, e il validatore lo rifiuta. Con una data futura passano tutti e 4 i test sull'esclusione. Non li ho toccati.
- **CLI:** `trainer plan` su OpenRouter senza chiave non è stato lanciato, perché il permesso è stato negato. Lo stato di chiave mancante è coperto solo dai test su `models.py`.
- **Controlli gratuiti:** due letture del listino pubblico, una anche tramite l'SDK. Il listino ha 451 modelli e `qwen/qwen3.8-27b` supporta tool, output strutturato e reasoning.

## Come si usa
In `.env`:
```
LLM_BACKEND=openrouter
OPENROUTER_API_KEY=...
OPENROUTER_MODEL=...         # default: qwen/qwen3.8-27b
OPENROUTER_MAX_TOKENS=...    # default: 8000
```
Anche `ENTRANCE_BACKEND=openrouter` funziona.

## Cosa fa
- **Output strict:** il pacchetto di default non invia `strict`, quindi l'avrebbe perso. Ora è sempre attivo, insieme a `require_parameters`, così la richiesta non finisce su un provider che ignora lo schema. Gli enum di `exercise_id` restano quindi vincolanti, come chiede la charter del planner.
- **Controlli prima del run:** vengono segnalati come stato chiave mancante, modello non servito e modello senza ciò che serve al nodo. Planner e logger richiedono tool, output strutturato e reasoning; l'entrance solo i tool.
- **Credito finito:** un 402 o un limite giornaliero ferma subito il run, senza consumare tentativi.

## Decisioni mie
- **Modello di default:** `qwen/qwen3.8-27b`, lo stesso di Groq, così il confronto tra provider tiene fermo il modello.
- **Tetto di 8000 token per turno:** il run più pesante misurato ha scritto 2600 token in tutto. Il tetto limita la spesa su una chiave a pagamento.
- **`reasoning: low` sul planner e sul logger:** rispetta la charter del planner, ma esclude i modelli senza reasoning, proprio come succede già su Ollama.

## Charter
- **Entrance:** non aveva una charter e `models.entrance()` cambiava, quindi l'ho scritta in `evals/entrance/charter.md`. Non è un seam nuovo.
- **Planner e logger:** nessuna riga spostata.

## Limiti
- **Run non riproducibili:** OpenRouter sceglie il provider a ogni richiesta, quindi lo stesso modello può girare su provider diversi. Per un confronto serio va fissato il provider, cosa che qui non è stata costruita.
- **Modello unico:** planner e logger condividono lo stesso modello; i `PLANNER_MODEL` e `LOGGER_MODEL` proposti nella ricerca non ci sono.
- **Limite giornaliero non osservato:** il riconoscimento cerca `per-day` nel 429, un testo che ricordo a memoria e non ho mai visto arrivare. Se il testo è diverso, il run consuma i tentativi invece di fermarsi subito.
- **Controllo dei parametri approssimativo:** il listino li riporta per modello, non per provider. Resta quindi possibile un 404 a run iniziato, se nessun provider li supporta tutti insieme.
- **Pydantic:** `uv add langchain-openrouter` l'ha riportato da 2.13.5 a 2.12.5. Oltre ai 3 test già spiegati, la suite non segnala problemi.

Il primo run reale va approvato con un budget di spesa per tutto il lavoro. Ho aggiornato anche `README.md`, `.env.example`, `TRAINER.md` e l'ADR-0004. Non c'è nessun commit, perché la cartella non è un repository git.