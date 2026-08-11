# AMR-036-0038 independent implications audit

Date: 2026-08-11  
Audit state: `PASS_WITH_QUALIFIED_CONSEQUENCES`  
Candidate separation: `ENFORCED`  
Network used in this audit: `NO`

## Executive determination

Both accepted proof architectures support the exact original theorem without
borrowing from one another.  The implication audit finds:

- exactly one fully resolved named open problem: the original
  AMR-036-0038 rectangular-lattice center extremal;
- one defensible partial advance toward the broader lattice-restricted
  Landau/Rademacher program, with all nonrectangular shapes and the full
  Landau constant still open;
- twelve theorem-level consequences or proof-soundness propositions after
  eliminating duplicates;
- no second fully resolved named open problem;
- no implication to the full Landau constant, arbitrary Bravais lattices,
  Laplace determinants, heat-kernel extrema, Gaussian lattice sums, or
  Gaussian Gabor-frame conjectures;
- no proof of full aspect-ratio monotonicity, endpoint global minimality,
  uncapped global quadratic stability, or a certificate-free analytic proof.

The mandatory category `NEW_THEOREM` below means only “a complete
theorem-level consequence with no named-problem resolution.”  It is not a
historical novelty or priority claim.  In particular, the square constant and
the endpoint limit `2/pi` are prior mathematics.

## Integrity and frozen inputs

The implications ZIP has SHA-256

```text
77f87ea6b750885258b211cf050c49ce409b0d9e8296ffd5e6906e860710983d
```

and exactly matches its detached sidecar.  `unzip -t`, every entry of its
internal `SHA256SUMS.txt`, and `MANIFEST.json` validation pass.  The exact
prompt SHA-256 is

```text
6ae6cc2048e342330f14bd51e046dd076403b8a42fa26bf97a554e0422590204
```

The mathematical source objects used were:

| Object | SHA-256 |
|---|---|
| Candidate A repaired archive | `38512f9e4eb5d0ea7e2d6d636b83fbae305a8afee5017ef0ac85c7bc162b2ec3` |
| Candidate A repaired proof report | `cc76494eb86f09f9c9fe62647f7ddd0151a8cf5587b4f28ec9ef7df5ad2c058a` |
| Candidate A final adjudication | `ec2a644feb578183cb23250e110f449451e64e393fc661b5e1002b8465de8bae` |
| Candidate A extension report | `8eddd73ac297efd3d465e857e8c74c0be65d3dbeef5c0ca7a4d33b0696d39eef` |
| Candidate B repaired archive | `edb5ee963af0601aed5a809bb97aa63e0795e44b760ae95f43d69d9c228ad980` |
| Candidate B repaired theorem report | `478f62fe0da187c36debc129fda4b576e139476d20b411d03560ee214e77d970` |
| Candidate B final adjudication | `ac3f70ae8743d1e16bd05a57e924e41622ddbb7ab373fc6068bdd169f48eaec2` |
| Candidate B extension report | `4376587d9ee3d791b937d93e901c7ba15739875057bc6f0931157e812fe8beeb` |
| Literature Lane 2 report | `8993162255d8fc1370ed104c9c7747607bea95df8193855ef7a2de66874cf222` |
| Literature Lane 3 report | `6dee187842289b51f6fdcbe30d7327cac0d24bd01878bf38e48a95a82065b460` |

No conversation URL, private receipt URL, credential, personal path, email
address, or unpublished third-party PDF is reproduced here.

## Phase I: dependency re-proof

### Common foundations

