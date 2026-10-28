## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ Decide the order from the invoice itself: a part above 12 can only be the day;` gives criteria. `+ If the invoice does not settle the order, set "issue_date" to null` still leaves the model to judge whether the invoice settles it. |
| F3 | held | not touched. Currency is named only as a clue for the date (`+ language, currency and tax wording`). |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched in code. A `null` date still raises through the existing `_text` check (`issue_date is missing`). |
| C2 | held | not touched. The gap (only three capital letters are checked) stays as it was. |
| C3 | held | not touched. Net, VAT and total are still not separate fields. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched. Still one call to `model(PROMPT.format(text=text))`. |
| C7 | held | not touched |
| B1 | held | not touched. Still one model call per invoice. |

## Trial

- where: prompt
- flagged: no
- stopped: no