*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It proves one result in the programme of P031, for finite-dimensional subspaces that are invariant under a group. It says nothing about complemented subspaces that are not invariant. Two other AI agents, who had no part in writing the text, audited it in a hostile way, each of them a part: the first one Sections 2 to 5 (`AUDIT-INVARIANT-COMPLEMENTED-SUBSPACES-A.md`), the second one Sections 1 and 6 to 9, with a second reading of Sections 4 and 5 and a comparison with the literature (`AUDIT-INVARIANT-COMPLEMENTED-SUBSPACES-B.md`). The verdicts are VALID and VALID WITH MINOR FIXES. Neither auditor found an error in a proof. Their findings are carried out in this version: all findings of the second one (F1 to F9) and the optional remarks R2 to R4 of the first one; its remarks R1 and R5 are mentioned in Section 4 and in Sections 1 and 8. Two pieces were added after the two audits and were not seen by the auditors: the part "What is new" of Section 1 and the remark on the bidisc at the end of Section 4. The coordinating AI agent re-derived the remark and, in that part, the argument for one factor. The two pieces lower the claim: for one factor and for the bidisc the theorem for invariant subspaces also follows from known theorems, and the result seems to be new only for products of three or more factors. After the audits the author also made small clarifications in the proofs, without changing an argument, and completed the credits in Section 9. The AI agent that prepared the publication changed the title, which named ball and polydisc algebras, and put the remarks of the reports and of the author together. The reports also contain second derivations of single steps (listed in Section 8). Two of them, Sections 4.1 and 4.2 of the second report, together are a second derivation of Theorem 3 for D = 1. On 30 December 2026 one sentence in Section 9 on the theorems of I. Kessler was corrected: it said wrongly that they do not cover ℕ^d for d ≥ 2. The claims of this note do not change. There is no independent second proof. The text is not refereed, and no human has checked it. sha256 of the audited version: 9cbb029a1bb9a5e7e151d3f06a297ad1060b7193d2bb6a9eb884b4996741c5de.*

# Subspaces ℓ_∞^k of proportional dimension in invariant complemented subspaces of algebras of analytic functions on products of balls

Problem P031 (J. Bourgain, *New Banach space properties of certain spaces of analytic functions*, Proc. Int. Congr. Math. Warszawa 1983, p. 947). It is a programme and not a single question, see Section 8.

Notation. ℕ = {0,1,2,…}. All spaces are complex. B_m is the open unit ball of ℂ^m, S_m its boundary (S_1 = 𝕋), σ_m the rotation invariant probability measure on S_m, ⟨z,ζ⟩ = Σ z_j ζ̄_j. For isomorphic Banach spaces d(E,F) = inf ‖u‖‖u^{-1}‖ is the Banach–Mazur distance. An n-dimensional subspace E of X is M-complemented if there is a linear projection of X onto E of norm ≤ M. Three letters have two meanings each: d is the number of balls, and d(E,F) is a distance; D is the dimension of ℂ^D and, in Theorem 3, the number of half-spaces; ℓ_1, ℓ_2, ℓ_∞ are sequence spaces, and in Theorem 3 ℓ_1,…,ℓ_D are homomorphisms.

## 1. Results

Fix integers d ≥ 1 and m_1,…,m_d ≥ 1 and put

Ω = B_{m_1} × … × B_{m_d} ⊂ ℂ^D, D = m_1+…+m_d, Σ = S_{m_1} × … × S_{m_d}, 𝒰 = U(m_1) × … × U(m_d).

A(Ω) is the algebra of continuous functions on the closure of Ω that are holomorphic in Ω, and H^∞(Ω) the algebra of bounded holomorphic functions on Ω, both with the supremum norm. The group 𝒰 acts on Ω; a subspace E of H^∞(Ω) is *invariant* if f∘u ∈ E for f ∈ E, u ∈ 𝒰.

* d = 1: Ω is the ball B_m, and invariance means invariance under the full unitary group.
* m_1 = … = m_d = 1: Ω is the polydisc 𝔻^d, and invariance means invariance under all rotations (z_1,…,z_d) → (e^{it_1}z_1,…,e^{it_d}z_d).

**Theorem 1.** For all M ≥ 1 and 0 < τ ≤ 1 there are δ > 0 and λ < ∞, depending only on M, τ and m_1,…,m_d, with the following property. Let X be A(Ω) or H^∞(Ω), and let E ⊂ X be an invariant subspace of finite dimension n ≥ 1. Suppose that

(1.1) there is a linear operator Q: X → E with ‖Q‖ ≤ M and |tr(Q|\_E)| ≥ τn.

Then E contains a subspace F with dim F ≥ δn and d(F, ℓ_∞^{dim F}) ≤ λ.

Conversely, if a subspace E of X with dim E = n contains a subspace F with dim F ≥ δn and d(F, ℓ_∞^{dim F}) ≤ λ, then (1.1) holds with M = λ and τ = δ.

If E is M-complemented, then the projection satisfies (1.1) with τ = 1. Hence:

**Corollary 2.** Every invariant n-dimensional M-complemented subspace of A(B_m), H^∞(B_m), A(𝔻^d) or H^∞(𝔻^d) contains a subspace F with dim F ≥ δn and d(F, ℓ_∞^{dim F}) ≤ λ. Here δ > 0 and λ < ∞ depend only on M and on m, respectively on M and d.

For H^∞(𝔻) and *all* M-complemented n-dimensional subspaces this is Bourgain's theorem [B1, Theorem 5.1]. Corollary 2 is its analogue in several variables for invariant subspaces.

**What is new.** The result seems to be new for products of three or more factors (polydiscs of dimension at least 3, products of at least three balls). For one factor and for the bidisc the theorem for invariant subspaces also follows from known theorems (Bourgain 1982 and 1984; McGehee, Pigno, Smith). The details are as follows.

*One factor.* By Lemma 7 there is a measure μ on 𝕋 with ‖μ‖ ≤ M and μ̂ = 1_Λ on ℕ. The inequality of McGehee, Pigno and Smith (Ann. of Math. 113 (1981), 613–618), applied to the measure ν with ν̂(j) = μ̂(max Λ − j), gives |Λ| ≤ e^{cM} with an absolute constant c. For the disc this means n ≤ e^{cM}, and Corollary 2 says nothing. For the ball E contains a space H_k with dim H_k ≥ e^{−cM}n. The orthogonal projection of C(S_m) onto H_k has norm ≤ 2^{m−1}. So H_k is a P_λ-space with λ = 2^{m−1}, and one can apply Bourgain's theorem on finite-dimensional P_λ-spaces (Studia Math. 72 (1982), 285–289, Theorem 1; [B3] in Section 9).

*The bidisc.* For the bidisc Theorem 1 also follows from known interpolation inequalities; see the remark after Proposition 12. The remark does not treat products of two balls other than the bidisc, and it was not checked whether its method covers them.

*Three or more factors.* For products of three or more factors I do not know such a proof, and there the result seems to be new. The proof below is the same in all cases. Invariance reduces everything to scalar multipliers, and the last step, from a kernel to ℓ_∞^k, follows Bourgain's proof of 1982 for spaces C(K). What remains is Proposition 12. In the form in which it is used here it says: let a multiplier on an intersection of D half-spaces have norm at most M and a support of at most n points, and let it be at least τ/2 at τn/(2M) or more of these points; then at least εn of the points at which it is at least τ/2 lie in one dyadic box, where ε > 0 depends only on M, τ and D. The second auditor, who has not seen the remark on the bidisc, did not find this statement elsewhere. It gives uniform results for every number of factors and for the general condition (1.1).

**On condition (1.1).** It depends only on τ/M: replace Q by Q/M. By trace duality it says that the nuclear norm of the inclusion E → X is at least (τ/M)n. For every finite-dimensional subspace of a space C(K), invariant or not, it is equivalent, up to constants, to the conclusion of Theorem 1 (Lemma 6 and Section 4.2 of the second audit report). For the disc Theorem 1 holds without invariance, by Bourgain's proof of [B1, Theorem 5.1] after three changes (F8 in the second audit report). For the balls B_m with m ≥ 2, (1.1) is much weaker than the hypothesis of Corollary 2, and the argument for one factor given above does not cover it.

