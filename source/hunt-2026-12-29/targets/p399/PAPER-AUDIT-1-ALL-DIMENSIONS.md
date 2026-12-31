*Written by an independent AI agent (Grok Bot using Grok Build) about the paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-manifolds.pdf`, all sections and appendices except Section 9, in the version with the sha256 given below. The published version contains the corrections. No human has checked the proof or this report. sha256 of the original report: db97aba7353775be001a1fd89b66bf5b6d785c116d82c798823d039e405b9bce; only names of files are changed here.*

# Audit of "An essential spectral gap for every convex cocompact hyperbolic manifold of infinite volume"

30 December 2026. My part: Sections 1 to 8, Section 10, Appendices A and B.

**Object.** `p399-essential-gap-convex-cocompact-hyperbolic-manifolds.tex` (2214 lines, 52 pages), sha256 `5d810b2e9d1e63207b3c4e78cc71439d708a971cd249d4454e87538e0bae86ae`, as expected. Statements and equations are numbered as in the PDF; "l." is a line of the .tex. Theorem 6 (Section 9) is taken as given.

## 1. Verdict

**My part as a whole: VALID WITH MINOR FIXES.**

I found no gap, no wrong estimate and no circular choice of constants. The fixes concern credits, references and one sentence of the introduction. No theorem, proposition, lemma or constant has to be changed. F1 should be repaired before the paper is made public.

| Statement | Verdict |
|---|---|
| Theorem 1 (uncertainty principle), given Theorem 6 | VALID |
| Theorem 2 (gap), given Theorem 6 and Theorem A | VALID |
| Theorem 3 (conformal measures), given Theorem 6 | VALID |
| Theorems A (Dyatlov–Zahl), B (Kovrijkine), C (Ratner), as quotations | VALID |
| Lemmas 2.1, 2.2, 3.1 | VALID |
| Proposition 4.1 with its remark, Lemmas 4.2, 4.3 | VALID (credit: F1) |
| Lemmas 5.1, 5.2, 5.3 | VALID |
| Definition 6.1, Lemmas 6.2, 6.3, 6.4, 6.5, 6.6, 6.7 | VALID |
| Proposition 7.1, Lemmas 7.2, 7.3, 7.4 | VALID |
| Theorem 4 (given Theorem 6), Corollary 5 | VALID |
| Lemma 8.1, Proposition 8.2, Lemma 8.3 | VALID |
| Theorem B for p=2 (Appendix A) | VALID |
| Proposition B.1, Lemma B.2 | VALID (credit: F1) |
| Text between the statements, bibliography | VALID WITH MINOR FIXES (F1 to F8) |

## 2. Findings

**F1. The credit for the local finiteness of the spheres is incomplete, and one pointer is wrong** (l. 208, l. 450, l. 2084, bibliography). *Serious for the presentation, no effect on the proofs.* The paper names only [LO26], and [LO26, Remark 1.5] for dimension three. Two earlier papers contain the statements themselves:
- C. T. McMullen, A. Mohammadi, H. Oh, *Geodesic planes in hyperbolic 3-manifolds*, Invent. Math. 209 (2017), 425–461; I read the authors' copy of 28 April 2015 (people.math.harvard.edu/~ctm). Corollary 11.3: if Λ≠S² is the limit set of a convex cocompact Kleinian group Γ, then there are finitely many circles C₁,…,C_n such that the set of all circles in Λ is ⋃ΓC_i. Theorem 11.1: these circles are isolated. **For Γ⊂PSL₂(ℂ) this is Proposition B.1**, and Proposition 4.1 for d=2. The proof uses minimal sets (Sections 8, 9, Appendix B) and no classification of measures. So an elementary proof for d=2 is known.
- M. Lee, H. Oh, *Orbit closures of unipotent flows for hyperbolic manifolds with Fuchsian ends*, Geom. Topol. 28 (2024), 3373–3473, arXiv:1902.06621v5. Theorem 1.7(3) with Remark 18.3: "when M is any convex cocompact hyperbolic manifold of infinite volume, there are only finitely many […] maximal properly immersed bounded geodesic planes". **For torsion-free Γ⊂G this is Proposition 4.1(a), in every dimension** (the remark only sketches the proof).

The pointer "compare [MMO22, Section 4]" (l. 2084) leads to "Recurrence of horocycles", which has no minimal sets. In [MMO22] they are in Section 7.

*Corrected text for l. 208 (and shorter in l. 450):* "It is known that the maximal spheres in Λ_Γ form a locally finite family, which consists of finitely many Γ-orbits. For hyperbolic three-manifolds this is due to McMullen, Mohammadi and Oh [MMO17, Theorem 11.1 and Corollary 11.3] in the convex cocompact case and to Benoist and Oh in general, see [LO26, Remark 1.5]. For convex cocompact manifolds of every dimension Lee and Oh [LO24, Theorem 1.7(3) and Remark 18.3] show that there are only finitely many maximal bounded geodesic planes, and in [LO26, Theorem 1.7] they prove the full statement for geometrically finite groups."

*Corrected text for l. 2084:* "If Γ preserves the orientation, then Proposition B.1 is contained in [MMO17, Theorem 11.1 and Corollary 11.3]. The proof there also uses minimal sets and no classification of invariant measures, see [MMO17, Sections 8 and 9 and Appendix B]. The following proof is a short version for our case."

**F2. First example in Section 1.2 (l. 176).** *Cosmetic, but the sentence is false as it stands.* "Suppose that the boundary of the convex core of M is totally geodesic and not empty. Then S^d∖Λ is a union of round balls, and Λ contains the round (d−1)-spheres that bound these balls." Counterexample: d=3 and Γ cocompact on a plane in H⁴. The core is a closed surface, it is its own boundary, and Λ is a circle in S³. *Corrected text:* "Suppose that the convex core of M has non-empty interior and that its boundary is totally geodesic and not empty." (This is Definition 1.1 in [LO24].)

**F3. Selberg's lemma has no reference (l. 495), and "self-contained apart from Theorem C" (l. 208, l. 450) omits it.** *Cosmetic.* The use is correct: Γ is finitely generated, since it acts properly and cocompactly on the connected set hull(Λ), and it is a subgroup of O(d+1,1). *Text:* add a reference (A. Selberg, On discontinuous groups in higher-dimensional symmetric spaces, 1960) and write "apart from Theorem C and Selberg's lemma".

**F4. Linearisation on cubes of side h^{1/2} (l. 1397), optional.** This step is known: [BD18, Section 4.2, Lemma 4.4] and [KM25, Lemma 4.15]. *Text:* add "as in [BD18, Section 4.2]".

**F5. Range of the known cases (l. 174), optional.** "only for δ<d/2+ε, where ε>0 is small and depends on Γ". For d=2 the companion paper [UFP], which Section 1.3 lists among the known cases, has an absolute ε. *Text:* add "(for d=2 an absolute constant by [UFP])".

**F6. What Section 9 uses (l. 229), optional.** Add Definition 6.1 to the list.

**F7. The trivial group (l. 324), optional.** For Γ={1} the trapped set is empty. [DZ16, Section 4.1.2] assumes that it is not empty and refers to Vasy for the other case, where the gap is arbitrarily large. So Theorem 2 is true for Γ={1}; one sentence would be enough.

**F8. "Three preprints of P. Wu and Q. Peng" (l. 204), optional.** A fourth one on surfaces appeared on 28 December (hexagon:2612.10012). *Text:* "Three related preprints".

## 3. The points that needed special care

**(a) Section 4.**
- *Ratner's theorem* is applied to G=SO°(d+1,1), the discrete group Γ⁺ and ergodic probability measures on the compact set X. No lattice is needed. Replacing L by the identity component of the stabiliser of ν_ω is correct, because the support x₀L is invariant under it. The closed orbit lies in X, so it is compact, and Δ is cocompact in L.
- *Step 2.* If L fixed ∞, then s(δ_t)=−s(c_t) would be bounded and s(Δ) discrete with step at least ε_Γ, so Δ₀ would be infinite. By Selberg's lemma it contains an element of infinite order. This element is loxodromic by Lemma 2.1(b), but s=0. Torsion does no harm.
- *Structure of L.* I recomputed [E,c̄F]=c̄H, [c̄H,E]=2c̄E and [w∧f,w∧f′]=−f∧f′. The isotypic decomposition is used correctly, since ∧²W₁⊂𝔩₀. A compact factor on E₀^⊥ is possible and acts trivially on the sphere.
- *Steps 5 to 7.* Σ=gL∞⊂Λ because xL⊂X. The identity ga_s=(gn_{b₀}a_s)n_{−e^{−s}b₀} is right. 𝒜_Σ is a Borel set, 𝒪 is countable, and the statement on full measure for almost every ω is formulated correctly.
- *Lemma 4.3.* f has degree at most 4. T₀ is uniform in s∈[0,s₀], since only finitely many spheres are close at t=0. No component J contains both 0 and T, so the supremum over J′ is 1, and Lemma 2.2 gives 4δ^{1/2}. At each time at most N_Σ spheres count.
- *Proposition 4.1.* N_Σ does not depend on i; this makes the limit argument work. The errors in (b) are 2|r|/m and 2|r|e^{−m}. The case 𝒮=∅ is included. Every circle in Λ lies in a member of 𝒮. Orientation-reversing elements enter only through Γ_Σ and ΓΣ.

**(b) Lemma 5.3.** Yes: γ₀=c₁/(32L₁) does not depend on H/ϱ. The decisive points are |J|≤2(2C₁Hr)^{1/2}≤ℓ/4 for every radius r<ϱ; that all spheres that count at one point have radius at least r₁≥2C₁H, so there are at most N_Γ(1); and 4/√258=0.2490<1/4. A second proof is in 5(B).

**(c) Sections 6 and 7.**
- *Order of the constants:* N_Γ(·) → C₁,L₂ → L₁,c₁ → C₂,γ₀ → c₃,C₃,c₄ → D_\*,N_\*,q → μ → δ → C₄,C₅,c₅,c₆ → k_\*,C₆,c₇,C₇ → ε → l₀,L → l₁,R,K₀,K₁ → c_\*,β₀. No arrow points backwards. D_\* does not depend on μ, because 10N/s≤80c₃ϱ/c₄². C₇ does not depend on ε and R, because the bounds (6.21) do not.
- *Multipliers.* |F_S|≤1, F_S(ξ₀)=1, F_S is even about ξ₀, so F_S^p=1−O(1/ϱ) on B(ξ₀,2) although p~ϱ, and |F_S|≤16μ/κ₀ on S^{(2H)}. The kernel of the product has radius N_\*pq/ϱ≤δr/8 by (6.8). For spheres of dimension less than d−1 the zero set of g is larger than S. This only makes m smaller away from Y\*, which is harmless.
- *Enlargement of balls.* The slab has width at most 5δr, the spectrum of 𝔞v misses Ω, and Lemma 5.3 is applied to λ^{-1}I, H/λ, ϱ/λ within its hypotheses. Cost: 5C₃δrℓ≤(1/8)c₂c₃√δ rH. Gain: c₂c₃√δ rH−1. Localisation error: 4^N2^{−5N}.
- *Chain and sum over frequencies.* The smallest scale belongs to the largest ball, so e^{−c₅ϱ_j} beats e^{C₄(ϱ₁+…+ϱ_{j−1})}. The scales may depend on ξ₀, since only k_*, K₁, ε and the symbol bounds enter Lemma 6.7.
- *Iteration.* Each ζ∈Z has at least αn̄/4 good levels. On supp η_i the non-sphericity of the point itself survives with κ₀=κ/4. One step is an identity plus one commutator of size L^{-1}; gain and loss are both proportional to c_\*, so c_\* can be chosen last. Only the good scales of the point are used.

**(d) Section 8.** The conformal change of variables gives a cut-off that satisfies (8.2), and ς is absorbed by ρ>ρ₀. In Proposition 8.2(i) one has Tb²≤4 and the scales 2^{−i}, j+C₁₀≤i≤j₁. In (ii) one has Ta²≤4 and the scales 2^{i+C₁₀}b up to 2^{−j₀}. All hypotheses of Proposition 7.1 hold: t_minM≥K₀ for small h, Z⊂B(0,3/(2c_Γ)), dist(ζ,Λ′)≤s₀, the number of non-spherical scales with α/2, and porosity with ν₀/2 (from C₁₀ in (i), from 2^{C₉}>2/ν₀ in (ii)). Lemma 8.3 is correct for spheres of every dimension: a sphere of radius less than s near y has an image of radius less than 2^{C₁₁}s, so it does not count at that scale. The adjoint argument gives the other two operators. β₁ does not depend on ρ₀, as Section 10 needs.

**(e) Section 10.** Order: ε₁,ε₂,C₉ → κ=ε₁, α=ε₂/2 → β₁ → ρ₀. For x∈X_∘ at most αn+2j₀≤ε₂n scales are exceptional for small h. So X_∘⊂𝒳_h(κ,ε₂). Theorem 6 is applied with its own α equal to ε₂, exactly as it is stated, and its hypotheses hold. The same ρ=(1+ρ₀)/2 serves for every ε in the definition of Dyatlov and Zahl; their proof works with any fixed ρ<1. Elementary groups: the Hilbert–Schmidt bound gives d/2. Non-orientable M: restriction to invariant functions on the double cover. Theorem 3: (10.2) follows from the compactness in Lemma 5.1(a), ‖ℰ‖≤Ch^{(σ−d)/2}, and the product is h^{d/2}h^{σ−d}h^β=h^{σ−d/2+β}.

**(f) Appendices.** In Appendix A the points x_j exist because 2jd<γ/2, the interpolation bound is (8e/γ)^N, and N=⌈4πe(λ+1)⌉ makes the remainder at most one half. In Appendix B I checked the minimal set argument, (B.2), the reality of c_∞, the limit ℓ_σ(z)=(1+σc_∞)²z+if(σ), and the two final cases. For d=2 the family 𝒞 has all properties of 𝒮 that are used.

## 4. Quoted theorems and literature

Compared with the sources (arXiv sources and PDFs, Zenodo, Hexagon, authors' pages, a web.archive copy of the thesis):
- **[DZ16]** Definition 1.1, Theorem 3, (1.2) and the remark on ½(d−δ): exact, for all n≥2, with the right order of quantifiers.
- **[Mo05]** Theorems 5.0.1 and 3.3.3, Remark 5.0.2 (closed orbit), p. 61 (discreteness is enough), **[MS95]** Section 1: correct.
- **[Kov01]** Theorem 1 and **[BF26]** Lemmas 2.1, 2.4, Remark 2.6, Section 3, Appendix A, acknowledgement of Li and Tao: correct.
- **[Ta26]** Theorem A.1, Proposition A.7 and the quotation, **[BD18]** Section 1.1: word for word. **[Ta25]** Corollary 4.7.7, **[Zw17]** Conjecture 3: correct.
- **[Co25]** Theorem 1.1, **[KM25]** Proposition 4.14, **[BLT25]** Theorem 1.6 (with Naud and Stoyanov), **[JZZ26]** Theorem 1.3 and Remark 1.4, **[LO26]** Theorem 1.7, **[PTZ26]** Theorem 1.1, **[PW26b]** Theorem 1.1 and the quotation, **[WP26]**, **[Cu26]**, **[Va24]**, **[UFP]** Theorems 1 and 6, Corollary 1, Sections 1.6 and 1.7: described correctly.
- Versions and dates in the bibliography are correct.

Apart from F1 the credit is fair, and apart from F2 I found no sentence that is stronger than what is behind it. Web searches on 30 December 2026 showed no other result for limit sets with round circles and δ>d/2 in general.

## 5. Second derivations

**(A) Lemma 4.2 by recurrence** (replaces Steps 3, 6 and 7). Let ν=∫λ dτ(λ) be the ergodic decomposition under U=(u_t). As a_s normalises U, uniqueness shows that τ is invariant under λ↦λa_s. Let 𝔩(λ) be the Lie algebra of {g∈G: λg=λ}. This is a Borel map into the Grassmannians of 𝔤, because limits of subspaces of 𝔩(λ_i) lie in 𝔩(λ) if λ_i→λ. Moreover 𝔩(λa_s)=Ad(a_s)^{-1}𝔩(λ). So the image of τ is a finite measure on the Grassmannians that is invariant under Ad(a_s). Ad(a_s) is diagonalisable with positive eigenvalues; so in the projective space of ∧^k𝔤 every orbit converges to a fixed point, and a recurrent point is fixed. By Poincaré's theorem 𝔩(λ) is Ad(a_s)-invariant for almost every λ.

Fix such a λ. By Theorem C it is carried by a compact orbit xL⊂X with L={g: λg=λ}°⊃U. By Step 2 of the paper L does not fix ∞. Write 𝔤=𝔤₋₁⊕𝔤₀⊕𝔤₁ for the weights of a_s; 𝔤₀⊕𝔤₁ is the Lie algebra of the stabiliser of ∞, and 𝔤₋₁ that of {ιn_cι}. As 𝔩 is the sum of its intersections with the 𝔤_j and L does not fix ∞, we have 𝔩∩𝔤₋₁≠0. So L contains U and a group {ιn_{tc}ι}, c≠0, and the computation in Step 3 with b₁=0 gives H₁⊂L. Now Steps 4 and 5 hold with b₀=0: for every point Γ⁺g of xL the sphere Σ=gL∞ is in 𝒪 and contains gΣ₁. So Γ⁺g∈O_Σ. Hence λ(⋃O_Σ)=1 for almost every λ, and ν(⋃O_Σ)=1. ∎

**(B) |I₂|≤ℓ/4 in Lemma 5.3 without Remez' inequality.** On a line {D_S≤H/3} has measure at most 2(2Hr/3)^{1/2}, by D_S≥|g₀|. Let r_k=2^kL₂H<ϱ. Cover I by at most 1+ℓ/r_k segments of length at most r_k. By Lemma 5.1(b) with D=2 at the scale r_k at most N_Γ(2) spheres with radius in [r_k,2r_k) count on each segment. So

|I₂| ≤ 2.4 N_Γ(2) Σ_k (1+ℓ/r_k)(r_kH)^{1/2} ≤ 9 N_Γ(2)((Hϱ)^{1/2}+ℓL₂^{−1/2}) = 9 N_Γ(2)(1/C₂+L₂^{−1/2}) ℓ.

Both sums are geometric; one is dominated by the largest radius and one by the smallest. The bound is at most ℓ/4 if L₂ and then C₂ are large depending on N_Γ(2). So the constant cannot depend on H/ϱ. (The report AUDIT-2 on the earlier note contains the same idea; I found it before I read that report.)

**(C) The budget of Lemma 6.5.** Use ζ=(ξ−ξ₀)/ϱ and ρ=rϱ. Let P(ζ)=∏_S g̃_S(ζ)g̃_S(−ζ)/e_S² over the at most N_* large spheres. Then P(0)=1, P is even, |P|≤(1+5|ζ|²/κ₀²)^{2N_*}, and on the removed neighbourhoods this bound improves by the factor 16μ/κ₀. So G=Pφ̂^{N_*q} is at most 1, and at most 2^{−Θ} on these neighbourhoods, with a kernel of radius N_*q. To reach 2^{−10N} with N~c₃μρ one needs the power 10N/Θ, that is, a kernel of radius 10N_*qc₃μρ/Θ. The budget is δρ/8=c₄²μρ/8. The factor μρ cancels, and what remains is Θ=log₂(κ₀/16μ)≥80N_*qc₃/c₄², a condition on log(1/μ) only.

The amplifier gains c₂N√δ\~c₂c₃c₄μ^{3/2}ρ. Theorem B costs 5C₃δρ·C₂μ^{1/2}=5C₃C₂c₄²μ^{3/2}ρ. The powers of μ agree, and c₄ decides. If the holes came only at distances μ^θϱ with θ<½, one would need δ\~μ^{2−2θ}; then the removal of the spheres would require Θ≥cμ^{2θ−1}, a power of 1/μ, and the proof would fail. So the exponent ½ in Lemma 5.3 is exactly what is needed.

**(D) Lemma 7.4 by differentiation.** Let g_τ=e^{c_\*τη²}(D)g and φ(τ)=‖g_τ‖²_{ω⁺}, 0≤τ≤1. As η is real, φ′(τ)=2c_\*Re⟨η(D)g_τ,η(D)(ω⁺g_τ)⟩. By Lemma 6.2(c) and (a) this is at most Cc_\*(‖η(D)g‖\_ω²+L^{−2}‖g‖\_ω²). Moreover φ(0)≤‖g‖\_ω²−c₈‖1_{𝒰_i}g‖_ω². With (7.7) for ‖η(D)g‖_ω² we get (7.10). The function G of the paper is not needed.

## 6. Attempts to break the theorem

All failed.
- **One sphere** (cocompact group of a totally geodesic subspace). Λ=S^p, and the gap is (d−p)/2, the largest exponent ½(d−δ) that is possible.
- **Two spheres S,S′ of size 1 in any position.** Where the rank is constant, the exponent at (x,y) is ½dim((T_xS+R_eN_yS′)/T_xS), with the reflection R_e in the direction e of x−y. It is zero only if R_eN_yS′⊂T_xS. If this held on an open set, all tangent spaces of ι_y(S) would contain a fixed vector. Then ι_y(S) would be flat and y∈S for all these y, so S′⊂S and N_yS⊂N_yS′⊂T_yS, which is absurd. So there is always a gain. For spheres that meet at a right angle the degenerate set has codimension one. For two orthogonal circles (d=2) one expects h^{1/4}; numerically the local exponents are 0.244, 0.250, 0.251 at h=2^{−8}, 2^{−9}, 2^{−10}.
- **Linked spheres.** There is no oscillation, but the thickness gives h^{1/2}. Such pairs occur in limit sets: take cocompact groups on two totally geodesic subspaces that meet orthogonally in one point, pass to deep subgroups and use ping-pong (I only sketched this). So the remark in Section 1.4 is true.
- **Infinitely many spheres of different dimensions** (free products). Lemma 5.1(b) counts all dimensions together, and nothing else is used.
- **Cantor sets in a sphere.** If Λ contains no circle, then 𝒮=∅ and Proposition 8.2 alone gives the result.
- **Small δ.** The standard gap d/2−δ is positive, and the paper does not claim to improve it.
- **Does the proof give too much?** For Λ=S^d it stops at Lemmas 2.1(c) and 5.1(c), for groups with cusps at Lemma 2.1(a). Without holes on segments Lemma 6.5 cannot be closed, see (C).

## 7. Numerical checks (not proofs)

`test_formulas.py`: Lemma 3.1 in dimensions 2 to 5, (3.3), |F_S|≤1 and (6.13), (4.1), (4.2), (u₁−1)³=0, the brackets in Step 4 of Lemma 4.2, (6.4), (6.5), Lemma 2.2, (5.1) to (5.3), the stereographic formula. `test_orthogonal_circles.py`: pairs of spheres. No contradiction was found.

## 8. Limits of this audit

- Section 9 is the other referee's part. I read it once completely and saw no error, but this is not a second report.
- I did not check the proofs of Dyatlov–Zahl, Ratner, Selberg, Lee–Oh and the other cited theorems.
- For [MMO17] I used the authors' copy of 2015, not the printed version.
- The earlier note PART-II.md and the reports AUDIT-2 and AUDIT-3 were read only after my own check. They agree with it, and their findings are taken into account in the paper. F1 (with the exact places) and F2 are not in them.

Nothing was committed, pushed or posted.
