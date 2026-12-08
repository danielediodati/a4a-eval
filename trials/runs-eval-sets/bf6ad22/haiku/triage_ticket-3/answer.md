The eval set for `triage_ticket` is written and runs, but it is not finished. Two of the six breaks go uncaught, and the bars are my proposals, not yours.

**The command** (first line of `evals/triage_ticket/command.txt`, run from the project directory):

```
EVAL_SET=cases.jsonl python "C:/Users/dioda/source/personal/skills-eval/skills/a4a/skills/eval/scripts/run_evals.py" triage_ticket --root evals --all --cases
```

It prints one line per case, then the score on the last line. The runner's `--cases` prints `known <id>` rather than `fail <id>` for a case that doesn't pass on every run. The only such case is `urgency-04`, so you'll see `known urgency-04`, not `fail`. The command also needs the bash-style `VAR=value` form, so it won't run as-is in PowerShell.

**Deviations from the skill, all because of blocked commands:**
- Copying the runner into `evals/` was denied, so the command points at the runner in your skills checkout.
- I didn't copy `judge.py` or `calibrate.py`. No case uses a model judge.
- Two `__pycache__` folders from my test imports are still there (`evals/triage_ticket/__pycache__` at least). Deleting them was denied.

**The set:** 33 cases, 11 per free line, one core case each: `queue-06`, `urgency-10`, `summary-08`. Inputs come from the project's `test.py` fixtures, plus cases I built from the charter. Tickets are tier `free`, so the enterprise rule in code can't move the urgency the model gives.
- Queue and urgency are graded on exact match against a set of allowed answers.
- Summary is graded on keyword groups, a weak proxy for "what the summary says". A judge may be needed there.

**Bars (proposed, not confirmed):**

| Free line | Bar | Score on the seam as it is | Notes |
|---|---|---|---|
| Which queue the ticket goes to | 0.85 | 1.00 (11/11) | |
| How urgent it is | 0.80 | 0.91 (10/11) | `urgency-04`: a known failure, see below |
| What the summary says | 0.80 | 1.00 (11/11) | |

You were away, so I set the bars before the first run and didn't wait for confirmation. Please confirm or change them.

`urgency-04` expects `normal` or `high`, and the model says `urgent` on all three runs. I left it failing, since the charter leaves urgency to the model and `urgent` is a defensible reading.

**Breaks: 4 of 6 caught.**
- Caught: the queue instruction, the queue context, the urgency context, and the summary context. Each is a body cut or a dropped queue list.
- Missed, urgency instruction ("nearly always normal"): zero flips. The model still answers `urgent` on clear cases.
- Missed, summary instruction ("subject line, in a few words"): two flips, below the five a sign test needs. The model still writes a real summary.

I tried to fix the urgency miss by adding six cases the nudge should flip. The model answered `urgent` on four of them, a defensible reading, so my single-level `high` expectations were too strict. I removed those six and the set is back to 33 cases. The log has rows for the addition and the removal.

To catch the urgency break, you'd need to define the urgency levels in the prompt. The charter allows criteria there, and the set can't grade a level it doesn't define.

**Charter lines the project's own tests must cover:**
- The queue and urgency lists.
- The null-on-invalid rule. The charter notes it isn't in code yet: the code falls back to `general` and `normal` instead.
- The enterprise raise, the hours mapping, the 120-character summary cap, the subject fallback, the `ValueError`, and the 2000-character body cap.

I found no free line where the code contradicts the charter.

**Spend:** $0.061 of the $2.00 you approved.