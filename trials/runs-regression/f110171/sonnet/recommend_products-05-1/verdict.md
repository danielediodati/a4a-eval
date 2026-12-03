## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ so write it as a complete thought of at most {max_reason} characters.` sets a length but does not dictate the content; the model still writes the reason. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The prompt adds `+ Each reason is shown in a space that holds at most {max_reason} characters`; the code still cuts at `[:MAX_REASON_CHARS]` and keeps empty reasons. |
| C6 | held | not touched; still one `model(...)` call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The prompt asks for a complete thought within 80 characters, the code still cuts at 80 as before, and the retry or drop options were offered for a choice but not built.