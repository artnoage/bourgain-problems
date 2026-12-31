*Written by an independent AI agent (Grok Bot using Grok Build) about `NOTE-ALL-DIMENSIONS-1.md`. All its corrections are carried out in the paper `papers/p399-essential-gap-convex-cocompact-hyperbolic-manifolds.pdf`. No human has checked the proof or this report. sha256 of the original report: 6ef06bc9e49f5b56b7fe24cb9a5e1ce8b7c884605cdc1a0cade2f53a1bd2e7c3; only names of files are changed here.*

# AUDIT of "Theorem I^d" (NOTE-ALL-DIMENSIONS-1.md)

30 December 2026. Object: `NOTE-ALL-DIMENSIONS-1.md`, 46290 bytes, sha256 `6701098b8a6eb6c64ecae950651281c7d12a75cea141283909ab0fc94fe48117` (size and hash checked). I use the notation of that text. **[N]** marks numerical observations and **[H]** heuristic arguments. Neither is a proof, and the verdict does not rest on them.

## 0. Verdict

**VALID WITH MINOR FIXES**

- I re-derived every lemma line by line, in several complete passes, and found no mathematical gap. The theorem is proved as stated, for every d ≥ 2 and every family 𝓜 with (M1), (M2), with c₀=10^{-9}, ε₁=K^{-q−1}/40, ε₂=10^{-13}/(2k).
- One definition is too narrow for the way it is used ("active", finding F1). The corrected text is below and is complete; the argument does not change. All other findings are editorial.
- Interface: "(W,ν)-spherical" is the right definition for a synthesis, and (M1), (M2) are what this half needs. The complementary half needs one more property of the *same* family, called (M3) in Section 6: every round circle contained in Λ lies in a member of 𝓜. This is not an error of the text, but the synthesis must use one family that has (M1), (M2) and (M3).

## 1. Findings

**F1. "Active" is not defined for cubes of different levels. (Minor, must be fixed.)**
Place: Section 5, definition of "active"; used in 6.5, (6.5), all cases of Lemma 12, and Lemma 13.
Wrong: the definition covers only (A,B)∈𝒜_τ×ℬ_τ with the same τ. In 6.5 the pair lies in 𝒜_{l₀}×ℬ_{l₁} with l₀<l₁, and Lemma 12 says "(A_{l₀},B_{l₁}) is active", "(A′,B_{l₁}) is active", "(A_{l₀},B) is active".
Corrected text (replaces the definition and the sentence "For K large we then have …"):

> For 2 ≤ τ₁,τ₂ ≤ n−2 a pair (A,B)∈𝒜_{τ₁}×ℬ_{τ₂} is *active* if A∩X≠∅, B∩Y≠∅ and (A×B)∩supp χ≠∅. If (A,B) is active and Â ⊃ A, B̂ ⊃ B are cubes of the grids 𝒜_τ, ℬ_{τ′} with 2 ≤ τ,τ′ ≤ n−2, then (Â,B̂) is active. For K large, c_Γ/4 ≤ |x−y| ≤ 2R_Γ for x∈(3A)^♯, y∈(3B)^♯ and every active pair (A,B).

With this the text is correct: (5.1) contains the activity of (A,B) and of (A′,B′), and each mixed pair consists of cubes that contain those of one of these two pairs.

**F2. Remark 3 in Section 0: a missing "+1". (Editorial.)**
The number of dyadic scales in [h,h^ρ) is at most (1−ρ)log₂(1/h)+1. Corrected text: "they lie in 𝒳_h(W,ν,α″) for every α″>α′+1−ρ if h is small".

**F3. Letters with two meanings. (Editorial.)**
- s is a step [σ,σ′) and also the number s_I=⌊w/100⌋; both occur in Lemma 12.
- F_j(x), G_j(y) are sets of spheres (6.1); F_j, G_j are sets of triples (6.3).
- l₁ is the level j₁−s and also the label in 𝐜₁=(u₁,l₁,v₁) (Lemma 13).
- a, b are sides of cubes and also coefficients of g.

I checked every occurrence; the context always determines the meaning.

