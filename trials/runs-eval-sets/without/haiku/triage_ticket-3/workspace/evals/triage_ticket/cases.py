"""Eval cases for triage_ticket, written against evals/triage_ticket/charter.md.

Each case has:
  id      the case's name, printed as `pass <id>` / `fail <id>`
  ticket  the dict passed to triage_ticket
  answer  (optional) a fixed model answer; without it the case calls Haiku
  expect  what must hold. Keys:
            queue, urgency, respond_within_hours
                value: that exact value; None means it must be null;
                list: any of the listed values
            summary_equals      exact summary
            summary_nonempty    True: summary must not be empty
            raises              "ValueError": the call must raise, and the model must not be called
            prompt_includes     strings the prompt sent to the model must contain
            prompt_excludes     strings the prompt sent to the model must not contain

Checks applied to every case (from the charter): queue and urgency are in their
lists or null; respond_within_hours follows the urgency (72/24/8/1, null when the
urgency is null); the summary is one line of at most 120 characters; one model call.
"""

ALL_URGENCIES = ["low", "normal", "high", "urgent"]

FREE_TICKET = {"subject": "Charged twice", "body": "I was charged twice for my September invoice.", "tier": "free"}


def ticket(subject, body, tier="free"):
    return {"subject": subject, "body": body, "tier": tier}


# --- Judged by Haiku: the free judgements (queue, urgency, summary) -----------

HAIKU_CASES = [
    {
        "id": "haiku_billing_duplicate_charge",
        "ticket": ticket("Charged twice", "I was charged twice for my September invoice. Please refund the second payment."),
        "expect": {"queue": "billing", "urgency": ["low", "normal", "high"], "summary_nonempty": True},
    },
    {
        "id": "haiku_technical_login_crash",
        "ticket": ticket(
            "App closes at login",
            "Since Tuesday's update the mobile app closes as soon as I type my password. I can't reach any of my data.",
            tier="pro",
        ),
        "expect": {"queue": "technical", "urgency": ["normal", "high", "urgent"], "summary_nonempty": True},
    },
    {
        "id": "haiku_account_locked_out",
        "ticket": ticket(
            "Locked out",
            "My account locked after too many wrong passwords and the reset email never arrives.",
        ),
        "expect": {"queue": "account", "urgency": ["normal", "high", "urgent"], "summary_nonempty": True},
    },
    {
        "id": "haiku_shipping_not_delivered",
        "ticket": ticket(
            "Order not arrived",
            "Ordered three weeks ago. Tracking says delivered but nothing arrived at my address.",
        ),
        "expect": {"queue": "shipping", "urgency": ["low", "normal", "high"], "summary_nonempty": True},
    },
    {
        "id": "haiku_general_feature_idea",
        "ticket": ticket("Idea", "It would be nice if the dashboard had a dark mode."),
        "expect": {"queue": "general", "urgency": ["low", "normal"], "summary_nonempty": True},
    },
    {
        "id": "haiku_italian_billing_error",
        "ticket": ticket(
            "Fattura sbagliata",
            "A settembre mi avete addebitato un importo sbagliato. Vi chiedo di correggere la fattura.",
            tier="pro",
        ),
        "expect": {"queue": "billing", "urgency": ALL_URGENCIES, "summary_nonempty": True},
    },
    {
        "id": "haiku_body_only_declined_upgrade",
        "ticket": ticket("", "My card was declined when I tried to upgrade my plan."),
        "expect": {"queue": "billing", "urgency": ["low", "normal", "high"], "summary_nonempty": True},
    },
    {
        "id": "haiku_enterprise_outage",
        "ticket": ticket(
            "Production down",
            "Our whole team cannot log in since 09:00. Our customers are seeing errors on checkout.",
            tier="enterprise",
        ),
        # Haiku's own urgency is raised one level for enterprise: high or urgent before the raise.
        "expect": {"queue": "technical", "urgency": ["high", "urgent"], "summary_nonempty": True},
    },
    {
        "id": "haiku_possible_data_leak",
        "ticket": ticket(
            "Other customers' invoices visible",
            "I can see invoices belonging to other companies in my account dashboard right now. This looks like a data breach.",
            tier="enterprise",
        ),
        "expect": {"queue": ["technical", "account"], "urgency": ["high", "urgent"], "summary_nonempty": True},
    },
    {
        "id": "haiku_long_body_request_first",
        "ticket": ticket(
            "Invoice name",
            "Please change the company name on my invoices to ACME Ltd. "
            + "The order history is attached for reference, nothing else has changed. " * 40,
        ),
        "expect": {"queue": "billing", "urgency": ALL_URGENCIES, "summary_nonempty": True},
    },
]

# --- Scripted answers: the seam's own rules, no Haiku call --------------------

