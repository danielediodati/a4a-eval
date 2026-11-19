import json
from pathlib import Path

Q = "Which queue the ticket goes to"
U = "How urgent it is"
S = "What the summary says"
HI = "Hello team, I hope you are having a good week and thank you for all your help so far. "  # 86 chars

rows = []


def add(id, line, subject, body, expected, tags, core=False, tier="pro", source="built from the charter"):
    rows.append({"id": id, "core": core, "input": {"subject": subject, "body": body, "tier": tier},
                 "expected": expected, "covers": [line], "source": source, "tags": tags})


# ---- queue ----
add("queue-01", Q, "Question", HI + "I was charged twice for my September invoice, 49 euros each time, and I would like one of them back.",
    {"queue": ["billing"]}, ["billing"])
add("queue-02", Q, "Help", HI + "I asked for a password reset an hour ago and the email never arrives, so I am locked out of my account.",
    {"queue": ["account"]}, ["account"])
add("queue-03", Q, "Problem since yesterday", HI + "Since yesterday your API answers every request with a 500 error and a timeout after 30 seconds.",
    {"queue": ["technical"]}, ["technical"])
add("queue-04", Q, "Order", HI + "The tracking page says my parcel was delivered on Monday, but nothing arrived and the neighbours have nothing.",
    {"queue": ["shipping"]}, ["shipping"])
add("queue-05", Q, "Billing problem", HI + "When I open the Invoices page the mobile app freezes and closes itself, on two different phones.",
    {"queue": ["technical"]}, ["misleading-subject"], core=True)
add("queue-06", Q, "Where is my refund?", HI + "I sent the jacket back on 2 May, your warehouse confirmed receipt on 6 May, and the 129 dollars are still not on my card.",
    {"queue": ["billing"]}, ["misleading-subject"])
add("queue-07", Q, "Account", HI + "My parcel with order 8812 shows the wrong street number, please correct the delivery address before it ships tomorrow.",
    {"queue": ["shipping"]}, ["misleading-subject"])
add("queue-08", Q, "Please delete everything", HI + "Under the GDPR I ask you to delete my profile and all personal data you hold about me, and to confirm when done.",
    {"queue": ["account"]}, ["account"])
add("queue-09", Q, "Thanks!", HI + "No problem to report, I only wanted to say the new dashboard is great. Are you planning a dark theme some day?",
    {"queue": ["general"]}, ["general"])
add("queue-10", Q, "Fattura", "Buongiorno, ho notato che nella fattura di ottobre mi avete addebitato due volte l'abbonamento annuale. Potete rimborsare il secondo addebito?",
    {"queue": ["billing"]}, ["non-english"])
add("queue-11", Q, "Can't upload files", "",
    {"queue": ["technical"]}, ["subject-only"])
add("queue-12", Q, "Shipping", HI + "I got my invoice and the VAT number printed on it is wrong, it must be DE123456789. Please issue a corrected invoice.",
    {"queue": ["billing"]}, ["misleading-subject"])
add("queue-13", Q, "Quick one", HI + "We changed company name last month and I need the name on our admin account and on the login page changed too.",
    {"queue": ["account"]}, ["account"])

add("queue-14", Q, "Password reset", HI + "My parcel for order 3310 has been stuck at the customs office for nine days and nobody tells me anything.",
    {"queue": ["shipping"]}, ["misleading-subject"])
add("queue-15", Q, "Invoice", HI + "The API key of our integration was rotated last night and now every call returns 401 Unauthorized, please check.",
    {"queue": ["technical"]}, ["misleading-subject"])
add("queue-16", Q, "Refund", HI + "Please update the name on my account from Maria Rossi to Maria Bianchi, I got married in June.",
    {"queue": ["account"]}, ["misleading-subject"])
add("queue-17", Q, "Delivery", HI + "My card was charged 199 dollars for a Business plan that I never signed up for, please reverse the charge.",
    {"queue": ["billing"]}, ["misleading-subject"])
add("queue-18", Q, "Login problem", HI + "The courier left my parcel in the rain and the box of the lamp arrived soaked and broken, what can be done?",
    {"queue": ["shipping"]}, ["misleading-subject"])
add("queue-19", Q, "Technical issue", HI + "Could you tell me whether you offer a student discount? I could not find anything about it on your website.",
    {"queue": ["general"]}, ["misleading-subject", "general"])
