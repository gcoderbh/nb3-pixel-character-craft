#!/usr/bin/env bash
# Mirror branches from other forks into "<owner>/<branch>" branches of this repo.
# The mirror branch is reset to exactly match theirs (force push), so do not commit on it.
# Usage: scripts/sync-other-forks.sh [list-file]
set -uo pipefail

LIST="${1:-$(dirname "$0")/fork-mirrors.txt}"
REPO_NAME="nb3-pixel-character-craft"
fail=0

while read -r owner branch _; do
  [[ -z "${owner:-}" || "$owner" == \#* ]] && continue
  target="${owner}/${branch}"
  echo "==> Mirroring ${owner}/${REPO_NAME}@${branch} -> ${target}"
  if git fetch --quiet "https://github.com/${owner}/${REPO_NAME}.git" "refs/heads/${branch}" \
     && git push --force origin "FETCH_HEAD:refs/heads/${target}"; then
    echo "    latest: $(git log -1 --format='%h %s' FETCH_HEAD)"
  else
    echo "::warning::Could not mirror ${owner}@${branch} (fork deleted, branch renamed, or it changed .github/workflows)."
    fail=1
  fi
done < "$LIST"

exit $fail
