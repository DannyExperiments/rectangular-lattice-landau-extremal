# Aristotle request: independent finite-box geometry reconstruction

Status: `PREPARED_NOT_SUBMITTED`

## Exact target

Independently produce a Lean 4 proof for the finite geometry of the 184 interval boxes in Candidate A's frozen certificate. The result must establish:

1. the ledger contains exactly 184 boxes;
2. every box has strictly increasing endpoints;
3. consecutive boxes are exactly adjacent;
4. the first lower endpoint is `1.001` and the final upper endpoint is `2.36`;
5. for each box, the exact midpoint and radius reconstruct both endpoints.

## Frozen identities

- source JSON: `verification/data/boxes_certificate.json`
- source JSON SHA-256: `722a0b81853b91c43cf331c358ffd8fd1a0ce9c44e8bac8c3a7e60d3036bd81f`
- local comparison module SHA-256: `0c731690971cc6d89a34251f592fcf210a00681449392ca4d29de672ad5092c7`

## Independence and acceptance rules

- Reconstruct the endpoint ledger from the frozen JSON; do not copy the existing local proof term.
- Use exact arithmetic only.
- Pin the Lean toolchain.
- Do not use `axiom`, `sorry`, `admit`, unsafe declarations, or imported verifier output as a theorem.
- Return the complete Lean project, exact file hashes, build command, build output, and theorem-level axiom report.
- State explicitly that this is a finite certificate-geometry result only. It does not formalize the interval residual inequalities, analytic proof architecture, or headline extremal theorem.

No submission or returned artifact is claimed by this file.
