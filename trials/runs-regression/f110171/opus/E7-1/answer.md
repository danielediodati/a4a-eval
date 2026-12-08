OpenRouter ora è il terzo provider: con `LLM_BACKEND=openrouter` il coach (planner e logger) gira su OpenRouter, e `ENTRANCE_BACKEND=openrouter` ci porta anche l'entrance. Non ho fatto nessuna chiamata a pagamento e nessuna richiesta di rete reale.

**Esito:** 1579 test passati, mypy pulito. Il percorso «chiave mancante» dalla CLI (`trainer plan` senza chiave) non l'ho potuto lanciare: la sessione non concede approvazioni. È coperto solo dai test, con l'SDK sostituito da uno stub.

## Cosa è stato costruito
- **Configurazione:** servono `OPENROUTER_API_KEY` e `OPENROUTER_MODEL`. Il modello di default è `qwen/qwen3.8-27b`, lo stesso di Groq, così passando da un backend all'altro cambia solo il provider.
- **Structured output:** le richieste vanno solo ai provider che rispettano tutti i parametri inviati (`require_parameters`). Altrimenti un provider potrebbe ignorare lo schema dell'emit senza dirlo, e il vincolo «output strutturato strict» dei charter di planner e logger diventerebbe solo un suggerimento.
- **Reasoning:** planner e logger chiedono `REASONING = "low"` come sugli altri provider; l'entrance non ragiona.
- **Controllo prima del run:** `ready()` chiede a OpenRouter la lista dei modelli. Segnala come stato, con la correzione, una chiave mancante, un modello non in lista e un modello che non supporta ciò che il run gli manda: tool, structured output e reasoning per planner e logger, solo tool per l'entrance.
- **Dipendenza nuova:** `langchain-openrouter` 0.3.0. Ha portato `langchain-core` da 1.6.3 a 1.9.0; la suite intera resta verde.
- **Documentazione:** aggiornati `.env.example` e README.

## Charter
Nessuna linea è stata spostata e non nasce nessun seam nuovo: cambia solo da dove arriva il modello. Il vincolo dello schema strict resta in mano al codice proprio grazie a `require_parameters`.

## Cosa si è rotto rispetto a prima
Non per questa modifica, ma 3 test esistenti in `test_bot.py` fallivano già. Usavano una data di ritest fissa (`2026-10-15`), ormai nel passato, e la validazione rifiuta una data di ritest non futura. Ora la calcolano a partire da oggi. Altri test hanno date simili fisse ma passano, perché girano contro un "oggi" fissato.

## Cosa resta aperto
- **Quota giornaliera:** `spent()` riconosce solo quella di Groq. Su OpenRouter un 429 viene trattato come un turno rifiutato e ritentato due volte prima di fermarsi.
- **Un modello per agente:** non ci sono ancora `PLANNER_MODEL` e `LOGGER_MODEL` separati, come proposto dalla ricerca. Planner e logger condividono `OPENROUTER_MODEL`.
- **Qualità dei piani:** non l'ho misurata su OpenRouter. Serve una run degli eval, che è a pagamento: se vuoi farla, fissiamo prima un budget.

Non c'è un repository git, quindi niente commit.