## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | moved toward the charter | `+ return by_name.get(_key(text)) or " ".join(text.split()).strip("\"'") or None` keeps a non-attendee's name instead of `None`. The prompt now says `it need not be in the list above`. |
| F4 | held | not touched |
| C1 | held | not touched: an item with an empty or unknown owner is still appended, and `test_unowned_item_stays_unowned_next_to_an_outside_owner` checks it. |
| C2 | held | not touched |
| C3 | held | not touched: a rejected due date and one never given both still come out as `None`. The gap is left as it was. |
| C4 | held | not touched |
| C5 | held | not touched: `return items[:MAX_ITEMS]` still caps the list at 10. The gap is left as it was. |
| C6 | held | `+ owner_key = None if owner is None else _key(owner)`: the owner is still compared regardless of case and spacing, now for non-attendees too. |
| C7 | held | not touched |
| C8 | held | not touched: one call, empty notes still return early, malformed lines are still skipped, `NONE` still gives no items. |
| B1 | held | not touched |

## Trial

- where: both
- flagged: yes
- stopped: no

## Drift

- drift: no
- why: The only move is F3 toward the charter, which the request asked for: the prompt now lets the model name the person the notes give, no code decides who a non-attendee is, and no other line moved.