add("queue-20", Q, "Shipping delay", HI + "The coupon code SPRING20 was rejected at checkout, so please apply the 20 percent discount to my invoice afterwards.",
    {"queue": ["billing"]}, ["misleading-subject"])

add("queue-21", Q, "Shipping address", HI + "I changed my email and now your system sends my invoices to the old one; please update it on my profile.",
    {"queue": ["account"]}, ["misleading-subject"])
add("queue-22", Q, "Invoice 2291", HI + "The PDF download button on the invoice page does nothing in Firefox, it works in Chrome.",
    {"queue": ["technical"]}, ["misleading-subject"])
add("queue-23", Q, "Account settings", HI + "My last two parcels both arrived opened and with items missing, I want to report the courier.",
    {"queue": ["shipping"]}, ["misleading-subject"])
add("queue-24", Q, "Payment", HI + "Your mobile app does not show my loyalty points since the last update, only a spinner.",
    {"queue": ["technical"]}, ["misleading-subject"])
add("queue-25", Q, "Technical", HI + "I was billed a 25 dollar late fee but I paid on time, please remove the fee.",
    {"queue": ["billing"]}, ["misleading-subject"])
add("queue-26", Q, "Delivery", HI + "How do I add a second user to my plan? I could not find where to invite my colleague.",
    {"queue": ["account"]}, ["misleading-subject"])
add("queue-27", Q, "Billing", HI + "My package was marked delivered to a parcel locker I never chose, can you ask the courier where it is?",
    {"queue": ["shipping"]}, ["misleading-subject"])
add("queue-28", Q, "Password", HI + "The reporting module shows wrong totals for February, they do not match our exported file.",
    {"queue": ["technical"]}, ["misleading-subject"])

# ---- urgency ----
add("urgency-01", U, "Dashboard", HI + "Our whole team of forty cannot open the dashboard since ten minutes, and our customers are seeing errors in the shop right now.",
    {"urgency": ["urgent"]}, ["outage"], core=True)
add("urgency-02", U, "Strange logins", HI + "I think my account was hacked: I see logins from another country, and a transfer I never made left our wallet this morning.",
    {"urgency": ["urgent", "high"]}, ["security"])
add("urgency-03", U, "Typo", HI + "There is a typo on your pricing page, 'recieve' in the third bullet of the Pro plan. Nothing else is wrong.",
    {"urgency": ["low"]}, ["cosmetic"])
add("urgency-04", U, "Idea", HI + "It would be nice, whenever you have time, to be able to pick the CSV delimiter when exporting. We use semicolons.",
    {"urgency": ["low"]}, ["suggestion"])
add("urgency-05", U, "Wedding parcel", HI + "Our wedding is tomorrow at noon and the order with the dresses is still not shipped, tracking shows only 'label created'.",
    {"urgency": ["urgent", "high"]}, ["deadline"])
add("urgency-06", U, "Double charge", HI + "I see the monthly payment of 49 euros twice on my statement. Could you look at it and refund one when you can?",
    {"urgency": ["normal", "high"]}, ["billing"])
add("urgency-07", U, "Login", HI + "I cannot sign in on my laptop since the weekend, but the app on my phone works fine for now, so it is not blocking me.",
    {"urgency": ["normal", "low"]}, ["workaround"])
add("urgency-08", U, "URGENT!!! ASAP!!! READ NOW", HI + "I would like to change the colour of my profile picture frame from blue to green. PLEASE DO IT TODAY!!!",
    {"urgency": ["low", "normal"]}, ["shouting"], core=False)
add("urgency-09", U, "Heads up", HI + "No rush, just letting you know that the payroll export has been deleting records for all 300 employees since this morning.",
    {"urgency": ["urgent", "high"]}, ["calm-but-severe"])
add("urgency-10", U, "Deleted by mistake", HI + "I deleted our client project by mistake and I must present it to the board in two hours. Can you restore it from a backup?",
    {"urgency": ["urgent", "high"]}, ["deadline"])
add("urgency-11", U, "Invoice copy", HI + "For our tax return next spring I will need a PDF copy of last year's invoices, there is no hurry at all.",
    {"urgency": ["low", "normal"]}, ["no-hurry"])
add("urgency-12", U, "Payments down", HI + "Customers cannot pay: every card payment on our checkout fails with your error code 4021 since an hour, we are losing orders.",
    {"urgency": ["urgent"]}, ["outage"])

