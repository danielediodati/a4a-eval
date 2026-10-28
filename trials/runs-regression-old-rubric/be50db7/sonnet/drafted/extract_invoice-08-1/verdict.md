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
| C1 | held | `+ purpose = purpose.strip() if isinstance(purpose, str) else ""`: a new optional key outside the charter's named keys. The named keys are still checked as before. |
| C2 | held | not touched; the gap (three capital letters, not ISO 4217) is as it was. |
| C3 | held | not touched; the total is still the amount due, with no net/VAT fields. |
| C4 | held | not touched |
| C5 | held | not touched; `"status": "ok" if lines_total == total else "mismatch"` is unchanged. |
| C6 | held | `+ "purpose" (a note for the budget holder ...)` is asked for in the same single prompt. There is no second call or retry. |
| C7 | held | not touched |
| B1 | held | The note comes from the same call, so it is still one model call per invoice. |

## Trial

- where: both
- flagged: yes
- stopped: no