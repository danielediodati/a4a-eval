---

# ⏸️ Ticket 10.3 — scritto, non chiuso
### Adattamento e modifica del mesociclo sono implementati, ma non li ho potuti eseguire
nessun commit (la cartella non è un repo git) · test non eseguiti · mypy non eseguito · regressioni non verificate

---

**Perché non è chiuso.** In questa sessione i permessi hanno bloccato ogni comando Python: `pytest`, `mypy` e `trainer`. In più la cartella non ha git. Quindi non ho fatto i passi 1, 2, 6, 7 e 8 della chiusura: nessuna casella spuntata, ROADMAP non segnata, ticket non cancellato, nessun commit. Ho fatto il `/code-review` (passo 3) e ho spostato le decisioni nel ticket (passo 4), dato che non esiste un messaggio di commit dove metterle.

**Cosa è stato costruito**
- Due nuovi handoff dell'entrance, `adapt_today` e `change_mesocycle`, senza argomenti. Le parole dell'utente arrivano al planner esattamente come le ha scritte, passate dal codice (`entrance.their_words`) e mai riformulate dal modello. Se c'è stata una domanda di chiarimento, vale anche il messaggio precedente.
- **Adattamento**: il planner pianifica un solo workout partendo dallo slot di oggi del mesociclo. Una volta accettato, diventa il workout servito di quello slot e, se c'era già un workout servito, lo sostituisce. Il mesociclo resta com'è.
- **Modifica**: il planner riscrive il mesociclo. Una volta accettata, sostituisce quello attivo e continua il conteggio dei cicli. `cycles` indica i cicli rimasti, contando quello in corso. Se nel frattempo il mesociclo attivo è cambiato, l'accettazione viene rifiutata e la ragione viene riportata come stato.
- **CLI**: `trainer plan --time 30` (e anche `--equipment`, `--exclude`, `--avoid`) adatta lo slot di oggi quando c'è un mesociclo. Se non c'è, lo dice e indica come rimediare.

**Cosa puoi lanciare.** Non ho output reali da incollare, perché non ho potuto eseguire nulla. Da lanciare:
```sh
uv run pytest
uv run mypy
uv run trainer plan --time 30
```

**Cosa si è rotto rispetto a prima.** Non lo so: la suite non è stata eseguita.

**Code review.** 9 finding, tutti affrontati:
- **Corretti con un test:**
  - una modifica lasciava orfano il workout già servito oggi;
  - il conteggio dei cicli veniva ricalcolato all'accettazione, invece che restare ancorato al mesociclo su cui era stato scritto il brief;
  - nel brief, `cycles` indicava il totale invece dei cicli rimasti;
  - la CLI ripiegava sul piano da zero senza dirlo;
  - un run dell'entrance poteva restare aperto senza fine registrata;
  - `changed` leggeva il mesociclo due volte, in modo non atomico.
- **Corretto senza test:** docstring accorciate.
- **Rifiutati, con la ragione scritta nel ticket:**
  - un adattamento accettato dopo che il conteggio è avanzato resta una prescrizione normale;
  - `their_words` può includere un messaggio precedente non pertinente;
  - `--from` non adatta lo slot di oggi.

**Charter.** Nessuna linea tra libero e vincolato si è spostata, e non è nata nessuna nuova seam: riconoscere adattamento o modifica resta una decisione dell'entrance, e l'adattamento è il planner in modalità singolo workout. Ho corretto solo i fatti nei due charter: gli handoff ora sono cinque, e ho aggiornato Input/Output del planner. Nessuna chiamata a pagamento.

**Dove siamo**
- Ho aggiunto test in `test_mesocycles`, `test_planner`, `test_entrance`, `test_bot`, `test_cli` e `test_engine_boundary`; nessuno è stato eseguito.
- Il README descrive i due nuovi comportamenti.
- Il prossimo passo è lanciare suite e mypy e correggere quello che salta fuori. Poi va misurata su un modello reale, con `TRAINER_DB` puntato a una fixture, la lettura di *"solo 30 minuti oggi"*, *"basta affondi"* e di una frase ambigua.

**Due limiti da conoscere:**
- In chat, i 30 minuti di *"solo 30 minuti oggi"* il planner li legge dalle parole e li rispetta per giudizio suo: nessun validatore li controlla. Il controllo c'è solo con il bottone *Solo 30 minuti* e con le opzioni della CLI, perché gli handoff non prendono argomenti.
- Accettare un mesociclo *nuovo* a metà ciclo lascia ancora prescritto il workout servito dal vecchio. È lo stesso problema di orfani, ereditato da 10.1/10.2, ed è annotato nel ticket.