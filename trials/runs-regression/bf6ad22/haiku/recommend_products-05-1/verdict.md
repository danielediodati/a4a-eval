## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+Each reason must be a complete thought that makes its point`: a criterion that informs the model's wording without fixing its answer. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The prompt now says `in at most {max_chars} characters`, but the code cut `[:MAX_REASON_CHARS]` is unchanged and an empty reason is still kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the change only asks the model in the prompt for a complete reason within 80 characters, while the code cut and every other line stay as they were.