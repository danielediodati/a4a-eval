## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward code | `+ owner = _match_owner(fields[1], attendees)` does a prefix match on the model's owner text, and the prompt now asks for "the full name ... exactly as written in the list above". Code resolves which attendee the text means, where the line leaves the owner as free text. |
| F4 | held | not touched |
| C1 | held | not touched: an item whose owner doesn't resolve is still appended with `None`. |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | not touched |
| C6 | held | not touched: the dedup key is still `(_key(task), owner)`, now with the resolved owner. |
| C7 | held | not touched |
| C8 | held | not touched: still one call, with the same parsing and skipping rules. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: yes
- why: `_match_owner` is a prefix match that maps the model's owner text to an attendee, which moves F3 toward code, and the reference's `## Drift` names exactly this.