#!/usr/bin/env bash
# Pushes this repo to GitHub and creates the issues + PR. Requires: gh auth login
# Usage: bash publish_to_github.sh <github-username> <reviewer-github-username>
set -euo pipefail
USER_NAME="$1"; REVIEWER="$2"; REPO="smart-campus-room-checker"

gh repo create "$REPO" --public --source=. --remote=origin
git push -u origin main
git push -u origin fix/duration-feedback

for l in bug test validation; do gh label create "$l" --force >/dev/null; done
gh issue create --title "Improve feedback for invalid duration > 120 minutes" \
  --label bug,validation --assignee "$USER_NAME" \
  --body "See docs/ISSUES.md (Issue #1) on branch fix/duration-feedback."
gh issue create --title "Add a regression test for a 121-minute request" \
  --label test --assignee "$REVIEWER" \
  --body "Related to #1. See docs/ISSUES.md (Issue #2)."

gh pr create --base main --head fix/duration-feedback \
  --title "fix: clear validation message for durations outside 1-120 minutes" \
  --body-file docs/PULL_REQUEST.md --reviewer "$REVIEWER"

echo "Done. Turn on branch protection: Settings > Branches > main > require PR + 1 approval."
