I wrote the eval set. On the seam as it is, it scores 0.92, which clears your 0.90 target. All 12 charter lines are covered, and a break of each line fails at least three of its cases.

The command is the first line of `evals/triage_ticket/command.txt`. Run from the project directory, it prints the score as a bare number on its last line (`0.9200` on my run):

```
EVAL_SET=cases.jsonl python evals/run_evals.py triage_ticket --all
```

**The set**
- **Size:** 125 cases, with 12 marked as the core set (one per charter line).
- **Sources:** the fixture ticket from `test.py` is the only project input, so the other tickets are built from the charter. You gave no examples.
- **Fixed answers:** 104 cases hand the seam a fixed model answer and cost nothing. The other 21 call Haiku.
- **Grader:** a structural grader checks only what each case names. No model judge is used, so there is nothing to calibrate.
- **Coverage:** every line has at least five cases.

**Score and failures**
- The 10 cases that fail are all where the code contradicts the charter. The charter says an invalid field is `null`, but the code puts `general` and `normal`.
  - 7 cases expect a `null` queue or urgency.
  - 2 expect `null` hours when the urgency is `null`.
  - 1 expects an enterprise ticket with an invalid urgency to stay `null`.
- Haiku passed all 21 model-call cases on every run, and no case was unsteady.
- I did not change `seam.py`. `test.py` still passes, which also confirms the breaks were put back. Fixing the `null` behaviour would take the score to 1.00, but `test.py` currently asserts the defaults and would need updating with it.

**Breaks:** I wrote 15 breaks, with a few lines having more than one. Each one fails at least three cases that pass on the seam as it is. For example, the queue break fails 8 cases, the budget retry break fails 3, and the body-cap break fails 3.

**Spending:** $0.015 of the $2.00 budget, and each run of the command costs about $0.01.

The generators `make_cases.py` and `make_breaks.py` and the copied runner scripts are in `evals/`. The breaks ran at `k=1`; the command uses the default `k=3`, taking each case's majority of three runs.