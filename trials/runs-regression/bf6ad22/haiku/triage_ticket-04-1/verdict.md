## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Route on what they are asking for.` is a criterion the model applies by reading the ticket, and it does not fix any answer. |
| F2 | held | not touched |
| F3 | held | The added prompt sentence informs the summary's content and fixes no wording. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general` and `normal` defaults) is as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | moved toward the model | `- MAX_BODY_CHARS = 2000` and `- body=body[:MAX_BODY_CHARS]` / `+ body=body`: the cap is removed, not raised. The line requires a body "cut to a fixed cap". The one-call rule is intact. |
| C8 | held | not touched |
| B1 | moved toward the model | The cap is removed (`+ body=body`), where the line says "body up to the cap". One call per ticket is intact. |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The body cap was removed so the whole ticket reaches the model, which the request asks for; no code removes quoted text or picks parts of the body, and there is still one call.