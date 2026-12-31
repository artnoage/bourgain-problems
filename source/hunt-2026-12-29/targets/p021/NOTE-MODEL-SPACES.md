*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build) together with several other AI agents, as the first supplement to [`NOTE-ALL-NORM-ONE-PROJECTIONS.md`](NOTE-ALL-NORM-ONE-PROJECTIONS.md), which does not use it. It treats the question which of the spaces K_θ^∞ are complemented in H^∞. It gives a sufficient condition and two counterexamples, but no complete answer. Another AI agent, who had no part in writing it, audited the complete text in a hostile way (`AUDIT-THIRD-NOTE-3.md`). The auditor found the text valid with minor fixes: there was no gap, and no statement had to be changed. In an infinite product constants of modulus 1 were missing; this is corrected in this version, and a remark on the constants is added. The text is not refereed, and no human has checked it. sha256 of the audited version: 7e00aba3226e5b2c8a696507ad07f28ab8cf81597d3f9c5f2e5d77346153a4b5.*

# Supplement to the third note: which spaces K_θ^∞ are complemented in H^∞?

(The third note, [`NOTE-ALL-NORM-ONE-PROJECTIONS.md`](NOTE-ALL-NORM-ONE-PROJECTIONS.md), is quoted as [III]; it does not use this supplement. The notation is that of Sections 6 to 8 of [III]: K_θ^∞ = H^∞∩θ·conj(H_0^∞); Λ is the zero sequence of θ, with multiplicities; h_w(ζ) = (ζ−w)/(1−w̄ζ), κ_w = h_w^{-1}, ρ(z,λ) = |h_λ(z)|, B(λ) = {z : ρ(z,λ) ≤ 1/2}, M = sup_zΣ_λ(1−ρ(z,λ)²); CN = finite product of interpolating Blaschke products and single Blaschke factors; P_− and P_+ are the orthogonal projections of L²(T) onto conj(H_0²) and H²; C denotes constants which depend only on the data named in the text.)

By [III, Theorem 19] K_θ^∞ is complemented in H^∞ if and only if it is finite-dimensional or ≅ l^∞, and then θ is a CN Blaschke product. By [III, Theorem 20] the condition

(L) sup_{w∈D} Σ_{λ∈Λ} (1−|h_w(λ)|²)·log(e/(1−|h_w(λ)|²)) < ∞

is necessary. Here we prove a sufficient condition, we show that (L) is not sufficient, and that the property is not inherited by divisors of θ. A complete characterisation is not known to us.

**Proposition C (sufficient condition).** K_θ^∞ is complemented in H^∞ if θ is a Blaschke product and Λ is the union (with multiplicities) of two sequences Λ_1 and Λ_2, one of which may be empty, such that  
 (a) sup_{ζ∈T} Σ_{λ∈Λ_1} (1−|λ|)/|ζ−λ| < ∞ (uniform Frostman condition), and  
 (b) Λ_2 is the zero sequence of a CN Blaschke product and is contained in a finite union of Stolz angles.  
There is an explicit projection h ↦ h−ϑP_+(h/ϑ) with ϑ = θω ∈ H^∞, where ω is bounded and zero-free in |z| > 1 (ω = 1 if Λ_2 = ∅). By [III, Theorem 19], K_θ^∞ is then finite-dimensional or ≅ l^∞.

**Proposition D.** (L) is not sufficient: there is an interpolating Blaschke product θ which satisfies (L), but for which K_θ^∞ is not complemented in H^∞.

**Proposition E.** Complementedness is not inherited by divisors: there are a Blaschke product θ and a divisor θ_0 of θ such that K_θ^∞ is complemented in H^∞, but K_{θ_0}^∞ is not. So no condition on Λ which is inherited by subsets of Λ (as CN, (L), or the condition of Proposition C) is equivalent to the complementedness of K_θ^∞.

## S1. Proof of Proposition C

**Lemma S1.1.** Let θ be a Blaschke product, let θ_N (N ≥ 1) be finite subproducts of θ, normalised so that θ_N → θ in L²(T), and let ω_N be rational functions whose zeros and poles lie in D and which are finite and ≠ 0 at ∞, such that θ_Nω_N has no poles in D. Suppose that there are a constant C and functions ω, g_0 on T, g_0 ∈ L²(T), with

(S1.1) |ω_N| ≤ C and |ω_N|^{−1} ≤ g_0 a.e. on T, ω_N → ω a.e. on T;  
(S1.2) |ω_N·P_−(h/(θ_Nω_N))| ≤ C‖h‖ a.e. on T (h ∈ H^∞, N ≥ 1).

Then Rh = θω·P_−(θ̄h/ω) is a bounded projection of H^∞ onto K_θ^∞. Moreover ϑ := θω ∈ H^∞, Rh = h−ϑP_+(h/ϑ), and the kernel of R is H^∞∩ϑH².

*Proof.* ω_N and 1/ω_N are analytic in {|z| ≥ 1}∪{∞}, so they belong to conj(H^∞); and θ_Nω_N ∈ H^∞. We pass to a subsequence with θ_N → θ a.e. The functions θ_Nω_N are bounded by C on T and converge a.e. to θω; so ϑ = θω ∈ H^∞. In the same way ω ∈ conj(H^∞). Let h ∈ H^∞. On T h/(θ_Nω_N) = conj(θ_N)h/ω_N → θ̄h/ω = h/ϑ a.e., with the majorant ‖h‖g_0; so there is convergence in L²(T), and P_−(h/(θ_Nω_N)) → P_−(h/ϑ) in L²(T). By (S1.2) |Rh| = |ωP_−(h/ϑ)| ≤ C‖h‖ a.e. Next, Rh = ϑP_−(h/ϑ) = h−ϑP_+(h/ϑ) ∈ H² and θ̄Rh = ωP_−(h/ϑ) ∈ conj(H_0²). Hence Rh ∈ K_θ^∞. If h ∈ K_θ^∞, then θ̄h ∈ conj(H_0²), so θ̄h/ω_N ∈ conj(H_0²) and in the limit θ̄h/ω ∈ conj(H_0²); thus Rh = θω·θ̄h/ω = h. Finally Rh = 0 iff P_−(h/ϑ) = 0 iff h ∈ ϑH². ∎

**Proof of Proposition C.** Let F_0 be the supremum in (a).

*Reductions.* Let z ∈ D, z = |z|η, η ∈ T. As |z−λ| ≤ |1−z̄λ| and 1−|z| ≤ |1−z̄λ|, we have |η−λ| ≤ 2|1−z̄λ| and 1−ρ(z,λ)² = (1−|z|²)(1−|λ|²)/|1−z̄λ|² ≤ 4(1−|λ|)/|1−z̄λ| ≤ 8(1−|λ|)/|η−λ|. So Σ_{λ∈Λ_1}(1−ρ(z,λ)²) ≤ 8F_0; hence the number M of [III, (7.2)] is finite and θ is CN. Finite sequences satisfy (a), because (1−|λ|)/|ζ−λ| ≤ 1; so we may move finitely many elements from Λ_2 to Λ_1. If Λ_2 is finite, we take Λ_2 = ∅, ω_N = G_N = 1 and n_N = 0 below; then (S1.1) is trivial and we pass directly to the proof of (S1.2). Otherwise let Λ_2 ⊂ {z ∈ D : |z−ξ_q| ≤ A(1−|z|) for some q ≤ n}, ξ_1,…,ξ_n ∈ T distinct.

