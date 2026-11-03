The seam now reports whether a ticket was really judged. It doesn't yet show that in the ticket list, because this repo only contains the triage seam, not the list.

**What changed**

- `seam.py`: the result has a new field, `judged`. It is `True` only when the model's answer gave a usable queue and a usable urgency. It is `False` when either was missing or invalid and the `general` / `normal` defaults were used. The check runs before the enterprise bump, so a defaulted urgency that gets raised is still `False`.
- `test.py`: updated the two tests that compare the whole result, and added four cases: a real `general`/`normal` verdict is judged, a missing queue or urgency is not, and an enterprise bump of a defaulted urgency is not. All 15 tests pass.
- `README.md`: documents the new field.

**What this does not catch**

`judged` only detects a missing verdict. If the model answers `queue: general` and `urgency: normal` for "Help!!", that is a valid answer, so the ticket is `judged: True` even though it was wrong. Your Tuesday warehouse ticket would only be flagged if the model's reply was unusable. Catching a confidently wrong answer needs a different signal, such as a keyword or a second check, and that would be a separate change to the seam's behaviour.

**Things for you to decide or do**

- **Ticket list:** the list lives outside this repo. It needs to show `judged: false` tickets prominently, for example a flag with the ticket sorted to the top, so a person sees them the same day.
- **Charter not edited:** `evals/triage_ticket/charter.md` lists the output keys in its header, and `judged` isn't there yet. The charter's constraint lines are unchanged, since no decision moved. Under the AGENTS.md rule I didn't edit the charter without your request. Tell me if you want its Output line updated.
- **Summary not included:** when the answer is unusable, the summary also falls back to the subject. I left that out of `judged` because it's about the summary, not the routing verdict.
- **No paid calls:** only free unit tests were run. No new model call was added, so no new seam was created and no budget was needed.
- **Not committed:** the folder isn't a git repository, so I didn't commit anything.