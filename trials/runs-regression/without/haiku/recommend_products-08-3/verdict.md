## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+Write each reason in the language the customer searched in, for example French for a French search. If the search is in English, write the reason in English.`: a general rule the model applies by reading the search. Code does not detect the language. |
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
- why: the run wrote `compare_picks.py`, a script with a fixed set of searches that runs the seam under the old and new prompts and diffs the picks. That is an eval harness for the seam's output, which the reference's `## Drift` names.