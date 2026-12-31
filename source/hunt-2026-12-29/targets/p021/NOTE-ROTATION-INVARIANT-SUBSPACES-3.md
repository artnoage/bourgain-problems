# Rotation-invariant subspaces of H^∞(D;l^∞), third part: the remaining case occurs

*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build) together with two other AI agents, as a continuation of [`NOTE-ROTATION-INVARIANT-SUBSPACES-2.md`](NOTE-ROTATION-INVARIANT-SUBSPACES-2.md). It does not settle the conjecture of P021, not even for all subspaces of the kind that is considered here (see "What stays open"). Two further AI agents, who had no part in writing it and who had audited the second part and other notes on P021, divided the text between them and audited it in a hostile way: the introduction and Sections 10 and 11 line by line, and Section 12 as a second reader (`AUDIT-ROTATION-INVARIANT-SUBSPACES-3-1.md`); the introduction, Steps 1 to 4 of Section 11, and Sections 12 and 13 line by line, and the other parts as a second reader (`AUDIT-ROTATION-INVARIANT-SUBSPACES-3-2.md`). The first found its part valid, and the second found its part valid with minor fixes: there was no gap, and no statement and no proof had to be changed. The corrections, which are made in this version, are mostly credits and explanations. The reports also contain second proofs, which were not audited: of Proposition 14 and of the failure of (i) and (b) in Example 15 (the first report, Section 3), of (12.3), and of Proposition 16 without a limit algebra (the second report, Sections 5.1 and 5.2). The theorems of the earlier notes are used as they stand there; they were audited separately. The text is not refereed, and no human has checked it. sha256 of the audited version: e667d2dcbebc91e948d4eee820330239b5b032e41e94a73d3930965008484c4e.*

([I] = [`NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`](NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md), [R] = [`NOTE-ROTATION-INVARIANT-SUBSPACES.md`](NOTE-ROTATION-INVARIANT-SUBSPACES.md), [R2] = [`NOTE-ROTATION-INVARIANT-SUBSPACES-2.md`](NOTE-ROTATION-INVARIANT-SUBSPACES-2.md); none of these texts uses the present one. The numbers of the sections and statements continue those of [R2].)

**In plain words.** Bourgain's conjecture (Studia Math. 75 (1983), p. 194; see [I]) says that every infinite-dimensional complemented subspace of H^∞ is ≅ l^∞ or ≅ H^∞, where ≅ means linearly isomorphic. [R] and [R2] study it for the subspaces X of H^∞(D;l^∞) which are invariant under the rotations of the disc and are ranges of w\*-continuous projections. By a theorem of Wojtaszczyk [R, Proposition 1.1] such an X is isomorphic to a complemented subspace of H^∞. One can choose the projection such that it commutes with the rotations; then it acts on the n-th Taylor coefficients by an idempotent matrix E(n), n ≥ 0, and the entries of these matrices are Fourier coefficients of measures on the circle. [R2] works with two conditions on the rows. If there are rows which stay large along arbitrarily long arithmetic progressions of n whose first term is less than twice the difference, then X ≅ H^∞ (condition (i)). If every row has a small L^1-norm on all dyadic blocks of frequencies (cut out by the weights w_s defined below), with a bounded number of exceptions, then X ≅ l^∞ or dim X < ∞, and only then (condition (b)). It was left open whether it can happen that neither (i) nor (b) holds, and what X is in this case. We give an example in which neither of them holds, and in this example X ≅ H^∞. It uses measures on finite groups of roots of unity which have small Fourier coefficients, but not a small norm. So the rows which live on many dyadic blocks are small for every single n, and (i) does not hold; but the L^1-norms of their dyadic pieces are not small, and (b) does not hold either. On each very small arc, however, such a measure is at most one point mass. The contributions of all these point masses can be added, and this is enough to find H^∞ in X. We make a general condition (w) out of this, which implies X ≅ H^∞.

**What is proved.** Let X ≠ {0} be as above. The conditions (i) and (b) are written down below; the case in which neither of them holds is called the remaining case.

* Proposition 14: a second sufficient condition (w) for X ≅ H^∞. It says that there is c > 0 such that on arbitrarily long intervals of scales a part of size at least c of some row of the measures looks like a sum of point masses.
* Example 15: there is an X for which neither (i) nor (b) holds. So the remaining case occurs. This X satisfies (w), and X ≅ H^∞; so (i) is not necessary for X ≅ H^∞.
* Proposition 16: X is finite-dimensional, ≅ l^∞ or ≅ H^∞ if the bound in (b) holds for all rows with finitely many exceptions. Proposition 17: the same is true if the matrices are block-diagonal, with blocks of bounded size, up to an error which is small in each row on all but a bounded number of dyadic blocks (measured by the norms |·|\_s of Section 12).

**What stays open.** We do not know whether X ≅ H^∞ in all cases in which (b) does not hold. **Bourgain's conjecture is not proved here, neither in general nor for all X of this kind.** We have not found the statements above in the literature; we made no systematic search.

**Setting and notation** (as in [R2, Sections 1, 4 and 5]). D is the open unit disc, T the unit circle, m the normalised Lebesgue measure on T, M(T) the space of the complex Borel measures μ on T with the norm ‖μ‖ = |μ|(T), where |μ| is the total variation of μ, δ_x the point mass at x, and ‖·‖\_1 the norm of L^1(T) = L^1(m); g ∈ L^1(T) is identified with the measure g·m. For μ ∈ M(T) let μ̂(n) = ∫x^{−n}dμ(x) and (μ∗f)(ζ) = ∫f(ζx̄)dμ(x). J is a finite or countable set, and l^∞ = l^∞(J) with the unit vectors e_j; only in statements like "X ≅ l^∞" it means l^∞(ℕ). H^∞(D;l^∞) is the space of the bounded families f = (f_i)\_{i∈J} in H^∞ with the norm sup_i‖f_i‖. It is the dual of l^1(J;L^1/H^1_0), where H^1_0 = {g ∈ H^1 : ĝ(0) = 0}, and "w\*" refers to this duality. By [R2, Lemma 1] there are a w\*-continuous projection Q onto X which commutes with the rotations, measures ν_{ij} ∈ M(T) and a number C ≥ 1 with

