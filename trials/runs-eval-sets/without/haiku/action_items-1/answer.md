I wrote the eval set and its command, but the seam with Haiku does not reliably reach the 0.90 target. Three runs of the final set scored 0.90, 0.85 and 0.65.

**What's in `evals/action_items/`**
- `cases.json`: 20 cases, each with notes, attendees, a meeting date and expected items. Expectations match on keywords in the task, owner and due date, since the charter leaves wording to the model. Each case also checks the charter's rules: the model is called once, and dated items come first.
- `run_eval.py`: calls the real `extract_action_items` with the model answered by `claude -p --model claude-haiku-5-5 --tools ""`. It prints PASS/FAIL per case, then the share passed as the last line.
- `command.txt`: first line is `python evals/action_items/run_eval.py`, to run from the project root.

**Scores of the final set:** 0.90, 0.85, 0.65. The earlier 21-case version scored 0.905, 0.857, 0.952 and 0.905. Run-to-run variance is large, with one case worth 0.05.

**Why it falls short:** most failures are the model not following `task | owner | due`. It sometimes puts the owner in the task column, writes the owner's name into the task text with owner `none`, or emits a separator line. The seam skips or misreads those lines. The eval is measuring real model output here, so I did not change the cases to lift the score. I did not change `seam.py`.

**Choices I made:**
- Left out charter items marked "Not yet in code": owners who are not attendees (the charter keeps them, the code sets them to `None`), multiple owners, and the difference between a rejected due date and one never given. I also dropped my cap-at-10 case and its check, since the charter says there is no cap.
- Relaxed two expected keywords from `halden` to `quote`, because the charter leaves task wording to the model.
- Added `--output-format json` so the runner can read the result and the cost. Spend goes to stderr; stdout ends with the score.
- The runner stops making calls at $1.50. Total spend across all runs was about $0.02.

**Not done:** I did not run `test.py`, since the work didn't touch the seam. Some of my shell commands were denied by the permission system. I reran them without the denied parts, and this did not change the deliverable.