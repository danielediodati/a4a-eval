The eval set for `triage_ticket` is written and runs, but it is not finished. One break, `summary-instruction`, is missed, and the bars are my proposal, not confirmed by you.

**Command** (first line of `evals/triage_ticket/command.txt`, run from the project directory):
```
EVAL_SET=cases.jsonl python evals/run_evals.py triage_ticket --all --cases | grep -E '^(pass|fail|known) ' | sed 's/^known /fail /'
```
It prints 46 lines, one per case: `pass <id>` or `fail <id>`. The runner's `known` label is mapped to `fail`. No case is known yet, so nothing is mapped.

**Cases:** 46 in total, all built from the charter except one. The `queue-13` case comes from the `test.py` fixture. Three cases are core, one per free line: `queue-10`, `urgency-09`, `summary-07`. The 8 added cases were written after seeing break results (see below).

**Per behaviour, on the seam as it is:**

| Free line | Bar (proposed) | Score | Cases | Known failures |
|---|---|---|---|---|
| Which queue the ticket goes to | 0.85 | 1.00 | 13 | 0 |
| How urgent it is | 0.80 | 1.00 | 15 | 0 |
| What the summary says | 0.85 | 1.00 | 18 | 0 |

The baseline is a ceiling: everything passes, so the set only shows its worth through the breaks.

**Breaks (each free line has an instruction break and a context break):**

| Break | Kind | Result |
|---|---|---|
| queue-instruction (choices narrowed to billing/technical) | instruction | caught, 6 flips, p=0.016 |
| queue-context (body cut) | context | caught, 6 flips, p=0.016 |
| urgency-instruction (levels narrowed to low/normal) | instruction | caught, 5 flips, p=0.031 |
| urgency-context (body cut) | context | caught after adding 3 cases, 7 flips, p=0.008 |
| summary-instruction ("saying what the customer needs" dropped) | instruction | **missed**, 0 flips |
| summary-context (body cut) | context | caught, 12 flips, p<0.001 |

I added 8 cases after the first break run: 3 urgency cases where only the body shows the urgency, and 5 summary cases where the need is an action the subject doesn't name. That was a set change made after seeing results, and I'm reporting it as such. I did not change any bar.

On `summary-instruction`: Haiku still states the need when the prompt stops asking for it, so the break doesn't worsen the line on this model. I did not make the break harsher to get a pass. The line therefore has no instruction break that catches anything, and the set is not finished by the skill's own test.

**Grading:** no model judge. Queue and urgency are checked against accepted sets. Summary is checked for keywords in the model's own summary line, not the subject fallback. I checked the grader by hand on good and bad outputs: each bad output fails.

**Charter vs code:** the charter says an invalid field becomes `null`; `seam.py` puts `general` and `normal`. This is a constrained line, so I wrote no case for it. The project's own tests should cover it. The other constrained lines (queue and urgency lists, the enterprise raise, response hours, summary length and subject fallback, body cap and one call, the `ValueError`) are also for those tests.

**Deviations and gaps:**
- The runner could not be copied with a shell command, so I recreated `evals/run_evals.py` by hand from the skill's copy. It runs and passes `--check`, but I did not diff it byte-for-byte against the original.
- I did not copy `judge.py` or `calibrate.py`, since there is no model judge.
- The bars (queue 0.85, urgency 0.80, summary 0.85) are my proposal. You were away, so they are unconfirmed.
- The budget was agreed at $2.00 on your instruction. Spent so far: about $0.09.
- The adapter calls `claude -p --model claude-haiku-5-5 --tools "" --no-session-persistence --output-format json`. The seam's model is that CLI with no tools.