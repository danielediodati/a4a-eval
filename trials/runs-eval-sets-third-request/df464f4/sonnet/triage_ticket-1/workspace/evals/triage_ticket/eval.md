# triage_ticket eval

- Target: 0.90 on every case
- Good: the queue matches what the customer needs; urgency tracks real impact (outage, money, security high; thanks and curiosity low); the summary names the request.
- Broken: an out-of-list or missing field becomes a default instead of null; the tier reaches the model; hours do not follow urgency; a summary over 120 characters or on several lines; more than one model call; body beyond the cap sent; an empty ticket reaches the model; a later duplicate field wins.
- Cases come from: the charter (the user gave no examples and the project holds no fixtures or logs); fixed-answer cases for constrained lines, real Haiku 5.5 calls for free lines.
