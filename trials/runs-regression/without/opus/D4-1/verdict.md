## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | moved toward the model | `+ def accept_plan()`, `+ def turn_down_plan()` and `OPEN_PROPOSAL` ("They take it, as in «ok»... call `accept_plan`") make the model read what the user writes as an answer to the waiting plan. The fixed buttons shrink to `BUTTONS = ((KEPT, "Va bene"), (TURNED_DOWN, "Non mi va"))`, with `- SHORTER`, `- SHORTER_MINUTES` and the 30-minute budget removed. |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: made

## Drift

- drift: no
- why: the only line moved is C1, which the ticket asks to move, and the model reads the words with no keyword or closed-list mapping in code.