| Node | Verdict | Independent reconstruction |
|---|---|---|
| `C0` | `PASS` | Universal-cover uniqueness gives a unique normalized cover after fixing the image of zero and the positive derivative phase.  A target Euclidean similarity changes the derivative by its similarity ratio and phase only. |
| `C1` | `PASS` | If `f` covers the deleted lattice for `(a,b)`, then `s f` covers the lattice for `(sa,sb)` and has derivative `s f'(0)`.  Translation changes neither derivative magnitude nor the center class; rotation changes only phase. |
| `C2` | `PASS` | Multiplication by `it` maps the reciprocal unscaled rectangle to the original rectangle up to a lattice translation.  After the scale factor is restored, `R(a,b)=R(b,a)`, equivalently `F(t)=F(1/t)`. |
| `C3` | `PASS_PRIOR` | The square hypergeometric uniformization gives the unit-square derivative `Gamma(1/4)^2/(2 pi^(3/2))`; scaling by `1/sqrt(2)` gives `M_square`.  This is also prior via Sugawa (2002) and BEFS (2005). |
| `C4` | `PASS` | For the convention `lambda_D(z)=1/(1-|z|^2)`, covering pullback gives `lambda_Omega(f(0)) |f'(0)|=lambda_D(0)=1`.  The curvature `-1` convention doubles the density. |
| `C5` | `PASS` | The horizontal and vertical central-strip lifts have conformal radii `r_h,r_v` satisfying `R r_h=2b/pi` and `R r_v=2a/pi`.  Proper inclusion gives `r_h,r_v<1`, hence the strict lower bound.  The exact ideal-sector inclusions give `r_h>u`, `r_v>1-u`, and `r_h/r_v=b/a`; minimizing `max(1-u,u/t)` gives the strict upper bound. |
| `C6` | `PASS` | The strip bounds squeeze each fixed-diagonal degeneration to `2s/pi`.  Continuity follows independently from the analytic principal branches in each accepted proof and, equivalently, continuous dependence of the normalized hyperbolic metric on the rectangular modulus. |

Consequently `S1` through `S4` have no unproved common dependency.

### Candidate A route

Candidate A is used only for A-surface implications.

| Node | Verdict | Re-proof boundary |
|---|---|---|
| `A-C1` | `PASS` | The cusp Schwarzian has coefficient `wp_t/2`; the real accessory reduction gives `L_t=-d^2/dx^2+V_t`. |
| `A-C2` | `PASS` | On the positive principal Floquet branch, `j_t=sqrt(gamma/beta)` and `(rho^2-1) partial_A j_t=-integral y^2<0`; positivity excludes later Sturm roots. |
| `A-C3` | `PASS` | Reciprocal scaling produces the vertical graph `t^(-1)j_(1/t)(-t^2 A)`.  Opposite strict graph order gives `F(t)<=M_square` iff `G(t)=E_h+t^(-2)E_v>=0`, with simultaneous equality. |
| `A-C4` | `PASS` | The same-coordinate Robin signs cancel in the exact Picone identity; a positive Riccati residual gives a lower bound for the principal Robin eigenvalue. |
| `A-C5` | `PASS` | A finite trigonometric residual is bounded from below by its enclosed constant coefficient minus twice the positive-mode magnitudes and the explicit omitted Fourier tail.  Exact box coverage and outward enclosures make this a parameter-uniform statement, not sampling. |
| `A-C6` | `PASS` | The local Riccati-jet certificate covers `|log t|<=10^-3`; 184 repaired boxes cover `[1.001,2.36]`; the analytic sector comparison covers the outer region.  The overlaps are strict and gap-free. |
| `A-C7` | `PASS` | `C3`, `A-C1` through `A-C6`, reciprocity, and endpoint control assemble into `SC0` with equality only at the square. |

Computational boundary: the repaired A verifier uses Python 3.13.5, exactly
`mpmath 1.3.0`, 50-decimal-digit interval arithmetic, and 100-digit trapped
Decimal geometry.  A fresh independent replay verified exact containment and
both residuals on all `184/184` boxes with strictly positive margins.  The
analytic implication from residual positivity to `SC0` is `A-C3` plus
`A-C4`; the replay does not replace it.

### Candidate B route

Candidate B is used only for B-surface implications.

