#!/usr/bin/env python3
"""Verify the curated public Candidate-A certificate and frozen replay."""

from __future__ import annotations

import hashlib
import json
import re
from decimal import Decimal, Inexact, ROUND_HALF_EVEN, Rounded, localcontext
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]

EXPECTED_HASHES = {
    "verification/src/verify_candidate_a.py":
        "1f7fb0d868fff16d677047ddcece5accd77be29dfbd0bab77c9cedef62e68a93",
    "verification/data/boxes_certificate.json":
        "722a0b81853b91c43cf331c358ffd8fd1a0ce9c44e8bac8c3a7e60d3036bd81f",
    "verification/data/local_certificate.json":
        "971a08170d823e8991eddb6b0fe36b17675793b9cebca6e45801515517400f0f",
    "verification/logs/EXPECTED_OUTPUT.txt":
        "ff28d5b87c4151ded3ba40b32929101b02606a702c2546452b9a515b893b3981",
    "verification/logs/REPLAY_STDOUT.txt":
        "45d3d712c84f5bef38cddbcb5fce0f04bb00d4bc01da79ec390eca82af75ab08",
    "verification/logs/REPLAY_STDERR.txt":
        "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
    "verification/logs/REPLAY_EXIT_CODE.txt":
        "9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa",
    "verification/logs/REPLAY_ACTUAL.txt":
        "45d3d712c84f5bef38cddbcb5fce0f04bb00d4bc01da79ec390eca82af75ab08",
}

REQUIRED_MARKERS = (
    "MPMATH_VERSION: 1.3.0",
    "IV_DPS: 50",
    "DECIMAL_CONTEXT: precision=100 rounding=ROUND_HALF_EVEN traps=Inexact,Rounded",
    "LOCAL_CERTIFICATE: PASS",
    "OUTER_CONSTANTS: PASS",
    "BOX_RADIUS_COVERAGE: PASS (184/184)",
    "HORIZONTAL_BOX_CHECKS: PASS (184/184)",
    "VERTICAL_BOX_CHECKS: PASS (184/184)",
    "GLOBAL_BOX_CERTIFICATE: PASS",
    "FULL_INTERVAL_COVERED: t in [1, infinity), with equality only at t=1",
    "VERIFICATION_RESULT: PASS",
)


class VerificationError(RuntimeError):
    pass


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def verify_hashes() -> None:
    for relative, expected in EXPECTED_HASHES.items():
        path = ROOT / relative
        if not path.is_file():
            raise VerificationError(f"missing public evidence file: {relative}")
        observed = sha256(path)
        if observed != expected:
            raise VerificationError(
                f"public evidence hash mismatch for {relative}: {observed}"
            )


def verify_geometry() -> None:
    local = json.loads(
        (ROOT / "verification/data/local_certificate.json").read_text(
            encoding="utf-8"
        )
    )
    if local.get("M") != 14:
        raise VerificationError("local certificate degree is not 14")

    data = json.loads(
        (ROOT / "verification/data/boxes_certificate.json").read_text(
            encoding="utf-8"
        )
    )
    boxes = data.get("boxes")
    if data.get("degree") != 24 or not isinstance(boxes, list) or len(boxes) != 184:
        raise VerificationError("global certificate is not degree 24 with 184 boxes")
    if boxes[0].get("lo_decimal") != "1.001":
        raise VerificationError("first box does not start at 1.001")
    if boxes[-1].get("hi_decimal") != "2.36":
        raise VerificationError("last box does not end at 2.36")

    for index, box in enumerate(boxes):
        lo_text = box.get("lo_decimal")
        hi_text = box.get("hi_decimal")
        if not isinstance(lo_text, str) or not isinstance(hi_text, str):
            raise VerificationError(f"non-string endpoint at box {index}")
        if index and boxes[index - 1].get("hi_decimal") != lo_text:
            raise VerificationError(f"coverage gap before box {index}")
        lo = Decimal(lo_text)
        hi = Decimal(hi_text)
        if not (lo.is_finite() and hi.is_finite() and lo < hi):
            raise VerificationError(f"invalid endpoints at box {index}")
        with localcontext() as context:
            context.prec = 100
            context.rounding = ROUND_HALF_EVEN
            context.traps[Inexact] = True
            context.traps[Rounded] = True
            midpoint = (lo + hi) / Decimal(2)
            radius = max(midpoint - lo, hi - midpoint)
        lo_q = Fraction(lo)
        hi_q = Fraction(hi)
        midpoint_q = Fraction(midpoint)
        radius_q = Fraction(radius)
        if radius_q < max(midpoint_q - lo_q, hi_q - midpoint_q):
            raise VerificationError(f"radius undercoverage at box {index}")
        if midpoint_q - radius_q > lo_q or midpoint_q + radius_q < hi_q:
            raise VerificationError(f"endpoint containment failure at box {index}")


