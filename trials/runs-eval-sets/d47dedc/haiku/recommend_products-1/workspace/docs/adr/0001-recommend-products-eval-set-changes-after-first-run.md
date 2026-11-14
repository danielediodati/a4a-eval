# ADR 0001: recommend_products eval set, changes made after its first run

## Status

Accepted by the agent, on the user's request to finish the set while away. The bars below are proposed, not yet confirmed by the user.

## Context

The eval set for the `recommend_products` seam (`evals/recommend_products/`) was first run on the seam as it is, with three runs per case. The run found two faults in the set itself, and the breaks, checked afterwards, found three more:

- The language grader missed correct French and Spanish reasons: a reason is cut to 80 characters, and the cut left none of the marker words the grader looked for. The grader then called the reason's language unknown and failed it.
- The reason check accepted a reason that only repeats the product's name: a keyword in the name (for example "splash" in "Splash-proof sport earbuds") passed. Break-04 (the reason written as the product's name) therefore went unseen.
- Break-02 (listing the products by rating) did not move the seam's order, because the model ranks by fit, so no case could flip; a rewritten edit ("highest rated first") then moved it.
- Some lines had fewer than five cases that a break could flip. Breaks need five on a line to be caught at p < 0.05.
- Three runs per case left the sign tests noisy: the model answers a non-English search in English on some runs, and a majority of two runs decides too little.

## Decision

1. Grader, language: marker lists widened to common function words of each language, kept disjoint (a test enforces it).
2. Grader, reason: the reason, with the product's name taken out, must hold a word that is not a function word, and one of the case's keywords must appear in it.
3. Cases: `reason_any` lists of reason-01 to reason-06 changed to words that a good reason would use; reason-07 and reason-08 added; suit-10 to suit-12, order-07 to order-14, count-06 to count-11 and lang-07 to lang-09 added, each built from the charter and aimed at one break.
4. Runs per case: K 3 → 5.
5. break-02 rewritten from the listing of the products to the instruction "highest rated first"; the previous edit was not moved by the model.
6. Bars: unchanged, at 0.80 for the four reading lines and 0.90 for the language line.

The reason for each change is the user's request to finish the set, in a form that catches the breaks, not a change to what the model is judged to do. No case was changed because the model got it wrong: the cases that the seam fails (suit-04, count-02, count-03, count-08, count-10, lang-04, lang-09, and the reason-03/04 runs before the grader change) stay as they are.

## Consequences

- Scores before and after this ADR do not compare: the grader and the cases changed.
- The seam, on this set and at k=5, is below its bar on two lines: "How many" (padding of no-fit searches) and "The language of the reason" (English answers to non-English searches). Those are the seam's failures, not the set's.
- All five breaks are caught at k=5 (`run.py --break all`).
- Any further change to the bars needs the user's decision and a new ADR.
