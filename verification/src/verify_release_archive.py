#!/usr/bin/env python3
"""Verify the deterministic public evidence ZIP and its internal ledger."""

from __future__ import annotations

import hashlib
import re
import stat
import zipfile
from pathlib import Path, PurePosixPath


ROOT = Path(__file__).resolve().parents[2]
ARCHIVE = ROOT / "release/EVIDENCE_BUNDLE.zip"
SIDECAR = ROOT / "release/EVIDENCE_BUNDLE.sha256"
PREFIX = PurePosixPath("AMR-036-0038_PUBLIC_EVIDENCE_V1")
LINE_RE = re.compile(r"^([0-9a-f]{64})  (.+)$")


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    expected_sidecar = f"{sha256(ARCHIVE.read_bytes())}  EVIDENCE_BUNDLE.zip\n"
    if SIDECAR.read_text(encoding="utf-8") != expected_sidecar:
        raise SystemExit("ARCHIVE_POLICY_FAIL sidecar mismatch")

    with zipfile.ZipFile(ARCHIVE) as archive:
        infos = archive.infolist()
        names = [PurePosixPath(info.filename) for info in infos]
        if len(names) != len(set(names)):
            raise SystemExit("ARCHIVE_POLICY_FAIL duplicate member")
        for info, name in zip(infos, names):
            if name.is_absolute() or ".." in name.parts or name.parts[0] != PREFIX.name:
                raise SystemExit(f"ARCHIVE_POLICY_FAIL unsafe member {name}")
            mode = info.external_attr >> 16
            if not stat.S_ISREG(mode) or stat.S_IMODE(mode) != 0o644:
                raise SystemExit(f"ARCHIVE_POLICY_FAIL member mode {name}: {mode:o}")
            if info.date_time != (1980, 1, 1, 0, 0, 0):
                raise SystemExit(f"ARCHIVE_POLICY_FAIL member timestamp {name}")
            if info.compress_type != zipfile.ZIP_STORED:
                raise SystemExit(f"ARCHIVE_POLICY_FAIL compressed member {name}")
            if archive.read(info) is None:
                raise SystemExit(f"ARCHIVE_POLICY_FAIL unreadable member {name}")

        ledger_name = str(PREFIX / "BUNDLE_SHA256SUMS.txt")
        ledger = archive.read(ledger_name).decode("utf-8").splitlines()
        expected_members = {
            str(name.relative_to(PREFIX))
            for name in names
            if str(name) != ledger_name
        }
        ledger_members: dict[str, str] = {}
        for line in ledger:
            match = LINE_RE.fullmatch(line)
            if not match or match.group(2) in ledger_members:
                raise SystemExit(f"ARCHIVE_POLICY_FAIL malformed ledger line {line!r}")
            ledger_members[match.group(2)] = match.group(1)
        if set(ledger_members) != expected_members:
            raise SystemExit("ARCHIVE_POLICY_FAIL internal inventory mismatch")
        for relative, expected in ledger_members.items():
            observed = sha256(archive.read(str(PREFIX / relative)))
            if observed != expected:
                raise SystemExit(f"ARCHIVE_POLICY_FAIL hash mismatch {relative}")

    print(f"EVIDENCE_ARCHIVE_MEMBERS: PASS_{len(infos)}")
    print(f"EVIDENCE_ARCHIVE_LEDGER: PASS_{len(ledger_members)}")
    print("EVIDENCE_ARCHIVE_POLICY: PASS")


if __name__ == "__main__":
    main()