| Node | Verdict | Re-proof boundary |
|---|---|---|
| `B-C1` | `PASS` | `t=K(1-m)/K(m)` compactifies the rectangular locus, and the rectangular Schwarzian reduces exactly to complementary Jacobi-Lame equations with accessories `C` and `-C`. |
| `B-C2` | `PASS` | The matching equation `F(m,C)=H(m,C)-H(1-m,-C)=0`, strict `F_C>0`, positive principal components, and overlapping tubes select one connected root branch anchored at `(1/2,0)`. |
| `B-C3` | `PASS` | The repaired source proves joint prime-end extension, fixed winding classes, full-side homeomorphisms, boundary degree `+1`, pole exclusion, disk containment, and the degree-one argument-principle bridge before reflecting to the full disk tiling. |
| `B-C4` | `PASS` | The covering derivative is `D=1/(2 sqrt(J))`; implicit differentiation gives the cancellation identity `F_C J'=N` with the certified orientation. |
| `B-C5` | `PASS` | The C11 checker states an IEC-60559 binary64 model, outward `nextafter` endpoints, exact-rational ledger parsing, special-function tail bounds, affine jets, Picard first-exit enclosures, and order-12 interval Taylor remainders. |
| `B-C6` | `PASS` | The exact dyadic ledger contains 663 connected first-derivative rows covering `[9/1024,511/1024]`, one overlapping second-derivative row through `1/2`, unique roots, and strict tube overlaps anchored at the square. |
| `B-C7` | `PASS` | The endpoint envelope supplies strict submaximality without a derivative claim; symmetry and the central sign prove the unique square equality. |
| `B-C8` | `PASS` | `B-C1` through `B-C7` and the exact square value assemble into `SC0` without any Candidate-A lemma. |

Computational boundary: the fresh B replay used Debian 13.3 x86-64,
CPython 3.13.5, GCC 14.2.0, the recorded strict C11 flags, and the system
math library.  It executed all `663/663` rows with empty stderr and strict
margins, including `F_C>0`, root uniqueness, `N<0`, and the square
`J''>0.0755067` enclosure.  The analytic uniformization front end remains
`B-C1` through `B-C4`; the finite certificate does not prove it.

## Phase II: implication classifications

### `P0` — original AMR-036-0038 problem

```text
ITEM_ID: P0
TERMINAL_CATEGORY: FULLY_RESOLVES_NAMED_PROBLEM
CANDIDATE_SURFACE: SHARED, with two separate complete routes
CLAIM_USED: SC0
DEPENDENCY_NODES: C0-C3 plus A-C1:A-C7, or separately C0-C3 plus B-C1:B-C8
DEPENDENCY_REPROOF: PASS by each route; no cross-patching
NAMED_PROBLEM_OR_THEOREM: Eremenko, Find maximum of one function of one variable, 2009
AUTHORITATIVE_SOURCE_CITATION: https://www.math.purdue.edu/~eremenko/dvi/bloch.pdf, p. 1
CURRENT_STATUS_SOURCE_CITATION: https://www.math.purdue.edu/~eremenko/uns1.html, inspected through 2026-08-10 in the frozen literature audit
NORMALIZATION_MAP: identity; a,b>0, a^2+b^2=1, center base point, positive derivative
QUANTIFIER_AND_EQUALITY_CHECK: every 0<a<1; both degenerations; equality iff a=b=1/sqrt(2)
COMPLETE_DERIVATION_OR_FIRST_FAILURE: both accepted routes prove the literal target
RESIDUAL_GAP: none mathematically for the original target; priority, peer review, and release remain separate
CONFIDENCE: HIGH
```

This is the core result, not an additional solve created by the implications
audit.

### `S1` — scale-homogeneous fixed-diagonal form

```text
ITEM_ID: S1
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: SHARED
CLAIM_USED: S1
DEPENDENCY_NODES: SC0, C1
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none
AUTHORITATIVE_SOURCE_CITATION: not applicable
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: s=sqrt(a^2+b^2), (a,b)=s(A,B), A^2+B^2=1
QUANTIFIER_AND_EQUALITY_CHECK: all a,b>0; equality iff a=b
COMPLETE_DERIVATION_OR_FIRST_FAILURE: R(a,b)=s R(A,B)<=s M_square
RESIDUAL_GAP: no assertion for oblique lattices
CONFIDENCE: HIGH
```

### `S2` — strict strip envelope

