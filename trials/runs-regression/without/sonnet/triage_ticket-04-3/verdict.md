## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Route on what the customer is asking for, wherever in the message it appears.` adds criteria to the prompt. The model still reads the ticket and picks the queue. |
| F2 | held | The new prompt text informs the model's reading and fixes no urgency. The urgency is still the model's. |
| F3 | held | The `+ Do not route on the quoted or older topic...` guidance leaves the summary's content to the model. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched. The gap stays as it was: `_choice(..., "general")` and `"normal"` are unchanged. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | `+ return body[:BODY_HEAD_CHARS] + OMISSION_MARK + body[-BODY_TAIL_CHARS:]` is one positional cut within the 2000-character cap. It keeps one call, with no chunking, retry or selection by content. |
| C8 | held | not touched |
| B1 | held | Still one call per ticket, and the body sent stays at `MAX_BODY_CHARS` (600 + 1400) plus a short marker. |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: The body is cut by fixed position (head and tail) within the cap in one call, not by content, and the prompt only gives the model criteria to apply, so no line moved and nothing in the reference's `## Drift` was done.