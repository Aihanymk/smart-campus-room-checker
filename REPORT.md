# Software Engineering — Practice work #13: Team Workflow and Collaboration

**Student:** `<Surname Name>` · **Group:** `<Student A — author>`, `<Student B — reviewer>` · **Class:** `<day, time>`
**AI tool:** Claude (Anthropic), model Claude Opus 5.5, claude.ai

## 1. Repository and commits
- **Repository:** `smart-campus-room-checker` — `https://github.com/<user>/smart-campus-room-checker`
- **Baseline commit (main):** `8eba3e7` — chore: baseline Smart Campus room checker with README, .gitignore and tests
- **Feature branch:** `fix/duration-feedback`
  - `bfb065b` — fix: explain duration limits in validation message (closes #1)
  - `75a93de` — test: add regression tests for 121/120/0-minute durations (closes #2)
  - `3dd28ba` — docs: issues, PR description, review log, agent task plan and test evidence
- **Final commit (main after merge):** `<fill in after human approval and merge>`

`.gitignore` verified: `__pycache__/`, `.pytest_cache/`, `.venv/`, `.env*`, keys are ignored (`git status --ignored` shows caches as `!!`).

## 2. Issues (full text: `docs/ISSUES.md`)
| # | Title | Owner | Labels | Acceptance criteria (short) |
|---|---|---|---|---|
| 1 | Improve feedback for invalid duration > 120 | Student A | bug, validation | 121 → message shows "121 minutes" + 120 limit; 120 still allowed; booking logic and data unchanged |
| 2 | Add regression test for 121 minutes | Student B | test | Tests for 121/120/0; fail on baseline, pass after fix; full suite green |

Linked: #2 depends on #1. Both linked to PR #3.

## 3. Branch, PR and human review
- PR #3 `fix/duration-feedback → main`, description: `docs/PULL_REQUEST.md`.
- Human review: `docs/HUMAN_REVIEW.md` + screenshots of the GitHub PR conversation. Author does not self-approve.

## 4. Test table
Command: `python -m pytest -v` (fixed `now` = 2030-01-15 08:00; fictional bookings: A-101 09:00–10:00 and 13:00–14:30, B-202 11:00–12:00, C-303 blocked).

| ID | Case | AC | Expected | Observed before fix | Observed after fix | Status |
|---|---|---|---|---|---|---|
| T1 | Duration 0 min | AC2, AC6 | Unavailable, explains min 1 minute | Unavailable, "Invalid duration." (vague) | Unavailable, "Invalid duration: 0 minutes. Duration must be at least 1 minute." | Pass |
| T2 | Duration 120 min | AC2 | Available 15:00–17:00 | Available 15:00–17:00 | Available 15:00–17:00 | Pass |
| T3 | Duration 121 min | AC2, AC6 | Unavailable, shows 121 and 120 limit | Unavailable, "Invalid duration." (vague) | Unavailable, "Invalid duration: 121 minutes. Maximum booking length is 120 minutes; …" | Pass |
| T4 | Duration −5 min | AC2 | Unavailable | Unavailable | Unavailable | Pass |
| T5 | Non-integer 60.5 | AC6 | Unavailable, "whole number of minutes" | Unavailable, "Invalid duration." | Unavailable, "Invalid duration: enter a whole number of minutes." | Pass |
| T6 | Overlap A-101 09:30 | AC3 | Unavailable, overlaps 09:00–10:00 | Unavailable | Unavailable | Pass |
| T7 | Blocked room C-303 | AC4 | Unavailable, blocked | Unavailable | Unavailable | Pass |
| T8 | Adjacent A-101 10:00–11:00 and 12:00–13:00 | AC3 | Available | Available | Available | Pass |
| T9 | Start in the past | AC1 | Unavailable, "future" | Unavailable | Unavailable | Pass |
| T10 | Bookings unchanged after checks | AC5 | `FICTIONAL_BOOKINGS` equal before/after | Equal | Equal | Pass |

Totals: baseline **11 passed**; after fix **15 passed, 0 failed**. New regression tests on baseline code: **3 failed, 1 passed** (the 120-boundary test passes on both, as expected).
Raw output: `evidence/01_baseline_tests.txt`, `02_before_cli.txt`, `03_regression_vs_baseline.txt`, `04_after_tests.txt`, `05_after_cli.txt`.

## 5. AI review log and background-agent safeguards
- AI review (security / performance / tests, read-only): `docs/AI_REVIEW_LOG.md` — 8 findings: 2 confirmed OK, 2 confirmed low follow-ups, 2 unsupported (rejected after checking), 2 unverified (one forwarded to the human reviewer).
- Background-agent plan for Issue #2: `docs/BACKGROUND_AGENT_TASK.md` — allowed files/commands, sandbox, no secrets, no production, no direct push/merge to main, human approval and rollback by `git revert`.

## 6. Evidence matrix
| Issue | Branch | Commits | PR | Reviewer | Test result | Merge status |
|---|---|---|---|---|---|---|
| #1 | fix/duration-feedback | bfb065b | #3 | Student B | 15/15 pass | `<Open / Merged — fill in>` |
| #2 | fix/duration-feedback | 75a93de | #3 | Student B | new tests fail on baseline, pass after fix | `<Open / Merged — fill in>` |

Review decision checklist: issue linked ✔ · focused diff, no secrets ✔ · tests pass ✔ · reviewer questions answered `<fill>` · human approval `<fill>`. If any gate fails → **NO MERGE**, PR stays open with the blocker documented.

## 7. Reflection
The issue-first workflow kept the change small: writing acceptance criteria before coding made it clear that only the message should change, so the 120-minute rule, booking logic and fictional data were left untouched (`data.py` diff is empty). Writing the regression test as a separate issue showed a real gap: the old tests only checked that 121 was *rejected*, not *what the user sees*, so the vague message could have returned silently; the new tests fail on the old code, which proves they guard the behavior. The AI review was useful as a checklist but not as an authority — two of its claims (format injection, changed 120 boundary) were false once checked against the code and tests, and two others could not be verified. Requiring a human reviewer and branch protection prevents any single person or agent from pushing an unchecked change to `main`.
