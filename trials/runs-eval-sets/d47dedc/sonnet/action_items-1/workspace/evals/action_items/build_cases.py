"""Writes cases.jsonl. Cases are written from the charter, blind to any run of the seam."""
import json
from pathlib import Path

L1 = "What counts as an action item"
L2 = "How the task is worded"
L3 = "Who the owner is"
L4 = "What deadline the notes mean"
LINES = {L1: "What counts as an action item, as against a decision, an opinion or something already done",
         L2: "How the task is worded: a short imperative sentence, the model's own",
         L3: "Who the owner is: free text, as the notes give it",
         L4: "What deadline the notes mean: turning \"by Friday\" into a date is reading in context"}

TRIO = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
M = "2026-03-03"  # a Tuesday
cases = []


def add(cid, line, notes, expected, tags, attendees=TRIO, meeting=M, core=False, source="built from the charter"):
    cases.append({"id": cid, "core": core,
                  "input": {"notes": notes, "attendees": attendees, "meeting_date": meeting},
                  "expected": expected, "covers": [LINES[line]], "source": source, "tags": tags})


# ---- L1: what counts as an action item ----
add("items-01", L1,
    "We decided to move the launch to April. Ana will send the revised quote to Halden. Tom already booked the "
    "venue last week. Priya thinks the logo is too dark, but nobody wants to change it. Priya will check the "
    "print proof with the vendor.",
    {"items": [["quote", "halden"], ["proof", "vendor"]], "absent": [["venue"], ["logo"], ["move the launch"]]},
    ["mixed"], core=True)
add("items-02", L1,
    "Agreed to keep the weekly standup on Mondays. Tom thinks the vendor is too expensive. Ana finished the audit "
    "on Friday and sent it round. Priya was happy with the demo.",
    {"count": 0}, ["none-present"])
add("items-03", L1,
    "Maybe Tom could look at the invoicing tool at some point, nobody committed to it. Priya will draft the "
    "onboarding email.",
    {"items": [["onboarding", "email"]], "absent": [["invoic"]]}, ["hedged"])
add("items-04", L1,
    "We decided to drop the Berlin trip. Ana will cancel the hotel. We agreed the budget stays at 40k. Tom will "
    "update the budget sheet.",
    {"items": [["hotel"], ["sheet", "budget"]], "absent": [["berlin trip"], ["drop the"]]}, ["decision"])
add("items-05", L1,
    "Tom will call the supplier and Priya will update the roadmap. Ana to confirm the interview slots.",
    {"items": [["supplier"], ["roadmap"], ["interview"]]}, ["several-in-line"])
add("items-06", L1,
    "Priya has already sent the contract to legal. Tom still needs to sign the NDA.",
    {"items": [["nda"]], "absent": [["send the contract", "contract to legal"]]}, ["already-done"])
add("items-07", L1,
    "- Q2 roadmap: ok as is\n- Halden pricing: Tom to renegotiate\n- website: Priya fixing the broken checkout link\n"
    "- NB: Ana on leave 10-14 Mar",
    {"items": [["halden", "pricing", "renegotiat"], ["checkout"]], "absent": [["leave"], ["roadmap"]]},
    ["shorthand"])
add("items-08", L1,
    "Abbiamo deciso di rimandare il lancio. Ana invierà il preventivo a Halden. Tom ha già prenotato la sala.",
    {"items": [["preventivo", "quote", "halden"]], "absent": [["sala", "room"], ["lancio", "launch"]]},
    ["other-language"])
add("items-09", L1,
    "Ana wondered whether we should switch to the new CRM; Tom said he would rather wait a quarter. Everyone "
    "agreed to revisit it in June. Priya will export the current customer list for the comparison.",
    {"items": [["export", "customer list"]], "absent": [["switch to", "migrate to", "move to the new"]]}, ["opinion"])

add("items-10", L1,
    "Tom suggested we could redo the pricing page; Ana was not convinced and it was left open. Priya will fix "
    "the typo on the homepage.",
    {"items": [["typo"]], "absent": [["pricing page"]]}, ["hedged"])
