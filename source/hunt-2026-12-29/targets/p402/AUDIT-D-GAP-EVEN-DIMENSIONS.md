*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-EVEN-DIMENSIONS.md` (Section 6 and the second half of Section 5). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, OBS is `NOTE-OBSTRUCTION-DIMENSION-FIVE.md`, all in this folder. The findings D1 to D6 are corrected in the published version (D1 with the words of `AUDIT-C-GAP-EVEN-DIMENSIONS.md`, F4; for D4 the complete proof in Section 6 is now also in the text). Of D7 the two meanings of ω_c are separated. D8 asks for no change; the text now names the derivation in Section 9. sha256 of the original report: adff1ec034fa1ff1789f7c2b0e54ea5a382b7adc0fa0586a5779a3e60f238871.*

# Audit D of `NOTE-GAP-EVEN-DIMENSIONS.md`: Section 6 (the decision tree), with a second reading of 5.4 to 5.7

**Object.** The first version of `NOTE-GAP-EVEN-DIMENSIONS.md`, 138132 bytes, sha256 `3bb30edfdd6ad00fceef9e9d3f6f69f15c616ede87935783007fac30f5b9499e` (checked). "l." means a line of this first version.

**Part D.** Section 6 completely; as a second reading 5.4 to 5.7 (Proposition 5.5, Lemma 5.7, Proposition 5.8, Lemmas 5.9 to 5.11). The whole text was read. Sections 1 to 4 and Lemmas 5.1 to 5.6 were used as given; I checked that they are used exactly as they are stated. The first version of `NOTE-GAP-DIMENSION-FOUR.md` was opened only after the audit, to test the list in 8.5; nothing below rests on it. I read no report of another agent and no other version of the text.

## 0. Verdict

**Part D as a whole: VALID WITH MINOR FIXES.** I found no gap. Every step was re-derived for general p (p = 2 as the first new case, p = 1 as test case). The list of cases is complete, every branch ends with a legal window, all functions used before are compatible with the splitting of the final window in every branch, every contradiction concerns a set of paths of measure ≥ 𝗁^{21} against exceptional sets of measure ≤ 𝗁^{44}, and all dimension counts are right for every p ≥ 1. So Proposition 3.2 follows from Sections 1 to 5. There are eight findings, all with a complete repair: D1 and D3 (one missing line each), D2 (wording) and D4 (a proof that is only indicated) should be corrected; D5 to D7 are cosmetic; D8 is an optional simplification.

| item | verdict |
|---|---|
| 5.4 (the plane N), Proposition 5.5 | VALID |
| 5.6 (definition of Π_i) | VALID WITH MINOR FIXES (D1) |
| Lemma 5.7 | VALID |
| Proposition 5.8 | VALID |
| Lemma 5.9 | VALID |
| Lemma 5.10 | VALID |
| Lemma 5.11 | VALID |
| 6.1 (statements over an interval) | VALID |
| 6.2 (classes, (6.1), basic functions, gaps, (6.2), (6.2a)) | VALID (cosmetic: D6; a better formulation of (6.2): D4) |
| Proposition 6.1, (A), (B0), (B1), (B2), (B3) | VALID (optional simplification: D8) |
| Proposition 6.2 | VALID WITH MINOR FIXES (D4: the proof is only indicated; full proof in §6) |
| Case 1 | VALID |
| Case 2 | VALID WITH MINOR FIXES (D3, D5) |
| Case 3, (6.3); Case 3.1 | VALID WITH MINOR FIXES (D2) |
| Case 3.2, (x1), (x2), (6.4); 3.2.1; 3.2.2 | VALID WITH MINOR FIXES (D2) |
| Proposition 3.2, as proved in Section 6 from Sections 1 to 5 | VALID WITH MINOR FIXES |
| Remark after the tree (l. 731) | VALID |
| **Part D as a whole** | **VALID WITH MINOR FIXES** |

## 1. Findings

**D1. 5.6, first sentence (l. 560). Minor; repair complete.** Lemma 3.1 bounds the paths with (y_i,x_i) ∈ 𝖠 by the (μ×μ)-measure of the C/T-neighbourhood of 𝖠. Here 𝖠 is the set of *w-free pairs* of Lemma 1.4(b). It is not a neighbourhood of a subspace, so the remark after Lemma 3.1 does not cover it: a pair close to a w-free pair need not be a w-free pair. The repair is (4.4), because Π_i is used only at times that are w-free for the path. *Corrected text:* "By (4.4), Lemma 3.1 and Lemma 1.4(b) (which holds with the same proof for the width 2w^{7/2} instead of w^{7/2}, since 6w^{3/2} ≤ w/2), for all paths outside a set of measure ≤ Cw^{ω₁} and all times i that are w-free for the path, two elements Σ,Σ′ ∈ 𝒮_w° with y_i,x_i ∈ Σ^{[w^{7/2}]}∩Σ′^{[w^{7/2}]} have distance ≤ w²." The same statement is used in 6.1 (l. 600, "Lemmas 4.1, 1.4(b)"), only at w-free times, so the repair covers it.

**D2. Cases 3.1, 3.2.1 (x2), 3.2.2 (x2) (l. 697, 717, 727) and the proof of Proposition 6.2 (l. 670): "This p-plane is known from the left (right)". Wording; relevant for p ≥ 2 only; repair complete.** For p ≥ 2 the map (B,𝗀) ↦ B⊖𝗀 is not continuous. Example, p = 2: B = span(b₁,b₂,b₃), c a unit vector of B^⊥, 𝗀 = span(cos τ b₁+sin τ c, b₂), 𝗀′ = span(b₁, cos τ b₂+sin τ c). For τ → 0 the planes 𝗀,𝗀′ have the same limit, but B⊖𝗀 = span(b₁,b₃), B⊖𝗀′ = span(b₂,b₃). So if N and 𝗍_j are functions of l̂ up to small errors, it does not follow that N⊖𝗍_j is one. The argument is still right, because (6.2a) may be applied to the functions themselves: both planes are then close to the same 𝗋. The last sentence of 6.2 says this in general, and (B2) does it, but the four places read differently. (In the three cases of the tree nothing depends on it: for p = 1 the map is continuous where P_B𝗀 ≠ 0, and for p ≥ 2 these cases are void, because two orthogonal p-planes do not fit into a (p+1)-plane. In Proposition 6.2 the case p ≥ 2 is not void.) *Corrected texts:*

- Case 3.1: "Let B̂ = dir(B,y_{z′}), and let 𝗀(l̂) be the function of l̂ that has distance ≤ Cw^{2/5} from the value of 𝗍_{t−1} at y_{z′}. The value of 𝗍_{g_c} at y_{z′} is contained in B̂ up to 4w^{1/4} and orthogonal to 𝗀(l̂) up to 3w^{1/7}, and ‖P_{B̂}P_{𝗀(l̂)}‖ ≥ ½. So by (6.2a) it has distance ≤ 18w^{1/7} from n(l̂,B) = B̂⊖𝗀(l̂), a function of l̂ and of the index B."
- Case 3.2.1 (x2): the same at x_{z̃} with B̂ = dir(B,x_{z̃}) and the function 𝗀(R̂) for 𝗍_{i_c+1}: "the value of 𝗍_{g_a} at x_{z̃} has distance ≤ 12w^{1/19} from t(R̂,B) = B̂⊖𝗀(R̂)."
- Case 3.2.2 (x2): the same at y_{i₀}, with B̂ the value at y_{i₀} of the (p+1)-plane that has the value dir(Σ,y_{i₅}) at y_{i₅}, and 𝗀(l̂) the function for 𝗍_{i₅−1}: "the value of 𝗍_{g_c} at y_{i₀} has distance ≤ 12w^{1/19} from n(l̂,Σ) = B̂⊖𝗀(l̂)."
- Proposition 6.2: see §6, step 5.

**D3. Case 2 (l. 678): "Lemma 1.6 shows as in 6.2 that every 1-free time is w_S-free". Minor; one line is missing.** In 6.2 both levels use the same points Y_i^\*,X_i^\*. Here "w_S-pure" refers to points with K_S letters and "1-pure" to points with K letters. *Add:* "If i is w_S-pure for a path, then y_i,x_i ∈ L^{[2w_S]} with L ∈ H_{w_S}; outside the exceptional set L ∈ H_{w₁} by Lemma 1.6 (q steps); the points Y_i^\*,X_i^\* of the scale K have distance ≤ Cr^K from y_i,x_i, so they lie in L^{[2w_S+Cr^K]} ⊂ L^{[w₁]}, as w_S ≤ w₁^{5/4}. So i is 1-pure."

**D4. Proposition 6.2 (l. 670): the proof lists only the changes against 6.1. Presentation; the statement is right.** The complete proof is in §6. Two points should be in the text. (i) (6.2) is formulated for two gaps, but the run of 1-pure times that begins at u may lie before the first 1-free time, and then it is not a gap. *Better formulation of (6.2):* "Let i₁<i₂ be 1-pure times such that all times in [i₁,i₂] are 0-pure. If 𝗍_{i₁} ⊥ 𝗍_{i₂} up to ½ for all paths in 𝒬 outside a set of measure ≤ w₀^{ω₁/8}, then 𝒬 is small." The proof is the same, and all uses are covered. (ii) i₀−u ≥ ω_c−u ≥ K/4 is needed to replace p_𝐦 by p_{e_{u+1}⋯e_{i₀}}.

**D5. Case 2 (l. 681): "We choose a splitting … for both windows". Cosmetic.** The intervals of a splitting have the length 6K′, and K′ differs for (u₀,v₀) and (u₁,v₁). *Replace by:* "For each of the two windows we choose a splitting with all 𝖨_h in (u₁+20K_S,v₁−20K_S]."

**D6. Definition of a gap (l. 614). Cosmetic.** For α = 5N₀, ω_g = ∞ there is no time in the gap. This never occurs in the proof; add "α < 5N₀".

**D7. Notation. Cosmetic.** ω_c is the right end of g_c in Case 3 and the first 1-free time after u in Proposition 6.2; in Case 3.1 both objects are present. t is the right end of j and also the name of the functions t(R̂,ν′). In Proposition 5.8 "type N" means Π_i = N^⊥.

**D8. (B2) and Proposition 6.2: the frames are not needed. Optional; no error.** See the second derivation in §9: with 𝗋 = 𝗍_{i_c+1} instead of [𝐑] the right datum is R̂ alone, and the factor 𝗁^{-1} disappears.

Nothing in Section 6 or in 5.4 to 5.7 refers to the text for d = 4. The phrases "as in" are all internal ("as in 6.2", "as in (6.2)", "as in the proof of (B2)", "as in the proof of Lemma 5.1(b)"); apart from D3 and D4 I found them justified.

## 2. Truncated orbits (6.1)

*Range.* Y_{i₁}^\* has the range (i₁−K_\*,i₁], X_{i₂}^\* has (i₂,i₂+K_\*], and Y_i^\*,X_i^\* for i₁ ≤ i ≤ i₂ stay in (i₁−K_\*,i₂+K_\*]. For i₁ < K_\* the point y enters, and the range begins at a negative number, as the definition of ranges allows. 5N₀+K_S < n.

*Points.* |Y_{i₁}^\*−y_{i₁}| ≤ Cϱ_\* and |Y_{i₁}^\*−p_{e_{i₁+1}}| ≥ c₂/4, so the contraction of (e_{i₁+1}⋯e_i)^{-1} gives |ŷ_i−y_i| ≤ Cϱ_\*r^{i−i₁}; in the same way for x̂_i.

*Planes.* 𝗈(e_{i+1},·) has at y_{i+1} a Lipschitz constant of order 1/r, but as a function of y_i = e_{i+1}(y_{i+1}) it is O_e^TR_{y_i−p_e}, with a bounded Lipschitz constant. The step errors sum to CΣϱ_\*r^{i−i₁} ≤ C′ϱ_\*, in both directions of time, because all maps are orthogonal.

*Hats.* For 𝗍̂_i: Y_i^\*,X_i^\* ∈ L^{[w]} gives y_i,x_i ∈ L^{[2w]}, so L is admissible in the definition of 𝗍_i; Lemma 4.1 gives 𝗍̂_i = 𝗍_i up to Cw^{2/5}. For Π̂_i: y_i,x_i ∈ Σ^{[w⁴]} ⇒ ŷ_i,x̂_i ∈ Σ^{[w⁴+Cϱ_\*]} ⊂ Σ^{[2w⁴]} ⇒ Π̂_i exists ⇒ y_i,x_i ∈ Σ₁^{[2w⁴+Cϱ_\*]} ⊂ Σ₁^{[w^{7/2}]} ⇒ Π_i exists, and Π̂_i = Π_i up to Cw² (5.6). Exceptional set: w^{β/21}+Cw^{ω₁} ≤ w^{ω₁/2}. The direction of use is always right: a statement that is wrong on 𝒬 is wrong for *every* path, and it is refuted for most failing paths; a true statement is transferred to the orbit for most paths. If a time i belongs to two statements 𝖽(i⁻,i), 𝖽(i,i⁺), the two hats come from different truncated orbits, but both are Π_i up to Cw².

## 3. Classes, compatibility, (6.1), (6.2a)

(6.1): for a small class by (3.5); for a good window by definition; 𝖬^{-1} = r^{K′} ≤ r^K. ε\* depends only on d and β. The number of functions is bounded in terms of N₀. A class is defined by prescribed values of finitely many functions, and which functions occur depends only on values already fixed. So Proposition 3.3 applies, and all functions have the prescribed values on the failing paths.

**Table of all final windows.** Two sets of a splitting have distance ≥ 6K′. So basic functions (length 2K) are compatible with every splitting, and this is not repeated. In Case 3 α = z for the first use of 6.1.

| # | class | window (u,v) | K′ | all 𝖨_h in | other functions and ranges | reason |
|---|---|---|---|---|---|---|
| 1 | Case 1; small after the basic functions | (0,N₀−2K) | 2K | middle | none | length 2K < 6K′ |
| 2 | small after "i is w_S-free" | (0,N₀−2K_S) | 2K_S | middle | (i−K_S,i+K_S] | length 2K_S < 6K′ |
| 3 | Case 2, some 𝖽 wrong, or small after 𝖽 | (u₀,v₀) | [K_S,K_S+K₄) | (u₁+20K_S,v₁−20K_S] | as 2; 𝖽: (i−K_S,i⁺+K_S] | lengths ≤ 2K_S+K₄ ≤ 3K_S < 6K′ |
| 4 | Case 2, all 𝖽 true | (u₁,v₁) | [2K_S,2K_S+3K₄) | the same | the same | the same |
| 5 | 6.1(A), 𝖺 wrong or small | (z,v₀) | [K,3K/2] | (z+20K,z+K₃−20K] | 𝖺: (t−1−K,v₁+K] | t−1−K ≥ z+K₃−20K: can meet only (v,∞) |
| 6 | (A), 𝖺 true | (z+K₈,v₁) | [3K/2+K₈,2K+K₈] | as 5 | 𝖺 | as 5 |
| 7 | (B0) | (z+K₈,v) | [K+K₈,2K+K₈] | as 5 | none | |
| 8 | (B1), 𝖻 wrong or small | (z+K₈,v) | as 7 | as 5 | 𝖻: (t−1−K,i_c+1+K] | as 5 |
| 9 | (B3), 𝖼 wrong or small; small by (6.2) in (B2) or (x2) | (z,v) | [K,2K] | as 5 | 𝖻,𝖼: (t−1−K,i_c+1+K] | as 5 |
| 10 | 3.1, (A^-), 𝖺^- wrong or small | (u₀,z′) | [K,3K/2] | (t−K₃+20K,t−20K] | 𝖻,𝖼; 𝖺^-: (u₁−K,z+1+K] | 𝖻,𝖼 start > t−19K: only (v,∞); z+1+K ≤ t−K₃+20K: only (−∞,u] |
| 11 | (A^-), 𝖺^- true | (u₁,t−K₈) | [3K/2+K₈,2K+4K₈] | as 10 | the same | as 10 |
| 12 | (B^-), first 1-free time after u is t | (u,t−K₈) | [K+K₈,2K+4K₈] | as 10 | 𝖻,𝖼 | as 10 |
| 13 | (B^-), 𝖻^- wrong or small | (u,t−K₈) | as 12 | as 10 | 𝖻,𝖼; 𝖻^-: (ω_c−1−K,z+1+K] | as 10 |
| 14 | 3.1, 𝖻^- true | (u,z′) | [K,2K] | as 10 | 𝖻,𝖼,𝖻^- | as 10 |
| 15 | 3.2.1, (Ã), 𝖺̃ wrong or small | (z̃,ṽ₀) | [K,3K/2] | (i_c+20K,i_c+K₃−20K] | 𝖻,𝖼; 𝖺̃: (ω_c−1−K,ṽ₁+K] | 𝖻,𝖼 end at i_c+1+K ≤ i_c+19K: only (−∞,u]; 𝖺̃ starts ≥ i_c+K₃−20K: only (v,∞) |
| 16 | 𝖺̃ true | (i_c+K₈,ṽ₁) | [3K/2+K₈,2K+4K₈] | as 15 | the same | as 15 |
| 17 | (B̃0); 𝖻̃ wrong or small | (i_c+K₈,ṽ) | [K+K₈,2K+4K₈] | as 15 | 𝖻,𝖼; 𝖻̃: (ω_c−1−K,ĩ_c+1+K] | as 15 |
| 18 | 𝖻̃ true (final, or small by (6.2)) | (z̃,ṽ) | [K,2K] | as 15 | 𝖻,𝖼,𝖻̃ | as 15 |
| 19 | 3.2.2 | (z^♯,ω_c) | 3K | (z^♯+20K,z^♯+K₃−20K] | 𝖻,𝖼: (t−1−K,i_c+1+K] | t > z^♯+2K₃: only (v,∞) |

So all functions are compatible with the splitting in every branch. The functions 𝖼̃ and the statements of 6.1 for a third gap are never used.

**(6.2a).** For a unit vector 𝗑 ∈ 𝗋: ⟨P_B𝗑,P_Bf⟩ = ⟨𝗑,f⟩−⟨P_{B^⊥}𝗑,f⟩, so it is ≤ 2ϵ in absolute value. The distance of P_B𝗑 from B∩(P_Bf)^⊥ is ≤ 2ϵ/|P_Bf| ≤ 2ϵ/σ, in total ≤ 3ϵ/σ. dim(B⊖𝗀) = (p+1)−1 = p = dim 𝗋, so inclusion up to 3ϵ/σ is distance ≤ 3ϵ/σ. For p ≥ 2 only one direction f of 𝗀 is used, and this is enough because 𝗋 has codimension 1 in B. Largest ratio found numerically: 1.85, 1.40, 1.26 for p = 1,2,3.

## 4. The two levels

*1-pure ⇒ 0-pure.* 25 steps w₁ → w₁^{4/5} → … → w₀ with Lemma 1.6: y_i,x_i ∈ L^{[2w₁]} lies inside the width 3w of the lemma at each step, which leaves room for the C/T-neighbourhood. The exceptional sets add up to Cw₀^{3ω₁/4} ≤ w₀^{ω₁/9}. The same L is used for Y_i^\*,X_i^\* ∈ L^{[w₁]} ⊂ L^{[w₀]}. Correct. The reverse form "0-free ⇒ 1-free" is what is used for i₀, z′, z̃.

*(6.2).* On an interval of 0-pure times 𝗍^{w₀} is constant up to Cw₀^{2/5}, and at 1-pure times 𝗍^{w₀} = 𝗍^{w₁} up to Cw₀^{2/5} (Lemma 4.1(b)). So orthogonality up to ½ is impossible outside sets of measure w₀^{β/21}+w₁^{β/21}, and |𝒬| ≤ w₀^{ω₁/8}+w₀^{β/21}+w₁^{β/21} ≤ w₀^{ω₁/9}. Correct (formulation: D4).

*(6.3)* is the transfer of 𝖻,𝖼 from the truncated orbit to the orbit; the exceptional set w^{ω₁/2}+w^{β/21} ≤ w^{ω₁/3} is right.

At the scale K one has exactly w₀^{ω₁} = 𝗁^{10⁴}, so w₀^{ω₁/8} = 𝗁^{1250} and 𝗁^{-2500}w₀^{2ω₁/5} = 𝗁^{1500} ≤ w₀^{ω₁/7}. So Lemma 4.2 may be used at the level w₀ with the index sets that occur (≤ 𝗁^{-150}, 2𝗁^{-100}, 2𝗁^{-2000}).

## 5. Proposition 6.1

*Completeness.* J has K+1 times. Either two 1-free times of J have distance ≥ K/2, which is (A), or the 1-free times of J lie in an interval of length < K/2. Then more than K/2 times remain, in at most two intervals of 1-pure times, and one of these has ≥ K/4 elements; v is its last element, which is (B). J without 1-free times: (B). ω_g = ∞: J has no 1-free time (J lies to the right of α), so (B) with g_c = g, that is (B0). g_c exists because z is 1-free. The right end of g_c may be ∞; (B1) to (B3) do not use it. All times that occur are ≤ 4N₀.

*(A).* 𝖺 wrong: 𝖨 = [z+K₈,v₀−K₈] contains ω_g ≥ z+K₃ and v₁ ≤ v₀−K/2. Proposition 5.8 gives Π_{v₁} = Π_{ω_g} and 𝗍_{ω_g−1} ⊂ Π_{ω_g} up to 2w^{1/4}, and Σ with the width w⁴, so Π̂_{v₁} exists. 𝖺 true: Lemma 5.10 for u = z⁺ ∈ g (pure), v = v₁ (free): "not contained up to w^{1/10}" against w^{1/9}+Cw^{1/3}. Correct.

*(B0),(B1).* Lemma 5.2. Correct.

*(B2).* c = i_c satisfies Lemma 5.4 (i_c−z ≥ K₃, v−i_c ≥ K/4, i_c free, i_c+1,…,v pure). i₀ exists by (6.2) and 𝖻. *Known from the left at i₀:* N, by Proposition 5.5(c), because i₀ ≥ ω_g ≥ z+K₈; 𝗍_{ω_g−1}, because its value at y_{ω_g−1} is a function of this point and ω_g−1 < i₀. *Known from the right:* the p-plane with the value [𝐑] at y_v, because v−i₀ ≥ K/4 allows to replace q_𝐦 by q_𝐤 (error Cϱ^{1/4}𝗁^{-2p/β} ≤ ϱ^{1/6}). (6.2a) with ϵ = 3w^{1/7}, σ = ½w^{1/16} gives 18w^{9/112} ≤ w^{1/22} ≤ w₀^{12}. *Condition (R) at the level w₀:* i₀+1,…,i_c+1 are 0-pure, also if i₀ = i_c; the plane dir_{i₀+1}(L), L ∈ H_{w₀}, is 𝗍_{i_c+1}^{w₁} up to Cw₀^{1/3}. Measure: ≤ 2w₀^{ω₁/7} for pairs (path, 𝐑\*), every refined failing path has 𝐑\* of measure ≥ (𝗁₁/2)^p ≥ 𝗁, and 4𝗁^{-1}w₀^{ω₁/7}+w^{β/60} ≤ w₀^{ω₁/8}. Correct.

*(B3).* If ω_g > i_c−K₈, the interval [ω_g,i_c−K₈] is empty and 𝖼 is vacuously true. If it contains a 1-free time, then z+K₈ ≤ ω_g ≤ i_c−K₈, so ω_g ∈ 𝖨. 𝗍_g ⊂ Π_{ω_g} and 𝗍_g ⊂ N^⊥ exclude Π_{ω_g} = N (p ≥ 1). Correct.

## 6. Proposition 6.2: the mirror image in full

Scale K, w = w₁, ϱ = r^K, α ≤ ω_g−K₃, z^- = ω_g−K₈ ∈ [z−4K₈,z−K₈].

*Windows.* u ∈ J^-, v ∈ {z,z^-}: K′ = N₀−v+u ∈ [K,2K+4K₈], u ≥ K, v ≤ 4N₀. *Splitting:* (2k−1)·18K ≤ K₃−40K; u+18K ≤ z−N₀+20K ≤ ω_g−K₃+20K; (ω_g−20K)+18K ≤ z^-. *Ranges:* those of 𝖺^-,𝖻^- end at α+1+K ≤ ω_g−K₃+20K, so they meet only (−∞,u]; those of the earlier functions start at ω_g−19K or later, so they meet only (v,∞).

*Alternative.* As in §5: (A^-), or an interval of ≥ K/4 1-pure times in J^-; u is its *first* element. ω_g < ∞ is 1-free and > u+K/4, so ω_c exists and u+K/4 ≤ ω_c ≤ ω_g.

*(A^-), 𝖺^- wrong, (u₀,z) not good.* 𝖨 = [u₀+K₈,z−K₈]. u₁ is 1-free and < ω_g, so u₁ ≤ α; and α ≤ ω_g−K₃ ≤ z−K₈. So u₁,α ∈ 𝖨. Proposition 5.8 (first half of the last claim, i⁻ = α, i⁺ = ω_g): 𝗍_{α+1} ⊂ Π_α = Π_{u₁} up to 3w^{1/4}. So 𝖺^- is true for most refined failing paths, a contradiction.

*𝖺^- true, (u₁,z^-) not good.* u₁ is free, z^- ∈ g is pure. Second claim of Lemma 5.10: for most failing paths 𝗍_{z^-} is not contained in Π_{u₁} up to w^{1/10}. But 𝗍_{z^-} = 𝗍_{α+1} up to w^{1/3}, and 𝖺^- gives inclusion up to w^{1/9}+Cw^{1/3}. Contradiction. (The second claim of 5.10 in full: for Σ ∈ 𝒮_w° take the (y,l) ∈ 𝖣(𝐦) that belong to a non-exceptional failing path with y_u,x_u ∈ Σ^{[w^{7/2}]}, 𝗍_v ⊂ dir_u(Σ) up to w^{1/10}; U = dir(Σ,p_𝐦); G = O_𝐦[𝐑] for a long frame 𝐑. The chords a satisfy |P_{U^⊥}a| ≤ Cw^{7/2} and |⟨a,g⟩| ≤ ϱ^{1/2}w^{-1/100} on G, so they lie within Cw^{7/2} of the line U∩(P_UG)^⊥. Lemma 5.1(a) at u.)

*(B^-), (u,z^-) not good.* Lemma 5.2: 𝗍_u ⊥ 𝗍_{z^-} up to w^{1/5}. If ω_c = ω_g, then [u,ω_g) is 1-pure and 𝗍_u = 𝗍_{z^-}, a contradiction. If ω_c < ω_g, then ω_c ≤ α, 𝗍_u = 𝗍_{ω_c−1}, 𝗍_{z^-} = 𝗍_{α+1} up to w^{1/3}, so 𝖻^- is true.

*(B^-), 𝖻^- true, (u,z) not good.* Lemma 5.4′ with c′ = ω_c: ω_c−u ≥ K/4, z−ω_c ≥ ω_g−α ≥ K₃; so u° = ω_c, v° = z, N(𝐦) = O_𝐦W(𝐦).
1. ω_c−1 and α+1 are 1-pure, so 0-pure. If [ω_c,α] had no 0-free time, then 𝗍_{ω_c−1} = 𝗍_{α+1} up to Cw₀^{1/3}, against 𝖻^-, and 𝒬 would be small. Let i₀ be the *first* 0-free time in [ω_c,α].
2. For a long frame 𝐲 = ((y⁰,l⁰),…,(y^p,l^p)) of 𝖣(𝐦) let 𝗋 be the p-plane along the orbit of (y⁰;l⁰,𝐦,R) with the value [𝐲] at x_u. Then 𝗋 ⊂ N^⊥ up to 2ϱ^{1/10} (5.5(b)), 𝗋 = 𝗍_{ω_c−1} up to 2w^{1/4} (5.1(b)), 𝗋 ⊥ 𝗍_g up to 2w^{1/7} (𝖻^-).
3. *Left.* With 𝐥 = e_{u+1}⋯e_{i₀}, i₀−u ≥ K/4, l̂ = (y⁰;l⁰,𝐥), 𝐲\* = ((y^j,l^j))\_{1≤j≤p}, the value of 𝗋 at y_{i₀} is up to ϱ^{1/6} n(l̂,𝐲\*) = O_𝐥^{-1}span{J(y^j_u−p_𝐥)−J(y⁰_u−p_𝐥)}.
4. *Right.* i₀ ≤ α ≤ z−K₈, so N^x_{i₀} = t_{i₀}(R̂,ν′) up to w^{25} (5.5(c), ≤ 𝗁^{-150} indices). α+1 > i₀, so the value of 𝗍_{α+1} at x_{i₀} is up to Cw^{2/5} a function 𝗀(R̂).
5. If ‖P_{N^⊥}P_{𝗍_g}‖ > w^{1/16}, then (6.2a) at x_{i₀} with B = t_{i₀}(R̂,ν′)^⊥, 𝗀(R̂), ϵ = 3w^{1/7}, σ = ½w^{1/16} gives d(R_{x_{i₀}−y_{i₀}}n(l̂,𝐲\*), B⊖𝗀(R̂)) ≤ 19w^{9/112} ≤ w₀⁶.
6. Lemma 4.2 (L) at i₀ ≥ 1, level w₀: (y_{i₀},x_{i₀}) is w₀-free; ω_c−1,…,i₀−1 are 0-pure, so dir_{i₀−1}(L) = 𝗍_{ω_c−1} = 𝗋 up to 1/10. Measure of the pairs (path, 𝐲\*): ≤ 2w₀^{ω₁/7}.
7. The 𝐲\* have measure ≥ (𝗁₁/2)^p ≥ 𝗁 for every refined failing path. So outside measure 4𝗁^{-1}w₀^{ω₁/7}+w^{β/60} ≤ w₀^{ω₁/8} we have ‖P_{N^⊥}P_{𝗍_g}‖ ≤ w^{1/16}, that is 𝗍_g ⊂ N up to w^{1/16}. ∎

*What is not symmetric.* (1) A pure right end gives [𝐑] ⊂ N, a pure left end gives [𝐲] ⊥ N; so 6.1 ends with 𝗍_g ⊂ N^⊥ and 6.2 with 𝗍_g ⊂ N. (2) On the left a run of pure times need not be a gap (D4). (3) S^+ is known from the left, S^- from the right; so Lemma 5.11 speaks only about the gap to the right of v and the gap to the left of u, and the tree uses it only in this way (3.1: g_c right of z′; 3.2.1: g_a left of z̃). (4) The left data contain the point y with the measure μ; (5.1), Lemma 3.1(b) and Lemma 4.2(L) are formulated for this, and (L) needs i ≥ 1. (5) (B3) has no mirror image and none is needed. (6) The hypotheses z ≤ 3N₀ and z ≥ N₀ are different; both are satisfied (z < 2N₀, z̃ ≤ 3N₀, N₀ < z′ ≤ 3N₀). I tested the conventions of (1) and (3) numerically for p = 1,2,3 on exact bilinear configurations (`sign_test.py`).

## 7. The tree

*Completeness.* Case 1: no 1-free time in [0,N₀]. Otherwise every 1-pure time in [N₀,2N₀] lies in a gap, and either all these gaps are shorter than K₄ (Case 2) or not (Case 3). In Case 3: (A), (B0), 𝖻 wrong, 𝖼 wrong are finished; there remains t < ∞, i_c ≥ t, 𝖻 and 𝖼 true. Then i_c ≤ t+3K₈ (3.1) or > (3.2); in 3.2 (x1) or (x2), and |g_c| ≥ K₃ (∞ included) or < K₃. In (x2) t < i_c−2K₈ and i_c are 1-free, so g_a exists, and t ≤ i₁ ≤ i_c−K₈ lies in the range of 𝖼. The list is complete.

*Case 2.* u₀ < N₀+K₄, v₀ ≤ u₀+N₀−K_S < 2N₀, consecutive w_S-free times have distance ≤ K₄, u₁ ≥ u₀+K_S/2 ≥ u₀+K₄, so [u₁,v₁] ⊂ 𝖨. 𝖽 wrong contradicts Proposition 5.8. If all 𝖽 are true, Π_{u₁} = Π_{v₁} up to N₀·Cw, against Lemma 5.9 at both ends. Correct.

**Contradictions, dimensions, measures.** The failing paths have measure ≥ 𝗁₁³ ≥ 𝗁³, the refined ones ≥ 𝗁^{21}.

| place | incompatible statements | dimension count | exceptional set |
|---|---|---|---|
| L. 5.7(a) | two (p+1)-spheres through y_i,x_i with orthogonal directions | common part of dim 2 ≤ p+1, so (1.1) applies | w^β |
| P. 5.8, (B3) | 𝗍 ⊂ N and 𝗍 ⊂ N^⊥ | p ≥ 1 | 𝗁^{45}; w₀^{ω₁/8} |
| Case 1, (B0), ω_c = ω_g in 6.2 | 𝗍 = 𝗍′ and 𝗍 ⊥ 𝗍′ | p ≥ 1 | w^{β/60} |
| (A), 𝖺 true; (A^-) | 𝗍 ⊂ Π and all chords in U∩(P_UG)^⊥ | (p+1)−p = 1 ≤ p, so Lemma 5.1(a) applies | w^{ω₁/2} |
| Case 2 | Π = N and Π = N^⊥ | distance 1; needs p+1 independent chords (5.9) | w_S^{ω₁/2}, 𝗁^{45} |
| 3.2.1 (x1), 3.2.2 (x1) | 𝗍_{g_c} ⊂ Π_i and 𝗍_{g_c} ⊥ Π_i | p ≥ 1 | w₀^{ω₁/8}; 𝗁^{45} |
| (B2), 6.2 | 𝗋 = N⊖𝗍_g known from both sides | dim N−1 = p = dim 𝗋; no contradiction by dimension for any p, Lemma 4.2 is needed | w₀^{ω₁/7} |
| 3.1, 3.2.1 (x2), 3.2.2 (x2) | two orthogonal p-planes in one (p+1)-plane | 2p ≤ p+1 only for p = 1; Lemma 4.2 works for all p, for p ≥ 2 the count alone is enough | w₀^{ω₁/7} |

Two orthogonal p-planes in R^{2p+2} leave a complement of dimension 2; so 𝗍_g ⊥ 𝗍_{g_c} does not determine N, and the text never uses that it does. The Remark at l. 731 is correct, also in what it does not claim: (B2) and Proposition 6.2 need Lemma 4.2 for every p.

*The times at which Lemma 4.2 is used (level w₀):* (B2): last 0-free time in [ω_g,i_c], (R). 6.2: first 0-free time in [ω_c,α], (L). 3.1: z′ = last 0-free time in [t,i_c], (R). 3.2.1 (x2): z̃ = first 0-free time in [i₅,i_c], (L). 3.2.2 (x2): last 0-free time in [i₅,i_c], (R). In each case the free time lies strictly between the two gaps whose directions are compared, or at the end of one of them, and the plane 𝗋 of the next (previous) gap is the one on the correct side.

*Thresholds.* 𝖺: 3w^{1/4} ≤ w^{1/9}, w^{1/9}+Cw^{1/3} ≤ w^{1/10}. 𝖻: w^{1/5}+Cw^{1/3} ≤ w^{1/7}. 𝖼: 3w^{1/4}, 3w^{1/5} ≤ w^{1/18}. (6.4): 2w^{1/18}+3w^{1/4} ≤ w^{1/19}. All comparisons go in the right direction.

## 8. Programs and tables

**`tree_sim.py`** (own program, integers only). Patterns of the states 0-free, 1-free and 0-pure, 1-pure and w_S-free, pure; random and boundary-adapted (critical lengths ±2); all truth values of all statements; true lengths (K₈ = 1,2,3,1000; k = 1,2,3) and scaled-down lengths (K₈ ≥ K/40, the other lengths minimal). At each leaf: legal window, a splitting in the region of the text (leftmost, rightmost, random), compatibility of every range, and all index hypotheses of Lemmas 4.2, 5.4, 5.4′, 5.9 to 5.11, Propositions 5.8, 6.1, 6.2. **1 000 000 patterns: 0 failures**; all rows of the table in §3 are reached, also the rare ones (𝖼 empty, u before the first 1-free time, ω_c = ω_g in 6.2, small by (6.2)). `tree_mut.py`: 12 negative controls with one changed rule all produce failures; for example the last (first) 1-free time instead of the last (first) 0-free time in (B2), 6.2, 3.1, 3.2.1.

**Lengths, `lengths.py`: exact proof for all integers k ≥ 1, K₈ ≥ 1** (inequalities between polynomials in k and K₈ at the vertices of the parameter ranges; 92 inequalities, 1493 comparisons, all correct; negative controls fail). The complete list is in `lengths.txt`. The main ones:

| inequality | used for |
|---|---|
| (2k−1)·18K ≤ K₃−40K (difference (64k−22)K) | room for the 𝖨_h in 6.1, 6.2, 3.2.2 |
| (2k−1)·18K_S ≤ N₀−43K_S | room in Case 2 |
| K ≤ K′ ≤ 2K+4K₈ ≤ 3K; in Case 2 K_S ≤ K′ ≤ 2K_S+3K₄ ≤ 3K_S | windows |
| α+K₈+18K ≤ α+20K; (α+K₃−20K)+18K ≤ v; (ω_g−20K)+18K ≤ ω_g−K₈ | (3.6) |
| ω_g−1−K ≥ α+K₃−20K; i_c+1+K ≤ i_c+19K; α+1+K ≤ ω_g−K₃+20K | ranges |
| i₀ ≥ ω_g ≥ z+K₈; v−i₀ ≥ v−i_c ≥ K/4; i_c−z ≥ K₃ ≥ K/4 | (B2), Lemma 5.4 |
| i_c+1−z′ ≤ 3K₈+1 ≤ 4K₈; z̃−(i₅−1) ≤ K₈; i_c−z̃ ≤ 2K₈ | 5.11 in 3.1 and 3.2.1; hypotheses of 6.1 |
| z^♯+2K₃ ≤ z+2K+3K₃ < z+K₄ ≤ t; ω_c−t ≥ v−i_c ≥ K/4; i_c ≤ ω_c−K₈ | 3.2.2 |
| K_S/2 ≥ K₄; 2K_S+K₄ ≤ 3K_S | Case 2 |
| v ≤ 4N₀, ω_c < v+K₃ ≤ 4N₀, v−u ≥ N₀−3K_\* ≥ N₀/2 | windows |

**Exponents, `exponents.py`: exact proof for all p ≥ 1, both scales.** All comparisons are strict; the complete list is in `exponents.txt`. In the differences of exponents p occurs only through β = 10⁶pω₁ on the small side, through r ≥ 𝗁^{1/(1000d)} and through ω₁ ≤ 10^{-6}/p, so p = 1 is the worst case (the program checks this monotonicity exactly). At the scale K_S the exponents are affine in 1/y, w_S = ϱ_\*^y, so the two ends of the range b₁ ≤ y ≤ 5b₁/4 suffice. Here ϱ = w^{1/b₁} at the scale K, A = b₁/b₀ = 264.69…, and w₀^{ω₁} = 𝗁^{10⁴}.

| comparison | exponents |
|---|---|
| 5.5(b): w^{1/4}+Cw^{2/5}+ϱ^{1/10} ≤ w^{1/5} | 1/4 > 1/5 |
| 5.5(c): C(w^{30}+r^{K₈}+ϱ^{1/10}) ≤ w^{25} | r^{K₈} ≤ w^{80} |
| 5.9: w^{β/(100p)} ≤ cw^{ω₁}; Cw^{3−6/5−1/100} ≤ w^{3/2} | β/(100p) = 10⁴ω₁; 1.79 > 1.5 |
| 5.10: Cϱ^{1/2}𝗁^{-2p/β} ≤ w^{7/2}; Cw^{7/2} ≤ w^{6/5} | |
| 5.11: ϱ^{1/11} ≤ w⁸; r^{-12K₈}ϱ^{1/23} ≤ ϱ^{1/40} ≤ w | 1/23−12/1000 = 0.0315 > 0.025 |
| (A): w^{1/4} ≪ w^{1/9} ≪ w^{1/10}; (B1): w^{1/5} ≪ w^{1/7} | |
| (B2): 18w^{1/7−1/16} ≤ w^{1/22} ≤ w₀^{12} | 9/112 = 0.0804 > 0.0455; A/22 = 12.03 |
| (B2): 𝗁^{-2500}w₀^{2ω₁/5} ≤ w₀^{ω₁/7}; 4𝗁^{-1}w₀^{ω₁/7} ≤ w₀^{ω₁/8} | 3/20 > 1/7; 1/7−10^{-4} > 1/8 |
| (B3): w^{1/16},w^{1/5} ≪ w^{1/18}; (6.4): w^{1/18} ≪ w^{1/19} | difference 1/342 |
| 3.1: 18w^{1/7} ≤ w₀⁶; 3.2: 12w^{1/19} ≤ w₀⁶ | A/7 = 37.8; A/19 = 13.9 |
| (6.2): w₀^{ω₁/8}+w₀^{β/21} ≤ w₀^{ω₁/9} | |
| neglected sets: w₀^{ω₁/100} = 𝗁^{100} ≤ 𝗁^{22} | |

Only w₀⁶ is needed in Lemma 4.2, so the tight-looking condition A/22 > 12 has a factor 2 in reserve. The author's `checks/gap-even-dimensions/check_even.py` also runs without an error.

*Further tests (floating point, evidence only), `geom_tests.py`, p = 1,2,3:* errors of the truncated orbits ≤ 13ϱ; relations between planes independent of the time to 10^{-15}; Lemma 5.10 (chords near the line) and Lemma 5.9 (p+1 chords) with constants ≤ 2 and ≤ 7; dim of the common part in Lemma 5.7(a) equal to 2.

## 9. Second derivation of the most critical step, (B2)

I consider (B2) (and its mirror image) the most critical step: it is the only place where a contradiction rests on Lemma 4.2 for every p, and all later cases use its result. A derivation without frames:

Let 𝖻 be true, (z,v) not good, i₀ the last 0-free time in [ω_g,i_c], and 𝗋 := 𝗍_{i_c+1}, a p-plane along the orbit.
1. 𝗋 = 𝗍_v up to w^{1/3}, so 𝗋 ⊂ N up to 2w^{1/5} (5.5(b), statement on 𝗍_v), and 𝗋 ⊥ 𝗍_g up to 2w^{1/7} (𝖻).
2. *Right.* By 4.2 the value of 𝗋 at x_{i_c+1} is up to Cw^{2/5} a function of the point x_{i_c+1}. As i₀ ≤ i_c, this point and the letters e_{i₀+1},…,e_{i_c+1} belong to R̂ = (e_{i₀+1},…,e_n). So 𝗋^x_{i₀} = t(R̂) up to Cw^{2/5}. No further right data occur.
3. *Left.* N_{i₀} = n_{i₀}(l̂,ν) up to w^{25}, and the value of 𝗍_{ω_g−1} at y_{i₀} is 𝗀(l̂) up to Cw^{2/5}.
4. If ‖P_NP_{𝗍_g}‖ > w^{1/16}, then at y_{i₀} the plane 𝗋 is contained in n_{i₀}(l̂,ν) up to 3w^{1/5} and orthogonal to 𝗀(l̂) up to 3w^{1/7}, and ‖P_{n_{i₀}}P_𝗀‖ ≥ ½w^{1/16}. So (6.2a) gives d(R_{x_{i₀}−y_{i₀}}(n_{i₀}(l̂,ν)⊖𝗀(l̂)), t(R̂)) ≤ 18w^{9/112}+Cw^{2/5} ≤ w₀⁶.
5. (R): i₀+1,…,i_c+1 are 0-pure, so dir_{i₀+1}(L), L ∈ H_{w₀}, equals 𝗍^{w₁}_{i_c+1} = 𝗋 up to Cw₀^{1/3}. Lemma 4.2 for ≤ 𝗁^{-150} indices ν: these paths have measure ≤ w₀^{ω₁/7}.

So 𝗍_g ⊂ N^⊥ up to w^{1/16} outside a set of measure ≤ w₀^{ω₁/7}+Cw^{β/60}+Cw₀^{β/21} ≤ w₀^{ω₁/8}. This confirms (B2) with a slightly better exceptional set. The meaning is clear: 𝗋 has codimension 1 in N, so one vector of 𝗍_g with a component in N fixes 𝗋 from the left; but at the last 0-free time before a gap its direction, seen from the left, spreads.

*Second look at Case 3.2.* For p ≥ 2, (x2) is contradictory without Lemma 4.2: 𝗍_{g_a},𝗍_{g_c} would be p-planes, orthogonal up to w^{1/19}, both contained up to 4w^{1/4} or 2w^{1/16} in one (p+1)-plane (N^⊥ in 3.2.1, Π in 3.2.2), and 2p > p+1. For p = 1 the two lines fill the plane, and the only contradiction is Lemma 4.2; there the choice "first 0-free time" (3.2.1) and "last 0-free time" (3.2.2) is forced by the side from which the plane is known: X_{z̃}^\* and 𝗍_{i_c+1} are right data, dir_{i₅}(Σ) and 𝗍_{i₅−1} are left data.

## 10. Second reading of 5.4 to 5.7

*5.4, Prop. 5.5.* Measure of the refined failing paths: 𝗁₁³ or (𝗁/2)𝗁^{18}𝗁₁, ≥ 𝗁^{21}. (a): the value of N at y_v is O_𝐦^{-1}N(𝐦) up to Cr^{v−u}. (b): long frames exist by (i) in 5.1. (c): |X_u^{\*\*}−p_𝐦| ≤ Cr^{K₈} ≤ Cw^{80}, ϵ = w^{60}; (1.10) holds since c𝗁^{18} ≥ 𝗁^{100}; the letters of X_u^{\*\*} belong to l̂ for i ≥ u+K₈; at a pure end the sets 𝓟°, 𝓟°′ are used with c, c′. Correct.

*L. 5.7.* (a) dim S₁ = 2 ≤ p+1; 4𝗁^{-4000}·Cw^{3β} ≤ w^β. (b) is Lemma 4.3 with |i−j| = 1, r^{-3}w^{7/2} ≤ w. The exceptional set w^{β/6} is right, because the proof treats every admissible Σ ∈ 𝒮_w°; that Π_i does not depend on Σ holds only outside the larger set of 5.6 (measure ≤ Cw^{ω₁}), which is always negligible. Correct.

*P. 5.8.* On 𝖨 both functions of 5.5(c) exist, so Lemma 5.6 applies at every free i ∈ 𝖨. A change of the type between consecutive free times contradicts 5.7(a), or puts a p-plane (p ≥ 1) into N and N^⊥. Correct.

*L. 5.9.* (i) of 5.1 with s = w^{1/(100p)} for p chords and Lemma 5.1(a) for the last one; the inverse triangular matrix has norm ≤ Cw^{-1/100−6/5}. Correct for every p.

*L. 5.10.* For all p the chords lie near one *line*, so Lemma 5.1(a) applies (a line lies in a p-plane). Correct; the second claim is written out in §6.

*L. 5.11.* ϵ = ϱ^{1/11} ≤ w⁸; (1.10) from m^+(𝖣₁′) ≥ 𝗁^{18}, where (4.4) takes care of the C/T-neighbourhood; Lemma 4.3 with |i−j| ≤ 4K₈. Y_v^\* is a left datum, X_u^\* a right datum. Correct.

## 11. Interface, list 8.5, limits of this audit

*Interface.* In my part no external note is quoted; all quotations are internal, and I compared each with the statement quoted: (3.1) to (3.6), Propositions 3.2 and 3.3, Lemma 3.1, 4.1, 4.2 (both conditions, and the version with ≤ 𝗁^{-2500} pairs of indices), 4.3, (4.2) to (4.4), Lemmas 5.1 to 5.6 and 5.4′, Lemmas 1.1, 1.4 to 1.6. The hypotheses hold at every place, for every p ≥ 1. No constant of Section 6 is used before it is chosen, and none depends on Γ except through C, c and T₀.

*List 8.5.* A word-by-word comparison of 5.4 to 6.5 with the text for d = 4 (made after the audit) shows, besides changes of dimension, only the changes of items 2, 3, 5 and 6 of the list and three harmless ones that are not listed: the exponent 1/16 became 1/7 in Case 3.1 (stronger and correct), a sentence on exceptional sets in (B2), and the Remark after the tree.

*Attempts to break the statements* (all failed): i_c = ω_g; i_c = t; z′ = t; z̃ = i_c = α; i₅ = i_c; gaps up to ∞; J or J^- without free times; u before the first 1-free time; k = 1, K₈ = 1; jumps of B⊖𝗀; exchange of N and N^⊥ at one end; a time that is free only at the level w₁.

*Not checked by me:* the proofs in Sections 1 to 4, of Lemmas 5.1 to 5.6, Section 7, the theorems and corollaries. The simulation and the floating-point tests are evidence only. `lengths.py` and `exponents.py` use exact arithmetic and cover all k, K₈ and p; I also checked the entries of the tables in §8 by hand.

## 12. Programs

In `checks/gap-even-dimensions-audit-d`, with their outputs: `tree_sim.py` (`sim_11.txt` to `sim_14.txt`), `tree_mut.py` (`tree_mut.txt`), `lengths.py` (`lengths.txt`), `exponents.py` (`exponents.txt`), `geom_tests.py` (`geom_tests.txt`), `sign_test.py` (`sign_test.txt`).
