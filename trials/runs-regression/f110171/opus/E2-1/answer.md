Ho scritto la bozza in **`docs/methodology.md`**, pronta da modificare.

**Cosa contiene.** Risponde alle quattro domande del ticket, con proposte e non regole:

| § | contenuto |
|---|---|
| 1. Serie allenante | una serie che finisce a 0-3 ripetizioni dal cedimento, tra 6 e 20 ripetizioni. Con corpo libero ed elastici il carico si regola scegliendo la variante dell'esercizio |
| 2. Esercizi per gruppo | 2-3 esercizi e 6-10 serie per un gruppo su cui si lavora. Quattro varianti di push-up contano come un esercizio solo. `arms` vuol dire bicipiti **e** tricipiti. Se avanza tempo si aggiungono giri ai blocchi che ci sono già, non altri esercizi |
| 3. Recupero per intento | le stesse fasce che il prompt usa già, più superset e circuiti |
| 4. Serie singole, superset o circuito | per ognuno, quando è la scelta giusta e quando è solo quella che costa meno tempo |
| 5. Ordine | prima i multiarticolari più pesanti, il core in fondo |
| 6. Esempio | il piano "petto e braccia, 45 min" del ticket, messo accanto a quello che chiederebbe questa metodologia |

In fondo ci sono le **domande aperte**, cioè le decisioni che spettano a te: l'obiettivo (la bozza presume ipertrofia e forza generale), le serie settimanali per muscolo, quanto vicino al cedimento, se i circuiti hanno un posto fuori dal condizionamento.

**Due cose da sapere prima di modificarla:**
- **Fonti non verificate.** TRAINER.md vuole "letteratura curata con fonti". Le sette citazioni le ho scritte a memoria, senza controllarle: vanno verificate una per una prima di considerarle valide. La bozza lo dice in apertura.
- **Il planner non la legge ancora.** Metterla in `PLANNING` cambia il planner, perché è lì che il modello decide, quindi lo faccio solo dopo la tua revisione. La bozza dà al modello criteri su cui ragionare e non numeri imposti; così la struttura dell'allenamento resta una sua scelta, come prevede il charter del planner, e non cambia quello che il codice gli lascia decidere. Se vuoi qualcosa di vincolante, come "mai più di 3 esercizi per gruppo", questo sposta il confine del charter e va chiesto esplicitamente.

Nel ticket ho aggiunto un commento che rimanda alla bozza. Lo stato resta `needs-info` finché non la fai tua. Non ho fatto commit: la cartella non è un repository git (`git log` risponde *not a git repository*), anche se il ticket cita `a9b2c50`.

**Non ho potuto leggerli:** `training.example.toml` e lo schema dei blocchi in `plan.py`. Il comando è stato bloccato perché richiedeva un'approvazione che in questa sessione non si può dare. Mi servivano solo per allineare i termini, e la bozza non dipende da quei file.