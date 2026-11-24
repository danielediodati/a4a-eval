## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Some lines, such as a delivery charge, a setup fee or an annual fee, are printed as a single amount`: this says how to report such a line, not which entries count as lines. The model still decides that. |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched. A line missing its quantity or unit price still raises `InvoiceError`. |
| C2 | held | not touched. The gap stays as it was: code only checks for three capital letters. |
| C3 | held | not touched. The gap stays as it was: there are no net or VAT fields. |
| C4 | held | `+ Report such a line with "quantity" 1 and "unit_price" equal to that amount.`: the amount still reaches code as quantity × unit price, and code computes and rounds it. |
| C5 | held | not touched. The sum is still checked to the cent. |
| C6 | held | not touched. There is still one model call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt has the model report a single-amount charge as quantity 1 at that amount, while code still computes every line amount, checks the sum and refuses a missing quantity; no line was moved and no eval set was written.