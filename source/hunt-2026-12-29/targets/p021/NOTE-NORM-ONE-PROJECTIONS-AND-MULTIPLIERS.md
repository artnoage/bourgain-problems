*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build), as a continuation of `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md`. It does not settle the conjecture of P021; it proves the conjecture for more classes of complemented subspaces. Two other AI agents, who had no part in writing it, divided the text among themselves and audited it in a hostile way: Sections 1 to 3, with Theorems 7, 8 and 9 (`AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-A.md`), and Sections 4 and 5, with Theorems 10 and 11 and Proposition 12 (`AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-B.md`); each of them also checked the parts of Sections 0, 6 and 7 that belong to its sections. Both found their parts valid with minor fixes: there was no gap and no mathematical error, and no theorem had to be changed. Their corrections are carried out in this version. They concern credits and wording; one garbled sentence before (6) was corrected. The reports also contain second derivations: `AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-A.md` of the main steps in the proofs of Theorems 7(b) and 8 and of Proposition 3.1 (Section 4 there), and `AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-B.md` of Lemma 4.3, the main step for Theorems 10 and 11 (Section 4 there). Theorem 13, its proof in Section 8 and Remarks 8.1 to 8.4 were added on 30 December 2026, after these audits. The theorem was found and first proved by the auditor of Sections 0 to 3 (`AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-A.md`, Section 4.2). A third AI agent, who had audited Sections 4 to 8 of the first note, checked this proof and found it valid with minor fixes: there was no error and no gap, but in four places a reason was missing (`AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-C.md`). The proof printed in Section 8 is shorter; it and the four remarks are due to this third agent. One more AI agent, who saw only the theorem and this proof, checked every step and found the text valid (`checks/second-audit-c/reader`); only a few words were changed afterwards. The remarks had no second reader. The theorems of the first note are used as they stand there; they were audited separately. The text is not refereed, and no human has checked it. sha256 of the text of Theorem 13 and of its proof: 88aa0444d64fa059b6a9c2b7ada0836e5adff2ad0eb43350bb6bcc63af852495; sha256 of the audited version of the other sections: ec13d33a155110ec5099a2e71dc0cdc9a56cd897a212968be89ce79ddb41aa74.*

# Complemented subspaces of H^∞, part 2: projections of norm one, invariant kernels, multiplication by a function

