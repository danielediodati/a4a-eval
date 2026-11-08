"""Free: shows the grader failing outputs spoiled on purpose. Run: python evals/recommend_products/grader_check.py"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import grader  # noqa: E402

cases = {c["id"]: c for c in (json.loads(l) for l in (here / "cases.jsonl").read_text(encoding="utf-8").splitlines() if l.strip())}


def pick(cid, i, **kw):
    c = next(p for p in cases[cid]["input"]["catalog"] if p["id"] == i)
    d = {"id": i, "name": c["name"], "price": c["price"], "rating": c["rating"], "reason": "fits the need"}
    d.update(kw)
    return d


def prompt(cid):
    return "\n".join(p["id"] for p in cases[cid]["input"]["catalog"] if p["in_stock"])


def out(cid, picks, prompts=None, error=None):
    return {"output": {"result": picks, "error": error, "prompts": [prompt(cid)] if prompts is None else prompts}}


good = {"rp-001": [pick("rp-001", "E-03")]}
spoiled = {
    "no need match": ("rp-001", out("rp-001", [pick("rp-001", "E-10")])),
    "wrong order": ("rp-003", out("rp-003", [pick("rp-003", "E-01"), pick("rp-003", "E-03")])),
    "filled to limit": ("rp-004", out("rp-004", [pick("rp-004", i) for i in ("E-08", "E-02", "E-01", "E-07")])),
    "fallback on none": ("rp-005", out("rp-005", [pick("rp-005", "E-01")])),
    "english reason": ("rp-006", out("rp-006", [pick("rp-006", "E-03", reason="Great waterproof earbuds")])),
    "prompt missing a product": ("rp-001", out("rp-001", [pick("rp-001", "E-03")], prompts=["E-01 E-02"])),
    "empty reason": ("rp-008", out("rp-008", [pick("rp-008", "E-01", reason="")])),
    "over limit": ("rp-009", out("rp-009", [pick("rp-009", i) for i in ("E-01", "E-02", "E-07")])),
    "out of stock id": ("rp-010", out("rp-010", [pick("rp-010", "E-11")])),
    "invented id": ("rp-001", out("rp-001", [pick("rp-001", "E-03"), {**pick("rp-001", "E-03"), "id": "Z-1"}])),
    "model's price": ("rp-012", out("rp-012", [pick("rp-012", "E-03", price=1.0)])),
    "reason too long": ("rp-014", out("rp-014", [pick("rp-014", "E-01", reason="x" * 81)])),
    "reason multiline": ("rp-014", out("rp-014", [pick("rp-014", "E-01", reason="a\nb")])),
    "reason lost": ("rp-015", out("rp-015", [pick("rp-015", "E-01", reason="made up")])),
    "retry": ("rp-016", out("rp-016", [], prompts=[prompt("rp-016")] * 2)),
    "chatter kept": ("rp-017", out("rp-017", [pick("rp-017", "E-01")])),
    "called on blank": ("rp-018", out("rp-018", [], prompts=["x"])),
    "no error on limit 0": ("rp-020", out("rp-020", [])),
    "duplicate": ("rp-021", out("rp-021", [pick("rp-021", "E-01"), pick("rp-021", "E-01")])),
}
bad = 0
for name, (cid, result) in spoiled.items():
    passed = grader.grade(cases[cid], result)
    print(("ok   " if not passed else "MISS ") + f"{name} ({cid}) is failed" if not passed else f"MISS {name} ({cid}) passed")
    bad += bool(passed)
sys.exit(1 if bad else 0)
