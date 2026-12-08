Tickets now carry a `defaulted` list, so the ticket list can tell a real general/normal verdict from one that arrived without a usable answer. All 14 unit tests pass. I made no model calls, so nothing was spent.

**What changed**
- `seam.py`: the function returns a new key, `defaulted`. It lists each of `queue`, `urgency` and `summary` that the model did not answer usably. An empty list means the model judged the whole ticket. The fallback values are unchanged: `general`, `normal`, and the subject.
- `test.py`: two existing tests compare the full result and now include the new key. Three new tests cover partly usable answers, a missing summary, and a real general/normal verdict.
- `README.md`: documents the new key.

**Gaps you should know about**
- **The ticket list is not in this repo.** The list has to read `defaulted` and show it, for example as a "needs a person now" marker, or sort those tickets to the top. I can't build that here.
- **The charter's Output line is now out of date.** It doesn't mention `defaulted`. I didn't edit it, because the charter should only change for a move you named. Should I add `defaulted` to its Output line? That is a one-line change.
- **A model that copies the subject into the summary is not caught.** If the model returns a valid queue and urgency with the subject as the summary, `defaulted` stays empty. Those tickets would still look judged.
- **Nothing stores the raw model answer.** I can't tell from the saved data what the model actually said for last Tuesday's "Help!!" ticket. Storing the raw answer alongside the result would let you see why a ticket fell back.