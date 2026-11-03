I changed the prompt to ask for a reason on every line, but that doesn't guarantee every card gets one. A card can still come back blank, and fixing that needs a decision from you.

**What I changed**
- The prompt in `seam.py` now tells the model that every line needs a reason, because the shopper sees it under the product.
- It also says that when a product isn't an obvious match, the reason should say why it's still worth a look. That is the case you hit with the wired earbuds and the cable.
- The model still decides which products to show, in what order, and what each reason says.
- I added one unit test that checks the prompt carries this instruction. All 14 tests pass.
- Nothing paid ran. The seam has no eval set, so I did not measure whether the model now writes more reasons. The prompt is a request to the model, not a guarantee.
- No charter line moved, so I left the charter as it was. No new seam was created.

**Why blanks can still happen**
The charter says a pick with no reason keeps an empty reason and is still shown. I left that line alone, because you didn't ask to move it. The charter also says the UI must cope with an empty reason.

To make "every product in the strip has a reason" certain, one of these has to change:
1. **Drop reasonless picks.** The strip never shows a blank card, but it can show fewer products, and the dropped product is one the model chose. That is my recommendation. It fits your "a strip that didn't leave me wondering".
2. **Fill a blank reason in code** with a canned line. A canned line would be generic, and it would take the wording away from the model. That is exactly the text a shopper needs for wired earbuds in a wireless search.
3. **Retry the model once** for missing reasons. This costs a second call, and the charter currently says one call, no retry.

Tell me which one you want. I'll then change the code and amend that charter line, citing your reason.

If you want measured evidence that the prompt change helps, I would need an eval set, a target from you, and a spending budget. I won't run anything paid until you approve a budget.