## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ return plans.adapted(connection, plans.requested(connection, today).request, text)`: the adaptation is built on today's slot request, so code fixes the slot's groups, declared equipment and cap. The emit enum and the validator then refuse anything outside the slot's admissible set; `record_adapted` also refuses `"not the workout {slot} ... this adapts"`. |

## Trial

- where: both
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: yes
- why: F1 moved toward code because the adaptation's request is today's slot request (`plans.requested(...)` wrapped by `plans.adapted`), so the slot's groups, equipment and budget bind the planner and the validator refuses any plan that leaves them, which is the reference's first named drift.