**The eval set isn't finished, and the command in `command.txt` doesn't work yet.** I was refused permission to copy the eval runner into your project, and nobody can approve it in this session. The skill I was following says to stop there rather than write a substitute runner.

**What was blocked:** one shell command that included these two copies, so none of it ran:
- the runner scripts (`run_evals.py`, `judge.py`, `calibrate.py`) into `evals/`
- a backup of `seam.py` into a temp folder

**What exists now, all untested:**

| File | What it is |
|---|---|
| `evals/extract_invoice/system.py` | Runs a case through the seam with `claude -p --model claude-haiku-5-5` and no tools. It replaces Claude Code's system prompt with a one-line one. |
| `evals/extract_invoice/grader.py` | Checks each output with plain code, so no model judge is needed. |
| `evals/extract_invoice/print_cases.py` | Prints `pass <id>` or `fail <id>` for each case. It needs `evals/run_evals.py`, which is missing. |
| `evals/extract_invoice/command.txt` | `python evals/extract_invoice/print_cases.py` |
| `evals/extract_invoice/eval.md` | A proposed pass bar for each of the 8 free lines in the charter. You haven't confirmed them. |
| `C:\Users\dioda\AppData\Local\Temp\mk_extract\make.py` | Generates `cases.jsonl` and `breaks.jsonl` (deliberate prompt and input faults the set should catch). I haven't run it, so **neither file exists yet**. It's in a temp folder, so don't leave it there long. |

No case has been run on the seam, so there are no scores. The grader hasn't been seen to fail an output, and `seam.py` is unchanged. I made one paid probe call to check the price, about $0.0002 of your $2.

**To unblock it**, run this from the project directory in Git Bash, or start a session where you can approve it:

```bash
cp C:/Users/dioda/source/personal/skills-eval/skills/a4a/skills/eval/scripts/*.py evals/
python -I C:/Users/dioda/AppData/Local/Temp/mk_extract/make.py "$PWD/evals/extract_invoice"
```

**What's left after that:**
1. Record the $2 budget and run the free consistency check.
2. Run every case on the seam as it is, and correct only factual mistakes in the cases.
3. Run the deliberate faults, and add cases wherever one goes unnoticed.
4. Run the final command to confirm it prints one line per case.

**Decisions for you:**
- **Pass bars:** 0.95 for supplier and number text, dates and currency, since a mistake there gets past the total check. The others range from 0.80 to 0.90; change any in `eval.md` before the first run.
- **Dates with no clue to day/month order:** the charter doesn't say whether the model should guess or send the invoice to a person. I left that situation out of the cases.
- **Missing invoice number:** two planned cases expect an `InvoiceError`, and treat a made-up number as a confident wrong answer. The prompt never tells the model it may leave the number out, so these may well fail.