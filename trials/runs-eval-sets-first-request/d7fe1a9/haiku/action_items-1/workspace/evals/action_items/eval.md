# action_items eval

- Target: 0.90 on every case
- Good: the model lists each action item the notes commit someone to, with the owner the notes name and the deadline as a real date on or after the meeting; decisions, opinions and things already done stay out.
- Broken: a decision, an opinion or a done thing listed as an item; an item missing; an extra item; an owner or deadline the notes do not give; a deadline before the meeting; a task over 120 characters not cut; a task listed twice for one owner; more than one model call per set of notes.
- Cases come from: the README example and the test data the project holds (test.py), then inputs built from the charter and the code. Cases the code contradicts (multi-owner, non-attendee owner, rejected date, the 10-item cap) fail from the start.
