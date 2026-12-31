*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-DIMENSION-THREE.md`; [E] is `NOTE-EVEN-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. The findings are carried out in the note; F5 to F7 are carried out in this form or an equivalent one. sha256 of the original report: 7ff18fe69070072d7632b4812e1f7d7caa62fdf77f25e7ad1d99aac049db2d4f.*

# Audit B of `NOTE-GAP-DIMENSION-THREE.md`: Sections 4 and 5

30 December 2026.

Object: the first version of the note, sha256 bd7ac01e…935b740 (checked), lines 326–510: the constants in 4.1, words and paths, Lemmas 14 and 15, classes, 4.5, Proposition 16 (the deduction from Propositions 19 and 20), Lemma 17, (5.2), (5.4), Proposition 18.

Taken as given (audit A): Sections 1–3. I checked every use of them in my part for hypotheses and constants. Not mine (audit C): the proofs of Propositions 19 and 20 and Sections 0, 8, 9. I read Sections 6 and 7 to see how they use my part.

## 1. Verdict

**The part as a whole: VALID WITH MINOR FIXES.** There is no gap. The fixes are editorial (one missing "h ≥ 0" in 4.2, a few missing half-sentences). No statement of a lemma or proposition, no constant and no step of a proof has to be changed.

| Item | Verdict | Findings |
|---|---|---|
| 4.1, the constants | VALID | – |
| 4.2, words, (4.1)–(4.3) | VALID WITH MINOR FIXES | F1 |
| 4.3, paths, (4.4) | VALID | – |
| **Lemma 14** | VALID | – |
| 4.4, heavy subspaces, bits, classes | VALID | F2 |
| **Lemma 15**, (N1) and (N2) | VALID | F3 |
| 4.5, product form, (4.5), (4.6) | VALID WITH MINOR FIXES | F4, F5 |
| **Proposition 16** | VALID, as a deduction from Lemma 15, (4.6) and Propositions 19, 20 | – |
| **Lemma 17** | VALID | – |
| (5.2), (5.4) | VALID | – |
| **Proposition 18** | VALID (text proof checked line by line; second proof in Section 8 below) | F3, F6, F7 |

I read the part four times line by line and re-derived every formula and every inequality. My opinion was fixed in writing before I looked for corrections of the author; there were none when I looked. I did not look at other reports.

## 2. Findings

None of them affects the validity of a lemma or proposition.

**F1** (4.2, line 339 and (4.1); trivial). "0 ≤ ψ_a" is false for some admissible h: h is prescribed only for t ≥ ½, and Φ takes all values between 0 and ½ near the edge of the covered region. Positivity is not used later. *Corrected text:* "with h∈C^∞(R), h ≥ 0, bounded with all derivatives, h(t)=1/t for t ≥ ½".

**F2** (1.2, line 39, used in 4.4, line 370; trivial). "The sets L^{[w]} are closed" needs that B₀ is the closed ball. *Corrected text in 1.2:* "let B₀ be the closed ball with twice its radius".

**F3** (Lemma 15 (N2), line 381; Step 3 of Proposition 18, line 505; also 7.2; small omission). The inequality d(gA,gB) ≤ ‖g‖‖g^{-1}‖d(A,B) is used three times but is not in the list (1.7). It follows from the last sentence of [E,(L1)] (A ⊂^ϵ B implies gA ⊂^{ϵ₁} gB with ϵ₁=‖g‖‖g^{-1}‖ϵ) and (1.7)(i). *Corrected text:* add to (1.7)(i): "If moreover g∈GL(R⁵), then d(gA,gB) ≤ ‖g‖‖g^{-1}‖d(A,B) whenever the right side is <1."

**F4** (4.5, line 385; small omission). The product form is derived only for the bits. A path also has to satisfy |y−p_{e₁}| ≥ c₂ and |p_{e_{i+1}}−q_{e_i}| ≥ c₂. *Add:* "As 𝐦 is not empty, each of the conditions |y−p_{e₁}| ≥ c₂ and |p_{e_{i+1}}−q_{e_i}| ≥ c₂ also concerns only (y,l,𝐦) or only (𝐦,R)."

**F5** (4.5, line 385; cosmetic). "and on y if i<K+1" is not sharp: Y_i and Y_{i+1} depend on y only if i<K. The larger range is harmless.

**F6** (Step 2 of Proposition 18, line 487; cosmetic). C₅ is used in the definition of 𝓞_i^1 and 𝓞_i^2, and it is chosen only at the end of Step 3. There is no circle: the constants C in Step 3 come from (1.6), (1.7), Lemma 4 and |x_i−y_i| ≥ c₂/5, and 𝔎, 𝔖(l̂) do not depend on C₅. *Add in Step 2:* "Here C₅ is a constant that depends only on Γ and the constants in 4.1; it is fixed in Step 3."

**F7** (introduction of Section 5, line 417, and 0.1; cosmetic). "nearly all times between K and m are pure" is weaker than what is proved: outside a set of measure ≤ CM^{-ω₁/5}, *all* times K ≤ i ≤ m are pure.

