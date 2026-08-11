# Partial Lean finite-box geometry

This directory contains a dependency-free Lean 4.30.0 project for one exact finite component of Candidate A. `AMR036BoxGeometry.lean` is deterministically generated from the frozen `boxes_certificate.json` and proves:

- exactly 184 boxes are present;
- every box is strictly nonempty and consecutive boxes are exactly adjacent;
- the union starts at `1.001` and ends at `2.36`;
- the exact midpoint/radius representation reconstructs both endpoints for every box.

Local build:

```text
python3 generate_box_geometry.py
lake build
lake env lean Axioms.lean
```

The axiom report states that all four theorems depend on no axioms. The generator validates the frozen JSON shape and SHA-linked source before emitting common-scale natural-number endpoints. The Lean result does not validate the interval residual inequalities and does not formalize the manuscript's analytic front end or headline extremal theorem.