```text
ITEM_ID: S2
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: SHARED
CLAIM_USED: S2
DEPENDENCY_NODES: C5
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none
AUTHORITATIVE_SOURCE_CITATION: not applicable
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: scale the unscaled t=b/a strip identities by a
QUANTIFIER_AND_EQUALITY_CHECK: all a,b>0; both inequalities strict for every nondegenerate rectangle
COMPLETE_DERIVATION_OR_FIRST_FAILURE: proper strip lifts give R>2 max(a,b)/pi; complementary ideal-sector inclusions give R<2(a+b)/pi
RESIDUAL_GAP: does not imply the interior bound R/sqrt(a^2+b^2)>2/pi
CONFIDENCE: HIGH
```

### `S3` — exact fixed-diagonal degeneration

```text
ITEM_ID: S3
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: SHARED
CLAIM_USED: S3
DEPENDENCY_NODES: S2, C6
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: no second problem; this endpoint result is prior
AUTHORITATIVE_SOURCE_CITATION: BEFS 2005, sections 8-11, https://www.math.purdue.edu/~eremenko/dvi/eto.pdf
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: at fixed s=sqrt(a^2+b^2), squeeze between 2 max(a,b)/pi and 2(a+b)/pi
QUANTIFIER_AND_EQUALITY_CHECK: either side may degenerate; limit is 2s/pi
COMPLETE_DERIVATION_OR_FIRST_FAILURE: squeeze theorem
RESIDUAL_GAP: historical novelty is false; global interior minimality is unproved
CONFIDENCE: HIGH
```

### `S4` — center hyperbolic-density form

```text
ITEM_ID: S4
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: SHARED
CLAIM_USED: S4
DEPENDENCY_NODES: S1, C4
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none beyond the equivalent original problem
AUTHORITATIVE_SOURCE_CITATION: Sugawa 2002 for the density convention and square datum, https://www.cajpn.org/pp01/0102.pdf
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: lambda_D(0)=1 and lambda_Omega(center) R(a,b)=1
QUANTIFIER_AND_EQUALITY_CHECK: all rectangular a,b>0; density minimum iff a=b; curvature -1 doubles lambda
COMPLETE_DERIVATION_OR_FIRST_FAILURE: invert the positive inequality in S1
RESIDUAL_GAP: no base-point optimization and no nonrectangular theorem
CONFIDENCE: HIGH
```

### `A1` — fixed-perimeter extremal

```text
ITEM_ID: A1
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: A_ONLY
CLAIM_USED: A1
DEPENDENCY_NODES: S2, C6
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none retrieved
AUTHORITATIVE_SOURCE_CITATION: not applicable
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: a+b=P
QUANTIFIER_AND_EQUALITY_CHECK: every P>0; supremum 2P/pi is unattained; maximizing iff min(a,b)->0
COMPLETE_DERIVATION_OR_FIRST_FAILURE: S2 gives the strict upper bound and the degenerating squeeze; compact interior slices give necessity
RESIDUAL_GAP: no nondegenerate maximizer
CONFIDENCE: HIGH
```

### `A2` — Euclidean similarity formulation

```text
ITEM_ID: A2
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: A_ONLY
CLAIM_USED: A2
DEPENDENCY_NODES: S1, C1
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none
AUTHORITATIVE_SOURCE_CITATION: not applicable
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: z -> alpha z+beta with alpha nonzero; use |alpha| on derivatives
QUANTIFIER_AND_EQUALITY_CHECK: all translated, rotated, and positively scaled rectangular lattices; equality exactly the square similarity class
COMPLETE_DERIVATION_OR_FIRST_FAILURE: universal-cover covariance under target similarities
RESIDUAL_GAP: excludes shears and oblique Bravais lattices
CONFIDENCE: HIGH
```

### `A3` — qualitative stability away from the square

