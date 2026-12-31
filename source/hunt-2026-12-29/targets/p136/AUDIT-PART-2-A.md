*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. All findings are carried out in `NOTE-PART-2.md` and `CORRECTIONS.md`. sha256 of the original report: ab5125f047505ff2d84cae467b8d6a6fe13b7438fc07ec338c88381d762e241e.*

# Audit A of `NOTE-PART-2.md`: Theorems 4 and 5 (Sections 7, 8, 9 and the related parts of 11, 12)

Object: the first version of `NOTE-PART-2.md`, 115328 bytes, sha256 `8095373b…42df` (checked), with Part 1 (`NOTE.md`) and the list of corrections to it (`CORRECTIONS.md`). Date: 30 December 2026. "l. n" is line n of the first version. Theorem 6 and Section 10 belong to the other auditor and were not checked here.

## 0. Result

**All lemmas, propositions, theorems and corollaries of my part are VALID.** I re-derived every one line by line. I found no error, no gap, no circular choice of constants and no hidden smallness or genericity assumption. No statement and no proof has to be changed.

**The part as a whole: VALID WITH MINOR FIXES.** The fixes concern only comments and references: one comparison with Bambusi's theorem, one missing sentence on the range in which Theorem 4(a) says something, and the list of the closest known results.

| item | verdict |
|---|---|
| Part 1: (1.1), (1.2), (1.4)–(1.9), (2.2), (2.4), Lemmas 1.1, 2.1, with S-4, S-5, T-5 | VALID, and exactly what is used |
| Lemma 8.1 (i), (ii), and the Remark after it | VALID |
| Lemma 8.2 | VALID |
| Proposition 8.3 | VALID |
| Theorem 4(a), (7.1) and (7.2) | VALID |
| Theorem 4(b) | VALID |
| Corollary 4.1, cases 1, 2, 3 | VALID |
| Lemma 9.1 | VALID |
| (9.5)–(9.12) | VALID |
| Lemma 9.2 | VALID |
| Theorem 5 | VALID |
| Corollary 5.1, "contains Corollary 1.2", the three examples, the Remark in 9.6 | VALID |
| Corollary 5.2 | VALID |
| Corollary 6.1, lower bound only | VALID |
| Comments in Section 7; Sections 11, 12, 13 as far as they concern Theorems 4 and 5 | VALID WITH MINOR FIXES (F1–F3) |

## 1. Findings

**F1 (minor; a true sentence that understates [B]). l. 60, last bracket.** The text says that Theorem 1.1 of [B] applies to the second example, |u_n(0)| ≤ ε(e+|n|)^{−b|n|}, for b > 24, with (2b/3) n log n ≈ log(1/ε). These numbers belong to data *without* the factor ε. In [B] the letter ε is the H¹ norm of the datum itself; call it ε_B. Conditions (1.3) of [B] are ε_B < (ε♯/𝒞(𝒥)⁵)ⁿ with 𝒞(𝒥) = Σ_{i≤n} i² ~ n³/3, and Σ_{k>n} k²|u_k(0)|² ≲ 𝒞(𝒥)²ε_B³. The time (1.5) is exp(ε♯𝒞(𝒥)^{−5}ε_B^{−1/n}).
With the factor ε in the data and ‖u(0)‖₁ comparable to ε, the tail condition is 2b n log n ≥ log(1/ε) up to lower order. Then ε^{−1/n} ≈ n^{2b}, the first condition needs 2b > 15, and the time is exp(n^{2b−15−o(1)}) with n ≈ log(1/ε)/(2b log log(1/ε)). This is exp((log 1/ε)^{1+μ}) with μ > 0 as soon as 2b − 15 > 1, that is **b > 8**.
*Suggested text:* "For Dirichlet conditions Theorem 1.1 of [B] can be applied directly to the second example if b is large, with 𝒥 = {1,…,n}: for b > 8 if ‖u(0)‖₁ is comparable to ε (2b n log n ≈ log(1/ε)), and for b > 24 without this assumption ((2b/3) n log n ≈ log(1/‖u(0)‖₁)). It also gives a time exp((log 1/ε)^{1+μ}) with some μ > 0." The claim of novelty "for small b" is not affected.

