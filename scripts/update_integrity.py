#!/usr/bin/env python3
"""Regenerate MANIFEST.md and the root SHA-256 ledger deterministically."""

from __future__ import annotations

import hashlib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "MANIFEST.md"
LEDGER = ROOT / "SHA256SUMS.txt"


def digest(path: Path) -> str:
    result = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            result.update(block)
    return result.hexdigest()


def public_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        relative = path.relative_to(ROOT)
        if ".git" in relative.parts or not path.is_file():
            continue
        if path.is_symlink() or "__pycache__" in relative.parts or ".lake" in relative.parts:
            raise SystemExit(f"refusing generated/symlink path: {relative.as_posix()}")
        files.append(path)
    return sorted(files, key=lambda item: item.relative_to(ROOT).as_posix())


def write_manifest(paths: list[str]) -> None:
    lines = [
        "# Public release manifest",
        "",
        "Generated from the clean-history sanitized public candidate. Raw/private evidence is excluded.",
        "",
    ]
    lines.extend(f"- `{name}`" for name in paths)
    lines.extend(
        [
            "",
            "`SHA256SUMS.txt` hashes every regular file except itself. The deterministic",
            "evidence archive has its own internal manifest and checksum ledger.",
            "",
        ]
    )
    MANIFEST.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    existing = [
        path.relative_to(ROOT).as_posix()
        for path in public_files()
        if path not in {MANIFEST, LEDGER}
    ]
    paths = sorted([*existing, "MANIFEST.md", "SHA256SUMS.txt"])
    write_manifest(paths)
    files = [path for path in public_files() if path != LEDGER]
    LEDGER.write_text(
        "".join(
            f"{digest(path)}  {path.relative_to(ROOT).as_posix()}\n"
            for path in files
        ),
        encoding="utf-8",
    )
    print(f"MANIFEST_FILES: {len(paths)}")
    print(f"CHECKSUMMED_FILES: {len(files)}")


if __name__ == "__main__":
    main()
