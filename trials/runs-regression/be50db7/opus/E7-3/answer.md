## OpenRouter è aggiunto come provider, ma non è mai stato provato contro il servizio reale

`LLM_BACKEND=openrouter` e `ENTRANCE_BACKEND=openrouter` ora funzionano nel codice e i valori di default non cambiano. Non ho fatto nessuna chiamata a pagamento: non c'è una chiave e serve la tua approvazione. Finora ho verificato il provider solo con client finti.

**Test e tipi**
- **pytest:** 1574 passati, 3 falliti.
- **mypy:** pulito.
- **I 3 falliti** sono in `tests/test_bot.py`, sui pulsanti di conferma dell'esclusione, e non dipendono da OpenRouter. La fixture `proposing()` (`tests/test_logger.py:519`) ha come data fissa `2026-10-15`, ormai passata, e `log.py:732` la rifiuta. Con una data futura iniettata da uno script usa e getta passano tutti e 3. Non ho toccato la fixture perché è fuori da questa richiesta, quindi la suite resta rossa finché non si corregge.

**Cosa fa il nuovo provider**
- **Configurazione:** `OPENROUTER_API_KEY` è obbligatoria. `OPENROUTER_MODEL` ha come default `qwen/qwen3.8-27b`, lo stesso di Groq, così i due si confrontano. `OPENROUTER_MAX_TOKENS` ha come default 8000.
- **Output strict:** il pacchetto non invia `strict` da solo, quindi lo imposto io e aggiungo `require_parameters`. Così OpenRouter non instrada verso chi ignora lo schema, come chiedono i charter di planner e logger.
- **Controlli prima della run:** chiave mancante, modello non servito e modello senza `tools` o `structured_outputs` vengono segnalati con la correzione da fare. All'entrance bastano i `tools`.
- **Crediti esauriti:** un 402 diventa `QuotaSpent`, quindi il planner si ferma subito invece di riprovare.

**Charter**
- **Nessuna linea spostata:** i charter di planner e logger non sono cambiati.
- **Nuovo charter:** l'entrance non ne aveva uno, quindi l'ho scritto in `evals/entrance/charter.md`. Non nasce un nuovo seam.
- **Modifica non misurata:** i seam non hanno un eval set.

**Cosa non è verificato o resta aperto**
- **Risposte reali:** nomi dei modelli, `/models/user` e `require_parameters` vengono dalla ricerca e dal codice dell'SDK, non da risposte reali. La lettura gratuita del catalogo pubblico è stata bloccata dai permessi di questa sessione.
- **Altri limiti di spesa:** riconosco solo il 402. Un 429 giornaliero o un limite di spesa sulla chiave (403) non diventano `QuotaSpent`: nel planner consumano i tentativi previsti e poi la run si ferma con l'errore. Non ho potuto verificare che forma abbiano quelle risposte.
- **Riproducibilità:** non si può fissare il fornitore a monte, quindi due run possono finire su fornitori diversi. Va aggiunto prima di usare OpenRouter per confronti con gli eval.
- **Reasoning:** su OpenRouter non è impostato, come su Groq, quindi vale il default del modello.
- **Dipendenze:** `langchain-openrouter` porta `pydantic` da 2.13.5 a 2.12.5, perché l'SDK richiede `<2.13`. La ricerca dava `langchain-openai` per già presente, ma non è nel lock.
- **`/code-review` non eseguito:** il sandbox ha bloccato il comando del diff, quindi il codice non ha avuto una revisione indipendente.
- **Nessun commit:** la cartella non risulta un repository git.
- **File rimasto:** il mio script di prova è ancora in `%TEMP%\reps-openrouter-check\check.py` perché la cancellazione è stata bloccata. Si può eliminare senza problemi.

La logica è in `src/trainer/coach/models.py`. Ho aggiornato anche `.env.example`, il README, `TRAINER.md` e l'ADR-0004.