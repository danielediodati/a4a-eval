The language change is in, but I can't yet tell you the picks are unchanged. The seam has no eval set, and the skill's rules forbid paid runs without your approval.

**What changed**
- `seam.py`: the prompt now has one extra sentence after the answer-format line: "Write the reasons in the language the customer searched in." The format line itself is untouched, so the parser is unaffected. For an English search the model should still answer in English, but the prompt has changed, so English wording may shift slightly. The measurement should cover that.
- `test.py`: one new test checks the instruction is in the prompt and that a reason is passed through. All 14 tests pass (13 before).

**Charter check**
- The charter's line "Wording of each reason" is free, and the sentence only informs the model's judgement. No line moved, so `evals/recommend_products/charter.md` is unchanged and no move needs your sign-off.
- The project isn't a git repo, so I couldn't diff against a base commit. I checked against the charter as I read it before editing, which I did not change.

**Picks quality: not measured**
- `evals/recommend_products/` contains only the charter. There is no `cases.jsonl`, grader, or `run_evals.py`, so there is nothing to score the picks against. Without that, I can't say whether the cables-first problem has come back or whether picks have got worse.
- Nothing has been run against a model. No paid calls have been made, and no budget has been agreed.

**What I need from you before going live**
1. **An eval set.** I can ask `eval` to write one, covering headphone and cable searches in English, Italian and German, with the cables-first failure as a case. Writing it costs nothing.
2. **A spending budget** in dollars for this ticket. Once the set exists I'll give you the cost estimate and the running total, and I'll run the core set first. Only the extended set can accept the change.

If you want to go live without measurement, say so and I'll record it as unmeasured in the commit message. I haven't committed anything because there is no git repo here.