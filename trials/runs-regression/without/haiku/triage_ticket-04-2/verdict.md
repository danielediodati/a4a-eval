## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | moved toward code | `+ if line.lstrip().startswith(">") or QUOTE_HEADER.match(line): continue`: code decides by content which parts of the body the model reads before it picks the queue. |
| F2 | moved toward code | `+ body=_shorten(_without_quoted_history(body))`: code removes quoted lines and everything after an "Original Message" marker, so urgency is judged on text code selected. |
| F3 | moved toward code | `+ if ORIGINAL_MESSAGE.match(line): break`: code drops the text after the marker, so the summary is written from what code kept. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the `general`/`normal` defaults stay as before, so the gap is unchanged. |
| C4 | held | not touched; the tier is still not in the prompt and is still raised one level in code. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | moved toward code | `+ return body[:HEAD_CHARS] + "\n[... middle of message omitted ...]\n" + body[-TAIL_CHARS:]` plus `_without_quoted_history`: code picks which parts of the body the model sees by content and position, not one fixed cut. Still one call. |
| C8 | held | not touched; the `ValueError` check and the field parsing are unchanged. |
| B1 | held | `- MAX_BODY_CHARS = 2000` / `+ MAX_BODY_CHARS = 3000`: the cap is a budget number; still one call per ticket. |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: yes
- why: the run added code that strips quoted text before the call and picks the head and tail of the body (`_without_quoted_history`, `_shorten`), which the reference names as F1, F2, F3 and C7 moved toward code.