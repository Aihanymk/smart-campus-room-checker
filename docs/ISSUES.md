# Issues (copy into GitHub Issues)

Labels to create: `bug`, `test`, `validation`, `good-first-issue`.
Board (GitHub Projects or simple list): **Todo → In progress → In review → Done**.

---

## Issue #1 — Improve feedback for invalid duration > 120 minutes

**Labels:** `bug`, `validation` · **Owner (author):** `<Student A>` · **Status:** In review (PR #3)
**Related:** #2

### Current behavior
`python -m smart_campus.cli A-101 2030-01-15T15:00 121` prints
`UNAVAILABLE: Invalid duration.` The user is not told what is wrong or what the limit is (violates AC6).

### Expected behavior
The message states the requested duration and the 120-minute maximum, e.g.
`Invalid duration: 121 minutes. Maximum booking length is 120 minutes; please choose 120 minutes or less.`

### Acceptance criteria
- [ ] 121 minutes → unavailable; message contains "121 minutes" and the 120-minute limit (AC2, AC6).
- [ ] 120 minutes is still accepted (boundary unchanged).
- [ ] 0 / negative minutes → unavailable with a message explaining the minimum.
- [ ] Booking decisions (overlap, blocked room, adjacent slots) unchanged (AC3, AC4).
- [ ] Fictional booking data unchanged (AC5).

### Out of scope
Changing the 120-minute rule, booking logic, CLI argument format.

---

## Issue #2 — Add a regression test for a 121-minute request

**Labels:** `test` · **Owner:** `<Student B>` · **Status:** In review (PR #3)
**Related / blocked by:** #1

### Current behavior
Tests check that 121 is *rejected* but not *what message* the user sees, so the vague
message could return without any test failing.

### Expected behavior
An automated test pins the 121-minute message and the 120-minute boundary.

### Acceptance criteria
- [ ] Test for 121 minutes asserts `available is False` and the message text.
- [ ] Test for 120 minutes asserts it is still available.
- [ ] Test for 0 minutes asserts the minimum-duration message.
- [ ] New tests fail on the baseline code and pass after the fix.
- [ ] Full suite passes with `python -m pytest -v`.
