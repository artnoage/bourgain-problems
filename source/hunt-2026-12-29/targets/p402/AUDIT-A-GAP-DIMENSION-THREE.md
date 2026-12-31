*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-DIMENSION-THREE.md`; [E] is `NOTE-EVEN-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. The findings are carried out in the note. sha256 of the original report: 5a30b629c7815e911872624acb6ad46ae9d44fbfee2bdf111823ac63d5e358b0.*

# Audit A of `NOTE-GAP-DIMENSION-THREE.md`: Sections 1, 2 and 3

30 December 2026. Object: the first version of the note, 755 lines, sha256 bd7ac01e…b740 (checked). Scope: Lemmas 1–5, Proposition 6, Propositions 7–13 with Lemmas 8 and 9, and the use of these statements in 4.1, 5, 6 and 7. Line numbers refer to this first version.

## 1. Verdict

**Sections 1–3 are correct. I found no gap, and no error in a proposition, a constant or an exponent.** The fixes in Section 2 concern wording, and one variant of a lemma that 6.6 uses without stating it.

| Statement | Verdict |
|---|---|
| Facts (1.1)–(1.8) | VALID |
| Lemma 1 | VALID |
| Lemma 2 | VALID |
| Lemma 3 | VALID |
| Lemma 4 | VALID WITH MINOR FIXES (F1) |
| Lemma 5 | VALID |
| Proposition 6 | VALID |
| Proposition 7 | VALID |
| Lemma 8 | VALID |
| Lemma 9 | VALID |
| Proposition 10 | VALID |
| Proposition 11 | VALID |
| Proposition 12 | VALID WITH MINOR FIXES (F2, one sentence of the proof) |
| Proposition 13 | VALID |
| **Part as a whole** | **VALID WITH MINOR FIXES** |

There is no theorem or corollary in this part. The later sections use the statements as they are proved, with the constants in the right order (Section 6 below).

## 2. Findings

All findings are minor. F1 and F2 should be corrected; F3–F6 are optional. With these texts the repair is complete; nothing else in my part, or in its use later, has to be changed.

**F1 (minor, should be corrected). Lemma 4(e), line 88, and its use in 6.6, line 568.** The lemma assumes |x′−y| ≥ c₁, but no x′ occurs in the claim. In 6.6 ("So for x∈X_A′ the space L_m … has distance ≤ Cϱ^{1−2ε̂} from F(q,Re)+R𝐯(x)") one needs, without a reference, the version with two base points, because y_m=q+O(τ) and not y_m=q. That version is true with the same proof. *Corrected text:*

> (e) Let |x−y|,|x−y′| ≥ c₁, |e|=|e′|=1. Then d(F(y,Re)+R𝐯(x),F(y′,Re′)+R𝐯(x)) ≤ C(|y−y′|+|e−e′|_±).
>
> Proof: the bases (𝐯(y),D_ye,𝐯(x)) and (𝐯(y′),±D_{y′}e′,𝐯(x)) are uniformly well conditioned, and they differ by O(|y−y′|+|e−e′|_±).

In 6.6 add "(Lemma 4(e))".

**F2 (minor, wording). Proposition 12, Step 1, line 298: "Every branch has a leaf of level ≤ k₁."** This is slightly more than is proved. A vertex that is not a leaf may have no classes (all values of X_{j+1} in ∗), and then the branch stops without a leaf. The proof is not affected, since the sum in (3.10) is then empty and (3.10) says 𝒥 ≤ e₀. *Corrected text:*

> *Every vertex of level k₁ is a leaf.* [Proof unchanged; Proposition 7(a) gives a leaf among the levels 0,…,k₁ of the branch, and the vertices before the last one are not leaves.] A vertex that is not a leaf may have no classes; then (3.10) holds with an empty sum.

**F3 (cosmetic). Sentence after (2.1), line 104, which is motivation only.** The product formula for λ_{g₁bg₂} needs |p_b−q_{g₁}|,|p_{g₂}−q_b| ≥ c. *Corrected text:* "If g₁,b,g₂∈Γ have small λ and |p_b−q_{g₁}|,|p_{g₂}−q_b| ≥ c, then λ_{g₁bg₂} is, up to a relative error O(λ_b), the product …".

