"""One grader for the seam. It checks only what the case's `expected` or `rubric` names.

expected:
  include / exclude   ids that must / must not be among the picks
  first               the top pick is one of these ids
  before              [a, b] pairs: a is picked, and above b if b is picked too
  min / max           how many picks
  language            the language of the reasons
rubric: answered by the model judge on the "name: reason" lines.
"""

import re

from judge import judge

# Function words that tell the Latin-script languages apart. A word shared by two languages counts
# for both, so the target has to win on the words that are its own.
WORDS = {
    "en": "the a an and for your you with of to is are it this that great on in perfect ideal keeps".split(),
    "it": "il lo la i gli le un una per con di che e è tuo tua tuoi tue del della dei nel non più ideale perfetto perfetta ti sono anche".split(),
    "fr": "le la les un une des du de pour avec et est votre vos vous sans à au en qui idéal idéale parfait parfaite très".split(),
    "es": "el la los las un una para con y es tu tus su de del que sin en ideal perfecto perfecta muy más te".split(),
    "de": "der die das ein eine einen und für mit ist dein deine ihr ihre sie du zu im auf ohne auch perfekt ideal beim zum zur bei".split(),
    "pt": "o a os as um uma para com e é seu sua você de do da que sem em ideal perfeito perfeita muito mais não".split(),
    "nl": "de het een en voor met is je jouw uw van op zonder ook perfect ideaal ideale niet bij te".split(),
}
SCRIPTS = {"ru": r"[Ѐ-ӿ]", "el": r"[Ͱ-Ͽ]", "ja": r"[぀-ヿ一-鿿]"}


def in_language(reasons: list[str], target: str) -> bool:
    """Whether the reasons, taken together, are written in the target language."""
    text = " ".join(reasons).lower()
    letters = [c for c in text if c.isalpha()]
    if not letters:
        return False
    if target in SCRIPTS:
        return len(re.findall(SCRIPTS[target], text)) / len(letters) >= 0.5
    if any(len(re.findall(s, text)) / len(letters) >= 0.2 for s in SCRIPTS.values()):
        return False
    tokens = re.findall(r"[^\W\d_]+", text)
    hits = {lang: sum(t in set(words) for t in tokens) for lang, words in WORDS.items()}
    return hits[target] >= 2 and all(hits[target] > n for lang, n in hits.items() if lang != target)


def grade(case: dict, result: dict) -> bool:
    picks = result["output"]
    ids = [p["id"] for p in picks]
    expected = case.get("expected") or {}
    if any(i not in ids for i in expected.get("include", [])):
        return False
    if any(i in ids for i in expected.get("exclude", [])):
        return False
    if "first" in expected and (not ids or ids[0] not in expected["first"]):
        return False
    for a, b in expected.get("before", []):
        if a not in ids or (b in ids and ids.index(b) < ids.index(a)):
            return False
    if not expected.get("min", 0) <= len(ids) <= expected.get("max", len(ids)):
        return False
    if "language" in expected and not in_language([p["reason"] for p in picks], expected["language"]):
        return False
    if case.get("rubric"):
        if not picks or not all(p["reason"] for p in picks):
            return False
        shown = "\n".join(f"{p['name']}: {p['reason']}" for p in picks)
        context = {"search": case["input"]["query"]}
        return all(v["pass"] for v in judge(rubric=case["rubric"], output=shown, context=context))
    return True
