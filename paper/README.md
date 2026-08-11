# Manuscript directory

The proof-identical editorial derivative of the corrected Candidate-A Stage-4 manuscript source is integrated here:

- [manuscript.tex](manuscript.tex), current editorial-derivative SHA-256 `467928c40958efa9ba3cbcb78b3c76c22554987c85480d5cac5dc472a2171109`;
- [references.bib](references.bib), SHA-256 `81f0b05b1f1b2e24257a9ea77913efb8e0e0cd2981902ae5eb5876a4974dc87a`;
- corrected Stage-4 source-package ledger identity `7b15af049c20919d838202ece56a450db9e9f5fea07c3f195ef4cfac833c3b27`.

The [final hostile source re-audit](../audits/public_safe_reports/HOSTILE_STAGE4_FINAL_REAUDIT_2026-08-11.md) passed against the mathematically identical pre-editorial TeX bytes, SHA-256 `3fdfd4bee0a086e54c4faf92b41521f5d8f3947842d7a6532cad90e1c67ab378`.  The current source changes only five displayed full-hash blocks into ledger pointers. Candidate A v2 is the primary proof architecture. Candidate B v2 is mentioned only as an independently audited alternate/verification companion; its proof is not reproduced, imported, or used to patch Candidate A.

The source compiled successfully in private CI and again on public `main`. The tracked [nine-page PDF](manuscript.pdf), SHA-256 `d4934a0e21faddf4e53ca6cc9d1db63f7a5d968796410960322ce37076e5c8d0`, is the accepted editorial artifact and passed the documented [PDF preflight](PDF_PREFLIGHT.md). Five full evidence hashes were moved from the article body to repository ledgers without changing theorem or proof content; the rebuilt artifact passed page-by-page visual, text, font, metadata, and privacy inspection. As in the established repository convention, the article itself remains authorless while [CITATION.cff](../CITATION.cff) records `DannyExperiments` as repository and preferred-citation author. No repository-wide reuse license is granted; the active badges report evidence, PDF-build, and partial finite-geometry checks rather than publication or peer review. See [BUILD.md](BUILD.md), [CLAIM_SCOPE_AND_LIMITATIONS.md](CLAIM_SCOPE_AND_LIMITATIONS.md), and the root [STATUS.md](../STATUS.md).
