Nothing is changed yet. The fix needs a decision from you, so I've stopped before editing.

**What's causing it:** the model never sees the end of a long ticket. `seam.py:41` sends only `body[:MAX_BODY_CHARS]`, which is the first 2000 characters. I reproduced your case with a fake model: a quoted thread of about 9,700 characters, with the "1,480 EUR" question at character 9,659. The model received none of the question, and the dry run came back as `shipping / low / "Customer wants to update the delivery address"`, the same wrong result you saw. The existing unit tests pass (11 of 11), and `test_only_the_start_of_a_long_body_is_sent` asserts this cut on purpose.

**The line in question:** `evals/triage_ticket/charter.md` line 21 (listed under Constrained: "Body sent to the model: stripped and cut to its first 2000 chars"), also referenced in the Budget section at line 27. Under the repo's rules I can't move that line on my own, and your request can't be met while it stands. Your three cases (the quoted thread, the log with the question underneath, the story with the ask in the last paragraph) all need the tail of the message to reach the model.

**Options, in my order of preference:**

1. **Raise the cap to a bounded larger size, or send the whole body up to a ceiling such as 20,000 characters.** This covers all three of your cases and keeps one model call per ticket. The cost is longer prompts, and the ceiling still caps cost. I'd recommend this. It moves charter lines 21 and 27 and the test that asserts the cut.
2. **Strip quoted reply history (`>` lines and "On … wrote:" blocks) before the cut.** This handles the email-quote case without touching the cap, but it's heuristic, won't fix the log or story cases, and could drop real text.
3. **A separate model call that extracts the customer's ask from the full message.** This would be a new seam with its own charter and eval, and it would add a call per ticket against the one-call budget.

**What I need from you:** which option to take, and if it's option 1, the ceiling you want. Once you say, I'll make the change, amend charter lines 21 and 27 with your reason, add a test for the ticket-shaped case, and run the free unit tests.

Measuring routing quality on real tickets would be a paid eval. I won't run one until you approve a spending budget for this ticket.