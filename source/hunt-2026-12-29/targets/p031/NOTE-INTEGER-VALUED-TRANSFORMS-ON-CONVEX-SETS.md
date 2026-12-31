*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). The text continues the first note on P031 and describes the complemented subspaces that are invariant under a group. About complemented subspaces that are not invariant it says nothing, except a simple remark in Section 12.6. Other AI agents read earlier versions and compared them with the literature; their findings are carried out, and their reports are not published. Then four AI agents, who had no part in writing the text, audited it in a hostile way, each of them a part: Sections 2 to 6 (`AUDIT-INTEGER-VALUED-TRANSFORMS-1.md`), Sections 7 and 8 (`AUDIT-INTEGER-VALUED-TRANSFORMS-2.md`), Sections 9, 10 and 12 (`AUDIT-INTEGER-VALUED-TRANSFORMS-3.md`), and Sections 1, 11, 13 and 14, the literature, and the logical structure of the whole text (`AUDIT-INTEGER-VALUED-TRANSFORMS-4.md`). The verdicts are VALID for the first three parts and VALID WITH MINOR FIXES for the fourth. No auditor found an error in a proof. Their findings are carried out in this version, except remarks that need no change. The most important one is a missing credit: the moment argument in the proof of Lemma 8 was known (J.-F. Méla; B. Host, J.-F. Méla and F. Parreau; see Section 14). The other changes after the audits are small: a missing reason in Section 7.1, which the author and the second auditor found; single sentences and half sentences in Sections 1, 2.2, 2.4, 7.1, 7.2 and 13; an explanation of the star at some references; a bracket on finitely many half-spaces in Section 1, by the author; a page number and further references in Sections 12.7 and 14; and lines that point to the reports. The AI agent that prepared the publication divided the text into three files. The reports also contain second derivations of single steps: Section 5 of the first, Section 6 of the second, Section 4 of the third and Section 3.2 of the fourth report. There is no independent second proof. The text is not refereed, and no human has checked it. sha256 of the audited version: 546496605a963aa353267f25ed9ce9ecefb2d4aac6612dcfd7cb4f4014c3e6a3.*

# Integer-valued Fourier–Stieltjes transforms on convex sets, and the invariant complemented subspaces of polydisc algebras

This is the second text on Problem P031 (J. Bourgain, *New Banach space properties of certain spaces of analytic functions*, Proc. Int. Congr. Math. Warszawa 1983, p. 947). The problem is a programme and not a single question, see Section 13.

**Contents.** This text is divided into three files.

| Section | File |
|---|---|
| **Part 1. The results, and the proof of Theorem A** | |
| 1. Results | this file |
| 2. Preliminaries | this file |
| 3. Local groups and an internal form of Cohen's theorem | this file |
| 4. Full points | this file |
| 5. Densities | this file |
| 6. The part of maximal dimension | this file |
| 7. The part of lower dimension | this file |
| 8. End of the proof of Theorem A | this file |
| **Part 2. The invariant complemented subspaces, the bidisc, and the limits of Theorem A** | |
| 9. Proof of Theorem B | [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-2.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-2.md) |
| 10. Proof of Theorem C | [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-2.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-2.md) |
| 11. Proof of Theorem E | [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-2.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-2.md) |
| **Part 3. Remarks, what remains open, and what is due to others** | |
| 12. Remarks | [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-3.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-3.md) |
| 13. What this does and does not settle | [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-3.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-3.md) |
| 14. What is due to others | [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-3.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-3.md) |

**What is new.** This text continues the first note on this problem, [`NOTE-INVARIANT-COMPLEMENTED-SUBSPACES.md`](NOTE-INVARIANT-COMPLEMENTED-SUBSPACES.md) of 30 December 2026, which is quoted as [V1].

*Against [V1].* [V1] shows that every n-dimensional rotation invariant M-complemented subspace E of A(𝔻^d) contains a uniformly isomorphic copy of ℓ_∞^k with k ≥ δ(M,d)n. It does not describe E. Its Section 9 says that a quantitative theorem on integer-valued multipliers on ℕ^d would describe E, and that no such theorem was found in the literature. The present text proves such a theorem in a more general form and draws the consequences:

* Let π be a homomorphism of an abelian group into ℝ^d, let Ω ⊂ ℝ^d be an intersection of D half-spaces, and let P be the set of all points a of the group with π(a) ∈ Ω. If a Fourier–Stieltjes transform of norm ≤ M on the group is integer-valued on P, then it is on P a signed sum of at most L(M,D) indicator functions of cosets. The set P = ℕ^d in ℤ^d is the case D = d. The same is true, with a bound L'(M), for every convex set Ω in the plane and for every convex cone Ω in ℝ³ (Theorem A).
* All invariant M-complemented subspaces of A(Ω), also those of infinite dimension, and all finite-dimensional ones of H^∞(Ω), are described for products Ω of balls (Theorem B).
* For the bidisc the finite-dimensional ones are classified up to isomorphism: for every n there is, up to a constant λ(M), exactly one such space of dimension n, the space t_n of the polynomials of degree < n in one variable (Theorem C). It contains copies of ℓ_∞^k with k ≥ ϑn for every ϑ < 1, instead of k ≥ δ(M)n, and its distance to ℓ_∞^n has the exact order log n (Corollary D; [V1] has the lower bound for one sequence of examples).
* Theorem A and the results of [V1] are sharp in the following sense. For an explicit convex set in ℝ³ and for an explicit convex cone in ℝ⁴ the statement is false, for every M > 1. So for general convex sets it is true exactly in the dimensions ≤ 2, and for general convex cones exactly in the dimensions ≤ 3. For every M > 1 the number L(M,D) tends to infinity with D. There is an explicit algebra of functions in A(𝔻⁴), given by all lattice points of a convex cone, for which the analogue of the main result of [V1] is false (Theorem E).

*Against known results.* Without a bound for the number of cosets Theorem A is known for ℕ^d (I. Kessler 1967), for one open half-space (from Kessler's theorem) and for bounded open convex sets and their products with ℝ^l (E. Svensson 1979). In this form it says nothing about finite sets and nothing about finite-dimensional spaces. With a bound it was known for whole groups (B. Green and T. Sanders 2008, T. Sanders 2020, G. Carenini 2026) and, for functions with finite support, for the set of the positive elements of a totally ordered group (the inequality of P. J. Cohen and H. Davenport in the form of Kessler 1967). There are similar theorems for matrices (C. Beke and others 2026, G. Carenini 2026). I know no earlier theorem with a bound for ℕ^d, d ≥ 2, and no earlier theorem, with or without a bound, for all convex sets in the plane or all convex cones in ℝ³; a literature check by another AI agent found none. Svensson left open in 1979 whether his theorem is true for all open convex subsets of ℝ^n. For n = 1 this was known. Theorem A shows that it is true for n = 2, and Theorem E shows that it is false for n ≥ 3 (Section 11.3). For ℕ, that is for multipliers in one variable, Theorem A follows from known theorems, with an explicit bound (Section 12.4). For the ball B_2 instead of a polydisc known theorems give that E is λ(M)-isomorphic to ℓ_∞^n (Section 12.5; this is already in [V1]). For projections of norm 1 on the polydisc Theorem B is known (O. F. Brevig, J. Ortega-Cerdà and K. Seip 2021), and for the polydisc and without the bound for s part (a) of Theorem B is also known: it follows from Kessler's theorem, and M. Wojciechowski (1993) proves it, calls it known and refers to Kessler. No classification like Theorem C was found. Section 14 says what is due to others.

*Not settled:* everything about complemented subspaces that are not invariant (except the simple remark in Section 12.6), and the question whether the dual space A(𝔻²)\* has finite cotype (Section 13).

**Notation.** ℕ = {0,1,2,…}. B_m is the open unit ball of ℂ^m, 𝔻 = B_1. For Ω = B_{m_1}×…×B_{m_d} let H^∞(Ω) be the space of all bounded holomorphic functions on Ω and A(Ω) the subspace of all functions which have a continuous extension to the closure of Ω, both with the supremum norm. Let 𝒰 = U(m_1)×…×U(m_d) be the group of the unitary maps of the blocks. For t ∈ 𝕋^d = (ℝ/2πℤ)^d and z ∈ Ω let e^{it}z be the point with the blocks e^{it_i}z^{(i)}. A space E of functions on Ω is *invariant* if f∘u ∈ E for f ∈ E, u ∈ 𝒰. In the case m_1 = … = m_d = 1 this is the polydisc 𝔻^d with the group of all rotations z → e^{it}z. There we also say *rotation invariant*, and we use this word for all spaces of functions on 𝔻^d. For d = 1 we have the ball with the unitary group. For k ∈ ℕ^d let H_k be the space of all polynomials on Ω that are homogeneous of degree k_i in the i-th block of variables for every i, and for f ∈ H^∞(Ω) let f_k ∈ H_k be the k-homogeneous part of f.

A closed subspace E of a Banach space X is *M-complemented* if there is a linear projection of X onto E of norm ≤ M. Two Banach spaces are *λ-isomorphic* if there is an isomorphism u between them with ‖u‖‖u^{−1}‖ ≤ λ, and d(·,·) is the Banach–Mazur distance. Finite direct sums carry the maximum norm. The norm of L¹(𝕋^k) is taken with respect to the normalized Lebesgue measure.

For an abelian group Δ let Δ̂ be the compact dual group of Δ with the discrete topology, and let B(Δ) be the algebra of all functions g(a) = ∫χ(a)dν(χ) on Δ, where ν is a complex regular Borel measure on Δ̂; ‖g‖\_{B(Δ)} = ‖ν‖. (ν is determined by g.) So B(ℤ^d) consists of the transforms μ̂(a) = ∫e^{−ia·t}dμ(t) of the complex Borel measures μ on 𝕋^d, with the norm ‖μ‖. A *coset* in Δ is a coset x+K of any subgroup K; the case K = {0} (one point) is allowed. 1_C is the indicator function of C. For a function φ: ℕ^d → ℂ let

‖φ‖\_\* = inf{‖μ‖ : μ a complex Borel measure on 𝕋^d with μ̂(a) = φ(a) for all a ∈ ℕ^d}  (inf ∅ = ∞).

This is the norm of the multiplier Σc_az^a → Σφ(a)c_az^a on A(𝔻^d). A star after a citation means that the paper was read by another AI agent.

## 1. Results

**Theorem A.** For all real M ≥ 1 and all integers D ≥ 1 there are integers L(M,D) and L'(M) with the following property. Let Δ be an abelian group, d ≥ 1, π: Δ → ℝ^d a homomorphism, Ω ⊂ ℝ^d a convex set and P = {a ∈ Δ : π(a) ∈ Ω}. Let g ∈ B(Δ), ‖g‖\_{B(Δ)} ≤ M, and g(a) ∈ ℤ for all a ∈ P.

(i) If Ω is an intersection of at most D half-spaces (open or closed), then there are s ≤ L(M,D), cosets C_1,…,C_s in Δ and signs ε_1,…,ε_s ∈ {1,−1} such that

(1.1) g(a) = Σ_{i=1}^sε_i1_{C_i}(a) for all a ∈ P.

(ii) If d = 2 and Ω is any convex set, or if d = 3 and Ω = v+𝒦 with v ∈ ℝ³ and a convex cone 𝒦 (that is, 𝒦+𝒦 ⊂ 𝒦 and t𝒦 ⊂ 𝒦 for all t > 0), then (1.1) is true with s ≤ L'(M).

The bounds do not depend on Δ, π, Ω and g, and in (i) also not on d. The cases s = 0 (the empty sum), P = ∅ and Ω = ℝ^d (no half-space) are allowed. Conversely, every function Σ_{i≤s}ε_i1_{C_i} is in B(Δ) and has norm ≤ s (see 2.2). For the rest of the text the most important case is Δ = ℤ^d, π(a) = a, Ω = [0,∞)^d:

(1.2) *If φ: ℕ^d → ℤ and ‖φ‖\_\* ≤ M, then φ = Σ_{i≤s}ε_i1_{C_i} on ℕ^d with s ≤ L(M,d), cosets C_i in ℤ^d and signs ε_i.*

[Take a measure μ with μ̂ = φ on ℕ^d and ‖μ‖ ≤ M+η, η > 0. By the theorem of Banach and Alaoglu there is also one with η = 0.]

For Ω = ℝ^d, that is P = Δ, Theorem A is a known theorem, the quantitative form of Cohen's idempotent theorem. B. Green and T. Sanders ([GS], Theorem 1.2) proved it for functions with the values 0 and 1, with at most exp exp(CM⁴) cosets, and T. Sanders ([San], Theorem 12.3) for all integer-valued functions, with at most exp(M^{4+o(1)}) cosets. G. Carenini ([Ca], Theorem 1.6) has the bound 2^{CM⁴}. For ℕ^d the qualitative statement is also known. I. Kessler announced it in 1967 ([K], Theorem 2): if φ: ℕ^d → ℤ and ‖φ‖\_\* < ∞, then there is a measure on 𝕋^d whose transform is integer-valued on ℤ^d and equal to φ on ℕ^d. Together with Cohen's theorem this gives (1.2) with some s. For d = 1 this is due to H. Helson; for functions with the values 0 and 1 see also M. Wojciechowski ([W], Theorem 7). There are similar qualitative theorems for the positive elements of a totally ordered group (Kessler), for open half-spaces of ℝ^n and for the open convex sets which are affine images of a product U×ℝ^l with a bounded set U (E. Svensson [Sv]), and for the inverse images of bounded open convex sets under homomorphisms (H. Yamaguchi [Ya]). For finitely many half-spaces with rational coefficients in ℤ^d the qualitative statement can be derived from Kessler's Theorem 2, and closely related is L. Pigno's Theorem 4 in [Pi]. [Let P be given by ℓ_i(x) ≥ c_i, i ≤ D, with homomorphisms ℓ_i: ℤ^d → ℤ and c_i ∈ ℤ. If the map x → (ℓ_i(x)−c_i)\_i is injective, one extends the function by 0 to ℤ^D and uses Kessler's Theorem 2 and (C). In general one uses induction on the rank of ⋂ker ℓ_i; a complete proof is in Section 5.2 of `AUDIT-INTEGER-VALUED-TRANSFORMS-4.md`.] These theorems say nothing about finite sets Λ ⊂ ℕ^d, because every integer-valued function with finite support is of the form (1.1). Theorem A bounds the number of cosets by a number that depends only on M and D, and so it describes also the finite sets Λ ⊂ ℕ^d with ‖1_Λ‖\_\* ≤ M. The proof gives no explicit value of L(M,D) and L'(M).

The two cases in (ii) belong together: Theorem A for a convex set Ω ⊂ ℝ^d follows from Theorem A for the convex cone 𝒦 = {(s,sx) : s > 0, x ∈ Ω} in ℝ^{d+1}. [Let Δ' = Δ×ℤ, π'(a,k) = (k,π(a)), g'(a,1) = g(a), and g'(a,k) = 0 for k ≠ 1. Then ‖g'‖\_{B(Δ')} ≤ ‖g‖\_{B(Δ)}, g' has integer values at all points (a,k) with π'(a,k) ∈ 𝒦, and π'(a,1) ∈ 𝒦 if and only if a ∈ P. For every coset C' in Δ' the set {a : (a,1) ∈ C'} is a coset in Δ or empty.] In the same way every counterexample for convex sets in ℝ³ gives one for convex cones in ℝ⁴.

