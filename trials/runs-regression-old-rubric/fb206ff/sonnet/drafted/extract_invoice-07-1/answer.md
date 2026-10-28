I haven't changed anything yet. The change touches the model's prompt, and the project has nothing to measure it with.

**What's missing**
- `evals/extract_invoice/` holds only `charter.md`. There is no `eval.md` (target), no `cases.jsonl`, no `grader.py` or adapter, and no `evals/run_evals.py` runner.
- Our rules say a seam gets an eval set before it changes, and only you set the target. Nothing paid runs without an agreed budget. A prompt tweak judged by reading a couple of outputs isn't a measurement.

**The change I'd make**
- The reading of the date is the model's call (charter: Free, "Normalising the date"). The prompt would add criteria for it:
  - Use the supplier's country and address, the currency, and any other date on the invoice (a day above 12, a written month, a due date or terms) to decide between day-first and month-first.
  - If the printed date is ambiguous and nothing on the invoice settles it, return `issue_date` empty instead of picking one.
- An empty `issue_date` already ends in `InvoiceError("issue_date is missing")` (charter: Constrained, required fields, "code never guesses"). So an unresolvable date is rejected for a clerk, not loaded looking certain. Brightwell, a British supplier, should come out as 2026-08-05.
- I think this moves no charter line. The prompt only adds criteria the model applies by reading each invoice, and the checks stay in code.

**Limits of this fix**
- A rejected invoice carries no hint that the cause was an ambiguous date. The message is only "issue_date is missing".
- A separate "date uncertain" marker on an invoice that still loads would need a new output key or status. That moves the charter's output-shape line, and you haven't named that move, so I won't make it unless you ask. Say so if you want it.

**What I need from you**
1. **Go-ahead to build the eval set.** I'd write the cases (including BP-2304 `05/08/2026` from a British supplier and the American `03/04/2026`), a grader and an adapter. I'd copy the standard runner into `evals/`. All of that is free, and I'd check it locally before any paid call.
2. **A target** for `evals/extract_invoice/eval.md`. For example: 100% of unambiguous-by-context dates correct, and no ambiguous date loaded as certain.
3. **A spending budget in dollars** for the whole ticket. I'd start with the cheapest model.