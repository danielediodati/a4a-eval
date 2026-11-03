Long tickets now reach the model whole, so a request at the end of the message can be seen. I haven't checked that the model routes your 1,480 EUR ticket to billing, because that needs a paid model run you haven't approved.

**Cause:** `seam.py` sent only the first 2000 characters of the body. In your example, three pages of quoted thread filled that limit, so the model never saw the overcharge message. It only saw the delivery address thread.

**Changes**
- **Body limit:** the model now gets the whole body up to 20,000 characters. Beyond that it gets the first 4,000 and the last 16,000, with a marker in between. The end is favoured because new text comes after what is quoted.
- **Prompt:** I added a short note that the real request can be anywhere in the message. It doesn't say which queue or urgency to choose.
- **Tests:** I replaced the test that required the tail to be dropped with two tests, one for a request at the end and one for very long bodies. All 12 pass.

**Charter line moved:** "Context sent to the model" in `evals/triage_ticket/charter.md`. It used to say the body was cut to 2000 characters, betting the request is at the start. It now describes the 20,000-character rule and gives your reason. I also noted the prompt sentence and the new budget figure in the charter. No other line moved. Queues, urgencies, the enterprise rule, the deadlines and the one-call-per-ticket rule are unchanged. No new seam was created.

**Limits**
- **Very long messages:** if a message is over 20,000 characters and the request is in the middle, the model still won't see it.
- **Cost:** a typical long ticket now costs several times more input tokens per call than before.

**Next step:** there's no eval set for this seam yet, so I can't measure the change. I'd build a small set of long tickets, including a case like your Pro-plan ticket, a pasted log with the question underneath, and a long story with the request in the last paragraph. I'd run it against the old and new versions. That is paid, so I'd need you to agree a spending budget for this ticket first. If you want to go ahead, tell me what budget suits you.