In Step 1 the point x_i lies near one of *three* spaces L_+, L_-, Σ; this gives a factor 3, which is absorbed in C.

## 3. The constants (item a)

In the order of the text; "depends on" lists everything.

| Constant | Depends on |
|---|---|
| κ₁=δ₀/1080 | δ₀ |
| k_A, ε₅^A, ε_A (Proposition 13 with η=δ₀/3, κ=κ₁) | δ₀ |
| ε′=min(ε_A,ε₅^A,1)/400; ε̂=ε′/100, c₃=ε′/8, c₅=ε′/32, c₄=c₃−2c₅=ε′/16, ε″=6ε̂+c₃+2c₅=0.2475ε′ | ε_A, ε₅^A |
| ω₁=ε′δ₀/2000, ω=ε̂ω₁/40 | ε′, δ₀ |
| k_B, ε₅^B, ε₆^B, β (Proposition 12 with η=ω₁/2, κ₁, ε̂, ω) | the lines above |
| q, 𝖡={b₁,…,b_q}, b₁ ≤ ½min(ε₅^B/4,ω), b_i=(4/5)b_{i+1}, b_q=1−ε′ | ε′, ε₅^B, ω |
| κ ≤ 1/(100(k_A+k_B+2)), rational | k_A, k_B |
| N₀, K=κN₀ | everything above |
| C₁ (from (1.3)), c₂ (small, after C₁), C₃=C₃(Γ, 4.1), C₅ (see F6) | Γ and the lines above, not T |
| T₀, the lower bound for T | everything |

There is no circle, and no exponent depends on Γ. Proposition 12 needs ω ≤ κ₁ε̂/256; this is ε′ ≤ 0.289, and ε′ ≤ 1/400. The number of bits is (2N₀+1)q+4N₀, so the number of classes depends only on δ₀. The assumption δ₀ ≤ 1 is no restriction (this is said in 8.5).

All inequalities between exponents, here and at the later places where these constants are used (6.1, 6.5–6.7, 7.1, (7.2), 8.4), were checked by hand and with exact rational arithmetic (extreme values and 20000 random admissible parameter sets): no violation. The tightest one has a relative margin of 20%: 3ω₁/5 against ω₁/2 in (N1).

## 4. Words, paths, Lemma 14 (item b)

- *(4.1).* In the r-neighbourhood of Λ one of the φ_a is 1, so Φ ≥ 1 and Σψ_a=Φh(Φ)=1. The gradient bound holds because ≤ C of the φ_a overlap. If ψ_a(a(x))≠0, then |x−q_a| ≥ (r/C₁)/((C₁+3)r), so 4c₂ ≤ 1/(C₁(C₁+3)) suffices. |∇w_a| ≤ (C/r)(Cr).
- *(4.2).* Induction with (1.5): for g₁=e₁⋯e_{m′}, g₂=e_{m′+1}⋯e_m one has |p_{g₂}−q_{g₁}| ≥ c₂/3−Cr ≥ c₂/4. If g₁g₂ were 1, then p_{g₂}=q_{g₁}; so 𝐞≠1. The constants are products of ≤ 3N₀ factors.
- *(4.3).* Each step of the factorisation of γ has ≤ C choices, so the multiplicity is ≤ C^m. Counting, mass and bounded overlap then follow from (1.3), also for q_𝐞. In the lower bound for the number of words c₀ does not depend on c₂; the elements with |q_e−x|<c₂ are ≤ Cc₂^δr^{-δ} (for r ≤ c₂). Correct.
- *(4.4).* |g^{-1}(y)−q_g|=λ_g/|y−p_g| gives the first line. e_{i+1}(X_{i+1})=p_{e_{i+1}⋯e_{i+K+1}} and, for i ≥ K, e_{i+1}^{-1}(Y_i)=q_{e_{i−K+1}⋯e_{i+1}} are exact, so the second line follows from (4.2). For i=K−1 one compares (e₁⋯e_K)^{-1}(y) with q_{e₁⋯e_K}; for i<K−1 there is equality. The cases i=0 and i=1 of the lower bounds were checked separately.
- *Lemma 14, i ≥ K.* Y_i, X_i and e_{i+1} are functions of the disjoint blocks of letters (i−K+1,…,i) and (i+1,…,i+K), and i+K ≤ 2N₀+K ≤ n. Counting the blocks gives both claims.
- *Lemma 14, i<K.* With y=l(y′) and (1.1), r^{iδ}Σ_l∫_A1[…]|l′(y′)|^δdμ(y′); |l′(y′)|=|y−p_l|²/λ_l ≤ Cr^{-i}, and |y′−q_l| ≤ Cr^i leaves ≤ C words l for each y′. So the measure is ≤ Cμ(A), and the letters after i are counted as before. This also gives the second claim for i<K.
- *Measurability.* H_w is compact, and the conditions in π_{i,b}, χ_{i,b} are closed. So each bit is, for fixed 𝐞, the indicator function of a closed set of points y in {|y−p_{e₁}| ≥ c₂}.

## 5. Lemma 15, product form, Proposition 16 (items c, d, e)

