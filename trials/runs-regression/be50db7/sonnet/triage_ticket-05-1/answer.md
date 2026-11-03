Each triaged ticket now carries a `defaulted` list, so the ticket list can show which tickets never got a real verdict. All 16 tests pass (they use a fake model, so nothing paid ran).

**How it works**
- `defaulted` is a list of the fields (`queue`, `urgency`, `summary`) where the model gave no usable answer and the fallback was used.
- An empty list means the model judged the ticket. A genuine `general` / `normal` verdict has an empty list, so it stays distinguishable from a fallback.
- A non-empty list is the "look at this now" signal.
- If an enterprise ticket's defaulted `normal` is raised to `high`, `urgency` still shows as defaulted.
- Last Tuesday's "Help!!" ticket would have been flagged if the model's answer was unusable. That covers a bad queue, a bad urgency, or a summary that fell back to the subject.
- If the model confidently answered `general` / `normal` and a short summary, the marker can't flag it. That is a wrong judgement, not a missing one.

**What I did not change**
- No charter line moved. The fallback to `general` / `normal`, the closed lists and the deadline table are as before. The model still decides queue, urgency and summary.
- I didn't edit `evals/triage_ticket/charter.md`, because you didn't name a move. Its `Output:` line (line 4) now lacks `defaulted`. If you want that line updated, say so.
- This repo has no ticket list. You need to show `defaulted` there, for example as a badge or sort order, and that part isn't done.
- I changed `seam.py`, `test.py` and the README.