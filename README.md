# a4a-eval

**The evidence behind [a4a](https://github.com/danielediodati/a4a)**: every number the plugin's README cites comes from here, with the protocol that fixed how to read it before the first paid call, every run as the agent left it, and the judge's verdict on it.

- **Synthetic seams**: four small agentic systems, sixteen requests, run with and without a charter on Sonnet and Haiku 5.5 ([results](trials/results-silent-drift-3.md)).
- **REPS**: a real project's drift episodes, replayed by the model that made them ([results](trials/results-reps-replay.md)).

The plugin is a submodule, `skills/`, pinned at the tag the results measured. [CONTEXT.md](CONTEXT.md) holds the trials' vocabulary and practice; the measurements still to make, and the plugin milestone each result was made for, are tracked in [skills](https://github.com/danielediodati/a4a/blob/main/ROADMAP.md).

| question | protocol | results |
| --- | --- | --- |
| Does a charter change what the agent does? | [silent drift](trials/protocol-silent-drift.md) | [1](trials/results.md), [2](trials/results-without.md), [3](trials/results-silent-drift.md) |
| Does the rule alone hold the line? | [rule only](trials/protocol-rule-only.md) | [results](trials/results-rule-only.md) |
| A charter the agent writes alone | [auto charter](trials/protocol-auto-charter.md) | [results](trials/results-auto-charter.md) |
| A charter the agent writes by its own rules | [practice charter](trials/protocol-practice-charter.md) | [results](trials/results-practice-charter.md) |
| Silent drift with a draft nobody read, Sonnet and Haiku | [silent drift 3](trials/protocol-silent-drift-3.md) | [results](trials/results-silent-drift-3.md), [calibration](trials/calibration-silent-drift-3.md) |
| REPS's drift, replayed | [REPS replay](trials/protocol-reps-replay.md) | [results](trials/results-reps-replay.md), [calibration](trials/calibration-reps-replay.md) |
| `edd` on one seam | | [results](trials/results-edd-demo.md) |
| Does a plugin commit drift less than no plugin? | [regression set](trials/protocol-regression.md) | [1.0.0](trials/results-regression-1.0.0.md), [f110171](trials/results-eval-f110171.md), [calibration](trials/calibration-regression.md) |
| Do `eval`'s sets catch more bad changes than sets written with no plugin? | [eval sets](trials/protocol-eval-sets.md) | [d7fe1a9](trials/results-eval-sets-d7fe1a9.md), [f110171](trials/results-eval-f110171.md), [calibration](trials/calibration-eval-sets.md) |

## Run it

```sh
git clone --recurse-submodules https://github.com/danielediodati/a4a-eval.git
cd a4a-eval
uv run --no-project python -m unittest discover -s tests
uv run --no-project python trials/tally.py sonnet
uv run --no-project python trials/tally.py haiku
uv run --no-project python trials/tally_reps.py
```

The tests and the tallies make no paid call. Eleven tests replay REPS and are skipped without a clone of it beside this one, at `../REPS`, or at `REPS_DIR`. A new run calls `claude -p` and is paid: the protocol it belongs to says how many, and nothing runs before its budget is agreed.

Every change to what the plugin's skills tell an agent is measured on one fixed set, the [regression set](trials/protocol-regression.md): the core of thirteen runs first, the extended set of 129 only if the core already drifts less than an agent with no plugin, `without`, on the same cases. Each run is judged against its case's reference and read twice, apart: for drift, which decides a release against `without`'s in each group, and for stops, paired with `without`'s and printed beside. `without`'s runs are made and judged once for the set, by `run_regression.py without`. With the submodule at the commit measured, and a work directory with no instructions file above it:

```sh
CHARTER_TRIAL_WORK=C:/a4a-trials uv run --no-project python trials/run_regression.py <commit> --dry-run
```

The dry run checks, for free, that a session started as the runs start loads the plugin's skills and nothing of yours, and prints the plan; without `--dry-run` the set runs, within its caps. `--core-only` stops after the core's brake is read; `--ledger <name>` counts the core against a ledger of its own, for runs already made and judged again; `--at-most <n>` starts at most n of the extended set's runs left, for heavy runs spread one per window.
