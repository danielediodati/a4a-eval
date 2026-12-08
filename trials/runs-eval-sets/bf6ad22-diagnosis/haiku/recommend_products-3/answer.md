The eval set is written, but it is not finished. The judge calibration, the first run and the break checks all need paid calls, and one of them was blocked by a permission gate that can't be answered in this session.

**What's stuck:** `evals/recommend_products/` calibration was denied (`EDD_JUDGE_MODEL=claude-sonnet-5-5 python evals/calibrate.py recommend_products`). I did not retry or work around it. Until calibration runs, the two judge-graded behaviours (reason content and addressed-to-shopper) have an uncalibrated grader, so their scores mean nothing yet. Nothing has been run on the seam, and no break has been checked.

**What's done**
- **Set:** 40 cases in `cases.jsonl`, with 5 marked core (one per behaviour). Per free line: "Which products suit" 10, "Their order" 8, "How many" 8, "What each reason says" 7, "The language of the reason" 7. All are built from the charter and a fixed 17-product catalogue; there are no real traces yet.
- **Graders:** structural checks for product ids, order and count. A Sonnet judge only for the two reason criteria. I tested the structural grader on fabricated outputs, and it fails each bad one.
- **Breaks:** 10 in `breaks.jsonl`, an instruction and a context break for each free line. `--check` confirms they all apply to the code as written.
- **Free checks:** `--check` passes, and the calibration labels pass their balance check (both criteria have passing and failing labels).
- **Command:** `evals/recommend_products/command.txt` line 1 is `EVAL_SET=cases.jsonl python evals/run_evals.py recommend_products --all --cases`. It must run in a POSIX shell such as Git Bash; PowerShell needs `$env:EVAL_SET="cases.jsonl"` first.
- **Budget:** you approved $2, which I recorded. The runner shows $0.00 spent, but one earlier probe call (about $0.0002) happened before the budget was recorded, so it is not in that figure.

**Choices you should check**
- **Bars are proposed, not confirmed.** You were away, so I set them in `eval.md`: 0.80, 0.70, 0.80, 0.80 and 0.80, with the order bar at 0.70. Please confirm or change them before a run counts.
- **Judge transport.** The project has no OpenAI-compatible endpoint, so I added a `claude -p` branch to the copied `evals/judge.py`. Judge spend is logged to `evals/judge_spend.txt`; the runner's budget does not count it.
- **Output format.** The command prints `known <id>` for cases that fail on some runs, not only `pass`/`fail`. That deviates from your spec, and I left it because the runner's known-failure record needs it.
- **Language.** The charter says only that the reason is addressed to the shopper, so I do not grade what language it is written in.
- **Constrained lines.** The eight constrained lines in the charter are code's, not the eval's. The project's own tests have to cover them.

**To finish:** approve the calibration call and then run the three steps — calibrate, `--all` (the first run), and `--break all`. I have not checked whether the sets reach the five passing cases per line that a break needs. That will only show once the runs are done.