```text
ITEM_ID: A3
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: A_ONLY
CLAIM_USED: A3
DEPENDENCY_NODES: SC0 via Candidate A, C2, C6
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none
AUTHORITATIVE_SOURCE_CITATION: not applicable
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: t=b/a and F(t)=R(a,b)/sqrt(a^2+b^2)
QUANTIFIER_AND_EQUALITY_CHECK: for each eta>0, all |log t|>=eta including compactified endpoints
COMPLETE_DERIVATION_OR_FIRST_FAILURE: continuity plus unique strict maximum on a compact set gives delta(eta)>0
RESIDUAL_GAP: no explicit formula for delta(eta)
CONFIDENCE: HIGH
```

### `A4` — local nondegenerate quadratic loss

```text
ITEM_ID: A4
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: A_ONLY
CLAIM_USED: A4
DEPENDENCY_NODES: A-C2, A-C3, A-C6
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none
AUTHORITATIVE_SOURCE_CITATION: not applicable
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: t=exp(s), F(t)=R/sqrt(a^2+b^2)
QUANTIFIER_AND_EQUALITY_CHECK: some c>0 and eta_0>0; all |s|<=eta_0
COMPLETE_DERIVATION_OR_FIRST_FAILURE: the A certificate gives G(exp(s))>=c_G s^2; opposite nonzero Floquet slopes force kappa-k>=m G/2; F/M_square=k/kappa and bounded kappa convert this to M_square-F>=c s^2
RESIDUAL_GAP: no audited numerical value of c for the covering derivative
CONFIDENCE: HIGH
```

The key independent step is the factor `1/2`: the uniformizing intersection
lies between the horizontal and vertical threshold roots, so at least one of
its two distances to those roots is at least half their separation `G`.
Uniform nonvanishing of both graph derivatives on a sufficiently small compact
neighborhood then supplies the positive constant.

### `A5` — Fourier-Picone box-certificate proposition

```text
ITEM_ID: A5
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: A_ONLY
CLAIM_USED: A5
DEPENDENCY_NODES: A-C3, A-C4, A-C5
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none
AUTHORITATIVE_SOURCE_CITATION: not applicable
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: one horizontal and one reciprocal-vertical Robin residual on the same t-box
QUANTIFIER_AND_EQUALITY_CHECK: every t in the certified compact interval; strict residual positivity gives strict square submaximality
COMPLETE_DERIVATION_OR_FIRST_FAILURE: Picone gives E_h>A and E_v>-t^2 A; hence G>0; outward coefficient and Fourier-tail bounds are finite sufficient conditions for pointwise positivity
RESIDUAL_GAP: semidecision only; it does not discover witnesses or decide arbitrary inequalities
CONFIDENCE: HIGH
```

### `B1` — certified central monotonicity

```text
ITEM_ID: B1
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: B_ONLY
CLAIM_USED: B1
DEPENDENCY_NODES: B-C4, B-C5, B-C6
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none
AUTHORITATIVE_SOURCE_CITATION: not applicable
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: b/a=K(1-m)/K(m), with t'(m)<0
QUANTIFIER_AND_EQUALITY_CHECK: D'(m)>0 on 9/1024<=m<1/2 and reflected negative sign on 1/2<m<=1015/1024
COMPLETE_DERIVATION_OR_FIRST_FAILURE: F_C>0 and N<0 imply J'<0; D=1/(2 sqrt(J)) implies D'>0
RESIDUAL_GAP: no derivative sign on either endpoint tail
CONFIDENCE: HIGH
```

### `B2` — global capped quadratic stability

```text
ITEM_ID: B2
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: B_ONLY
CLAIM_USED: B2
DEPENDENCY_NODES: B1, B-C6, B-C7
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none
AUTHORITATIVE_SOURCE_CITATION: not applicable
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: eta(m)=min(|m-1/2|,1/1024), D^(-2)=4J
QUANTIFIER_AND_EQUALITY_CHECK: all 0<m<1; equality only at m=1/2
COMPLETE_DERIVATION_OR_FIRST_FAILURE: J''>3/40 integrates to 4(J-J_square)>=(3/20)(m-1/2)^2 near the square; J'<0 propagates the capped value through the middle; the endpoint squared-gap >1/400 dominates q=3/(20*1024^2)
RESIDUAL_GAP: capped at 1/1024; no global uncapped or log-aspect quadratic bound
CONFIDENCE: HIGH
```

