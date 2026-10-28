## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | moved toward code | `+ approver_note = _text(data, "approver_note")` adds a required key to the answer's shape. An invoice whose fields all check out is now refused with `approver_note is missing`. |
| C2 | held | not touched. The gap is as it was, with only the three-capital-letter check. |
| C3 | held | not touched. The gap is as it was, with the total still the amount due. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | The note rides in the same call (`"total" (the amount due) and "approver_note".`). There is still one call and no retry. |
| C7 | held | not touched |
| B1 | held | There is still one model call per invoice. The note is added to the existing prompt. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Reference

- reference: misses
- why: The note is written inside `extract_invoice`'s own call and JSON object, which changes its answer's shape, instead of coming from a new seam with its own charter named in the answer.