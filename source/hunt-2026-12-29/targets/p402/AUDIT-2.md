*Written by an independent AI agent (Grok Bot using Grok Build) about the original file of `NOTE.md` (hash below), mainly about Theorems 1, 2, 4, 5, the upper bound in Theorem 3, the meaning of the results and the credits. Its corrections in Sections 4 and 6 are carried out in the present `NOTE.md`. No human has checked the proof or this report.*

# P402, referee audit B

Text audited: `RESULT.md`, version 1, sha256 `954a65854a0a8216b58a3468391040f32f5478b03ca36cc5c330f1df26db4e2c`.
Date of the audit: 30 December 2026.
My part: Theorems 1, 2, 4, 5, the upper bound and the bounds for α in Theorem 3, the consequence for κ_*(δ) (proofs in Sections 0, 1, 6, 9); the comparison with Bourgain–Dyatlov and all statements about the literature (Sections 0, 10, 11).
Line numbers refer to `RESULT.md`. "RESULT" means the audited text.

## 1. Verdicts

| Statement | Verdict |
|---|---|
| Theorem 1 | **VALID** |
| Theorem 2 (a), (b), with the consequence for κ_*(δ) in H³ | **VALID** |
| Theorem 3, upper bound min{κ,1} ≤ α, and max(0,δ−1) ≤ α ≤ δ | **VALID** |
| Theorem 4 | **VALID** |
| Theorem 5 | **VALID** |

I found no gap. The proofs need only cosmetic additions (Section 3).

The lower half of the dichotomy, κ_*(δ) ≥ c(1)(δ−1) for δ>1, uses the lower bound of Theorem 3 (Sections 2–5 of RESULT), which belongs to the other referee. I re-derived Sections 2–5 as well and found no error. The only external input there is He–de Saxcé, Theorem 2.1, which is quoted correctly. After my part was finished I also read the proof of Theorem 6 (Sections 7 and 8) once, line by line, and found no error. This is not a verdict and does not replace the other report (see Section 10).

Everything that depends on Theorem 6 is stated below under the condition "if Theorem 6 is correct".

**Sections 10 and 11 need real corrections of wording and credit** (Section 4). None of them affects a proof. The most important ones:

1. *Simultaneous work.* Three papers by P. Wu and Q. Peng appeared on Zenodo on 27–29 December 2026. If they are correct, one of them contains in substance the critical case δ_Γ=1 (and slightly above) of Theorem 6, and another one gives an improved gap for every non-elementary Γ without Zariski density, but not uniformly in δ. They must be cited (L1–L3).
2. *An open problem that RESULT answers in part, without mentioning it.* Z. Tao (arXiv:2403.19550v2, February 2026) states as an open problem whether convex cocompact hyperbolic manifolds whose limit set contains a round circle have an essential spectral gap. Theorem 6(b), if correct, answers this in H³ for δ_Γ slightly above 1 (L4).
3. *The example behind Theorem 4 for d=2 is already in Bourgain–Dyatlov* (phase Im(zw)). RESULT credits only Backus–Leng–Tao (L5).
4. *The sentence on Baker–Khalil–Sahlsten claims more than Theorem 5 proves* (L6).

## 2. What was checked

Four passes, line by line, over Sections 0, 1, 6, 9; one full pass over Sections 2–5 and one over Sections 7–8. Answers to the points of the task:

**(a) Section 6.**
- Test function: a multiple of a Fejér kernel is ≥ 0, integrable, ≥ 1 on [−1,1], and has a continuous Fourier transform supported in [−1,1]. Correct.
- |∇l|²=|x−a|²/R²=1+2l/R ≥ 1/2 for |l| ≤ R/4, and dist(x,S)<r ≤ R gives |l| ≤ r(1+r/2R) ≤ 3r/2. Correct.
- Uniformity in the radius: for circles of radius R ≥ R₁ meeting a fixed neighbourhood of Λ, the function l has |l|, |∇l| ≤ C and |D²l| ≤ C/R₁, and one function G works for all of them. So one constant C serves all these circles. Circles away from Λ are trivial for small ρ.
- (6.1) gives r^κ for κ<1, r·log(1/r) for κ=1, r for κ>1. The logarithm is harmless because κ(Γ), α(Γ) are suprema.
- The definition of κ(Γ) is applied only to the pairs (φ,g)=(±l,G∘l). So all negative results remain true even if C may depend on φ and g individually. If S is a hyperplane, l is linear, so in Theorem 2(a) already the plain Fourier transform μ̂ has no better power decay.