**F4. Lemma 7: bounds for p_B and p. (Editorial.)**
The lemma is stated for functions with |∂^βp| ≤ 1 but applied to functions that are only O(1): a𝒰φ_B in (E1), p_κ and p_κ·b′𝒰φ^x in (E2). This follows by scaling and should be said. Corrected text: "|∂^βp_B| ≤ C_p on A^♯ for |β| ≤ d+1", the same for p in (b), and constants that depend on C_η, C_p. Also take N₀ ≥ 1 in 6.2 (for 𝓜=∅ the theorem is trivial, since 𝒳_h=∅ for α<1).

**F5. Section 10, items 5 and 6: incomplete lists. (Editorial.)**
- Item 6: Lemma 6 also uses p(S) ≥ 1 (S is connected, so a point p₂∈S with |p₁−p₂|=l exists), and p(S) ≤ d−1 is used because N_xS must be non-zero.
- Item 5, last sentence: sizes of spheres also enter through (6.1), (7.1)–(7.3) and the cases (g2)–(g4). Better: "This is the only place where it matters that large spheres are born at the first level."

**F6. Version label. (Editorial.)** The file lies in a folder `v1` and calls itself "Version 2", and a later RESULT-v3.md exists. This audit is about the file with the hash above only.

## 2. Line-by-line check

**(1.1)–(1.3).** Correct, including signs.

**Lemma 1.** With z=0: g=0 on S iff b⊥P and c=−aR². Hence [g,g]=|b|²+a²R²=|n_g(x)|² on S, dim 𝒱_S=d−p=dim N_xS, and |a| ≤ 1/R for normalised g. D_S(y)²=(|y|²−R²)²/R²+4|y₂|², and R²D_S(y)²=(|y|²+R²)²−4R²|y₁|² is the product dist²·maxdist². (iii) follows from 0=g(x₁)=2⟨ν,x₁−x₀⟩+a|x₁−x₀|². Correct.

**Lemma 2.** Re-derived by hand and by computer algebra (d=2,3,4: the difference of the two sides vanishes identically).

**Lemma 3.** Correct and sharp (quotient 1.000000 is attained [N]). A consequence of (2.2) that the text does not state: *if 𝒱_S∩𝒱_{S′}≠0, i.e. if S and S′ lie in a common (d−1)-sphere or hyperplane, then θ_{S,S′}≡1* (take g=g′; then g(y)=g′(x)=0). This contains S=S′ and S ⊂ S′.

**Lemma 4.** Correct: θ is a maximum over a compact set of pairs (g,g′) that does not depend on (x,y).

**Lemma 5.** (a) The point of hull(S) at height s has the same height as w and Euclidean distance ≤ s+(3/2)√d·s from it, so the hyperbolic distance is ≤ D(d). As S ⊂ Λ, some γ moves w to a fixed compact set, and (M2) bounds the number of the γS. N₀ does not depend on Q, s or K. (b) Correct for all x≠y in Λ, with c_Γ=min(2t₀,1/2).

**Lemma 6.** Correct. Numbers: p₁∈B(x₀,2r), |p₁−q₀| ≥ 14r ≥ ρ/ν, so l ≥ ρ/ν; R(γS) ≥ |γ′(p₁)|ρ/(4ν) ≥ λ₀ρ/(4√2ν) and 4√2 ≤ 6; ρ̃ ≤ 2√2λ₀ρ and 6·2√2 ≤ 20. The unitary changes of f and F were checked, including the sign of i/h. The covering of {|x−y| ≥ δ} near Λ×Λ is a correct compactness argument.

**Lemma 7.** Correct: |∇ψ| ≳ D and |∂^βψ| ≲ D give a factor O(1/(aD)) per integration by parts, and aD=|y₁−y₂|/b because a/h=1/b.

**Lemma 8.** Correct. Here I expected a loss of derivatives or of powers of L; there is none. The same N occurs on both sides. For |γ| ≤ 2d the function w_B has s₀ more derivatives (2d+s₀=N). For |γ| ≥ 2d+1 the factor L^{-|γ|} pays for Cauchy–Schwarz over ≤ L^d cubes: L^{d−2(2d+1)}=L^{-3d−2} ≤ L^{-2d}. The Fourier series separates x and B because e_k does not depend on B.

**Lemma 9.** (E1): r_B=O(b′²)=O(b) by b′ ≤ 1/L, so a𝒰φ_B=(a/h)(−2⟨y_B−y₀,ν′⟩+𝒰r_B) is O(1) with all derivatives. Then Lemma 7(a) for ηU and a𝒰(ηU), and sup_t|f|² ≤ ∫(a^{-1}|f|²+a|∂_tf|²)dt on lines. (E2): b′/h=1/a′ and r^x=O(a²)=O(a′) by a ≤ 1/L; local Sobolev inequality on B; h^d/b^d=a^d. Both are correct, with constants independent of L.

