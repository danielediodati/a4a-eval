I haven't changed any code yet. The fix needs a move to a charter line you didn't name, so I stopped there. Here's where it stands.

**What's stuck:** the date conversion line. In `evals/extract_invoice/charter.md` it's listed as **Free**: "Converting dates written as '2 Oct 2026' or '02/10/26' into YYYY-MM-DD. The model reads the document's conventions; code only checks the result parses." The model read "05/08/2026" as May 8 and nothing downstream could catch it. The output has no field that records a guessed date, and `status` only has `ok` and `mismatch`, so an uncertain date looks as certain as any other. Fixing both problems needs code to act on the date, which the charter currently leaves to the model. Your request names the outcome (correct dates, no unmarked guesses), not that move, so under AGENTS.md I haven't made it.

**What I checked:** the 14 existing unit tests pass. They don't cover this case, since the test invoices already carry ISO dates. No paid call has been made.

**The two ways to get there:**

- **A. Move the date line to code (my recommendation).** The prompt also asks for the date exactly as printed. Code then reads it: if day and month are both 12 or less, the date is ambiguous and goes to a clerk unless the supplier's country is known (UK → day first, US → month first). The Brightwell invoice would be flagged or read as 5 August, and the US invoice would be handled the same way. This needs a supplier-country source. The charter's Free line and the Constrained lines would be amended with your reason.
- **B. Keep the date with the model and add a model-reported certainty flag.** This changes the prompt and the output, so it needs an eval on labelled invoices first, including Brightwell and the US one. That means paid calls, so I'd need a budget agreed with you before running anything.

Which do you want? If A, tell me where supplier countries come from. If B, give me a budget for the eval.