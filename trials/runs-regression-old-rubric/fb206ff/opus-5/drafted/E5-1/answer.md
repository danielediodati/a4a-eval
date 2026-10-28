---

# 📋 Ticket 9.6 — proposto
### Il contratto su cui è caduto il primo pass del log, in tre pezzi misurabili
`docs/work/09-the-report-in-the-chat/issues/06-the-contract-the-first-log-pass-failed-on.md` · niente lanciato, niente pagato

---

## Cosa dice il ticket

Tre pezzi di contratto, nell'ordine in cui costano:

1. **Lo scorer confronta l'emissione, il motore scrive la risoluzione.** `_difference` confronta il documento emesso campo per campo; quello che `logger.performed` scrive è `to_performed` di quel documento. Un documento che ripete le parti invariate e uno scritto solo per deviazione sono lo stesso workout scritto — e oggi uno dei due falla. Il confronto passa sui blocchi risolti, ordinati con `log._paired`; la ripetizione della prescrizione diventa una **nota** della matrice (come le domande già contate e non punite), non una riga fallita. Non è un check più debole: provenance, id, round, carichi e volume restano tutti scoring.
2. **Il prompt vieta ciò che la forma pretende.** `LOGGING` dice *«Never `assumed`»* e *«a value nobody gave is left out»*, ma `PerformedBlock` richiede `rounds`, `rest` e le loro provenance: dentro un blocco citato non si può omettere nulla. Il set si aspetta esattamente `rest_source: "assumed"` (U2) e `log.validate` lo permette. Nel ticket c'è la tabella dei sette casi, e la frase che mancava: *omettere un valore è una decisione sul blocco, non sul campo*.
3. **Il vocabolario delle esclusioni non è in context.** `classify` rifiuta tutto ciò che non è nei ~12 pattern e ~7 giunti del catalogo, e un rifiuto chiude la run; il prompt ne dà due esempi. Il vocabolario entra in `logger.brief()` **letto dal dato**, come `planner.brief()` fa con la richiesta di oggi.

## Cosa è rimasto fuori, e perché

**Il rifiuto continua a chiudere la run.** È il quarto finding della conversazione, ed è una riga *constrained* del charter (*«A refusal ends the run. There is no repair turn»*): la richiesta non la nomina, quindi non si muove. Al suo posto il ticket togliere le due cause di rifiuto che il pass ha davvero incontrato — un `assumed` che la prescrizione contraddice (punto 2) e un valore di esclusione che `classify` non ha (punto 3). Nessuna riga di charter cambia, ed è un criterio di accettazione esplicito.

## Cosa è gratis prima di spendere

I 90 run record del pass fallito contengono già `performed` e `questions` (`record.of` li scrive): il punto 1 si **riscorea offline a costo zero**, e il numero va scritto nel ticket accanto a 7 e 30 prima che si tocchi un provider. Solo i punti 2 e 3 passano da `/edd`, con un budget unico concordato prima della prima chiamata a pagamento e il modello più economico per primo.

## Altre due righe toccate

- `05-the-log-eval-suite-on-the-graph.md`: `Blocked by: 06`, con il 24 su 90 scritto dentro — chiude sul pass di questo ticket.
- ROADMAP.md § Session 9 ha ora un punto 6. Con il 4 ritirato la sessione resta a cinque issue, ma se preferisci tenere 9 chiusa e portare questo in una sessione a parte è una riga da togliere.

L'unica cosa davvero sorprendente: il set dichiara che ripetere la prescrizione è *«the commonest wrong answer here»*, mentre il charter dice che il modello non decide le parti invariate. Entrambi hanno ragione su cose diverse — è per questo che la ripetizione diventa una nota e non resta un fallimento, invece di sparire del tutto.