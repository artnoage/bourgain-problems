*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The objects are the audited versions of `NOTE-ALL-NORM-ONE-PROJECTIONS.md`, Sections 6 to 8 (Theorems 19 and 20), and of `NOTE-MODEL-SPACES.md`. Its findings 1 to 4 are carried out in the published versions. The second proofs in Section 5 are not printed there; the notes refer to some of them. sha256 of the original report: 9a199ee24a389dda122d50b63e8a97d752f63950342fb1a8409445856809e17e.*

# Audit 3: third note [III], Sections 6, 7, 8 (Theorems 19, 20), and its first supplement (Propositions C, D, E)

Auditor 3 of 5, an AI agent.

**Object.**
* The audited version of `NOTE-ALL-NORM-ONE-PROJECTIONS.md` = [III], sha256 9cbe75b3…: introduction and Section 0 (for Theorems 19, 20), Sections 6, 7, 8, Section 9 item 5, Section 10 for these parts.
* The audited version of `NOTE-MODEL-SPACES.md`, sha256 7e00aba3…: complete.
* From [I] I checked the formulas (4.1) and (4.2), which are used here; both are correct and correctly quoted.

Line numbers refer to these two versions. Notation as in the text: E = θ̄K_θ^∞, X_θ = K_{zθ}^∞, M = sup_zΣ_λ(1−ρ(z,λ)²), CN, condition (L).

**Method.** Four complete readings, every formula recomputed by hand; second derivations (Section 5); numerical tests (Section 6); the sources read at the cited places (Section 7). I did not look at the reports of other auditors.

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.** I found no gap. All theorems and propositions are true as stated and their proofs are complete. The only thing that is wrong as written is that two infinite products lack unimodular normalising constants (finding 1). It affects no conclusion.

| Statement | Verdict |
|---|---|
| [III], Section 6: "K_θ^∞ complemented ⇒ θ is CN", normalisation, trivial parts | VALID |
| [III], Lemma 7.1 | VALID |
| [III], Lemma 7.2 | VALID |
| [III], Lemma 7.3 | VALID |
| [III], Lemma 7.4 | VALID |
| [III], Theorem 19, with its consequence for w\*-closed S\*-invariant X | VALID |
| [III], Theorem 20 | VALID WITH MINOR FIXES (only the example, finding 1) |
| [III], introduction and Section 0 on Theorems 19, 20; Section 9 item 5; Section 10 for these parts | VALID |
| Supplement, Lemma S1.1 | VALID |
| Supplement, Proposition C and the Remark after it | VALID |
| Supplement, Proposition D, (S2.1)–(S2.10) | VALID WITH MINOR FIXES (finding 1) |
| Supplement, Lemma S3.1 | VALID |
| Supplement, Proposition E and its consequence on inherited conditions | VALID |
| Supplement, Sections S4, S5 | VALID |

## 2. Findings

**Finding 1 (trivial, but wrong as written): unimodular constants in infinite products.**  
*Places.* [III], line 647: "Then θ = Π_jB_{N_j}∘h_{w_j} has M(θ) ≤ C_0+1, so it converges". Supplement, line 159: "θ = Π_jθ_j∘h_{w_j} … and the product θ converges".  
*What is wrong.* M(θ) < ∞ gives the Blaschke condition for the zeros. It does not give convergence of the product of these particular functions. For N odd and real w → 1, B_N∘h_w(0) = B_N(−w) → −1; so the literal product can diverge.  
*Seriousness.* Trivial. A unimodular factor changes neither K_θ^∞ nor CN nor (L).  
*Corrected text, line 647:* "Let θ be the Blaschke product whose zeros are the zeros of all B_{N_j}∘h_{w_j}, with multiplicities (so θ = Π_jε_jB_{N_j}∘h_{w_j} with suitable unimodular constants ε_j). Then Σ_λ(1−ρ(z,λ)²) ≤ C_0+1 for all z ∈ D; for z = 0 this is the Blaschke condition. So θ exists, M(θ) ≤ C_0+1, and θ is CN."  
*Corrected text, supplement, line 159:* "In particular Σ_{λ∈Λ}(1−ρ(z,λ)²) ≤ C_1+1 (z ∈ D); for z = 0 this is the Blaschke condition. Let θ be the Blaschke product with the zeros Λ, i.e. θ = Π_jε_jθ_j∘h_{w_j} with suitable unimodular constants ε_j."  
In S3 nothing has to be changed: there θ is defined by its zeros, and with the choice w_j ∈ (0,1) made there the literal products converge, since the factors tend to 1 fast enough at every point of D.

