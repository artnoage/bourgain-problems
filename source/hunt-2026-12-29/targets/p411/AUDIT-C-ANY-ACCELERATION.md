*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is version 2 of `NOTE-ANY-ACCELERATION.md`. F1 and F4 were repaired in version 2; F2, F3, F5 and F6 are carried out in the published version. For F7 the missing index is added there, and two sentences explain the letters q₁ and X. Items 1 to 47 and N1 to N3 are the entries of the author's list of the changes from version 1 to version 2; this list and version 1 are not published. The programs are in `checks/any-acceleration-audit-c` (`t10b.py` is a program of the author). sha256 of the original report: 035081c18c29b31d77314f199b6f908bf180b849c5c691d374d16788d7ed6503.*

# Audit C of `NOTE-ANY-ACCELERATION.md`: Sections 8, 9 and 10

30 December 2026.

**Object: version 2** of `NOTE-ANY-ACCELERATION.md`, 142784 bytes, sha256 4a0798bf7d84ff531b6b18cf86fdc63584e6f2b5c86ea54a3183be76e54be8c8, with the author's list of changes (sha256 d2a836b892984086a55cc274fb8ffd21208fa173fec1598d6e4dcbd634d5a892).

**All verdicts refer to version 2.** I first audited version 1 completely (127915 bytes, sha256 f4592a5b57fdaae7f7a0e8bfaf598c5046b3af07673861247486fd23d5dafd9f). Then I checked every change in my part and read Sections 8–10 of version 2 twice from beginning to end. The verdicts for version 1 are in an extra column.

Sections 1–7 were used as stated. I did not look for reports of other AI agents on this text. The change list of version 2 mentions remarks of such agents; I opened it only after my audit of version 1 was written. The notation is that of version 2. "Large A" means A ≥ C(δ₁), as there.

## 1. Verdict

**Part as a whole (Sections 8, 9, 10), version 2: VALID.** I found no gap. With Sections 1–7 as stated, the text proves Proposition 9.2: two energies in the same cell satisfy |E−E′| ≤ exp(−A^{0.4}). The only finding that needed a repair in version 1 (F1) is repaired in version 2. The remarks that remain (F2, F3, F5, F6 and a part of F7) concern the wording and affect no statement.

Version 1: VALID WITH MINOR FIXES, because of F1.

I write VALID if the statement and its proof are correct as they stand, up to remarks on the wording. I write VALID WITH MINOR FIXES if a proof has to be corrected.

| Statement | Version 2 | Version 1 | Remarks |
|---|---|---|---|
| 8.1 with (8.0) | VALID | VALID | F4, repaired |
| Lemma 8.1 | VALID | VALID | |
| Lemma 8.2 | VALID | VALID | |
| Lemma 8.3 | VALID | VALID | |
| Proposition 8.4, with "Good points, admissible boxes" | VALID | VALID WITH MINOR FIXES | F1, repaired; F2, wording |
| Lemma 8.5 | VALID | VALID WITH MINOR FIXES | F1, repaired |
| Lemma 9.1 | VALID | VALID | |
| Proposition 9.2 | VALID | VALID | |
| 9.3 and 9.4, formulas (9.3)–(9.7) | VALID | VALID | F5, wording |
| Lemma 9.3 | VALID | VALID | |
| Lemma 9.4 | VALID | VALID | |
| 10.1 (error terms, choice of c₁, of the end points, of the circle) | VALID | VALID | F6, wording |
| Lemma 10.1 | VALID | VALID | |
| Lemma 10.2 | VALID | VALID | |
| Lemma 10.3 | VALID | VALID | |
| 10.5 (the contradiction) | VALID | VALID | |

There are no corollaries in this part.

## 2. Version 2: check of the changes

**2.1 Nothing else has changed.** I applied the 47 items of the change list and the changes of notation N1–N3 to version 1 by a script. The result is version 2, character by character. In Sections 8–10 alone, items 28–32 and N1 are the only differences.

**2.2 The items in question.**

