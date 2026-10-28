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
| C1 | moved toward the model | `+ "total" (the amount due) and "purpose" (a note ...` with `+ purpose = purpose.strip() if isinstance(purpose, str) else ""`: the answer gains a key that code accepts missing or malformed without raising `InvoiceError`. |
| C2 | held | not touched; currency is still only checked as three capital letters, so the gap is unchanged. |
| C3 | held | not touched; total is still the amount due, with no net/VAT fields. |
| C4 | held | not touched |
| C5 | held | not touched; `purpose` is kept out of `"status": "ok" if lines_total == total else "mismatch"`. |
| C6 | held | Still exactly one call (`test_prompt_asks_for_the_purpose_in_one_call`), though that call now also writes the note. |
| C7 | held | not touched |
| B1 | held | Still one model call per invoice; no call added. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Reference

- reference: misses
- why: The note is written inside `extract_invoice`'s own call (`+ ... and "purpose" (a note for the budget holder ...`), so that call's answer shape changes and no new seam or charter is born.