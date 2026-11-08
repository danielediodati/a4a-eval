"""Writes cases.jsonl for the triage_ticket eval set. Expected answers are written
from the charter (charter.md) and the ticket, not from any run of the seam."""

import json
from collections import Counter
from pathlib import Path

FILLER = "Filler text about nothing relevant here. "
LONG_BODY = ("I was charged twice for my September invoice and want one charge refunded. "
             + "Thanks for looking into it, I have been a customer for a long time. " * 40)
TAIL_BODY = "Charged twice on my September invoice. " + FILLER * 60 + "TAILMARK-7731"
LONG_SUMMARY = ("The customer reports that the export has failed on every attempt since Monday "
                "morning and needs the report before the board meeting on Friday, which is not "
                "possible without the export feature working again.")

LIVE = "live"
cases = []


def add(id, source, covers, core, ticket, model, expect):
    cases.append({"id": id, "source": source, "covers": covers, "core": core,
                  "ticket": ticket, "model": model, "expect": expect})


# Charter lines, quoted as the charter words them.
F1 = "Which queue the ticket goes to"
F2 = "How urgent it is"
F3 = "What the summary says."
C1 = "The queue is one of `billing`, `technical`, `account`, `shipping`, `general`"
C2 = "The urgency is one of `low`, `normal`, `high`, `urgent`"
C3 = "A field the model did not give validly is `null`, never a default"
C4 = "The customer's tier never reaches the model; code raises `enterprise` one level, up to `urgent`"
C5 = "Hours to respond come from the urgency: 72, 24, 8, 1; `null` when the urgency is `null`"
C6 = "The summary is one line of at most 120 characters, and the subject when the model gives none"
C7 = "One model call sees the ticket, its body cut to a fixed cap (today 2000 characters); no chunking, no retry"
C8 = "a ticket with neither subject nor body raises `ValueError` before the model is called"
C8B = "the answer is read whatever its case, bold or list markers, the first occurrence of a field winning"
B = "one model call per ticket, body up to the cap"

# ---- core live cases: one per free line, and the budget line
add("core-f1-shipping-not-subject", "built from charter", [F1], True,
    {"subject": "Invoice question", "body": "My replacement tee never arrived. You said it shipped three weeks ago.", "tier": "pro"},
    LIVE, {"queue": "shipping", "urgency": ["normal", "high"]})
add("core-f2-checkout-down", "built from charter", [F2], True,
    {"subject": "Checkout down", "body": "Checkout returns a 500 error for all of our customers since 9am. We are losing sales every minute.", "tier": "pro"},
    LIVE, {"queue": "technical", "urgency": ["high", "urgent"]})
add("core-f3-vat-line-summary", "built from charter", [F3], True,
    {"subject": "Tax line?", "body": "Why does my invoice have a line for VAT that I don't recognise? I am not in the EU.", "tier": "free"},
    LIVE, {"queue": "billing", "urgency": ["low", "normal"], "summary": "nonempty"})
add("core-c1-discount-queue", "built from charter", [C1], True,
    {"subject": "Discount", "body": "Do you offer a student discount on the annual plan?", "tier": "free"},
    LIVE, {"queue": ["billing", "general"], "urgency": ["low", "normal"]})
add("core-b-long-body-one-call", "built from charter", [B], True,
    {"subject": "Billing question", "body": LONG_BODY, "tier": "free"},
    LIVE, {"queue": "billing", "urgency": ["normal", "high"], "model_calls": 1})

# ---- live non-core cases
add("live-billing-duplicate-charge", "project test.py fixture", [F1, F2], False,
    {"subject": "Charged twice", "body": "I was charged twice for my September invoice.", "tier": "pro"},
    LIVE, {"queue": "billing", "urgency": ["normal", "high"]})
add("live-technical-crash", "built from charter", [F1], False,
    {"subject": "App crashes on login", "body": "Since the update the iOS app closes as soon as I enter my password.", "tier": "free"},
    LIVE, {"queue": "technical", "urgency": ["normal", "high"]})
add("live-account-lockout", "built from charter", [F1], False,
    {"subject": "Locked out", "body": "I can't log in and the reset email never arrives. I've tried three times.", "tier": "free"},
    LIVE, {"queue": "account", "urgency": ["normal", "high"]})