def parse_positive_interval(text: str, label: str) -> tuple[Decimal, Decimal]:
    match = re.search(
        rf"^{re.escape(label)}: \[([^,]+), ([^\]]+)\]$",
        text,
        flags=re.MULTILINE,
    )
    if not match:
        raise VerificationError(f"missing or malformed {label}")
    lo = Decimal(match.group(1))
    hi = Decimal(match.group(2))
    if not (lo.is_finite() and hi.is_finite() and Decimal(0) < lo <= hi):
        raise VerificationError(f"nonpositive interval for {label}")
    return lo, hi


def verify_replay() -> tuple[Decimal, Decimal]:
    log_dir = ROOT / "verification/logs"
    stdout = (log_dir / "REPLAY_STDOUT.txt").read_bytes()
    stderr = (log_dir / "REPLAY_STDERR.txt").read_bytes()
    actual = (log_dir / "REPLAY_ACTUAL.txt").read_bytes()
    exit_code = (log_dir / "REPLAY_EXIT_CODE.txt").read_bytes()
    if exit_code != b"0\n" or stderr or actual != stdout + stderr:
        raise VerificationError("frozen replay capture tuple is inconsistent")

    text = stdout.decode("utf-8")
    expected = (log_dir / "EXPECTED_OUTPUT.txt").read_text(encoding="utf-8")
    for marker in REQUIRED_MARKERS:
        if text.count(marker) != 1:
            raise VerificationError(f"replay marker count mismatch: {marker}")
        if marker not in expected:
            raise VerificationError(f"expected-output contract omits: {marker}")
    if text.rstrip().splitlines()[-1] != "VERIFICATION_RESULT: PASS":
        raise VerificationError("replay does not terminate in PASS")
    for marker in (
        '"box_count": 184',
        '"box_radius_coverage_count": 184',
        '"horizontal_box_check_count": 184',
        '"vertical_box_check_count": 184',
    ):
        if text.count(marker) != 1:
            raise VerificationError(f"replay count field mismatch: {marker}")

    horizontal = parse_positive_interval(text, "MINIMUM_REPAIRED_HORIZONTAL_MARGIN")
    vertical = parse_positive_interval(text, "MINIMUM_REPAIRED_VERTICAL_MARGIN")
    return horizontal[0], vertical[0]


def main() -> None:
    verify_hashes()
    verify_geometry()
    horizontal, vertical = verify_replay()
    print("PUBLIC_EVIDENCE_HASHES: PASS")
    print("STATIC_BOX_GEOMETRY: PASS_184_OF_184")
    print("PRESERVED_REPLAY: PASS_184_OF_184")
    print(f"MINIMUM_HORIZONTAL_MARGIN_LOWER: {horizontal}")
    print(f"MINIMUM_VERTICAL_MARGIN_LOWER: {vertical}")
    print("PUBLIC_CANDIDATE_A_EVIDENCE: PASS")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"PUBLIC_CANDIDATE_A_EVIDENCE: FAIL: {exc}")
        raise
