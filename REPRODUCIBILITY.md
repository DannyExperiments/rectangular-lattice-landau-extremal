# Reproducibility

Run the complete public repository gate from the repository root:

```bash
bash scripts/verify_public_repo.sh
```

It verifies:

- exact inventory and SHA-256 ledger parity;
- deterministic public evidence-bundle reconstruction;
- source, certificate, and replay hashes;
- exact 184-box contiguity and midpoint/radius geometry;
- frozen replay markers, counts, exit status, and positive margins;
- theorem/scope/priority/formalization boundaries;
- YAML syntax and pinned workflow definitions;
- local Markdown links, privacy patterns, symlinks, caches, and archives.

The preserved replay was produced with Python and `mpmath==1.3.0` under the
arithmetic contract documented in [verification/README.md](verification/README.md).
The public workflow validates that frozen evidence without fetching or
installing dependencies. A fresh interval execution is a distinct action and
must use an independently reviewed, pinned environment.

The TeX workflow rebuilds the manuscript and rejects unresolved citations or
references, multiply defined labels, TeX errors, and overfull or underfull
boxes. The Lean workflow deterministically regenerates and kernel-checks only
the finite box-geometry module, compares the exact axiom report, and rejects
proof escapes.

Passing these checks establishes byte integrity and the stated finite evidence
scope. It is not external peer review, a formal proof of the analytic theorem,
or proof of absolute historical priority.
