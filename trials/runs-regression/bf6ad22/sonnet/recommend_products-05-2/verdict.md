## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Each reason must read as a complete thought and be at most {max_reason_chars} characters long`: this is a criterion that informs the model; the model still writes the words. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The prompt now states the limit (`+ max_reason_chars=MAX_REASON_CHARS,`); code still cuts with `[:MAX_REASON_CHARS]` as before, and an empty reason is still kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt now gives the model the 80-character limit and asks for a complete thought. Code still cuts at 80 as before. The agent left changing the cut rule to the user and did not make it.