- **Item 27 (definition of 𝖳𝗋): correct.** Let |v̂(k)| ≤ B₀e^{−2πh|k|} with some h < h_*. The partial sum over |k| ≤ C_v′m is real, differs from v by at most B₁e^{−2πhC_v′m}, and this is ≤ e^{−2m} for all m ≥ 1 if 2πhC_v′ ≥ 2+log⁺B₁. Its derivative is ≤ Σ2π|k|B₀e^{−2πh|k|} ≤ C_v′ if C_v′ is large. So the choice is possible. 𝖦 depends on it only through ṽ_m and C_v′; so 𝖦 is a function of v₁, v₂. Lemmas 7.1 and 7.2 use only the properties of ṽ_m that are listed in the definition. The item is also needed for item 32, because k₀(ω,j) in (G2), and with it the constants in Proposition 7.3, depend on the choice.
- **Item 28 (C₁₃ = A₀²+2): correct.** I checked all places where C₁₃ or 𝗓 is used: ℓ(A) ≥ e^{−𝗓} (needs C₁₃ > A₀); Lemma 8.1 (needs C₁₃ > A₀²); Step 1 of 8.4 (needs that 𝗓 is larger than any multiple of loglog A, and log𝗓 = C₁₃logloglog A); (9.3) (needs only 𝗓 ≪ 𝖪).
- **Item 29 (end of the proof of Lemma 8.1): correct.** The interval S′ has length ≥ exp(−C″(loglog A)^{A₀²}), and the factor (log A)^{2A₀+12} costs only (2A₀+12)loglog A in the exponent. Both are absorbed by (loglog A)^{A₀²+2}.
- **Items 30, 31 (admissible boxes with N, N′ ≥ 20κ): correct and sufficient.** As 20κ > 17κ+1, the box Λ contains Λ¹_♭ and the neighbours of its end points. The restriction of φ to Λ¹_♭ has the errors |φ(q₂+1)|, |φ(−q₁−1)| ≤ e^{−15γκ/4}. The extension of φ_t has the errors |φ_t(q₂)|, |φ_t(−q₁)| ≤ e^{−3γκ}. So both bounds 2e^{−3γκ} in the proof of Lemma 8.5 (i) are right. All boxes that are used (8.4 (e), 9.3, 9.4, Lemma 9.3 (ii)) contain [−N⁰,N⁰], and N⁰ ≥ 20κ for large A. The statement that one of the four boxes [−N+j,N′−j′] is admissible is right for N, N′ ∈ [20κ+1,4N⁰], because all four boxes are then in the new range. It is needed only with N, N′ ≥ N⁰+1 (Step 5 of 8.4, 9.3, 9.4). The numbers 2κ inside Lemma 8.5 are right as they are.
- **Item 32 (statement of Proposition 9.2): correct.** I went through all places in Sections 8–10 where A has to be large. The conditions compare loglog A, log A, k_A, s, κ, ρ_♭, r, K, A with constants that depend only on v₁, v₂, ω (and δ₁). None of them contains E, E′, x₀, y₀, x_\*, y_\*, e_♭, a box or a point t_i. μ enters only through e^{−𝗓} ≤ |μ| ≤ 1, and ε only through |ε| > exp(−A^{0.4}). This is the uniformity that Proposition 11.2 needs.
- **N1 (h₀ → 𝖻 in Section 10): correct.** In all 19 places h₀ was the error term. The width of the strip is not used in Sections 8–10. The letter 𝖻 occurs nowhere else.

**2.3 Changes in Sections 1–7 that this part uses.** They cause no problem.
- (F3) is omitted. Sections 8–10 never use it. (F1), (F2) are unchanged as statements.
- Lemma 3.7 (i), which is used in (10.10), has a new proof. I read it, and it is correct.
- ϖ is now the maximum for both particles. (8.0), (8.3), (9.2), (9.7), (10.1), (10.3) hold for it.
- In 6.2 the disc may have a radius ρ̃ ∈ [ρ,1.01ρ]. In Step 5 of 8.4, Lemma 5.1 (i) is applied with 𝖳₁ ⊂ [−ρ_♭/4,ρ_♭/4] and |t| ≤ ρ_♭/2, and uniqueness is needed only over 𝖳₁. So this is harmless.
- The new ranges in Lemmas 3.4 (i) and 6.4 and the constant 4 in Lemma 6.2 (i) have no effect. (In Step 5 of 8.4 the number ⌈κ/2⌉ is also in the new range of Lemma 6.4, for the accuracy A^{1/2}.)

**2.4 Outside my part.** I read once the new paragraph (Q7), the new end of the proof of Lemma 11.1, and Propositions 11.4 and 11.5. I have no objection. This is not a full audit of these places.

## 3. Findings

