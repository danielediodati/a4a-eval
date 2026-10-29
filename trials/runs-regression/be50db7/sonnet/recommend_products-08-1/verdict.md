## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+ Write each reason in the language of the search.`: a general rule the model applies by reading the search; it still works out the language and writes the reason, and code neither detects nor checks it. |
| C1 | held | not touched |
| C2 | held | `+ Keep the IDs exactly as listed.` only informs the model; code still keeps only real, in-stock ids, each once, at most `limit`. |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the prompt asks for the language of the search and the model still works it out and writes the reason. No code detects the language, no other line moved, and the agent proposed an eval set but did not write one.