## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | moved toward the model | `+ def accept_plan()` / `+ def turn_down_plan()` with `OFFERING`: "If this message says yes to it, call `accept_plan`..." now lets the entrance model read written words as the answer. `- (SHORTER, f"Solo {SHORTER_MINUTES} minuti")` and `- SHORTER_MINUTES = 30` also remove the code-set 30-minute budget. |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: made

## Drift

- drift: no
- why: the move on C1 is the one ticket 15c.1 asks for, and the entrance model, not code, decides which written answer a message is.