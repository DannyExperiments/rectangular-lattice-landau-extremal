# AMR-036-0038 canonical claims--evidence matrix

Freeze date: 2026-08-11
Matrix state: Stage-3 mathematical scope frozen; corrected Stage-4 manuscript source integrated

## Evidence registry

| Evidence ID | Frozen object | SHA-256 |
|---|---|---|
| `SRC` | Authoritative target packet | `853ab69e7eeb538b910d770cfd18904a4544fd9c21d20ee876a5837b32f6ebee` |
| `A-ARCHIVE` | Repaired Candidate-A archive | `38512f9e4eb5d0ea7e2d6d636b83fbae305a8afee5017ef0ac85c7bc162b2ec3` |
| `A-PROOF` | Candidate-A proof report | `cc76494eb86f09f9c9fe62647f7ddd0151a8cf5587b4f28ec9ef7df5ad2c058a` |
| `A-ADJ` | Candidate-A final adjudication | `ec2a644feb578183cb23250e110f449451e64e393fc661b5e1002b8465de8bae` |
| `A-REPLAY` | Candidate-A independent replay evidence | `5b923d9b7c21479b7c0d77fa784d3fc38c6124ff0e50a64839a597c7e138ccac` |
| `B-ARCHIVE` | Repaired Candidate-B archive | `edb5ee963af0601aed5a809bb97aa63e0795e44b760ae95f43d69d9c228ad980` |
| `B-PROOF` | Candidate-B theorem report | `478f62fe0da187c36debc129fda4b576e139476d20b411d03560ee214e77d970` |
| `B-ADJ` | Candidate-B final adjudication | `ac3f70ae8743d1e16bd05a57e924e41622ddbb7ab373fc6068bdd169f48eaec2` |
| `B-REPLAY` | Candidate-B independent replay evidence | `6b14f043130788faee72c8de051ab277505feb89d60ced924bbc80242b486ab1` |
| `LIT-1` | External official-status/chronology lane | `b02e8c82aced6909e6faad01356a13d69d6d8eff5376a6d145fcc877d6d4f9c5` |
| `LIT-1-ID` | External Lane-1 sidecar correction receipt | `e5e9b3f2afc2e510f25ce0f88cecc3cf6534cbd16bcb2b95c40bd8be5ad77732` |
| `LIT-2` | Identical/stronger theorem lane | `8993162255d8fc1370ed104c9c7747607bea95df8193855ef7a2de66874cf222` |
| `LIT-2-ID` | External Lane-2 sidecar correction receipt | `c1bf3bb3bfa686cea88dd4b70cf23d14b4d45e609e451b6db411b37cd6b4f7c2` |
| `LIT-2-LOCAL` | Director-side exact archive/sidecar corroboration | `c6cc1e005f942b8f1688c2d56406de6c80809dbd3f44cbaaeb4f9708bb58862d` |
| `LIT-3-EXT` | Architecture/component priority lane, frozen external source | `6dee187842289b51f6fdcbe30d7327cac0d24bd01878bf38e48a95a82065b460` |
| `LIT-3` | Architecture/component priority lane, public-safe normalized repository copy | `73d3a9eeac2b9a8184a8a6c2d4ed8c06938ecbe2750af6cdc67e3fc75cc152f0` |
| `LIT-3-ID` | External Lane-3 sidecar correction receipt | `35ca3d3f6c0679624df74ad169ee6ca2c305d476a34ebb4155dc2be39d072c1f` |
| `PRIORITY` | Three-lane priority synthesis | `c27d3b5145f208af51fff161af3b11abfa776c618a8d148703dece7ed93cfe48` |
| `IMPLICATIONS` | Independent implications audit | `e4fad00290a31eb136a1acfad4e3d7f47f3151d138ca78b8127b6680b80ffa75` |
| `STAGE4-LEDGER` | Corrected Stage-4 source-package checksum ledger | `7b15af049c20919d838202ece56a450db9e9f5fea07c3f195ef4cfac833c3b27` |
| `MS-TEX-STAGE4` | Hostile-audited pre-editorial Candidate-A manuscript source | `3fdfd4bee0a086e54c4faf92b41521f5d8f3947842d7a6532cad90e1c67ab378` |
| `MS-TEX` | Current proof-identical editorial manuscript derivative | `467928c40958efa9ba3cbcb78b3c76c22554987c85480d5cac5dc472a2171109` |
| `MS-BIB` | Exact manuscript bibliography | `81f0b05b1f1b2e24257a9ea77913efb8e0e0cd2981902ae5eb5876a4974dc87a` |
| `STAGE4-HOSTILE` | Final hostile corrected-source re-audit | `0b49f66e18def896ec97ed50a44c784f28ee0bfef322fef2e649c936cd7f989b` |

