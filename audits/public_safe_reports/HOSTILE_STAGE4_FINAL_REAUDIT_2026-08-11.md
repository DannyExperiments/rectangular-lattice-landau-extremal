# Hostile Stage-4 final source re-audit

```text
CASE: AMR-036-0038
REAUDIT_DATE: 2026-08-11
REAUDIT_SCOPE: SIX_FROZEN_REPAIRS_PLUS_EXACT_INTEGRITY
NETWORK_USED: NO
COMPILE_ATTEMPTED: NO
MANUSCRIPT_OR_SHARED_STATE_EDITED: NO
VERDICT: PASS
HEADLINE_C1_C2_INVALID_INFERENCE_FOUND: NO
```

## Exact corrected target

```text
paper/manuscript.tex:
3fdfd4bee0a086e54c4faf92b41521f5d8f3947842d7a6532cad90e1c67ab378

paper/references.bib:
81f0b05b1f1b2e24257a9ea77913efb8e0e0cd2981902ae5eb5876a4974dc87a

SOURCE_TO_MANUSCRIPT_COMPARISON.md:
3b3c68ed37e6fc6482cd471985421159c4f0a1a0aae0ffaccd92a194fd9e61b2

CHANGELOG_FROM_CANONICAL_PROOF.md:
c508bc01454dda57521539bfaccc1ae08d3077903830667b2637bf5fdd050253

MANIFEST_2026-08-11.md:
78ba7675acba0040075689daac659f1381831cf8882ab0461e94ee59972a7f1c

SHA256SUMS.txt:
7b15af049c20919d838202ece56a450db9e9f5fea07c3f195ef4cfac833c3b27
```

The corrected package's `SHA256SUMS.txt` verified all nine listed substantive
members.  The inventory contains those nine members plus the checksum ledger,
and contains no symlink.

## Six-defect disposition

| Frozen defect | Corrected location | Re-audit result |
|---|---|---|
| Strict lower half of S2 lacked strict conformal-radius input | `paper/manuscript.tex:545-567`, `614-620`, `672-675` | **PASS.** The strip lifts are now stated to be proper subdomains, strict monotonicity gives `r_h<1` and `r_v<1`, and the scaled strict envelope follows. |
| Residual-to-exact-jet bridge was too compressed | `paper/manuscript.tex:393-454` | **PASS.** The exact supplement and checker identities are given; `r0`, `r1`, `r2`, `d1`, `eta1`, `d2`, `eta2`, both jet traps, positivity requirement, and final margin are explicit. |
| Fixed-perimeter maximizing-sequence converse was omitted | `paper/manuscript.tex:682-693` | **PASS.** The compact subsegment, continuity, and uniform strict-gap contradiction are now written. |
| 2009 source title was wrong | `paper/references.bib:3` | **PASS.** The entry now uses “Find Maximum of One Function of One Variable,” matching the authoritative title in wording. |
| Baernstein suffix used the wrong BibTeX comma order | `paper/references.bib:22` | **PASS.** The entry now uses `Baernstein, II, Albert`. |
| Manifest incorrectly declared the pre-repair source audit passed | `MANIFEST_2026-08-11.md:129-131` | **PASS.** The manifest preserves `REPAIRABLE` for the pre-repair state and records `PASS_AFTER_REPAIR` for the corrected source. |

The local supplement and checker identities stated in the manuscript were
also compared byte-for-byte with the canonical Candidate-A v2 archive:

```text
local_certificate.json:
971a08170d823e8991eddb6b0fe36b17675793b9cebca6e45801515517400f0f

verify.py:
1f7fb0d868fff16d677047ddcece5accd77be29dfbd0bab77c9cedef62e68a93
```

Both manuscript identities match the canonical files exactly.

## Focused regression checks

- Opening and closing brace counts match (`442` each).
- Every `begin` environment has the corresponding `end` count.
- Labels are unique; every `ref` and `eqref` key is defined.
- All four citation keys used in the TeX occur in the bibliography.
- No empty citation/reference, TODO, FIXME, or placeholder was found.
- No author, affiliation, email, private filesystem path, browser/session URL,
  account identifier, credential, secret, or symlink was found.
- The corrected wording retains fixed cell-diagonal terminology, C0/C3 prior
  attribution, bounded-search language for C1/C2, the load-bearing computation
  disclosure, and Candidate-A/Candidate-B separation.
- No theorem, numerical margin, architecture, implication, or exclusion changed
  relative to the canonical mathematical freeze.

## Gate conclusion

The **corrected Stage-4 manuscript source passes the focused hostile source
re-audit**.  This is not a PDF or public-release pass.  TeX compilation,
bibliography/log resolution, PDF reconstruction, page-by-page visual review,
PDF metadata/privacy inspection, authorship approval, sanitized-repository
acceptance, and release authorization remain separate later gates.
