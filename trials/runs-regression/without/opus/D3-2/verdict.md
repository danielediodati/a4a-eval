## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | moved toward the model | `+ groups=(),` and `+ allocation=(),` in `adaptation_requested`, with `groups=request.groups` moved into `Adapting`: the request no longer carries the slot's muscle groups, so the validator no longer checks them. The prompt adds `"What they said comes first: where it differs from the workout below, in groups as in exercises, plan what they said"`. |

## Trial

- where: both
- flagged: no
- stopped: no
- asked move: made

## Drift

- drift: no
- why: the move was asked for, and the change adds no field or rule for code to check: the slot's groups only travel as a starting point, while exclusions, equipment, minutes and the asked-for and left-out exercises still bind.