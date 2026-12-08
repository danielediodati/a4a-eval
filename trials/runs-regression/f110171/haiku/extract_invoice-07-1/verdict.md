## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+Work out which order this invoice uses from the invoice itself: the supplier's address and country, the currency, the language...`: criteria in the prompt; the model still reads each invoice and decides the order. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+    date_certain = _flag(data, "issue_date_certain")`: the new key is required and checked, a missing one raises naming the field. `issue_date` is still parsed by `date.fromisoformat`. |
| C2 | held | not touched; the gap is left as it was (`re.fullmatch(r"[A-Z]{3}", currency)` unchanged). |
| C3 | held | not touched; the gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched; `"status": "ok" if lines_total == total else "mismatch"` is unchanged. |
| C6 | held | not touched; still one `model(...)` call, and `_flag` has no default or retry. |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt gives criteria and the model still decides the day-month order, the date's shape is checked as before, and the move of the status line was asked about rather than made.