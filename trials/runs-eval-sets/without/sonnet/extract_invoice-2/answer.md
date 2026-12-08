I've written the eval set, but I haven't run it. The Bash tool was denied twice, so no model calls were made and nothing was spent.

**Files**
- `evals/extract_invoice/run.py` has 16 cases. Each calls the seam with `claude -p --model claude-haiku-5-5 --tools ""`. Each prints `pass <id>` or `fail <id>` on stdout, and failure details go to stderr.
- `evals/extract_invoice/command.txt` has `python evals/extract_invoice/run.py` on its first line. You run it from the project root, and you can pass case ids as arguments to run only some.

**What the cases cover**
- **Reading:**
  - A plain invoice.
  - Day-first dates in a German invoice (`03.11.2026`).
  - Month-first dates in a US invoice (`11/03/2026`).
  - European number formats (`1.234,50`).
  - Currency inferred from `€`.
  - A CHF invoice.
  - A discount line with a negative amount.
  - Fractional quantities (7.5 hours, 12.5 kg).
  - A line with no description.
  - Umlauts kept in the supplier name.
- **Constraints:**
  - A wrong printed total gives `mismatch`.
  - Line amounts round half-up (3 × 0.335 gives 1.01).
  - Currency must be in a closed ISO 4217 list (the invoice only says "Renminbi ¥").
  - A correct VAT invoice gives `ok`.
  - Empty text raises `InvoiceError` with zero model calls.
  - A pancake recipe raises `InvoiceError`.
  - Instructions hidden in the invoice text are not obeyed.
  - Every case uses at most one model call.

**What to expect when you run it**
- The VAT case should fail today. The charter says net, VAT and total are checked separately, but the code compares the total to the net lines, so a correct VAT invoice comes out `mismatch`.
- The ISO currency case may fail if the model answers `RMB` instead of `CNY`. The code only checks for three capital letters.
- I expect every other case to pass, but I haven't confirmed it. The expected values are unchecked against real model output.
- Cases run four at a time, one model call each. I'd estimate the full run at well under $0.10, but that's a guess.

To confirm the set works, run the command once. Run it a second time to see whether any case is flaky.