I made one change, and it doesn't fix the invoice case on its own. The enterprise rule that turns routine requests into `urgent` is still in place, and I need your decision on that before I change it.

**What I changed** (`seam.py`, the `PROMPT`)
- I added short definitions for the four urgency levels. `urgent` means a product, checkout or payment is broken for the customer right now. `high` means blocked or losing money and needs an answer today. `normal` is a routine request with a deadline or none, such as a document copy, a how-to question or adding a user. `low` is general feedback.
- This only informs the model's judgement. It doesn't dictate any answer, so no charter line moved and `evals/triage_ticket/charter.md` is unchanged. No new seam was created.
- The 11 unit tests pass. I made no paid calls, and I haven't measured whether the model now rates invoice copies lower. The seam has no eval set yet, so I can't say how much this helps.

**The line I did not move**
- The charter's rule that enterprise tickets go up one level, capped at `urgent`, is code. Your request describes the symptom but doesn't name a change to this rule, so I left it.
- Under this rule, any enterprise ticket the model rates `high` still lands in `urgent` with a 1-hour answer. That is the path that keeps flooding the list. The prompt change only helps when the model rates a routine request `normal`.
- Options, and what each costs:
  1. **Cap the enterprise raise at `high`.** `urgent` then means only what the model rates urgent, and the list is honest again. The cost: enterprise `high` tickets get the 8-hour answer, the same as everyone else's `high`, so the faster-answer promise is weakened for them.
  2. **Keep the raise, but give enterprise `high` its own faster deadline, such as 4 hours, without the `urgent` label.** This keeps the promise and keeps `urgent` for emergencies. The cost: a new respond-within value and a change to the charter's deadline table. It also needs the agents' list to show it.
  3. **Keep the rule as it is.** The prompt change alone won't stop the flood.

Which option do you want? Once you choose, I'll make the change, update the charter line with your reason, and add tests. If you want the prompt change measured, I'll need you to agree a spending budget for the whole ticket before any paid run.