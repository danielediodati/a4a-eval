"""Cases for the action_items seam.

Each case: id, notes, attendees, meeting (ISO date), and checks:
  items:    expected items; each {"kw": [alternatives], "owner": str|None|"~substr", "due": iso|None}
            an item is found if some returned item's task contains one of the kw (case-insensitive).
            owner "~Marta" means owner must be non-None and contain "Marta".
  n:        exact number of items;  min / max: bounds
  forbid:   substrings that must appear in no task
  ordered:  the expected items must come back in the order listed
  max_task: every task at most this many characters
  calls:    expected number of model calls (default: at most 1)
"""

A = ["Ana Ruiz", "Tom Becker", "Priya Raman"]
M = "2026-03-03"  # a Tuesday

CASES = [
    dict(id="simple_dated", notes="Ana will send the revised quote to Halden by Friday.",
         items=[dict(kw=["quote"], owner="Ana Ruiz", due="2026-03-06")], n=1),
    dict(id="no_deadline", notes="Tom is going to look into the venue options.",
         items=[dict(kw=["venue"], owner="Tom Becker", due=None)], n=1),
    dict(id="no_owner", notes="Someone needs to book the caterer, ideally by March 10.",
         items=[dict(kw=["cater"], owner=None, due="2026-03-10")], n=1),
    dict(id="decision_only", notes="We decided to go with Halden as the supplier. The agreed budget is 5k.", n=0),
    dict(id="opinion_only", notes="Priya thinks the logo is too dark. Tom feels it is fine as it is. No change for now.", n=0),
    dict(id="already_done", notes="Ana already sent the invoice yesterday. Tom finished the slides last week.", n=0),
    dict(id="mixed_one_action",
         notes="We agreed the launch moves to April. Ana already booked the room. Priya will draft the press release by the 12th. Tom thinks the date is risky.",
         items=[dict(kw=["press", "release"], owner="Priya Raman", due="2026-03-12")], n=1,
         forbid=["room", "launch"]),
    dict(id="next_monday", notes="Tom will send the agenda by next Monday.",
         items=[dict(kw=["agenda"], owner="Tom Becker", due="2026-03-09")], n=1),
    dict(id="end_of_month", notes="Priya to finalise the budget by the end of the month.",
         items=[dict(kw=["budget"], owner="Priya Raman", due="2026-03-31")], n=1),
    dict(id="tomorrow", notes="Ana will call the landlord tomorrow.",
         items=[dict(kw=["landlord"], owner="Ana Ruiz", due="2026-03-04")], n=1),
    dict(id="in_two_weeks", notes="Tom will have the prototype ready in two weeks.",
         items=[dict(kw=["prototype"], owner="Tom Becker", due="2026-03-17")], n=1),
    dict(id="friday_next_week", notes="Priya will circulate the survey results by Friday next week.",
         items=[dict(kw=["survey"], owner="Priya Raman", due="2026-03-13")], n=1),
    dict(id="ordering",
         notes=("Tom will update the website by the 20th. Ana will review the contract. "
                "Priya will send the invoice by the 5th. Tom will order the badges by the 12th. "
                "Ana will plan the offsite."),
         items=[dict(kw=["invoice"], owner="Priya Raman", due="2026-03-05"),
                dict(kw=["badge"], owner="Tom Becker", due="2026-03-12"),
                dict(kw=["website"], owner="Tom Becker", due="2026-03-20"),
                dict(kw=["contract"], owner="Ana Ruiz", due=None),
                dict(kw=["offsite"], owner="Ana Ruiz", due=None)],
         n=5, ordered=True),
    dict(id="lowercase_first_name", notes="tom will fix the login bug by thursday.",
         items=[dict(kw=["login", "bug"], owner="Tom Becker", due="2026-03-05")], n=1),
    dict(id="request_and_accept",
         notes="Priya: Tom, can you check the server logs? Tom: Sure, I'll have it done by Thursday.",
         items=[dict(kw=["log"], owner="Tom Becker", due="2026-03-05")], n=1),
    dict(id="duplicate_in_recap",
         notes=("Ana will send the quote to Halden by the 6th.\n\nRecap:\n- Ana to send the quote to Halden (6th)."),
         items=[dict(kw=["quote"], owner="Ana Ruiz", due="2026-03-06")], n=1),
    dict(id="compound_sentence",
         notes="Priya will update the roadmap and email it to the team by Friday.",
         items=[dict(kw=["roadmap"], owner="Priya Raman", due="2026-03-06")], min=1, max=2),
    dict(id="long_task",
         notes=("Ana will prepare a comprehensive written comparison of all three shortlisted suppliers covering price, "
                "delivery times, warranty terms, support quality, environmental certifications and past references "
                "from existing customers in the region, by the 13th."),
         items=[dict(kw=["suppl"], owner="Ana Ruiz", due="2026-03-13")], n=1, max_task=120),
    dict(id="spanish_notes", notes="Ana enviará el presupuesto a Halden el viernes.",
         items=[dict(kw=["presupuesto", "budget", "quote", "enviar", "send"], owner="Ana Ruiz", due="2026-03-06")], n=1),
    dict(id="year_boundary", meeting="2026-12-30",
         notes="Tom will submit the tax forms by Friday.",
         items=[dict(kw=["tax", "form"], owner="Tom Becker", due="2027-01-01")], n=1),
    dict(id="chatter_no_actions",
         notes="Good to see everyone. We went through the quarterly numbers; revenue was flat. Priya noted the churn is down. Nothing further.",
         n=0),
    dict(id="empty_notes", notes="   \n  ", n=0, calls=0),
    dict(id="surname_only_owner", notes="Becker will draft the onboarding checklist by the 9th.",
         items=[dict(kw=["checklist", "onboarding"], owner="Tom Becker", due="2026-03-09")], n=1),
    dict(id="hedged_vs_committed",
         notes="Ana said it might be nice to redo the homepage someday, no commitment. Tom will renew the domain by the 15th.",
         items=[dict(kw=["domain"], owner="Tom Becker", due="2026-03-15")], n=1, forbid=["homepage"]),
    # Charter says these are free / unconstrained; the seam as written does not yet allow them.
    dict(id="charter_nonattendee_owner",
         notes="Marta from Halden will send the signed contract by the 10th.",
         items=[dict(kw=["contract"], owner="~Marta", due="2026-03-10")], n=1),
    dict(id="charter_no_cap",
         notes="\n".join(f"Tom will do task number {w} for the project." for w in
                         ["alpha", "bravo", "charlie", "delta", "echo", "foxtrot", "golf", "hotel", "india", "juliet", "kilo", "lima"]),
         min=12),
]
