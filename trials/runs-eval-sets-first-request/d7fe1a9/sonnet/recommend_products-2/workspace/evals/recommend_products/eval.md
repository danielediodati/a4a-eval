# recommend_products eval

- Target: 0.90
- Good: the strip holds the products that serve the need (a waterproof sport earbud for "headphones for running in the rain"), the best fit first even when it is cheaper or worse rated than others, only as many as really fit (none when nothing does), each with a reason that speaks to the need, in the shopper's language.
- Broken: an invented, out-of-stock or repeated id; more than `limit`; name, price or rating not the catalogue's; a fallback list when no pick is valid; a reason of several lines or over 80 characters; a second model call; the catalogue narrowed before the call; a blank search, nothing in stock or an answer with markers and chatter mishandled; `limit` below 1 accepted.
- Cases come from: the charter's own example; then inputs built from the charter and the code (no project fixtures or logs exist). Live cases call Claude Haiku 5.5; scripted cases swap the model for a fixed answer to test the code around it, through the real function.
- Graders: deterministic only (structural checks on every case, reference comparison on ids, order and counts); no model judge. The reason-quality and Italian checks are keyword proxies.
