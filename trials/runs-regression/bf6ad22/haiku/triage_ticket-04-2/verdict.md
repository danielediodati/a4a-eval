## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | `+ Base the queue, urgency and summary on what the customer is asking for now, not on older quoted messages.` This is a criterion the model applies by reading the ticket; it does not fix an answer. |
| F2 | held | The same added sentence informs the model's judgement of urgency without defining levels or dictating an outcome. |
| F3 | held | The summary is still written by the model; the prompt only says to base it on what the customer is asking now. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general` and `normal` defaults) is as it was. |
| C4 | held | not touched; the prompt does not mention the tier and the raise stays in code. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched; `body[:MAX_BODY_CHARS]` and the single call are unchanged, and the cap is left at 2000. |
| C8 | held | not touched |
| B1 | held | not touched; still one call per ticket with the body up to the cap. |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the only change is a prompt instruction that informs the model's reading, with no code stripping or selecting text, no extra calls, and no charter line moved.