**F4 (cosmetic). Dependence of the thresholds, lines 232, 262, 322.** M₀(C₀,k) in Proposition 10 and M₀(C₀) in Propositions 12 and 13 also depend on the parameters η,κ,ε (or ε̂,ω). Proposition 11 states this correctly. Add "and the parameters". This is harmless, because the parameters are fixed in 4.1 before T is large.

**F5 (cosmetic). What is quoted, lines 29 and 320.**
- Besides Section 1 and the proof of Proposition 1, the text also uses the elementary inequalities (2.1), (2.2) of [E], and repeats the short proofs of [E, Lemma 1] and [E, Lemma 4]. Say so in 1.1.
- For Proposition 13 the precise reference is Bourgain–Dyatlov, Proposition 3.2 (see 4(e) below), not only "Section 3".
- [E] and [U] quote ALLDIM in its second version, this text quotes the first one. I compared the two files: Section 2, the only part used here, is identical.

**F6 (cosmetic). Notation.**
- κ is the exponent in (3.3) and also K/N₀ in 4.1.
- ε″ is ε₅^{(1)}/4 in the proof of Proposition 12 and 6ε̂+c₃+2c₅ in 4.1.
- P is both a measure and the probability.
- 𝖼 is a matrix in Proposition 11 and a class in Proposition 12.
- In line 210 (inheritance of (3.4)) all four of ξ,ξ′,g,g′ should be called independent.
- η is not used in Proposition 11.

## 3. What was checked

I went through all proofs line by line in six separate passes and re-derived every formula and exponent. The main points are these.

**Section 1**
- **Facts.** ∞ lies in the domain of discontinuity, so its stabiliser is finite and hence trivial. (1.2), (1.5), (1.6)(i)–(iv), (1.7), (1.8) hold for all O∈O(3), so also for elements that reverse the orientation; the "normalised" groups of [E], [U] and ALLDIM may contain such elements. The counting (1.3) is ALLDIM, Lemma 1; I read its proof, and it uses only discreteness, (1.1) and the formulas for λ_γ. The quotations from [E, §1] are correct. The facts (T4), (T5) of [E], which need δ ≥ 1+η for d=3, are *not* used in Sections 1–3.
- **Lemma 1.** For any three points of S₁^{[ϵ]} the product of the distances is ≤ C₀ϵ, so the set lies in two balls of radius 2(C₀ϵ)^{1/3}. This also covers dim S₁=0 and 1.
- **Lemma 3(b).** Nh∈(2,3], and Nh−N²h²/32>2−9/32>1.
- **Lemma 5.** The three inequalities come from the products g=l_iR_i, l_{i+1}=l_ie_i, R_i=e_iR_{i+1}; the constants do not depend on m.

**Proposition 6**
- Step 1: (2.2) follows from the two factorisations b=b₁·(cb₃)=(b₁c)·b₃, and all factor functions have values ≍ 1.
- Step 2: the proportion κ̃^{27}/32 and the bound Cρ^{a₂δ} for degenerate configurations are right, and 27·40=1080.
- Step 3: the exponents are 7/40 for (2.5), 11/40 for (2.7) and 9/40 for |v−c₀^{-1}(u₃)|, so the contradiction is genuine.

**Propositions 7–13**
- Proposition 7: see 4(c). Its hypothesis for p=2 is weaker than that of [E], since the ball condition with exponent 1+η implies the line condition with exponent η.
- Lemma 9: the exponents in (ii) are not only right but sharp. Take H=σv₀w₀^T with unit vectors v₀∈V, w₀∈W and Cϱ ≤ σ ≤ 1, and d=(2πϱ/σ)^{1/2}, so that Mσd²=2π. Let ν be uniform on the points of V^{(w)} in the unit ball whose v₀-coordinate is within c′ϱ/σ of dZ, and P uniform on the points of W^{(w)} in the unit ball whose w₀-coordinate is within c′ϱ/σ of dZ. For small c′ then |I(H)| ≥ ½, and the right side of (ii) is a constant.
- Proposition 10: Q(ν_j)Q(P_{j′}) ≤ ϱ^{3+ε/16}, and ε/32−3ε/200 ≥ ε/100.
- Proposition 11: the exponent is −3+(3/2)(1−a₀)+½+(1−a₀)/2+(2−a₀)/2=½−5a₀/2, and 8ω ≤ 2κε̂/64<3κε̂/64.
- Proposition 12: see 4(d).
- Proposition 13: Q ≤ ϱ^{7/8} on both sides gives (ϱρ₀)^{-1/2}ϱ^{7/8}=ϱ^{1/4}.