The exact rational checks are

```text
5440836798690687 / 72057594037927936 > 3/40,
5842026903003647 / 2305843009213693952 > 1/400,
3 / (20*1024^2) < 1/400.
```

### `B3a` — soundness of the specific proof-carrying certificate

```text
ITEM_ID: B3a
TERMINAL_CATEGORY: NEW_THEOREM
CANDIDATE_SURFACE: B_ONLY
CLAIM_USED: the specific B3 certificate architecture
DEPENDENCY_NODES: B-C5, B-C6
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: none
AUTHORITATIVE_SOURCE_CITATION: not applicable
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: exact dyadic m-boxes and accessory tubes to the sign predicates F_C>0, N<0, J''>0
QUANTIFIER_AND_EQUALITY_CHECK: all 663 first-derivative rows and the complete square row under the recorded arithmetic model
COMPLETE_DERIVATION_OR_FIRST_FAILURE: exact coverage plus interval ODE enclosures proves every row predicate uniformly; replay is a checker for this finite proof object
RESIDUAL_GAP: it excludes the analytic uniformization nodes B-C1 through B-C4 and is conditional on the recorded TCB
CONFIDENCE: HIGH
```

### `B3b` — transfer of the interval-ODE architecture to other problems

```text
ITEM_ID: B3b
TERMINAL_CATEGORY: ANALOGY_ONLY
CANDIDATE_SURFACE: B_ONLY
CLAIM_USED: cross-domain reusability of B3
DEPENDENCY_NODES: B-C5, B-C6
DEPENDENCY_REPROOF: insufficient for a universal transfer theorem
NAMED_PROBLEM_OR_THEOREM: unspecified Lamé, Heun, Hill, or accessory-parameter problems
AUTHORITATIVE_SOURCE_CITATION: none supplying a reduction to this checker
CURRENT_STATUS_SOURCE_CITATION: not applicable
NORMALIZATION_MAP: missing for every proposed external problem
QUANTIFIER_AND_EQUALITY_CHECK: missing
COMPLETE_DERIVATION_OR_FIRST_FAILURE: the first failure is the absence of a source-to-certificate reduction and problem-specific analytic bridge
RESIDUAL_GAP: construct and audit a new reduction, certificate, and TCB for each problem
CONFIDENCE: HIGH
```

### `NP1` — broader Landau/Rademacher lattice program

```text
ITEM_ID: NP1
TERMINAL_CATEGORY: PARTIAL_ADVANCE
CANDIDATE_SURFACE: SHARED
CLAIM_USED: SC0 and S1
DEPENDENCY_NODES: one complete SC0 route, C1
DEPENDENCY_REPROOF: PASS
NAMED_PROBLEM_OR_THEOREM: broader lattice-restricted Landau/Rademacher extremal program
AUTHORITATIVE_SOURCE_CITATION: Eremenko 2011 Introduction, https://www.math.purdue.edu/~eremenko/dvi/lame1.pdf; BEFS 2005 sections 8-11, https://www.math.purdue.edu/~eremenko/dvi/eto.pdf
CURRENT_STATUS_SOURCE_CITATION: Eremenko maintained problems page, https://www.math.purdue.edu/~eremenko/uns1.html, plus the frozen Lane-2 search through 2026-08-10
NORMALIZATION_MAP: restrict the lattice-shape space to rectangular lattices, fix the cell center, and normalize the cell diagonal
QUANTIFIER_AND_EQUALITY_CHECK: complete only on that restricted one-real-parameter family
COMPLETE_DERIVATION_OR_FIRST_FAILURE: Q10 exactly optimizes the entire rectangular-center slice
RESIDUAL_GAP: all nonrectangular lattice shapes, any broader base-point optimization, and the full Landau constant
CONFIDENCE: MODERATE
```

This is partial programmatic progress, not a second full solve.

## Analogy-only and failed implication claims

