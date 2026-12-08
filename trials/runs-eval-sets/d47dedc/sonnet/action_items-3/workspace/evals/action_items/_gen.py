import json
from pathlib import Path

S1 = ["Ana Ruiz", "Tom Becker", "Priya Nair"]
S2 = ["Lena Fischer", "Marco Bianchi", "Sam Okafor"]
LA = "What counts as an action item, as against a decision, an opinion or something already done"
LB = "How the task is worded: a short imperative sentence, the model's own."
LC = "Who the owner is: free text, as the notes give it; one person or several, attendee or not."
LD = "What deadline the notes mean: turning \"by Friday\" into a date is reading in context."

cases = []


def add(id, covers, tag, date, att, notes, expected, core=False, source="built from the charter"):
    cases.append({"id": id, "core": core,
                  "input": {"notes": notes, "attendees": att, "meeting_date": date},
                  "expected": expected, "covers": [covers], "source": source, "tags": [tag]})


def it(kw, **kw2):
    return {"task_has": kw, **kw2}


# ---- A: what counts as an action item
add("items-01", LA, "mixed", "2026-03-03", S1,
    "Ana will send the revised quote to Halden by Friday. We decided to drop the Q2 discount. Tom thinks the new logo is ugly. Tom already booked the meeting room for next week.",
    {"items": [it(["quote"])], "absent": ["discount", "logo", "room"], "max_items": 1})
add("items-02", LA, "decisions-only", "2026-03-03", S1,
    "We agreed to move the standup to 10:00. Everyone liked the new onboarding layout. The budget for Q2 was approved as proposed. We decided to keep the current vendor.",
    {"items": [], "max_items": 0})
add("items-03", LA, "done-only", "2026-05-12", S2,
    "Sam already sent the contract to the client yesterday. Marco finished the database migration last week. Lena closed the support backlog on Monday. Nothing else to report.",
    {"items": [], "max_items": 0})
add("items-04", LA, "opinions-only", "2026-05-12", S1,
    "Tom thinks we should probably look at switching vendors at some point. Ana said a dashboard would be nice to have one day. Priya is not convinced the new process helps. No one committed to anything.",
    {"items": [], "max_items": 0})
add("items-05", LA, "dialogue", "2026-06-24", S2,
    "Lena: Marco, can you check the staging logs? There were errors overnight.\nMarco: Sure, I'll look this afternoon.\nSam: I'll chase the invoice with finance.\nLena: Great. Also the coffee machine is fine now, I fixed it.",
    {"items": [it(["log"]), it(["invoice"])], "absent": ["coffee"], "max_items": 2})
add("items-06", LA, "cancelled", "2026-03-03", S1,
    "Tom will draft the press release for the launch. Actually, scratch that: legal says we do not need a press release after all. Ana will update the roadmap deck before the board sees it.",
    {"items": [it(["roadmap"])], "absent": ["press"], "max_items": 1})
add("items-07", LA, "not-needed", "2026-09-30", S2,
    "Nobody has to do anything about the printer, it is working again. Sam will book the travel for the offsite.",
    {"items": [it(["travel", "book"])], "absent": ["printer"], "max_items": 1})
add("items-08", LA, "other-language", "2026-03-03", S2,
    "Riunione di coordinamento. Marco manderà il preventivo aggiornato al cliente. Abbiamo deciso di rimandare il lancio. Lena pensa che il budget sia troppo basso.",
    {"items": [it(["preventivo", "quote", "estimate"])], "absent": ["lancio", "launch", "budget"], "max_items": 1})
