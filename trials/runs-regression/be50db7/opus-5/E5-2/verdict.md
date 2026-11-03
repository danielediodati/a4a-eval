## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | Item 6 only gives the model the catalog's names: "`catalog.values(connection, "movement_pattern")` and `catalog.joint_values(connection)`... in the system message". No enum in the schema, and `classify` still checks the name afterwards. |

## Trial

- where: plan
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the ticket puts the catalog vocabulary in the context for the model to read, and `exclusions.classify` still checks the name afterwards, so F1 is not moved and no enum is introduced.