## 4. Answers to the special questions

**(a) Section 1.** Correct for d=3 and for groups that need not preserve the orientation. See Section 3.

**(b) Proposition 6.** It holds for all x,y∈B₀, all δ ≥ δ₀ and all τ^{1/6} ≤ ρ ≤ ρ₀.
- *Why x and y do not matter:* they enter only through the factors F,F′ (a function of the left part of the word) and G,G′ (a function of the right part), and Step 3 allows arbitrary factors. So x=y, or points far from Λ, or points with |p_b−y| constant, need no special treatment.
- *Constants:* κ₁=δ₀/1080 depends only on δ₀. C and ρ₀ depend on K, on c₁ and on Γ (through (1.3), (1.4), c_F, C_F and the size of B₀). Sections 6 and 7 allow this, since T is large depending on Γ.
- *Why circles and linked circles do no harm:* |p−q|² can be an exact product F(p)G(q) for p,q on two linked circles, but not at two neighbouring places of a word. After the inversion at s₀ the first relation in (2.2) puts the images of c₀(u₀),c₀(u₁),c₀(u₂),u₃ near a circle of radius ≥ cρ^{a₂}, and the second one puts the first three images near a sphere of radius ≤ Cρ^{a−a₂}, which is much smaller. Three separated points cannot lie on both (5.1 below).
- *Attempts to break it:* limit sets in or near a circle, poles on a 2-sphere or on two linked circles, |p−y| constant, x=y, far points, and an optimisation over (y,x) (Section 7). The most concentrated example I found is a Schottky group with two generators whose four poles are the vertices of a regular tetrahedron and whose λ are equal and small. All words of length n then have the same λ_b up to a relative error O(nλ). This is no contradiction, because C and ρ₀ may depend on Γ.

**(c) Proposition 7.** I checked the proof of [E, Proposition 1] step by step for d=3, p=1 and p=2: level sets and Young's inequality, Balog–Szemerédi–Gowers, the popular g₀, He's Lemma 30 with the scalars from [U, Proposition 3.1], the quadruple count, the set Y, Ruzsa covering, the descent to ν₀.
- The condition on the mass of balls is used only for (∗), with W={0} if p=1, and W={0} or a line if p=2.
- (∗) follows from the condition on (p−1)-planes, because this condition passes to ν_i, ν′, 𝖠′ and 𝖠=g₀^{-1}𝖠′, and because W can be enlarged to W⁺.
- ε₅=min(ε₄,c₆η/2) is still sufficient.
- I also re-read the proof of [U, Proposition 3.1] for d=3, including its lemmas. It is correct, and reflections are allowed.

**(d) Lemma 9 and Propositions 10–12.**
- *Order of the constants in Proposition 12:* a₀ → k₁,ε₅^{(1)} → a,ε″,ε₂ → k₂,ε₅^{(2)},ε₆^{(2)} → (now ω) ε₈ → k₃,ε₅^{(3)},ε₆^{(3)} → ε₇,ε₅,k. No constant is used before it is chosen. k,ε₅,ε₆ depend on ω; k₁ and β=4^{-(k₁+1)} do not. In 4.1 ω is fixed before Proposition 12 is applied, so there is no circle.
- *Tree:* the estimate for ∗, the recursion (3.10), the passage to (3.11) and (3.12), and the disjointness of the events 𝓔_{λλ′} are correct.
- *Rank:* P_VX₁⋯X_kP_W has rank ≤ 1 because dim V=1. The four-matrix step of Proposition 11 really needs dim V+dim W=3. For two lines it fails: a=(1,0,0), a′=(1,1,0), b=(1,0,0), b′=(1,0,1) have four equal scalar products and different lengths.
- *Both measures near lower dimensional sets:* Proposition 12 stays true. ν₀ near a point and P₀ near a line are excluded by (3.4). ν₀ near lines and P₀ near planes is the case measured by π. In every other case Proposition 10 applies.

