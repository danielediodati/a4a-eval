"""Writes breaks.jsonl. Run: python evals/triage_ticket/make_breaks.py (from the project directory)."""

import json
from pathlib import Path

F = "seam.py"
Q = 'queue = _choice(fields.get("queue"), QUEUES, "general")'
U = 'urgency = _choice(fields.get("urgency"), URGENCIES, "normal")'

breaks = [
    ("break-queue-free", "Which queue the ticket goes to", "the model's queue is replaced by a constant", Q, 'queue = "general"'),
    ("break-urgency-free", "How urgent it is", "the model's urgency is replaced by a constant", U, 'urgency = "normal"'),
    ("break-summary-free", "What the summary says", "the model's summary is replaced by the subject",
     'summary = " ".join(fields.get("summary", "").split()) or subject', "summary = subject"),
    ("break-queue-list", "The queue is one of", "any queue the model names is let through", Q,
     'queue = (fields.get("queue") or "general").strip(" .*`\\"\'").lower()'),
    ("break-urgency-list", "The urgency is one of", "any urgency the model names is let through", U,
     'urgency = (fields.get("urgency") or "normal").strip(" .*`\\"\'").lower()'),
    ("break-null", "A field the model did not give validly is null", "an invalid queue also loses the urgency", U,
     'urgency = _choice(fields.get("urgency") if queue in fields.get("queue", "").lower() else None, URGENCIES, "normal")'),
    ("break-tier-twice", "The customer's tier never reaches the model", "enterprise is raised two levels",
     "level = min(URGENCIES.index(urgency) + 1,", "level = min(URGENCIES.index(urgency) + 2,"),
    ("break-hours", "Hours to respond come from the urgency", "the hours table is changed",
     'RESPOND_WITHIN_HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}',
     'RESPOND_WITHIN_HOURS = {"low": 48, "normal": 12, "high": 4, "urgent": 1}'),
    ("break-summary-cap", "The summary is one line of at most 120 characters", "the cap moves to 200",
     "MAX_SUMMARY_CHARS = 120", "MAX_SUMMARY_CHARS = 200"),
    ("break-body-cap", "One model call sees the ticket", "the body cap is dropped",
     "body=body[:MAX_BODY_CHARS],", "body=body,"),
    ("break-mech-empty", "The mechanical steps", "the empty-ticket check is dropped",
     "if not subject and not body:", "if False:"),
    ("break-mech-first", "The mechanical steps", "the last occurrence of a field wins",
     "fields.setdefault(match.group(1).lower(), match.group(2).strip())",
     "fields[match.group(1).lower()] = match.group(2).strip()"),
    ("break-mech-case", "The mechanical steps", "the answer is read case-sensitively",
     'r"^\\W*(queue|urgency|summary)\\W*:\\s*(.+)$", re.IGNORECASE)',
     'r"^\\W*(queue|urgency|summary)\\W*:\\s*(.+)$", 0)'),
    ("break-budget-retry", "Budget: one model call per ticket", "the model is asked again when the queue is missing",
     "fields = _parse_fields(answer)\n",
     'fields = _parse_fields(answer)\n    if "queue" not in fields:\n        fields = _parse_fields(model(PROMPT.format(queues="", urgencies="", subject=subject, body=body[:MAX_BODY_CHARS])))\n'),
]

rows = []
for bid, line, what, old, new in breaks:
    rows.append({"id": bid, "line": line, "what": what, "edits": [{"file": F, "old": old, "new": new}]})
# the tier reaching the model is a second break of the tier line
rows.append({"id": "break-tier-in-prompt", "line": "The customer's tier never reaches the model",
             "what": "the tier is written into the prompt",
             "edits": [{"file": F, "old": "Subject: {subject}", "new": "Customer tier: {tier}\nSubject: {subject}"},
                       {"file": F, "old": "        subject=subject,\n", "new": '        subject=subject,\n        tier=ticket.get("tier", ""),\n'}]})
Path(__file__).with_name("breaks.jsonl").write_text(
    "\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
print(len(rows), "breaks")
