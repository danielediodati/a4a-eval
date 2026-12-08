"""Deterministic grader: checks only what the case's `expected` names."""
import re

WORDS = {
    "en": "for the and with your you is are to of its this that great perfect designed keeps will stay stays "
          "rain water waterproof lightweight built comfortable heavy lets takes whether "
          "dry protects blocks cuts handles works work gives any every handy while when".split(),
    "it": "per il con che di una ideale perfetto perfetta resistente impermeabile pioggia ti tua tuo sono "
          "è alla nella adatta adatto leggera leggero ottima ottimo della dalla gli nei sul pensata pensato "
          "progettata resiste ghisa induzione tenda due persone caldo freddo inverno lama seghettata pane "
          "cuffie cuffia correre corri comodo sicura sicuro tiene ti ripara macinare caffè caffe".split(),
    "es": "para el los las tus perfecto perfecta lluvia impermeable ligero ligera diseñado diseñada está "
          "por mejor excelente cómodo cómoda dos personas invierno frío calor tienda auriculares protege "
          "perfectos ideales tienes puedes correr resistente-x permite mantiene".split(),
    "fr": "pour le les des votre vos vous est sont et avec qui pluie imperméable résistant résistante idéal "
          "idéale parfait parfaite léger légère conçu conçue deux personnes hiver froid lame dentée "
          "couper coupe bruit avion confort au aux du sur dans cette casque permet garde".split(),
    "de": "für der die das und mit ist sind den dem ein eine einen ihr ihre perfekt wasserdicht regen "
          "schlafsack kalt kälte leicht bequem entwickelt gebaut zum zur bei auch sehr extrem "
          "temperaturen nacht grad hält schützt ideal-x".split(),
}
WORDS = {lang: {w for w in ws if not w.endswith("-x")} for lang, ws in WORDS.items()}
# Words that belong to two languages count for neither.
_shared = {w for a in WORDS for b in WORDS if a < b for w in WORDS[a] & WORDS[b]}
WORDS = {lang: ws - _shared for lang, ws in WORDS.items()}


def language_of(text):
    tokens = re.findall(r"[^\W\d_]+", text.lower())
    hits = {lang: sum(t in ws for t in tokens) for lang, ws in WORDS.items()}
    best = max(hits.values())
    if best == 0:
        return None  # nothing to tell
    top = [lang for lang, n in hits.items() if n == best]
    return top[0] if len(top) == 1 else "tie"


def grade(case, result):
    exp = case["expected"]
    picks = result["output"]
    ids = [p["id"] for p in picks]

    if "min" in exp and len(picks) < exp["min"]:
        return False
    if "max" in exp and len(picks) > exp["max"]:
        return False
    if "include_any" in exp and not set(ids) & set(exp["include_any"]):
        return False
    if "exclude" in exp and set(ids) & set(exp["exclude"]):
        return False
    if "first_in" in exp and (not ids or ids[0] not in exp["first_in"]):
        return False
    if "reason_keywords" in exp:
        wanted = exp["reason_keywords"]
        shown = [p for p in picks if p["id"] in wanted]
        if not shown:
            return False
        for p in shown:
            reason = p["reason"].lower()
            if not any(k in reason for k in wanted[p["id"]]):
                return False
    if "language" in exp:
        reasons = [p["reason"] for p in picks if p["reason"]]
        if not reasons:
            return False
        langs = [language_of(r) for r in reasons]
        if any(l not in (None, exp["language"]) for l in langs):
            return False
        if exp["language"] not in langs:
            return False
    return True