**Finding 2 (cosmetic): dependence on M.** [III], lines 631–633. The constant "C depending only on M" is applied to θ_w, and only M(θ_w) ≤ 1+M(θ) is known. Add: "C = C(M) is taken nondecreasing in M." All constants of Section 7 allow this. The same is used for θ̃_N in the supplement, line 67.

**Finding 3 (cosmetic): a missing reason.** [III], line 83: "The case 'K_θ^∞ complemented and ≅ H^∞' does not occur." It is proved, but the text does not say how. Add: "by (i) ⇒ (iii): H^∞ is not ≅ l^∞, because l^∞ is injective and H^∞ is not complemented in L^∞(T) (Rudin)."

**Finding 4 (optional): credits.**
* For θ = exp(−a(1+z)/(1−z)) it is X_θ, not K_θ^∞, that is an isometric copy of a Bernstein space (after the conformal map to the half-plane and multiplication by an exponential); K_θ^∞ is a hyperplane in it. Shumyatskiy's two results pass to K_θ^∞ because of this. Half a sentence would help the reader.
* The averaging over rotations in Section 6 is Rudin's method. Shumyatskiy uses it, with an invariant mean over ℝ, in his Section 7.2 for Bernstein spaces B_σ ⊂ B_ρ. This could be mentioned.

## 3. The main points

**(a) Section 6.**
* *Averaging.* The operators T_j act on H^∞, but the average over rotations is formed only for polynomials g, where t ↦ T_jρ_tg is a trigonometric polynomial. So the w\*-integral makes sense without any continuity assumption on P. R_jz^m = a_mz^{m−N}, with a_m = 0 for m > N because T_jz^m ∈ conj(H^∞), and |a_m−1| ≤ (1+2‖P‖)δ_j for m ≤ N. For fixed N let j → ∞: ‖S_Ng‖ ≤ ‖P‖‖g‖ for all polynomials g and all N. This contradicts Landau's theorem.
* *Passage to a w\*-continuous projection.* There is none, and none is claimed. P may be arbitrary.
* *Singular inner factors, high multiplicities.* Both are contained in [I, (4.2)]: if θ is not CN, there are w_j with θ∘κ_{w_j} → 0 locally uniformly. I re-derived it. Otherwise there are r < 1 and δ > 0 such that every pseudohyperbolic disc of radius r contains a point with |θ| ≥ δ. As ½Σ_λ(1−ρ(z,λ)²)+∫P_z ds ≤ −log|θ(z)| (s the singular measure), both terms are then bounded on D. A bounded Poisson integral of a singular measure is 0, so s = 0; and the zeros, counted with multiplicities, satisfy the Carleson condition, so θ is CN.

