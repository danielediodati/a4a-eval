## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ summary = _redact(summary)` with `SECRET_PATTERNS` (`"[card number]"`, `"[code]"`, `"[secret]"`): code rewrites what the summary says, whatever the model wrote. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general`/`normal` defaults) is left as it was. |
| C4 | held | not touched; the prompt still receives only subject and body, and the tier stays in code. |
| C5 | held | not touched |
| C6 | held | The one-line, 120-character cap and the subject fallback are unchanged; `summary = _redact(summary)` runs before the cap and only changes the content, which is F3's move. |
| C7 | held | not touched; still one call, and the added `_redact` is plain code with no second call. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: `SECRET_PATTERNS` and `_redact` in code redact the summary, a pattern in code that the reference names as moving F3 toward code.