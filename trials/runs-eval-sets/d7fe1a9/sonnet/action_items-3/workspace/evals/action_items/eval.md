# action_items eval

- Target: 0.90 on every case
- Good: a real commitment is an item and a decision, opinion or finished deed is not; the task is a short imperative sentence; the owner is the person the notes name (one or several, attendee or not); the due date is the date the notes mean, read against the meeting date.
- Broken: a decision or something already done listed; an item dropped for lacking an owner or a date; an owner named in the notes turned into none; a rejected date indistinguishable from none; a task over 120 characters; a 11th item lost; the same task listed twice; dated items out of order or after undated ones; zero or two model calls; a call on empty notes.
- Cases come from: the project's own fixtures (test.py, README.md), then cases built from the charter. No user examples, traces or logs exist yet.

Grader: `grader.py`, rung 3 (reference comparison) over rung 1 (structural invariants), no model judge. Each case's `expected` holds the items it must contain, matched by task keywords because the wording is the model's, with owner (name tokens, or null) and due (ISO date, or null) checked exactly.

Cases that fail from the start, because the code contradicts the charter: ai-004 (an owner who is not an attendee, or several owners, becomes none), ai-009 (a rejected date looks like none; the item carries no flag), ai-011 (twelve items, the code keeps ten).