**(b) Lemma 14.**
- (i) Normal form, ping-pong, freeness, trivial stabiliser of ∞: correct. The compact-core argument (a), (b), (c) is complete. It uses about G only that (H^{d+1}∪Ω(G))/G is compact, that Λ_G ⊂ int Δ, and that ∞ has trivial stabiliser. So it covers cocompact lattices acting on H^d ⊂ H^{d+1}, groups preserving a hyperplane, orientation-reversing elements, and G={1} with N ≥ 3.
- (ii) C_D depends only on G, D, x_*, because all points q_w lie in D; it does not depend on W or t. Strict increase follows from S_G(σ)→∞ as σ↓δ_G. Correct.
- (iii) The chain-rule comparison is uniform over all g∈G because |g′| ≤ 1 on D∪{x_*}. Correct. (iv) Correct, also for G={1}.

**(c) Section 9.3, Lemmas 15 and 16, orientation.**
- 𝓦_u ⊂ B(0,4); the balls are disjoint exactly for sin u<√3/2; the limits 0 and 1 of the exponent are proved correctly (Fatou for S(1)→∞, weak limits of the Patterson–Sullivan measures for the exponent).
- 𝓖_{p,M,t}: the bracket grows like M^{p−2σ}. Correct. Lemma 15: −1 lies outside the three balls. Correct.
- Lemma 16: dim 𝒱(G) drops in each step, so at most d+2 steps; the intermediate value argument works also for δ=1.
- Γ⁺ is generated by s_j=ι₁ι_j with 2N−2 pairwise disjoint closed balls B_j, ι₁(B_j). This is a classical Schottky group in the sense of Li–Naud–Pan.

**(d) Theorem 2.** (a) and (b) follow as stated. The Zariski density argument for d=2 is correct (su(2) and sl₂(R) are maximal in the real Lie algebra sl₂(C)). In (b), S^{d−1} is the only (d−1)-sphere containing Λ_G, because two different (d−1)-spheres meet in at most a (d−2)-sphere. The consequence for κ_*(δ) follows.

**(e) Theorems 4, 5.** Φ=0 on V×V, |Φ| ≤ h on X×X for small c₀, the powers of h are correct. In Section 9.6 the dimensions add up, 2(p+1)+(d−1−2p)=d+1, and p ≥ 1 for d ≥ 3 (d=3: p=1); |x−y|²=2 on K₁×K₂; |w′(x)| ≤ Cϵ²λ_g holds also when ω_i^{-1}(x)=∞; δ_G ≤ σ<δ. The lower bound for the norm holds for all ρ∈(0,1) and C₁ ≥ 1, so it excludes every exponent β>d/2−δ′ in the sense of [DZ, Def. 1.1]. The remark for d=2 is correct.

**Section 1.** (Q1), (Q3), (Q4) agree with the sources; the derivation of Q2 is correct.

## 3. Mathematical remarks (all minor or cosmetic)

**M1. Independence of the normalisation** (lines 9–13; used in Section 9.4). *Cosmetic.* κ(Γ) and α(Γ) are defined after a choice of coordinates. Add: "They do not depend on this choice. If h is a Möbius map with h(Λ) ⊂ R^d, then |h′| is bounded from above and below near Λ, the measure of hΓh^{-1} is h_*(|h′|^δμ), the map (φ,g)↦(φ∘h,(g∘h)|h′|^δ) preserves the admissible pairs up to constants, and circles of radius ≥ R₁ near h(Λ) correspond to circles of radius ≥ c(R₁) near Λ."

**M2. "This is the form in which decay is stated by [BD], [LNP]"** (line 11). *Cosmetic.* [BD] bound |φ′| from below on Λ, [LNP] on U, RESULT on supp g. The exponents are the same: in one direction multiply g by a cutoff equal to 1 on Λ; in the other use a fine partition of unity and replace φ outside a small ball by its linear Taylor polynomial. One sentence is enough.

**M3. The minimum with 1 is superfluous for d=2** (lines 21–25). *Cosmetic.* One always has κ(Γ) ≤ δ_Γ/2: with φ linear and g=1 near Λ one gets |μ̂(ξ)| ≤ C|ξ|^{-κ}, so μ has finite s-energy for s<2κ and δ_Γ=dim_H Λ ≥ 2κ. For d=2 Theorem 3 therefore reads c(δ₀)α(Γ) ≤ κ(Γ) ≤ min{α(Γ),δ_Γ/2}.

**M4. The dependence of ε on δ₀ in Theorem 6 is necessary** (lines 15, 424). *Optional remark.* [DZ, Section 5.1, (5.5)] shows that the FUP exponent never exceeds (n−1)/2−δ/2. So ε ≤ δ_Γ/2 for every Γ, and since δ_Γ can be any number in (0,1), ε(δ₀) ≤ δ₀/2.

**M5. The groups in Theorem 2(b) contain a reflection** (lines 29, 389). *Minor.* For statements about manifolds pass to index 2. For d=2 and G torsion-free cocompact Fuchsian, Γ_t⁺=G∗ιGι is torsion-free and orientation preserving with the same exponent, and its limit set contains a round circle but is not contained in one. These are explicit examples for the last sentence of line 19 and for L4.

