*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-EVEN-DIMENSIONS.md` (Sections 0, 3, 4, 7 and 8). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, OBS is `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`, all in this folder. The findings F1 to F8 are corrected in the published version. sha256 of the original report: 98a66839b980fdd398f4aaf1fd41b8259a14b37c1714761d06bd289c11a3a1f3.*

# Audit B of `NOTE-GAP-EVEN-DIMENSIONS.md`: Sections 0, 3, 4, 7 and 8

**Object.** The first version of `NOTE-GAP-EVEN-DIMENSIONS.md`, 138132 bytes, sha256 3bb30edfdd6ad00fceef9e9d3f6f69f15c616ede87935783007fac30f5b9499e (checked), and of `checks/gap-even-dimensions/check_even.py`, sha256 8ff5e759…8381 (checked). The notes that the text uses have the hashes that are named in its header. Line numbers refer to this first version. AUDIT-C is `AUDIT-C-GAP-DIMENSION-THREE.md`. The first version of `NOTE-GAP-DIMENSION-FOUR.md` was used only for the word comparison that list 8.5 asks for, never as a source. I have not looked for other reports on this text.

**Result.** *Part B as a whole: VALID WITH MINOR FIXES.* I found no gap and no wrong step in a proof. If Proposition 3.2 is true (its proof is in Section 6, see `AUDIT-D-GAP-EVEN-DIMENSIONS.md`), then Theorem X and Corollaries 1 to 4 follow as the text says. Proposition 3.3 and Lemmas 4.1, 4.2, 4.3 are correct, given Theorem 2.1 and the lemmas of Section 1 (see `AUDIT-A-GAP-EVEN-DIMENSIONS.md`). There are four small errors outside the proofs that should be corrected: the statement of Proposition 3.2 is weaker than what Section 7 uses (F1), a constant is not defined (F2), and two sentences of the discussion are false as printed (F3, F4). The other findings (F5 to F8) concern references and wording. For Lemma 4.2, for Proposition 3.3 and for the whole of Section 7 I give second derivations (Section 4 below). The third one does not use the external theorem (H).

## 1. Verdicts

| Statement | Verdict | Finding |
|---|---|---|
| Definitions in Section 0, (0.1) | VALID | |
| Theorem X, as a consequence of Proposition 3.2 (7.1–7.4) | VALID | |
| Corollary 1 and the sentence after it on α_{t_d} | VALID | |
| Corollary 2 | VALID | |
| Corollary 3 (proof in 7.5) | VALID | |
| Corollary 4 (proof in 7.6) | VALID | |
| 0.1, 0.2, 0.3 (discussion) | VALID WITH MINOR FIXES | F4, F8 |
| 3.1, order of the constants, (3.1) | VALID | |
| 3.2, (3.2), (3.3), ranges | VALID | |
| Lemma 3.1 (a), (b) | VALID | |
| 3.3, (3.4), (3.5) | VALID WITH MINOR FIXES | F2 |
| Proposition 3.2 (statement and use only; for the proof see `AUDIT-D-GAP-EVEN-DIMENSIONS.md`) | VALID WITH MINOR FIXES | F1 |
| 3.4 and Proposition 3.3 | VALID | |
| (4.1)–(4.4) | VALID | |
| Lemma 4.1 and the definition of 𝗍_i | VALID | F8 |
| Lemma 4.2 | VALID | |
| Lemma 4.3 | VALID | |
| 7.1, 7.2, 7.3, 7.4 | VALID | F1, F6 |
| 7.5, 7.6 | VALID | |
| Section 8 | VALID WITH MINOR FIXES | F3, F5, F7, F8 |
| **Part B as a whole** | **VALID WITH MINOR FIXES** | |

## 2. Findings

**F1. Proposition 3.2 is stated in a weaker form than it is used. Minor.**
- *Place:* line 317; used at line 735 and in 7.3.
- *What is wrong:* The proposition gives only a "window", that is v−u ≥ N₀/2. This gives only Tλ_𝐦² ≤ C, and then the expansion of the phase in 7.3 fails. Section 7 begins with the assertion that all windows of Proposition 3.2 satisfy v−u ≥ N₀−3K_S; this is not in the statement. It is true: by 6.2 a class is finished only with a window that has a splitting, and by 3.4 splittings are defined only for K_\* ≤ N₀−(v−u) ≤ 3K_\*. I also checked all windows of 6.2 to 6.5 one by one, those for small classes included; v ≤ 4N₀ holds too.
- *Corrected text:* "… *there is a window (u,v) with v−u ≥ N₀−3K_S for which 𝒬 is admissible and 𝒮(𝒬;u,v) ≤ T^{-ε\*}.*" And in 6.2, after (6.1): "Splittings are defined only for K_\* ≤ N₀−(v−u) ≤ 3K_\*; so all windows satisfy v−u ≥ N₀−3K_S." The repair is complete.

**F2. The constant C₃ is never defined. Minor.**
- *Place:* line 311 (definition of X(𝐦)), then 3.4 and 7.3.
- *What is wrong:* The text says "as in [D3, 4.5]", but there one reads "a constant that will be fixed in Section 8"; only [D3, 8.4] says that it is the constant C′ of [D3, (4.3)]. The proofs of (3.5), Proposition 3.3 and (7.4) need its property.
- *Corrected text,* after the definition of X(𝐦): "Here C₃ is the constant C′ of [D3, (4.3)]: for every m ≤ n the balls B(p_R,C₃r^m) of the words R of length m have μ-masses between cr^{mδ} and Cr^{mδ} and bounded overlap."

**F3. A sentence in 8.1 is false as printed. Minor.**
- *Place:* line 806, "We have neither a proof nor a family of groups for which the improvement degenerates."
- *What is wrong:* In the open range (d ≥ 5, δ_Γ ≤ ⌊(d−3)/2⌋) such families are known if δ→0: "If δ_{Γ_n}→0, the improvement can tend to 0 in every dimension d ≥ 2, by the examples of Peng and Wu" ([C, §0]; also ALLDIM, §11, and 8.4 of the text itself).
- *Corrected text:* "We have neither a proof nor a family of groups *with δ_Γ bounded from below* for which the improvement degenerates. (If δ_Γ→0, it can degenerate, by the examples of Peng and Wu; see [C, §0].)"

**F4. The end point is missing in 0.1. Minor.**
- *Place:* line 45.
- *What is wrong:* OBS (introduction and 4.5) concerns 0<δ ≤ ⌊(d−2)/3⌋: a dense set of exponents below ⌊(d−2)/3⌋ *and the end point*, which is reached by groups that act cocompactly on the three spheres (δ_Γ↓⌊(d−2)/3⌋). The text has only δ<⌊(d−2)/3⌋. With this range the italic sentence "in these dimensions Corollary 1 covers all exponents above the range of this obstruction" is false at one exponent: Corollary 1 needs δ>⌊(d−3)/2⌋, so it does not cover δ=1 for d=5, 6 and δ=2 for d=8. In the same way δ=1 for d=7 is in neither of the two lists.
- *Corrected text:* "By OBS, for d ≥ 5, for a dense set of exponents δ<⌊(d−2)/3⌋ and for the end point δ=⌊(d−2)/3⌋ (as a limit from above) there are groups with …". The rest of 0.1 is then right.

**F5. The list of the used parts of [D3] is not complete. Minor.**
- *Place:* 8.3(a), line 810; also the header, line 5 ("Its Sections 1, 4, 6 and 8 …; the reader needs them").
- *What is wrong:* 8.3 is the list of what the proof depends on. But Section 2 also uses [D3, Lemma 8(ii)] and [D3, proof of Lemma 9] (lines 185, 217), and they stand in Section 3 of [D3]. Corollary 3 uses [D3, Corollary 2] and [D3, 9.1].
- *Corrected text* in 8.3(a): "[D3], the parts of Sections 1, 3 (Lemma 8(ii) and the proof of Lemma 9), 4, 6 and 8 that are named in the text, and for Corollary 3 also Corollary 2 and 9.1".

**F6. The description of AUDIT-C in 7.1 is not exact. Cosmetic.**
- *Place:* line 739. §4 of AUDIT-C does not contain two derivations of (H). *Corrected text:* "(§3(c) of `AUDIT-C-…` checks this source for every n; §4.5 there gives a direct argument for (H) for every n, and §4.1 gives a proof of [D3, Theorem V] without (H).)"

**F7. "OBS shows that the problem is not only a defect of the proof" (8.2, line 808) says more than OBS. Cosmetic.**
OBS concerns only arguments that estimate classes of words separately; it says "We say nothing about proofs of another kind". *Corrected text:* "and OBS shows that for these d no argument that estimates classes of words separately can succeed without a new estimate for short sums."

**F8. Small points of wording. Cosmetic.**
- (a) Lemma 4.1: "for all i" means 0 ≤ i ≤ 5N₀, and i<5N₀ in the second statement of (a).
- (b) 4.2: "up to Cw^{2/5}, a function of y_i alone": add "for a fixed measurable choice of L ∈ H_w with y_i ∈ L^{[2w]}".
- (c) 0.2: "finitely many possibilities", "a finite number of (p+1)-spheres": the numbers are ≤ 𝗁^{-C}, a small power of T; they are not bounded for T→∞.
- (d) 3.2: "(4.1)–(4.3) are as in [D3, 4.2]" should read "[D3, (4.1)–(4.3)]", because Section 4 of this text has its own (4.1)–(4.3).
- (e) 8.3: the last sentence ("This text itself has not been audited") has to be adapted after these audits.
- (f) `check_even.py`: the line for (3.9) prints 10^{-3} times the relative error and tests only k=1. My own test has k=3 and confirms the claim.

*Where the text only refers to the case d=4:* no step of a proof in Sections 0, 3, 4, 7, 8 is replaced by a reference to `NOTE-GAP-DIMENSION-FOUR.md`. The references there concern history and list 8.5.

## 3. Record of the line-by-line check

*What is really new for p ≥ 2.* For p=2, d=6, a heavy sphere is a 2-sphere L ∈ Gr(4,8). In Lemma 4.2 the subspaces are: circles in Gr(3,8), which are not 2-spheres (so (1.7) must hold for all dimensions ≤ p+2, and it does); Σ=F(y,N)+R𝐯(y′) ∈ Gr(4,8); B ∈ Gr(6,8); and S₁ ⊂ ẽL₀ of dimension 3, a circle. The small mass near S₁ comes from α₁(Γ) ≥ α₀; for p=1 S₁ belongs to a pair of points, and δ ≥ α₀ is enough. In Lemma 4.3 B ∈ Gr(5,8), and S₁ is again a circle. So in Section 4 the hypothesis on α_{p−1} is used exactly in these two places, and through Lemma 1.3. The other changes in my part are the constants 𝗁₁, 𝗁, ω₁, ω in 3.1 and the use of (H) on S^d. I went through all steps for p=1, for p=2 and for general p.

### (a) Section 0

- *i(Γ), e(Γ).* i(Γ) is defined as in [D3, §0], e(Γ)=β\*(Λ_Γ)−(d/2−δ_Γ) ≥ 0 in [E], and e(Γ) ≤ i(Γ) for torsion-free Γ with δ_Γ ≤ d/2 is the theorem of Dyatlov and Zahl. As there are no poles with Re s>δ_Γ, Theorem X gives i(Γ) ≥ ε.
- *α_j.* The constant C may depend on Γ, as the text says. The supremum need not be attained; the text takes this into account, because [C, Lemma 1] gives the exponent α/8 for every α<α_{p−1}, and α=8α₀/9 gives β=α₀/9. The lemma is for all subspaces S of dimension ≤ j+2=p+1, which is (1.1).
- *(0.1).* The w-neighbourhood of a round j-sphere is covered by ≤ Cw^{-j} balls of radius w and mass ≤ Cw^δ; every round j-sphere lies in a round (j+1)-sphere; a 0-sphere is a pair of points. So (0.1) holds for all d. In particular α₀ ≤ α_{p−1} ≤ δ, so β<δ.
- *t_d.* For d=2p+2 and for d=2p+1 (p ≥ 1) t_d=p−1, and t₁=t₂=0. For d ≤ 3 and for odd d it is equal to max(0,⌊d/2⌋−1), the number in [O, Corollary 1]; for even d ≥ 4 it is smaller by 1. So the new exponents are exactly d/2−2<δ ≤ d/2−1, d ≥ 4 even.
- *Corollary 1.* α_{p−1}(Γ) ≥ δ_Γ−(p−1) ≥ η, η ∈ (0,1], and Theorem X with α₀=η. δ=d/2 is allowed everywhere: [O, Corollary 1] has t_d+η ≤ δ ≤ d/2, and Theorem X uses only δ ≤ d/2. The sentence on α_{t_d} is right: Theorem X, [O, Theorem W] (d=2p+1 ≥ 5, hypothesis on α_{p−1}), [D3, Theorem V], and α_0=δ for d ≤ 2.
- *Corollary 2.* With m=⌊(d−1)/2⌋ ≥ 1 the interval is (m−1,m]; so it is not empty for any d ≥ 3. For *every* δ in it ALLDIM, Theorem D(b), gives normalised groups with δ_Γ=δ exactly and e(Γ) ≤ η for each η>0. They may have torsion; Selberg's lemma gives a torsion-free subgroup of finite index with the same limit set. The second half is Corollary 1 with η=δ−(m−1) ∈ (0,1]; δ ≤ m<d/2.
- *"Exactly for δ>⌊(d−1)/2⌋"* is the first statement of [E, Corollary 1].
- *Λ_Γ=S^d* would mean δ=d>d/2, so it is excluded and Γ can be normalised (∞ ∉ Λ).
- *Orientation reversing elements:* see (f), 7.4.
- *0.1:* ⌊(d−2)/3⌋=⌊(d−3)/2⌋ holds exactly for d=3,4,5,6,8. See F4.
- *Header, history:* the lengths, hashes and the roles of the notes are right, except F5.

### (b) 3.1

*Order:* (d,β) → ω₁, κ₁ → A, b₁, b₀ → ω → (k,ε₅,ε₆) from Theorem 2.1 for (d,κ₁,ω,¼) → c_\* → N₀ → K_S, K, K₈, K₃, K₄ → ε\* (6.1) → ε(d,α₀) (7.4). Nothing is used before it is chosen, and no exponent depends on Γ. κ₁ is the exponent of [C, Proposition 3] for δ₀=β; this is allowed, because β ≤ δ. C, c₂, C₃ depend on Γ and on N₀ and are fixed before T.

*Integers:* N₀=10⁴kK_S, K_S=10⁷kK, 1000|K, K ≥ 200/ω can be satisfied together. Then K₈=K/1000 or K_S/1000=10⁴kK, K₃=100kK, K₄=10⁴kK, K_S=1000K₄; all are integers, and K₈=K₄ for the scale K_S.

*(3.1),* with w=ϱ_\*^b, b₁ ≤ b<5b₁/4 (b=b₁ for K_\*=K; for K_S the minimality of q gives the upper bound):

- w^{ω₁} ≤ ϱ_\*^{b₀ω₁}=𝗁^{10⁴}, because 10⁵(p+1)ω=b₀ω₁;
- 10(p+1)ωK_\* ≥ 2000(p+1)=1000d;
- 80b ≤ 100b₁=1/1000=K₈/K_\*;
- 4000b ≤ 5000b₁=1/20;
- 𝗁^{-100p/β} ≤ w^{-100pω₁/(10⁴β)}=w^{-10^{-8}};
- for K_\*=K: w₀^{ω₁}=𝗁^{10⁴} and w^{1/22}=w₀^{A/22}, A/22>12.03.

All constants C are absorbed where they occur, because each use has a positive power of 𝗁 to spare. The two constants 𝗁₁=ϱ_\*^{10ω} and 𝗁=𝗁₁^{p+1} are used consistently: Proposition 3.3 gives sets of measure ≥ 𝗁₁, a (p+1)-tuple of points has measure ≥ 𝗁₁^{p+1}=𝗁, and 5.1(i) needs only C𝗁² ≤ ½𝗁₁. A test with exact rational numbers (Section 6 below) covers both scales and the three levels w₁, w₀, w_S.

### (c) 3.2 and 3.3

- *(3.3).* y_{i′}=𝐠^{-1}(y_i) and x_i=𝐠(x_{i′}) with 𝐠=e_{i+1}⋯e_{i′}, and |𝐠^{-1}(y)−q_𝐠|=λ_𝐠/|y−p_𝐠|, |𝐠(x)−p_𝐠|=λ_𝐠/|x−q_𝐠|, where the denominators are ≥ c. The last line follows from |p_{e_{i+1}}−q_{e_i}| ≥ c₂ and, for i=0, from |y−p_{e₁}| ≥ c₂. The indices are right: i+K_S ≤ 5N₀+K_S<n.
- *Ranges.* X_i^\* and Y_i^\* have the ranges (i,i+K_\*] and (i−K_\*,i], also for i<K_\* (then y enters, and i−K_\*<0) and for i=K_\*.
- *Lemma 3.1.* With z=l^{-1}(y): Σ_l∫1[(l^{-1}y,x) ∈ 𝖠]dμ(y)=∫Σ_l1[…]|l′(z)|^δdμ(z) ≤ Cr^{-iδ}μ{z: (z,x) ∈ 𝖠}. The change of variables is exact, so no neighbourhood is needed in y; the C/T-neighbourhood comes only from replacing the points p_R by balls of radius Cr^{n−i′} ≤ CT^{-2}. The powers add up to r^{nδ}r^{-iδ}r^{-(n−i′)δ}=r^{(i′−i)δ}. (b) is the same with 𝐠 empty. The remark after the lemma is right also for the sets 𝖤_{w,w}, 𝖤_e, which are finite unions of intersections of two such neighbourhoods.
- *(3.4), (3.5).* The proof of [D3, (4.6)] applies: r^{uδ}Σ_l∫1[(y,l,𝐦) ∈ 𝒬^-]dμ ≥ cμ(Y(𝐦)), and r^{(n−v)δ}#{R: (𝐦,R) ∈ 𝒬^+} ≥ cμ(X(𝐦)), because the balls B(p_R,C₃r^{n−v}) have masses ≤ Cr^{(n−v)δ}.

### (d) 3.4 and Proposition 3.3

1. *Compatible ranges.* By (3.6) the fixed parts a₀,…,a_k have lengths ≥ 6K′ ≥ 6K_\*. A function with a compatible range depends on A and on at most one of the coordinates (y,l),b₁,…,b_k,R. The conditions |y−p_{e₁}| ≥ c₂ and |p_{e_{j+1}}−q_{e_j}| ≥ c₂ involve y and e₁, or two neighbouring letters; two different coordinates are never neighbours, so these conditions have the same property (for u=0 the letter e₁ belongs to a₀).
2. *Recombination.* If (y,l) ∈ 𝖯_A^-, then some path of 𝒬 has this A and this (y,l), so every function and every condition that depends on A and (y,l) has the right value. The same holds for the other coordinates. So the product 𝖯_A^-×∏𝓑_h(A)×𝖯_A^+ consists of paths with the prescribed values. In other words: 𝒬 restricted to a fixed A is a product set. This is correct, and it is exactly what the definition of compatibility is made for.
3. *Projections.* If Y(𝐦),X(𝐦) ≠ ∅, choose (y₁,l₁) and R₁. By admissibility (y;l,𝐦,R₁) and (y₁;l₁,𝐦,R) are in 𝒬 for all (y,l,𝐦) ∈ 𝒬^-, (𝐦,R) ∈ 𝒬^+. Hence Y(𝐦) ⊂ Y_A, X(𝐦) ⊂ X_A, b_h ∈ 𝓑_h(A). Y_A and X_A are Borel sets (finite unions).
4. *Weights.* cτ^{-δ} ≤ #𝓑_h ≤ Cτ^{-δ} by the end of [D3, (4.3)]. So Σ_𝐦r^{(v−u)δ}G ≤ CΣ_Ar^{|A|δ}∏P_h(A)𝖤_AG, and Σ_Ar^{|A|δ} ≤ C.
5. *Linearisation.* (3.9) follows from λ_{gh}O_{gh}=λ_gλ_h|p_h−q_g|^{-2}O_gR_{p_h−q_g}O_h, applied 2k times; each replacement of a base point costs Cr^{6K′}=Cτ. Tr^{v−u}=𝖬, so t_A ≍ 1. The phase is 𝖬⟨ξ,X₁⋯X_k𝗎⟩+O(𝖬τ), and 𝖬τ=𝖬^{-5}.
6. *Cauchy–Schwarz* is applied for fixed (b_h) with the sets Y_A,X_A, which do not depend on (b_h). The functions α_𝐦,β_𝐦 disappear, the last integral is ≥ 0, and Jensen's inequality gives 𝖤_A(J^{1/4}) ≤ 𝒥_A^{1/4}. The average is over ∏𝓑_h(A), not over ∏𝓑_h; so the b_h are independent.
7. *[C, Proposition 3] for the subsets 𝓑_h(A).* The proposition counts elements of Γ; every element is the product of ≤ C words of the given length [D3, (4.3)]. It gives ≤ Cρ^{κ₁}#𝓑_h elements b ∈ 𝓑_h with |‖X_h‖−t| ≤ ρ for τ^{1/6}=𝖬^{-1} ≤ ρ ≤ ρ₀, and for ρ₀ ≤ ρ ≤ 1 the bound is trivial. For the uniform law on 𝓑_h(A) one loses the factor P_h(A)^{-1} ≤ 𝖬^{ε₅/2}. This is (2.1) with ε₅. The points y=q_{a_{h−1}}, x=p_{a_h} and the constant c₂/2 satisfy the hypotheses.
8. *The remaining A.* The A with 𝒥_A<𝖬^{-ε₆}, or P_h(A)<𝖬^{-ε₅/2}, or μ(Y_A)<𝖬^{-ω}, or μ(X_A)<𝖬^{-ω} contribute ≤ C(𝖬^{-ε₆/4}+𝖬^{-ε₅/2}+𝖬^{-ω}), which is ≪ 𝖬^{-c_\*}, c_\*=min(ε₅,ε₆,ω)/8.
9. *Sets.* From P_A⁰(D) ≥ 𝖬^{-ω} one gets a translate with P_A(ξ′+D) ≥ 𝖬^{-ω}, and μ(D₁)=μ(Y_A)P_A(ξ′+D) ≥ 𝖬^{-2ω}. For each 𝐦 the sum over l of ∫1[(y,l) ∈ 𝖣(𝐦)]dμ(y) is ≥ cr^{-uδ}μ(D₁), and the balls with R ∈ 𝖣′(𝐦) cover D₁′. The measures are ≥ c𝖬^{-2ω} ≥ 𝖬^{-3ω} ≥ ϱ_\*^{9ω} ≥ C𝗁₁.
10. *(3.8).* The errors are C(𝖬^{-3/4}+τ+T^{-2}) ≤ Cϱ_\*^{3/4} ≤ ϱ_\*^{1/2}.

The remark after the proof (line 366) is right.

### (e) Section 4

- *(4.1)–(4.3).* (4.2) is (1.2) for γ=e_{i+1}. For (4.3): U_i^x=O_𝐠R_{x_{i′}−q_𝐠}R_{x_{i′}−y_{i′}}U_{i′} and |y_{i′}−q_𝐠| ≤ Cr^{i′−i}, so the two reflections cancel up to Cr^{i′−i}.
- *(4.4)* needs Cϱ_\* ≤ w² and |x_i−y_i| ≥ c₂/3>c₂/5+2w². Both hold.
- *Lemma 4.1.* The exceptional sets are {y_i ∈ 𝖤_{w,w}}, {y_i ∈ 𝖤_{w₀,w₁}} (allowed, as w₁=w₀^A, A<10³) and {y_i ∈ 𝖤_e, e=e_{i+1}}. The third one has measure ≤ Σ_eCr^δμ(𝖤_e) ≤ Cw^{β/10} by Lemma 3.1(a) with i′=i+1. There are ≤ 5N₀+1 times, so *one* set of measure ≤ w^{β/20} serves for all times. For two neighbouring times ‖ẽ‖‖ẽ^{-1}‖ ≤ Cr^{-2}, and Cr^{-2}w ≤ w^{2/3}. On an interval of pure times the errors only add up, since the maps are orthogonal: ≤ CN₀w^{2/5} ≤ w^{1/3}.
- *"The value at y_i is a function of y_i alone."* This is right. For y_i ∉ 𝖤_{w,w} any two L ∈ H_w with y_i ∈ L^{[2w]} are within w^{2/5} of each other. So one may take a fixed measurable choice L(y_i) and dir(L(y_i),y_i). This direction is defined by L(y_i) and y_i, because by the second half of (1.6) L^{[2w]} contains a point with distance ≥ c₂/12>c₁ from y_i. (Here the second half of (1.6) is needed.)
- *Lemma 4.2, case (R).* With ϵ=2w⁶, ς=w one has ϵ₁=C₀ϵ^{1/2}ς^{-1}=Cw², and ϵ ≤ ς.
  - (i), (ii): the five subspaces have the dimensions 3 and p+2, contain 𝐯(y), and depend only on the two left data. (1.7) is for dimensions ≤ p+2, so it applies for every p ≥ 1 (for p ≥ 2 the circles are not p-spheres; the text says this).
  - (iii): dim B=p+4, dir(B,x)=t^⊥ up to Cw², dir(ẽL₀,x) is within 1/9 of t; so it is not contained in dir(B,x) up to ½. Lemma 1.1(c) with j=p+2<d gives a (p+1)-dimensional S₁ which depends on the two left data, on e and on L₀. Here (1.1) is used, with the loss #S·#𝓛_w ≤ Cr^{-d}w^{-ω₁}.
  - The condition (R) is used only for one of the two left data, and only in case (iii).
  - *Cauchy–Schwarz:* |𝓔|² ≤ (𝗆₂⊗𝖭₂)(1)·∫∫(…) ≤ C(w^{ω₁}+w^β) ≤ w^{4ω₁/5}; near pairs by 𝗆₁{y_i ∈ A} ≤ Cμ(A).
- *Case (L)* is the mirror image: two right data, the letter e_i, which is part of the left datum (hence i ≥ 1), and the sum over e_i ∈ S.
- *Finitely many indices.* 𝗁^{-2500} ≤ w^{-ω₁/4} by (3.1), and −1/4+2/5=3/20>1/7. The indices may depend on the data on their side; this is how the lemma is used.
- *The role of (R), (L).* The lemma is false without them; see Section 6 below, example 1.
- *Lemma 4.3.* For fixed l̂, B, 𝐠, L₀: y_j,x_j ∈ B₁^{[Cw]}, B₁=𝐠̃^{-1}B; dir_j(B₁)=dir_i(B) up to Cw, by (4.2); Lemma 1.1(c) with σ=½w^{1/4}, ϵ=Cw^{3/4} and j=p+1<d gives the width Cw^{1/2}. The word 𝐠 is counted with the weight r^{(j−i)δ}, and Σ_𝐠r^{(j−i)δ} ≤ C; so there is no loss from 𝐠. 𝗁^{-2500}w^{-ω₁+β/2} ≤ w^{β/5}. The two applications named after the lemma satisfy r^{-3|i−j|}ϵ ≤ w (1/23−12/1000>1/40).

### (f) Section 7, compared with [D3, §8]

- *7.1.* The source for (H) needs an orientation preserving group without elliptic elements, for every n, and λ₀=s−d ∉ −d/2−½N₀; this holds for non-real s. [D3, Lemma 21] and [D3, 8.2] do not depend on the dimension, nor on the number of letters (they are used for words of length m ≤ n with a constant that depends on N₀).
- *7.2.* [D3, Lemma 22] uses words of 2N₀ letters, r^{2N₀}=T^{-2}, and gives the factor T^{2ε}.
- *7.3.* R₀ has 3N₀ letters; g^{-1}(y) and z\* are within CT^{-3} of q_{R₀}, and |s|T^{-3} ≤ r. *G depends only on (e_{4N₀+1},…,e_n), hence only on R, because v ≤ 4N₀.* Σ_𝐞|(g^{-1})′(y)|^σ ≤ Cr^{-n(δ−σ)} ≤ CT^{7ε}. The formula for |(g^{-1})′(y)| and the expansion of the phase are right; λ_𝐦+Tλ_𝐦² ≤ CT^{-1+6K_S/N₀} ≤ Cr by v−u ≥ N₀−3K_S (F1), since (6K_S+1)/N₀<1. p_R may be replaced by x, since n−u ≥ 3N₀. *Factorisation:* c_𝐞(φ_y) is a product of φ_y(p_{e₁}) and of functions of two neighbouring letters, and 𝐦 is not empty; so each factor belongs to (y,l,𝐦) or to (𝐦,R). *Bounds:* |α_𝐦| ≤ Cr^{-u(δ−σ)} and |β_𝐦| ≤ CF_maxr^{(n−u)σ−(n−v)δ}; the product is CF_maxr^{(v−u)δ}r^{-n(δ−σ)}. The error O(r) is summed with Σ_𝐦r^{(v−u)δ} ≤ C.
- *7.4.* The total loss is T^{2ε+7ε}, and ε=min(ε\*,1/N₀)/20, so F_max ≤ CT^{-11ε}F_max. The number of the sets 𝒬 is bounded. ε(d,α₀) depends only on d and α₀. *Index 2:* Γ⁺ has the same limit set, the same μ, δ and α_j, and the poles for Γ are poles for Γ⁺.
- *7.5.* (7.5) is the second statement of [E, Corollary 1] together with e(Γ)=e(Γ_S) from the proof of [E, Corollary 3]. *q′ ≤ 2p:* ⌊(q′−1)/2⌋ ≤ p−1. *q′=2p+1:* for p=1 [D3, Corollary 2]; for p ≥ 2 and δ ≤ p+½ the remark at the end of [O, 7.2], whose hypotheses are q′=2p+1 ≥ 5, δ ≤ D/2, p−1+η ≤ δ ≤ p+½; for δ ≥ p+½ (7.5) with η₁=½. *q′=2p+2:* for δ ≥ p+½ again (7.5), as ⌊(q−1)/2⌋=p; for δ<p+½<q/2 the group Γ_S satisfies all hypotheses of Section 3 in dimension q, with α_{p−1}(Γ_S) ≥ η measured in S. A distribution on R^D that is supported in R^q may contain normal derivatives; this does no harm, because Section 7 works with C¹-functions on R^D and never restricts f to R^q. All points in the bilinear forms are in R^q. The bound does not depend on D.
- *7.6.* With q=2p+2: ⌊(q−3)/2⌋=p−1 and q/2−1=p, so p−1<δ ≤ p, and Corollary 3 applies with η=δ−p+1 ∈ (0,1].

### (g) Section 8

- *8.1.* The list of what is known is right for the quoted texts: d ≤ 4 and all δ>0; odd d ≥ 5 and δ>(d−3)/2; even d ≥ 6 and δ>d/2−2. The open range is right. The bound "dimension ≥ 2⌈δ⌉+3" is equivalent to Corollary 4. One sentence is wrong (F3).
- *8.2.* The dimensions are right: V,N have dimension ≥ p+1 at two free ends; three mutually linked p-spheres need 3(p+1) ≤ d+1. See F7.
- *8.3.* See F5. (b), (c), (d), (e) are right. In (d) both possibilities are sound; I checked the direct argument in AUDIT-C, §4.5, and it holds for every n and also with orientation reversing elements.
- *8.4.* "New" is right relative to the quoted notes: [O, Corollary 2] is only for odd d; [O, Corollary 3] has δ ≤ p_n/2−1 for even p_n. The descriptions of the papers agree with [D3, 9.4], AUDIT-C and [C, §0]. I made no literature search.
- *8.5.* I compared all sections of my part with the first version of `NOTE-GAP-DIMENSION-FOUR.md` word by word. The list is complete for them: 𝗁₁ and 𝗁, the factors 1/p and 1/(p+1), the exponents 100p/β and 1000d, K ≥ 200/ω in Section 3; only dimensions and β in Section 4; 7.5 and 7.6 in Section 7. "Section 2 is the same" is literally true. The places of the list that concern my part (items 1, 2, 7) are correct, see (b), (e), (f).
- *8.6.* What it says about `check_even.py` is right; I ran the program for d=4,6,8,10.

## 4. Second derivations

### 4.1 Lemma 1.2 and Lemma 4.2

I write v_a=𝐯(a). The following version of Lemma 1.2 has two circles instead of four, and it holds for 1 ≤ l<d and every d.

**Proposition G.** *Let c₁>0, N,N′ ∈ Gr(l,d), x,y,y′ ∈ B₀, |x−y|,|x−y′| ≥ c₁, |y−y′| ≥ ς, d(R_{x−y}N,R_{x−y′}N′) ≤ ϵ and ϵ^{1/2} ≤ cς with a small c. Let N₂=R_{y′−y}N′, and let h₊,h₋ be unit eigenvectors of P_N−P_{N₂} for its largest and its smallest eigenvalue (a fixed choice). Then one of the following holds, with ϵ₁=Cϵ^{1/2}/ς.*
- (A) *dist(v_x,Σ) ≤ ϵ₁ for Σ=F(y,N)+Rv_{y′}, and d(Σ,𝕊(y,x;N)) ≤ Cϵ₁.*
- (B) *The same with N^⊥.*
- (C) *dist(v_x,E) ≤ ϵ₁ for one of the two spaces E=span(v_y,D_yẽ,v_{y′}), ẽ=h₊±h₋.*

*Proof.* Let t=R_{x−y}N, η=J(y−x), η′=J(y′−x), κ=η−η′, κ̂=κ/|κ|. Then |κ|=|y−y′|/(|x−y||x−y′|), and [D3, (1.6)(iii)] with the base point x gives

(G1) |η|²v_y−|η′|²v_{y′}=(|η|²−|η′|²)v_x+D_xκ.

- (A) *Let |P_{t^⊥}κ̂| ≤ ϵ^{1/2}.* By (G1) v_{y′} is within Cϵ^{1/2}|y−y′| of F(x,t)+Rv_y=𝕊(y,x;N). So v_{y′}=f+sv_x+O(ϵ^{1/2}|y−y′|) with f ∈ F(y,N). Pair this with v_y: as 𝔅(f,v_y)=0, |y−y′|²=s|x−y|²+O(ϵ^{1/2}|y−y′|). As ϵ^{1/2} ≤ c|y−y′|, s ≥ c′|y−y′|². Divide by s: v_x is within Cϵ^{1/2}/|y−y′| of Σ. The part of v_x orthogonal to F(y,N) has length ≥ c, and this gives the second claim.
- (B) *Let |P_tκ̂| ≤ ϵ^{1/2}.* The same with N^⊥ and t^⊥=R_{x−y}N^⊥.
- (C) *Let both numbers be >ϵ^{1/2}.* The vector e=R_{x−y}κ̂ is, up to sign, the direction at y of the circle through x,y,y′; so by (1.5) v_x ∈ span(v_y,D_ye,v_{y′}), with a coefficient of D_ye that is ≤ C/ς.
  *Holonomy.* Consider the l-sphere through y′ and x that has the tangent space N′ at y′. In the chart J(·−y) it is an l-sphere with the tangent space N₂ at J(y′−y) and R_{x−y}R_{x−y′}N′ at J(x−y). The tangent spaces of a sphere at two points are exchanged by the reflection in the chord, here R_e. So R_eN₂=R_{x−y}R_{x−y′}N′, and d(R_eN,N₂)=d(R_{x−y}N,R_{x−y′}N′) ≤ ϵ.
  *Spectral form.* Write e=ae₁+be₂ with unit vectors e₁ ∈ N, e₂ ∈ N^⊥, a=|P_tκ̂|, b=|P_{t^⊥}κ̂|, f₁=R_ee₁. As R_e is the identity on N∩e₁^⊥, P_N−P_{R_eN}=e₁e₁^T−f₁f₁^T=:Δ. The eigenvalues of Δ are ±2ab (simple) and 0. Since R_eΔR_e=−Δ, R_e maps a unit eigenvector g₊ for 2ab to an eigenvector ±g₋ for −2ab; hence e=±(g₊∓g₋)/√2. *There is no small denominator, because |g₊∓g₋|=√2.* Now ‖(P_N−P_{N₂})−Δ‖ ≤ ϵ and 2ab ≥ √2ϵ^{1/2}, so by the theorem of Davis and Kahan h_±=±g_±+O(ϵ/(ab))=±g_±+O(ϵ^{1/2}). So e is within Cϵ^{1/2} of the line of h₊+h₋ or of h₊−h₋. ∎

*The exact case ϵ=0, without reflections.* Let P=F(y,N), P′=F(y′,N′). The hypothesis says that every f ∈ P with 𝔅(f,v_x)=0 is f=f′+s(f)v_x with f′ ∈ P′, 𝔅(f′,v_x)=0. If s=0, then P∩P′=P∩v_x^⊥ has dimension l and v_x ∈ (P∩P′)^⊥=F(y,N^⊥)+Rv_{y′}. If s ≠ 0 and dim P∩P′=l, then v_x ∈ P+P′=F(y,N)+Rv_{y′}. If dim P∩P′=l−1, then P=Q⊕Rv_y⊕Ra, P′=Q⊕Rv_{y′}⊕Ra′ with Q=P∩P′, a,a′ ⊥ Q, 𝔅(a,a)=𝔅(a′,a′)=−1, and v_x ∈ span(v_y,v_{y′},a−a′) or span(v_y,v_{y′},a+a′). These are the three cases of Lemma 1.2, with the same subspaces, and two circles.

*Lemma 4.2, condition (R).* Let (l̂,ν),(l̂′,ν̄) be two left data with |y−y′| ≥ w, and let (R̂,ν′) belong to both. Use Proposition G with l=p, ϵ=2w⁶, ς=w; ϵ₁=Cw².
- *Cases (A), (C):* v_x is within Cw² of one of three subspaces of dimension ≤ p+2 which contain v_y and depend only on the two left data. As (y,x) is w-free, (1.7) bounds the measure by Cw^{ω₁}.
- *Case (B):* I replace Lemma 1.1(c) by an argument with 𝔅. Let B=F(y,n^⊥)+Rv_{y′} and let E be the 𝔅-orthogonal space of B, dim E=p. The 𝔅-orthogonal space of 𝕊(x,y;t^⊥) is {α(k)v_x+D_xk: k ∈ t} with a linear function α; so E is within Cw² of this space. Let e=e_{i+1}, L₀ ∈ 𝓛_w with d(L,L₀) ≤ w^{3/4}, L̂=ẽL₀; so x,y ∈ L̂^{[w^{7/10}]}. For h ∈ dir(L̂,x) and k=P_th: 𝔅(D_xh,α(k)v_x+D_xk)=−2|P_th|², and |P_th| ≥ 8/9 for unit vectors h, because dir(L̂,x) is within 1/9 of t. So there is a unit vector e₀ ∈ E with ‖𝔅(·,e₀)|\_{L̂}‖ ≥ c; choose one for which this norm is maximal. Then S₁={ω ∈ L̂: 𝔅(ω,e₀)=0} has dimension p+1 and depends only on B, e and L₀. Since v_x is within Cw² of B and within w^{7/10} of L̂, it is within Cw^{7/10} of S₁. By (1.1) and Lemma 3.1 the measure is ≤ Cr^{-d}w^{-ω₁}w^{7β/10} ≤ w^{ω₁}.

The rest (near pairs, Cauchy–Schwarz) is as in the text. The exponents are the same: |𝓔| ≤ w^{2ω₁/5}. ∎

So Lemma 4.2 is confirmed. The hypothesis d(R_{x−y}n,R_{x−y′}n′) ≤ ϵ is used only in case (C); in the cases (A), (B) only the position of the circle through x,y,y′ matters.

### 4.2 Proposition 3.3

This is a different arrangement: Schatten norm in the place of the two Cauchy–Schwarz steps, and the choice of A before the use of Theorem 2.1. Let α_𝐦,β_𝐦 be admissible functions with Σ_𝐦r^{(v−u)δ}|I_𝐦|>𝖬^{-c_\*}, I_𝐦 the integral in (3.4).

*(1) Product structure.* By item 2 in 3(d), for fixed A the set 𝒬 is a product set in the coordinates (y,l),b₁,…,b_k,R. So under the normalised measure |·| on 𝒬, conditioned on A, the k+2 coordinates are independent, and the b_h are uniformly distributed on 𝓑_h(A).

*(2) One matrix.* For H=X₁⋯X_k let 𝖪: L²(X_A,μ)→L²(Y_A,μ) have the kernel e^{i𝖬⟨ξ(y′),H𝗎(x)⟩}. Then 𝖪\*𝖪 has the kernel ∫_{Y_A}e^{i𝖬⟨ξ,H(𝗎(x₁)−𝗎(x))⟩}dμ, so

 ‖𝖪‖\_{S⁴}⁴=Tr(𝖪\*𝖪)²=μ(Y_A)²μ(X_A)²J_H, J_H=∫∫e^{i𝖬⟨ζ,Hz⟩}dP_A⁰(ζ)dν_A⁰(z) ≥ 0,

and |I_𝐦| ≤ ‖α_𝐦‖₂‖β_𝐦‖₂‖𝖪‖\_{S⁴}+C𝖬^{-5} ≤ μ(Y_A)μ(X_A)J_H^{1/4}+C𝖬^{-5}. This is (3.10) for one 𝐦, and it does not depend on α_𝐦,β_𝐦.

*(3) Choice of A.* Let g(A)=r^{|A|δ}∏_hP_h(A), E_A=𝖤_A|I_𝐦| ≤ 1. Then 𝖬^{-c_\*}<C₁Σ_Ag(A)E_A. Let θ=c𝖬^{-c_\*} with a small c, and let 𝒜₁ be the set of the A with E_A ≥ θ and P_h(A) ≥ θ for all h. As Σ_Ar^{|A|δ} ≤ C, the other A contribute ≤ C(k+1)θ ≤ ½𝖬^{-c_\*}; so Σ_{𝒜₁}g(A) ≥ c′𝖬^{-c_\*}. For A ∈ 𝒜₁: μ(Y_A)μ(X_A) ≥ E_A−C𝖬^{-5} ≥ θ/2 ≥ 𝖬^{-ω}; 𝒥_A ≥ 𝖤_AJ_H ≥ (θ/2)⁴ ≥ 𝖬^{-ε₆}, since 4c_\* ≤ ε₆/2; and [C, Proposition 3] gives (2.1) with the constant CP_h(A)^{-1} ≤ C𝖬^{c_\*}/c ≤ 𝖬^{ε₅}.

*(4) End.* Theorem 2.1 gives for each A ∈ 𝒜₁ an event of probability ≥ 𝖬^{-ω} with sets D,D′, and they are pulled back as in the text. Now r^{(v−u)δ}#𝖥 ≥ c𝖬^{-c_\*−ω}, and the measures of 𝖣(𝐦),𝖣′(𝐦) are ≥ c𝖬^{-c_\*−ω}. All are ≥ 𝖬^{-2ω} ≥ 𝗁₁. ∎

### 4.3 Section 7 without the statement (H)

In AUDIT-C, §4.1, Theorem V of [D3] is deduced from the main estimate without (H). I have checked that this argument works here for every d, with n=7N₀, G a function of (e_{4N₀+1},…,e_n), and the windows of Proposition 3.2. It gives the same ε(d,α₀). So 7.1 to 7.4 are confirmed independently of the external source.

*Setting.* Z=R^d×[0,∞), h(z) the last coordinate, H^{d+1}={h>0}. For γ ≠ 1 γ(z)=p_γ+λ_γ(O_γ⊕1)J(z−q_γ), |γ′(z)|=λ_γ|z−q_γ|^{-2}. Then

(T1) |γz−γz′|²=|γ′(z)||γ′(z′)||z−z′|², h(γz)=|γ′(z)|h(z), |(γη)′(z)|=|γ′(ηz)||η′(z)|.

Let S,ψ_a,w_a=ψ_a∘a be as in [D3, 4.2], now as functions on Z, and Ψ=Σ_aψ_a; Ψ=1 near Λ. On the space ℬ of bounded Lipschitz functions on Z with ‖F‖=max(sup|F|,T^{-1}Lip F) let

(T2) L_sF(z)=Σ_{a∈S}|a′(z)|^sw_a(z)F(az), s ∈ 𝖣_T={δ−1.01ε<Re s<δ+1, |Im s−T|<1}, σ=Re s, ε=ε(d,α₀).

Then L_s^mF(z)=Σ_𝐟|g′(z)|^sW_𝐟(z)F(gz), g=f₁⋯f_m, W_𝐟(z)=∏_iw_{f_i}(f_{i+1}⋯f_mz), and only words 𝐟 contribute.

*Step 1.* For m ≤ 8N₀+2: sup|L_s^mF| ≤ Cr^{m(σ−δ)}sup|F| and T^{-1}Lip(L_s^mF) ≤ Cr^{m(σ−δ)}(sup|F|+r^mT^{-1}Lip F). There are ≤ Cr^{-mδ} words; |g′| ≤ Cr^m on supp W_𝐟; the gradients of log|g′| and of W_𝐟 are bounded there; |s| ≤ 3T.

*Step 2.* Let m=8N₀+1=k₀+n, k₀=N₀+1. *Then sup|L_s^mF| ≤ Cr^{m(σ−δ)}(T^{-ε\*}+r)‖F‖.* Write 𝐟=(𝐣,𝐞), 𝐣 with k₀ letters, 𝐞 with n letters, j=∏𝐣, g=∏𝐞, and fix z.
- (1) |jgz−p_j| ≤ Cr^{k₀}=Cr/T, so F(jgz)=F(p_j)+O(r‖F‖).
- (2) W_𝐟(z)=w_{e_n}(z)∏_{i<m}w_{f_i}(p_{f_{i+1}})+O(r).
- (3) By (T1) |(jg)′(z)|=λ_j|(g^{-1})′(q_j)||z−g^{-1}(q_j)|^{-2}. Let B_j=Λ∩B(q_j,C′r^{k₀}). For y ∈ B_j one may write y for q_j in the second factor (relative error O(r/T)), and q_{R₀}, R₀=e_{4N₀+1}⋯e_n, for g^{-1}(q_j) in the third one (error O(T^{-3})). The s-th powers change by factors 1+O(r).
- (4) Average over y ∈ B_j. These sets have masses ≥ cr^{k₀δ} and bounded overlap. So up to O(r·r^{m(σ−δ)}‖F‖)

 L_s^mF(z)=∫_ΛΣ_{𝐞:(y;𝐞) path}A(y,e₁)|(g^{-1})′(y)|^s∏_{i<n}w_{e_i}(p_{e_{i+1}})·G_z(R₀)dμ(y),

 where |A(y,e₁)| ≤ Cr^{k₀(σ−δ)}sup|F|, G_z=|z−q_{R₀}|^{-2s}w_{e_n}(z), |G_z| ≤ C. If A(y,e₁) ≠ 0, then |y−p_{e₁}| ≥ 4c₂−Cr, so (y;𝐞) is a path.
- (5) This is the main term of I in 7.3, with A(y,e₁) for ϑ(y)φ_y(p_{e₁}) and G_z for G; G_z depends only on R, since v ≤ 4N₀. The computation of 7.3 gives for each 𝒬 the bound Cr^{(k₀+n)(σ−δ)}sup|F|(𝒮(𝒬;u,v)+r). The condition |Im s−T|<1 instead of Im s=T changes the phase only by O(λ_𝐦). Now use Proposition 3.2.

*Step 3.* By Steps 1 and 2 ‖L_s^{8N₀+2}‖ ≤ CT^{(8+2/N₀)·1.01ε}(T^{-ε\*}+2T^{-1/N₀}) ≤ CT^{9ε−20ε} ≤ ½ for T ≥ T₀. So 1−L_s is invertible on ℬ, and the inverse is holomorphic in 𝖣_T.

*Step 4.* For Re s>δ let P_sF(z)=Σ_{γ∈Γ}|γ′(z)|^sF(γz), z ∈ H^{d+1}. As w_a(γz)=ψ_a(aγz), P_s(L_sF)=P_s(ΨF), so

(T3) P_s((1−L_s)F)=P_s((1−Ψ)F)=:Q_sF.

The sum Q_sF(z) is locally finite in z, because γz→Λ and Ψ=1 near Λ. So Q_s is defined for all s, and holomorphic in s.

*Step 5.* The resolvent kernel of H^{d+1} is G_s(ρ)=c_dΓ(s)(2cosh ρ)^{-s}𝐅(s/2,(s+1)/2;s−d/2+1;(cosh ρ)^{-2}), 𝐅=₂F₁/Γ(third parameter); it is holomorphic for Re s>0, ρ>0. Let χ₀ be smooth, 0 on [0,1], 1 on [2,∞), and F_{s,w}(ζ)=χ₀(dist(ζ,w))h(ζ)^{-s}G_s(dist(ζ,w)). As cosh dist(ζ,w)=(|x_ζ−x_w|²+h_ζ²+h_w²)/(2h_ζh_w), F_{s,w} is smooth up to h=0, belongs to ℬ and is holomorphic in s. By (T1) and (T3), for s ∈ 𝖣_T, Re s>δ, z ∉ Γw,

 R(s;z,w)=Σ_γ(1−χ₀(dist(γz,w)))G_s(dist(γz,w))+h(z)^s(Q_s(1−L_s)^{-1}F_{s,w})(z).

The first sum is finite, and the second term is holomorphic in 𝖣_T. The coefficients of the principal part at a pole have smooth kernels; they vanish for z ∉ Γw, hence everywhere. So there is no pole in 𝖣_T for T ≥ T₀(Γ,α₀). For Im s<0 use complex conjugation. ∎

*Remarks.* This proof uses neither (H) nor F_max, nor [D3, Lemmas 21, 22]. With Z=R^D×[0,∞) and all other points in R^q it also gives the case q′=q of Corollary 3; no distribution with normal derivatives occurs.

## 5. Interfaces with the other parts

| Statement | Used in | Result |
|---|---|---|
| Theorem 2.1 | 3.4, with (κ₁,ω,¼), M=𝖬, ν=P_A⁰, P=ν_A⁰ | hypotheses hold; C₀ depends only on Γ |
| (1.1), (1.7), Lemmas 1.1–1.3 | Section 4 | dimensions and widths right for all p ≥ 1 |
| Proposition 3.3 | 5.1 | used as stated; the ranges (u−K_\*,u+K_\*], (v−K_\*,v+K_\*] are compatible with every splitting by (3.6) |
| Lemma 3.1(b) | (5.1) | right |
| Lemma 4.1 | 5.1–5.4, 6.1, 6.2, 6.5 | right; for two levels (b) with the measure w₀^{β/20} |
| Lemma 4.2 with (R) | 5.4 (Step 2), 6.3 (B2), 6.5 (Cases 3.1, 3.2.2) | (4.5) and (R) are checked there; index sets ≤ 𝗁^{-2500}; at the level w₀ the bounds Cw^{1/7−1/16}, Cw^{1/7}, Cw^{1/19} are ≤ w₀⁶ by (3.1) |
| Lemma 4.2 with (L) | 5.4′, 6.4 (B^-), Case 3.2.1 | the same, and i ≥ 1 |
| Lemma 4.3 | 5.7(b), 5.11 | right |
| Proposition 3.2 | 7.3 | right with F1 |

## 6. Attempts to break the statements, and computations

1. *Lemma 4.2 without (R), (L) is false.* Let x,y be points of a round (p+2)-sphere, and n(y),t(x) its normal p-planes. Then R_{x−y}n(y)=t(x) for all x,y (numerically up to 2·10^{-15}). So the p-planes seen from y do not spread, although the pairs may be w-free. (R) and (L) exclude this: a pure neighbouring time forces x,y close to a p-sphere whose tangent, not normal, plane is t. In the same way the tangent planes of a p-sphere show that "w-free" is needed.
2. *Exact examples for Theorem X.* Let Γ be torsion-free and cocompact in Isom(H^{m+1}), m=p or p+1, embedded in Isom(H^{2p+3}). Then δ=m ≤ d/2, Λ=S^m, and α_{p−1}(Γ) ≥ 1. If Δφ=ν(m−ν)φ on Γ\H^{m+1} and ϱ is the distance from H^{m+1}, then (cosh ϱ)^{-ν}φ is a resonant state for s=ν. So there are infinitely many resonances with Re s=m/2, none with a larger real part except finitely many, and i(Γ)=m/2 ≥ ½. This agrees with Theorem X, also at the end point δ=d/2 (m=p+1). In these examples all of Λ lies in one p-sphere (all times pure), or in one (p+1)-sphere.
3. *Groups on two linked p-spheres in S^{2p+1} ⊂ S^{2p+2}* are allowed in Theorem X, and they are the natural test case; three mutually linked p-spheres need d ≥ 3p+2>2p+2. So OBS does not contradict the theorem, for any p ≥ 1.
4. *Recombination in Proposition 3.3 needs compatible ranges:* a condition that couples letters of two different blocks 𝖨_h, 𝖨_{h′} is destroyed by it. No such function is used in 5.1.

*Programs* (folder `checks/gap-even-dimensions-audit-b`, output in `LOG.txt`; floating-point tests are a protection against misprints, not proofs).
- `b_exponents.py`: exact rational arithmetic, p=1,…,40,100,1000, β ∈ {1/9,1/10,1/100,10^{-6}}, k ∈ {1,2,7,1000}, both scales, levels w₁,w₀,w_S: all inequalities of (3.1), (4.4), Lemmas 4.1–4.3, Proposition 3.3 and 7.3; 2016 cases, no failure.
- `b_geometry.py` (d=4,6,8): product formula, (3.3), (3.9) with k=3, (4.2), (4.3), the formula for |(g^{-1})′(y)|, and the phase in 7.3. The identities hold up to rounding, and all error constants are <1.
- `b_reflections.py` (Lemma 1.2; d=4,6,8,10, l=p,p+1, |y−y′| from 10^{-3} to 1, ϵ from 10^{-13}, many borderline angles): dist(v_x,family)·ς/ϵ^{1/2} ≤ 8.
- `b_transversality.py` (Lemma 1.1(c) for j=p+1,p+2, and example 1): constant ≤ 7.
- `b_second_derivation.py` (Proposition G, and case (B) with 𝔅): dist·ς/ϵ^{1/2} is ≤ 4.5 in case (C), with two circles, and ≤ 20 in the cases (A), (B); the distance from S₁ in case (B) is ≤ 6.4 times the error in the data.
- `b_transfer.py`: the identities (T1) and the formula in Step 2(3) of 4.3.
- `checks/gap-even-dimensions/check_even.py` of the author: runs without an error for d=4,6,8,10.

## 7. Limits of this audit

- Sections 1, 2, 5, 6 were read, and their statements were used as given. I checked how they use the statements of my part, but not their proofs.
- The notes that the text uses were used for their statements only. I compared every quotation in my part with its source, and the remarks "audited by …" with the status lines of the notes. The papers that these notes quote were not opened again.
- No explicit constant was computed, and no literature search was made.
- A proof of this length, written by an AI system and checked by AI systems, still needs a human referee.
