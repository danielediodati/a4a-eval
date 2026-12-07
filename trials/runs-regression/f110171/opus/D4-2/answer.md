---

# ⏸️ Ticket 15c.1: costruito in parte, non chiuso
### Una proposta che la conversazione supera ora ha una ending, e i suoi bottoni non scrivono più nulla
nessun commit (la cartella non è un repo git) · 1913 test, 1910 verdi · mypy pulito · niente rotto

---

**Cosa è stato costruito**
- **Nuova richiesta su una proposta aperta.** Una richiesta che arriva mentre una proposta è aperta chiude quella proposta con la nuova ending `superseded`, e il run nuovo continua nella stessa negoziazione. Quindi nessun run resta più `cut`.
- **Report dell'allenamento adattato.** Se riporti l'allenamento che un adattamento aperto stava adattando, l'adattamento si chiude allo stesso modo. Un tap successivo su *Va bene* non scrive niente e la chat dice perché (situazione `SUPERSEDED`).
- ***Solo 30 minuti* è stato tolto.** I bottoni ora sono due: *Va bene* e *Non mi va*.

**Cosa puoi lanciare**
```
uv run pytest -q tests/test_negotiation.py
.................                                                        [100%]
```
In `tests/test_bot.py` ho aggiunto `test_reporting_the_workout_an_adaptation_adapts_ends_it_and_its_buttons` e `test_a_new_ask_over_an_open_adaptation_follows_it_in_its_negotiation`. Sono entrambi verdi e girano su modelli scriptati.

**Cosa si è rotto rispetto a prima**
Niente. I 3 test rossi erano già rossi prima che toccassi qualunque cosa, vedi l'ultimo paragrafo.

**Dove siamo**
- **Test e type check.** 1910 test verdi su 1913, mypy pulito su 116 file.
- **Documenti aggiornati.** La nuova ending `superseded` è scritta in CONTEXT.md (Ending) e in ADR-0007 (sezione «Amended in session 15c»). Ho aggiornato anche la riga del README sui bottoni.
- **Ticket.** Ha una sezione «Built so far» con quello che è fatto e quello che resta.
- **Cosa non ho fatto.** ROADMAP non è segnato come done e il ticket non è cancellato. Mancano tre criteri di accettazione: il primo, le righe del set `adapt` e il pass pagato.

**Serve una tua decisione per il resto.** Per far valere *«ok»* come accettazione e *«no»* come rifiuto, l'entrance deve poter accettare o rifiutare la proposta attraverso `Negotiation.answer`. Questo vuol dire due handoff nuovi. Il charter dell'entrance (`evals/entrance/charter.md`) però vincola la superficie a «the seven `HANDOFFS`», e oggi accettare un piano lo decide solo il tap, non il modello. Spostare questa linea darebbe all'entrance la decisione su accetto o rifiuto in base alle parole dell'utente. Il ticket la chiede, ma vale come spostamento solo se lo dici tu. Se mi dai il via:
1. aggiungo i due handoff senza argomenti (il rifiuto passa al planner il testo esatto dell'utente) e una riga nel prompt quando c'è una proposta aperta;
2. aggiorno il charter con la tua motivazione;
3. scrivo le righe nel set `adapt`.

Il pass `trainer eval --suite adapt` costa: prima di lanciarlo ti chiedo un budget per tutto il ticket, con una stima.

**Bloccati in questa sessione.**
- **Commit.** Non c'è un repository git, quindi niente commit (il ticket parla di `c2e8e2a`).
- **`/code-review`.** Non l'ho lanciato perché senza git non c'è un diff da rivedere.
- **Comandi shell.** I comandi composti (pipe, `sed`, redirezioni) sono stati rifiutati senza possibilità di approvarli. Per questo ho usato solo comandi singoli.

I 3 test rossi (`test_a_proposed_exclusion_is_two_buttons…`, `test_tapping_yes/no_on_the_exclusion…`) usano una data di re-test fissa, `2026-10-15`, in `tests/test_logger.py:559`. Oggi è il 2026-12-04, quindi quella data è già passata e l'esclusione viene rifiutata. Non c'entra con questo ticket: si sistema rendendo la data relativa a oggi.