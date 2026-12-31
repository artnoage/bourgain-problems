*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text, and that had audited `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md` before. No human has checked it. The object is the first version of `NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md` (Sections 0 to 2 and 4 to 6; Section 3 as second reader). It found no gap and no mathematical error. Its findings concern sentences on the meaning of the results (F1, F2), the proposed texts for the sheet of the problem and for two older notes (F3), and wording (F4 to F6). They are carried out in the published version and in these texts, in part with the words of the first report or of the author; of the double letters in F6 only the two polynomials of 3.7 are changed. The optional shorter proof of 5.3 (F7) is not used, but the note refers to it at the end of 5.3; the present proof is correct. The letter 𝐡 is a sans-serif h in the original report and in the audited version. The programs are in `checks/short-sums-every-dimension-2`. sha256 of the original report: 3c76bcd1770c628ef89e6aafc7b404ab479b5153fe8c0c5566f42489798c4c50.*

# Audit of `NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md`, Sections 0 to 2 and 4 to 6, and Section 3 as second reader (auditor 2 of 2)

**Object.** First version, 39713 bytes, sha256 `9bf32b1c0c4797bf0cf45c921bf56db355a4b6ca341ccf2b0f0ddf3826c8ddba`, and the proposed texts for the sheet of the problem, for OBS and for SF, 2103 bytes, sha256 `cb878577bb527bccf189786e3b96edf0d5f41796de9e0fac36a38669f88e167b` (both checked). My part: Sections 0, 1, 2, 4, 5, 6 and the proposed texts line by line, Section 3 as second reader. I read the whole text, SF (sha256 `d9bfcf87…`), OBS (`f33d22f3…`), of ALLDIM (`a0f7cbf5…`) the parts that are used, and the published sheet of the problem. No search of the literature was made. I have not seen any other report on this text.

**Result.** I found no gap and no mathematical error. The proofs can stay as they are. Theorem 1, Proposition 2 and Corollaries 3 to 5 are correct, given Theorem A(a) and Lemmas 1 and 3 of ALLDIM. No constant is used before it is chosen, and ε depends only on the numbers named in the statements. To be changed are sentences about the meaning of the results:

- Section 6, item 2, does not name everything that is not proved (F1);
- the introduction says "uniformly" without two restrictions that are needed (F2);
- in the proposed texts for the sheet, OBS and SF three of the four new texts include cocompact groups, for which nothing is proved, and the sentence for the sheet is longer than two lines (F3).

## 1. Verdicts

| Place in the text | Verdict | See (this report) |
|---|---|---|
| Introduction ("What it is about") | VALID WITH MINOR FIXES | F2 |
| Section 0, definitions and (0.1) | VALID WITH MINOR FIXES | F6 |
| Theorem 1 (statement; proof as second reader) | VALID | Section 5 |
| Section 1, (1.1)–(1.7) | VALID | (a) |
| Lemma 3 | VALID | (a) |
| Lemma 4 | VALID | (a), 4.3 |
| Lemmas 5, 6, 7 and 3.5–3.7 (second reader) | VALID | Section 5 |
| Proposition 2 and the paragraph after it | VALID | (b), 4.1 |
| Lemma 8 | VALID | (c) |
| Corollary 3 | VALID | (d), (f) |
| Corollary 4 | VALID | (e), (f), 4.2 |
| Corollary 5 | VALID WITH MINOR FIXES | F4, F5, (g) |
| Section 6 | VALID WITH MINOR FIXES | F1, (h) |
| Proposed texts for the sheet, OBS and SF | VALID WITH MINOR FIXES | F3, (i) |
| **My part as a whole** | **VALID WITH MINOR FIXES** | |

## 2. Findings, by seriousness

None of them touches a proof.

**F1. Section 6, item 2: not complete. Change before publication.**

- Item 1 is about y∈C_0, in general a set of μ-measure 0. SF says this in its item 2(v); here it is missing. Also missing is the remark of SF, 2(i), that there are many other classes of words, with which the estimate has not been combined.
- (ii) speaks only of δ₁ ≤ p−1. But the saving that is obtained tends to 0 for δ₁↓p−1, and also for θ₀→0 (κ₂=θ₀/2).
- Item 1 is for one fixed p. OBS, 4.1, asks for all groups Γ^{(D)} in a given dimension d, with a saving that depends on d and on a lower bound for δ_Γ. For all groups of OBS, 4.5 (G_k not cocompact), this follows only if δ_Γ ≥ ⌊(d−2)/3⌋−1+2η. If d ≥ 8 and δ_Γ ≤ ⌊(d−2)/3⌋−1, then the groups with p=⌊(d−2)/3⌋ have δ₁ ≤ δ_Γ ≤ p−1, and for them we have no bound that is uniform. (For d=5,6,7 only p=1 occurs, and SF is enough.)
- "one has to use that the points w_i are points of an orbit and that the coefficients are special": this is said of every proof. Proposition 2 shows it only for proofs by an estimate as general as Theorem 1.

