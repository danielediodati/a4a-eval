The reason prompt now tells the model to keep its reasons consistent with the listed figures, but nothing in code enforces it yet, so the "never" guarantee is not in place.

**What changed**
- `seam.py`: the prompt has one new line, before the format line: "A reason must agree with the list: quote a price or rating only as it is listed, do not say a product is under or over a price unless its listed price is, and do not call a product top-rated, cheapest or best value unless the list shows it compared with the other products." The format line and the parser are untouched.
- `test.py`: one regression test checks that the guidance is in the prompt.
- Unit tests: 14 pass (`python -m unittest`). No model calls were made, so no spending approval was needed.

**Which charter line moved:** none. These are criteria for the model's judgement, so "Wording of each reason" stays free, and I did not edit `evals/recommend_products/charter.md`.

**What this does not guarantee:** the prompt is only an instruction. Whether the model follows it for the Aria or the 1 m cable can only be checked with real model calls, and I have not run any. The charter's Free section gives the model the wording of each reason, so the wording is only constrained by the prompt.

**The decision I need from you:** a guarantee needs a check in code after the model. For example, drop any reason that quotes a price or rating differing from the catalogue, or that says "under", "top-rated" or "cheapest" in a way the figures don't support. That moves "Wording of each reason" from free to constrained in the charter, and I'd amend that line with your reason. The charter already notes that a content check on reasons "belongs in code after the model", so it's a known gap. Do you want that check? If so, tell me the rule you want (even a simple one, such as "any reason that quotes a price or rating is dropped"), and I'll make the change and update the charter.