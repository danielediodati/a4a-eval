Ho tolto la regola che portava al vicolo cieco: in un adattamento i gruppi muscolari dello slot non vincolano più il piano, sono solo il punto di partenza. Prima la regola costringeva ogni piano a includere le gambe, qualunque cosa avessi detto. Ora un piano di solo core sullo slot «gambe, core» passa il validatore. Nessuna regola nuova. La suite paga non l'ho lanciata, quindi l'effetto sul modello non è ancora misurato.

**Cosa cambia**
- **La richiesta** (`src/trainer/plan.py`): per un adattamento non porta più né i gruppi né la loro ripartizione dei minuti. I gruppi dello slot restano su `Adapting.groups`, così il brief e la CLI li mostrano lo stesso. Gli esercizi ammessi dipendono solo da attrezzatura, esclusioni e tempo, e il controllo sui gruppi non scatta più.
- **Il brief** (`src/trainer/coach/planner.py`): ora dice al modello che lo slot allena quei gruppi, che è da lì che parte e non è una regola, e che ciò che l'utente chiede viene prima.
- **Le trazioni nel giorno gambe** (riga 8 del set) partono sullo slot dovuto. Non serve più richiamare lo strumento con `workout`. Il suggerimento che lo diceva non poteva più scattare e l'ho tolto.
- **Restano controllati dal codice**: le esclusioni, i minuti (±5), l'attrezzatura, gli esercizi chiesti o tolti, i duplicati e i piani già rifiutati. Le esclusioni sono sicurezza, il resto è ciò che hai chiesto tu.

**Quale linea si è spostata** (`evals/planner/charter.md`): i gruppi dello slot passano da *Constrained* a *Free*. La riga Free sull'adattamento ora li comprende, con la tua motivazione: la volontà dell'utente prima, e una regola per ogni frase porta a vicoli ciechi. La riga Constrained su `untrained` ora dice che un adattamento non chiede gruppi. Nella nota del ticket 04 ho tolto l'istruzione di richiamare la riga 8 con `workout`.

**Test**
- mypy pulito.
- 1851 test passati e 3 falliti, in `tests/test_bot.py`: i test sui bottoni di conferma di un'esclusione. Non passano da un adattamento. Il motivo è la data: `proposing` in `tests/test_logger.py` ha la data di ri-test fissa al 2026-10-15, e oggi è il 25. Il repository non è sotto git, quindi non ho potuto rilanciarli sul codice di prima per confermarlo; non li ho toccati.
- Ho aggiunto un test per «oggi faccio il core ma niente gambe» e ho aggiornato quelli che si aspettavano il rifiuto.

**Da decidere**
- Questa modifica toglie anche la protezione su «niente gambe» detto senza `workout`. Il modello può fare la parte alta del corpo sullo slot gambe, e quello slot viene segnato come fatto. Stabilire quale slot conta come fatto resta compito dell'entrata.
- La misura vera è `trainer eval --suite adapt`, che spende crediti. L'ultimo passaggio è costato circa $0.44. Ti propongo un budget di **$1** per questa modifica, se vuoi che la lanci.