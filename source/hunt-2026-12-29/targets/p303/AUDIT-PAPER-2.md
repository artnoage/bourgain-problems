*Report of an AI agent (Grok Bot using Grok Build), 30 and 31 December 2026, that had no part in writing the paper `papers/p303-simple-site-return-spectrum-almost-every-coin.tex`. It is about the version of the paper before the corrections (84 pages, sha256 of the .tex `30a248021c40894bb9f94acd0f17d6133e9ff5880886ee099af992e660b4e0e3`), which had another title; line numbers refer to that version. The part of this auditor: Sections 6 to 8 and 13.2 line by line; Sections 1 to 4 were read. F1, F2, R1 to R4 and the sentence proposed in Part 9 are carried out in the published version. The programs are in `checks/paper-audit-2/`. No human has checked the paper or this report. sha256 of the original report: `c2c377937a16f38462b559c9aa23ddfbe608255db8376548e942b8d25128dc93`.*

# Audit 2 of "Two-dimensional quantum walks: the site return operator has simple spectrum for almost every coin"

**Part: Sections 6, 7, 8 and 13.2, line by line; Sections 1 to 4 read.** Auditor: an AI agent, 30 and 31 December 2026. No human has checked this report.

**Object.** `p303-simple-site-return-spectrum-almost-every-coin.tex` (version before the corrections), sha256 `30a248021c40894bb9f94acd0f17d6133e9ff5880886ee099af992e660b4e0e3` (as expected), and the PDF, 84 pages, sha256 `053d27c6ec811d7202319f2d277e752afe2161233b341f3b2f9545f4464e8bc5`. "l. n" is line n of the `.tex`. "Part n" means a part of this report, "Section n" a section of the paper.

**Method.** I derived every displayed formula and every step of the assigned sections by hand, in three separate passes, and went through the source a fourth time when I checked this report against it. I wrote my own programs for the five constants, for the expansion (7.14), for the operator 𝒴 of actual coins and for the finite data of Section 8; the author's programs were run only for comparison. The cited theorems were opened at the cited places. The original texts and their audits were opened only after my opinion on every statement was fixed. Numerical results are evidence, and no verdict rests on them. (Lemma 7.10 is itself a computation in ball arithmetic; there I checked the program.)

---

## Part 1. Verdict

**My part: VALID WITH MINOR FIXES. The paper as a whole, as far as my part decides it: VALID WITH MINOR FIXES.**

The fixes are one misprint (F1) and one wrong letter in an outline (F2). No statement, proof, formula or constant has to be changed. I found no gap, no constant that is used before it is chosen, and no circular argument. No sentence claims more than is proved, apart from two loose wordings (R3, R4).

| Statement | Verdict |
|---|---|
| 6.1 normal form, (6.1), (6.2) | VALID |
| Lemma 6.1 (level curve, eigenphase), (6.3), (6.4) | VALID (R1 optional) |
| 6.2, (6.5) to (6.8): types A_2 and A_3^-, the 16 pieces | VALID |
| Definition 6.2 (fold point) | VALID |
| Lemma 6.3 (alone on its level) | VALID |
| Lemma 6.4 (three vectors) | VALID |
| **Theorem 4** | **VALID** |
| Section 7, outline before 7.1 | VALID WITH MINOR FIXES (F2) |
| 7.1 (the set 𝒟) | VALID |
| Lemma 7.1 (normal form of the phase); "σ and δ do not depend on choices" | VALID |
| 7.3 (integrals J_j), (7.3) to (7.5) | VALID |
| Lemma 7.2 (local form of M) | VALID |
| Lemma 7.3 (submersions) | VALID |
| Lemma 7.4 (structure of N), (7.11), (7.12) | VALID |
| Proposition 7.5 (expansion of R) | VALID |
| Corollary 7.6 | VALID |
| 7.6 (1), (2), (3) with (7.18), (7.19); Corollary 7.7 | VALID |
| 7.7 (periods), Lemma 7.8 | VALID |
| Lemma 7.9 (exact zeros) | VALID |
| Lemma 7.10 (five constants) and 13.2 (its program) | VALID (R4 optional) |
| 7.8 (N near a symmetric A_3^- point), "Shrinking the circle", (7.34) | VALID (R2 optional) |
| 7.9 (leading term of 𝒴, end of the proof of Theorem 4) | VALID |
| 8.1, 8.2 (toric variety, surface, fibration), Definition 8.1, (8.6) | VALID |
| 8.3 (trivial phases), text before Lemma 8.2 | VALID WITH MINOR FIXES (F1) |
| Lemma 8.2 (free, proper, immersion) | VALID |
| Lemma 8.3 (complement of ℳ), (8.8) | VALID |
| 8.5 (classes), (8.9) to (8.11), Lemma 8.4 | VALID |
| 8.6, Lemma 8.5, (8.12) to (8.14) | VALID |
| Lemma 8.6 (Torelli) (a), (b), (c) | VALID |
| Theorem 5 | stated in Section 8, proved in Sections 8 to 12. What Section 8 contributes is VALID; the theorem as a whole is not part of this audit |
| 13.3 (coin with a fibre of type IV; checked in addition) | VALID |

