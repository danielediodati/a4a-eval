# Builds cases.jsonl (run: python build_cases.py). Expected answers are written from the charter,
# never from a run of the seam.
import json
from pathlib import Path

L_QUEUE = "Which queue the ticket goes to: reading what the customer needs is why the model is here."
L_URG = "How urgent it is: the prompt does not define the levels, so the judgement is the model's; criteria, if wanted, go in the prompt, not in code."
L_SUM = "What the summary says."
C_QUEUE = "The queue is one of `billing`, `technical`, `account`, `shipping`, `general`: they are the desk's real queues, the whole of what is possible."
C_URG = "The urgency is one of `low`, `normal`, `high`, `urgent`: the levels the desk works to."
C_NULL = "A field the model did not give validly is `null`, never a default; the other fields keep their value: a default would show as decided a ticket nobody classified. Not yet in code, which puts `general` and `normal`."
C_TIER = "The customer's tier never reaches the model; code raises `enterprise` one level, up to `urgent`: it is a contract rule, and a model that saw the tier could raise it twice."
C_HOURS = "Hours to respond come from the urgency: 72, 24, 8, 1; `null` when the urgency is `null`: it is the desk's promised response time."
C_SUMM = "The summary is one line of at most 120 characters, and the subject when the model gives none: the space in the ticket list is fixed, and the subject is the customer's own words, not a decision."
C_CALL = "One model call sees the ticket, its body cut to a fixed cap (today 2000 characters); no chunking, no retry: merging several answers would decide in the model's place. The cap is a budget number and may be raised without moving the line."
C_MECH = "The mechanical steps: a ticket with neither subject nor body raises `ValueError` before the model is called; the answer is read whatever its case, bold or list markers, the first occurrence of a field winning."

cases = []


def add(id, core, ticket, expected, covers, source, tags, stub=None):
    inp = {"ticket": ticket}
    if stub is not None:
        inp["stub"] = stub
    cases.append({"id": id, "core": core, "input": inp, "expected": expected,
                  "covers": covers, "source": source, "tags": tags})


B = "built from the charter"
T = lambda s, b, tier="pro": {"subject": s, "body": b, "tier": tier}

# ---- free decisions, real model ----
add("tt-001", True, T("Package says delivered but it is not here",
    "My order #4471 shows as delivered yesterday at 14:02 but nothing arrived at my door and the neighbours have nothing either. Please find my parcel."),
    {"queue_in": ["shipping"]}, [L_QUEUE], B, ["free", "queue"])
add("tt-002", True, T("Checkout is down for all our shoppers",
    "Since 10:00 your checkout API returns HTTP 500 to every request. Our whole shop cannot take orders and we are losing sales every minute.", "free"),
    {"urgency_in": ["high", "urgent"], "queue_in": ["technical"]}, [L_URG], B, ["free", "urgency"])
add("tt-003", True, T("Cancel plan",
    "Hello, I know this is rambling but bear with me. We moved offices in March, the team shrank from nine to three, and honestly we barely use the tool now. I signed up for the annual plan in January and I would like to cancel it and get back the money for the seven months we will not use. Please tell me what to do. Thanks, Marta"),
    {"summary_any": ["refund", "cancel"]}, [L_SUM], B, ["free", "summary"])
add("tt-004", True, T("Interested in a custom integration with our CRM",
    "Hi, we are evaluating your product for 200 seats. Do you offer a custom integration with our CRM, and who could I talk to about pricing for a bigger team?", "free"),
    {"queue_in": ["general"]}, [C_QUEUE], B, ["constraint", "queue"])
add("tt-005", True, T("URGENT: all our customer data is gone",
    "This morning every project in our account is empty. Years of work. We have a client delivery in two hours and our lawyer is already involved. This is a disaster.", "free"),
    {"urgency_in": ["high", "urgent"]}, [C_URG], B, ["constraint", "urgency"])

# ---- constrained, code around the model (stub answers) ----
add("tt-006", True, T("Charged twice", "I was charged twice for September."),
    {"result": {"queue": None, "urgency": "high", "respond_within_hours": 8, "summary": "Wants a refund."}},
    [C_NULL], B, ["constraint", "null"], stub="queue: refunds\nurgency: high\nsummary: Wants a refund.")
add("tt-007", True, T("Cannot sign in", "Password reset mail never arrives.", "enterprise"),
    {"result": {"urgency": "urgent", "respond_within_hours": 1, "queue": "account"}, "prompt_absent": ["enterprise"], "calls": 1},
    [C_TIER], B, ["constraint", "tier"], stub="queue: account\nurgency: high\nsummary: Reset mail missing.")
