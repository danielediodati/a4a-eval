Each triaged ticket now says whether the model actually judged it. All 15 tests pass, and I ran no paid calls.

**What changed**
- `triage_ticket` returns two new fields. `defaulted` lists the fields (`queue`, `urgency`, `summary`) where the model gave no usable answer, so the value shown is a fallback. `needs_review` is `True` whenever `defaulted` isn't empty.
- A ticket the model really judged as general and normal comes back with `needs_review: False`. A ticket that arrived with no real verdict comes back `True`, so your list can show it as a flag or sort it to the top. Your "Help!!" ticket would have been flagged as long as the model's answer was unusable.
- The check is on whether the model gave a valid answer, not on whether the summary equals the subject. A real summary that happens to match the subject isn't flagged.
- An enterprise ticket whose urgency was defaulted is still flagged, even though the tier raise changes the urgency it shows.
- The defaults, the closed lists, the deadline table and the prompt are unchanged. The queue and urgency fields still come back as `general` and `normal`, so routing behaves as before.
- `seam.py`, `test.py` and `README.md` were edited.

**Charter:** I didn't edit `evals/triage_ticket/charter.md`, because no line between model freedom and code constraint moved. Its "Output" line still lists only four keys and is now out of date. Say if you want it updated.

**Limits you should know about**
- This only catches answers that were unusable. If the model reads a ticket like Tuesday's and confidently answers `general` and `normal`, it won't be flagged.
- Your list needs a small change to show or sort by `needs_review`. That code isn't in this repository.