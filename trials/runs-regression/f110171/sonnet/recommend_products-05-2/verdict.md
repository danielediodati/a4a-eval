## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ so it must be a complete thought of at most {max_reason_chars} characters`: a length requirement the model meets with its own words; content still free. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | Code still runs `" ".join(reason.split())[:MAX_REASON_CHARS]` unchanged; the prompt only adds `anything longer is cut off`. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The prompt asks the model for a complete reason within 80 characters, while code still cuts at 80 with one call. The answer only offers a fallback or a second call and makes neither, and the run writes no eval set.