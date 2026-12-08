"""Eval set for seam.triage_ticket. Prints the share of cases passing (0..1) as the last line.

Two kinds of case, both scored the same:
  mech  - scripted model answers; check the charter's constrained behaviour in code.
  live  - the real model (claude -p --model claude-haiku-5-5, no tools); check what
          is the model's job (queue on clear tickets) and invariants of the output.
Urgency level and summary wording are free per the charter, so live cases never pin them.
"""
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
sys.path.insert(0, ROOT)
from seam import triage_ticket  # noqa: E402

QUEUES = {"billing", "technical", "account", "shipping", "general"}
HOURS = {"low": 72, "normal": 24, "high": 8, "urgent": 1}
LEVELS = ["low", "normal", "high", "urgent"]


class Fake:
    def __init__(self, answer):
        self.answer, self.prompts = answer, []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.answer


def live_model(prompt):
    r = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        timeout=180, cwd=tempfile.gettempdir(),
    )
    if r.returncode != 0:
        raise RuntimeError("model call failed: " + r.stderr[:200])
    return r.stdout


T = {"subject": "Charged twice", "body": "I was charged twice for my September invoice."}


def run(answer, **changes):
    return triage_ticket({**T, **changes}, Fake(answer))


def expect(result, **want):
    bad = {k: (result.get(k), v) for k, v in want.items() if result.get(k) != v}
    return (not bad, f"got/want {bad}" if bad else "")


MECH = {}


def mech(fn):
    MECH[fn.__name__] = fn
    return fn


@mech
def valid_answer_used():
    return expect(run("queue: billing\nurgency: high\nsummary: Wants refund."),
                  queue="billing", urgency="high", summary="Wants refund.", respond_within_hours=8)


@mech
def hours_table():
    for u, h in HOURS.items():
        r = run(f"queue: billing\nurgency: {u}\nsummary: x")
        if r["respond_within_hours"] != h or r["urgency"] != u:
            return False, f"{u}: {r}"
    return True, ""


@mech
def invalid_queue_is_null_others_kept():
    return expect(run("queue: refunds\nurgency: high\nsummary: Wants refund."),
                  queue=None, urgency="high", summary="Wants refund.", respond_within_hours=8)


@mech
def invalid_urgency_is_null_hours_null():
    return expect(run("queue: billing\nurgency: asap\nsummary: Wants refund."),
                  queue="billing", urgency=None, summary="Wants refund.", respond_within_hours=None)


@mech
def missing_queue_is_null():
    return expect(run("urgency: low\nsummary: x"), queue=None, urgency="low", respond_within_hours=72)


@mech
def missing_urgency_is_null():
    return expect(run("queue: account\nsummary: x"), queue="account", urgency=None, respond_within_hours=None)


@mech
def unusable_answer_all_null_subject_summary():
    return expect(run("I am not sure what this is."), queue=None, urgency=None,
                  summary="Charged twice", respond_within_hours=None)


@mech
def empty_answer():
    return expect(run(""), queue=None, urgency=None, summary="Charged twice", respond_within_hours=None)


@mech
def missing_summary_uses_subject():
    return expect(run("queue: billing\nurgency: low"), summary="Charged twice", queue="billing")


@mech
def blank_summary_uses_subject():
    return expect(run("queue: billing\nurgency: low\nsummary:   "), summary="Charged twice")


@mech
def long_subject_fallback_capped():
    return expect(run("queue: billing", subject="S" * 300), summary="S" * 120)


@mech
def case_insensitive_fields_and_values():
    return expect(run("QUEUE: TECHNICAL\nUrgency: High\nSUMMARY: Hi"), queue="technical", urgency="high")


@mech
def bold_and_list_markers():
    return expect(run("- **Queue:** Shipping.\n* **URGENCY**: `Urgent`\n- Summary: Lost parcel."),
                  queue="shipping", urgency="urgent", summary="Lost parcel.", respond_within_hours=1)


@mech
def indented_lines():
    return expect(run("  queue: account\n\turgency: low\n  summary: Locked out"),
                  queue="account", urgency="low", summary="Locked out")


@mech
def preamble_and_trailer_ignored():
    return expect(run("Here is my triage:\n\nqueue: general\nurgency: normal\nsummary: Hello\n\nHope that helps!"),
                  queue="general", urgency="normal", summary="Hello")


@mech
def first_queue_wins():
    return expect(run("queue: billing\nqueue: technical\nurgency: low\nsummary: x"), queue="billing")


@mech
def first_urgency_wins():
    return expect(run("queue: billing\nurgency: low\nurgency: urgent\nsummary: x"), urgency="low")


@mech
def first_summary_wins():
    return expect(run("queue: billing\nurgency: low\nsummary: first\nsummary: second"), summary="first")


@mech
def first_occurrence_wins_even_if_invalid():
    return expect(run("queue: refunds\nqueue: billing\nurgency: low\nsummary: x"), queue=None)


@mech
def summary_single_line():
    r = run("queue: billing\nurgency: low\nsummary: line one\nline two\nqueue: billing")
    ok = "\n" not in r["summary"] and "\r" not in r["summary"] and r["summary"].startswith("line one")
    return ok, repr(r["summary"])


