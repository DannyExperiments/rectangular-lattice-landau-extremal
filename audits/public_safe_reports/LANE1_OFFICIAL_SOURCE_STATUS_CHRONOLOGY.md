# AMR-036-0038 — Lane 1 official-source, status, and chronology audit

This report is confined to public-source status, source fidelity, and historical chronology. `SOURCE_AND_CLAIM_SCOPE.md` was used only to define the comparison claims C0–C3. It was not treated as evidence of status, priority, or publication history.

## Controlling claim partition

- **C0 — square case only.** For the square lattice in the packet normalization,
  \[
  C_0=M_\square=
  \frac{\Gamma(1/4)^2}{2\sqrt2\,\pi^{3/2}}
  =\frac{\sqrt{\pi/2}}{\Gamma(3/4)^2}
  =0.83462684167407318628\ldots .
  \]
- **C1 — global all-rectangle inequality.** For every \(a,b>0\) with \(a^2+b^2=1\),
  \[
  f'_{a,b}(0)\le C_0.
  \]
- **C2 — complete equality classification.** Equality in C1 occurs if and only if
  \(a=b=1/\sqrt2\).
- **C3 — two exact endpoint limits.** In the packet normalization,
  \[
  \lim_{a\to0^+}f'_{a,\sqrt{1-a^2}}(0)
  =\lim_{a\to1^-}f'_{a,\sqrt{1-a^2}}(0)=\frac2\pi.
  \]

A square-case evaluation, a graph, a fixed-rectangle center theorem, a local extremum, an adjacent theta-function extremum, or a reformulation is not counted as C1+C2.

---

**LANE: OFFICIAL_SOURCE_STATUS_CHRONOLOGY**

**PACKET_SHA256_OBSERVED:** `630d5edc49bde3678b4c33b630db22b633b0eb125996c2ce27e327da073b2bc7`

**PACKET_INTEGRITY: FAIL** — strict packet protocol fails because the required adjacent external file `AMR-036-0038_Q10_LITERATURE_PRIORITY_3LANE_2026-08-10.zip.sha256` was not present beside the uploaded archive and no separate conversation attachment supplied it. This is an external-authenticity gap, not evidence of corrupt ZIP contents. The ZIP test passed; all 11 members were readable; every entry in the internal `SHA256SUMS.txt` passed; the manifest/inventory was consistent; and the prompt ledger contained exactly the three declared lane prompts.

### Packet verification detail

| Check | Result |
|---|---|
| Uploaded archive | `AMR-036-0038_Q10_LITERATURE_PRIORITY_3LANE_2026-08-10.zip` |
| Observed archive size | 39,755 bytes |
| Observed SHA-256 | `630d5edc49bde3678b4c33b630db22b633b0eb125996c2ce27e327da073b2bc7` |
| Adjacent `.zip.sha256` sidecar | **Absent** |
| `unzip -t` | **PASS**, all 11 members |
| Internal `SHA256SUMS.txt` | **PASS**, all 10 listed members; the ledger does not self-hash |
| `PROMPT_ALLOWLIST_AND_LEDGER.json` | **PASS**, `allowed_prompt_count = 3`, exactly three prompt records |
| Every member read | **YES** |

Members read:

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

**EXECUTION_CUTOFF_UTC:** `2026-08-10T17:49:39Z`

**INTERNET_USED: YES**

**ORIGINAL_STATEMENT_VERIFIED: YES**

**AUTHORITATIVE_SOURCE:** The complete author-maintained problem note is Alexandre Eremenko, **“Find maximum of one function of one variable,”** dated **December 2, 2009**, two pages, at <https://www.math.purdue.edu/~eremenko/dvi/bloch.pdf>. The authoritative current-status locator is Eremenko’s live page **“My favorite unsolved problems,”** at <https://www.math.purdue.edu/~eremenko/uns1.html>. The earlier published conjectural formulation is §11 of A. Baernstein II, A. Eremenko, A. Fryntov, and A. Solynin, **“Sharp estimates for hyperbolic metrics and covering theorems of Landau type,”** *Ann. Acad. Sci. Fenn. Math.* 30 (2005), 113–133; author manuscript dated November 24, 2004, at <https://www.math.purdue.edu/~eremenko/dvi/eto.pdf>.

**PROPOSER_OR_AUTHOR_ROLE:** Alexandre Eremenko is the sole author and proposer on the 2009 problem note and maintains the current official unsolved-problem page. The earlier rectangular-lattice conjecture was stated in a four-author paper by Baernstein II, Eremenko, Fryntov, and Solynin; it should not be attributed solely to Eremenko when discussing its 2004/2005 provenance.

**LITERAL_SOURCE_TRANSCRIPTION:** **NOT LITERAL.** The frozen core is a faithful normalization of §1 of the 2009 note, but the packet receipt gives the wrong title (“An extremal problem related to Landau’s theorem”), and the frozen target adds the square candidate and demands a complete equality/uniqueness theorem. Those additions are absent from the literal 2009 problem statement.

**NORMALIZATION_COMPARISON:** **NORMALIZED-BUT-EQUIVALENT FOR THE BASIC MAXIMIZATION PROBLEM; MATERIALLY STRONGER IN CLAIM SCOPE.**

The 2009 note states, on printed p. 1, §1, equation (1):

\[
\Lambda=\{an+ibm:n,m\in\mathbb Z\},\qquad
 a^2+b^2=1,\qquad a\in(0,1),
\]

and takes the universal cover

\[
f_a:U\longrightarrow\mathbb C\setminus\Lambda,
\qquad f_a(0)=\frac{a+ib}{2},
\qquad f'_a(0)>0,
\]

