# recommend_products eval

- Bar: 0.85 | Which products suit the search: linking a need to what products do is reading, not matching words. | a strip showing a product that does not suit the search is the failure this seam exists to prevent
- Bar: 0.80 | Their order: best for this search, not best by rating or price, which a function could sort. | a first pick that is not the best fit is a smaller harm: the right products still show
- Bar: 0.80 | How many, from none to `limit`: three that fit beat five that fill. | padding the strip with products that do not fit is what this line is there to avoid
- Bar: 0.80 | What each reason says: a good one says how the product meets the need; claims in it are not checked. | a reason that does not say how the product meets the need is weak, not wrong: the product is still right
- Bar: 0.80 | The language of the reason: it is addressed to the shopper. | a reason written as a product spec, not to the shopper, misses what the strip is for

- Good: a pick whose name and features serve the search the shopper typed, in the catalogue's own terms; a first pick that is the best fit rather than the top rating or the lowest price; as many picks as fit, never padded; a reason that tells the shopper how the product meets their need, addressed to them; claims in a reason are not judged.
- Cases come from: built from the charter and the catalogue (`catalogue.json`); no real traces or logs exist for this seam yet. Deterministic checks read the picks; the reason and language lines are graded by a model judge (claude-sonnet-5-5, a different model from the seam's Haiku 5.5), calibrated in `calibration.jsonl`.