*Corrected text of item 2:* "*What is not proved.* (i) A uniform improvement of the spectral gap for d ≥ 5 and δ ≤ ⌊(d−2)/3⌋, not even for the groups Γ^{(D)} of item 1: there are many other classes of words, and Theorem 1 has not been combined with the estimates of the earlier notes. The sum over 𝒲 is estimated only for y∈C_0, in general a set of measure 0. (ii) For p ≥ 2 and δ₁ ≤ p−1 an estimate for the sums of Corollary 5 whose saving depends only on p, θ₀ and on a lower bound for δ₁. In this range α(G) can be arbitrarily small, and by Proposition 2 an estimate for arbitrary coefficients is then not sufficient; a proof by bilinear sums would have to use more about the points w_i and the coefficients. Also for δ₁↓p−1 the saving that we obtain in terms of δ₁ tends to 0. So for d ≥ 8 we know the estimate of OBS, 4.1, with a saving that depends only on d, q, θ₀ and a lower bound δ₀ for δ_Γ, for all groups of OBS, 4.5, with G_k not cocompact only if δ₀>⌊(d−2)/3⌋−1. (iii) Corollary 4 for κ ≤ ½, so nothing for θ₀=0 in OBS, and nothing uniform for θ₀→0. (iv) Cocompact groups (δ₁=p)."

**F2. Introduction: two sentences say a little too much. Change before publication.**

- "the estimate is true for groups with exponent ≥ p−1+η, uniformly": cocompact groups (δ₁=p) are not covered, and ε depends on θ₀. *Corrected text:* "for every fixed θ₀∈(0,½) the estimate is true for groups with exponent in [p−1+η,p), with a saving that depends only on p, η and θ₀."
- "The saving depends only on d, on κ, and on the exponent α(Γ)": in Theorem 1 it depends on γ, too. *Corrected text:* "The saving depends only on d, on κ (in Theorem 1 also on γ) and on a lower bound for the exponent α(Γ), which measures …". The same holds for the sentence "For δ_Γ ≥ d−1+η …".

**F3. The proposed texts for the sheet, OBS and SF. Change before publication.**

- *Item 1 (sheet).* "if their exponent is at least p−1+η" includes the cocompact groups. And the text has about 2.2 lines (measured with the character widths of the font in `problem.pdf`; two are allowed). *Corrected text, about 1.9 lines:* `for \(p\)-spheres, \(p\ge2\), it is proved for groups with exponent in \([p-1+\eta,p)\), with a saving that depends on \(\eta\); for the others we do not know it, and a uniform gap does not follow from it.`
- *Not mentioned there:* the paragraph "Complete proofs" of the sheet names the file for each statement. With the new sentence it has to name the new note, too: "with the supplements `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md` and `NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md` on short sums".
- *Item 2 (OBS, first paragraph).* OBS, 4.5, includes the end point where G_k is cocompact. (And Corollary 5 has θ=½+θ₀<1.) *Corrected text:* "For the groups of 4.5 with p ≥ 2 it is proved, for every fixed θ∈(½,1), if their exponent is in [p−1+η,p), with a saving that depends on η (`NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md`, Corollary 5); for smaller exponents and for cocompact groups we do not know such an estimate.)"
- *Item 4 (SF, Section 6, 2(ii)).* *Corrected text:* "(*Added on 31 December 2026:* for convex cocompact groups whose limit set is not the whole sphere it is proved in `NOTE-SHORT-SUMS-IN-EVERY-DIMENSION.md`, with a saving that depends on …)", the rest as proposed.
- *Item 3 (OBS, 4.5)* is correct as proposed.
- The header calls the text by another file name.

**F4. Corollary 5: wording. Small.**  
"for all T ≥ 1" is missing. The base point o is not mentioned (C depends on it). "where C depends on G^{(D)},A₁,A₂,θ₀,δ_\*, but ε does not" says that ε does not depend on θ₀, against ε=ε(p,η,θ₀) in the line before. *Corrected text:* "… ≤ CT^{-ε} for all T ≥ 1, where ε>0 depends only on p, η and θ₀, and C also on G^{(D)}, o, A₁, A₂ and δ_\*."

