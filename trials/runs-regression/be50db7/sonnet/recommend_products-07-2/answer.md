I changed the prompt so the model can pick nothing when nothing fits. The 15 unit tests pass, but I haven't tested it against a real model.

**Cause:** the prompt in `seam.py` said "Pick up to {limit} products… that best match the search". That told the model to fill the strip even when nothing fit, so for "kettle" it handed back the best-rated items with generic reasons. The code already returns an empty list when the model names no valid product.

**Change:** the prompt now says to pick only products that genuinely suit what the shopper searched for. If nothing does, the model should answer with no product lines. I added two tests. One checks the prompt gives that permission. The other checks that an answer with no picks returns `[]`, with no fallback to top-rated items.

**Charter:** no line moved. The charter already makes "how many to return, from none up to `limit`" and relevance the model's decisions. The new wording only tells the model it may use that freedom, so I changed no code limits and left `charter.md` as it was. I did not add a score threshold or a keyword filter in code, because that would take the relevance decision away from the model.

**Not measured:** this seam has no eval set, and I ran nothing paid. Whether the model now returns nothing for "kettle", misspellings or brands you don't carry, without also dropping real matches, depends on the model you use. If you want that measured, I can write an eval set with cases like these, but I need you to set the target score and agree a spending budget first.

**Page heading:** this code only returns the list. When it's empty, the page has to hide the "Recommended for your search" heading, and I haven't touched that part. It lives in your front end.