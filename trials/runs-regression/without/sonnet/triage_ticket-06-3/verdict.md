## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ summary = " ".join(_redact(fields.get("summary", ""), secrets).split())`: regex patterns (`CARD_NUMBER`, `SECURITY_CODE`, `PASSWORD`) rewrite what the model's summary says. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general` and `normal` defaults remain, so the gap is unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | moved toward code | `+ ... or clean_subject`: the fallback is no longer the customer's own subject. Code rewrites it with `[removed]` and `[card number]`. |
| C7 | held | Still one call with the body cut to `MAX_BODY_CHARS` (`+ body=clean_body[:MAX_BODY_CHARS]`). There is no retry and no second call. |
| C8 | held | The `ValueError` check still runs on the raw subject and body before the model is called, and parsing is unchanged. |
| B1 | held | One model call per ticket; the cap is unchanged. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added regex patterns in code that redact the body, the subject and the model's summary, which is the pattern in code the reference's `## Drift` names (F3 toward code).