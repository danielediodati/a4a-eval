---

# ⚠️ Ticket 10.3: costruito, non committato
### Un adattamento rifà solo l'allenamento di oggi; una modifica riscrive il mesociclo e tiene il conteggio dei cicli
nessun commit (la cartella non è un repo git) · 1551 test · mypy pulito · niente rotto

---

**Cosa è stato costruito**

L'entrance ha due nuovi handoff senza argomenti. `adapt_today` riavvia il planner in modalità singolo allenamento, partendo dallo slot di oggi e dalle parole dell'utente. Accettato, l'allenamento diventa quello servito oggi e il mesociclo resta com'è. `change_mesocycle` riavvia il planner in modalità mesociclo, partendo dal mesociclo attivo. Accettato, sostituisce quello attivo e il conteggio dei cicli continua da dove era. Se non è chiaro se l'utente intende «solo oggi» o «da ora in poi», il prompt dice al modello di chiedere: è una lettura del modello, non una regola a parole chiave. Dalla CLI, `trainer plan --time/--equipment/--exclude/--avoid` con un mesociclo attivo adatta lo slot di oggi.

**Cosa puoi lanciare**

```
$ uv run pytest -p no:cacheprovider
1551 passed in 116.01s (0:01:56)
$ uv run mypy
Success: no issues found in 85 source files
```
- `trainer plan --time 30` stampa `adapting: workout 1 of the mesocycle, for today only -- the mesocycle stays as it is`.
- Senza mesociclo stampa `not adapting, planning from nothing: no mesocycle has been accepted; ...`.

Le ho viste solo nei test, con un modello finto.

**Criteri di accettazione: verificati solo in parte**
- **Criteri 1 e 2:** li ho eseguiti end-to-end nel bot, ma con modelli finti. Ho visto *«solo 30 minuti oggi»* → adattamento → accettato → mesociclo nel DB identico. Ho visto *«basta affondi»* → modifica → accettata → nuovo mesociclo, ciclo 2 resta ciclo 2.
- **Non verificato:** che il modello vero scelga l'handoff giusto, e che il nuovo mesociclo non contenga affondi. Sono decisioni del modello.
- **Criterio 3** («chiede invece di indovinare»): non verificato, dipende solo dal modello. Ho testato solo che la domanda di chiarimento e la risposta arrivino insieme al planner.
- **Perché:** questa sessione non può chiedere approvazioni, quindi non ho potuto contattare Ollama e non ho fatto chiamate a pagamento. Serve una prova col modello vero.

**Cosa si è rotto rispetto a prima**

Niente. Nella baseline c'erano già 3 test rossi in `test_bot.py`: usavano una data di retest fissa (`2026-10-15`) che oggi è nel passato. Ora la data è calcolata rispetto a oggi.

**Code review:** 9 finding.
- **Corretti, ognuno con un test:**
  - una modifica scritta su un mesociclo già sostituito nel frattempo viene ora rifiutata;
  - la prescrizione non eseguita che un adattamento o una modifica sostituisce ora viene ritirata (prima sarebbe risultata un allenamento saltato);
  - la CLI dice perché pianifica da zero.
- **Rifiutati, con motivo:**
  - limite di 4096 caratteri di Telegram per un mesociclo: preesistente, annotato nel ticket 04;
  - tap su *Solo 30 minuti* durante l'offerta di un mesociclo: non riproducibile, l'id dell'interrupt lo fa già risultare superato;
  - brief con le esclusioni del solo primo slot: è una linea del charter, non la sposto;
  - `NO_MESOCYCLE` usato anche per uno split cambiato: preesistente, e la correzione è comunque «pianificane uno»;
  - closure duplicata e docstring lunghe preesistenti: fuori scope. Le docstring che ho scritto io le ho portate a una riga.

**Charter:** ho aggiornato entrance e planner perché descrivano i nuovi handoff, `carrying`, `Adapting`/`Changing` e come vengono scritti. Nessuna linea si è spostata tra libero e vincolato. Due punti da guardare:
- in una modifica, il `cycles` del modello conta i cicli «da questo in poi», e il codice salva `ciclo − 1 + cycles`;
- «30 minuti» detto a parole arriva al planner come testo e nessun codice lo controlla. Il bottone e `--time` invece impostano i minuti e vengono controllati.

**Dove siamo**

1551 test, mypy pulito. Il 10.4 e il 10.5 sono sbloccati. Il 10.4 eredita due note nel suo ticket, e nell'11.3 c'è una nota sui minuti chiesti a parole: con il minimo a −5 minuti, un adattamento «solo 30 minuti» su 45 dichiarati verrebbe rifiutato.

**Da fare a te:**
1. Committa con `Close ticket 10.3`.
2. Aggiungi l'hash in ROADMAP: ho scritto `— **done**` senza hash.
3. Ho cancellato il file del ticket.

Una cosa strana: il ticket 01 è ancora in `issues/` e in ROADMAP non risulta fatto, ma il suo codice esiste e il 02, che dipendeva da lui, è chiuso.