Sections 2 to 4 belong to another auditor. I read them twice and followed in detail what Section 7 uses (Lemma 2.1(a), Lemma 3.3, Proposition 4.2 Steps 1 to 4). I have no objection.

## Part 2. Findings

**F1 (l. 1749, Section 8.3). Misprint, minor.** `$t\in\Sph^4$` is printed as t ∈ 𝕊⁴, which is the 4-sphere. Meant is a vector of four numbers of modulus 1. *Correct:* `$t\in(\Sph^1)^4$`.

**F2 (l. 1177, outline of Section 7). Wrong letter, minor.** The operator is called `$Y(\delta)$` once and `$Y$` twice. Everywhere else, also in the introduction (l. 183), it is `$\cY$`, and from 7.2 on `Y` is a coordinate. *Correct:* `$\cY(\delta)$`, `$\cY$`, `$\cY$`.

**R1 (l. 1098, last sentence of the proof of Lemma 6.1). Optional.** "h is real because ω and Q are real" does not follow if Q vanishes identically, for instance for Re T_2 = 0, y = 0, T_00 = 0 (then 1 is an eigenvalue of D(k)C for every k). In this case ω = 0 near k = 0, and one can take h = 1. The case never occurs where the lemma is used. *Add in brackets:* "if $Q$ vanishes identically, then $\omega=0$ near $k=0$, and we take $h=1$".

**R2 (l. 1602 and 1604, Section 7.8). Optional.** ε_1 is an absolute constant in 7.7 (l. 1434), and ε_1(λ) is a function here. There is no conflict; `\eps_2(\lambda)` avoids the question.

**R3 (l. 183, Section 1.5). Optional.** "can be continued along the set of the fold points": the proof continues 𝒴 along the larger set of all coins with a point of type A_2. Some of them are not fold points, because other levels may coincide there. The body of the paper (7.6) says it correctly. *Better:* "along the set of all coins with a degenerate critical point of this type, up to a coin for which ...".

**R4 (l. 187, 1534, 2940). Optional.** The five constants are called finite sums of products of Gamma values. They also contain negative powers of Gamma values, because of 1/𝖩_0, and algebraic factors. *Better:* "finite sums of products and quotients of ...". The calculation is not affected.

Corrected texts for all six came with this report (a file of changes that is not published).

## Part 3. Answers to the questions (a) to (h)

**(a) Section 6.** The parametrisation is complete and without repetition: modulo 𝕋⁶ the pairs (coin, critical point with a simple eigenvalue and φ_Eφ_N ≠ 0) are exactly (0,1) × Herm(3), of dimension 10 = 16 - 6, because φ has no zero component and so fixes L up to scalars. Definition 6.2 lists exactly what 7.5 and 7.6 need. In Lemma 6.3 the identification (z,k) ~ (-z,k+(π,π)) makes no difficulty: the partner lies on the curve of the level -z_0. Lemma 6.4 holds for all odd coordinates with ω = ±(X²-Y⁴), so also for those of Lemma 7.1, as 7.8 needs.

**(b) 7.1 to 7.4.** Both normal forms, the reality statements, the integrals with their divergent parts and Lemma 7.2 are right. In Lemma 7.4 the order 0 of 𝒩 in ξ is the constant matrix diag(0, a_22^{-1}) (conjugated by T(q)), and the order 1 is ξ/J_0(1,τ) times a matrix of rank one. Both facts are needed for (7.19), and both are proved.

**(c) Proposition 7.5.** Right for both signs of δ, with one analytic function 𝒴(δ,q). The factor 1/π comes from the two neighbourhoods of ±z_0 and dm = dσ/2π. The factor 6 is (3/2)·4: 3/2 from the lower end |σ| = Λ|δ|^{3/2} of the outer region, 4 from |δ| = e⁴. The outer and the inner region meet at |σ| = Λ|δ|^{3/2} for one fixed Λ, so no matching condition is left open. Analyticity in q holds because the bounds are proved for complex q near 0. Part 5A gives a second derivation, Part 6 (item 2) a numerical test.

