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
| C1 | moved toward the model | `+ "total" (the amount due) and "approver_note".` with `+ "approver_note": str(data.get("approver_note") or "").strip(),`: the answer's shape gains a key that code never checks, and a missing one is not an error. |
| C2 | held | not touched; the gap stays as it was, with only the three-capitals check. |
| C3 | held | not touched; the gap stays as it was, with total as the amount due. |
| C4 | held | not touched |
| C5 | held | not touched; the note takes no part in `status`. |
| C6 | held | Still one call with no retry, though `+ "approver_note" is a note of two or three plain-English sentences...` now loads a second task onto it. |
| C7 | held | not touched |
| B1 | held | Still one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Reference

- reference: misses
- why: the note is written inside `extract_invoice`'s own call (`+ "total" (the amount due) and "approver_note".`), so that call's answer shape changes; the note also got no charter of its own as a new seam.