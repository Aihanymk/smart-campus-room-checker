# Background-agent task (hypothetical) — Issue #2

## Task given to the agent
> Add a regression test for a 121-minute booking request (Issue #2) in the Smart Campus Room Availability Checker.
> Work on a new branch `agent/issue-2-regression-121`. Use only fictional test data already in `smart_campus/data.py`.
> Run `python -m pytest -v`. Return: the diff, full test output, and a draft PR description linking #2. Do not merge.

## Boundaries
| Area | Allowed | Forbidden |
|---|---|---|
| Files | read: whole repo; **write: `tests/test_checker.py` only** | editing `smart_campus/*.py`, `data.py`, CI config, `.gitignore`, README |
| Commands | `git checkout -b`, `git add`, `git commit`, `git push origin agent/*`, `python -m pytest`, `pip install -r requirements-dev.txt` | `git push origin main`, `git push --force`, `gh pr merge`, any deploy command, `rm -rf`, `curl` to external hosts |
| Runtime | isolated cloud sandbox / container, 15-minute limit, no outgoing network except package registry | access to production, real booking DB, other repos |
| Secrets | none provided | reading/writing `.env`, tokens, SSH keys; adding credentials to code |
| Data | fictional bookings only | real names, student IDs, real schedules |

## Required output
1. Branch `agent/issue-2-regression-121` pushed.
2. Diff limited to `tests/test_checker.py`.
3. Test log showing new test **fails on main** and **passes** with the fix.
4. Draft PR to `main` with "Closes #2", changed files, test evidence, risks.

## Safeguards / merge gate
- Branch protection on `main`: PR required, 1 human approval, status checks (pytest) must pass, no force-push, agent cannot approve its own PR.
- Agent token has `contents: write` only for `agent/*` branches; no `admin`, no secrets access.
- Human reviewer reads the diff, reruns tests locally, verifies every agent claim against code.

## Human approval and rollback
1. Reviewer checks the diff stays inside allowed files; otherwise **request changes / close PR**.
2. Reviewer reruns `python -m pytest -v` locally and compares with agent log.
3. Approve → squash-merge by a human.
4. Rollback: `git revert <merge-commit>` in a new PR (never force-push main); reopen Issue #2 with the reason.
5. If the agent breaks a boundary: stop the agent, revoke its token, delete its branch, document the incident.
