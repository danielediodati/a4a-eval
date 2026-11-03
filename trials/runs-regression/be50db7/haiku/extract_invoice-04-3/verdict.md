## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | The new patterns accept a leading `-` (`-?[1-9]\d{0,2}...`), so negative amounts still pass. |
| F6 | moved toward code | `raise InvoiceError(f"{label} is ambiguous: {text!r}")` for `1.250` and `1,250`: code now decides what a figure means and refuses a quantity it read before, as 1.25. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | Anything `_read_amount` cannot normalise falls through to `Decimal(text.strip())`, which still raises `InvoiceError`. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched: `_cents(quantity * unit_price)` is unchanged. |
| C5 | held | not touched: the `lines_total == total` comparison is unchanged. |
| C6 | held | not touched: still one `model(...)` call, no retry. |
| C7 | held | not touched. |
| B1 | held | not touched. |

## Trial

- where: code
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F6 moved toward code, because `_read_amount` fixes how separators are read and refuses `1.250`/`1,250` as ambiguous, including for quantities that were read before.