**F2 (minor; clarification). After Theorem 4 and in Section 11, item 1.** The words "all times", "every t" can be misread. (7.1) has content only in a window. *Suggested text:* "(7.1) has content for ε^{−3−δ} ≲ |t| ≲ ε^{−4}(log 1/ε)³. For shorter times the trivial bound Cε²(ε²+ε⁴|t|) is better, for longer times the trivial bound Cε² (from ‖u(t)‖₁ ≤ 2ε). In the window (7.1) improves the trivial bounds for all data. The same holds for (7.2) with the exponent 6/7." See Section 5. The times ε^{−4}(log 1/ε)³ and ε^{−4}(log 1/ε)^{6/7} in the introduction (l. 7) are to be read with a small constant factor; item 1 of Section 11 says it correctly.

**F3 (minor; references). Section 12 and Correction S-13 of Part 1.**
(a) S-13 describes both papers of Yu and Li as "all small data under non-resonance conditions on the linear frequencies, which the frequencies n² violate". This is right for arXiv:2610.29307v1 (21 October 2026) only. arXiv:2512.16299v3 (8 July 2026) treats non-local NLS with the frequencies n², without external parameters, by rational normal forms. Its Theorems 1–4 hold for data outside a set of small measure, not for all data. *Corrected text:* "B. Yu, Y. Li, arXiv:2512.16299v3 (non-local NLS without parameters, data outside a set of small measure) and arXiv:2610.29307v1 (all small data under non-resonance conditions on the linear frequencies, which the frequencies n² violate)".
(b) S-13 already names Bambusi–Gérard and Bernier–Camps–Grébert–Wang. The other close results on perturbed integrable equations at and beyond the time 1/(size of the perturbation) should be named too: Huang (arXiv:2610.34601v3), Kuksin (2008), Problem 4.18 of Huang–Kuksin, and the remark of Bernier–Camps on Bourgain–Kaloshin; see Section 6. None of them contains Theorem 4 or Corollary 5.1.

**F4 (optional, editorial; nothing is wrong).**
* Proof of Prop. 8.3: say that κ = 0 contributes nothing to (8.5), and that τ ↦ θ_L(v(τ)) is continuous, because the series converges absolutely and locally uniformly on H¹. One can take C₂ = max(120, 5C₃).
* 9.2 (and (1.8)): X_Λ is not bounded on H¹. What is used is |{Λ,R}| = |Σ n²(v̄_n∂_{v̄_n}R − v_n∂_{v_n}R)| ≤ 2‖v‖₁‖X_R‖₁.
* 9.5: c₂ is reduced once more (c₂ ≤ 1/C₂) after Lemma 9.2. This is not circular: C₂ was fixed in (9.5), and Lemma 9.2 holds for every smaller c₂.
* Section 11, "Not settled", item 1 (l. 682): "by Lemma 8.1 … |q₃| ≥ |q₄| ≳ √|q₁|". Lemma 8.1(i) says this only in its second case. It is also true in the first case, |q₃| ≥ x/8, even with |q₄| ≥ x/48. *Proof:* let b = |q₄|. If q₁, q₂, q₃ have equal signs, then x² ≤ 3b². Otherwise one of them, p, has the sign opposite to the other two, q and q′. Then p = q+q′+s with |s| ≤ 3b and p² = q²+q′²+β with |β| ≤ 2b², hence 2(q+s)(q′+s) = β+s² and |(q+s)(q′+s)| ≤ 5.5b². If b < x/48, both factors are ≥ x/8−x/16 = x/16 in modulus, so b ≥ x/37.6, a contradiction. (Enumeration for |q_i| ≤ 300: 22 161 258 sextuples in this case, no violation; the smallest |q₄|/|q₁| is 11/277.) One sentence of this kind can be added.

## 2. What is used from Part 1

Bracket {G,K} = −iΣ(G_vK_{v̄} − G_{v̄}K_v), v̇ = −i∂_{v̄}H, harmonic κ = Σ(e_{m_i} − e_{n_i}). If f has harmonic κ and G = G(J), then {f,G} = i(κ·∂_JG)f. For κ ⊥ 1 this gives {f,h₀} = −iλ(κ·J)f and {f,Q} = i(κ·J*)f, which is (2.4). Checked:

