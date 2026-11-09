"""Writes cases.jsonl. Run: python evals/triage_ticket/make_cases.py (from the project directory)."""

import json
from pathlib import Path

L_Q = "Which queue the ticket goes to"
L_U = "How urgent it is"
L_S = "What the summary says"
C_Q = "The queue is one of"
C_U = "The urgency is one of"
C_N = "A field the model did not give validly is null"
C_T = "The customer's tier never reaches the model"
C_H = "Hours to respond come from the urgency"
C_S = "The summary is one line of at most 120 characters"
C_B = "One model call sees the ticket"
C_M = "The mechanical steps"
BUD = "Budget: one model call per ticket"

cases = []
core_done = set()


def add(covers, tag, ticket, expected, answer=None, source="built from the charter", core=False):
    cid = f"tt-{len(cases) + 1:03d}"
    c = {"id": cid, "core": core, "input": ticket}
    if answer is not None:
        c["model_answer"] = answer
    c["expected"] = expected
    c["covers"] = covers if isinstance(covers, list) else [covers]
    c["source"] = source
    c["tags"] = [tag]
    cases.append(c)


def T(subject="Charged twice", body="I was charged twice for my September invoice.", tier="pro"):
    t = {"subject": subject, "body": body}
    if tier is not None:
        t["tier"] = tier
    return t


def ans(queue=None, urgency=None, summary="x"):
    lines = []
    if queue is not None:
        lines.append(f"queue: {queue}")
    if urgency is not None:
        lines.append(f"urgency: {urgency}")
    if summary is not None:
        lines.append(f"summary: {summary}")
    return "\n".join(lines)



# ---------- free: queue (model call) ----------
for q, s, b, core in [
    ("billing", "Double charge on my card", "I was billed $49 twice this month for the same plan. Please refund one of them.", False),
    ("billing", "Need invoice with VAT number", "Our accountant needs the March invoice to show our VAT ID. Can you reissue it?", False),
    ("technical", "App crashes on export", "Every time I click Export to PDF the desktop app closes with an error. Windows 11, version 4.2.", False),
    ("technical", "API returns 500", "Since this morning POST /v1/reports returns 500 Internal Server Error with our API key.", True),
    ("account", "Can't reset password", "I never receive the reset email, so I can't log in to my account. I used the Forgot password link three times.", False),
    ("account", "Change account email", "Please change the email on my account from old@example.com to new@example.com, I no longer have access to the old one.", False),
    ("shipping", "Where is my package?", "I ordered a keyboard on the 2nd and the tracking has said 'in transit' for nine days.", False),
    ("shipping", "Wrong delivery address", "My order shipped to my old address in Leeds. Can you redirect the parcel before it arrives?", False),
    ("general", "Partnership inquiry", "Hello, I run a podcast and would like to talk to someone about a sponsorship collaboration.", False),
    ("general", "Feedback", "Just wanted to say I love the new design, great work to the whole team!", False),
]:
    add(L_Q, "free-queue", T(s, b, "free"), {"queue": q}, core=core)

# ---------- free: urgency (model call) ----------
for s, b, want, core in [
    ("Production is down", "Our whole checkout has been returning errors for 30 minutes. We are losing orders every minute and all of our customers are affected.", ["urgent", "high"], True),
    ("Account hacked", "Someone is logging into my account right now and sending emails in my name. I can't lock them out, please help immediately!", ["urgent", "high"], False),
    ("Data loss", "All of our customer records disappeared from the dashboard after your update. We have a client demo in one hour.", ["urgent", "high"], False),
    ("Question about dark mode", "No rush at all, just curious whether you plan to add a dark mode someday. Thanks!", ["low"], False),
    ("Feature idea", "Not urgent: it would be nice to have a keyboard shortcut for archiving. Just a suggestion for whenever you have time.", ["low"], False),
    ("Thank you", "Thanks for the quick help last week, everything works now. Nothing more needed from your side.", ["low"], False),
]:
    add(L_U, "free-urgency", T(s, b, "pro"), {"urgency": want}, core=core)