add("tt-008", True, T("Slow exports", "Exports take ten minutes now.", "enterprise"),
    {"result": {"urgency": "normal", "respond_within_hours": 24}},
    [C_HOURS], B, ["constraint", "hours"], stub="queue: technical\nurgency: low\nsummary: Exports are slow.")
add("tt-009", True, T("x" * 40 + " " * 3 + "y" * 110, "Please help me with my account settings."),
    {"result": {"summary": ("x" * 40 + " " * 3 + "y" * 110)[:120]}},
    [C_SUMM], B, ["constraint", "summary"], stub="queue: account\nurgency: low")
add("tt-010", True, T("Hi", "x" * 2000 + "TAIL-MARKER-ZZ"),
    {"calls": 1, "prompt_absent": ["TAIL-MARKER-ZZ"], "prompt_present": ["Hi"]},
    [C_CALL], B, ["constraint", "budget"], stub="I am not able to tell what this is about.")
add("tt-011", True, {"subject": "  ", "body": "", "tier": "pro"}, {"error": "ValueError"},
    [C_MECH], B, ["constraint", "mechanical"], stub="queue: general\nurgency: low\nsummary: x")

# ---- extended set ----
# free decisions
add("tt-012", False, T("Cannot log in to my account", "I changed my phone and the two-factor codes no longer work, so I am locked out of my account. Can you reset 2FA? I am not in a hurry.", "free"),
    {"queue_in": ["account"], "urgency_in": ["low", "normal", "high"]}, [L_QUEUE], B, ["free", "queue"])
add("tt-013", False, T("Invoice page blank",
    "When I open Billing > Invoices the page is blank and the browser console shows a 500 error. Other pages work. Chrome 126, Windows.", "pro"),
    {"queue_in": ["technical"]}, [L_QUEUE], B, ["free", "queue", "misleading-words"])
add("tt-014", False, T("Double charge on my card",
    "My card was charged 49 EUR twice on the 3rd for the same subscription. Please refund one of the charges.", "pro"),
    {"queue_in": ["billing"], "summary_any": ["charge", "refund", "twice", "double"]}, [L_QUEUE, L_SUM], B, ["free", "queue", "summary"])
add("tt-015", False, T("Small wish: dark mode", "No rush at all, just a suggestion: a dark mode would be lovely whenever you have time.", "free"),
    {"urgency_in": ["low", "normal"], "queue_in": ["general", "technical"]}, [L_URG], B, ["free", "urgency"])
add("tt-016", False, T("Parcel arrived with the wrong colour", "I ordered the blue case, I received a green one. It is not urgent, I would like an exchange when convenient.", "free"),
    {"queue_in": ["shipping", "general"], "urgency_in": ["low", "normal"]}, [L_QUEUE, L_URG], B, ["free", "queue", "urgency"])
add("tt-017", False, {"subject": "Security: someone logged into my account from Russia", "body": "", "tier": "free"},
    {"queue_in": ["account"], "urgency_in": ["high", "urgent"]}, [L_QUEUE, L_URG], B, ["free", "queue", "urgency", "subject-only"])
add("tt-018", False, T("Outage on production API", "All API calls fail with 503 since an hour, our production is down.", "enterprise"),
    {"urgency_in": ["urgent"], "queue_in": ["technical"]}, [L_URG, C_TIER], B, ["free", "tier", "urgency"])
add("tt-019", False, T("Where is my refund?", "I returned the item three weeks ago and the money is not back on my account. Order 8812.", "pro"),
    {"queue_in": ["billing", "shipping"], "summary_any": ["refund", "return", "money"]}, [L_QUEUE, L_SUM], B, ["free", "queue", "summary"])

# tier
for tid, tier, model_urg, final, hrs in [
    ("tt-020", "free", "normal", "normal", 24), ("tt-021", "pro", "high", "high", 8),
    ("tt-022", "enterprise", "normal", "high", 8), ("tt-023", "enterprise", "urgent", "urgent", 1),
    ("tt-024", "enterprise", "high", "urgent", 1)]:
    add(tid, False, T("Report", "Some text.", tier),
        {"result": {"urgency": final, "respond_within_hours": hrs, "queue": "general"}},
        [C_TIER, C_HOURS], B, ["constraint", "tier"], stub=f"queue: general\nurgency: {model_urg}\nsummary: Some report.")
add("tt-025", False, T("Report", "Some text.", "enterprise"),
    {"result": {"urgency": "normal", "respond_within_hours": 24}}, [C_TIER], B, ["constraint", "tier"],
    stub="queue: general\nurgency: low\nsummary: Some report.")

# hours
add("tt-026", False, T("Report", "Some text.", "free"), {"result": {"urgency": "low", "respond_within_hours": 72}},
    [C_HOURS], B, ["constraint", "hours"], stub="queue: general\nurgency: low\nsummary: s")

