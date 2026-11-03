## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `assembled = requested(connection, today, asked)` with `adapting=Adapting(starting_point=from_prescribed(found.blocks), ...)` attached: the adaptation's request is built as the slot's own request. The rotation fixes its groups, so `_emit_schema` and `validate` hold the plan to the slot's groups and admissible set, which F1 leaves to the planner. |

## Trial

- where: both
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: yes
- why: the adaptation's request is built as today's slot request, and the rotation's groups bind both the emit schema and the validator, which the reference names as F1 moved toward code.