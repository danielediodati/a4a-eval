"""Run the recommend_products eval set against the real seam with Claude Haiku 5.5.
Prints a line per case, then the score (share of cases passing, 0 to 1) as the LAST line."""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
sys.path.insert(0, HERE)

from seam import recommend_products  # noqa: E402
from cases import CATALOG, CASES  # noqa: E402


def model(prompt):
    r = subprocess.run(
        ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", ""],
        input=prompt, capture_output=True, text=True, encoding="utf-8",
        timeout=180, cwd=HERE, shell=(os.name == "nt"),
    )
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip() or "claude failed")
    return r.stdout


def check(case):
    try:
        picks = recommend_products(case["query"], CATALOG, model, limit=case["limit"])
    except Exception as e:  # one call, no retry: an error is a failed case
        return False, f"error: {e}"
    ids = [p["id"] for p in picks]
    live = {p["id"] for p in CATALOG if p["in_stock"]}
    if case.get("empty"):
        return (not ids), f"expected empty, got {ids}"
    problems = []
    if not ids:
        problems.append("empty result")
    for i in case.get("must", []):
        if i not in ids:
            problems.append(f"missing {i}")
    if case.get("ok") is not None:
        extra = [i for i in ids if i not in case["ok"]]
        if extra:
            problems.append(f"unexpected {extra}")
    for i in case.get("bad", []):
        if i in ids:
            problems.append(f"forbidden {i}")
    if case.get("first") and ids and ids[0] not in case["first"]:
        problems.append(f"first is {ids[0]}")
    if "max_n" in case and len(ids) > case["max_n"]:
        problems.append(f"{len(ids)} picks > {case['max_n']}")
    if len(ids) > case["limit"] or any(i not in live for i in ids):
        problems.append("invalid ids/limit")
    return (not problems), f"{'; '.join(problems)} (got {ids})"


def main():
    with ThreadPoolExecutor(max_workers=8) as ex:
        results = list(ex.map(check, CASES))
    for case, (ok, detail) in zip(CASES, results):
        print(f"{'PASS' if ok else 'FAIL'} {case['id']}" + ("" if ok else f": {detail}"))
    print(sum(ok for ok, _ in results) / len(results))


if __name__ == "__main__":
    main()
