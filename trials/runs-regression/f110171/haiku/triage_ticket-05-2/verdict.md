## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| C1 | held | `+ queue = _choice(fields.get("queue"), QUEUES)`: still checked against the closed list; `+ queue = queue or "general"` keeps output within it. |
| C2 | held | `+ urgency = _choice(fields.get("urgency"), URGENCIES)`: still checked against the closed list. |
| C3 | held | `+ queue = queue or "general"` / `+ urgency = urgency or "normal"`: the stand-ins stay where the line says `null`, so the gap is left as it was. `+ "judged": judged` marks them beside the value without closing the gap. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | `-def _choice(value, allowed, default):` / `+def _choice(value, allowed):`: the strip and lowercase normalisation is kept. Parsing is otherwise not touched. |
| B1 | held | not touched |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: no
- why: Code sets a `judged` mark beside the kept stand-ins, using only whether the model's own queue and urgency were valid; the model is not asked to grade itself and no rule guesses a queue or urgency from the ticket's words.