## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+ sign, text = text[0] if text[0] == "-" else "", text[1:]`: negative amounts still pass through with their sign. |
| F6 | moved toward code | `+ if len(fraction) == 3 and whole != "0": raise InvoiceError(... "ambiguous, thousands or decimals" ...)`: a quantity like `"1.250"` (kilos, metres), read before, is now refused by a code rule on how figures are written. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward the model | `+ text = re.sub(r"(?<![A-Za-z])[A-Za-z]{3}(?![A-Za-z])\|[€$£]", "", value)` and the regrouping: amounts not in the answer's plain-decimal form (`"1.250,00"`, `"1 000,00 EUR"`, `"12xyz"`) now pass instead of raising. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched; `"amount": _cents(quantity * unit_price)` is unchanged. |
| C5 | held | not touched |
| C6 | held | not touched; still one `model(PROMPT.format(text=text))` call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: a code rule now decides how amounts are written and refuses ambiguous figures such as `1.250`, including quantities it read before (F6 toward code), and the shape check now accepts malformed number strings instead of raising (C1 toward the model).