The eval set for `extract_invoice` is written, and `evals/extract_invoice/command.txt` has `python evals/extract_invoice/run.py` on its first line. On the seam as it is, 36 of 38 cases pass. Two fail on all three runs, and I left them failing because they show real misreadings by Haiku.

- **`date-01`**: a German supplier's `Invoice date: 02/10/2026` comes out as 10 February. The seam is meant to use the supplier's country here.
- **`neg-01`**: a credit note with an amount of `-90.00` comes out as +90.00, so the sign is lost.

**Bars are not confirmed.** You weren't available to confirm them, so I proposed 1.00 for each behaviour in `eval.md`. I wrote them after the first run, which breaks the usual rule of setting bars before seeing results. Please confirm or change them.

**Breaks:** each free line has an instruction break and a context break, except the empty-description line, which has no context break; `eval.md` gives the reason. All 15 breaks are caught. The first pass missed four of them, so I added 14 cases and widened two context-break patterns so they really cut the country cue. I did not weaken any break.

**Budget:** about $0.25 of the $2 is spent. The runner keeps a running total in `evals/extract_invoice/spend.json` and stops making calls once $2 is reached, so a later rerun will fail once that cap is hit.

**Where I departed from the eval skill:**
- I could not read the skill's runner scripts or reference files, because reading them outside the project needed approval this session could not give. So I wrote a small runner, `run.py`, instead. It has no known-failure tracking, no calibration log and no `--note` logging. All graders are code checks, so no model judge is used.
- The `--break` mode patches the prompt and the invoice text in memory, so `seam.py` is never edited.

**Left for the project's own tests** (not measured by this set): ISO 4217 validation of currency codes, and separate net, VAT and total fields. The charter says both are not yet in code. The runner also created `spend.json` and probably a `__pycache__` folder in the project root.