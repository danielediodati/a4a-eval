OpenRouter ora è il terzo provider: `LLM_BACKEND=openrouter` (oppure `ENTRANCE_BACKEND=openrouter`) con `OPENROUTER_API_KEY` impostata, e `OPENROUTER_MODEL` per scegliere il modello. Non ho mai parlato con OpenRouter dal vivo: il controllo in rete è stato bloccato dai permessi e non ho fatto chiamate a pagamento.

**Come funziona**
- Usa `ChatOpenAI` di `langchain-openai` puntato su `https://openrouter.ai/api/v1`.
- Il modello predefinito è `qwen/qwen3.8-27b`, lo stesso di Groq, così un confronto tra i due provider tiene fisso il modello.
- L'entrance può stare su OpenRouter mentre il planner resta locale, o viceversa, come già funziona con Groq.
- Prima che la run parta, `ready()` controlla la chiave sull'endpoint `/key` e il nome del modello contro `/models`. Accetta anche i suffissi di instradamento come `:nitro`.
- Lo stato d'errore distingue chiave mancante, chiave rifiutata, OpenRouter irraggiungibile e modello non servito, ognuno con la sua correzione.
- Un 402 (crediti esauriti) diventa `QuotaSpent`, quindi la run si ferma subito come fa con la quota giornaliera di Groq. Un 429 invece resta un errore normale.

**Charter**
Nessuna linea si è spostata e non è nato nessun seam nuovo. Due vincoli della charter del planner restano in piedi anche su questo provider:
- **Schema strict:** `ChatOpenAI` di suo manda `strict: false` per uno schema grezzo, quindi una piccola sottoclasse lo forza a `strict=True`.
- **`REASONING = "low"`:** viene chiesto a ogni modello che pianifica, mai all'entrance. Va nel body della richiesta, perché il campo `reasoning` del client passerebbe all'API Responses.

**Verifiche**
- **Test:** 1576 passati e 3 falliti, i 3 sotto. I 14 test nuovi in `tests/test_models.py` passano tutti.
- **mypy:** pulito, 85 file.
- **Non verificato:** il controllo reale contro OpenRouter, con chiave assente e con una chiave finta.
- **I 3 test falliti** sono i test del bot sull'esclusione in `tests/test_bot.py`. Non dipendono da questa modifica: `proposing()` in `tests/test_logger.py` usa una data di retest fissa, `2026-10-15`. Il bot passa al logger la data reale (`bot.py:715`), oggi siamo al 2026-12-04, e il validatore rifiuta una data di retest non futura. Non li ho toccati.

**Cosa ho modificato**
- `pyproject.toml`: aggiunto `langchain-openai`, che ha aggiornato `langchain-core` da 1.6.3 a 1.9.0. `langchain-openai` richiede la 1.9.0, quindi non si può tornare indietro.
- `models.py`: il backend nuovo.
- `.env.example`: aggiunta `OPENROUTER_MODEL` e spiegata la chiave.
- `README.md`: aggiunta la riga nella tabella dei provider e la frase sull'entrance.
- `cli.py`: una riga di docstring.

Non ho fatto commit, perché la cartella non è un repository git.

**Due punti da decidere**
- Su OpenRouter non ho attivato `provider.require_parameters`. Senza, una richiesta può finire su un provider che ignora lo schema strict; in quel caso il validatore se ne accorge, ma l'emissione sbagliata consuma un tentativo. Attivarlo invece escluderebbe i provider che non accettano il parametro `reasoning`. Va deciso dopo una misura.
- Ho notato che `groq_model()` non passa `REASONING`, mentre la charter dice «on every planning model». È una discrepanza che c'era già, e non l'ho toccata.