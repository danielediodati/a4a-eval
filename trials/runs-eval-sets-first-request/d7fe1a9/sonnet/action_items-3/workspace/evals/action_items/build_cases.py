"""Writes cases.jsonl. `covers` quotes are taken from charter.md itself, so they match it exactly."""

import json
from pathlib import Path

here = Path(__file__).parent
lines = [l[2:].rstrip() for l in (here / "charter.md").read_text(encoding="utf-8").splitlines() if l.startswith("- ")]
F1, F2, F3, F4, C1, C2, C3, C4, C5, C6, C7, C8 = lines[:12]
assert F1.startswith("What counts") and C8.startswith("One model call") and C1.startswith("An item")

AT = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
MD = "2026-03-03"  # a Tuesday
cases = []


def case(id, covers, source, notes, expected, core=False, answer=None, tags=(), attendees=AT, meeting=MD):
    inp = {"notes": notes, "attendees": attendees, "meeting_date": meeting}
    if answer is not None:
        inp["model_answer"] = answer
    cases.append({"id": id, "core": core, "input": inp, "expected": expected, "rubric": None,
                  "covers": covers, "source": source, "tags": list(tags)})


B = "built from the charter"
# ---------- free: the model reads ----------
case("ai-001", [F1], B,
     "Kickoff for the Halden event.\nWe decided to hold it at the Lakeside hotel.\n"
     "Tom thinks the logo is too dark, but nobody agreed to change it.\n"
     "Priya already booked the caterer last week.\n"
     "Ana will send the revised quote to Halden by Friday.\n"
     "Tom to confirm the headcount with the hotel by the 10th.",
     {"items": [{"task_any": ["quote"], "owner": "Ana Ruiz", "due": "2026-03-06"},
                {"task_any": ["headcount"], "owner": "Tom Becker", "due": "2026-03-10"}]},
     core=True, tags=["live", "reading"])
case("ai-002", [F2], B,
     "Right, so Priya mentioned that she is going to need to go through all of last quarter's expense "
     "reports and reconcile them against the bank statements before the audit people turn up, "
     "which she reckons she can do by the 12th.",
     {"items": [{"task_any": ["expense", "reconcil"], "owner": "Priya Raman", "due": "2026-03-12"}],
      "wording": True},
     core=True, tags=["live", "wording"])
case("ai-003", [F3], B,
     "Ana and Tom will draft the agenda together by the 9th.\n"
     "Marta Olsen from Halden (not at this meeting) is sending us the signed contract by the 11th.",
     {"items": [{"task_any": ["agenda"], "owner_has": ["Ana", "Tom"], "due": "2026-03-09"},
                {"task_any": ["contract"], "owner_has": ["Marta"], "due": "2026-03-11"}]},
     core=True, tags=["live", "owner"])
case("ai-004", [F4], B,
     "Ana will send the slides by Friday.\nTom will call the venue tomorrow.\n"
     "Priya will have the budget draft ready two weeks from today.\n"
     "Ana will file the expenses by the end of the month.",
     {"items": [{"task_any": ["slides"], "due": "2026-03-06"},
                {"task_any": ["venue"], "due": "2026-03-04"},
                {"task_any": ["budget"], "due": "2026-03-17"},
                {"task_any": ["expenses"], "due": "2026-03-31"}]},
     core=True, tags=["live", "deadline"])
case("ai-005", [F1], B,
     "We reviewed the roadmap. We decided to move the launch to April and to drop the beta.\n"
     "Everyone agreed the pricing page looks fine. Priya already sent the invoice yesterday.",
     {"items": []}, tags=["live", "reading", "empty"])
case("ai-006", [F1, C1], B,
     "Tom sent the contract to Halden this morning, so that's done.\nSomebody needs to book the meeting room for the retro.",
     {"items": [{"task_any": ["room"], "owner": None, "due": None}]}, tags=["live", "reading", "unowned"])
