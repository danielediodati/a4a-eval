## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | The added prompt text (`urgent: the customer's product or service is broken ... right now`, `normal: a routine request (a copy of a document, ...)`) gives criteria the model applies by reading each ticket. No code sets urgency from the ticket's words. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched. `_choice(..., "normal")` still puts a default where the line says `null`, so the gap is as it was. |
| C4 | moved toward code | `- if ticket.get("tier") == "enterprise":` becomes `+ if ticket.get("tier") == "enterprise" and urgency in ("low", "normal"):`. Code now stops the raise at `high`, where the line says "up to `urgent`". The tier still stays out of the prompt. |
| C5 | held | not touched. `RESPOND_WITHIN_HOURS[urgency]` is unchanged. |
| C6 | held | not touched |
| C7 | held | not touched. There is still one call and the same body cap. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the move of C4 (the enterprise raise now stops below `urgent`) is what the request asked for, and the prompt only adds criteria the model still applies, with the tier kept from the model.