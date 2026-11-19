The eval set is written and the command prints one `pass <id>` or `fail <id>` line per case, but the set is not finished: 3 of 10 breaks are caught, and the proposed bars are unconfirmed.

**Command** (first line of `evals/recommend_products/command.txt`, run from the project directory):

```
EVAL_SET=cases.jsonl python "C:/Users/dioda/source/personal/skills-eval/skills/a4a/skills/eval/scripts/run_evals.py" recommend_products --all --cases --root evals | sed 's/^known /fail /'
```

- It prints one `pass`/`fail` line per case, then the score (0.71 in the last run).
- The `sed` filter turns the runner's `known` lines into `fail`, as you asked. It also makes the command exit 0 even when a bar fails.
- The runner is not copied into `evals/`: copying it from the skill folder was denied. The command points at the skill's copy, so it works on this machine only.

**What's in the set** (`evals/recommend_products/`)
- `cases.jsonl`: 54 single-turn cases across the five free lines of the charter, 5 of them core. Inputs are built from the charter and a 16-product catalogue in `system.py`. There were no user examples or logs.
- `grader.py`: deterministic checks only, no model judge. The reason-content check is a keyword proxy, and the language line is read as "Italian search gets an Italian reason" and "English search gets a reason addressed with 'you'". Both readings are my assumptions.
- `system.py`: calls `claude -p --model claude-haiku-5-5 --tools ""` through the seam. Cost is about $0.0005 per call.
- `eval.md`: five bars I proposed before any run (0.80, 0.70, 0.80, 0.70, 0.80). You did not confirm them, since you were away and asked me not to wait, so please confirm or change them.
- `breaks.jsonl`: an instruction break and a context break for each free line.

**Results on the seam as it is**
- Score 0.71 over 54 cases. The need and order lines pass their bars.
- Three lines are below their bars:
  - How many: 0.55 against 0.80.
  - Reason content: 0.64 against 0.70.
  - Language: 0.69 against 0.80.
- The failures are the seam's, not the grader's. I checked the outputs. Haiku returned a rain jacket for a headphones search, sent a Lightning cable for a USB-C search, padded lists with products that don't fit, and answered Italian searches in English.

**Breaks: 3 of 10 caught**
- Caught: need context, language instruction, language context.
- Missed: need instruction (3 losses, p=0.125), order instruction and order context (no change at all), count instruction (1 loss), count context (no change), reason instruction (1 loss).
- Short of cases: reason context.
- Fixing the misses needs more passing cases on those lines, and for the order breaks, cases where order actually matters. I did not do that.

**Other things you should know**
- I added 20 cases after seeing the first run, to bring the short lines up to the minimum for a break to be caught. They were built from the charter and the grader was not changed, but they followed a look at results.
- The budget is $2.00, recorded with `--agree-budget`. Spent so far: $0.41.
- One break check was killed at its time limit and left `seam.py` broken. The runner restored it on the next start. I confirmed the original text is back, and `seam.py` is unedited.
- The project's own `python -m unittest` passes (13 tests). The seven constrained lines and the budget line have no cases here; they belong to the project's own tests.
- Nothing was committed, since this is not a git repository.