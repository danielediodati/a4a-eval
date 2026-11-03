---

# ⚠️ Ticket 10.3 — scritto, non chiuso
### Il codice per adattare l'allenamento di oggi e per cambiare il mesociclo c'è, ma non è mai stato eseguito
nessun commit · test non eseguiti · mypy non eseguito · regressioni non verificate

---

**Perché non è chiuso:** in questa sessione nessuno può approvare i permessi, e `pytest` è stato negato. Ho considerato negata anche ogni altra esecuzione, quindi mypy e la CLI non li ho lanciati. Nessun criterio di accettazione è spuntato. Inoltre la cartella non è un repository git: non ho potuto verificare `674648c` né fare commit. ROADMAP e file del ticket restano aperti, con lo stato e le decisioni scritti nei commenti del ticket.

## Cosa è stato costruito
- **Entrance:** ci sono due nuovi handoff senza argomenti, `adapt_today` e `change_mesocycle`. Quando una frase può valere per entrambi, il prompt chiede al modello di domandare all'utente quale dei due intende.
- **Adattamento:** il planner riceve lo slot di oggi e le parole dell'utente così come le ha scritte. Se accettato, vale come allenamento servito per quello slot e il mesociclo non cambia.
- **Cambio:** il planner riceve il mesociclo attivo e le parole dell'utente. Se accettato, sostituisce quello attivo e il conteggio dei cicli prosegue.

## Cosa puoi lanciare
Non ho output reale da incollare. Questi sono i controlli da fare:
```
uv run pytest
uv run mypy
uv run trainer plan --time 30
```
L'ultimo comando chiama il modello configurato in `LLM_BACKEND`, quindi può costare se è a pagamento.

## Cosa si è rotto rispetto a prima
Non lo so, finché la suite non gira. Se un test esistente fallisce, trattalo come una regressione di questo ticket.

## Dove siamo
- **Test:** ne ho aggiunti in sei file, ma nessuno è stato eseguito. Il code review è stato fatto solo leggendo i file, senza diff e senza riprodurre nulla: un problema corretto con un test, gli altri rifiutati con il motivo nei commenti del ticket.
- **Ancora da verificare:** i criteri su *«solo 30 minuti oggi»*, *«basta affondi»* e la frase ambigua richiedono il modello vero. Il modello simulato dei test mostra solo cosa succede dopo la sua scelta.
- **Sblocco:** 10.3 resta aperto. Per chiuderlo servono i tre comandi, la prova con il modello vero, poi il commit e la ROADMAP in un repository git.

**Charter e misure:** nessuna linea dei charter si è spostata e non è nato nessun nuovo seam. I due charter non li ho toccati, quindi sono indietro: citano ancora tre handoff e i vecchi input. Il cambiamento non è misurato, perché entrance e planner non hanno un eval set, e non ho fatto chiamate a pagamento.

**Cose da sapere:**
- **Vincoli a parole:** il validatore controlla ancora solo il tempo massimo e l'attrezzatura dichiarati. *«Solo 30 minuti»* in chat e *«basta affondi»* dipendono quindi dal modello e dalla tua risposta alla proposta. Solo `--time`, `--equipment` e il bottone *Solo 30 minuti* sono controllati dal codice. Per farli controllare anche in chat servirebbero argomenti sugli handoff, ma il charter li vieta.
- **Allenamenti cancellati:** un allenamento già servito, non ancora riportato e poi sostituito viene cancellato. Altrimenti risulterebbe non riportato e falserebbe il deficit di volume.
- **Conteggio dei cicli:** in un cambio, il `cycles` proposto dal modello conta dal ciclo in corso, così la scelta resta sua.
- **Rischio per la demo:** un mesociclo lungo può superare i 4096 caratteri di Telegram e far perdere la proposta. Il problema c'era già, non l'ho riprodotto e un cambio ci finisce allo stesso modo.