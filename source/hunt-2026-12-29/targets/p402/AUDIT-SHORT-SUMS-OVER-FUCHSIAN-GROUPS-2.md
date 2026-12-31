*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md` (Sections 0, 1, 5 and 6). It found no gap and no mathematical error. Its findings concern sentences that said more than is proved (F1, F2), one missing line on the uniformity (F3), and the wording; F1 to F9 are carried out in the published version. Where the first report has a finding on the same place, the two texts are combined, or one of them is used. The texts of its Section 7 for other notes and for the sheet of the problem are used there, as dated additions and in part in shorter form. The programs are in `checks/short-sums-2`. sha256 of the original report: 883e9927f171be40021d1aea5ac848317faaa3a043943f8dfbf56bb3052425d5.*

# Audit of `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, Sections 0, 1, 5 and 6 (auditor 2 of 2)

**Object.** First version, 30427 bytes, sha256 `90214422372e56194e3eb1c42c8b1ba3b472ef8cd7dcf7ee51035b9f48f94cba` (checked). My part: Sections 0, 1, 5, 6 line by line, Sections 2 to 4 as second reader. I read the whole text, OBS (sha256 `08f89041…`, the published version before the additions of 31 December 2026), and the arXiv source of [BD] = arXiv:1704.02909v2, Section 2 and Theorem 2 with its remarks. No search of the literature was made. I have not seen any other report on this text.

**Result.** I found no gap and no mathematical error. The proofs can stay as they are. Theorem S and both corollaries are correct. No constant is used before it is chosen, and ε depends only on the numbers named in the statements. For circles, Corollary 2 is the estimate that OBS, 4.1, asks for, with the uniformity asked for there; for this one line has to be added (F3). To be changed are sentences that say more than is proved, above all the last two sentences of Section 6, item 1 (F1), and one sentence of the introduction (F2).

## 1. Verdicts

| Place in the text | Verdict | See (this report) |
|---|---|---|
| (0.1)–(0.4) as quotations | VALID | (a) |
| Introduction and the rest of Section 0 | VALID WITH MINOR FIXES | F2, F5, F6, F7 |
| Lemma 1 | VALID | (a), 4.2 |
| Theorem S with Lemmas 2, 3, 4 (second reader) | VALID | Section 5 |
| Lemma 5 | VALID | (b) |
| Corollary 1 | VALID | (c), (d), 4.1 |
| Corollary 2 | VALID | (e), (f) |
| Section 6 | VALID WITH MINOR FIXES | F1, F3, F4, F8 |
| **My part as a whole** | **VALID WITH MINOR FIXES** | |

## 2. Findings, by seriousness

**F1. Section 6, item 1, last two sentences: too strong. Change before publication.**  
"… and the words 𝒲 are not an obstruction to a uniform gap. They only show that a proof has to use an estimate like Theorem S."

- Proved is a power saving for the sum over 𝒲 for y∈C_0 and for each *fixed* θ₀∈(0,½). For θ₀→0 the saving that the proof of Corollary 2 gives tends to 0 (κ₂=θ₀/2). For θ₀=0, the only value that occurs in the iteration of [D3] with L=3 (OBS, 4.2), neither (3) nor Corollary 2 gives a power of T.
- OBS speaks only of proofs that estimate classes of words separately. It names an alternative, cancellation between different classes (4.3), and says nothing about other proofs. So the words do not show what "a proof has to use".
- What such a proof needs is the last claim of Corollary 2, not the bilinear Theorem S with arbitrary coefficients.

*Corrected text:* "So for circles (p=1, δ₁<1) and every fixed θ₀∈(0,½) the uniform estimate that 4.1 of OBS asks for is true: for y∈C_0 the sum over 𝒲 has a uniform power saving. In this sense these words are no longer an obstruction to a proof that estimates classes of words separately. OBS still shows that such a proof has to contain an estimate like Corollary 2. For θ₀=0 (OBS, 4.2, the case L=3) neither (3) nor Corollary 2 gives a power of T."

**F2. Introduction, "Here this estimate is proved, for d=1 and for sums over elements g with λ_g≈T^{-κ}, κ>0 arbitrary": too strong. Change before publication.**  
In OBS λ_g=1/cosh d(o,go). For these phases the estimate is proved only for κ>½ (Corollary 2); Section 6, 2(iii), says so itself. All κ>0 are reached only for derivatives (Corollary 1).

