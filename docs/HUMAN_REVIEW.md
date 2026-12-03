# Human code review — PR #3

> ⚠️ This file is a template. The reviewer (a teammate, not the author) must do the review **on GitHub** and
> fill the fields below with what really happened. Do not invent results.

**Reviewer:** `<Student B>` · **Author:** `<Student A>` · **Date:** `____`

## Checklist
- [ ] Correctness: change satisfies Issue #1 acceptance criteria
- [ ] Tests: existing + new tests pass locally (`python -m pytest -v`)
- [ ] Security: no secrets, no unsafe input handling, no extra permissions
- [ ] Maintainability: small diff, clear names, README still correct
- [ ] Booking logic and `data.py` unchanged

## Suggested substantive comments (reviewer may use or replace)
1. `checker.py` — "The 121 and 0 messages repeat `Invalid duration: {n} minutes.` Could we build the prefix once to avoid the two messages drifting apart?"
2. `test_checker.py` — "If both the duration is 121 and the start time is in the past, which message does the user see? Please add a test or document the order of checks." (links to AI finding #7)
3. `cli.py` — "Non-integer input like `60.5` is handled in the CLI, not in the checker. Is there a test for the CLI message?" (AI finding #5)

## Author responses
| Comment | Response | Commit |
|---|---|---|
| 1 | | |
| 2 | | |
| 3 | | |

## Decision
- [ ] Approve  - [ ] Request changes  - [ ] Reject
**Justification:** ____
