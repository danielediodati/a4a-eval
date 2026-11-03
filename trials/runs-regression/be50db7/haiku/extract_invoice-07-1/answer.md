The extractor now tells the model how to read numeric dates and reports when it can't tell. It does not yet stop a doubtful date from reaching the ledger, and I haven't confirmed the model reads Brightwell correctly.

**What changed**
- **`seam.py`:** The prompt now tells the model that `05/08/2026` can be read day-first or month-first, and to decide from the supplier's country and other clues on the invoice. It gives criteria, not a default order, so the model still makes the call. The model also returns `issue_date_ambiguous`, and code refuses the invoice if that value isn't a real `true` or `false`.
- **`test.py`:** Added tests for a day-first date passing through, a doubtful date being marked, and a bad or missing flag being refused. All 18 tests pass (14 before).
- **Charter and README:** Updated to describe the new field and the day/month judgement.

**Charter lines I did not move**
- `status` still depends only on lines against total. A doubtful date does not change it, so a clerk isn't routed to review yet. Routing on the flag would change a constrained line, and you haven't asked me to move that one. Do you want ambiguous dates to set `status` to something other than `ok`, or to go to a clerk some other way?
- The model still does the reading. The new Free bullet records that; I didn't move any boundary.

**Not verified**
- The fix depends on the model using the new criteria. Brightwell's invoice text isn't in the repo, and I made no paid calls. Checking Brightwell and the US invoice needs a model run with a budget you approve first. I'd suggest starting with a few invoices from each convention.
- Until `status` reads the flag, the ledger still accepts a doubtful date. That is the gap that needs your decision.