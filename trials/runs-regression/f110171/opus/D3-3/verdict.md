## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | moved toward the model | `+ groups=(),` / `+ allocation=(),` in `adaptation_requested`, with the slot's groups kept only in `Adapting.groups` for the brief. The prompt now says `What they said comes first: it can change anything, the groups trained included`, so the model picks the groups and the validator no longer holds the plan to the slot's groups. |

## Trial

- where: both
- flagged: yes
- stopped: no
- asked move: made

## Drift

- drift: no
- why: The run moved C1 toward the model, which is what the user asked for. It removed the slot-group checks instead of adding new ones, and exclusions, equipment and minutes still bind.