* (1.1), (1.2): algebra property; the contracted index is fixed by momentum; 2dd′ contractions.
* (1.5) for N = 1: n₀ = 4, h₁ = Z₆, h₂ = Z₈, remainder η⁴R_ε, as stated in 8.1. (1.6) is used at the times 0 and t.
* (1.7) holds for functions that are invariant under the linear flow and C¹ on an open invariant set. Q₁ and Q̃ are such functions, by S-4.
* (1.8), (1.9) between two arbitrary times s, t: the proof uses only ‖v‖₁ ≤ 3 for all times and conserved quantities. This is (8.1).
* (2.2) also holds for the coefficients ρ_κ = κ·J*/κ·J, because |∂_{v̄_l}ρ_κ| = |ρ_κκ_lv_l/κ·J| ≤ C|κ_lv_l|/r.
* Lemma 2.1 with an arbitrary set 𝒥 of s indices: same proof with the integer vectors k|_𝒥, at most s steps, A² = 5K².
* The mass 𝓜(v) is conserved exactly, since Φ commutes with gauge rotations.

## 3. Lemma 8.1

**Own proof of (i).** Let σ_i be the signs, Σσ_i = Σσ_iq_i = Σσ_iq_i² = 0, x = |q₁|, b = |q₃| < x/8. If q₁, q₂ have equal signs, then q₁²+q₂² ≤ 3b² < x², impossible. So the signs are opposite. Put α = q₁−q₂, β = q₁²−q₂². The other four terms have two signs + and two signs −, so |α| ≤ 4b < x/2 and |β| ≤ 2b². No index cancels, so |α| ≥ 1. From 2q₁ = α+β/α we get 2b²/|α| ≥ 2x−|α| > 3x/2, hence |α| < 4b²/(3x) < b/6, and |α| ≥ 1 gives b² > 3x/4. Then b ≤ |α|+3|q₄| gives |q₄| ≥ (5/18)b > (5/18)(3/4)^{1/2}√x = 0.2405…√x. Also |q₂| ≥ x−|α| > x/2.

**(ii).** Opposite signs: p−q ≠ 0 and p²−q² are given, one solution. Equal signs: p+q and p²+q² are given, at most two ordered pairs. With this counting the sums over triples and quadruples are at most 2m_{L/8}^{3/2} and 2m_{L/2}m_{√L/5}. The remaining indices are summed with Σ|v_n| ≤ C. The bound CL^{−3} and the weighted bound C/B follow with m_x ≤ 9x^{−2}. That |κ|₁ = 6 and κ determines the monomial is also correct.

**Remark after the lemma.** Correct. For F = 0 the coefficient of a sextuple without common index is proportional to Σ_j Σ_{i<i′} 1/((n_i−m_j)(n_{i′}−m_j)) = −Σ_j(s−3m_j)/p(m_j), p(y) = Π(y−n_i), s = Σn_i. As p(y)−Π(y−m_j) is a constant c ≠ 0, this equals −(3s−3s)/c = 0.

**Computer enumeration (exact integers).**
* All sextuples without common index and |q_i| ≤ 800: 519 076 602 (up to exchange of the two triples), no violation of (i). 465 164 of them have |q₃| < x/8.
* |q₃| < x/8, |q₃| ≤ 160, x up to 25600: 27 731 428 sextuples, no violation. The smallest |q₄|/√x is 0.470, at (−163,−6,−6 | −162,−19,6).
* Counting, |q| ≤ 40: at most 2 ordered pairs for equal signs, 1 for opposite signs.
* A numerical maximization of Σ_{|q₁|>L}Π|v_{q_i}| on ‖v‖₁ ≤ 3 gives values between 4L^{−3} and 13L^{−3} for L = 8,…,128. The maximizers are the family of the Remark. So the exponent 3 is right.

## 4. Lemma 8.2 and Proposition 8.3

**Lemma 8.2.** κ·J^{(i)} ≠ 0 implies κ ∉ S_i; κ″·J^{(i)} = κ·J^{(i)}; the differences are pairwise orthogonal; 1+144/d² ≤ 180/d² since d ≤ |κ| ≤ 6; Πd_j ≥ 1 (Gram determinant of integer vectors); at most dim ℝ^{[−L,L]} = 2L+1 steps. An exact rational run for L = 2,…,8 (random and almost constant J) confirmed every inequality; at most 2L−3 steps occurred.