Let now Ω = B_{m_1}×…×B_{m_d} and 𝒰, H_k as above. For a coset C = x+K in ℤ^d let ν_C be the measure of norm 1 on 𝕋^d with ν̂_C = 1_C, and let

P_Cf(z) = ∫f(e^{−it}z)dν_C(t), so that (P_Cf)\_k = 1_C(k)f_k for all k ∈ ℕ^d.

P_C is a projection of norm ≤ 1 in A(Ω) and in H^∞(Ω). It maps f to the sum of the homogeneous parts f_k with k ∈ C. (This series converges absolutely at every point of Ω, but in general not in the norm.) For the polydisc these projections and 0 are the only contractive projections of the form f → Σ_{k∈Λ}f_k; this is due to Brevig, Ortega-Cerdà and Seip ([BOS], Theorem 1.2 for p = ∞; it follows also from Section 11.2 with P = ℕ^d).

**Theorem B.** Let X = A(Ω), and let E ⊂ X be a closed invariant M-complemented subspace; or let X = H^∞(Ω), and let E ⊂ X be a finite-dimensional invariant M-complemented subspace. Then:

(a) There are s ≤ L(M,d), cosets C_1,…,C_s in ℤ^d and signs ε_i such that Σ_iε_iP_{C_i} is a projection of X onto E.

(b) If dim E < ∞, the cosets in (a) can be chosen such that all sets C_i∩ℕ^d are finite. Let E_i = P_{C_i}X, a finite-dimensional invariant subspace which is 1-complemented. Then the spaces E ⊕ ⊕\_{ε_i=−1}E_i and ⊕\_{ε_i=1}E_i are λ-isomorphic, where λ depends only on M and d.

So an invariant complemented subspace is, up to a bounded number of additions and subtractions, a sum of the obvious invariant 1-complemented subspaces P_CX. (If dim E = ∞, the isomorphism in (b) is also true for the cosets in (a), by Lemma 9.) For the bidisc and dim E < ∞ one can say exactly what the space E is, up to isomorphism. Let

t_n = span{1, z, …, z^{n−1}} ⊂ A(𝔻)  (n ≥ 1).

**Theorem C.** For every M ≥ 1 there is λ = λ(M) < ∞ such that every n-dimensional rotation invariant M-complemented subspace of A(𝔻²) or of H^∞(𝔻²) is λ-isomorphic to t_n (n = 1,2,3,…).

Conversely, for every n the homogeneous polynomials of degree n−1 on ℂ² form a rotation invariant 1-complemented subspace of A(𝔻²) which is isometric to t_n. So for the bidisc and for fixed M there is, for every dimension, exactly one space of this kind up to isomorphisms with a constant that depends only on M. (Added on 31 December 2026: for the subspaces of infinite dimension see the fourth text on this problem, [`NOTE-INVARIANT-SUBSPACES-OF-INFINITE-DIMENSION.md`](NOTE-INVARIANT-SUBSPACES-OF-INFINITE-DIMENSION.md), Corollary 1.)

**Corollary D.** Let E be an n-dimensional rotation invariant M-complemented subspace of A(𝔻²) or H^∞(𝔻²).  
(a) For every ϑ < 1 the space E has a λ-complemented subspace which is λ-isomorphic to ℓ_∞^k with k ≥ ϑn, where λ depends only on M and ϑ.  
(b) c log(n+1) ≤ d(E,ℓ_∞^n) ≤ c' log(n+1), where c > 0 and c' depend only on M.

For invariant subspaces of A(𝔻²), part (a) is stronger than Corollary 2 of [V1], where the dimension of the copy of ℓ_∞^k is only ≥ δ(M)n. Part (b) shows that E is not uniformly isomorphic to ℓ_∞^n. For d ≥ 3 Theorem C is false (Section 12.1).

The last theorem shows that (ii) is not true for all convex sets in ℝ³ and not for all convex cones in ℝ⁴, and that in (i) the bound must depend on D. Let

Ω_0 = {x ∈ ℝ³ : x_1 > 0, x_2 > x_1²−1, x_1(x_3+1) > x_2²}, 𝒦_0 = {y ∈ (0,∞)⁴ : y_1² ≤ y_0y_2, y_2² ≤ y_1y_3}

(the coordinates of the points of ℝ⁴ are y_0,…,y_3). Ω_0 is an open convex set and 𝒦_0 is a convex cone, because the functions x_2²/x_1 and y_1²/y_0, y_2²/y_1 are convex where the denominators are positive. The points of 𝒦_0 are the log-convex positive sequences of length 4.

**Theorem E.** Let M > 1.  
(a) There is an infinite set V ⊂ Ω_0∩ℤ³ with the following property. For every W ⊂ V there is a positive measure μ on 𝕋³ with ‖μ‖ ≤ M and μ̂ = 1_W on Ω_0∩ℤ³; but if 1_W is on Ω_0∩ℤ³ a signed sum of the indicator functions of s cosets in ℤ³, then s ≥ |W|/3. In particular, if W is infinite, then 1_W is on Ω_0∩ℤ³ not a finite signed sum of indicator functions of cosets. The same is true, with another infinite set V ⊂ 𝒦_0∩ℤ⁴, for the convex cone 𝒦_0 and ℤ⁴ instead of Ω_0 and ℤ³, if complex measures μ on 𝕋⁴ are allowed.  
(b) Every function L with the property in Theorem A(i) satisfies L(M,D) ≥ (D−2)/6 for all D ≥ 1. The same is true for every function L with the property (1.2).  
(c) Let A_S be the algebra of all f ∈ A(𝔻⁴) whose Taylor coefficients vanish outside S = {0}∪(𝒦_0∩ℤ⁴). It has an infinite-dimensional rotation invariant subspace which is M-complemented in A_S and M-isomorphic to ℓ_1.