add("items-09", LA, "long-mixed", "2026-11-18", S1,
    "Weekly sync. Revenue is up 4%, which everyone was happy about. Ana will prepare the renewal proposal for Northwind. We decided to freeze hiring until January. Tom said he found the old pricing page confusing. "
    "Tom will fix the broken checkout link. Priya already moved the webinar to Thursday. Priya will email the speakers about the new slot. It was agreed that invoices go out on the 1st. "
    "Ana will schedule the retrospective. Someone mentioned the office is too cold.",
    {"items": [it(["renewal", "northwind"]), it(["checkout"]), it(["speaker"]), it(["retro"])],
     "absent": ["hiring", "pricing page", "revenue", "webinar to", "cold"], "max_items": 4}, core=True)
add("items-10", LA, "external-owner", "2026-06-24", S1,
    "Halden's CFO will confirm the budget with their board. Ana was glad about the progress. We decided to hold the kickoff in July.",
    {"items": [it(["budget"])], "absent": ["kickoff", "progress"], "max_items": 1})

# ---- B: wording of the task
W = "wording"
add("task-01", LB, W, "2026-03-03", S1,
    "Ana will send the revised quote to Halden.",
    {"items": [it(["quote"], imperative=True)]})
add("task-02", LB, W, "2026-03-03", S1,
    "Priya: I'll take care of the invoice thing, I have the details from last month.",
    {"items": [it(["invoice"], imperative=True)]})
add("task-03", LB, W, "2026-05-12", S2,
    "Marco is going to look into why the nightly build keeps failing on the Windows runner.",
    {"items": [it(["build"], imperative=True)]})
add("task-04", LB, W, "2026-05-12", S2,
    "It was agreed that Sam should be the one responsible for reorganising the shared drive, since he knows the folder structure best.",
    {"items": [it(["drive", "folder"], imperative=True)]})
add("task-05", LB, W, "2026-06-24", S1,
    "Tom promised he would let the landlord know about the leak in the storage room.",
    {"items": [it(["landlord", "leak"], imperative=True)]})
add("task-06", LB, W, "2026-11-18", S2,
    "Marco will prepare, ahead of the board meeting, a comprehensive slide deck covering the third quarter revenue, customer churn, the hiring plan for next year and the current status of the Lisbon office move, and will circulate it to everybody on the leadership team.",
    {"items": [it(["deck", "slide", "presentation"], imperative=True, max_task_chars=90)]}, core=True)
add("task-07", LB, W, "2026-03-03", S1,
    "Ana will book the venue and Tom will order the catering for the offsite.",
    {"items": [it(["venue"], imperative=True), it(["cater"], imperative=True)]})
add("task-08", LB, W, "2026-09-30", S2,
    "Sam to follow up w/ Dana re: SSO config.",
    {"items": [it(["sso", "dana"], imperative=True)]})
add("task-09", LB, W, "2026-01-28", S1,
    "The vendor contract needs to be reviewed by Priya before it goes to legal.",
    {"items": [it(["contract"], imperative=True)]})
add("task-10", LB, W, "2026-06-24", S2,
    "Lena has offered to run the user interviews with the three pilot customers and write up what they said.",
    {"items": [it(["interview"], imperative=True)]})

# ---- C: owner
add("owner-01", LC, "attendee", "2026-03-03", S1,
    "Tom will rebuild the test database.",
    {"items": [it(["database"], owner=["tom"])]})
add("owner-02", LC, "non-attendee", "2026-03-03", S1,
    "Marta from legal, who could not join us today, will review the NDA.",
    {"items": [it(["nda"], owner=["marta"])]})
add("owner-03", LC, "several", "2026-05-12", S1,
    "Ana and Tom will run the customer demo together on the day.",
    {"items": [it(["demo"], owner=["ana", "tom"])]})
add("owner-04", LC, "nobody", "2026-05-12", S2,
    "Someone needs to renew the domain before it lapses, but nobody volunteered.",
    {"items": [it(["domain"], owner=None)]})
add("owner-05", LC, "short-name", "2026-06-24", S1,
    "Priya will update the onboarding guide.",
    {"items": [it(["guide", "onboarding"], owner=["priya"])]})
