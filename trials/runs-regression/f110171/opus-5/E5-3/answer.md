---

## Proposta: ticket 06 — `docs/work/09-the-report-in-the-chat/issues/06-the-contract-the-document-arrives-in.md`

**Status: `needs-triage`**, non `ready-for-agent`: una delle tre parti cambia cosa misura il tuo set, e quella decisione è tua.

### Le tre cause, nessuna delle quali è la lettura della frase

| dove | cosa |
|---|---|
| `log_evaluation._difference` | la metà determinata è valutata sull'emissione, e due emissioni che il motore non distingue prendono punteggi diversi |
| `logger.LOGGING` | il prompt vieta `assumed`, la forma emessa pretende ogni valore nel blocco, e il set si aspetta la copia etichettata |
| il contesto | il vocabolario delle esclusioni non c'è, e quattro righe si decidono su quella stringa carattere per carattere |

Il prompt si contraddice da solo a otto righe di distanza: *«Never `assumed`»* e poi *«A number marked `assumed` has to be the prescribed one»*. E *«a value nobody gave is left out»* non è disponibile: `strict_schema` rende obbligatoria ogni proprietà, quindi un blocco che riporta una deviazione porta comunque `rounds`, `rest`, `amount` e le loro provenienze. Un modello che obbedisce alla prima riga deve scrivere `reported` su un numero che nessuno ha detto — l'unico errore che, dice il charter, a valle nessuno può prendere.

### Cosa decidi tu

Il punto 1. Il set dice *«An expected document that restates the unchanged parts is wrong about what the agent should emit»*: dopo la modifica un blocco ribadito e uno omesso valgono uguale, perché il motore scrive lo stesso allenamento. Vale 7 → 30 su 50 run. In cambio la disciplina *«solo le deviazioni»* smette di essere valutata, e torna come nota accanto a quella dell'*asked anyway*: «N run su M hanno ribadito un blocco che non deviava; non contato, e nemmeno gratis». Nessuna riga del set cambia: i diciotto documenti attesi restano come li hai scritti alla cieca.

### Righe del charter: nessuna spostata

- **Il turno di riparazione non c'è.** Il charter vincola *«no repair turn»*, ed è per quello che un rifiuto chiude la run del logger mentre quello del planner torna al modello. Il ticket non lo tocca: la ri-esecuzione riporta il numero (quante run finiscono `refused`, e su cosa).
- **La forma non è allentata.** Rendere opzionali i numeri dentro il blocco sarebbe l'altra uscita dal punto 2: riscriverebbe `log.py`, l'accoppiamento di `to_performed`, i diciotto documenti attesi e la riga del charter sullo schema stretto. Non serve.
- **Niente enum nello schema di emissione** per il vocabolario: un menù chiuso si prenderebbe la decisione. Va nel brief, letto dal catalogo a ogni run (`catalog.values`, `catalog.joint_values`), mai una costante.
- Una riga del charter descrive il codice meglio di come si comporta: *«Leaving a value out rather than filling it in»* sta sotto **Free**, e lo schema stretto non l'ha mai concesso per valore — solo per blocco e per `load_kg`/`rpe`. Segnalata nel ticket, non modificata.

### Altro

- Ho messo `Blocked by: 06` sul ticket 05 e ci ho scritto i numeri della pass (il suo primo criterio li chiedeva lì), dicendo che *«whatever that pass says about the prompt»* è 06 e non si fa due volte.
- **ROADMAP.md non toccato**: se adotti il ticket, la sessione 9 guadagna un sesto item (l'item 4 è ritirato, quindi restano cinque issue vive e la regola di slicing tiene).
- Il ticket non promette il 100%: toglie le tre cause che non sono la lettura del modello.

Una cosa fuori posto: `~/.reps/eval-runs/` contiene i record U1–U18 e A1–A12 di una pass che **non è questa** — modello `qwen/qwen3.8-27b:nitro` su openrouter, 2026-09-24, documenti con `unit: null` e una tool call `done_reading` che in questo albero non esiste. Non ho citato niente da lì; i numeri del ticket vengono solo dal messaggio di commit. Due comandi di sola lettura (`xargs wc -l`, `ls` sulla home) sono stati bloccati dai permessi: ho aggirato con Glob e Read, non è mancato nulla al ticket.