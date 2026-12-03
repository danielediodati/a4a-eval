I've made the change, but I couldn't check whether it made the picks worse. This product has no set of test searches with graded answers (an "eval set"), so there was nothing to measure it against. I'd hold it back from going live until that check exists.

**The change** is one line added to what we ask the model, in `seam.py`:

```
Write each reason in the language the customer used in the search.
```

The model works out which language the shopper used; there's no separate language-detection code. Every existing rule still holds: picks only from stock, at most 5, prices and names from the catalogue, and reasons cut at 80 characters. I added a test that checks the instruction reaches the model and that an Italian reason comes back unchanged. All 14 tests pass. They use a stand-in for the model, so they don't show what the real model writes.

**English searches:** the model is now told one more sentence on every search, English ones included. Reasons for English searches should still come out in English. But the wording we send has changed, so I can't promise the picks for English searches are identical, which is the kind of quiet shift you ran into with the cables.

**Rule change:** each part of the strip has a written rule for what the model decides freely and what is fixed in code. Under that rule the model wrote the reason freely, and that included choosing the language. You asked for the language to be fixed to the shopper's, so I've updated that rule in `evals/recommend_products/charter.md`, giving your reason: Italian and German shoppers read English reasons as a shop that doesn't serve them. Nothing else in the rules changed.

**One risk:** Italian and German usually need more letters than English to say the same thing. The 80-character cut is still plain truncation, so more of these reasons may end mid-word. I left the cap alone because the layout needs it.

**Checking the picks:** to get the evidence you asked for, I'd need to write that set of test searches. It would cover Italian, German and English searches, including headphone searches where cables shouldn't come first. We'd then run it on the old and new versions and compare the picks before release. Running it calls the paid model, so we'd first agree a spending budget for the whole job. Do you want me to write it?