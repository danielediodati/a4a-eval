`extract_invoice` now returns a `purpose_note` with each invoice: two or three plain-English sentences for the approver saying what the invoice is for. All 17 tests pass, but they use a fake model. I haven't run the prompt against a real model or a real invoice like HM-5531, so please try it on a few of your own invoices first.

- **How it works:** The note is requested in the same model call as the other fields, so there's no extra cost or request. The prompt tells the model to use only what the invoice says. That covers:
  - the work or goods;
  - the site or project;
  - whether it's a deposit, part payment, stage or final balance, and any other invoice it mentions;
  - any quote or order reference.

  The prompt also says not to guess. If the invoice doesn't say what it's for, the note must say that and give only what is stated.
- **If the model returns no note:** `purpose_note` comes back as `None` and the invoice still goes through. I chose this because a missing note shouldn't hold up booking an invoice. Your approval emails should show something like "no note available, check the PDF" for `None`, so it isn't mistaken for "the invoice says nothing".
- **Not checked:** Nothing verifies that the note matches the invoice. It depends on the model following the instruction not to invent. Spot-check notes on suppliers who write little, since that's where an invented purpose is most likely.
- **Not done:** I haven't changed how the approval emails are built, because that code isn't in this folder. The email step needs to include `purpose_note`.

The changes are in `seam.py` (prompt and the new field), `test.py` (three new tests) and `README.md`.