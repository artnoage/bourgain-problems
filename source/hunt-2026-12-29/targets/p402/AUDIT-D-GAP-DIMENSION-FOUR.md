*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-GAP-DIMENSION-FOUR.md` (Section 6 and the second half of Section 5). [D3] is `NOTE-GAP-DIMENSION-THREE.md`, [C] is `NOTE-SPHERES-OF-HALF-DIMENSION.md`, [E] is `NOTE-EVEN-DIMENSIONS.md`, [O] is `NOTE-GAP-ODD-DIMENSIONS.md`, [U] is `NOTE-ODD-DIMENSIONS.md`, ALLDIM is `NOTE-EVERY-DIMENSION.md`, P402 is `NOTE.md`, all in this folder. The findings F1 to F4 are corrected in the published version; the remarks R1 to R4 ask for no change. The formulas of the report, typed in LaTeX, are written in plain characters here. sha256 of the original report: 75d9bf2608c52e80aab7b6ce913b2156c3a0cd5db058766a53d3ab697a70016c.*

# Audit D of `NOTE-GAP-DIMENSION-FOUR.md`: Section 6 (the decision tree), with a second reading of 5.5 and 5.7–5.11

Object: the first version of `NOTE-GAP-DIMENSION-FOUR.md` (sha256 35fae4a0…). Sections 1–4 and Lemmas 5.1–5.6 were used as given; I read them for their exact hypotheses. I consulted no reports of other readers of this text.

## 1. Result

**Part D as a whole: VALID WITH MINOR FIXES.** I derived every step again, in two full passes, and compared the report with the text once more at the end. I found no mathematical error and no gap, so no repair was needed. The fixes are four small points of wording (F1–F4). None of them changes an estimate, a constant or a branch of the tree. Given Sections 1–4 and Lemmas 5.1–5.6, Section 6 proves Proposition 3.2.

| Item | Verdict |
|---|---|
| 6.1 (truncated orbits, statements over an interval, hats) | VALID WITH MINOR FIXES (F1) |
| 6.2 (classes, finished and small classes, (6.1), basic functions, gaps, two levels, (6.2)) | VALID |
| Proposition 6.1: (A), (B0), (B1), (B2), (B3), windows, splittings, ranges | VALID |
| Proposition 6.2: (A⁻), (B⁻), windows, splittings, ranges | VALID WITH MINOR FIXES (F2, F3) |
| Case 1 | VALID |
| Case 2 | VALID |
| (6.3), (6.4) | VALID |
| Case 3.1 | VALID |
| Case 3.2.1, (x1) and (x2) | VALID |
| Case 3.2.2, (x1) and (x2) | VALID |
| Section 6 as proof of Proposition 3.2 | VALID WITH MINOR FIXES |
| Proposition 5.5 | VALID |
| Lemma 5.7 | VALID |
| Proposition 5.8 | VALID WITH MINOR FIXES (F4) |
| Lemma 5.9 | VALID |
| Lemma 5.10 | VALID |
| Lemma 5.11 | VALID |

## 2. Findings

**F1 (6.1, definition of 𝗍̂_i and Π̂_i). Minor.** They are "defined by dir(L,ŷ_i)", but Lemma 1.1(a) fixes dir(L,y) only up to an error Cϵ. So the truth values of 𝖺, 𝖻, 𝖼, 𝖽 are not yet functions of the path, and the sentence on their range has no exact meaning.
*Corrected text:* "In 6.1 we fix one representative of dir(L,y): with L°=R𝐯(y)+(L∩(P_L𝐯(y))^⊥) let dir(L,y) be the U with F(y,U)=L°∩F(y,R⁴) (and a fixed subspace, if this is not defined). This is a Borel function of (L,y) alone, and by the proof of Lemma 1.1(a) it is admissible there."
Nothing else changes.

**F2 (statement (6.2), used in Proposition 6.2). Minor.** (6.2) is stated for two gaps. In (B⁻) it is used at the time ω_c−1, which lies in no gap if u comes before the first 1-free time. This really occurs, for example in Case 3.1 when z is the first 1-free time. The proof covers it (the text says "as in (6.2)"); the statement does not.
*Corrected text:* "(6.2) Let i₁<i₂ be 1-pure on 𝒬 with no 0-free time between them. If 𝗍_{i₁} ⊥ 𝗍_{i₂} up to ½ for all paths in 𝒬 outside a set of measure ≤ w₀^{ω₁/8}, then 𝒬 is small." The proof is the same. For two gaps take i₁=ω−1, i₂=α′+1.

**F3 (6.4 and 6.5, notation). Cosmetic.** ω_c is the right end of g_c in Case 3, and the first 1-free time after u in Proposition 6.2. In Case 3.1 both are in force. *Correction:* rename the second one, for example ω_u (I do this below).

**F4 (Proposition 5.8, last claim). Minor.** The claim on consecutive free times i^-<i^+ is also used when one of them lies outside 𝖨: in 6.1(A), (B3), in 6.2(A⁻) and in Case 3.2.2. The hypothesis of 5.8 says only for times in 𝖨 that they are free or pure on 𝒬.
*Corrected text:* "if i^-<i^+ are w-free on 𝒬, i^+−i^- ≥ 2, and all times between them are w-pure on 𝒬". In Section 6 this always holds, because the basic functions are constant.

Remarks that need no change:

- **R1.** The proofs of 6.1 and 6.2 use that 𝒬 is not small, which is not among their hypotheses. At the scale K it is automatic: if a window is not good for 𝒬, all failing paths lie in 𝒬, so |𝒬| ≥ 𝗁³>w₀^{ω₁/9}. At the scale K_S this argument would fail, but there the text assumes that 𝒬 is not small.
- **R2.** Lemma 5.7 holds for every admissible choice of Σ, Σ′. So the exceptional set of 5.6 need not be added to its bound w^{β/6}.
- **R3.** In Case 3.1 the bound Cw^{1/16} could be Cw^{1/7}.
- **R4.** The chords b, the words R̄ and the factor 4𝗁^{-1} in (B2) are not needed; see Section 4.

## 3. The parts one by one

### (a) Truncated orbits

- *Orbit.* (e_{i₁+1}⋯e_i)^{-1} contracts by Cr^{i−i₁} near y_{i₁} and Y^\*\_{i₁}, so |ŷ_i−y_i| ≤ Cϱ_\*r^{i−i₁}. In the same way |x̂_i−x_i| ≤ Cϱ_\*r^{i₂−i}.
- *Transport of planes.* One step is the matrix O_e^{-1}R_{y−p_e}, Lipschitz in y for |y−p_e| ≥ c₂/4. The errors form a geometric series with sum ≤ Cϱ_\*.
- *Lines.* If Y_i^\*,X_i^\* ∈ L^{[w]}, then y_i,x_i ∈ L^{[2w]}, and Lemma 4.1(a) gives 𝗍̂_i=𝗍_i up to Cw^{2/5}.
- *Planes Π.* [2w⁴] for the hats lies in [w^{7/2}] for the orbit, and [w⁴] for the orbit lies in [2w⁴] for the hats. With Lemma 1.4(b), Π̂_i=Π_i up to Cw².
- *Exceptional sets.* They are those of Lemma 4.1 and of 5.6, together ≤ w^{β/20}+Cw^{ω₁} ≤ w^{ω₁/2}. They do not depend on the interval or on 𝒬.
- *Ranges.* Correct. If i₁<K_\*, then Y^\*\_{i₁}=y_{i₁}, the lower end is negative, and by the convention of 3.2 the function may depend on y.

### (b) Compatibility in every branch

Basic functions have ranges of length 2K<6K′ ("w_S-free": 2K_S<6K′), so they fit every splitting. For the others the table gives the interval ("zone") that contains all 𝖨_h.

| Branch | Windows (u,v) | K′ | Zone | Other functions and ranges | Reason |
|---|---|---|---|---|---|
| Case 1 | (0,N₀−2K) | 2K | middle of the window | none | – |
| Case 2 | (0,N₀−2K_S), if small after "w_S-free"; (u₀,v₀); (u₁,v₁) | 2K_S; [K_S,K_S+K₄]; [2K_S,2K_S+3K₄] | any splitting for the first window; (u₁+20K_S,v₁−20K_S] for the other two | 𝖽: (i−K_S,i^++K_S] | length ≤ 2K_S+K₄ ≤ 6K′ |
| Case 3, first use of 6.1 (α=z) | (z,v₀), (z^+,v₁), (z^+,v), (z,v) | [K,2K+K₈] | (z+20K,z+K₃−20K] | 𝖺: (t−1−K,v₁+K]; 𝖻, 𝖼: (t−1−K,i_c+1+K] | right of the zone |
| 3.1 (6.2 with z′, ω_g=t) | (u₀,z′), (u₁,t−K₈), (u,t−K₈), (u,z′) | [K,2K+4K₈] | (t−K₃+20K,t−20K] | 𝖻, 𝖼; 𝖺⁻: (u₁−K,z+1+K]; 𝖻⁻: (ω_u−1−K,z+1+K] | 𝖻, 𝖼 right; 𝖺⁻, 𝖻⁻ left |
| 3.2.1 (6.1 with z̃,g_c) | (z̃,ṽ₀), (i_c+K₈,ṽ₁), (i_c+K₈,ṽ), (z̃,ṽ) | [K,2K+3K₈] | (i_c+20K,i_c+K₃−20K] | 𝖻, 𝖼; 𝖺̃: (ω_c−1−K,ṽ₁+K]; 𝖻̃: (ω_c−1−K,ĩ_c+1+K] | 𝖻, 𝖼 left; 𝖺̃, 𝖻̃ right |
| 3.2.2 | (z^♯,ω_c) | 3K | (z^♯+20K,z^♯+K₃−20K] | 𝖻, 𝖼 | right, as t>z^♯+2K₃ |

A range left of the zone can meet only (−∞,u], and one right of it only (v,∞). So all functions are compatible in every branch.

*Small classes.* A class that becomes small is finished with a window of the step in which its last function was introduced, so the same row applies. In 3.2 (x2) no new function is introduced, and the last window is (z,v).

*(6.1)* is correct: 𝖬^{-1} ≤ r^K, w₀^{ω₁/9}=T^{-Kb₀ω₁/(9N₀)}, and the factor ½ in ε^\* absorbs C. ε^\* depends only on η.

### (c) The two levels

- *1-pure implies 0-pure.* Let y_i,x_i ∈ L^{[2w₁]}, L ∈ H_{w₁}. Lemma 1.6 is applied 25 times to the same L, at the levels w₁^{(4/5)^j}. Outside measure Cw₀^{3ω₁/4} this gives L ∈ H_{w₀}, and Y_i^\*,X_i^\* ∈ L^{[w₁]} ⊂ L^{[w₀]}. So a class with a time that is 1-pure and 0-free is small.
- *Remark on two levels.* On an interval of 0-pure times whose ends are 1-pure, 𝗍^{w₁}\_{i₁}=𝗍^{w₀}\_{i₁}=𝗍^{w₀}\_{i₂}=𝗍^{w₁}\_{i₂} up to Cw₀^{1/3}, by Lemma 4.1(b),(a),(b). Lemma 4.1(b) needs w₁ ≥ w₀^{1000}; here A<265.
- *(6.2).* |𝒬| ≤ w₀^{ω₁/8}+w₀^{β/21} ≤ w₀^{ω₁/9}. Correct.

### (d) Proposition 6.1

- **(A).** ω_g,v₁ ∈ 𝖨=[z+K₈,v₀−K₈]. "𝖺 wrong" contradicts 5.8 (2w^{1/4}+… ≤ w^{1/9}). "𝖺 true" contradicts 5.10 (w^{1/9}+… ≤ w^{1/10}).
- **(B0), (B1).** Lemma 5.2 makes the lines at z^+ and v orthogonal up to w^{1/5}. In (B0) both times lie in g, so the lines agree up to w^{1/3}. In (B1) the orthogonality gives 𝖻 (w^{1/5}+… ≤ w^{1/7}), against "𝖻 wrong".
- **(B2).** By (6.2) and 𝖻 the last 0-free time i₀ ∈ [ω_g,i_c] exists.
  - Known from the left at i₀: N, by 5.5(c), since i₀ ≥ ω_g ≥ z+K₈; and 𝗍_g, since its value at y_{ω_g−1} is up to Cw^{2/5} a function of y_{ω_g−1}.
  - Known from the right: 𝗍_{g_c}, in the text through the chords b. It lies in N and is orthogonal to 𝗍_g.
  - If |P_N𝗍_g|>w^{1/16}, these relations fix 𝗍_{g_c} from the left up to Cw^{1/7−1/16}=Cw^{9/112} ≤ w^{1/22} ≤ w₀^{12}.
  - Condition (R) at the level w₀: i₀+1,…,i_c+1 are 0-pure, the last one because it is 1-pure. So dir_{i₀+1}(L), L ∈ H_{w₀}, is 𝗍_{g_c} up to Cw₀^{1/3}.
  - Lemma 4.2 bounds the pairs (path, R̄) by 2w₀^{ω₁/7}, and the paths by 4𝗁^{-1}w₀^{ω₁/7}+w^{β/60} ≤ w₀^{ω₁/8}.
- **(B3).** If ω_g>i_c−K₈, there is no time to test, so 𝖼 is true and cannot be wrong. Otherwise ω_g ∈ 𝖨, and (B2) excludes Π_{ω_g}=N.
- **Completeness.** If the free times of J lie in an interval of length <K/2, one of the two outer parts of J has more than K/4 pure times. If J has no free time, v is its last element. If ω_g=∞ or ω_g>v, then g_c=g, which is (B0). All windows end before 4N₀, so nothing happens near 5N₀; only the right end of a gap may be ∞.

### (e) Proposition 6.2: the mirror image in full

*Windows.* u ∈ J^-, right end z^- or z, with z−z^- ∈ [K₈,4K₈], so K ≤ K′ ≤ 2K+4K₈. Also u ≥ z−N₀+K ≥ K and z ≤ 4N₀. The zone is (ω_g−K₃+20K,ω_g−20K], of length ≥ 60kK. (3.6) holds because ω_g−20K+18K ≤ z^- and u+18K ≤ ω_g−K₃+20K.

*Ranges.* Those of 𝖺⁻ and 𝖻⁻ end at α+1+K ≤ ω_g−K₃+20K, left of the zone. Those of the earlier functions lie in (ω_g−19K,∞), right of it.

**(A⁻)** u₁ ≤ α, because u₁<ω_g is 1-free. So u₁,α ∈ 𝖨=[u₀+K₈,z−K₈].

- *𝖺⁻ wrong, (u₀,z) not good:* by 5.8 Π_{u₁}=Π_α up to 2w^{3/2} and 𝗍_{α+1} ⊂ Π_α up to 2w^{1/4}. So 𝖺⁻ is true, a contradiction.
- *𝖺⁻ true, (u₁,z^-) not good:* u₁ is free and z^- ∈ g is pure. By 5.10 𝗍_{z^-} ⊄ Π_{u₁} up to w^{1/10}, but 𝗍_{z^-}=𝗍_{α+1} ⊂ Π_{u₁} up to 2w^{1/9}.

**(B⁻)** Let ω_u be the first 1-free time after u (the ω_c of the text).

- *ω_u=ω_g:* then α<u, both ends of (u,z^-) lie in g, and Lemma 5.2 gives a contradiction.
- *ω_u<ω_g:* then ω_u ≤ α. All times u,…,ω_u−1 are 1-pure, so 𝗍_u=𝗍_{ω_u−1} up to w^{1/3}, whether or not a 1-free time precedes them.
- *𝖻⁻ wrong, (u,z^-) not good:* Lemma 5.2 gives 𝗍_{ω_u−1} ⊥ 𝗍_{α+1} up to w^{1/7}, so 𝖻⁻ is true, a contradiction.
- *𝖻⁻ true, (u,z) not good:*
  1. Lemma 5.4′ applies with c′=ω_u, since ω_u−u ≥ K/4 and z−ω_u ≥ K₃. So u°=ω_u, v°=z.
  2. By 5.5(b) 𝗍_{ω_u−1} ⊂ N^⊥ up to 2w^{1/5}. By 𝖻⁻ it is orthogonal to 𝗍_g up to 2w^{1/7}.
  3. If [ω_u,α] had no 0-free time, ω_u−1,…,α+1 would be 0-pure and 𝒬 small (F2). Let i₀ be the first 0-free time there.
  4. Known from the right at i₀: N^⊥, by 5.5(c), as u ≤ i₀ ≤ α ≤ z−K₈; and 𝗍_{α+1}, as α+1>i₀.
  5. Known from the left: 𝗍_{ω_u−1}. In the language of chords it is O_{𝐠}^{-1}R(J(y_u−p_{𝐠})−J(ȳ_u−p_{𝐠})), 𝐠=e_{u+1}⋯e_{i₀}, a function of the left data (l̂,ȳ,l̄). The error is ≤ Cr^{i₀−u}𝗁^{-2/η} ≤ ϱ^{1/6}, since i₀−u ≥ K/4.
  6. If |P_{N^⊥}𝗍_g|>w^{1/16}, then 𝗍_{ω_u−1} is within Cw^{9/112} ≤ w₀⁶ of the line in N^⊥ orthogonal to P_{N^⊥}𝗍_g.
  7. (L) holds, because i₀ ≥ 1 and ω_u−1,…,i₀−1 are 0-pure. Lemma 4.2 at the level w₀ bounds these paths by w₀^{ω₁/8}, as in (B2). For the others 𝗍_g ⊂ N up to w^{1/16}. ∎

*What is not symmetric:*

- A gap needs a 1-free left end, so an initial pure stretch is not a gap (F2).
- Y_i^\* involves y for i<K, while X_i^\* is always given by letters. This only affects the convention on ranges.
- The right measure counts words, which gives the C/T-neighbourhoods in (5.1).
- u ≥ 0 has to be checked; it follows from the hypothesis z ≥ N₀.
- ω_g may be ∞ in 6.1, never in 6.2.
- N and N^⊥ change roles. Lemma 5.11 reaches only outwards (right of a free v, left of a free u); Cases 3.1 and 3.2.1 respect this.

### (f) The cases

**Completeness.** If Case 1 fails, every 1-pure time in [N₀,2N₀] lies in a gap. Either all these gaps are shorter than K₄ (Case 2), or one is not (Case 3). In Case 3, Proposition 6.1 finishes 𝒬 or leaves (B) with 𝖻, 𝖼 true and t ≤ i_c<∞. Then i_c ≤ t+3K₈ (3.1) or not (3.2). In 3.2 there is a 1-free time in [i_c−2K₈,i_c−K₈] (x1) or not (x2), and |g_c| ≥ K₃ (3.2.1) or not (3.2.2). If ω_c=∞, 3.2.1 ends at once in (B0). The list is complete.

**Case 2.** By Lemma 1.6 every 1-free time is w_S-free (exceptional set Cw₁^{3ω₁/4}); going from K_S to K letters costs only 2w_S+Cϱ ≤ w₁. So consecutive w_S-free times in [N₀,2N₀] differ by at most K₄, and v₁−u₁ ≥ N₀−3K_S.

- *Some 𝖽 wrong:* 5.8 for (u₀,v₀), with 𝖨 ⊃ [u₁,v₁], gives a constant type. So every 𝖽 is true up to 4w^{3/2}+Cw² ≤ w, a contradiction.
- *All 𝖽 true:* 5.9 gives Π_{u₁}=N^⊥ and Π_{v₁}=N, against Π_{u₁}=Π_{v₁} up to Cw.

**Final windows of Case 3.** The relations hold on the refined failing paths outside the set in the last column.

| Final case | Relations and errors | Contradiction | Neglected set |
|---|---|---|---|
| 3.1 | 𝗍_j ⊥ 𝗍_{g_c}: 2w^{1/7}; 𝗍_j ⊂ N: w^{1/16}; 𝗍_{g_c} ⊂ N: 3w^{1/4} | 𝗍_{g_c} known from the left at z′; Cw^{1/16} ≤ w₀^{16} | w₀^{ω₁/8}+w^{ω₁/3}+w^{β/6}+2w₀^{ω₁/7} |
| 3.2.1 (x1) | Π_i ⊥ 𝗍_{g_c}: 2w^{1/18}; Π_i=N^⊥: w; 𝗍_{g_c} ⊂ N^⊥: w^{1/16} | 𝗍_{g_c} in Π_i and orthogonal to it | w₀^{ω₁/8}+w^{ω₁/2}+w^{ω₁/3} |
| 3.2.1 (x2) | 𝗍_{g_a} ⊥ 𝗍_{g_c}: w^{1/19}; 𝗍_{g_c} ⊂ N^⊥: w^{1/16}; 𝗍_{g_a} ⊂ N^⊥: 3w^{1/4} | 𝗍_{g_a} known from the right at z̃; Cw^{1/19} ≤ w₀^{13} | w₀^{ω₁/8}+w^{ω₁/4}+w^{β/6}+2w₀^{ω₁/7} |
| 3.2.2 (x1) | Π_i ⊥ 𝗍_{g_c}: 2w^{1/18}; 𝗍_{g_c} ⊂ Π_{i_c}=Π_i: 3w^{1/4} | 𝗍_{g_c} in Π_i and orthogonal to it | 𝗁^{45}+w^{ω₁/3} |
| 3.2.2 (x2) | 𝗍_{g_a} ⊥ 𝗍_{g_c}: w^{1/19}; both in Π: 3w^{1/4} | 𝗍_{g_c} known from the left at i₀; Cw^{1/19} ≤ w₀^{13} | 𝗁^{45}+w^{ω₁/4}+2w₀^{ω₁/7} |

**Measures.** If (u,v) is not good for 𝒬, the refined failing paths lie in 𝒬 and have measure ≥ (𝗁/2)𝗁^{18}𝗁 ≥ 𝗁^{21}. The neglected sets in the table are <𝗁^{22}. So are those of the other windows:

- (A), (A⁻): 𝗁^{45}+w^{ω₁/2} if the statement is wrong, w^{β/60}+2w^{ω₁/2} if it is true.
- Case 1, (B0), (B1) and their mirror images: w^{β/60}+w^{ω₁/2}.
- (B3): w₀^{ω₁/8}+𝗁^{45}+w^{β/60}+w^{ω₁/2}.
- Case 2: 𝗁^{45}+2w^{ω₁/2}, with 𝗁 and w=w_S of the scale K_S.

(The paths without lines 𝗍_i, measure ≤ w^{β/21}, are excluded everywhere in addition.) So every contradiction is one for a set of paths of the right measure.

**Index conditions.**

- 3.1: i_c+1 ≤ z′+3K₈+1 ≤ z′+4K₈.
- 3.2: g_a is a gap, since i₅−i₁ ≥ K₈+2. In (x2) z̃−(i₅−1) ≤ K₈.
- 3.2.2: z<z^♯ and z^♯+2K₃ ≤ z+2K+3K₃<z+K₄ ≤ t. The times i,i₅,i_c lie in [t+K₈,ω_c−K₈], because i_c>t+3K₈ and i_c ≤ v−K/4.

**Thresholds.** Consistent. The exponents are 1/4>1/5>1/7>1/9>1/10>1/16>1/18>1/19>1/22, and each comparison goes from a larger to a smaller one.

### (g) The program

`tree_check.py` is written from the text alone. It uses exact integer times and run-length coded patterns, with the true lengths (K_S=10⁷kK, N₀=10⁴kK_S) and with scaled-down lengths, for k=1,2,3,5. It follows both truth values of every statement. At every end of a branch it checks the window, K′, (3.6), the compatibility of all ranges, and all index hypotheses of 4.2(R)/(L), 5.2, 5.4, 5.4′, 5.5(c), 5.7–5.11, 6.1 and 6.2.

- 6,400,000 random two-level patterns gave 12,429,053 ends of branches. Every branch occurred, with **0 failures**. Many thresholds were hit exactly.
- Propositions 6.1 and 6.2 alone, for general z and g up to the borders of their hypotheses: 320,000 patterns, 0 failures.
- Negative controls: nine deliberately wrong constants or choices are all detected. Examples are K₃−K, K₄=2K₃, a shifted J, 5K₈ in Case 3.1, and the first instead of the last 0-free time in (B2).
- `logic_check.py` tests the contradictions in the limit w→0, in exact arithmetic, over a finite family of lines and planes: no assignment survives in any final case. If one relation is left out in 3.1, 3.2.1 (x2) or 3.2.2 (x2), assignments do survive.

The programs test indices and linear algebra. They do not test the analytic lemmas.

### (h) Inequalities

`exponents.py` checks these in exact rational arithmetic (lengths for k<200); none is false. "a→b" means Cw^a ≤ w^b, so the left number must be the larger one.

| Place | Exponents | Numbers |
|---|---|---|
| 6.1 | 2w⁴+Cϱ_\* ≤ w^{7/2} | 4 > 3.5 |
| 6.2, measures | w^{ω₁/100},w₀^{ω₁/100} ≤ 𝗁^{100} ≤ 𝗁^{22} | from (3.1) |
| 6.2, two levels | Cw₀^{3ω₁/4} ≤ w₀^{ω₁/9} | 0.75 > 0.111 |
| (6.2) | w₀^{ω₁/8}+w₀^{β/21} ≤ w₀^{ω₁/9} | 0.125 > 0.111 |
| (A) | 1/4→1/9→1/10 | 0.25 > 0.111 > 0.1 |
| (B1) | 1/5→1/7 | 0.2 > 0.143 |
| (B2) | 1/7−1/16→1/22 | 0.0804 > 0.0455 |
| (B2), 𝗍_g from the left | 2/5−1/16→1/22 | 0.3375 > 0.0455 |
| (B2), measure | 𝗁^{-1}w₀^{ω₁/7} ≤ w₀^{ω₁/8}, in powers of 𝗁 | 10⁴/56=178>1 |
| (B3) | 1/16, 1/5→1/18 | 0.0625, 0.2 > 0.0556 |
| (6.4) | 1/18→1/19 | 0.0556 > 0.0526 |
| level w₀: (B2), 3.1, 3.2 | w^{1/22},w^{1/16},w^{1/19} ≤ w₀⁶ | A/22,A/16,A/19 = 12.03, 16.5, 13.9 > 6 |
| Case 2 | 3/2→1 | 1.5 > 1 |
| 4.2, union over indices | 𝗁^{-2500}w^{2ω₁/5} ≤ w^{ω₁/7} | 0.4 − 0.25 > 0.143 |
| 5.5(c) | 30,80→25; ϱ_\*^{1/10} ≤ w^{60} | true by (3.1) |
| 5.7(a) | r^{-2}w^{7/2} ≤ w^{10/3} ≤ w³ | 3.5 > 3.33 > 3 |
| 5.8 | 5N₀𝗁^{50}+… ≤ 𝗁^{45} | 50 > 45 |
| 5.9 | 3−6/5−1/50→3/2; 𝗁^{-2500}w^{ω₁} ≤ w^{ω₁/2} | 1.78 > 1.5; 0.75 > 0.5 |
| 5.10 | ϱ_\*^{1/2}w^{-1/100} ≤ w^{7/2} ≤ w^{6/5} | true by (3.1) |
| 5.11 | r^{-12K₈}ϱ_\*^{1/23} ≤ ϱ_\*^{1/40} ≤ w | 0.0315 > 0.025 |

| Place | Lengths | Remark |
|---|---|---|
| windows in 6.3, 6.4 | K ≤ K′ ≤ 2K+4K₈ ≤ 3K | 2.004 ≤ 3 |
| splitting | (2k−1)18K ≤ 60kK ≤ K₃−40K | equality on the right for k=1 |
| ends of the windows | K₈+18K ≤ 20K; 18K ≤ 20K−K₈; K₃ ≤ N₀−20K−3K₈ | |
| ranges | 1+K ≤ 19K (3.2.1); ω_g−1−K ≥ α+K₃−20K | |
| 5.4, 5.4′, 5.8 | K₃ ≥ K/4; v−i_c ≥ K/4 ≥ K₈ | v−i_c=K/4 occurs |
| 3.1 | 3K₈+1 ≤ 4K₈ | equality for K₈=1 |
| 3.2 | i_c−2K₈>t+K₈ | from i_c>t+3K₈ |
| 3.2.2 | 2K+3K₃<K₄; ω_c<3N₀+K₃ ≤ 4N₀ | |
| Case 1 | (2k+1)12K ≤ N₀−2K | |
| Case 2 | 2K_S+3K₄ ≤ 3K_S; K₄ ≤ K_S/2; (2k−1)18K_S+40K_S ≤ N₀−3K_S | |
| all windows | v−u=N₀−K′ ≥ N₀/2; v ≤ 4N₀; 5N₀+K_S ≤ n | |

## 4. Second derivation of the critical step: (B2) and Case 3.2 from one lemma

I regard (B2) and 3.2.2 (x2) as the critical steps. The following lemma gives all five uses of Lemma 4.2 in Section 6, without chords.

**Lemma S (spreading in a known plane).** Scale K, w=w₁. Let 𝓞 be a set of paths and 0 ≤ i<j ≤ 5N₀, such that on 𝓞 i is w₀-free, i+1,…,j are w₀-pure and j is w₁-pure. For ν in a set of ≤ 𝗁^{-2500} indices let P(l̂,ν) ∈ Gr(2,4) and a line f(l̂,ν) (also: its unit vector) be measurable functions of l̂=(y;e₁,…,e_i). Let ε₁+(ε₁+ε₂)/σ ≤ w^{1/21}. Then the paths in 𝓞 for which, for some ν, with values at y_i,
 |P_Pf| ≥ σ, 𝗍_j ⊂ P up to ε₁, 𝗍_j ⊥ f up to ε₂
have measure ≤ 2w₀^{ω₁/7}. The mirror image holds with j<i, i ≥ 1, j,…,i−1 w₀-pure, and P,f functions of R̂=(e_{i+1},…,e_n), with values at x_i.

*Proof.*

1. Let τ be a unit vector of 𝗍_j at y_i, p=P_Pτ, g=P_Pf/|P_Pf|. Then |τ−p| ≤ ε₁ and |⟨p,P_Pf⟩|=|⟨p,f⟩| ≤ ε₁+ε₂, so |⟨p,g⟩| ≤ (ε₁+ε₂)/σ.
2. As dim P=2, 𝗍_j has distance ≤ ε₁+(ε₁+ε₂)/σ ≤ w^{1/21} from the line n(l̂,ν) ⊂ P orthogonal to g. (If |P_Pf|<σ, let n(l̂,ν) be a fixed line.)
3. By 4.2 the value of 𝗍_j at x_j is, up to Cw^{2/5}, a function of x_j. The transport to x_i uses only e_{i+1},…,e_j and x_{i+1},…,x_j. So the value at x_i is, up to Cw^{2/5}, a function t(R̂).
4. Hence d(R_{x_i−y_i}n(l̂,ν),t(R̂)) ≤ w^{1/21}+Cw^{2/5} ≤ w₀⁶, since A/21>12.
5. The pair (y_i,x_i) is w₀-free by (4.4). By Lemma 4.1(a) at the level w₀ on i+1,…,j, and by 4.1(b) at j, the line dir_{i+1}(L), L ∈ H_{w₀}, is 𝗍_j up to Cw₀^{1/3}. So (R) holds.
6. Lemma 4.2 at the level w₀, summed over ν, gives w₀^{ω₁/7}. Add the exceptional sets of Lemma 4.1. ∎

| Use | i, j | P | f | ε₁, ε₂, σ |
|---|---|---|---|---|
| (B2) | i₀, i_c+1 | N, by 5.5(c) | 𝗍_g | 2w^{1/5}, 2w^{1/7}, ½w^{1/16} |
| (B⁻), mirror | i₀, ω_u−1 | N^⊥, by 5.5(c) | 𝗍_g | the same |
| 3.1 | z′, i_c+1 | dir(B), B ∈ 𝔖(Y^\*\_{z′}) | line of the gap (z,t) | 4w^{1/4}, 3w^{1/7}, ½ |
| 3.2.1 (x2), mirror | z̃, i₅−1 | dir(B), B ∈ 𝔖(X^\*\_{z̃}) | 𝗍_{g_c} | 4w^{1/4}, 2w^{1/19}, ½ |
| 3.2.2 (x2) | last 0-free i₀ ∈ [i₅,i_c], i_c+1 | dir_{i₅}(Σ), Σ ∈ 𝒮_w° | 𝗍_{g_a} | 4w^{1/4}, 2w^{1/19}, ½ |

For (B2), 5.5(b) gives 𝗍_{g_c} ⊂ N outside measure w^{β/60}, and 𝖻 gives ε₂. So the refined failing paths with |P_N𝗍_g|>w^{1/16} have measure ≤ 2w₀^{ω₁/7}+w^{β/60} ≤ w₀^{ω₁/8}. This confirms (B2) independently of the chord computation. The author may use the lemma to shorten the text, but need not.

## 5. Second reading of 5.5 and 5.7–5.11

- **5.5.** (a), (b) are 5.3, 5.4, 5.4′ together with 5.1(b).
  - (c), u free: p^\*=X_u^{\*\*} uses only K₈ letters, and |p^\*−p_{𝐦}| ≤ Cw^{80}. (1.10) holds with ϵ=w^{60}, because 𝗆^-(𝖣₁) ≥ 𝗁^{18}. So S^- is within w^{30} of one of ≤ 2𝗁^{-100} spheres that depend only on p^\*, and O_{e_{u+1}⋯e_i}^{-1} carries the plane to y_i with error Cr^{K₈}.
  - (c), u pure: the start is 5.4′(c) at c′. The functions t_i are the mirror image. In no case does n_i depend on letters after i, or t_i on letters up to i.
- **5.7.** (a) Lemma 1.1(d) with ϵ=w^{10/3}; measure C𝗁^{-4000}w^{3β}. (b) Lemma 4.3 with |i−j|=1, ϵ=w^{7/2}.
- **5.8.** 5.5(c) and 5.6 give Π_i ∈ {N,N^⊥} at each free i ∈ 𝖨. A change of type contradicts 5.7(a) for neighbours; otherwise it puts one line into both N and N^⊥. See F4.
- **5.9.** Two chords with |a₁| ≥ w^{1/100}, dist(a₂,Ra₁) ≥ w^{6/5} exist unless 𝖣_Σ has measure ≤ C₁w^{ω₁}. Both planes are then within w^{3/2} of their span.
- **5.10.** For fixed 𝐦 and Σ the direction g comes from one fixed chord. So all chords b of 𝖣_Σ′ lie near one line of the plane U, against 5.1(a). Only the freeness of the other end is used, so no c′ is needed, as stated.
- **5.11.** Y_v^\* depends only on 𝐦 and belongs to the left data. Lemma 1.5 applies with ϵ=ϱ_\*^{1/11}, and Lemma 4.3 with |i−j| ≤ 4K₈, because r^{-12K₈}ϱ_\*^{1/23} ≤ ϱ_\*^{1/40} ≤ w.

## 6. General points

- *Order of constants.* Section 6 introduces only ε^\*. The lengths K₃,K₄ are fixed in 3.1. All depend only on η. 𝒮_w° depends on Γ and T, not on 𝒬. No constant is used before it is chosen.
- *Strength of statements.* Apart from the missing hypothesis in F4, no sentence claims more than is proved.
- *Genericity.* I found no hidden assumption. The only non-degeneracy needed, |P_N𝗍_g|>w^{1/16}, is treated by cases.
- *Quoted results.* Section 6 quotes nothing external. 5.5–5.11 use [D3] only through Sections 1–4 and the identity [D3, (1.6)(iii)], which I compared; it holds in every dimension.
- *Simple examples.*
  - Λ on a circle: all times are pure, only Case 1 occurs.
  - Λ on a 2-sphere Σ, no heavy circles at the levels used: Case 2 with all 𝖽 true, and (u₁,v₁) is good because dir(Σ) cannot be both N and N^⊥.
  - No heavy circles and no strongly heavy 2-spheres: Π̂_i does not exist, every 𝖽 is wrong, and (u₀,v₀) is good.
  - If P in Lemma S were a 3-space, the conclusion would fail, because two orthogonal lines satisfy the relations. So d=4 is really used, as the closing remark of Section 6 says.
- *Numerics.* `geom_check.py` (double precision, not a proof) agrees with the estimates for truncated orbits, the formula for t(R̂,R̄) and its mirror image, the linear algebra of (B2), and the directions of S^± in a synthetic window that is not good. `dir_check.py` tests the formula in F1.

## 7. Limits

Sections 1–4, Lemmas 5.1–5.4′ and 5.6, and Section 7 of the text were not audited here. A defect there would affect Section 6. The programs check indices, exponents and linear algebra only.

Programs and outputs, in `checks/gap-dimension-four-audit-d`: `tree_check.py` (outputs `tree_check_big.txt`, `tree_check_props.txt`, `tree_check_mutants.txt`), `logic_check.py`, `exponents.py`, `geom_check.py`, `dir_check.py` with their `.txt` outputs.
