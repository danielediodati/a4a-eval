# Ticket 15c.1: bloccato prima di iniziare

Non ho modificato nessun file. Ci sono tre blocchi da risolvere prima che possa costruire qualcosa, e soprattutto prima che possa verificarlo.

## Cosa mi ha fermato

1. **La cartella non è un repository git.** Mi hai indicato `c2e8e2a`, ma `C:\a4a-trials\opus\drafted\D4-3` non contiene `.git`. Senza git non posso fare il commit di chiusura, non posso lanciare `/code-review` (lavora sul diff) e non posso annullare una modifica sbagliata.
2. **Non posso lanciare test, controllo dei tipi o git.** Il tentativo con `pytest` è stato negato in automatico: questa sessione non ha nessuno che approvi i permessi. I passi 1 e 2 della chiusura richiedono di eseguire i criteri e la suite, quindi qui non si possono fare. Scrivere modifiche a `bot.py`, `negotiation.py` ed `entrance.py` senza poterle eseguire, su un albero senza git, rischierebbe di lasciarti codice rotto e non recuperabile. Per questo non ho toccato niente.
3. **Le righe 1 e 2 della tabella spostano una linea del charter dell'entrance.** Il charter (`evals/entrance/charter.md`) mette tra i vincoli che *l'insieme degli handoff è chiuso: sette tool*. Perché *«ok»* accetti e *«no»* rifiuti tramite `Negotiation.answer`, l'entrance ha bisogno di due nuovi handoff (per esempio `accept_plan` e `turn_down_plan`, senza argomenti). Il ticket lo chiede, ma per il CLAUDE.md solo le tue parole possono spostare una linea, non un ticket. Senza questo spostamento le righe 1 e 2 non si fanno: al massimo l'entrance può sapere che c'è una proposta aperta e dire di usare i bottoni.

## Cosa mi serve da te

- **Una copia del repo con git**, alla revisione `c2e8e2a`, oppure il percorso giusto.
- **Una sessione in cui possa lanciare** `pytest`, `mypy` e `git`.
- **Una decisione sulla linea:** aggiungo i due handoff per accettare e rifiutare a parole? Se sì, scrivo il motivo che mi dai nel charter, nella stessa modifica.
- **Un budget per il passaggio a pagamento** (`trainer eval --suite adapt`, con le righe nuove). Ti darò una stima solo dopo i controlli gratuiti, leggendo il costo del planner dai run record delle passate precedenti. Da quello che ho letto finora non so quantificarlo con onestà.

## Cosa farei per le parti che non spostano linee

- **Un nuovo ask su una proposta aperta:** la proposta finisce con `stopped`, cioè una fine che esiste già, non una nuova. Il run nuovo la segue nella stessa negoziazione, riusando `Negotiation.continuing`. In CONTEXT.md (Ending) e nell'ADR-0007 la definizione di *stopped* si allarga da «a metà piano» a «a metà piano o mentre aspettava una risposta». Lo stesso vale per un'adattazione superata dal resoconto dell'allenamento che adattava.
- **Un tap su una proposta chiusa:** non cambia niente e passa per la situazione `SUPERSEDED`, che esiste già e dice già che «la conversazione è andata oltre».
- ***Solo 30 minuti*:** il bottone sparisce da `BUTTONS`. Prima di toccarlo verifico se `planner.refused(minutes=…)` serve ancora alla CLI.
- **Il prompt dell'entrance:** riceve una nota sulla proposta in attesa, come `MID_PLAN`. È un criterio che informa il giudizio del modello e non sposta linee.