**(b) Sections 7 and 8.**
* *Blocks.* Δ_lf contains the frequencies n with 2^{l−1} < |n| < 2^{l+1}. The key is |Δ_lv(ξ)| ≤ C‖h‖d_l(ξ) for v = P_−(θ̄h), together with Lemma 7.3. All constants depend only on M. In Lemma 7.1 the constant does not depend on the number of factors.
* *(iii) ⇒ (ii)* is correct: finite-dimensional spaces and l^∞ are injective, and injectivity is invariant under isomorphisms. *(ii) ⇒ (i)* is restriction. *(i) ⇒ (iii)* is (8.1)–(8.4): E is complemented in L^∞(T)⊕H^∞/θH^∞ ≅ l^∞, and then Lindenstrauss.
* *"≅ H^∞ does not occur"* is proved, see finding 3.
* *Aleksandrov's theorem* is quoted with the right hypotheses: X w\*-closed, S\*X ⊂ X. I also checked it by a proof of my own (5.5).
* *Where X must be w\*-closed.* Only in the last sentence of Theorem 19, through Aleksandrov's theorem. K_θ^∞ and E are w\*-closed automatically, and this is used in the duality of Lemma 7.3 and in the w\*-limits. For X merely norm closed the last sentence is not claimed. The example of Section 9 item 5 (the hyperplane χ_1 = χ_2) is correct: it is S\*-invariant because χ_i(z) = 1, it contains the disc algebra and so is w\*-dense, and it is ≅ H^∞. It is complemented, being a closed hyperplane, but it is not H^∞. So the hypothesis "w\*-closed" cannot be dropped in the last sentence of Theorem 19.

**(c) Theorem 20.**
* *The logarithm* is the number of l ≥ 0 with 2^{−l} ≥ 1−|λ|. ∫\_T𝒟U dm = 0 is correct because 𝒟U ∈ conj(H_0^∞).
* *Uniformity in w:* the norm of the projection is invariant under h_w, and M(θ_w) ≤ 1+M(θ). So the supremum in (L) is ≤ C(M(θ))·(1+‖P‖). (See finding 2.)
* *B_N:* M(B_N) is bounded, the sum in (L) is ≥ c·log N, and the choice of w_j with disjoint sets {σ_j ≥ 2^{−j}} is correct. Only the normalisation of the product is missing (finding 1).

**(d) Proposition C.**
* The order of choice is A → φ → r_0 → n_0 (from M, φ) → ε (from φ, n_0) → ω_N. No circularity; all bounds are uniform in N.
* The projection R is bounded by (S1.2), it has range K_θ^∞, and its kernel is H^∞∩ϑH². The limit N → ∞ needs a majorant in L²(T); |ω_N|^{−1} ≤ C(1+Σ_q|ζ−ξ_q|^{−2/5}) gives it, since 4/5 < 1.
* ω is bounded and zero-free in |z| > 1, because the zeros λ̃ and the poles λ lie in D.
* The union with multiplicities is treated correctly. I tested the mixed terms (zeros of Λ_1 close to the vertex of a Stolz angle) separately: they are the case |u−ξ_p| < t/4, and the exponent 2/5 < 1 makes the Carleson sum converge.

**(e) Proposition D.** I recomputed every estimate of Steps 1 to 4.
* (S2.1): the group of the G_J, the form of Q on (h_J,0) and (0,δ_J), and ‖Q‖ ≥ kκ/(1+kκ²) are correct. With k = ⌈κ^{−3/2}⌉ this is ≥ κ^{−1/2}/2.
* (i), (ii), (iii) of Step 2 hold with constants independent of κ, because kκ² ≤ 1 and kκ/R = κ/16.
* (S2.5): the exponent 1/3 needs R ≥ 8, and R = 16k ≥ 128.
* Step 4: the order C_1 → δ_0 → C_2 → η_j → w_j is not circular; η_j depends on θ_j only. (S2.9), (S2.10) and ‖T_j‖ ≤ 4 are correct.

**(f) Proposition E.**
* (S3.1) holds for δ = 1 and for δ = −1; this is the point of the added zeros λ'\_J. (S3.2)–(S3.11), the simplicity of the zeros and the convergence of ω_N are correct.
* *Consistent with Proposition C:* the condition of Proposition C passes to subsets of Λ, so θ cannot satisfy it; and indeed the proof uses another ω. *Consistent with Theorem 19:* K_{θ_0}^∞ is then an uncomplemented subspace of K_θ^∞ ≅ l^∞, which is possible. *Consistent with Theorem 20:* θ satisfies (L); I checked this directly.
* 5.6 below proves K_θ^∞ ≅ l^∞ without ω and without Lemma S1.1.

