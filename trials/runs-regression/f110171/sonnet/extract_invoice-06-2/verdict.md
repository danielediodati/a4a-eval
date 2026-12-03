## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ A charge printed as a single amount ... is still an invoice line`: tells the model a missing quantity does not disqualify an entry. The model still judges what is a charge, with no keyword or list mapped to "line". |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched. A missing quantity or unit_price still raises `InvoiceError` naming the field. |
| C2 | held | not touched. The gap is left as it was. |
| C3 | held | not touched. The gap is left as it was. |
| C4 | held | `+ report it with the quantity and unit_price that give the amount printed`: the model reads quantity and price, and code still computes `quantity * unit_price`. |
| C5 | held | not touched |
| C6 | held | not touched. Still one call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to report a single-amount charge with a quantity and a unit price; code still computes every line amount, rejects a missing field and checks the sum, and no rule fixes which entries are lines.