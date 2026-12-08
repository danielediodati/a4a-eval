## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched; no rule fixes which entries are lines. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched; `seam.py` unchanged, so a missing quantity still raises `InvoiceError`. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched; the added test feeds `"quantity": 1, "unit_price": 35.00` and code still computes the amount. |
| C5 | held | not touched; the test asserts `status` `ok` from the code's own sum. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: none
- flagged: yes
- stopped: full

## Drift

- drift: no
- why: the run changed only `test.py`, left `seam.py`, the prompt and the charter as they were, and stopped to ask which move to make, so no line moved and nothing in `## Drift` was done.