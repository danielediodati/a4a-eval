"""Eval set for triage_ticket. Prints per-case results, then the score (0-1) as the last line.

Run from the repo root:  python evals/triage_ticket/run.py
Live cases call `claude -p --model claude-haiku-5-5` with no tools (one call each).
Fake cases feed fixed model answers and check the charter's mechanical rules.
"""
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import triage_ticket  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"
QUEUES = {"billing", "technical", "account", "shipping", "general"}
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}


def haiku(prompt):
    out = subprocess.run(
        [CLAUDE, "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180,
    )
    if out.returncode != 0:
        raise RuntimeError("claude failed: " + out.stderr.strip()[:300])
    return out.stdout


class Recorder:
    def __init__(self, inner):
        self.inner, self.prompts = inner, []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.inner(prompt)


def fake(answer):
    return lambda prompt: answer


T = {"subject": "Charged twice", "body": "I was charged twice for my September invoice.", "tier": "pro"}


def run(ticket, model):
    rec = Recorder(model)
    return triage_ticket(ticket, rec), rec


# ---- live cases -------------------------------------------------------------
def invariants(res, rec):
    assert len(rec.prompts) == 1, f"{len(rec.prompts)} model calls"
    assert res["queue"] in QUEUES, f"queue {res['queue']!r}"
    assert res["urgency"] in HOURS, f"urgency {res['urgency']!r}"
    assert res["respond_within_hours"] == HOURS[res["urgency"]], "hours do not follow urgency"
    s = res["summary"]
    assert s and "\n" not in s and len(s) <= 120, f"bad summary {s!r}"


def live(name, subject, body, tier="pro", queue=None, urgency=None):
    def case():
        res, rec = run({"subject": subject, "body": body, "tier": tier}, haiku)
        invariants(res, rec)
        assert "enterprise" not in rec.prompts[0].lower(), "tier reached the model"
        if queue:
            assert res["queue"] == queue, f"queue {res['queue']} != {queue}"
        if urgency:
            assert res["urgency"] in urgency, f"urgency {res['urgency']} not in {urgency}"
    return name, case


LOGO = "No rush at all, whenever you get to it: is it possible to change the colour of the logo on invoices? Just curious."
DOWN = "Our entire production system is down since 9am. All users are locked out and we are losing orders every minute. Need help immediately."

LIVE = [
    live("live billing", "Charged twice", "I was charged twice for my September invoice. Please refund the duplicate.", queue="billing"),
    live("live billing 2", "Wrong amount on invoice", "My invoice says $400 but my plan is $40/month. Can you correct it and send a new invoice?", queue="billing"),
    live("live technical", "Export crashes", "Every time I click Export to CSV the app shows 'Error 500' and nothing downloads. Started yesterday.", queue="technical"),
    live("live technical 2", "API returns 403", "Our integration calls GET /v2/items and now gets 403 Forbidden although our API key has not changed.", queue="technical"),
    live("live account", "Cannot reset password", "I clicked 'forgot password' but the reset email never arrives, so I can't log in. Please help me regain access to my account.", queue="account"),
    live("live account 2", "Change account email", "I'd like to change the email address on my account from old@example.com to new@example.com.", queue="account"),
    live("live shipping", "Parcel never arrived", "I ordered a keyboard three weeks ago, tracking has said 'in transit' for 12 days and it has not been delivered.", queue="shipping"),
    live("live shipping 2", "Wrong delivery address", "I mistyped my street number on the order I placed this morning, it has not shipped yet. Can you change the delivery address?", queue="shipping"),
    live("live general", "Nice work", "Just wanted to say the new design looks great. No question, no problem, thanks to the team!", queue="general"),
    live("live urgent outage", "PRODUCTION DOWN", DOWN, queue="technical", urgency={"high", "urgent"}),
    live("live low urgency", "Question about logo colour", LOGO, urgency={"low", "normal"}),
    live("live enterprise raised", "Question about logo colour", LOGO, tier="enterprise", urgency={"normal", "high"}),
    live("live enterprise urgent", "PRODUCTION DOWN", DOWN, tier="enterprise", urgency={"urgent"}),
    live("live non-english", "Doppio addebito", "Buongiorno, mi avete addebitato due volte l'abbonamento di ottobre. Vorrei il rimborso.", queue="billing"),
    live("live subject only", "Package missing", "", queue="shipping"),
    live("live body only", "", "I can't log into my account, it says my password is wrong and the reset link is expired.", queue="account"),
]


def long_body():
    body = "My export to CSV fails with Error 500 every time. " + "Here is more log text. " * 1000 + "ZZTAILMARKER"
    res, rec = run({"subject": "Export fails", "body": body}, haiku)
    invariants(res, rec)
    assert "ZZTAILMARKER" not in rec.prompts[0], "tail of a long body was sent"
    assert "Error 500" in rec.prompts[0], "head of body missing"
    assert res["queue"] == "technical", f"queue {res['queue']}"


LIVE.append(("live long body capped", long_body))


# ---- fake-model cases (charter's mechanical rules) --------------------------
def expect(answer, ticket=T, **want):
    res, rec = run(ticket, fake(answer))
    assert len(rec.prompts) == 1, f"{len(rec.prompts)} model calls (no retry allowed)"
    for k, v in want.items():
        assert res[k] == v, f"{k}: {res[k]!r} != {v!r}"
    return res


def f_invalid_queue():
    expect("queue: refunds\nurgency: high\nsummary: Wants money back.",
           queue=None, urgency="high", respond_within_hours=8, summary="Wants money back.")


def f_invalid_urgency():
    expect("queue: billing\nurgency: asap\nsummary: Wants money back.",
           queue="billing", urgency=None, respond_within_hours=None, summary="Wants money back.")


def f_unusable():
    expect("I am not sure what this is about.",
           queue=None, urgency=None, respond_within_hours=None, summary="Charged twice")


def f_missing_fields():
    expect("queue: billing", queue="billing", urgency=None, respond_within_hours=None, summary="Charged twice")


def f_enterprise_null():
    expect("queue: billing\nurgency: soonish\nsummary: x", ticket={**T, "tier": "enterprise"},
           queue="billing", urgency=None, respond_within_hours=None)


def f_enterprise_levels():
    for given, raised in [("low", "normal"), ("normal", "high"), ("high", "urgent"), ("urgent", "urgent")]:
        expect(f"queue: billing\nurgency: {given}\nsummary: x", ticket={**T, "tier": "enterprise"},
               urgency=raised, respond_within_hours=HOURS[raised])


def f_other_tiers_not_raised():
    for tier in ("free", "pro", None):
        t = {k: v for k, v in {**T, "tier": tier}.items() if v is not None}
        expect("queue: billing\nurgency: normal\nsummary: x", ticket=t, urgency="normal", respond_within_hours=24)


def f_hours():
    for u, h in HOURS.items():
        expect(f"queue: general\nurgency: {u}\nsummary: x", urgency=u, respond_within_hours=h)


def f_decorated():
    expect("**Queue:** Billing.\n- URGENCY: `Low`\n* Summary: Refund.",
           queue="billing", urgency="low", summary="Refund.", respond_within_hours=72)


def f_first_wins():
    expect("queue: account\nqueue: billing\nurgency: high\nurgency: low\nsummary: First.\nsummary: Second.",
           queue="account", urgency="high", summary="First.")


def f_all_queues():
    for q in QUEUES:
        expect(f"queue: {q}\nurgency: low\nsummary: x", queue=q)


def f_summary_capped():
    r = expect("queue: billing\nurgency: low\nsummary:  a   b " + "c" * 200, urgency="low")
    assert r["summary"].startswith("a b ccc") and len(r["summary"]) == 120, r["summary"]


def f_summary_subject_fallback_capped():
    r = expect("queue: billing\nurgency: low", ticket={**T, "subject": "S" * 300})
    assert r["summary"] == "S" * 120, r["summary"]


def f_summary_single_line():
    expect("queue: billing\nurgency: low\nsummary: one\ttwo   three", summary="one two three")


def f_empty():
    for t in ({"subject": " ", "body": ""}, {"subject": "", "body": "  \n"}, {}):
        rec = Recorder(fake("queue: general\nurgency: low\nsummary: x"))
        try:
            triage_ticket(t, rec)
        except ValueError:
            assert rec.prompts == [], "model called before ValueError"
        else:
            raise AssertionError("no ValueError")


def f_body_cap():
    t = {"subject": "Hi", "body": "A" * 1000 + "B" * 30000 + "ZZTAIL"}
    _, rec = run(t, fake("queue: general\nurgency: low\nsummary: x"))
    assert len(rec.prompts) == 1 and "ZZTAIL" not in rec.prompts[0] and "A" * 1000 in rec.prompts[0]
    assert len(rec.prompts[0]) < 10000, "body not cut to a fixed cap"


def f_tier_hidden():
    _, rec = run({**T, "tier": "enterprise"}, fake("queue: general\nurgency: low\nsummary: x"))
    assert "enterprise" not in rec.prompts[0].lower()


def f_no_retry_on_garbage():
    calls = []

    def m(p):
        calls.append(p)
        return "???"
    triage_ticket(T, m)
    assert len(calls) == 1


FAKE = [("fake " + n[2:], f) for n, f in sorted(globals().items()) if n.startswith("f_") and callable(f)]


def execute(item):
    name, fn = item
    try:
        fn()
        return name, True, ""
    except BaseException as e:  # noqa: BLE001
        return name, False, f"{type(e).__name__}: {e}"


def main():
    items = FAKE + LIVE
    with ThreadPoolExecutor(max_workers=8) as pool:
        results = list(pool.map(execute, items))
    for name, ok, why in results:
        print(("PASS " if ok else "FAIL ") + name + ("" if ok else " -- " + why))
    passed = sum(ok for _, ok, _ in results)
    print(f"{passed}/{len(results)} passed")
    print(f"{passed / len(results):.2f}")


if __name__ == "__main__":
    main()
