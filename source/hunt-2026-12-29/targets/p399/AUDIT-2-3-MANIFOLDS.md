*Written by an independent AI agent (Grok Bot using Grok Build) about Sections 4 to 7 of the note and the deduction of the spectral gap; it also read Sections 1 to 3. All its corrections are carried out in the paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-3-manifolds.pdf`. No human has checked the proof or this report. sha256 of the original report: a4e853969b7c5339dfba826b6e1fe820a2c0b001c5005daa3eb4b4de1c8a5d48; only names of files are changed here.*

# Audit of NOTE-3-MANIFOLDS.md, Sections 4 to 7

30 December 2026. Object: `NOTE-3-MANIFOLDS.md`, sha256 58367fbf…9414d (checked).

## 1. Verdict

**VALID WITH MINOR FIXES**, for Sections 4 to 7 and for the deduction of the essential spectral gap.

- The fixes (Section 2) are one-line changes of wording. No estimate, exponent or order of constants changes.
- I also read Sections 1 to 3 line by line and found no error. They are the other referee's part, so take this only as a second opinion. I see no gap in the theorem as a whole.
- The theorem answers the question for all convex cocompact hyperbolic 3-manifolds of infinite volume (Section 8). I know of no earlier or simultaneous proof when Λ contains round circles, apart from the case Λ = one circle and the range δ<1+ε₀ covered by other methods.

## 2. Findings

**F1. Lemma 4.2(b), and Section 5, which uses it: a hypothesis is missing (cosmetic).** The cells are allowed to lie anywhere in C. The proof needs |∇ₓ(Φ(x,y)−Φ(x,y₁))| = |y−y₁|/(|x−y||x−y₁|) ≥ c|y−y₁|. This is false for far away cells, and the lemma as written then fails, because far cells can add up coherently. Only cells near B(0,R₀+1) ever occur.
*Corrected text:* "Let A∈𝒜_j and the cells of ℬ⊂ℬ_j lie in B(0,R₀+2), and let |x−y| ≥ c_χ/2 on 2A×B for B∈ℬ." Add the same condition on A, B′ at the start of Section 5.

**F2. Proof of (E3), compactness step (cosmetic).** A point x∈C_z is compared with the point x(s)∈C₁ at the same angle, at distance |z| ≤ h^{1/2}. So |x−y| ≥ c_χ/2 gives only |x(s)−y| ≥ c_χ/2−h^{1/2}.
*Corrected text:* cover {(x,y)∈C₁×C₂: |x−y| ≥ c_χ/3} by the finitely many products. The four alternatives hold for all x≠y, so nothing else changes.

**F3. Section 6.1 (cosmetic).** (6.3) uses 2+κ₁ ≤ 3, i.e. κ₁ ≤ 1. Add "we may assume κ_* ≤ 1 ≤ C₄₁". Also say that αn < j₁−j₀+1, so every x∈X_I has a circular level and K ≥ 1.

**F4. Section 6.4 (cosmetic).** "j₀ ≥ r₀ for n large" is true for n ≥ n₀(ρ,Γ). It is simpler to choose C₅₀ ≥ r₀ at the start.

**F5. Attribution.** Proposition 1.1(ii) is known. See M. Lee, H. Oh, arXiv:2511.09377v3, Theorem 1.7 and the paragraph after it (p. 5): for geometrically finite non-lattices the (d−1)-spheres contained in Λ form a locally finite family with finitely many Γ-orbits. Their Remark 1.5 (p. 4) credits hyperbolic 3-manifolds to McMullen–Mohammadi–Oh and Benoist–Oh. These should be cited. The proof in the file is self-contained, and I found it correct.

**F6. Editorial.** The header says "Status: see the end of the file", but no status is given there. The constant C₅₁ has two different purposes in parts (i) and (ii) of Proposition 4.3; one common large value works.

**Optional improvement.** The logarithm in (5.5) and (E3) is not needed (Section 5.1 below).

## 3. Line-by-line check of Sections 4 to 7

**4.1 Reduction.** Correct.
- The stereographic factors and |γ′|^{±iT/2} are unimodular, and the Jacobians are smooth on compact sets.
- Finitely many γ suffice, by compactness of supp χ₀∩(Λ×Λ). A geodesic that meets a fixed compact set has end points at Euclidean distance ≥ 2c_χ.
- Replacing C₁C_γh^{ρ′} by h^ρ with ρ<ρ′ is allowed, since Definition 1.1 lets us choose ρ′<1.

**Lemma 4.2.** Correct with F1.
- (a) Each scaled derivative gives a factor 2^{-j}T·O(2^{-(n−j)}) = O(1). The S*S kernel is O(h^{-2}(1+|y−y₁|/h)^{-3}), and Schur's test applies.
- (b) 2^{-j}T|y_B−y_{B₁}| ≥ c|y_B−y_{B₁}|/2^{-(n−j)}, and the matrix (1+|k|)^{-3} on Z² is summable.
- (c) is an identity.

**Proposition 4.3(i)** (non-circular scales of y between h and h^{1/2}). Correct.
- Tb² ≤ 4, so the quadratic remainder is a bounded symbol, and its Fourier series in Y converges.
- n′ = j₁−m−C₅₁ ≥ 3n/8−C. At most C₅₁+1 scales are lost, so more than αn/2−C ≥ (α/2)n′ remain.
- X₁ lies in the Ca-neighbourhood of the model set −m_{y₀}(Λ), t_min ≥ c2^{C₅₁}a and t_max ≤ 1. So (G3) gives the holes with r₁ = ν₀/2.
- The factor M^{-2}h^{-2} is bounded.

**Proposition 4.3(ii)** (non-circular scales between h^{1/2} and 1). Correct.
- 1/(aM) ≤ πb, and m_{x₀} is bi-Lipschitz there. So the discs have bounded overlap and ‖f₁‖² ≤ Ca²Σ|c_B|².
- t_min = πh2^{j₀} ≥ πh2^{C₅₀}(2h)^{-(1−ρ)} ≥ 2^{C₅₀}h^ρ. So X = Λ(h^ρ) has holes at all scales used. This is where neighbourhoods with ρ<1 enter.
- Condition (b) follows from Lemma 4.4 with a loss of C(κ₂) scales.

**Lemma 4.4.** Correct. If ρ_C<s, then ρ_{C̃} ≤ 2L₀s+2L₀²κs′ ≤ s′/2, a contradiction. The rest is the bi-Lipschitz bound.

**(5.1), (E0), (E1).** Correct. Terms with β′≠0 gain 2^{-w}, which pays for Cauchy–Schwarz over ≤ 2^{2w} cells. The terms with β′=0 use Lemma 4.2(b) for (E0) and Sobolev's inequality for (E1).

**(5.2).** Correct. The averaging over the arcs J_B is legitimate because Tab ≤ C. The scaling is a′/(ba²) = 2^{-w}a/(2^{-w}b′a²) = 1/(ab′).

**(5.3), (5.4).** Re-derived, and checked at 40 digits.

**(E2).** Correct and sharp (Section 7).
- For the small circle, |g_{C_z}(y)| ≥ c/ρ. Both cases give |K| ≤ C(hρ/|r−r₁|)^{1/2}.
- (ab′)^{-1}(hρb′)^{1/2} = (hρ/(a²b′))^{1/2} ≤ (2^{-w}ρ/a)^{1/2}, because h/(ab′) ≤ 2^{-w}.

**(E3).** Correct with F2.
- Alternatives (1) to (4) are exhaustive.
- For C₁=C₂ the mixed derivative is 1/(4ρ²sin²((s−r)/2ρ)) ≠ 0.
- Case (4) is exactly the case of two circles that cross at a right angle.
- The factorisation ∂_sθ = (r−r₀)G₁ holds. Van der Corput applies because r and r₁ are on the same side of r₀.

**6.1.** (6.1) to (6.4) are correct.
- The maximality of e_x(C_k) gives r_k>b_{k−1}. This is the key point: a circle that is "old" when x changes to it must have crossed the previous circle near x.
- The number of N-steps is ≤ αn+K−1. The number of patterns is ≤ 2^{ϵ(s₁)n} with ϵ(s₁)→0.

**(6.5) and Lemma 6.1.** Correct.
- (G1) is applied with D=5 at the scale 2^{-i}. For D-windows, C_{k−1} has radius ≥ 2^{-b_{k−1}} > 2^{-r_k} ≥ 2^{-i}, as needed.
- In (L), w ≥ ¾(n−2j₀) ≥ 45n/64 and h^{1/2}/(ab′) ≤ 2^{n/2−w} ≤ 2^{−13n/64}. So ‖𝖳‖ ≤ Cn^{1/2}2^{−13n/128}+C2^{-0.35n}, which is better than 2^{−n/20}.

**6.3.** Correct. Different pairs (A,B′) use disjoint indices, so the norms multiply. The constant C₄₃ that enters once per window depends only on Γ, not on χ, κ₂ or α.

**Lemma 6.2.** Correct. The delicate case is (γ). Let W₁ be a bad window to the left of W in the same S_k. The y-type must change at its right end, so that end is n−b̂_{l₁} with l₁ ≥ 2, and |W₁| < 2|R′\_{l₁}|. The R′_{l₁} are disjoint, lie in [b_k,i] and consist of D- or N-steps. Hence i−b_k ≤ 3(G_k+Λ_k). With explicit constants the proof gives

  n′ ≤ 37(G+Λ_N) + 12(j₀+αn) + |W₀|,

so c₄₅ = 7·10⁻⁴ is admissible, and it is absolute.

**Section 7.** Correct. The order of choices is

  Γ → c_χ, c₀, N(·), ν₀, L₁, c₁₁, κ_*, C₄₁ → κ₁, c₂₃, r₀, C₄₃ → s₁, κ₂ → α → β_II → ρ₀ → ρ → n₀,

and there is no circularity. The exponent is −(3/8)c₄₅n plus a constant, slightly better than claimed. The gain on X_I does not depend on α.

**Deduction of the gap.** Correct.
- Dyatlov–Zahl, arXiv:1504.06589v3, Definition 1.1 (p. 4) and Theorem 3 (p. 5), are quoted correctly.
- Theorem 3 holds for every convex cocompact quotient Γ\Hⁿ, Γ⊂PSO(1,n). It has no condition on δ, and evenness at infinity is automatic (p. 28).
- For n=3 the normalisation (2πh)^{-1} and the spectral parameter match. The theorem also gives the resolvent bound (1.3) of that paper.

## 4. Interfaces with Sections 1 to 3

**Use of the statements.** Each one is used in the form in which it is proved.
- Proposition 3.1 is used with Λ′=Λ and with Λ′=−m_{x₀}(Λ), |x₀| ≤ R₀+1. In both cases I checked 𝒵⊂B(0,3/(2c_χ)), t_minM→∞, (a), (b) and the holes in X₁.
- The crossing property is used at w=x∈X. This is allowed, since dist(x,Λ) ≤ h^ρ is far below the scale used.
- (G1), (G3) and Proposition 1.1(ii) are used within their ranges.

**My reading of Sections 1 to 3.** I checked in particular:
- the unipotent argument in Proposition 1.1. No theorem of homogeneous dynamics is quoted there. The argument uses compactness of X=Γ\𝒴, not finite covolume;
- the compactness arguments for (G0) to (G4), in particular that a set which looks like a long segment at one scale lies near a full circle of Λ, and the elementary inequalities in Lemma 1.3;
- the budget for the kernel supports in Lemma 2.4. It is linear in ν₁ on both sides, and the factor Θ ~ log(1/ν₁) decides. D_*, N₅ and q₁ do not depend on ν₁;
- the step M_{i+1} ≤ (1+C₄₀c′(C₃₅ε²+L^{-2}))M_i. Error and gain are both proportional to c′, and ε, L are chosen after α but before A and c′. So the errors are smaller than the gain on average over the levels, although the good scales depend on the point.

## 5. Second derivations

**5.1 (E3) by a normal form.** I regard the pairs of large circles as the most critical step of my part. Up to unimodular factors of x and of y and smooth Jacobians, |x−y|^{iT} is invariant under Möbius maps.

*Two circles that cross at P, Q with angle ω.* Send P→0, Q→∞, so x=±e^p and y=±e^{iω}e^q. Then

  log|x−y| = (p+q)/2 + F(p−q), F(u)=½log(2cosh u∓2cos ω), F″(u) = (1∓cos ω cosh u)/(2(cosh u∓cos ω)²).

Near (P,Q) the arc length variables are e^p and e^{−q}, up to smooth factors. So the operator is a truncated convolution in u=p−q with kernel e^{−|u|/2}e^{iTF(u)}.
- *ω=π/2:* F″=1/(2cosh²u) ≥ ½e^{−2|u|}. Van der Corput on j ≤ |u| ≤ j+1 gives min(e^{−j/2}, CT^{−1/2}e^{j/2}). The sum over j is ≤ CT^{−1/4}.
- *ω<π/2:* F″ has only simple zeros, and the norm is O(T^{−1/3}).

*Disjoint circles.* They become concentric, F(u)=½log(2cosh ℓ−2cos u), again with simple zeros: O(T^{−1/3}).

*Equal circles.* Send the circle to the real line. The phase is T log|p−q| with |p−q| bounded below, and the second derivative of log|u| has no zero, which gives O(T^{−1/2}).

*The circles C_z, |z| ≤ h^{1/2}.* A right angle changes by O(|z|). The lower bound for F″ survives, with a smaller constant, for |u| ≤ log(c/|z|); the rest contributes ≤ C|z|^{1/2} ≤ Ch^{1/4}. In the other cases the zeros stay simple.

This proves ‖𝒯_z‖² ≤ Ch^{1/2}, which is (5.5) without the logarithm. The exponent is optimal at right angles.

**5.2 (E2) by Bessel decay.** Let x=z₀+Re^{iσ} be on the small circle and w=1/(y−z₀). The phase difference for y and y₁ is −TR|Δ|(cos(σ+α)+O(R)) in C², where Δ=w−w₁ and α=arg Δ. So |ψ′|+|ψ″| ≥ cTR|Δ|, and |K| ≤ CR(TR|Δ|)^{−1/2} = C(hR/|Δ|)^{1/2} with |Δ| ≥ c|y−y₁|. The main term is 2πR·J₀(TR|Δ|). No case distinction is needed.

**5.3 No tangent circles, from local finiteness.** Suppose C≠C′ in Λ are tangent at ξ. Let p_t→ξ along a ray in P_C, so dist(p_t,P_{C′})→0. Move p_t by γ_t∈Γ into a compact set F. By Proposition 1.1(ii) the pair (γ_tC,γ_tC′) takes finitely many values, so it is constant along a sequence t→∞. Then the two planes have a common point in F, which is impossible for tangent circles. So Proposition 1.1(i) also follows from the literature quoted in F5.

## 6. Attempts to break the theorem

- **Fuchsian lattice, Λ a circle.** Almost all points are in one window W₀. Case (1) of (E3) gives exponent about 1/2, in agreement with the exact gap 1/2 (Jin–Zhang–Zhang, arXiv:2601.19663v1, Propositions 3.14 and 3.16).
- **Cantor subset of a circle.** 𝒞_Λ=∅, every scale is non-circular, and Proposition 4.3 applies to all of X.
- **Totally geodesic boundary.** There are infinitely many circles, but they are locally finite and never tangent. (E3) needs only that finitely many of them have radius ≥ c₂₃/4.
- **Two circles at a right angle.** This is the worst pair; the gain h^{1/4} is attained and positive. Short windows of such a pair really have no gain, and the proof does not claim one.
- **Points that switch circles at all scales.** Each circle is followed for ≥ s₁ levels. The loss from patterns, blocks and N-steps is O((log s₁)/s₁+α)·n against c₄₅n.
- **Λ close to the sphere.** Only the constants get worse.

I found no counterexample to any lemma, apart from the literal reading of Lemma 4.2(b) in F1.

## 7. Numerical checks (floating point; evidence, not proof)

| Test | Result |
|---|---|
| (5.3), (5.4), gradient formulas, 2000 random configurations | errors < 10⁻³⁸ |
| Two-dimensional blocks: circle of radius 2^q·a against an orthogonal line, w ≤ 9 | constant until w ≈ q+3, then log₂-slope 0.249; this is the shape (w−(i−r_k))/4 of Lemma 6.1(S) |
| Orthogonal circles, h = 1/100 to 1/1600 | ‖𝒯_z‖²/(h^{1/2}log(2/h)) between 2.8 and 3.9 |
| Corner operator of 5.1, T = 10³ to 10⁶ | T^{1/4}·norm = 2.33 at a right angle; exact Mellin constant 2.329 |
| Lemma 6.2, 1.6 million random patterns | explicit inequality always true; worst observed ratio 4.1 (the proof allows 36) |
| Inequalities (1.1) and the multiplier F_C of Lemma 2.4 | true in all tests |
| Discrete model of Proposition 3.1 on Z/3ⁿ, n ≤ 7: holes at half of the levels, the levels depending on the point | norm falls from 1 to 0.75, about as for common levels |
| Right-angled dodecahedral group with one reflection removed (Λ contains circles that cross at right angles): 2913 planes with boundary in Λ | no tangent pair, as Proposition 1.1(i) says |
| Section 6.1 run on that limit set, down to scale 2⁻⁹, 48000 points | (6.2) never violated; whenever an "old" circle is taken up, it meets the previous one at a point q near x, with dist(x,q)·2^{e+1} ≤ 2.3κ₁ |
| Carpet limit set (truncated tetrahedron, angles π/7, box dimension about 1.41), h = 1/50, 1/100, 1/200, 1/400 | norms 0.763, 0.763, 0.688, 0.638 |
| Norm of 1_X𝖡1_X for the dodecahedral group (δ about 1.9) | not conclusive, see below |

In the last test the norm still rises, from 0.51 to 0.78, for D/h = 24 to 280, where D is the distance of the two crossing points. The norm for the full squares rises too, from 0.54 to 0.89. The ratio falls from 0.94 to 0.88. The range of h is too small to see a decay when β is this small.

Scripts and outputs are in the folder `checks` (names that begin with `audit2-`).

## 8. Scope and literature

**Scope.** The theorem covers every torsion-free non-elementary convex cocompact Γ⊂PSL₂(C) with Λ≠S². The elementary cases are trivial: H³ has no resonances, and for cyclic groups δ=0 and the standard gap is 1. For groups with torsion or with orientation-reversing elements, pass to a finite torsion-free orientable cover, to which resonant states lift. So Tao's question (arXiv:2403.19550v2, p. 15: "It is an open problem whether such manifolds have an essential spectral gap") is answered in dimension 3. It stays open in higher dimensions. β is not computed and will be extremely small.

**Earlier results.**
- Tao, Theorem A.1 of the same paper: no round circle in Λ.
- Jin–Zhang–Zhang: quasi-Fuchsian groups, and Λ = one circle.
- The Patterson–Sullivan gap for δ<1, and Backus–Leng–Tao, arXiv:2302.11708, for Zariski dense Γ with δ<1+ε₀(Γ). For this one I read the abstract and the version in Tao's thesis, Theorem 4.1.6.

**Related work.**
- Hexagon 2612.08029v1 (Peng–Tang–Zheng) proves an uncertainty principle for non-consecutive porous scales with global densities a+b>1. Proposition 3.1 is the case a=1, b=α, but with scales that depend on the point. It is consistent with their threshold.
- Badalucco–Franchi (arXiv:2612.35433v1) announce another simple proof of Cohen's theorem by Z. Li and Z. Tao. I found no statement about circles there.

**Search.** arXiv listings, Hexagon and a web search on 30 December 2026.

**What I did not check.** I relied on Theorem 3 of Dyatlov–Zahl (statement, and the reduction in their Section 4.4, read; the microlocal calculus not re-proved) and on Kovrijkine's theorem in the form quoted by Badalucco–Franchi (their sketch of proof read).