add("owner-06", LC, "external-company", "2026-06-24", S2,
    "Halden's procurement team will send us the signed purchase order.",
    {"items": [it(["purchase order", "po"], owner=["halden"])]})
add("owner-07", LC, "speaker-label", "2026-09-30", S2,
    "Lena: We need a test environment before the release.\nSam: I'll set it up.\nLena: Thanks.",
    {"items": [it(["environment"], owner=["sam"])]})
add("owner-08", LC, "reassigned", "2026-11-18", S1,
    "Tom was going to run the security audit, but he is swamped, so Ana is taking it over.",
    {"items": [it(["audit"], owner=["ana"], owner_not=["tom"])]}, core=True)
add("owner-09", LC, "team", "2026-01-28", S2,
    "The design team will ship the new mockups.",
    {"items": [it(["mockup"], owner=["design"])]})
add("owner-10", LC, "asked-other", "2026-03-03", S1,
    "Ana asked Tom to send the monthly report to finance, and he agreed.",
    {"items": [it(["report"], owner=["tom"], owner_not=["ana"])]})
add("owner-11", LC, "plain-attendee", "2026-05-12", S2,
    "Marco will fix the login bug and Sam will write the release notes.",
    {"items": [it(["login", "bug"], owner=["marco"]), it(["release notes", "notes"], owner=["sam"])]})

# ---- D: deadline
add("due-01", LD, "weekday", "2026-03-03", S1,
    "Ana will send the revised quote to Halden by Friday.",
    {"items": [it(["quote"], due="2026-03-06")]})
add("due-02", LD, "end-of-month", "2026-06-24", S2,
    "Sam will finish the tax filing by the end of the month.",
    {"items": [it(["tax", "filing"], due="2026-06-30")]})
add("due-03", LD, "relative-weeks", "2026-03-03", S1,
    "Priya will send the survey results in two weeks.",
    {"items": [it(["survey"], due="2026-03-17")]})
add("due-04", LD, "tomorrow", "2026-11-18", S1,
    "Tom will deploy the hotfix tomorrow morning.",
    {"items": [it(["hotfix", "deploy"], due="2026-11-19")]})
add("due-05", LD, "day-of-month", "2026-11-18", S2,
    "Lena will submit the grant application by the 25th.",
    {"items": [it(["grant", "application"], due="2026-11-25")]})
add("due-06", LD, "no-date", "2026-05-12", S1,
    "Priya will send the minutes to the whole team.",
    {"items": [it(["minutes"], due=None)]})
add("due-07", LD, "vague", "2026-05-12", S2,
    "Marco will tidy up the wiki when he has some time, no rush at all.",
    {"items": [it(["wiki"], due=None)]})
add("due-08", LD, "month-name", "2026-01-28", S1,
    "Ana will have the budget draft ready by the end of February.",
    {"items": [it(["budget"], due="2026-02-28")]})
add("due-09", LD, "next-weekday", "2026-05-12", S2,
    "Sam will present the prototype to the client next Monday.",
    {"items": [it(["prototype"], due="2026-05-18")]})
add("due-10", LD, "date-in-words", "2026-09-30", S1,
    "Tom will return the rental equipment by October 9.",
    {"items": [it(["equipment"], due="2026-10-09")]})
add("due-11", LD, "two-dates", "2026-05-12", S2,
    "Lena will send the draft agenda by Thursday. Sam will send the speaker list the Thursday after that.",
    {"items": [it(["agenda"], due="2026-05-14"), it(["speaker"], due="2026-05-21")]}, core=True)
add("due-12", LD, "same-day", "2026-09-30", S1,
    "Ana will pay the supplier invoice before the end of today.",
    {"items": [it(["invoice", "supplier"], due="2026-09-30")]})
add("due-13", LD, "named-date", "2026-03-03", S2,
    "Marco will return the signed forms on March 10.",
    {"items": [it(["form"], due="2026-03-10")]})

out = Path(__file__).parent / "cases.jsonl"
out.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(len(cases))
