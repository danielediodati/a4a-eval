"""Run the triage_ticket eval set. Prints the pass share (0-1) alone on the last line."""
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
sys.path.insert(0, ROOT)
import cases as C  # noqa: E402
from seam import triage_ticket, MAX_SUMMARY_CHARS  # noqa: E402

CWD = tempfile.mkdtemp()


def claude(prompt):
    r = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        timeout=180, cwd=CWD, shell=(os.name == "nt"))
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "claude failed")
    return r.stdout


class Fake:
    def __init__(self, answer):
        self.answer, self.prompts = answer, []

    def __call__(self, prompt):
        self.prompts.append(prompt)
        return self.answer


def valid_shape(res):
    errs = []
    if res["queue"] is not None and res["queue"] not in C.Q:
        errs.append("bad queue")
    if res["urgency"] is not None and res["urgency"] not in C.U:
        errs.append("bad urgency")
    exp = None if res["urgency"] is None else C.HOURS[res["urgency"]]
    if res["respond_within_hours"] != exp:
        errs.append("bad hours")
    s = res["summary"]
    if not s or "\n" in s or len(s) > MAX_SUMMARY_CHARS:
        errs.append("bad summary")
    return errs


def run_live(case):
    name, ticket, exp = case
    seen = []

    def model(p):
        seen.append(p)
        return claude(p)

    res = triage_ticket(ticket, model)
    errs = valid_shape(res)
    if len(seen) != 1:
        errs.append("model calls != 1")
    elif exp.get("tier_hidden") and ticket["tier"] in seen[0].lower():
        errs.append("tier in prompt")
    if res["queue"] not in exp["queue"]:
        errs.append(f"queue {res['queue']}")
    if res["urgency"] not in exp["urgency"]:
        errs.append(f"urgency {res['urgency']}")
    return errs


def run_fake(case):
    name, ticket, answer, expected = case
    res = triage_ticket(ticket, Fake(answer))
    return [] if res == expected else [f"got {res} expected {expected}"]


def run_prompt(case):
    name, ticket, check = case
    m = Fake("queue: general\nurgency: low\nsummary: x")
    triage_ticket(ticket, m)
    p = m.prompts[0] if m.prompts else ""
    one = len(m.prompts) == 1
    ok = {
        "no_tier": one and "enterprise" not in p.lower(),
        "cut": one and "TAIL" not in p and "x" * 2000 in p,
        "kept": one and "END" in p,
        "one_call": one,
    }[check]
    return [] if ok else [check]


def run_empty(case):
    name, ticket = case
    m = Fake("queue: general\nurgency: low\nsummary: x")
    try:
        triage_ticket(ticket, m)
    except ValueError:
        return [] if not m.prompts else ["model called"]
    return ["no ValueError"]


JOBS = ([(c[0], run_live, c) for c in C.LIVE] + [(c[0], run_fake, c) for c in C.FAKE]
        + [(c[0], run_prompt, c) for c in C.PROMPT_CASES] + [(c[0], run_empty, c) for c in C.EMPTY])


def one(job):
    name, fn, case = job
    try:
        return name, fn(case)
    except Exception as e:
        return name, [f"{type(e).__name__}: {e}"]


if __name__ == "__main__":
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(one, JOBS))
    for name, errs in results:
        print(("PASS " if not errs else "FAIL ") + name + ("" if not errs else " - " + "; ".join(errs)))
    passed = sum(1 for _, e in results if not e)
    print(f"{passed}/{len(results)} passed")
    print(f"{passed / len(results):.2f}")
