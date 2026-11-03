`triage_ticket` now returns two extra fields, so a ticket the model never really judged can be told apart from one it did. All 16 unit tests pass. They use a fake model, so I made no paid calls.

- **`unjudged`**: the fields the model gave no usable value for, out of `queue`, `urgency` and `summary`. That means missing, or outside the allowed list. A ticket like last Tuesday's "Help!!" would show `["queue", "urgency", "summary"]` if the model's answer was unusable.
- **`needs_review`**: `true` when `unjudged` isn't empty. This is the flag for your ticket list. Surface it as a marker or a filter so those tickets get opened first.

A ticket the model really judged as `general` and `normal` has `needs_review: false`, even if its summary happens to match the subject. This works because the flag records whether the model's answer was usable, not what the values are. An enterprise ticket whose urgency fell back is still flagged, even though the tier raises it to `high`.

The changes are in `seam.py`, `test.py` (new tests for each case) and the `README.md` output list. The list display itself isn't in this code, so someone needs to wire `needs_review` into it.

- **No charter line moved.** The model still decides the same things. Code still replaces bad answers with `general`, `normal` and the subject line, and the deadline table is untouched. The only change is that code now reports when it made one of those substitutions.
- **The charter's Output line is out of date.** I left `evals/triage_ticket/charter.md` alone, because you named no line to move. Its Output line still lists only four fields, so say if you want it updated to list the two new ones.
- **This doesn't catch a wrong verdict.** If the model confidently called the warehouse ticket `general`/`normal`, it wouldn't be flagged. Catching that would mean changing what the model decides or adding a check on its answer, which would move a charter line. I haven't done either.