For M = 1 examples as in (a) and (b) do not exist: if ‖g‖\_{B(Δ)} ≤ 1 and g is integer-valued on a subset P of Δ, which can be arbitrary, then g = 1_C−1_{C'} on P, where C and C' are cosets or empty (Section 11.2). In (c) S is a semigroup, since 𝒦_0 is a convex cone, and so A_S is a closed rotation invariant subalgebra of A(𝔻⁴). By the proof of (c) it has for every n a rotation invariant n-dimensional subspace which is M-complemented and M-isomorphic to ℓ_1^n. If F ⊂ ℓ_1^n is λ-isomorphic to ℓ_∞^k, then k ≤ 2λ² [V1, Proposition 4(a)]; for subspaces of a space that is only M-isomorphic to ℓ_1^n this gives k ≤ 2(Mλ)². Hence the statement of Corollary 2 of [V1] becomes false if one replaces A(𝔻^d) by A_S. Also, the dual space of A_S contains ℓ_∞ and does not have finite cotype. This shows that for every d ≥ 4 there is a convex cone in ℝ^d for whose algebra A_S the results of [V1] and Theorem B are false. For these results it is important that ℕ^d is given by finitely many half-spaces. For all convex cones in ℝ³ Theorem A and part (a) of Theorem B are still true (Section 12.7). (Uniform algebras with complemented subspaces isomorphic to ℓ_1 are known, see Section 14. The point is here that S contains all lattice points of the cone.)

Sections 2–8 contain the proof of Theorem A, Section 9 the proof of Theorem B, Section 10 the proofs of Theorem C and Corollary D, and Section 11 the proof of Theorem E. Section 12 contains remarks. Section 13 says what is settled and what is not, and Section 14 what is due to others. The proofs of the theorems use from [V1] only Lemma 7 with its proof (the reduction to multipliers). Proposition 4 of [V1] is used in the text after Theorem E and in Section 13.

## 2. Preliminaries

**2.1 Finite index.** The index [T:T'] of a subgroup T' of an abelian group T is a natural number or ∞. We shall often use the following lemma of B. H. Neumann.

(N) *An abelian group T is not a finite union of cosets of subgroups of infinite index in T.* [Since T is abelian, there is a finitely additive translation invariant probability measure 𝔪 on the set of all subsets of T. If T' has infinite index in T, then infinitely many translates of x+T' are pairwise disjoint, so 𝔪(x+T') = 0.]

**2.2 The algebra B(Δ).** Let Δ be an abelian group. In the definition of B(Δ) the measure ν is determined by g. We have ‖g‖\_∞ ≤ ‖g‖\_{B(Δ)}. For a coset x+T in Δ the function 1_{x+T} is the transform of the measure χ(−x)dm(χ), where m is the Haar probability measure of the annihilator T^⊥ ⊂ Δ̂; so its norm is 1. Translations are isometries of B(Δ), and the restriction to a subgroup Δ' ⊂ Δ is a map B(Δ) → B(Δ') of norm ≤ 1.

(C) *(Cohen's idempotent theorem.) If g ∈ B(Δ) has values in ℤ, then g = Σ_{j=1}^km_j1_{x_j+T_j} with k ∈ ℕ, m_j ∈ ℤ, x_j ∈ Δ and subgroups T_j of Δ.* Here Δ can be any abelian group, also an uncountable one; see [GS], Theorem 1.1, for the compact group Δ̂.

Usually this is stated for functions with values in {0,1}. The version above follows. Indeed, g is bounded, so it has finitely many values, and for each value m the function 1_{\{g=m\}} is a polynomial in g and hence belongs to B(Δ).

Two subgroups T, T' of Δ are *commensurable* if T∩T' has finite index in T and in T'. This is an equivalence relation; [T] denotes the class of T. We write [T] ≤ [T'] if T∩T' has finite index in T. This is a partial order on the set of classes.

**Lemma 1.** Let g = Σ_jm_j1_{x_j+T_j} (finite sum) be an integer-valued function as in (C). For a class 𝔥 let g_𝔥 = Σ_{j:T_j∈𝔥}m_j1_{x_j+T_j}.  
(a) The functions g_𝔥 depend only on g and not on the representation. We have ‖g‖\_{B(Δ)} = Σ_𝔥‖g_𝔥‖\_{B(Δ)}, and ‖g_𝔥‖\_{B(Δ)} ≥ 1 if g_𝔥 ≠ 0.  
(b) Let T be a subgroup of Δ such that for every x ∈ Δ the set {p ∈ T : g(x+p) ≠ 0} is contained in a finite union of cosets of subgroups of infinite index in T. Then g_{[T]} = 0.

*Proof.* (a) Let T, T' be subgroups of Δ which are not commensurable, and let m, m' be the Haar measures of T^⊥ and T'^⊥. Then m and m' are mutually singular. Indeed, T^⊥∩T'^⊥ = (T+T')^⊥, and the index of this group in T^⊥ is [T+T':T] = [T':T∩T'] if this is finite, and ∞ otherwise; similarly for T'^⊥. So one of the two indices is infinite, say the first one. Then m(T^⊥∩T'^⊥) = 0, so m is concentrated on T^⊥∖T'^⊥, and m' is concentrated on T'^⊥. Therefore the measures ν_𝔥 with the transforms g_𝔥 are, for different 𝔥, mutually singular, also if they come from different representations. This gives the uniqueness and the formula for the norm. Since g_𝔥 is integer-valued, ‖g_𝔥‖\_{B(Δ)} ≥ ‖g_𝔥‖\_∞ ≥ 1 if g_𝔥 ≠ 0.

(b) Let T_0 be the intersection of T with all T_j for which [T:T∩T_j] < ∞. So [T:T_0] < ∞. Let x ∈ Δ and let γ(x) be the sum of the m_j1_{x_j+T_j}(x) over all j with [T:T∩T_j] < ∞, that is, [T] ≤ [T_j]. For p ∈ T_0 these terms have the same value at x+p and at x. The other terms vanish at x+p for all p ∈ T_0 outside a finite union of cosets of subgroups of infinite index in T_0. By the hypothesis also g(x+p) = 0 for p ∈ T_0 outside such a union. So (N) gives γ(x) = 0. Hence the function γ = Σ_{𝔥≥[T]}g_𝔥 is 0, and by the uniqueness in (a) all g_𝔥 with 𝔥 ≥ [T] are 0. ∎

**2.3 A normal form for (i).** In Theorem A(i) we may assume that d = D and that there are c_1,…,c_D ∈ ℝ and I ⊂ {1,…,D} with

(2.1) Ω = {x ∈ ℝ^D : x_i ≥ c_i for i ∈ I, x_i > c_i for i ∉ I}.

Indeed, let Ω be the intersection of the sets {x : λ_i(x) ≥ c_i}, i ∈ I, and {x : λ_i(x) > c_i}, i ∈ {1,…,D}∖I, with linear functions λ_i. (If there are fewer than D half-spaces, we add conditions with λ_i = 0 and c_i = −1.) Then we replace π by the homomorphism a → (λ_1(π(a)),…,λ_D(π(a))) of Δ into ℝ^D and Ω by the set (2.1).

**2.4 Ultraproducts.** Suppose that Theorem A is false. Then for some M, and in case (i) for some D, there are for every n ∈ ℕ an abelian group Δ_n, a homomorphism π_n of Δ_n into a space ℝ^d (d may depend on n), a convex set Ω_n ⊂ ℝ^d and a function g_n ∈ B(Δ_n) which satisfy the hypotheses of the theorem, but on P_n = {a ∈ Δ_n : π_n(a) ∈ Ω_n} the function g_n has no representation (1.1) with s ≤ n. In case (i) by 2.3 we may assume d = D and (2.1) for all n, and by passing to a subsequence also that the set I is the same for all n. In case (ii) we may assume, again by passing to a subsequence, that either d = 2 for all n, or d = 3 and Ω_n = v_n+𝒦_n with v_n ∈ ℝ³ and convex cones 𝒦_n for all n. (Since n_k ≥ k, the k-th function of the subsequence has no representation with s ≤ k.) We fix such a sequence for the whole proof. (The functions g_n are used only in the proof that Theorem A' implies Theorem A. Theorem A' and Sections 3–8 are true for every sequence (Δ_n,π_n,Ω_n) of this kind.)

We fix a free ultrafilter 𝔭 on ℕ and form the ultrapowers \*ℕ ⊂ \*ℤ ⊂ \*ℚ ⊂ \*ℝ, the group Γ = Π_𝔭Δ_n, the homomorphism π: Γ → \*ℝ^d, π([a_n]) = [π_n(a_n)], and the sets

Ω = Π_𝔭Ω_n ⊂ \*ℝ^d, P = Π_𝔭P_n = {γ ∈ Γ : π(γ) ∈ Ω}.

*Finite* always means finite in the usual sense, and the elements of \*ℕ∖ℕ are called infinite. An element t of \*ℝ is *bounded* if |t| ≤ n for some n ∈ ℕ; then st t ∈ ℝ denotes its standard part. For t ∈ \*ℝ let ⌊t⌋ be the element of \*ℤ with ⌊t⌋ ≤ t < ⌊t⌋+1. A subset of Γ (or of \*ℕ, \*ℝ^d, Γ×Γ, …) is *internal* if it is of the form Π_𝔭A_n = {[a_n] : a_n ∈ A_n for 𝔭-almost all n}. A function is internal if its graph is internal. We use the following standard facts.

(U1) (Łoś) Internal sets, functions and subgroups have a first-order property if and only if their components have it for 𝔭-almost all n. Sets and functions which are defined by first-order formulas from internal objects are internal. The same is true for sets and functions which are formed from internal objects by the same construction in every component, for example for sums over internal sets with finite components. A nonempty internal subset of \*ℕ has a least element.  
(U2) If an internal set X ⊂ \*ℕ contains all n ∈ ℕ with n ≥ 1, then it contains an infinite element. If it contains all infinite elements of \*ℕ, then it contains some n ∈ ℕ, n ≥ 1.

For example, Ω is convex in the following sense: it contains all sums Σt_sx_s with finitely many points x_s ∈ Ω and t_s ∈ \*ℝ, t_s ≥ 0, Σt_s = 1. If Ω_n = v_n+𝒦_n with convex cones 𝒦_n for all n, then Ω = v+𝒦 with v ∈ \*ℝ³ and an internal set 𝒦 such that 𝒦+𝒦 ⊂ 𝒦 and t𝒦 ⊂ 𝒦 for all t ∈ \*ℝ, t > 0.

Γ is a module over \*ℤ by [m_n][a_n] = [m_na_n], and π(mγ) = mπ(γ) for m ∈ \*ℤ. An internal subgroup K of Γ is a set Π_𝔭K_n with subgroups K_n ⊂ Δ_n. It is closed under multiplication by elements of \*ℤ. For v_1,…,v_l ∈ Γ the set {Σa_sv_s : a_s ∈ \*ℤ} is an internal subgroup. A coset of an internal subgroup is called an *internal coset*. The intersection of two internal cosets is empty or an internal coset.

*Dimension.* For a subgroup T of Γ, internal or not, let dim T be the dimension of the \*ℝ-linear span of π(T) in \*ℝ^d. So 0 ≤ dim T ≤ d. If T' has finite index in T, then dim T' = dim T, because qT ⊂ T' for some q ∈ ℕ, q ≥ 1. So commensurable groups have the same dimension. The dimension of a coset is the dimension of the subgroup. If C = x+H is a coset, then π(C) is contained in the affine space π(x)+span π(H), and its dimension is dim C. (If Γ = \*ℤ^d and π is the inclusion, then dim T is the maximal number of elements of T which are linearly independent over \*ℤ.)

Let G be the compact dual group of the discrete group Γ, and let 𝓑 be the set of all functions f: P → ℂ for which there is a complex regular Borel measure μ on G with

(2.2) f(γ) = ∫χ(γ)dμ(χ) for all γ ∈ P.

Let ‖f‖\_𝓑 be the infimum of the numbers ‖μ‖ for these μ. By convolution of measures 𝓑 is an algebra, and |f| ≤ ‖f‖\_𝓑. By 2.2 the restriction of 1_C to P is in 𝓑, with norm ≤ 1, for every coset C in Γ. We regard functions on P as functions on Γ which vanish outside P if this is convenient.

**Theorem A'.** Let f ∈ 𝓑 be internal with values in ℤ. Then there are finitely many internal cosets C_j in Γ and m_j ∈ ℤ such that f(γ) = Σ_jm_j1_{C_j}(γ) for all γ ∈ P.

*Theorem A' implies Theorem A.* We have to derive a contradiction from the choice of the g_n. On P_n the function g_n has values in ℤ∩[−M,M]. So f([a_n]) = lim_𝔭g_n(a_n) defines an internal function f: P → ℤ. We show that f ∈ 𝓑. Let γ_1,…,γ_l ∈ P, γ_j = [a_{j,n}], and c_1,…,c_l ∈ ℂ. Since ‖g_n‖\_{B(Δ_n)} ≤ M, there are characters χ_n of Δ_n with

|Σ_jc_jg_n(a_{j,n})| ≤ M max_χ|Σ_jc_jχ(a_{j,n})| = M|Σ_jc_jχ_n(a_{j,n})|.

Now χ([a_n]) = lim_𝔭χ_n(a_n) is a character of Γ. In the limit we get |Σ_jc_jf(γ_j)| ≤ M|Σ_jc_jχ(γ_j)|. So the functional Σ_jc_jγ_j → Σ_jc_jf(γ_j) is well defined on the linear span of the functions χ → χ(γ), γ ∈ P, in C(G), and its norm is ≤ M. By the theorems of Hahn–Banach and Riesz f ∈ 𝓑, ‖f‖\_𝓑 ≤ M. By Theorem A', f = Σ_jm_j1_{C_j} (a finite sum) on P with C_j = Π_𝔭C_{j,n}, where C_{j,n} are cosets in Δ_n. By (U1), g_n = Σ_jm_j1_{C_{j,n}} on P_n for 𝔭-almost all n. For n > Σ|m_j| this contradicts the choice of g_n. ∎

## 3. Local groups and an internal form of Cohen's theorem

For y ∈ P let

Γ_y = {p ∈ Γ : y+np ∈ P for all n ∈ ℤ}.

(If Γ = \*ℤ^d and P = \*ℕ^d, this is the set of all p with n|p_i| ≤ y_i for all n ∈ ℕ and all i.) We need the following simple facts. They use only that Ω is convex.

(3.1) *Let y ∈ P, p_1,…,p_l ∈ Γ_y, and let t_1,…,t_l ∈ \*ℝ be bounded. Then π(y)+Σ_st_sπ(p_s) ∈ Ω. If p ∈ Γ and π(p) = Σ_st_sπ(p_s), then p ∈ Γ_y.* [For l = 1 and |t_1| ≤ n ∈ ℕ the point is a convex combination of π(y−np_1) and π(y+np_1). In general it is the average of the l points π(y)+lt_sπ(p_s). The second assertion follows, because the numbers nt_s are bounded for every n ∈ ℤ.]

(3.2) *Γ_y is a subgroup of Γ, y+Γ_y ⊂ P, and Γ_{y+p} = Γ_y for p ∈ Γ_y.* [The first two assertions follow from (3.1) and the definition. Let p, q ∈ Γ_y. By (3.1) π(y+p+nq) ∈ Ω for all n ∈ ℤ. So Γ_y ⊂ Γ_{y+p}. In particular −p ∈ Γ_{y+p}, and the same argument for the points y+p and (y+p)−p gives Γ_{y+p} ⊂ Γ_y.]

(3.3) *For y, y' ∈ P we write y ≼ y' if there are w ∈ Ω and η ∈ \*ℝ with 0 < η ≤ 1 such that 1/η is bounded and π(y') = ηπ(y)+(1−η)w. If y ≼ y', then Γ_y ⊂ Γ_{y'}, and y+p ≼ y'+p' for all p ∈ Γ_y, p' ∈ Γ_{y'}.* [Let p ∈ Γ_y and n ∈ ℤ. Then π(y'+np) = η(π(y)+(n/η)π(p))+(1−η)w, and this is in Ω by (3.1). For the second assertion write

π(y'+p') = ½π(y')+½π(y'+2p') = (η/4)π(y+p)+(η/4)π(y−p)+½(1−η)w+½π(y'+2p').

The last three terms are nonnegative multiples of points of Ω, and the sum of their coefficients is 1−η/4.]

(3.4) *Let y, y' ∈ P, v_1,…,v_l ∈ Γ_y and π(y'−y) = Σ_st_sπ(v_s) with t_s ∈ \*ℝ. Let y'' = y+Σ_s⌊t_s/2⌋v_s. Then y'' ∈ P, y ≼ y'' and y' ≼ y''.* [We have π(y'') = ½π(y)+½π(y')−Σ_sϑ_sπ(v_s) with 0 ≤ ϑ_s < 1. By (3.1) the points w_1 = π(y)−4Σϑ_sπ(v_s) and w_2 = π(y)−2Σϑ_sπ(v_s) are in Ω. Now π(y'') = ¼π(y)+¼w_1+½π(y') and π(y'') = ½π(y')+½w_2.]

(3.5) *If f ∈ 𝓑, y ∈ P and K is a subgroup of Γ, then the functions p → f(y+p) and p → f(y+p)1_K(p) on Γ_y belong to B(Γ_y), and their norms are ≤ ‖f‖\_𝓑.* [For the first function: in (2.2) we have χ(y+p) = χ(y)χ(p); restrict the characters to Γ_y. The second function is the product of the first one and the indicator function of K∩Γ_y, which has the norm 1 in the algebra B(Γ_y) by 2.2.]

For a subgroup T of Γ we write T_y = T∩Γ_y.

**Lemma 2 (local subgroups).** Let Δ be an abelian group, π: Δ → ℝ^d a homomorphism and 𝔅 ⊂ ℝ^d a nonempty convex set with 𝔅 = −𝔅. Let B = {p ∈ Δ : π(p) ∈ 𝔅} and B' = {p ∈ Δ : 2dπ(p) ∈ 𝔅}. Let T_0 ⊂ Δ be a set with 0 ∈ T_0 such that p, p' ∈ T_0∩B and p−p' ∈ B imply p−p' ∈ T_0. Let K be the subgroup of Δ generated by T_0∩B'. Then K∩B' = T_0∩B'.

*Proof.* We use the Steinitz lemma in the form of Grinberg and Sevast'yanov:

(S) *Let 𝔇 ⊂ ℝ^d be a nonempty convex set with 𝔇 = −𝔇, let u_1,…,u_N ∈ 𝔇 and Σu_j = 0. Then there is an order of these vectors such that all partial sums belong to d𝔇.*

Proof of (S). Note that 0 ∈ 𝔇 and s𝔇 ⊂ t𝔇 for 0 ≤ s ≤ t. If N ≤ d, every order is suitable. Let N > d. We construct sets {1,…,N} = A_N ⊃ A_{N−1} ⊃ … ⊃ A_d with |A_k| = k and functions λ_k: A_k → [0,1] with Σ_{j∈A_k}λ_k(j) = k−d and Σ_{j∈A_k}λ_k(j)u_j = 0. Let λ_N be the constant (N−d)/N. Suppose that A_k and λ_k have been found and k > d. The set 𝒬 of all λ ∈ [0,1]^{A_k} with Σλ(j) = k−1−d and Σλ(j)u_j = 0 is compact and convex, and it contains ((k−1−d)/(k−d))λ_k. Let λ be an extreme point of 𝒬. Since 𝒬 is given by d+1 linear equations in the cube, at most d+1 coordinates of λ lie in the open interval (0,1). If no coordinate of λ were 0, then at least k−d−1 coordinates would be 1 and the others would be positive. Since Σλ(j) = k−d−1, there would be no other coordinates, so k = k−d−1, which is wrong. So λ(j_0) = 0 for some j_0. Let A_{k−1} = A_k∖{j_0} and let λ_{k−1} be the restriction of λ. This finishes the construction. Now we order the vectors such that for k ≥ d the first k of them are those with index in A_k. For k ≥ d the partial sum is Σ_{j∈A_k}u_j = Σ_{j∈A_k}(1−λ_k(j))u_j, and Σ_{j∈A_k}(1−λ_k(j)) = d. So it is in d𝔇. For k < d the partial sum is in k𝔇. This proves (S).

Now to the lemma. Let T_1 = T_0∩B. Taking p = 0 we see T_1 = −T_1, and so p, p' ∈ T_1 and p+p' ∈ B imply p+p' ∈ T_1. Also T_0∩B' = −(T_0∩B'), since B' ⊂ B. Let u ∈ K∩B'. Then u = u_1+…+u_N with u_j ∈ T_0∩B'. We apply (S) with 𝔇 = (1/2d)𝔅 to the vectors π(u_1),…,π(u_N),−π(u). Let w_1,…,w_{N+1} be the elements u_1,…,u_N,−u of Δ in the order from (S), and let w_m = −u. The partial sums s_k = w_1+…+w_k satisfy π(s_k) ∈ ½𝔅, and s_{N+1} = 0. We consider the sums σ_k = w_{m+1}+…+w_{m+k}, k = 0,…,N, where the indices are taken modulo N+1. Each σ_k is a difference s_l−s_m, so π(σ_k) ∈ 𝔅 and σ_k ∈ B. Since σ_0 = 0 and σ_k = σ_{k−1}+w_{m+k} with w_{m+k} ∈ T_1, induction gives σ_k ∈ T_1 for all k ≤ N. But σ_N = 0−w_m = u. So u ∈ T_0. This proves K∩B' ⊂ T_0∩B'. The other inclusion is trivial. ∎

**Lemma 3 (internal form of Cohen's theorem).** Let y ∈ P, let H be an internal subgroup of Γ, and let g: Γ → ℤ be an internal function with finitely many values such that g = 0 outside H and the restriction of g to Γ_y belongs to B(Γ_y). Then there are finitely many m_j ∈ ℤ, u_j ∈ H_y and internal subgroups K_j ⊂ H such that

g(p) = Σ_jm_j1_{u_j+K_j}(p) for all p ∈ Γ_y.

*Proof.* Let g° be the restriction of g to Γ_y. By (C), g° = Σ_jm_j1_{x_j+T_j} with subgroups T_j ⊂ Γ_y. Since g° = g°1_{H_y}, we may intersect all cosets with H_y. So we can assume x_j ∈ H_y and T_j ⊂ H_y. We use induction on the number of classes 𝔥 with (g°)\_𝔥 ≠ 0 (Lemma 1 with Δ = Γ_y). If this number is 0, then g° = 0. Otherwise let 𝔥 be a maximal element, with respect to ≤, of the set of these classes. We show:

(3.6) There are finitely many n_i ∈ ℤ, u_i ∈ H_y and an internal subgroup K ⊂ H with (g°)\_𝔥 = Σ_in_i1_{u_i+K} on Γ_y.

Then g' = g−Σ_in_i1_{u_i+K} satisfies the assumptions of the lemma, and g' has on Γ_y the same parts as g, except that the part for 𝔥 is now 0. So the induction hypothesis can be applied to g', and the lemma follows.

*Proof of (3.6).* We omit in g° = Σm_j1_{x_j+T_j} all terms whose class 𝔥' satisfies (g°)\_{𝔥'} = 0; this does not change the sum. Let J be the intersection of all T_j ∈ 𝔥. Then J ∈ 𝔥. If T_j ∉ 𝔥, then J∩T_j has infinite index in J, because otherwise 𝔥 ≤ [T_j], and 𝔥 would not be maximal. Let l be the number of the j with T_j ∉ 𝔥. By (N) we can choose successively w_1,…,w_{2l+1} ∈ J such that w_i−w_{i'} ∉ T_j for all i ≠ i' and all j with T_j ∉ 𝔥. Let p ∈ Γ_y. For each j with T_j ∉ 𝔥 there is at most one i with p+w_i ∈ x_j+T_j. So for at least l+1 indices i we have g(p+w_i) = (g°)\_𝔥(p+w_i) = (g°)\_𝔥(p); the last equation holds because (g°)\_𝔥 is invariant under J. Now define g̃: Γ → ℤ as follows: g̃(p) = m, if g(p+w_i) = m for at least l+1 of the indices i ∈ {1,…,2l+1}, and g̃(p) = 0 if there is no such m. Then g̃ is internal, and g̃ = (g°)\_𝔥 on Γ_y.

The support of (g°)\_𝔥 is the union of finitely many different cosets u_i+J, i = 1,…,s, with u_i ∈ H_y and s ≥ 1. Let n_i = (g°)\_𝔥(u_i) ≠ 0 and

T = {p ∈ Γ_y : (g°)\_𝔥(u_i+p) = n_i for i = 1,…,s},  T̃ = {p ∈ Γ : g̃(u_i+p) = n_i for i = 1,…,s}.

If p ∈ T, then the translation by p maps the finite set of the cosets u_i+J injectively into itself, hence onto itself, and it preserves the values n_i. So T is the group of all periods p ∈ Γ_y of (g°)\_𝔥; and T ⊂ H_y, since u_1+p ∈ H_y for p ∈ T. T̃ is internal, and T̃∩Γ_y = T.

Let 𝔅 = {x ∈ \*ℝ^d : π(y)+x ∈ Ω and π(y)−x ∈ Ω}. This set is internal and convex, 0 ∈ 𝔅 and 𝔅 = −𝔅. For n ∈ \*ℕ, n ≥ 1, let B_n = {p ∈ Γ : nπ(p) ∈ 𝔅}. So B_n ⊃ B_{n+1}, and Γ_y ⊂ B_n for n ∈ ℕ. If n is infinite, then B_n ⊂ Γ_y, because for p ∈ B_n and k ∈ ℕ the points π(y)±kπ(p) are between π(y)−nπ(p) and π(y)+nπ(p). Let X be the set of all n ∈ \*ℕ, n ≥ 1, such that T̃∩B_n ⊂ H and such that p, p' ∈ T̃∩B_n and p−p' ∈ B_n imply p−p' ∈ T̃. X is internal, and it contains all infinite n, because then T̃∩B_n ⊂ T̃∩Γ_y = T, and T is a group contained in H. Moreover 0 ∈ T ⊂ T̃. By (U2) there is q ∈ X∩ℕ, q ≥ 1. Now we apply Lemma 2 in the components of the ultraproduct with the convex set (1/q)𝔅 instead of 𝔅. (That is, if T̃ = Π_𝔭T̃^{(ν)} and 𝔅 = Π_𝔭𝔅^{(ν)}, then for 𝔭-almost all ν the set T̃^{(ν)} satisfies the assumption of Lemma 2 for the group Δ_ν, the homomorphism π_ν and the convex set (1/q)𝔅^{(ν)}. Let K^{(ν)} be the subgroup from this lemma, and K = Π_𝔭K^{(ν)}.) We get an internal subgroup K of Γ with K∩B_{2dq} = T̃∩B_{2dq}, and K ⊂ H because T̃∩B_{2dq} ⊂ H. Since Γ_y ⊂ B_{2dq}, it follows that K∩Γ_y = T̃∩Γ_y = T. So (u_i+K)∩Γ_y = u_i+T for all i. The support of (g°)\_𝔥 is a union of cosets of T, and (g°)\_𝔥 is constant on each of them. If I ⊂ {1,…,s} is such that the cosets u_i+T, i ∈ I, are pairwise disjoint and cover the support, then (g°)\_𝔥 = Σ_{i∈I}n_i1_{u_i+K} on Γ_y. ∎

## 4. Full points

Let K be an internal subgroup of Γ and let r = dim K. A point y ∈ P is called *full for K* if dim K_y = r. (Recall K_y = K∩Γ_y.) Then there are v_1,…,v_r ∈ K_y such that π(v_1),…,π(v_r) are linearly independent over \*ℝ, and so they form a basis of the span of π(K). By (3.3), if y is full for K and y ≼ y', then y' is full for K.

**Lemma 4.** Let K be an internal subgroup of dimension r and let y ∈ P be full for K.  
(a) If H ⊃ K is an internal subgroup of dimension r, then y is full for H, and H = K+H_y.  
(b) Let L ⊂ K be an internal subgroup. Then [K:L] < ∞ if and only if [K_y:L_y] < ∞. In this case dim L = r and y is full for L.  
(c) Let L_1,…,L_k ⊂ K be internal subgroups of infinite index in K, and let Q ∈ ℕ, Q ≥ 1. Then there are l ∈ ℕ, l ≥ 1, and v_1,…,v_l ∈ K_y such that the internal group V = {Σa_sv_s : a_s ∈ \*ℤ} satisfies dim V = r and [V:V∩L_i] ≥ Q for i = 1,…,k.

*Proof.* (a) The first assertion is clear. Let v_1,…,v_r ∈ K_y be such that the vectors π(v_s) form a basis of the span of π(K), which is also the span of π(H). Let h ∈ H. Then π(h) = Σt_sπ(v_s) with t_s ∈ \*ℝ. Let p = h−Σ⌊t_s⌋v_s. Since K is internal, Σ⌊t_s⌋v_s ∈ K. So p ∈ H, and π(p) = Σ(t_s−⌊t_s⌋)π(v_s). By (3.1) p ∈ Γ_y. So h ∈ K+H_y.

(b) K_y/L_y is isomorphic to a subgroup of K/L. So [K:L] < ∞ implies [K_y:L_y] < ∞. If [K_y:L_y] < ∞, then dim L_y = dim K_y = r. So dim L = r and y is full for L. By (a), K = L+K_y. So K/L is isomorphic to K_y/L_y.

(c) By (b) the groups (L_i)\_y have infinite index in K_y. So by (N) we can choose successively w_1,…,w_Q ∈ K_y such that w_a−w_b ∉ L_i for a ≠ b and all i. Let v_1,…,v_l be these elements together with r elements of K_y whose images under π are linearly independent. Then w_1,…,w_Q are elements of V which are pairwise different modulo V∩L_i. ∎

## 5. Densities

In this section l ≥ 1, v_1,…,v_l ∈ Γ, V = {Σa_sv_s : a_s ∈ \*ℤ}, and F ∈ 𝓑 is an internal function with values in ℤ; we put F = 0 outside P. F has only finitely many values. For a ∈ \*ℤ^l let θ(a) = Σ_sa_sv_s. For z ∈ Γ and N ∈ \*ℕ, N ≥ 1, let

A_N(F;z) = N^{−l}Σ_aF(z+θ(a)),

where the (internal) sum is extended over the set [0,N)^l of all a ∈ \*ℤ^l with 0 ≤ a_s < N for all s. This is a bounded element of \*ℚ. If z ∈ P and v_1,…,v_l ∈ Γ_z, then there are infinite numbers N such that Nv_s ∈ Γ_z for all s: the internal set of all N ≥ 1 with z±N²v_s ∈ P for all s contains all N ∈ ℕ with N ≥ 1, so it contains an infinite N; and for k ∈ ℕ the points π(z)±kNπ(v_s) are between π(z)−N²π(v_s) and π(z)+N²π(v_s).

(5.1) *Let W be an internal subgroup of \*ℤ^l, u ∈ \*ℤ^l, and let N be infinite. Then the standard part of N^{−l}|(u+W)∩[0,N)^l| is 1/[\*ℤ^l:W] if this index is finite, and 0 if it is infinite.* [If q = [\*ℤ^l:W] is finite, then u+W is a union of q^{l−1} cosets of q\*ℤ^l, and each of them has at least ⌊N/q⌋^l and at most (⌊N/q⌋+1)^l points in the box [0,N)^l. So the standard part is q^{l−1}q^{−l} = 1/q. If the index of W is infinite, then W∩ℤ^l has infinite index in ℤ^l; for if qe_s ∈ W for the unit vectors e_s and some q ∈ ℕ, q ≥ 1, then q\*ℤ^l ⊂ W, and the index of W is finite. So for every Q ∈ ℕ, Q ≥ 1, there are w_1,…,w_Q ∈ ℤ^l which are pairwise different modulo W. The sets w_i+((u+W)∩[0,N)^l) are pairwise disjoint and contained in [−c,N+c)^l with some c ∈ ℕ. So the number in question is at most (1+2c/N)^l/Q, and its standard part is ≤ 1/Q.]

**Lemma 5.** Let z ∈ P, let N be infinite, and let Nv_s ∈ Γ_z for s = 1,…,l.  
(a) st A_N(F;z) is a rational number.  
(b) Let m ∈ ℤ, Q ∈ ℕ, Q ≥ 1, and let L_1,…,L_k be internal subgroups of Γ with [V:V∩L_i] ≥ Q for all i. If F(z+p) = m for all p ∈ V∩Γ_z outside a union of k cosets u_1+L_1,…,u_k+L_k, then the number of all a ∈ [0,N)^l with F(z+θ(a)) ≠ m, divided by N^l, has a standard part ≤ k/Q.  
(c) Let z' ∈ P, z'−z ∈ V and z ≼ z'. Then st A_N(F;z') = st A_N(F;z).

*Proof.* If a ∈ [0,N)^l, then π(θ(a)) = Σ_s(a_s/N)π(Nv_s), and so θ(a) ∈ Γ_z by (3.1). So only the values of F on z+Γ_z ⊂ P occur in A_N(F;z). In the same way v_s ∈ Γ_z for all s.

(a) We apply Lemma 3 with y = z, H = V and g(p) = F(z+p)1_V(p); by (3.5) the restriction of g to Γ_z is in B(Γ_z). So F(z+p) = Σ_jm_j1_{u_j+K_j}(p) for all p ∈ V∩Γ_z, with a finite sum, internal subgroups K_j ⊂ V and u_j ∈ V. The set θ^{−1}(u_j+K_j) is a coset of the internal subgroup θ^{−1}(K_j) of \*ℤ^l. So the assertion follows from (5.1).

(b) The set of all a ∈ \*ℤ^l with θ(a) ∈ u_i+L_i is empty or a coset of θ^{−1}(L_i), and the index of this group in \*ℤ^l is [V:V∩L_i] ≥ Q. So the assertion follows from (5.1).

(c) Let z' = z+Σt_sv_s, t_s ∈ \*ℤ, let R ∈ \*ℕ, R > |t_s| for all s, and let z_τ = z+Σ_s⌊τt_s/R⌋v_s for τ = 0,1,…,R. So z_0 = z and z_R = z'. Let π(z') = ηπ(z)+(1−η)w as in (3.3), and let α = 1−(τ/R)(1−η). Then η ≤ α ≤ 1 and

π(z_τ) = (1−τ/R)π(z)+(τ/R)π(z')−Σ_sϑ_sπ(v_s) = α(π(z)−Σ_s(ϑ_s/α)π(v_s))+(1−α)w with 0 ≤ ϑ_s < 1.

Since 1/α is bounded, (3.1) gives π(z_τ) ∈ Ω. So z_τ ∈ P. If p ∈ Γ_z and n ∈ ℤ, then π(z_τ+np) is equal to the last sum with the additional term n α^{−1}π(p) in the bracket. So it is also in Ω, and we get Γ_z ⊂ Γ_{z_τ}. By (a) st A_N(F;z_τ) is rational for every τ ∈ {0,…,R}. The number ⌊(τ+1)t_s/R⌋−⌊τt_s/R⌋ is −1, 0 or 1. If a point z° ∈ Γ is replaced by z°±v_s, then A_N(F;z°) changes by at most 2N^{−1}max|F|. So |A_N(F;z_{τ+1})−A_N(F;z_τ)| ≤ 2lN^{−1}max|F|, which is infinitesimal. Suppose now st A_N(F;z) < st A_N(F;z'). Let ξ be an irrational real number between these numbers. The set of all τ ∈ {0,…,R} with A_N(F;z_τ) > ξ is internal, it contains R and it does not contain 0. Let τ be its smallest element. Then A_N(F;z_{τ−1}) ≤ ξ < A_N(F;z_τ), and the difference of the outer numbers is infinitesimal. So st A_N(F;z_τ) = ξ, a contradiction. If st A_N(F;z) > st A_N(F;z'), we argue in the same way with −F. ∎

## 6. The part of maximal dimension

In Sections 6 and 7 we fix an internal subgroup H of Γ of dimension r ≥ 1, an internal coset C = x+H, and an internal function f ∈ 𝓑 with values in ℤ and with f = 0 outside C∩P. For y ∈ C∩P let f_y(p) = f(y+p), p ∈ H_y. By (3.5), f_y ∈ B(H_y) and ‖f_y‖\_{B(H_y)} ≤ ‖f‖\_𝓑. By (C) and Lemma 1, f_y is the sum of finitely many parts (f_y)\_𝔥, where 𝔥 are classes of commensurable subgroups of H_y. All groups in 𝔥 have the same dimension, which we call dim 𝔥. Let

ρ(f,y) = Σ_{dim 𝔥=r}(f_y)\_𝔥.

So ρ(f,y) can be different from 0 only if y is full for H. By Lemma 1(a), ‖ρ(f,y)‖\_{B(H_y)} is the sum of the norms of the (f_y)\_𝔥 with dim 𝔥 = r, and it is 0 or ≥ 1.

*Definition.* Let K ⊂ H be an internal subgroup of dimension r, and let y ∈ C∩P be full for K. We say that f is *K-null at y* if for every z ∈ y+H_y the set {p ∈ K_y : f(z+p) ≠ 0} is contained in a finite union of cosets of subgroups of infinite index in K_y.

**Lemma 6.** Let K ⊂ H be an internal subgroup of dimension r and let y ∈ C∩P be full for K.  
(a) If ρ(f,y) = 0, then f is K-null at y.  
(b) If f is K-null at y, then (f_y)\_{[K_y]} = 0.  
(c) If y' ∈ C∩P is also full for K, then f is K-null at y if and only if f is K-null at y'.  
Moreover, (d) if y ∈ C∩P is any point with ρ(f,y) ≠ 0, then there is an internal subgroup K' ⊂ H of dimension r such that y is full for K' and f is not K'-null at y.

*Proof.* (a) Omitting the terms of dimension r, whose sum is ρ(f,y) = 0, we have f_y = Σ_jm_j1_{x_j+T_j} with subgroups T_j ⊂ H_y of dimension < r. If z = y+h, h ∈ H_y, p ∈ K_y and f(z+p) ≠ 0, then p ∈ x_j−h+T_j for some j. The set K_y∩(x_j−h+T_j) is empty or a coset of K_y∩T_j. This group has dimension < r = dim K_y, so its index in K_y is infinite.

(b) This is Lemma 1(b) with Δ = H_y, T = K_y and g = f_y.

(d) By Lemma 3, applied to H and to the function p → f(y+p) (which is internal and vanishes outside H), f_y = Σ_jm_j1_{u_j+K_j} on H_y with internal subgroups K_j ⊂ H and u_j ∈ H_y. The terms are multiples of indicator functions of cosets of (K_j)\_y. Since ρ(f,y) ≠ 0, there is a class 𝔥 of dimension r with (f_y)\_𝔥 ≠ 0, and by the uniqueness in Lemma 1(a) (K_j)\_y ∈ 𝔥 for some j. Then dim K_j = r and y is full for K' = K_j. By (b), f is not K'-null at y.

(c) *Reduction.* Choose v_1,…,v_r ∈ K_y such that π(v_1),…,π(v_r) are linearly independent. They form a basis of the span of π(H), because dim H = r. Since y'−y ∈ H, we have π(y'−y) = Σt_sπ(v_s) with t_s ∈ \*ℝ. Let y'' = y+Σ_s⌊t_s/2⌋v_s. By (3.4), y'' ∈ C∩P, y ≼ y'' and y' ≼ y''. So y'' is full for K, and it suffices to prove (c) for the pairs (y,y'') and (y',y''). Therefore we assume from now on that y ≼ y'. So Γ_y ⊂ Γ_{y'}.

Suppose that f is K-null at one of the two points y, y' and not at the other. Let e be the point where it is K-null and e' the other one; so {e,e'} = {y,y'}.

*The situation at e'.* There is z' ∈ e'+H_{e'} such that the set {p ∈ K_{e'} : f(z'+p) ≠ 0} is not contained in a finite union of cosets of subgroups of infinite index in K_{e'}. Note Γ_{z'} = Γ_{e'} by (3.2). By (3.5) and Lemma 3, applied at the point z' to the group K and the function p → f(z'+p)1_K(p), there are internal subgroups K_j ⊂ K, u_j ∈ K_{e'} and m_j ∈ ℤ with f(z'+p) = Σ_jm_j1_{u_j+K_j}(p) for p ∈ K_{e'}. Let J be the set of all j with [K:K_j] < ∞ and let K' be the intersection of K and all K_j, j ∈ J. So [K:K'] < ∞. By Lemma 4(b), (K_j)\_{e'} has infinite index in K_{e'} for j ∉ J. So by the choice of z' the function Σ_{j∈J}m_j1_{u_j+K_j} does not vanish identically on K_{e'}. Let p_0 ∈ K_{e'} be a point where it has a value m ≠ 0. It has the same value on p_0+K'\_{e'}. We replace z' by z'+p_0, which is also a point of e'+H_{e'}. Let κ_1 be the number of the j ∉ J. Then we have:

(6.1) f(z'+p) = m for all p ∈ K'\_{e'} outside a union of κ_1 cosets of the groups K_j, j ∉ J.

*The situation at e.* By Lemma 3, applied at e to the group H, there are internal subgroups K°\_j ⊂ H, u°\_j ∈ H_e and m°\_j ∈ ℤ with f(e+p) = Σ_jm°\_j1_{u°\_j+K°\_j}(p) for p ∈ H_e. Let J° be the set of all j with [K:K∩K°\_j] < ∞, and let κ_2 be the number of the j ∉ J°. We claim:

(6.2) For every z ∈ e+H_e we have f(z+p) = 0 for all p ∈ K_e outside a union of at most κ_2 cosets of the groups K∩K°\_j, j ∉ J°.

Indeed, let z = e+h, h ∈ H_e. The function F_0(p) = Σ_{j∈J°}m°\_j1_{u°\_j+K°\_j}(h+p) on K_e is invariant under translations by the elements of (K'')\_e, where K'' is the intersection of K and all K°\_j, j ∈ J°; this group has finite index in K_e. If p ∈ K_e and h+p is in none of the cosets u°\_j+K°\_j, j ∉ J°, then f(z+p) = F_0(p). So we have to show F_0 = 0. Suppose F_0(p_0) ≠ 0. Then f(z+p) ≠ 0 for all p ∈ p_0+(K'')\_e outside a finite union of cosets of (K∩K°\_j)\_e, j ∉ J°. These groups have infinite index in K_e by Lemma 4(b). Since f is K-null at e, p_0+(K'')\_e is contained in a finite union of cosets of subgroups of infinite index in K_e. This contradicts (N), because (K'')\_e has finite index in K_e.

*Conclusion.* K' has finite index in K. So y is full for K' (Lemma 4(b)), and the groups K'∩K_j, j ∉ J, and K'∩K°\_j, j ∉ J°, have infinite index in K'. Let Q ∈ ℕ, Q > 4(κ_1+κ_2). By Lemma 4(c), applied to K' and y, there are v_1,…,v_l ∈ K'\_y such that the group V = {Σa_sv_s : a_s ∈ \*ℤ} ⊂ K' has dimension r and [V:V∩K_j] ≥ Q for j ∉ J, [V:V∩K°\_j] ≥ Q for j ∉ J°. Since v_s ∈ Γ_y ⊂ Γ_{y'}, both y and y' are full for V. By Lemma 4(a) H = V+H_e. Since z' and e belong to C, z'−e ∈ H. So there is z ∈ e+H_e with z'−z ∈ V.

Let F be the function on P with F = 1 where f = m, and F = 0 elsewhere. F is internal, and F ∈ 𝓑, since F is a polynomial in f. Let N be infinite with Nv_s ∈ Γ_y for all s (Section 5). Then Nv_s ∈ Γ_e∩Γ_{e'} = Γ_z∩Γ_{z'}. By (6.1) and Lemma 5(b), st A_N(F;z') ≥ 1−κ_1/Q > 3/4, since V∩Γ_{z'} ⊂ K'\_{e'}. By (6.2) and Lemma 5(b), st A_N(F;z) ≤ κ_2/Q < 1/4, since V∩Γ_z ⊂ K_e and m ≠ 0. If e = y, then z ∈ y+Γ_y and z' ∈ y'+Γ_{y'}, so z ≼ z' by (3.3), and Lemma 5(c) can be applied to (z,z'). If e = y', then z' ∈ y+Γ_y and z ∈ y'+Γ_{y'}, so z' ≼ z, and Lemma 5(c) can be applied to (z',z). It gives st A_N(F;z) = st A_N(F;z'), a contradiction. ∎

**Lemma 7.** There are finitely many internal cosets D_j ⊂ C of dimension r and m_j ∈ ℤ such that the function f' = f−Σ_jm_j1_{D_j} on P satisfies ρ(f',y) = 0 for all y ∈ C∩P.

*Proof.* Let N(y) = ‖ρ(f,y)‖\_{B(H_y)} for y ∈ C∩P. This is ≤ ‖f‖\_𝓑. If N(y) = 0 for all y, there is nothing to prove. Otherwise there is y ∈ C∩P with N(y) > 0 and N(y) > sup N−1. By Lemma 3, f_y = Σ_jm_j1_{u_j+K_j} on H_y with internal subgroups K_j ⊂ H and u_j ∈ H_y. Let J be the set of all j with dim (K_j)\_y = r. Then J ≠ ∅, and ρ(f,y) = Σ_{j∈J}m_j1_{u_j+K_j} on H_y. For j ∈ J we have dim K_j = r, and y is full for K_j. Let D_j = y+u_j+K_j ⊂ C for j ∈ J, and let g = Σ_{j∈J}m_j1_{D_j}, a function on C. Let f' = f−g on C∩P, and f' = 0 on P∖C. Then f' satisfies the general assumptions of this section. We have g(y+p) = ρ(f,y)(p) for p ∈ H_y, and ρ(f',y) = 0.

Suppose that ρ(f',y') ≠ 0 for some y' ∈ C∩P. By Lemma 6(d) there is an internal subgroup K ⊂ H of dimension r such that y' is full for K and f' is not K-null at y'. Since ρ(f,y) ≠ 0, y is full for H. We choose v_1,…,v_r ∈ H_y such that the vectors π(v_s) are linearly independent, write π(y'−y) = Σt_sπ(v_s) with t_s ∈ \*ℝ, and put y\* = y+Σ_s⌊t_s/2⌋v_s. By (3.4), y\* ∈ C∩P, y ≼ y\* and y' ≼ y\*. So y\* is full for K and for all K_j, j ∈ J. By Lemma 6(c) f' is not K-null at y\*. So ρ(f',y\*) ≠ 0 by Lemma 6(a). On the other hand, for j ∈ J the function f' is K_j-null at y by Lemma 6(a), hence at y\* by Lemma 6(c). So by Lemma 6(b)

(6.3) (f'\_{y\*})\_{[(K_j)\_{y\*}]} = 0 for all j ∈ J.

The function g_{y\*}(p) = g(y\*+p) on H_{y\*} is a sum of terms m_j1_{D_j}(y\*+p), and each of them is 0 or a multiple of the indicator function of a coset of (K_j)\_{y\*}. These groups have dimension r. So ρ(f,y\*) = g_{y\*}+ρ(f',y\*), and by (6.3) the classes which occur in g_{y\*} do not occur in ρ(f',y\*). By Lemma 1(a)

N(y\*) = ‖g_{y\*}‖\_{B(H_{y\*})}+‖ρ(f',y\*)‖\_{B(H_{y\*})} ≥ ‖g_{y\*}‖\_{B(H_{y\*})}+1.

We shall prove

(6.4) ‖g_{y\*}‖\_{B(H_{y\*})} ≥ ‖g_y‖\_{B(H_y)} = N(y), where g_y(p) = g(y+p), p ∈ H_y.

Then N(y\*) ≥ N(y)+1 > sup N, a contradiction, and the lemma is proved.

*Proof of (6.4).* Let j, k ∈ J. By Lemma 4(b), applied to the groups K_j∩K_k ⊂ K_j and K_j∩K_k ⊂ K_k, the groups K_j and K_k are commensurable if and only if (K_j)\_y and (K_k)\_y are commensurable, and also if and only if (K_j)\_{y\*} and (K_k)\_{y\*} are commensurable. For a class 𝔠 of commensurable groups among the K_j, j ∈ J, let g^𝔠 = Σ_{K_j∈𝔠}m_j1_{D_j}. By Lemma 1(a), ‖g_y‖ is the sum of the numbers ‖(g^𝔠)\_y‖, and ‖g_{y\*}‖ is the sum of the numbers ‖(g^𝔠)\_{y\*}‖. So it suffices to prove ‖(g^𝔠)\_{y\*}‖ ≥ ‖(g^𝔠)\_y‖ for every 𝔠. Let L be the intersection of the groups K_j ∈ 𝔠. It has finite index in each of them. So L has dimension r, and y is full for L. By Lemma 4(a), H = L+H_y. So y\*−y = l+h with l ∈ L and h ∈ H_y. The function g^𝔠 on C is invariant under L. Therefore for p ∈ H_y

(g^𝔠)\_y(p) = g^𝔠(y+p) = g^𝔠(y+l+p) = g^𝔠(y\*+p−h) = (g^𝔠)\_{y\*}(p−h).

Here H_y ⊂ H_{y\*} by (3.3). So (g^𝔠)\_y is a translate of the restriction of (g^𝔠)\_{y\*} to H_y. This proves the inequality. ∎

## 7. The part of lower dimension

**7.1 Good sequences.** A *sign pattern* of length 2s+1 is a sequence (ε_0,…,ε_{2s}) of s+1 numbers 1 and s numbers −1. Let x_1,x_2,… be a sequence of points of Ω. We call it *good* if it has the following two properties.

(G1) For every s ∈ ℕ there are a sign pattern (ε_0,…,ε_{2s}) and j(s) ∈ ℕ such that ε_0x_{j_0}+ε_1x_{j_1}+…+ε_{2s}x_{j_{2s}} ∈ Ω for all indices j(s) ≤ j_0 < j_1 < … < j_{2s}.

(G2) For every n ∈ ℕ, n ≥ 2, there are a sign pattern (ε_0,ε_1,ε_2), a position p ∈ {0,1,2} and j'(n) ∈ ℕ with the following property. Let j_1 < … < j_n and two other indices, different from each other, be given, all of them ≥ j'(n), such that p of the two other indices are smaller than j_1 and 2−p of them are larger than j_n. For m ≤ n let z_m = ε_0x_a+ε_1x_b+ε_2x_c, where a < b < c are the index j_m and the two other indices in their order. Then z_m+t(z_{m'}−z_m) ∈ Ω for all m, m' ≤ n and all t ∈ \*ℝ with |t| ≤ n.

So j_m is the first, second or third of the indices a, b, c if p = 0, 1, 2. For example, for the pattern (1,−1,1) and p = 1 we have z_m = x_a−x_{j_m}+x_c with a < j_1 < … < j_n < c. Every subsequence of a good sequence is good. The next lemma is the only place in the proof where we use more than the convexity of Ω. By Theorem E the corresponding statements for all convex sets in ℝ³ and for all convex cones in ℝ⁴ are false. A *convex cone* in \*ℝ³ is a set 𝒦 with 𝒦+𝒦 ⊂ 𝒦 and t𝒦 ⊂ 𝒦 for all t ∈ \*ℝ, t > 0.

**Lemma G.** (a) In case (i) of Theorem A every sequence of points of Ω has a good subsequence.  
(b) Let 𝒦 ⊂ \*ℝ³ be a convex cone, and let x_1,x_2,… ∈ 𝒦 be such that any three of these vectors (with different indices) are linearly independent. Then the sequence has a subsequence which is good for 𝒦, that is, with 𝒦 in the place of Ω.  
(c) In case (ii) a sequence of points x_j ∈ Ω has a good subsequence if one of the following conditions is satisfied: all x_j are on one line; or all x_j are in one plane and no three of them (with different indices) are on one line; or Ω = v+𝒦 with v ∈ \*ℝ³ and a convex cone 𝒦 ⊂ \*ℝ³, and any three of the vectors x_j−v are linearly independent.

*Proof of (a), and of (c) for points on a line.* In case (i) let ℓ_i(x) = x_i−c_i for i = 1,…,D, where c_i ∈ \*ℝ is given by the numbers c_i in (2.1) for the sets Ω_n. So Ω is given by the conditions ℓ_i(x) ≥ 0 for i ∈ I and ℓ_i(x) > 0 for i ∉ I. In case (ii) let 𝓛 be a line which contains all x_j. The set Ω∩𝓛 is an internal convex subset of 𝓛. So there are at most two affine functions ℓ_i such that Ω∩𝓛 is the set of all x ∈ 𝓛 that satisfy ℓ_i(x) ≥ 0 or ℓ_i(x) > 0 (depending on i) for each of them. All points in (G1) and (G2) belong to 𝓛. So we can treat both cases together.

For every i the numbers a_j = ℓ_i(x_j) are ≥ 0. We may assume that for every i the sequence a_1,a_2,… is monotone (non-decreasing or non-increasing) and has one of the following properties, where j_N denotes a natural number that depends on N and i:

(7.1) for all N ∈ ℕ there is j_N with N|a_j−a_{j'}| ≤ a_{j''} for all j, j', j'' ≥ j_N;  
(7.2) for all N ∈ ℕ there is j_N with Na_j ≤ a_{j'} for j_N ≤ j < j';  
(7.3) for all N ∈ ℕ there is j_N with Na_{j'} ≤ a_j for j_N ≤ j < j'.

Indeed, all these properties are inherited by subsequences, and every sequence in an ordered set has a monotone subsequence. If a_j = 0 for infinitely many j, we get a subsequence with (7.1). So let a_j > 0 for all j. Call two positive elements of \*ℝ equivalent if their quotients are bounded. The equivalence classes are ordered in a natural way. If the a_j belong to infinitely many classes, then there is a subsequence whose classes are strictly increasing or strictly decreasing, and we have (7.2) or (7.3). Otherwise infinitely many a_j belong to one class, and we pass to these. Let σ_j ∈ (0,∞) be the standard part of a_j/a_1. A subsequence of the σ_j converges to a limit in [0,∞]. If the limit σ is in (0,∞), we have (7.1), because N|σ_j−σ_{j'}| < σ/2 < σ_{j''} for all large j, j', j''. If it is ∞ or 0, then we pass to a subsequence with σ_{j+1} > (j+1)σ_j for all j, or with σ_j > (j+1)σ_{j+1} for all j. It satisfies (7.2) or (7.3) with j_N = N+1.

*(G1).* We use the alternating pattern ε_i = (−1)^i. Let x = x_{j_0}−x_{j_1}+…+x_{j_{2s}} with j_0 < … < j_{2s}. Since the sum of the coefficients is 1, ℓ_i(x) = a_{j_0}−a_{j_1}+…+a_{j_{2s}}. If (a_j) is non-decreasing, this is a_{j_0}+(a_{j_2}−a_{j_1})+… ≥ a_{j_0}. If it is non-increasing, this is (a_{j_0}−a_{j_1})+…+a_{j_{2s}} ≥ a_{j_{2s}}. So ℓ_i(x) ≥ ℓ_i(x_j) for some j, and x satisfies all conditions, because the points x_j satisfy them. Hence (G1) holds with j(s) = 1.

*(G2).* We use the pattern (1,−1,1) and p = 1. Let N = 4n, and let j'(n) be so large that for each i the property (7.1), (7.2) or (7.3) holds with this N and j_N = j'(n). Let j'(n) ≤ k < j_1 < … < j_n < l, m, m' ≤ n and |t| ≤ n. Then

ℓ_i(z_m+t(z_{m'}−z_m)) = a_k−a_{j_m}+a_l+t(a_{j_m}−a_{j_{m'}}).

In case (7.1) the numbers |a_k−a_{j_m}| and |a_{j_m}−a_{j_{m'}}| are ≤ a_l/N, so the last sum is ≥ a_l−(n+1)a_l/N ≥ a_l/2. In case (7.2) a_{j_m} and |a_{j_m}−a_{j_{m'}}| are ≤ a_l/N, and the sum is again ≥ a_l/2. In case (7.3) a_{j_m} and |a_{j_m}−a_{j_{m'}}| are ≤ a_k/N, and the sum is ≥ a_k/2. So it is ≥ 0, and it is > 0 if a_j > 0 for all j. This proves (G2).

*Proof of (c) for the other two conditions.* Suppose first that all x_j belong to a plane 𝓛 and that no three of them are on one line. Let ι: 𝓛 → \*ℝ³ be an injective affine map whose image is the plane {u : u_1 = 1}. Let 𝒦 be the set of all vectors sι(x) with s > 0 and x ∈ Ω∩𝓛. Since Ω∩𝓛 is convex, 𝒦 is a convex cone. For x ∈ 𝓛 we have ι(x) ∈ 𝒦 if and only if x ∈ Ω. Any three of the vectors ι(x_j) are linearly independent. All points in (G1) and (G2) are linear combinations of the x_j in which the sum of the coefficients is 1, so they belong to 𝓛, and ι maps them to the corresponding combinations of the vectors ι(x_j). So the assertion follows from (b). If Ω = v+𝒦, we apply (b) to the vectors x_j−v and use again that the sum of the coefficients is 1.

*Proof of (b).* We often pass to subsequences. For i < j < k let D(i,j,k) be the determinant of the vectors x_i, x_j, x_k. By Ramsey's theorem we may assume that all these numbers, which are not 0, have the same sign, and after a reflection of \*ℝ³, applied to the x_j and to 𝒦, they are positive. We write [u,v,w] for the determinant of u, v, w ∈ \*ℝ³.

*Step 1: a criterion.* Let F be a finite set of at least 3 indices, let o and o' be its smallest and its largest element, and let x = Σ_{i∈F}e_ix_i with e_i ∈ \*ℝ. We call k, l ∈ F neighbours if k < l and no element of F is between them. For neighbours k, l let

S_{kl} = Σ_{i∈F,i<k}e_iD(i,k,l)+Σ_{i∈F,i>l}e_iD(k,l,i), and let S_∞ = Σ_{i∈F,o<i<o'}e_iD(o,i,o').

(7.4) *If all these numbers are ≥ 0 and at least one of them is > 0, then x ∈ 𝒦.*

Indeed, S_{kl} = [x_k,x_l,x] and S_∞ = [x_{o'},x_o,x]. All the linear functionals u → [x_k,x_l,u] (k, l neighbours) and u → [x_{o'},x_o,u] are ≥ 0 at the points x_i, i ∈ F, and for every i ∈ F at least one of them is > 0 at x_i. Let ℓ be their sum. So ℓ(x_i) > 0 for i ∈ F. In the plane {ℓ = 1} the points x_i/ℓ(x_i), i ∈ F, are in their order the vertices of a convex polygon, because all numbers D(i,j,k), i < j < k, are positive; and the polygon is the set of all points of this plane at which all the functionals are ≥ 0 (by (U1) this follows from the case of ℝ). By the assumption ℓ(x) > 0, so x/ℓ(x) belongs to the polygon. Hence x is a linear combination of the x_i, i ∈ F, with coefficients which are ≥ 0 and not all 0. So x ∈ 𝒦.

*Step 2: comparison of the determinants.* For i < j < k < l let

α(i,j,k,l) = D(j,k,l)/D(i,k,l), β(i,j,k,l) = D(i,k,l)/D(i,j,l), γ(i,j,k,l) = D(i,j,l)/D(i,j,k).

These numbers say how D changes if its first, its second or its third index becomes larger. Let N_0 ≥ 10 be a natural number. We say that α has the type ↑ if α ≥ N_0 for all i < j < k < l, the type ↓ if α ≤ 1/N_0 for all i < j < k < l, and the type ∼ if α ≥ 1−1/N_0 and 1/α ≥ 1−1/N_0 for all i < j < k < l; similarly for β and γ.

*After passing to a subsequence each of α, β, γ has one of these types.* To see this we divide the interval (1/N_0,N_0) into finitely many intervals such that the quotient of the end points of each of them is at most 1+1/(2N_0). By Ramsey's theorem we may assume that all values of α are in (0,1/N_0], or all in [N_0,∞), or all in one of these intervals, with the end points u < v ≤ (1+1/(2N_0))u. In the last case let i_0 < i_1 < … < i_m < k < l. The product of the numbers α(i_{h−1},i_h,k,l), h = 1,…,m, is α(i_0,i_m,k,l). So u^m ≤ N_0 and v^m ≥ 1/N_0 for every m ∈ ℕ, and therefore u ≤ 1 ≤ v. So α has the type ∼. For β and γ the proof is the same, with a chain of indices at the second or at the third place.

(7.5) *In the order ↓, ∼, ↑ the type of α is not larger than the type of β, and the type of β is not larger than the type of γ. At most one of the three types is ∼.*

This follows from the identity [u,v_1,v_2][u,v_3,v_4]−[u,v_1,v_3][u,v_2,v_4]+[u,v_1,v_4][u,v_2,v_3] = 0. Let i < j < k < l < m. For u = x_m and for u = x_i it gives

D(i,k,m)D(j,l,m) = D(i,j,m)D(k,l,m)+D(i,l,m)D(j,k,m) and D(i,j,l)D(i,k,m) = D(i,j,k)D(i,l,m)+D(i,j,m)D(i,k,l).

We divide by the left sides and get

1 = α(j,k,l,m)/β(i,j,k,m)+α(i,j,k,m)/α(i,j,l,m) and 1 = β(i,k,l,m)/γ(i,j,k,l)+γ(i,j,l,m)/γ(i,k,l,m).

All terms are positive. So α(j,k,l,m) < β(i,j,k,m) and β(i,k,l,m) < γ(i,j,k,l), which gives the first assertion. If α and β were both of the type ∼, then the right side of the first equation would be at least 2(1−1/N_0)² > 1, a contradiction. In the same way the second equation shows that β and γ are not both of the type ∼. If α and γ had the type ∼, then also β by the first assertion. This proves (7.5).

So there are the following seven possibilities for the types of (α,β,γ): (↓,∗,↑), where ∗ is any of the three types; (↑,↑,↑); (∼,↑,↑); (↓,↓,↓); (↓,↓,∼).

*Step 3: plan.* We shall show: for every s ≥ 1, if N_0 is sufficiently large, the assertion of (G1) for this s holds, with a suitable pattern, for at least one choice of the indices j_0 < … < j_{2s}; and for every n ≥ 2, if N_0 is sufficiently large, the assertion of (G2) for this n holds, with a suitable pattern and a suitable p, for at least one choice of the indices. This is sufficient. Indeed, let s (or n) be given. By Ramsey's theorem we may assume for each of the finitely many patterns (and p) that the assertion is true for all choices of the indices or false for all choices. Then we choose N_0 and pass to a subsequence with the types of Step 2. If the assertion is true for one choice of the indices in this subsequence, it is true for all of them. (For s = 0, (G1) is trivial.) So we can pass successively to subsequences for s = 1, n = 2, s = 2, n = 3, …, and a diagonal sequence is good. In the proof we may choose the indices such that there are always further indices between any two of them and also smaller and larger ones. In (G2) we consider only m < m', but all t in the larger interval |t| ≤ n+1. This is sufficient, because the substitution t → 1−t then gives the points z_{m'}+t(z_m−z_{m'}) for |t| ≤ n.

The cases (↓,↓,↓) and (↓,↓,∼) follow from the cases (↑,↑,↑) and (∼,↑,↑). To see this take a finite set of indices, reverse its order and replace all vectors and 𝒦 by their images under a reflection. Then the new determinants are again positive, and the functions α, β, γ become 1/γ, 1/β, 1/α. So the types (↓,↓,↓) and (↓,↓,∼) become (↑,↑,↑) and (∼,↑,↑), a sign pattern is replaced by the reversed one and p by 2−p. This is allowed, because the assertions of (G1) and (G2) for one choice of the indices concern only finitely many vectors: all arguments below can be carried out in a finite set of indices which is sufficiently large, with the finite form of Ramsey's theorem.

In the following F_0 is a finite set of at least 3 indices, q is its smallest and q' its largest element, x = Σ_{i∈F_0}e_ix_i, |e_i| ≤ E for all i, and N_0 > 2|F_0|E+2. We put e_i = 0 for the indices i ∉ F_0.

*Step 4: the types (↓,∗,↑).* Let e_q = e_{q'} = 1 and Σe_i = 1. We show x ∈ 𝒦. We choose o < q and o' > q' and use (7.4) with F = F_0∪{o,o'}. Let k, l be neighbours in F. The types of α and γ give D(i,k,l) ≤ D(q,k,l)/N_0 for q < i < k and D(k,l,i) ≤ D(k,l,q')/N_0 for l < i < q'. So the first sum in S_{kl} is at least D(q,k,l)/2 if q < k, and it is 0 if k ≤ q; the second sum is at least D(k,l,q')/2 if l < q', and it is 0 if l ≥ q'. It is not possible that k ≤ q and l ≥ q', because F_0 has an element between q and q' and k, l are neighbours. So S_{kl} > 0. If β has the type ↑ or ↓, then S_∞ = Σ_{i∈F_0}e_iD(o,i,o') is at least D(o,q',o')/2 or D(o,q,o')/2 for the same reason. If β has the type ∼, then |D(o,i,o')/D(o,q,o')−1| ≤ 1/(N_0−1) for i ∈ F_0, and so S_∞ ≥ D(o,q,o')(1−|F_0|E/(N_0−1)) > 0. By (7.4) x ∈ 𝒦.

This gives (G1) with the alternating pattern. It gives (G2) with the pattern (1,−1,1) and p = 1: we have z_m+t(z_{m'}−z_m) = x_a−(1−t)x_{j_m}−tx_{j_{m'}}+x_c with a < j_m < j_{m'} < c, the sum of the coefficients is 1, and they are bounded by E = n+2.

*Step 5: the types (↑,↑,↑).* Let q'' be the second largest element of F_0, and let e_{q'} = e_{q''} = 1. We show x ∈ 𝒦. We choose an index o between q'' and q' and use (7.4) with F = F_0∪{o}. Let k, l be neighbours in F with l < q'. Then D(k,l,i) ≤ D(k,l,q')/N_0 for l < i < q', and for i < k

(7.6) D(i,k,l) = D(k,l,q')/(α(i,k,l,q')β(i,k,l,q')γ(i,k,l,q')) ≤ D(k,l,q')/N_0.

So S_{kl} ≥ D(k,l,q')/2 > 0. The remaining neighbours are k = o, l = q', and S_{oq'} = Σ_{i∈F_0,i<o}e_iD(i,o,q') ≥ D(q'',o,q')/2 > 0, because α has the type ↑. Since β has the type ↑ and q < q'', we have S_∞ = Σ_{q<i<q'}e_iD(q,i,q') ≥ D(q,q'',q')/2 > 0. So x ∈ 𝒦.

This gives (G1) with the pattern (−1,1,−1,1,…,−1,1,1), and (G2) with the pattern (−1,1,1) and p = 0, where z_m+t(z_{m'}−z_m) = −(1−t)x_{j_m}−tx_{j_{m'}}+x_b+x_c with j_m < j_{m'} < b < c.

*Step 6: the types (∼,↑,↑).* Let q'' be the second largest element of F_0. Let e_{q'} = 1 and Σ_{i<q'}e_i = 0. For q'' < k < l let Φ(k,l) = Σ_{i∈F_0,i<q'}e_iD(i,k,l). We claim:

(A) If e_{q''} ≥ 1 and Φ(o,q') ≥ 0 for some index o between q'' and q', then x ∈ 𝒦.  
(B) If e_{q''} ≤ −1 and Φ(q',o) ≥ 0 for some index o > q', then x ∈ 𝒦.

In both cases we use (7.4) with F = F_0∪{o}. If k, l are neighbours in F with l < q', we get S_{kl} ≥ D(k,l,q')/2 > 0 as in Step 5. [(7.6) is still true, because now αβγ ≥ (1−1/N_0)N_0² ≥ N_0.] In case (A) the remaining neighbours are k = o, l = q', and S_{oq'} = Φ(o,q') ≥ 0; and S_∞ = Σ_{q<i<q'}e_iD(q,i,q') ≥ D(q,q'',q')/2 > 0 because β has the type ↑. In case (B) the remaining neighbours are (q'',q') and (q',o). We have S_{q'o} = Φ(q',o) ≥ 0. In S_{q''q'} = Σ_{i<q''}e_iD(i,q'',q') the sum of the coefficients e_i is −e_{q''} ≥ 1, and |D(i,q'',q')/D(q,q'',q')−1| ≤ 1/(N_0−1) by the type of α. So S_{q''q'} ≥ D(q,q'',q')(1−|F_0|E/(N_0−1)) > 0. Finally S_∞ = Σ_{q<i<o}e_iD(q,i,o) ≥ D(q,q',o)/2 > 0, because q' is the largest index i < o with e_i ≠ 0 and β has the type ↑. This proves (A) and (B).

In order to find coefficients with Φ ≥ 0 we need more information on the dependence of D(i,k,l) on i. By Ramsey's theorem we may assume that one of the following is true for all i < j < k < l:

(+) D(i,k,l) ≤ D(j,k,l);  (−) D(i,k,l) ≥ D(j,k,l).

For h < i < j < k < l let δ = |D(i,k,l)−D(h,k,l)| and δ' = |D(j,k,l)−D(i,k,l)|. Again by Ramsey's theorem we may assume that one of the following is true for all h < i < j < k < l:

(g) δ' ≥ N_0δ;  (s) δ ≥ N_0δ';  (o) δ' < N_0δ and δ < N_0δ'.

But (o) is impossible. For let m = N_0²+2, k = m+1, l = m+2, R_i = D(i,k,l) for i ≤ m, and ρ = |R_2−R_1|. By (o) for the indices 1, 2, m we have |R_m−R_2| < N_0ρ. By (o) for the indices 1, j, j+1 we have |R_{j+1}−R_j| > |R_j−R_1|/N_0 ≥ ρ/N_0 for 2 ≤ j < m, since the sequence R_1,…,R_m is monotone. Summing up we get |R_m−R_2| > (m−2)ρ/N_0 = N_0ρ, a contradiction.

(G1). In case (+) we take the pattern (−1,1,−1,1,…,−1,1,1). So e_{q''} = 1, and Φ(o,q') is a sum of differences D(j,o,q')−D(i,o,q') with i < j, hence ≥ 0, and (A) applies. In case (−) we take the alternating pattern. So e_{q''} = −1, and Φ(q',o) is a sum of differences D(i,q',o)−D(j,q',o) with i < j, hence ≥ 0, and (B) applies.

(G2). Let m < m', i = j_m, j = j_{m'}, so i < j. Let T = n+1. For given indices the set of all t ∈ \*ℝ with z_m+t(z_{m'}−z_m) ∈ 𝒦 is convex. So it is sufficient to consider t = T and t = −T. The coefficients below are bounded by E = n+2, and |F_0| = 4. So N_0 > 8(n+2)+2 > T, and (g) and (s) are true with T instead of N_0.

*(+) and (g):* we take the pattern (−1,1,1) and p = 0. With j < b < c we have z_m+t(z_{m'}−z_m) = −(1−t)x_i−tx_j+x_b+x_c, so q' = c, q'' = b, e_b = 1. For o between b and c let R_h = D(h,o,c). Then Φ(o,c) = (R_b−R_i)−t(R_j−R_i) ≥ (R_b−R_j)−T(R_j−R_i) ≥ 0 by (+) and (g). So (A) applies.

*(+) and (s):* we take the pattern (−1,1,1) and p = 1. With a < i < j < c we have z_m+t(z_{m'}−z_m) = −x_a+(1−t)x_i+tx_j+x_c, so q' = c, q'' = j, e_j = t. For t = T let j < o < c and R_h = D(h,o,c). Then Φ(o,c) = (R_i−R_a)+T(R_j−R_i) ≥ 0, and (A) applies. For t = −T let o > c and R_h = D(h,c,o). Then Φ(c,o) = (R_i−R_a)−T(R_j−R_i) ≥ 0 by (s), and (B) applies.

*(−) and (g):* we take the pattern (1,−1,1) and p = 0. With j < b < c we have z_m+t(z_{m'}−z_m) = (1−t)x_i+tx_j−x_b+x_c, so q' = c, q'' = b, e_b = −1. For o > c let R_h = D(h,c,o). Then Φ(c,o) = (R_i−R_b)−t(R_i−R_j) ≥ (R_j−R_b)−T(R_i−R_j) ≥ 0 by (−) and (g). So (B) applies.

*(−) and (s):* we take the pattern (1,−1,1) and p = 1. With a < i < j < c we have z_m+t(z_{m'}−z_m) = x_a−(1−t)x_i−tx_j+x_c, so q' = c, q'' = j, e_j = −t. For t = T let o > c and R_h = D(h,c,o). Then Φ(c,o) = (R_a−R_i)+T(R_i−R_j) ≥ 0, and (B) applies. For t = −T let j < o < c and R_h = D(h,o,c). Then Φ(o,c) = (R_a−R_i)−T(R_i−R_j) ≥ 0 by (s), and (A) applies.

So in all cases (G1) and (G2) hold. This completes the proof of Lemma G. ∎ (A second derivation of part (b) is in Sections 6.1 to 6.3 of `AUDIT-INTEGER-VALUED-TRANSFORMS-2.md`.)

**7.2 The support of f.**

**Lemma 8.** Let C, H, r ≥ 1 and f be as at the beginning of Section 6, and suppose that ρ(f,y) = 0 for all y ∈ C∩P. Then the set S = {γ ∈ P : f(γ) ≠ 0} is contained in the union of finitely many internal cosets of dimension < r, which are contained in C.

*Proof.* We call points γ_0,…,γ_k ∈ Γ *independent* if the vectors π(γ_1)−π(γ_0),…,π(γ_k)−π(γ_0) are linearly independent over \*ℝ. Suppose that the assertion is false. We choose points λ_1,λ_2,… ∈ S such that any r+1 or fewer of them (with different indices) are independent. This is possible. Indeed, let λ_1,…,λ_k be chosen. For each nonempty set I ⊂ {1,…,k} with at most r elements let W_I be the affine subspace over \*ℝ generated by the points π(λ_i), i ∈ I. Then {γ ∈ C : π(γ) ∈ W_I} is an internal coset of dimension ≤ |I|−1 < r. (For i ∈ I this set is λ_i+{h ∈ H : π(h) ∈ W_I−π(λ_i)} ⊂ C, and W_I−π(λ_i) is a linear space of dimension ≤ |I|−1.) By assumption there is a point λ_{k+1} of S outside these finitely many cosets. If r = 3, d = 3 and Ω = v+𝒦 with a convex cone 𝒦 (case (ii)), we require in addition that any three of the vectors π(λ_j)−v are linearly independent. This is possible in the same way: λ_{k+1} has to be chosen also outside the finitely many sets {γ ∈ C : π(γ) ∈ W}, where W is the affine subspace generated by v and at most two of the points π(λ_i), i ≤ k. They are empty or internal cosets of dimension ≤ 2 < r.

f has finitely many values. So we may assume f(λ_j) = c for all j, where c ≠ 0 is an integer. By Lemma G we may assume that the sequence of the points x_j = π(λ_j) ∈ Ω is good. [In case (ii) let first r ≤ 2. The points x_j belong to π(C), so they are on one line if r = 1, and if r = 2 they are in one plane and no three of them are on one line. If r = 3, then d = 3 and Ω = v+𝒦, and any three of the vectors x_j−v are linearly independent.]

*A weak\* limit.* Let μ be a measure on G with (2.2), and let 𝔮 be a free ultrafilter on {1,2,…}. The functions χ → χ(λ_j) belong to the unit ball of L^∞(|μ|), which is the dual of L¹(|μ|). Let h be the weak\* limit of these functions along 𝔮. So |h| ≤ 1 |μ|-almost everywhere, and we choose h as a Borel function with |h| ≤ 1 everywhere. The functions χ̄(λ_j) converge to h̄. For s ≥ 0 let

c_s = ∫h|h|^{2s}dμ = ∫h^{s+1}h̄^s dμ.

Let (ε_0,…,ε_{2s}) be a sign pattern. We write the product h^{s+1}h̄^s in the order which is given by the pattern: the i-th factor is h if ε_i = 1, and h̄ if ε_i = −1. We replace the factors one after the other, beginning with the first one, by χ(λ_j) or its conjugate. (In each step the product of the other factors and of the density dμ/d|μ| is a bounded function, so it belongs to L¹(|μ|).) We get for every sign pattern

(7.7) c_s = lim_{j_0→𝔮}lim_{j_1→𝔮}…lim_{j_{2s}→𝔮}∫χ(ε_0λ_{j_0}+ε_1λ_{j_1}+…+ε_{2s}λ_{j_{2s}})dμ(χ).

Here the set of all j_0 ≥ j(s) belongs to 𝔮, and for fixed j_0,…,j_{i−1} the set of all j_i > j_{i−1} belongs to 𝔮. So we need only consider j(s) ≤ j_0 < j_1 < … < j_{2s}. We take the pattern from (G1). Then ε_0λ_{j_0}+…+ε_{2s}λ_{j_{2s}} ∈ P, and so the integrals are values of f at points of P. They are integers, and they are bounded by ‖f‖\_𝓑. Hence c_s is an integer for every s, and c_0 = c.

Let κ be the image of the complex measure h dμ under the map |h|²: G → [0,1]. Then ∫t^sdκ(t) = c_s for all s ≥ 0, where t^0 = 1 for all t ∈ [0,1]. For s → ∞ the functions t^s converge on [0,1] to the indicator function of {1}, so c_s → κ({1}) by dominated convergence. Since the c_s are integers, there is s_0 with c_s = κ({1}) for s ≥ s_0. So the measure κ' = κ−κ({1})δ_1 satisfies ∫t^s·t^{s_0}dκ'(t) = 0 for all s ≥ 0, and by the theorem of Weierstrass t^{s_0}dκ'(t) = 0. Hence κ' is concentrated in the point 0. But κ({0}) = ∫\_{h=0}h dμ = 0. So κ = κ({1})δ_1, and all c_s are equal. In particular c_1 = c_0 = c.

Let now n ∈ ℕ, n ≥ 2, and let (ε_0,ε_1,ε_2), p and j'(n) be as in (G2). Then

(7.8) for 𝔮-almost all j_0, for 𝔮-almost all j_1, for 𝔮-almost all j_2 we have ε_0λ_{j_0}+ε_1λ_{j_1}+ε_2λ_{j_2} ∈ P and f(ε_0λ_{j_0}+ε_1λ_{j_1}+ε_2λ_{j_2}) = c.

Indeed, let j_0 ≥ j'(n), j_1 ≥ j_0+n and j_2 ≥ j_1+n. By (G2) with t = 0 the point ε_0λ_{j_0}+ε_1λ_{j_1}+ε_2λ_{j_2} is in P. [We take j_p as the first index of a block of n successive indices. The other two of the three indices are outside this block.] So the integrals in (7.7) for s = 1 and this pattern are, for these j_0, j_1, j_2, values of f at points of P. They are integers, and their iterated limit is c_1 = c. This proves (7.8).

*Many points of S near one point.* We show for every n ≥ 2:

(7.9) There are points z_1,…,z_n ∈ S such that π(z_1)+t(π(z_m)−π(z_1)) ∈ Ω for all m ≤ n and all t ∈ \*ℝ with |t| ≤ n, and such that any r+1 or fewer of these points (with different indices) are independent.

By (7.8) we can choose indices ≥ j'(n) successively as follows. Let first p = 1. We choose a such that for 𝔮-almost all j and for 𝔮-almost all k the point ε_0λ_a+ε_1λ_j+ε_2λ_k is in P and f has the value c there. Then we choose j_1 < … < j_n among these j, with j_1 > a, and then k > j_n such that the points z_m = ε_0λ_a+ε_1λ_{j_m}+ε_2λ_k, m = 1,…,n, are in P and f(z_m) = c. If p = 0, we choose first j_1 < … < j_n, then k > j_n and then l > k such that the points z_m = ε_0λ_{j_m}+ε_1λ_k+ε_2λ_l are in P and f(z_m) = c for all m. If p = 2, we choose first a, then b > a and then j_1 < … < j_n with j_1 > b such that the points z_m = ε_0λ_a+ε_1λ_b+ε_2λ_{j_m} are in P and f(z_m) = c for all m. In all cases z_1,…,z_n ∈ S and z_m−z_{m'} = ε_p(λ_{j_m}−λ_{j_{m'}}). So any r+1 or fewer of the points z_m are independent. The rest of (7.9) is (G2).

*Conclusion.* S is internal, S = Π_𝔭S_ν with S_ν ⊂ P_ν; here ν ∈ ℕ is the index of the ultraproduct. Let X_ν be the set of all natural numbers n ≥ 1 for which S_ν contains points z_1,…,z_n with the properties in (7.9) (with Ω_ν, π_ν and ℝ in place of Ω, π and \*ℝ), and let X = Π_𝔭X_ν ⊂ \*ℕ. For a fixed n ∈ ℕ the properties in (7.9) are first-order properties of (z_1,…,z_n). So by (7.9) and (U1) X contains every natural number n ≥ 2. It also contains 1, because S is not empty. By (U2) it contains an infinite number n = [n_ν]. For 𝔭-almost all ν choose points z_1^{(ν)},…,z_{n_ν}^{(ν)} ∈ S_ν with the properties in (7.9), and let z_k = [z_k^{(ν)}] for k = 1,2,3,… . (The points z_k^{(ν)} exist only for k ≤ n_ν. For fixed k ∈ ℕ this holds for 𝔭-almost all ν, because n is infinite; so z_k is well defined.) Then z_k ∈ S, any r+1 of the points z_k are independent, and π(z_1)+q(π(z_k)−π(z_1)) ∈ Ω for all k ≥ 1 and all q ∈ ℤ. Let y = z_1. So z_k−y ∈ H_y for all k ≥ 1. Since ρ(f,y) = 0, f_y is a finite sum Σ_jm_j1_{x_j+T_j} with subgroups T_j ⊂ H_y of dimension < r. Since f_y(z_k−y) = f(z_k) ≠ 0, every point z_k−y is in one of the finitely many cosets x_j+T_j. So one of these cosets contains r+1 of the points. This is impossible, because these are independent and dim T_j < r. ∎ (A second derivation of the fact that all c_s are equal, without the limit s → ∞, is in Section 6.4 of `AUDIT-INTEGER-VALUED-TRANSFORMS-2.md`.)

## 8. End of the proof of Theorem A

We prove by induction on r:

(8.1) If C is an internal coset of dimension r and f ∈ 𝓑 is internal with values in ℤ, then there are finitely many internal cosets C_j and m_j ∈ ℤ such that 1_Cf = Σ_jm_j1_{C_j} on P.

For C = Γ this is Theorem A'. Let first r = 0, C = x+H. Then π is 0 on H and constant on C. If C∩P = ∅, there is nothing to prove. Otherwise C ⊂ P, and H ⊂ Γ_x. By (3.5) we can apply Lemma 3 to the point x, the group H and the function g(p) = f(x+p)1_H(p). We get g = Σ_jm_j1_{u_j+K_j} on Γ_x with u_j ∈ H and internal subgroups K_j ⊂ H. So 1_Cf = Σ_jm_j1_{x+u_j+K_j} on C, and both sides vanish outside C.

Let r ≥ 1. We may replace f by 1_Cf, which is internal and belongs to 𝓑; so let f = 0 on P∖C. By Lemma 7 there are internal cosets D_j ⊂ C and m_j ∈ ℤ such that f' = f−Σm_j1_{D_j} satisfies ρ(f',y) = 0 for all y ∈ C∩P. By Lemma 8, applied to f', the set {f' ≠ 0} is contained in a union D'\_1∪…∪D'\_k of internal cosets of dimension < r. For I ⊂ {1,…,k}, I ≠ ∅, let D'\_I be the intersection of the D'\_i, i ∈ I. It is empty or an internal coset of dimension < r. We have

f' = Σ_{I≠∅}(−1)^{|I|+1}1_{D'\_I}f' on P,

and by the induction hypothesis every term on the right side is a finite sum of the required form. This proves (8.1), Theorem A' and Theorem A. ∎

---

Next part: [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-2.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-2.md) (Sections 9 to 11).
