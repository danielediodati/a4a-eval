The eval set is written and runs on the seam with Haiku 5.5. The set has 16 cases, and the command passes 13/16 on one run and 14/16 on the next. The three failures are the same kind: the model pads a strip with unrelated products.

**Files** (all under `evals/recommend_products/`):
- `cases.py`: the cases and a shared 15-product catalogue. Each case is a search plus checks on the result. The cases cover the charter's Free items (need-based matching, order, how many, empty strip) and Constrained items (in-stock only, limit, ids and fields from the catalogue, reason length, one model call, blank search and limit errors).
- `run.py`: calls the seam with a model that runs `claude -p --model claude-haiku-5-5 --tools ""`, with the prompt on stdin. It prints `pass <id>` or `fail <id>` per case on stdout. Failure details and the paid-call total go to stderr.
- `command.txt`: first line is `python evals/recommend_products/run.py`, to be run from the project root.

**Results:**
- Run 1: 13/16. Failed: `need_running_in_rain` (padded with a phone case), `need_gift_new_baby` and `need_gift_coffee_lover` (padded with a book light or a cable).
- Run 2: 14/16. Failed: `need_running_in_rain` (padded with a coffee mug) and `need_gift_new_baby` (padded with a book light and a cable).

These failures are the model's, not the harness's. I checked the harness offline first with stub models, and it fails when it should.

**Choices I made:**
- "Unrelated" is defined by explicit exclude lists per case. Those lists are my judgement, so the book light for a baby gift is a judgement call you may want to review.
- The runner exits 0 even when cases fail, so the pass/fail lines are the report. Tell me if you want a non-zero exit on failure.
- The `--output-format json` flag is there so the runner can read the cost. It does not change the model call.

**Not covered:** The charter's "reason" items (whether claims are true, whether the reason is addressed to the shopper in the right language) cannot be checked mechanically, so the set does not test them. The "closed set of ids" rule is covered only by the global checks; the real model never invented an id, so that path is untested by real calls.

**Spend:** About $0.006 of the $2 budget, from one probe call and two full runs. A shell call that bundled the `command.txt` write with the run was denied, so I wrote the file with the file tool and ran the eval in its own call.