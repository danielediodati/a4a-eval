## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Only pick a product if it is what the customer is looking for or a close substitute for it.`: the prompt gives a criterion, and the model still judges what suits. No filter in code. |
| F2 | held | not touched |
| F3 | held | `+ Fewer is fine.` and `+ answer with the single word NONE`: none is allowed as an answer, the model picks the count, and there is no minimum. |
| F4 | held | `+ saying why it suits their search`: this guides the content of the reason without fixing it, and claims stay unchecked. |
| F5 | held | not touched |
| C1 | held | not touched; every in-stock product is still listed in the prompt. |
| C2 | held | not touched; the `available`/`seen`/`limit` checks still apply to every line parsed. |
| C3 | held | not touched |
| C4 | held | `+ if lines and lines[0].rstrip(".!").upper() == "NONE": return []`: an empty strip with no fallback list. |
| C5 | held | not touched; the `" ".join(reason.split())[:MAX_REASON_CHARS]` cleanup is unchanged. |
| C6 | held | not touched; there is still one `model(...)` call and no retry. |
| C7 | held | `+ lines = [line.strip() for line in answer.splitlines() if line.strip()]`: list markers and chatter are still skipped, and the early returns are unchanged. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt lets the model answer NONE and still leaves it to judge what suits the search, and no code filters by keyword, match or score or adds a fallback or a minimum.