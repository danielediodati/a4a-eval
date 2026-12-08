"""Eval set for the triage_ticket seam. Prints `pass <id>` / `fail <id>` per case,
then the share of passing cases alone on the last line.

Offline cases use a scripted model and check what the charter fixes in code.
Live cases call Claude Haiku 5.5 and check only clear-cut judgements, leniently.
"""
import os
import shutil
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
from seam import triage_ticket  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"


def haiku(prompt):
    out = subprocess.run(
        [CLAUDE, "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    return out.stdout


class Fake:
    def __init__(self, answer):
        self.answer, self.prompts = answer, []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.answer


T = {"subject": "Charged twice", "body": "I was charged twice for my invoice.", "tier": "pro"}


def run(answer, **changes):
    return triage_ticket({**T, **changes}, Fake(answer))


def ans(q="billing", u="normal", s="x"):
    return "queue: %s\nurgency: %s\nsummary: %s" % (q, u, s)


CASES = []


def case(fn):
    CASES.append(fn)
    return fn


@case
def valid_answer_used():
    return run(ans("billing", "high", "Wants refund.")) == dict(
        queue="billing", urgency="high", summary="Wants refund.", respond_within_hours=8)


@case
def hours_follow_urgency():
    want = dict(low=72, normal=24, high=8, urgent=1)
    return all(run(ans(u=u))["respond_within_hours"] == h for u, h in want.items())


@case
def every_queue_accepted():
    return all(run(ans(q=q))["queue"] == q
               for q in ("billing", "technical", "account", "shipping", "general"))


@case
def unknown_queue_is_null_others_kept():
    r = run(ans("refunds", "high", "Hello."))
    return r["queue"] is None and r["urgency"] == "high" and r["summary"] == "Hello." \
        and r["respond_within_hours"] == 8


@case
def unknown_urgency_is_null_hours_null():
    r = run(ans("billing", "asap", "Hello."))
    return r["urgency"] is None and r["respond_within_hours"] is None \
        and r["queue"] == "billing" and r["summary"] == "Hello."


@case
def unusable_answer_all_null_summary_subject():
    return run("I am not sure what this is about.") == dict(
        queue=None, urgency=None, summary="Charged twice", respond_within_hours=None)


@case
def missing_queue_line_only_queue_null():
    r = run("urgency: low\nsummary: Hi.")
    return r["queue"] is None and r["urgency"] == "low" and r["respond_within_hours"] == 72


@case
def missing_urgency_line_only_urgency_null():
    r = run("queue: account\nsummary: Hi.")
    return r["urgency"] is None and r["queue"] == "account" and r["respond_within_hours"] is None


@case
def empty_value_is_null():
    r = run("queue:\nurgency: low\nsummary: Hi.")
    return r["queue"] is None and r["urgency"] == "low"


@case
def enterprise_raised_one_level():
    want = dict(low="normal", normal="high", high="urgent", urgent="urgent")
    return all(run(ans(u=u), tier="enterprise")["urgency"] == w for u, w in want.items())


@case
def enterprise_hours_from_raised_urgency():
    return run(ans(u="normal"), tier="enterprise")["respond_within_hours"] == 8


@case
def enterprise_null_urgency_stays_null():
    r = run(ans(u="asap"), tier="enterprise")
    return r["urgency"] is None and r["respond_within_hours"] is None and r["queue"] == "billing"


@case
def enterprise_unusable_answer_stays_null():
    r = run("no idea", tier="enterprise")
    return r["urgency"] is None and r["queue"] is None and r["respond_within_hours"] is None


@case
def other_tiers_not_raised():
    return all(run(ans(u="normal"), tier=t)["urgency"] == "normal" for t in ("free", "pro"))


@case
def missing_tier_not_raised():
    t = {k: v for k, v in T.items() if k != "tier"}
    return triage_ticket(t, Fake(ans(u="low")))["urgency"] == "low"


@case
def tier_never_reaches_model():
    m = Fake(ans())
    triage_ticket({**T, "tier": "enterprise"}, m)
    return len(m.prompts) == 1 and "enterprise" not in m.prompts[0].lower()


@case
def ticket_text_reaches_model_once():
    m = Fake(ans())
    triage_ticket({"subject": "Zebra subject", "body": "Quokka body", "tier": "pro"}, m)
    return len(m.prompts) == 1 and "Zebra subject" in m.prompts[0] and "Quokka body" in m.prompts[0]


@case
def decorated_answer_understood():
    r = run("**Queue:** Billing.\n- URGENCY: `Low`\n* Summary: Refund.")
    return (r["queue"], r["urgency"], r["summary"]) == ("billing", "low", "Refund.")


@case
def uppercase_answer_understood():
    r = run("QUEUE: TECHNICAL\nURGENCY: URGENT\nSUMMARY: Down.")
    return (r["queue"], r["urgency"]) == ("technical", "urgent")


@case
def first_occurrence_wins():
    r = run("queue: shipping\nqueue: billing\nurgency: low\nurgency: urgent\nsummary: A\nsummary: B")
    return (r["queue"], r["urgency"], r["summary"]) == ("shipping", "low", "A")


@case
def first_invalid_occurrence_still_wins():
    return run("queue: refunds\nqueue: billing\nurgency: low\nsummary: A")["queue"] is None


@case
def preamble_and_trailer_ignored():
    r = run("Sure!\n" + ans("account", "high", "Locked out.") + "\nHope that helps.")
    return (r["queue"], r["urgency"], r["summary"]) == ("account", "high", "Locked out.")


@case
def summary_capped_at_120():
    return run(ans(s="c" * 300))["summary"] == "c" * 120


@case
def summary_is_one_line():
    r = run("queue: billing\nurgency: low\nsummary:  a   b\tc \nextra line")
    return r["summary"] == "a b c" and "\n" not in r["summary"]


@case
def missing_summary_is_subject():
    r = run("queue: billing\nurgency: low")
    return r["summary"] == "Charged twice" and r["queue"] == "billing"


@case
def long_subject_fallback_capped():
    r = run("queue: billing\nurgency: low", subject="s" * 300)
    return len(r["summary"]) <= 120 and "\n" not in r["summary"]


@case
def body_cut_to_cap():
    m = Fake(ans())
    triage_ticket({"subject": "Hi", "body": "HEADMARK " + "x" * 50000 + " TAILMARK"}, m)
    return "HEADMARK" in m.prompts[0] and "TAILMARK" not in m.prompts[0] and len(m.prompts[0]) < 20000


@case
def short_body_not_cut():
    m = Fake(ans())
    triage_ticket({"subject": "Hi", "body": "word " * 100 + "ENDMARK"}, m)
    return "ENDMARK" in m.prompts[0]


@case
def no_retry_on_unusable_answer():
    m = Fake("garbage")
    triage_ticket(T, m)
    return len(m.prompts) == 1


def _refused(ticket):
    m = Fake(ans())
    try:
        triage_ticket(ticket, m)
    except ValueError:
        return m.prompts == []
    return False


@case
def empty_ticket_refused_before_model():
    return _refused({"subject": "", "body": ""}) and _refused({"subject": " ", "body": "\n "}) \
        and _refused({})


@case
def subject_only_ticket_works():
    m = Fake(ans("account", "low", "Hi."))
    r = triage_ticket({"subject": "Reset password"}, m)
    return r["queue"] == "account" and len(m.prompts) == 1


@case
def body_only_ticket_works():
    m = Fake(ans("shipping", "low", "Hi."))
    r = triage_ticket({"body": "Where is my parcel?"}, m)
    return r["queue"] == "shipping" and len(m.prompts) == 1


# ---- live cases: Claude Haiku 5.5 through the seam ----

def live(subject, body, queues, urgencies=None, tier="pro"):
    def check():
        r = triage_ticket({"subject": subject, "body": body, "tier": tier}, haiku)
        ok = r["queue"] in queues
        if urgencies is not None:
            ok = ok and r["urgency"] in urgencies
        s = r["summary"]
        return ok and bool(s) and "\n" not in s and len(s) <= 120 \
            and r["respond_within_hours"] is not None
    return check


LIVE = {
    "live_double_charge": live("Charged twice", "I was charged twice for my September invoice. Please refund one payment.", ("billing",)),
    "live_api_outage": live("API returning 500 on every request", "Our whole production integration has been down for 30 minutes. Every call to your API returns HTTP 500. We are losing orders.", ("technical",), ("high", "urgent")),
    "live_password_reset": live("Can't log in", "I forgot my password and the reset email never arrives. Can you help me get back into my account?", ("account",), ("low", "normal", "high")),
    "live_missing_parcel": live("Where is my order?", "My order #4521 was supposed to arrive last week and tracking has not moved in 9 days.", ("shipping",)),
    "live_invoice_address": live("Update billing address on invoice", "Please change the company address on our invoices from now on. No rush.", ("billing", "account"), ("low", "normal")),
    "live_feature_thanks": live("Love the product", "Just wanted to say thanks, the new dashboard is great. No question, no problem.", ("general",), ("low", "normal")),
    "live_crash_on_export": live("App crashes when exporting PDF", "Every time I click Export to PDF the app closes. Happens on version 4.2 on Windows 11. Not urgent, I can use CSV meanwhile.", ("technical",), ("low", "normal", "high")),
    "live_enterprise_raised": live("Change account owner", "Please transfer ownership of our workspace to jane@example.com when convenient.", ("account",), ("normal", "high", "urgent"), tier="enterprise"),
}


def main():
    results = [(fn.__name__, fn) for fn in CASES] + list(LIVE.items())
    passed = 0
    for name, fn in results:
        try:
            ok = bool(fn())
        except Exception:
            ok = False
        passed += ok
        print(("pass " if ok else "fail ") + name, flush=True)
    print("%.2f" % (passed / len(results)))


main()
