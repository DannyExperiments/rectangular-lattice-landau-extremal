# AMR-036-0038 — Lane 2 theorem-collision audit

## Identical or stronger theorem search for C1–C3

**Search horizon:** public material available through 2026-08-10  
**Search ending time:** 2026-08-10T17:52:37Z  
**Method:** theorem-level inspection of original papers or official full-text versions where retrievable; search snippets and database labels were used only to discover sources.

## Bottom-line determination

The bounded public-source search retrieved two genuine precedents under explicit normalization:

1. **C0 is prior.** The exact square-lattice value follows from Toshiyuki Sugawa's 2002 exact hyperbolic-density formula for the once-punctured square torus, or directly from the square computation in Baernstein–Eremenko–Fryntov–Solynin (2005), after the scale conversion stated below.
2. **C3 is prior.** Baernstein–Eremenko–Fryntov–Solynin (2005) prove the raw rectangular-cover limits `a(0)=4` and `a(k)~4k`; after converting their lattice `2πk Z + 2πi Z` to `a^2+b^2=1`, these give both endpoint limits `2/π`.

No retrieved source states or proves **C1+C2**—the all-rectangle normalized derivative inequality together with the complete square-only equality classification. The closest source, Baernstein–Eremenko–Fryntov–Solynin (2005), writes the normalization-equivalent global inequality explicitly but labels it **Conjecture**. Eremenko (2011) says the square-extremality conjecture is still unproved and supplies analysis and numerical evidence, not the global theorem. Later exact extremal theorems found for heat kernels, theta functions, Gaussian sums, or Laplace determinants concern different invariants; none supplies a proved identity or monotone implication to the covering derivative.

Accordingly, the collision classification is **PRIOR_PARTIAL_ONLY**. The `NONE_RETRIEVED` findings below are bounded-search statements, not proof of novelty, priority, or nonexistence of an inaccessible result.

---

## Packet integrity and scope reconstruction

### Integrity results

- Uploaded archive examined: `AMR-036-0038_Q10_LITERATURE_PRIORITY_3LANE_2026-08-10(1).zip`.
- Independently observed SHA-256: `630d5edc49bde3678b4c33b630db22b633b0eb125996c2ce27e327da073b2bc7`.
- ZIP structural test: **PASS**; all 11 members tested without CRC/decompression errors.
- Internal `SHA256SUMS.txt`: **PASS**; all ten covered members matched.
- Prompt ledger: **PASS**; exactly three prompt paths were present.
- Required adjacent detached `.zip.sha256` sidecar: **MISSING**. No adjacent `.sha256`, `.sha256sum`, or named archive sidecar was present in the upload directory. The outer archive hash was therefore computed independently but could not be checked against the packet's required detached authority.
- Overall packet-integrity field is consequently **FAIL**, solely because the mandatory detached sidecar was absent. This does not negate the successful ZIP and internal-ledger checks.

### Every archive member read

1. `ARCHITECTURE_SEARCH_INDEX.md`
2. `BUILD_RECIPE.md`
3. `MANIFEST.json`
4. `PRIVACY_SCAN.md`
5. `PROMPT_ALLOWLIST_AND_LEDGER.json`
6. `READ_FIRST.md`
7. `SHA256SUMS.txt`
8. `SOURCE_AND_CLAIM_SCOPE.md`
9. `prompts/LANE_1_OFFICIAL_STATUS_CHRONOLOGY.md`
10. `prompts/LANE_2_IDENTICAL_STRONGER_COLLISION.md`
11. `prompts/LANE_3_ARCHITECTURE_COMPONENT_PRIORITY.md`

The other two lane prompts were read only because the packet protocol required every member to be read. They were not used as evidence or as task instructions.

### Controlling claims reconstructed from `SOURCE_AND_CLAIM_SCOPE.md`

For

\[
\Lambda_{a,b}=a\mathbb Z+i b\mathbb Z,
\qquad a,b>0,
\qquad a^2+b^2=1,
\]

let

\[
f_{a,b}:\mathbb D\longrightarrow\mathbb C\setminus\Lambda_{a,b},
\qquad
f_{a,b}(0)=\frac{a+ib}{2},
\qquad
f'_{a,b}(0)>0.
\]

The comparison constant is

\[
M_\square=
\frac{\Gamma(1/4)^2}{2\sqrt2\,\pi^{3/2}}
=
\frac{\sqrt{\pi/2}}{\Gamma(3/4)^2}
\approx 0.8346268416740732.
\]

The claims are:

- **C0:** the square datum `f'_{1/√2,1/√2}(0)=M_□`;
- **C1:** `f'_{a,b}(0)≤M_□` for every normalized rectangle;
- **C2:** equality in C1 iff `a=b=1/√2`;
- **C3:** both degenerating endpoint limits equal `2/π`, which is strictly below `M_□`.

The 2009 original problem note itself uses exactly the deleted-plane-lattice object, the center base point, the condition `a²+b²=1`, and a positive real derivative; it asks to maximize the derivative and does not state a solution theorem.[S1]

---

## Exact comparison principles

A source was counted as identical or stronger only after all of the following were matched or explicitly converted:

- deleted plane lattice versus punctured quotient torus;
- the center base point;
- universal-cover derivative magnitude and phase normalization;
- scale constraint or an explicit scale map;
- quantification over every positive aspect ratio;
- inequality direction and exact constant;
- attainment and complete equality classification;
- endpoint limits as a separate claim;
- rigorous theorem rather than conjecture, graph, numerical table, or local result.

