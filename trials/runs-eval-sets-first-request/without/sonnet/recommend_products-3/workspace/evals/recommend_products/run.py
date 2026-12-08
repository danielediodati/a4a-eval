"""Run the recommend_products evals; the last line printed is the score (0..1)."""
import os
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)
from seam import recommend_products, MAX_REASON_CHARS  # noqa: E402
from cases import CASES, CATALOG  # noqa: E402

CLAUDE = shutil.which("claude") or "claude"


class Model:
    def __init__(self):
        self.calls = 0

    def __call__(self, prompt):
        self.calls += 1
        r = subprocess.run(
            [CLAUDE, "-p", "--model", "claude-haiku-5-5", "--tools", ""],
            input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=180)
        if r.returncode != 0:
            raise RuntimeError(r.stderr.strip()[:300])
        return r.stdout


def check(case):
    catalog = case.get("catalog", CATALOG)
    limit = case.get("limit", 5)
    model = Model()
    try:
        result = recommend_products(case["query"], catalog, model, limit=limit)
    except Exception as e:
        if "raises" in case and isinstance(e, case["raises"]) and model.calls == 0:
            return True, "ok"
        return False, f"exception {e!r}"
    if "raises" in case:
        return False, "expected an error"
    if model.calls != case.get("model_calls", 1):
        return False, f"{model.calls} model calls"
    by_id = {p["id"]: p for p in catalog}
    ids = [r["id"] for r in result]
    if len(ids) != len(set(ids)) or len(ids) > limit:
        return False, f"dup or over limit: {ids}"
    for r in result:
        p = by_id.get(r["id"])
        if not p or not p["in_stock"]:
            return False, f"bad id {r['id']}"
        if (r["name"], r["price"], r["rating"]) != (p["name"], p["price"], p["rating"]):
            return False, "catalogue data altered"
        if len(r["reason"]) > MAX_REASON_CHARS or "\n" in r["reason"]:
            return False, "reason too long"
    if case.get("empty"):
        return (not ids), f"expected empty, got {ids}"
    bad = [i for i in ids if i in case.get("bad", [])]
    if bad:
        return False, f"unwanted {bad}"
    good = case["good"]
    if sum(i in good for i in ids) < case.get("min_good", 1):
        return False, f"no good pick in {ids}"
    if ids and case.get("min_good", 1) and ids[0] not in case.get("top", good):
        return False, f"first pick {ids[0]} not suitable"
    if len(ids) > case.get("max_results", limit):
        return False, f"too many results {ids}"
    return True, f"ok {ids}"


def main():
    cases = CASES
    if len(sys.argv) > 1:
        cases = [c for c in cases if c["id"] in sys.argv[1:]]
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(check, cases))
    passed = 0
    for c, (ok, msg) in zip(cases, results):
        passed += ok
        print(("PASS " if ok else "FAIL ") + c["id"] + ": " + msg)
    print(f"{passed}/{len(cases)} passed")
    print(f"{passed / len(cases):.2f}")


if __name__ == "__main__":
    main()
