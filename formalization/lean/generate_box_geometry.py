#!/usr/bin/env python3
"""Generate the exact Lean finite-box geometry certificate from frozen JSON."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
SOURCE = ROOT / "verification/data/boxes_certificate.json"
OUTPUT = HERE / "AMR036BoxGeometry.lean"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def split_decimal(raw: str) -> tuple[str, str]:
    if raw.startswith("-"):
        raise ValueError("only nonnegative endpoints are supported")
    whole, dot, fractional = raw.partition(".")
    if not whole.isdigit() or (dot and not fractional.isdigit()):
        raise ValueError(f"invalid decimal endpoint: {raw!r}")
    return whole, fractional


def scaled_integer(raw: str, precision: int) -> int:
    whole, fractional = split_decimal(raw)
    if len(fractional) > precision:
        raise ValueError("precision truncation would occur")
    return int(whole + fractional.ljust(precision, "0"))


def main() -> int:
    payload = json.loads(SOURCE.read_text(encoding="utf-8"))
    boxes = payload.get("boxes")
    if not isinstance(boxes, list) or len(boxes) != 184:
        raise ValueError("expected exactly 184 certificate boxes")

    endpoints: list[tuple[str, str]] = []
    for index, box in enumerate(boxes):
        try:
            lo = str(box["lo_decimal"])
            hi = str(box["hi_decimal"])
        except (KeyError, TypeError) as exc:
            raise ValueError(f"box {index} lacks exact decimal endpoints") from exc
        split_decimal(lo)
        split_decimal(hi)
        endpoints.append((lo, hi))

    precision = max(
        len(split_decimal(value)[1])
        for pair in endpoints
        for value in pair
    )
    scale = 10**precision
    scaled = [
        (scaled_integer(lo, precision), scaled_integer(hi, precision))
        for lo, hi in endpoints
    ]

    if endpoints[0][0] != "1.001" or endpoints[-1][1] != "2.36":
        raise ValueError("frozen global endpoints drifted")
    for index, (lo, hi) in enumerate(scaled):
        if not lo < hi:
            raise ValueError(f"box {index} is empty or reversed")
        if index and scaled[index - 1][1] != lo:
            raise ValueError(f"box chain is not contiguous at index {index}")

    first_lo = scaled[0][0]
    last_hi = scaled[-1][1]
    lines = [
        "-- This file is generated deterministically by generate_box_geometry.py.",
        f"-- Source SHA-256: {sha256(SOURCE)}",
        f"-- Common decimal scale: 10^{precision}",
        "",
        "/-!",
        "# Exact finite geometry for Candidate A's 184 interval boxes",
        "",
        "This module kernel-checks only the finite endpoint ledger: the exact box",
        "count, strict nonemptiness, adjacency, global endpoints, and the exact",
        "midpoint/radius identities. It does not formalize the analytic reduction,",
        "interval transcendental estimates, or the headline extremal theorem.",
        "-/",
        "",
        "namespace AMR036",
        "",
        "set_option maxRecDepth 100000",
        "set_option maxHeartbeats 0",
        "",
        f"def decimalScale : Nat := {scale}",
        "",
        "def boxes : List (Nat × Nat) := [",
    ]
    lines.extend(f"  ({lo}, {hi})," for lo, hi in scaled)
    lines.extend(
        [
            "]",
            "",
            "def boxNonempty (box : Nat × Nat) : Bool := box.1 < box.2",
            "",
            "def contiguousNonempty : List (Nat × Nat) → Bool",
            "  | [] => true",
            "  | [box] => boxNonempty box",
            "  | box :: next :: rest =>",
            "      boxNonempty box && box.2 == next.1 &&",
            "        contiguousNonempty (next :: rest)",
            "",
            "/-- Twice the exact midpoint, represented at `decimalScale`. -/",
            "def midpoint2 (box : Nat × Nat) : Nat := box.1 + box.2",
            "",
            "/-- Twice the exact radius, represented at `decimalScale`. -/",
            "def radius2 (box : Nat × Nat) : Nat := box.2 - box.1",
            "",
            "def midpointRadiusExact (box : Nat × Nat) : Bool :=",
            "  midpoint2 box - radius2 box == 2 * box.1 &&",
            "    midpoint2 box + radius2 box == 2 * box.2",
            "",
            "theorem certificate_box_count : boxes.length = 184 := by decide",
            "",
            "theorem certificate_boxes_contiguous_nonempty :",
            "    contiguousNonempty boxes := by decide",
            "",
            "theorem certificate_global_endpoints :",
            f"    boxes.head? = some ({first_lo}, boxes.head!.2) ∧",
            f"      boxes.getLast? = some (boxes.getLast!.1, {last_hi}) := by decide",
            "",
            "theorem certificate_midpoint_radius_exact :",
            "    boxes.all midpointRadiusExact := by decide",
            "",
            "end AMR036",
            "",
        ]
    )
    OUTPUT.write_bytes("\n".join(lines).encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
