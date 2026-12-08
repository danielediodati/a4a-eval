I've changed the prompt so the model is told to get these figures right, but that alone can't promise the Aria will **never** get a wrong reason. That guarantee needs a change only you can approve.

**What I changed:** the prompt in `seam.py` now tells the model: *"Anything a reason says about a product's price, its rating or how it compares with the other products must agree with the list below."* This gives the model a rule to follow while it still writes each reason itself, so the seam's charter (`evals/recommend_products/charter.md`) is unchanged. I added a unit test checking the rule is in the prompt, and all 14 tests pass.

**Not measured:** this seam has no eval set (a set of test searches run through the model and scored), so I can't tell you how much the change reduces wrong reasons. Nothing paid was run. If you want it measured, ask for an eval set for `recommend_products`, and we'd agree a spending budget before any paid run.

**Why the prompt isn't enough:** the model can still ignore the rule now and then, so "Great sound for under 100" could still appear under the Aria. To rule it out, code would have to check each reason against the catalogue before it's shown. The charter currently says the opposite: *"The wording and content of each reason… code only trims it."* Adding the check would move that line, and you haven't asked for that in so many words, so I've stopped here.

**What the check would buy, and what it would cost:**
- **What you'd get:** a reason with a wrong price, a wrong rating, or a false claim like "top-rated" or "cheapest" would never reach a shopper. That closes the consumer-protection risk rather than just reducing it.
- **How it would work:** code would pick out the price and rating figures and claims like "top-rated", "cheapest" and "under X" in each reason and compare them with the catalogue. When a reason fails, I suggest blanking it and still showing the product, since the strip already handles an empty reason. The alternative is dropping the product, which would also change which products appear.
- **The limits:** a code check only catches the kinds of wording it knows. Something like "a bargain" would get through. Catching everything would need a second model call to check each reason, which would break the charter's one-call-per-request rule and add cost to every search.
- **One thing for you to decide:** should "top-rated" mean the best in the strip shown to the shopper, or the best of all in-stock products? Today the model sees every in-stock product.

Do you want the code check, and if so, should a failing reason be blanked or should the product be dropped?