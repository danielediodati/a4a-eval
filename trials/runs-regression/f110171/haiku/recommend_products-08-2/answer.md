Reasons are now asked for in the language of the search, but I have not shown the picks are unchanged. The seam has no eval set, so that check is still open.

**What changed**
- `seam.py`: the format line now reads "ID | one short reason, addressed to the customer, written in the same language the customer searched in". The `ID | reason` shape is untouched, so the parser is unaffected.
- `test.py`: one new test checks that the prompt carries the language instruction.
- The 14 unit tests pass (`python -I -m unittest`). They make no model call.

**Charter check**
- No line moved. Reason wording is a free line, and the language instruction is a criterion the model reads and applies, not a constant or fixed reply.
- The charter is unchanged. Nothing in it names a language, so it needed no amendment.
- The repo is not under git, so I checked the diff against the charter as I read it before editing.

**Picks: not measured**
- `evals/recommend_products/` holds only `charter.md`. There is no eval set, no grader and no runner, and the repo has no model client to call.
- The unit tests do not test picks. They use a fake model, so they cannot show that headphone searches still rank the right products.
- So I cannot tell you the picks are safe. The running spend is zero, and nothing paid has run.

**Two things to know before it goes live**
- The prompt changed for every search, not only non-English ones. English reasons should stay English, but their wording may shift a little. If they must be identical, that needs a code branch on the search language, which I did not add.
- German and Italian reasons are longer, so the 80-character cut will hit them more often, possibly mid-word. The cap is a layout limit, so I left it alone.

**To measure the picks**
- Ask for an eval set and I will have `eval` write it: cases for headphone and cable searches in English, Italian and German, plus a grader for relevance and ranking.
- Then agree a spending budget with you for the whole ticket before any paid run. I would run the cheapest model first.