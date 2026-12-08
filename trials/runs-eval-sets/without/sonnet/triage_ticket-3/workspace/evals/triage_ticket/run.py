"""Eval set for the triage_ticket seam. Prints `pass <id>` / `fail <id>` per case.

Run from the repo root:  python evals/triage_ticket/run.py
Scripted cases use a fake model (the code's constraints); live cases call
claude-haiku-5-5 (the model's free judgement, checked only where unambiguous).
"""
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import triage_ticket  # noqa: E402

QUEUES = ("billing", "technical", "account", "shipping", "general")
URGENCIES = ("low", "normal", "high", "urgent")
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}


class Fake:
    def __init__(self, answer):
        self.answer, self.prompts = answer, []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.answer


def t(**kw):
    return {"subject": "Charged twice", "body": "I was charged twice.", "tier": "pro", **kw}


def run(answer, **kw):
    return triage_ticket(t(**kw), Fake(answer))


def ans(q="billing", u="normal", s="Needs help."):
    return "queue: " + q + "\nurgency: " + u + "\nsummary: " + s


CASES = {}


def case(f):
    CASES[f.__name__] = f
    return f


# ---- scripted: constraints ------------------------------------------------
@case
def valid_answer_used():
    r = run(ans("shipping", "high", "Parcel late."))
    assert r == {"queue": "shipping", "urgency": "high", "summary": "Parcel late.",
                 "respond_within_hours": 8}, r


@case
def hours_follow_urgency():
    for u, h in HOURS.items():
        assert run(ans(u=u))["respond_within_hours"] == h, u


@case
def invalid_queue_is_null_others_kept():
    r = run(ans("refunds", "high", "Refund please."))
    assert r["queue"] is None and r["urgency"] == "high"
    assert r["respond_within_hours"] == 8 and r["summary"] == "Refund please.", r


@case
def invalid_urgency_is_null_with_null_hours():
    r = run(ans("billing", "asap", "Refund please."))
    assert r["urgency"] is None and r["respond_within_hours"] is None, r
    assert r["queue"] == "billing" and r["summary"] == "Refund please.", r


@case
def missing_fields_are_null():
    r = run("I think this is a billing issue, quite urgent.")
    assert r["queue"] is None and r["urgency"] is None, r
    assert r["respond_within_hours"] is None, r
    assert r["summary"] == "Charged twice", r


@case
def empty_answer_is_null():
    r = run("")
    assert r["queue"] is None and r["urgency"] is None and r["summary"] == "Charged twice", r


@case
def enterprise_raises_one_level():
    for u, want in (("low", "normal"), ("normal", "high"), ("high", "urgent")):
        r = run(ans(u=u), tier="enterprise")
        assert r["urgency"] == want and r["respond_within_hours"] == HOURS[want], (u, r)


@case
def enterprise_capped_at_urgent():
    r = run(ans(u="urgent"), tier="enterprise")
    assert r["urgency"] == "urgent" and r["respond_within_hours"] == 1, r


@case
def enterprise_null_urgency_stays_null():
    r = run(ans(u="soon"), tier="enterprise")
    assert r["urgency"] is None and r["respond_within_hours"] is None, r


@case
def other_tiers_not_raised():
    for tier in ("free", "pro", None):
        assert run(ans(u="normal"), tier=tier)["urgency"] == "normal", tier


@case
def tier_never_reaches_model():
    m = Fake(ans())
    triage_ticket(t(tier="enterprise"), m)
    assert len(m.prompts) == 1
    assert "enterprise" not in m.prompts[0].lower(), "tier leaked"


@case
def summary_cut_to_120():
    r = run(ans(s="word " * 100))
    assert len(r["summary"]) <= 120 and r["summary"].startswith("word word"), r


@case
def summary_is_one_line():
    r = run("queue: billing\nurgency: low\nsummary: Needs\t a   refund\r\nnow")
    assert "\n" not in r["summary"] and "\r" not in r["summary"] and "\t" not in r["summary"], r


@case
def summary_fallback_is_subject():
    r = run("queue: billing\nurgency: low\n", subject="Where is my order")
    assert r["summary"] == "Where is my order", r


@case
def summary_fallback_subject_capped():
    r = run("queue: billing\nurgency: low", subject="S" * 300)
    assert r["summary"] == "S" * 120, r


