#!/usr/bin/env python3
"""Fail closed on the public theorem, attribution, and release boundaries."""

from __future__ import annotations

import re
from pathlib import Path
from urllib.parse import unquote


ROOT = Path(__file__).resolve().parents[2]


def require(path: str, tokens: tuple[str, ...]) -> None:
    text = (ROOT / path).read_text(encoding="utf-8")
    missing = [token for token in tokens if token not in text]
    if missing:
        raise SystemExit(f"CLAIM_BOUNDARY_FAIL {path}: missing {missing!r}")


def forbid_tree(tokens: tuple[str, ...]) -> None:
    for path in ROOT.rglob("*"):
        if not path.is_file() or ".git" in path.parts:
            continue
        if path.resolve() == Path(__file__).resolve():
            continue
        if path.suffix.lower() not in {"", ".cff", ".md", ".py", ".txt", ".yml", ".yaml"}:
            continue
        text = path.read_text(encoding="utf-8")
        for token in tokens:
            if token in text:
                raise SystemExit(
                    f"CLAIM_BOUNDARY_FAIL {path.relative_to(ROOT)}: forbidden {token!r}"
                )


def verify_local_links() -> int:
    count = 0
    root = ROOT.resolve()
    pattern = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
    for path in sorted(ROOT.rglob("*.md")):
        if ".git" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        for raw in pattern.findall(text):
            target = raw.strip()
            if target.startswith("<") and ">" in target:
                target = target[1:target.index(">")]
            else:
                target = target.split(maxsplit=1)[0]
            if not target or target.startswith(("#", "https://", "http://", "mailto:")):
                continue
            relative = unquote(target.split("#", 1)[0].split("?", 1)[0])
            resolved = (path.parent / relative).resolve()
            try:
                resolved.relative_to(root)
            except ValueError as exc:
                raise SystemExit(
                    f"CLAIM_BOUNDARY_FAIL {path.relative_to(ROOT)}: "
                    f"link escapes repository: {target}"
                ) from exc
            if not resolved.exists():
                raise SystemExit(
                    f"CLAIM_BOUNDARY_FAIL {path.relative_to(ROOT)}: "
                    f"broken local link: {target}"
                )
            count += 1
    return count


def main() -> None:
    require(
        "README.md",
        (
            "fixed cell-diagonal normalization",
            "with equality if and only if",
            "square is the unique",
            "absolute historical priority is not claimed",
            "formalize the analytic reductions or the headline theorem",
            "https://doi.org/10.5281/zenodo.21893919",
            "https://doi.org/10.5281/zenodo.21893918",
        ),
    )
    require(
        "STATUS.md",
        (
            "DANNYEXPERIMENTS_APPROVED",
            "NO_REPOSITORY_WIDE_LICENSE__ALL_RIGHTS_RESERVED",
            "FORMALIZATION_PARTIAL",
            "CLEAN_ROOT_PASS",
            "PASS_EXACT_MAIN",
            "V1_RELEASE_PUBLISHED",
            "DOI_DEPOSITED",
            "PUBLIC_TIMESTAMPED",
            "does not determine the full Landau constant",
        ),
    )
    require(
        "LICENSE_STATUS.md",
        ("No repository-wide reuse license is granted", "All rights are reserved"),
    )
    require(
        "CITATION.cff",
        (
            'name: "DannyExperiments"',
            "version: 1.0.0",
            "date-released: 2026-08-11",
            'doi: "10.5281/zenodo.21893919"',
            'value: "10.5281/zenodo.21893918"',
        ),
    )
    forbid_tree(
        (
            "AUTHORSHIP_UNRESOLVED",
            "LICENSE_UNRESOLVED",
            "PUBLIC_REDISTRIBUTION_BLOCKED",
            "formally verified headline theorem",
            "definitely new",
            "first ever proof",
        )
    )

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    visible = re.sub(r"<!--.*?-->", "", readme, flags=re.DOTALL)
    expected_badges = (
        "actions/workflows/verify.yml/badge.svg?branch=main",
        "actions/workflows/pdf.yml/badge.svg?branch=main",
        "actions/workflows/lean.yml/badge.svg?branch=main",
        "img.shields.io/badge/DOI-10.5281%2Fzenodo.21893918-blue.svg",
    )
    for badge in expected_badges:
        if visible.count(badge) != 1:
            raise SystemExit(
                f"CLAIM_BOUNDARY_FAIL authorized badge count for {badge!r}"
            )
        visible = visible.replace(badge, "", 1)
    if "badge.svg" in visible or "<img" in visible.lower():
        raise SystemExit("CLAIM_BOUNDARY_FAIL unauthorized active badge")
    for stale in (
        "PENDING_HUMAN_VISIBILITY_APPROVAL",
        "CLEAN_ROOT_REQUIRED",
        "Activate only after the corresponding workflows pass on public `main`",
        "V1_RELEASE_AUTHORIZED__PUBLICATION_PENDING",
        "immutable Version 1.0.0 release is the next gate",
    ):
        if stale in readme or stale in (ROOT / "STATUS.md").read_text(encoding="utf-8"):
            raise SystemExit(f"CLAIM_BOUNDARY_FAIL stale public-state token {stale!r}")
    citation = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    if citation.count('doi: "10.5281/zenodo.21893919"') != 2:
        raise SystemExit(
            "CLAIM_BOUNDARY_FAIL CITATION.cff must give the version DOI at "
            "root and preferred citation"
        )
    link_count = verify_local_links()
    print(f"LOCAL_MARKDOWN_LINKS: PASS_{link_count}")
    print("CLAIM_BOUNDARIES: PASS")


if __name__ == "__main__":
    main()