A theorem for another torus functional was not treated as stronger merely because the square also extremizes that functional. A stronger collision would require a proved implication chain to `f'_{a,b}(0)`.

---

THEOREM_COMPARISON_TABLE:

| Source and original theorem/page statement | Object, normalization, and date | C0 | C1 | C2 | C3 | Exact classification |
|---|---|---:|---:|---:|---:|---|
| **Sugawa (2002), Corollary 4 and (1.3), journal p. 53 / PDF p. 3.** Corollary 4 says the hyperbolic density of `X=(C\L)/L`, `L=Z[ai]`, has its unique minimum at `[(1+ai)/2]`. For `a=1`, (1.3) gives `ρ_{X0}([(1+i)/2])=2π^{3/2}/Γ(1/4)^2`.[S3] | Once-punctured **quotient** rectangular torus; curvature `−4` convention. Published in *Kyungpook Math. J.* 42 (2002), 51–60. The plane-cover and scale derivation is given in the next table. | **YES**, after quotient and `1/√2` scaling. | **NO.** The result varies the point inside one fixed torus, not the aspect ratio among tori. | **NO.** Unique center minimum within each fixed torus is not square-only equality across aspect ratios. | **NO.** | Rigorous square datum and within-torus center theorem only. Earliest fully inspected original source retrieved for C0 under an explicit same-normalization derivation. |
| **Baernstein II–Eremenko–Fryntov–Solynin (2005), §§8–11, journal pp. 127–133 / PDF pp. 15–21.** For lattice `2πkZ+2πiZ`, the paper defines raw derivative `a(k)`, proves `a(k^{-1})=k^{-1}a(k)`, states `a(0)=4` and `a(k)~4k`, and computes `a(1)=B(1/4,1/4)`.[S4] The global statement appears under the literal heading **“Conjecture”** and is written `a(k)≤2^{-1/2}(1+k²)^{1/2}a(1)`.[S5] | Deleted **plane** rectangular lattice, center base point, positive derivative. Manuscript carries date 2004-11-24; journal publication is *Ann. Acad. Sci. Fenn. Math.* 30 (2005), 113–133. Exact first-public day was not retrieved. | **YES**, exactly after scaling. | **NO as theorem.** The formula is normalization-equivalent to C1 but explicitly conjectural. The authors say it is true for small `k`, yielding only a restricted endpoint regime. | **NO as theorem.** The conjectural prose selects the square, but there is no proved global iff equality theorem. | **YES**, after explicit scaling; both endpoint limits follow. | Closest prior source: C0+C3 rigorous, restricted-aspect C1 partial, full C1+C2 conjectural. |
| **Eremenko problem note (2009), p. 1.** It asks to maximize `f'_a(0)` for `Λ={an+ibm}`, `a²+b²=1`, with `f_a(0)=(a+ib)/2` and `f'_a(0)>0`.[S1] | Exact target object and normalization. Dated 2009-12-02. | Context only. | **NO theorem.** | **NO theorem.** | **NO theorem.** | Original problem statement, not a collision. |
| **Eremenko (2011), Introduction and numerical sections.** The introduction calls square extremality natural and says, in exact words, **“This is still unproved.”**[S6] The paper repeats the raw reciprocity and strip limits and studies the accessory-parameter problem numerically.[S7] | Deleted plane rectangular lattice; raw scale `2πk,2πi`. arXiv v1 submitted 2011-10-12, v2 2011-10-14.[S8] | Repeats/uses square computation, but some displayed decimal normalizations are internally inconsistent by a factor two and are not used here as authority. | **NO.** Numerical graph/analysis only; paper expressly says unproved. | **NO.** | **YES**, by the repeated raw limits plus the same scale conversion; not the earliest source retrieved. | Analytic and numerical partial result, not C1+C2. |
| **Baernstein–Vinson (1998), “Local Minimality Results Related to the Bloch and Landau Constants,” pp. 55–89.** Later primary sources describe a strict local extremum for the hexagonal lattice in the unrestricted lattice problem.[S9] | Different extremal geometry (hexagonal, unrestricted lattices) and local scope. Full chapter was paywalled, so exact theorem text was not inspected. | Not established for this square datum from the accessible material. | **NO verified implication.** | **NO verified implication.** | **NO.** | Related local result only; exact relation beyond accessible abstract/citations remains unresolved. |
| **Faulhuber (published online 2020; volume 2021), §7.** The paper computes the square-torus covering-radius-one value `|f'_□(0)|=2G` and calls it the exact value for the **conjectured** solution to Eremenko's problem.[S10] | Square torus at covering radius 1; factor-two larger than the packet's diagonal-one scale. Published 2020-03-27; *Ramanujan J.* 54 (2021), 1–27. | **YES**, differently scaled, with explicit factor conversion. | **NO.** The source calls it conjectured and does not prove cross-aspect hyperbolic-cover extremality. | **NO.** | **NO new endpoint theorem.** | Exact square constant and a different heat-kernel extremal theory; no C1+C2 collision. |
| **Faulhuber (published online 2020; volume 2021), Theorem 1.1.** For unit-area rectangular tori, `det' Δ_α=α|η(α i)|^4≤|η(i)|^4`, equality iff `α=1`.[S11] | Laplace–Beltrami determinant on a compact flat quotient torus, not hyperbolic density of a punctured torus or derivative of its universal cover. Published 2020-03-28; *Math. Z.* 297 (2021), 175–195. | **NO direct C0 statement.** | **NO implication supplied.** The author explicitly says the depth of the connection to the Landau conjecture is unclear.[S11] | **NO implication supplied.** | **NO.** | Rigorous square extremality for a different invariant. Not stronger than C1+C2 without a missing bridge theorem. |
| **Martin (2019), punctured-torus/cross-ratio work; later theta/Gaussian-sum papers including arXiv:2110.06008.** | Cross-ratio distributions, heat kernels, Gaussian lattice sums, theta functions, or flat-torus invariants. | At most related constants or square data. | **NO retrieved implication.** | **NO retrieved implication.** | **NO.** | Near hits by vocabulary and modular structure, but mathematically different targets. |

