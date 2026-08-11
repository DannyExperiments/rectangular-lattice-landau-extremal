LANE: ARCHITECTURE_TERMINOLOGY_COMPONENT_PRIORITY

PUBLIC_SAFE_NORMALIZATION: This repository copy removes 67 opaque internal
citation-rendering tokens from the frozen external report, whose original
SHA-256 is
`6dee187842289b51f6fdcbe30d7327cac0d24bd01878bf38e48a95a82065b460`.
No substantive prose, table entry, chronology, classification, confidence,
or search conclusion was changed.  The adjacent correction receipt records
that the subsequently supplied detached sidecar exactly matched the observed
packet hash, so the effective packet-integrity status is `PASS`; the original
contemporaneous `FAIL` wording below is retained as historical audit text.
Direct public locators for the central sources include the
[2005 BEFS manuscript](https://www.math.purdue.edu/~eremenko/dvi/eto.pdf),
[Eremenko's 2011 paper](https://arxiv.org/abs/1110.2696), the
[Keen--Rauch--Vasquez DOI](https://doi.org/10.2307/1998172), and
[Eremenko's maintained problem page](https://www.math.purdue.edu/~eremenko/uns1.html).
The exact repository-copy hash is recorded in the root checksum ledger and
provenance records.

PACKET_SHA256_OBSERVED: `630d5edc49bde3678b4c33b630db22b633b0eb125996c2ce27e327da073b2bc7`

PACKET_INTEGRITY: FAIL

The observed ZIP passes `unzip -t`; every member listed in the internal `SHA256SUMS.txt` verifies; and every one of the 11 regular members was read. The protocol-level result is nevertheless **FAIL** because the required detached adjacent archive sidecar was absent. The received filename also contains the duplicate suffix `(2)`, whereas the manifest names the canonical archive without that suffix. This is not evidence of payload corruption: the ZIP CRCs and internal ledger are clean. It is a failure of the requested detached-authentication protocol.

Members read:

- `ARCHITECTURE_SEARCH_INDEX.md`
- `BUILD_RECIPE.md`
- `MANIFEST.json`
- `PRIVACY_SCAN.md`
- `PROMPT_ALLOWLIST_AND_LEDGER.json`
- `READ_FIRST.md`
- `SHA256SUMS.txt`
- `SOURCE_AND_CLAIM_SCOPE.md`
- `prompts/LANE_1_OFFICIAL_STATUS_CHRONOLOGY.md`
- `prompts/LANE_2_IDENTICAL_STRONGER_COLLISION.md`
- `prompts/LANE_3_ARCHITECTURE_COMPONENT_PRIORITY.md`

EXECUTION_CUTOFF_UTC: `2026-08-10T17:53:46Z`

Public-source publication cutoff applied in the audit: **2026-08-10T23:59:59Z**. Material first made public after that instant was excluded from affirmative priority findings. The execution cutoff above records when the final Internet search ended, not the source-publication cutoff.

INTERNET_USED: YES

## Scope and controlling distinctions

This is a component-priority audit, not an authorship determination and not a proof audit of either candidate. The candidate reports, source code, interval ledgers, and full derivations were intentionally absent from this packet. Consequently, exact equivalence claims depending on their internal definitions, signs, branch conventions, or normalization are marked structural or unresolved rather than inferred from the architecture index.

The decisive normalization correction is that

\[
a^2+b^2=1
\]

is **not area normalization**. It fixes the fundamental-cell diagonal, equivalently twice the distance from the cell center to a nearest deleted lattice point. The area is \(ab\), which varies with aspect ratio. For the Baernstein–Eremenko–Fryntov–Solynin normalization with lattice periods \(2\pi k\) and \(2\pi i\), write their covering derivative as \(a_{\rm BEFS}(k)\). The target derivative is

\[
D(k)=\frac{a_{\rm BEFS}(k)}{2\pi\sqrt{1+k^2}}.
\]

Their reciprocal identity \(a_{\rm BEFS}(1/k)=a_{\rm BEFS}(k)/k\), strip limit \(a_{\rm BEFS}(0)=4\), square evaluation \(a_{\rm BEFS}(1)=B(1/4,1/4)\), and square-maximizer conjecture are all explicit in §§8–11 of the 2005 paper.

TERMINOLOGY_EQUIVALENCE_TABLE:

| Candidate/index terminology | Historically established or safer terminology | Formula-level relation | Audit disposition |
|---|---|---|---|
| “Area normalization” \(a^2+b^2=1\) | Fixed cell-diagonal normalization; fixed center-to-nearest-lattice-point distance | Cell diagonal is \(\sqrt{a^2+b^2}=1\); cell area \(ab\) is not fixed | **Repair required.** “Area-normalized” is mathematically false here. |
| Deleted rectangular plane lattice | Hyperbolic plane domain \(\mathbb C\setminus\Lambda\); translation cover of a once-punctured rectangular torus | \(\mathbb C\setminus\Lambda\to(\mathbb C/\Lambda)\setminus\{0\}\) is the translation quotient | Do not identify the plane domain with the punctured torus without writing the covering and scale normalization. |
| Elliptic Schwarzian / rectangular accessory parameter | Lamé accessory-parameter problem for a punctured rectangular torus; projective connection | After a half-period shift, Eremenko’s \(P=\frac14(\wp-e_2)\), \(w''+Pw=\lambda w\), gives \(y''+(\frac14\wp+B)y=0\) with \(B=-e_2/4-\lambda\) | Exact problem-specific precedent. |
| “Floquet impedance” \(\sqrt{\gamma/\beta}\) | Characteristic or Bloch impedance of an equal-diagonal transfer matrix; Kard parameterization; depending on coordinates, a Weyl–Titchmarsh or Dirichlet-to-Neumann slope | For \(M=\bigl(\begin{smallmatrix}\alpha&\beta\\\gamma&\alpha\end{smallmatrix}\bigr)\in SL_2\), the off-diagonal ratio determines an impedance coordinate, subject to sign and reciprocal convention | Generic transfer-matrix infrastructure; not a theorem-level collision. Kard’s parameterization is explicitly credited to 1957 in later literature. |
| “Lagrange derivative of Floquet slope” | Green–Lagrange identity; Weyl \(m\)-function / Dirichlet-to-Neumann derivative | The general difference identity \(M(z)-M(\xi)=(z-\xi)S(\bar z)^*S(\xi)\) yields a positive \(L^2\)-norm derivative in scalar coordinates | General identity verified; the candidate’s exact prefactor and sign require its omitted normalization. |
| “Synchronized Robin ground-state reduction” | Coupled principal-Robin-eigenvalue criterion | A problem-specific equivalence between conformal radius and a sum of two Robin ground-state energies | No established historical name or exact prior application retrieved. |
| Barta–Picone/Riccati certificate | Barta lower bound, Picone identity, positive supersolution method, Riccati substitution | If \(v>0\), \(p=v'/v\), then \((-v''+Vv)/v=V-p'-p^2\); matching Robin data lets the principal-eigenvalue comparison apply | Standard infrastructure. Barta’s original membrane bound is from 1937; Picone’s identity from 1910; a Robin Barta theorem is explicit in modern form. |
| “Half-period impedance” \(H\) | Product ratio of even/odd endpoint data; half-cell transfer-data invariant | With normalized even/odd solutions \(E,O\), \(H=EE'/(OO')\); Eremenko’s half-period ratios encode the same four endpoint data | Structural problem-specific precedent; exact Candidate-B sign and complementary-root equivalence remain conditional on omitted definitions. |
| “Fricke commutator ideality” | Parabolic commutator condition through the Markoff–Fricke trace polynomial, followed by a Poincaré fundamental-polygon theorem | \(\operatorname{tr}[X,Y]=x^2+y^2+z^2-xyz-2\); parabolicity alone does not select the required geometric branch | Generic Fuchsian-group infrastructure; application to this developing map not located. |
| “Root tube” | Validated implicit-function tube; interval Newton/Krawczyk continuation | Enclose one zero branch by derivative sign, residual margin, and overlap/continuation checks | Standard validated-numerics concept; exact Candidate-B tube not published in retrieved sources. Krawczyk’s interval Newton operator dates to 1969. |
| “Affine parameter jets” | Affine arithmetic, Taylor models, polynomial/jet propagation | Retain first-order correlations or higher-order polynomial dependence with certified remainder | Standard validated-numerics terminology. |
| “Strip-sector outer envelope” | Domain monotonicity/conformal-radius comparison against strips or sectors | The exact indexed bound is \(2(1+t)/(\pi\sqrt{1+t^2})\) | Strip degeneration is published; the full sector-inclusion package and this exact envelope were not verified in a retrieved source. |

SHARED_COMPONENT_TABLE_S1_S6:

| ID | Earliest exact or structurally equivalent source verified | Formula / theorem location and hypotheses | Classification | Relation to complete C1+C2 | Cutoff and source gaps | Confidence |
|---|---|---|---|---|---|---|
| S1 | Baernstein–Eremenko–Fryntov–Solynin, 2005, §§8–11 | Rectangular lattice, universal cover based at the rectangle center, positive derivative, and the associated hyperbolic-metric problem are explicit at pp. 14–20. | KNOWN_EXPLICIT_FOR_THIS_PROBLEM | Establishes the exact object and formulates the square-maximizer claim as a conjecture; it does not prove C1+C2. | Earlier Hilbert/Klein work is cited there for circular quadrilaterals, but the audit did not verify an earlier source with this exact deleted-lattice/basepoint normalization. | HIGH |
| S2 | Baernstein–Eremenko–Fryntov–Solynin, 2005, equation following the rectangle rescaling in §8 | \(a_{\rm BEFS}(1/k)=k^{-1}a_{\rm BEFS}(k)\), pp. 14–15. After the explicit diagonal rescaling, \(D(k)=D(1/k)\). | KNOWN_EXPLICIT_FOR_THIS_PROBLEM | Symmetry only; it does not establish monotonicity or uniqueness. | The index’s word “area” must be deleted. | HIGH |
| S3 | Baernstein–Eremenko–Fryntov–Solynin, 2005, §9 | \(a_{\rm BEFS}(1)=B(1/4,1/4)\), pp. 16–17. Rescaling yields \(B(1/4,1/4)/(2\pi\sqrt2)=\Gamma(1/4)^2/(2\sqrt2\pi^{3/2})\). | KNOWN_EXPLICIT_FOR_THIS_PROBLEM | Proves C0 only. Finding C0 is not a collision with C1+C2. | Absolute pre-2005 priority for the same normalized constant was not fully resolved; the 2005 derivation is exact and verifiable. | HIGH |
| S4 | Classical Schwarz hypergeometric-triangle theory; exact parameter check verified from the Gauss hypergeometric equation in DLMF | For \((a,b,c)=(1/8,3/8,1/2)\), exponent differences are \((1-c,c-a-b,b-a)=(1/2,0,1/4)\), a permutation of \((1/4,1/2,0)\). Schwarz’s foundational paper is historically dated 1873, but its exact page was not inspected in this audit. | STANDARD_INFRASTRUCTURE | Identifies the square orbifold/triangle uniformization; no global aspect-ratio inequality follows. | Historical absolute priority and the first source specializing this parameter triple to the present square quotient remain unresolved. | MODERATE |
| S5 | Keen–Rauch–Vasquez, 1979, for punctured-torus Lamé accessory parameters; Eremenko, 2011, §4, for the exact rectangular-lattice covering representation | Eremenko defines \(P=\frac14(\wp(\zeta+\omega+\omega')-e_2)\), solves \(w''+Pw=\lambda w\), and writes the ratio Schwarzian \(\{F,\zeta\}=2(P-\lambda)\), pp. 5–7, equations (1), (11). | KNOWN_EXPLICIT_FOR_THIS_PROBLEM | Exact analytic representation, not the extremal inequality. Eremenko’s paper gives numerical evidence and a representation, not C1+C2. | The full 1979 article was restricted; bibliographic metadata and the 2005 paper’s quotation of its heuristic status were inspected. | HIGH |
| S6 | Partial precedent: Baernstein–Eremenko–Fryntov–Solynin, 2005, §8, and Eremenko, 2011, §§1–4 | Published pieces include the circular zero-angle quadrilateral, strip degeneration, and \(a_{\rm BEFS}(0)=4\). The exact paired sector inclusions and envelope \(2(1+t)/(\pi\sqrt{1+t^2})\) were not located. | UNRESOLVED | The known strip limit implies the endpoint constant after scaling, but the indexed full outer-range mechanism was not verified. | Composite component: candidate reports were omitted; exact sector geometry and hypotheses could not be reconstructed from the index. Publication cutoff 2026-08-10T23:59:59Z. | LOW |

CANDIDATE_A_COMPONENT_TABLE_A1_A9:

| ID | Earliest exact or structurally equivalent source verified | Formula / theorem location and hypotheses | Classification | Relation to complete C1+C2 | Cutoff and source gaps | Confidence |
|---|---|---|---|---|---|---|
| A1 | Eremenko, 2011, §4; earlier accessory-parameter setting in Keen–Rauch–Vasquez, 1979 | The real-axis equation \(w''+P w=\lambda w\) and imaginary-axis reciprocal-sign equation are explicit, with Neumann comparison eigenvalues bracketing the accessory parameter, pp. 5–6, equations (1)–(4). | KNOWN_EXPLICIT_FOR_THIS_PROBLEM | Supplies the Hill/Sturm–Liouville representation, not the required global sign theorem. | The exact Candidate-A unit-interval rescaling and potential symbol \(V_t\) were unavailable. | HIGH |
| A2 | Kard’s 1957 symmetric-cell transfer-matrix parameterization, verified through later literature that attributes it to Kard and displays the equal-diagonal impedance form | Reflection-symmetric one-dimensional cells have equal transfer-matrix diagonals; the off-diagonal ratio defines a characteristic impedance up to sign and reciprocal conventions. | STANDARD_INFRASTRUCTURE | A coordinate choice for monodromy; it does not prove the extremal inequality. | Kard’s original Russian article was not retrieved in full, so exact first-use notation is unresolved. | MODERATE |
| A3 | General Green–Lagrange/Weyl-function derivative identity; a modern exact operator statement appears as Proposition 3.5 in the cited source | \(M(z)-M(\xi)=(z-\xi)S(\bar z)^*S(\xi)\), hence the scalar derivative is an \(L^2\)-norm after a fixed boundary normalization. | KNOWN_ELSEWHERE_APPLICATION_NOT_ESTABLISHED | The monotonicity principle is standard. The exact candidate formula \((\rho^2-1)j'(A)=-\int y^2\) was not independently derivable without the omitted definitions of \(\rho,j,y\). | Publication cutoff 2026-08-10T23:59:59Z; exact sign, normalization, and earliest scalar Floquet citation remain unresolved. | MODERATE |
| A4 | Eremenko, 2011, equations (1)–(10) | The real and imaginary half-period equations are evaluated simultaneously; four endpoint ratios \(m,r,m_1,r_1\) satisfy one unique accessory condition, with the covering derivative then given explicitly. | KNOWN_EXPLICIT_FOR_THIS_PROBLEM | This is a published problem-specific horizontal/vertical synchronization, although not in Candidate A’s Robin language. It does not prove C1+C2. | Exact equivalence to \(L_{1/t}Y=-t^2AY\) depends on omitted rescalings. | HIGH |
| A5 | No exact source retrieved | No source located an equivalence of the form \(D(t)\le M_\square\iff E_h(t)+t^{-2}E_v(t)\ge0\) for this lattice-covering problem. | NO_VERIFIED_PRECEDENT_RETRIEVED | This is the most distinctive conceptual bridge in Architecture A. Absence of a retrieved source is not a novelty theorem and does not validate the bridge. | **Search outcome only, not a novelty theorem. Evidence-publication cutoff 2026-08-10T23:59:59Z. Gaps:** Candidate A report omitted; subscriber-only databases and non-indexed theses may contain related reductions; exact Robin parameters were unavailable for formula-string matching. | MODERATE |
| A6 | Picone, 1910; Barta, 1937; modern Robin Barta form in Li–Wang, Theorem 3.1 | The Riccati residual is the algebraic identity \((-v''+Vv)/v=V-p'-p^2\); Barta/Picone converts a positive test function with compatible boundary inequalities into a principal-eigenvalue bound. The Robin version is explicitly invoked in the modern theorem. | STANDARD_INFRASTRUCTURE | Certifies a spectral inequality once A5 and the boundary signs are already proved; it is not a prior C1+C2 result. | Candidate-A sign conventions and endpoint boundary terms could not be audited from the index. | HIGH |
| A7 | Eremenko, 2011, §5, for theta/Jacobi representation; general validated Fourier/interval-tail methods elsewhere | Eremenko explicitly proposes product or series theta representations and Jacobi elliptic formulas for the potential, noting rapid convergence, pp. 10–11. | KNOWN_ELSEWHERE_APPLICATION_NOT_ESTABLISHED | The analytic expansion is problem-specific and published; the claimed uniform, outward-rounded tail certificate was not found applied to this problem. | Exact tail constants, truncation index, and interval implementation were absent. | MODERATE |
| A8 | No source retrieved for this exact proof decomposition or ledger | Local analytic/Riccati jet at the square, exactly 184 compact-range Barta boxes, and a separate outer strip-sector range were not found in public literature. | NO_VERIFIED_PRECEDENT_RETRIEVED | If sound, this is an assembly/evidence layer for C1+C2, not generic machinery. The search result does not prove originality. | **Search outcome only, not a novelty theorem. Evidence-publication cutoff 2026-08-10T23:59:59Z. Gaps:** Candidate report/code/184-box ledger omitted; exact box endpoints and residual polynomials unavailable; restricted repositories and unpublished computations remain possible. | MODERATE |
| A9 | Baernstein–Eremenko–Fryntov–Solynin, 2005, §8 | Their \(a_{\rm BEFS}(k)\to4\) as \(k\to0\) and reciprocity imply, after diagonal scaling, \(D(k)\to4/(2\pi)=2/\pi\) at both reciprocal endpoints. | IMMEDIATE_COROLLARY_OF_VERIFIED_PRIOR_RESULT | This establishes Candidate A’s C3 endpoint value independently of the global maximizer proof. It is not a C1+C2 collision. | Earliest pre-2005 derivation under this exact normalization was not pinned down. | HIGH |

CANDIDATE_B_COMPONENT_TABLE_B1_B9:

| ID | Earliest exact or structurally equivalent source verified | Formula / theorem location and hypotheses | Classification | Relation to complete C1+C2 | Cutoff and source gaps | Confidence |
|---|---|---|---|---|---|---|
| B1 | Classical modular lambda / complete elliptic integral identities, verified in DLMF | For rectangular \(\tau=it\), \(\tau=iK'(k)/K(k)\). With parameter \(m=k^2\), \(t(m)=K(1-m)/K(m)\). | STANDARD_INFRASTRUCTURE | A change of variables compactifying reciprocal aspect ratios; no extremal theorem follows. | Absolute first publication was not audited. | HIGH |
| B2 | Eremenko’s 2011 shifted-Weierstrass Lamé equation plus the standard shifted-\(\wp\) Jacobi identity | DLMF gives \(\wp(z+\omega_2)-e_2\) as a constant multiple of \(-\operatorname{sd}^2\); after half-period and independent-variable scaling, Eremenko’s equation becomes a Jacobi potential of the indexed \(\operatorname{sn}^2/\operatorname{dn}^2\) form. | IMMEDIATE_COROLLARY_OF_VERIFIED_PRIOR_RESULT | Exact coordinate conversion of S5; not a new theorem and not C1+C2. | The exact definition of Candidate B’s \(C\) was absent, so affine sign/scale is stated only up to the displayed conversion. | HIGH |
| B3 | Eremenko, 2011, equations (5)–(10) | Normalized even/odd solutions are evaluated at both half-periods and combined into four ratio variables; one unique complementary condition selects the accessory parameter and gives the covering derivative. | KNOWN_EXPLICIT_FOR_THIS_PROBLEM | Structurally the same problem-specific half-period-impedance/root mechanism. The literal equation \(H(m,C)-H(1-m,-C)=0\) was not found in the retrieved literature. | Exact algebraic equivalence requires Candidate B’s definitions of \(E,O,C,H\) and Wronskian orientation. | MODERATE |
| B4 | Classical Markoff–Fricke trace identity and Poincaré polygon theorem; modern exact sources retrieved in Goldman and Maskit | The commutator trace polynomial is explicit; Maskit gives sufficient fundamental-polygon conditions. These ingredients do not by themselves prove that a particular accessory root gives the intended ideal quadrilateral, branch, or degree-one developing map. | KNOWN_ELSEWHERE_APPLICATION_NOT_ESTABLISHED | Generic branch-selection infrastructure, not an established application proving C1+C2. | No retrieved source contained Candidate B’s full positivity–parabolicity–cyclic-order–Poincaré application. | MODERATE |
| B5 | Eremenko, 2011, equation (10), as the earliest verified problem-specific derivative formula from half-period transfer data | The derivative is expressed explicitly through the real and imaginary half-period variables selected by equation (9). | KNOWN_EXPLICIT_FOR_THIS_PROBLEM | Structurally precedes a formula \(D=1/(2\sqrt J)\) with modular symmetry, but the exact \(J=(K^2+K'^2)H\) normalization was not found verbatim. No monotonicity or C1+C2 is proved there. | Candidate B’s scale conversion and definition of \(J\) were omitted. | MODERATE |
| B6 | Implicit differentiation and quotient-rule Jacobian cancellation | If \(F(m,e(m))=0\), then \(e'=-F_m/F_e\). For \(J=S(m)h(m,e(m))\), \(F_eJ'=S'hF_e+S(h_mF_e-h_eF_m)\). Writing \(h=A/B\) produces a determinant/cancellation numerator of the indexed type. | STANDARD_INFRASTRUCTURE | Pure differential algebra. Priority for this identity does not collide with C1+C2; the substantive issue is the certified sign of the resulting numerator. | The exact meanings of \(A,B,e,S\) and whether the displayed indexed formula has hidden positive denominators could not be checked. | HIGH |
| B7 | Interval Newton/Krawczyk continuation and validated implicit-function methods; interval convexity is standard | Krawczyk’s 1969 operator certifies existence/uniqueness in boxes; later interval methods certify connected root branches. | KNOWN_ELSEWHERE_APPLICATION_NOT_ESTABLISHED | Generic certification method; no source retrieved the exact \(F_e>0\), residual, \(N<0\), final \(J''>0\) package for this problem. | Candidate-B tube geometry, overlap margins, and final square box were omitted. | MODERATE |
| B8 | Machin-type \(\pi\) identities and Landen transformations are classical; Moore’s interval ODE methods date to the 1960s; affine arithmetic to de Figueiredo–Stolfi 1997; high-order Taylor-model ODE verification to Berz–Makino 1998 | Verified ODE integration with high-order Taylor polynomials and remainder bounds is explicit in Berz–Makino; affine arithmetic retains correlations; Moore’s interval-analysis program includes interval Taylor methods. | STANDARD_INFRASTRUCTURE | Every listed ingredient has broad prior use. Their combination for this theorem may still be distinctive, but generic method priority is not theorem priority. | Exact order-12 recurrence, Picard enclosure, special-function tail bounds, and rounding model were unavailable. | HIGH |
| B9 | No source retrieved for the exact finite dyadic certificate | Exactly 663 first-derivative boxes plus one square-neighborhood box, with a matching accessory-tube overlap ledger, was not located in public sources. | NO_VERIFIED_PRECEDENT_RETRIEVED | This is candidate-specific certificate geometry if the omitted files substantiate it; no conclusion about novelty follows from the search. | **Search outcome only, not a novelty theorem. Evidence-publication cutoff 2026-08-10T23:59:59Z. Gaps:** Candidate B report/verifier/663-box ledger omitted; exact dyadic endpoints and hashes unavailable; unpublished or non-indexed certificates cannot be excluded. | MODERATE |

FORMULA_MATCH_TABLE:

| Indexed formula | Retrieved formula | Explicit normalization / transformation | Match assessment | Consequence |
|---|---|---|---|---|
| \(D(t)=d(t)/\sqrt{1+t^2}\), \(D(t)=D(1/t)\) | BEFS \(a(1/t)=a(t)/t\) | \(D(t)=a(t)/(2\pi\sqrt{1+t^2})\) | Exact after scaling | S2 is published infrastructure, not C1+C2. |
| \(M_\square=\Gamma(1/4)^2/(2\sqrt2\pi^{3/2})\) | BEFS \(a(1)=B(1/4,1/4)\) | Use \(B(1/4,1/4)=\Gamma(1/4)^2/\Gamma(1/2)\) and divide by \(2\pi\sqrt2\) | Exact after scaling | C0 exact. |
| Exponent differences \((1/4,1/2,0)\), parameters \((1/8,3/8;1/2)\) | Gauss hypergeometric equation | \((1-c,c-a-b,b-a)=(1/2,0,1/4)\) | Exact up to permutation of singular points | Standard Schwarz-triangle data. |
| \(\{w,z\}=\frac12\wp+2B\) | Eremenko \(\{F,\zeta\}=2(P-\lambda)\), \(P=\frac14(\wp(\zeta+\omega+\omega')-e_2)\) | Shift \(z=\zeta+\omega+\omega'\), set \(B=-e_2/4-\lambda\) | Exact | S5 is explicitly published for this problem. |
| \(y''+(\frac14\wp+B)y=0\) | Eremenko \(w''+Pw=\lambda w\) | Same shift and \(B\) substitution | Exact | A1/S5 precedent. |
| \(j=\sqrt{\gamma/\beta}\) for equal-diagonal monodromy | Kard-type symmetric-cell matrix with equal diagonals and one impedance parameter | Depending on transfer-vector convention, impedance is \(\sqrt{\pm\gamma/\beta}\) or its reciprocal | Structural, convention-sensitive | A2 is standard; exact positivity branch must be proved. |
| \((\rho^2-1)j'(A)=-\int y^2\) | Weyl/DtN difference identity | Scalarize and take a diagonal limit; candidate prefactor comes from its eigenline coordinate | Structural only | Generic monotonicity is known; exact A3 normalization unresolved. |
| \(E_0\ge\inf(V-p'-p^2)\) | Barta positive-test-function bound plus \(p=v'/v\) | Direct algebra and compatible Robin boundary inequality | Exact generic identity | A6 standard. |
| \(D(t)\to2/\pi\) | BEFS \(a(t)\to4\) in the strip limit | Divide by \(2\pi\sqrt{1+t^2}\); at \(t\to0\), limit is \(2/\pi\); reciprocity gives \(t\to\infty\) | Exact corollary | A9/C3 predates the candidate route. |
| \(t(m)=K(1-m)/K(m)\) | \(\tau=iK'(k)/K(k)\) | Put \(m=k^2\), so \(K'(k)=K(1-m)\) in parameter notation | Exact convention conversion | B1 standard. |
| \(r_{m,C}=C+\frac{m(1-m)}4\operatorname{sn}^2/\operatorname{dn}^2\) | Shifted \(\wp\) expressed through \(\operatorname{sd}^2\) | \(\operatorname{sd}^2=\operatorname{sn}^2/\operatorname{dn}^2\); absorb period scale and \(e_2,\lambda\) into \(C\) | Exact form, affine normalization unresolved | B2 is a direct coordinate rewrite. |
| \(H=EE'/(OO')\) and complementary root \(H(m,C)=H(1-m,-C)\) | Eremenko’s \(m,r,m_1,r_1\) half-period ratios and equation (9) | If \(u=O/E\), \(v=O'/E'\), then \(H=1/(uv)\), while Eremenko’s \(m=(u+v)/2\), \(r=(u-v)/2\), so \(H=1/(m^2-r^2)\) on one side | Structural; full complementary equation not certified | B3 has a clear published ancestor, but literal equivalence remains open. |
| \(F_eJ'=S'hF_e+S(A_eB_m-A_mB_e)\) | Implicit derivative plus quotient rule | Multiply \(J'=S'h+S(h_m-h_eF_m/F_e)\) by \(F_e\); if \(h=A/B\), collect the Jacobian numerator | Exact algebraic template | B6 is standard calculus; sign certification is the new burden. |
| Root tube, affine jets, Picard inclusion, order-12 interval Taylor | Krawczyk/interval Newton, affine arithmetic, interval Picard and Taylor-model ODE integration | Candidate-specific composition of established validated-numerics tools | Structural/generic | B7–B8 method precedent, not theorem precedent. |
| \(G=E_h+t^{-2}E_v\), 184 boxes, 663 boxes | No exact formula-string or transformed-form source retrieved | Candidate source material absent | No verified match retrieved | Search outcome only; not evidence of novelty. |

COMPLETE_A_ARCHITECTURE_PRECEDENT: NONE_RETRIEVED

No retrieved source contains the full chain S1–S5 → A1–A4 → exact Robin equivalence A5 → Barta/Riccati sign certificates A6–A8 → C1+C2. The 2005 paper formulates the square maximizer as a conjecture, and Eremenko’s 2011 paper presents a Lamé/accessory representation and numerical graph rather than a proof. This is a documented search outcome through 2026-08-10T23:59:59Z, not a theorem that no such precedent exists.

COMPLETE_B_ARCHITECTURE_PRECEDENT: NONE_RETRIEVED

No retrieved source contains the full chain S1–S5 → B1–B5 → cancellation/sign tube B6–B7 → the exact B8 verifier → the 663+1 dyadic certificate B9 → C1+C2. Eremenko 2011 is the closest problem-specific ancestor for B1–B5, but it stops at representation, shooting, and numerical evidence. This is a search outcome through 2026-08-10T23:59:59Z, not affirmative originality evidence.

DIFFERENT_ARCHITECTURE_PROVING_C1_C2: NONE_RETRIEVED

The earliest problem-specific source retrieved states the square maximizer as a conjecture; the 2011 analytic paper says the extremal statement remained unproved and supplies a computational representation; a later article still describes the associated exact value as conjectural in its Landau-constant context; and Eremenko’s actively maintained problem page continued to list “Find the maximum of one function of one variable” as of August 2026. These facts strongly support `NONE_RETRIEVED`, but they do not logically exclude an unindexed, inaccessible, unpublished, or differently formulated proof.

EARLIEST_MATCHING_FORMULA_OR_LEMMA_BY_COMPONENT:

| Component | Earliest matching source established by this audit | Exactness and priority qualification |
|---|---|---|
| S1 | Baernstein–Eremenko–Fryntov–Solynin, preprint 2004 / publication 2005, §§8–11 | Earliest exact deleted-rectangular-lattice center-cover source verified. |
| S2 | Baernstein–Eremenko–Fryntov–Solynin, 2005, §8 | Exact reciprocity after scale conversion. |
| S3 | Baernstein–Eremenko–Fryntov–Solynin, 2005, §9 | Exact square value under explicit target rescaling. |
| S4 | Schwarz, 1873, historical attribution; exact modern verification in DLMF | Absolute original page/formula not inspected; historical priority unresolved at page level. |
| S5 | Keen–Rauch–Vasquez, 1979, general punctured-torus Lamé accessory problem; Eremenko, 2011, exact present problem | Full 1979 text restricted; 2011 equations are exact and inspected. |
| S6 | Baernstein–Eremenko–Fryntov–Solynin, 2005, for strip limit; no verified source for full sector-envelope bundle | Composite priority unresolved. |
| A1 | Eremenko, 2011, equations (1)–(4) | Exact problem-specific Hill/Lamé form. |
| A2 | Kard, 1957, via later exact attribution and matrix formula | Original article not inspected; exact historical notation unresolved. |
| A3 | Classical Green–Lagrange/Weyl derivative; modern exact Proposition 3.5 retrieved | Exact candidate coordinate formula not independently matched. |
| A4 | Eremenko, 2011, equations (3), (5)–(10) | Structural exact problem-specific synchronization. |
| A5 | None verified by cutoff | Candidate-specific equivalence unresolved; no novelty inference. |
| A6 | Picone 1910; Barta 1937; modern Robin extension | Generic exact infrastructure. |
| A7 | Eremenko, 2011, §5, for theta/Jacobi representation | Validated uniform-tail application not matched. |
| A8 | None verified by cutoff | Exact local-jet/184-box/outer-range assembly not matched. |
| A9 | Baernstein–Eremenko–Fryntov–Solynin, 2005, §8 | Immediate exact target-scaled corollary. |
| B1 | Classical modular-lambda/elliptic-integral theory; exact DLMF formula | Absolute historical first publication not audited. |
| B2 | Eremenko 2011 + classical Jacobi–Weierstrass conversion | Exact equation form after affine scale conversion. |
| B3 | Eremenko, 2011, equations (5)–(10) | Structural match; literal \(H\)-equation not found. |
| B4 | Classical Fricke–Klein trace theory and Poincaré polygon theorem; exact modern formulations retrieved | Application to the indexed branch not established. |
| B5 | Eremenko, 2011, equation (10) | Structural problem-specific derivative formula; literal \(J\) formula not found. |
| B6 | Elementary implicit differentiation and quotient-rule determinant identity | No meaningful exclusive priority attaches to the algebraic cancellation template. |
| B7 | Krawczyk 1969 interval Newton; later validated continuation theory | Generic method only. |
| B8 | Moore 1965/1966 interval ODE; de Figueiredo–Stolfi 1997 affine arithmetic; Berz–Makino 1998 Taylor-model ODE verification | Each major validation ingredient predates the candidate; exact combined implementation not matched. |
| B9 | None verified by cutoff | Exact 663+1 ledger not matched; no novelty inference. |

THEOREM_LEVEL_SOURCE_TABLE:

| Source | Verified theorem/formula scope | Components supported | Does it prove C1+C2? | Notes |
|---|---|---|---|---|
| Baernstein, Eremenko, Fryntov, Solynin, *Sharp estimates for hyperbolic metrics and covering theorems of Landau type*, Ann. Acad. Sci. Fenn. Math. 30 (2005), 113–133 | Exact rectangular-lattice center-cover setup, reciprocal scaling, strip limit, square beta/gamma value; square global maximizer explicitly stated as a conjecture | S1, S2, S3, part of S6, A9 | No | Primary problem-specific source. |
| Keen, Rauch, Vasquez, *Moduli of punctured tori and the accessory parameter of Lamé’s equation*, Trans. AMS 255 (1979), 201–230, doi:10.2307/1998172 | Punctured-torus moduli/accessory-parameter setting | Historical S5/A1 context | No verified theorem collision | Bibliographic metadata inspected; full text restricted. The 2005 paper reports that its computational implicit equations were described by the authors as heuristic. |
| Eremenko, *On the hyperbolic metric of the complement of a rectangular lattice*, arXiv:1110.2696 (2011) | Exact Lamé equation, accessory-root condition, covering-derivative formula, theta/Jacobi computation, numerical graph | S5, A1, A4, A7, B2, B3, B5 | No | Closest published analytic ancestor; its graph shows a numerical square maximum, not a global proof. |
| DLMF, hypergeometric and elliptic-function chapters | Hypergeometric exponent differences; modular lambda/elliptic-period identities; shifted \(\wp\)-Jacobi identities | S4, B1, B2, parts of B8 | No | Authoritative formula source, not problem-specific. |
| Kard, 1957, Optika i Spektroskopiya 2, 236–244, as cited and reconstructed in later transfer-matrix literature | Symmetric-cell transfer matrix and characteristic impedance | A2 | No | Original title/full text not retrieved. |
| Classical Green–Lagrange/Weyl theory; modern Proposition 3.5 cited above | Weyl-function difference quotient and positive derivative | A3 | No | Supports the generic derivative mechanism, not the omitted exact coordinate identity. |
| Picone 1910; Barta, *Sur la vibration fondamentale d’une membrane*, C. R. Acad. Sci. 204 (1937), 472–473; Li–Wang Robin theorem | Positive-supersolution/principal-eigenvalue bounds, including Robin boundary form | A6 | No | Generic spectral certificate. |
| Goldman, *The modular group action on real SL(2)-characters of a one-holed torus* (2003); Maskit, *On Poincaré’s theorem for fundamental polygons* (1971) | Fricke commutator trace identity; sufficient polygon conditions | B4 | No | Does not establish Candidate B’s branch, prime-end behavior, or properness. |
| Moore, *Interval Analysis* (1966); Krawczyk 1969; de Figueiredo–Stolfi 1997; Berz–Makino 1998 | Interval arithmetic, validated zero inclusion, affine arithmetic, high-order Taylor-model ODE integration | B7, B8 | No | Generic validated-numerics infrastructure. |
| Eremenko, *My favorite unsolved problems*, active page inspected August 2026 | Lists “Find the maximum of one function of one variable” | Status evidence only | No | Corroborative current-status evidence, not proof of absence. |

CITATION_DEPENDENCY_MAP:

| Audit conclusion | Minimum supporting sources | Dependency / limitation |
|---|---|---|
| S1–S3 and A9 have exact prior problem-specific precedent | BEFS 2005 §§8–9 | Requires explicit conversion from side lengths \(2\pi k,2\pi\) to fixed diagonal. |
| C0 is old; A9/C3 is an immediate old corollary | BEFS square value, strip limit, reciprocity | Neither statement proves C1+C2. |
| S5/A1/A4 and structural B3/B5 are problem-specific published infrastructure | Eremenko 2011 equations (1)–(11) | Candidate-specific notation and exact algebraic equivalence remain partly unavailable. |
| A2 is generic equal-diagonal impedance infrastructure | Kard attribution and later displayed transfer matrix | Original Kard text not inspected; sign conventions differ. |
| A3’s generic monotonicity mechanism is standard, exact candidate identity unresolved | Weyl M-function difference identity | Candidate normalization omitted. |
| A6 is standard | Picone/Barta/Robin Barta | Correct use still depends on positivity and exact Robin boundary signs. |
| B4 ingredients are standard but their application is unverified | Goldman trace identity; Maskit polygon theorem | Parabolic trace is not sufficient by itself for correct geometric branch or bijective uniformization. |
| B7–B8 generic computer-assisted methods are old | Moore, Krawczyk, de Figueiredo–Stolfi, Berz–Makino | Does not validate any candidate box or implementation. |
| No complete prior proof was retrieved | BEFS conjecture; Eremenko representation/numerics; maintained problem page | Search/status evidence only, not an impossibility or novelty theorem. |

ATTRIBUTION_OR_TERMINOLOGY_REPAIRS:

1. Replace every occurrence of **“area normalization \(a^2+b^2=1\)”** with **“fixed diagonal normalization \(a^2+b^2=1\)”** or an equivalent geometric description.
2. Attribute the rectangular-lattice center-cover setup, reciprocal identity, strip limit, and square beta/gamma evaluation to Baernstein–Eremenko–Fryntov–Solynin (2005), not to either candidate.
3. Attribute the problem-specific Lamé/accessory representation and half-period shooting formula to Eremenko (2011), with Keen–Rauch–Vasquez (1979) as earlier punctured-torus accessory-parameter context.
4. Describe \(\sqrt{\gamma/\beta}\) as a **Kard/characteristic impedance coordinate for a symmetric transfer matrix**, while stating the exact sign and reciprocal convention used.
5. Describe A3 as a **Green–Lagrange or Weyl-function derivative identity in a candidate-specific Floquet coordinate**, not as a new standalone derivative principle.
6. Describe A6 as a **Barta–Picone positive-supersolution certificate after Riccati substitution**, and cite the Robin boundary version when Robin data are load-bearing.
7. Describe B3’s \(H\) as a **half-period even/odd transfer-data ratio**. Do not imply that “impedance” is a uniquely standardized name for that exact product.
8. Replace “Fricke commutator ideality” with the precise two-stage statement: **Markoff–Fricke parabolic trace condition plus independent Poincaré-polygon/branch/properness verification**.
9. Replace “root tube” with **validated implicit-function tube (interval Newton/Krawczyk type)** unless the candidate formally defines a different certificate.
10. Replace “affine jets” with **affine arithmetic/Taylor-model parameter jets with outward-rounded remainder bounds**.
11. Treat A9/C3 separately: it is an immediate scaling corollary of the 2005 strip limit and reciprocity and is not evidence for the global architecture.

SAFE_COMPONENT_PRIORITY_LANGUAGE:

- “The square value C0, reciprocity, strip degeneration, and the exact endpoint constant are already contained in, or immediate normalization corollaries of, the 2005 rectangular-lattice analysis.”
- “The Lamé/accessory-parameter representation and a structurally equivalent horizontal/vertical half-period root mechanism were published for this problem by Eremenko in 2011.”
- “Equal-diagonal impedance coordinates, Green–Lagrange/Weyl derivative identities, Barta–Picone certificates, Fricke trace identities, Poincaré polygon theorems, interval Newton methods, affine arithmetic, and validated Taylor ODE integration are standard or previously published infrastructure.”
- “No verified public source retrieved through the stated cutoff contains the complete A architecture, the complete B architecture, or a different complete proof of C1+C2.”
- “The exact A5 Robin reduction, A8 184-box assembly, and B9 663+1 dyadic certificate had no verified precedent in the sources retrieved; this is only a search result.”
- “Candidate A’s endpoint claim C3 is not priority-bearing relative to the 2005 source, even if its proof presentation is independent.”

UNSUPPORTED_LANGUAGE_TO_AVOID:

- “The candidates invented the Lamé/accessory formulation.”
- “The impedance, Lagrange derivative, Barta certificate, Fricke identity, interval Taylor method, or affine arithmetic is new.”
- “No one previously proved C1+C2.” The audit establishes only `NONE_RETRIEVED`.
- “A5, A8, or B9 is novel.” The correct statement is `NO_VERIFIED_PRECEDENT_RETRIEVED` with the stated gaps and cutoff.
- “The 1979 Keen–Rauch–Vasquez paper rigorously computes the needed accessory parameter.” The 2005 source expressly quotes its authors characterizing the relevant implicit-equation remarks as heuristic.
- “Parabolic commutator trace alone proves the developing map uniformizes the ideal quadrilateral.” It does not supply cyclic order, side behavior, properness, or degree.
- “The punctured torus and the deleted plane lattice are the same domain.” They are related by a covering quotient.
- “\(a^2+b^2=1\) fixes area.” It does not.
- “A numerical graph or finite certificate count is a theorem precedent.” It is not without a verified proof and exact normalization.

SEARCH_LOG:

Searches were run through the end time stated above, with source-publication filtering at 2026-08-10T23:59:59Z. The search was formula-first and transformation-aware rather than title-only.

| Search family | Representative exact or transformed queries | Principal repositories/source classes checked | Result |
|---|---|---|---|
| Problem object/status | rectangular lattice complement hyperbolic metric; universal cover center rectangle; Landau rectangular lattice maximum | Author pages, arXiv, journal PDFs, DOI/publisher pages, citation chains | Located BEFS 2005, Eremenko 2011, and current author-maintained listing. |
| Schwarzian/Lamé | `"{w,z}" "wp" accessory parameter`; `y''+(1/4 wp+B)y=0`; punctured torus Lamé | arXiv, DLMF, JSTOR/AMS metadata, books, theses/repositories | Exact present-problem formula found in Eremenko 2011; KRV 1979 context found. |
| Hypergeometric square quotient | `1/8 3/8 1/2 Schwarz triangle`; exponent differences `1/4 1/2 0` | DLMF, books, historical references | Exact parameter/exponent calculation verified; absolute specialization priority unresolved. |
| Equal-diagonal impedance | `sqrt(gamma/beta)`; equal diagonal transfer matrix impedance; symmetric periodic potential Kard | Physics/math journals and bibliographies | Kard characteristic-impedance precedent found; exact candidate sign convention unavailable. |
| Floquet-slope derivative | `(rho^2-1) j'(A)`; Weyl m derivative integral square; Dirichlet-to-Neumann spectral derivative | Sturm–Liouville/Weyl literature, primary papers | General norm-square derivative identity found; literal candidate formula not found. |
| Robin reduction/certificate | `E_h+t^-2 E_v`; synchronized Robin eigenvalues conformal radius; Barta Robin Riccati | Spectral/PDE literature, exact phrase and transformed searches | Barta/Picone/Robin infrastructure found; no exact A5 application retrieved. |
| Jacobi/complementary impedance | `H(m,C)-H(1-m,-C)`; `EE'/(OO')`; complementary Lamé monodromy; `sn^2/dn^2` | DLMF, Lamé/Heun literature, Eremenko citation chains | Jacobi conversion and structurally equivalent half-period root found; literal \(H\) equation not found. |
| Fuchsian branch selection | Fricke commutator parabolic ideal quadrilateral; Poincaré polygon punctured torus | Fuchsian/character-variety literature, books, papers | Generic trace/polygon theorems found; no complete Candidate-B application retrieved. |
| Cancellation/sign formula | `A_e B_m-A_m B_e`; implicit derivative cancellation accessory parameter | Exact-string and algebraic-transformation searches | No literal source; formula reduced to elementary implicit differentiation/Jacobian algebra. |
| Validated numerics | Landen interval hypergeometric tails; polynomial Jacobi ODE; affine jets; Picard inclusion; order-12 interval Taylor | Reliable Computing, SIAM, Springer, interval-analysis monographs and papers | All generic methods have precedents; no exact theorem implementation or box ledger found. |
| Endpoint/outer envelope | `2(1+t)/(pi sqrt(1+t^2))`; strip sector conformal radius rectangle lattice | Complex analysis, conformal radius/extremal length literature | Strip limit and 2/π endpoint found; exact sector envelope not found. |
| Finite certificate fingerprints | `184 boxes`, `663 boxes`, exact formula fragments and component combinations | General web, repositories, arXiv, code-index-style searches | No verified public match. |

Backward and forward citation tracing was performed from BEFS 2005, KRV 1979, Eremenko 2011, the DLMF formula pages, the Fricke/Poincaré sources, and validated-numerics sources. Searches also attempted MathSciNet, zbMATH, OpenAlex, OpenAIRE, DOI/Crossref-style metadata, publisher sites, arXiv, JSTOR, Project Euclid/EUDML, institutional repositories, and non-English formula variants.

FAILED_OR_RESTRICTED_SEARCHES:

- The mandatory adjacent detached SHA-256 sidecar was absent.
- Candidate A’s `PROOF_REPORT.md`, verifier, 184-box data, and interval logs were not bundled.
- Candidate B’s `THEOREM_REPORT.md`, verifier, 663+1 box data, root-tube ledger, and branch proof were not bundled.
- The full Keen–Rauch–Vasquez 1979 article was not openly accessible in the retrieved path; only bibliographic metadata and later quotations were available.
- Kard’s 1957 original Russian article was not retrieved in full; the audit relied on later literature explicitly attributing and displaying the symmetric-cell impedance parameterization.
- MathSciNet and parts of zbMATH exposed limited or subscriber-gated records; they did not provide full formula inspection in all cases.
- Direct OpenAlex/API routes were restricted in the browsing environment; ordinary indexed results did not reveal an exact architecture collision.
- Several older German, French, and Russian sources were non-OCR, incompletely indexed, or inaccessible at equation level.
- Exact-string searches for A5, the A3 prefactor, B3’s literal root equation, B5’s literal \(J\), B6’s literal cancellation expression, the 184-box and 663-box counts, and the outer-envelope formula returned no source that could be verified at theorem/equation level.

Every failed or restricted search above is a source gap, not affirmative priority evidence.

UNRESOLVED_GAPS:

1. **Detached packet authentication:** internal integrity is verified, but the missing sidecar prevents a protocol PASS.
2. **Candidate-definition gap:** exact signs, scaling, branch choices, and denominator factors in A2–A5 and B2–B7 cannot be reconstructed fully from a neutral index.
3. **S4 absolute priority:** Schwarz’s 1873 historical role is clear, but the first publication applying the exact \((1/8,3/8;1/2)\) basis to this square lattice quotient was not pinned down.
4. **S6 composite:** the strip limit is old, but the precise centered ideal-quadrilateral sector inclusions and the stated outer envelope remain unverified.
5. **A3 exact identity:** the norm-square derivative principle is standard, but the literal \((\rho^2-1)\) prefactor and negative sign were not checked from Candidate A’s definitions.
6. **A5 exact Robin equivalence:** no source or candidate derivation was available to determine whether it is a direct repackaging of Eremenko’s accessory condition or a genuinely different theorem.
7. **B3/B5 exact algebraic equivalence:** Eremenko’s half-period formulas are structurally close, but the literal \(H,F,J\) identities require the omitted report.
8. **B4 application:** generic Fricke and polygon theorems do not settle whether the candidate’s selected root has the required cyclic prime-end boundary behavior, properness, and degree.
9. **Computer-certificate priority:** no exact prior certificate was found, but unpublished code, private computations, and non-indexed repositories cannot be excluded.
10. **Absolute negative theorem:** the maintained unsolved-problem page and prior papers support current status, but this lane does not establish that no proof existed anywhere by the cutoff.

CONFIDENCE_BY_COMPONENT:

| Component | Confidence | Basis |
|---|---|---|
| S1 | HIGH | Exact primary problem-specific source inspected. |
| S2 | HIGH | Exact reciprocity and explicit scale conversion. |
| S3 | HIGH | Exact beta/gamma evaluation inspected. |
| S4 | MODERATE | Formula exact; absolute historical specialization priority incomplete. |
| S5 | HIGH | Exact Eremenko equations inspected; 1979 full text restricted. |
| S6 | LOW | Composite component; only part matched. |
| A1 | HIGH | Exact Lamé/Hill equations inspected. |
| A2 | MODERATE | Strong historical/structural precedent; original 1957 article unavailable. |
| A3 | MODERATE | General identity exact; candidate coordinate formula unavailable. |
| A4 | HIGH | Structural problem-specific synchronization explicit in 2011. |
| A5 | MODERATE | Broad and exact formula searches negative, but key candidate definitions absent. |
| A6 | HIGH | Classical and modern Robin theorem support. |
| A7 | MODERATE | Expansion precedent exact; validated-tail application uninspected. |
| A8 | MODERATE | Exact fingerprint searches negative; certificate unavailable. |
| A9 | HIGH | Immediate exact rescaling corollary. |
| B1 | HIGH | Authoritative exact elliptic-period formula. |
| B2 | HIGH | Direct Jacobi–Weierstrass conversion. |
| B3 | MODERATE | Strong structural match; literal equation unavailable. |
| B4 | MODERATE | Generic theorems exact; problem-specific application absent. |
| B5 | MODERATE | Published structural derivative formula; exact \(J\) normalization unavailable. |
| B6 | HIGH | Direct algebraic derivation. |
| B7 | MODERATE | Generic validated method well established; exact tube absent. |
| B8 | HIGH | All named generic numerical ingredients have clear precedents. |
| B9 | MODERATE | Exact fingerprint searches negative; ledger absent. |

OVERALL_CONFIDENCE: MODERATE