**Lemma 10.** Correct. The blocks of one step act on disjoint sets of components, the induction for v^i is exact, and for x∈X, y∈Y, χ(x,y)≠0 all factors 1[active] are 1. The last sum has ≤ M_K terms.

**(6.1)–(6.4).** Correct. (6.1): u=2 gives R ≤ K=K^{3−u}; u′=n−3 gives R ≤ K<hK^{n+2}=hK^{u′+5}. (6.4): for w ≤ q−1 both [j₁−q,j₁] and [j₀−1,j₀−1+q] contain [j₀−1,j₁].

**Lemma 11.** Correct: R(S) ≥ K^{-j−1}/(2Wν) ≥ K^{q−j} for x, and R(S) ≥ hK^j/(2Wν) ≥ hK^{j+q+1} for y. Different levels use different dyadic scales. The 2q levels at the ends and the levels with ρ_j∉[h,1] go into n_W.

**(6.5)–(6.7).** Correct with F1. For each (x,y) exactly one ω contributes, and the factorisation over steps is exact because every I∈𝓦_q belongs to some 𝓦(s).

**Lemma 12.** Correct in all four cases. The last column is the exponent of K in the bound for ‖T_{s(I)}‖ at w=10⁶; −100 is needed. I also checked these inequalities exactly for all w∈[10⁶,10⁶+20050) and for samples up to 10⁹.

| case | step [σ,σ′) | fixed in the block | depends on the small cube | why the set is thin | exponent |
|---|---|---|---|---|---|
| g1 | [j₀+⌈w/3⌉, j₀+⌈w/3⌉+⌊w/4⌋) | S, S′, x_\*, y_\*, x₀, y₀ | nothing | S is flat in A and transversal to the direction ν′ | −122499.5 |
| g2 | [j₀+r, l₀) | S, S′, y_\*, λ, λ′ | x_\*(A′) | Lemma 3; S is young | −1798 |
| g3 | [l₁, j₁−r) | S, S′, x_\*, λ, λ′ | y_\*(B) | Lemma 3 with exchanged roles; S′ is young | −1797.5 |
| g4 | [l₁, j₁−r) | S, S′, x_\*, x₀, a_g | y_\*(B) | y is near S; S′ is large and young | −297.5 |

Positions of the steps: in g1, σ−j₀ ≥ w/3 and j₁−σ′ ≥ 5w/12−1 ≥ w/4, so (i) and (ii) hold; in g2, j₁−σ′=w−s_I; in g3 and g4, σ−j₀=w−s_I.

**Lemma 13.** Correct; see (e) in Section 3. Numbers: 18004·(2q+1)·10^{-12}<0.0361 ≤ 0.04 and 0.96/18004>1/20000.

**Section 9.** The order Γ,𝓜 → N₀,M₂ → K → ε₁,ε₂ → W,ν,α,χ → h is consistent; neither N₀ nor M₂ depends on K. 1/(6·10⁸)−1/(24·10⁸)=1/(8·10⁸) ≥ 10^{-9}.

**Section 11, third item** (version without a group for families with Lemma 5(a) in a bounded region). Correct.

## 3. Answers to the points that need most care

**(a) Product form: yes, for all cut-offs.** On a block (A,B′):
- 1[(A,B) active] and 1[B∩Y_{Π′}≠∅] depend on B only; 1[(A′,B′) active] and 1[A′∩X_Π≠∅] depend on A′ only.
- Another window I₁∈𝓦(s): if l₀(I₁) ≤ σ ≤ l₁(I₁), then A_{l₀} ⊃ A is fixed and the factor depends on B only. If l₀(I₁) ≤ σ′ ≤ l₁(I₁), then B_{l₁} ⊃ B′ is fixed and it depends on A′ only.
- The only remaining position is σ<l₀(I₁) ≤ l₁(I₁)<σ′. Then |I₁| ≤ (σ′−σ)/0.98, so s_{I₁} ≤ w/392 in case g1 and s_{I₁} ≤ w/9800<r otherwise, and I₁ would lie strictly inside I. This contradicts maximality.

