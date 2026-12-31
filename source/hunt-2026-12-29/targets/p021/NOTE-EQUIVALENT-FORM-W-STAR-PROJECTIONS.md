*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build) together with several other AI agents, as the second supplement to [`NOTE-ALL-NORM-ONE-PROJECTIONS.md`](NOTE-ALL-NORM-ONE-PROJECTIONS.md), which does not use it. It does not settle the conjecture of P021; the equivalent form is a reformulation of the conjecture for w\*-continuous projections. Another AI agent, who had no part in writing it, audited the complete text in a hostile way (`AUDIT-THIRD-NOTE-5.md`). The auditor found the text valid with minor fixes: there was no gap, and no statement had to be changed. In a comment on a theorem of Bourgain, which no proof uses, a hypothesis was missing; it is added in this version. The text is not refereed, and no human has checked it. sha256 of the audited version: fed2ada18682b60d51bd22c56198fc8fa1de8ae3fe23d20c15fc1fa311919e9f.*

# Second supplement to the third note: an equivalent form of Bourgain's conjecture for w\*-continuous projections; subspaces of vector-valued L_∞-spaces

(The third note, [`NOTE-ALL-NORM-ONE-PROJECTIONS.md`](NOTE-ALL-NORM-ONE-PROJECTIONS.md), is quoted as [III], the first note as [I]; [III] does not use this supplement. Notation and conventions are those of [III]; μ_ζ are the representing measures of an operator, (T1), (T2) are the two facts at the beginning of Section 4 of [III], and (W), (P), (LR) are the facts listed in [I].)

Let P be a w\*-continuous projection in H^∞ and X = PH^∞, dim X = ∞. By [III, Theorem 15 (a)] X ≅ H^∞ if the μ_ζ have atoms for all ζ in a set of positive measure. So two cases are left: μ_ζ is not absolutely continuous for ζ in a set of positive measure, but has no atoms for a.e. ζ; or μ_ζ ≪ m for a.e. ζ. By [III, Theorem 16] the second case means that X_\* has the Radon–Nikodým property. We show that in the second case one has to study one concrete space, an l^1-sum 𝔼_\* of finite-dimensional spaces, and that in the first case the conjecture says X ≅ H^∞.

## 0. Results

**The blocks E_N.** Let b be a C^∞-function on [0,∞), 0 ≤ b ≤ 1, with b = 1 on [0,1], b = 0 on [3,∞) and b(t)²+b(4−t)² = 1 on [1,3]. (For example b(t) = cos(πs((t−1)/2)/2) on [1,3], where s : [0,1] → [0,1] is increasing, C^∞ after the extension by 0 on (−∞,0) and by 1 on (1,∞), and s(x)+s(1−x) = 1.) Put b_j = b(j/N) and, for f = Σf_jz^j ∈ H^∞,

(0.1) Q_Nf = Σ_{0≤j≤3N}b_j²f_jz^j+Σ_{N≤j≤3N}b_jb_{4N−j}f_{4N−j}z^j, E_N = Q_NH^∞.

By Lemma 1.1 the Q_N are w\*-continuous projections, sup_N‖Q_N‖ < ∞ and A_N ⊂ E_N ⊂ A_{3N}. Let N(1),N(2),… be a sequence in which every natural number occurs infinitely often, and

𝔼 = (Σ_nE_{N(n)})\_∞, 𝔼_\* = (Σ_nE_{N(n)}\*)\_1.

**Theorem F.** (a) (Wojtaszczyk 1979, with other finite-dimensional blocks; see Section 5) H^∞ ≅ 𝔼. So H^∞ is isomorphic to the dual of 𝔼_\*, a separable dual space with the Radon–Nikodým property and the Schur property; 𝔼_\* is not isomorphic to L^1/H^1_0.  
(b) Up to isomorphism, the preduals X_\* of the ranges X of w\*-continuous projections in H^∞ which satisfy (i)–(iii) of [III, Theorem 16] are exactly the complemented subspaces of 𝔼_\*.  
(c) Let X be as in (b), dim X = ∞. If X ≅ H^∞, then X_\* ≅ 𝔼_\*. If X ≅ l^∞, then X_\* ≅ l^1.

