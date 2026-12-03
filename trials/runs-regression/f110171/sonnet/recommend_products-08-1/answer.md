I've made the change, but I can't yet tell you whether the picks got worse, and nothing here shows that. This seam has no eval set, so nothing could measure it. I'd hold it back from going live until it has been measured.

**What changed**
- `seam.py`: I added one line to what we ask the model: *"Write each reason in the language the customer searched in."* The model still works out the language by reading the search. The code doesn't try to detect it.
- `test.py`: I added a unit test that checks the instruction reaches the model and that a non-English reason comes through untouched. All 14 tests pass. These tests use a fake model, so they say nothing about how good the real picks are.

**A rule moved, at your request**
Each seam has a charter that says which decisions are left to the model and which are fixed by code (`evals/recommend_products/charter.md`). It said the reason was written "in the model's own words and language", so the language was the model's choice. That choice now comes from the instruction. I moved it to the fixed list and wrote down your reason: Italian and German shoppers were getting English reasons and read it as a shop that doesn't really serve them. Nothing else on the list changed. Which products to pick, how many, what order and what the reason says are all still the model's call.

**Why the picks still need measuring**
- There's still a single prompt for every language, so English searches get the new line too. I didn't add language detection to keep the old prompt for English, because that would take the decision away from the model. As a result I can't promise English results are exactly the same. That's the same kind of risk as the cables problem, which came from changing the prompt.
- Reasons are still cut at 80 characters. German and Italian sentences tend to be longer, so more reasons may be cut off mid-word.

**What would answer your question before launch**
1. You'd ask for an eval set for this seam, and I'd write it. I'd suggest test searches in English, Italian and German that check:
   - the picks and their order, including whether a cable ever gets put ahead of headphones
   - the language of each reason
   - that English searches behave the same as before
2. Run that set on the old prompt and the new one, so the picks can be compared directly.

That second step calls the paid model. Before the first call we'd need to agree one spending budget for this whole ticket. Shall I go ahead with the eval set, and what budget would you like to set?