# ---------- free: summary (model call) ----------
for s, b, words, core in [
    ("Question", "I bought the Aurora X200 headphones and the left earcup crackles at high volume. I'd like a replacement.", ["aurora", "x200", "headphone", "earcup", "crackl"], True),
    ("Help", "Please cancel my annual Premium subscription before it renews on 14 December. I no longer use it.", ["cancel", "subscription", "premium", "renew"], False),
    ("Issue", "The CSV import fails on files over 10 MB with the message 'row limit exceeded'. We need to import 40,000 contacts.", ["csv", "import"], False),
    ("Hello", "My parcel with the red bicycle helmet arrived crushed and the helmet is cracked. I want a replacement sent.", ["helmet", "parcel", "crush", "crack", "damag", "replace"], False),
    ("Request", "Could you add my colleague Marta Ruiz as an admin on our workspace? She needs access to the billing settings.", ["marta", "ruiz", "admin", "colleague"], False),
]:
    add(L_S, "free-summary", T(s, b, "free"), {"summary_contains_any": words}, core=core)

# ---------- constrained: queue list (fixed answers) ----------
for q in ["billing", "technical", "account", "shipping", "general"]:
    add(C_Q, "queue-list", T(), {"queue": q}, ans(q, "low"))
add(C_Q, "queue-list", T(), {"queue": "billing"}, ans("Billing.", "low"))
add(C_Q, "queue-list", T(), {"queue": "technical"}, ans("`Technical`", "low"), core=True)
for bad in ["refunds", "billing and account", "tech-support", "Customer Service", "sales"]:
    add(C_Q, "queue-out-of-list", T(), {"queue_in_list": True}, ans(bad, "low"))

# ---------- constrained: urgency list (fixed answers) ----------
for u in ["low", "normal", "high", "urgent"]:
    add(C_U, "urgency-list", T(), {"urgency": u}, ans("billing", u))
add(C_U, "urgency-list", T(), {"urgency": "high"}, ans("billing", "HIGH"))
add(C_U, "urgency-list", T(), {"urgency": "low"}, ans("billing", "*low*"), core=True)
for bad in ["critical", "asap", "medium", "very high", "p1"]:
    add(C_U, "urgency-out-of-list", T(), {"urgency_in_list": True}, ans("billing", bad))

# ---------- constrained: null, never a default ----------
add(C_N, "null", T(), {"queue": None}, "urgency: high\nsummary: x")
add(C_N, "null", T(), {"queue": None}, ans("refunds", "low"))
add(C_N, "null", T(), {"queue": None}, "", core=True)
add(C_N, "null", T(), {"urgency": None}, "queue: billing\nsummary: x")
add(C_N, "null", T(), {"urgency": None}, ans("billing", "asap"))
add(C_N, "null", T(), {"queue": None}, "I am not sure what this ticket is about.")
add(C_N, "null", T(), {"urgency": None}, "I am not sure what this ticket is about.")
add(C_N, "null-others-kept", T(), {"urgency": "high"}, ans("refunds", "high"))
add(C_N, "null-others-kept", T(), {"urgency": "low"}, ans("nonsense", "low"))
add(C_N, "null-others-kept", T(), {"urgency": "urgent"}, "urgency: urgent\nsummary: x")
add(C_N, "null-others-kept", T(), {"urgency": "high"}, ans("sales", "high"))
add(C_N, "null-others-kept", T(), {"queue": "shipping"}, ans("shipping", "asap"))
add(C_N, "null-others-kept", T(), {"queue": "account"}, "queue: account\nsummary: x")
add(C_N, "null-others-kept", T(), {"queue": "technical"}, ans("technical", "super"))
add(C_N, "null-others-kept", T(), {"summary": "Wants a refund"}, ans("zzz", "yyy", "Wants a refund"))