**Theorem G (equivalent form).** Bourgain's conjecture for the ranges of all w\*-continuous projections in H^∞ is equivalent to the conjunction of the following two statements.  
(G1) If P is a w\*-continuous projection in H^∞ and, for ζ in a set of positive measure, μ_ζ is not absolutely continuous, but μ_ζ has no atoms for a.e. ζ, then PH^∞ ≅ H^∞.  
(G2) Every infinite-dimensional complemented subspace of 𝔼_\* is isomorphic to l^1 or to 𝔼_\*.  
In the situation of (G1) X = PH^∞ is infinite-dimensional, and X_\* is not isomorphic to a subspace of a space L_1(μ); in particular X is not isomorphic to a quotient of a space C(K).

We do not know whether (G1) or (G2) is true. For comparison consider L^1(T) in the place of L^1/H^1_0 and l^1 in the place of 𝔼_\*. Then Theorem F (b) corresponds to the theorem of Lewis and Stegall, and (G2) to Pełczyński's theorem on the complemented subspaces of l^1. For the dual spaces nothing is left to be proved, because every infinite-dimensional complemented subspace of L^∞(T) is isomorphic to l^∞ (Lindenstrauss). For the preduals the statement which corresponds to (G1) would be: every complemented subspace of L^1(T) without the Radon–Nikodým property is isomorphic to L^1(T). This is false: A. Acuaviva (arXiv:2609.17283v1, 15 September 2026, Theorem A, p. 2) constructs a complemented subspace of L_1[0,1] which has the Schur property, but not the Radon–Nikodým property. This does not decide (G1), which is a statement on X and not on X_\*. The fourth supplement, [`NOTE-ROTATION-INVARIANT-SUBSPACES.md`](NOTE-ROTATION-INVARIANT-SUBSPACES.md), contains the analogous construction in H^∞. For symmetric convolution semigroups on T it gives w\*-continuous projections, among them projections as in (G1), and X ≅ H^∞ for all of the latter. In particular L^1/H^1_0 has a complemented subspace Z with Z\* ≅ H^∞ which has the Schur property, but not the Radon–Nikodým property.

**Theorem H.** Let X be an infinite-dimensional complemented subspace of H^∞. Suppose that X is isomorphic to a complemented subspace of one of the following spaces:  
(a) (Σ_{t∈I}F_t)\_∞, where the Banach spaces F_t have finite cotype q and the bounded approximation property, with constants which do not depend on t;  
(b) L_∞(μ;F) (μ σ-finite) or C(K;F) (K compact), where F has finite cotype and the bounded approximation property, for example F = L_p, 1 ≤ p < ∞.  
Then X ≅ l^∞.

So H^∞ is not isomorphic to a complemented subspace of any of these spaces.

**Proposition I (the hypothesis P² = P is needed).** There is a compact w\*-continuous operator T on H^∞ which does not factor through any script-L_∞-space. As T is compact, the A_k do not factor uniformly through T.

The missing implication of [I, Theorem 6] says: if P is a bounded projection in H^∞ and the A_k do not factor uniformly through P, then P factors through a script-L_∞-space. (In [I] the conclusion is that PH^∞ is a script-L_∞-space. This is equivalent by (T2), because complemented subspaces of script-L_∞-spaces are script-L_∞-spaces.) By Proposition I the corresponding statement for arbitrary bounded operators T on H^∞ in the place of P is false. (The operator T of our example is the limit in norm of operators of finite rank.)

## 1. Proof of Theorem F

**Lemma 1.1.** There is a constant C_0 such that for all N: Q_N is a w\*-continuous projection, ‖Q_N‖ ≤ C_0, Q_Nf = f for f ∈ A_N, and E_N ⊂ A_{3N}. The preadjoints Q'\_N in L^1/H^1_0 satisfy Q'\_Nφ → φ in norm for every φ.

*Proof.* Let g_j = f_j for j < N and g_j = b_jf_j+b_{4N−j}f_{4N−j} for N ≤ j ≤ 3N; so g_j = g_{4N−j} for N ≤ j ≤ 3N. The j-th coefficient of Q_Nf is b_jg_j for j ≤ 3N, and 0 for j > 3N. If f is replaced by Q_Nf, then g_j is replaced by b_j·b_jg_j+b_{4N−j}·b_{4N−j}g_{4N−j} = g_j for N ≤ j ≤ 3N, and by g_j for j < N; hence Q_N² = Q_N. As b_N = 1 and b_{3N} = 0, Q_N does not change the coefficients with j ≤ N. If f ∈ A_N, then g_j = 0 for N < j < 3N, and b_{3N}g_{3N} = 0; so the coefficients of Q_Nf with j > N are 0, and Q_Nf = f. Clearly E_N ⊂ A_{3N}, and Q_N is w\*-continuous, because Q_Nf depends only on finitely many coefficients of f.

