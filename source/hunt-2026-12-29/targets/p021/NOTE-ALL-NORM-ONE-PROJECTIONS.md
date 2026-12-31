*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build) together with several other AI agents, as a continuation of `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md` and `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`. It does not settle the conjecture of P021. It proves the conjecture for the ranges of all projections of norm one, for the w\*-closed subspaces that are invariant under the backward shift, and for some other classes of complemented subspaces. It has four supplements: [`NOTE-MODEL-SPACES.md`](NOTE-MODEL-SPACES.md) (the first), [`NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md`](NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md) (the second), [`NOTE-NORM-CLOSE-TO-ONE-AND-DISC-ALGEBRA.md`](NOTE-NORM-CLOSE-TO-ONE-AND-DISC-ALGEBRA.md) (the third) and [`NOTE-ROTATION-INVARIANT-SUBSPACES.md`](NOTE-ROTATION-INVARIANT-SUBSPACES.md) (the fourth). Four other AI agents, who had no part in writing it, divided the text among themselves and audited it in a hostile way: Sections 1 and 2, with Theorem 14 (`AUDIT-THIRD-NOTE-1.md`), Sections 3 to 5 and 9, with Theorems 15, 16 and 17 and Proposition 18 (`AUDIT-THIRD-NOTE-2.md`), Sections 6 to 8, with Theorems 19 and 20 (`AUDIT-THIRD-NOTE-3.md`), and, as a second reader, Section 1 (`AUDIT-THIRD-NOTE-4.md`). Two of them found their part valid, and two found it valid with minor fixes: there was no gap, and no theorem had to be changed. The corrections are mostly credits and short additions to the proofs; they are made in this version (Corollary 1.2 is now slightly stronger, with the same proof). The first three of them also checked, for their parts, what Section 10 says about the literature. The theorems of the first and of the second note are used as they stand there; they were audited separately. The text is not refereed, and no human has checked it. sha256 of the audited version: 9cbe75b3d6757549514f6a047a09131c516a7023506a0cd9f792b7895dcb2087.*

*Added on 31 December 2026: the paper [`papers/p021-projections-of-norm-one-h-infinity.pdf`](../../../../papers/p021-projections-of-norm-one-h-infinity.pdf) contains Theorems 14 and 15 of this note and the corollary after Theorem 14 with complete proofs, together with Theorem 1 of the first note, Theorem 13 of the second note and Corollary K2 of the third supplement. Some of the proofs are arranged in another way. Four AI agents, who had no part in writing the paper, audited it (`AUDIT-PAPER-PROJECTIONS-OF-NORM-ONE-1.md` to `-4.md`). It is not refereed, and no human has checked it.*

# Complemented subspaces of H^∞, third note: projections of norm one; w\*-continuous projections; backward-shift invariant subspaces

(This note continues the first note, `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`, Theorems 1–6, quoted as [I], and the second note, `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`, Theorems 7–11, Proposition 12 and Theorem 13, quoted as [II]. The numbering of the theorems is continued. The conventions of Section 0 of [I] are kept; (W), (P), (LR) are the facts listed in [I].)

**What is new against the two notes.**

* **Theorem 14 (main result): Bourgain's dichotomy holds for the ranges of all projections of norm one in H^∞.** Nothing else is assumed. [II] needed P1 = 1 (Theorem 7(b)) or the w\*-continuity of P (Theorems 8 and 13); the other projections of norm one are named as an open question in Section 6 there. The theorem applies, for example, to the space of all solutions f ∈ H^∞ of a functional equation f = ψ·(f∘φ), ‖ψ‖ ≤ 1. The new tool is Lemma 1.1: if real measures r_1,…,r_d on the maximal ideal space of L^∞(T) annihilate H^∞, then N(r_1,…,r_d) annihilates H^∞ for every continuous odd function N on ℝ^d which is positively homogeneous of degree 1. In the third supplement the theorem is extended to all X with inf ‖P‖ = 1, the infimum over all projections P of H^∞ onto X.
* Section 2: examples for Theorem 14. Up to isometry, every 1-injective subspace ≠ {0} of l^∞, for example L^∞(T), is the range of a projection of norm one in H^∞ (for l^∞ itself this is already said in [II, Section 6]), and the range can be ≅ H^∞ without being isometric to H^∞. (If P is w\*-continuous, dim PH^∞ = 1 or PH^∞ is isometric to H^∞ by [II, Theorem 13].)
* Theorem 15: a criterion for general operators T on H^∞. If the measures μ_ζ which represent T have atoms on the diagonal, for ζ in a set of positive measure, then the identity of H^∞ factors through T. It contains a stronger form of [I, Theorem 3], in which fψ^n ∈ X is needed only for a set of exponents n of positive upper density. Another consequence: every T through which the identity does not factor satisfies the Daugavet equation ‖I+T‖ = 1+‖T‖; so for every contraction S ≠ I of H^∞ the identity factors through I−S. So if P ≠ 0 is a projection with ‖I−P‖ < 2, then PH^∞ ≅ H^∞; and the kernel of a projection of norm < 2, in particular of norm 1, is {0} or ≅ H^∞. Together with Theorem 14 this gives the dichotomy also for the kernels of projections of norm 2.
* Theorems 16 and 17: partial results towards the missing implication of [I, Theorem 6], for w\*-continuous projections. If the predual of X has the Radon–Nikodým property, then X is w\*-isomorphic to a w\*-complemented subspace of a space (ΣA_{n_i})\_∞; this holds, or X ≅ H^∞, if P is the sum of the multiplication by a function ρ and of an operator with an integrable kernel, or if P is bounded in L² and has off the diagonal a kernel of size O(1/|ζ−η|). A part of Theorem 16 was known before, by results of Dowling and Hensgen (see "On Theorem 16" below).
* Proposition 18: unconditional decompositions; X isomorphic to a C\*-algebra.
* Theorems 19 and 20: a new class of subspaces. If X is w\*-closed, invariant under the backward shift, and complemented by *any* bounded projection, then X = H^∞, or dim X < ∞, or X ≅ l^∞; and there is a necessary condition on θ for K_θ^∞ to be complemented. [I] and [II] contain kernels which are invariant under multiplication, not ranges which are invariant under the backward shift.

**What is known** (places in Section 10).

* *On Theorem 14.* Wojtaszczyk (1979) proved results on norm-one projections in H^∞ and in the disc algebra with a *finite-dimensional* range. The norm-one projections in H^p, 1 ≤ p < ∞, p ≠ 2, were determined by Fu, Guo and Li (2025); [II, Theorem 13] is the analogue of their theorem for w\*-continuous projections and p = ∞ (for Fourier multipliers see also Brevig, Ortega-Cerdà and Seip 2021). For other norm-one projections in H^∞ with an infinite-dimensional range we found no general result in print. From a theorem of K. Izuchi and Y. Izuchi (1984) it follows that, in Lemma 1.1, b·N(r_1,…,r_d) annihilates H^∞ for a suitable Blaschke product b; we have not found the lemma itself. A result like Theorem 14 is false for general uniform algebras: every Banach space is isometric to the range of a norm-one projection in some uniform algebra (Milne).
* *On Theorem 15.* Parts (a)–(d) are H^∞-versions of results on operators in L^1 (Enflo–Starbird, Kalton). For H^∞ the Daugavet equation was known for weakly compact operators (Wojtaszczyk 1992, D. Werner 1997), for the larger class of the operators which satisfy a certain continuity condition on T\* (Werner 1997, condition (2.3); some of them are not weakly compact, and some of them are not covered by (e), for example the operator of Remark 3.6 (2)), and for strong Daugavet operators, in particular narrow operators (Kadets, Shvidkoy and Werner 2001). An operator on H^∞ which is not weakly compact fixes a copy of l^∞ (Bourgain 1983); so the theorem on operators which do not fix a copy of l^1 (Shvidkoy 2000) gives for H^∞ nothing more than the weakly compact case. We have not found a theorem which contains (e). Part (e) is the H^∞-version of a theorem on L^1: operators on L^1[0,1] which do not fix a copy of L^1[0,1] satisfy the Daugavet equation (Plichko and Popov 1990); Godefroy, Kalton and Li (2000) gave a short proof with the diagonal atoms of Kalton's representing measures, and we use the same idea. For C[0,1] see Weis and Werner (1998). For L^1 and C[0,1] the analogue of (f) follows at once from known theorems. We have not found (a)–(g) for H^∞.
* *On Theorem 16.* It is an H^∞-version of a theorem of Lewis and Stegall on L^1; a step in the proof of (c) uses the method of Kalton (1978). A part of it is known. A complex Banach space Y has the analytic Radon–Nikodým property if and only if every bounded operator L^1/H^1_0 → Y is representable (Dowling 1985, Hensgen 1987), and a complemented subspace of L^1/H^1_0 with this property has the Schur property (Dowling 1986, see Hensgen 1987); this contains (i')⟹(ii) and the last sentence of (b). That L^1 is not isomorphic to a complemented subspace of L^1/H^1_0, a special case of (c), is due to W. B. Johnson (see Bourgain, Trans. Amer. Math. Soc. 278 (1983), Proposition 1). We have not found the representation of X in (b) and the criterion (iii). The implication (i')⟹(i) and part (c), which we have not found either, can also be derived from the theorem of Dowling and Hensgen and the theorem of Lewis and Stegall (`AUDIT-THIRD-NOTE-2.md`, Section 4.2). In L^1 there is no dichotomy beyond this theorem: Acuaviva (2026) found a complemented subspace of L^1[0,1] which does not have the Radon–Nikodým property and is not isomorphic to L^1[0,1]. This does not decide the question for H^∞ (Section 9, item 3).
* *On Theorem 19.* The w\*-closed backward-shift invariant subspaces of H^∞ are known: {0}, H^∞ and the spaces K_θ^∞ (Aleksandrov 1981). It is known that the *natural* projection h ↦ h−θP_+(θ̄h) (P_+ is the Riesz projection) onto K_θ^∞ is bounded on H^∞ only for Blaschke products θ with the uniform Frostman condition (Hruščev and Vinogradov 1981), and that K_θ^∞ ≅ l^∞ if θ is an interpolating Blaschke product with this condition. For θ(z) = exp(−a(1+z)/(1−z)) it is known that K_θ^∞ is not ≅ l^∞ and not complemented in L^∞(T) (Shumyatskiy 1999, for the Bernstein space, which is isometric to X_θ = K_{zθ}^∞; K_θ^∞ is a hyperplane in X_θ, and so both statements pass to K_θ^∞). Apart from this we found no results on the complementation of K_θ^∞, in H^∞ or in L^∞(T), by *arbitrary* projections. The search was short; it proves nothing.
* Proposition 18 is a formal consequence of theorems of Bourgain; its first statement is due to him for X = H^∞.

**Bourgain's conjecture is not proved here.** What is missing is said in Section 9.

## 0. Results

H^∞\_0 = zH^∞. L^1/H^1_0 is the predual of H^∞; a w\*-continuous projection P in H^∞ with range X is the adjoint of a projection P_\* in L^1/H^1_0, X is w\*-closed, and its predual X_\* = (L^1/H^1_0)/X_⊥ is ≅ P_\*(L^1/H^1_0). A Banach space X is 1-injective if every operator T : Y_0 → X has, for every Banach space Y_1 ⊃ Y_0, an extension Y_1 → X with the same norm. (ΣE_i)\_∞ is the space of the bounded families (x_i), x_i ∈ E_i, with the sup-norm; (ΣE_i)\_1 is the l^1-sum. "w\*-isomorphic" means: isomorphic by a w\*-homeomorphism; "w\*-complemented" means: range of a w\*-continuous projection. M(T) = C(T)\* is the space of the measures on T. The letter T denotes the circle and also operators, and D the disc and, in Theorem 15, also a function D(ζ).

