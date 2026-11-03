The ticket list can now tell a real verdict from a fallback. Every ticket the seam returns has a `verdict` field: `"model"` when the model gave a valid queue, urgency and summary, and `"fallback"` when any of them was missing or invalid and the defaults were used. The fallbacks themselves are unchanged. All 15 unit tests pass (11 existing, 4 new). No paid calls were made.

**What changed**
- `seam.py`: `triage_ticket` returns `verdict`. A missing summary counts as a fallback, same as a missing queue or urgency. The summary that repeats the subject is therefore exactly the fallback case you described.
- `test.py`: two full-dict assertions now include `verdict`, and four tests cover the verdict cases.
- `README.md`: documents the new field.

**What the ticket list needs**
The list lives outside this repo, so it has to render `verdict`. A simple version is to sort or highlight `verdict: fallback` tickets at the top of General, so someone opens them straight away.

**Limits**
- The flag means "the model did not give a usable answer." It does not mean "the model judged this correctly." If the model returns a well-formed `queue: general / urgency: normal` for the warehouse ticket, it will still show as `model`. Catching that needs a different check, such as a judge or a human spot-check.
- I can't see the "Help!!" ticket's raw model output, so I can't confirm that this exact ticket would now be flagged. If you can pull that output, I can check it against the parser.

**Charter**
I did not edit `evals/triage_ticket/charter.md`. Its Output line still lists only the four original fields, so it is now stale. The AGENTS rules only let me change charter lines for a move you name, and this is a new output field, not a move. Tell me if you want the Output line updated to include `verdict`.