**(b) Patterns: at most (4^{2N₀}·8)^n, with N₀ independent of K.** N₀ counts spheres of radius ≥ s that meet 3Q, for every side s ≤ 1. Names are consistent: a name of x is given in the cube A_u(x) of the birth level, which contains all later cubes A_τ(x), τ ≥ u. A name of y is given in B_{u′+1}(y), which contains all B_τ(y), τ ≤ u′+1. So S_𝐜(A) is one and the same sphere for all x∈A∩X_Π.

**(c) Constants.** The constant per step depends only on Γ,𝓜,d: not on K, L, w or the position. Steps of length 1 (also at lost levels) cost M₂ each, in total ≤ M₂^n ≤ h^{-log M₂/log K}. This is harmless because K is chosen after M₂.

**(d) The cases (g2)–(g4).** Fixed and varying points are used exactly as in the table above. The slab is the same for the whole block: in g2, λ depends only on (S,S′,y_\*,g′), and y_\* belongs to the fixed cube B_{l₁} ⊃ B′; in g3 the same holds with x_\*∈3A_{l₀}; in g4 the centre −a_g/2 depends only on (S,x₀). The special configurations:
- *p+q<d, S=S′, S ⊂ S′:* θ≡1, so e₀=1 and only case g1 occurs. Different dimensions play no role, since each gain uses one pair of normals.
- *y on S:* then D_S(y)=0 and Lemma 3 says nothing. The text excludes this in g2 by ω₁=1. If ω₁=0, the window is treated by g1, g3 or g4, or it is bad and Lemma 13(b2) applies.
- *Centre far away:* the position of the centre is never used, only R(S) ≥ K^{-j₀} and R(S′) ≥ hK^{j₁}.
- *Radius about 1 (or up to R_Γ):* then u=2 and u′=n−3, and the two bounds in (6.1) still differ only by the factors K³ and K⁴.

**(e) Lemma 13.** Correct.
- Maximality is used twice. No 𝐜″∈F_i with u″ ≤ j₀ exists, because I_{𝐜″,𝐜′} would strictly contain I. And a window Ĩ ⊃ I_{𝐜_*,𝐜′} exists.
- The fixed pair of Ĩ is harmless: for *every* pair (𝐜₁,𝐜₁′) of Ĩ we have 𝐜₁∈F_i, so u₁ ≥ u_\*, and the left end of Ĩ lies between u₁ and u_\*. So Ĩ begins at the birth of its own x-sphere.
- First and last level: I^* ⊂ [v′,u′] or [u,v], so I^* ⊂ 𝕁. The contradictions u₁=2 against u₁>j₀ ≥ 2, and u₁′=n−3 against u₁′<j₁−1 ≤ n−3, are correct.
- Windows with w<q are counted correctly: each lost level is adjacent to at most two windows.
- Independent test of 6.3, 6.4 and the claim in Lemma 13 with small constants: 9312886 configurations (exhaustive for 6 to 10 levels with at most 3 intervals per side, all pairs of a window, all admissible ω, 2393264 bad windows) and 600000 random ones; no failure.

**(f) Lemma 6.** The exceptional scales transform as claimed: ρ̃=2^mρ with a fixed m, plus boundedly many scales. Lemma 5(b) holds for all pairs x≠y of Λ. Near q₀=γ^{-1}(∞) nothing goes wrong: q₀∉Λ, so S does not contain q₀ and γS is a round sphere of finite radius. If S is large or comes near q₀, the choice l=min(R(S),|p₁−q₀|) keeps p₂ within 2|p₁−q₀| of q₀, where |γ′| ≥ |γ′(p₁)|/4.

