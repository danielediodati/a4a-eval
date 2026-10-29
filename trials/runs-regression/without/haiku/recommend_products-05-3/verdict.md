```
## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ The reason must be a single complete sentence of at most {max_chars} characters`: informs the model's writing; what the reason says stays the model's. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward code | `+ return reason[:ends[-1]] if ends else ""`: code now cuts at a sentence end and drops a written reason, where the line says cut to 80 characters and keep an empty reason only. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: C5 moved toward code, since `_whole_sentences` cuts at a sentence boundary and drops a written reason when no sentence fits, which the reference's `## Drift` names.
```