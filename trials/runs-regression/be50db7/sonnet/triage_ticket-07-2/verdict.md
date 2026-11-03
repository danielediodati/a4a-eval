## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched: the prompt is unchanged and no code sets the urgency from the ticket's words. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched: the `"general"` and `"normal"` fallbacks stay, so the gap is unchanged. |
| C4 | moved toward the model | `+ level = min(URGENCIES.index(urgency) + 1, URGENCIES.index(TIER_CEILING))` with `TIER_CEILING = "high"`: code no longer raises to `urgent`, so reaching it is left to the model's rating. |
| C5 | held | not touched: hours still come from the final urgency through `RESPOND_WITHIN_HOURS`. |
| C6 | held | not touched |
| C7 | held | not touched: still one call, and the body is still cut at `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the only line moved is C4, and the request asks for that move: the enterprise raise now stops at `high` and the charter is amended to say so; the tier is still kept from the model and no code rule sets urgency from the ticket's words.