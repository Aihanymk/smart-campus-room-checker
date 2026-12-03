# PR #3 — fix: clear validation message for durations outside 1–120 minutes

**Branch:** `fix/duration-feedback` → `main`
**Closes:** #1, #2
**Author:** `<Student A>` · **Reviewer:** `<Student B>` (author must not self-approve)

## Problem
A 121-minute request returned only `Invalid duration.` — the user could not tell what was wrong (AC6).

## Changes
| File | Change |
|---|---|
| `smart_campus/checker.py` | Split the duration check into "≤ 0" and "> 120" branches with specific messages; non-integer input gets its own message. Limits and booking logic unchanged. |
| `tests/test_checker.py` | 4 new tests: 121-minute message, 120-minute boundary, 0-minute message, non-integer input. |

Not changed: `smart_campus/data.py` (fictional bookings), overlap/blocked-room logic, CLI.

## Before / after
| Input | Before | After |
|---|---|---|
| 121 min | `UNAVAILABLE: Invalid duration.` | `UNAVAILABLE: Invalid duration: 121 minutes. Maximum booking length is 120 minutes; please choose 120 minutes or less.` |
| 0 min | `UNAVAILABLE: Invalid duration.` | `UNAVAILABLE: Invalid duration: 0 minutes. Duration must be at least 1 minute.` |
| 120 min | `AVAILABLE: Room A-101 is available 15:00-17:00.` | same (unchanged) |

Screenshots: `evidence/02_before_cli.txt` and `evidence/05_after_cli.txt` (attach terminal screenshots here on GitHub).

## Test evidence
- `python -m pytest -v` → **15 passed** (`evidence/04_after_tests.txt`); baseline was 11 passed (`evidence/01_baseline_tests.txt`).
- New tests run against baseline code → 3 failed, 1 passed (`evidence/03_regression_vs_baseline.txt`), so they really detect the old behavior.

## Risks
- Low. Message text changed — any external code matching the exact string `"Invalid duration."` would break (none found in repo).
- Order of checks unchanged: an invalid duration is still reported before a past start time.

## Checklist
- [x] Linked issues · [x] Focused diff · [x] No secrets / no real data · [x] Tests pass
- [ ] Human reviewer approval · [ ] Review comments resolved
