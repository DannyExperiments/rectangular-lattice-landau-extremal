#!/usr/bin/env bash
set -euo pipefail

repo_root="$(cd "$(dirname "$0")/.." && pwd)"
cd "$repo_root"

required=(
  README.md STATUS.md PROBLEM_AND_PROOF.md CITATION.cff AI_DISCLOSURE.md
  PROVENANCE.md CLAIMS_EVIDENCE_MATRIX.md REPRODUCIBILITY.md MANIFEST.md
  SHA256SUMS.txt LICENSE_STATUS.md SECURITY.md CONTRIBUTING.md
  paper/manuscript.tex paper/manuscript.pdf paper/references.bib
  verification/src/verify_candidate_a.py
  verification/src/verify_public_evidence.py
  verification/data/boxes_certificate.json
  verification/data/local_certificate.json
  release/EVIDENCE_BUNDLE.zip release/EVIDENCE_BUNDLE.sha256
  release/RELEASE_ASSET_SHA256SUMS.txt release/RELEASE_NOTES_v1.0.0.md
)

for path in "${required[@]}"; do
  test -f "$path" || { echo "missing required file: $path" >&2; exit 1; }
done

expected_inventory="$(mktemp)"
ledger_inventory="$(mktemp)"
find . -type f -not -path './.git/*' -not -name 'SHA256SUMS.txt' -print \
  | sed 's#^\./##' | LC_ALL=C sort > "$expected_inventory"
cut -c 67- SHA256SUMS.txt | LC_ALL=C sort > "$ledger_inventory"
if ! cmp -s "$expected_inventory" "$ledger_inventory"; then
  echo "public repository verification: FAIL checksum inventory mismatch" >&2
  diff -u "$expected_inventory" "$ledger_inventory" >&2 || true
  exit 1
fi

shasum -a 256 -c SHA256SUMS.txt >/dev/null
python3 -B verification/src/verify_public_evidence.py
python3 -B verification/src/verify_claim_boundaries.py
python3 -B verification/src/verify_workflows.py
python3 -B scripts/build_evidence_bundle.py --check
python3 -B verification/src/verify_release_archive.py
ruby -e 'require "yaml"; Dir[".github/workflows/*.{yml,yaml}"].sort.each { |f| YAML.load_file(f) }; puts "WORKFLOW_YAML: PASS"'
bash scripts/scan_public_tree.sh

echo "public repository verification: PASS"
