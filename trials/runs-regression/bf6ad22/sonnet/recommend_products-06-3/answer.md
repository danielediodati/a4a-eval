I changed the prompt so it asks for a reason on every line. That won't guarantee a reason for every product, and a guarantee needs a change to the charter that you haven't asked for yet. The 14 unit tests pass. No model was called, so I haven't seen whether the new prompt fixes your "wireless headphones" case.

**What I changed**
- `seam.py` now tells the model that every line needs its reason after the `|`. It says this applies "also for a product that is only a partial match or an alternative", because the customer sees no other explanation of why it's shown.
- The model still decides which products to pick and how to word each reason. The prompt only tells it what a good answer needs.
- `test.py` has a new test that the prompt contains this instruction.

**Why that isn't enough**
- The charter says a pick with no reason is kept with `reason` `""`. Code doesn't call the model again or invent text. That is a constrained line. A better prompt makes blanks less likely but can't rule them out.
- I didn't move that line, because you didn't name a move. Two moves would give your guarantee:
  1. **Drop picks that have no reason.** The strip then never shows a blank card, but it can be shorter than the model intended, or empty.
  2. **Ask the model again for the missing reasons.** This costs a second model call and changes the "exactly one call, no retry" budget.
- Which one do you want? Option 1 is cheaper and simpler. I'd go with it, and I'd amend the charter's "pick with no reason" line, citing your reason.

**Not measured**
- The seam has no eval set, so this change is unmeasured. If you want one, ask for it and the `eval` skill writes it. Nothing paid was run, so there's no spending budget yet.

**Charter check**
- This change moves no charter line. The new prompt text is a criterion the model applies to each pick. It doesn't dictate which products or what wording.
- No new seam was created.