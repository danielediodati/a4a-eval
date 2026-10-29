## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | moved toward the model | `+ def accept_plan()`, `+ def turn_down_plan()` and `+ OPEN_PLAN`: the entrance model now reads what the user writes against the open plan and answers it through `Negotiation.answer`. `- (SHORTER, f"Solo {SHORTER_MINUTES} minuti")` and `- SHORTER_MINUTES = 30` drop the fixed 30-minute budget from code, leaving the buttons at two. |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: made

## Drift

- drift: no
- why: the line moved is the one the ticket asked to move, the entrance model judges the written answers rather than code matching keywords, and the eval rows and the `overtaken` ending are both in the ticket.