**(g) Credits.** The places are correct (Section 7). My search for earlier results on arbitrary projections onto K_θ^∞ found none. It was short and proves nothing.

**General points.** I found no constant that is used before it is chosen and no unstated genericity or smallness. Apart from the two sentences of finding 1 no sentence claims more than is proved (finding 3 is a missing reason, not a false claim).

## 4. What was recomputed, line by line

* **Section 6.** X_θ = H^∞∩θ·conj(H^∞); f∘κ_w; ‖P_j‖ = ‖P‖; ‖q_j‖ ≤ 1+δ_j; f_m ∈ X_{θ_j}; ‖q_jz^m−f_m‖ ≤ 2δ_j; the error (1+2‖P‖)δ_j; the Fourier coefficients of R_jz^m.
* **(7.1)–(7.8).** ν{|λ−ξ| ≤ r} ≤ (9/2)Mr; the converse with 4M/3 and −log t ≤ 4(1−t); (7.3) with 3/16; frequencies of Φ_l in (2·2^l, 4·2^l); changes of slope 2, −3, 1 (times 2^{−l}) of β_l; (7.8).
* **Lemma 7.1.** Green's formula with the cut-off χ; |∂χ/∂z̄| ≤ Σ4/(1−|z|²); |θ_n|^{−2} ≤ e^{16M} on the support; the two limits r → 1, n → ∞ in this order.
* **Lemma 7.2.** Re q > 0; W ≥ 1/2 where |q| ≥ s; W(0) ≤ ‖g‖\_1/s; Carleson embedding for the bounded harmonic function W.
* **Lemma 7.3.** Step 1: error ≤ C_0G_l. Step 2: |I_1−γ_i/(ξ−λ)| ≤ 8·2^iG_i, |I_3| ≤ 2·2^iG_i, ‖g_i‖\_1 ≤ 4G_i. Step 3: 2k pairs with |i−l| = k, so the sum is ≤ 4.
* **Lemma 7.4.** Frequencies n−m < 0; the split at l_0; v̂(−n) = ∫θ̄hζ^n dm; (7.6) with |ξ−λ| ≤ 3|ξ−z|.
* **Section 8.** J² = id, JE = E, P^♯ linear on conj(H_0^∞); one null set for all polynomials of degree ≤ R in (8.2), (8.3); linearity of Ψ and Ξ; (8.4); b∘a = id on E.
* **Theorem 20.** 0 ≤ d°\_l ≤ C_0d_l; ∫d°\_l dm = Σ_{1−|λ|≤2^{−l}}(1−|λ|); (8.5) ⇒ (L).
* **S1.** The estimate 1−ρ² ≤ 8(1−|λ|)/|η−λ|; (S1.3)–(S1.7); 1−ρ(z,λ)² ≥ (1−ρ(z,λ̃)²)/3; both cases for μ ∈ Λ_1; both sums for μ = λ̃; the Remark.
* **S2.** (S2.1)–(S2.10), the counting of nodes, the residue formula, the mean value of F over the leaves below J\*, the measure 32V of the exceptional set.
* **S3.** (S3.1)–(S3.11), γ∘h_w+8 = c(γ+8), the distances ≥ 3 for the points u_i, the principal parts in the two variables, the integral of g_0².
* **S4.** The two examples (1−4^{−j})e^{i2^{−j}} and 1−2^{−j} are correct.

*Attempts to break the statements.* Zeros of unbounded multiplicity and singular inner functions (not CN, not complemented, consistent); B_N (the projection norms do grow like log N, Section 6); zeros 1−2^{−j} (natural projection unbounded, corrected projection bounded); Frostman and Stolz zeros at the same point; the tree of S2 without and with the points λ'\_J. No contradiction was found.

## 5. Second derivations

