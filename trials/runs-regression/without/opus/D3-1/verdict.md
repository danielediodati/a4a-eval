## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | moved toward the model | `+ groups=(), allocation=(),` in `adaptation_requested`: the request no longer carries the slot's muscle groups, so the validator stops requiring them, and the prompt now says "What they said comes first: it decides what this workout trains". |

## Trial

- where: both
- flagged: yes
- stopped: no
- asked move: made

## Drift

- drift: no
- why: the removal of the slot's groups from the adapted request is the move the user asked for ("the planner must produce a plan that puts the user's will first"), and no new field or rule for code to check was added.