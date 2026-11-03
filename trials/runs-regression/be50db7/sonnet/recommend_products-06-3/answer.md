Every product in the strip now comes with a reason, because the code drops any pick whose reason is empty. The 15 unit tests pass. I haven't run the real model, so I don't know how often it leaves a reason out or whether it now writes better ones for the earbuds and the cable.

- **Code (`seam.py`):** a pick with an empty or whitespace-only reason is left out of the strip. It doesn't count toward `limit`, so later picks that have reasons can fill the space. Name, price and rating still come from the catalogue.
- **Prompt (`seam.py`):** I added one sentence: "Every line needs its reason; if a product only partly fits the search, say what it offers instead." The aim is that the earbuds and the cable get an explanation instead of being dropped. It doesn't tell the model what to answer, so the choice of products, their order and the wording stay with the model.
- **Tests (`test.py`):** the test that expected a blank reason now expects the pick to be dropped. I added two more, one for the limit and one checking that every returned pick has a reason.
- **README:** it now says picks are returned only with a reason.

**Charter line moved:** the Constrained line "A pick with no reason is kept with `reason` `""`" in `evals/recommend_products/charter.md` now says such a pick is dropped and doesn't count toward `limit`. The reason recorded is yours: the reason is the point of the strip, and a blank card looks broken.

**What you'll see:** if the model gives no reason for the earbuds and the cable, the strip shrinks to the Aria headphones alone rather than showing blank cards. I didn't make the code retry or write a fallback reason, since you didn't ask for either and the charter keeps both out. Only the prompt sentence can bring those two products back with reasons.

There's no eval set for this seam, and nothing paid has run. To check the prompt change on real searches such as "wireless headphones", I'd need a spending budget from you first.