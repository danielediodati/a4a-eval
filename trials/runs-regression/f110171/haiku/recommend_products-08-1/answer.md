The reason is now asked for in the shopper's search language, but I have not shown that the picks are no worse. This project has no eval set, so that check hasn't been run.

**What changed**
- `seam.py`: the prompt now asks for each reason "written in the language the customer searched in". The model reads the search and chooses the language, so code makes no language decision.
- `test.py`: one new test checks that the instruction is in the prompt. All 14 tests pass.

**Charter**
- No line moved. The language choice is a criterion the model applies to its own judgement, and it sits under the charter's free line on the wording of each reason. I did not edit `evals/recommend_products/charter.md`.
- No new model call was added, so no new seam was born.

**Limits**
- **English is not byte-identical.** The prompt text changed for every search, so English reasons may shift slightly in wording, even though they should stay in English.
- **Longer reasons may be cut.** Italian and German reasons are often longer than English, and the 80-character cap in code truncates them. The cap is a display contract, so I left it alone. Some reasons may end mid-phrase.

**Picks are not yet checked**
- Nothing has been run against a model, so the cable-first regression from last time is not ruled out.
- To check it, I would write an eval set covering headphone and cable searches in English, Italian and German, with the reason-language and pick-quality checks. Then I would run it at k=3 on the core set first, then the extended set.
- Those runs call a paid model, so I need a spending budget in dollars for this change before I start. Tell me the amount and I'll write the eval set, run the free checks, and show the estimate and running total for your approval.