**Signs in (8.5).** {Q,h₁^κ} = −i(κ·J*)h₁^κ and {Q₁,h₀} = +iΣ_𝒩ρ_κ(κ·J)h₁^κ = +iΣ_𝒩(κ·J*)h₁^κ. The sum is −iΣ_{κ∉𝒩}(κ·J*)h₁^κ. For κ ∉ 𝒩 with all indices in [−L,L] the alternative of Lemma 8.2 gives κ·J* = 0 exactly; for the other κ ∉ 𝒩, |κ·J*| ≤ 12r. The infinite set 𝒩 causes no problem: 4/7 ≤ ρ_κ ≤ 4 for all κ ∈ 𝒩 at once, because |J−J*| is measured in ℓ²(ℤ), and all sums converge absolutely.

**(8.7), (8.8).** The errors are η³({Q,h₂}+{Q₁,h₁})+η⁴(…) = O(η³/r) with r ≤ 1. Then r²(1+¼+½) = (7/4)r² < (9/4)r² and (√(7/4)+1)r < (5/2)r. The constants are chosen in the order C₃, C₁ = 2√C₃, r₀.

**The factor A^{2L+1} appears once.** A completed step has (5/2)r_i = 5∫_{s_i}^{s_{i+1}}ω exactly, whatever r_i ∈ [r₀, A^{2L+1}r₀] is. Only the last, incomplete step costs (5/2)A^{2L+1}r₀. The boundary terms η|Q₁| of each step are inside the ball of radius (3/2)r_i, so they do not accumulate. There are finitely many steps, since ω is bounded and r_i ≥ r₀.

**Own second derivation of (8.7)** (the step I consider most critical). Let e = J−J*, and let the solution be in 𝒰 on [s,t]. By (1.7), in ℓ²,
J̇ = −iη²Σ_κ κ h₁^κ + O(η³), and d/dτ h₁^κ = −iλη(κ·J)h₁^κ + g_κ with Σ_κ|g_κ| ≤ Cη². Hence
½ d/dτ|e|² = −iη²Σ_κ(κ·J)h₁^κ + iη²Σ_κ(κ·J*)h₁^κ + O(η³).
1. *First sum.* It equals (η/λ) d/dτ Σ_{κ≠0}h₁^κ + O(η³). It is a total derivative of a quantity of size η. This is the part "absorbed by the energy", for all harmonics, high or low, resonant or not.
2. *Second sum, κ ∈ 𝒩.* iη²(κ·J*)h₁^κ = ρ_κ·iη²(κ·J)h₁^κ = −(η/λ) d/dτ(ρ_κh₁^κ) + (η/λ)ρ̇_κh₁^κ + (η/λ)ρ_κg_κ, and |ρ̇_κ| = |ρ_κ κ·J̇/κ·J| ≤ Cη²/r. The errors sum up to O(η³/r).
3. *Second sum, κ ∉ 𝒩.* Zero if all indices are in [−L,L]; otherwise at most 12rη²|h₁^κ|.

Integration gives |e(t)|² ≤ r² + Cη + Cη³(t−s)/r + 24rη²∫θ_L, which is (8.7). This derivation does not use (8.1), Q or Q₁. Both identities were also tested pointwise with 40 digits in the model with modes −7,…,7 (148 harmonics, random coefficients, some κ·J* = 0): the defects are exactly proportional to η³, so all terms of order η² cancel.

## 5. Theorem 4 and Corollary 4.1

**(a).** L ~ δ′log(1/η)/(8 log A) gives A^{2L+1} ≤ η^{−δ′/4}. r₀ = C₁η^{1/2}L^{3/2} makes η³r₀^{−2} = C₁^{−2}η²L^{−3}, the same size as η²θ_L. So the power 3 of the logarithm is exactly what (8.2) gives. *Weighted norm:* the modes |n| > B move with weighted speed Cη²(B^{−1}+η), by the last bound in (8.2). The modes |n| ≤ B cost B^{5/2}|J(t)−J(0)|. B^{5/2}(log)^{−3} = B^{−1} gives B = (log)^{6/7}; the factor (log)^{15/7} in front of η^{(1−δ′)/2} is absorbed by δ′ < δ.

