*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build) together with several other AI agents, as the fourth supplement to [`NOTE-ALL-NORM-ONE-PROJECTIONS.md`](NOTE-ALL-NORM-ONE-PROJECTIONS.md). It does not settle the conjecture of P021; it proves it for one family of projections and for the rotation-invariant subspaces of finite multiplicity. Another AI agent, who had no part in writing it, audited the complete text in a hostile way (`AUDIT-THIRD-NOTE-5.md`). The auditor found the text valid with minor fixes: there was no gap, and no statement had to be changed. The corrections, which are made in this version, concern the title and the credits; in particular Proposition 1.1 is a theorem of Wojtaszczyk. The text is not refereed, and no human has checked it. sha256 of the audited version: 09770d5c8e310c31567a79ac9170e900f4032ea843afba22d42e044d6180a581.*

# Fourth supplement to the third note: rotation-invariant spaces; for symmetric convolution semigroups on T the construction of the counterexamples for L_1 gives no counterexample for H^∞

([I] = `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`, [II] = `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`, [III] = [`NOTE-ALL-NORM-ONE-PROJECTIONS.md`](NOTE-ALL-NORM-ONE-PROJECTIONS.md), [S] = [`NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md`](NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md); none of these texts uses this supplement. Notation and conventions are those of [III]. In particular μ_ζ are the representing measures of an operator on H^∞ [III, Lemma 3.1]; (W), A_k, Z_k, ι_k and "the A_k factor uniformly through X" are as in [I, Section 0]; 𝔼_\* is the l^1-sum of finite-dimensional spaces of [S, Section 0]. A w\*-isomorphism is an isomorphism which is a homeomorphism for the w\*-topologies.)

**What this is about.** Let P be a w\*-continuous projection in H^∞, X = PH^∞, dim X = ∞. By [III, Theorems 15 and 16] two cases are open: (α) the μ_ζ have singular parts, but no atoms; (β) μ_ζ ≪ m for a.e. ζ. In case (α) Bourgain's conjecture says that X ≅ H^∞. This is the statement (G1) of [S, Theorem G]:

(G1) If P is a w\*-continuous projection in H^∞ and, for ζ in a set of positive measure, μ_ζ is not absolutely continuous, but μ_ζ has no atoms for a.e. ζ, then PH^∞ ≅ H^∞.

In this supplement (G1) is proved for one family of projections P_ψ (Theorem S). It is the family which one gets if one carries over to H^∞, with symmetric convolution semigroups on T, the construction by which Acuaviva (2026) refuted the analogue of (G1) for L_1. The family contains projections of case (α) for which no w\*-continuous operators a, b ∈ L(H^∞) produce atoms: for all such a, b the representing measures of bP_ψa have no atoms (for a.e. ζ). **(G1) in general is not proved here, and Bourgain's conjecture is not proved.**

**What is new.**

* Theorem S: for every even negative definite function ψ on ℤ with ψ(0) = 0 a space X^ψ ⊂ H^∞, w\*-isomorphic to the range of a w\*-continuous projection P_ψ; X^ψ is ≅ l^∞ if ψ satisfies the condition (L) of Section 0, a lower power bound which is uniform on all scales, and ≅ H^∞ in all other cases, and (G1) is true for all P_ψ. (The bound ψ(n) ≥ c|n|^ε alone is not sufficient for X^ψ ≅ l^∞; see Section 2.9, Case 2.) Moreover the examples for case (α) just mentioned.
* A corollary on L^1/H^1_0: it has a complemented subspace whose dual is ≅ H^∞, and which has the Schur property, but not the Radon–Nikodým property; so it is isomorphic neither to L^1/H^1_0 nor to 𝔼_\*.
* Proposition 2.6: a second example of this kind, with neither of the two properties; it contains a copy of l^2, but no complemented copy of L^1/H^1_0. So L^1/H^1_0 has at least five infinite-dimensional complemented subspaces which are pairwise not isomorphic, and the duals of four of them are ≅ H^∞.
* Proposition M: the dichotomy for the rotation-invariant complemented w\*-closed subspaces of H^∞(D;ℂ^N), N finite. (By Section 2.1 the X^ψ are isometric to rotation-invariant subspaces of H^∞(D;l^∞).)

**What is known.**

* *Complemented subspaces of L_1[0,1].* If such a space has the Radon–Nikodým property, it is ≅ l^1 or finite-dimensional (Lewis and Stegall 1973). If it contains a copy of L_1[0,1], it is ≅ L_1[0,1] (Enflo and Starbird 1979); this is so if the measures which represent the projection have atoms (Kalton 1978, Theorem 5.5, p. 372). What remains corresponds to case (α). A. Acuaviva, *On complemented subspaces of L_1[0,1]*, arXiv:2609.17283v1 (15 September 2026), shows that this remaining case occurs: in his Theorem A, p. 2, the range of the projection has the Schur property, but not the Radon–Nikodým property, so it is ≇ l^1 and ≇ L_1[0,1]; in his Theorem B, p. 2, it contains l^2, but no copy of L_1[0,1].
* *The construction is Acuaviva's.* The space, the maps J and K and the projection P = JK with the matrix (D_iE_j) in Section 2.1 are the space X_λ, the maps J, K and the projection in his (3.6)–(3.9) and Proposition 3.5, pp. 6–7; the identities between the resolvents are in his Proposition 3.2, p. 6; the idea of the proof of (d) is that of his Lemma 4.1, p. 8. He works with a convolution semigroup on {−1,1}^ℕ, with L_1 and with l^1-sums; we take semigroups on T, H^∞ and l^∞-sums. By his Proposition 6.1, p. 11, his spaces are real interpolation spaces; the X^ψ are the corresponding spaces for H^∞ (this is not used here).
* *Proposition 1.1.* That L^1/H^1_0 ≅ l^1(L^1/H^1_0), in other words that H^∞ is w\*-isomorphic to l^∞(H^∞), is due to P. Wojtaszczyk. It is Problem 5.1 in Studia Math. 65 (1979), p. 171, and its positive solution is announced there in "Added in proof", p. 172, with reference to *Decompositions of H_p spaces*, Duke Math. J. 46 (1979), 635–644 (not read by us). We give a short direct proof, because the explicit form (1.1) of U is used in Sections 2.6 and 2.10.
* *Other rotation-invariant spaces.* For the weighted spaces of holomorphic functions with radial weights the dichotomy "≅ l^∞ or ≅ H^∞" is a theorem of W. Lusky (Studia Math. 175 (2006), 19–45, Theorem 1.1; see [I, Section 8]). Proposition M for N = 1 is the elliptic case of [I, Theorem 5].

We have not found Theorem S, its corollary, Proposition 2.6 and Proposition M in the literature; we made no systematic search for them.

## 0. Results

**Notation.** For μ ∈ M(T) let μ̂(n) = ∫x^{−n}dμ(x), n ∈ ℤ, and (μ∗f)(ζ) = ∫f(ζx̄)dμ(x). The operator f ↦ μ∗f in H^∞ or in L^∞(T) is w\*-continuous, its norm is ≤ ‖μ‖, and it maps z^n to μ̂(n)z^n. If an operator maps z^n to v(n)z^n for all n, we call the sequence v its multiplier. ‖·‖ is the norm of L^∞(T) (and of H^∞), ‖·‖\_p the norm of L^p(T) = L^p(m). By the Krein–Šmulian theorem an operator on H^∞ is w\*-continuous if it maps bounded sequences which converge w\* to 0 to such sequences. A bounded sequence in H^∞ converges w\* to 0 if and only if all its Taylor coefficients tend to 0. For integers 0 ≤ a < q let

(0.1) 𝓒_{a,q}h = Σ_{l≥0}ĥ(a+ql)z^l, h ∈ H^∞.

As z^a·(𝓒_{a,q}h)(z^q) = q^{−1}Σ_{ω^q=1}ω^{−a}h(ωz), 𝓒_{a,q} is a w\*-continuous contraction of H^∞.

