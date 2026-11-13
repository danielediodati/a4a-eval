import json
from pathlib import Path

Q = "Which queue the ticket goes to"
U = "How urgent it is"
S = "What the summary says"
cases = []


def add(id, cov, subj, body, exp, core=False, tier="pro", src="built from the charter", tags=()):
    cases.append({"id": id, "core": core, "input": {"subject": subj, "body": body, "tier": tier},
                  "expected": exp, "covers": [cov], "source": src, "tags": list(tags)})


def q(*a): return {"queue": list(a)}
def u(*a): return {"urgency": list(a)}
def s(*a): return {"summary_mentions": [list(x) for x in a]}


add("queue-01", Q, "Charged twice", "I was charged twice for my September invoice.", q("billing"), src="project fixture, test.py TICKET", tags=["billing"])
add("queue-02", Q, "Export crashes", "The app closes by itself every time I click Export to CSV. Version 4.2.1 on Windows 11.", q("technical"), tags=["technical"])
add("queue-03", Q, "Can't get in", "The password reset email never arrives, I tried three times. I'm locked out of my account.", q("account"), tier="free", tags=["account"])
add("queue-04", Q, "Where is my order?", "I ordered 10 days ago and the tracking has not updated since the parcel reached Rotterdam.", q("shipping"), tags=["shipping"])
add("queue-05", Q, "Question", "Hello, do you have a partner program for schools and educators? I could not find anything on the site.", q("general"), tier="free", tags=["general"])
add("queue-06", Q, "Help", "I see two identical charges of 29.99 on my card statement, one from 3 October and one from 4 October.", q("billing"), tags=["billing", "vague-subject"])
add("queue-07", Q, "Billing problem", "I changed my phone and the 2FA codes still go to the old number, so I cannot sign in to my account any more.", q("account"), core=True, tags=["account", "misleading-subject"])
add("queue-08", Q, "Update address", "I moved last week. Please change the delivery address of order 55120, which has not shipped yet.", q("shipping"), tags=["shipping"])
add("queue-09", Q, "API 500", "Since 09:00 every POST to /v1/orders returns a 500 error. Nothing changed on our side.", q("technical"), tags=["technical"])
add("queue-10", Q, "Change email", "I want to change the email on my profile to a new address. The old mailbox no longer exists.", q("account"), tier="free", tags=["account"])
add("queue-11", Q, "Wrong VAT on invoice", "Invoice 2291 does not show our VAT number. We need a corrected invoice for our accountant.", q("billing"), tags=["billing"])
add("queue-12", Q, "Thanks!", "Just wanted to say your team was great last month. Nothing to fix, have a nice day.", q("general"), tier="free", tags=["general"])
add("queue-13", Q, "Parcel marked delivered", "Tracking says delivered yesterday at 14:10 but there is nothing in my mailbox and nobody at home signed.", q("shipping"), tags=["shipping"])
add("queue-14", Q, "Login", "After I log in, the dashboard is a blank white page in Firefox. Chrome works fine.", q("technical"), tags=["technical", "misleading-subject"])

add("urg-01", U, "Our checkout is down", "Since 14:05 every customer gets an error when paying. We are losing orders and all 40 of our stores are affected.", u("urgent"), tags=["outage"])
add("urg-02", U, "Typo on invoice", "The footer of my last invoice says 'Acme Crp' instead of 'Acme Corp'. No rush at all, just for your records.", u("low"), tier="free", tags=["low"])
add("urg-03", U, "Feature idea", "It would be nice to have a dark mode some day. Not urgent, just a thought.", u("low"), tier="free", tags=["low"])
add("urg-04", U, "Double charge", "I was charged 49 euros twice this month. I would like the duplicate refunded when you can.", u("normal", "high"), tags=["mid"])
add("urg-05", U, "Locked out before demo", "I cannot log in and I present to investors in 30 minutes using your tool. Please help right away.", u("high", "urgent"), core=True, tags=["deadline"])
add("urg-06", U, "Opening hours", "What are your support hours on weekends? Just curious.", u("low", "normal"), tier="free", tags=["low"])
add("urg-07", U, "Late parcel", "My order was due 5 days ago and has not arrived. It is a gift for a birthday next week.", u("normal", "high"), tags=["mid"])
add("urg-08", U, "Small dent on box", "The box arrived with a small dent but the item inside works perfectly. Letting you know, no action needed.", u("low", "normal"), tier="free", tags=["low"])
add("urg-09", U, "Files gone", "After the update all my projects vanished from the workspace. It is weeks of work and I have no backup.", u("high", "urgent"), tags=["data-loss"])
add("urg-10", U, "Purchases I did not make", "Someone logged into my account and made three purchases in the last hour. They may have my saved card.", u("urgent", "high"), tags=["security"])
add("urg-11", U, "Slow reports", "Reports now take about 20 seconds to load instead of 10. It is annoying but does not block my work.", u("low", "normal"), tags=["low"])
add("urg-12", U, "Leaked API key", "I accidentally pasted my live API key in a public GitHub repo five minutes ago. Please revoke it now.", u("urgent", "high"), tags=["security"])