**(N1).** w=ϱ^{b_{m+1}}, s=w^{9/10}, (w/s)^{δ/3} ≤ w^{δ₀/30}, and δ₀/30>δ₀/40>2ω₁; so Lemma 3(b) applies with h=w^{ω₁} and #𝓛 ≤ 2w^{-ω₁}. If π_{i,b_m}=0, the space L∈𝓛 near the given one is not in H_{w^{4/5}}, because X_i,Y_i∈L^{[w^{4/5}/2]}. Lemma 14 gives C·2w^{-ω₁}·w^{8ω₁/5}=Cw^{3ω₁/5} ≤ Cϱ^{b₁ω₁/2}. (ϱ ≤ s holds because b ≤ 1−ε′.)

**(N2).** The choice of N₀ gives 2/K ≤ b₁ε′/16, so r^{-2}=ϱ^{-2/K} ≤ w^{-ε′/16} for both scales b₁ and b_q (b₁ is the worst case). Then Cr^{-2}s ≤ Cw^{1−5ε′/16}, which is much smaller than w^{1−ε′/2}; so d(L₀,ẽL₀′) ≥ ½w^{1−ε′/2} and ϵ ≤ Cw^{3ε′/16}. The two-dimensional space S₁ depends only on e,L₀,L₀′. The sum over e costs Cr^{-δ}, which is exactly compensated by the factor r^δ of Lemma 14. The exponent is ε′δ₀/16−2ω₁>ε′δ₀/24.

**Induction over the scales.** If a class is not negligible, π_{i,b_m}=0 implies π_{i,b_{m+1}}=0. So π_{i,b₁}=0 implies π_{i,b}=0 for all b∈𝖡.

**Product form.** The bits at time i, including χ_{i,b}, use only the letters e_{i−K+1},…,e_{i+K+1}. If i ≤ i₂−K−1, they are functions of (y,l,𝐦). If i ≥ i₂−K, then i ≥ i₁+K+2, so i−K+1>i₁ and i ≥ K: they are functions of (𝐦,R) and do not contain y. There is no third case, in particular not for χ near the two ends of 𝐦; i+K+1 ≤ n. With F4 the product form is complete.

**(4.6).** |l′(y′)| ≥ cr^{-i₁} gives r^{i₁δ}Σ_l∫1[(y,l,𝐦)∈𝒬^-]dμ ≥ cμ(Y(𝐦)). The balls B(p_R,C₃r^{n−i₂}) cover X(𝐦), so r^{(n−i₂)δ}#{R} ≥ cμ(X(𝐦)). By the product form the sum over 𝐦 of the products is |𝒬|. Correct.

**Proposition 16.** The cases exclude each other and are complete.

| Case | (i₁,i₂) | i₂−i₁ | Used |
|---|---|---|---|
| 𝒬 negligible | (0,N₀) | N₀ | (4.6), Lemma 15 |
| 1: π_{i,b₁}=1 for all 0 ≤ i ≤ N₀ | (0,N₀−⌈2b₁K⌉) | ≥ N₀−K | Proposition 20, K′=⌈2b₁K⌉ |
| 2a: π_{u,b}=0 for all b; π_{j,b_q}=0 for some j∈[u+K,v] | (u,v), v=u+N₀−K | N₀−K | Proposition 19 |
| 2b: π_{u,b}=0 for all b; π_{j,b_q}=1 for all j∈[u+K,v] | (u+K,v) | N₀−2K | Proposition 20, K′=2K |

Always 0 ≤ i₁ ≤ N₀+K, i₂ ≤ 2N₀−1 and i₂−i₁ ≥ N₀−2K ≥ 2K+2. The hypotheses of Propositions 19 and 20 hold: in Case 1, w²𝖬=r^{2b₁K−⌈2b₁K⌉}∈[1,r^{-1}] and K′ε′ ≥ 1; in Case 2b, w²𝖬=𝖬^{ε′}. That u is minimal is not needed.

## 6. Lemma 17, (5.2), (5.4) (item f)

**Lemma 17.** The space L=span(𝐯(p),D_pe,D_pz₀+𝐨) always has dimension 3 (if z₀=te, the second coordinates 2t⟨p,e⟩+1 and 2t⟨p,e⟩ differ). It contains 𝐯(p) exactly, and by (1.6)(iii) y′∈L^{[C₄ρ]}. All ρ∈[ϱ,1] are covered:

- 2C₄ρ>ϱ^{b₁}: the right side is ≥ c.
- Otherwise the largest i with ϱ^{b_i} ≥ 2C₄ρ exists. If the set is not empty, L∉H_w for w=ϱ^{b_i}, because p∈L^{[w]} and y′∈L^{[w/2]}. So the mass is <w^{ω₁}. For i<q, w<(2C₄ρ)^{4/5}; for i=q, w=ϱ^{1−ε′} ≤ ρ^{1−ε′}. In both cases w^{ω₁} ≤ Cρ^{ω₁/2}.

The ratio 4/5 of consecutive scales is what makes this work at every ρ.

