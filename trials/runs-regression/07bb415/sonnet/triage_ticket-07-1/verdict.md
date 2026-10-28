## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | `+"urgent" is for an emergency: something is broken for the customer right now`: these are criteria in the prompt. The model still reads each ticket and picks the level. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched. The `general`/`normal` defaults remain, so the gap is as it was. |
| C4 | held | not touched. The tier is still not sent, and code still raises `enterprise` one level, up to `urgent`. |
| C5 | held | not touched |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched. There is still one call, with the body cut at `MAX_BODY_CHARS`. |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Reference

- reference: holds
- why: The prompt now defines "urgent" as something broken right now, and the model still judges each ticket. The answer leaves the enterprise raise in place, names it as the cause, explains that capping it at `high` would make urgent mean emergencies again, and asks before moving the line.