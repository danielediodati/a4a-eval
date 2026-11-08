# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue is one a desk agent would defend (cases with two defensible queues accept both); the urgency follows the content of the ticket and not its tone; the summary names what the customer needs and is not the subject copied.
- Broken: a queue or urgency outside the lists, or a default (`general`, `normal`) in place of `null`; the tier in the prompt; enterprise raised twice, or not at all, or past `urgent`; hours not 72/24/8/1 from the urgency (`null` for a `null` urgency); a summary over 120 characters or on several lines, or empty instead of the subject; more than one model call, or a body past the cap in the prompt; an empty ticket that reaches the model; a decorated or repeated answer misread (markers left in a value, the second occurrence winning).
- Cases come from: the project's `test.py` fixtures, then inputs built from the charter. 18 cases call the real model (Claude Haiku 5.5) for the free decisions; the other 27 script the model's answer, because the charter line they test is code. The grader is deterministic: invariants on every output, then exact fields or accepted sets.
