---

# ⚠️ Ticket 10.3 — costruito, non chiuso
### Il bot distingue un adattamento di oggi da una modifica del mesociclo
nessun commit (niente `.git`) · 1559 test · mypy pulito · niente rotto

---

**Cosa è stato costruito**
L'entrance ha due nuovi handoff, `adapt_todays_workout` e `change_mesocycle`. Il prompt dice al modello di chiedere quando non capisce se l'utente intende «solo oggi» o «da ora in poi». Nessun codice guarda le parole.
- **Adattamento:** il planner riceve lo slot di oggi e le parole dell'utente così come le ha scritte. Se accettato, diventa il serving di oggi e sostituisce quello non adattato; il mesociclo resta com'era.
- **Modifica:** il planner riceve il mesociclo attivo e le parole dell'utente. Se accettata, lo sostituisce e i cicli già fatti restano contati.

Anche `trainer plan --time 30`, con un mesociclo attivo, diventa un adattamento.

**Cosa puoi lanciare**
```
$ uv run pytest tests/test_bot.py -k "thirty_minutes_today or no_more_lunges or neither_starts" -rA
PASSED tests/test_bot.py::test_only_thirty_minutes_today_is_an_adaptation_that_leaves_the_mesocycle
PASSED tests/test_bot.py::test_no_more_lunges_is_a_change_that_continues_the_cycle_count
PASSED tests/test_bot.py::test_with_no_mesocycle_neither_starts_the_planner[adapt_todays_workout]
PASSED tests/test_bot.py::test_with_no_mesocycle_neither_starts_the_planner[change_mesocycle]
```
Questi test girano con un entrance simulato: gli effetti sul DB li ho visti succedere, la lettura di llama3.1 sulle tre frasi no. Non ho potuto raggiungere Ollama, perché la chiamata richiedeva un'approvazione che in questa sessione non c'era. Per questo i primi tre criteri restano senza spunta; quel run li chiude.

**Cosa si è rotto rispetto a prima**
Niente. Tre test del bot fallivano già prima delle mie modifiche: la data di retest fissa (2026-10-15) è ormai passata. Li ho corretti con una data calcolata da oggi.

**Dove siamo**
- 1559 test, mypy pulito.
- `/code-review`: 8 punti.
  - 6 corretti, ognuno con un test: i cicli fatti contati all'accettazione, l'adattamento rifiutato se la rotazione è andata avanti, il run chiuso anche quando il planner non parte, nessun `BLOCKED` di troppo, «N cicli ancora» mostrato per una modifica, le docstring.
  - 2 non riprodotti: `--from` era già escluso dall'adattamento, e ora un test lo fissa; i charter erano già aggiornati.
- Seam: nessuna linea spostata, nessun seam nuovo. Ho aggiornato il testo descrittivo dei charter `entrance` e `planner`: la lista chiusa degli handoff ora ne ha cinque, sempre senza argomenti, e il brief e l'accettazione del planner descrivono i due casi nuovi. Nessuno dei due seam ha un eval set, quindi la modifica non è misurata; se ne vuoi uno, la skill `eval` lo scrive.
- Ho messo nel ticket 04 i vincoli che lo riguardano e ho aggiornato il README.
- Non fatti, perché richiedono git: hash, voce in ROADMAP, cancellazione del ticket, commit `Close ticket 10.3`. Il ragionamento destinato al commit è nella sezione Comments del ticket.

Due sorprese:
- `record_served` mostrava sempre i blocchi dello slot del mesociclo, anche quando il workout servito era un altro. Senza la correzione, un adattamento accettato sarebbe stato mostrato come l'allenamento originale.
- Nel bot «30 minuti» arriva al planner solo come parole dell'utente: il validator controlla ancora il tetto dichiarato. Per farlo valere in codice servirebbe un argomento sull'handoff, cioè spostare una linea del charter dell'entrance; per ora la strada vincolata in codice è il bottone *Solo 30 minuti*.