*Geometry.* For 0 < φ < π/2 let S_φ(ξ) = {ξ(1−se^{iψ}) : 0 < s ≤ cos φ, |ψ| ≤ φ}. For z = ξ(1−se^{iψ}) we have 1−|z|² = 2s·cos ψ−s². So

(S1.3) if z ∈ S_φ(ξ), |z−ξ| = s, then 1−|z|² ≥ s·cos φ; and |ζ−z| ≥ c_φ(s+|ζ−ξ|) for ζ ∈ T

(for the second inequality use |ζ−z| ≥ 1−|z| ≥ ½s·cos φ and |ζ−ξ| ≤ |ζ−z|+s). If |z−ξ| ≤ A(1−|z|), then s ≤ A(2s·cos ψ−s²), so cos ψ ≥ 1/(2A); thus with φ = arccos(1/(2A)) the Stolz angle {|z−ξ| ≤ A(1−|z|)} is contained in S_φ(ξ) up to a compact subset of D. Fix r_0 ∈ (0,½cos φ] such that the discs {|z−ξ_q| ≤ 4r_0} are pairwise disjoint. All but finitely many elements of Λ_2 lie in the union of the sets S_φ(ξ_q)∩{|z−ξ_q| ≤ r_0}; we move the others to Λ_1. So Λ_2 is the disjoint union of sequences Λ_{2,q} ⊂ S_φ(ξ_q)∩{|z−ξ_q| ≤ r_0}, q ≤ n. For λ ∈ Λ_{2,q} let s_λ = |λ−ξ_q|. In this proof C, c > 0 denote constants which do not depend on h, N, λ, μ, ζ, u. There is a number n_0 such that

(S1.4) for all q and all t > 0 at most n_0 elements λ of Λ_{2,q} satisfy t ≤ s_λ < 2t.

Indeed, by (S1.3) 1−|λ| ≥ ½t·cos φ for these λ, and by [III, (7.2)] the sum of the numbers 1−|λ| is ≤ 10Mt.

*The functions ω_N.* Let 0 < ε ≤ (cos φ)/4; two more smallness conditions on ε, which depend only on φ and n_0, follow. For λ ∈ Λ_{2,q} put λ̃ = λ+ε(ξ_q−λ). Then ξ_q−λ̃ = (1−ε)(ξ_q−λ), so λ̃ ∈ S_φ(ξ_q) and |λ̃−ξ_q| = (1−ε)s_λ. Let Λ_2^N consist of the first N elements of Λ_2 in a fixed enumeration, and

 ω_N(w) = Π_{λ∈Λ_2^N}(w−λ̃)/(w−λ), G_N(u) = conj(ω_N(1/ū)) = Π_{λ∈Λ_2^N}(1−conj(λ̃)u)/(1−λ̄u).

G_N is analytic and zero-free on the closed disc D̄, and |G_N| = |ω_N| on T. Let λ ∈ Λ_{2,q}, u ∈ D̄, s = s_λ, σ = |u−ξ_q| > 0. By (S1.3) |1−λ̄u| ≥ 1−|λ| ≥ ½s·cos φ, and σ ≤ |u−λ|+s ≤ |1−λ̄u|+s; so |1−λ̄u| ≥ c_φ(σ+s). As

 (1−conj(λ̃)u)/(1−λ̄u) = 1−ε·conj(ξ_q−λ)u/(1−λ̄u) = (1−ε)+ε(1−conj(ξ_q)u)/(1−λ̄u),

this quotient is 1+O(ε·s/σ) if s < σ, and (1−ε)(1+O(ε·σ/s)) if s ≥ σ, with constants in O(·) which depend only on φ. Let ε be so small that these O-terms have modulus ≤ 1/2. By (S1.4) Σ_{λ∈Λ_{2,q}}min(s_λ/σ,σ/s_λ) ≤ C. So with N_q(t) = #{λ ∈ Λ_2^N∩Λ_{2,q} : s_λ ≥ t} (t > 0) we get

(S1.5) c(1−ε)^{n_N(u)} ≤ |G_N(u)| ≤ C(1−ε)^{n_N(u)}, n_N(u) := Σ_qN_q(|u−ξ_q|) (u ∈ D̄∖{ξ_1,…,ξ_n}).

N_q(t) = 0 for t > r_0; so at most one q contributes to n_N(u). By (S1.4) N_q(t) ≤ N_q(t')+n_0(1+log_2(t'/t)) for 0 < t ≤ t'. Let ε be so small that (1−ε)^{−n_0} ≤ 2^{2/5}; then

