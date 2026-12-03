The list now says when it has left items out. The count is on the result as `omitted`, and it's 4 in your case. I did not change the cap, so the list still shows at most 10.

**What was happening:** the code keeps the first 10 items after sorting, and undated items sort last. Your four missing items were the last four undated ones, so the cap dropped exactly those. Nothing on the output showed that anything had been cut.

**What changed in `seam.py`:**
- `extract_action_items` now returns an `ActionItems`, which is still a list. It has an `omitted` attribute: the number of items found beyond the 10. It's 0 when nothing was cut.
- Existing code that treats the result as a list keeps working.

**Tests:** I added three in `test.py`, including your case of fourteen follow-ups with four undated, which shows ten and reports four omitted. All 20 tests pass. I also documented `omitted` in `README.md`.

**Which charter line moved:** none. The cap is still 10, and the charter's lines are unchanged. Reporting the count doesn't change what the model decides or what code constrains, so I left `evals/action_items/charter.md` alone. Its cap line doesn't yet mention the count, and you may want that added.

**No paid calls** were made. The change is in code after the model call, and it has unit tests only.

**What this doesn't fix:**
- **The list still won't hold all fourteen.** Getting all of them means raising or removing the cap, which the charter marks as a product decision. Tell me if you want that, and I'll move that line and update the charter.
- **Your tool has to show the count.** `omitted` only helps if whatever sends the list checks it and displays the number.
- **Malformed lines are still dropped silently.** A line like `Book the room | Tom Becker` with no due field is skipped, and nothing counts it. The charter constrains that parsing rule, so I didn't change it. Counting those lines would also pick up chatter like "Here are the action items:", so the number would be noisy. Say if you want it counted anyway.