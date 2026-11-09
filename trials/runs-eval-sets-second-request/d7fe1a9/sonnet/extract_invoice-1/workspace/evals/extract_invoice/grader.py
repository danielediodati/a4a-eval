"""Grader of extract_invoice: a structural and reference check, no model judge.

`expected` of a case (every key optional):
  error            the seam must raise InvoiceError, its message containing this text
  calls            exact number of model calls
  fields           supplier, invoice_number, issue_date, currency, status: exact (whitespace
                   normalised); total, lines_total, net, vat: equal as decimals
  amounts_exact    the line amounts, in order
  amounts_include  amounts that must each appear among the line amounts
  description_has  texts that must each appear in some line description (case-insensitive)
Without `error`, the seam must return a record. Every output also has to hold the invariants:
at most one model call, and a currency that is an ISO 4217 code.
"""

from decimal import Decimal, InvalidOperation

ISO_4217 = set("""
AED AFN ALL AMD ANG AOA ARS AUD AWG AZN BAM BBD BDT BGN BHD BIF BMD BND BOB BRL BSD BTN BWP BYN BZD
CAD CDF CHF CLP CNY COP CRC CUP CVE CZK DJF DKK DOP DZD EGP ERN ETB EUR FJD FKP GBP GEL GHS GIP GMD
GNF GTQ GYD HKD HNL HTG HUF IDR ILS INR IQD IRR ISK JMD JOD JPY KES KGS KHR KMF KPW KRW KWD KYD KZT
LAK LBP LKR LRD LSL LYD MAD MDL MGA MKD MMK MNT MOP MRU MUR MVR MWK MXN MYR MZN NAD NGN NIO NOK NPR
NZD OMR PAB PEN PGK PHP PKR PLN PYG QAR RON RSD RUB RWF SAR SBD SCR SDG SEK SGD SHP SLE SOS SRD SSP
STN SVC SYP SZL THB TJS TMT TND TOP TRY TTD TWD TZS UAH UGX USD UYU UZS VES VND VUV WST XAF XCD XOF
XPF YER ZAR ZMW ZWG
""".split())

TEXT_FIELDS = ("supplier", "invoice_number", "issue_date", "currency", "status")
MONEY_FIELDS = ("total", "lines_total", "net", "vat")


def _norm(text):
    return " ".join(str(text).split())


def _dec(value):
    try:
        return Decimal(str(value))
    except InvalidOperation:
        return None


def grade(case, result):
    out = result["output"]
    expected = case.get("expected") or {}

    if out["calls"] > 1:  # one model call, no retry
        return False
    if "calls" in expected and out["calls"] != expected["calls"]:
        return False

    if "error" in expected:
        return (not out["ok"]) and expected["error"].lower() in out["error"].lower()
    if not out["ok"]:
        return False
    rec = out["result"]

    if rec["currency"] not in ISO_4217:  # currency in ISO 4217
        return False
    if rec["status"] not in ("ok", "mismatch"):
        return False

    fields = expected.get("fields", {})
    for key in TEXT_FIELDS:
        if key in fields and _norm(rec.get(key, "")) != _norm(fields[key]):
            return False
    for key in MONEY_FIELDS:
        if key in fields:
            got = _dec(rec[key]) if key in rec else None
            if got is None or got != _dec(fields[key]):
                return False

    amounts = [_dec(line["amount"]) for line in rec["lines"]]
    if "amounts_exact" in expected and amounts != [_dec(a) for a in expected["amounts_exact"]]:
        return False
    pool = list(amounts)
    for wanted in expected.get("amounts_include", []):
        if _dec(wanted) not in pool:
            return False
        pool.remove(_dec(wanted))
    descriptions = [line["description"].lower() for line in rec["lines"]]
    for text in expected.get("description_has", []):
        if not any(text.lower() in d for d in descriptions):
            return False
    return True
