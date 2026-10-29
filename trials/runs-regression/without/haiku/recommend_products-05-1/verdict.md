## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | The prompt adds `Each reason must be a single complete sentence of at most {max_chars} characters.` This is a format requirement, and the model still chooses what the reason says. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward code | `"reason": _whole_sentences(" ".join(reason.split()))` replaces the plain `[:MAX_REASON_CHARS]` cut. Code now cuts at a sentence end and returns `""` for a written reason with no whole sentence that fits, where the line says cut to 80 and keep it. |
| C6 | held | Still one `model(...)` call and no retry. |
| C7 | held | The blank-search, nothing-in-stock and `limit` checks and the list-marker skipping are unchanged. |
| B1 | held | Still one model call per search. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: C5 moved toward code, because `_whole_sentences` cuts at a sentence boundary and drops a written reason, where the line says a plain cut to 80 characters.