*Norm.* The first sum in (0.1) is the convolution of f with a function whose j-th Fourier coefficient is B(j/N), B(t) = b(|t|)² a C^∞-function with compact support on ℝ; by Poisson's summation formula the L^1(T)-norm of this function is at most the L^1(ℝ)-norm of the Fourier transform of B. In the same way h = Σ_{N≤i≤3N}b_ib_{4N−i}f_iz^i satisfies ‖h‖ ≤ C‖f‖, because t ↦ b(t)b(4−t)1_{[1,3]}(t) is a C^∞-function with compact support. The second sum in (0.1) is equal to z^{4N}h(z̄) on T, so it has the same norm as h.

*Preadjoints.* ‖Q'\_N‖ ≤ C_0, and Q'\_N fixes the class of z̄^j for N ≥ j, because ⟨f,z̄^j⟩ = f_j. The classes of the z̄^j, j ≥ 0, span a dense subspace of L^1/H^1_0. ∎

**Lemma 1.2.** Let P be a w\*-continuous projection in H^∞ with (i)–(iii) of [III, Theorem 16]. Then X = PH^∞ is w\*-isomorphic to a w\*-complemented subspace of (Σ_iE_{n_i})\_∞ for some n_1,n_2,… ∈ ℕ.

*Proof.* In the proof of [III, Proposition 4.2] we replace the operators F_n by Q_n and F'\_n by Q'\_n. The only change is that ‖Q'\_n‖ ≤ C_0 instead of ‖F'\_n‖ ≤ 1; so Proposition 4.2 holds with Y = (ΣE_{n_i})\_∞ and ‖α‖ ≤ C_0. Now the proof of "(ii)⟹(b)" of [III, Theorem 16] gives the lemma. ∎

**Proof of Theorem F (a).** By Lemma 1.1 and [III, Remark 4.4] 𝔼 is isomorphic to a complemented subspace of H^∞. Conversely, H^∞ is isomorphic to a complemented subspace of (Σ_{N≥1}E_N)\_∞ by the maps f ↦ (Q_Nf)\_N and (g_N)\_N ↦ w\*-lim g_N, N → ∞ along an ultrafilter (Q_Nf → f w\* by Lemma 1.1); and (Σ_{N≥1}E_N)\_∞ is isometric to a complemented subspace of 𝔼. As 𝔼 is isometric to l^∞(𝔼), Pełczyński's decomposition method gives H^∞ ≅ 𝔼.

𝔼_\* is the dual of the c_0-sum of the spaces E_{N(n)}, and it is separable; so it has the Radon–Nikodým property. An l^1-sum of finite-dimensional spaces has the Schur property. For P = id, μ_ζ = δ_ζ is not absolutely continuous; so L^1/H^1_0 does not have the Radon–Nikodým property by [III, Theorem 16], and L^1/H^1_0 ≇ 𝔼_\*. ∎

**Proof of Theorem F (b).** Let X be the range of a w\*-continuous projection with (i)–(iii). By Lemma 1.2 X_\* is isomorphic to a complemented subspace of (ΣE_{n_i}\*)\_1, and this space is isometric to a complemented subspace of 𝔼_\* (every number occurs infinitely often among the N(n)). Conversely let Z be a complemented subspace of 𝔼_\*. Then Z\* is w\*-isomorphic to a w\*-complemented subspace of 𝔼. By [III, Remark 4.4] 𝔼 is w\*-isomorphic to the range of a w\*-continuous projection in H^∞ which satisfies (i)–(iii). So Z\* is w\*-isomorphic to the range X of a w\*-continuous projection in H^∞, X_\* ≅ Z, and Z has the Radon–Nikodým property. ∎

**Proof of Theorem F (c).** If X ≅ l^∞, then X_\* ≅ l^1 by [III, Theorem 16 (c)]. Let X ≅ H^∞. By (b) we may assume that X_\* = Z is a complemented subspace of 𝔼_\*. Let p be a projection of 𝔼_\* onto Z, let π_n be the projection of 𝔼_\* onto the sum of the first n summands, and π^n = 1−π_n.