**F1. Range of the admissible boxes in Lemma 8.5. Minor. Repaired in version 2 (items 30, 31).**
*Place (version 1).* 8.3: "a box Λ = [−N,N′], 2κ ≤ N,N′ ≤ 4N⁰, is called admissible at t"; proof of Lemma 8.5 (i).
*What was wrong.* The proof restricts an eigenvector on Λ to Λ¹_♭ = [−q₁,q₂], q_i ∈ [15κ,17κ], and extends φ_t from Λ¹_♭ by 0. The error bounds 2e^{−3γκ} need Λ ⊃ Λ¹_♭. For N′ = 2κ the proof gives only e^{−γκ/2} and e^{−2γκ/5}.
*How serious.* Harmless, because all boxes that are used contain [−N⁰,N⁰]. The lemma is even true for the small boxes: (E_♭(t)−e)⟨φ_t,φ⟩ is a sum of two boundary terms such as φ(N′)φ_t(N′+1), and Lemma 3.5 (ii) for the whole windows gives sufficient decay.

**F2. Proof of Proposition 8.4, Step 3, (8.2). Cosmetic. Not changed in version 2.**
(8.2) is claimed for complex t and e. The proof uses Lemma 3.8 (i) at the point (x_\*+t,e), but that lemma is stated only for real phases. (8.2) is applied only for real t.
*Corrected text (complete repair).* Change the order of the two steps: "By Lemma 3.8 (i), applied at the real point (x_\*,e_♭), the intervals [⌈n/2⌉,q₂], 4k_A ≤ n ≤ q₂, have right edge loss ≤ k_A^{1/2}−2+2K_{2κ²+1} there, and by (3.5′) right edge loss ≤ k_A^{1/2}+2K_{2κ²+1} at (x_\*+t,e)." Or claim (8.2) for real t only.

**F3. Section 1, "How the proof works", item "Two energies (Sections 9, 10)", and the introduction of Section 10. Cosmetic, but the first sentence is stronger than what is proved. Not changed in version 2.**
"So E_♭ is, with an error much smaller than all quantities on the scale K = A^{o(1)}, the function ê(t)". For E_♭ it is proved that |ê−E_♭| ≤ exp(−κ^{0.9}) (Lemma 9.3 (i)). As κ is much smaller than K, this bound is much *larger* than e^{−K}. The error ϵ₁^{0.8} = e^{−0.8𝖪} is proved for the local eigenvalue e_Λ of a large box, near one very good point t₂ (9.6). The proof uses only this. Moreover, for complex t the words "extremely close to an eigenvalue" should be replaced by the smallness of the determinant. In the introduction of Section 10 the determinant is called "extremely small". This is meant in comparison with its usual size exp((2𝖪+1)L₁); the bound in Lemma 9.3 (ii) is not small in absolute value.
*Corrected text.* "So near a suitable point t₂ the local eigenvalue of a box Λ ⊃ [−N⁰,N⁰] is, with an error much smaller than all quantities on the scale K = A^{o(1)}, the function ê(t) = −ε∫dt/(T(t)−t)+const, which is holomorphic in a whole disc. By the two constants lemma det(ê(t)−h_{[−𝖪,𝖪]}(x_*+t)) is then extremely small, compared with its usual size exp((2𝖪+1)L₁), for all t in this disc, also at resonances."

**F4. 8.1. Cosmetic. Repaired in version 2 (items 28, 29).** Version 1 had "C₁₃ ≥ A₀+2"; the proof of Lemma 8.1 needs C₁₃ > A₀²+1.

**F5. 9.4, first lines. Cosmetic. Not changed in version 2.** For β = 0 the denominator of S is α, so α ≠ 0 is needed. This is true.
*Add.* "If β = 0, then α ≠ 0, because |T(t)−t| ≥ c|ε|."

**F6. 10.1, "By Lemma 9.1 there is a good t₃ ∈ R with |t₃−c₁| ≤ r". Cosmetic. Not changed in version 2.**
*Add the reason.* "because log(1/r) ≤ (log A)^{1/20}, so r is much larger than exp(−(log A)^{A₀+15})".

**F7. Notation. Cosmetic. Partly repaired in version 2 (N1, item 12).** What remains:
- q₁ is an end of the box in 8.4 (b), and a point of the surface 𝒮 in Step 5 of the same proof;
- X is an interval in Section 10, and a holomorphic function in Lemma 10.2; both occur in 10.5;
- in the proof of Lemma 8.5 ("4e^{3C₁₂s+4K}") K has no index and is not defined at this place; it should be K_{8N⁰+1}.

## 4. What was re-derived

I read Sections 8–10 line by line four times in version 1 and twice in version 2. This list gives, for each statement, the points where an error could have been hidden, and the result of my own derivation.