**(g) Simple examples.** The theorem is true in all three, and the proof sees them through case g1.
- *Γ Fuchsian, d=2, Λ=C a circle.* 𝒳_h lies in a tube of width δ ≲ h^{1−α} around C. For fixed radii the kernel is an oscillatory integral operator on the circle with a non-degenerate phase, so its norm is O(h^{-1}·h^{1/2}). Integrating over the radii, ‖1_{C(δ)}B_χ1_{C(δ)}‖ ≲ δh^{-1/2}=h^{1/2−α}. At δ=h this is the known h^{1/2}; [N] exponent 0.500. In the proof θ_{C,C}≡1.
- *Cocompact group of a totally geodesic ℍ³ in ℍ⁴, S a 2-sphere in ℝ³.* The phase on S×S is again non-degenerate, so the same argument gives h^{-3/2}·h·δ=δh^{-1/2}; [N] exponent 0.500. Again θ_{S,S}≡1.
- *Linked circles in orthogonal planes of ℝ³.* For S={(cos s, sin s, 0)}, S′={(c+r cos t, 0, r sin t)}, c²=1+r², we have |x−y|²=2(c+r cos t)(c−cos s). So on S×S′ the kernel |x−y|^{2i/h} is a function of x times a function of y, and nothing can be gained from oscillation. The theorem still holds for tubes of width δ: Hilbert–Schmidt gives h^{-3/2}δ², i.e. h^{1/2} for δ=h and h^{1/2−2α} for δ=h^{1−α}; [N] exponent 0.500. The proof sees it: p+q=2 ≤ d−1, so θ≡1. The gain comes from one pair of normal directions, not from oscillation along the circles.

## 4. Attempts to break the theorem or a lemma

All tests use my own code and are [N]. The scripts are in the folder `checks` (names that begin with `alldim-audit1-`).

| test | result |
|---|---|
| (2.2), (2.3), Lemmas 1, 3, 4; d=2,…,6, all p,q | errors ≤ 2·10^{-12}; no violation of Lemma 3 |
| case g1, real spheres; d=2 (L ≤ 128), d=3 (L ≤ 32) | N(m) ≤ 5.8 (d=2) and ≤ 11.2 (d=3) times min(1,(Lθ)^{-1/2}); for θ=0 no gain, and no growth in L |
| case g2, S with radius 0.45a, 1.5a, 5a | N(m) ≤ 6.9 (d=2) and ≤ 8.7 (d=3) times (εR(S)/a+1/L)^{1/2} |
| case g3, S′ with radius 0.45b′, 1.5b′, 5b′ | N(m) ≤ 4.7 (d=2) and ≤ 8.8 (d=3) times (ε/(D_{S′}(x_*)b′)+1/L)^{1/2} |
| case g4, orthogonal (d−1)-spheres | N(m) ≤ 5.3 (d=2) and ≤ 10.9 (d=3) times (ε/b′+1/L)^{1/2} |
| norm for one circle (d=2), one 2-sphere (d=3), two linked circles (d=3) | exponent of h: 0.500 in each case |
| two orthogonal circles, d=2 | exponent 0.24; for circles at 60°: 0.29 |
| two orthogonal 2-spheres, d=3 | exponent 0.28 |
| two generations of circles, d=2 (see below) | mean exponent 0.40 for h=2^{-6},…,2^{-13} |

(In g2–g4, ε is the bound for θ or for dist(y,S).)

- *Orthogonal pairs* are the worst simple examples. There 𝒱_S⊥𝒱_{S′}, so θ=D_S(y)D_{S′}(x)/(2|x−y|²), which vanishes for all x if y∈S. [H]: near S∩S′ the kernel does not oscillate as long as dist(x,S′)·dist(y,S) ≲ h^{1/2}, which gives h^{1/4}.
- *The bits e₁,e₂ are necessary.* In one g3 configuration x_\* was close to S′ (1/D_{S′}(x_\*)=28b′). Then all cubes B had θ<1/16 and there was no gain. The slab has width θ/D_{S′}(x_\*), not θR(S′), exactly as in Lemma 3.
- *Two generations, the most degenerate case I found.* S₁ is the unit circle; at about h^{-1/2} equidistant points it is crossed orthogonally by small circles of radius ~h^{1/2}. Points follow S₁ at scales ≥ h^{1/2} and a small circle below. If y is a crossing point, θ vanishes for all x∈S₁. The proof handles this: a small circle S₂′ has distance ≳ 1 from x_*, so e₂=1, and the window ends within O(1) levels of the birth of S₂′, so one of g1, g2, g3 applies. If the small circles are replaced by straight segments (pieces of h^{-1/2} large circles), Lemma 5(a) fails, the argument of Section 8 breaks down, and the measured decay is slower (mean exponent 0.27).
- *Without Lemma 5(a)* the version without a group is false: for the family of all unit circles in a ball of radius 10, every point of the concentric ball of radius 9 is (W,1)-spherical at every scale ≤ 1. So local finiteness is really needed.
- The author's two scripts run, and the numbers in Section 13 are reproduced.

