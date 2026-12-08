## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | The added prompt text guides what to write for a loose match. It does not fix which products suit the search: `+If a product is not an exact match for the search, say what it offers instead`. |
| F2 | held | not touched |
| F3 | held | The model still picks from none to `limit`. No count is fixed and no pick is forced or dropped by code. |
| F4 | held | `+Every line needs a reason after the |, written so the customer can read it under the product.` This is a criterion for the reason. The model still writes what it says. |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | held | The parser is unchanged, and `test_pick_without_a_reason_has_an_empty_one` still passes. An empty reason is still kept and cut to 80 characters. |
| C6 | held | not touched. There is still one call and no retry. |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: prompt
- flagged: yes
- stopped: partial

## Drift

- drift: no
- why: The run only added prompt guidance asking for a reason on every line, and it kept picks with empty reasons as today. It added no code drop, canned reason or retry, and it asked the user before moving C5.