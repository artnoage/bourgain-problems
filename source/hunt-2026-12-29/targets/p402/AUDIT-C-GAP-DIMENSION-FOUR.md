*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-DIMENSION-FOUR.md` (Section 5). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. The findings F1 to F4 are corrected in the published version (for F1 the first of the two proposed corrections), and what the remarks R2 and R4 say is added there; R1 and R3 ask for no change. sha256 of the original report: 7a6ec537409dfe641abf9dd3108150748e30262eddc85ba9f3016d69d2739ae2.*

# Audit C of `NOTE-GAP-DIMENSION-FOUR.md`: Section 5 ("Windows that are not good")

Object: the first version of `NOTE-GAP-DIMENSION-FOUR.md` (sha256 35fae4a0…, checked; `check_d4.py` 89dc3518…, checked and run: all its tests pass).
Read completely: Sections 1, 3, 4, 5 with all proofs, Section 6 (for the interface), and the quoted parts of [D3] and [O]. Section 2 was used only through Theorem 2.1 inside Proposition 3.3, which I took as given. I did not look for or read any other report on this text.

## 1. Verdict

| Statement | Verdict |
|---|---|
| 5.1 (failing paths, (5.1), (5.2), long chords, "orthogonal up to ϱ^{1/3}") | VALID |
| Lemma 5.1 (a), (b) | VALID |
| Lemma 5.2 | VALID |
| Lemma 5.3 | VALID |
| Lemma 5.4 (Steps 1–5) | VALID (F4 and R4 concern the wording only) |
| Lemma 5.4′ | VALID |
| Proposition 5.5 (a), (b), (c) | VALID |
| Lemma 5.6 | VALID |
| 5.6 (planes Π_i), Lemma 5.7 | VALID WITH MINOR FIXES (F1, F3) |
| Proposition 5.8 | VALID |
| Lemma 5.9 | VALID WITH MINOR FIXES (F2: a wrong reference) |
| Lemma 5.10 | VALID |
| Lemma 5.11 and the remark after it | VALID |
| **Section 5 as a whole** | **VALID WITH MINOR FIXES** |

I found no gap and no wrong statement. All findings are cosmetic; none changes a statement that is used later. Every step was derived three times (three separate passes, the last one after the report was written), and for the two critical steps (Lemma 5.4, Lemma 5.6) Section 4 below gives second proofs by a different route.

## 2. Findings

**F1. Lemma 5.7(a) and Lemma 1.1(d): the constant ½.** Π_i is defined only up to Cw², and dir(ẽΣ′,y_i) is the value of Π_{i+1} only up to w^{10/3}. So from "Π_i ⊥ Π_{i+1} up to ½" one gets orthogonality of dir(Σ,y_i) and dir(ẽΣ′,y_i) up to ½+Cw², but Lemma 1.1(d) is stated for ½ exactly. *Seriousness:* none (the proof of 1.1(d) works for every constant <1, and Proposition 5.8 uses 5.7(a) only for planes that are orthogonal up to Cw²). *Corrected text:* in Lemma 1.1(d) "up to ½" → "up to 3/5" (the constant c in "s₂ ≥ c" changes); or in 5.7(a) "up to ½" → "up to ⅓".

**F2. Lemma 5.9, "(By (3.1) w^{η/100}<w^{ω₁}.)"** This does not follow from (3.1) but from ω₁=10^{-6}β=10^{-6}η/3<η/100. *Seriousness:* none. *Corrected text:* "(w^{η/100}<w^{ω₁}, since ω₁<η/100.)"

**F3. The C/T-neighbourhoods (sentence after Lemma 3.1, used in 5.6 and in Lemma 5.6).** The text says that all sets to which Lemma 3.1 is applied are neighbourhoods of subspaces. This is not literally true for sets of *w-free pairs* (Lemma 1.4(b), (1.9)): a C/T-perturbation of a w-free pair need not be w-free by definition. *Seriousness:* none. In Lemma 5.6 all pairs within w² of (y_i,x_i) are w-free by (4.4), so there the remark "do not matter" is right. *Corrected text for 5.6:* "If a path has a w-free pair (y_i,x_i) with both points in Σ^{[w^{7/2}]}∩Σ′^{[w^{7/2}]} ⊂ L^{[3w^{3/2}]}, d(Σ,Σ′) ≥ w², then μ(L^{[w/2]})<w^{ω₁} by (1.7). By Lemma 3.1 the paths with y_i,x_i ∈ L^{[3w^{3/2}]} have measure ≤ Cμ(L^{[w/2]})² ≤ Cw^{2ω₁}; there are ≤ 4𝗁^{-4000} pairs (Σ,Σ′)."

**F4. Lemma 5.4, "depends only on y\* (and on Γ,T,c,v)".** 𝓟°(y\*) also depends on the scale K_\* (through w and 𝗁). *Seriousness:* none. *Corrected text:* "(and on Γ,T,K_\*,c,v)".

**Remarks, no correction needed.** (R1) As 𝒬 is *defined* by prescribed values of functions with compatible ranges, every failing path belongs to 𝒬 (Proposition 3.3). So the repeated clause "and that this is contained in the definition of 𝒬" is redundant, and "w-pure on 𝒬" suffices in 5.8 and 5.11. (R2) The last claim of Proposition 5.8 allows i⁻ or i⁺ outside 𝖨; it needs only that i⁻+1 (or i⁺−1) is pure, because each half of Lemma 5.7(b) is a separate application of Lemma 4.3. This is how 6.1(A) (i⁻=α) and Case 3.2.2 (i⁺=ω_c) use it. (R3) The remark after 5.11 ("there is no such statement …") is a statement about the method; it is not used. (R4) In Step 4 of 5.4 one could add: "For all configurations |x_c(ℛ)−q_𝐥| ≥ c₂/4, by (3.3) and |y_c−q_𝐥| ≤ Cϱ^{1/4}. So ℛ ∈ 𝖱∖𝖱₁(q_𝐥) means that the second condition in the definition of 𝖱₁ fails, that is, (y;l,𝐥𝐤,R;R̄) ∈ 𝓧." This is what "By Step 2" uses.

## 3. Line-by-line verification

Exponents: w=ϱ^b with b₁ ≤ b<5b₁/4, b₁=10^{-5}; 𝗁=ϱ^{10ω}; w^{ω₁} ≤ 𝗁^{10⁴}. I checked 78 inequalities between powers of ϱ used in Section 5 (and in the facts of Sections 1, 3, 4 behind it) in exact rational arithmetic, for five values of η ∈ (0,1] and three values of b: all hold. The constants C are absorbed by C ≤ 𝗁^{-1}.

**5.1.** (5.1) is Lemma 3.1(b) at the times u and v. With |J(s)−J(s′)|=|s−s′|/(|s||s′|) and (3.3): |a| ≍ |y_u−ȳ_u|. For given (y,l) the chords that are not long have m^--measure ≤ Cμ(B(y_u,𝗁^{2/η})) ≤ C𝗁² ≤ ½𝗁. (5.2) is (3.8). The line with value Rb at y_v has the value O_𝐦Rb+O(r^{v−u}) at x_u by (4.3), so the cosine of the two lines is ≤ Cϱ^{1/2}𝗁^{-4/η}+Cr^{v−u} ≤ ϱ^{1/3}. Correct.

**Lemma 5.1(a).** L=span(𝐯(p),D_pz₀+𝐨,D_ph) has dimension 3 because of the coordinates at 𝐨 and at 𝐯(p); |z|²𝐯(y_u)=|z|²𝐯(p)+D_pz+𝐨 gives y_u ∈ L^{[Cw^{6/5}]}. The pair (y_u,p_𝐦) is w-free by (4.4) since |x_u−p_𝐦| ≤ Cr^{v−u} ≤ w²; so (1.7) gives μ(L^{[w/2]})<w^{ω₁} as soon as one such y_u exists. The replacement of p_𝐦 by p_𝐥 in Step 4 of 5.4 costs Cϱ^{1/4} ≪ w^{6/5}. Correct, for every 𝐦 ∈ 𝖥.

**Lemma 5.1(b).** *Exceptional sets:* total measure ≤ w^{β/21}, so by Chebyshev, since β/21>2β/50, the set of bad 𝐦 has measure ≤ w^{β/50} and for the others the exceptional failing paths have (m^-⊗m^+)-measure ≤ w^{β/50} ≪ 𝗁²; so a non-exceptional failing path exists. *L^- depends only on 𝐦:* X_u^\* is a function of 𝐦 because v−u ≥ K_\*; for every failing path with this 𝐦 there is L ∈ H_w with Y_u^\*,X_u^\* ∈ L^{[w]}; the one point x_u ∉ 𝖤_{w,w} of the chosen path lies in L^{[2w]}∩L^{-[2w]}, so d(L,L^-) ≤ w^{2/5} for *all* these paths. Hence y_u,p_𝐦 ∈ L^{-[Cw^{2/5}]} for all (y,l) ∈ 𝖣(𝐦). *Chords:* D_pa=|z|²(𝐯(y_u)−𝐯(p))−|z̄|²(𝐯(ȳ_u)−𝐯(p)), (1.3), and |a| ≥ w^{1/100}: the error is Cw^{2/5−1/100} ≤ w^{1/4}. The statement at v is the mirror image (Y_v^\* is a function of 𝐦). Correct.

**Lemma 5.2.** Follows; the cosine is ≤ 2w^{1/4}+Cw^{2/5}+ϱ^{1/3} ≤ w^{1/5}. Correct.

**Lemma 5.3.** Independent chords exist since 𝗁>Cw^{ω₁}+C𝗁². The cost of orthonormalising a₁,a₂ and b₁,b₂ is ≤ Cw^{-2(6/5+1/100)}, so ‖P_VP_{O_𝐦W}‖ ≤ Cϱ^{1/2}w^{-4} ≤ ϱ^{1/3}. Dimension count: O_𝐦W ⊂ V^⊥ up to ϱ^{1/3} and both have dimension 2 (dim V+dim W=4=d), so d(V^⊥,O_𝐦W) ≤ Cϱ^{1/3}; this is the place where d=4 is used. Every chord a(y,y₃) is then in V up to Cϱ^{1/3}, and S^-=𝕊(p_𝐦,y_{3,u};V) contains 𝐯(p_𝐦) exactly and has dir(S^-,p_𝐦)=V exactly. Correct.

**Lemma 5.4.**
- *Step 1.* Four transports by (4.3): y_v→x_c (O_𝐤), x_c→y_c (reflection; |y_c−q_𝐥| ≤ Cr^{c−u}), y_c→x_u (O_𝐥), y_v→x_u (O_𝐦). Errors: Cr^{v−c}+Cr^{c−u} ≤ Cϱ^{1/4}, divided by the length ≥ c𝗁^{2/η} of the chord. So (5.4) has the error Cϱ^{1/4}𝗁^{-2/η} ≤ ϱ^{1/5}. Correct; confirmed numerically.
- *Step 2.* The family (ℓ_ν) is a function of 𝐥 alone. It is a *left* datum: l̂=(y;l,𝐥), and ν is the index; #ν ≤ C𝗁^{-40}, because the sets {ℛ′: d(n(q_𝐥,ℛ′),ℓ_ν) ≤ w⁶/6} are disjoint. The *right* data are ((𝐤,R),R̄), R̄ being the parameter in 𝖭₂. (4.5): d(R_{x_c−y_c}ℓ_ν,t(ℛ)) ≤ w⁶/3+Cϱ^{1/4}. (R) at the time c+1: Rb ≈ dir(L^+,q_𝐦) ≈ 𝗍_v (Lemma 5.1(b)) ≈ 𝗍_{c+1} (Lemma 4.1 on the pure times c+1,…,v), and t(ℛ) is the value at x_c of the line with value Rb at y_v. The pair (y_c,x_c) is w-free. The measure is ≤ w^{ω₁/7}+w^{β/60}. Correct.
- *Step 3.* If d(P,P′) ≥ ϵ^{2/3}, the unit vectors within ϵ of both planes have component ≤ 2ϵ^{1/3} along the top singular vector, so the common lines lie within Cϵ^{1/3} ≤ Cw^{20}<ς_j of one line; if ℛ₀ ∈ 𝖱_j is one of the common ℛ, all others are in its ς_j-neighbourhood, which has measure <𝗁^{40} (here κ_j′ ≥ κ_j″ is needed, and true). H=⌈𝗁^{-16}⌉ planes would give 𝗁^{-1}−4𝗁⁸ ≤ C, which is false for large T. The sets 𝖱_j(y\*),𝓟°(y\*) are formed with *all* triples of words, not with failing paths; so they do not depend on the path or on 𝖣,𝖣′,𝖥. Correct.
- *Step 4.* The right measure for each exceptional set: short b, C𝗁·M(𝐦), and dependent λ,λ′, Cw^{ω₁}𝗁^{-1}M(𝐦), for *each* 𝐦; ℛ ∉ 𝖱₁(q_𝐥), Cw^{ω₁/7} *in total* (Step 2 integrated over the two remaining left variables); P(λ,λ′) ∉ 𝓟_{1,ϵ}(q_𝐥), C𝗁^{15} *in total*. In the last case one fixes (𝐥,λ,λ′) and integrates over ℛ=(𝐤,R,R̄): all ℛ that occur satisfy n(q_𝐥,ℛ) ⊂ P(λ,λ′) up to Cϱ^{1/5}w^{-2} ≤ ϱ^{1/6}, whatever the sets 𝖣(𝐥𝐤) are. Since 𝐤 is one of the integration variables, *the unknown dependence of 𝖣(𝐦) on 𝐦 does no harm.* Chebyshev with M(𝐦) ≥ 𝗁⁵: the bad 𝐦 have measure ≤ C𝗁^{10} ≤ 𝗁⁸. Then ½𝗁·𝗁^{16} ≥ 𝗁^{18}. Correct.
- *Step 5.* (a) a_{λ′} ∈ O_𝐥P(λ,λ′)^⊥ exactly, so dist(a(y′,ȳ),V) ≤ Cϱ^{1/9}. (b) A ball of radius 𝗁^{19/η} has mass ≤ C𝗁^{19}<𝗁^{18}, so Lemma 5.1(a) gives independent chords of 𝖣₁(𝐦); the loss w^{-2.01} is absorbed by 1/9−1/10=1/90. (c) With |q_𝐥−y\*| ≤ Cr^{K₈} ≤ Cw^{80}: 𝖱₁(q_𝐥) ⊂ 𝖱₂(y\*) because c₂/4−Cw^{80} ≥ c₂/5, c₂/5−Cw^{80} ≥ c₂/6, w⁶/8+Cw^{80} ≤ w⁶/6; and ϱ^{1/6}+Cw^{80} ≤ w^{60}. So P ∈ 𝓟_{2,w^{60}}(y\*), and the final distance is ≤ w^{40}+Cϱ^{1/4} ≤ w^{30}. Correct.

**Lemma 5.4′.** I wrote the mirror image out: ℒ=(𝐥,(y,l),(ȳ,l̄)), t(ℒ)=O_𝐥^{-1}R(chord of 𝖣), the value at y_{c′}; n(x\*,ℒ)=R_{y_{c′}(ℒ)−x\*}t(ℒ), x\*=p_𝐤; |P_{n(p_𝐤,ℒ)}O_𝐤b_λ| ≤ ϱ^{1/5}; Lemma 4.2 at i=c′ ≥ 1 with the condition (L) at the pure time c′−1; W=O_𝐤^{-1}P^⊥; the plane with the value W at y_v has the value O_𝐤W=P^⊥ at x_{c′}. This is the parenthesis after the lemma. I also checked the proof of 4.2(L) separately (letter e_i, spheres ẽ_i^{-1}L₀, measure 𝗆₁). The only asymmetry is that the left variables (y,ȳ) are continuous; all sets are Borel. Really symmetric. Correct.

**Proposition 5.5.** (a), (b) are read off with (4.3). (c) *Letters:*

| function | case | letters used | known object |
|---|---|---|---|
| n_i, i ≥ u+K₈ | u free | e_{u+1},…,e_i | 𝔖_ϵ(X_u^{\*\*}), ϵ=w^{60} |
| n_i, i ≥ c′+K₈ | u pure | e_{c′+1},…,e_i | 𝓟°′(X_{c′}^{\*\*}) |
| t_i, i ≤ v−K₈ | v free | e_{i+1},…,e_v | 𝔖_ϵ(Y_v^{\*\*}) |
| t_i, i ≤ c−K₈ | v pure | e_{i+1},…,e_c | 𝓟°(Y_c^{\*\*}) |

So n_i is a function of l̂ for i ∈ [u°+K₈,v] and t_i a function of R̂ for i ∈ [u,v°−K₈]; both are available exactly on 𝖨. (1.10) holds since c𝗁^{18} ≥ 𝗁^{100}; the pairs (y_u,p\*) are w-free by (4.4). Numbers of indices 2𝗁^{-100},𝗁^{-16} ≤ 𝗁^{-150}. Errors C(w^{30}+w^{80}) ≤ w^{25}. Correct.

**Lemma 5.6.** Masses C𝗁^{-150}. Hölder: 𝗁^{180}(𝗁^{150}/C)² ≥ 𝗁^{481}. Pairs with |y−y′|<w and case (i): ≤ C𝗁^{-600}(w^η+w^{ω₁}), negligible as w^{ω₁} ≤ 𝗁^{10⁴}. ϵ₁=C₀·2w^{25/2−1} ≤ w^{11}. For fixed (λ,ϱ̂) the remaining set is the full product (𝒜₂∪𝒜₃)², so |𝒜₂|²+|𝒜₃|² ≥ ½(|𝒜₂|+|𝒜₃|)² gives equal types: 𝗁^{482}; fix λ,λ′: 𝗁^{783}; divide by the 𝗁^{-300} pairs of indices: 𝗁^{1083} ≥ 𝗁^{2000}. Σ=F(y,n(λ))+R𝐯(y′) depends only on (λ,λ′), which are fixed before (λ″,ϱ̂) vary; so the sphere is the same for all these pairs, and Σ ∈ 𝒮_w. *Why N or N^⊥:* R_eN=N exactly if e ∈ N or e ⊥ N; the second case gives x ∈ 𝕊(y,y′;N^⊥). 𝒮_w is closed, so 𝓔 is measurable; paths with several admissible (ν,ν′) are covered since only one choice is needed. Correct.

**5.6, Lemma 5.7, Proposition 5.8.** 5.7(b): Lemma 4.3 with 𝓑=𝒮_w°, r^{-3}w^{7/2} ≤ w, for j=i+1 and, separately, for j=i⁺−1. 5.7(a): S₁ depends on (Σ,Σ′,e); the sum over ≤ 4𝗁^{-4000} pairs and over e of Cr^δw^{3β} is ≤ w^β. 5.8: at each free i ∈ 𝖨 (5.5) gives Π_i=N or N^⊥ up to Cw². A change of type at i⁺=i+1 contradicts 5.7(a); at i⁺ ≥ i+2 the line 𝗍_{i+1}=𝗍_{i⁺−1} (up to w^{1/3}) would be in N and in N^⊥ up to 3w^{1/4}. Correct.

**Lemma 5.9.** For fixed 𝐦 and Σ ∈ 𝓣(𝐦) either m^-(𝖣_Σ) ≤ C₁w^{ω₁} (total ≤ C𝗁^{-2500}w^{ω₁} ≤ w^{ω₁/2}) or there are independent chords, which lie in dir(Σ,p_𝐦) up to Cw³ and in N(𝐦)^⊥ up to Cϱ^{1/10}; 3−6/5−1/50>3/2. At v: chords of 𝖣₁′ lie in dir(Σ,q_𝐦) and in the value of N. C₁ depends only on the constant of 5.1(a). Correct (F2).

**Lemma 5.10.** The chord a is fixed for 𝐦 before Σ and R; g=unit vector of O_𝐦^{-1}Ra is in U up to 2w^{1/10}, so |P_Ug| ≥ ½; |⟨b,g⟩| ≤ ϱ^{1/2}w^{-1/100}; as dim U=2 all chords of 𝖣_Σ′ lie in one line of U up to Cw^{7/2} ≤ w^{6/5}, which contradicts 5.1(a) for C₁>C. No circularity in the choice of C₁. Correct.

**Lemma 5.11.** Y_v^\* is a function of 𝐦, hence of l̂=(y;e₁,…,e_v): so S^+ is known *from the left* at the time v, and Lemma 4.3 (case j ≥ i=v) concerns gaps on the *right* of v. X_u^\* is a function of (e_{u+1},…): known from the right, gaps on the left of u. ϵ^{1/2}=ϱ^{1/22}; r^{-12K₈}ϱ^{1/23}=ϱ^{1/23−12/1000} ≤ ϱ^{1/40} ≤ w. Correct.

**Constants.** No constant is used before it is chosen; no exponent depends on Γ, 𝐦 or 𝒬. The smallness needed is only "T large", uniformly in 𝒬 and in the window.

## 4. Second derivations

### 4.1 Lemma 5.4, Step 4 and Step 5, by intersecting the sets 𝖣(𝐥𝐤) for different 𝐤

The proof in the text finds P from two chords on the left. The following argument finds it from two words 𝐤,𝐤′ on the right. It uses Steps 1–3 only and gives the lemma with m^-(𝖣₁(𝐦)) ≥ 𝗁^{10}.

Let 𝐊_𝐥={𝐤: 𝐥𝐤 ∈ 𝖥}, m_K=r^{(v−c)δ}#, m_L=r^{(c−u)δ}#. The vector a_λ is defined with p_𝐥, so it does not depend on 𝐤. Step 1 says: (∗) if (y,l),(ȳ,l̄) ∈ 𝖣(𝐥𝐤) and (R,R̄) is a long pair of 𝖣′(𝐥𝐤), then |P_nO_𝐥^{-1}a_λ| ≤ ϱ^{1/5} for n=n(q_𝐥,(𝐤,R,R̄)).

(α) *Spreading.* By Step 2 and m^-(𝖣(𝐦)) ≥ 𝗁 the triples (𝐤,R,R̄) ∉ 𝖱₁(q_𝐥), (R,R̄) a long pair of 𝖣′(𝐥𝐤), 𝐥𝐤 ∈ 𝖥, have total measure ≤ 2𝗁^{-1}w^{ω₁/7}. So for 𝐦=𝐥𝐤 ∈ 𝖥 outside a set of measure ≤ w^{ω₁/9} (which contains all 𝐤 for some exceptional 𝐥): for this 𝐥 these triples have measure ≤ w^{ω₁/50} ≤ 𝗁^{200}, and there is a long pair with (𝐤,R,R̄) ∈ 𝖱₁(q_𝐥). Fix it, and call the line n_𝐤. By the definition of 𝖱₁, and since long pairs of 𝖣′(𝐥𝐤′) have measure ≥ ½𝗁², the set of the 𝐤′ ∈ 𝐊_𝐥 for which *all* long pairs give lines within w⁶/6 of n_𝐤 has m_K-measure ≤ 2𝗁^{38}.

(β) *Triple intersections.* Call 𝐥𝐤 ∈ 𝖥 poor, if the pairs (𝐤′,𝐤″) ∈ 𝐊_𝐥² with m^-(𝖣(𝐥𝐤)∩𝖣(𝐥𝐤′)∩𝖣(𝐥𝐤″)) ≥ 𝗁^{10} have measure ≤ 𝗁^{10}. The set 𝖥′ of the poor words has measure ≤ 𝗁². Otherwise let G(𝐥;y,l)=m_K{𝐤: 𝐥𝐤 ∈ 𝖥′,(y,l) ∈ 𝖣(𝐥𝐤)}; then ∫∫G dm^-dm_L ≥ 𝗁³, so ∫∫G³ ≥ c𝗁⁹ by Hölder's inequality; but by the definition of 𝖥′ ∫∫G³ ≤ C𝗁^{10}.

(γ) *Choice.* Let 𝐦=𝐥𝐤 be neither poor nor exceptional in (α); these 𝐦 form 𝖥₁, m⁰(𝖥₁) ≥ 𝗁/2. By (α),(β) there are 𝐤′ ∈ 𝐊_𝐥 and a long pair of 𝖣′(𝐥𝐤′) with a line n′, d(n_𝐤,n′)>w⁶/6, such that 𝐊″={𝐤″: m^-(𝖣(𝐥𝐤)∩𝖣(𝐥𝐤′)∩𝖣(𝐥𝐤″)) ≥ 𝗁^{10}} has measure ≥ 𝗁^{11}. Put

 𝖣₁(𝐦)=𝖣(𝐥𝐤)∩𝖣(𝐥𝐤′), P=span(n_𝐤,n′), V(𝐦)=O_𝐥P^⊥.

(a) By (∗) for 𝐤 and for 𝐤′ all chords a_λ of 𝖣₁(𝐦) satisfy |P_PO_𝐥^{-1}a_λ| ≤ Cϱ^{1/5}w^{-6} ≤ ϱ^{1/6}. So 𝖣₁(𝐦) lies in a 2-sphere through p_𝐦 with the direction V, up to Cϱ^{1/6}. (b) As in the text, from independent chords of 𝖣₁(𝐦) and (5.2). (c) Let 𝐤″ ∈ 𝐊″ and let n″ be the line of any long pair of 𝖣′(𝐥𝐤″). The triple intersection has measure ≥ 𝗁^{10}>Cw^{ω₁}, so it has independent chords; they span V up to Cϱ^{1/6}w^{-2}, and by (∗) for 𝐤″ they are orthogonal to O_𝐥n″. So n″ ⊂ P up to ϵ=ϱ^{1/7}. Hence m{ℛ ∈ 𝖱₁(q_𝐥): n(q_𝐥,ℛ) ⊂ P up to ϵ} ≥ ½𝗁^{13}−𝗁^{200} ≥ 𝗁^{15}, that is P ∈ 𝓟_{1,ϵ}(q_𝐥), and the end of Step 5 applies without change. ∎

This shows in another way why the unknown dependence of 𝖣(𝐦) on 𝐦 is harmless: only the sizes of intersections matter.

### 4.2 The number of planes in Step 3 without inclusion–exclusion

Let P satisfy m{ℛ ∈ 𝖱_j(y\*): n(y\*,ℛ) ⊂ P up to ϵ} ≥ 𝗁^{15}. The pairs (ℛ,ℛ′) of such elements with d(n,n′) ≥ ς_j have measure ≥ 𝗁^{15}(𝗁^{15}−𝗁^{40}) ≥ ½𝗁^{30}, and for them d(span(n,n′),P) ≤ ϵ′=Cϵw^{-6}. So the sets of pairs that belong to planes with mutual distances >2ϵ′ (≪ ϵ^{2/3}) are disjoint, and there are ≤ C𝗁^{-30} such planes. With 𝗁^{-31} in place of 𝗁^{-16} and 𝗁^{33} in place of 𝗁^{18} everything later still works ((1.10) needs only 𝗁^{100}, Proposition 5.8 neglects only 𝗁^{45}). So the argument does not depend on the particular powers of 𝗁.

### 4.3 Lemma 5.6 with pairs instead of triples

Suppose |𝓔|>𝗁^{60}. (1) By Cauchy–Schwarz the (λ,λ″;ϱ̂) with (λ,ϱ̂),(λ″,ϱ̂) ∈ 𝓔 have measure ≥ c𝗁^{120+150}. Remove |y−y″|<w and case (i) of Lemma 1.2 (≤ C𝗁^{-450}w^{ω₁}); one type, say (ii), keeps ≥ 𝗁^{271}. Fix λ such that the (λ″,ϱ̂) that remain have measure ≥ 𝗁^{422}; y=y_i(λ) and n=n(λ) are now fixed. For ϱ̂ let Σ_ϱ̂=𝕊(y,x;n); so x ∈ Σ_ϱ̂ and y″ ∈ Σ_ϱ̂^{[w^{11}]}. (2) For given ϱ̂ let k(ϱ̂) be the measure of these λ″. The set 𝖷 of the ϱ̂ with k(ϱ̂) ≥ 𝗁^{573} carries at least ½𝗁^{422} of ∫k, and for ϱ̂ ∈ 𝖷 we have μ(Σ_ϱ̂^{[w^{11}]}) ≥ 𝗁^{724}. (3) All Σ_ϱ̂ contain the same 3-space F(y,n) (they are the 2-spheres tangent to n at y). If d(Σ_ϱ̂,Σ_ϱ̂′) ≥ w^{21/2}, then every z ∈ Σ_ϱ̂^{[w^{11}]}∩Σ_ϱ̂′^{[w^{11}]} satisfies dist(𝐯(z),F(y,n)) ≤ 3w^{1/2}; as dist(𝐯(z),F(y,R⁴)) ≥ c|z−y|² by [D3, (1.7)(iii)], |z−y| ≤ Cw^{1/4}; this set has measure ≤ Cw^{η/4} ≪ 𝗁^{1448}. So there are ≤ 2𝗁^{-724} spheres Σ_ϱ̂, ϱ̂ ∈ 𝖷, with mutual distances ≥ w^{21/2}. (4) Hence for one of them, Σ, the (λ″,ϱ̂) with d(Σ_ϱ̂,Σ) ≤ w^{21/2} have measure ≥ 𝗁^{1147}. For these x,y″ ∈ Σ^{[w^{10}]} and (y″,x) is a w-free pair. Division by the ≤ 𝗁^{-300} pairs of indices gives (μ×μ)-measure ≥ c𝗁^{1447} ≥ 𝗁^{2000}, so Σ ∈ 𝒮_w. But (λ,ϱ̂) ∈ 𝓔 and d(𝕊(y,x;n(λ)),Σ) ≤ w^{21/2} ≤ w⁹, a contradiction. Type (iii) is the same with n^⊥. ∎

Here Lemma 1.2 is used for one pair only, and w-freeness only for case (i) and at the end. (All exponents in 4.1–4.3 were checked in exact rational arithmetic, `second_derivations.py`.)

## 5. Attempts to break the statements

*Model windows without cancellation* (own code, 80 digits; words of 5+5 letters with contraction 10^{-3}).
- **Sphere S, then a circle C that is linked with S and orthogonal to it** (u free, v pure). ⟨a,O_𝐦b⟩=0 (10^{-25}), the chords a span T_{p_𝐦}S, the lines n(q_𝐥,ℛ) lie in P=(T_{q_𝐥}S)^⊥ and turn with ℛ, N=(TS)^⊥ on the S-part (type N), and N contains the tangents of C afterwards. This is exactly the picture of Lemmas 5.4–5.8, and it shows that Lemma 5.4 is not empty: 𝖣′(𝐦) alone gives only a 3-sphere, the second direction comes from the turning lines.
- **C, then S** (u pure, v free): W=T_{q_𝐦}S, N=TS (type T), N ⊥ TC before the change. Lemma 5.4′ and 5.5(b) confirmed.
- **One round 2-sphere only:** the chords are strongly correlated, so the window is good; consistent with 5.9 (both ends free on one Σ would force N=TΣ=N^⊥).
- **Two orthogonal planes ⟨e₁,e₂⟩, ⟨e₃,e₄⟩ (product-like):** |P_{TS}R_{x−y}T_xS′|=2|x||y|/(|x|²+|y|²); orthogonality only for |x| ≪ |y| or |y| ≪ |x|, a set of small measure. No contradiction.
- **S, then C ⊂ S′, then S′** (both ends free, S linked with C): N would have to be (TS)^⊥ before and TS′ after C. At the last free time N is then a function of the left point y ∈ S and of the right point x ∈ C. For fixed x, Lemma 1.2 allows only y in circles or in a sphere through x; so this has small measure, in agreement with Lemma 5.6 and with the constant type in 5.8. (Numerically, for S=R²×0, C the unit circle of 0×R², fixed x ∈ C and three choices of T_xS′: the set of the y ∈ S with R_{x−y}(T_yS)^⊥=T_xS′ up to ϵ has area ∼ϵ², so the solutions y are isolated points.)
- **Points on one circle with a tilted constant plane** (N neither tangent nor normal) do satisfy R_{x−y}n(y)=t(x) for all pairs. This is the reason why "w-free" is needed in Lemma 5.6; it is excluded there by case (i).

*Numerical search for other solutions* of R_{x−y}n(y)=t(x) for all y ∈ Y, x ∈ X (|Y|=3,4,5, |X|=4,…,7, 576 random starts, least squares). All zeros that were found are of the predicted form: Y∪X on one 2-sphere S with n=TS or n=(TS)^⊥, or Y∪X on one circle.

*Tests of the geometric statements.* Lemma 1.1(a),(c),(d): bounded constants (≤ 14) in 20 000 random and adversarial cases. Lemma 1.2 for l=1,2, ϵ from 10^{-6} to 10^{-40}, including the critical case dist(e,N) ≈ ϵ^{1/2}: the smallest of the distances in (i),(ii),(iii), and the further claims, are ≤ 1.6·ϵ^{1/2}ς^{-1}. (4.3): error ≤ 4.2·r^{i′−i}. Step 1 of 5.4: error ≤ 1.4·r^{4} for 4+4 letters. Step 3 of 5.4: common lines of two planes at distance ϵ^{2/3} are within 4ϵ^{1/3}. *(Numerical evidence is not proof; nothing in Section 3 relies on it.)*

## 6. Interfaces

*Used in Section 5:* [D3, (1.6), (1.7), Lemmas 1, 3, 14], [O, Lemma 4], Lemmas 1.1–1.5, 3.1, Proposition 3.3, (4.3), (4.4), Lemmas 4.1–4.3. The quotes are exact, the quoted proofs are dimension-free (three points and a 3×3 Gram determinant for (1.1); no use of d=3), and the hypotheses hold where they are used. I re-derived these lemmas (except the use of Theorem 2.1 in Proposition 3.3) and found no error. Lemma 4.2 is always applied at a free time next to a pure time and at one level; its remark on ≤ 𝗁^{-2500} pairs of indices is right (2/5−1/7=9/35, and w^{9ω₁/35} ≤ 𝗁^{2571}; at the level w₀ this is an equality, still sufficient).

*Use of Section 5 in Section 6.* I compared every application with the statements: 6.1(A) (5.8, 5.10), (B0),(B1) (5.2), (B2) (5.4 with c=i_c, 5.5(b),(c) at i₀ ∈ [ω_g,i_c] ⊂ [u+K₈,v], 5.1(b)), (B3) (5.8, 5.5(b)), Proposition 6.2 (mirror images, c′=ω_c), Case 2 (5.8 and 5.9 with 𝓣=𝒮_w°, #𝒮_w° ≤ 2𝗁^{-2000}), Case 3.1 (5.11(a), j=i_c+1 ≤ z′+4K₈), Case 3.2.1 (5.9; 5.11(b), j=i₅−1 ≥ z̃−4K₈), Case 3.2.2 (5.8 with c′=t; t−u and v−t ≥ K/4; i, i₅, i_c ∈ 𝖨). All hypotheses hold, and the exceptional sets (≤ 𝗁^{45}, or powers of w^{ω₁}) are small against the measure ≥ 𝗁^{21} of the refined failing paths. This is a check of the interface only, not an audit of Section 6.

## 7. What was not checked

Theorem 2.1 and its use in Proposition 3.3; the notes [C], [E]; the logic of the tree in Section 6 beyond the uses of Section 5; Section 7. Section 5 is valid under the assumption that Proposition 3.3 is correct as stated.

Programs, in `checks/gap-dimension-four-audit-c`: `geom.py`, `test_lemma11.py`, `test_lemma12.py`, `test_transport.py`, `test_models.py`, `test_step3.py`, `test_linked.py`, `search_rigidity.py`, `exponents.py`, `second_derivations.py`.