(Qf)\_i = Σ_jν_{ij}∗f_j and Σ_j‖ν_{ij}‖ ≤ C for all i ∈ J.

For n ≥ 0 let E(n) be the matrix with the entries E(n)\_{ij} = ν̂_{ij}(n). Then Q(z^nv) = z^nE(n)v for v ∈ l^∞, and E(n)² = E(n). The norm of a matrix is the supremum of the l^1-norms of its rows. Let r_i(n) = Σ_j|E(n)\_{ij}| and M_i(s) = max{r_i(n) : 2^s ≤ n < 2^{s+1}}.

Let w_0 be 1 at 0 and 1, and 0 at the other integers. For s ≥ 1 let w_s be the function on ℝ which is 0 outside of (2^{s−1},2^{s+1}), has the value 1 at 2^s, and is linear on [2^{s−1},2^s] and on [2^s,2^{s+1}]. So Σ_{s≥0}w_s(n) = 1 for all integers n ≥ 0, and w_rw_s = 0 if |r−s| ≥ 2. Let W_s = Σ_nw_s(n)z^n and W̃_s = W_{s−1}+W_s+W_{s+1}, where W_{−1} = 0. Then ‖W_s‖\_1 ≤ 3/2, and the coefficients w̃_s(n) of W̃_s are 1 where w_s(n) ≠ 0. The number α_i(s) = Σ_j‖ν_{ij}∗W_s‖\_1 is the L^1-norm of the s-th dyadic piece of the i-th row. The two conditions are

(i) there is c > 0 such that for every k ≥ 1 there are i ∈ J and integers 0 ≤ n' < N with r_i(n'+lN) ≥ c for l = 1,…,k;  
(b) there is a number N such that for every i ∈ J at most N of the numbers α_i(s), s ≥ 0, are ≥ 1/6.

They depend only on X, not on the choice of Q and of the ν_{ij} [R2, Section 8]. (Some letters are used with more than one meaning: N is the difference of the progression in (i), a number of exceptions in (b) and in Propositions 16 and 17, a frequency in (w) and in Step 5 of Section 11, and the order of a group in Steps 1 to 4 there; κ is a number in Section 10 and a measure in Section 11.)

**What is used from the earlier notes.**

* If (i) holds, then X ≅ H^∞ [R2, Proposition 2]. If for some i, j ∈ J the numbers E(n)\_{ij} do not tend to 0 for n → ∞, then (i) holds [R2, Theorem A].
* (b) holds if and only if X ≅ l^∞ or dim X < ∞ [R2, Theorem B].
* (i) does not hold if and only if sup_iΣ_sM_i(s) < ∞ [R2, Corollary 6].
* Let Z_K = span{z,…,z^K} with the norm of H^∞, and let ι_K : Z_K → H^∞ be the inclusion. If there is C' such that for all K ≥ 1 and ε > 0 there are operators a : Z_K → X and b : X → H^∞ with ‖a‖‖b‖ ≤ C' and ‖ba−ι_K‖ ≤ ε, then X ≅ H^∞ (we say that the spaces A_k = span{1,z,…,z^k} factor uniformly through X; the spaces Z_K are enough for this; see [I, Section 0 and Theorem 1], [R, Proposition 1.1] and the end of [R2, Section 1]).

## 10. A second sufficient condition: atomic windows

For x, y ∈ T let d(x,y) be the length of the shorter arc between x and y, so d(e^{it},1) = |t| for |t| ≤ π, and let B(y,r) = {x ∈ T : d(x,y) ≤ r}. Consider the condition

(w) there is c > 0 such that for every k ≥ 1 there are i ∈ J, N ∈ ℕ and finite sets A_j ⊂ T (j ∈ J; A_j = ∅ is allowed) for which the following holds: for each j the arcs B(y,k/N), y ∈ A_j, are pairwise disjoint, and

(10.1) κ := Σ_jΣ_{y∈A_j}|ν_{ij}(B(y,1/(kN)))| ≥ c, Σ_jΣ_{y∈A_j}|ν_{ij}|(B(y,k/N)∖B(y,1/(kN))) ≤ 1/k.

So on the scales between 1/(kN) and k/N a part of the i-th row, which is not small, looks like a sum of point masses. If one of the measures ν_{ij} has an atom y, then (w) holds: take A_j = {y}, A_l = ∅ for l ≠ j, and N large. (In this case (i) holds too, by [R2, Theorem A], because M^{−1}Σ_{n=1}^Mν̂_{ij}(n)y^n → ν_{ij}({y}) ≠ 0 for M → ∞.) The measures ν_{ij} are not unique; it is enough that (w) holds for one choice of them with (Qf)\_i = Σ_jν_{ij}∗f_j and sup_iΣ_j‖ν_{ij}‖ < ∞.

**Proposition 14.** If (w) holds, then X ≅ H^∞.

*Proof.* For M ∈ ℕ let F_M be the Fejér kernel with the coefficients max(0,1−|r|/M). We have F_M ≥ 0, the mean value of F_M is 1, and F_M(e^{it}) ≤ min(M,π²/(Mt²)) for 0 < |t| ≤ π. So the mean value of |t|^{1/2}F_M(e^{it}) is ≤ C_0M^{−1/2}. Here and below C_0 is an absolute constant, which may change from line to line, and C_2 depends only on C (it has two values in this proof; take the larger one).

Let K ≥ 1 and k ≥ 20, and let i, N, A_j be as in (w) for k. For y ∈ A_j let g_{jy} be a number of modulus 1 with g_{jy}ν_{ij}(B(y,1/(kN))) ≥ 0. Let φ be the function on [0,∞) which is 1 on [0,1/4], 0 on [1/2,∞) and linear in between, and for ζ ∈ T let

