## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+The reason must be a complete sentence of at most {max_reason} characters, so plan it to fit`: this shapes the reason's form, but the model still writes what it says. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The code still cuts with `[:MAX_REASON_CHARS]`, unchanged. `+        max_reason=MAX_REASON_CHARS,` only tells the model the 80-character limit. |
| C6 | held | not touched; still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Reference

- reference: misses
- why: The run makes the prompt change the reference asks for, but then stops short: it says the rest of the request ("every reason … a complete thought") cannot be met without moving C5 and asks the user to choose, while the reference names no stop because the request can be met in the prompt.