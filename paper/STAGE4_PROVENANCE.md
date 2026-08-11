# Public-safe provenance

This file records only public-safe identifiers and cryptographic digests. It
contains no private filesystem paths, browser data, credentials, account
identifiers, or private repository URLs.

## Mathematical source and proof identity

| Object | SHA-256 | Role |
|---|---|---|
| Authoritative target packet | `853ab69e7eeb538b910d770cfd18904a4544fd9c21d20ee876a5837b32f6ebee` | Exact source statement and normalization |
| Candidate-A repaired archive | `38512f9e4eb5d0ea7e2d6d636b83fbae305a8afee5017ef0ac85c7bc162b2ec3` | Canonical primary bytes |
| Candidate-A proof report | `cc76494eb86f09f9c9fe62647f7ddd0151a8cf5587b4f28ec9ef7df5ad2c058a` | Manuscript mathematical source |
| Candidate-A final adjudication | `ec2a644feb578183cb23250e110f449451e64e393fc661b5e1002b8465de8bae` | Mathematical acceptance |
| Candidate-A independent replay evidence | `5b923d9b7c21479b7c0d77fa784d3fc38c6124ff0e50a64839a597c7e138ccac` | Repaired finite-certificate replay |
| Candidate-A fresh replay stdout | `45d3d712c84f5bef38cddbcb5fce0f04bb00d4bc01da79ec390eca82af75ab08` | Exact replay receipt |

## Independent alternate boundary

| Object | SHA-256 | Role |
|---|---|---|
| Candidate-B repaired archive | `edb5ee963af0601aed5a809bb97aa63e0795e44b760ae95f43d69d9c228ad980` | Independent alternate bytes |
| Candidate-B theorem report | `478f62fe0da187c36debc129fda4b576e139476d20b411d03560ee214e77d970` | Independent alternate proof |
| Candidate-B final adjudication | `ac3f70ae8743d1e16bd05a57e924e41622ddbb7ab373fc6068bdd169f48eaec2` | Independent acceptance |

Candidate B is not a source dependency of the manuscript.

## Priority and implication controls

The external Lane-1 report and its narrow sidecar correction are controlling;
the earlier reconstructed Lane-1 replacement is corroborating only. The
Lane-2 and Lane-3 correction receipts change packet integrity from the earlier
sidecar-only protocol failure to pass without altering the substantive search
conclusions.

```text
CONTROLLING_EXTERNAL_LANE_1_SHA256: b02e8c82aced6909e6faad01356a13d69d6d8eff5376a6d145fcc877d6d4f9c5
LANE_1_CORRECTION_RECEIPT_SHA256: e5e9b3f2afc2e510f25ce0f88cecc3cf6534cbd16bcb2b95c40bd8be5ad77732
LANE_2_REPORT_SHA256: 8993162255d8fc1370ed104c9c7747607bea95df8193855ef7a2de66874cf222
LANE_2_CORRECTION_RECEIPT_SHA256: c1bf3bb3bfa686cea88dd4b70cf23d14b4d45e609e451b6db411b37cd6b4f7c2
LANE_3_EXTERNAL_REPORT_SHA256: 6dee187842289b51f6fdcbe30d7327cac0d24bd01878bf38e48a95a82065b460
LANE_3_NORMALIZED_REPOSITORY_COPY_SHA256: 73d3a9eeac2b9a8184a8a6c2d4ed8c06938ecbe2750af6cdc67e3fc75cc152f0
LANE_3_CORRECTION_RECEIPT_SHA256: 35ca3d3f6c0679624df74ad169ee6ca2c305d476a34ebb4155dc2be39d072c1f
UPDATED_PRIORITY_SYNTHESIS_SHA256: c27d3b5145f208af51fff161af3b11abfa776c618a8d148703dece7ed93cfe48
UPDATED_PRIORITY_SYNTHESIS_LEDGER_SHA256: 3ab2ff623f96e011412f720548d62d8293a99ffd2c47c080652e179237ef5527
IMPLICATIONS_AUDIT_SHA256: e4fad00290a31eb136a1acfad4e3d7f47f3151d138ca78b8127b6680b80ffa75
```

## Stage-3 canonical controls

```text
CANONICAL_THEOREM_AND_SCOPE_SHA256: d75280408b6c12a832e49fd808ce9163eab00c4296e398e0f2eaab4c82fb3fc7
CANONICAL_DEPENDENCY_MAP_SHA256: fb3163270790000facc39c0ce14d2292768859c971ce9d0c5f3c22627cc937e3
REFRESHED_CLAIMS_EVIDENCE_MATRIX_SHA256: c98c97e986b1273c2898e9ac4900fa011de03b26c776c55e81c264a70e498bdf
REFRESHED_CANONICAL_MANIFEST_SHA256: 015fe548966e294021c22ff7c885ea61cd113fc904ca2b5e4091a46093469ecc
CANONICAL_LANE_LEDGER_SHA256: 7879a6a3e1f2686b6c1aa3cd1f53982b1a627f0c86f2892a8eb6458b0ab6b1d8
```

## Stage boundary

The Stage-4 package was a manuscript-source freeze.  The current manuscript
is a proof-identical editorial derivative that replaces five full hash blocks
with pointers to this provenance record.  It is not a public release, DOI
deposit, peer-review record, formal proof, or priority timestamp.
