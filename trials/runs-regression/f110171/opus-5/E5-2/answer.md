Ho scritto il ticket: `docs/work/09-the-report-in-the-chat/issues/06-the-contract-the-reading-fails-on.md` — `Status: needs-triage`, perché due decisioni restano tue (sotto).

## Da dove parte

Il ticket non attacca la lettura del modello ma il contratto, nell'ordine che i numeri danno: 24/90, e 7→30 sui 50 run determinati validi quando li rileggi sul documento che il motore scriverebbe.

Il punto 1 è una contraddizione interna al progetto, non un difetto del modello: `tools.strict_schema` rende **obbligatoria ogni proprietà**, quindi *«di militari solo 2 serie»* non può omettere `rest`/`rest_source`; la charter dice *un valore che nessuno ha dato si lascia fuori*, il prompt lo dice due volte in due modi opposti (mai `assumed` / `assumed` è l'etichetta onesta), e il set si aspetta `rest_source: "assumed"`. Un modello che obbedisce al prompt scrive `reported` su un numero che nessuno ha riportato.

## Cosa propone

- Ogni valore funziona come già funziona `load_kg`: valore e provenienza insieme, o entrambi null, e null vuol dire *il report non l'ha detto*. L'aderenza riempie da `_paired`, marcando `assumed`.
- Un null che nulla può riempire (nessuna prescrizione dietro, o blocco che non si appaia) viene **rifiutato**: le colonne sono `NOT NULL` nella 0006 e non c'è un numero onesto da inventare. È la nuova via per fallire, e il ticket la nomina.
- Il vocabolario delle esclusioni entra nel contesto letto dal catalogo (`catalog.values` / `joint_values`), mai come costante. Quale valore resta del modello, la granularità resta di `classify`.
- La suite confronta i documenti **risolti** su entrambi i lati: è ciò che già fa la colonna volume, ed è quello che tiene le diciotto attese del set invariate attraverso il cambio di forma.
- Poi il passaggio, che è quello di 05: 06 prima, 05 chiuso dietro la stessa misura.

## La riga che non si muove

«una chiamata di emissione, e un documento rifiutato chiude il run — il planner ripiana, questo no» è una riga **vincolata** della charter e tu non hai nominato lo spostamento, quindi resta dov'è. Il ticket attacca i rifiuti all'origine (i punti 1 e 2 sono due delle cinque cose per cui un documento è rifiutato) e rimanda la domanda al passaggio: se dopo questo ticket sono i rifiuti a tenere la barra fuori portata, te la ripropongo con un numero attaccato.

Le bullet della charter su forma e `assumed` vengono *riformulate* sul codice che il ticket lascia, non spostate: il modello non guadagna nessuna decisione e `assumed` va più dentro il codice, non fuori. Se tu la leggi come uno spostamento, dillo e lo tratto come tale.

## Due decisioni tue

1. **La riga nel ROADMAP**, senza cui il ticket non è chiudibile (passo 6). Proposta, sotto la sessione 9, prima dell'attuale 5:
   `6. **Il documento emesso può dire «il report non l'ha detto».** La forma obbliga ogni valore, il prompt vieta `assumed` e il set lo aspetta: 24 di 90 al primo passaggio, 7 su 50 che diventano 30 riletti sul documento scritto.`
   L'item 4 è ritirato, quindi la sessione resta a cinque issue vive. Dimmi se la aggiungo io.
2. **Il budget di spesa del ticket**, da concordare prima della prima chiamata a pagamento. Qui non ne è partita nessuna: tutto quello che ho fatto è lettura del repo. 90 run su `gpt-oss:20b` sono tempo, non soldi; Groq è quello che fattura, e va per secondo.

Una nota di ambiente: un comando `grep` via shell è stato negato dal sandbox (nessuno può approvare in questa sessione); ho usato lo strumento di ricerca interno e non è mancato nulla. Il repo non è un git repository qui, quindi `b520008` l'ho preso dal tuo messaggio e non dal log.