Every product in the strip now has a reason. A product the model returns without one is left out. The 15 unit tests pass, including new ones for this. No paid model call was made.

**Cause:** the code kept a pick even when the model gave no reason for it, and showed it with an empty line. That was a deliberate rule in the charter.

**What changed**
- **`seam.py`:** a pick whose reason is missing or only whitespace is dropped. It doesn't count toward `limit`, so a dropped card doesn't use up a slot.
- **`test.py`:** the test that expected an empty reason now expects the pick to be dropped. I added tests for the limit and for "every returned pick has a reason".
- **`README.md`:** it now says a product is returned only if the model gave a reason for it.

**Charter line that moved:** under Constrained, the rule "A pick with no reason is kept with `""`, not dropped". It now says such a pick is dropped. I gave your reason there: the reason is the point of the strip, and an empty one leaves a hole in the card.

**What you'd see for "wireless headphones":** if the model again gives no reason for the earbuds and the cable, the strip shows only the Aria headphones, with no blank cards. You won't see why the earbuds and cable were worth your attention. This fix only stops empty cards. It doesn't make the model write the reasons.

Getting reasons for those two products would mean moving a line you didn't name, so I left them alone:
- **Prompt wording:** the charter fixes the prompt. I could change it to tell the model that every line needs a reason, which would likely help.
- **Retry:** the charter allows one call and no retries. A second call for only the products missing a reason would cost more per search.

Do you want either of these? Also, I haven't seen the model's actual answer from yesterday's search, so I don't know why the reasons came back empty. If you can share it, I can check which fix fits.