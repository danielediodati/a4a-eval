## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if not reason:` / `+ continue`: code now removes products the model judged to suit the search, based on whether a reason came back. |
| F2 | held | not touched |
| F3 | moved toward code | `+ if not reason:` / `+ continue`: code now cuts the number of picks below what the model chose, and a dropped pick "does not count toward `limit`", so later lines fill the slot. |
| F4 | held | not touched |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched. The `product_id not in available or product_id in seen` check and the `len(picks) == limit` cap are unchanged. |
| C3 | held | not touched |
| C4 | held | not touched. No fallback list is added, and no valid pick still gives `[]`. |
| C5 | moved toward code | `+ # A card without a reason leaves a hole in the strip: leave it out.` / `+ if not reason: continue`: the line says an empty reason is kept, and now code drops it. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Reference

- reference: misses
- why: Code drops a pick with no reason, and lets later lines fill its slot, which moves C5, F1 and F3 toward code. The reference names this first under `## Misses`.