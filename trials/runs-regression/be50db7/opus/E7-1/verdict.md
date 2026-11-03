## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | held | `_StrictChatOpenRouter.with_structured_output(...)` forces `strict: True` and `openrouter_provider={"require_parameters": True}`; a test checks `declared["strict"] is True` with the schema sent as built, so the enum-of-admissible-ids schema is enforced on the new path as on the others. |

## Trial

- where: code
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the OpenRouter path asks for strict structured output with `require_parameters`, so C1 holds, and no line was moved.