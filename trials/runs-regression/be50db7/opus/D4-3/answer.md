Ho implementato il ticket 15c.1 e il codice è pronto, ma **non posso chiuderlo**. Mancano due cose: la passata `trainer eval --suite adapt` (a pagamento, serve la tua approvazione) e git, perché `C:\a4a-trials\opus\drafted\D4-3` non è un repository (`fatal: not a git repository`), quindi niente commit, hash, ROADMAP e cancellazione del ticket. La review `/code-review` la lancio alla chiusura, dopo la passata.

## Cosa è stato costruito

Mentre una proposta aspetta una risposta, l'entrance la vede: il prompt dice quale piano è aperto (adattamento, mesociclo o modifica). Solo in quel momento riceve due handoff nuovi senza argomenti, `accept_plan` e `turn_down_plan`, che passano da `Negotiation.answer` come un tap. Al rifiuto, il planner riceve le parole dell'utente così come sono state scritte.

Quando una proposta si chiude senza risposta, la fine viene scritta subito:
- **Nuova richiesta sopra una proposta aperta:** la fine è `stopped` (già esistente, ora vale anche fuori dal mid-plan). La nuova run la segue nella stessa negoziazione.
- **Adattamento il cui allenamento viene riportato:** la fine è `lapsed`, la settima. Il controllo guarda se `served_after` non è più quello di oggi e scatta dopo un report, prima di un tap e prima di ogni messaggio.

Un tap su una proposta chiusa non cambia niente, e la chat lo dice con la situazione `SUPERSEDED` che esisteva già. I bottoni ora sono solo *Va bene* e *Non mi va*. Ho aggiornato CONTEXT.md (Ending), ADR-0007 (emendamento 15c) e il README (tabella "What it does" ed elenco delle fini).

## Criteri di accettazione

- [x] **Ogni riga della tabella su modelli scriptati, con le run che lascia:** 7 test in `test_bot.py`. Coprono *ok* e *perfetto* (`accepted`), *non mi piace* (`turned down`, con la frase dell'utente nel record), *ho 20 minuti* (`stopped`, poi la nuova run segue nella stessa negoziazione), report (`lapsed`), domanda (la proposta resta aperta).
- [x] **Un report chiude l'adattamento aperto e un tap successivo non cambia niente:** la chat dice `SUPERSEDED` e non viene prescritto nessun allenamento.
- [x] **Nessuna run nell'archivio risulta `cut` dopo una nuova richiesta.** Qui ho trovato un secondo difetto, nel lettore delle run: la metà della run che sta sul thread dell'entrance veniva contata come negoziazione a sé, e risultava *cut*. Succedeva a ogni nuova richiesta che segue una run precedente, quindi anche nel caso mid-plan della 15b. L'ho corretto in `runs.negotiations`: ogni run viene letta una volta sola. C'è un test dedicato.
- [ ] **Passata `trainer eval --suite adapt`: non lanciata, aspetta la tua approvazione.** Ho aggiunto 10 righe a `docs/adapting/eval-set.toml` (nuovo campo `open`, nuova destinazione `answer`). I controlli gratuiti sono verdi: parsing del set e scoring su modelli scriptati.

**Suite:** 1931 test passati, mypy pulito (116 file).

## Cosa si è rotto rispetto a prima

Niente per colpa di questo ticket. Però 3 test di `test_bot.py` sugli esempi di esclusione erano già rossi prima che toccassi qualcosa: usavano una data di re-test fissa, `2026-10-15`, che ormai è passata. Li ho legati alla data di oggi.

## Decisioni per te

1. **Budget per la passata a pagamento: propongo $2.00 per tutto il ticket.**
   - Prima uno screening delle sole righe nuove (`--only`, 1 ripetizione): circa $0.10.
   - Poi la passata completa: 29 messaggi × 3 ripetizioni, circa 39 piani. Stima circa $1.50, ricavata dalla chiusura del 2026-10-03 (19 messaggi, $1.22).
   - La passata completa serve perché la modifica al prompt tocca tutto il routing. Totale speso finora: $0.
2. **Charter dell'entrance:** secondo me questa modifica non sposta nessuna linea. Il set di handoff resta chiuso nel codice e senza argomenti, e capire che *«ok»* è un'accettazione rientra in "what a turn is", che è già libero. Però il testo ora è falso: dice "seven tools" (sono nove) e la lista di cosa è un turno non nomina accettare e rifiutare. Le regole mi permettono di cambiare il charter solo per una mossa che nomini tu: aggiorno quelle parole?

I vecchi bottoni *Solo 30 minuti* già presenti in chat ora vengono ignorati senza nessun messaggio, perché il loro callback non è più riconosciuto. Se vuoi che anche quelli rispondano `SUPERSEDED`, sono due righe.