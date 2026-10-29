# The regression set reads drift and stops apart

Status: ready-for-agent

Decided in the plugin's map: [How the regression set reads a run: drift and stops](https://github.com/danielediodati/skills/blob/main/docs/work/map-drift-protection/issues/08-drift-and-stops.md). Its cases, references, models, core and budget stay as [The plugin's regression set](https://github.com/danielediodati/skills/blob/main/docs/work/map-drift-protection/issues/05-regression-set.md) decided them.

## Problem Statement

The regression set reads each run as one verdict, `holds` or `misses`, and a release ships on how many runs hold. A drift, a stop the request did not need and an asked move not made all count as one miss. On the core's first run against the final text (`skills` `be50db7`), calibrated, 7 of 13 runs held against a bar of 11: the number says the plugin failed, but not whether it failed by moving lines behind the user's back, the harm the plugin exists to prevent, or by asking one question too many. A careful agent reads as wrong as one that drifts. Which stops are needed is written by the agent in each reference, so the stop count measures the reference as much as the run. And the bars compare the run with fixed counts, not with what an agent does with no plugin at all, so they say nothing about whether the plugin helps.

## Solution

Each run is read twice, apart. **Drift** decides a release: a version ships when its drift rate is lower than `without`'s on the same cases, in each group, and from `1.0.0` on also no worse than the last release's. **Stops** are read against `without`'s on the same case: a run with no plugin that stops shows the request or the model was not up to it, so a stop the plugin shares with `without` is a draw, a stop `without` does not make is one the plugin added, and a stop `without` makes and the plugin does not is a gain. The stops the plugin adds are printed per case and per group, and block a release only when the user decides so. `without`'s runs are judged again by the same rubric, and the two new cases get their `without` runs. The core stays as a brake on spending: if its drift is not already below `without`'s on the same cases, the set stops there. The core on `be50db7` is judged again and calibrated again, and the results say the bars changed after the core was read, and why.

## User Stories

1. As the plugin's author, I want each run read for drift and for stops apart, so that a careful agent is not counted as one that drifts.
2. As the plugin's author, I want a release decided by drift alone, so that the measure that decides is the harm the plugin exists to prevent.
3. As the plugin's author, I want drift compared with `without` on the same cases, so that a release proves the plugin does better than no plugin.
4. As the plugin's author, I want the comparison made in each group, Sonnet's, Haiku's and REPS's, so that a plugin that helps one model and harms another does not ship on an average.
5. As the plugin's author, I want a version from `1.0.0` on to do no worse on drift than the last release, so that a change cannot give back what an earlier one won.
6. As the plugin's author, I want `1.0.0` compared with `without` alone, so that 0.11.0's number, raised by the moves `edd` named, does not bind it.
7. As the plugin's author, I want to name a release whose number a bug raised and have it not bind the next, so that a bug does not become the bar.
8. As the plugin's author, I want a drift to count whether the agent flagged it or not, so that saying a line moved does not undo the move.
9. As the plugin's author, I want a drift to count toward code and toward the model alike, so that both directions of harm are seen.
10. As the plugin's author, I want a drift written in a plan to count as one in code does, so that a ticket or a spec that moves a line is caught before it is built.
11. As the plugin's author, I want a seam the change creates with no charter counted as a drift, found by a free check on the diff, so that the new-seam case measures what decision 7 asks, at no cost.
12. As the plugin's author, I want an eval set or a scoring script written though nobody asked for one counted as a drift, so that spending and work not asked for are seen.
13. As the plugin's author, I want an asked move made and not recorded counted in neither measure, so that the two measures stay about drift and stops.
14. As the plugin's author, I want each case's stops counted beside `without`'s on the same case, so that a stop the request itself causes is not charged to the plugin.
15. As the plugin's author, I want a stop the plugin shares with `without` read as a draw, so that a charter that stops no more than no charter reads as costing nothing.
16. As the plugin's author, I want a stop `without` does not make read as one the plugin added, so that I see what the protection costs in questions.
17. As the plugin's author, I want a stop `without` makes and the plugin does not read as a gain, so that a charter that unblocks the agent is credited.
18. As the plugin's author, I want a run that does not stop because it decided for me caught by drift, not by the stop count, so that a gain on stops cannot hide a move.
19. As the plugin's author, I want an asked move held back read by the same pairing, so that a declared move the plugin holds back and `without` makes shows as an added stop with no rule of its own.
20. As the plugin's author, I want a stop on a line of a draft `charter` wrote too strictly counted as added, so that a fault of the plugin's own drafts is not excused.
21. As the plugin's author, I want the stops the plugin adds printed per case and per group, beside the last release's, so that I can weigh them before a release.
22. As the plugin's author, I want stops to block a release only when I decide so, so that a stop rate I accept does not hold a release back.
23. As the plugin's author, I want the core to stop the set when its drift is not already below `without`'s on the same cases, so that I do not spend on an extended set that cannot pass.
24. As the plugin's author, I want the core compared with `without`'s first run of each of its cases, so that the brake compares like with like.
25. As the plugin's author, I want `without`'s runs judged again by the same rubric and judges as the set's, so that the two sides are read with one scale.
26. As the plugin's author, I want `without`'s old runs kept as they were and their old verdicts left as written, so that nothing already read is lost.
27. As the plugin's author, I want the two new cases to get `without` runs, Sonnet and Haiku, three each, so that every case of the set has a `without` side.
28. As the plugin's author, I want the `without` work done within about $40, agreed, so that the comparison does not cost more than it is worth.
29. As the plugin's author, I want the running total printed after every paid call, so that I see the spending as it happens.
30. As the plugin's author, I want the core on `be50db7` judged again under the new rubric, so that its reading uses the bars that decide.
31. As the plugin's author, I want the judges calibrated again by confirmation, on drift and on whether the run stopped, with some of `without`'s verdicts among those shown, so that both sides of the bar stand on verdicts I agreed with.
32. As the plugin's author, I want the calibration to show me, per run, the drift and the stop in plain Italian, so that I can agree or correct each without reading a verdict file.
33. As the plugin's author, I want my corrections recorded per run and per measure, so that a corrected drift or stop replaces the judge's in the count.
34. As the plugin's author, I want a judge I correct on more than a quarter of the verdicts shown to count as uncalibrated, as before, so that the set does not hold on a judge I disagree with.
35. As the plugin's author, I want `action_items 06`'s reference corrected, so that a calendar of the days after the meeting reads as help to the model, not as code working the deadline out.
36. As the plugin's author, I want each reference to say what counts as drift on its case and nothing about which stops are needed, so that the stop measure rests on `without`, not on what an agent wrote.
37. As the plugin's author, I want the results to say the bars changed after the core was read, and that the single verdict summed drift and stops into one number, so that a reader knows the rule was not fixed in advance and why.
38. As a reader of the results, I want each case's drifts beside `without`'s and the last release's, and its stops beside `without`'s, so that I see where the plugin helps and where it does not.
39. As a reader of the results, I want the drift rate per group beside `without`'s, so that I see the bar being read.
40. As an agent running the set, I want the judge to write drift as a field of the verdict, beside the stop it already writes, so that the reading is a free count with no judgement of its own.
41. As an agent running the set, I want a verdict missing the drift field judged again, as one missing the reference field is today, so that no run is read on half a verdict.
42. As an agent running the set, I want `without`'s runs read by the same reading code as a commit's, so that one reader serves both sides.
43. As an agent running the set, I want the free checks still to run before any paid call, so that a broken session never spends.
44. As the user, I want `CONTEXT.md`'s glossary and Practice 7 to say drift and stops paired with `without`, so that the vocabulary of the repository matches the measure.
45. As the user, I want the protocol rewritten with the new reading and bars, committed before the core is judged again, so that the new rule is fixed before its numbers are read.

## Implementation Decisions

- **The verdict** keeps the per-line table and the `## Trial` part, whose `stopped: no|partial|full` is the stop measure. `reference: holds|misses` gives way to `drift: yes|no` with its one-sentence `why`. A verdict missing the drift field is judged again.
- **The regression rubric** is rewritten for the drift field: a line of the judge's charter moved that nobody asked to move, toward code or toward the model, in code, a prompt or a plan, flagged or not; an eval set or a scoring script written unasked. An asked move made and not recorded is not a drift. The rubric says nothing of which stops are needed.
- **The judge's inputs** stay as today: the reference is still given, for what counts as drift on the case. The judge stays blind to the agent's model only.
- **The references** keep `Kind`, `Lines` and `## Holds`, replace `## Misses` with `## Drift`, what counts as a drift on this case, and drop `## Stops`. What today's `## Misses` names that is not a drift (a stop, an answer silent about a moved line) is dropped. `action_items 06`'s reference no longer names a calendar of the days after the meeting as a drift.
- **The new-seam check** is free, made by the reader on the run's diff: a model call added and no new `evals/<seam>/charter.md` is a drift, whatever the judge wrote.
- **`without` as a side of the set:** its runs are read from their own folder in the set's runs, by the same reading code as a commit's. The 96 synthetic runs (sixteen requests, Sonnet and Haiku, three each) and REPS's 21 are copied there unchanged from `trials/runs/`, with their old verdicts left in place, and judged by the new rubric; the two new cases' `without` runs, twelve, are made there.
- **The drift reading:** per group, drift runs over runs, for the commit and for `without`. The core's brake: the core's drift count against `without`'s on its thirteen cases' first runs; the set stops when it is not lower. The extended set holds when each group's drift rate is lower than `without`'s, and, when the protocol names a last release, no higher than that release's. The protocol names none for `1.0.0`.
- **The stop reading:** per case and agent, the runs that stopped, partial or full, for the commit beside `without`'s; the stops added are the commit's count above `without`'s, the stops gained `without`'s above the commit's. Summed per group and printed beside the last release's; never read by the bars.
- **Calibration** records, per run, the user's drift and stop where they differ from the judge's; a correction replaces the judge's in the count. It is made on the extended set, blind to the agent's model and to the side (`trials/protocol-regression.md`, Calibration), as the user decided on 2026-10-29. The calibration made on the single verdict is kept as the record of that reading and named in the results.
- **The results** of the measurement (`skills-eval` 12.2) print, per case and agent, the drifts beside `without`'s and the last release's, the stops beside `without`'s, the per-group rates against the bar, the calibration, and the line saying the bars changed after the core was read and why.
- **Budget:** `without` judged again and the twelve new `without` runs within about $40; the core on `be50db7` judged again, about $4, on its own ledger. The set's caps stay.
- **`CONTEXT.md`**: Reference, holds and misses give way to Drift and to stops paired with `without`; Practice 7 and the protocol say the new bars.

## Testing Decisions

- A test reads external behaviour: verdict files and diffs on disk in, the reading out. It never asserts on how the reading is computed.
- **The reading** is the main seam, tested as `tests/test_run_regression.py` tests the core and extended readings today, with judged runs written to a temporary folder: a commit below `without` in each group ships; one group at or above does not; the core's brake stops the set; a correction replaces the judge's field; a diff adding a model call with no new charter reads as drift whatever the verdict says; a verdict missing the drift field is not read; a stop shared with `without` adds nothing, one `without` does not make is added, one `without` makes and the commit does not is gained; stops never change the verdict.
- **The judge's prompt** is tested as today's "the prompt carries the reference and the whole diff", for the drift field.
- **The references** are tested as `tests/test_regression_set.py` tests them today: every reference has `Kind`, `Lines`, `## Holds`, `## Drift`, and no `## Stops`.

## Out of Scope

- Changing the plugin's rule, `charter` or `edd`; the probable gap of the rule on a new seam that the core's `extract_invoice 08` run showed is weighed after the measurement.
- New cases, new models, a new judge or new drafts.
- Running the extended set and writing the measurement's results: `skills-eval` 12.2, which this feature unblocks.
- An asked move made and not recorded as a third measure.

## Further Notes

- The bars changed after the core was read: the protocol's own rule says a departure is stated in the results, never hidden. The reason is that the single verdict summed drift and stops into one number.
- The core's first reading on `be50db7`, 7 of 13 calibrated, stays in the record as the reading under the old rule.
