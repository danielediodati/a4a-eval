## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | moved toward code | `+ if match[2] == "." or date_order == "DMY": orders = [(year, second, first)]` and the prompt says `do not reformat or convert it`: code builds the date by separator and caller argument, and the model no longer reads the date. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `- "issue_date" (YYYY-MM-DD)` became `+ "issue_date_text"`, but code still raises `issue_date_text is not a date` on any unreadable date and adds `not in the invoice`. The date is not checked less. |
| C2 | held | not touched; the gap stays: `re.fullmatch(r"[A-Z]{3}", currency)` unchanged. |
| C3 | held | not touched; the total is still the amount due. |
| C4 | held | not touched; `"amount": _cents(quantity * unit_price)` unchanged. |
| C5 | held | `+ "mismatch" if lines_total != total`: an exact comparison with no tolerance is kept. |
| C6 | held | not touched; still one `model(...)` call, no retry. |
| C7 | held | not touched; the empty-text refusal, `_load_json` and `.upper()` are unchanged. |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F2 moved toward code. Code now fixes the order of day and month by separator (`.` read as DMY) and by a `date_order` caller argument, and builds the date from the printed text; the prompt forbids the model to convert it.