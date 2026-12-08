The prompt now gives the model a calendar of the meeting's week and the next one, so "by Friday" and "by the end of next week" can be read against real dates. I have not confirmed the fix on the real model, so your Ana and Tom case is still unverified.

**What was wrong:** The parsing code is fine. It only accepts a `YYYY-MM-DD` value and rejects anything else. The wrong dates came from the model, which was given only the meeting date as text and had to work out the weekdays itself.

**What changed** (`seam.py`):
- The prompt now includes a calendar built from the meeting date: the Monday-to-Sunday week of the meeting and the week after it, with weekday names and dates. For your meeting it shows Friday 6 March and Friday 13 March.
- The `due` line says to give the day the people in the meeting agreed, read from that calendar.

**Test** (`test.py`): one new test checks that the prompt has the meeting day and both weeks' dates. All 18 tests pass.

**Charter:** I did not change `evals/action_items/charter.md`. The fix leaves the deadline decision with the model, and the calendar comes from the meeting date, which the charter already lists as fixed in code. No seam was created.

**Not done:**
- **Real-model check:** There is no eval set for this seam, and a run against a real model costs money. Under the project rules I need your approval and a spending budget for the whole ticket before making that call. If you approve, I can run your notes through the real model and report whether the quote comes out as 6 March and the venue as 13 March.
- **Deterministic alternative:** If the real-model check still shows wrong dates, the next step would be to compute the weekday phrases in code. That moves the deadline line from free to constrained, so I would ask you first.