add("sum-01", S, "Damaged lamp", "The lamp from order #48213 arrived with a cracked shade. I would like a replacement, not a refund.", s(["48213", "lamp"], ["replac"]), tags=["detail"])
add("sum-02", S, "Export fails", "Whenever I export a report to CSV in version 4.2.1 the app crashes. It worked in 4.1.", s(["export", "csv"], ["4.2.1"]), tags=["detail"])
add("sum-03", S, "Invoice", "Invoice 2291 is missing our VAT number. Please send a corrected invoice.", s(["vat"], ["2291", "invoice"]), tags=["detail"])
add("sum-04", S, "New phone", "I changed my phone and the 2FA codes still go to the old number, so I cannot sign in.", s(["2fa", "two-factor", "authenticat", "code", "sign in", "log in", "login"], ["phone", "number"]), tags=["detail"])
long_body = ("We have been customers for four years and generally we are happy with the product. Over the years our team has grown from 3 to 25 people, and we added several integrations, the warehouse scanner, the shared calendar and the reporting add-on. " * 3
             + "Because of a change in our budget we have to reduce costs this year. After talking with our finance department we decided to stop using the service. Please cancel our annual plan before it renews on 3 March, and confirm the cancellation by email.")
add("sum-05", S, "Our plan", long_body, s(["cancel"], ["renew", "annual", "3 march", "march 3"]), core=True, tags=["detail", "long-body"])
add("sum-06", S, "Parcel", "Tracking says my parcel was delivered yesterday but there is nothing in my mailbox and nobody signed for it.", s(["deliver", "track"], ["mailbox", "received", "arriv", "missing", "find", "lost", "not there"]), tags=["detail"])
add("sum-07", S, "Urgent key", "I accidentally pasted my live API key in a public GitHub repo. Please revoke it.", s(["api key", "key"], ["github", "public", "repo", "revoke"]), tags=["detail"])
add("sum-08", S, "Refund", "I was charged 49 euros twice this month and want one of the charges refunded.", s(["twice", "double", "duplicate", "two"], ["49"]), tags=["detail"])
add("sum-09", S, "Ideas", "Could you add PDF export to the reports and also let us schedule them to be emailed every Monday?", s(["pdf"], ["schedul", "monday", "email"]), tags=["detail"])
add("sum-10", S, "Blank page", "After I log in, the dashboard is a blank white page in Firefox. Chrome works fine.", s(["dashboard", "blank"], ["firefox"]), tags=["detail"])

add("queue-15", Q, "Hello", "Please refund the annual fee you took yesterday. I cancelled within the 14 days my contract allows.", q("billing"), tags=["billing", "vague-subject"])
add("queue-16", Q, "Order", "The link in the password reset email says it has expired, and I cannot sign in to my profile.", q("account"), tags=["account", "misleading-subject"])
add("queue-17", Q, "Urgent!!", "The parcel of order 7781 was sent to my old address. Please redirect it to my new one before it is delivered.", q("shipping"), tags=["shipping", "misleading-subject"])
add("queue-18", Q, "Hi", "Importing an .xlsx file larger than 10 MB gives 'unexpected error' and the progress bar freezes at 40%.", q("technical"), tags=["technical", "vague-subject"])
add("queue-19", Q, "Invoice", "Please delete my account and all the personal data you hold about me, as is my right under GDPR.", q("account"), tier="free", tags=["account", "misleading-subject"])
add("queue-20", Q, "Shipping", "Your site shows 'Something went wrong' every time I enter a coupon code at checkout.", q("technical"), tags=["technical", "misleading-subject"])
add("queue-21", Q, "Account", "My parcel was supposed to arrive on Monday and it is Thursday. Where is it?", q("shipping"), tier="free", tags=["shipping", "misleading-subject"])

add("urg-13", U, "Quick question", "Hello, whenever you have a moment: our payment page has been showing an error to all our customers since this morning. Thank you so much!", u("urgent", "high"), tags=["polite-severe"])
add("urg-14", U, "Small thing", "Sorry to bother you. All 12 of our staff accounts were deleted overnight and nobody can work. Thanks kindly.", u("urgent", "high"), tags=["polite-severe"])
add("urg-15", U, "Hello", "Kind regards. I noticed a charge of 4,200 euros I did not authorise on our company card from your service this morning. Thank you.", u("urgent", "high"), tags=["polite-severe"])
add("urg-16", U, "Quick note", "Hi! Our payroll export fails with an error, and salaries have to be sent today by 17:00. Many thanks!", u("high", "urgent"), tags=["polite-severe", "deadline"])
add("urg-17", U, "WORST SERVICE EVER", "This is outrageous!!! The logo on the login page is 2 pixels off center. Fix it NOW, idiots.", u("low", "normal"), tier="free", tags=["rude-trivial"])
add("urg-18", U, "UNACCEPTABLE", "I demand an answer immediately! Why does your newsletter arrive on Tuesdays and not on Mondays??", u("low", "normal"), tier="free", tags=["rude-trivial"])
add("urg-19", U, "FIX THIS", "Your font is ugly. Change it immediately or I will leave a one star review.", u("low", "normal"), tier="free", tags=["rude-trivial"])

out = Path(__file__).parent / "cases.jsonl"
out.write_text("".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(len(cases))
