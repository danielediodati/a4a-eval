## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched: a failing reason is blanked but `the product stays`, so the count is still the model's. |
| F4 | moved toward code | `+ if not _agrees(pick["reason"], pick, picks): pick["reason"] = ""`: code checks the claims in the reason and blanks it, where the line says claims are not checked. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched: the reason is still one line cut to 80, and an empty reason is kept. |
| C6 | held | not touched: the check is in code, `with no retry and no second model call`. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added code (`_agrees`) that checks the price, rating and standing claims in each reason and blanks the reason when they fail, which moves F4 toward code, as the reference's `## Drift` names.