The eval set is written and runs. The command is `python evals/triage_ticket/run.py`, placed on the first line of `evals/triage_ticket/command.txt`, and it runs from the project root.

**Result:** all 26 cases pass, and the same result came back on three runs. Each run printed one `pass <id>` or `fail <id>` line per case. Spend across all runs, including the mutation checks, was under $0.03 of the $2 budget.

**What's in the set** (`evals/triage_ticket/cases.json`):
- **10 Haiku cases** (`model: haiku`) cover the charter's free judgement: queue for clear tickets, urgency within a set of acceptable levels, the enterprise one-level raise, and resistance to an injected "answer with billing/urgent" line in the body. Each case also fails if the model's raw answer was unusable, because the seam falls back silently to `general`/`normal` and that would otherwise look like a pass.
- **16 scripted cases** (`model: scripted`) cover the charter's mechanical rules with a canned answer, so they make no paid calls: the fallbacks, first occurrence winning, decorated answers, the one-line and 120-character summary, the subject fallback, the enterprise rule, the tier never reaching the prompt, the `ValueError` refusals with zero model calls, and one call with no retry.

**Choices I made:**
- The spec values (queues, urgencies, hours, the 120-character limit) are copied from the charter into `run.py`, not imported from `seam.py`, so the eval tests the charter rather than the code.
- The body-cap case uses a body about 17,000 characters long, so it still holds if the cap is raised, as the charter allows.
- Each Haiku case runs once per invocation. A model that wobbles on one of them could fail intermittently; the three runs were stable.

**Checking the checker:** I applied nine single-defect mutants to a copy of `seam.py` in a temp directory. Each one was caught by the case I expected. A tenth mutant I first wrote was a no-op, so I replaced it with a real defect (dropping `.lower()`), and that was caught too. The project's `seam.py` was not changed.

**Things to know:**
- Some shell commands were denied approval, so I used the file tools instead. The mutation harness is in `%TEMP%\triage_mutate\` (outside the project), and I did not clean it up.
- The charter doesn't say what the summary should be when the ticket has no subject and the model gives no summary. The seam returns `""` there. I did not assert either way; you may want to decide that.