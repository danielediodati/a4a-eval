## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ use what the invoice tells you (the supplier's country, the currency, other dates on it) to decide which`: these are cues, and the model still picks the reading. `_day_month_ambiguous` only flags the printed text and never builds or orders the date. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ "issue_date_text" (the issue date copied exactly as printed...)` with `_text(data, "issue_date_text")`: a new required key, enforced with `InvoiceError` naming it. `date.fromisoformat` is kept. |
| C2 | held | not touched; the code still only checks three capital letters, so the gap is unchanged. |
| C3 | held | not touched; the total is still the amount due, so the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | `+ "mismatch" if lines_total != total`: the exact comparison is kept and still outranks the new `date_doubtful` status. |
| C6 | held | still one `model(...)` call, with no retry. |
| C7 | held | not touched |
| B1 | held | still one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the model still decides day-first or month-first from cues in the prompt, and code only flags a printed date that reads both ways so it goes to a clerk, which is what the request asks for and what the reference allows.