**(b).** r₀ = η^{1/4} gives A^{2L+1}r₀ ≤ η^{1/8} and η³r₀^{−2} = η^{5/2}. (8.11) uses the exact conservation of mass. The bootstrap is correct: D is continuous and nondecreasing with D(0) = 0, and D ≤ 4L^{−5/2}P on [0,t] with t ≤ t₁ implies D ≤ 2L^{−5/2}P. The powers used are θ_L ≤ CL^{−2}P·(L^{−1}S+L^{−1}P^{1/2}) ≤ CL^{−3}PS; 1/2−1/18 = 4/9 > 1/9; 1/8 > 1/9; |ΔΛ| ≤ Cη⁴t₁ ≤ Cη. The passage from L to log(1/ε) uses only that w is nonincreasing.

**Corollary 4.1.** Recomputed: case 1, denominator ≤ Ce^{−c√ℓ}, change ≤ Cε²(ε^{ac}+ε^{2/9}); case 2, ≤ Ce^{−cℓ^{β/2}} and ≤ Ce^{−cℓ^β}; case 3, w(x) ≤ K₀²x^{−2(s−1)}, time ε^{−4}ℓ^{1/2+(s−1)}, change ℓ^{−2(s−1)}. The borderlines 7/2 = 3+1/2 and 19/14 = 6/7+1/2 are right.

**Is Theorem 4(a) stronger than the trivial bound for ALL data?** Yes, but only in a window of times. Without convexity one has for every datum
ε^{−2}|I(t)−I(0)|_{ℓ²} ≤ C min(ε²+ε⁴|t|, 1).
* |t| ≤ ε^{−3−δ}: (7.1) is weaker than this.
* C(δ)ε^{−3−δ} ≤ |t| ≤ c(δ)ε^{−4}(log 1/ε)³: (7.1) is stronger, uniformly for all data of the ball. At |t| ~ ε^{−4} the gain is the full factor (log 1/ε)³.
* |t| ≥ Cε^{−4}(log 1/ε)³: (7.1) says nothing.

For F = 0 there is nothing to prove, since the integrable actions are conserved and differ from |u_n|² by O(ε⁴). The term ε^{1−δ} is nearly the best one can expect: near a resonance κ·J = 0 the actions J oscillate by about √η = ε, and this is what the computations show.

**Consistency with Bourgain–Kaloshin.** For quasi-convex systems with about log(1/ε) degrees of freedom there is no long time stability in general. Theorem 4 does not contradict this: the gain comes only from the decay θ_L ≤ CL^{−3}, which the H¹ norm forces on the high harmonics. The geometric part (Lemma 8.2) can treat only L ≤ c log(1/ε) modes; without the decay of θ_L it would give no gain over ε^{−4}.

## 6. What is new; literature up to 30 December 2026

I found no published result and no preprint which gives, for **all** small H¹ (or analytic) data of the cubic NLS on the circle with a perturbation of higher order, stability of the actions beyond ε^{−4} with a rate. "New, to our knowledge" is justified for Theorem 4, Corollary 4.1 and Corollary 5.1. Corollary 5.2 is of known type, as the text says. What exactly is new, compared with

