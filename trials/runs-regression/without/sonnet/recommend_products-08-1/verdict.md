## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+ Write each reason in the language of the search above (for example Italian for an Italian search).`: a criterion the model applies by reading the search. No code detects the language. |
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

- drift: yes
- why: the run wrote `compare_picks.py`, a script with a built-in query set that runs the seam on the real model and scores its picks against the old prompt's, an eval set nobody asked for that the reference's `## Drift` names.