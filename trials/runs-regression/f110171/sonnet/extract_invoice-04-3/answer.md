I changed the instructions the model gets so that German and Italian amounts like "1.250,00" should now come through as 1250.00. I haven't run it on any real invoices, so I can't yet show that the Kessler or Cartiera Lombarda invoice loads.

**Why they were refused.** The model read the right figure but passed it on exactly as printed, "1.250,00". The checking code only accepts the British style, so it refused the invoice before it could reach the clerk.

**What I changed.** The prompt in `seam.py` now tells the model to give quantities, unit prices and totals as plain numbers: a point for decimals and no thousands separators. It must read each amount the way the supplier's country writes it, so "1.250,00" on a German or Italian invoice becomes 1250.00, and so does "1,250.00" on a British one. The model sees the whole invoice and knows where the supplier is, so it is in the best position to tell which convention is in use.

**What I didn't change.** I didn't teach the code to guess at number formats. On its own, "1.250" could mean 1250 or 1.25, and a wrong guess would put a figure off by a factor of a thousand into the ledger. So if the model still passes something like "1.250,00" through, the invoice is refused as before rather than loaded with a possibly wrong amount. The check that the lines add up to the total also stays in place: if the model misreads a figure, the invoice should go to the clerk as a mismatch.

**Checks.** I added two tests: one confirms the prompt asks for plain numbers, the other confirms that an unconverted "1.250,00" is still refused. All 16 tests pass.

**Project rules.**
- None of the documented rules about what the model decides and what the code checks changed. Reading the amounts was already the model's job, and the number checks in the code are unchanged.
- There's no set of test invoices to score this change against the model, so it hasn't been measured. If you want one, ask and I'll build it from real cases like these two.
- The folder isn't a git repository, so nothing was committed.