followed by the directive “Maximize \(f'_a(0)\) for \(a\in(0,1)\).” Here `U` is the unit disc. The frozen target merely writes `D` for the unit disc, sets \(b=\sqrt{1-a^2}\), and writes \(\Lambda_a\). These are equivalent changes. The following are **not** literal source transcription:

1. the explicit candidate \(a=b=1/\sqrt2\);
2. the exact square value C0;
3. the demand to prove the “complete equality/uniqueness statement.”

The note has no edition or version number, no formal problem number, and no theorem number. It has printed pages 1–2, sections 1–3, and equation (1). The HTML link ordinal `39` on the author’s page is only a link identifier, not an official problem number. `AMR-036-0038` is likewise an audit identifier, not source numbering.

The rest of the note gives provenance and method context: §2 connects the question to Landau’s constant and hyperbolic density; §3 describes the ideal-quadrilateral/Lamé-accessory-parameter representation. Neither section supplies C1 or C2.

## SOURCE_VERSION_CHRONOLOGY_TABLE:

| Date | Source/version event | Public or publication status | Exact relevance to AMR-036-0038 | Audit disposition |
|---|---|---|---|---|
| 1929 | E. Landau, “Über die Blochsche Konstante und zwei verwandte Weltkonstanten,” *Math. Z.* 30, 608–634, DOI `10.1007/BF01187791` | Journal publication | General Landau-constant background, not the rectangular fixed-diagonal problem | Bibliographic background only |
| 1943 | H. Rademacher, “On the Bloch-Landau Constant,” *Amer. J. Math.* 65, 387–390, DOI `10.2307/2371963` | Journal publication | Hexagonal-lattice Landau candidate/history, not C0 for the square and not C1–C3 | Not a collision |
| 1994 | A. Baernstein II, “Landau’s constant, and extremal problems involving discrete subsets of C,” in *Linear and Complex Analysis Problem Book 3, Part 2*, LNM 1574, pp. 404–407 | Book chapter/problem discussion | Broad discrete-set/lattice precursor | Original chapter not fully inspected; unresolved precursor scope |
| 1998 | A. Baernstein II and J. P. Vinson, “Local minimality results related to the Bloch and Landau constants,” pp. 55–89, DOI `10.1007/978-1-4612-0605-7_7` | Peer-reviewed book chapter | Strict **local** extremum for the hexagonal configuration, as summarized by Eremenko; not C1 or C2 | Publisher preview/bibliography inspected; full original restricted |
| **2001-05-30** | T. Sugawa preprint submission, “Estimates of hyperbolic metric with applications to Teichmüller spaces” | First verified public preprint date | Theorem 3 and Corollary 4 locate the unique density minimum at the center of each fixed punctured rectangular torus; equation (1.3) evaluates the square-center density exactly, yielding C0 after inversion and scaling | **Earliest verified C0 source** |
| 2001-10-23 | Sugawa preprint revision | Revised public preprint | Same relevant theorem/evaluation | Inspected |
| 2002-06-23 | Sugawa, *Kyungpook Math. J.* 42(1), 51–60 | Journal page reports “Published online June 23, 2002” | Peer-reviewed publication of the 2001 preprint; no DOI shown | Inspected author preprint and official journal metadata |
| **2004-11-24** | Dated manuscript of Baernstein–Eremenko–Fryntov–Solynin | Earliest verified dated copy; actual first web-posting time unknown | §§8–10 give reciprocal relation, exact square value, and endpoint asymptotics; §11 states the global square-maximizer inequality as a **Conjecture** | **Earliest verified C1 formulation; earliest verified C3 derivation after normalization** |
| 2005 | Same paper, *Ann. Acad. Sci. Fenn. Math.* 30, 113–133 | Journal issue publication; exact issue day not independently verified from an inspectable primary page | Published C1 conjecture, C0 calculation, C3 source statements; no C1 proof and no complete C2 classification | Original author manuscript inspected; current journal page/PDF bot-blocked or timed out |
| **2009-12-02** | A. Eremenko, “Find maximum of one function of one variable” | Author problem note, no edition/version label | Literal original note for the frozen target’s basic setup; asks only to maximize | Fully inspected |
| **2011-10-12 16:47:53 UTC** | `arXiv:1110.2696v1` | First arXiv posting | Exact square evaluation, endpoint behavior, accessory-parameter algorithm; introduction explicitly says square extremality is still unproved | Fully inspected |
| **2011-10-14 23:48:01 UTC** | `arXiv:1110.2696v2` | Current arXiv version | Corrects the v1 introductory typo `\|f(z)\|=1` to `\|f'(0)\|=1`; no theorem-scope change | Fully inspected; source/text diff performed |
| 2013-09-23 | Internet Archive item `arxiv-1110.2696` added | Mirror of arXiv v2, not a new mathematical version | Chronology mirror only | Inspected; not treated as publication or revision |
| 2016-12 | M. Faulhuber, PhD thesis, DOI `10.25365/thesis.45666` | Institutional thesis | Chapter 7 reproduces the square covering-radius-one value \(2C_0\); no C1/C2 proof | Original thesis PDF inspected |
| 2019-01-04 17:21:49 UTC | `arXiv:1901.01218v1`, Faulhuber | First arXiv posting | Heat-kernel extremals on fixed-area rectangular tori; discusses Eremenko’s distinct fixed-covering-radius problem and square constant | Original arXiv source inspected; adjacent result, not C1/C2 |
| 2019-10-28 09:39:07 UTC | `arXiv:1901.01218v2`; journal acceptance date reported as 2019-10-28 | Revised/accepted version | Calls the Landau square value a conjectured solution and gives its exact square normalization | Not a C1/C2 proof |
| 2020-03-27 | Faulhuber article published online, DOI `10.1007/s11139-019-00224-2` | Online version of record | Cites `arXiv:1110.2696` as a 2011 preprint and distinguishes fixed-area heat-kernel results from Landau’s fixed-covering-radius problem | Inspected |
| 2021, issue 54(1) | Same article, *Ramanujan J.* 54, 1–27 | Issue publication | Same scope | Inspected |
| 2020-03-28 online / 2021 issue | M. Faulhuber, “Extremal determinants of Laplace–Beltrami operators for rectangular tori,” DOI `10.1007/s00209-020-02507-7` | Published theorem | Square uniquely extremizes a **Laplacian determinant** among rectangular tori; different functional and normalization | Explicitly excluded as C1/C2 |
| 2025-01-22 online / 2025-03 issue | Faulhuber–Gumber–Shafkulovska, DOI `10.1007/s00605-024-02051-0` | Published article | Still cites Eremenko’s item as an “arXiv preprint (2011),” with no claimed resolution of C1/C2 | Corroborative citation status only |
| **2026-08-10 cutoff** | Eremenko’s live “My favorite unsolved problems” page | Active official author page | Lists “Find the maximum of one function of one variable” under unsolved problems, with no solution/counterexample annotation; neighboring entries include updates through July/August 2026 | **Current official evidence for OPEN status** |

### arXiv:1110.2696 complete version/publication audit

- **Title:** “On the hyperbolic metric of the complement of a rectangular lattice.”
- **Author:** Alexandre Eremenko.
- **Categories:** `math.CV`; cross-listed `math.CA`.
- **MSC:** 30C20.
- **Length:** 13 pages, 4 figures.
- **v1:** October 12, 2011, 16:47:53 UTC.
- **v2:** October 14, 2011, 23:48:01 UTC.
- **Semantic v1→v2 change found:** the opening normalization typo `|f(z)|=1` was corrected to `|f'(0)|=1`. The remainder of the text diff was layout/spacing/version-stamp noise; no theorem was strengthened.
- **Identifier:** `arXiv:1110.2696`; arXiv/DataCite DOI `10.48550/arXiv.1110.2696`.
- **Journal reference:** none displayed on the current arXiv record.
- **Journal version:** **NONE RETRIEVED.** The item is absent as a separate formal publication from Eremenko’s current numbered publication list, and later peer-reviewed papers cite it as an arXiv preprint.
- **Acceptance, online-publication, or issue-publication date:** none verified because no journal version was retrieved.
- **Archive mirror:** Internet Archive added a v2-derived item on September 23, 2013; this is not a new version.
- **Scope:** the introduction explicitly says the square-extremality conjecture is “still unproved.” Sections 1–3 give reciprocal/end behavior and square calculations; §§4–5 give an accessory-parameter representation and numerical computation. The proposition asserting uniqueness of an accessory parameter for a fixed rectangle is not C2.
- **Uncorrected apparent numerical/textual slips in v2:** no official erratum was located, but the PDF prints approximately `1.981` for an exact expression whose value is `1.198140...`, approximately `3.887` where the displayed exact product is `3.388852...`, and later `a(1)≈1.4163`, inconsistent with its own raw square value `7.416...` and normalized graph scale. These are not evidence for or against C1; exact formulas and scope were used instead of the inconsistent decimals.
- **Downloaded-byte checks:** v1 PDF SHA-256 `12fab08255185df256678d71955b7841095bed19fb1348128e26ba6e10fcb6ac`; v2 PDF SHA-256 `458ea1febfd76ffcbf34e41b15a2ed4d567ebaed0f420a72899c69665e318872`.

**OFFICIAL_STATUS_AS_OF_CUTOFF: OPEN**

**OFFICIAL_STATUS_EVIDENCE:**

1. The current author-maintained page is explicitly headed “My favorite unsolved problems” and lists the target problem without a solved, counterexample, progress, or publication annotation: <https://www.math.purdue.edu/~eremenko/uns1.html>.
2. The page is not merely an obviously abandoned legacy list: other entries carry updates through July 2026 and an explicit “remains open as of August 2026” annotation. The target’s continued unannotated placement is therefore current official evidence, not just a stale historical label.
3. The 2011 arXiv paper explicitly states in its introduction that square extremality for rectangular lattices “is still unproved”: <https://arxiv.org/pdf/1110.2696v2>, pp. 1–2.
4. Faulhuber’s 2020/2021 peer-reviewed article describes the relevant Landau value as the value for the **conjectured** solution and cites Eremenko as an arXiv preprint, not as a theorem resolving the conjecture: <https://doi.org/10.1007/s11139-019-00224-2>.
5. A 2025 peer-reviewed citing paper still lists Eremenko’s work as “arXiv preprint (2011)” and supplies no C1/C2 solution: <https://doi.org/10.1007/s00605-024-02051-0>.
6. No inspected source, official update, linked solution, correction, journal version, thesis, or cited/citing record asserted a proof or disproof of C1+C2.

The status classification is **OPEN**, not merely `STALE_LISTING`, because the author page shows contemporaneous maintenance and discriminates solved/counterexample/open statuses elsewhere on the same page.

**C0_SQUARE_CONSTANT_CHRONOLOGY:**

1. **Sugawa preprint, submitted May 30, 2001; revised October 23, 2001.** For the once-punctured square torus with lattice \(\mathbb Z[i]\), using the hyperbolic-density normalization
   \[
   \rho(f(\zeta))|f'(\zeta)|=\frac1{1-|\zeta|^2},
   \]
   equation (1.3) gives
   \[
   \rho_{X_0}\!\left(\left[\frac{1+i}{2}\right]\right)
   =\frac{2\pi^{3/2}}{\Gamma(1/4)^2}.
   \]
   Therefore the normalized universal-cover derivative for the side-one square lattice is the reciprocal
   \[
   \frac{\Gamma(1/4)^2}{2\pi^{3/2}}.
   \]
   Scaling the lattice by \(1/\sqrt2\) to satisfy \(a^2+b^2=1\) gives
   \[
   C_0=\frac{\Gamma(1/4)^2}{2\sqrt2\,\pi^{3/2}}.
   \]
   Corollary 4 also proves that, for each **fixed** rectangular torus, the density minimum occurs at its unique center. That fixed-shape location result is not C2.
2. **Sugawa journal publication, June 23, 2002 online.** Same result in *Kyungpook Math. J.* 42(1), 51–60.
3. **Baernstein–Eremenko–Fryntov–Solynin, dated November 24, 2004; published 2005.** In square side-\(2\pi\) normalization, §9 gives
   \[
   a(1)=B(1/4,1/4)=\frac{\Gamma(1/4)^2}{\sqrt\pi}.
   \]
   Multiplication by \(1/(2\pi\sqrt2)\) gives the packet’s C0.
4. **Eremenko 2011.** Recomputes the square case in §2; the exact square formula is usable despite several inconsistent printed decimals.
5. **Faulhuber 2016 and 2020/2021.** In covering-radius-one normalization, the square derivative is
   \[
   2C_0=\frac{\Gamma(1/4)}{\Gamma(1/2)\Gamma(3/4)}
   =2\,\theta_4(e^{-\pi})^2
   =1.669253683348146\ldots .
   \]
   This is a rescaled C0, not C1.

**C1_GLOBAL_INEQUALITY_CHRONOLOGY:**

1. **Earliest verified formulation:** §11 of the manuscript dated November 24, 2004, later published in 2005. With raw rectangle parameter \(k>0\), the paper states as a **Conjecture**
   \[
   a(k)\le 2^{-1/2}(1+k^2)^{1/2}a(1),\qquad 0<k<\infty.
   \]
   Dividing by \(2\pi\sqrt{1+k^2}\) is exactly C1 in the packet’s fixed-diagonal normalization.
2. The same section proves only that the conjecture holds for sufficiently small \(k\), using \(a(0)=4\) and \(a(1)=7.416\ldots\). A small-\(k\) result is not C1.
3. **2009 note:** restates the global maximization problem without naming the square candidate.
4. **2011 arXiv:** calls square extremality natural but explicitly unproved; numerical graphs and an accessory-parameter algorithm do not establish C1.
5. **2020/2021 Faulhuber:** proves fixed-area heat-kernel extrema and discusses a possible connection, while maintaining the Landau problem as conjectural. The heat-kernel theorem has a different functional and does not imply C1.
6. **Through the cutoff:** **NONE RETRIEVED AS A PROOF OF C1.** This is a search result, not a claim that no such source can exist outside the inspected public record.

**C2_UNIQUENESS_CHRONOLOGY:**

1. Sugawa’s Corollary 4 gives uniqueness of the **center point within each fixed rectangular torus**. It does not compare aspect ratios, so it is not C2.
2. The 2004/2005 conjecture says the maximum is achieved for the square configuration, but it does not prove the global inequality and does not supply a complete `if and only if` equality classification.
3. Eremenko 2009 asks only for a maximum. Eremenko 2011 calls square extremality unproved.
4. Several later theorems give unique square equality for other quantities—heat-kernel extremes, theta functions, or determinants of rectangular tori. None inspected has the universal-cover derivative of C1 as its functional or proves an implication to it.
5. **Through the cutoff:** **NONE RETRIEVED AS A PROOF OF C2.** No inspected primary source gives the complete equality classification required by the frozen target.

**C3_ENDPOINT_LIMIT_CHRONOLOGY:**

The exact two endpoint limits are already a direct normalization consequence of the 2004 dated manuscript/2005 paper, not a new consequence first appearing in a candidate report.

In §§8–10, for the raw rectangle with sides \(2\pi k\) and \(2\pi\), the paper proves

\[
a(k^{-1})=k^{-1}a(k),\qquad a(0)=4,
\qquad a(k)\sim4k\quad(k\to\infty).
\]

To impose the packet’s diagonal normalization \(a^2+b^2=1\), scale by
\(1/(2\pi\sqrt{1+k^2})\). Thus

\[
D(k)=\frac{a(k)}{2\pi\sqrt{1+k^2}},
\]

and consequently

\[
\lim_{k\to0^+}D(k)=\frac4{2\pi}=\frac2\pi,
\qquad
\lim_{k\to\infty}D(k)=\frac{4k}{2\pi k}=\frac2\pi.
\]

The reciprocal identification \(k\leftrightarrow1/k\) matches the two endpoints \(a\to0^+\) and \(a\to1^-\). Eremenko 2011 repeats the raw functional equation and asymptotics. C3 must therefore be credited to the 2004/2005 source chain in this audit. It is **not attributed to Candidate B**.

**EARLIEST_VERIFIABLE_C0_SOURCE:** Toshiyuki Sugawa, public preprint submitted **May 30, 2001**, revised October 23, 2001, equation (1.3), Corollary 4, and proof in §2; journal version *Kyungpook Math. J.* 42(1) (2002), 51–60, published online June 23, 2002. Direct locators: <https://www.cajpn.org/pp01/0102.html>, <https://www.cajpn.org/pp01/0102.pdf>, and <https://kmj.knu.ac.kr/journal/view.html?uid=1249&vmd=Full>.

**EARLIEST_VERIFIABLE_C1_SOURCE:** **NONE RETRIEVED AS A PROOF.** Earliest verified formulation is the **Conjecture** in §11, printed p. 20, of the Baernstein–Eremenko–Fryntov–Solynin manuscript dated **November 24, 2004**, published in 2005. Direct locator: <https://www.math.purdue.edu/~eremenko/dvi/eto.pdf>.

**EARLIEST_VERIFIABLE_C2_SOURCE:** **NONE RETRIEVED AS A PROOF OR COMPLETE EQUALITY CLASSIFICATION.** The 2004/2005 source predicts a square maximizer but does not prove C1 or the full `if and only if` statement.

**EARLIEST_VERIFIABLE_C3_SOURCE:** Baernstein–Eremenko–Fryntov–Solynin manuscript dated **November 24, 2004**, §§8–10, equations (13)–(18), by the explicit scaling calculation above; published in 2005. Direct locator: <https://www.math.purdue.edu/~eremenko/dvi/eto.pdf>.

## THEOREM_LEVEL_SOURCE_TABLE:

| Full citation | Source type | Direct public locator | DOI / arXiv / catalog ID | First-public date | Publication date | Exact theorem/problem/page location | Exact hypotheses | Exact conclusion relevant here | Relation to C0–C3 | Original inspected? |
|---|---|---|---|---|---|---|---|---|---|---|
| A. Baernstein II, “Landau’s constant, and extremal problems involving discrete subsets of C,” in *Linear and Complex Analysis Problem Book 3, Part 2*, LNM 1574, pp. 404–407 (1994) | Problem-book chapter | Bibliographic locators were found through later references; no stable open original was retrieved | No verified article DOI | Unknown | 1994 | Chapter 18 / pp. 404–407 as reported by bibliographic sources | General discrete complements/lattice restrictions in Landau-type extremal problems | Broad precursor only | Does not establish any of C0–C3 on the inspected evidence | **NO — uninspected source gap** |
| A. Baernstein II and J. P. Vinson, “Local minimality results related to the Bloch and Landau constants,” in *Quasiconformal Mappings and Analysis*, pp. 55–89 (1998) | Peer-reviewed book chapter | <https://doi.org/10.1007/978-1-4612-0605-7_7> | DOI `10.1007/978-1-4612-0605-7_7` | Unknown | 1998 | Exact theorem number unavailable without full text | Lattice-complement Landau/Bloch functional near the hexagonal configuration | Strict **local** extremality of the hexagonal configuration, as summarized by Eremenko 2009/2011 | Not C0; not global rectangular C1; not C2; not C3 | **PARTIAL** — publisher/bibliography and primary later summary inspected |
| T. Sugawa, “Estimates of Hyperbolic Metric with Applications to Teichmüller Spaces,” preprint (2001); *Kyungpook Math. J.* 42(1) (2002), 51–60 | Public preprint + peer-reviewed journal article | <https://www.cajpn.org/pp01/0102.html><br><https://www.cajpn.org/pp01/0102.pdf><br><https://kmj.knu.ac.kr/journal/view.html?uid=1249&vmd=Full> | UCI `G704-000128.2002.42.1.007`; no DOI shown | **2001-05-30**; revision 2001-10-23 | Online 2002-06-23; issue 42(1), 2002 | Theorem 3 and Corollary 4, pp. 2–3; equation (1.3), p. 3 in journal pagination corresponding to preprint p. 2; proof §2, pp. 4–5 | Rectangular torus \(T=\mathbb C/\mathbb Z[ai]\), \(a>0\); once-punctured torus \(X=(\mathbb C\setminus L)/L\); square case \(a=1\) | Density is minimized at the unique center of each fixed rectangle; square-center density equals \(2\pi^{3/2}/\Gamma(1/4)^2\) | **C0 after reciprocal and scale.** Fixed-rectangle center uniqueness is not C2. No C1/C3 | **YES**, original public PDF and official journal metadata |
| A. Baernstein II, A. Eremenko, A. Fryntov, A. Solynin, “Sharp estimates for hyperbolic metrics and covering theorems of Landau type,” *Ann. Acad. Sci. Fenn. Math.* 30 (2005), 113–133 | Dated author manuscript + peer-reviewed journal article | <https://www.math.purdue.edu/~eremenko/dvi/eto.pdf><br><https://afm.journal.fi/article/view/135123> | MR2140301 (2006a:30044); no DOI retrieved | Dated manuscript **2004-11-24**; web-posting date unknown | 2005, vol. 30, pp. 113–133; exact issue day unresolved | §§8–10, printed pp. 15–19, equations (13)–(18); §11, printed p. 20 | Rectangular lattice with half-periods \(\pi k\) and \(\pi i\); universal cover centered in the cell; raw derivative \(a(k)\) | \(a(k^{-1})=k^{-1}a(k)\), \(a(0)=4\), \(a(k)\sim4k\), exact \(a(1)=B(1/4,1/4)\); global square inequality stated only as a conjecture | **C0; C1 formulation but not proof; C3 after scaling; no complete C2 proof** | **YES** for original author manuscript; current journal endpoint restricted |
| A. Eremenko, “Find maximum of one function of one variable,” December 2, 2009 | Author problem note | <https://www.math.purdue.edu/~eremenko/dvi/bloch.pdf> | None | Dated 2009-12-02; first web-posting time unknown | Unpublished note | §1, printed p. 1, equation (1); §§2–3 context, pp. 1–2 | \(a^2+b^2=1\), \(a\in(0,1)\); \(\Lambda=\{an+ibm\}\); universal cover of \(\mathbb C\setminus\Lambda\), center basepoint and positive derivative | Asks to maximize \(f'_a(0)\) | Literal core source; does **not** state C0, C2, or C3 | **YES**, complete two-page original; downloaded SHA-256 `8c8d968d8c48b98fbaef645a2495a933e7177c1404a20dca6dd37c9ac65fb37b` |
| A. Eremenko, “On the hyperbolic metric of the complement of a rectangular lattice,” `arXiv:1110.2696v1/v2` (2011) | Public preprint | <https://arxiv.org/abs/1110.2696><br><https://arxiv.org/pdf/1110.2696v2><br><https://doi.org/10.48550/arXiv.1110.2696> | arXiv `1110.2696`; DOI `10.48550/arXiv.1110.2696` | v1 2011-10-12 16:47:53 UTC | v2 2011-10-14 23:48:01 UTC; no journal publication retrieved | Introduction pp. 1–2; §§1–3 pp. 2–5; Proposition and formula in §4, pp. 6–10; numerical §5, pp. 10–12 | Rectangular lattice with periods \(\ln K\) and \(2\pi i\), center-normalized universal cover | Raw reciprocal/end behavior, exact square computation, accessory-parameter formula/algorithm; square extremality explicitly “still unproved” | Repeats C0 and raw data implying C3; **not C1 or C2** | **YES**, both versions and source-level text diff |
| M. Faulhuber, *Extremal Bounds of Gaussian Gabor Frames and Properties of Jacobi’s Theta Functions*, PhD thesis, University of Vienna (2016) | Doctoral thesis / institutional repository | <https://doi.org/10.25365/thesis.45666> | DOI `10.25365/thesis.45666`; URN `urn:nbn:at:at-ubw:1-27071.06103.619960-5` | Deposit date not independently verified | December 2016 | Chapter 7, pp. 86–95; square value around p. 93 | Square lattice normalized to covering radius one | Gives the square derivative \(2C_0=\Gamma(1/4)/(\Gamma(1/2)\Gamma(3/4))\) | C0 only; no C1/C2; no new C3 | **YES**, original 124-page thesis PDF; SHA-256 `fe8c49033ca526d16bed63fd9276d84c601cbe7c1c563d9f0dc73d6c7c871b5c` |
| M. Faulhuber, “An application of hypergeometric functions to heat kernels on rectangular and hexagonal tori and a ‘Weltkonstante’—or—how Ramanujan split temperatures,” *Ramanujan J.* 54 (2021), 1–27 | arXiv preprint + peer-reviewed journal article | <https://arxiv.org/abs/1901.01218><br><https://doi.org/10.1007/s11139-019-00224-2> | arXiv `1901.01218`; DOI `10.1007/s11139-019-00224-2` | v1 2019-01-04 17:21:49 UTC | Accepted 2019-10-28; online 2020-03-27; issue 2021 | Heat-kernel theorems in §§2–4; Landau discussion and square constant in §5 | Rectangular tori of **fixed area** for the main heat-kernel theorem; separate discussion of Eremenko’s fixed-covering-radius problem | Exact hot/cold heat-kernel extrema; square Landau value identified in covering-radius-one scale; calls it conjectural in the global Landau problem | C0 corroboration; heat theorem is not C1/C2; no C3 update | **YES**, original arXiv PDF and publisher record |
| M. Faulhuber, “Extremal determinants of Laplace–Beltrami operators for rectangular tori,” *Math. Z.* 297 (2021), 175–195 | Peer-reviewed journal article | <https://doi.org/10.1007/s00209-020-02507-7> | DOI `10.1007/s00209-020-02507-7`; arXiv `1709.06006` | arXiv 2017 | Received 2018-05-23; accepted 2020-02-12; online 2020-03-28; issue 2021-02 | Main theorem / Theorem 1.1 | Rectangular tori under the paper’s area normalization; determinant of Laplace–Beltrami operator | Unique square extremum for a spectral determinant | **Different functional. Not C1 or C2 despite square equality.** | **PARTIAL**, publisher theorem metadata inspected |
| A. Eremenko, “My favorite unsolved problems” | Live official author status page | <https://www.math.purdue.edu/~eremenko/uns1.html> | None | Original page creation date unresolved | Current page inspected at cutoff | “GEOMETRIC FUNCTION THEORY AND POTENTIAL THEORY,” target link “Find the maximum of one function of one variable” | Status list, not a theorem | Target remains listed without solved/counterexample annotation on a page containing 2026 updates | Official current **OPEN** evidence | **YES** |
| M. Faulhuber, A. Gumber, I. Shafkulovska, “The AGM of Gauss, Ramanujan’s corresponding theory, and spectral bounds of self-adjoint operators,” *Monatsh. Math.* 206 (2025), 551–582 | Peer-reviewed citing article | <https://doi.org/10.1007/s00605-024-02051-0> | DOI `10.1007/s00605-024-02051-0` | First-public preprint date not audited | Received 2024-01-15; accepted 2024-12-16; online 2025-01-22; issue 2025-03 | Reference 26 and adjacent discussion | Spectral/AGM setting | Cites Eremenko as an arXiv preprint; no C1/C2 solution claim | Corroborates continued preprint status only | **YES**, publisher record and references |

## SEARCH_LOG:

All entries below were executed or directly opened on **2026-08-10 UTC**. Search engines and indexes were used for discovery only; load-bearing conclusions above come from inspected primary PDFs, official author pages, official arXiv metadata, or publisher records.

| Database/site | Exact query or direct request | UTC date | Result examined | Disposition |
|---|---|---|---|---|
| Local packet filesystem | `sha256sum AMR-036-0038_Q10_LITERATURE_PRIORITY_3LANE_2026-08-10.zip`; `unzip -t`; `sha256sum -c SHA256SUMS.txt` | 2026-08-10 | Uploaded ZIP and all members | Observed hash recorded; ZIP/internal hashes pass; sidecar absent |
| Purdue author site | `GET https://www.math.purdue.edu/~eremenko/dvi/bloch.pdf` | 2026-08-10 | Complete two-page 2009 note | Original title, wording, date, notation, pagination verified |
| Purdue author site | `GET https://www.math.purdue.edu/~eremenko/uns1.html` | 2026-08-10 | Current unsolved-problem page | Target remains officially listed open; page has 2026 updates elsewhere |
| Purdue author site | `GET https://www.math.purdue.edu/~eremenko/dvi/eto.pdf` | 2026-08-10 | Complete 24-page dated manuscript | C0/C1-conjecture/C3 provenance established |
| Purdue author site | `GET https://www.math.purdue.edu/~eremenko/papers.html` | 2026-08-10 | Current numbered publication list | 2005 journal article listed; 2011 rectangular-lattice preprint not found as a separate journal publication |
| Purdue author site | `GET https://www.math.purdue.edu/~eremenko/topics.html` | 2026-08-10 | Selected publications by topic | 2005 paper listed; no status-changing later theorem located |
| arXiv | `GET https://arxiv.org/abs/1110.2696` | 2026-08-10 | Official abstract/version page | v1/v2 timestamps, categories, DOI, no journal-ref verified |
| arXiv | `GET https://arxiv.org/pdf/1110.2696v1` and `...v2` | 2026-08-10 | Both complete PDFs | Exact source diff and theorem scope audited |
| Search engine | `"Find maximum of one function of one variable" Eremenko solution proof` | 2026-08-10 | Author status page and unrelated results | No solution source retrieved; not converted into nonexistence |
| Search engine | `"a(k)" "a(1)" rectangular lattice Eremenko conjecture proof` | 2026-08-10 | Eremenko paper and adjacent heat-kernel sources | No C1/C2 proof retrieved |
| Search engine | `"1110.2696" solution rectangular lattice Landau constant 2022 2023 2024 2025 2026` | 2026-08-10 | Later citations/preprint records | Later papers still cite preprint; no solution claim retrieved |
| Search engine / MathOverflow / Math StackExchange | `site:mathoverflow.net OR site:math.stackexchange.com Eremenko rectangular lattice "Landau" square` | 2026-08-10 | Search results | No relevant discussion retrieved; unresolved, not “none exists” |
| DOI.org / Crossref / DataCite | `"On the hyperbolic metric of the complement of a rectangular lattice"` restricted to `doi.org`, Crossref, and DataCite domains | 2026-08-10 | arXiv DOI and later citing articles | DataCite/arXiv DOI verified; no journal DOI/version retrieved |
| OpenAlex / OpenAIRE | `"On the hyperbolic metric of the complement of a rectangular lattice"` restricted to OpenAlex/OpenAIRE domains | 2026-08-10 | No useful exact record returned; KCI exposed an OpenAlex citation count for Sugawa | Unresolved index gap |
| zbMATH / MathSciNet / AMS | `"1110.2696"` restricted to `zbmath.org`, `mathscinet.ams.org`, `ams.org` | 2026-08-10 | AMS citations and MR number references | Full review records not publicly inspectable; no status update retrieved |
| Search engine | `"Sharp estimates for hyperbolic metrics and covering theorems of Landau type" DOI` | 2026-08-10 | Author PDF, journal record, citing sources | No DOI retrieved for the 2005 article |
| Search engine | `"Sharp estimates for hyperbolic metrics and covering theorems of Landau type" "MR2140301"` | 2026-08-10 | MR2140301 citation metadata | Bibliographic identity confirmed; full MathSciNet review restricted |
| Search engine | `"Sharp estimates for hyperbolic metrics and covering theorems of Landau type" "113-133" 2005` | 2026-08-10 | Journal and author-copy records | Publication volume/pages confirmed |
| Search engine / Crossref | `site:crossref.org "Sharp estimates for hyperbolic metrics and covering theorems of Landau type"` | 2026-08-10 | No exact DOI record retrieved | Unresolved DOI gap |
| DOI.org | `site:doi.org "Sharp estimates for hyperbolic metrics and covering theorems of Landau type"` | 2026-08-10 | No article DOI retrieved | `NONE RETRIEVED`, not `NONE EXISTS` |
| Sugawa preprint server | `GET https://www.cajpn.org/pp01/0102.html` and `GET https://www.cajpn.org/pp01/0102.pdf` | 2026-08-10 | Official landing page and complete preprint | Submission/revision dates and C0 theorem verified |
| Kyungpook Mathematical Journal | `GET https://kmj.knu.ac.kr/journal/view.html?uid=1249&vmd=Full` | 2026-08-10 | Official article page | Journal citation and online date verified |
| KCI | Exact-title search for `Estimates of Hyperbolic Metric with Applications to Teichmuller Spaces` | 2026-08-10 | KCI record `ART000917047` | Volume/pages/UCI/no DOI field confirmed |
| Springer / DOI.org | `GET https://doi.org/10.1007/s11139-019-00224-2` | 2026-08-10 | Ramanujan Journal version of record | Publication chronology and preprint citation verified |
| arXiv | `GET https://arxiv.org/abs/1901.01218` and v1/v2 PDF records | 2026-08-10 | Faulhuber preprint | Fixed-area theorem distinguished from C1/C2 |
| University of Vienna repository / DOI.org | `GET https://doi.org/10.25365/thesis.45666` | 2026-08-10 | Thesis metadata; downloaded thesis PDF | C0 normalization checked; web endpoint intermittently timed out |
| Springer / DOI.org | `GET https://doi.org/10.1007/s00209-020-02507-7` | 2026-08-10 | Math. Z. publisher page | Different-functional square theorem excluded from C1/C2 |
| Springer / DOI.org | `GET https://doi.org/10.1007/s00605-024-02051-0` | 2026-08-10 | 2025 publisher page/references | Eremenko still cited as arXiv preprint; no resolution claim |
| Internet Archive | `GET https://archive.org/details/arxiv-1110.2696` | 2026-08-10 | Archive item metadata | 2013 mirror/add date recorded; not a version/publication event |
| Search engine / ar5iv | Exact title and `arXiv:1110.2696` with `ar5iv` domain | 2026-08-10 | No inspectable ar5iv rendering retrieved | Unresolved source gap |
| WorldCat / library-catalog discovery | Exact-title searches for the 2009 note and 2011 preprint | 2026-08-10 | No exact useful catalog record retrieved | Unresolved; no negative inference |
| Google Scholar | Exact-title/citation search | 2026-08-10 | Access returned 403/restriction | Restricted search; no negative inference |
| Semantic Scholar | Exact-title/direct record requests | 2026-08-10 | Search snippets available; direct endpoint returned 403 | Restricted; used only for discovery |
| NASA ADS | arXiv citation link from the official arXiv page | 2026-08-10 | JavaScript/challenge page | Uninspected/restricted |
| Search engine | `site:arxiv.org rectangular lattice hyperbolic metric square extremal universal cover "Gamma(1/4)"` | 2026-08-10 | Eremenko/Faulhuber and unrelated results | No later C1/C2 proof retrieved |
| Search engine | `site:doi.org rectangular lattice hyperbolic metric square extremal universal cover Landau` | 2026-08-10 | Faulhuber and unrelated DOI results | No target-functional C1/C2 theorem retrieved |
| Search engine | `"Find the maximum of one function of one variable" solution Eremenko 2026` | 2026-08-10 | Current author unsolved page | Current open status corroborated |
| Search engine | `"On the hyperbolic metric of the complement of a rectangular lattice" cited by 2026` | 2026-08-10 | Later citations including 2025 article | No explicit solution/update retrieved |

## FAILED_OR_RESTRICTED_SEARCHES:

| Source/search | Failure or restriction | Consequence |
|---|---|---|
| Required adjacent packet `.zip.sha256` | Not supplied beside the uploaded ZIP and not present as another conversation file | Strict `PACKET_INTEGRITY` is FAIL; observed ZIP hash cannot be compared with an external expected hash |
| Current *Annales Academiae Scientiarum Fennicae* article page/PDF | Anubis proof-of-work/JavaScript bot barrier and repeated timeouts | Author manuscript was inspected; current publisher bytes and exact issue-day metadata remain unresolved |
| Wayback Machine snapshots of the 2009 note and current unsolved page | CDX/direct snapshot routes were unavailable or unsafe in the browsing environment | Historical author-page revision dates cannot be exhaustively reconstructed |
| Google Scholar | 403/restricted | Citation count and full forward-citation list unresolved |
| Semantic Scholar | Direct endpoint 403; snippets only | Full record/citing list unresolved |
| NASA ADS | JavaScript/challenge page | ADS citation data uninspected |
| ar5iv | No usable exact rendering retrieved | arXiv original used instead |
| MathSciNet | Full public review/detail access restricted | MR2140301 identified through citations, but review text uninspected |
| zbMATH | Exact public search did not yield an inspectable relevant record | Unresolved index gap |
| OpenAlex / OpenAIRE | Exact-title search produced no useful inspectable target record; KCI supplied only partial OpenAlex metadata for Sugawa | Forward-citation completeness unresolved |
| Crossref | No exact journal DOI record retrieved for the 2005 article | Must report `NONE RETRIEVED`, not that no DOI exists |
| WorldCat/library catalogs | No useful exact record retrieved for the informal 2009 note or arXiv preprint | Catalog chronology unresolved |
| University of Vienna thesis web endpoint | Intermittent timeout | Original downloaded thesis PDF and DOI metadata were still inspected |
| Kyungpook journal PDF endpoint | Direct journal PDF format was not consistently retrievable by the browser | Official 2001 preprint PDF and official 2002 journal metadata were inspected |
| Baernstein 1994 problem-book chapter | Complete original scan not retrieved | Exact precursor wording and whether it states a rectangular square conjecture remain unresolved |
| Baernstein–Vinson 1998 chapter | Full text paywalled/restricted | Exact theorem wording/numbers unresolved; only primary later summaries and metadata used |

## UNRESOLVED_SOURCE_GAPS:

1. The missing external packet sidecar prevents detached authenticity verification of the uploaded archive.
2. The first **public posting** dates of Eremenko’s 2009 note and the dated November 24, 2004 manuscript are unknown; the report uses their printed dates and distinguishes those from proven public-posting timestamps.
3. The exact issue-publication day and DOI status, if any, of the 2005 *Ann. Acad. Sci. Fenn. Math.* article could not be confirmed from an inspectable current publisher page.
4. Archived revision history of `uns1.html` and `bloch.pdf` remains unresolved because Wayback/CDX access failed.
5. The complete original texts of Baernstein 1994 and Baernstein–Vinson 1998 were not accessible; neither is used as load-bearing evidence for C0–C3.
6. Full MathSciNet, zbMATH, Google Scholar, Semantic Scholar, ADS, OpenAlex, and OpenAIRE citation coverage was unavailable or incomplete.
7. No inspected primary source proves C1 or C2, but blocked, unindexed, non-English, privately circulated, or incorrectly cataloged material remains logically possible. Accordingly, `NONE RETRIEVED` is not converted into `NONE EXISTS`.
8. No official erratum for `arXiv:1110.2696v2` was retrieved. The apparent decimal/text slips identified here remain an audit observation, not an author-issued correction.

## CONFIDENCE_BY_CLAIM:

| Claim | Confidence | Basis |
|---|---|---|
| Observed packet SHA-256 and internal ZIP/hash results | **HIGH** | Direct local byte-level verification |
| Strict packet integrity classification | **HIGH** | Protocol explicitly requires adjacent sidecar; it is absent |
| Exact 2009 title, author, date, statement, notation, pages, and lack of problem/version number | **HIGH** | Complete original PDF inspected |
| Frozen basic setup is normalization-equivalent but not literal | **HIGH** | Direct line-by-line comparison |
| Frozen claim scope materially adds square candidate and complete uniqueness | **HIGH** | Those elements are absent from the 2009 note |
| Earliest verified C0 source is Sugawa’s May 30, 2001 preprint | **HIGH among retrieved sources** | Dated official preprint landing page and complete PDF inspected; no earlier C0 derivation retrieved |
| C0 normalization calculation | **HIGH** | Exact conformal scaling and reciprocal-density formula |
| Earliest verified C1 formulation is the November 24, 2004 manuscript / 2005 §11 conjecture | **HIGH among retrieved sources** | Complete manuscript inspected |
| No proof of C1 retrieved | **MODERATE** | Broad search and current official status, but several citation indexes/restricted sources remain incomplete |
| No complete C2 proof retrieved | **MODERATE** | Same limitation; adjacent unique-square theorems were checked and excluded by functional/scope |
| C3 already follows from the 2004/2005 source | **HIGH** | Exact published functional equation/asymptotics plus explicit scale conversion |
| `arXiv:1110.2696` version chronology and v1→v2 semantic change | **HIGH** | Official arXiv timestamps and direct PDF/text diff |
| No journal version of `arXiv:1110.2696` retrieved | **MODERATE-HIGH** | No journal-ref, absent from formal publication list, later sources cite it as preprint; negative bibliographic completeness is not absolute |
| Official status as of cutoff is OPEN rather than stale | **HIGH** | Active author page with 2026 updates and explicit status annotations elsewhere, plus no target solution annotation |

**OVERALL_CONFIDENCE: MODERATE**

The positive source identifications, normalization comparisons, C0 calculation, C3 derivation, arXiv chronology, and current author-page status are high-confidence. Overall confidence is reduced to **MODERATE** because the assignment includes negative/exhaustive literature conclusions, while several citation indexes, archived snapshots, and older full texts were blocked or incomplete.
