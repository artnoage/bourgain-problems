*Written by an independent AI agent (Grok Bot using Grok Build) about Section 9 of the paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-manifolds.pdf`, in the version with the sha256 given below. The published version contains the corrections. No human has checked the proof or this report. sha256 of the original report: cdf1eb81f0acb1416ab48bf48e21cd69675cb4d8d7751470e436247c4fd75fbd; only names of files are changed here.*

# AUDIT of Section 9 (Theorem 6) of "An essential spectral gap for every convex cocompact hyperbolic manifold of infinite volume"

30 December 2026. Object: `p399-essential-gap-convex-cocompact-hyperbolic-manifolds.tex`, sha256
`5d810b2e9d1e63207b3c4e78cc71439d708a971cd249d4454e87538e0bae86ae` (the expected value), and the PDF (52 pages, no unresolved
references). My part: Section 9 and what it uses, that is Section 3, Lemma 5.1, Sections 8.1 to 8.3. Numbers of statements and
formulas are those of the PDF; "l." is a line of the .tex. **[N]** marks numerical evidence, which is not proof and on which no
verdict rests.

## 0. Verdict

**My part as a whole: VALID.** I re-derived every statement line by line and found no error and no gap. There are four optional
editorial remarks (Section 1); none of them affects a statement or a proof.

| statement | l. | verdict |
|---|---|---|
| (3.1)–(3.3), Lemma 3.1 (a)–(d), Section 3.2 | 369–432 | VALID |
| (5.1)–(5.3), Lemma 5.1 (a), (b), (c) | 581–617 | VALID ((a), (b) use Proposition 4.1(a), which belongs to the other referee) |
| Theorem 4 | 1218 | statement used correctly; its deduction in Section 10.1 from Theorem 6 and Proposition 8.2 is VALID (Proposition 8.2 itself: other referee) |
| Corollary 5 (from Theorem 4) | 1232 | VALID |
| Theorem 1 from Theorem 4 (Section 8.1) | 1255 | VALID |
| Section 8.2, (8.4)–(8.11) | 1269 | VALID (remark E1) |
| Lemma 8.1 (a), (b) | 1329 | VALID |
| **Theorem 6** | 1527 | **VALID** |
| (9.1) | 1548 | VALID |
| Lemma 9.1 (inversion) | 1554 | VALID |
| Lemma 9.2 (almost orthogonality) | 1586 | VALID |
| Lemma 9.3 (block norm) | 1614 | VALID |
| Lemma 9.4 (thin sets) | 1645 | VALID |
| Lemma 9.5 (a sphere is thin on every line) | 1702 | VALID |
| (9.8), (9.9), Lemma 9.6 (factorisation) | 1730–1771 | VALID |
| (9.10)–(9.12), names and patterns | 1773–1799 | VALID |
| Lemma 9.7 (lost stages) | 1804 | VALID |
| Lemma 9.8 (short windows) | 1840 | VALID |
| Lemma 9.9 (young spheres) | 1856 | VALID |
| Lemma 9.10 (two large spheres) | 1885 | VALID |
| Lemma 9.11 (positive density) | 1931 | VALID |
| (9.15), (9.16), end of the proof | 1962–1980 | VALID |
| Remark after the proof (general families) | 1982 | correct (remark E4) |

## 1. Findings (all editorial and optional)

**E1 (l. 1274, Section 8.2).** ℕ={1,2,…} by l. 278, so for ½<h<1 there is no n∈ℕ with 2^{-n-1}<h≤2^{-n}, and 𝒳_h(κ,α) in
Theorem 6 is not defined for these h. Harmless, since the estimate is trivial there.
Corrected text: "Let n≥0 be the integer with 2^{-n-1}<h≤2^{-n}."

**E2 (l. 219 and l. 1535, two informal sentences).** "Nothing is needed about S′" is slightly too strong. Lemma 9.5(a) needs that S′ is
followed by y in the block and is flat at the scale b′ (b′/rad(S′)≤1/L). In the proof this is automatic because only half of the window
is used. The precise sentence after Lemma 9.5 (l. 1720) is correct.
Corrected text: "Nothing more is needed about S′; it is flat on the cubes that occur in the first half of the window, because y follows
it to the end of the window."

**E3 (l. 1695, proof of Lemma 9.4(b)).** Lemma 9.2(b) asks for bounds of p(x,y) for all x∈A, but b′𝒲φ^x is bounded only for x∈𝒢_m.
Add: "(with p=0 for x∈A∖𝒢_m; F vanishes there)".

**E4 (l. 1983, Remark).** Correct, but one should say that (9.1) is then assumed for all dyadic cubes of side ≤1 with some number N₀, and
that ε₁, ε₂ and C depend on d, N₀, c_Γ and on the bounded set (through R₀≤K in Lemma 9.10) instead of Γ.

## 2. Line-by-line check

**Section 3.** (3.2): expand g(z+w); |az+b|²=a·g(z)+|b|²−ae. (3.3): the coefficients are ϱa, n_g(z), ϱ^{-1}g(z), so the form is
|n_g(z)|²−a·g(z)=[g,g].
Lemma 3.1, finite radius, centre 0, S={x∈P:|x|=r}: g=0 on S iff b⊥P and e=−ar², so [g,g]=|b|²+a²r², |n_g(x)|²=[g,g] on S, the vectors
n_g(x)=ax+b fill ℝx⊕P^⊥=N_xS, and |a|≤1/r. D_S(y)²=(|y|²−r²)²/r²+4|y_N|² and r²D_S(y)²=(|y|²+r²)²−4r²|y_P|²=dist²·maxdist²,
r≤maxdist≤dist+2r. This gives (b) and (c). (d): 0=g(x₁)=2⟨ν,x₁−x₀⟩+a|x₁−x₀|². Infinite radius: a=0, b∈P^⊥, D_S=2dist. All correct.
Section 3.2: the spheres whose hull meets F are the images of one sphere under the compact set {g: gq₀∈F}, q₀ a point of its hull. Correct.

**Lemma 5.1.** (a) On the half circle over [z,z′], |z−z′|=r≥½diam Λ, the point of height ϱ≤r/2 has s(r−s)=ϱ², s≤2ϱ²/r≤ϱ, so its distance
from (z,ϱ) is ≤1. For r/2<ϱ≤1 everything stays in a compact set. For μ=±ι_{x₀} the horizontal distance is
r(r^{-2}−(r²+ϱ²)^{-1})≤ϱ²r^{-3} and the height lies between ϱ/(r²+1) and ϱ/r². Correct. (b) r₁−(r₁²−1)^{1/2}≤1 for r₁≥1, so hull(S₁) meets
F_D, and local finiteness gives N_Γ(D). (c) The compactness argument is correct.
(9.1): 3Q has diameter 3√d·s<4√d·s, z∈Λ∩3Q satisfies |z|<R₀<4/c_Γ, ϱ=s∈(0,1]. N₀=N_Γ(4√d) does not depend on K.

**Section 8.1.** The change of variables with |γx−γy|=|γ′(x)|^{1/2}|γ′(y)|^{1/2}|x−y| gives the factor (|γ′(x)||γ′(y)|)^{-d/2} and unimodular
functions; χ′ satisfies (8.2); ς′h^ρ≤h^{ρ₀} for small h because ρ>ρ₀. The part χ_(∞) disappears for small h by compactness.
Stereographic projection: the formula for |y−y′| and the isometry with j^{1/2} are correct; ρ=(1+ρ₀)/2 depends only on Γ.

**Section 8.2.** 2^{-n}T=2·2^{-n}/h∈[2,4). (8.5): a point of 10A has distance ≤5.5√d·s_Γ<0.07c_Γ from a given point of A. (8.8): signs
correct. (8.9) is an identity from (5.2), (8.10) by integration over the segment. (8.11): the field ∇ψ/|∇ψ|² is λ^{-1} times a field with
bounded derivatives up to order d+1, for which d+2 derivatives of ψ are needed; this is what is assumed.

**Lemma 8.1.** (a) 2^{-j|k|}T|∂^k(Φ(x,y)−Φ(x,y_B))|≤4C_k for k≠0, S_k^*S_k has a kernel ≤C_χh^{-d}(1+|y−y′|/h)^{-d-1}, Schur. (b) A
derivative of ṽ_B costs 2^j; the term is ≤C(2^{-j}T|y_B−y_{B₁}|)^{-d-1}, and 2^{-j}T·2^{-(n−j)}≥2. The constant in (b) does not contain χ.

**Lemma 9.1.** Divide (3.2) by |x−y₀|². {t:|q|≤ε} has measure ≤2(2ε/|g(y₀)|)^{1/2}≤3(ε/|g(y₀)|)^{1/2}.

**Lemma 9.2.** (a) The y₀-phases cancel; amplitude derivatives O(a^{-|k|}) since a≤1; aT|y_B−y_{B₁}|≥2|y_B−y_{B₁}|/b. (b) |𝗄|≤Cb′^d(1+b′T|x−x₁|)^{-d-1},
integral ≤CT^{-d}≤Ch^d. The points used lie in 10A×10B′, where |x−y|≥½c_Γ.

**Lemma 9.3.** (a′∂)^k(e^{iφ_B}v_B)=Σ e^{iφ_B}·(polynomial in (a′∂)^mφ_B, m≠0)·L^{-|l|}(a∂)^l v_B, and a′Tb′<4. For |l|>2d Cauchy–Schwarz over L^d cubes
costs L^d and L^{-2|l|} pays: L^{d−2(2d+1)}=L^{-3d−2}≤L^{-2d}. For |l|≤2d there are s₀=⌊d/2⌋+1≤d derivatives left (2d+s₀≤3d), 2s₀>d makes the
Fourier series summable, and its exponentials do not depend on B. m(A′,B) is constant on A′, so derivatives do not see the cut-off. The constant depends
only on Γ. (There is no loss of derivatives: the same norm (8.12), scaled by the side, stands on both sides.)

**Lemma 9.4.** (a) φ_B=T(−⟨y_B−y₀,ι_{y₀}(x)⟩+r_B), |∂^kr_B|≤Cb′²≤Cb because b′≤1/L. With 𝒲=(Dι_{y₀})^{-1}ν′: a𝒲φ_B=aT(−⟨y_B−y₀,ν′⟩+𝒲r_B)=O(1) with
all derivatives, since aTb<4. Lemma 9.2(a) for ηU and for a𝒲(ηU)=(a𝒲η)U+iηΣ…; on lines sup|u|²≤∫(a^{-1}|u|²+a|∂_tu|²). (b) Duality, Sobolev on
B, |∂_y^kr^x|≤Ca²≤Ca′ because a≤1/L, b′Ta′<4, and b^{-d}h^d≤a^d because h≤ab. Correct.

**Lemma 9.5.** (a) p∈S′∩3B: |⟨p−y₀,ν′⟩|≤Cb′²/r′≤Cb′/L=Cb. On 𝒢_m: dist(x,S)≤Ca′, r≥a′, so |g(x)|≤D_S(x)≤Ca′; Lemma 9.1 with leading coefficient
|g(y₀)|=D_S(y₀) gives δ=C(a′/D_S(y₀))^{1/2}, and (δ/a)^{1/2}=C(a′/(a²D_S(y₀)))^{1/4}. (b) The same with x, y exchanged. (c) g(x₀)=0, so g(y)/|y−x₀|² is affine in
ι_{x₀}(y) with gradient 2ν, and |g(y)|≤C(τ+b)/r₀. Correct for all dimensions of S and S′.

**Lemma 9.6.** Every (A,B) belongs to one block and every (A′,B′) to one block of a step, so the inequality for one step has no multiplicity. The formula for v^i is
exact, with μ_i constant in x on each A∈𝒜_{τ_i}; so v^i∈H^{3d}. For x∈𝒳₁, y∈𝒳₂, χ(x,y)≠0 all factors "active" are 1. First step Lemma 8.1(a), last step
Lemma 8.1(b). 𝒳₁, 𝒳₂ may be arbitrary Borel sets: 1_{𝒳₂} is absorbed in f and 1_{𝒳₁} is applied at the end.

**Section 9.5.** Follow-sets are [u(S),v] and [v′,u′(S)] because 3A_{j+1}(x) decreases and 3B_j(y) increases. (9.10), (9.11): u(S)−1∈𝕁 resp. u′(S)+1∈𝕁 violates the radius
condition; h_*K^{N−2}≤K^{-2}. S∈𝒮(A_u(x)) and S∈𝒮(B_{u′+1}(y)) hold. The sphere S_𝐜(A) is the same for all x∈A∩𝒳_Π because the name is read in the
cube Â of the birth index, which contains A. (9.12): 2^{N₀} possible sets of births and 2^{N₀} possible sets of deaths at each stage.

**Lemma 9.7.** ϱ_j∈(K^{-j-1}/(2κ),K^{-j-1}/κ]: dist(x,S)<K^{-j-1} and rad(S)>K^{w₀−j}, so x follows S on [j−w₀,j]. For y: dist<h_\*K^j, rad(S)>h_\*K^{j+w₀+1}, so y follows S
on [j,j+w₀]. ϱ_j, ϱ_j′≥h_\*. #𝓛≤2αn+C′(κ,K), 2αn<(N+1)/10000.

**Lemma 9.8.** If j₀−1 and j₁ are not lost, [j₁−w₀,j₁] and [j₀−1,j₀−1+w₀] both contain [j₀−1,j₁], against maximality. At the ends: j₀=2 or j₁−1=N−3 gives I⊂𝓛.

**Lemma 9.9.** (Y1): σ=j₀, L=K^{⌊w/2⌋}, b′/rad(S′)≤K^{σ′−j₁}≤1/L, b′≤K^{-(N−σ′)}≤1/L, rad(S)≥a; rad(S)<K^{-2}, so D_S(y₀)≥c/rad(S); rad(S)<aK^{1+w/10}. Exponent
¼(1+w/10−⌊w/2⌋)≤−w/20 for all w≥20. (Y2) is the mirror image with rad(S′)<h_*K^{u′+2}=b′K^{1+δ₊}. L^{-d} is smaller. Correct.

**Lemma 9.10.** w>(5/6)(N−4). For every step that meets [j₀,j₂] one of Â and B̂ is fixed in each block, see 3(b). ε=1: dist(y₀,S)≥½K^{-w/5}, D_S(y₀)≥cK^{-1−w/5},
exponent ≤1−w/20. ε=0: r₀=K^{-2}, τ=K^{-w/5}, 1/b′≤K^{3+w/10}, exponent ≤3−w/20. And 3−(N−4)/25≤−N/60 for N≥136.

**Lemma 9.11.** See 3(e) and 5.2. Numbers: ⌊w/10⌋≥w/15 and w+w\*≤16w\* for w≥20; 49·41/5000=0.4018; (0.59N−4)/49≥N/90 for N≥88.

**End.** 1/270·1/20=1/5400 and 1/5400−1/21600=1/7200; K^{-N}<2Kh. Correct.

## 3. Answers to the points that need special care

**(a) Factorisation, norms, constant per step.** Exact (Lemma 9.6). The constant of a step comes from Lemma 9.3 and depends only on Γ: not on K, not on L (the length), not on σ
(the position; only the separation, a, b′≤1 and 2≤aTb<4 are used). A transparent reason: if m=m₁⊗m₂, then 𝐓_m=M₁𝐓₁M₂, where M₁, M₂ are multiplications by m₁(A′), m₂(B)
and have norm ≤1. So all product masks are controlled by one number, the norm of the full block 𝐓₁. The sets that are cut out never matter.

**(b) Product form: yes, everywhere.** "(A,B) active" depends in a block only on B, "(A′,B′) active" only on A′. In Lemma 9.9 m_s=1. In Lemma 9.10 the only further cut-off is
e(Â,B̂)=ε. If σ∈[j₀,j₂], then Â⊃A is fixed and B̂ depends on B only; if σ′∈[j₀,j₂], then B̂⊃B′ is fixed and Â depends on A′ only; one of the two always holds
(also for s_\*, where σ∈{j₀,j₂}). For s_\* with ε=1 the bit is even constant on the block. The pattern cut-offs 1_{𝒳_Π}(x)1_{𝒳′_{Π′}}(y) are products globally.
Product form is really needed: [N] for an adversarial non-product mask 𝖭(m)=2.2, 3.0, 5.1 for L=4, 8, 16.

**(c) Patterns.** At most 4^{2N₀N} pairs, N₀=N_Γ(4√d) independent of K, κ, α. The count uses only that at every stage at most N₀ spheres are followed, and that a
sphere is born at the stage determined by its radius.

**(d) The gain for one window.** Each gain uses one function g∈𝒱_S and one normal vector of the other sphere.
- *Different dimensions:* harmless; a normal vector exists because all dimensions are ≤d−1.
- *S=S′, S⊂S′, y near S:* in (Y1), (Y2) the young sphere has radius <K^{-2}, and the other point is at distance ≥c_Γ/4 from it. In (Y3) y may be near S; then case ε=0 is used,
which needs only the direction ν∈N_{x₀}S.
- *Right angle, degenerate form:* ⟨R_ων,ν′⟩=[g,g′]+g(y)g′(x)/(2|x−y|²) (ω the direction of x−y, R_ω the reflection) may vanish. The proof never uses this number. If both spheres are old and it
vanishes, a block has no gain at all ([N] 𝖭(m)=1.85 for L=8,…,128). The proof claims no gain there: these are the bad windows.
- *Very different size:* only an upper bound for the radius of the *young* sphere and a lower bound rad(S′)≥b′L for the other one are used; the second holds since y follows S′ to the
end of the window and only the first half is used.
- *Band-limitation after inversion:* the frequency of x↦e^{iφ_B} in the direction ν′ of the coordinate ι_{y₀}(x) is T⟨y_B−y₀,ν′⟩=O(Tb)=O(1/a). The quadratic remainder is O(Tb′²)=O(Tb)
because b′≤1/L; this holds because σ′ has distance ≥⌊w/2⌋ from N.

**(e) Bad windows, ends of the range.** I\*⊂[v′,u′] or I\*⊂[u,v], so I\*⊂𝕁. The new x-sphere has u₁>j₀≥2, so it is not large and (Y1) applies; the new y-sphere has u₁′<j₁−1≤N−3, so (Y2) applies.
The argument works for whatever pair was fixed for the window Ĩ: its x-sphere is alive at i, hence u₁≥u_\*, and the left end of Ĩ lies between u₁ and u_\*. Short windows at the ends are lost.
A long window with u=2, u′=N−3 and both δ_±<w/10 is (Y3) and excluded; with δ₊≥w/10 or δ₋≥w/10 it is bad and treated as all others.

**(f) Order of the constants.** Γ → c_Γ, R₀, s_Γ, N₀, C₁₃ → K=2^k → ε₁=½K^{-21}, ε₂=1/(20000k) → κ, α → h₀ → C_χ. C₁₃ is one constant for all K≥K_*(Γ), so (9.15) is not circular. χ enters only through C_χ
in Lemma 8.1(a). The exponent 1/7200 is absolute.

## 4. Examples

Examples 3 and 4 are covered by the Remark at l. 1982 for the family {S,S′}, N₀=2, whether or not they occur in a given Λ. Let δ=Ch^{1−α} be the width of the tubes that contain 𝒳.

1. **Cocompact Fuchsian group, d=2, Λ=S a circle.** The phase on S×S has mixed derivative ±1/|x−y|² (take g=g′ in the formula in 3(d)), so for fixed radii the norm is O(h^{1/2}), and the total is
≤Ch^{-1}δh^{1/2}=Ch^{1/2−α}. The theorem holds. Proof: one window, type (Y3); y follows S at stage j₂, so dist(y_B,S)≤CK^{-⌊w/2⌋}<K^{-w/5}; only ε=0 occurs, gain by Lemma 9.5(c). [N] exponent 0.500 at δ=h.
2. **2-sphere, d=3** (cocompact group of a totally geodesic ℍ³): in the same way h^{-3/2}δh=Ch^{1/2−α}; (Y3), ε=0. [N] 0.50.
3. **Linked circles, d=3.** S={(cos s,sin s,0)}, S′={(√2+cos t,0,sin t)}: |x−y|²=2(√2+cos t)(√2−cos s), so the kernel on S×S′ is a product f(x)g(y) and does not oscillate. The theorem holds by volume:
h^{-3/2}δ²=Ch^{1/2−2α}. Proof: D_S(y)=2(√2+cos t)≥0.8, so ε=1 always and Lemma 9.5(a) applies: S becomes a round circle after inversion at y₀, and the function of x is constant at scale a in both normal
directions of S′. No oscillation along the circles is needed. [N] 0.500.
4. **Two orthogonal spheres.** [g,g′]=0, so the mixed derivative along S×S′ vanishes if y∈S or x∈S′. For d=2 a dyadic decomposition in g(y), g′(x) gives h^{-1}δh^{1/4}=Ch^{1/4−α}. The theorem holds. Proof: y at distance ≥K^{-w/5} from S
gives ε=1 (curvature), the rest gives ε=0 (y in a thin neighbourhood of S). [N] 0.24 for d=2; for two 2-spheres in d=3 the local exponents at h=2^{-5}, 2^{-6}, 2^{-7} are 0.44, 0.32, 0.28 (expected limit 1/4).

## 5. Second derivation of the two most critical steps

### 5.1 The gain for one window (Lemmas 9.4(a), 9.5(a)) by TT* and Euclidean geometry

*Setting of Lemma 9.4(a).* Ψ(x,y)=T(Φ(x,y)−Φ(x,y₀)), X=ι_{y₀}(x), 𝒢=𝒢_m.

*From sums to integrals.* Let β(y)=β₁((y−y_{B′})/b′)β₂(⟨y−y₀,ν′⟩/b) be a smooth cut-off with β=1 on all B with m₂(B)=1, supp β⊂2B′ and |⟨y−y₀,ν′⟩|≤Cb on supp β. For y∈B the function ρ(x,y)=T(Φ(x,y_B)−Φ(x,y))
has x-derivatives O(Tb)=O(1/a). So on A: e^{iρ(x,y)}=Σ_lγ_l(y)e^{πi⟨l,x−x_A⟩/a}, |γ_l|≤C⟨l⟩^{-d−1}. Averaging over y∈B,
Σ_Bm₂(B)c_Be^{iφ_B(x)}=Σ_le^{πi⟨l,x−x_A⟩/a}(Ef_l)(x), Ef(x)=∫β(y)e^{iΨ(x,y)}f(y)dy, f_l=b^{-d}γ_lΣ_Bm₂(B)c_B1_B, ‖f_l‖≤C⟨l⟩^{-d−1}b^{-d/2}(Σ|c_B|²)^{1/2}.
Hence 𝖭(m)²a^d≤Cb^{-d}‖1_𝒢E‖².

*Kernel.* (1_𝒢E)(1_𝒢E)* has the kernel k(x,x₁)=∫β²e^{i(Ψ(x,y)−Ψ(x₁,y))}dy. Write y=y₀+sν′+b′ζ, ζ⊥ν′, |s|≤Cb, |ζ|≤C, and Φ(x,y)−Φ(x,y₀)=−⟨y−y₀,X⟩+R(x,y), |∂_x∂_y^kR|≤C|y−y₀|^{max(0,2−|k|)}.
For fixed s the phase is const−Tb′⟨ζ,P(X−X₁)⟩+q(ζ), P the projection along ν′, |∂^k_ζq|≤CT|x−x₁|b′²≤CTab≤C. So d integrations by parts in ζ give
|k(x,x₁)|≤C·b·b′^{d−1}(1+Tb′|P(X−X₁)|)^{-d}. (No decay in the direction ν′; this is the band-limitation.)

*Schur.* ι_{y₀}(𝒢) has measure ≤δ on each line parallel to ν′, so ∫_𝒢|k(x,x₁)|dx₁≤Cbb′^{d−1}δ(Tb′)^{1−d}=CbδT^{1−d}, and
𝖭(m)²a^d≤C(bT)^{1−d}δ≤Ca^{d−1}δ, that is 𝖭(m)≤C(δ/a)^{1/2}. ∎ Part (b) follows with x and y exchanged.

*Thinness.* Let D_S(y₀)>0. The nearest and the farthest point of S from y₀ can be chosen antipodal; their images are the farthest and the nearest point of S₁=ι_{y₀}(S) from 0, hence antipodal in S₁. By (5.2) and Lemma 3.1(b)
2rad(S₁)=2r/(dist·maxdist)=2/D_S(y₀). So **S₁ is a round sphere of radius 1/D_S(y₀)**. ι_{y₀}(𝒢) lies in the Ca′-neighbourhood of S₁, hence in a spherical shell of radius ϱ₁=1/D_S(y₀) and
thickness Ca′≤C′ϱ₁ (as r≥a′), and a line meets the shell | |X−z₁|−ϱ₁|≤ε in length ≤4(ϱ₁ε)^{1/2} if ε≤ϱ₁, and in length ≤2(ϱ₁+ε)≤C(ϱ₁ε)^{1/2} if ϱ₁<ε≤C′ϱ₁. So δ≤C(a′/D_S(y₀))^{1/2}, and Lemma 9.5(a) follows. For a young sphere ϱ₁≤C·rad(S)≤CaK^{1+w/10}, so
δ/a≤C(rad(S)/(aL))^{1/2}. This is the gain in Lemma 9.9. ∎

### 5.2 Positive density (Lemma 9.11) with hulls instead of the strips I*

For a window I with pair (𝐜,𝐜′) let H(I)=[u,u′]⊃I, so #(H(I)∖I)=δ₋(I)+δ₊(I). Let 𝒰=𝓛∪𝓛′∪𝓛₊.

*Claim: H(I)∖I⊂𝒰 for **every** window I.* Let j₁≤i≤u′, i not lost. Then v=j₁−1. Let u_\* be the smallest birth among the x-spheres alive at i. If u_\*≤j₀, this sphere and 𝐜′ are both alive on [j₀,i]⊋I, against maximality. So u_\*>j₀≥v′, and [u_\*,i]
is contained in some I_{𝐜″,𝐜′}, hence in a window Ĩ. The x-sphere of Ĩ is alive at i, so its birth is ≥u_\*; it is also ≤ the left end of Ĩ, which is ≤u_\*. So Ĩ begins with the birth of its x-sphere, and this birth is >2: Ĩ is short (i∈𝓛′) or
satisfies (Y1) (i∈𝓛₊). For u≤i<j₀ exchange the roles: v′=j₀; let u_\*′ be the largest birth among the y-spheres alive at i; u_\*′≥j₁−1 is impossible by maximality; every window that contains [i,u_\*′] ends with the birth u_\*′<N−3 of its y-sphere: short or (Y2). ∎

*Count.* Without (Y3) a bad window has δ₋+δ₊≥w/10, so #H(I)≤11·#(H(I)∖I). By Vitali there are bad windows I_i with pairwise disjoint hulls that contain at least ⅓ as many stages as the union of the hulls of all bad windows. Then #⋃_{bad}I≤3Σ#H(I_i)≤33Σ#(H(I_i)∖I_i)≤33·#𝒰, and
N−4≤34·#𝒰≤34·41·N/5000+34·#𝓛₊. So #𝓛₊≥(0.72N−4)/34≥N/48 for large N, about twice the bound N/90 of the paper. ∎

## 6. Attempts to break the proof [N]

Own code, in the output folder.

| test | result |
|---|---|
| `t1`: Lemma 3.1, 9.1, (3.2), (3.4), formula in 3(d); d=2,…,5, all p | errors ≤6·10^{-11} (rounding), no inequality violated |
| `t2_blocks`: full and random product masks, d=2 | full mask 1.98, 2.16, 2.29, 2.39 for L=4, 8, 16, 32: bounded |
| `t7`, `t7b`: block norm between the Sobolev norms (8.12), one-dimensional model, L≤256 | increases slowly with L, but the L² part stays ≤1.5 and the norm stays ≤1.03 times the sup of the symbol of (a′∂)^ke^{iφ_B}, k≤3, which is bounded: consistent with Lemma 9.3 |
| `t2_gain*`: Lemma 9.5(a), (b), d=2, worst direction, L≤2048 | 𝖭/bound ≤3.5 (thin masks) and ≤4.5 (thick masks); local exponent → −1/4, so the bound is correct and sharp |
| `t8`: Lemma 9.5(a), (c), d=3, circle/2-sphere in all combinations, linked, parallel, orthogonal | 𝖭/bound ≤4.1, no growth beyond this |
| `t4`: Lemmas 9.8, 9.11, 60000 random systems of intervals | no violation |
| `t4_exhaustive`, `t4c`: claim of Lemma 9.11 (exhaustive for ≤8 stages and at most 2 or 3 intervals per side, every choice of pairs, threshold ½), claim of 5.2 (the same for ≤7 stages, and 30000 random systems) | 6.6·10⁶ systems resp. 2.7·10⁶ windows, no violation |
| `t10`: Sections 9.5–9.7 literally, exact integer arithmetic, random chains of circles | follow-sets, (9.10), (9.11), (9.13), Lemma 9.7, hypotheses of Lemma 9.5 in both halves of 14752 windows: no violation, no off-by-one error |
| `t6`: all exponent inequalities, exact rationals | hold for 20≤w<20000, N≥136 |
| `t9`: radius 1/D_S(y₀), constant 4 in 5.1 | confirmed |
| `t5`, `t5b`: Section 4 | exponents as stated there |

## 7. Comparison with the earlier note and AUDIT-1

I read both only after my opinion on Section 9 was formed (first complete pass and tests of Lemmas 9.3–9.5, 9.8, 9.11), and before Section 5 was written; the identity rad(S₁)=1/D_S(y₀) in 5.1 is also in AUDIT-1, Section 5.
The earlier proof measures the angle θ_{S,S′} and has four cases with three bits for every long window. The new proof replaces this by one fact (a young sphere stays curved after the inversion) and one exceptional case with one bit
for a single window. The combinatorial part is the same idea with better numbers. None of the findings of AUDIT-1 applies to the new text: "active" is used only for pairs with the same index, and e(A,B) does not refer to activity. The comparison gave no new objection.

## 8. Interfaces and limits

- *Use in Section 10.1:* at most αn+2j₀≤½ε₂n+¼ε₂n+2+2C₉≤ε₂n scales are non-spherical, so 𝒳_∘⊂𝒳_h(κ,ε₂) for small h; the constants are chosen without a circle (ε₁, ε₂ → κ, α → β₁ → ρ₀).
- The part depends on Proposition 4.1(a) (local finiteness of 𝒮) through (9.1). I read its proof once without finding an objection, but I did not referee it. Not checked: Sections 6, 7, 8.4, 10.2, Lemmas 5.2, 5.3, the appendices, historical statements.
- The verdict rests on Sections 2, 3 and 5. No step was stopped by the platform. Nothing was committed, pushed or posted.