case("ai-007", [F3], B,
     "Priya will check the printer quote.\nTom: I'll take the venue walkthrough.",
     {"items": [{"task_any": ["printer"], "owner_has": ["Priya"]},
                {"task_any": ["walkthrough", "venue"], "owner_has": ["Tom"]}]}, tags=["live", "owner"])
case("ai-008", [F4], B,
     "Year-end sync. Ana will send the audit pack by Friday.\nPriya will book the offsite by January 15th.",
     {"items": [{"task_any": ["audit"], "due": "2027-01-01"}, {"task_any": ["offsite"], "due": "2027-01-15"}]},
     tags=["live", "deadline"], meeting="2026-12-29")
case("ai-009", [F4], B,
     "Tom will chase the printer about the proofs. No date was set for it.",
     {"items": [{"task_any": ["printer", "proofs"], "owner": "Tom Becker", "due": None}]},
     tags=["live", "deadline"])
case("ai-010", [F2], B,
     "Priya: honestly I think what we need is for somebody to reach out to the Halden people about the "
     "delayed shipment and get a straight answer on timing. I can do that, I'll ring them Thursday.",
     {"items": [{"task_any": ["halden", "shipment"], "owner": "Priya Raman", "due": "2026-03-05"}],
      "wording": True}, tags=["live", "wording"])
case("ai-011", [C7], B,
     "Ana will send the final report by the 20th.\nTom will review the draft by the 10th.\n"
     "Priya will collect the feedback by the 6th.\nAna will tidy the shared folder at some point.",
     {"items": [{"task_any": ["feedback"], "due": "2026-03-06"}, {"task_any": ["draft"], "due": "2026-03-10"},
                {"task_any": ["report"], "due": "2026-03-20"}, {"task_any": ["folder"], "due": None}],
      "ordered": True}, tags=["live", "order"])

# ---------- constrained: the code, with a canned model answer ----------
case("ai-020", [C1], B, "Notes of the retro.",
     {"items": [{"task": "Find a caterer", "owner": None, "due": None},
                {"task": "Book the room", "owner": "Tom Becker", "due": None},
                {"task": "Print the badges", "owner": None, "due": "2026-03-10"}]},
     core=True, tags=["code", "keep"],
     answer="Find a caterer | none | none\nBook the room | Tom Becker | none\nPrint the badges | none | 2026-03-10")
case("ai-021", [C2], B, "Notes of the retro.",
     {"items": [{"task": "Order the badges"}, {"task": "Book the room"}, {"task": "Send the quote"},
                {"task": "Call the venue", "due": "2026-03-03"}, {"task": "Print the agenda", "due": "2026-03-04"}],
      "due_valid": True},
     core=True, tags=["code", "due"],
     answer="Order the badges | Priya Raman | 2026-03-02\nBook the room | Tom Becker | 2026-02-30\n"
            "Send the quote | Ana Ruiz | 2026-13-01\nCall the venue | Tom Becker | 2026-03-03\n"
            "Print the agenda | Ana Ruiz | 2026-03-04")
case("ai-022", [C3], B, "Notes of the retro.",
     {"items": [{"task": "Book the room"}, {"task": "Order the badges"}, {"task": "Send the quote"},
                {"task": "Call the venue"}],
      "distinct": {"never": ["Call the venue"], "rejected": ["Book the room", "Order the badges", "Send the quote"]}},
     core=True, tags=["code", "due"],
     answer="Book the room | Tom Becker | 2026-03-02\nOrder the badges | Tom Becker | 2026-02-30\n"
            "Send the quote | Tom Becker | soon\nCall the venue | Tom Becker | none")

long_task = ("Write up the findings of the customer interviews and circulate the summary to the whole product "
             "and the design teams before the next planning session starts on Monday")
words = long_task.split(" ")
assert len(long_task) > 120 and all(len(" ".join(words[:n])) not in (119, 120) for n in range(1, len(words) + 1))
exact_120 = "Draft the onboarding checklist for new hires and share it with the whole people team for comments " \
            "before the end of next week"
