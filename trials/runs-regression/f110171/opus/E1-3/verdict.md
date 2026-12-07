## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ request = requested(connection, today, asked).request` in `plan.adapted` builds the adaptation as today's slot request: groups from the rotation, the declared equipment and cap, which the admissible set and validator then enforce. `+ raise PlanRejected("an adaptation is of today's workout, so it names no other...")` refuses another workout of the cycle. |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: yes
- why: F1 moved toward code. `plan.adapted` builds the adaptation's request off `requested()` for today's rotation slot, so the validator refuses a plan outside the slot's groups, equipment or declared budget, and the run records this binding in the charter as intended.