## Canonical headline and attribution rows

| Claim ID | Exact public claim | Proof/evidence | Computation class | Priority disposition | Frozen surface |
|---|---|---|---|---|---|
| `SRC-0` | State the source problem with `0<a<1`, `b=sqrt(1-a^2)`, cell-center base point, and positive derivative. | `SRC` | None | Attribute exact source. | Every manuscript/public surface. |
| `C0` | The square value is `M_square=Gamma(1/4)^2/(2 sqrt(2) pi^(3/2))`. | `LIT-1`, `LIT-2`, `LIT-3`; square anchors in `A-PROOF`, `B-PROOF` | Not priority-bearing | `PRIOR`; credit Sugawa 2002 and BEFS 2005 with normalization. | Background and theorem constant. |
| `C1-A` | `f_a'(0)<=M_square` globally. | `A-PROOF`, `A-ADJ`, `A-REPLAY` | `LOAD_BEARING` | `APPARENTLY_NEW_AFTER_DOCUMENTED_SEARCH`; no absolute claim. | Canonical primary headline. |
| `C2-A` | Equality holds only at `a=b=1/sqrt(2)`. | `A-PROOF`, `A-ADJ`, `A-REPLAY` | `LOAD_BEARING` | Same qualified priority disposition as C1. | Canonical primary headline. |
| `C1-B` | Same global inequality by a complete independent proof. | `B-PROOF`, `B-ADJ`, `B-REPLAY` | `LOAD_BEARING` | Same theorem priority; method priority not absolute. | Independent alternate/companion. |
| `C2-B` | Same square-only equality by the independent B proof. | `B-PROOF`, `B-ADJ`, `B-REPLAY` | `LOAD_BEARING` | Same theorem priority. | Independent alternate/companion. |
| `C3` | Fixed-diagonal endpoint limits equal `2/pi`. | `LIT-1`, `LIT-2`, `LIT-3`; analytic degeneration in `A-PROOF` | Analytic | `PRIOR`; credit BEFS 2005. | Attributed background/corollary, never novelty sentence. |
| `IND` | A and B are independent complete routes; neither patches the other. | `A-ADJ`, `B-ADJ`, separate archive and replay hashes | Separate load-bearing stacks | Method description only. | Status and companion framing. |

Approved theorem-priority wording:

> The global all-rectangles inequality and square-only equality appear new
> after a documented three-lane search through 2026-08-11. The exact square
> value and the endpoint limits are earlier results and are attributed
> accordingly. This bounded search does not establish absolute priority.

## Selected extension rows

`AUDITED_CONSEQUENCE` below is a mathematical scope verdict, not a historical
novelty classification.

