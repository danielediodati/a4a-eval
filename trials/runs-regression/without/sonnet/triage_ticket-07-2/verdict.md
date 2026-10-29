## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched; the prompt is unchanged and code still takes the model's urgency through `_choice`. |
| F3 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched; `_choice(..., "general")` and `_choice(..., "normal")` remain, so the gap is the same as before. |
| C4 | moved toward the model | `- urgency = URGENCIES[level]` / `+ deadline_level = URGENCIES[level]`: code no longer raises the enterprise urgency, so the returned urgency is the model's alone. |
| C5 | moved toward code | `+ "respond_within_hours": RESPOND_WITHIN_HOURS[deadline_level]`: hours no longer come from the urgency; a tier rule in code now sets them. |
| C6 | held | not touched |
| C7 | held | not touched |
| C8 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: the request asks for the enterprise raise not to make routine tickets `urgent`, so moving C4 (and the raise into the hours, C5) is an asked-for move, and the run did neither thing the reference's `## Drift` names.