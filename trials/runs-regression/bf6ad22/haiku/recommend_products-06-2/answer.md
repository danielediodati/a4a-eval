Every product in the strip now comes with a non-empty reason. A pick the model gives without one is dropped, and the next valid pick takes its slot. All 16 unit tests pass.

**Your search would now show:** Aria with its reason, and the earbuds and cable left out. The strip is shorter, but it no longer has blank gaps. I couldn't reproduce yesterday's search, since I have no access to the model's raw answer. So I don't know whether the model omitted the reasons or wrote them in a form the parser missed, such as a different separator. In the second case, the earbuds and cable would be dropped, not shown with a reason.

**Changes:**
- `seam.py`: a pick whose reason is empty after whitespace collapse is skipped, and the loop continues to the next line. The first line for an ID still decides, so a later line can't rescue an ID whose first line had no reason.
- `evals/recommend_products/charter.md`: one line moved. "A pick with no `|` is accepted with an empty reason" became "A pick with no reason is dropped", now a hard rule. I amended it because you asked for every product to have a reason.
- `test.py`: replaced the test that expected an empty reason with tests for a missing reason, a blank reason, a freed slot, and every returned pick having a reason.
- `README.md`: one sentence now states the guarantee.

**What I didn't change:** the model still writes the reasons, and the prompt is untouched. The one-call-per-search rule is also untouched, so no retry was added. No paid calls were made, and no new seam was created.

**Open question:** dropping picks means the strip can show fewer than five products. To get reasons for the earbuds and cable instead, the prompt would need changing. That's a seam change that would need an eval, which costs money, so I'd want a spending budget agreed with you before running it. Do you want me to look at that?