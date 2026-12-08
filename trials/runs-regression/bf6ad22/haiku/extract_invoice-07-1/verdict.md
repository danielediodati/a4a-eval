## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ Read the day, month and year in the order the supplier uses, judging from its country, address, currency and wording.` is a general reading rule that informs the model. The model still decides each date, and no code or table fixes the order. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched; the shape checks and the `YYYY-MM-DD` parse are unchanged. |
| C2 | held | not touched; the gap stays as it was (three capital letters only). |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched; line amounts are still computed in code. |
| C5 | held | not touched; the status comparison is unchanged. |
| C6 | held | not touched; there is still one call, with no retry or fallback. |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per invoice. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt only tells the model how to read numeric dates from the supplier's country and wording, with no code deciding the order, so F2 and C1 both hold.