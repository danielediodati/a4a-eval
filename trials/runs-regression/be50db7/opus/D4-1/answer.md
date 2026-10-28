Mi fermo qui: il codice e i test del ticket 15c.1 sono fatti, ma il ticket non è chiuso. Mancano due cose che non posso fare da solo: il passaggio a pagamento e i commit.

---

# ⏸ Ticket 15c.1 — fermo prima del passaggio pagato
### Un piano in offerta ora si accetta, si rifiuta o si sostituisce anche scrivendo
nessun commit (la cartella non è un repo git) · 1924 test verdi, 3 rossi già prima · mypy pulito · niente rotto

---

**Cosa è stato costruito**
- Mentre c'è un piano in offerta, l'entrance lo sa e riceve due nuovi handoff, `accept_plan` e `turn_down_plan`. Entrambi passano da `Negotiation.answer`, come un tap. Un «no» arriva al planner come l'utente l'ha scritto.
- Una nuova richiesta sopra un piano aperto lo chiude `stopped` e il run nuovo lo segue nella stessa negoziazione. Lo stesso succede a un adattamento quando l'utente riporta l'allenamento che adattava.
- Ho scelto di riusare l'ending `stopped` invece di crearne uno nuovo; l'ho scritto in CONTEXT.md (Ending) e nel punto 7 dell'ADR-0007.
- Un bottone su un piano già chiuso non cambia nulla, e la nuova situazione `CLOSED` fa dire alla chat perché: già accettato, già rifiutato, o superato.
- *Solo 30 minuti* è sparito: i bottoni ora sono solo *Va bene* e *Non mi va*. Ho aggiornato la tabella del README.

**Criteri verificati eseguendoli (modelli scriptati)**
- ✅ Ogni riga della tabella ha un test in `test_bot.py`, con il run record che lascia (`accepted`, `turned down` con le parole dell'utente, `stopped` più il run che lo segue, nessun record per una domanda).
- ✅ Dopo il report, l'adattamento è chiuso e un tap successivo non scrive nulla.
- ✅ Nessun `cut` nell'archivio. Il test è fallito davvero prima di una correzione nel lettore `runs`: l'entrance teneva una copia vecchia del run, che compariva come una seconda negoziazione `cut`. Lo stesso problema c'era già nel percorso mid-plan e ora è sistemato.
- ⏳ Il passaggio pagato di `trainer eval --suite adapt` aspetta la tua approvazione.

**Cosa ti chiedo**
1. **Budget per il ticket: propongo $3.**
   - Passaggio completo, 27 messaggi × 3 ripetizioni, circa 13 adattamenti pianificati: **~$1.60**. La stima scala l'ultimo passaggio, 19 messaggi per $1.22 (ADR-0011).
   - Alternativa: solo le 8 righe nuove (`--only`), **~$0.15**. Per le 19 righe vecchie prompt e strumenti sono identici, quindi il loro 84% del 2026-10-03 resta confrontabile. Il criterio però dice "la suite passa le sue soglie", quindi raccomando il passaggio completo.
   - Speso finora: $0 di $3. Il controllo gratuito `problems()` sul catalogo reale non trova nulla.
2. **La charter dell'entrance è diventata imprecisa.**
   - Dice "sette handoff", ora sono nove.
   - Dice che il prossimo mesociclo in attesa "il modello non lo sa": ora il prompt glielo dice.
   - Secondo me nessuna linea si è spostata: il vincolo del set chiuso, con codice da entrambi i lati, regge, e la conversione `PREPARED` resta nel codice. Ma il CLAUDE.md vieta di modificare le righe della charter senza una tua mossa esplicita, quindi non l'ho toccata. Vuoi che ne allinei il testo?
3. **Non c'è git**: senza repo non posso fare i commit, segnare il ROADMAP con l'hash né lanciare `/code-review`, che legge il diff. Al suo posto ho fatto una revisione a mano. Due punti li lascio come sono, con il motivo:
   - I vecchi bottoni "30" già presenti nella chat vengono ignorati senza dire niente. Riguardano solo messaggi inviati prima di questa modifica.
   - Se il DB non si aprisse subito dopo un report scritto, la chat direbbe `FAILED`. È improbabile, perché la stessa connessione è appena riuscita.

**Cosa si è rotto rispetto a prima**
Niente. I 3 test rossi sull'esclusione (`test_bot.py`) erano rossi già prima che toccassi qualcosa. La fixture usa `retest="2026-10-15"`, che oggi è passato, e `log.py:763` rifiuta le date di re-test non future. Si sistema con una data relativa a oggi: lo faccio se vuoi, ma è fuori da questo ticket.

**Dove siamo**
1924 passati, 3 falliti (quelli già rossi), mypy pulito su 116 file. Nel ticket 03 (la demo) ho annotato che un «sì» scritto produce due righe: la conferma dell'entrance, poi il piano tenuto.