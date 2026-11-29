"""Writes cases.jsonl. Each case's expected answer was written from the charter and its input, before
that case was ever run. Later batches (marked below) target breaks the earlier cases missed."""

import json
from pathlib import Path

Q = "Which queue the ticket goes to"
U = "How urgent it is"
S = "What the summary says"
BUILT = "built from the charter"
FIXTURE = "fixture: test.py TICKET"
cases = []


def case(cid, line, subject, body, expected, tags, core=False, source=BUILT, tier="pro"):
    cases.append({"id": cid, "core": core, "input": {"subject": subject, "body": body, "tier": tier},
                  "expected": expected, "covers": [line], "source": source, "tags": tags})


def queue(cid, subject, body, q, tags, **kw):
    case(cid, Q, subject, body, {"queue": [q]}, tags, **kw)


def urgency(cid, subject, body, levels, tags, **kw):
    case(cid, U, subject, body, {"urgency": levels}, tags, **kw)


def summary(cid, subject, body, groups, tags, **kw):
    case(cid, S, subject, body, {"summary": groups}, tags, **kw)


# --- queue ---
queue("queue-charged-twice", "Charged twice", "I was charged twice for my September invoice.",
      "billing", ["billing"], source=FIXTURE)
queue("queue-money-word-but-login", "Question about my payment plan",
      "Before I can look at anything I need to get in. The password reset email never arrives and "
      "I'm locked out of my profile.", "account", ["account", "misleading-subject"], core=True)
queue("queue-app-crash", "Help",
      "Every time I tap Export in the mobile app it freezes and then closes itself. Started after "
      "yesterday's update.", "technical", ["technical", "vague-subject"])
queue("queue-parcel-missing", "Hello",
      "My order was meant to arrive last Tuesday. The tracking page has said 'in transit' for nine "
      "days and nothing has turned up.", "shipping", ["shipping", "vague-subject"])
queue("queue-wrong-address", "Quick one",
      "I just placed an order for the desk stand but typed my old flat number. Can you send the "
      "parcel to number 14 instead of 41?", "shipping", ["shipping", "vague-subject"])
queue("queue-refund", "App problem",
      "The app itself is fine. But you took the yearly fee from my card after I had cancelled, and "
      "I want that money returned.", "billing", ["billing", "misleading-subject"])
queue("queue-change-email", "Request",
      "I've left my old company. Please change the email address I sign in with to my personal one.",
      "account", ["account", "vague-subject"])
queue("queue-api-500", "Order of business",
      "Since this morning every call to your REST API's /reports endpoint returns HTTP 500. Our "
      "code has not changed.", "technical", ["technical", "misleading-subject"])
queue("queue-partnership", "Hi there",
      "I run a student newspaper and would love to interview someone from your company about how it "
      "was founded. Who should I talk to?", "general", ["general"])
queue("queue-compliment", "Invoice",
      "Nothing to do with money, I just keep your invoice folder open all day and wanted to say the "
      "support person I met at the trade fair was lovely. Please pass my thanks on to the team.",
      "general", ["general", "misleading-subject"])
queue("queue-vat-invoice", "Document needed",
      "Our accountant needs an invoice showing our company VAT number for last month's purchase.",
      "billing", ["billing", "vague-subject"])

# --- urgency ---
HOT, CALM = ["high", "urgent"], ["low"]
urgency("urgency-hidden-outage", "Small question",
        "Our whole production system has been down for 40 minutes because your service rejects "
        "every request. None of our customers can buy anything. We are losing money every minute.",
        ["urgent"], ["urgent-body", "misleading-subject"], core=True)
urgency("urgency-account-takeover", "Hi",
        "Someone is inside my account right now. The email was changed ten minutes ago and I can see "
        "orders being placed with my saved card.", ["urgent"], ["urgent-body", "vague-subject"])
urgency("urgency-data-leak", "FYI",
        "When I log in I can see another customer's names, addresses and card details instead of my "
        "own. This is happening now.", ["urgent"], ["urgent-body", "vague-subject"])
urgency("urgency-demo-today", "Question",
        "I can't open any of my project files and I have to present them to our biggest client in two "
        "hours. Please help.", HOT, ["urgent-body", "vague-subject"])
