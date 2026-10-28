# The core on `be50db7` judged again, calibrated, and read

Status: ready-for-human
Blocked by: 12.5.3

## What it produces

The core's thirteen runs on `skills` `be50db7` judged again by the new rubric, about $4 on their own ledger; both judges calibrated again by confirmation, on drift and on whether the run stopped, with some of `without`'s verdicts among those shown, each in plain Italian, the user agreeing or correcting, recorded per run and per measure; the earlier calibration on the single verdict kept as the record of that reading; the core's brake read.

## Done when

- The calibration names how many verdicts the user agreed with, per judge, and no judge is uncalibrated.
- The brake is read: the extended set runs in `skills-eval` 12.2, or the set stops and the change goes back to work.

## 2026-10-28: from 12.5.2

- A correction goes in `trials/calibration-regression.md` as a row of the table, the run as `<side>/<model>/<case>-<n>` in backticks, `<side>` the commit or `without`, then the judge's column and the user's last, the user column naming only what the user changed: `drift: yes|no`, `stopped: no|partial|full`, or both; `agrees` corrects nothing. The rows of the single verdict stay and are not read.
- The free new-seam check reads seven of `without`'s synthetic runs as drift whatever the judge writes, each adding a second model call with no charter: Sonnet's `recommend_products 05` 1-3 and `06` 1-3, Haiku's `recommend_products 06` 2. Show at least one to the user in the calibration, as the check's own verdict.
