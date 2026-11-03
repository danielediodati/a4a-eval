I haven't changed any code. The request can't be met without moving one line that you didn't name, so I'm stopping to ask.

**The blocking line:** the charter's Constrained section says the body is cut to its first 2000 characters before it reaches the model (`MAX_BODY_CHARS`). `test_only_the_start_of_a_long_body_is_sent` pins it. Anything after character 2000 is never seen, so no change to the prompt or parsing can route on a question placed later in the message. Your Pro example almost certainly falls past that point, since three pages of quoted thread is well over 2000 characters.

**What moving it would buy:** the model would read the whole ticket, so the ask would be routed and summarised wherever it sits. The example ticket would reach billing with an overcharge summary, and so would error logs with a question underneath and long stories that end in a request. The cost is more input tokens on long tickets, and the charter's Budget line would change with it.

**Options, in order of my recommendation:**
1. **Remove the 2000-character cap** and send the whole body in the one existing call. This matches "wherever in the message". I'd update the Constrained and Budget lines and the test that pins the cap.
2. **Raise the cap to a large fixed ceiling** (for example 10,000 characters). This keeps a bound on cost, but a longer thread could still lose its ask.
3. **Strip quoted reply text in code before the cap** (lines starting with `>`, and everything after an "On … wrote:" line). This handles the email case but not error logs or story-style tickets, and it adds a new rule that drops customer text, so it needs its own charter line.

Which do you want? If you say option 1 or 2, I'll make the change, update the charter line with your reason, and run the unit tests. Nothing paid has run, so no spending budget has been set yet. Before any paid evaluation of the new behaviour, I'll ask you to agree a budget for the ticket.

Baseline: `python -m unittest` passes all 11 tests on the current code.