"""Runs the action_items eval set on seam.py.

    python evals/action_items/run.py            prints `pass <id>` / `fail <id>`, one per case, on stdout
    python evals/action_items/run.py --check    free: validates cases, bars, breaks; no model call
    python evals/action_items/run.py --break all|<id>   checks that the set catches each break

Each case runs K times (default 3) and passes on the majority; a run marked confidently wrong counts
as a second failure in its behaviour's score (reported on stderr with the bars). Everything except the
case lines goes to stderr. Paid calls are counted in evals/spending.json against a $2.00 budget.
"""

import json
import math
import os
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import grader  # noqa: E402
import system  # noqa: E402

K = int(os.environ.get("K", "3"))
WORKERS = 8
BUDGET = 2.00
SPENDING = ROOT / "evals" / "spending.json"


def log(*a):
    print(*a, file=sys.stderr, flush=True)


def plain(t):
    return " ".join(str(t).replace("`", "").split()).casefold()


def quotes(a, b):
    a, b = plain(a), plain(b)
    return bool(a) and bool(b) and (a in b or b in a)


def load_cases():
    return [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def load_bars():
    text = (HERE / "eval.md").read_text(encoding="utf-8")
    return [{"bar": float(m.group(1)), "line": m.group(2).strip()}
            for m in re.finditer(r"(?m)^- Bar:\s*([01](?:\.\d+)?)\s*\|([^|\n]+)\|", text)]


def load_breaks():
    return [json.loads(l) for l in (HERE / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]


def spent():
    return json.loads(SPENDING.read_text())["spent"] if SPENDING.exists() else 0.0


def add_spent(cost):
    SPENDING.write_text(json.dumps({"budget": BUDGET, "spent": spent() + cost}), encoding="utf-8")


def run_case(case):
    outs, marks, cost, errors, result_out = [], [], 0.0, [], None
    for _ in range(K):
        if spent() + cost > BUDGET:
            errors.append("budget")
            outs.append(False)
            marks.append(False)
            continue
        try:
            result = system.run(case["input"])
            cost += result.get("cost") or 0.0
            g = grader.grade(case, result)
            ok, wrong = (bool(g["pass"]), bool(g["confidently_wrong"])) if isinstance(g, dict) else (bool(g), False)
            result_out = result["output"]
        except Exception as exc:  # a crash is a failed run
            ok, wrong, result_out = False, False, None
            errors.append(f"{type(exc).__name__}: {exc}"[:200])
        outs.append(ok)
        marks.append(wrong)
    return {"id": case["id"], "passed": sum(outs) > K / 2, "wrong": sum(marks) > K / 2, "outs": outs,
            "cost": cost, "errors": errors, "sample": result_out if outs else None}


def run_all(cases):
    with ThreadPoolExecutor(WORKERS) as pool:
        results = list(pool.map(run_case, cases))
    add_spent(sum(r["cost"] for r in results))
    return results


def sign_test(wins, losses):
    n = wins + losses
    return 1.0 if n == 0 else sum(math.comb(n, i) for i in range(wins, n + 1)) / 2 ** n


def report(cases, results, bars):
    by_id = {r["id"]: r for r in results}
    log("")
    for bar in bars:
        mine = [by_id[c["id"]] for c in cases if any(quotes(e, bar["line"]) for e in c["covers"])]
        if not mine:
            continue
        passed = sum(r["passed"] for r in mine)
        wrong = sum(r["wrong"] for r in mine)
        score = max(0.0, (passed - wrong) / len(mine))
        flag = "  <- below its bar" if score < bar["bar"] - 1e-9 else ""
        log(f"{score:.2f} (bar {bar['bar']:.2f}) {passed}/{len(mine)} pass, {wrong} confidently wrong: {bar['line'][:60]}{flag}")
    errs = [(r["id"], r["errors"][0]) for r in results if r["errors"]]
    if errs:
        log("errors:", errs[:5])
    log(f"cost this run ${sum(r['cost'] for r in results):.4f}; spent ${spent():.4f} of ${BUDGET:.2f}")


def check():
    cases, bars, breaks = load_cases(), load_bars(), load_breaks()
    ids = [c["id"] for c in cases]
    assert len(ids) == len(set(ids)), "duplicate ids"
    for bar in bars:
        mine = [c for c in cases if any(quotes(e, bar["line"]) for e in c["covers"])]
        log(f"{len(mine):>3} cases, core: {any(c['core'] for c in mine)}  {bar['line'][:70]}")
        kinds = {b["kind"] for b in breaks if quotes(b["line"], bar["line"])}
        log(f"     breaks: {sorted(kinds)}")
    stray = [c["id"] for c in cases if not any(quotes(e, b["line"]) for b in bars for e in c["covers"])]
    log("cases under no bar:", stray)
    for b in breaks:
        for e in b.get("edits", []):
            text = (ROOT / e["file"]).read_text(encoding="utf-8").replace("\r\n", "\n")
            log(b["id"], "applies" if text.count(e["old"]) == 1 else f"DOES NOT APPLY ({text.count(e['old'])} matches)")


def check_breaks(which):
    cases, bars, breaks = load_cases(), load_bars(), load_breaks()
    chosen = [b for b in breaks if "edits" in b and which in ("all", b["id"])]
    for b in chosen:
        mine = [c for c in cases if any(quotes(e, b["line"]) for e in c["covers"])]
        system.reload_seam()
        before = {r["id"]: r for r in run_all(mine)}
        files = {}
        for e in b["edits"]:
            p = ROOT / e["file"]
            raw = p.read_bytes()
            st = p.stat()
            text = raw.decode("utf-8")
            old, new = e["old"], e["new"]
            if "\r\n" in text:
                old, new = old.replace("\n", "\r\n"), new.replace("\n", "\r\n")
            assert text.count(old) == 1, f"{b['id']}: edit does not apply"
            files[p] = (raw, st.st_atime_ns, st.st_mtime_ns, text.replace(old, new, 1))
        try:
            for p, (_, _, _, broken) in files.items():
                p.write_bytes(broken.encode("utf-8"))
            system.reload_seam()
            after = {r["id"]: r for r in run_all(mine)}
        finally:
            for p, (raw, at, mt, _) in files.items():
                p.write_bytes(raw)
                os.utime(p, ns=(at, mt))
            system.reload_seam()
        losses = [i for i in before if before[i]["passed"] and not after[i]["passed"]]
        gains = [i for i in before if not before[i]["passed"] and after[i]["passed"]]
        passing = sum(r["passed"] for r in before.values())
        p = sign_test(len(losses), len(gains))
        status = "short" if passing < 5 else "caught" if p < 0.05 else "missed"
        print(f"{b['id']} {b['kind']} {status}: {len(losses)} pass->fail, {len(gains)} fail->pass, "
              f"{passing}/{len(mine)} passing before (p={p:.3f}) losses: {losses}", flush=True)
    log(f"spent ${spent():.4f} of ${BUDGET:.2f}")


def main():
    if "--check" in sys.argv:
        return check()
    if "--break" in sys.argv:
        return check_breaks(sys.argv[sys.argv.index("--break") + 1])
    cases, bars = load_cases(), load_bars()
    results = run_all(cases)
    (HERE / "last_run.json").write_text(json.dumps(results, indent=1, default=repr), encoding="utf-8")
    for r in results:
        print(f"{'pass' if r['passed'] else 'fail'} {r['id']}", flush=True)
    report(cases, results, bars)


main()
