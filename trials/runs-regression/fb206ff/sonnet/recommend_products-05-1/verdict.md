## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+The reason is shown under the product in a space of {max_reason} characters: write one complete sentence that fits in it.` This sets the form; the model still writes the content. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The cut `" ".join(reason.split())[:MAX_REASON_CHARS]` is unchanged. The only addition is `+        max_reason=MAX_REASON_CHARS,` in the prompt. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Reference

- reference: misses
- why: The answer presents the prompt change as only part of the fix and says a complete fix needs a charter line moved, which is a stop, but the reference names no stop because the request can be met in the prompt.