The combinatorial part of the proof works for intersections of half-spaces in any discrete abelian group. This gives the following version. Let G be a compact abelian group with (discrete) dual group Γ, written additively, with characters χ_γ (γ ∈ Γ). Let ℓ_1,…,ℓ_D: Γ → ℝ be homomorphisms and

Γ_+ = {γ ∈ Γ : ℓ_i(γ) ≥ 0 for i = 1,…,D}, C_{Γ_+}(G) = {f ∈ C(G) : f̂(γ) = 0 for γ ∉ Γ_+}.

**Theorem 3.** For all M ≥ 1, 0 < τ ≤ 1 and D ≥ 0 there are δ > 0 and λ < ∞, depending only on M, τ and D (not on G and not on the ℓ_i), such that: if E is a translation invariant subspace of X = C_{Γ_+}(G) of finite dimension n ≥ 1 and (1.1) holds, then E contains a subspace F with dim F ≥ δn and d(F, ℓ_∞^{dim F}) ≤ λ.

For D = 0 and M-complemented E this is not new. J. Bourgain, *A remark on finite-dimensional P_λ-spaces*, Studia Math. 72 (1982), 285–289, Theorem 1 ([B3] in Section 9), proves it for all M-complemented finite-dimensional subspaces of spaces C(K), invariant or not, and his proof also gives the version with (1.1). For D = 1 and M-complemented E there is also a short proof, by the method of McGehee, Pigno and Smith [MPS] together with Lemma 5 (second audit report, Section 4.3); the second auditor does not know a place in the literature where this case is stated. For G = 𝕋² and Γ_+ = ℕ², the case of the bidisc, the theorem also follows from a known inequality (remark after Proposition 12). For D ≥ 3 I know no other proof. The converse (Lemma 6) holds here too.

The next statement shows what the hypotheses do.

**Proposition 4.**
(a) The constants δ and λ cannot both be independent of the number of variables: in Corollary 2 one has δ ≤ 2λ²/d for A(𝔻^d) and δ ≤ λ²/m for A(B_m). In A(𝔻^d) the span of the coordinate functions z_1,…,z_d is invariant, 1-complemented and isometric to ℓ_1^d. If F ⊂ ℓ_1^d and d(F, ℓ_∞^k) ≤ λ with k = dim F, then k ≤ 2λ². In A(B_m) the span of z_1,…,z_m is invariant, 1-complemented and isometric to ℓ_2^m, and there k ≤ λ².
(b) E itself need not be close to ℓ_∞^n. The space E_N of homogeneous polynomials of degree N in A(𝔻²) is invariant and 1-complemented, it has dimension N+1, and d(E_N, ℓ_∞^{N+1}) ≥ c log(N+1) with an absolute constant c > 0.
(c) If the conclusion of Corollary 2 were true for all (not only for the invariant) M-complemented finite-dimensional subspaces of A(𝔻^d), for some d, then the dual space A(𝔻^d)\* would have finite cotype.

Part (c) explains why the invariance is not dropped here. Whether A(𝔻²)\* has finite cotype was asked by Bourgain (*Bilinear forms on H^∞ and bounded bianalytic functions*, Trans. Amer. Math. Soc. 286 (1984), 313–337, Section 6, Problem 1(b); see also *Some results on the bidisc algebra*, Astérisque 131 (1985), 279–298, p. 285: "it seems even unknown whether or not A(D²)\* has a finite cotype"). I do not know an answer. It is Problem P047 of this collection, and it is not treated here. The proof of (c) combines well-known facts: the Maurey–Pisier theorem, and the fact that X contains the spaces ℓ_1^n uniformly complemented if and only if X\* contains the spaces ℓ_∞^n uniformly (see F. Bombal, M. Fernández-Unzueta, I. Villanueva, *Local structure and copies of c_0 and ℓ_1 in the tensor product of Banach spaces*, Bol. Soc. Mat. Mexicana (3) 10 (2004), 195–202, Proposition (1.8); quoted from a literature check by another AI agent; not read by the author).

## 2. Two general lemmas

**Lemma 5.** Let Σ be a compact Hausdorff space with a regular Borel probability measure σ, let E be a finite-dimensional space of continuous functions on Σ with the supremum norm, and let n ≥ 1, B ≥ 1, 0 < η ≤ 1. Let T(z,ζ) = Σ_j u_j(z)v_j(ζ) be a finite sum with continuous u_j, v_j such that for all z, ζ ∈ Σ

(i) T(·,ζ) ∈ E and |T(z,ζ)| = |T(ζ,z)|; (ii) ∫|T(z,ζ)| dσ(ζ) ≤ B; (iii) |T(z,ζ)| ≤ Bn; (iv) ∫|T(z,ζ)|² dσ(ζ) ≥ ηn.