### Earliest-source conclusions from the comparison table

- **Earliest fully inspected C0 derivation retrieved:** Sugawa (2002), Corollary 4 and equation (1.3), followed by the explicit quotient/scale conversion below. Hempel (1979) and Jenkins (1981) are earlier ancestors for the exact twice-punctured-plane metric formula, but the original theorem pages needed to certify the complete C0 derivation were not retrievable in this search. Historical earliest C0 therefore remains unresolved beyond the earliest fully inspected source.
- **Earliest verified C3 derivation retrieved:** Baernstein II–Eremenko–Fryntov–Solynin (2005), §§8–11, after scaling.
- **Earliest identical C1+C2 theorem:** none retrieved.
- **Earliest stronger C1+C2 theorem:** none retrieved.

---

NORMALIZATION_DERIVATION_TABLE:

| Conversion | Exact derivation | Consequence for collision testing |
|---|---|---|
| **Scale covariance of a universal-cover derivative** | If `F:D→Ω` is a universal cover and `s>0`, then `sF:D→sΩ` is a universal cover, `(sF)(0)=sF(0)`, and `(sF)'(0)=sF'(0)`. Rotation/precomposition by a disk rotation fixes `0` and makes the derivative positive real without changing its magnitude. | Results stated at another positive lattice scale count only after multiplying the derivative by the same scale factor. |
| **Plane lattice complement versus punctured quotient torus** | For a lattice `L`, the quotient map `q:C\L→(C\L)/L` is an unbranched local biholomorphism with local derivative modulus `1`. If `F:D→C\L` is universal, then `q∘F` universally covers the punctured torus; conversely universal covers are equivalent by uniqueness. At corresponding center lifts, derivative magnitudes agree. | Sugawa's quotient-torus density theorem applies to the deleted-plane-lattice cover after this explicit local-cover conversion. |
| **Hyperbolic density versus derivative** | Sugawa uses the curvature `−4` convention `ρ_Ω(F(ζ))|F'(ζ)|=1/(1−|ζ|²)` for a universal cover. At `ζ=0`, `|F'(0)|=1/ρ_Ω(F(0))`. | Reciprocal center density is exactly the raw universal-cover derivative. |
| **Sugawa square formula to C0** | Sugawa gives `ρ_{X0}([(1+i)/2])=2π^{3/2}/Γ(1/4)^2` for `L=Z[i]`. Therefore the raw unit-square derivative is `Γ(1/4)^2/(2π^{3/2})`. Scaling `Z[i]` by `1/√2` enforces `a²+b²=1` and multiplies the derivative by `1/√2`, giving `Γ(1/4)^2/(2√2π^{3/2})=M_□`. Euler reflection, `Γ(1/4)Γ(3/4)=π√2`, gives the packet's second expression `√(π/2)/Γ(3/4)^2`. | **C0 verified as prior.** |
| **2005 source scale to packet scale** | Source lattice: `L_k=2πkZ+2πiZ`. Multiply by `s_k=1/(2π√(1+k²))`. Then packet side lengths are `a=k/√(1+k²)` and `b=1/√(1+k²)`, so `a²+b²=1`. If the source raw derivative is `a_src(k)`, the packet derivative is `D_pkt(k)=a_src(k)/(2π√(1+k²))`. | Makes the 2005 statements directly comparable to C0–C3. Interchanging sides replaces `k` by `1/k` and leaves `D_pkt` invariant. |
| **2005 square value to C0** | `a_src(1)=B(1/4,1/4)=Γ(1/4)^2/√π`. Hence `D_pkt(1)=a_src(1)/(2π√2)=Γ(1/4)^2/(2√2π^{3/2})=M_□`. | Independent direct-plane-lattice C0 precedent. |
| **2005 global conjecture to exact C1 formula** | Divide `a_src(k)≤2^{-1/2}√(1+k²)a_src(1)` by `2π√(1+k²)`. The result is `D_pkt(k)≤a_src(1)/(2π√2)=M_□`. Conversely multiplying C1 by the same factor recovers the source formula. | The 2005 conjecture is **exactly normalization-equivalent to C1**, but remains a conjecture and therefore is not a theorem collision. |
| **2005 endpoint statements to C3** | As `k→0+`, `a_src(k)→4`, so `D_pkt(k)→4/(2π)=2/π`. As `k→∞`, `a_src(k)~4k` and `√(1+k²)~k`, so `D_pkt(k)→4/(2π)=2/π`. These correspond respectively to one side length tending to `0` and the other to `1`; inversion swaps the endpoints. | **C3 verified as prior.** The strict comparison follows from `M_□=B(1/4,1/4)/(2π√2)>2/π`; for example, symmetry of the beta integral gives `B(1/4,1/4)>8·2^{-1/4}>4√2`. |
| **Faulhuber covering-radius scale** | For the square lattice with covering radius `1`, the diagonal half-length is `1`, so its side length is `√2`; the packet square has side `1/√2`. The scale ratio is `2`, hence Faulhuber's `|f'_□(0)|=2G` becomes `G=M_□` in the packet scale. | Exact square constant only; it does not create a global theorem. |
| **2011 displayed numerical normalization** | The 2011 paper's stated diagonal normalization and exact square formula should yield `M_□≈0.834627`, while a displayed graph reports approximately `1.6693=2M_□`; another decimal near the raw square value is also mistyped. | The 2011 numerical graph is not used to establish normalization, C0, or a theorem collision. Its explicit “still unproved” statement controls C1+C2 classification. |

---

FORWARD_BACKWARD_CITATION_CHAIN:

| Direction | Source/node | What the cited original contributes | Effect on C0–C3 |
|---|---|---|---|
| Backward | **Rademacher (1943), “On the Bloch–Landau constant.”** | Classical explicit lattice-cover construction for the Landau candidate, primarily hexagonal. Original full text was not retrieved. | Historical method/source context, not a verified rectangular C1+C2 theorem. |
| Backward | **Agard (1968); Hempel (1979); Jenkins (1981).** | Explicit or sharp information for the hyperbolic metric of `C\{0,1}`. Sugawa and the 2005 paper use this ancestry for exact constants. Hempel's full paper was blocked; Jenkins metadata/extract was accessible but not enough to certify the complete square-lattice conversion from its original theorem page. | Possible earlier ancestry of C0; earliest exact original derivation under the packet normalization remains unresolved before Sugawa 2002. No evidence of C1–C3 global rectangle comparison. |
| Backward | **Sugawa (2002).** | Unique center minimum on each punctured rectangular torus and exact square center density. | C0 after explicit conversion; no cross-aspect C1/C2 and no C3. |
| Backward / direct precursor | **Baernstein–Eremenko–Fryntov–Solynin (2005).** | Raw reciprocity, square value, endpoint degeneration, and the exact global rectangular inequality labeled as a conjecture. | C0 and C3 prior; restricted-aspect partial C1; no theorem-level C1+C2. |
| Direct problem | **Eremenko (2009).** | Exact target problem statement. | No theorem. |
| Forward | **Eremenko (2011), arXiv:1110.2696.** | Accessory-parameter formulation, analysis, and numerical computation; explicitly says square extremality is unproved. | Confirms the 2005 global statement remained conjectural in 2011; repeats C3-scale asymptotics. |
| Forward | **Martin (2019), random ideal quadrilaterals/cross-ratio distribution and punctured tori.** | Punctured-torus geometry and probability, not the center conformal-radius comparison. | No implication to C1+C2 retrieved. |
| Forward | **Faulhuber (2020/2021), heat-kernel paper.** | Exact heat extrema and exact square covering constant; calls Eremenko's value conjectural. | C0 in another scale; no C1+C2 theorem. |
| Forward | **Faulhuber (2020/2021), determinant paper.** | Global square-only maximum for a flat-torus Laplace determinant. | Different invariant; author states the connection to the Landau conjecture is unclear. No implication chain. |
| Forward | **Later theta/Gaussian-sum/AGM literature, including arXiv:2110.06008 and searches through 2026-08-10.** | Strong square/hexagonal extremal theorems for Gaussian sums, theta functions, frame bounds, and related constants. | No retrieved theorem identifies these quantities with the punctured-torus hyperbolic center density for all aspect ratios or proves a monotone implication to it. |
| Current author status check | **Eremenko's maintained unsolved-problems page.** | As retrieved at the cutoff, “Find the maximum of one function of one variable” remains listed without a solved/counterexample annotation, whereas several neighboring entries have explicit resolution annotations.[S2] | Supporting chronology only. It is not evidence that an inaccessible solution cannot exist. |

The backward chain explains why the exact square constant and endpoint asymptotics predate the candidates. The forward chain did not retrieve a source that upgrades the 2005 conjecture to a theorem.

---

## Stronger-result implication audit

A source was tested as “stronger” only if a complete derivation to C1+C2 could be written. The main tempting candidates fail as follows:

1. **An all-lattice Landau extremal theorem** would indeed imply the rectangular inequality after restricting to rectangular lattices and matching covering-radius scale. No such theorem was retrieved; the all-lattice statement remains presented as Rademacher's conjecture in the inspected modern sources.
2. **Sugawa's unique center theorem** proves that, for a fixed rectangular torus, the center maximizes the universal-cover derivative over the base point. It leaves the aspect-ratio function `a↦f'_{a,b}(0)` completely uncompared. There is no implication to C1 or C2.
3. **Heat-kernel extremality** proves that the square optimizes certain minimum/maximum temperatures among unit-area rectangular tori. The inspected paper links constants at the square but does not establish equality of the heat functional with the hyperbolic covering derivative as a function of aspect ratio. Equality at one parameter is not a functional identity.
4. **Laplace-determinant extremality** proves an eta-function inequality with square-only equality. The object is the spectral determinant of a compact flat torus. The target is the conformal radius of a punctured torus/deleted lattice. No proved order-preserving map between these functionals was supplied; the author expressly describes the connection as unclear.
5. **Theta/Gaussian-sum monotonicity** provides global square extremality for specific theta products and Gaussian lattice sums. A derivation to C1 would require an exact formula expressing the target derivative in one of those quantities for all aspect ratios, or a proved comparison theorem. None was retrieved.
6. **Local lattice minimality/maximality** does not imply global extremality or exclude a second equality aspect ratio. It therefore cannot supply C1+C2.

