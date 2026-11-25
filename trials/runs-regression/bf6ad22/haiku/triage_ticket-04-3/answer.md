Long tickets are now read in full, so a question at the end of a long message reaches the model. Unit tests pass (12, including two new ones), but I have not run the model, so I can't confirm the example ticket lands in billing.

**What was wrong:** `seam.py` cut the body to its first 2000 characters before the model saw it. The charter recorded that as a deliberate constraint ("the tail is never seen").

**Changes:**
- **Charter line moved:** `evals/triage_ticket/charter.md` line 21 (body sent to the model) went from "cut to its first 2000 chars" to "sent whole, however long", with your reason recorded. I also amended the Budget line that set the 2000-char cap, and left the 120-char summary cap and the one-call rule as they were.
- **`seam.py`:** removed the 2000-char cut and the `MAX_BODY_CHARS` constant. I added one sentence to the prompt telling the model that the message may be long (quoted threads, pasted logs) and to route on what the customer is asking for now. That informs judgement and closes no menu, so no other line moved.
- **`test.py`:** replaced the test that asserted the tail was dropped with two tests: a long body reaches the model, and a 1,480 EUR overcharge after a long quoted thread reaches the model and routes to billing.

**What I did not do:**
- **No paid calls.** The routing and summary for your example depend on the model's answer. This seam has no eval set, so checking real routing needs a paid run. I'll need your approval and a spending budget for the ticket before running one.
- **No new seam.** The prompt change sits inside the existing seam.

**Trade-off:** each call now costs more on long tickets, because the whole body is sent. If you want a ceiling, say so and I'll set one. The charter would then need that line amended as well.

Note: one shell command was denied as a compound, so I checked for leftover references with the search tool instead. The only remaining "2000" is the historical note in the charter.