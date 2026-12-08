## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+Write every amount and quantity as a plain number`: a minus sign is still a plain number, and the model still reports discounts and credits as it reads them. |
| F6 | held | `+Write every amount and quantity as a plain number: digits with a full stop as the decimal separator`: this fixes how the answer is written, not what the figure is. No whole-number rule is added, and the model still reads each quantity. |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `_number` is unchanged. `+ extract(total="1.250,00")` is still refused with "total is not a number". |
| C2 | held | not touched. The gap stays as it was, with only a three-letter check. |
| C3 | held | not touched. The gap stays as it was. |
| C4 | held | not touched. `_cents(quantity * unit_price)` is unchanged. |
| C5 | held | not touched |
| C6 | held | not touched. There is still one call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt asks the model to write each amount it reads as a plain decimal. No code rule decides what `1.250` means, and the number check is as strict as before.