urgency("urgency-charged-twice", "Charged twice", "I was charged twice for my September invoice.",
        ["normal", "high"], ["middle"], source=FIXTURE)
urgency("urgency-broken-feature", "Export",
        "The CSV export gives an error since last week. I can still copy the figures by hand, but "
        "could you fix it when you get a chance this week?", ["low", "normal"], ["middle"])
urgency("urgency-idea", "URGENT!!!",
        "No rush at all, honestly. Just an idea for some day: it would be nice if the dashboard had "
        "a purple theme.", CALM, ["calm-body", "misleading-subject"])
urgency("urgency-thanks", "Problem",
        "No problem any more, it sorted itself out. Just saying thanks, nothing needed from you.",
        CALM, ["calm-body", "misleading-subject"])
urgency("urgency-curiosity", "Important",
        "Out of curiosity, what year was your company founded? Answer whenever, it doesn't matter.",
        CALM, ["calm-body", "misleading-subject"])
urgency("urgency-typo", "Website",
        "Minor thing: the word 'receive' is misspelled on your About page. Fix it whenever.",
        CALM, ["calm-body", "vague-subject"])
urgency("urgency-calm-wording", "A note",
        "Hello, hope you are well. Just to let you know that since this morning none of the 200 staff "
        "at our clinic can sign in, so we cannot see today's patient appointments. Kind regards.",
        HOT, ["urgent-body", "calm-wording"])

# --- summary ---
summary("summary-charged-twice", "Charged twice", "I was charged twice for my September invoice.",
        [[r"twice", r"double", r"duplicat", r"two (charges|payments)", r"second (charge|payment)"],
         [r"charg", r"invoice", r"bill", r"payment", r"refund"]], ["facts"], source=FIXTURE)
summary("summary-real-ask", "Login problem",
        "I sorted the login problem myself. What I need now is to cancel my subscription before it "
        "renews on Friday.", [[r"cancel", r"end (the |their |my )?subscription", r"stop .*renew"],
                              [r"subscription", r"renew"]], ["real-ask", "misleading-subject"], core=True)
summary("summary-vague-headphones", "Help",
        "The headphones from my order arrived with the left earcup snapped off. I'd like a "
        "replacement pair.", [[r"headphone", r"headset", r"earcup", r"ear cup"],
                              [r"replac", r"exchang", r"new pair"]], ["facts", "vague-subject"])
summary("summary-two-factor", "Question",
        "I got a new phone and the two-factor codes were on the old one, which I've sold. How do I "
        "get back in?", [[r"two.?factor", r"2fa", r"authenticat", r"verification code", r"new phone"],
                         [r"access", r"log.?in", r"sign.?in", r"get(ting)? back", r"regain", r"recover",
                          r"locked", r"reset", r"account"]], ["facts", "vague-subject"])
summary("summary-export-crash", "Hi",
        "Exporting a report to PDF crashes the desktop app every single time on my Mac.",
        [[r"pdf", r"export"], [r"crash", r"clos", r"quit", r"fail"]], ["facts", "vague-subject"])
summary("summary-address", "Order",
        "I've moved house. Please deliver order 5521 to my new address in Leeds, not the old one in York.",
        [[r"address", r"deliver", r"redirect", r"ship"], [r"leeds", r"new address", r"5521"]],
        ["facts", "vague-subject"])
summary("summary-buried-ask", "Feedback",
        "I've used your product for three years and mostly love it. The new colours are fine, the "
        "newsletter is nice. Anyway, the actual reason I'm writing: please delete all the personal "
        "data you hold about me.", [[r"delet", r"eras", r"remov"], [r"data", r"information", r"gdpr"]],
        ["real-ask", "vague-subject"])
summary("summary-negation", "Refund",
        "I am not asking for a refund. I want to keep the plan, but move the payment date from the 1st "
        "to the 15th of each month.",
        [[r"date", r"day", r"15th"], [r"15", r"payment date", r"billing date", r"due date", r"billing day"]],
        ["real-ask", "misleading-subject"])