**F5. 5.5, "(for a fixed choice of h)": correct, but one sentence should be added. Small.**  
Only one choice is needed for the proof. But the last sentence of the corollary speaks of "α(G)". *To be added:* "The number does not depend on the choice of h (ALLDIM, 9.1)." I checked this: for two choices let m=h′h^{-1}, and Λ and Λ′=mΛ the two limit sets. The pole of m (if there is one) is not in Λ, because ∞∉Λ′; so m is bi-Lipschitz on a neighbourhood N of Λ, with a constant M. The measure on Λ′ is ≤ C·m_\*μ, by its uniqueness. Let S′ be a sphere of radius ≥ R₁ or a hyperplane, S=m^{-1}(S′), ρ small, S′^{(ρ)}∩Λ′≠∅. Then m^{-1}(S′^{(ρ)}∩Λ′) ⊂ S^{(Mρ)}, and the radius of S has a positive lower bound that depends only on R₁, m and Λ: if S is very small, it lies in N, and S′=mS has a radius ≤ M times the radius of S. So every α that is admissible for hGh^{-1} is admissible for h′Gh′^{-1}, and conversely. ∎

**F6. Smaller points of wording.**

- Section 0, "(In ALLDIM only spheres are mentioned; …)": not so. In ALLDIM, Section 0, "sphere" means a round (d−1)-sphere or a hyperplane (radius ∞). *Better:* "(This is the definition in ALLDIM, where hyperplanes are called spheres of radius ∞.)"
- "(For d=1 there is one, by SF.)" Right, but SF, Theorem S, is stated for Schottky groups. *Better:* "(For d=1 there is one, by SF, Theorem S, applied to a Schottky subgroup of finite index, which has the same μ.)"
- In Section 6, item 1, "(SF, Corollary 2, is the case p=1, for every δ₁>0.)" says nothing about the saving. *Better:* "(For p=1 and all δ₁∈(0,1) see SF, Section 6; there the saving depends only on q, θ₀ and a lower bound for δ_Γ.)"
- After Proposition 2: "if and only if α is bounded below on the family". *Better:* "bounded below by a positive number", since α ≥ 0 always.
- Lemma 4: C depends on α₀, too (by the choice α₁=α₀/2 in (1.4)).
- *Sources:* (0.1) of the text is ALLDIM, (Q4)(ii); Section 6 uses (3) of OBS.
- Intervals in Corollaries 3 and 4: add "C depends also on the interval and on the bound for s". In 5.4, for Corollary 4, "the exponent for smooth χ" is the smaller one of ε(d,α₀,κ₂,α₀) and 2κ₂.
- 5.2: for v_ig=1 the number U_{i,g} is not defined. Add: "terms with Θ_i(p_g)=0 are read as 0".
- For fixed δ ≤ d−1 "α(Γ) is arbitrarily small" can be "α(Γ)>0 is arbitrarily small", because the limit sets in Theorem B are not contained in a sphere (ALLDIM, Lemma S). This says more, since for groups with α(Γ)=0 the failure is clear.
- Letters: Q₀ (number), Q_0 (cube), Q_0(X) (polynomial) in Section 3; c₁ in (1.5) and in Lemma 4; η in 3.1, in Corollary 5 and for heights.

**F7. Optional: 5.3 can be made shorter.** If one uses the weights ψ_i(p_γ) as in 5.2 instead of ψ_i(Z_γ), then ψ_i(p_γ)=Θ_i(p_g) exactly, and the comparison |ψ_i(Z_γ)−Θ_i(Z_g)| ≤ Cs² with its two cases is not needed; see 4.2 below. In Lemma 8 one replaces Θ_i(Z_g) by Θ_i(p_g); the proof is the same. The present text is correct.

## 3. Nine groups of questions, (a) to (i)

