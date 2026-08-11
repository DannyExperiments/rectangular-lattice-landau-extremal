# Problem and proof architecture

## Exact problem

Let \(D(t)\) be the normalized derivative at the center of the universal cover of the rectangular deleted lattice, after imposing fixed cell-diagonal normalization. Equivalently, if \(d(t)\) is the derivative for the raw lattice \(\mathbb Z+i t\mathbb Z\), set

\[
D(t)=\frac{d(t)}{\sqrt{1+t^2}}.
\]

The problem is to prove

\[
D(t)\le D(1)=\frac{\Gamma(1/4)^2}{2\sqrt2\,\pi^{3/2}}
\]

for every \(t>0\), with equality only at \(t=1\). This global inequality and equality classification are the exact novelty-bearing target.

Separately, prior work gives the background identities

\[
D(t)=D(1/t),
\qquad
\lim_{t\to0^+}D(t)=\lim_{t\to\infty}D(t)=\frac{2}{\pi}.
\]

The endpoint limits are not part of the new-solve claim.

## Common analytic spine

Both accepted architectures use the same problem-level facts, proved within their own dependency chains:

1. scaling and the centered rotation/translation give \(d(t)=t\,d(1/t)\), hence \(D(t)=D(1/t)\);
2. the square value is the stated gamma constant;
3. strict control on one half of the reciprocal parameter range transfers to the other half;
4. equality is isolated at the square.

The exact square evaluation and endpoint limits are prior results or prior-result corollaries and must remain attributed. The new candidate contribution is the global inequality plus the square-only equality classification.

## Canonical primary: Candidate A v2

Candidate A supplies a theorem-driven analytic route based on the rectangular elliptic/Lamé reduction, a differentiated Floquet/Weyl quantity, a synchronized Robin/principal-eigenvalue comparison, and a rigorously partitioned compact-range sign argument. Its manuscript dependencies are frozen exactly as `AP-1` through `AP-10` in the canonical dependency map.

Candidate A is selected for manuscript exposition because it supplies the primary conceptual proof architecture. Its theorem-first source is integrated as [paper/manuscript.tex](paper/manuscript.tex), with current editorial-derivative SHA-256 `467928c40958efa9ba3cbcb78b3c76c22554987c85480d5cac5dc472a2171109`. The mathematically identical pre-editorial source, SHA-256 `3fdfd4bee0a086e54c4faf92b41521f5d8f3947842d7a6532cad90e1c67ab378`, passed the [final hostile Stage-4 re-audit](audits/public_safe_reports/HOSTILE_STAGE4_FINAL_REAUDIT_2026-08-11.md); the only later TeX changes replace five raw article-body hash blocks with ledger pointers. This overview is not a replacement for that proof.

## Independent alternate: Candidate B v2

Candidate B supplies a distinct Fricke/Poincaré and uniformizing-root route, followed by a finite interval certificate on 663 middle boxes plus one square-neighborhood box and an analytic endpoint cutoff. It remains independent of Candidate A. Its dependencies are frozen exactly as `BP-1` through `BP-13`.

Candidate B is retained because it provides an independent route and a finite verification interface. It is described in the Candidate-A manuscript only as an independently audited alternate/verification companion; its proof is not reproduced or used to patch Candidate A. The existing C/CSV evidence is not a formal proof kernel, and no Candidate-B verifier artifact is included here.

## No cross-patching rule

Candidate A and Candidate B may share already-proved common lemmas and may be compared in exposition, but an unproved step in one architecture may not be silently filled from the other. Any future dependency change must be logged as a new adjudication, not folded into the frozen theorem unnoticed.

## Exact evidence boundary

The authoritative claim-to-evidence mapping is [CLAIMS_EVIDENCE_MATRIX.md](CLAIMS_EVIDENCE_MATRIX.md). The complete canonical dependency cuts and forbidden expansions are in [canonical/CANONICAL_DEPENDENCY_MAP.md](canonical/CANONICAL_DEPENDENCY_MAP.md); the manuscript-level map is [paper/MANUSCRIPT_DEPENDENCY_MAP.md](paper/MANUSCRIPT_DEPENDENCY_MAP.md).
