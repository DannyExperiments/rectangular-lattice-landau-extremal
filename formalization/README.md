# Formalization status

`PARTIAL_LEAN_FINITE_GEOMETRY_PASS`

A Lean 4 module kernel-checks the exact finite geometry of Candidate A's 184 interval boxes: box count, strict nonemptiness, exact adjacency, global endpoints, and the exact midpoint/radius identities. Its four theorems report no axioms. This is a formalization of the finite endpoint ledger only; it does not formalize interval transcendental estimates, analytic reductions, the universal covering map, or the headline extremal theorem. No headline formal-verification badge is authorized.

The frozen feasibility assessment rates the full headline as a near-term no-go because the normalized universal-cover construction, elliptic/projective branch identification, square evaluation, endpoint analysis, and a proof-producing finite checker remain disconnected formal obligations.

The completed first target is `CandidateABoxGeometry`. The next honest targets remain:

1. a proof-producing formal interface for Candidate A's residual predicates rather than endpoint geometry alone;
2. `LedgerGeometryB`: exact dyadic/rational Candidate B ledger geometry, row counts, coverage, adjacency/overlap, and terminal inclusion;
3. `CertificateAggregationB`: a conditional theorem that explicitly assumes semantic row facts and analytic identities and derives compact-range monotonicity.

Even successful completion of those modules would not formally verify Candidate A, Candidate B, or the headline theorem. The present project pins the prover, uses exact natural-number arithmetic, reports theorem-level axioms, and contains no project-local `axiom`, `sorry`, `admit`, unsafe oracle, or trusted import of verifier output.