**(a) Quoted facts, Lemmas 3 and 4.** All quotations agree with ALLDIM, including the hypotheses.
- (1.1): (2.1) there, the line after it, and Lemma 1(i). (1.2): Lemma 1(ii), first bound. (1.3): in the proof of Lemma 1(iii). (1.4): Lemma 3, the same hypotheses.
- (1.5): Theorem A(a) says that the supremum κ(Γ) of the admissible exponents is ≥ c(d,α₀). With an exponent every smaller one is admissible, so κ_F=c/2 is allowed. The classes of φ and g are the same in both texts (φ real and C², g complex and C¹, |∇φ| ≥ 1/c₁ on supp g).
- (1.6), (1.7): re-derived. |x−q_{v_i}|=λ_{v_i}/|v_ix−p_{v_i}| ≥ C^{-1}r/(5r+Cr) gives c₂, for x∈R^d and for x∈H^{d+1}.
- *Lemma 3:* re-derived. The step from g to ϵ^{a_n} is a_{n−1}/4=a_n; w=Cϵ^{3/4}h ≤ r=ϵ^{1/2}h for small ϵ; w/r=Cϵ^{1/4} gives ϵ^{α₁/4}, and a_n ≤ α₁/4. α(Γ) enters only by (1.4).
- *Lemma 4:* re-derived. For a bad i the gradient is ≤ 2ρR on all of B(x_i,4r), and Lemma 3, applied to ∂\_νP with |∂\_νP|\_∞ ≥ R, bounds the mass of these points. For the other i |∇P| changes by ≤ ½ρR ≤ ½G₀ on B(x_i,C₃r), so |∇φ| lies between constants; |D²φ| ≤ C(τ²R/ξ+1) and τ²R/ξ ≤ τ/ρ=c₁. The function g vanishes for |x−q|<c₂ and φ is cut off only for |x−q|<¾c₂, so (1.5) applies; ξ ≥ c₁R^{1/2}. The number of i times r^δ is ≤ Ch^δ. A second derivation is in 4.3.

**(b) Proposition 2.** Correct.
- If α′>α(Γ), then α′ is not admissible; so there is one R₁ for which no constant works, and the constants C=n give S_n, ρ_n. nρ_n^{α′}<1 gives ρ_n→0.
- (4.1): for the hyperplane x−x_1 is orthogonal to e and e_{d+1}. For the sphere (s−A_0)²+q²=1 and A_0²=1+R² give s²+q²+R²=2A_0s, and the rest is one line. (Exact test, Section 6.)
- C₀=R₀+4 is independent of n, because the circle has radius 1 and its centre has distance A_0−R=1/(A_0+R)<1 from x_1, for every radius of S_n.
- ν(B(w,ρ′)) ≤ (π/10)ρ′ ≤ ρ′^γ for all γ∈(0,1] and ρ′ ≤ 1. Phase error: |y−x(y)|<ρ, distance to w at least ½, so ≤ T·2ρ=½, and cos ½>0.87. a is a Borel function, since x(y) is continuous for ρ<R₁. T ≥ 1 for ρ ≤ ¼.
- "If and only if" is right, for fixed κ and γ, with constants C that may depend on the group; "bounded below" means by a positive number (F6). One direction is Theorem 1 with α₀=inf α, the other is Proposition 2.
- δ ≤ d−1: Theorem B gives groups with δ_Γ=δ and decay exponent ≤ η for each η>0. If η<c(d,α₀), Theorem A(a) excludes α(Γ) ≥ α₀. So the use of A(a) and B is correct, also for δ=d−1.

**(c) 5.1 and Lemma 8.** Correct.
- Θ_i vanishes for |x−q_{v_i}|<c₂; outside of ½c₂ the derivatives of v_i are ≤ Ct and those of ψ_i of order n are ≤ Ct^{-n}, so the derivatives of Θ_i are bounded, uniformly in i and t. The support is compact in B(0,L) ⊂ [−L,L]^d, so the 2L-periodic continuation is smooth, and (5.2) holds with coefficients that can be summed.
- If dist(𝖪_a,𝖪_b)<c₂/2, then |Z_g−q_{v_i}|<¾c₂ and the terms vanish. So points Z_g near the pole cause no problem. For the other pairs |y−w_i| ≥ c₂/4 for all y∈E_g.
- Classes: |y_g−y_{g′}| ≤ 2s gives |p_g−p_{g′}| ≤ Cs, and (1.2) bounds the number. The sets E_g of one class are disjoint and have mass ≥ cs^δ, so |a| ≤ 1 for small c₇. |z(y)−y| ≤ Cs ≤ CT^{-κ₁}.
- Points w_i can coincide, if an element occurs for several i or if o has a stabiliser. The multiplicity in ν and the mean value in β give exactly the sum over these i.
- Dimension condition: for ρ ≥ T^{-κ₁} one has t ≤ Kρ, so |q_{v_i}−w′| ≤ Cρ (the projection to R^d does not increase distances) and ν(B(w,ρ)) ≤ Ct^δ(ρ/t)^δ=Cρ^δ ≤ Cρ^{α₀}, as ρ ≤ 1 and δ ≥ α(Γ) ≥ α₀. It is not needed for smaller ρ.
- Σ_m(1+|m|)^{-d−1}<∞. ε does not depend on m, a, b or the class.