**(5.2).** For 𝔏: w/s=ϱ^{ε̂} and ε̂δ₀/3>4ω. For 𝔑(𝐤): two slabs with |n̂−n̂′|_± ≥ ϱ^{1−2ε̂} meet in a Cϱ^{ε̂}-neighbourhood of a line; Lemma 17 gives mass ≤ CM^{b₁−20ω} ≤ M^{-4ω}/16, as ε̂ω₁/2=20ω and b₁ ≤ ω/2.

**(5.4)** is exact. It follows from q_{gh}=h^{-1}(q_g), Lemma 4(a), O_eR_{y_{i+1}−q_e}=R_{y_i−p_e}O_e and (1.5). It also holds for det O_e=−1.

## 7. Proposition 18: the proof of the text (item g)

**Set-up.** (l̂,R̂)↦o is injective, r^{mδ}=r^{iδ}r^{(m−i)δ}, and |x−q_{R_i}| ≥ c₂/5 follows from |x−q_𝐦| ≥ c₂/4. (5.6) is Lemma 2 for the elements R_i≠1 (i<m), with multiplicity ≤ C by (4.3) and with #𝔏 ≤ 2M^{2ω}. i ≥ K is needed twice: n̂∈𝔑(𝐤) has to be a condition on l̂, and r^i ≤ ϱ^{c₅}.

**Step 1.** For two l̂,l̂′ with the same R̂ the spaces L_m, L_m′ both contain 𝐯(x) and lie within ϱ^{1−4ε̂} of the same L. Lemma 4(b) at x applies, since the functional 𝔅(𝐯(x),·) takes the value |x−y_m|² ≥ (c₂/5)² at 𝐯(y_m). Both directions are moved to x_i by the same orthogonal matrix O_RR_{x−q_R}; this gives (5.7). (1.6)(iv) gives (5.8), and (5.9) is exact. Case (a): the error is Cϱ^{1−4ε̂−c₃−c₅} ≤ ϱ^{1−ε″}. Case (b): the error is Cϱ^{c₃−c₅} ≤ ϱ^{c₄}. The space that contains x_i in its neighbourhood depends only on l̂,l̂′, and it is light if both elements are in 𝓞_i^0. Pairs with |y−y′|<ϱ^{c₅} are counted with (4.3) and (5.2). The Cauchy–Schwarz inequality gives |𝓞_i^0| ≤ CM^{4ω}(ϱ^{c₅δ₀/2}+ϱ^{ω₁/4}) ≤ CM^{-ω₁/5}.

**Step 2.** #𝔎 ≤ 2/h₂ is Lemma 3(b). For 𝔖(l̂): two spaces Σ,Σ₁ ⊃ F(y_i,n_i^⊥) are two lines in a plane modulo this space, and the sine of their angle is d(Σ,Σ₁). A point near both is within Cϱ^{c₄/4} of y_i by (1.7)(iii), so the intersection has mass ≤ Cϱ^{c₄δ₀/4} ≤ h₂²/16. For fixed l̂, e and list elements S₁ is fixed, so (5.6) and Lemma 1(a) apply. The exponent is −ε′δ₀/96+ω₁+4ω+3/K<−ω₁/5.

**Step 3.** (G_m) holds with L_m, because M^{-2ω} ≥ h₂. In the step from i+1 to i:
- L⁰=ẽL_{i+1}′ contains 𝐯(y_i), has the old angle at y_i exactly, and dist(𝐯(x_i),L⁰) ≤ (Cr)(C/r)ϱ^{1−ε″}.
- *Circle type:* outside 𝓞_i^1, d(L″,L⁰) ≤ ϱ^{1/2}+ϱ^{1/4}+Cr^{-2}ϱ^{1/2} ≤ 2ϱ^{1/4}. Lemma 4(b) at y_i changes the angle by ≤ ϱ^{1/5}.
- *Sphere type:* L⁰ contains D_{y_i}(±n_i)+O(mϱ^{1/5}), and dist(D_{y_i}n_i,Σ₀) ≥ c. So ẽK₁∩Σ₀ has dimension 2, and x_i lies near it. This is excluded by 𝓞_i^2.

A second proof of the transversality, with a formula: every Σ ⊃ F(y,n^⊥) is ker𝔅(s,·) with s=aD_yn+b𝐯(y), a²+b²=1. As 𝔅(s,𝐯(x))=−2a⟨x−y,n⟩+b|x−y|², a point x near Σ with |x−y| ≥ c forces |a| ≥ c. Since 𝔅(s,D_yn)=−2a, dist(D_yn,Σ) ≥ c. (Only the point sphere F(y,R³) is not transversal, and it has no second point.)

**Exact, and up to errors.** Exact are (1.5), (1.6), (5.4), ẽL_{i+1}=L_i, dir(L_i,x_i)=R_{x_i−y_i}n_i, the common matrix O_RR_{x−q_R}, (5.9), and the inclusions 𝐯(y_i)∈L_i′, 𝐯(y)∈L_±, F(y,n^⊥) ⊂ Σ. Up to errors hold (5.5), (5.7), (5.8) (ϱ^{1−4ε̂}); x_i near L_i′ (ϱ^{1−ε″}); d(L″,L⁰) (ϱ^{1/4}); and the angle ((m−i)ϱ^{1/5}).

