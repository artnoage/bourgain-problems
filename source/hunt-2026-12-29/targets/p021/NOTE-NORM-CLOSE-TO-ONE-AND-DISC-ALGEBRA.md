*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build) together with several other AI agents, as the third supplement to [`NOTE-ALL-NORM-ONE-PROJECTIONS.md`](NOTE-ALL-NORM-ONE-PROJECTIONS.md). It proves the conjecture of P021 for the subspaces onto which there are projections with norms arbitrarily close to 1. For a single projection of norm greater than 1 it does not prove it. Another AI agent, who had no part in writing it, audited the complete text in a hostile way (`AUDIT-THIRD-NOTE-4.md`). The auditor found the text valid: there was no gap, and no proof had to be changed. In this version a page number is corrected, and some credits and half-sentences are added. The text is not refereed, and no human has checked it. sha256 of the audited version: 6581595c1d5b972ff8cc8500b9f05ab9d06f94433daa8beb259280a5ac6d009f.*

# Third supplement to the third note: projections of norm one in the disc algebra; projections of norm close to one

[I] = `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`, [III] = [`NOTE-ALL-NORM-ONE-PROJECTIONS.md`](NOTE-ALL-NORM-ONE-PROJECTIONS.md); notation as there. A_n ⊂ H^∞ is the space of the polynomials of degree ≤ n, ι_n : A_n → A_{2n} the inclusion, F_n the n-th Fejér operator, A(D) the disc algebra, |·| the Euclidean norm of ℝ^d or ℂ^d, d(·,·) the Banach–Mazur distance. (W), (LR) and Theorems 1 and 6 are those of [I].

*What is new.* [III, Theorem 14] describes the ranges of the projections of norm one in H^∞. Here the disc algebra is treated (Theorem J), and it is shown that the same description holds if there are projections onto X with norms arbitrarily close to 1 (Theorem K, Corollaries K2, K3). *What is not proved:* for a fixed projection of norm > 1 Theorem K says something only about subspaces of small dimension; it does not give Bourgain's dichotomy for any norm > 1 (Section 8).

## 0. Results

