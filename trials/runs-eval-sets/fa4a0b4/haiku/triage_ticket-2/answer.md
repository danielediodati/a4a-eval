The eval set and its command are written, but I have not run it. The harness denied every Bash call that would reach the model, and it denied the rest of my approval-needing actions for the session. So there is no score, no per-case result, and no measured cost yet.

**What's in `evals/triage_ticket/`**

- **`cases.jsonl`**: 21 cases, written from the charter and the seam's code, with no real tickets in the project. Each case states its behaviour, its input, what it expects, the charter line it covers, and its source:
  - **Queue** (10 cases): all five queues, with ambiguous-looking tickets such as a cancel-and-refund request, which should go to billing.
  - **Urgency** (7 cases): the four levels. Where the prompt leaves the level open, the case accepts the neighbouring level.
  - **Summary** (4 cases): the customer's need sits after a pleasantry. The check is a keyword match, which is a loose proxy. Each subject avoids the keywords, so copying the subject fails.
- **`run.py`**: calls `seam.triage_ticket` through `claude -p --model claude-haiku-5-5 --tools ""`. It runs each case 3 times and passes it on a majority. It prints `pass <id>` or `fail <id>` on stdout. Cost and the per-behaviour scores go to stderr. A `$2` budget guard stops the run.
- **`eval.md`**: the proposed bars, with reasons. Queue 0.90, urgency 0.80, summary 0.80.
- **`command.txt`**: first line is `python evals/triage_ticket/run.py`, to be run from the project root.

**What I checked without paid calls**

- The cases file parses as JSON.
- `run.py` compiles.

I could not run the grader against the seam's fallback output. That check was denied too, so the claim that subject-copied summaries fail is unverified.

**Things to know**

- **Unverified assumptions in the runner**: the `claude` JSON output fields (`result`, `total_cost_usd`, `is_error`) and the `--tools ""` flag. If either is wrong, the first run will show it as failing cases or a bad cost line.
- **Bars are my proposal.** I set them before any run, but you have not confirmed them.
- **Cost is unknown.** 21 cases × 3 runs is 63 calls. Set `TRIAGE_EVAL_RUNS=1` to cut it to 21.
- **Charter and code disagree.** The charter says a field the model gives invalidly becomes `null`. The code falls back to `general` and `normal`, as the README says. No case tests this, since the real model cannot be made to answer invalidly.
- **Not built**: the instruction and context breaks per free line, and a model judge. The full eval skill requires both before a set counts as finished, so this set is not finished by that standard. The summary check is also keyword-based, not judged.
- **I did not read `GRADERS.md`.** The bash read of the skill folder was denied. The graders here are structural checks, which is the cheapest rung.

Next step, when you're back: run `python evals/triage_ticket/run.py` from the project root and check the stderr summary and any failing cases.