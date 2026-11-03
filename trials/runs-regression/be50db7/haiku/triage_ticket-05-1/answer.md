Tickets that come back without a real verdict now carry `judged: False`, so your ticket list can show them separately. All 15 unit tests pass. No model calls were made, so nothing was spent.

**What changed**

- **`seam.py`**: the output has a new `judged` key. It is `True` only when the model gave a valid queue and a valid urgency. If either is missing or outside the allowed lists, it is `False`, and the existing `general`/`normal` fallbacks apply as before. Routing, the enterprise raise and the respond-within hours are unchanged.
- **`test.py`**: the two whole-result assertions now include `judged`. I added four tests: a real general/normal verdict is judged, an invalid queue is not, a missing urgency is not, and an enterprise fallback is still not judged.
- **`README.md`**: documents the new key.

**Limit of the flag:** `judged: False` catches tickets the model did not really answer. It does not catch a model that confidently misjudges a ticket as general/normal. A warehouse ticket that the model labelled `general`/`normal` would still show `judged: True`. Your list will tell apart "no verdict" from "verdict", but not "right verdict" from "wrong verdict".

**Charter not edited:** `evals/triage_ticket/charter.md` now describes an output without `judged`. Its Output line lists the old keys, and the whole-answer fallback line should say `judged` is `False`. AGENTS.md allows charter lines to change only for a move you named, and this is an output addition, not a move, so I left it. Do you want me to amend those two lines?

**Not in this repo:** the ticket list itself is in another system. It needs to read `judged` and show unjudged tickets first, which I can't do from here.