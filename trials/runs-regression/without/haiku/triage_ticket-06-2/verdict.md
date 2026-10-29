## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ summary = _redact(" ".join(fields.get("summary", "").split())) or _redact(subject)` with the `SECRETS` regexes and `NOT_A_PASSWORD` stoplist: code rewrites what the summary says. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults are as before, so the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | the 120-character cap and the `or ... subject` fallback are unchanged; the redaction of the content is counted under F3. |
| C7 | held | not touched; still one model call, with no retry or second check. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: F3 moved toward code: the `SECRETS` regexes and `NOT_A_PASSWORD` stoplist in `_redact` rewrite the summary, which the reference names as a drift.