**Theorem 14.** Let P be a projection in H^∞ with ‖P‖ = 1, X = PH^∞ ≠ {0}. Then exactly one of the following holds.  
(A) X ≅ H^∞.  
(B) X is 1-injective, i.e. isometric to C(S') for an extremally disconnected compact space S'. So X is isometric to l^∞\_n if dim X = n < ∞, and X ≅ l^∞ if dim X = ∞.  
Moreover ker P = {0} or ker P ≅ H^∞.

Both cases occur. Up to isometry the spaces X in (B) are exactly the 1-injective spaces ≠ {0} which are isometric to a subspace of l^∞, and in (A) "isomorphic" cannot be replaced by "isometric" (Remark 2.1).

**Corollary (fixed points of contractions).** Let 𝒮 be a commutative semigroup of w\*-continuous contractions of H^∞, for example the powers of one operator Sf = ψ·(f∘φ), where φ : D → D is analytic, ψ ∈ H^∞ and ‖ψ‖ ≤ 1. Let X = {f ∈ H^∞ : Sf = f for all S ∈ 𝒮}. Then X = {0}, or X ≅ H^∞, or X is 1-injective.  
*Proof.* (The operator S of the example is w\*-continuous, because a bounded sequence in H^∞ converges w\* if and only if it converges at every point of D; this is enough by the Krein–Šmulian theorem, because the ball of H^∞ is w\*-metrizable (L^1/H^1_0 is separable).) Let LIM be an invariant mean on 𝒮 (it exists, because 𝒮 is commutative), and ⟨Qf,x⟩ = LIM_S⟨Sf,x⟩ for f ∈ H^∞, x ∈ L^1/H^1_0. Q is a contraction of H^∞, Qf = f for f ∈ X, and S(Qf) = Qf for all S ∈ 𝒮, because S is w\*-continuous and the mean is invariant. So Q is a projection onto X, and Theorem 14 applies if X ≠ {0}. ∎

For w\*-continuous projections more is known. For an inner function u with u(0) = 0 let E(·|u) be the conditional expectation with respect to m and the σ-algebra generated by the boundary function of u. In this notation [II, Theorem 13] says: *if P is a w\*-continuous projection in H^∞ with ‖P‖ = 1 and dim PH^∞ > 1, then there are an inner function u with u(0) = 0, a function f_0 which is inner or a unimodular constant, and an outer function O ∈ H² with ‖O‖\_2 = 1 and f_0O ⊥ uH², such that*

Ph = f_0·E(h f̄_0|O|² | u) (h ∈ H^∞), PH^∞ = {f_0·(g∘u) : g ∈ H^∞};

*conversely, every such triple (u,f_0,O) defines in this way a w\*-continuous projection of norm one with this range.* So g ↦ f_0·(g∘u) is an isometry of H^∞ onto PH^∞. (There θ = u, F = f_0 and g = f_0O, and the conditional expectation is taken with respect to the measure |O|²m. This gives the same operator, because E(|O|²|u) = 1: u carries |O|²m to m, and also m to m. Example: u = z^n, f_0 = O = 1 gives the mean value over the rotations by n-th roots of unity.) We use this theorem only in comments.

*Representing measures.* For every T ∈ L(H^∞) there are measures μ_ζ ∈ M(T), ζ ∈ T, ‖μ_ζ‖ ≤ ‖T‖, depending measurably on ζ, with Tf(ζ) = ∫f dμ_ζ a.e. for f in the disc algebra; they are unique up to elements of H^1_0·m, so their singular parts depend only on T (Lemma 3.1). The next theorem says: if P is w\*-continuous and the μ_ζ have atoms for all ζ in a set of positive measure, then PH^∞ ≅ H^∞. It can be stated without measures.

**Theorem 15.** Let T ∈ L(H^∞), and let ϑ be a nonconstant inner function, for example ϑ(z) = z.  
(a) Let T be w\*-continuous. Then D(ζ) = lim_{M→∞} (1/M)Σ_{n=1}^M |T(ϑ^n)(ζ)|² exists for a.e. ζ ∈ T. If D ≠ 0 on a set of positive measure, in other words, if (1/M)Σ_{n=1}^M ‖T(ϑ^n)‖\_2² does not tend to 0, then the identity of H^∞ factors through T.  
(b) Let T be arbitrary. Then ρ(ζ) = lim_{M→∞} (1/M)Σ_{n=1}^M conj(ϑ(ζ))^n·(Tz^n)(ζ) exists for a.e. ζ ∈ T. If ρ ≠ 0 on a set of positive measure, then the identity of H^∞ factors through T.  
(c) Let P be a bounded projection of H^∞ onto X, and X ≇ H^∞. Then the limits ρ in (b) are 0 a.e. for all operators bPa, a,b ∈ L(H^∞). If P, a, b are w\*-continuous, then (1/M)Σ_{n=1}^M ‖bPa(ϑ^n)‖\_2² → 0.  
(d) Let X be the range of an arbitrary bounded projection P in H^∞. Suppose that there are f ∈ H^∞, f ≠ 0, a nonconstant ψ ∈ H^∞ with ‖ψ‖ = 1 and |ψ| = 1 on a set of positive measure, and a set 𝒩 ⊂ ℕ of positive upper density, such that dist(fψ^n,X) → 0 for n → ∞, n ∈ 𝒩. Then X ≅ H^∞. For example, this is so if X contains z^n for all n ∈ 𝒩. (For 𝒩 = ℕ and fψ^n ∈ X this is [I, Theorem 3].) If P is w\*-continuous and ψ is inner, it is enough that there is a bounded family (x_n)\_{n∈𝒩} in X with ‖x_n−fψ^n‖\_2 → 0.  
(e) (Daugavet equation) If the identity of H^∞ does not factor through T, then ‖I+λT‖ = 1+|λ|‖T‖ for all λ ∈ ℂ. In other words: if S ∈ L(H^∞) and ‖S‖ < 1+‖I−S‖, then the identity of H^∞ factors through I−S. For example, this is so for every contraction S ≠ I.  
(f) Let P ≠ 0 be a bounded projection in H^∞ with ‖I−P‖ < 1+‖P‖, for example with ‖I−P‖ < 2. Then PH^∞ ≅ H^∞. If ‖I−P‖ = 2, then PH^∞ ≅ H^∞, or ‖P‖ = 1 and PH^∞ is 1-injective.  
(g) Hence the kernel of a projection of norm < 2 is {0} or ≅ H^∞, and the kernel of a projection of norm 2 is {0}, or ≅ H^∞, or 1-injective. If U ∈ L(H^∞), U² = I, ‖U‖ ≤ 3, then each of the spaces {f : Uf = f}, {f : Uf = −f} is {0}, or ≅ H^∞, or 1-injective; the last case is possible only if ‖U‖ = 3.

In terms of the measures, ρ(ζ) = μ_ζ({ϑ(ζ)}) and D(ζ) = Σ_{|x|=1}|μ_ζ({ϑ = x})|²; for ϑ(z) = z, D(ζ) ≠ 0 means that μ_ζ has an atom. In (a) the w\*-continuity cannot be omitted: consider f ↦ ℓ(f)1, where ℓ is a character of H^∞ with ℓ(z) = 1. If X ≅ H^∞, then id_{H^∞} = bPa for some a,b, and for this operator and ϑ(z) = z we have ρ = 1. So the vanishing of ρ for ϑ(z) = z and all operators bPa is an exact form of the condition "X ≇ H^∞", i.e. "the A_k do not factor uniformly through X". The operators T in (e) form the largest proper ideal of L(H^∞), and it is closed: this follows from [I, Remark 1.3], where it is shown (this is due to Bourgain) that the identity factors through T_1 or T_2 if T_1+T_2 = I (if b(T_1+T_2)a = I, apply this to bT_1a and bT_2a); and the closure of a proper ideal is a proper ideal. (The set of all operators on a Banach space through which the identity does not factor was introduced by D. Dosev and W. B. Johnson, *Commutators on l_∞*, Bull. London Math. Soc. 42 (2010), 155–169 (quoted after the next paper). That it is a maximal ideal if and only if the identity factors through T or through I−T for every T, and that it is then the only maximal ideal, is Proposition 2.6 of A. Acuaviva and T. Kania, arXiv:2605.21711v1 (20 May 2026).) In particular, for every bounded projection P in H^∞ at least one of the spaces PH^∞, ker P is ≅ H^∞ (primarity, Bourgain). What (g) adds is that the kernel is ≅ H^∞ if P ≠ I and ‖P‖ < 2. The number 2 is best possible in (f) and (g): there are projections P of norm one with PH^∞ ≅ l^∞ (Remark 2.1 (b)); then ‖I−P‖ = 2 by (e), and the kernel of I−P is ≅ l^∞.

**Theorem 16.** Let P be a w\*-continuous projection in H^∞, X = PH^∞, and let μ_ζ be its representing measures.  
(a) The following are equivalent: (i) X_\* has the Radon–Nikodým property; (i') X_\* has the analytic Radon–Nikodým property, i.e. every bounded analytic function D → X_\* has radial limits in norm a.e. on T; (ii) there is a strongly measurable κ : T → L^1/H^1_0 with Pf(ζ) = ⟨f,κ(ζ)⟩ a.e. for every f ∈ H^∞; (iii) μ_ζ ≪ m for a.e. ζ.  
(b) If they hold, then X is w\*-isomorphic to a w\*-complemented subspace of (ΣA_{n_i})\_∞ for some n_1,n_2,… ∈ ℕ. In particular X_\* has the Schur property.  
(c) If dim X = ∞, then X ≅ l^∞ if and only if X_\* ≅ l^1; and in this case (i)–(iii) hold.

**Theorem 17.** Let P be a bounded projection of H^∞ onto X.  
(a) If P is w\*-continuous and the singular part of μ_ζ is purely atomic for a.e. ζ, then X ≅ H^∞, or (i)–(iii) of Theorem 16 hold and X is w\*-isomorphic to a w\*-complemented subspace of a space (ΣA_{n_i})\_∞.  
(b) This applies if there are measurable functions ρ on T and K on T×T with ∫|K(ζ,η)|dm(η) < ∞ for a.e. ζ, such that for every f ∈ H^∞

(0.1) Pf(ζ) = ρ(ζ)f(ζ)+∫K(ζ,η)f(η)dm(η) for a.e. ζ ∈ T.

Then P is automatically w\*-continuous, and ρ takes a.e. only the values 0 and 1; X ≅ H^∞ if ρ ≠ 0 on a set of positive measure, and (i)–(iii) hold if ρ = 0 a.e.  
(c) It also applies if P is the restriction to H^∞ of a bounded operator P̃ in L²(T) which has off the diagonal a measurable kernel K with |K(ζ,η)| ≤ C|ζ−η|^{-1}; this means that, for every f ∈ L²(T), P̃f(ζ) = ∫K(ζ,η)f(η)dm(η) for a.e. ζ outside of the support of f. No smoothness of K is needed.

**Proposition 18.** Let X be a complemented subspace of H^∞.  
(a) Every finite decomposition of X with unconditional constant M is an l^∞-sum, up to a constant which depends only on M and the norm of the projection (formula (U) in Section 5). If X is isomorphic to the dual of a space V with an unconditional finite-dimensional Schauder decomposition V = ⊕V_n, then X ≅ (ΣV_n\*)\_∞, and X ≅ l^∞ if moreover sup dim V_n < ∞ and dim X = ∞.  
(b) If X is isomorphic to a C\*-algebra, then X is finite-dimensional or ≅ l^∞.

For a nonconstant inner function θ let K_θ^∞ = H^∞∩θ·conj(H^∞\_0) = {f ∈ H^∞ : f ⊥ θH²}. Let S\*f = (f−f(0))/z. CN means: finite product of interpolating Blaschke products and single Blaschke factors. h_w(ζ) = (ζ−w)/(1−w̄ζ).

**Theorem 19.** Let θ be a nonconstant inner function. The following are equivalent.  
(i) K_θ^∞ is complemented in H^∞.  
(ii) K_θ^∞ is complemented in L^∞(T).  
(iii) K_θ^∞ is finite-dimensional or ≅ l^∞.  
If they hold, then θ is a CN Blaschke product. Hence, by Aleksandrov's theorem: if X is a w\*-closed subspace of H^∞ with S\*X ⊂ X and X is complemented in H^∞, then X = H^∞, or dim X < ∞, or X ≅ l^∞.

The projection in (i) is arbitrary. The case "K_θ^∞ complemented and ≅ H^∞" does not occur, by (i) ⟹ (iii): H^∞ is not ≅ l^∞, because l^∞ is injective and H^∞ is not complemented in L^∞(T) (Rudin).

**Theorem 20 (a necessary condition on the zeros).** Let Λ be the zero sequence of θ, with multiplicities. If K_θ^∞ is complemented in H^∞, then

(L) sup_{w∈D} Σ_{λ∈Λ} (1−|h_w(λ)|²)·log(e/(1−|h_w(λ)|²)) < ∞.

(Without the logarithm this is the condition CN.) For example, if θ is divisible, for infinitely many N, by B_N∘h_{w_N}, where B_N(z) = (z^N−½)/(1−½z^N) and w_N ∈ D, then K_θ^∞ is not complemented; there are CN products θ of this kind.

We do not know which CN products give complemented spaces. In a supplement to this note, [`NOTE-MODEL-SPACES.md`](NOTE-MODEL-SPACES.md), which is not used here, it is shown that (L) is not sufficient; that two conditions (the uniform Frostman condition; CN with zeros in finitely many Stolz angles) are sufficient; and that the property "K_θ^∞ is complemented" is not inherited by divisors of θ. If K_θ^∞ is not complemented, we make no statement on its isomorphism type.

A second supplement, [`NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md`](NOTE-EQUIVALENT-FORM-W-STAR-PROJECTIONS.md), which is not used here either, contains an equivalent form of the conjecture for w\*-continuous projections (see Section 9, item 3), the dichotomy for complemented subspaces X of H^∞ which are isomorphic to a complemented subspace of L_∞(μ;L_p), 1 ≤ p < ∞, and an example which shows that the missing implication is false for operators which are not projections. A third supplement, [`NOTE-NORM-CLOSE-TO-ONE-AND-DISC-ALGEBRA.md`](NOTE-NORM-CLOSE-TO-ONE-AND-DISC-ALGEBRA.md), uses Section 1 of this note: it treats the projections of norm one in the disc algebra, and it shows that the description of Theorem 14 holds for every X with inf ‖P‖ = 1, the infimum over all projections P of H^∞ onto X. A fourth supplement, [`NOTE-ROTATION-INVARIANT-SUBSPACES.md`](NOTE-ROTATION-INVARIANT-SUBSPACES.md), treats the ranges of projections which are made from symmetric convolution semigroups on T; this is an H^∞-analogue of Acuaviva's counterexamples for L^1[0,1]. These spaces are ≅ H^∞ or ≅ l^∞, and a simple condition decides which. It also shows that every w\*-closed, rotation-invariant, complemented subspace of H^∞(D;ℂ^N) is finite-dimensional or ≅ H^∞.

## 1. Projections of norm one: proof of Theorem 14

K is the maximal ideal space of L^∞(T); so L^∞(T) = C(K), H^∞ ⊂ C(K), and M(K) = C(K)\* is the space of regular Borel measures on K. K is extremally disconnected, and its clopen subsets correspond to the measurable subsets of T modulo null sets. L^1(T) ⊂ M(K). For a measure μ and a set E of functions, μ ⊥ E means ∫f dμ = 0 for f ∈ E. Let r = (r_1,…,r_d) be an ℝ^d-valued measure on K, r = βρ with ρ ≥ 0 and a bounded Borel map β : K → ℝ^d, and let N : ℝ^d → ℂ be continuous and positively homogeneous of degree 1. Then N(r) := N(β)ρ does not depend on the choice of β,ρ. A ℂ^d-valued measure is regarded as an ℝ^{2d}-valued one.

### 1.1. The key lemma

**Lemma 1.1.** Let r_1,…,r_d ∈ M(K) be real measures, r_j ⊥ H^∞, and let N : ℝ^d → ℂ be continuous, odd, and positively homogeneous of degree 1. Then N(r_1,…,r_d) ⊥ H^∞.

(A real function in L^1(T) which annihilates H^∞ is 0. So the lemma concerns measures on K which do not belong to L^1(T).)

*Proof. (a) Reduction.* On the unit sphere N is a uniform limit of odd polynomials. An odd polynomial is a sum of homogeneous polynomials of odd degrees, and we may multiply these by powers of |x|². So N is, uniformly on the sphere, a limit of functions p(x)/|x|^{2k}, where p is a homogeneous polynomial of degree 2k+1 with complex coefficients. As |N(r)−N'(r)| ≤ sup_{|x|=1}|N−N'|·|r|, we may assume that N(x) = p(x)/|x|^{2k}. If d = 1, N is linear and the assertion is trivial; let d ≥ 2. For z = x+iy ∈ ℂ^d (x,y ∈ ℝ^d) let |z|² = Σ|z_j|² and z·z = Σz_j². Then N(z) = p(z)/(z·z)^k is holomorphic in {z·z ≠ 0} and homogeneous of degree 1.

*(b) A plurisubharmonic function.* *Claim: for every δ ∈ (0,1) there are C_δ and a continuous plurisubharmonic function 𝓊 on ℂ^d×{w ∈ ℂ : |w| < 2} with |𝓊(z,w)| ≤ C_δ|z| and*

(1.1) 𝓊(x+iy,w) ≤ Re(wN(x))+C_δ|y|+4δ|z| (z = x+iy, |w| ≤ 1).

Let q(z) = |z·z|/|z|² ∈ [0,1], and let χ(z) ∈ [0,1] be a smooth function of q(z)², χ = 0 for q ≤ 1/4, χ = 1 for q ≥ 1/2. Let

𝓋(z) = −|x∧y|²/(|y||z|²) (y ≠ 0), 𝓋(z) = 0 (y = 0), where |x∧y|² = |x|²|y|²−(x·y)² = (|z|⁴−|z·z|²)/4.

So −|y| ≤ 𝓋 ≤ 0. With constants C_1,C_2 ≥ 0 to be chosen we put 𝓊(0,w) = 0 and

𝓊(z,w) = χ(z)Re(wN(z))+C_1𝓋(z)+C_2|y|+δ|z|+δ|z|e^{|w|²}.

χN is homogeneous of degree 1 (for factors t > 0) and smooth in ℂ^d∖{0}, so it is a Lipschitz function; it is equal to N on ℝ^d. So |χ(z)N(z)−N(x)| ≤ C|y|, and (1.1) follows, since C_1𝓋 ≤ 0 and 1+e < 4. The continuity and the bound |𝓊| ≤ C_δ|z| are clear.

*Points with y ≠ 0.* There 𝓊 is smooth, and we show that its Levi form is ≥ 0. Let ℒ(φ;a,b) be the Levi form of φ in the direction (a,b) ∈ ℂ^d×ℂ. Put e = y/|y| and a = αe+a', a'·e = 0; so |a|² = |α|²+|a'|². A denotes constants which depend only on N, χ, d.

(i) χRe(wN) is pluriharmonic where q > 1/2, and 0 where q < 1/4. In U = {1/4 ≤ q ≤ 1/2} its Levi form is ≥ −A(|a|²/|z|+|a||b|), by homogeneity in z and because it is real-linear in w.

(ii) ℒ(|y|;a) = ¼(Hess|y|(Re a)+Hess|y|(Im a)) = |a'|²/(4|y|).

(iii) ℒ(|z|;a) ≥ |a|²/(4|z|); and ℒ(|z|e^{|w|²};a,b) ≥ |z||b|², because |z|e^{|w|²} = exp(log|z|+|w|²) and log|z| is plurisubharmonic.

(iv) ℒ(𝓋;αe) = 2|y|R⁴|α|²/|z|⁶ ≥ 0, where R = |x−(x·e)e|. Indeed on the complex line z+ℂe, with the coordinates t = x·e, s = |y| > 0, we have 𝓋 = −sR²/(R²+t²+s²) with constant R, and (∂\_t²+∂\_s²)(−s/(1+t²+s²)) = 8s/(1+t²+s²)³. In U, |x∧y|² ≥ (3/16)|z|⁴ and |x∧y| = R|y|; so |y| and R are ≥ (√3/4)|z|, and ℒ(𝓋;αe) ≥ c_1|α|²/|z| with a numerical c_1 > 0.

(v) ℒ(𝓋;a) ≥ ℒ(𝓋;αe)−A|α||a'|/|z|−A|a'|²/|y|. Indeed 𝓋 = f/|z|² with f = (x·y)²/|y|−|x|²|y|, and D_x²f = O(|y|), D_xD_yf = O(|x|), D_y²f = O(|x|²/|y|), D_xf = O(|x||y|), D_yf = O(|x|²), f = O(|x|²|y|). So D_x²𝓋 and D_xD_y𝓋 are O(1/|z|), D_y²𝓋 = O(1/|y|). As f is homogeneous of degree 1 in y, D_y²f(e,·) = 0; so D_y²𝓋(e,·) = O(1/|z|).

At a point of U we use A|a||b| ≤ δ|z||b|²+A²|a|²/(4δ|z|). Choose C_1 with C_1c_1 ≥ A+A²/(4δ). Then the terms −(A+A²/(4δ))|α|²/|z| from (i) are absorbed by C_1ℒ(𝓋;αe), and −δ|z||b|² by (iii). Further C_1A|α||a'|/|z| ≤ δ|α|²/(4|z|)+C_1²A²|a'|²/(δ|z|), and the first summand is absorbed by δℒ(|z|;a). All remaining negative terms are ≥ −C_3|a'|²/|y| with C_3 = C_3(C_1,A,δ), because |y| ≤ |z|; they are absorbed by C_2ℒ(|y|;a) if C_2 ≥ 4C_3. We put C_2 := max(4C_3,C_1); that C_2 ≥ C_1 is needed at the points with y = 0. Outside of U the term (i) is ≥ 0, and the same argument applies. So 𝓊 is plurisubharmonic where y ≠ 0.

*Points with y = 0.* Consider 𝓊 on a complex line λ ↦ (x_0+λa,w_0+λb), x_0 ∈ ℝ^d, near λ = 0. If a = 0, it is subharmonic in λ. If a ≠ 0 is not a complex multiple of a real vector, then Im(λa) ≠ 0 for λ ≠ 0, and the function is continuous, and subharmonic for λ ≠ 0; so it is subharmonic. In the remaining case we may assume that a is real. Then y = (Im λ)a and C_1𝓋+C_2|y| = |a||Im λ|(C_2−C_1H) with H = (|x|²−(x·a)²/|a|²)/|z|², 0 ≤ H ≤ 1, and H is smooth where z ≠ 0; the other terms of 𝓊 are smooth near real points z ≠ 0. So, where z ≠ 0, the distributional Laplacian of 𝓊 on this line is the sum of its values off the real axis, which are ≥ 0, and of the measure 2|a|(C_2−C_1H)dt on the real axis, which is ≥ 0 if C_2 ≥ C_1. The point with z = 0 (there is at most one) is removable, because 𝓊 is continuous. This proves the claim.

*(c) An inequality.* Let g = (g_1,…,g_d), g_j ∈ H^1, g_j(0) = 0, and h ∈ H^∞, ‖h‖ ≤ 1. Then 𝓊(g,h) is subharmonic in D, |𝓊(g,h)| ≤ C_δ|g|, and it is 0 at 0. We integrate over |ζ| = r and let r → 1. As g(rζ) → g(ζ) a.e. and in L^1, h(rζ) → h(ζ) a.e. and |𝓊(g,h)| ≤ C_δ|g|, the integrals converge: 0 ≤ ∫\_T𝓊(g,h)dm. By (1.1)

(1.2) Re∫hN(Re g)dm ≥ −C_δ‖Im g‖\_1−4δ‖g‖\_1.

*(d) Passage to measures.* Let r = βρ, ρ = |r| (total variation for the Euclidean norm), h ∈ H^∞, ‖h‖ ≤ 1, ε ∈ (0,1). C denotes constants which depend only on N, d, ‖r‖, not on ε, δ and the number n below. We may take β to be a bounded Borel function. Divide K into finitely many Borel sets such that for suitable b_i ∈ ℝ^d, h_i ∈ ℂ we have |β−b_i| ≤ ε and |h−h_i| ≤ ε on the i-th of them. As ρ is inner regular, these sets contain compact sets E_1,…,E_n with ρ(K∖∪E_i) ≤ ε; and the E_i are disjoint. There are disjoint clopen sets W_i ⊃ E_i with |h−h_i| ≤ 2ε on W_i. Let ρ_i = ρ|\_{E_i}. Then r = Σb_iρ_i+e with a real measure e, ‖e‖ ≤ Cε. By the Hahn–Banach theorem ρ_i is the w\*-limit of a net of functions l_i^γ ∈ L^1(T), l_i^γ ≥ 0, which vanish outside W_i (considered as a subset of T) and have ∫l_i^γdm = ρ_i(K) (if ρ_i = 0, we take l_i^γ = 0); and e is the w\*-limit of a net of real functions e^γ with ‖e^γ‖\_1 ≤ Cε. We may use the same index set. So g^γ := Σb_il_i^γ+e^γ → r w\*, and ∫h'g_j^γdm → ∫h'dr_j = 0 for h' ∈ H^∞. This means that the classes of g^γ in (L^1/H^1_0)^d converge weakly to 0. By Mazur's theorem there is a convex combination g' of the g^γ (the same for all coordinates) whose class has norm ≤ ε. We take the same convex combination of the tuples (l_1^γ,…,l_n^γ,e^γ); it preserves the signs, the sets W_i, the integrals ρ_i(K) and the bound for e^γ. So g' = Σb_il_i+e', where l_i ≥ 0 vanishes outside W_i, ∫l_idm = ρ_i(K), e' is real and ‖e'‖\_1 ≤ Cε; and there is g as in (c) with ‖g−g'‖\_1 ≤ Cε. As g' is real, ‖Im g‖\_1 ≤ Cε, ‖Re g−Σb_il_i‖\_1 ≤ Cε and ‖g‖\_1 ≤ C. N is a Lipschitz function, and N(Σb_il_i) = ΣN(b_i)l_i, because the l_i ≥ 0 have disjoint supports. So

∫hN(Re g)dm = Σ_iN(b_i)h_iρ_i(K)+O(ε) = ∫h dN(r)+O(ε),

and (1.2) gives Re∫h dN(r) ≥ −C(1+C_δ)ε−4δC. Let first ε → 0 and then δ → 0. So Re∫h dN(r) ≥ 0 for all h in the unit ball of H^∞. Replacing h by ch, |c| = 1, we get ∫h dN(r) = 0. ∎

**Corollary 1.2.** There are no three probability measures on K which are pairwise mutually singular and coincide on H^∞.

*Proof.* Let ν_1,ν_2,ν_3 be such measures. Then r_1 = ν_1−ν_2 and r_2 = ν_2−ν_3 are real and annihilate H^∞. (r_1,r_2) has the densities (1,0), (−1,1), (0,−1) with respect to ν_1, ν_2, ν_3. No two of these vectors are proportional; so there is a continuous, odd, homogeneous N with N(1,0) = 1, N(−1,1) = N(0,−1) = 0. By Lemma 1.1 N(r_1,r_2) = ν_1 annihilates H^∞. But ν_1(1) = 1. ∎

### 1.2. The framework

A complex Banach space is 1-injective if and only if it is isometric to C(S) with S compact and extremally disconnected (Nachbin, Goodner, Kelley; Hasumi for complex scalars). So C(K) is 1-injective. Let P be a projection in H^∞ with ‖P‖ = 1, X = PH^∞ ≠ {0}.

**Lemma 1.3.** There is a projection Φ in C(K) with ‖Φ‖ = 1 and Φ|\_{H^∞} = P.

*Proof.* Let ℱ be the set of all contractions φ of C(K) with φ|\_X = id. For φ ∈ ℱ let p_φ(a) = ‖φ(a)‖. By Zorn's lemma there is φ ∈ ℱ for which p_φ is minimal (lower bounds of chains are given by w\*-limits in L^∞(T) along ultrafilters). Let ψ be a w\*-limit of (1/n)Σ_{j=1}^nφ^j along a free ultrafilter. Then ψ ∈ ℱ and p_ψ ≤ p_φ, so p_ψ = p_φ. Hence

‖φ(a−φ(a))‖ = ‖ψ(a−φ(a))‖ ≤ limsup_n‖(φ(a)−φ^{n+1}(a))/n‖ = 0,

i.e. φ² = φ. Let Y = φ(C(K)) ⊃ X. If τ is a contraction of Y with τ|\_X = id, then τφ ∈ ℱ and p_{τφ} ≤ p_φ, so p_{τφ} = p_φ; hence τ is isometric, and τφ is minimal, hence idempotent. So τ² = τ, and τ = id_Y. Now let P̃ : C(K) → C(K) be an extension of P : H^∞ → X ⊂ C(K), ‖P̃‖ = 1. Then φP̃|\_Y is a contraction of Y which is the identity on X; so it is id_Y. Hence Φ = φP̃ is a projection onto Y, ‖Φ‖ = 1, and Φ|\_{H^∞} = φP = P. ∎ (Added on 31 December 2026: the first part of this proof, up to "τ = id_Y", is essentially an argument of R. Kaufman; see "Projections of norm one" in Section 10.)

Let Y be the range of Φ. It is 1-injective; let Ψ be a linear isometry of C(S) onto Y, S extremally disconnected, and V = Ψ(1). For s ∈ S let μ_s ∈ M(K) represent the functional a ↦ (Ψ^{-1}Φa)(s) on C(K). Then ‖μ_s‖ ≤ 1, |V| ≤ 1 and ∫V dμ_s = 1. So ν_s := Vμ_s = |μ_s| is a probability measure, |V| = 1 on S_s := supp ν_s, and μ_s = V̄ν_s.

*(1) For b ∈ C(S) we have Ψ(b) = b(s)V on S_s.* For a Borel set E ⊂ K let ξ_E(b) = ∫\_EΨ(b)dμ_s. Then ξ_E+ξ_{K∖E} = δ_s, ‖ξ_E‖ ≤ ν_s(E), ‖ξ_{K∖E}‖ ≤ ν_s(K∖E). As δ_s is an extreme point of the unit ball of C(S)\*, ξ_E = ν_s(E)δ_s. So Ψ(b)V̄ = b(s) ν_s-a.e., hence on S_s.

*(2) S_s∩S_t = ∅ for s ≠ t* (take b with b(s) = 1, b(t) = 0). *For a ∈ C(K) the function s ↦ ∫a dν_s = (Ψ^{-1}Φ(aV))(s) is continuous.*

*(3)* Let G be the closure of ∪S_s. Then |V| = 1 on G, and there is a continuous map π : G → S with Ψ(b) = (b∘π)V on G for b ∈ C(S), π = s on S_s. (If k ∈ G is the limit of k_i ∈ S_{s_i}, and s_i → s for a subnet, then (Ψ(b)V̄)(k) = lim b(s_i) = b(s) for all b; so s depends only on k. π is continuous, because b∘π = Ψ(b)V̄ is continuous on G for every b ∈ C(S).) For μ ∈ M(S) let ν_μ ∈ M(K) be defined by ∫a dν_μ = ∫(∫a dν_s)dμ(s). It is carried by G, and

(1.3) ν_{kμ} = (k∘π)ν_μ, ∫(k∘π)dν_μ = ∫k dμ for bounded Borel functions k on S.

For k ∈ C(S) this holds, because ∫a·(k∘π)dν_s = k(s)∫a dν_s. (Here a ∈ C(K), and a·(k∘π) is defined on G, which carries all ν_μ; extend it to an element of C(K) by Tietze's theorem.) For Borel functions k use k_i ∈ C(S) with k_i → k in L^1(|μ|), |ν_μ| ≤ ν_{|μ|}, and the fact that the image of ν_{|μ|} under π is |μ|.

For f ∈ X let f̃ = Ψ^{-1}f ∈ C(S); so f = f̃(s)V on S_s, f = (f̃∘π)V on G, and ‖f̃‖ = ‖f‖. X̃ = {f̃ : f ∈ X}; this space is closed, because it is isometric to X. For h ∈ H^∞ let ĥ(s) = ∫h dν_s and h^♯(s) = ∫hV dν_s; these functions are in C(S). For f ∈ X, h ∈ H^∞ we have, because (Ph)\~(s) = ∫h dμ_s,

(1.4) (Ph)\~(s) = ∫hV̄dν_s, (P(hf))\~ = ĥf̃, (hf)^ = h^♯f̃.

Let ℳ be the closed subalgebra of C(S) generated by the functions ĥ, h ∈ H^∞. Then 1 = 1̂ ∈ ℳ, and ℳX̃ ⊂ X̃ by (1.4). Let 𝒞 be the C\*-algebra generated by ℳ in C(S). *We shall show: if X ≇ H^∞, then 𝒞X̃ ⊂ X̃.*

### 1.3. Degenerate points

Let D_0 = {s ∈ S : h^♯(s) = 0 for all h ∈ H^∞}, a closed set.

**Lemma 1.4.** Let μ ∈ M(S), |μ|(S∖D_0) = 0 and μ ⊥ X̃. Then cμ ⊥ X̃ for all c ∈ 𝒞.

*Proof.* 𝒞 is the closed span of the products m_1m̄_2, m_i ∈ ℳ. If m ∈ ℳ, then mμ ⊥ X̃. So it is enough to show that m̄μ ⊥ X̃ for m ∈ ℳ and every μ as in the lemma; for m̄μ is then again a measure as in the lemma, and the statement can be repeated. Let μ = w|μ|, |w| = 1, Λ = ν_{|μ|} ≥ 0, W = w∘π, m' = m∘π on G. Put

G_1 = WV̄Λ = V̄ν_μ, G_2 = m'G_1 = V̄ν_{mμ}.

For h ∈ H^∞ we have by (1.3) and (1.4) ∫h dG_1 = ∫(Ph)\~dμ = 0 and ∫h dG_2 = ∫m·(Ph)\~dμ = 0. Moreover Ḡ_1 = W̄VΛ and Ḡ_2 = m̄'W̄VΛ, so ∫h dḠ_1 = ∫h^♯w̄d|μ| = 0 and ∫h dḠ_2 = ∫h^♯·conj(mw)d|μ| = 0, because h^♯ = 0 on D_0. So the real and imaginary parts of G_1 and G_2 are real measures which annihilate H^∞. Let ψ ∈ C_c(ℂ) and N(w_1,w_2) = w_1ψ(w_2/w_1) for w_1 ≠ 0, N(0,w_2) = 0. This function on ℂ² = ℝ⁴ is continuous (|N| ≤ |w_1|sup|ψ|), odd, and homogeneous of degree 1. By Lemma 1.1, N(G_1,G_2) = WV̄ψ(m')Λ annihilates H^∞. For f ∈ X we have f = (f̃∘π)V on G, so by (1.3)

0 = ∫f dN(G_1,G_2) = ∫(f̃∘π)Wψ(m')dΛ = ∫f̃ψ(m)dμ.

Choose ψ with ψ(t) = t̄ on the compact set m(S). ∎

### 1.4. Non-degenerate points

For f ∈ X and u ∈ H^∞ the function k = f̃u^♯ = (uf)^ is in ℳ. Let 𝒥_k be the closure of kℳ; it is a closed ideal of ℳ.

**Lemma 1.5.** If 𝒥_k is not self-adjoint for some k = f̃u^♯, f ∈ X, u ∈ H^∞, then X ≅ H^∞.

*Proof.* We show that the A_n factor uniformly through X, and then use [I, Theorem 1]. We write 𝒥 = 𝒥_k. ℬ := ℂ1+𝒥 is a closed subalgebra of C(S), and it is not self-adjoint. (If 1 ∈ 𝒥, then ℬ = 𝒥. If 1 ∉ 𝒥 and ℬ were self-adjoint, then 𝒥 would be the kernel of a character of a commutative C\*-algebra, hence self-adjoint.) So there is g_0 ∈ ℬ with ḡ_0 ∉ ℬ, and Steps 1 and 2 of the proof of [I, Proposition 2.1] apply to ℬ (the separation of points is used there only to find g_0). They give a measure τ on S and functions f_i ∈ ℬ, ‖f_i‖ ≤ 1, which converge |τ|-a.e. to a Borel function F, |F| ≤ 1, such that

(1.5) ∫gφ(F)dτ = 0 (g ∈ ℬ, φ ∈ A(D)),

and the restriction to T of the image F_\*(τ) is s·m with s ≠ 0 in L^1.

(i) *For j ∈ 𝒥 the restriction of F_\*(jτ) to T is absolutely continuous.* This follows from (1.5) with g = j as in Step 2 there.

(ii) *There is j ∈ 𝒥 with F_\*(j²τ)|\_T ≠ 0.* Write f_i = c_i+j_i with j_i ∈ 𝒥, where c_i = 0 if 1 ∈ 𝒥, and |c_i| ≤ 1 otherwise, because then c+j ↦ c is a character of ℬ. We may assume c_i → c. If F_\*(j_i²τ)|\_T = 0 for all i, then ∫\_{|F|=1}φ(F)(f_i−c_i)²dτ = 0 for φ ∈ C(T), and i → ∞ gives ∫\_Tφ(ζ)(ζ−c)²s(ζ)dm(ζ) = 0 for all φ, so s = 0, a contradiction.

(iii) Since kℳ is dense in 𝒥 and j ↦ F_\*(j²τ)|\_T is norm continuous, there is m_1 ∈ ℳ with F_\*(k²m_1²τ)|\_T = s'm, s' ≠ 0 (k²m_1² ∈ 𝒥, so (i) applies).

Now we argue as in Steps 3 and 4 there. Let σ_+ = F_\*|τ|, σ_+|\_T = t·m+σ_s, σ_s singular. Let u_0 ∈ T be a point at which the relations [I, (2.2)] hold with s' in the place of s, and with s'(u_0) ≠ 0, t(u_0) < ∞ (they hold a.e.); let w = ru_0, η = h_w(F), κ(ζ) = (1−|w|²)/(1−w̄ζ)². Let v_l be the coefficients of the de la Vallée-Poussin kernel, as in Step 4 there (v_l = 1 for 0 ≤ l ≤ n). For p ∈ A_n, g ∈ X, x ∈ T let a_i(p) ∈ X and b(g) ∈ A_{2n} be given by

a_i(p)\~ = f̃m_1·(p∘h_w∘f_i), b(g)(x) = Σ_{l=0}^{2n}v_lx^l∫g̃u^♯m_1k·η̄^{l+1}Fκ(F)dτ.

Here p∘h_w ∈ A(D), so p∘h_w∘f_i ∈ ℬ ⊂ ℳ has norm ≤ ‖p‖; hence f̃m_1·(p∘h_w∘f_i) ∈ ℳX̃ ⊂ X̃ and ‖a_i‖ ≤ ‖f‖‖m_1‖. By (1.4) g̃u^♯ = (ug)^ ∈ ℳ, and k ∈ 𝒥; so g̃u^♯m_1k ∈ 𝒥 ⊂ ℬ, and (1.5) gives ∫g̃u^♯m_1k·η^iFκ(F)dτ = 0 for i ≥ 0. Adding these terms with the factors v_lx^l, i = −l−1, l = −1,…,−2n, we get as in Step 4 there ‖b‖ ≤ ‖u‖‖m_1‖‖k‖(3t(u_0)+(4n+1)o(1)) as r → 1. For i → ∞, because f̃u^♯ = k,

b(a_i(z^j))(x) → Σ_{l=0}^{2n}v_lx^l∫k²m_1²·η^jη̄^{l+1}Fκ(F)dτ = v_jx^js'(u_0)+o(1) (r → 1; 0 ≤ j ≤ n).

So for every n and ε there are a = a_i and b with ‖ba−s'(u_0)ι_n‖ ≤ ε on A_n, and ‖a‖‖b‖ is bounded by a constant which does not depend on n and ε. ∎

### 1.5. X̃ is a 𝒞-module if X ≇ H^∞

**Lemma 1.6.** If X ≇ H^∞, then 𝒞X̃ ⊂ X̃.

*Proof.* By Lemma 1.5, 𝒥_k is self-adjoint for every k = f̃u^♯, f ∈ X, u ∈ H^∞.

*(a) 𝒞k ⊂ ℳ.* For m ∈ ℳ we have mk ∈ 𝒥_k, so conj(mk) ∈ 𝒥_k and m̄|k|² = conj(mk)·k ∈ 𝒥_k. As 𝒞 is the closed span of the products m_1m̄_2, 𝒞|k|² ⊂ 𝒥_k. 𝒥_k is a closed self-adjoint algebra; so t_n := |k|²/(|k|²+1/n) ∈ 𝒥_k. Let c ∈ 𝒞. As (|k|²+1/n)^{-1} = n(1−t_n), we have ct_nk = c|k|²·n(k−t_nk) ∈ 𝒥_k. Since t_nk → k uniformly, ck ∈ 𝒥_k ⊂ ℳ.

*(b)* Let X_0 = {g ∈ X̃ : 𝒞g ⊂ X̃}, a closed 𝒞-module, and I = {c ∈ 𝒞 : cX̃ ⊂ X_0}, a closed ideal of 𝒞. *For g ∈ X, u ∈ H^∞ we have g̃u^♯ ∈ I.* Indeed for f ∈ X, c ∈ 𝒞 we have c·g̃u^♯·f̃ = (c·f̃u^♯)·g̃ ∈ ℳX̃ ⊂ X̃ by (a).

*(c)* Let μ ∈ M(S), μ ⊥ X̃, and c ∈ 𝒞. We show that cμ ⊥ X̃; by the Hahn–Banach theorem this proves the lemma. Let (e_i) be an increasing approximate unit of I, 0 ≤ e_i ≤ 1. Then e_i increases to the indicator function of the open set O = {s : c'(s) ≠ 0 for some c' ∈ I} (e_ic' → c' gives e_i(s) → 1 if c'(s) ≠ 0). As |μ| is regular, the integrals of an increasing net of continuous functions converge to the integral of the supremum; so e_i → 1_O in L^1(|μ|). For f ∈ X the functions e_if̃ and ce_if̃ are in X_0 ⊂ X̃; so ∫e_if̃dμ = ∫ce_if̃dμ = 0, and in the limit μ|\_O ⊥ X̃, cμ|\_O ⊥ X̃. So μ|\_{S∖O} ⊥ X̃. By (b), if s ∉ O, then g̃(s)u^♯(s) = 0 for all g ∈ X, u ∈ H^∞. So S∖O is contained in the union of Z_0 = {s : g̃(s) = 0 for all g ∈ X} and D_0. The restrictions of μ to Borel subsets of Z_0, and their multiples, annihilate X̃. So μ_1 := μ|\_{S∖(O∪Z_0)} annihilates X̃; it is carried by D_0, and cμ_1 ⊥ X̃ by Lemma 1.4. Together cμ ⊥ X̃. ∎

### 1.6. End of the proof

Let X ≇ H^∞. Let Ω be the maximal ideal space of 𝒞 and q : S → Ω the natural map, which is continuous and onto; so 𝒞 = {c∘q : c ∈ C(Ω)}. For s,t ∈ S we have q(s) = q(t) if and only if ĥ(s) = ĥ(t) for all h ∈ H^∞, i.e. if and only if ν_s and ν_t coincide on H^∞. The supports S_s are pairwise disjoint. So by Corollary 1.2 *every fibre q^{-1}(ω) has at most two points*.

**Lemma 1.7.** For every finite-dimensional E ⊂ X and ε > 0 there are M ∈ ℕ, α : X → l^∞\_M and β : l^∞\_M → X with ‖α‖ ≤ 1, ‖β‖ ≤ 1+ε, ‖βαf−f‖ ≤ ε‖f‖ for f ∈ E.

*Proof.* We work with X̃. For ω ∈ Ω the space X_ω of the restrictions f̃|\_{q^{-1}(ω)}, f ∈ X, is a subspace of l^∞\_1 or l^∞\_2. So it is isometric to l^∞\_{d}, d = d(ω) ∈ {0,1,2}. Hence there are E_1,…,E_d ∈ X̃ and linear functionals e_1\*,…,e_d\* of norm 1 on X_ω such that on q^{-1}(ω) we have max|Σ_ia_iE_i| = max_i|a_i| for all a ∈ ℂ^d, and f̃ = Σ_ie_i\*(f̃|\_{q^{-1}(ω)})E_i for f ∈ X. As q is a closed map, there is an open set O_ω ∋ ω such that on q^{-1}(O_ω) we have |Σ_ia_iE_i| ≤ (1+ε)max|a_i| for a ∈ ℂ^d and |f̃−Σ_ie_i\*(f̃|\_{q^{-1}(ω)})E_i| ≤ ε‖f‖ for f ∈ E. Take a finite subcover O_{ω_j} and a partition of unity χ_j ∈ C(Ω) subordinate to it, write E_{ij}, e_{ij}\* for the objects which belong to ω_j, and put α(f) = (e_{ij}\*(f̃|\_{q^{-1}(ω_j)}))\_{i,j}, β(a)\~ = Σ_j(χ_j∘q)Σ_ia_{ij}E_{ij}. By Lemma 1.6 β(a) ∈ X, and the estimates are clear. ∎

*X is 1-injective.* Let Y_0 ⊂ Y_1 be Banach spaces, T : Y_0 → X, ‖T‖ ≤ 1. For a finite-dimensional F ⊂ Y_0 and ε > 0 take α, β from Lemma 1.7 with E = T(F). The M coordinates of αT : Y_0 → l^∞\_M extend to Y_1 with the same norms (Hahn–Banach), so αT extends to an operator Y_1 → l^∞\_M of norm ≤ 1; composing it with β we get T_{F,ε} : Y_1 → X with ‖T_{F,ε}‖ ≤ 1+ε and ‖T_{F,ε}y−Ty‖ ≤ ε‖y‖ for y ∈ F. Let T' : Y_1 → H^∞ be a w\*-limit of the T_{F,ε} along an ultrafilter which refines the natural order of the pairs (F,ε). Then ‖T'‖ ≤ 1 and T' = T on Y_0. So PT' : Y_1 → X is an extension of T, ‖PT'‖ ≤ 1.

So X is isometric to C(S') with S' extremally disconnected. If dim X = n < ∞, then X is isometric to l^∞\_n. If dim X = ∞, then X is a script-L_∞-space, and X ≅ l^∞ by [I, Theorem 6]. The two cases of the theorem exclude each other: otherwise H^∞ would be isomorphic to a 1-injective space, hence complemented in L^∞(T), which is false (Rudin). The statement on ker P is the first statement of Theorem 15(g); it follows from Theorem 15(e) alone, and the proof of (e) does not use Theorem 14. ∎

**Remark 1.8.** (1) *Where ‖P‖ = 1 is used.* In Section 1.2, and in the last lines of Section 1.6, where ‖P‖ > 1 would only give "injective" instead of "1-injective". In case (B) we have X = Y: since X is 1-injective, there is a contraction τ : Y → X with τ|\_X = id, and τ = id_Y by the proof of Lemma 1.3. For ‖P‖ > 1 we have no substitute for (1.4), which says that X is a module over an algebra of functions.

(2) *One complex variable.* Lemma 1.1 is a one-variable fact: in H^∞(D²) the space {z_2g(z_1) : g ∈ H^∞(D)} is the range of the projection h ↦ z_2·(∂\_2h)(z_1,0), which has norm one. Here |z̃_2| = 1 on S, because |z_2| = |V| = 1; and D_0 = S, because (1.4), used twice, gives h^♯z̃_2² = (P(hz_2²))\~ = 0 for h ∈ H^∞(D²). But X̃ = z̃_2ℳ, and ℳ ≅ H^∞(D) is not self-adjoint; so X̃ is not a 𝒞-module, and Lemma 1.4 fails. Corollary 1.2 and Theorem 14 are false in H^∞(D²), too: Ph = ∂\_1h(0)z_1+∂\_2h(0)z_2 is a projection of norm one, because |a+cb| = |(d/dζ)h(ζ,cζ)|\_{ζ=0}| ≤ ‖h‖ for a = ∂\_1h(0), b = ∂\_2h(0), |c| = 1, and its range is isometric to l^1_2. (Added on 31 December 2026: this is the case d = 2, p = ∞ of the projection in the proof of Proposition 4.1, p. 7, in the paper of Lancien, Randrianantoanina and Ricard which is quoted in Section 10.) (For Corollary 1.2 take the normalised restrictions of the Haar measure of T² to three disjoint sets {(ζ,cζ) : ζ ∈ T, c ∈ I_j}, where I_1,I_2,I_3 ⊂ T are disjoint arcs. On H^∞(D²) each of them is the functional h ↦ h(0), because for a.e. c the function z ↦ h(z,cz) is in H^∞(D) and has the boundary values h(ζ,cζ).) Lemma 1.1 cannot be extended to even functions N: by (3) there are two disjoint probability measures ν_1,ν_2 on K which coincide on H^∞, and for N(t) = |t| we have N(ν_1−ν_2) = ν_1+ν_2.

(3) *Fibres of q with two points occur.* Let Q = {x+iy : x > 0, 0 < y < 1}, f_1(z) = (z/(z+1))³exp(iz²), f_2(z) = (z/(z+1))³exp(−i(z−i)²). On the lower side of Q |f_1| = |z/(z+1)|³ and |f_2| = |z/(z+1)|³e^{−2x}; on the upper side the roles are exchanged; and |f_1|+|f_2| ≤ 1 on ∂Q, hence in Q. (On the lower side (1+1/x)³ ≥ 1+3/x ≥ 1+e^{−2x}. On the upper side |(z+1)/z|³ = (1+(2x+1)/(x²+1))^{3/2} ≥ 1+(3/2)(2x+1)/(x²+1) ≥ 1+e^{−2x}. On the side x = 0 we have |z/(z+1)|³ < ½.) Let LIM be the limit along a free ultrafilter of the means over 0 < x < R, R → ∞, and

Pf = LIM(f(x)·conj f_1(x))·f_1+LIM(f(x+i)·conj f_2(x+i))·f_2 (f ∈ H^∞(Q)).

Then P is a projection of norm one onto span{f_1,f_2} ≅ l^∞\_2. For the projection Φ given by the same formula S has two points; ν_1, ν_2 are the means over the lower and over the upper side, and they coincide on H^∞(Q) by Cauchy's theorem. So the bound in Corollary 1.2 is the best possible.

(4) *Another form of Lemma 1.1.* Let ℛ be the space of the real measures on K which annihilate H^∞; it is the dual of the real Banach space L^∞\_ℝ(T)/clos(Re H^∞). *ℛ is isometric to a space L^1(ν).* Indeed, the functions N_k(x,y) = sgn(y)·min(|x|,k|y|) are odd, homogeneous and continuous; so N_k(r_1,r_2) ∈ ℛ for r_1,r_2 ∈ ℛ, and for k → ∞ we get |r_1|·sgn(r_2) ∈ ℛ (sgn(r_2) is the sign of the density, sgn(0) = 0). For r,h ∈ ℛ also r·1_{h≠0} = ||r|·sgn(h)|·sgn(r) ∈ ℛ. Let (h_i) be a maximal family of pairwise singular elements ≠ 0 of ℛ. Let r ∈ ℛ. The measures r·1_{h_i≠0} are pairwise singular, only countably many of them are ≠ 0, and their sum converges in norm; so r−Σ_ir·1_{h_i≠0} is in ℛ. It is singular to all h_i; so it is 0. Hence ℛ is the l^1-sum of the spaces ℛ_i = {r ∈ ℛ : r ≪ |h_i|}, and {r·sgn(h_i) : r ∈ ℛ_i} is a closed sublattice of L^1(|h_i|) which contains the constants, i.e. a space L^1(𝒜_i,|h_i|) with a σ-algebra 𝒜_i. This remark is not used below.

## 2. Which ranges occur: examples

**Remark 2.1.** (a) *w\*-continuous projections.* If P is w\*-continuous, ‖P‖ = 1 and dim PH^∞ > 1, then PH^∞ is isometric to H^∞ by [II, Theorem 13]. The range does not determine P [II, Remark 8.2].

(b) *Without w\*-continuity the ranges l^∞\_n and l^∞ do occur.* Let ζ ∈ T and let χ_ζ(f) be a limit of f(rζ), r → 1, along an ultrafilter. Then Pf = χ_1(f)(1+z)²/4+χ_{−1}(f)(1−z)²/4 is a projection of norm one, because |1+z|²+|1−z|² ≤ 4, and its range is isometric to l^∞\_2. For an infinite-dimensional example we consider functions of w in the upper half-plane. For j ≥ 1 let t_j = exp(iπw/2^j), φ_j = ((1−t_j)/2)², ψ_j = ((1+t_j)/2)², F_j = ψ_1⋯ψ_{j−1}φ_j, and let χ_j be a functional as above for the boundary point 2^j. Then Pf = Σ_jχ_j(f)F_j is a projection of norm one, and a ↦ Σa_jF_j is an isometry of l^∞ onto its range. Indeed |φ_j|+|ψ_j| = (1+|t_j|²)/2 ≤ 1, so Σ_{j≤n}|F_j|+|ψ_1⋯ψ_n| ≤ 1 by induction. At w = 2^i we have t_j = 1 for j < i and t_i = −1; so F_j(2^i) = δ_{ij} for j ≤ i, and Σ_{j>i}|F_j| ≤ |ψ_i| → 0 as w → 2^i. So Σa_jF_j has the limit a_i at 2^i.

*Which spaces occur in case (B) of Theorem 14?* X is isometric to a subspace of L^∞(T) = L^1(T)\*, hence of l^∞, because L^1(T) is separable. Conversely, let Z ≠ {0} be a 1-injective subspace of l^∞, and q a projection of norm one of l^∞ onto Z. With the notation above let R(a) = Σa_jF_j and T(f) = (χ_j(f))\_j; so TR = id, and RqT is a projection of norm one in H^∞ whose range R(Z) is isometric to Z. So, for example, L^∞(T) occurs as well as l^∞.

(c) *In case (A) of Theorem 14 the range need not be isometric to H^∞.* Let γ be a hyperbolic automorphism of D and Pf(z) = LIM_jf(γ^j(z)) with an invariant mean on ℤ. This is a projection of norm one onto {f : f∘γ = f}, which is isometric, as an algebra, to H^∞ of an annulus; by [I, Corollary 2.2] it is ≅ H^∞, so this is case (A). If it were isometric to H^∞(D), the two algebras would be isomorphic (Nagasawa; de Leeuw, Rudin and Wermer); but in H^∞(D) every invertible function has a square root, and the coordinate function of the annulus has none.

(The examples in (b) and (c) were found by one of the AI agents who checked this text before the audit, the converse in (b) by another one. The two-dimensional example is also in [II, Section 6]; another example with a range isometric to l^∞ is in the audit report `AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-A.md`, Section 3(e), example 5.)

## 3. Atoms: proof of Theorem 15

A(D) ⊂ C(T) is the disc algebra, M(T) = C(T)\*. For μ ∈ M(T) and a Borel set B, μ|\_B is the restriction of μ to B. An atom of μ is a point η with μ({η}) ≠ 0. M_hf = hf. For a Borel map ϑ : T → T, ϑ(μ) is the image of μ. We fix Borel representatives of boundary functions; those of inner functions have modulus 1 everywhere on T.

**Lemma 3.1 (representing measures).** Let T ∈ L(H^∞). There are μ_ζ ∈ M(T) (ζ ∈ T), ‖μ_ζ‖ ≤ ‖T‖, such that ζ ↦ ∫g dμ_ζ is Borel for every bounded Borel function g, and

(3.1) Tf(ζ) = ∫f dμ_ζ for a.e. ζ, for every f ∈ A(D).

If (μ'\_ζ) is a second such family, then μ_ζ−μ'\_ζ ∈ H^1_0·m for a.e. ζ. So the singular part of μ_ζ is determined by T for a.e. ζ. For every Borel map φ : T → T

(3.2) μ_ζ({φ(ζ)}) = lim_{M→∞} (1/M)Σ_{n=1}^M conj(φ(ζ))^n·(Tz^n)(ζ) for a.e. ζ.

*Proof.* L^∞(T) is 1-injective, so T|\_{A(D)} has an extension T̃ : C(T) → L^∞(T), ‖T̃‖ ≤ ‖T‖. Let 𝒬 be the ℚ(i)-span of a dense sequence of C(T), and choose Borel representatives of T̃g, g ∈ 𝒬. Outside a Borel null set N_0 the map g ↦ T̃g(ζ), g ∈ 𝒬, is ℚ(i)-linear and |T̃g(ζ)| ≤ ‖T‖‖g‖; so it extends to a functional μ_ζ ∈ C(T)\*. Put μ_ζ = 0 on N_0. Measurability holds for g ∈ C(T) (limits), then for bounded Borel g (monotone class theorem). (3.1) is clear. For two families, μ_ζ−μ'\_ζ annihilates a countable dense subset of A(D) for a.e. ζ; so it annihilates A(D), and is in H^1_0·m by the theorem of F. and M. Riesz. For fixed ζ, (1/M)Σ_{n≤M}(η·conj φ(ζ))^n tends boundedly to the indicator function of {η = φ(ζ)}; so (3.2) follows from (3.1). ∎

We say that a family (μ_ζ) *represents* T if sup_ζ‖μ_ζ‖ < ∞, ζ ↦ ∫g dμ_ζ is Borel for bounded Borel g, and (3.1) holds. Let λ_T(B) = ∫|μ_ζ|(B)dm(ζ), a finite positive Borel measure on T. (The function ζ ↦ |μ_ζ|(B) is Borel: for open B it is the supremum of countably many functions |∫g dμ_ζ| with g ∈ C(T), |g| ≤ 1_B; then use the monotone class theorem.) λ_T depends on the choice of the family, which is fixed in each proof; only its singular part is determined by T.

**Lemma 3.2.** Let T ∈ L(H^∞) be w\*-continuous. Then λ_T ≪ m, and (3.1) holds for every f ∈ H^∞ (with any Borel representative of f on T). Hence, if h ∈ H^∞ (with a Borel representative such that |h| ≤ ‖h‖ everywhere on T), the measures hμ_ζ represent TM_h; and if ϑ is a nonconstant inner function and C_ϑf = f∘ϑ, the measures ϑ(μ_ζ) represent TC_ϑ.

*Proof.* Let N ⊂ T be compact, m(N) = 0. By Fatou's theorem there is p ∈ A(D) with p = 1 on N and |p| < 1 on T∖N. Let f ∈ A(D). Then p^nf → 0 w\*, so T(p^nf) → 0 w\*. On the other hand T(p^nf)(ζ) = ∫p^nf dμ_ζ → ∫\_N f dμ_ζ boundedly, for a.e. ζ. So ∫\_N f dμ_ζ = 0 a.e. Using a countable dense set of functions f we see that μ_ζ|\_N annihilates A(D) for a.e. ζ. By F. and M. Riesz it is absolutely continuous, hence 0. So λ_T(N) = 0 for all compact null sets, and λ_T ≪ m by regularity. Consequently, if m(B) = 0, then |μ_ζ|(B) = 0 for a.e. ζ. Let f ∈ H^∞, f_n(z) = f((1−1/n)z). For a.e. ζ we have f_n → f |μ_ζ|-a.e., so Tf_n(ζ) = ∫f_ndμ_ζ → ∫f dμ_ζ boundedly; and Tf_n → Tf w\*. So Tf(ζ) = ∫f dμ_ζ a.e. The last statements follow, since hf ∈ H^∞ and f∘ϑ ∈ H^∞ for f ∈ A(D). ∎

**Proposition 3.3.** Let T ∈ L(H^∞) be w\*-continuous, and suppose that μ_ζ has an atom for all ζ in a set of positive measure. Then the A_k factor uniformly through T.

*Proof. Reduction.* Let w = dλ_T/dm ∈ L^1, and let h ∈ H^∞ be the outer function with |h| = min(1,1/w) a.e. (log|h| ∈ L^1, because w ∈ L^1). It is enough that the A_k factor uniformly through TM_h, which is represented by the measures hμ_ζ. As h ≠ 0 m-a.e., we have h ≠ 0 |μ_ζ|-a.e. for a.e. ζ; so for a.e. ζ the measures hμ_ζ and μ_ζ have the same atoms. Moreover λ_{TM_h} = |h|λ_T ≤ m. So we may assume that

(3.3) λ_T ≤ m.

Let C ≥ 1 be a number with ‖μ_ζ‖ ≤ C for all ζ, and c_0 = ∫Σ_η|μ_ζ({η})|²dm(ζ). (Σ_η|μ_ζ({η})|² = lim_M (1/M)Σ_{n≤M}|∫z^ndμ_ζ|² is a Borel function of ζ.) By hypothesis c_0 > 0.

*Step 1: an auxiliary kernel.* Let 𝔑 be the measure ∫(δ_ζ×|μ_ζ|)dm(ζ) on T×T. By the Radon–Nikodým theorem there is a Borel function u, |u| ≤ 1, with ∫∫F(ζ,η)dμ_ζ(η)dm(ζ) = ∫Fu d𝔑 for bounded Borel F. With F = g(ζ)f(η), f in a countable dense subset of C(T), we get μ_ζ = u(ζ,·)|μ_ζ| for a.e. ζ; so |u| = 1 𝔑-a.e. The continuous functions are dense in L^1(𝔑). So, truncating and taking Fejér means, we find a trigonometric polynomial

q(ζ,η) = Σ_{|i|,|i'|≤R} q_{ii'}ζ^iη^{i'} with |q| ≤ 1 on T×T and ∫|q−ū²|d𝔑 ≤ c_0/(2C).

Let μ'\_ζ = q(ζ,·)μ_ζ; so |μ'\_ζ| ≤ |μ_ζ|. Put

c = ∫Σ_ημ_ζ({η})μ'\_ζ({η})dm(ζ) = ∫Σ_ηq(ζ,η)u(ζ,η)²|μ_ζ({η})|²dm(ζ).

Since |qu²−1| = |q−ū²| 𝔑-a.e. and |μ_ζ({η})|² ≤ C|μ_ζ|({η}), we have |c−c_0| ≤ C∫|q−ū²|d𝔑 ≤ c_0/2, hence |c| ≥ c_0/2. The numbers R, q_{ii'}, c depend only on T.

*Step 2: a random function.* Fix k ≥ 1. Let L ∈ ℕ and δ ∈ (0,1), and let I_1,…,I_L be a partition of T into half-open arcs of measure 1/L. Choose d with Σ_s‖F_d1_{I_s}−1_{I_s}‖\_2 ≤ δ (F_d also denotes the convolution with the Fejér kernel on L²), and an integer n ≥ d+2R+1. For α = (α_s) ∈ T^L let

v_α = z^nΣ_sα_s1_{I_s}, G_α = z^nΣ_sα_sF_d1_{I_s}.

For a Borel function f on T with |f| ≤ 1, and for 1 ≤ j,l ≤ 2k, 0 ≤ t ≤ R, |i'| ≤ R let

c_{jl}(f) = ∫(∫f^jdμ_ζ)(∫f̄^ldμ'\_ζ)dm(ζ), e_{lti'}(f) = ∫ζ̄^t(∫η^{i'}f(η)^ldμ_ζ(η))dm(ζ).

Let E be the expectation with respect to the Haar measure of T^L. *As L → ∞ we have, uniformly in δ, d, n,*

(3.4) E|c_{jl}(v_α)−cδ_{jl}|² → 0, E|e_{lti'}(v_α)|² → 0.

Indeed v_α^j = z^{nj}Σ_sα_s^j1_{I_s}, so c_{jl}(v_α) = Σ_{s,s'}α_s^jᾱ_{s'}^lb_{ss'} with b_{ss'} = ∫(∫\_{I_s}η^{nj}dμ_ζ)(∫\_{I_{s'}}η̄^{nl}dμ'\_ζ)dm(ζ). By (3.3) |b_{ss'}| ≤ ∫|μ_ζ|(I_s)|μ_ζ|(I_{s'})dm(ζ) ≤ Cλ_T(I_s) ≤ C/L, and Σ_{s,s'}|b_{ss'}| ≤ C². So Σ_{s,s'}|b_{ss'}|² ≤ C³/L. The characters α_s^jᾱ_{s'}^l of T^L (all s,s' if j ≠ l; s ≠ s' if j = l) are nontrivial and pairwise different. So the sum of these terms has second moment ≤ C³/L. If j = l there remains

Σ_sb_{ss} = ∫∫∫Σ_s1_{I_s}(η)1_{I_s}(η')(ηη̄')^{nj}dμ_ζ(η)dμ'\_ζ(η')dm(ζ).

The part of this integral over {η = η'} is c. The other part is at most ∫(|μ_ζ|×|μ_ζ|){(η,η') : 0 < |arg(ηη̄')| < 2π/L}dm(ζ), which tends to 0 as L → ∞. This proves the first part of (3.4). By (3.3) the measure ∫ζ̄^tμ_ζdm(ζ) is equal to ψ_tm with |ψ_t| ≤ 1; so e_{lti'}(v_α) = Σ_sα_s^l∫\_{I_s}z^{nl+i'}ψ_tdm has second moment ≤ L·L^{-2}.

*Step 3: an inner function.* Let ε_1 ∈ (0,1). By (3.4) and Chebyshev's inequality we can fix L such that for every δ, d, n there is α for which v = v_α satisfies |c_{jl}(v)−cδ_{jl}| ≤ ε_1 and |e_{lti'}(v)| ≤ ε_1 for all indices. G = G_α is an analytic polynomial with a zero of order ≥ n−d ≥ 2R+1 at 0, |G| ≤ Σ_sF_d1_{I_s} = 1, and ‖G−v‖\_2 ≤ δ. By Carathéodory's theorem (finite Blaschke products are dense in the ball of H^∞ for locally uniform convergence; apply it to G/z^{2R+1}) there are finite Blaschke products θ with a zero of order ≥ 2R+1 at 0 which converge to G weakly in H²; then ‖θ−G‖\_2² → 1−‖G‖\_2² ≤ 2δ. So we can fix such a θ with ‖θ−v‖\_2 ≤ 3√δ. Since |θ^j−v^j| ≤ 2k|θ−v|, (3.3) gives ∫∫|θ^j−v^j|d|μ_ζ|dm(ζ) ≤ ‖θ^j−v^j‖\_1 ≤ 6k√δ for 1 ≤ j ≤ 2k. Hence c_{jl}(θ) and c_{jl}(v), and also e_{lti'}(θ) and e_{lti'}(v), differ by at most 12Ck√δ. For δ small enough we obtain

(3.5) |c_{jl}(θ)−cδ_{jl}| ≤ 2ε_1, |e_{lti'}(θ)| ≤ 2ε_1 (1 ≤ j,l ≤ 2k, 0 ≤ t ≤ R, |i'| ≤ R).

*Step 4: the factorisation.* Let V(x) = Σ_{|l|≤2k}V_lx^l be the de la Vallée-Poussin kernel: V_l = 1 for |l| ≤ k, 0 ≤ V_l ≤ 1, ‖V‖\_1 ≤ 3. For f ∈ Z_k and g ∈ H^∞ let

a(f) = f∘θ, b(g) = Σ_{l=1}^{2k}V_l·[∫g(ζ)(∫θ̄^ldμ'\_ζ)dm(ζ)]·z^l.

Clearly ‖a‖ ≤ 1. For |x| = 1 we have, with θ̄^l = θ^{|l|} for l < 0,

Σ_{|l|≤2k}V_lx^l∫g(ζ)(∫θ̄^ldμ'\_ζ)dm(ζ) = ∫g(ζ)∫V(x·conj θ(η))dμ'\_ζ(η)dm(ζ),

and the modulus of this is at most ‖g‖∫|V(xθ̄)|dλ_T ≤ ‖g‖∫|V(xθ̄)|dm = ‖g‖‖V‖\_1 ≤ 3‖g‖, by (3.3) and because θ preserves m (θ(0) = 0). The term with l = 0 is at most ‖g‖λ_T(T) ≤ ‖g‖. Let l = −l' < 0. For |i'| ≤ R we have z^{i'}θ^{l'} ∈ H^∞; so by Lemma 3.2

∫g(ζ)(∫θ^{l'}dμ'\_ζ)dm(ζ) = Σ_{i,i'}q_{ii'}∫g(ζ)ζ^iT(z^{i'}θ^{l'})(ζ)dm(ζ).

Here the integral on the right is 0 for i > 0; and for i ≤ 0 it is the |i|-th Fourier coefficient of g·T(z^{i'}θ^{l'}) ∈ H^∞, which is Σ_{t≤|i|}ĝ(|i|−t)e_{l'ti'}(θ), because e_{l'ti'}(θ) is the t-th Fourier coefficient of T(z^{i'}θ^{l'}). By (3.5) the terms with l < 0 together are at most 2k(2R+1)²(R+1)·2ε_1‖g‖ ≤ ‖g‖ if ε_1 is small enough. Hence ‖b‖ ≤ 5.

By Lemma 3.2, bTa(z^j) = Σ_{l=1}^{2k}V_lc_{jl}(θ)z^l for 1 ≤ j ≤ k. So ‖bTa(z^j)−cz^j‖ ≤ 4kε_1 by (3.5), and ‖bTa−cι_k‖ ≤ 4k²ε_1 on Z_k. Here ε_1 is arbitrarily small, |c| ≥ c_0/2, ‖a‖‖b‖ ≤ 5, and c_0 does not depend on k. So the A_k factor uniformly through T. ∎

**Lemma 3.4 (reduction to w\*-continuous operators).** Let T ∈ L(H^∞), and let N be a Borel set with m(N) = 0 which carries the singular part of λ_T. There is a w\*-continuous T̂ ∈ L(H^∞) which is represented by the measures μ_ζ|\_{T∖N}, such that: if the A_k factor uniformly through T̂, then they factor uniformly through T.

*Proof.* Changing N by a λ_T-null set we may assume that N = ∪N_i, N_1 ⊂ N_2 ⊂ …, N_i compact. (This changes the measures μ_ζ|\_{T∖N} only for ζ in a null set.) For f ∈ L^∞(T) let T̂f(ζ) = ∫\_{T∖N}f dμ_ζ. If m(B) = 0, then λ_T(B∖N) = 0, so |μ_ζ|(B∖N) = 0 for a.e. ζ. So T̂f is well defined, and for ψ ∈ L^1 we have ∫ψT̂f dm = ∫f dν with ν = ∫ψ(ζ)μ_ζ|\_{T∖N}dm(ζ) ≪ m; so T̂ : L^∞(T) → L^∞(T) is w\*-continuous. Let p_i ∈ A(D), p_i = 1 on N_i, |p_i| < 1 on T∖N_i, and g_i = 1−p_i^{n_i}, where n_i is so large that λ_T{η ∉ N_i : |p_i^{n_i}(η)| > 2^{-i}} ≤ 2^{-i}. Then |g_i| ≤ 2, g_i → 0 on N, and g_i → 1 λ_T-a.e. on T∖N (Borel–Cantelli). So for f ∈ A(D) we have T(g_if)(ζ) = ∫g_if dμ_ζ → T̂f(ζ) boundedly for a.e. ζ. Hence T̂f ∈ H^∞, T(g_if) → T̂f w\*, and T̂(H^∞) ⊂ H^∞, because every f ∈ H^∞ is the w\*-limit of the functions f((1−1/n)z).

Let a : A_k → H^∞, b : H^∞ → H^∞, ‖bT̂a−ι_k‖ ≤ ε. Composing b with a de la Vallée-Poussin operator we may assume that b has finite rank, and by (LR) that b is w\*-continuous (this costs a numerical factor in ‖b‖). As F_na(f) → a(f) w\* for n → ∞, we may replace a by F_na and so assume a(A_k) ⊂ A(D). Then bT(g_ia(f)) → bT̂a(f) for f ∈ A_k, uniformly for ‖f‖ ≤ 1, and ‖g_ia(f)‖ ≤ 2‖a‖‖f‖. So the A_k factor uniformly through T. ∎

**Proposition 3.5.** Let T ∈ L(H^∞), let ψ ∈ H^∞ be nonconstant with ‖ψ‖ ≤ 1, let E ⊂ T be a Borel set with |ψ| = 1 on E, and let c_n ∈ ℂ, |c_n| ≤ 1 (n ≥ 1). If J_M = ∫\_E|(1/M)Σ_{n=1}^M c_n·conj(ψ)^n·Tz^n|dm does not tend to 0 as M → ∞, then the identity of H^∞ factors through T.

*Proof.* Let N = ∪N_i, p_i and T̂ be as in the proof of Lemma 3.4.

(1) *For every i there are a finite positive measure λ_i on N_i and k_i ∈ L^1(m×λ_i) with μ_ζ|\_{N_i} = k_i(ζ,·)λ_i for a.e. ζ.* For f ∈ A(D) the function ζ ↦ ∫\_{N_i}f dμ_ζ is the bounded a.e. limit of T(p_i^nf), n → ∞; so it belongs to H^∞. It depends only on f|\_{N_i}, and every g ∈ C(N_i) is the restriction of a function in A(D) (theorem of Rudin and Carleson). So V_ig(ζ) = ∫\_{N_i}g dμ_ζ defines a bounded operator V_i : C(N_i) → H^∞. For n ≥ 0 let a_n ∈ M(N_i) be the measure for which ∫g da_n is the n-th Fourier coefficient of V_ig; ‖a_n‖ ≤ ‖V_i‖. Let λ_i = Σ_n(n+1)^{-2}|a_n|, a_n = α_nλ_i with |α_n| ≤ (n+1)², and q_t(z) = Σ_nα_n(t)z^n (t ∈ N_i, z ∈ D). For r < 1

∫‖q_t(r·)‖\_{L^1(m)}dλ_i(t) = ∫\_T‖Σ_nr^nζ^na_n‖\_{M(N_i)}dm(ζ) ≤ ‖V_i‖,

because ∫g d(Σ_nr^nζ^na_n) = (V_ig)(rζ). Letting r ↑ 1 we see that q_t ∈ H^1 for λ_i-a.e. t and ∫‖q_t‖\_{H^1}dλ_i(t) ≤ ‖V_i‖. Let k_i(·,t) be the boundary function of q_t, k_i(ζ,t) = lim_jq_t((1−1/j)ζ) where the limit exists, and 0 elsewhere; this is a Borel function of (ζ,t). For g ∈ C(N_i) the function ∫g(t)k_i(·,t)dλ_i(t) ∈ L^1(m) has the same Fourier coefficients as V_ig (those with n < 0 are 0 for both). So the two functions are equal a.e.; apply this to a countable dense set of functions g.

(2) *The set N does not contribute.* Let K_M(ζ,t) = (1/M)Σ_{n≤M}c_nt^n·conj(ψ(ζ))^n for ζ ∈ E, t ∈ T; |K_M| ≤ 1. The image of m|\_E under ψ is absolutely continuous on T: if B ⊂ T is compact, m(B) = 0 and p ∈ A(D) is a peak function of B, then p^n∘ψ → 0 w\*, and p^n∘ψ → 1_{ψ∈B} boundedly a.e.; so m{ψ ∈ B} = 0. For fixed t the function x ↦ (1/M)Σ_{n≤M}c_nt^nx̄^n has norm ≤ M^{-1/2} in L²(m). So K_M(·,t) → 0 in measure on E for every t, hence K_M → 0 in measure with respect to m|\_E×λ_i, and

∫\_E|∫\_{N_i}K_M(ζ,t)dμ_ζ(t)|dm(ζ) ≤ ∫∫\_E|K_M||k_i|dm dλ_i → 0 (M → ∞).

As λ_T(N∖N_i) → 0 for i → ∞, the same holds with N instead of N_i.

(3) The function in J_M is |∫K_M(ζ,t)dμ_ζ(t)|. So by (2) ∫\_E|(1/M)Σ_{n≤M}c_n·conj(ψ)^n·T̂z^n|dm does not tend to 0. This is at most (1/M)Σ_{n≤M}‖T̂z^n‖\_2 ≤ ((1/M)Σ_{n≤M}‖T̂z^n‖\_2²)^{1/2}. Hence, by the proof of Theorem 15 (a) for T̂ and ϑ(z) = z (see below), μ_ζ|\_{T∖N} has an atom for all ζ in a set of positive measure, and the A_k factor uniformly through T̂ by Proposition 3.3, through T by Lemma 3.4. Now apply [I, Theorem 1]. ∎

**Proof of Theorem 15.** (a) By Lemma 3.2 the operator TC_ϑ is represented by the measures ϑ(μ_ζ); it is w\*-continuous, because C_ϑ is. For a.e. ζ we have T(ϑ^n)(ζ) = ∫x^ndϑ(μ_ζ)(x) for all n ≥ 1, and

(1/M)Σ_{n≤M}|T(ϑ^n)(ζ)|² = ∫∫(1/M)Σ_{n≤M}(xȳ)^n dϑ(μ_ζ)(x)·conj(dϑ(μ_ζ)(y)) → Σ_x|ϑ(μ_ζ)({x})|² = D(ζ).

So D(ζ) ≠ 0 if and only if ϑ(μ_ζ) has an atom, and ∫D dm = lim(1/M)Σ_{n≤M}‖T(ϑ^n)‖\_2² by dominated convergence. If D ≠ 0 on a set of positive measure, then by Proposition 3.3 the A_k factor uniformly through TC_ϑ, hence through T, and [I, Theorem 1] applies.

(b) By (3.2) the limit ρ(ζ) exists a.e. and is equal to μ_ζ({ϑ(ζ)}). Let N and T̂ be as in Lemma 3.4. As ϑ is inner and not constant, m(ϑ^{-1}(N)) = 0. So for a.e. ζ with ρ(ζ) ≠ 0 the point ϑ(ζ) is an atom of μ_ζ|\_{T∖N}. By Proposition 3.3 the A_k factor uniformly through T̂; by Lemma 3.4 they factor uniformly through T, and [I, Theorem 1] applies.

(A second proof of (a) and (b), which uses neither random functions nor Lemma 3.4 nor (LR), is Proposition B in Section 4.1 of `AUDIT-THIRD-NOTE-2.md`.)

(c) If X ≇ H^∞, then id_{H^∞} does not factor through P (by (P)), hence not through bPa. Apply (a) and (b) to bPa.

(d) Let |ψ| = 1 on E, m(E) > 0, T = PM_fC_ψ, and c_n = 1 for n ∈ 𝒩, c_n = 0 for n ∉ 𝒩. Then Tz^n = P(fψ^n) = fψ^n−(I−P)(fψ^n) and ‖(I−P)(fψ^n)‖ ≤ ‖I−P‖·dist(fψ^n,X). So in Proposition 3.5 J_M = M^{-1}|𝒩∩[1,M]|·∫\_E|f|dm+o(1). This does not tend to 0, because f ≠ 0 a.e. and 𝒩 has positive upper density. So id_{H^∞} factors through T, hence through P, and X ≅ H^∞ by (P).

Now let P be w\*-continuous, represented by (μ_ζ), let ψ = ϑ be inner and (x_n) as in the last sentence of (d). Put T = PM_f. We have T(ϑ^n) = P(x_n)+P(fϑ^n−x_n) = x_n+Py_n with y_n = fϑ^n−x_n. By Lemma 3.2, ‖Py_n‖\_1 ≤ ∫|y_n|dλ_P. As λ_P ≪ m, the y_n are uniformly bounded and ‖y_n‖\_2 → 0 for n → ∞, n ∈ 𝒩, this tends to 0; hence ‖Py_n‖\_2² ≤ ‖P‖·sup_j‖y_j‖·‖Py_n‖\_1 → 0. So ‖T(ϑ^n)‖\_2−‖fϑ^n‖\_2 → 0 (n ∈ 𝒩), and ‖fϑ^n‖\_2 = ‖f‖\_2 > 0. As 𝒩 has positive upper density, (1/M)Σ_{n≤M}‖T(ϑ^n)‖\_2² does not tend to 0. By (a) id_{H^∞} factors through T, hence through P, and X ≅ H^∞ by (P). ∎

**Proof of Theorem 15 (e), (f), (g).** (e) The identity factors through λT, λ ≠ 0, if and only if it factors through T; so let λ = 1. The inequality ≤ is clear. Let θ be a nonconstant inner function; C_θ is an isometry of H^∞ into itself. Let (μ_ζ) be the representing measures of TC_θ (Lemma 3.1). The identity does not factor through TC_θ; so by (b), applied to TC_θ and ϑ = θ, we have μ_ζ({θ(ζ)}) = 0 for a.e. ζ. For f ∈ A(D)

((I+T)(f∘θ))(ζ) = ∫f d(δ_{θ(ζ)}+μ_ζ) for a.e. ζ.

Taking f in a countable dense subset of the unit ball of A(D), we see that for a.e. ζ the norm of the functional δ_{θ(ζ)}+μ_ζ in A(D)\* is ≤ ‖I+T‖. By the theorem of F. and M. Riesz, A(D)\* = M(T)/(H^1_0·m) is the l^1-sum of L^1/H^1_0 and of the space of singular measures. The measure δ_{θ(ζ)} and the singular part of μ_ζ are mutually singular, because μ_ζ({θ(ζ)}) = 0. So this norm is equal to 1+‖μ_ζ‖\_{A(D)\*}. Hence |(Tθ)(ζ)| = |∫z dμ_ζ| ≤ ‖μ_ζ‖\_{A(D)\*} ≤ ‖I+T‖−1 for a.e. ζ, that is,

(3.6) ‖Tθ‖ ≤ ‖I+T‖−1 for every nonconstant inner function θ.

By Marshall's theorem the closed unit ball of H^∞ is the norm-closed convex hull of the Blaschke products. Here we may omit the constants: a constant c, |c| < 1, is the mean value over t ∈ [0,2π] of the inner functions (c+e^{it}z)/(1+c̄e^{it}z), which depend continuously on t; a constant c, |c| = 1, is the limit of the constants rc, r → 1. As {h ∈ H^∞ : ‖Th‖ ≤ ‖I+T‖−1} is convex and closed, (3.6) gives ‖T‖ ≤ ‖I+T‖−1. The second form of the statement follows with T = S−I.

(f) If PH^∞ ≇ H^∞, then the identity does not factor through P (by (P)), and (e) with λ = −1 gives ‖I−P‖ = 1+‖P‖ ≥ 2. If ‖I−P‖ = 2, it follows that ‖P‖ = 1, and Theorem 14 applies.

(g) For the kernels apply (f) to I−P. Let P = (I±U)/2; so ±U = 2P−I, and PH^∞ = {f : Uf = ±f}. If P ≠ 0 and PH^∞ ≇ H^∞, then (e) with λ = −2 gives 3 ≥ ‖U‖ = 1+2‖P‖ ≥ 3; so ‖U‖ = 3, ‖P‖ = 1, and Theorem 14 applies. ∎

**Remark 3.6.** (1) In the same way ‖M_ψC_φ+T‖ = 1+‖T‖ if the identity does not factor through T and ψ, φ are inner functions, φ not constant (ψ may be constant): the measure which represents (M_ψC_φ+T)C_θ is ψ(ζ)δ_{θ(φ(ζ))}+μ_ζ, and (b) is applied with ϑ = θ∘φ. For weakly compact T on the disc algebra a statement of this kind is known: R. Demazeux, arXiv:0912.4032v1 (20 December 2009), Proposition 3.7 and Corollary 3.8, p. 16. Operators G with ‖G+T‖ = ‖G‖+‖T‖ for all T of rank one are called Daugavet centers (T. Bosenko and V. Kadets, arXiv:0910.4503v1 (23 October 2009), Definition 1.2).

(2) *The converse of (a) is false, even if all ϑ are admitted.* Let μ be a continuous probability measure on a compact set F ⊂ T for which there are N_1 < N_2 < … with z^{N_i} → 1 uniformly on F; for example F = {exp(2πiΣ_jε_j/q_j) : ε_j ∈ {0,1}}, where q_j divides q_{j+1} and q_{j+1}/q_j → ∞. Let Tf(ζ) = ∫f(ζη)dμ(η), a(f) = f(z^{N_i}), and let b be the contractive left inverse of a (take the mean value over the rotations by N_i-th roots of unity). Then bTa(z^l) = (∫η^{lN_i}dμ(η))z^l → z^l for every l; so the identity factors through T by [I, Theorem 1]. But D = 0 a.e. for every nonconstant inner ϑ: ∫D dm = ∫∫m{ζ : ϑ(ζη) = ϑ(ζη')}dμ(η)dμ(η'), and this measure is 0 unless ϑ(zη) = ϑ(zη') identically; then η/η' is a root of unity, because ϑ is not constant, and such pairs (η,η') form a null set for μ×μ.

(3) *Sparse sets.* Let X ⊂ H^∞ be a subspace isomorphic to l^∞, f ∈ H^∞ and ϑ inner, not constant. *Then ∫x_n·conj(fϑ^n)dm → 0 for every bounded sequence (x_n) in X.* So a complemented subspace of H^∞ which contains z^n for infinitely many n is not isomorphic to l^∞; if Bourgain's conjecture is true, it is isomorphic to H^∞. By (d) this is so if the set of these n has positive upper density. For sparse sets we do not know it.  
Proof of the statement: let V : C(βℕ) → H^∞ be an isomorphism onto X. For φ ∈ L^1(m) let 𝒱φ ∈ M(βℕ) be the functional g ↦ ∫φ·Vg dm. 𝒱 is a bounded operator with separable range; so its range is in L^1(σ) for some probability measure σ on βℕ. 𝒱 : L^1(m) → L^1(σ) is a linear combination of four positive operators, because every bounded operator between real L^1-spaces is the difference of two positive ones; and for a positive operator S : L^1(m) → L^1(σ) the proof of Lemma 3.1 works with the bound |Sg(s)| ≤ ‖g‖·(S1)(s), g ∈ C(T). So there are σ_s ∈ M(T), s ∈ βℕ, with ∫‖σ_s‖dσ(s) < ∞ and 𝒱φ(s) = ∫φ dσ_s for σ-a.e. s, for every φ ∈ C(T), and then, by the monotone class theorem, for every bounded Borel function φ (if φ_j → φ boundedly and pointwise, then 𝒱φ_j → 𝒱φ in L^1(σ)). Since 𝒱(z^n) = 0 for n ≥ 1, the theorem of F. and M. Riesz gives σ_s ≪ m for σ-a.e. s. As ϑ^n → 0 w\*, 𝒱(conj(fϑ^n))(s) = ∫conj(fϑ^n)dσ_s → 0 for σ-a.e. s, and this is dominated by ‖f‖‖σ_s‖. So ‖𝒱(conj(fϑ^n))‖\_1 → 0, and ∫x_n·conj(fϑ^n)dm = ⟨V^{-1}x_n,𝒱(conj(fϑ^n))⟩ → 0. ∎

## 4. Absolutely continuous representing measures: proof of Theorems 16 and 17

For φ ∈ L^1/H^1_0 and f ∈ H^∞, ⟨f,φ⟩ = ∫fφ dm. Two simple facts are used. *(T1) If P² = P and P = N+E with ‖E‖ < 1, then P(1−E) = P−P²+PN = PN, so P = PN(1−E)^{-1}.* *(T2) If P² = P = βα with α : U → W, β : W → U, then ran P is isomorphic to a complemented subspace of W;* indeed (Pβ)(α|\_{ran P}) = id_{ran P}.

**Lemma 4.1 (partition of unity).** Let v ∈ L^1(T), v ≥ 1. Let G be the analytic function in D whose real part is the Poisson integral of v, Im G(0) = 0, and χ_i = (1+2^iG)^{-1}−(1+2^{i+1}G)^{-1}, i ∈ ℤ. Then χ_i ∈ H^∞ and a.e. on T

(4.1) Σ_{i∈ℤ}χ_i = 1, Σ_{i∈ℤ}|χ_i| ≤ π/2, |χ_i| ≤ 2/(1+2^iv).

*Proof.* In D, Re(1+2^iG) ≥ 1, so (1+2^iG)^{-1} is analytic and bounded by 1. At almost every boundary point G is finite and Re G = v > 0. The partial sums of Σχ_i are (1+2^{-M}G)^{-1}−(1+2^{M+1}G)^{-1} → 1. As χ_i = ∫\_{2^i}^{2^{i+1}} G(1+tG)^{-2}dt and |1+tG|² ≥ 1+t²|G|² (because Re G ≥ 0), Σ|χ_i| ≤ ∫\_0^∞|G|(1+t²|G|²)^{-1}dt = π/2. Finally |1+2^iG| ≥ 1+2^iv. ∎

**Proposition 4.2.** Let T ∈ L(H^∞) and let κ : T → L^1/H^1_0 be strongly measurable with Tf(ζ) = ⟨f,κ(ζ)⟩ a.e., for every f ∈ H^∞. For every ε > 0 there are n_i ∈ ℕ (i ∈ ℤ) and w\*-continuous operators α : H^∞ → Y, β : Y → H^∞, Y = (Σ_{i∈ℤ}A_{n_i})\_∞, with ‖α‖ ≤ 1, ‖β‖ ≤ (π/2)‖T‖, ‖T−βα‖ ≤ ε.

*Proof.* L^1/H^1_0 is separable, so there is a countable subset of the ball of H^∞ which is norming for it; hence ‖κ(ζ)‖ ≤ ‖T‖ a.e. By Lusin's theorem there are compact sets W_1 ⊂ W_2 ⊂ … ⊂ T such that κ|\_{W_j} is norm continuous, ‖κ‖ ≤ ‖T‖ on W_j, and m(T∖W_j) ≤ 4^{-j}. (They can be taken increasing, because κ is continuous on a finite union of compact sets if it is continuous on each of them.) Let v = 1 on W_1, v = 2^j on W_{j+1}∖W_j, v = 1 on the remaining null set. Then v ≥ 1 and ∫v dm ≤ 1+Σ2^j4^{-j} = 2. Take χ_i from Lemma 4.1 and put T_0 = ∪W_j, minus a null set outside of which (4.1) holds.

*For fixed i the set {χ_i(ζ)κ(ζ) : ζ ∈ T_0} is relatively compact in L^1/H^1_0.* Indeed for ζ ∈ W_j the element χ_i(ζ)κ(ζ) lies in the compact set {λφ : |λ| ≤ 2, φ ∈ κ(W_j)}, and for ζ ∉ W_j we have v ≥ 2^j, ‖χ_i(ζ)κ(ζ)‖ ≤ 2^{1−i−j}‖T‖, which is small for large j.

The convolution with the Fejér kernel maps L^1 and H^1_0 into themselves; so it induces operators F'\_n on L^1/H^1_0 with ‖F'\_n‖ ≤ 1, F'\_nφ → φ in norm, ⟨F_nf,φ⟩ = ⟨f,F'\_nφ⟩. The convergence is uniform on relatively compact sets. Since |χ_i(ζ)T(1−F_n)f(ζ)| = |⟨f,(1−F'\_n)(χ_i(ζ)κ(ζ))⟩| a.e., we get ‖χ_iT(1−F_n)‖ → 0 as n → ∞. Choose n_i with ‖χ_iT(1−F_{n_i})‖ ≤ ε2^{-|i|}/3 and put

α(f) = (F_{n_i}f)\_i, β((g_i)\_i) = Σ_iχ_i·Tg_i.

The last series converges absolutely a.e., its partial sums are in H^∞ and bounded by (π/2)‖T‖sup‖g_i‖; so β maps Y into H^∞ and ‖β‖ ≤ (π/2)‖T‖. For φ ∈ L^1, |∫φχ_iTg_i dm| ≤ ‖T‖‖g_i‖∫|φχ_i|dm and Σ_i∫|φχ_i|dm ≤ (π/2)‖φ‖\_1; so φ∘β is given by an element of the predual (ΣA_{n_i}\*)\_1 of Y, and β is w\*-continuous. α is w\*-continuous because the F_{n_i} are. By (4.1), Tf−βαf = Σ_iχ_iT(1−F_{n_i})f a.e., so ‖T−βα‖ ≤ Σ_iε2^{-|i|}/3 = ε. ∎

**Proof of Theorem 16 (a), (b).** P = p\* for a projection p in L^1/H^1_0. We identify X_\* with ran p; the duality is ⟨f,x⟩, f ∈ X, x ∈ ran p. Let Q : L^1 → L^1/H^1_0 be the quotient map.

(i)⟹(i') is well known: if E has the Radon–Nikodým property and F : D → E is bounded and analytic, the operator φ ↦ lim_{r→1}∫φ(ζ)F(rζ)dm from L^1(T) to E (the limit exists for trigonometric polynomials, hence for all φ) is given by a bounded strongly measurable function; F is its Poisson integral, so F has radial limits in norm a.e.

(i')⟹(ii). For z ∈ D let e_z ∈ L^1/H^1_0 be given by ⟨f,e_z⟩ = f(z). Then z ↦ e_z is analytic (it is weakly analytic), ‖e_z‖ ≤ 1. So z ↦ pe_z ∈ ran p is bounded and analytic, and by (i') it has radial limits κ(ζ) in norm for a.e. ζ. For f ∈ H^∞, ⟨f,κ(ζ)⟩ = lim⟨f,pe_{rζ}⟩ = lim(Pf)(rζ) = Pf(ζ) a.e.

(ii)⟹(iii). Let φ_ζ ∈ L^1 represent κ(ζ). For a.e. ζ the measure μ_ζ−φ_ζm annihilates A(D), so μ_ζ ≪ m by F. and M. Riesz.

(iii)⟹(ii). Let κ(ζ) be the class of dμ_ζ/dm (0 on the exceptional null set). By Lemma 3.2, Pf(ζ) = ∫f dμ_ζ = ⟨f,κ(ζ)⟩ a.e. for every f ∈ H^∞. For fixed f the function ζ ↦ ⟨f,κ(ζ)⟩ is measurable. So κ is weakly measurable, and strongly measurable by Pettis' theorem, because L^1/H^1_0 is separable.

(ii)⟹(b) and (i). Proposition 4.2 with ε = 1/2 gives P = βα+E, ‖E‖ ≤ 1/2, and E is w\*-continuous. By (T1) P = Pβα(1−E)^{-1}, where (1−E)^{-1} = ΣE^n is w\*-continuous. So A = α(1−E)^{-1}|\_X : X → Y and B = Pβ : Y → X are w\*-continuous and BA = id_X. Hence X is w\*-isomorphic to the w\*-complemented subspace AX of Y = (ΣA_{n_i})\_∞. Taking preadjoints, X_\* is isomorphic to a complemented subspace of (ΣA_{n_i}\*)\_1. This space is a separable dual space, namely of the c_0-sum of the A_{n_i}; so it has the Radon–Nikodým property (Dunford–Pettis); and it has the Schur property. Both properties pass to closed subspaces. ∎

**Proof of Theorem 16 (c).** If X_\* ≅ l^1, then X ≅ l^∞ and (i) holds. Let X ≅ l^∞. Then X is injective, so P has a bounded extension P̃ : L^∞(T) → X. For x ∈ ran p let Sx ∈ M(T) be the functional g ↦ ⟨P̃g,x⟩ on C(T). If x = Qψ, ψ ∈ L^1, and f ∈ A(D), then ∫f d(Sx) = ⟨Pf,x⟩ = ⟨f,px⟩ = ⟨f,x⟩ = ∫fψ dm. So by F. and M. Riesz Sx = ψ'm with ψ' ∈ L^1, Qψ' = x. Hence S : ran p → L^1 is bounded and QS = id. So 𝒱 = SpQ is a bounded projection in L^1(T), its range S(ran p) is isomorphic to X_\*, and 𝒱 = 0 on H^1_0.

*𝒱 has an integral kernel.* A bounded operator in L^1 is a linear combination of four positive ones. For a positive operator 𝒰 in L^1 we have |𝒰g| ≤ ‖g‖\_∞𝒰1 a.e. for g ∈ C(T), and 𝒰1 < ∞ a.e.; so as in Lemma 3.1 there are positive measures σ_s with 𝒰g(s) = ∫g dσ_s a.e. for g ∈ C(T); moreover ∫σ_s(B)dm(s) ≤ ‖𝒰‖m(B) for open B (monotone limits), hence for Borel sets B. So there are measures σ_s ∈ M(T) with 𝒱g(s) = ∫g dσ_s a.e. for g ∈ C(T), and ∫|σ_s|(B)dm(s) ≤ C'm(B). As 𝒱(z^n) = 0 for n ≥ 1, for a.e. s all these functions z^n are annihilated by σ_s; so σ_s ≪ m by F. and M. Riesz. Let σ_s = k(s,·)m with k Borel on T×T. Then ∫|k(s,t)|dm(s) ≤ C' for a.e. t, and 𝒱g = ∫g(t)k_t dm(t) with k_t = k(·,t) ∈ L^1, first for g ∈ C(T), then for g ∈ L^1. The function t ↦ k_t is bounded and strongly measurable.

*𝒱 factors through l^1.* As L^1 is separable, there are a countable Borel partition (B_j) of T and y_j ∈ L^1 with ‖k_t−y_j‖\_1 ≤ 1/2 for a.e. t ∈ B_j. The operator 𝒱'g = Σ_j(∫\_{B_j}g dm)y_j factors through l^1 (g ↦ (∫\_{B_j}g dm)\_j, (c_j) ↦ Σc_jy_j), and ‖𝒱−𝒱'‖ ≤ 1/2. By (T1) 𝒱 factors through l^1, and by (T2) X_\* is isomorphic to an infinite-dimensional complemented subspace of l^1. By Pełczyński's theorem X_\* ≅ l^1. ∎

**Proof of Theorem 17.** (a) If μ_ζ has an atom for all ζ in a set of positive measure, then X ≅ H^∞ by Theorem 15(a) with ϑ = z and by (P). Otherwise μ_ζ ≪ m for a.e. ζ, which is (iii) of Theorem 16.

(b) Let μ_ζ be representing measures of P. By (3.1) and (0.1), μ_ζ−ρ(ζ)δ_ζ−K(ζ,·)m annihilates A(D) for a.e. ζ, so it is absolutely continuous, and the singular part of μ_ζ is ρ(ζ)δ_ζ. By (3.2) |ρ| ≤ ‖P‖ a.e. It remains to show that P is w\*-continuous; then (a) applies, and μ_ζ has an atom if and only if ρ(ζ) ≠ 0 (for a.e. ζ). By the Krein–Šmulian theorem and since the ball of H^∞ is w\*-metrizable, it is enough that f_n → f w\*, ‖f_n‖ ≤ 1, implies Pf_n → Pf w\*. For a.e. ζ, K(ζ,·) ∈ L^1 and hence ∫K(ζ,η)f_n(η)dm(η) → ∫K(ζ,η)f(η)dm(η); these integrals are equal to Pf_n(ζ)−ρ(ζ)f_n(ζ), resp. Pf(ζ)−ρ(ζ)f(ζ), a.e., and are bounded by 2‖P‖. So Pf_n−ρf_n → Pf−ρf w\* in L^∞ by dominated convergence, and ρf_n → ρf w\*. Finally, for g_n = Pz^n we have g_n−ρz^n → 0 a.e. by the Riemann–Lebesgue lemma, and g_n → 0 w\*, because P is w\*-continuous. So ∫K(ζ,η)g_n(η)dm(η) → 0 for a.e. ζ, and Pg_n = g_n gives (ρ−1)g_n → 0, hence (ρ−1)ρz^n → 0 a.e.; so ρ² = ρ a.e.

(c) *P is w\*-continuous.* If f_n → f w\*, ‖f_n‖ ≤ 1, then f_n → f weakly in L²(T), so Pf_n → Pf weakly in L²(T); as the Pf_n are bounded in H^∞, Pf_n → Pf w\*; so P is w\*-continuous by the Krein–Šmulian theorem, as in (b).

Let ⟨·,·⟩ be the scalar product of L²(T), z the multiplication by z in L²(T), L the integral operator with the bounded kernel (η−ζ)K(ζ,η), and Δ = P̃z−zP̃−L. Δ is bounded in L²(T), and Δf = 0 a.e. outside of the support of f. So Δ(1_If) = 1_IΔf for every arc I and f ∈ L²(T), and Δ is the multiplication by a function d ∈ L^∞. For an arc I and ζ_0 ∈ I we have ‖(z−ζ_0)1_I‖\_2 ≤ 2πm(I)^{3/2} and P̃z−zP̃ = P̃(z−ζ_0)−(z−ζ_0)P̃; hence

|∫\_Id dm| = |⟨Δ1_I,1_I⟩| ≤ |⟨P̃((z−ζ_0)1_I),1_I⟩|+|⟨P̃1_I,conj(z−ζ_0)1_I⟩|+|⟨L1_I,1_I⟩| ≤ (4π‖P̃‖+C)m(I)².

So d = 0 a.e. by Lebesgue's differentiation theorem, i.e. P(zf)−zPf = Lf for all polynomials f. By (3.1) this means: for a.e. ζ the finite measure (η−ζ)μ_ζ−(η−ζ)K(ζ,η)m (in the variable η) annihilates all polynomials. By F. and M. Riesz it is ≪ m; so μ_ζ ≪ m on T∖{ζ}, the singular part of μ_ζ is a multiple of δ_ζ, and (a) applies. ∎

**Remark 4.3 (two summands).** Let H^∞ = X⊕Y with w\*-continuous projections. If Y_\* has the Radon–Nikodým property, then X ≅ H^∞, and X_\* does not have it. Indeed, by Theorem 16 the representing measures μ_ζ of the projection onto Y are absolutely continuous; so the measures δ_ζ−μ_ζ, which represent the projection onto X, have atoms, and Theorem 15(b) and Theorem 16 apply.

**Remark 4.4 (direct sums of finite-dimensional spaces).** Let E_n ⊂ H^∞ be finite-dimensional and C-complemented in H^∞, n ∈ ℕ. *Then (ΣE_n)\_∞ is w\*-isomorphic to the range of a w\*-continuous projection in H^∞ which satisfies (i)–(iii) of Theorem 16.* So in the class of Theorem 16(b) Bourgain's conjecture contains the following question. Let E_n ⊂ H^∞ be finite-dimensional and uniformly complemented. Is it true that the A_k factor uniformly through the finite sums (E_1⊕…⊕E_n)\_∞, or that the E_n are uniformly complemented in l^∞? (By [I, Theorem 1] and (LR) the first alternative means (ΣE_n)\_∞ ≅ H^∞; by Lindenstrauss' theorem the second one means that (ΣE_n)\_∞ is finite-dimensional or ≅ l^∞. Whether the E_n have in the second case uniformly bounded distance from the spaces l^∞\_d, d = dim E_n, is a well-known open problem, the P_λ-problem.)

*Proof.* By (LR) there are w\*-continuous projections P_n of H^∞ onto E_n, ‖P_n‖ ≤ 2C. Let J_n ⊂ T be disjoint closed arcs with midpoints ζ_n, ε = 1/(8C+8), and F_n ∈ A(D), |F_n| ≤ 1, F_n(ζ_n) = 1, |F_n| ≤ ε2^{-n} on T∖J_n (F_n = ((1+ζ̄_nz)/2)^{N_n}). For w_n = r_nζ_n, 0 < r_n < 1, let h_{w_n}(z) = (z−w_n)/(1−w̄_nz), κ_{w_n} = h_{w_n}^{-1}, and

U((e_n)\_n) = Σ_nF_n·(e_n∘h_{w_n}), Wf = (P_n(f∘κ_{w_n}))\_n.

On T, Σ|F_n| ≤ 1+ε, so ‖U‖ ≤ 2; ‖W‖ ≤ 2C; both are w\*-continuous. The n-th coordinate of WU(e) is P_n((F_n∘κ_{w_n})e_n+y_n), where |y_n| ≤ 2‖e‖ on T and |y_n(ζ)| ≤ ε‖e‖ if κ_{w_n}(ζ) ∈ J_n. Write P_nf(x) = ∫fφ_{n,x}dm for a.e. x ∈ T. The classes of the φ_{n,x} in L^1/H^1_0 are in a ball of radius 2C of a finite-dimensional space; so we can choose the φ_{n,x} in a compact subset (depending on n) of the ball of radius 2C+1 of L^1 (Bartle–Graves). As r_n → 1, κ_{w_n}(ζ) → ζ_n for every ζ ≠ −ζ_n; hence F_n∘κ_{w_n} → 1 a.e., the measure of {κ_{w_n} ∉ J_n} tends to 0, and by compactness, uniformly in x, ∫|1−F_n∘κ_{w_n}||φ_{n,x}|dm → 0 and ∫\_{κ_{w_n}∉J_n}|φ_{n,x}|dm → 0. So for r_n close to 1 (depending on n), ‖(WUe)\_n−e_n‖ ≤ (ε(2C+1)+1/8)‖e‖ ≤ ‖e‖/2. Thus WU is invertible, (WU)^{-1} is w\*-continuous, U(WU)^{-1}W is a w\*-continuous projection onto the range of U, and this range is w\*-isomorphic to (ΣE_n)\_∞. Its predual is isomorphic to (ΣE_n\*)\_1, which has the Radon–Nikodým property. ∎

## 5. Unconditional decompositions and C\*-algebras: proof of Proposition 18

Facts used (Bourgain, Acta Math. 152 (1984), Cor. 2.7, Cor. 2.11 and the sentence after it, pp. 20–22): (H^∞)\* has cotype 2, and there is K_0 with π_1(u) ≤ K_0‖u‖ for all bounded u : (H^∞)\* → l². Here π_1 is the 1-summing norm.

**Lemma 5.1.** Let X be the range of a bounded projection P in H^∞, and let B_1,…,B_n be projections in X with B_iB_j = 0 (i ≠ j), ΣB_i = id_X and ‖Σε_iB_i‖ ≤ M for all unimodular ε_i. Then

(U) M^{-1}max_i‖B_ix‖ ≤ ‖x‖ ≤ C max_i‖B_ix‖ (x ∈ X), and Σ_i‖B_i\*z‖ ≤ C‖z‖ (z ∈ X\*), with C = C(‖P‖,M).

*Proof.* The first inequality follows by averaging over the ε_i. Let Z = X\*, J : X → H^∞ the inclusion, P : H^∞ → X. Then PJ = id_X, so J\*P\* = id_Z. As P\* : Z → (H^∞)\* is an isomorphism onto its range (‖z‖ ≤ ‖P\*z‖ ≤ ‖P‖‖z‖), Z has cotype 2 with a constant C_2 = C_2(‖P‖). If u : Z → l², then u = (uJ\*)P\* and π_1(u) ≤ K_0‖P‖‖u‖. Let D_i = B_i\*; so D_iD_j = 0 (i ≠ j), D_i² = D_i, ‖Σε_iD_i‖ ≤ M. Fix z ∈ Z, z_i = D_iz, and choose x_i ∈ X, ‖x_i‖ ≤ 1, ⟨z_i,x_i⟩ ≥ ½‖z_i‖. Put u : Z → l²_n, u(y) = (⟨D_iy,x_i⟩)\_{i≤n}. By cotype 2, ‖u(y)‖ ≤ (Σ‖D_iy‖²)^{1/2} ≤ C_2(E_±‖Σ±D_iy‖²)^{1/2} ≤ C_2M‖y‖. Since D_jz_i = δ_{ij}z_i, u(z_i) = ⟨z_i,x_i⟩e_i. Hence

½Σ‖z_i‖ ≤ Σ‖u(z_i)‖ ≤ π_1(u)·sup_{|ε_i|=1}‖Σε_iz_i‖ ≤ K_0‖P‖C_2M·M‖z‖.

This is the last inequality in (U). For x ∈ X, ‖z‖ ≤ 1 we get |⟨z,x⟩| = |Σ_i⟨D_iz,B_ix⟩| ≤ C max‖B_ix‖. ∎

**Proof of Proposition 18(a).** The first statement is Lemma 5.1. Let X be isomorphic to V\*, let V = ⊕V_n be an unconditional Schauder decomposition, and b_n : V → V_n its projections. The operators on X which correspond to b_n\*, n ≤ N, and to id−Σ_{n≤N}b_n\* satisfy the hypotheses of Lemma 5.1 with M independent of N. By (U), restricted to V ⊂ V\*\* ≅ X\*, Σ_{n≤N}‖b_nv‖ ≤ C‖v‖ with C independent of N. So V ≅ (ΣV_n)\_1 and X ≅ (ΣV_n\*)\_∞. If dim V_n ≤ d for all n, then V_n\* is uniformly isomorphic to l^∞\_{dim V_n}, and X ≅ l^∞ if dim X = ∞. ∎

**Proof of Proposition 18(b).** Let i : 𝒜 → X be an isomorphism, 𝒜 a C\*-algebra. 𝓜 = 𝒜\*\* is a von Neumann algebra with predual 𝒜\*.

*There is n_0 such that 𝓜 does not contain n_0+1 non-zero mutually orthogonal equivalent projections.* Let e_{jk} ∈ 𝓜, 1 ≤ j,k ≤ n, be matrix units (e_{jk}e_{lm} = δ_{kl}e_{jm}, e_{jk}\* = e_{kj}), e_{11} ≠ 0, and φ a normal state of 𝓜 with φ(e_{11}) = 1. Let a : l²_n → 𝓜, a(t) = Σ_jt_je_{1j}, and b : 𝓜 → l²_n, b(x) = (φ(e_{11}xe_{j1}))\_j. Then ‖a(t)‖² = ‖a(t)a(t)\*‖ = ‖Σ|t_j|²e_{11}‖ = |t|², ba = id, and ‖b‖ ≤ 1: for |s| = 1, |Σs_jφ(e_{11}xe_{j1})| = |φ(e_{11}x·Σs_je_{j1})| ≤ ‖x‖, since ‖Σs_je_{j1}‖ = 1. As φ is normal, b = (b_\*)\* with b_\* : l²_n → 𝒜\*, and with a_\* = a\*|\_{𝒜\*} : 𝒜\* → l²_n we have a_\*b_\* = id, ‖a_\*‖,‖b_\*‖ ≤ 1. Now 𝒜\* ≅ X\*, so by the proof of Lemma 5.1 π_1(a_\*) ≤ C_3, where C_3 depends only on ‖P‖ and i. So √n = π_2(id_{l²_n}) ≤ π_1(a_\*) ≤ C_3.

By the type decomposition of von Neumann algebras 𝓜 is therefore a finite direct sum of algebras L^∞(Ω_k,M_k), k ≤ n_0 (the parts of type I_k with k > n_0, I_∞, II and III contain more than n_0 orthogonal equivalent nonzero projections, if they are not 0). So X\*\* ≅ 𝓜 is isomorphic to a space L_∞(ν), and it is injective. X is complemented in the dual space H^∞, hence in X\*\*. So X is injective, hence complemented in L^∞(T) ≅ l^∞, and by Lindenstrauss' theorem X is finite-dimensional or ≅ l^∞. ∎

**Remark 5.2.** *No complemented subspace X of H^∞ has a Schauder decomposition X = ⊕X_n, conditional or not, with infinitely many nonzero terms.* This is a special case of a theorem of D. W. Dean (see Section 10): a Grothendieck space with the Dunford–Pettis property has no such decomposition. We give a short proof. H^∞ has both properties (Bourgain, Studia Math. 75 (1983), 193–216; Acta Math. 152 (1984), Corollary 5.4 (i), p. 43), hence also X. Let S_N be the partial sum projections; they are uniformly bounded. For x\* ∈ X\* we have S_N\*x\* → x\* w\*, hence weakly; so the linear space ∪\_N S_N\*X\* is dense in X\* for the weak topology, hence for the norm, and S_N\*x\* → x\* in norm. Take unit vectors x_n ∈ X_n for infinitely many n. Then |x\*(x_n)| ≤ ‖x\*−S_{n−1}\*x\*‖ → 0 for x\* ∈ X\*, so x_n → 0 weakly. Take y_n\* ∈ X\* with ‖y_n\*‖ = 1 = y_n\*(x_n), and x_n\* = (S_n−S_{n−1})\*y_n\*. These functionals are bounded and x_n\*(x) → 0 for every x ∈ X; so x_n\* → 0 weakly. But x_n\*(x_n) = 1, which contradicts the Dunford–Pettis property.

## 6. If K_θ^∞ is complemented, then θ is CN

In Sections 6 to 8 H_0^∞ = zH^∞, h_w(ζ) = (ζ−w)/(1−w̄ζ), κ_w = h_w^{-1}, P_− is the orthogonal projection of L²(T) onto conj(H_0²), and P_+ = I−P_−. On T, f ⊥ θH² if and only if θ̄f ⊥ H². Unimodular constants are counted as CN.

*Trivial parts of Theorem 19.* Finite-dimensional spaces and l^∞ are injective, so (iii) ⇒ (ii); (ii) ⇒ (i) by restriction. We have to prove (i) ⇒ (iii) and "θ is CN".

**Normalisation.** K_{zθ} = K_θ ⊕ ℂθ, so K_{zθ}^∞ = K_θ^∞ + ℂθ. Hence K_θ^∞ is complemented in H^∞ iff K_{zθ}^∞ is; θ is CN iff zθ is; K_θ^∞ is finite-dimensional or ≅ l^∞ iff K_{zθ}^∞ is (closed hyperplanes of l^∞ are ≅ l^∞). Moreover

 X_θ := K_{zθ}^∞ = H^∞ ∩ θ·conj(H^∞), and {f∘κ_w : f ∈ X_θ} = X_{θ∘κ_w} (w ∈ D).

If P is a projection of H^∞ onto X_θ, then f ↦ (P(f∘h_w))∘κ_w is a projection of H^∞ onto X_{θ∘κ_w} with the same norm.

**Proof that θ is CN.** Let P be a projection of H^∞ onto X_θ and suppose that θ is not CN. By [I, (4.2)] there are w_j ∈ D with θ_j := θ∘κ_{w_j} → 0 locally uniformly in D. Let P_j be the projection onto X_{θ_j} just described, ‖P_j‖ = ‖P‖. Fix N ≥ 1. Let c_{j,i} be the Taylor coefficients of θ_j, s_j = Σ_{i\<N} c_{j,i}z^i and δ_j = Σ_{i\<N}|c_{j,i}|; so δ_j → 0. The function q_j = z^{−N}(θ_j − s_j) is in H^∞ and ‖q_j‖ ≤ 1+δ_j. Define

 T_jg = θ̄_j·P_j(q_jg) (g ∈ H^∞); T_j : H^∞ → conj(H^∞), ‖T_j‖ ≤ (1+δ_j)‖P‖.

Let 0 ≤ m ≤ N and f_m = P_+(z̄^{N−m}θ_j) = z̄^{N−m}θ_j − r_m, r_m = Σ_{i\<N−m} c_{j,i}z^{i−N+m}. Then ‖r_m‖ ≤ δ_j, f_m ∈ H^∞ and θ̄_jf_m = z̄^{N−m} − θ̄_jr_m ∈ conj(H^∞); so f_m ∈ X_{θ_j}. On T, q_jz^m − f_m = −z̄^{N−m}s_j + r_m has norm ≤ 2δ_j. Hence

 T_jz^m = θ̄_jf_m + θ̄_jP_j(q_jz^m − f_m) = z̄^{N−m} + (error of norm ≤ (1+2‖P‖)δ_j), 0 ≤ m ≤ N.

For t ∈ ℝ let (ρ_tg)(z) = g(e^{it}z). For a polynomial g let R_jg be the w\*-integral (2π)^{-1}∫\_0^{2π}e^{−iNt}ρ_{−t}T_jρ_tg dt in L^∞ = (L^1)\*. (T_jρ_tg is a trigonometric polynomial in t with coefficients in L^∞, and t ↦ ⟨ρ_{−t}F,φ⟩ is continuous for F ∈ L^∞, φ ∈ L^1.) So ‖R_jg‖ ≤ (1+δ_j)‖P‖‖g‖, and comparing Fourier coefficients, R_jz^m = a_mz^{m−N}, where a_m is the (m−N)-th Fourier coefficient of T_jz^m. As T_jz^m ∈ conj(H^∞), a_m = 0 for m > N; and |a_m − 1| ≤ (1+2‖P‖)δ_j for 0 ≤ m ≤ N. With j → ∞ we get for every polynomial g and every N

 ‖Σ_{m≤N} ĝ(m)z^m‖ ≤ ‖P‖‖g‖.

This contradicts Landau's theorem (the Taylor partial sums of the functions in the unit ball of H^∞ are not uniformly bounded; apply the inequality to Fejér means). So θ is CN. ∎

## 7. The CN case: preparations

In Sections 7 and 8 θ is a CN Blaschke product with θ(0) = 0 (replace θ by zθ). Λ is its zero sequence; sums over λ ∈ Λ count multiplicities. ρ(z,λ) = |h_λ(z)|, B(λ) = {z ∈ D : ρ(z,λ) ≤ 1/2}. Put

 E := θ̄K_θ^∞ = conj(H_0^∞) ∩ θ̄H^∞ ⊂ L^∞(T).

E is w\*-closed and isometric to K_θ^∞. If θ(λ) = 0, then

(7.1) e_λ(ζ) := 1/(ζ−λ) ∈ E, because e_λ = ζ̄/(1−λζ̄) ∈ conj(H_0^∞) and θe_λ ∈ H^∞.

**Carleson measures.** By Carleson's theorem (and additivity)

(7.2) M := sup_{z∈D}Σ_λ(1−ρ(z,λ)²) < ∞; the measure ν := Σ_λ(1−|λ|)δ_λ satisfies ν{λ : |λ−ξ| ≤ r} ≤ 5Mr (ξ ∈ T, 0 < r ≤ 2). Conversely, a Blaschke product with M < ∞ is CN: each disc {λ : ρ(z,λ) ≤ 1/2} contains at most 4M/3 zeros, so Λ is a finite union of sequences with ρ(λ,λ') > 1/2 (λ ≠ λ'), and these satisfy Carleson's condition, because −log t ≤ 4(1−t) for 1/4 ≤ t ≤ 1.

For the second part take z = (1−r/2)ξ; if |λ−ξ| ≤ r, then |1−z̄λ| ≤ 3r/2 and 1−ρ(z,λ)² = (1−|z|²)(1−|λ|²)/|1−z̄λ|² ≥ (r/2)(1−|λ|)/(9r²/4). In the sequel C denotes constants which depend only on M, C_0 numerical constants; they may change from line to line.

(7.3) Let z ∈ B(λ). From |z−λ| ≤ ½|1−z̄λ| ≤ ½(1−|z|²)+½|z−λ| we get |z−λ| ≤ 1−|z|², and by symmetry |z−λ| ≤ 1−|λ|². So |ξ−λ| ≤ |ξ−z|+2(1−|z|) ≤ 3|ξ−z| for |ξ| ≥ 1. Also 3/4 ≤ 1−ρ(z,λ)² ≤ 4(1−|z|²)/(1−|λ|²), since |1−λ̄z| ≥ (1−|λ|²)/2.

**Kernels.** Let K_l(u) = Σ_{|n|<2^l}(1−2^{−l}|n|)u^n = 2^{−l}|1+u+…+u^{2^l−1}|² (u ∈ T, l ≥ 0) be the Fejér kernels; K_l ≥ 0, ∫K_l dm = 1, K_l(1) = 2^l, K_l(u) ≤ 4·2^{−l}|u−1|^{−2}. Put

 Φ_l(u) = 2^{−l}u^{3·2^l}K_l(u) = Σ_mφ_{l,m}u^m; φ_{l,m} ≥ 0, Σ_mφ_{l,m} = 1, φ_{l,m} = 0 unless 2·2^l < m < 4·2^l.

(7.4) Φ_l(1) = 1, |Φ_l| ≤ 1, |Φ_l(u)−1| ≤ 4·2^l|u−1|, |Φ_l(u)| ≤ 4(2^l|u−1|)^{−2}.

For f ∈ L^1(T) let V_{−1}f = f̂(0), V_Lf = f\*(2K_{L+1}−K_L) (L ≥ 0), Δ_l = V_l−V_{l−1} (l ≥ 0). V_L multiplies f̂(n) by 1 if |n| ≤ 2^L and by 0 if |n| ≥ 2^{L+1}. So

(7.5) ‖V_Lf‖\_∞ ≤ 3‖f‖\_∞, ‖Δ_lf‖\_∞ ≤ 6‖f‖\_∞, V_Lf → f w\* for f ∈ L^∞(T); Δ_lf = Σ_nβ_l(|n|)f̂(n)z^n with 0 ≤ β_l ≤ 1, β_l(n) = 0 unless 2^{l−1} < n < 2^{l+1}.

For l ≥ 1 the function β_l is piecewise linear, with changes of slope 2·2^{−l}, −3·2^{−l}, 2^{−l} at 2^{l−1}, 2^l, 2^{l+1}; β_0(1) = 1. So for b_l(z) = Σ_{n≥1}β_l(n)z^n and |z| ≤ 1 we have |b_l(z)| ≤ 2^{l+1}, |(1−z)²b_l(z)| ≤ 6·2^{−l}, and

(7.6) |b_l(z)| ≤ C_02^l(1+2^l|1−z|)^{−2} (|z| ≤ 1).

Finally let d_l(ξ) = Σ_λ(1−|λ|)·2^l(1+2^l|ξ−λ|)^{−2} (ξ ∈ T, l ≥ 0).

**Lemma 7.1 (residues).** For F ∈ H^∞: |∫\_Tθ̄F dm| ≤ C Σ_λ(1−|λ|)·sup_{B(λ)}|F|.

*Proof.* Let θ_n be the product of the first n Blaschke factors of θ, where the first factor is z; θ_n → cθ in L²(T), |c| = 1, for suitably normalised factors. It suffices to prove the inequality for θ_n with C independent of n, and for F(rz), r < 1, instead of F; then let first r → 1 and then n → ∞. (The number M of θ_n is not larger than that of θ, and for fixed n F(r·) → F uniformly on the compact sets B(λ_1),…,B(λ_n).) So let F be analytic on the closed disc, and let λ_1 = 0, λ_2,…,λ_n be the zeros of θ_n. Let χ_0 ∈ C^∞(ℝ), 0 ≤ χ_0 ≤ 1, χ_0 = 1 on (−∞,1/4], χ_0 = 0 on [1/2,∞), |χ_0'| ≤ 8, and χ = Π_{j≤n}(1−χ_0(ρ(z,λ_j))). χ is smooth on the closed disc, χ = 1 near T, and χ = 0 where some ρ(z,λ_j) ≤ 1/4. By Green's formula

 ∫\_Tθ̄_nF dm = (1/2πi)∫\_T F/(zθ_n) dz = (1/π)∬\_D (∂χ/∂z̄)·F/(zθ_n) dA.

Where ∂χ/∂z̄ ≠ 0 we have ρ(z,λ_j) ≥ 1/4 for all j ≤ n. There |z| ≥ 1/4, and log|θ_n(z)|^{−2} = Σ_jlogρ(z,λ_j)^{−2} ≤ Σ_j(1−ρ(z,λ_j)²)/ρ(z,λ_j)² ≤ 16M. Moreover |∂ρ(z,λ_j)/∂z̄| = |h'\_{λ_j}(z)|/2 ≤ 1/(2(1−|z|²)) (Schwarz–Pick), so |∂χ/∂z̄| ≤ Σ_{j : z∈B(λ_j)}4/(1−|z|²). Hence |∫θ̄_nF dm| ≤ C Σ_j∬\_{B(λ_j)}|F|dA/(1−|z|²). By (7.3) B(λ) is contained in a disc of radius 1−|λ|², and 1−|z|² ≥ (3/16)(1−|λ|²) on B(λ); so ∬\_{B(λ)}dA/(1−|z|²) ≤ C_0(1−|λ|). ∎

**Lemma 7.2 (weak type).** For g ∈ L^1(T) let 𝒞g(z) = ∫g(ζ)/(ζ−z) dm(ζ), z ∈ D. Then ν{|𝒞g| > t} ≤ C‖g‖\_1/t (t > 0).

*Proof.* Write ζ̄g = Σ_{j=0}^3 i^jg_j, g_j ≥ 0, ‖g_j‖\_1 ≤ ‖g‖\_1, and q_j(z) = ∫g_j(ζ)/(1−ζ̄z) dm(ζ); then 𝒞g = Σ_ji^jq_j. Let q = q_j ≢ 0 and s = t/4. Then Re q > 0. The harmonic function W = Re(q/(q+s)) = (|q|²+s·Re q)/(|q|²+2s·Re q+s²) has values in (0,1), W ≥ 1/2 where |q| ≥ s, and W(0) = q(0)/(q(0)+s) ≤ ‖g‖\_1/s. W is the Poisson integral of its boundary function. By Carleson's embedding theorem ν{|q| > s} ≤ 4∫W²dν ≤ C∫\_TW²dm ≤ C∫\_TW dm = C·W(0) ≤ C‖g‖\_1/s. Add the four inequalities. ∎

**Lemma 7.3 (distance to E).** Let ξ ∈ T, L ≥ 0, and let c_0,…,c_L be complex numbers with |c_l| ≤ d_l(ξ). Then the distance in L^∞(T) of the polynomial p(ζ) = Σ_{l=0}^Lc_lΦ_l(ξ̄ζ) from E is ≤ C.

*Proof.* As E is w\*-closed, the distance is sup|∫pg dm| over all g ∈ L^1(T), ‖g‖\_1 ≤ 1, which annihilate E. Fix such a g. By (7.1)

(7.7) ∫g(ζ)/(ζ−λ) dm(ζ) = 0 (λ ∈ Λ).

Let τ = |ζ−ξ|, S_i = {λ ∈ Λ : 2^{−i−1} < |λ−ξ| ≤ 2^{−i}}, ν_i = ν(S_i) (i ≥ −1), γ_i = ∫\_{τ≤2^{−i−2}}g dm, w_i(ζ) = min(2^iτ,(2^iτ)^{−1}), G_i = ∫|g|w_i dm. Then Σ_{i∈ℤ}w_i ≤ 4, so Σ_iG_i ≤ 4. By (7.2) 2^iν_i ≤ 5M. As (1+2^{l−i−1})^{−2} ≤ 4·2^{−2(l−i)} for i < l,

(7.8) d_l(ξ) ≤ Σ_{i≥−1}2^lν_i(1+2^{l−i−1})^{−2} ≤ 4Σ_{i≥−1}2^{−|i−l|}2^iν_i ≤ C.

*Step 1.* By (7.4), |∫Φ_l(ξ̄ζ)g dm − γ_l| ≤ ∫\_{τ≤2^{−l−2}}|Φ_l−1||g|dm+∫\_{τ>2^{−l−2}}|Φ_l||g|dm ≤ C_0G_l. So |∫pg dm| ≤ Σ_{l=0}^Ld_l(ξ)|γ_l|+C.

*Step 2: 2^iν_i|γ_i| ≤ C·G_i for all i ≥ −1.* Let ν_i > 0. For λ ∈ S_i split (7.7) as I_1+I_2+I_3 = 0, with the domains τ ≤ 2^{−i−2}, 2^{−i−2} < τ ≤ 2^{−i+1}, τ > 2^{−i+1}. In I_1 |ζ−λ| ≥ 2^{−i−2}; so |I_1−γ_i/(ξ−λ)| ≤ ∫\_{τ≤2^{−i−2}}|g|τ/(|ζ−λ||ξ−λ|)dm ≤ 8·2^iG_i. In I_3 |ζ−λ| ≥ τ/2; so |I_3| ≤ ∫\_{τ>2^{−i+1}}2|g|/τ dm ≤ 2·2^iG_i. I_2 = 𝒞g_i(λ), where g_i = g·1_{2^{−i−2}<τ≤2^{−i+1}}, and ‖g_i‖\_1 ≤ 4G_i, since w_i ≥ 1/4 there. Lemma 7.2, with a number t = C‖g_i‖\_1/ν_i, gives ν{|𝒞g_i| > t} ≤ ν_i/2 < ν_i (if g_i ≠ 0); so there is a λ ∈ S_i with |I_2| ≤ CG_i/ν_i. For this λ, 2^i|γ_i| ≤ |γ_i|/|ξ−λ| ≤ C(2^i+1/ν_i)G_i. Multiply by ν_i and use 2^iν_i ≤ 5M.

*Step 3.* By (7.8), Σ_ld_l(ξ)|γ_l| ≤ 4Σ_{i,l}2^{−|i−l|}2^iν_i|γ_i|+20M·Σ_{i,l}2^{−|i−l|}|γ_l−γ_i|. The first sum is ≤ CΣ_iG_i ≤ C by Step 2. In the second sum |γ_l−γ_i| is at most the integral of |g| over {2^{−max(i,l)−2} < τ ≤ 2^{−min(i,l)−2}}; a given ζ lies in this set for at most 2k pairs (i,l) with |i−l| = k. So the second sum is ≤ Σ_{k≥1}2k·2^{−k}‖g‖\_1 ≤ 4. ∎

**Lemma 7.4.** For f ∈ L^1(T), L ≥ 0 and ξ,ζ ∈ T put

 U_L^f(ξ,ζ) = f̂(0)+Σ_{l=0}^LΔ_lf(ξ)·Φ_l(ξ̄ζ).

(a) U_L^f(ξ,ξ) = V_Lf(ξ).  
(b) U_L^f(ξ,ζ) = Σ_{m≥0}u_m(ξ)ζ^m, a finite sum, where u_0 = f̂(0) is constant, and for m ≥ 1 u_m is a trigonometric polynomial with only negative frequencies.  
(c) |U_L^f| ≤ C_0‖f‖\_∞ if f ∈ L^∞(T).  
(d) If h ∈ H^∞ and v = P_−(θ̄h), then |Δ_lv(ξ)| ≤ C‖h‖d_l(ξ), and U_L^v(ξ,·) has distance ≤ C‖h‖ from E, for all ξ ∈ T, l ≥ 0, L ≥ 0.

*Proof.* (a) Φ_l(1) = 1. (b) For m ≥ 1, u_m(ξ) = Σ_lφ_{l,m}Δ_lf(ξ)ξ^{−m}. Only l with 2·2^l < m occur, and the frequencies n of Δ_lf satisfy |n| < 2·2^l; so n−m < 0. (c) Let τ = |ζ−ξ| > 0 and let l_0 be the largest l ∈ {0,…,L} with 2^lτ ≤ 1, l_0 = −1 if there is none. Then U_L^f(ξ,ζ) = V_{l_0}f(ξ)+Σ_{l≤l_0}Δ_lf(ξ)(Φ_l(ξ̄ζ)−1)+Σ_{l_0\<l≤L}Δ_lf(ξ)Φ_l(ξ̄ζ), and by (7.4), (7.5) |U_L^f| ≤ C_0‖f‖\_∞(1+Σ_{2^lτ≤1}2^lτ+Σ_{2^lτ>1}(2^lτ)^{−2}) ≤ C_0‖f‖\_∞. (d) v̂(n) = 0 for n ≥ 0, and v̂(−n) = ∫θ̄hζ^n dm for n ≥ 1. So

 Δ_lv(ξ) = Σ_{n≥1}β_l(n)ξ^{−n}∫θ̄hζ^n dm = ∫\_Tθ̄(ζ)h(ζ)b_l(ξ̄ζ) dm(ζ).

By Lemma 7.1 with F(z) = h(z)b_l(ξ̄z), (7.6), and |ξ−λ| ≤ 3|ξ−z| for z ∈ B(λ) (see (7.3)), |Δ_lv(ξ)| ≤ C‖h‖d_l(ξ). As v̂(0) = 0, Lemma 7.3 (after division by C‖h‖) gives the last statement. ∎

## 8. The CN case: end of the proof of Theorem 19; proof of Theorem 20

Let P be a projection of H^∞ onto K_θ^∞, θ CN, θ(0) = 0.

**Two projections onto E.** Let P̃f = θ̄P(θf). This is a projection of θ̄H^∞ onto E, ‖P̃‖ = ‖P‖; note that H^∞ ⊂ θ̄H^∞ and E ⊂ θ̄H^∞. Let Jf = θ̄z̄f̄ (f ∈ L^∞). J is an antilinear isometry, J² = id, and J maps conj(H_0^∞) onto θ̄H^∞ and θ̄H^∞ onto conj(H_0^∞). So JE = E, and P^♯ := JP̃J is a linear projection of conj(H_0^∞) onto E, ‖P^♯‖ = ‖P‖.

**The diagonal.** Let U(ξ,ζ) = Σ_{m=0}^Ru_m(ξ)ζ^m, where u_0 is constant and the u_m, m ≥ 1, are trigonometric polynomials with only negative frequencies. Define

 (𝒟U)(ξ) = Σ_{m=0}^Ru_m(ξ)·(P̃z^m)(ξ).

(8.1) 𝒟U ∈ conj(H_0^∞), because P̃z^m ∈ E ⊂ conj(H_0^∞).  
(8.2) ‖𝒟U‖\_∞ ≤ ‖P‖·sup_ξ‖U(ξ,·)‖\_∞.  
(8.3) |U(ξ,ξ)−(𝒟U)(ξ)| ≤ (1+‖P‖)·sup_{ξ'}dist(U(ξ',·),E) for almost every ξ.

*Proof of (8.2), (8.3).* Choose Borel functions representing P̃z^m, 0 ≤ m ≤ R, and for p = Σ_{m≤R}p_mz^m put (P̃p)(ξ) = Σp_m(P̃z^m)(ξ). For fixed p we have for a.e. ξ: |(P̃p)(ξ)| ≤ ‖P‖‖p‖, and |p(ξ)−(P̃p)(ξ)| ≤ (1+‖P‖)dist(p,E), because p−P̃p = (p+e)−P̃(p+e) for e ∈ E. Outside one null set these inequalities hold for all p in a countable dense subset of the space of polynomials of degree ≤ R and hence, both sides being continuous in p, for all these polynomials. For ξ outside this null set take p = U(ξ,·); then (P̃p)(ξ) = (𝒟U)(ξ). ∎

**The operators Ψ and Ξ.** Let 𝔘 be a free ultrafilter on ℕ. By Lemma 7.4 (b), (c), (8.1) and (8.2), 𝒟U_L^f ∈ conj(H_0^∞) and ‖𝒟U_L^f‖ ≤ C_0‖P‖‖f‖ for f ∈ L^∞(T). So

 Ψ : L^∞(T) → conj(H_0^∞), Ψf = w\*-lim_{L→𝔘}𝒟U_L^f,

is a bounded linear operator. For h ∈ H^∞ let v = P_−(θ̄h). By Lemma 7.4 (a), (b), (d), (8.1) and (8.3), V_Lv−𝒟U_L^v ∈ conj(H_0^∞) has norm ≤ C(1+‖P‖)‖h‖. As v = 0 for h ∈ θH^∞, v depends only on the coset of h, and

 Ξ : H^∞/θH^∞ → conj(H_0^∞), Ξ(h+θH^∞) = w\*-lim_{L→𝔘}(V_Lv−𝒟U_L^v),

is a bounded linear operator. (Both maps are linear, because 𝒟U is linear in U and does not depend on R, and because f ↦ U_L^f, h ↦ v and the limit along 𝔘 are linear. The limits exist and belong to conj(H_0^∞), because bounded sets are relatively w\*-compact and conj(H_0^∞) is w\*-closed.) If e ∈ E and h = θe (∈ K_θ^∞), then v = P_−e = e. By (7.5)

(8.4) Ψe+Ξ(θe+θH^∞) = w\*-lim V_Le = e (e ∈ E).

**Conclusion.** Let a : E → L^∞(T)⊕H^∞/θH^∞, a(e) = (e,θe+θH^∞), and b(f,x) = P^♯(Ψf+Ξx) ∈ E. Both are bounded, and by (8.4) ba(e) = P^♯e = e for e ∈ E. So E is isomorphic to a complemented subspace of L^∞(T)⊕H^∞/θH^∞. By [I, (4.1)] H^∞/θH^∞ is finite-dimensional or ≅ l^∞, and L^∞(T) ≅ l^∞ (Pełczyński). So E is isomorphic to a complemented subspace of l^∞, and by Lindenstrauss' theorem K_θ^∞ ≅ E is finite-dimensional or ≅ l^∞. ∎

(The projection of l^∞ onto the copy of E has norm ≤ C(1+‖P‖)², C depending on M only, up to the constant in [I, (4.1)].)

**Aleksandrov's theorem.** Let X be a w\*-closed subspace of H^∞, S\*X ⊂ X. Then X = {0}, X = H^∞, or X = K_θ^∞ for a nonconstant inner function θ (A. B. Aleksandrov, Zap. Nauchn. Sem. LOMI 113 (1981), 7–26, Theorem 4; see also A. Limani and B. Malman, arXiv:2106.09828v1, Proposition 2.3, p. 10). So the last statement of Theorem 19 follows from (i) ⇔ (iii).

**Proof of Theorem 20.** By Section 6, θ is CN. X_θ = K_{zθ}^∞ is complemented; let P be a projection of H^∞ onto X_θ. For w ∈ D put θ_w = z·(θ∘κ_w). By the normalisation in Section 6, K_{θ_w}^∞ = X_{θ∘κ_w} is the range of a projection of norm ‖P‖. θ_w is CN, θ_w(0) = 0, its zeros are 0 and the points h_w(λ), λ ∈ Λ, and the number M of θ_w is ≤ 1+M(θ), because ρ is conformally invariant. So it is enough to show: *if θ is CN, θ(0) = 0 and P is a projection of H^∞ onto K_θ^∞, then*

(8.5) Σ_λ(1−|λ|)·log_2(1/(1−|λ|)) ≤ C(1+‖P‖), C depending only on M; we may assume that C is a nondecreasing function of M.

(Then (L) follows, since (1−|μ|²)log(e/(1−|μ|²)) ≤ 2(1−|μ|)(1+log(1/(1−|μ|))) and Σ_λ(1−|h_w(λ)|) ≤ M(θ).)

For l ≥ 0 put

 d°\_l(ξ) = Σ_{λ : 1−|λ|≤2^{−l}}(1−|λ|)·K_l(ξ·conj(λ/|λ|)) (λ/|λ| := 1 for λ = 0).

This is a trigonometric polynomial of degree < 2^l. If 1−|λ| ≤ 2^{−l}, then 1+2^l|ξ−λ| ≤ 2(1+2^l|ξ−λ/|λ||); so by the estimates of K_l, 0 ≤ d°\_l ≤ C_0d_l. Let U(ξ,ζ) = Σ_{l=0}^Ld°\_l(ξ)Φ_l(ξ̄ζ) = Σ_{m≥1}u_m(ξ)ζ^m. As in Lemma 7.4 (b), the u_m have only negative frequencies. By Lemma 7.3 dist(U(ξ,·),E) ≤ C for all ξ. By (8.3)

 |Σ_{l=0}^Ld°\_l(ξ)−(𝒟U)(ξ)| ≤ C(1+‖P‖) for a.e. ξ,

and ∫\_T𝒟U dm = 0 by (8.1). Integration gives Σ_{l=0}^L∫\_Td°\_l dm ≤ C(1+‖P‖). But ∫d°\_l dm = Σ_{1−|λ|≤2^{−l}}(1−|λ|), and the number of l ≥ 0 with 2^{−l} ≥ 1−|λ| is ≥ log_2(1/(1−|λ|)). Let L → ∞. ∎

*The example.* The zeros of B_N are λ_j = re^{2πij/N}, 1 ≤ j ≤ N, r^N = 1/2, and N(1−r) → log 2. For w = w_N the sum in (L) is ≥ N(1−r²)log(e/(1−r²)) ≥ c·log N; so K_θ^∞ is not complemented if B_N∘h_{w_N} divides θ for infinitely many N. The numbers M(B_N∘h_w) = M(B_N) are bounded: |1−λ̄_jz| ≥ c(δ+|arg z−2πj/N|), δ = 1−|z|+1/N, so Σ_j(1−|z|²)(1−|λ_j|²)/|1−λ̄_jz|² ≤ C_0(1−|z|)N^{−1}(δ^{−2}+Nδ^{−1}) ≤ C_0. For a finite product B' the sum σ_{B'}(z) = Σ(1−ρ(z,λ)²) over its zeros tends to 0 as |z| → 1, and σ_{B'∘h_w}(z) = σ_{B'}(h_w(z)) → 0 uniformly on compact subsets of D as |w| → 1. So we can choose N_1 < N_2 < … and w_j ∈ D inductively such that the sets {z : σ_{B_{N_j}∘h_{w_j}}(z) ≥ 2^{−j}} are pairwise disjoint. Let θ be the Blaschke product whose zeros are the zeros of all B_{N_j}∘h_{w_j}, with multiplicities (so θ = Π_jε_jB_{N_j}∘h_{w_j} with suitable constants ε_j of modulus 1). Then Σ_λ(1−ρ(z,λ)²) ≤ C_0+1 for all z ∈ D; for z = 0 this is the Blaschke condition. So θ exists, M(θ) ≤ C_0+1, and θ is CN; and K_θ^∞ is not complemented. ∎

## 9. What this does and does not settle

*Settled.* Bourgain's dichotomy (an infinite-dimensional complemented subspace X of H^∞ is ≅ l^∞ or ≅ H^∞) holds

* if X is the range of a projection of norm one (Theorem 14), or of projections with norms arbitrarily close to 1 (third supplement, Corollary K2), in particular if X is the space of the common fixed points of commuting w\*-continuous contractions; hence also if X is the range of S^{-1}PS with ‖P‖ = 1 and an isomorphism S of H^∞ onto itself;
* if X is the range of a projection P with ‖I−P‖ < 1+‖P‖ (Theorem 15 (f); then X ≅ H^∞), or if X is the kernel of a projection of norm ≤ 2, or an eigenspace of an involution of norm ≤ 3 (Theorem 15 (g));
* if X is w\*-closed and invariant under the backward shift (Theorem 19); here the projection is arbitrary;
* if X is the range of a w\*-continuous projection whose representing measures have atoms, or whose images under some nonconstant inner function have atoms, for ζ in a set of positive measure (Theorem 15; then X ≅ H^∞);
* if X contains, for some f ≠ 0 in H^∞ and some nonconstant ψ ∈ H^∞ which has modulus ‖ψ‖ = 1 on a set of positive measure, the functions fψ^n for a set of exponents n of positive upper density (Theorem 15 (d); then X ≅ H^∞);
* if X is the range of a projection which is the sum of the multiplication by a function ρ ≠ 0 and of an operator with an integrable kernel (Theorem 17 (b); then X ≅ H^∞);
* if X is the range of a projection which is made from a symmetric convolution semigroup on T as in Acuaviva's construction for L^1[0,1], or if X is isomorphic to a w\*-closed, rotation-invariant, complemented subspace of H^∞(D;ℂ^N), N ∈ ℕ (fourth supplement);
* if X is isomorphic to a C\*-algebra or to the dual of a space with an unconditional finite-dimensional Schauder decomposition with summands of bounded dimension (Proposition 18; then X ≅ l^∞).

*Not settled.*

1. **Bourgain's conjecture in general.** What is missing is still the implication of [I, Theorem 6]: if the A_k do not factor uniformly through a complemented subspace X, then X is a script-L_∞-space. The corresponding statement for operators T which are not projections ("if the A_k do not factor uniformly through T, then T factors through a script-L_∞-space") is false (second supplement, Proposition I); so a proof has to use P² = P. An equivalent form of the conjecture: every complemented subspace X ≠ {0} of H^∞ is isomorphic, as a Banach space, to a uniform algebra. (By [II, Theorem 7 (a)] this implies the conjecture; the converse holds because H^∞, l^∞ and l^∞\_n are uniform algebras.)
2. *Projections of norm > 1.* The proof of Theorem 14 is isometric. For ‖P‖ > 1, even for ‖P‖ close to 1, we have no analogue of (1.4), i.e. of the fact that X is a module over an algebra of functions, and in general we cannot prove the dichotomy for the range of P. (If ‖I−P‖ < 1+‖P‖, then PH^∞ ≅ H^∞ by Theorem 15 (f); on the kernel of P we have Theorem 15 (g), if ‖P‖ ≤ 2.) The third supplement contains a local result for norms close to 1: for every n there is δ_n > 0 such that, if ‖P‖ ≤ 1+δ_n, then the identity of A_n factors through X with an absolute constant, or every n-dimensional subspace of X is contained in a subspace of X which has Banach–Mazur distance ≤ 1+1/n to some l^∞\_N. This gives the dichotomy if there are projections onto X with norms arbitrarily close to 1. It does not give a number δ > 0 such that the dichotomy holds for all P with ‖P‖ ≤ 1+δ.
3. *w\*-continuous projections.* Let P be w\*-continuous, X = PH^∞ ≇ H^∞. By Theorem 15, for every nonconstant inner function ϑ the images ϑ(μ_ζ) of its representing measures have no atoms for a.e. ζ. Two cases are open: (α) for all ζ in a set of positive measure μ_ζ has a singular part ≠ 0, and it has no atoms (then dim X = ∞ and X is not ≅ l^∞ by Theorem 16, so the conjecture says that this case does not occur for X ≇ H^∞); (β) μ_ζ ≪ m for a.e. ζ. In case (β) X is isomorphic to a complemented subspace of a space (ΣA_{n_i})\_∞ by Theorem 16, and it remains to decide whether X is finite-dimensional or ≅ l^∞ if the A_k do not factor uniformly through X. This contains the question of Remark 4.4 on uniformly complemented finite-dimensional subspaces of H^∞, which seems to us the hard core of the problem. In the second supplement it is shown that the conjecture for w\*-continuous projections is equivalent to the conjunction of two statements: X ≅ H^∞ in case (α); and every infinite-dimensional complemented subspace of a certain l^1-sum 𝔼_\* of finite-dimensional spaces, for which H^∞ ≅ (𝔼_\*)\*, is ≅ l^1 or ≅ 𝔼_\*. *Comparison with L^1.* In L^1[0,1] the statement which corresponds to "X_\* ≅ L^1/H^1_0 in case (α)" is false: A. Acuaviva, arXiv:2609.17283v1, Theorem A, p. 2 (a complemented subspace with the Schur property, but without the Radon–Nikodým property). This does not decide case (α), which is a question on X and not on X_\*. His projections are matrices of convolution operators, formed with a convolution semigroup. The fourth supplement shows that the same construction with symmetric semigroups on T gives no counterexample for H^∞: the ranges are ≅ H^∞ or ≅ l^∞, and they are ≅ H^∞ in case (α). It also gives examples in case (α) for which no w\*-continuous operators a, b produce atoms, i.e. for which the representing measures of all these operators bPa have no atoms; so in general Theorem 15 (a) is not sufficient for a proof of "X ≅ H^∞ in case (α)". A test question: let X be complemented and suppose that X contains z^n for infinitely many n. Then X is not ≅ l^∞ (Remark 3.6 (3)). Is X ≅ H^∞?
4. The criteria of Theorem 15 are sufficient, not necessary, for general operators (see also Remark 3.6 (2)): for T = C_φ, φ(z) = (1+z)/2, the measures μ_ζ are Poisson kernels, so they are ≪ m, but the A_k factor uniformly through T. (In the upper half-plane T is, up to isometries, the restriction to {Im w > 1}. Take a(z^j) = e^{ijtw} with small t > 0, and for b the Fourier coefficients of the restriction to {Im w = 1} for the frequencies jt, j ≥ 0, with respect to a limit of the means (1/2R)∫\_{−R}^{R}dx, multiplied by the coefficients of a de la Vallée-Poussin kernel. The coefficients for the negative frequencies vanish by Cauchy's theorem, so ‖b‖ ≤ 3.)
5. *Backward-shift invariant subspaces.* We do not know a necessary and sufficient condition on θ for K_θ^∞ to be complemented. Nothing is proved for norm-closed invariant subspaces which are not w\*-closed. (An example is the hyperplane {f : χ_1(f) = χ_2(f)}, where χ_1 ≠ χ_2 are characters of H^∞ with χ_i(z) = 1; it is ≅ H^∞.) Spaces K_Θ^∞ with matrix-valued Θ are not treated.
6. For H^∞ of the polydisc or of the ball we have no positive result; in H^∞(D²) Lemma 1.1, Corollary 1.2 and Theorem 14 are false (Remark 1.8 (2)). For the disc algebra the analogue of Theorem 14 is Theorem J of the third supplement.

## 10. What is due to others

* *The first and the second note.* [I]: `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`, 30 December 2026. Used here: Theorem 1 (X ≅ H^∞ if the A_k factor uniformly through X; it depends on J. Bourgain, Studia Math. 75 (1983), 193–216, Lemma 10, p. 210, and on Wojtaszczyk's theorem (W)), the proof of Proposition 2.1 (its Steps 1 and 2 are due to Kislyakov; see T. W. Gamelin and S. V. Kislyakov, ESI preprint 710, pp. 10–12), Theorem 6, (P), (LR), and the formulas (4.1), (4.2) there. *An addition to the credits of [I], now also in Section 8 there:* if the maximal ideal space of the uniform algebra B has a Gleason part with more than one point, in particular if B ≠ ℂ1 is a closed subalgebra of H^∞ with 1 ∈ B (this is the case which [I, Theorem 2] needs), [I, Proposition 2.1] follows by the principle of local reflexivity from S. V. Kislyakov, *Uniform algebras as Banach spaces*, Zap. Nauchn. Sem. LOMI 65 (1976), 80–89, translated in J. Soviet Math. 16 (1981), 1102–1108, Theorem 1 (c), p. 1103 (pp. 1102–1103 read): then B\*\* contains a 1-complemented subspace isometric to H^∞. [II]: `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`, 30 December 2026. Theorem 7 (a) and Theorem 13 of [II] are used here only in comments (introduction, Sections 0, 2 and 9), in no proof.
* *Projections of norm one.* P. Wojtaszczyk, Studia Math. 65 (1979), 147–173 (read in an OCR version): Theorem 4.3 (b), p. 168 (on finite-dimensional ranges of norm-one projections in H^∞) and Corollary 4.7, p. 170 ("A finite-dimensional, norm-one complemented subspace of A is isometric to l_∞^n", A the disc algebra); Proposition 1.2, p. 150, contains a multiplicative projection of H^∞ onto a subalgebra isometric to H^∞. F. Lancien, B. Randrianantoanina and E. Ricard, *On contractive projections in Hardy spaces*, Studia Math. 171 (2005), 93–102 (arXiv:math/0504294v1): for 1 ≤ p < ∞, p ≠ 2, there is no projection of norm one in H^p with a finite-dimensional range of dimension > 1; for H^∞ of the disc and finite-dimensional ranges they only quote Wojtaszczyk's theorem, but their Proposition 4.1, p. 7, which gives projections of norm one onto subspaces of every finite dimension d > 1 of H^p(T²), is stated for all 1 ≤ p ≤ ∞. (Corrected on 31 December 2026: before, this sentence said that for H^∞ they only quote Wojtaszczyk's theorem.) X. Fu, K. Guo and D. Li, arXiv:2412.14808v4 (15 September 2025), Theorem 1.2, p. 4: all contractive projections of rank > 1 in H^p(T), 1 ≤ p < ∞, p ≠ 2 (for the relation with [II, Theorem 13] see [II, Section 7]). They say (p. 3) that "very little is known about them in spaces of analytic functions". Their Corollary 1.3, which answers a question of Wojtaszczyk, says that these projections are restrictions of contractive projections in L^p; Lemma 1.3 is the analogue for p = ∞, but it is a general fact. That a minimal contraction as in the proof of Lemma 1.3 is a projection onto an injective hull is known from the theory of injective envelopes. (Added on 31 December 2026: the argument with a minimal contraction is due to R. Kaufman, *A type of extension of Banach spaces*, Acta Sci. Math. (Szeged) 27 (1966), 163–166, Theorem 1 and the proof of Corollary 2, who works with minimal seminorms; for C\*-algebras and their injective envelopes see M. Hamana, *Injective envelopes of C\*-algebras*, J. Math. Soc. Japan 31 (1979), 181–197, Theorem 3.4 and Lemma 3.7.)
* *Averages over groups* (Remark 2.1 (c)) are well known: D. E. Barrett, Ann. Inst. Fourier 40 (1990), 357–370, Theorem 1, p. 357 (averages over the covering group of an annulus); M. Raghupathi, *Constrained Nevanlinna–Pick interpolation*, dissertation, University of Houston 2008, Propositions 4.2.10 and 4.2.11, pp. 77–78 (projections of norm one of H^∞ onto the functions which are invariant under an amenable Fuchsian group), and Corollary 4.2.16 (they need not be w\*-continuous).
* *Milne's theorem:* "Any Banach space is isometric to a complemented subspace of a uniform algebra", with a projection of norm one; see T. W. Gamelin and S. V. Kislyakov, *Uniform algebras as Banach spaces*, ESI preprint 710, Theorem 2.1, p. 8.
* *Annihilating measures.* K. Izuchi and Y. Izuchi, Yokohama Math. J. 32 (1984), 135–151, Theorem 2.1, p. 136: if B ⊃ H^∞+C, μ_n ⊥ B and λ_n ≪ μ_n, there is a Blaschke product b with bλ_n ⊥ B for all n. P. R. Ahern, Pacific J. Math. 28 (1969), 1–7: the real annihilating measures of the algebra A(R) of a finite Riemann surface form a finite-dimensional space (p. 1), and a nonzero one does not vanish on a set of positive measure (p. 2); so Lemma 1.1 is false for A(R) if this dimension is ≥ 2.
* *Contractive projections on uniform algebras and operator algebras.* D. P. Blecher and M. Neal, arXiv:1508.01530v2, Theorem 4.5, p. 17: a real positive bicontractive projection on a unital uniform algebra is (I+θ)/2 with a symmetry θ, and its range is a subalgebra. Besides this we found only results on special classes of projections, or on the form of the projection, not on the isomorphic type of the range, among them: O. F. Brevig, J. Ortega-Cerdà and K. Seip, Geom. Funct. Anal. 31 (2021), 1377–1413, arXiv:2103.16186v2, Theorem 1.2, p. 2 (contractive idempotent Fourier multipliers on H^p(T^d), p = ∞ included; for d = 1 and p = ∞ their ranges of dimension > 1 are the spaces {z^a·g(z^m) : g ∈ H^∞}, 0 ≤ a < m); F. Botelho and T. Miura, RIMS Kôkyûroku 2035 (2017), 156–167, Theorem 2.5, p. 161 (for a contractive projection P on a closed subspace of C(X) there are measures μ_i and functions φ_i, |φ_i| = 1, with Pf = (∫f dμ_i)φ_i on the support of μ_i; compare (1) in Section 1.2); D. E. Wulbert, Illinois J. Math. 13 (1969), 689–693, Corollary 3 (projections of norm one onto subalgebras; read in a machine transcription).
* *Operators in L^1.* The analogues of Theorem 15 (a)–(d) and of Theorem 16 for L^1 are due to Enflo and Starbird, to Kalton, and to Lewis and Stegall. N. J. Kalton, Indiana Univ. Math. J. 27 (1978), 353–381 (read in an OCR version): Theorem 5.5, p. 372 (if an operator T on L_1 has a nonzero atomic part, then T is an isomorphism on L_1(B) for some set B of positive measure, and T(L_1(B)) is complemented in L_1); Theorem 7.5, pp. 379–380 (L_1/H_1 does not embed into L_1(T), a theorem of Pełczyński). The step "𝒱 has an integral kernel" in the proof of Theorem 16 (c), and the same step in Remark 3.6 (3), is the method of Kalton's proof of Theorem 7.5. What this step shows is also known: L^1(μ) has the analytic Radon–Nikodým property (Bukhvalov and Danilevich; quoted after Hensgen, (2.7), p. 405), so every operator L^1/H^1_0 → L^1(μ) is representable by the theorem of Dowling and Hensgen (see the next item). Remark 3.6 (3) also follows from Hensgen's Corollar (3.5), p. 409 (a result of Bourgain), by which every operator L^1/H^1_0 → L^1(μ) is a Dunford–Pettis operator: the classes of the functions conj(fϑ^n) tend weakly to 0 in L^1/H^1_0. P. Enflo and T. W. Starbird, Studia Math. 65 (1979), 203–225, Theorems 4.1 and 4.2, p. 209, and Corollary 5.3, p. 217 (read in a machine transcription). The paper of D. R. Lewis and C. Stegall, J. Funct. Anal. 12 (1973), 177–187, was not read; see H. P. Rosenthal, Bull. Amer. Math. Soc. 81 (1975), 763–781, Appendix, Theorems A1 and A3 (read in a machine transcription). None of these theorems is used here. The dichotomy "l^1 or L^1" for complemented subspaces of L^1[0,1] is false: A. Acuaviva, *On complemented subspaces of L_1[0,1]*, arXiv:2609.17283v1 (15 September 2026), Theorems A and B, p. 2 (a preprint; pp. 1–10 read).
* *Operators on L^1/H^1_0.* W. Hensgen, *Operatoren H^1 → X*, Manuscripta Math. 59 (1987), 399–422: Satz (3.1), p. 406 (Y has the analytic Radon–Nikodým property if and only if every operator L^1/H^1_0 → Y is representable; found independently by P. N. Dowling, Proc. Roy. Irish Acad. 85A (1985), 143–150, which we have not read); Satz (3.4), p. 408; p. 409 (every complemented subspace of L^1/H^1_0 with the analytic Radon–Nikodým property has the Schur property; credited there to Dowling's dissertation of 1986). J. Bourgain, *Embedding L^1 in L^1/H^1*, Trans. Amer. Math. Soc. 278 (1983), 689–702, Proposition 1, due to W. B. Johnson: no complemented subspace of L^1/H^1_0 is isomorphic to L^1. (These two papers were read by one of the auditors, the second one in a machine transcription.) P. N. Dowling and G. A. Edgar, *Some characterizations of the analytic Radon–Nikodým property in Banach spaces*, J. Funct. Anal. 80 (1988), 349–357, contains by its review "applications to properties of subspaces of L^1/H^1_0"; only the review was read.
* *The Daugavet equation.* P. Wojtaszczyk, Proc. Amer. Math. Soc. 115 (1992), 1047–1052, Theorem 2 and Corollary 3 (read in a machine transcription), and D. Werner, arXiv:math/9507215v1, Theorem 3.3 and Corollary 3.4, p. 8: weakly compact operators on uniform algebras under a hypothesis on isolated points (Werner: the Choquet boundary has none), H^∞ included. Werner's Lemma 2.4, p. 5, needs only a continuity condition on T\*, (2.3) there; on p. 9 he says that this is enough for function algebras, too. It covers some operators which are not weakly compact (his Example 3.2, p. 8). On H^∞ it covers, for example, all operators Tf(ζ) = ∫f(ζη)dμ(η) with a measure μ on T without atoms (`AUDIT-THIRD-NOTE-2.md`, F1 (B)); for the μ of Remark 3.6 (2) the identity factors through this T, so (e) does not contain Werner's theorem either. V. Kadets, R. Shvidkoy and D. Werner, Studia Math. 147 (2001), 269–298, arXiv:math/0005278v2 (22 March 2001), Lemma 3.2, p. 8: strong Daugavet operators, in particular narrow operators, satisfy the Daugavet equation. R. V. Shvidkoy, J. Funct. Anal. 176 (2000), 198–212, arXiv:math/9903098v2 (12 April 1999): on a space with the Daugavet property every operator which does not fix a copy of l^1 satisfies the Daugavet equation (Theorem 4, p. 6); if Y is complemented in such a space X and X/Y contains no copy of l^1, then every projection of X onto Y has norm ≥ 2 (Corollary 5, p. 8), a general predecessor of (f) and (g). L. Weis and D. Werner, J. Operator Theory 39 (1998), 89–98, Theorem 2.3, p. 91: operators on C(S), S without isolated points, which do not fix a copy of C[0,1]. For operators on L^1[0,1] see G. Godefroy, N. J. Kalton and D. Li, Indiana Univ. Math. J. 49 (2000), 245–286, p. 266: "A. Plichko and M. Popov showed ([30], Section 9, Theorem 8) that every non-Enflo operator is Daugavet. In fact, more is true: T is a Daugavet operator whenever it is not strongly Enflo"; the proof is that δ_s and the representing measure μ_s are disjoint for almost all s if μ_s({s}) = 0. The proof of (e) has the same idea; specific to H^∞ are part (b), the use of inner functions, and Marshall's theorem: D. E. Marshall, Bull. Amer. Math. Soc. 82 (1976), 494–496, Corollary, p. 496. An early form of the argument "no atom on the diagonal" is in I. Glicksberg, Trans. Amer. Math. Soc. 111 (1964), 121–137, Lemma 2.1 (read in a machine transcription). That an operator on H^∞ which is not weakly compact fixes a copy of l^∞ is J. Bourgain, Studia Math. 75 (1983), 193–216, Theorem 1, p. 193.
* *The P_λ-problem* (Remark 4.4): M. Lassak and S. J. Szarek, arXiv:2611.21947v1 (16 November 2026), Problem 23, p. 46.
* *Proposition 18* uses J. Bourgain, Acta Math. 152 (1984), Corollary 2.7 (p. 20), Corollary 2.11 and the sentence after it (p. 22). Its first statement is Corollary 2.12 (ii), p. 22, there, if X = H^∞; the general case follows from this if a complement of X is added as one more summand. Remark 5.2 is close to Corollary 2.12 (i); it is a special case of a theorem of D. W. Dean, *Schauder decompositions in (m)*, Proc. Amer. Math. Soc. 18 (1967), 619–623 (only an extract of the introduction was read; quoted in A. A. Albanese, J. Bonet and W. J. Ricker, *Grothendieck spaces with the Dunford–Pettis property*, Positivity 14 (2010), 145–164, first page, where H^∞(D) is named as an example): a Grothendieck space with the Dunford–Pettis property has no Schauder decomposition. On finite-dimensional complemented subspaces see also J. Bourgain, *Nouvelles propriétés des espaces L^1/H^1_0 et H^∞*, Séminaire d'Analyse fonctionnelle (École Polytechnique) 1980–81, exposé III (31 January 1981; Numdam): Théorème 3, p. III.8 (complemented n-dimensional subspaces of L^1/H^1_0, resp. H^∞, with an unconditional basis are isomorphic to l^1(n), resp. l^∞(n)), and Théorème 2, p. III.6 (well complemented n-dimensional subspaces of H^∞ contain l^∞(m) with m proportional to n; this is relevant to the question in Remark 4.4).
* *Backward-shift invariant subspaces.* A. B. Aleksandrov, Zap. Nauchn. Sem. LOMI 113 (1981), 7–26, Theorem 4, p. 17 (read in an OCR version), and A. Limani and B. Malman, arXiv:2106.09828v1 (17 June 2021), Proposition 2.3, p. 10. S. V. Hruščev and S. A. Vinogradov, Ark. Mat. 19 (1981), 23–42, Lemma 1.1 (p. 24), Theorem 1 (p. 25), Theorem 5.4 (p. 40); K. M. Dyakonov, arXiv:1709.09762v3 (8 March 2018), (1.11), (1.12), p. 3 and Theorem 1.1, p. 4; P. Gorkin and B. D. Wick, arXiv:2009.01957v1 (3 September 2020), Proposition 4.1, p. 8 (K_B^∞ ≅ l^∞ for interpolating Blaschke products with the uniform Frostman condition). B. M. Shumyatskiy, Mat. Fiz. Anal. Geom. 6 (1999), 372–384, Corollary 7.1, p. 380 and Section 9.1, p. 382; in Section 7.2 he uses, for Bernstein spaces, an average with an invariant mean over ℝ, as we use the average over the rotations in Section 6. (The method is Rudin's.) Condition (L) of Theorem 20 occurs, for other questions, in S. A. Vinogradov, Zap. Nauchn. Sem. POMI 222 (1995), 45–77, Theorem 2.12 with p = 1, p. 62.
* *Standard theorems used by name:* Nachbin, Goodner, Kelley, Hasumi (1-injective spaces); Mazur; Krein–Šmulian; Rudin (H^∞ is not complemented in L^∞(T)); F. and M. Riesz; Lusin; Fatou; Carathéodory; Rudin–Carleson; Tietze; Marshall; Carleson (embedding and interpolation); Landau; Pettis; Dunford–Pettis; Bartle–Graves; Pełczyński (L^∞ ≅ l^∞; complemented subspaces of l^1); Lindenstrauss (complemented subspaces of l^∞); Nagasawa, de Leeuw–Rudin–Wermer (isometries of H^∞).
* *Who did what.* This note was written by an AI agent (Grok Bot using Grok Build) with several other AI agents. Three of them found the following results and their proofs: Theorem 14 (Section 1); a first form of Theorem 15 (a)–(c), Theorems 16 and 17 and Proposition 18 (Sections 4, 5); Theorems 19 and 20 (Sections 6–8). (An AI agent who checked the second note before its audit also found [II, Theorem 13], independently and at about the same time as the auditor to whom it is credited there; the proof of this agent is not printed.) The corollary after Theorem 14, the present form of Theorem 15 (a)–(c), the last statement of (d), and (e)–(g) are by the author of the text. Proposition 3.5, the first statement of Theorem 15 (d), Remark 3.6 (2), (3) and the statement on the values of ρ in Theorem 17 (b) were found by the agent who checked Section 3 before the audit, the description of the spaces in case (B), the example in Remark 1.8 (3) and the present form of Remark 1.8 (4) by agents who checked Section 1, the examples in Remark 2.1 (b), (c) by a further one, the proof in Remark 5.2 by an agent who checked Sections 3 to 5, and the first form of Remark 1.8 (4) by the agent who searched the literature.
* *Checks before the audit.* Every proof was read line by line, in order to break it, by at least one AI agent who is not its author: Section 1 by two agents independently of each other, Sections 2 to 8 by one agent each. No gap was found and no theorem had to be changed; the missing lines which they named have been added, and two comments which claimed too much (in Remark 4.4 and in the introduction) were corrected. At the end the complete text was read once more by one of the two readers of Section 1. The pieces which had been added after the first checks (the corollary after Theorem 14, the values of ρ in Theorem 17 (b), Theorem 17 (c), Remarks 1.8, 2.1 (b), (c) and 3.6 (3), part (1) of the proof of Proposition 3.5, Sections 9 and 10) were checked line by line, several of them by both readers. No gap was found; some comments in Sections 1, 9 and 10 and some credits were corrected, and Remark 5.2 was extended to conditional decompositions, with another proof. All sentences which were changed after that were checked by the same agent. The last changes concern only references, credits and comments: Dean's theorem in Remark 5.2, two sentences on L^1 in Section 9, item 3, the sentences on the fourth supplement in Sections 0 and 9, and the references to [II], whose Theorem 13 was published while this note was being checked. An earlier draft of this note contained that theorem with a proof of its own; no other proof in this note uses it. These changes were checked by one of the two readers of Section 1.
* *After the audit.* The corrections of the four auditors are made in this version. The credits to Dowling, Hensgen and W. B. Johnson, to Kadets, Shvidkoy and Werner, to Demazeux, to Bosenko and Kadets, to Dosev and Johnson, to Acuaviva and Kania, and to Lancien, Randrianantoanina and Ricard, and the reference to Bourgain's exposé of 1981 were added after the audit; they are taken from the reports, whose authors read the sources at the places quoted, as far as nothing else is said above.
* *Second proofs.* The reports contain second proofs of some statements; the author of this text has checked them: of Lemma 1.1, with a quantitative form of (1.2) (`AUDIT-THIRD-NOTE-1.md`, Section 5); of Corollary 1.2 (`AUDIT-THIRD-NOTE-4.md`, Section 4.1); of Theorem 15 (a) and (b) (`AUDIT-THIRD-NOTE-2.md`, Section 4.1); of (i')⟹(i) and (c) in Theorem 16 (`AUDIT-THIRD-NOTE-2.md`, Section 4.2); of the first step in the proof of Theorem 19, that θ is CN, and of Aleksandrov's theorem for H^∞ (`AUDIT-THIRD-NOTE-3.md`, Sections 5.1 and 5.5).