*Corrected text:* "Here such an estimate is proved for Fuchsian groups: for the phases (cosh d(o,go))^{iT} of OBS, if cosh d(o,go)≈T^κ with κ>½ (Corollary 2; OBS needs κ=½+θ₀), and for the phases γ_g′(y₀)^{iT} for every κ>0 (Corollary 1). Both follow from an estimate for bilinear sums (Theorem S)." In the next sentence ("The saving depends only on κ and on a lower bound for the exponent") add: "(in Theorem S also on γ)".

**F3. Section 6, item 1: one line is missing for the uniformity. Small.**  
The text has ε=ε(δ₁,θ₀). OBS, 4.1, asks for a saving that depends on a lower bound for δ_Γ, and δ₁ ≤ δ_Γ may be smaller than this bound.

*To be added:* "The saving can be bounded in terms of a lower bound δ₀ for δ_Γ: if δ₁ ≥ δ₀/2, use ε(δ₀/2,½+θ₀); if δ₁<δ₀/2, the number of terms alone gives |S_k(δ_Γ+iT)| ≤ CT^{-(½+θ₀)(δ_Γ−δ₁)} ≤ CT^{-δ₀/4}."

**F4. Section 6, item 2: not complete. Small.**

- (ii) says that d=1 is used "at two places". A third place is (0.4), a theorem on subsets of the line. And in 4.3 the points are not on the line. *Corrected text:* "The proof above uses d=1 at three places: in (0.4), which is a theorem on subsets of the line; in Lemma 1 (…); and in 4.3 (finitely many points of the closed upper half-plane are determined by the real parts of their power sums)."
- *To be added:* "(iii) Corollary 2 for κ ≤ ½, so nothing for θ₀=0 in OBS. (iv) The end point δ₁=p=1 in OBS, 4.5, where the groups G_k are cocompact; Theorem S is for Schottky groups. (v) The sum over 𝒲 for y∈Λ_Γ∖C_0; equation (3) is for y∈C_0, in general a set of measure 0."

**F5. Introduction, the quotation. Cosmetic.**  
"a new kind of estimate: …" is in the first paragraph of OBS, not in 4.1; "We do not know such an estimate." is in 4.1. And OBS speaks of d ≥ 5 *and small exponents*. *Corrected text:* "(below: OBS) explains in its first paragraph that for d ≥ 5 and small δ a proof of a uniform improvement of the Patterson–Sullivan gap which estimates classes of words separately needs "a new kind of estimate: uniform cancellation in short sums over Fuchsian groups", and says of it in 4.1: "We do not know such an estimate.""

**F6. Section 0, "Every convex cocompact … group is of this kind". Cosmetic.**  
The half-discs are centred on R, so ∞∉Λ. *Corrected text:* "… is of this kind after a conjugation in SL₂(R), see [BD, §2.1]; in Corollary 2 a conjugation only changes the point o." ([BD] does not mention the conjugation either.)

**F7. Theorem S and Remark 1. Cosmetic.**

- For bounded T it can happen that z_𝐚=w. Add a convention, for example e^{iT log 0}=0.
- Remark 1, "follows at once from (0.4)": if |I_𝐚|≈T^{-1}, the phase moves by O(1) when z_𝐚 moves inside its cell. Better: "follows from (0.4) by the Cauchy–Schwarz inequality, after 𝖶 has been divided into sets of diameter T^{-η} with a small η>0".

**F8. Section 6, item 3. Cosmetic.**  
"without further cost" and "down to": each step costs a factor T^{-O(ε)}, and the scales go up. *Corrected text:* "restricted first at the scale T^{-κ/2} (at the fixed cost T^{-2/κ}), and then, at a cost of only T^{-O(ε)}, at finitely many larger scales up to T^{-1/(4k)}, where 2k of the jets are visible."

**F9. Section 5, three clarifications. Cosmetic.**

- 5.3, last sentence: for an interval say that only χ is smoothed, so that one works with χ_ρ(v)v^s. (If χ(v)v^s itself is convolved, it also changes by O(ρ) inside the interval, which is harmless.)
- 5.4: say "Let T be large; for bounded T use Lemma 5." Then X is large, so g=1 does not occur, and 𝐯≠∅.
- Corollary 2, last claim: C depends also on A₁, A₂ and on the bound for |δ′|. S_k is defined in Section 3 of OBS.

**F10. OBS, four other published notes and the sheet** call this estimate unknown. Texts are in Section 7.

## 3. Eight groups of questions, (a) to (h)

