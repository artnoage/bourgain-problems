*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-ALL-NORM-ONE-PROJECTIONS.md`, Sections 3 to 5 and 9 (Theorems 15, 16 and 17, Proposition 18). Its findings F1 to F9 are carried out in the published version. The second proofs in Section 4 are not printed there; the note refers to them. sha256 of the original report: 256b381c638e633b5eb133458e43f099118cbcc5ca6752af5c15f868184bae3d.*

# Audit 2 of [III] = `NOTE-ALL-NORM-ONE-PROJECTIONS.md`: Sections 3, 4, 5, 9, and Section 10 for these parts

Written by an AI agent who had no part in the text.

**Object.** The audited version of `NOTE-ALL-NORM-ONE-PROJECTIONS.md` (123918 bytes, sha256 `9cbe75b3d6757549514f6a047a09131c516a7023506a0cd9f792b7895dcb2087`). Read: the introduction and Section 0; Sections 3, 4, 5, 9; Section 10 for these parts; from [I], [II] and the supplements the statements which my part quotes. Line numbers (l.) refer to this version.

**Method.** At least four complete readings, every step derived again by hand; attempts to break each statement with examples; second derivations (Section 4); cheap numerics (Section 5; they prove nothing); comparison of the citations of my part with the open sources (Section 6). I have seen no report of another reader.

## 1. Result

All statements of my part are correct, and the proofs are complete. I found no mathematical error, no gap, no constant that is used before it is chosen, and no wrong dependence. No proof has to be repaired. What has to be changed are comments on the literature: one sentence of the introduction is false (F1), and a part of Theorem 16 is known since 1985–87 (F2, F3). The other findings are credits and wording.

**My part as a whole: VALID WITH MINOR FIXES.**

| Statement | Lines | Verdict |
|---|---|---|
| Introduction: Theorems 15, 16, 17, Proposition 18 | 9–11 | VALID |
| Introduction: "On Theorem 15" | 17 | VALID WITH MINOR FIXES (F1) |
| Introduction: "On Theorem 16" | 18 | VALID WITH MINOR FIXES (F2, F3) |
| Section 0: statements of Theorems 15–17, Proposition 18, comments | 42–73 | VALID |
| Lemma 3.1, (3.1), (3.2) | 277–287 | VALID (wording: F6) |
| Lemma 3.2 | 289–291 | VALID (wording: F7) |
| Proposition 3.3 | 293–347 | VALID |
| Lemma 3.4 | 349–353 | VALID |
| Proposition 3.5 | 355–371 | VALID |
| Theorem 15 (a), (b), (c), (d) | 373–385 | VALID |
| Theorem 15 (e), (f), (g) | 387–399 | VALID |
| Remark 3.6 (1), (2), (3) | 401–406 | VALID (credit: F5) |
| (T1), (T2), Lemma 4.1 | 410–416 | VALID |
| Proposition 4.2 | 418–428 | VALID |
| Theorem 16 (a), (b) | 430–440 | VALID |
| Theorem 16 (c) | 442–446 | VALID |
| Theorem 17 (a), (b), (c) | 448–458 | VALID |
| Remarks 4.3, 4.4 | 460–468 | VALID |
| Lemma 5.1 | 474–482 | VALID |
| Proposition 18 (a), (b) | 484–490 | VALID |
| Remark 5.2 | 492 | VALID |
| Section 9 | 649–669 | VALID |
| Section 10, my items | 679–682 | VALID WITH MINOR FIXES (F2, F3, F4; optional F8) |

## 2. Findings

**F1. Place: l. 17, introduction, "On Theorem 15". A false comment.** The text says: an operator on H^∞ which is not weakly compact fixes a copy of l^∞, "so the general theorems on spaces with the Daugavet property, which we found, give nothing more for H^∞". This is not correct. The paper of D. Werner which is cited there (arXiv:math/9507215v1) proves more than the weakly compact case: Lemma 2.4, p. 5, needs only his condition (2.3) (the function s ↦ π_t(T\*δ_s) is continuous for every t; here π_t is the coefficient of the L-projection onto the span of δ_t); on p. 6 he announces "non-weakly-compact operators that fulfill (2.3)"; Example 3.2, p. 8, contains them (convolution operators on C(T)); and on p. 9 he says, for function algebras, "Again, it would have been enough to require (2.3) instead of the weak compactness of T." On H^∞ ⊂ C(K), K = M(L^∞(T)), where H^∞ is logmodular, there are such operators:

* *(A)* Every T ∈ L(H^∞) with T(BH^∞) = {0} for a nonconstant inner function B. Each t ∈ K is a strong boundary point, so π_t(ℓ) = ν({t}) for every measure ν on K which represents ℓ, and measures ν ⊥ H^∞ have no point masses. If ν represents T\*δ_s, then Bν ⊥ H^∞, so B(t)ν({t}) = 0 with |B(t)| = 1. So π_t(T\*δ_s) = 0 for all s, t, and (2.3) holds. Example: B an interpolating Blaschke product with zeros a_n, and Tf = Σf(a_n)E_n with P. Beurling's functions E_n. This is a projection onto a space ≅ l^∞, and it is not weakly compact. The general theory of Kadets, Shvidkoy and Werner covers these T too: they are narrow operators (arXiv:math/0005278v2, Definition 3.1 and Lemma 3.2, p. 8; Definition 3.6, p. 10). For let ‖x‖ = ‖y‖ = 1 in H^∞, let ν represent x\* ∈ (H^∞)\*, choose t ∈ K with |x(t)| > 1−δ and ν({t}) = 0, c = x(t)/|x(t)|, and ψ ∈ H^∞ with ψ(t) near 1, |ψ|+|1−ψ| ≤ 1+δ, and |ψ| small outside of a small neighbourhood of t; for z = y+conj(B(t))·Bψ(c−y) we have T(y−z) = 0, x\*(y−z) is small, ‖z‖ ≤ 1+O(δ), and |x(t)+z(t)| ≥ 2−O(δ).
* *(B)* Tf(ζ) = ∫f(ζη)dμ(η), μ a measure without atoms. With τ = t(z) and g = ((1+τ̄z)/2)^N we have |π_t(T\*δ_s)| ≤ sup_ζ∫|g(ζη)|d|μ|(η) → 0 for N → ∞. So (2.3) holds. For the μ of Remark 3.6 (2) the identity of H^∞ factors through T. So this T is not weakly compact, and it is not covered by (e) either.

*How serious:* no theorem is touched, and I found no theorem which contains (e). But the sentence is the text's own statement on the novelty of (e); it must be corrected. *Corrected text (for the second and the third sentence of l. 17):*

> For H^∞ the Daugavet equation was known for weakly compact operators (Wojtaszczyk 1992, D. Werner 1997), for the larger class of operators which satisfy a certain continuity condition on T\* (Werner 1997, condition (2.3); some of them are not weakly compact), and for strong Daugavet operators, in particular narrow operators (Kadets, Shvidkoy and Werner 2001). An operator on H^∞ which is not weakly compact fixes a copy of l^∞ (Bourgain 1983); so the theorem on operators which do not fix a copy of l^1 (Shvidkoy 2000) gives for H^∞ nothing more than the weakly compact case. We have not found a theorem which contains (e).

**F2. Place: l. 18 and l. 679 (Theorem 16; statement l. 57–60). A part of Theorem 16 is known; the text says "We have not found it for H^∞".** W. Hensgen, *Operatoren H^1 → X*, Manuscripta Math. 59 (1987), 399–422 (open at the Göttingen digitisation centre, EuDML 155258):

* Satz (3.1), p. 406: Y has the analytic Radon–Nikodým property if and only if every operator L^1/H^1_0 → Y is representable, i.e. its composition with L^1 → L^1/H^1_0 is given by a function in L^∞(T;Y). Hensgen says that P. N. Dowling found this independently (Proc. Roy. Irish Acad. 85A (1985), 143–150, Theorem 2).
* Satz (3.4), p. 408: for operators on L^1/H^1_0, weakly compact ⟹ representable ⟹ Dunford–Pettis.
* p. 409: "Jeder komplementierte Teilraum von L^1/H^1_0 mit aRNP hat die Schur-Eigenschaft", quoted from Dowling's dissertation (Kent State University, 1986; the published abstract contains the statement).

Satz (3.1) with Y = ran p, applied to p, is (i')⟹(ii) of Theorem 16 (a). The sentence on p. 409 is the last sentence of (b), "X_\* has the Schur property". I did not find in print: Proposition 4.2 and the representation in (b); the criterion (iii); the implication (i')⟹(i), i.e. "analytic Radon–Nikodým property ⟹ Radon–Nikodým property" for complemented subspaces of L^1/H^1_0; and (c). But the last two follow quickly from known theorems; I give this derivation in Section 4.2. So, as far as I can see, the main new content of Theorem 16 is the representation in (b). P. N. Dowling and G. A. Edgar, J. Funct. Anal. 80 (1988), 349–357, contains by its review "applications to properties of subspaces of L^1/H^1_0"; the publisher's page refused access from here.

*How serious:* minor for the mathematics, necessary before publication. *Corrected text for the first two sentences of l. 18* (it also takes care of the first point of F3):

> It is an H^∞-version of a theorem of Lewis and Stegall on L^1; a step in the proof of (c) uses the method of Kalton (1978). A part of it is known. A complex Banach space Y has the analytic Radon–Nikodým property if and only if every bounded operator L^1/H^1_0 → Y is representable (Dowling 1985, Hensgen 1987), and a complemented subspace of L^1/H^1_0 with this property has the Schur property (Dowling 1986, see Hensgen 1987); this contains (i')⟹(ii) and the last sentence of (b). That L^1 is not isomorphic to a complemented subspace of L^1/H^1_0, a special case of (c), is due to W. B. Johnson (see Bourgain, Trans. Amer. Math. Soc. 278 (1983), Proposition 1). We have not found the representation of X in (b) and the criterion (iii). The implication (i')⟹(i) and part (c), which we have not found either, can also be derived from the theorem of Dowling and Hensgen and the theorem of Lewis and Stegall.

*New item for Section 10:*

> *Operators on L^1/H^1_0.* W. Hensgen, *Operatoren H^1 → X*, Manuscripta Math. 59 (1987), 399–422: Satz (3.1), p. 406 (Y has the analytic Radon–Nikodým property if and only if every operator L^1/H^1_0 → Y is representable; found independently by P. N. Dowling, Proc. Roy. Irish Acad. 85A (1985), 143–150, which we have not read); Satz (3.4), p. 408; p. 409 (every complemented subspace of L^1/H^1_0 with the analytic Radon–Nikodým property has the Schur property; credited there to Dowling's dissertation of 1986). J. Bourgain, *Embedding L^1 in L^1/H^1*, Trans. Amer. Math. Soc. 278 (1983), 689–702, Proposition 1, due to W. B. Johnson: no complemented subspace of L^1/H^1_0 is isomorphic to L^1.

**F3. Place: l. 18, l. 679 (Theorem 16 (c), and Remark 3.6 (3)). Credit, minor.** (1) The special case of (c) just named: J. Bourgain, *Embedding L^1 in L^1/H^1*, Trans. Amer. Math. Soc. 278 (1983), 689–702, Proposition 1 in the introduction, "due to W. B. Johnson": no complemented subspace of L^1/H^1_0 is isomorphic to L^1. It follows from (c), because X_\* ≅ L^1 would give X ≅ L^∞ ≅ l^∞ and then X_\* ≅ l^1. (2) The step "𝒱 has an integral kernel" (in (c) and in Remark 3.6 (3)) says that every operator L^1/H^1_0 → L^1(μ) is representable. This is known: L^1(μ) has the analytic Radon–Nikodým property (Bukhvalov and Danilevich; quoted in Hensgen, (2.7), p. 405); now use Satz (3.1). (3) Remark 3.6 (3) follows at once from Hensgen's Corollar (3.5), p. 409 (a result of Bourgain): every operator L^1/H^1_0 → L^1 is a Dunford–Pettis operator, and conj(fϑ^n) → 0 weakly in L^1. The proofs in the text are correct and self-contained; only the relation should be named (one sentence in l. 679).

**F4. Place: l. 680 (Section 10, "The Daugavet equation"). Credits to add, in accordance with F1; minor.** *Text to add after the sentence on Wojtaszczyk and Werner:*

> Werner's Lemma 2.4, p. 5, needs only a continuity condition on T\*, (2.3); this covers some operators which are not weakly compact (Example 3.2, p. 8, and p. 9). V. Kadets, R. Shvidkoy and D. Werner, Studia Math. 147 (2001), 269–298, arXiv:math/0005278v2 (22 March 2001), Lemma 3.2, p. 8: strong Daugavet operators, in particular narrow operators. R. V. Shvidkoy, J. Funct. Anal. 176 (2000), 198–212, arXiv:math/9903098v2 (12 April 1999): on a space X with the Daugavet property every operator which does not fix a copy of l^1 satisfies the Daugavet equation (Theorem 4, p. 6); if Y is complemented in X and X/Y contains no copy of l^1, then every projection onto Y has norm ≥ 2 (Corollary 5, p. 8), a general predecessor of (f) and (g).

**F5. Place: l. 401, Remark 3.6 (1). Optional credit.** For weakly compact T on the disc algebra a statement of this kind is known: R. Demazeux, arXiv:0912.4032v1 (20 December 2009), Proposition 3.7 and Corollary 3.8, p. 16: ‖uC_φ+T‖ = ‖u‖+‖T‖ for φ inner and u a multiple of an inner function. The notion is that of a "Daugavet center" (T. Bosenko and V. Kadets, arXiv:0910.4503v1, Definition 1.2).

**F6. Place: l. 287. One sentence.** The notation λ_T suggests that this measure depends only on T. It depends on the family (μ_ζ); by Lemma 3.1 only its singular part is determined by T. The proofs use this correctly (for example λ_{TM_h} = |h|λ_T for the family hμ_ζ). Add: "λ_T depends on the choice of the family, which is fixed in each proof; only its singular part is determined by T."

**F7. Place: l. 289, Lemma 3.2. Trivial.** That hμ_ζ *represents* TM_h needs sup_ζ‖hμ_ζ‖ < ∞ for all ζ. Say: "with a Borel representative of h with |h| ≤ ‖h‖ everywhere on T".

**F8. Place: l. 682 and Remark 4.4. Optional credit.** J. Bourgain, *Nouvelles propriétés des espaces L^1/H^1_0 et H^∞*, Séminaire d'Analyse fonctionnelle (École Polytechnique) 1980–81, exposé III (31 January 1981; Numdam): Théorème 3, p. III.8 (complemented n-dimensional subspaces of L^1/H^1_0, resp. H^∞, with an unconditional basis are isomorphic to l^1(n), resp. l^∞(n)), and Théorème 2, p. III.6 (well complemented n-dimensional subspaces of H^∞ contain l^∞(m) with m proportional to n; relevant to the question in Remark 4.4).

**F9. Place: l. 55. Optional credit.** The set of all operators through which the identity does not factor was introduced by Dosev and Johnson. That it is a maximal ideal if and only if the identity factors through T or I−T for every T, and that it is then the only maximal ideal, is Proposition 2.6 of A. Acuaviva and T. Kania, arXiv:2605.21711v1 (20 May 2026).

**Suggestion (not a finding).** Proposition B in Section 4.1 gives Theorem 15 (a), (b), hence (e)–(g) and the kernel statement of Theorem 14, without random functions, without Lemma 3.4 and without (LR). It could be printed as a second proof.

## 3. What was checked

**(a) Lemmas 3.1, 3.2.** Complex L^∞(T) is 1-injective, so T|A(D) extends to C(T) with the same norm. The ℚ(i)-span of a dense sequence needs one null set N_0 only. Measurability: limits, then monotone classes; the same for ζ ↦ |μ_ζ|(B). Uniqueness: a countable dense subset of A(D) and F. and M. Riesz. (3.2): the Cesàro means of (η·conj φ(ζ))^n are bounded by 1 and tend to 1 if η = φ(ζ), to 0 otherwise; φ may be any Borel map. Lemma 3.2: T(p^nf) → 0 w\*, and T(p^nf) → ∫\_N f dμ_ζ boundedly a.e.; so μ_ζ|\_N ⊥ A(D), and μ_ζ|\_N = 0. Then λ_T ≪ m by inner regularity, and dilations give (3.1) for all f ∈ H^∞. TC_ϑ is represented by ϑ(μ_ζ), because f∘ϑ ∈ H^∞ for f ∈ A(D).

**(b) Proposition 3.3.** *Reduction:* log|h| = −log⁺w ∈ L^1. h ≠ 0 m-a.e., hence |μ_ζ|-a.e. for a.e. ζ because λ_T ≪ m; so the atoms are the same, and λ ≤ m. *Step 1:* |c−c_0| ≤ C∫|qu²−1|d𝔑 = C∫|q−ū²|d𝔑 ≤ c_0/2. *Step 2:* |b_{ss'}| ≤ C/L and Σ|b_{ss'}| ≤ C² give Σ|b_{ss'}|² ≤ C³/L. The characters α_s^jᾱ_{s'}^l are nontrivial and pairwise different because j, l ≥ 1. The diagonal part tends to c with an error which depends only on L. The second moment of e_{lti'} is ≤ L·L^{-2}. All these bounds are uniform in δ, d, n. *Step 3:* the number of conditions depends only on k and R, so L can be fixed before δ, d, n. The zero of G has order ≥ n−d ≥ 2R+1. 1−‖G‖\_2² ≤ 2δ, and √(2δ)+δ < 3√δ. The errors are ≤ 2·C·6k√δ = 12Ck√δ. *Step 4:* the full sum over |l| ≤ 2k is ≤ 3‖g‖, because λ_T ≤ m and θ preserves m. The term l = 0 is ≤ ‖g‖. For l < 0, z^{i'}θ^{l'} ∈ H^∞, because the zero of θ has order > R, and these terms are together ≤ 2k(2R+1)²(R+1)·2ε_1‖g‖ ≤ ‖g‖. So ‖b‖ ≤ 5. ‖bTa−cι_k‖ ≤ 4k²ε_1 on Z_k. *Order of the choices:* the family, C, c_0, R, q, c; then k; ε_1; L; δ; d; n; α; θ. The numbers 5 and |c| ≥ c_0/2 do not depend on k. By the remark after the definition in [I] this is enough (Z_k instead of A_k, cι_k instead of ι_k).

**(c) Lemma 3.4.** T̂ is well defined and w\*-continuous on L^∞(T): |μ_ζ|(B∖N) = 0 a.e. if m(B) = 0, and ν ≪ m. g_i = 0 on N_i, so g_i → 0 on N; g_i → 1 λ_T-a.e. on T∖N by Borel–Cantelli; |g_i| ≤ 2. T̂f is a bounded a.e. limit of functions T(g_if) ∈ H^∞. Transfer to T: V_kb instead of b, then (LR) with D_0 = T̂a(A_k), then F_na instead of a, then g_ia instead of a. All limits are uniform on the ball of the finite-dimensional space A_k. The constant changes only by a numerical factor.

**(d) Proposition 3.5 and Theorem 15 (a)–(d).** (1) V_i maps C(N_i) into H^∞ by Rudin–Carleson; ∫‖q_t(r·)‖\_1dλ_i(t) ≤ ‖V_i‖ for r < 1, so q_t ∈ H^1 for λ_i-a.e. t; the Fourier coefficients agree for all n ∈ ℤ. (2) ψ(m|\_E) ≪ m also when |ψ| = 1 only on E, because |ψ| < 1 in D; the L²(m)-norm of the trigonometric mean is ≤ M^{-1/2} for each t, so K_M → 0 in measure for m|\_E×λ_i, and |k_i| is integrable. (3) Wiener's theorem gives atoms of μ_ζ|\_{T∖N}. In (a) the averages converge by dominated convergence on T×T. In (b) m(ϑ^{-1}(N)) = 0, so the atoms at ϑ(ζ) are not in N. In (d) J_M = (|𝒩∩[1,M]|/M)∫\_E|f|dm+o(1), and positive upper density is exactly what is needed; for the last sentence, y_n → 0 in m-measure, hence in λ_P-measure.

**(e) Theorem 15 (e)–(g).** By (b), μ_ζ({θ(ζ)}) = 0 a.e. A(D)\* is the l^1-sum of L^1/H^1_0 and the singular measures; so the norm of δ_{θ(ζ)}+μ_ζ in A(D)\* is exactly 1+‖μ_ζ‖\_{A(D)\*}, and |(Tθ)(ζ)| ≤ ‖μ_ζ‖\_{A(D)\*} ≤ ‖I+T‖−1. Marshall's theorem is used for the closed convex hull; unimodular constants and constants of modulus < 1 are removed correctly by the mean value of (c+e^{it}z)/(1+c̄e^{it}z). Equality cases: 2 = ‖I−P‖ = 1+‖P‖ forces ‖P‖ = 1. 3 ≥ ‖U‖ = ‖2P−I‖ = 1+2‖P‖ ≥ 3 forces ‖U‖ = 3 and ‖P‖ = 1. Then Theorem 14 applies. There is no circle: Theorem 14 uses (e) only for its kernel statement (l. 247), and (e) does not use Theorem 14.

**(f) Section 4.** Lemma 4.1: |1+tG|² ≥ 1+t²|G|² since Re G ≥ 0, and ∫\_0^∞|G|(1+t²|G|²)^{-1}dt = π/2. Proposition 4.2: ∫v dm ≤ 2; for fixed i the set {χ_i(ζ)κ(ζ)} is totally bounded; Σ_{i∈ℤ}2^{-|i|} = 3; α and β are w\*-continuous. Theorem 16 (a), (b): all implications hold; Pettis' theorem applies because L^1/H^1_0 is separable; BA = id_X with w\*-continuous A, B gives the "w\*-isomorphic" statement; an l^1-sum of finite-dimensional spaces has the Radon–Nikodým and the Schur property. (c): QS = id by F. and M. Riesz; 𝒱 = SpQ is a projection which vanishes on H^1_0; ∫|σ_s|(B)dm(s) ≤ C'm(B); σ_s ≪ m. Theorem 17 (b): dominated convergence and Krein–Šmulian; ρ² = ρ by Riemann–Lebesgue. (c): Δ commutes with all 1_I, so it is a multiplication by d; |∫\_Id dm| ≤ (4π‖P̃‖+C)m(I)² gives d = 0. Remark 4.4: ε(2C+1)+1/8 < 3/8 ≤ 1/2; the compact choice of the φ_{n,x} is correct.

**(g) Section 5.** Given Bourgain's theorems (compared with the source: Acta Math. 152 (1984), Corollary 2.7, p. 20, Corollary 2.11 and the sentence after it, p. 22, Corollary 5.4 (i), p. 43; Studia Math. 75 (1983), Theorem 1, p. 193) the proofs are complete. In (b): ba = id, ‖a‖, ‖b‖ ≤ 1, √n = π_2(id) ≤ π_1(a_\*) ≤ C_3; then 𝓜 is a finite sum of algebras L^∞(Ω_k,M_k), X\*\* is injective, and X is complemented in X\*\* because it is complemented in the dual space H^∞. Remark 5.2 uses only the Grothendieck and the Dunford–Pettis property.

**(h) Section 9.** Every sentence was checked. The sentences on the supplements agree with the theorems there (Corollary K2; Theorem G, Proposition I; Theorem S, Proposition M). Item 3: in case (α) dim X = ∞ and X ≇ l^∞ by Theorem 16. Item 4: C_φ with φ = (1+z)/2 is w ↦ 2w+i in the half-plane, and ‖b‖ ≤ 3. Item 5: the hyperplane {χ_1(f) = χ_2(f)} is S\*-invariant, closed, not w\*-closed. The text agrees with A. Acuaviva, arXiv:2609.17283v1, p. 2, Theorem A (a Dunford–Pettis projection on L^1[0,1] whose range has the Schur property but not the Radon–Nikodým property) and Theorem B (range without a copy of L^1 which contains l^2). There is no conflict with Theorem 16 (c): the analogue of (c) in L^1 is false, because Acuaviva's spaces have duals ≅ l^∞; the proof of (c) uses the vanishing of 𝒱 on H^1_0 and F. and M. Riesz, which are not available for projections of L^1. "This does not decide case (α)" (item 3) is correct.

**General points.** No constant is used before it is chosen. No constant depends on a quantity on which it must not depend. No mathematical sentence in my part is stronger than what is proved (the false sentence of F1 is a comment on the literature). I found no hidden assumption: P is assumed to be w\*-continuous exactly where this is used. The quoted statements of [I] (Theorem 1, Theorem 3, Theorem 6, Remark 1.3, (W), (P), (LR)) and of [II] (Theorem 7 (a), only in a comment) are quoted correctly and used within their hypotheses.

## 4. Second derivations

### 4.1 The most critical step: atoms ⟹ the A_k factor uniformly (Proposition 3.3, Theorem 15 (a), (b))

**Proposition B.** Let T ∈ L(H^∞) (w\*-continuity is not assumed) be represented by (μ_ζ), ‖μ_ζ‖ ≤ C, C ≥ max(1,‖T‖). Let A ⊂ T be a Borel set, m(A) > 0, and φ : A → T a Borel map such that c(ζ) = μ_ζ({φ(ζ)}) ≠ 0 on A and φ(m|\_A) ≪ m. Then the A_k factor uniformly through T.

*Proof.* c(ζ) and t_j(ζ) = |μ_ζ|{η : 0 < |η−φ(ζ)| < 1/j} are Borel functions, and t_j ↓ 0. By the theorems of Egorov and Lusin we may make A smaller and assume that A is compact, φ and c are continuous on A, and t_j → 0 uniformly on A. Let ζ_0 ∈ A be a density point of A, η_0 = φ(ζ_0), c_0 = c(ζ_0) ≠ 0. So c_0 and C do not depend on k.

Fix k. Let V(x) = Σ_{|l|≤2k}V_lx^l be the de la Vallée-Poussin kernel (V_l = 1 for |l| ≤ k, 0 ≤ V_l = V_{−l} ≤ 1, ‖V‖\_1 ≤ 3). |V| is a Lipschitz function on T, so |V(x)| = Σ_iW_ix^i with Σ|W_i| < ∞, and 0 ≤ W_0 = ‖V‖\_1 ≤ 3. Choose in this order: K ≥ 2k with Σ_{|i|>K}|W_i| ≤ 1; ε ∈ (0,1); j with t_j ≤ ε on A; N such that F(z) = ((1+η̄_0z)/2)^N satisfies |F| ≤ ε for |η−η_0| ≥ 1/(2j); an open arc O ∋ ζ_0 such that |φ−η_0| < 1/(2j), |F∘φ−1| ≤ ε and |c−c_0| ≤ ε on A∩O; w = rζ_0 with P_wm(T∖(A∩O)) ≤ ε (P_w is the Poisson kernel; ζ_0 is a density point); and n, see (2). Let σ = 1_{A∩O}P_wm; so 1−ε ≤ σ(T) ≤ 1.

(1) *For f ∈ A(D), ‖f‖ ≤ 1: |T(Ff)−c_0·f∘φ| ≤ (2C+2)ε a.e. on A∩O.* T(Ff)(ζ) = ∫Ff dμ_ζ. The atom at φ(ζ) gives an error ≤ Cε+ε. The set 0 < |η−φ(ζ)| < 1/j gives at most ε. On |η−φ(ζ)| ≥ 1/j we have |η−η_0| ≥ 1/(2j), so |F| ≤ ε, and this gives at most Cε.

(2) *n can be chosen such that |∫gφ^{ni}dσ| ≤ C_2ε for all g ∈ H^∞, ‖g‖ ≤ 1, and 1 ≤ i ≤ K, with C_2 = (7C+4)/|c_0|.* By (1), |∫gT(Fz^{ni})P_wdm−c_0∫gφ^{ni}dσ| ≤ (3C+2)ε. The first integral is equal to g(w)·T(Fz^{ni})(w), because gT(Fz^{ni}) ∈ H^∞. As φ(σ) ≪ m, the Riemann–Lebesgue lemma gives n with |∫φ^{ni}dσ| ≤ ε for 1 ≤ i ≤ K. With g = 1 we get |T(Fz^{ni})(w)| ≤ (4C+2)ε, and then |c_0||∫gφ^{ni}dσ| ≤ (7C+4)ε for all g.

(3) Let a(f) = F·f(z^n) for f ∈ A_k, and b(g) = Σ_{l=0}^{2k}V_l[∫gφ^{−nl}dσ]z^l for g ∈ H^∞. Then ‖a‖ ≤ 1. For |x| = 1

|Σ_{|l|≤2k}V_lx^l∫gφ^{−nl}dσ| ≤ ‖g‖∫|V(xφ^{−n})|dσ ≤ ‖g‖(W_0+εΣ|W_i|+1) ≤ 5‖g‖, if εΣ|W_i| ≤ 1.

By (2) the terms with l < 0 are together at most 2kC_2ε‖g‖ ≤ ‖g‖ if ε is small. So ‖b‖ ≤ 6.

(4) By (1), for 0 ≤ i ≤ k the coefficient of z^l in bTa(z^i) differs from V_lc_0∫φ^{n(i−l)}dσ by at most (2C+2)ε, and this number differs from c_0δ_{il} by at most Cε, by the choice of n (|i−l| ≤ 2k ≤ K). So ‖bTa−c_0ι_k‖ ≤ (k+1)(2k+1)(3C+2)ε on A_k. ε is arbitrarily small, ‖a‖‖b‖ ≤ 6, and |c_0| does not depend on k. ∎

*How it gives the results.* *Theorem 15 (b):* φ = ϑ on A = {ρ ≠ 0}; ϑ(m) = P_{ϑ(0)}m ≪ m. This is what (e)–(g) and the kernel statement of Theorem 14 need. *Proposition 3.3 and Theorem 15 (a):* let T be w\*-continuous, or replace T by TC_ϑ and μ_ζ by ϑ(μ_ζ). For some rational s > 0 and some half-open dyadic arc I the set A of all ζ for which μ_ζ has exactly one atom of modulus ≥ s in I has positive measure. (It is a Borel set: the number of dyadic arcs J ⊂ I of generation j with |μ_ζ|(J) ≥ s is, for large j, the number of these atoms.) Let φ(ζ) be this atom. If m(B) = 0, then s·m{ζ ∈ A : φ(ζ) ∈ B} ≤ λ_T(B) = 0 by Lemma 3.2. *Proposition 3.5, step (3):* choose the atoms outside of N; there λ_T(B∖N) = 0 if m(B) = 0; apply Proposition B to T itself. So Lemma 3.4 is not needed.

T is applied only to functions in A(D). The proof uses neither random functions, nor Carathéodory's theorem, nor T̂, nor (LR).

### 4.2 Theorem 16: (i')⟹(i), and (c), from known theorems

*(i')⟹(i).* Let R : L^1(T) → ran p = X_\* be a bounded operator. For f ∈ A(D) let R'f ∈ L^∞(T) be the function with ∫g·R'f dm = ⟨f,Rg⟩ for all g ∈ L^1. As L^∞(T) is injective, R' has an extension R̂ : C(T) → L^∞(T). For g ∈ L^1 let R̃g ∈ M(T) be the functional h ↦ ∫g·R̂h dm. If Rg = Qψ, then R̃g−ψm annihilates A(D); so by F. and M. Riesz R̃g ∈ L^1 and QR̃g = Rg. Hence R = pR = (pQ)R̃. By (i') pQ : L^1 → X_\* is representable (Hensgen, Satz (3.1); in the text this is (i')⟹(ii)). So pQ factors through l^1 by the theorem of Lewis and Stegall (see H. P. Rosenthal, Bull. Amer. Math. Soc. 81 (1975), Appendix, Theorem A3). Then R factors through l^1 too, and R is representable because l^1 has the Radon–Nikodým property. R was arbitrary; so X_\* has the Radon–Nikodým property. ∎

*(c).* Let X ≅ l^∞. As in the text, P has an extension P̃ : L^∞(T) → X, and this gives S : ran p → L^1 with QS = id. So X_\* is isomorphic to S(ran p), which is complemented in L^1 by the projection SpQ. L^1 has the analytic Radon–Nikodým property, and subspaces inherit it. So X_\* satisfies (i'), and also (i). An infinite-dimensional complemented subspace of L^1 with the Radon–Nikodým property is ≅ l^1 (Lewis and Stegall; see Rosenthal, loc. cit., the proof of Theorem A1). ∎

## 5. Attempts to break the statements; numerics

*Examples.* f ↦ ℓ(f)1 with ℓ(z) = 1 (Theorem 15 (a) needs w\*-continuity; (b) and (e) hold); f ↦ f(0)g; the backward shift (μ_ζ = ζ̄(δ_ζ−m)); M_ψ and C_φ (atoms where |φ(ζ)| = 1); conditional expectations E(·|u); convolution operators (‖I+λT‖ = 1+|λ|‖T‖ for all λ exactly if μ({1}) = 0); the projections of P. Beurling; the operator of Remark 3.6 (2); Acuaviva's spaces as a test for Theorem 16 (c). All agree with the statements. The converse of (e) is false: the operator of Remark 3.6 (2) satisfies the Daugavet equation for all λ, and the identity factors through it. The text does not claim the converse.

*Numerics (floating point; evidence only; scripts in `checks/third-note-2/`).* `lemma41.py`: the largest value found for Σ|χ_i| is 1.556 < π/2. `step2.py`: the quantities in (3.4) for an operator with two atoms, k = 2, L = 16, 64, 256, 1024: root mean square ≤ 0.048, below L^{-1/2} in all cases. `second.py`, `propB.py`: the operators a, b of Section 4.1 for T = ½C_φ+¼I+¼(convolution with a Cantor measure), φ inner, and for T = E(·|u) with an atom map φ which is not analytic; for the parameters tried the largest coefficient of bTa−c_0ι_k is between 0.009 and 0.075. `step3general.py`: |∫z^mφ^{ni}dσ| ≤ 2·10^{-4} for i = 1, 2, but 0.83 to 0.98 for i = −1, −2; so the estimate in step (2) of Section 4.1 is one-sided, as it must be.

## 6. Literature

*Earlier proof of Theorem 15 (e):* none found (arXiv, Crossref, zbMATH Open, web searches, recent papers on the Daugavet property included). Nearest results: Werner (condition (2.3)); L. Weis and D. Werner, arXiv:math/9606211v1, Proposition 3.2, p. 7 (T\* with separable range, function algebras included); Kadets–Shvidkoy–Werner, Lemma 3.2; Shvidkoy, Theorem 4; for the factorisation P. F. X. Müller, arXiv:0911.0074, p. 2. None of them contains (e). *Earlier results for Theorem 16:* F2 and F3. No earlier proof of the complete theorem was found. Such a search proves nothing.

*Citations of Section 10 for my part.* They agree with the sources in all places which I could open (several older papers only in machine transcriptions, as the text says too): Marshall (p. 496), Godefroy–Kalton–Li (p. 266), Kalton 1978 (Theorems 5.5, 7.5), Enflo–Starbird (Theorems 4.1, 4.2, Corollary 5.3), Rosenthal 1975 (Theorems A1, A3), Wojtaszczyk 1992, Glicksberg 1964 (Lemma 2.1), Weis–Werner 1998 (Theorem 2.3), Werner (Theorem 3.3, Corollary 3.4), Bourgain (Acta Math. 152; Studia Math. 75), Acuaviva (Theorems A, B, p. 2), Lassak–Szarek arXiv:2611.21947v1 (Problem 23, p. 46), Albanese–Bonet–Ricker (first page).

*Not accessible or not read in the original:* Lewis–Stegall 1973 (the text says so too); Dowling 1985, his dissertation (only the abstract), and Dowling–Edgar 1988 (only the review; the publisher's page refused access); Dean 1967 (only an extract). Bourgain, Trans. Amer. Math. Soc. 278, was read in a machine transcription; Hensgen 1987 was read in the scan, pp. 399–410 and parts of the rest.

*Not checked by me:* Sections 1, 2, 6, 7, 8 and the proofs in the supplements (other auditors). Theorem 14 is used in Theorem 15 (f), (g) as given.
