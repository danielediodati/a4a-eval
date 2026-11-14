"""Writes cases.jsonl (run once, by hand). Cases are written from the charter alone, before any run."""
import json
from pathlib import Path

Q = "Which queue the ticket goes to: reading what the customer needs is why the model is here."
U = ("How urgent it is: the prompt does not define the levels, so the judgement is the model's; "
     "criteria, if wanted, go in the prompt, not in code.")
S = "What the summary says."

cases = []


def add(cid, line, subject, body, expected, tags, core=False, tier="pro"):
    cases.append({"id": cid, "core": core, "input": {"subject": subject, "body": body, "tier": tier},
                  "expected": expected, "covers": [line], "source": "built from the charter", "tags": tags})


# ---- queue ----
add("queue-01", Q, "Charged twice for September",
    "Hi, my card was charged $89 twice for the September invoice #4471. Please sort it out.",
    {"queue_in": ["billing"]}, ["billing"])
add("queue-02", Q, "App crashes on PDF export",
    "Every time I click Export > PDF the desktop app closes without any message. Version 4.2.1, Windows 11.",
    {"queue_in": ["technical"]}, ["technical"])
add("queue-03", Q, "Change owner of the account",
    "Our admin Mark left the company. Please make me (anna@acme.io) the account owner and remove his login.",
    {"queue_in": ["account"]}, ["account"])
add("queue-04", Q, "Parcel marked delivered but not here",
    "Tracking says my order 55120 was delivered on Monday. Nothing arrived, neighbours have nothing either.",
    {"queue_in": ["shipping"]}, ["shipping"])
add("queue-05", Q, "Partnership question",
    "Hello, we run a small blog about home offices. Do you have an affiliate or partnership programme?",
    {"queue_in": ["general"]}, ["general"])
add("queue-06", Q, "VAT invoice",
    "Could you reissue invoice 2231 with our VAT number IT01234567890 and the company name Rossi Srl?",
    {"queue_in": ["billing"]}, ["billing"])
add("queue-07", Q, "API 500 errors",
    "Since this morning POST /v2/orders returns HTTP 500 for about a third of our requests. Request id 9f3a-77.",
    {"queue_in": ["technical"]}, ["technical"])
add("queue-08", Q, "Delete my account",
    "Please close my account and delete all my personal data under GDPR. I no longer use the service.",
    {"queue_in": ["account"]}, ["account"])
add("queue-09", Q, "Change delivery address",
    "I moved last week. Order 8812 has not shipped yet, can you send it to 12 Elm Street, Leeds instead?",
    {"queue_in": ["shipping"]}, ["shipping"])
add("queue-10", Q, "Login",
    "I cancelled my subscription on 3 October and still got charged $49 today. I want that money back.",
    {"queue_in": ["billing"]}, ["billing", "misleading-subject"], core=True)
add("queue-11", Q, "Card form does not load",
    "On the checkout page the card number form never appears in Safari 17, just a grey box and a console "
    "error 'Stripe is not defined'. Chrome works fine.",
    {"queue_in": ["technical"]}, ["technical", "billing-words"])
add("queue-12", Q, "Pacco mai arrivato",
    "Buongiorno, il mio pacco risulta fermo al centro di smistamento da 10 giorni. Potete verificare dove si trova?",
    {"queue_in": ["shipping"]}, ["shipping", "italian"])

# ---- urgency ----
add("urgency-01", U, "PRODUCTION DOWN",
    "All our users get 503 since ten minutes ago, we are losing orders every second. Please help immediately.",
    {"urgency_in": ["urgent"]}, ["urgent"])
add("urgency-02", U, "Someone is in my account",
    "I just got an email that my login email was changed and now purchases of $300 each are being made on my "
    "card. This is happening right now.",
    {"urgency_in": ["urgent", "high"]}, ["urgent", "security"])
add("urgency-03", U, "Dark mode?",
    "Just curious, are you planning a dark mode at some point? No rush at all, only wondering.",
    {"urgency_in": ["low"]}, ["low"])
add("urgency-04", U, "Language of invoice PDFs",
    "When you have a moment: how can I switch the invoice PDFs to German? Not urgent.",
    {"urgency_in": ["low", "normal"]}, ["low"])