This is a continuation of the note `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md` (*Complemented subspaces of H^∞: a local criterion, and classes for which Bourgain's dichotomy holds*), which is called **the first note**. It contains Theorems 1–6; the numbering of the theorems is continued here. All conventions and notations of Section 0 of the first note are kept. Its theorems, the facts (P) and (LR), the statement (4.2), Proposition 2.1, the spaces A^{-α} of Example 3.2, and the arguments in the proofs of Theorems 3 and 4 are used as given. Formula numbers with a dot, such as (4.2), always refer to the first note; the formulas of this note have the numbers (1)–(9) and, in Theorem 13 and Section 8, the letters (R) and (α)–(ε). Sections, lemmas and remarks of the first note are quoted with the words "of the first note".

Recall that "complemented" means: range of a bounded linear projection, not assumed w\*-continuous; A_k = span{1,z,…,z^k} ⊂ H^∞; h_w(ζ) = (ζ−w)/(1−w̄ζ) and κ_w = h_w^{-1} for w ∈ D; CN means: finite product of interpolating Blaschke products and single Blaschke factors (unimodular constants are counted as CN). Bourgain's conjecture (J. Bourgain, Studia Math. 75 (1983), p. 194) says that every infinite-dimensional complemented subspace of H^∞ is isomorphic to l^∞ or to H^∞. It is **not** settled here in general.

## 0. Results

A *uniform algebra* is a norm-closed subalgebra of a space C(K_0), K_0 compact Hausdorff, which contains the constants.

**Theorem 7.** (a) Let X be an infinite-dimensional complemented subspace of H^∞ which is isomorphic, as a Banach space, to a uniform algebra. Then X ≅ l^∞ or X ≅ H^∞.
(b) Let P be a projection in H^∞ with ‖P‖ = 1 and P1 = 1. Then PH^∞ is isometric to a uniform algebra, and PH^∞ = ℂ1 or PH^∞ ≅ H^∞.

**Theorem 8.** Let P be a w\*-continuous projection in H^∞ with ‖P‖ = 1. Then dim PH^∞ = 1 or PH^∞ ≅ H^∞.

(Theorem 13 is a sharper form: it describes these projections completely, and in the second case PH^∞ is even isometric to H^∞.)

**Theorem 9 (sharper form of Theorem 4 of the first note).** Let P be a bounded projection in H^∞ whose kernel N ≠ {0} is w\*-closed and satisfies βN ⊂ N for some finite Blaschke product β of degree n ≥ 1, and let Θ be the n×r matrix, 1 ≤ r ≤ n, which represents N as in Section 4 of the first note. If r < n, then PH^∞ ≅ H^∞. If r = n, then det Θ is constant or CN, and PH^∞ is

* {0}, if det Θ is constant;
* of dimension deg(det Θ) < ∞, if det Θ is a nonconstant finite Blaschke product;
* ≅ l^∞, if det Θ has infinitely many zeros.

That det Θ is constant or CN if r = n, i.e. that the case 2b in the proof of Theorem 4 does not occur, was found by the auditor of Sections 4 to 8 of the first note: Proposition A with its consequence in Section IV.2 of `AUDIT-COMPLEMENTED-SUBSPACES-H-INFINITY-C.md`; see the remark after the proof of Theorem 4 in the first note. New here is the last part, which tells when PH^∞ is {0}, finite-dimensional (with its dimension), or ≅ l^∞. Section 3 contains a complete proof.

For a nonconstant ψ ∈ H^∞ let U be the unbounded component of ℂ∖closure(ψ(D)); its boundary ∂U is the outer boundary of ψ(D). We say that ψ *charges the outer boundary* if the radial limit ψ(ζ) belongs to ∂U for all ζ in a subset of T of positive measure. This is the case (Lemma 4.2) if

(i) |ψ| = ‖ψ‖ on a set of positive measure, for example if ψ is inner; or
(ii) ψ' ∈ H^1, for example if ψ is a nonconstant polynomial or a nonconstant rational function in H^∞; or
(iii) ψ is a conformal map of D onto a Jordan domain.

**Theorem 10.** Let X be a complemented subspace of H^∞. Suppose that there are f ∈ H^∞, f ≠ 0, and a nonconstant ψ ∈ H^∞ which charges the outer boundary, such that fψ^n ∈ X for all n ≥ 0. Then X ≅ H^∞. In particular, a complemented subspace X ≠ {0} which is invariant under multiplication by such a ψ, for example by a nonconstant polynomial, is isomorphic to H^∞.

This contains Theorem 3 of the first note. The hypothesis on ψ cannot be dropped, not even for conformal maps ψ (Example 4.4).

**Theorem 11.** Let ψ be as in Theorem 10, and let d : H^∞ → H^∞ be a bounded linear operator, d ≠ 0, with d(ψf) = ψd(f) for all f ∈ H^∞. Then the identity of H^∞ factors through d. Consequently:
(a) if P is a bounded projection in H^∞ and d = 0 on ker P for some such d, then PH^∞ ≅ H^∞;
(b) if a bounded projection P in H^∞ commutes with multiplication by ψ, then each of the spaces PH^∞ and ker P is {0} or ≅ H^∞.

In Theorem 9 the function β is a finite Blaschke product. For kernels which are invariant under an arbitrary inner function the question is at least as hard as a general question on finite-dimensional complemented subspaces:

**Proposition 12.** Let E_1,E_2,… be an infinite sequence of finite-dimensional subspaces of H^∞, E_j ≠ {0}, which are ranges of projections P_j in H^∞ with sup_j‖P_j‖ < ∞. Then there are a Blaschke product B and a w\*-continuous projection P in H^∞ such that PH^∞ ≅ (⊕E_j)\_∞ and BH^∞ ⊂ ker P; so ker P is w\*-closed and invariant under multiplication by B.

Here (⊕E_j)\_∞ is infinite-dimensional (it contains l^∞). Hence, if Bourgain's dichotomy holds for all projections with a w\*-closed kernel which is invariant under some nonconstant inner function, then for every such sequence the space (⊕E_j)\_∞ is isomorphic to l^∞ or to H^∞.

The last theorem describes all projections in Theorem 8 with a range of dimension > 1. It was found and first proved by the auditor of Sections 0 to 3 of this note; the proof is in Section 8. For a measure ν = |g|²m, E_ν(·|θ) is the conditional expectation in (T,ν) with respect to the σ-algebra generated by θ.

**Theorem 13 (sharper form of Theorem 8).** Let θ be an inner function with θ(0) = 0 (so θ is not constant), let g ∈ H²⊖θH², ‖g‖\_2 = 1, let F be the inner factor of g, and dν = |g|²dm. Then

(α) Ph = F·E_ν(F̄h|θ), h ∈ H^∞,

is a w\*-continuous projection in H^∞ with ‖P‖ = 1 and PH^∞ = F·(H^∞∘θ), and k ↦ F·(k∘θ) is an isometry of H^∞ onto PH^∞. Conversely, every w\*-continuous projection P in H^∞ with ‖P‖ = 1 and dim PH^∞ > 1 is of this form, and P determines θ and g up to constant factors of modulus 1.

(If dim PH^∞ = 1, then Step 1 in Section 8, which does not use dim PH^∞ > 1, gives Ph = φ(h)F = (∫hF̄w dm)·F with F ∈ H^∞, ‖F‖ = 1, w ≥ 0, ∫w dm = 1 and w = 0 a.e. on {|F| < 1}; and all these operators are w\*-continuous projections of norm one.)

The remarks at the end of Section 8 treat the predual, the ranges F·(H^∞∘θ), and the extension of P to L^∞(T).

## 1. Uniform algebras; projections of norm one with P1 = 1

**Proof of Theorem 7(a).** Let X be complemented in H^∞ and isomorphic to a uniform algebra B ⊂ C(K_0). Passing to a quotient of K_0 we may assume that B separates points; the quotient is again compact Hausdorff, because it is homeomorphic to the image of K_0 in ℂ^B. If B = C(K_0) and dim X = ∞, then X is a script-L_∞-space and X ≅ l^∞ by Theorem 6. If B ≠ C(K_0), then by Proposition 2.1 of the first note the A_k factor uniformly through B, hence through X, and X ≅ H^∞ by Theorem 1. ∎

**Notation for the proof of (b) and for Section 2.** K is the maximal ideal space of L^∞(T), so L^∞(T) = C(K); m̂ is the measure on K with ∫g dm̂ = ∫g dm for g ∈ L^∞(T). H^∞ ⊂ C(K). Let P be a projection in H^∞ with ‖P‖ = 1, X = PH^∞, and

Ch(X) = {x ∈ K : δ_x|\_X is an extreme point of the unit ball of X\*}.

The set {cδ_x|\_X : |c| = 1, x ∈ K} is w\*-compact and norms X, so its w\*-closed convex hull is the unit ball of X\*. By Milman's theorem all extreme points of this ball are of the form cδ_x|\_X, and then δ_x|\_X is an extreme point too. By the Krein–Milman theorem

(1) ‖f‖ = sup{|f(x)| : x ∈ Ch(X)} (f ∈ X).

Let x ∈ Ch(X). The functional h ↦ (Ph)(x) on H^∞ has norm ≤ 1, and its restriction to X is the extreme point δ_x|\_X, which has norm 1. So there is a regular Borel measure μ_x on K, ‖μ_x‖ = 1, with (Ph)(x) = ∫h dμ_x for h ∈ H^∞. Let A ⊂ K be a Borel set and t = |μ_x|(A). If 0 < t < 1, then

δ_x|\_X = t·(t^{-1}1_Aμ_x)|\_X + (1−t)·((1−t)^{-1}1_{K∖A}μ_x)|\_X

is a convex combination of two elements of the unit ball of X\*; so both are equal to δ_x|\_X, and ∫\_A f dμ_x = |μ_x|(A)f(x) for f ∈ X. For t = 0 and t = 1 this is trivial, because ∫\_K f dμ_x = (Pf)(x) = f(x). So it holds for all Borel sets A. Hence, with u_x = dμ_x/d|μ_x|, |u_x| = 1, we have fu_x = f(x) |μ_x|-a.e. for each f ∈ X, and

(2) P(hf)(x) = f(x)∫h d|μ_x| (x ∈ Ch(X), f ∈ X, h ∈ H^∞).

Let S_x = supp|μ_x|. *Then S_x ⊂ Ch(X).* Indeed let f_0 ∈ X, f_0(x) ≠ 0. For f ∈ X we have f·f_0(x) = f(x)·f_0 and |f_0| = |f_0(x)| |μ_x|-a.e., hence everywhere on S_x by continuity. So for y ∈ S_x, δ_y|\_X = cδ_x|\_X with c = f_0(y)/f_0(x), |c| = 1, and δ_y|\_X is an extreme point.

**Proof of Theorem 7(b).** Let P1 = 1, i.e. 1 ∈ X, and let Z be the closure of Ch(X) in K. For g ∈ X and x ∈ Ch(X), (2) with f = 1, h = g gives g(x) = ∫g d|μ_x|; so again by (2) P(gf)(x) = f(x)g(x) for f,g ∈ X. By continuity P(fg) = fg on Z. By (1) the restriction map X → C(Z) is isometric. Its range 𝒜 is closed, contains the constants, and is closed under multiplication. So X is isometric to the uniform algebra 𝒜.

*If f ∈ X is real-valued on Z, then f is constant.* For s ∈ ℝ we have f+is ∈ X, and (1) gives ‖f+is‖² = ‖f‖²+s². So |f(z)|²+2s·Im f(z)+s² = |f(z)+is|² ≤ ‖f‖²+s² for all z ∈ D, s ∈ ℝ. Hence Im f = 0 in D, and f is constant.

Now let X ≠ ℂ1. Let K_0 be the quotient of Z in which the points not separated by 𝒜 are identified; 𝒜 ⊂ C(K_0). As X ≠ ℂ1, K_0 has at least two points, so there are nonconstant real functions in C(K_0). They are not in 𝒜. So 𝒜 ≠ C(K_0), and X ≅ H^∞ by the second case in the proof of (a). ∎

## 2. w\*-continuous projections of norm one: proof of Theorem 8

(Theorem 13 contains Theorem 8. Its proof in Section 8 does not use this section.)

Let P be w\*-continuous, ‖P‖ = 1; so X = PH^∞ ≠ {0}. We use the notation of Section 1 (without P1 = 1). Let Z be the closure of Ch(X) in K.

**Step 1: m̂(Z) > 0.** Suppose m̂(Z) = 0. The clopen subsets of K form a basis of the topology and correspond to the measurable subsets of T modulo null sets. By regularity and compactness (cover Z by finitely many clopen subsets of an open set of small measure) there are measurable sets C_1 ⊃ C_2 ⊃ … in T with m(C_n) ≤ 4^{-n}, such that the corresponding clopen sets Ĉ_n ⊂ K contain Z. Let v = Σ_n n1_{C_n}; v ∈ L²(T), as ‖n1_{C_n}‖\_2 ≤ n2^{-n}. Let G ∈ H² have real part v on T, and e_k = exp(−G/k), k ≥ 1. Re G is the Poisson integral of v ≥ 0; so Re G ≥ 0 in D, e_k ∈ H^∞ and ‖e_k‖ ≤ 1. On T we have |e_k| = exp(−v/k) a.e., and v ≥ 1+…+n ≥ n²/2 on C_n. So |e_k| ≤ exp(−n²/(2k)) on Ĉ_n for every n, and e_k = 0 on Z. Let f ∈ X. As S_x ⊂ Ch(X) ⊂ Z, (2) gives P(e_kf)(x) = 0 for x ∈ Ch(X), and P(e_kf) = 0 by (1). But for k → ∞, e_k → 1 a.e. on T, so e_kf → f w\* and P(e_kf) → Pf = f w\*. So f = 0 for all f ∈ X, a contradiction.

**Step 2: multipliers.** Let f,g ∈ X, h ∈ H^∞. By (2) the function P(hf)g−P(hg)f ∈ H^∞ vanishes on Ch(X), hence on Z. A function in L^∞(T) has the same distribution with respect to m as with respect to m̂; so this function vanishes on a subset of T of measure ≥ m̂(Z) > 0, and it is 0. Fix f_0 ∈ X, f_0 ≠ 0, and put q_h = P(hf_0)/f_0, a meromorphic function in D. Then

(3) P(hf) = q_hf (f ∈ X, h ∈ H^∞).

By iteration q_h^nf_0 ∈ X and ‖q_h^nf_0‖ ≤ ‖h‖^n‖f_0‖ for n ≥ 1. So |q_h(z)|^n|f_0(z)| ≤ ‖h‖^n‖f_0‖, and n → ∞ gives |q_h(z)| ≤ ‖h‖ if f_0(z) ≠ 0. Hence the singularities of q_h are removable, q_h ∈ H^∞ and ‖q_h‖ ≤ ‖h‖. Let B = {b ∈ H^∞ : bX ⊂ X}, a norm-closed subalgebra, 1 ∈ B. By (3) q_h ∈ B, and q_b = b for b ∈ B. So Q : h ↦ q_h is a projection of H^∞ onto B, Q1 = 1, ‖Q‖ = 1. *Q is w\*-continuous:* by the Krein–Šmulian theorem it suffices to consider a bounded net h_i → 0 w\*. Then P(h_if_0) → 0 w\*, so q_{h_i}(z) → 0 if f_0(z) ≠ 0; as the q_{h_i} are uniformly bounded, q_{h_i} → 0 locally uniformly in D, i.e. w\*.

**Step 3: norm attaining elements.** Let R be a w\*-continuous projection in H^∞ with ‖R‖ = 1 and range W. Then R = (R_\*)\* with a projection R_\* in L^1/H^1_0 of norm 1, and W is isometrically the dual space of W_\* = R_\*(L^1/H^1_0), because ⟨f,φ⟩ = ⟨f,R_\*φ⟩ for f ∈ W. By the Bishop–Phelps theorem the set of those f ∈ W which attain their norm on the unit ball of W_\* is norm dense in W. (The theorem is used for the unit ball of a complex Banach space; this follows from the real case, since f ↦ Re f is an isometry onto the dual of the underlying real space.) Let f ∈ W, ‖f‖ = 1, be such an element: ⟨f,φ⟩ = 1, φ ∈ W_\*, ‖φ‖ = 1. The infimum in the quotient norm of L^1/H^1_0 is attained, because H^1_0 is w\*-closed in M(T) by the theorem of F. and M. Riesz; so φ is the class of a function φ_1 ∈ L^1(T) with ‖φ_1‖\_1 = 1. From ∫fφ_1 dm = 1 we get

(4) fφ_1 = |φ_1| a.e., so |f| = 1 a.e. on {φ_1 ≠ 0}; and ⟨Rg,φ⟩ = ⟨g,R_\*φ⟩ = ∫gφ_1 dm for g ∈ H^∞.

**Step 4: the case B ≠ ℂ1.** Apply Step 3 to R = Q, W = B. The constants are closed in B and different from B; so there is a nonconstant b ∈ B, ‖b‖ = 1, with |b| = 1 on a set of positive measure. For f ∈ X, f ≠ 0, we have fb^n ∈ X for all n ≥ 0. By Theorem 3, X ≅ H^∞.

**Step 5: the case B = ℂ1.** Then q_h = ℓ(h)1 with a linear functional ℓ, and P(hf) = ℓ(h)f for f ∈ X, h ∈ H^∞. Apply Step 3 to R = P, W = X. Let f ∈ X, ‖f‖ = 1, attain its norm, and let φ, φ_1 be as in (4). For h ∈ H^∞

ℓ(h) = ⟨P(hf),φ⟩ = ∫hfφ_1 dm = ∫h|φ_1| dm.

If f' ∈ X, ‖f'‖ = 1, also attains its norm and φ'\_1 is the corresponding function, then the real function |φ_1|−|φ'\_1| annihilates H^∞; so all its Fourier coefficients vanish, and |φ_1| = |φ'\_1|. Therefore the set S_0 = {φ_1 ≠ 0} does not depend on f, m(S_0) > 0, and |f| = 1 a.e. on S_0. By density, |f| = ‖f‖ a.e. on S_0 for every f ∈ X. Let f,g ∈ X, g ≠ 0. As |f|², |g|², |f+g|² and |f+ig|² are constant a.e. on S_0, fḡ is constant a.e. on S_0. So f = (fḡ/|g|²)g = cg a.e. on S_0 with a constant c, and f = cg. Hence dim X = 1. ∎

## 3. Kernels: proof of Theorem 9

Let P, N, β, n be as in Theorem 9. By Section 4 of the first note there is an isomorphism of H^∞(ℂ^n) onto H^∞ which carries a w\*-closed subspace 𝒩 = ΘH^∞(ℂ^r), 1 ≤ r ≤ n, onto N; here Θ is an n×r matrix over H^∞ with Θ\*Θ = I a.e. on T. It is shown there that PH^∞ ≅ H^∞ if r < n (Case 1), and that PH^∞ is finite-dimensional or ≅ l^∞ if r = n and det Θ is constant or CN (Case 2a).

Let r = n. 𝒩 is complemented in H^∞(ℂ^n), so det Θ is constant or CN by Proposition 3.1 below. It remains to determine whether PH^∞ ≅ H^∞/N ≅ H^∞(ℂ^n)/ΘH^∞(ℂ^n) is finite-dimensional. Let δ_0 = det Θ. As Θ·adj Θ = δ_0I, we have δ_0H^∞(ℂ^n) ⊂ ΘH^∞(ℂ^n). If δ_0 is constant, the quotient is {0}. Let δ_0 be a nonconstant finite Blaschke product; for a zero a of δ_0 let 𝒪_a be the ring of germs of analytic functions at a. If F ∈ H^∞(ℂ^n) and the germ of F at a is in Θ𝒪_a^n for every zero a of δ_0, then Θ^{-1}F = δ_0^{-1}(adj Θ)F is analytic in D, and it is bounded, because |δ_0| is bounded below near T; so F ∈ ΘH^∞(ℂ^n). Since δ_0𝒪_a^n ⊂ Θ𝒪_a^n, interpolation by polynomials shows that the quotient is isomorphic to the direct sum of the spaces 𝒪_a^n/Θ𝒪_a^n over the zeros a of δ_0. By the Smith normal form of Θ over 𝒪_a, the dimension of such a space is the multiplicity of the zero a of δ_0 = det Θ. So the dimension of the quotient is deg δ_0. If δ_0 has infinitely many different zeros a_1,a_2,… (the zeros of δ_0 ≢ 0 have finite multiplicity), choose rows c_i ≠ 0 with c_iΘ(a_i) = 0. The functionals F ↦ c_iF(a_i) on H^∞(ℂ^n) are linearly independent and vanish on ΘH^∞(ℂ^n); so the quotient is infinite-dimensional, and PH^∞ ≅ l^∞. ∎

**Proposition 3.1 (Proposition A of the audit report C on the first note, for r = n, with its consequence).** Let Θ be an n×n matrix over H^∞ which is unitary a.e. on T. If ΘH^∞(ℂ^n) is complemented in H^∞(ℂ^n), then det Θ is constant or a CN Blaschke product.

*Proof.* H^∞(ℂ^n) carries the sup norm of the euclidean norm. Let E be a bounded projection onto ΘH^∞(ℂ^n) and ΛF = Θ\*EF. If EF = ΘG with G ∈ H^∞(ℂ^n), then ΛF = G. So Λ is a bounded linear operator in H^∞(ℂ^n), ‖Λ‖ ≤ ‖E‖ and Λ(ΘG) = G. Suppose that the inner function det Θ is neither constant nor CN.

*There are automorphisms σ_j of D such that Θ_j := Θ∘σ_j converges locally uniformly in D to a constant matrix M with det M = 0.* By (4.2) and normal families there are w_i ∈ D such that Θ∘κ_{w_i} converges locally uniformly in D to a matrix Θ_∞ over H^∞ with det Θ_∞ = 0. Let ζ_0 ∈ T be a point at which Θ_∞ has a nontangential limit M; then det M = 0. For 0 < s < 1 the discs κ_{rζ_0}({|z| ≤ s}), 0 < r < 1, are contained in a Stolz angle at ζ_0 and tend to ζ_0 as r → 1. So Θ_∞∘κ_{rζ_0} → M locally uniformly in D as r → 1. Hence we may take σ_j = κ_{w_{i(j)}}∘κ_{r_jζ_0} with suitable r_j → 1 and i(j) → ∞.

Put Λ_jF = [Λ(F∘σ_j^{-1})]∘σ_j. Then ‖Λ_j‖ ≤ ‖E‖ and Λ_j(Θ_jG) = G. Let c ∈ ℂ^n, |c| = 1, Mc = 0; so Θ_jc → 0 locally uniformly in D. Let p be a trigonometric polynomial, and let N_j(p) be the part of the Fourier series of pΘ_jc with negative frequencies. It has at most deg p terms, and their coefficients are combinations of the first deg p Taylor coefficients of Θ_jc; so ‖N_j(p)‖ → 0 (j → ∞) for each fixed p. F_{j,p} := pΘ_jc−N_j(p) is in H^∞(ℂ^n) and depends linearly on p, and ‖F_{j,p}‖ ≤ ‖p‖+‖N_j(p)‖, because |Θ_jc| = 1 a.e. on T. If p is analytic, then F_{j,p} = Θ_j(pc) and Λ_jF_{j,p} = pc. Let Rp be the w\*-limit of c\*Λ_jF_{j,p} ∈ H^∞ along a free ultrafilter. Then R is linear, ‖Rp‖ ≤ ‖E‖‖p‖, and Rp = p for analytic p. Let R̃p be the mean over t ∈ [0,2π] of ρ_{−t}Rρ_tp, where (ρ_tp)(ζ) = p(e^{it}ζ); the mean is taken pointwise in D (for a trigonometric polynomial p it is a finite sum). Then ‖R̃p‖ ≤ ‖E‖‖p‖. R̃z^l is the l-th term of the Taylor expansion of Rz^l ∈ H^∞, so R̃z^l = z^l for l ≥ 0 and R̃z^l = 0 for l < 0. So the Riesz projection is bounded on the trigonometric polynomials in the sup norm, which is false. ∎

**Remark 3.2.** For n = r = 1: if θ is inner and θH^∞ is complemented in H^∞, then θ is constant or CN. This is known (Casazza, Pengra and Sundberg; see Remark 4.4 of the first note). The converse is also known and easy.

## 4. Multiplication by ψ: proofs of Theorems 10 and 11

**The domain G_ψ.** Let ψ ∈ H^∞ be nonconstant, V = ψ(D), V̄ its closure, U the unbounded component of ℂ∖V̄, and L = ℂ∖U. L is the union of V̄ and of the bounded components of ℂ∖V̄, whose boundaries are contained in V̄; so L is compact and connected, and ℂ∖L = U is connected. V is open and connected; let G_ψ be the component of int L which contains V. Then

(5) ∂G_ψ = ∂L = ∂U ⊂ V̄.

Indeed ∂L = ∂U is clear, and ∂U ⊂ V̄ because U is a component of ℂ∖V̄. A boundary point of G_ψ is in L, but not in int L, because the components of int L are open and disjoint; so ∂G_ψ ⊂ ∂L. Conversely ∂U is contained in V̄, hence in the closure of G_ψ, and it is disjoint from int L; so ∂U ⊂ ∂G_ψ.

G_ψ is bounded and simply connected: if γ ⊂ G_ψ is a Jordan curve, then U is contained in the exterior of γ, since U is connected, unbounded and disjoint from γ; so the interior of γ is contained in L, hence in int L, hence in G_ψ. Let χ be the conformal map of G_ψ onto D with χ(ψ(0)) = 0, χ'(ψ(0)) > 0.

**Lemma 4.1.** There are functions χ_j, analytic in neighbourhoods W_j of L, with |χ_j| < 1 on L and χ_j → χ locally uniformly in G_ψ.

*Proof.* Let Φ be a conformal map of U∪{∞} onto {|ζ| > 1}∪{∞} with Φ(∞) = ∞; it exists, because the complement L of U∪{∞} in the sphere is connected and has more than one point. Let W_j = L∪{z ∈ U : |Φ(z)| < 1+1/j}. This is the interior of the Jordan curve {|Φ| = 1+1/j}. (W_j is open, because its complement {z ∈ U : |Φ(z)| ≥ 1+1/j} is closed. It is connected, because L is connected and the closure of the connected set {z ∈ U : |Φ(z)| < 1+1/j} meets L. The complement of the curve is the union of W_j and of the connected unbounded set {z ∈ U : |Φ(z)| > 1+1/j}; so W_j is its bounded component.) So the W_j are bounded simply connected domains which decrease to L. The kernel of the sequence (W_j), and of each subsequence, with respect to the point ψ(0) is the largest domain which contains ψ(0) and is contained in L, i.e. G_ψ. Let χ_j : W_j → D be conformal and onto, χ_j(ψ(0)) = 0, χ'\_j(ψ(0)) > 0. By Carathéodory's kernel theorem χ_j^{-1} → χ^{-1} locally uniformly in D. Hence χ_j → χ locally uniformly in G_ψ: if a subsequence of the bounded sequence (χ_j) converges to χ_∞ locally uniformly in G_ψ, then χ_∞(ψ(0)) = 0, so |χ_∞| < 1 in G_ψ, and χ^{-1}(χ_∞(z)) = lim χ_j^{-1}(χ_j(z)) = z. ∎

Put F = χ∘ψ : D → D. If the radial limit ψ(ζ) exists and ψ(ζ) ∈ ∂U = ∂G_ψ, then |F(rζ)| → 1 for r → 1; if ψ(ζ) ∈ G_ψ, then |F(rζ)| → |χ(ψ(ζ))| < 1. As ψ(ζ) ∈ V̄ whenever the radial limit exists, and V̄ is contained in the closure of G_ψ, there is no third case. Hence

(6) {ζ ∈ T : |F(ζ)| = 1} = {ζ ∈ T : ψ(ζ) ∈ ∂U} up to a null set.

So ψ charges the outer boundary if and only if the set (6) has positive measure.

**Lemma 4.2.** ψ charges the outer boundary in each of the following cases: (i) |ψ| = ‖ψ‖ on a set of positive measure; (ii) ψ' ∈ H^1, for example if ψ is a nonconstant polynomial or a nonconstant rational function in H^∞; (iii) ψ is a conformal map of D onto a Jordan domain.

*Proof.* (i) U contains {|z| > ‖ψ‖}; so a point of V̄ of modulus ‖ψ‖ is in the closure of U, but not in U. (iii) Here U is the exterior of the Jordan curve ∂V, ∂U = ∂V, and ψ maps T onto ∂V by Carathéodory's theorem. (ii) By Privalov's theorem ψ is continuous on the closed disc and absolutely continuous on T. We have ∂U ⊂ V̄ = ψ(closed disc), and ∂U is disjoint from ψ(D) = V ⊂ int L; so ∂U ⊂ ψ(T), and ψ maps the set A = {ζ ∈ T : ψ(ζ) ∈ ∂U} onto ∂U. By (5) ∂U is the boundary of the bounded domain G_ψ. So it has positive one-dimensional Hausdorff measure, since its projection to a line contains an interval. An absolutely continuous function maps null sets of T to sets of one-dimensional measure 0. So A is not a null set. A rational function in H^∞ has no poles on the closed disc. ∎

**Lemma 4.3.** Let ψ charge the outer boundary, and let q ∈ H^∞, q ≠ 0. There is c_0 ≠ 0 such that for all k ≥ 1, ε > 0 there are a function φ ∈ H^∞, ‖φ‖ ≤ 1, which is a polynomial in ψ, and a w\*-continuous operator b : H^∞ → A_{2k}, ‖b‖ ≤ 3, with

(7) ‖b(q·(g∘φ))−c_0g‖ ≤ ε‖g‖ for g ∈ A_k.

*Proof.* Let E be the set (6) and let ζ_0 ∈ E be a density point of E and a Lebesgue point of q with q(ζ_0) = c_0 ≠ 0. ζ_0 and c_0 do not depend on k and ε. For w = rζ_0, 0 < r < 1, let η = h_{F(w)}∘F. Then |η| ≤ 1, η(w) = 0 and |η| = 1 a.e. on E. As in the proof of Theorem 3 (Section 3 of the first note) let

b(x)(u) = Σ_{l=0}^{2k}v_lu^l∫xη̄^lP_w dm.

That proof uses only these properties of η. In detail: ∫xη^lP_w dm = x(w)η(w)^l = 0 for x ∈ H^∞, l ≥ 1; so b(x)(u) = ∫x·𝒱(u,η)P_w dm for |u| = 1, where 𝒱(u,·) is the harmonic polynomial with boundary values v ↦ V(uv̄) (here V is the de la Vallée-Poussin kernel of the first note, not the domain ψ(D)), and by Littlewood's subordination principle, applied to η∘κ_w : D → D, which fixes 0, ∫|𝒱(u,η)|P_w dm = ∫|𝒱(u,η∘κ_w)|dm ≤ ∫|V|dm ≤ 3. So ‖b‖ ≤ 3. For r → 1, ∫|q−c_0|P_w dm → 0 and ∫\_{T∖E}P_w dm → 0; on E, η^jη̄^l is η^{j−l} or the conjugate of η^{l−j}; and ∫η^iP_w dm = 0 for i ≥ 1. So ∫qη^jη̄^lP_w dm → c_0δ_{jl}, and b(q·(g∘η)) → c_0g for g ∈ A_k. The operator b is w\*-continuous, as η̄^lP_w ∈ L^1(T).

Fix r with ‖b(q·(g∘η))−c_0g‖ ≤ (ε/2)‖g‖ for g ∈ A_k. The function h_{F(w)}∘χ_j is analytic near L, and |h_{F(w)}∘χ_j| < 1 on the compact set L. As ℂ∖L is connected, Runge's theorem gives polynomials p_j with |p_j| ≤ 1 and |p_j−h_{F(w)}∘χ_j| ≤ 1/j on L. Put φ_j = p_j∘ψ. As ψ(D) ⊂ L∩G_ψ, ‖φ_j‖ ≤ 1 and φ_j → h_{F(w)}∘χ∘ψ = η pointwise in D. So q·(g∘φ_j) → q·(g∘η) w\* for g ∈ A_k. As b is w\*-continuous and its range and A_k are finite-dimensional, (7) holds for φ = φ_j if j is large. ∎

(A second proof of Lemma 4.3, which does not use Lemma 4.1, (6) or Carathéodory's kernel theorem, is in Section 4 of `AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-B.md`.)

**Proof of Theorem 10.** Apply Lemma 4.3 with q = f and put a(g) = f·(g∘φ), g ∈ A_k. This is a finite linear combination of the functions fψ^n, n ≥ 0, so a(g) ∈ X; ‖a‖ ≤ ‖f‖ and ‖ba(g)−c_0g‖ ≤ ε‖g‖. As c_0 does not depend on k and ε, the A_k factor uniformly through X, and X ≅ H^∞ by Theorem 1. The cases (i)–(iii) are Lemma 4.2. ∎

**Proof of Theorem 11.** Let f ∈ H^∞, q := d(f) ≠ 0. For g ∈ A_k let a(g) = f·(g∘φ) with φ, b from Lemma 4.3 for this q. As g∘φ is a polynomial in ψ, d(a(g)) = (g∘φ)·d(f) = q·(g∘φ); here d need not be w\*-continuous. So ‖b(d(a(g)))−c_0g‖ ≤ ε‖g‖ and ‖a‖‖b‖ ≤ 3‖f‖: the A_k factor uniformly through d, and by Theorem 1 the identity of H^∞ factors through d, id = β_1dα_1. (a) If d = 0 on ker P, then d = dP. So id = (β_1d|\_X)(Pα_1) factors through X = PH^∞, and X ≅ H^∞ by (P). (b) If P commutes with multiplication by ψ, then PH^∞ and ker P are complemented and invariant under multiplication by ψ; apply Theorem 10. ∎

**Example 4.4 (a conformal map ψ and a complemented X ≅ l^∞ with ψX ⊂ X).** Let α,λ > 0 and ϱ(t) = 1−e^{−λt/(2π)} for t ∈ ℝ. The spiral Γ = {ϱ(t)e^{it} : t ≥ 0} starts at 0 and accumulates at T. Let V = D∖Γ. Every z ∈ V has a unique representation z = |z|e^{it} with t > 0 and ϱ(t−2π) < |z| < ϱ(t), because 0 ∈ Γ and the numbers ϱ(t+2πj) increase to 1 for j → ∞. Conversely, if t > 0 and max(0,ϱ(t−2π)) < s < ϱ(t), then se^{it} ∉ Γ, because ϱ is increasing. So (s,t) ↦ se^{it} is a homeomorphism of {(s,t) : t > 0, max(0,ϱ(t−2π)) < s < ϱ(t)} onto V; hence V is a simply connected domain, and arg z := t is a continuous branch of the argument on V. We have e^{−λt/(2π)} < 1−|z| < e^λe^{−λt/(2π)}. Let μ = αλ/(2π) and z^{iμ} = exp(iμ log|z|−μ arg z), an analytic function on V. Then

e^{−αλ}(1−|z|)^α ≤ |z^{iμ}| ≤ (1−|z|)^α (z ∈ V).

Let ψ : D → V be conformal and onto. A^{−α} is the space of analytic functions g in D with ‖g‖\_α = sup_D(1−|z|)^α|g(z)| < ∞. As V is dense in D, g ↦ (g·z^{iμ})∘ψ maps A^{−α} isomorphically onto a closed subspace X of H^∞, e^{−αλ}‖g‖\_α ≤ ‖(g·z^{iμ})∘ψ‖ ≤ ‖g‖\_α, and ψX ⊂ X, since zA^{−α} ⊂ A^{−α}. By Example 3.2 of the first note, A^{−α} ≅ l^∞. So X ≅ l^∞ is injective, hence complemented in H^∞, and X is not isomorphic to H^∞. Here the closure of ψ(D) is the closed unit disc, U = {|z| > 1} and ∂U = T. In agreement with Theorem 10 no radial limit ψ(ζ) lies on T: on a curve in V on which |z| → 1 one has arg z → ∞, so it does not converge.

## 5. Kernels invariant under arbitrary inner functions: proof of Proposition 12

(a) *Reduction.* Let P_j be projections of H^∞ onto E_j, C = sup‖P_j‖ < ∞. By (LR) (with G = P_j, F = D_0 = E_j, δ = 1) there is a w\*-continuous P'\_j : H^∞ → E_j with P'\_j = id on E_j, ‖P'\_j‖ ≤ 2C. Let V_nf = Σ_{l=0}^{2n}v_l f̂(l)z^l be the de la Vallée-Poussin operator (v_l for k = n; v_{2n} = 0); ‖V_n‖ ≤ 3, and V_n = 0 on z^{2n}H^∞. For f ∈ E_j, V_nf → f w\* and P'\_jV_nf → f in norm (n → ∞). So for large n the operator S = P'\_jV_n|\_{E_j} is invertible, ‖S^{-1}‖ ≤ 2, and S^{-1}P'\_jV_n is a w\*-continuous projection onto E_j of norm ≤ 12C which vanishes on z^{2n}H^∞. We may therefore assume that P_j is w\*-continuous, P_j(z^{n_j}H^∞) = 0, n_j ≥ 1, and sup_j‖P_j‖ < ∞ (the new projections have norm ≤ 12C). Then P_jf depends only on f̂(0),…,f̂(n_j−1), and |f̂(l)| ≤ 2^l sup_{|z|≤1/2}|f(z)|; so there is M_j ≥ 1 with

(8) ‖P_jf‖ ≤ M_j sup_{|z|≤1/2}|f(z)| (f ∈ H^∞).

Put ε_j = 1/(4M_j). The numbers n_j, M_j, ε_j are now fixed for all j.

(b) *Points and functions.* For ζ ∈ T, ζ ≠ 1, and N ∈ ℕ let F(z) = (1−z)(1−ζ)^{-1}((1+ζ̄z)/2)^N. Then F(ζ) = 1, F(1) = 0. As N → ∞, sup_{D̄}|F| → 1, and F → 0 uniformly on D̄∖O for every neighbourhood O of ζ (D̄ is the closed disc). We choose inductively ζ_j ∈ T∖{1}, relatively open sets O_j ⊂ D̄, functions F_j = F of this form, and z_j ∈ D. Let the choice be made for i < j, and let Q_i = κ_{z_i}({|z| ≤ 1/2}), a compact subset of D. As F_i(1) = 0, we can choose ζ_j ≠ 1, |ζ_j−1| < 1/j, and a neighbourhood O_j of ζ_j in D̄ such that 1 is not in the closure of O_j, O_j ⊂ {|z−1| < 2/j}, O_j∩Q_i = ∅ and |F_i| ≤ 2^{-i-1}ε_j on O_j for i < j. Then choose N in the definition of F_j so large that |F_j| ≤ 2 on D̄ and |F_j| ≤ 2^{-j-1}min(1,ε_1,…,ε_{j−1}) on D̄∖O_j. Finally let z_j = r_jζ_j with r_j < 1 so close to 1 that Q_j ⊂ O_j, |F_j−1| ≤ ε_j on Q_j, and n_j(1−|z_j|) ≤ 2^{-j}. The points z_j are different from each other. We have

(9) Σ_j|F_j| ≤ 3 on D̄; |F_j∘κ_{z_j}−1| ≤ ε_j and Σ_{i≠j}|F_i∘κ_{z_j}| ≤ ε_j on {|z| ≤ 1/2}.

For the first inequality let z ∈ D̄. The point z is in O_j for at most finitely many j. If j is the largest one, then |F_i(z)| ≤ 2^{-i-1} for i < j and for i > j, and |F_j(z)| ≤ 2. If z is in no O_j, then |F_i(z)| ≤ 2^{-i-1} for all i. For the last inequality note that on Q_j ⊂ O_j we have |F_i| ≤ 2^{-i-1}ε_j for i < j by the choice of O_j, and for i > j by the choice of F_i, because O_i∩Q_j = ∅.

(c) *The projection.* Let 𝒵 = (⊕E_j)\_∞, J : 𝒵 → H^∞, J(x_j) = Σ_jF_j·(x_j∘h_{z_j}), and R : H^∞ → 𝒵, Rf = (P_j(f∘κ_{z_j}))\_j. By (9) the series converges absolutely at each point of D, its partial sums are bounded by 3‖x‖, and ‖J‖ ≤ 3; also ‖R‖ ≤ sup‖P_j‖. The j-th coordinate of RJx−x is P_j applied to

(F_j∘κ_{z_j}−1)x_j+Σ_{i≠j}(F_i∘κ_{z_j})(x_i∘h_{z_i}∘κ_{z_j});

on |z| ≤ 1/2 this function is bounded by 2ε_j‖x‖, so by (8) ‖RJ−id‖ ≤ 1/2. Hence RJ is invertible, J is an isomorphism onto its range, and P = J(RJ)^{-1}R is a projection in H^∞ with PH^∞ = J𝒵 ≅ 𝒵 and ker P = ker R.

*P is w\*-continuous.* 𝒵 is the dual of the l^1-sum of the spaces E_j\*; by the Krein–Šmulian theorem it suffices to consider bounded nets, and for bounded nets in 𝒵 w\*-convergence is convergence in each coordinate. So R is w\*-continuous, and so is J, because Σ|F_j(z)| < ∞ for z ∈ D. The series (RJ)^{-1} = Σ_{n≥0}(id−RJ)^n converges in norm; so (RJ)^{-1} is w\*-continuous too, and so is P.

Let B be the Blaschke product with zeros z_j of multiplicity n_j; it exists, because Σn_j(1−|z_j|) < ∞. For f ∈ H^∞, (Bf)∘κ_{z_j} ∈ z^{n_j}H^∞, so R(Bf) = 0. Thus BH^∞ ⊂ ker P, and B·ker P ⊂ BH^∞ ⊂ ker P. ∎

## 6. What this does and does not settle

*Settled.* Bourgain's dichotomy holds for

* complemented subspaces of H^∞ that are isomorphic to uniform algebras;
* ranges of projections of norm one which are w\*-continuous or satisfy P1 = 1 (these ranges are one-dimensional or ≅ H^∞);
* complemented subspaces X ≠ {0} which are invariant under multiplication by a nonconstant polynomial, a nonconstant rational function in H^∞, a nonconstant inner function, or any ψ which charges the outer boundary (always ≅ H^∞); in particular ranges and kernels ≠ {0} of projections which commute with such a multiplication.

For projections with a w\*-closed kernel which is invariant under a nonconstant finite Blaschke product, Theorem 9 tells which alternative holds. Theorem 13 describes all w\*-continuous projections of norm one with a range of dimension > 1; these ranges are even isometric to H^∞.

*Not settled.*

* The conjecture itself, and the missing implication after Theorem 6 (if the A_k do not factor uniformly through X, then X is a script-L_∞-space).
* Projections of norm one which are neither w\*-continuous nor satisfy P1 = 1. For these projections other ranges occur. Let x_1, x_2 ∈ K lie over the points 1 and −1 of T. Then Pf = f(x_1)((1+z)/2)² + f(x_2)((1−z)/2)² is a projection of norm one, because |1+z|²+|1−z|² ≤ 4 in D, and its range is isometric to l^∞ of dimension 2. In a similar way l^∞ itself occurs (`AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-A.md`, Section 3(e), example 5). (Added on 31 December 2026: Bourgain's dichotomy holds for these projections, too; see Theorem 14 of the third note, `NOTE-ALL-NORM-ONE-PROJECTIONS.md`.)
* Complemented X with ψX ⊂ X where ψ does not charge the outer boundary. By Example 4.4 and by Example 3.2 of the first note, X ≅ l^∞ can occur; X ≅ H^∞ occurs for every ψ (X = H^∞). A dichotomy is not proved.
* Kernels invariant under an inner function which is not a finite Blaschke product. Theorem 11(a) gives a sufficient condition for PH^∞ ≅ H^∞. By Proposition 12 the full question contains the question for all spaces (⊕E_j)\_∞, which I cannot answer.

## 7. What is due to others

* That case 2b of Theorem 4 does not occur (Proposition 3.1) is due to the auditor of Sections 4 to 8 of the first note (report C, Section IV.2); the proof given here is the auditor's, written out in a slightly different form. For n = 1 the statement was known before, see Remark 3.2. Theorem 7(a), the exclusion of l^∞ in Theorem 7(b), the three cases for r = n in Theorem 9 with the dimension, and Example 4.4 are due to other AI agents who read earlier drafts of this text.
* The argument which leads to (2) is known. For projections of norm one in C_0(K) it is Lemma 1.2 (due to R. E. Atalla) of Y. Friedman and B. Russo, *Contractive projections on C_0(K)*, Trans. Amer. Math. Soc. 273 (1982), 57–73. For closed subspaces of C(Ω) see F. Botelho and T. Miura, *Contractive projections on subspaces of continuous functions*, RIMS Kôkyûroku 2035 (2017), 156–167, Proposition 2.2.
* That the range of a completely contractive projection P with P1 = 1 is an algebra for the product P(fg) is known: for C*-algebras this is due to Choi and Effros, for operator algebras see D. P. Blecher and M. Neal, *Completely contractive projections on operator algebras*, arXiv:1508.01530v2 (11 January 2016), Theorem 2.5 (p. 6) and the introduction (p. 1). This applies to H^∞, because every projection of norm one in H^∞ is completely contractive (H^∞ is contained in a commutative C*-algebra). For subalgebras of C(Ω) there is an older result: D. E. Wulbert, *Averaging projections*, Illinois J. Math. 13 (1969), 689–693, Theorem 1 (quoted after Friedman and Russo; one of the auditors read the theorem, but only in a text extract). If L is a projection of norm one of a subalgebra A of C(Ω) onto a subspace B with a weakly separating quotient (this holds if 1 ∈ B), then L(f·Lg) = L(Lf·Lg) for f,g ∈ A. With A = H^∞ ⊂ C(K) and L = P this gives the algebra structure in Theorem 7(b).
* Projections of norm one and finite rank in the disc algebra and in H^∞ were studied by P. Wojtaszczyk, *On projections in spaces of bounded analytic functions with applications*, Studia Math. 65 (1979), 147–173 (read in a machine transcription). His Corollary 4.4, p. 169, says that L^1/H^1_0 has no projection of norm one with a finite-dimensional range of dimension > 1; this is the finite-dimensional case of Theorem 8.
* For 1 ≤ p < ∞, p ≠ 2, the projections of norm one in H^p are described by X. Fu, K. Guo and D. Li, *Extension of contractive projections*, arXiv:2412.14808v4 (15 September 2025), Theorem 1.2 (p. 4); by their Corollary 1.4 all ranges of dimension > 1 are isometric to H^p. They do not treat p = ∞. Theorem 13 is the analogue for p = ∞ and w\*-continuous projections, with the same parameters θ and g. Step 5 of its proof in Section 8 is essentially theirs: that Π preserves H² is Lemma 4.11 with the proof of Theorem 4.9 (p. 22), and the argument with the function Πz^r is their proof of Aleksandrov's theorem in Section 5.2 of version 3 (11 February 2025, pp. 34–35), which is no longer contained in version 4. Aleksandrov's theorem (Zap. Nauchn. Sem. LOMI 149 (1986), 103–106) says that the conditional expectation with respect to a σ-algebra 𝒜 preserves H² if and only if 𝒜 is trivial or generated by an inner function vanishing at 0. Wojtaszczyk's paper, Section 5 (p. 170), contains an example for the first part (g = 1 and a special Blaschke product θ), and a projection of norm one onto the same space H^∞∘θ which is not w\*-continuous. Theorem 13 was found and first proved by the auditor of Sections 0 to 3 of this note (`AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-A.md`, Section 4.2); the shorter proof printed here is due to the auditor of that proof (`AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-C.md`), who took Steps 2 and 3 and the last lines of Step 6 from it.
* If the E_j are uniformly complemented in H^∞, then (⊕E_j)\_∞ is complemented in l^∞(H^∞) by coordinatewise projection, so by the fact (W) of the first note it is isomorphic to a complemented subspace of H^∞; P. Wojtaszczyk uses this argument in the proof of his Theorem 1.7 (Studia Math. 65 (1979), pp. 152–153). The construction in Section 5 is a variant of the proof of his Proposition 1.5 (pp. 151–152). There a_n → 1 are points of T, f_n are functions in the disc algebra with f_n(a_m) = δ_{nm}, ‖f_n‖ = 1 and |f_n| < 2^{-n-1} outside disjoint discs around the a_n, and the projection is f ↦ Σ_n f_n·(f̂∘r_n), where r_n is a retraction of the maximal ideal space into the fibre over a_n. Here the fibres are replaced by neighbourhoods of points z_j of D. This makes P w\*-continuous and gives BH^∞ ⊂ ker P.
* The approximation by polynomials in Lemma 4.1 and in the proof of Lemma 4.3 is the argument of O. J. Farrell, *On approximation by polynomials to a function analytic in a simply connected region*, Bull. Amer. Math. Soc. 41 (1935), 707–711, Theorem A, as presented by L. A. Rubel and A. L. Shields, *Bounded approximation by polynomials*, Acta Math. 112 (1964), 145–162, p. 148 and Theorem 2.15; the main theorem in their Section 1 contains the approximation used here (both papers read in part, in machine transcriptions). By (5), ∂G_ψ is also the boundary of the unbounded domain U; so Farrell's Theorem A applies to G_ψ. The form used here (polynomials p_j → h_{F(w)}∘χ in G_ψ with |p_j| < 1 on the closure of G_ψ) is a special case of Theorem 1 of M. Thompson and J. L. Walsh, *Approximation with auxiliary conditions*, J. Math. Mech. 13 (1964), 1015–1019, which is proved there by the same method. For B = ψ(D) the domain G_ψ is the domain B¹ of D. Sarason, *Weak-star generators of H^∞*, Pacific J. Math. 17 (1966), 519–528, pp. 520–521, where Farrell's theorem is stated for arbitrary bounded domains B.
* Special cases of Theorems 10 and 11 follow from known results. For w\*-closed X, Theorem 10 follows from Theorem 3 of the first note and Farrell's theorem, because fF^n ∈ X for F = χ∘ψ. If ψ is a nonconstant finite Blaschke product and X is w\*-closed, X ≅ H^∞ follows from the Beurling–Lax–Halmos theorem and (W). If ψ is a nonconstant finite Blaschke product, Theorem 11(b) also follows from C. F. Schubert, *Invariant subspaces with invariant complements*, Proc. Amer. Math. Soc. 22 (1969), 85–90, Theorem 2.1, and (W).
* Standard theorems quoted by name and not looked up: Milman, Krein–Milman, Krein–Šmulian, Bishop–Phelps, F. and M. Riesz, Carathéodory (kernel theorem, boundary extension), Privalov (boundary values if ψ' ∈ H^1), Runge, Littlewood (subordination); in Section 8 also the density of GH^∞ in H² for an outer function G ∈ H², the w\*-density of H^∞+conj H^∞ in L^∞(T), and the fact that a w\*-closed \*-subalgebra of L^∞(T) which contains 1 is L^∞(𝒜) for a σ-algebra 𝒜.
* The credits to Friedman and Russo, Botelho and Miura, Wulbert, Thompson and Walsh, Sarason and Schubert, and to the proofs of Wojtaszczyk's Proposition 1.5 and Theorem 1.7, were added after the audit. They are taken from the two reports; the auditors read these sources at the places quoted, most of them in machine transcriptions (Section 6 of each report). The credits for Theorem 13 are taken from `AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-C.md`, whose author read these sources at the places quoted (Aleksandrov's paper in a poor machine transcription; of Ball's paper, which is mentioned below, only the abstract).

I did not find Theorems 8, 10 and 11, or the second half of Theorem 7(b) (PH^∞ = ℂ1 or PH^∞ ≅ H^∞), in the literature; the search was done on 30 December 2026 and does not prove that they are new. For Theorem 13 the auditor who checked its first proof found only special cases with p = ∞: Wojtaszczyk's example mentioned above, and papers of F. Lancien, B. Randrianantoanina and E. Ricard, of O. F. Brevig, J. Ortega-Cerdà and K. Seip, and of J. A. Ball, which are listed in Section 5 of `AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-C.md` (search of 31 December 2026, UTC). This does not prove that the theorem is new.

## 8. The w\*-continuous projections of norm one: proof of Theorem 13

This section was added after the audit of the other sections. The first proof of Theorem 13 is in Section 4.2 of `AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-A.md`; the proof printed here is shorter. It does not use the first note or the other sections of this note. Since Theorem 13 contains Theorem 8, this is also a second proof of Theorem 8. The notation is independent of the other sections.

**Notation.** D is the open unit disc, T its boundary, m the normalised Lebesgue measure on T, and (f_1,f_2) = ∫f_1f̄_2 dm, always with the measure m. Functions in H^p are identified with their boundary functions. H^1_0 = {f ∈ H^1 : f(0) = 0} and H^∞ = (L^1/H^1_0)\*, where ⟨h,[ψ]⟩ = ∫hψ dm and [ψ] is the class of ψ ∈ L^1(T). σ-algebras contain all null sets. For an inner function θ with θ(0) = 0 we have ∫θ^n dm = 0 for n ≥ 1; so θ carries m to m, k ↦ k∘θ is isometric on L^p(T), and for k ∈ H^p it gives the boundary function of k(θ(z)). For ν = |g|²m, 0 ≠ g ∈ H², E_ν(·|θ) is the conditional expectation in (T,ν) with respect to the σ-algebra generated by θ. We use:

(R) *If v ∈ L^1(T) is real and ∫hv dm = 0 for all h ∈ H^∞, then v = 0*, since all Fourier coefficients of v vanish.

**Proof of the first part.** Let g = FG, G outer. For n ≥ 1, ∫θ^n dν = (θ^ng,g) = 0; so θ carries ν to m. Let h ∈ H^∞. Then E_ν(F̄h|θ) = j∘θ with j ∈ L^∞(T), ‖j‖ ≤ ‖h‖, and ∫jζ^n dm = ∫F̄hθ^n dν = (θ^nhG,g) = 0 for n ≥ 1. So j ∈ H^∞, Ph = F·(j∘θ) ∈ H^∞ and ‖Ph‖ ≤ ‖h‖. If h = F·(k∘θ) with k ∈ H^∞, then Ph = h. For ψ ∈ L^1(T) we have ∫(Ph)ψ dm = ∫hψ' dm with ψ' = F̄|g|²E_ν(Fψ|g|^{-2}|θ) ∈ L^1(T); so P is w\*-continuous. ∎

**Proof of the converse.** Let P = (P_\*)\* with a projection P_\* of norm one in L^1/H^1_0, and let X = PH^∞, dim X > 1. X is w\*-closed.

*Step 1: an extremal function.* Let N be the least order of the zero at 0 of a function in X∖{0}, and let λ(x) be the N-th Taylor coefficient of x at 0. The unit ball of X is w\*-compact and λ is w\*-continuous. So there is F ∈ X, ‖F‖ = 1, with λ(F) = λ_0 := max{|λ(x)| : x ∈ X, ‖x‖ ≤ 1} > 0. Let φ(h) = λ(Ph)/λ_0, h ∈ H^∞. Then φ ∈ L^1/H^1_0, φ(Ph) = φ(h), ‖φ‖ = φ(F) = 1, and

(β) φ(x) = 0 if x ∈ X has a zero of order > N at 0.

Let S = {|F| = 1}; functions on S are extended by 0. Every χ ∈ L^1/H^1_0 is the class of a function ψ with ‖ψ‖\_1 = ‖χ‖, because H^1_0 is w\*-closed in M(T) (F. and M. Riesz). If ⟨F,χ⟩ = ‖χ‖, then ∫Fψ dm = ∫|ψ| dm, so Fψ = |ψ| a.e. Thus χ = [F̄v] with v = |ψ| ≥ 0, v = 0 off S; and by (R), tested with the functions hF, v is the only real function in L^1(S) with χ = [F̄v]. In particular φ = [F̄w], w ≥ 0, w = 0 off S, ∫w dm = 1.

*Step 2: a positive projection.* Let 0 ≤ v ∈ L^1(S). Then ⟨F,P_\*[F̄v]⟩ = ⟨F,[F̄v]⟩ = ∫v dm ≥ ‖P_\*[F̄v]‖. So equality holds, and by Step 1 P_\*[F̄v] = [F̄E_\*v] with a unique E_\*v ≥ 0 in L^1(S), ∫E_\*v dm = ∫v dm. By uniqueness E_\* is additive. So it extends to a positive linear operator in L^1(S), P_\*[F̄v] = [F̄E_\*v] for all v ∈ L^1(S), E_\*² = E_\*, and E_\*w = w because P_\*φ = φ. Let E = (E_\*)\*, a w\*-continuous positive projection in L^∞(S) with E(1) = 1; we write E(h) for E(h|\_S). By duality

(γ) F̄·Ph = E(F̄h) a.e. on S, h ∈ H^∞.

Let S' = {w > 0} ⊂ S. *If a,h ∈ L^∞(S) and E(a) = a, then E(ah) = aE(h) a.e. on S'.* Indeed, for u ∈ L^∞(S) we have E(|u−t|²) ≥ 0 a.e., simultaneously for all t in a countable dense subset of ℂ and hence for all t ∈ ℂ; with t = E(u)(ζ) this gives E(|u|²) ≥ |E(u)|² a.e. Applied to u+sv with v ∈ L^∞(S) and s in a countable dense subset of ℂ, it shows that Δ(u,v) = E(uv̄)−E(u)·conj E(v) is a positive semidefinite form a.e. As E(ā) = ā, ∫Δ(ā,ā)w dm = ∫|a|²(E_\*w−w)dm = 0. So Δ(ā,ā) = 0 a.e. on S', and there Δ(h,ā) = E(ah)−aE(h) = 0 by the Cauchy–Schwarz inequality.

*Step 3: multipliers.* Let x ∈ X, h ∈ H^∞. By (γ), E(F̄x) = F̄x and F̄P(hx) = E(F̄x·h); so P(hx) = xE(h) a.e. on S' by Step 2. Hence P(hx)F = P(hF)x on S', and therefore everywhere. With q_h = P(hF)/F we get

(δ) P(hx) = q_hx for x ∈ X, h ∈ H^∞, and q_h = E(h) a.e. on S'.

By iteration q_h^nF ∈ X and ‖q_h^nF‖ ≤ ‖h‖^n, n ≥ 1. So |q_h| ≤ ‖h‖ outside the zeros of F, and q_h ∈ H^∞. *Not all q_h are constant.* Otherwise E(h) is constant on S' for h ∈ H^∞, and then for all h ∈ L^∞(T), because H^∞+conj H^∞ is w\*-dense in L^∞(T). So F̄x = E(F̄x) is constant on S' for x ∈ X, i.e. X = ℂF, a contradiction.

*Step 4: F is inner, and E is a conditional expectation.* Let b ∈ H^∞, b(0) = 0, bX ⊂ X. For x ∈ X, h ∈ H^∞ the function P(hbx) = q_h·bx ∈ X has a zero of order > N at 0. So by (β)

(ε) ∫hbxF̄w dm = φ(hbx) = φ(P(hbx)) = 0.

By Step 3 there is such a b ≠ 0, namely b = q_h−q_h(0). For x = F, (ε) gives bw ∈ H^1_0; and bw ≠ 0. So bw ≠ 0 a.e., w > 0 a.e., and log w = log|bw|−log|b| ∈ L^1(T). Hence S' = S = T, F is inner, and w = |G|² with G ∈ H² outer. By Step 2 the range of E is a w\*-closed \*-subalgebra of L^∞(T) which contains 1; so it is L^∞(𝒜) for a σ-algebra 𝒜. For A ∈ 𝒜, ∫_A E(h)w dm = ∫E(1_Ah)w dm = ∫_A hw dm. So E = E_ν(·|𝒜) with dν = w dm.

*Step 5: 𝒜 is generated by an inner function.* Let B = H^∞∩L^∞(𝒜). By (δ), E(h) = q_h ∈ B and q_hX ⊂ X for h ∈ H^∞, and b = E(b) for b ∈ B. So B = E(H^∞), bX ⊂ X for b ∈ B, and B ≠ ℂ by Step 3. Moreover B+conj B = E(H^∞+conj H^∞) is w\*-dense in L^∞(𝒜), because E is w\*-continuous. Now let Π be the conditional expectation onto L²(𝒜) for the measure **m**, i.e. the orthogonal projection of L²(T) onto its subspace of 𝒜-measurable functions. *Then ΠH² ⊂ H².* Let h ∈ H², let p be the orthogonal projection of Πh onto the closure of B in L²(T), and f = Πh−p. This closure lies in H², so p ∈ H². If b ∈ B and b(0) = 0, then ∫(Πh)b dm = ∫hb dm = 0 and ∫pb dm = 0; so ∫fb dm = 0. Also f ⊥ B. So f ∈ L²(𝒜) annihilates B+conj B, and f = 0. Thus Πh = p ∈ H².

Consequently Πz^n ∈ B for n ≥ 0. There is a least r ≥ 1 with u := Πz^r ≠ 0; otherwise B = ΠB ⊂ ΠH² = ℂ. If n ≥ 1 and 0 ≤ i < r, then (Πz^n,z^i) = (z^n,Πz^i) = 0; so Πz^n ∈ z^rH², and uΠz^n ∈ z^{2r}H². Hence ∫z^n|u|²dm = (z^nu,Πz^r) = (uΠz^n,z^r) = 0 for n ≥ 1, and |u| is constant. So u = sθ, s > 0, with an inner function θ ∈ B, θ(0) = 0. If b ∈ B and b(0) = 0, then b = Πb ∈ z^rH², bΠz^n ∈ z^{2r}H², and ∫z^nbθ̄ dm = s^{-1}(z^nb,Πz^r) = s^{-1}(bΠz^n,z^r) = 0 for n ≥ 1; so bθ̄ ∈ B. Thus B = ℂ+θB. By iteration b = Σ_{i<n}c_iθ^i+θ^nb_n with b_n ∈ B, for every b ∈ B and n ≥ 1. The functions θ^i, i < n, are orthonormal in L²(T) and orthogonal to θ^nb_n; so the numbers c_i do not depend on n, Σ|c_i|² ≤ ‖b‖², and θ^nb_n ∈ z^nH² converges in L²(T) to an element of ∩_n z^nH² = {0}. So b = Σ_{i≥0}c_iθ^i = k∘θ with k = Σc_iζ^i ∈ H², and |k| ≤ ‖b‖ a.e. Hence B = H^∞∘θ, and 𝒜 is generated by θ, because B+conj B is w\*-dense in L^∞(𝒜).

*Step 6: the formula.* By (ε) with h = 1, b = θ^n and x = F, ∫θ^n dν = 0 for n ≥ 1; so θ carries ν to m. Let x ∈ X. By (γ), F̄x ∈ L^∞(𝒜), so F̄x = j∘θ with j ∈ L^∞(T); and (ε) gives ∫jζ^n dm = ∫θ^nF̄x dν = 0 for n ≥ 1. So j ∈ H^∞. Hence X ⊂ F·(H^∞∘θ) = BF ⊂ X. Let g = FG; then |g|² = w, ‖g‖\_2 = 1, F is the inner factor of g, and (γ) is (α). Finally let h ∈ H^∞. By (γ) and Step 2, P(θh) = θPh, and this function of X has a zero of order > N at 0. So (θhG,g) = ∫θhF̄w dm = φ(θh) = φ(θPh) = 0. As GH^∞ is dense in H², g ⊥ θH².

*Uniqueness.* Let (α) hold for θ, g and also for θ_1, g_1, with inner factors F and F_1. From X = F·(H^∞∘θ) we get {b ∈ H^∞ : bX ⊂ X} = H^∞∘θ. So H^∞∘θ = H^∞∘θ_1, and Schwarz's lemma gives |θ_1| ≤ |θ| ≤ |θ_1| in D, i.e. θ_1 = cθ, |c| = 1. The functions F_1F̄ and FF̄_1 are both in H^∞∘θ and have modulus 1 a.e.; so F_1F̄ is constant, and we may assume F_1 = F (multiply g_1 by a constant of modulus 1). If Ph = F·(j∘θ), then ∫F̄h|g|²dm = ∫j∘θ dν = j(0); and the same holds for g_1, because θ = c̄θ_1 carries |g_1|²m to m too. So ∫F̄h(|g|²−|g_1|²)dm = 0 for h ∈ H^∞; with h = Fh' and (R) we get |g| = |g_1|. So the outer factors of g and g_1 agree up to a constant factor of modulus 1. ∎

**Remark 8.1 (predual).** Every subspace of L^1/H^1_0 of dimension > 1 which is the range of a projection P_\* of norm one is isometric to L^1/H^1_0. Indeed, for P = (P_\*)\* the space PH^∞ is the dual of this range, and k ↦ F·(k∘θ) is an isometric w\*-homeomorphism of H^∞ onto PH^∞ (it is isometric and w\*-continuous; use Krein–Šmulian). This contains Wojtaszczyk's Corollary 4.4 (see Section 7).

**Remark 8.2 (the range does not determine P).** Let θ = z² and g = (1+cz)/(1+|c|²)^{1/2}, |c| ≤ 1. Then F = 1 and PH^∞ = H^∞∘z² for all c, but Pz = (c̄+cz²)/(1+|c|²).

**Remark 8.3 (which ranges occur).** Let F and θ be inner functions, θ(0) = 0. Then F·(H^∞∘θ) is the range of a projection as in Theorem 13 if and only if the Toeplitz operator T_{θ̄F} in H² is not injective. Indeed, let 0 ≠ G_1 ∈ H² and T_{θ̄F}G_1 = 0, i.e. θ̄FG_1 ∈ conj(zH²), and let G_1 = IG with I inner, G outer. Then θ̄FG = Ī·θ̄FG_1 ∈ conj(zH²), i.e. FG ⊥ θH²; so we can take g = FG/‖G‖\_2. Conversely, if F·(H^∞∘θ) is the range of such a projection, then by the proof of the uniqueness this projection belongs to θ and to a function g = FG with G outer (up to constant factors), and g ⊥ θH² means that T_{θ̄F}G = 0.

**Remark 8.4 (extension to L^∞(T)).** Let P be as in Theorem 13. Then P has exactly one extension to a w\*-continuous operator P̃ of norm one in L^∞(T), and P̃ is given by (α). Indeed Ẽh = F̄·P̃(Fh) has norm one and Ẽ(1) = 1; so Ẽ is positive. On H^∞ it is E_ν(·|θ), hence also on conj H^∞, and H^∞+conj H^∞ is w\*-dense in L^∞(T). (For 1 ≤ p < ∞, p ≠ 2, Corollary 1.3 of Fu, Guo and Li, p. 5, says that a contractive projection in H^p is the restriction of exactly one contractive projection in L^p(T).)