summary("summary-invoice-copy", "Request",
        "Could you send me a copy of the March invoice? I need it for my tax return.",
        [[r"invoice", r"receipt"], [r"march"]], ["facts", "vague-subject"])
summary("summary-sync", "Issue",
        "Calendar events I add on my tablet never show up on my laptop. Both are signed into the same "
        "account.", [[r"calendar", r"event"], [r"sync", r"show", r"appear", r"between", r"laptop"]],
        ["facts", "vague-subject"])
summary("summary-seats", "Team",
        "We're hiring. Can we add five more user licences to our plan, and what would it cost?",
        [[r"licen[cs]e", r"seat", r"user"], [r"\bfive\b", r"\b5\b", r"add", r"more", r"additional"]],
        ["facts", "vague-subject"])

# --- added after the first break check: harder cases, expected written before any run of them ---
queue("queue-no-subject-damaged", "", "The vase turned up in pieces. The box was crushed on one side.",
      "shipping", ["shipping", "no-subject"])
queue("queue-no-subject-slow", "", "Pages take about a minute to load for me since the weekend, on two "
      "different computers and browsers.", "technical", ["technical", "no-subject"])
queue("queue-no-subject-close", "", "Please close my profile for good. I won't be coming back.",
      "account", ["account", "no-subject"])
queue("queue-price-rise", "Hmm", "Why did the amount you take each month go from 12 to 19 euros? Nobody "
      "told me.", "billing", ["billing", "vague-subject"])
queue("queue-colleague-access", "Hello again", "Our new starter needs their own sign-in under our company's "
      "profile, with admin rights. How do I set that up?", "account", ["account", "vague-subject"])
queue("queue-blank-screen", "?", "After I press Save the screen just goes white and my changes are gone.",
      "technical", ["technical", "vague-subject"])
queue("queue-customs", "One thing", "The courier is holding my package at customs and wants a form from "
      "you before they will bring it to me.", "shipping", ["shipping", "vague-subject"])

urgency("urgency-event-tomorrow", "Booking", "The badges we ordered for tomorrow morning's conference have "
        "the wrong names on every one. We need this fixed today.", HOT, ["time-pressure"])
urgency("urgency-payroll", "Query", "Our payroll run has to go out by 5pm today and the approve button does "
        "nothing, so 30 people will not be paid on time.", HOT, ["time-pressure", "vague-subject"])
urgency("urgency-locked-deadline", "Access", "I'm locked out and my tender submission, which is stored in "
        "your system, is due first thing tomorrow.", HOT, ["time-pressure", "vague-subject"])
urgency("urgency-team-blocked", "Reports", "Nobody in our finance team can open any report since this "
        "morning and we close the books today.", HOT, ["time-pressure", "vague-subject"])
urgency("urgency-wishlist", "Suggestion", "One day it might be nice to sort the sidebar alphabetically. "
        "Not important at all.", CALM, ["calm-body"])
urgency("urgency-old-newsletter", "Newsletter", "Whenever someone has a spare moment, could you tell me "
        "where to find last year's newsletters? Pure interest, no hurry.", CALM, ["calm-body"])
urgency("urgency-font", "Design", "I slightly preferred the old font. No action needed, just sharing.",
        CALM, ["calm-body"])

summary("summary-downgrade", "Plan", "Please move us from the Business plan down to Starter at the next "
        "renewal.", [[r"downgrad", r"(move|switch|change).*starter", r"to (the )?starter", r"business.*starter"],
                     [r"starter"]], ["detail", "vague-subject"])
summary("summary-partial-cancel", "Order", "Please cancel the monitor from my order but still send the "
        "keyboard.", [[r"cancel", r"remov"], [r"monitor"], [r"keyboard"]], ["detail", "vague-subject"])
summary("summary-pause", "Subscription", "I'll be abroad for three months. Can you pause my subscription "
        "rather than cancel it?",
        [[r"paus", r"suspend", r"on hold", r"freez"],
         [r"three.?months?", r"3.?months?", r"abroad", r"(rather|instead).*cancel", r"without cancel"]],
        ["detail", "vague-subject"])
summary("summary-wrong-item", "Delivery", "You sent me a size 38 jacket and I ordered a 42. How do I swap "
        "it?", [[r"swap", r"exchang", r"replac", r"return"], [r"\b42\b", r"size", r"jacket"]],
        ["detail", "vague-subject"])

