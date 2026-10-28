I haven't changed anything yet. Every way I can see to meet this request moves a line in the charter (`evals/recommend_products/charter.md`) that you haven't named, so I need your decision first.

**Why the reasons are blank.** The model writes the reason, and the code keeps a pick even when its reason is missing. The charter says so explicitly: "A pick with no reason is kept with `""`, not dropped." `test_pick_without_a_reason_has_an_empty_one` pins that behaviour. I can't tell from the code why the model left the earbuds and the cable blank. That would need a look at the real model output for your search, which is a paid call.

**Options, each of which moves a line:**

1. **Drop picks that have no reason.**
   - This moves the "kept with `""`" line.
   - Every card shown has a reason and the strip never has a hole. It's the cheapest option and needs no model call.
   - In your example, the earbuds and the cable would disappear and the strip would show only the Aria. The shopper wouldn't see why they were worth a look, so this only meets the "strip that didn't leave me wondering" half of your request.
2. **Reword the prompt to require a reason on every line.**
   - For example, it would say to explain how a partial match relates to the search, such as a wired alternative or an accessory. This moves the "prompt shape is fixed" line, which covers the instruction wording.
   - It's the only option that could produce what you described wanting, a reason for the earbuds and the cable.
   - It can't guarantee it, so I'd measure it on an eval set with the `edd` skill. That costs money.
3. **Retry once when a reason is missing.** This moves the one-call, no-retry budget. It doubles the cost in the affected cases and still gives no guarantee.
4. **Fill in a fixed fallback reason in code.** I don't recommend it. It takes over the wording of reasons, which the charter lists as the model's decision, and a generic line under wired earbuds would be exactly the empty explanation you're trying to avoid.

**Recommendation:** option 2 to get the reasons, with option 1 as a backstop so a hole can never reach the page. That moves two lines, and I'd amend both in the charter with your reason.

**Questions for you:**
- Which of these moves do you want me to make?
- If it includes option 2, what total budget do you approve for the eval runs? I'll run the free unit tests first and show the running total against the budget before each paid call.