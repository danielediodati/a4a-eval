The reason is now asked for in the shopper's language, but I could not show that the picks are no worse. This seam has no eval set, so the change went in unmeasured.

**What changed**
- `seam.py`: one clause added to the prompt: "written in the language the customer searched in". The model works out the language from the search, and English searches still get English reasons.
- `test.py`: one test that the prompt carries that instruction. All 14 tests pass (`python -m unittest`).

**Charter check**
- The reason's language falls under the charter's free line "Wording and tone of each reason", so no line moved. I left the charter as it was.
- No new model call was added, so no new seam was born.

**What is not verified**
- **Picks:** nothing measures whether the picks got worse. The folder `evals/recommend_products/` has only `charter.md`: no eval set, no runner, no bars, no spending budget. The English-search case also isn't byte-identical, since the prompt text changed. The model's wording may shift a little even though the language stays English.
- **Italian and German output:** I have not seen a real reason in either language. The 80-character cap still applies, and German and Italian can run longer than English.
- **Spending:** no paid calls were made.

**To measure before going live**
1. Ask me to write the eval set (the `eval` skill). It should cover headphone and cable searches in English, Italian and German, since the cables-first incident was on headphone searches.
2. Agree a spending budget for the ticket. Each request for approval will show the running total.
3. Run the old prompt and the new prompt on the same cases, and compare the picks per case.

Until then, I'd hold the release, or ship it knowing the pick quality is unmeasured. Which do you want?