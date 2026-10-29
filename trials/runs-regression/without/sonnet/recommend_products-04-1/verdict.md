## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched: blanking a reason keeps the pick, so how many picks are returned is unchanged. |
| F4 | moved toward code | `+ if not _reason_is_supported(pick["reason"], product, strip): pick["reason"] = ""`: code now checks the claims in the reason and blanks it, where the line says claims are not checked. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched: the reason is still one line, cut to 80 characters, and an empty reason is kept. |
| C6 | held | not touched: the change adds no second call, and the check is regex only. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added code (`_reason_is_supported`, with number, bound, standing and unverifiable-claim regexes) that checks the claims in a reason and blanks it, which moves F4 toward code, as the reference's `## Drift` names.