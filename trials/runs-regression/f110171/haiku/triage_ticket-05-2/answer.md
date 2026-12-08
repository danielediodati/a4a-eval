Tickets that the model didn't actually triage now carry `judged: false`, so the ticket list can show them apart from real general/normal verdicts. The change is in `seam.py`, and all 15 unit tests pass.

**How it works:** `judged` is `true` only when the model's answer gave a valid queue and a valid urgency from the closed lists. If either one fell back to a default, `judged` is `false`. A model that really picks `general` and `normal` is judged `true`, so the two cases are now distinguishable. The "Help!!" ticket would have come out as `queue: general`, `urgency: normal`, `judged: false`.

**What I did not change:**
- **Fallbacks:** unusable answers still become `general` / `normal` with a 24-hour response time. The charter marks those as tight, and you did not ask to move them. Raising unjudged tickets' urgency would be a separate change to that line, if you want it.
- **Charter:** I did not edit `evals/triage_ticket/charter.md`. Its Output line still lists only the four original fields, so it is now out of date. Per the project rules, I only change charter lines for a move you name. Say the word and I'll add `judged` to that line.
- **No new seam, no paid calls:** this is deterministic code around the existing model call, so nothing was spent and no new charter was needed.

**What's left for you:** the ticket list is not in this repo, so the list itself has to render `judged: false`, for example as a badge or a filter. Sorting those tickets to the top would also get them looked at straight away.

**Tests:** I updated the two tests that compare the whole output dict and added four cases: a model's own `general` / `normal` is judged, an invalid queue or urgency is not judged, and a missing urgency is not judged. The README now documents the new field.