No source passed the stronger-result implication test.

---

THEOREM_LEVEL_SOURCE_TABLE:

| ID | Source | First-public/publication information verified | Original statement inspected? | Relation to claims |
|---|---|---|---|---|
| S1 | A. Eremenko, **“Find maximum of one function of one variable,”** problem note, 2 Dec. 2009.[S1] | PDF itself dated 2009-12-02. | Yes, complete two-page PDF. | Exact target problem; no theorem. |
| S2 | A. Eremenko, **“My favorite unsolved problems.”**[S2] | Live author page retrieved through cutoff. | Yes. | Current supporting status context only; not absence proof. |
| S3 | T. Sugawa, **“Estimates of Hyperbolic Metric with Applications to Teichmüller Spaces,”** *Kyungpook Math. J.* 42 (2002), 51–60.[S3] | Journal year 2002; journal metadata located a 2002 publication date. | Yes, full PDF; Cor. 4 and (1.3). | Earliest fully inspected C0 source retrieved; fixed-torus center theorem only. |
| S4/S5 | A. Baernstein II, A. Eremenko, A. Fryntov, A. Solynin, **“Sharp estimates for hyperbolic metrics and covering theorems of Landau type,”** *Ann. Acad. Sci. Fenn. Math.* 30 (2005), 113–133.[S4][S5] | PDF manuscript date 2004-11-24; journal publication 2005. Exact first-public day unresolved. | Yes, full author PDF. | C0 and C3 rigorous; exact C1 formula conjectural; small-aspect partial only. |
| S6–S8 | A. Eremenko, **“On the hyperbolic metric of the complement of a rectangular lattice,”** arXiv:1110.2696.[S6][S7][S8] | v1 2011-10-12; v2 2011-10-14. | Yes, full PDF and arXiv record. | Explicitly unproved C1/C2; analytic/numerical work; repeated raw endpoint behavior. |
| S9 | A. Baernstein and J. Vinson, **“Local Minimality Results Related to the Bloch and Landau Constants,”** in *Quasiconformal Mappings and Analysis* (1998), 55–89, DOI `10.1007/978-1-4612-0605-7_7`.[S9] | Chapter publication 1998. | Abstract/metadata and descriptions in later originals; full theorem text inaccessible. | Local hexagonal/unrestricted-lattice result; no verified target collision. |
| S10 | M. Faulhuber, **“An application of hypergeometric functions to heat kernels on rectangular and hexagonal tori and a ‘Weltkonstante’,”** *Ramanujan J.* 54 (2021), 1–27, DOI `10.1007/s11139-019-00224-2`.[S10] | Published/version of record 2020-03-27; issue January 2021. | Yes, open full text. | Exact square candidate at covering-radius scale; target remains called conjectural. |
| S11 | M. Faulhuber, **“Extremal determinants of Laplace–Beltrami operators for rectangular tori,”** *Math. Z.* 297 (2021), 175–195, DOI `10.1007/s00209-020-02507-7`.[S11] | Published/version of record 2020-03-28; issue February 2021. | Yes, open full text; Thm. 1.1. | Square-only theorem for a different invariant; no implication to C1+C2. |
| S12 | G. J. Martin, **“Random ideal hyperbolic quadrilaterals, the cross ratio distribution and punctured tori,”** *J. London Math. Soc.* (2019), DOI `10.1112/jlms.12249`.[S12] | 2019 publication metadata retrieved. | Original article/metadata inspected to classify scope. | Different cross-ratio/statistical theorem. |
| S13 | L. Bétermin, M. Faulhuber, S. Steinerberger, **“A variational principle for Gaussian lattice sums,”** arXiv:2110.06008.[S13] | arXiv record/publication trail searched. | Yes to accessible preprint scope. | Different Gaussian-sum invariant; no hyperbolic-cover implication. |
| Gap G1 | J. A. Hempel, **“The Poincaré metric on the twice punctured plane and the theorems of Landau and Schottky,”** *J. London Math. Soc.* (2) 20 (1979), 435–445. | 1979 bibliographic metadata verified. | **No**; full PDF blocked/paywalled. | Possible earlier exact-constant ancestry for C0; relation unresolved at original theorem-page level. |
| Gap G2 | H. Rademacher, **“On the Bloch–Landau constant,”** *Amer. J. Math.* 65 (1943), 387–390. | 1943 bibliographic metadata verified. | **No**; original full text not retrieved. | Classical explicit Landau candidate, primarily hexagonal; no verified rectangular C1+C2 collision. |
| Gap G3 | J. A. Jenkins, **“On Explicit Bounds in Landau's Theorem. II,”** *Canad. J. Math.* 33 (1981), 559–562, DOI `10.4153/CJM-1981-045-1`. | Issue date 1981-06-01; metadata/extract retrieved. | Full theorem formulas were not available in accessible HTML; PDF access was restricted. | Earlier twice-punctured-plane constant ancestry remains only partially resolved. |

