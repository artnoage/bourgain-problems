*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-ODD-DIMENSIONS.md` (Sections 5, 6 and 7). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. The findings F1 to F4 are carried out in the published version. sha256 of the original report: 70c32f2f3accef847f38eb0aeeb69ad2df14add8b90aa78d98cd876bd77ef9d2.*

# Audit C of `NOTE-GAP-ODD-DIMENSIONS.md`: Sections 5, 6, 7

30 December 2026. Written by an AI agent. Object: the first version of `NOTE-GAP-ODD-DIMENSIONS.md` ("the object"), 75226 bytes, sha256 be6b1d7b71b4bdc379ae359dbe9c024ff307e1cbfa0293d45588bc95b0519d21 (checked). Line numbers refer to this first version.

**Result.** I found no error in Sections 5, 6 and 7. Proposition 14, Proposition 15, Lemmas 16 and 17, Theorem W and Corollary 3 are proved, provided that Sections 1–4 are correct (see `AUDIT-A-GAP-ODD-DIMENSIONS.md` and `AUDIT-B-GAP-ODD-DIMENSIONS.md`) and that the quoted theorems are. The exponents form a solvable system in the stated order. Section 6 has a second derivation, in part 7 below. The findings in part 2 are editorial; no proof depends on them.

**What I read.** The object in full, four times. [D3] §§0, 1, 4, 6, 7, 8, 9.1. [C] §§0–3 and the author's list of corrections to it. [E] §§0–3 and 6. [U] §§0–9. The obstruction note `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`. Hadfield, arXiv:1708.01200v1, the section "Boundary Distributions and the Poisson Operator" with its standing hypotheses. He–de Saxcé, arXiv:1806.06375v3, Theorem 2.3 and the definitions before it. I did not look for reports of other auditors or of AI agents that assisted the author.

## 1. Verdicts

| Item | Verdict |
|---|---|
| Proposition 14 (Section 5) | **VALID** |
| Proposition 15 (Section 6) | **VALID** |
| Lemma 16 (lists of p-spheres) | **VALID** |
| Lemma 17 (reduction to dimension p) | **VALID** |
| Completion of the proof of Proposition 11 (the two applications, line 369) | **VALID** |
| Theorem W (7.1) | **VALID** |
| Corollary 3 (7.2) | **VALID** |
| Remark after 7.2 (line 498) | **VALID** |
| Used from [C]: Lemma 1, Proposition 3, Proposition 4 | **VALID** (checked by me, part 6) |
| Proposition 9, as used in Section 6 | **VALID** |
| **Sections 5–7 as a whole** | **VALID** |

Corollaries 1 and 2 follow from Theorem W by citations of ALLDIM, P402, [E], [U] and [D3]. I checked the arithmetic of these deductions, but I did not read ALLDIM and P402.

## 2. Findings

None of them affects a proof.

**F1 (editorial; line 488 and 8.3(c), line 512).** The text cites `AUDIT-C-GAP-DIMENSION-THREE.md` as support for (H). I have not seen that report. It is not needed: Hadfield's proposition covers the case. *Suggested text:* "(H) for S^d is the last proposition of the section 'Boundary Distributions and the Poisson Operator' of arXiv:1708.01200v1. It is stated for smooth oriented convex cocompact Γ\H^{n+1}, n ≥ 2, Γ ⊂ SO₀(1,n+1) without elliptic elements, and λ₀ ∉ −n/2−½N₀. We use n=d, m=0, j=1, λ₀=s−d. The hypotheses hold because Γ is torsion-free, we have passed to the orientation preserving subgroup, and s ∉ R. If s is a pole, there is a resonant state of order 1, so the right side is not 0."

**F2 (editorial; 5.1, line 312).** The cases (α) and (β) are used but not defined; the definition is in [D3, 6.1]. *Suggested text:* "(α) j ≥ u+12kK+K: then a_k consists of the letters e_i with u+12kK<i ≤ v. (β) j<u+12kK+K: then a₀ consists of the letters e_i with u<i ≤ v−12kK. As κ ≤ 1/(100(k+2)), all parts have length ≥ 6K, and j+K ≤ v−12kK in the case (β)."

**F3 (wording; line 478).** "… is a product of independent matrices *only if* all the spaces 𝖵₀,…,𝖵_k are fixed" is an explanation, not a proved statement. Better: "in general only if".

**F4 (information; 8.3(a)).** The text says that [C] is still being audited. The three statements that the object uses are correct; see part 6.

## 3. Section 5 line by line

**The time u.** In Case 2 of Proposition 11, u is the smallest i ∈ [0,N₀] with π_{i,b₁}=0. "Smallest" only makes the choice depend on the class alone; the proof needs only u ≤ N₀ and π_{u,b}=0 for all b ∈ 𝖡. The second fact follows from non-negligibility, because a non-negligible class has no jump π_{i,b_m}=0, π_{i,b_{m+1}}=1. Then v=u+N₀−K ≤ 2N₀−1.

**Which side is near what.**
- *Left side* (y′, time u, ν₀=P_A⁰): it avoids all heavy p-spheres through p_𝐤 at all scales of 𝖡. So it does not concentrate near affine p-planes (Lemma 12) and may concentrate near (p+1)-planes: p₁=p+1.
- *Right side* (x, time v, P₀=ν_A⁰): nothing is known except (1.1). So it does not concentrate near (p−1)-planes (Lemma 1) and may concentrate near p-planes: p₂=p.
- p₁+p₂=2p+1=d. The order of the arguments in 𝒥 and in P_WX₁⋯X_kP_V (W on the left, dim W=p+1; V on the right, dim V=p) is correct.

**5.1.**
- All parts have length ≥ 6K if (12k+7)κ ≤ 1. In the case (β) one needs (24k+3)κ ≤ 1. Both hold.
- *Y(𝐦) ⊂ Y_A:* X_u=p_𝐤, |y′−Y_u| ≤ Cϱ (equality of the points for u<K), and π_{u,b}=0 for all b.
- *X(𝐦) ⊂ X_A:* |x_j−X_j| ≤ Cϱ also if j+K>v, since x is close to p_R. By F2, x_j and Y_j (case α) or X_j and Y_j (case β) depend only on A and x. So X_A depends only on A.
- *(5.4):* after two applications of Cauchy–Schwarz the integral is ∫_{X_A²}|∫_{Y_A}…|² ≥ 0 for every (b_h) ∈ ∏𝓑_h. Therefore the average may be extended to all (b_h). The linearisation error is Mτ=M^{-5}.

**5.2, hypotheses of Proposition 8.**
- *(2.2)* [C, Proposition 3] counts elements of Γ, and by [D3, (4.3)] each element of Γ is represented by ≤ C weak words of length 6K. With #𝓑_h ≥ cτ^{-δ} this gives P(|‖X_h‖−t| ≤ ρ) ≤ Cρ^{κ₁} for τ^{1/6}=M^{-1} ≤ ρ ≤ 1. There is no loss.
- *(2.3), left, affine p-planes (p=p₁−1):* Lemma 12 and division by μ(Y_A) ≥ M^{-ε_g} give the loss M^{ε_g+b₁}, with ε_g+b₁ ≤ 3ε₅^B/8<ε₅^B.
- *(2.3), right, affine (p−1)-planes (p−1=p₂−1):* Lemma 1 with l=p−1 and (1.1). The loss is M^{ε_g}, and β ≥ ω₁/2.
- ω ≤ κ₁ε̂/256 is part of the definition of ω.

**5.3.**
- *The plane.* The loss is M^{-ω−ε_g} ≥ M^{-2ω}, so N=W^⊥ satisfies (4.1). Here dim N=d−(p+1)=p: this is the place where d=2p+1 is used.
- *The p-sphere.* L_A=F(q,U)+R(D_qz₀+𝐨) has dimension p+2, and L ∈ 𝔏 exists.
- *The event.* For unit u ∈ U the vector P_WO_𝐦u has length ≤ Cϱ^{1−ε̂}. Since dim U=dim N, this gives d(O_𝐦U,N) ≤ Cϱ^{1−ε̂}. Then d(L_m,L) ≤ Cϱ^{1−2ε̂}+Cϱ^{1−ε̂}+ϱ^{1−3ε̂} ≤ ϱ^{1−4ε̂}. This is (4.5).
- *Counting.* |𝓞^♯| ≥ cΣ_Ar^{|A|δ}(π_A/2)M^{-2ω}, because r^{mδ}∏#𝓑_h ≍ r^{|A|δ}, and N̂,L depend only on A.
- *Contradiction.* i=j−u ∈ [K,m]. L′ ∈ H_w needs ε″<ε′ and (1−ε′)ω₁ ≥ ω₁/2. In the case (α), x_j,Y_j ∈ L′^{[w/2]} contradicts x ∈ X_A; in the case (β), X_j,Y_j ∈ L′^{[w]} contradicts X_A≠∅.

**5.4 and the sum over classes.** Hölder with the exponent β′/4 gives the exponents −5, −ε_g, −ε₆^B/4 and (6ω−ω₁/5)β′/4, and 6ω<ω₁/10. The number of classes is ≤ 2^{(2N₀+1)q+4N₀}, a constant.

## 4. Section 6 line by line

**The two applications (line 369).** Case 1: w²𝖬=r^{2b₁K−⌈2b₁K⌉} ∈ [1,r^{-1}], and K′ε′ ≥ 2b₁κN₀ε′ ≥ 1. Case 2b: w²𝖬=ϱ^{-2ε′}=𝖬^{ε′}. In both cases 1 ≤ K′ ≤ 2K, i₂ ≤ 2N₀−1 and 𝖬 ≥ T^{2κb₁}.

**(6.2).** All five relations hold; the third one uses only ε′ ≤ 1/(400d). #𝓛 ≤ 2w^{-ω₁} needs ε′β/4>2ω₁.

**6.1.** |a_k|=N₀−K′−12kK′ ≥ N₀/2 ≥ 12K by the choice of κ. (6.3) is [D3, (1.5), (4.2)], and Tr^{i₂−i₁}=𝖬.

**6.2.** χ_{i,b}=0 means that (6.4) holds for *every* pair of admissible spaces. This is what allows the choice in Lemma 16. One step of the transport costs Cr^{-2}w+w₁+Cw ≤ Cw₁. The maps O_eR_{x−q_e} are isometries, so over ≤ 2N₀ steps the errors only add; the factor r^{-2} is never iterated. The formula |Y_{i′}−q_𝐠| ≤ C(ϱ+r^{i′−i}) also holds for i′<K.

**6.3, Lemma 16.** I checked these points in particular.
- X_{j_h},Y_{j_h} (h ≤ k) are functions of (y,l,𝐦), because |a_k| ≥ K. X_{i₂},Y_{i₂} are functions of (𝐦,R), because i₂−i₁ ≥ K. Since the class is given by 𝒬^- and 𝒬^+ separately, the l found for y′ and the R found for x form *one* path of the class.
- (6.7) also holds if the blocks are shorter than K (Case 1, K′ much smaller than K): the error is then r^{6K′}=τ ≤ w^{12}.
- 𝖵_h(L) depends on (A,h,L) only. The identity O_{a_{h−1}b_h}R_{q_{b_h}−p_{a_h}}=X_h/‖X_h‖ is exact.
- C₆ is chosen first (admissibility), then C₇. There is no circle. The selections are Borel, because H_w is compact.

**6.4, Lemma 17.** ‖S_h−1‖ ≤ ε₁². In the induction the error component in 𝖵_{h−1}^⊥ returns to 𝖵_{h−2} with a second factor ε₁. The third claim follows by transposition. (6.9): Lemma 3(d) with q=p_{a₀} and q=q_{a_k}. Cells: (C𝖬^{2ε′})^p·(C𝖬^{2ε′})^{d−p}. (6.10): each of the four errors is ≤ C𝖬^{-2ε′}w₁², and 𝖬·𝖬^{-2ε′}w₁² ≤ 𝖬^{-ε′/2}.

**6.5.** Answers to the main questions:

- *Which matrices are conformal matrices of R^p?* X̂_h=‖X_h‖Ô_h: 𝖵_h→𝖵_{h−1}, where Ô_h is the isometric part of P_{𝖵_{h−1}}O_h|_{𝖵_h}. In fixed orthonormal bases of the 𝖵_h this is an element of CO(p) with an arbitrary rotation part. Proposition 9 needs no hypothesis on the rotation parts.
- *Why is there no concentration near (p−1)-planes?* An affine (p−1)-plane E ⊂ 𝖵₀ is an affine (p−1)-plane of R^d. By Lemma 1 it comes from a space S with dim S=p+1, that is, from a round (p−1)-sphere, and (1.1) applies. The source is the hypothesis α_{p−1}(Γ) ≥ α₀. The thickness s or w₁ ≤ 𝖬^{-1/3} changes β to β/3.
- *Is the hypothesis necessary for this step?* Yes: for measures on orthogonal lines in R² and scalars X_h we have ⟨ξ,X₁⋯X_ku⟩=0, so 𝒥=1.
- *Why must the directions at all times j_h be fixed?* For p=1 the restriction of X₁⋯X_k to the line 𝖵_k is ±∏‖X_h‖. The sign disappears after Cauchy–Schwarz, and the condition on the b_h can be dropped. For p ≥ 2 the restriction is an element of CO(p) whose rotation part depends on the path 𝖵_k → X_k𝖵_k → X_{k−1}X_k𝖵_k → …. If only 𝖵₀ and 𝖵_k are fixed, the condition X₁⋯X_k𝖵_k ≈ 𝖵₀ does not define a product set, and the restricted factors are not independent. If 𝖵₀,…,𝖵_k are fixed, the condition splits into one condition for each b_h. The times inside a block a_{h−1}b_h need not be fixed.
- *Number of the choices.* ≤ (2w^{-ω₁})^{k+2} ≤ C𝖬^{ω₁(k_A+2)/2}=C𝖬^{ε′β/(4000d)} ≤ 𝖬^{ε′/100}. This is not a forbidden factor, because k_A is fixed before ω₁ (it depends only on p,β,κ₁), and ω₁ contains the factor 1/(k_A+2). The gains against it are 𝖬^{ε′/2} and more.
- *Independence.* Conditioning on the class enters only through α_𝐦 and β_𝐦. They disappear after Cauchy–Schwarz, where the integral is ≥ 0 for every (b_h) ∈ ∏𝓑_h(𝐋). Conditioning on directions replaces ∏𝓑_h by the product set ∏𝓑_h(𝐋). So the b_h, and hence the X̂_h, are independent and uniformly distributed on the 𝓑_h(𝐋).
- *Norm condition.* The conditional probability is ≤ P_h^{-1}Cρ^{κ₁} ≤ C𝖬^{ε₅^A/4}ρ^{κ₁} if P_h ≥ 𝖬^{-ε₅^A/4}; otherwise the trivial bound is used.
- *Exponent count.* Q(ν_j),Q(P_{j′}) ≤ 𝖬^{-(p−1/8)} and the kernel in R^p give (ϱρ₀)^{-p/2}ϱ^{p−1/8}=ϱ^{3p/8−1/8} ≤ ϱ^{1/4}, ϱ=𝖬^{-1}, ρ₀=ϱ^{1/4}. The total dimension is 2p−1/4 against the required p.
- *Sum.* Thin cells or small P_h: 𝖬^{2dε′−ε₅^A/4} ≤ 𝖬^{-98dε′}. Main term: 𝖬^{-ε_A/4} ≤ 𝖬^{-100dε′}. Phase error: 𝖬^{-ε′/2}. Together with the lists: ≤ 𝖬^{-ε′/4}.

*Remark.* The quadratic error in (6.10) is essential. Without the projection to R^p, with neighbourhoods of width 𝖬^{-1/2} in R^d, the same argument gives 𝖬^{d/2−p+1/8}=𝖬^{5/8}, which is useless.

## 5. Section 7 line by line

**From the bilinear forms to the resolvent.** I went through [D3, §8] for general d.
- *(H).* Used for n=d. See F1 for the hypotheses. s ∉ R gives λ₀=s−d ∉ −d/2−½N₀, also for δ=d/2 and Re s=d/2.
- *Lemma 21.* The transform is injective for s ∉ {0,−1,−2,…}, by zonal harmonics on S^d; the leading coefficient 2^ks(s+1)⋯(s+k−1)/k! does not depend on d.
- *8.2.* f extends to C¹ functions because δ−σ<1. F_max<∞ and F_max>0. No dimension enters.
- *Lemma 22.* r^{2N₀}=T^{-2} gives the loss T^{2ε}. *Lemma 23.* r^{3N₀}=T^{-3} gives the loss T^{3ε}. The number 3 is the number of blocks of length N₀, not the dimension.
- *Conditions on i₁,i₂.* i₂ ≤ 2N₀−1 makes G a function of R only. i₂−i₁ ≥ N₀−2K gives λ_𝐦+Tλ_𝐦² ≤ CT^{-1+4κ} ≤ Cr. i₁ ≤ N₀+K gives Tr^{n−i₁} ≤ T^{-1+κ} ≤ r. Proposition 11 supplies exactly these bounds.
- *End.* F_max ≤ CT^{5ε}(T^{-ε*}+T^{-1/N₀})F_max, and 5ε=(5/6)min(ε*,1/N₀).

**Normal form, subgroups.** Γ is torsion-free, so every γ≠1 is loxodromic with its fixed points in Λ; hence a point ∞ ∉ Λ has a trivial stabiliser. The orientation preserving subgroup has index ≤ 2 and the same Λ, δ, measure and sphere exponents, and poles of R are poles of R⁺. Orientation reversing elements cause no problem in Sections 1–6, where O_γ ∈ O(d) is arbitrary.

**δ=d/2.** There are no poles with Re s>δ for δ ≤ d/2. The value δ=d/2 is not special elsewhere.

**Dependence of ε.** β=α₀/9 depends on α₀ only. All constants of 3.1 depend on d and β. The constants C₀, C_N, c₂, C₅, C₆, C₇ depend on Γ and enter only T₀. Theorem W also needs α₀ ≤ δ, which is (0.1).

**Corollary 3.**
- [E, Corollary 3] gives δ ≤ ⌊(q−1)/2⌋. With δ>⌊q/2⌋−1 it follows that q ≥ 3 and q is odd.
- q=3: [D3, Corollary 2] with δ₀=min(δ,3/2); its hypotheses δ ≤ D/2 and D ≥ 3 hold.
- q=2p+1 ≥ 5: p−1<δ ≤ p<q/2, so 1.1 applies to Γ_S. The restriction to S has a finite kernel ([U, Lemma 7.1]), which is trivial because Γ is torsion-free. (0.1) in dimension q gives α_{p−1}(Γ_S) ≥ δ−(p−1)=η ∈ (0,1].
- Γ_S may contain orientation reversing elements of H^{q+1}; Proposition 11 allows them. (H) is applied to Γ in dimension D. The distribution f ∈ 𝒟′(R^D) may contain derivatives normal to R^q; this does no harm, because the test functions are C¹ functions on R^D and only F_c^* is used.
- ε(q,min(η,1)) is the same for all n of the subsequence, as δ is fixed. T₀ depends on n, which is allowed.
- *Remark after 7.2.* p<δ ≤ p+½=q/2 is allowed in Proposition 11. For a smaller sphere of dimension q′<q, ⌊(q′−1)/2⌋ ≤ p−1 ≤ δ−η, and the last sentence of [E, Corollary 1] gives a bound that depends only on q′ and η. It covers all exponents up to q′, so δ>q′/2 does no harm; the case Λ_Γ=S (δ=q′) is treated in the proof of [E, Corollary 3].

## 6. The statements used from [C]

- **Lemma 1** (j=p−1). If the functional 𝔅(·,𝐯(x₀)) is ≤ w^{1/4} on S, the set lies in a ball of radius Cw^{1/8}. Otherwise a sign change of a quadratic polynomial gives an isotropic vector of S within Cw^{3/4}, so the set is near a round sphere of dimension ≤ p−1. The exponent α/8 with α ∈ (8α₀/9,α₀) gives (1.1) with β=α₀/9. **Valid.**
- **Proposition 3.** L=d+3, a=1/(16L), a₂=a/4, κ₁=a₂δ₀2^{-L}; this agrees with 3.1. If the proportion of bad elements were >Cρ^{κ₁}, there would be a configuration with 2^L sequences in the set and with separated fixed points. The recursion 𝔪_{i+1} ≥ cρ^{2a+2a₂}𝔪_i−Cρ has the total exponent L(2a+2a₂)=5/32<1 and gives d+3 linearly independent vectors in R^{d+2}, a contradiction. It holds for all x,y and needs no lower bound for α_j. **Valid;** at both places of use δ₀=β ≤ δ, c₁=c₂/2, λ_b ≍ τ and ρ ≥ τ^{1/6}.
- **Proposition 4.** The proof of [E, Proposition 1] uses the hypothesis on ν₀ at three places. The replacements are correct: the condition on affine (p−1)-planes is inherited by gξ−g′ξ′, by the discretised sets, and in the choice of independent directions (ϱ^{c₆β−ε₅} ≤ ϱ^{c₆β/2}). (a) holds for p=d, because Steps 1–4 there do not use p<d. **Valid.** The algebraic input for CO(p) with arbitrary rotation parts is [U, Proposition 3.1], which is stated for every dimension d ≥ 1, so it may be used with p in the place of d. It rests on He–de Saxcé, arXiv:1806.06375v3, Theorem 2.3. I compared the quotation in [U, (Q3)] with the source; it is correct. The hypotheses are verified in [U, 3.2] with G=(E^×)° and V=E for every *-subalgebra E ⊂ M_d: covering numbers of the quotients from the norm condition, distance from proper stabilisers by the minimal choice of dim E, and distance from proper left ideals with X={½I}. I followed that verification line by line and found it correct.

## 7. Second derivation of Section 6

It uses tangent planes and derivatives instead of linear algebra in R^{d+2}, a different proof of Lemma 17, and a weaker form of Proposition 9. From the text it takes only the coding facts (3.1), (3.2), (5.1), Lemmas 1, 2 and 3(b),(c), the bits, the norm condition and (2.1)(a).

**D1. Dictionary.** Let 𝐯(x),𝐯(y) ∈ L ∈ Gr(p+2,d+2), x≠y. 𝔅 has signature (1,p+1) on L, so S={z: 𝐯(z) ∈ L} is a round p-sphere, and dir(L,x)=T_xS (differentiate 𝐯(z(t)) ∈ L). The inversion J(·−x) maps S to an affine p-plane, whose direction is T_xS and also R_{x−y}T_yS; so T_yS=R_{x−y}T_xS. For Möbius maps T_{g(x)}(gS)=g′(x)T_xS, and g′(x) acts on Gr(p,d) by an isometry.

**D2. Derivative cocycle.** Let g_h=a_{h−1}b_h, P_h=p_{a_h}, G=g₁⋯g_k, 𝐦=Ga_k. By [D3, (1.5)] and |q_{g_h}−q_{b_h}| ≤ Cτ

  g_h′(P_h)=τλ_{a_{h−1}}X_h(1+O(τ)), and *exactly* λ_𝐦O_𝐦=G′(P_k)·λ_{a_k}O_{a_k}.

So X_h is, up to a known scalar, the derivative of g_h at P_h. The orbit z_k=P_k, z_{h−1}=g_h(z_h) satisfies |z_h−P_h| ≤ Cτ, and the chain rule gives (6.3).

**D3. Tangent planes along a path.** Let z^{i₂}=X_{i₂}, z^i=e_{i+1}(z^{i+1}), so |z^i−X_i| ≤ Cϱ. Let S_i be a p-sphere through z^i and Y_i whose space is within Cw of L_i, and θ_i=T_{z^i}S_i. χ_{i,b}=0 says that the spaces of S_i and e_{i+1}(S_{i+1}) differ by ≤ Cw₁. Both spheres contain z^i, so d(θ_i,e_{i+1}′(z^{i+1})θ_{i+1}) ≤ Cw₁. Derivatives act isometrically, so the errors add:

  d(θ_i,(e_{i+1}⋯e_{i′})′(z^{i′})θ_{i′}) ≤ Cw₁ for i₁ ≤ i<i′ ≤ i₂.

If L_h ∈ 𝓛 is s-close to L_{j_h}, then d(𝖵_h(L_h),θ_{j_h}) ≤ Cs, since |z^{j_h}−P_h| ≤ Cw. With D2 this gives d(X_h𝖵_h,𝖵_{h−1}) ≤ Cw₁ and d(𝖵_k,O_{a_k}𝖴) ≤ Cw₁. This is (6.6).

**D4. Lemma 17 by the block decomposition.** Choose Q_h ∈ O(d) with Q_h𝖵_h=R^p×0 and let N_h=Q_{h−1}(X_h/‖X_h‖)Q_h^{-1}, with diagonal blocks N₁₁,N₂₂ and ‖N₂₁‖ ≤ ε₁. Polar decompositions N₁₁=C₁A_h, N₂₂=C₂D_h and K_h=diag(A_h,D_h) give an orthogonal matrix N_hK_h^{-1} with positive diagonal blocks C₁,C₂ and off-diagonal blocks S₁,S₂. Orthogonality gives C₁²=1−S₂^TS₂, C₂²=1−S₂S₂^T and S₁=−S₂^T. Hence N_h=(1+Z_h+O(ε₁²))K_h with a skew *off-diagonal* Z_h, ‖Z_h‖ ≤ ε₁. The K_h are block-diagonal, and conjugation by them keeps Z_h off-diagonal. So

  N₁⋯N_k=(1+ΣZ_h′+O(ε₁²))K₁⋯K_k.

The first-order error is off-diagonal: the first diagonal block is A₁⋯A_k+O(ε₁²), and the off-diagonal blocks are O(ε₁). A_h is the isometry of the text. This is (6.8).

**D5. Phase and average.** Write ξ−ξ₀=(s₁,η₁), 𝗎−𝗎₀=(s₂,η₂). By D4 the second difference of the phase is 𝖬t_A⟨s₁,X̂₁⋯X̂_ks₂⟩+O(𝖬·𝖬^{-2ε′}w₁²)+O(𝖬τ). As X̂_h is a function of b_h and the b_h run through a product set, Cauchy–Schwarz (twice) and positivity give (6.12).

**D6. Growth on one side is enough.** *Claim: under the hypotheses of Proposition 9, 𝒥 ≤ M^{-ε_A} with constants depending only on p,η,κ, using (2.1)(a) for ν only.* By (2.1)(a) with l=p, ε=η/4 there is j ≤ k₁ with Q(ν_j) ≤ ϱ^{p−η/4}. For P use the trivial bound Q(P) ≤ max_mP(□_m) ≤ CM^{ε₅}ϱ^η. Let X=X_{j+1}⋯X_k, X′ an independent copy, ρ₀=ϱ^{η/(8p)}. If |‖X‖−‖X′‖| ≥ ρ₀, then

  |I(X−X′)| ≤ C(ϱρ₀)^{-p/2}ϱ^{(p−η/4)/2}M^{ε₅/2}ϱ^{η/2}=Cϱ^{5η/16−ε₅/2}.

The opposite event has probability ≤ CM^{ε₅}ρ₀^κ=Cϱ^{κη/(8p)−ε₅}. With ε₅ ≤ κη/(16p) both are ≤ Cϱ^{κη/(16p)}. [D3, Lemma 8] finishes the proof. So a total dimension p+(something) is enough, while the text has almost 2p. *The multilinear step in Section 6 is not a borderline case;* only the size of the errors in the directions is critical, and D4 treats it.

**D7. Sum.** As in 6.5: 𝖬^{ω₁(k+2)/2}(𝖬^{-ε′/2}+𝖬^{2dε′−ε₅^A/4}+𝖬^{-ε_A/4}).

The two derivations agree in every statement and exponent.

## 8. All replacements in [D3]

I searched [D3, §§4, 6, 7, 8, 9.1] for the dimension, for δ₀ and for the number 3. The object treats all of them correctly. For those marked * it does not say explicitly that the number is not a dimension, or that the step is not needed.

| Place in [D3] | There | Here |
|---|---|---|
| 4.1, hypothesis | 0<δ₀ ≤ 1, δ₀ ≤ δ ≤ 3/2 | (1.1) and 0<β ≤ δ ≤ d/2, β<1 |
| 4.1, κ₁ | δ₀/1080 | a₂β2^{-d-3} |
| 4.1, η in Prop. 13 | δ₀/3 | β/3 (this 3 comes from 𝖬^{-1/3}, not from d) |
| 4.1, ε′ | min/400 | min/(400d) |
| 4.1, ω₁ | ε′δ₀/2000 | ε′β/(2000d(k_A+2)) |
| 4.1, ω | ε̂ω₁/40 | min(ε̂ω₁/40,κ₁ε̂/256) |
| 4.1, 1/N₀ | ≤ 10^{-3}ε′δ₀κb₁min(ε₅^B,ω)/(k_B+2) | the same with β for δ₀ and a further factor 1/d |
| 4.3 and §8, n=3N₀ * | 3 blocks | unchanged, not the dimension |
| 4.2, 5.1, 6.2, 7.2, distances ≥ c₂/3 * | — | unchanged, not the dimension |
| 4.2, Lemma 14, 8.2 | R³ | R^d |
| 4.4 | Gr(3,5) | Gr(p+2,d+2) |
| Lemma 15 | δ₀/40, ε′δ₀/12, ε′δ₀/16, ε′δ₀/24 | β/10, ε′β/4, 3ε′β/16, ε′β/8 |
| 6.3, 6.4 | CO(3), M₃ | CO(d), M_d |
| 6.5, right side | balls, exponent δ₀ | affine (p−1)-planes, exponent β |
| 6.5, left side | affine lines | affine p-planes |
| 6.6 | V ∈ Gr(1,3), W ∈ Gr(2,3), normal n | V ∈ Gr(p,d), W ∈ Gr(p+1,d), N=W^⊥ ∈ Gr(p,d) |
| 6.6 | vectors up to sign | the distance d(·,·) |
| 7, (7.2) | s ≤ 𝖬^{-1/3} | w₁ ≤ 𝖬^{-1/3} |
| 7, lists | #𝓛² | #𝓛^{k+2} |
| 7.1 | scalars ζ_h | X_h ∈ CO(d), X̂_h ∈ CO(p) |
| 7.2, (7.5) | the whole word | each a_{h−1}b_h, and a_k |
| 7.3, cells | 𝖬^{6ε′}=𝖬^{2·3ε′} | 𝖬^{2dε′} |
| 7.3, (7.7) | unit vectors | Lemma 17 and (6.10) |
| 7.4, average | extended to ∏𝓑_h | over ∏𝓑_h(𝐋) |
| 7.4, trivial bound | if μ(D) or μ(D₂) is small | also if some P_h is small |
| 7.4, non-concentration | intervals and balls, δ₀/3 | (p−1)-planes, β/3 |
| 7.4, sum | 6ε′−100ε′ | 2dε′−ε₅^A/4 ≤ −98dε′ |
| 8.1–8.5 | H⁴, S³, R³, s(3−s), n=3, δ ≤ 3/2 | H^{d+1}, S^d, R^d, s(d−s), n=d, δ ≤ d/2 |
| 8.2–8.4, radii 2c₂, 5c₂/2, 3c₂ * | — | unchanged, not the dimension |
| 9.1, Λ in a sphere of dimension ≤ 2 | [U, Cor. 2(ii)] | [E, Cor. 3], which leaves only odd q ≥ 3 |
| 9.1 * | [U, Cor. 2(iii)] for δ ≥ 5/4 | not needed, since δ ≤ p<q/2 |
| 9.1 | R³, H⁴, S³ for Γ_S | R^q, H^{q+1}, S |

## 9. The case p=2, d=5 in full

- Ambient space R⁷. Heavy 2-spheres are L ∈ Gr(4,7). (1.1) for dim S ≤ 3, that is, for circles. (p₁,p₂)=(3,2). Normal type: Σ ∈ Gr(5,7). The spaces L_G have dimension ≤ 3=p+1, so they are light.
- κ₁=β/(512·256)=β/131072.
- ε′=min(ε_A,ε₅^A,1)/2000. ε″=0.2475ε′. c₃−4ε̂−c₅=0.05375ε′. ω₁=ε′β/(10000(k_A+2)).
- *Section 2.* a₀=ε̂/28. Lemma 5(ii): −5+(5/2)(1−a₀)+1/2+(3−a₀)/2+(2−a₀)/2=1/2−7a₀/2=1/2−ε̂/8. With σ ≥ ϱ^{1−ε̂/2} the gain is ϱ^{ε̂/8}.
- *Section 5.* V is a plane in R⁵, W has dimension 3, N=W^⊥ is a plane, and O_𝐦U ≈ N compares two planes.
- *Section 6.* X̂_h ∈ CO(2). No concentration near lines of R², from circles. Proposition 9: ϱ^{-5/4+15/8}=ϱ^{5/8} ≤ ϱ^{1/4}. Cells 𝖬^{10ε′}, ε₅^A/4 ≥ 500ε′, so 𝖬^{-490ε′}. Lists 𝖬^{ε′β/20000}.
- *Section 7.* s(5−s), n=5, δ ≤ 5/2. Corollary 1 covers 1<δ ≤ 5/2, and the new range is 1<δ ≤ 2.
- *Obstruction.* The three linked spheres of the obstruction note have dimension ⌊(5−2)/3⌋=1. They are circles, so α₁(Γ) → 0 in that family, and Theorem W does not apply. No contradiction.

## 10. Table of exponents and order of choice

| No. | Inequality | Used in | Why it holds |
|---|---|---|---|
| 1 | ε″<ε′/2 | 5.3 | ε″=0.2475ε′ |
| 2 | c₃−4ε̂−c₅>ε′/20, ε′β/20 ≥ ω₁/2 | Prop. 13(a) | 0.05375ε′; choice of ω₁ |
| 3 | ε″>c₃+c₅, 4ε̂<c₃ | Prop. 13(b) | definitions |
| 4 | c₅β/2=ε′β/64>ω₁/4 | Prop. 13, Step 1 | ω₁ ≤ ε′β/2000 |
| 5 | 4ω−ω₁/4 ≤ −ω₁/5 | Prop. 13, Step 1 | 4ω ≤ ω₁/1000 |
| 6 | (1/2−ε″)β>ω₁, β/8>ω₁ | Prop. 13, Step 2 | ω₁ small |
| 7 | 4ω+ω₁+(d+2)/K−β/4 ≤ −ω₁/5 | Prop. 13, Step 2 | (d+2)/K ≤ β/100 |
| 8 | ε̂ω₁/2−b₁>4ω, ε̂β>4ω | (4.2) | ε̂ω₁/2 ≥ 20ω, b₁ ≤ ω/2 |
| 9 | (24k_B+3)κ<1 | 5.1 | κ ≤ 1/(100(k_A+k_B+2)) |
| 10 | ω ≤ κ₁ε̂/256, ε̂ ≤ 1/4 | Prop. 8 | definition |
| 11 | ε_g+b₁<ε₅^B | (2.3), left | ≤ 3ε₅^B/8 |
| 12 | ω₁/2 ≤ β, ε_g<ε₅^B | (2.3), right | clear |
| 13 | ε_g ≤ ω | (4.1) | definition |
| 14 | (1−ε′)ω₁ ≥ ω₁/2 | L′ ∈ H_w | ε′ ≤ 1/2 |
| 15 | 6ω<ω₁/10 | 5.4 | 6ε̂/40<1/10 |
| 16 | 2/K ≤ b₁ε′/16 | r^{-2}w ≤ w₁, (N2) | choice of N₀ |
| 17 | 2b₁κN₀ε′ ≥ 1 | (6.1), Case 1 | choice of N₀ |
| 18 | (1−ε′)(1−ε′/2)/2 ≥ 1/3 | (6.2) | ε′ ≤ 1/(400d) |
| 19 | ε′β/4>2ω₁, 3ε′β/16−2ω₁ ≥ ε′β/8 | #𝓛, (N2) | ω₁ ≤ ε′β/2000 |
| 20 | 2κ(12k_A+1) ≤ 1/2, 12κ ≤ 1/2 | 6.1 | choice of κ |
| 21 | ω₁(k_A+2)/2 ≤ ε′/100 | lists 𝐋 | =ε′β/(4000d) |
| 22 | 2dε′−ε₅^A/4 ≤ −ε′/2, ε_A/4 ≥ ε′/2 | 6.5 | ε₅^A,ε_A ≥ 400dε′ |
| 23 | ε′/100−ε′/2<−ε′/4 | end of 6.5 | clear |
| 24 | 1−4κ ≥ 1/N₀, 1−κ ≥ 1/N₀ | [D3, 8.4] | κ ≤ 1/100 |
| 25 | 5ε<min(ε*,1/N₀) | 7.1 | ε=min/6 |

*Order of choice:* d,β → κ₁ → (k_A,ε₅^A,ε_A) → ε′ → ε̂,c₃,c₅,ε″ → ω₁ → ω → (k_B,ε₅^B,ε₆^B,β′) → q,b₁ → κ → N₀,K → ε* → ε. Each number depends only on numbers to its left. In particular k_A does not depend on ω₁, and k_B is allowed to depend on ω₁, ω, ε̂. *The system is solvable in the stated order.* An admissible ε* is ½min(κb₁ω₁/2, κb₁ε′β/8, κb₁ε′/2, κc) with c from Proposition 14.

## 11. Attempts to break the statements; numerical tests

*By examples.*
- **Λ in a round p-sphere.** All times are pure, and only Section 6 is used. The result is consistent with [U, Corollary 2(iv)].
- **Λ in a round (p+1)-sphere.** The left side may be near a (p+1)-plane, but the right side is not near a p-plane if p-spheres are light. Then Proposition 6 is used. Consistent.
- **Two linked p-spheres S₁,S₂.** Let S₁,S₂ be orthogonal great p-spheres of S^{2p+1}. If one switches from S₂ to S₁ at the time u and all later letters preserve S₁, then O_𝐦 maps the tangent space of S₁ near q_𝐦 to the tangent space of S₁ near p_𝐦, up to O(λ_𝐦). The latter is the normal space N of the left (p+1)-plane, which is the image of the (p+1)-sphere through S₂ and p_𝐦. So there is *no* cancellation on (u,v). This is exactly the situation in which all later times are pure, and Case 2b then gives the cancellation on (u+K,v), inside S₁. If there is one more switch from S₁ to S₂ in [u+K,v], and x ∈ S₂, then O_𝐦V lies in the left (p+1)-plane instead of N, and there is cancellation. This agrees with Proposition 13, and the text handles both cases.
- **The obstruction note.** Its linked spheres have dimension ⌊(d−2)/3⌋=⌊(2p−1)/3⌋ ≤ p−1 for p ≥ 2, so they are excluded by α_{p−1}(Γ) ≥ α₀. No contradiction with Theorem W.
- **Orthogonal lines in R² with scalars X_h.** 𝒥=1. The hypothesis on (p−1)-planes in Proposition 9 cannot be dropped.

*By computer (my own programs, in `checks/gap-odd-dimensions-audit-c`; numerical evidence is not proof).*
- `check_partC.py`: (1.5), the chain rule, the X_h identity, Lemma 3(a), and the exact formula for |y′−𝐦(x)|², for d=5 and 7: errors <10^{-12}. Lemma 17 for ε₁=10^{-1},…,10^{-4} and k=1,3,6: the error of the diagonal block divided by ε₁², and the off-diagonal blocks divided by ε₁, stay bounded.
- `check_partC2.py`: transport of directions along 5 and 20 letters with r=10^{-2} and 10^{-3}: the error is ≤ 0.24·(number of steps)·w₁, although ‖ẽ‖‖ẽ^{-1}‖ ≈ r^{-2}.
- `check_partC3.py`: (6.3), (6.9) and (6.10) for Möbius words a₀b₁⋯b_ka_k, d=5,7,9, k=1,3, w₁ from 3·10^{-2} to 10^{-3}: the error in (6.10) divided by |s₁|w₁² stays ≤ 5.4. So it is quadratic in w₁.
- `check_constants.py`: 2000 random parameter sets in exact arithmetic, 43 inequalities each, all satisfied. Equality occurs only in ω ≤ κ₁ε̂/256, where it is allowed.
- `check_toy.py`: Proposition 9 for p=2 with self-similar sets: decay in M and k for measures that are not near lines, and 𝒥=1 for orthogonal lines.

## 12. What I did not check

- ALLDIM and P402 (cited only for Corollaries 1 and 2).
- The proofs of the quoted theorems of He–de Saxcé, Balog–Szemerédi–Gowers and Plünnecke–Ruzsa, and of Hadfield's proposition. For He–de Saxcé and Hadfield I checked the statements in the sources and their hypotheses at the places of use.
- Sections 1–4 are the parts of two other auditors (`AUDIT-A-GAP-ODD-DIMENSIONS.md`, `AUDIT-B-GAP-ODD-DIMENSIONS.md`). I re-read them as input for my part and found no error, but this is not a verdict on them.
