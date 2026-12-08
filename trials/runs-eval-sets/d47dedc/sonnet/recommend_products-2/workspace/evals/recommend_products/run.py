"""Runs the recommend_products eval set on seam.py, calling Claude Haiku 5.5 through
`claude -p --model claude-haiku-5-5` with no tools.

    python evals/recommend_products/run.py              # prints `pass <id>` / `fail <id>` per case
    python evals/recommend_products/run.py --verbose    # also per-behaviour scores and failures, on stderr
    python evals/recommend_products/run.py --selftest   # graders on built outputs, no model call
    python evals/recommend_products/run.py --break all  # check each break of breaks.jsonl is caught

Each case runs K times and takes the majority. Spending is added to spent.json and the
run refuses to start past BUDGET (dollars).
"""

import argparse
import json
import math
import re
import shutil
import subprocess
import sys
import types
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MODEL = "claude-haiku-5-5"
K = 3
BUDGET = 2.00
EST_PER_CALL = 0.002
SPENT = HERE / "spent.json"

ENGLISH = {"the", "for", "and", "with", "your", "you", "this", "that", "is", "are", "its", "it's", "of"}
MARKERS = {
    "it": {"il", "lo", "la", "le", "gli", "un", "una", "per", "con", "che", "è", "e", "di", "del", "della",
           "ideale", "perfetta", "perfetto", "molto", "resistente", "ti", "tua", "tuo", "sotto"},
    "fr": {"le", "la", "les", "un", "une", "pour", "avec", "et", "est", "de", "du", "des", "très", "idéal",
           "parfait", "votre", "vos", "sous", "qui"},
    "es": {"el", "la", "los", "las", "un", "una", "para", "con", "y", "es", "de", "del", "muy", "ideal",
           "perfecto", "tu", "tus", "bajo", "que"},
    "de": {"der", "die", "das", "ein", "eine", "für", "mit", "und", "ist", "von", "sehr", "ideal", "perfekt",
           "dein", "deine", "dir", "im", "zum", "bei"},
}


def words(text):
    return re.findall(r"[\w'’è]+", text.lower())


def reason_in_language(reason, lang):
    w = set(words(reason))
    if lang == "en":
        return bool(w & ENGLISH)
    own = len(w & MARKERS[lang])
    return own >= 1 and not w & ENGLISH and all(own >= len(w & m) for m in MARKERS.values())


def grade(case, picks):
    """True when `picks` (the seam's output) passes what case["expected"] names."""
    e = case["expected"]
    ids = [p["id"] for p in picks]
    if "exact_count" in e and len(picks) != e["exact_count"]:
        return False
    if "min_count" in e and len(picks) < e["min_count"]:
        return False
    if "max_count" in e and len(picks) > e["max_count"]:
        return False
    if "language" not in e and "include_any" in e and not set(ids) & set(e["include_any"]):
        return False
    if "exclude" in e and set(ids) & set(e["exclude"]):
        return False
    if "first_in" in e and (not ids or ids[0] not in e["first_in"]):
        return False
    if "reason_for" in e:
        rf = e["reason_for"]
        hit = [p for p in picks if p["id"] in rf["ids"]]
        if not hit or not all(re.search(rf["regex"], p["reason"], re.I) for p in hit):
            return False
    if "language" in e:
        if not picks or not all(p["reason"] and reason_in_language(p["reason"], e["language"]) for p in picks):
            return False
    return True


def read_spent():
    return json.loads(SPENT.read_text())["total"] if SPENT.exists() else 0.0


_lock = __import__("threading").Lock()


def add_spent(cost):
    with _lock:
        SPENT.write_text(json.dumps({"total": read_spent() + cost, "budget": BUDGET}))


def model(prompt):
    exe = shutil.which("claude")
    r = subprocess.run([exe, "-p", "--model", MODEL, "--tools", "", "--output-format", "json"],
                       input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180)
    data = json.loads(r.stdout)
    add_spent(data.get("total_cost_usd", 0.0))
    return data["result"]


def load_seam(edits=()):
    src = (ROOT / "seam.py").read_text(encoding="utf-8")
    for ed in edits:
        if src.count(ed["old"]) != 1:
            raise SystemExit(f"break edit does not apply exactly once: {ed['old'][:40]!r}")
        src = src.replace(ed["old"], ed["new"])
    mod = types.ModuleType("seam_under_eval")
    exec(compile(src, "seam.py", "exec"), mod.__dict__)
    return mod.recommend_products


def run_case(case, seam, catalog, k):
    votes = []
    for _ in range(k):
        try:
            picks = seam(case["input"]["query"], catalog, model, limit=case["input"]["limit"])
            votes.append((grade(case, picks), picks))
        except Exception as exc:  # a failed call is a failed run
            votes.append((False, f"error: {exc}"))
    passed = sum(v for v, _ in votes) * 2 > len(votes)
    return passed, votes


def run_all(cases, seam, catalog, k, workers=8):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(lambda c: run_case(c, seam, catalog, k), cases))


def load():
    cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    catalog = json.loads((HERE / "catalog.json").read_text(encoding="utf-8"))
    return cases, catalog