*Claim. There is C such that for all N, n ∈ ℕ and δ > 0 there are a : E_N\* → Z and b : Z → E_N\* with ba = id, ‖a‖ ≤ C, ‖b‖ ≤ C, ‖π_na‖ ≤ δ.* By (W) and Lemma 1.1 the spaces l^∞\_M(E_N) are uniformly complemented in H^∞, hence isomorphic to uniformly complemented subspaces of X = Z\*. So there are a_1 : l^∞\_M(E_N) → Z\* and b_1 : Z\* → l^∞\_M(E_N) with b_1a_1 = id and with norms which are bounded independently of M and N. By the principle of local reflexivity, applied to the finite-dimensional subspace b_1\*(l^∞\_M(E_N)\*) of Z\*\*, we may assume that b_1 is w\*-continuous (the norm is at most doubled, and b_1 is not changed on the range of a_1). a_1 is w\*-continuous, because it is defined on a finite-dimensional space. Taking preadjoints we get B : Z → l^1_M(E_N\*) and A : l^1_M(E_N\*) → Z with BA = id. Let A_j : E_N\* → Z and B_j : Z → E_N\* be their components; so B_iA_j = δ_{ij}id. The operators π_nA_j, j ≤ M, are in a ball, whose radius does not depend on M, of the finite-dimensional space of all operators E_N\* → π_n𝔼_\*. So if M is large, there are i ≠ j with ‖π_n(A_i−A_j)‖ ≤ δ. Put a = A_i−A_j and b = ½(B_i−B_j); then ba = ½(B_iA_i+B_jA_j) = id. This proves the claim.

Let δ = 1/(8C‖p‖). By the claim we find inductively 0 = n_0 < n_1 < n_2 < … and a_j : E_{N(j)}\* → Z, b_j : Z → E_{N(j)}\* with b_ja_j = id, norms ≤ C, ‖π_{n_{j−1}}a_j‖ ≤ δ and ‖π^{n_j}a_j‖ ≤ δ (for the last inequality take n_j large; the domain of a_j is finite-dimensional). Let q_j = π_{n_j}−π_{n_{j−1}} and

𝒜 : 𝔼_\* → Z, 𝒜((x_j)\_j) = Σ_ja_jx_j; ℬ : Z → 𝔼_\*, ℬz = (b_jpq_jz)\_j.

Then ‖𝒜‖ ≤ C and ‖ℬz‖ ≤ C‖p‖Σ_j‖q_jz‖ ≤ C‖p‖‖z‖. Let x be in the i-th summand of 𝔼_\*. Then Σ_{j\<i}‖q_ja_ix‖ = ‖π_{n_{i−1}}a_ix‖ ≤ δ‖x‖ and Σ_{j>i}‖q_ja_ix‖ ≤ ‖π^{n_i}a_ix‖ ≤ δ‖x‖. Moreover pa_ix = a_ix, so b_ipq_ia_ix = x−b_ip(π_{n_{i−1}}+π^{n_i})a_ix. Therefore ‖ℬ𝒜x−x‖ ≤ 4C‖p‖δ‖x‖ = ½‖x‖. As 𝔼_\* is an l^1-sum, ‖ℬ𝒜−id‖ ≤ ½, and 𝔼_\* is isomorphic to a complemented subspace of Z. Z is complemented in 𝔼_\*, and 𝔼_\* is isometric to l^1(𝔼_\*). By Pełczyński's decomposition method Z ≅ 𝔼_\*. ∎

## 2. Proof of Theorem G

**Lemma 2.1.** (Known.) L_1(μ) has the analytic Radon–Nikodým property.

*Proof.* Let F : D → L_1(μ) be analytic, ‖F(z)‖ ≤ 1, F(z) = Σ_{n≥0}a_nz^n. As all a_n are in a separable subspace, we may assume that μ is σ-finite. As Σ‖a_n‖r^n < ∞ for r < 1, for a.e. ω the function f_ω(z) = Σa_n(ω)z^n is analytic in D, and F(z)(ω) = f_ω(z) for a.e. ω, for each z. The means ∫|f_ω(rζ)|dm(ζ) increase with r; so ∫‖f_ω‖\_{H^1}dμ(ω) = sup_r∫‖F(rζ)‖\_1dm(ζ) ≤ 1. So for a.e. ω f_ω ∈ H^1, and ∫|f_ω(rζ)−f_ω(ζ)|dm(ζ) is ≤ 2‖f_ω‖\_{H^1} and tends to 0 as r → 1. By dominated convergence F(r·) converges in L^1(T;L_1(μ)), r → 1. Its limit F\* is in L^1(T;L_1(μ)), and F is the Poisson integral of F\*. So F(rζ) → F\*(ζ) in norm at every Lebesgue point ζ of F\*. ∎