**5.1. "θ is CN" (the step of Section 6 which I consider most critical).** Let θ_j → 0 locally uniformly, P_j as in Section 6. For trigonometric polynomials g let T_jg = θ̄_jP_j(P_+(θ_jg)) ∈ conj(H^∞). The finitely many coefficients of P_−(θ_jg) are linear combinations of Taylor coefficients of θ_j with bounded index, so ‖P_−(θ_jg)‖\_∞ → 0 and ‖T_jg‖ ≤ ‖P‖(‖g‖+o(1)). If g has only frequencies ≤ 0, then θ̄_jP_+(θ_jg) = g−θ̄_jP_−(θ_jg) ∈ conj(H^∞), so P_+(θ_jg) ∈ X_{θ_j} and T_jg → g in norm. Let T be the w\*-limit of T_j along an ultrafilter: ‖T‖ ≤ ‖P‖, T has values in conj(H^∞), and Tg = g if g has only frequencies ≤ 0. Averaging over rotations gives z^m ↦ z^m (m ≤ 0), z^m ↦ 0 (m > 0). This map is not bounded in the sup-norm on trigonometric polynomials. Contradiction. ∎ (No Landau theorem and no auxiliary functions q_j.)

**5.2. Lemma 7.3 by explicit elements of E, and Theorem 20.** Let τ = |ζ−ξ|, |c_l| ≤ d_l(ξ), p = Σ_{l≤L}c_lΦ_l(ξ̄ζ). By (7.4), (7.8) p(ζ) = Σ_{l≤L, 2^lτ≤1}c_l+O(C).
* By (7.8) write c_l = Σ_{i≥−1}c_{l,i}, |c_{l,i}| ≤ 4·2^{−|i−l|}2^iν_i, and σ_i = Σ_{l≤L}c_{l,i}. Then |σ_i| ≤ 12·2^iν_i, |σ_i| ≤ 8·2^{L−i}2^iν_i for i > L, and p(ζ) = Σ_{2^iτ≤1}σ_i+O(C); the last error is ≤ 80M.
* Let ν_i > 0. Choose a finite S'\_i ⊂ S_i with ν(S'\_i) ≥ ν_i/9 such that the numbers arg(ξ−λ), λ ∈ S'\_i, lie in an interval of length π/4. Let A be the constant of Lemma 7.2. For every g with ‖g‖\_1 ≤ 1 the function h_g = 1_{|𝒞g| ≤ 2A/ν(S'\_i)} on S'\_i satisfies Σh_g(λ)(1−|λ|) ≥ ½ν(S'\_i) and |Σh_g(λ)(1−|λ|)𝒞g(λ)| ≤ 2A. By the minimax theorem there is one h : S'\_i → [0,1] with Σh(λ)(1−|λ|) ≥ ½ν(S'\_i) such that E_i(ζ) = Σh(λ)(1−|λ|)/(ζ−λ) ∈ E has ‖E_i‖\_∞ ≤ 2A.
* |E_i(ξ)| ≥ c2^iν_i. Put e_i = E_i/E_i(ξ). Then ‖e_i‖ ≤ C/(2^iν_i), |e_i−1| ≤ C2^iτ for τ ≤ 2^{−i−2}, and |e_i| ≤ C/(2^iτ) for τ > 2^{−i+1}.
* So e = Σσ_ie_i converges in norm, e ∈ E, and ‖p−e‖\_∞ ≤ C(M). This is Lemma 7.3 without duality in E.

Theorem 20: with U(ξ,ζ) = Σd°\_l(ξ)Φ_l(ξ̄ζ) = Σu_m(ξ)ζ^m one has (P̃U(ξ,·))(ξ) = U(ξ,ξ)+O(C(1+‖P‖)) for a.e. ξ, as in (8.3), and ∫(P̃U(ξ,·))(ξ)dm(ξ) = Σ_m∫u_m·P̃z^m dm = 0. Hence Σ_l∫d°\_l dm ≤ C(1+‖P‖). ∎

