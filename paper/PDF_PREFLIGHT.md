# PDF preflight

Status: `PDF_FROZEN_VISUAL_PREFLIGHT_PASS`

This record binds the accepted manuscript PDF to the exact protected TeX and
bibliography. It records build and presentation evidence only; it is not a
mathematical proof audit, peer review, formal verification, rights clearance,
or public-release authorization.

## Build identity

| Field | Exact value |
|---|---|
| Source head | `fde98a292eb5296fc3c5c81d5bc460358785ac36` |
| GitHub Actions run | `31467621546` |
| Job | `93703718586` |
| Artifact | `9092130926` |
| Artifact ZIP digest | `632a95f8d6d959c409060560d653fb030c6551b5712d0e4f572093f4b598b748` |
| `paper/manuscript.tex` SHA-256 | `467928c40958efa9ba3cbcb78b3c76c22554987c85480d5cac5dc472a2171109` |
| `paper/references.bib` SHA-256 | `81f0b05b1f1b2e24257a9ea77913efb8e0e0cd2981902ae5eb5876a4974dc87a` |
| `paper/manuscript.pdf` SHA-256 | `d4934a0e21faddf4e53ca6cc9d1db63f7a5d968796410960322ce37076e5c8d0` |
| Build-log SHA-256 | `ed39f9a02718d3eaa670a05d2847c9204290450f69d72908f56b86586331c7de` |

The pinned private workflow used `latexmk`/pdfTeX and BibTeX. It completed
without undefined references or citations, multiply defined labels, overfull
or underfull boxes, or TeX errors.

## Public-main reconstruction

| Field | Exact value |
|---|---|
| Public `main` source commit | `e2ce424dca7f9c8c4f405f3d809d866568dc874f` |
| GitHub Actions PDF run | `31524952952` |
| Job | `93890874646` |
| Artifact | `9114593166` |
| Artifact ZIP digest | `d2abb215c1d31e5b19f5b3873554b57a51e698e3a6ca5b2baf1aa038063bf4be` |
| Rebuilt PDF SHA-256 | `4dfc2a052e4e0f07b6676e47096e5505afa29cffbde231880d5ac3ae3226e6f3` |
| Build-log SHA-256 | `fb647b6839e122b0d26214b046ed3a87aebb8e0f5989c83c69ee171dfe37a67f` |

The authenticated artifact download matched GitHub's digest. Its nine
180-DPI page renders are pixel-identical to the tracked PDF's renders. The
byte-level PDF difference is confined to ordinary build metadata; the rebuilt
PDF remains nine-page A4 with blank author/title/subject/keywords, no
encryption, forms, or JavaScript, and its log contains no forbidden diagnostic.

## Structural and metadata inspection

- nine A4 pages, PDF 1.7, 304,342 bytes;
- unencrypted, with no interactive forms or JavaScript;
- blank Title, Subject, Keywords, and Author metadata;
- Creator `LaTeX with hyperref`; Producer `pdfTeX-1.40.29`;
- all 21 fonts embedded, subsetted, and mapped to Unicode;
- searchable text extraction completed successfully.

## Page-by-page visual inspection

Every page was rendered at 180 DPI and inspected. Pages 1 through 9 passed:

- no clipped or overlapping text, equations, footnotes, or page numbers;
- no malformed glyphs, missing symbols, blank pages, or broken citations;
- no bad page break or bibliography-layout defect;
- theorem, equations, numerical margins, and exclusions remain legible.

The authorless draft has a clean full-title running head on even pages,
including pages 6 and 8.  Page numbers and running heads are present and
unclipped wherever the document style calls for them.

## Text, privacy, and rebuild parity

Extracted text, raw PDF strings, source, and PDF metadata were scanned for
private paths, private chat URLs, email addresses, credentials, account
identifiers, placeholders, and author leakage; no finding was detected. The
article body contains no full 64-hex evidence checksum and no opaque internal
citation token. The exact artifact PDF was rendered at 180 DPI and inspected
directly; source, extracted text, and rendered content agree at the audited
editorial scope. No byte-reproducibility claim is made across independent
pdfTeX executions.

```text
TEX_COMPILE_PRIVATE_CI_PASS
TEX_COMPILE_PUBLIC_MAIN_CI_PASS
PDF_PAGE_COUNT: 9
PDF_PAGE_SIZE: A4
PDF_VISUAL_PREFLIGHT: PASS_9_OF_9
PDF_TEXT_EXTRACTION: PASS
PDF_FONT_EMBEDDING: PASS_21_OF_21
PDF_METADATA_PRIVACY: PASS
PDF_FROZEN_VISUAL_PREFLIGHT_PASS
```

## Editorial delta classification

Relative to the hostile-audited pre-editorial source, the current TeX replaces
five full SHA-256 display blocks with precise repository-ledger pointers. The
theorem, proof, formulas, numerical certificate, citations, implications, and
scope are unchanged. The exact private-CI artifact identified above is now the
tracked PDF and passed the complete nine-page presentation and privacy gate.