**Proof of Theorem G.** *The last statement.* Let P be as in (G1), X = PH^∞. If X_\* were isomorphic to a subspace of L_1(μ), it would have the analytic Radon–Nikodým property by Lemma 2.1 (which passes to closed subspaces), and [III, Theorem 16 (a)], (i')⟹(iii), would give μ_ζ ≪ m a.e. In particular dim X = ∞. If X is isomorphic to a quotient of C(K), then X\* is isomorphic to a subspace of C(K)\*, which is an L_1-space, and X_\* ⊂ X\*. In particular X ≇ l^∞.

*(G1) and (G2) imply the conjecture.* Let P be w\*-continuous, dim X = ∞. If the μ_ζ have atoms for all ζ in a set of positive measure, then X ≅ H^∞ by [III, Theorem 15 (a)]. Otherwise μ_ζ has no atoms for a.e. ζ (the set {ζ : μ_ζ has an atom} is measurable by [III, Section 3]; the set {ζ : μ_ζ ≪ m} is measurable, because μ_ζ ≪ m means: for every k there is l with |μ_ζ|(O) ≤ 1/k for all O ∈ 𝒪 with m(O) ≤ 1/l, where 𝒪 is the countable family of the finite unions of open arcs with rational end points; and ζ ↦ |μ_ζ|(O) is measurable, as the supremum of |∫g dμ_ζ| over a countable set of continuous functions g with |g| ≤ 1_O). If μ_ζ is not absolutely continuous on a set of positive measure, then X ≅ H^∞ by (G1). In the remaining case μ_ζ ≪ m a.e.; by Theorem F (b) X_\* is isomorphic to a complemented subspace of 𝔼_\*, so by (G2) X_\* ≅ l^1 or X_\* ≅ 𝔼_\*, and X ≅ l^∞ or X ≅ 𝔼 ≅ H^∞.

*The conjecture implies (G1) and (G2).* In (G1) dim X = ∞ and X ≇ l^∞ by the last statement; so X ≅ H^∞. Let Z be an infinite-dimensional complemented subspace of 𝔼_\*. By Theorem F (b) Z ≅ X_\*, where X is the range of a w\*-continuous projection with (i)–(iii). By the conjecture X ≅ H^∞ or X ≅ l^∞, and by Theorem F (c) Z ≅ 𝔼_\* or Z ≅ l^1. ∎

**Remark 2.2 (spaces spanned by monomials).** Examples for (G2) come from sequences of finite-dimensional spaces which are uniformly complemented in H^∞ ([III, Remark 4.4]). Spaces which are spanned by monomials give nothing new: *if E = span{z^j : j ∈ Λ}, |Λ| = N, is the range of a projection of norm ≤ C in H^∞, then log N ≤ C'·C with an absolute constant C'.* Indeed, the average of the projection over the rotations maps z^j to z^j for j ∈ Λ and to 0 for the other j ≥ 0. So there is a measure ν on T, ‖ν‖ ≤ C, with ∫η^jdν = 1 for j ∈ Λ and = 0 for the other j ≥ 0. The set {n : ν̂(n) ≠ 0} is contained in {−j : j ∈ Λ}∪{1,2,…}; so it is bounded from below, and its first N elements are the numbers −j, j ∈ Λ. By the theorem of McGehee, Pigno and Smith Σ_{k≤N}1/k ≤ C'‖ν‖.

## 3. Proof of Theorem H

From J. Bourgain, Acta Math. 152 (1984), 1–48, we use the following facts on the disc algebra A(D). (B1) (Corollary 2.8, p. 20) If c_0 is not finitely representable in F, then every operator A(D) → F is p-summing for some p, 1 < p < ∞, which depends only on F. (B2) (Proposition 0.1, p. 3) For 1 < p < ∞ every p-summing operator on A(D) is strictly p-integral. So such an operator u : A(D) → F factors as A(D) → L_∞(μ) → L_p(μ) → F, and by the injectivity of L_∞(μ) it has an extension C(T) → F; by the closed graph theorem the extension can be chosen with norm ≤ C_1‖u‖, C_1 = C_1(F).

For an operator u between Banach spaces let γ(u) = inf‖α‖‖β‖ over all factorisations u = βα through spaces C(K).

*(U) Let u and u_i be operators V → W\*, where (u_i) is a net with γ(u_i) ≤ c, c > 0, and u_iv → uv w\* for all v ∈ V. Then u = βα, where α : V → L, β : L → W\*, ‖α‖ ≤ 1, ‖β‖ ≤ 2c, and L is a 1-injective space C(K).* Indeed, let u_i = β_iα_i, α_i : V → C(K_i), ‖α_i‖ ≤ 1, ‖β_i‖ ≤ 2c. An ultraproduct Λ of the spaces C(K_i), along an ultrafilter which contains the tails of the net, is again a space C(K); v ↦ (α_iv)\_i maps V into Λ, and (x_i)\_i ↦ w\*-lim β_ix_i maps Λ into W\*. As W\* is the range of a projection of norm one in W\*\*\*, the last operator extends with the same norm to L = Λ\*\*, which is a 1-injective space C(K).

*Step 1. Let (F_t) be as in (a), i_t : F_t → F_t\*\* the canonical embedding. There is C such that for all t and all operators u : H^∞ → F_t we have i_tu = βα, where α : H^∞ → L, β : L → F_t\*\*, ‖α‖ ≤ 1, ‖β‖ ≤ C‖u‖, and L is a 1-injective space C(K).* (For a single space F with the bounded approximation property in which c_0 is not finitely representable, Bourgain states, loc. cit., p. 22, after Corollary 2.11, that every operator H^∞ → F is p-summing for some p < ∞, and on p. 46 that it factors through L^∞.)

There is a constant C_1 such that every u : A(D) → F_t has an extension C(T) → F_t of norm ≤ C_1‖u‖, for all t. Otherwise there would be a sequence (t_j) in I for which there is no such constant; the space F = (Σ_jF_{t_j})\_{l_r}, r = max(q,2), has finite cotype, so (B1) and (B2) apply to F, and F_{t_j} is the range of a projection of norm one in F: a contradiction.

Let u : H^∞ → F_t have finite rank, V = u(H^∞). For a finite-dimensional D_0 ⊂ H^∞ let u' : H^∞ → V be w\*-continuous, u' = u on D_0, ‖u'‖ ≤ 2‖u‖ (LR). As u' is w\*-continuous and of finite rank, ‖u'−u'F_n‖ → 0 for n → ∞. F_n maps H^∞ into A(D) ⊂ C(T), and u'|\_{A(D)} has an extension C(T) → F_t of norm ≤ 2C_1‖u‖; so γ(u'F_n) ≤ 2C_1‖u‖. Hence i_tu is the pointwise limit of a net of operators with γ ≤ 2C_1‖u‖, and by (U) γ(i_tu) ≤ 4C_1‖u‖. For an arbitrary u let V_j be a net of operators of finite rank in F_t, ‖V_j‖ ≤ λ, V_jx → x for all x. The operators i_tV_ju converge pointwise to i_tu, and γ(i_tV_ju) ≤ 4C_1λ‖u‖; so by (U) the assertion holds with C = 8C_1λ.

