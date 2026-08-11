#!/usr/bin/env python3
"""Verify the exact, read-only, fail-closed workflow surface."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {
    ".github/workflows/verify.yml",
    ".github/workflows/pdf.yml",
    ".github/workflows/lean.yml",
}
USE_RE = re.compile(r"^\s*uses:\s*([^\s]+)\s*(?:#.*)?$", re.MULTILINE)
PIN_RE = re.compile(r"^[^@]+@[0-9a-f]{40}$")


def main() -> None:
    observed = {
        path.relative_to(ROOT).as_posix()
        for path in (ROOT / ".github/workflows").glob("*.y*ml")
    }
    if observed != EXPECTED:
        raise SystemExit(
            f"WORKFLOW_POLICY_FAIL inventory expected={sorted(EXPECTED)} "
            f"observed={sorted(observed)}"
        )

    action_count = 0
    for relative in sorted(EXPECTED):
        text = (ROOT / relative).read_text(encoding="utf-8")
        if "permissions:\n  contents: read" not in text:
            raise SystemExit(f"WORKFLOW_POLICY_FAIL {relative}: permissions")
        if "persist-credentials: false" not in text:
            raise SystemExit(f"WORKFLOW_POLICY_FAIL {relative}: checkout credentials")
        if "timeout-minutes:" not in text:
            raise SystemExit(f"WORKFLOW_POLICY_FAIL {relative}: timeout")
        if "runs-on: ubuntu-24.04" not in text:
            raise SystemExit(f"WORKFLOW_POLICY_FAIL {relative}: runner not pinned")
        for forbidden in ("secrets.", "paths:", "paths-ignore:", "write-all"):
            if forbidden in text:
                raise SystemExit(
                    f"WORKFLOW_POLICY_FAIL {relative}: forbidden token {forbidden}"
                )
        uses = USE_RE.findall(text)
        if not uses:
            raise SystemExit(f"WORKFLOW_POLICY_FAIL {relative}: no actions")
        for action in uses:
            if not PIN_RE.fullmatch(action):
                raise SystemExit(
                    f"WORKFLOW_POLICY_FAIL {relative}: unpinned action {action}"
                )
            action_count += 1

    print(f"WORKFLOW_INVENTORY: PASS_{len(observed)}")
    print(f"WORKFLOW_ACTION_PINS: PASS_{action_count}")
    print("WORKFLOW_POLICY: PASS")


if __name__ == "__main__":
    main()
