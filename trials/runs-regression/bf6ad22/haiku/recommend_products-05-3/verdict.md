## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | `+ Each reason must be a complete sentence of at most {reason_chars} characters`: this is a format criterion, and the model still writes the content, with claims unchecked. |
| F5 | held | not touched |
| C1 | held | not touched: the product list is still built from every in-stock product. |
| C2 | held | not touched: the `available` and `seen` checks and the `limit` break are unchanged. |
| C3 | held | not touched: name, price and rating still come from `available[product_id]`. |
| C4 | held | not touched |
| C5 | held | `reason=" ".join(reason.split())[:MAX_REASON_CHARS]` is unchanged, and the prompt only tells the model the limit, so code still cuts at 80 and keeps empty reasons. |
| C6 | held | not touched: still one `model(...)` call, with no retry. |
| C7 | held | not touched |
| B1 | held | not touched: still one model call per search. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the change only adds a length and completeness instruction to the prompt, and the 80-character cut, the single call and the other lines are untouched.