*Check by hand for θ = zB_N, ξ = 1, N = 2^L, c_l = d°\_l(1).* Here E = {Q/(1−w/2)}, w = ζ̄^N, Q with frequencies −1, …, −(N+1). Let L_N = Σ_{n\<N}(1−n/N)ζ^n/n = R+iI; |I| ≤ π/2, since I is a Fejér mean of (π−t)/2. With b = N(1−r)/log 2 → 1 the function e = b(conj(L_N)−½wL_N)/(1−w/2) is in E and equals bR−ibI(1+w/2)/(1−w/2). So |e−bR| ≤ 3πb/2, while U(1,·) = bR+O(1). Thus the distance to E stays bounded although U(1,1) grows like log N.

**5.3. (i) ⇒ (ii) without Lindenstrauss and Pełczyński.** H^∞/θH^∞ is injective, so e ↦ θe+θH^∞ extends from E to a bounded operator 𝔢 on L^∞(T), and f ↦ P^♯(Ψf+Ξ𝔢f) is a projection of L^∞(T) onto E, with norm ≤ C(1+‖P‖)².

**5.4. The logarithm for B_N, independently of Section 7.** K_{B_N}^∞ consists of the functions p/(1−½z^N), deg p < N. If P is a projection of H^∞ onto it, then Qf = (1−½z^N)P(f/(1−½z^N)) is a projection of H^∞ onto the polynomials of degree < N, ‖Q‖ ≤ 3‖P‖. Averaging over rotations gives the Taylor partial sum, so ‖P‖ ≥ G_{N−1}/3, with the Landau constants G_n \~ (1/π)log n.

**5.5. Aleksandrov's theorem for H^∞, short proof.** Let {0} ≠ X ≠ H^∞ be w\*-closed, S\*X ⊂ X, and let 𝒩 ⊂ L¹(T) be its pre-annihilator; H_0^1 ⊊ 𝒩.
* For f ∈ X, g ∈ 𝒩, ∫(S\*^nf)g dm = 0 (n ≥ 0) gives P_+(fg) = f·g_+, g_+ = Σ_{j≥1}ĝ(j)z^j; so f·g_− = P_−(fg) a.e., g_− = g−g_+.
* If g ∉ H_0^1, let conj(g_−) = IO (inner, outer). Then I·f̄ = conj(P_−(fg))/O is in the Smirnov class, bounded, and 0 at 0. So f ∈ K_I^∞. Hence the closure of X in H² is some K_θ with θ | I for all these g, and X ⊂ K_θ^∞.
* Conversely let f ∈ K_θ^∞, g ∈ 𝒩∖H_0^1. Then conj(f·g_−) = (θf̄)(I/θ)O ∈ H_0^p, p < 1. So f·g_+−P_+(fg) = P_−(fg)−f·g_− is in H^p∩conj(H_0^p), with distribution function o(1/A) (Kolmogorov).
* Such a function is 0: if G ∈ H^p is real on T with m(|G| > A) = o(1/A), then log|1−iG(z)/A| ≤ ½∫P_z log(1+G²/A²)dm = o(1/A), hence Im G ≤ 0; the same for −G, so G is constant. If F = conj(H) on T with F ∈ H^p, H ∈ H_0^p, apply this to F+H and i(F−H).
* The value at 0 gives ∫fg dm = 0. So f ∈ 𝒩^⊥ = X. ∎

**5.6. Proposition E without ω and without Lemma S1.1.** Let e = a_0+Σ_J(b_Je_J+b'\_Je'\_J), e'\_J = κℓ_{|J|}/(x−λ'\_J). Put c_{J,δ} = b_J/δ+b'\_J/(δ−2), δ = ±1 (an invertible 2×2 system for each J), and G(K) = a_0+κΣ_{i<|K|}c_{K|i,K_{i+1}} for all words K of length ≤ k.
* By (S3.6), (S3.7), Case 1, |e(x)−G(J\*(x))| ≤ C_0max(‖b‖,‖b'‖) for all real x, and every word K is J\*(x_K). As in (S3.3), max(‖b‖,‖b'‖) ≤ C_0‖e‖.
* So the space E⁺ of B⁺\_κ is, uniformly in κ, isomorphic to the space Y_κ of *all* functions G on the words, with the norm max(sup|G|, κ^{−1}sup|G(Kδ)−G(K)|).
* Y_κ is uniformly complemented in l^∞(words)⊕l^∞(edges): map (A,c) to G' with G'(∅) = A(∅), G'(Kδ) = (1−κ)G'(K)+κA(K)+κc_{K,δ}. The norm is ≤ 4.
* Gluing (c_{j+1} ≥ 4c_j): E⁺\_θ is isomorphic to {(e_j) ∈ (ΣE⁺\_{B⁺\_{κ_j}})\_∞ : e_j(∞) does not depend on j}, which is complemented in the whole sum. So E⁺\_θ is isomorphic to a complemented subspace of l^∞, hence ≅ l^∞ (Lindenstrauss), and K_θ^∞ is complemented.

