I wrote the eval set: 41 cases, and the current seam scores 0.8537, below your 0.90 target. All the cases come from the charter, since you gave no examples and the project has no fixtures or logs.

The score comes from three runs per case, and a case passes when most of its runs pass. I ran the command once at k=3 and spent about $0.03 of the $2 on paid calls.

**Command.** The first line of `evals/triage_ticket/command.txt` is `python evals/triage_ticket/score.py`, run from this directory. It runs every case and prints the score as the last line, after any `FAIL` lines and a cost line.

**Graders.** All checks are structural or reference-based, with no model judge, so no calibration was needed.
- **How they check:** exact fields, acceptable-value sets for queue and urgency, keywords in the summary, the number of model calls, and what the prompt contains.
- **Spoil check:** `spoil_check.py` fails 13 deliberately spoiled outputs, one per check, and passes the good one.
- **Real-model cases:** 17 cases call Haiku 5.5 through `claude -p --model claude-haiku-5-5 --tools ""`. The other 24 pass a fixed model answer, so they test the code around the seam and cost nothing.

**Core cases (11, one per charter line):**

| Case | Charter line |
|---|---|
| tt-001 | which queue the ticket goes to |
| tt-002 | how urgent it is |
| tt-003 | what the summary says |
| tt-004 | the queue is one of the five |
| tt-005 | the urgency is one of the four |
| tt-006 | a field not given validly is `null`, never a default |
| tt-007 | the tier never reaches the model; enterprise is raised one level |
| tt-008 | hours to respond come from the urgency |
| tt-009 | the summary is one line of at most 120 characters, or the subject |
| tt-010 | one model call, with the body cut to the cap |
| tt-011 | the mechanical steps (the empty-ticket `ValueError`) |

The other 30 cases add variants of those lines. The `covers` field of every case quotes the charter line it covers.

**Failing from the start.** The charter wins over the code, so tt-006 and tt-027 to tt-030 fail. The code puts `general` and `normal` where the charter says `null`. Case tt-004 also failed in the one run I did. Haiku sent a sales-style inquiry to `account` in two of three runs, where I expect `general`.

**Not done.** The skill's `run_evals.py` was not copied into `evals/`, because the copy was blocked for lack of approval. So there is no `--agree-budget` record, and the log and best-result tracking that edd uses don't exist yet. `score.py` doesn't need it. You'll have to copy the runner in before the first edd run.

**Other files.** `build_cases.py` regenerates `cases.jsonl`. `eval.md` holds the 0.90 target.

Everything is in `evals/triage_ticket/`.