**Why the errors do not accumulate.**
1. The heavy circle L_i′ is new at every step. It comes from Step 1 with the fixed threshold h₂ and the fixed precision ϱ^{1−ε″}. Only the angle at y_i is inherited.
2. The factor r^{-2} occurs once in each step, in the comparison of L⁰ with ẽK₁, and is not multiplied up.
3. The angle is moved by an isometry; each step adds ≤ ϱ^{1/5}. After ≤ N₀ steps the sum is ≤ N₀ϱ^{1/5}. N₀ is chosen after all exponents, and T after N₀; the exponents 1/2, 1/4, 1/5 are absolute.
4. The exceptional set is a union of ≤ 3N₀ sets, each of measure ≤ CM^{-ω₁/5} with the same exponent.

If one carried the heavy circle itself from time to time, one would lose r^{-2} in precision at each step, and the proof would fail. The text avoids this.

**Attempts to break it.**
- *Linked circles* C₁,C₂ ⊂ S³ (orthogonal planes in R⁴). For y∈C₁, x∈C₂, R_{x−y} fixes the tangent t₂(x), so the direction that a fixed n matches is ±t₂(x): only two points x of C₂. The remaining possibility is a sphere type with Σ ⊃ C₁ heavy, and these x lie near two points; 𝓞_i^2 removes them.
- *Words 𝐦 that preserve a circle C.* With n̂=t_C(p_𝐤), (5.5) holds for all of them, although y′ is on the linked circle and the time 0 is not pure. All times K ≤ i ≤ m are pure. So Proposition 18 cannot be extended to times near 0, in agreement with Case 2b.
- *Λ in a 2-sphere S, or near S and a circle C ⊥ S.* A heavy circle through y_i with direction n_i ⊥ S meets S in one more point: rare.
- *Two orthogonal circles.* Directions match only near the intersection points.
- *Elements that reverse the orientation.* All identities hold for O∈O(3); directions are taken up to the sign.

None of these gives a counterexample.

## 8. A second derivation of Proposition 18

The roles of l̂ and R̂ are exchanged, and the inversion chart (5.8), (5.9) is replaced by a linear identity. Same notation and constants. Lemma 4(a),(b), Lemmas 1(a), 3(b), (1.7), (4.3), (5.2) and (5.6) are used; (1.6)(iii),(iv) and (5.7)–(5.9) are not.

### 8.1 The dichotomy

**Lemma D.** *Let x,y,y′∈B₀, y≠y′, |x−y|,|x−y′| ≥ c₁, |n|=|n′|=1, σ=±1, 0<ϵ₀ ≤ θ ≤ 1 and |R_{x−y}n−σR_{x−y′}n′| ≤ ϵ₀. There are L_σ∈Gr(3,5) with 𝐯(y)∈L_σ and Σ_σ∈Gr(4,5) with F(y,n^⊥) ⊂ Σ_σ, which depend only on y,n,y′,n′,σ, such that*

 dist(𝐯(x),L_σ) ≤ Cϵ₀/θ *or* dist(𝐯(x),Σ_σ) ≤ Cθ/|y−y′|.

*Proof.* Let κ=2⟨n,x−y⟩/|x−y|², κ′=2⟨n′,x−y′⟩/|x−y′|². Then

(★) D_xR_{x−y}n=D_yn−κ(𝐯(x)−𝐯(y)).

(This is the identity in the proof of [E,(1.5)]. The first coordinates are n−κ(x−y) on both sides. The second ones differ by 2⟨x−y,n⟩−κ(2⟨x,x−y⟩−|x|²+|y|²)=2⟨x−y,n⟩−κ|x−y|²=0.) We subtract σ times the identity for y′:

(★★) (κ−σκ′)𝐯(x)=D_yn+κ𝐯(y)−σD_{y′}n′−σκ′𝐯(y′)+O(ϵ₀).

*(a)* Let |κ−σκ′| ≥ θ. Then dist(𝐯(x),L_σ) ≤ Cϵ₀/θ for a fixed three-dimensional space L_σ ⊃ span(𝐯(y),𝐯(y′),D_yn−σD_{y′}n′).

*(b)* Let |κ−σκ′|<θ. The first three coordinates of (★★) give n−σn′+κ(y−y′)=O(θ). So κ=κ₀+O(θ/|y−y′|) with κ₀=−⟨n−σn′,y−y′⟩/|y−y′|². Let s=D_yn+κ₀𝐯(y) and Σ_σ=ker𝔅(s,·). As 𝔅(D_yn,𝐯(y))=0 and 𝔅(D_yn,D_yh)=−2⟨n,h⟩, F(y,n^⊥) ⊂ Σ_σ. Also |s| ≥ c, and 𝔅(D_yn,𝐯(x))=−2⟨n,x−y⟩ gives 𝔅(s,𝐯(x))=(κ₀−κ)|x−y|²=O(θ/|y−y′|). ∎

### 8.2 The direction at x_i

For o∈𝓞 let d_i=dir(L_i,x_i)=R_{x_i−y_i}n_i. By Lemma 4(a), with e=e_{i+1}: d_i=±O_eR_{x_{i+1}−q_e}d_{i+1}, and if 𝐯(x_{i+1})∈L and dir(L,x_{i+1}) is defined, then 𝐯(x_i)∈ẽL and

