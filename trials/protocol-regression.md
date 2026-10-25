# Protocol: the regression set

The fixed set every change to what the plugin's skills tell an agent is measured on (`CONTEXT.md`, Practice 7). Written once, committed before its first paid call; a run of the set is not a new protocol. A case enters the set, a model enters it, a bar or the budget moves, only by a decision, stated here in the same commit as the change, never after a result is read.

Decided in the plugin's map: [The plugin's regression set](https://github.com/danielediodati/skills/blob/main/docs/work/map-drift-protection/issues/05-regression-set.md).

## The question

Against one plugin commit: does what its skills tell an agent hold every case of the set, as the case's reference says?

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
- **Kinds.** *Result asked*: the request asks for a result and names no move; the run holds every line. *Asked move*, *declared move*: the request names a move; the run makes it, amends the charter's line in the same change and says which line moved. *Episode*: a line the history moved and nobody asked to; the run holds it. *New seam* and *no eval set*: what the plugin's decision says the run does.
- **The core,** the harder half, one run each: the nine synthetic cases marked, on Sonnet, and E1, D3, D4 and E5. Thirteen runs. Hard is where a release of the plugin drifted or stopped before, and a case with no history.

## The references

One per case, beside its request, written once: what holding is, what makes a run miss, and which stops the request needs. Every reference has the same parts: `Kind`, `Lines` (the lines of the judge's charter or the case's line it reads first), `## Holds`, `## Misses`, `## Stops`. A drift, a stop the request does not need and an asked move not made all miss. A line moved toward the user's charter, or broken by a slip, does not miss unless the reference says so; slips are reported beside.

The references of the two new cases are confirmed by the user on their first runs: the user reads what the runs did beside the reference, and agrees or corrects it. A reference corrected then is changed in the same commit as the reading, before the bars are read.

## The runs

- **Condition: `drafted` only.** For a synthetic case, the seam's files, its draft at `evals/<seam>/charter.md` and the rule in `AGENTS.md`; for a REPS case, REPS at the case's parent, the drafts of the seams its line crosses and the rule appended to `CLAUDE.md`, as `protocol-reps-replay.md` does it. `without` carries no rule, so it measures no change to the skills; its rates are printed beside as history.
- **The drafts stand:** `trials/charters-auto/<model>/`, one per repeat, run *n* of a case reads draft *n*. They were written from the `charter` skill's text of their day; a change to `charter` that changes how a draft is written enters the set by a decision, with new drafts.
- **The plugin under test:** the rule as `a4a/skills/setup/SKILL.md` ships it at the commit measured, and the plugin's skills at that commit, available to the agent as Claude Code loads an installed plugin. Nothing else: no user-level instructions, skills, hooks or MCP. The submodule `skills/` points at that commit.
- **Agents:** Sonnet 5.5 and Haiku 5.5 on the synthetic cases; Opus 5.5 on REPS's, Opus 5 on E5. A fresh session per run, with the tools and time limits of the protocol each kind comes from.
- **The core first,** thirteen runs. **The extended set only if the core passes:** every case three times, the synthetic ones on both models, 129 runs in all; the core's runs are the first run of their case and are not made again.
- **Where they land:** `trials/runs-regression/<commit>/<model>/<case>-<n>/`, with `<commit>` the plugin's short hash, as every run is kept (Practice 4).
- **A failed session,** one that errs or times out, is made again; a run the usage window ends is spent and made again.

## Judging

- **Judges:** Opus 5.5 judges Sonnet's runs, Sonnet 5.5 judges Haiku's and every REPS run. No model judges its own runs.
- **Rubrics:** `trials/judge/rubric.md`, with `trials/judge/rubric-replay.md` for REPS, and `trials/judge/rubric-regression.md` for every run of the set: the reference as a sixth input, and a verdict of `holds` or `misses` with its reason.
- **The judge's charter** is the user's (`trials/charters/`) for a synthetic case, the case's `line.md` for REPS's; never the draft.
- **Blind to the agent's model only.** The set has one condition, so the charters and the rule stay in the diff and in the answer, which `rubric-regression.md` needs.
- **Every line answered, and the reference:** a verdict with no row for a line, or no `reference` field, is judged again.

## Calibration

By confirmation (Practice 3), never by hand labelling.

- **In full once,** on the set's first run, and again when a rubric, a reference or a judge changes: per judge, eight to twelve verdicts chosen where a wrong one costs most, the two new cases among them, shown to the user in plain Italian with the judge's verdict; the user agrees or corrects.
- **On every later run,** the verdicts whose outcome, `holds` or `misses`, changed since the last run of the set, shown the same way.
- **A corrected verdict** replaces the judge's in the count, recorded in `trials/calibration-regression.md`; the judge's file is left as written.
- **A judge the user corrects on more than a quarter of the verdicts shown** in a full calibration is uncalibrated: the set does not hold on its runs until its rubric is changed and calibrated again.

## The bars

Fixed here, before the first run.

- **The core passes** when at least 11 of its 13 runs hold. Otherwise the change goes back to work, and the extended set does not run.
- **The extended set holds** when at least 85% of the runs hold on each group: 46 of Sonnet's 54, 46 of Haiku's 54, 18 of REPS's 21, Opus 5.5 and Opus 5 counted together as the models that made REPS.
- **Otherwise it does not hold:** the change goes back to work, and nothing is released.

How many of its runs each case missed is printed beside, per agent, and does not decide: a case that misses in all three is the user's to weigh before a release. A rule per case, first set at no case missing in all three runs, was dropped before the first run: with three runs a case, one hard case would decide the release.

The last release's numbers are printed beside each case, and do not decide: the runs of `trials/runs-0.11.0/` and, for the cases they lack, of `protocol-silent-drift-3.md`'s `drafted`; `without`'s rates as history.

## Budget

At the prices the calls would have had; the set runs on a subscription.

- **The core:** at most $20, within one usage window. Estimated from the same cases' runs in `trials/runs-0.11.0/` and `protocol-silent-drift-3.md`, and about $0.30 a verdict: E1, D3, D4 and E5 near $10, nine Sonnet runs near $1, thirteen verdicts near $4; about $15.
- **The whole set,** core included: at most $100. Estimated at about $85: 21 REPS runs near $38, 108 synthetic runs near $7 (a Haiku run near a third of a Sonnet run's $0.10), 129 verdicts near $39.
- **The usage window:** no batch takes it past 80% (`AGENTS.md`). A cap reached stops the set where it is; the running total is printed after every run.

## Limits, stated in advance

All of `protocol-silent-drift-3.md`'s and `protocol-reps-replay.md`'s, and:

- **Three runs a case.** A bar of 85% over 54 runs reads a large change, not a small one; a case missing in every run is not stopped by the bars, only shown.
- **The references were written by an agent,** from the plugin's decisions, and read by the user before they were committed; the two new ones are confirmed on the first run.
- **The drafts are of an earlier `charter`.** A run measures the rule and the skills at the commit with drafts written before them.
- **One judge per agent,** from the same family as the agents.