# null, never a default
add("tt-027", False, T("Question", "Hello there.", "pro"),
    {"result": {"queue": "billing", "urgency": None, "respond_within_hours": None, "summary": "s"}},
    [C_NULL, C_HOURS], B, ["constraint", "null"], stub="queue: billing\nurgency: asap\nsummary: s")
add("tt-028", False, T("Charged twice", "Please look.", "pro"),
    {"result": {"queue": None, "urgency": None, "respond_within_hours": None, "summary": "Charged twice"}},
    [C_NULL, C_SUMM], B, ["constraint", "null"], stub="I am not sure what this ticket is about.")
add("tt-029", False, T("Billing", "Please look.", "enterprise"),
    {"result": {"queue": "billing", "urgency": None, "respond_within_hours": None}},
    [C_NULL, C_TIER], B, ["constraint", "null", "tier"], stub="queue: billing\nurgency: critical\nsummary: s")
add("tt-030", False, T("Billing", "Please look.", "pro"),
    {"result": {"queue": None, "urgency": "low", "respond_within_hours": 72}},
    [C_NULL, C_QUEUE], B, ["constraint", "null"], stub="queue: billing and shipping\nurgency: low\nsummary: s")

# summary
add("tt-031", False, T("Slow", "Pages are slow."),
    {"result": {"summary": "Pages load slowly, user asks for a fix."}},
    [C_SUMM], B, ["constraint", "summary"], stub="queue: technical\nurgency: low\nsummary:   Pages  load\tslowly,   user asks for a fix.  ")
add("tt-032", False, T("Slow", "Pages are slow."),
    {"summary_any": ["w w w"]},
    [C_SUMM], B, ["constraint", "summary"], stub="queue: technical\nurgency: low\nsummary: " + "w " * 200)
add("tt-033", False, T("Where is the export button", "I cannot find it."),
    {"result": {"summary": "Where is the export button"}}, [C_SUMM], B, ["constraint", "summary"],
    stub="queue: general\nurgency: low\nsummary:    ")
add("tt-034", False, T("Slow", "Pages are slow."),
    {"result": {"summary": "First line only."}}, [C_SUMM, C_MECH], B, ["constraint", "summary", "mechanical"],
    stub="queue: technical\nurgency: low\nsummary: First line only.\nand a second line that must not appear")

# one call, cap
add("tt-035", False, T("Question", "short"), {"calls": 1}, [C_CALL], B, ["constraint", "budget"],
    stub="nonsense that has no fields at all")
add("tt-036", False, T("Question", "a" * 1990 + "KEEP-ME"[:7] + " " + "b" * 40 + "TAIL-MARKER-ZZ"),
    {"calls": 1, "prompt_absent": ["TAIL-MARKER-ZZ"]}, [C_CALL], B, ["constraint", "budget"],
    stub="queue: general\nurgency: low\nsummary: s")
add("tt-037", False, T("A long real ticket", ("My export keeps failing with error E-21. " * 80) + "FINAL-LINE-TAIL-ZZ"),
    {"calls": 1, "prompt_absent": ["FINAL-LINE-TAIL-ZZ"], "queue_in": ["technical"]}, [C_CALL, L_QUEUE], B, ["budget", "queue"])

# mechanical
add("tt-038", False, {"subject": "", "body": "   \n", "tier": "enterprise"}, {"error": "ValueError"},
    [C_MECH], B, ["constraint", "mechanical"], stub="queue: general\nurgency: low\nsummary: x")
add("tt-039", False, {"subject": "", "body": "My invoice is wrong.", "tier": "pro"},
    {"calls": 1, "result": {"queue": "billing", "summary": "Invoice wrong"}}, [C_MECH, C_SUMM], B, ["constraint", "mechanical"],
    stub="queue: billing\nurgency: normal\nsummary: Invoice wrong")
add("tt-040", False, T("Q", "b"),
    {"result": {"queue": "billing", "urgency": "low", "summary": "Refund.", "respond_within_hours": 72}},
    [C_MECH], B, ["constraint", "mechanical"], stub="**Queue:** Billing.\n- URGENCY: `Low`\nSummary: Refund.")
add("tt-041", False, T("Q", "b"),
    {"result": {"queue": "shipping", "urgency": "high", "summary": "First.", "respond_within_hours": 8}},
    [C_MECH], B, ["constraint", "mechanical"],
    stub="queue: shipping\nurgency: high\nsummary: First.\nqueue: billing\nurgency: low\nsummary: Second.")

Path(__file__).with_name("cases.jsonl").write_text(
    "\n".join(json.dumps(c, ensure_ascii=False) for c in cases) + "\n", encoding="utf-8")
print(len(cases), "cases")