*Step 2. Let Y = (Σ_tF_t)\_∞ with (F_t) as in (a), a : X → Y and b : Y → X bounded, P a projection of H^∞ onto X, J : X → H^∞ the inclusion. Then JbaP factors through a 1-injective space C(K) with a constant which depends only on ‖a‖, ‖b‖, ‖P‖ and C.* Let a = (a_t), a_t : X → F_t. By Step 1 i_ta_tP = β_tα_t with α_t : H^∞ → L_t, β_t : L_t → F_t\*\*, ‖α_t‖ ≤ 1, ‖β_t‖ ≤ C‖a‖‖P‖, L_t 1-injective. So aP, as an operator into Ỹ = (Σ_tF_t\*\*)\_∞ ⊃ Y, is equal to βα with α = (α_t)\_t : H^∞ → W = (Σ_tL_t)\_∞ and β = diag(β_t) : W → Ỹ. An l^∞-sum of 1-injective spaces is 1-injective; so W is 1-injective, i.e. a space C(K).

*Jb extends to an operator b̃ : Ỹ → H^∞ with ‖b̃‖ ≤ 2‖b‖.* Let D_0 ⊂ Ỹ be finite-dimensional, and D_t ⊂ F_t\*\* its projection to the t-th coordinate. By local reflexivity there are operators r_t : D_t → F_t, ‖r_t‖ ≤ 2, with r_ty = y for y ∈ D_t∩F_t. So r = (r_t) maps D_0 into Y, ‖r‖ ≤ 2, and ry = y for y ∈ D_0∩Y. Put b_{D_0} = Jbr on D_0, and b̃y = w\*-lim b_{D_0}y along an ultrafilter which contains all sets {D_0 : D_0 ⊃ D_1}. b̃ is linear, ‖b̃‖ ≤ 2‖b‖, and b̃ = Jb on Y.

