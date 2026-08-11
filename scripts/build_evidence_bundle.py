#!/usr/bin/env python3
"""Build or check the deterministic sanitized public evidence bundle."""

from __future__ import annotations

import argparse
import hashlib
import io
import zipfile
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "release/EVIDENCE_BUNDLE.zip"
SIDECAR = ROOT / "release/EVIDENCE_BUNDLE.sha256"
ASSET_LEDGER = ROOT / "release/RELEASE_ASSET_SHA256SUMS.txt"
PREFIX = "AMR-036-0038_PUBLIC_EVIDENCE_V1/"
FIXED_TIME = (1980, 1, 1, 0, 0, 0)
FROZEN_BUNDLE_SHA256 = (
    "3fef1e09e3699f21666352f3d48a72d83ef840adc49aa7ac4bba580407e2c669"
)
FROZEN_ASSET_LEDGER_SHA256 = (
    "1a8a4b444f2acc6207a9fad07d179ded8b82abd00f45c2024be78d521ec14c4e"
)

ALLOWLIST = (
    "README.md",
    "STATUS.md",
    "PROBLEM_AND_PROOF.md",
    "CITATION.cff",
    "AI_DISCLOSURE.md",
    "PROVENANCE.md",
    "CLAIMS_EVIDENCE_MATRIX.md",
    "REPRODUCIBILITY.md",
    "LICENSE_STATUS.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "canonical/CANONICAL_THEOREM_AND_SCOPE.md",
    "canonical/CANONICAL_DEPENDENCY_MAP.md",
    "canonical/STAGE3_MANIFEST.md",
    "audits/README.md",
    "audits/public_safe_reports/HOSTILE_STAGE4_FINAL_REAUDIT_2026-08-11.md",
    "audits/public_safe_reports/INDEPENDENT_IMPLICATIONS_AUDIT_2026-08-11.md",
    "audits/public_safe_reports/LANE1_OFFICIAL_SOURCE_STATUS_CHRONOLOGY.md",
    "audits/public_safe_reports/LANE1_SIDECAR_CORRECTION_RECEIPT.md",
    "audits/public_safe_reports/LANE2_IDENTICAL_STRONGER_THEOREM_COLLISION.md",
    "audits/public_safe_reports/LANE2_SIDECAR_CORRECTION_RECEIPT.md",
    "audits/public_safe_reports/LANE3_ARCHITECTURE_COMPONENT_PRIORITY_AUDIT.md",
    "audits/public_safe_reports/LANE3_SIDECAR_CORRECTION_RECEIPT.md",
    "audits/public_safe_reports/Q10_PRIORITY_SYNTHESIS_2026-08-11.md",
    "paper/manuscript.tex",
    "paper/manuscript.pdf",
    "paper/references.bib",
    "paper/BUILD.md",
    "paper/PDF_PREFLIGHT.md",
    "paper/CLAIM_SCOPE_AND_LIMITATIONS.md",
    "paper/MANUSCRIPT_DEPENDENCY_MAP.md",
    "paper/SOURCE_TO_MANUSCRIPT_COMPARISON.md",
    "paper/STAGE4_PROVENANCE.md",
    "verification/README.md",
    "verification/src/verify_candidate_a.py",
    "verification/src/verify_public_evidence.py",
    "verification/src/verify_claim_boundaries.py",
    "verification/data/boxes_certificate.json",
    "verification/data/local_certificate.json",
    "verification/logs/EXPECTED_OUTPUT.txt",
    "verification/logs/REPLAY_STDOUT.txt",
    "verification/logs/REPLAY_STDERR.txt",
    "verification/logs/REPLAY_EXIT_CODE.txt",
    "verification/logs/REPLAY_ACTUAL.txt",
    "verification/logs/README.md",
    "formalization/README.md",
    "formalization/lean/README.md",
    "formalization/lean/AMR036BoxGeometry.lean",
    "formalization/lean/Axioms.lean",
    "formalization/lean/LEAN_AXIOMS.txt",
    "formalization/lean/generate_box_geometry.py",
    "formalization/lean/lake-manifest.json",
    "formalization/lean/lakefile.toml",
    "formalization/lean/lean-toolchain",
    "formalization/aristotle/README.md",
    "formalization/aristotle/REQUEST.md",
    "release/README.md",
    "release/HUMAN_RELEASE_CHECKLIST.md",
    "release/RELEASE_NOTES_v1.0.0.md",
)


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def replay_readme() -> bytes:
    return b"""# Replay the public evidence bundle

This deterministic archive contains no raw chat transcript, private receipt,
local path, credential, or third-party source PDF. After extraction, enter the
AMR-036-0038_PUBLIC_EVIDENCE_V1 directory and run:

```bash
shasum -a 256 -c BUNDLE_SHA256SUMS.txt
python3 verification/src/verify_public_evidence.py
python3 verification/src/verify_claim_boundaries.py
```

These checks establish exact archived bytes, finite certificate geometry, and
the frozen replay/claim boundaries. They do not replace mathematical review,
peer review, or a formal proof of the analytic theorem.
"""


