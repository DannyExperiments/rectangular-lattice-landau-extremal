# The rectangular-lattice Landau extremal

[![Verify public evidence](https://github.com/DannyExperiments/rectangular-lattice-landau-extremal/actions/workflows/verify.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/rectangular-lattice-landau-extremal/actions/workflows/verify.yml)
[![PDF build](https://github.com/DannyExperiments/rectangular-lattice-landau-extremal/actions/workflows/pdf.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/rectangular-lattice-landau-extremal/actions/workflows/pdf.yml)
[![Partial finite-geometry Lean check](https://github.com/DannyExperiments/rectangular-lattice-landau-extremal/actions/workflows/lean.yml/badge.svg?branch=main)](https://github.com/DannyExperiments/rectangular-lattice-landau-extremal/actions/workflows/lean.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.21893918-blue.svg)](https://doi.org/10.5281/zenodo.21893918)

## Explore the proof in 3D

![Animated diagram. Lower layer: aspect t. Upper layer: aspect 1/t. Red diagonals have length 1.](visualization/proof.gif)

The two layers show rectangular lattices with sides normalized to unit diagonal. Passing from one layer to the other interchanges the sides. At t = 1 the two normalized cells agree and the theorem gives the unique maximum of the covering derivative. Layer height separates the two views. The analytic inequality establishing maximality is proved in the paper.

[Download the interactive explorer](https://raw.githubusercontent.com/DannyExperiments/rectangular-lattice-landau-extremal/main/visualization/explorer.zip). Unzip and open `explorer.html` in a browser to rotate the view and select a stage. It works offline. [View the HTML source](visualization/explorer.html). [Read the proof](PROBLEM_AND_PROOF.md) · [Paper (PDF)](paper/manuscript.pdf) · [Version DOI](https://doi.org/10.5281/zenodo.21893919)

## Problem and answer

For (a,b>0) with (a^2+b^2=1), let

\[
\Lambda_{a,b}=a\mathbb Z+i b\mathbb Z
\]

and let (f_{a,b}:\mathbb D\to\mathbb C\setminus\Lambda_{a,b}) be the
normalized universal covering map satisfying

\[
f_{a,b}(0)=\frac{a+i b}{2},\qquad f'_{a,b}(0)>0.
\]

Eremenko asked for the maximum of (f'_{a,b}(0)) under the fixed cell-diagonal normalization
(not an area normalization). The answer proved in the manuscript is

\[
f'_{a,b}(0)\le
\frac{\Gamma(1/4)^2}{2\sqrt2\,\pi^{3/2}},
\]

with equality if and only if (a=b=1/\sqrt2). Thus the square is the unique
maximizing rectangular lattice.

The exact square value and the two degeneration limits (2/\pi) are prior
results and are credited accordingly. The global inequality and square-only
equality appear new after a documented three-lane search through 11 August
2026; absolute historical priority is not claimed.

## Read the result

- [Manuscript PDF](paper/manuscript.pdf)
- [TeX source](paper/manuscript.tex)
- [Problem and proof architecture](PROBLEM_AND_PROOF.md)
- [Claim scope and limitations](paper/CLAIM_SCOPE_AND_LIMITATIONS.md)
- [Claims/evidence matrix](CLAIMS_EVIDENCE_MATRIX.md)

Candidate A is the canonical manuscript proof. Candidate B is retained in the
private evidence case as an independent alternate architecture; neither proof
is used to patch the other.

## Reproduce the public evidence

```bash
bash scripts/verify_public_repo.sh
```

The public verification checks the exact inventory and hashes, sanitized
Candidate-A certificate geometry, preserved replay transcript, public claim
boundaries, deterministic evidence bundle, workflow definitions, privacy
rules, and repository links. The finite interval certificate is load-bearing.
The public replay validator verifies the frozen transcript and all 184 box
records; it does not execute the analytic proof or replace mathematical review.

## Formalization scope

The Lean 4 module checks only the finite 184-box endpoint geometry: box count,
nonemptiness, adjacency, global endpoints, and midpoint/radius identities. It
does not formalize the analytic reductions or the headline theorem. Aristotle
has not returned a proof, so no Aristotle or headline-formalization claim is
made.

## Release status

This clean-history public repository was assembled from a permanently private
evidence case. Raw conversations, receipts, private audit packets, and
unrestricted logs are excluded. All three scoped workflows pass on public
`main`; the Lean badge covers only finite 184-box geometry, not the analytic
theorem. Repository authorship follows the established `DannyExperiments`
convention. No repository-wide reuse license is granted; all rights are
reserved.

The exact release is archived as the
[immutable GitHub Version 1.0.0 release](https://github.com/DannyExperiments/rectangular-lattice-landau-extremal/releases/tag/v1.0.0)
and at the [version DOI](https://doi.org/10.5281/zenodo.21893919). The
[concept DOI](https://doi.org/10.5281/zenodo.21893918) represents all Zenodo
versions. External problem-page notice remains a separate, uncompleted gate.
See [STATUS.md](STATUS.md).
