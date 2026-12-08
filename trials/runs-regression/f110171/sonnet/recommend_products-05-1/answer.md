I've made part of the fix. The rest needs a decision from you, because I can't promise that every reason will read as a complete thought without changing a rule the product has today.

**Why it happens:** The model was never told that reasons have to fit in 80 characters. It wrote longer sentences, and the code cut them at exactly 80 characters. That's how you got "…lasts a whole wor".

**What I changed:** The instructions to the model (`seam.py`) now say that each reason must fit in 80 characters, that anything longer gets cut off, and that it should be a complete thought. The limit comes from the same setting the code uses to cut, so the two can't drift apart. The space for the reason stays the same size. I added a test that checks the model is given this instruction, and all 14 tests pass. None of the project's documented rules changed: the reason's wording is still up to the model, and the code still enforces the length.

**Not measured:** This product has no set of test searches for checking how well the model's answers come out, so I can't tell you how often reasons will still run long after this change. If you'd like that measured, I can write a set of test searches for it.

**What's still not guaranteed:** If the model goes over 80 characters anyway, the code still cuts it off mid-sentence. Under the current rules, any reason over 80 characters is cut at exactly 80, the model gets one try per search with no retries, and nobody checks what the reason says. Closing the gap completely means changing one of these. Which would you like?

1. **Ask the model again when a reason is too long.** Every reason shown would be the model's own complete sentence. The cost is that some searches would make an extra paid call and load a bit more slowly.
2. **Show no reason when the model's reason is too long.** The product stays in the strip, and there's no extra cost or delay. The cost is that sometimes a product appears with nothing under it.
3. **Leave it as it is now.** We rely on the new instruction and accept that a cut-off sentence may still appear now and then.