I've changed the instructions the model gets, so empty reasons should be rarer. I can't make them impossible without changing a rule this feature is built on, and that needs your decision.

**Why the gap appears:** the model picks the products and writes a reason for each. The old instructions asked for "ID | one short reason" but never said every product had to have one. For weaker matches like the earbuds and the cable, the model sometimes gave the product and no reason. The code is written to keep a product even when its reason is missing, and to show a blank line in its place. That's a deliberate rule in this feature's design notes (`evals/recommend_products/charter.md`): "A pick with no reason gets `""`, and is still kept … The UI must cope with an empty reason."

**What I changed** (`seam.py`, the instructions to the model):
- Every product must come with a reason: one short sentence to the shopper saying why it suits their search.
- When a product isn't a direct match (wired earbuds for "wireless headphones"), the reason has to say why it's still worth a look.
- If the model can't give a product such a reason, it should leave the product out.

The model still chooses which products to show, in what order and how to word each reason. The new instructions only tell it what a good answer looks like, so no design rule changed. I added a check that the new instruction reaches the model, and all 14 automated tests pass.

**What I haven't measured:** there's no set of test searches for this feature yet, so I don't know how much the change helps with the real model. If you want one built, I can, and I'll agree a spending budget with you before running anything paid.

**What would make it certain:** even with the new instructions, the model can still leave a reason out, and the code will still show that product with a blank line. To guarantee no blank cards, that rule would have to change, and I haven't touched it because it's your call. The cleanest option is to drop any product that comes back without a reason. The strip could then be shorter, but every card in it would have a readable reason, which is the "strip that didn't leave me wondering" outcome you described. Other options, like filling in a stock sentence or asking the model a second time, would put generic text under products or add cost and delay to every search. Do you want me to make the "drop products with no reason" change?