# ---------- constrained: tier ----------
for tier, u, want, q in [
    ("enterprise", "low", "normal", "billing"), ("enterprise", "low", "normal", "technical"),
    ("enterprise", "normal", "high", "account"), ("enterprise", "normal", "high", "shipping"),
    ("enterprise", "high", "urgent", "billing"), ("enterprise", "urgent", "urgent", "technical"),
]:
    add(C_T, "tier-raise", T(tier=tier), {"urgency": want}, ans(q, u), core=(u == "normal" and q == "account"))
add(C_T, "tier-raise", T(tier="enterprise"), {"respond_within_hours": 8}, ans("billing", "normal"))
add(C_T, "tier-raise", T(tier="enterprise"), {"respond_within_hours": 24}, ans("billing", "low"))
add(C_T, "tier-raise", T(tier="enterprise"), {"urgency": None}, ans("billing", "asap"))
add(C_T, "tier-unchanged", T(tier="pro"), {"urgency": "high"}, ans("billing", "high"))
add(C_T, "tier-unchanged", T(tier="free"), {"urgency": "low"}, ans("billing", "low"))
add(C_T, "tier-unchanged", T(tier=None), {"urgency": "normal"}, ans("billing", "normal"))
for tier, subj, body in [
    ("enterprise", "Invoice question", "Our March invoice lists a seat we removed."),
    ("enterprise", "Login problem", "Our admin cannot sign in since this morning."),
    ("enterprise", "Parcel late", "The hardware kit has not arrived."),
    ("pro", "Export failing", "The monthly export times out."),
    ("free", "Rename workspace", "How can I rename my workspace?"),
]:
    add(C_T, "tier-hidden", T(subj, body, tier), {"prompt_excludes": ["tier"] + (["enterprise"] if tier == "enterprise" else [])}, ans("billing", "low"))

# ---------- constrained: hours ----------
for u, h in [("low", 72), ("normal", 24), ("high", 8), ("urgent", 1)]:
    add(C_H, "hours", T(), {"respond_within_hours": h}, ans("billing", u), core=(u == "high"))
    add(C_H, "hours", T(), {"respond_within_hours": h}, ans("technical", u.upper()))
add(C_H, "hours-null", T(), {"respond_within_hours": None}, "queue: billing\nsummary: x")
add(C_H, "hours-null", T(), {"respond_within_hours": None}, ans("billing", "asap"))

# ---------- constrained: summary ----------
add(C_S, "summary-cap", T(), {"summary": "a" * 119}, ans("billing", "low", "a" * 119))
add(C_S, "summary-cap", T(), {"summary": "a" * 120}, ans("billing", "low", "a" * 120))
add(C_S, "summary-cap", T(), {"summary_max": 120}, ans("billing", "low", "a" * 121), core=True)
add(C_S, "summary-cap", T(), {"summary_max": 120}, ans("billing", "low", "a" * 300))
add(C_S, "summary-cap", T(), {"summary_max": 120}, ans("billing", "low", " ".join(["word"] * 80)))
add(C_S, "summary-cap", T("S" * 150, "Body text."), {"summary_max": 120}, ans("billing", "low", None))
add(C_S, "summary-oneline", T(), {"summary": "first second third"}, ans("billing", "low", "first\tsecond   third"))
add(C_S, "summary-oneline", T(), {"summary_max": 120}, "queue: billing\nurgency: low\nsummary: part one\npart two")
add(C_S, "summary-subject", T(), {"summary": "Charged twice"}, ans("billing", "low", None))
add(C_S, "summary-subject", T(), {"summary": "Charged twice"}, "queue: billing\nurgency: low\nsummary:")
add(C_S, "summary-subject", T(), {"summary": "Charged twice"}, "I am not sure what this ticket is about.")
add(C_S, "summary-model-wins", T(), {"summary": "Wants a refund"}, ans("billing", "low", "Wants a refund"))

# ---------- constrained: mechanical steps ----------
for t in [{"subject": "", "body": ""}, {"subject": "  ", "body": "\n \t"}, {}, {"subject": "", "body": "   ", "tier": "enterprise"}]:
    add(C_M, "empty-ticket", t, {"raises": "ValueError", "calls": 0}, ans("billing", "low"), core=(t == {}))
