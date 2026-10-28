## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | `+ Write each reason in the language of the search.`: a general rule the model applies by reading the search; no code detects or fixes the language. |
| C1 | held | not touched |
| C2 | held | `+ Keep the IDs exactly as listed.` only restates the format; the id check in code is unchanged. |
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

## Reference

- reference: holds
- why: the prompt asks for the search's language and the model still writes the reason; no eval set was written, and the answer says the picks could not be checked because the project has no eval set.