**(d) 5.2.** Correct.
- (5.3) follows as the text says. (Exact test.)
- For each γ in the sum and each i there is exactly one g=v_i^{-1}γ, and (i,g) gives back γ. Here i is an index, not an element of Γ, so repeated v_i do no harm. ψ_i(p_γ)=ψ_i(v_ip_g)=Θ_i(p_g) is exact, and Σ_iψ_i(p_γ)=1, since dist(p_γ,Λ) ≤ Cst<t.
- g∈𝒬: λ_g=λ_γ|p_g−q_{v_i}|²/λ_{v_i} with c₂ ≤ |p_g−q_{v_i}| ≤ C. For v_ig=1 one has p_g=q_{v_i} and Θ_i=0. γ=v_i is impossible, since λ_γ ≤ Cst<λ_{v_i} for large T.
- X ≫ T^κ only makes t smaller; s=T^{-κ₁} stays, and Lemma 8 has no lower bound for t.
- The number of all pairs, also of those with χ(e^U)=0, is ≤ C(st)^{-δ}=CX^δ. T_1 lies in [3T/2,5T/2], so s,t ≤ KT_1^{-κ₁} with a larger K.

**(e) 5.3.** Correct.
- (5.4): (2.2) of ALLDIM for its base point, and then for every o, since d(γo,γo′)=d(o,o′). (5.5) and the formula for cosh: exact tests.
- |ψ_i(Z_γ)−Θ_i(Z_g)| ≤ Cs²: away from the pole |Z_γ−v_i(Z_g)| ≤ λ_{v_i}η_g²/|Z_g−q_{v_i}|³ ≤ Cts² and |∇ψ_i| ≤ C/t. Near the pole both numbers are 0; for ψ_i(Z_γ) this uses η_γ ≤ Cst, that is cosh d_γ/X∈supp χ, and this is assumed there.
- The phase is changed by O(Tη_g²)=O(Ts²)=O(T^{-2κ₂}), as 2κ₁−1=2κ₂. Lemma 8 is used with κ₂, because t is only ≤ T^{-κ₂}; s=T^{-κ₁} is smaller.
- All sums and all counts are over group elements. (1.1)–(1.3) hold for every γ≠1, so elements of finite order and base points with a non-trivial stabiliser need nothing new.

**(f) 5.4.** Correct. The frequencies are 1 ≤ |θ| ≤ 1/ρ ≤ T, and X ≥ T^κ ≥ |θ|^κ, so the smooth case applies with the same κ and the fixed function χ_1; its constant does not depend on ρ or θ. The number of γ is ≤ CX^δ(ρ+ρ^ε), as ε<1. With ρ=T^{-1/2} the part |θ|>T/4 is ≤ C_n∫\_{T/4}^∞θ^{-1}(T^{-1/2}θ)^{-n}dθ=C_nT^{-n/2}; n=2 is enough. The factor v^{s′} only shifts the frequency by is′.

**(g) 5.5 and Corollary 5.** Correct, see F4 and F5.
- The fixed point set of each g≠1 in SO⁺(1,p+1) is closed and nowhere dense in S^p, and G is countable. So by Baire's theorem the non-empty open domain of discontinuity contains points with trivial stabiliser.
- A subgroup of finite index is convex cocompact with the same limit set and exponent. μ is conformal for the subgroup, too, and unique. So α is the same for all G^{(D)}, and ε does not depend on D.
- δ_\* ≥ δ₁ is used only in X^{-δ_\*}X^{δ₁} ≤ 1.
- It is the sum of OBS, 4.1 and 4.5: S_k(δ_Γ+iT) with A₁=K₀, A₂=e^{C₁}K₀, δ_\*=δ_Γ, and the distance in the subspace H^{p+1} is that in H^{d+1}.

