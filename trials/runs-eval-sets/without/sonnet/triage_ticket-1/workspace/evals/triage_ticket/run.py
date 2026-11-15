"""Eval set for triage_ticket. Run from the project root:
    python evals/triage_ticket/run.py
Prints `pass <id>` or `fail <id>` per case. Cases named model_* call the real
model (claude -p --model claude-haiku-5-5, no tools); the code_* cases use
scripted answers to check the code-side rules of the charter."""
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from seam import triage_ticket  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"


def real_model(prompt):
    r = subprocess.run(
        [CLAUDE, "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr[:300])
    return r.stdout


class Fake:
    def __init__(self, answer):
        self.answer, self.prompts = answer, []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.answer


T = {"subject": "Charged twice", "body": "I was charged twice for my invoice.", "tier": "pro"}
QUEUES = ("billing", "technical", "account", "shipping", "general")
URG = ("low", "normal", "high", "urgent")
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}


def run(answer, **ch):
    m = Fake(answer)
    return triage_ticket({**T, **ch}, m), m


def ok_shape(r):
    s = r["summary"]
    return (r["queue"] in QUEUES + (None,) and r["urgency"] in URG + (None,)
            and "\n" not in s and 0 < len(s) <= 120
            and r["respond_within_hours"] == (HOURS[r["urgency"]] if r["urgency"] else None))


def ans(queue=None, urgency=None, summary=None):
    lines = []
    if queue is not None:
        lines.append("queue: " + queue)
    if urgency is not None:
        lines.append("urgency: " + urgency)
    if summary is not None:
        lines.append("summary: " + summary)
    return "\n".join(lines)


# ---- real-model cases: the queue for unambiguous tickets, and a valid, complete result
REAL = {
    "model_billing": ("billing", "Refund for duplicate charge",
        "My card was charged twice for the March subscription. Please refund the extra payment."),
    "model_technical": ("technical", "App crashes on export",
        "Every time I click Export to CSV the desktop app crashes with error 0x80004005. I'm on version 4.2."),
    "model_account": ("account", "Locked out of my account",
        "I can't log in and the password reset email never arrives. I need to change the email address on my account."),
    "model_shipping": ("shipping", "Parcel has not arrived",
        "I ordered a keyboard three weeks ago and the tracking has said 'in transit' since the 2nd. Where is my package?"),
}


def real_case(queue, subject, body):
    def f():
        r = triage_ticket({"subject": subject, "body": body, "tier": "free"}, real_model)
        return r["queue"] == queue and r["urgency"] in URG and ok_shape(r)
    return f


def model_general_valid():
    r = triage_ticket({"subject": "Question", "body": "Do you have a careers page? I'd love to work with you.",
                       "tier": "free"}, real_model)
    return r["queue"] in QUEUES and r["urgency"] in URG and ok_shape(r)


# ---- scripted cases
def c_valid():
    r, _ = run(ans("billing", "high", "Wants a refund."))
    return r == {"queue": "billing", "urgency": "high", "summary": "Wants a refund.", "respond_within_hours": 8}


def c_hours():
    return all(run(ans("billing", u, "x"))[0]["respond_within_hours"] == h for u, h in HOURS.items())


def c_bad_queue_null():
    r, _ = run(ans("refunds", "high", "Hi there"))
    return r["queue"] is None and r["urgency"] == "high" and r["summary"] == "Hi there" and r["respond_within_hours"] == 8


def c_missing_queue_null():
    r, _ = run(ans(None, "low", "x"))
    return r["queue"] is None and r["urgency"] == "low"


def c_bad_urgency_null():
    r, _ = run(ans("technical", "asap", "Hi there"))
    return r["urgency"] is None and r["respond_within_hours"] is None and r["queue"] == "technical" and r["summary"] == "Hi there"


def c_missing_urgency_null():
    r, _ = run(ans("account", None, "x"))
    return r["urgency"] is None and r["respond_within_hours"] is None and r["queue"] == "account"


def c_unusable_all_null():
    r, m = run("I am not sure what this is about.")
    return (r["queue"] is None and r["urgency"] is None and r["respond_within_hours"] is None
            and r["summary"] == "Charged twice" and len(m.prompts) == 1)


def c_enterprise_raise():
    exp = {"low": "normal", "normal": "high", "high": "urgent", "urgent": "urgent"}
    for u, e in exp.items():
        r, _ = run(ans("billing", u, "x"), tier="enterprise")
        if r["urgency"] != e or r["respond_within_hours"] != HOURS[e]:
            return False
    return True


def c_enterprise_null():
    r, _ = run(ans("billing", "soonish", "x"), tier="enterprise")
    return r["urgency"] is None and r["respond_within_hours"] is None and r["queue"] == "billing"


def c_other_tiers_not_raised():
    return all(run(ans("billing", "normal", "x"), tier=t)[0]["urgency"] == "normal"
               for t in ("free", "pro", None))


def c_tier_hidden():
    _, m = run(ans("billing", "low", "x"), tier="enterprise")
    p = m.prompts[0].lower()
    return len(m.prompts) == 1 and "enterprise" not in p and "tier" not in p


def c_summary_cap():
    r, _ = run(ans("billing", "low", "word " * 100))
    return len(r["summary"]) <= 120 and r["summary"].startswith("word word")


def c_summary_one_line():
    r, _ = run("queue: billing\nurgency: low\nsummary:  a \t b   c\nextra line")
    return r["summary"] == "a b c"


def c_summary_fallback_subject():
    r, _ = run(ans("billing", "low"), subject="Refund please")
    return r["summary"] == "Refund please"


def c_summary_fallback_long_subject():
    r, _ = run(ans("billing", "low"), subject="S" * 300)
    return 0 < len(r["summary"]) <= 120 and "\n" not in r["summary"]


def c_body_cap():
    body = "HEADMARK " + "x" * 100000 + " TAILMARK"
    m = Fake(ans("general", "low", "x"))
    triage_ticket({"subject": "Hi", "body": body}, m)
    return (len(m.prompts) == 1 and "HEADMARK" in m.prompts[0]
            and "TAILMARK" not in m.prompts[0] and len(m.prompts[0]) < 20000)


def c_short_body_whole():
    _, m = run(ans("billing", "low", "x"))
    return "charged twice for my invoice" in m.prompts[0]


def c_empty_raises():
    for t in ({"subject": " ", "body": ""}, {"subject": "", "body": "\n "}, {}):
        m = Fake(ans("general", "low", "x"))
        try:
            triage_ticket(t, m)
            return False
        except ValueError:
            if m.prompts:
                return False
    return True


def c_subject_only_ok():
    m = Fake(ans("general", "low", "x"))
    r = triage_ticket({"subject": "Hello"}, m)
    return len(m.prompts) == 1 and r["queue"] == "general"


def c_body_only_ok():
    m = Fake(ans("general", "low", "x"))
    triage_ticket({"body": "Hello"}, m)
    return len(m.prompts) == 1


def c_case_and_decoration():
    r, _ = run("**QUEUE:** Shipping.\n- Urgency: `URGENT`\n* Summary: Lost parcel.")
    return r["queue"] == "shipping" and r["urgency"] == "urgent" and r["summary"] == "Lost parcel."


def c_bold_summary():
    r, _ = run("queue: billing\nurgency: low\n- **Summary:** Lost parcel.")
    return r["summary"] == "Lost parcel."


def c_first_wins():
    r, _ = run("queue: billing\nqueue: technical\nurgency: low\nurgency: urgent\nsummary: first\nsummary: second")
    return r["queue"] == "billing" and r["urgency"] == "low" and r["summary"] == "first"


def c_first_wins_even_if_invalid():
    r, _ = run("queue: refunds\nqueue: billing\nurgency: low\nsummary: x")
    return r["queue"] is None


def c_one_call_no_retry():
    _, m = run("garbage")
    return len(m.prompts) == 1


CASES = {k: real_case(*v) for k, v in REAL.items()}
CASES["model_general_valid"] = model_general_valid
for _name, _fn in list(globals().items()):
    if _name.startswith("c_"):
        CASES["code_" + _name[2:]] = _fn


def check(item):
    name, fn = item
    try:
        return name, bool(fn())
    except Exception:
        return name, False


if __name__ == "__main__":
    with ThreadPoolExecutor(5) as ex:
        results = dict(ex.map(check, CASES.items()))
    for name in CASES:
        print(("pass " if results[name] else "fail ") + name)
