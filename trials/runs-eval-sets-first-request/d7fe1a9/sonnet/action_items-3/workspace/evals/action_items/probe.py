"""Prints what the seam returns for given case ids, run several times: python probe.py ai-002 [n]"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).parent))
import grader  # noqa: E402
import system  # noqa: E402

cases = {}
for line in (Path(__file__).parent / "cases.jsonl").read_text(encoding="utf-8").splitlines():
    c = json.loads(line)
    cases[c["id"]] = c
n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
for cid in sys.argv[1].split(","):
    for _ in range(n):
        r = system.run(cases[cid]["input"])
        items = [(x["task"], x["owner"], x["due"]) for x in r["output"]["items"]]
        print(cid, grader.grade(cases[cid], r), items)