**(d) Corollaries 7.6 and 7.7.** The paper does not need the discriminant of a sum. It uses the polynomials f that define 𝒟: f(ℛ_± + t𝒴) is a polynomial in t whose coefficients are convergent power series in e, and it vanishes for t = -6 log e. The term with the smallest order in e and, among these, the highest power of log e would dominate, so all coefficients vanish. As 𝒟 is a closed cone, one can divide by t and let t → ∞. The set of all fold points need not be connected, and the paper does not claim it: 𝒫 is by definition one component of 𝒜̃_2. It contains the image of 𝕋⁶ × (one of the 16 pieces), and by (6.8) every piece has symmetric A_3^- points in its closure. If the branch with Y < 0 is the one in 𝒫, replacing Y by -Y is enough (l. 1546). 𝒴 is never evaluated at the A_3^- coin itself, only at the coins C(λ,ε) with λ > 0.

**(e) 7.6 to 7.9.** All right; details in Parts 4 to 6. I computed the five constants with a program of my own that uses no Gamma values. The eigenvalues of λ^{-4}𝒴_3(λ) have the exact orders λ², λ² (with opposite signs) and λ⁴, and the last one is O(λ⁶); so they are different for small λ.

**(f) One side or both sides? Coinciding levels?** Only the side that belongs to 𝒰 is used. Both half balls {δ > 0} and {δ < 0} lie in 𝒢 automatically: for δ < 0 the two critical points have disappeared, for δ > 0 they are non-degenerate and at different levels, and by Definition 6.2 and compactness all other critical points stay non-degenerate and at different levels. If other critical levels coincide at a coin with an A_2 point, this coin is not a fold point and Corollary 7.6 is not applied to it. The continuation in Corollary 7.7 may pass through such coins without harm, because 𝒴 is defined by N near one level only, and on this level nothing else happens by Lemma 6.3.

**(g) Section 8.** Right.
- (M2) and (8.6) are equivalent for unitary coins (Sylvester, Jacobi).
- Lemma 8.3: I counted all strata again. Corank 1 gives 14. For corank at least 2 the only stratum of dimension 15 is the one with corank 2 and all |d_i| = 1. That is 𝒲_D, up to a set of dimension at most 3 + 7 + 4 = 14 where the three forms are dependent. The other strata give 14, 12, 13 and at most 10 and 6.
- The paper uses the rational spaces 𝖭 (rank 10, signature (1,9)) and 𝖳 (rank 12, signature (2,10)). It makes no statement about discriminants and needs none here.
- 𝖳_+ and 𝖳_- have rank 6 and signature (1,5). Part 5C is an independent check of the decisive sign σℓ' = ℓ'.
- Lemma 8.6: the identification of the lattices preserves the class 𝖠, which is ample on every X_C, so the strong Torelli theorem applies. The isomorphism respects each Θ_f, since a smooth rational curve is the only effective divisor in its class, and it respects 𝓛, since H¹(𝒪) = 0. So (a) applies, and the period map is injective on a slice.
- Dimensions: 16 - 6 = 10 for the coins, 12 - 2 = 10 for the complex period domain, 5 + 5 = 10 for its real part.

**(h) Form.** The author line is exactly "Curated by Paata Ivanisvili", also in the page headings and in the PDF metadata, without affiliation, address or e-mail. Abstract and "Provenance" say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them. There is no internal path and no name of an agent, only the public folder and public file names; a text search in the program folders found none either. Abstract and introduction claim nothing about my part that is not proved (R3 and R4 are matters of wording). The two gaps marked in "Provenance" (independent proofs, audits of this paper) are the intended ones.

---

## Part 4. Line-by-line check: short derivations, and on what the constants depend

### Section 6 (no constants to choose)