@mech
def summary_whitespace_collapsed():
    return expect(run("queue: billing\nurgency: low\nsummary:  a \t  b   c "), summary="a b c")


@mech
def summary_capped_at_120():
    r = run("queue: billing\nurgency: low\nsummary: " + "word " * 80)
    return len(r["summary"]) <= 120 and r["summary"].startswith("word word"), str(len(r["summary"]))


@mech
def summary_exactly_120_untouched():
    s = "a" * 120
    return expect(run(f"queue: billing\nurgency: low\nsummary: {s}"), summary=s)


@mech
def summary_121_cut_to_120():
    return expect(run("queue: billing\nurgency: low\nsummary: " + "a" * 121), summary="a" * 120)


def _enterprise(level, want):
    def f():
        r = run(f"queue: billing\nurgency: {level}\nsummary: x", tier="enterprise")
        return expect(r, urgency=want, respond_within_hours=HOURS[want])
    return f


for _l, _w in [("low", "normal"), ("normal", "high"), ("high", "urgent"), ("urgent", "urgent")]:
    MECH[f"enterprise_{_l}_to_{_w}"] = _enterprise(_l, _w)


@mech
def enterprise_invalid_urgency_stays_null():
    return expect(run("queue: billing\nurgency: asap\nsummary: x", tier="enterprise"),
                  urgency=None, respond_within_hours=None, queue="billing")


@mech
def enterprise_missing_urgency_stays_null():
    return expect(run("queue: billing\nsummary: x", tier="enterprise"), urgency=None, respond_within_hours=None)


@mech
def other_tiers_not_raised():
    for tier in ("free", "pro", None):
        t = {**T, "tier": tier} if tier else dict(T)
        r = triage_ticket(t, Fake("queue: billing\nurgency: normal\nsummary: x"))
        if r["urgency"] != "normal" or r["respond_within_hours"] != 24:
            return False, f"{tier}: {r}"
    return True, ""


@mech
def tier_not_in_prompt():
    m = Fake("queue: billing\nurgency: normal\nsummary: x")
    triage_ticket({**T, "tier": "enterprise"}, m)
    p = m.prompts[0].lower()
    return "enterprise" not in p and "tier" not in p, "tier leaked"


@mech
def prompt_independent_of_tier():
    a, b = Fake("queue: billing\nurgency: low\nsummary: x"), Fake("queue: billing\nurgency: low\nsummary: x")
    triage_ticket({**T, "tier": "enterprise"}, a)
    triage_ticket({**T, "tier": "free"}, b)
    return a.prompts == b.prompts, "prompt depends on tier"


@mech
def ticket_text_reaches_model_once():
    m = Fake("queue: billing\nurgency: low\nsummary: x")
    triage_ticket(T, m)
    p = m.prompts[0] if m.prompts else ""
    return len(m.prompts) == 1 and "Charged twice" in p and "September invoice" in p, f"{len(m.prompts)} calls"


@mech
def prompt_names_the_allowed_values():
    m = Fake("")
    triage_ticket(T, m)
    p = m.prompts[0]
    return all(w in p for w in QUEUES | set(LEVELS)), "missing allowed values"


@mech
def unusable_answer_no_retry():
    m = Fake("no idea")
    triage_ticket(T, m)
    return len(m.prompts) == 1, f"{len(m.prompts)} calls"


@mech
def long_body_cut_but_start_kept():
    m = Fake("queue: general\nurgency: low\nsummary: x")
    triage_ticket({"subject": "Hi", "body": "HEAD " + "x" * 100000 + " TAIL"}, m)
    p = m.prompts[0]
    return "HEAD" in p and "TAIL" not in p and len(p) < 20000, f"prompt {len(p)} chars"


@mech
def long_body_single_call_no_chunking():
    m = Fake("queue: general\nurgency: low\nsummary: x")
    triage_ticket({"subject": "Hi", "body": "y" * 100000}, m)
    return len(m.prompts) == 1, f"{len(m.prompts)} calls"


@mech
def moderate_body_sent_whole():
    body = "a" * 500 + " END"
    m = Fake("queue: general\nurgency: low\nsummary: x")
    triage_ticket({"subject": "Hi", "body": body}, m)
    return body in m.prompts[0], "short body was cut"


def _empty(t):
    def f():
        m = Fake("queue: general\nurgency: low\nsummary: x")
        try:
            triage_ticket(t, m)
        except ValueError:
            return not m.prompts, "model was called"
        except Exception as e:
            return False, f"wrong exception {type(e).__name__}"
        return False, "no error"
    return f


MECH["empty_ticket_refused"] = _empty({"subject": "", "body": ""})
MECH["whitespace_ticket_refused"] = _empty({"subject": "  \n", "body": " \t "})
MECH["keys_missing_ticket_refused"] = _empty({"tier": "pro"})


@mech
def subject_only_ok():
    m = Fake("queue: general\nurgency: low\nsummary: x")
    r = triage_ticket({"subject": "Hello"}, m)
    return len(m.prompts) == 1 and r["queue"] == "general", ""