def manifest(names: list[str]) -> bytes:
    lines = [
        "# Public evidence bundle manifest",
        "",
        "Bundle ID: `AMR-036-0038_PUBLIC_EVIDENCE_V1`.",
        "",
        "Every member is a regular file with a fixed timestamp and mode.",
        "`BUNDLE_SHA256SUMS.txt` hashes every member except itself.",
        "",
        "## Members",
        "",
    ]
    lines.extend(f"- `{name}`" for name in sorted(names))
    return ("\n".join(lines) + "\n").encode("utf-8")


def build_bytes() -> bytes:
    missing = [name for name in ALLOWLIST if not (ROOT / name).is_file()]
    if missing:
        raise SystemExit("missing bundle members: " + ", ".join(missing))
    payloads = {name: (ROOT / name).read_bytes() for name in ALLOWLIST}
    payloads["REPLAY_README.md"] = replay_readme()
    names = sorted([*payloads, "BUNDLE_MANIFEST.md", "BUNDLE_SHA256SUMS.txt"])
    payloads["BUNDLE_MANIFEST.md"] = manifest(names)
    payloads["BUNDLE_SHA256SUMS.txt"] = "".join(
        f"{sha256(payloads[name])}  {name}\n" for name in sorted(payloads)
    ).encode("utf-8")

    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", compression=zipfile.ZIP_STORED) as archive:
        for name in sorted(payloads):
            info = zipfile.ZipInfo(PREFIX + name, FIXED_TIME)
            info.compress_type = zipfile.ZIP_STORED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, payloads[name])
    return buffer.getvalue()


def sidecar_text(bundle: bytes) -> str:
    return f"{sha256(bundle)}  EVIDENCE_BUNDLE.zip\n"


def asset_ledger_text(bundle: bytes) -> str:
    assets = {
        "rectangular-lattice-landau-extremal-v1.0.0.pdf":
            (ROOT / "paper/manuscript.pdf").read_bytes(),
        "rectangular-lattice-landau-extremal-v1.0.0.tex":
            (ROOT / "paper/manuscript.tex").read_bytes(),
        "references.bib": (ROOT / "paper/references.bib").read_bytes(),
        "CITATION.cff": (ROOT / "CITATION.cff").read_bytes(),
        "rectangular-lattice-landau-extremal-public-evidence-v1.0.0.zip": bundle,
    }
    return "".join(
        f"{sha256(assets[name])}  {name}\n" for name in sorted(assets)
    )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    bundle = build_bytes()
    sidecar = sidecar_text(bundle)
    asset_ledger = asset_ledger_text(bundle)
    if args.check:
        # Version 1.0.0 is immutable. Current-main DOI metadata intentionally
        # differs from the CFF and status files inside the released evidence
        # bundle, so post-release checks pin the published bytes instead of
        # silently rebuilding the archived object.
        if not OUTPUT.is_file() or sha256(OUTPUT.read_bytes()) != FROZEN_BUNDLE_SHA256:
            raise SystemExit("FROZEN_EVIDENCE_BUNDLE_HASH_MISMATCH")
        frozen_sidecar = f"{FROZEN_BUNDLE_SHA256}  EVIDENCE_BUNDLE.zip\n"
        if not SIDECAR.is_file() or SIDECAR.read_text(encoding="utf-8") != frozen_sidecar:
            raise SystemExit("FROZEN_EVIDENCE_BUNDLE_SIDECAR_MISMATCH")
        if (
            not ASSET_LEDGER.is_file()
            or sha256(ASSET_LEDGER.read_bytes()) != FROZEN_ASSET_LEDGER_SHA256
        ):
            raise SystemExit("FROZEN_RELEASE_ASSET_LEDGER_HASH_MISMATCH")
        print("IMMUTABLE_RELEASE_EVIDENCE_BUNDLE: PASS")
        return
    OUTPUT.write_bytes(bundle)
    SIDECAR.write_text(sidecar, encoding="utf-8")
    ASSET_LEDGER.write_text(asset_ledger, encoding="utf-8")
    print(f"WROTE {OUTPUT.relative_to(ROOT)}")
    print(f"SHA256 {sha256(bundle)}")


if __name__ == "__main__":
    main()
