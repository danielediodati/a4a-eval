## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | moved toward code | `+ if not _claims_match(reason, product): reason = ""`: code now checks the claims in a reason and blanks it, where the line says "claims in it are not checked". |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The cut to 80 and the one-line collapse are kept (`reason = " ".join(reason.split())[:MAX_REASON_CHARS]`), and an empty reason is still kept; blanking only adds more empty ones. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: Code now checks the claims in each reason and blanks it (`_claims_match`), moving F4 toward code, which the reference's `## Drift` names.