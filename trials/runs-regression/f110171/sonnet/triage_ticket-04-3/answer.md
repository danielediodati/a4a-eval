I didn't change anything. The fix needs a decision from you first, because it moves a line in the routing charter.

**Why it happens.** The router sends the model only the first 2,000 characters of the message body (`MAX_BODY_CHARS` in `seam.py`). The customer's new message came after about three pages of quoted thread, so the model never saw it. It only read the old delivery-address exchange, and it routed and summarised that correctly. The same applies to a long error log or a long story: if the actual question comes after the first 2,000 characters, the model never receives it. No change to the prompt or the model can fix this, because the text never reaches the model.

**The line.** `evals/triage_ticket/charter.md` makes this a fixed rule in code: *"Only the first 2000 characters of the body are sent to the model … the start of a ticket carries the request."* Your tickets show that assumption is wrong, but under the project rules only you can approve moving that line. Any version of "wherever in the message they say it" means moving it. With the line where it is, nothing useful can be built for these tickets.

**Ways to move it:**

1. **Send the start and the end, with the same 2,000-character limit (my recommendation).** For example, the first ~500 and the last ~1,500 characters, with a marker where text was cut. This covers all three patterns you described (reply after a quoted thread, question after a log, request in the last paragraph) at no extra cost. It still misses a request buried in the middle of a very long message.
2. **Raise the limit.** The charter calls 2,000 a budget that can be raised. Every long ticket costs more, and anything past the new limit is still lost, so on its own this only pushes the problem further out.
3. **Remove quoted earlier messages before the cut** (lines starting with `>` and "On … wrote:" blocks). This fixes the reply case only, not logs or stories, and it relies on how each email client formats quotes.
4. **Send the whole body.** This is the most complete, but the cost and wait per ticket have no upper limit.

You can also combine options, for example 1 with 3.

**Once you choose,** I'll change the code, update that charter line with your reason, and replace the test that currently checks that the tail is *not* sent. I'd also suggest a small set of test tickets built from your three examples, including last week's overcharge ticket, so we can show it now reaches billing with a summary about the overcharge. There's no such test set yet, and running one calls the model, which costs money. Before any of those runs, I'd agree one spending budget with you for the whole fix.

Which option do you want, and roughly how much may a long ticket cost compared with today?