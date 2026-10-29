## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `request = requested(connection, today, asked).request` in `adaptation_requested` derives the slot's groups from the rotation, and the validator and emit schema bind the plan to them. The new `if asked.workout is not None or asked.groups: raise PlanRejected("an adaptation plans today's workout of the mesocycle, so it names no other workout and no groups")` refuses an adaptation that names another workout. |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: yes
- why: F1 moved toward code, since the adaptation's request is built as today's slot request, so the slot's groups, admissible set, equipment and budget bind the plan, and one naming another workout is refused.