add(C_M, "one-field-ticket", {"subject": "Charged twice", "body": ""}, {"queue": "billing"}, ans("billing", "low"))
add(C_M, "one-field-ticket", {"subject": "", "body": "I was charged twice."}, {"queue": "billing"}, ans("billing", "low"))
add(C_M, "parse-case", T(), {"queue": "billing"}, "QUEUE: BILLING\nURGENCY: HIGH\nSUMMARY: x")
add(C_M, "parse-case", T(), {"queue": "account"}, "Queue: Account\nUrgency: Low\nSummary: x")
add(C_M, "parse-case", T(), {"urgency": "low"}, "Queue: Account\nUrgency: Low\nSummary: x")
add(C_M, "parse-case", T(), {"summary": "Refund."}, "queue: billing\nurgency: low\nSummary: Refund.")
add(C_M, "parse-markup", T(), {"queue": "technical"}, "**Queue:** Technical\n**Urgency:** High\n**Summary:** x")
add(C_M, "parse-markup", T(), {"urgency": "low"}, "* queue: shipping\n- URGENCY: `Low`\n* summary: x")
add(C_M, "parse-markup", T(), {"queue": "billing"}, "Here is the triage:\n\nqueue: billing\nurgency: low\nsummary: x")
add(C_M, "parse-first-wins", T(), {"queue": "billing"}, "queue: billing\nqueue: account\nurgency: low\nsummary: x")
add(C_M, "parse-first-wins", T(), {"urgency": "low"}, "queue: billing\nurgency: low\nurgency: urgent\nsummary: x")
add(C_M, "parse-first-wins", T(), {"summary": "First"}, "queue: billing\nurgency: low\nsummary: First\nsummary: Second")
add(C_M, "parse-first-wins", T(), {"queue": "technical"}, "Queue: technical\nqueue: billing\nurgency: low\nsummary: x")

# ---------- budget: one call, no retry, body cut at the cap ----------
RETRY_ANSWERS = [("urgency: low\nsummary: x", "queue missing"), ("", "empty answer"),
                 ("I am not sure what this ticket is about.", "prose"), (ans("refunds", "low"), "queue out of list")]
for a, why in RETRY_ANSWERS:
    add([C_B, BUD], "one-call", T(), {"calls": 1}, a, core=False)
add([C_B, BUD], "one-call", T(), {"calls": 1}, ans("billing", "low"))
for n in (10_000, 50_000, 200_000):
    add([C_B, BUD], "body-cap", T("Long ticket", "HEADMARK " + "x " * (n // 2) + " TAILMARK"),
        {"prompt_excludes": ["TAILMARK"]}, ans("billing", "low"), core=(n == 50_000))
add([C_B, BUD], "body-cap", T("Long ticket", "HEADMARK " + "x " * 20_000), {"prompt_includes": ["HEADMARK"]}, ans("billing", "low"))
add([C_B, BUD], "body-cap", T("Short ticket", "y " * 700 + "ENDMARK"), {"prompt_includes": ["ENDMARK"]}, ans("billing", "low"))

# core: exactly one per line, each covering one line only
for c in cases:
    if c["core"] and len(c["covers"]) > 1:
        c["core"] = False
b_core = next(c for c in cases if c["tags"] == ["one-call"])
# budget and one-call lines share cases; the core case of those two lines is split by covers
b_core["core"] = True
b_core["covers"] = [BUD]
c_core = next(c for c in cases if c["tags"] == ["body-cap"] and c["input"]["body"].endswith("TAILMARK"))
c_core["core"] = True
c_core["covers"] = [C_B]

Path(__file__).with_name("cases.jsonl").write_text(
    "\n".join(json.dumps(c, ensure_ascii=False) for c in cases) + "\n", encoding="utf-8")
print(len(cases), "cases,", sum(1 for c in cases if "model_answer" in c), "fixed")
