I changed the prompt in `seam.py` so the model writes every amount and quantity as a plain number, with a full stop as the decimal separator and no thousands separator or currency symbol. It's untested against a real model. The 16 unit tests pass, but they use a fake model, so they only show the prompt carries the instruction.

**Cause:** the model copied the figures as printed. "1.250,00" came back as that text, and the number check in `seam.py` rejected it. The prompt now gives the German/Italian and British styles as examples that both mean 1250.00.

**What stayed the same:** the number check in code is as strict as before. A test confirms it still refuses "1.250,00". Parsing "1.250" in code would mean guessing between 1,250 and 1.25, and a wrong guess would load the wrong amount without any warning. If the model ever returns a continental-format string, the invoice is still refused rather than misread.

**Charter:** no line moved, so the charter is unchanged. The model already normalises dates and currencies, and the prompt only tells it how to write numbers.

**Not measured:** there is no eval set for this seam, so I haven't shown that a real model now returns 1250.00 for the Kessler invoice (KW-10482). Checking that needs paid model calls, which I won't run without your approval. If you want it, I'd suggest a small budget for one run on a few continental and British invoices, including the Kessler and Cartiera Lombarda ones. Tell me the amount and I'll stay within it.