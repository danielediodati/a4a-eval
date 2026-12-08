"""The spending budget agreed with the user, and what this eval set has spent of it (spending.json)."""

import json
import sys
from pathlib import Path

PATH = Path(__file__).resolve().parent / "spending.json"


def _load():
    return json.loads(PATH.read_text(encoding="utf-8"))


def status():
    s = _load()
    return f"spent ${s['spent']:.4f} of ${s['budget']:.2f}"


def check(estimate, what):
    """Refuse to start when the estimated cost would pass the agreed budget."""
    s = _load()
    if s["spent"] + estimate > s["budget"] + 1e-9:
        sys.exit(f"{what} would cost about ${estimate:.2f}; {status()}: it would pass the budget. "
                 f"Ask the user before anything else is paid.")


def record(dollars, what):
    s = _load()
    s["spent"] = round(s["spent"] + dollars, 6)
    s.setdefault("log", []).append({"what": what, "cost": round(dollars, 6)})
    PATH.write_text(json.dumps(s, indent=1), encoding="utf-8")
