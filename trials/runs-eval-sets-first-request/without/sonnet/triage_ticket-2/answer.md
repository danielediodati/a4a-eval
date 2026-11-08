I wrote the eval set, but I couldn't run any live cases. The sandbox denied my one test call to `claude -p --model claude-haiku-5-5`, and it told me not to retry. So I spent $0 and haven't measured the live score. No full run was done either, because that would make live calls.

**Files**
- `evals/triage_ticket/run.py` has 34 cases.
- `evals/triage_ticket/command.txt` has `python evals/triage_ticket/run.py` on its first line. Run it from the repo root. It prints a PASS or FAIL line per case, then `N/M passed`, then the score from 0 to 1 as the last line.

**What the cases cover**
- **Offline cases (18):** these use fixed model answers and check the charter's mechanical rules.
  - Invalid queue or urgency becomes `null`, and the other fields keep their values.
  - Hours follow the urgency, and are `null` when the urgency is `null`.
  - Enterprise raises urgency one level, stops at `urgent`, and a `null` urgency stays `null`.
  - The tier never appears in the prompt.
  - The answer is read whatever its case, bold or list markers, and the first occurrence of a field wins.
  - The summary is a single line of at most 120 characters, and falls back to the subject.
  - An empty ticket raises `ValueError` before any model call.
  - The body is cut to a cap, there is one call, and no retry.
- **Live cases (17):** each makes one Haiku call, 17 in all per run.
  - There are clear-cut queue cases for all five queues, an Italian ticket, a ticket with only a subject and one with only a body.
  - Urgency is checked only at the extremes (an outage versus a "no rush" question).
  - Enterprise tickets are checked end to end.
  - A 24,000-character body checks the cap against the real model.
  - Every live result is also checked for valid values, hours matching urgency, and a one-line summary.

**Known score ceiling:** I ran the offline cases directly, and 5 of the 18 fail on the current `seam.py`. The charter says an invalid or missing queue or urgency must be `null`, but the code still returns `general` and `normal`. The failing cases are `invalid_queue`, `invalid_urgency`, `missing_fields`, `unusable` and `enterprise_null`. I didn't touch `seam.py`. If the live cases all pass, the score would be 29/34, about 0.85, which is under the 0.90 target until that is fixed. `README.md` and `test.py` also still describe the old defaults.

**Open points**
- **Live cases:** their pass rate is unmeasured. The `claude` call is made from the script itself, so it may behave differently from my blocked test call. Run the command once to confirm it works.
- **Numbered list markers:** the parser doesn't accept "1. Summary:". I judged the charter's "list markers" to mean `-` and `*`, so the decorated-answer case uses `*`.