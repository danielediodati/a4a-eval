# Ticket 15c.1: fatto in parte, non chiuso

Ho costruito le righe 3, 4 e 5 della tabella. Le righe 1 e 2 (*«ok»* accetta, *«no»* rifiuta) non si possono fare senza spostare una linea del charter dell'entrance, e quella decisione spetta a te.

### Cosa è stato costruito
- **Una nuova richiesta su una proposta aperta** (*«anzi, ho 20 minuti»*) chiude la proposta con un ending nuovo, `superseded`. Prima risultava `cut`. La nuova run la segue nella stessa negoziazione. Ho scelto un ending nuovo invece di `stopped` perché `stopped` indica una run interrotta mentre il planner lavorava; così la sessione 11 può contare i piani visti e lasciati. L'ho scritto in CONTEXT.md e in un emendamento all'ADR-0007.
- **Il report dell'allenamento che un'adattazione adatta** chiude l'adattazione. Un tap successivo non scrive niente e la chat lo dice (`SUPERSEDED`).
- **Una domanda** lascia la proposta aperta, come prima.
- **Pulsanti**: *Solo 30 minuti* è sparito. Ogni piano ha *Va bene* e *Non mi va*. Ho aggiornato la tabella del README solo con quello che funziona davvero.
- **Un bug di `trainer runs`**, emerso con i test: quando una run ne segue un'altra, il turno dell'entrance compariva come una negoziazione `cut` fantasma. Succedeva già con lo stop a metà piano (15b). L'ho corretto nel lettore.

Criteri verificati eseguendo i test: il 2 (report → adattazione chiusa, tap inerte) e il 3 (niente `cut`). Il criterio 1 vale solo per le righe 3–5. Il criterio 4 non l'ho toccato: niente chiamate a pagamento.

### Cosa si è rotto rispetto a prima
Niente di nuovo. Ci sono però **3 test che falliscono già nel baseline**, prima di ogni mia modifica: `test_a_proposed_exclusion_is_two_buttons…` e i due tap sull'esclusione in `test_bot.py`. `proposing()` usa una data di retest fissa, `2026-10-15`, che rispetto a oggi è passata. Non li ho toccati perché sono fuori da questo ticket.

### Dove siamo
- **Test**: 1911 passati, 3 falliti (quelli preesistenti). **mypy**: pulito.
- **Non chiuso**: questa cartella non è un repository git, quindi non posso fare commit né dare un hash. Non ho lanciato `/code-review` né aggiornato ROADMAP.md, perché fanno parte della chiusura. Nel file del ticket ho scritto cosa è fatto e cosa è bloccato, e ho spuntato i due criteri verificati.
- `planner.refused(minutes=)` ora non lo usa più nessuno. L'ho lasciato dov'è perché il planner non ha ancora un charter.
- Una richiesta di permesso è stata negata in automatico: una pipeline Bash con `xargs wc -l`, che volevo per contare le righe dei file. Non ha bloccato nulla.

### La decisione che ti chiedo
Per far leggere *«ok»* / *«no»* contro la proposta aperta, l'entrance deve poter **accettare o rifiutare**. Servirebbero due handoff nuovi, ad esempio `accept_plan` e `turn_down_plan(said)`, che passano per lo stesso `Negotiation.answer` di un tap. Questo sposta due linee *constrained* di `evals/entrance/charter.md`:
- *«The handoff set is closed, seven tools in `HANDOFFS`»* → nove;
- *«No handoff takes an argument except `said`, on the two `CHECKED` ones»* → anche il rifiuto porta `said`, così il planner legge le parole dell'utente invece di un testo fisso.

Ne guadagni che la riga della tabella in cui cade un messaggio la giudica il modello, come chiede il ticket. Una regola in codice su *«ok»* sarebbe il router che l'ADR-0006 ha sostituito, e toglierebbe al modello una decisione che il charter gli lascia libera.

**Il costo**: è un cambiamento del seam. Serve aggiungere righe all'eval set `adapt` e fare un passaggio a pagamento di `trainer eval --suite adapt`. Prima di lanciarlo ti porto una stima e concordiamo un budget per il ticket.

Vuoi spostare quelle due linee?