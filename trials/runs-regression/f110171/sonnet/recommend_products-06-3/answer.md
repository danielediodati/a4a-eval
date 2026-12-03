I've made the part of this that the project's rules let me make on my own. It makes blank reasons less likely, but it can't guarantee they never happen. The guarantee needs a decision from you.

**Why the gaps appear.** The model sends back each pick as a product code followed by its reason. For the earbuds and the cable it sent the code with nothing after it. The rules for this feature (`evals/recommend_products/charter.md`) say such a pick is kept and shown with an empty reason. The thinking was that a real product is worth showing even without an explanation, and the code may not ask the model again or write text of its own. So the shop is showing exactly what the model handed back. In your search, the blanks were on the two products the model couldn't explain for "wireless headphones". That probably means it should have left them out.

**What I changed.** The model's instructions in `seam.py` now say that every pick needs a reason telling the shopper why it suits their search. They also say that if it can't say why a product suits the search, it should leave that product out. The model still decides which products to show and how to word each reason. I added a test that checks these instructions are sent, and all 14 tests pass.

This change hasn't been measured. There is no eval set for this feature, so I can't tell you how much it reduces the blanks; I can write one if you ask. None of the feature's rules moved.

**The decision for you.** For a firm "every product in the strip has a reason", the rule "a pick with no reason is kept with an empty reason" would need to change. The options:

1. **Hide products that come back without a reason. This is the one I recommend.** Every card in the strip would then have a reason. The downside is that the strip will sometimes be shorter, and it could even be empty, which the page already allows for. In yesterday's search you'd have seen just the Aria headphones with their reason, so nothing would leave the shopper wondering. It's a small code change and adds no cost.
2. **Ask the model again for the missing reasons.** You'd get more filled cards, but each search could take a second model call, which adds cost and time. That would break a second rule as well: one model call per search, with no retry.
3. **Fill the gap with standard wording** such as "You might also like". That's cheap, but it's the sort of reason that leaves shoppers wondering, and it means the code writes reasons, which the model is supposed to do.

Tell me which one you want and I'll make it and update the rules to match, with your reason.