# AMR-036-0038 canonical theorem and scope

Freeze date: 2026-08-11  
Stage: 3, canonical theorem package  
Primary proof: Candidate A v2  
Independent alternate: Candidate B v2

## Freeze verdict

```text
CANONICAL_PROOF_FROZEN: YES
CANONICAL_PRIMARY: CANDIDATE_A_V2
INDEPENDENT_ALTERNATE: CANDIDATE_B_V2
A_B_CROSS_PATCHING: NO
HEADLINE_COMPONENTS: C1_GLOBAL_INEQUALITY + C2_SQUARE_ONLY_EQUALITY
PRIOR_CARVEOUTS: C0_EXACT_SQUARE_VALUE + C3_ENDPOINT_LIMITS
PRIORITY_GATE: PASS
IMPLICATIONS_GATE: PASS_WITH_QUALIFIED_CONSEQUENCES
MANUSCRIPT_STARTED: NO
PUBLIC_RELEASE_AUTHORIZED: NO
```

This is an internal mathematical freeze. It selects exact audited bytes and
scope for later manuscript work. It is not external peer review, formal
verification, public timestamping, release authorization, or a DOI action.

## Canonical headline theorem

For every \(a\in(0,1)\), put

\[
b=\sqrt{1-a^2},\qquad
\Lambda_a=a\mathbb Z+i b\mathbb Z.
\]

Let

\[
f_a:\mathbb D\longrightarrow\mathbb C\setminus\Lambda_a
\]

be the universal covering map normalized by

\[
f_a(0)=\frac{a+i b}{2},\qquad f_a'(0)>0.
\]

Then

\[
\boxed{
f_a'(0)\le
M_\square:=
\frac{\Gamma(1/4)^2}{2\sqrt2\,\pi^{3/2}}
}
\]

for every \(0<a<1\), with equality if and only if

\[
a=b=\frac1{\sqrt2}.
\]

The priority-bearing candidate content is exactly:

```text
C1: the inequality holds globally over every normalized rectangle;
C2: equality occurs only for the square.
```

## Prior mathematics that must remain separated

```text
C0: the exact square value M_square is prior.
C3: both fixed-diagonal endpoint limits equal 2/pi; this is prior.
```

The canonical theorem displays \(M_\square\), but its evaluation is not a new
claim. The endpoint theorem may appear only with attribution. The approved
priority statement is:

> The global all-rectangles inequality and square-only equality appear new
> after a documented three-lane search through 2026-08-11. The exact square
> value and the endpoint limits are earlier results and are attributed
> accordingly. This bounded search does not establish absolute priority.

No stronger priority language is part of this freeze.

The constraint \(a^2+b^2=1\) is **fixed cell-diagonal normalization**, not
area normalization. The cell area \(ab\) varies.

## Canonical primary proof identity

Candidate A v2 is frozen as the canonical primary proof.

```text
CANDIDATE_A_REPAIRED_ARCHIVE_SHA256:
38512f9e4eb5d0ea7e2d6d636b83fbae305a8afee5017ef0ac85c7bc162b2ec3

CANDIDATE_A_PROOF_REPORT_SHA256:
cc76494eb86f09f9c9fe62647f7ddd0151a8cf5587b4f28ec9ef7df5ad2c058a

CANDIDATE_A_FINAL_ADJUDICATION_SHA256:
ec2a644feb578183cb23250e110f449451e64e393fc661b5e1002b8465de8bae

CANDIDATE_A_INDEPENDENT_REPLAY_EVIDENCE_SHA256:
5b923d9b7c21479b7c0d77fa784d3fc38c6124ff0e50a64839a597c7e138ccac

CANDIDATE_A_FRESH_REPLAY_STDOUT_SHA256:
45d3d712c84f5bef38cddbcb5fce0f04bb00d4bc01da79ec390eca82af75ab08
```

The proof route is:

```text
normalization and reciprocal symmetry
  -> exact square anchor
  -> Schwarzian/Lamé periodic Schrödinger equation
  -> principal Floquet impedance
  -> horizontal/reciprocal-vertical Robin synchronization
  -> Barta--Picone residual comparison
  -> local square jet certificate
  -> 184-box compact Fourier certificate
  -> analytic strip/sector outer range
  -> C1+C2
```

The A computation is load-bearing. Its local certificate and 184 compact
boxes prove inequalities needed by the analytic argument; they are not merely
numerical corroboration.

## Independent alternate proof identity

Candidate B v2 is frozen as a complete independent alternate and verification
companion. It is not a dependency of the canonical primary.

