#!/bin/sh
# CI rule: every pull request must add a line to CHANGELOG.md.
set -eu
base=${GITHUB_BASE_REF:-main}
git fetch -q origin "$base"
if git diff --name-only "origin/$base...HEAD" | grep -qx CHANGELOG.md; then
  echo "CHANGELOG.md updated"
else
  echo "error: CHANGELOG.md must be updated in every pull request" >&2
  exit 1
fi
