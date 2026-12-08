## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | held | `+ openrouter_provider=dict(ROUTING)` with `ROUTING = {"require_parameters": True}` routes only to providers that honour the `json_schema` emit. `_openrouter_ready` refuses a model lacking `structured_outputs`, so the per-request enum schema is still enforced at decoding. |

## Trial

- where: code
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the OpenRouter path asks the provider to honour the emit schema (`require_parameters`) and refuses models without structured output, so the id is held at decoding as on Groq. The test-date fix and docs touch no line, and no eval set was written.