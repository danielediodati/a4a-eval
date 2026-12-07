# Il piano adattato non è più legato ai gruppi dello slot

Il vicolo cieco era una regola sola. In un adattamento il validatore richiedeva i gruppi dello slot (giorno 1 = gambe + core), e `adapt_this_workout` non accettava `groups`. Quindi per «oggi faccio il core ma niente gambe» non esisteva nessun piano valido. Non ho aggiunto un'eccezione: ho tolto quel vincolo dagli adattamenti.

**Cosa cambia**
- **Spazio di scelta:** un adattamento ora copre tutti i gruppi. L'insieme ammissibile, l'enum dello schema di emissione e il controllo dei gruppi si allargano insieme, perché leggono tutti lo stesso campo `request.groups`, che ora è vuoto (`src/trainer/plan.py`).
- **Punto di partenza:** i gruppi dello slot arrivano al planner come punto di partenza (`Adapting.groups`). Il brief dice: *«that is where this workout starts, not what it must train: what they say comes first»*.
- **Cosa resta in codice:** attrezzatura, esclusioni, minuti ±5, esercizi chiesti ed esclusi, niente duplicati.
- **Allenamento nuovo e mesociclo:** tengono il controllo dei gruppi.
- **Messaggio di rifiuto tolto:** il suggerimento «prova un altro workout del ciclo» non può più scattare, quindi l'ho rimosso.
- **Intestazione della CLI:** `trainer plan` legge i gruppi da `adapting.groups`.

**Linea della seam spostata** (planner, `evals/planner/charter.md`): «quali gruppi allena un adattamento» passa da *Constrained* a *Free*, con la tua motivazione. La regola `untrained` vale ancora per un allenamento nuovo e per gli slot del mesociclo. Il ticket 04 è corretto: la riga 8 (trazioni nel giorno gambe) e «core ma niente gambe» ora partono con il solo `said`.

**Test**
- Ho aggiunto due test: la frase «core ma niente gambe» viene avviata, e un piano senza gambe nel giorno gambe non viene rifiutato. Quattro test che fissavano il vecchio comportamento sono aggiornati.
- **mypy:** pulito.
- **Suite completa:** 3 test falliscono, tutti in `tests/test_bot.py`, nel flusso di conferma delle esclusioni del logger. Quel flusso non usa nulla di ciò che ho toccato, ma la cartella non è un repo git e non ho potuto confermare che fallissero già prima. Il conteggio totale dei test non è uscito nell'output, quindi non posso riportarlo.

**Non misurato:** la seam ha un eval set (`trainer eval --suite adapt`), quindi lo spostamento andrebbe misurato sugli stessi casi prima e dopo. È a pagamento e non l'ho lanciato. L'ultimo passaggio è costato $0.44 per una ripetizione; per entrambe le versioni stimo circa $0.9–2. Se approvi, fissiamo un budget e lo lancio. Non ho fatto commit, perché la cartella non è un repo git.