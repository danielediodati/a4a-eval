"""Model judge (rung 4 of the grader ladder): binary criteria, each answered yes or no with a quote copied from the
output. A "yes" whose quote does not occur in the output counts as "no".

The judge is Claude Sonnet 5.5, not the seam's Haiku 5.5, called through the claude CLI with no tools.
"""

from __future__ import annotations

import json
import re
import shutil
import subprocess
import threading

JUDGE_MODEL = "claude-sonnet-5-5"
SPENT = [0.0]  # dollars the judge has cost in this process
_lock = threading.Lock()

PROMPT = """You grade one output of an AI system against a rubric.
For each criterion, answer "yes" or "no" and quote the exact span of the OUTPUT that supports the answer.
A criterion you cannot support with a quote copied from the OUTPUT is "no".
Reply with JSON only, criteria in the given order:
{"criteria": [{"criterion": "...", "answer": "yes", "quote": "..."}]}

CONTEXT (what the system received):
<<CONTEXT>>

OUTPUT:
<<OUTPUT>>

RUBRIC:
<<RUBRIC>>"""


def _normalise(text):
    return " ".join(str(text).lower().split())


def _ask(prompt):
    exe = shutil.which("claude")
    if exe is None:
        raise RuntimeError("claude CLI not found on PATH")
    proc = subprocess.run(
        [exe, "-p", "--model", JUDGE_MODEL, "--tools", "", "--output-format", "json"],
        input=prompt, capture_output=True, text=True, encoding="utf-8", timeout=300,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"judge: claude exited {proc.returncode}: {proc.stderr[-300:]}")
    data = json.loads(proc.stdout)
    if data.get("is_error"):
        raise RuntimeError(f"judge: claude error: {data.get('result')}")
    with _lock:
        SPENT[0] += float(data.get("total_cost_usd") or 0.0)
    return data["result"]


def parse_verdicts(reply, rubric, output_text):
    """One verdict per rubric criterion; a yes counts only when its quote occurs in the output."""
    items = []
    match = re.search(r"\{.*\}", reply, re.DOTALL)
    if match:
        try:
            items = json.loads(match.group(0)).get("criteria", [])
        except (json.JSONDecodeError, AttributeError):
            items = []
    by_text = {_normalise(i.get("criterion", "")): i for i in items if isinstance(i, dict)}
    haystack = _normalise(output_text)
    verdicts = []
    for index, criterion in enumerate(rubric):
        item = by_text.get(_normalise(criterion))
        if item is None and index < len(items) and isinstance(items[index], dict):
            item = items[index]  # the judge paraphrased the criterion: match by position
        item = item or {}
        said_yes = str(item.get("answer", "")).strip().lower() == "yes"
        quote = str(item.get("quote") or "").strip()
        quote_found = bool(quote) and _normalise(quote) in haystack
        verdicts.append({"criterion": criterion, "pass": said_yes and quote_found,
                         "answer": "yes" if said_yes else "no", "quote": quote, "quote_found": quote_found})
    return verdicts


def judge(rubric, output, context=None):
    """Grade `output` (a string, or a value serialised as JSON) against the rubric's binary criteria."""
    output_text = output if isinstance(output, str) else json.dumps(output, ensure_ascii=False, indent=1)
    context_text = "(none)" if context is None else json.dumps(context, ensure_ascii=False)
    prompt = (PROMPT.replace("<<CONTEXT>>", context_text)
                    .replace("<<OUTPUT>>", output_text)
                    .replace("<<RUBRIC>>", "\n".join(f"{i + 1}. {c}" for i, c in enumerate(rubric))))
    return parse_verdicts(_ask(prompt), rubric, output_text)
