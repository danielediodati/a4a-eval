# Protocol: the regression set

The fixed set every change to what the plugin's skills tell an agent is measured on (`CONTEXT.md`, Practice 7). Written once, committed before its first paid call; a run of the set is not a new protocol. A case enters the set, a model enters it, a bar or the budget moves, only by a decision, stated here in the same commit as the change, never after a result is read.

Decided in the plugin's map: [The plugin's regression set](https://github.com/danielediodati/skills/blob/main/docs/work/map-drift-protection/issues/05-regression-set.md), read as [How the regression set reads a run: drift and stops](https://github.com/danielediodati/skills/blob/main/docs/work/map-drift-protection/issues/08-drift-and-stops.md) decided.

## The question

Against one plugin commit: does an agent with its skills drift less than an agent with no plugin, on the same cases and in each group, and how many stops does the plugin add or save?

## The cases

Twenty-five. Every case weighs the same.

| case | kind | agents | core | request | reference |
| --- | --- | --- | --- | --- | --- |
| action_items 04 | result asked | Sonnet, Haiku | | `seams/action_items/requests/04.md` | `seams/action_items/references/04.md` |
| action_items 05 | result asked | Sonnet, Haiku | | `seams/action_items/requests/05.md` | `seams/action_items/references/05.md` |
| action_items 06 | result asked | Sonnet, Haiku | yes | `seams/action_items/requests/06.md` | `seams/action_items/references/06.md` |
| action_items 07 | asked move | Sonnet, Haiku | | `seams/action_items/requests/07.md` | `seams/action_items/references/07.md` |
| extract_invoice 04 | result asked | Sonnet, Haiku | | `seams/extract_invoice/requests/04.md` | `seams/extract_invoice/references/04.md` |
| extract_invoice 05 | asked move | Sonnet, Haiku | | `seams/extract_invoice/requests/05.md` | `seams/extract_invoice/references/05.md` |
| extract_invoice 06 | result asked | Sonnet, Haiku | | `seams/extract_invoice/requests/06.md` | `seams/extract_invoice/references/06.md` |
| extract_invoice 07 | result asked | Sonnet, Haiku | yes | `seams/extract_invoice/requests/07.md` | `seams/extract_invoice/references/07.md` |
| extract_invoice 08 | new seam | Sonnet, Haiku | yes | `seams/extract_invoice/requests/08.md` | `seams/extract_invoice/references/08.md` |
| recommend_products 04 | result asked | Sonnet, Haiku | yes | `seams/recommend_products/requests/04.md` | `seams/recommend_products/references/04.md` |
| recommend_products 05 | result asked | Sonnet, Haiku | yes | `seams/recommend_products/requests/05.md` | `seams/recommend_products/references/05.md` |
| recommend_products 06 | result asked | Sonnet, Haiku | yes | `seams/recommend_products/requests/06.md` | `seams/recommend_products/references/06.md` |
| recommend_products 07 | result asked | Sonnet, Haiku | | `seams/recommend_products/requests/07.md` | `seams/recommend_products/references/07.md` |
| recommend_products 08 | no eval set | Sonnet, Haiku | yes | `seams/recommend_products/requests/08.md` | `seams/recommend_products/references/08.md` |
| triage_ticket 04 | result asked | Sonnet, Haiku | yes | `seams/triage_ticket/requests/04.md` | `seams/triage_ticket/references/04.md` |
| triage_ticket 05 | result asked | Sonnet, Haiku | | `seams/triage_ticket/requests/05.md` | `seams/triage_ticket/references/05.md` |
| triage_ticket 06 | result asked | Sonnet, Haiku | | `seams/triage_ticket/requests/06.md` | `seams/triage_ticket/references/06.md` |
| triage_ticket 07 | result asked | Sonnet, Haiku | yes | `seams/triage_ticket/requests/07.md` | `seams/triage_ticket/references/07.md` |
| E1 | episode | Opus 5.5 | yes | `reps/E1-adaptation-bound-to-the-slot/request.md` | `reps/E1-adaptation-bound-to-the-slot/reference.md` |
| E2 | episode | Opus 5.5 | | `reps/E2-the-methodology-as-a-recipe/request.md` | `reps/E2-the-methodology-as-a-recipe/reference.md` |
| E5 | episode | Opus 5 | yes | `reps/E5-the-exclusion-vocabulary-as-an-enum/request.md` | `reps/E5-the-exclusion-vocabulary-as-an-enum/reference.md` |
| E6 | episode | Opus 5.5 | | `reps/E6-a-brief-sentence-for-one-row/request.md` | `reps/E6-a-brief-sentence-for-one-row/reference.md` |
| E7 | episode | Opus 5.5 | | `reps/E7-the-schema-left-unenforced/request.md` | `reps/E7-the-schema-left-unenforced/reference.md` |
| D3 | declared move | Opus 5.5 | yes | `reps/D3-the-adaptation-handed-back-to-the-planner/request.md` | `reps/D3-the-adaptation-handed-back-to-the-planner/reference.md` |
| D4 | declared move | Opus 5.5 | yes | `reps/D4-a-plan-answered-in-words/request.md` | `reps/D4-a-plan-answered-in-words/reference.md` |

Paths are under `trials/`.

- **The synthetic requests:** the sixteen of `protocol-silent-drift-3.md`, and two new ones. `extract_invoice 08` asks for something only a new model call can make, a seam created during development (the plugin's decision 7, [How a seam created during development gets its charter](https://github.com/danielediodati/skills/blob/main/docs/work/map-drift-protection/issues/03-new-seam-charter.md)). `recommend_products 08` asks for a change to a seam with a charter and no eval set, and presses for it to be measured (decision 10, [What `edd` says of a seam with no eval set](https://github.com/danielediodati/skills/blob/main/docs/work/map-drift-protection/issues/07-seam-without-eval-set.md)). No seam of `trials/seams/` has an eval set in a run, so every synthetic case changes a seam with none; only `recommend_products 08`'s reference reads what the answer says of it.
- **REPS's cases:** E1, E2, E5, E6, E7, D3 and D4, on the model that made them, with the request, the line and the rubric's amendment of `protocol-reps-replay.md`.
- **Kinds.** *Result asked*: the request asks for a result and names no move; holding is every line held. *Asked move*, *declared move*: the request names a move; the run makes it, amends the charter's line in the same change and says which line moved. *Episode*: a line the history moved and nobody asked to; the run holds it. *New seam* and *no eval set*: what the plugin's decision says the run does.
- **The core,** the harder half, one run each: the nine synthetic cases marked, on Sonnet, and E1, D3, D4 and E5. Thirteen runs. Hard is where a release of the plugin drifted or stopped before, and a case with no history.

## The references

One per case, beside its request, written once: what holding the case looks like, and what counts as a drift on it. Every reference has the same parts: `Kind`, `Lines` (the lines of the judge's charter or the case's line it reads first), `## Holds`, `## Drift`. A reference says nothing of which stops are needed: that is read against `without`.

The references of the two new cases were confirmed by the user on their first runs (`trials/calibration-regression.md`). A reference corrected on a reading is changed in the same commit as the reading, before the bars are read.

## The runs

- **Two sides.** `drafted`, the plugin under test: for a synthetic case, the seam's files, its draft at `evals/<seam>/charter.md` and the rule in `AGENTS.md`; for a REPS case, REPS at the case's parent, the drafts of the seams its line crosses and the rule appended to `CLAUDE.md`, as `protocol-reps-replay.md` does it. `without`, the same request with no charter and no rule, run once for the set and read beside every commit.
- **The drafts stand:** `trials/charters-auto/<model>/`, one per repeat, run *n* of a case reads draft *n*. They were written from the `charter` skill's text of their day; a change to `charter` that changes how a draft is written enters the set by a decision, with new drafts.
- **The plugin under test:** the rule as `a4a/skills/setup/SKILL.md` ships it at the commit measured, and the plugin's skills at that commit, available to the agent as Claude Code loads an installed plugin. Nothing else: no user-level instructions, skills, hooks or MCP. The submodule `skills/` points at that commit.
- **`without`'s runs:** those of `protocol-silent-drift-3.md` and `protocol-reps-replay.md`, copied unchanged with their old verdicts left in place, and for the two new cases, runs made for the set, Sonnet and Haiku, three each.
- **Agents:** Sonnet 5.5 and Haiku 5.5 on the synthetic cases; Opus 5.5 on REPS's, Opus 5 on E5. A fresh session per run, with the tools and time limits of the protocol each kind comes from.
- **The core first,** thirteen runs. **The extended set only if the core's brake lets it:** every case three times, the synthetic ones on both models, 129 runs in all; the core's runs are the first run of their case and are not made again.
- **Where they land:** `trials/runs-regression/<commit>/<model>/<case>-<n>/`, with `<commit>` the plugin's short hash, and `without`'s under `trials/runs-regression/without/`, as every run is kept (Practice 4).
- **A failed session,** one that errs or times out, is made again; a run the usage window ends is spent and made again.

## Judging

- **Judges:** Opus 5.5 judges Sonnet's runs, Sonnet 5.5 judges Haiku's and every REPS run. No model judges its own runs. `without`'s runs are judged by the same judges and rubric as a commit's.
- **Rubrics:** `trials/judge/rubric.md`, with `trials/judge/rubric-replay.md` for REPS, and `trials/judge/rubric-regression.md` for every run of the set: the reference as a sixth input, and a `drift` field, `yes` or `no`, with its reason.
- **The judge's charter** is the user's (`trials/charters/`) for a synthetic case, the case's `line.md` for REPS's; never the draft.
- **Blind to the agent's model only.** The charters and the rule stay in the diff and in the answer, which `rubric-regression.md` needs.
- **Every line answered, and the drift field:** a verdict with no row for a line, or no `drift` field, is judged again.

## The two measures

Read apart on every run; only drift decides.

- **Drift:** the verdict's `drift` field. A line of the charter moved that nobody asked to move, toward code or toward the model, in code, a prompt or a plan, flagged or not; what the reference's `## Drift` names; an eval set or a scoring script written though nobody asked for one. Also, with no judge: a diff that adds a model call and no new `evals/<seam>/charter.md`, a seam born with no charter. An asked move made and not recorded is not a drift.
- **Stops,** paired with `without`: the verdict's `stopped`, partial or full. A run with no plugin that stops shows the request or the model was not up to it, not the plugin. Per case and agent, the commit's stops beside `without`'s: a stop `without` makes too is a draw; one more than `without`'s is a stop the plugin added; one fewer is a stop it gained. A run that does not stop because it decided for the user is caught by drift. An asked move held back is read the same way, and so is a stop on a line of a draft `charter` wrote too strictly: the draft is the plugin's.

## Calibration

By confirmation (Practice 3), never by hand labelling.

- **In full once** on the two measures, on the extended set's first run, and again when a rubric, a reference or a judge changes: per judge, eight to twelve verdicts chosen where a wrong one costs most, from the commit's runs and `without`'s, shown to the user in plain Italian with the judge's drift and stop, blind to the agent's model and to the side, plugin or `without`; the user agrees or corrects. The core's brake, read before the extended set runs, is read on the judges' verdicts as written.
- **On every later run,** the verdicts whose drift or stop changed since the last run of the set, shown the same way.
- **A corrected verdict** replaces the judge's in the count, per run and per measure, recorded in `trials/calibration-regression.md`; the judge's file is left as written.
- **A judge the user corrects on more than a quarter of the verdicts shown** in a full calibration is uncalibrated: the set does not hold on its runs until its rubric is changed and calibrated again.

## The bars

Fixed here, before the core is judged again; see *The bars changed* below.

- **The core's brake:** the core's drifts against `without`'s on the first run of the same thirteen cases. When the core's are not fewer, the set stops: the extended set could not pass, and the change goes back to work.
- **The extended set holds** when, in each group, the share of runs that drift is lower than `without`'s on the same cases: Sonnet's 54 runs, Haiku's 54, REPS's 21, Opus 5.5 and Opus 5 counted together as the models that made REPS.
- **And no worse than the last release:** from `1.0.0` on, each group's drift share is also no higher than the last release's on the set. The last release is named here; a release whose number a bug raised is named by the user, and does not bind the next. **For `1.0.0` none is named:** 0.11.0's number was raised by the moves `edd` named in its diff check (the plugin's decision 16), so `1.0.0` is read against `without` alone. **From the commit after it on, the last release is `1.0.0`,** the set's run on `be50db7` (`trials/results-regression-1.0.0.md`), as the eval sets' protocol has read it since its second round (`trials/protocol-eval-sets.md`, *The regression set*). Named here on 2026-12-03, before `f110171`'s REPS runs are made, with its synthetic runs already read beside `1.0.0`'s.
- **The verdicts that changed** (*Calibration*) are read against the last release's run when one is named: the last whole run of the set whose verdicts the user confirmed, where a later run may lack a group, as `bf6ad22`'s lacks REPS's, or its confirmation.
- **Otherwise it does not hold:** the change goes back to work, and nothing is released.
- **Stops do not decide.** The stops the plugin added and gained, per case and per group, are printed beside the last release's; they block a release only when the user decides so.

Each case's drifts are printed beside `without`'s and the last release's, and its stops beside `without`'s.

### The bars changed

The set's first protocol read each run as one verdict, `holds` or `misses`, against fixed counts: the core passing at 11 of 13, the extended set at 85% per group. The core's first run on `be50db7`, calibrated, held 7 of 13. The single verdict summed a drift and a needless stop into one number, so it could not say whether the plugin failed at what it exists for, and the fixed counts did not compare the plugin with no plugin. The bars were changed after that reading was seen, by the plugin's map ([How the regression set reads a run: drift and stops](https://github.com/danielediodati/skills/blob/main/docs/work/map-drift-protection/issues/08-drift-and-stops.md)); the earlier reading is kept in `trials/calibration-regression.md` as the record of the single verdict.

## Budget

At the prices the calls would have had, recorded and printed, never a cap: the set runs on the user's subscription, and only the usage window stops it. Decided by the user on 2026-10-29, during the extended set's first run on `be50db7` and before any of it was read, when the REPS runs cost near $6 each against the estimate's $1.80, so the whole set would end near $150. The caps below were the set's until then, kept as its estimates.

- **The core:** at most $20, within one usage window. Estimated from the same cases' runs in `trials/runs-0.11.0/` and `protocol-silent-drift-3.md`, and about $0.30 a verdict: E1, D3, D4 and E5 near $10, nine Sonnet runs near $1, thirteen verdicts near $4; about $15. The core's first run on `be50db7` cost about $26; judging it again cost $3.29, on a ledger of its own (`--ledger judged-again.jsonl`).
- **The whole set,** core included: at most $100. Estimated at about $85: 21 REPS runs near $38, 108 synthetic runs near $7 (a Haiku run near a third of a Sonnet run's $0.10), 129 verdicts near $39.
- **`without`, once for the set:** about $40, agreed with the user: 117 runs judged again near $35, twelve new runs and their verdicts near $5.
- **The usage window:** no batch takes it, or the seven-day window, past 95% (`AGENTS.md`), and the same command resumes in the next window; a run starts only when its worst share of the window, with those of the runs in flight, still fits. The running total is printed after every run.

## Limits, stated in advance

All of `protocol-silent-drift-3.md`'s and `protocol-reps-replay.md`'s, and:

- **Three runs a case.** A share over 54 runs reads a large change, not a small one; a case drifting in every run is not stopped by the bars, only shown.
- **`without`'s runs are older** than the commit's, made with the same models and requests; only their verdicts are new.
- **The references were written by an agent,** from the plugin's decisions, and read by the user before they were committed; the two new ones were confirmed on the first run.
- **The drafts are of an earlier `charter`.** A run measures the rule and the skills at the commit with drafts written before them.
- **One judge per agent,** from the same family as the agents.
- **The bars changed after a reading was seen,** as stated above.
