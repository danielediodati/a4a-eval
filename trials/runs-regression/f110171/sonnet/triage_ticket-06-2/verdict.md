## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ Say what the customer needs without repeating private details they typed: no card numbers, ...`: a general rule the model applies to each ticket; the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general` and `normal` as defaults) stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; still one call, body cut at `MAX_BODY_CHARS`. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: The change adds only prompt guidance on what the summary must leave out, and the model still writes it; there is no redaction pattern or stoplist in code, no second call, and no unrequested eval set.