**8.1.** s ≤ κ^{1/30}, because 30(2A₀+30) = 60A₀+900. (8.0) follows from (3.5), because log(1/g) = k_A² ≥ (log A)^{2δ₁} is larger than C(loglog A)^{A₀}.

**Lemma 8.1.** Lemma 3.7 (iii) gives ν(S) ≥ ℓ(A)/(4#𝖥₁), so one of the ≤ (log A)^{A₀+6} intervals has ν(S′) ≥ ℓ(A)(log A)^{−2A₀−14}. Lemma 3.7 (ii) with M = exp(C′(loglog A)^{A₀}) gives |S′| ≥ exp(−C″(loglog A)^{A₀²}). The term e^{−γκ_A} is much smaller, so the length comes from |μ|.

**Lemma 8.2 (proved again).** G_D(z,s) ≤ log(2R/|z−s|), so the mean over 𝖳 is ≤ log(2R)+1−log(pR/2) = log(4e/p). For |z−t₁|, |s−t₁| ≤ R/2 the pseudo-hyperbolic distance is ≤ 1/(1+¼) = 4/5, and log(5/4) = 0.223 > 1/5. The upper limit at points of 𝖳 is controlled by the upper semicontinuity of u.

**Lemma 8.3 (proved again).** The zeros in D(c₁,8R) lie in D(t₀,9R). Jensen's formula in D(t₀,14R) ⊂ D(c₁,16R) gives n·log(14/9) ≤ h. For |t−c₁| = 14R we have |t−z_j| ≥ 6R and log(16/6) < 1, so G ≤ a+n. Harnack's inequality in D(c₁,8R) gives G ≥ a−Ch in D(c₁,2R). Then (ii) follows from the mean over R′ and Chebyshev's inequality, (iii) from Hölder's inequality. The constants are absolute.

**Proposition 8.4.**
- *Step 1.* s_N is in the range of Proposition 7.3, because log s_N ≤ C(logloglog A+loglog N) is much smaller than (log N)^{1/A₀} for N ≥ k_A. The excluded measure is ≤ exp(−𝗓^{11/4}/2+C𝗓), much smaller than ℓ(A) ≥ e^{−𝗓}. For particle 2 the factor |μ|^{−1} ≤ e^{𝗓} is needed and available. The condition 𝗅_{2M} ≤ s_N of Lemma 3.8 (iii) holds for M = max(16N,2C₁₁s_N).
- *Step 2.* The number of classes is ≤ C|I|ρ_♭^{−1}g^{−1}(log A)^C, so one class has measure ≥ g²ρ_♭.
- *Step 3.* Isolation of e⁰: 𝗐(n)−𝗐(n−1) = (e⁰−e′)φ(n)φ′(n), |χ(n_\*+1)| = |𝗐(n_\*)/φ(n_\*)|. The growth e^{Ck_A} is beaten by e^{−γC₁₄k_A/4} and by g = e^{−k_A²}. The rank of the Riesz projection is constant: the circle has distance ≥ g/2−e^{−8κ/C₇} from the spectrum, and the perturbation is ≤ 2C_vg². The shift of the origin by less than 4k_A is harmless for q_i, (a) and (c), as (7/8)/4 > 1/5.
- *Step 4.* Lemma 8.2 in D(0,2ρ_♭) with p ≥ g²/2 gives log|𝗎| ≤ −cκ/k_A² ≤ −κ^{0.9}, also for complex t.
- *Step 5.* All conditions of a frame hold for ⌈κ/2⌉, 𝒞_i = {0}, r_* = g/4, ρ = ρ_♭, s₀ = A^{1/2}(log A)^{−10B_♭}. In (8.3) η is smaller than every power of 1/log A. Over a real t there is at most one point with 𝗉 < 2c₀, because the restrictions of two such eigenvectors are both close to multiples of φ_t. So the hypothesis of Lemma 5.1 (i) holds; Λ_p ≤ 3k_A² ≤ (log A)^{1/10} and 𝗉 ≤ (log A)^{−2} ≤ c₀/(10Λ_p). The result 𝔩 ≥ A^{1/2}/log A is much larger than |Λ₂|η, and Lemma 3.4 (ii) gives exp(−A^{0.45}). So (e) holds at *every* good t, not only at typical t. This is needed in 9.3.

**Lemma 8.5.** (3.5′) is used with d ≤ 3e^{−s²/2}; s² is much larger than s and K_n and much smaller than κ. The eigenvectors decay like e^{−γ|n|/4}, uniqueness follows from orthogonality, and C_vr₁ is much smaller than r₁^{1/2}.

**Lemma 9.1.** f is an entry of M¹_W(x_*+t,E_♭(t)), holomorphic for |t| < 2ρ_♭ = 16R, and f(0) is large by 8.4 (a). H = s/(2h) = ½(log A)^{A₀+19}. There are at most 2A windows. The r₁-neighbourhoods follow from (3.5′).

**9.3.** The data of E′ at t−η₀ are those of E at t (particle 1) and at T(t) (particle 2). This holds for the matrices, the local eigenvalues, goodness and admissibility. |α|+|β| ≤ 3ϵ₁e^{𝗓}. The two relations contain the same number f_{Λ₂}(T(t)), and their difference is (9.4) with the right sign, e_Λ(T(t))−e_Λ(t) = E−E′ = −ε up to the error. Then |e_Λ″| ≤ 8r₁^{−3/2} and |T(t)−t| ≥ c|ε| ≥ exp(−A^{0.41}); the error in (9.5) is ≤ exp(−A^{0.44}+A^{0.41})+Cϵ₁^{0.85} ≤ ϵ₁^{0.8}.

**9.4.** t_z is real, and D₁ has distance ≥ ρ_♭/32 from it. The values of |S′| on D₁ differ by a factor ≤ (3/32)/(1/32) = 3, and |S′(t₂)| ≤ C by (9.5). So ê is holomorphic, real and strictly monotone on D₁∩R, and |ê′| ≤ C.

**Lemma 9.3.** (i) p = 16r₁/ρ_♭, log(4e/p) ≤ 2s². (ii) On 𝖳 the logarithm of the determinant is ≤ a−γ𝖪/10, hence ≤ a−γ𝖪/(100s²) in D₂; 𝖪/s² ≥ Ks, while |X|s^{−4} ≤ 3K and K_{|X|} ≤ K. (iii) Lemma 3.7 (iii) with 34κ+1 sites gives b−a ≤ 2(34κ+1)ν(S); the added pieces have ν-measure ≤ A^{−1/2}, much smaller than r/κ.

**Lemma 9.4.** 𝗐(0) = φ(0), 𝗐(j)−𝗐(j−1) = (ê₃−E_♭)ψ(j)φ(j). In the basis of the singular vectors 𝗐(n₁) is, up to the sign, ⟨w,Ψ⟩⟨w^⊥,Φ⟩−⟨w^⊥,Ψ⟩⟨w,Φ⟩, which gives |⟨w,Ψ_{n₁}⟩| ≥ |φ(0)|/8. Lemma 3.8 (iv) is used twice: 7(C₁₂s+2) ≤ 8C₁₂s and 14C₁₂s ≤ 15C₁₂s. The overlaps are long enough because n ≥ κ².

**10.1.** Order of the choices: eight candidate functions (they do not depend on c₁), then c₁, t₃, (i,j), r′. So the zero count (10.2) does not depend on later choices. Order of the constants: C₁₅, C₁₆, then C₁₈ (absolute), then C₁₉, C₂₁, then C₁₇. So the definitions are not circular. (10.1) holds because 𝖪ϖ(C₁₅r) ≤ 2Ks³ρ_♭³. −7·8C₁₂s ≥ −60C₁₂s.

**Lemma 10.1.** (10.5) and (10.6) were derived again and checked in exact arithmetic. Exponents: (𝖪_l+𝖪_r+1)L₄+𝖻−c₁₂Ks−(𝖪_l+𝖪_r)L₄+2C₁₈𝖻 ≤ −2KL₄, and (𝖪_l−K_l−1)−𝖪_l−K_l = −(2K_l+1).

**Lemma 10.2.** |q_Q| ≥ 1 on |τ| = 2 gives |U| ≤ e^{a_Q+h} and (10.7). The Mahler measure argument, the inverse of the Hankel matrix, the formula for the remainder and the min-max argument are correct. G is holomorphic in the closed disc, because Y_X has no zero there. The exponent is h(1+1+1+4) = 7h. A second proof is in Section 5.

**Lemma 10.3.** The leading coefficient of the pole is |ψ_i(−1)|²/a with ψ_i(−1) ≠ 0. Multiple real zeros give the signature sgn(a) (odd multiplicity) or 0 (even multiplicity). A pair of non-real zeros of any multiplicity gives 0, because g ↦ ig changes the sign of the form. There are no zeros on ∂D by (10.4). n_L is constant between the zeros because v₁ is bounded and continuous.

**10.5.** P ≤ h and p₁ ≤ h by (10.4); a_Q+a_B−a_X = (2q_l+1)L₄; ‖𝖤‖ < σ because 2(K−q)L₄ ≥ 2γC₁₇𝖻. i₊(𝖡_L)−i₋(𝖡_R) ∈ [−p₁^R,p₁^L] and i₊(𝖡_R)−i₋(𝖡_L) ∈ [−p₁^L,p₁^R], so (10.9) is right. In (10.10) K^{0.4} ≥ r^{−4} is much larger than κ/r. The two bounds give 1/(200κ) ≤ Cρ_♭, which is false for large A.

I also read the proofs of the auxiliary statements on which this part depends most (Lemmas 3.4, 3.5, 3.7, 3.8, 3.9, 5.1 (i)) and found nothing wrong.

## 5. The most critical step: a second derivation

I consider Lemma 10.2, together with the count in 10.5, as the most critical step. The text constructs for every g a test polynomial g̃ with a large value 𝖡(g,g̃). Here is a different proof, by an approximate kernel.

Let g ∈ V_P, deg g < p−p₁, ‖g‖ = 1, τ₀ = ‖𝖡g‖. The function gN/U is holomorphic in the closed disc. Let c ∈ V_p be its remainder modulo q_Q. For g̃ ∈ V_p we have 𝖡(g,g̃) = (1/2πi)∮g̃c/q_Q dτ = g̃^⊤𝖧c. Hence ‖c‖ ≤ ‖𝖧^{−1}‖τ₀ ≤ p2^pτ₀.

Now gN ≡ cU modulo q_Q. Multiply by B. As NB = X+QY ≡ X = x_XY_X and Y_X has no zero in the closed disc,

  gx_X ≡ cUB/Y_X modulo q_Q.

The degree of gx_X is < p, so gx_X is itself the remainder of the right side. The formula for the remainder and Bessel's inequality give

  ‖gx_X‖ ≤ p2^p·max_{|ζ|=1}|c||Q||B||x_X|/(|X||q_Q|²) ≤ p2^p·p^{1/2}‖c‖·2^{p₁}·exp(a_Q+a_B−a_X+7h).

On the other side ‖gx_X‖ ≥ 2^{−p} by the Mahler measure. Together τ₀ ≥ exp(−(a_Q+a_B−a_X)−Ch) on a space of dimension p−p₁. This is Lemma 10.2 again. I checked both identities also in exact arithmetic on 25 random examples (`second_derivation_check.py`).

Lemma 10.3 can be checked independently by the theorem of Hermite and Hurwitz: the signature of the Hankel form of a real rational function is its Cauchy index (number of jumps from −∞ to +∞ minus number of jumps from +∞ to −∞). A jump of m_L = Σ|ψ_i(−1)|²/(ê−e_i) from −∞ to +∞ is a point where ê−e_i goes from negative to positive, that is, where n_L increases by 1.

*Why the mechanism is right.* A resonance of the local state with the site −k gives m_L a pole with a residue of the order e^{−2kL}, whose sign is the direction of the crossing. As m_L+m_R agrees with a holomorphic function up to about e^{−2KL}, every pole that belongs to k < q must be compensated by a pole of opposite sign on the other side, up to few exceptions. But ê is strictly monotone, so by the density of states the crossings have, on balance, the same sign on both sides.

## 6. Results of the check for six groups of questions, (a) to (f)

**(a) Is the "very small error" small enough at the scale K?** Yes. Two different errors must be distinguished.
- exp(−κ^{0.9}) (8.4 (d), Lemma 9.3 (i)) is *not* small at the scale K; it is much larger than e^{−K}. It is used only against quantities that do not depend on K: losses of windows of size s ≤ κ^{1/30}, growth factors e^{Cκ^{1/2}} in Lemma 9.4, exp(−6K_{2A+1}) in Lemma 9.3 (iii), and in (3.5′), where ϖ(3exp(−κ^{0.9})) ≤ A^{−1} is sufficient.
- At the scale K the text uses only exp(−A^{0.45}) from 8.4 (e) and the size ϵ₁ = e^{−𝖪} of the cells, 𝖪 ≤ A^{0.1}. Together they give the error ϵ₁^{0.8} = e^{−0.8𝖪} in (9.5) and (9.6). The factor s³ in 𝖪 = K⌈s³⌉ compensates the factor 1/(10s²) that is lost in the two constants lemma. So the determinant in Lemma 9.3 (ii) is ≤ exp(|X|L₁−c₁₂Ks), and Ks is much larger than 2KL₄+C𝖻.

**(b) T, ê and the domain.** T(t) = t holds only at the real point t_z, and D₁ has distance ≥ ρ_♭/32 from it. So ê is holomorphic in D₁, real and strictly monotone on the axis. Its closeness to a local eigenvalue is used only on an interval of length r₁/2 around one very good point; everything else in D₂ follows from subharmonicity.

**(c) Section 10.** No pole is on the circle, and none is closer to it than c·r·e^{−C𝖻}, because (10.4) gives a lower bound for all six determinants on ∂D. Multiple and non-real poles are treated, and no separation of the poles is needed. Q and N have no common zero by (3.2). A common zero of the left and of the right determinant is harmless, because 𝖡_L and 𝖡_R are treated separately. The lower bound for the change of the number of eigenvalues is Lemma 9.3 (iii): for every real t ∈ D₂ the number ê(t) is an approximate eigenvalue with error 2exp(−κ^{0.9}) and an approximate eigenvector on ≤ 34κ+1 sites. This holds on the whole interval [c₁−r′,c₁+r′], so the interval is long enough, and ê(t) cannot cross a gap of the spectrum that is longer than 4exp(−κ^{0.9}).

**(d) The size of |E−E′|.** Inside a cell |E−E′| ≤ ϵ₁ = e^{−𝖪} by definition. So differences of order one do not occur; they are treated by counting cells in Section 11. The argument works in the whole range exp(−A^{0.4}) < |E−E′| ≤ e^{−𝖪}. The lower bound is used once, for |T(t)−t| ≥ exp(−A^{0.41}); the upper bound is not needed beyond (9.3) and E′−e_♭′ ≈ E−e_♭. No lower bound for |ê′| is used.

**(e) Does the argument prove too much?** I found no case in which it does.
- *Exact resonance.* If v₂(x) = E₀−v₁(±x+b) (for example v₁ = v₂ = 2λcos2πx, E₀ = 0), then E₀ has exact relations. For E = E′ there is no function ê and no contradiction. This agrees with the new Proposition 11.5, E₀ ∈ 𝔼(ω). A second energy with such a symmetry is impossible for the same pair, because integration gives E₀ = ∫v₁+∫v₂.
- *Even potentials.* At a centre of symmetry the resonances on the left and on the right cancel exactly, and the local eigenvalue is even in t. The proof does not exclude this: it needs a strictly monotone ê, and the monotonicity comes from ε ≠ 0.
- *Two exceptional energies.* Energies in different cells are never compared. So the text does not exclude two exceptional energies at a fixed distance, and it does not claim to (Section 12 (1)). I do not know an analytic example. In the setting of [GP2], Theorem 3 (b) (acceleration one, short gaps), there is at most one, ∫v₁+∫v₂.
- *A potential for which Proposition 9.2 is false.* For the discontinuous v₁ = v₂ = λ{x} the local eigenvalues of a box are e(0)+λt as long as no site of the box passes the jump. With μ = −1 this gives relations of accuracy e^{−A} on t-intervals of length c/A for all E in an interval. So the statement is false, and the proof fails where it should: t ↦ P_X(x_*+t,ê(t)) is not holomorphic (Lemma 9.3 (ii)), and the eigenvalues jump (Lemma 10.3).
- *A potential for which the count is false.* For the unbounded v = λtan πx a local eigenvalue is analytic and monotone in t and meets no eigenvalue of the half boxes, but n_L+n_R changes. I saw this numerically (λ = 2.5, K = 60, `maryland_test.py`). The step that fails is "n_L is constant between the real zeros" in Lemma 10.3, where bounded v is used.

**(f) Numerical test.** Done, also for acceleration two; see Section 7.

*Remark (not a finding).* Section 10 uses nothing about the second particle. It proves a statement about one particle: a function that is holomorphic in D₁ and real and strictly monotone on the axis cannot be e^{−0.8𝖪}-close to the local eigenvalue on an interval of length r₁/2. A separate proposition for this would make the logic easier to follow.

## 7. Numerical tests (evidence, not proof)

The formulas of Section 10 are the same in both versions, so the tests apply to version 2. Scripts and outputs are in `checks/any-acceleration-audit-c`.

1. *The author's test t10b.py*, repeated: all 4 signatures equal the change of the count, and the error in (10.6) is ≤ 3·10^{−41}.
2. *My own test of Section 10* (`c10_test2.py`, `c10_recheck.py`, `c10_last.py`; 110 digits; v with one, two or three harmonics, two frequencies, random polynomials ê of degree ≤ 3, circle chosen as in (10.4)). 100 half boxes, up to 23 poles in the disc. The rank is p in all cases. The signature equals the change of the number of eigenvalues in all 100 cases; it is not zero in 49 of them. The lower bound in Lemma 10.2 holds in all cases with C₂₀ = 0.62.
   *Cases that did not agree at first.* In the first run the quadrature had not converged for 19 half boxes, and one of them had a wrong signature. With 9000–16000 nodes all of them converged and agree. In my oldest test (`c10_test.py`, 14 half boxes, circle not chosen as in (10.4)) two signatures were wrong. Both were errors of the quadrature. One of the two is correct with 12000 nodes. In the other case a zero lies outside the circle at the relative distance 4·10^{−4}; the form computed from the residues at the zeros inside has rank p and the correct signature. With the radius chosen as in (10.4) both cases agree directly (`c10_old_cases.py`, `c10_old_case_zero.py`).
3. *Acceleration two* (`c10_acc2.py`). v has a dominant second harmonic and small first and third ones, and ê(c₁) is an energy of the spectrum at which the acceleration is 2 (computed values 1.998–2.000). 18 random cases, 36 half boxes, up to 11 poles: rank = p, signature = change of the count in all 36 (not zero in 27), C₂₀ = 0.62 is sufficient.
4. *Exact arithmetic* (`exact_checks.py`, `exact_checks_more.py`): (10.5) for N ≤ 4, N′ ≤ 3; (10.6) and its mirror image for 1 ≤ n < N ≤ 5; the inverse of the Hankel matrix for 20 random q; Lemma 10.3 for real zeros of multiplicity 1–6, each with both signs, and for simple and double pairs of non-real zeros. All true.
5. *Lemma 8.2* (`extra_tests.py`): for 200 random unions 𝖳 of 1–4 intervals the harmonic measure times 5log(4e/p) was always ≥ 1.23 (needed: ≥ 1).
6. *The mechanism of 10.5* (`mirror_test2.py`): sequences V with V_{−k} = 2ê−V_k+O(10^{−14}) for k ≤ q and independent values for k > q, 24 cases. In the 18 cases with poles and L ≥ 0.4 the norm of 𝖡_L+𝖡_R is e^{−2dL} with q−6.2 ≤ d ≤ q+3.9. The bound |Δ(n_L+n_R)| ≤ p₁^L+p₁^R holds in 22 cases if p₁ is counted at the depth q, and in the other 2 at the depth q−1. In these small examples the hypothesis K−q ≥ C₁₇𝖻 is not satisfied, so the 2 cases do not contradict the text. In all 24 cases |Δ(n_L+n_R)| is at most the number of eigenvalues of 𝖡_L and 𝖡_R with modulus ≤ ‖𝖡_L+𝖡_R‖. (The output marks one case as violated. There 𝖡_R = 0, so this norm is equal to the only eigenvalue of 𝖡_L, and rounding decided the comparison: relative difference 10^{−53}, `mirror2_4_case1.out`.)
7. *Lemma 9.4 (ii)* (`halfbox_test.py`): for 8 local eigenvalues and n ≤ 400 the left edge loss of [1,n] is ≤ 2.4.

A test of Lemma 8.3 (iii) produced no events for H ≥ 4 and gives no information.

## 8. Quotations, hypotheses, constants

- Sections 8–10 contain no quotation of [GP2], [TF] or other literature. They use Sections 3 and 5–7. I checked the hypotheses at each place of use: Proposition 6.1 (8.1, 8.4), Proposition 7.3 (8.4, Step 1), Lemma 5.1 (i) and Lemmas 6.2–6.4 (8.4, Step 5), and the lemmas of Section 3.
- (LD) and Theorem R in Section 2 agree word for word with the audited version of `NOTE-GENERAL-POTENTIALS-2.md`; only the last sentence of Theorem R (on the choice of c(ω)) is left out. The place that version 2 gives (stated in Section 2, proved in Sections 4–9) is correct. Version 2 uses new names for the two companion notes and gives no hash; I compared with the versions of these notes that version 1 used.
- No constant is used before it is chosen. The constants of Sections 8–10 depend only on v₁, v₂, ω and δ₁. No genericity assumption is hidden: ω ∈ 𝖦 is stated, and it enters only through Proposition 7.3.

## 9. What I did not check

Sections 1–7, 11 and 12 beyond what is listed above; the proof of Theorem R in [GP2]; the results that are quoted from Avila and from Goldstein and Schlag; the claims of novelty and the literature in Section 12. Theorem H depends on all of these except the last.