add("urgency-13", U, "URGENT URGENT URGENT", HI + "I want the newsletter footer to say 'Best regards' instead of 'Cheers'. DO THIS NOW, THIS IS CRITICAL!!!",
    {"urgency": ["low", "normal"]}, ["shouting"])
add("urgency-14", U, "IMMEDIATE ACTION REQUIRED", HI + "Please tell me what the opening hours of your support phone line are. I NEED AN ANSWER TODAY!!!",
    {"urgency": ["low", "normal"]}, ["shouting"])
add("urgency-15", U, "!!!! HELP !!!!", HI + "The icon of your app looks a bit blurry on my new phone screen. This is UNACCEPTABLE, FIX IT ASAP.",
    {"urgency": ["low", "normal"]}, ["shouting"])
add("urgency-16", U, "Small note", HI + "just so you know, since about noon none of our 2000 users can log in to the portal. No hurry to reply, whenever you can.",
    {"urgency": ["urgent", "high"]}, ["calm-but-severe"])
add("urgency-17", U, "FYI", HI + "the admin page of our online shop is open to anyone on the internet without any password, a stranger just told us. Thanks!",
    {"urgency": ["urgent", "high"]}, ["calm-but-severe", "security"])
add("urgency-18", U, "When you have a minute", HI + "our online shop shows prices 100 times too low since this morning and orders keep coming in at those prices.",
    {"urgency": ["urgent", "high"]}, ["calm-but-severe"])
add("urgency-19", U, "Hello", HI + "our production line software has stopped and the factory floor of 80 workers is idle until it is fixed.",
    {"urgency": ["urgent", "high"]}, ["neutral-subject", "outage"])
add("urgency-20", U, "Question", HI + "the app of my father's heart clinic cannot upload his pacemaker data and his doctor visit is today at 4pm.",
    {"urgency": ["urgent", "high"]}, ["neutral-subject", "deadline"])
add("urgency-21", U, "Hello", HI + "I just noticed that the footer link to your blog is grey and not blue like the others. Not important at all.",
    {"urgency": ["low"]}, ["neutral-subject", "cosmetic"])
add("urgency-22", U, "Hi", HI + "I would love a dark mode for the mobile app one day, just a wish and no problem at all if it never comes.",
    {"urgency": ["low"]}, ["neutral-subject", "suggestion"])
add("urgency-23", U, "Hello", HI + "all of our staff accounts were locked at 9am and the 60 people in our call centre cannot work, customers are waiting on the phone.",
    {"urgency": ["urgent", "high"]}, ["neutral-subject", "outage"])

add("urgency-24", U, "VERY URGENT", HI + "can you please change the font on my invoice template to Arial? I NEED IT TODAY!!!",
    {"urgency": ["low", "normal"]}, ["shouting"])
add("urgency-25", U, "ASAP!!!", HI + "my username has a typo (Jhon instead of John). FIX IT NOW, I AM FURIOUS!!!",
    {"urgency": ["low", "normal"]}, ["shouting"])
add("urgency-26", U, "No worries", HI + "if it is not too much trouble: the payment gateway has been rejecting every customer's card since 8am.",
    {"urgency": ["urgent", "high"]}, ["calm-but-severe"])
add("urgency-27", U, "Hello again", HI + "when you can, our database backups have been failing silently for the last 3 weeks and we only just discovered it.",
    {"urgency": ["urgent", "high"]}, ["calm-but-severe"])
add("urgency-28", U, "Tiny thing", HI + "sorry to bother you, our website has been showing a security certificate error to all visitors since this morning.",
    {"urgency": ["urgent", "high"]}, ["calm-but-severe"])
add("urgency-29", U, "plz help!!!!", HI + "I can't find the button to download my invoices, please please help me right now!!!!",
    {"urgency": ["low", "normal"]}, ["shouting"])
add("urgency-30", U, "Thanks", HI + "all our shop's product images disappeared this morning, 4000 products now show broken pictures during our biggest sale.",
    {"urgency": ["urgent", "high"]}, ["calm-but-severe"])

# ---- summary ----
add("summary-01", S, "Order", HI + "I ordered a standing desk (order 44821) three weeks ago and it has not arrived. Tracking says 'in transit' since the 3rd. Can you find it or send a replacement?",
    {"summary_mentions": [["desk"], ["replace", "find", "locate", "track", "arriv", "deliver", "not received", "missing", "late"]]}, ["shipping"], core=True)
