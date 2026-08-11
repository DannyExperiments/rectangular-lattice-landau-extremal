# AMR-036-0038 canonical dependency map

Freeze date: 2026-08-11  
Canonical primary route: Candidate A v2  
Independent alternate route: Candidate B v2

## Common statement and prior nodes

| Node | Frozen obligation | Status |
|---|---|---|
| `SRC` | Exact source domain, centered base point, normalized universal cover, and positive-real derivative. | Frozen from the authoritative target packet. |
| `C0` | Exact square value \(M_\square\). | Mathematical input; prior-attributed. |
| `C1` | Global inequality over all normalized rectangular aspects. | Priority-bearing headline component. |
| `C2` | Equality only at the square. | Priority-bearing headline component inseparable from C1. |
| `C3` | Both fixed-diagonal endpoint limits equal \(2/\pi\). | Mathematical input/consequence; prior-attributed. |
| `N1` | Scaling of the centered normalized covering derivative. | Audited common dependency. |
| `N2` | Rectangle interchange and reciprocal symmetry. | Audited common dependency. |
| `N3` | Hyperbolic pullback identity under the stated curvature convention. | Audited common dependency. |
| `N4` | Strip-lift identities, strict domain monotonicity, and sector inclusions. | Audited common dependency. |

## Canonical Candidate-A route

### Node register

| Node | Frozen obligation | Evidence class |
|---|---|---|
| `AP-1` | Square hypergeometric uniformization and exact branch identification. | Analytic, load-bearing. |
| `AP-2` | Schwarzian reduction to the real periodic Schrödinger/Lamé problem. | Analytic, load-bearing. |
| `AP-3` | Principal positive Floquet impedance, multiplier orientation, and strict accessory derivative sign. | Analytic, load-bearing. |
| `AP-4` | Reciprocal vertical problem and exact Robin synchronization: the covering inequality is equivalent to \(G(t)=E_h+t^{-2}E_v\ge0\). | Analytic, load-bearing. |
| `AP-5` | Barta--Picone identity with correct same-coordinate Robin boundary signs. | Analytic, load-bearing. |
| `AP-6` | Local square Riccati-jet certificate and its analytic remainder bridge. | Mixed analytic/computational, load-bearing. |
| `AP-7` | Directed Fourier residual certificate on 184 contiguous boxes. | Computational, load-bearing. |
| `AP-8` | Exact repaired Decimal geometry, whole-box containment, outward arithmetic, and fail-closed replay contract. | Computational interface, load-bearing. |
| `AP-9` | Analytic strip/sector outer range and endpoint control. | Analytic, load-bearing. |
| `AP-10` | Gap-free assembly and equality classification. | Analytic aggregation. |

### Edge list

```text
AP-1 <- SRC, C0
AP-2 <- SRC
AP-3 <- AP-2
AP-4 <- N2, AP-2, AP-3
AP-5 <- AP-4
AP-6 <- AP-3, AP-4, AP-5
AP-7 <- AP-4, AP-5
AP-8 <- AP-6, AP-7
AP-9 <- SRC, N4
AP-10 <- C0, N2, AP-4, AP-6, AP-7, AP-8, AP-9
C1 <- AP-10
C2 <- AP-10
CANONICAL_HEADLINE <- SRC, C0, C1, C2
```

Candidate A's local and 184-box computations are theorem-bearing. Removing
`AP-6`, `AP-7`, or `AP-8` breaks the frozen proof.

## Independent Candidate-B route

### Node register

