#!/usr/bin/env bash
set -euo pipefail
if [[ -f automation_state.json ]]; then
  git config user.name 'github-actions[bot]'
  git config user.email '41898282+github-actions[bot]@users.noreply.github.com'
  git add -- automation_state.json
  if ! git diff --cached --quiet; then
    git commit -m "Record platform upload progress [skip ci]"
    gh auth setup-git
    git pull --rebase origin main
    git push origin HEAD:main
  fi
fi