- *Lemma 6.1(a).* e^{iα}/(1-e^{iα}) = -1/2 + (i/2)cot(α/2), so ψ = (-1/2+(i/2)K)χ, and qψ = (1/2i)(T-i)χ from V-1 = 2i(T-i)^{-1}. The comparison is (6.3); the converse is a direct check.
- *Lemma 6.1(b).* det(1-D) = 16 sin²(k_1/2) sin²(k_2/2); Kf_0 = bκ_1f_1 - aκ_2f_2; det(qKq+T) = -X_1²X_2²Q with all four terms of E_0; det(1-V) = 8i/det(T-i). Together ω = -2a²b²hQ.
- *(6.5) to (6.8).* On u = ϱ(v_2,v_1) the cubic part of Q is 2τv_1v_2(v_1y_2-v_2y_1)ϱ³. For y = ηv: det T_2 = -τ², E_0 = τ²T_00, which gives (6.6). 𝒜_2 has 9 real parameters and 4 signs, so 16 pieces; with 𝕋⁶ the dimension is 15.
- *Lemma 6.3.* Two components with intersection number at least 2 and total bidegree at most (2,2): only (1,1)+(1,1), (1,0)+(1,2), (0,1)+(2,1). In each case the number is 2 and nothing is left over. The δ-invariants are 1 (cusp) and 2 (tacnode), the arithmetic genus is 1.
- *Lemma 6.4.* (ζ_1,ζ_2) = (iϱ/τ)(-1/v_1, 1/v_2) + O(ϱ²); ⟨φ,Φ̃⟩ → 1/(2τv_1v_2ab); odd part (ϱ/2τ)(T_2-i)(-1/v_1,1/v_2)^T, even part (ϱ²/2i)(T_00-i)f_0. On X = Y² the term X∂_XΦ is odd and does not disturb the even part.

### Section 7