| Node | Frozen obligation | Evidence class |
|---|---|---|
| `BP-1` | Elliptic modulus and complementary Schwarzian/Jacobi--Lamé reduction. | Analytic, load-bearing. |
| `BP-2` | Accessory matching equation, positive principal component, and one connected square-anchored root branch. | Mixed analytic/computational, load-bearing. |
| `BP-3` | Fricke/Poincaré holonomy and centered ideal-quadrilateral construction. | Analytic/topological, load-bearing. |
| `BP-4` | Joint prime-end extension, cyclic vertices, and full-side homeomorphisms. | Analytic/topological, load-bearing. |
| `BP-5` | Boundary orientation and degree \(+1\). | Topological, load-bearing. |
| `BP-6` | Pole exclusion and disk containment. | Analytic, load-bearing. |
| `BP-7` | Boundary-winding/argument-principle proper degree-one bridge and central conformal bijection. | Analytic/topological, load-bearing. |
| `BP-8` | Reflection development to the complete disk uniformization. | Analytic/topological, load-bearing. |
| `BP-9` | Covering derivative \(D=1/(2\sqrt J)\) and cancellation identity \(F_CJ'=N\). | Analytic/algebraic, load-bearing. |
| `BP-10` | Directed special-function/interval-ODE enclosure semantics and arithmetic trust boundary. | Computational interface, load-bearing. |
| `BP-11` | Exact 663-row dyadic coverage, unique root tubes, tube overlaps, and strict \(F_C>0,N<0\) predicates. | Computational, load-bearing. |
| `BP-12` | One square row with \(J''>0\), plus the separate endpoint comparison. | Computational, load-bearing. |
| `BP-13` | Symmetric gap-free aggregation and unique square equality. | Analytic aggregation. |

### Edge list

```text
BP-1 <- SRC, N1, N2
BP-2 <- BP-1, BP-10, BP-11
BP-3 <- BP-1, BP-2
BP-4 <- BP-1, BP-2, BP-3
BP-5 <- BP-4
BP-6 <- BP-2, BP-4
BP-7 <- BP-5, BP-6
BP-8 <- BP-3, BP-7
BP-9 <- BP-8
BP-10 <- exact arithmetic sources and frozen verifier semantics
BP-11 <- BP-1, BP-10, frozen ledgers
BP-12 <- BP-1, BP-9, BP-10, frozen endpoint and square data
BP-13 <- C0, N2, BP-9, BP-11, BP-12
C1-B-ALTERNATE <- BP-13
C2-B-ALTERNATE <- BP-13
INDEPENDENT_ALTERNATE_HEADLINE <- SRC, C0, C1-B-ALTERNATE, C2-B-ALTERNATE
```

The finite B checker does not establish `BP-3` through `BP-9`. Conversely,
the analytic bridge does not establish `BP-11` or `BP-12`. Both families are
required for the independent alternate proof.

## Selected extension dependency map

| Item | Frozen dependency cut | Surface |
|---|---|---|
| `S1` homogeneous form | `CANONICAL_HEADLINE + N1` | Shared theorem corollary. |
| `S2` strip envelope | `N4` | Shared analytic proposition. |
| `S3` exact degeneration | `S2 + continuity`; prior-attributed | Shared background/corollary. |
| `S4` hyperbolic-density form | `S1 + N3` | Shared equivalent formulation. |
| `A1` fixed-perimeter extremal | `S2 + continuity + compactness` | Candidate-A optional corollary. |
| `A2` similarity formulation | `S1 + N1` | Candidate-A optional formulation. |
| `A3` qualitative stability | `CANONICAL_HEADLINE + N2 + C3 + continuity` | Candidate-A optional corollary. |
| `A4` local quadratic loss | `AP-3 + AP-4 + AP-6` | Candidate-A optional theorem; nonexplicit constant only. |
| `A5` Fourier--Picone proposition | `AP-4 + AP-5 + AP-7 soundness` | Candidate-A methods proposition. |
| `B1` central monotonicity | `BP-9 + BP-10 + BP-11 + BP-12` | Candidate-B companion theorem. |
| `B2` capped stability | `B1 + BP-12 + endpoint comparison` | Candidate-B companion theorem. |
| `B3a` specific certificate soundness | `BP-10 + BP-11 + BP-12` | Candidate-B companion methods statement; excludes analytic uniformization. |
| `NP1` broader program | `CANONICAL_HEADLINE + S1` | Discussion-only partial advance. |

## Cross-route prohibition

```text
FORBIDDEN: AP-* -> BP-* repair edge
FORBIDDEN: BP-* -> AP-* repair edge
FORBIDDEN: merged proof claim without new audit
```

The canonical primary headline terminates at `AP-10`. The independent
alternate headline terminates at `BP-13`. Their agreement is independent
verification, not a shared proof step.

## Formalization boundary

```text
FORMALIZATION_STATE: FORMALIZATION_NOT_ATTEMPTED
HEADLINE_FORMALIZATION_FEASIBILITY: LOW
FIRST_HONEST_PARTIAL_TARGET:
  exact Candidate-B ledger geometry plus conditional certificate aggregation
```

No proof-assistant claim, Lean badge, or Aristotle badge follows from this
dependency map.