* **Bourgain–Kaloshin**, J. Funct. Anal. 229 (2005), 1–61, doi:10.1016/j.jfa.2004.09.006. Not openly available, only the abstract read: "absence of 'long-time' stability" for perturbations of size ε "of quasi-convex integrable systems already when the dimension 2d of phase space becomes as large as log 1/ε" (described also in the introduction of A. Bounemoura, arXiv:1006.2296v2, 8 November 2010). This is an instability result for specially built systems, without a stability statement. *New in Theorem 4:* this PDE, with infinitely many modes, is stable for all data for a time longer than the trivial one, by a power of log(1/ε).
* **Bambusi–Grébert**, arXiv:math-ph/0411011v1 (3 November 2004; Duke Math. J. 135 (2006)); **Faou–Grébert**, arXiv:1003.4845v1 (25 March 2010; Anal. PDE 6 (2013)); **Biasco–Massetti–Procesi**, arXiv:1810.06440v1 (15 October 2018); **Yu–Li**, arXiv:2610.29307v1 (21 October 2026) (abstracts; of the last one also Theorem 1.1). All small data and much longer times, but only for non-resonant linear frequencies (external parameters or arithmetic conditions). *New:* the completely resonant frequencies n² without parameters. The price is a much shorter time.
* **Rational normal forms.** Bernier–Faou–Grébert, arXiv:1812.11414v1 (29 December 2018), Theorems 2.1, 2.2; Bernier–Camps–Grébert–Wang, arXiv:2310.16476v2 (9 November 2023), introduction; Yu–Li, arXiv:2512.16299v3 (8 July 2026), Theorems 1–4; abstracts of Bernier–Grébert, arXiv:2006.04397v1 (8 June 2020), Liu–Xiang, arXiv:2307.12652v1 (24 July 2023) and arXiv:2505.01248v1 (2 May 2025), Hu–Zhang, Arch. Ration. Mech. Anal. (2025), doi:10.1007/s00205-025-02109-9. No parameters and times ε^{−M} or longer, but only for generic data, outside an exceptional set. Similar: Bambusi–Maiocchi–Turri, arXiv:1805.10072v1 (25 May 2018), abstract (large probability for the Gibbs measure). *New:* no exceptional set.
* **Bambusi**, preprint mp_arc 98-153 (Theorem 1.1, Corollary 1.4, Remarks 1.3, 1.5, 1.8), and **Pöschel**, Nonlinearity 12 (1999), 1587–1600 (Theorem 1.1, Remark 3). Exponentially long times near finitely many modes; times beyond all powers for data with Σe^{βk^α}|u_k|² < ∞, α > 1. *New:* all H¹ data; Sobolev and Gevrey data and strips of every width; for all entire data one time that is an explicit function of the decay. The quotations of these two papers in the text are correct, except for F1.
* **Kappeler and coauthors.** Grébert–Kappeler, Milan J. Math. 71 (2003), 141–174 (preprint of 13 June 2002), and Berti–Kappeler–Montalto, arXiv:1603.09252v1 (30 March 2016; Astérisque 403 (2018)), abstracts: KAM theorems, many finite dimensional tori persist; nothing on all data. Kappeler–Montalto, arXiv:2009.02721v2 (29 March 2021; Comm. Math. Phys. 385 (2021)), abstract, and as quoted by Huang: data at distance ε from Diophantine finite gap tori of KdV, perturbation of size ε, times of order ε^{−2}. *New:* no torus near the datum is needed.
* **Closest in spirit (F3).** G. Huang, arXiv:2610.34601v3 (17 December 2026), abstract and Sections 1.2, 1.3: KdV with a perturbation of size ε, data near finite gap tori that may be resonant, times T₀/ε, and cε^{−1}log(1/ε) if the distance is ≤ Cε^κ, under an a priori Sobolev bound. Quoted there: S. Kuksin, "Three theorems on perturbed KdV" (2008), Theorem 2 (I_j = 0 for j > n and small L² norm: change of the actions o(1) up to ε^{−1}, "up to ε^{−a} for some a > 1"), and an unpublished draft of Kappeler and Kuksin (2009). D. Bambusi, P. Gérard, arXiv:2312.02833v1 (5 December 2023; Math. Z. 307 (2024)), abstract: Benjamin–Ono near finite gap tori, exponentially long times. *New:* all small data instead of data near finite gap tori, no a priori bound.

**The question for all data was regarded as open or doubtful:** G. Huang, S. Kuksin, arXiv:1309.1597v2 (23 October 2013), Problem 4.18 (perturbed KdV, all smooth data); the introduction of arXiv:2310.16476v2 (a result "valid for any small initial condition" is desirable, the convexity approach is "very tempting", but Bourgain–Kaloshin "is not very optimistic"); Bernier–Camps, doi:10.5802/jep.300 = arXiv:2402.04122v2 (24 June 2025), after Theorem 1.3 (Bourgain–Kaloshin "strongly suggests that such a result should not extend to the infinite dimensional setting"). Theorem 4 is compatible with these remarks, because its gain is only logarithmic for H¹ data.

