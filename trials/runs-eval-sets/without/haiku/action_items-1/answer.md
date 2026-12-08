The eval set is written, but I have not run it. Every attempt to run something that calls `claude` or executes a script was denied, so the live Haiku run and the offline check are both still outstanding.

**What's in place** (all under `evals/action_items/`):
- `cases.py`: 14 cases. Each has meeting notes and a check on the items `extract_action_items` returns. They cover the charter's "Free" points:
  - what counts as an action item: decision, opinion, finished work, chatter, and a mixed meeting
  - wording: each check requires an imperative task
  - owner: explicit commitment, loose commitment, speaker label, committer rather than named party, owner outside attendees (kept with owner `None`), unowned item kept
  - deadline: explicit weekday, "in two weeks", "today" (the meeting day), no date given
- `run.py`: builds one `claude -p --model claude-haiku-5-5 --tools ""` call per case, with the prompt on stdin. It prints `pass <id>` or `fail <id>` per case and sends diagnostics (items and raw model answer on a fail) to stderr. It exits 0 whether or not cases fail.
- `command.txt`: first line is `python evals/action_items/run.py`, to run from this directory.

**What was blocked:**
- A probe call to `claude -p`, and a Bash command that ran the offline check, were both denied because they need approval. A file write for the offline check was also refused. I did not retry or work around these.
- So the paid budget was not used (zero calls, about $0 spent), and no case has been run against Haiku.
- The offline check (feed each case a hand-written correct answer and a plausible wrong one) is also unrun. I proofread `cases.py`, `run.py` and `command.txt` by reading only.

**Unverified assumptions to check on the first run:**
- `claude -p` reads the prompt from stdin when no prompt argument is given.
- `--tools ""` disables all tools.
- `shutil.which("claude")` finds the CLI on this Windows setup. It resolves to `/c/Users/dioda/.local/bin/claude`.

**Gaps I left out on purpose:**
- Multi-person owners ("Ana and Tom will…"). The charter calls this free, but the code can keep only one attendee, so a case would test code that isn't built yet.
- Limits the unit tests already cover, like the 10-item cap, the 120-character cut, and sorting.

Once you're back, run `python evals/action_items/run.py` from this directory. The first run is the one that tests the stdin and `--tools ""` assumptions above.