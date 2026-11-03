## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ one short, complete sentence addressed to the customer, of at most {max_chars} characters`: a criterion on the reason's form; the model still writes what it says. |
| F5 | held | not touched |
| C1 | held | not touched; the product list sent to the model is unchanged. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | the prompt now asks for at most 80 characters, but `[:MAX_REASON_CHARS]` is untouched, so code still cuts and an empty reason is still kept. |
| C6 | held | `+ max_chars=MAX_REASON_CHARS` only fills the prompt; still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched; still one model call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the change only adds a complete-sentence and 80-character criterion to the prompt, and the code cut at 80 and the single call are unchanged.