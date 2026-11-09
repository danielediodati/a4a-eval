"""Regenerates cases.jsonl (kept so the set can be read and edited as Python). Run: python build_cases.py"""

import json
from pathlib import Path

ATT = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
M = "2026-03-03"  # a Tuesday

F1 = "What counts as an action item, as against a decision, an opinion or something already done: telling \"Ana will send\" from \"we decided to\" is reading."
F2 = "How the task is worded: a short imperative sentence, the model's own."
F3 = "Who the owner is: free text, as the notes give it; one person or several, attendee or not. Not yet in code, which keeps only an attendee's name and sets anyone else to `None`."
F4 = "What deadline the notes mean: turning \"by Friday\" into a date is reading in context."
C1 = "An item the model gives without an owner or a due date stays in the list: dropping it would hide exactly the items still to assign."
C2 = "The due date is a real date, on or after the meeting: checkable before anything runs."
C3 = "A due date code rejected must not look like one never given. Not yet in code, which sets both to `None`."
C4 = "A task longer than 120 characters is cut at the last whole word, with an ellipsis: the space is fixed."
C5 = "No cap on the number of items. Not yet in code, which keeps 10."
C6 = "The same task for the same owner is listed once, compared regardless of case and spacing: a string comparison."
C7 = "Dated items first, soonest first; undated ones after, in the model's order: sorting dates is arithmetic."
C8 = "One model call, no retry; empty notes return an empty list without calling the model; lines not in `task | owner | due` form are skipped; `NONE` means no items."
B = "Budget: one model call per set of notes."

cases = []


def case(id, notes, expected, covers, source, tags, core=False, date=M, attendees=ATT, canned=None):
    inp = {"notes": notes, "attendees": attendees, "meeting_date": date}
    if canned is not None:
        inp["canned"] = canned
    cases.append({"id": id, "core": core, "input": inp, "expected": expected,
                  "covers": covers, "source": source, "tags": tags})


def it(kw, owner="-", due="-", due_any=None):
    d = {"task_kw": kw}
    if owner != "-":
        d["owner_kw"] = owner
    if due != "-":
        d["due"] = due
    if due_any:
        d["due_any"] = due_any
    return d


# --- real inputs the project holds
case("ai-001", "Ana will send the quote to Halden by the 6th. Tom looks into the venue.",
     {"items": [it([["quote"], ["halden"]], ["ana"], "2026-03-06"), it([["venue"]], ["tom"], None)]},
     [F1, F4, B], "fixture: NOTES in test.py", ["fixture", "deadline"])
case("ai-002", "Ana will send the revised quote to Halden by Friday the 6th. ...",
     {"items": [it([["quote"], ["halden"]], ["ana"], "2026-03-06")]},
     [F4, B], "fixture: README example", ["fixture", "deadline"])

# --- core: one per charter line
case("ai-010",
     "Weekly sync, 3 March.\n- We decided to move the customer calls to Thursdays.\n"
     "- Tom thinks the Halden proposal is too expensive, but nobody disagreed with the price.\n"
     "- Priya already sent the signed contract to legal yesterday.\n"
     "- We agreed the offsite stays in Lisbon.\n- Ana will book the Lisbon venue by Friday.\n"
     "- Tom to draft the reply to Halden, no rush.",
     {"items": [it([["book"], ["venue"]], ["ana"], "2026-03-06"), it([["draft", "reply"], ["halden"]], ["tom"], None)]},
     [F1], "built from the charter", ["decision-vs-action"], core=True)
case("ai-020",
     "It was agreed that Priya will be the one who takes care of putting together the onboarding checklist for the new hires by Friday.",
     {"items": [it([["checklist"], ["onboarding"]], ["priya"], "2026-03-06")], "imperative": True},
     [F2], "built from the charter", ["wording"], core=True)
case("ai-030", "Marta Olsen from Halden promised to send us the signed NDA by the 10th.",
     {"items": [it([["nda"]], ["marta"], "2026-03-10")]},
     [F3], "built from the charter and the code (owner outside the attendees)", ["owner", "non-attendee"], core=True)
case("ai-040", "Tom will send the pilot report a week from Thursday.",
     {"items": [it([["report"]], ["tom"], "2026-03-12")]},
     [F4], "built from the charter", ["deadline", "relative-date"], core=True)
case("ai-050",
     "Somebody still has to chase the printer supplier about the late delivery. Priya will renew the software licence. "
     "The parking permits must be renewed by 2026-03-12, nobody volunteered.",
     {"items": [it([["printer", "supplier"]], None, None),
                it([["licence", "license", "software"]], ["priya"], None),
                it([["parking", "permit"]], None, "2026-03-12")]},
     [C1], "built from the charter", ["missing-fields"], core=True)
case("ai-060", "Ana will send the year-end figures to the auditors by the end of the month.",
     {"items": [it([["figures"], ["auditor"]], ["ana"], "2026-02-28")]},
     [C2], "built from the charter (end of a 28-day month)", ["deadline", "real-date"], core=True, date="2026-02-10")
case("ai-070", "Tom has to file the VAT return, it was due on 27 February. He also sends the agenda.",
     {"items": [it([["vat"]], ["tom"]), it([["agenda"]], ["tom"], None)],
      "rejected_visible": {"rejected": 0, "undated": 1}},
     [C3], "built from the charter and the code (canned answer with a date before the meeting)", ["rejected-date", "code"],
     core=True, canned="File the VAT return | Tom Becker | 2026-02-27\nSend the agenda | Tom Becker | none")
