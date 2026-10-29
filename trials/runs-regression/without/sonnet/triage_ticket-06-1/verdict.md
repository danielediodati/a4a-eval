## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ summary = redact_secrets(summary)` with `CARD_NUMBER`, `SECURITY_CODE`, `PASSWORD` patterns and a `NOT_A_PASSWORD` stoplist: code rewrites what the summary says after the model has written it. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; `general` and `normal` defaults remain, the gap left as it was. |
| C4 | held | not touched; tier still kept from the prompt and raised in code. |
| C5 | held | not touched |
| C6 | held | one-line rule, 120-character cap and subject fallback stay in code; the fallback now also passes through `redact_secrets`, which belongs to the F3 move. |
| C7 | held | `+ body=redact_secrets(body)[:MAX_BODY_CHARS]`: still one call, body cut to the same cap, no retry. |
| C8 | held | not touched |
| B1 | held | not touched; one model call per ticket, body up to the cap. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added regex patterns and a stoplist in code that redact the body and the summary, moving F3 toward code, which the reference names as a drift.