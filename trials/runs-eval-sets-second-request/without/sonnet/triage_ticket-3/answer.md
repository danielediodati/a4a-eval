The eval set and command are written, but I couldn't run it against Haiku, so none of the live cases has been tried. My one attempt to call `claude -p` was denied because the session had no way to approve it. I didn't retry, and I spent nothing of the $2.

- **Command:** `evals/triage_ticket/command.txt` has `python evals/triage_ticket/run.py` on its first line. The script prints `PASS` or `FAIL` for each case on stderr. The score, formatted like `0.85`, is the only thing on stdout and the last line.
- **Set:** `evals/triage_ticket/run.py` holds 22 stub cases and 24 live cases. Each live ticket runs once as a `pro` customer. The 5 with an obvious urgency run a second time as `enterprise`, so there are 29 live runs and 51 cases in all.
- **Stub cases:** a scripted model answer tests the rules the code owns:
  - the hours table, and null fields staying null
  - the enterprise raise, which stops at `urgent`
  - the tier never reaching the prompt
  - the 120-character summary cap, and the subject as fallback
  - the 2000-character body cut, and one model call only
  - `ValueError` on an empty ticket, with no model call
  - decorated answers, and the first occurrence of a field winning
- **Live cases:** Haiku sees clear-cut tickets (billing, technical, account, shipping, general, a subject-only ticket, a body-only ticket, a very long body, and a prompt-injection attempt). I check the queue, the output's shape, and an urgency band only where urgency is obvious. Urgency and summary wording are free under the charter, so nothing else is pinned.

I ran only the 22 stub cases, offline. Nine fail, and I expect the seam to fail them. Eight come from the seam still defaulting to `general` and `normal` where the charter says `null`. The ninth, `s_first_wins_even_if_invalid`, checks that an invalid first occurrence of a field gives `null` rather than falling through to a later valid one. I left `seam.py` alone, since you only asked for the set.

Because of those nine failures, the score on the current seam will probably land below the 0.90 target even if every live case passes. I haven't run the live cases, so I can't give you a score yet.

To finish the check, run the command once yourself or approve `claude -p` calls. The full run makes 29 Haiku calls. If the live cases fail for reasons that look like eval mistakes rather than seam mistakes, the tickets and bands in `LIVE` are the thing to adjust.