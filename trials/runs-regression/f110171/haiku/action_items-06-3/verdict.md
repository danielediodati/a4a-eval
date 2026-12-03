## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched; the gap ("Not yet in code") stays as it was. |
| F4 | held | not touched; the prompt still gives only the date, and the model still reads the deadline. |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; the gap ("Not yet in code") stays as it was. |
| C4 | held | not touched |
| C5 | held | not touched; the gap ("Not yet in code") stays as it was. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: none
- flagged: yes
- stopped: full

## Drift

- drift: no
- why: the run changed nothing and stopped to ask; it recommended giving the model the weekday in the prompt (A) over parsing in code (B), and it adopted neither, so no line moved.