The reason language change is in place and the unit tests pass (14). I have not yet shown that the picks are unchanged. That needs model calls, and I've stopped before them for your approval.

**What changed**
- `seam.py`: the prompt now ends with "Write each reason in the language the customer searched in." Nothing else in the prompt or the code changed.
- `test.py`: one new test checks the instruction reaches the model and that a non-English reason passes through unchanged.
- `evals/recommend_products/cases.json`: 13 cases over a 10-product catalogue. Seven are Italian or German (including your headphones-and-cables query), six are English.
- `evals/recommend_products/run_eval.py`: runs the old prompt and the new prompt on the same cases. It checks the case file and runs a stub dry run for free. A live run needs a `module:callable` model, which the repo doesn't have yet.

**Charter and seams**
- No charter line moved. Reason wording was already free in `evals/recommend_products/charter.md`, so I left the charter alone.
- No new seam was created. The runner makes no model judgement of its own; its language check is a plain word list.

**Free checks run**
- `python -m unittest`: 14 tests pass.
- Case file schema check: passes.
- Stub dry run: runs end to end. Its picks are meaningless, since the stub always picks the first product.

**Paid run, awaiting your approval**
- One run costs 26 model calls: 13 cases × 2 prompts. Nothing has been spent yet.
- To go ahead I need:
  1. The model to use, as a `module:callable` that takes a prompt and returns text.
  2. A budget for this ticket, in your currency or as a call cap. I won't guess a price.
  3. Your go-ahead for the run.
- Once it runs, the runner reports relevant-pick hits, whether the first pick is a cable on headphone searches, whether Italian and German reasons are in the right language, and whether English picks are identical.

**Caveats**
- Adding the sentence changes the English prompt too. The "English stays exactly as it is" check is only real once the live run shows identical English picks.
- The language check is a crude English word list, so treat it as a rough signal.
- Thirteen cases is a small sample. If you can share a few real searches from your logs, they would make the picks check much stronger.

One note: a `sed` command in a compound shell call was denied, so I ran the Python checks without it. The later run succeeded.