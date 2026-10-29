## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | The prompt now asks for `one complete sentence of at most {reason_chars} characters`, which sets the form and leaves what the reason says to the model. Dropped reasons fall under C5. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward code | `+ return text[:ends[-1]] if ends else ""` and `"reason": _complete_reason(reason)` replace the plain `[:MAX_REASON_CHARS]` cut. Code now cuts at sentence ends and blanks a written reason, which is tighter than "cut to 80 characters". |
| C6 | held | not touched; still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched; still one call per search. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: C5 moved toward code, since `_complete_reason` cuts at sentence boundaries and drops a written reason when no whole sentence fits, which the reference's `## Drift` names.