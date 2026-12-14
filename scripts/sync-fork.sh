#!/usr/bin/env bash
# Sync this fork's branch with its upstream (parent) repository.
# Usage: scripts/sync-fork.sh [owner/fork-repo] [branch]
# Needs: gh CLI signed in (locally) or GH_TOKEN set (in GitHub Actions).
set -euo pipefail

REPO="${1:-${GITHUB_REPOSITORY:-gcoderbh/nb3-pixel-character-craft}}"
BRANCH="${2:-main}"

echo "==> Syncing ${REPO}@${BRANCH} with upstream..."
if gh repo sync "${REPO}" --branch "${BRANCH}"; then
  echo "==> Sync done."
else
  echo "::warning::Normal sync failed (fork has diverged or conflicts). Trying merge-upstream API..."
  gh api -X POST "repos/${REPO}/merge-upstream" -f branch="${BRANCH}" \
    || { echo "::error::Could not sync automatically. Resolve conflicts by hand."; exit 1; }
fi

gh api "repos/${REPO}/commits/${BRANCH}" --jq '"==> Latest commit: \(.sha[0:7]) \(.commit.message | split("\n")[0])"'
