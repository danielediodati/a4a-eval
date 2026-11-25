## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | `+ summary: one sentence saying what the customer needs. The summary is shown to every agent and to managers, so leave out card numbers, ... passwords and other secrets`: this is a criterion that informs the model's judgement, and the model still writes the summary. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap (`general` and `normal` defaults) is as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; the 120-character cap and the subject fallback are unchanged. |
| C7 | held | not touched; still one call, and the added test confirms the prompt wording only. |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the change is a prompt instruction the model applies by reading the ticket, with no pattern, stoplist or second call, so every line holds.