# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue matches what the customer needs, the urgency fits the stakes (cases accept the levels a desk would defend, not one), the summary says what the customer asks for.
- Broken: a queue or urgency outside the lists, or a default (`general`, `normal`) where the model gave nothing valid, instead of `null`; the tier reaching the prompt, or the raise missing or doubled; hours not matching the final urgency; a summary over 120 characters or on several lines, or not the subject when the model gives none; more than one model call or a body past the cap in the prompt; an empty ticket reaching the model.
- Cases come from: built from the charter (the user gave no examples and the project holds no fixtures or logs). 41 cases: 11 core, one per charter line; real-model cases call Haiku 5.5, cases with a `stub` answer test the code around the seam and cost nothing.
- Graders: structural and reference checks only (`grader.py`), no model judge. `spoil_check.py` shows each check failing a spoiled output.
- Score: a case passes when most of 3 runs pass; the score is the share of cases that pass.
- Known failing from the start (the code contradicts the charter, which wins): tt-006, tt-027, tt-028, tt-029, tt-030: the code puts `general` and `normal` where the charter says `null`.
