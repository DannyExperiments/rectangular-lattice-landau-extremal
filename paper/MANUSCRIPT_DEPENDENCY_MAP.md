# Manuscript dependency map

## Headline route

```text
M-01 source problem and fixed cell-diagonal normalization
  -> M-02 aspect-ratio scaling and reciprocal symmetry
  -> M-03 prior square anchor C0
  -> M-04 Schwarzian / periodic Lamé reduction
  -> M-05 principal Floquet impedance and strict ordering
  -> M-06 reciprocal vertical problem
  -> M-07 exact Robin synchronization
  -> M-08 Robin--Picone residual theorem
       -> M-09 local Riccati-jet certificate
       -> M-10 184-box Fourier certificate
  -> M-11 analytic strip/sector outer range
  -> M-12 gap-free overlap and reciprocal assembly
  -> C1 global inequality + C2 square-only equality
```

## Node-to-source correspondence

| Manuscript node | Frozen Candidate-A dependency | Manuscript surface | Class |
|---|---|---|---|
| `M-01` | `SRC` | Section 1 | Analytic definition |
| `M-02` | `N1`, `N2` | Section 2 | Analytic |
| `M-03` | `C0`, `AP-1` | Proposition 2.1 | Prior input plus checked normalization |
| `M-04` | `AP-2` | Equations (Schwarzian)--(Lamé) | Analytic, load-bearing |
| `M-05` | `AP-3` | Floquet impedance and derivative identity | Analytic, load-bearing |
| `M-06` | `AP-4` | Reciprocal vertical equation | Analytic, load-bearing |
| `M-07` | `AP-4` | Robin synchronization proposition | Analytic, load-bearing |
| `M-08` | `AP-5` | Robin--Picone lemma and finite-witness proposition | Analytic, load-bearing |
| `M-09` | `AP-6`, `AP-8` | Section 5 | Mixed analytic/computational, load-bearing |
| `M-10` | `AP-7`, `AP-8` | Section 6 | Computational, load-bearing |
| `M-11` | `AP-9`, `N4`, `C3` | Section 7 | Analytic; C3 prior-attributed |
| `M-12` | `AP-10` | Section 8 | Analytic aggregation |

Removing `M-09`, `M-10`, or their exact replay interface breaks the proof.
The outer theorem alone covers only an endpoint range; the compact certificate
alone does not cover a punctured square neighborhood or the infinite tail.

## Included consequence edges

```text
S1 <- C1+C2 + scaling
S2 <- strip lifts + sector inclusions
S3 <- S2 + squeeze + reciprocity (prior-attributed)
S4 <- S1 + hyperbolic pullback convention
A1 <- S2 + continuity
A2 <- S1 + Euclidean similarities
A3 <- C1+C2 + continuity + reciprocity + C3
A5 <- M-07 + M-08 + uniform residual hypotheses
```

## Candidate-B separation

```text
NO EDGE: Candidate B -> M-01...M-12
NO EDGE: M-01...M-12 -> repair of Candidate B
```

Candidate B is only an external independent-companion status node. A future
hybrid would be a new proof object requiring a new freeze and audit.