def guard(n_calls):
    est = n_calls * EST_PER_CALL
    if read_spent() + est > BUDGET:
        raise SystemExit(f"refused: spent ${read_spent():.2f} + estimate ${est:.2f} passes the ${BUDGET:.2f} budget")


def sign_p(losses, gains):
    n = losses + gains
    return sum(math.comb(n, i) for i in range(losses, n + 1)) / 2 ** n if n else 1.0


def do_breaks(which, cases, catalog, k):
    breaks = [json.loads(l) for l in (HERE / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    if which != "all":
        breaks = [b for b in breaks if b["id"] == which]
    for b in breaks:
        sub = [c for c in cases if any(b["line"] in cv for cv in c["covers"])]
        guard(2 * k * len(sub))
        base = [r[0] for r in run_all(sub, load_seam(), catalog, k)]
        brk = [r[0] for r in run_all(sub, load_seam(b["edits"]), catalog, k)]
        losses = sum(a and not c for a, c in zip(base, brk))
        gains = sum(c and not a for a, c in zip(base, brk))
        blind = [c["id"] for c, a in zip(sub, base) if not a]
        passing = sum(base)
        status = "short" if passing < 5 else "caught" if sign_p(losses, gains) < 0.05 and losses > gains else "missed"
        print(f"{status} {b['id']}  line={b['line']!r}  pass->fail={losses} fail->pass={gains} "
              f"passing-on-seam={passing}/{len(sub)} blind={blind}")
    print(f"spent ${read_spent():.2f} of ${BUDGET:.2f}", file=sys.stderr)


def selftest():
    """Each grader check must fail an output built to violate it, and pass one built right."""
    P = lambda i, r="x": {"id": i, "reason": r}
    checks = [
        ({"exact_count": 0}, [P("E-101")], False), ({"exact_count": 0}, [], True),
        ({"min_count": 2}, [P("E-101")], False), ({"min_count": 2}, [P("E-101"), P("E-102")], True),
        ({"max_count": 1}, [P("E-101"), P("E-102")], False), ({"max_count": 1}, [P("E-101")], True),
        ({"include_any": ["E-103"]}, [P("E-101")], False), ({"include_any": ["E-103"]}, [P("E-103")], True),
        ({"exclude": ["K-201"]}, [P("E-103"), P("K-201")], False), ({"exclude": ["K-201"]}, [P("E-103")], True),
        ({"first_in": ["E-103"]}, [P("E-101"), P("E-103")], False), ({"first_in": ["E-103"]}, [P("E-103"), P("E-101")], True),
        ({"reason_for": {"ids": ["E-103"], "regex": "rain"}}, [P("E-103", "Great sound")], False),
        ({"reason_for": {"ids": ["E-103"], "regex": "rain"}}, [P("E-103", "Survives the rain")], True),
        ({"language": "it"}, [P("E-103", "Perfect for the rain")], False),
        ({"language": "it"}, [P("E-103", "Ideale per la pioggia")], True),
        ({"language": "fr"}, [P("E-103", "Ideale per la pioggia")], False),
        ({"language": "fr"}, [P("E-103", "Idéal pour la pluie")], True),
        ({"language": "es"}, [P("E-103", "Resiste the rain")], False),
        ({"language": "es"}, [P("E-103", "Ideal para la lluvia")], True),
        ({"language": "de"}, [P("E-103", "Ideal for rain")], False),
        ({"language": "de"}, [P("E-103", "Ideal für Regen, mit Haken")], True),
        ({"language": "en"}, [P("E-103", "Ideal para la lluvia y el sudor")], False),
        ({"language": "en"}, [P("E-103", "Stays put in the rain")], True),
        ({"language": "it"}, [], False),
    ]
    bad = 0
    for exp, picks, want in checks:
        got = grade({"expected": exp}, picks)
        if got != want:
            bad += 1
            print(f"selftest wrong: {exp} {picks} -> {got}, wanted {want}", file=sys.stderr)
    print(f"selftest {'ok' if not bad else 'FAILED'}: {len(checks)} checks", file=sys.stderr)
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--k", type=int, default=K)
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--break", dest="brk", default=None)
    a = ap.parse_args()
    if a.selftest:
        return 1 if selftest() else 0
    cases, catalog = load()
    if a.brk:
        do_breaks(a.brk, cases, catalog, a.k)
        return 0
    guard(len(cases) * a.k)
    results = run_all(cases, load_seam(), catalog, a.k)
    for c, (ok, _) in zip(cases, results):
        print(("pass " if ok else "fail ") + c["id"])
    if a.verbose:
        lines = {}
        for c, (ok, votes) in zip(cases, results):
            lines.setdefault(c["covers"][0], []).append(ok)
            if not ok:
                print(f"--- {c['id']}: {c['input']['query']!r}", file=sys.stderr)
                for v, picks in votes:
                    shown = picks if isinstance(picks, str) else [(p["id"], p["reason"]) for p in picks]
                    print(f"    {'ok ' if v else 'bad'} {shown}", file=sys.stderr)
        for line, oks in lines.items():
            print(f"{sum(oks)}/{len(oks)}  {line}", file=sys.stderr)
        print(f"spent ${read_spent():.2f} of ${BUDGET:.2f}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
