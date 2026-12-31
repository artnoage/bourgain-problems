*Written by an independent AI agent (Grok Bot using Grok Build) about Sections 0 to 3 of the note and the interface with Section 4; it also read the rest. All its corrections are carried out in the paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-3-manifolds.pdf`. No human has checked the proof or this report. sha256 of the original report: d117a32e8a9c250a6874a48e1aba34bd507690b28e579799f485ac3e6d7be9ff; only names of files are changed here.*

# Audit of NOTE-3-MANIFOLDS.md: Sections 0 to 3, and the interface with Section 4

30 December 2026.
Object: `NOTE-3-MANIFOLDS.md`, sha256 58367fbfd2b34d7ee2a4f0d8abb75cd249da5c1223b626cdabab43692409414d (checked).
I re-derived everything in Sections 0-3 by hand before I read any comment on it.

## 1. Verdict

**VALID WITH MINOR FIXES**, for the statements of my part: Proposition 1.1, Lemmas 1.2, 1.3, 2.1-2.6, Proposition 3.1, and the use of Proposition 3.1 in Section 4.

- Every statement of Sections 1-3 is proved. I found no gap. The fixes are one-line additions; no statement, constant or order of choice changes.
- Proposition 3.1 is used in Section 4 in exactly the form in which it is proved, and the constants are chosen in an admissible order. One hypothesis (t_min·M ≥ K₀) is used there without being checked. It holds (finding F1).
- Theorem G: Sections 4-7 belong to the other referee. I read them completely and re-derived their formulas (Section 10) and found no gap. So I have no objection to Theorem G, but the formal verdict on Sections 4-7 is not mine.
- Scope: Theorem G settles the question for all convex cocompact hyperbolic 3-manifolds of infinite volume. I know no earlier or simultaneous result that contains it (Section 9).

Answers to the points of the task that concern my part:

| Point | Answer |
|---|---|
| (a) Geometry of the circles | Correct. No theorem of homogeneous dynamics is quoted; the proof uses only that X=Γ\{g: gC₀⊂Λ} is compact, so infinite covolume does not matter. |
| (b) One-scale inequality and summation over the levels | Correct. All errors carry the same small factor c′ as the gain; ε and L are chosen from α, before R, A and c′. The dependence of the good scales on the point costs nothing (Sections 3, 6.2). |
| (d), (e), as far as Section 3 is used | Correct: linearisation, the two halves of the scales, X=Λ(h^ρ) with ρ<1 (Section 5). |
| (f) Theorem 3 of Dyatlov-Zahl | Read in the original. It holds for convex cocompact quotients of every dimension n, without a condition on δ or on the parity of n; every β>0 is allowed. Such M are automatically even asymptotically hyperbolic ([DZ], Section 4.1.2). |

## 2. Findings

| No. | Place | What | Severity |
|---|---|---|---|
| F1 | Prop. 4.3 (i), (ii) | The hypotheses t_min·M ≥ K₀ and 𝒵⊂B(0,3/(2c_χ)) of Prop. 3.1, and t_max ≤ 1 for (G3), are not checked. | minor |
| F2 | Lemma 1.2 (G2), used in Lemma 1.3 and in "crossing" | c₀ ≤ 1 is used; circles that miss B(w,1) should be excluded first. | minor |
| F3 | Lemma 2.5 | ϱ_*(ε) ≥ C₃₃ is needed for Lemma 2.4 and not said. | minor |
| F4 | Prop. 3.1 | X₁ should be measurable; supp(η_iψ₂)⊂B(0,2λ_i/c_χ) is used and not said. | minor |
| F5 | (QB) | Cite the original source. | cosmetic |
| F6 | notation | R₀ has two meanings (Section 1, Lemma 2.5); A, H, J, C₁ are used for several objects. | cosmetic |

Corrected texts:

**F1.** Add to the proof of Prop. 4.3: "*The hypothesis t_min·M ≥ K₀ holds for n ≥ n₀(Γ,κ₂,α,ρ): in (i) t_min·M=2^{m+C₅₁}, in (ii) t_min·M=2^{j₀} ≥ 2^{(1−ρ)n}. Moreover t_max=πh2^{j₁} ≤ π2^{−C₅₀} ≤ 1 in (i) and t_max=πh/(2^{C₅₁}b) ≤ Ch^{1/2} in (ii). In (i) 𝒵⊂Λ(h^ρ)⊂B(0,1/c_χ). In (ii) only cells A with A∩X≠∅ matter, so x₀∈B(0,R₀+1), and |Ξ_B| ≤ 4/(3c_χ) gives 𝒵⊂B(0,3/(2c_χ)). For n<n₀ the claim is trivial. So the constant C depends on ρ, but β_II does not.*" (In (ii) this uses ρ<1. It is harmless because C in Theorem 4.1 may depend on ρ.)

**F2.** Add to the proof of (G2): "*We take c₀ ≤ 1. If one of the two rescaled circles does not meet B(w,1), then its |g| at w is ≥1 by (0.1). Otherwise both circles meet B(0,3).*" In "crossing" take κ_* ≤ c₀/2.

**F3.** "*… and for every ε∈(0,1) a number ϱ_\*(ε) ≥ C₃₃ (C₃₃ from Lemma 2.4 for r_\*/2) …*"

**F4.** "*X₁ measurable*" (or replace it by its closure; the hypothesis does not change). And: "*supp η_i⊂B(0,3λ_i/(2c_χ)+L) and L ≤ R ≤ c₃₄λ_i ≤ λ_i/(2c_χ), so |ξ| ≤ 2λ_i/c_χ on supp η_i, as Lemma 2.4 requires.*"

**F5.** (QB) is Theorem 1 (p=2) of O. Kovrijkine, *Some results related to the Logvinenko-Sereda theorem*, arXiv:math/0012186v1. I read it; the quotation is correct. Lemma 2.3 is proved in the text. So nothing depends on the unrefereed preprint [BF].

## 3. Line-by-line log

### Section 0
For a circle with centre z₀ and radius r: g_C=(|z−z₀|²−r²)/r, n_C=(z−z₀)/r, |n_C|²=1+ag_C, |g_C|=dist·(|z−z₀|+r)/r. So (0.1) holds; for lines |g_C|=2·dist. Definition 1.1 and Theorem 3 of arXiv:1504.06589v3 are quoted correctly.

### Proposition 1.1: correct
- *Step 1.* If each z∈Z had a neighbourhood O of 1 with zO∩Z⊂zU, then Z=zU would be a compact orbit. With trivial stabiliser, R→Z would be a homeomorphism (Baire), which is impossible. So Γ would contain a parabolic element.
- *Step 2.* u_sgu_{−s′}=(α+sγ, (α+sγ)(q(s)−s′); γ, δ−s′γ) (also checked by computer algebra). (a): the upper right entry tends to iσ. (b): α_i is real, so g_i∈AN normalises U. (c): |s_iγ_i| ≤ σ<1/2 keeps the denominator away from 0; the limit has max(|λ−1|,|η|)=σ>0, so it is not in U, and it is upper triangular since γ_i→0. The principle "Zl∩Z≠∅ and l normalises U imply Zl=Z" is minimality.
- *Step 3.* L/U is closed and not discrete in A⋉V, so it contains V or a V-conjugate of A. Case V gives Λ=Ĉ. In the other case Z′ is A-invariant, one of Z′v_b, Z′v_{a+b} lies in X with non-zero exponent, and conjugation by a_t gives all exponents of the same sign; so Λ contains an open set.
- *(ii).* |⟨p,u_∞⟩|=sinh dist(p,P_∞) takes the value 1 on P_{C_i}. After renormalisation ⟨w′,w″⟩=1 and w′≠w″, i.e. a tangent pair, against (i).

### Lemma 1.2: correct (F2)
- (G0): at height ϱ the geodesic from z to a point of Λ at distance d ≥ c has horizontal offset x with x(d−x)=ϱ², so x/ϱ is bounded. For m_{x₀} the point (z₀,ϱ) goes to ((z₀−x₀)/(r²+ϱ²), ϱ/(r²+ϱ²)) with r∈[c_χ/4,2R₀+1], at bounded distance from (z,ϱ).
- (G1): a circle of radius r ≥ 1 that meets B(0,D) has a point at height 1 above B(0,D+1), because r−(r²−1)^{1/2} ≤ 1.
- (G2): compactness over finitely many pairs; a zero of the maximum means equal or tangent circles.
- (G3), (G4): limits g_i→g; a disc resp. a line in gΛ. It is not claimed, and not needed, that the circle through an arc in Λ lies in Λ.
- Crossing: after rescaling |Im(n·conj n′)| ≥ c₀ and the second derivatives are ≤2; quantitative inverse function theorem.

### Lemma 1.3: correct
All numbers recomputed (also by computer): |T| ≥ 1.98·|J|/2, |hull| ≤ 2.19|T|, 3|T| ≤ 5.92, and |J| ≤ (3/4)E^{−1/2} for E>1.
- (3): |J| ≥ 2L₂H. Claim: the components along I are ≤3/(16L₂) for C′ and ≤3L₂^{−1/2} for C, and |n_C|,|n_{C′}| ≤ 2; so |Im| ≤ 8L₂^{−1/2}=(8/√65)c₀<c₀, while |g_C|,|g_{C′}| at the scale 9H/c₀ are ≤8c₀/9 and c₀/24. This contradicts (G2). |Q_ξ| ≤ (2L₁+6)(Hϱ)^{1/2}=ℓ/4, so Q_ξ⊂I. The density of good points in Q_ξ is ≥c₁₁/(14L₁).
- (4): Vitali.
- **The constants do not depend on H/ϱ.** Lemma 2.4 needs exactly this (Section 6.1).

### Lemmas 2.1-2.3: correct
- 2.1: |b^{(k)}| ≤ C2^{−2mk}B because |x|^{2m}b^∨ is the kernel of (−Δ/4π²)^m b. (a), (b) need 4m>N, (c) needs 2m>2N₁+1; α₀=10 suffices. In (c) the factor 2^k/L comes from (2.1).
- 2.3: the argument of T_n is in [0,1] for |x| ≥ 1, is ≤2 always (T_n(2) ≤ 4^n), and is ≥1+cδ for |x| ≤ b′/b.

### Lemma 2.4: correct
- *Order of constants:* c₁₁,L₁,γ₀ → c₂₅,C_γ,c₂₇ → D_* → N₅=N(D_*+4), q₁(κ₀) → ν₁ → δ=c₂₇²ν₁ → C₃₃,c₃₄,c₃₂,C₃₁. Nothing before ν₁ depends on ν₁, and Θ→∞ as ν₁→0; so (2.4) can be satisfied.
- *m_loc:* N′/σ ≤ 80c₂₅ϱ/c₂₇² (r cancels), hence (2.5). N′ is even, so m_loc ≥ 0.
- *F_C:* g̃(ζ)g̃(−ζ)/e′²=(1+a′|ζ|²/e′)²−4(Re b̄′ζ)²/e′², at most (1+5|ζ|²/κ₀²)², compensated by φ̂^{q₁}. On C^{(2H)}: |F_C| ≤ 16ν₁/κ₀. F_C is even in ζ, so F_C−1=O(|ζ|²). The kernel radius is q₁/ϱ because the polynomial acts as a local differential operator. Lines are included.
- *Support of m^∨:* δr/8 from m_loc, and N₅pq₁/ϱ ≤ δr/16+2N₅q₁/ϱ ≤ δr/8 from the product. m ≥ 9/16 on B(ξ₀,2).
- *(2.7) and m̃:* |m| ≤ 2^{−N′} on a unit ball around each point of supp m̃; interpolation gives 2^{−N′/2} for the derivatives.
- *Step 3:* the strip has width (4δ+4δ²)r ≤ 5δr. n_T/b ≤ c₁₁H/8, so the spectrum of wv misses Ω. Lemma 1.3 (scales H/λ, ϱ/λ) gives thickness γ₀ on all segments of length ℓ, in all directions and positions. Loss ≤C_γ+(c_dc₂₅/8)δ^{1/2}rH, gain ≥c_dc₂₅δ^{1/2}rH−1. The caps cover B(y,(1+δ/2)r).
- *Error against gain:* 4^{n_T}·2^{−N′/2}=2^{−3n_T}.

### Lemmas 2.5, 2.6: correct (F3)
- 2.5: (1+δ/2)r^{(j)}=R_{j−1}, (1+δ/4)r^{(j)}=R_j. By lacunarity A₁⋯A_{j−1}ε_j ≤ C^je^{−c₃₂ϱ_j/2}. Only A depends on R.
- 2.6: the square functions are bounded because a_{ξ₀} decays; the sum over Q converges since N₂−N₁=4>2. The scales ϱ_j may depend on ξ₀, because only J, A(R), ε enter. C₃₅ does not depend on ε, R.

### Proposition 3.1: correct (F4)
- *Scales:* the scale 2^l for 𝒮_i is s_{i+l} for Λ′; the spectrum of f lies in 𝒮_i(t_i/t_max).
- *Good levels:* #good ≥ αn′−(j_*+w)−J′n′/(w+1) ≥ αn′/4.
- *Transfer:* |ξ−λ_iζ| ≤ L=κϱ_\*\*/4 gives dist(ξ,C) ≥ (3/4)κϱ ≥ κ₀ϱ for ϱ ≥ ϱ_\*\*.
- *Holes of X₁:* dist(x̃,t_i^{−1}X₁) ≥ r₁−2r_\*=r_\* on U_i. Porosity is used at t₀,…,t_{n′−1} only.
- *Iteration:* W_{n′}=1 and W₀ ≤ e^{−c′αn′/2} on M𝒵. M_{i+1} has the larger multiplier e^{c′η²} and the smaller weight. The errors per level are c′·O(C₃₅ε²) from (3.1) and c′·O(L^{−2}) from the commutator; the total gain is c′αn′/2. At a level that is not good for a frequency nothing is gained and only these errors are lost. Since both carry the factor c′, the choice of ε and L from α alone makes the sum of all errors at most half of the total gain. So 2β₀=c′α/(4 log 2).

## 4. Dependence of the constants (no circle)
Γ → R₀,c_χ → 𝒢,N(·),c₀,ν₀,(L₁,c₁₁) → C₁₈,γ₀ → [κ₀] c₂₅,C_γ,c₂₇,D_\*,N₅,q₁ → ν₁ → δ → [r_\*] C₃₁,C₃₃,c₃₂,c₃₄ → J,C₃₈,c₃₉,C₃₅,J′ → [α] ε → ϱ_\*\*,L → w,R → A → c′ → K₀,β₀.
In Section 4: κ₂,α → κ(κ₂,Γ), r₁=ν₀/2, C₅₁,C₅₂,C₅₄ → β₀ → β_II → ρ₀. C₅₀ depends on Γ only; K₀ enters only through n ≥ n₀ (F1).

## 5. Interface with Section 4
- *Part (i), y∈X_f.* T(Φ(x,y)−Φ(x,y₀))=2πM⟨Ξ(x),y−y₀⟩+q, q bounded with its derivatives because Tb² ≤ C. After the Fourier expansion of e^{iq}χ the phase is exactly linear; derivatives a∂ cost aM|y−y₀|=O(1). Prop. 3.1 with Λ′=Λ, 𝒵=B∩X_f: (a) h^ρ ≤ 2^{−j₁}; (b) at least αn/2−C₅₁ ≥ (α/2)n′ scales; X₁ lies in the Ca-neighbourhood of −m_{y₀}(Λ), and t_min ≥ c2^{C₅₁}a, so (G3) gives holes of radius ν₀t/2.
- *Part (ii), y∈X_c.* The spectrum is M𝒵, 𝒵=∪B(Ξ_B,1/(aM)) with bounded overlap, Λ′=−m_{x₀}(Λ), X₁=A∩X. (a) with 1/(t_max·M)=2^{C₅₁}b; (b) by Lemma 4.4 (re-derived), with a loss of C(κ₂) scales. X=Λ(h^ρ) has holes for t ≥ t_min=πh2^{j₀} ≥ 2^{C₅₀}h^ρ; this is where the neighbourhoods with ρ<1 enter.
- n′∈[n/4,n/2] for ρ ≥ 7/8, so β_II=β₀/4 does not depend on ρ.
- "Circular" in 4.3 and 6.1 is the definition of Section 3 with Λ′=Λ.

## 6. The critical steps: my own derivations

### 6.1 Why the budget in Lemma 2.4 closes
Let τ=δr/4 be the kernel radius that may be spent, H=ν₁ϱ.
1. The step of [BF] with a Chebyshev polynomial of degree n_T needs 2n_T/r ≤ c₁₁H/8, so n_T≈c₂₅rν₁ϱ. Its gain is ≈n_Tδ^{1/2}, its loss ≈δrℓ with ℓ=C₁₈(Hϱ)^{1/2}. The gain wins iff δ ≤ c·H/ϱ. So δ=c₂₇²ν₁, where c₂₇ depends only on c₁₁, γ₀, C₁₈ (and absolute constants).
2. The multiplier must be ≤2^{−5n_T} on the part of the spectrum outside 𝒮_rem. The demand per unit of type is 5n_T/(τϱ)≈20c₂₅/c₂₇²=:Q, **independent of ν₁, r, ϱ**.
3. The localisation to |ξ−ξ₀| ≤ D_\*ϱ costs type ≈τ with D_\*=D_\*(Q). So the number N₅ of circles that have to be treated depends on Q only.
4. For one circle at distance ≥κ₀ϱ, F_C has kernel radius q₁/ϱ and is ≤16ν₁/κ₀ on C^{(2H)}. Its decay per unit of type is log₂(κ₀/16ν₁)/q₁→∞ as ν₁→0 (a circle is a polar set). So N₅Qq₁ ≤ c·log(1/ν₁) is achieved by the last choice, ν₁.

The argument would fail if γ₀ or C₁₈ depended on H/ϱ. Lemma 1.3 excludes this: a line stays H-close to a circle of radius r<ϱ only for a length ≤C(rH)^{1/2} ≤ C(ϱH)^{1/2}. It then crosses {H ≤ g_C ≤ 8H} along a comparable length, and there (G2) forbids that it follows another circle.

### 6.2 The iteration in an exact model
Let G be a finite abelian group with unitary Fourier transform F, let D=D₀⊔D₁ and E be subsets of G, and assume (U): supp u⊂D and supp Fu⊂E imply u=0 on D₁. On ℓ²(G^k) let F_k=F^{⊗k}, N₁(ξ)=#{j: ξ_j∈D₁}.

**Claim.** There is q<1, depending only on G,D,E, such that ‖1_{E^k}F_kf‖² ≤ Σ_ξ q^{N₁(ξ)}|f(ξ)|² for all k and all f supported in D^k. So on {N₁ ≥ αk} the norm is ≤q^{αk/2}.

*Proof.* Let T=1_EF1_D. For u supported in D, ‖Tu‖²=‖u‖²−‖1_{E^c}Fu‖². By (U) the kernel of u↦1_{E^c}Fu lies in the kernel of u↦1_{D₁}u; so ‖1_{D₁}u‖ ≤ A‖1_{E^c}Fu‖ with some A ≥ 1. Hence 0 ≤ T\*T ≤ Q:=1_{D₀}+(1−A^{−2})1_{D₁}, and (T\*T)^{⊗k} ≤ Q^{⊗k}. ∎

This is Proposition 3.1 with W=q^{N₁}: the good scales depend on the point, the other scales lose nothing, and there is no union over patterns. (U) is what Lemmas 2.4-2.6 supply, up to ε. In R² the product structure is lost, and the price is the commutator of 6.3.

### 6.3 The commutator term
With B=η̃(D)=B*: ω⁺B²+B²ω⁺=2Bω⁺B+[[ω⁺,B],B]. So M_{i+1}=‖g‖²+2c′‖Bg‖²+c′⟨[[ω⁺,B],B]g,g⟩+c′²‖B²g‖² (norms with weight ω⁺). For a weight that is smooth at the unit scale the double commutator is O(L^{−2}). The error is again c′·O(L^{−2}), as in the text, which obtains it from O(L^{−1}) and Cauchy-Schwarz for a Lipschitz weight.

## 7. Attempts to break the statements
- *Λ a circle:* all scales are circular, 𝒵 is empty, Prop. 3.1 is vacuous. The explicit resonances ±r_j−i(k+1/2) give the gap 1/2; no contradiction.
- *Λ a Cantor subset of a circle:* there are no circles in Λ, all scales are non-circular, and (G4) correctly excludes long segments near Λ. Prop. 3.1 applies with every α<1.
- *Totally geodesic boundary, infinitely many circles:* tested on tetrahedron reflection groups (Section 8).
- *Orthogonal lines at all but a fraction α of the scales, with scales depending on the point:* the natural counterexample to Prop. 3.1. Section 6.2 and the numerical model show decay for every α>0.
- *A circle of radius slightly below ϱ through ξ₀:* allowed by (2.2), not removed, and treated by Lemma 1.3 (3). *A circle at distance exactly κ₀ϱ:* removed, while F_C(ξ₀)=1.
- *Two orthogonal circles in Λ:* points near the crossing are circular, so they are not in 𝒵; the linear Prop. 3.1 does not meet the bad pair.
- *Λ close to the sphere:* ν₀,c₁₁ degenerate, but Γ is fixed. *Apollonian groups* have tangent circles, but also parabolics; X is not compact and Prop. 1.1 does not apply.

None of these breaks a statement.

## 8. Numerical checks (evidence only, not proof; folder `checks`, names that begin with `audit1-`)

| Script | Result |
|---|---|
| lemma13_numbers, lemma24_FC, lemma24_constants, identities | Numbers in (1.1), bounds for F_C, constant chain of Lemma 2.4 (12 random sets), matrix identities, (0.1), (5.3), (5.4), covering by caps: confirmed. |
| tetra_circles | Reflection groups of the regular hyperideal tetrahedron, dihedral angles π/4, π/7: min \|⟨v,v′⟩\| over different bounding circles 1.707, 1.123 (tangent would be 1). |
| lemma13_test, lemma13_control | Same limit sets. After removal of the circles of radius ≥ϱ, the least fraction of good points on segments of length 4(Hϱ)^{1/2} is 0.22-0.63 for ϱ/H=4,16,64, without decay in ϱ/H. Without removal it is 0 on short segments along large circles. |
| prop31_model | DFT on (Z_N)², N=4^k, frequency set with vertical lines, X with horizontal lines. α=0: norm 1.000. α=1/2: 0.980, 0.958, 0.938 for k=2,4,6. α=1: 0.938, 0.879, 0.824. |
| onescale_test | Direct test of (2.10): **inconclusive**. For A² ≤ 10³ the best ε² is 0.93-0.99 near circular and near non-circular points. No contradiction: A=e^{CR} in the lemma is far larger. |
| fup_circles | Norm of 1_X𝖡1_X, X=Λ(h): one circle, exponent 0.50; two orthogonal circles, local exponents 0.293, 0.276, 0.263, 0.255 (limit 1/4, as in (E3)). |
| fup_gasket2 | Tetrahedron groups: no decay for h ≥ 2^{−8}. Angle π/7: local exponents 0.11-0.13 at h=2^{−11} (4 windows). Angle π/4: 0.03-0.07 at h=2^{−10} (3 windows). |
| e2_check | ‖𝒯‖²/(hρb′)^{1/2} between 5.3 and 8.2 for all radii, lengths and h tested; consistent with the bound behind (E2). |
| lemma62_test | Lemma 6.2: 300000 random instances, always n′ ≤ 37(G+Λ_N)+12(j₀+αn)+\|W₀\|. |

## 9. Literature and scope
- Tao, arXiv:2403.19550v2, Theorem A.1 (Λ without round circles) and "It is an open problem whether such manifolds have an essential spectral gap": read, quoted correctly. Jin-Zhang-Zhang, arXiv:2601.19663v1 (quasi-Fuchsian groups; Fuchsian case by separation of variables): introduction and statements read.
- Cunningham, arXiv:2609.28853v1 (abstract and excerpts read): the complex hyperbolic analogue; the case of complex circles is called open there.
- Peng-Wu, *Essential spectral gaps beyond the pressure line on convex cocompact real hyperbolic manifolds*, Zenodo, 29 December 2026 (I saw only the abstract): finitely many poles in Re s ≥ δ−ε. In H³ this means Im λ ≥ δ−1−ε, so it gives a gap only for δ<1+ε(M). It does not contain Theorem G. It should be cited.
- Peng-Tang-Zheng, Hexagon 2612.08029v1, 26 December 2026: ball porosity at density a and line porosity at density b of the scales suffice iff a+b>1, for scales that are the same for all points. Prop. 3.1 is different (scales depend on the point, circles are removed). It should be cited.
- Eleven arXiv queries and five web searches on 30 December 2026 gave no result for all convex cocompact hyperbolic 3-manifolds.
- Scope: for elementary groups the resonances are explicit (none for H³; Im λ ≤ −1 for ⟨γ⟩). Λ=Ĉ means that M is closed, and then the question does not arise. Groups with torsion have a torsion-free subgroup of finite index. So Theorem G covers all cases of infinite volume.

## 10. Reading of Sections 4-7 (outside my part, no formal verdict)
Re-derived without finding an error:
- the reduction in 4.1, Lemma 4.2, Prop. 4.3, Lemma 4.4;
- (E0), (E1), (5.2)-(5.4), both cases of (E2), and (5.5) with its four cases. In case (4) θ vanishes on both axes, so the model phase is Ts²r², and Pitt's inequality with exponent 1/4 gives ‖𝒯‖² ≤ Ch^{1/2} for this model: an independent check of (5.5);
- (6.1)-(6.5), Lemma 6.1 (in (L) the exponent is 13n/128>n/20), 6.3, Lemma 6.2;
- the choice of constants in Section 7: C₄₃ depends on Γ only, so s₁ absorbs C₄₃^{#W}; then α, then β_II, then ρ₀. The gain on X_I is ≥(3/8)c₄₅n, with c₄₅ absolute, hence independent of α.

## 11. Not checked
The proofs of Theorem 3 of Dyatlov-Zahl and of Kovrijkine's theorem (statements read only). The note of P402 (`../p402/NOTE.md`) was used only for its quotation (Q3).
