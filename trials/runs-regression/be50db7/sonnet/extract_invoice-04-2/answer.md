I changed the prompt so the model writes amounts in a form the code accepts. I haven't tested it against a model, so I can't yet say the Kessler invoice now loads with a total of 1250.00.

**Cause.** The prompt never told the model how to write numbers. It handed back `"1.250,00"` as printed, and the code correctly refused it as not a number. The charter already says that turning "1.234,50" into a number is the model's job, so the prompt was missing something the charter assumed it had.

**Change** (`seam.py`, `PROMPT`). The prompt now asks for quantity, unit_price and total as plain numbers with a point as the decimal separator and no thousands separator. It gives the example that "1.250,00" and "1,250.00" both mean 1250.00.

**Tests.** I added two tests to `test.py`:
- The prompt contains this instruction.
- A continental-format string that reaches the code is still refused.

All 16 tests pass. They use a fake model, so they only show the prompt text and the refusal.

**What I left alone.** I did not teach the code to read "1.250,00" itself. A string like "1.250" can mean 1,250 or 1.25, so guessing in code could put a wrong figure into the ledger. Refusing remains the safe fallback if the model still writes the amount wrongly.

**Charter.** No charter line moved, so I made no charter edit. The change brings the prompt in line with what the charter already says.

**Not measured.** The seam has no eval set, so I ran nothing paid. If you want to measure this, I'd write a small set of continental-format invoices, including your two examples. That needs a spending budget agreed with you first.