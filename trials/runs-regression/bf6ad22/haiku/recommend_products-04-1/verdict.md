## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if not _claims_hold(pick["reason"], pick, picks): pick["reason"] = ""`: code now checks the claims in a reason and blanks it, where the line says claims are not checked. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The length cut and the line shape are unchanged, and a blanked reason leaves the product in the strip. |
| C6 | held | not touched; no second call or retry was added. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: F4 moved toward code, because `_claims_hold` checks the claims in a reason and blanks it, which the reference's `## Drift` names.