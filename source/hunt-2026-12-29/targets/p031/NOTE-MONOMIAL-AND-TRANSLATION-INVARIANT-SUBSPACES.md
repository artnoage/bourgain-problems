*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). The text treats two kinds of complemented subspaces that the first two texts on P031 do not treat: subspaces of A(B_2) that are spanned by monomials of one degree, and translation invariant subspaces of C(G). It uses a theorem and some lemmas of the second text, which were audited there. Two AI agents read an earlier version, and another one compared it with the literature; their findings are carried out, and their reports are not published. Then two AI agents, who had no part in writing the text, audited it in a hostile way, each of them a part: Sections 1, 2, 3, 7 and 8, and the proposed text for the sheet of the problem (`AUDIT-MONOMIAL-SUBSPACES-1.md`) and Sections 4, 5 and 6 (`AUDIT-MONOMIAL-SUBSPACES-2.md`). The verdicts are VALID WITH MINOR FIXES for the first part and VALID for the second. Neither auditor found an error or a gap in a proof. Their findings are carried out in this version, except a remark that needs no change and one additional reference; for the longer arguments there are lines that point to the reports. The changes are: in the introduction, what the second text contains on these spaces, and the words "up to constants that do not depend on k"; half sentences in the Remarks (2) and (3), in the proof of Lemma 6, in (5.2) and in (6.4); a sentence after (6.1); a sentence on known cases of the P_λ problem in Section 6; and additions on [Bo89] in Section 8. The reports also contain second derivations of single steps: Lemma 4 without an ultraproduct (Section 4 of the first report), and (6.1) without (5.1), (5.2) and [JS] (Section 3.2 of the second report). There is no independent second proof. The text is not refereed, and no human has checked it. sha256 of the audited version: 5e94ee8a833ae317cb65ca341d0643c9fbcf6215c39be4cbd415c68a6216fb84.*

*Added on 31 December 2026: the paper [`papers/p031-translation-invariant-complemented-subspaces.pdf`](../../../../papers/p031-translation-invariant-complemented-subspaces.pdf) contains the results of this text with complete proofs. In place of the theorems of the second text it uses a weaker theorem with a short proof, which is sufficient here. Two AI agents audited the paper (`AUDIT-PAPER-TRANSLATION-INVARIANT-SUBSPACES-1.md` and `-2.md`). It is not refereed, and no human has checked it.*

# Monomial subspaces of A(B_2), and translation invariant subspaces of C(G)

This is the third text on Problem P031 (J. Bourgain, *New Banach space properties of certain spaces of analytic functions*, Proc. Int. Congr. Math. Warszawa 1983, p. 947). The problem is a programme and not a single question.