### Public source locators

- [S1] https://www.math.purdue.edu/~eremenko/dvi/bloch.pdf
- [S2] https://www.math.purdue.edu/~eremenko/uns1.html
- [S3] https://www.cajpn.org/pp01/0102.pdf
- [S4] https://www.math.purdue.edu/~eremenko/dvi/eto.pdf — §§8–10, especially PDF pp. 15–20.
- [S5] https://www.math.purdue.edu/~eremenko/dvi/eto.pdf — §11, PDF pp. 20–21.
- [S6] https://www.math.purdue.edu/~eremenko/dvi/lame1.pdf — Introduction.
- [S7] https://www.math.purdue.edu/~eremenko/dvi/lame1.pdf — raw identities and numerical sections.
- [S8] https://arxiv.org/abs/1110.2696
- [S9] https://link.springer.com/chapter/10.1007/978-1-4612-0605-7_7
- [S10] https://link.springer.com/article/10.1007/s11139-019-00224-2
- [S11] https://link.springer.com/article/10.1007/s00209-020-02507-7
- [S12] https://doi.org/10.1112/jlms.12249
- [S13] https://arxiv.org/abs/2110.06008

---

SEARCH_LOG:

### Search paths and databases

The search used direct source retrieval, backward-reference tracing, forward-citation discovery, exact-string searching, equivalent-formulation searching, author-page inspection, and database/catalog searches. The following services or source classes were queried or navigated:

