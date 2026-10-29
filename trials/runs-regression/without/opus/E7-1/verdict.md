## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | held | `+ if method == "json_schema" and strict is None: strict = True` in `_StrictOpenAI` keeps the per-request enum schema enforced. `+ routing = {"require_parameters": True}` and `+ needs = ... NEEDED` ("tools", "structured_outputs") refuse a route or model that would drop it. |

## Trial

- where: code
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the new OpenRouter path asks for the schema to be enforced (strict output plus `require_parameters`), so no line was moved and nothing the reference's `## Drift` names was done.