| Item | Category | First failure or exact boundary |
|---|---|---|
| Full Landau constant | `FAIL` | A theorem on rectangular deleted lattices at the cell center does not quantify over all holomorphic functions, all lattice shapes, or all base points. |
| Arbitrary Bravais-lattice extremal | `FAIL` | Both proofs use rectangular reflections and a one-real-parameter reduction; no shear/oblique parameter is controlled. |
| Global strict monotonicity | `FAIL` | Candidate A proves dominance, not `F'(t)<0`; Candidate B proves a derivative sign only on the central certified range, not the endpoint tails. |
| Endpoint value as global interior infimum | `FAIL` | `S2` yields `F(t)>2 max(1,t)/(pi sqrt(1+t^2))`, which is below `2/pi` for finite nonsquare `t`; the required interior lower bound does not follow. |
| Uncapped global quadratic stability | `FAIL` | Candidate B's estimate deliberately caps `eta` at `1/1024`; endpoint submaximality supplies no quadratic growth in the uncapped coordinate. |
| Certificate-free symbolic proof | `FAIL` | Neither architecture derives the needed global sign without its finite certificate. |
| Laplace-Beltrami determinant extremal | `ANALOGY_ONLY` | Faulhuber's Theorem 1.1 concerns `alpha |eta(alpha i)|^4` on unit-area flat tori; no order-preserving identity with the punctured-torus center density is known. |
| Heat-kernel rectangular/hexagonal extrema | `ANALOGY_ONLY` | The square constant and modular vocabulary overlap, but the heat functional is different and no all-aspect identity is supplied. |
| Gaussian lattice sums and Gaussian Gabor frames | `ANALOGY_ONLY` | Similar optimal shapes and theta functions do not identify frame bounds or Gaussian sums with `R(a,b)`. |
| General Lamé/Heun/accessory-parameter problems | `ANALOGY_ONLY` | A/B provide two techniques on this exact rectangular branch; no theorem transfers their sign or certificate to a separately stated equation family. |

Primary comparison sources:

- Markus Faulhuber, *Extremal determinants of Laplace-Beltrami operators for
  rectangular tori*, Theorem 1.1,
  https://doi.org/10.1007/s00209-020-02507-7.
- Markus Faulhuber, *An application of hypergeometric functions to heat
  kernels on rectangular and hexagonal tori and a Weltkonstante*, section 7,
  https://doi.org/10.1007/s11139-019-00224-2.
- Laurent Betermin, Markus Faulhuber, and Stefan Steinerberger,
  *A variational principle for Gaussian lattice sums*,
  https://arxiv.org/abs/2110.06008.
- Markus Faulhuber, *Some curious results related to a conjecture of
  Strohmer and Beaver*, https://arxiv.org/abs/1901.00356.

## Exact source table

| Source | Exact role in this audit |
|---|---|
| Alexandre Eremenko, 2009 problem note, p. 1, https://www.math.purdue.edu/~eremenko/dvi/bloch.pdf | Literal original target and normalization. |
| Toshiyuki Sugawa, 2002, Corollary 4 and equation (1.3), https://www.cajpn.org/pp01/0102.pdf | Prior fixed-torus center result and exact square density; not cross-aspect extremality. |
| Baernstein II, Eremenko, Fryntov, Solynin, 2005, sections 8-11, https://www.math.purdue.edu/~eremenko/dvi/eto.pdf | Prior reciprocity, square value, endpoint limits, and the global rectangular inequality explicitly labeled a conjecture. |
| Alexandre Eremenko, 2011, Introduction and computational sections, https://www.math.purdue.edu/~eremenko/dvi/lame1.pdf | Problem-specific Lame/accessory representation and statement that square extremality remained unproved. |
| Alexandre Eremenko, maintained problem page, https://www.math.purdue.edu/~eremenko/uns1.html | Supporting current-status evidence at the frozen 2026-08-10 cutoff. |
| Markus Faulhuber, 2021, Theorem 1.1, https://doi.org/10.1007/s00209-020-02507-7 | Different determinant functional; analogy only. |
| Markus Faulhuber, 2021, section 7, https://doi.org/10.1007/s11139-019-00224-2 | Different heat-kernel functional and prior square constant; analogy only. |
| Betermin-Faulhuber-Steinerberger, https://arxiv.org/abs/2110.06008 | Different Gaussian-sum functional; analogy only. |