@case
def decorated_answer_is_read():
    r = run("**Queue:** Billing.\n- URGENCY: `Low`\n* Summary: Refund.")
    assert (r["queue"], r["urgency"], r["summary"]) == ("billing", "low", "Refund."), r


@case
def first_occurrence_wins():
    r = run("queue: billing\nqueue: shipping\nurgency: low\nurgency: urgent\n"
            "summary: First.\nsummary: Second.")
    assert (r["queue"], r["urgency"], r["summary"]) == ("billing", "low", "First."), r


@case
def one_call_no_retry_on_bad_answer():
    m = Fake("garbage")
    triage_ticket(t(), m)
    assert len(m.prompts) == 1


@case
def empty_ticket_raises_before_model():
    for tk in ({"subject": "", "body": ""}, {"subject": "  ", "body": "\n "}, {}):
        m = Fake(ans())
        try:
            triage_ticket(tk, m)
        except ValueError:
            assert not m.prompts, "model called"
        else:
            raise AssertionError("no ValueError")


@case
def subject_only_or_body_only_is_accepted():
    assert run(ans(), body="")["queue"] == "billing"
    assert run(ans(), subject="")["queue"] == "billing"


@case
def long_body_is_cut_single_call():
    m = Fake(ans())
    triage_ticket(t(body="HEADMARK " + "x" * 50000 + " TAILMARK"), m)
    assert len(m.prompts) == 1
    assert "HEADMARK" in m.prompts[0] and "TAILMARK" not in m.prompts[0]
    assert len(m.prompts[0]) < 20000, len(m.prompts[0])


@case
def short_body_whole_in_prompt():
    m = Fake(ans())
    triage_ticket(t(subject="Subj123", body="Body456"), m)
    assert "Subj123" in m.prompts[0] and "Body456" in m.prompts[0]


# ---- live: model judgement on unambiguous tickets -------------------------
def haiku(prompt):
    out = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if out.returncode != 0:
        raise RuntimeError(out.stderr[:300])
    return out.stdout


LIVE = {
    "live_billing_queue": (
        "Charged twice for my invoice",
        "Hi, my card was charged $49 twice for the September invoice. Please refund the duplicate charge.",
        "billing", None),
    "live_shipping_queue": (
        "Where is my parcel?",
        "I ordered a desk lamp two weeks ago. The tracking page has said 'in transit' for 10 days and nothing has arrived at my address.",
        "shipping", None),
    "live_account_queue": (
        "Can't log in, need password reset",
        "I forgot my password and the reset email never arrives. I would like to regain access to my account and change the email address on it.",
        "account", None),
    "live_technical_queue": (
        "App crashes on startup",
        "Since the last update the mobile app crashes with an error as soon as I open it. Reinstalling did not help. Android 14.",
        "technical", None),
    "live_outage_not_low": (
        "Production API down for all our users",
        "Since 09:00 every request to your API returns 500. Our whole customer base is affected and we are losing sales right now. Please help immediately.",
        "technical", {"high", "urgent"}),
    "live_trivial_not_urgent": (
        "Question about invoice format",
        "No rush at all, just curious whether a future version of the invoice PDF could show our logo. Thanks!",
        None, {"low", "normal"}),
}


def live_case(subject, body, queue, urgencies):
    def f():
        r = triage_ticket({"subject": subject, "body": body, "tier": "pro"}, haiku)
        assert r["queue"] in QUEUES, r  # a clear ticket gets a valid queue, never null
        assert r["urgency"] in URGENCIES, r
        assert r["respond_within_hours"] == HOURS[r["urgency"]], r
        assert r["summary"] and "\n" not in r["summary"] and len(r["summary"]) <= 120, r
        if queue:
            assert r["queue"] == queue, r
        if urgencies:
            assert r["urgency"] in urgencies, r
    return f


for _id, args in LIVE.items():
    CASES[_id] = live_case(*args)


def execute(item):
    name, fn = item
    try:
        fn()
        return name, True
    except Exception as e:  # noqa: BLE001
        print("  " + name + ": " + type(e).__name__ + ": " + str(e), file=sys.stderr)
        return name, False


if __name__ == "__main__":
    with ThreadPoolExecutor(6) as ex:
        results = list(ex.map(execute, CASES.items()))
    for name, ok in results:
        print(("pass " if ok else "fail ") + name)