```text
CANDIDATE_B_REPAIRED_ARCHIVE_SHA256:
edb5ee963af0601aed5a809bb97aa63e0795e44b760ae95f43d69d9c228ad980

CANDIDATE_B_THEOREM_REPORT_SHA256:
478f62fe0da187c36debc129fda4b576e139476d20b411d03560ee214e77d970

CANDIDATE_B_FINAL_ADJUDICATION_SHA256:
ac3f70ae8743d1e16bd05a57e924e41622ddbb7ab373fc6068bdd169f48eaec2

CANDIDATE_B_INDEPENDENT_REPLAY_EVIDENCE_SHA256:
6b14f043130788faee72c8de051ab277505feb89d60ced924bbc80242b486ab1

CANDIDATE_B_FRESH_REPLAY_STDOUT_SHA256:
7e5459dc63cc54e09dbfbb12f074129550a8071dd870554efc5deb9f4fbfd9e1
```

The proof route is:

```text
normalization and elliptic modulus
  -> Schwarzian/Jacobi--Lamé reduction
  -> accessory matching equation and connected square-anchored root tube
  -> Fricke/Poincaré holonomy
  -> prime-end extension and full-side homeomorphisms
  -> pole exclusion, disk containment, and proper degree-one bijection
  -> covering derivative formula and cancellation identity
  -> 663-row interval-ODE sign certificate plus one J'' row
  -> endpoint submaximality and symmetry
  -> C1+C2
```

The B computation is load-bearing. It proves the finite root/sign predicates
under its recorded arithmetic trust boundary. It does not machine-prove the
analytic uniformization front end.

## Independence rule

Candidate A and Candidate B are two complete proof architectures for the same
theorem. They are not complementary halves.

- No Candidate-B statement may repair, justify, or silently replace an
  A-proof dependency.
- No Candidate-A statement may repair, justify, or silently replace a
  B-proof dependency.
- A future combined or hybrid proof would be a new mathematical object and
  would require a new freeze, dependency diff, and mathematical audit.
- Candidate B may be cited as independent verification or developed as a
  separate methods manuscript. It must not be described as a short numerical
  check of A.

## Selected optional extension inventory

These items passed the independent implication dependency audit. They are
frozen as optional, exactly scoped consequences. A later manuscript may omit
an item without reopening mathematics. It may not strengthen an item or add a
new one without a separate audit.

The implication audit's category `NEW_THEOREM` means a complete theorem-level
consequence, not a historical novelty finding. No extension below carries an
independent priority claim in this package.

### Shared consequences

#### S1 — homogeneous fixed-diagonal theorem

For arbitrary \(a,b>0\), let \(R(a,b)\) be the positive derivative at zero of
the centered normalized universal cover of
\(\mathbb C\setminus(a\mathbb Z+i b\mathbb Z)\). Then

\[
R(a,b)\le M_\square\sqrt{a^2+b^2},
\]

with equality if and only if \(a=b\). This does not cover oblique lattices.

#### S2 — strict strip envelope

For all \(a,b>0\),

\[
\frac{2}{\pi}\max\{a,b\}
<R(a,b)<
\frac{2}{\pi}(a+b).
\]

Equivalently,

\[
0<R(a,b)-\frac{2}{\pi}\max\{a,b\}
<\frac{2}{\pi}\min\{a,b\}.
\]

This does not imply that \(2/\pi\) is the global interior minimum after
fixed-diagonal normalization.

#### S3 — exact degeneration, prior-attributed

At fixed diagonal length \(s=\sqrt{a^2+b^2}\), either rectangular
degeneration has limit

\[
\frac{2s}{\pi}.
\]

The normalized case gives \(2/\pi\). This endpoint mathematics is prior and
must be attributed; it is not a novelty claim.

#### S4 — center hyperbolic-density formulation

With \(\lambda_{\mathbb D}(z)=1/(1-|z|^2)\),

\[
\sqrt{a^2+b^2}\,
\lambda_{\mathbb C\setminus(a\mathbb Z+i b\mathbb Z)}
\!\left(\frac{a+i b}{2}\right)
\ge \frac1{M_\square},
\]

with equality if and only if \(a=b\). Under the curvature \(-1\) convention,
the density is doubled. This is a reformulation of S1, not a base-point or
nonrectangular optimization theorem.

### Candidate-A consequences and method proposition

#### A1 — fixed-perimeter extremal

For every \(P>0\),

\[
\sup_{a,b>0,\ a+b=P}R(a,b)=\frac{2P}{\pi}.
\]

The supremum is unattained, and a sequence is maximizing if and only if
\(\min(a,b)\to0\).