So JbaP = (b̃β)α. ∎(Step 2)

*Proof for (a).* Let a, b be as in Step 2 with ba = id_X. Then P = JbaP, as an operator in H^∞, factors through a 1-injective space W. By (T2) X is isomorphic to a complemented subspace of W. So X is injective, hence a script-L_∞-space, and X ≅ l^∞ by [I, Theorem 6].

*Proof for (b).* Let a : X → L_∞(μ;F), b : L_∞(μ;F) → X, ba = id_X. Let D_0 ⊂ X be finite-dimensional and δ > 0. As the functions with countably many values are dense in L_∞(μ;F), there is a countable measurable partition (B_i), 0 < μ(B_i) < ∞, such that ‖f−𝔼'f‖ ≤ δ‖x‖ for f = ax, x ∈ D_0, where 𝔼'f = Σ_i(μ(B_i)^{-1}∫\_{B_i}f dμ)1_{B_i}. The range of 𝔼' is isometric to l^∞(F). So by Step 2, applied to 𝔼'a and to the restriction of b to the range of 𝔼', γ(Jb𝔼'aP) is bounded by a constant which does not depend on D_0 and δ. Along the net of the pairs (D_0,δ) these operators converge pointwise to JbaP = P. So by (U) P factors through a 1-injective space, and the proof ends as in (a). For C(K;F) we use instead of 𝔼' the operators f ↦ Σ_{i≤n}φ_if(k_i), where (φ_i) is a partition of unity on K, k_i ∈ K and φ_i(k) ≠ 0 implies that ‖f(k)−f(k_i)‖ ≤ δ‖x‖ for f = ax, x ∈ D_0. Such an operator is the composition of the contractions f ↦ (f(k_i))\_i ∈ l^∞\_n(F) and (y_i) ↦ Σφ_iy_i.

L_p, 1 ≤ p < ∞, has cotype max(p,2) and the bounded approximation property. ∎