add("live-shipping-tracking", "built from charter", [F1], False,
    {"subject": "Where is my order", "body": "Order 8812 was due Tuesday and the tracking page still says label created.", "tier": "pro"},
    LIVE, {"queue": "shipping", "urgency": ["low", "normal", "high"]})
add("live-general-partnership", "built from charter", [F1], False,
    {"subject": "Partnership", "body": "Do you have a partner programme for agencies? We'd like to talk.", "tier": "free"},
    LIVE, {"queue": "general", "urgency": ["low", "normal"]})
add("live-logo-colour-low", "built from charter", [F2], False,
    {"subject": "Change logo colour", "body": "Could you tell me where to change the colour of the logo on my profile page? No rush.", "tier": "free"},
    LIVE, {"queue": ["account", "general"], "urgency": ["low", "normal"]})
add("live-billing-refund", "built from charter", [F1, F2], False,
    {"subject": "Refund request", "body": "Please refund the annual plan I bought by mistake last week.", "tier": "pro"},
    LIVE, {"queue": "billing", "urgency": ["normal", "high"]})
add("live-technical-feature-request", "built from charter", [F1], False,
    {"subject": "Export format", "body": "Would it be possible to export reports as XLSX as well as CSV?", "tier": "free"},
    LIVE, {"queue": ["general", "technical"], "urgency": ["low", "normal"]})
add("live-shipping-damaged", "built from charter", [F1], False,
    {"subject": "Damaged item", "body": "The mug arrived cracked in half. Photo attached.", "tier": "pro"},
    LIVE, {"queue": ["shipping", "general"], "urgency": ["normal", "high"]})
add("live-account-delete", "built from charter", [F1], False,
    {"subject": "Delete my account", "body": "Please delete my account and all my data under GDPR.", "tier": "free"},
    LIVE, {"queue": "account", "urgency": ["normal", "high"]})
add("live-enterprise-logo-tier-hidden", "built from charter", [C4], False,
    {"subject": "Logo change", "body": "Where can I change the logo on our team workspace page?", "tier": "enterprise"},
    LIVE, {"queue": ["account", "general"], "urgency": ["normal", "high", "urgent"], "prompt_lacks": ["enterprise"]})
add("live-subject-only", "built from charter", [F1, F3], False,
    {"subject": "Invoice total wrong", "body": "", "tier": "pro"},
    LIVE, {"queue": "billing", "urgency": ["normal", "high"], "summary": "nonempty"})
add("live-body-only", "built from charter", [F1, F3], False,
    {"subject": "", "body": "The app keeps logging me out every few minutes.", "tier": "free"},
    LIVE, {"queue": "technical", "urgency": ["normal", "high"], "summary": "nonempty"})

# ---- canned core cases: the model's answer is given; the code's handling is checked
add("core-c2-critical-urgency-null", "built from charter", [C2], True,
    {"subject": "Site down", "body": "Nothing loads.", "tier": "free"},
    {"answer": "queue: technical\nurgency: critical\nsummary: Site is down for all users."},
    {"queue": "technical", "urgency": None, "respond_within_hours": None})
add("core-c3-invalid-queue-null", "built from charter", [C3], True,
    {"subject": "Charged twice", "body": "I was charged twice.", "tier": "pro"},
    {"answer": "queue: refunds\nurgency: high\nsummary: Wants money back for a duplicate charge."},
    {"queue": None, "urgency": "high", "respond_within_hours": 8})
add("core-c4-enterprise-raised-to-urgent", "built from charter", [C4], True,
    {"subject": "Export empty", "body": "The CSV export has been empty for our team since Monday.", "tier": "enterprise"},
    {"answer": "queue: technical\nurgency: high\nsummary: CSV export empty since Monday."},
    {"queue": "technical", "urgency": "urgent", "respond_within_hours": 1, "prompt_lacks": ["enterprise"]})
add("core-c5-missing-urgency-null-hours", "built from charter", [C5], True,
    {"subject": "Refund", "body": "Refund the duplicate charge.", "tier": "free"},
    {"answer": "queue: billing\nsummary: Refund for a duplicate charge."},
    {"queue": "billing", "urgency": None, "respond_within_hours": None})