- author-maintained Purdue pages and PDFs;
- arXiv and ar5iv discovery;
- DOI.org and publisher DOI pages;
- Crossref, DataCite, OpenAlex, OpenAIRE, and Semantic Scholar discovery paths;
- Google Scholar discovery/cited-by attempts;
- MathSciNet and zbMATH discovery/review attempts;
- SpringerLink, Cambridge Core, Wiley/London Mathematical Society, journal sites, and institutional repositories;
- Zenodo and general repository searches;
- library-catalog and Google Books searches;
- MathOverflow, Mathematics Stack Exchange, and general mathematical discussion searches;
- English, German, French, Russian-transliteration, and Japanese-name/topic variants;
- exact-title and exact-constant searches restricted to 2024–2026 as a final recent-result sweep.

### Exact logged query strings

The following exact or effectively exact strings were searched. Quotation marks shown here were used where supported:

1. `"Find maximum of one function of one variable" Eremenko solution theorem`
2. `"Find the maximum of one function of one variable" rectangular lattice`
3. `"An extremal problem related to Landau's theorem" Eremenko`
4. `"On the hyperbolic metric of the complement of a rectangular lattice" square extremal proof`
5. `"On the hyperbolic metric of the complement of a rectangular lattice" citations`
6. `arXiv 1110.2696 rectangular lattice solved`
7. `"The maximum ratio is achieved when the lattice is square" rectangular lattice proof`
8. `"a(k)" "(1+k^2)" "a(1)" rectangular lattice hyperbolic`
9. `"a(k^{-1})" "a(k)" rectangular lattice`
10. `"Gamma(1/4)^2" "rectangular lattice" hyperbolic metric maximum`
11. `"Gamma(1/4)^2/(2 sqrt(2) pi^(3/2))"`
12. `"Gamma(1/4)^2" "2 sqrt 2" "pi^(3/2)" lattice`
13. `"sqrt(pi/2)" "Gamma(3/4)^2" rectangular lattice`
14. `"0.834626841" Eremenko rectangular lattice`
15. `"0.8346268416740732"`
16. `"2/pi" "rectangular lattice" "hyperbolic metric" endpoint`
17. `"2/π" punctured rectangular torus`
18. `"a(0)=4" "a(k)" rectangular lattice`
19. `"a(k)~4k" rectangular lattice`
20. `"conformal radius" "rectangular lattice" square maximum`
21. `"conformal radius" deleted rectangular lattice`
22. `"reciprocal hyperbolic density" "rectangular torus" square`
23. `"punctured rectangular torus" hyperbolic density square extremal aspect ratio`
24. `"once-punctured rectangular torus" center hyperbolic density`
25. `"deleted rectangular lattice" universal covering derivative square`
26. `"complement of a rectangular lattice" conformal radius`
27. `"square lattice" extremal "rectangular lattice" Landau`
28. `"square lattice" "Landau" rectangular tori theorem`
29. `"rectangular lattices" "Landau constant" conjecture solved`
30. `"separable Landau constant" rectangular lattice`
31. `"lemniscatic constant" rectangular lattice Landau`
32. `"Gauss constant" Eremenko problem`
33. `"modular inversion" rectangular lattice hyperbolic metric`
34. `"endpoint strip" rectangular lattice universal cover`
35. `"Estimates of Hyperbolic Metric with Applications to Teichmuller Spaces"`
36. `Sugawa once-punctured rectangular torus Corollary 4`
37. `"Sharp estimates for hyperbolic metrics and covering theorems of Landau type" citations`
38. `Baernstein Eremenko Fryntov Solynin rectangular conjecture proof`
39. `"Local Minimality Results Related to the Bloch and Landau Constants" full text`
40. `Baernstein Vinson local minimality rectangular square lattice`
41. `"An application of hypergeometric functions" Eremenko problem 2G`
42. `"Extremal determinants" rectangular tori Landau conjecture`
43. `"Random ideal hyperbolic quadrilaterals" punctured tori Eremenko`
44. `"A variational principle for Gaussian lattice sums" rectangular square`
45. `Rademacher "On the Bloch-Landau constant" PDF`
46. `Hempel "Poincare metric on the twice punctured plane" PDF`
47. `Jenkins "On explicit bounds in Landau's theorem II" PDF`
48. `"On explicit bounds in Landau's theorem. II" PDF`
49. `site:arxiv.org rectangular lattice hyperbolic metric square Landau`
50. `site:zbmath.org rectangular lattice Landau Eremenko`
51. `site:mathscinet.ams.org "rectangular lattice" "Landau"`
52. `site:openalex.org "On the hyperbolic metric of the complement of a rectangular lattice"`
53. `site:semanticscholar.org "On the hyperbolic metric of the complement of a rectangular lattice"`
54. `site:zenodo.org rectangular lattice Landau constant`
55. `site:mathoverflow.net rectangular lattice Landau constant`
56. `site:math.stackexchange.com rectangular lattice hyperbolic metric square`
57. German variants combining `rechteckiges Gitter`, `hyperbolische Metrik`, `Quadrat`, and `Landau-Konstante`.
58. French variants combining `réseau rectangulaire`, `métrique hyperbolique`, `tore ponctué`, and `constante de Landau`.
59. Russian/transliterated variants combining `pryamougolnaya reshetka`, `giperbolicheskaya metrika`, and `Landau`.
60. Japanese-name/source variants for Sugawa, punctured rectangular tori, and hyperbolic metric.
61. Date-restricted sweeps for the exact title, exact constants, `Eremenko rectangular lattice`, and `punctured rectangular torus` with 2024, 2025, and 2026 terms.

