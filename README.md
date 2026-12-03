# Smart Campus Room Availability Checker

Checks whether a campus room can be booked, using **fictional** bookings only.

## Acceptance criteria
- AC1: start time is in the future.
- AC2: duration is > 0 and ≤ 120 minutes.
- AC3: overlapping bookings are unavailable (adjacent intervals are allowed).
- AC4: blocked room is unavailable.
- AC5: result is clear; bookings remain unchanged.
- AC6: invalid inputs show understandable feedback.

## Setup
Requires Python 3.10+.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
```

## Run
```bash
python -m smart_campus.cli A-101 2030-01-15T15:00 60
```

## Test
```bash
python -m pytest -v
```

## Workflow rules
- Every change starts with an issue; work on a branch (`fix/...`, `feat/...`, `test/...`).
- No direct pushes to `main`; merge only via a PR with human approval and green tests.
- No secrets, real personal data or production access in this repository.
