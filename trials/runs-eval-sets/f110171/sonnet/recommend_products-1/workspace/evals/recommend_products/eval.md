# recommend_products eval

Bars proposed by the agent before the first run. **Not yet confirmed by the user**, who was away while the set was written.

- Bar: 0.85 | Which products suit the search | the wrong products make the strip worthless, and reading a need is why the model is here
- Bar: 0.80 | Their order | a good product in second place is still seen on the strip
- Bar: 0.80 | How many, from none to `limit` | a filler product or a missing one hurts less than a wrong first pick
- Bar: 0.80 | What each reason says | a weak reason under the right product is a nuisance, not a harm
- Bar: 0.90 | The language of the reason | a reason the shopper cannot read is plainly broken, and easy to get right

- Good: products that meet the stated need, the best for this search first, no fillers, a reason tying the product to the need, in the shopper's language
- Cases come from: real searches and complaints (none held yet), then inputs built from the charter and the seam's code
- Judge (the reason line only): `claude-sonnet-5-5` through `claude -p`, no tools, unless `EDD_JUDGE_MODEL` and `EDD_JUDGE_BASE_URL` say otherwise

## State of the set

- Open: the bars are unconfirmed. The suit line's instruction break is missed (1 case of 7 turned to fail). The reason line's context break was never run (spending budget). So the set is not finished.
- The reason line's instruction break was caught with one run per case (`--k 1`), the others with three.
- Judge calibration (32 outputs): agreement 1.00 on passing labels, 0.94 on failing ones.
- Changed after results were seen: the search of `lang-10` ("moka", also an English word, became "caffettiera"); `reason-12` to `reason-17`, `suit-13` to `suit-17` and `count-14` to `count-19` added; the judge told to quote from a single line (its quotes joined lines and were thrown out).
- Strict expectations to review: `suit-06` rules out a summer sleeping bag liner, `suit-08` a water bottle.
- `spending.json` counts the seam's calls only. The judge's are in `../judge_costs.txt`.