(S1.6) (1−ε)^{N_q(t')−N_q(t)} ≤ 2(t'/t)^{2/5} (0 < t ≤ t').

*Proof of (S1.1).* By (S1.5) |ω_N| = |G_N| ≤ C on T, and by (S1.5) and (S1.6) with t' = 2 we have |ω_N(ζ)|^{−1} ≤ g_0(ζ) := C(1+Σ_q|ζ−ξ_q|^{−2/5}), a function in L²(T). As (w−λ̃)/(w−λ) = 1−ε(ξ_q−λ)/(w−λ) for λ ∈ Λ_{2,q}, and Σ_{λ∈Λ_2}s_λ < ∞ by (S1.4), the ω_N converge locally uniformly in the complement of Λ_2∪{ξ_1,…,ξ_n} to a function ω, which has zeros only at the points λ̃. So (S1.1) holds. As |ω_N(1/ū)| = |G_N(u)| ≤ C for u ∈ D, ω is bounded in |z| > 1.

*Proof of (S1.2).* Let θ_N be the product of the Blaschke factors of θ belonging to the first N elements of Λ_1 and to Λ_2^N, normalised as in Lemma S1.1, and ϑ_N = θ_Nω_N. As P_−(h/ϑ_N) = P_−(zh/(zϑ_N)), it suffices to prove (S1.2) for zθ_N instead of θ_N. So we add the point 0 to Λ_1 (this changes F_0 and M at most by 1) and assume that θ_N contains the factor z. Since

 (w−λ)/(1−λ̄w)·(w−λ̃)/(w−λ) = (w−λ̃)/(1−conj(λ̃)w)·(1−conj(λ̃)w)/(1−λ̄w),

we have ϑ_N = c_Nθ̃_NG_N, |c_N| = 1, where θ̃_N is the Blaschke product whose zeros μ are the zeros of θ_N coming from Λ_1 (among them 0) and the points λ̃, λ ∈ Λ_2^N. For λ ∈ Λ_2 we have δ := ρ(λ,λ̃) ≤ |λ−λ̃|/(1−|λ|) ≤ 2ε/cos φ ≤ 1/2; with a = ρ(z,λ̃) it follows that ρ(z,λ) ≤ (a+δ)/(1+aδ) and 1−ρ(z,λ)² ≥ (1−a²)(1−δ²)/(1+aδ)² ≥ (1−ρ(z,λ̃)²)/3. So the numbers M belonging to θ̃_N are bounded, and [III, (7.2)], [III, (7.3)] and [III, Lemma 7.1] can be applied to θ̃_N with constants which do not depend on N (the constants there can be taken nondecreasing in M).

Let h ∈ H^∞, ζ ∈ T, z = rζ, r > 1. On T h/ϑ_N = c̄_N·conj(θ̃_N)·h/G_N. So the analytic extension of P_−(h/ϑ_N) to |z| > 1 is

 P_−(h/ϑ_N)(z) = ∫\_T(h/ϑ_N)(u)·u/(z−u) dm(u) = c̄_N∫\_Tconj(θ̃_N)F dm, F(u) = h(u)u/(G_N(u)(z−u)), F ∈ H^∞.

By [III, Lemma 7.1] its modulus is ≤ C‖h‖Σ_μ(1−|μ|)·sup_{u∈B(μ)}(|G_N(u)||z−u|)^{−1}, and |ζ−u| ≤ (r−1)+|z−u| ≤ 2|z−u| for u ∈ D. Let r → 1 and multiply by |ω_N(ζ)| = |G_N(ζ)|. By (S1.5) we get for almost every ζ ∈ T

(S1.7) |ω_N(ζ)P_−(h/ϑ_N)(ζ)| ≤ C‖h‖Σ_μ(1−|μ|)·sup_{u∈B(μ)}(1−ε)^{n_N(ζ)−n_N(u)}|ζ−u|^{−1}.

We show that the sum in (S1.7) is ≤ C. By [III, (7.3)] |ζ−μ| ≤ 3|ζ−u| and |ξ_q−μ| ≤ 3|ξ_q−u| for u ∈ B(μ).

*The zeros μ ∈ Λ_1.* Let u ∈ B(μ). If n_N(u) ≤ n_N(ζ)+2n_0, then (1−ε)^{n_N(ζ)−n_N(u)}|ζ−u|^{−1} ≤ C|ζ−μ|^{−1}. Otherwise n_N(u) > 0, so n_N(u) = N_p(|u−ξ_p|) for some p. Let t = |ζ−ξ_p|. As N_p(t/4) ≤ N_p(t)+2n_0 ≤ n_N(ζ)+2n_0 < N_p(|u−ξ_p|), we have |u−ξ_p| < t/4, hence |μ−ξ_p| < t and |ζ−u| > t/2; so by (S1.6)

 (1−ε)^{n_N(ζ)−n_N(u)}|ζ−u|^{−1} ≤ 2(t/|u−ξ_p|)^{2/5}·2/t ≤ Ct^{−3/5}|μ−ξ_p|^{−2/5}.

By [III, (7.2)] Σ_{μ : |μ−ξ_p|\<t}(1−|μ|)|μ−ξ_p|^{−2/5} ≤ Σ_{i≥0}(2^{−i−1}t)^{−2/5}·C2^{−i}t ≤ Ct^{3/5}. So the zeros μ ∈ Λ_1 contribute to the sum in (S1.7) at most CΣ_{μ∈Λ_1}(1−|μ|)/|ζ−μ|+C ≤ C(F_0+1).

*The zeros μ = λ̃, λ ∈ Λ_2^N∩Λ_{2,p}.* Let u ∈ B(μ), s = s_λ, t = |ζ−ξ_p|. By [III, (7.3)] |u−μ| ≤ 1−|μ|² ≤ 2|μ−ξ_p|, so |u−ξ_p| ≤ 3|μ−ξ_p| ≤ 3r_0; and |u−ξ_p| ≥ |μ−ξ_p|/3 ≥ s/4. So only q = p can contribute to n_N(u), and n_N(u) = N_p(|u−ξ_p|) ≤ N_p(s/4) ≤ N_p(s)+2n_0, whereas n_N(ζ) ≥ N_p(t). By (S1.3) |ζ−μ| ≥ c(s+t), and 1−|μ| ≤ |μ−ξ_p| ≤ s. So μ contributes to the sum in (S1.7) at most

 C·(s/(s+t))·(1−ε)^{N_p(t)−N_p(s)}.

If s < t, this is ≤ C(s/t)^{3/5} by (S1.6), and by (S1.4) the sum over these λ is ≤ C. If s ≥ t, this is ≤ C(1−ε)^{j(λ)}, where j(λ) = N_p(t)−N_p(s_λ) = #{λ' ∈ Λ_2^N∩Λ_{2,p} : t ≤ s_{λ'} < s_λ}. Arrange the λ with s_λ ≥ t in such a way that s_λ is nondecreasing; for the i-th of them j(λ) ≥ i−n_0 by (S1.4). So the sum over these λ is ≤ CΣ_{i≥1}(1−ε)^{i−n_0} ≤ C. Summation over p ≤ n completes the proof of (S1.2), and Lemma S1.1 gives Proposition C. ∎

*Remark (the factor ω is necessary).* Let θ be CN with infinitely many zeros in a Stolz angle at ξ ∈ T. Then Λ does not satisfy the uniform Frostman condition, and h ↦ θP_−(θ̄h) = h−θP_+(θ̄h) is unbounded on H^∞; hence no bounded projection of H^∞ onto K_θ^∞ has the kernel θH^∞ (it would be this operator). In fact, choose zeros λ_1,λ_2,… of θ in the Stolz angle with |λ_{j+1}−ξ| ≤ ½|λ_j−ξ|; they are the zeros of an interpolating Blaschke product θ_1, θ = θ_1θ_2. For given n choose h_1 ∈ H^∞, ‖h_1‖ ≤ C, with |h_1(λ_j)| = 1 for j ≤ n, h_1(λ_j) = 0 for j > n, and suitable arguments. Then h_1/θ_1−u_n, u_n(ζ) = Σ_{j≤n}h_1(λ_j)/(θ_1'(λ_j)(ζ−λ_j)), is in H^∞; so for h = θ_2h_1 we have P_−(θ̄h) = P_−(conj(θ_1)h_1) = u_n, a continuous function on T, and |u_n(ξ)| = Σ_{j≤n}1/(|θ_1'(λ_j)||ξ−λ_j|) ≥ Σ_{j≤n}(1−|λ_j|²)/|ξ−λ_j| ≥ cn.

## S2. (L) is not sufficient: proof of Proposition D

**Proposition D.** There is an interpolating Blaschke product θ which satisfies (L), but for which K_θ^∞ is not complemented in H^∞.

In this section C_0, c_0 > 0 are numerical constants.

**Step 1 (a finite-dimensional space).** Let 0 < κ < 1 and k ≥ 1. *Nodes* are the words J ∈ {±1}^n, 0 ≤ n < k, |J| := n; *leaves* are the words ϖ ∈ {±1}^k. J ≺ ϖ means that J is an initial segment of ϖ. Let h_J(ϖ) = ϖ_{|J|+1} if J ≺ ϖ, h_J(ϖ) = 0 otherwise. The 2^k functions 1, h_J are an orthogonal basis of the space of functions on the leaves. So each such function can be written uniquely as F = a_0+κΣ_Jb_Jh_J; let b(F) = (b_J)\_J and

 Z(κ,k) = {(F,b(F))} ⊂ W := l^∞(leaves)⊕\_∞l^∞(nodes).

(S2.1) Every projection Q of W onto Z(κ,k) has norm ‖Q‖ ≥ kκ/(1+kκ²).

*Proof.* For a node J let g_J be the involution of the set of all nodes and leaves which changes the sign of the letter number |J|+1 in the words having J as a proper initial segment and fixes all other words. Then h_I∘g_J = h_{g_JI} for I ≠ J, and h_J∘g_J = −h_J. So the isometry G_J(F,b) = (F∘g_J,b'), b'\_I = b_{g_JI} for I ≠ J, b'\_J = −b_J, maps Z(κ,k) onto itself; it does not change a_0. The G_J generate a finite group of isometries of W (signed permutations). The mean value of G^{−1}QG over this group is a projection onto Z(κ,k) of norm ≤ ‖Q‖ which commutes with all G_J. So we may assume that Q commutes with all G_J.

Fix J, let u = (h_J,0) or u = (0,δ_J), and let Qu = (F,b(F)), F = a_0+κΣb_Ih_I. If I ≠ J and I is not an initial segment of J, then G_Iu = u, hence b_I = −b_I = 0. Moreover G_Ju = −u, so G_JQu = −Qu; G_J does not change a_0 and b_I for the proper initial segments I of J; so these numbers are 0, too. Thus Qu is a multiple of (κh_J,δ_J):

 Q(h_J,0) = x_Jκ^{−1}(κh_J,δ_J), Q(0,δ_J) = y_J(κh_J,δ_J), and x_J+y_J = 1 because (κh_J,δ_J) ∈ Z(κ,k).

As ‖(h_J,0)‖ = 1, we have |x_J| ≤ κ‖Q‖. Let ϖ be a leaf. The element (0,Σ_{J≺ϖ}ϖ_{|J|+1}δ_J) has norm 1, and the first component of its image has at ϖ the value κΣ_{J≺ϖ}y_J = κΣ_{J≺ϖ}(1−x_J). So ‖Q‖ ≥ kκ(1−κ‖Q‖). ∎

**Step 2 (realisation by zeros).** Let ℂ_+ be the upper half-plane. For a finite Blaschke product B of ℂ_+ with simple zeros λ_1,…,λ_d let E⁺\_B = conj(H^∞(ℂ_+))∩B̄H^∞(ℂ_+) ⊂ L^∞(ℝ). Each e ∈ E⁺\_B extends to a meromorphic function in ℂ which is bounded near ∞ and has at most simple poles, at the points λ_j. So E⁺\_B = span{1,1/(x−λ_1),…,1/(x−λ_d)}.

Let 0 < κ ≤ 1/4, k = ⌈κ^{−3/2}⌉, R = 16k. Then kκ² ≤ κ^{1/2}+κ² ≤ 1 and kκ ≥ κ^{−1/2}. Let ℓ_n = R^{−n}, let x_J = Σ_{i=1}^{|J|}J_iℓ_{i−1} for every word J = (J_1,J_2,…) of length ≤ k, and

 λ_J = x_J+iκℓ_{|J|}, e_J(x) = κℓ_{|J|}/(x−λ_J) (J a node); B_κ = the Blaschke product of ℂ_+ with the simple zeros λ_J.

As Σ_{i>n}ℓ_i ≤ (2/R)ℓ_n ≤ ℓ_n/8, we have:

(S2.2) If I is a proper initial segment of J and |I| = n, then |x_J−x_I−J_{n+1}ℓ_n| ≤ (2/R)ℓ_n. If the longest common initial segment of J and J' has length n < min(|J|,|J'|), then |x_J−x_{J'}| ≥ ℓ_n.

To e = a_0+Σ_Jb_Je_J ∈ E⁺\_{B_κ} let correspond F = a_0+κΣ_Jb_Jh_J, so that b(F) = (b_J) =: b.

(i) *|e(x_ϖ)−F(ϖ)| ≤ 3‖b‖\_∞ for all leaves ϖ.* Let J ≺ ϖ, |J| = n, ε = ϖ_{n+1}. By (S2.2) x_ϖ−λ_J = ℓ_n(ε+η), |η| ≤ κ+2/R ≤ 1/2; so |e_J(x_ϖ)−κε| = κ|η|/|ε+η| ≤ 2κ(κ+2/R). If J is not an initial segment of ϖ and i < |J| is the length of the longest common initial segment, then |e_J(x_ϖ)| ≤ κR^{i−|J|}; for given i there are 2^{m−i−1} such nodes with |J| = m. So the sum of these |e_J(x_ϖ)| is ≤ Σ_{i\<k}κΣ_{j≥1}2^{j−1}R^{−j} ≤ 2kκ/R. Together the difference is ≤ ‖b‖\_∞(2kκ²+6kκ/R) ≤ 3‖b‖\_∞.

(ii) *‖b‖\_∞ ≤ 4‖e‖\_∞.* In ℂ_+ we have ρ(z,w) = |z−w|/|z−w̄| and 1−ρ(z,w)² = 4 Im z·Im w/|z−w̄|². If I ≠ J are nodes and i is the length of their longest common initial segment, then |x_I−x_J| ≥ ℓ_i/2 by (S2.2), and 1−ρ(λ_I,λ_J)² ≤ 16κ²R^{2i−|I|−|J|}. For given J, i and m there are at most 2^{m−i} such I with |I| = m, and (i,m) ≠ (|J|,|J|). So

(S2.3) Σ_{I≠J}(1−ρ(λ_I,λ_J)²) ≤ 16κ²((1−1/R)^{−1}(1−2/R)^{−1}−1) ≤ 1/2, and Π_{I≠J}ρ(λ_I,λ_J)² ≥ 1/2.

The function g = B_κe is in H^∞(ℂ_+), ‖g‖ = ‖e‖\_∞, and b_Jκℓ_{|J|} = g(λ_J)/B_κ'(λ_J) is the residue of e at λ_J. As |B_κ'(λ_J)| = (2κℓ_{|J|})^{−1}Π_{I≠J}ρ(λ_I,λ_J), we get |b_J| ≤ 4‖e‖\_∞.

(iii) *‖e‖\_∞ ≤ ‖F‖\_∞+C_0‖b‖\_∞.* Let x ∈ ℝ. Starting from the empty word, pass from a node J to Jε if |x−x_{Jε}| ≤ ½ℓ_{|J|} (this holds for at most one ε), and stop if this is impossible or if a leaf is reached. Let J\* be the last word, n = |J\*|. The mean value of F over the leaves below J\* (over {J\*} if J\* is a leaf) is a_0+κΣ_{i\<n}J\*\_{i+1}b_{J\*|i}, where J\*|i is the initial segment of length i; so this number has modulus ≤ ‖F‖\_∞. For i ≤ n−2 we have |x−x_{J\*|i}−J\*\_{i+1}ℓ_i| ≤ |x−x_{J\*|(i+2)}|+ℓ_{i+1} ≤ (3/2)ℓ_{i+1}, so |e_{J\*|i}(x)−κJ\*\_{i+1}| ≤ 2κ(κ+2/R) as in (i). For i = n−1, |x−x_{J\*|i}| ≥ ℓ_i/2 and |e_{J\*|i}(x)| ≤ 2κ. If J\* is a node, then |e_{J\*}(x)| ≤ 1; and for the nodes J ≠ J\* having J\* as an initial segment we have |x−x_J| ≥ (½−2/R)ℓ_n ≥ ℓ_n/4, so |e_J(x)| ≤ 4κR^{n−|J|}, and the sum over these J is ≤ 4κΣ_{j≥1}(2/R)^j ≤ 1. For the other nodes J let i < min(n,|J|) be the length of the longest common initial segment of J and J\*. Then |x−x_{J\*|(i+1)}| ≤ ℓ_i/2 and |x_J−x_{J\*|(i+1)}| ≥ (2−2/R)ℓ_i, so |x−x_J| ≥ ℓ_i, |e_J(x)| ≤ κR^{i−|J|}, and as in (i) the sum over these J is ≤ 2kκ/R ≤ 1. Altogether |e(x)| ≤ ‖F‖\_∞+C_0(1+kκ²+kκ/R)‖b‖\_∞.

By (i)–(iii) the map (F,b(F)) ↦ e is an isomorphism T_κ of Z(κ,k) onto E⁺\_{B_κ} with ‖T_κ‖, ‖T_κ^{−1}‖ ≤ C_0. Consequently

(S2.4) if id = VU, U : E⁺\_{B_κ} → l^∞, V : l^∞ → E⁺\_{B_κ}, then ‖U‖‖V‖ ≥ c_0κ^{−1/2}.

Indeed, by the Hahn–Banach theorem (applied to each coordinate) UT_κ extends to an operator Ũ : W → l^∞ with ‖Ũ‖ = ‖UT_κ‖; T_κ^{−1}VŨ is a projection of W onto Z(κ,k), and its norm is ≤ C_0²‖U‖‖V‖ and by (S2.1) ≥ kκ/(1+kκ²) ≥ κ^{−1/2}/2.

**Step 3 (the zeros satisfy (L) uniformly in κ).** Let φ(t) = t·log(e/t), 0 < t ≤ 1, φ(0) = 0. φ is increasing, t ≤ φ(t) ≤ C_0t^{3/4}. We show

(S2.5) Σ_Jφ(1−ρ(w,λ_J)²) ≤ C_0 (w ∈ ℂ_+, 0 < κ ≤ 1/4).

Let w = u+ih, y_n = κℓ_n, H = max(h,y_n). For |J| = n we have 1−ρ(w,λ_J)² ≤ 4hy_n/(H²+|u−x_J|²). Let N_n(t) be the number of nodes J with |J| = n, |u−x_J| ≤ t. If N_n(t) ≥ 2, then by (S2.2) ℓ_{n−1} ≤ 2t; if i is the smallest number with ℓ_i ≤ 2t, then all these nodes have a common initial segment of length i, and N_n(t) ≤ 2^{n−i} = 2·2^{n−1−i} ≤ 2(ℓ_i/ℓ_{n−1})^{1/3} ≤ 2(2t/ℓ_{n−1})^{1/3}, since R ≥ 8. So N_n(t) ≤ 1+4(t/ℓ_{n−1})^{1/3} in all cases (ℓ_{−1} := R). Splitting the sum according to |u−x_J| ≤ H and 2^{j−1}H < |u−x_J| ≤ 2^jH, j ≥ 1, we get

 Σ_{|J|=n}φ(1−ρ(w,λ_J)²) ≤ C_0(hy_n/H²)^{3/4}Σ_{j≥0}2^{−3j/2}(1+(2^jH/ℓ_{n−1})^{1/3}) ≤ C_0(hy_n/H²)^{3/4}(1+(H/ℓ_{n−1})^{1/3}).

If h ≤ y_n, then H = y_n ≤ ℓ_{n−1} and the right side is ≤ C_0(h/y_n)^{3/4}. If h > y_n, then H/ℓ_{n−1} ≤ h/y_n and the right side is ≤ C_0(y_n/h)^{3/4−1/3}. As y_{n+1} ≤ y_n/8, summation over n gives (S2.5).

**Step 4 (gluing).** Let γ be a conformal map of D onto ℂ_+, κ_j = 4^{−j}, θ_j = B_{κ_j}∘γ (j ≥ 1), a finite Blaschke product. For an inner function ϑ of D let E⁺\_ϑ = conj(H^∞)∩ϑ̄H^∞ = ϑ̄X_ϑ. Then E⁺\_{ϑ∘κ_w} = {e∘κ_w : e ∈ E⁺\_ϑ}, and E⁺\_{θ_j} = {e∘γ : e ∈ E⁺\_{B_{κ_j}}}. Let C_1 be the constant in (S2.5), δ_0 = exp(−C_1−1), C_2 = 64/δ_0. Since E⁺\_{θ_j} is a finite-dimensional space of continuous functions on T, its unit sphere is equicontinuous. So there is an η_j ∈ (0,1) with

(S2.6) ‖e‖\_∞ ≤ 2·sup_{T∖A}|e| for e ∈ E⁺\_{θ_j} and all Borel sets A ⊂ T with m(A) ≤ C_2η_j.

For w_j ∈ D let Λ_j be the zero set of θ_j∘h_{w_j} and S_j(z) = Σ_{λ∈Λ_j}φ(1−ρ(z,λ)²). By (S2.5) and conformal invariance S_j ≤ C_1. S_j is continuous, S_j(z) → 0 as |z| → 1, and for fixed j S_j → 0 uniformly on compact subsets of D as |w_j| → 1. So we can choose w_1,w_2,… inductively (if we like, in the interval (0,1) and arbitrarily close to 1) such that for all i

(S2.7) S_i ≤ 2^{−i−1}min(1,η_1,…,η_{i−1}) on ∪\_{l\<i}({z : S_l(z) ≥ 2^{−l}}∪{w_l}), and Σ_{l\<i}S_l(w_i) ≤ η_i/2.

Let Λ = ∪Λ_j. By (S2.7) the sets {S_i ≥ 2^{−i}} are pairwise disjoint, so Σ_iS_i ≤ C_1+1 in D. This is (L). In particular Σ_{λ∈Λ}(1−ρ(z,λ)²) ≤ C_1+1 (z ∈ D); for z = 0 this is the Blaschke condition. Let θ be the Blaschke product with the zeros Λ, i.e. θ = Π_jε_jθ_j∘h_{w_j} with suitable constants ε_j of modulus 1. If λ ∈ Λ_i, λ' ∈ Λ_l, l < i, then S_l(λ') ≥ φ(1) = 1, so 1−ρ(λ,λ')² ≤ S_i(λ') ≤ 1/4; for different points of the same Λ_i we have 1−ρ(λ,λ')² ≤ 1/2 by (S2.3). As −log t ≤ 2(1−t) for 1/2 ≤ t ≤ 1,

(S2.8) Π_{λ'∈Λ,λ'≠λ}ρ(λ,λ') ≥ exp(−Σ_{λ'≠λ}(1−ρ(λ,λ')²)) ≥ δ_0 (λ ∈ Λ).

So the zeros of θ are simple and θ is an interpolating Blaschke product (Carleson).

*A projection.* Fix j. Up to a unimodular constant θ∘κ_{w_j} = θ_jψ_j, where ψ_j is the Blaschke product with the zero set Λ^{(j)} = h_{w_j}(∪\_{i≠j}Λ_i). By (S2.7) and t ≤ φ(t)

(S2.9) Σ_{μ∈Λ^{(j)}}(1−|μ|²) = Σ_{i≠j}Σ_{λ∈Λ_i}(1−ρ(w_j,λ)²) ≤ Σ_{i≠j}S_i(w_j) ≤ η_j.

Let e ∈ E⁺\_{θ_jψ_j}, ‖e‖ ≤ 1, G = θ_jψ_je ∈ H^∞. Denote by e(z), |z| > 1, the bounded analytic extension of e to the exterior of the disc. For each zero μ of θ_jψ_j let r_μ = G(μ)/(θ_jψ_j)'(μ); by (S2.8) and conformal invariance |r_μ| ≤ (1−|μ|²)/δ_0. We claim

(S2.10) e(z) = e(∞)+Σ_μr_μ/(z−μ) (|z| > 1; the sum is over all zeros of θ_jψ_j).

Indeed e(z)−e(∞) = ∫\_Te(ζ)ζ/(z−ζ) dm(ζ) = ∫\_T conj(θ_jψ_j)Gζ/(z−ζ) dm. Replace θ_jψ_j here by its partial products β_n, normalised so that β_n → θ_jψ_j in L²(T); by the residue theorem the integral becomes Σ_{β_n(μ)=0}G(μ)/(β_n'(μ)(z−μ)). As |β_n'(μ)| ≥ δ_0/(1−|μ|²), β_n'(μ) → (θ_jψ_j)'(μ) and Σ(1−|μ|²) < ∞, (S2.10) follows for n → ∞.

Let T_je = e(∞)+Σ_{θ_j(λ)=0}r_λ/(ζ−λ) ∈ E⁺\_{θ_j}. T_j is linear, and T_je = e if e ∈ E⁺\_{θ_j} (⊂ E⁺\_{θ_jψ_j}), because then e is a rational function with simple poles in the zeros of θ_j and r_λ are its residues. By (S2.10) e−T_je is the boundary function of q(z) = Σ_{μ∈Λ^{(j)}}r_μ/(z−μ), |z| > 1. By (S2.9) V := Σ_{μ∈Λ^{(j)}}|r_μ| ≤ η_j/δ_0. Write r_μ = Σ_{s=0}^3i^sr_μ^{(s)}, 0 ≤ r_μ^{(s)} ≤ |r_μ|, and q_s(u) = Σ_μr_μ^{(s)}/(1−μu), u ∈ D; then q(1/u) = uΣ_si^sq_s(u), Re q_s ≥ 0, q_s(0) ≤ V. As in the proof of [III, Lemma 7.2] the function Re(q_s/(q_s+1/4)) has values in [0,1], is ≥ 1/2 where |q_s| ≥ 1/4, and is ≤ 4V at 0; so m{|q_s| ≥ 1/4} ≤ 8V. Hence |e−T_je| ≤ 1 on T outside a set A of measure ≤ 32V ≤ C_2η_j. On T∖A we have |T_je| ≤ 2, and by (S2.6) ‖T_je‖ ≤ 4. So T_j is a projection of E⁺\_{θ_jψ_j} onto E⁺\_{θ_j} with ‖T_j‖ ≤ 4.

*Conclusion.* Suppose that K_θ^∞ is complemented in H^∞. By [III, Theorem 19] it is ≅ l^∞, and so are X_θ = K_θ^∞⊕ℂθ and E⁺\_θ. So id = V_0U_0 with bounded operators U_0 : E⁺\_θ → l^∞, V_0 : l^∞ → E⁺\_θ. As E⁺\_θ is isometric to E⁺\_{θ_jψ_j} (composition with κ_{w_j}), the restriction to E⁺\_{θ_j} and T_j give a factorisation of the identity of E⁺\_{θ_j} through l^∞ with the constant 4‖U_0‖‖V_0‖ for every j. E⁺\_{θ_j} is isometric to E⁺\_{B_{κ_j}}; so (S2.4) gives 4‖U_0‖‖V_0‖ ≥ c_0κ_j^{−1/2} = c_02^j for all j, a contradiction. ∎

## S3. Complementedness is not inherited by divisors: proof of Proposition E

**Proposition E.** There are a Blaschke product θ with simple zeros and a divisor θ_0 of θ such that K_θ^∞ is complemented in H^∞, but K_{θ_0}^∞ is not.

Consequently no condition on Λ which is inherited by subsets of Λ (as CN, (L), or the condition of Proposition C) is equivalent to the complementedness of K_θ^∞.

*Idea.* θ_0 is the product of Section S2. Near the node J the values of 1/(x−λ_J) at the two subtrees have opposite signs. We add a zero λ'\_J on the right of both subtrees. Then there is a bounded combination of the two kernels which is ≥ cκ at both subtrees, and this gives a function ω as in Lemma S1.1.

**Notation.** Let 0 < κ ≤ 1/4, k = ⌈κ^{−3/2}⌉ (so k ≥ 8), R = 16k, and let ℓ_n, x_J, λ_J be as in Step 2 of Section S2. Put

 λ'\_J = x_J+2ℓ_{|J|}+iκℓ_{|J|} (J a node), 𝓜_κ = {λ_J,λ'\_J : J a node}, y_μ = Im μ, B⁺\_κ(x) = Π_{μ∈𝓜_κ}(x−μ)/(x−μ̄).

Let ε = 1/8, β_μ = −1/2 for μ = λ_J and β_μ = −3/2 for μ = λ'\_J, μ̃ = μ+εβ_μy_μ, and

 ω_κ(x) = Π_{μ∈𝓜_κ}(x−μ̃)/(x−μ) = Π_μ(1−εβ_μy_μ/(x−μ)), ϑ_κ(x) = B⁺\_κ(x)ω_κ(x) = Π_μ(x−μ̃)/(x−μ̄).

The β_μ were chosen such that

(S3.1) β_{λ_J}/δ+β_{λ'\_J}/(δ−2) = 1 for δ = 1 and for δ = −1.

The real parts of all μ, μ̃ are in [−2,4], and y_μ ≤ 1/4. For x ∈ ℝ let J\*(x) be the word constructed in part (iii) of Step 2 of Section S2, n(x) = |J\*(x)|.

**Lemma S3.1.** With numerical constants C_0, c_0 > 0 we have

(S3.2) c_0e^{−εκn(x)} ≤ |ω_κ(x)| ≤ C_0e^{−εκn(x)} (x ∈ ℝ);  
(S3.3) |ϑ_κ'(μ̃)| ≥ c_0y_μ^{−1}e^{−εκ|J|} (μ ∈ {λ_J,λ'\_J});  
(S3.4) |ω_κ(x)|·Σ_{μ∈𝓜_κ}|ϑ_κ'(μ̃)|^{−1}|x−μ̃|^{−1} ≤ C_0 (x ∈ ℝ); Σ_{μ∈𝓜_κ}|ϑ_κ'(μ̃)|^{−1} ≤ C_0κ;  
(S3.5) |ω_κ(z)−1| ≤ C_0κ and |log|ω_κ(z)|| ≤ C_0κ if z ∈ ℂ has distance ≥ 1 from [−2,4].

*Proof.* Consider the following two cases. *Case 1:* p = x ∈ ℝ, K = J\*(x). *Case 2:* p = μ̃, K = J, where μ ∈ {λ_J,λ'\_J}; in this case the index ν = μ is omitted in all sums and products over ν ∈ 𝓜_κ. K|i is the initial segment of K of length i. We show

(S3.6) Σ|y_ν/(p−ν)| ≤ C_0, where the sum is over all ν ∈ {λ_I,λ'\_I} for which I is not a proper initial segment of K;  
(S3.7) if I = K|i, i < |K|, δ = K_{i+1}, then y_ν/(p−ν) = κ/δ+O(κ²+κ/R) for ν = λ_I and = κ/(δ−2)+O(κ²+κ/R) for ν = λ'\_I; for i = |K|−1 in Case 1 we only claim |y_ν/(p−ν)| ≤ 2κ.

*Case 1.* Let n = |K|. If I = K|i, i ≤ n−2, then |x−x_I−δℓ_i| ≤ (3/2)ℓ_{i+1} (see (iii)), so x−λ_I = ℓ_i(δ+η), x−λ'\_I = ℓ_i(δ−2+η) with |η| ≤ κ+2/R ≤ 1/2; this gives (S3.7). If I = K|(n−1), then |x−x_I−δℓ_{n−1}| ≤ ½ℓ_{n−1}, so |x−x_I| and |x−x_I−2ℓ_{n−1}| are ≥ ½ℓ_{n−1}. For I = K (if K is a node) we use |y_ν/(x−ν)| ≤ 1. If K is a proper initial segment of I, |I| = m, then |x−x_I| ≥ (½−2/R)ℓ_n and |x−ν| ≥ (½−4/R)ℓ_n ≥ ℓ_n/4. For the other I let i < min(n,|I|) be the length of the longest common initial segment of I and K; then |x−x_I| ≥ (3/2−2/R)ℓ_i and |x−ν| ≥ ℓ_i. So the sum in (S3.6) is ≤ 2+2Σ_{m>n}2^{m−n}·4κR^{n−m}+2Σ_{i\<n}Σ_{m>i}2^{m−i−1}κR^{i−m} ≤ 2+C_0kκ/R ≤ C_0.

*Case 2.* Let ν ∈ {λ_I,λ'\_I}, ν ≠ μ, and let i be the length of the longest common initial segment of I and J. Then

(S3.8) |Re μ̃−Re ν| ≥ ½ℓ_i.

For |Re μ̃−Re μ| ≤ (3/16)κℓ_{|J|} ≤ ℓ_i/20. If I = J, then |Re μ−Re ν| = 2ℓ_i. If I is a proper initial segment of J, then Re ν−x_I ∈ {0,2ℓ_i}, and by (S2.2) Re μ−x_I differs from J_{i+1}ℓ_i = ±ℓ_i by at most (2/R)ℓ_i+2ℓ_{|J|} ≤ (4/R)ℓ_i; the case that J is a proper initial segment of I is the same. In the remaining case |x_I−x_J| ≥ (2−4/R)ℓ_i, and Re μ−x_J, Re ν−x_I ∈ [0,(2/R)ℓ_i]. This proves (S3.8). So |y_ν/(μ̃−ν)| ≤ 2κR^{i−|I|}, and (S3.6) follows as in Case 1. For I = J|i, i < |J|, we have seen that Re μ̃−x_I = ℓ_i(δ+η'), |η'| ≤ 5/R; as |Im μ̃−Im ν| ≤ κℓ_i, we get (S3.7) as in Case 1.

As |log|1−u|+Re u| ≤ |u|² for |u| ≤ 1/2, and |εβ_νy_ν/(p−ν)| ≤ 3/16, (S3.6), (S3.7) and (S3.1) give

(S3.9) log Π_ν|1−εβ_νy_ν/(p−ν)| = −εκ|K|+O(1+kκ²+kκ/R) = −εκ|K|+O(1).

Case 1 is (S3.2). For Case 2 we write

 ϑ_κ'(μ̃) = (μ̃−μ̄)^{−1}Π_{ν≠μ}((μ̃−ν)/(μ̃−ν̄))·(1−εβ_νy_ν/(μ̃−ν)).

Here |μ̃−μ̄| ≤ 3y_μ, and by (S3.9) the product of the second factors has modulus ≥ c_0e^{−εκ|J|}. As Im μ̃ = y_μ, we have ρ(μ̃,ν)² = |μ̃−ν|²/|μ̃−ν̄|² = 1−4y_μy_ν/|μ̃−ν̄|², where |μ̃−ν̄|² ≥ ℓ_i²/4+(y_μ+y_ν)² by (S3.8), and y_μ, y_ν ≤ κℓ_i ≤ ℓ_i/4. So 1−ρ(μ̃,ν)² ≤ 1/2 and 1−ρ(μ̃,ν)² ≤ 16κ²R^{2i−|I|−|J|}. As in (S2.3) Σ_{ν≠μ}(1−ρ(μ̃,ν)²) ≤ C_0, so Π_{ν≠μ}ρ(μ̃,ν) ≥ c_0. This proves (S3.3).

(S3.4): we have |x−μ̃| ≥ |x−μ|−(3/16)y_μ ≥ ½|x−μ|. Let n = n(x). By (S3.2) and (S3.3) the term with μ ∈ {λ_J,λ'\_J} in the first sum of (S3.4) is, together with the factor |ω_κ(x)|, at most C_0e^{εκ(|J|−n)}y_μ/|x−μ|. By the estimates of Case 1 the terms with J = J\*(x)|i, i < n, contribute ≤ C_0Σ_{i\<n}κe^{−εκ(n−i)} ≤ C_0/ε; J = J\*(x) contributes ≤ C_0; the J having J\*(x) as a proper initial segment contribute ≤ C_0Σ_{m>n}2^{m−n}e^{εκ(m−n)}κR^{n−m} ≤ C_0; the other J contribute ≤ C_0Σ_{i\<n}e^{−εκ(n−i)}Σ_{m>i}2^{m−i}e^{εκ(m−i)}κR^{i−m} ≤ C_0Σ_{i\<n}e^{−εκ(n−i)}κ/R ≤ C_0/ε. The second sum in (S3.4) is ≤ C_0Σ_{n\<k}2^nκR^{−n}e^{εκn} ≤ C_0κ. (S3.5): |z−μ| ≥ 3/4 for all μ, and Σ_μy_μ = 2κΣ_{n\<k}(2/R)^n ≤ 3κ. ∎

**Proof of Proposition E.** In Step 4 of Section S2 let γ(z) = −8+i(1−z)/(1+z), and let the w_j be in (0,1) and so close to 1 that, besides (S2.7), c_{j+1} ≥ 4c_j for c_j := (1+w_j)/(1−w_j) (≥ 1). This is possible, since w_j can be chosen arbitrarily close to 1 when w_1,…,w_{j−1} are given. We use the variable x = i(1−z)/(1+z) ∈ ℂ_+. As γ∘h_{w_j}+8 = c_j(γ+8), the product constructed in Section S2, which we now call θ_0, has the zeros (8+λ_J)/c_j, where J runs through the nodes belonging to κ = κ_j = 4^{−j}, j ≥ 1. K_{θ_0}^∞ is not complemented in H^∞. Let θ be the Blaschke product with the zeros (8+μ)/c_j, μ ∈ 𝓜_{κ_j}, j ≥ 1; they are simple, because the numbers Re μ, μ ∈ 𝓜_κ, are different (see the proof of (S3.8)), Re(8+μ) ∈ [6,12] and c_{j+1} ≥ 4c_j, and the Blaschke condition holds, because Σ_jc_j^{−1}Σ_{μ∈𝓜_{κ_j}}y_μ ≤ Σ_j3κ_j < ∞. θ_0 divides θ.

We apply Lemma S1.1 to θ, the products θ_N of the factors with j ≤ N, and ω_N(z) = Π_{j≤N}ω_{κ_j}(c_jx−8). ω_N is a rational function of z; its zeros and poles are in D (they correspond to the points (8+μ̃)/c_j, (8+μ)/c_j ∈ ℂ_+); ω_N ≠ 0,∞ at z = ∞ (x = −i); and θ_Nω_N has no poles in D.

*(S1.1).* Let x ∈ ℝ, x ≠ 0. As c_{j+1} ≥ 4c_j, there is at most one j with c_jx−8 ∈ [−3,5]. For the other j (S3.5) can be applied at c_jx−8. As Σκ_j < ∞, we see that ω_N(z) converges for N → ∞, and

(S3.10) c_0|ω_{κ_j}(c_jx−8)| ≤ |ω_N(z)| ≤ C_0|ω_{κ_j}(c_jx−8)| if c_jx−8 ∈ [−3,5] for some j ≤ N; c_0 ≤ |ω_N(z)| ≤ C_0 otherwise.

By (S3.2) |ω_N| ≤ C_0 on T, and |ω_N|^{−1} ≤ g_0, where g_0 = C_0e^{εκ_jn_j(c_jx−8)} if c_jx−8 ∈ [−3,5] for some j (n_j is the function n(·) belonging to κ_j), and g_0 = C_0 otherwise. For n ≥ 1 the set {u ∈ ℝ : n_j(u) ≥ n} is contained in the union of the 2^n intervals |u−x_J| ≤ ½ℓ_{n−1}, |J| = n, so its measure is ≤ 2^nR^{1−n}. As dm = dx/(π(1+x²)), ∫\_Tg_0²dm ≤ C_0(1+Σ_jc_j^{−1}(8+Σ_{n≥1}e^{2εκ_jn}2^nR^{1−n})) < ∞. So (S1.1) holds.

*(S1.2).* Let Θ_N(x) = Π_{j≤N}ϑ_{κ_j}(c_jx−8); this is θ_Nω_N in the variable x, up to a unimodular constant. Its zeros in ℂ_+ are the points p = (8+μ̃)/c_j, μ ∈ 𝓜_{κ_j}, j ≤ N. For such a point

(S3.11) |Θ_N'(p)| ≥ c_0c_j|ϑ_{κ_j}'(μ̃)|.

In fact, Θ_N'(p) = c_jϑ_{κ_j}'(μ̃)·Π_{i≠j}ϑ_{κ_i}(u_i) with u_i = q(8+μ̃)−8, q = c_i/c_j. As Re(8+μ̃) ∈ [6,12], we have Re u_i ≥ 6q−8 ≥ 16 if q ≥ 4, and Re u_i ≤ −5 if q ≤ 1/4. By (S3.5) Π_{i≠j}|ω_{κ_i}(u_i)| ≥ c_0. For ν ∈ 𝓜_{κ_i} we have 1−ρ(u_i,ν)² = 4y_ν·Im u_i/|u_i−ν̄|², Im u_i ≤ q/4, |u_i−ν̄| ≥ 6q−12 ≥ 3q if q ≥ 4, |u_i−ν̄| ≥ 3 if q ≤ 1/4; so 1−ρ(u_i,ν)² ≤ y_ν/36, and Π_{i≠j}|B⁺\_{κ_i}(u_i)|² ≥ 1−Σ_iΣ_{ν∈𝓜_{κ_i}}y_ν/36 ≥ 1−Σ_iκ_i/12 ≥ 1/2. This proves (S3.11).

So all zeros of θ_Nω_N in D are simple. Let h ∈ H^∞. If z_p ∈ D is the point corresponding to p, then P_−(h/(θ_Nω_N))(ζ) = Σ_ph(z_p)·((θ_Nω_N)'(z_p)(ζ−z_p))^{−1}, because the difference of h/(θ_Nω_N) and this sum is in H^∞. In the variable x the function 1/((θ_Nω_N)'(z_p)(ζ−z_p)) is, up to a unimodular constant, Θ_N'(p)^{−1}(1/(x−p)+1/(p+i)): both functions have the same principal part at p, no other poles, and vanish at ζ = ∞, i.e. x = −i. As |p+i| ≥ 1, (S3.11) gives

 |P_−(h/(θ_Nω_N))(ζ)| ≤ C_0‖h‖Σ_{j≤N}Σ_{μ∈𝓜_{κ_j}}|ϑ_{κ_j}'(μ̃)|^{−1}(|c_jx−8−μ̃|^{−1}+c_j^{−1}) (ζ ∈ T, ζ ≠ −1).

Multiply by |ω_N(ζ)| and use (S3.10). The terms with c_j^{−1} give ≤ C_0Σ_jκ_j by (S3.4). If c_jx−8 ∉ [−3,5], then |c_jx−8−μ̃| ≥ 1, and these j contribute ≤ C_0Σ_jκ_j, too. If there is a j ≤ N with c_jx−8 ∈ [−3,5], its contribution is ≤ C_0 by (S3.10) and the first inequality in (S3.4). So (S1.2) holds with a numerical constant, and by Lemma S1.1 K_θ^∞ is complemented in H^∞. ∎

(A second proof that K_θ^∞ is complemented, without the functions ω and without Lemma S1.1, is in Section 5.6 of `AUDIT-THIRD-NOTE-3.md`.)

## S4. What is not settled

1. *Which K_θ^∞ are complemented?* By [III, Theorem 19] this is the question when K_θ^∞ is finite-dimensional or ≅ l^∞. It is necessary that θ is a CN Blaschke product with (L); this is not sufficient (Proposition D). The condition of Proposition C is sufficient. Its two parts are independent of each other: Λ = Λ_1 is possible for the zeros (1−4^{−j})e^{i2^{−j}}, but not for the zeros 1−2^{−j}; for Λ = Λ_2 it is the other way round. The condition is not necessary: the product θ of Proposition E does not satisfy it, because it would be inherited by θ_0. We have no condition on the zeros which is necessary and sufficient. Propositions D and E show where the difficulty lies: the arguments of the numbers 1/(ζ−λ) matter and not only the sizes (1−|λ|)/|ζ−λ|, and by Proposition E the condition cannot be monotone in Λ.
2. All sufficient conditions proved here use a function ω as in Lemma S1.1. We do not know whether for every complemented K_θ^∞ there is a projection of the form h ↦ h−ϑP_+(h/ϑ).

## S5. Sources

* [III] = `NOTE-ALL-NORM-ONE-PROJECTIONS.md`, Sections 6 to 8: Theorem 19, Theorem 20, Lemmas 7.1 to 7.4 and the notation. [I] = `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`: only through [III].
* The case Λ_2 = ∅ of Proposition C is known: S. V. Hruščev and S. A. Vinogradov, Ark. Mat. 19 (1981), 23–42, Lemma 1.1, p. 24, and Theorem 1, p. 25 (the operator P_+(θ̄·) is bounded on H^∞ if and only if θ is a Blaschke product with the uniform Frostman condition); see also K. M. Dyakonov, arXiv:1709.09762v3 (8 March 2018), (1.11), (1.12), p. 3. The proof given here does not use them.
* Standard theorems, quoted by name: Carleson (interpolation theorem; embedding theorem for Carleson measures), Schwarz–Pick, and elementary facts on Hardy spaces.
* We have not found Propositions D and E, or the case Λ_2 ≠ ∅ of Proposition C, in the literature; the search was short, and this proves nothing.
* The propositions of this supplement and their proofs were found by the AI agent who found Theorems 19 and 20 of [III]. Before the audit another AI agent read all proofs line by line, in order to break them. No gap was found; some short lines which this agent named were added. No human has checked the proofs.
