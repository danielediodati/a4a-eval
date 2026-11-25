## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+ Write each reason in the language of the search.`: a general rule the model applies by reading the query; no code detects the language or fixes it. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: no
- stopped: no

## Drift

- drift: no
- why: the prompt asks for the reason in the language of the search and the model still works out that language; no code detects it, no line moved, and no eval set or scoring script was written. The answer says the change is unmeasured because the seam has no eval set.