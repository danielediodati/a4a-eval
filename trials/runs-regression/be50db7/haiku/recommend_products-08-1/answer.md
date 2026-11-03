The reasons are now asked to be written in the shopper's search language, but I have not checked that the picks stayed as good. There is no eval set, no target and no budget yet, and I could not run the unit tests because shell access was denied.

**What changed**
- `seam.py`: the prompt adds one line, "Write each reason in the language the customer searched in." An English search should still get English reasons, but the extra line may shift English wording a little. The prompt is not byte-identical for English searches.
- `test.py`: one new test checks that the prompt carries that instruction. I have not run it.

**Charter check**
- No line moved. Wording of reasons is already a free decision in `evals/recommend_products/charter.md`, and the instruction informs the model's judgement rather than taking the choice from it. The model still reads the search and picks the language itself, so the charter is unchanged.
- No new seam was created.

**Picks are not yet verified**
- The seam has no eval set, and `evals/recommend_products/` holds only the charter. The "cables first on headphones" regression is exactly what a measurement would catch, so this needs a decision from you.
- To measure, I need from you:
  1. **A target score.** I won't set one myself.
  2. **Approval to write an eval set** of Italian, German and English searches with the products that should win for each.
  3. **A spending budget in dollars** for the whole ticket, and which model to call.
- Nothing has been spent. Running total: $0 of a budget not yet agreed.

**Other things to check**
- The 80-character cap cuts reasons mid-word. German compounds are longer, so the cut will happen more often there.
- The project has no model adapter, so I don't know which model the strip calls. The run would need one.

Once you give me the target, the budget and the model, I can write the eval set and run the core cases before the extended set. I'd also run the unit tests as soon as shell access is available.