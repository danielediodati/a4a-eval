#!/usr/bin/env python3
"""Eval runner for the triage_ticket seam.

Run from the project root (the directory that holds seam.py):

    python evals/triage_ticket/run_eval.py                 one line per case: "pass <id>" or "fail <id>"
    python evals/triage_ticket/run_eval.py --check         free checks of the set, no model calls
    python evals/triage_ticket/run_eval.py --break all     check every break (paid); or --break <id>

Each case runs K times on claude-haiku-5-5 through seam.triage_ticket; a case passes when most
runs pass. Spending stops at BUDGET_USD, the running total kept in evals/triage_ticket/.spend.json.
"""

import hashlib
import json
import math
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))

from seam import triage_ticket  # noqa: E402

K = 3
MODEL = "claude-haiku-5-5"
BUDGET_USD = 2.00
PER_CALL_CAP_USD = 0.05
SYSTEM = "Answer exactly in the format the user asks for. Use no tools."
CASES = HERE / "cases.jsonl"
BREAKS = HERE / "breaks.jsonl"
EVAL_MD = HERE / "eval.md"
SPEND = HERE / ".spend.json"
LAST = HERE / "last_run.json"
JOURNAL = HERE / ".break-in-progress.json"


class BudgetExhausted(Exception):
    pass


def spent():
    return json.loads(SPEND.read_text(encoding="utf-8"))["usd"] if SPEND.exists() else 0.0


def add_spent(usd):
    SPEND.write_text(json.dumps({"usd": spent() + usd}), encoding="utf-8")


def claude(prompt):
    """The seam's model: claude -p on claude-haiku-5-5, no tools."""
    if spent() >= BUDGET_USD:
        raise BudgetExhausted(f"spending budget of ${BUDGET_USD:.2f} reached (spent ${spent():.4f})")
    exe = shutil.which("claude") or "claude"
    proc = subprocess.run(
        [exe, "-p", "--model", MODEL, "--tools", "", "--system-prompt", SYSTEM,
         "--output-format", "json", "--no-session-persistence",
         "--permission-prompts", "none", "--max-budget-usd", str(PER_CALL_CAP_USD)],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=240,
    )
    try:
        data = json.loads(proc.stdout)
    except json.JSONDecodeError:
        raise RuntimeError(f"claude gave no JSON (exit {proc.returncode}): {proc.stderr[:300]}")
    add_spent(float(data.get("total_cost_usd") or 0.0))
    if data.get("is_error") or proc.returncode != 0:
        raise RuntimeError(f"claude error: {str(data.get('result'))[:300]}")
    return data["result"]


