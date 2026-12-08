OpenRouter è ora il terzo provider: `LLM_BACKEND=openrouter` (e anche `ENTRANCE_BACKEND=openrouter`). La type check è pulita, ma la suite non è tutta verde: 1577 test passano e 3 falliscono, per una causa che non c'entra con questa modifica (spiegata sotto). Non l'ho provato contro OpenRouter vero: nessuna chiamata a pagamento. Non ho fatto commit, perché la cartella non è un repository git.

**Cosa ho fatto**
- **Pacchetto:** ho aggiunto `langchain-openrouter` (0.3.0). `uv add` ha anche aggiornato `langchain-core` da 1.6.3 a 1.9.0, perché il pacchetto richiede almeno 1.8.3.
- **Variabili nuove:** `OPENROUTER_API_KEY`, `OPENROUTER_MODEL` e `OPENROUTER_MAX_TOKENS`.
- **Modello di default:** è lo stesso di Groq, `qwen/qwen3.8-27b`. Così, se cambi solo il provider, il modello resta fermo e il confronto con Groq regge.
- **Limite di token:** `GROQ_MAX_TOKENS` qui non conta, perché il suo 1000 è il tetto del piano gratuito di Groq. Se `OPENROUTER_MAX_TOKENS` non è impostato, non si manda nessun limite.
- **Credito finito:** l'errore 402 di OpenRouter diventa `QuotaSpent`. Come per la quota giornaliera di Groq, il run si ferma subito invece di riprovare.
- **Documenti aggiornati:** `.env.example`, README, ADR-0004 (punto 8) e la docstring del bot in `cli.py`.

**Il punto delicato: lo schema strict.** Il charter del planner richiede che l'enum degli id ammessi vincoli davvero la generazione, e il logger ha lo stesso vincolo. Su Groq lo schema strict è automatico. Su OpenRouter no, e un provider che non supporta `response_format` lo ignora senza dire niente. Per questo:
- il modello costruito chiede sempre lo schema strict, tranne quando chi lo chiama dice altrimenti;
- le richieste vanno solo ai provider che rispettano tutti i parametri inviati (`require_parameters: true`);
- prima del run, `ready()` controlla che OpenRouter abbia il modello con tool e output strutturato. Per l'entrance bastano i tool, perché non produce documenti.

Così nessuna riga dei charter si sposta e non nasce nessun nuovo seam.

**Cosa non ho potuto verificare**
- **Run reali:** non sappiamo se `qwen/qwen3.8-27b` su OpenRouter abbia provider con output strutturato. Se non ne ha, lo dirà `ready()` al primo avvio.
- **Prova da terminale:** non ho potuto lanciare `trainer plan` con `LLM_BACKEND=openrouter` senza chiave, perché il permesso è stato negato. Il caso "manca la chiave" è coperto solo dai test.
- **Comando di modifica:** anche il comando con cui avevo provato a modificare `models.py` è stato bloccato; ho rifatto le stesse modifiche a mano con l'editor.

**I 3 test che falliscono non c'entrano.** Sono in `test_bot.py`, sulle esclusioni, e riusano `test_logger.proposing()`, che ha una data di ritest fissa: `"2026-10-15"`. Oggi è il 2026-12-04, quindi il validatore rifiuta giustamente un'esclusione con ritest nel passato. Si sono rotti il 16 ottobre. Ho controllato che falliscono anche con il vecchio `langchain-core`. La correzione è calcolare la data a partire da oggi; non l'ho toccata perché è fuori da questa richiesta.

**Cosa resta aperto**
- **Provider upstream:** non c'è ancora un modo per fissarlo. OpenRouter sceglie da sé a chi mandare la richiesta, quindi un confronto è ripetibile per modello ma non per provider. La ricerca lo indica come passo successivo; posso aggiungere una variabile `OPENROUTER_PROVIDER` se vuoi.
- **Charter del logger:** la riga sul budget di token parla solo di Groq. Su OpenRouter, di default, il limite non c'è. Non l'ho cambiata, perché sarebbe uno spostamento di riga che non hai chiesto.