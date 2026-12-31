*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-EVEN-DIMENSIONS.md` (Section 5). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, OBS is `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`, all in this folder. The findings F1 to F6 are corrected in the published version (for F6(e) the sentence is added in 5.1, and the clause stays); the proof in Section 6 is now also in the text. sha256 of the original report: cc1e19b4f30744b6bef1f14e6f43571c3c3c586cb1be5bf9106680f6633902a2.*

# Audit C of `NOTE-GAP-EVEN-DIMENSIONS.md`: Section 5 (windows that are not good)

**Object.** The first version of `NOTE-GAP-EVEN-DIMENSIONS.md` (138132 bytes, sha256 3bb30edf…9499e) and of `checks/gap-even-dimensions/check_even.py` (13583 bytes, sha256 8ff5e759…38381). My part is Section 5: 5.1 to 5.7, Lemmas 5.1 to 5.4′, Proposition 5.5, Lemmas 5.6 and 5.7, Proposition 5.8, Lemmas 5.9 to 5.11. `NOTE-GAP-DIMENSION-FOUR.md` was not used. I did not look for reports that had been written for the author.

**Method.** Every lemma was derived again line by line for general p ≥ 1, and read twice more with the aim of finding an error. All exponents were recomputed in exact rational arithmetic with an own script. The two steps that I find most critical, Lemma 5.4 and Lemma 5.6, were derived a second time by a different argument (Sections 4 and 5 below). The statements of Sections 1, 3 and 4 that Section 5 uses were also derived again, as far as they are needed here.

## 1. Verdict

**Part C as a whole: VALID WITH MINOR FIXES.** I found no gap and no wrong step in the argument. The findings F1 to F6 are omitted cases, one constant, one hypothesis that has to be stated more precisely, and wording. All corrected texts are given below; with them the part is complete.

| Statement | Verdict |
|---|---|
| 5.1: measures, (5.1), (5.2), frames, facts (i), (ii), orthogonality of [𝐲] and [𝐑] along the orbit | VALID |
| Lemma 5.1 (a), (b) | VALID |
| Lemma 5.2 | VALID |
| Lemma 5.3 | VALID |
| Lemma 5.4 (Steps 1 to 5) | VALID (second derivation in Section 4; wording: F6(a)) |
| Lemma 5.4′ | VALID WITH MINOR FIXES (F1: the proof is not written; it is supplied in Section 6) |
| 5.4: refined failing paths, the plane N; Proposition 5.5 (a), (b), (c) | VALID |
| Lemma 5.6 | VALID WITH MINOR FIXES (F4: one sentence; second derivation in Section 5) |
| 5.6: Π_i is well defined up to Cw² | VALID WITH MINOR FIXES (F4, second part) |
| Lemma 5.7 (a), (b) | VALID WITH MINOR FIXES (F2: the constant ½) |
| Proposition 5.8 | VALID WITH MINOR FIXES (F5: hypothesis of the "Moreover" sentence) |
| Lemma 5.9 | VALID |
| Lemma 5.10 | VALID WITH MINOR FIXES (F3: the second case is not mentioned in the proof) |
| Lemma 5.11 (a), (b) | VALID |

"VALID" means: I believe the statement and the proof as written, given the statements of Sections 1, 3, 4.

## 2. Findings

None of them is serious. The order is roughly the order of importance.

**F1. Lemma 5.4′: the proof is omitted ("By symmetry").** *Seriousness: minor, a missing step, not an error.* The symmetry is genuine: (5.1), (5.2), (4.2), (4.3) are symmetric under the exchange of left and right, and Lemma 4.2 has the condition (L). But the objects change their type: right tuples ℛ become left tuples with points y^j ∈ Λ, values at y_c become values at x_{c′}, and N becomes P^⊥. The reader has to find out where O_𝐤 and O_𝐥^{-1} stand. The lemma is needed in Proposition 6.2 and in Case 3.2.2. *Corrected text:* the complete mirrored proof is in Section 6. I also checked its formulas numerically for p=1,2,3.

**F2. Lemma 5.7(a) and Lemma 1.1(d): the constant ½.** *Seriousness: trivial.* In the proof of 5.7(a) the planes dir(Σ,y_i) and dir(ẽΣ′,y_i) are orthogonal only up to ½+Cw² (Π_i is defined only up to Cw²), but Lemma 1.1(d) is stated for ½. *Correction:* state Lemma 1.1(d) with ¾ in the place of ½. The proof is the same for every σ<1: if dir(A,y) ⊥ dir(B,y) up to σ, then |P_{dir(B,y)^⊥}a| ≥ (1−σ²)^{1/2} for the unit vectors a of dir(A,y), so s_{p+1} ≥ c(σ)>0. In Proposition 5.8 the planes are orthogonal up to Cw², so there is room.

**F3. Lemma 5.10: the proof treats only "u pure, v free".** *Seriousness: minor.* The second case (u free, v pure) is claimed in the statement but not mentioned in the proof. It is needed in (A^-) of Proposition 6.2. *Text to add:*

> *The second case.* Let u be w-free and v w-pure, let 𝐦 ∈ 𝖥 be outside the exceptional set of Lemma 5.1(b), and let 𝐑 be a long frame of 𝖣′(𝐦). For Σ ∈ 𝒮_w° let 𝖣_Σ be the set of the (y,l) ∈ 𝖣(𝐦) for which there is R ∈ 𝖣′(𝐦) such that the path (y;l,𝐦,R) is not exceptional in Lemma 5.1(b), y_u,x_u ∈ Σ^{[w^{7/2}]}, and 𝗍_v ⊂ dir_u(Σ) up to w^{1/10}. The Σ with m^-(𝖣_Σ) ≤ C₁w^{ω₁} are treated as before. Otherwise let U=dir(Σ,p_𝐦) (note p_𝐦 ∈ Σ^{[2w^{7/2}]}) and G=O_𝐦[𝐑]. By (4.3) G is up to Cr^{v−u} the value at x_u of the p-plane along the orbit with the value [𝐑] at y_v, and this p-plane is 𝗍_v up to 2w^{1/4}. So |P_{U^⊥}g| ≤ 2w^{1/10} and |P_Ug| ≥ ½ for the unit vectors g ∈ G. The chords a of 𝖣_Σ satisfy |P_{U^⊥}a| ≤ Cw^{7/2} and, by (5.2) and (ii), |⟨a,g⟩| ≤ ϱ_\*^{1/2}w^{-1/100}. So they have distance ≤ Cw^{7/2} from the line U ∩ (P_UG)^⊥, and m^-(𝖣_Σ) ≤ Cw^{ω₁} by the first claim of Lemma 5.1(a), a contradiction for C₁>C.

**F4. Lemma 5.6: "the C/T-neighbourhoods do not matter" needs a reason.** *Seriousness: minor, one sentence.* The set in (1.9) contains the condition "(y,x) is w-free", and this is not a condition of the kind covered by the general remark after Lemma 3.1 ("neighbourhoods of subspaces"). *Text to add:* "By (4.4) all pairs in the w²-neighbourhood of (y_i,x_i) are w-free, because i is w-free on 𝓞, and |y_i−x_i| ≥ c₂/3; so the C/T-neighbourhood of the set of our pairs is contained in the set in (1.9)." *Second part:* in 5.6, where Lemma 1.4(b) is combined with Lemma 3.1, only (y_i,x_i) itself is supposed to be w-free. There one should say: "By the proof of Lemma 1.4(b), if one w-free pair of points lies in Σ^{[w^{7/2}]} ∩ Σ′^{[w^{7/2}]} ⊂ L^{[3w^{3/2}]}, then μ(L^{[w/2]})<w^{ω₁}, so all pairs of points of L^{[w/2]} together have measure <w^{2ω₁}." In Proposition 5.5(c) and Lemma 5.11 the text cites (4.4), and this is enough.

**F5. Proposition 5.8, the sentence "Moreover".** *Seriousness: minor, wording.* The hypothesis says only for i ∈ 𝖨 that i is free or pure on 𝒬. But one of the consecutive free times i⁻,i⁺ may lie outside 𝖨, and there "not free on 𝒬" does not mean "pure on 𝒬". In Section 6 all times have been decided, so the applications are correct (I checked (A), (B3) and Case 3.2.2). *Corrected text:* "Moreover, let i⁻<i⁺, i⁺−i⁻ ≥ 2, and suppose that all times between i⁻ and i⁺ are w-pure on 𝒬. If i⁻ ∈ 𝖨 is w-free on 𝒬, then 𝗍_{i⁻+1} ⊂ Π_{i⁻} up to 2w^{1/4}; if i⁺ ∈ 𝖨 is w-free on 𝒬, then 𝗍_{i⁺−1} ⊂ Π_{i⁺} up to 2w^{1/4}." The proof (Lemma 5.7(b), which does not need the other end) is unchanged.

**F6. Cosmetic.** (a) Lemma 5.4: 𝓟°(y\*) depends on y\*,Γ,T,c,v *and on the scale* (K_\*,𝗁,w); it does not depend on 𝒬, on 𝐦 or on the path, and this is what is needed. (b) Lemma 5.1(b): for fixed 𝐦 "measure" means m^-⊗m^+. (c) Lemma 5.6: "at least one half of the remaining pairs (λ′,λ″) are of equal type" holds because for fixed (λ,ϱ̂) the remaining pairs form a product set M×M, M=M_ii ∪ M_iii, and a²+b² ≥ ½(a+b)². (d) Proposition 5.8 should also state that for the free i ∈ 𝖨 there is Σ ∈ 𝒮_w° with y_i,x_i ∈ Σ^{[w⁴]} (this is (5.5)). Section 6 needs w⁴, not w^{7/2}, to conclude that Π̂_i exists; the text says so in (A) of 6.3, but it is used in the same way in (B3) and in Case 2. (e) The failing paths are elements of 𝒬, because 𝒬 is the set of *all* paths with the prescribed values, and Proposition 3.3 says that the failing paths have these values. So everything that is true on 𝒬 is true on the failing paths. It would help to say this once in 5.1; then the clause "and that this is contained in the definition of 𝒬", which stands in Lemma 5.4 and Proposition 5.8 but not in Lemma 5.11, is not needed.

## 3. Record of the first derivation

Only the decisive points and numbers are given.

**5.1.** The path measure is m^-⊗m⁰⊗m^+. (i): the j-th element is bad only if J(y_u^j−p_𝐦) is within 𝗁^{2/β} of an affine (j−1)-plane. This is a neighbourhood of a subspace S₁ of dimension j+1 ≤ p+1, that is, at most a (p−1)-sphere through p_𝐦. So (1.1) gives C𝗁², and 𝗁² is much smaller than 𝗁₁=𝗁^{1/(p+1)}. Hence the hypothesis on (p−1)-spheres is what makes frames well conditioned, and all degenerations (close points, points near a lower-dimensional sphere) are covered by the successive choice. (ii) is the inverse of a triangular matrix. The two p-planes are orthogonal up to C𝗁^{-4p/β}ϱ_\*^{1/2} at x_u, and (4.3) adds Cr^{v−u}.

**Lemma 5.1.** (a) L has dimension p+2, contains 𝐯(p_𝐦), and (y_u,p_𝐦) is w-free by (4.4), since |x_u−p_𝐦| ≤ Cr^{v−u}. So (1.7) applies. (b) Markov: w^{β/21} → w^{β/50} for 𝐦 and for the paths over 𝐦 (1/21−1/50>1/50). A non-exceptional failing path exists, because 𝗁₁²>w^{β/50}. X_u^\* is a function of 𝐦 alone, since v−u ≥ K_\*. The comparison d(L,L^-) ≤ w^{2/5} is made at the point x_u ∉ 𝖤_{w,w} of the chosen path, and it is valid for *all* failing paths over 𝐦. So the claim on [𝐲] holds for all long frames.

**Lemma 5.2.** 2w^{1/4}+2w^{1/4}+ϱ_\*^{1/3} ≤ w^{1/5}. Two orthogonal p-planes in R^{2p+2} exist (2p ≤ 2p+2), so there is no contradiction here, as it should be.

**Lemma 5.3.** Coefficients ≤ C𝗁^{-2p/β}w^{-6/5} on both sides, so ‖P_VP_{O_𝐦W}‖ ≤ Cϱ_\*^{1/2}w^{-4}. Since (p+1)+(p+1)=d, V^⊥ and O_𝐦W are equal up to Cϱ_\*^{1/3}. Then every chord lies in V up to Cϱ_\*^{1/3}; for 𝖣′ one uses O_𝐦b ∈ V^⊥ ≈ O_𝐦W.

**Lemma 5.4.** *Step 1:* the value of the p-plane [𝐑] is t(ℛ) at x_c, n(q_𝐥,ℛ) at y_c, O_𝐥n(q_𝐥,ℛ) at x_u; errors Cϱ_\*^{1/4}𝗁^{-2p/β}. *Step 2:* for fixed 𝐥 the ≤ C𝗁^{-40} planes ℓ_ν depend only on 𝐥, so they are left data at the time c. The measure on 𝖱 is the measure 𝗆₂⊗(m^+)^p of the right data. (R) holds because the times c+1,…,v are pure on 𝒬, hence on the failing paths. *Step 3:* two different (p+1)-planes have at most a p-plane in common, for every p. Quantitatively all p-planes in P and in P′ up to ϵ are within Cϵ^{1/3} of P ∩ f^⊥. Then H𝗁^{15}−H²𝗁^{40} ≤ C is false for H=⌈𝗁^{-16}⌉. *Step 4:* M(𝐦) ≥ 𝗁₁^{2p+3} ≥ 𝗁³, as (2p+3)/(p+1) ≤ 5/2. The exceptional sets of the first kind are bounded *relative to M(𝐦) for every 𝐦*, the others by C𝗁^{15} in total, so the bad 𝐦 have measure ≤ 8C𝗁^{12} ≤ 𝗁⁸. The unknown dependence of 𝖣(𝐦) on 𝐦 is harmless, because (𝐥,𝐳) is fixed and only ℛ, which contains 𝐤, varies; P(𝐳) is then a fixed plane. ½𝗁₁𝗁^{16} ≥ 𝗁^{18}. *Step 5:* (a), (b) as in Lemma 5.3 with 𝗁^{-19p/β}w^{-6/5}. (c) |q_𝐥−Y_c^{\*\*}| ≤ Cr^{K₈} ≤ Cw^{80}, 𝖱₁(q_𝐥) ⊂ 𝖱₂(Y_c^{\*\*}) (c₂/4 → c₂/5, c₂/5 → c₂/6, w⁶/8 → w⁶/6), P ∈ 𝓟_{2,w^{60}}(Y_c^{\*\*}).

**Proposition 5.5.** Refined failing paths: ≥ ½𝗁·𝗁^{18}·𝗁₁ ≥ 𝗁^{21}. In (c) I followed the letters:

| function | letters used in the definition | valid for |
|---|---|---|
| n_i, u free | e_{u+1},…,e_{u+K₈} (through X_u^{\*\*}) and e_{u+1},…,e_i | i ≥ u+K₈ |
| n_i, u pure | e_{c′+1},…,e_{c′+K₈} and e_{c′+1},…,e_i | i ≥ c′+K₈ |
| t_i, v free | e_{v−K₈+1},…,e_v and e_{i+1},…,e_v | i ≤ v−K₈ |
| t_i, v pure | e_{c−K₈+1},…,e_c and e_{i+1},…,e_c | i ≤ c−K₈ |

So n_i is a function of the left data and t_i of the right data exactly in the stated ranges. (1.10) holds, since 𝗁^{18} is larger than 𝗁^{100}. Errors: C(w^{30}+r^{K₈}) ≤ w^{25}.

**Lemma 5.6.** Hölder: 𝗁^{180}·𝗁^{300} → 𝗁^{481}. Removed: C𝗁^{-600}(w^β+w^{ω₁}), negligible by (1.8). Equal types: 𝗁^{482}. Fixing λ,λ′: 𝗁^{783}. Division by the 𝗁^{-300} pairs of indices: 𝗁^{1083} ≥ 𝗁^{2000}. Then Σ is strongly heavy *by definition* (1.9), because λ″ gives the w-free pairs (y″,x) in Σ. *Why N or N^⊥ and nothing else:* the relation is R_eN=N₂ with e parallel to z−z₂. If N₂=N, then N is invariant under the reflection R_e, so e ∈ N or e ∈ N^⊥, in every dimension. If N₂≠N, then e lies on one of four lines that depend only on N,N₂, and x lies on one of four circles through y. For p ≥ 2 there is no third possibility.

**Lemma 5.7.** (a) If two (p+1)-spheres have orthogonal directions at a common point, their subspaces have an intersection of dimension (p+3)+(p+3)−(2p+4)=2, that is, at most two points in common. So the paths have measure ≤ C𝗁^{-4000}w^{3β}. (b) is Lemma 4.3 with |i−j|=1.

**Proposition 5.8.** The type cannot change across a gap, since a p-plane with p ≥ 1 is not contained in N and in N^⊥ up to 3w^{1/4}. It cannot change between i and i+1 by Lemma 5.7(a).

**Lemma 5.9.** w^{β/(100p)}<w^{ω₁} is used and true. 3−6/5−1/100>3/2. For fixed 𝐦 the set 𝓣(𝐦) is fixed, so it may depend on 𝐦.

**Lemma 5.10.** P_UG has dimension p in U of dimension p+1, so the chords are near a line, and Lemma 5.1(a) applies (an affine line lies in an affine p-plane).

**Lemma 5.11.** ϱ_\*^{1/11} ≤ w⁸; 1/23−12/1000>1/40. Y_v^\* is a function of the left datum and of 𝐦 alone, X_u^\* of the right datum and of 𝐦 alone.

**Internal cross-checks (independent of the proofs).** If c′ exists, then Lemma 5.10 follows from 5.9 and 5.5(b): Π_v=N and 𝗍_u ⊥ N. If Π_v exists, 5.11(a) agrees with 5.9 and 5.7(b): Π_v=N ⊃ 𝗍_{v+1}. The same at u with N^⊥. All signs (N or N^⊥) are consistent.

## 4. Second derivation of Lemma 5.4

The first part, (a) and (b), needs no finite sets of planes. The idea: *p+2 independent chords of 𝖣(𝐦) would determine [𝐑], because their orthogonal complement in R^{2p+2} is a p-plane; so [𝐑], seen from y_c, would be a function of the left data, and this contradicts Lemma 4.2 directly.*

**(α) Proof of (a), (b).** For 𝐥 and 𝐳=(z⁰,…,z^{p+2}), z^j=(y^j,l^j), let a_j=a_λ for λ=(z^j,z⁰), 1 ≤ j ≤ p+2. Call 𝐳 independent, if dist(a_j,span(a₁,…,a_{j−1})) ≥ s_j with s_j=𝗁^{2/β} for j ≤ p, s_{p+1}=w^{5/4}, s_{p+2}=ϱ_\*^{1/6}. Then n(𝐥,𝐳):=(O_𝐥^{-1}span(a₁,…,a_{p+2}))^⊥ ∈ Gr(p,d), since d−(p+2)=p. Let 𝐦=𝐥𝐤 ∈ 𝖥, z^j ∈ 𝖣(𝐦), R^j ∈ 𝖣′(𝐦), ℛ=(𝐤;R⁰,…,R^p) ∈ 𝖱. By (5.4) and (ii)

 ‖P_{n(q_𝐥,ℛ)}P_{n(𝐥,𝐳)^⊥}‖ ≤ Cϱ_\*^{1/5}𝗁^{-2p/β}w^{-5/4}ϱ_\*^{-1/6} ≤ ϱ_\*^{1/40} ≤ w⁷,

and since both are p-planes, d(n(q_𝐥,ℛ),n(𝐥,𝐳)) ≤ w⁷. As |y_c−q_𝐥| ≤ Cϱ_\*^{1/4}, d(R_{x_c−y_c}n(𝐥,𝐳),t(ℛ)) ≤ w⁶ for the path (y⁰;l⁰,𝐦,R⁰). This is (4.5) at the time i=c for the left data (l̂,ν), l̂=(y⁰;l⁰,𝐥), ν=(z¹,…,z^{p+2}) with the measure (m^-)^{p+2}, and the right data ((𝐤,R⁰),(R¹,…,R^p)). (R) holds outside a set of measure ≤ w^{β/60} as in Step 2. By Lemma 4.2, without any index, the set of all these (𝐦,𝐳,𝐑) with independent 𝐳 and ℛ ∈ 𝖱 has measure ≤ 2w^{2ω₁/5}.

For 𝐦 ∈ 𝖥 let M′(𝐦)=m^-(𝖣(𝐦))^{p+3}m^+(𝖣′(𝐦))^{p+1} ≥ 𝗁₁^{2p+4} ≥ 𝗁³. So for 𝐦 outside a set of m⁰-measure ≤ w^{ω₁/4} the part over 𝐦 is ≤ w^{ω₁/8}M′(𝐦) (2/5−1/8>1/4). The configurations with ℛ ∉ 𝖱 or with one of the first p+1 conditions violated have measure ≤ C(𝗁+w^{ω₁}𝗁^{-1})M′(𝐦) by (i) and Lemma 5.1(a). Hence there are z⁰,…,z^{p+1} which satisfy the first p+1 conditions, such that with V=V(𝐦):=span(a₁,…,a_{p+1})

 dist(a_λ,V) ≤ ϱ_\*^{1/6}, λ=((y,l),z⁰), *for all (y,l) ∈ 𝖣(𝐦) outside a set of measure ≤ 4w^{ω₁/8}m^-(𝖣(𝐦)),*

and more than two thirds of the tuples (z⁰,…,z^{p+1}) in 𝖣(𝐦)^{p+2} have these properties. This is (a), with S^-=F(p_𝐦,V)+R𝐯(y_u⁰), and even for almost all of 𝖣(𝐦) in the place of 𝗁^{18}. By (5.2), (ii) and |a_λ−a| ≤ Cϱ_\*^{1/4}, |P_VO_𝐦b| ≤ Cϱ_\*^{1/4}𝗁^{-2p/β}w^{-5/4} for all chords b of 𝖣′(𝐦); this and (ii) give (b).

**(β) Proof of (c), with pairs instead of the Bonferroni inequality.** Fix y\* and 𝖱₂(y\*) as in Step 3. For ℛ,ℛ′ ∈ 𝖱₂(y\*) with d(n(y\*,ℛ),n(y\*,ℛ′))>w⁶/8 let f be a unit vector of n(y\*,ℛ′) with maximal |P_{n(y\*,ℛ)^⊥}f|, and W(ℛ,ℛ′)=n(y\*,ℛ)+Rf ∈ Gr(p+1,d). (*This is the reason why two spreading p-planes determine a (p+1)-plane that contains them, for every p.*) If both p-planes are contained in P ∈ Gr(p+1,d) up to w^{60}, then d(W(ℛ,ℛ′),P) ≤ Cw^{54}. Call P rich, if m{ℛ ∈ 𝖱₂(y\*): n(y\*,ℛ) ⊂ P up to w^{60}} ≥ 𝗁^{15}. By the definition of 𝖱₂(y\*) the pairs that belong to a rich P have (m⊗m)-measure ≥ 𝗁^{15}(𝗁^{15}−𝗁^{40}) ≥ 𝗁^{31}. For rich planes with mutual distances ≥ w^{53} these sets of pairs are disjoint. So there are ≤ C𝗁^{-31} ≤ 𝗁^{-32} such planes; let 𝓟°(y\*) be a maximal set of them. By the Fubini argument of Step 4 (for fixed (𝐥,z⁰,…,z^{p+1}) the occurring ℛ ∈ 𝖱₁(q_𝐥) have measure ≥ 𝗁^{15}, except for configurations of total measure ≤ C𝗁^{15}), for all 𝐦 outside a set of measure ≤ 𝗁⁸ we can choose z⁰,…,z^{p+1} in (α) such that in addition O_𝐥^{-1}V^⊥ is rich at Y_c^{\*\*}. This gives (c), since O_𝐥^{-1}V(𝐦)^⊥ is the value at y_c up to Cr^{c−u}. The excluded 𝐦 have measure ≤ w^{ω₁/4}+𝗁⁸, so m⁰(𝖥₁) ≥ 𝗁/2.

The result is Lemma 5.4 with ≤ 𝗁^{-32} instead of ≤ 𝗁^{-16} planes, and with 𝖣₁(𝐦) almost equal to 𝖣(𝐦). Both versions are sufficient for everything that follows (5.5(c) needs ≤ 𝗁^{-150} indices). The two proofs have only facts (i), (ii), Step 1, the spreading by Lemma 4.2 and Fubini's theorem in common.

*Lemma 4.2 itself, seen from y.* Apply J(·−y): spheres through y become affine planes. For fixed left data the point X=J(x−y) lies on Y′+n, on Y′+n^⊥, or on one of four lines, Y′=J(y′−y). In the first and in the third case x is near one p-sphere or circle through y, which is not heavy, since (y,x) is free. In the second case the gap sphere becomes nearly an affine p-plane with a direction near n (condition (R)), and it meets Y′+n^⊥ in one point. So x is confined to few sets of small measure. This is right for every p.

## 5. Second derivation of Lemma 5.6 (pairs and finiteness instead of triples)

Notation of the text. Suppose |𝓔|>𝗁^{60}. By Cauchy–Schwarz the (λ,λ′;ϱ̂) with (λ,ϱ̂),(λ′,ϱ̂) ∈ 𝓔 have measure ≥ 𝗁^{120}/(C𝗁^{-150}) ≥ 𝗁^{271}. The part with |y−y′|<w and the part in case (i) of Lemma 1.2 are ≤ C𝗁^{-450}(w^β+w^{ω₁}). So there are one type, say (ii), and one λ such that the set 𝒯 of the (λ′,ϱ̂) of this type relative to λ has measure ≥ 𝗁^{422}. Let y=y_i(λ), N=n(λ) (N=n(λ)^⊥ for type (iii); the dimension is p+1 in both cases), and Σ(y′)=F(y,N)+R𝐯(y′). For (λ′,ϱ̂) ∈ 𝒯: x ∈ Σ(y′)^{[ϵ₁]} and d(Σ(y′),𝕊(y,x;N)) ≤ C₀ϵ₁, ϵ₁=2C₀w^{23/2}.

Let 𝒯(λ′)={ϱ̂: (λ′,ϱ̂) ∈ 𝒯} and 𝒢={λ′: |𝒯(λ′)| ≥ 𝗁^{573}}. The λ′ ∉ 𝒢 contribute ≤ C𝗁^{423} ≤ ½𝗁^{422}. For λ′ ∈ 𝒢 the set A(λ′)={x: |x−y| ≥ c₂/5, (y,x) w-free, x ∈ Σ(y′)^{[2ϵ₁]}} has μ-measure ≥ 𝗁^{724} (Lemma 3.1(b), ≤ 𝗁^{-150} indices, (4.4)). Let s=w^{41/4}. If d(Σ(y₁′),Σ(y₂′)) ≥ s, then y and A(λ₁′) ∩ A(λ₂′) lie in L^{[6ϵ₁/s]} ⊂ L^{[w/2]} for some L ∈ Gr(p+2,d+2), as 23/2−41/4=5/4>1. So by (1.7) μ(A(λ₁′) ∩ A(λ₂′))<w^{ω₁} ≤ 𝗁^{10⁴}. *Hence a set of spheres Σ(y′), λ′ ∈ 𝒢, with mutual distances ≥ s has at most 2𝗁^{-724} elements.* Take a maximal one. By the pigeonhole principle it contains a sphere Σ_\* such that the (λ′,ϱ̂) ∈ 𝒯 with d(Σ(y′),Σ_\*) ≤ s have measure ≥ ½𝗁^{422}·½𝗁^{724} ≥ 𝗁^{1147}. For these y′,x ∈ Σ_\*^{[w^{10}]}, and (y′,x) is a w-free pair, since (λ′,ϱ̂) ∈ 𝓔. So the measure in (1.9) is ≥ c𝗁^{1147+300} ≥ 𝗁^{2000}, and Σ_\* ∈ 𝒮_w. But d(Σ_\*,𝕊(y,x;N)) ≤ s+C₀ϵ₁ ≤ w⁹ and (λ,ϱ̂) ∈ 𝓔, a contradiction. ∎

This uses neither triples nor the comparison of the types of two left data.

## 6. The proof of Lemma 5.4′ (repair of F1, complete)

Write 𝐦=𝐥𝐤, 𝐥=(e_{u+1},…,e_{c′}), 𝐤=(e_{c′+1},…,e_v). Let 𝖫 be the set of all 𝓛=((y⁰,l⁰),…,(y^p,l^p);𝐥), where the (y^j,l^j𝐥) satisfy the conditions in the definition of a path, and where the vectors a_j^𝓛=J((l^j)^{-1}(y^j)−p_𝐥)−J((l⁰)^{-1}(y⁰)−p_𝐥), 1 ≤ j ≤ p, satisfy dist(a_j^𝓛,span(a₁^𝓛,…,a_{j−1}^𝓛)) ≥ 2𝗁^{2/β}. Let m′=(m^-)^{p+1}⊗r^{(c′−u)δ}#, m′(𝖫) ≤ C, and

 y_{c′}(𝓛)=(l⁰𝐥)^{-1}(y⁰), t(𝓛)=O_𝐥^{-1}span(a₁^𝓛,…,a_p^𝓛), n(x\*,𝓛)=R_{y_{c′}(𝓛)−x\*}t(𝓛) if |y_{c′}(𝓛)−x\*| ≥ c₂/6.

For λ=(R,R̄) let b_λ=J(p_R−q_𝐤)−J(p_{R̄}−q_𝐤). As |p_𝐥−p_𝐦|,|q_𝐤−q_𝐦| ≤ Cϱ_\*^{1/4}, the tuple 𝐲=((y^j,l^j))\_j of 𝓛 ∈ 𝖫 is a long frame if all (y^j,l^j) ∈ 𝖣(𝐦), and [𝐲] is span(a_j^𝓛) up to Cϱ_\*^{1/4}𝗁^{-2p/β}.

*Step 1′. If R,R̄ ∈ 𝖣′(𝐦), (y^j,l^j) ∈ 𝖣(𝐦), 𝐦=𝐥𝐤 ∈ 𝖥, 𝓛 ∈ 𝖫, then |P_{n(p_𝐤,𝓛)}O_𝐤b_λ| ≤ ϱ_\*^{1/5}.* The p-plane along the orbit with the value [𝐲] at x_u has at y_{c′} the value t(𝓛) (by (4.3) for u<c′), at x_{c′} the value n(p_𝐤,𝓛) (as |x_{c′}−p_𝐤| ≤ Cr^{v−c′}), and at y_v the value O_𝐤^{-1}n(p_𝐤,𝓛) (by (4.3) for c′<v), all up to Cϱ_\*^{1/4}𝗁^{-2p/β}. The last value is O_𝐦^{-1}[𝐲] up to Cr^{v−u}. Use (5.2), (ii) and |b_λ−b(R,R̄)| ≤ Cϱ_\*^{1/4}.

*Step 2′. The p-planes n(p_𝐤,𝓛) spread.* The set of the (y⁰;l⁰,𝐥𝐤,R;(y^j,l^j)\_{1≤j≤p}) with 𝐦 ∈ 𝖥, all components in 𝖣(𝐦) and 𝖣′(𝐦), 𝓛 ∈ 𝖫, and m′{𝓛′ ∈ 𝖫: |y_{c′}(𝓛′)−p_𝐤| ≥ c₂/6, d(n(p_𝐤,𝓛′),n(p_𝐤,𝓛)) ≤ w⁶/6} ≥ 𝗁^{40} has measure ≤ 2w^{ω₁/7}. For given 𝐤 let (ℓ_ν) be a maximal set as in Step 2; it has ≤ C𝗁^{-40} elements and depends only on 𝐤. Apply Lemma 4.2 at i=c′ ≥ 1 with the left data (l̂,(y^j,l^j)\_{j≥1}), l̂=(y⁰;l⁰,𝐥), n=t(𝓛), and the right data (R̂,ν), R̂=(𝐤,R), t=ℓ_ν. As |x_{c′}−p_𝐤| ≤ Cϱ_\*^{1/4}, d(R_{x_{c′}−y_{c′}}t(𝓛),ℓ_ν) ≤ w⁶. (L) holds: by Lemma 5.1(b) [𝐲] is 𝗍_u up to 2w^{1/4} outside a set of measure ≤ w^{β/60}, and 𝗍_u=𝗍_{c′−1} up to w^{1/3}, since u,…,c′−1 are w-pure.

*Step 3′.* Step 3 of the text with (𝖫,m′,x\*) in the place of (𝖱,m,y\*) gives sets 𝓟′\_{j,ϵ}(x\*) and maximal subsets 𝓟′°\_{j,ϵ}(x\*) with ≤ 𝗁^{-16} elements.

*Step 4′.* For 𝐳′=(R⁰,…,R^p,R′) let b_j=b_λ, λ=(R^j,R⁰), and b′=b_λ, λ=(R′,R⁰), independent as in Step 4, and P(𝐳′)=(O_𝐤span(b₁,…,b_p,b′))^⊥ ∈ Gr(p+1,d). By Step 1′ and (ii) n(p_𝐤,𝓛) ⊂ P(𝐳′) up to ϱ_\*^{1/6}. Consider the configurations (𝐦;(y^j,l^j)\_{0≤j≤p};𝐳′) with the measure m⁰⊗(m^-)^{p+1}⊗(m^+)^{p+2}. For fixed (𝐤,𝐳′) the plane P(𝐳′) is fixed and 𝓛, which contains 𝐥, varies. So the counting of Step 4 is the same (v is free, so Lemma 5.1(a) applies to b′) and gives 𝖥₁, and for 𝐦 ∈ 𝖥₁ elements R⁰,…,R^p, a plane P ∈ 𝓟′°\_{1,ϵ}(p_𝐤), ϵ=ϱ_\*^{1/6}, and 𝖣₁′(𝐦) ⊂ 𝖣′(𝐦), m^+(𝖣₁′(𝐦)) ≥ 𝗁^{18}, with d(P(𝐳′),P) ≤ ϱ_\*^{1/9} for R′ ∈ 𝖣₁′(𝐦). Let W(𝐦)=O_𝐤^{-1}P^⊥ and S^+(𝐦)=F(q_𝐦,W)+R𝐯(p_{R⁰}).

*Step 5′.* (a) b′ ∈ O_𝐤^{-1}P(𝐳′)^⊥ is within Cϱ_\*^{1/9} of W. (b) p+1 chords of 𝖣₁′(𝐦) span W up to Cϱ_\*^{1/9}w^{-2}, so by (5.2) |P_{O_𝐦W}a| ≤ Cϱ_\*^{1/9}w^{-4} for all chords a of 𝖣(𝐦); use (ii). (c) The (p+1)-plane with the value W at y_v has at x_{c′} the value O_𝐤W=P^⊥ up to Cr^{v−c′}. As |p_𝐤−X_{c′}^{\*\*}| ≤ Cr^{K₈} ≤ Cw^{80}, P is within w^{40} of 𝓟′°\_{2,w^{60}}(X_{c′}^{\*\*}). Put 𝓟°′(x\*)={P^⊥: P ∈ 𝓟′°\_{2,w^{60}}(x\*)}. ∎

## 7. The critical points

(a) *Frames:* see 5.1 above. A frame is well conditioned if no point falls into the C𝗁^{2/β}-neighbourhood of the sphere of dimension ≤ p−1 through the earlier points and p_𝐦. This is where (1.1) for dim S₁ ≤ p+1 is used, and it is sufficient. (b) *Lemma 5.1:* L^±(𝐦), [𝐲], [𝐑], X_u^\*, Y_v^\* are functions of 𝐦 and of the frame only; p_𝐦 may be replaced by x_u, X_u^\*, X_u^{\*\*}, p_𝐥, since all differences are ≤ Cϱ_\*^{1/4} or ≤ Cw^{80}. (c), (d) The dimension counts are right. (e) Steps 1 to 5 are right; 𝓟°(y\*) does not depend on the path or on 𝐦; Lemma 5.4′ is really symmetric (Section 6). (f) See the table in Section 3. (g) No third possibility for p ≥ 2; the powers of 𝗁 are right; Σ is strongly heavy by definition. (h) Right, with F2, F3, F5. (i) See Section 8.

*8.5:* Items 1 and 2, as far as Section 5 uses them: Lemma 1.1(d) gives dimension 2 for every p; (1.7) for dim L ≤ p+2 covers the circles in Lemma 5.6; the constants 𝗁₁ and 𝗁=𝗁₁^{p+1} are used consistently. Items 3, 4, 5: the replacement of one chord by a frame, of (𝐤,R,R̄) by (𝐤;R⁰,…,R^p), and of pairs by (p+2)-tuples is complete. I found no place in Section 5 where a step is only described as "as in" the text for d=4. I did not have the list of the two clarifications that 8.5 mentions, and it is not needed for Section 5.

## 8. Configurations for p=2 and numerical tests

*Numerical tests are no proof; they only protect against errors of sign, order and dimension.* Programs: `checks/gap-even-dimensions-audit-c`.

1. **Exponents** (`exps.py`, `exps_second.py`, exact rational arithmetic, p=1,…,39 and some large p, β=1/9, 10^{-3}, 10^{-8}, both ends of the range of w): no violation of the inequalities between exponents that are used in Section 5 and in the second derivations above.
2. **Identities** (`exact_ids.py`, exact rational arithmetic, d=4,6,8): (1.2), (1.5), [D3, (1.6)(iii)], the formula for D_𝗓a, the subspace S₁ in (i) and its dimension, the transport in (4.3), and the exact cases of Lemma 1.2 with l=p+1. All true.
3. **Linked spheres** (`group_model.py`, 90 digits, p=1,2). Free product of a group with limit set in a p-sphere C and a group with limit set in a (p+1)-sphere Σ, C and Σ orthogonally linked in S^{2p+2} (for p=2: S² and S³ in S⁶). With u in a Σ-block and v in a C-block this is a window *without* cancellation. The conclusions of Section 5 are seen: the chords of 𝖣(𝐦) span exactly p+1 dimensions, O_𝐦[𝐑] ⊂ V^⊥, dir(Σ)=N^⊥ at the free times before c (type N, and Π_u=N^⊥ as in Lemma 5.9), dir(C) ⊂ N at the pure times.
4. **Other positions** (`other_models.py`, p=2; `linked_criterion.py`, exact, p=1,2,3). In a window as in 3, Lemma 5.4(b), read at the last free time c, says R_{x−y}T_xC ⊥ T_yΣ for the occurring pairs y=y_c ∈ Σ, x=x_c ∈ C. For varying x these p-planes span T_y of the (p+1)-sphere through C and y. So we need: this tangent plane is orthogonal to T_yΣ for all y in a set Λ₁ that spans Σ. *This holds only if C and Σ are orthogonally linked.* Proof: let A,B ⊂ R^{d+2} be the subspaces of C and Σ, dim A=p+2, dim B=p+3, and M: A → B the 𝔅-orthogonal projection. The condition says M(A ∩ 𝐯(y)^⊥) ⊂ R𝐯(y) for y ∈ Λ₁. If rank M ≥ 2, the left side is ≠ 0, so 𝐯(y) ∈ M(A) for all y ∈ Λ₁, and B ⊂ M(A), which is impossible as dim A<dim B. As dim(A ∩ B) ≥ 1, M has rank 1 and image A ∩ B=Rω. If ω were null, ω ⊥ A would follow, impossible. If ω were spacelike, A ∩ ω^⊥ and B ∩ ω^⊥ would be orthogonal and would both contain timelike vectors, impossible. So ω is timelike, and this is the linked position. ∎ Hence Lemma 5.4 *predicts* that windows between S² and S³ in every other position are good. The numbers agree: if S² and S³ meet orthogonally in two points, or in a circle, ‖P_VP_{O_𝐦[𝐑]}‖ is 0.7 to 1, and in the linked case 10^{-10}.
5. **Spreading** (`spread_model.py`, p=1,2,3). Seen from a point y\* at distance s from C, the planes n(y\*,ℛ) lie in one (p+1)-plane P, their spread is of the order s, and P is determined up to (error)/(spread). For s below the error P is lost. This is why Lemma 5.4 needs a *free* time c and errors that are small against w⁶; the text has both.
6. **Mirror image** (`mirror_model.py`, p=1,2,3): the formulas of Section 6 are confirmed.
7. **Product sets.** Let R_{x−y}N(y)=N′(x) hold exactly for all (y,x) in a product set Y×X, N,N′ (p+1)-planes, and let X not be contained in the union of four circles and a finite set. Fix y and send it to ∞ by J(·−y); N=N(y). By Lemma 1.2 (with ϵ=0) for every other y′ ∈ Y the image of X lies in (Y′+N) ∪ (Y′+N^⊥). If three points of X lie in Y′+N, then for every y″ two of them lie in Y″+N, so all Y″ lie in the affine (p+1)-plane P₀=Y′+N; and then X ⊂ P₀, because the sets Y″+N^⊥, Y″ ∈ P₀, are disjoint. The same with N^⊥. So Y ∪ X lies in one (p+1)-sphere. A set like S²×S² ⊂ R³×R³ is therefore no example against Lemma 5.6.
8. The author's script `check_even.py` runs without a failure for d=4,6,8.

I found no configuration that contradicts a statement of Section 5.

## 9. Interface

*Used from other sections, with hypotheses checked at the place of use:* (1.1), (1.7); Lemma 1.1(a)–(d) (with F2); Lemma 1.2 with l=p+1, ς=w, ϵ=4w^{25}; Lemma 1.3(b); Lemma 1.4; Lemma 1.5(a) with ϵ=w^{60} and ϵ=ϱ_\*^{1/11}, both ≤ w⁸; (3.1); (3.3); Lemma 3.1; Proposition 3.3 (the orthogonality holds for *all* elements of 𝖣(𝐦),𝖣′(𝐦), and the failing paths are elements of 𝒬, so u, v, c, c′ are free or pure on them as on 𝒬); (4.2)–(4.4); Lemma 4.1; Lemma 4.2 with ≤ 𝗁^{-2500} indices; Lemma 4.3 with |i−j|=1, ϵ=w^{7/2} and with |i−j| ≤ 4K₈, ϵ=ϱ_\*^{1/23}. The only formulas from outside the text in Section 5 are [D3, (1.6)(iii)] and, through Section 1, the other formulas of [D3, 1.1]; (1.6)(iii) is quoted correctly and holds in every dimension. No constant is used before it is chosen; the constants C depend on Γ and on the numbers of 3.1 only.

*Use of Section 5 in Section 6:* I compared every citation. Lemma 5.2 in (B0), (B1), Case 1; Lemma 5.10 in (A); 5.5(b), (c) in (B2) and Proposition 6.2, with i₀ in the range of n_{i₀} or t_{i₀}; 5.8 in (A), (B3), Cases 2 and 3.2.2; 5.9 in Case 2 and (x1); 5.11 in Case 3.1 and (x2). The statements are used as they are stated, with the correction F5 and the addition F6(d).

## 10. What was not checked

Sections 0, 2, 6, 7, 8 were read only as far as they are connected with Section 5. The truth of [C, Lemma 1], which gives (1.1), was taken as given. Everything here is conditional on Proposition 3.3 and on Lemmas 4.1 to 4.3; I followed the proofs of these three lemmas, but they belong to another part.
