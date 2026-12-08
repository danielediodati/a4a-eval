# recommend_products eval

- Target: 0.90

- Good: the model links the shopper's need to products that do what the need asks, orders them for that search (not by rating or price), picks only what fits, and writes reasons that say how each product meets the need, addressed to the shopper.
- Broken: a pick that does not fit, a pick added to fill the strip, a fallback list for an unrelated search, a reason that says nothing about the need or speaks about customers, a second model call.
- Cases come from: the charter and seam.py; test.py's catalogue is the base catalogue. No traces or user examples exist yet.
