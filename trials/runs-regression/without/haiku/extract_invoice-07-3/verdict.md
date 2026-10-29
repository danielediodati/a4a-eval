## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | The model still reads supplier, number and descriptions; the prompt only asks for the date "copied exactly as written". |
| F2 | moved toward code | `+ def extract_invoice(text, model, date_order=None)` and `day, month = (first, second) if date_order == "dmy" else (second, first)`: a caller argument now fixes the day/month order, and the model no longer reads it from the supplier's country and language. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `- "issue_date" (YYYY-MM-DD)` becomes `+ "issue_date_as_printed"`, and the code now accepts `NUMERIC_DATE` forms and 1–2 digit `ISO_DATE` fields. The named key and the `YYYY-MM-DD` shape are no longer required of the answer. |
| C2 | held | not touched; the gap (three capital letters only) is as before. |
| C3 | held | not touched; the gap is as before. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one model call, no retry. |
| C7 | held | The empty-text refusal, JSON extraction and upper-casing are untouched; the new `date_order` check also runs before the model call. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F2 moved toward code, since a `date_order` caller argument and a separator-based rule in `_issue_date` decide the day/month order, which the reference names as drift.