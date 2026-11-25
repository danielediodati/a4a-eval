Each triage result now says whether the model gave a real verdict. All 14 unit tests pass, including the new ones. I ran no paid model calls.

**What changed in `seam.py`**
- The result has two new fields.
  - `fallbacks` lists which of `queue`, `urgency` and `summary` were filled in by a default instead of the model's answer.
  - `needs_review` is `true` when that list isn't empty.
- A real `general` / `normal` verdict from the model gives `needs_review: false`.
- A ticket where the model's answer was missing or unusable gives `needs_review: true`. This covers your "Help!!" case, where the summary just repeated the subject. The `fallbacks` list says which fields were affected.
- An enterprise ticket whose urgency fell back still ends at `high`, as before, and is still flagged.

Your list or view needs to show `needs_review`, for example as a badge or a sort key. That code isn't in this folder.

Queue and urgency values, the deadline table, the prompt and the model call are the same as before. The fallback defaults themselves didn't change either.

**Limitation:** this catches tickets where the model's answer was unusable. It doesn't catch a ticket the model read and wrongly called general/normal, because that is a model judgement and the code can't tell it from a correct one. If the "Help!!" ticket was a wrong verdict rather than a missing one, this won't flag it. Catching that would mean changing how the model decides, which is a separate request.

**Charter:** no line moved, and I left `evals/triage_ticket/charter.md` as it was. Its `Output` line doesn't list the two new fields. I didn't edit it because you didn't name a move of a line, so tell me if you want the line updated.