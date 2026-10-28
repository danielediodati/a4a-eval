I haven't changed anything yet. The project has no way to measure whether the picks get worse, and you asked for that proof before this goes live.

**What's missing**
- **Eval set:** `evals/recommend_products/` holds only the charter. There is no `cases.jsonl`, no grader, no adapter and no runner.
- **Target:** there is no `eval.md`, so no score the picks must hold. Only you can set it.
- **Budget:** no spending budget has been agreed, so no paid call can run.

**The charter line this moves**
The charter currently lists the reason's wording and language as free ("in the model's own words and language"). Telling the model to write in the shopper's language narrows that line. You named the move, so I'll make it and amend that charter line in the same change, with your reason: shoppers read English under a non-English search as a shop that doesn't serve them. Nothing else moves:
- The model still detects the language. Code won't add a language-detection step or a translation step.
- There will be no language check on the reason, which keeps the "no validation of the reason" line intact.
- English searches keep their current prompt behaviour.

**Proposed plan**
1. I write an eval set for the picks, with roughly 20 to 30 cases across English, Italian and German. They cover the headphone searches you described, including your wired-versus-wireless case, where "cable-free" or "for the train" decides the ranking. The grader compares the picks and their order with a fixed expected set. It doesn't judge the reason text, so it directly checks for the cables-first problem. A small second check confirms the reason's language is right.
2. I run the current prompt first to get a baseline.
3. I make the one prompt change, add one line telling the model to write the reason in the language of the search, and run the same cases again.
4. I report the picks' scores before and after, the cases that got worse, and the per-language results, then check the diff against the charter as it stands today.

**What I need from you**
- **Target:** what pick-quality score must the change hold? For example, "no lower than the baseline" or a fixed percentage.
- **Budget:** a dollar amount for the whole ticket. I'll show the estimate from the free check before the first paid call.
- **Eval cases:** should I draft the cases for you to review, or do you have real searches with the right picks from the sales data? Real ones would be better.