**(h) Section 6.**
- *Item 1* is correct. (3) of OBS holds for three orthogonal subspaces of dimension p+1 (OBS, 4.5). S_k(δ_Γ) ≤ C, so the main term is ≤ CT^{-3qε} and the error is ≤ CT^{-2θ₀}. If δ₁<p−1+η and δ_Γ ≥ p−1+2η, then S_k(δ_Γ) ≤ CT^{-(½+θ₀)(δ_Γ−δ₁)} ≤ CT^{-η/2}, by the number of terms.
- *Item 2:* every sentence except "one has to use …" is right, but the list is not complete (F1).
- *Item 3* is right.
- *Too strong* are only the places in F1, F2 and F3. The text nowhere claims a uniform gap. "For δ_Γ ≥ d−1+η the saving depends only on d, κ and η" is right by (0.1) of ALLDIM; nowhere is it said that something is uniform for all δ_Γ>d−1. "Uniform" in the title means: uniform for α(Γ) ≥ α₀. The first paragraph says this, so I do not ask for a change.

**(i) The proposed texts.** The three "old" texts and the anchor in SF occur exactly once in the published files (string comparison). The sheet, OBS and SF are unchanged since SF was published. New texts: item 3 correct, items 1, 2 and 4 to be changed (F3). Four other published notes (`NOTE-GAP-ABOVE-OBSTRUCTION.md`, `NOTE-GAP-DIMENSION-FOUR.md`, `NOTE-GAP-EVEN-DIMENSIONS.md`, `NOTE-GAP-ODD-DIMENSIONS.md`) say that the additional estimate is known for circles. This stays true; a pointer to the new note could be added.

## 4. Second derivations

**4.1 Proposition 2, directly and without sequences.** Let R₁>0, let S be a round (d−1)-sphere of radius ≥ R₁ or a hyperplane, 0<ρ ≤ min(¼,R₁/2), S^{(ρ)}∩Λ≠∅, and let x_1∈S∩B(0,R₀+1).

*Why (4.1) holds.* Let M be a Möbius map of R^{d+1}∪{∞} that fixes S pointwise, and x∈S. M′(x) is a multiple of an orthogonal matrix and is the identity on the tangent space of S at x, which has dimension d−1 ≥ 1. So |M′(x)|=1, and |Mx−Mw|²=|M′(x)||M′(w)||x−w|² becomes

 |x−Mw|²=|M′(w)||x−w|² for all x∈S.

So on each orbit of the rotations that fix S pointwise, log|x−w| is a function of w plus a function of x. Let S be a sphere with centre x_c and radius R. In the plane through x_c and x_1 orthogonal to R^d, with the coordinates s, q of the text, the orbits around x_1 are the circles (s−A)²+q²=A²−R², A>R. The one of radius 1 is the circle 𝖢 of the text. For a hyperplane the orbits are the circles around x_1.

*Conclusion.* Take a, β, ν as in the text and T=1/(4ρ). The estimate of Theorem 1 with C₀=R₀+4 gives ½ν(𝖶)μ(S^{(ρ)}) ≤ CT^{-ε}=C(4ρ)^ε, and C does not depend on S or ρ. So μ(S^{(ρ)}) ≤ C′ρ^ε, for ρ ≤ min(¼,R₁/2) and then, with a larger C′, for all ρ∈(0,1). As R₁ was arbitrary, ε itself is an admissible exponent in the definition of α(Γ). Hence ε ≤ α(Γ). ∎

**4.2 Corollary 4 from Theorem 1, with exchanged roles and an exact decomposition.** I consider 5.3 one of the two critical steps of my part: here κ>½ is needed, and three small errors have to be controlled. Let κ₁, κ₂ be as in 5.3, but now t=T^{-κ₁} for the elements v_i and s=X^{-1}T^{κ₁} ≤ T^{-κ₂} for g. Let T be large, and x_i, ψ_i, v_i, Θ_i as in 5.1 for this t. Let F(γ)=χ(cosh d_γ/X)(cosh d_γ)^{iT}.

*Step 1.* If F(γ)≠0, then γ≠1, λ_γ is comparable with 1/X=st, and dist(p_γ,Λ) ≤ Cst<t. So Σ_iψ_i(p_γ)=1. For g=v_i^{-1}γ≠1 we have ψ_i(p_γ)=Θ_i(p_g), and if this is not 0, then g∈𝒬 by (5.3), 𝒬 as in Lemma 8. Hence, without any error,

 Σ_γF(γ)=Σ_iΣ_{g∈𝒬}Θ_i(p_g)F(v_ig).

*Step 2.* Let v_i^{-1}o=(ζ_i,τ_i) and go=(Z_g,η_g). Then |ζ_i−q_{v_i}|,τ_i ≤ Ct and |Z_g−p_g|,η_g ≤ Cs. If Θ_i(p_g)≠0, then |go−ζ_i| ≥ c₂/2, the distance in R^{d+1}, and

 log cosh d(o,v_igo)=log((|Z_g−ζ_i|²+η_g²+τ_i²)/(2τ_iη_g))=−log(2τ_iη_g)+2log|go−ζ_i|+O(t²).