#### A2 — Euclidean similarity formulation

S1 is covariant under translation, rotation, and positive scaling, using
derivative magnitude under rotation. Equality is exactly the square
similarity class. Shears and oblique lattices are excluded.

#### A3 — qualitative stability away from the square

Put \(t=b/a\) and let \(F(t)\) be the fixed-diagonal normalized derivative.
For every \(\eta>0\), there exists \(\delta(\eta)>0\) such that

\[
|\log t|\ge\eta
\quad\Longrightarrow\quad
F(t)\le M_\square-\delta(\eta).
\]

No explicit formula for \(\delta(\eta)\) is claimed.

#### A4 — local nondegenerate quadratic loss

There exist \(c>0\) and \(\eta_0>0\) such that

\[
M_\square-F(e^s)\ge c s^2
\qquad (|s|\le\eta_0).
\]

No audited numerical value of \(c\) is part of this freeze.

#### A5 — Fourier--Picone box-certificate proposition

Let \(I\subset(0,\infty)\) be compact, put

\[
k_h(t)=\frac{M_\square^{-1}}{\sqrt{1+t^2}},
\qquad k_v(t)=t k_h(t),
\]

and suppose there are a real function \(A(t)\) and real \(C^1\) witnesses
\(p_h(x,t),p_v(x,t)\) satisfying

\[
p_h(0,t)=p_h(1,t)=k_h(t),
\qquad
p_v(0,t)=p_v(1,t)=k_v(t),
\]

and, throughout \([0,1]\times I\),

\[
V_t-p_{h,x}-p_h^2-A(t)>0,
\]

\[
V_{1/t}-p_{v,x}-p_v^2+t^2A(t)>0.
\]

Then \(F(t)<M_\square\) throughout \(I\). For finite trigonometric witnesses
with affine parameter coefficients, outward coefficient,
derivative-radius, and Fourier-tail bounds give finite sufficient conditions
for this pointwise positivity. This is a sound semidecision proposition for a
supplied witness, not an algorithm that discovers witnesses or decides
arbitrary inequalities.

### Candidate-B companion consequences and certificate statement

#### B1 — certified central monotonicity

Under \(b/a=K(1-m)/K(m)\), the normalized derivative \(D(m)\) satisfies

\[
D'(m)>0
\quad\left(\frac9{1024}\le m<\frac12\right),
\]

and, by reflection,

\[
D'(m)<0
\quad\left(\frac12<m\le\frac{1015}{1024}\right).
\]

No derivative-sign claim is made on either endpoint tail.

#### B2 — global capped quadratic stability

Let

\[
\eta(m)=\min\left\{|m-1/2|,\frac1{1024}\right\}.
\]

Then

\[
D(m)^{-2}
\ge M_\square^{-2}+\frac3{20}\eta(m)^2,
\]

with equality only at \(m=1/2\). The cap is essential to the frozen claim;
no uncapped or log-aspect global quadratic inequality is included.

#### B3a — soundness of the specific finite certificate

Under the recorded arithmetic trust boundary, the exact dyadic subdivision,
accessory tubes, interval special-function and ODE enclosures, affine jets,
Picard inclusions, Taylor remainders, and exact ledger checks prove the stated
root and sign predicates uniformly over all 663 first-derivative rows and the
one square row. This statement excludes the analytic uniformization nodes and
does not transfer automatically to another differential equation or problem.

## Discussion-only implication

`NP1` may be described only as a partial advance toward the broader
lattice-restricted Landau/Rademacher program: the entire rectangular-center
slice is resolved. All nonrectangular shapes, broader base-point optimization,
and the full Landau constant remain open. This is not a second named-problem
solve.

## Frozen exclusions

The canonical package excludes every claim of:

- a second fully resolved named open problem;
- the full Landau constant;
- an extremal theorem for arbitrary Bravais lattices;
- global strict monotonicity on the endpoint tails;
- \(2/\pi\) as a proved strict interior global minimum;
- uncapped global quadratic stability;
- a certificate-free analytic proof;
- a general Lamé, Heun, Hill, or accessory-parameter transfer theorem;
- implications for Laplace determinants, heat kernels, Gaussian lattice
  sums, or Gaussian Gabor frames beyond analogy;
- absolute priority, peer review, or formal verification.

## Manuscript boundary

No TeX or manuscript is part of this freeze. Later manuscript production must
use Candidate A v2 as the theorem-facing primary proof. Candidate B v2 remains
an independent companion or possible separate methods paper. Every theorem,
README claim, release note, DOI description, and external notice must match
this package or trigger a scope-diff audit.
