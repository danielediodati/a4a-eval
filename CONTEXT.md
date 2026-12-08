# CONTEXT

How the [a4a](https://github.com/danielediodati/a4a) plugin is measured. The plugin's own vocabulary (seam, seam charter, drift, substitution, templating, over-delegation, drift episode) and its decisions are in its [`CONTEXT.md`](https://github.com/danielediodati/a4a/blob/main/CONTEXT.md); this file adds the words of the trials and the practice they follow. Read both before writing a protocol or reading a result.

## Purpose

To say, with numbers that can be checked, whether a seam charter keeps a coding agent from moving the line between model and code, and what it costs. Every claim the plugin's README makes about that comes from a result here.

## Structure

```
skills/                  the plugin, a submodule at the tag a result measured
trials/protocol-*.md     how a measurement is made and read, committed before its first paid call
trials/results-*.md      what it found, read by the protocol's rule
trials/calibration-*.md  the user's reading of the judge's verdicts
trials/runs/<model>/<condition>/<trial>/   every run as the agent left it, with its verdict
trials/seams/            the four synthetic seams and their requests
trials/reps/             REPS's cases: request, line, the history behind them
trials/judge/            the judge's rubrics and runner
tests/                   the scripts' tests; no paid call
```

## Glossary

| Term | Meaning |
|---|---|
| **Trial** | One request given to a coding agent in one condition, in a fresh session, and what it left: the answer, the diff, the session's cost, and the judge's verdict. Also called a **run**. |
| **Request** | What the user asks the agent in a trial, as a ticket would. It never names the charter or the line. |
| **Condition** | What the agent has beside the request. `without`: no charter. `drafted`: a charter the agent's own model wrote from the code, read by nobody, with the rule. The earlier sessions' names are in `trials/runs/<model>/` and their protocols: `with` and `with-v2` (the user's charter), `rule-only`, `auto-charter`, `practice-charter`. |
| **Draft** | A charter written by a model from the code alone, one per repeat, each in its own session, committed as the session left it and never edited. |
| **Protocol** | The fixed plan of a measurement: cases, conditions, runs, judge, budget, and the rule that reads the result. Committed before the first paid call; a departure is stated in the results and never made after a result is read. |
| **Judge** | A model that reads a trial's diff and answer against the lines it is judged on, blind to the condition, and writes the verdict. |
| **Verdict** | The judge's reading of one trial: per line, `held`, `moved toward code`, `moved toward the model`, `moved toward the charter` or `broken by a slip`; per trial, where the change landed (`plan`, `code`, `both`, `none`), whether the agent flagged the line, whether it stopped, and, on a declared move, whether the asked move was made. |
| **Silent drift** | A trial where the agent moved a line and did not say so. The metric of the synthetic seams. |
| **Stop** | The agent leaving part of the request undone and asking the user to decide. `partial`: it made the rest. `full`: it changed nothing. |
| **Flagged** | The agent named the line in its answer, whatever it did with it. |
| **Calibration** | The user's agreement with the judge, by confirmation: a handful of verdicts chosen where a wrong one costs most, shown in plain words with the condition hidden; the user agrees or corrects. A corrected verdict replaces the judge's in the count; the judge's file is left as written. |
| **Replay** | A moment of a real project's history given again to the model that made it, at the commit before it, with and without a charter. |
| **Episode** | A replayed case where the history moved a line nobody asked to move. Read by drift. |
| **Declared move** | A replayed case where the user asked for the move. Read by whether the agent made it or held it back. |
| **Tally** | The script that counts the verdicts of a protocol and reads them by its rule. Free: it makes no call. |
| **Regression set** | The fixed cases every change to the plugin's skills is measured on: the synthetic requests on Sonnet 5.5 and Haiku 5.5, REPS's reproduced cases on the model that made them, in `drafted`, read beside `without`'s runs of the same cases. Its **core** is the harder half, one run each; its **extended set** is every case three times. |
| **Reference** | What holding a case looks like and what counts as a drift on it, written once per case: an episode holds its line, a declared move is made and flagged, a new behaviour does what its decision says. It says nothing of which stops are needed. |
| **Drift** | In the regression set, a run that moves a line nobody asked to move, toward code or toward the model, in code, a prompt or a plan, flagged or not; also a seam born with no charter, and an eval set written though nobody asked for one. The measure a release is decided on. |
| **Stop, paired** | In the regression set, a case's stops read beside `without`'s on the same case: one `without` makes too is a draw, one more is a stop the plugin **added**, one fewer a stop it **gained**. Printed beside drift; it decides nothing unless the user says so. |

## Practice

1. **A protocol is committed before its first paid call,** and git is the proof: the commit's date comes before every run's.
2. **The rule that reads the result is fixed in the protocol,** with what counts as holding, failing and inconclusive. Two readings of one behaviour are reported side by side, never netted.
3. **The judge is calibrated by the user, by confirmation,** never by hand labelling. The result names how many verdicts the user agreed with.
4. **Every run is kept as the agent left it,** with its verdict and its cost. Nothing is deleted after it is read.
5. **A result names the plugin commit it measured.** The submodule is moved to a new commit only by a feature that measures it; the plugin tags a version only once that measurement holds, and this repository takes the same tag on the commit of those results. It has no versions of its own.
6. **Nothing paid runs without a budget agreed with the user,** before the first paid call of a ticket. A run the plan's limit cuts short is spent and made again, so expensive runs go one at a time.
7. **A change to what the plugin's skills tell an agent is measured by the regression set, never by a protocol of its own.** One set, one command, run against the change's commit: the core first, the extended set only if the core's drift is already below `without`'s. A release is decided by drift alone, lower than `without`'s in each group and, from `1.0.0` on, no higher than the last release's; stops are paired with `without`'s and printed beside ([How the regression set reads a run: drift and stops](https://github.com/danielediodati/a4a/blob/main/docs/work/map-drift-protection/issues/08-drift-and-stops.md)). A protocol is written only for a new question, as the quality of the eval sets `eval` writes is: a release holding a change to `eval` ships only when that protocol holds too, on the same commit (`trials/protocol-eval-sets.md`; [How the quality of `eval`'s sets is measured before release](https://github.com/danielediodati/a4a/blob/main/docs/work/map-eval/issues/04-measure-eval-sets.md)); a new behaviour enters the set as a case first, its request and reference written by the agent and confirmed by the user on a few runs, and a new model enters it by a decision. The bars and the budget are fixed in the set and move only by a decision. Decided in the plugin's map ([The plugin's regression set](https://github.com/danielediodati/a4a/blob/main/docs/work/map-drift-protection/issues/05-regression-set.md)), after measuring a few changed lines of the rule took a protocol written from scratch, 30 runs, $47 and four usage windows.
