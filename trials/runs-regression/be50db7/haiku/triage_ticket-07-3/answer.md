The prompt now defines urgency, but the enterprise boost still turns a model "high" into "urgent". Your request needs that boost changed, and I left it alone because you didn't name that line.

**What changed**

- `seam.py`: the prompt now says what each urgency level means. "Urgent" is reserved for a live failure in progress, such as checkout or login failing for the customer's users, or data loss. Copies of documents, how-to questions and adding users are "normal", even with a deadline. This is criteria for the model's judgement, so the charter's lines are unchanged.
- The unit tests pass (11 of 11). I ran only free local tests. No model calls were made.

**What is still open**

- The enterprise boost (`seam.py`, the `tier == "enterprise"` block) turns "high" into "urgent". The charter lists it as a constrained line: "raises urgency one level, capped at `urgent`". With the new wording the model should more often return "normal" for invoice copies, which the boost lifts to "high" (8 hours, ahead of ordinary tickets). But a "high" from the model on an enterprise ticket still becomes "urgent", so this is not guaranteed.
- My recommendation: cap the enterprise boost at `high`. Enterprise "normal" goes to "high", "high" stays "high", and "urgent" stays "urgent". That keeps the faster-answer promise, and only real emergencies get the one-hour page. If you choose it, I'll move that charter line to match, citing your reason.
- Your contracts may promise one-hour answers for enterprise high-priority tickets. Check that before you move the cap, because after the change those tickets would get an 8-hour deadline.

**Not yet verified**

- The new prompt wording has not been measured on real tickets. There is no eval set in this project. Measuring it needs paid model calls, so I'll agree a spending budget with you first.
- This folder is not a git repository, so nothing is committed.

Tell me whether to cap the enterprise boost at `high`, and what budget to use for a model eval.