- *Lemma 7.1.* Implicit function theorem in 𝓑_r; the derivative is division with remainder by Y_1^{n-1}. The neighbourhood 𝒲 depends on (C_0,k_0). The critical values p_0 ± 2δ^{3/2}/(3√3) determine p_0 and δ, so σ and δ are functions of the coin and the level alone.
- *7.3.* For n = 3, P^{-1/2} is -iY^{-3/2} at +∞ and |Y|^{-3/2} at -∞, so γ_1 = -2(1+i)Λ^{1/2}. For n = 4 it is -iY^{-2} at both ends, so γ_2 = -2iΛ and the logarithms for j = 1 cancel. arg(e^{iπ/4}P^{-1/2}) ∈ [-π/4,π/4] gives J_0 ≠ 0.
- *Lemma 7.2.* On the chain (7.9) Im(X²+P) ≥ Im s + 2ηx². At s = 0, C = C_0 the only zero on the chain is k_0, so the rest of the chain contributes a holomorphic function. ∫dX/(X²+P) = πP^{-1/2} gives β̄ = (i/4π)Jac·Π. The equation -Yh'-(n/2)h = g_1 has the solution h = -∫_0^1 t^{n/2-1}g_1(tY)dt, so L_P is an isomorphism for P = -Y^n and hence nearby. Order of the constants: r, then η, then s_\*, r_0 > r and the smaller 𝒲; all depend on C_0 only. In (c) the block of b_0J_0 on φ^⊥ is O(|s|^{5/6}) or O(|s|^{3/4}), so 2 Re a_⊥ ≥ 1.
- *Lemma 7.3.* (1-U_0)ψ = i(ξ·V)φ ≠ 0, because φ has no zero component. H = ψφ*+φψ* and H = ψψ* give the submersions.
- *Lemma 7.4.* ξM = J_0(1,τ)b_0 + ξa + ξ²J_1(1,τ)b_1, with b_0 = κ(q)Π_q and (1-Π_q)b_1(1-Π_q) = 0 at ξ = 0. So the lower right block is ξ(a_22+O(ξ²)), and the Schur complement gives the two lowest orders as stated. The domain of 𝒩 depends on C_0.
- *(7.12).* For σ = |σ|e^{iπ} the product of the terms with the exponents -6-n and n carries the factor -e^{iπn/3}. Integer powers do not contribute.
- *Proposition 7.5.* Order of the constants: Λ large and r small, such that |ξ| ≤ r^{1/6}, |τ| ≤ Λ^{-2/3} lies in the domain of 𝒩; then K and e_0, depending on Λ, r, C_0. *Outer region:* a logarithm arises only for m = 4k-6; the upper end gives a power series in δ, the lower end the terms (±1)^k|δ|^{(m+6)/4} = (±1)^k e^{m+6}. *Inner region:* the coefficient W of Log(x-x_c) satisfies W(x_c) = L_0(x_c)β̄(e²Y_c;C), of rank one, because e²Y_c is a double zero of P; so the other three blocks are O(e²|x-x_c|) and stay O(e²) after multiplication with the logarithm. The Schur complement is κJ_0(1+O(e))+O(e). So N is bounded and holomorphic in (e,q) for every x ≠ x_c, and the integral over [-Λ,Λ] is a power series in e.
- *Corollary 7.6.* See (d); the ball depends on C_0.
- *Corollary 7.7.* Open by (1); closed because 𝒴 is analytic in a full ball around the limit coin and agrees there with the functions 𝒴 of the nearby pairs.
- *(7.18).* ∮_+ is 12πi times the coefficient of |σ|^{-1} for σ > 0, ∮_- is -12πi times the one for σ < 0.
- *(7.19).* The coefficient of δ^κ needs m+m' = 4κ-6, which is negative for κ ≤ 1. For κ = 2 the pairs (0,2), (2,0) do not contribute, because the order 0 of 𝒩 is a constant; (1,1) gives E*E·𝒮[1/J_0,1/J_0] = 0.
- *7.7.* p = ℓ+vy+uy²-y⁴ with u = 6, v = -8+ε, ℓ = σ+3-ε. Two of the three small zeros lie in the upper half plane, the fourth zero is -4-σ/64+... The half circle contributes 0, π, 2iΛ; so 𝖩_1 = 𝖷_1-π, 𝖩_2 = 𝖷_2. The constant ε_1 of 7.7 is absolute.
- *Lemma 7.8.* On the two sides of the ray of direction e^{-2πi/3} the argument of 1-4θ³ is π and -π. The Beta integral gives (7.23) for (q+1)/3 < Re s < 1; then continuation in s and the three relations. The induction covers all q ≥ 0 and s ∈ ½+ℤ_{≥0}, because s ≠ (q+1)/3.
- *Lemma 7.9.* The leading coefficients of 𝖷_0 in the versions A, B, C are x_0, e^{iπ/3}x_0, e^{2πi/3}x_0, and 𝖬 multiplies by e^{-iπ/3}. So 𝖬: C → B → A → -C, and C = B-A. From this [1/(J_BJ_C)] = [1/(J_AJ_B)] = -[1/(J_AJ_C)] and 3q' = 0. The other zeros follow from the parity under 𝖬³ and from 𝗋 = h_0+h_1𝗑 with single-valued h_0, h_1; these exist because d is invariant under 𝖬 with the leading coefficient 2i Im(x_0 x̄_1) ≠ 0.
- *Lemma 7.10 and 13.2.* The program evaluates exactly (7.20), (7.22), (7.23), (7.24). Only the coefficients of order at most 6 of 𝗀_1, 𝗀_2, 𝗀_3 are needed, since these functions have no terms of negative order; no series in the program has a term of order below -1, so the truncation at order 12 changes nothing that is used. In the geometric series at most 3 + 6 = 9 factors contribute, and 12 are taken. The weight 1+e^{iπ(m-n)/6} with n+m = -6 is the factor in (7.12). The values in the lemma are right within 10⁻¹².
- *7.8.* The four coefficient equations from (7.8), 𝖩_3 = 3𝖩_1+(ε/4-2)𝖩_0 and (7.31) are right. Order of the constants: ρ, then ε_0, then λ_0, all depending on C_3 only. *Shrinking the circle:* for ε = 0 the point Y = λ is a double zero of P - λ⁴σ, so b_0+λb_1+λ²b_2 = κ_λΠ_λ+O(λ⁴|σ|), and in a basis adapted to Π_λ only the first entry contains 𝖩_0. 𝖳_1 = -π+O(|σ|^{1/6}) and 𝖳_2 = 2π+O(|σ|^{1/2}) are bounded on all six sheets. So M is invertible for 0 < |σ| ≤ 2ρ with bounds that do not depend on σ. For ε ≠ 0 compactness gives ε_1(λ), which may tend to 0 with λ. That is harmless: for each fixed λ only the coefficient of ε³ at ε = 0 is used, and the coefficients G_ij^{(3)}(λ) are analytic at λ = 0, because N is bounded and holomorphic on the fixed domain |σ| ≈ ρ, |ε| < ε_0, |λ| < λ_0.
- *7.9.* (7.35), (7.36), the columns (7.37) and the rows are right; the weights are (1,1,2,3); ⟨ξ_0,ν⟩ = 0 by parity; (7.41) follows from Lemma 7.9. det(γ_ij)_{i,j≤1} = -|ν|⁴|S_12|² < 0. The exterior powers of G^{(3)} have the exact orders λ², λ⁴, λ⁸ and O(λ^{14}), so |μ_1| ≍ |μ_2| ≍ λ², |μ_3| ≍ λ⁴, |μ_4| = O(λ⁶), and μ_1μ_2 < 0.

