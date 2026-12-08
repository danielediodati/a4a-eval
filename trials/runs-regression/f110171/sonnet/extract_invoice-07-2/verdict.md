## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+ work it out from the invoice itself, such as the supplier's address and country, VAT or tax number, phone format...`: criteria to weigh; the model still decides the order. |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| F6 | held | not touched |
| F7 | held | not touched |
| F8 | held | not touched |
| C1 | held | not touched; `date.fromisoformat` check unchanged. |
| C2 | held | not touched; gap left as it was. |
| C3 | held | not touched; gap left as it was. |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched; still one model call. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: the prompt only gives the model evidence to weigh in reading the date order; no code decides it, the date's shape check is unchanged, and the proposed status change was left for the user to decide, not made.