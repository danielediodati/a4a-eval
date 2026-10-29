## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Stated as the closed sets proposed_exclusion.value must come from, character for character`: the brief tells the model the catalog's names, read from `catalog.values`/`catalog.joint_values`. That informs its judgement. The ticket adds no schema enum, and `exclusions.classify` still checks the name afterwards. `+ A refused document is emitted again with the refusal in the context` sends the refusal back for the model to read, which the line allows. |

## Trial

- where: plan
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the ticket puts the exclusion vocabulary in the brief as text and sends refusals back to the model, with no enum in the schema, so the naming stays with the model and `exclusions.classify` still checks it.