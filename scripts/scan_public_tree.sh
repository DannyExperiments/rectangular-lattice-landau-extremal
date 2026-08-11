#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo_root"

patterns=(
  '/Users/'
  '/private/var/folders/'
  'chatgpt\.com/(c|share)/'
  'chat\.openai\.com/(c|share)/'
  'sandbox:/mnt/data'
  'file://'
  '-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----'
  'gh[pousr]_[A-Za-z0-9]+'
  'github_pat_[A-Za-z0-9_]+'
  'sk-[A-Za-z0-9_-]{16,}'
  '[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}'
  'citeturn'
)

for pattern in "${patterns[@]}"; do
  if grep -RInE \
      --exclude='SHA256SUMS.txt' \
      --exclude='scan_public_tree.sh' \
      --exclude-dir='.git' \
      -- "$pattern" .; then
    echo "public-tree scan: FAIL pattern=$pattern" >&2
    exit 1
  fi
done

if find . -type l -not -path './.git/*' -print -quit | grep -q .; then
  echo "public-tree scan: FAIL symlink present" >&2
  exit 1
fi
if find . -type f -not -path './.git/*' \( -name '.DS_Store' -o -name '*.pyc' -o -name '*.pyo' -o -path '*/__pycache__/*' -o -path '*/.lake/*' \) -print -quit | grep -q .; then
  echo "public-tree scan: FAIL generated/cache file present" >&2
  exit 1
fi

echo "public-tree scan: PASS"