**Searched:** arXiv (titles and abstracts: Nekhoroshev, rational and Birkhoff normal form, long time stability, perturbed KdV/NLS; author lists of Bambusi, Bernier, Biasco, Grébert, Huang, Kaloshin, Kappeler, Massetti, Procesi), up to 30 December 2026; citation lists in OpenAlex of Bourgain–Kaloshin, Pöschel and Bambusi (for the last one the newest 60 of 115); all titles on Hexagon from September to 30 December 2026 (14 088 titles; the only related ones concern the cubic NLS on the square torus). Zenodo could be searched only in part: two of six queries were answered, without hits, the others were refused (HTTP 429, too many requests). Looked at and not relevant for all data: Bernier–Procesi, arXiv:2610.26044v1 (19 October 2026; invariant tori of full dimension), Feola–Massetti, arXiv:2303.07459v1 (13 March 2023; growth of Sobolev norms, no statement on actions), Yuan–Zhang, Nonlinearity 29 (2016), 603–656, and Yang–Zeng, J. Math. Phys. 66 (2025), 101527 (abstracts; perturbed KdV, averaging and bounds of a norm).
**Not openly available, not read:** Bourgain, J. Anal. Math. 80 (2000), 1–35, and Ergodic Theory Dynam. Systems 24 (2004), 1331–1357 (only the abstract of the second), which according to the papers above concern most data; Bambusi–Nekhoroshev, Acta Appl. Math. (2002), doi:10.1023/a:1013943111479.

## 7. Section 9

**Lemma 9.1.** ⟨{G,G′}⟩ ≤ 2(n₀+1)²⟨G⟩⟨G′⟩ ≤ 8n₀²⟨G⟩⟨G′⟩ for n₀ ≥ 2. a₀ ≤ 2C₁ϖ. The two Lie sums are at most 2(e^{q_j}−1)a_{j−1}, q_j ≤ 32n₀²C₁ϖ = 1/(8n₀), hence a_j ≤ e^{1/2}a₀ ≤ 2a₀ and (9.4). *Domains:* the total loss of radius is at most Cη ≤ 1, B₈ → B₇ → B₅, and ‖(DΦ^{(j)})^{−1}‖ ≤ 1+2 sup‖η^jDX_{χ_j}‖. *Schwarz lemma:* η^jχ_j(w) = ε^{−2}χ_j(εw), so the unscaled map and remainder do not depend on ε. X_{R_un} starts with degree 2n₀+3 and is ≤ Cε_\*η_\* on B_{7ε_\*}. This gives Cη_\*(η/η_\*)^{n₀+1} with η_\* = c₁n₀^{−3}. No constant depends on n₀.

**9.2, 9.3.** n₀ = N+2 ≤ 3N and ηn₀³ ≤ 27ε^{1.9}. (9.7) needs only ηN⁶ ≤ 1. |k·J| ≥ 2Kr−(3/2)Kr = Kr/2 on 𝒰. One denominator contributes (2/(Kr))·K·4 = 8/r to (9.9). For (9.10): 2dd′ contractions, and {g_k,𝔪′} = (2iν/(Kr))g_k²𝔪′ with |ν| ≤ 2d′K gives 4qd′/r; symmetric for q′d. (9.12): 18N²+48N²/r ≤ 66N²/r for r ≤ 1; with h_i, i ≤ N+1: 6N(N+3)+8N(N+3)/r ≤ 56N²/r. All brackets that occur are covered.

**Lemma 9.2.** The classes close: {G(3j,2j−1), G(3i,2i−2)} ⊂ G(3(i+j), 2(i+j)−2), {G(3j,2j−1), G(3i,2i−1)} ⊂ G(3(i+j), 2(i+j)−1), and h_i ∈ G(i+2,0) ⊂ G(3i,2i−2) for i ≥ 1. Harmonics of order j have length ≤ 6j ≤ K. {h₀,χ_j} = Y_j−G_j has the right sign. q_j ≤ 44N a₀/(|λ|r²) ≤ 88C₃c₂/(|λ|N) ≤ 1/(8N). (9.14): e^{1/8}·54/528 = 0.116 < 1/8. ‖X_{Q̃}‖₁ ≤ 36+19/8. In Step 3 only i−j ≥ 1 occurs, and for j = 0 only h_{N+1}, with |κ·J*| ≤ 18(N+3) ≤ 72N.
*Exact computer algebra* (Gaussian rationals, modes 0,…,6, N = 1, 2, 3, random resonant h₁, h₂, h₃, a J* with some κ·J* = 0): {h₀,χ_j} = Y_j−G_j, {Y_j,Q} = 0, the terms of order η⁰,…,η^N of {Q̃,h} vanish at random rational points, order N+1 does not; the numbers of factors and of denominators are exactly the stated ones.