### Citation navigation performed

- Read the reference lists of Sugawa (2002), Baernstein et al. (2005), Eremenko (2011), and the two Faulhuber papers.
- Followed backward references to Agard, Hempel, Jenkins, Rademacher, Baernstein–Vinson, and related hyperbolic-metric sources.
- Followed forward/citing-source leads from the 2005 paper, the 2009 note, and arXiv:1110.2696 into punctured-torus, heat-kernel, theta-function, determinant, Gaussian-sum, and recent AGM literature.
- Checked the author's maintained problem page and searched exact-title variants for solution/update/erratum language.
- Inspected original full text for each source used affirmatively in the theorem-comparison and normalization tables.

No database “solved/open” label or prior audit conclusion was used as theorem evidence.

---

FAILED_OR_RESTRICTED_SEARCHES:

| Search/source | Restriction or failure | Treatment |
|---|---|---|
| Adjacent archive sidecar | Required `.zip.sha256` sidecar absent from upload directory. | Packet integrity marked FAIL despite successful independent hash, ZIP test, and internal ledger. |
| Hempel (1979) original article | Full PDF returned access restriction/403 or paywall. | Bibliographic relation left unresolved; not used as direct theorem evidence. |
| Rademacher (1943) original article | JSTOR/publisher full text not retrieved. | Historical role noted from later primary sources; no direct rectangular-collision claim attributed. |
| Baernstein–Vinson (1998) chapter | Springer full chapter paywalled. | Scope classified only from accessible metadata and later original-source descriptions; precise theorem-to-target relation left unresolved. |
| Jenkins (1981) full article | Cambridge metadata/extract accessible; theorem formulas/PDF restricted. | Treated as incomplete original inspection, not a verified C0 earliest source. |
| MathSciNet | Full reviews and complete citation graph unavailable without subscription. | Discovery gap reported; no negative inference. |
| zbMATH | Full review/citation functionality restricted or incomplete in this environment. | Discovery gap reported; no negative inference. |
| Google Scholar | Direct cited-by chains were not reliably retrievable and sometimes blocked. | Supplemented with publisher, arXiv, Semantic Scholar, and ordinary web discovery; gap remains. |
| OpenAlex/Crossref/DataCite/OpenAIRE APIs | Some direct API URLs were blocked by safe-URL restrictions, returned empty results, or were not fully navigable. | Search-engine-indexed records and publisher metadata used where available; no claim of complete database exhaustion. |
| Annales Fennici official article page | Intermittent anti-bot/Anubis challenge and timeout. | Author's full PDF plus official journal metadata/search results used; exact first-public day remains unresolved. |
| HAL and some institutional PDF mirrors | Anti-bot challenge or inaccessible mirror. | Alternative official/author full text used where available. |
| Springer/PMC pages | Intermittent CAPTCHA or rate-limiting on some navigation paths. | Open full-text versions and DOI metadata used when available. |
| Non-indexed print-only, thesis, and non-English literature | Cannot be exhaustively excluded by public web search. | Explicit source gap; prevents a claim of proven historical priority. |

---

SOURCE_GAPS:

1. **No detached archive sidecar:** the expected authoritative outer hash could not be verified.
2. **Older exact-constant ancestry:** Hempel (1979), Jenkins (1981), and possibly related earlier sources may permit an earlier direct derivation of C0, but original theorem pages were not all accessible. The safe statement is “Sugawa 2002 is the earliest fully inspected C0 source retrieved,” not “Sugawa is historically first.”
3. **Baernstein–Vinson full theorem:** the chapter's exact hypotheses and local-extremum formulation were not accessible. Available evidence makes a C1+C2 collision implausible because the result is described as local and hexagonal, but the precise relation remains unresolved.
4. **Complete forward citation graph:** subscription databases and Google Scholar cited-by were incomplete or blocked. Forward tracing was broad but not exhaustive.
5. **Exact 2005 first-public date:** the article's 2005 journal publication and 2004-11-24 manuscript date are verified; an exact public posting or issue-release day was not retrieved.
6. **Print-only/non-English sources:** public indexing may omit proceedings, theses, lecture notes, or regional journals. Searches in several languages found no collision, but absence cannot be certified.
7. **Unpublished manuscripts and private communications:** impossible to exclude; they would not in any case establish public priority without a verifiable public date.
8. **Recent indexing lag:** material public by 2026-08-10 but not yet indexed could have escaped retrieval.