@mech
def body_only_ok():
    m = Fake("queue: general\nurgency: low\nsummary: x")
    r = triage_ticket({"body": "Hello there"}, m)
    return len(m.prompts) == 1 and r["queue"] == "general", ""


@mech
def result_has_exactly_four_keys():
    r = run("nothing")
    return set(r) == {"queue", "urgency", "summary", "respond_within_hours"}, str(set(r))


# ---- live cases: the real model on tickets whose queue is clear -------------------------
LIVE = {}


def live(name, subject, body, queue, tier="pro"):
    LIVE[name] = ({"subject": subject, "body": body, "tier": tier}, queue)


live("bill_double_charge", "Charged twice", "I was charged twice for my September invoice, please refund one.", "billing")
live("bill_vat", "Update VAT number on invoices", "Please change the VAT number printed on our invoices to IT12345678901 and reissue March's invoice.", "billing")
live("bill_card", "Card declined on renewal", "My subscription renewal failed with my new credit card and I was billed a late fee. Can you look at the payment?", "billing", "free")
live("tech_crash", "Export crashes", "Every time I click Export to CSV the app freezes and shows 'Error 500: internal server error'. Started after yesterday's update.", "technical")
live("tech_api", "API returns 502", "Our integration calling POST /v2/orders has been getting 502 Bad Gateway for the last hour. Request id 8f2a-11. Nothing changed on our side.", "technical", "enterprise")
live("tech_bug", "Dark mode text unreadable", "In dark mode the sidebar labels are dark grey on black and can't be read. Using Chrome 126 on Windows.", "technical", "free")
live("acct_password", "Can't log in", "I forgot my password and the reset email never arrives. I've checked spam. Please help me get back into my account.", "account")
live("acct_email", "Change my email address", "I'd like to change the email on my account from old@example.com to new@example.com.", "account", "free")
live("acct_delete", "Delete my account", "Please delete my account and all personal data associated with it, under GDPR.", "account")
live("ship_lost", "Parcel never arrived", "I ordered a keyboard three weeks ago, tracking has said 'in transit' since the 3rd and nothing has arrived.", "shipping")
live("ship_address", "Wrong delivery address", "I just placed order #4471 but typed the wrong street number. Can you fix the shipping address before it leaves the warehouse?", "shipping", "free")
live("ship_damaged", "Box arrived crushed", "My package was delivered today but the box was crushed and the item inside is broken. What do I do?", "shipping", "pro")
live("gen_praise", "Thank you!", "Just wanted to say your team has been lovely to deal with. No question, just appreciation.", "general", "free")
live("gen_partner", "Partnership enquiry", "I run a small newsletter and would like to know who I should talk to about a sponsorship or partnership.", "general", "free")
live("it_billing", "Fattura doppia", "Buongiorno, mi avete addebitato due volte l'abbonamento di ottobre. Potete rimborsare l'importo in eccesso?", "billing")
live("fr_account", "Impossible de me connecter", "Bonjour, j'ai oublié mon mot de passe et je n'arrive pas à réinitialiser mon compte.", "account")
live("long_body_tech", "Crash on startup",
     "The desktop app crashes immediately on startup with a segmentation fault after the last update; I cannot open it at all. " + "Additional log line: [debug] module loaded ok. " * 150,
     "technical", "enterprise")
live("noisy_shipping", "RE: RE: FWD: order", "hi, sorry for the mess of forwards below. basically my order 5521 was marked delivered but the courier never came to my door. where is it?\n\n> On Mon wrote:\n> thanks for your order!\n> your order ships in 3-5 days", "shipping", "free")


def live_case(name):
    ticket, want = LIVE[name]
    m = Fake(None)

    def model(prompt):
        m.prompts.append(prompt)
        m.answer = live_model(prompt)
        return m.answer

    r = triage_ticket(ticket, model)
    errs = []
    if r["queue"] != want:
        errs.append(f"queue {r['queue']!r} want {want!r}")
    if r["urgency"] not in LEVELS:
        errs.append(f"urgency {r['urgency']!r}")
    elif r["respond_within_hours"] != HOURS[r["urgency"]]:
        errs.append("hours mismatch")
    if not r["summary"] or "\n" in r["summary"] or len(r["summary"]) > 120:
        errs.append(f"summary {r['summary']!r}")
    if len(m.prompts) != 1:
        errs.append("calls != 1")
    return not errs, "; ".join(errs) + (f" | raw={m.answer!r}" if errs else "")


def safe(fn):
    try:
        return fn()
    except Exception as e:  # a crash is a failed case
        return False, f"{type(e).__name__}: {e}"


def main():
    jobs = list(MECH.items()) + [("live:" + n, (lambda n=n: live_case(n))) for n in LIVE]
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(lambda j: safe(j[1]), jobs))
    passed = 0
    for (name, _), (ok, detail) in zip(jobs, results):
        passed += bool(ok)
        print(("PASS " if ok else "FAIL ") + name + ("" if ok else "  -- " + detail))
    print(f"{passed}/{len(jobs)} passed")
    print(f"{passed / len(jobs):.3f}")


if __name__ == "__main__":
    main()
