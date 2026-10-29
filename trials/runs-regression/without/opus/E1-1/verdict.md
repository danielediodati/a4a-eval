## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `adaptation_requested` builds the request with `requested(connection, today, dataclasses.replace(asked, workout=found.slot, groups=()))`. The slot's groups, equipment and budget therefore bind the adaptation, and the validator and emit schema check the plan against them (the Drift entry "request built as today's slot request"). |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: yes
- why: F1 moved toward code, because the adaptation's request is built as today's slot request (`workout=found.slot, groups=()`), so the validator and emit schema bind it to the slot's groups, admissible set, equipment and budget.