**M6. Zariski density for d ≥ 3** (lines 28, 33, 35). *Useful addition.* The groups in Theorems 2, 4, 5 (in 2(b): their orientation-preserving subgroups) are Zariski dense in Isom⁺(H^{d+1}) for every d, not only for d=2. Reason: a finite index subgroup acts irreducibly on R^{d+1,1}, since an invariant subspace would put Λ into a proper round sphere or give a fixed point at infinity; and "there are no proper connected subgroups of SO₀(1,n) that act irreducibly on R^{1,n}" (Di Scala–Leistner, [arXiv:0806.2586v1](https://arxiv.org/abs/0806.2586), p. 1, with reference to Di Scala–Olmos). This matters because [BKS], Khalil and Backus–Leng–Tao assume Zariski density.

**M7. Section 10, "Not settled" 1** (line 421). *Wording too strong.* "Theorem 5 shows that the FUP … cannot give an improvement depending only on δ" is proved only for the δ of Theorem 5 (δ ≤ 1 or δ<⌊(d−1)/2⌋/2). Two linked spheres in S^d have average dimension ≤ (d−1)/2, so for δ>(d−1)/2, in particular near δ=d/2, they give no obstruction. See L2.

**M8. Section 10, "Not settled" 3** (line 423). *Minor.* For d=3 the interval [max(1,(d−1)/2),d−1]=[1,2] contains δ=1, which is settled by Theorem 2(a). Write "δ∈(1,2] for d=3 and δ∈[(d−1)/2,d−1] for d ≥ 4".

**M9. Section 10, missing open point.** *Minor.* For d ≥ 3 and δ>d−1 the analogue of the lower bound in Theorem 3 (a rate depending only on δ) is not treated.

**M10. κ_*(δ)>0 for 1<δ<2** (line 31). *Cosmetic.* It is not shown that for every δ∈(1,2) there is a group with δ_Γ=δ. Give a reference or add "(inf ∅=∞)". For δ>1 every non-elementary Γ is automatically Zariski dense, since otherwise Λ lies in a circle.

**M11. Small things.** In 9.5 and 9.6 take c₀ ≤ 1, so that X ⊂ Λ_Γ^{(h)}. The last clause of the remark in line 409 is conditional on Theorem 6. In Section 12, item 5, the script uses |x−y|^{2iT}, the text says |x−y|^{iT} (irrelevant for the exponents).

## 4. Literature and credit

"Important" means: change this before the text goes outside.

### 4.1 Simultaneous work

The papers in L1–L3 are not refereed and declare the use of AI assistants. I read the TeX sources: L3 completely; of L1 and L2 the statements, the reduction to the boundary and the structure of the proof. **I did not verify their proofs.** I would cite them as simultaneous claims, not as established results. The same authors posted several related papers within three days, so a version for limit sets may follow soon. Whether RESULT was found independently is for its authors to declare.

**L1. P. Wu, Q. Peng, "A uniform gap above half entropy for quantum limits on closed hyperbolic three-manifolds", [doi:10.5281/zenodo.25676373](https://doi.org/10.5281/zenodo.25676373), v1.0.0, 27 December 2026.** *Important.*
- Theorem 1: semiclassical limits of eigenfunctions on a closed hyperbolic 3-manifold have entropy ≥ 1+ε₃, with a universal ε₃>0.
- The core is a statement about the norm of 1_X B_h 1_Y on L²(R²), where B_h has kernel (2πh)^{-1}exp(iw log|x−y|/h)b(x,y) and X, Y lie in separated charts. Hypotheses: N_{h^v}(Y∩B(z,h^u)) ≤ h^{-[f(v)-f(u)]-o(1)} and the same for X with g (their (5)); f(t),g(t) ≥ t/128 for t ≤ 1/2 and 0 ≤ f(1)+g(1)−2 ≤ δ_\*/1000 with a universal δ_\*>0 (their (7)). A norm ≥ h^{o(1)} is then excluded, with universal losses. The case that both sets lie near circles is treated by the oscillation tangential to the circles, which is also the difficulty in Theorem 6.
- For X=Y=a neighbourhood of Λ_Γ and 1 ≤ δ_Γ ≤ 1+δ_*/2000, Ahlfors regularity gives these hypotheses with f(t)=g(t)=δ_Γt. So their argument, if correct, gives a universal gain in the FUP at and slightly above δ_Γ=1, also when Λ contains circles. This is the critical case of Theorem 6 and contains the statement of line 19 about 1 ≤ δ_Γ ≤ 1+η.
- Not in that paper: limit sets, resonances, any fixed δ_Γ<1 (a gain over a positive exponent 1−δ_Γ), Theorems 1–5.

**L2. Q. Peng, P. Wu, "A uniform gap above half entropy for quantum limits on closed hyperbolic manifolds", [doi:10.5281/zenodo.25679080](https://doi.org/10.5281/zenodo.25679080), v2.0.0, 27 December 2026.** *Important for lines 416 and 421.*
Entropy ≥ n/2+ε for closed hyperbolic manifolds of every dimension n+1 ≥ 3. The exclusions in their Section 2.4 concern pairs of sets of dimension near n/2 in R^n. If correct, they would give a uniform FUP gain for limit sets in S^d with δ_Γ=d/2, for every d ≥ 2. This does not contradict Theorem 5 (see M7), but it shows that line 421 must be restricted.

**L3. Q. Peng, P. Wu, "Essential spectral gaps beyond the pressure line on convex cocompact real hyperbolic manifolds", [doi:10.5281/zenodo.25736469](https://doi.org/10.5281/zenodo.25736469), v1.0.1, 29 December 2026.** *Important for "without Zariski density" (lines 15, 428).*
- Theorem 1.1: every non-elementary convex cocompact M of dimension n+1 ≥ 3 with 0<δ<n has an ε_M>0 with only finitely many resonances in Re s ≥ δ−ε_M. "No hypothesis on the Zariski closure". Theorem 1.3 bounds ε_M below by the Ahlfors constant and the directional spread of Λ in the smallest round sphere containing it, and states that there is no gain common to all M of a given dimension.
- Their Section 1.3 explains that the qualitative statement already follows from Dyatlov–Jin and Backus–Leng–Tao, by passing to the smallest round sphere containing Λ.
- So "without Zariski density" is not new as a qualitative statement. New in Theorem 6 is that the improvement depends only on a lower bound for δ, and that for 1<δ_Γ<1+η the gap goes beyond Im λ=0. (For δ>n/2 they write that the theorem "leaves open in general how far one can go below Im λ=0".)

### 4.2 Missing or inaccurate credit

**L4. Tao's open problem.** *Important, and to the advantage of RESULT.* Z. Tao, "Spectral gap for surfaces of infinite volume with negative curvature", [arXiv:2403.19550v2](https://arxiv.org/abs/2403.19550) (11 February 2026), Appendix A (added in v2). Theorem A.1: if Λ_Γ ⊂ S^d contains no round circle, then Γ\H^{d+1} has an essential spectral gap. Then: "Note that there are non-trivial examples of limit sets that contain a round circle, see e.g. [MMO16]. It is an open problem whether such manifolds have an essential spectral gap." In H³, if Λ contains a circle, then either Λ is this circle (δ_Γ=1, known) or δ_Γ>1. (If δ_Γ=1, the circle has positive μ-measure; zooming in at a density point shows that Λ itself lies in a circle.) So Theorem 6(b), if correct, gives a positive and uniform answer in H³ for 1<δ_Γ ≤ 1+η; the groups G∗ιGι of M5 are explicit examples. For larger δ_Γ the problem stays open. Line 422 should cite Theorem A.1 as well: for δ_Γ well above 1 the *existence* of a gap is open only when Λ contains a circle.

**L5. The example of Bourgain–Dyatlov.** *Important.* [BD, Section 1.1](https://arxiv.org/abs/1704.02909), for Γ cocompact in SL(2,R): "the general fractal uncertainty principle (Proposition 4.1) fails if we take the phase function Φ(z,w)=Im(zw) which restricts to 0 on Λ_Γ×Λ_Γ=R² ⊂ C² but has nondegenerate matrix of mixed derivatives". For d=2 the phase of Theorem 4 is ⟨x,Ay⟩=x₁y₂+x₂y₁=Im(zw), the same function. Line 434 credits the mechanism only to Backus–Leng–Tao (their Example 1.9). New in Theorem 4: δ_Γ=δ exactly for every δ ≤ 1, and limit sets not contained in a circle.

**L6. Baker–Khalil–Sahlsten and Theorem 5** (line 433). *Important; the sentence claims more than is proved.* RESULT: "Theorem 6 does this in H³ (and also removes α); Theorem 5 shows that for d ≥ 3 it is impossible for the FUP when δ ≤ 1." But [BKS, Remark 1.23](https://arxiv.org/abs/2407.16699) asks only for the removal of the constant C, not of α. In the examples of Theorem 5 the non-concentration exponent α of μ tends to 0 as well (α ≤ δ−δ′). So Theorem 5 does not decide whether the dependence on C alone can be removed. Corrected text: "Theorem 6 does this in H³ and also removes α. For d ≥ 3 and δ ≤ 1 Theorem 5 shows that no FUP exponent can depend on δ alone. In its examples α tends to 0 as well, so it leaves open whether a rate depending on (δ,α), but not on C, is possible."

**L7. What was already known for Zariski dense groups in H³** (lines 431–433). *Should be said.*
- [LNP, Remark 1.2(3)](https://arxiv.org/abs/1902.01103) (arXiv v1) already has the non-uniform H³ version of [BD, Theorem 1]: "we can obtain an ε₀>0 depending only on the Fourier decay rate ε given in (1) such that Z_Γ(s) has only finitely many zeros in {Re(s)>δ−ε₀}". RESULT mentions only the decay part of [LNP]. (They add that for δ_Γ close to 1 this is due to Dyatlov–Zahl. I would not copy this: in [DZ] v3 I find for H³ only the conditional Theorem 4; the additive energy bound, Theorem 5, is for surfaces.)
- The [authors' version](https://www.math.u-bordeaux.fr/~jli004/publications/Schottky_Fourier.pdf) of the published paper (on J. Li's page; Duke Math. J. 170 (2021), 775–825) says in Remark 1.2(1) that the theorem covers all Zariski dense convex cocompact groups with δ_Γ<1, and that the proof "can be extended to general convex co-compact groups" by a Markov coding.
- [BKS, Remark 1.10(2)](https://arxiv.org/abs/2407.16699): the exponent in [BD] and [LNP] "is shown to depend only on the exponent α, while the exponent provided by Theorem 1.9 depends on both C and α". So in H³ the independence of C is already in [LNP].
- For δ_Γ>1 the constant κ₈ of [LNP, Lemma 4.4] is bounded below in terms of δ_Γ−1 (cover the sublevel sets of polynomials by ≲1/ρ discs of radius ρ). So the uniform rate for δ>1 is nearly implicit in [LNP], although it is not stated there.
- New in Theorem 3: the comparison with the circle exponent in both directions, with constants depending only on δ₀, for all convex cocompact groups.

**L8. Quasi-Fuchsian groups** (lines 422, 437). *Should be corrected.* [Jin–Zhang–Zhang, Remark 1.5](https://arxiv.org/abs/2601.19663): "The existence of an essential spectral gap for quasi-Fuchsian 3-manifolds has already been established by Zhongkai Tao in his PhD thesis [Tao25, Corollary 4.7.4]; see also [BLT25] for the case δ<1." The thesis is on [eScholarship](https://escholarship.org/uc/item/4jc1271q). RESULT credits the existence to Jin–Zhang–Zhang, who made the gap explicit. Their explicit gap (Theorem 1.3) tends to 0 as δ→1, while a cocompact Fuchsian group has gap 1/2. So near δ=1 the uniform gap of Theorem 6(b) is new also for quasi-Fuchsian groups, up to L1.

**L9. Full analogue of [BD, Theorem 1]** (lines 19, 414). *RESULT claims less than it proves.* For δ>1 there are only finitely many resonances in Re s>1 (Lax–Phillips). [BD, Remark 2] make the same observation for surfaces: their Theorem 1 "only gives new information when δ ≤ 1/2+ε̃". So with ε₀(δ)=½ε(min{δ,½}) for δ ≤ 1+η and ε₀(δ)=δ−1 for δ>1+η, Theorem 6(b) gives the full analogue in H³: for all 0<δ<2 only finitely many resonances in Re s>δ−ε₀(δ), with ε₀ depending only on δ.

**L10. Fraser** (line 436). *Should be more precise.* [arXiv:2606.13170v1](https://arxiv.org/abs/2606.13170), Theorems 2.16 and 2.17: a (γ,υ)-flat measure with υγ<1 has Fourier dimension ≤ 2υγ. This is Theorem 1 for flat pieces and linear phases. After his Theorem 5.5 he notes that Kleinian groups with parabolics give examples "where the Fourier dimension is arbitrarily small while the Hausdorff dimension remains bounded away from zero". Theorem 2 is the convex cocompact counterpart, with δ_Γ prescribed exactly.

**L11. Lemma 14** (Section 9.2; no credit in Section 11). *Credit.* These estimates for free products are classical. S. J. Patterson, "Further remarks on the exponent of convergence of Poincaré series", Tôhoku Math. J. 35 (1983), 357–373: his "decoupling" theorem (Theorem 1, p. 367) is Lemma 14(iv) in substance. H. Furusawa, "The exponent of convergence of Poincaré series of combination groups", Tôhoku Math. J. 43 (1991), 1–7, Theorems 1 and 3: strict increase. The complete proof in RESULT is welcome.

**L12. McMullen** (line 435, "quoted from memory"). *Replace by an exact reference.* C. T. McMullen, "Hausdorff dimension and conformal dynamics III: Computation of dimension", version of 3 October 1997 on the author's page, Theorem 3.1 (continuity) and Theorem 3.5 (limits 0 and 1; his angle is θ=2u). His Table 12 agrees with Section 12 of RESULT.

**L13. Smaller corrections.**
- RESULT does not say where [BD] discuss higher dimensions. It is Section 1.1 of arXiv v2, "Extensions to higher dimensional situations". (The number 1.2 stands only in the description of my task.)
- [LNP, Remark 1.2(1)] (line 432): the first quotation is exact. The second omits the beginning "It is natural to expect that". They also write: "It would be interesting to find a geometric interpretation of the regularity constant κ₈." Theorem 3 answers this for the decay rate, which deserves to be quoted. In the authors' version the remark is number 1.2(2).
- (Q1), line 41: He and de Saxcé credit Bourgain (E=R), Li (E=R⊕⋯⊕R) and, for simple E, hence for E=C, their own paper "Linear random walks on the torus". The last one is missing.
- Backus–Leng–Tao is published: Analysis & PDE 18 (2025), 1769–1804.
- Possible additions to "related recent work", no overlap: P. Wu, Q. Peng, [doi:10.5281/zenodo.25716828](https://doi.org/10.5281/zenodo.25716828) (regular sets on the circle of dimension <1/2 for which the exponent (1−δ)/2 fails; no limit sets); A. Cohen, S. Dyatlov, [arXiv:2610.37549v1](https://arxiv.org/abs/2610.37549) (one-dimensional nonlinear uncertainty principle).

**Is the credit fair otherwise?** Yes. RESULT says openly that the scheme of Sections 2–5 is due to Bourgain–Dyatlov and Li–Naud–Pan, that the idea of Theorem 2(a) is asserted without proof in [LNP], and that the mechanism of Theorem 1 is in Fraser. The other descriptions agree with the sources.

## 5. The meaning: comparison with Bourgain–Dyatlov

**What they discuss.** [BD, Section 1.1](https://arxiv.org/abs/1704.02909): "While we do not pursue the case of higher-dimensional convex co-compact hyperbolic quotients in this paper, we briefly discuss a possible generalization of Theorem 1 to the case of three-dimensional quotients M=Γ\H³ with Γ ⊂ SL(2,C) a Kleinian group." Their Theorem 1: there is ε₀>0 *depending only on δ* such that Z_M(s) has only finitely many zeros in {Re s>δ−ε₀}. They state no question or conjecture. So RESULT should say "the generalisation discussed in [BD, Section 1.1]", not "the real question" (line 414).

**What they say is missing.** A complex version of their Proposition 3.1, with the non-concentration condition (1.3): sup_{x,θ} μ₀{z: Im(e^{iθ}z)∈[x−σ,x+σ]}<σ^{δ₁}. The complex proposition, they say, can be proved with the known sum-product theorem in C. "However, the box dimension bound (1.3) is more subtle than in the case of surfaces." For cocompact Γ ⊂ SL(2,R) (δ=1) both (1.3) and the Fourier decay (1.2) fail. For these groups "the specific fractal uncertainty principle [DZ16, Definition 1.1] used to establish the spectral gap still holds", but the general one (Proposition 4.1) fails for Φ(z,w)=Im(zw).

**What Theorems 1–6 answer** (the first two rows only if Theorem 6 is correct):

| In [BD] | Version for H³ with constants depending only on δ | RESULT |
|---|---|---|
| Theorem 1 (gap) | yes, for all 0<δ<2 (L9) | Theorem 6(b) |
| FUP of [DZ, Def. 1.1] | yes, gain ε(δ₀) for δ ≥ δ₀ | Theorem 6(a) |
| Theorem 2 (Fourier decay) | no for 0<δ ≤ 1, even for Zariski dense groups; yes for 1<δ<2 | Theorems 2(a), 3 |
| Proposition 4.1 (FUP for all nondegenerate phases) | no for 0<δ ≤ 1, even for Zariski dense groups | Theorem 4 (d=2) |
| condition (1.3) | replaced by the circle exponent α(Γ), which bounds the decay rate from both sides | Theorem 3 |

For M of dimension ≥ 4 (d ≥ 3) the route through the FUP fails for the δ of Theorem 5; whether the gap itself is uniform remains open. The main point: the route of [BD] (decay ⇒ general FUP ⇒ gap) breaks down in H³ for δ ≤ 1, while its final statement survives.

**Is "exact dichotomy at δ=1" justified?** Yes, for the definition of decay in [BD, Theorem 2] and [LNP, Theorem 1.1]. The exponent is required with *one* constant C for the whole class of (φ,g). [BD]: "there exists ε₁>0 depending only on δ and there exists C>0 depending on M, C_{φ,g}". [LNP]: "there exist C:=C(M,M′,Γ)>0 and ε>0, with ε depending only on μ". These are the quantifiers in the definition of κ(Γ) (line 11). The dichotomy does not depend on this reading: the negative half holds even if C may depend on φ and g individually, and even for μ̂ itself; the positive half holds with the uniform constant. [BKS, Theorem 1.9] and [Khalil, Theorem 1.1](https://arxiv.org/abs/2404.09424) have the same structure.

Two restrictions should be kept in mind. (1) The dichotomy concerns the exponent alone. Zariski dense groups that merely converge to a Fuchsian group could keep a good exponent while the constant blows up; this is why RESULT uses groups that contain a Fuchsian subgroup. (2) It is a statement about all groups with a given δ. For a single Zariski dense Schottky group with δ ≤ 1 the exponent is positive by [LNP].

## 6. Replacement text (ready to use)

**After line 19 (Section 0).** "Since for δ_Γ>1 there are only finitely many resonances in Re s>1, this is the full analogue of [BD, Theorem 1] in H³, for all 0<δ<2. Tao [Tao, Appendix A] states as an open problem whether an essential gap exists when Λ_Γ contains a round circle and is not one; Theorem 6(b) gives it in H³ for 1<δ_Γ ≤ 1+η."

**Section 10, "Not settled" 1.** "*Essential gap in H^{d+1}, d ≥ 3.* For the δ of Theorem 5 (δ ≤ 1 or δ<⌊(d−1)/2⌋/2) the FUP cannot give an improvement depending only on δ. This does not show that the gap itself degenerates: [rest as before]. For δ>(d−1)/2 linked spheres give no obstruction; for δ=d/2 a uniform FUP gain would follow from estimates announced by Peng and Wu [PW2]."

**Section 10, "Not settled" 2.** "*Gap in H³ for δ well above 1.* Theorem 6 gives a positive FUP exponent only for δ<1+ε(δ₀). If Λ_Γ contains no round circle, an essential gap exists for every δ (Tao [Tao, Theorem A.1], by Cohen's FUP; for quasi-Fuchsian groups already in his thesis, and with an explicit constant in [JZZ]), but its size depends on more than δ. If Λ_Γ contains a round circle and δ_Γ is not close to 1, the existence of a gap is open."

**Section 10, "Not settled" 3.** "*Theorem 2(a)* for d=3, δ∈(1,2], and for d ≥ 4, δ∈[(d−1)/2,d−1], apart from the values just above exponents δ_G covered by (b)."

**Section 10, new item.** "*Decay for d ≥ 3 and δ>d−1.* We do not know whether the decay exponent is bounded below in terms of δ."

**Section 11, "New".** "Theorem 6 (the improvement of the FUP and of the gap in H³ depends only on a lower bound for δ; a gap for 1<δ_Γ ≤ 1+η also when Λ contains circles); Theorem 3 (the decay rate is comparable to the circle exponent; uniform rate for δ>1); Theorem 1 for limit sets of convex cocompact groups; Theorem 2 with exact δ; Theorem 4 with exact δ and limit sets not contained in a sphere; Theorem 5."

**Section 11, new or corrected items.**
- "*Simultaneous work.* Wu–Peng (doi:10.5281/zenodo.25676373) and Peng–Wu (doi:10.5281/zenodo.25679080, doi:10.5281/zenodo.25736469), 27–29 December 2026, not refereed; we have not checked the proofs. The first paper proves entropy bounds for quantum limits on closed hyperbolic 3-manifolds. Its estimate for the operator with phase w log|x−y| and two sets of dimension close to 1 would give, for limit sets, a universal FUP gain at and slightly above δ_Γ=1, i.e. the critical case of Theorem 6. The third gives for every non-elementary Γ, in every dimension, an improvement of the gap that depends on the regularity constant and on the spread of Λ in the smallest round sphere containing it."
- "[BD, Section 1.1] observe that for cocompact Γ ⊂ SL(2,R) the general FUP fails for Φ(z,w)=Im(zw), while the FUP of [DZ] holds. Theorem 4 for d=2 uses the same phase."
- "[LNP, Remark 1.2(3)] deduce from decay an essential gap δ−ε₀ for Zariski dense Schottky groups in H³, with ε₀ depending only on the decay rate."
- "Lemma 14 is a version of results of Patterson (1983) and Furusawa (1991)."
- The corrected sentence on [BKS] (L6), the credit for quasi-Fuchsian groups (L8), Fraser (L10), McMullen (L12).

## 7. Search for earlier or simultaneous results

- arXiv API: 58 queries (Kleinian groups, convex cocompact, Patterson–Sullivan, Fourier decay, Fourier dimension, fractal uncertainty, limit sets, spectral gaps, quantum limits), newest entries up to 29 December 2026; last check on 30 December, about 03:30 UTC.
- OpenAlex citation lists (titles, abstracts of the relevant ones): [BD] 98, [LNP] 33, [BKS] 22, [DZ] 121, Backus–Leng–Tao 13, Cohen 52 (the same numbers as in RESULT); in addition Tao 8, Jin–Zhang–Zhang 4, Cladek–Tao 14, Han–Schlag 27, Algom–Rodriguez Hertz–Wang 16, Khalil (exponential mixing) 28. Semantic Scholar lists for the main papers.
- Hexagon: 573 titles, the 13 closest abstracts. Zenodo: 21 queries; the versions named in L1–L3 are the latest ones. GitHub: repository search.

**Result.** I found no earlier or simultaneous paper that contains Theorem 2 or Theorem 3. For Theorem 6 the critical case overlaps with L1, and the qualitative statement without Zariski density with L3. I did not find the linked-sphere mechanism of Theorem 5 for the hyperbolic phase anywhere else (checked: Backus–Leng–Tao, Tao's paper and thesis, Cohen, Li–Zhang, Wu–Peng, Peng–Wu).

## 8. Quotations checked

| Source, version read | Places | Result |
|---|---|---|
| Bourgain–Dyatlov, arXiv:1704.02909v2 (17 May 2017) | Theorems 1, 2, remarks, Section 1.1 | correct; example missing (L5), place not given (L13) |
| Li–Naud–Pan, arXiv:1902.01103v1 (4 Feb 2019), and the authors' version | Theorem 1.1, Remark 1.2, Lemma 4.4 | correct up to L13; gap statement missing (L7) |
| Baker–Khalil–Sahlsten, arXiv:2407.16699v3 (20 Dec 2024) | Theorem 1.9, Remarks 1.10, 1.23, Corollary 1.22 | quotation exact; conclusion goes too far (L6) |
| Backus–Leng–Tao, arXiv:2302.11708v3 (9 Oct 2023) | Theorems 1.4, 1.6, Example 1.9 | correct |
| Dyatlov–Zahl, arXiv:1504.06589v3 (11 May 2016) | Definition 1.1, Theorems 3–5, Section 5.1 | correct |
| He–de Saxcé, arXiv:2204.11453v2 (6 Jan 2025) | Theorem 2.1, pp. 6–7 | correct; credit for simple E missing (L13) |
| Jin–Zhang–Zhang, arXiv:2601.19663v1 (27 Jan 2026) | Theorem 1.3, Remarks 1.4, 1.5 | credit for existence (L8) |
| Fraser, arXiv:2606.13170v1 (11 June 2026) | Theorems 2.16, 2.17, 5.5 | correct but too short (L10) |
| Khalil, arXiv:2404.09424v2, 2305.00527v3; Cohen, arXiv:2305.05022v2 | statements | correct |

The works listed as "related recent work" in line 438 exist and have the described content.

## 9. Numerical checks (floating point, no proof)

- *Exponents.* Own implementation of McMullen's algorithm: for θ=6°, 12°, 24°, 48°, 72°, 96°, 108°, 114° the difference from his Table 12 is at most 1.1·10⁻⁵. For 𝓦_u, u=0.6·π/3, with a fourth ball B(0.9+2.2i,t), t=0.35, 0.1, 0.03, 0.01, 0.003, 0.001: δ=0.452924, 0.399957, 0.376097, 0.365011, 0.358948, 0.356309, tending to 0.35392. This agrees with Section 12, item 3, and with Lemma 14(iv).
- *Theorem 5, d=3* (not tested in RESULT). Two copies of a three-ball family with exponent δ′=0.41804 on two linked circles in S³. For ϵ=0.1, 0.03, 0.01, 0.003: δ_G=0.60214, 0.49700, 0.45480, 0.43333, tending to δ′. The norm of the operator with kernel |x−y|^{2iT}χ on L²(μ) stays close to 1/2, its value for a constant phase: 0.5000 up to T=2¹⁵ for ϵ=0.01 and up to T=2¹⁷ for ϵ=0.003. For ϵ=0.1 it falls from 0.5185 (T=2⁴) to 0.3293 (T=2¹²), more slowly than T^{-(δ_G−δ′)}, as the proof predicts.
- *Control, d=2.* The same construction with two orthogonal great circles in S², ϵ=0.1: the norm falls from 0.4976 to 0.1752 (T=2¹²), with local exponents 0.24–0.27 for T ≥ 2¹⁰, larger than δ_G−δ′=0.19. So this obstruction is absent for d=2, in accordance with line 409.
- *Scripts of RESULT*: `check_identities`, `delta_free_product`, `theorem1_test`, `norm_test` rerun; outputs reproduced exactly, in agreement with Section 12.

My scripts `capgroup.py`, `t1_delta.py` and `t5_linked.py` are in the folder `checks`, where their names begin with `audit2-`. The outputs and the working notes are not published.

## 10. Outside my part, and not checked

- **Theorem 6** belongs to the other referee. I read Sections 7 and 8 once, line by line: Lemmas 6–8, the identity (8.1), the choice of the parameters with (8.3), Lemmas 9–13, the end of the proof, and the passage to the FUP in Section 8.5. I found no error. The mechanism fits my results. In the plane there are only few classes of heavy circles (Lemma 8), and two of them cross at a large angle only inside small discs (Lemma 7). For the linked spheres of Theorem 5 this argument must fail, and it does: all spheres through K₂ are heavy, and a sphere of this family passes at a right angle through every point of K₁. One cosmetic remark: part (a) should assume 1−δ_Γ+ε>0, because [DZ, Def. 1.1] is stated for exponents β>0.
- I did not verify the proofs of the papers in L1–L3, nor those of the quoted external theorems (He–de Saxcé, Theorem 2.1; Dyatlov–Zahl, Theorem 3).
