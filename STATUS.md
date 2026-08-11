# Status

## Current classification

| Gate | Status | Meaning |
|---|---|---|
| Mathematical candidate | `MATH_AUDIT_PASS` | Two independently audited architectures establish the same exact theorem without cross-patching. |
| Canonical proof | `CANDIDATE_A_V2` | Candidate A is the manuscript proof. |
| Independent alternate | `CANDIDATE_B_V2_PRIVATE_COMPANION` | Candidate B remains a separate private companion architecture. |
| Scope | `PASS` | The headline, equality case, prerequisites, consequences, and exclusions are frozen. |
| Priority | `PASS_WITH_BOUNDED_SEARCH` | The global inequality and rigidity appear new after the documented search through 2026-08-11; the square value and endpoint limits are prior. |
| Manuscript | `PASS` | The exact TeX and nine-page A4 PDF passed source comparison, clean build, and page-by-page preflight. |
| Candidate-A public evidence | `SANITIZED_SUBSET_INTEGRATED` | Only the verifier, certificate data, expected output, and public-safe replay transcript are included. Raw/private receipts and packets are excluded. |
| Preserved replay | `PASS_184_OF_184` | The public validator checks the recorded 184 horizontal and 184 vertical box results and strictly positive margins. It is preserved-log validation, not a fresh execution. |
| Formalization | `FORMALIZATION_PARTIAL` | Lean kernel-checks finite certificate geometry only; the analytic theorem is not formalized. |
| External peer review | `NOT_PERFORMED` | Internal audits are not peer review. |
| Authorship | `DANNYEXPERIMENTS_APPROVED` | Repository and preferred-citation authorship use the owner's established public convention. |
| License | `NO_REPOSITORY_WIDE_LICENSE__ALL_RIGHTS_RESERVED` | No reuse license is granted. Third-party publications are not redistributed. |
| Private evidence | `PERMANENTLY_PRIVATE` | Raw prompts, receipts, source packets, private logs, and superseded artifacts remain outside this tree. |
| Public-candidate history | `CLEAN_ROOT_PASS` | The sanitized tree is public from a new clean root; the evidence repository remains permanently private. |
| Public-main CI | `PASS_EXACT_MAIN` | Evidence run `31527852939`, PDF run `31527852954`, and Lean run `31527853035` passed on release commit `a944eff1c43d9436ccf91388f088c6c7cf2bafa1`. |
| Protected main | `PASS` | Pull requests, exact required checks, up-to-date branches, conversation resolution, linear history, and administrator non-bypass are enforced; force pushes and deletions are disabled. |
| Public release | `V1_RELEASE_PUBLISHED` | Immutable GitHub Version 1.0.0 was published from commit `a944eff1c43d9436ccf91388f088c6c7cf2bafa1` on 2026-08-11; all six public assets were anonymously re-downloaded and hash-verified. |
| DOI | `DOI_DEPOSITED` | Version DOI `10.5281/zenodo.21893919` and concept DOI `10.5281/zenodo.21893918` resolve; DataCite reports both findable, and all six Zenodo files match the GitHub release bytes. |

## Exact theorem boundary

The repository proves the fixed-cell-diagonal rectangular-lattice maximum and
the square-only equality case. It does not determine the full Landau constant,
optimize arbitrary Bravais lattices, prove global aspect-ratio monotonicity,
provide a certificate-free proof, or solve a second named open problem.

## Approved priority wording

> The global all-rectangles inequality and square-only equality appear new
> after a documented three-lane search through 2026-08-11. The exact square
> value and endpoint limits are earlier results and are attributed accordingly.
> This bounded search does not establish absolute priority.

## Release state

`DOI_DEPOSITED`, `PUBLIC_TIMESTAMPED`, `MANUSCRIPT_PASS`,
`FORMALIZATION_PARTIAL`, and `PASS_WITH_BOUNDED_SEARCH`.

The immutable
[`v1.0.0` release](https://github.com/DannyExperiments/rectangular-lattice-landau-extremal/releases/tag/v1.0.0)
and Zenodo deposit are complete. Repository release immutability and protected
`main` remain enabled. External problem-page notice is the only remaining
release-adjacent gate and requires separate approval.
