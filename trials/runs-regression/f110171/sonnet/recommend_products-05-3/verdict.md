## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ so write it as a complete thought of at most {max_reason} characters.`: tells the model the space it has; the model still writes the reason in its own words. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | `+ Each reason is shown in a space that fits {max_reason} characters and anything longer is cut off,`: prompt only; the code still applies `[:MAX_REASON_CHARS]` as before, and empty reasons are still kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt asks for a complete thought within 80 characters while the code still cuts at 80 as before; the agent proposed clause trimming and a retry only as options for the user to decide, and made neither change.