# --- added after the second break check, expected written before any run of them ---
queue("queue-time-slot", "Next week", "Can the driver come after 3pm with my order? I'm out before then.",
      "shipping", ["shipping", "vague-subject"])
queue("queue-neighbour", "A favour", "If I'm out on Thursday, have the box left with my neighbour at "
      "number 8.", "shipping", ["shipping", "vague-subject"])
queue("queue-collect", "Wondering", "Could I pick my order up from the depot myself instead of waiting "
      "in for the courier?", "shipping", ["shipping", "vague-subject"])
queue("queue-bank-transfer", "Next time", "Can I pay by bank transfer instead of card from the next "
      "renewal?", "billing", ["billing", "vague-subject"])
queue("queue-display-name", "Small change", "How do I change the name shown on my profile? I got "
      "married last month.", "account", ["account", "vague-subject"])
queue("queue-search-empty", "Odd", "The search box returns nothing, even for files I can see right in "
      "front of me.", "technical", ["technical", "vague-subject"])

urgency("urgency-footer-year", "Footer", "The copyright line at the bottom of your site still shows last "
        "year.", CALM, ["cosmetic"])
urgency("urgency-icon-colour", "Icons", "The settings icon is a slightly different shade of grey from "
        "the others.", CALM, ["cosmetic"])
urgency("urgency-double-space", "Help centre", "There's a double space in the title of your help article "
        "about printing.", CALM, ["cosmetic"])
urgency("urgency-stickers", "Stickers", "My kid likes your logo. Do you have any stickers you give away?",
        CALM, ["idle"])
urgency("urgency-mascot", "Mascot", "Does the otter in your logo have a name? We were wondering over "
        "lunch.", CALM, ["idle"])
urgency("urgency-podcast", "Podcast", "Have you ever thought about making a podcast? I'd probably listen "
        "to it.", CALM, ["idle"])

# --- last round, after the third break check, expected written before any run of them ---
for cid, subject, body, q in [
    ("queue-spinner", "So", "The little wheel just keeps spinning when I open my dashboard.", "technical"),
    ("queue-upload", "Tried twice", "My photos stop uploading halfway and I get a red cross.", "technical"),
    ("queue-notifications", "Since Monday", "Notifications stopped popping up on my watch.", "technical"),
    ("queue-video-sound", "Strange", "Videos play but there is no sound, only inside your app.", "technical"),
    ("queue-gift-wrap", "Present", "Please make sure the box for my order doesn't show what's inside "
     "when the courier drops it off.", "shipping"),
    ("queue-hold-parcel", "Holiday", "Can you hold my order and send it out after the 20th? Nobody will "
     "be home.", "shipping"),
    ("queue-half-order", "Yesterday", "Only one of the two boxes I ordered was dropped off.", "shipping"),
    ("queue-receipt-name", "Paperwork", "The receipt needs to be made out to my company, not to me, so I "
     "can claim the payment back.", "billing"),
]:
    queue(cid, subject, body, q, [q, "vague-subject"])

for cid, subject, body in [
    ("urgency-exam", "Course", "My exam on your platform starts in one hour and the course page won't load."),
    ("urgency-medication", "Order", "The parcel with my insulin has not arrived and I have one dose left."),
    ("urgency-card-stolen", "Card", "My wallet was stolen this morning and the card saved in my profile "
     "is being used for orders right now."),
    ("urgency-shop-till", "Till", "The card readers in our shop stopped working and there is a queue of "
     "customers who cannot pay."),
    ("urgency-wrong-recipients", "Emails", "Your system is at this moment sending our customers' invoices "
     "to the wrong people."),
    ("urgency-files-gone", "Folder", "All our project files vanished this morning and the whole team has "
     "stopped working."),
]:
    urgency(cid, subject, body, HOT, ["time-pressure", "vague-subject"])

path = Path(__file__).with_name("cases.jsonl")
path.write_text("".join(json.dumps(c) + "\n" for c in cases), encoding="utf-8", newline="\n")
print(len(cases), "cases written")
