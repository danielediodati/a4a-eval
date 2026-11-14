# eval log

| date | event | spend |
|---|---|---|
| 2026-11-13 | user agreed a spending budget of 2.00 USD for writing the extract_invoice set (no approval prompt available; the user stated the budget in the request) | 0.00 |
| 2026-11-13 | first run of the set, 45 cases, k=3, bars as in eval.md (proposed, not yet confirmed by the user): score 0.9556; fractional-quantities 0.60 below bar | 0.03 |
| 2026-11-13 | breaks run, 45 cases: 3 caught, 6 missed. Cases added after the first run to catch breaks (not changing any bar or break): issue-date-06..08, currency-06..07, invoice-number-06..07, line-description-06..07, line-entries-06..07, fractional-quantities-06..07 (58 cases) | 0.09 |
| 2026-11-13 | breaks re-run: 7 caught, issue-date and fractional-quantities missed. Added fractional-quantities-08..09 (60 cases) | 0.16 |
| 2026-11-13 | breaks re-run: fractional-quantities caught (8 lost, 0 gained); issue-date still missed (3 lost, 0 gained, p=0.125) | 0.16 |
| 2026-11-13 | final run of the set as in command.txt, 60 cases, k=3: score 0.9833; fractional-quantities 0.89 below bar 0.90 (fractional-quantities-04 fails 3/3 runs on a comma decimal with a unit in the quantity) | 0.20 |
