*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`, Sections 0 to 3 (Theorems 7, 8 and 9, Proposition 3.1). Its findings F1 to F5 are carried out in the published version. F4 is Theorem 13 there; the proof in Section 4.2, which no second reader had checked when this report was written, was checked later, see the bracket there. sha256 of the original report: f645806934e80e06cc786d1fb44110578247080e5ec5e8d6b4b0c231e9f28954.*

# Audit A of `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`: Sections 0 to 3 (uniform algebras, projections of norm one, invariant kernels)

**Object.** The audited version of `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md`, 34553 bytes, sha256 `ec13d33a155110ec5099a2e71dc0cdc9a56cd897a212968be89ce79ddb41aa74`, checked before and after the audit. Line numbers refer to this file.

**Part.** Theorems 7, 8 and 9; Sections 1, 2 and 3 completely; the items of Sections 6 and 7 that belong to them. I did not audit Sections 4 and 5 (Theorems 10, 11, Proposition 12).

**Auditor.** An AI agent. I wrote audit report A on the first note and took no part in writing this text.

**Used as given from the first note.** Theorems 1, 3 and 6, Proposition 2.1, (4.1), (4.2), and Section 4 (the reduction to vector-valued functions, Cases 1 and 2a). I compared every quotation of these results with the published note; all are correct, and each is applied under its own hypotheses.

## 1. Verdicts

I found no mathematical error and no gap. I checked every line and derived the main steps a second time in a different way (Section 4). Only credits need a change (F1, F2). F3, F4 and F5 are optional.

| Statement | Verdict | Findings |
|---|---|---|
| Theorem 7(a) | VALID | F5 (wording) |
| Formula (1), the measures μ_x, formula (2), S_x ⊂ Ch(X) | VALID | F1 (credit) |
| Theorem 7(b) | VALID | F2 (credit), F3 (optional) |
| Theorem 8, Steps 1 to 5, formulas (3), (4) | VALID | F3, F4 (optional) |
| Theorem 9, with the dimension formula | VALID | F5 (wording) |
| Proposition 3.1 | VALID | F5 (wording) |
| Remark 3.2 | VALID | none |
| Section 6, items on uniform algebras, projections of norm one, Theorem 9 | VALID | F3 (optional) |
| Section 7, items on Sections 1 to 3 | VALID WITH MINOR FIXES | F1, F2 |
| **Part A as a whole** | **VALID WITH MINOR FIXES** | F1, F2 |

## 2. Findings

**F1. Credit for the splitting argument (line 202, first sentence; it concerns lines 56–62). Minor.** "The use of extreme points in Section 1 is a standard method" names no source. The splitting of μ_x and the identity fu_x = f(x) |μ_x|-a.e. are known for projections of norm one. Corrected text:

> * The argument which leads to (2) is known. For projections of norm one in C_0(K) it is Lemma 1.2 (due to R. E. Atalla) of Y. Friedman and B. Russo, *Contractive projections on C_0(K)*, Trans. Amer. Math. Soc. 273 (1982), 57–73. For closed subspaces of C(Ω) see F. Botelho and T. Miura, *Contractive projections on subspaces of continuous functions*, RIMS Kôkyûroku 2035 (2017), 156–167, Proposition 2.2.

**F2. Credit for the first half of Theorem 7(b) (lines 202 and 207). Minor.** That P(fg) is an associative product on the range if P1 = 1 is known for subalgebras of C(Ω) since 1969, before the operator-algebraic results quoted in line 202. So line 207 should claim only the second half of Theorem 7(b) as not found. Text to add in line 202:

> For subalgebras of C(Ω) there is an older result: D. E. Wulbert, *Averaging projections*, Illinois J. Math. 13 (1969), 689–693, Theorem 1. If L is a projection of norm one of a subalgebra A of C(Ω) onto a subspace B with a weakly separating quotient (this holds if 1 ∈ B), then L(f·Lg) = L(Lf·Lg) for f,g ∈ A. With A = H^∞ ⊂ C(K) and L = P this gives the algebra structure in Theorem 7(b).

Text for line 207:

> I did not find Theorems 8, 10 and 11, or the second half of Theorem 7(b) (PH^∞ = ℂ1 or PH^∞ ≅ H^∞), in the literature; …

I could read Wulbert's theorem only in a text extract (Section 6 below). The author should read it before citing it.

**F3. The hypotheses of Theorems 7(b) and 8 cannot both be dropped (line 195). Optional.** The text says that the remaining projections of norm one are not settled. It can say more: other ranges do occur there. Possible addition to line 195:

> For these projections other ranges occur. Let x_1, x_2 ∈ K lie over the points 1 and −1 of T. Then Pf = f(x_1)((1+z)/2)² + f(x_2)((1−z)/2)² is a projection of norm one, because |1+z|²+|1−z|² ≤ 4 in D, and its range is isometric to l^∞ of dimension 2. In a similar way l^∞ itself occurs.

The proof for l^∞ is in 3(e), example 5.

**F4. Theorem 8 can be sharpened (line 14). Optional.** The second derivation in 4.2 shows that a range of dimension > 1 is F·(H^∞∘θ) with F and θ inner and θ(0) = 0. So it is even isometric to H^∞, as for 1 ≤ p < ∞, p ≠ 2 in the paper of Fu, Guo and Li. No second reader has checked this derivation, and the text does not need it. Possible addition to line 14, only after such a check:

> In the second case PH^∞ = F·(H^∞∘θ) with inner functions F and θ, θ(0) = 0; so PH^∞ is even isometric to H^∞.

**F5. Wording. Cosmetic.**

* Line 46: add that the quotient of K_0 is again compact Hausdorff (it is homeomorphic to the image of K_0 in ℂ^B).
* Lines 20 and 100: "infinitely many zeros" and "infinitely many different zeros" mean the same here. Possible addition in line 100: "(the zeros of δ_0 ≢ 0 have finite multiplicity)".
* Line 108: write "‖N_j(p)‖ → 0 (j → ∞) for each fixed p", and say that the mean over t is taken pointwise in D (for a trigonometric polynomial p it is a finite sum).

## 3. Line-by-line check

### (a) Theorem 7(a), line 46

* *Quotient.* Identify points of K_0 that B does not separate. The quotient is homeomorphic to the image of K_0 in ℂ^B, so it is compact Hausdorff. B becomes a closed subalgebra that contains the constants and separates points.
* *B = C(K_0).* C(K_0) is a script-L_∞-space, so X is one too. X is complemented and infinite-dimensional, so Theorem 6 gives X ≅ l^∞.
* *B ≠ C(K_0).* Proposition 2.1 holds for every compact Hausdorff space and every proper closed subalgebra of this kind, also a non-separable one. Its proof uses one annihilating measure, one measure λ, a sequence in B, almost everywhere convergence after passing to convex combinations, dominated convergence, and the theorem of F. and M. Riesz on the circle. It uses neither separability of B nor metrisability of K_0.
* *Isomorphic, not isometric.* If S : X → B is an isomorphism and ba is close to c_1ι_k, then (bS)(S^{-1}a) = ba, with the constant multiplied by ‖S‖‖S^{-1}‖, which does not depend on k. After division by c_1 this is the hypothesis of Theorem 1. No isometry is used.

### (b) Lines 48–64

* *(1).* The set {cδ_x|\_X} is the continuous image of T×K, hence w\*-compact. It is invariant under unimodular factors and norms X, so its w\*-closed convex hull is the unit ball of X\*. Milman's theorem puts the extreme points into the set, and Krein–Milman gives (1).
* *μ_x.* For x ∈ K the value (Ph)(x) makes sense, because Ph ∈ H^∞ ⊂ L^∞(T) = C(K). The functional h ↦ (Ph)(x) has norm ≤ 1, and its restriction to X is an extreme point of the ball of X\* ≠ {0}, so its norm is exactly 1. Hahn–Banach (from H^∞ to C(K)) and Riesz give μ_x with ‖μ_x‖ = 1. It need not be unique, and uniqueness is not used.
* *Splitting.* For 0 < t < 1 both measures have total variation 1, so both restrictions lie in the ball of X\*. Extremality gives ∫\_A f dμ_x = |μ_x|(A)f(x). The cases t = 0, 1 are trivial. As this holds for every Borel set A, fu_x = f(x) |μ_x|-a.e.; the exceptional set may depend on f, which is harmless.
* *(2).* P(hf)(x) = ∫hf dμ_x = ∫h·fu_x d|μ_x| = f(x)∫h d|μ_x|. Correct, with hf ∈ H^∞.
* *S_x ⊂ Ch(X).* There is f_0 ∈ X with f_0(x) ≠ 0, because δ_x|\_X ≠ 0. The closed set where f·f_0(x) = f(x)·f_0 and |f_0| = |f_0(x)| has full |μ_x|-measure, so it contains the support. Then δ_y|\_X = cδ_x|\_X with |c| = 1 for y ∈ S_x. Correct.

### (c) Theorem 7(b), lines 66–70

* For g ∈ X and x ∈ Ch(X), g(x) = ∫g d|μ_x|, so P(gf) = gf on Ch(X) and, by continuity, on Z. The restriction X → C(Z) is isometric by (1), so its range 𝒜 is complete, hence closed. It contains 1, and it is closed under products because P(fg) ∈ X restricts to fg.
* *Real elements.* If f ∈ X is real on Z, then ‖f+is‖² = ‖f‖²+s² by (1); this uses 1 ∈ X. The inequality 2s·Im f(z) ≤ ‖f‖²−|f(z)|² for all real s forces Im f = 0 in D. Correct.
* *𝒜 is proper.* If X ≠ ℂ1, then K_0 has two different points, and Urysohn's lemma gives a nonconstant real function in C(K_0). It is not in 𝒜. So Proposition 2.1 applies, and X ≅ H^∞ by Theorem 1. Correct.

### (d) Theorem 8, lines 74–94

*Step 1.*

* *Clopen sets.* K is the Gelfand space of L^∞(T), so the clopen sets form a basis and correspond to the measurable sets modulo null sets, with m̂(Ĉ) = m(C). If m̂(Z) = 0, choose an open set O ⊃ Z with m̂(O) ≤ 4^{-n} and cover Z by finitely many clopen subsets of O. Finite intersections make the sequence decreasing.
* *v ∈ L².* ‖n1\_{C_n}‖\_2 ≤ n2^{-n} is summable. C_n ⊂ C_j for j ≤ n gives v ≥ n(n+1)/2 on C_n. The function G = v+iṽ is in H², and Re G ≥ 0 in D, so |e_k| ≤ 1.
* *|e_k| on the clopen sets, not only a.e.* The inequality |e_k|1\_{C_n} ≤ exp(−n²/(2k))1\_{C_n} holds in L^∞(T). The Gelfand isomorphism L^∞(T) → C(K) preserves order and modulus, so the inequality holds at every point of Ĉ_n. Since Z lies in every Ĉ_n, e_k = 0 at every point of Z.
* *Limit.* v and ṽ are finite a.e., so e_k → 1 a.e. and boundedly, and e_kf → f w\*. P is w\*-continuous, so 0 = P(e_kf) → f. The contradiction needs X ≠ {0}, which follows from ‖P‖ = 1.

*Step 2.*

* The function P(hf)g−P(hg)f vanishes on Z. A function and its Gelfand transform have the same distribution, so it vanishes on a subset of T of measure ≥ m̂(Z) > 0, hence everywhere.
* *q_h is bounded.* At a point z with f_0(z) ≠ 0 take the n-th root of |q_h(z)|^n|f_0(z)| ≤ ‖h‖^n‖f_0‖. The other points are isolated, so the singularities are removable and ‖q_h‖ ≤ ‖h‖.
* *Q maps onto B.* (3) gives q_hX ⊂ X, so q_h ∈ B; and q_b = b for b ∈ B.
* *Bounded nets are enough.* For φ in the predual, φ∘Q is a linear functional on a dual space. By Krein–Šmulian it is w\*-continuous as soon as the intersection of its kernel with each closed ball is w\*-closed. This follows from the statement for bounded nets h_i → 0. Since L^1/H^1_0 is separable, even bounded sequences are enough. On bounded sets of H^∞, w\*-convergence is locally uniform convergence in D, as the text uses.

*Step 3.*

* *Predual.* For f ∈ W, |⟨f,φ⟩| = |⟨f,R_\*φ⟩| and ‖R_\*φ‖ ≤ ‖φ‖, so W → (W_\*)\* is isometric. It is onto: for ψ ∈ (W_\*)\* the functional ψ∘R_\* is some g ∈ H^∞, and Rg restricts to ψ.
* *Complex Bishop–Phelps.* f ↦ Re f is an isometry of (W_\*)\* onto the dual of the underlying real space. If Re f attains its norm at φ, then |⟨f,φ⟩| ≥ Re⟨f,φ⟩ = ‖f‖. So the real theorem is enough.
* *The quotient norm is attained.* H^1_0 is the annihilator of the disc algebra in M(T) (F. and M. Riesz), so it is w\*-closed. Every coset φ+H^1_0 is w\*-closed, and the norm of M(T) is w\*-lower semicontinuous.
* *(4).* ∫fφ_1 dm = 1 = ∫|φ_1| dm and |f| ≤ 1 give fφ_1 = |φ_1|. The last formula uses R_\*φ = φ, which holds because φ ∈ W_\*.

*Step 4.* B∖ℂ1 is nonempty and norm open in B. So it contains a norm-attaining b, and after scaling ‖b‖ = 1 and |b| = 1 on a set of positive measure. Theorem 3 needs X complemented, f ≠ 0, ψ = b nonconstant with these two properties, and fb^n ∈ X. All of this is given.

*Step 5.*

* ℓ(h) = ⟨P(hf),φ⟩ because ⟨f,φ⟩ = 1, and ⟨P(hf),φ⟩ = ∫hfφ_1 dm = ∫h|φ_1| dm by (4). The left side does not depend on f. A real L^1-function that annihilates H^∞ has only zero Fourier coefficients. So |φ_1| does not depend on f.
* *Polarisation.* |f+g|² = |f|²+|g|²+2Re(fḡ) and |f+ig|² = |f|²+|g|²+2Im(fḡ). All four moduli are constant on S_0 by density, so fḡ is constant there. |g| = ‖g‖ ≠ 0 on S_0, so f = cg on S_0 and hence everywhere. Correct.

### (e) Compatibility with examples, and attempts to refute Theorem 8

1. *Averages over rotations, conditional expectations.* Let θ be inner, θ(0) = 0, g ∈ H²⊖θH², ‖g‖\_2 = 1, F the inner factor of g, dν = |g|²dm, and Ph = F·E_ν(F̄h|θ). This is a w\*-continuous projection of norm one onto F·(H^∞∘θ) (proof in 4.2). With θ = z^n and g = z^j, 0 ≤ j < n, one gets the projection onto the frequencies ≡ j mod n; other g give averages with unequal weights. With g = 1 one gets h ↦ E(h|θ). All ranges are isometric to H^∞, as Theorem 8 predicts.
2. *Rank one.* h ↦ h(0) and h ↦ (∫hφ_1 dm)F, with Fφ_1 = |φ_1|, ‖φ_1‖\_1 = 1 = ‖F‖. Here |F| = 1 is needed only on {φ_1 ≠ 0}.
3. *Finite rank > 1.* Take the values at r and −r and the range span{(1+z)², (1−z)²}. Numerically the norm is > 1 for each r < 1, and it tends to 1 as r → 1 (test B). In the limit the functionals leave L^1/H^1_0. So I found no w\*-continuous example, in agreement with Theorem 8 and with Wojtaszczyk's Corollary 4.4.
4. *Disjoint supports and atoms.* These give l^∞-ranges in L^∞, but not here. Nonzero functions in H^∞ do not have disjoint supports. If a conditional expectation E maps H^∞ into H^∞ and its σ-algebra has an atom, then Eh is constant on the atom, so Eh is constant for every h ∈ H^∞, and the rank is one.
5. *Without w\*-continuity and without P1 = 1, l^∞ does occur.* Let ζ_n (n ≥ 1) be different points of T, ζ_n → ζ_∞ ≠ ζ_n, and let u_n be continuous bumps, 0 ≤ u_n ≤ 1, with disjoint supports and u_n(ζ_n) = 1, where supp u_n is a neighbourhood of ζ_n. Let g ∈ C(T), 0 ≤ g ≤ 1, vanish exactly at the points ζ_n and ζ_∞, with log g ∈ L^1. Put p_n = u_n(1−g)+2^{-n}g. Then p_n is continuous, Σp_n ≤ 1, p_n(ζ_m) = δ\_{nm} and log p_n ∈ L^1. Let F_n be outer with |F_n| = p_n on T, let x_n ∈ K lie over ζ_n, and put Pf = Σ_n f(x_n)·conj(F_n(x_n))·F_n. In D we have Σ|F_n| ≤ 1 (Poisson integral of Σp_n), so ‖P‖ ≤ 1. On T near ζ_n the sum over m ≠ n is at most ‖f‖(1−2^{-n})g, so it vanishes at x_n, while |F_n(x_n)| = 1. Hence P² = P, ‖P‖ = 1, and the range {Σc_nF_n} is isometric to l^∞.
6. *Theorems 7(b) and 8 are independent.* Wojtaszczyk's projection f ↦ f∘r (Studia Math. 65, Proposition 1.2, p. 150, and p. 170), with an analytic retraction r of the maximal ideal space of H^∞ into a fibre, has norm one and P1 = 1 and is not w\*-continuous. The projection onto the frequencies ≡ 1 mod 2 is w\*-continuous and has P1 = 0.

### (f) Theorem 9 and Proposition 3.1, lines 96–110

*Theorem 9.*

* PH^∞ ≅ H^∞/N ≅ H^∞(ℂ^n)/ΘH^∞(ℂ^n), because the isomorphism of Section 4 of the first note carries 𝒩 onto N. For r = n, 𝒩 is complemented, so Proposition 3.1 applies.
* *Dimension.* Let δ_0 = det Θ be a finite Blaschke product and map H^∞(ℂ^n) to the direct sum of the spaces 𝒪_a^n/Θ𝒪_a^n. The kernel is ΘH^∞(ℂ^n): Θ^{-1}F is analytic at each zero of δ_0, and it is bounded because |δ_0| is bounded below near T. The map is onto, because δ_0𝒪_a^n ⊂ Θ𝒪_a^n and polynomials interpolate finitely many Taylor coefficients at finitely many points. 𝒪_a is a discrete valuation ring, so Θ = U·diag((z−a)^{m_i})·V with U, V invertible over 𝒪_a. The local dimension is Σm_i, the order of det Θ at a. This also covers multiple zeros. Test C confirms it exactly in 76 cases.
* *Infinitely many zeros.* The rows c_i ≠ 0 with c_iΘ(a_i) = 0 exist, and the functionals F ↦ c_iF(a_i) are independent, because the a_i are different and polynomials interpolate. So the quotient is infinite-dimensional, and Case 2a leaves only l^∞.
* The three cases are exhaustive, because det Θ is constant or CN, hence a constant or a Blaschke product.

*Proposition 3.1* (it had no audit of its own; I treated it as new).

* *Λ.* If EF = ΘG, then ΛF = Θ\*ΘG = G ∈ H^∞(ℂ^n) and ‖G‖ = ‖EF‖. So ‖Λ‖ ≤ ‖E‖ and Λ(ΘG) = G.
* *Choice of σ_j.* (4.2) and Montel give Θ∘κ\_{w_i} → Θ_∞ with det Θ_∞ = 0. Θ_∞ has nontangential limits a.e. (Fatou), so det M = 0. For z = κ\_{rζ_0}(x), |x| ≤ s, one finds |ζ_0−z| ≤ (1−r)(1+s)/(1−s) and |ζ_0−z|/(1−|z|²) ≤ ((1+s)/(1−s))²/(1+r). So these discs stay in one Stolz angle and tend to ζ_0. *Diagonal argument:* for each j first choose r_j so that Θ_∞∘κ\_{r_jζ_0} is within 1/j of M on |x| ≤ 1−1/j; then choose i(j) so that Θ∘κ\_{w_{i(j)}} is within 1/j of Θ_∞ on the compact set κ\_{r_jζ_0}({|x| ≤ 1−1/j}). The order of the choices is correct.
* *Λ_j.* Composition with σ_j is an isometry, so ‖Λ_j‖ ≤ ‖E‖ and Λ_j(Θ_jG) = G.
* *N_j(p).* A negative frequency of pΘ_jc uses only the first deg p Taylor coefficients of Θ_jc, and these tend to 0. So ‖N_j(p)‖ → 0 for fixed p. The convergence is not uniform in p, and the proof does not use uniformity: p is fixed while j → ∞. p ↦ F\_{j,p} is linear, and ‖F\_{j,p}‖ ≤ ‖p‖+‖N_j(p)‖ because |Θ_jc| = 1 a.e.
* *Ultrafilter limit.* For each p the functions c\*Λ_jF\_{j,p} are bounded, so the limit exists. It is linear in p, has norm ≤ ‖E‖‖p‖, and is p for analytic p, because c\*(pc) = p. E is not assumed w\*-continuous, and the proof does not use this.
* *Averaging.* For p of degree ≤ d, ρ_{−t}Rρ_tp is a finite sum in e^{it}. The mean picks the l-th Taylor term of Rz^l, which is z^l for l ≥ 0 and 0 for l < 0. So the Riesz projection would be bounded in the sup norm on trigonometric polynomials. This is false. Correct.

*Remark 3.2.* Correct. The converse is easy: an interpolating Blaschke product has a bounded linear interpolation operator, and for products one composes projections.

### (g) Credits

*The four credits in Section 7 are correct.* Wojtaszczyk's Corollary 4.4 (p. 169) says what the text reports. Blecher–Neal, arXiv:1508.01530v2, Theorem 2.5 (p. 6, continued on p. 7) and the introduction (p. 1, on Choi–Effros) are quoted correctly, and the reason given for H^∞ is right: every contraction into a subspace of a commutative C\*-algebra is completely contractive. Fu–Guo–Li, arXiv:2412.14808v4, Theorem 1.2 (p. 4) and Corollary 1.4 (p. 5) concern 1 ≤ p < ∞, p ≠ 2, as stated.

*Are Theorems 7(b) and 8 known?*

* Theorem 7(b), first half: known in substance (F2).
* Theorem 7(b), second half (ℂ1 or ≅ H^∞): I did not find it.
* Theorem 8 for finite-dimensional ranges: Wojtaszczyk, as the text says.
* Theorem 8 in general: I did not find it. If P1 = 1 as well and PH^∞ ≠ ℂ1, then PH^∞ = H^∞∘θ with θ inner, θ(0) = 0. This can be obtained from a theorem of A. B. Aleksandrov on conditional expectations (J. Soviet Math. 42 (1988), 1610–1613) by the argument of Lemmas 4.10 and 4.11 of Fu–Guo–Li.
* Bicontractive projections: Blecher–Neal, Theorem 4.5 (p. 17), show that a real positive bicontractive projection on a uniform algebra, for example one with P1 = 1, is a conditional expectation onto a subalgebra. This says nothing about the isomorphism type of the range in H^∞.
* The theorems on JB\*-triples and ternary rings of operators apply to L^∞(T), not to H^∞. Through an idempotent extension of P to L^∞(T) (see 4.4) they can give the algebraic part of Section 1, but not the isomorphism with H^∞.

### (h) Section 6, the items on Sections 1 to 3

* The items on uniform algebras and on projections of norm one (lines 186, 187, 195) repeat Theorems 7 and 8 and claim no more. See F3 for a possible addition.
* Line 190, finite Blaschke products: Theorem 9 excludes N = {0}. Then P is the identity and PH^∞ = H^∞, so the sentence is true in this case too.
* Line 194, the missing implication after Theorem 6, is quoted correctly from the first note.

## 4. Second derivations

Notation: [φ] is the class of φ ∈ L^1 in L^1/H^1_0, and P = (P_\*)\*.

### 4.1 Steps 1, 2 and 5 of Theorem 8 without maximal ideals and extreme points

By Step 3 there are f ∈ X, ‖f‖ = 1, and φ ∈ Ran P_\* with ‖φ‖ = 1 = ⟨f,φ⟩. Let S = {|f| = 1}; m(S) > 0 by (4). Functions on S are extended by 0.

(i) *If w ∈ L^1(S) is real and [f̄w] = 0, then w = 0.* For h ∈ H^∞, 0 = ⟨hf,[f̄w]⟩ = ∫hw dm, so all Fourier coefficients of w vanish.

(ii) *A positive projection on L^1(S).* Let 0 ≤ w ∈ L^1(S) and ψ = P_\*[f̄w]. Then ⟨f,ψ⟩ = ⟨Pf,[f̄w]⟩ = ∫w dm ≥ ‖ψ‖. Let ψ_1 be a representative of ψ of minimal norm. As in (4), fψ_1 = |ψ_1|. So ψ_1 = f̄w' with w' = |ψ_1| ≥ 0 carried by S and ∫w' = ∫w, and w' is unique by (i). Put E_\*w = w'. By uniqueness E_\* is additive, so it extends to a linear, positive operator on L^1(S), with E_\*² = E_\* and P_\*[f̄w] = [f̄E_\*w]. Let E = (E_\*)\*. Then E is a positive unital w\*-continuous projection in L^∞(S), and

(A1) (Pg)f̄ = E(gf̄) a.e. on S, for g ∈ H^∞.

(iii) *The multiplicative property.* Let w_0 = E_\*1_S and S' = {w_0 > 0}. Then m(S') > 0, since ∫w_0 = m(S). Every E_\*w is carried by S', so E(a) = 0 if a = 0 on S'. The form D(u,v) = E(uv̄)−E(u)·conj E(v) is positive semidefinite a.e. (Kadison–Schwarz). If E(a) = a, then ∫D(a,a)w_0 dm = 0, because E_\*w_0 = w_0. So D(a,a) = 0 on S', and also D(ā,ā) = 0 there. By Cauchy–Schwarz

(A2) E(ah) = aE(h) a.e. on S', for h ∈ L^∞(S), if E(a) = a.

(iv) *Step 2.* For g ∈ X, (A1) gives E(gf̄) = gf̄. For h ∈ H^∞, (A1) and (A2) give P(hg)f̄ = gf̄E(h|\_S) on S', that is, P(hg) = g·E(h|\_S) on S'. So P(hg)k = P(hk)g on S' for g,k ∈ X, and hence everywhere. This is the first statement of Step 2. The rest of Step 2, i.e. (3) and Q, follows as in the text. The set S' replaces Z, and Step 1 is not needed.

(v) *Step 5.* If q_h = ℓ(h)1 for all h ∈ H^∞, then E(h|\_S) = ℓ(h) on S' by (iv). The same holds for conjugates, and H^∞+conj H^∞ is w\*-dense in L^∞(T). So E(a|\_S) is constant on S' for every a ∈ L^∞(T). In particular gf̄ is constant on S' for g ∈ X. So g = cf on S', hence everywhere, and dim X = 1. ∎

### 4.2 Step 4 of Theorem 8 without Theorems 1 and 3

This gives more than the text needs. It is my own derivation, and no second reader has checked it. *[Added on 30 December 2026: Sections 4.1 and 4.2 have now been checked by another AI agent and found valid with minor fixes: no error and no gap (`AUDIT-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS-C.md`). In some places a reason is missing. The corrected texts are F1 to F5 in Section 2 of that report: F1 for the direct part, F2 for step 5, F3 for step 8, F4 for step 9, and F5 for 4.1 (iii). The theorem is Theorem 13 of the note, where a shorter proof is printed (Section 8).]*

> **Statement.** The w\*-continuous projections of norm one and of rank > 1 in H^∞ are exactly the operators Ph = F·E_ν(F̄h|θ), where θ is a nonconstant inner function with θ(0) = 0, g ∈ H²⊖θH², ‖g‖\_2 = 1, F is the inner factor of g and dν = |g|²dm. The range is F·(H^∞∘θ), and k ↦ F·(k∘θ) is an isometry of H^∞ onto it.

*These operators are projections of norm one.* Let g = FG. For n ≥ 1, ∫θ^n dν = (θ^ng,g) = 0; so θ carries ν to m. Let h ∈ H^∞ and E_ν(F̄h|θ) = j∘θ. For n ≥ 1 the Fourier coefficient of j at −n is ∫F̄hθ^n|g|²dm = (θ^nhG,g) = 0. So j ∈ H^∞ and Ph = F·(j∘θ) ∈ H^∞. Clearly |Ph| ≤ ‖h‖, P is the identity on F·(H^∞∘θ), and P is w\*-continuous.

*Conversely* let P be w\*-continuous, ‖P‖ = 1, rank P > 1. Let B and Q be as in Step 2. By (v) in 4.1, B ≠ ℂ1. Apply 4.1 to Q and f = 1: the constant 1 attains its norm at Q_\*[1], and S = T. This gives a positive projection E in L^∞(T) with E = Q on H^∞. Let u = E_\*1 ≥ 0, ∫u = 1, and B_0 = {b ∈ B : b(0) = 0} ≠ {0}. By (3), Q(hb) = bQ(h) for b ∈ B.

1. *E is a conditional expectation.* For 0 ≠ b ∈ B_0 and h ∈ H^∞, ∫hbu dm = ∫E(hb) dm = (bQh)(0) = 0. So bu ∈ H^1_0∖{0}, and u > 0 a.e. Hence (A2) holds a.e. on T. So Ran E = L^∞(𝒜) for a σ-algebra 𝒜, and E is the conditional expectation of (T,ν_0), ν_0 = um, onto L^∞(𝒜). Also ∫b dν_0 = b(0) for b ∈ B.
2. *A function q.* For z ∈ D and b ∈ B, b(z) = ∫bE_\*P_z dm, and 0 ≤ E_\*P_z ≤ C_zu with C_z = (1+|z|)/(1−|z|). So |b(z)| ≤ C_z‖b‖ in the norm of L²(ν_0). Let N be the least order of the zero at 0 of a function b ≠ 0 in B_0. The N-th Taylor coefficient is continuous on B in the norm of L²(ν_0). It is not 0 on B_0, but it is 0 on the products of two functions of B_0. So there is q in the L²(ν_0)-closure of B_0 with ‖q‖ = 1 and q ⊥ B_0B_0.
3. *|q| = 1 a.e.* We have ∫b|q|²dν_0 = b(0) = ∫b dν_0 for b ∈ B. Since |q|² is 𝒜-measurable, ∫h(|q|²−1)u dm = 0 for all h ∈ H^∞. The function (|q|²−1)u is real, so it is 0.
4. *q is an inner function in B.* If b_n ∈ B_0 tends to q in L²(ν_0), then b_n(z) → ∫qE_\*P_z dm = ∫qP_z dm for z ∈ D. So the harmonic extension of q is analytic. Thus θ := q is inner, θ(0) = 0, and Qθ = E(θ) = θ, so θ ∈ B. (At this point Theorem 3 with ψ = θ already gives X ≅ H^∞.) In the same way every bounded function in the L²(ν_0)-closure of B is in B.
5. *B = H^∞∘θ.* B+conj B is the image of H^∞+conj H^∞ under E, so it is w\*-dense in L^∞(𝒜), and L²(𝒜,ν_0) is the orthogonal sum of the closures of B and of conj B_0. For b ∈ B_0, bθ̄ is orthogonal to conj B_0, so bθ̄ ∈ B. So B_0 = θB. Iteration gives b = k∘θ with k(ζ) = ∫bP_ζ(θ)dν_0 and |k| ≤ ‖b‖. So B = H^∞∘θ, 𝒜 is generated by θ, and θ carries ν_0 to m.
6. *Comparison with P.* Let f, S, S' and E_P belong to P as in 4.1. By (iv), E_P(h|\_S) = Q(h) = E(h) on S' for h ∈ H^∞. By density E_P(a|\_S) = E(a) on S' for all a ∈ L^∞(T). With a = 1\_{T∖S'} we get E(a) = 0 on S', so S' ∈ 𝒜. For x ∈ X, xf̄ is 𝒜-measurable on S'.
7. *X has multiplicity one.* Let X_2 be the closure of X in L²(ν_0). Since θu ∈ H^1∖{0}, log u ∈ L^1 and u = |k_u|² with k_u outer in H². So X_2k_u ⊂ H², and the intersection of the spaces θ^nX_2 is {0}. Hence 𝒲 = X_2⊖θX_2 ≠ {0}, and X_2 is the orthogonal sum of the spaces θ^n𝒲. For e_1,e_2 ∈ 𝒲 all moments ∫e_1ē_2θ^n dν_0, n ≠ 0, vanish, so E(e_1ē_2) is the constant (e_1,e_2). On S' the function e_1ē_2 = (e_1f̄)·conj(e_2f̄) is 𝒜-measurable, so it is equal to this constant there. Two orthonormal elements would have modulus 1 and product e_1ē_2 = 0 on S'. So 𝒲 = ℂe, X_2 = e·(H²∘θ) and E(|e|²) = 1.
8. *X = F·(H^∞∘θ).* Let M∘θ be the least 𝒜-measurable majorant of |e|; M ≥ 1. If 0 ≠ e·(k∘θ) ∈ X, then M|k| is bounded, so log M ∈ L^1. Let κ be outer with |κ| = 1/M, and F = e·(κ∘θ), |F| ≤ 1. *Every bounded x = e·(k∘θ) ∈ X_2 is in X.* Take x_n = e·(k_n∘θ) ∈ X with k_n → k in H², c = ‖x‖+1, and h_n outer with |h_n| = min(1, c/(M|k_n|)), h_n(0) > 0. Then log(1/|h_n|) ≤ log M+|k_n−k|, and a subsequence tends to 0 a.e. So h_n(0) → 1 and h_n → 1 in H² along this subsequence. The functions x_n·(h_n∘θ) ∈ X are bounded by c and tend to x in L^1(ν_0), and X is w\*-closed. So x ∈ X. Hence X = {e·(k∘θ) : k ∈ H², M|k| bounded} = F·(H^∞∘θ), and ‖F·(k∘θ)‖ = ‖M|κk|‖ = ‖k‖.
9. *F is inner, and the formula for P.* The functional F·(k∘θ) ↦ k(0) on X is w\*-continuous, has norm 1, and is 1 at F. So F attains its norm, and 4.1 applies with f = F. The minimal representative is F̄w with w = E_\*w ≥ 0 (the operator E_\* of 4.1 for f = F), and ∫(k∘θ)w dm = k(0). So θ carries wm to m. Since w is carried by S' ∈ 𝒜, S' = T up to a null set, and |F| = 1 a.e. By 6, E_P = E. For h ∈ H^∞, P(θh) = θPh by (A1), so ∫θhF̄w dm = 0. Thus θF̄w ∈ H^1_0∖{0}, w = |G|² with G outer, and g := FG satisfies θḡ ∈ zH², i.e. g ∈ H²⊖θH². Finally E is also the conditional expectation for the measure wm = |g|²m, and (A1) is the formula Ph = F·E_ν(F̄h|θ). ∎

This is the analogue for p = ∞ of Theorem 1.2 of Fu–Guo–Li.

### 4.3 Proposition 3.1 without an ultrafilter

Let Θ_j, Λ_j, c and N_j be as in the text. Let q_N = Σ z^k/k over 1 ≤ |k| ≤ N, so q_N = 2i·Σ_{k≤N} sin(kt)/k at e^{it}. It is known that ‖q_N‖ ≤ C_0 with an absolute constant C_0. For real t put

F_t = Θ_jc·ρ_tq_N − N_j(ρ_tq_N) ∈ H^∞(ℂ^n), ‖F_t‖ ≤ C_0+ε_j,

where ε_j → 0 as j → ∞ for fixed N, uniformly in t. The mean over t of ρ_{−t}(c\*Λ_jF_t) is Σ_{k=1}^N z^k/k. Indeed, for k > 0 the term z^k of q_N gives c\*Λ_j(Θ_jcz^k) = z^k. For k < 0 the mean picks the Fourier coefficient with index k of a function in H^∞, which is 0. At z = 1 this gives

Σ_{k=1}^N 1/k ≤ ‖E‖(C_0+ε_j).

Let j → ∞ and then N → ∞: contradiction. ∎

So one test polynomial for each N is enough. The argument also shows where det M = 0 enters: only through Θ_jc → 0, i.e. ε_j → 0.

### 4.4 The first half of Theorem 7(b) without extreme points and measures

Let 𝒮 be the set of all operators V in L^∞(T) with ‖V‖ ≤ 1 and V = P on H^∞. It is not empty, because L^∞(T) is injective with constant 1. It is compact in the point-w\* topology. It is a semigroup, because V_1V_2h = V_1Ph = Ph for h ∈ H^∞, and V_1 ↦ V_1V_2 is continuous. By Ellis' lemma 𝒮 contains an idempotent E. Since E1 = P1 = 1 and ‖E‖ = 1, E is positive.

Let D(u,v) = E(uv̄)−E(u)·conj E(v) ≥ 0 as in 4.1. If E(x) = x, then E(D(x,x)) = 0, and Cauchy–Schwarz gives E(xv) = E(x·E(v)) for all v. So x∘y := E(xy) is an associative and commutative product on the range of E, and ‖E(|x|²)‖ = ‖x‖². With complex conjugation as involution the range of E is a commutative unital C\*-algebra. (This is the commutative case of the theorem of Choi and Effros.)

For x,y ∈ X we have xy ∈ H^∞, so x∘y = P(xy) ∈ X. So X is a closed unital subalgebra of a commutative C\*-algebra, i.e. a uniform algebra. Its self-adjoint elements are real functions in H^∞, hence constants, so X is proper unless X = ℂ1. ∎

## 5. Tests

The scripts and logs are in `checks/second-audit-a`. The report does not depend on them. Tests A and C are exact. The others are numerical illustrations, not proofs.

* **A (exact).** Projections onto z^j(H^∞∘z^n), n = 2,…,6, with random weights, 400 cases: P² = P, P maps H^∞ into H^∞, the weights are ≥ 0 with sum 1, and formula (3) holds. If the degree of the weight is one too large, P leaves H^∞, as it should.
* **B (30 digits).** The projections of rank two in 3(e), example 3. Lower bounds for ‖P‖−1: 0.6 (r = 0.5), 0.105 (r = 0.9), 0.01005 (r = 0.99), 0.0010005 (r = 0.999).
* **C (exact, over ℚ(i)).** The dimension formula of Theorem 9 for 76 products of Blaschke–Potapov factors, n = 1, 2, 3, degree 1 to 6, with multiple zeros: the dimension is deg(det Θ), and each local dimension is the multiplicity of the zero.
* **D (60 digits).** N_j(p) for a non-diagonal 2×2 matrix Θ with a singular inner function. For fixed p, N_j(p) → 0 very fast; for fixed j it does not stay small as deg p grows. So the order of the limits matters, and the proof has it right.
* **E (double precision).** The operators in the statement of 4.2 for 36 random finite Blaschke products θ of degree 2, 3, 4: errors below 1e-13. If g is not orthogonal to θH², negative frequencies appear, as they should.

## 6. Sources, and what I did not check

*Opened.* The first note and its three audit reports (report B in part). Blecher–Neal arXiv:1508.01530v2 and Fu–Guo–Li arXiv:2412.14808v4, at the places cited. Wojtaszczyk, Studia Math. 65 (1979): scan of pp. 164–173 and a machine transcription of the whole paper. Botelho–Miura, RIMS Kôkyûroku 2035 (2017), at the places cited.

*Read only in a machine transcription.* Friedman–Russo, Trans. Amer. Math. Soc. 273 (1982).

*Not opened in the original.* Wulbert 1969: I read Theorem 1 and the definitions in a text extract of a search service, and Friedman–Russo quote the theorem after their Proposition 2.6. Aleksandrov 1988: as quoted by Fu–Guo–Li, p. 20. Choi–Effros: as quoted by Blecher–Neal, p. 1. Some publishers' sites refused access; I did not try to get around that.

*Not checked.* The proofs in the first note, beyond the places used here. Sections 4 and 5 of the new text. The standard theorems named in line 205. My literature search was limited, so "not found" does not mean "new".