**Theorem J (the disc algebra).** Let P be a projection of norm one in the disc algebra A(D), X = PA(D) ≠ {0}. Then exactly one of the following holds.  
(A') The A_n factor uniformly through X.  
(B') X\*\* is 1-injective; in other words, X\* is isometric to a space L_1(μ).

Here we say that the A_n factor uniformly through a Banach space Z if there are C and c ≠ 0 such that for all n and ε > 0 there are a : A_n → Z, b : Z → A_{2n} with ‖a‖‖b‖ ≤ C and ‖ba−cι_n‖ ≤ ε. (For complemented subspaces Z of H^∞ this is equivalent to the definition in [I]: compose b with a de la Vallée-Poussin operator. It is enough to have this for infinitely many n.) If dim X = n < ∞, then (A') is impossible, because ba is injective on A_k if ‖ba−cι_k‖ < |c|; and X is isometric to l^∞\_n, which is a theorem of Wojtaszczyk (1979). In case (A') we do not say that X ≅ A(D). This is the analogue of [III, Theorem 14].

**Theorem K.** There is an absolute constant C such that for all n ∈ ℕ and η > 0 there are δ > 0 and N_0 ∈ ℕ with the following property. Let P be a projection in H^∞ or in A(D) with ‖P‖ ≤ 1+δ, and let X ≠ {0} be its range. Then at least one of the following holds.  
(a) There are a : A_n → X and b : X → A_n with ba = id and ‖a‖‖b‖ ≤ C.  
(b) Every subspace E ⊂ X with 1 ≤ dim E ≤ n is contained in a subspace E' ⊂ X with N := dim E' ≤ N_0 and d(E', l^∞\_N) ≤ 1+η.

**Corollary K1.** For all n and η > 0 there is δ > 0 such that every n-dimensional subspace X of H^∞ or A(D) which is the range of a projection of norm ≤ 1+δ satisfies d(X, l^∞\_n) ≤ 1+η.

**Corollary K2.** Let X ≠ {0} be a subspace of H^∞ and let inf ‖P‖ = 1, the infimum over all projections of H^∞ onto X (attained or not). Then exactly one of the following holds: X ≅ H^∞, or X is 1-injective. In the second case the infimum is attained, and X ≅ l^∞ or X is isometric to l^∞\_m, m = dim X < ∞.

**Corollary K3.** Let X ≠ {0} be a subspace of A(D) and let inf ‖P‖ = 1, the infimum over all projections of A(D) onto X. Then exactly one of (A') and (B') of Theorem J holds.

*Proof of the corollaries.* K1: (a) is impossible because dim A_n = n+1; use (b) with E = X, then E' = X. K2, K3: whether (a) and (b) hold for given n, η, N_0 depends only on X. If (a) holds for infinitely many n, then the A_n factor uniformly through X (for m ≤ n restrict a to A_m and compose b with a de la Vallée-Poussin operator), and in the case of H^∞ we have X ≅ H^∞ by Theorem 1. Otherwise (a) fails for all n ≥ n_0. For n ≥ n_0 and η > 0 there is a projection onto X of norm ≤ 1+δ(n,η); so (b) holds. Hence every finite-dimensional subspace of X lies, for every η > 0, in a subspace E' ⊂ X with d(E',l^∞\_N) ≤ 1+η, N = dim E'. Then X\*\* is 1-injective: let Y_0 ⊂ Y_1 be Banach spaces and T : Y_0 → X\*\* a contraction. For F ⊂ Y_0 finite-dimensional, Δ ⊂ X\* finite and ε > 0, local reflexivity gives R : TF → X with ‖R‖ ≤ 1+ε and ⟨Rx,x\*⟩ = ⟨x,x\*⟩ for x ∈ TF, x\* ∈ Δ. RT|\_F has values in such a space E' with η = ε, so by the Hahn–Banach theorem (used for the coordinates) it extends to T_{F,Δ,ε} : Y_1 → X with norm ≤ (1+ε)². A pointwise w\*-limit of these operators along an ultrafilter which refines the order of the triples (F,Δ,ε) is an extension Y_1 → X\*\* of T with norm ≤ 1. In the case of H^∞, X is (1+ε)-injective for every ε > 0, i.e. every contraction T : Y_0 → X has for every Y_1 ⊃ Y_0 an extension Y_1 → X of norm ≤ 1+ε: T extends to a contraction S : Y_1 → X\*\* ⊂ (H^∞)\*\*; if κ : (H^∞)\*\* → H^∞ is the canonical projection of norm one (H^∞ is a dual space) and P a projection of H^∞ onto X with ‖P‖ ≤ 1+ε, then PκS : Y_1 → X extends T. By a theorem of Kania and Lewicki [KL, Theorem A] a complex Banach space with this property is 1-injective; for our case, in which X\*\* is known to be 1-injective, there is a complete proof in the appendix. So X is 1-injective, and id_X extends to a projection of norm one of H^∞ onto X. If dim X = ∞, then X is a script-L_∞-space and X ≅ l^∞ by Theorem 6; if dim X = m < ∞, take E = X: d(X,l^∞\_m) ≤ 1+η for all η > 0, and by compactness X is isometric to l^∞\_m. The two cases exclude each other as in [III, Theorem 14]. In the case of A(D) use Steps 3 and 4 of Section 1. ∎

*Plan of the proof of Theorem K.* If the theorem is false, an ultraproduct of counterexamples and its bidual give a projection of norm exactly one in an algebra 𝒜\*\*, 𝒜 = (H^∞)\_𝒰. The proof of [III, Theorem 14] can be used there as soon as [III, Lemma 1.1] is known for 𝒜\*\* (Sections 2 and 3), and as soon as [III, Lemma 1.5] is known with an absolute constant (Section 4). Sections 5 and 6 bring the result back to the given spaces.

## 1. Projections of norm one in the disc algebra: proof of Theorem J

Let M_s(T) be the space of the singular measures on T. By the theorem of F. and M. Riesz A(D)\* = L^1/H^1_0 ⊕\_1 M_s(T); so A(D)\*\* = 𝔸 := H^∞ ⊕\_∞ M_s(T)\*. As M(T) = L^1(T) ⊕\_1 M_s(T) is an L_1-space, M(T)\* = L^∞(T) ⊕\_∞ M_s(T)\* is a space C(K'), where K' = K∪K_s is extremally disconnected (disjoint union; K is the maximal ideal space of L^∞(T), M_s(T)\* = C(K_s)). 𝔸 = H^∞ ⊕\_∞ C(K_s) is a w\*-closed subalgebra with 1 of the dual space C(K') = M(T)\*, and P\*\* is a projection of norm one of 𝔸 onto X\*\* (which we identify with the w\*-closure of X in 𝔸).

*Step 1. All statements of [III, Sections 1.1–1.6] up to and including "X is 1-injective" in Section 1.6 remain true if (H^∞, K, P, X) is replaced by (𝔸, K', P\*\*, X\*\*), and "X ≅ H^∞" by "the A_n factor uniformly through X\*\*".* We go through these sections.

* Lemma 1.1, Corollary 1.2: a measure on K' annihilates 𝔸 if and only if it vanishes on K_s and its restriction to K annihilates H^∞. So if real measures r_1,…,r_d on K' annihilate 𝔸, then N(r_1,…,r_d) vanishes on K_s, and its restriction to K annihilates H^∞ by Lemma 1.1 of [III]. The proof of Corollary 1.2 does not change.
* Section 1.2 uses only that C(K') is 1-injective and a dual space, and that 𝔸 is a subalgebra of C(K') with 1.
* Lemma 1.4 uses only Lemma 1.1 and Section 1.2.
* Lemma 1.5: the proof shows that the A_n factor uniformly through X\*\* if some 𝒥_k is not self-adjoint; the fact that H^∞ is the ambient space is used only in the last conclusion, by [I, Theorem 1], which is now omitted.
* Lemma 1.6 and Lemma 1.7 use only the results before them. In the proof that X\*\* is 1-injective the w\*-limit is taken in the dual space 𝔸, and P\*\* replaces P. (The sentence "If dim X = ∞, … X ≅ l^∞", which follows a little later in Section 1.6, is not true for X\*\*: if Δ ⊂ T is a perfect null set, u : C(Δ) → A(D) a linear extension operator of norm one (a short proof that it exists is in `AUDIT-THIRD-NOTE-4.md`, F7) and Pf = u(f|\_Δ), then X is isometric to C(Δ), and C(Δ)\*\* has more elements than l^∞. It is not used.)

So the A_n factor uniformly through X\*\*, or X\*\* is 1-injective.

*Step 2. If the A_n factor uniformly through X\*\*, they factor uniformly through X.* Let a : A_n → X\*\* and b : X\*\* → A_{2n}. By the principle of local reflexivity for X\*, applied to b\*(A_{2n}\*) ⊂ (X\*)\*\*, there is a w\*-continuous b' : X\*\* → A_{2n} with b' = b on the finite-dimensional space a(A_n) and ‖b'‖ ≤ 2‖b‖. It is given by finitely many elements x_i\* of X\*. By local reflexivity for X there is a' : A_n → X with ‖a'‖ ≤ 2‖a‖ and ⟨a'p,x_i\*⟩ = ⟨ap,x_i\*⟩ for p ∈ A_n and all i. So b'a' = b'a = ba.

*Step 3. The two forms of (B').* If X\* is isometric to L_1(μ), then X\*\* is 1-injective. Conversely, let X\*\* be 1-injective, i.e. isometric to a space C(S'). This is a commutative C\*-algebra which is a dual space; by Sakai's theorem it is a von Neumann algebra, its predual is unique, and it is a space L_1(μ). So X\* is isometric to L_1(μ).

*Step 4. (A') and (B') exclude each other.* Suppose that both hold. Then there are C, c ≠ 0 and a_n : A_n → X, b_n : X → A_{2n} with ‖a_n‖‖b_n‖ ≤ C and ‖b_na_n−cι_n‖ ≤ |c|/n, where ι_n : A_n → A_{2n} is the inclusion. Let Y_0 ⊂ Y_1 be Banach spaces and T : Y_0 → H^∞ bounded. As X\*\* is 1-injective, a_nF_nT : Y_0 → X ⊂ X\*\* has an extension T_n : Y_1 → X\*\* with ‖T_n‖ ≤ ‖a_n‖‖T‖. Let T' : Y_1 → H^∞ be a w\*-limit of the operators c^{-1}b_n\*\*T_n along a free ultrafilter. Then ‖T'‖ ≤ C‖T‖/|c|. For y ∈ Y_0 we have c^{-1}b_n\*\*T_ny = c^{-1}b_na_nF_nTy, which differs from F_nTy by at most ‖Ty‖/n in norm, and F_nTy → Ty w\*. So T' = T on Y_0. Hence H^∞ would be injective; but then it would be complemented in L^∞(T), which is false (Rudin). ∎

## 2. Homogeneous functions and weak\* limits

For a compact space Q let M(Q;ℝ^d) = C(Q;ℝ^d)\*, ‖φ‖ = sup|φ| in C(Q;ℝ^d); ‖r‖ = |r|(Q) is the total variation with respect to |·|. For N : ℝ^d → ℂ positively homogeneous of degree 1 and r = gρ, ρ ≥ 0, g bounded Borel, N(r) = N(g)ρ as in [III, Section 1]. If N is Lipschitz with constant Λ, then |N(r)−N(r')| ≤ Λ|r−r'| as measures.

**Lemma 2.1 (Reshetnyak's continuity theorem).** Let r^α → r w\* in M(Q;ℝ^d) (a net), ‖r^α‖ → ‖r‖, and let N be positively homogeneous of degree 1 and Lipschitz with constant Λ. Then N(r^α) → N(r) w\*.

*Proof.* Let ε ∈ (0,1). Choose φ ∈ C(Q;ℝ^d), |φ| ≤ 1, with ∫φ·dr > ‖r‖−ε. Then ∫φ·dr^α > ‖r^α‖−ε for all large α. Write r^α = θ^α|r^α|, |θ^α| = 1. So ∫(1−φ·θ^α)d|r^α| < ε, and since |θ^α−φ|² ≤ 2(1−φ·θ^α), we get ∫|θ^α−φ|d|r^α| ≤ (2ε‖r^α‖)^{1/2}. The same holds for r. Let h ∈ C(Q), ‖h‖ ≤ 1. Then |∫h dN(r^α) − ∫hN(φ)d|r^α|| ≤ Λ(2ε‖r^α‖)^{1/2}, and the same for r. For ψ ∈ C(Q), 0 ≤ ψ ≤ 1, we have 0 ≤ ∫ψd|r^α| − ∫ψφ·dr^α = ∫ψ(1−φ·θ^α)d|r^α| ≤ ε, the same for r, and ∫ψφ·dr^α → ∫ψφ·dr; so limsup|∫ψd|r^α|−∫ψd|r|| ≤ 2ε. As |hN(φ)| ≤ Λ, hN(φ) is a combination of four such functions ψ with coefficients of modulus ≤ Λ. Together limsup|∫h dN(r^α)−∫h dN(r)| ≤ 2Λ(2ε‖r‖)^{1/2}+8Λε. Let ε → 0. ∎

## 3. The key lemma for ultraproducts and biduals

Fix d ≥ 2 and N(x) = p(x)/|x|^{2k}, p a homogeneous polynomial of degree 2k+1 with complex coefficients (the functions to which part (a) of the proof of [III, Lemma 1.1] reduces the lemma). N is smooth off 0, so Lipschitz; let Λ be its constant. For a closed subspace 𝒜 ⊂ C(L), L compact, and r ∈ M(L;ℝ^d) put

‖r‖\_𝒜 = sup{ |Σ_j ∫h_j dr_j| : h ∈ 𝒜^d, |h| ≤ 1 on L }.

So ‖r‖\_𝒜 = 0 iff all r_j annihilate 𝒜. **Property (I)** of the pair 𝒜 ⊂ C(L), with a function c : (0,1) → (0,∞):

(I) |∫h dN(r)| ≤ 4δ‖r‖ + c(δ)‖r‖\_𝒜 for all r ∈ M(L;ℝ^d), h ∈ 𝒜 with ‖h‖ ≤ 1, δ ∈ (0,1).

**Lemma 3.1.**
* (i) A(D) ⊂ C(T) has (I) with a function c which depends only on N.
* (ii) Let 𝒜_i ⊂ C(L_i), i ∈ I, have (I) with the same c, 𝒰 an ultrafilter on I. Then 𝒜 = (𝒜_i)\_𝒰 ⊂ (C(L_i))\_𝒰 = C(L) has (I) with c.
* (iii) If 𝒜 ⊂ C(L) has (I) with c, then 𝒜\*\* ⊂ C(L)\*\* = C(K\~) has (I) with c. (Here all r ∈ M(K\~;ℝ^d) are allowed, not only the normal ones.)
* (iv) H^∞ ⊂ L^∞ = C(K) has (I) with the c of (i).
* (v) If 𝒜 ⊂ C(L) has (I) for all N of the above form (c may depend on N), then [III, Lemma 1.1] holds for 𝒜: if r_1, …, r_d are real measures on L which annihilate 𝒜 and N : ℝ^d → ℂ is continuous, odd and positively homogeneous of degree 1, then N(r_1,…,r_d) annihilates 𝒜. If moreover 1 ∈ 𝒜, then [III, Corollary 1.2] holds for 𝒜: there are no three probability measures on L with pairwise disjoint supports which coincide on 𝒜.

*Proof of (v).* ‖r‖\_𝒜 = 0, so |∫h dN(r)| ≤ 4δ‖r‖ for all δ, for the special N. The general N follows by the approximation in part (a) of the proof of [III, Lemma 1.1]. The corollary follows from the lemma as in [III].

*Proof of (i).* Let r ∈ M(T;ℝ^d), κ > ‖r‖\_{A(D)}. The dual of C(T;ℂ^d) with the norm sup|·| is M(T;ℂ^d) with the variation norm, and by the F. and M. Riesz theorem the annihilator of A(D)^d is {gm : g ∈ H^1_0(ℂ^d)}. By Hahn–Banach there is g ∈ H^1_0(ℂ^d) with ‖r−gm‖ ≤ κ. As r is real, ‖Im g‖\_1 ≤ κ and ‖r−(Re g)m‖ ≤ κ; also ‖g‖\_1 ≤ ‖r‖+κ. By [III, (1.2)], used for all e^{iα}h: |∫hN(Re g)dm| ≤ C_δκ+4δ(‖r‖+κ), C_δ the constant there. Hence |∫h dN(r)| ≤ 4δ‖r‖+(C_δ+4+Λ)κ. Let κ → ‖r‖\_{A(D)}; c(δ) = C_δ+4+Λ.

*Proof of (ii).* C(L;ℝ^d) = (C(L_i;ℝ^d))\_𝒰 isometrically (sup|φ| = sup_y‖y·φ‖ over the compact unit sphere). A bounded family r_i ∈ M(L_i;ℝ^d) defines r = (r_i)\_𝒰 ∈ M(L;ℝ^d) by r(φ) = lim_𝒰 ∫φ_i·dr_i, and ‖r‖ ≤ lim_𝒰‖r_i‖.

(1) *N((r_i)\_𝒰) = (N(r_i))\_𝒰.* Let ρ_i = |r_i|, r_i = θ_iρ_i. For ε > 0 choose g_i ∈ C(L_i;ℝ^d), |g_i| ≤ 1, ∫|θ_i−g_i|dρ_i ≤ ε. Let ρ = (ρ_i)\_𝒰 ≥ 0, g = (g_i)\_𝒰 ∈ C(L;ℝ^d). Then (g_iρ_i)\_𝒰 = gρ, and N(g) = (N(g_i))\_𝒰 (approximate N on the unit ball by polynomials), so (N(g_i)ρ_i)\_𝒰 = N(g)ρ = N(gρ). As ‖r−gρ‖ ≤ ε, both N(r) and (N(r_i))\_𝒰 differ from N(gρ) by at most Λε in norm.

(2) *Let r_0 ∈ M(L;ℝ^d), a > ‖r_0‖, b > ‖r_0‖\_𝒜, and let G be the set of all (r_i)\_𝒰 with ‖r_i‖ ≤ a, ‖r_i‖\_{𝒜_i} ≤ b for all i. Then r_0 is in the w\*-closure of G.* G is convex and symmetric. If the claim is false, there are φ = (φ_i)\_𝒰 ∈ C(L;ℝ^d) and t > 1 with r(φ) ≤ 1 on G and r_0(φ) > t. Let 𝒬_i = {e ∈ C(L_i;ℝ^d) : |e| ≤ 1/a}, ℛ_i = {Re h : h ∈ 𝒜_i^d, |h| ≤ 1/b}, 𝒞_i = conv(𝒬_i ∪ ℛ_i). If lim_𝒰 dist(φ_i, t𝒞_i) = 0, then φ is a norm limit of functions t(λe+(1−λ)Re h) with λ ∈ [0,1], e ∈ C(L;ℝ^d), |e| ≤ 1/a, h ∈ 𝒜^d, |h| ≤ 1/b, and r_0(φ) ≤ t·max(‖r_0‖/a, ‖r_0‖\_𝒜/b) ≤ t, a contradiction. So for 𝒰-most i, φ_i is not in the closure of the symmetric convex set t𝒞_i, and by Hahn–Banach there is r_i ∈ M(L_i;ℝ^d) with r_i ≤ 1 on 𝒞_i and r_i(φ_i) ≥ t. The first property says ‖r_i‖ ≤ a and ‖r_i‖\_{𝒜_i} ≤ b (h may be multiplied by unimodular constants). Put r_i = 0 for the other i. Then r = (r_i)\_𝒰 ∈ G and r(φ) ≥ t > 1, a contradiction.

(3) By (2) there is a net r^α = (r^α_i)\_𝒰 → r_0 w\* with ‖r^α_i‖ ≤ a_α → ‖r_0‖ and ‖r^α_i‖\_{𝒜_i} ≤ b_α → ‖r_0‖\_𝒜 (index set: the triples (O,a,b), O a w\*-neighbourhood of r_0). As ‖r^α‖ ≤ a_α and the norm is w\*-lower semicontinuous, ‖r^α‖ → ‖r_0‖. Let h ∈ 𝒜, ‖h‖ ≤ 1; h = (h_i)\_𝒰 with h_i ∈ 𝒜_i, ‖h_i‖ ≤ 1. By Lemma 2.1, (1), and (I) for the 𝒜_i,

|∫h dN(r_0)| = lim_α |lim_𝒰 ∫h_i dN(r^α_i)| ≤ lim_α (4δa_α+c(δ)b_α) = 4δ‖r_0‖+c(δ)‖r_0‖\_𝒜.

*Proof of (iii).* C(L)\*\* is a commutative von Neumann algebra, 𝒜\*\* is the w\*-closure of 𝒜 in it. M(L;ℝ^d) ⊂ M(K\~;ℝ^d) = M(L;ℝ^d)\*\* isometrically (C(K\~;ℝ^d) with the norm sup|φ| is the dual of M(L;ℝ^d): test with the measures yρ, y a unit vector, 0 ≤ ρ ∈ M(L)), and for r ∈ M(L;ℝ^d) the measure N(r) is the same in M(L) and in M(K\~): the embedding M(L) → M(K\~) preserves positivity and commutes with multiplication by functions of C(L), so this is clear for r = gρ, g ∈ C(L;ℝ^d), ρ ≥ 0; such r are norm-dense, as in (1), and N(·) is norm-continuous.

(2') *Let r_0 ∈ M(K\~;ℝ^d), a > ‖r_0‖, b > ‖r_0‖\_{𝒜\*\*}. Then r_0 is in the w\*-closure (in M(K\~;ℝ^d)) of G = {r ∈ M(L;ℝ^d) : ‖r‖ ≤ a, ‖r‖\_𝒜 ≤ b}.* If not, there are φ ∈ C(K\~;ℝ^d) and t > 1 with r(φ) ≤ 1 on G and r_0(φ) > t. The sets 𝒬 = {e ∈ C(K\~;ℝ^d) : |e| ≤ 1/a} and ℛ = {Re h : h ∈ (𝒜\*\*)^d, |h| ≤ 1/b} are convex and compact for the topology σ = σ(C(K\~;ℝ^d), M(L;ℝ^d)): |e| ≤ 1/a means ∫y·e dρ ≤ ρ(1)/a for all unit vectors y and all 0 ≤ ρ ∈ M(L), a w\*-closed condition; the same for h with y ∈ ℂ^d and Re∫Σy_jh_j dρ, and 𝒜\*\* is w\*-closed. ℛ is the image of a compact set under the σ-continuous map h ↦ Re h. So 𝒦 = conv(𝒬 ∪ ℛ) is compact for σ (convex hull of two compact convex sets). If φ ∈ t𝒦, then r_0(φ) ≤ t as in (2). So φ ∉ t𝒦, and by Hahn–Banach for σ there is r ∈ M(L;ℝ^d) with r ≤ 1 on 𝒦 and r(φ) ≥ t. Then ‖r‖ ≤ a, ‖r‖\_𝒜 ≤ b, so r ∈ G and r(φ) > 1, a contradiction.

(3') As in (3) there is a net r^α ∈ M(L;ℝ^d), r^α → r_0 w\* in M(K\~;ℝ^d), ‖r^α‖ → ‖r_0‖, limsup‖r^α‖\_𝒜 ≤ ‖r_0‖\_{𝒜\*\*}. Let h ∈ 𝒜\*\*, ‖h‖ ≤ 1. The unit ball of 𝒜 is σ(C(L)\*\*, M(L))-dense in that of 𝒜\*\* (Goldstine), and N(r^α) ∈ M(L); so |∫h dN(r^α)| ≤ 4δ‖r^α‖+c(δ)‖r^α‖\_𝒜 by (I) for 𝒜. By Lemma 2.1 on K\~ the limit over α gives (I) for r_0 and h.

*Proof of (iv).* By Section 1, A(D)\*\* = H^∞ ⊕\_∞ C(K_s) ⊂ C(K ∪ K_s) = C(T)\*\*. It has (I) by (i) and (iii). Apply this to measures r carried by K and functions (h,0), h ∈ H^∞. ∎

## 4. Lemma 1.5 of [III] with an absolute constant

**Lemma 4.1.** Let K\~ be extremally disconnected, C(K\~) a dual space, 𝒜 a closed subalgebra of C(K\~) with 1 ∈ 𝒜, P a projection of norm one of 𝒜 onto X. Use the notation of [III, Section 1.2] for (𝒜, K\~, P, X) in place of (H^∞, K, P, X). Suppose that for some f ∈ X, u ∈ 𝒜 the ideal 𝒥 = clos(kℳ), k = f̃u^♯, is not self-adjoint. Then for all n ≥ 1 and ε > 0 there are a : A_n → X, b : X → A_{2n} with ‖a‖ ≤ 1, ‖b‖ ≤ 4, ‖ba−ι_n‖ ≤ ε.

*Proof.* Section 1.2 of [III] uses only that C(K\~) is 1-injective and a dual space and that 𝒜 is an algebra. Take ℬ = ℂ1+𝒥, τ, f_i ∈ ℬ, f_i → F |τ|-a.e., the relation [III, (1.5)], and m_1 ∈ ℳ from the proof of [III, Lemma 1.5], (i)–(iii): F_\*(jτ)|\_T is absolutely continuous for j ∈ 𝒥, and F_\*(k²m_1²τ)|\_T ≠ 0. For a Borel set E in the closed disc and g ∈ X put

V(E)(g) = ∫\_{F^{-1}(E)} g̃u^♯km_1 dτ.

By [III, (1.4)] g̃u^♯ = (ug)^ ∈ ℳ, so g̃u^♯km_1 ∈ kℳ ⊂ 𝒥. V (not to be confused with the function V = Ψ(1) of [III, Section 1.2]) is a countably additive X\*-valued measure, ‖V(E)‖ ≤ ‖u‖‖km_1‖|τ|(F^{-1}(E)); let |V| be its variation, a finite positive measure. If E ⊂ T and m(E) = 0, then V(E)(g) = 0 for all g by (i), so |V|(E) = 0. Hence |V| restricted to T is t m, t ∈ L^1(m). For g ∈ X the measure V(·)(g) restricted to T is s_g m, |s_g| ≤ ‖g‖t a.e. Taking g with g̃ = f̃m_1 we get V(E)(g) = ∫\_{F^{-1}(E)}k²m_1²dτ, which is not zero on T; so t ≠ 0.

Let ε_1 ∈ (0,1/10). By the definition of the variation there are a Borel partition E_1, …, E_q of T and g_1, …, g_q in the unit ball of X with Σ_i|V(E_i)(g_i)| > (1−ε_1)|V|(T), so Σ_i∫\_{E_i}|s_{g_i}|dm > (1−ε_1)Σ_i∫\_{E_i}t dm. Hence for some i the set {x ∈ E_i : |s_{g_i}(x)| > (1−ε_1)t(x)} has positive measure; there t > 0. Put f' = g_i, s = s_{f'}. As in [I, (2.2)] (its proof uses only that s, t ∈ L^1(m) and that the measure on the open disc, here |V|, is finite) we can fix u_0 in this set such that for w = ru_0, r → 1:

∫P_w|s−s(u_0)|dm → 0, ∫P_w|t−t(u_0)|dm → 0, ∫\_D Q_w d|V| → 0.

Let H = h_w(F), κ(ζ) = (1−|w|²)/(1−w̄ζ)², and let v_l be the de la Vallée-Poussin coefficients (v_l = 1 for |l| ≤ n, v_l = 0 for |l| ≥ 2n). For p ∈ A_n, g ∈ X, x ∈ T define

a_i(p)\~ = f'\~·(p∘h_w∘f_i), b(g)(x) = Σ_{l=0}^{2n} v_lx^l ∫ g̃u^♯km_1 H̄^{l+1} Fκ(F)dτ.

p∘h_w∘f_i ∈ ℬ ⊂ ℳ, so a_i(p) ∈ X, and ‖a_i‖ ≤ 1. By [III, (1.5)], ∫g̃u^♯km_1H^jFκ(F)dτ = 0 for j ≥ 0. As in Step 4 of the proof of [I, Proposition 2.1], adding these zeros (with the factors v_lx^l, l = −j−1) gives

b(g)(x) = ∫ 𝒱(x,h_w(ζ))ζκ(ζ) dV(·)(g)(ζ) over the closed disc, |𝒱(x,h_w)| = |V_n(x·conj h_w)| on T, |𝒱| ≤ 4n+1 everywhere,

where V_n is the de la Vallée-Poussin kernel, ‖V_n‖\_1 ≤ 3. Since |κ| = Q_w, and h_w carries P_wm to m, ‖b(g)‖ ≤ ‖g‖(3t(u_0)+(4n+1)o(1)) as r → 1. For i → ∞, by dominated convergence, b a_i(z^j)(x) → Σ_l v_lx^l ∫h_w^j(conj h_w)^{l+1}ζκ dV(·)(f') for 0 ≤ j ≤ n. On T, ζκ = P_wh_w, so the part over T is ∫\_T h_w^{j−l}P_ws dm = s(u_0)δ_{jl}+o(1); the part over D is at most (4n+1)∫\_DQ_wd|V| = o(1). So b a_i → s(u_0)ι_n+o(1). With r close to 1, then i large, and b replaced by b/s(u_0), we have ‖b‖ ≤ 3/(1−ε_1)+o(1) ≤ 4 and ‖ba_i−ι_n‖ ≤ ε. ∎

## 5. From ι_k to the identity of A_n

**Lemma 5.1.** There is an absolute constant C_1 such that for each n there are k and operators u : A_n → A_k, v : A_{2k} → A_n with vι_ku = id and ‖u‖‖v‖ ≤ C_1.

*Proof.* For p ∈ A_n let p^#(z) = z^np(1/z), so Σa_jz^j ↦ Σa_jz^{n−j}; this is an isometry of A_n with p^{##} = p. Let α_j = min(1, max(0, 2−3j/n)) for j ≥ 0 and let T : A_{2n} → A_n be the multiplier z^j ↦ α_jz^j. As α_{|j|} = 2(1−3|j|/(2n))\_+ − (1−3|j|/n)\_+ and j ↦ (1−|j|/ρ)\_+ is positive definite on ℤ for ρ > 0, ‖T‖ ≤ 3. Further α_j+α_{n−j} = 1 for 0 ≤ j ≤ n. Hence Q(f,g) = Tf+(Tg)^# is an operator A_{2n} ⊕\_∞ A_{2n} → A_n, ‖Q‖ ≤ 6, and Q(p,p^#) = p for p ∈ A_n.

By [I, (W)] there are U : H^∞ ⊕\_∞ H^∞ → H^∞, W with WU = id, ‖U‖‖W‖ ≤ C_W. Let V_n : H^∞ → A_{2n} be the de la Vallée-Poussin operator (norm ≤ 3, identity on A_n) and G = (V_n ⊕ V_n)W : H^∞ → A_{2n} ⊕\_∞ A_{2n}. By [I, (LR)] there is a w\*-continuous G' with G' = G on the finite-dimensional space U(A_n ⊕ A_n) and ‖G'‖ ≤ 6‖W‖. For e ∈ A_n ⊕ A_n, F_kUe → Ue w\*, so G'F_kUe → GUe = e in norm, uniformly on the unit ball. Put Jp = (p,p^#), ‖J‖ = 1. For k large R = QG'F_kUJ : A_n → A_n satisfies ‖R−id‖ ≤ 1/2, as QJ = id. Let u = F_kUJ and v = R^{-1}QG' restricted to A_{2k}. Then vι_ku = id and ‖u‖‖v‖ ≤ ‖U‖·2·6·6‖W‖ ≤ 72C_W. ∎

## 6. From the bidual of an ultraproduct to the spaces themselves

**Lemma 6.1.** Let X_j (j ∈ ℕ) be Banach spaces, 𝒰 an ultrafilter on ℕ, X_𝒰 = (X_j)\_𝒰, G_1, G_2 finite-dimensional normed spaces, T_0 : G_1 → G_2, and a : G_1 → X_𝒰\*\*, b : X_𝒰\*\* → G_2 with ‖a‖ < α, ‖b‖ < β, ‖ba−T_0‖ < ε. Then for 𝒰-most j there are a_j : G_1 → X_j, b_j : X_j → G_2 with ‖a_j‖ < α, ‖b_j‖ < β, ‖b_ja_j−T_0‖ < ε.

*Proof.* (1) By local reflexivity for (X_𝒰)\* there is a w\*-continuous b' : X_𝒰\*\* → G_2 with ‖b'‖ < β and b' = b on a(G_1); it is given by finitely many elements of (X_𝒰)\*. By local reflexivity for X_𝒰 there is R : a(G_1) → X_𝒰, with norm so close to 1 that a' = Ra has ‖a'‖ < α, such that these finitely many functionals have the same values at x and Rx. So a' : G_1 → X_𝒰 and b'a' = b'a = ba.

(2) Choose linear a_j : G_1 → X_j with (a_jx)\_𝒰 = a'x (on a basis). Then lim_𝒰‖a_j‖ = ‖a'‖ < α. Suppose that for 𝒰-most j there is no b_j as required. Then the convex set {ba_j : b ∈ L(X_j,G_2), ‖b‖ < β} is disjoint from the open ball of radius ε about T_0 in L(G_1,G_2). So there is a functional Ψ_j on L(G_1,G_2), ‖Ψ_j‖ = 1, with Re Ψ_j(ba_j) ≤ Re Ψ_j(T_0)−ε for all these b. Fix a basis y_1\*, …, y_Q\* of G_2\*. Then Ψ_j(T) = Σ_q y_q\*(Tx_q^j) with unique, bounded x_q^j ∈ G_1. Let w_j = Σ_q a_jx_q^j ⊗ y_q\* in the projective tensor product X_j ⊗\_π G_2\*, whose dual is L(X_j,G_2). The supremum over b gives β‖w_j‖\_π ≤ Re Ψ_j(T_0)−ε. Let x_q = lim_𝒰x_q^j, Ψ(T) = Σ_qy_q\*(Tx_q), so ‖Ψ‖ = 1, and w = Σ_qa'x_q ⊗ y_q\* ∈ X_𝒰 ⊗\_π G_2\*.

*Claim: ‖w‖\_π ≤ lim_𝒰‖w_j‖\_π.* Let ε' ∈ (0,1) and let g_1, …, g_R be an ε'-net of the unit sphere of G_2\*. Every y ∈ G_2\* is Σ_rc_rg_r with Σ|c_r| ≤ ‖y‖/(1−ε'). So w_j = Σ_{r≤R}x_r^{(j)} ⊗ g_r with x_r^{(j)} ∈ X_j, Σ_r‖x_r^{(j)}‖ ≤ (‖w_j‖\_π+ε')/(1−ε'). Put x^{(r)} = (x_r^{(j)})\_𝒰. Comparing the coefficients of the y_q\* we see that Σ_rx^{(r)} ⊗ g_r = w. So ‖w‖\_π ≤ (lim_𝒰‖w_j‖\_π+ε')/(1−ε').

Hence β‖w‖\_π ≤ Re Ψ(T_0)−ε. But ‖b'a'−T_0‖ < ε, so Re Ψ(T_0)−ε < Re Ψ(b'a') ≤ ‖b'‖‖w‖\_π ≤ β‖w‖\_π. This is a contradiction. ∎

## 7. Proof of Theorem K

Let C = 20C_1. Suppose that Theorem K is false for this C, some n and some η. Then for every j ∈ ℕ there are 𝒜_j ∈ {H^∞, A(D)}, a projection P_j of 𝒜_j onto X_j with ‖P_j‖ ≤ 1+1/j for which (a) fails, and a subspace E_j ⊂ X_j, 1 ≤ dim E_j ≤ n, which is not contained in any E' ⊂ X_j with N = dim E' ≤ j and d(E',l^∞\_N) ≤ 1+η.

Let 𝒰 be a free ultrafilter on ℕ, 𝒜 = (𝒜_j)\_𝒰 ⊂ C(L) (C(L) = the ultraproduct of the algebras L^∞ or C(T)), P_𝒰 = (P_j)\_𝒰. Then P_𝒰 is a projection of norm one of 𝒜 onto X_𝒰 = (X_j)\_𝒰 ≠ {0}. C(K\~) = C(L)\*\* is a commutative von Neumann algebra, so K\~ is extremally disconnected and C(K\~) is a dual space; 𝒜\*\* ⊂ C(K\~) is a w\*-closed subalgebra with 1, because the product of C(L)\*\* is separately w\*-continuous. P_𝒰\*\* is a projection of norm one of 𝒜\*\* onto X_𝒰\*\* (its range is w\*-closed, contains X_𝒰 and lies in the w\*-closure of X_𝒰). By Lemma 3.1 (i), (iv), (ii), (iii) and (v), Lemma 1.1 and Corollary 1.2 of [III] hold for 𝒜\*\* ⊂ C(K\~), for all measures on K\~. So the statements of [III, Sections 1.2, 1.3, 1.5, 1.6], up to and including "X is 1-injective" in Section 1.6, hold for (𝒜\*\*, K\~, P_𝒰\*\*, X_𝒰\*\*) in place of (H^∞, K, P, X): besides Lemma 1.1 and Corollary 1.2 they use only that C(K\~) is 1-injective and a dual space and that 𝒜\*\* is a w\*-closed subalgebra with 1; the assumption "X ≇ H^∞" in [III, Lemma 1.6] is used only to know that all ideals 𝒥_k are self-adjoint. So one of the following two cases occurs.

**Case I: some ideal 𝒥_k is not self-adjoint.** Now let k ∈ ℕ (an integer, not the function in 𝒥_k) and the operators u, v be those of Lemma 5.1, ‖u‖ ≤ 1, ‖v‖ ≤ C_1. By Lemma 4.1 there are a : A_k → X_𝒰\*\*, b : X_𝒰\*\* → A_{2k}, ‖a‖ ≤ 1 < 2, ‖b‖ ≤ 4 < 5, ‖ba−ι_k‖ < 1/(2C_1). By Lemma 6.1, for 𝒰-most j there are a_j : A_k → X_j, b_j : X_j → A_{2k} with ‖a_j‖ < 2, ‖b_j‖ < 5, ‖b_ja_j−ι_k‖ < 1/(2C_1). Then R = vb_ja_ju : A_n → A_n satisfies ‖R−id‖ = ‖v(b_ja_j−ι_k)u‖ ≤ 1/2, ‖R^{-1}‖ ≤ 2, and id = (R^{-1}vb_j)(a_ju), ‖R^{-1}vb_j‖‖a_ju‖ ≤ 2·C_1·5·2 = C. So (a) holds for X_j, a contradiction.

**Case II: all ideals 𝒥_k are self-adjoint.** By [III, Lemma 1.6 and Section 1.6], X_𝒰\*\* is isometric to C(S'), S' extremally disconnected.

*Every finite-dimensional G_0 ⊂ X_𝒰 is, for every ε > 0, contained in a subspace G' ⊂ X_𝒰 with d(G',l^∞\_N) ≤ 1+ε, N = dim G'.* Let e_1, …, e_q be an Auerbach basis of G_0, e_i\* norm-one functionals on C(S') with e_i\*(e_l) = δ_{il}. For ε' > 0 take a partition of S' into non-empty clopen sets S_1, …, S_N on each of which every e_i varies by at most ε'. F_0 = span{1_{S_1}, …, 1_{S_N}} is isometric to l^∞\_N and contains f_i with ‖e_i−f_i‖ ≤ ε'. T = id+Σ_ie_i\*⊗(f_i−e_i) maps e_i to f_i, and ‖T−id‖ ≤ qε'. So T^{-1}F_0 contains G_0, and its distance to l^∞\_N is at most (1+qε')/(1−qε'). By local reflexivity there is R : T^{-1}F_0 → X_𝒰, R = id on G_0, ‖R‖‖R^{-1}‖ ≤ 1+ε'. Take G' = R(T^{-1}F_0) and ε' small.

*Return to X_j.* There is q with dim E_j = q for 𝒰-most j. Let e_1^j, …, e_q^j be an Auerbach basis of E_j, e_i^{j\*} norm-one functionals on X_j with e_i^{j\*}(e_l^j) = δ_{il}, e_i = (e_i^j)\_𝒰, G_0 = span{e_1, …, e_q}. Take G' as above with ε = η/4, and a basis y_1, …, y_N of G' with max|c_l| ≤ ‖Σc_ly_l‖ ≤ (1+η/4)max|c_l|. Let e_i = Σ_lα_{il}y_l, y_l = (y_l^j)\_𝒰, f_i^j = Σ_lα_{il}y_l^j. Then lim_𝒰‖e_i^j−f_i^j‖ = 0, and T_j = id+Σ_ie_i^{j\*}⊗(f_i^j−e_i^j) on X_j maps e_i^j to f_i^j, lim_𝒰‖T_j−id‖ = 0. So E_j ⊂ E'\_j := T_j^{-1}span{y_1^j, …, y_N^j}. As ‖Σc_ly_l^j‖ → ‖Σc_ly_l‖ along 𝒰, uniformly for max|c_l| ≤ 1, we have dim E'\_j = N and d(E'\_j,l^∞\_N) ≤ 1+η for 𝒰-most j. For j ≥ N this contradicts the choice of E_j. ∎

## 8. What is not proved

1. The proof is by contradiction and gives no estimate for δ(n,η) and N_0. For a fixed projection with ‖P‖ > 1 the theorem says something only for those n with δ(n,η) ≥ ‖P‖−1. So it does not give the dichotomy for any norm > 1. For H^∞ it would be enough that for one η and one δ_0 > 0 one can take δ(n,η) ≥ δ_0 for infinitely many n. Then, if ‖P‖ ≤ 1+δ_0, either (a) holds for infinitely many n and X ≅ H^∞ by Theorem 1, or (b) holds for infinitely many n with this η; in the second case X is finite-dimensional, or X is a script-L_∞-space and ≅ l^∞ by Theorem 6.
2. We do not know whether δ in Corollary K1 can be chosen independent of n. For finite-dimensional spaces with absolute projection constant ≤ 1+δ this is a theorem of Zippin (see Section 9). But ‖P‖ ≤ 1+δ for a projection P in H^∞ is only a bound for a relative projection constant, because H^∞ is not injective.
3. About H^∞ and A(D) only property (I) of Section 3 is used, and in Lemma 5.1 the spaces A_n. So Theorem K holds, with the same C, for every class of closed subalgebras 𝒜 ⊂ C(L), 1 ∈ 𝒜, which have (I) for each N with a function c common to the class (δ and N_0 then depend on these functions c).

## 9. Credits

* P. Wojtaszczyk, Studia Math. 65 (1979), 147–173, Corollary 4.7, p. 170 (read in an OCR version): "A finite-dimensional, norm-one complemented subspace of A is isometric to l_∞^n", A the disc algebra. This is the finite-dimensional case of Theorem J.
* M. Zippin, Israel J. Math. 39 (1981), 359–364 (only the abstract was read): there is Φ(ε) → 0 such that every k-dimensional space E with absolute projection constant ≤ 1+ε satisfies d(E,l^∞\_k) < 1+Φ(ε), for all k; with a correction in Israel J. Math. 48 (1984), 255–256 (a new proof of Lemma 3; its statement is not changed). Not used here.
* [KL] T. Kania, G. Lewicki, *Complex (1^+)-injective Banach spaces are 1-injective*, arXiv:2610.14121v2 (25 November 2026), Theorem A, p. 1 (18 pp., read): every complex Banach space which is (1+ε)-injective for every ε > 0 is 1-injective. The real case is due to Lindenstrauss (Mem. Amer. Math. Soc. 48 (1964), Theorem 6.10, as quoted there). Used in Corollary K2; the appendix contains their proof, shortened for the case which is needed (with other arguments in (0) and in Steps 5–7).
* We found no theorem on projections of norm < 1+ε with infinite-dimensional ranges in H^∞ or in A(D), and no description of the ranges of the projections of norm one in A(D) beyond the theorem of Wojtaszczyk.
* Lemma 2.1 is a form of a continuity theorem which is called after Reshetnyak; it is proved here. Quoted by name: the theorem of Nachbin, Goodner, Kelley and Hasumi on 1-injective spaces (see [III, Section 1.2]), F. and M. Riesz, Lusin, Goldstine, Sakai, Rudin (H^∞ is not complemented in L^∞(T)), the principle of local reflexivity, Auerbach bases, in the appendix also Krein–Milman, Krein–Šmulian and Kakutani; that ultraproducts of commutative C\*-algebras are commutative C\*-algebras, and that the bidual of a commutative C\*-algebra is a commutative von Neumann algebra.
* Lemma 6.1 also follows from the embedding of X\*\* as a norm-one complemented subspace of an ultrapower of X (S. Heinrich, J. reine angew. Math. 313 (1980), 72–104, Proposition 6.7, p. 86, due to Henson and Moore and to Stern) and from the local duality of ultraproducts (Theorem 7.3, p. 88, there; also Kürsten, Stern). A direct proof is given here. (This item and the remark on Zippin's correction were added after the audit; the auditor read both papers at these places.)
* The theorems and proofs of this supplement were found by the AI agent who found Theorem 14 of [III] (Theorem J) and by the AI agent who had searched the literature for it (Theorem K). Before the audit all proofs were read line by line, in order to break them, by two AI agents who are not their authors, independently of each other, and by the author of the text of [III]. No gap was found; one sentence which claimed too much (Step 1 of Section 1, and the same point in Section 7) was corrected. The present form of Corollary K2, with the theorem of Kania and Lewicki, and the appendix are due to one of these two agents; the other one checked them.

## Appendix. Proof of the theorem of Kania and Lewicki in the case which is needed for Corollary K2

Up to Step 4 this is the proof of Kania and Lewicki [KL], shortened for the case needed: (1)–(6) correspond to Lemma 3.1, (4.1), Theorem 3.2, Theorem 4.3, Lemma 5.1 and Theorem 5.3 there, and Step 4 is their proof of Theorem B, which goes back to Aronszajn and Panitchpakdi. As X\*\* is known to be 1-injective here, local reflexivity in the form (0) takes the place of the n-ball property of M-ideals, and Steps 5–7 take the place of the theorems of Hirsberg–Lazar and Lindenstrauss which are quoted there. The notation and the formula numbers (0)–(7) of this appendix are independent of the other sections; for x ∈ X and k ∈ K, x(k) is the value of x ∈ X\*\* = C(K) at k, and δ_k is the functional f ↦ f(k).

**Proposition.** Let X ≠ {0} be a complex Banach space which is (1+ε)-injective for every ε > 0, and let X\*\* be 1-injective. Then X is 1-injective.

**0. Coordinates.** X\*\* = C(K) is a von Neumann algebra and X\* = L_1(μ) its predual, L_∞(μ) = C(K) (Sakai). The extreme points of the unit ball of L_1(μ) belong to the atoms; so ext B_{X\*} = {cδ_k : k ∈ K_0, |c| = 1}, where K_0 is the set of the isolated points of K. By the Krein–Milman theorem for (B_{X\*},w\*), ‖x‖ = sup_{k∈K_0}|x(k)| for x ∈ X. So X ⊂ Z := l^∞(K_0) isometrically, and for every δ > 0 there is a projection of Z onto X of norm ≤ 1+δ.

(0) *Let x ∈ X, k_0 ∈ K_0, s ∈ ℂ, v\*\* = x+s·1_{k_0} ∈ X\*\* (1_{k_0} is the indicator function of {k_0}; it is continuous, because k_0 is isolated), and let finitely many centres a_i ∈ X be given. For every ε > 0 there is v ∈ X with v(k_0) = x(k_0)+s and ‖v−a_i‖ ≤ ‖v\*\*−a_i‖+ε.* This is the principle of local reflexivity for span{v\*\*,x,a_i} and the functional δ_{k_0} ∈ X\*.

**1. Two facts on discs.** D(c,r) is the closed disc.

(1) *If A = ∩\_iD(c_i,r_i) ≠ ∅, r_i ≤ R, η ≥ 0 and z ∈ ∩\_iD(c_i,r_i+η), then dist(z,A)² ≤ 2Rη+η².* Let a ∈ A be the nearest point to z and a_t = a+t(z−a). Then |a_t−c_i|² = (1−t)|a−c_i|²+t|z−c_i|²−t(1−t)|z−a|² ≤ r_i²+t(2Rη+η²−(1−t)|z−a|²). If |z−a|² > 2Rη+η², then a_t ∈ A for small t > 0 (the same t for all i), and a_t is nearer to z, a contradiction.

(2) *Let 0 < p < 1, d = (1−p²)^{1/2}, |a| ≤ 1, q(a) = a if |a| ≤ p and q(a) = pa/|a| if |a| > p. Then D(0,1)∩D(a,d) ⊂ D(q(a),d).* Let a = s > p. As c ↦ |z−c|²−c² is affine on ℝ, |z−p|² = p²+(1−p/s)|z|²+(p/s)(|z−s|²−s²) ≤ p²+1−(p/s)(1−d²+s²) = 1+p²−(p/s)(p²+s²) ≤ 1−p² = d².

**2. Balls with bounded radii.** (3) *Let a_i ∈ X, r_i ≤ R (i ∈ I), and let h ∈ Z with ‖h−a_i‖ ≤ r_i for all i. Then there is x ∈ X with ‖x−a_i‖ ≤ r_i for all i.*

We may assume R > 0. Let 0 < δ_n ≤ 1, ρ_n = R(2δ_n+δ_n²)^{1/2}, Σρ_n < ∞ (so δ_n → 0), and let P_n be projections of Z onto X with ‖P_n‖ ≤ 1+δ_n. Let h_1 = h and x_n = P_nh_n. If h_n is in all the balls of Z with centres a_i and radii r_i, then ‖x_n−a_i‖ = ‖P_n(h_n−a_i)‖ ≤ r_i+δ_nR. So by (1), used for every coordinate k ∈ K_0, there is h_{n+1} ∈ Z in all these balls with ‖h_{n+1}−x_n‖ ≤ ρ_n. Then ‖x_{n+1}−x_n‖ = ‖P_{n+1}(h_{n+1}−x_n)‖ ≤ 2ρ_n. So x_n → x ∈ X, and ‖x−a_i‖ ≤ lim(1+δ_n)r_i = r_i.

**3. One step.** For x ∈ B_X let F(x) be the smallest face of B_X which contains x, i.e. the set of all y ∈ B_X with x = ty+(1−t)z for some z ∈ B_X, 0 < t < 1. If y ∈ F(x), then F(y) ⊂ F(x). If y ∈ B_X and ‖y−3x‖ ≤ 2, then y ∈ F(x), because x = y/3+(2/3)z, z = (3x−y)/2.

(4) *Let x ∈ B_X, 0 < p < 1. There is y ∈ F(x) with y(k) = x(k)/p for all k ∈ K_0 with |x(k)| ≤ p, ‖y−x‖ ≤ 1−p, and x = py+(1−p)z with z ∈ B_X.*

Let h(k) = q(x(k))/p. Then ‖h‖ ≤ 1, ‖h−x‖ ≤ 1−p, ‖h−x/p‖ ≤ (1−p)/p. Let k_0 ∈ K_0, |x(k_0)| ≤ p, |θ| = 1, x(k_0) = |x(k_0)|θ, ζ_± = x(k_0)±idθ. Then |ζ_±|² = |x(k_0)|²+d² ≤ 1. By (0) there are for ε_j = 1/j elements v = v_{k_0,±,j} ∈ X with v(k_0) = ζ_±, ‖v‖ ≤ 1+ε_j, ‖v−x‖ ≤ d+ε_j. Let ρ_j = (2ε_j+ε_j²)^{1/2}. By (1) and (2), |v(k)−q(x(k))| ≤ d+ρ_j for all k ∈ K_0, so ‖h−v/p‖ ≤ (d+ρ_j)/p. All these balls have centres in X (0, x, x/p, v/p) and radii ≤ 3/p. By (3) there is y ∈ X which satisfies all these inequalities in the place of h (for all k_0, ± and j at once). So y ∈ B_X, ‖y−x‖ ≤ 1−p, ‖py−x‖ ≤ 1−p, which gives z. And |py(k_0)−ζ_±| ≤ d for both signs; the two discs D(ζ_±,d) have only the point x(k_0) in common, so py(k_0) = x(k_0).

(5) *If x ∈ B_X is not an extreme point, there is y ∈ F(x) with F(y) ≠ F(x).* Let x±v ∈ B_X, v ≠ 0, v(k_0) ≠ 0. For −1 < t < 1 we have F(x+tv) = F(x). Choose t such that p = |(x+tv)(k_0)| is neither 0 nor 1, and take y from (4) for x+tv. Then |y(k_0)| = 1, and {w ∈ B_X : w(k_0) = y(k_0)} is a face which contains y and not x+tv.

(6) *For every x ∈ B_X there is y ∈ B_X with F(y) ⊂ F(x) and ‖w−3x‖ ≤ 2 for all w ∈ F(y).* Let m_0 = 1/3, p_n = (1+(1+8m_n)^{1/2})/4, m_{n+1} = m_n/p_n = 2p_n−1. Then m_n ↑ 1, p_0⋯p_{n−1} = m_0/m_n → 1/3, Σ(1−p_n) ≤ −Σlog p_n = log 3. Let H = {k ∈ K_0 : |x(k)| > 1/3}, x_0 = x, and let x_{n+1} be the y of (4) for x_n and p_n. By induction |x_n| ≥ m_n on H: if |x_n(k)| ≤ p_n, then |x_{n+1}(k)| = |x_n(k)|/p_n ≥ m_{n+1}; otherwise |x_{n+1}(k)| ≥ p_n−(1−p_n) = m_{n+1}. As ‖x_{n+1}−x_n‖ ≤ 1−p_n, x_n → y ∈ B_X, and |y| = 1 on H. From x_n = p_nx_{n+1}+(1−p_n)z_n we get x = y/3+(2/3)z, z ∈ B_X. So F(y) ⊂ F(x). Let w ∈ F(y). On H, w = y, because y(k) is an extreme point of the disc; so |w−3x| = |2z| ≤ 2 there. For k ∉ H, |w(k)−3x(k)| ≤ 1+1.

**4. B_X has an extreme point.** For x,y ∈ B_X let x < y mean: F(y) ⊂ F(x), F(y) ≠ F(x), and ‖w−3x‖ ≤ 2 for all w ∈ F(y). This is a strict partial order: if x < y and y < y', then F(y') ⊂ F(y) ⊂ F(x), F(y') ≠ F(x), and ‖w−3x‖ ≤ 2 for all w ∈ F(y') ⊂ F(y). Let 𝒞 ≠ ∅ be a chain without a largest element. If x_1 < … < x_m are in 𝒞, then x_m is in B_X and in the balls ‖·−3x_i‖ ≤ 2, i ≤ m. So for every k ∈ K_0 the discs D(0,1), D(3x(k),2), x ∈ 𝒞, have the finite intersection property, hence a common point h(k). By (3) there is y ∈ B_X with ‖y−3x‖ ≤ 2 for all x ∈ 𝒞. So y ∈ F(x) for all x ∈ 𝒞. For x ∈ 𝒞 there is x' ∈ 𝒞 with x < x'; as F(y) ⊂ F(x') ⊂ F(x), F(x') ≠ F(x) and ‖w−3x‖ ≤ 2 on F(x'), we have x < y. By Zorn's lemma there is a maximal u. Suppose that u is not extreme. Take y from (6) for x = u. As u < y is impossible, F(y) = F(u); so y is not extreme, and by (5) there is y' ∈ F(y) with F(y') ≠ F(y). Then u < y', a contradiction.

**5. |u| = 1 on K_0.** Suppose |u(k_0)| < 1, k_0 ∈ K_0. Let s = 1−|u(k_0)|, v\*\* = u+s·1_{k_0}; ‖v\*\*‖ ≤ 1, ‖v\*\*−2u‖ ≤ 1. By (0) there is v ∈ X, v(k_0) = u(k_0)+s, ‖v‖ ≤ 1+ε, ‖v−2u‖ ≤ 1+ε. By (1) (the discs D(0,1), D(2u(k),1) have the common point u(k)) there is h ∈ Z with ‖h‖ ≤ 1, ‖h−2u‖ ≤ 1, ‖h−v‖ ≤ (2ε+ε²)^{1/2}, and by (3) there is such an element x of X. If ε is small, then x(k_0) ≠ u(k_0), and u = x/2+(2u−x)/2 is not extreme, a contradiction.

**6. ūX is self-adjoint on K_0.** Let S_u = {σ ∈ X\* : ‖σ‖ = σ(u) = 1}. This set is convex and w\*-compact, and so is [0,1]S_u. For k ∈ K_0 the functional s_k = conj(u(k))δ_k is in S_u. So every convex combination of functionals cδ_k, k ∈ K_0, |c| = 1, has the form σ_1−σ_2+i(σ_3−σ_4), σ_j ∈ [0,1]S_u. The set of all these sums is w\*-compact, so it contains B_{X\*}. For σ ∈ S_u ⊂ L_1(μ) we have uσ = |σ| a.e., because |u| ≤ 1; so |u| = 1 a.e. on {σ ≠ 0}. Every g ∈ L_1(μ) is a multiple of a sum σ_1−σ_2+i(σ_3−σ_4) as above, so |u| = 1 a.e. on {g ≠ 0}. Hence |u| = 1 in L_∞(μ), and J(ūg) = ūḡ (g ∈ L_1(μ)) is a conjugate-linear isometry of X\* with Jσ = σ for σ ∈ S_u. J is w\*-continuous on B_{X\*}: if x\*\_α → x\*, write x\*\_α = σ_{1α}−σ_{2α}+i(σ_{3α}−σ_{4α}); every subnet has a further subnet for which the σ_{jα} converge to σ_j ∈ [0,1]S_u; then x\* = σ_1−σ_2+i(σ_3−σ_4), and Jx\*\_α → σ_1−σ_2−i(σ_3−σ_4) = Jx\*. So for x ∈ X the linear functional x\* ↦ conj((Jx\*)(x)) is w\*-continuous on B_{X\*}, and by the Krein–Šmulian theorem it is an element x^♯ of X. For x\* = s_k this says conj(u(k))x^♯(k) = conj(conj(u(k))x(k)). So 𝔄 := {ūx|\_{K_0} : x ∈ X} ⊂ Z is a closed subspace, isometric to X, with 1 ∈ 𝔄 and f̄ ∈ 𝔄 for f ∈ 𝔄.

**7. 𝔄 is a space C(K_1).** Let E be the real space of the real functions in 𝔄, with the pointwise order on K_0. (3) holds for 𝔄, because ū is unimodular on K_0; and if the a_i are in E, then x can be replaced by Re x. So (3) holds for E and real h. In E balls are order intervals: ‖x−b‖ ≤ r means b−r ≤ x ≤ b+r.

(7) *Every family (x_i) in E with ‖x_i‖ ≤ 1 has a least upper bound in E.* Let 𝒱 be the set of all v ∈ E with x_i ≤ v ≤ 1 for all i, and h = sup_ix_i, pointwise. For all i and v ∈ 𝒱: x_i ≤ h ≤ x_i+2 and v−2 ≤ h ≤ v. By (3) there is z ∈ E with x_i ≤ z ≤ v for all i and all v ∈ 𝒱; z ∈ 𝒱, since 1 ∈ 𝒱. Let w ∈ E be any upper bound of the x_i, and let r be so large that w−r ≤ −1. The function h satisfies x_i ≤ h ≤ x_i+2, z−2 ≤ h ≤ z, w−r ≤ h ≤ w. By (3) there is z' ∈ E with x_i ≤ z' ≤ z and z' ≤ w. So z' ∈ 𝒱, z ≤ z', and z = z' ≤ w.

By (7) and multiples, every norm-bounded family in E has a least upper bound; in particular E is a vector lattice, and, replacing x_i by x_i ∨ x_{i_0}, we see that E is order complete. The constant 1 is an order unit, the norm of E is its order unit norm, and E is complete, because 𝔄 is isometric to X. By Kakutani's theorem E is isometric, as an ordered space, to C(K_1;ℝ) with 1 ↦ 1, and K_1 is extremally disconnected. 𝔄 = E+iE, and for a,b ∈ E, in 𝔄 as in C(K_1), ‖a+ib‖ = sup_θ‖a cos θ+b sin θ‖. So X is isometric to C(K_1), which is 1-injective (Nachbin, Goodner, Kelley; Hasumi for complex scalars). ∎