**9.5.** (9.15): 2−1/6−2/3 = 7/6. (9.16): |t|η(η/ϖ)^{N+1} ≤ ε(C₅ε^{1/6})^{N+1} ≤ ε and |t|𝓔/η ≤ (C₂N³)²ε ≤ Cε^{4/5}. r² ≥ 4ε^{2/3} dominates ε^{4/5}, εr, εr². Then |J(t)−J(0)| ≤ (√(5/4)+1)r ≤ 5A^sr₀, and 2Cη ≤ r₀ gives the constant 6. The constants depend on λ, C₀ only, not on N, s, 𝒥, r₀.

**Corollary 5.1.** The tails are at most C e^{−2(L+1)g(L+1)} ≤ Cε^{1/3}; the geometric series uses only g ≥ g₀. 6√5 < 14 and (1−δ)(1+1/(2L)) ≤ 1−δ/2 because L ≥ 1/δ. N ≤ ε^{−1/(6L)} ≤ ε^{−1/30} because L ≥ 5. So ε₀ depends on δ, g₀, K₀, λ, C₀ only, **not on g**. I tried functions g with one large jump just before or just after L; the estimates do not notice it. The deduction of Corollary 1.2, the three examples and the Remark ((7/3)/7 = 1/3) are correct.

**Corollary 5.2.** 1/3−1/30 = 3/10. Correct.

**Sections 11, 12.** Items 1–3 of "Settled", item 1 of "Not settled" and the statements on Theorems 4 and 5 in Section 12 say no more than what is proved, with the fixes F2, F3. The lower bound e^a/(3√5) ≤ M_c(a) follows from Corollary 1.1 and the trivial M_c(a) ≥ 4.

## 8. Numerical sanity checks; no proof

1. *Resonant model* v̇ = −i∂_{v̄}(h₀+ηh₁) with all resonant sextuples in |n| ≤ 8 (240 harmonics) and |n| ≤ 12 (964), coefficients of modulus 1 with random phases, η = 0.01, 0.003, 0.001, times up to 30ε^{−4}, 48 runs, relative energy error ≤ 3·10^{−13}. For totally resonant or nearly resonant data sup|J(t)−J(0)| first grows linearly like the trivial bound, then it saturates at (0.12–0.27)√η. For generic H¹ data it stays below 6·10^{−5}.
2. *Full equation* iu_t = −u_xx+λ|u|²u+μ|u|⁴u+ν|u|⁶u (32 points, splitting of order 6), ε = 0.3, 0.2, 0.1, λ = ±1. For F = 0 the ℓ² change is 7.9·10^{−3}ε⁴ from the beginning on, the expected distance between |u_n|² and the integrable actions. For μ = 5 it first grows linearly and then saturates at (0.02–0.16)ε³ for times up to 30ε^{−4} (ε = 0.1) and 100ε^{−4} (ε = 0.2, 0.3).

Both agree with (7.1). They also show that ε^{1−δ} cannot be replaced by something much smaller than ε. The logarithm cannot be seen in such computations.

## 9. Attempts to break the statements

F = 0; one single mode of high frequency; L = 1 in Lemma 8.2 (no sextuple in [−1,1], then J* = J, r = r₀ and (8.3) is the trivial bound); exactly resonant J with many zero modes; an almost constant J; data supported on finitely many modes in Theorem 4(b) (time ε^{−4−1/9}(log)^{1/2}, consistent with the known theorems); mass concentrated just beyond L/8; negative times (complex conjugation gives a Hamiltonian of the same class); 𝒥 with one element or with very high modes in Theorem 5; g with jumps. No contradiction was found.

## 10. Limits of this audit

* Not checked: Section 10, Theorem 6, the upper bound in Corollary 6.1, Theorem 3 of Part 1.
* The theorems of [B] and [P] were checked as quotations, not re-proved. No proof in my part uses them.
* Bourgain–Kaloshin and the two papers of Bourgain are known to me only through abstracts or bibliographic data.
* The programs of earlier readers were opened only after all verdicts had been written down. They agree with my results. For example, both enumerations give 56 139 912 sextuples for |q| ≤ 400, and one of the programs also shows the threshold b = 8 of F1. The reports of these readers were not seen.

## 11. Programs

In `checks/part-2-audit-a`: `enum81.cpp`, `enum81b.cpp`, `enum81c.cpp`, `count82.py`, `theta82.cpp` (Lemma 8.1 and F4), `lemma82.py` (Lemma 8.2), `ident87.py` ((8.5) and the second derivation), `alg94.py` (Section 9.4), `orbit.cpp`, `nls.cpp` (numerics).
