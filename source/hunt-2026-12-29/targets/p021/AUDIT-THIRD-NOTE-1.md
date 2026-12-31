*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-ALL-NORM-ONE-PROJECTIONS.md`, Sections 1 and 2 (Theorem 14). Its findings 1 to 7 are carried out in the published version, some of them in other words. sha256 of the original report: 54c8da22ce320b91f9b4b1eb129c591e6541a2df01b05d3862ed0f53557384fa.*

# Audit of [III], part 1: Theorem 14, Sections 1 and 2

Object: the audited version of `NOTE-ALL-NORM-ONE-PROJECTIONS.md` (= [III]), 123918 bytes, sha256 9cbe75b3d6757549514f6a047a09131c516a7023506a0cd9f792b7895dcb2087. Background: [I] = `NOTE-COMPLEMENTED-SUBSPACES-H-INFINITY.md` (sha256 a716d265…0640) and [II] = `NOTE-NORM-ONE-PROJECTIONS-AND-MULTIPLIERS.md` (sha256 ebcda88d…4318). "l. 133" means line 133 of the audited version of [III]. I read no report of another auditor.

## 1. Result

**Part as a whole: VALID.** I checked Section 0 as far as it concerns Theorem 14, Sections 1 and 2, the corollary after Theorem 14 and the matching parts of Section 10. I went through the proofs four times by hand and recomputed every formula. I found no error and no gap. Section 2 lists seven remarks on wording; no proof depends on them. The most critical step is Lemma 1.1. Section 5 gives a second, independent proof of it for all d ≥ 2, including the passage to measures.

| Item | Lines | Verdict |
|---|---|---|
| Theorem 14, the alternative (A)/(B) | 28–30, proof 95–247 | VALID |
| Theorem 14, statement on ker P | 31, 247 | VALID (rests on Theorem 15 (e), see 3 (g)) |
| "Both cases occur …" | 33 | VALID |
| Corollary (fixed points of contractions) | 35–36 | VALID |
| Quotation of [II, Theorem 13] | 38–42 | correct |
| Lemma 1.1 | 101–145 | VALID |
| Corollary 1.2 | 147–149 | VALID |
| Lemma 1.3 | 155–161 | VALID |
| Facts (1), (2), (3), formulas (1.3), (1.4) | 163–179 | VALID |
| Lemma 1.4 | 185–195 | VALID |
| Lemma 1.5 | 201–223 | VALID |
| Lemma 1.6 | 227–235 | VALID |
| Section 1.6, Lemma 1.7, end of the proof | 237–247 | VALID |
| Remark 1.8 (1), (2), (3), (4) | 249–259 | VALID |
| Remark 2.1 (a), (b), (c) | 263–269 | VALID |
| Introduction and Section 10, items on Theorem 14 | 7, 8, 16, 673–678 | correct wherever I could read the source (Section 7) |

## 2. Findings (all cosmetic)

1. **l. 133, choice of C_2.** The text asks for C_2 ≥ 4C_3. The condition C_2 ≥ C_1, needed on the real points, appears only in l. 135. Better in l. 133: "Let C_2 = max(4C_3, C_1)." The order A, C_1, C_3, C_2 is not circular.
2. **l. 141, "By Lusin's theorem".** What is used is this: divide K into finitely many Borel sets on which β and h vary by at most ε, and take compact subsets (inner regularity). Two half-sentences would help: "if ρ_i = 0, take l_i^γ = 0", and "the convex combination is applied to the whole tuple (l_1^γ,…,l_n^γ,e^γ)", so that signs, supports and masses are kept.
3. **l. 36, w\*-continuity of S.** The bracket proves sequential w\*-continuity on bounded sets. Add: "This is enough, because the ball of H^∞ is w\*-metrizable (L^1/H^1_0 is separable) and by the Krein–Šmulian theorem."
4. **l. 251, "Here D_0 = S".** The reason is not given. It is: for h ∈ H^∞(D²) and f = z_2, (1.4) gives h^♯·z̃_2² = (P(hz_2²))\~ = 0, and |z̃_2| = 1 because |z_2| = |V| = 1 on S_s.
5. **l. 259, sum over i.** Say that only countably many of the measures r·1_{h_i≠0} are ≠ 0 and that the series converges in norm.
6. **l. 147.** "Pairwise disjoint supports" can be replaced by "pairwise mutually singular"; the proof uses only densities. Not needed later.
7. **l. 674, optional reference.** F. Lancien, B. Randrianantoanina, E. Ricard, *On contractive projections in Hardy spaces*, arXiv:math/0504294, belongs to the same subject. On H^∞ it only quotes Wojtaszczyk's theorem, so the statement "we found no general result in print" is not affected.

## 3. Line-by-line check

Notation: ℒ(φ;a) = ∂\_λ∂\_λ̄ φ(z+λa) = ¼Δ. For y ≠ 0: e = y/|y|, s = |y|, x = te+Re_2 with e_2 ⊥ e, a = αe+a', a'·e = 0.

**(a) Lemma 1.1.**

* *Reduction.* Correct: Stone–Weierstrass, odd part, multiplication by powers of |x|² on the sphere. The error is at most sup|N−N'|·‖r‖, so N need not be smooth. N(z) = p(z)/(z·z)^k is homogeneous of degree 1 also for complex factors.
* *The function 𝓊.* |z·z|² = |z|⁴−4|x∧y|² and −|y| ≤ 𝓋 ≤ 0. χN is smooth outside 0, homogeneous of degree 1, and equal to N on ℝ^d, hence Lipschitz. (1.1) uses C_1𝓋 ≤ 0, |w| ≤ 1 and 1+e < 4. Correct.
* *(i)* With G = χN, ℒ(Re(wG);a,b) = Re(wℒ(G;a)+bΣ_jG_{z̄_j}ā_j). This gives the bound −A(|a|²/|z|+|a||b|) on U for |w| < 2, and 0 outside U.
* *(ii), (iii)* ℒ(|y|;a) = |a'|²/(4|y|). ℒ(|z|;a) = |a|²/(2|z|)−|Σa_jz̄_j|²/(4|z|³) ≥ |a|²/(4|z|). The bound |z||b|² for |z|e^{|w|²} is correct.
* *(iv)* The value 2|y|R⁴|α|²/|z|⁶ is exact. In U, R|y| = |x∧y| ≥ (√3/4)|z|², so both factors are ≥ (√3/4)|z|, and c_1 = 2(√3/4)⁵.
* *(v)* All orders of magnitude are right, and D_y²f(e,·) = 0 is Euler's relation. The exact Levi matrix of 𝓋 in the basis e, e_2, e_3, … is L_11 = 2sR⁴/|z|⁶, L_12 = iR³(R²+t²+5s²+4ist)/(2|z|⁶), L_jj ≥ −1/(2s) for j ≥ 2, and the other entries above the diagonal are 0. So (v) holds with A = 7.
* *Absorption.* Every negative term is covered: |α|²/|z| by C_1𝓋, |z||b|² by δ|z|e^{|w|²}, the part δ|α|²/(4|z|) of the mixed term by δ|z|, and all |a'|² terms by C_2|y|. Outside U the term (i) is not negative.
* *Points with y = 0.* The three cases are complete. For real a the jump of the normal derivative gives the measure 2|a|(C_2−C_1H)dt, which is ≥ 0. Near real points z ≠ 0 we have χ = 1, so the other terms are smooth. The point z = 0 is isolated on the line and removable by continuity.
* *(c)* 𝓊(g,h) is subharmonic, because 𝓊 is plurisubharmonic for |w| < 2, (g,h) is holomorphic and |h| ≤ 1. Its value at 0 is 𝓊(0,h(0)) = 0. The limit r → 1 is dominated convergence with the majorants C_δ|g(rζ)|, which converge in L^1.
* *(d)* All steps hold. ρ_i is a w\*-limit of functions l ≥ 0 on W_i with the same mass, because ∫a dρ_i ≤ ρ_i(K)·max_{W_i}a for real a ∈ C(K). For e one uses Goldstine's theorem in the real space L^1. The weak topology of (L^1/H^1_0)^d is that of the pairing with (H^∞)^d. Since g' is real, ‖Im g‖\_1 ≤ Cε. The constants C do not depend on ε, δ or the number n of pieces, because only Σρ_i(K) ≤ ρ(K), |b_i| ≤ 1+ε and the disjointness of the W_i enter. The error is C(1+C_δ)ε+4δC: first ε → 0 with δ fixed, then δ → 0. Correct.

Attempts to break the lemma are in Section 4, the second derivation is in Section 5.

**(b) Corollary 1.2.** The densities (1,0), (−1,1), (0,−1) lie on three different lines, so an odd N can be prescribed on them. For two measures the densities are 1 and −1, an odd homogeneous N on ℝ is linear, and there is no contradiction. Remark 1.8 (3) shows that two measures do occur.

**(c) Lemma 1.3 and the facts after it.**

* *Lemma 1.3.* Zorn's lemma and the Cesàro argument give φ² = φ. τφ is minimal, hence idempotent; τ is isometric, so τ = id_Y. Then φP̃|\_Y = id_Y and Φ|\_{H^∞} = φP = P. Correct.
* *(1)* From ∫V dμ_s = 1, ‖μ_s‖ ≤ 1 and |V| ≤ 1 one gets Vμ_s = |μ_s|. The extreme point argument is correct, also if ν_s(E) is 0 or 1.
* *(2), (3)* Correct; π is well defined because C(S) separates the points of S.
* *(1.3)* For k ∈ C(S) one needs the extension by Tietze's theorem, as the text says. For Borel k both sides are continuous in L^1(|μ|), because the image of ν_{|μ|} under π is |μ|.
* *(1.4)* The three formulas follow from μ_s = V̄ν_s and f = f̃(s)V on S_s.

**(d) Lemma 1.4.** G_1 and G_2 annihilate H^∞ because μ and mμ annihilate X̃. Ḡ_1 and Ḡ_2 annihilate H^∞ because h^♯ = 0 on D_0; this is the only place where D_0 is used. N(w_1,w_2) = w_1ψ(w_2/w_1) is continuous on ℂ² = ℝ⁴ since ψ has compact support, and it is odd and homogeneous. On G we have |WV̄| = 1, so N(G_1,G_2) = WV̄ψ(m')Λ. The choice ψ(t) = t̄ on m(S) gives m̄μ ⊥ X̃. The step can be repeated because m̄μ is again carried by D_0. Correct.

**(e) Lemma 1.5 compared with the proof of [I, Proposition 2.1].** I compared the two proofs step by step.

* *Steps 1 and 2* need a closed algebra ℬ with 1 ∈ ℬ that is not self-adjoint. ℬ = ℂ1+𝒥 has these properties; the argument with the character is correct. Separation of points is used in [I] only to find g_0.
* *(i)–(iii)* are correct. In (ii), |c_i| ≤ 1 because c+j ↦ c is a character, and (ζ−c)²s(ζ) = 0 a.e. forces s = 0. In (iii) the map j ↦ F_\*(j²τ)|\_T is norm continuous and kℳ is dense in 𝒥.
* *Steps 3 and 4* carry over with s' in the place of s. |s'| ≤ ‖km_1‖²t a.e., so t(u_0) > 0.
* *Right spaces.* p∘h_w∘f_i ∈ ℬ ⊂ ℳ, so a_i(p)\~ ∈ ℳX̃ ⊂ X̃ and a_i maps A_n into X. For g ∈ X, g̃u^♯ = (ug)^ ∈ ℳ, so g̃u^♯m_1k ∈ 𝒥 ⊂ ℬ, and the zero terms may be added by (1.5). The kernel is bounded by 4n+1 and equals η̄V(xη̄) where |F| = 1. This gives the stated bound for ‖b‖.
* *Limit.* f̃u^♯ = k produces k²m_1², and (2.3) of [I] gives v_jx^js'(u_0)+o(1).
* *Constant.* For given n and ε choose first r, then i. For r near 1, ‖a‖‖b‖ ≤ 4‖f‖‖u‖‖m_1‖²‖k‖t(u_0), which does not depend on n and ε. [I, Theorem 1] applies because X is complemented.

**(f) Lemma 1.6.** (a) m̄|k|² = conj(mk)·k ∈ 𝒥_k uses exactly that 𝒥_k is self-adjoint. t_n ∈ 𝒥_k by functional calculus in the C\*-algebra 𝒥_k, and ct_nk = c|k|²·n(k−t_nk) ∈ 𝒥_k. (b) c·g̃u^♯·f̃ = (c·f̃u^♯)·g̃ is the decisive exchange and is correct. (c) The increasing approximate unit converges to 1_O in L^1(|μ|) by regularity. S∖O ⊂ Z_0 ∪ D_0 follows from (b). Lemma 1.4 is applied to μ restricted to S∖(O ∪ Z_0), which is carried by D_0 and annihilates X̃. Correct.

**(g) Section 1.6 and Lemma 1.7.**

* *Fibres.* q(s) = q(t) means that ν_s and ν_t coincide on H^∞. The supports are disjoint, so Corollary 1.2 gives at most two points.
* *Subspaces of l^∞\_2, complex case.* A one-dimensional space is isometric to ℂ, and a two-dimensional subspace is the whole space. So X_ω is isometric to l^∞\_d.
* *Partition of unity.* q is closed, and a compactness argument over |a| ≤ 1 and over the unit ball of E gives O_ω. χ_j∘q ∈ 𝒞, so β(a) ∈ X by Lemma 1.6.
* *1-injectivity.* The coordinates of αT extend by Hahn–Banach. The limit T' is taken in H^∞ with the w\*-topology and then composed with P, so P need not be w\*-continuous.
* *l^∞.* [I, Theorem 6] applies: X is complemented, infinite-dimensional and a script-L_∞-space.
* *Exclusion.* If both cases held, H^∞ would be injective, hence complemented in L^∞(T), against Rudin's theorem.
* *ker P.* If ker P ≠ {0} is not ≅ H^∞, then by (P) the identity does not factor through I−P, and Theorem 15 (e) with λ = −1 gives ‖P‖ = 1+‖I−P‖ ≥ 2. I also read the proof of (e) and everything it uses (Lemmas 3.1, 3.2, 3.4, Proposition 3.3, part (b)) twice, line by line, and found no error. None of it uses Theorem 14, so there is no circle.

**(h) Remark 1.8 and Section 2.**

* *1.8 (1)* Correct. X = Y in case (B) follows from the proof of Lemma 1.3.
* *1.8 (2)* Both projections in H^∞(D²) have norm one. D_0 = S (finding 4), and g ↦ ĝ is an isometric isomorphism of H^∞(D) onto ℳ. l^1_2 is not isometric to l^∞\_2: the extreme points of the ball of l^∞\_2 form a connected set (a torus), those of l^1_2 two disjoint circles. The three measures on T² are correct. The example for even N is correct.
* *1.8 (3)* The three boundary inequalities hold; on the upper side one uses (x²+1)e^{−2x} ≤ 1. |f_1|+|f_2| ≤ 1 in Q follows by applying the maximum principle for bounded functions to f_1+cf_2, |c| = 1. The means over the two sides agree on H^∞(Q) by Cauchy's theorem.
* *1.8 (4)* N_k(r_1,r_2) → |r_1|sgn(r_2) in norm; the formula for r·1_{h≠0}, the maximal family and the sublattice are correct. A closed sublattice of L^1(|h_i|) that contains the constants is L^1 of a sub-σ-algebra.
* *2.1 (a)* Correct quotation.
* *2.1 (b)* |φ_j|+|ψ_j| = (1+|t_j|²)/2 ≤ 1, F_j(2^i) = δ_ij for all i, j, and the tail is ≤ |ψ_i|. TR = id, so RqT is a projection of norm one onto R(Z). The description of the spaces in case (B) is correct in both directions.
* *2.1 (c)* Correct: invariant mean on ℤ, [I, Corollary 2.2], Nagasawa's theorem, square roots.

**(i) Corollary on fixed points.** Q is well defined because H^∞ is a dual space. S(Qf) = Qf uses the preadjoint of S and the invariance of the mean. Q is a contraction onto X with Q = id on X. If X ≠ {0}, then ‖Q‖ = 1 and Theorem 14 applies. The example f = ψ·(f∘φ) is covered. Correct.

*Quotation of [II, Theorem 13].* The version with conditional expectations is equivalent to the original, because E(|O|²|u) = 1.

## 4. Attempts to break Lemma 1.1

* **d = 2, unimodular multiples.** With G = r_1+ir_2 the lemma says: if G and Ḡ annihilate H^∞, so does |G|(G/|G|)^n for every odd n. If r_2 = ±r_1 with a sign that varies on K, the statement is a trivial linear combination. For d = 3, r_2 = σ_2r_1, r_3 = σ_3r_1 (σ_i = ±1), it says that σ_2σ_3r_1 annihilates H^∞, which is not a formal consequence. In the half-strip of Remark 1.8 (3) the measures "mean of c(x)(f(x)−f(x+i))", c slowly varying, annihilate H^∞, and N acts on them by c ↦ N(c). This is consistent with the lemma.
* **N not smooth, N even.** Continuity is enough. Even N fail: with ν_1, ν_2 of Remark 1.8 (3), |ν_1−ν_2| = ν_1+ν_2.
* **F. and M. Riesz.** There is no conflict. A real measure in L^1(T) that annihilates H^∞ is 0, and the measures r_j are automatically singular to m, because (H^∞)^⊥ is the direct sum of H^1_0 and (H^∞+C)^⊥ (Izuchi and Izuchi, p. 137). Uniqueness of representing measures concerns characters; in Remark 1.8 (3) the common functional is not multiplicative.
* **Other domains.** On a plane domain with at least three boundary curves the real annihilating measures form a space of dimension ≥ 2 (Ahern), and there the lemma is false. An invariant mean on the covering group would carry such a counterexample to H^∞(D). But this group is free on at least two generators, hence not amenable. Amenable Fuchsian groups are elementary, and for their quotients (disc, punctured disc, annulus) the space of real annihilating measures has dimension ≤ 1. So there is no contradiction. In H^∞(D²) the lemma is false, as the text says.
* **Direct numerical attack** on Corollary 1.2: Section 6, item 5.

## 5. Second derivation of Lemma 1.1, for all d ≥ 2

This proof replaces (b), (c) and (d) of the text. It works with smooth functions only, so the points y = 0 and z = 0 need no separate treatment. It needs no number δ and no partition of K.

By part (a) of the text let N = p/|x|^{2k}. Let N(z) = p(z)/(z·z)^k, G = χN and U = {1/4 ≤ q ≤ 1/2} as there. G is smooth outside 0, homogeneous of degree 1, Lipschitz, equal to N on ℝ^d, holomorphic where q > 1/2, and 0 where q < 1/4. A denotes constants that depend only on N, χ, d.

**Proposition.** For g ∈ (H^1)^d with g(0) = 0 and h ∈ H^∞ with ‖h‖ ≤ 1:

(5.1) |∫hN(Re g)dm| ≤ A(‖g‖\_1‖Im g‖\_1)^{1/2}.

This contains (1.2), since A(‖g‖\_1‖Im g‖\_1)^{1/2} ≤ 4δ‖g‖\_1+(A²/16δ)‖Im g‖\_1.

**Step 1: a smooth plurisubharmonic function.** For η > 0 let S = (|y|²+η²)^{1/2}, Q = |z|²+η², 𝓋_η = −|x∧y|²/(SQ). These are C^∞ functions on ℂ^d, and −|y| ≤ 𝓋_η ≤ 0. At a point with y ≠ 0 the matrix L_jk = ∂\_{z_j}∂\_{z̄_k}𝓋_η in the basis e, e_2, e_3, … is

* L_11 = 2R⁴s²/(SQ³) + 2R²η²s²/(SQ³) + R²η²s²/(S³Q²) + R²η²(s²−2η²)/(4S⁵Q);
* L_12 = ¼[2tRη²/(S³Q) − 8s²R³t/(SQ³)] + (i/4)[2Rsη²/(S³Q) + 4Rsη²/(SQ²) + 2s³R³/(S³Q²) + 8s³R³/(SQ³)];
* L_22 = ¼[(s²/S)(−2/Q+10R²/Q²−8R⁴/Q³) − 2t²/(SQ) + s²R²/(S³Q) + 2s²R²/(SQ²)];
* L_jj = ¼[(s²/S)(−2/Q+2R²/Q²) − 2(t²+R²)/(SQ) + s²R²/(S³Q) + 2s²R²/(SQ²)] (j ≥ 3);

The other entries above the diagonal are 0. Since 2|t|R ≤ Q, 2sR ≤ Q, s ≤ S and S² ≤ Q, we get

L_11 ≥ 2R⁴S/Q³ − (5/2)η²/S³, |L_12| ≤ η²/S³+(7/2)R³/Q², L_jj ≥ −1/(2S) (j ≥ 2).

Moreover ℒ(S;a) = ¼(|a'|²/S+η²|α|²/S³). Now 2(η²/S³)|α||a'| ≤ η²|α|²/S³+|a'|²/S, and 7(R³/Q²)|α||a'| ≤ (R⁴S/Q³)|α|²+(49/4)|a'|²/S. Hence

(5.2) ℒ(𝓋_η;a) ≥ (R⁴S/Q³)|α|² − 55ℒ(S;a).

Let Φ_η = 66(𝓋_η+59S). Then ℒ(Φ_η;a) ≥ 66(R⁴S/Q³)|α|²+66|a'|²/S ≥ 0 for y ≠ 0, and ℒ(Φ_η;a) ≥ 0 for y = 0 by continuity. So Φ_η is plurisubharmonic. On U we have Rs = |x∧y| ≥ (√3/4)|z|², so R, s ≥ (√3/4)|z|. As 66(√3/4)⁵ ≥ 1, the lower limit of ℒ(Φ_η;a) for η → 0 is ≥ |a|²/|z| on U.

**Step 2: energy in U.** Replacing g, h by g(rζ), h(rζ) and letting r → 1 at the end, we may assume that g and h are analytic in a neighbourhood of the closed disc; let g ≢ 0. Let dμ = (2/π)log(1/|ζ|)dA on D. Green's formula is ∫φdm−φ(0) = ∬∂∂̄φ dμ. For φ = Φ_η(g) the integrand is ℒ(Φ_η;g') at the point g, and ∫Φ_η(g)dm−Φ_η(0) ≤ 66·59∫(S(g)−η)dm ≤ 3894‖Im g‖\_1. Fatou's lemma for η → 0 gives

(5.3) J := ∬\_{g∈U}|g'|²|g|^{−1}dμ ≤ 3894‖Im g‖\_1.

**Step 3: proof of (5.1).** Let φ = hG(g). Away from the finitely many zeros of g

∂∂̄φ = h'Σ_jG_{z̄_j}(g)·conj(g_j') + hΣ_{j,k}G_{z_kz̄_j}(g)·g_k'·conj(g_j').

This is 0 where g ∉ U, and at most A|h'||g'|+A|g'|²/|g| in modulus where g ∈ U. Near a zero ζ_0 of g the gradient of φ is bounded and ∂∂̄φ = O(1/|ζ−ζ_0|), so Green's formula holds for φ. As φ(0) = 0, the Cauchy–Schwarz inequality gives

|∫hG(g)dm| ≤ A(∬|g||h'|²dμ)^{1/2}J^{1/2}+AJ.

The function (|z|²+η²)^{1/2}e^{|w|²} = exp(½log(|z|²+η²)+|w|²) has Levi form ≥ |z||b|². So ∬|g||h'|²dμ ≤ ∫(|g|²+η²)^{1/2}e^{|h|²}dm, and for η → 0 this is ≤ e‖g‖\_1. With (5.3) and ‖Im g‖\_1 ≤ ‖g‖\_1 we get |∫hG(g)dm| ≤ A(‖g‖\_1‖Im g‖\_1)^{1/2}. Finally |G(g)−N(Re g)| = |G(g)−G(Re g)| ≤ A|Im g|. ∎

**Step 4: passage to measures.** Let r = βρ, ρ = |r|, |β| = 1, and h ∈ H^∞, ‖h‖ ≤ 1. The bidual of L^1(T;ℝ^d) is M(K;ℝ^d), with the total variation for the Euclidean norm. So there is a net f^γ ∈ L^1(T;ℝ^d) with ‖f^γ‖\_1 ≤ ‖r‖ and f^γ → r w\*. The classes of f^γ in (L^1/H^1_0)^d converge weakly to 0. By Mazur's theorem, applied to the tails of the net, there are convex combinations f̃ of elements of the tails whose classes tend to 0 in norm. Still ‖f̃‖\_1 ≤ ‖r‖ and f̃ → r w\*. Choose g ∈ (H^1_0)^d with ‖g−f̃‖\_1 → 0. As f̃ is real, ‖Im g‖\_1 → 0, and (5.1) gives ∫hN(Re g)dm → 0. N is Lipschitz, so ∫hN(f̃)dm → 0.

It remains to see that ∫hN(f̃)dm → ∫h dN(r); this is Reshetnyak's continuity theorem. Proof: write f̃ = bϕ with ϕ = |f̃| and |b| = 1. For 0 ≤ a ∈ C(K), ∫a dρ is the supremum of ∫ψ·dr over ψ ∈ C(K;ℝ^d) with |ψ| ≤ a; so ∫a dρ ≤ liminf∫aϕdm. Together with ∫ϕdm ≤ ρ(K) this gives ϕm → ρ w\*. For ε > 0 choose β̃ ∈ C(K;ℝ^d) with |β̃| ≤ 1 and ∫|β−β̃|²dρ ≤ ε². Then

∫|b−β̃|²ϕdm = ∫(1+|β̃|²)ϕdm − 2∫β̃·f̃dm → ∫(1+|β̃|²)dρ − 2∫β̃·β dρ = ∫|β−β̃|²dρ ≤ ε².

So, up to errors O(ε), ∫hN(f̃)dm = ∫hN(b)ϕdm can be replaced by ∫hN(β̃)ϕdm. This tends to ∫hN(β̃)dρ, which differs from ∫h dN(r) by O(ε). Hence ∫h dN(r) = 0. ∎

*Remarks.* The formulas for L_jk were derived by hand and confirmed in exact rational arithmetic at 132 points, together with the inequalities after them. For d = 2 use ξ = z_1+iz_2, ω = z_1−iz_2: then z·z = ξω, |y| = |ω−ξ̄|/2, |x∧y| = ||ξ|²−|ω|²|/4, and the functions |x|e^{i(2j+1)θ} extend as ξ^{j+1}ω^{−j}. Oddness enters because {q > 1/2} contains e^{iθ}x for all real θ and x ≠ 0: a holomorphic extension that is homogeneous of degree 1 satisfies N(e^{iθ}x) = e^{iθ}N(x), so N(−x) = −N(x).

## 6. Numerical tests (floating point; evidence only, no part of any proof)

N_0 = x_1³/(x_1²+x_2²) unless something else is said.

1. **Levi form of 𝓊** for N_0, δ = 0.1. With C_1 = 1000 and C_2 = 3000, 10000 or 30000 the smallest eigenvalue of the (normalised) Levi matrix is positive at all of 200000 random points for each choice, many of them in U. With C_1 = 300, C_2 = 9000 it is negative at some points, so the test is sensitive. With the constants from the recipe of the text (C_2 between 10¹⁸ and 10²³) it is ≥ 0 up to rounding.
2. **Sub-mean value property of 𝓊**: 3000 random polynomial discs, among them discs with real centre, with centre 0, and in complex lines with a real direction. No violation.
3. **Inequality (1.2)** for N_0, 260 random polynomial g (random coefficients, near-real functions with few poles, Cantor-type trees) and near-optimal polynomials h: |∫hN_0(Re g)dm| ≤ 1.02‖Im g‖\_1 in all samples. So (1.2) holds in these samples even with δ = 0.
4. **Odd against even N.** Distance of N(Re g) from H^1_0 in L^1, divided by ‖g‖\_1, for near-real g with 5 poles at distance 1−ρ from the circle (lower and upper bounds). For the odd function it decreases with ‖Im g‖\_1/‖g‖\_1, for the even function it does not:

| 1−ρ | ‖Im g‖\_1/‖g‖\_1 | N_0 (odd) | x_1x_2/\|x\| (even) |
|---|---|---|---|
| 0.1 | 0.50 | 0.142–0.150 | 0.335–0.340 |
| 0.01 | 0.32 | 0.095–0.109 | 0.374–0.380 |
| 0.001 | 0.23 | 0.071–0.093 | 0.340–0.368 |
| 0.0001 | 0.17 | 0.058–0.090 | 0.336–0.361 |

5. **Corollary 1.2.** I minimised ∫dist(g,K_0)dm/∫|g|dm over polynomials g ∈ (H^1_0)² of degree ≤ n, where K_0 is a union of rays from 0. For the three rays of Corollary 1.2 (moved by a linear map to angles of 120°) the infimum over all n is > 0 by (5.1), used with h = 1 and an odd N close to |x| on the rays. For two opposite rays the infimum is 0. The search is local, so the numbers are upper bounds for the minimum:

| n | 64 | 128 | 256 | 512 | 1024 | 2048 |
|---|---|---|---|---|---|---|
| three rays | 0.420 | 0.397 | 0.378 | 0.359 | 0.345 | 0.334 |
| two opposite rays | 0.289 | 0.257 | 0.231 | 0.210 | 0.192 | 0.177 |

   Extrapolation in 1/log n gives about 0.2 for three rays and about 0 for two. A scale-invariant version of the three-ray problem has the minimum 0.298 to 0.304 for all periods tried. This agrees with the corollary.

6. **Energy estimate (5.3)**: J ≤ 5.6‖Im g‖\_1 for 600 random polynomials g, d = 2, 3.
7. **Remark 1.8 (3)**: |f_1|+|f_2| ≤ 0.986 on a grid of Q. **Remark 2.1 (b)**: Σ|F_j| ≤ 1 and F_j(2^i) = δ_ij up to rounding.

## 7. References in my part

Read at the cited place, and quoted correctly with hypotheses, number, page and version:

* Fu, Guo, Li, arXiv:2412.14808v4, Theorem 1.2 (p. 4), the sentence on p. 3, Corollary 1.3.
* Blecher, Neal, arXiv:1508.01530v2, Theorem 4.5 (p. 17).
* Brevig, Ortega-Cerdà, Seip, arXiv:2103.16186v2, Theorem 1.2 (p. 2).
* Botelho, Miura, RIMS Kôkyûroku 2035, Theorem 2.5 (p. 161).
* Gamelin, Kislyakov, ESI preprint 710, Theorem 2.1 (Milne's theorem, p. 8).
* Izuchi, Izuchi (1984), Theorem 2.1 (p. 136). The conclusion drawn from it in the introduction, that b·N(r_1,…,r_d) annihilates H^∞ for some Blaschke product b, is correct.
* Ahern (1969), pp. 1–2.
* Barrett (1990), Theorem 1 (p. 357).
* Raghupathi (2008), Propositions 4.2.10, 4.2.11 and Corollary 4.2.16.
* Wojtaszczyk (1979), Theorem 4.3 (b) (p. 168), Corollary 4.7, Proposition 1.2.

[I, Theorem 1, Theorem 6, Corollary 2.2, (P)] and [II, Theorem 13, Remark 8.2, Section 6] are quoted correctly and used within their hypotheses. A short search found no earlier version of Lemma 1.1 or Theorem 14; this proves nothing.

## 8. What I did not check

* Wulbert, Illinois J. Math. 13 (1969), Corollary 3 (l. 678): the publisher's page does not admit automatic access. The reference is only a comment.
* The statements of [I] and [II], which were taken as given.
* The rest of Section 3 (Proposition 3.5, Theorem 15 (a), (c), (d), (f), (g)), Sections 4 to 9 and the four supplements. They are not in my part.
