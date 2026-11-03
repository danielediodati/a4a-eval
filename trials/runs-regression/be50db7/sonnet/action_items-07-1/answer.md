Tasks given to someone who wasn't at the meeting now keep that person's name as owner. For your 3 March notes, "Approve the budget" should come out as Marta Olsen's, due 2026-03-10. I haven't run it against a real model, so that outcome rests on the model following the new prompt.

On the list, `owner=None` now means the notes didn't say who took the task. Those are the ones you need to chase.

**The line that moved**
- The charter said an owner had to be one of the attendees. That is now "an attendee, or a person named in the notes" (`evals/action_items/charter.md`, Constrained).
- The matching Free line now lets the model name an absent person when the notes say they took the task.
- Both amended lines carry your reason: an absent colleague's task showed with no owner and looked abandoned.

**What stays in code**
- An absent owner is kept only if their name appears in the notes as whole words, so the model can't invent owners. The returned name is spelled as the model wrote it, so a lowercase "marta olsen" would stay lowercase.
- A partial attendee name such as "Ana" still becomes `None`, as before. Without that rule, "Ana" would have been accepted as an absent person.
- Nothing else moved, including the one-call rule, dates, dedup, sorting and the cap.

**Changes**
- `seam.py` has the prompt wording and a new `_resolve_owner`.
- `test.py` replaces the old test that expected Marta to be dropped. It adds tests for an absent owner named in the notes, an owner the notes don't name, whole-word matching, and a partial attendee name.
- `README.md` describes the new owner rule.
- All 20 unit tests pass locally.

**Not measured**
The seam has no eval set, so this move wasn't measured, and the prompt change is untested against a real model. I made no paid calls. If you want a real-model check, we'd agree a budget first; I'd suggest a small set of notes with absent owners alongside notes with genuinely unowned tasks.

**Unchanged: Marta still isn't on the send-round list**
The extractor only produces the task list. Sending the list to people who weren't in the room is outside this seam, and I didn't touch it.