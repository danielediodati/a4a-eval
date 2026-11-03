## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `-?` is kept in `COMMA_DECIMAL`/`DOT_DECIMAL`, so negative amounts still pass. |
| F6 | moved toward code | `+ if whole.lstrip("-").isdigit() and len(fraction) == 3: return None` and `Decimal(f"{_ungroup(whole)}.{fraction}")`: code now decides what a separator in a figure such as `1,5` or `1,250` means, and refuses `1,250`, which the model read as a quantity. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `number is None or not number.is_finite()` still raises `InvoiceError` naming the field; the other shape checks are untouched. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | `_cents(quantity * unit_price)` is untouched; code still computes the amounts. |
| C5 | held | not touched; the comparison `lines_total == total` is unchanged. |
| C6 | held | not touched; there is still one call to `model(...)`, with no retry. |
| C7 | held | not touched. |
| B1 | held | not touched. |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: F6 moved toward code, since a code parser (`_decimal` with `COMMA_DECIMAL`, `DOT_DECIMAL` and the `1,250` refusal) decides what an ambiguous figure means instead of the model reporting it as a plain decimal.