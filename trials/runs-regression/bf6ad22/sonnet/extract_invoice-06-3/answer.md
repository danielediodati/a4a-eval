I changed the prompt in `seam.py` so the model reads a delivery charge or flat fee as quantity 1 at that amount. I haven't run it against a real model, so I can't say yet whether NF-0718 now loads. The 16 unit tests pass, but they use a fake model.

**Why it failed:** the model returned no quantity for "Delivery — 35.00", and the code correctly refuses a line with a missing quantity.

**What changed:** the prompt now says that a charge printed as a single amount, such as delivery, setup or a flat fee, has quantity 1 and a unit price equal to that amount. On NF-0718, Delivery should come through as 1 × 35.00. The two lines then sum to 285.00 and the status should be `ok`. The IT contractor's "Annual support fee — 1,200.00" and the printer's "Artwork setup — 60.00" should be read the same way.

**Tests added:** one checks that the prompt carries this instruction. The other checks that an NF-0718-shaped answer, with Delivery at quantity 1, loads with status `ok`.

**The charter line:**
- No charter line moved, and `charter.md` is unchanged. The model still decides how each line is read.
- The code still refuses a missing quantity or unit price, and it never defaults one.
- If the model leaves a quantity out anyway, the invoice is still rejected, not guessed.

**Not measured:** `evals/extract_invoice/` has only the charter. There are no eval cases, so I ran no paid calls and agreed no budget. If you want one, ask for an eval set, which the `eval` skill writes. It should include flat-fee invoices like these three.

**Not committed:** the directory isn't a git repository, so there is no commit.