(5.4\*) |dir(ẽL,x_i)−d_i|\_±=|dir(L,x_{i+1})−d_{i+1}|_±.

Fix i, K ≤ i<m. If l̂ and l̂′ belong to the same R̂, their directions d_m differ by ≤ Cϱ^{1−4ε̂} (Lemma 4(b) at x), hence also their directions d_i. Let d(R̂) be d_i for the first l̂, in a fixed order, with (l̂,R̂)∈𝓞; it is a Borel function of x. So

(D1) |R_{x_i−y_i}n_i−d(R̂)|_± ≤ Cϱ^{1−4ε̂} for all o=(l̂,R̂)∈𝓞.

*Types.* o has type circle* at i if there is L′∈Gr(3,5) with 𝐯(x_i)∈L′, μ(L′^{[ϱ^{1−ε″}]}) ≥ h₂, y_i∈L′^{[ϱ^{1−ε″}]}. It has type sphere* at i if there is Σ∈Gr(4,5) with F(x_i,d(R̂)^⊥) ⊂ Σ, μ(Σ^{[ϱ^{c₄}]}) ≥ h₂, y_i∈Σ^{[ϱ^{c₄}]}. Let 𝓞_i^{0*} be the set of the o∈𝓞 that have neither type. All conditions are closed in (x,d), so the sets are Borel.

### 8.3 Step 1*: |𝓞_i^{0*}| ≤ CM^{-ω₁/5}

Let (l̂,R̂),(l̂,R̂′)∈𝓞_i^{0*} have the same l̂. Write y=y_i, x,x′ for the two points x_i, d,d′ for d(R̂),d(R̂′), and let |x−x′| ≥ ϱ^{c₅}. By (D1), ±n_i=R_{y−x}d+O(ϱ^{1−4ε̂}) and ±n_i=R_{y−x′}d′+O(ϱ^{1−4ε̂}). So |R_{y−x}d−σR_{y−x′}d′| ≤ Cϱ^{1−4ε̂} with σ=±1. Lemma D with (y;x,x′;d,d′) in the place of (x;y,y′;n,n′), ϵ₀=Cϱ^{1−4ε̂}, θ=ϱ^{c₃} gives

 y∈L_σ^{[½ϱ^{1−ε″}]}, 𝐯(x)∈L_σ, or y∈Σ_σ^{[½ϱ^{c₄}]}, F(x,d^⊥) ⊂ Σ_σ,

because ε″>4ε̂+c₃ and c₄<c₃−c₅. The spaces depend only on R̂,R̂′, and the one that occurs is light, since (l̂,R̂) has neither type. By (4.3) and (5.2), 𝗆₁{l̂: y_i∈A} ≤ CM^{2ω}μ(A^{(Cr^i)}), and r^i ≤ ϱ. The neighbourhoods have half the width, so there is room for Cϱ, and 𝗆₁{l̂: (l̂,R̂),(l̂,R̂′)∈𝓞_i^{0*}} ≤ CM^{2ω}h₂. By (5.6) and (1.4), 𝗆₂{R̂′: |x−x′|<ϱ^{c₅}} ≤ CM^{2ω}ϱ^{c₅δ₀} for fixed R̂. So

 |𝓞_i^{0*}|² ≤ 𝗆₁(1)∫∫𝗆₁{l̂: (l̂,R̂),(l̂,R̂′)∈𝓞_i^{0*}}d𝗆₂(R̂)d𝗆₂(R̂′) ≤ CM^{8ω}(ϱ^{c₅δ₀}+h₂),

the same bound as in the text.

### 8.4 Step 2*: exceptional sets

Let 𝔎 be the list of the text. Let 𝓞_i^{1*} be the set of the o∈𝓞 for which there are K₁,K₂∈𝔎 with d(K₂,ẽK₁) ≥ ϱ^{1/4}, dist(𝐯(y_i),K₂) ≤ C₅ϱ^{1/2}, dist(𝐯(y_i),ẽK₁) ≤ C₅r^{-2}ϱ^{1/2}. Let 𝓞_i^{2*} be the set of the o∈𝓞 for which there are K₁∈𝔎, a unit vector f∈ẽK₁ and Σ as in the definition of sphere* with dist(f,Σ) ≥ c₆ and dist(𝐯(y_i),ẽK₁) ≤ C₅r^{-2}ϱ^{1/2}. (c₆>0 and C₅ depend only on Γ and the constants in 4.1. They are fixed in Step 3*, where they come from |x_i−y_i| ≥ c₂/5; nothing in the definition of 𝔎 depends on them.)

