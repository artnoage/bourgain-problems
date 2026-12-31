*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`, Sections 0 and 1. Its findings F1 to F9 are carried out in the published version. Line numbers refer to the audited version. sha256 of the original report: 1d4529ba2c65877a996a395f9b23c214a3a496e81c45ff16c0cd9655632f7c5e.*

# Audit A of `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`: Sections 0 and 1, Theorem 1 (local criterion)

**Object.** The audited version of the note, 45118 bytes, sha256 `d2cb70a5231025e1877ca55a1bb6e7f751c0fece729ec91fe001760bbd606680` (checked on my copy at the start and at the end). "Line n" is line n of that version.

**Notation.** As in the text; I write e_p′, c_j′, E_i′ for the functions, numbers and sets which the text denotes by e, c, E with a prime and an index.

**Scope.** Facts (W), (P), (LR), (B); the definition of uniform factorisation and the remarks after it; Lemma 1.1; Lemma 1.2; proof of Theorem 1; Remark 1.3. Sections 2–8 were not audited (I only read the two attributions in Section 8 that belong to Remark 1.3, and checked which results of Section 1 are used later: only Theorem 1 and (P)). I did not look for reports of other readers or for other texts of the author.

**Sources opened.** J. Bourgain, Studia Math. 75 (1983), 193–216 (matwbn, sm75115.pdf; pp. 193–214 read as page images). P. Wojtaszczyk, Studia Math. 65 (1979), 147–173 (matwbn, sm65112.pdf; pp. 147–148 and 151–153). P. F. X. Müller, arXiv:0911.0074, pp. 1–2. A. Acuaviva, T. Kania, arXiv:2605.21711v1, p. 7.

## 1. Verdicts

| Item | Verdict | Findings (Section 2) |
|---|---|---|
| (W), line 16 | VALID | F8 (cosmetic) |
| (P), line 18 | VALID | none |
| (LR), line 20 | VALID | none |
| (B), line 22 | VALID | F7 (cosmetic) |
| Definition of uniform factorisation and the three remarks, lines 24–26 | VALID | F6 (cosmetic) |
| Lemma 1.1 | VALID | F3 (cosmetic) |
| Lemma 1.2 | VALID | none |
| Theorem 1 (Steps 1–5, both directions, and the sentence on complemented subspaces) | VALID | F4, F5 (cosmetic) |
| Remark 1.3 | VALID WITH MINOR FIXES | F1, F2 (minor) |
| **Part A as a whole** | **VALID WITH MINOR FIXES** | F1–F9 |

I found no gap. No constant is used before it is chosen, and none depends on something it must not depend on (table in 3.6). The only sentence that is stronger than what is proved, if it is read literally, is the one in F1. Two smallness conditions are used without being written down: δ ≤ ε in Lemma 1.1 (F3) and the conditions on ε_0 (F4); both are harmless. The quoted theorems are used under their hypotheses. The two places where I expected trouble, namely the functional c of Lemma 1.1, which must be fixed before S is known, and the infinite sums and non-w\*-continuous functionals in Steps 4 and 5, are treated correctly. Lemma 1.1, Case 2 of Lemma 1.2 and Step 3 are confirmed by second derivations (Section 5). The fixes concern wording; the only finding with mathematical content is F1, and the sentence in question is not used anywhere in the file.

## 2. Findings

**F1 (minor). Remark 1.3, line 115: "So the class of complemented subspaces not isomorphic to H^∞ is stable under finite direct sums inside H^∞."** Read literally this also says that a closed direct sum X_1+…+X_n in H^∞ of such subspaces is again complemented. That is not proved, and it is not automatic. Example: H^∞ ≅ H^∞ ⊕ l^∞; let j : H^∞ → l^∞ be an isometric embedding (values on a dense sequence of D), X_1 = H^∞ ⊕ 0, X_2 = {(h, jh)}. Both are complemented, X_1 ∩ X_2 = 0, and X_1+X_2 = H^∞ ⊕ j(H^∞) is closed but not complemented, since j(H^∞) is not complemented in l^∞ (otherwise the A_k would factor uniformly through l^∞, contrary to (f1) in Section 4). (Here the X_i are isomorphic to H^∞, so this is not a counterexample to the sentence. A counterexample would disprove Bourgain's conjecture, because closed sums of finite-dimensional spaces and copies of l^∞ are injective.) What is proved is the last part of the following text.

**F2 (minor). Remark 1.3, first sentence.** The parameters of Lemma 1.1 are not given, and c_k depends on them. Corrected text for F1 and F2:

> **Remark 1.3.** Let T_1+…+T_n = id_{H^∞}. For each k let K(k), c_k be given by Lemma 1.1 with C = max(1, max_i ‖T_i‖), κ = 1/(2n), N = 1, ε = ε_k ≤ 1/2, ε_k → 0. Then Σ_i c_k(T_i|A_{K(k)}) = c_k(ι_{K(k)}) has modulus ≥ 1/2, so one T_i has |c_k(T_i)| ≥ 1/(2n) for infinitely many k. By Lemma 1.1 there are, for these k, maps a, b with ‖a‖ ≤ 1, ‖b‖ ≤ 4 and ‖bT_ia − c'ι_k‖ ≤ ε_k on Z_k, |c'| ≥ 1/(4n). So the A_k factor uniformly through T_i, and by Theorem 1 the identity of H^∞ factors through T_i. Consequently, if X_1,…,X_n are complemented in H^∞ and none of them is isomorphic to H^∞, then X_1⊕…⊕X_n is not isomorphic to H^∞. (If φ is an isomorphism of the sum onto H^∞ and Q_i are the coordinate projections, take T_i = φQ_iφ^{-1}; the identity factors through some X_i, and X_i ≅ H^∞ by (P).)

**F3 (cosmetic). Lemma 1.1, line 58.** |c(ι_K)−1| ≤ δ gives the claim ≤ ε only if δ ≤ ε. Add "(we take δ ≤ ε)".

**F4 (cosmetic). Step 2, line 93.** (i) Lemmas 1.1 and 1.2 are stated for C ≥ 1, so C_1 ≥ 1 is needed. This is automatic, because 1−δ ≤ ‖S_iTJ_i‖ ≤ C_1² for every δ > 0; say so. (ii) The conditions on ε_0 are never listed. They are: ε_0 ≤ 1/4 (for ∏(1−√η_t) ≥ 1/2), γ(1−2ε_0−C_1²√ε_0) − ε_0 ≥ γ/2 (for (1.7)), 12ε_0/γ < 1 (Step 5). They are compatible; for instance ε_0 = (γ/(8(C_1²+1)))² satisfies all of them.

**F5 (cosmetic). Step 4, line 107: "so Σ_p Q_j(N^p) < ∞".** One line is missing. Suggested: "Let ℓ_1,…,ℓ_{2k_j} be the coefficient functionals of b_jR_{(s_j)}, so ‖b_jR_{(s_j)}x‖ ≤ Σ_l|ℓ_l(x)|. For each p choose f_s (s ∈ N^p) for which the norm is ≥ Q_j(N^p) − 2^{-p}. Since the N^p are disjoint, these choices do not interfere, and for unimodular ϵ_p and finite P, |Σ_{p≤P} ϵ_pℓ_l(g_p)| = |ℓ_l(Σ_{p≤P} ϵ_pg_p)| ≤ C_1‖ℓ_l‖. So Σ_pQ_j(N^p) ≤ 1 + C_1Σ_l‖ℓ_l‖."

**F6 (cosmetic). Definition, line 24.** "This is the same as the first notion for T = P" is true with a change of the constant C by the factor ‖P‖ (replace a by Pa).

**F7 (cosmetic). (B), line 22.** Bourgain writes "positive"; the text needs f_i ≥ 0, where some f_i may vanish identically (E_i′ can be empty). This is harmless: "positive" means ≥ 0 there (on p. 214 he applies the lemma to functions |f_m|), and the proof uses only the level sets [M^k ≤ f_m < M^{k+1}], which may be empty.

**F8 (cosmetic). (W), line 16.** The statement used is already Corollary 1.6, p. 152 (with Proposition 1.5, pp. 151–152). Suggested reference: "Cor. 1.6, p. 152, and Thm 1.7, p. 153".

**F9 (cosmetic). Notation.** T is the circle and the operator; D_0 is a finite-dimensional space in (LR) and Step 1 and the set ℕ in Step 3; ϵ is a number and ϵ_i are unimodular constants in Lemma 1.2; in Step 3 "r_s ≥ s" follows from r_1 < r_2 < ….

## 3. Line-by-line check

### 3.1 Section 0

**Conventions, lines 7–12.** The annihilator of H^∞ in L¹ is H¹_0, so the duality is right. V = 2K_{2k−1} − K_{k−1} (Fejér kernels) has the stated coefficients, v_{±2k} = 0, ‖V‖₁ ≤ 3, |V| ≤ Σ|v_l| = 3k ≤ 4k+1. The statements on F_k and on h_w(P_wm) = m are right.

**(W).** Theorem 1.7 (p. 153) says that H_∞ is isomorphic to the l^∞-sum of countably many copies of H_∞ and to the l^∞-sum of the spans of the first n elements of Bočkariov's basis of the disc algebra. The first statement is (W); it is already Corollary 1.6 on p. 152, obtained from Proposition 1.5 (pp. 151–152: H_∞ contains a complemented copy of this l^∞-sum) and the decomposition method. I compared with the scan of the original (Section 8 says that the author used a transcription): number and pages are correct. If Φ : l^∞(H^∞) → H^∞ is an isomorphism, let U be Φ on the first M coordinates and W the first M coordinates of Φ^{-1}. Then WU = id and ‖U‖‖W‖ ≤ ‖Φ‖‖Φ^{-1}‖ for all M.

**(P).** αβ is a projection of X onto α(H^∞) ≅ H^∞, so X ≅ H^∞ ⊕ X_1; also H^∞ ≅ X ⊕ Z. By (W), X ≅ H^∞⊕H^∞⊕X_1 ≅ H^∞⊕X, and H^∞ ≅ l^∞(X)⊕l^∞(Z) ≅ X⊕l^∞(X)⊕l^∞(Z) ≅ X⊕H^∞. Correct.

**(LR).** With E = L¹/H¹_0, E' = H^∞, the principle of local reflexivity gives u : G\*(F\*) → E, ‖u‖ ≤ 1+δ, with ⟨ux, d⟩ = ⟨x, d⟩ for d ∈ D_0. The adjoint G' of uG\* : F\* → E is w\*-continuous, equals G on D_0, and ‖G'‖ ≤ (1+δ)‖G‖. Correct; it is used only with finite-dimensional F and D_0.

**(B).** Lemma 10, p. 210, in the notation of the paper: let τ > 0, let n ≥ (C_3ξ(τ/3))^{18} be an integer, and let f_1,…,f_n be positive, disjointly supported integrable functions on the circle Π. Then there are H^∞-functions φ_m, ψ_m with (i) Σ∫f_m|γ_2−φ_m| ≤ τΣ∫f_m, (ii) Σ|1−ψ_m| ≤ τn, (iii) |φ_m|+|ψ_m| ≤ 1 for each m. P. 213: γ_2 = 2^{-14}γ_1^{11}. P. 203: γ_1 = (1/(2·9²))(1−1/e)², in the proof of Lemma 7 (p. 202, "numerical constants"). So (B) is exactly this lemma:
* the threshold depends on ρ only, and every n ≥ n(ρ) is allowed;
* the system of disjointly supported functions is arbitrary;
* (ii) and (iii) hold pointwise (a.e.) on the whole circle;
* γ = γ_2 is numerical and does not depend on ρ.

The quotation of the conjecture (p. 194) and the reference for the product trick (p. 197) are correct. I also went through the proofs of Bourgain's Lemmas 4–10. They are correct up to harmless slips (in Θ, p. 205, the exponent d−1 should be d; this is absorbed by the function ξ).

**The three remarks after the definition.** Let C be the constant in the definition.
* *Infinitely many k.* For k ≤ k' restrict a from A_{k'} to A_k. Given k and ε, take k' ≥ k in the infinite set.
* *Factor c.* If ‖bTa − c_kι_k‖ ≤ ε with |c_k| ≥ c_0, then c_k^{-1}b works with error ε/c_0 and constant C/c_0. So c may depend on k and on ε.
* *Z_k instead of A_k.* If ‖bTa − ι_k‖ ≤ ε on Z_k, put a'(f) = a(zf) on A_{k−1} and b'(y) = (b(y) − b(y)(0))/z. Then b'Ta'(f) = f + (r − r(0))/z with r = (bTa−ι_k)(zf), so the error is ≤ 2ε and the constant ≤ 2C.
* The three reductions can be combined (this is needed in Remark 1.3).

**"Hence" in Theorem 1.** If X ≅ H^∞, the identity factors through X, so the A_k do. Conversely, if the A_k factor uniformly through X, the first part for T = P gives id = βPα, and (P) applies to Pα : H^∞ → X and β : X → H^∞. Correct.

### 3.2 Lemma 1.1

**(a) Construction.**
* *Følner set.* For j = ∏p^{b_p} ≤ 2k, |jΦ △ Φ|/|Φ| ≤ 2Σ_pb_p/R, so the condition on Φ holds for large R. All elements are multiples of d+1, hence > d. That jn may lie outside Φ does not matter, because the functions h to which this is applied (the d_s) are defined and bounded on all of ℕ.
* *G_ω.* Its frequencies are ≥ n_s − d ≥ 1, |G_ω| ≤ ΣF_d1_{I_s} = 1, and ‖G_ω−v_ω‖₂ ≤ Σ_s‖F_d1_{I_s}−1_{I_s}‖₂ ≤ δ.
* *θ_ω.* Carathéodory's theorem for G_ω/z (in the closed unit ball) gives finite Blaschke products B_n → G_ω/z locally uniformly; θ = zB_n has θ(0) = 0 by construction, θ → G_ω weakly in H², and ‖θ−G_ω‖₂² = 1 − 2Re(θ,G_ω) + ‖G_ω‖₂² → 1−‖G_ω‖₂² ≤ 2δ because ‖G_ω‖₂ ≥ 1−δ. Then ‖θ−v_ω‖₂ ≤ √(2δ)+δ < 3√δ, with room for the limit.
* *(1.2) for every ζ and ω.* |θ_ω−v_ω|² is bounded and continuous off finitely many points, so its Riemann sums over ζ·(q-th roots of unity) converge to the integral (≤ 9δ) uniformly in ζ. There are finitely many ω. So one q serves all ζ and ω.
* *K* is chosen after q. The functions θ_{ω,β}^j are finitely many continuous functions, so F_K → id uniformly on them.
* *Form (1.1).* The points p are the pairs (ω,β), w_p = 1/(number of pairs), e_p = F_Kθ_{ω,β} ∈ A_K, e_p′ = conj θ_{ω,β} ∈ C(T). |c(ι_K)−1| = |E(F_Kθ−θ,θ)| ≤ δ.
* c and K are fixed before S and 𝒢 are given. This is what Theorem 1 needs.

**(b) Estimates.**
* *Pietsch.* S : A_K → H^∞ ⊂ L^∞(m) → L²(m) has π₂(S) ≤ ‖S‖. A_K is a subspace of C(T), so the Pietsch measure λ is a probability measure on T. It depends on S and may be singular (a point mass is possible). This is why v and θ must be defined everywhere and (1.2) must hold at every ζ: then E_β∫|θ−v|²dλ ≤ 10δ for every λ. S̃ is S on the closure of A_K in L²(λ) and 0 on its orthogonal complement.
* *Replacement.* |(SF_Kθ^j,θ^l) − (S̃v^j,v^l)| ≤ C(δ + 2k‖θ−v‖ in L²(λ)) + C·2k‖θ−v‖₂. The average is ≤ C(δ + 2k√(10δ) + 6k√δ).
* *Matrix.* b_{ss'} depends on (n_s,n_{s'}), β, j, l, but not on α. Bessel's inequality for the orthogonal functions w_{s',ln_{s'}} of norm L^{-1/2} gives Σ_{s'}|b_{ss'}|² ≤ L^{-1}C²λ_s, and Σλ_s = 1.
* *Which pairs give different characters.* The exponent vector of α_s^jᾱ_{s'}^l is je_s − le_{s'} modulo Q. For s ≠ s' two pairs can only coincide if they are equal or exchanged; exchanged would need j+l ≡ 0 mod Q, impossible since 2 ≤ j+l ≤ 4k < Q. For s = s' (only used when j ≠ l) the vector is (j−l)e_s ≠ 0. So all are different and nontrivial. For Q = 4k, j = l = 2k the claim fails, so Q > 4k is the right condition.
* *Dependence.* First fix all n_s and average over α: second moment ≤ Σ|b_{ss'}|² ≤ C²/L. The diagonal terms for j = l do not contain α and depend on n_s only, so they are independent for different s, and their variance is ≤ Σ_sC²λ_s/L = C²/L.
* *Mean.* |E d_s(jn) − E d_s(n)| ≤ δ sup|d_s| ≤ δC(λ_s/L)^{1/2}, and Σ_s(λ_s/L)^{1/2} ≤ 1.
* *c_β = Σ_sE_{n∈Φ}d_s(n)* contains no j. It may depend on β, S and λ, which is allowed. |c_β| ≤ C.
* *(1.4).* For fixed (n_s) the characters ᾱ_s^l, 1 ≤ l ≤ 2k < Q, are different for different s; the second moment is Σ_s|(g,w_{s,ln_s})|² ≤ L^{-1}‖g‖₂².

**(c) Conclusion.** κ ≤ |c(S)| ≤ ε_1 + E_β|c_β| ≤ ε_1 + κ/2 + C·P(|c_β| ≥ κ/2). The union bound needs 4k²·(4k²ε_1/ε) + 2kN·(2kCε_1/ε) < (κ/2−ε_1)/C, a condition on ε_1 in terms of k, C, κ, ε, N only. For a: f∘θ is a polynomial in θ without constant term and a(f) = F_K(f∘θ) ∈ A_K, ‖a‖ ≤ 1. For b: ∫gθ^l dm = g(0)θ(0)^l = 0 (l ≥ 1), so b(g)(u)+g(0) = ∫gV(u·conj θ)dm; θ preserves m since θ(0) = 0, so this is ≤ 3‖g‖ and ‖b‖ ≤ 4. **b is defined on all of H^∞ and b(g) ∈ Z_{2k}** (even Z_{2k−1}, as v_{2k} = 0). ‖bSa(z^j)−c'z^j‖ ≤ 2k·ε/(4k²), and summing over j ≤ k gives ≤ ε/2. ‖bg‖ ≤ 2k·ε/(2k). All correct.

### 3.3 Lemma 1.2

**Case 1.**
* h ↦ ∫R_i(h)e_p′ dm is w\*-continuous of norm ≤ C, so ρ_{i,p} with ‖ρ_{i,p}‖₁ ≤ C+1 exists, and τ_i(h) = Σ_pw_p∫h·(J_ie_p)ρ_{i,p}dm. This gives |τ_i(φ)−γτ_i(1)| ≤ ∫|φ−γ|G_i and ‖G_i‖₁ ≤ C(C+1).
* *Σu_i ≤ C a.e.* For each of the finitely many choices i ↦ p(i) and a countable dense set of unimodular (ϵ_i), |Σϵ_iJ_ie_{p(i)}| ≤ C a.e.; at a given point choose p(i) maximal. The number of p's does not enter. This is why M_0 does not depend on K or c.
* *Random selection.* The events {i ∈ σ_0} and {j ∈ σ_0 for some j ≠ i with the point in E_j} are independent, so the expectation is ≤ qM·ϵ·C(C+1). Var|σ_0| ≤ qM gives P(|σ_0| < qM/2) ≤ 4/(qM) < 1/4, and Markov's inequality gives probability < 1/4 for the other bad event. Correct.
* *(B)* is applied to the |σ_0| functions G_i1_{E_i′}, i ∈ σ_0, which have disjoint supports, with n = |σ_0| ≥ qM/2 ≥ n(ρ). Correct.
* *Δ* is the sum of 2·ϵ(C+1) (off E_i), 2·8ϵC(C+1) (on E_i∖E_i′) and ρC(C+1) (from (B)). At least half of the i ∈ σ_0 have error ≤ 2Δ. The second condition 2ρ ≤ η/2 is needed since Σ_σ|1−ψ_i| ≤ ρ|σ_0| ≤ 2ρ|σ|. Both conditions involve only C and η.
* *M_0* is determined by qM > 16 and qM/2 ≥ n(ρ), with q = ϵ²/C. **It depends on C and η only, not on K, M, W_0, c, J, R.**

**Case 2.**
* *𝒦_σ.* The two conditions are intersections of conditions "norm of a w\*-continuous affine image ≤ constant" over all unimodular constants (a countable dense set suffices for the a.e. statement). So 𝒦_σ is convex and w\*-compact, and it contains (0,1).
* *Separation.* If the lemma fails for R with η, then for every σ the convex set misses the closed ball of radius η of l_σ^∞. This gives y^σ with norm 1 and (1.5). (No closedness is needed in finite dimensions, since only "≥" is claimed.)
* *⟨R',t⟩ ≤ ‖R'‖‖t‖ for all bounded R'.* This follows from (LR) with D_0 = the span of the H^∞-components of t, F = l_M^∞(W_0), and δ → 0. Correct.
* *𝒯_σ and 𝒯.* For w\*-continuous R' the map φ ↦ ⟨R',t_{σ,φ}⟩ is affine and w\*-continuous, because h ↦ hJ_ie_p is. So 𝒯_σ is the image of a convex compact set, and the convex hull of finitely many convex compact sets is compact.
* *Separation from the ball.* ‖t‖ ≥ η/C on 𝒯, so 𝒯 and the ball of radius 3η/(4C) are disjoint w\*-compact convex sets. A w\*-continuous functional, that is an element R' of ℒ_∗, separates them strictly: Re⟨R',t⟩ > (3η/(4C))‖R'‖.
* *Contradiction.* Case 1 for R' (norm C, same J, c, M) gives (φ,ψ) ∈ 𝒦_σ with errors ≤ η/2, so Re⟨R',t_{σ,φ}⟩ ≤ ‖y^σ‖₁η/2 < 3η/4. Correct.
* This convexity argument is needed. A direct appeal to local reflexivity would not suffice: R' agrees with R only on a space fixed in advance, while the φ_i of Case 1 depend on R'.

### 3.4 Theorem 1

**Step 1.** WU = id and V_K = id on A_K give GU = id on l_M^∞(A_K). For e in this space F_kUe → Ue w\*, so G'F_kUe → G'Ue = GUe = e in the finite-dimensional range; by compactness of the unit ball the convergence is uniform. STJ − id = G'(bTa−ι_k)F_kU + (G'F_kU−id). With ‖U‖ = 1 one gets ‖J‖ ≤ 1 and ‖S‖ ≤ 6C_WC, independent of K, M, δ. Ranges: J_i is defined on A_K, S_i has values in A_{2K}, and S_iTJ_i is close to the inclusion A_K → A_{2K}. Correct.

**Step 2.** The order is ε_0 → (ε_r, η_r) → (K_r, c_r) → M_r → (J^r, S^r). K_r comes from Lemma 1.1 and does not depend on M_r; M_r depends on C_1 and η_r only. All these objects are fixed for all r before the selections begin. |c_r(S)| ≤ ‖S‖ gives |τ_i^r(h)| ≤ C_1²‖h‖, and |τ_i^r(1)−1| ≤ ε_r+ε_0. Correct.

**Step 3.**
* Lemma 1.2 is applied to the operators Ψ_{s−1}J_i, i ∈ Σ, whose sum still has norm ≤ C_1, and |Σ| ≥ M_{r_s}/2 ≥ M_0(C_1,η_{r_s}).
* For fixed (r,i') the sum over i ∈ σ is ≤ C_1²η_s|σ| (finite sum, linearity, unimodular constants that may depend on r and i'). So at most √η_s|σ| indices i are bad for (r,i').
* *Average over i'.* Counting bad pairs (i,i') gives, for each r, an i(r) ∈ σ which is bad for at most √η_s|Σ_r^{s−1}| of the i'.
* *One i_s for infinitely many r.* σ is finite and was chosen from the data at r_s only, before r varies. So the pigeonhole principle over r ∈ D_{s−1} is legitimate.
* *At least half.* |Σ_r^s| ≥ M_r·∏(1−√η_t) ≥ M_r(1−√ε_0) ≥ M_r/2, the product over t ≤ s.
* *Telescoping.* τ(Ψ_{s−1}) = τ(1) − Σ_{t<s}τ(Ψ_{t−1}(1−ψ_t)), used for (r_s,i_s). The estimates (1.6) for t ≤ s−1 are available there since r_s ∈ D_{s−1} and i_s ∈ σ ⊂ Σ_{r_s}^{s−1}. Then (1.6), second part, gives (1.7).
* |χ_s| ≤ |Ψ_{s−1}|(1−|ψ_s|) = |Ψ_{s−1}|−|Ψ_s|. Correct.

**Step 4.**
* Lemma 1.1 is applied with k = k_j = r_{s_j}, for which K_{k_j} and c_{k_j} were fixed in Step 2; ‖S_j^♯‖ ≤ C_1², |c(S_j^♯)| ≥ γ/2 = κ.
* *𝒢_j* is finite and known at step j: it uses only s_1,…,s_j and a_1,…,a_{j−1}. It has at most (j−1)k_j ≤ k_j² = N elements (k_j ≥ s_j ≥ j), of norm ≤ C_1².
* *Σ_p|ℓ(g_p)| ≤ C_1‖ℓ‖ for ℓ that are not weak-star continuous.* For finite P and unimodular ϵ_p, Σ_{p≤P}ϵ_pℓ(g_p) = ℓ(Σ_{p≤P}ϵ_pg_p) and |Σ_{p≤P}ϵ_pg_p| ≤ C_1Σ_s|χ_s| ≤ C_1. Only a finite sum of elements of H^∞ is used. No w\*-continuity and no interchange with an infinite sum is involved.
* *The infinite sum over i > j.* It is one function h ∈ H^∞ (bounded, a.e. convergent). Q_j(N') is defined as a supremum over such functions, and R_{(s_j)} is applied to h as an element of H^∞. The text never claims that R_{(s_j)}h is the sum of the R_{(s_j)}-images. Correct.
* N_j is chosen after b_j, and s_{j+1} ∈ N_j after N_j. No circularity.

**Step 5.** 𝒥(f) = Σ_{i<j}(…) + (j-th term) + h_j is a sum of finitely many elements of H^∞, so linearity suffices to get the three terms. Errors, multiplied by |c_j′|^{-1} ≤ 4/γ: ε_{k_j} for the j-th term; for i < j at most Σ_{i<j}Σ_l|f_{i,l}|ε_{k_j} ≤ k_j²ε_{k_j}; ε_0 for h_j, because s_i ∈ N_{i−1} ⊂ N_j for i > j. 𝒜f = (F_{k_j}f) has values in Z_{k_j}; 𝒰 is linear with norm ≤ 1 and values in zH^∞ (w\*-closed); 𝒰𝒜 = id since F_{k_j}f → f w\*. So 𝒰𝒮T𝒥𝒜 is invertible on zH^∞, and zH^∞ is isometric to H^∞. The identity of H^∞ factors through T. Correct.

### 3.5 Remark 1.3

The proof is correct with the parameters of F2. The attribution of the case n = 2 is supported by Müller, arXiv:0911.0074, p. 2: for operators T on l^∞(H^p), 1 < p ≤ ∞, the identity factors through T or Id−T, with a reference to several papers and the case p = ∞ attributed to Bourgain's Israel J. Math. paper. The table on p. 7 of arXiv:2605.21711v1 has "?/?" for H^∞, as stated. I have not read the Israel J. Math. paper.

### 3.6 Order of the choices

| Place | Given | Chosen, in this order | Must not depend on |
|---|---|---|---|
| Lemma 1.1 | k, N, C, κ, ε | ε_1; L, δ; d; Φ, Q; θ_ω; q; K; c | S, 𝒢 (correct) |
| Lemma 1.1, after S, 𝒢 | S, 𝒢 | λ, S̃; c_β; (ω,β), θ; a, b, c' | – |
| Lemma 1.2 | C, η | ϵ, ρ; q, n(ρ); M_0 | K, M, W_0, c, J, R (correct) |
| Steps 1, 2 | C, C_W, γ | C_1; ε_0; ε_r, η_r; K_r, c_r; M_r; J^r, S^r | later selections (correct) |
| Step 3, step s | everything above, D_{s−1}, Σ^{s−1}, Ψ_{s−1} | r_s; σ, φ_i, ψ_i; i(r); i_s, D_s, Σ^s | – |
| Step 4, step j | N_{j−1}, a_i (i < j) | s_j; 𝒢_j; a_j, b_j, c_j′; N_j | – |

## 4. Does Theorem 1 prove too much?

**(f1) Projection onto an l^∞-subspace.** Let T factor through l^∞(Γ) (for instance Pf = Σf(z_n)F_n for an interpolating sequence (z_n) with Σ|F_n| ≤ M). The A_k do not factor uniformly through T. Suppose a : A_k → l^∞(Γ), b : l^∞(Γ) → H^∞, ‖a‖‖b‖ ≤ C, ‖ba−ι_k‖ ≤ ε. Extend a to C(T) with the same norm (l^∞(Γ) is injective), compose with b and with V_k, and average over rotations. The result is a convolution on C(T) with an analytic polynomial μ, ‖μ‖₁ ≤ 3C, |μ̂(j)−1| ≤ 3ε for 0 ≤ j ≤ k. Hardy's inequality gives (1−3ε)log(k+1) ≤ Σ_{j≥0}|μ̂(j)|/(j+1) ≤ π‖μ‖₁ ≤ 3πC. So C → ∞. Theorem 1 therefore says nothing false here. The functional of Lemma 1.1 also behaves as it should: the numbers (Pz^m,z^m), m ≥ 0, are the Fourier coefficients of an H¹-function (F. and M. Riesz), so they tend to 0, and this forces c(P) → 0 as δ → 0 and L, d, q → ∞ in the construction of c.

**(f2) Identity.** a = ι_k, b = id, and the conclusion is trivially true. The proof then factors the identity through the l^∞-sum of the spaces Z_{k_j}. That the identity of zH^∞ factors through this sum is also clear directly (f is the w\*-limit of F_{k_j}f), so nothing false is produced.

**(f3) A nontrivial case where the conclusion can be checked directly.** Let ℍ be the upper half-plane and Tf(w) = f(w+i) on H^∞(ℍ). This is composition with φ(z) = (1+z)/(3−z), and |φ| < 1 a.e. on the circle.
* *Hypothesis.* With θ = e^{iδw} we have ‖T(f∘θ)−f∘θ‖ ≤ kδ‖f‖ for f ∈ Z_k (Bernstein), and b(g)(u) = ∫g(V(u·conj θ)−1)dμ, with μ a probability measure of Fejér type whose Fourier transform is supported in (−δ,δ), satisfies ‖b‖ ≤ 4 and b(f∘θ) = f. So the A_k factor uniformly through T, and Theorem 1 claims that the identity factors through T.
* *Conclusion, without Lemmas 1.1 and 1.2.* Put 𝒥(f_j) = ½Σφ_j·(f_j∘θ_j), φ_j(w) = (y_j/(w−x_j+iy_j))², θ_j = e^{iδ_jw}, with δ_jk_j small, δ_jy_j large (depending on k_j), x_j/y_j large, and x_j, y_j growing fast. Then Σ|φ_j| ≤ 2 on ℝ, ‖T𝒥−𝒥‖ is small because all pieces vary slowly at scale 1, and the maps b_j (mean near x_j, where φ_j ≈ −1) satisfy b_jT𝒥(f) ≈ −½f_j uniformly in j. As in Step 5 the identity factors through T. The theorem gives the right answer.

**(f4) A noncompact operator for which both sides fail.** The restriction H^∞({|Im w| < π/2}) → H^∞({|Im w| < a}), a < π/2, is not compact. By f(w) = (1/2πi)∫f(ζ)e^{−(ζ−w)²}(ζ−w)^{-1}dζ over the boundary of the larger strip it factors through an L^∞-space. L^∞-spaces are injective, so the argument of (f1) applies, and neither the hypothesis nor the conclusion of Theorem 1 holds.

**(f5) An operator that is far from weak-star continuous.** The quotient map H^∞ → H^∞/A(D) kills all polynomials, but the identity of zH^∞ factors through it: for w_n → 1 the operator b(g) = lim g∘κ_{w_n} − lim g(w_n) (limits along a free ultrafilter) vanishes on A(D). If w_n → 1 fast enough there are F_n ∈ H^∞ with Σ|F_n| ≤ 2 such that F_n∘κ_{w_n} → 1 and Σ_{m≠n}|F_m∘κ_{w_n}| → 0 locally uniformly, and then a(f) = ΣF_n·(f∘h_{w_n}) satisfies ba(f) = f on zH^∞. So the hypothesis cannot be tested on polynomials alone, and the proof does not do this: w\*-continuity is used only for the auxiliary operators obtained from (LR).

**(f6) Analogues that are false, and where the proof stops.**
* *Disc algebra A.* The operator Tg = (x_k), x_k = V_k(g∘κ_{w_k}−g(1)), 1−w_k = 2^{-k}, maps A into the c_0-sum of the A_{2k}. The Z_k factor uniformly through T (a(f) = f∘h_{w_k}, b(x) = x_k−x_k(0)), but the identity of A does not, because the dual of the c_0-sum is separable and that of A is not. The proof uses in Step 5 that bounded a.e. convergent series and w\*-limits stay in the space. This fails in A.
* *The l^∞-sum of the spaces l²_k, with l²_k in place of A_k.* The quotient map onto an ultraproduct of the l²_k (a Hilbert space) factors all l²_k uniformly, but not the identity. The proof uses in Step 1 that l_M^∞(A_K) factors through A_k for large k, that is (W). This fails for l²_k.

**(f7) Lemma 1.2 needs M large.** For M = 1, J the inclusion and R = V_K: |φ| ≤ 1−|ψ| ≤ η forces |τ(φ)| ≤ C²η, while γτ(1) ≈ γ. So the statement is false for small η, consistent with M_0(C,η) → ∞.

## 5. Second derivations

### 5.1 Lemma 1.1 without Pietsch's theorem, without extending S, with an explicit inner function

**Fact 0.** Let E ⊂ C(T) be finite-dimensional, S : E → H^∞, ‖S‖ ≤ C, x_1,…,x_n ∈ E. Then Σ‖Sx_i‖₂² ≤ C² sup_ζ Σ|x_i(ζ)|².
*Proof.* For (c_i) in the unit ball of l²_n, |Σc_iSx_i| ≤ C sup_ζ|Σc_ix_i(ζ)| ≤ C sup_ζ(Σ|x_i(ζ)|²)^{1/2} a.e. Take the supremum over a countable dense set of (c_i), square, integrate. ∎

*Set-up.* Let I_s, d, Φ, Q > 4k, α_s, n_s be as in the text, g_s = F_d1_{I_s} (0 ≤ g_s, Σg_s = 1), and for 1 ≤ j ≤ 2k
X^{(j)} = Σ_sα_s^jg_sz^{jn_s}, v^j = Σ_sα_s^j1_{I_s}z^{jn_s}.
X^{(j)} is an analytic polynomial without constant term, |X^{(j)}| ≤ 1, of degree ≤ D := 2k·max Φ + d, and ‖X^{(j)}−v^j‖₂ ≤ δ.

*The inner function.* Let p = X^{(1)}/z, and for m > D let
θ = z(p+z^m)/(1+p^♯), p^♯(z) = z^m·conj(p(1/conj z)).
p^♯ is a polynomial, p^♯(0) = 0 and |p^♯| ≤ 1 on T, so |p^♯(z)| ≤ |z| in D and θ is analytic in D. On T, |p+z^m| = |z^m conj p+1| = |1+p^♯|. So the rational function θ is unimodular on T off finitely many points, has no pole on T, and is a finite Blaschke product with θ(0) = 0. As m → ∞, p^♯ → 0 and z^m → 0 locally uniformly in D, so θ → X^{(1)} weakly in H² and ‖θ−X^{(1)}‖₂² → 1−‖X^{(1)}‖₂² ≤ 2δ. Fix m with ‖θ−v‖₂ ≤ 3√δ for all ω. Then ‖θ^l−v^l‖₂ ≤ 6k√δ.

*K before q.* Let K ≥ D with ‖F_Kθ^j−θ^j‖ ≤ δ for all ω and j ≤ 2k; as F_K commutes with rotations, this holds for all rotations of θ. Put Y^{(j)} = F_Kθ^j−X^{(j)} ∈ A_K, so ‖Y^{(j)}‖₂ ≤ δ_1 := 6k√δ+2δ. Let q > K. |Y^{(j)}|² is a trigonometric polynomial of degree < q, so its mean over ζ·(q-th roots of unity) equals ‖Y^{(j)}‖₂² exactly, for every ζ. Fact 0 for the family q^{-1/2}Y_β^{(j)} (Y_β(ζ) = Y(βζ), β^q = 1) gives E_β‖SY_β^{(j)}‖₂² ≤ C²δ_1². This replaces λ and (1.2). Hence
E|(SF_Kθ^j_β,θ^l_β) − (SX_β^{(j)},v^l_β)| ≤ Cδ_1 + 6kC√δ.

*Main term.* Let x_{s,n} ∈ A_K and w_{s,n} be the rotations by β of g_sz^n and 1_{I_s}z^n. Then (SX_β^{(j)},v^l_β) = Σ_{s,s'}α_s^jᾱ_{s'}^lb_{ss'}, b_{ss'} = (Sx_{s,jn_s},w_{s',ln_{s'}}). Bessel's inequality and Fact 0 (Σg_s² ≤ 1) give Σ_{s,s'}|b_{ss'}|² ≤ L^{-1}Σ_s‖Sx_{s,jn_s}‖₂² ≤ C²/L for every (n_s). The characters are different and nontrivial, so the terms with s ≠ s' or j ≠ l have second moment ≤ C²/L. For j = l and s = s' put d_s(n) = (Sx_{s,n},w_{s,n}) for n in the union U of the sets jΦ, j ≤ 2k, and let n(s) be a maximum point of |d_s| on U. Fact 0 for the functions x_{s,n(s)} gives
Σ_s max_U|d_s| ≤ L^{-1/2}Σ_s‖Sx_{s,n(s)}‖₂ ≤ C, Σ_s max_U|d_s|² ≤ C²/L.
So Σ_sd_s(jn_s) has variance ≤ C²/L and mean within δC of c_β := Σ_sE_{n∈Φ}d_s(n), which contains no j, and |c_β| ≤ C. Altogether
E_{ω,β}|(SF_Kθ^j_β,θ^l_β) − δ_{jl}c_β| ≤ C(δ_1+6k√δ+2L^{-1/2}+δ), E|(g,θ^l_β)| ≤ ‖g‖(6k√δ+L^{-1/2}).
These are (1.3) and (1.4). Part (c) is as in the text. ∎

The argument uses only linearity, Fact 0 and orthogonality, so nothing in Lemma 1.1 depends on hidden properties of S or λ.

### 5.2 Case 2 of Lemma 1.2 by a minimax theorem

Let ℱ = {R' ∈ ℒ_∗ : ‖R'‖ ≤ 2C} and M ≥ M_0(2C,η). Suppose the lemma fails for R, and let y^σ and 𝒯 be as in the text, so Re⟨R,t⟩ ≥ η on 𝒯. By Case 1, min_{t∈𝒯}Re⟨R',t⟩ ≤ η/2 for each R' ∈ ℱ. The form Re⟨R',t⟩ is affine in both variables and w\*-continuous in t on the convex w\*-compact set 𝒯, and ℱ is convex. By the minimax theorem (Ky Fan, Sion) there is one t_0 ∈ 𝒯 with Re⟨R',t_0⟩ ≤ η/2 for all R' ∈ ℱ. But t_0 is a finite sum Σh_i⊗f_i, and by (LR) with D_0 = span(h_i) there is R' ∈ ℱ with ⟨R',t_0⟩ = ⟨R,t_0⟩ ≥ η in real part. Contradiction. ∎

### 5.3 Step 3 with an ultrafilter, without the sets Σ_r^s and without square roots

Let 𝒱 be a free ultrafilter on ℕ and Av_r the average over i ≤ M_r. I construct r_s, i_s, φ_s, ψ_s with

(A_s) lim_{r→𝒱} Av_r|τ_i^r(Ψ_{s−1}(1−ψ_s))| ≤ C_1²η_s.

Step s. The set of r with Av_r|τ_i^r(Ψ_{t−1}(1−ψ_t))| ≤ 2C_1²η_t for all t < s is in 𝒱, hence infinite; take r_s > r_{s−1} in it. By Markov's inequality the set Σ of those i ≤ M_{r_s} with Σ_{t<s}|τ_i^{r_s}(Ψ_{t−1}(1−ψ_t))| ≤ 4C_1²Σ_tη_t has at least M_{r_s}/2 ≥ M_0(C_1,η_{r_s}) elements. Lemma 1.2 for (Ψ_{s−1}J_i^{r_s}, R_i^{r_s}), i ∈ Σ, gives σ ⊂ Σ and (φ_i,ψ_i), i ∈ σ. For all r and all i' ≤ M_r we have |σ|^{-1}Σ_{i∈σ}|τ_{i'}^r(Ψ_{s−1}(1−ψ_i))| ≤ C_1²η_s. Average over i' and take the limit along 𝒱 (a finite sum over i ∈ σ): some i_s ∈ σ satisfies (A_s). As i_s ∈ Σ, |τ_{(s)}(Ψ_{s−1})−τ_{(s)}(1)| ≤ 4C_1²Σ_tη_t ≤ (4/3)C_1²ε_0, and so |τ_{(s)}(Ψ_{s−1}φ_s)| ≥ γ(1−2ε_0−(4/3)C_1²ε_0)−η_s ≥ γ/2 for small ε_0. This is (1.7). ∎

So the selection in the text, in particular "one i_s for infinitely many r", is confirmed by a different bookkeeping.

## 6. Numerical experiments (floating point; evidence only, no part of the verdict rests on them)

The programs are in `checks/audit-a`.

* **A** (`expA_finite_model.py`). Finite model of (1.3), (1.4) with ζ in a cyclic group, complete enumeration over α, n and β, three parameter sets, several choices of λ (including point masses) and of S̃, 27 configurations. The inequalities for the off-diagonal second moment, the variance, the mean and |c_β| hold in all of them. With Q = 4k characters coincide (second moment 4 instead of 2); with Q = 4k+1 they do not.
* **B** (`expB_end_to_end.py`). Lemma 1.1 with k = 2, the inner functions of 5.1 and L = 8, 16, 32, 64 (grids up to 2^23 points). c = 1.000 for the identity; 0.50 for the projection onto even functions (its range is ≅ H^∞); 0.472 = h(0) for multiplication by a function h; 0.0019, 0.0007, 0.0004, 0.0001 for an interpolation projection of l^∞-type. The mean deviations in (1.3) are at most 0.06 in all runs and at most 0.016 for the largest L. ‖bg‖/‖g‖ ≤ 1.000 on the samples (the bound is 4).
* **C** (`expC_lemma5_B.py`). The functions of Bourgain's Lemma 5 for n = 8, 32, 128, 512 arcs: the maximum of (1/n)Σ|1−ψ_i| is 0.64, 0.30, 0.12, 0.04; similar values for random sets. For sets with many scales at one point these simple functions fail (the maximum stays above 1 for n ≤ 8 with 15 scales). So (B) for every system really needs Bourgain's Lemmas 6–10, and the text is right to quote Lemma 10.

## 7. Not checked

Sections 2–8 (Theorems 2–6, examples, novelty statements), except as said above. Bourgain's Israel J. Math. paper. No formal (machine) verification was made.
