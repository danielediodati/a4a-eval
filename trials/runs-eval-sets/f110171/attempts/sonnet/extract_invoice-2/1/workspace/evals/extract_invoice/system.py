"""Run one case through extract_invoice, on Claude Haiku 5.5 via `claude -p` with no tools."""

import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from seam import InvoiceError, extract_invoice  # noqa: E402

MODEL = "claude-haiku-5-5"
PROVIDER = "claude-cli"
COST_PER_CASE = 0.0003


def run(case_input):
    spent = {"cost": 0.0, "calls": 0, "tokens": 0, "raw": None}

    def model(prompt):
        spent["calls"] += 1
        # An empty working directory and no settings: the seam's prompt is all the model is given,
        # with a one-line system prompt in place of Claude Code's own.
        with tempfile.TemporaryDirectory() as empty:
            done = subprocess.run(
                [shutil.which("claude"), "-p", "--model", MODEL, "--tools", "",
                 "--system-prompt", "You are a helpful assistant.", "--setting-sources", "",
                 "--strict-mcp-config", "--no-session-persistence", "--disable-slash-commands",
                 "--output-format", "json"],
                input=prompt, capture_output=True, text=True, encoding="utf-8", cwd=empty, timeout=180)
        if done.returncode != 0:
            raise RuntimeError(f"claude exited {done.returncode}: {done.stderr or done.stdout}")
        answer = json.loads(done.stdout)
        if answer.get("is_error"):
            raise RuntimeError(f"claude failed: {answer.get('result')}")
        spent["cost"] += answer["total_cost_usd"]
        spent["tokens"] += sum(v for k, v in answer["usage"].items() if k.endswith("_tokens") and isinstance(v, int))
        spent["raw"] = answer["result"]
        return answer["result"]

    try:
        record = extract_invoice(case_input["text"], model)
        output = json.loads(json.dumps(record, default=str))  # dates and Decimals as strings
    except InvoiceError as error:  # a result of the seam, not a crash
        output = {"error": str(error)}
    output["model_answer_text"] = spent["raw"]
    return {"output": output, "calls": spent["calls"], "cost": spent["cost"], "tokens": spent["tokens"]}
