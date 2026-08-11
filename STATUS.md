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
| Public-main CI | `PASS_EXACT_MAIN` | Evidence run `31524836315`, PDF run `31524952952`, and Lean run `31525063843` passed on public `main` commit `e2ce424dca7f9c8c4f405f3d809d866568dc874f`. |
| Protected main | `PASS` | Pull requests, exact required checks, up-to-date branches, conversation resolution, linear history, and administrator non-bypass are enforced; force pushes and deletions are disabled. |
| Public release | `V1_RELEASE_AUTHORIZED__PUBLICATION_PENDING` | Visibility and public-main CI passed; immutable tag/assets, DOI, and external notice are not yet claimed. |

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

## Remaining external gates

1. Merge this public-status and badge closure through protected `main` after all
   three exact-head workflows pass.
2. Create and anonymously re-download an immutable `v1.0.0` release with the
   exact audited assets.
3. Deposit the exact release to Zenodo only after duplicate and metadata checks.
4. Add resolving DOI metadata through a separate protected pull request.
5. Post an external problem-page notice only after separate approval.
