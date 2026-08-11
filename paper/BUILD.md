# Source build instructions

This directory began as a Stage-4 source freeze. The exact frozen source was
subsequently compiled in private GitHub Actions.  The tracked
`paper/manuscript.pdf`, SHA-256
`d4934a0e21faddf4e53ca6cc9d1db63f7a5d968796410960322ce37076e5c8d0`,
is the accepted editorial artifact. Five full evidence hashes were moved from
article-body display blocks to the repository ledgers without changing the
theorem or proof, and the resulting source was rebuilt and inspected.

## Expected toolchain

- a standard current TeX Live distribution;
- `latexmk`, or `pdflatex` plus `bibtex`;
- the standard packages `amsmath`, `amssymb`, `mathtools`, `geometry`,
  `microtype`, and `hyperref`.

## Rebuild command

Run from the `paper/` directory:

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error manuscript.tex
```

The equivalent explicit sequence is:

```sh
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
bibtex manuscript
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
pdflatex -interaction=nonstopmode -halt-on-error manuscript.tex
```

## Accepted private CI build

`PRIVATE_CI_EXACT_HEAD_ALL_THREE_PASS`

The repository-local `.github/workflows/pdf.yml` ran the exact `latexmk`
command above against `paper/manuscript.tex`; `latexmk`
automatically invokes BibTeX for `paper/references.bib`. The workflow rejects
undefined references or citations, multiply defined labels, overfull or
underfull boxes, and TeX errors before uploading only `manuscript.pdf` and
`manuscript.log` with a seven-day retention period.

The editorial source head
`fde98a292eb5296fc3c5c81d5bc460358785ac36` passed evidence run
`31467621597`, Lean run `31467621455`, and PDF run `31467621546`.
The accepted PDF is artifact `9092130926` from PDF job `93703718586`; its
exact archive, log, source, and PDF identities are recorded in
`PDF_PREFLIGHT.md`.
The workflow does not run the mathematical verifier. Public release requires
the separate evidence and scoped-Lean workflows plus the release gates.

## Public-main rebuild

After visibility changed, public `main` commit
`e2ce424dca7f9c8c4f405f3d809d866568dc874f` passed evidence run
`31524836315`, PDF run `31524952952`, and scoped-Lean run `31525063843`.
The PDF run produced artifact `9114593166`, archive SHA-256
`d2abb215c1d31e5b19f5b3873554b57a51e698e3a6ca5b2baf1aa038063bf4be`.
Its rebuilt PDF differs bytewise only through ordinary build metadata; all nine
180-DPI page renders are pixel-identical to the tracked audited PDF, and the
fresh log contains none of the workflow's forbidden TeX diagnostics.

## Completed post-build checks

1. TeX and BibTeX exited successfully with no forbidden diagnostics.
2. The document is `amsart`, A4, nine pages, unencrypted, and contains no
   forms or JavaScript.
3. Every page was rendered at 180 DPI and inspected; no clipping, overlap,
   malformed glyph, bad break, or layout defect was found.
4. Text extraction, equations, bibliography, fonts, and metadata passed.
5. Title, subject, keywords, and author metadata are blank; no author command
   or private identifier appears.
6. The rendered theorem, numerical margins, evidence references, and exclusions
   match the frozen source. A second independent build had byte-identical
   extracted text and pixel-identical 180-DPI page renders.
7. The accepted PDF is protected by the repository checksum ledger and
   verifier. See [PDF_PREFLIGHT.md](PDF_PREFLIGHT.md).

Do not install or update TeX packages merely to build this source without a
separate dependency review.
