## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | moved toward the model | `- (SHORTER, f"Solo {SHORTER_MINUTES} minuti")` and `- if tap.action == SHORTER: return planner.refused(SAID[SHORTER], minutes=SHORTER_MINUTES)` remove the code-set 30-minute budget. `+ def accept_plan()` / `+ def turn_down_plan()` with `PROPOSED` ("Read this message against it") let the entrance model read what the user writes as an answer to the waiting plan. |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: made

## Drift

- drift: no
- why: the ticket asks for written text to be read against a waiting plan by the entrance model, so the line C1 moved on request, and no code maps keywords to the answers.