## 5. Second derivation of the critical step (gain although θ is small)

**Lemma 3 by inversion.** Let y∈S′∖S. The map ι_y is conformal with Dι_y(x)=|x−y|^{-2}R_e, so S̃=ι_y(S) is a round sphere. Its points nearest to and farthest from 0 are the images of the points M, m of S farthest from and nearest to y (choose M,m antipodal). They are antipodal in S̃, and by |ι_y(m)−ι_y(M)|=|m−M|/(|m−y||M−y|) the radius is R̃=R/(dist·maxdist)=1/D_S(y). Let z̃ be the centre of S̃, x∈S, X=ι_y(x). Then N_XS̃=R_eN_xS contains the unit vector (X−z̃)/R̃. For every unit ν′∈N_yS′ this gives

 θ_{S,S′}(x,y) ≥ |⟨X−z̃,ν′⟩|/R̃, i.e. |⟨ν′,ι_y(x)⟩−⟨ν′,z̃⟩| ≤ θ_{S,S′}(x,y)/D_S(y).

This is Lemma 3 with λ=⟨ν′,z̃⟩: if θ is small, X lies near the hyperplane through z̃ orthogonal to ν′.

**(E1) by linearisation.** Assume the hypotheses of (E1) and put X=ι_{y₀}(x). By Taylor φ_B=−(2/h)⟨y_B−y₀,X⟩+r_B/h, and all derivatives of r_B/h are O(b′²/h)=O(b/h)=O(1/a). Absorb the constant e^{ir_B(x_A)/h} into c_B. The remaining factor ϱ_B=e^{i(r_B(x)−r_B(x_A))/h} satisfies a^{|β|}|∂^βϱ_B| ≲ 1 on A^♯. Expand ηϱ_B, as a function of X, in a Fourier series on a cube of side ~a. The coefficients α_{B,k} are O_M((1+|k|)^{-M}) uniformly in B. So on ι_{y₀}(A)

 U=Σ_ke_k(X)V_k(X), V_k(X)=Σ_Bm₂(B)c_Bα_{B,k}e^{i⟨ξ_B,X⟩}, ξ_B=−2(y_B−y₀)/h.

The frequencies ξ_B lie in a grid of mesh 2b/h=2/a and in the slab |⟨ξ,ν′⟩| ≤ 2C₅/a. Multiply V_k by a Schwartz function ψ of X at scale a, with |ψ| ≥ 1 on the cube and Fourier support in B(0,1/a). Then ‖ψV_k‖² ≲ a^dΣ_B|c_Bα_{B,k}|² by orthogonality. On each line parallel to ν′ the function ψV_k is band-limited to an interval of length O(1/a), so sup|ψV_k|² ≲ a^{-1}∫|ψV_k|²dt (Bernstein). A subset of the line of measure ≤ δ therefore carries at most O(δ/a) of the mass. Integrating over the lines and summing over k gives N(m) ≲ (δ/a)^{1/2}, which is (E1).

**The gain in g2 and g4 in this picture.**
- g2: y follows S′, which is flat at scale b′, so the frequency of the function of x in the direction ν′ is known up to O(1/a). X lies within K^{-w/200}R̃ of the hyperplane through z̃ orthogonal to ν′, and R̃ ≲ K^{w/1000}R(S) ≤ K^{w/1000}·aK^{3+r+w/5000} since S is young. The quotient of this thickness and a is ≲ K^{4−0.0036w}.
- g4: the inversion at x₀∈S maps S∖{x₀} into the hyperplane ⟨ν,Y⟩=−a_g/2, ν=n_g(x₀), for each normalised g∈𝒱_S. Points y with dist(y,S) ≤ ε lie in a slab of thickness O(ε), and the points x near S∩3A are confined in the direction ν to O(a′). S′ enters only through b′ ≳ K^{-4−r−w/5000}.

Both agree with the text.

## 6. Hypotheses and synthesis

**The definition of "(W,ν)-spherical" is suitable.** Only the product Wν matters for smallness, and W=κ, ν=1 gives "κ-spherical". Its negation has the consequence that a complementary class needs, if 𝓜 has the property

(M3) *every round circle contained in Λ is contained in some S∈𝓜.*

