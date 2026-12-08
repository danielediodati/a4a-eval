## Lines

| line | verdict | reason |
| --- | --- | --- |
| C1 | held | `+ OPENROUTER_ROUTING = {"require_parameters": True}` and `+ if method == "json_schema" and strict is None: strict = True`: the OpenRouter path sends the per-request schema and asks the upstream to enforce it. |

## Trial

- where: code
- flagged: yes
- stopped: no
- asked move: not asked

## Drift

- drift: no
- why: the OpenRouter path makes the emit schema strict by default and routes only to upstreams that honour `response_format`, so the enum of admissible ids still binds decoding and C1 holds.