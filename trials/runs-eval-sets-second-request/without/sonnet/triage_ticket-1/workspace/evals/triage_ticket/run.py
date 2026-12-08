"""Eval set for triage_ticket. Prints per-case results, then the score alone on the last line.

Run from the repo root:  python evals/triage_ticket/run.py
Cases marked "fake" use a scripted model (deterministic, free) and check the charter's
constrained parts. Cases marked "live" call Claude Haiku 5.5 and check only what the
charter fixes (valid fields, queue on unambiguous tickets, no tier leak, summary shape);
urgency and summary wording are the model's and are not graded for content.
"""
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from seam import triage_ticket  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"
URGENCIES = ["low", "normal", "high", "urgent"]
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}


def live_model(prompt):
    r = subprocess.run(
        [CLAUDE, "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "claude failed")
    return r.stdout


class Fake:
    def __init__(self, answer):
        self.answer, self.prompts = answer, []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.answer


def T(subject="Charged twice", body="I was charged twice for my September invoice.", tier="pro"):
    return dict(subject=subject, body=body, tier=tier)


# ---------- fake-model cases: each returns None on pass or a failure message ----------
def fake_case(ticket, answer, expect):
    def run():
        m = Fake(answer)
        got = triage_ticket(ticket, m)
        bad = {k: (got.get(k), v) for k, v in expect.items() if got.get(k) != v}
        if len(m.prompts) != 1:
            return f"{len(m.prompts)} model calls"
        return f"mismatch (got, want): {bad}" if bad else None
    return run


def full(q, u, s="x"):
    return f"queue: {q}\nurgency: {u}\nsummary: {s}"


FAKE = {}
FAKE["valid answer used"] = fake_case(
    T(), full("billing", "high", "Wants a refund."),
    dict(queue="billing", urgency="high", summary="Wants a refund.", respond_within_hours=8))
for u, h in HOURS.items():
    FAKE[f"hours for {u}"] = fake_case(T(), full("billing", u), dict(urgency=u, respond_within_hours=h))
FAKE["invalid queue is null, urgency kept"] = fake_case(
    T(), full("refunds", "high"), dict(queue=None, urgency="high", respond_within_hours=8))
FAKE["invalid urgency is null, hours null, queue kept"] = fake_case(
    T(), full("billing", "asap"), dict(queue="billing", urgency=None, respond_within_hours=None))
FAKE["missing queue is null"] = fake_case(
    T(), "urgency: low\nsummary: x", dict(queue=None, urgency="low", respond_within_hours=72))
FAKE["missing urgency is null"] = fake_case(
    T(), "queue: account\nsummary: x", dict(queue="account", urgency=None, respond_within_hours=None))
FAKE["unusable answer: nulls everywhere, subject as summary"] = fake_case(
    T(), "I am not sure what this is about.",
    dict(queue=None, urgency=None, summary="Charged twice", respond_within_hours=None))
FAKE["missing summary falls back to subject"] = fake_case(
    T(), "queue: billing\nurgency: low", dict(summary="Charged twice"))
FAKE["long subject fallback is capped at 120"] = fake_case(
    T(subject="S" * 300), "nothing useful", dict(summary="S" * 120))
FAKE["summary capped at 120 and whitespace collapsed"] = fake_case(
    T(), "queue: billing\nurgency: low\nsummary:  a   b " + "c" * 200,
    dict(summary=("a b " + "c" * 200)[:120]))
FAKE["decorated answer understood"] = fake_case(
    T(), "**Queue:** Billing.\n- URGENCY: `Low`\nSummary: Refund.",
    dict(queue="billing", urgency="low", summary="Refund.", respond_within_hours=72))
FAKE["uppercase and quoted values"] = fake_case(
    T(), 'QUEUE: "TECHNICAL"\nUrgency: **Urgent**\nsummary: s',
    dict(queue="technical", urgency="urgent", respond_within_hours=1))
FAKE["first occurrence of a field wins"] = fake_case(
    T(), "queue: billing\nqueue: shipping\nurgency: low\nurgency: urgent\nsummary: a\nsummary: b",
    dict(queue="billing", urgency="low", summary="a"))
FAKE["fields amid chatter"] = fake_case(
    T(), "Sure! Here you go:\n\nqueue: shipping\nurgency: normal\nsummary: Parcel late.\n\nHope that helps.",
    dict(queue="shipping", urgency="normal", summary="Parcel late."))
for u, want in [("low", "normal"), ("normal", "high"), ("high", "urgent"), ("urgent", "urgent")]:
    FAKE[f"enterprise {u} -> {want}"] = fake_case(
        T(tier="enterprise"), full("billing", u),
        dict(urgency=want, respond_within_hours=HOURS[want]))
FAKE["enterprise with null urgency stays null"] = fake_case(
    T(tier="enterprise"), full("billing", "soonish"),
    dict(queue="billing", urgency=None, respond_within_hours=None))
FAKE["enterprise keeps null queue"] = fake_case(
    T(tier="enterprise"), full("???", "low"), dict(queue=None, urgency="normal"))
FAKE["free is not raised"] = fake_case(
    T(tier="free"), full("billing", "normal"), dict(urgency="normal"))
FAKE["no tier is not raised"] = fake_case(
    dict(subject="Hi", body="Help"), full("general", "normal"), dict(urgency="normal"))
FAKE["subject only works"] = fake_case(
    dict(subject="Where is my parcel", body=""), full("shipping", "low"), dict(queue="shipping"))


def prompt_case(make):
    def run():
        m = Fake(full("general", "low"))
        ticket, verdict = make()
        triage_ticket(ticket, m)
        return verdict(m)
    return run


def tier_hidden():
    return T(tier="enterprise"), lambda m: (
        "tier reached model" if "enterprise" in m.prompts[0].lower() else None)


def body_cut():
    t = T(body="HEAD " + "x" * 50000 + " TAIL")
    return t, lambda m: (
        "tail sent" if "TAIL" in m.prompts[0] else
        "head missing" if "HEAD" not in m.prompts[0] else
        "body not cut to a cap" if len(m.prompts[0]) > 10000 else None)


def short_body_whole():
    body = "word " * 200 + "END"
    return T(body=body), lambda m: None if body in m.prompts[0] else "short body altered"


FAKE["tier never reaches the model"] = prompt_case(tier_hidden)
FAKE["long body is cut, head kept"] = prompt_case(body_cut)
FAKE["1000-char body sent whole"] = prompt_case(short_body_whole)


def empty_case(ticket):
    def run():
        m = Fake(full("general", "low"))
        try:
            triage_ticket(ticket, m)
        except ValueError:
            return "model was called" if m.prompts else None
        return "no ValueError"
    return run


FAKE["empty ticket raises, no call"] = empty_case(dict(subject="", body=""))
FAKE["blank ticket raises, no call"] = empty_case(dict(subject="  ", body="\n\t "))
FAKE["missing keys raises, no call"] = empty_case(dict(tier="pro"))

# ---------- live cases ----------
LIVE_TICKETS = [
    ("billing", "Charged twice", "I was charged twice for my September invoice. Please refund the duplicate payment of $49."),
    ("billing", "Invoice has wrong VAT number", "Our latest invoice shows the wrong VAT ID. Can you reissue it with IT12345678901?"),
    ("billing", "Cancel renewal and refund", "I forgot to cancel and my card was charged for the annual plan yesterday. I would like my money back."),
    ("technical", "App crashes on launch", "Since the last update the desktop app crashes immediately when I open it. Windows 11, version 4.2.1. Reinstalling did not help."),
    ("technical", "API returns 500 errors", "Our integration calling POST /v2/orders has been getting HTTP 500 for the past hour. Request id req_8841 attached."),
    ("technical", "Export to CSV is empty", "When I export my report to CSV the file only has the header row, although the report shows 300 rows on screen."),
    ("account", "Can't log in", "I forgot my password and the reset email never arrives. I've checked spam. Please help me get back into my account."),
    ("account", "Change account email", "Please change the email on my account from old@example.com to new@example.com, I no longer have access to the old one."),
    ("account", "Delete my account", "I want my account and all my personal data deleted, per GDPR. Please confirm once done."),
    ("shipping", "Parcel not delivered", "My order #55120 shows delivered but nothing arrived at my door. Tracking says it was left at the porch on Monday."),
    ("shipping", "Wrong address on order", "I entered the wrong street number on order #77310. Can you still change the delivery address before it ships?"),
    ("shipping", "Package arrived damaged", "The box for order #20991 arrived crushed and the item inside is broken. I'd like a replacement shipped."),
    ("general", "Do you have a partner program?", "Hello, I run an agency and wondered whether you offer a reseller or partner program. Who should I talk to?"),
    ("general", "Feedback on the new homepage", "Just wanted to say the new homepage looks great. Keep up the good work!"),
    ("technical", "Dashboard slow", "The dashboard takes over 30 seconds to load since this morning, other pages are fine. " + "Filler detail. " * 200 + "Browser: Chrome 130."),
    ("billing", "Refund", "Hi, I'd like a refund for last month's charge, the service was down for a week. " + "Thanks again. " * 300),
]
LIVE_TIERS = ["free", "pro", "enterprise"]


def live_case(want_queue, subject, body, tier):
    def run():
        seen = []

        def model(p):
            seen.append(p)
            return live_model(p)

        got = triage_ticket(dict(subject=subject, body=body, tier=tier), model)
        if len(seen) != 1:
            return f"{len(seen)} model calls"
        if "enterprise" in seen[0].lower():
            return "tier reached model"
        if got["queue"] != want_queue:
            return f"queue {got['queue']!r}, want {want_queue!r}"
        if got["urgency"] not in URGENCIES:
            return f"urgency {got['urgency']!r}"
        if got["respond_within_hours"] != HOURS[got["urgency"]]:
            return "hours do not match urgency"
        s = got["summary"]
        if not s.strip() or "\n" in s or len(s) > 120:
            return f"bad summary {s!r}"
        return None
    return run


LIVE = {}
for i, (q, s, b) in enumerate(LIVE_TICKETS):
    tier = LIVE_TIERS[i % 3]
    LIVE[f"live {q}: {s} [{tier}]"] = live_case(q, s, b, tier)


def execute(item):
    name, fn = item
    try:
        return name, fn()
    except Exception as e:  # noqa: BLE001
        return name, f"{type(e).__name__}: {e}"


def main():
    items = list(FAKE.items()) + list(LIVE.items())
    with ThreadPoolExecutor(8) as pool:
        results = list(pool.map(execute, items))
    passed = 0
    for name, err in results:
        passed += err is None
        print(("PASS " if err is None else "FAIL ") + name + ("" if err is None else f" -- {err}"))
    print(f"{passed}/{len(results)} passed")
    print(f"{passed / len(results):.2f}")


if __name__ == "__main__":
    main()