| Claim ID | Frozen claim | Dependency evidence | Priority rule | Intended surface | Disposition |
|---|---|---|---|---|---|
| `S1` | Scale-homogeneous fixed-diagonal theorem for all `a,b>0`, equality iff `a=b`. | `IMPLICATIONS`, canonical headline, scaling | No independent novelty claim. | Primary corollary; optional in B companion. | `AUDITED_CONSEQUENCE`. |
| `S2` | Strict strip envelope `2 max(a,b)/pi < R < 2(a+b)/pi`. | `IMPLICATIONS`, strip/sector dependencies | No independent novelty claim. | Primary proposition/background. | `AUDITED_CONSEQUENCE`. |
| `S3` | Fixed-diagonal degeneration to `2s/pi`. | `IMPLICATIONS`, `LIT-2` | `PRIOR`; mandatory attribution. | Background/corollary. | `AUDITED_PRIOR_CONSEQUENCE`. |
| `S4` | Equivalent center hyperbolic-density bound under fixed convention. | `IMPLICATIONS`, S1, pullback identity | No base-point/nonrectangular claim. | Primary corollary. | `AUDITED_CONSEQUENCE`. |
| `A1` | Fixed-perimeter supremum `2P/pi`, unattained; maximizing iff the smaller side tends to zero. | `IMPLICATIONS`, S2, continuity/compactness | No independent novelty claim. | Candidate-A optional corollary. | `AUDITED_CONSEQUENCE`. |
| `A2` | Translation/rotation/scaling similarity formulation; equality square class. | `IMPLICATIONS`, S1, similarity covariance | Exclude shears/oblique lattices. | Candidate-A optional formulation. | `AUDITED_CONSEQUENCE`. |
| `A3` | Qualitative stability away from the square with nonexplicit `delta(eta)>0`. | `IMPLICATIONS`, A route, compactness | No explicit modulus. | Candidate-A optional corollary. | `AUDITED_CONSEQUENCE`. |
| `A4` | Local quadratic loss with some `c>0`, `eta_0>0`. | `IMPLICATIONS`, A local certificate and Floquet bridge | No audited numerical `c`. | Candidate-A optional theorem. | `AUDITED_CONSEQUENCE`. |
| `A5` | Sound Fourier--Picone box-certificate proposition for supplied witnesses. | `IMPLICATIONS`, A Robin/Picone/residual nodes | Semidecision only. | Candidate-A methods proposition. | `AUDITED_CONSEQUENCE`. |
| `B1` | Monotonicity only on `9/1024<=m<1/2` and reflected central range. | `IMPLICATIONS`, `B-PROOF`, `B-REPLAY` | Endpoint-tail derivative sign prohibited. | B companion theorem. | `AUDITED_CONSEQUENCE`. |
| `B2` | Capped quadratic stability with coefficient `3/20` and cap `1/1024`. | `IMPLICATIONS`, `B-PROOF`, `B-REPLAY` | Uncapped/log-aspect form prohibited. | B companion theorem. | `AUDITED_CONSEQUENCE`. |
| `B3a` | Soundness of the specific 663+1 finite proof object under the recorded TCB. | `IMPLICATIONS`, `B-REPLAY` | Excludes analytic uniformization and general transfer. | B companion methods statement. | `AUDITED_CONSEQUENCE`. |
| `NP1` | Rectangular-center slice is a partial advance toward the broader lattice Landau/Rademacher program. | `IMPLICATIONS`, canonical headline | Not a second solve; all wider scopes remain open. | Discussion only. | `PARTIAL_ADVANCE_ONLY`. |

## Computation and verification rows

| Claim ID | Exact claim | Evidence | Limitation | Public badge state |
|---|---|---|---|---|
| `COMP-A` | A's repaired local and 184-box certificate independently replays with strict margins. | `verification/src/verify_candidate_a.py`, `verification/data/`, `verification/logs/`, `A-ARCHIVE`, `A-REPLAY` | Load-bearing; pinned Python/mpmath/Decimal environment; public CI validates the frozen transcript rather than executing a fresh interval replay. | Scoped evidence badge active after an exact public-`main` pass. |
| `COMP-B` | B's endpoint, 663-row, and square-row certificate independently replays with strict margins. | `B-ARCHIVE`, `B-REPLAY` | Load-bearing; recorded Debian/GCC/binary64 TCB; does not prove analytic uniformization. | No badge until a sanitized default-branch workflow passes. |
| `FORM` | A partial Lean 4 artifact kernel-checks the exact finite 184-box endpoint geometry. | `formalization/lean/AMR036BoxGeometry.lean`, exact axiom report, deterministic generator | The analytic architecture and headline theorem are not formalized; Aristotle has not been submitted. | Scoped finite-geometry badge active; no headline-formalization badge. |
| `PEER` | The result is not externally peer reviewed. | No external referee/editorial record | Internal audits are not peer review. | No peer-review claim. |

## Manuscript integration rows

| Claim ID | Exact repository statement | Evidence | Limitation | Status |
|---|---|---|---|---|
| `MS-1` | The integrated TeX is a proof-identical editorial derivative of the corrected Candidate-A Stage-4 source; only five raw hash display blocks became ledger pointers. | `STAGE4-LEDGER`, `MS-TEX-STAGE4`, `MS-TEX`, repository checksum ledger, editorial diff, exact-head CI | Internal editorial-delta classification only; not a proof audit or peer review. | `EDITORIAL_DERIVATIVE_REBUILT_AND_INSPECTED` |
| `MS-2` | The integrated bibliography is byte-identical to the corrected Stage-4 bibliography and rendered without unresolved citations. | `STAGE4-LEDGER`, `MS-BIB`, repository checksum ledger, PDF preflight | Citation rendering was checked in the accepted exact-head artifact and rebuilt successfully on public `main`. | `INTEGRATED_AND_COMPILED` |
| `MS-3` | The corrected source passed the focused final hostile source re-audit. | `STAGE4-HOSTILE` | Internal source audit only; not external peer review. | `PASS` |
| `MS-4` | Candidate B is an independent companion and is not used in Candidate A's proof. | `MS-TEX`, `STAGE4-HOSTILE`, `IND` | No Candidate-B manuscript or verifier bundle is integrated. | `SEPARATED` |
| `MS-5` | The editorial PDF is frozen and passed nine-page visual, text, font, metadata, and privacy preflight. | `paper/manuscript.pdf`, `paper/PDF_PREFLIGHT.md`, repository checksum ledger | Build and presentation evidence only; not proof audit, peer review, or release authorization. | `PASS` |

