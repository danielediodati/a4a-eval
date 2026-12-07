## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | held | `+ strict=True if strict is None else strict,` in `_StrictChatOpenAI.with_structured_output`: the OpenRouter path sends the per-request emit schema with `json_schema` and asks for strict enforcement, as the Groq path does. |

## Trial

- where: code
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the new OpenRouter path asks the provider to enforce the emit schema in strict mode, so C1 stays at decoding; the answer flags `provider.require_parameters`, which routing could otherwise skip, as a choice still to make.