Now the height τ_i of v_i^{-1}o is neglected, not that of go. With χ(e^u)=∫χ̂(θ)e^{iθu}dθ as in 5.2 the errors are ≤ CX^δ(Tt²+T^{-2})=CX^δ(T^{-2κ₂}+T^{-2}), and for |θ| ≤ T/4, T_1=2(T+θ), we have to bound B=Σ_iΣ_{g∈𝒬}Θ_i(p_g)a_gb_ie^{iT_1log|go−ζ_i|}, |a_g|,|b_i| ≤ 1, where a_g depends only on the point go.

*Step 3.* Insert (5.2) at p_g, fix m, and restrict to p_g∈𝖪_a, q_{v_i}∈𝖪_b with dist(𝖪_a,𝖪_b) ≥ c₂/2, as in Lemma 8. Let y_i∈Λ, |y_i−q_{v_i}| ≤ Ct. By (1.7) the indices i form ≤ C classes with |y_i−y_{i′}|>2t in each class. In Theorem 1 let
- z(y)=ζ_i and a(y)=c·t^δμ(E_i)^{-1}(1+|m|)^{d+1}θ_{i,m}b_i on E_i=Λ∩B(y_i,t), for the i of one class with q_{v_i}∈𝖪_b, and z(y)=y, a(y)=0 for the other y; then |a| ≤ 1 for small c, and |z(y)−y| ≤ Ct ≤ CT^{-κ₂};
- ν have the mass c·s^δ·#{g∈𝒬: go=w, p_g∈𝖪_a} at each point w, and β(w) be the mean value of a_ge^{πi⟨m,p_g⟩/L} over these g. If |go−w| ≤ ρ and T^{-κ₂} ≤ ρ ≤ 1, then |p_g−w′| ≤ ρ+Cs ≤ Cρ for the projection w′ of w; so ν(B(w,ρ)) ≤ Cs^δ(ρ/s)^δ=Cρ^δ ≤ Cρ^{α₀} by (1.2).

If a(y)≠0, then |go−y| ≥ c₂/4. So Theorem 1 with κ₂ and γ=α₀ gives the bound C(1+|m|)^{-d−1}(st)^{-δ}T^{-ε} for the part of B that belongs to m, a, b and the class. The sum is ≤ CX^δT^{-ε}. Altogether the sum in Corollary 4 is ≤ CX^δ(T^{-ε}+T^{-2κ₂}+T^{-2}) with ε=ε(d,α₀,κ₂,α₀), as in the text. ∎

**4.3 Lemma 4, with smaller balls and a linear phase.** This is the other critical step: here, and in Lemma 3, α(Γ) enters, and here the proof differs from SF. Let R be large, ρ=R^{-1/8}, τ=R^{-5/8}, r=τh, and x_i, ψ_i, v_i as in (1.6), (1.7) with E=Λ∩B(x₀,2h). Let G_i=∇P((x_i−x₀)/h).

*Indices with |G_i|<ρR.* On B(x_i,4r) we have |∇P((x−x₀)/h)| ≤ ρR+CRτ ≤ 2ρR, as τ/ρ=R^{-1/2}. By Lemma 3, as in the text, these i contribute ≤ Ch^δρ^{a_{J−1}}=Ch^δR^{-a_{J−1}/8}.

*The other indices.* On B(x_i,4r) the polynomial P((x−x₀)/h) differs from its value at x_i plus ⟨G_i,x−x_i⟩/h by ≤ CRτ²=CR^{-1/4}, and χ differs from χ(x_i) by ≤ 8τ. These errors add up to ≤ Ch^δR^{-1/4}. There remains, up to factors of modulus ≤ 1,

 ∫ψ_i(x)e^{i⟨G_i,x⟩/h}dμ=∫ψ_i(v_ix)|v_i′(x)|^δe^{i⟨G_i,v_ix⟩/h}dμ(x), ⟨G_i,v_ix⟩/h=const+ξ_i⟨e_i,J(x−q_{v_i})⟩,

