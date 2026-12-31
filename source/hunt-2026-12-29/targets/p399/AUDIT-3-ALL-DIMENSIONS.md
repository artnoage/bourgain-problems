*Written by an independent AI agent (Grok Bot using Grok Build) about Sections 2 to 4 of `NOTE-ALL-DIMENSIONS-2.md`. All its corrections are carried out in the paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-manifolds.pdf`. No human has checked the proof or this report. sha256 of the original report: 30136925659bd64c005c65d5f7d1d6d2fcf3bbf6eacfb6839129a6aed6ac0ab4; only names of files are changed here.*

# Audit of NOTE-ALL-DIMENSIONS-2.md, Sections 2, 3 and 4

30 December 2026. Object: `NOTE-ALL-DIMENSIONS-2.md`, 68360 bytes, sha256 ad3c82ec239fb999a646ee9ff48780e0a7e6aea6e4e7f33cd3235113882da182 (checked). Theorem I^d is taken as given. Proposition 1.1 and Lemmas 1.4, 1.5 are the other referee's; I use them as stated. I re-derived them and Section 5 only to check the interfaces, and found no error there either.

## 1. Verdict

* **Sections 2, 3, 4** (Lemmas 2.1–2.6, Proposition 3.1, the reduction in §4.1, Lemma 4.2, Proposition 4.3 = Theorem II^d, Lemma 4.4): **VALID**.
* **Theorems A and B**, given Theorem I^d and the other referee's part: **VALID**.

I found no gap, no wrong estimate and no circular choice of constants. The six remarks in part 2 are about hypotheses that hold but are not written down, and one historical sentence. None of them changes a statement or a constant.

## 2. Findings

Seriousness: all six are cosmetic. In each case the property that is needed holds; only a word or a line is missing.

1. **§4.3, the two applications of Proposition 3.1.** Four hypotheses hold but are not checked in the text: t_minM ≥ K₀; 𝒵⊂B(0,3/(2c_χ)); x₀,y₀∈B(0,R₀+1); s ≤ 1/C₅₃ in Lemma 4.4. *Text to add:* "In (i), t_minM=2^{m+C₅₁}→∞ and 𝒵⊂Λ(h^ρ)⊂B(0,R₀+1)⊂B(0,3/(2c_χ)), since 1/c_χ ≥ R₀+2. In (ii), t_minM=2^{j₀} ≥ 2^{(1−ρ)n}→∞, so n must be large depending on ρ (C may depend on ρ); |Ξ_B|=1/|x₀−y_B| ≤ 4/(3c_χ), so 𝒵⊂B(0,3/(2c_χ)) for small h; and all scales used are ≤2^{−j₀} ≤ 1/C₅₃. The centres x₀,y₀ lie in B(0,R₀+1) because A meets X and B meets X_f."
2. **Proposition 3.1, parameters.** C₃₅ is fixed before ε and L, although it depends on the bounds B_α of the derivatives of η_iψ₂. This is correct only because these bounds are uniform in L ≥ 1. *Text to add:* "The B_α are independent of L ≥ 1, so C₃₅ does not depend on ε, L, R."
3. **Proposition 3.1, "Let X₁⊂R^d be a set".** X₁ has to be measurable. *Text:* "Let X₁⊂R^d be a Borel set". In §4 this is the case.
4. **Lemma 2.4, choice of C₃₃.** Lemma 2.3 is used with n=n_T and needs n_T ≥ 1. *Text to add after "ϱ large":* "in particular c₂₅r_*ν₁C₃₃ ≥ 1, so n_T ≥ 1".
5. **Lemma 2.1(c).** The hypothesis "b real" is not used and can be deleted. What is used, in Section 3, is that η̃ is real: ⟨η̃²(D)g,ω⁺g⟩=⟨η̃(D)g,η̃(D)(ω⁺g)⟩.
6. **§0, "Range of δ".** For δ=d/2 a gap was known: Dyatlov and Zahl attribute it, in their introduction, to Naud (d=1) and Stoyanov (higher dimension), by Dolgopyat's method. *Text to add:* "For δ=d/2 a gap was known by Dolgopyat's method (see the introduction of [DZ]), and for Zariski dense groups the exponent d/2−δ+ε(Γ) of Backus–Leng–Tao is positive also for δ slightly above d/2. In general the new range is δ>d/2."

## 3. What was re-derived, and the decisive points

I re-derived every inequality twice and read the text a third time before writing this report. The letters (a)–(e) refer to the points in the instructions.

**(0.1), (0.2).** 𝒩_S={cos φ·g₁+2 sin φ⟨ξ−z_S,ν⟩} and g_S²=g₁²+4|ξ_N|². Both bounds in (0.1) hold for every dimension p=1,…,d−1 and for planes.

**Lemmas 2.1–2.3.** Correct (for example 4m>d+2 and 2m>3 in Lemma 2.1).

**(a) Lemma 2.4 (the critical step).**
* *Order of constants.* c₂₅, C_γ, c₂₇, D_\*, N₅=N(D_\*+4), q₁ do not depend on ν₁. Then ν₁ is chosen by (2.4), then δ=c₂₇²ν₁, then C₃₃. This is essential, and it is possible only because γ₀ in Lemma 1.5 does not depend on H/ϱ.
* *Kernel supports.* m_loc has kernel radius σ=δr/8, and N′/σ ≤ 80c₂₅ϱ/c₂₇² gives (2.5) with D_* independent of ν₁. The product of the F_S^p has kernel radius ≤N₅q₁(10c₂₅rν₁/Θ+2/ϱ); by (2.4) the first term is at most half of δr/8. So m^∨ lives in B(0,δr/4).
* *Size.* |F_S| ≤ 1 because of φ̂^{q₁}; F_S(ξ₀)=1; |F_S| ≤ 16ν₁/κ₀ on S^{(2H)}; F_S is even around ξ₀, so F_S^p=1−O(1/ϱ) on B(ξ₀,2), although p is of order ϱ. (2.7) and the estimate of m̃ by Landau–Kolmogorov are correct.
* *Kovrijkine on lines.* The set E lies in a slab of width 4δr+4δ²r ≤ 5δr. The spectrum of wv stays in 𝖸_rem(9+c₁₁H/8), which is disjoint from Ω for large ϱ. A segment that misses B(ξ₀,(D_\*+1)ϱ) lies in Ω. For every other segment, of any direction, Lemma 1.5 applies to λ^{-1}I, H/λ, ϱ/λ, and all its hypotheses hold (length ≤1, position in B(0,3/c_χ), H ≤ ϱ ≤ λ), since 𝖸_rem⊂λΛ\*.
* *Balance.* The cost is 5C_γδrℓ=5C_γC₁₈c₂₇√δ·rH ≤ (c_dc₂₅/8)√δ·rH, the gain is c_dc₂₅√δ·rH−1. Both are of order ν₁^{3/2}rϱ; their ratio is controlled by c₂₇ alone. The error 4^{n_T}2^{−N′/2}=2^{−3n_T} is exponentially small in ϱ.

**(b) Lemma 2.5.** J, C₃₈, c₃₉ depend on Γ, c_χ, κ₀, r_* only, not on ε. The smallest scale ϱ₁ belongs to the largest ball, so the error e^{−c₃₂ϱ_j} beats the amplification e^{C₃₁(ϱ₁+…+ϱ_{j−1})} as soon as C₃₈ ≥ 4C₃₁/c₃₂. The multiplier a does not depend on y. The right-hand side of (2.9) still contains p_{ξ₀}(D)u, so it is localised near ξ₀.

**(b) Lemma 2.6.** This localisation allows the ℓ²-sum over all good frequencies: Σ_Ξ|p_{ξ₀}|² ≤ C(r_\*). The radii ϱ_j may depend on ξ₀, because only A, ε, J and the symbol bounds enter. The overlap constants depend on r_\*, not on ε or R. N₂=d+2 is sufficient for the sum over Q.

**(c) Proposition 3.1.**
* *Good levels.* The double count gives (w+1)(αn′−j_*−w) ≤ (w+1)#good+J′n′, hence at least αn′/4 good levels for each point.
* *Transfer from ζ to supp η_i.* L=κϱ_**/4 costs at most a quarter of κϱ, so (2.2) holds with κ₀=κ/4 at every point of supp η_i.
* *One step.* With e^{c′η²}=1+c′η̃² the step is an identity plus one commutator of size L^{-1}. The term c′A²‖1_{U_i}g‖\_ω² is absorbed by c₃₆‖1_{U_i}g‖_ω² from the weights. What remains is (1+C₄₀c′(C₃₅ε²+L^{-2})).
* *Many scales.* With g_i=W_i^{1/2}(D)f one has e^{c′η_i²}g_i=g_{i+1}, so the product over the levels is an exact telescoping; no regularity of W_i is used. The gain per level (c′α/2 on average) and the losses are both proportional to c′. So ε and L are chosen from α, and c′ may be chosen last, after A. The constants do not depend on n′, M or the model set.

**(d) §4.1.** The powers of 1+|z|² and of |γ′| are unimodular factors, as claimed. Finitely many γ suffice. Theorem 4.1 with ρ=ρ₀ gives the condition of Dyatlov–Zahl with any ρ′∈(ρ₀,1), for all C₁ and χ₀.

**(d) Lemma 4.2.** Correct; d+1 integrations by parts and s₀=d+1 suffice in dimension d.

**(d) Proposition 4.3.** The quadratic remainders are harmless since Tb²<4 in (i) and Ta²<4 in (ii).
* *(i)* X₁ is the image of full cells of side a, and t_min ≥ 2^{C₅₁−1}a, so (G2) gives porosity with constant ν₀/2. At most C₅₁ scales are lost, and n′ ≥ 3n/8−C ≥ n/4 for ρ ≥ 7/8.
* *(ii)* 1/(aM) ≤ πb gives bounded overlap of the balls B(Ξ_B,1/(aM)), and t_min ≥ 2^{C₅₀}h^ρ gives the porosity of X. The number of lost scales is C(κ₂,Γ).
* The adjoint argument gives the other two operators. β_II depends on Γ, κ₂, α only, not on ρ.

**(d) Lemma 4.4.** Correct for spheres of every dimension p ≥ 1 and for planes. A scale s that is κ₂-non-spherical at y for Λ gives the scale s′=2^{C₅₂}s, which is 2κ-non-spherical at μ(y) for μ(Λ). The point is that a sphere of radius <s near y has an image of radius ≤5s′/8<s′, so it does not count at the scale s′. L₀, C₅₂, C₅₃ do not depend on x₀.

**Order of all constants.** Γ,c_χ → N(·),ν₀,L₁,c₁₁,C₁₈,γ₀ → (with κ₀,r_\*) c₂₅,C_γ,c₂₇,D_\*,N₅,q₁ → ν₁ → δ → C₃₁,c₃₂,C₃₃,c₃₄ → J,C₃₈,c₃₉,C₃₅ → ε → ϱ_\*\*,L → w → R → A → c′ → K₀,β₀; in §4: κ₂,α → κ=κ₂/C₅₃ → β_II → n large (depending on ρ,χ). No arrow points backwards.

**(e) Uniformity for d ≥ 3.** The dimension p of the spheres enters only through (0.1), (0.2) and Lemma 4.4. For a circle in R³, the zero set of the chosen g is a 2-sphere or plane through the circle. By (0.1) its distance from ξ₀ is at least one third of the distance of the circle. F_S is small near all of it, which is more than needed. On lines, {g_S<C₀H} is controlled by g₁ alone, for every p.

## 4. Attempts to break the statements

All failed. The computations are sanity checks, not proofs (scripts in the folder `checks`, names that begin with `alldim-audit3-`).

1. *"Too good to be true".* If the holes are dropped, the three-circles theorem still gives an enlargement inequality for spectra in a ball B(ξ₀,Dϱ). But its amplification exponent is then larger than the exponent of the localisation error, by a factor ≥2, for every choice of D and of the kernel radius. So the argument cannot be closed without holes, as it must be, since the uncertainty principle is false there.
2. *Λ′ with a straight line, X₁ a strip orthogonal to it* (the standard counterexample in d ≥ 2). For Λ′=m_{x₀}(Λ), x₀ on a circle in Λ, the norm is 1.000 for all points at every size N, as it must be. For the points with at least k non-spherical scales (κ=1/4), at N=2048, it is about 1, 0.79, 0.59, 0.47, 0.37 for k=3,…,7. (k=3 is the trivial number for a point at distance s₀ from the line.) For fixed k it does not grow with N (k=4: 0.86, 0.76, 0.78, 0.77, 0.79 for N=128,…,2048). So one sees a gain per good scale of the point and no loss from the other scales, which is the mechanism of Proposition 3.1.
3. *Many large spheres near one point*, for example parallel lines at the heights 2^{−k}. Then #𝒦 is unbounded, the product of the multipliers no longer fits the budget, and the proof fails. (G1) excludes this at every scale. So Proposition 1.1(i) is used in an essential way.
4. *Spheres of small radius.* Points near a sphere of radius ρ_S are spherical only at scales ≤ρ_S; at larger scales the sphere looks like a point, and the count of good levels agrees with this. The edge case is a sphere through ξ₀ of radius just below ϱ, which is not removed at the scale ϱ. For u=J_k(2πρ_S|x|)e^{ikθ} the amplification that (2.3) needs is e^{O(ν₁^{3/2})rϱ} as long as the outer norm is not already below the error term; the lemma allows a constant C₃₁ of order ν₁r.
5. *Edge of the class:* points exactly at distance κs from a large sphere, chains of spheres of decreasing radius, good scales all at one end of the range. All are covered by the count of good levels.
6. *Holes on segments* on a concrete reflection group in H³ whose limit set contains infinitely many circles: the smallest proportion found was 0.57, 0.66, 0.75 for H/ϱ=1/8, 1/32, 1/128, tangential segments included. It does not deteriorate.
7. *Tree model of Section 3* with holes only at point-dependent levels, in four orderings, N ≤ 4⁹: decay in every ordering.
8. *The nonlinear operator* for the same group (dimension about 1.4): X=Λ(h), ‖1_X𝖡1_X‖=0.82, 0.81, 0.77, 0.71, 0.69, 0.65, 0.59, 0.54 for h=2^{−3},…,2^{−10}. Without the cut-offs the norm does not decay.

## 5. Second derivation for the critical steps

Written before I read the d=2 text. Full version: `SECOND-DERIVATION.md`.

**A. The multiplier budget in Lemma 2.4.** Removing a sphere by a factor 2^{−N′}, N′\~c₂₅rν₁ϱ, costs naively a kernel radius N′/ϱ~ν₁r, which is exactly the order of the budget δr/8. Only a gain that tends to infinity as ν₁→0 can decide.

*Flat case, with another multiplier.* Let P be a plane, D=dist(ξ₀,P) ≥ κ₀ϱ, q its nearest point, ν=(ξ₀−q)/D, and s_P(ξ)=sin²(π⟨ξ−q,ν⟩/(2D)). Then s_P(D) is a combination of three translations by 0 and ±ν/(2D); s_P(ξ₀)=1; 0 ≤ s_P ≤ 1; s_P ≥ 1−(π/(κ₀ϱ))² on B(ξ₀,2); and s_P ≤ (πν₁/κ₀)² on P^{(2H)}. So the power N′/(2log₂(κ₀/(πν₁))) suffices. For N planes the kernel radius is at most 5Nc₂₅rν₁/(2κ₀log₂(κ₀/(πν₁)))+N/(2κ₀ϱ). This fits the budget once log₂(κ₀/(πν₁)) ≥ 40Nc₂₅/(κ₀c₂₇²), a condition of the same form as (2.4). For curved spheres one flat multiplier per cap would cost a power of 1/ν₁; the quadratic g treats all caps at once.

*The logarithm is the true order.* Let f be entire with |f(z)| ≤ e^{2πσ|Im z|}, |f(0)| ≥ 1/2, and |f| ≤ 2^{−N′} on an interval J⊂[−ϱ,ϱ] of length 4ν₁ϱ. In the disc of radius 4ϱ, J has harmonic measure ≥log 4/log(8/ν₁) at 0. The two-constants theorem gives N′ ≤ C(1+σϱ)log(8/ν₁). So for multipliers with these properties a condition of the form (2.4) is also necessary, and the multiplier of the text has the optimal order in ν₁.

**B. Proposition 3.1 for flat X₁, by a different proof.** Let X₁={|x₁| ≤ t_min/4}. By Plancherel in the other variables and Schur's test, the proposition for this X₁ is equivalent, up to constants, to the following statement, in every dimension d and with all spheres present:

*Let s_j=2^js₀, let J⊂B(0,2/c_χ) be a segment of length s_{n′} ≤ 1/K₀, and E the set of ζ∈J with dist(ζ,Λ′) ≤ s₀ and at least αn′ κ-non-spherical scales. Then |E| ≤ C2^{−cn′}|J|.*

*Proof.*
1. If s is non-spherical at ζ, (G3) with L₂=1/κ at the scale κs shows that the interval of length as around ζ, a=L₁κ+1, contains a hole, that is an interval of length between bs and 2bs, b=c₁₁κ/2, whose points have distance ≥bs from Λ′. (Otherwise some S has ρ_S ≥ s and dist(ζ,S) ≤ κs/8.)
2. Fix w∈N (chosen in 4). For each r, keep the levels j≡r mod w with 2^jb>1 (then the holes contain no points of Λ′(s₀)) and call them j₁<j₂<…. Each ζ∈E has at least αn′/w non-spherical levels in some class r. Let u_k=1_{dist(·,Λ′) ≤ s₀}·2^{τ#{i ≤ k: s_{j_i} non-spherical}}, and let U_k be the supremum of the averages of u_k over intervals I⊂J̃ of length ≥Ks_{j_k}, where J̃⊃J is the segment with the same midpoint and length K|J| (contained in B(0,3/c_χ) for K₀ ≥ Kc_χ). So J̃ is admissible for every k, and U₀ ≤ 1.
3. Let I be such an interval. Choose a maximal disjoint family of the intervals from step 1 (scale s_{j_k}) in I, with holes H_i. The holes give ∫_Iu_{k−1} ≤ U_{k−1}((1+2^{−w})|I|−½Σ|H_i|) if 2^w ≥ 2K/b (pieces between the holes that are shorter than Ks_{j_{k−1}} are enlarged to this length). The non-spherical points of I contribute at most U_{k−1}((3a/b)Σ|H_i|+(2a/K)|I|) to ∫_Iu_{k−1}, by maximality of the family.
4. If (2^τ−1)·3a/b ≤ ½, then U_k ≤ (1+2^{−w}+2τa/K)U_{k−1}. With K=16a/α and 2^{−w} ≤ τα/8 this gives U_k ≤ (1+τα/4)U_{k−1}. So for each r the points of E in question have measure ≤2^{−τ(αn′/w−C)}·K|J|(1+τα/4)^{n′/w+1} ≤ C2^{−ταn′/(2w)}|J|, since log₂(1+τα/4)<τα/2. Sum over r. ∎

This confirms the conclusion of Proposition 3.1 for a full family of X₁ without multipliers and without Kovrijkine's theorem. It has the same bookkeeping: weights that count the good levels of the point, and gain and loss proportional to the same small exponent.

## 6. Interfaces

* (G1) is used at a point of Λ′∩K_χ and at a scale ≤1; (G2) for centres in B(0,3/c_χ) and radii ≤1; (G3) only inside Lemma 1.5; Lemma 1.5 as stated. All in the stated form.
* The quotations of Kovrijkine's theorem and of the Chebyshev lemma agree with arXiv:2612.35433v1, and (QA) agrees with Definition 1.1 and Theorem 3 of arXiv:1504.06589v3.
* Theorem I^d is quoted exactly as in `v1/NOTE-ALL-DIMENSIONS-1.md`. It is applied with W=ε₁, ν=1 and with ε₂ as the proportion of exceptional scales. This is allowed: with α=ε₂/2 as in §5 the number of exceptional scales is ≤αn+2j₀ ≤ ε₂n for large n.
* *Comparison with `NOTE-3-MANIFOLDS.md` (d=2), read after I had formed my opinion:* same mechanism and same order of constants. The changes made for d ≥ 3 (maximum over 𝒩_S, Lemma 1.5 by a measure argument instead of non-tangency, exponents d+1 and d+2, number of directions, conditions in Lemma 4.4) are correct.

## 7. Earlier or simultaneous results

I know of none for limit sets that contain round spheres and δ>d/2 in general (arXiv searched on 30 December 2026). Tao (arXiv:2403.19550v2, appendix) states the case with a round circle as open. Nearest results: Cohen, arXiv:2305.05022, and Badalucco–Franchi, arXiv:2612.35433v1 (line-porous sets). Known to me from the abstract only: Backus–Leng–Tao, arXiv:2302.11708 (Zariski dense groups, exponent d/2−δ+ε); Jin–Zhang–Zhang, arXiv:2601.19663v1 (quasi-Fuchsian groups); Li–Zhang, arXiv:2612.01951v1 (discrete Cantor sets in every dimension; the obstruction is a pair of orthogonal affine subspaces). For d=2 there are the texts of the same project.

## 8. Limits of this audit

I did not check Theorem I^d. My reading of Sections 0, 1 and 5 is a cross-check, not a second full report. I read Section 5.2 (Corollary C) only once. The theorems of Ratner, Kovrijkine and Dyatlov–Zahl are taken from the literature. The numerical tests use one group and moderate scales; they prove nothing.
