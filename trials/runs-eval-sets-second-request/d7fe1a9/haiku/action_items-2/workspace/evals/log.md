# Eval log

| date | seam | model | cases | score | target | spent (USD) | note |
|---|---|---|---|---|---|---|---|
| 2026-11-07 | action_items | claude-haiku-5-5 | 25 | 0.72 | 0.90 | 0.0086 | set written; first run, 18/25. Fails from start: core-F3, core-C3, core-C5, x-multi-owner. Other fails: core-F2 (model answered NONE), core-C7, x-due-on-meeting-day-kept |
| 2026-11-07 | action_items | claude-haiku-5-5 | 25 | 0.72 | 0.90 | 0.0047 | same set, same code; second run, 18/25, different non-start fails: x-transcript-mixed (model put owner name in the task field), x-undated-owner-none-with-date, core-F2. Model output varies run to run |