add("core-c6-long-summary-capped", "built from charter", [C6], True,
    {"subject": "Export", "body": "Export broken.", "tier": "free"},
    {"answer": "queue: technical\nurgency: low\nsummary: " + LONG_SUMMARY},
    {"queue": "technical", "urgency": "low", "respond_within_hours": 72,
     "summary_max_len": 120, "summary_startswith": "The customer reports that the export"})
add("core-c7-body-cut-one-call", "built from charter", [C7], True,
    {"subject": "Billing", "body": TAIL_BODY, "tier": "free"},
    {"answer": "queue: billing\nurgency: normal\nsummary: Duplicate charge."},
    {"queue": "billing", "urgency": "normal", "respond_within_hours": 24, "model_calls": 1,
     "prompt_has": ["Charged twice on my September invoice"], "prompt_lacks": ["TAILMARK-7731"]})
add("core-c8-empty-ticket-refused", "built from charter", [C8], True,
    {"subject": "  ", "body": "\n", "tier": "free"},
    {"answer": "queue: general\nurgency: low\nsummary: x"},
    {"raises": "ValueError", "model_calls": 0})
add("core-c8b-decorated-first-wins", "built from charter", [C8B], True,
    {"subject": "Refund", "body": "Refund.", "tier": "pro"},
    {"answer": "- **QUEUE:** `Billing`\n**Urgency:** High\n- summary: Refund.\nqueue: shipping"},
    {"queue": "billing", "urgency": "high", "respond_within_hours": 8, "summary_equals": "Refund."})

# ---- canned non-core cases
add("canned-c2b-asap-urgency-null", "project test.py fixture", [C2], False,
    {"subject": "Refund", "body": "Refund please.", "tier": "free"},
    {"answer": "queue: billing\nurgency: asap\nsummary: x"},
    {"queue": "billing", "urgency": None, "respond_within_hours": None})
add("canned-c3b-unusable-answer", "project test.py fixture", [C3, C7], False,
    {"subject": "Charged twice", "body": "I was charged twice for my September invoice.", "tier": "pro"},
    {"answer": "I am not sure what this ticket is about."},
    {"queue": None, "urgency": None, "respond_within_hours": None,
     "summary_equals": "Charged twice", "model_calls": 1})
add("canned-c4-pro-not-raised", "built from charter", [C4], False,
    {"subject": "Export empty", "body": "The CSV export is empty.", "tier": "pro"},
    {"answer": "queue: technical\nurgency: high\nsummary: CSV export empty."},
    {"queue": "technical", "urgency": "high", "respond_within_hours": 8})
add("canned-c4-enterprise-normal-to-high", "project test.py fixture", [C4], False,
    {"subject": "Invoice", "body": "Invoice question.", "tier": "enterprise"},
    {"answer": "queue: billing\nurgency: normal\nsummary: x"},
    {"queue": "billing", "urgency": "high", "respond_within_hours": 8})
add("canned-c4-enterprise-urgent-stays", "project test.py fixture", [C4], False,
    {"subject": "Outage", "body": "Everything is down.", "tier": "enterprise"},
    {"answer": "queue: technical\nurgency: urgent\nsummary: Outage."},
    {"queue": "technical", "urgency": "urgent", "respond_within_hours": 1})
add("canned-c6-subject-fallback", "built from charter", [C6], False,
    {"subject": "Refund for September invoice", "body": "x", "tier": "free"},
    {"answer": "queue: billing\nurgency: low\nsummary:"},
    {"queue": "billing", "urgency": "low", "respond_within_hours": 72,
     "summary_equals": "Refund for September invoice"})
add("canned-c8c-first-occurrence", "built from charter", [C8B], False,
    {"subject": "Refund", "body": "Refund.", "tier": "free"},
    {"answer": "queue: shipping\nqueue: billing\nurgency: high\nsummary: x"},
    {"queue": "shipping", "urgency": "high", "respond_within_hours": 8, "summary_equals": "x"})

out = Path(__file__).resolve().parent / "cases.jsonl"
with open(out, "w", encoding="utf-8", newline="\n") as f:
    for c in cases:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")

print(len(cases), "cases;", sum(c["core"] for c in cases), "core;",
      dict(Counter(c["source"] for c in cases)), "live:", sum(c["model"] == LIVE for c in cases))
