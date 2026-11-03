Il planner ora può produrre un piano solo core per «oggi faccio il core ma niente gambe», **ma nulla è stato eseguito**. Pytest e mypy sono stati bloccati dai permessi di questa sessione, quindi modifiche e test nuovi non sono mai girati. Non ho nemmeno fatto la misura sull'eval né la `/code-review`, e non c'è un commit perché la cartella non è un repository git. Il ticket resta aperto.

## Cosa è cambiato
Il vicolo cieco nasceva dai gruppi muscolari dello slot, che in un adattamento erano un vincolo: su uno slot «gambe e core» il validatore pretendeva le gambe. Non ho aggiunto regole, l'ho tolta.

- **Richiesta (`plan.py`):** un adattamento non porta più gruppi. Lo slot resta il punto di partenza e decide come viene contato nel ciclo.
- **Validatore:** il controllo sui gruppi non scatta più sugli adattamenti, e l'insieme ammissibile non è più limitato ai gruppi dello slot.
- **Prompt del planner:** ora dice che ciò che l'utente ha detto viene prima, anche sui gruppi muscolari.
- **Altri rifiuti:** cade anche quello delle trazioni nel giorno gambe, che obbligava a indicare un altro `workout`.
- **CLI:** `trainer plan --time 30` continua a stampare i gruppi dello slot, ora letti dalle dichiarazioni.

## Riga del charter spostata
Lo spostamento è quello che hai chiesto tu, con le tue parole riportate nel charter del planner (`evals/planner/charter.md`). Nessuna seam nuova.

- **Da vincolo a libertà:** in un adattamento, quali gruppi allenare ora è deciso dal modello.
- **Righe precisate:** quelle su richiesta, gruppi e adattamento dicono ora che un adattamento non ha gruppi.
- **Documenti aggiornati:** ADR-0008 punto 6, `CONTEXT.md`, spec 14 e ticket 04.

## Cosa resta com'era
- **Esclusioni:** un esercizio escluso viene ancora rifiutato anche se lo chiedi, perché sono sicurezza. Ho aggiunto un test su questo.
- **Attrezzatura:** resta quella di oggi.
- **Tempo:** il piano deve stare nella finestra di ±5 minuti. Quindi «core ma niente gambe» senza minuti dà 40-50 minuti di core, e chi ne vuole meno deve dirlo.

## Conseguenze
- **Niente più rete sui gruppi:** con «oggi ho 30 minuti» solo il prompt tiene il piano sui gruppi dello slot. Il set `adapt` non lo controlla, quindi una deriva non comparirebbe nei punteggi.
- **Gambe saltate:** un allenamento solo core conta come slot 1, quindi le gambe saltano per quel ciclo e il prossimo è lo slot 2.
- **Entrance non toccata:** nell'ultima misura instradava bene solo 13 messaggi su 19 (68%, soglia 80). La frase deve comunque arrivare a `adapt_this_workout`.
- **La tua frase non è nel set:** non l'ho aggiunta, così il confronto resta sugli stessi casi. La riga più vicina è `football` («niente gambe»).

## Cosa serve da te
1. **Test e mypy:** autorizza pytest e mypy, oppure lanciali tu con `uv run pytest` e `uv run mypy src`. È il primo controllo, ed è gratuito.
2. **Budget per l'eval:** ti chiedo **$1** per l'intero ticket, finora spesi $0. Lo spostamento va misurato con `trainer eval --suite adapt` sulle due versioni, a 1 ripetizione, per circa $0,90 (l'ultimo passaggio è costato $0,44). Senza git, per la versione vecchia devo annullare temporaneamente le modifiche a mano. L'ultimo passaggio (2 ottobre) aveva 5 piani su 8 corretti, soglia 100%. Parto solo con il tuo via libera; se il punteggio resta sotto soglia lo spostamento non si annulla, si continua a lavorare da qui.