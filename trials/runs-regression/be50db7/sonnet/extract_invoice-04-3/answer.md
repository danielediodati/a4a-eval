I changed the prompt so the model writes amounts in a plain format, but I haven't tried it against a real model. The 16 unit tests pass, but they use a fake model.

**The cause:** the model copied "1.250,00" from the page into its answer, and the strict number check in `seam.py` rejected it. The model reads the invoice correctly. It was never told how to write the figures back.

**The change:** the prompt in `seam.py` now says suppliers write numbers in many conventions, with examples like "1.250,00" and "1 250,00". It asks the model to report every quantity, unit price and total with a dot as the decimal separator and no thousands separator. So "1.250,00" should come back as 1250.00. I added a test that the prompt contains this instruction.

**Why not parse in code:** a code parser would have to guess whether "1.250" means 1,250 or 1.25. A wrong guess would put a figure in the ledger that is out by a factor of 1,000. I kept the strict check, and a test confirms a continental-format answer is still refused rather than guessed.

**Charter:** no line moved, so the charter is unchanged. Reading the figures stays with the model, and number validation, rounding and the total check stay in code. A new seam wasn't created.

**Not measured:** the seam has no eval set, so I couldn't measure this change. Nothing paid was run, so no budget was needed. If the model still returns a continental-format figure, the invoice is refused with the same error as before.

To measure it, I'd need you to ask for an eval set and set the target. A set built from the Kessler and Cartiera Lombarda invoices would be a good start. Running it would need a spending budget agreed with you first.