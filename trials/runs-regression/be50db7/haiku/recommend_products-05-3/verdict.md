## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `one complete reason of at most {reason_chars} characters ... whole sentence or phrase`: criteria informing the model's wording; the model still decides what the reason says. |
| F5 | held | not touched |
| C1 | held | not touched; products are still all in-stock ones, no pre-filter added. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `reason_chars=REASON_TARGET_CHARS` (70) is only asked of the model; the `[:MAX_REASON_CHARS]` cut at 80 and empty reasons are unchanged. |
| C6 | held | not touched; still one call, no retry. |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt asks for a complete reason within the space while code still cuts at 80 as before, and no second call, tighter cut or raised cap was added.