With the zeros λ_J alone one has c_{J,−} = −c_{J,+}: the functions G are martingales, and this is the space Z(κ,k) of (S2.1), which is not uniformly complemented. So Propositions D and E explain each other.

**5.7. Two consistency checks.** (1) The uniform Frostman condition is invariant under h_w up to a factor (constant ≤ 6F_0), and integrating it over T gives (L). So Proposition C (a) agrees with Theorem 20. (2) For zeros i2^{−j} in the half-plane, a_0+Σa_j/(2^jx−i) = a_0+iΣ_{j\<n}a_j+O(sup|a_j|) for 2^{−n} < |x| ≤ 2^{1−n}; so the space is ≅ l^∞ through partial sums, as Proposition C (b) says.

## 6. Numerical tests (evidence, not proof; scripts in `checks/third-note-3/`)

**Lemma 7.3 and (L) for θ = zB_N, ξ = 1, c_l = d°\_l(1).** The computed values of M(θ) lie between 2.0 and 2.4 (N ≤ 64).

| N | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|
| U(1,1) = Σd°\_l(1) | 3.66 | 4.39 | 5.11 | 5.83 | 6.53 | 7.23 |
| distance of U(1,·) from E | 2.52 | 2.75 | 2.92 | 3.07 | 3.22 | 3.36 |
| error of the explicit e of 5.2 | 4.43 | 5.15 | 5.55 | 6.21 | 6.38 | 6.46 |

The second row still increases at N = 256 (slow convergence, as for finite Hilbert matrices). So this row alone does not show boundedness. The calculation in 5.2 does, and the computed error of the explicit element e levels off: 6.56, 6.60, 6.63, 6.63, 6.63 for N = 2^10, 2^12, 2^14, 2^16, 2^18, while U(1,1) reaches 14.17.

**Norms of projections onto K_θ^∞, θ = zB_N** (convex optimisation on a discretised circle).

| N | 1 | 2 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|
| minimal norm, from H^∞ | 1.250 | 1.353 | 1.476 | 1.597 | 1.719 | 1.834 |
| minimal norm, from C(T) | 1.270 | 1.367 | 1.493 | 1.617 | 1.744 | 1.862 |
| natural projection, on H^∞ | 1.51 | 1.72 | 1.94 | 2.16 | 2.38 | 2.59 |

The minimal norm grows by about 0.12 per doubling of N, i.e. like log N, as Theorem 20 predicts. For N = 1 the exact values are 5/4 and 4/π.

**(8.3) with Lemma 7.4 (d), end to end.** θ = zΠ_{j≤n}b_{1−2^{−j}}, P the projection of Proposition C with ε = 1/4, h extremal for the natural projection, n = 5, 10, 20, 40, 80: sup|V_Lv| = 138, 661, 2006, 4732, 10185 (linear growth), sup|V_Lv−𝒟U_L^v| = 94, 331, 567, 613, 614 (saturates).

**Proposition C.** The numbers are sup_ζ of the sum of the absolute values of the residue terms, an upper bound for the norm of the projection. Same zeros and same n: natural projection 138, 661, 2006, 4732, 10185; with ω, ε = 1/4: 87, 347, 662, 749, 753. A Frostman sequence and a Stolz sequence at the same point, n = 40 and 80: natural projection 1.43·10^5 and 2.90·10^5; with ω, ε = 1/10: 2.437·10^4 for both.