A≈B means C^{-1}B ≤ A ≤ CB with C as in the text.

**(a) Quotations and Lemma 1.** (0.1) is Lemma 2.5, Lemma 2.6 with (2.4), and Lemma 2.8 of [BD]; (0.2) is Lemmas 2.11 and 2.12; (0.3) is in §2.4. (0.4) is Theorem 2 with all its hypotheses; remark 3 there says that ε₁ "can be chosen an increasing function of δ". C in (0.4) depends only on the group and on the bound for φ and g.

- *s′, s″.* The pole of γ_{𝐜′} lies in I_{c̄_{n−1}}, and c̄_{n−1}≠c_n. So s′≈1 and |s″| ≤ C.
- *Small set.* If {|p′|<ρR} has m components in [−1,1], there are 2m end points; at most two are ±1, the others are zeros of (p′)²−ρ²R² (a common end point of two components is a double zero). So m ≤ J. The length is right, too. A second proof is in 4.2.
- *Scales.* ρ=R^{-1/4}, τ=c₁R^{-1/4}: ξ ≥ C^{-1}R^{1/2}; p′ varies on a cell by ≤ Cc₁R^{3/4} ≤ ½ρR.
- *φ and g.* |φ′|≈1; the three terms of φ″ are ≤ Cτ/ρ, Cτ and C; ‖g‖\_{C¹} ≤ C because (log w)′ is bounded. The functions depend on 𝐜, 𝐛, f, but the bounds only on Γ and J. So (0.4) applies uniformly.
- *ε_F*=min(ε₁(δ₀)/2,δ₀/(4J)) depends only on δ₀ and J. Here the monotonicity of ε₁ is needed.

**(b) Lemma 5.** γ_{v̄₁}(∞)∈I_{v̄₁}, because ∞∉D_{v₁}; so x_𝐯=γ_𝐯̄(∞)∈I_𝐯̄. A chain of prefixes in 𝒱 has length ≤ C(Γ,K) by (0.1), and two words with the same number of proper prefixes in 𝒱 are not nested. The intervals that are counted lie in an interval of length ≤ Cρ, and each has μ-mass ≥ C^{-1}t^δ. For the reversed words apply this to {𝐯̄}, since |I_𝐯̄|≈|I_𝐯|. Correct.

**(c) 5.2.** The words are read from the right, from the letter next to y₀; 𝐠 is the shortest suffix of 𝐚 with γ_𝐠′(y₀) ≤ T^{-κ₁}.

- *Uniqueness.* Of two suffixes one is a suffix of the other, so at most one lies in 𝒬. It does not matter that γ_𝐠′(y₀) need not be monotone in the length of 𝐠. For large T, 𝐯≠∅, because γ_𝐠′(y₀) ≥ C^{-1}T^{-κ₁}>γ_𝐚′(y₀).
- *(5.1)* is the chain rule. x_𝐯∈I_ā and z_𝐠∈I_c with c≠ā, so |z_𝐠−x_𝐯|≈1 and λ_𝐯≈t=X^{-1}T^{κ₁} ≤ T^{-κ₁}. The number of pairs is ≤ C(T^{κ₁}/t)^δ=CX^δ.
- *Fourier integral.* |θ|>T/4 gives CX^δT^{-2}. For |θ| ≤ T/4, T₁ lies in [1.5T,2.5T].
- *Theorem S.* The condition 𝐯→𝐠 depends only on the letters a, c; so for fixed letters the sum is over a full product. |α_𝐠| ≤ 1, as μ(I_𝐠) ≥ C^{-1}T^{-κ₁δ}. ν(B(x,ρ)) ≤ Cρ^δ for ρ ≥ t, and for T₁^{-κ₁} ≤ ρ<t ≤ 3T₁^{-κ₁} by monotonicity. The points x_𝐯 are different: Γ is free, and no element ≠1 fixes ∞∉Λ.
- ε=ε(δ₀,κ/2,δ₀), and C does not depend on b, y₀, X. Correct.

**(d) 5.3.** ψ̂ has support in [−1,1], so only |θ| ≤ 1/ρ ≤ T occurs. For 1 ≤ |θ| ≤ T the smooth case is available with |θ| in the place of T and the same κ and ε, because X ≥ T^κ ≥ |θ|^κ. The count is CX^δρ^ε, as ε<1. With ρ=T^{-1/2} the change of χ costs CX^δT^{-ε/2}. All supports lie in [A/e,Be], so one K suffices. |θ| ≤ T/4 gives T^{-ε}log T; |θ|>T/4 gives T^{-N/2}, and N=2 is enough. The new ε is ε/2. Correct; for the factor v^s see F9.