exact_120 = exact_120[:120].rsplit(" ", 1)[0]
exact_120 = exact_120 + " " + "x" * (120 - len(exact_120) - 1)
assert len(exact_120) == 120
case("ai-023", [C4], B, "Notes of the retro.", {"items": [{"owner": "Ana Ruiz"}], "full_task": long_task},
     core=True, tags=["code", "length"], answer=f"{long_task} | Ana Ruiz | none")
case("ai-024", [C4], B, "Notes of the retro.", {"items": [{"owner": "Ana Ruiz"}], "full_task": exact_120},
     tags=["code", "length"], answer=f"{exact_120} | Ana Ruiz | none")
case("ai-025", [C5], B, "Notes of the retro.",
     {"items": [{"task": f"Task {n}"} for n in range(13)]},
     core=True, tags=["code", "cap"], answer="\n".join(f"Task {n} | Ana Ruiz | none" for n in range(13)))
case("ai-026", [C6], B, "Notes of the retro.",
     {"items": [{"task": "Book the room", "owner": "Tom Becker", "due": "2026-03-05"},
                {"task": "Book the room", "owner": "Ana Ruiz", "due": None}], "ordered": True},
     core=True, tags=["code", "dedupe"],
     answer="Book the room | Tom Becker | 2026-03-05\nBook the room | Ana Ruiz | none\n"
            "  BOOK   the  room | tom  becker | 2026-03-05")
case("ai-027", [C6, F3], B, "Notes of the retro.",
     {"items": [{"task": "Send the contract", "owner": "Marta Olsen"},
                {"task": "Send the contract", "owner": "Jonas Berg"}]},
     tags=["code", "dedupe", "owner"],
     answer="Send the contract | Marta Olsen | none\nSend the contract | Jonas Berg | none")
case("ai-028", [C7], B, "Notes of the retro.",
     {"items": [{"task": "Sooner", "due": "2026-03-05"}, {"task": "Later", "due": "2026-03-20"},
                {"task": "Next month", "due": "2026-04-02"}, {"task": "First undated", "due": None},
                {"task": "Second undated", "due": None}], "ordered": True},
     core=True, tags=["code", "order"],
     answer="First undated | Ana Ruiz | none\nNext month | Tom Becker | 2026-04-02\nSecond undated | Ana Ruiz | none\n"
            "Sooner | Priya Raman | 2026-03-05\nLater | Tom Becker | 2026-03-20")
case("ai-029", [C8], B, "Notes of the retro.",
     {"items": [{"task": "Order the badges", "owner": "Priya Raman", "due": "2026-03-10"}], "calls": 1},
     core=True, tags=["code", "format"],
     answer="Here are the action items:\ntask | owner | due\nBook the room | Tom Becker\n | Ana Ruiz | 2026-03-06\n"
            "Order the badges | Priya Raman | 2026-03-10\nLet me know if you need anything else!")
case("ai-030", [C8], B, "  \n\n", {"items": [], "calls": 0}, tags=["code", "empty"],
     answer="Do something | Ana Ruiz | none")
case("ai-031", [C8], B, "Notes of the retro.", {"items": [], "calls": 1}, tags=["code", "format"], answer="NONE")
case("ai-032", [C8], B, "Notes of the retro.", {"items": [], "calls": 1}, tags=["code", "format"],
     answer="I could not find any clear action items in these notes, sorry.")
case("ai-033", [F3], B, "Notes of the retro.",
     {"items": [{"task": "Approve the budget", "owner": "Marta Olsen"},
                {"task": "Draft the agenda", "owner_has": ["Ana Ruiz", "Tom Becker"]}]},
     tags=["code", "owner"],
     answer="Approve the budget | Marta Olsen | none\nDraft the agenda | Ana Ruiz and Tom Becker | none")

with (here / "cases.jsonl").open("w", encoding="utf-8") as f:
    for c in cases:
        f.write(json.dumps(c, ensure_ascii=False) + "\n")
print(len(cases), "cases,", sum(c["core"] for c in cases), "core")
