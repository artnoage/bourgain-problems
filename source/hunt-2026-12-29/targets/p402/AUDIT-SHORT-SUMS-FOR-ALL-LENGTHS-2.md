*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md` (Sections 3 and 4). It found no gap. Its findings F1 (a hypothesis of Lemma 7 that was used but not stated) and F2 (a condition on g that was missing in one display of Section 4) and the optional remarks F3 to F5 are carried out in the published version. The note refers to the second derivation in Section 7 of the report in a remark after the proof of Lemma 7. The letters 𝐃, 𝐄, 𝐚, 𝐝, 𝐡, 𝐧 and 𝐮 are printed in bold; in the original report and in the audited version they are sans-serif letters. The programs are in `checks/short-sums-all-lengths-2`. sha256 of the original report: bbaaee4869e0f3420304544321fd1abdab2ba0ee55aca24e32c8c509cdc24fb9.*

# Audit of `NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md`, Sections 3 and 4: Lemma 7, proof of Theorem 3 (auditor 2 of 3)

Object: `NOTE-SHORT-SUMS-FOR-ALL-LENGTHS.md`, first version, 42193 bytes, sha256 910b4b085d4fac8b998a4fca62245d74880cb516a6b08ef21497a151e3f8a88a.  
Read as background: SSA (completely) and ALLDIM, Sections 0 to 5. SSA is taken as given. No literature was searched.

## 1. Verdicts

| Item | Verdict | Why |
|---|---|---|
| Lemma 7 (a) | VALID | even s₁ ≤ c₆ is enough for (a) |
| Lemma 7 (b), with (3.1) | VALID WITH MINOR FIXES | F1: "τ small" is missing in the statement |
| Lemma 7 (c) | VALID WITH MINOR FIXES | F1, same reason |
| **Lemma 7 as a whole** | **VALID WITH MINOR FIXES** | F1 |
| (4.1) to (4.4), bad pairs | VALID | |
| Case 1 | VALID WITH MINOR FIXES | F2: a condition on g is missing in one display |
| Case 2 | VALID | |
| **Theorem 3** | **VALID WITH MINOR FIXES** | the statement stands as printed; only the proof needs F1 and F2 |
| **Sections 3 and 4 as a whole** | **VALID WITH MINOR FIXES** | no gap found |

These verdicts presuppose Section 2 (Propositions 5 and 6), which is not my part, and the quoted facts of SSA and ALLDIM. The rest of the text I read once and found no error (Section 9 below).

## 2. Findings

**F1 (minor; Lemma 7, statement).** The lemma is stated for all 0<r′ ≤ τ ≤ r_Γ with s₁ ≤ c₆τ. The proof of (b) uses in addition that τ is small ("for small τ"), and (c) rests on (b). Without this the first line of (b) is false. *Example:* let b and a=b^{-1} both be letters of S_τ and let them follow each other in the word. Then p_a=q_b, so |p_a−q_b| ≥ c₂/2 fails and (3.1) contains a factor 1/0. For a Schottky group in PSL₂(C) (program t5) such words occur with ψ_b(Z(P_i))ψ_a(Z(P_{i+1}))≠0 for τ=0.1, 0.06, 0.03; for τ ≤ 0.01 they no longer occur in the sample. (r_Γ only has to satisfy SSA, (1.3), and here r_Γ=0.1 is possible. Choosing r_Γ smaller, depending on Γ, would be another way to repair the first line of (b).)  
*Effect:* none on Theorem 3. There τ=R^{-e}, e ≥ min 𝐄>0, and R is large.  
*Corrected text:* "**Lemma 7.** *There are K₁ and c₆>0, depending on Γ,o′,K,k, such that for τ ≤ c₆ and s₁ ≤ c₆τ:*". After (4.1) add: "So for large R the hypotheses τ ≤ c₆, s₁ ≤ c₆τ of Lemma 7 are satisfied."

**F2 (minor; Case 1, the displayed sum over a_1,…,a_k and g∈𝒢₁).** The factor w_{a_k}(Z_g) has been dropped. The next sentence, "max|c_j| is comparable with M₂(a₀)", needs C^{-1} ≤ ρ_g ≤ C, and this is false for g∈𝒢₁ with Z_g near q_{a_k}. These g do not occur in (4.3).  
*Corrected text:* write Σ_{g∈𝒢₁, w_{a_k}(Z_g)≠0} in the display, and add: "for these g the number ρ_g is comparable with 1, since |p_{a₀}−q_𝐮|, |Z_g−q_{a_k}| ≥ c₂".

**Editorial (optional).**
- F3, Lemma 7(a): if τ depends on (𝐮,a₀), then so do s₁, 𝒢₁ and S_τ, and s₁ ≤ c₆τ is needed for each value. (b) and (c) concern a single word, so nothing changes there. One sentence would help.
- F4, proof of (c): say why the points z_{i+1} stay away from the poles: |P_{i+1}−q_{e_i}| ≥ c₂/2 by (b), η(P_{i+1}) ≤ Cs₁ and |Z(P_{i+1})−z_{i+1}| ≤ Cs₁², so |Z(P_{i+1})−q_{e_i}|, |z_{i+1}−q_{e_i}| ≥ c₂/4.
- F5, Case 2, close pairs: (1.2) is used with r=s₁, ρ=M^{-ε_E/4}; mention s₁ ≤ M^{-ε_E/4} (true, since s₁ ≤ R^{-30}).

## 3. Lemma 7, line by line

**(a)** *One letter.* If G(P)≠0 only for η(P) ≤ cr, then dist(Z(P),Λ) ≤ r and Σ_eψ_e(Z(P))=1. Replacing g by eg gives the formula; the sum is over g, so torsion does no harm. In a term ≠0 we have c₂ ≤ |go′−q_e| ≤ C and η(go′)=η(ego′)|go′−q_e|²/λ_e, comparable with η(ego′)/r.  
*n letters.* After i steps the function to be decomposed is F(e_1⋯e_iP′)∏\_{j ≤ i}ψ_{e_j}(Z(e_j⋯e_iP′)). It lives at heights comparable with s/(r_1⋯r_i)=s₁r_{i+1}⋯r_n, with constant C^iK. The next letter needs C^iKs₁r_{i+1}⋯r_n ≤ cr_{i+1}. The worst case is i=n−1, where this is C^{n−1}Ks₁ ≤ c. At the end g∈𝒢₁ with K₁=C^nK.  
*τ depending on (𝐮,a₀).* After two steps the function for fixed (𝐮,a₀) does not contain τ, and it is decomposed for each (𝐮,a₀) separately. Only r′ must not depend on a₀, and in Section 4 it depends only on the case.

**(b)** *From the left* (F(P_1)≠0, product ≠0): the heights are those of (a), so η(P_i) ≤ r_i; ψ_{e_i}(Z(P_i))≠0 gives |P_i−p_{e_i}| ≤ Cr_i and, by (1.3), |P_{i+1}−q_{e_i}| ≥ c₂. Hence |p_{e_{i+1}}−q_{e_i}| ≥ c₂−Cτ; here τ must be small (F1).  
*From the right* (W̃_𝐞w_{a_k}(Z_g)≠0): |go′−q_{a_k}| ≥ |Z_g−q_{a_k}| ≥ c₂; then by induction |P_{i+1}−q_{e_i}| ≥ c₂−Cr_{i+1} ≥ c₂/2, |P_i−p_{e_i}| ≤ Cr_i, η(P_i) ≤ Cr_i⋯r_ns₁.  
*Second line.* (1.4) applies with ϱ₁=Cr_{i+1} for i<n and ϱ₁=η_g ≤ K₁s₁ for i=n. I checked the three cases in the proof of (1.4). Since all factors lie in [0,1] and W̃_𝐞=∏\_{i<n}w_{e_i}(p_{e_{i+1}}), the errors add up.  
*(3.1).* η(P_1)=η_g∏λ_{e_i}|P_{i+1}−q_{e_i}|^{-2}. The factors are: 𝐮: λ_𝐮|p_{a₀}−q_𝐮|^{-2}; a_{l−1} and b_l together: λ_{a_{l−1}}·τζ_l; a_k: λ_{a_k}|Z_g−q_{a_k}|^{-2}. Their product with η_g is s·ρ_g·ζ_1⋯ζ_k with exactly the printed ρ_g. ρ_g contains no b_l, and its size is s^{-1}s₁hr′τ^{2k}=1.

**(c)** From Z(aP)=p_a+λ_aO_a(Z−q_a)/(|Z−q_a|²+η²) one gets D_i ≤ Cr_i(η(P_{i+1})²+D_{i+1}) for D_i=|Z(P_i)−z_i|, D_{n+1}=0. Hence D_1 ≤ Chr′τ^{2k}s₁², which is better than the stated Chs₁². The difference formula is ALLDIM, Lemma 2(iii). Its proof uses only the distances from the poles, as the text says, and it holds for d=2.

## 4. Section 4, line by line

- *(4.1).* s₁ ≤ R^{-40(k+1)+5+10k}=R^{-30k−35}. The number of tuples is ≤ C(τ^{2k}s₁)^{-δ}=C(hr′/s)^δ for each a₀, so C(h/s)^δ in all. This is the trivial bound Ch^δ, and every saving below is measured against it.
- *(4.2).* The images 𝐮(Λ∩B(z_{a₀},r′)) lie in Λ, have mass ≥ c(hr′)^δ and bounded overlap; r′ ≤ ϵ is needed and holds in both uses (R^{-5} ≤ R^{-1/2}, R^{-2/3} ≤ R^{-1/10}). SSA, Lemma 3, is used with centres x_ν∈Λ, n=J, α₁=α₀/2<α(Γ), exponent 4^{-J}α₁=𝐚. The constants for the translated polynomials are uniform, since |x_ν−y_\*|/h ≤ C.
- *(4.3), (4.4).* The error is s^δ·C(h/s)^δ·max τ. With |∇χ| ≤ 2/h, |∇P| ≤ CR and (3.1) each replacement in (4.4) is correct.
- *Bad pairs.* Counted over all a₀∈S_{r′} for each of the finitely many e∈𝐄, so a choice e=e(a₀) is covered.
- *Case 1.* Exceptional a₀: ≤ Ch^δR^{-𝐚c₇/2}. For the others e/4 lies within a factor 1±ε_E/8 of y, so e<5, M ≥ R^{c₇/3}, and the phase error is R·r′+M₂(a₀)τ ≤ CM^{-2}. The coefficients c_j=P_j(v(a₀))ρ_g^{2j} do not depend on the b_l. Proposition 6 with N=0 and f_l=ζ_l^{iθ} applies uniformly in θ.
- *Case 2.* |𝐝|=|∇P_0(v(a₀))| up to a factor C. Outside an exceptional set, R^{1/5} ≤ |𝐝|r′ ≤ R^{2/5}; then 2/(25k) ≤ e ≤ 1/(4k), and (4.5) holds. Errors: Rr′²=R^{-1/3}, Rs₁² ≤ R^{-59}, R^{c₇}τ ≤ M^{-7/2}. After Cauchy–Schwarz the factors ζ_l^{iθ} disappear and the phase is ⟨N,O_{a₀}Z_1⋯O_{a_{k−1}}Z_k⟩+Σ(c_j(g)−c_j(g′))(ζ_1⋯ζ_k)^{2j}, with N=σ𝐝u^T and an error |𝐝|στ ≤ CM^{-2}. For |Z_g−Z_{g′}| ≥ M^{-ε_E/4} the norm |N|\_\* lies between cM^{1−ε_E/16−ε_E/4} and CM^{1+ε_E/16}, that is in the range of Proposition 6. Close pairs are counted by (1.2), with δ ≥ α(Γ) ≥ α₀.

All exponent inequalities of Section 4 were also checked in exact rational arithmetic for k ≤ 200 at the end points of y, e and for six values of ε_E (program t4).

## 5. Eight groups of questions, (a) to (h)

- **(a)** The insertion of the letters, the heights and s₁ ≤ c₆τ are correct; τ may depend on (𝐮,a₀). See Section 3 (a) and F3.
- **(b)** Both cases and every factor of (3.1) are correct. ρ_g is bounded and independent of b_1,…,b_k, once τ is small (F1).
- **(c)** The error Chs₁² and the formula for E′Z_g−E′Z_{g′} are correct; the first is not sharp, which does no harm.
- **(c, Section 4)** (4.1) to (4.4) and the count of the bad pairs are correct (Section 4). c₇, c_N and both finite sets 𝐄 depend only on d,α₀,J: 𝐄 depends on c₇,ε_E in Case 1 and on k,ε_E in Case 2. (4.1) uses only 0<e ≤ e′ ≤ 5, so 𝐄 is not used before it is chosen.
- **(d)** The a₀ with small M₂(a₀) are counted correctly, the choice of e for a given a₀ is allowed by Lemma 7(a), and P_0(v(a₀)) is constant for fixed a₀ up to O(Rr′)=O(R^{-4}). N=0 is allowed, because (Q1) holds for every functional whose norm is in the range.
- **(e)** Yes, it is harmless that the vertical terms may be as large as R^{c₇}. The vertical terms are part of the character of E_0⊕R^J, and only the maximum of all coefficients has to lie in [M^{1−ε_E/2},M^{1+ε_E/2}]. As M ≥ R^{2c₇}, |c_j(g)−c_j(g′)| ≤ CR^{c₇} ≤ CM^{1/2}, so the maximum is |N|\_\*.
- **(f)** Yes. A mixed term v^βt^j with j ≥ 1 belongs to P_j, hence to R_ver. If it is ≥ R^{c₇}, Case 1 applies: r′=R^{-5} freezes v, and by (4.2) max_j|P_j(v(a₀))| ≥ R_ver^{1/2} for most a₀. If it is smaller, it is carried along in Case 2.
- **(g)** See Section 6.
- **(h)** See Sections 7 and 8.

## 6. Order and dependence of the constants

d,J give E, 𝐃, n_\*; α₀ gives α₁, 𝐚; then κ_♯(d,α₀,J); then k and ε_E from (Q1) for E, κ_♯, D₀=d; then ε_b,ε₂,ϑ; then ε₃; then c₇=1/(100k), c_N=1/(40(k+1)); then 𝐄; then ε_N, the minimum of finitely many exponents (min 𝐄, ε_bκ_♯min 𝐄/4, 𝐚c₇/2, c₇min(ε₃,2)/3, 𝐚/10, 1/3, 6c₇, 2c₇c₈). So ε_N and c_N depend only on d,α₀,J. Γ,o′,ϕ enter only C, K, K₁, c₆ and the lower bound for R. No constant is used before it is chosen. C does not depend on y_\*, χ, h, s or P.

α(Γ) ≥ α₀ is used in three places: Propositions 5 and 6, (4.2), and δ ≥ α₀ for the close pairs. That Γ preserves the orientation for d=2 is used only through Section 2.

## 7. Second derivation of the critical step ((3.1) and the formula in (c))

The critical point is that the horizontal differences and the height of 𝐮E′go′ are governed by the same product of the Z_l, with factors free of the b_l. Here is a derivation that does not go through the points P_i.

For γ=γ₁γ₂ with p_{γ₂}≠q_{γ₁} the chain rule and |x|²γ′(x)R_x→λ_γO_γ (x→∞) give

 λ_γO_γ=λ_{γ₁}O_{γ₁}J′(p_{γ₂}−q_{γ₁})λ_{γ₂}O_{γ₂}, p_γ=γ₁(p_{γ₂}), q_γ=γ₂^{-1}(q_{γ₁}).

Let E′=f_1⋯f_m, m=2k+1, and W̃_𝐞≠0. By induction from the right, p_{f_j⋯f_m} has distance ≤ Cr(f_j) from p_{f_j}; by induction from the left, q_{f_1⋯f_j} has distance ≤ Cr(f_j) from q_{f_j}. Hence, for small τ,

 λ_{E′}O_{E′}=A+O(τσ), A=σO_{a₀}Z_1O_{a_1}⋯O_{a_{k−1}}Z_kO_{a_k}, |q_{E′}−q_{a_k}| ≤ Cτ,

because λ_{b_l}J′(p_{b_l}−q_{a_{l−1}})O_{b_l}J′(p_{a_l}−q_{b_l})=τZ_l. A is ‖A‖=σζ_1⋯ζ_k times an orthogonal matrix. So for P=go′ with |P−q_{a_k}| ≥ c₂

 Z(E′P)−p_{E′}=(A+O(τσ))(Z(P)−q_{E′})/|P−q_{E′}|², η(E′P)=(1+O(τ))‖A‖η(P)/|P−q_{a_k}|².

The second formula together with η(𝐮E′P)=λ_𝐮η(E′P)/|E′P−q_𝐮|² and |E′P−p_{a₀}| ≤ Cr′ is (3.1). The first one, taken for g and g′, is the difference formula of (c), even directly for the points go′. So both oscillations come from one conformal matrix A: the horizontal part is linear in A, the vertical part is a function of ‖A‖. That is why E_0⊕R^J is the right algebra, and why the c_j(g) contain no b_l.

## 8. Numerical tests (evidence, not proof)

- **t1** (120 digits; random Schottky groups, d=2,3,5; k=1,…,4; τ=10^{-2},…,10^{-5}; 100 words for each choice). Largest values found: relative error in (3.1) 68·τ; |Z(𝐮E′go′)−𝐮(E′Z_g)| 7·λη_g², with λ=η(P_1)/η_g the derivative of the word; error of the difference formula 172·τ‖A‖, both for the points E′Z_g and directly for E′go′; |λ_{E′}O_{E′}−A| 81·τ‖A‖. None of these constants grows when τ→0.
- **t2** (d=2; two groups, one with a limit set close to a circle; seven polynomials, among them t, v₁t, v₁+t, t²−2t, |v|²−t; R ≤ 3000): the normalised sums of Theorem 3 decrease to about the noise level, except for P=Rv₁, which decreases more slowly (0.06 at R=3000). No counterexample. (R is far above (h/s)^{c_N} here, so this tests more than the theorem claims.)
- **t3** (60 digits; genuine letter sets S_r with the partitions of SSA, (1.6), (1.7); τ depends on (𝐮,a₀); k=1,2): Σ∏ψ=1 up to 2·10^{-16}, which is (a); |∏ψ−W̃w|/τ stays bounded down to τ=2·10^{-5} (by about 280 in this group, where c₂ is about 0.01).
- **t4**: exact check of the exponents. No violation.
- **t5**: the example for F1.

## 9. The rest of the text (one reading)

No error found. Points that I recomputed: (1.4); Lemma 4 (value of the polynomial at (p_b,q_b), exponents e(n,m) ≤ 2^{n−J−1}); the exponents ε_b,ε₂,ϑ in Proposition 6; in Theorem 9 the hypotheses of Theorem 3 (y_\*∈Λ, degree ≤ J=8𝐧, N_i ≤ T^{c₀} ≤ (𝐡_i/s)^{c_N}), the number ≤ Q₀ of the pairs (β,j), the Taylor error O(T^{-1}), and the order of the constants (J is fixed before c_N, so there is no circle); (6.1) and the error X^δT^{-κ} in Section 6. This was one reading, not an audit of these sections.

## 10. Limits of this audit

Propositions 5 and 6, the theorem (Q1) and the statements of SSA were taken as given. I did not read OBS, so I say nothing about whether Corollary 2 matches OBS, 4.5.
