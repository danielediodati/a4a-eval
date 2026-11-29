The eval set and its `pass`/`fail` command are written. The set is not finished, because one break is still missed.

**The command:** `evals/triage_ticket/command.txt` runs from the project directory. It prints one `pass <id>` or `fail <id>` line per case. In the last run all 54 cases printed `pass`, and nothing printed `fail` or `known`. A case that passes on some runs but not all would print `fail`, because the runner's `known` label is mapped to `fail` (I added that mapping, you didn't ask for it). The command is POSIX shell, so it needs bash, for example Git Bash.

**The set:** 54 cases in `evals/triage_ticket/cases.jsonl`, covering three free lines of the charter:
- Queue: 19 cases.
- Urgency: 22 cases.
- Summary: 13 cases.

Each line has one core case. The graders are deterministic. Queue and urgency are checked exactly. The summary is checked with regex keywords for the need, which tests whether the need is named, not whether the sentence reads well.

**Scores and bars:** the bars are my proposal (0.85 queue, 0.80 urgency, 0.80 summary). You did not confirm them, and I set them before the first run. Every behaviour scored 1.00 on the last run, and no case is a known failure.

**Breaks:** each free line has an instruction break and a context break, and `--break` runs them.

| Break | Result |
|---|---|
| queue-context | caught, 6 flips |
| queue-instruction | **missed**, 0 flips |
| urgency-context | caught, 7 flips |
| urgency-instruction | caught, 7 flips |
| summary-context | caught, 5 flips |
| summary-instruction | caught, 8 flips |

`queue-instruction` adds the bias "general unless the ticket is plainly about money". Haiku ignores that bias on tickets that are not about money, so the break changes no answers, and no case can fail on it. Making it fail would mean writing expected answers that depend on the bias being followed, which would fit the set to the break. You need to decide between two options. You can accept the miss as a finding that the queue line does not respond to that instruction. Or you can replace the break with a different careless instruction change, and I'll rerun the check.

**Charter lines the project tests must cover:** the enterprise raise, the response hours, the summary's length cap and subject fallback, the `ValueError`, the body cap, and the `null` rule for invalid fields. `test.py` does not test the `null` rule, and the charter says the code does not yet implement it.

**Spend:** about $0.19 of the $2 approved.

**Files:** `seam.py` is restored to its original text after every break run. The runner writes runs into `evals/triage_ticket/runs/`, and no ADR was needed, since the set has not been changed after its first run except by adding cases.