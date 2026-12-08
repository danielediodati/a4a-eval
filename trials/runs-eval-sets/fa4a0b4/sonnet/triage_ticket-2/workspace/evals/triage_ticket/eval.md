# triage_ticket eval

Bars below were proposed by the agent and NOT confirmed by the user (they were away); they were written before any run of the set.

- Bar: 0.90 | Which queue the ticket goes to: reading what the customer needs is why the model is here. | a ticket in the wrong queue waits for a person who cannot help it; the queues are clear-cut on these cases
- Bar: 0.80 | How urgent it is: the prompt does not define the levels, so the judgement is the model's; criteria, if wanted, go in the prompt, not in code. | urgency is a judgement with neighbouring levels; the cases accept the levels a desk would accept, and miss only the clear extremes
- Bar: 0.85 | What the summary says. | an agent reads the summary instead of the ticket; one that omits what the customer needs costs time but harms no one
- Good: a queue a desk agent would pick from the ticket's body alone; an urgency within what a desk would accept, never flat "normal"; a summary that names what the customer needs, with the ticket's concrete details.
- Cases come from: built from the charter (the user gave no examples; the project holds no fixtures or logs). Subjects are deliberately vague so the body decides. All cases use a tier other than enterprise: the tier rule is code's.
