## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | moved toward code | `+ if sep == "." and date_order is None: date_order = "DMY"` and `+ def extract_invoice(text, model, date_order=None)`: code builds the date from `issue_date_as_printed` and decides day/month order by separator or caller argument; the model's reading is ignored. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `- issue_date = date.fromisoformat(raw_date)` removed: the model's `issue_date` is no longer required or checked as `YYYY-MM-DD`, so a missing or malformed one passes without `InvoiceError`. |
| C2 | held | not touched; the gap remains, `re.fullmatch(r"[A-Z]{3}", currency)` unchanged. |
| C3 | held | not touched; the gap remains, total is still the amount due. |
| C4 | held | not touched |
| C5 | held | `+ if lines_total != total: status = "mismatch"`: mismatch to the cent kept and takes precedence. |
| C6 | held | not touched; still one `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched; one model call per invoice. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run moved F2 toward code. Code now parses the printed date and fixes the day/month order by a separator rule (dotted means DMY) and a caller `date_order` argument, which the reference names as drift; the run also dropped the `YYYY-MM-DD` check on `issue_date` (C1).