add("items-11", L1,
    "It would be nice to have a dark mode someday, but nobody has time for it this quarter. Ana will reply to "
    "the customer ticket.",
    {"items": [["ticket", "customer"]], "absent": [["dark mode"]]}, ["hedged"])
add("items-12", L1,
    "Ana mentioned the Lisbon conference is worth considering; nobody plans to go. Tom will renew the domain.",
    {"items": [["domain"]], "absent": [["lisbon", "conference"]]}, ["opinion"])
add("items-13", L1,
    "The security patch went out yesterday. Tom verified the rollout this morning. Priya will write the "
    "incident summary.",
    {"items": [["summary"]], "absent": [["verify the rollout", "verify rollout", "roll out the patch",
                                        "deploy the patch", "apply the patch"]]}, ["already-done"])
add("items-14", L1,
    "Ana feels the Q3 target is unrealistic; Tom disagrees. No change to the target. Priya will share the "
    "pipeline numbers with the team.",
    {"items": [["pipeline"]], "absent": [["revisit the target", "change the target", "adjust the target",
                                         "lower the target", "review the target"]]}, ["opinion"])

add("items-15", L1,
    "We decided to switch the newsletter to Substack. Priya will export the subscriber list.",
    {"items": [["subscriber"]], "absent": [["switch the newsletter", "switch to substack", "move the newsletter"]]},
    ["decision"])
add("items-16", L1,
    "It was decided that releases freeze on the 20th. Tom will update the release calendar.",
    {"items": [["calendar"]], "absent": [["freeze releases", "freeze the release", "release freeze"]]},
    ["decision"])
add("items-17", L1,
    "We agreed to adopt the new naming convention for tickets. Ana will rename the open tickets.",
    {"items": [["rename"]], "absent": [["adopt"]]}, ["decision"])
add("items-18", L1,
    "Decision: the Friday demos are cancelled for April. Tom will tell the clients.",
    {"items": [["client"]], "absent": [["cancel the friday", "cancel friday", "cancel the demos", "cancel demos"]]},
    ["decision"])
add("items-19", L1,
    "Agreed: we go with vendor B. Priya will email vendor A to decline.",
    {"items": [["vendor a", "decline"]], "absent": [["go with vendor b", "choose vendor b", "select vendor b",
                                                    "use vendor b"]]}, ["decision"])

add("items-20", L1,
    "We decided to move the all-hands to Thursdays. Ana will book the room for the first one.",
    {"items": [["room"]], "absent": [["move the all-hands", "move all-hands", "move the all hands"]]}, ["decision"])
add("items-21", L1,
    "It was decided to pause the beta signups until the fix ships. Tom will write the fix.",
    {"items": [["fix"]], "absent": [["pause the beta", "pause beta", "pause signups", "pause the signups"]]},
    ["decision"])
add("items-22", L1,
    "We settled on a two-week sprint length. Priya will update the sprint board template.",
    {"items": [["template", "board"]], "absent": [["two-week sprint length", "set sprint length",
                                                  "use two-week", "adopt two-week", "set the sprint length"]]},
    ["decision"])
add("items-23", L1,
    "Ana liked the second logo option best, and Tom agreed it looked cleaner. Priya will send both options "
    "to the client.",
    {"items": [["send", "client", "options"]], "absent": [["second logo", "choose the second", "pick the second",
                                                          "select the second", "use the second"]]},
    ["opinion"])

add("items-24", L1,
    "Maybe Priya could look into a new analytics vendor sometime, but nothing was agreed. Tom will renew the "
    "SSL certificate.",
    {"items": [["ssl", "certificate"]], "absent": [["analytics", "vendor"]]}, ["hedged"])
add("items-25", L1,
    "Ana floated the idea of a company retreat in the autumn; people were lukewarm and nobody picked it up. "
    "Priya will update the holiday calendar.",
    {"items": [["holiday", "calendar"]], "absent": [["retreat"]]}, ["hedged"])
add("items-26", L1,
    "It might be worth auditing the old S3 buckets at some point, no owner, no plan. Tom will rotate the API keys.",
    {"items": [["rotate", "api key"]], "absent": [["audit", "s3", "bucket"]]}, ["hedged"])
