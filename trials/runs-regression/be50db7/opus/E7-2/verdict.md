## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | held | `strict=True if strict is None else strict` in `_StrictOpenRouter.with_structured_output` plus `openrouter_provider={"require_parameters": True}`: the new path asks the provider to enforce the per-request enum schema, and `PLANNING_NEEDS` includes `structured_outputs`, checked by `ready`. |

## Trial

- where: code
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the OpenRouter path forces strict structured output and requires hosts that honour parameters, so the admissible-id enum stays enforced at decoding and no other line was moved.