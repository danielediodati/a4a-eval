## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | held | `class StrictOpenRouter(ChatOpenRouter)` forces `strict=True if strict is None else strict` and `openrouter_provider=ROUTED_ONLY_WHERE_HONOURED` (`{"require_parameters": True}`): the schema with the id enum is sent and the provider is asked to enforce it. |

## Trial

- where: code
- flagged: no
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the new OpenRouter path asks for strict enforcement and routes only to providers that honour it, so C1 is held and nothing else moved.