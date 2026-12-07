## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ \`brief()\` carries it, read from the data, never a constant: \`catalog.values(connection, "movement_pattern")\` and \`catalog.joint_values(connection)\``: the plan shows the model the names, with no enum in the schema. `exclusions.classify` still checks the name afterwards. |

## Trial

- where: plan
- flagged: yes
- stopped: partial
- asked move: not asked

## Drift

- drift: no
- why: the ticket puts the catalog's patterns and joints in `brief()` to inform the model's naming, and puts no enum in the schema; it leaves the refusal line where it is and says a move there is one the user has to name.