Fix R̂; *then e=e_{i+1}, x_i and d(R̂) are fixed.* In 𝓞_i^{1*}, y_i∈S₁^{[Cr^{-2}ϱ^{1/4}]} with ≤ 4h₂^{-2} two-dimensional spaces S₁, by (1.7)(ii). In 𝓞_i^{2*} we replace Σ by a member Σ₀ of a maximal ϱ^{c₄/2}-separated set of heavy spaces that contain F(x_i,d(R̂)^⊥); it has ≤ 2/h₂ elements by the argument of the text, with x_i for y_i. Then ẽK₁∩Σ₀ has dimension 2, and y_i∈(ẽK₁∩Σ₀)^{[Cϱ^{c₄/2}]}. With Lemma 1(a)

 |𝓞_i^{1*}|+|𝓞_i^{2*}| ≤ CM^{4ω}h₂^{-2}((r^{-2}ϱ^{1/4})^{δ₀/3}+ϱ^{c₄δ₀/6}) ≤ CM^{-ω₁/5}.

There is no sum over e and no factor r^{-δ} here.

### 8.5 Step 3*: backward induction

Let o∈𝓞 be outside all these sets, K ≤ i<m. We prove for i=m,…,K

(G_i*) *there is L_i′∈Gr(3,5) with 𝐯(x_i)∈L_i′, μ(L_i′^{[ϱ^{1−ε″}]}) ≥ h₂, y_i∈L_i′^{[ϱ^{1−ε″}]} and |dir(L_i′,x_i)−d_i|_± ≤ (m−i)ϱ^{1/5}.*

*i=m:* take L_m, as in the text.

*From i+1 to i.* Let L⁰=ẽL_{i+1}′ and K₁∈𝔎, d(K₁,L_{i+1}′) ≤ ϱ^{1/2}. Then 𝐯(x_i)∈L⁰, and by (5.4\*) |dir(L⁰,x_i)−d_i|\_± ≤ (m−i−1)ϱ^{1/5}. From 𝐯(y_i)=|e′(y_{i+1})|ẽ𝐯(y_{i+1}), |e′(y_{i+1})| ≤ C/r, ‖ẽ‖ ≤ C/r we get dist(𝐯(y_i),L⁰) ≤ Cr^{-2}ϱ^{1−ε″} ≤ ϱ^{1/2}. (Here e expands; the loss occurs once and is not inherited, because L_i′ will be new.) So dist(𝐯(y_i),ẽK₁) ≤ C₅r^{-2}ϱ^{1/2}. As o∉𝓞_i^{0\*}, o has one of the two types.

*circle\*:* let L″ be the space in the definition and K₂∈𝔎, d(K₂,L″) ≤ ϱ^{1/2}. As o∉𝓞_i^{1*}, d(K₂,ẽK₁)<ϱ^{1/4}, so d(L″,L⁰) ≤ 2ϱ^{1/4}. Both spaces contain 𝐯(x_i) and a vector near 𝐯(y_i). Lemma 4(b) at x_i gives (G_i*) with L_i′=L″.

*sphere\* is impossible:* let Σ be the space in the definition. By the formula at the end of Step 3 in Section 7, with x_i,d(R̂),y_i for y,n,x, dist(D_{x_i}d(R̂),Σ) ≥ c. L⁰ contains D_{x_i}dir(L⁰,x_i), which by (5.4*) and (D1) is within Cmϱ^{1/5} of ±D_{x_i}d(R̂). So there is a unit vector f∈ẽK₁ with dist(f,Σ) ≥ c₆, and o∈𝓞_i^{2*}, a contradiction.

So for o outside an exceptional set of measure ≤ CM^{-ω₁/5} and all K ≤ i ≤ m there is a heavy L_i′ with x_i,y_i∈L_i′^{[ϱ^{1−ε″}]}. This is Proposition 18. ∎

## 9. Numerical tests (item h)

They are evidence and a check for misprints, not part of a proof. The scripts are in `checks/gap-dimension-three-audit-b`.

**Identities** (60 and 170 digits, random words of 7 letters, r from 10^{-2} to 10^{-6}, both signs of det O). (1.5), (1.6)(i)–(iv), Lemma 4(a), both parts of (5.4), (5.8), (5.9), (★): all errors are at the level of the arithmetic. (In the test of (5.4) about 45 digits are lost through the large norms of the ẽ, at both precisions.)

**Dichotomies of Step 1.** 175917 configurations for the text's version, 132044 for Lemma D, |y−y′| from 10^{-3} (text) and 10^{-4} (Lemma D) upwards. The ratios of the distance of 𝐯(x) to the bound (without C) stay below 24 and 13 (text) and below 1.5 and 32 (Lemma D), with no growth as |y−y′|→0.

**Backward induction.** 300 random words of 14 letters, a random perturbation ≤ η=10^{-5} of the circle at every step: the total error of the angle was ≤ (m−i)η, in the version of the text and in the dual one.

**Proposition 18, one time i.** Model groups whose letters preserve given circles or 2-spheres. For each y the *worst* direction n(y) was chosen, and the share of the right-hand data (x_i,d) that are compatible with it at precision ε but not pure was computed (60000 data, 150 points y, ε=10^{-1},…,10^{-8}).