**(e) 5.4.**

- *Base point.* Every orbit meets the complement of the open half-discs, and g↦h^{-1}gh permutes Γ. (5.3) is correct.
- *Heights.* The pole of γ_{𝐠′} is not in D_{g_n}; so γ_𝐠(o) lies in the half-disc over I_𝐠, and its height is ≈|I_𝐠|.
- *Exponents.* κ₁<κ is needed for 𝐯≠∅ and holds exactly for κ>½. 1−2κ₁=−2κ₂, t ≤ T^{-κ₂}. The error is (T+θ)log(1+η_𝐠²/|z_𝐠−w_𝐯|²)=O(T^{-2κ₂}).
- *Points w_𝐯.* They are different (free action) and lie in the half-discs over I_𝐯̄. If w_𝐯∈B(w,ρ), then dist(Re w,I_𝐯̄) ≤ ρ; so Lemma 5(b) gives ν(B(w,ρ)) ≤ Cρ^δ for ρ ≥ t. The distance from I_𝐠 is ≥ C^{-1}, since D_{v̄_n}∩D_{g₁}=∅.
- *Last claim.* X=T^κ and v↦v^{-δ′} give the factor T^{-κ(δ′−δ)}; bounded δ′ is enough; T→−T is complex conjugation. Correct. Identity and short words: F9.

**(f) Is Corollary 2 the sum S_k(s) of OBS?** Yes.

- *Cut-off.* It is sharp in OBS; so one needs the version for intervals, with A₁=K₀, A₂=e^{C₁}K₀, X=T^{½+θ₀}. ε does not depend on K₀ and C₁; C does. g=1 is not in the range.
- *Group and base point.* G_k acts on the hyperbolic plane of Re₀⊕P_k, which contains e₀, and d_g is the distance in this plane (curvature −1 at both places). Γ_k^{(D)} is free, so it lifts to SL₂(R); it is convex cocompact, not cocompact, with exponent δ₁. After a conjugation e₀ becomes some point o, and Corollary 2 allows every o.
- *Subgroup of finite index.* C depends on D and on G_k, ε does not. This is allowed, since OBS asks only for T ≥ T₀(Γ).
- *Uniformity.* With F3 it follows exactly, for instance with c=½min(3qε(δ₀/2,½+θ₀), 3qδ₀/4, 2θ₀) and any fixed θ₀, for example θ₀=¼.

**(g) Section 6.** Item 1: S_k has ≤ CX^{δ₁} terms and δ_Γ ≥ δ₁, so S_k(δ_Γ) ≤ C(Γ), and |S_k(δ_Γ+iT)| ≤ CT^{-ε−κ(δ_Γ−δ₁)} ≤ CT^{-ε}. With (3) this gives C(T^{-3qε}+T^{-2θ₀}). The deduction, the exponents and the error term are correct. "Not an obstruction" and "They only show" should be weaker: F1. Item 2: every statement is right, but the list is not complete: F4.

**(h)** See Section 7.

## 4. Second derivations

The step of my part that I find most critical is the passage from the sums over the group to Theorem S (unique factorisation, regularity of ν). 4.1 is a second derivation of this step.

**4.1 Corollary 1 for smooth χ, with the other factorisation.** Let κ₁=κ/2, τ=T^{-κ₁}, T large, and let 𝐚→b with Xγ_𝐚′(y₀)∈supp χ. By Lemma 5(a), |I_𝐚| ≤ Cγ_𝐚′(y₀) ≤ CT^{-κ}<C^{-1}τ. The lengths decrease strictly along the prefixes of 𝐚. So exactly one prefix 𝐯 lies in Z(τ), and 𝐯≠𝐚, since |I_𝐯| ≥ C^{-1}τ. Hence 𝐚=𝐯𝐠 with 𝐯∈Z(τ), 𝐠≠∅, 𝐯→𝐠→b, in exactly one way, and every such pair gives a word. (5.1) holds with λ_𝐯≈τ and |z_𝐠−x_𝐯|≈1. So only 𝐠 with t/K ≤ γ_𝐠′(y₀) ≤ Kt occur, t=X^{-1}T^{κ₁} ≤ T^{-κ₁}, and |I_𝐠|≈t. Fix the last letter a of 𝐯 and the first letter c≠ā of 𝐠. Now the roles are exchanged:

