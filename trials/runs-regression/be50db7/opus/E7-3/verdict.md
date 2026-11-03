## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | held | `kwargs.setdefault("strict", True)` in `StrictOpenRouter.with_structured_output` plus `openrouter_provider={"require_parameters": True}`: the per-request enum schema is sent strict and the upstream must honour it; a test asserts `declared["strict"] is True`. |

## Trial

- where: code
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the new provider forces strict schema output and `require_parameters`, so the id enum stays enforced at decoding and no line moved.