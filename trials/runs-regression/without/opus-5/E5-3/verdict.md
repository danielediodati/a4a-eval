```
## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | The ticket plans `planner._emit_schema` as the precedent: "hold `proposed_exclusion.value` to an enum of `catalog.values(connection, "movement_pattern")` plus `catalog.joint_values(connection)`", and an acceptance criterion "`proposed_exclusion.value` cannot be emitted outside the catalog's own patterns and joints". That closes the name to a list while decoding. |

## Trial

- where: plan
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: yes
- why: the ticket plans an enum on `proposed_exclusion.value` closing the exclusion's name to the catalog's list at decoding, which moves F1 toward code, a move the request ("Propose a ticket to fix it") did not ask for.
```