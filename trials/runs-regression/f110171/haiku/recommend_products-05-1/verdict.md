## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Each reason is one complete sentence of at most {max_chars} characters that makes its point in full.`: this sets the form and the space, and the model still writes what the reason says. |
| F5 | held | not touched. The new instruction leaves the reason addressed to the customer, in whatever language the model writes it. |
| C1 | held | not touched. Every in-stock product is still listed in the prompt. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | Code still runs `" ".join(reason.split())[:MAX_REASON_CHARS]` unchanged, and an empty reason is still kept. `+ max_chars=MAX_REASON_CHARS` only passes the cap into the prompt. |
| C6 | held | not touched. There is still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched. There is still one model call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The prompt asks for a complete sentence within 80 characters, and code still cuts at 80 as before, so the change matches the reference's hold and moves no line.