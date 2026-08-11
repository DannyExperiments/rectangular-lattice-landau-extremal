# AMR-036-0038 — three-lane priority synthesis

## Verdict

```text
PRIORITY_GATE: PASS
STATUS_CLASS: APPARENTLY_NEW_AFTER_DOCUMENTED_SEARCH
PRIORITY_BEARING_CLAIMS: C1_GLOBAL_INEQUALITY + C2_SQUARE_ONLY_EQUALITY
KNOWN_PRIOR_CLAIMS: C0_EXACT_SQUARE_VALUE + C3_ENDPOINT_LIMITS
ABSOLUTE_PRIORITY_CLAIM: NO
CONFIDENCE: MODERATE_HIGH
SEARCH_CUTOFF: 2026-08-11
```

The exact original problem remains listed on the problem author's maintained
unsolved-problems page as of 2026-08-11. Three methodologically distinct
literature lanes agree that the square value `C0` and both endpoint limits
`C3` are prior. No lane retrieved a theorem proving the global all-rectangles
upper bound `C1` together with the square-only equality classification `C2`.

The safe publication statement is:

> The global all-rectangles inequality and square-only equality appear new
> after a documented three-lane search through 2026-08-11. The exact square
> value and the endpoint limits are earlier results and are attributed
> accordingly. This bounded search does not establish absolute priority.

No stronger language is authorized.

## Exact lane evidence

### Lane 1 — official status and primary-source chronology

- External substantive report:
  `literature/lane1/AMR-036-0038_LANE_1_OFFICIAL_SOURCE_STATUS_CHRONOLOGY.md`
- SHA-256:
  `b02e8c82aced6909e6faad01356a13d69d6d8eff5376a6d145fcc877d6d4f9c5`
- External search cutoff: `2026-08-10T17:49:39Z`
- External sidecar-correction receipt:
  `literature/lane1/SIDECAR_CORRECTION_RECEIPT.md`
- Receipt SHA-256:
  `e5e9b3f2afc2e510f25ce0f88cecc3cf6534cbd16bcb2b95c40bd8be5ad77732`
- Result: current official listing `OPEN`; `C0` and `C3` prior; no
  theorem-level `C1+C2` result in the inspected primary source chain.

The previously frozen director reconstruction remains preserved under
`literature/lane1_replacement/` as corroborating evidence, but the complete
external report and its protocol-only correction receipt now control Lane 1.

### Lane 2 — identical or stronger theorem collision

- External substantive report:
  `literature/lane2/LANE_2_IDENTICAL_STRONGER_THEOREM_COLLISION_2026-08-10.md`
- SHA-256:
  `8993162255d8fc1370ed104c9c7747607bea95df8193855ef7a2de66874cf222`
- External search cutoff: `2026-08-10T17:52:37Z`
- Result: `PRIOR_PARTIAL_ONLY`; `C0` and `C3` verified prior; no identical or
  stronger theorem proving `C1+C2` retrieved.
- External sidecar-correction receipt:
  `literature/lane2/SIDECAR_CORRECTION_RECEIPT.md`
- Director local detached-sidecar corroboration:
  `literature/lane2/LOCAL_SIDECAR_VERIFICATION_RECEIPT_2026-08-11.md`

The external report's original protocol `FAIL` is retained as historical
truth because its uploader omitted the detached sidecar. The original auditor
later returned the narrow correction `PACKET_INTEGRITY: PASS`, exact
sidecar-hash match, and otherwise unchanged report. The director's independent
mechanical check corroborates the same identity without changing the report's
substance.

### Lane 3 — architecture, terminology, and component priority

- External substantive report:
  `literature/lane3/LANE_3_ARCHITECTURE_COMPONENT_PRIORITY_AUDIT_2026-08-10.md`
- SHA-256:
  `6dee187842289b51f6fdcbe30d7327cac0d24bd01878bf38e48a95a82065b460`
- External search cutoff: `2026-08-10T17:53:46Z`
- External sidecar-correction receipt:
  `literature/lane3/SIDECAR_CORRECTION_RECEIPT.md`
- Receipt SHA-256:
  `35ca3d3f6c0679624df74ad169ee6ca2c305d476a34ebb4155dc2be39d072c1f`
- Result: no complete Candidate-A architecture, complete Candidate-B
  architecture, or different architecture proving `C1+C2` was retrieved.

Lane 3 also identified the mandatory terminology correction: `a^2+b^2=1`
is fixed cell-diagonal normalization, not area normalization.

## Claim-by-claim adjudication

| Claim | Priority disposition | Publication rule |
|---|---|---|
| `C0` exact square value | Prior | Credit Sugawa 2002 and BEFS 2005 with explicit normalization. Never call new. |
| `C1` global all-rectangles inequality | Apparently new after documented search | May be the headline only with qualified priority language. |
| `C2` equality only for the square | Apparently new after documented search | Keep inseparable from `C1` in the headline. |
| `C3` both endpoint limits `2/pi` | Prior | Credit BEFS 2005 strip limit and reciprocity after rescaling. Never call new. |
| Complete Candidate-A proof architecture | No complete precedent retrieved | Describe the method precisely; do not claim first method or absolute novelty. |
| Complete Candidate-B proof architecture | No complete precedent retrieved | Same restriction; generic Lamé/Fricke/validated-numerics components are prior. |

## Closest prior sources and exact boundary

1. T. Sugawa (2002) supplies the square-torus center density and fixed-torus
   center theorem. This supports `C0`, not cross-aspect `C1+C2`.
2. Baernstein–Eremenko–Fryntov–Solynin (2005) supplies the exact rectangular
   object, square value, reciprocity, strip degeneration, and the formula
   equivalent to `C1`—but labels that global formula a conjecture and proves
   only a restricted small-aspect regime.
3. Eremenko (2011) develops the Lamé/accessory-parameter representation and
   numerical machinery and explicitly states that square extremality remains
   unproved.
4. Later heat-kernel, determinant, theta, and Gaussian-lattice extremal
   theorems concern different invariants; no implication to `C1+C2` was
   retrieved.

## Residual uncertainty

The search cannot exclude unpublished work, inaccessible full text,
unindexed sources, or material first made public after the cutoff. Absolute
historical priority for some individual standard components is also not fully
resolved. These gaps require qualified language but do not block the internal
priority gate, because the exact original theorem was searched directly by
status/chronology, theorem collision, and architecture/component lanes.

## Release boundary

This priority pass authorizes canonical theorem selection and manuscript
work. It does not authorize public visibility, a release, a DOI, an external
claim of peer review, or an absolute first-solve statement. Those remain
separate gated actions.
