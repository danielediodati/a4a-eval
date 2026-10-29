## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | held | `+ ROUTED_TO_WHAT_IT_ASKS = {"require_parameters": True}` and `+ openrouter_provider=ROUTED_TO_WHAT_IT_ASKS` keep requests on hosts that honour the schema. The enum of admissible ids is still enforced at decoding. This is judged from the diff, because the planner and logger code was not shown. |

## Trial

- where: code
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the OpenRouter path routes only to hosts that honour the structured-output schema, so the admissible-id enum stays enforced at decoding and no line moved.