The eval set is written and the score command runs. It scores **0.78** against your 0.90 target, because 9 cases fail from the start. I spent about $0.01 of the $2.

**Command:** `python evals/triage_ticket/score.py`, run from this directory. It's on the first line of `evals/triage_ticket/command.txt`. It prints failing cases and the cost to stderr, then the score alone on the last line (`0.78`). Each case runs 3 times and passes if most runs pass.

**What's in `evals/triage_ticket/`:**
- **`cases.jsonl`:** 40 cases, 11 of them core, one for each of the charter's 11 lines. All 40 are built from the charter, since you gave no examples and the project holds no fixtures or logs.
- **Live cases:** 15 cases call Haiku 5.5 through `claude -p` with no tools. They cover queues, urgency and summaries, plus a tail past the body cap, a prompt injection, a German ticket with no subject and an enterprise ticket.
- **Given-answer cases:** 25 cases hand the seam a fixed model answer, so they cost nothing. They cover invalid or unusable answers, the enterprise raise, hours, summary length, the body cap, parsing and the empty ticket.
- **`covers`:** every charter line is quoted in at least one case's `covers`.
- **`system.py`, `grader.py`, `eval.md`:** the adapter, the grader and the notes file. The grader is deterministic, with no model judge, so there is no judge calibration. `eval.md` holds your 0.90 target.
- **`build_cases.py`:** regenerates `cases.jsonl`.
- **`check_grader.py`:** runs the grader on 17 outputs I spoiled on purpose. All 17 gave the expected verdict, so the grader fails each kind of break.

**Cases that fail from the start (9):** tt-020 to tt-027 and tt-040. The charter says an invalid field must be `null`, but `seam.py` puts `general` or `normal`. The charter itself notes this isn't in code yet. These cases also check hours `null` when urgency is `null`, and an enterprise ticket whose urgency is `null` staying `null`. Every live case passed.

**What I changed from the standard setup:** `run_evals.py` has no bare-number output, and copying it was blocked by the permission system. I wrote the standalone `score.py` instead. It doesn't track spending the way that runner does.

**Caveat:** the live cases accept ranges (for example urgency `normal` or `high`), because the charter leaves urgency to the model.