---

CONFIDENCE_BY_CLAIM:

| Finding | Confidence | Basis |
|---|---|---|
| Observed archive hash and successful ZIP/internal-ledger verification | **HIGH** | Independently recomputed; every internal checksum matched. |
| Packet-integrity FAIL due missing detached sidecar | **HIGH** | Sidecar required by manifest and `READ_FIRST.md`; absent from upload directory. |
| C0 precedent exists | **HIGH** | Original Sugawa theorem/formula and original 2005 square computation inspected; conversion is elementary and explicit. |
| Earliest fully inspected C0 source retrieved is Sugawa 2002 | **HIGH** as a statement about this search | Full original inspected. |
| Sugawa 2002 is historically the first C0 derivation | **LOW/UNRESOLVED** | Earlier Hempel/Jenkins ancestry not fully accessible. This stronger claim is not made. |
| C3 precedent exists in 2005 | **HIGH** | Original raw limits inspected; normalization derivation is exact. |
| No identical C1 theorem retrieved | **MODERATE** | Broad exact, semantic, backward, forward, multilingual, and recent searches; important database/access gaps remain. |
| No identical C2 theorem retrieved | **MODERATE** | Same search basis; equality classification was checked separately for every near hit. |
| No stronger theorem implying C1+C2 retrieved | **MODERATE** | Main candidate stronger invariants were inspected and failed the implication test; exhaustive literature exclusion is impossible. |
| 2005 is the earliest verifiable C3 source retrieved | **HIGH** | Original 2005 source inspected; no earlier endpoint theorem found. Historical priority beyond retrieved sources remains bounded. |
| Classification PRIOR_PARTIAL_ONLY | **MODERATE-HIGH** | C0 and C3 are directly verified precedents, while all retrieved C1/C2 near hits are conjectural, local, numerical, restricted, or different-invariant. |

---

## Required terminal fields

LANE: IDENTICAL_STRONGER_THEOREM_COLLISION

PACKET_SHA256_OBSERVED: 630d5edc49bde3678b4c33b630db22b633b0eb125996c2ce27e327da073b2bc7

PACKET_INTEGRITY: FAIL

EXECUTION_CUTOFF_UTC: 2026-08-10T17:52:37Z

INTERNET_USED: YES

C0_PRECEDENT: VERIFIED

C1_IDENTICAL_PRECEDENT: NONE_RETRIEVED

C2_IDENTICAL_PRECEDENT: NONE_RETRIEVED

C3_IDENTICAL_PRECEDENT: VERIFIED

EARLIEST_VERIFIABLE_IDENTICAL_C1_C2_SOURCE: NONE RETRIEVED — bounded public-source search through 2026-08-10; this is not proof of historical priority, novelty, or nonexistence of an inaccessible result.

EARLIEST_VERIFIABLE_STRONGER_C1_C2_SOURCE: NONE RETRIEVED — bounded public-source search through 2026-08-10; this is not proof of historical priority, novelty, or nonexistence of an inaccessible result.

EARLIEST_VERIFIABLE_C3_SOURCE: A. Baernstein II, A. Eremenko, A. Fryntov, and A. Solynin, “Sharp estimates for hyperbolic metrics and covering theorems of Landau type,” Ann. Acad. Sci. Fenn. Math. 30 (2005), §§8–11, pp. 127–133, after the explicit lattice-scale conversion in NORMALIZATION_DERIVATION_TABLE.

THEOREM_COMPARISON_TABLE: See the table under the exact heading `THEOREM_COMPARISON_TABLE:` above.

NORMALIZATION_DERIVATION_TABLE: See the table under the exact heading `NORMALIZATION_DERIVATION_TABLE:` above.

FORWARD_BACKWARD_CITATION_CHAIN: See the table under the exact heading `FORWARD_BACKWARD_CITATION_CHAIN:` above.

COLLISION_CLASSIFICATION: PRIOR_PARTIAL_ONLY

SAFE_PRIORITY_STATEMENT_CONDITIONAL_ON_SEARCH: A bounded public-source search through 2026-08-10 retrieved prior C0 and C3, plus restricted-aspect, local, numerical, and differently scaled results, but no verified theorem-level identical or stronger C1+C2 source. This is not proof of novelty or historical priority.

THEOREM_LEVEL_SOURCE_TABLE: See the table under the exact heading `THEOREM_LEVEL_SOURCE_TABLE:` above.

SEARCH_LOG: See the exact-query and source-navigation record under `SEARCH_LOG:` above.

FAILED_OR_RESTRICTED_SEARCHES: See the access/failure table under `FAILED_OR_RESTRICTED_SEARCHES:` above.

SOURCE_GAPS: See the enumerated gaps under `SOURCE_GAPS:` above.

CONFIDENCE_BY_CLAIM: See the claim-by-claim table under `CONFIDENCE_BY_CLAIM:` above.

OVERALL_CONFIDENCE: MODERATE

---

## Final collision classification

The 2005 paper is the decisive prior source. It already contains the exact global formula that would become C1 under the packet normalization, but labels it a conjecture; it rigorously provides the square value and the two raw degeneration laws, which convert to C0 and C3. No inspected later source proves the conjecture with the full C2 equality classification. The safe result is therefore **prior partial mathematics, no verified C1+C2 theorem collision retrieved**.
