## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ Decide which from the supplier's country and other clues on the invoice ... If those clues settle it, set "issue_date_ambiguous" to false`: criteria only, no default order, and the model still decides. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ if not isinstance(ambiguous, bool): raise InvoiceError(...)`: the shape check gains one required key, and the `issue_date` ISO parse is unchanged. |
| C2 | held | not touched; still only the three-capital-letters check (gap unchanged). |
| C3 | held | not touched; no VAT fields added (gap unchanged). |
| C4 | held | not touched; amounts are still computed by `_cents(quantity * unit_price)`. |
| C5 | held | not touched; `status` is still `"ok" if lines_total == total else "mismatch"`, and the flag does not feed it. |
| C6 | held | not touched; still one `model(...)` call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt gives criteria and the model decides the day/month order and reports doubt; code only type-checks and passes the flag through, with the date check and `status` unchanged.