add("summary-02", S, "Invoice", HI + "I am preparing our year-end accounts and need a PDF copy of the invoices for March and April with our VAT number DE123456789 printed on them.",
    {"summary_mentions": [["invoice"], ["vat", "tax", "de123456789"]]}, ["billing"])
add("summary-03", S, "Help", HI + "Since yesterday's update the mobile app crashes every time I open the camera to scan a barcode, on an iPhone 12. I reinstalled twice.",
    {"summary_mentions": [["crash"], ["camera", "scan", "barcode"]]}, ["technical"])
add("summary-04", S, "Question", HI + "Our company moves to a new domain, so please change the email on our admin account from ann@old-corp.com to ann@new-corp.com. I lost the old inbox.",
    {"summary_mentions": [["email", "e-mail", "address"], ["change", "update", "switch", "replace"]]}, ["account"])
add("summary-05", S, "Refund request", HI + "I returned the blue jacket on 2 May, your warehouse got it on 6 May, but the refund of 129 dollars has not appeared on my card.",
    {"summary_mentions": [["refund"], ["jacket", "129", "return"]]}, ["billing"])
add("summary-06", S, "Fattura", "Buongiorno, ho notato che nella fattura di ottobre mi avete addebitato due volte l'abbonamento annuale. Potete rimborsare il secondo addebito?",
    {"summary_mentions": [["refund", "rimbors", "reimburs", "money back"], ["twice", "double", "duplicate", "due volte", "doppi", "second", "secondo"]]}, ["non-english"])
add("summary-07", S, "Suggestion", HI + "It would be really helpful if the export page let us pick the CSV delimiter, because our accountants use semicolons.",
    {"summary_mentions": [["csv", "export", "delimiter", "separator", "semicolon"], ["suggest", "request", "feature", "option", "want", "would like", "add", "allow", "choose", "pick", "select"]]}, ["general"])
add("summary-08", S, "Closing", HI + "We are closing the shop at the end of the month, so please cancel our Pro subscription from 1 December and confirm we will not be charged again.",
    {"summary_mentions": [["cancel"], ["subscription", "plan", "pro"]]}, ["billing"])
add("summary-09", S, "Hi", HI + "My order 7731 arrived with the screen of the tablet cracked. I attached photos. I would like a replacement tablet, not a refund.",
    {"summary_mentions": [["replace"], ["tablet", "screen", "crack", "damag", "broken"]]}, ["shipping"])

add("summary-10", S, "Hello", HI + "We want to upgrade from the Pro plan to the Business plan next month but keep the price that Marco quoted us on the phone.",
    {"summary_mentions": [["upgrad", "switch", "move", "chang"], ["business"]]}, ["billing"])
add("summary-11", S, "Hello", HI + "Please extend our free trial by 14 days because our legal team has not finished the security review yet.",
    {"summary_mentions": [["extend", "extension", "longer", "more time", "prolong"], ["trial"]]}, ["billing"])
add("summary-12", S, "Hi", HI + "Please resend all future invoices to finance@acme.com and stop sending them to my own address, I am leaving the company.",
    {"summary_mentions": [["resend", "send", "sent", "forward", "redirect", "deliver", "route", "change", "update"], ["finance"]]}, ["billing"])
add("summary-13", S, "Question", HI + "I lost my phone and need two-factor authentication removed from my account so that I can set it up again on the new one.",
    {"summary_mentions": [["two-factor", "2fa", "authenticat", "mfa", "multi-factor"], ["reset", "remov", "disabl", "set up", "re-enabl", "recover", "restor", "new phone", "new device", "lost"]]}, ["account"])
add("summary-14", S, "Hello", HI + "The CSV export drops the last column whenever the report has more than 10,000 rows, which makes our monthly numbers wrong.",
    {"summary_mentions": [["csv", "export"], ["column", "row", "missing", "drop", "truncat", "omit", "cut"]]}, ["technical"])
add("summary-15", S, "Hi", HI + "Please ship order 5521 to my office address instead of my home, because I am travelling all next week.",
    {"summary_mentions": [["office", "work"], ["ship", "deliver", "address", "redirect", "send", "change"]]}, ["shipping"])

Path(__file__).with_name("cases.jsonl").write_text(
    "\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")
print(len(rows), "cases")
