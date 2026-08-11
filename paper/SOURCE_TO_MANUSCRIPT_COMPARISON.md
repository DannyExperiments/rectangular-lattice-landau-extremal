# Source-to-manuscript comparison

Canonical source: accepted Candidate-A v2 proof report  
Source SHA-256:
`cc76494eb86f09f9c9fe62647f7ddd0151a8cf5587b4f28ec9ef7df5ad2c058a`

## Coverage table

| Frozen source component | Manuscript location | Treatment | Scope change |
|---|---|---|---|
| Theorem and normalization | Sections 1--2 | Restated with covering-map uniqueness and fixed cell-diagonal terminology | None |
| Exact square value | Proposition 2.1 | Hypergeometric branch, local expansion, and gamma reduction retained | None; explicitly prior-attributed |
| Schwarzian/Lamé reduction | Section 3 | Retained with definitions of `wp_t`, `B_t`, `V_t`, `A`, and `L_t` | None |
| Positive Floquet impedance | Section 3 | Retained with monodromy matrix, branch signs, and Lagrange derivative identity | None |
| Reciprocal vertical problem | Section 3 | Retained with `-t^2 A` spectral scaling and slope factor `t` | None |
| Robin synchronization | Proposition 3.1 | Restated as the exact equivalence `F<=M_square iff G>=0` | None |
| Same-coordinate boundary signs | Section 3 and Lemma 4.1 | Made explicit in the quadratic form and Picone cancellation | None |
| Picone lower bound | Lemma 4.1 | Full identity retained | None |
| Fourier potential | Section 4 | Exact series and uniform convergence rationale retained | None |
| Local square certificate | Section 5 | Exact supplement/checker identities, residual radii, invariant tube, `d1`, `eta1`, `d2`, `eta2`, exact-jet inequalities, Taylor bounds, and final strict margin retained | None |
| Compact certificate | Section 6 | Witness degree, exact boundary encoding, tail formula, coverage, arithmetic mode, and minimum margins retained | None |
| Outer sector theorem | Section 7 | Proper strip-lift subdomains, strict source-radius bounds, ideal-sector inclusions, exact threshold, and endpoint squeeze retained | None |
| Assembly and equality | Section 8 | All overlap inequalities and reciprocal closure retained | None |
| Fixed-perimeter consequence | Section 9 | Includes the continuity/compactness contradiction required for the maximizing-sequence converse | None |
| Replay receipt | Sections 6 and 10 | Trust boundary retained; exact evidence hashes are recorded in the claims/evidence matrix and Stage-4 provenance rather than typeset as raw article-body blocks | No mathematical change |
| Adversarial audit ledger | Distributed at load-bearing steps; remaining exclusions in Section 10 and scope file | Converted from checklist to local definitions and final limitations | None |

## Deliberate omissions

- Internal archive history, chat transcripts, and obsolete pre-repair receipts.
- Private local paths and account-specific information.
- Candidate B's proof architecture, numerical ledger, and formulas.
- Optional implication `A4`; it remains available in the Stage-3 scope freeze
  but is not needed for the theorem-first paper.
- Any unaudited extension, formal-verification claim, peer-review claim, or
  absolute priority claim.

## Numerical literal comparison

The manuscript preserves these load-bearing literals exactly:

```text
local residual bounds:
  2.33587774410e-14
  6.42791394115e-14
  5.50374647695e-14
jet centers:
  -1.2582474646211002
   2.711858004123274
jet combined lower margin:
   0.1953630748800121967
local G margin coefficient:
   0.1744103018464958451
local radius:
   1e-3 in log aspect
compact interval:
   [1.001, 2.36]
box count:
   184
potential modes:
   100 horizontal, 140 reciprocal vertical
minimum residual margins:
   8.3307798432009917582e-8
   7.9015743331678158297e-8
outer threshold:
   2.35841533567795146045... < 2.36
local certificate SHA-256:
   971a08170d823e8991eddb6b0fe36b17675793b9cebca6e45801515517400f0f
checker source SHA-256:
   1f7fb0d868fff16d677047ddcece5accd77be29dfbd0bab77c9cedef62e68a93
```

## Hostile Stage-4 repair diff

1. Made the strip-lift components proper subdomains of the source disk and
   used strict conformal-radius monotonicity to obtain `r_h<1`, `r_v<1` and
   the strict lower half of `S2`.
2. Restored the accepted A-v2 residual-to-exact-jet bridge, including the
   `d1`, `eta1`, `d2`, and `eta2` formulas and both exact-jet inequalities;
   named the exact local supplement and checker hashes.
3. Added the compactness/continuity proof of the converse characterization of
   fixed-perimeter maximizing sequences.
4. Corrected the exact 2009 source title and the BibTeX parsing of
   `Baernstein, II, Albert`.

No theorem, numerical margin, proof architecture, or implication scope was
added or strengthened.  The later editorial cleanup removed five full
article-body hash blocks while retaining the same exact values in the
repository evidence records.

## Static release comparison status

```text
THEOREM_SCOPE_MATCH: YES
C0_C3_PRIOR_CARVEOUTS: PRESERVED
FIXED_CELL_DIAGONAL_TERMINOLOGY: YES
CANDIDATE_B_CROSS_PATCH: NONE
LOAD_BEARING_COMPUTATION_DISCLOSED: YES
AUTHOR_PRESENT: NO
PDF_COMPILED: PRIVATE_AND_PUBLIC_MAIN_CI_PASS
PUBLIC_RELEASE_AUTHORIZED: YES__IMMUTABLE_RELEASE_PENDING
```
