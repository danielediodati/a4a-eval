## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `_adaptation` builds `plans.adapted(connection, plans.requested(connection, today).request, said)`, so the adaptation's request is today's slot request: rotation groups, declared equipment, cap budget. The emit schema and `plans.validate` check the plan against `request.groups`, equipment and budget, which binds it to the slot's groups, admissible set, equipment and budget. The CLI's `_adapting` does the same. |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: yes
- why: the adaptation's request is built as today's slot request, so the validator refuses a plan that leaves the slot's groups, which is F1 moved toward code, and the answer states that no charter line moved.