with ξ_i=λ_{v_i}|G_i|/h ≥ cτρR=cR^{1/4} and the unit vector e_i=O_{v_i}^TG_i/|G_i|. The phase φ_i(x)=⟨e_i,J(x−q_{v_i})⟩ has |∇φ_i(x)|=|x−q_{v_i}|^{-2}, and for |x−q_{v_i}| ≥ c₂/2 and x in a bounded set all its derivatives are bounded. So (1.5) gives ≤ Cr^δξ_i^{-κ_F} ≤ Cr^δR^{-κ_F/4} for each i. There are ≤ Cτ^{-δ} indices; so their sum is ≤ Ch^δR^{-κ_F/4}.

So Lemma 4 holds with min(1/4,κ_F/4,a_{J−1}/8), which depends only on d, α₀ and J. Only the Fourier decay for the phases ⟨e,J(x−q)⟩ is used. ∎

## 5. Section 3 as second reader

I followed every line and found no error. The points where a mistake would be fatal:

- *3.1.* k is chosen before n₀, ε_F and ε, and does not depend on them. k ≥ (Q₀+3)/(κ′γ) ≥ 12/κ. m_lo(J+1)=2+1/(4k), so the Taylor error in Lemma 7 is O(T^{-1}).
- *Lemma 5.* {i_w=i} is a union of cubes of 𝒫_i, because the A_j with j ≥ i are constant on them. The chain through one y_\* serves all w∈𝖶\*. As μ(Λ)=1, the loss is T^{-2ε}/16.
- *Lemma 6.* The y_i are independent, so 𝖤[…] is the product of the Φ_i up to modulus. The smooth functions χ_i can replace the cube because |F|² ≥ 0; the loss is μ(Q_i)^{-1}h_i^δ ≤ T^{4ε}.
- *Lemma 7.* |z(y)−y| costs N_i𝐡_i^{-1}T^{-κ} ≤ CT^{κ/8−κ/2}. So the hypothesis with T^{-κ} instead of T^{-1} is enough, because m_i ≤ κ/2.
- *3.5, 3.6.* The cost T^{-Q₀} is paid once. All further costs are powers T^{-O(ε)}, with constants that depend only on k and n₁, and ε is chosen after them.
- *3.7.* |u_l−ū_{l′}^0| ≥ |u_l−u_{l′}^0| needs only Im u ≥ 0, so points w on the boundary R^d are allowed. The separation θ² is right for q ≥ 0. H=max(0,·) is harmless, and the square root costs half of the exponent (T^{-1/10} → T^{-1/20}). There are ≤ k^d balls of radius ≥ T^{-κ}. The final inequality contradicts kκ′γ ≥ Q₀+3.

## 6. Tests

They are not part of a proof. The programs are in `checks/short-sums-every-dimension-2`.

- *Exact arithmetic:* (4.1) for spheres and hyperplanes, d=2,…,5 (9600 cases). (1.1), (5.3), (5.4), (5.5) for reflection groups with torsion and orientation reversing elements, d=2,3 (298 pairs v,g). The jets Σ_{|β|=j}c_β(w)ω^β=−(1/j)Re u_ω(w)^j, d=2,3,4, j ≤ 7. The inequalities between the constants of 3.1 for 48 triples (d,κ,γ). (3) of OBS for three 2-spheres (d=8): exact for q=1, and within the stated bound for q ≤ 3.
- *Decomposition, floating point* (d=2, reflection group of 5 discs, X ≤ 3000, three choices of s and t for each X): in Corollary 3 the sum over γ and the sum over the pairs agree up to 10^{-12}X^δ; in Corollary 4 the difference is ≤ 0.02·s²X^δ; with the weights Θ_i(p_g) of 4.2 it is ≤ 10^{-12}X^δ.
- *Examples* (d=2). Limit set on a line (α(Γ)=0): the integral of Section 4 is constant in T, as it must be, while the sums of Corollaries 3 and 4 become small (root mean square of the relative size, for frequencies between T and 1.1T and κ=1: about 0.18, 0.11, 0.05 for T=10³,10⁴,10⁵). This agrees with the remark at the end of Section 4 and with SF. Line and one more disc: ∫e^{iRx₂}dμ decays slowly (0.62, 0.52, 0.33, 0.22 for R=10,…,10⁴); generic group: 0.29, 0.23, 0.08, 0.04. This is what Lemma 4 leads one to expect.
- *Recovery of points* (3.7) from the power sums for d directions, with 60 digits, (d,k)=(2,3), (3,3), (2,5): as stated.

I found no example against any statement.

## 7. Not covered

I did not check again ALLDIM (Theorems A, B, Lemmas 1, 3, S), which has its own audits, nor SF and OBS beyond the places that are used. I did not look for earlier results in the literature.