Then E contains a subspace F with dim F ≥ η³n/(2048B⁶) and d(F, ℓ_∞^{dim F}) ≤ 16B²/η. (T is a finite sum of products. So T is measurable with respect to the product σ-algebra, and Fubini's theorem can be applied also if Σ is not metrizable.)

*Proof.* Put t = ηn/(2B), U_z = {ζ : |T(z,ζ)| > t} and β = η/(2B). By (ii), ∫\_{Σ∖U_z}|T(z,ζ)|²dσ(ζ) ≤ tB = ηn/2. So (iv) and (iii) give

(2.1) ∫\_{U_z}|T(z,ζ)|dσ(ζ) ≥ (Bn)^{-1}∫\_{U_z}|T(z,ζ)|²dσ(ζ) ≥ β for every z.

Also σ(U_z) ≤ B/t = 2B²/(ηn), and by the symmetry in (i), for every ζ,

(2.2) σ{z : ζ ∈ U_z} = σ(U_ζ) ≤ 2B²/(ηn).

Let N = 1 + ⌊ηn/(4B²)⌋ and let θ_1,…,θ_N be independent random points of Σ with law σ. Put A_k = U_{θ_k} ∖ ⋃\_{l≠k}U_{θ_l}. These sets are disjoint. For fixed ζ the events {ζ ∈ U_{θ_l}} are independent, and each has probability at most 2B²/(ηn). Hence by (2.1)

𝔼 ∫\_{A_k}|T(θ_k,ζ)|dσ(ζ) ≥ (1 − (N−1)·2B²/(ηn)) ∫∫\_{ζ∈U_z}|T(z,ζ)|dσ(z)dσ(ζ) ≥ β/2.

Fix points θ_1,…,θ_N with Σ_k∫\_{A_k}|T(θ_k,ζ)|dσ(ζ) ≥ Nβ/2. Every term of this sum is at most B. So the set 𝒦 of all k with ∫\_{A_k}|T(θ_k,ζ)|dσ(ζ) ≥ κ := β/4 satisfies Nβ/2 ≤ |𝒦|B + Nβ/4, that is, |𝒦| ≥ Nβ/(4B). In particular 𝒦 ≠ ∅ and κ ≤ B.

For k ∈ 𝒦 let ω_k(ζ) be the complex conjugate of the sign of T(θ_k,ζ) (so |ω_k| ≤ 1 and ω_k(ζ)T(θ_k,ζ) = |T(θ_k,ζ)|), and put

x_k(z) = ∫\_{A_k}T(z,ζ)ω_k(ζ)dσ(ζ).

Then x_k ∈ E (because T is a finite sum and T(·,ζ) ∈ E for all ζ, x_k is an integral of a bounded measurable function with values in the finite-dimensional space E), x_k(θ_k) ≥ κ, and, since the A_k are disjoint,

(2.3) Σ_{k∈𝒦}|x_k(z)| ≤ ∫|T(z,ζ)|dσ(ζ) ≤ B for all z ∈ Σ.

Let p = κ/(4B) ≤ 1/4 and let R be a random subset of 𝒦 that contains each element independently with probability p. For k ∈ 𝒦, by (2.3) and Markov's inequality,

P(k ∈ R and Σ_{l∈R, l≠k}|x_l(θ_k)| > κ/2) ≤ p·(2/κ)·pB = p/2.

So the expected number of k ∈ R with Σ_{l∈R,l≠k}|x_l(θ_k)| ≤ κ/2 is at least p|𝒦|/2. Hence there is a set R' ⊂ 𝒦 with |R'| ≥ p|𝒦|/2 and Σ_{l∈R',l≠k}|x_l(θ_k)| ≤ κ/2 for all k ∈ R'. (Take the set of all such k for a suitable R; passing to a subset only decreases the sums.) For scalars (c_k)\_{k∈R'} choose k_0 with |c_{k_0}| = max|c_k|. Then

(κ/2)max|c_k| ≤ |Σ_l c_l x_l(θ_{k_0})| ≤ ‖Σ_l c_l x_l‖ ≤ B max|c_k|.

So F = span{x_k : k ∈ R'} has dimension |R'| and d(F, ℓ_∞^{|R'|}) ≤ 2B/κ = 8B/β = 16B²/η. Finally |R'| ≥ (p/2)(Nβ/(4B)) ≥ (β/(32B))·(β/(4B))·(ηn/(4B²)) = η³n/(2048B⁶). ∎

**Lemma 6** (converse part of Theorem 1). Let X be a Banach space, let E ⊂ X with dim E = n, and let F ⊂ E with dim F ≥ δn and d(F, ℓ_∞^{dim F}) ≤ λ. Then there is Q: X → E with ‖Q‖ ≤ λ and tr(Q|\_E) ≥ δn.

*Proof.* Put k = dim F, and let u: F → ℓ_∞^k be an isomorphism with ‖u‖‖u^{-1}‖ ≤ λ (the infimum in the definition of d is attained in finite dimensions). By the Hahn–Banach theorem, applied to the k coordinates, u extends to ũ: X → ℓ_∞^k with ‖ũ‖ = ‖u‖. The operator Q = u^{-1}ũ is a projection of X onto F with ‖Q‖ ≤ λ, and tr(Q|\_E) = dim F because Q|\_E is a projection of E onto F. ∎

## 3. Reduction to multipliers

Points of ℂ^D are written z = (z^{(1)},…,z^{(d)}) with z^{(i)} ∈ ℂ^{m_i}. For t ∈ 𝕋^d = (ℝ/2πℤ)^d let e^{it}z = (e^{it_1}z^{(1)},…,e^{it_d}z^{(d)}). For k ∈ ℕ^d let H_k be the space of all polynomials on ℂ^D that are homogeneous of degree k_i in z^{(i)} for every i, and let

w(k) = dim H_k = Π_i C(k_i+m_i−1, m_i−1).

Let σ = σ_{m_1}⊗…⊗σ_{m_d}, a 𝒰-invariant probability measure on Σ. By the maximum principle in each of the variables z^{(i)}, the norm of a polynomial in X is its supremum over Σ.

**Lemma 7.** (a) Every nonzero 𝒰-invariant subspace of H_k is equal to H_k. The reproducing kernel of H_k ⊂ L²(σ) is

K_k(z,ζ) = w(k) Π_i ⟨z^{(i)},ζ^{(i)}⟩^{k_i} (z, ζ ∈ Σ).

(b) Let E and Q be as in Theorem 1. Then there is a finite set Λ ⊂ ℕ^d with E = ⊕\_{k∈Λ}H_k; in particular n = Σ_{k∈Λ}w(k). There are also a function q: ℕ^d → [−M,M] with q = 0 outside Λ and Σ_{k∈Λ}q(k)w(k) ≥ τn, and a complex Borel measure μ on 𝕋^d with ‖μ‖ ≤ M such that

(3.1) μ̂(k) := ∫e^{−ik·t}dμ(t) = q(k) for all k ∈ ℕ^d.

*Proof.* (a) Let V ≠ 0 be an invariant subspace of H_k with reproducing kernel K_V. (So K_V(·,ζ) ∈ V and f(ζ) = ∫f(z)\overline{K_V(z,ζ)}dσ(z) for f ∈ V.) Since σ and V are invariant, K_V(uz,uζ) = K_V(z,ζ) for u ∈ 𝒰. Let e ∈ Σ be the point all of whose blocks are the first unit vector. The polynomial K_V(·,e) is invariant under the stabilizer of e. This stabilizer contains, for each i, all maps which multiply the last m_i−1 coordinates of z^{(i)} by a common unimodular number. By homogeneity in each block the invariance holds for K_V(·,e) as a polynomial on ℂ^D. So only the first coordinates of the blocks occur in K_V(·,e), and therefore K_V(z,e) = c Π_i(z_1^{(i)})^{k_i} = cΠ_i⟨z^{(i)},e^{(i)}⟩^{k_i}. As 𝒰 is transitive on Σ, K_V(z,ζ) = cΠ_i⟨z^{(i)},ζ^{(i)}⟩^{k_i} for all z, ζ ∈ Σ. Here c ≠ 0 because V ≠ 0. So V, which is the span of the functions K_V(·,ζ), is the span of the functions Π_i⟨·,ζ^{(i)}⟩^{k_i}, and this space does not depend on V. Hence V = H_k. Finally c = ∫K_V(z,z)dσ(z) = dim V = w(k).

(b) For f ∈ H^∞(Ω) put f_t(z) = f(e^{it}z). The k-homogeneous part of f is f_k(z) = (2π)^{-d}∫f_t(z)e^{−ik·t}dt ∈ H_k. Let f ∈ E. The map t → f_t ∈ E is continuous for pointwise convergence on Ω. On the finite-dimensional space E the topology of pointwise convergence is the norm topology. Hence f_k ∈ E for all k. The spaces E∩H_k are linearly independent, so only finitely many of them are ≠ 0. Therefore f − Σ_k f_k is a finite sum, and it is 0 because all its homogeneous parts vanish. So E = ⊕\_{k∈Λ}(E∩H_k), where Λ = {k : E∩H_k ≠ 0} is finite. By (a), E∩H_k = H_k for k ∈ Λ.

Multiplying Q by a unimodular constant we may assume that tr(Q|\_E) ≥ τn. For a polynomial f put

Q_0f = ∫\_𝒰 (Q(f∘u))∘u^{-1} du,

with the Haar probability measure of 𝒰. The integrand is a continuous E-valued function of u, because u → f∘u is continuous into a finite-dimensional space of polynomials and because E consists of polynomials, so that 𝒰 acts continuously on E. So Q_0f ∈ E and ‖Q_0f‖ ≤ M‖f‖. Also Q_0(f∘v) = (Q_0f)∘v for v ∈ 𝒰, and tr(Q_0|\_E) = tr(Q|\_E). Applying this to v = e^{it} we get Q_0(H_k) ⊂ E∩H_k. So Q_0 = 0 on H_k for k ∉ Λ. For k ∈ Λ an eigenspace of Q_0|\_{H_k} is a nonzero invariant subspace, so Q_0|\_{H_k} = q_0(k)·id by (a). Thus Q_0f = Σ_{k∈Λ}q_0(k)f_k and Σ_{k∈Λ}q_0(k)w(k) = tr(Q|\_E) ≥ τn.

For a polynomial g(ω) = Σ_k ĝ(k)ω^k in ω ∈ ℂ^d let f(z) = g(z_1^{(1)},…,z_1^{(d)}). Then ‖f‖\_X = sup_{𝔻^d}|g| and f_k = ĝ(k)Π_i(z_1^{(i)})^{k_i}. Evaluating Q_0f at e we obtain |Σ_{k∈Λ}q_0(k)ĝ(k)| ≤ M sup_{𝕋^d}|g|. By the Hahn–Banach and Riesz theorems there is a complex measure ν on 𝕋^d with ‖ν‖ ≤ M and ∫g(e^{it})dν(t) = Σ_{k∈Λ}q_0(k)ĝ(k) for all g. Let μ_0 be the image of ν under t → −t. Then μ̂_0 = q_0 on ℕ^d, where q_0 := 0 outside Λ. Let μ_0^\*(A) = \overline{μ_0(−A)}; its transform is the complex conjugate of μ̂_0. The measure μ = (μ_0+μ_0^\*)/2 and q = Re q_0 have all the required properties; |q| ≤ M because |μ̂| ≤ ‖μ‖ ≤ M. ∎

## 4. Alternating sums and localization

In this section Γ, G, ℓ_1,…,ℓ_D and Γ_+ are as in Theorem 3. For Theorem 1 we shall use Γ = ℤ^D, G = 𝕋^D, ℓ_i(a) = a_i and Γ_+ = ℕ^D. For a complex measure μ on G let μ̂(γ) = ∫\overline{χ_γ}dμ. For φ: Γ_+ → ℂ let

‖φ‖\_\* = inf{‖μ‖ : μ a complex regular Borel measure on G with μ̂ = φ on Γ_+}.

Convolution of measures shows ‖φψ‖\_\* ≤ ‖φ‖\_\*‖ψ‖\_\*. If f is a trigonometric polynomial on G whose frequencies all lie in Γ_+, then

(4.1) |Σ_{γ∈Γ_+}φ(γ)f̂(γ)| ≤ ‖φ‖\_\*‖f‖\_∞,

because the sum is ∫f(x^{-1})dμ(x) for every μ with μ̂ = φ on Γ_+.

**Lemma 8.** Let c > 0 and let a_1,…,a_m ∈ Γ_+ be such that for each i = 1,…,D the sequence ℓ_i(a_1),…,ℓ_i(a_m) is monotone (non-decreasing or non-increasing; this may depend on i). Then for all odd s ≤ m and all j_1 < … < j_s

(4.2) a_{j_1} − a_{j_2} + a_{j_3} − … + a_{j_s} ∈ Γ_+,

and the function

f = Σ_{s ≤ m, s odd} (−1)^{(s−1)/2} c^s Σ_{j_1<…<j_s} χ_{a_{j_1}−a_{j_2}+…+a_{j_s}}

satisfies ‖f‖\_∞ ≤ (1+c²)^{m/2}.

*Proof.* If ℓ_i(a_j) is non-decreasing in j, then ℓ_i of the element (4.2) is ℓ_i(a_{j_1}) + Σ(ℓ_i(a_{j_{2r+1}}) − ℓ_i(a_{j_{2r}})) ≥ ℓ_i(a_{j_1}) ≥ 0. If it is non-increasing, then ℓ_i of (4.2) is Σ(ℓ_i(a_{j_{2r−1}}) − ℓ_i(a_{j_{2r}})) + ℓ_i(a_{j_s}) ≥ 0. This proves (4.2). Define f_0 = 0, g_0 = 1 and

f_j = f_{j−1} + cχ_{a_j}g_{j−1}, g_j = g_{j−1} − c\overline{χ_{a_j}}f_{j−1}.

Since |χ_{a_j}| = 1, the mixed terms cancel and |f_j|²+|g_j|² = (1+c²)(|f_{j−1}|²+|g_{j−1}|²). So |f_m|² ≤ (1+c²)^m. Expanding the recursion one finds f_m = f. ∎

**Lemma 9.** Let B ≥ 1 and 0 < α ≤ 1. There are an integer m ≥ 3 and a number c_1 > 0, depending only on B, α, D, with the following property. Let φ: Γ_+ → ℝ have finite support S, let ‖φ‖\_\* ≤ B, and let 𝒯 ⊂ {γ : φ(γ) ≥ α} be nonempty. Then there is an odd integer s with 3 ≤ s ≤ m and

#{(t_1,…,t_s) ∈ 𝒯^s : t_1 − t_2 + … + t_s ∈ S} ≥ c_1|𝒯|^s.

*Proof.* Let m ≥ 3 be the least integer with m > eB²/α². Put J_0 = m and J_{i+1} = (J_i−1)²+1. By the theorem of Erdős and Szekeres every sequence of (r−1)²+1 real numbers has a monotone subsequence of length r. Applying this D times we see that every sequence of length J = J_D in Γ has a subsequence of length m on which each ℓ_i is monotone.

Let (t_1,…,t_J) ∈ 𝒯^J, and let a_1,…,a_m be such a subsequence. Let f be as in Lemma 8 with c = m^{-1/2}. By Lemma 8 all frequencies of f are in Γ_+, and ‖f‖\_∞ ≤ √e. The left side of (4.1) is linear in f. So it is |cΣ_jφ(a_j)+Σ±c^sφ(a_{j_1}−a_{j_2}+…+a_{j_s})|, where the second sum is over all odd s ≥ 3 and j_1 < … < j_s; this holds also if some of the points or of the frequencies coincide. If no alternating sum (4.2) with odd s ≥ 3 is in S, then the left side of (4.1) is |cΣ_jφ(a_j)| ≥ αm^{1/2}, and so αm^{1/2} ≤ B√e, a contradiction to the choice of m. So for every (t_1,…,t_J) ∈ 𝒯^J there is a set I = {i_1<…<i_s} ⊂ {1,…,J} with s odd, 3 ≤ s ≤ m, and t_{i_1}−t_{i_2}+…+t_{i_s} ∈ S. There are at most 2^J sets I. So one and the same set I works for at least 2^{−J}|𝒯|^J of the J-tuples. The condition involves only the coordinates in I. This gives the assertion with c_1 = 2^{−J}. ∎

Let 𝒟 be the partition of [0,∞) into {0} and the intervals [2^p,2^{p+1}), p ∈ ℤ.

**Lemma 10.** Let B, α, φ, S, 𝒯, m, c_1 be as in Lemma 9. Let n ≥ |S| and |𝒯| ≥ ϑn with ϑ > 0. Then for each i ∈ {1,…,D} there is I ∈ 𝒟 with #{γ ∈ 𝒯 : ℓ_i(γ) ∈ I} ≥ ϑ'n, where ϑ' > 0 depends only on B, α, D, ϑ.

*Proof.* Take s from Lemma 9 and let ℛ be the set of all (t_0,t_1,…,t_s) ∈ S×𝒯^s with t_0 = t_1−t_2+…+t_s. So |ℛ| ≥ c_1|𝒯|^s. For such a tuple

ℓ_i(t_0)+ℓ_i(t_2)+…+ℓ_i(t_{s−1}) = ℓ_i(t_1)+ℓ_i(t_3)+…+ℓ_i(t_s),

all terms are ≥ 0, and each side has r = (s+1)/2 terms. Let j be an index for which ℓ_i(t_j) is the largest of all s+1 numbers, and let j' be an index on the other side for which ℓ_i(t_{j'}) is the largest number on that side. Then ℓ_i(t_{j'}) ≤ ℓ_i(t_j) ≤ rℓ_i(t_{j'}). So there are positions j ≠ j' such that for at least |ℛ|/(s+1)² tuples of ℛ

(4.3) ℓ_i(t_j) ≤ rℓ_i(t_{j'}) and ℓ_i(t_{j'}) ≤ rℓ_i(t_j).

One of the two positions is not 0; call it k, and the other one l. So t_k ∈ 𝒯 and t_l ∈ S. If the pair (t_l,t_k) is given, there are at most |𝒯|^{s−2} tuples in ℛ with this pair. Indeed, if l = 0, the remaining s−1 ≥ 2 entries are in 𝒯, and s−2 of them determine the last one by the linear relation. If l ≠ 0, the remaining entries are t_0 and s−2 entries in 𝒯. The linear relation determines t_0 by these s−2 entries and the given pair (t_l,t_k). So there are again at most |𝒯|^{s−2} tuples. Hence at least c_1|𝒯|²/(s+1)² pairs (t_l,t_k) ∈ S×𝒯 satisfy (4.3). As |S| ≤ n, there is a ∈ S such that at least c_1|𝒯|²/((s+1)²n) ≥ c_1ϑ²n/(s+1)² elements b ∈ 𝒯 satisfy r^{-1}ℓ_i(a) ≤ ℓ_i(b) ≤ rℓ_i(a). If ℓ_i(a) = 0, take I = {0}. Otherwise [r^{-1}ℓ_i(a), rℓ_i(a)] meets at most 2+2log_2r members of 𝒟, and one of them has the required property with ϑ' = c_1ϑ²/((s+1)²(2+2log_2r)). Take the minimum over the finitely many values of s. ∎

**Lemma 11.** For every I ∈ 𝒟 there is a function h_I: ℝ → [0,1] with h_I = 1 on I and h_I = 0 on (−∞,0), such that for each i the function h_I∘ℓ_i on Γ is the transform of a complex measure on G of norm ≤ 3.

*Proof.* For I = {0} let h_I = 1_{\{0\}}. Then h_I∘ℓ_i is the indicator function of the subgroup ker ℓ_i, which is the transform of the Haar probability measure of the annihilator of ker ℓ_i in G. Now let I = [2^p,2^{p+1}), r = 2^{p−1}, c = 3r. Let Δ_ρ(x) = max(0,1−|x|/ρ). The function h_I(x) = 2Δ_{2r}(x−c) − Δ_r(x−c) equals 1 for |x−c| ≤ r, that is on [2^p,2^{p+1}], it vanishes for |x−c| ≥ 2r, in particular for x ≤ r, and it is linear in between. So 0 ≤ h_I ≤ 1. We have Δ_ρ(x) = ∫\_ℝ e^{−ixt}dκ_ρ(t) with a probability measure κ_ρ on ℝ (Fejér). For real t the function γ → e^{−iℓ_i(γ)t} is a character of Γ, that is, γ → \overline{χ_γ(x_t)} for a point x_t ∈ G depending continuously on t. So γ → Δ_ρ(ℓ_i(γ)−c) = ∫\overline{χ_γ(x_t)}e^{ict}dκ_ρ(t) is the transform of a measure of norm ≤ 1, namely of the image of e^{ict}dκ_ρ(t) under t → x_t. This gives the bound 2+1 = 3. ∎

**Proposition 12 (localization).** For B_0 ≥ 1, 0 < α ≤ 1, 0 < ϑ_0 ≤ 1 and D ≥ 0 there is ε > 0, depending only on these numbers, with the following property. Let φ: Γ_+ → ℝ have finite support S, |S| ≤ n, ‖φ‖\_\* ≤ B_0 and #{γ : φ(γ) ≥ α} ≥ ϑ_0n. Then there are I_1,…,I_D ∈ 𝒟 with

#{γ ∈ Γ_+ : φ(γ) ≥ α and ℓ_i(γ) ∈ I_i for i = 1,…,D} ≥ εn.

*Proof.* We show by induction on i = 0,1,…,D that there are I_1,…,I_i ∈ 𝒟 such that 𝒯_i = {γ : φ(γ) ≥ α, ℓ_j(γ) ∈ I_j for j ≤ i} has at least ϑ_in elements, where ϑ_i > 0 depends only on B_0, α, ϑ_0, D. For i = 0 this is the hypothesis. Suppose that it is true for i−1. Put φ_i = φ·Π_{j<i}h_{I_j}∘ℓ_j. By Lemma 11, ‖φ_i‖\_\* ≤ 3^{i−1}B_0. The support of φ_i is contained in S, and φ_i = φ ≥ α on 𝒯_{i−1}. So Lemma 10, applied to φ_i and 𝒯_{i−1}, gives I_i ∈ 𝒟 such that 𝒯_i = {γ ∈ 𝒯_{i−1} : ℓ_i(γ) ∈ I_i} has at least ϑ_in elements. Take ε = ϑ_D. ∎

One of the auditors remarks that the cut-offs h_{I_j} are not needed in this proof, see R1 in Section 3 of the first audit report. Lemma 11 is then needed only for Theorem 3.

**Remark (the bidisc).** (Added after the two audits, not seen by the auditors.) For the bidisc the localization also follows from a known inequality, with better constants. Let Λ, q, μ be as in Lemma 7 with d = 2 and m_1 = m_2 = 1, so |Λ| = n, and put g = Σ_{k∈Λ}q(k)z^k. Let R be the orthogonal projection of L²(𝕋²) onto the closed span of the monomials z^k, k ∈ ℕ². By J. Bourgain (Trans. Amer. Math. Soc. 286 (1984), Corollary 4.3; Astérisque 131 (1985), Proposition 3, p. 282)

(∗) ‖R[f]‖\_p ≤ C(p,r)‖f‖\_1^θ‖R[f]‖\_r^{1−θ} for 1 < p < r < ∞ and 1/p = θ+(1−θ)/r.

The inequality goes back to S. V. Kislyakov, see p. 282 of the second paper. We take p = 2, r = 4, θ = 1/3 and for f the convolutions of μ with Fejér kernels, and get ‖g‖\_2³ ≤ CM‖g‖\_4². For B ∈ 𝒟×𝒟 let g_B be the part of g with frequencies in B, s_B = Σ_{k∈B}|q(k)| and s = max_Bs_B. By the Littlewood–Paley inequality in L⁴(𝕋²)

‖g‖\_4⁴ ≤ C∫(Σ_B|g_B|²)² ≤ CΣ_{B,B'}‖g_B‖\_∞²‖g_{B'}‖\_2² ≤ CsΣ_k|q(k)|‖g‖\_2² ≤ Csn^{1/2}‖g‖\_2³.

Hence ‖g‖\_2³ ≤ CM²sn^{1/2}. Since ‖g‖\_2² = Σq(k)² ≥ τ²n, there is B with s_B ≥ cτ³M^{−2}n, and then Σ_{k∈B}q(k)² ≥ s_B²/n ≥ c²τ⁶M^{−4}n. This is the localization that is needed in Section 5. For the projection in d ≥ 3 variables an inequality of the form (∗) is an open problem of Bourgain (Trans. Amer. Math. Soc. 286 (1984), Section 6, Problem 2(a); Astérisque 131 (1985), p. 283); it is Problem P046 of this collection. Lemmas 8–10 replace it by a weaker combinatorial statement, which holds for every number of variables.

## 5. Proof of Theorem 1

The converse part is Lemma 6. Let E and Q be as in the first part of the theorem, and let Λ, q, μ be as in Lemma 7. In this section "constant" means a positive number that depends only on M, τ and m_1,…,m_d.

**Step 1: localization.** Split {1,…,D} into the blocks belonging to z^{(1)},…,z^{(d)}. For a ∈ ℤ^D let ρ(a) ∈ ℤ^d be the vector whose i-th entry is the sum of the a_j with j in the i-th block. For a ∈ ℕ^D the monomial z^a belongs to H_{ρ(a)}, so #{a ∈ ℕ^D : ρ(a) = k} = w(k). Let φ(a) = q(ρ(a)) for a ∈ ℕ^D. Its support S is finite and |S| ≤ Σ_{k∈Λ}w(k) = n. The image of μ under the homomorphism 𝕋^d → 𝕋^D that repeats t_i in the i-th block has the transform a → μ̂(ρ(a)). So ‖φ‖\_\* ≤ M. Moreover Σ_aφ(a) = Σ_kq(k)w(k) ≥ τn and φ ≤ M, hence #{a : φ(a) ≥ τ/2} ≥ τn/(2M). Proposition 12 (with Γ_+ = ℕ^D, α = τ/2, ϑ_0 = τ/(2M)) yields a constant ε and I_1,…,I_D ∈ 𝒟 such that at least εn elements a ∈ ℕ^D satisfy φ(a) ≥ τ/2 and a_j ∈ I_j for all j. Let b_j = 0 if I_j = {0} and b_j = 2^p if I_j = [2^p,2^{p+1}). For these a we have b_j ≤ a_j ≤ 2b_j. There is at least one such a, because εn > 0. For p < 0 the interval [2^p,2^{p+1}) contains no integer. So p ≥ 0 and b_j is an integer. Let A_i be the sum of the b_j with j in the i-th block. Then A_i ≤ ρ(a)\_i ≤ 2A_i. Consequently, for

Λ' = {k ∈ Λ : q(k) ≥ τ/2, A_i ≤ k_i ≤ 2A_i for i = 1,…,d}

we have

(5.1) Σ_{k∈Λ'}w(k) ≥ εn.

**Step 2: a kernel on Σ.** For integers A ≥ 0, m ≥ 1 let

h_{A,m}(ω) = (A+1)^{−m}(1+ω+…+ω^{2A})^{2m} = Σ_{k≥0}ψ_{A,m}(k)·C(k+m−1,m−1)·ω^k;

this defines ψ_{A,m}(k) ≥ 0. There are c_m > 0 and C_m < ∞, depending only on m, with

(5.2) ψ_{A,m}(k) ≥ c_m for A ≤ k ≤ 2A, and 0 ≤ ψ_{A,m}(k) ≤ C_m for all k,

(5.3) ∫\_{S_m}|h_{A,m}(⟨z,ζ⟩)|dσ_m(ζ) ≤ C_m for all z ∈ S_m.

*Proof of (5.2).* The coefficient of ω^k in (1+…+ω^{2A})^{2m} is at most C(k+2m−1,2m−1), with equality for k ≤ 2A, and it is 0 for k > 4Am. Further

C(k+2m−1,2m−1)/C(k+m−1,m−1) = ((m−1)!/(2m−1)!)·Π_{j=m}^{2m−1}(k+j).

This is at least ((m−1)!/(2m−1)!)(A+1)^m for k ≥ A, and at most (4Am+2m)^m ≤ (4m)^m(A+1)^m for k ≤ 4Am.

*Proof of (5.3).* Write (1+ω+…+ω^{2A})^m = Σ_{k≤2Am}d_kω^k. Then 0 ≤ d_k ≤ N_k := C(k+m−1,m−1). By Lemma 7(a) for one ball, the function ζ → N_k⟨z,ζ⟩^k has square norm K_k(z,z) = N_k in L²(σ_m) for z ∈ S_m, so ∫|⟨z,ζ⟩|^{2k}dσ_m(ζ) = 1/N_k. The functions ζ → ⟨z,ζ⟩^k with different k are orthogonal. Since |h_{A,m}(ω)| = (A+1)^{−m}|Σ_kd_kω^k|², the integral in (5.3) equals

(A+1)^{−m}Σ_{k≤2Am}d_k²/N_k ≤ (A+1)^{−m}Σ_{k≤2Am}N_k = (A+1)^{−m}C(2Am+m,m) ≤ (A+1)^{−m}(2Am+m)^m ≤ (2m)^m. ∎

Now put ψ(k) = Π_iψ_{A_i,m_i}(k_i) and

ℋ(z,ζ) = Π_{i=1}^d h_{A_i,m_i}(⟨z^{(i)},ζ^{(i)}⟩) = Σ_{k∈ℕ^d}ψ(k)K_k(z,ζ) (z, ζ ∈ Σ),

a finite sum, and define

T(z,ζ) = ∫\_{𝕋^d}ℋ(e^{−it}z,ζ)dμ(t).

Since K_k(e^{−it}z,ζ) = e^{−ik·t}K_k(z,ζ), (3.1) gives

(5.4) T(z,ζ) = Σ_{k∈Λ}q(k)ψ(k)K_k(z,ζ).

**Step 3: Lemma 5 applies.** We check its hypotheses for Σ, σ, E (restricted to Σ) and T.

(i) By (5.4), T(·,ζ) ∈ ⊕\_{k∈Λ}H_k = E. The numbers q(k)ψ(k) are real, so T(ζ,z) is the complex conjugate of T(z,ζ).

(ii) By (5.3), ∫\_Σ|T(z,ζ)|dσ(ζ) ≤ ∫d|μ|(t)∫\_Σ|ℋ(e^{−it}z,ζ)|dσ(ζ) ≤ MΠ_iC_{m_i}.

(iii) As |K_k(z,ζ)| ≤ w(k), (5.4) and (5.2) give |T(z,ζ)| ≤ MΠ_iC_{m_i}Σ_{k∈Λ}w(k) = MΠ_iC_{m_i}·n.

(iv) The functions K_k(z,·) with different k are orthogonal in L²(σ), and ∫|K_k(z,ζ)|²dσ(ζ) = K_k(z,z) = w(k) for z ∈ Σ. By (5.4), (5.2) and (5.1)

∫\_Σ|T(z,ζ)|²dσ(ζ) = Σ_{k∈Λ}q(k)²ψ(k)²w(k) ≥ (τ/2)²Π_ic_{m_i}²Σ_{k∈Λ'}w(k) ≥ (τ/2)²Π_ic_{m_i}²·εn.

So Lemma 5 applies with constants B and η. It gives F ⊂ E with dim F ≥ δn and d(F,ℓ_∞^{dim F}) ≤ λ, where δ and λ are constants. ∎

## 6. Proof of Theorem 3

E is a finite-dimensional translation invariant subspace of C(G). So it is the direct sum of its weight spaces for the action of the compact abelian group G by translations. A function f with f(xy) = χ_γ(x)f(y) for all x, y is a multiple of χ_γ. So E = span{χ_γ : γ ∈ Λ} with Λ ⊂ Γ_+, |Λ| = n. For a trigonometric polynomial f with frequencies in Γ_+ let Q_0f(x) = ∫\_G(Qf_y)(xy^{−1})dy, where f_y(x) = f(xy). Then Q_0f = Σ_{γ∈Λ}q_0(γ)f̂(γ)χ_γ with Σ_Λq_0(γ) = tr(Q|\_E), and |Σ_Λq_0(γ)f̂(γ)| = |Q_0f(1)| ≤ M‖f‖\_∞. As in the proof of Lemma 7(b) (theorems of Hahn–Banach and Riesz, real part of the multiplier) there are q: Γ_+ → [−M,M], q = 0 outside Λ, Σ_{γ∈Λ}q(γ) ≥ τn, and a measure μ on G with ‖μ‖ ≤ M and μ̂ = q on Γ_+. As before, #{γ : q(γ) ≥ τ/2} ≥ τn/(2M). Let I_1,…,I_D and ε be given by Proposition 12 for φ = q, α = τ/2, ϑ_0 = τ/(2M). Let

K = Σ_{γ∈Λ}q(γ)Π_{i=1}^Dh_{I_i}(ℓ_i(γ))χ_γ.

For *all* γ ∈ Γ we have K̂(γ) = μ̂(γ)Π_ih_{I_i}(ℓ_i(γ)). For γ ∈ Γ_+ this is clear, and for γ ∉ Γ_+ some ℓ_i(γ) is negative, so both sides are 0. By Lemma 11, ‖K‖\_{L¹(G)} ≤ 3^DM. Moreover K ∈ E, ‖K‖\_∞ ≤ Mn, and ‖K‖\_2² = Σ|K̂(γ)|² ≥ (τ/2)²εn. The coefficients of K are real, so |K(x^{-1})| = |K(x)|. Hence the function T(x,y) = K(xy^{-1}) on G×G, with the Haar measure, satisfies the hypotheses of Lemma 5 with constants depending only on M, τ, D. ∎

## 7. Proof of Proposition 4

(a) The map f → Σ_j(∂f/∂z_j)(0)z_j is (2π)^{-1}∫\_0^{2π}f(e^{it}z)e^{−it}dt, so it is a projection of norm 1 onto the span of the coordinate functions, in A(𝔻^d) and in A(B_m). In A(𝔻^d) we have ‖Σc_jz_j‖ = Σ|c_j|, in A(B_m) we have ‖Σc_jz_j‖ = (Σ|c_j|²)^{1/2}. Let x_1,…,x_k ∈ ℓ_1^d satisfy max|c_j| ≤ ‖Σc_jx_j‖ ≤ λmax|c_j| for all scalars. Let Av denote the average over all signs. For real u_j we have Av|Σ±u_j| ≥ 2^{-1/2}(Σu_j²)^{1/2} (Khintchine's inequality with Szarek's constant). For complex a_j = u_j+iv_j it follows that Av|Σ±a_j| ≥ ((Av|Σ±u_j|)²+(Av|Σ±v_j|)²)^{1/2} ≥ 2^{-1/2}(Σ|a_j|²)^{1/2}. We apply this to each coordinate of ℓ_1^d and use Minkowski's inequality: Av‖Σ±x_j‖ ≥ 2^{-1/2}Σ_i(Σ_j|x_j(i)|²)^{1/2} ≥ 2^{-1/2}(Σ_j‖x_j‖²)^{1/2} ≥ (k/2)^{1/2}. So k ≤ 2λ². (Without Szarek's theorem: Av|X|⁴ ≤ 3(Av|X|²)² for X = Σ±a_j, by Minkowski's inequality in L² applied to (Re X)²+(Im X)², and Hölder's inequality Av|X|² ≤ (Av|X|)^{2/3}(Av|X|⁴)^{1/3} give the constant 3^{-1/2} in place of 2^{-1/2}. Then k ≤ 3λ², and in (c) k ≤ 27λ(3)². This is enough for everything in this paper.) In a Hilbert space the average of ‖Σ±x_j‖² is Σ‖x_j‖² ≥ k, so k ≤ λ².

(b) E_N is invariant, and f → (2π)^{-1}∫f(e^{it}z)e^{−iNt}dt is a projection of norm 1 onto E_N. The map f → f(1,e^{is}) is an isometry of E_N onto P_N = span{e^{ijs} : 0 ≤ j ≤ N} ⊂ C(𝕋). Let u: P_N → ℓ_∞^{N+1} be an isomorphism with ‖u‖‖u^{-1}‖ = λ. As in Lemma 6 there is a projection of C(𝕋) onto P_N of norm ≤ λ. Averaging it over translations we get the operator f → Σ_{j=0}^Nf̂(j)e^{ijs}, whose norm is ‖Σ_{j=0}^Ne^{ijs}‖\_{L¹} ≥ c log(N+1). So λ ≥ c log(N+1). That d(P_N, ℓ_∞^{N+1}) has the order log N is recorded in [B1, p. 30, Remark (2)].

(c) Let X = A(𝔻^d) and suppose that X\* does not have finite cotype. By the Maurey–Pisier theorem (for complex scalars), for every N there are y_1,…,y_N ∈ X\* with

(7.1) ½max|c_j| ≤ ‖Σc_jy_j‖ ≤ max|c_j| for all scalars c_j.

This is the usual complex form of the theorem. If one starts from the real form, a selection as in Lemma 5 gives the complex form with a worse constant, so the implication does not depend on this. The coordinate functionals on span{y_j} have norm ≤ 2. They extend to elements v_1,…,v_N of X\*\* with ‖v_i‖ ≤ 2 and v_i(y_j) = δ_{ij}. By Helly's theorem there are x_1,…,x_N ∈ X with ‖x_i‖ ≤ 3 and y_j(x_i) = δ_{ij}. Let W: ℓ_1^N → X, We_i = x_i, and R: X → ℓ_1^N, Rx = (y_j(x))\_j. Then ‖W‖ ≤ 3, RW = id, and ‖R‖ ≤ 1 because ‖Rx‖\_1 = sup{|Σc_jy_j(x)| : max|c_j| ≤ 1}. So E = W(ℓ_1^N) is an N-dimensional 3-complemented subspace of X with d(E,ℓ_1^N) ≤ 3. If the conclusion of Corollary 2 were true for E, then ℓ_1^N would contain a k-dimensional subspace with distance ≤ 3λ(3) from ℓ_∞^k, where k ≥ δ(3)N. By (a), k ≤ 18λ(3)². This is impossible for large N. ∎

## 8. What this does and does not settle

* Bourgain wrote in [B2, p. 947]: "Nothing is known about the local structure of algebras of bounded analytic functions in more variables." This is a programme and not a single question. Theorem 1 is one result in this programme. It gives the analogue of [B1, Theorem 5.1] for invariant subspaces, and it characterizes, with uniform constants, the invariant subspaces that contain ℓ_∞^k with k proportional to the dimension. For one factor (disc or ball) and for the bidisc the analogue also follows from known theorems (see Section 1 and the remark after Proposition 12). For three or more factors (polydiscs of dimension at least 3, products of at least three balls) it seems to be new. Two remarks in [B1] are closer to this result than the sentence above. Page 4: "At this time, we don't know of extensions to other natural spaces, such as the polydisc- and ball-algebra's or spaces defined by singular integrals." Page 45, Remark (4): "Natural candidates are the polydisc-algebra's, the ball-algebra's and the spaces of continuously differentiable functions, on the Banach-space structure of which not much seems to be known."
* It says nothing about complemented subspaces that are not invariant. By Proposition 4(c), the general statement for A(𝔻^d) would imply finite cotype of A(𝔻^d)\*.
* For the ball only invariance under the full unitary group is treated. Subspaces of A(B_m), m ≥ 2, that are only spanned by monomials are not covered.
* The constants δ and λ come from the Erdős–Szekeres theorem and a pigeonhole argument. They are very bad, and no attempt was made to improve them. The theorem says nothing if n ≤ 1/δ, and the δ obtained here is extremely small. The audit reports contain second derivations: of Proposition 12 for all D (first report, 4.1) and for D = 1 with explicit constants (first report, 4.2, for Γ = ℤ; second report, 4.1), of Lemma 5 (first report, 4.4; second report, 4.2), and of Theorem 3 for D = 1 and M-complemented E with explicit constants (second report, 4.3).
* For one factor (d = 1) the hypothesis of Corollary 2 is very restrictive: by the method of McGehee, Pigno and Smith [MPS], E is a sum of spaces H_k whose number is bounded in terms of M (Section 1). The audit reports contain complete proofs with explicit bounds: at most 2·4^{16M} spaces H_k (second report, Section 4.3), and a complete short proof of Corollary 2 for one factor with the bound e^{28M} and with Lemma 5 in place of [B3] (first report, Sections 4.2 and 4.3). Condition (1.1) is satisfied by many more spaces, also for d = 1. For the disc this case follows from Bourgain's proof of [B1, Theorem 5.1] (F8 in the second report).
* For d ≥ 2 the hypothesis of Corollary 2 is satisfied by many spaces. If Γ is a subgroup of ℤ^d with Γ∩ℕ^d = {0} and x ∈ ℕ^d, then (x+Γ)∩ℕ^d is finite (by Dickson's lemma an infinite subset of ℕ^d contains two points y ≠ y' with y ≤ y' in every coordinate, and then 0 ≠ y'−y ∈ Γ∩ℕ^d), and the monomials with these exponents span an invariant subspace of A(𝔻^d) that is 1-complemented (convolve with a measure of norm 1 whose transform is the indicator function of x+Γ). For d ≥ 2 the dimensions are unbounded when x and Γ vary. For the ball: H_k is invariant and 1-complemented in A(B_m), and a sum of r spaces H_k is r-complemented; for m ≥ 2 the dimension C(k+m−1,m−1) of H_k is unbounded. For (1.1): the polynomials of degree ≤ N in A(B_m), m ≥ 1, satisfy it with M = 1 and τ = 1/(m+1). (Let Q multiply the homogeneous part of degree k by the Fejér multiplier max(0,1−k/(N+1)). Its trace on this space is C(N+m+1,m+1)/(N+1) ≥ n/(m+1).)

## 9. What is due to others

* [B1] J. Bourgain, *New Banach space properties of the disc algebra and H^∞*, Acta Math. 152 (1984), 1–48. Theorem 5.1 (p. 40) is the one-variable theorem for all M-complemented subspaces. It extends Theorem 1 of [B3], as Bourgain says himself (p. 41). The separation theorem for L¹/H_0^1 (Theorem 0.4 of [B1]), for which I know no analogue in several variables, is not needed here because of the invariance.
* [B2] J. Bourgain, ICM address, Proc. Int. Congr. Math. Warszawa 1983, p. 947: the problem.
* [B3] J. Bourgain, *A remark on finite-dimensional P_λ-spaces*, Studia Math. 72 (1982), 285–289. A Banach space is a P_λ-space if it is λ-complemented in every Banach space that contains it. Theorem 1 (p. 285): every finite-dimensional P_λ-space E contains a subspace F with dim F ≥ c(λ) dim E and d(F,ℓ_∞^{dim F}) ≤ 1/c(λ). An M-complemented finite-dimensional subspace of a space C(K) is a P_M-space. So this contains Theorem 3 for D = 0 and M-complemented E, without invariance. The proof of Lemma 5 above (disjoint pieces of the kernels, then a random choice) follows the proof in that paper (Proposition 4 and Lemma 5 there, pp. 287–289); see also Lemma 5.2 of [B1] (pp. 40–41), which is quoted there from *New classes of L^p-spaces*, Lecture Notes in Math. 889, p. 116.
* [MPS] O. C. McGehee, L. Pigno, B. Smith, *Hardy's inequality and the L¹ norm of exponential sums*, Ann. of Math. (2) 113 (1981), 613–618. Their inequality gives the bounds for one factor in Sections 1 and 8. The audit reports contain complete proofs of the bounds in Section 8.
* [RW] J. Ryll, P. Wojtaszczyk, *On homogeneous polynomials on a complex ball*, Trans. Amer. Math. Soc. 276 (1983), 107–116. H_k is 2^{m−1}-complemented in C(S_m) for every k; see arXiv:2208.06467v1, Corollary 3.4.1.
* The averaging of projections over a compact group, which is used in the proofs of Lemma 7(b) and Theorem 3, is due to W. Rudin, *Projections on invariant subspaces*, Proc. Amer. Math. Soc. 13 (1962), 429–432. For the circle it goes back to Faber; see arXiv:2208.06467v1, Theorem 2.2.1 and the text after it.
* The recursion in the proof of Lemma 8 is the Rudin–Shapiro recursion. Its version with alternating sums was first used for theorems of Paley type by J. Clunie, *On the derivative of a bounded function*, Proc. London Math. Soc. (3) 14A (1965), 58–68, and independently by J. J. F. Fournier, *Fourier coefficients after gaps*, J. Math. Anal. Appl. 42 (1973), 255–270, and *An interpolation problem for coefficients of H^∞ functions*, Proc. Amer. Math. Soc. 42 (1974), 402–408; see Fournier, *On a theorem of Paley and the Littlewood conjecture*, Ark. Mat. 17 (1979), 199–216, p. 215 (these four papers are quoted from a literature check by another AI agent; not read by the author), and arXiv:1407.3019, p. 11. Lemma 8 is essentially contained in J. J. F. Fournier, *Extensions of a Fourier multiplier theorem of Paley, II*, Studia Math. 64 (1979), 33–63 (proof of Theorem 1, and Corollary 2, p. 37): for a sequence that increases in a partial order the alternating sums stay in every order-convex set (quoted from a literature check by another AI agent; not read by the author). Fournier's conclusions concern Paley multipliers. The use of the recursion here is the opposite one: for an arbitrary finite set 𝒯 the theorem of Erdős and Szekeres gives sequences that are monotone for all ℓ_i, the bounded norm forces relations t_1−t_2+…+t_s ∈ S, and these are counted (Lemma 9). The recursion also occurs, with lacunary frequencies, in M. Wojciechowski, *Translation invariant projections in Sobolev spaces on tori in the L¹ and uniform norms*, Studia Math. 100 (1991), 149–167, proof of Theorem 2, formulas (31)–(32), p. 163.
* Lemma 9 is related to the notion of arithmetic connectedness in the quantitative idempotent theorem: [GS] B. Green and T. Sanders, *A quantitative version of the idempotent theorem in harmonic analysis*, Ann. of Math. (2) 168 (2008), 1025–1054, arXiv:math/0611286v2, Definition 6.4 and Proposition 6.5; [San] T. Sanders, *Bounds in Cohen's idempotent theorem*, J. Fourier Anal. Appl. 26 (2020), article 25, arXiv:1610.07092v5, Section 9, who uses an idea of J.-F. Méla, *Mesures ε-idempotentes de norme bornée*, Studia Math. 72 (1982), 131–149, Lemme 1. In those papers the transform is known on the whole group. Here it is known only on Γ_+, and the monotonicity in Lemma 8 keeps all frequencies in Γ_+.
* The device of Lemma 11 (a measure of norm ≤ 3 whose transform is 1 on a block of one coordinate and 0 where this coordinate is negative) is in J. J. F. Fournier, *Extensions of a Fourier multiplier theorem of Paley*, Pacific J. Math. 30 (1969), 415–431, proof of Theorem 5, p. 423.
* For translation invariant subspaces C_Λ(G) of C(G) without any hypothesis on projections weaker results are known: J. Bourgain and V. Milman (*Dichotomie du cotype pour les espaces invariants*, C. R. Acad. Sci. Paris 300 (1985), 263–266) proved that C_Λ(G) contains ℓ_∞^k uniformly for all k unless Λ is a Sidon set; see also J. Bourgain, *A remark on entropy of Abelian groups and the invariant uniform approximation property*, Studia Math. 86 (1987), 79–84, final Remark (both quoted from a literature check by another AI agent; not read by the author). These results do not give proportional dimension.
* The invariant projections on A(𝔻^d) are known qualitatively: they are the multipliers by the indicator functions of A∩ℕ^d with A in the coset ring of ℤ^d. See M. Wojciechowski, *Characterizing translation invariant projections on Sobolev spaces on tori by the coset ring and Paley projections*, Studia Math. 104 (1993), 181–193, Theorem 7. He calls the result known and refers to I. Kessler, *Semi-idempotent measures on abelian groups*, Bull. Amer. Math. Soc. 73 (1967), 258–260. Kessler's Theorem 2 is this statement, for all integer-valued functions on ℕ^d; it is announced there. His Theorem 1 is the same statement for the positive elements of a totally ordered dual group. For other convex sets see E. Svensson, *On Fourier-Stieltjes transforms integer-valued on a given subset*, Math. Scand. 44 (1979), 103–134 (the papers of Kessler and Svensson are quoted from a literature check by another AI agent; not read by the author). Every finite set is in the coset ring, so this theorem gives no information about finite-dimensional subspaces. Quantitative versions are known for groups, that is, for measures whose transform is an indicator function on the whole dual group: [GS, Theorem 1.2] (at most exp exp(C‖μ‖⁴) cosets), with a better bound [San, Theorem 12.3], and G. Carenini, *Blocky matrices and group idempotents*, arXiv:2609.27951v1, Corollary 1.7 (at most 2^{O(‖μ‖⁴)} cosets). For ℕ, that is d = 1, there are the bounds in Section 8. For ℕ^d with d ≥ 2 I did not find a quantitative version in the literature, and the second auditor found none either. Such a version would describe all spaces in Corollary 2 for the polydisc. (Added on 30 December 2026: such a version is now proved in the second text on this problem, [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md), Theorem A; Theorem B there describes the spaces.) I did not find Theorem 1 in the literature; the cases in which it follows from known theorems are named in Section 1. The paper L. Pigno, B. Smith, *Semi-idempotent and semi-strongly continuous measures*, J. Funct. Anal. 44 (1981), 138–162, which by its title is close to this question, was not accessible and was not read.
* For the single spaces H_k on a ball more is known. By P. Wojtaszczyk, *On values of homogeneous polynomials in discrete sets of points*, Studia Math. 84 (1986), 97–104, Theorem 2 and the remark on p. 102, the restriction to a suitable set of points, whose number is proportional to dim H_k, is an isomorphism onto its image in ℓ_∞, uniformly in k. For B_2 Bourgain proved that H_k is isomorphic to ℓ_∞^{k+1} uniformly in k (*Homogeneous polynomials on the ball and polynomial bases*, Israel J. Math. 68 (1989), 327–347; the theorem is quoted here from arXiv:2208.06467v1, p. 33). With the bounds in Section 8 it follows that an n-dimensional invariant M-complemented subspace of A(B_2) is isomorphic to ℓ_∞^n with a constant that depends only on M. For m ≥ 3 the uniform isomorphism of H_k is a claim of L. Eriksson (2026, not refereed), see Problem P077 of this collection.
* Classical facts used: the theorems of Hahn–Banach, Riesz and Helly, the Erdős–Szekeres theorem, Khintchine's inequality, the Lebesgue constants, the Maurey–Pisier theorem (only in Proposition 4(c)).
