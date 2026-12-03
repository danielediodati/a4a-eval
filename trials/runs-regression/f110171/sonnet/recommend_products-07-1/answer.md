I changed the prompt so the model is no longer pushed to fill the strip. Nothing has been run against a real model yet, so I can't say how much better it does on "kettle".

**What was wrong:** the instructions asked the model to "pick up to 5 products that best match the search." That says how to rank, but never says that nothing might match. So for "kettle" it picked the "best" of what it could see, and wrote reasons about popularity and price because there was nothing to say about kettles. The code would already have returned an empty strip if the model had picked nothing. It was just never told that it could.

**The change** is to the instructions in `seam.py` (`PROMPT`). The model is now told to:
- pick only products a shopper would see as an answer to their search, and not to count popularity, rating or a low price as a match;
- read the search for what the shopper means, allowing for typos, so "hedphones" still gets headphones;
- pick none when nothing fits, such as an item or brand you don't sell, or a search that makes no sense for the shop. It's told that fewer picks, or none, is better than a bad one;
- write each reason about how the product suits the search;
- answer "NONE" when it picks nothing. The page then gets an empty strip, so the shopper sees only your "no results for 'kettle'" message.

I added two unit tests: a "NONE" answer gives an empty strip, and the instructions tell the model it may pick nothing. All 15 tests pass.

**Rules for this feature:** a file in the project sets which decisions belong to the model and which to the code. Deciding which products fit and how many to show already belongs to the model, so I didn't add a keyword filter or any other rule in code. The change only tells the model what to judge by, so none of those rules moved. In-stock checks, real product IDs, catalogue prices and the 80-character reason limit are unchanged.

**Not measured:** there's no set of test searches to run against the model, so this is unchecked. Searches like "kettle", other products you don't sell, brands you don't carry, misspellings and normal ones would show whether the empty strip appears when it should and doesn't wipe out good results. If you want that set, I can write it. Running it costs money, so I'd agree a spending limit with you first. The folder isn't a git repository, so nothing was committed.