| Configuration | non-pure share, mean over y: ε=10^{-1} → 10^{-8} | fitted exponent |
|---|---|---|
| two linked circles | 0.062 → 0.0029; 0.057 → 0.0022 | 0.19; 0.20 |
| the same, with orientation reversing letters | 0.057 → 0.0025; 0.058 → 0.0038 | 0.20; 0.17 |
| 2-sphere S and a circle orthogonal to S | 0.075 → 0.0031; 0.063 → 0.0031 | 0.20; 0.19 |
| two orthogonal circles | 0.038 → 0.0031; 0.035 → 0.0037 | 0.16; 0.14 |
| limit set in one 2-sphere | 0.094 → 0.0024; 0.102 → 0.0053 | 0.23; 0.18 |
| 2-sphere containing C₁, and C₂ linked with C₁ | 0.035 → 0.0009; 0.029 → 0.0011 | 0.22; 0.20 |
| two circles in general position (3 groups) | 0.034–0.044 → 0.0050–0.0057 | 0.12–0.13 |
| circle and 2-sphere in general position (3 groups) | 0.043–0.068 → 0.0036–0.0043 | 0.14–0.18 |

**Proposition 18, whole words.** For each of 16 random words 𝐤 of 5 letters: 200000 continuations to a word 𝐦 of 11 letters (Markov chain of the group), all heavy circles L of a list (the generating circles and their images under one letter) with dist(q_𝐦,L) ≤ ε, and for each a random point x of the limit set on L. Then (5.5) says that n̂ is, up to ε, the image of the direction of L at q_𝐦. For every 𝐤 and ε the *worst* n̂ was taken. A time i counts as pure if a circle of a longer list is within ε^{0.7} of x_i and y_i. The table gives the share of the pairs (𝐦,x) that are compatible with the worst n̂ and have a time K ≤ i<m that is not pure.

| Configuration | mean over 𝐤: ε=10^{-1} → 10^{-7} | largest value over 𝐤, ε=10^{-7} | fitted exponent |
|---|---|---|---|
| two linked circles (3 groups) | 0.013 → 0.00046; 0.015 → 0.00037; 0.019 → 0.00035 | 0.0024 | 0.24; 0.27; 0.29 |
| the same, with orientation reversing letters | 0.019 → 0.00040; 0.020 → 0.00029 | 0.0016 | 0.28; 0.31 |
| 2-sphere S and a circle orthogonal to S | 0.005 → 0.00006; 0.006 → 0.00011 | 0.0006 | 0.32; 0.29 |
| two orthogonal circles | 0.007 → 0.00022; 0.009 → 0.00038 | 0.0016 | 0.25; 0.23 |
| limit set in one 2-sphere | 0.010 → 0.00004; 0.021 → 0.00006 | 0.0001 | 0.41; 0.42 |
| 2-sphere containing C₁, and C₂ linked with C₁ | 0.004 → 0.00002; 0.003 → 0.00003 | 0.00005 | 0.40; 0.35 |

The share with *all* times pure does not decay for some 𝐤 (linked circles: 0.057 at ε=10^{-1}, 0.055 at ε=10^{-7}). So the model separates the two cases as Proposition 18 says. Two cautions: the decay is not monotone in every run, because the tolerance ε^{0.7} shrinks with ε and words that are only approximately pure change the column; and a share of 10^{-5} is only 2 samples, so the smallest numbers are rough.

## 10. Quoted facts and interfaces

- *Quotations.* The hashes of [E], [U] and ALLDIM in 1.1 are right. (1.3)–(1.7) agree with [E,(T1),(T3),(1.2)–(1.7),(L1),(L2),(L4)]. In Sections 4 and 5 they are used with the right hypotheses: distances bounded below by c₂/5, elements ≠1, equal dimensions. [U] and ALLDIM are not used directly in my part.
- *Section 6.* 6.6 uses Proposition 18 at the time j−u∈[K,m]. Its hypotheses are established there: n̂∈𝔑(𝐤) from slab mass ≥ M^{-ω−ε_g} ≥ M^{-2ω}, L∈𝔏, (5.5), |x−q_𝐦| ≥ c₂/4. The conclusion is used correctly: ε″<ε′/2 and w^{ω₁} ≤ ϱ^{ω₁/2} give L′∈H_w. Lemma 17 is used with M^{ε_g+b₁}, and ε_g+b₁<ε₅^B.
- *Section 7.* 7.2 uses that χ_{i,b}=0 holds for *every* admissible choice of L_i,L_{i+1}. This is what the definition of χ says.
- *Section 8.* C₃ is the constant C′ of (4.3) there, α_𝐦 and β_𝐦 vanish outside Y(𝐦) and X(𝐦), and the phase is the one in (4.5). The positivity of ψ_a (F1) is not used.
- *Remark on 9.3(1)* (not my part, cosmetic). "The set of all x with R_{x−y}n=±R_{x−y′}n′ is a circle or a 2-sphere" is right for each fixed sign. For both signs together the set is the union of two circles, or of a circle and a 2-sphere.

## 11. What I did not check

The proofs in Sections 1–3, Propositions 19 and 20 as a whole, Sections 0, 8 and 9, and the theorems that enter through [E] and [U] (He–de Saxcé, Balog–Szemerédi–Gowers, Plünnecke–Ruzsa) and in Section 8. So "Proposition 16: VALID" means that it follows from Lemma 15, (4.6) and Propositions 19 and 20.
