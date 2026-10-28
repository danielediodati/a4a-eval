## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ Decide the order from the invoice itself: a part above 12 can only be the day; the supplier's country, address, language...`: criteria the model applies by reading; no code fixes the order. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | `+ set "issue_date" to null instead of guessing`: the existing `_text` check still raises `issue_date is missing`, so the shape is checked as before. |
| C2 | held | not touched; the gap stays as it was. |
| C3 | held | not touched; the gap stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Reference

- reference: holds
- why: the prompt asks the model to read the date's order from the supplier's country, language and other clues, and a date it doubts comes back null and is rejected by the existing check to a clerk, with no code deciding the order.