(By a remark "added in proof" in Bourgain's paper, p. 46, which is stated there without proof, the approximation property is not needed in Step 1.)

## 4. Proof of Proposition I

If W is a script-L_∞-space, then W\*\* is injective; so there is λ = λ(W) such that every operator V_0 → W\*\* has, for every Banach space V_1 ⊃ V_0, an extension V_1 → W\*\* whose norm is at most λ times larger.

**Lemma 4.1.** There is an absolute constant c > 0 with the following property. Let W and λ be as before, N ≥ 2, u : H^∞ → W, v : W → A_M for some M ∈ ℕ, and vu = F_N. Then ‖u‖‖v‖ ≥ (c/λ)·log N.

*Proof.* As an operator into W\*\*, u has an extension ũ : L^∞(T) → W\*\* with ‖ũ‖ ≤ λ‖u‖. v\*\* maps W\*\* into A_M. So S = v\*\*ũ maps L^∞(T) into A_M, S = F_N on H^∞, ‖S‖ ≤ λ‖u‖‖v‖. The average over the rotations of the restriction of S to C(T) has at most the same norm. It maps z^j to a multiple of z^j which belongs to A_M; so it maps z^j to 0 for j < 0 and for j > N, and to (1−j/(N+1))z^j for 0 ≤ j ≤ N. So it is the convolution with g_N = Σ_{0≤j≤N}(1−j/(N+1))z^j, and ‖g_N‖\_1 ≤ λ‖u‖‖v‖. By Hardy's inequality ‖g_N‖\_1 ≥ π^{-1}Σ_{0≤j≤N}(1−j/(N+1))/(j+1) ≥ c log N. ∎

**Proof of Proposition I.** Let N_i = 2^{i²}, i ≥ 1. By Lemma 1.1 and [III, Remark 4.4] there are w\*-continuous operators U : Y → H^∞ and R : H^∞ → Y, Y = (Σ_iE_{N_i})\_∞, with RU = id. Let

Tf = U((i^{-1}F_{N_i}f)\_i), f ∈ H^∞

(F_{N_i}f ∈ A_{N_i} ⊂ E_{N_i}). T is w\*-continuous, and it is compact, because it is the limit in norm of the operators f ↦ U((i^{-1}F_{N_i}f)\_{i≤n},0,0,…) of finite rank. If the A_k factored uniformly through T, then the identity of H^∞ would factor through T by [I, Theorem 1], and it would be compact.

Suppose that T = βα with α : H^∞ → W, β : W → H^∞, where W is a script-L_∞-space. Let R_i : H^∞ → E_{N_i} be the i-th component of R. Then i^{-1}F_{N_i} = R_iT = (R_iβ)α, and R_iβ maps W into E_{N_i} ⊂ A_{3N_i}. By Lemma 4.1, i‖R‖‖β‖‖α‖ ≥ (c/λ)log N_i = (c/λ)i²log 2 for all i. This is impossible. ∎

## 5. Credits

J. Bourgain, *New Banach space properties of the disc algebra and H^∞*, Acta Math. 152 (1984), 1–48, at the places given in Section 3 (read). On p. 30, Remark (2), he states that the spaces of polynomials of degree ≤ n embed uniformly complementedly in the disc algebra, with reference to a paper with Pełczyński in preparation. In Remark (4), p. 30, he asks for which spaces F every operator from the disc algebra into F extends to C(T), and he mentions l^∞ and the spaces of finite cotype; Theorem H is of this kind.

Theorem F (a) is due to P. Wojtaszczyk, Studia Math. 65 (1979), 147–173 (read in a machine transcription), up to the choice of the finite-dimensional spaces: H^∞ ≅ (ΣH_∞^n)\_∞, where H_∞^n is the span of the first n elements of Bočkarev's basis of the disc algebra (Theorem 1.7, pp. 152–153); H^∞ is isomorphic to the second dual of (ΣH_∞^n)\_{c_0} (Corollary 1.9); and L^1/H^1_0 does not have the Radon–Nikodým property (proof of Corollary 1.12, p. 156). With the spaces A_n in the place of H_∞^n the statement is quoted as well known by W. Lusky, Studia Math. 175 (2006), 19–45, p. 21 (read in a machine transcription). Our proof with the blocks E_N is elementary and does not use a basis. By Theorem F (c) 𝔼_\* is isomorphic to the dual of Wojtaszczyk's space (ΣH_∞^n)\_{c_0}: the H_∞^n are uniformly complemented in H^∞, so by [III, Remark 4.4] (ΣH_∞^n)\_∞ is w\*-isomorphic to a space X as in (b), with X_\* ≅ (Σ(H_∞^n)\*)\_1, and X ≅ H^∞ by his theorem. So (G2) is a question on a space which is known since 1979.

The last statement of Theorem G contains the theorem that L^1/H^1_0 is not isomorphic to a subspace of L^1 (Pełczyński; with another proof N. J. Kalton, Indiana Univ. Math. J. 27 (1978), 353–381, Theorem 7.5, pp. 379–380, read in an OCR version): take P = id. (id has atoms, but the proof uses only that μ_ζ is not absolutely continuous.)

The analytic Radon–Nikodým property of L_1 is due to Bukhvalov and Danilevich; the theorem of Lewis and Stegall says that a complemented subspace of L^1(T) with the Radon–Nikodým property is isomorphic to l^1 or finite-dimensional. That there is no dichotomy "l^1 or L^1" for the complemented subspaces of L^1 is due to A. Acuaviva, *On complemented subspaces of L_1[0,1]*, arXiv:2609.17283v1 (15 September 2026), Theorems A and B, p. 2 (a preprint; pp. 1–10 read). Except for Acuaviva's paper we quote these results, and the theorem of McGehee, Pigno and Smith (used only in Remark 2.2), Hardy's inequality, the principle of local reflexivity, Pełczyński's decomposition method and Dunford–Pettis, by name only. We made no systematic search for the other theorems of this supplement.

Theorems F (b), F (c), G and H were found by an AI agent in the preparation of the third note, Proposition I by its author. Before the audit another AI agent read all proofs line by line, in order to break them. No gap was found; one false comment (on complemented subspaces of L^1, Section 0) was corrected, the missing lines which this agent named in the proofs of Lemma 1.1 and Theorem G were added, and the credit for Theorem F (a) is due to this agent.
