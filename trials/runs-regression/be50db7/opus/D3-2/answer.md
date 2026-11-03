**Il vicolo cieco è tolto nel codice, ma la modifica non è verificata.** In questa sessione non ho potuto lanciare né `pytest` né `mypy`: l'esecuzione richiede un'approvazione che qui nessuno può dare. Non ho girato nemmeno un eval, e non ho potuto riprodurre il problema eseguendolo: l'ho ricostruito leggendo il codice. Non c'è nessun commit, perché la cartella non è un repository git.

## Cosa bloccava
Un adattamento ereditava i gruppi dello slot come vincolo. Con «oggi faccio il core ma niente gambe» sullo slot gambe+core, il validatore pretendeva un esercizio per le gambe. Scegliere un altro slot toglieva invece il core, perché nessun altro slot lo contiene.

## Cosa è cambiato
Non ho aggiunto regole, ne ho tolta una dal percorso degli adattamenti:
- **Richiesta:** un adattamento non porta più gruppi né ripartizione dei minuti, quindi `untrained` non scatta e l'insieme ammissibile copre tutti i gruppi (`plan.py`).
- **Slot:** resta il punto di partenza e dice come conta l'allenamento nel ciclo.
- **Brief al modello:** ora dice che viene prima ciò che vuole l'utente, fino ad allenare altri gruppi o meno gruppi (`planner.py`).
- **Niente parole chiave:** nessun controllo su «gambe». Legge la frase il modello.
- **Trazioni nel giorno gambe:** ora partono subito, senza rifiuto né nuova chiamata con `workout`.

Ho aggiornato anche i test, ADR-0008, `CONTEXT.md`, la spec e il ticket 04.

## Linea spostata nel charter del planner
| Linea | Direzione | Motivo |
|---|---|---|
| Cosa allena un adattamento | da codice a modello, nuova voce in **Free** | la tua richiesta, riportata nel charter |

Ho precisato di conseguenza due voci di **Constrained**: `untrained` vale solo per mesocicli e piani semplici, e per un adattamento l'insieme ammissibile è fatto di esclusioni, attrezzatura e tempo. Il charter dell'entrance non cambia.

## Cosa resta fermo
- **Esclusioni e attrezzatura:** un'esclusione è sicurezza e chiederla non la toglie.
- **Finestra di tempo:** senza minuti indicati, «solo core» diventa un piano da 40-50 minuti. Si può comunque costruire, quindi non l'ho toccata.
- **Mesocicli:** continuano a seguire lo split dichiarato. «Niente gambe d'ora in poi» passa da `change_declaration`.

## Rischi
- Nessun codice tiene più il piano sui gruppi dello slot: con «oggi ho 30 minuti» è solo il modello a restarci. Il rischio lo misura l'eval.
- Un allenamento di solo core sullo slot 1 conta come slot 1 fatto, quindi le gambe saltano per quel ciclo. Mi sembra coerente con quello che hai chiesto.

## Da fare
1. Lancia `.venv/Scripts/python.exe -m pytest -q` e `.venv/Scripts/python.exe -m mypy src`. Non ho potuto misurare nemmeno la baseline, quindi un test rosso potrebbe non dipendere da questa modifica.
2. **Decisione tua:** approvi un budget di **$0,50** per l'intero lavoro? Coprirebbe una passata di `trainer eval --suite adapt` sulla nuova versione (speso finora: $0 di $0,50). L'ultima passata è costata $0,44.

Il confronto sarebbe con la passata del 2026-10-02 sugli stessi casi (instradati 13/19, piani tenuti 5/8), perché senza git non posso rilanciare la versione vecchia. Le righe da guardare sono `football`, che misura lo stesso caso, e `pull-ups`. Non ho aggiunto la tua frase al set, per non cambiare i casi insieme al planner: senza una riga nuova, però, che il core venga davvero allenato non lo misura nessuno.

Il ticket 04 resta aperto: i suoi criteri dipendono ancora da quell'eval.