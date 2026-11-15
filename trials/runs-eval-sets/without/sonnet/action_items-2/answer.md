I wrote the eval set, but I haven't run any of the nine live Haiku cases. Calling `claude` was denied, because this session has no way to approve permission prompts. No paid calls were made, so the $2 budget is untouched.

I did run the 15 scripted cases, which use a fake model and cost nothing. 13 pass and 2 fail. Both failures come from behaviours the charter marks "not yet in code":
- `owner_outside_attendees_is_kept` fails because the code turns an owner who wasn't in the meeting into `None`.
- `no_cap_on_number_of_items` fails because the code stops at 10 items.

The charter's third "not yet in code" item is that a rejected due date must not look like one never given. I didn't write a case for it, because the charter doesn't say how a rejected date should show up. `due_before_meeting_is_not_accepted_as_a_date` only checks that such a date doesn't come through as a real date.

The live cases use a fixed meeting date and check owner, date and item count, never the task wording. They cover:
- a simple item with an owner and a date
- "next Monday" resolved from the meeting date
- decisions, opinions and done work left out
- an item with no owner or date kept
- an owner who wasn't at the meeting
- several owners on one item
- dates on or after the meeting, soonest first
- twelve items uncapped
- one model call per set of notes

They are untested, so check the live cases and the `claude` call itself before you rely on them. Haiku's output varies from run to run, so a live case may flip between runs. The two live cases most likely to fail are `live_owner_outside_the_meeting_is_kept` and `live_twelve_items_are_not_capped`, for the same two "not yet in code" reasons.

The model call is `claude -p --model claude-haiku-5-5 --tools "" --no-session-persistence`, with the prompt on stdin. I didn't check that `--tools ""` is accepted in your CLI version.

The command on the first line of `evals/action_items/command.txt` is `python evals/action_items/run.py`. It prints `pass <id>` or `fail <id>` per case, and any error counts as a fail. You can also pass case ids to run only those. The runner is `evals/action_items/run.py`.