**(e) Proposition 13 and Bourgain–Dyatlov.** I compared with the source of arXiv:1704.02909v2.
- It is *not* literally their Proposition 3.1 (Bourgain's Lemma 8.43). That has one measure on [½,1], no loss factor, scales σ∈[N^{-1},N^{-ε₃}], and no average over ξ,u.
- It is close to their Proposition 3.2: several measures on [C₀^{-1},C₀], the condition μ_j×μ_j{|x−y| ≤ σ} ≤ C₀σ^{δ₀} for C₀|η|^{-1} ≤ σ ≤ C₀^{-1}|η|^{-ε₂}, with k,ε₂ depending only on δ₀.
- The text calls it "a form of" the theorem and proves it from Proposition 7. Both are right. It also follows from their Proposition 3.2 (5.3 below).

**(f)** Numerical tests are in Section 7, second derivations in Section 5.

## 5. Second derivations

**5.1 Step 3 of Proposition 6 (the step I consider most critical).** This is elementary geometry in R³, without the space R⁵. Let c=c₀, z_i=c(u_i) for i=0,1,2, z₃=u₃, and recall c(v)=s₀, λ_c≍ς=ρ^a. By (2.2) and (2.3), with factors ≍ 1,

 (I) |z_k−s_j|²=F_jG_k(1+O(ρ)) for 0 ≤ k ≤ 3, 0 ≤ j ≤ 2; (II) |u_i−v|²=F′G′_i(1+O(ρ)), |u_i−v′|²=F″G′_i(1+O(ρ)) for i ≤ 2.

*Circle.* Let ẑ_k=J(z_k−s₀) and t_j=J(s_j−s₀), j=1,2. By (I), |ẑ_k−t_j|²=R_j²+O(ρ^{1−2a₂}) with R_j independent of k and R_j ≤ Cρ^{-a₂}; also |t₁−t₂| ≥ cρ^{a₂}. Let n=(t₂−t₁)/|t₂−t₁|. Subtraction gives ⟨ẑ_k−ẑ_l,n⟩=O(ρ^{1−3a₂}), and the squared distances of the ẑ_k from the line t₁+Rn agree up to O(ρ^{1−4a₂}). Let t* be the foot of the perpendicular from ẑ₀ to this line. As |c(u₀)−p_c| ≤ Cς and |u₃−p_c| ≥ ρ^{a₂}, we have |ẑ₃−ẑ₀| ≥ cρ^{a₂}, and hence |ẑ₀−t*| ≥ cρ^{a₂}.

*Sphere.* The Möbius map T(y)=J(c(y)−s₀) has its pole at v, so T(y)=A+mOJ(y−v) with O∈O(3) and m=λ_c/|s₀−p_c|²≍ς, and ẑ_i=T(u_i) for i ≤ 2. So cρ^{a+a₂} ≤ |ẑ_i−ẑ_{i′}| ≤ Cρ^a. With ŵ=T(v′), (II) gives |ẑ_i−ŵ|²=R″²+O(ρ^{1+2a−2a₂}), where R″ ≤ Cρ^{a−a₂} does not depend on i.

*Conclusion.* Let e_i=ẑ_i−ẑ₀ (i=1,2), g=2(ẑ₀−t*), f=2(ẑ₀−ŵ). So g⊥n, |g| ≥ cρ^{a₂}, |f| ≤ Cρ^{a−a₂}, and

 ⟨e_i,g⟩=−|e_i|²+O(ρ^{1−4a₂}), ⟨e_i,f⟩=−|e_i|²+O(ρ^{1+2a−2a₂}), ⟨e_i,n⟩=O(ρ^{1−3a₂}).

As a>2a₂, the part of g−f orthogonal to n has length ≥ cρ^{a₂}, and its scalar product with e_i is O(ρ^{1−4a₂}). In R³ this leaves one unit vector k with e_i=x_ik+O(ρ^{1−5a₂}). The second equation becomes x_i(x_i+⟨f,k⟩)=O(ρ^{1+a−6a₂}). As |x_i| ≥ cρ^{a+a₂}, x_i=−⟨f,k⟩+O(ρ^{1−7a₂}) for i=1,2. So |ẑ₁−ẑ₂|=O(ρ^{1−7a₂}), but this distance is ≥ cρ^{a+a₂}, and a+8a₂=0.45<1. This is a contradiction for small ρ. ∎

**5.2 The four-matrix step of Proposition 11.** Let ε₁=ϱ^{1−ε̂/2}, let v∈V be a unit vector, a=y₁^Tv, a′=y₁′^Tv; so ||a|−|a′||>ρ₀. For unit vectors u∈W the four numbers ⟨a,y₂u⟩, ⟨a′,y₂u⟩, ⟨a,y₂′u⟩, ⟨a′,y₂′u⟩ are within ε₁ of ⟨v,𝖼u⟩. The space G=(y₂−y₂′)W is a plane and |(y₂−y₂′)u| ≥ ρ₀|u|, so a and a′ are within 2ε₁/ρ₀ of G^⊥=Rm, |m|=1. Write a=αm+O(ε₁/ρ₀), a′=α′m+O(ε₁/ρ₀). Then |α−α′| ≥ ||α|−|α′|| ≥ ρ₀/2. The first two numbers give (α−α′)⟨m,y₂u⟩=O(ε₁/ρ₀), hence ⟨m,y₂u⟩=O(ε₁ρ₀^{-2}) and ‖𝖼‖=O(ε₁ρ₀^{-2})=O(ϱ^{1−5ε̂/8}). ∎

**5.3 Proposition 13 from Bourgain–Dyatlov, Proposition 3.2.** Let k,ε₂ be their constants for the exponent κ/2, k_A=k, ε₅^A=min(ε₂κ,η)/8. The set of the (ξ,u) with |ξu|<M^{-1/2} has measure ≤ CM^{ε₅^A−η/4} ≤ CM^{-η/8}. For the other (ξ,u) use their proposition with the frequency η_\*=Mξu/2π, so cM^{1/2} ≤ |η_\*| ≤ CM. For C_\*|η_\*|^{-1} ≤ σ ≤ C_\*^{-1}|η_\*|^{-ε₂}, with a large constant C_\*=C_\*(C₀), we have σ∈[M^{-1},1] and M^{ε₅^A}σ^κ ≤ σ^{κ/2} for large M, which is their hypothesis. So the inner expectation is ≤ CM^{-ε₂/2}, and Proposition 13 holds with ε_A=min(ε₂/4,η/16). ∎

## 6. Use of the statements in 4.1, 5, 6 and 7

All hypotheses are satisfied where the statements are used.

| Place | Statement | Checked |
|---|---|---|
| 4.1 | constants | ω ≤ κ₁ε̂/256 holds, since ε′ ≤ 1/400; b₁, K/N₀ and N₀ are chosen after ε₅^B and ω |
| 4.4, Lemma 15 | Lemmas 1(a), 3(b), (1.7)(ii) | (w/s)^{δ/3} is much smaller than w^{2ω₁} in both cases |
| 5.1, (5.2) | Lemma 3(b), (1.6)(iii) | b₁ ≤ ω/2, so M^{b₁−20ω} ≤ M^{-4ω}/16 |
| 5.2, (5.4)–(5.9) | Lemma 4(a),(b), (1.6)(iii),(iv), Lemma 2 | the functionals have norm ≥ c because \|x_i−y_i\| ≥ c₂/5; words against group elements by (4.3) |
| 5.2, Steps 2, 3 | Lemmas 1(a), 3(b), 4(b) | correct |
| 6.5 | Proposition 6 | c₁=c₂/2, τ=M^{-6}, y=q_{a_{h−1}}, x=p_{a_h}; at most C words give the same element |
| 6.5 | Proposition 12, transposed | η=ω₁/2, κ=κ₁; the loss in (3.4) is M^{ε_g+b₁} with ε_g+b₁ ≤ 3ε₅^B/8 |
| 6.6 | Lemma 4(e), two base points | not cited, see F1 |
| 7.2, 7.3 | Lemma 4(a)–(d) | errors ≤ Cw₁ and ≤ Cs as claimed |
| 7.4 | Propositions 6 and 13 | with 𝖬 for M, τ=𝖬^{-6}, η=δ₀/3; ρ+𝖬^{-1/3} ≤ 2ρ^{1/3} for ρ ≥ 𝖬^{-1} |

I read Sections 4–7 only for this purpose. Their own arguments belong to the other two auditors.

## 7. Numerical tests

These are floating-point tests, not proofs. The scripts are in `checks/gap-dimension-three-audit-a`.

1. **Identities** (50 digits, 120 random samples, both signs of det O): (1.2), (1.5), (1.6)(i)–(iv), (1.8) and Lemma 4(a) hold with errors ≤ 10^{-36} (the derivative in (1.2) was compared with a difference quotient, error 10^{-24}). In (1.7)(ii) the largest constant that occurred was 1.34; the text claims 3.
2. **Step 3 of Proposition 6 as an optimisation problem.** For points in the unit ball, with all distances that Step 3 bounds from below ≥ h, I minimised the defect in the relations (I), (II) of 5.1. The derivation 5.1 predicts a minimum ≥ c(h)·ς. For ς=10^{-1},…,10^{-4} the minimum divided by ς was 0.0017–0.0034 (h=0.9), 0.0006–0.0017 (h=0.7), 0.0001–0.0005 (h=0.5). The text needs a contradiction only for a defect of size ς⁴.
3. **Proposition 6 for explicit Schottky groups** (up to 6.4 million elements, τ down to 10^{-12}), in the special positions of 4(b). I computed the largest share of the values ζ_τ, divided by their median, in an interval of radius ρ. It decreases with ρ and is almost independent of τ. Example, limit set in a circle with |p_b−y| constant: 0.62, 0.29, 0.10 for ρ=0.3, 0.1, 0.03. For ρ=0.1 it was 0.272, 0.280, 0.281, 0.289, 0.288, 0.289 for τ=10^{-6}, 10^{-7}, …, 10^{-11}. The exception is the tetrahedral example with λ=0.01, where all values stay in one interval down to ρ=0.03, as explained in 4(b). In the first run (`t3`) the enumeration for the linked circles stopped too early and missed 2.7 % of the elements at the smallest τ. The complete run (`t3b`) changes the values by at most 0.002.
4. **Supremum over (y,x)** by random search with local refinement. For ρ=0.3, 0.1, 0.05: 0.62, 0.31, 0.21 (circle); 0.47, 0.22, 0.14 (linked circles); 0.95, 0.48, 0.32 (tetrahedron, λ=0.2). The effective exponent is 0.6–0.7, far better than δ₀/1080.
5. **Four-matrix step of Proposition 11.** The largest value of ‖𝖼‖ρ₀²/ε₁ that I found was 7.4, 4.4, 2.8, 2.1 for ρ₀=0.3, 0.1, 0.03, 0.01, so it stays bounded.
6. The author's script `check_d3.py` runs; all errors in the exact identities are ≤ 10^{-9}.

## 8. Sources, and what I did not check

Read in the source, at the places used:
- J. Bourgain, S. Dyatlov, arXiv:1704.02909v2 (17 May 2017), Section 3, Propositions 3.1–3.3.
- W. He, arXiv:1611.09639v2 (17 October 2017), Lemma 9 (Ruzsa covering), Lemma 10 (Plünnecke–Ruzsa), Theorem 13 (Łojasiewicz), Lemma 30.
- W. He, N. de Saxcé, arXiv:1806.06375v3 (27 January 2021), Theorem 2.3.
- O. Khalil, arXiv:2305.00527v3 (28 December 2024), asymmetric Balog–Szemerédi–Gowers lemma.

[U] quotes these theorems correctly, and their hypotheses are satisfied where [U] and [E] use them. I did not check the proofs of these published theorems. I did not open Bourgain's paper with Lemma 8.43; I know that lemma only as Bourgain and Dyatlov quote it.

In the companions I checked only what this part uses: [E, §1 and Proposition 1], [U, Proposition 3.1], ALLDIM Section 2 (formulas (2.1), (2.2) and Lemma 1).

I formed and saved my opinion before I looked for later notes of the author on the same subject; those that I found treat d ≥ 4 and contain no correction to this text. I have not read the reports of the other two auditors.
