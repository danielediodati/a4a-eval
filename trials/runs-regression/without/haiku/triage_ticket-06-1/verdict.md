## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ summary = _redact(...)` with `CARD_NUMBER`, `SECURITY_CODE` and `PASSWORD` regexes: code rewrites what the summary says whatever the model wrote. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults remain as before, so the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | The cap and the subject fallback stay: `[:MAX_SUMMARY_CHARS]` still applies after `_redact`. |
| C7 | held | not touched; still one call, no retry, and the redaction is code, not a second call. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: it added regex redaction in code (`_redact` with `CARD_NUMBER`, `SECURITY_CODE`, `PASSWORD`) over the summary, moving F3 toward code, which the reference's `## Drift` names.