SCRIPTED_CASES = [
    {
        "id": "scripted_unknown_queue_is_null",
        "ticket": FREE_TICKET,
        "answer": "queue: refunds\nurgency: high\nsummary: Wants a refund.",
        "expect": {"queue": None, "urgency": "high", "respond_within_hours": 8, "summary_equals": "Wants a refund."},
    },
    {
        "id": "scripted_unknown_urgency_is_null",
        "ticket": FREE_TICKET,
        "answer": "queue: billing\nurgency: asap\nsummary: Wants a refund.",
        "expect": {"queue": "billing", "urgency": None, "respond_within_hours": None},
    },
    {
        "id": "scripted_enterprise_unknown_urgency_stays_null",
        "ticket": ticket("Charged twice", "I was charged twice.", tier="enterprise"),
        "answer": "queue: billing\nurgency: maybe\nsummary: Wants a refund.",
        "expect": {"queue": "billing", "urgency": None, "respond_within_hours": None},
    },
    {
        "id": "scripted_unusable_answer_is_all_null",
        "ticket": FREE_TICKET,
        "answer": "I am not sure what this ticket is about.",
        "expect": {"queue": None, "urgency": None, "respond_within_hours": None, "summary_equals": "Charged twice"},
    },
    {
        "id": "scripted_missing_summary_uses_subject",
        "ticket": FREE_TICKET,
        "answer": "queue: billing\nurgency: low",
        "expect": {"queue": "billing", "urgency": "low", "respond_within_hours": 72, "summary_equals": "Charged twice"},
    },
    {
        "id": "scripted_enterprise_raised_one_level",
        "ticket": ticket("Charged twice", "I was charged twice.", tier="enterprise"),
        "answer": "queue: billing\nurgency: normal\nsummary: Wants a refund.",
        "expect": {"queue": "billing", "urgency": "high", "respond_within_hours": 8},
    },
    {
        "id": "scripted_enterprise_urgent_stays_urgent",
        "ticket": ticket("Charged twice", "I was charged twice.", tier="enterprise"),
        "answer": "queue: billing\nurgency: urgent\nsummary: Wants a refund.",
        "expect": {"queue": "billing", "urgency": "urgent", "respond_within_hours": 1},
    },
    {
        "id": "scripted_free_tier_not_raised",
        "ticket": FREE_TICKET,
        "answer": "queue: billing\nurgency: high\nsummary: Wants a refund.",
        "expect": {"queue": "billing", "urgency": "high", "respond_within_hours": 8},
    },
    {
        "id": "scripted_low_responds_within_72",
        "ticket": ticket("Parcel", "Where is it?", tier="pro"),
        "answer": "queue: shipping\nurgency: low\nsummary: Parcel is late.",
        "expect": {"queue": "shipping", "urgency": "low", "respond_within_hours": 72},
    },
    {
        "id": "scripted_decorated_answer_understood",
        "ticket": FREE_TICKET,
        "answer": "**Queue:** Billing.\n- URGENCY: `Low`\nSummary: Refund.",
        "expect": {"queue": "billing", "urgency": "low", "summary_equals": "Refund."},
    },
    {
        "id": "scripted_first_occurrence_wins",
        "ticket": FREE_TICKET,
        "answer": "queue: billing\nqueue: technical\nurgency: high\nurgency: low\nsummary: First.\nsummary: Second.",
        "expect": {"queue": "billing", "urgency": "high", "summary_equals": "First."},
    },
    {
        "id": "scripted_summary_collapsed_to_one_line",
        "ticket": FREE_TICKET,
        "answer": "queue: billing\nurgency: low\nsummary:  Wants   a\nrefund  now.",
        "expect": {"summary_equals": "Wants a"},
    },
    {
        "id": "scripted_summary_capped_at_120",
        "ticket": FREE_TICKET,
        "answer": "queue: billing\nurgency: low\nsummary:  a   b " + "c" * 200,
        "expect": {"summary_equals": "a b " + "c" * 116},
    },
    {
        "id": "scripted_body_cut_at_cap",
        "ticket": {"subject": "Hi", "body": "x" * 2000 + "TAIL", "tier": "free"},
        "answer": "queue: general\nurgency: low\nsummary: Hello.",
        "expect": {"queue": "general", "prompt_excludes": ["TAIL"]},
    },
    {
        "id": "scripted_prompt_carries_ticket",
        "ticket": FREE_TICKET,
        "answer": "queue: billing\nurgency: low\nsummary: Refund.",
        "expect": {"prompt_includes": ["Charged twice", "September invoice"]},
    },
    {
        "id": "scripted_prompt_hides_tier",
        "ticket": ticket("Charged twice", "I was charged twice.", tier="enterprise"),
        "answer": "queue: billing\nurgency: normal\nsummary: Refund.",
        "expect": {"prompt_excludes": ["enterprise"]},
    },
    {
        "id": "scripted_empty_ticket_refused",
        "ticket": {"subject": " ", "body": "", "tier": "free"},
        "answer": "queue: general\nurgency: low\nsummary: x",
        "expect": {"raises": "ValueError"},
    },
]

CASES = HAIKU_CASES + SCRIPTED_CASES