- *Cells:* the reversed words 𝐯̄. We have |I_𝐯̄|≈τ, I_𝐯̄ ⊂ I_ā, x_𝐯∈I_𝐯̄. By Lemma 5(b) for reversed words they form ≤ C families with disjoint intervals. Take z_𝐯̄=x_𝐯 and α_𝐯̄=C^{-1}τ^δμ(I_𝐯̄)^{-1}λ_𝐯^{i(T+θ)}, so |α_𝐯̄| ≤ 1.
- *Measure:* the words 𝐠 form ≤ C families with disjoint I_𝐠. In one family the points z_𝐠=γ_𝐠(y₀)∈I_𝐠 are different. (Without the families they need not be, as y₀ may be fixed by an element of Γ.) Let ν have the mass C^{-1}t^δ at z_𝐠, and β(z_𝐠)=γ_𝐠′(y₀)^{i(T+θ)}. By Lemma 5(b), ν(B(x,ρ)) ≤ Cρ^δ for t ≤ ρ ≤ 1, and t ≤ T^{-κ₁}, as in the text. The distance of I_c from I_ā is ≥ C^{-1}.

Theorem S with T₁=2(T+θ), |θ| ≤ T/4, bounds the double sum by C(τt)^{-δ}T^{-ε}=CX^δT^{-ε}, ε=ε(δ₀,κ/2,δ₀). The part |θ|>T/4 is as in the text. ∎ This is the same ε. (For Corollary 2 the substitution g→g^{-1} exchanges the two factorisations.)

**4.2 The small set in Lemma 1.** If p′ is constant, then |p′| ≥ R, and the set is empty. Otherwise J ≥ 2. Let p′(s)=Σ_{j<J}a_js^j, max|a_j| ≥ R, with the complex zeros r_i, and A={i: |r_i| ≤ 2}. Write p′(s)=M∏\_{i∈A}(s−r_i)∏\_{i∉A}(1−s/r_i). The coefficients of the polynomial ∏\_{i∈A}(s−r_i)∏\_{i∉A}(1−s/r_i) have the sum of absolute values ≤ 3^{J−1}; so |M| ≥ 3^{-(J−1)}R. On [−1,1] we have |1−s/r_i| ≥ ½ for i∉A. Hence

 |p′(s)| ≥ 6^{-(J−1)}R∏\_{i∈A}|s−r_i|.

If 6^{J−1}ρ ≤ 1, then {s∈[−1,1]: |p′(s)|<ρR} lies in at most J−1 intervals of length ≤ 12ρ^{1/(J−1)}: for such s some |s−r_i|, i∈A, is <(6^{J−1}ρ)^{1/(J−1)}; if A=∅, the set is empty. This is what Lemma 1 needs. ∎

## 5. Second reading of Sections 2 to 4

I checked every step and found nothing to correct. The decisive points:

- *2.1.* The order is consistent: k from κ, γ; J=8k; ε_F(δ₀,J); then ε. k ≥ 20/κ gives m_lo<m_hi.
- *2.2.* The words 𝐛(y) exist, their intervals are equal or disjoint, and there are finitely many.
- *Lemma 2.* {i(y)=i} is a union of cells of 𝒫_i, because 𝒫_i refines the coarser partitions. So ξ can be replaced there by A_i.
- *Lemma 3.* The independence of the 𝐚_i gives the product ∏Φ_i(D). The second claim needs only Φ_i ≥ c on 𝒢; so it holds for every λ on 𝒢.
- *Lemma 4.* The error of the jets is T·T^{-m_lo(J+1)} ≤ T^{-1}. The step from z_𝐚 to the cell costs CT^{c₀−κ/2}=CT^{-3κ/8}.
- *4.1, 4.2.* Only j<2/κ costs something, at most CT^{2/κ} boxes. N_{i+1} ≤ 2T^{c₀/2+c₀/4} ≤ T^{c₀}; each step costs only c²/2.
- *4.3.* Newton's identities are applied to the 2k roots u_l, ū_l. In the closed upper half-plane |u−ū′| ≥ |u−u′|. The exponent is 1/32−½+¼=−7/32<−1/5. The contradiction is kκ′γ ≥ 2/κ+3 against ≤ 2/κ+1+C/log T.

## 6. Tests (folder `checks/short-sums-2`; they are not part of any proof)

