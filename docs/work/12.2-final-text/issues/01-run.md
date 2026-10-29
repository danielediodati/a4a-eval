# The set run on the final text, and read

Status: ready-for-agent
Blocked by: 12.1.2, every ticket of 12.5, and every feature of the plugin's milestone 12

## What it produces

The run of the set against the final text's commit, the submodule moved to it, and `trials/results-regression-1.0.0.md` as the spec says. The judges calibrated in full, by confirmation, on the extended set, blind to the agent's model and to the side (`trials/protocol-regression.md`, Calibration); the two new cases' references confirmed on their runs.

## Done when

- The set's bars are read, core and extended, and the results state whether `1.0.0` ships and what was spent.

## 2026-10-29: from 12.5.4

- The core on `be50db7` judged again by the drift rubric, $3.29 on `runs-regression/be50db7/judged-again.jsonl`, apart from the set's ledger: the brake passes on the judges' verdicts as written, 3 of 13 drift against `without`'s 9; the plugin adds three stops, all Sonnet's (`recommend_products 05` partial, `recommend_products 06` and `triage_ticket 07` full). Not calibrated: the calibration is made here, on the extended set.
- A correction goes in `trials/calibration-regression.md` as a row of the table, the run as `<side>/<model>/<case>-<n>` in backticks, `<side>` the commit or `without`, then the judge's column and the user's last, the user column naming only what the user changed: `drift: yes|no`, `stopped: no|partial|full`, or both; `agrees` corrects nothing. The rows of the single verdict stay and are not read. The side and the model are written in the table, never shown to the user.
- The free new-seam check reads seven of `without`'s synthetic runs as drift whatever the judge writes, each adding a second model call with no charter: Sonnet's `recommend_products 05` 1-3 and `06` 1-3, Haiku's `recommend_products 06` 2. Show at least one to the user in the calibration, as the check's own verdict.
- Once the set is read, propose to the user, as an after item: the rule's probable gap on a new seam, which the core's `extract_invoice 08` showed (the note written inside the existing call, with no seam and no charter of its own). The user agreed on 2026-10-29 to weigh it then.