**The spaces X^ψ.** Let ψ : ℤ → [0,∞) be even and negative definite with ψ(0) = 0; negative definite means that Σ_{i,j}c_ic̄_jψ(n_i−n_j) ≤ 0 for all finite families n_i ∈ ℤ, c_i ∈ ℂ with Σc_i = 0. (Examples: 1−cos(nθ), |n|^α with 0 < α ≤ 2, log(1+n²); finite linear combinations of such functions with coefficients ≥ 0, and pointwise limits of these.) By Schoenberg's theorem there are vectors ξ_n in a Hilbert space with ψ(n−n') = ‖ξ_n−ξ_{n'}‖². So √ψ is subadditive, and

(0.2) |√ψ(n+n')−√ψ(n)| ≤ √ψ(n'), n, n' ∈ ℤ.

By Schoenberg's and Herglotz' theorems there is for every u ≥ 0 a probability measure μ_u on T, symmetric (i.e. invariant under x ↦ x̄), with μ̂_u(n) = e^{−uψ(n)}. For t > 0 let

(0.3) r_t = ∫\_0^∞e^{−v}μ_{tv}dv.

This is a symmetric probability measure, and r̂_t(n) = (1+tψ(n))^{−1}. Let S_if = r_{2^{−i}}∗f for i ≥ 0, D_0 = id, D_i = 2^{i/2}(id−S_i) for i ≥ 1, and

(0.4) X^ψ = {f ∈ H^∞ : ‖f‖\_ψ < ∞}, ‖f‖\_ψ = sup_{i≥0}‖D_if‖.

By Section 2.1, f ↦ (D_if)\_{i≥0} is an isometry of X^ψ onto a w\*-closed subspace of l^∞(H^∞), which is the dual of l^1(L^1/H^1_0). From this subspace X^ψ gets its w\*-topology and its predual X^ψ_\*. The type of X^ψ depends on the following two conditions; we shall see that exactly one of them holds.

(L) There are c, ε > 0 with ψ(s) ≥ c(s/t)^εψ(t) > 0 for all integers 1 ≤ t ≤ s.

(C) For all k ∈ ℕ and δ > 0 there are integers 0 ≤ N_0 < N such that either ψ(N_0+Nl) ≤ δ for l = 1,…,k, or there is M > 0 with |ψ(N_0+Nl)−M| ≤ δM for l = 1,…,k.

**Theorem S.** Let ψ : ℤ → [0,∞) be even and negative definite, ψ(0) = 0.  
(a) X^ψ is w\*-isomorphic to the range of a w\*-continuous projection P_ψ in H^∞ (P_ψ is defined in Section 2.1). If (L) holds, then X^ψ ≅ l^∞. In all other cases X^ψ ≅ H^∞. Moreover (C) holds if and only if (L) does not hold.  
(b) The following are equivalent: X^ψ_\* has the Radon–Nikodým property; X^ψ_\* has the analytic Radon–Nikodým property; r_1 ≪ m; r_t ≪ m for some t > 0; r_t ≪ m for all t > 0. X^ψ_\* has the Schur property if and only if ψ(n) → ∞ for |n| → ∞. If r_1 is not ≪ m, then (C) holds, and so X^ψ ≅ H^∞. Hence (G1) is true for all projections P_ψ.  
(c) Suppose that ψ(n) → ∞ for |n| → ∞. Let a, b ∈ L(H^∞) be w\*-continuous, and let (h_n) be a bounded sequence in H^∞ with h_n → 0 w\*. Then ‖bP_ψa(h_n)‖\_1 → 0. Hence, if μ_ζ are the representing measures of bP_ψa and ϑ is a nonconstant inner function, then for a.e. ζ neither μ_ζ nor its image ϑ(μ_ζ) has an atom. Moreover L^1/H^1_0 is not isomorphic to a complemented subspace of X^ψ_\* (by (b) it is not even isomorphic to a subspace of X^ψ_\*, because it does not have the Schur property).  
(d) For ψ(n) = Σ_{l≥1}(log(l+2))^{1/2}(1−cos(2πn2^{−l})) we have ψ(n) → ∞ for |n| → ∞ and r_1 ⊥ m. So P_ψ belongs to case (α), X^ψ ≅ H^∞, and (c) applies to P_ψ.

**Corollary.** L^1/H^1_0 has a complemented subspace Z with Z\* ≅ H^∞ which has the Schur property, but not the Radon–Nikodým property. So Z is isomorphic neither to L^1/H^1_0 nor to 𝔼_\*.

(This corresponds to Acuaviva's Theorem A on L_1[0,1]. Z is not ≅ l^1 either, because H^∞ ≇ l^∞. So L^1/H^1_0 has at least five infinite-dimensional complemented subspaces which are pairwise not isomorphic, namely l^1 and 𝔼_\* (see [S, Theorem F (b)]), Z, the space Z_0 of Proposition 2.6 (Section 2.10), and L^1/H^1_0, and the duals of the last four are ≅ H^∞.)

**Proposition M (finite multiplicity).** Let N ≥ 1, and let X be a w\*-closed subspace of H^∞(D;ℂ^N) which is complemented in H^∞(D;ℂ^N) by some bounded projection, and which is invariant under the rotations f ↦ f(e^{it}·), t ∈ ℝ. Then dim X < ∞ or X ≅ H^∞.

**Comments.**

(1) *On (c) and (d).* Let ψ be as in (d). As X^ψ ≅ H^∞, there are a, b ∈ L(H^∞) with bP_ψa = id. By (c) they cannot both be w\*-continuous. So the condition of [III, Theorem 15 (c)] on w\*-continuous a, b, which is necessary for X ≇ H^∞, is not sufficient. A proof of (G1) therefore cannot consist in finding w\*-continuous a, b such that the measures of bPa, or their images under inner functions, have atoms. In the proof below X^ψ ≅ H^∞ follows from the finite-dimensional criterion [I, Theorem 1].

The examples for case (α) which we knew before are of another kind. Take the conditional expectation P = E(·|u) (this is [II, Theorem 13] for θ = u and g = 1), where u is an inner function with u(0) = 0 which has a finite angular derivative at almost no point of T. (Example: let ν be the probability measure on T ≅ [0,1) for which the binary digits are independent and take the values 0 and 1 with the probabilities ¼ and ¾. It is singular and has no atoms, and ν(I) ≥ |I|² for every dyadic arc I; so ∫|ζ−x|^{−2}dν(x) = ∞ for every ζ ∈ T (otherwise ν({x : |ζ−x| ≤ r}) = o(r²) for r → 0). Hence the singular inner function Θ of ν and u = (Θ−Θ(0))/(1−Θ(0)Θ) have a finite angular derivative at no point of T.) Then μ_ζ is an Aleksandrov–Clark measure of u, which is singular and has no atoms for a.e. ζ; but u(μ_ζ) is the unit mass at the point u(ζ), so [III, Theorem 15 (a)] with ϑ = u gives PH^∞ ≅ H^∞.

(2) *On the preduals.* In case (β) the relation X ≅ H^∞ determines X_\* up to isomorphism: X_\* ≅ 𝔼_\* [S, Theorem F (c)]. In case (α) it does not: X_\* ≅ L^1/H^1_0 for the conditional expectation in (1), because g ↦ g∘u is a w\*-isomorphism of H^∞ onto the range, and X_\* = Z ≇ L^1/H^1_0 for the projection in (d).

(3) *Why H^∞ and L_1 differ here.* By [I, Theorem 1] the relation X ≅ H^∞ can be recognised from finite-dimensional pieces of X. For L_1 there is no such criterion, because l^1 and L_1[0,1] have the same finite-dimensional subspaces, up to isomorphisms with constants 1+ε.

## 1. A w\*-version of (W), and two facts on measures

**Proposition 1.1 (Wojtaszczyk 1979; see the introduction).** There are w\*-continuous operators U : l^∞(H^∞) → H^∞ and V : H^∞ → l^∞(H^∞) with VU = id. So l^∞(H^∞) is w\*-isomorphic to the range of the w\*-continuous projection UV in H^∞. One can take U of the form

(1.1) U((g_n)\_{n≥0}) = Σ_{n≥0}φ_n·(g_n∘Φ_n)

with φ_n ∈ H^∞, Σ_n|φ_n| ≤ 2 a.e. on T, and nonconstant inner functions Φ_n. Moreover H^∞ is w\*-isomorphic to l^∞(H^∞), and L^1/H^1_0 ≅ l^1(L^1/H^1_0).

*Proof.* Let I_n ⊂ T (n ≥ 0) be disjoint closed arcs with midpoints ζ_n, let I'\_n ⊂ I_n be a smaller arc with the same midpoint, ε = 1/20 and δ_n = ε2^{−n−1}; so Σδ_n = ε. Let v_n ∈ C^∞(T) be real with log δ_n ≤ v_n ≤ 0, v_n = 0 on I'\_n and v_n = log δ_n on T∖I_n, and let φ_n be the outer function with |φ_n| = e^{v_n} on T. As the conjugate function of v_n is also in C^∞(T), we have φ_n ∈ C^∞(T). On I_n, |φ_n| ≤ 1 and Σ_{j≠n}|φ_j| = Σ_{j≠n}δ_j ≤ ε. On T∖I_n, |φ_n| = δ_n ≤ ε/2. Hence on T

(1.2) Σ_j|φ_j| ≤ 1+ε, |φ_n|·Σ_{j≠n}|φ_j| ≤ ε (n ≥ 0).

For 0 < r_n < 1 let w_n = r_nζ_n, h_n(z) = (z−w_n)/(1−w̄_nz), κ_n = h_n^{−1}. log|φ_n(w_n)| is the Poisson integral of v_n at w_n, and v_n is continuous with v_n(ζ_n) = 0; so we can fix r_n such that |φ_n(w_n)|² ≥ 3/4. The function φ_n²∘κ_n ∈ H^∞ is in C^∞(T); so its Fourier series Σ_{l≥0}c_{n,l}z^l converges absolutely, and c_{n,0} = φ_n(κ_n(0))² = φ_n(w_n)². Choose q_n ∈ ℕ with Σ_{l≥1}|c_{n,lq_n}| ≤ ε. Let Φ_n = h_n^{q_n}, define U by (1.1), and let

Rf = (𝓒_{0,q_n}((φ_nf)∘κ_n))\_{n≥0}, f ∈ H^∞.

*Norm and continuity of U and R.* By (1.2) the series (1.1) converges absolutely on T, and its partial sums are in H^∞ and are bounded by (1+ε)sup‖g_n‖. So U maps l^∞(H^∞) into H^∞, and ‖U‖ ≤ 1+ε. Let φ ∈ L^1(T). By dominated convergence ∫φU(g)dm = Σ_n∫φφ_n(g_n∘Φ_n)dm. The operator g_n ↦ φ_n(g_n∘Φ_n) in H^∞ is w\*-continuous; so the n-th term is ⟨g_n,x_n⟩ with x_n ∈ L^1/H^1_0, ‖x_n‖ ≤ ∫|φφ_n|dm, and Σ‖x_n‖ ≤ (1+ε)‖φ‖\_1. So the functional g ↦ ∫φU(g)dm belongs to the predual l^1(L^1/H^1_0) of l^∞(H^∞), and U is w\*-continuous. The coordinates of R are w\*-continuous contractions; so R is a contraction, and it is w\*-continuous, because for (y_n) ∈ l^1(L^1/H^1_0) the functional f ↦ Σ_n⟨(Rf)\_n,y_n⟩ is a limit in norm of w\*-continuous functionals.

*RU is invertible.* For F, g ∈ H^∞ we have 𝓒_{0,q}(F·g(z^q)) = g·𝓒_{0,q}F (compare the coefficients). As Φ_n∘κ_n = z^{q_n}, the n-th coordinate of RU(g) is

g_n·𝓒_{0,q_n}(φ_n²∘κ_n)+y_n, y_n = 𝓒_{0,q_n}((φ_nΣ_{j≠n}φ_j(g_j∘Φ_j))∘κ_n).

By (1.2) ‖y_n‖ ≤ ε‖g‖. The function 𝓒_{0,q_n}(φ_n²∘κ_n) = Σ_lc_{n,lq_n}z^l differs in norm from the number φ_n(w_n)² by at most ε. So RU = Δ+Δ', where Δ multiplies the n-th coordinate by the number φ_n(w_n)², |φ_n(w_n)²| ≥ 3/4, and ‖Δ'‖ ≤ 2ε. Hence RU is invertible, and (RU)^{−1} = Σ_{k≥0}(−Δ^{−1}Δ')^kΔ^{−1} is w\*-continuous, because it is a limit in norm of w\*-continuous operators. Put V = (RU)^{−1}R.

*The last statements.* UV is a w\*-continuous projection with range U(l^∞(H^∞)), and on this range V is the inverse of U. Taking preadjoints we see that Y = l^1(L^1/H^1_0) is isomorphic to a complemented subspace of L^1/H^1_0. Conversely L^1/H^1_0 is isometric to a complemented subspace of Y, and l^1(Y) is isometric to Y. So L^1/H^1_0 ≅ Y by Pełczyński's decomposition method, and the adjoint of an isomorphism is a w\*-isomorphism. ∎

The *lower density* of a set A ⊂ ℕ is liminf_{M→∞}M^{−1}|A∩[1,M]|; A has density 0 if M^{−1}|A∩[1,M]| → 0.

**Lemma 1.2.** (i) Let z_1,…,z_s ∈ T and η > 0. The set of all q ∈ ℕ with |z_i^q−1| ≤ η for i = 1,…,s has positive lower density.  
(ii) Let ν ∈ M(T) have no atoms, a ∈ ℤ, l ∈ ℕ, η > 0. The set of all q ∈ ℕ with |ν̂(a+ql)| > η has density 0.

*Proof.* (i) T^s is the union of finitely many sets B_1,…,B_p such that |x_i−y_i| ≤ η for all i if x, y belong to the same B_j. Of the points (z_1^q,…,z_s^q), 0 ≤ q ≤ M, at least (M+1)/p are in one B_j. If q_0 is the smallest of their exponents, then |z_i^{q−q_0}−1| = |z_i^q−z_i^{q_0}| ≤ η for all these exponents q. So there are at least (M+1)/p−1 numbers with the required property in [1,M].

(ii) Let ν' be the image of the measure x^{−a}dν(x) under the map x ↦ x^l. It has no atoms, because each point has only l preimages, and ν̂'(q) = ∫x^{−lq−a}dν(x) = ν̂(a+ql). By Wiener's theorem M^{−1}Σ_{q=1}^M|ν̂'(q)|² → Σ_x|ν'({x})|² = 0. The number of all q ≤ M with |ν̂'(q)| > η is at most η^{−2}Σ_{q=1}^M|ν̂'(q)|². ∎

## 2. Proof of Theorem S

### 2.1. The projection P_ψ

Let s_i(n) = (1+2^{−i}ψ(n))^{−1} be the multiplier of S_i. For i, j ≥ 1

s_{j−1}(1−s_j) = s_j−s_{j−1}, (1−s_i)s_{j−1} = 2^{j−1−i}(1−s_{j−1})s_i;

indeed 1−s_i = 2^{−i}ψs_i, so both sides of the first equation are equal to 2^{−j}ψs_{j−1}s_j, and both sides of the second one are equal to 2^{−i}ψs_is_{j−1}. Let E_0 = S_0 and E_j = 2^{−j/2}S_{j−1} for j ≥ 1. The first identity gives E_jD_j = S_j−S_{j−1} for j ≥ 1, hence

(2.1) Σ_{j=0}^JE_jD_j = S_J, J ≥ 0.

Moreover

(2.2) ‖D_iE_j‖ ≤ 2·2^{−|i−j|/2}, i, j ≥ 0.

This is clear for i = 0, and for 1 ≤ i ≤ j it follows from ‖id−S_i‖ ≤ 2. For i > j ≥ 1 the second identity gives D_iE_j = 2^{(i−j)/2}2^{j−1−i}(id−S_{j−1})S_i, and for i ≥ 1 it gives (with j = 1) D_iE_0 = 2^{−i/2}(id−S_0)S_i.

By (2.2) we can define a bounded operator P on l^∞(H^∞) by (Px)\_i = Σ_{j≥0}D_iE_jx_j. Its coordinates are sums, convergent in norm, of w\*-continuous operators; so P is w\*-continuous. The operator K : l^∞(H^∞) → H^∞, Kx = Σ_jE_jx_j, is bounded and w\*-continuous for the same reason. We have D_iKx = (Px)\_i for all i; so K maps l^∞(H^∞) into X^ψ, and ‖Kx‖\_ψ ≤ ‖P‖‖x‖. For f ∈ X^ψ let Jf = (D_if)\_{i≥0}; so J : X^ψ → l^∞(H^∞) is an isometry, and P = JK. By (2.1) KJf = Σ_jE_jD_jf = lim_JS_Jf in norm, and the n-th coefficient of this limit is lim_Js_J(n)f̂(n) = f̂(n). So KJ = id. Hence P² = JKJK = JK = P, and P is a w\*-continuous projection of l^∞(H^∞) onto J(X^ψ). In particular J(X^ψ) is w\*-closed. X^ψ has the w\*-topology of J(X^ψ); so K is w\*-continuous also as an operator into X^ψ, because JK = P, and the inclusion X^ψ → H^∞ is w\*-continuous, because D_0 = id.

Let U, V be as in Proposition 1.1 and

(2.3) P_ψ = UPV.

As VU = id, P_ψ is a w\*-continuous projection in H^∞, and UJ is a w\*-isomorphism of X^ψ onto its range. X^ψ_\* is isomorphic to the range of the preadjoint p of P, which is a projection in l^1(L^1/H^1_0), and also to the range of the preadjoint of P_ψ, which is a projection in L^1/H^1_0. This proves the first statement of (a).

### 2.2. Condition (C) implies X^ψ ≅ H^∞

**Lemma 2.1.** If (C) holds, then the A_k factor uniformly through X^ψ, and X^ψ ≅ H^∞.

*Proof.* Let g_i(s) = 2^{i/2}·2^{−i}s(1+2^{−i}s)^{−1} for i ≥ 1, s ≥ 0. So D_i has the multiplier g_i(ψ(n)). With y = 2^{−i}s we have g_i(s) = √s·√y/(1+y) ≤ √s/2, and 0 ≤ sg_i'(s) = 2^{i/2}y(1+y)^{−2} ≤ g_i(s), so g_i'(s) ≤ 1/(2√s). Hence, if M > 0, |s−M| ≤ δM and δ ≤ 1/8, then |g_i(s)−g_i(M)| ≤ δ√M for all i ≥ 1.

Let k ∈ ℕ, δ = 1/(8k²), and let N_0, N be as in (C). For f ∈ Z_k let a(f) = z^{N_0}f(z^N) = Σ_{l=1}^kf̂(l)z^{N_0+Nl}, and let c = 𝓒_{N_0,N}. Then ‖a(f)‖ = ‖f‖, c(a(f)) = f, and |f̂(l)| ≤ ‖f‖.

*First case: ψ(N_0+Nl) ≤ δ for l ≤ k.* Then ‖D_ia(f)‖ ≤ Σ_l|f̂(l)|√δ/2 ≤ ‖f‖ for i ≥ 1. So ‖a(f)‖\_ψ = ‖f‖, and with b = c|\_{X^ψ} we have ‖b‖ ≤ 1 and ba = ι_k on Z_k.

*Second case: |ψ(N_0+Nl)−M| ≤ δM for l ≤ k.* Then for i ≥ 1 ‖D_ia(f)‖ ≤ g_i(M)‖a(f)‖+Σ_l|f̂(l)|δ√M ≤ (½+kδ)√M‖f‖ ≤ √M‖f‖. So a, as an operator into X^ψ, has norm ≤ max(1,√M). If M < 2, we take again b = c|\_{X^ψ}; so ba = ι_k and ‖a‖‖b‖ ≤ 2. Let M ≥ 2, and choose i_0 ≥ 1 with 2^{i_0} ≤ M < 2^{i_0+1}. With y = 2^{−i_0}M ∈ [1,2) we get g_{i_0}(M) = √M·√y/(1+y) ≥ √M/3. Put b = g_{i_0}(M)^{−1}·c∘D_{i_0} on X^ψ; so ‖b‖ ≤ 3/√M. On Z_k the operator ba has the multiplier g_{i_0}(ψ(N_0+Nl))/g_{i_0}(M) = 1+ϱ_l with |ϱ_l| ≤ 3δ. Hence ba = ι_k(id+R) with an operator R in Z_k of norm ≤ 3kδ ≤ ½. With a' = a(id+R)^{−1} we have ba' = ι_k and ‖a'‖‖b‖ ≤ 2√M·3/√M = 6.

So the A_k factor uniformly through X^ψ, which is isomorphic to a complemented subspace of H^∞ by Section 2.1. By [I, Theorem 1] X^ψ ≅ H^∞. ∎

### 2.3. If (C) does not hold

For n ≥ 1 let ψ\*(n) = max_{1≤j≤n}ψ(j).

**Lemma 2.2.** If (C) does not hold, there are C_1 ≥ 1, L ∈ ℕ and η > 0 with

(2.4) ψ(n) > 0 and ψ(n) ≤ C_1ψ(n') for 1 ≤ n ≤ n'; ψ\*(Ln) ≥ (1+η)ψ\*(n) for n ≥ 1.

Hence there are c, ε > 0 with

(2.5) ψ\*(s) ≥ c(s/t)^εψ\*(t) for all integers 1 ≤ t ≤ s; ψ(n) ≥ c|n|^ε for all n ≠ 0.

*Proof.* Suppose that the statement in (C) is false for k = k_0 and δ = δ_0; we may assume δ_0 ≤ 1.

*First part of (2.4).* If ψ(N) = 0 for some N ≥ 1, then ψ(Nl) = 0 for all l by the subadditivity of √ψ, and (C) holds with N_0 = 0. So ψ(n) > 0 for n ≥ 1. Let 1 ≤ n < n' and suppose that ψ(n) > C_1ψ(n'). Put N_0 = n, N = n', M = ψ(n). By (0.2), |√ψ(N_0+Nl)−√M| ≤ √ψ(Nl) ≤ k_0√ψ(N) ≤ k_0C_1^{−1/2}√M for l ≤ k_0. If C_1 = (3k_0/δ_0)², this gives |ψ(N_0+Nl)−M| ≤ δ_0M for l ≤ k_0, a contradiction. So the first part of (2.4) holds with this C_1.

*Second part of (2.4).* Suppose that there are no such L and η. Then for every j ≥ 1 there is N_j ∈ ℕ with ψ\*(jN_j) < (1+1/j)ψ\*(N_j). Let φ_j(n) = ψ(N_jn)/ψ\*(N_j). For 1 ≤ |n| ≤ j we have φ_j(n) ≤ 1+1/j; and φ_j(n) ≥ 1/C_1 by the first part, because ψ\*(N_j) = ψ(n_1) for some n_1 ≤ N_j ≤ N_j|n|. A subsequence of (φ_j) converges pointwise on ℤ to a function φ. It is even and negative definite, φ(0) = 0, and 1/C_1 ≤ φ(n) ≤ 1 for n ≠ 0.

There is a finite measure ν ≥ 0 on T with φ(n) = ∫(1−x^n)dν(x) for all n ∈ ℤ. Indeed, let n_i ∈ ℤ, c_i ∈ ℂ be finite families. If we apply the definition of "negative definite" to the points n_i and 0 with the coefficients c_i and −Σc_i, we get Σ_{i,j}c_ic̄_j(φ(n_i)+φ(n_j)−φ(n_i−n_j)) ≥ 0. We replace n_i by n_i+t and take an invariant mean over t ∈ ℤ. With d = LIM_tφ(t) this gives Σ_{i,j}c_ic̄_j(2d−φ(n_i−n_j)) ≥ 0. So 2d−φ is positive definite, and by Herglotz' theorem 2d−φ(n) = ∫x^ndν(x) for all n, with ν ≥ 0. For n = 0 this is ν(T) = 2d; so φ(n) = ∫(1−x^n)dν(x).

Let ν = ν_d+ν_c be the decomposition into the discrete and the continuous part, and ε' > 0. Choose finitely many atoms z_1,…,z_s of ν with ν_d(T∖{z_1,…,z_s}) ≤ ε'. By Lemma 1.2 there is N' ∈ ℕ with |z_i^{N'}−1| ≤ ε'/k_0 for i ≤ s and |ν̂_c(−N'l)| = |ν̂_c(N'l)| ≤ ε' for l ≤ k_0 (note that ν_c ≥ 0). For l ≤ k_0 we have |z_i^{N'l}−1| ≤ ε', and hence

|φ(N'l)−ν_c(T)| ≤ |∫(1−x^{N'l})dν_d|+|ν̂_c(−N'l)| ≤ ε'(ν_d(T)+3).

As φ(N'l) ≥ 1/C_1 and ε' is arbitrary, ν_c(T) ≥ 1/C_1 > 0. So we can choose ε' such that |φ(N'l)−ν_c(T)| ≤ ½δ_0ν_c(T) for l ≤ k_0. Then for large j in the subsequence |φ_j(N'l)−ν_c(T)| ≤ δ_0ν_c(T), i.e. |ψ(N_jN'l)−M| ≤ δ_0M for l ≤ k_0, with M = ν_c(T)ψ\*(N_j). This is the statement in (C) for k_0, δ_0, with N_0 = 0 and N = N_jN': a contradiction.

*(2.5).* We have L ≥ 2. Let L^jt ≤ s < L^{j+1}t, j ≥ 0. Then ψ\*(s) ≥ ψ\*(L^jt) ≥ (1+η)^jψ\*(t) ≥ (1+η)^{−1}(s/t)^εψ\*(t) with ε = log(1+η)/log L. For n ≥ 1, ψ(n) ≥ C_1^{−1}ψ\*(n) ≥ C_1^{−1}(1+η)^{−1}n^εψ\*(1), and ψ is even. ∎

### 2.4. Condition (2.4) implies X^ψ ≅ l^∞

**Lemma 2.3.** If (2.4) holds, then X^ψ ≅ l^∞.

*Proof.* Let L^ψ be the space of all f ∈ L^∞(T) with ‖f‖\_ψ = sup_{i≥0}‖D_if‖ < ∞. The arguments of Section 2.1 remain true for L^∞(T) in the place of H^∞ (then n runs through ℤ). So L^ψ is isometric to a complemented subspace of l^∞(L^∞(T)). This space is 1-injective, so L^ψ is injective. We shall show that the Riesz projection 𝓡 : Σ_{n∈ℤ}f̂(n)z^n ↦ Σ_{n≥0}f̂(n)z^n maps L^ψ into itself and is bounded there. Then X^ψ = L^ψ∩H^∞ = 𝓡L^ψ is complemented in L^ψ, hence injective. It is infinite-dimensional, because it contains the polynomials, and it is isomorphic to a subspace of l^∞, because l^∞(H^∞) is the dual of a separable space. So X^ψ is isomorphic to an infinite-dimensional complemented subspace of l^∞, and X^ψ ≅ l^∞ by Lindenstrauss' theorem.

*Notation.* C denotes constants ≥ 1 which depend only on ψ; they may change from line to line. We write the points of T as e^{iθ}, |θ| ≤ π; so |θ| is the distance from 1. By (0.2) ψ\*(2n) ≤ 4ψ\*(n). Let ω_j = ψ\*(2^j), j ≥ 0. By (2.5)

(2.6) ω_j ≤ ω_{j+1} ≤ 4ω_j, ω_{j'} ≥ c2^{ε(j'−j)}ω_j for j' ≥ j.

Let τ(x) = min(1,max(0,2−|x|)), and let W_j be the convolution operators with the multipliers w_0(n) = τ(n) and w_j(n) = τ(2^{−j}n)−τ(2^{1−j}n) for j ≥ 1. So Σ_jw_j = 1; w_0 is supported in {−1,0,1}, and w_j, j ≥ 1, is supported in 2^{j−1} < |n| < 2^{j+1}. For j ≥ 1 let W̃_j = W_{j−1}+W_j+W_{j+1}, and let w̃_j be its multiplier. Then 0 ≤ w̃_j ≤ 1, and w̃_j = 1 on the support of w_j. We have w̃_1(n) = τ(n/4); and for j ≥ 2 w̃_j(n) = τ(2^{−j−1}n)−τ(2^{2−j}n), which is supported in 2^{j−2} < |n| < 2^{j+2}. For q ∈ ℕ we have τ(n/q) = 2(1−|n|/(2q))\_+−(1−|n|/q)\_+, and (1−|n|/q)\_+ is the multiplier of a Fejér kernel, which is ≥ 0, has integral 1 and is ≤ π²/(qθ²). Let ‖W_j‖\_1 be the L^1-norm of the kernel of W_j; it is at least the norm of W_j in L^∞(T). So

(2.7) ‖W_j‖\_1 ≤ 6 (j ≥ 0), ‖W̃_j‖\_1 ≤ 6 (j ≥ 1), and for j ≥ 2 the kernel of W̃_j has on {|θ| > s} an L^1-norm ≤ C/(2^js), 0 < s ≤ π.

*Step 1: two inequalities.* There is an absolute constant c_0 > 0 with

(2.8) n^{−1}Σ_{l=1}^n(1−cos lθ) ≥ c_0min(1,n²θ²), |θ| ≤ π, n ≥ 1.

If n|θ| ≤ 1, use 1−cos x ≥ 2x²/π² for |x| ≤ π. If n|θ| ≥ 2π, then n ≥ 2, and the mean of the numbers cos lθ has modulus ≤ n^{−1}(½+½|sin(θ/2)|^{−1}) ≤ 1/(2n)+π/(2n|θ|) ≤ ½. Let 1 < n|θ| < 2π. If n = 1, then 1−cos θ ≥ 1−cos 1. If n ≥ 2, there are at least n/8 integers l with n/4 ≤ l ≤ n/2, and for them ¼ ≤ l|θ| ≤ π, so 1−cos lθ ≥ 1−cos ¼.

Let σ be a symmetric probability measure on T. Then σ̂(l) = ∫cos lθ dσ, and (2.8) gives

(2.9) ∫min(1,n²θ²)dσ ≤ c_0^{−1}max_{1≤l≤n}(1−σ̂(l)), n ≥ 1.

If f is a trigonometric polynomial of degree ≤ n, then by Bernstein's inequality ‖f−½(f(·e^{iθ})+f(·e^{−iθ}))‖ ≤ 2min(1,n²θ²)‖f‖. We integrate this with respect to σ = r_{2^{−i}}. As 1−σ̂(l) ≤ 2^{−i}ψ(l), (2.9) gives

(2.10) ‖(id−S_i)f‖ ≤ C2^{−i}ψ\*(n)‖f‖, deg f ≤ n.

*Step 2: ‖f‖\_ψ ≤ C‖f‖\_W, where ‖f‖\_W = sup_{j≥0}ω_j^{1/2}‖W_jf‖ for f ∈ L^∞(T).* Let ‖f‖\_W < ∞. By (2.6) Σ_jω_j^{−1/2} < ∞; so Σ_jW_jf converges in norm to f, and ‖f‖ ≤ C‖f‖\_W. Let i ≥ 1. As deg W_jf ≤ 2^{j+1}, (2.10) and (2.6) give

‖D_iW_jf‖ ≤ C2^{i/2}min(1,2^{−i}ω_j)‖W_jf‖ ≤ C min((2^i/ω_j)^{1/2},(ω_j/2^i)^{1/2})‖f‖\_W.

By (2.6) the sum over all j with ω_j ≥ 2^i and the sum over all j with ω_j < 2^i are at most C‖f‖\_W, where C does not depend on i, because they are dominated by geometric series. So ‖D_if‖ ≤ C‖f‖\_W.

*Step 3: there are u_0 ≥ 1 and j_0 ≥ 2 such that ‖W̃_jμ_{u_0/ω_j}‖\_1 ≤ ½ for all j ≥ j_0.* Here W̃_jμ is the convolution of the kernel of W̃_j and the measure μ. Let j ≥ 2, u ≥ 1, and let k_j = W̃_jμ_{u/ω_j}; this is the trigonometric polynomial with the coefficients w̃_j(n)exp(−uψ(n)/ω_j). For 2^{j−2} < |n| < 2^{j+2} we have ψ(n) ≥ C_1^{−1}ψ\*(2^{j−2}) ≥ ω_j/(16C_1) = 2c_1ω_j with c_1 = 1/(32C_1); so ‖k_j‖\_2² ≤ 2^{j+3}e^{−4c_1u}.

Let 1 ≤ R ≤ 2^{j+1}. By the Cauchy–Schwarz inequality the L^1-norm of k_j on {|θ| ≤ R2^{−j}} is ≤ C R^{1/2}e^{−2c_1u}. If |θ| > R2^{−j} and |θ'| ≤ R2^{−j−1}, then |θ−θ'| > R2^{−j−1} (distances on the circle). So the L^1-norm of k_j on {|θ| > R2^{−j}} is at most the L^1-norm of the kernel of W̃_j on {|θ| > R2^{−j−1}}, which is ≤ C/R by (2.7), plus 6μ_{u/ω_j}({|θ| > R2^{−j−1}}). Let n be the least integer ≥ 2^{j+1}/R; so n ≤ 2^{j+2}/R. If |θ| > R2^{−j−1}, then n|θ| > 1; hence by (2.9)

μ_{u/ω_j}({|θ| > R2^{−j−1}}) ≤ c_0^{−1}max_{l≤n}(1−exp(−uψ(l)/ω_j)) ≤ c_0^{−1}uψ\*(n)/ω_j ≤ C uR^{−ε}.

For the last inequality use (2.5) if n ≤ 2^j; if n > 2^j, then R < 4 and ψ\*(n) ≤ ψ\*(2^{j+2}) ≤ 16ω_j. Altogether

‖k_j‖\_1 ≤ C(R^{1/2}e^{−2c_1u}+R^{−1}+uR^{−ε}),

where C depends neither on j nor on u and R. With R = e^{2c_1u} the right side is C(e^{−c_1u}+e^{−2c_1u}+ue^{−2εc_1u}). Choose u = u_0 such that this is ≤ ½, and then j_0 ≥ 2 with 2^{j_0+1} ≥ e^{2c_1u_0}.

*Step 4: ‖f‖\_W ≤ C‖f‖\_ψ.* Let j ≥ j_0. We have w_j = w_jw̃_j^p for all p ≥ 0. So for u ≥ pu_0/ω_j the function W_jμ_u is the convolution of the kernel of W_j, of p factors W̃_jμ_{u_0/ω_j} and of the probability measure μ_{u−pu_0/ω_j}; hence ‖W_jμ_u‖\_1 ≤ 6·2^{−p}. Let A_j = ∫\_0^∞W_jμ_udu; this is an integral in a finite-dimensional space of trigonometric polynomials. Then

‖A_j‖\_1 ≤ Σ_{p≥0}(u_0/ω_j)·6·2^{−p} = 12u_0/ω_j,

and the convolution with A_j has the multiplier w_j(n)∫\_0^∞e^{−uψ(n)}du = w_j(n)/ψ(n) (note that w_j(0) = 0). Let i ≥ 1. The operator B_{ij}f = W_jf+2^iA_j∗f has norm ≤ 6+12u_02^i/ω_j and the multiplier w_j(n)(1+2^i/ψ(n)). For n ≠ 0 the multiplier of id−S_i is 2^{−i}ψ(n)/(1+2^{−i}ψ(n)) = (1+2^i/ψ(n))^{−1}. So W_j = B_{ij}(id−S_i). If ω_j ≥ 2, we choose i ≥ 1 with 2^i ≤ ω_j < 2^{i+1}, and get

‖W_jf‖ ≤ (6+12u_0)2^{−i/2}‖D_if‖ ≤ Cω_j^{−1/2}‖f‖\_ψ.

There are only finitely many j with j < j_0 or ω_j < 2, and for them ω_j^{1/2}‖W_jf‖ ≤ C‖f‖ ≤ C‖f‖\_ψ.

*Step 5: 𝓡 is bounded on L^ψ.* By Steps 2 and 4, L^ψ = {f ∈ L^∞(T) : ‖f‖\_W < ∞}, and ‖·‖\_W is an equivalent norm. Let W_j^+ be the operator with the multiplier w_j(n)1_{n≥0}. For j ≥ 1 the function w_j1_{n≥0} is linear between the points 2^{j−1}, 2^j, 2^{j+1}, where it has the values 0, 1, 0, and it is 0 elsewhere. So it is T_1+½T_2, where T_1 and T_2 are the triangular functions with height 1, half-width 2^{j−1} and the centres 2^j and 3·2^{j−1}. T_1 and T_2 are the multipliers of the products of Fejér kernels with characters; so ‖W_j^+‖\_1 ≤ 3/2 for j ≥ 1. Moreover ‖W_0^+f‖ ≤ |f̂(0)|+|f̂(1)| ≤ 2‖W_0f‖. For j ≥ 1 we have W_j^+ = W_j^+W̃_j, so ‖W_j^+f‖ ≤ (3/2)(‖W_{j−1}f‖+‖W_jf‖+‖W_{j+1}f‖) ≤ Cω_j^{−1/2}‖f‖\_W by (2.6). Hence Σ_jW_j^+f converges in norm; its sum is 𝓡f, and ω_j^{1/2}‖W_j𝓡f‖ = ω_j^{1/2}‖W_j^+f‖ ≤ C‖f‖\_W. So ‖𝓡f‖\_W ≤ C‖f‖\_W. ∎

**End of the proof of (a).** *(2.4) holds for some C_1, L, η if and only if (L) holds.* Let (2.4) hold and 1 ≤ t ≤ s. Then ψ\*(s) = ψ(n) for some n ≤ s, so ψ\*(s) ≤ C_1ψ(s), and by (2.5) ψ(s) ≥ C_1^{−1}ψ\*(s) ≥ C_1^{−1}c(s/t)^εψ(t) > 0. Conversely let (L) hold; we may assume c ≤ 1. Then ψ(n) ≤ c^{−1}ψ(n') for 1 ≤ n ≤ n'. If n ≥ 1, t ≤ n and ψ(t) = ψ\*(n), then ψ\*(Ln) ≥ ψ(Ln) ≥ c(Ln/t)^εψ(t) ≥ cL^εψ\*(n) ≥ 2ψ\*(n), if L is so large that cL^ε ≥ 2.

If (L) holds, then X^ψ ≅ l^∞ by Lemma 2.3. If (C) holds, then X^ψ ≅ H^∞ by Lemma 2.1. By Lemma 2.2 at least one of the conditions (C) and (L) holds, and as H^∞ ≇ l^∞, only one of them. This proves (a). (That (L) excludes (C) can also be seen directly. If (L) holds and 0 ≤ N_0 < N, then N_0+kN ≥ ½(k+1)(N_0+N), so ψ(N_0+kN) ≥ c(½(k+1))^εψ(N_0+N); hence the second alternative of (C) is impossible for δ = ½ and large k. The first one is impossible for small δ, because ψ(n) ≥ cψ(1) for n ≥ 1.) ∎

### 2.5. Proof of (b)

*If r_1 is not ≪ m, then (C) holds.* Suppose that (C) does not hold. By (2.5) Σ_ne^{−uψ(n)} < ∞ for every u > 0. So μ_u has a continuous density for every u > 0, and r_1 = ∫\_0^∞e^{−v}μ_vdv ≪ m.

*The analytic Radon–Nikodým property implies r_1 ≪ m.* Let X^ψ_\* have the analytic Radon–Nikodým property. For z ∈ D let k_z ∈ X^ψ_\* be the functional f ↦ f(z); it is w\*-continuous, because D_0 = id. The function z ↦ k_z is (weakly, hence strongly) analytic in D, and ‖k_z‖ ≤ 1. So for a.e. ζ ∈ T the elements k_{rζ} converge in norm for r → 1. The operator S_0 is bounded and w\*-continuous from H^∞ to X^ψ, because S_0h = K(h,0,0,…). So for a.e. ζ the functionals h ↦ (S_0h)(rζ) on H^∞ converge in norm, for r → 1, to an element of L^1/H^1_0. For h ∈ A(D) we have (S_0h)(rζ) → (S_0h)(ζ) = ∫h(ζx̄)dr_1(x). Hence there is g ∈ L^1(T) with ∫h(ζx̄)dr_1(x) = ∫hg dm for all h ∈ A(D). By the theorem of F. and M. Riesz the image of r_1 under x ↦ ζx̄ is ≪ m, and so r_1 ≪ m.

*r_1 ≪ m implies the Radon–Nikodým property.* For s, t > 0 a comparison of the Fourier coefficients gives r_s = (t/s)r_t+(1−t/s)r_t∗r_s; so if r_t ≪ m for one t > 0, then r_s ≪ m for all s > 0. Let r_1 ≪ m. Then every entry D_iE_j of P is the convolution with a function g_{ij} ∈ L^1(T). Its preadjoint on L^1/H^1_0 is induced by the convolution with ǧ_{ij}(x) = g_{ij}(x̄) in L^1(T). It is compact, because ǧ_{ij} is a limit in L^1(T) of trigonometric polynomials.

Let Y = l^1(L^1/H^1_0), π_i the projection of Y onto the i-th summand, and p the preadjoint of P. Then (py)\_j = Σ_iT_{ij}y_i, where T_{ij} is the preadjoint of D_iE_j. So pπ_i is the sum over j of compact operators whose norms are ≤ ‖D_iE_j‖; by (2.2) it is compact. Let u : L^1[0,1] → ran p be a bounded operator. Then u = pu = Σ_ipπ_iu pointwise. The compact operator pπ_iu is represented by a bounded strongly measurable function b_i : [0,1] → Y, i.e. pπ_iug = ∫gb_idt. The vector measure A ↦ π_iu(1_A) has a variation of the form v_idt; and Σ_iv_i ≤ ‖u‖ a.e., because for i ≤ I the sum of these variations is at most the variation of A ↦ u(1_A) (Y is an l^1-sum), and this is at most ‖u‖dt. As ‖∫\_Ab_idt‖ ≤ ‖p‖‖π_iu(1_A)‖, we have ‖b_i‖ ≤ ‖p‖v_i a.e. So b = Σ_ib_i converges absolutely a.e., ‖b‖ ≤ ‖p‖‖u‖ a.e., and ug = ∫gb dt for all g ∈ L^1[0,1]. As ran p is closed, b has a.e. its values in ran p. So every bounded operator L^1[0,1] → ran p is representable; this means that ran p ≅ X^ψ_\* has the Radon–Nikodým property.

As the Radon–Nikodým property implies the analytic Radon–Nikodým property (see [III, Theorem 16]), the five statements at the beginning of (b) are equivalent. The statement on the Schur property is proved in Section 2.7.

*(G1) for P_ψ.* Suppose that the representing measures μ_ζ of P_ψ are not ≪ m for ζ in a set of positive measure. By [III, Theorem 16 (a)] X^ψ_\* does not have the Radon–Nikodým property. So r_1 is not ≪ m, and P_ψH^∞ ≅ X^ψ ≅ H^∞. ∎

### 2.6. Proof of (c)

By Section 2.1 P_ψ = UPV = (UJ)(KV). Let f_n = KVa(h_n) ∈ X^ψ and y_n = P_ψa(h_n) = UJf_n. Then ‖f_n‖\_ψ ≤ C with C independent of n, and f_n → 0 w\* in H^∞, because KVa is w\*-continuous as an operator in H^∞.

*‖f_n‖\_2 → 0.* For every i ≥ 1

‖f_n‖\_2 ≤ ‖(id−S_i)f_n‖+‖S_if_n‖\_2 ≤ C2^{−i/2}+(Σ_{l≥0}|f̂_n(l)|²(1+2^{−i}ψ(l))^{−2})^{1/2}.

For fixed i the last term tends to 0 for n → ∞, because f̂_n(l) → 0 for every l, Σ_l|f̂_n(l)|² ≤ C² and ψ(l) → ∞ for l → ∞. As i is arbitrary, ‖f_n‖\_2 → 0. Hence also ‖D_if_n‖\_2 → 0 for every fixed i.

*‖y_n‖\_2 → 0.* By (1.1) y_n = Σ_{i≥0}φ_i·((D_if_n)∘Φ_i). As Σ_i|φ_i| ≤ 2 and ‖D_if_n‖ ≤ C, the sum over i > I has an L²-norm ≤ C‖Σ_{i>I}|φ_i|‖\_2, which is small for large I, uniformly in n. For fixed i the i-th term tends to 0 in L²(T), because the composition with the inner function Φ_i is bounded in H².

*End of the proof.* The y_n are bounded in H^∞. Let μ_ζ and λ_b be the representing measures of b and the measure λ_b(A) = ∫|μ_ζ|(A)dm(ζ), as in [III, Section 3]. By [III, Lemma 3.2] λ_b ≪ m and b(y_n)(ζ) = ∫y_ndμ_ζ for a.e. ζ. So ‖bP_ψa(h_n)‖\_1 = ‖b(y_n)‖\_1 ≤ ∫|y_n|dλ_b. This tends to 0, because the y_n are uniformly bounded and tend to 0 in measure.

*Atoms.* Let B = bP_ψa, let μ_ζ now be the representing measures of B, and let ϑ be a nonconstant inner function. Then ϑ^n → 0 w\*, so ‖B(ϑ^n)‖\_1 → 0; as the B(ϑ^n) are bounded, ‖B(ϑ^n)‖\_2 → 0. In the proof of [III, Theorem 15 (a)] it is shown that M^{−1}Σ_{n≤M}‖B(ϑ^n)‖\_2² tends to ∫Σ_{x∈T}|ϑ(μ_ζ)({x})|²dm(ζ) for M → ∞. So this integral is 0, and ϑ(μ_ζ) has no atoms for a.e. ζ. For ϑ(z) = z this is the statement on μ_ζ.

*Complemented subspaces.* Suppose that X^ψ_\* has a complemented subspace which is isomorphic to L^1/H^1_0. Taking adjoints we get w\*-continuous operators β : H^∞ → X^ψ and α : X^ψ → H^∞ with αβ = id. Then a = UJβ and b = αKV are w\*-continuous operators in H^∞, and bP_ψa = αKV·UJKV·UJβ = αβ = id, because VU = id and KJ = id. This contradicts ‖bP_ψa(z^n)‖\_1 → 0. ∎

### 2.7. The Schur property

**Lemma 2.4.** Let x_n → 0 weakly in L^1/H^1_0, and let (φ_n) be a bounded sequence in H^∞ with ‖φ_n‖\_2 → 0. Then ⟨φ_n,x_n⟩ → 0.

(This is well known; it also follows from the fact that relatively weakly compact subsets of L^1/H^1_0 are images of relatively weakly compact subsets of L^1. We give a direct proof.)

*Proof.* Otherwise we may assume that ‖φ_n‖ ≤ 1 and |⟨φ_n,x_n⟩| ≥ δ > 0 for all n. Let O_n be the outer function with |O_n| = e^{−|φ_n|} on T, i.e. O_n = e^{−w_n}, where w_n ∈ H² has the real part |φ_n| on T and Im w_n(0) = 0. As |1−e^{−w}| ≤ |w| for Re w ≥ 0, ‖O_n−1‖\_2 ≤ ‖w_n‖\_2 ≤ √2‖φ_n‖\_2. Put G_0 = 0 and G_k = G_{k−1}O_{n_k}+ε_kφ_{n_k}, where ε_k = ±1 and n_1 < n_2 < … will be chosen. As 2e^{−t}+t ≤ 2 for 0 ≤ t ≤ 1, ‖G_k‖ ≤ 2 for all k; and ‖G_k−G_{k−1}‖\_2 ≤ 4‖φ_{n_k}‖\_2. Let G_{k−1} be given. We choose n_k so large that ‖φ_{n_k}‖\_2 ≤ 2^{−k}, |⟨G_{k−1},x_{n_k}⟩| ≤ δ/4 and, for both signs ε_k, |⟨G_k−G_{k−1},x_{n_i}⟩| ≤ 2^{−k}δ/4 for i < k; the last condition can be satisfied, because x_{n_i} is the class of a fixed function in L^1(T), and the functions G_k−G_{k−1} are bounded by 4 and small in L²(T). Then we choose the sign such that

|⟨G_k−G_{k−1},x_{n_k}⟩| = |⟨G_{k−1}(O_{n_k}−1),x_{n_k}⟩+ε_k⟨φ_{n_k},x_{n_k}⟩| ≥ |⟨φ_{n_k},x_{n_k}⟩| ≥ δ;

one of the two signs has this property, because |a+b|+|a−b| ≥ 2|b|. The G_k converge in L²(T) to a function G ∈ H^∞ with ‖G‖ ≤ 2, and |⟨G,x_{n_k}⟩| ≥ δ−δ/4−Σ_{i>k}2^{−i}δ/4 ≥ δ/2 for all k. This contradicts x_n → 0 weakly. ∎

*If ψ(n) → ∞, then X^ψ_\* has the Schur property.* Suppose that x_n → 0 weakly in X^ψ_\* and ‖x_n‖ ≥ δ > 0 for all n. Choose f_n in the unit ball of X^ψ with |f_n(x_n)| ≥ δ/2. X^ψ_\* is separable; so, passing to a subsequence, we may assume that f_n → f w\* in X^ψ. Let g_n = f_n−f. As f(x_n) → 0, |g_n(x_n)| ≥ δ/4 for large n. The sequence (g_n) is bounded in X^ψ and tends to 0 w\* in H^∞; so, by the argument in Section 2.6, ‖D_ig_n‖\_2 → 0 for every i ≥ 0. Let K_\* : X^ψ_\* → l^1(L^1/H^1_0) be the preadjoint of K and y_n = K_\*x_n = (y_n^i)\_{i≥0}. As KJ = id,

g_n(x_n) = ⟨Jg_n,K_\*x_n⟩ = Σ_{i≥0}⟨D_ig_n,y_n^i⟩.

The sequence (y_n) tends to 0 weakly. So Σ_{i>I}‖y_n^i‖ → 0 for I → ∞, uniformly in n. Otherwise there would be δ' > 0, disjoint finite blocks B_k ⊂ ℕ, functionals e_k of norm one on l^1(L^1/H^1_0) which depend only on the coordinates i ∈ B_k, and indices m_1 < m_2 < … with |e_k(y_{m_k})| ≥ δ'. The operator y ↦ (e_k(y))\_k maps l^1(L^1/H^1_0) into l^1; so by Schur's theorem ‖(e_k(y_n))\_k‖\_1 → 0 for n → ∞, a contradiction. For every fixed i, y_n^i → 0 weakly, and ⟨D_ig_n,y_n^i⟩ → 0 by Lemma 2.4. Hence g_n(x_n) → 0, a contradiction.

*If ψ(n) does not tend to ∞, then X^ψ_\* does not have the Schur property.* Let ψ(n_k) ≤ M, n_k → ∞. The functionals f ↦ f̂(n_k) belong to X^ψ_\* and tend to 0 weakly, because f̂(n_k) → 0 for every f ∈ X^ψ ⊂ H^∞. In the proof of Lemma 2.1 it is shown that g_i(s) ≤ √s/2; so ‖z^{n_k}‖\_ψ ≤ max(1,√M/2), and the norms of these functionals are ≥ min(1,2/√M). ∎

### 2.8. Proof of (d) and of the corollary

Let λ_l = (log(l+2))^{1/2}. This sequence is increasing, λ_l ≥ 1 and λ_l → ∞. As l+i+2 ≤ (l+2)(1+i), we have λ_{l+i}² ≤ λ_l²+log(1+i) ≤ (1+i)λ_l², so λ_{l+i} ≤ (1+i)λ_l for l ≥ 1, i ≥ 0. In this section C denotes absolute constants. The series for ψ(n) converges, because 1−cos(2πn2^{−l}) ≤ 20n²4^{−l}. ψ is even and negative definite, ψ(0) = 0.

*ψ(n) → ∞.* Let 2^{s−1} ≤ |n| < 2^s, s ≥ 1. For l = s+1 we have 2π|n|2^{−l} ∈ [π/2,π); so ψ(n) ≥ λ_{s+1}.

*Two estimates.* For j ≥ 1 the terms with l ≤ j in ψ(2^j) vanish; so

ψ(2^j) = Σ_{i≥1}λ_{j+i}(1−cos(2π2^{−i})) ≤ Cλ_j.

Let 1 ≤ i < j, α_l = 2π2^{i−l}, β_l = 2π2^{j−l}. As 1−cos α−cos β+cos(β−α) = (1−cos α)(1−cos β)+sin α·sin β, we have

(2.11) |ψ(2^i)+ψ(2^j)−ψ(2^j−2^i)| = |Σ_{l>j}λ_l((1−cos α_l)(1−cos β_l)+sin α_l·sin β_l)| ≤ Cλ_j2^{i−j};

the terms with l ≤ j vanish, because β_l ∈ 2πℤ; for l > j use α_l = 2^{i−j}β_l and β_l = 2π2^{j−l}.

*r_1 ⊥ m.* For s ∈ ℕ let Q_s = s^{−1}Σ_{s\<j≤2s}z^{2^j}. Then ∫|Q_s|²dm = 1/s. Let u > 0. We have ∫Q_sdμ_u = s^{−1}Σ_{s\<j≤2s}e^{−uψ(2^j)} ≥ exp(−Cuλ_{2s}), and

∫|Q_s−∫Q_sdμ_u|²dμ_u = s^{−2}Σ_{s\<i,j≤2s}(e^{−uψ(2^j−2^i)}−e^{−uψ(2^i)−uψ(2^j)}) ≤ C(1+u)λ_{2s}/s;

for i = j the terms are ≤ 1, and for i ≠ j they are ≤ Cuλ_{2s}2^{−|i−j|} by (2.11), because |e^{−x}−e^{−y}| ≤ |x−y| for x, y ≥ 0. Let 𝒩 be the set of all x ∈ T such that |Q_s(x)| > s^{−1/4} for all sufficiently large s ∈ {2^r : r ∈ ℕ}. By Chebyshev's inequality m(|Q_s| > s^{−1/4}) ≤ s^{−1/2}, and Σ_{s=2^r}s^{−1/2} < ∞; so m(𝒩) = 0 by the Borel–Cantelli lemma. As λ_{2s} = (log(2s+2))^{1/2}, we have exp(−Cuλ_{2s}) ≥ 2s^{−1/8} for all large s. For these s Chebyshev's inequality gives

μ_u(|Q_s| ≤ s^{−1/4}) ≤ μ_u(|Q_s−∫Q_sdμ_u| ≥ s^{−1/8}) ≤ C(1+u)λ_{2s}s^{−3/4},

and the sum of these numbers over s = 2^r is finite. So μ_u(𝒩) = 1 for every u > 0, and r_1(𝒩) = ∫\_0^∞e^{−v}μ_v(𝒩)dv = 1. Hence r_1 ⊥ m.

*The other statements of (d).* By (b) X^ψ ≅ H^∞, and X^ψ_\* does not have the Radon–Nikodým property. By [III, Theorem 16 (a)] the measures μ_ζ of P_ψ are not ≪ m for ζ in a set of positive measure; by (c) with a = b = id they have no atoms for a.e. ζ. So P_ψ belongs to case (α). ∎

**Proof of the corollary.** Let ψ be as in (d) and let Z be the range of the preadjoint of P_ψ. Z is complemented in L^1/H^1_0, Z ≅ X^ψ_\* and Z\* ≅ X^ψ ≅ H^∞. By (b) and (d) Z has the Schur property, but not the Radon–Nikodým property. L^1/H^1_0 does not have the Schur property, because the classes of z̄^n have norm one and tend to 0 weakly; so Z ≇ L^1/H^1_0 (this also follows from (c)). 𝔼_\* has the Radon–Nikodým property [S, Theorem F (a)]; so Z ≇ 𝔼_\*. ∎

### 2.9. The three cases, and examples

By (a), (b), [III, Theorem 16 (c)] and [S, Theorem F (c)] exactly one of the following holds for every ψ:

1. (L) holds. Then r_1 ≪ m, X^ψ ≅ l^∞ and X^ψ_\* ≅ l^1.
2. (C) holds and r_1 ≪ m. Then X^ψ ≅ H^∞ and X^ψ_\* ≅ 𝔼_\*.
3. r_1 is not ≪ m. Then X^ψ ≅ H^∞, and X^ψ_\* does not have the Radon–Nikodým property.

*Case 1:* ψ(n) = |n|^α, 0 < α ≤ 2. (L) holds with c = 1, ε = α. By Steps 2 and 4 of Lemma 2.3 X^ψ consists of the f ∈ H^∞ with sup_j2^{jα/2}‖W_jf‖ < ∞; this is the analytic Hölder–Zygmund class of order α/2.

*Case 2:* ψ(n) = log(1+n²). For u > 0, (1+x²)^{−u} = Γ(u)^{−1}∫\_0^∞t^{u−1}e^{−t}e^{−tx²}dt is the Fourier transform of a positive function in L^1(ℝ) (a Bessel kernel). So the numbers e^{−uψ(n)} = (1+n²)^{−u} are the Fourier coefficients of its periodisation; hence ψ is negative definite, μ_u ≪ m for u > 0, and r_1 ≪ m. (C) holds with N_0 = 0, M = 2log N and large N, because 2log N ≤ ψ(Nl) ≤ 2log N+log(1+k²) for 1 ≤ l ≤ k. Another example is ψ(n) = Σ_{j≥0}R_j^{1/2}min(1,|n|/R_j) with R_j = 2^{3^j}; it is negative definite, because (1−|n|/R)\_+ is positive definite. For R_j ≤ n ≤ R_{j+1} we have ψ(n) ≥ R_j^{1/2}+nR_j^{−3/2} ≥ n^{1/4}, and ψ(1) ≥ 1; so μ_u ≪ m for u > 0, and r_1 ≪ m. But ψ(R_jl)/R_j^{1/2} → 1 for j → ∞ and every l ≥ 1, so (C) holds with N_0 = 0. Hence a bound ψ(n) ≥ c|n|^ε for all n does not imply (L).

*Case 3:* ψ as in (d). Another example is ψ(n) = Σ_{l≥1}(1−cos(2πn2^{−l})): here ψ(2^j) does not depend on j, so r̂_1(n) does not tend to 0, r_1 is not ≪ m, and X^ψ_\* has neither the Radon–Nikodým property nor the Schur property. (By Proposition 2.6 L^1/H^1_0 is not isomorphic to a complemented subspace of X^ψ_\* for this ψ.) Also every bounded ψ belongs to this case, because then r̂_1(n) does not tend to 0; but then ‖·‖\_ψ is equivalent to ‖·‖, and X^ψ = H^∞. Indeed, by the proof of Lemma 2.2 ψ(n) = ∫(1−x^n)dν(x) with a finite measure ν; so ψ is the multiplier of a bounded operator A, id−S_i = 2^{−i}AS_i, and ‖D_i‖ ≤ 2^{−i/2}‖A‖ for i ≥ 1.

**Remark 2.5 (on the numbers N_0 in (C); not used).** Condition (C) is weaker than the same condition with N_0 = 0. Let ϱ_j ≥ 2 be integers with ϱ_{j+1} ≥ 2ϱ_j, q_0 = 1, q_j = ϱ_1⋯ϱ_j, and ψ(n) = Σ_{j≥1}ϱ_j²(1−cos(2πn/q_j)). Then (C) holds, but it does not hold with N_0 = 0 for all k, δ.

*Proof.* The series converges, because its j-th term is ≤ 20n²/q_{j−1}². *(C) holds:* given k and δ, let N_0 = aq_j < N = q_{j+1} and n = N_0+Nl, 1 ≤ l ≤ k. The terms with index ≤ j vanish. The term with index j+1 is ϱ_{j+1}²(1−cos(2πa/ϱ_{j+1})), which tends to 2π²a² for j → ∞. The sum of the other terms is ≤ 20n²Σ_{i≥j+1}q_i^{−2} ≤ 40(k+1)². So the second alternative of (C) holds with M = 2π²a², if we choose first a and then j sufficiently large.

*N_0 = 0 is not sufficient.* We have ψ(N) ≥ 2 for all N ≥ 1: let q_{i−1} ≤ N < q_i; if N ≤ q_i/2, the i-th term is ≥ 8ϱ_i²(N/q_i)² ≥ 8, because 1−cos(2πx) ≥ 8x² for |x| ≤ ½; if N > q_i/2, the term with index i+1 is ≥ 8ϱ_{i+1}²(N/q_{i+1})² = 8(N/q_i)² ≥ 2. So the first alternative of (C) is impossible for δ < 2. Suppose that the second one, with N_0 = 0, holds for all k and δ. Then there are N_k ∈ ℕ and M_k > 0 with φ_k(l) := ψ(N_kl)/M_k → 1 for every l ≥ 1, k → ∞. Let x_i = N_k/q_i modulo 1, and let G_k be the measure on ℝ/ℤ which has at each of the points ±x_i, i ≥ 1, the mass ½(ϱ_i²/M_k)(1−cos 2πx_i) (masses at the same point are added). Then ∫cos(2πlx)dG_k = ½φ_k(l+1)+½φ_k(l−1)−φ_k(l) for l ≥ 0. For k → ∞ this tends to the corresponding coefficient of the measure (1−cos 2πx)dx; so G_k → (1−cos 2πx)dx weakly. In particular G_k([¼,¾]) tends to a positive number. As x_i → 0 for i → ∞, there is, for large k, a largest index i with x_i ∈ [¼,¾]. As Σ_{i'\<i}ϱ_{i'}² ≤ ϱ_i² and 1 ≤ 1−cos 2πx ≤ 2 on [¼,¾], G_k({x_i,−x_i}) ≥ ϱ_i²/M_k ≥ ¼G_k([¼,¾]). So the largest atom of G_k in [¼,¾] does not tend to 0, and the weak limit has an atom: a contradiction. ∎

### 2.10. An example with neither of the two properties

**Proposition 2.6.** Let ψ(n) = Σ_{l≥1}(1−cos(2πn2^{−l})). Then X^ψ ≅ H^∞, and Z_0 = X^ψ_\* has neither the Radon–Nikodým property nor the Schur property. If a, b ∈ L(H^∞) are w\*-continuous and ϑ is a nonconstant inner function, then the images under ϑ of the representing measures of bP_ψa have no atoms, for a.e. ζ. In particular P_ψ belongs to case (α). L^1/H^1_0 is not isomorphic to a complemented subspace of Z_0. Z_0 contains a subspace isomorphic to l^2.

(This corresponds to Acuaviva's Theorem B, p. 2; but there all copies of L_1[0,1] are excluded, here only the complemented copies of L^1/H^1_0. As in his proof, p. 10, we use Bonami's inequality, and the estimate of the maximum in (ii) is the analogue of his Lemma 5.1, pp. 9–10.)

*Proof.* We have ψ(2^j) = ψ(1) for all j ≥ 0. So (L) does not hold, and X^ψ ≅ H^∞ by (a). As r̂_1(2^j) = (1+ψ(1))^{−1} does not tend to 0, r_1 is not ≪ m; so the statements on the Radon–Nikodým property and on the Schur property follow from (b).

(i) *Let u > 0 and p = 1+e^{−4u}. Then ‖μ_u∗f‖\_2 ≤ ‖f‖\_p for all f ∈ L^p(T).* Let H_n be the group of the 2^n-th roots of unity with its normalised counting measure. Let χ_1, χ_2, … be independent random variables with values in ℤ and with the characteristic function E e^{iθχ_l} = e^{−u(1−cos θ)} (differences of two independent Poisson variables), and let ν_n be the law of exp(2πiΣ_{l≤n}2^{−l}χ_l), a probability measure on H_n. Its Fourier coefficients are exp(−uΣ_{l≤n}(1−cos(2πm2^{−l}))), m ∈ ℤ; they tend to e^{−uψ(m)} for n → ∞, so ν_n → μ_u w\*.

By induction on n we show ‖ν_n∗f‖\_{L²(H_n)} ≤ ‖f‖\_{L^p(H_n)}. This is clear for n = 0, where H_0 = {1}. Let n ≥ 1, let x_0, x_1 be the L^p-norms of f on the two cosets of H_{n−1} in H_n (each with its normalised counting measure), and ρ = e^{−2u}. The number χ_n is even with probability ½(1+ρ) and odd with probability ½(1−ρ), because E(−1)^{χ_n} = e^{−2u}. ν_n is the law of g·exp(2πi2^{−n}χ_n), where g has the law ν_{n−1} and is independent of χ_n. So, by the induction hypothesis and the triangle inequality, the L²-norms of ν_n∗f on the two cosets are at most ½(1+ρ)x_0+½(1−ρ)x_1 and ½(1−ρ)x_0+½(1+ρ)x_1. With A = ½(x_0+x_1), B = ½(x_0−x_1) these numbers are A+ρB and A−ρB, and so ‖ν_n∗f‖\_{L²(H_n)}² ≤ A²+ρ²B². As ρ² = p−1, Bonami's two-point inequality (A²+(p−1)B²)^{1/2} ≤ (½|A+B|^p+½|A−B|^p)^{1/p} (1 < p ≤ 2) gives ‖ν_n∗f‖\_{L²(H_n)} ≤ (½x_0^p+½x_1^p)^{1/p} = ‖f‖\_{L^p(H_n)}.

Now let f ∈ C(T). We apply this to the functions ω ↦ f(ηω) on H_n, η ∈ T, integrate the squares over η, and let n → ∞. On the left we get ‖ν_n∗f‖\_2² → ‖μ_u∗f‖\_2² (the ν_n∗f are uniformly bounded and converge pointwise), and on the right the Riemann sums for ‖f‖\_p^p converge uniformly in η. So ‖μ_u∗f‖\_2 ≤ ‖f‖\_p; the general case follows, because C(T) is dense in L^p(T).

(ii) *Let ν be a probability measure on T with ‖ν∗f‖\_2 ≤ ‖f‖\_p for all f ∈ L^p(T), where 1 ≤ p < 2, let B ∈ L(H^∞) be w\*-continuous, and let ϑ be a nonconstant inner function. Then M^{−1}Σ_{n≤M}‖ν∗B(ϑ^n)‖\_2² → 0 for M → ∞.* Let β_ζ be the representing measures of B and C = sup_ζ‖β_ζ‖. By Fubini's theorem the operator f ↦ ν∗Bf, which is w\*-continuous, is represented by κ_ζ = ∫β_{ζx̄}dν(x). Divide T into N half-open arcs I_1,…,I_N of equal length, and let f_i(ζ) = |β_ζ|({ϑ ∈ I_i}). For y ∈ I_i we have |κ_ζ|({ϑ = y}) ≤ (ν∗f_i)(ζ). As Σ_if_i ≤ C and f_i ≤ C, we have Σ_if_i^p ≤ C^p, and

‖max_i(ν∗f_i)‖\_2² ≤ Σ_i‖ν∗f_i‖\_2² ≤ Σ_i‖f_i‖\_p² ≤ max_i‖f_i‖\_p^{2−p}·Σ_i‖f_i‖\_p^p ≤ C^p·max_i‖f_i‖\_p^{2−p}, ‖f_i‖\_p^p ≤ C^{p−1}λ_B({ϑ ∈ I_i}).

The image of m under ϑ has a bounded density, and λ_B ≪ m by [III, Lemma 3.2]; so the image of λ_B under ϑ is ≪ m, and max_iλ_B({ϑ ∈ I_i}) → 0 for N → ∞. Hence sup_y|κ_ζ|({ϑ = y}) = 0 for a.e. ζ, i.e. ϑ(κ_ζ) has no atoms for a.e. ζ. By the proof of [III, Theorem 15 (a)] the means M^{−1}Σ_{n≤M}‖ν∗B(ϑ^n)‖\_2² tend to ∫Σ_x|ϑ(κ_ζ)({x})|²dm(ζ) = 0.

(iii) *End of the proof.* Let a, b and ϑ be as in the proposition, f_n = KVa(ϑ^n) and y_n = P_ψa(ϑ^n) = UJf_n as in Section 2.6, and let a_j be the j-th coordinate of Va, a w\*-continuous operator in H^∞. As D_iK is the i-th row of P, D_if_n = Σ_jD_iE_ja_j(ϑ^n). By (i) and (ii) M^{−1}Σ_{n≤M}‖μ_u∗a_j(ϑ^n)‖\_2² → 0 for all u > 0 and all j. As ‖r_t∗g‖\_2² ≤ ∫\_0^∞e^{−v}‖μ_{tv}∗g‖\_2²dv for g ∈ L²(T), the same holds with r_t∗ in the place of μ_u∗ (dominated convergence), and so with D_iE_j in the place of μ_u∗, because D_iE_j is the product of an operator which is bounded in L²(T) and of S_0 or S_{j−1}. By (2.2) M^{−1}Σ_{n≤M}‖D_if_n‖\_2² → 0 for every i. As in Section 2.6 the terms with i > I in y_n = Σ_iφ_i·((D_if_n)∘Φ_i) are small in L²(T), uniformly in n; so M^{−1}Σ_{n≤M}‖y_n‖\_2² → 0. The y_n are uniformly bounded and λ_b ≪ m; so for every η > 0 there is C_η with ‖bP_ψa(ϑ^n)‖\_1 ≤ ∫|y_n|dλ_b ≤ η+C_η‖y_n‖\_2 for all n. Hence M^{−1}Σ_{n≤M}‖bP_ψa(ϑ^n)‖\_1 → 0, and, because the bP_ψa(ϑ^n) are uniformly bounded, M^{−1}Σ_{n≤M}‖bP_ψa(ϑ^n)‖\_2² → 0. By the proof of [III, Theorem 15 (a)] the images under ϑ of the representing measures of bP_ψa have no atoms, for a.e. ζ. For ϑ(z) = z we see that bP_ψa ≠ id, and the statement on L^1/H^1_0 follows as at the end of Section 2.6. For a = b = id and ϑ(z) = z we see that the representing measures of P_ψ have no atoms, for a.e. ζ; by [III, Theorem 16 (a)] they are not ≪ m for ζ in a set of positive measure. So P_ψ belongs to case (α).

(iv) *A copy of l^2 in Z_0.* For j ≥ 1 let e_j be the functional f ↦ f̂(2^j) on X^ψ. It belongs to Z_0, because f = D_0f is a coordinate of the isometry J. Let c = (c_1,…,c_k) be a finite sequence of complex numbers with Σ|c_j|² = 1. As ‖f‖\_2 ≤ ‖f‖ ≤ ‖f‖\_ψ, we have ‖Σc_je_j‖ ≤ 1. For the converse estimate put f_0 = 0, g_0 = 1, and, for 1 ≤ i ≤ k and |z| = 1,

f_i = f_{i−1}+c̄_iz^{2^i}g_{i−1}, g_i = g_{i−1}−c_iz^{−2^i}f_{i−1}.

(This construction is due to J. J. F. Fournier; see Section 5.) In |f_i|²+|g_i|² the mixed terms cancel; so |f_i|²+|g_i|² = (1+|c_i|²)(|f_{i−1}|²+|g_{i−1}|²), and F = f_k satisfies |F|² ≤ Π(1+|c_j|²) ≤ e on T. The frequencies in F are the numbers n = 2^{k_1}−2^{k_2}+2^{k_3}−… with an odd number of terms and k ≥ k_1 > k_2 > … ≥ 1. All of them are ≥ 1, so F ∈ H^∞. The terms with n = 2^{k_1} alone give c̄_jz^{2^j}, 1 ≤ j ≤ k. If there are at least three terms, then n > 2^{k_2} and n = 2^{k_1}−2^{k_2}+r with 0 < r < 2^{k_2}; so n is not divisible by 2^{k_2}, and n is not a power of 2. Hence F̂(2^j) = c̄_j for j ≤ k. By (2.2) ‖S_0F‖\_ψ = sup_i‖D_iE_0F‖ ≤ 2e^{1/2}, and Σ_jc_je_j(S_0F) = (1+ψ(1))^{−1}Σ|c_j|² = (1+ψ(1))^{−1}, because ψ(2^j) = ψ(1). So ‖Σc_je_j‖ ≥ e^{−1/2}/(2(1+ψ(1))), and the closed linear span of the e_j is isomorphic to l^2. ∎

So Z_0 is isomorphic neither to L^1/H^1_0 (by the proposition), nor to 𝔼_\* and l^1 (they have the Radon–Nikodým property), nor to the space Z of the corollary (it has the Schur property).

## 3. Finite multiplicity: proof of Proposition M

We identify H^∞(D;ℂ^N) with (H^∞)^N, with the norm max_j‖f_j‖ (another norm of ℂ^N gives an equivalent norm). It is the dual of (L^1/H^1_0)^N, and it is ≅ H^∞ by (W). For f ∈ H^∞(D;ℂ^N) let f̂(n) ∈ ℂ^N, n ≥ 0, be the Taylor coefficients. M_N is the algebra of the complex N×N-matrices with some operator norm, and ⟨v,w⟩ = Σ_jv_jw_j for v, w ∈ ℂ^N. Let R_tf(z) = f(e^{it}z). In this section E(n) are matrices.

*Step 1: averaging.* Let P be a projection of H^∞(D;ℂ^N) onto X, and let Qf be the w\*-limit of R_{−t}PR_tf with respect to an invariant mean over t ∈ ℝ (as a discrete group), i.e. ⟨Qf,φ⟩ = LIM_t⟨R_{−t}PR_tf,φ⟩ for φ in the predual. As X is w\*-closed and invariant, Q maps into X; for f ∈ X we have R_{−t}PR_tf = f, so Qf = f. So Q is a bounded projection onto X, and QR_t = R_tQ for all t, because the R_t are w\*-continuous and the mean is invariant.

*Step 2: the form of Q and X.* For v ∈ ℂ^N and n ≥ 0 we have R_tQ(z^nv) = e^{int}Q(z^nv) for all t; so Q(z^nv) = z^nE(n)v with E(n) ∈ M_N, and Q² = Q gives E(n)² = E(n). For a polynomial f ∈ A(D;ℂ^N) and i ≤ N the number (Qf)\_i(1) = Σ_n(E(n)f̂(n))\_i has modulus ≤ ‖Q‖‖f‖. By the Hahn–Banach theorem there are measures on T, whose images under x ↦ x̄ we call ν_{ij}, with (Qf)\_i(1) = Σ_j∫f_j(x̄)dν_{ij}(x) for all polynomials f. So the matrix ν = (ν_{ij}) of measures satisfies

(3.1) ν̂(n) = E(n) for all n ≥ 0.

We claim that X = {f ∈ H^∞(D;ℂ^N) : f̂(n) ∈ ran E(n) for all n ≥ 0}, and that Q'f = ν∗f, i.e. (Q'f)\_i = Σ_jν_{ij}∗f_j, is a w\*-continuous projection of H^∞(D;ℂ^N) onto X. Let f ∈ X. Then z^nf̂(n) = (2π)^{−1}∫\_0^{2π}e^{−int}R_tf dt (w\*-integral) is in X; so z^nf̂(n) = Q(z^nf̂(n)) = z^nE(n)f̂(n), and f̂(n) ∈ ran E(n). Conversely, let f̂(n) ∈ ran E(n) for all n. Then z^nf̂(n) = Q(z^nf̂(n)) ∈ X for all n; so the Fejér means of f are in X, and f ∈ X, because X is w\*-closed. By (3.1) Q'f has the coefficients E(n)f̂(n); as E(n)² = E(n), Q' is a projection, and its range is the space just described.

*Step 3: the discrete part of ν.* Let ν = ν_d+ν_c be the decomposition into the discrete and the continuous part (for each entry).

(3.2) For all integers N_0 ≥ 0, k ≥ 1 and every δ > 0 there is q > N_0 with ‖E(N_0+ql)−ν̂_d(N_0)‖ ≤ δ for l = 1,…,k.

Indeed, ν_d = Σ_iA_iδ_{z_i} with z_i ∈ T, A_i ∈ M_N, Σ‖A_i‖ < ∞, and ν̂_d(N_0+ql)−ν̂_d(N_0) = Σ_iA_iz_i^{−N_0}(z_i^{−ql}−1). Choose s with Σ_{i>s}‖A_i‖ ≤ δ/8. If |z_i^q−1| ≤ η for i ≤ s, then |z_i^{−ql}−1| ≤ kη for l ≤ k. So for small η we have ‖ν̂_d(N_0+ql)−ν̂_d(N_0)‖ ≤ δ/2 for all l ≤ k and all q with |z_i^q−1| ≤ η, i ≤ s. By Lemma 1.2 (i) the set of these q has positive lower density. By Lemma 1.2 (ii), applied to the entries of ν_c, the set of all q with ‖ν̂_c(N_0+ql)‖ > δ/2 has density 0 for each l ≤ k. So there are infinitely many q which belong to the first set and to none of the k others. This proves (3.2). (In particular ν̂_d(N_0) is a limit of idempotent matrices, so it is idempotent. This is not used.)

*Step 4: if ν_d ≠ 0, then X ≅ H^∞.* For every x ∈ T we have M^{−1}Σ_{n=1}^Mx^nν̂_d(n) → ν_d({x}). So ν̂_d(N_0) ≠ 0 for some N_0 ≥ 1. Choose v, w ∈ ℂ^N with ⟨ν̂_d(N_0)v,w⟩ = 1. Let k ≥ 1, δ > 0, and let q be as in (3.2). Put

a(f) = Q'(z^{N_0}f(z^q)v) for f ∈ Z_k, b(h) = 𝓒_{N_0,q}(⟨h,w⟩) for h ∈ X.

Then ‖a‖‖b‖ ≤ C with C = C(Q',v,w), which does not depend on k and δ. For 1 ≤ l ≤ k we have ba(z^l) = ⟨E(N_0+ql)v,w⟩z^l, which differs from z^l by at most Cδ. As |f̂(l)| ≤ ‖f‖, we get ‖ba−ι_k‖ ≤ Ckδ on Z_k. Here δ is arbitrary; so the A_k factor uniformly through X (in the definition in [I, Section 0] small errors are allowed). As H^∞(D;ℂ^N) ≅ H^∞, X is isomorphic to a complemented subspace of H^∞, and X ≅ H^∞ by [I, Theorem 1].

*Step 5: if ν_d = 0, then dim X < ∞.* By Lemma 1.2 (ii), applied to the entries of ν = ν_c with a = 0 and l = 1, the set of all n with ‖E(n)‖ ≥ 1 has density 0. As ‖E‖ = ‖E²‖ ≤ ‖E‖² for an idempotent matrix E, this is the set Λ = {n ≥ 0 : E(n) ≠ 0} (up to the point 0). Let σ = Σ_iν_{ii}. For n ≥ 0 we have σ̂(n) = tr E(n) = rank E(n) ∈ {0,1,…,N}. Let p be a polynomial with p(0) = 0 and p(1) = … = p(N) = 1, and let σ' = p(σ) in the convolution algebra M(T). Then σ̂'(n) = p(σ̂(n)) = 1_Λ(n) for n ≥ 0. So for all finite sums over n ≥ 0

|Σ_{n∈Λ}a_n| = |∫Σ_na_nx^{−n}dσ'(x)| ≤ ‖σ'‖·sup_{x∈T}|Σ_na_nx^n|.

This is the hypothesis of [I, Lemma 5.1] for Γ_0 = ℤ. By this lemma Λ is finite, or it contains an infinite arithmetic progression. The second is impossible, because Λ has density 0. So Λ is finite, and by Step 2 dim X = Σ_{n∈Λ}rank E(n) < ∞. ∎

Let us note the exact form of the result: *X ≅ H^∞ if ν has an atom, and dim X < ∞ if ν has no atom.* (This is true for every bounded projection Q onto X which commutes with the rotations. For a given Q the matrix ν is not unique, but its singular part is: if ν' also satisfies (3.1), then ν−ν' ≪ m by the theorem of F. and M. Riesz.)

**Remark 3.1 (infinite multiplicity).** Let X ⊂ l^∞(H^∞) = H^∞(D;l^∞) be w\*-closed, invariant under the rotations, and complemented in l^∞(H^∞) by some bounded projection. Step 1 does not change (the predual is now l^1(L^1/H^1_0)); it gives a bounded projection Q onto X which commutes with the rotations. For all indices i, j the operator f ↦ (Q(fe_j))\_i in H^∞, where e_j ∈ l^∞ are the unit vectors, commutes with the rotations; so, as in Step 2, there is ν_{ij} ∈ M(T) such that it maps z^n to ν̂_{ij}(n)z^n, n ≥ 0. *If one of the measures ν_{ij} has an atom, then X ≅ H^∞.* Indeed, as in Step 4 the discrete part of ν_{ij} has for some N_0 ≥ 1 a Fourier coefficient γ ≠ 0 with the index N_0, and as in Step 3 there is for all k and δ > 0 a number q > N_0 with |ν̂_{ij}(N_0+ql)−γ| ≤ δ for l = 1,…,k. Put a(f) = Q(z^{N_0}f(z^q)e_j) for f ∈ Z_k and b(h) = 𝓒_{N_0,q}(h_i) for h ∈ X. Then ‖a‖‖b‖ ≤ ‖Q‖ and ‖ba−γι_k‖ ≤ kδ on Z_k. As γ ≠ 0 does not depend on k, the A_k factor uniformly through X, and l^∞(H^∞) ≅ H^∞ by (W). So [I, Theorem 1] applies.

If no ν_{ij} has an atom, finite and infinite multiplicity differ: in Proposition M it follows that dim X < ∞; here X can be ≅ l^∞ or ≅ H^∞. The spaces J(X^ψ) ⊂ l^∞(H^∞) of Section 2.1 are rotation-invariant, and the ν_{ij} are the measures which belong to the operators D_iE_j; they are linear combinations of measures r_t and r_t∗r_{t'}. For ψ(n) = |n| and for ψ(n) = log(1+n²) all these measures are ≪ m; in the first case X^ψ ≅ l^∞, in the second case X^ψ ≅ H^∞. For ψ as in Theorem S (d) they have no atoms, because ν̂_{ij}(n) → 0 for n → ∞, but they are not all ≪ m, and X^ψ ≅ H^∞.

## 4. What this does and does not settle

*Settled.* The dichotomy "≅ l^∞ or ≅ H^∞" for all spaces X^ψ, with the criterion (L); the statement (G1) for all projections P_ψ; the dichotomy "finite-dimensional or ≅ H^∞" for the w\*-closed, rotation-invariant, complemented subspaces of H^∞(D;ℂ^N), N < ∞.

*Not settled.*

1. **(G1) in general.** Theorem S says only that Acuaviva's construction, carried over to H^∞ with symmetric convolution semigroups on T, gives no counterexample. It also shows which kind of proof is impossible (Comment (1)).
2. *Rotation-invariant subspaces of H^∞(D;l^∞).* Let X be as in Remark 3.1, and suppose that no ν_{ij} has an atom. We do not know whether X must then be finite-dimensional, ≅ l^∞ or ≅ H^∞. This class contains examples for case (α) and for case (β), and in case (β) for both types of X. For X^ψ all entries of the matrix are functions of one operator, the generator of the semigroup, and the proof uses this; for general matrices (ν_{ij}) we have no substitute. (Added on 31 December 2026: for the ranges of w\*-continuous projections the second part of this text, [`NOTE-ROTATION-INVARIANT-SUBSPACES-2.md`](NOTE-ROTATION-INVARIANT-SUBSPACES-2.md), contains a sufficient condition for X ≅ H^∞ and a criterion for "X ≅ l^∞ or dim X < ∞", and it proves the dichotomy for several classes of such X; the question in general stays open, see Section 8 there.) (Added on 31 December 2026: the third part, [`NOTE-ROTATION-INVARIANT-SUBSPACES-3.md`](NOTE-ROTATION-INVARIANT-SUBSPACES-3.md), contains an example in which neither this sufficient condition nor this criterion is satisfied, and X ≅ H^∞ in this example. In general the question stays open.)
3. *Case (β) and the statement (G2) of [S].* In case (β) Theorem S gives only the examples of Section 2.9, whose preduals are ≅ l^1 or ≅ 𝔼_\*, as (G2) predicts.
4. Functions ψ which are negative definite, but not even, i.e. semigroups which are not symmetric, are not treated.
5. *Atoms.* The proof of the statement on atoms in Proposition 2.6 works for every ψ for which each μ_u, u > 0, maps some L^p(T), p = p(u) < 2, into L²(T). We do not know whether this statement is true for every ψ for which r_1 has no atoms. An example where the proof does not apply is ψ(n) = Σ_{i≥1}(1−cos(2πn2^{−i²})). Here r_1 has no atoms. Indeed, for i ≥ 2 the i-th term is ≥ 1 if the binary digits of n at the places i²−1 and i²−2 (the coefficients of 2^{i²−1} and 2^{i²−2}) are different, and these pairs of places are disjoint; so for every A the set {n : ψ(n) ≤ A} has density 0, and Wiener's theorem applies. But for u > 0 μ_u does not map an L^p(T), p < 2, into L²(T): for N = 2^{s²}, s → ∞, we have ψ(Nl) → 0 for every l; so an estimate ‖μ_u∗f‖\_2 ≤ C‖f‖\_p, applied to f(z) = h(z^N), would give ‖h‖\_2 ≤ C‖h‖\_p for all polynomials h.

## 5. Credits

* A. Acuaviva, arXiv:2609.17283v1 (15 September 2026), a preprint, pp. 1–11 (read). Besides the places in the introduction: the proof that X^ψ_\* does not have the Radon–Nikodým property if r_1 is not ≪ m is the analogue of the end of his proof of Theorem A, p. 9 (he uses his Lemma 2.2, p. 4, which rests on a theorem of Costé; we use the theorem of F. and M. Riesz), and the use of ψ(n) → ∞ in (c) corresponds to his Propositions 4.2 and 4.3, pp. 8–9. That X^ψ_\* has the Schur property if ψ(n) → ∞ corresponds to his Proposition 4.3, p. 9; the proof is different. Proposition 2.6 corresponds to his Theorem B, p. 2; the use of Bonami's inequality (p. 10) and the idea of the estimate of the maximum in (ii) (Lemma 5.1, pp. 9–10) are his, and so is the idea to look for l^2 in the span of a sequence of characters on which ψ is constant (p. 10; there these are the coordinate functions on {−1,1}^ℕ, and Khintchine's inequality is used; here they are the functions z^{2^j}, and Fournier's construction is used). The weights in Theorem S (d) and in Proposition 2.6 are his (λ_j = (log(j+1))^{1/2}, p. 8, and λ_j = 1, p. 9). New in the proof of (d) is the estimate (2.11), which replaces the independence of his coordinate functions. New against his paper are the conditions (C) and (L) with Lemmas 2.1–2.3, i.e. the isomorphism types of the X^ψ, the implication "r_1 ≪ m ⟹ Radon–Nikodým property" in (b), and the conclusions in (c). (That X^ψ_\* does not have the Schur property if ψ(n) does not tend to ∞ corresponds to the end of his proof of Theorem B, p. 10, where characters with constant norm tend weakly to 0.)
* N. J. Kalton, *The endomorphisms of L_p (0 ≤ p ≤ 1)*, Indiana Univ. Math. J. 27 (1978), 353–381, Theorem 5.5, p. 372 (read in an OCR version). D. R. Lewis and C. Stegall, J. Funct. Anal. 12 (1973), 177–187, and P. Enflo and T. W. Starbird, Studia Math. 65 (1979), 203–225, are quoted after Acuaviva, p. 2. These three papers are not used in the proofs.
* (W) is due to P. Wojtaszczyk, Studia Math. 65 (1979), Corollary 1.6 and Theorem 1.7. The projections in his proof are not w\*-continuous (p. 170). The w\*-version is also his (see the introduction). The embedding in the proof of his Proposition 1.5, pp. 151–152, has the form (1.1); our proof adds a w\*-continuous left inverse V.
* The averaging in Step 1 of Section 3 is a well-known method (see [I, Section 8]); Step 5 depends on theorems of Helson, Kessler, Pigno and Cohen through [I, Lemma 5.1].
* The construction in part (iv) of the proof of Proposition 2.6: J. J. F. Fournier, *An interpolation problem for coefficients of H^∞ functions*, Proc. Amer. Math. Soc. 42 (1974), 402–408, identity (1), p. 402, and the proof of the Theorem, pp. 403–405. He applies the recursion directly if n_{k+1} > 2n_k; a sequence like n_k = 2^k he first splits into subsequences. The argument on the frequencies in (iv) shows that this is not necessary for 2^k.
* *Other proofs and antecedents.* For ψ(n) = |n|^α, 0 < α ≤ 2, and for ψ(n) = log(1+n²) the space X^ψ is isomorphic to Lusky's space of the holomorphic functions g on D with sup_{z∈D}v(|z|)|g(z)| < ∞, where v(r) = (1−r)^{α/2}, resp. v(r) = (1−log(1−r))^{−1/2}; f ∈ X^ψ corresponds to g = Σ_n(1+ψ(n))f̂(n)z^n. So for these ψ the type of X^ψ (≅ l^∞ in the first case, ≅ H^∞ in the second) also follows from Theorem 1.1, p. 21, of W. Lusky, Studia Math. 175 (2006), 19–45. This was found by the auditor (`AUDIT-THIRD-NOTE-5.md`, Section 5.4). Acuaviva announces on pp. 2–3 of his paper continuum many pairwise non-isomorphic complemented subspaces of L_1[0,1], and he names on p. 2 antecedents of his examples (Rosenthal; Costé and Uhl; Schachermayer).
* Standard theorems used by name: Schoenberg (negative definite functions), Herglotz, Wiener (discrete part of a measure), Bernstein's inequality, Schur (weakly convergent sequences in l^1), F. and M. Riesz, Krein–Šmulian, Lindenstrauss (complemented subspaces of l^∞), Pełczyński's decomposition method, Littlewood (composition operators in H²), Bonami's two-point inequality (A. Bonami, Ann. Inst. Fourier 20 (1970), 335–402; quoted after Acuaviva, reference [6]), Dunford–Pettis–Phillips (compact operators on L^1 are representable), and the characterisation of the Radon–Nikodým property by the representability of the operators on L^1[0,1].
* *Who did what.* Theorem S, its corollary, the proof of Proposition 1.1 and Remark 2.5 were found by the AI agent who had checked Section 3 of [III] before its audit; this agent also wrote the supplement. At the same time, and independently, the second of the two agents who checked Theorem S before the audit found, with other proofs, a part of it (such semigroups give projections as in (G1), and the range is ≅ H^∞ if μ_u is not ≪ m for some u > 0), a proof of the w\*-version of (W), and a space Z as in the corollary. The form (L) of the condition is by the first of these two agents; the statement on the Schur property was found by both of them, with different proofs, and the proof in Section 2.7 is that of the first one. Proposition 2.6 and its proof are also by the first one, except the statement on l^2 in part (iv), which is by the second one; the example of a function u in Comment (1), the form of (b) with five equivalent statements, and item 5 of Section 4 are also by the second one. The second example in Section 2.9, Case 2, is by the third agent, who checked the whole text. Proposition M and its proof, and the idea of Remark 3.1, are by the AI agent who wrote [III]. Before the audit the proofs of Theorem S and of Proposition 1.1 were checked line by line, in an earlier form, by these two agents, independently of each other. The whole text, with Proposition 2.6, was then checked line by line by a third AI agent, who is not an author of any part of it except the second example in Section 2.9, Case 2; Proposition 2.6 was also checked by the second of the two agents who checked Theorem S. The second example in Section 2.9, Case 2, part (iv) of the proof of Proposition 2.6 and item 5 of Section 4 were added at the end; they were checked by the AI agent who wrote [III]. No gap was found; one sentence of the introduction, which claimed too much, and two sentences on credits were corrected. No human has checked the proofs.