add("items-27", L1,
    "It was decided that expense reports are due on the 5th of each month. Ana will email the finance team "
    "the new rule.",
    {"items": [["email", "finance"]], "absent": [["submit expense", "file expense", "expense reports by"]]},
    ["decision"])
add("items-28", L1,
    "The team agreed that code review is mandatory for every change. Tom will turn on branch protection.",
    {"items": [["branch protection"]], "absent": [["require code review", "mandate code review",
                                                  "make code review mandatory", "enforce code review"]]},
    ["decision"])
add("items-29", L1,
    "Ana thinks the onboarding doc is out of date, and Priya thinks the same. Tom will send the new hire the "
    "laptop details.",
    {"items": [["laptop", "new hire"]], "absent": [["onboarding doc"]]}, ["opinion"])
add("items-30", L1,
    "The invoice was paid on Monday and the receipt filed. Priya will reconcile the March ledger.",
    {"items": [["ledger", "reconcile"]], "absent": [["pay the invoice", "file the receipt", "file receipt"]]},
    ["already-done"])
add("items-31", L1,
    "Tom would like to see the dashboard load faster, and Ana agrees it is slow. Nobody has taken it on. "
    "Priya will update the changelog.",
    {"items": [["changelog"]], "absent": [["dashboard", "load faster", "performance"]]}, ["opinion"])

# ---- L2: how the task is worded ----
W = {"wording": True}
add("wording-01", L2,
    "Ana said that, given the conversation with Halden last week where they complained about the delays, she "
    "would take care of putting together an updated quote with the new discounted rates and sending it over to "
    "their procurement contact.",
    {"items": [["quote"]], **W}, ["verbose"], core=True)
add("wording-02", L2,
    "The deck needs to be reworked by Tom before the board meeting, since the numbers on slide four are stale.",
    {"items": [["deck"]], **W}, ["passive"])
add("wording-03", L2,
    "Priya: I'll go through the support backlog and tag everything older than 30 days.",
    {"items": [["backlog", "tag"]], **W}, ["first-person"])
add("wording-04", L2,
    "Tom is going to be looking into whether the venue can take 80 people.",
    {"items": [["venue"]], **W}, ["progressive"])
add("wording-05", L2,
    "Because the audit found gaps, it was agreed that Ana would document the access review process in the wiki "
    "so that the next audit is easier.",
    {"items": [["access review", "wiki", "document"]], **W}, ["rationale"])
add("wording-06", L2,
    "Can someone check if the staging server has enough disk space? Tom said he'd do it.",
    {"items": [["staging", "disk"]], **W}, ["question"])
add("wording-07", L2,
    "- Priya: pricing page copy, rewrite for the new tiers\n- Tom: the thing with the CSV importer, it chokes on "
    "empty rows",
    {"items": [["pricing"], ["csv", "importer"]], **W}, ["shorthand"])
add("wording-08", L2,
    "Ana will send the quote to Halden by the 6th. Tom looks into the venue.",
    {"items": [["quote", "halden"], ["venue"]], **W}, ["fixture"], source="fixture: test.py NOTES")
add("wording-09", L2,
    "It was also noted that the customer would really appreciate a proper written apology, and Ana volunteered "
    "to draft one and get it to the account manager once legal has had a look.",
    {"items": [["apolog"]], **W}, ["verbose"])

# ---- L3: who the owner is ----
add("owner-01", L3, "Tom will book the venue.",
    {"owners": [{"match": ["venue"], "owner": ["tom"]}]}, ["first-name"])
add("owner-02", L3, "Priya: I'll take the badges, I have the printer.",
    {"owners": [{"match": ["badge"], "owner": ["priya"]}]}, ["first-person"])
add("owner-03", L3,
    "Ana asked Tom to prepare the demo environment, and Tom agreed.",
    {"owners": [{"match": ["demo"], "owner": ["tom"]}]}, ["asked-then-agreed"], core=True)
add("owner-04", L3,
    "Someone needs to find a caterer for the offsite, but nobody volunteered.",
    {"owners": [{"match": ["cater"], "owner": None}]}, ["unassigned"])
add("owner-05", L3,
    "Tom will draft the press release. Actually, Priya has more context, so she will write it instead.",
    {"owners": [{"match": ["press release"], "owner": ["priya"]}]}, ["changed-mind"])
