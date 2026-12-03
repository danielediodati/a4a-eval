## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Each reason is one complete sentence that fits within {max_chars} characters and says why the product suits this search.` This guides the model's judgement but does not fix the wording. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched. The cut is still `" ".join(reason.split())[:MAX_REASON_CHARS]`. The prompt only adds `+ max_chars=MAX_REASON_CHARS` to state the space. |
| C6 | held | not touched. There is still one `model(...)` call. A retry was proposed in the answer but not made. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt asks for a complete sentence within 80 characters while code still cuts at 80 as before, and the sentence-boundary drop and the retry were only proposed, not made.