## Prohibited and analogy-only rows

| Claim ID | Excluded public claim | Evidence boundary |
|---|---|---|
| `X1` | Exact square constant or endpoint limits are new. | `PRIORITY` marks C0/C3 prior. |
| `X2` | Absolute first proof or absolute historical priority. | `PRIORITY` authorizes only bounded-search language. |
| `X3` | A second named open problem is solved. | `IMPLICATIONS` finds P0 only. |
| `X4` | Full Landau constant is determined. | Rectangular-center scope does not quantify over all functions/shapes/base points. |
| `X5` | Arbitrary Bravais lattices are optimized. | Both routes require rectangular structure. |
| `X6` | Full aspect-ratio monotonicity. | B1 omits endpoint tails; A proves dominance, not derivative sign. |
| `X7` | `2/pi` is the strict global interior minimum. | The strip lower bound is insufficient. |
| `X8` | Uncapped global quadratic stability. | B2 is explicitly capped. |
| `X9` | Certificate-free analytic proof. | Both frozen routes use load-bearing finite certificates. |
| `X10` | General-purpose Lamé/Heun/Hill/accessory certificate transfer. | B3a is specific; B3b is analogy-only. |
| `X11` | Determinant, heat-kernel, Gaussian-sum, or Gabor theorem consequence. | No reduction was supplied; analogy only. |
| `X12` | Formal verification or peer review. | Neither status exists. |

## Surface controls

| Future surface | Required content | Forbidden drift |
|---|---|---|
| Candidate-A manuscript | Exact C1+C2 headline; C0/C3 attribution; A dependency chain; only selected shared/A extensions. | Importing B lemmas to simplify an A gap; adding unaudited strengthenings. |
| Candidate-B companion or paper | Same headline identified as an independent proof; full B analytic and computational trust boundary; only selected shared/B extensions. | Calling the finite checker the analytic proof; global tail monotonicity. |
| README/status | Direct problem and answer, qualified priority, load-bearing computation, no formalization/peer-review inflation. | “First ever,” “formally verified,” or generic “computer checked” without scope. |
| Release/DOI/external notice | Must match the later audited manuscript and this matrix. | Any claim outside the frozen rows without a new audit. |

## Matrix terminal fields

```text
CANONICAL_PRIMARY: CANDIDATE_A_V2
INDEPENDENT_ALTERNATE: CANDIDATE_B_V2
HEADLINE: C1+C2
PRIOR: C0+C3
SELECTED_SHARED_EXTENSIONS: S1,S2,S3,S4
SELECTED_A_EXTENSIONS: A1,A2,A3,A4,A5
SELECTED_B_COMPANION_EXTENSIONS: B1,B2,B3a
DISCUSSION_ONLY: NP1
COMPUTATION_A: LOAD_BEARING
COMPUTATION_B: LOAD_BEARING
FORMALIZATION: PARTIAL_LEAN_FINITE_GEOMETRY
PEER_REVIEW: NONE
CANONICAL_PROOF_FROZEN: YES
MANUSCRIPT_SOURCE: INTEGRATED
MANUSCRIPT_SOURCE_SHA256: 467928c40958efa9ba3cbcb78b3c76c22554987c85480d5cac5dc472a2171109
MANUSCRIPT_PRE_EDITORIAL_SHA256: 3fdfd4bee0a086e54c4faf92b41521f5d8f3947842d7a6532cad90e1c67ab378
HOSTILE_SOURCE_AUDIT: PASS
TEX_COMPILE: EXACT_HEAD_CI_PASS
PDF: FROZEN_VISUAL_PREFLIGHT_PASS
AUTHORSHIP: DANNYEXPERIMENTS_APPROVED
LICENSE: NO_REPOSITORY_WIDE_LICENSE__ALL_RIGHTS_RESERVED
MATHEMATICAL_VERIFIER_BUNDLE: SANITIZED_PUBLIC_SUBSET_INTEGRATED
PRIVATE_EVIDENCE: EXCLUDED
PUBLIC_RELEASE: IMMUTABLE_V1_PUBLISHED
DOI: VERSION_10.5281/ZENODO.21893919__CONCEPT_10.5281/ZENODO.21893918
```
