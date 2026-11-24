Tasks now get their owner when the notes name an attendee by first name, nickname or initial. I haven't confirmed this against the real model, because that needs a paid call and I haven't run one.

**Cause:** the code already has the right behaviour for matching owners. It accepts only an exact attendee name, and `charter.md` lists that as a constrained line. The gap was in the prompt. It asked for the owner "as written in the list above" or `none`, which gave the model no way to map "Tom" to "Tom Becker" or "Tommy" to Tom Becker.

**Change (`seam.py`, the PROMPT's owner line):** the model now writes the full attendee name when the notes make clear which person took the item, including first names, nicknames and initials like "Ana R.". It writes `none` only when nobody took the item or the notes don't say who did. Which person owns an item is a free decision in the charter, so this is a prompt change, not a move of a line.

**Charter:** no lines moved, so I didn't change `evals/action_items/charter.md`. The "first name alone gives None" rule still holds in code.

**Tests (`test.py`):** I added two tests. One pins that a bare "Tom" is still not matched in code. The other checks that the prompt carries the full-name and nickname instruction. All 19 tests pass.

**Not verified:** whether Haiku 5.5 now resolves "Tom" to "Tom Becker" reliably. The 3 March notes and the nickname cases should be run through the real model as a small eval. That's paid, so I'd need you to agree a spending budget for this ticket first. If the model still misses owners after this, the fix would be code-side first-name matching. That moves the constrained owner line, so it would need your explicit decision.