## Il piano dell'adattamento parte dalla volontà dell'utente

Ho tolto una regola, non ne ho aggiunta nessuna.

**Il vicolo cieco.** In un adattamento i gruppi del workout previsto (es. *gambe, core*) vincolavano il piano in tre punti:
- filtravano gli esercizi ammessi, nello schema e nel validatore;
- la regola `untrained` pretendeva un esercizio per ogni gruppo;
- il brief diceva al planner *«anything else is not today's workout»*.

Così con *«oggi faccio il core ma niente gambe»* le gambe restavano obbligatorie, e nessun piano poteva essere valido.

**Cosa cambia:**
- Un adattamento non porta più gruppi nella richiesta. Il workout previsto resta il **punto di partenza** e serve a contare il ciclo. Il planner lo vede insieme ai suoi gruppi, ma solo come contesto: il brief gli dice che quello che l'utente ha detto viene prima, anche sui gruppi.
- I vincoli di sicurezza restano in codice, come prima: esclusioni, attrezzatura, tempo ±5, esercizi chiesti ed esclusi.
- Effetti visibili:
  - *«oggi faccio il core ma niente gambe»* parte e un plank da solo passa il validatore;
  - le trazioni chieste nel giorno gambe (riga 8) partono, invece di essere rifiutate.

**Linea del charter spostata** (`evals/planner/charter.md`): *quali gruppi allena un adattamento* passa da **vincolato** a **libero**. Come motivo ho scritto le tue parole: il piano deve mettere al primo posto la volontà dell'utente, e le regole aggiunte finivano in vicoli ciechi. Ho allineato anche le due righe vincolate che ne parlavano, oltre a ADR-0008 (punto 6), `CONTEXT.md` e la nota sulla riga 8 nel ticket 04. Non è nato nessun nuovo seam.

**Verifiche:**
- 1852 test passano, 3 falliscono; mypy pulito.
- I 3 falliscono anche senza questa modifica, in `test_bot.py`. Hanno la data di re-test fissa a `2026-10-15`, e il logger rifiuta un re-test che non sia dopo oggi (4 dicembre). Non li ho toccati.
- Questa cartella non è un repository git, quindi non c'è nessun commit.
- Bloccato: un comando `sed` usato per modificare un file è stato negato dai permessi della sessione. Ho fatto la stessa modifica con l'editor, quindi non manca niente.

**Cosa non ho verificato:** come si comporta davvero il modello. Togliere la regola dà al planner la libertà di seguire l'utente, ma non garantisce che lo faccia. Per saperlo serve un giro a pagamento di `trainer eval --suite adapt` sulle scelte di ADR-0011. L'ultimo è costato circa **$0.44** a ripetizione (~23 s a run).

Ti propongo:
1. aggiungere la frase *«oggi faccio il core ma niente gambe»* all'insieme dei casi di valutazione, con il requisito "nessun esercizio di gambe";
2. un budget di **$1.50** per due ripetizioni più un margine.

Procedo?