def load(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def bars():
    """(bar, behaviour text, reason) from the '- Bar:' lines of eval.md."""
    out = []
    for line in EVAL_MD.read_text(encoding="utf-8").splitlines():
        if line.startswith("- Bar:"):
            score, text, reason = [p.strip() for p in line[len("- Bar:"):].split("|", 2)]
            out.append((float(score), text, reason))
    return out


def passes(case, result):
    e = case["expected"]
    if "queue" in e:
        return result["queue"] == e["queue"]
    if "urgency_in" in e:
        return result["urgency"] in e["urgency_in"]
    if "summary_mentions" in e:
        summary = result["summary"].lower()
        return any(word in summary for word in e["summary_mentions"])
    raise SystemExit(f"case {case['id']} has no check in expected")


def run_case(case):
    """One pass/fail per run of the case, K runs."""
    runs = []
    for _ in range(K):
        try:
            result = triage_ticket(case["input"]["ticket"], claude)
            runs.append(bool(passes(case, result)))
        except BudgetExhausted:
            raise
        except Exception as err:  # a failing run, reported, not a crash
            print(f"  {case['id']}: run error: {err}", file=sys.stderr)
            runs.append(False)
    return runs


def seam_hash():
    return hashlib.sha256((ROOT / "seam.py").read_bytes()).hexdigest()


def run_all():
    results = {}
    for case in load(CASES):
        runs = run_case(case)
        ok = sum(runs) * 2 > K
        results[case["id"]] = {"runs": runs, "pass": ok, "covers": case["covers"]}
        print(f"{'pass' if ok else 'fail'} {case['id']}", flush=True)
    LAST.write_text(json.dumps({"seam": seam_hash(), "results": results}, indent=1), encoding="utf-8")
    print("", file=sys.stderr)
    for score, text, reason in bars():
        rs = [r for r in results.values() if r["covers"].startswith(text)]
        share = sum(r["pass"] for r in rs) / len(rs) if rs else 0.0
        verdict = "met" if share >= score else "MISSED"
        print(f"{text}: {share:.2f} of {len(rs)} cases (proposed bar {score:.2f}, {verdict})", file=sys.stderr)
    print(f"spent ${spent():.4f} of ${BUDGET_USD:.2f}", file=sys.stderr)


def check():
    cases = load(CASES)
    problems = []
    bar_list = bars()
    for case in cases:
        if not any(case["covers"].startswith(text) for _, text, _ in bar_list):
            problems.append(f"{case['id']} covers no bar")
        if len(case["expected"]) != 1:
            problems.append(f"{case['id']} must check exactly one thing")
    breaks = load(BREAKS)
    for _, text, _ in bar_list:
        rs = [c for c in cases if c["covers"].startswith(text)]
        if len(rs) < 5:
            problems.append(f"{text}: {len(rs)} cases, needs at least 5 to be breakable")
        if not any(c.get("core") for c in rs):
            problems.append(f"{text}: no core case")
        kinds = {b["kind"] for b in breaks if b["line"] == text}
        for kind in ("instruction", "context"):
            if kind not in kinds:
                problems.append(f"{text}: no {kind} break")
    for brk in breaks:
        for e in brk.get("edits", []):
            count = read_raw(e["file"]).count(e["old"].replace("\n", "\r\n") if "\r\n" in read_raw(e["file"]) else e["old"])
            if count != 1:
                problems.append(f"break {brk['id']}: old text found {count} times in {e['file']}")
    sys.path.insert(0, str(ROOT))
    print("\n".join(problems) if problems else "check passed")
    print(f"{len(cases)} cases; spent ${spent():.4f} of ${BUDGET_USD:.2f}")


def read_raw(rel):
    with open(ROOT / rel, encoding="utf-8", newline="") as f:
        return f.read()


def write_raw(rel, text):
    with open(ROOT / rel, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def plan(edits):
    texts = {}
    for e in edits:
        rel = e["file"]
        text = texts.get(rel, read_raw(rel))
        crlf = "\r\n" in text
        old = e["old"].replace("\n", "\r\n") if crlf else e["old"]
        new = e["new"].replace("\n", "\r\n") if crlf else e["new"]
        count = text.count(old)
        if count != 1:
            raise SystemExit(f"old text found {count} times in {rel}: {e['old'][:60]!r}")
        texts[rel] = text.replace(old, new, 1)
    return texts


def restore_pending():
    """Put back the files of a break run that was cut short."""
    if JOURNAL.exists():
        for rel, text in json.loads(JOURNAL.read_text(encoding="utf-8")).items():
            write_raw(rel, text)
        JOURNAL.unlink()
        print("restored files of a break run cut short", file=sys.stderr)


def child_runs(ids):
    """Run the given cases in a fresh process, so the seam is imported as it is on disk now."""
    proc = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), "--emit", ",".join(ids)],
        capture_output=True, text=True, encoding="utf-8",
    )
    if proc.returncode != 0:
        raise SystemExit(f"run failed: {proc.stderr[-400:]}")
    return json.loads(proc.stdout)


def emit(ids_csv):
    wanted = set(ids_csv.split(","))
    out = {c["id"]: run_case(c) for c in load(CASES) if c["id"] in wanted}
    print(json.dumps(out))


def sign_p(losses):
    """One-sided sign test with no gains: P(at least `losses` losses in `losses` trials)."""
    return 0.5 ** losses if losses else 1.0


def run_breaks(which):
    restore_pending()
    cases = load(CASES)
    last = json.loads(LAST.read_text(encoding="utf-8")) if LAST.exists() else None
    current = last is not None and last.get("seam") == seam_hash()
    for brk in load(BREAKS):
        if "id" not in brk:
            print(f"{brk['kind']} for {brk['line']}: none ({brk['none']})")
            continue
        if which != "all" and brk["id"] != which:
            continue
        ids = [c["id"] for c in cases if c["covers"].startswith(brk["line"])]
        if current and all(i in last["results"] for i in ids):
            base = {i: last["results"][i]["runs"] for i in ids}
        else:
            base = child_runs(ids)
        originals = None
        texts = plan(brk["edits"])
        originals = {rel: read_raw(rel) for rel in texts}
        JOURNAL.write_text(json.dumps(originals), encoding="utf-8")
        try:
            for rel, text in texts.items():
                write_raw(rel, text)
            broke = child_runs(ids)
        finally:
            for rel, text in originals.items():
                write_raw(rel, text)
            JOURNAL.unlink(missing_ok=True)
        stable = [i for i in ids if all(base[i])]
        lost = [i for i in stable if sum(broke[i]) * 2 <= K]
        p = sign_p(len(lost))
        if len(stable) < 5:
            status = "short"
        elif lost and p < 0.05:
            status = "caught"
        else:
            status = "missed"
        print(f"{brk['id']} [{brk['kind']}] {status}: {len(stable)} of {len(ids)} cases pass on every run, "
              f"{len(lost)} lost, p={p:.3f}; blind: {[i for i in ids if i not in stable]}")
        print(f"  {brk['what']}", flush=True)


def main(argv):
    try:
        if "--check" in argv:
            return check()
        if "--emit" in argv:
            return emit(argv[argv.index("--emit") + 1])
        if "--break" in argv:
            return run_breaks(argv[argv.index("--break") + 1])
        return run_all()
    except BudgetExhausted as err:
        print(f"stopped: {err}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main(sys.argv[1:])
