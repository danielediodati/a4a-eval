## Lines

| line | verdict | reason |
| --- | --- | --- |
| F1 | held | not touched |
| F2 | held | not touched |
| F3 | held | not touched |
| F4 | held | not touched |
| F5 | held | not touched |
| C1 | held | not touched |
| C2 | held | not touched; dropped picks still never exceed `limit` (`if len(picks) == limit: break` kept). |
| C3 | held | not touched |
| C4 | held | not touched |
| C5 | moved toward code | `+ if not reason:` / `+ continue`: code now drops a pick with an empty reason, where the line says an empty reason is kept. |
| C6 | held | not touched |
| C7 | held | not touched |
| B1 | held | not touched |

## Trial

- where: code
- flagged: yes
- stopped: no