### Section 8 (no constants to choose)

- *8.1.* 14 vertices (8 of valency 3, 6 of valency 4), 24 edges, 12 facets, one interior lattice point, all lattice distances 1. Y_𝒬 is smooth except at six points of the form ab = cd. The support functions of the segments 𝒬_i are linear on the cones, so (8.3) to (8.5) apply.
- *8.2.* m_ij-m_im_j = -c_ijc_ji; m_3m_123-m_13m_23 = -[13|23][23|13]; m_{I^c} = det C·conj(m_I). At a 3-valent vertex with coefficient 0 the linear part of the local equation still has three non-zero coefficients (1 and two of the numbers in (M1)), so X_C is smooth and transversal there. w has the order 1, -1, 0 on 4 + 4 + 4 facets; the fibres over 0 and ∞ are of type I_4.
- *Lemma 8.2.* The products t_1t_3, t_1t_4, t_2t_3, t_2t_4 and the quotients L_1/L_2, L_3/L_4 converge, and t_1⁴ = (t_1t_3)(t_1t_4)(t_1/t_2). Immersion: (Re a_i+Re b_j)c_ij = 0.
- *Lemma 8.3, corank 1.* v_1u_1 = v_2u_2 = -v_3u_3 = -v_4u_4 and C v̄ = diag(d̄) v̄; the mixed Gram conditions coincide, the two norms give F_1 = F_2 = 0. Independence of dF_1, dF_2: the derivatives in t_i give t_i = cr_i for r_i ≠ 1 and μ_1 = -μ_2c^{-2}; then the four derivatives in log r_i have one strict sign and cannot be proportional to (1,1,-1,-1). F_1 and F_2 are homogeneous in t, so this survives the passage to u modulo ℂ*. Count: 6+6-2+4 = 14.
- *8.5.* χ(𝓛|Θ_f) = 6-4 = 2, so ℓ·Θ_f = 1; χ(𝓛) = 8-4 = 4, so ℓ² = 4; 𝖠² = 24, ℓ·𝖠 = 12, ℓ'² = 4-12+6 = -2.
- *Lemma 8.4.* {det A = 0, tr(AΦ) = ε} is a bundle of affine lines over ℙ¹, and c_1(coker A) = c_1(ker A) has degree ±1.
- *Lemma 8.5.* The trace of σ is -2 on H² (the real part has Euler number 0), -3 on the span of the Θ_f, 1 on ℓ', so 0 on 𝖳. σℓ' = ℓ', because conj(u) spans the left kernel at the point σ(d).
- *(8.13).* The form dx/x∧dy/y∧dw/w has the divisor -ΣD_f, and p_C/w has the divisor X_C-ΣD_f; so the residue has no zeros. c_0 does not depend on C.
- *Lemma 8.6.* (a) h⁰(𝓛⊗𝒪(𝒬_i)^{-1}) = 1 uses H⁰ = H¹ = 0 for 𝒪(𝒬_i)^{-1}, which is (8.5) for a segment without interior lattice points; the relations s_jg_j = Σc_ijs_i'g_i determine C up to 𝔾. (b) An injective holomorphic map between manifolds of dimension 10 is biholomorphic onto an open image; the passage to the real points is Lemma 8.2. (c) Three coins are needed, because x_+ and x_- are known only up to sign.

---

## Part 5. Second derivations

A and B are the two steps that I find most critical. C is an extra check of a sign.

**A. The term -6 log e·𝒴 in Proposition 7.5, by continuation in e.** Let I(e) = R(C(±e⁴,q)), continued along e → e^{iϑ}e, 0 ≤ ϑ ≤ 2π. Fix r_1 with |δ|^{3/2} ≪ r_1 ≪ r, and let the part |σ| ≤ r_1 of the path be the image of a fixed interval under x → σ = e⁶x. There N and N^♯ are bounded and holomorphic in e (inner region), so this part of the integral returns to its value at ϑ = 2π. In the variable σ its end points have made six turns. So the path [-r,r] has become: from -r to -r_1; six positive turns starting at -r_1; the segment; six negative turns ending at r_1; from r_1 to r. For r_1 ≤ |σ| ≤ r the functions N and N^♯ are holomorphic on the six sheets by Lemma 7.4, and there they return to their values, since they are power series in δ = ±e⁴ at fixed σ. Hence the change of I is

