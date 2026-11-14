"""Checks the eval set on its breaks: for each break, runs the cases of its line on the seam as it is
and with the break written into seam.py, then puts seam.py back. Caught = cases turned pass->fail
outnumber fail->pass, one-sided sign test p < 0.05. Usage: python evals/recommend_products/check_breaks.py [break-id ...]"""

import json
import math
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent.parent
REPORT = HERE / "report.py"


def sign_p(wins, losses):
    n = wins + losses
    return 1.0 if n == 0 else sum(math.comb(n, i) for i in range(wins, n + 1)) / 2 ** n


def run(ids):
    done = subprocess.run([sys.executable, "-B", str(REPORT), "--json", "--ids", ",".join(ids)],
                          capture_output=True, text=True, encoding="utf-8", cwd=PROJECT)
    sys.stderr.write(done.stderr)
    return {r["id"]: r for r in json.loads(done.stdout)}


def main():
    cases = [json.loads(l) for l in (HERE / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    breaks = [json.loads(l) for l in (HERE / "breaks.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
    chosen = sys.argv[1:]
    for br in breaks:
        if chosen and br["id"] not in chosen:
            continue
        ids = [c["id"] for c in cases if br["line"] in c["covers"]]
        before = run(ids)
        path = PROJECT / br["edits"][0]["file"]
        original = path.read_bytes()
        stat = path.stat()
        text = original.decode("utf-8")
        for e in br["edits"]:
            assert text.count(e["old"]) == 1, f"{br['id']}: edit does not apply once"
            text = text.replace(e["old"], e["new"], 1)
        try:
            path.write_bytes(text.encode("utf-8"))
            after = run(ids)
        finally:
            path.write_bytes(original)
            os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns))
        (HERE / "runs").mkdir(exist_ok=True)
        (HERE / "runs" / f"{br['id']}.json").write_text(
            json.dumps({"before": before, "after": after}, ensure_ascii=False, indent=1), encoding="utf-8")
        losses = [i for i in ids if before[i]["passed"] and not after[i]["passed"]]
        gains = [i for i in ids if not before[i]["passed"] and after[i]["passed"]]
        blind = [i for i in ids if not before[i]["passed"]]
        passing = len(ids) - len(blind)
        p = sign_p(len(losses), len(gains))
        status = "short" if passing < 5 else ("caught" if p < 0.05 else "missed")
        print(f"{br['id']}: {status} ({len(ids)} cases, {passing} passing before; "
              f"-{len(losses)} +{len(gains)}, p={p:.3f}) lost: {losses} blind: {blind}")


if __name__ == "__main__":
    main()
