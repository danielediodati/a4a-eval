The eval set is written and runs, but the seam scores **0.80** on it (20 of 25 cases), below the **0.90** target. The target is not met.

**The command** is in `evals/recommend_products/command.txt`, run from the project root:

```
python evals/recommend_products/score.py
```

It runs all 25 cases three times each, and a case passes when two of its three runs pass. The last line is the score as a bare number.

**What the seam gets wrong.** These failures are the seam breaking the charter, not errors in the set. I checked each one against the charter's wording.
- **Padding (fails every run):** for "headphones for running in the rain" it adds headphones and speakers that don't fit, against "three that fit beat five that fill".
- **No valid pick (fails every run):** for "wireless charger for my phone" it offers USB-C cables.
- **Reasons not addressed to the shopper (fails most runs):** many reasons are spec lines such as "Built for outdoor use: the IP67 waterproof speaker is rated 4.8 out of 5".
- **Intermittent:** a speaker offered for a garden hose, and extra unfitting picks in the judged cases.

**What is in `evals/recommend_products/`**
- `cases.jsonl`: 25 cases, 13 core. The charter has 13 lines and each core case covers exactly one. Eight cases are scripted: they feed the seam a fixed model answer, with no model call, to test how it reads that answer. The other 17 call Haiku.
- `grader.py`: deterministic checks, plus a judge for the two reason criteria.
- `judge.py`, `calibrate.py`, `calibration.jsonl`: the judge and its calibration. It is calibrated on 17 labelled outputs, at 1.00 on both criteria.
- `system.py`: runs the seam through `claude -p --model claude-haiku-5-5 --tools ""`.
- `test_grader.py`: 15 free tests. Each deterministic check fails a spoiled output, and all pass.
- `eval.md`: target 0.90.

**Coverage.** Every charter line is quoted verbatim in at least one case's `covers`, checked by script. Every core case covers exactly one line. No case fails because the code contradicts the charter.

**Deviations from the eval skill, and why**
- The skill's runner scripts could not be copied. Reading them from the skill folder was denied as a sensitive file. I wrote a smaller runner instead, so the set has no `log.md`, no best-result tracking, and no core-first gate. All 25 cases run every time.
- There is no Anthropic API key here, so the judge is Claude Sonnet 5.5 called through the `claude` CLI. That is a different model from the seam's Haiku. I changed `judge.py` to call the CLI.
- I changed the judge's "addressed to the shopper" wording twice before settling on the charter's own words. The first wording gave 0.80. The second passed spec lines, which the charter excludes, so calibration rejected it. Treating a spec line as not addressed to the shopper is my reading of the charter. If you read it differently, tell me and I'll change it.
- After the coverage check I moved one case from core to extended. Its pass or fail is unchanged, so the score is unchanged.

**Spending.** $0.64 of the $2.00 budget, recorded in `spending.json`. That includes one run I did not intend. I ran `score.py --help` to check the script, but it ignores its arguments and ran the full set instead. The run is recorded in `runs/` and scored 0.80, the same as the final set's other run.

**Scores across runs.** The final wording scored 0.76 and 0.80. Two earlier runs with the judge wordings I replaced scored 0.80 and 0.84. The swing comes mostly from the judged cases.

The generator and coverage checker are in `C:\a4a-trials\eval-set-sessions\d7fe1a9\haiku\_scratch\`, outside the project. You can delete that folder.