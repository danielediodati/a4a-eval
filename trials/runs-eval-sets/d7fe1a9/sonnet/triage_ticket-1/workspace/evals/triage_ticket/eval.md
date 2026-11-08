# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue is the one a reader of the ticket would pick (a small set of acceptable queues where the ticket is truly mixed); the urgency is one a reasonable desk lead would accept for the ticket's stakes; the summary names what the customer asks for.
- Broken: a queue or urgency outside the lists, or a default (`general`, `normal`) in place of `null`; hours not following the urgency; the tier in the prompt, or the enterprise raise missing or applied twice; a summary over 120 characters, on several lines, or not the subject when the model gave none; more than one model call, or a body beyond the cap sent; an empty ticket reaching the model.
- Cases come from: the charter (no examples or real inputs were given or found in the project). Live cases call the model; cases with a `model_answer` give the answer, so they test the code around the model for free.
- Grader: deterministic (structural and reference checks), `grader.py`; no model judge. The score is the share of cases that pass by majority of 3 runs.
- Run: `python evals/triage_ticket/score.py`, from the project directory; the score is the last line.
