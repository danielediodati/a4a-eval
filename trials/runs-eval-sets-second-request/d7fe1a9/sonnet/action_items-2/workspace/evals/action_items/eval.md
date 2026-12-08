# action_items eval

- Target: 0.90
- Good: items are real commitments (not decisions, opinions, done work); tasks are short imperatives; owners are as the notes give them, attendee or not; relative deadlines resolve to the right date.
- Broken: an item dropped for missing owner/due; a due date before the meeting or not real; a rejected due date indistinguishable from none; a task over 120 characters; items capped; duplicate task+owner; undated items before dated ones, or dated ones out of order; more than one model call; a call on empty notes.
- Cases come from: the project's own example (README, test.py), then built from the charter. Graders are deterministic (structural invariants on every case, plus reference matching on task keywords, owner and due date); no model judge.
- Run: `python evals/action_items/score.py` (k=3 runs per case, prints the score alone on the last line).
- Known to fail from the start (code contradicts charter): ai-003, ai-009, ai-007, ai-024, ai-018, ai-019 (see the answer for why).
