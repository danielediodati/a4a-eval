---

# ⏸️ Ticket 10.3: costruito, non chiuso

### Adattare l'allenamento di oggi o cambiare il mesociclo, dalla chat o dalla CLI

nessun commit (la cartella non è un repo git) · 1557 test verdi · mypy pulito · niente rotto

---

**Cosa è stato costruito**

L'entrance ha due handoff nuovi. `adapt_today` pianifica l'allenamento di oggi partendo dallo slot del mesociclo e lascia il mesociclo com'è. `change_mesocycle` lo riscrive per i cicli rimasti e continua il conteggio dei cicli. Quando dalla frase non capisce se vale solo per oggi o da ora in poi, il prompt le chiede di domandarlo. Al planner arrivano le parole dell'utente esattamente come scritte, comprese quelle prima della domanda di chiarimento. Un adattamento accettato diventa il servito di quello slot, quindi chiedendo di nuovo esce lui. In CLI `trainer plan --time 30` (o `--equipment`, `--exclude`, `--avoid`) con un mesociclo attivo diventa un adattamento.

**Cosa puoi lanciare**

Il criterio che dipende dal modello vero non l'ho potuto lanciare (sotto). Ecco i test che percorrono i criteri dalla chat, con entrance e planner scriptati:

```
PASSED tests/test_bot.py::test_only_thirty_minutes_today_is_adapted_and_the_mesocycle_is_unchanged
PASSED tests/test_bot.py::test_asked_again_after_an_adaptation_it_serves_the_adapted_workout
PASSED tests/test_bot.py::test_no_more_lunges_is_a_change_that_continues_the_cycle_count
PASSED tests/test_bot.py::test_a_sentence_that_could_be_either_is_asked_about_and_the_answer_carries_it
PASSED tests/test_bot.py::test_with_no_mesocycle_there_is_nothing_to_adapt_and_nothing_runs
```

In CLI: `uv run trainer plan --time 30` stampa `adapting: workout N of mesocycle M; the mesocycle stays as it is`. Se il mesociclo è finito o lo split è cambiato, dice `not adapting: …; planning one workout from nothing`.

**Cosa si è rotto rispetto a prima**

Nulla per colpa di questo ticket. Prima di toccare qualsiasi cosa, però, la suite aveva già 3 test rossi in `test_bot.py` (le esclusioni proposte dal logger). Usavano una data di retest fissa, `2026-10-15`, che con l'orologio di oggi è nel passato. Ora la data è relativa a oggi.

**Dove siamo**

- 1557 test verdi (erano 1522 verdi più 3 rossi); mypy pulito su 85 file.
- Il ticket è `needs-info`: per le regole di CLAUDE.md non l'ho chiuso. Resta aperto un criterio, quello che il modello vero legga *«solo 30 minuti oggi»* come adattamento, *«basta affondi»* come cambio e chieda davanti a una frase ambigua. Serve una run su un modello reale: ha bisogno della tua approvazione e di un budget da concordare. Questa sessione non poteva chiederteli.
- Niente commit, niente hash in ROADMAP, file del ticket non cancellato: la cartella non è un repository git.
- Il ticket 04 ora contiene tre vincoli lasciati da questo, nella sezione *Left by 03*.

**Charter:** nessuna linea si è spostata. Ho aggiornato gli elenchi che devono restare veri: cinque handoff invece di tre, l'input del planner, cosa scrive l'accettazione. Ho registrato le decisioni nuove: distinguere oggi da sempre è una lettura libera del modello, e le parole passano esattamente come scritte. Una cosa da sapere: in chat le parole dell'utente vanno al planner ma non diventano vincoli. Quindi il validatore non controlla che «30 minuti» sia rispettato; lo controlla solo con i flag della CLI. Farlo anche in chat sposterebbe una linea, e solo tu puoi chiederlo.

**Code review:** ho corretto due segnalazioni, ciascuna con un test:
- un allenamento già servito e poi adattato, o sostituito da un nuovo mesociclo, restava come seconda prescrizione aperta nello stesso giorno, e il deficit di volume li contava entrambi;
- l'adattamento in CLI ripiegava in silenzio su un mesociclo finito.

Ho rifiutato le altre, con questo motivo:
- già presenti prima di questo ticket: le chiamate a tool su un turno senza tool (un provider non le genera se non riceve tool), `_served` che legge la config dopo il commit, `validate` senza `reported()`;
- voluta e già scritta nella charter: il brief del mesociclo prende le esclusioni dal primo slot;
- coerente col prompt, che chiede una sola domanda breve: il limite di 3 messaggi.

Ho spostato nel ticket 04 il caso dello split cambiato, che l'entrance legge come «nessun mesociclo».

Un'ultima cosa: è stato un test mio, non la review, a trovare il difetto più insidioso. Lo slot servito puntava all'allenamento adattato, ma in chat mostrava lo slot del mesociclo. Ora `record_served` restituisce quello che è stato servito davvero.