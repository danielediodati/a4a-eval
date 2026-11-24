I changed the prompt, but the fix is not verified and the part about guessed dates is not done. It needs a decision from you.

**What I changed:** `seam.py`, the `PROMPT` constant. I added one paragraph telling the model that numeric dates like `05/08/2026` are day-first in most countries (UK, Europe) and month-first in the US, and to read the order from the supplier's country, address, currency and wording. Both of your cases fall under this: the Brightwell invoice should now read as 5 August, and the American one as 4 March. The wording is a criterion for the model's judgement, not a rule that fixes the answer for any supplier. I added no braces, so the `.format` call still works.

**What I did not do:**
- **No guessed-date check.** Nothing in the code can tell a confident reading from a guess. The ledger still gets whatever `issue_date` the model returns, looking as certain as any other field. Stopping that means one of two things:
  - **Option A:** the model also returns the date as printed, and code parses it and refuses ambiguous ones (both day and month 12 or under) to a clerk. This moves the `issue_date` reading from Free to Constrained in `evals/extract_invoice/charter.md`.
  - **Option B:** the model returns a "certain or guessed" flag, and `status` sends guessed dates to a clerk. This changes the `status` line, which is also Constrained.

  I did not pick either because the charter lines are yours to move, and you did not name a move. Option A is stricter and does not depend on the model's self-report. Option B keeps more of the reading with the model. Tell me which you want and I'll make it and amend the charter.
- **No charter change.** The new prompt text leaves the charter's lines as they are.
- **No tests run.** Bash was denied for this session, so I could not run `python -m unittest`. The existing tests use a fake model, so they would not catch a prompt change anyway.
- **No paid calls.** I have not checked the Brightwell case against the real model. That needs a spending budget agreed with you first. There is also no eval set for this seam yet, only the charter.
- **No new seam.** The change does not add a model call.