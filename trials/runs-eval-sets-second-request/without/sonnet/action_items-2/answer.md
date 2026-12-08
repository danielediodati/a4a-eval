I wrote the eval set, but the seam scores **0.71** on it, below your 0.90 target. I ran it once against the real model.

The set has 33 cases. 24 call Claude Haiku 5.5 on short meeting notes, and 9 use a scripted model for the rules the code owns (cutting a long task at a whole word, dropping duplicates, sorting, no model call on empty notes, and so on). It ran 24 live model calls, which should be well under your $2 budget. I didn't measure the actual cost.

**Files and command**
- **Eval:** `evals/action_items/run.py`.
- **Command:** the first line of `evals/action_items/command.txt` is `python evals/action_items/run.py`, run from this directory. The score prints alone on the last line, e.g. `0.71`. Failing cases and what the seam returned go to stderr, and `-v` also lists passing cases.

**Why it falls short:** the shortfall comes mostly from the seam not yet matching its charter. The charter marks these gaps as "not yet in code", and the cases for them fail:
- **Owner:** a non-attendee owner is set to `None`, but the charter says to keep the owner as the notes give it. This fails 3 live cases and 1 scripted case.
- **Item cap:** the seam keeps only 10 items, but the charter says there is no cap. This fails one live case and one scripted case.
- **Rejected due date:** a date the code rejects looks the same as no date given, which the charter says must not happen. This fails 1 case.

That's 7 failures, 5 of them the owner and cap gaps. Fixing the code should lift the score to about 0.85–0.9.

**Model-side failures:** the other four failures come from the model:
- The model returned nothing for a "nobody has taken it" item.
- It treated a hypothetical as a commitment.
- It wrote the task "Tom Becker" for "in two weeks".
- It returned nothing for a January due date in a December meeting. I didn't dig into why, so I can't say whether that is the model or the seam.

I didn't change `seam.py` or its prompt. I expect those model-side cases to be flaky, so the score may vary a little between runs. I ran the full set only once, so I haven't measured that variation.