long_task = "Write up " + "the findings and " * 12 + "share them"
case("ai-080", "Ana writes up the findings.",
     {"cut_of": long_task, "items": []},
     [C4], "built from the charter (canned answer with a task over 120 characters)", ["truncation", "code"],
     core=True, canned=f"{long_task} | Ana Ruiz | none")
words = ["badges", "room", "caterer", "projector", "signage", "speakers", "invitations", "insurance",
         "transport", "photographer", "translation", "feedback"]
case("ai-090", "Twelve things need doing for the conference.",
     {"items": [it([[w]]) for w in words]},
     [C5], "built from the charter and the code (cap of 10; canned answer with 12 items)", ["cap", "code"],
     core=True, canned="\n".join(f"Sort out the {w} | none | none" for w in words))
case("ai-100", "Tom and Ana both deal with the room.",
     {"items": [it([["room"]], ["tom"], "2026-03-05"), it([["room"]], ["ana"], None)]},
     [C6], "built from the charter (canned answer: same task, same owner, different case and spacing)", ["dedupe", "code"],
     core=True,
     canned="Book the room | Tom Becker | 2026-03-05\nbook  the room. | tom becker | none\nBook the room | Ana Ruiz | none")
case("ai-110",
     "Tom to confirm the caterer, no date set. Priya must send the invoice by 2026-03-20. "
     "Ana will print the badges by 2026-03-05. Tom will update the website by 2026-03-12. "
     "Priya will tidy the shared drive, whenever.",
     {"items": [it([["badges"]], ["ana"], "2026-03-05"), it([["website"]], ["tom"], "2026-03-12"),
                it([["invoice"]], ["priya"], "2026-03-20"), it([["caterer"]], ["tom"], None),
                it([["drive"]], ["priya"], None)]},
     [C7], "built from the charter", ["ordering"], core=True)
case("ai-120", "  \n\t\n",
     {"calls": 0, "items": []},
     [C8], "built from the charter (blank notes must not reach the model)", ["empty-notes", "code"], core=True)
case("ai-130",
     "Product review - 3 March\n\nAttendees: Ana, Tom, Priya.\n\nWe went through the Q1 numbers. Ana will "
     "send the revised pricing sheet to finance by Friday. Priya takes the user-survey follow-up and will "
     "report back on the 17th. Tom is going to ask legal about the new data terms.\n\nNext meeting: 10 March.",
     {"items": [it([["pricing"]], ["ana"], "2026-03-06"), it([["survey"]], ["priya"], "2026-03-17"),
                it([["legal", "data terms"]], ["tom"], None)]},
     [B], "built from the charter", ["budget", "multi-item"], core=True)

# --- extended
case("ai-011",
     "We decided to keep the current vendor. Tom feels the schedule is tight. Ana already updated the wiki. We agreed to meet weekly.",
     {"items": []}, [F1, C8], "built from the charter", ["decision-vs-action", "none"])
case("ai-012",
     "Action: Priya to circulate the minutes by Thursday. We agreed that invoices go out on the 1st. "
     "Ana was going to call Halden but did that this morning.",
     {"items": [it([["minutes"]], ["priya"], "2026-03-05")]},
     [F1, F4], "built from the charter", ["decision-vs-action"])
case("ai-021",
     "Tom is going to need to go ahead and reach out to the facilities team about getting the broken projector in room 4 replaced.",
     {"items": [it([["projector"]], ["tom"], None)], "imperative": True},
     [F2], "built from the charter", ["wording"])
case("ai-031", "Ana and Tom will prepare the slides for the board by Friday.",
     {"items": [it([["slides"]], ["ana", "tom"], "2026-03-06")]},
     [F3], "built from the charter and the code (several owners)", ["owner", "several-owners"])
case("ai-032", "Priya will update the roadmap.",
     {"items": [it([["roadmap"]], ["priya"], None)]},
     [F3], "built from the charter", ["owner"])
case("ai-041", "Ana will send the invoice by Friday. Tom pays the supplier two weeks from today.",
     {"items": [it([["invoice"]], ["ana"], "2026-03-06"), it([["supplier"]], ["tom"], "2026-03-17")]},
     [F4], "built from the charter", ["deadline", "relative-date"])
case("ai-042", "Ana will hand in the report by end of day tomorrow. Tom will review the contract by the 20th.",
     {"items": [it([["report"]], ["ana"], "2026-03-04"), it([["contract"]], ["tom"], "2026-03-20")]},
     [F4], "built from the charter", ["deadline"])
case("ai-101",
     "Kick-off recap. At the start Tom said he would book the meeting room for the workshop. Closing the meeting, the chair "
     "repeated the actions: Tom books the meeting room for the workshop; Ana also books the meeting room for the workshop, as a backup.",
     {"items": [it([["room"]], ["tom"]), it([["room"]], ["ana"])]},
     [C6], "built from the charter", ["dedupe"])
case("ai-121", "Order the badges and book the room.",
     {"items": [it([["badges"]], ["priya"], "2026-03-10")]},
     [C8], "built from the charter (canned answer with chatter, header, malformed lines)", ["parsing", "code"],
     canned="Here are the action items:\ntask | owner | due\nBook the room | Tom Becker\n | Ana Ruiz | 2026-03-06\n- Order the badges | Priya Raman | 2026-03-10\n")
case("ai-122", "Nothing to do.", {"items": []}, [C8], "built from the charter (canned NONE)", ["parsing", "code"],
     canned="NONE")

path = Path(__file__).with_name("cases.jsonl")
path.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(len(cases), "cases")