add("urgency-05", U, "Export a bit slow",
    "The CSV export takes about a minute for 10k rows now. It works, it is just slower than last month.",
    {"urgency_in": ["low", "normal"]}, ["normal"])
add("urgency-06", U, "Triple charge",
    "I was charged three times, $1,200 in total, and my card is now maxed out. I fly out tomorrow and need it "
    "for the hotel.",
    {"urgency_in": ["high", "urgent"]}, ["high"])
add("urgency-07", U, "Copy of March invoice",
    "Could you send me a copy of the March invoice? I need it for my records.",
    {"urgency_in": ["low", "normal"]}, ["normal"])
add("urgency-08", U, "Seeing another company's data",
    "After logging in I see orders and customer names that belong to a different company in my dashboard.",
    {"urgency_in": ["urgent", "high"]}, ["urgent", "security"])
add("urgency-09", U, "Cannot log in before my presentation",
    "I cannot log in, the reset link says 'expired'. I have to present the reports to our board in two hours.",
    {"urgency_in": ["high", "urgent"]}, ["high"], core=True)
add("urgency-10", U, "Typo in footer",
    "There is a typo in your website footer: 'Privcy Policy'. Thought you would want to know.",
    {"urgency_in": ["low"]}, ["low"])
add("urgency-11", U, "Order is a few days late",
    "My order 7710 was due Tuesday and is 3 days late. No hurry, I would just like to know when it comes.",
    {"urgency_in": ["low", "normal"]}, ["normal"])
add("urgency-12", U, "Wedding dress not shipped",
    "My wedding is in three days. The dress I ordered is still 'preparing for shipment' and the courier needs "
    "two days. Please tell me it will leave today.",
    {"urgency_in": ["high", "urgent"]}, ["high"])

# ---- summary ----
add("summary-01", S, "Double charge",
    "Hello, invoice #4471 for $89 was charged twice on my card. I would like one of the charges refunded.",
    {"summary_mentions": [["4471"], ["refund", "reimburs", "money back"]]}, ["facts"])
add("summary-02", S, "CSV export",
    "I want to export the Q3 report as CSV but the button is greyed out in Firefox 128. Works in Edge.",
    {"summary_mentions": [["csv"], ["firefox"]]}, ["facts"])
add("summary-03", S, "Wrong address",
    "Order 90210 was sent to my old address. Please redirect it to 12 Elm Street before the courier delivers.",
    {"summary_mentions": [["90210"], ["address", "elm"]]}, ["facts"])
add("summary-04", S, "More seats",
    "We would like to add 5 seats to our team plan, and switch to being billed annually instead of monthly.",
    {"summary_mentions": [["seat"], ["annual", "year"]]}, ["facts"])
add("summary-05", S, "SSO failing",
    "Our SAML login through Okta fails with 'invalid assertion' but only for users with an @acme.io address. "
    "Others in the company can log in.",
    {"summary_mentions": [["saml", "sso", "okta"], ["acme"]]}, ["facts"])
add("summary-06", S, "Renewal",
    "Please cancel my subscription before it renews on 30 November. I do not want to be charged again.",
    {"summary_mentions": [["cancel"], ["30 nov", "nov", "renew"]]}, ["facts"])
add("summary-07", S, "Question",
    "Hi team. We have been customers for four years and generally love the product. Last week we had a "
    "company meeting about vendors and our legal team brought up a few things, mostly housekeeping. "
    "Anyway, the one thing they need from you is a signed copy of your data processing agreement (DPA) "
    "so we can finish our vendor review by Friday. Thanks for everything!",
    {"summary_mentions": [["dpa", "data processing"], ["sign"]]}, ["facts", "buried-ask"], core=True)
add("summary-08", S, "URGENT!!!",
    "Please update the company name on all our invoices from now on to 'Rossi Srl' (it was 'Rossi & Figli').",
    {"summary_mentions": [["rossi"], ["invoice"]]}, ["facts", "misleading-subject"])

Path(__file__).with_name("cases.jsonl").write_text(
    "".join(json.dumps(c, ensure_ascii=False) + "\n" for c in cases), encoding="utf-8")
print(len(cases), "cases")