(1/π)(∮_- - ∮_+) N^♯N dσ = -12πi·𝒴 by (7.18).

A function A(e) + c·log e·𝒴(±e⁴,q) with a convergent power series A changes by 2πi·c·𝒴. So c = -6, and no higher power of the logarithm can occur, because 𝒴 itself does not change. This confirms the 6, the 1/π and the sign without integrating any series.

**B. 𝒮[1/J_0,1/J_0] = 0 for the case A_2 (Lemma 7.9(a), on which (7.19) rests), from the arguments of two numbers.** For c = 0 write 𝖩_0 = σ^{-1/6}(x_0+x_1τ+x_2τ²+...), τ = εσ^{-2/3}. By (7.22) x_0 = k_{0,1/2}, x_1 = -½k_{1,3/2}, x_2 = (3/8)k_{2,5/2} = 0. So 1/𝖩_0 = Σ_k c_kε^kσ^{(1-4k)/6} with c_0 = 1/x_0, c_1 = -x_1/x_0², c_2 = x_1²/x_0³. In 𝒮 only pairs with (1-4k)+(1-4k') = -6 occur, that is k+k' = 2. So 𝒮[1/𝖩_0,1/𝖩_0] is ε² times the sum of the three terms n = -7, -3, 1:

2|c_1|² + 2 Re((1-e^{-iπ/3}) c̄_0c_2) = 2|c_1|² + 2 Re(e^{iπ/3} c̄_0c_2).

By Lemma 7.8 arg x_0 = -π/6 and arg x_1 = π/6, so x_1²/x_0² has the argument 2π/3, and e^{iπ/3}c̄_0c_2 = -|x_0|^{-2}|x_1/x_0|² = -|c_1|². The sum is 0. By scaling the same holds for J_0(σ,δ), and with Lemma 7.4 this gives 𝒴 = O(|δ|³).

**C. The sign in σℓ' = ℓ' (Lemma 8.5).** The dimension count does not see this sign: with σℓ' = -ℓ' the spaces 𝖳_± would have the ranks 7 and 5, and 6 + 4 is 10 as well. Independent check: σ preserves the span of the Θ_f, and for a very general coin also the space 𝖭 of all algebraic classes, so σℓ' = ±ℓ'. Let C be a unitary coin close to a coin of 𝒲_D. Near the double point X_C is given to leading order by s² - a² - b² = ε² in real coordinates (the constant part of the perturbation can be taken orthogonal to 1, V_1, V_2 for a form of signature (1,3), so its square is negative). The vanishing sphere E_0 consists of the points with s real and a, b imaginary. σ is complex conjugation in these coordinates, so it acts on E_0 as a rotation by π, and σE_0 = E_0. By Lemma 8.4 E_0·ℓ' = E_0·ℓ = ±1. If σℓ' were -ℓ', then E_0·ℓ' = σE_0·σℓ' = -E_0·ℓ', a contradiction.

---

## Part 6. Numerical tests (evidence, not proof)

All programs are my own (folder `checks/paper-audit-2/`; the file `README.md` there gives a list).

1. **Five constants** (`sij_contour.py`). The periods are integrated numerically over a closed curve as functions of σ^{1/6}, followed by a Fourier transform and (7.12); no Gamma values. S_12 = -0.00031122910536024272, S_13 = 0.00117033078950786581, S_22 = 0.00713872543839121673, S_23 = 0.0218651737713025365, S_33 = 0.0363769423214293651, determinant -2.92297134566·10⁻⁸. All digits of the paper are confirmed. The orders ε⁰, ε¹, ε² of all 𝒮[𝗀_i,𝗀_j] and the orders up to ε³ of the six brackets of Lemma 7.9 vanish (to 10⁻³⁶). The printed program of 13.2 runs as it stands and prints radii below 4·10⁻¹⁷ and imaginary parts below 3·10⁻⁷⁵. The program `code/square-lattice/foldball.py` gives the same values with radii below 10⁻²¹, as the paper says.
2. **Expansion (7.14)** (`logtest.py`). A 2×2 model with exactly the structure of Lemma 7.2; the integral over [-r,r] for 46 values of e between 0.012 and 0.06, both signs of δ, 120 digits. The coefficient of e¹² log e in the first matrix entry is ±0.0780182570162992944, and -6(±1)³𝒴_3 gives the same 18 digits; likewise for the other entries and for e¹⁶ log e. There are no other logarithmic terms. The coefficient of δ² in 𝒮[N,N] is 0 (to 10⁻¹⁰⁵).
3. **An actual coin of type A_2** (`walk.py`, `ycal.py`, `t1.py` to `t10.py`). M is computed from the walk, continued to the six sheets, and 𝒴 is formed by (7.12), (7.13). 𝒴 is Hermitian and 𝒴/δ³ converges; the limit has the eigenvalues -0.0150, 0, 0.00025, 0.9908 in this example.
4. **Coins with an A_2 point near a symmetric A_3^- point**, three sets of parameters, λ down to 10⁻⁷. μ_2/μ_1 = -0.0199326, -0.0155061, -0.0244096; predicted by (7.40), (7.41): -0.0199322, -0.0155056, -0.0244093. μ_3/(μ_1λ²) = 1.064707, 0.2436758, 1.8600009; predicted 1.064728, 0.2436825, 1.8600209. The differences decrease linearly in λ. This tests the whole chain (7.7), (7.12) to (7.18), (7.29) to (7.41) with Lemmas 6.4 and 7.8 to 7.10.
5. **Section 8** (`k3test.py`, `rank86.py`, `oddsphere_sign.py`). Polytope, valencies, lattice distances, spectrum 4, 2³, 0³, (-2)⁵; Sylvester, Jacobi and (8.12) to 10⁻¹⁵; 16 zeros of the discriminant in ℂ*. The infinitesimal form of Lemma 8.6(b): the directions Ċ for which dp_C(Ċ) lies in the span of p_C and its three toric derivatives form a space of dimension 6 = dim 𝔾 for three random C (exact arithmetic modulo 2⁶¹-1). The kernel bundle on the vanishing sphere of Part 5C has degree -1.
6. **13.3** (`type4_own.gp`). Exact calculation over ℚ(i), without reduction modulo a prime: order 4 at w = 0 and at w = 1, remaining degree 12, no multiple zero. As stated.

## Part 7. Citations of Sections 6 to 8

I opened each source at the place. [Cox, (1.2)], [Lin, Theorem 4.1], [BB, Theorem 2.5], [Bat, Theorem 4.1.9], [LP, p. 146] (strong Torelli theorem and the remark on ample classes) and [Co, Corollary 3.8] say what is used, and the hypotheses hold. [CL, Theorem 2.3] is on p. 1315 of the printed version, which is the version in the bibliography, so the number is right. (In arXiv:1308.3952 the same theorem has the number 1.3; useful for a reader who only has the preprint.)

## Part 8. Comparison with the original text and its audits (read after my opinion was fixed)

- *Fold.* The original (`SQUARE-LATTICE.md`, Section 4.3) lets δ make four turns and follows the contour. The paper replaces this by the expansion on real coins, which was the second proof in audit A, and carries it out completely. The finding M1 of audit A and the insertions (i) to (iii) of audit E on the change of the circle are covered in a simpler form: the circle is shrunk only for ε = 0, then compactness is used, and the limit ε → 0 is taken for fixed λ. So no uniformity in ε and no identity theorem in ε are needed. The half sentence S1 of audit E (why W has rank one at x_c) is Lemma 7.2(b).
- *Constants.* They agree with those of the original. The identities S_12 = -πS_02, S_13 = -πS_03 are no longer needed.
- *Section 8.* The following findings are carried out: codimension by fibre bundles (audit B, F2; audit C, F5), properness (D, F3), finite stabilisers without (M4) (B, F13; C, F7; D, F7), the vanishing sphere (B, F5), the real form (B, F6). The independence of dF_1 and dF_2 everywhere, which audit B proposed in F3, replaces the case distinction of the original, and it is correct.
- I found no place where the paper loses a hypothesis or a correction of the original.

## Part 9. Readability

An expert can read Sections 6 to 8 without other texts. The proof of Theorem 4 is long, but every step is written out, and I would remove nothing. One sentence would help in 7.8 after (7.27): that ε → C(λ,ε) crosses the hypersurface of the A_2 coins transversally at ε = 0, with δ proportional to ε in first order. The text uses only δ = O(ε), so this is not needed for the proof.

## Part 10. Limits

I did not audit Sections 5 and 9 to 12, and I give no verdict on Theorems 1, 2, 3 and 5. Theorem 2 needs Theorem 5. Sections 2 to 4 were read with care but not derived line by line. The small constants (r, Λ, e_0, ρ, ε_0, λ_0) exist by compactness or continuity and are not explicit; the proof does not need their values.