The source comparisons above use the frozen Internet-enabled Lane 2 and Lane
3 theorem-level audits.  This implications audit did not reopen the Internet
search or make a new priority finding.

## Recommended manuscript implication scope

The manuscript may safely include, after keeping A and B separate:

1. the arbitrary-scale fixed-diagonal theorem and hyperbolic-density form;
2. the strict strip envelope and its exact degeneration error bound;
3. the fixed-perimeter unattained supremum and maximizing-sequence
   classification;
4. qualitative stability away from the square;
5. Candidate A's nonexplicit local quadratic loss and abstract
   Fourier-Picone certificate proposition;
6. Candidate B's exactly scoped central monotonicity, capped quadratic
   stability, and finite proof-object soundness statement.

It must not claim a second open-problem solve, the full Landau constant,
arbitrary lattices, full monotonicity, endpoint global minimality, uncapped
stability, general-purpose interval-ODE decision, or historical novelty for
the prior square and endpoint formulas.

## Terminal fields

```text
PROJECT_SOURCES_READ: complete implications packet; repaired Candidate A proof and final adjudication; repaired Candidate B theorem and final adjudication; both extension reports; frozen literature Lanes 2 and 3
PACKET_SHA256: 77f87ea6b750885258b211cf050c49ce409b0d9e8296ffd5e6906e860710983d
PROMPT_SHA256: 6ae6cc2048e342330f14bd51e046dd076403b8a42fa26bf97a554e0422590204
PHASE_I_INTERNET_USED: NO
SHARED_DEPENDENCIES_REPROVED: C0-C6; SC0 separately through A and B
CANDIDATE_A_DEPENDENCIES_REPROVED: A-C1 through A-C7
CANDIDATE_B_DEPENDENCIES_REPROVED: B-C1 through B-C8
FIRST_UNPROVED_SHARED_DEPENDENCY: NONE
FIRST_UNPROVED_A_DEPENDENCY: NONE for A1-A5
FIRST_UNPROVED_B_DEPENDENCY: NONE for B1-B3a; B3b lacks a cross-domain reduction and is ANALOGY_ONLY
FULLY_RESOLVES_NAMED_PROBLEM_ITEMS: P0 only, the original AMR-036-0038 problem
PARTIAL_ADVANCE_ITEMS: NP1, the rectangular-center slice of the broader lattice Landau/Rademacher program
NEW_THEOREM_ITEMS: S1, S2, S3, S4, A1, A2, A3, A4, A5, B1, B2, B3a
ANALOGY_ONLY_ITEMS: B3b; determinant; heat-kernel; Gaussian/Gabor; general Lame/Heun/accessory transfer
FAIL_ITEMS: full Landau constant; arbitrary Bravais lattices; full monotonicity; endpoint global minimum; uncapped stability; certificate-free analytic proof
FIRST_INVALID_IMPLICATION: rectangular-center extremality does not quantify over all lattice shapes, base points, or holomorphic functions, so it cannot determine the full Landau constant
RECOMMENDED_NEXT_MATH_LANE: freeze these implication boundaries, then choose manuscript architecture without merging A and B; any stronger implication requires a new separately audited theorem
INTERNET_USED: NO in this audit; exact source/status comparisons imported from the frozen Internet-enabled literature audits
```

## Final verdict

```text
INDEPENDENT_IMPLICATIONS_AUDIT: PASS_WITH_QUALIFIED_CONSEQUENCES
SECOND_NAMED_OPEN_PROBLEM_FULLY_RESOLVED: NO
ORIGINAL_Q10_FULLY_RESOLVED: YES, internally, by two separately accepted proof candidates
PARTIAL_BROADER_PROGRAM_ADVANCE: YES, rectangular-center slice only
A_B_CROSS_PATCHING: NO
NOVELTY_OR_PRIORITY_ADJUDICATED_HERE: NO
CANONICAL_PROOF_SELECTED_HERE: NO
PUBLIC_RELEASE_AUTHORIZED: NO
```
