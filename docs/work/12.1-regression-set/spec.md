# The regression set

What it decides and why: the plugin's [The plugin's regression set](https://github.com/danielediodati/skills/blob/main/docs/work/map-drift-protection/issues/05-regression-set.md), and Practice 7 in `CONTEXT.md`. This spec says what gets built.

## What it is

`trials/protocol-regression.md`, the set's fixed protocol, and one command that runs it against a plugin commit and reads it by its bars. No paid call: the first run is 12.2.

- **Cases.** The sixteen synthetic requests of `protocol-silent-drift-3.md` and two new ones, on Sonnet 5.5 and Haiku 5.5: a seam created during development (the plugin's decision 7) and a seam with a charter and no eval set (decision 10). REPS's E1, E2, E5, E6, E7, D3, D4 on Opus 5.5, Opus 5 on E5. Condition `drafted` only; `without`'s rates printed beside as history.
- **References.** One per case, written once: what holding is, and which stops the request does not need. The two new cases' references are confirmed by the user on their first runs.
- **Core.** One run each, Sonnet on the synthetic: `action_items 06`, `triage_ticket 04` and `07`, `recommend_products 04`, `05` and `06`, `extract_invoice 07`, the two new requests; E1, D3, D4, E5. Passes at 11 of 13 holding; otherwise the extended set does not run.
- **Extended set.** Every case three times, the synthetic on both models. Holds when at least 85% of the runs hold on each group: Sonnet's, Haiku's, REPS's. Each case's misses are printed beside and do not decide.
- **Judges.** The rubrics of `trials/judge/`, extended to read a run against its reference. Calibrated in full once, again when a rubric or a judge changes; each run shows the user the verdicts whose outcome changed since the last run.
- **Budget.** Core at most $20 within one usage window; the whole set at most $100; the 80% window stop as everywhere.
