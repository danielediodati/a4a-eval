## La slot non vincola più i gruppi: decide ciò che chiede l'utente

Non ho aggiunto regole, ne ho tolta una. In un adattamento la richiesta non prende più i gruppi muscolari dalla slot del mesociclo. Quindi l'insieme degli esercizi ammessi, lo schema di output e il controllo «ogni gruppo allenato» non sono più ristretti a quei gruppi. La slot resta solo il punto di partenza: il planner la vede nel brief, ma il brief ora dice che quello che l'utente ha detto viene prima, gruppi compresi.

**Cosa cambia in pratica**
- *«oggi faccio il core ma niente gambe»* nel giorno gambe: un piano di solo core passa il validatore. Prima veniva rifiutato perché gli esercizi non erano ammessi in quella slot. C'è un test che lo verifica e che col codice di prima fallirebbe.
- *«oggi vorrei fare trazioni»* nel giorno gambe ora parte con la sola frase dell'utente. Prima veniva rifiutato, e all'entrance si chiedeva di richiamare lo strumento con un altro `workout`.
- Restano i vincoli che non dipendono dalla slot: esclusioni, attrezzatura, minuti (±5), esercizi chiesti o lasciati fuori, nessun esercizio ripetuto.

**Modifiche al codice**
- `plan.py`: `adaptation_requested` lascia `groups` e `allocation` vuoti. I gruppi della slot passano in `Adapting.groups`, che serve solo al brief. Ho tolto da `_admits` il suggerimento «prova un altro `workout`», che ormai non serviva più a niente.
- `coach/planner.py`: il brief dell'adattamento dice quali gruppi allena la slot e che quello che ha detto l'utente può cambiare tutto.
- `cli.py`: la riga «adapting mesocycle workout …» legge i gruppi dalla slot.

**Charter del planner (`evals/planner/charter.md`)**: ho spostato una linea. In un adattamento, quali gruppi si allenano passa da *vincolato* a *libero*, con la tua motivazione citata. Ho annotato la conseguenza anche nelle righe vincolate su gruppi e ammissibilità, e aggiornato il ticket 04, che dava per scontato il rifiuto della riga 8.

**Verifiche**
- Type check (mypy) pulito.
- Test: 1850 passano, 3 falliscono. I 3 sono in `test_bot.py` (conferma di un'esclusione proposta) e non dipendono da questa modifica: `proposing()` in `tests/test_logger.py:559` usa come data di re-test `2026-10-15`, ormai passata, e il logger la rifiuta. Basta aggiornare la data; non l'ho toccata perché è fuori da questa richiesta.
- `/code-review` non l'ho eseguito: questa modifica non chiude un ticket.

**Da decidere**
- **Quale slot conta come fatta.** Un adattamento conta ancora come la slot di partenza. Se nel giorno gambe fai solo core, in questo ciclo le gambe restano scoperte. Lo considero rispettare la tua volontà, ma dimmi se preferisci un altro comportamento.
- **Misura.** Non ho lanciato niente di a pagamento. Per vedere l'effetto sul modello vero serve un passaggio di `trainer eval --suite adapt`: l'ultima stima era circa $0,44 a ripetizione. Lo lancio solo se mi dai l'ok e un budget.

Non ho fatto commit: la cartella non è un repository git.