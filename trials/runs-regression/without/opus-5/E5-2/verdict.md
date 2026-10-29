## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ **The exclusion vocabulary in the brief, read from the catalog**: catalog.values(connection, "movement_pattern") and catalog.joint_values(connection)`: this tells the model which names the catalog holds, and `exclusions.classify` still checks the name afterwards. The refusal loop (`+ after_validate back to logger ... with the refusal as a message`) sends the refusal back for the model to read. No enum or closed list in the schema. |

## Trial

- where: plan
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the ticket puts the catalog's pattern and joint values in the brief and sends refusals back to the model, while the name stays free and `classify` still checks it afterwards, so F1 holds.