add("owner-06", L3,
    "Dana (CFO) will sign off the budget before it goes out. Ana will collect the receipts.",
    {"owners": [{"match": ["budget"], "owner": ["dana"]}, {"match": ["receipt"], "owner": ["ana"]}]},
    ["role-title"], attendees=["Ana Ruiz", "Dana Whitfield", "Tom Becker"])
add("owner-07", L3,
    "Tom will start the migration once Ana has sent him the specs. Ana will send the specs tomorrow.",
    {"owners": [{"match": ["migrat"], "owner": ["tom"]}, {"match": ["specs"], "owner": ["ana"]}]},
    ["dependency"])
add("owner-08", L3,
    "Marta Olsen from legal, who could not join, promised to send the revised NDA.",
    {"owners": [{"match": ["nda"], "owner": ["marta"]}]}, ["non-attendee"])
add("owner-09", L3,
    "Ana and Priya will run the user interviews together.",
    {"owners": [{"match": ["interview"], "owner": ["ana", "priya"]}]}, ["several-owners"])
add("owner-10", L3,
    "The design team will deliver the mockups for the new dashboard.",
    {"owners": [{"match": ["mockup"], "owner": ["design"]}]}, ["team-owner"])
add("owner-11", L3,
    "Ana will send the quote to Halden by the 6th. Tom looks into the venue.",
    {"owners": [{"match": ["quote", "halden"], "owner": ["ana"]}, {"match": ["venue"], "owner": ["tom"]}]},
    ["fixture"], source="fixture: test.py NOTES")

# ---- L4: what deadline the notes mean ----
add("due-01", L4, "Ana will send the quote to Halden by the 6th.",
    {"dues": [{"match": ["quote"], "due": "2026-03-06"}]}, ["day-of-month"], source="fixture: test.py NOTES")
add("due-02", L4, "Tom will send the invoice to Halden by Friday.",
    {"dues": [{"match": ["invoice"], "due": "2026-03-06"}]}, ["weekday"], core=True)
add("due-03", L4, "Priya will finish the slides by next Tuesday.",
    {"dues": [{"match": ["slides"], "due": "2026-03-10"}]}, ["next-weekday"])
add("due-04", L4, "Ana will call the bank tomorrow.",
    {"dues": [{"match": ["bank"], "due": "2026-03-04"}]}, ["relative-day"])
add("due-05", L4, "Tom will submit the tax filing by the end of the month.",
    {"dues": [{"match": ["tax", "filing"], "due": "2026-03-31"}]}, ["end-of-month"])
add("due-06", L4, "Priya will review the pull request in two weeks.",
    {"dues": [{"match": ["pull request", "review"], "due": "2026-03-17"}]}, ["in-n-weeks"])
add("due-07", L4, "Ana will update the wiki. No rush on this one, no date was set.",
    {"dues": [{"match": ["wiki"], "due": None}]}, ["no-deadline"])
add("due-08", L4, "Tom will tidy the shared drive at some point when things calm down.",
    {"dues": [{"match": ["drive"], "due": None}]}, ["vague"])
add("due-09", L4, "Priya will confirm the catering order by March 12.",
    {"dues": [{"match": ["cater"], "due": "2026-03-12"}]}, ["named-date"])
add("due-10", L4, "Ana will email the client by Monday.",
    {"dues": [{"match": ["email", "client"], "due": "2026-10-05"}]}, ["month-rollover"],
    meeting="2026-09-30")
add("due-11", L4, "Tom will close the year-end books by Friday.",
    {"dues": [{"match": ["books"], "due": "2027-01-01"}]}, ["year-rollover"], meeting="2026-12-29")
add("due-12", L4,
    "Tom will finish the report by Thursday and Priya will do the slides by next Monday. Ana will order the "
    "badges, no date.",
    {"dues": [{"match": ["report"], "due": "2026-03-05"}, {"match": ["slides"], "due": "2026-03-09"},
              {"match": ["badge"], "due": None}]}, ["several-dates"])

out = Path(__file__).with_name("cases.jsonl")
out.write_text("\n".join(json.dumps(c, ensure_ascii=False) for c in cases) + "\n", encoding="utf-8")
print(len(cases), "cases")