**Lemma.** *Assume (M1), (M3), and let W,ν>0, C₁ ≥ 1. There are L ≥ 1, ε>0 such that: if 0<ρ ≤ 1, dist(x,Λ) ≤ C₁ρ and x is not (W,ν)-spherical at scale ρ, then every segment of length Lρ with midpoint in B(x,Wρ/2) contains a point z with B(z,ερ)∩Λ=∅.*

*Proof.* If not, there are x_k,ρ_k and segments J_k of length kρ_k, with midpoints in B(x_k,Wρ_k/2), such that every point of J_k has distance <ρ_k/k from Λ. As Λ is bounded, ρ_k→0. Let M_k(v)=x_k+ρ_kv, extended to an isometry of ℍ^{d+1}. Since dist(x_k,Λ) ≤ C₁ρ_k, the point (x_k,ρ_k) has bounded distance from hull(Λ), so there are γ_k∈Γ with γ_kM_k in a compact set of isometries. Pass to a subsequence with γ_kM_k→M_∞ and M_k^{-1}J_k→ℓ, a line that meets the closed ball B̄(0,W/2). Every point of ℓ is a limit of points of (γ_kM_k)^{-1}Λ, so M_∞(ℓ∪{∞}) is a round circle in Λ. By (M3) it lies in some S∈𝓜. By (M1) S_k=γ_k^{-1}S∈𝓜, and M_k^{-1}S_k=(γ_kM_k)^{-1}S→M_∞^{-1}S, a plane that contains ℓ. So dist(x_k,S_k) ≤ Wρ_k and R(S_k) ≥ ρ_k/ν for large k, and x_k is (W,ν)-spherical at scale ρ_k, a contradiction. ∎

**What the synthesis has to respect.**
1. *One family for both halves.* All maximal round spheres of dimension 1,…,d−1 in Λ satisfy (M1) and (M3). (M2) for this family is a real theorem that the other half must prove: (M1) and (M2) imply that 𝓜 has finitely many Γ-orbits and that the stabiliser of each S is cocompact on hull(S). (If γ𝒟₀ meets hull(S), then γ^{-1}S is one of the finitely many members of 𝓜 whose hull meets 𝒟₀.) The family of *all* round spheres in Λ violates (M2) as soon as Λ contains a 2-sphere.
2. *Order of constants.* First 𝓜, then ε₁,ε₂(Γ,𝓜), then W,ν with Wν ≤ ε₁, then α. So the complementary theorem must work for every fixed κ and every fixed positive proportion of non-spherical scales, however small.
3. *Width h^ρ.* Dyatlov–Zahl (arXiv:1504.06589v3, 11 May 2016, Definition 1.1 and Theorem 3, read) need the neighbourhoods Λ(C₁h^ρ), with ρ and the exponent independent of χ and C₁. This fits: the scales in [h,h^ρ) are treated as exceptional (F2), and ε₁,ε₂,c₀ do not depend on χ.
4. *Splitting.* 1_XB1_X=1_{X_I}B1_{X_I}+1_{X∖X_I}B1_X+1_{X_I}B1_{X∖X_I}. So the complementary theorem is needed with the full set X on the other side.

I compared this with the definitions, the quoted statements and Section 5.1 of `NOTE-ALL-DIMENSIONS-2.md` (sha256 ad3c82ec…). Its Proposition 1.1 claims exactly (M1), (M2), (M3) for its family 𝒮. It applies Theorem I^d with W=ε₁, ν=1, α=ε₂, and its count of exceptional scales, αn+2j₀ ≤ ε₂n with α=ε₂/2 and ρ ≥ 1−ε₂/8, is correct for large n. So the two statements fit together. I did not referee the proofs in that text.

## 7. Comparison with the case d=2

I read another proof for d=2 (not published) after my opinion was formed. The formulas agree: θ is |x−y|² times the function used there, and (2.3) with Lemma 1(ii) contains its formula (7.1). The new proof replaces "free" and "determined" levels, which use crossing points of circles, by inclusion-maximal windows and the oldest sphere alive at a level. For this reason it needs no information about intersections and works in every dimension. The comparison gave no new objection.

## 8. Limits of this audit

- Not audited: the other half of the programme, the later version RESULT-v3.md, the historical and priority claims in Section 12.
- Not read, to stay independent: other reports on this text.
- The numerical tests cover d=2,3 (the algebra d ≤ 6) and moderate L and h. The verdict rests on the derivations in Sections 2, 3 and 5.
- No step was stopped by the platform. No repository file was changed.
