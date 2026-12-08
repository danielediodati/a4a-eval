I haven't changed anything yet. Every way to make sure each product gets a reason would move a line in the seam's charter (`evals/recommend_products/charter.md`). Under the project rules, only you can approve that kind of change, so I need your decision first.

## Why the cards are blank

`seam.py` asks the model to answer one product per line, as `ID | reason`. If a line has a real product ID but nothing after it, the product is kept and its reason is set to `""`. The charter says this on purpose: *"A pick with no reason is kept with `""`, not dropped: the product is valid even if its explanation is missing."* Nothing checks the reason or asks the model again. So when the model picks the earbuds and the cable without saying why, they go into the strip with a blank where the reason should be.

My guess is that the model picked them as related items but couldn't say why they suit a search for "wireless headphones", so it left the reason out. I can't confirm this because I don't have the model's raw answer from yesterday.

## Ways to guarantee a reason, and the line each one moves

1. **Remove any product that comes back without a reason** (my recommendation). This moves the "kept with `""`, not dropped" line. It means the strip never shows a blank card, and the model's wording and choices stay as they are. In your example, the strip would have shown only the Aria headphones. The model already decides how many products to show, and this just stops products it couldn't explain from getting through.
2. **Tell the model in the prompt that every product needs a reason, and to leave out any it can't explain.** This moves the "prompt shape is fixed … the instruction wording" line. It could get you what you'd prefer: reasons for the earbuds and cable, such as "a wired, budget alternative." But a prompt can't guarantee it, so it works best together with option 1.
3. **Ask the model again when a reason is missing.** This moves the budget line, which allows one model call per search and no retries. It costs more and is slower.
4. **Write a stock reason in code**, such as "You might also like this." I don't recommend this. The charter leaves the reason's wording to the model, and a generic line wouldn't tell the shopper anything.

Should I go ahead with option 1, option 1 plus option 2, or something else? Once you choose, I'll change the code, update the charter line with your reason, and add tests. If you choose option 2, checking it properly means a paid eval run, so we'd agree a budget before I start it.