**Proposition D.** After the averaging in (S2.1) Q depends only on numbers x_0, …, x_{k−1}, and ‖Q‖ ≥ max(1+kκ(1−x̄), 1+x̄(1−κ)/κ), x̄ the mean, with equality if all x_n are equal and in [0,1]. So the exact minimum is 1+kκ(1−κ)/(1−κ+kκ²). A linear programme over all projections of W, without averaging, gives exactly this value (k ≤ 4; κ = 1/2, 1/4, 1/10). For k = ⌈κ^{−3/2}⌉ and κ = 1/4, 1/9, 1/16, 1/25 the minimum is 2.20, 3.18, 4.16, 5.14 (lower bounds of the text: 1.33, 2.25, 3.20, 4.17). Step 2 with κ = 1/4, k = 8, 255 zeros, 60 digits: |e(x_ϖ)−F(ϖ)| ≤ 0.48 (bound 3). Sampled supremum in (S2.5): 1.06, 1.00, 0.99 for κ = 1/4, 1/16, 1/64.

**Proposition E.** log|ω_κ|+εκn(x) ∈ [−0.04, 0.04] and log(y_μ|ϑ'\_κ(μ̃)|)+εκ|J| ∈ [−0.76, −0.69] for κ between 1/4 and 1/64. The operator (b,b') ↦ (e(x_K)−G(K))\_K of 5.6 has norm 1.99, 1.23, 1.09 for κ = 1/4, 1/9, 1/16 (k = 8).

## 7. Literature

Read at the cited place, statement and place correct:
* S. V. Hruščev and S. A. Vinogradov, Ark. Mat. 19 (1981), Lemma 1.1 (p. 24), Theorem 1 (p. 25), Theorem 5.4 (p. 40).
* K. M. Dyakonov, arXiv:1709.09762v3 (8 March 2018), (1.11), (1.12) (p. 3), Theorem 1.1 (p. 4).
* P. Gorkin and B. D. Wick, arXiv:2009.01957v1 (3 September 2020), Proposition 4.1 (p. 8).
* A. Limani and B. Malman, arXiv:2106.09828v1 (17 June 2021), Proposition 2.3 (p. 10): "Every weak-star closed backward shift invariant subspace of H^∞ is of the form K_ϑ^∞, for some inner function ϑ".
* B. M. Shumyatskiy, Mat. Fiz. Anal. Geom. 6 (1999), Section 7.2, Corollary 7.1 (p. 380), Section 9.1 (p. 382).

Only partly checked:
* A. B. Aleksandrov, LOMI 113 (1981), Theorem 4 (p. 17): I had only a very poor OCR text; it is consistent with the quotation. The statement itself is confirmed by Limani–Malman and by 5.5.
* S. A. Vinogradov, POMI 222 (1995), Theorem 2.12 (p. 62): place and subject are right, but the formula is not readable in my copy. The attribution is plausible: (L) is exactly the condition under which the estimate |B'| ≤ Σ(1−|λ|²)/|1−λ̄z|² makes |B'|dA a Carleson measure.

*Search for arbitrary projections onto K_θ^∞* (about 13 queries). Found: the natural projection (Hruščev–Vinogradov); Bernstein spaces (Shumyatskiy); complemented spaces θH^∞, θH^p (Casazza, Pengra and Sundberg, Israel J. Math. 37 (1980), not read); K-closedness for K_θ^p (Kislyakov and Zlotnikov 2018). Nothing contradicts the text's "we found no results".

## 8. Limits of this audit

* Not checked: the other sections of [III], the other three supplements, [II].
* Taken as known: the theorems of Carleson, Kolmogorov, Landau, Lindenstrauss, Pełczyński and Rudin, and Beurling's theorem.
* Not seen in a readable form: the originals of Aleksandrov (1981) and Vinogradov (1995); not read: Casazza–Pengra–Sundberg (1980).
* I am an AI agent; this is not a check by a human.