**What is new.** The first two texts on this problem, [V1] ([`NOTE-INVARIANT-COMPLEMENTED-SUBSPACES.md`](NOTE-INVARIANT-COMPLEMENTED-SUBSPACES.md)) and [V2] ([`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md), in three files), treat subspaces of the algebras A(Ω) and H^∞(Ω), Ω a product of balls, that are invariant under all unitary maps of the single balls. This text treats subspaces of A(B_2) that are invariant only under the torus, that is, under the maps (z_1,z_2) → (e^{it_1}z_1,e^{it_2}z_2). Finite-dimensional subspaces of this kind are spanned by monomials. For monomials of one degree k the complemented ones are described completely, up to constants that do not depend on k:

* If the span E_Λ of the monomials z_1^jz_2^{k−j}, j ∈ Λ ⊂ {0,…,k}, is M-complemented in A(B_2), then the indicator function 1_Λ is a signed sum of at most s(M) indicator functions of residue classes and points, up to a set of exceptions which has at most z(M) points in every window of length about √(j(k−j)/k) around j. Conversely, for all such Λ the space E_Λ is complemented with a constant that depends only on s and z.
* E_Λ is then λ(M)-isomorphic to ℓ_∞^n, n = |Λ|. The constants do not depend on k and Λ. This is a special case of the finite-dimensional P_λ problem (see Section 6), because the space of all homogeneous polynomials of degree k is 2-complemented in C(∂B_2) by a theorem of J. Ryll and P. Wojtaszczyk [RW].

For Λ = {0,…,k} the second statement is the theorem of J. Bourgain [Bo89] that the space of all homogeneous polynomials of degree k on B_2 is uniformly isomorphic to ℓ_∞^{k+1}. The proof below contains a direct proof of this case with an explicit isomorphism (Lemma 6). The windows occur already in [Bo89]. The first statement has the same form as a theorem of I. Klemes [Kl] on the idempotent multipliers of H¹(𝕋). On these spaces [V2] contains only the remark 12.6: by a theorem of Bourgain (Studia Math. 72 (1982), 285–289, Theorem 1) every M-complemented E_Λ contains a subspace F with dim F ≥ c(M)n and d(F,ℓ_∞^{dim F}) ≤ 1/c(M). (Here d is the Banach–Mazur distance.) For sets Λ ≠ {0,…,k} a literature check by another AI agent found no description of the complemented spaces E_Λ and no result on their isomorphic type.

Section 6 answers a question which M. Zippin stated as an open problem in the Handbook of the Geometry of Banach Spaces in 2003 ([Zi], Problem 2.15). It is the translation invariant case of the P_λ problem, for finite abelian groups. Theorem G: every n-dimensional translation invariant M-complemented subspace of a space C(G), G a compact abelian group, is λ(M)-isomorphic to ℓ_∞^n, for complex and for real scalars. The proof is short. It combines the quantitative idempotent theorem of Green and Sanders (2008) with the cancellation that is also used for Theorem F. The literature check found no earlier answer.

*Not settled:* torus invariant complemented subspaces of A(B_2) with monomials of many degrees (Section 7), and monomial subspaces for the balls B_m, m ≥ 3.

From [V2] the following is used: Theorem A(i) for the group ℤ and intervals, the estimate (10.2), Lemma 9 and Lemma 12. (Theorem G uses only the last two.) Theorem A(i) is a quantitative theorem on integer-valued Fourier–Stieltjes transforms. For intervals in ℤ the text of [V2] is needed, because the theorems of Green, Sanders and Carenini concern the whole group.

## 1. Results

**Notation.** Let k ≥ 1, and let H_k be the space of the polynomials f(z) = Σ_{0≤j≤k}a_jz_1^jz_2^{k−j} with the norm ‖f‖ = max{|f(z)| : |z_1|²+|z_2|² = 1}. This is the norm of A(B_2) and of H^∞(B_2). For a set Λ ⊂ {0,…,k} let E_Λ ⊂ H_k be the span of the monomials z_1^jz_2^{k−j}, j ∈ Λ, and let P_Λ be the projection of H_k onto E_Λ which maps z_1^jz_2^{k−j} to 0 for j ∉ Λ. For x ∈ [0,k] let

ω(x) = 2√(x(k−x)/k), J_a(x) = [x−aω(x),x+aω(x)] (a > 0).

So ω(x) ≤ √k, with equality for x = k/2, and near the ends ω(x) is about 2√x or 2√(k−x). A *residue class* is a set r+qℤ with q ≥ 1. A coset in ℤ is a residue class or a set with one point. As in [V2], a closed subspace E of X is M-complemented if there is a projection of X onto E of norm ≤ M, two spaces are λ-isomorphic if there is an isomorphism u with ‖u‖‖u^{−1}‖ ≤ λ, and direct sums carry the maximum norm.

**Theorem F.** For every M ≥ 1 there are natural numbers s, z and a number λ < ∞ with the following properties. Let k ≥ 1, let Λ ⊂ {0,…,k} have n ≥ 1 elements, and suppose that E_Λ is M-complemented in H_k, or in A(B_2), or in H^∞(B_2). Then:

(a) There are at most s cosets D_i in ℤ and signs ε_i ∈ {1,−1} such that for every x ∈ [0,k]

(1.1) |{j ∈ {0,…,k}∩J_1(x) : 1_Λ(j) ≠ Σ_iε_i1_{D_i}(j)}| ≤ z.

(b) E_Λ is λ-isomorphic to ℓ_∞^n.

Conversely, if (1.1) holds for some s, z ≥ 1, some cosets D_1,…,D_t with 0 ≤ t ≤ s, some signs ε_i and all x ∈ [0,k], then ‖P_Λ‖ ≤ Csz with an absolute constant C.

*Remarks.* (1) The projection f → f_k, f_k the k-homogeneous part of f, has norm ≤ 1 in A(B_2) and in H^∞(B_2). So E_Λ is M-complemented in one of these spaces if and only if it is M-complemented in H_k. (2) The exceptional set in (1.1) is necessary: by the last part of the theorem every set Λ with at most z points in every interval J_1(x) gives a projection of norm ≤ Cz. For example Λ = {j² : 0 ≤ j ≤ √k} is such a set with an absolute constant z, because ω(x) ≤ 2√x, and so every interval J_1(x) contains at most three squares. [If x ≥ 4 and j² ∈ J_1(x), then √x−2 ≤ j < √x+1. If x < 4 and j² ∈ J_1(x), then j² < 8.] For this set and k → ∞ the function 1_Λ is not a signed sum of a bounded number of indicator functions of cosets on {0,…,k}: otherwise a weak\* limit of measures would be a measure on 𝕋 whose transform is on ℕ the indicator function of the set of the squares, and this contradicts a theorem of Helson ([V2], Section 1); an argument without this theorem is in finding 7 of `AUDIT-MONOMIAL-SUBSPACES-1.md`. (3) The proof gives no explicit value of s, z and λ; with the second derivation of Lemma 4 in Section 4 of the same report the number z in (a) is explicit in terms of s = L(CM,2), where C is from Lemma 3(a) and L from Theorem A(i) of [V2].

**Corollary.** Let E be a finite-dimensional subspace of A(B_2) or of H^∞(B_2) which is M-complemented and invariant under all maps (z_1,z_2) → (e^{it_1}z_1,e^{it_2}z_2). Then for every k with E∩H_k ≠ {0} the space E∩H_k is λ(M)-isomorphic to ℓ_∞^m, m = dim(E∩H_k).

*Proof.* E is spanned by monomials. [For f ∈ E the function (2π)^{−2}∫f(e^{it_1}z_1,e^{it_2}z_2)e^{−i(a_1t_1+a_2t_2)}dt is the term c_az^a of the power series of f. It is in E, because E is finite-dimensional, hence closed for the pointwise convergence. Since dim E < ∞, only finitely many monomials z^a are in E, and f is the sum of its terms.] Let P be a projection of norm ≤ M onto E. We average P over the torus, that is, we take the mean value of f → P(f∘ϱ)∘ϱ^{−1} over all maps ϱ of the torus, for f in the space H_k. (H_k is invariant and finite-dimensional.) This gives an operator P_0 on H_k of norm ≤ M with values in E which commutes with the torus. So P_0 maps every monomial to a multiple of itself, and it is the identity on E∩H_k. Hence P_0 = P_Λ with Λ = {j : z_1^jz_2^{k−j} ∈ E}, and E∩H_k = E_Λ. For k = 0 the assertion is trivial, and for k ≥ 1 Theorem F(b) applies. ∎ [For closed torus invariant M-complemented subspaces E of A(B_2) of infinite dimension the assertion is also true, with the same proof. (The first step is applied to E∩H_k, which is torus invariant and has finite dimension.) The mean value exists because the functions in A(B_2) are uniformly continuous on the closed ball. P_0 maps H_k into E and commutes with the torus, so it maps every monomial in H_k to a multiple of itself.]

In the same way we see: if E_Λ is M-complemented in H_k, then ‖P_Λ‖ ≤ M. We shall use this from now on.

## 2. The monomials on the sphere, and smooth multipliers

C denotes absolute constants, not always the same. Constants C(a), C(M),… depend only on the numbers in the brackets.

**2.1.** For j ∈ {0,…,k} let e_j = z_1^jz_2^{k−j}/‖z_1^jz_2^{k−j}‖. For x ∈ [0,k] and 0 < u < k let

(2.1) G(x,u) = (u/x)^{x/2}((k−u)/(k−x))^{(k−x)/2}, G(0,u) = ((k−u)/k)^{k/2}, G(k,u) = (u/k)^{k/2}.

On the sphere we write |z_1|² = u/k, |z_2|² = (k−u)/k. The function |z_1^jz_2^{k−j}| has its maximum on the sphere at u = j, so |e_j(z)| = G(j,u). Let f = Σ_jb_je_j and

f_u(t) = Σ_{0≤j≤k}b_jG(j,u)e^{ijt} (0 < u < k, t ∈ ℝ).

For z_1 = √(u/k)e^{iα}, z_2 = √((k−u)/k)e^{iβ} we have f(z) = e^{ikβ}f_u(α−β). Therefore

(2.2) ‖f‖ = sup_{0<u<k}‖f_u‖\_∞, and |b_j| ≤ ‖f‖ for all j.

[|b_jG(j,u)| ≤ ‖f_u‖\_∞, and G(j,j) = 1 for 0 < j < k; for j = 0 and j = k let u → 0 and u → k.]

Let τ(x) = √k·arcsin√(x/k) for x ∈ [0,k]. This is an increasing map onto [0,T], T = (π/2)√k. For τ = τ(x) we have x = k sin²(τ/√k), dx/dτ = √k sin(2τ/√k) = ω(x). So as a function of τ ∈ [0,T]

(2.3) ω is concave, vanishes at 0 and T, increases up to the maximum √k at the middle of [0,T] and then decreases, and |dω/dτ| ≤ 2.

**Lemma 1.** Let x ∈ [0,k] and u, v ∈ (0,k). Then  
(a) exp(−2(x−u)²/ω(u)²) ≤ G(x,u) ≤ exp(−(τ(x)−τ(u))²/2). In particular |τ(x)−τ(u)| ≤ 2|x−u|/ω(u).  
(b) G(x,v) = G(x,u)e^{A+Bx} with real numbers A, B that do not depend on x.  
(c) The function h(x) = −log G(x,u) satisfies h(u) = h'(u) = 0 and h''(x) = 2/ω(x)² for 0 < x < k.

*Proof.* Let p = x/k and q = u/k. (a) By the inequality between the weighted geometric and arithmetic mean

G(x,u)^{1/k} = (√(q/p))^p(√((1−q)/(1−p)))^{1−p} ≤ √(pq)+√((1−p)(1−q)) = cos((τ(x)−τ(u))/√k),

and cos s ≤ e^{−s²/2} for |s| ≤ π/2. This gives the upper estimate; for p ∈ {0,1} it is the same with one factor. On the other hand log s ≤ s−1 gives

−log G(x,u) = (k/2)(p log(p/q)+(1−p)log((1−p)/(1−q))) ≤ (k/2)(p(p−q)/q+(1−p)(q−p)/(1−q)) = (k/2)(p−q)²/(q(1−q)) = 2(x−u)²/ω(u)².

The two estimates together give the last assertion. (b) and (c) follow from (2.1): G(x,v)/G(x,u) = (v/u)^{x/2}((k−v)/(k−u))^{(k−x)/2}, h'(x) = ½log(x/u)−½log((k−x)/(k−u)), and h''(x) = 1/(2x)+1/(2(k−x)) = k/(2x(k−x)). ∎

**Lemma 2.** For every a ≥ 1 there is C(a) with the following property. Let 0 < u < k and ω(u) ≥ 8a. Then J_{2a}(u) ⊂ [0,k], and ω(x) ≥ ω(u)/2 for x ∈ J_a(u). Let φ: ℝ → ℂ be a function of class C² which vanishes outside J_a(u), with |φ| ≤ 1 and |φ''| ≤ ω(u)^{−2}. Let 0 < v < k and

ψ_1(x) = φ(x)/G(x,u), ψ_2(x) = φ(x)G(x,v) for x ∈ J_a(u), ψ_1 = ψ_2 = 0 outside J_a(u).

Then ψ_1 and ψ_2 are functions of class C², and

(2.4) |ψ_1| ≤ C(a), |ψ_1''| ≤ C(a)ω(u)^{−2}, |ψ_2| ≤ C(a)E, |ψ_2''| ≤ C(a)Eω(u)^{−2}, where E = exp(−(τ(u)−τ(v))²/4).

*Proof.* We write ω = ω(u). From 8a ≤ ω ≤ 2√u we get √u ≥ 4a and 2aω ≤ 4a√u ≤ u. In the same way 2aω ≤ k−u. So J_{2a}(u) ⊂ [0,k]. For x ∈ J_a(u) we get x ≥ u/2 and k−x ≥ (k−u)/2, so ω(x) ≥ ω/2. Let h be as in Lemma 1(c). On J_a(u) we have 0 ≤ h'' ≤ 8/ω², |h'| ≤ 8a/ω and 0 ≤ h ≤ 4a². Since φ' vanishes at the ends of J_a(u), |φ'| ≤ 2a/ω. Now ψ_1 = φe^h, and

(φe^{±h})'' = e^{±h}(φ''±2φ'h'±φh''+φh'²).

So φe^h and φe^{−h} are bounded by e^{4a²}, and their second derivatives by C(a)ω^{−2}. This proves the assertion for ψ_1. (φ and its derivatives φ', φ'' vanish at the ends of J_a(u), which are interior points of [0,k]. So the extensions by 0 are of class C².)

By Lemma 1(b) ψ_2 = φe^{−h}w with w(x) = e^{A+Bx} = G(x,v)/G(x,u). For x ∈ J_{2a}(u) Lemma 1(a) gives |τ(x)−τ(u)| ≤ 4a and w(x) ≤ e^{8a²}exp(−(τ(x)−τ(v))²/2). Since (τ(u)−τ(v))² ≤ 2(τ(x)−τ(v))²+32a², we get w ≤ e^{16a²}E on J_{2a}(u). Let x ∈ J_a(u). The point x' = x+aω, if B ≥ 0, and x' = x−aω, if B < 0, is in J_{2a}(u), and w(x)e^{|B|aω} = w(x') ≤ e^{16a²}E. So on J_a(u)

w ≤ e^{16a²}E, |w'| = |B|w ≤ e^{16a²}E/(aω), |w''| = B²w ≤ e^{16a²}E/(aω)²,

because se^{−s} ≤ 1 and s²e^{−s} ≤ 1 for s ≥ 0. With the estimates for φe^{−h} (and for its first derivative, which is ≤ C(a)/ω) we get (2.4) for ψ_2. ∎

We use the estimate (10.2) of [V2]: *Let A ≥ 1, C_1 ≥ 1 and let b: ℝ → ℂ be a function of class C² with support in an interval of length C_1A and |b| ≤ C_1, |b''| ≤ C_1A^{−2}. Then |Σ_{j∈ℤ}b(j)e^{ijt}| ≤ C_2A(1+A²|t|²)^{−1}, where |t| is the distance of t from 2πℤ and C_2 depends only on C_1. So the operator Σc_je^{ijt} → Σb(j)c_je^{ijt} has norm ≤ C_3(C_1) on the space of the trigonometric polynomials with the supremum norm.* [The first factor A comes from the number of the terms; for the second one we multiply twice by 1−e^{it}.]

**Lemma 3.** (a) If ‖P_Λ‖ ≤ M, 0 < u < k and ω(u) ≥ 16, then J_1(u) ⊂ [0,k], and there is a complex measure μ on 𝕋 with ‖μ‖ ≤ CM and μ̂(j) = 1_Λ(j) for all integers j ∈ J_1(u).  
(b) Let a, u, φ be as in Lemma 2. Then ‖Σ_jφ(j)b_je^{ijt}‖\_∞ ≤ C(a)‖f‖ for f = Σ_jb_je_j ∈ H_k.

*Proof.* (b) Σ_jφ(j)b_je^{ijt} arises from f_u by the multiplier ψ_1, and ‖f_u‖\_∞ ≤ ‖f‖. So the assertion follows from Lemma 2 and (10.2) with A = ω(u).

(a) Let χ: ℝ → [0,1] be a fixed function of class C² with χ = 1 on [−1,1] and χ = 0 outside [−2,2], let c ∈ (0,1] be a constant with c|χ''| ≤ 1, and φ(x) = cχ((x−u)/ω(u)). This φ satisfies the assumptions of Lemma 2 with a = 2. Let p(t) = Σ_jc_je^{ijt} be a trigonometric polynomial, ‖p‖\_∞ ≤ 1, and f = Σ_jφ(j)c_je_j. (φ(j) = 0 for j ∉ {0,…,k}.) For 0 < v < k the function f_v arises from p by the multiplier ψ_2. So ‖f_v‖\_∞ ≤ C by Lemma 2 and (10.2), and ‖f‖ ≤ C. Hence ‖P_Λf‖ ≤ CM. By (b), applied to P_Λf,

‖Σ_j1_Λ(j)φ(j)²c_je^{ijt}‖\_∞ ≤ CM.

This is true for all p with ‖p‖\_∞ ≤ 1. Therefore the functional p → c^{−2}Σ_j1_Λ(j)φ(j)²c_j has norm ≤ CM on the space of trigonometric polynomials with the supremum norm. By the theorems of Hahn–Banach and Riesz it is given by a measure of norm ≤ CM. Its image μ under t → −t satisfies μ̂(j) = c^{−2}1_Λ(j)φ(j)² for all j ∈ ℤ, and this is 1_Λ(j) for j ∈ J_1(u). ∎

## 3. Proof of Theorem F(a)

In a single window J_1(u) with ω(u) ≥ 16 Lemma 3(a) and Theorem A(i) of [V2] give the structure of Λ. (We apply this theorem with the group ℤ, π(j) = j and the interval Ω = J_1(u), which is an intersection of two half-lines.) With L = L(CM,2) we have:

(3.1) *If ‖P_Λ‖ ≤ M and ω(u) ≥ 16, then there are t ≤ L cosets C_i in ℤ and signs ε_i such that 1_Λ = Σ_{i≤t}ε_i1_{C_i} on J_1(u)∩ℤ.*

We have to show that the cosets for different windows fit together. We shall see that one can take for all windows the cosets that belong to the window in the middle, u = k/2. The reason is the following. In a window only cosets with small moduli have many points. Such a coset changes the density of Λ on suitable arithmetic progressions. These densities are, up to small errors, sums of a bounded number of terms ±1/t with t ∈ ℕ. Such sums form a closed countable set of rational numbers, and the densities change only a little if we move the progression by one step. So they are constant up to small errors.

We carry this out with an ultraproduct. The notations are as in [V2], Section 2.4. Suppose that for some M there are no s, z as in Theorem F(a). Then for every n ∈ ℕ there are k_n ≥ 1 and Λ_n ⊂ {0,…,k_n} with ‖P_{Λ_n}‖ ≤ M and the following property: for every choice of at most n cosets D_i and signs ε_i there is an x ∈ [0,k_n] for which (1.1), with Λ_n, k_n and z = n, is false. We fix a free ultrafilter 𝔭 on ℕ. Let k = [k_n] ∈ \*ℕ, Λ = Π_𝔭Λ_n ⊂ {0,…,k}. The function ω and the intervals J_1(u) are now defined for elements of \*ℝ. *Finite* means finite in the usual sense. We write α ≈ β if α−β is infinitesimal. An internal coset in \*ℤ is a set r+q\*ℤ with q ∈ \*ℕ; for q = 0 it has one point. By (3.1) and the theorem of Łoś:

(3.2) *For every u ∈ \*ℝ with 0 < u < k and ω(u) ≥ 16 there are finitely many (at most L) internal cosets C_i in \*ℤ and signs ε_i such that 1_Λ = Σ_iε_i1_{C_i} on J_1(u)∩\*ℤ.*

k is infinite; otherwise k_n would be constant for 𝔭-almost all n, and (1.1) would be true for them without any coset and with z = k+1.

**Densities.** For r ∈ \*ℤ and N, Q ∈ \*ℕ∖{0} let A(r,Q,N) be the number of all i ∈ {0,…,N−1} with r+iQ ∈ Λ, divided by N. The set {r+iQ : 0 ≤ i < N} is called a block. Let N be infinite, and let C = r'+q\*ℤ be an internal coset. The set {i ∈ \*ℤ : r+iQ ∈ C} is empty, or it has one element (if q = 0), or it is a residue class modulo q/gcd(q,Q). So

(3.3) *the number of the i ∈ {0,…,N−1} with r+iQ ∈ C, divided by N, is ≈ 0 if q = 0 or q/gcd(q,Q) is infinite, and it is ≈ 0 or ≈ 1/t if q/gcd(q,Q) = t is finite.*

(3.4) *Let N be infinite. If a block {r+iQ : 0 ≤ i < N} is contained in a window J_1(u) with ω(u) ≥ 16, then the standard part of A(r,Q,N) is a rational number.* This follows from (3.2) and (3.3).

(3.5) *Let N be infinite, r_1, r_2 ∈ \*ℤ, r_1 ≡ r_2 mod Q, and suppose that for every r ≡ r_1 mod Q with r_1 ≤ r ≤ r_2 or r_2 ≤ r ≤ r_1 the block {r+iQ : 0 ≤ i < N} is contained in a window J_1(u) with ω(u) ≥ 16 (u may depend on r). Then A(r_1,Q,N) ≈ A(r_2,Q,N).* Indeed, |A(r+Q,Q,N)−A(r,Q,N)| ≤ 1/N. If the assertion is not true, there is an irrational number ξ strictly between the standard parts of A(r_1,Q,N) and A(r_2,Q,N). We go from r_1 to r_2 in steps of length Q. Among the points r on this way there is a first one for which A(r,Q,N)−ξ does not have the sign of A(r_1,Q,N)−ξ. For this r we have |A(r,Q,N)−ξ| ≤ 1/N. So the standard part is ξ, in contradiction to (3.4).

**The function d.** The middle window u = k/2 has ω(k/2) = √k, which is infinite. By (3.2) there are finitely many internal cosets C_i = r_i+q_i\*ℤ and signs ε_i with 1_Λ = Σ_iε_i1_{C_i} on J_1(k/2)∩\*ℤ. Let d = Σ_iε_i1_{C_i}, a function on \*ℤ.

**Lemma 4.** For every u ∈ \*ℝ with 0 < u < k the set {j ∈ J_1(u)∩{0,…,k} : 1_Λ(j) ≠ d(j)} is finite.

*Proof.* If ω(u) is finite, then J_1(u)∩\*ℤ is finite. So let ω(u) be infinite. By (3.2) there are finitely many internal cosets C'\_i = r'\_i+q'\_i\*ℤ and signs ε'\_i with 1_Λ = Σ_iε'\_i1_{C'\_i} on J_1(u)∩\*ℤ. We call an internal coset r+q\*ℤ *dense* if q ≥ 1 and ω(u)/q is infinite. If C is not dense, then C∩J_1(u) is finite. So it suffices to show that the function

e = Σ_{C'\_i dense}ε'\_i1_{C'\_i}−Σ_{C_i dense}ε_i1_{C_i}

is 0 on \*ℤ. Suppose e ≠ 0. Two moduli q, q' ≥ 1 are called commensurable if q/gcd(q,q') and q'/gcd(q,q') are finite, that is, if q/q' is a quotient of two finite natural numbers ≥ 1. This is an equivalence relation. For a class 𝔥 of moduli let e_𝔥 be the partial sum of e over the terms with a modulus in 𝔥. So e = Σ_𝔥e_𝔥, a finite sum. Among the terms of e whose class 𝔥 satisfies e_𝔥 ≠ 0 we choose one with the smallest modulus q_0. Let 𝔥 be its class.

*Choice of Q.* Let Q be the least common multiple of q_0 and of all moduli q of the cosets C_i and C'\_i (dense or not) with q ≥ 1 and q/gcd(q,q_0) finite. This is a multiple of q_0 by a finite number, because the least common multiple of q and q_0 is q_0·q/gcd(q,q_0). In particular ω(u)/Q is infinite. For all cosets C_i, C'\_i with modulus q ≥ 1 we have

(3.6) *either q divides Q, or q/gcd(q,Q) is infinite.*

[Let q/gcd(q,Q) be finite and Q = tq_0 with a finite number t. Since gcd(q,tq_0) ≤ t·gcd(q,q_0), also q/gcd(q,q_0) is finite, and so q divides Q.] A coset whose modulus divides Q is dense, and the function 1_C is constant on the cosets of Q\*ℤ.

Let e' be the sum of those terms in the definition of e for which the modulus divides Q. We show e' = e_𝔥. A dense coset of the class 𝔥 has a modulus q with q/gcd(q,q_0) finite, so q divides Q. Conversely let q be the modulus of a term of e', and let 𝔥' be its class. If Q/q is finite, then q is commensurable with Q and with q_0, so 𝔥' = 𝔥. If Q/q is infinite, then q_0/q is infinite, and the same is true for all terms of e in the class 𝔥', because their moduli differ from q by a factor which is a quotient of two finite numbers. So their moduli are smaller than q_0, and by the choice of q_0 we have e_{𝔥'} = 0. Moreover all terms of e in the class 𝔥' are terms of e': if q'' is another modulus in 𝔥', then q''/gcd(q'',q) is finite and gcd(q'',q) ≤ gcd(q'',Q), so q'' divides Q by (3.6). Hence e' is the sum of e_𝔥 and of some functions e_{𝔥'} = 0. So e' = e_𝔥 ≠ 0, and there is r ∈ \*ℤ with e'(r) = m ≠ 0.

*Comparison of two densities.* Let N be infinite such that NQ/ω(u) is infinitesimal; for example N = ⌊√(ω(u)/Q)⌋. Let r_1 be the smallest element of r+Q\*ℤ with r_1 ≥ u, and r_2 the smallest element of r+Q\*ℤ with r_2 ≥ k/2. The two blocks {r_1+iQ : 0 ≤ i < N} and {r_2+iQ : 0 ≤ i < N} are in J_1(u) and in J_1(k/2), because NQ ≤ ω(u) ≤ ω(k/2). So (3.2), (3.3) and (3.6) give

A(r_1,Q,N) ≈ Σε'\_i1_{C'\_i}(r), A(r_2,Q,N) ≈ Σε_i1_{C_i}(r),

where the first sum is over all i such that the modulus of C'\_i divides Q, and the second sum is over all i such that the modulus of C_i divides Q. The difference of the two sums is e'(r) = m. So A(r_1,Q,N) and A(r_2,Q,N) are not infinitely close to each other.

On the other hand, we can apply (3.5). Let r\* be a point between r_1 and r_2 with r\* ≡ r mod Q. Then r\* is between u and k/2, or it is in one of the intervals [u,u+Q], [k/2,k/2+Q]. In the first case ω(r\*) ≥ ω(u), because ω increases on [0,k/2] and decreases on [k/2,k]. In the other cases r\* is in J_1(u) or in J_1(k/2), and Lemma 2 with a = 1 gives ω(r\*) ≥ ω(u)/2. So in all cases NQ ≤ ω(u)/2 ≤ ω(r\*), and the block {r\*+iQ : 0 ≤ i < N} is contained in J_1(r\*). By (3.5) A(r_1,Q,N) ≈ A(r_2,Q,N). This is a contradiction. So e = 0. ∎

**End of the proof of (a).** The function which maps u ∈ \*ℝ, 0 < u < k, to the number of elements of the set in Lemma 4 is internal, and its values are in {0,…,k+1}. So it has a greatest value z_0, and by Lemma 4 z_0 is finite. For u ∈ {0,k} the set J_1(u) has only one point. Let d = Σ_{i≤t}ε_i1_{C_i} with t ≤ L and C_i = Π_𝔭C_{i,n}. By the theorem of Łoś, (1.1) is true for 𝔭-almost all n for the set Λ_n, for all x ∈ [0,k_n], with the t cosets C_{i,n} and with z = max(z_0,1). For n ≥ max(L,z_0,1) this contradicts the choice of Λ_n. ∎

## 4. Sparse sets and residue classes

**4.1 Sparse sets.** A set S ⊂ {0,…,k} is called *z-sparse* if every interval of length 1 contains at most z of the numbers τ(j), j ∈ S.

(4.1) *If S ⊂ {0,…,k} has at most z points in every interval J_1(x), x ∈ [0,k], then S is max(z,2)-sparse.* Let I be an interval of length ≤ 1 in [0,T] with the centre τ(u). By (2.3) ω ≤ ω(u)+1 on I (more exactly, for all x with τ(x) ∈ I). So for these x we have |x−u| ≤ (ω(u)+1)/2. If ω(u) ≥ 1, then x ∈ J_1(u). If ω(u) < 1, these x form an interval of length < 2, which contains at most two integers.

**Lemma 5.** If S is z-sparse, then Σ_{j∈S}G(j,u) ≤ Cz for all u ∈ (0,k). For all complex numbers b_j

max_{j∈S}|b_j| ≤ ‖Σ_{j∈S}b_je_j‖ ≤ Cz max_{j∈S}|b_j|.

So ‖P_S‖ ≤ Cz, and E_S is Cz-isomorphic to ℓ_∞^{|S|}.

*Proof.* By Lemma 1(a) G(j,u) ≤ exp(−(τ(j)−τ(u))²/2). For every i ∈ ℤ there are at most z points j ∈ S with i ≤ τ(j)−τ(u) < i+1. This gives the first assertion. The second one follows with (2.2). ∎

*Proof of the last part of Theorem F.* Let (1.1) be true, and let Z be the set of all j ∈ {0,…,k} with 1_Λ(j) ≠ d(j), where d = Σ_{i≤t}ε_i1_{D_i}, t ≤ s. By (4.1) Z is max(z,2)-sparse. For a residue class D = r+qℤ

(4.2) P_{D∩{0,…,k}}f(z_1,z_2) = q^{−1}Σ_{0≤l<q}e^{−2πirl/q}f(e^{2πil/q}z_1,z_2),

so this projection has norm ≤ 1. If D has only one point, the same is true by (2.2). For f = Σb_je_j we have P_Λf = Σ_iε_iP_{D_i∩{0,…,k}}f+Σ_{j∈Z}(1_Λ(j)−d(j))b_je_j, and |1_Λ−d| ≤ s+1. So ‖P_Λ‖ ≤ s+C(s+1)max(z,2) by Lemma 5. ∎

**4.2 Residue classes.** The next lemma contains Bourgain's theorem that H_k is C-isomorphic to ℓ_∞^{k+1}; this is the case q = 1. For the Bargmann–Fock space an explicit unconditional basis of a similar kind was found by K. Gröchenig and D. Walnut [GW].

**Lemma 6.** Let D = {j ∈ {0,…,k} : j ≡ a mod q} be not empty. Then E_D is C-isomorphic to ℓ_∞^{|D|}.

*Proof.* We may assume 0 ≤ a < q. Let N = |D|, so D = {a+qν : 0 ≤ ν < N}. For ν ∈ {0,…,N−1} we write τ_ν = τ(a+qν).

*Step 1: blocks.* An integer ι ≥ 0 is called good if [ι,ι+1] ⊂ [0,T] and ω ≥ 16q on this interval (ω as a function of τ). Since ω is concave, the good numbers are consecutive integers ι_1,…,ι_2 (perhaps there are none). For a good ι let ω_ι be the minimum of ω on [ι,ι+1], and let 𝒥_ι be the set of all ν with ι ≤ τ_ν < ι+1. The interval {x : ι ≤ τ(x) < ι+1} has a length between ω_ι and ω_ι+2 by (2.3). So

(4.3) ω_ι/q−1 ≤ |𝒥_ι| ≤ ω_ι/q+3, and |ω_ι−ω_{ι'}| ≤ 2 for good ι, ι' = ι+1.

So |𝒥_ι| ≥ 15, and the numbers q|𝒥_ι|, ω_ι and ω_{ι±1} (if ι±1 is good) are comparable. We divide {0,…,N−1} into the sets 𝒥_ι for all good ι and into one-point sets {ν} for all other ν. These sets are called blocks. We number them from the left to the right; let them be {c_ϱ,…,c_{ϱ+1}−1}, 1 ≤ ϱ ≤ R, with 0 = c_1 < c_2 < … < c_{R+1} = N. Let m_ϱ = c_{ϱ+1}−c_ϱ and κ_ϱ = c_ϱ−1/2. The blocks 𝒥_ι, ι good, are called good blocks. The good blocks except the first and the last one of them are called inner blocks; all other blocks are called outer blocks.

(4.4) *If the block ϱ is the first or the last good block, then m_ϱ ≤ 21. We have ω ≤ 18q on [0,ι_1] and on [ι_2+1,T]. If there are no good numbers, then ω ≤ 18q on [0,T].*

Indeed, ι_1 ≥ 1, because ω vanishes at τ = 0. Since ι_1−1 is not good, there is a point τ\* ∈ [ι_1−1,ι_1] with ω(τ\*) < 16q. By (2.3) ω ≤ 16q+2 ≤ 18q on [τ\*,ι_1], and since ω(ι_1) ≥ 16q, the concavity gives ω < 16q on [0,τ\*]. So ω_{ι_1} ≤ 18q, and |𝒥_{ι_1}| ≤ 21 by (4.3). On the other side we have ι_2+2 ≤ T; otherwise ω(ι_2+1) < 2, because ω vanishes at T. So ι_2+1 is not good, and the same argument applies. If there are no good numbers, then the set {ω ≥ 16q} is empty or an interval of length < 2, and so ω ≤ 16q+2 everywhere.

*Step 2: a local cosine basis.* This is a well known construction (R. Coifman and Y. Meyer, H. Malvar). Let 2 ≤ ϱ ≤ R. If the blocks ϱ−1 and ϱ are both good, let η_ϱ = ⌊min(m_{ϱ−1},m_ϱ)/2⌋; otherwise let η_ϱ = 0. Let η_1 = η_{R+1} = 0. So η_ϱ+η_{ϱ+1} ≤ m_ϱ. Let r: ℝ → [0,1] be a fixed non-decreasing function of class C^∞ with r(x) = 0 for x ≤ −1, r(x) = 1 for x ≥ 1 and r(x)²+r(−x)² = 1. For x ∈ ℤ+1/2 let r_ϱ(x) = r(x/η_ϱ) if η_ϱ ≥ 1, and r_ϱ(x) = 1_{x>0} if η_ϱ = 0. So r_ϱ(x)²+r_ϱ(−x)² = 1, and r_ϱ(x) = 1 for x > η_ϱ. For ν ∈ ℤ and 0 ≤ l < m_ϱ let

b_ϱ(ν) = r_ϱ(ν−κ_ϱ)r_{ϱ+1}(κ_{ϱ+1}−ν), c_{ϱ,l}(ν) = cos(π(l+1/2)(ν−κ_ϱ)/m_ϱ).

b_ϱ vanishes outside the set of all ν with κ_ϱ−η_ϱ < ν < κ_{ϱ+1}+η_{ϱ+1}. This set is contained in {0,…,N−1}, it has at most 2m_ϱ elements, and it meets only the blocks ϱ−1, ϱ, ϱ+1. For β = (β_ν)\_{0≤ν<N} ∈ ℂ^N let

(4.5) X_{ϱ,l}(β) = Σ_νb_ϱ(ν)c_{ϱ,l}(ν)β_ν (1 ≤ ϱ ≤ R, 0 ≤ l < m_ϱ).

These are Σm_ϱ = N numbers. We show that the map β → ((2/m_ϱ)^{1/2}X_{ϱ,l}(β))\_{ϱ,l} is unitary. Therefore

(4.6) β_ν = Σ_{ϱ,l}(2/m_ϱ)X_{ϱ,l}(β)b_ϱ(ν)c_{ϱ,l}(ν).

For the proof let Fβ ∈ ℂ^N be defined as follows. For 2 ≤ ϱ ≤ R and x ∈ {1/2,3/2,…,η_ϱ−1/2} let

(Fβ)(κ_ϱ+x) = r_ϱ(x)β(κ_ϱ+x)+r_ϱ(−x)β(κ_ϱ−x), (Fβ)(κ_ϱ−x) = r_ϱ(x)β(κ_ϱ−x)−r_ϱ(−x)β(κ_ϱ+x),

and (Fβ)(ν) = β(ν) for all other ν. The pairs {κ_ϱ+x,κ_ϱ−x} are pairwise disjoint, because η_ϱ+η_{ϱ+1} ≤ m_ϱ. So F is unitary. The function c(y) = cos(π(l+1/2)y/m) satisfies c(−y) = c(y) and c(m+y) = −c(m−y). Using this at the left end and at the right end of the block ϱ we get

Σ_{ν in the block ϱ}(Fβ)(ν)c_{ϱ,l}(ν) = Σ_νb_ϱ(ν)c_{ϱ,l}(ν)β(ν) = X_{ϱ,l}(β).

Finally, for every m ≥ 1 the matrix ((2/m)^{1/2}cos(π(l+1/2)(y+1/2)/m))\_{0≤l,y<m} is orthogonal. This follows from Σ_{0≤l<m}cos(π(l+1/2)w/m) = 0 for w ∈ ℤ, 0 < |w| < 2m. [The sum is sin(πw)/(2 sin(πw/(2m))).] So the map β → ((2/m_ϱ)^{1/2}X_{ϱ,l}(β)) is a product of two unitary maps.

*Step 3: ‖f‖ controls the numbers X_{ϱ,l}.* Let f = Σ_{0≤ν<N}β_νe_{a+qν}. We show

(4.7) |X_{ϱ,l}(β)| ≤ C‖f‖ for all ϱ, l.

By (2.2) |β_ν| ≤ ‖f‖. If ϱ is an outer block, then the support of b_ϱ has at most 42 elements by (4.4), and (4.7) is clear. Let ϱ be an inner block, 𝒥_ι = {c_ϱ,…,c_{ϱ+1}−1}. Then the blocks ϱ−1 and ϱ+1 are also good. By (4.3) the numbers η_ϱ and η_{ϱ+1} are ≥ cω_ι/q with an absolute constant c > 0. So b_ϱ is the restriction to ℤ of the function

b_ϱ(x) = r((x−κ_ϱ)/η_ϱ)r((κ_{ϱ+1}−x)/η_{ϱ+1}) (x ∈ ℝ), 0 ≤ b_ϱ ≤ 1, |b_ϱ''| ≤ C(q/ω_ι)².

Let u be the point with τ(u) = ι+1/2. Then ω_ι ≤ ω(u) ≤ ω_ι+1, so ω(u) ≥ 16. If b_ϱ((x−a)/q) ≠ 0, then

|x−u| ≤ (ω_ι+2)+q+qm_ϱ/2 ≤ 2ω(u).

[The points a+qν, ν ∈ 𝒥_ι, and u are in an interval of length ≤ ω_ι+2. The support of b_ϱ is larger than the interval [c_ϱ,c_{ϱ+1}−1] by at most 1/2+max(η_ϱ,η_{ϱ+1}) ≤ 1+m_ϱ/2 on each side. By (4.3) qm_ϱ/2 ≤ ω_ι/2+3q/2, and 16q ≤ ω_ι. So the sum is ≤ ω_ι(1+2/16+1/16+1/2+3/32) < 2ω_ι.] Hence the function φ(x) = c'b_ϱ((x−a)/q) with a suitable absolute constant c' ∈ (0,1] satisfies the assumptions of Lemma 2 with this u and with the number 2 instead of a. By Lemma 3(b)

‖Σ_νb_ϱ(ν)β_νe^{i(a+qν)t}‖\_∞ ≤ C‖f‖ (supremum over t ∈ ℝ).

So |Σ_νb_ϱ(ν)β_νe^{iνθ}| ≤ C‖f‖ for all θ ∈ ℝ. The number X_{ϱ,l}(β) is the arithmetic mean of two numbers of this form with θ = ±π(l+1/2)/m_ϱ, up to factors of modulus 1. This proves (4.7).

*Step 4: the numbers X_{ϱ,l} control ‖f‖.* We show ‖f‖ ≤ C max|X_{ϱ,l}(β)|. Let |X_{ϱ,l}(β)| ≤ 1 for all ϱ, l. By (4.6) f = Σ_ϱf^ϱ with

f^ϱ = Σ_νβ_ν^ϱe_{a+qν}, β_ν^ϱ = (2/m_ϱ)Σ_{0≤l<m_ϱ}X_{ϱ,l}(β)b_ϱ(ν)c_{ϱ,l}(ν), |β_ν^ϱ| ≤ 2.

Let 0 < v < k. We show Σ_ϱ‖f^ϱ_v‖\_∞ ≤ C, with the notation of (2.2). Then ‖f‖ ≤ C.

*Outer blocks.* Let S be the set of all numbers a+qν such that b_ϱ(ν) ≠ 0 for some outer block ϱ. For the outer blocks with one point only this point occurs, because then η_ϱ = η_{ϱ+1} = 0. By (4.4) the set of the points a+qν with τ_ν ∉ [ι_1,ι_2+1) (all points, if there are no good numbers) is 38-sparse: an interval of length ≤ 18q contains at most 19 points of D, and an interval of length 1 minus [ι_1,ι_2+1) consists of at most two intervals. The first and the last good block contribute at most 84 further points. So S is 122-sparse. Every ν is in the support of b_ϱ for at most two blocks. So by Lemma 5

Σ_{ϱ outer}‖f_v^ϱ‖\_∞ ≤ 4Σ_{j∈S}G(j,v) ≤ C.

*Inner blocks.* Let ϱ be an inner block, 𝒥_ι = {c_ϱ,…,c_{ϱ+1}−1}, and let u, φ, c' be as in Step 3. Let ψ(x) = b_ϱ(x)G(a+qx,v) for a+qx ∈ J_2(u), and ψ(x) = 0 otherwise. This is the function ψ_2/c' of Lemma 2 at the point a+qx. So

|ψ| ≤ CE_ϱ, |ψ''| ≤ CE_ϱ(q/ω(u))² ≤ CE_ϱm_ϱ^{−2}, where E_ϱ = exp(−(ι+1/2−τ(v))²/4),

and ψ vanishes outside an interval of length ≤ Cm_ϱ. By (10.2) with A = m_ϱ the function K(θ) = Σ_νψ(ν)e^{iνθ} satisfies |K(θ)| ≤ CE_ϱm_ϱ(1+m_ϱ²|θ|²)^{−1}. Let θ_l = π(l+1/2)/m_ϱ. Since c_{ϱ,l}(ν) is the arithmetic mean of e^{iνθ_l} and e^{−iνθ_l}, up to factors of modulus 1,

|f_v^ϱ(t)| = |(2/m_ϱ)Σ_lX_{ϱ,l}(β)Σ_νψ(ν)c_{ϱ,l}(ν)e^{iνqt}| ≤ (1/m_ϱ)Σ_{0≤l<m_ϱ}(|K(qt+θ_l)|+|K(qt−θ_l)|).

The 2m_ϱ points ±θ_l have distances ≥ π/m_ϱ from each other modulo 2π. So the last expression is ≤ CE_ϱ. Different inner blocks have different numbers ι, so the sum of the E_ϱ over all inner blocks is ≤ C. This proves the claim.

So the linear map f → (X_{ϱ,l}(β))\_{ϱ,l} is a C-isomorphism of E_D onto ℓ_∞^N; it is bijective by Step 2. ∎

## 5. Proof of Theorem F(b)

For S ⊂ ℤ we write P_S and E_S instead of P_{S∩{0,…,k}} and E_{S∩{0,…,k}}. All these projections commute, and P_{S_1}P_{S_2} = P_{S_1∩S_2}. For a coset S we have ‖P_S‖ ≤ 1 by (4.2) and (2.2). We use two lemmas of [V2].

(5.1) ([V2], Lemma 9.) *Let P_1,…,P_t be commuting projections of norm ≤ c in a Banach space X, and let ε_i ∈ {1,−1} be such that P = Σ_iε_iP_i is a projection. Then PX⊕⊕\_{ε_i=−1}P_iX and ⊕\_{ε_i=1}P_iX are λ-isomorphic, where λ depends only on t and c.* [In [V2] c = 1. For other c the same proof applies. It uses only that the products of the projections P_i and 1−P_i have bounded norms.]

(5.2) ([V2], Lemma 12, for W = ℓ_∞^R and W_1 = {0}.) *For every λ ≥ 1 there are K(λ) ∈ ℕ and λ'(λ) < ∞ such that: if m ≥ 1, R ≥ K(λ)m, and if U is a Banach space for which U⊕ℓ_∞^m and ℓ_∞^{R+m} are λ-isomorphic, then U and ℓ_∞^R are λ'(λ)-isomorphic.* [This is also a consequence of W. B. Johnson and G. Schechtman [JS], Corollary 5, with p = ∞; see Section 8.]

**Lemma 7.** For all l ≥ 0 and z ≥ 1 there is λ(l,z) < ∞ with the following property. Let D be a coset in ℤ, let each of D_1,…,D_l be a coset in ℤ or empty, let Z ⊂ {0,…,k} be z-sparse, and suppose that A = {0,…,k}∩D∖(D_1∪…∪D_l∪Z) is not empty. Then ‖P_A‖ ≤ λ(l,z), and E_A is λ(l,z)-isomorphic to ℓ_∞^{|A|}.

*Proof.* We have P_A = P_D(1−P_{D_1})…(1−P_{D_l})(1−P_Z), and so ‖P_A‖ ≤ 2^l(1+Cz) by Lemma 5. If D has only one point, the rest is clear. So let D be a residue class modulo q. We may replace D_i by D_i∩D. Then every D_i is empty, or a point, or a residue class whose modulus is q_iq with q_i ≥ 1. The points can be added to Z, if we replace z by z+l. So let every D_i be empty or a residue class modulo q_iq. Let 𝔮 ≥ 2 and b ≥ 2 be natural numbers; they will be chosen as functions of l and z.

*Step 1: all moduli that occur satisfy q_i ≥ 𝔮.* If √k < bq, then every interval of length 1 contains at most b+1 of the numbers τ(j), j ∈ D∩{0,…,k}, because ω ≤ √k. So D∩{0,…,k} is (b+1)-sparse, and Lemma 5 gives the assertion with the constant C(b+1). Let now √k ≥ bq. The number R_0 of the elements of D∩{0,…,k} satisfies R_0 ≥ k/q−1 ≥ k/(2q) ≥ b√k/2 ≥ b/2. The interval [0,T] can be covered by at most T+1 ≤ 3√k intervals of length 1. So

|Z| ≤ 3z√k ≤ 3zk/(bq) ≤ (6z/b)R_0.

For I ⊂ {1,…,l} let D_I = D∩⋂\_{i∈I}D_i. For I ≠ ∅ this set is empty or a residue class with a modulus ≥ 𝔮q, so it has at most R_0/𝔮+1 ≤ (1/𝔮+2/b)R_0 elements in {0,…,k}. We have

P_A = Σ_I(−1)^{|I|}(P_{D_I}−P_{D_I∩Z}).

The spaces E_{D_I} are C-isomorphic to spaces ℓ_∞^r by Lemma 6, and the spaces E_{D_I∩Z} are Cz-isomorphic to spaces ℓ_∞^r by Lemma 5. (Empty sets are omitted.) So (5.1) gives a number λ_1 = λ_1(l,z), which does not depend on 𝔮 and b, such that E_A⊕ℓ_∞^{N_−} and ℓ_∞^{N_+} are λ_1-isomorphic. Here N_− is the sum of the numbers |D_I∩{0,…,k}| with odd |I| and of the numbers |D_I∩Z| with even |I|, N_+ is the sum of the other numbers, and N_+−N_− = |A|. Therefore

N_− ≤ 2^l(1/𝔮+2/b+6z/b)R_0, |A| ≥ R_0−l(1/𝔮+2/b)R_0−(6z/b)R_0.

We choose 𝔮 = 𝔮(l,z) and b = b(l,z) so large that |A| ≥ R_0/2 and K(λ_1)N_− ≤ R_0/2. If N_− = 0, there is nothing more to prove. If N_− ≥ 1, (5.2) with U = E_A, m = N_−, R = |A| shows that E_A and ℓ_∞^{|A|} are λ'(λ_1)-isomorphic.

*Step 2: the general case.* Let 𝔮 = 𝔮(l,z) be as in Step 1. There is a natural number Q ≤ 𝔮^l such that for every i for which D_i ≠ ∅ the number q_i/gcd(q_i,Q) is 1 or ≥ 𝔮. [We begin with Q = 1. If there is an i with 2 ≤ q_i/gcd(q_i,Q) < 𝔮, we replace Q by the least common multiple of Q and q_i. This multiplies Q by a number < 𝔮, and it happens at most once for every i.] D is the union of Q disjoint residue classes D^1,…,D^Q modulo Qq. The set D_i∩D^p is empty, or a residue class whose modulus is the least common multiple of q_iq and Qq, and this number is Qq·q_i/gcd(q_i,Q). So if q_i/gcd(q_i,Q) = 1, then D_i∩D^p is empty or equal to D^p. Hence for every p with A∩D^p ≠ ∅ the set A∩D^p = {0,…,k}∩D^p∖(⋃\_i(D_i∩D^p)∪Z) satisfies the hypothesis of Step 1. Since P_A is the sum of the projections P_{A∩D^p}, whose norms are bounded in terms of l and z, and since there are at most 𝔮^l of them, E_A is isomorphic to ⊕\_pE_{A∩D^p}, and hence to ℓ_∞^{|A|}, with a constant that depends only on l and z. ∎

**Proof of Theorem F(b).** As remarked in Section 1, ‖P_Λ‖ ≤ M. Let D_1,…,D_t, t ≤ s, ε_i and z be as in part (a), d = Σ_iε_i1_{D_i}, and Z = {j ∈ {0,…,k} : 1_Λ(j) ≠ d(j)}. By (4.1) Z is max(z,2)-sparse. For I ⊂ {1,…,t} let A_I be the set of all j ∈ {0,…,k}∖Z which belong to D_i for i ∈ I and do not belong to D_i for i ∉ I. On A_I we have 1_Λ = d = Σ_{i∈I}ε_i. So Λ is the disjoint union of Λ∩Z and of the sets A_I with Σ_{i∈I}ε_i = 1. For these I we have I ≠ ∅, and D_I = ⋂\_{i∈I}D_i is a coset if A_I ≠ ∅. Lemma 7, applied to A_I = {0,…,k}∩D_I∖(⋃\_{i∉I}D_i∪Z), shows that the spaces E_{A_I} ≠ {0} are λ(M)-isomorphic to spaces ℓ_∞^r and that the projections P_{A_I} have norms ≤ λ(M). By Lemma 5 the same is true for Λ∩Z. There are at most 2^s+1 summands. So E_Λ is isomorphic to ℓ_∞^n with a constant that depends only on M. ∎

## 6. Translation invariant subspaces of C(G)

The *P_λ problem* asks whether there is a function φ such that d(E,ℓ_∞^n) ≤ φ(M) for every n-dimensional subspace E of a space C(K) which is the range of a projection of norm ≤ M (J. Lindenstrauss and A. Pełczyński [LP], Problem 7). Here d is the Banach–Mazur distance. The problem is open; see [LS], Problem 23. For all these spaces E the case of M near 1 is known, at least for real scalars (M. Zippin, *The finite-dimensional P_λ spaces with small λ*, Israel J. Math. 39 (1981), 359–364, with a correction in 48 (1984), 255–256; quoted from [Zi], Section 2), and every such E contains a subspace F with dim F ≥ c(M)n and d(F,ℓ_∞^{dim F}) ≤ 1/c(M) (J. Bourgain, Studia Math. 72 (1982), 285–289, Theorem 1). In his article for the Handbook of the Geometry of Banach Spaces M. Zippin writes (quoted from his preprint, see Section 8): "The isomorphic identity of the finite dimensional P_λ spaces is unknown even in some natural special cases", and he states one of them as an open problem ([Zi], Problem 2.15): *Does there exist a function φ(λ) such that, for every finite abelian group G and any translation invariant projection P on ℓ_∞(G) with ‖P‖ = λ and rank(P) = k, d(P(ℓ_∞(G)),ℓ_∞^k) ≤ φ(λ)?* The following theorem gives a positive answer. It is a corollary of two known theorems: the quantitative idempotent theorem of Green and Sanders, which is younger than the question, and a cancellation theorem, for which one can take (5.2) or Corollary 5 of [JS]. No place in the literature was found where this is stated.

**Theorem G.** For every M ≥ 1 there is λ(M) < ∞ with the following property. Let G be a compact abelian group and let E be an n-dimensional translation invariant M-complemented subspace of C(G), n ≥ 1. Then E is λ(M)-isomorphic to ℓ_∞^n. Every n-dimensional translation invariant M-complemented subspace of L¹(G) is λ(M)-isomorphic to ℓ_1^n. Both statements are true for complex scalars and for real scalars.

**6.1 Notation.** Let Δ be the discrete dual group of G, written additively (so −χ is the complex conjugate of χ), and let B(Δ) be the algebra of the Fourier–Stieltjes transforms on Δ, as in [V2]. With complex scalars a finite-dimensional translation invariant subspace of C(G) or of L¹(G) is spanned by characters, because the translations define on it a continuous representation of the compact abelian group G. For a finite set A ⊂ Δ let E_A be the span of A in C(G), and for any set A ⊂ Δ let P_A be the operator in C(G) with P_Aχ = χ for χ ∈ A and P_Aχ = 0 for χ ∈ Δ∖A, if it is bounded. For a coset A it is a convolution with a measure of norm 1. For a finite set A we have P_Af = f∗Σ_{χ∈A}χ. So the norm of P_A, in C(G) and also in L¹(G), is the L¹-norm of Σ_{χ∈A}χ, and this is the norm of 1_A in B(Δ).

**6.2 Subspaces of C(G), complex scalars.** E is the span of a set Λ ⊂ Δ with n elements. By averaging a projection over the translations we get ‖P_Λ‖ ≤ M; this argument is due to W. Rudin [Ru]. So the norm of 1_Λ in B(Δ) is ≤ M, and by the theorem of Green and Sanders ([GS], Theorem 1.2) 1_Λ = Σ_{i≤s}ε_i1_{C_i} with cosets C_i in Δ, signs ε_i and s ≤ L(M). As in the proof of Theorem F(b), Λ is the disjoint union of at most 2^s sets of the form ⋂\_{i∈I}C_i∖⋃\_{i∉I}C_i with I ≠ ∅, and the projections onto the spans of these sets have norms ≤ 2^s. So it suffices to prove:

(6.1) *For every l ≥ 0 there is λ(l) such that E_A is λ(l)-isomorphic to ℓ_∞^{|A|} for every finite set A ≠ ∅ of the form A = D∖(D_1∪…∪D_l), where D is a coset in Δ and each D_i is a coset contained in D or empty.* [An elementary proof of (6.1) without (5.1), (5.2) and [JS] is in Section 3.2 of `AUDIT-MONOMIAL-SUBSPACES-2.md`. So for complex scalars Theorem G needs only the theorem of Green and Sanders and elementary arguments.]

If D is finite, D = x+K, then E_D is isometric to E_K, and E_K is the space of all functions on G that are constant on the cosets of the annihilator of K. There are |K| such cosets. So

(6.2) E_D is isometric to ℓ_∞^{|D|} for every finite coset D.

Let 𝔮 > l be a natural number, which will be chosen as a function of l. Let D = x+K, and let D_i ≠ ∅ be a coset of K_i ⊂ K. We begin with K' = K. If there is an i with 2 ≤ [K':K'∩K_i] < 𝔮, we replace K' by K'∩K_i. After at most l steps we have a group K' ⊂ K of index ≤ 𝔮^l such that for every i the index [K':K'∩K_i] is 1, or ≥ 𝔮, or infinite. D is a disjoint union of at most 𝔮^l cosets of K'. Let D' be one of them, for which A' = A∩D' is not empty. If [K':K'∩K_i] = 1, then D_i∩D' is empty. [It is empty or equal to D'.] So A' = D'∖⋃\_{i∈I'}(D_i∩D'), where for i ∈ I' the set D_i∩D' is empty or a coset of a subgroup of index ≥ 𝔮 in K'. The set D' is finite. [Otherwise take a finitely additive translation invariant probability measure on the subsets of K' and transfer it to D'. The finite set A' has measure 0, and the sets D_i∩D' have measures ≤ 1/𝔮. The sum is ≤ l/𝔮 < 1.]

Let N_0 = |D'|. By P_{A'} = Σ_{I⊂I'}(−1)^{|I|}P_{D'∩⋂\_{i∈I}D_i}, (5.1) and (6.2) there is a number λ_1(l), which does not depend on 𝔮, such that E_{A'}⊕ℓ_∞^{N_−} and ℓ_∞^{|A'|+N_−} are λ_1(l)-isomorphic. Here N_− is the sum of the numbers |D'∩⋂\_{i∈I}D_i| for |I| odd, N_− ≤ 2^lN_0/𝔮, and |A'| ≥ (1−l/𝔮)N_0. If 𝔮 is large enough, depending on l, then |A'| ≥ K(λ_1(l))N_−, and by (5.2) E_{A'} and ℓ_∞^{|A'|} are λ_2(l)-isomorphic. (For N_− = 0 this is clear without (5.2).) The projections P_{A'} have norms ≤ 2^l, and there are at most 𝔮^l sets A'. This proves (6.1).

**6.3 Subspaces of C(G), real scalars.** The proofs of Lemma 9 and Lemma 12 in [V2] are also valid for real Banach spaces. [The first one is algebraic. In the second one the scalars could matter only at one place: the norm of a matrix (t_{iν}) as an operator between spaces ℓ_∞ is max_iΣ_ν|t_{iν}|, and this is true for both kinds of scalars.] So we can use (5.1) and (5.2) for real scalars. Let C(G;ℝ) be the real Banach space of the real continuous functions on G. If A ⊂ Δ is finite and A = −A, let E_A^ℝ be the space of the real functions in E_A. We have E_A = E_A^ℝ+iE_A^ℝ, so the real dimension of E_A^ℝ is |A|, and P_A maps C(G;ℝ) onto E_A^ℝ.

Let E be an n-dimensional translation invariant subspace of C(G;ℝ) and let P be a projection of C(G;ℝ) onto E of norm ≤ M. The space E+iE is translation invariant, it contains ḡ for every g ∈ E+iE, and its complex dimension is n. So E+iE = E_Λ with |Λ| = n and Λ = −Λ, and E = E_Λ^ℝ. By averaging we may assume that P commutes with the translations. Then the complex linear extension of P to C(G) maps every character χ to a multiple of χ in E_Λ, and it is the identity on E_Λ. So it is equal to P_Λ, and Pf = f∗Σ_{χ∈Λ}χ for f ∈ C(G;ℝ). Since the function Σ_{χ∈Λ}χ is real, its L¹-norm is equal to ‖P‖ ≤ M. So, as above, 1_Λ = Σ_{i≤s}ε_i1_{C_i} with s ≤ L(M). We need two facts.

(6.3) *Let A ⊂ Δ be finite, A∩(−A) = ∅, ‖P_A‖ ≤ c, and let the complex spaces E_A and ℓ_∞^{|A|} be λ-isomorphic. Then E_{A∪(−A)}^ℝ and the real space ℓ_∞^{2|A|} are 3cλ-isomorphic.*

[If f ∈ E_{A∪(−A)}^ℝ and g = P_Af, then ḡ = P_{−A}f and f = g+ḡ. Conversely, for g ∈ E_A the function f = g+ḡ belongs to E_{A∪(−A)}^ℝ, and P_Af = g. So E_{A∪(−A)}^ℝ is 2c-isomorphic to E_A, considered as a real space. The complex space ℓ_∞^m, considered as a real space, is √2-isomorphic to the real space ℓ_∞^{2m}.]

(6.4) *If D is a finite coset and D = −D, then E_D^ℝ is isometric to the real space ℓ_∞^{|D|}.*

[Let D = x+K. Then 2x ∈ K. If x ∈ K, then D = K; see the proof of (6.2). Let x ∉ K. Then K∪(x+K) is a finite group with 2|K| elements. Let Γ be its dual group. The span of K∪(x+K) can be identified with the space of all functions on Γ. There is h ∈ Γ with χ(h) = 1 for χ ∈ K and χ(h) = −1 for χ ∈ x+K, and E_D is the space of all functions f on Γ with f(γ+h) = −f(γ). Γ consists of |K| pairs {γ,γ+h}. We choose one point from every pair. The restriction to the set of these points is an isometry of E_D^ℝ onto the real space ℓ_∞^{|K|}.]

Let 𝒞 be the set of the cosets C_i and −C_i, i ≤ s. For I ⊂ 𝒞 let A_I be the set of all χ ∈ Δ that belong to all members of I and to no other member of 𝒞. The sets A_I are disjoint, −A_I = A_{−I} with −I = {−C : C ∈ I}, and 1_Λ is constant on A_I and equal to 0 on A_∅. So Λ is a disjoint union of sets A_I with I ≠ ∅, and with A_I it contains −A_I. The projections P_{A_I} have norms ≤ 2^{2s}. So E is the direct sum of at most 2^{2s} spaces of the form E_{A_I}^ℝ with A_I = −A_I, or E_{A_I∪(−A_I)}^ℝ with A_I ≠ −A_I, and the constant of this isomorphism depends only on s. In the second case A_I∩(−A_I) = ∅, and (6.1) and (6.3) show that the space is isomorphic to a real space ℓ_∞^r with a constant that depends only on s. In the first case I = −I (if A_I ≠ ∅), and A_I = D∖⋃\_{C∈𝒞∖I}(C∩D) with D = ⋂\_{C∈I}C. So it suffices to prove:

(6.5) *For every l ≥ 0 there is λ'(l) such that E_A^ℝ is λ'(l)-isomorphic to the real space ℓ_∞^{|A|} for every finite set A ≠ ∅ of the form A = D∖⋃\_{B∈𝓑}B, where D = −D is a coset in Δ and 𝓑 is a set of at most l cosets contained in D such that −B ∈ 𝓑 for all B ∈ 𝓑.*

Let 𝔮, K' and the cosets D' of K' be as in the proof of (6.1), where 𝔮 = 𝔮(l) may now be a larger number. With D' also −D' is a coset of K' which is contained in D. So E_A^ℝ is the direct sum of the spaces E_{A∩D'}^ℝ with D' = −D' and of the spaces E_{A∩(D'∪(−D'))}^ℝ with D' ≠ −D'. There are at most 𝔮^l of them, and the projections have norms ≤ 2^{l+1}. In the second case A∩(−D') = −(A∩D'), and we apply (6.1) to A∩D' and then (6.3). Now let D' = −D' and A' = A∩D' ≠ ∅. As in the proof of (6.1), D' is finite, and A' = D'∖⋃\_{B∈𝓑'}B, where 𝓑' is the set of the nonempty sets B∩D', B ∈ 𝓑, and these are cosets of subgroups of index ≥ 𝔮 in K'. If B ∈ 𝓑', then −B ∈ 𝓑'. For J ⊂ 𝓑' let D_J = D'∩⋂\_{B∈J}B. Then

P_{A'} = Σ_J(−1)^{|J|}P_{D_J}, −D_J = D_{−J}.

The sets D_J and −D_J are empty, or they are cosets of the same group. So they are equal or disjoint. If they are not equal, we put together the terms for J and −J. Their sum is (−1)^{|J|}P_{D_J∪(−D_J)}. In this way P_{A'} becomes, in C(G;ℝ), a signed sum of at most 2^l commuting projections of norm ≤ 2. By (6.4), (6.2) and (6.3) their ranges are {0} or 3-isomorphic to real spaces ℓ_∞^r. By (5.1) E_{A'}^ℝ⊕ℓ_∞^{N_−} and ℓ_∞^{|A'|+N_−} are isomorphic with a constant that depends only on l and not on 𝔮, where N_− ≤ 2^l|D'|/𝔮 as above. If 𝔮 is large enough, depending on l, (5.2) shows again that E_{A'}^ℝ is isomorphic to the real space ℓ_∞^{|A'|} with a constant that depends only on l. This proves (6.5), and hence the assertion on C(G;ℝ).

**6.4 Subspaces of L¹(G).** Let E be an n-dimensional translation invariant M-complemented subspace of L¹(G), with complex or real scalars. As above, E is the span of a set Λ ⊂ Δ with n elements, or the space of the real functions in such a span with Λ = −Λ, and by averaging the operator f → f∗Σ_{χ∈Λ}χ has norm ≤ M in L¹(G). So the L¹-norm of Σ_{χ∈Λ}χ is ≤ M, and ‖P_Λ‖ ≤ M also in C(G). Let F be the space E with the norm of C(G). For f ∈ E we have ‖f‖\_1 = sup|∫fḡ| = sup|∫f·conj(P_Λg)| over all g ∈ C(G), or g ∈ C(G;ℝ), with ‖g‖\_∞ ≤ 1. So

M^{−1}‖f‖\_1 ≤ sup{|∫fḡ| : g ∈ F, ‖g‖\_∞ ≤ 1} ≤ ‖f‖\_1.

Hence E is M-isomorphic to the dual space of the complex conjugate of F. By 6.2 and 6.3 the space F, and so also its complex conjugate, is λ(M)-isomorphic to ℓ_∞^n. So E is Mλ(M)-isomorphic to ℓ_1^n, and Theorem G is true if we write λ(M) for the larger number Mλ(M). ∎

## 7. What this does and does not settle

* Theorem F describes the torus invariant complemented subspaces of A(B_2) which consist of homogeneous polynomials of one degree, with constants that do not depend on the degree. For a torus invariant complemented subspace E of A(B_2) with monomials of many degrees it describes every part E∩H_k, but not how the parts fit together. In particular I do not know which finite sets 𝒜 ⊂ ℕ² have the property that the projection Σc_az^a → Σ_{a∈𝒜}c_az^a has norm ≤ M on A(B_2), and I do not know the isomorphic type of the span of these monomials.
* For the balls B_m, m ≥ 3, monomials of one degree correspond to points in ℕ^{m−1}, and the windows are, up to constants, boxes in ℤ^{m−1} (if one leaves out the largest exponent). Theorem A of [V2] can be applied in the windows, but I have not worked out how the windows fit together and which spaces occur.
* Theorem F(b) is a special case of the P_λ problem, because E_Λ is 2M-complemented in C(∂B_2) by [RW]. Theorem G settles the translation invariant case, and so Problem 2.15 in [Zi]. About other P_λ-spaces the theorems say nothing, and they say nothing about the cotype of A(𝔻²)\* (Problem P047).
* The proof of Theorem F gives no explicit constants. In Theorem G they could be computed from the bound in [GS].
* Nothing is proved about subspaces of A(B_2) which are not torus invariant.

## 8. What is due to others

The statements below on the contents of these papers come from a literature check by another AI agent; I have not read the papers myself, except where it is said.

* [Bo89] J. Bourgain, *Homogeneous polynomials on the ball and polynomial bases*, Israel J. Math. 68 (1989), 327–347; the AI agent that made the literature check read the preprint IHES/M/89/40. The theorem that H_k is uniformly isomorphic to ℓ_∞^{k+1} is due to him. His proof uses a decomposition method. In Section 2, (2.4)–(2.6), he uses the same windows, up to a constant factor in the length: for f = Σb_je_j with the normalized monomials e_j let g(t) = Σb_je^{ijt}; then ‖f‖ is, up to absolute constants, the supremum of ‖g∗K‖\_∞ over all kernels K with ‖K‖\_1 ≤ 1 whose spectrum is in an interval [a,b] ⊂ [0,k] with b−a ≤ min(a^{1/2},(k−b)^{1/2})+1. Subsets Λ do not occur there. The first auditor, who read the preprint completely, adds what Bourgain says in the introduction: the description by a weighted norm was pointed out in [RW] and used in his paper Proc. Amer. Math. Soc. 93 (1985), 277–283; his space is a member of a larger class of P_λ-spaces, all of which turn out to be ℓ_∞-spaces (other windows, not subsets Λ); and the spaces H_k had been natural candidates for a counterexample to the P_λ problem.
* [RW] J. Ryll, P. Wojtaszczyk, *On homogeneous polynomials on a complex ball*, Trans. Amer. Math. Soc. 276 (1983), 107–116. By Proposition 1.1 the orthogonal projection of C(∂B_m) onto the homogeneous polynomials of degree k has norm < 2^{m−1}. [For m = 2 this is easy to see: the kernel of the projection is (k+1)⟨z,w⟩^k, on ∂B_2 the function |w_1|² is uniformly distributed on [0,1], and so the norm is (k+1)∫\_0^1r^{k/2}dr = 2(k+1)/(k+2).] Section 2 studies the distance of H_k to ℓ_∞^{k+1}; [Bo89] answers this question.
* [GW] K. Gröchenig, D. Walnut, *A Riesz basis for Bargmann–Fock space related to sampling and interpolation*, Ark. Mat. 30 (1992), 283–295. An explicit unconditional basis of Wilson type for the Bargmann–Fock spaces with the exponents 1 ≤ p < ∞, and a weak form of it for p = ∞. Lemma 6 with q = 1 is a finite-dimensional counterpart.
* [Kl] I. Klemes, *Idempotent multipliers of H¹(T)*, Canad. J. Math. 39 (1987), 1223–1234. He proved a conjecture of A. Pełczyński: the supports of the idempotent multipliers of H¹(𝕋) are the finite Boolean combinations of arithmetic progressions, lacunary sets and finite sets. In other words, they are finite unions of arithmetic progressions up to a set with a bounded number of points in every window [3y,6y). This is the form of Theorem F(a). He states no bound for the number of the progressions.
* For the norm of the orthogonal projection of C(∂B_m) onto the span of any finite set of monomials there is an exact integral formula: A. Defant, D. Galicer, M. Mansilla, M. Mastyło, S. Muro, *Projection constants for spaces of multivariate polynomials*, arXiv:2208.06467v1 (2022), Proposition 3.1.1. It gives no description of the sets with a bounded norm.
* The quantitative idempotent theorem: [GS] B. Green, T. Sanders, *A quantitative version of the idempotent theorem in harmonic analysis*, Ann. of Math. 168 (2008), 1025–1054; see also the references in [V2].
* [JS] W. B. Johnson, G. Schechtman, *On the distance of subspaces of ℓ_p^n to ℓ_p^k*, Trans. Amer. Math. Soc. 324 (1991), 319–329. Corollary 5: if ℓ_p^n = X⊕Y, where the projection onto X along Y has norm ≤ c, Y is c-isomorphic to ℓ_p^m and m ≤ δ(p,c)n, then X is isomorphic to ℓ_p^{n−m} with a constant depending only on p and c, 1 ≤ p ≤ ∞. For p = ∞ this can replace (5.2). The proofs are written for real scalars; the authors say that "with the obvious changes they work also in the complex case". Translation invariant subspaces are considered there only in L_p with 1 < p < ∞.
* The P_λ problem: [LP] J. Lindenstrauss, A. Pełczyński, *Absolutely summing operators in 𝓛_p-spaces and their applications*, Studia Math. 29 (1968), 275–326, Problem 7, p. 323; [LS] M. Lassak, S. J. Szarek, *Banach–Mazur distance and related methods of comparing convex bodies*, arXiv:2611.21947v1 (2026), Section 7.2.2, Problem 23, p. 46.
* [Zi] M. Zippin, *Extension of bounded linear operators*, in: Handbook of the Geometry of Banach Spaces, vol. 2, Elsevier 2003, 1703–1741. The remarks at the end of Section 2 contain the P_λ problem (Problem 2.13) and the translation invariant case (Problem 2.15). I have read this passage in the author's preprint, the file exten.tex, which the AI agent for the literature check loaded from the author's home page on 31 December 2026, UTC (sha256 4b720cc0eede7378…). Another AI agent, which read an earlier version of this text, compared it with a copy of 10 December 2015 in the Internet Archive and found no difference. The printed chapter is not openly accessible, so the numbers of the problems were not compared with it. That no answer is known is the result of the literature check, which looked at the titles of the papers that cite this chapter; it is not a proof that there is none.
* Not accessible: two other papers of M. Zippin on translation invariant projections, *Orthogonal almost locally minimal projections on ℓ_1^n*, Israel J. Math. 115 (2000), 253–268, and *A variant of Rudin's inequality for translation invariant projections on group algebras and its generalization to finite dimensional Banach spaces*, Arch. Math. 82 (2004), 61–67. According to the abstracts and the reviews they treat projections of almost minimal norm; an answer to Problem 2.15 is not mentioned there.
* [Ru] W. Rudin, *Projections on invariant subspaces*, Proc. Amer. Math. Soc. 13 (1962), 429–432.
* Local cosine bases (Step 2 in the proof of Lemma 6) are well known; they are due to R. Coifman and Y. Meyer and to H. Malvar. See P. Auscher, G. Weiss, M. V. Wickerhauser, *Local sine and cosine bases of Coifman and Meyer and the construction of smooth wavelets*, in: C. K. Chui (ed.), Wavelets: A Tutorial in Theory and Applications, Academic Press 1992, 237–256. The text contains a complete proof.
* [V1] is [`NOTE-INVARIANT-COMPLEMENTED-SUBSPACES.md`](NOTE-INVARIANT-COMPLEMENTED-SUBSPACES.md), and [V2] is [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS.md) with its parts [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-2.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-2.md) and [`NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-3.md`](NOTE-INTEGER-VALUED-TRANSFORMS-ON-CONVEX-SETS-3.md) (both of 30 December 2026). The theorems and lemmas of [V2] that are used here are in the first part (Theorem A) and in the second part ((10.2), Lemmas 9 and 12).
