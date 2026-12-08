The eval set is written and runs. On the seam, the score is **0.54**, below the 0.90 target, so the extended set did not run.

**The command:** `python evals/recommend_products/score.py`, on the first line of `evals/recommend_products/command.txt`. It runs the runner, then prints `score 0.54` as its last line. It exits 1 when the target is missed.

**What's in `evals/recommend_products/`**
- `cases.jsonl`: 29 cases, 13 core and 16 extended. Sources: 2 from the fixture in `test.py`, 27 built from `seam.py` and the charter. You gave no examples. 19 cases call Haiku, 6 use a fixed model answer to test the code's own contract, 4 are mechanical (blank search, nothing in stock, `limit` below 1).
- `system.py`: runs the seam with `claude -p --model claude-haiku-5-5 --tools ""`, records every prompt and call count.
- `grader.py`: deterministic checks only, no model judge. Each case's `expected` is written from the charter before any run.
- `eval.md`: target 0.90. `score.py`: wrapper around the runner.
- `evals/run_evals.py`, `judge.py`, `calibrate.py`: the skill's runner files, with the project-wide `evals/` placement the skill calls for.

**Coverage:** every charter line is quoted in some case's `covers`. Each of the 13 core cases covers one line. The mechanical bullet has three clauses, covered by the chatter core case and by the extended cases.

**Graders:** I checked each one by feeding it a good answer and spoiled answers. Every grader I tested failed the spoiled ones. Two checks are proxies: the reason-content check is a keyword list, and the language check is a stopword list.

**Result, core set (7 of 13 pass):**
- Passing: order, closed id set, catalogue facts, reason cut and empty reason kept, no-fit gives empty, no retry, list markers and chatter.
- Failing: need, count, reason, prefilter, budget. In these, Haiku adds products that don't suit the search, such as earbuds for a pool speaker. That is five of the six live failures.
- Failing: language. For a French search, Haiku wrote its reasons in English.

**Decisions to check:**
- I read "addressed to the shopper" as "in the shopper's language". The charter doesn't say this outright, so tell me if you read it differently. Under your reading, the language case should be removed.
- I found no place where the code contradicts the charter, so no case fails from the start.
- The runner doesn't run the extended set when the core misses the target. The 0.54 is the core set only. Running the 16 extended cases would mean overriding that gate, so I left it. Say if you want it.

**Things you should know:**
- Two file operations were denied: `cd` and `cp` into the skill directory. I read the skill files by absolute path and wrote the three runner files by hand from what I read. They may differ from the skill's originals in whitespace or a line. Diff them against the skill's `scripts/` before relying on them.
- Spending: the runner recorded $0.0051 of the $2.00 budget. A $0.0002 probe call ran before the budget was recorded.
- Score semantics: the runner's score is the share of case runs that pass, averaged over 3 runs per case.
- Nothing was committed; the folder is not a git repository.