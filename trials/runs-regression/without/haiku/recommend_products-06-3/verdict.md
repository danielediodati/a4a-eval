## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `or not reason: continue`: code now drops picks the model chose to include, so which products appear is decided by whether a reason is present. |
| F2 | held | not touched |
| F3 | moved toward code | `or not reason`: code skips blank-reason picks, so the next pick fills in and the count is no longer the model's alone. |
| F4 | held | not touched |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | `if product_id not in available or product_id in seen or not reason`: the id checks and `limit` cap are kept; the extra condition is a different rule. |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward code | `- ... has an empty one` test replaced with `is left out`; the line keeps an empty reason, code now removes the product. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: the run added code that drops a pick with no reason and lets later lines fill the gap, which the reference names as a drift on C5, F1 and F3.