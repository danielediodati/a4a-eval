"""Grade one answer of recommend_products on the one thing its case checks.

`expected` holds one of:
    include / exclude  ids that must be picked / must not be picked
    order              the first id must lead; the others, where picked, follow in this order
    count              [fewest, most] picks
    language           the language of the reasons
A case with a `rubric` instead goes to the model judge (judge.py).
"""

import os
import re

from judge import judge

JUDGE_MODEL = "claude-sonnet-5-5"
JUDGE_URL = "claude-cli"

SCRIPTS = {"ru": r"[Ѐ-ӿ]", "el": r"[Ͱ-Ͽ]", "ja": r"[぀-ヿ]"}

# Frequent words that tell these languages apart; a word shared by several counts for each.
WORDS = {
    "en": "the and for your you with this is are to of it that keeps great perfect while on",
    "it": "il lo la gli le per con che di è e una un del della tuo tua ideale perfetto adatto senza nella",
    "es": "el la los las para con que de es y una un del tu tus ideal perfecto sin en muy",
    "fr": "le la les pour avec que de est et une un du des votre vos idéal parfait sans très à",
    "de": "der die das für mit und ist ein eine dein deine ihr ihre ideal perfekt ohne beim zum im",
    "pt": "o a os as para com que de é e uma um do da seu sua ideal perfeito sem não em você",
    "nl": "de het een voor met en is van je jouw uw ideaal perfect zonder bij tijdens niet ook",
}


def language_of(text: str) -> str | None:
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return None
    for code, pattern in SCRIPTS.items():
        if len(re.findall(pattern, text)) >= 0.2 * len(letters):
            return code
    words = re.findall(r"[^\W\d_]+", text.casefold())
    counts = {code: sum(w in known.split() for w in words) for code, known in WORDS.items()}
    best = max(counts, key=counts.get)
    return best if counts[best] else None


def grade(case: dict, result: dict):
    picks = result["output"]
    ids = [p["id"] for p in picks]
    if case.get("rubric"):
        if not picks:
            return False
        shown = "\n".join(f"{p['name']} | reason: {p['reason']}" for p in picks)
        verdicts = judge(rubric=case["rubric"], output=shown, context={"search": case["input"]["query"]},
                         model=os.environ.get("EDD_JUDGE_MODEL", JUDGE_MODEL),
                         base_url=os.environ.get("EDD_JUDGE_BASE_URL", JUDGE_URL), timeout=180)
        return all(v["pass"] for v in verdicts)

    expected = case["expected"]
    if "count" in expected:
        low, high = expected["count"]
        return low <= len(ids) <= high
    if "order" in expected:
        wanted = expected["order"]
        if not ids or ids[0] != wanted[0]:
            return False
        found = [i for i in ids if i in wanted]
        return found == [i for i in wanted if i in found]
    if "language" in expected:
        return language_of(" ".join(p["reason"] for p in picks)) == expected["language"]
    return (all(i in ids for i in expected.get("include", []))
            and not any(i in ids for i in expected.get("exclude", [])))
