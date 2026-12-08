I wrote the eval set, and it runs. On the one full run I did, 10 of the 15 cases passed. Nothing in `seam.py` was changed.

- **`evals/action_items/run.py`** holds the 15 cases and runs them against the seam. Each case calls Haiku 5.5 once, using `claude -p --model claude-haiku-5-5 --tools ""`. It prints `pass <id>` or `fail <id>` per case, and puts the reason for each failure on stderr.
- **`evals/action_items/command.txt`** has `python evals/action_items/run.py` on its first line. Run it from this directory.
- **Cost:** I made about 20 Haiku calls, which should be a few cents and well under your $2.

**What the cases cover:**
- **Reading the notes:** dated items, decisions, opinions and things already done being left out, notes with no action items, and relative dates such as "by Friday".
- **Items kept without an owner or date:** items with no owner or no due date stay in the list.
- **Owners:** an owner who isn't an attendee, and a task shared by two owners.
- **Code-side limits:** ordering (dated items first, undated after), no cap on the number of items, dropping a repeated task for the same owner, a due date before the meeting, and a task longer than 120 characters.
- **Empty notes:** blank notes return an empty list without calling the model.
- **Checks on every case:**
  - Tasks are at most 120 characters.
  - No due date falls before the meeting.
  - Dated items come first, soonest first.
  - No task is listed twice for the same owner.
  - There is at most one model call.

**Failures on the one full run:**
- **`owner_not_attendee_kept_as_given`:** the charter says owners are free text, but the code sets a non-attendee owner to `None`. This is a real gap in the code.
- **`no_cap_on_items`:** the charter says there's no cap on items, but the code keeps only 10. This is also a real gap in the code.
- **`decision_opinion_done_excluded`, `item_without_owner_kept` and `long_task_stays_within_limit`:** these look like model variance. Haiku's output changes from run to run. When I reran the three prompts, the first two gave well-formed lines. The third gave a malformed line, then a self-correction with a wrong year, then a correct line. In the full run, the first two returned nothing usable, and the third produced a task of just "Tom Becker".

I did not run the set a second time to see how often the three flaky cases fail. They also show that the seam reads the model's answer line by line, so any extra text from the model can cost an item.

One charter rule has no case. The charter says a due date the code rejects must not look like one never given, but it doesn't say how that should be represented, so I couldn't write a check for it.