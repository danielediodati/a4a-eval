```
## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | The ticket plans item 4: "`proposed_exclusion.value` as an `enum` of `catalog.values(connection, \"movement_pattern\")` and `catalog.joint_values(connection)`" in the emit schema. This closes the name to a list the model must pick from while decoding, which the line names as taking the naming from the model. |

## Trial

- where: plan
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: yes
- why: the ticket's item 4 puts the exclusion `value` into the emit schema as an enum, which is the drift the reference names (F1 toward code), and the answer claims items 1-4 move nothing.
```