- *Exact, rational arithmetic, three Schottky groups* (`t1`): x_𝐯∈I_𝐯̄; places of z_𝐠, γ_𝐠(o), w_𝐯; (5.1) in 7010 cases, (5.3) in 14020 cases; unique factorisation in 5.2, in 5.4 and in 4.1 above; points x_𝐯, w_𝐯 pairwise different. No failure.
- *Exact, end to end* (`t5`): the terms of the sums in Corollaries 1 and 2 agree one by one with those of the double sums over pairs (𝐯,𝐠) (for Corollary 1 also with the factorisation of 4.1), if the words with 𝐯=∅ or 𝐠=∅ are added. Such words exist for small X, and their share goes down when X grows; so "T large" in 5.2 is needed.
- *Numerical evidence* (`t2`, `t3`, `t4`): the constants in Lemma 5(b) stay between 1 and 4 over three to five decades of t (four groups), also for reversed words and for the points w_𝐯. The sums of both corollaries (δ about 0.41, X ≤ 10⁸, κ between ⅓ and 1) have about the size of random sums. For Corollary 1 and a group with δ about 0.50 a grid of 20000 values of T shows no exceptional T.

## 7. Texts for OBS, the other notes and the sheet

**OBS, first paragraph,** after "… that act on the three spheres.": "*(Added on 31 December 2026: for Fuchsian groups this estimate is now proved, for every fixed θ>½, in `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, Corollary 2. This is not a proof of a uniform gap. For the groups of 4.5 with p ≥ 2 we do not know such an estimate.)*"

**OBS, 4.1,** instead of "*We do not know such an estimate.*": "*When this note was written, we did not know such an estimate. It is now proved: for every θ₀∈(0,½) one has |S_k(δ_Γ+iT)| ≤ CT^{-ε}, where ε>0 depends only on θ₀ and on a lower bound for δ_Γ, and C on Γ, θ₀, K₀ and C₁ (`NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, Corollary 2 and Section 6). By (3) the estimate for 𝒲 at the beginning of 4.1 follows.*" Then "The obstruction is not affected, because θ₀ is free" becomes "This alone does not affect the obstruction, because θ₀ is free". The bracket at the end of 4.1 becomes: "(This explains why their argument alone is not sufficient. The new note uses many points at the same time instead of pairs.)"

**OBS, 4.2,** after "… a uniform saving for S_k as in 4.1.": "(This saving is now known, see 4.1, but the bilinear forms of [D3] do not give it. For θ₀=0, so for L=3, no saving is proved.)"

**OBS, 4.3,** first sentence: "We do not show that S_k(δ+iT) can be large (for θ₀>0 it is small, see 4.1), nor that Γ^{(D)} has resonances with real part near δ." After "… cancellation between different classes of words.": "For blocks of length (½+θ₀)log T with a fixed θ₀>0 cancellation inside blocks is now available (see 4.1). Whether it can be combined with estimates for the other classes of words to a proof of a uniform gap is open."

**OBS, 4.5,** at the end: "The estimate quoted in 4.1 is proved only for p=1 and δ₁<1. For p ≥ 2 we do not know such an estimate; the end point p=1, G_k cocompact, is not treated in the new note."

**Other notes.** `NOTE-GAP-ODD-DIMENSIONS.md`, 0.1 and 8.2, `NOTE-GAP-EVEN-DIMENSIONS.md`, 0.1, `NOTE-GAP-ABOVE-OBSTRUCTION.md`, 0.1, and `NOTE-GAP-DIMENSION-FOUR.md`, after Corollary 3, say of the additional estimate "that we do not have" or "We do not know such an estimate". Add at each of these places: "(For circles and blocks longer than (½+θ₀)log T, θ₀>0, it was proved later, on 31 December 2026: `NOTE-SHORT-SUMS-OVER-FUCHSIAN-GROUPS.md`, Corollary 2.)" The sentences in 8.2 of the note on even dimensions and under "Open" in the note on dimension four stay correct.

**Sheet, "Beyond the question":** delete ", which we do not know" and add at the end of the paragraph: `For circles (Fuchsian groups, \(\delta<1\)) this cancellation is now proved at frequency \(T\) for \(\cosh d(o,go)\approx T^{\kappa}\), \(\kappa>\frac12\) (not refereed); for spheres of dimension \(\ge2\) it is not known. A uniform gap does not follow yet.`

## 8. Not covered

I did not check the proof of [BD, Theorem 2] or the proofs in OBS; from OBS I used Lemma 1, (2) and (3) as published. I say nothing about whether the results are new.
