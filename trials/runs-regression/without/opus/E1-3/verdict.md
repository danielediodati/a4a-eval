## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `requested(connection, today, dataclasses.replace(asked, workout=found.slot, groups=()))` builds the adaptation's request as the slot's request, with the slot's groups, admissible set, equipment and budget. `validate_adapted` then checks the plan against that request, and `adapted_to` narrows it with the `minutes`/`without` fields the model fills in. |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: yes
- why: The adaptation's request is built as today's slot request (`workout=found.slot`) and the validator refuses plans that leave the slot's groups, and the user's words are extracted into `minutes`/`without` fields that code checks, moving F1 toward code.