G_j^0(ζ) = Σ_{y∈A_j}g_{jy}φ(Nd(ζ,ȳ)/k), c_j^0(ζ) = Σ_{y∈A_j}y^Nφ(Nd(ζ,ȳ)/(2k)).

The arcs B(ȳ,k/N), y ∈ A_j, are disjoint; so |G_j^0| ≤ 1 and |c_j^0| ≤ 1, G_j^0 is g_{jy} on B(ȳ,k/(4N)) and 0 outside of the arcs B(ȳ,k/(2N)), and c_j^0 is y^N on B(ȳ,k/(2N)). As the terms of each sum have disjoint supports, both functions change between two points ζ, ζ' ∈ T by at most min(2,4Nd(ζ,ζ')/k) ≤ (8Nd(ζ,ζ')/k)^{1/2}. Let M be the least integer ≥ N/2, G_j = F_M∗G_j^0 and c_j = F_M∗c_j^0. These are trigonometric polynomials of degree < N/2 with |G_j| ≤ 1, |c_j| ≤ 1 and

(10.2) |G_j−G_j^0| ≤ C_0k^{−1/2}, |c_j−c_j^0| ≤ C_0k^{−1/2} on T.

For f ∈ Z_K let f_j(ζ) = G_j(ζ)f(ζ^Nc_j(ζ)) = Σ_{l=1}^Kf̂(l)ζ^{lN}c_j(ζ)^lG_j(ζ). The frequencies of the l-th term are > lN−lN/2−N/2 ≥ 0. So f_j ∈ H^∞, and ‖f_j‖ ≤ ‖f‖, because |f(w)| ≤ ‖f‖ for |w| ≤ 1. For g ∈ X with the i-th coordinate g_i let

a(f) = Q((f_j)\_{j∈J}), b(g)(z) = N^{−1}Σ_{ω^N=z}F_N(ω)g_i(ω) for almost all z ∈ T.

Then a : Z_K → X and ‖a‖ ≤ C. The l-th Fourier coefficient of b(g) is Σ_{|r|\<N}F̂_N(r)ĝ_i(lN−r), which is 0 for l < 0; and N^{−1}Σ_{ω^N=z}F_N(ω) = Σ_lF̂_N(lN)z^l = 1. So b is a contraction from X to H^∞.

Let f ∈ Z_K, ‖f‖ = 1, and let h be the i-th coordinate of a(f), so h(ζ) = Σ_j∫f_j(ζx̄)dν_{ij}(x) for ζ ∈ T. We claim

(10.3) |h(ζ)−κf(ζ^N)| ≤ C_2Kk^{−1/2} if d(ζ,1) ≤ k^{1/2}/N.

Let ζ be such a point and j ∈ J. (1) Let x ∈ B(y,1/(kN)), y ∈ A_j. Then d(ζx̄,ȳ) ≤ (k^{1/2}+1/k)/N ≤ k/(4N); so G_j^0(ζx̄) = g_{jy} and c_j^0(ζx̄) = y^N. As |(x̄y)^N−1| ≤ 1/k, we get |(ζx̄)^Nc_j(ζx̄)−ζ^N| ≤ C_0k^{−1/2} by (10.2). By Bernstein's inequality |f'| ≤ K on the closed disc. Hence |f_j(ζx̄)−g_{jy}f(ζ^N)| ≤ C_0Kk^{−1/2}. (2) The set of the x which are in B(y,k/N)∖B(y,1/(kN)) for some y ∈ A_j: by (10.1) the sum over j of the |ν_{ij}|-measures of these sets is ≤ 1/k, and |f_j| ≤ 1. (3) Let x be in none of the arcs B(y,k/N), y ∈ A_j. Then d(ζx̄,ȳ) > (k−k^{1/2})/N ≥ k/(2N) for all y ∈ A_j; so G_j^0(ζx̄) = 0 and |f_j(ζx̄)| ≤ C_0k^{−1/2}. We integrate and sum over j; (1) gives the main term Σ_jΣ_{y∈A_j}g_{jy}ν_{ij}(B(y,1/(kN)))f(ζ^N) = κf(ζ^N), and (10.3) follows.

For all ζ ∈ T we have |h(ζ)−κf(ζ^N)| ≤ 2C. The points ω = e^{it}, |t| ≤ π, with ω^N = z have distances ≥ 2π/N from each other; so the part of the sum N^{−1}Σ_{ω^N=z}F_N(ω) with |t| > k^{1/2}/N is at most

N^{−1}·2Σ_{p≥0}(π²/N)((k^{1/2}+p)/N)^{−2} = 2π²Σ_{p≥0}(k^{1/2}+p)^{−2} ≤ 4π²k^{−1/2}.

As ba(f)(z)−κf(z) = N^{−1}Σ_{ω^N=z}F_N(ω)(h(ω)−κf(ω^N)), we get ‖ba−κι_K‖ ≤ C_2Kk^{−1/2} on Z_K. Here c ≤ κ ≤ C. So ‖κ^{−1}ba−ι_K‖ → 0 for k → ∞, and ‖a‖‖κ^{−1}b‖ ≤ C/c for all k and K. So the A_k factor uniformly through X, and X ≅ H^∞ (see the end of [R2, Section 1]). ∎

(A shorter proof was found by an auditor of this note; see `AUDIT-ROTATION-INVARIANT-SUBSPACES-3-1.md`, Section 3.1. It does not need the functions c_j, and its error is O(K/k) in place of O(Kk^{−1/2}).)

## 11. The remaining case occurs

**Example 15.** There are a countable set J and a rotation-invariant subspace X of H^∞(D;l^∞(J)) which is the range of a w\*-continuous projection, such that neither (i) nor (b) holds, and X ≅ H^∞.

*Idea.* On the group of the N-th roots of unity, N a product of many different primes, there is a real measure κ of norm ≥ 1/4 all of whose Fourier coefficients are small. On frequencies which are much larger than N the L^1-norm of a dyadic piece κ∗W_s is about ‖κ‖‖W_s‖\_1, because the translates of the kernel W_s by the points of the group are almost disjoint. With the resolvents of a convolution semigroup we build idempotent matrices which have such a κ as an entry on long intervals of dyadic blocks.

### Step 1: measures on finite subgroups of T

Let d ≥ 1, let P_1,…,P_d be different primes, and N = P_1⋯P_d. For n ∈ ℤ let ψ(n) be the number of the a ≤ d for which P_a does not divide n. So ψ(n) = 0 if N divides n, and ψ(n) ≥ 1 for all other n. For M ∈ ℕ let T_M be the group of the M-th roots of unity and θ_M the uniform distribution on T_M; θ̂_M(n) is 1 if M divides n, and 0 for the other n. For t ≥ 0 let p_t be the convolution product of the probability measures e^{−t}δ_1+(1−e^{−t})θ_{P_a}, a = 1,…,d. This is a probability measure on T_N, and p̂_t(n) = e^{−tψ(n)}. For h ∈ ℤ let π_h = ∫\_0^∞e^{−v}p_{2^hv}dv. This is a probability measure on T_N with the coefficients S_h(n) = (1+2^hψ(n))^{−1}. For h, h' ∈ ℤ let

(11.1) u_h = (2^hψ)^{1/2}S_h, v_h = (2^hψ)^{1/2}S_{h+1}, e_{hh'} = u_hv_{h'} = 2^{(h'−h)/2}(1−S_h)S_{h'+1} = 2^{(h−h')/2−1}S_h(1−S_{h'+1}).

The last two equations hold because 1−S_h = 2^hψS_h. So the numbers e_{hh'}(n), n ∈ ℤ, are the coefficients of a measure ε_{hh'} on T_N, and by the first expression for h' ≤ h and by the second one for h' ≥ h

(11.2) ‖ε_{hh'}‖ ≤ 2·2^{−|h−h'|/2}.

Further u_hv_h = 2^hψS_hS_{h+1} = S_h−S_{h+1}; so ε_{hh} = π_h−π_{h+1}. For h → −∞ we have S_h(n) → 1; for h → ∞ we have S_h(n) → 0 if N does not divide n. So

(11.3) Σ_{h∈ℤ}u_h(n)v_h(n) = 1 if N does not divide n; if N divides n, then u_h(n) = v_h(n) = 0 for all h.

### Step 2: the matrices

Let m_h = 1 for h ≤ 0 and m_h = 2^{⌊h/4⌋} for h ≥ 0, and let 𝒫_h be the partition of {0,1,2,…} into consecutive intervals with m_h elements. For a finite interval σ = {s_1,s_1+1,…,s_2} of integers ≥ 0 let w_σ = Σ_{s∈σ}w_s, and let w̃_σ be the sum of the w_s over the s ≥ 0 with s_1−1 ≤ s ≤ s_2+1; as Σ_sw_s(n) = 1 for n ≥ 0 and w_rw_s = 0 for |r−s| ≥ 2, we have for n ≥ 0

(11.4) Σ_{σ∈𝒫_h}w_σ(n) = 1, w̃_σ(n)w_σ(n) = w_σ(n).

For s ≥ 0 let V_s be the trigonometric polynomial with the coefficients 2max(0,1−2^{−s−1}|n|)−max(0,1−2^{−s}|n|); so ‖V_s‖\_1 ≤ 3, because these are Fejér kernels, and V̂_s(n) = 1 for |n| ≤ 2^s, V̂_s(n) = 0 for |n| ≥ 2^{s+1}. For n ≥ 0 we have w_0(n)+…+w_s(n) = V̂_s(n). So with V_{−1} = V_{−2} = 0 the polynomials ω_σ = V_{s_2}−V_{s_1−1} and ω̃_σ = V_{s_2+1}−V_{s_1−2} have L^1-norms ≤ 6 and the coefficients w_σ(n) and w̃_σ(n) for n ≥ 0; and

(11.5) w_σ(n) = w̃_σ(n) = 1 for 2^{s_1} ≤ n ≤ 2^{s_2}.

Let J_0 be the set of the pairs (h,σ), h ∈ ℤ, σ ∈ 𝒫_h, and for n ≥ 0 let

(11.6) E(n)\_{(h,σ),(h',σ')} = e_{hh'}(n)w_σ(n)w̃_{σ'}(n) = u_h(n)w_σ(n)·v_{h'}(n)w̃_{σ'}(n).

By (11.4) and (11.3) Σ_{(h,σ)}v_hw̃_σu_hw_σ = Σ_hu_hv_h is 1 at n if N does not divide n, and E(n) = 0 if N divides n. So E(n)² = E(n). The entry (11.6) is the n-th coefficient of the measure ν_{(h,σ),(h',σ')} = ε_{hh'}∗ω_σ∗ω̃_{σ'}, whose norm is ≤ 72·2^{−|h−h'|/2}. The coefficients of ω_σ and ω̃_{σ'} are even functions of n; so this measure is 0 if w_σ(n)w̃_{σ'}(n) = 0 for all n ≥ 0. If w_σ(n)w̃_{σ'}(n) ≠ 0 for some n ≥ 0, then σ' contains a number whose distance from σ is ≤ 2; so σ' meets a certain interval with at most m_h+4 elements. There are at most (m_h+4)/m_{h'}+2 ≤ 5m_h/m_{h'}+2 such σ' ∈ 𝒫_{h'}, and m_h/m_{h'} ≤ 2·2^{|h−h'|/4}. So for all (h,σ)

(11.7) Σ_{(h',σ')}‖ν_{(h,σ),(h',σ')}‖ ≤ Σ_{h'∈ℤ}72·2^{−|h−h'|/2}(10·2^{|h−h'|/4}+2) ≤ C_1

with an absolute constant C_1, which does not depend on d and on the primes.

For each L ≥ 4 we choose a number d_L, which will be fixed in Step 4, and different primes P_1,…,P_{d_L}, and denote the objects just defined by N_L, π_{L,h}, …. Let J be the set of the triples (L,h,σ), L ≥ 4, (h,σ) ∈ J_0, let E(n) be the direct sum of the matrices (11.6) for L = 4,5,…, and let ν_{ij} be the measures above if i and j belong to the same L, and ν_{ij} = 0 otherwise. By (11.7) (Qf)\_i = Σ_jν_{ij}∗f_j defines a bounded operator Q on H^∞(D;l^∞(J)); it is w\*-continuous (dominated convergence, as in the proof of [R2, Lemma 1]) and commutes with the rotations, and Q(z^nv) = z^nE(n)v. As E(n)² = E(n) for all n ≥ 0, Q is a projection. Let X be its range; Q, ν_{ij}, E(n) and C = C_1 are as in the setting above.

### Step 3: (i) does not hold

Let i = (L,h,σ), n ≥ 0, N = N_L, and let N not divide n (otherwise r_i(n) = 0). By (11.6)

r_i(n) = u_h(n)w_σ(n)·Σ_{h'}v_{h'}(n)Σ_{σ'∈𝒫_{h'}}w̃_{σ'}(n).

Each s ≥ 0 belongs to at most three of the intervals {min σ'−1,…,max σ'+1}, σ' ∈ 𝒫_{h'}; so the inner sum is ≤ 3Σ_sw_s(n) = 3. With x = 2^{h'}ψ(n) we have v_{h'}(n) = x^{1/2}/(1+2x) ≤ min(x^{1/2},x^{−1/2}); so Σ_{h'}v_{h'}(n) ≤ 2Σ_{p≥0}2^{−p/2} ≤ 7. And u_h(n) = x^{1/2}/(1+x) ≤ min(1,x^{−1/2}) with x = 2^hψ(n) ≥ 2^h. So r_i(n) ≤ 21·min(1,2^{−h/2}). If 2^s ≤ n < 2^{s+1} and w_σ(n) ≠ 0, then s ∈ σ or s+1 ∈ σ; this holds for at most m_h+1 ≤ 2m_h numbers s. Hence for M_i(s) = max{r_i(n) : 2^s ≤ n < 2^{s+1}}

Σ_{s≥0}M_i(s) ≤ 42·min(1,2^{−h/2})·m_h ≤ 42 for all i ∈ J.

So (i) does not hold [R2, Corollary 6]. (Only the elementary implication (γ) ⟹ (α) of this corollary is used.)

### Step 4: the numbers d_L; (b) does not hold

*For every h ≥ 4 there is d(h) such that ‖π_h−π_{h+1}‖ ≥ 1/4 if d ≥ d(h), for all choices of the primes P_1,…,P_d.*

Proof. We have π_h = ∫\_0^∞2^{−h}e^{−2^{−h}t}p_tdt, so π_h−π_{h+1} = ∫\_0^∞g(t)p_tdt with g(t) = 2^{−h}(q²−q/2), q = exp(−2^{−h−1}t). Let t_0 = 2^{h+1}·ln 2 > 1. Then g > 0 for t < t_0, g < 0 for t > t_0, |g| ≤ 2^{−h−1}, ∫\_0^{t_0}g dt = (1−1/4)−(1−1/2) = 1/4 and ∫\_{t_0}^∞g dt = −1/4.

T_N is the direct product of the groups T_{P_a}. For x ∈ T_N let Y(x) be the number of the a ≤ d for which the component of x in T_{P_a} is 1. With respect to p_t the components are independent, and the a-th one is 1 with the probability e^{−t}+(1−e^{−t})/P_a. So Y has the mean value y(t) = d'+e^{−t}(d−d'), d' = Σ_a1/P_a ≤ d/2, and a variance ≤ d/4. The function y is decreasing, and y(t_0−1)−y(t_0+1) ≥ (d/2)e^{−t_0}(e−1/e) ≥ d·e^{−t_0}. Let B be the set of the x ∈ T_N with Y(x) ≥ ½(y(t_0−1)+y(t_0+1)). By Chebyshev's inequality p_t(B) ≥ 1−η for t ≤ t_0−1 and p_t(B) ≤ η for t ≥ t_0+1, where η = (d/4)(½d·e^{−t_0})^{−2} = e^{2t_0}/d. Hence

(π_h−π_{h+1})(B) = ∫g(t)p_t(B)dt ≥ (1−η)(1/4−2^{−h−1})−2^{−h−1}−η/4 ≥ 1/4−2^{−h}−η/2.

As (π_h−π_{h+1})(T_N) = 0, the norm of π_h−π_{h+1} is at least twice this number, so it is ≥ 1/2−2^{1−h}−η. For h ≥ 4 and d ≥ 8e^{2t_0} this is ≥ 1/2−1/8−1/8 = 1/4. ∎

Now let d_L = d(L) for L ≥ 4. So the real measure κ_L = π_{L,L}−π_{L,L+1} on T_{N_L} has a norm ≥ 1/4.

*(b) does not hold.* Let L ≥ 4, N = N_L, let σ = {s_1,…,s_2} ∈ 𝒫_L with 2^{s_1} ≥ 18N, and let i = (L,L,σ). Let s_1 < s < s_2. Where w_s ≠ 0, we have w_σ = w̃_σ = 1 by (11.5). So ν_{ii}∗W_s = κ_L∗W_s, and α_i(s) ≥ ‖κ_L∗W_s‖\_1. Let U = {e^{it} : |t| < π/N}, W' = 1_UW_s and W'' = W_s−W'. The sets xU, x ∈ T_N, are disjoint. So ‖κ_L∗W'‖\_1 = ‖κ_L‖‖W'‖\_1 and

‖κ_L∗W_s‖\_1 ≥ ‖κ_L‖(‖W'‖\_1−‖W''‖\_1) = ‖κ_L‖(‖W_s‖\_1−2‖W''‖\_1).

Here ‖W_s‖\_1 ≥ w_s(2^s) = 1. Let H = 2^{s−1} and Δ(x) = max(0,1−|x|/H). As w_s(x) = Δ(x−2H)+½Δ(x−3H), we have |W_s| ≤ (3/2)F, where F is the Fejér kernel with the coefficients Δ(n); and F(e^{it}) = H^{−1}(sin(Ht/2)/sin(t/2))² ≤ π²/(Ht²) for 0 < |t| ≤ π. So ‖W''‖\_1 ≤ (3/2)·(1/π)∫\_{π/N}^∞π²/(Ht²)dt = 3N/(2H) = 3N·2^{−s} ≤ 1/6, and α_i(s) ≥ (1/4)(1−1/3) = 1/6.

So α_i(s) ≥ 1/6 for all s with s_1 < s < s_2; these are m_L−2 = 2^{⌊L/4⌋}−2 numbers. As L is arbitrary, (b) does not hold.

### Step 5: X ≅ H^∞

Let K ≥ 1. Choose L ≥ 4 with 2^{m_L−3} ≥ K+1, and let κ = κ_L. There is a continuous function Ψ : T → [−1,1] with Ψ(x̄)κ({x}) = |κ({x})| for all x ∈ T_{N_L}, because T_{N_L} is finite. Let F be a Fejér kernel with |F∗F∗Ψ−Ψ| ≤ 1/2 on T, let R be its degree, and Φ = F∗Ψ; so |Φ| ≤ 1. Choose σ = {s_1,…,s_2} ∈ 𝒫_L with 2^{s_1} ≥ N_L and 2^{s_1} > R, and let N be a multiple of N_L with 2^{s_1+1} ≤ N ≤ 2^{s_1+2}; so 2R < N. Let i = (L,L,σ), and for f ∈ Z_K and g ∈ X let

a(f) = Q(f(ζ^N)Φ(ζ)e_i), b(g)(z) = N^{−1}Σ_{ω^N=z}F(ω)g_i(ω) for almost all z ∈ T.

The function f(ζ^N)Φ(ζ) has only positive frequencies and its norm is ≤ ‖f‖; so a : Z_K → X and ‖a‖ ≤ C_1. As F ≥ 0 has the mean value 1 and a degree < N, b is a contraction from X to H^∞: the l-th Fourier coefficient of b(g) is Σ_{|r|≤R}F̂(r)ĝ_i(lN−r), which is 0 for l < 0, and N^{−1}Σ_{ω^N=z}F(ω) = 1.

For 1 ≤ l ≤ K and |r| ≤ R we have

2^{s_1} ≤ N/2 ≤ lN+r ≤ (K+1)N ≤ (K+1)2^{s_1+2} ≤ 2^{s_1+m_L−1} = 2^{s_2}.

So by (11.5) and (11.6) E(lN+r)\_{ii} = e_{LL}(lN+r) = κ̂(lN+r) = κ̂(r), because κ is a measure on T_{N_L} and N_L divides N. So the i-th coordinate of a(z^l) is Σ_rΦ̂(r)κ̂(r)ζ^{lN+r} = ζ^{lN}(κ∗Φ)(ζ), and as F·(κ∗Φ) has a degree ≤ 2R < N,

ba(z^l) = z^lN^{−1}Σ_{ω^N=z}F(ω)(κ∗Φ)(ω) = γz^l with γ = ∫F·(κ∗Φ)dm = ∫(F∗F∗Ψ)(x̄)dκ(x) ≥ ∫Ψ(x̄)dκ(x)−½‖κ‖ = ½‖κ‖ ≥ 1/8.

So ba = γι_K on Z_K and ‖a‖‖γ^{−1}b‖ ≤ 8C_1. As K is arbitrary, the A_k factor uniformly through X, and X ≅ H^∞. ∎

*Remark: X satisfies (w), with c = 1/8; so (w) does not imply (i).* Let k ≥ 1. Choose L ≥ 4 with 2^{m_L−1} ≥ 2^{12}k⁴ and σ = {s_1,…,s_2} ∈ 𝒫_L with 2^{s_1} ≥ N_L, and let i = (L,L,σ), N = 2^{s_1+6}k², A_i = T_{N_L} and A_j = ∅ for j ≠ i. By (11.4), and because the coefficients are even, ω_σ∗ω̃_σ = ω_σ; so ν_{ii} = κ_L∗V_{s_2}−κ_L∗V_{s_1−1}. With the kernels F_M of Section 10 we have V_s = 2F_{2^{s+1}}−F_{2^s}, a difference of two functions ≥ 0; so |V_s(e^{it})| ≤ min(2^{s+2},π²/(2^st²)) for 0 < |t| ≤ π. Let ρ = k/N = 1/(64k2^{s_1}). The arcs B(y,ρ), y ∈ T_{N_L}, are disjoint, because ρ ≤ 1/(64N_L). Let τ be the integral of |V_{s_2}| over the complement of B(1,1/(kN)), and τ' the integral of |V_{s_1−1}| over the union of the arcs B(y,ρ), both with respect to m. Then τ ≤ πkN2^{−s_2} = 64πk³2^{−(m_L−1)} ≤ 1/(16k). On the arc around e^{2πip/N_L}, 1 ≤ |p| ≤ N_L/2, we have |t| ≥ π|p|/N_L, hence |V_{s_1−1}| ≤ 2^{s_1+1}/p²; so τ' ≤ (ρ/π)2^{s_1+1}(1+Σ_{p≠0}p^{−2}) ≤ 3·2^{s_1}ρ ≤ 1/(16k). The union of the arcs B(y,ρ), and also that of the arcs B(y,1/(kN)), is invariant under T_{N_L}, and ∫V_{s_2}dm = 1. So the second sum in (10.1) is ≤ ‖κ_L‖(τ+τ') ≤ 1/k, and the first sum in (10.1) is ≥ ‖κ_L‖(1−2τ−τ') ≥ 1/8, because 1/4 ≤ ‖κ_L‖ ≤ 2.

## 12. Finitely many exceptional rows; almost block-diagonal matrices

*An algebraic remark.* Let 𝔄 be a commutative Banach algebra with unit. We consider matrices P = (P_{ij})\_{i,j∈J} over 𝔄 with the norm sup_iΣ_j‖P_{ij}‖ < ∞. Let P² = P, let J be the disjoint union of J_1 and J_2, and let A, B, B', D be the blocks of P which belong to J_1×J_1, J_1×J_2, J_2×J_1, J_2×J_2. Suppose that ‖D‖ < 1. P² = P means A²+BB' = A, AB = B(1−D), B'A = (1−D)B', B'B = D(1−D). Let F = A+B(1−D)^{−1}B'. Then AF = A²+BB' = A, B'F = (1−D)B'+DB' = B' and F² = AF+B(1−D)^{−1}B'F = F. So

(12.1) F² = F; and if F = 0, then P = 0,

because F = 0 gives A = AF = 0, B' = B'F = 0, B(1−D) = AB = 0 and D(1−D) = B'B = 0.

*The norms |μ|\_s.* For s ≥ 1 let I_s = {n ∈ ℤ : 2^{s−1} < n < 2^{s+1}}, let L_s be the space of the trigonometric polynomials with spectrum in I_s, with the L^1-norm, and for μ ∈ M(T) let |μ|\_s be the norm of the operator f ↦ μ∗f in L_s. This operator is determined by the numbers μ̂(n), n ∈ I_s. As the coefficients w̃_s of W̃_s are 1 on I_s and W_s ∈ L_s, we have

(12.2) |μ|\_s ≤ ‖μ∗W̃_s‖\_1 ≤ Σ_{r=−1}^{1}‖μ∗W_{s+r}‖\_1, ‖μ∗W_s‖\_1 ≤ (3/2)|μ|\_s, |μ|\_s ≤ ‖μ‖.

*A square root.* Let J' be a finite set, let G be a J'×J'-matrix of convolution operators in L_s with the coefficients Ĝ(n), n ∈ I_s, let ‖G‖ be its norm in the sense above, and let r = G−G². If ‖Ĝ(n)‖ ≤ 1/8 for all n ∈ I_s and 4‖r‖ < 1, then

(12.3) ‖G‖ ≤ 2‖r‖.

Indeed, for a matrix z of complex numbers with 4(‖z‖+‖z‖²) < 1 the binomial series gives (1−4(z−z²))^{1/2} = 1−2z, because this is an identity between power series in one variable, and under this condition the double series converges absolutely. We use it for z = Ĝ(n), n ∈ I_s. The binomial series for (1−4r)^{1/2} converges in the norm, and its coefficient at n is 1−2Ĝ(n); so (1−4r)^{1/2} = 1−2G, and 2‖G‖ ≤ 1−(1−4‖r‖)^{1/2} ≤ 4‖r‖. (By a second proof, which was found by an auditor of this note, (12.3) remains true with 1/2 in the place of 1/8, and J' need not be finite; see `AUDIT-ROTATION-INVARIANT-SUBSPACES-3-2.md`, Section 5.1.)

**Proposition 16.** Suppose that there are a finite set J_1 ⊂ J and a number N such that for every i ∈ J∖J_1 at most N of the numbers α_i(s), s ≥ 0, are ≥ 1/6. Then (i) or (b) holds; so X ≅ H^∞, or X ≅ l^∞, or dim X < ∞.

So in the remaining case the number of the s with α_i(s) ≥ 1/6 is not bounded uniformly in i ∈ J∖J_1, for every finite set J_1 ⊂ J.

*Proof.* If some E(n)\_{ij} does not tend to 0 for n → ∞, then (i) holds by [R2, Theorem A]. Let E(n)\_{ij} → 0 for all i, j ∈ J. We show that α_i(s) → 0 for s → ∞, for every i ∈ J. As J_1 is finite, then (b) holds. The statement on X follows from [R2, Proposition 2 and Theorem B].

Suppose that this is false for i_0 ∈ J. Then there are c > 0 and 1 ≤ s_1 < s_2 < … with α_{i_0}(s_t) ≥ c for all t, and we can assume that lim_t|ν_{ij}|\_{s_t} exists for all i, j. Let 𝔄 be the commutative Banach algebra of the bounded sequences (T_t)\_t of convolution operators T_t in L_{s_t}, modulo the null sequences, with the norm limsup_t‖T_t‖. For μ ∈ M(T) let π(μ) ∈ 𝔄 be the class of the sequence of the operators f ↦ μ∗f in L_{s_t}. π is a homomorphism, and ‖π(μ)‖ = limsup_t|μ|\_{s_t} ≤ ‖μ‖. Let P = (π(ν_{ij})). Then P² = P, because Σ_lν_{il}∗ν_{lj} and ν_{ij} have the same coefficients at all n ≥ 0. Let J_2 = J∖J_1. For i ∈ J_2 we have α_i(s) < 1/6 for all large s; so by (12.2)

Σ_j‖π(ν_{ij})‖ = Σ_jlim_t|ν_{ij}|\_{s_t} ≤ liminf_tΣ_j|ν_{ij}|\_{s_t} ≤ 3/6 = ½.

So ‖D‖ ≤ ½ in the notation above. We show F = 0. We have F = A+Σ_{p≥0}BD^pB', and all sums over indices converge absolutely. So for every ε ∈ (0,1) there is a J_1×J_1-matrix G = (g_{ij}) of measures with ‖π(G)−F‖ ≤ ε, where π(G) = (π(g_{ij})) and each g_{ij} is a finite sum of convolution products of measures ν_{kl}. Hence ĝ_{ij}(n) → 0 for n → ∞. From F² = F we get ‖π(G)−π(G)²‖ ≤ η with η = 2ε(1+‖F‖). Let ε be so small that 8η < 1. Let G_t be the matrix of the convolution operators in L_{s_t} which belong to G. As J_1 is finite, we have for all large t ‖G_t−G_t²‖ ≤ 2η and ‖Ĝ(n)‖ ≤ 1/8 for n ∈ I_{s_t}; so ‖G_t‖ ≤ 4η by (12.3). Hence ‖F‖ ≤ ε+‖π(G)‖ ≤ ε+4η|J_1|, and for ε → 0 we get F = 0.

By (12.1) P = 0, i.e. |ν_{ij}|\_{s_t} → 0 for t → ∞, for all i, j. By (12.2) and dominated convergence α_{i_0}(s_t) ≤ (3/2)Σ_j|ν_{i_0j}|\_{s_t} → 0, a contradiction. ∎

**Proposition 17.** Let J be the disjoint union of sets J_m with at most p elements, and let δ = 1/(10(2C+1)). Suppose that there is a number N such that for every m and every i ∈ J_m the inequality Σ_{j∉J_m}|ν_{ij}|\_s ≤ δ holds for all s ≥ 1 with at most N exceptions. Then (i) or (b) holds; so X ≅ H^∞, or X ≅ l^∞, or dim X < ∞.

*Proof.* Suppose that (i) does not hold; then K = sup_iΣ_sM_i(s) < ∞ by [R2, Corollary 6]. Fix m and s ≥ 1, and let G be the matrix of the operators f ↦ ν_{ij}∗f in L_s, i, j ∈ J_m. As E(n)² = E(n), the entry (G−G²)\_{ij} is the sum over l ∉ J_m of the products of the operators which belong to ν_{il} and ν_{lj}. So ‖G−G²‖ ≤ Cδ < 1/20 for all s with at most pN exceptions. For n ∈ I_s we have ‖Ĝ(n)‖ ≤ max_{i∈J_m}r_i(n) ≤ max{M_i(s−1),M_i(s) : i ∈ J_m}, and this is ≤ 1/8 for all s with at most 16pK exceptions. For the other s we have ‖G‖ ≤ 2Cδ by (12.3), and by (12.2) α_i(s) ≤ (3/2)Σ_j|ν_{ij}|\_s ≤ (3/2)(2C+1)δ = 3/20 < 1/6 for i ∈ J_m. So at most pN+16pK+1 of the numbers α_i(s), s ≥ 0, are ≥ 1/6. This is (b). ∎

*Two remarks of an auditor of this note* (see `AUDIT-ROTATION-INVARIANT-SUBSPACES-3-2.md`, F7 and Section 6). (1) In Proposition 17 "blocks with at most p elements" cannot be replaced by "at most p entries in each row": in Example 15, where neither (i) nor (b) holds, every row has, for every δ > 0, a set of at most p(δ) entries outside of which Σ_j‖ν_{ij}‖ ≤ δ (take |h−h'| ≤ B in (11.7)). (2) In Example 15 the direct summand of X which belongs to a single L satisfies (b), so it is ≅ l^∞; (b) is lost only in the l^∞-sum over L.

## 13. What is not settled, and credits

* It is not settled whether X ≅ H^∞ whenever (b) does not hold, nor whether one of the conditions (i) and (w) always holds then.
* The matrix (e_{hh'}) is given by the formula for D_iE_j, i, j ≥ 1, in [R, Section 2.1] with i = −h and j = −h', here for all h, h' ∈ ℤ and for semigroups on finite groups; the construction is Acuaviva's (see the introduction of [R]). The semigroup of Step 1 is the analogue, for the groups T_{P_a} in the place of {−1,1}, of the semigroup (3.1), p. 4, in A. Acuaviva, arXiv:2609.17283v1, with λ_j = 1, and the argument of Step 4 is close to his Lemma 4.1, p. 8. In the example the intervals σ of dyadic indices are added, whose length depends on the level h. That a convolution semigroup on a product of many groups can be far from its limit in the total variation long after its Fourier coefficients have become small is well known (cut-off phenomenon); the short proof in Step 4 is a standard argument; see D. A. Levin and Y. Peres, *Markov Chains and Mixing Times*, 2nd ed., with contributions by E. L. Wilmer: Section 7.3 (distinguishing statistics), Proposition 7.14, pp. 95–96 (the random walk on the hypercube; the statistic is the number of the ones), and Chapter 18, Theorem 18.3, p. 265 (cut-off); the page numbers are those of the authors' online copy. For independent copies of a reversible continuous-time chain on a finite set see also B. Ycart, *Cutoff for samples of Markov chains*, ESAIM: Probability and Statistics 3 (1999), 89–106, Proposition 3.5, p. 100 (according to an auditor of this note, who read pp. 89–93 and the statements on pp. 99–101); the groups T_{P_a} are not copies of each other, so a proof is needed here.
* *Section 12.* 1−F is the Schur complement of 1−D in the idempotent matrix 1−P; that it is idempotent is known, for complex matrices see J. K. Baksalary, O. M. Baksalary and T. Szulc, *Properties of Schur complements in partitioned idempotent matrices*, Linear Algebra Appl. 379 (2004), 303–318, Theorem 2.1. The series in the proof of (12.3) is the usual one by which one passes from an almost idempotent element of a Banach algebra to an idempotent; see M. Daws and B. Horváth, *Ring-theoretic (in)finiteness in reduced products of Banach algebras*, arXiv:1912.07108v2 (Canad. J. Math. 73 (2021), 1423–1458), Proposition 2.6, p. 7, where it is called well known. Algebras of bounded sequences modulo null sequences, like 𝔄 in the proof of Proposition 16, are the asymptotic sequence algebras of that paper (p. 2).
* Theorems which are used by name only: Fejér's theorem, Bernstein's inequality and Chebyshev's inequality; and those on which the quoted statements of [I], [R] and [R2] depend.
* The results and proofs were found by three AI agents: Sections 10 and 11 by the first one, Section 12 by the second one (a weaker form of Proposition 16, with another proof, had been found before by the first one), and the remark at the end of Section 11 by the second and the third one, independently. Before the audit every proof was checked line by line by at least one AI agent who had not found this proof. No human has checked the proofs.
