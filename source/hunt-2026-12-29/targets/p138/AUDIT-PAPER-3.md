*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p138-invariant-measure-smooth-functions-nls-circle.tex` or the notes on which it is based. It is about the version of the paper before the corrections (70 pages, sha256 of the .tex `757a6ec8bf03a03bb831f2a03ebaa9d1d27f6377e30bcd0123fc7ac946fee97b`); line numbers refer to that version. The findings F1 to F8 (F8 in the words of the second report) and the optional remarks at the end of Section 11 (of number 2 only the first half) are carried out in the published version. The independent second proof (`INDEPENDENT-PROOF.md`) is not mentioned in the version which was audited. The programs are in `checks/paper-3/`. No human has checked the paper or this report. sha256 of the original report: `6b0ea5204c4dcdbb7cdec0b96763c0ec0139c1b8e07e323a62d4b44b15afea82`.*

# Audit 3 of the paper "An invariant measure on smooth functions and invariant tori for the nonlinear Schrödinger equation on the circle"

Part: Sections 5.1–5.3, 6.1–6.3, 7, 8, 9, 10, 13, and Appendix A

**Object.** `p138-invariant-measure-smooth-functions-nls-circle.tex`, the version before the corrections, 2431 lines, sha256 `757a6ec8bf03a03bb831f2a03ebaa9d1d27f6377e30bcd0123fc7ac946fee97b`. The PDF has 70 pages, and its text is the text of a fresh compilation of this file. "l." means a line of the .tex.

**What was done.** I read the whole paper. In my part I derived every inequality again from the definitions, in several separate passes. I also checked Sections 2–4, 5.4–5.5, 6.4–6.5, 11 (item 5), 14 and 15, because my part uses them or is used there. The report contains own second derivations of three steps (Section 5), an exact rational table of the exponents (Section 6), and attempts to break the statements, partly numerical (Section 8). The public notes and their audits were opened only after my opinion had been written down.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.** The fixes are eight changes of wording (Section 2). No proof and no number depends on them. I found no gap and no mathematical error, neither in my part nor in the rest of the paper.

The points which I tried hardest to break, and the result:

* **Lemma 7.1 is uniform in k, and no sum over all k is needed.** The scheme never asks for a lower bound for all divisors. It estimates the mean size of the terms which cannot be removed: Σ\_k P(k resonant | B\_n)·‖R\_{n,k}‖ ≤ sup\_k P(k resonant | B\_n)·r\_n, because Σ\_k ‖R\_{n,k}‖ = r\_n is a fixed number on the box. Right.
* **The new proof of Lemma 8.1** is right. I found both exponents again by brute force from the definitions, and by a second derivation.
* **The given point moves from torus to torus**, but every torus is chosen through the transformed point, so the original point lies exactly on the image of each of them. Right.
* **The passage from the parameters (v,ϑ) to the initial value** (Lemma 10.1, new proof) is right, and uniform in N.
* **Section 13.** The list of the places where the special form of a\_n is used is complete. Its smallest margin (9.7·10⁻⁸, in (13.6)) is positive, and it has to beat only an additive constant 3·10⁻⁵.

## 2. Findings

The corrections change eight lines; the changed file compiles without error to 70 pages.

| No. | Place | What is wrong | How serious | Corrected text |
|---|---|---|---|---|
| F1 | l. 37, abstract | "Let the Fourier coefficients of the initial value be independent random variables with the variances A⟨n⟩^{−M} …". The distribution is not named. As it stands, the sentence claims the theorem for all independent random variables with these variances, for instance for u\_n(0) = ±a\_n^{1/2} with random signs. Then the actions are not random at all, and the proof gives nothing. Proved are the Gaussian case and the uniform distribution on the annulus or the disc. | Should be changed. It is the only sentence of the paper which says more than is proved, and it is in the abstract. No proof is touched. | "independent complex Gaussian random variables" (in the sense of Theorem 2: mean 0, rotation invariant law) |
| F2 | l. 1273, Lemma 8.1 | "let (6.1) hold on the box B\_n". (6.1) is a statement for all n' \< n, but in this lemma n' is one fixed number. The proof uses (6.1) for the generations n', …, n−1, and (5.7), i.e. (6.1) for all generations below n. | Clarification; the lemma is applied correctly in Section 8.2 | "… on the box B\_n for all generations below n" |
| F3 | l. 1352, proof of Prop. 8.2 | "a box of generation n in 𝒢\_n": 𝒢\_n is a set of points v, not of boxes. | Clarification | "a box of generation n which is contained in 𝒢\_n" |
| F4 | l. 1775, Section 13.3 | "In (c) only the units are used." The proof of Lemma 5.5(c) uses also that the modes with ⟨j⟩ ≥ Y\_l^{1/4} are not close, i.e. (5.3). Section 14.3 (l. 1948) says it correctly. | Harmless, since (5.3) remains true | "In (c) only the units and (5.3) are used." |
| F5 | l. 2307, Provenance | The remark on the size of A\_0 is attributed to the sixth auditor only. The public report of the fifth auditor contains the same bound (its finding 7). | Attribution | "… is due to the fifth and the sixth auditor, parts of the description of the proof in Section 1.5 to the sixth one, and the heuristic remark on data with k·ω = 0 in Section 11 to the fourth one." |
| F6 | l. 276, Section 1.7 (optional) | The announcement of the use of the letter n is not exact: in Section 4 (l. 669) and in Proposition 9.5 (l. 1471) n is a mode, too. | Wording | "The letter n denotes a mode in Sections 1–4, and the number of a generation in Sections 5–10; where no confusion is possible, for instance in the equations i u̇\_n = ∂H\_N/∂ū\_n, in Section 10, and in Sections 13–15, it denotes also a mode." |
| F7 | l. 2248, Appendix A (optional) | The first table is announced as the list for Sections 4–10, but its last row is ε of Section 13. | Wording | "…, and the number ε of Section 13" |
| F8 | l. 2279, Appendix A (optional) | "The sizes of the functions themselves are the tenth powers of these numbers": this is true in relation to the units, because the quasi-norms contain the weights. | Wording | "The sizes of the functions themselves, in relation to the units, are …" |

No change is needed at l. 37 for the example A·exp(−(log⟨n⟩)^{3/2}). It does not satisfy (1.8) literally, because ℒ'(t) = (3/2)t^{1/2} is smaller than M\_0 for small t. It is covered by Comment 7 with Sections 14.4 (3) and 15.7, where A\_1 and A\_2 depend also on ℒ.

## 3. Verdict for every numbered statement, and on what its constants depend

"m\_\*(f,M)" means: true for m\_0 ≥ m\_\*(f,M), i.e. for A ≤ A\_\*(f,M). Nothing depends on n, N, the box, v, ϑ or k, unless this is said.

### My part

| Statement | Line | Verdict | Constants |
|---|---|---|---|
| (5.1), (5.3)–(5.8) | 789–861 | VALID | only q, M, μ, g |
| (5.2) | 800 | VALID | m\_\*(f,M), because C\_1 may depend on f and M |
| Lemma 5.1 | 863 | VALID | absolute numbers |
| (𝒮\_n) with (6.1)–(6.5), "good" | 1005–1033 | VALID (consistent, not circular) | m\_\*(f,M) |
| Proposition 6.1 | 1035 | VALID | m\_\*(f,M) |
| Lemma 6.2, (6.6), (6.7) | 1043 | VALID | m\_\*(f,M) |
| (6.8) | 1078 | VALID | M ≥ 10¹⁵ and m\_0 large |
| Lemma 6.3, (6.9)–(6.11) | 1083 | VALID | C(f) in (6.9); m\_\*(f,M) |
| (6.12)–(6.15), Remark on θ\_\* | 1130–1186 | VALID | m\_\*(f,M) |
| (7.1) | 1193 | VALID | C(f), independent of k and ξ |
| (7.2) | 1213 | VALID | none |
| Lemma 7.1 | 1218 | VALID | 16/\|b\|; m\_\*(f,M); independent of k and χ |
| Lemma 7.2 | 1250 | VALID | as Lemma 7.1; the proof gives 4/\|b\| |
| Lemma 8.1, (8.1) | 1272 | VALID (hypothesis made precise by F2) | C(q); m\_\*(f,M) |
| (8.2), proof of (6.4) | 1327–1338 | VALID | m\_\*(f,M) |
| Proposition 8.2 | 1344 | VALID (wording: F3) | m\_\*(f,M), also through 1/\|b\| |
| Lemma 8.3 | 1363 | VALID | none |
| Lemma 9.1 | 1384 | VALID | m\_\*(f,M) |
| Lemma 9.2 | 1410 | VALID | absolute numbers (8 and 16) |
| Lemma 9.3, (9.1) | 1432 | VALID | C(f) |
| Lemma 9.4 | 1449 | VALID | qualitative; n\_N depends on N |
| Proposition 9.5, (9.2) | 1468 | VALID | (b), (d): m\_\*(f,M); (c): ε\_j(L) depends on f, M, A, j only |
| Lemma 9.6 | 1502 | VALID | C(f) |
| Lemma 10.1, (10.1) | 1523 | VALID | C(f,M), independent of N, Y, 𝔅 |
| (10.2), Lemma 10.2 | 1552, 1556 | VALID | A\_\*(f,M); n\_ι depends on f, M, A, ι |
| Theorem 1, Corollary, (10.3) | 83, 106, 1566 | VALID | A\_0(f,M) |
| (13.1)–(13.4), Lemma 13.1 | 1689–1722 | VALID | absolute numbers |
| (R) implies Theorem 2 | 1724–1726 | VALID | A\_1(f,M) |
| (13.5), Lemma 13.2 | 1731, 1736 | VALID | A\_\*(f,M), independent of the sequence s |
| Section 13.3, (13.6), (13.7) | 1758–1793 | VALID WITH MINOR FIXES (F4) | as in Sections 5–10, independent of s; only ε\_j(L) may depend on s |
| Theorem 2 | 116 | VALID | A\_1(f,M) |
| Remarks (1), (2) after 13.3 | 1795 | VALID | in (2) also on c\_1, c\_2 |
| Appendix A | 2246 | VALID WITH MINOR FIXES (F7, F8) | – |

### Other parts (second look)

| Statement | Line | Verdict | Constants |
|---|---|---|---|
| Lemmas 2.1, 2.2 | 302, 323 | VALID | f |
| Lemmas 3.1–3.4, Proposition 3.5, Lemma 3.6, (3.7), Remarks in 3.7 | 351–571 | VALID | f, q; Lemma 3.6 also on M |
| Lemmas 4.1–4.6 | 643–782 | VALID | absolute; in 4.6 also on C\_R |
| Lemmas 5.2–5.5 | 886–990 | VALID | q; M; f; m\_\*(f,M) |
| Section 11, item 5 (bound for A\_0) | 1618–1628 | VALID | C(f) |
| Lemmas 14.1–14.3, Sections 14.3, 14.4, Theorem 3 | 167, 1800–1998 | VALID | f, C\_\*, α\_\*; in 14.4 (3) also ℒ |
| Lemma 15.1, Proposition 15.2, Lemma 15.3, Sections 15.5–15.7, Theorem 4, Main Theorem | 60, 179, 2000–2244 | VALID | f, C\_\*, α\_\*; in 15.7 also ℒ |
| Abstract; Section 1.7; Provenance | 37; 276; 2307 | VALID WITH MINOR FIXES (F1; F6; F5) | – |

## 4. Line by line: the definitions, and five groups (a) to (e)

### 4.0 The definitions: Sections 5.1–5.3 and 6.1–6.5

* **(5.2)** 100·3/q = 3·10⁻⁶ \< 10⁻⁵, and the powers of 2ⁿm\_n do not matter, because m\_n ≥ (1+μ)ⁿm\_0. Υ\_n ≤ 2^{0.01Δ\_n} follows from Δ\_n ≥ μm\_n.
* **(5.3)** For a close mode ⟨j⟩^{M−q} ≤ 2^{(1.2+g)m\_n}. Then 1.21/(M−q) ≤ 1.3/M and 1.3q/M ≤ 1.3·10⁻⁷. 𝒜\_0 = ∅ because A \< 2^{−0.99m\_0}.
* **(5.4), (5.5)** Y\_n^{−q/2} = 2^{−1.5m\_n}. In (5.5) the three kinds of terms are ≤ ⟨i⟩^{−M/2}, 2^{−0.3m\_n}, 2^{−0.9(m\_n−m\_{n'})}. The last one needs 3·10⁻⁸ \< 4·10⁻⁵ for the number of the i.
* **(5.6)–(5.8)** The half width of the interval of v\_j is (¼+¾A^{1/2}/⟨j⟩)a\_j. (5.7) gives J\_j ∈ [0.2a\_j, 2.1a\_j], and J\_j ≥ 8𝔲\_{n,j} for close modes needs 2^{gm\_0} ≥ 40.
* **Lemma 5.1** The largest loss of units is 2^{2.4Δ\_n}, in the third case 2^{1.2Δ\_n+2gm\_{n+1}} with 2gm\_{n+1} ≤ 0.21Δ\_n; together 0.24+0.021+0.01 ≤ 0.28. All hypotheses of Lemma 4.5 are verified.
* **6.1** (𝒮\_n) is consistent: F\_n and h\_n depend on the boxes and on ϑ, but not on v ∈ B\_{n+1}. This is what gives the derivatives in (6.2) a meaning. The order is not circular: (𝒮\_n) with (6.4) ⇒ Proposition 6.1, with (6.1) at n+1 ⇒ Lemma 8.1 at n+1 ⇒ (6.4) at n+1.
* **Lemma 6.2** (a) Q\_n ≤ 2^{(m\_n−m\_{n'})/2}, while the units shrink by 2^{−1.2(m\_n−m\_{n'})}. (b) The correction e\_{n'} has the size 2^{−2.448m\_{n'}}, the smallest unit is 2^{−2.4m\_{n'}}, so the second derivatives are ≤ 2^{−0.047m\_{n'}}/d\_ij, and the sum over n' is ≤ ¼A^κ. (6.7): 4.8−2.448 = 2.352, and 0.9+2.4−2.448 = 0.852 with the additional 1.5m\_n.
* **(6.8)** The exponent is (0.99m\_0 − 0.4895m\_n + 4)/M ≤ (m\_0+4)/M.
* **Lemma 6.3** (a) Σ\_i b\_{n+1,i} ≤ C2^{−m\_{n+1}(1−1.1/M)}, so the difference is smaller than χ\_{n+1} by the factor 2^{−(μ/8−2/M)m\_{n+1}+C}. (b) The point of Lemma 4.4 differs from (J,𝗆) by at most C2^{−1.2m\_n}. (c) D(k) is an integer, and the perturbation is ≤ K\_{n+1}A^κ/𝗐\_n ≤ ½.
* **(6.10)–(6.13)** The sign in {h\_n,F\_n} = −Y\_{(n)} agrees with iu̇ = ∂\_ūF, θ̇ = ∂\_IF, İ = −∂\_θF. (6.12) is quadratic: 0.0724+0.1725 > 0.2448. The terms V^{(l)} lose nothing, because F\_n contains only modes of Λ\_n ⊂ Λ\_{l−1}.
* **6.5** I checked all entries of the table for Δ, also those with a spectator, and the induction (6.2) with η\_{n+1} = η\_n+2^{−0.7m\_n}.

### (a) Section 7

1. **What is random.** Given the box B\_n, the point v is uniformly distributed in B\_n, a product of intervals. Nothing else is used. All earlier decisions are functions of the boxes and of the fixed angles ϑ, so k·Ω^{(n)} is a fixed function on B\_n. No independence between the generations is claimed or needed; Proposition 8.2 works with conditional mean values.
2. **The derivative (7.1).** dΩ\_j/dv\_i = −b δ\_ij + O(A^κ/d\_ij) + T\_j, where T\_j, the contribution of the mass, does not depend on i, and |T\_j| ≤ C(f)A^κ/⟨j⟩. The terms with η\_n are controlled by Σ\_h|∂\_h∂\_jh\_n|⟨h⟩^{−2} ≤ C(f)/⟨j⟩, the mass terms carry the factor |Σξ\_i|, the main error is bounded by Schur's test with the weights ⟨h⟩^{−1/2}, and for j ∉ 𝒜\_n one has d\_{hj} ≥ 𝗐\_n. Right.
3. **The three cases.** In all of them k·ξ = ‖ξ‖², ‖ξ‖\_1 ≤ 4‖ξ‖² and ‖ξ‖² ≥ ½, because k' is a vector of integers. In (γ) #𝒜\_n = 2𝗐\_n−1 ≥ 2K\_{n+1}, and Cauchy–Schwarz on the support of k' gives ‖ξ‖² ≥ ½‖k'‖². In (β) the mass is not cancelled, and the error is C(f)A^κK\_{n+1}‖ξ‖². This case is not empty: as long as m\_n ≲ 2.02m\_0 + 10.2M, there are few active modes, while |k| can be large. There m\_n ≤ 2.03m\_0+11M, so K\_{n+1} ≤ 2^{1.02m\_0/M+7} ≤ A^{−κ/2}. Right.
4. **The size of k.** It cancels: the strip has the length 4χ/(|b|‖ξ‖²), and the factor in (7.2) is ‖ξ‖\_1 ≤ 4‖ξ‖². So the bound (16/|b|)2^{m\_n}χ does not depend on k.
5. **Why there is no sum over infinitely many k.** The quasi-norm is a sum over the indices k, formed with the supremum over v ∈ B\_n. So the numbers [[R\_{n,k}]] are constant on B\_n, their sum is r\_n, and the mean value of the resonant part is at most (32/|b|)2^{m\_n}χ\_{n+1}·r\_n. The indices |k| > K\_{n+1} cost e^{−32sδ\_nK\_{n+1}} ≤ e^{−3.2m\_{n+1}}. The loss of units enters with the power s = 1/10, the small probability with the power 1; this is why the product converges.
6. **Σk\_jj² = 0.** Neither D(k) nor the momentum occurs in the proof of Lemma 7.1 (or in my second one). So resonant indices with D(k) = 0 are no special case. (In the paper (γ) is the name of the case "not all modes are active, 𝗐\_n ≥ 32K\_{n+1}".) An index without an active mode has a divisor ≥ ½ if D(k) ≠ 0 (Lemma 6.3(c)); if D(k) = 0, it is weak and is kept.
7. **Sum over the generations.** P(𝒢\_{n−1}∖𝒢\_n) ≤ 2·2^{−0.0027m\_n} and m\_n ≥ (1+nμ)m\_0, so the sum is ≤ 4·2^{−0.0027m\_0} ≤ A^{0.002}. Right.
8. **Lemma 7.2.** ξ = k−2p·e\_{i'} gives Σξ\_i = −p and the main term −b(‖k‖²+2p²): the mass and Ω\_\* help, with the right sign. Right.

### (b) Section 8

1. **Lemma 8.1.** A term which was small in the units of the generation n', and which is weak at n−1, is written directly in the coordinates of the generation n. The loss is the change of the unit of one mode h ∈ supp k. The gain comes from the at least six k-letters: their amplitudes shrink with the units, or they are ≤ 2^{−0.495x⁻}. I checked: Φ is constant, then has the slope q, then is constant again, and the break points are in the right order (1.2x' ≤ 2.4x−0.99x⁻); all cases for the mode of minimal unit; only six letters carry an absolute constant C; and
   E\_1 ≤ −1.9650567x+1.97, E\_2 ≤ −1.7538667x+2.96, both with the maximum at x' = 0.825x⁻.
   Before the maximum the slope is 1.215 in E\_1, but only 0.015 in E\_2. So for E\_2 all early generations are nearly equally bad, and this lemma is the tightest place of the scheme.
2. **Brute force.** A search over x', the amplitudes and the modes, which uses only (5.3) and the definitions of "unit", "close" and "weak" (not Φ, β, λ\_j), gives max E\_1 = −1.9657x and max E\_2 = −1.7545x at x' = 0.824x. The critical configuration: six low modes with a\_j ≈ 2^{−1.2x'} ≈ 2^{−0.99x⁻}, which just become close at the generation n'.
3. **(6.4) and the sum over the earlier generations.** W\_{n+1} is the weak part of 𝖯\_0+Σ\_{n'≤n}E'\_{n'}+Σ\_{n'≤n+1}𝖵\_{n'}. 𝖯\_0 is covered by Lemma 5.5(b), the last 𝖵 by (6.13). Each of the other 2n+1 pieces is transported directly from the generation where it was born, so the factors 2^{0.28Δ} of the intermediate steps are not multiplied. The widths suffice (σ\_{n'}−4δ\_{n'}−σ\_{n+1} ≥ 28δ\_{n'}), and an index which is weak at n+1 is weak at all earlier generations. The sum is ≤ 2^{−0.1752m\_{n+1}−1}, since 0.1753 > 0.1752. Right.
4. **Proposition 8.2.** m\_n−(1−μ/8)m\_{n+1} ≤ −0.874875Δ\_n; with the loss 0.28Δ\_n there remains −0.594875Δ\_n, and −0.59Δ\_n absorbs the constant 32/|b|. The induction x\_n ≤ 2·2^{−0.1752m\_n} needs 0.4148Δ\_n ≥ 1. Chebyshev: 0.1752−0.1725 = 0.0027. The condition δ\_nK\_{n+1} ≥ m\_{n+1} for all n needs m\_0 ≳ 800M for M = 10¹⁵. This is allowed, since m\_\* depends on M, and it agrees with A\_0 ≤ C(f)3^{−M} in Section 11.
5. **Measurability (Lemma 8.3).** The bad set of the generation n depends only on the v\_j with ⟨j⟩ ≤ 2^{m\_n/M} and on the ϑ\_j with j ∈ Λ\_{n−1}: in the other directions there is only one interval, and the generating functions do not contain the other angles. For fixed boxes and fixed sets 𝒩\_{n'} all coefficients are continuous in ϑ, and r\_n is a supremum of such functions, so it is lower semicontinuous. So the sets are Borel sets, and Fubini's theorem can be applied in ϑ. Right.

### (c) Section 9

1. **How the moving point is controlled.** The point 𝗊 is fixed. At the generation n the torus {I = J^{(n)}(v)} is not prescribed; it is the torus through the transformed point u^{(n)}(v) = Φ\_{n−1}^{−1}∘…∘Φ\_0^{−1}(𝗊). So 𝗊 = 𝒯\_n(θ^{(n)}(v)) exactly, for every n. By (6.1) the actions and the angles of the transformed point move by at most 2^{−0.7m\_n} in the polar units. So both converge, and 𝗊 = 𝒯(𝗑⁰) with 𝗑⁰ = lim θ^{(n)}(v). The paper proves this completely.
2. **Infinitely many transformations.** 𝒪\_{n+1} is contained in the 0.6-neighbourhood in the units of the generation n; Φ\_n(𝒪\_{n+1}) ⊂ 𝒪\_n since 2^{−n−3} ≥ 2·2^{−0.7m\_n}; the norms |·|\_n increase with n; the products of the derivatives are ≤ Π(1+2^{−0.7m\_i}) ≤ 2. I checked all entries of DΦ\_n in the normalized form, also those with spectators, and the sums over l. So |𝒯\_{n+1}−𝒯\_n|\_0 ≤ 4·2^{−0.7m\_n}. The second case of Lemma 9.2(b) is right, because the transformations of the generations n' \< ν do not contain the angles with ⟨l⟩ > L.
3. **Frequencies.** The bracket in the proof of Lemma 9.3 gives 2^{−1.9m\_n}, and ∂\_je\_n gives 2^{−2.448m\_n+…}; both are ≤ 2^{−1.8m\_n}/⟨j⟩.
4. **The solution lies on the torus** (Proposition 9.5 in the paper). For fixed N all modes are active for n ≥ n\_N. Then nothing is weak, no term V is left, H\_n = h\_n+R\_n, and the error of the vector field is C2^{−1.7248m\_n} → 0. The integrated equations pass to the limit. The step back to the original variables (the phase e^{−iθ\_\*}, 𝖺\_1(θ+φ𝟏) = 𝖺\_1(θ), ω̂ = ω+ω\_\*𝟏) is right.
5. **The factor A^{1/2}.** The norm |·|\_0 measures the action of the mode h in a unit ≤ a\_h/50. So the relative change by the tori is ≤ C2^{−0.7m\_0} ≤ A^{0.7} for every mode, and Ξ changes the mode j by at most C(f,M)A^{3/2}⟨j⟩^{−M/2−1} ≤ C(f,M)A·v\_j^{1/2}. Both are ≤ A^{1/2} with room. No constant depends on the generation or on the mode.

### (d) Section 10

1. **The new proof of Lemma 10.1.** What is needed is a bound which does not depend on N. This is achieved by conditioning on the high modes u\_2: only the determinant in the modes ⟨j⟩ ≤ Y occurs. By (10.1) the row sums are t\_𝔫 = C(f,M)A/⟨n⟩. After division of the rows by 1−t\_𝔫 the matrix does not decrease the maximum norm, so all eigenvalues have absolute value ≥ 1, and |det(1+𝖳)| ≥ Π(1−t\_𝔫) ≥ (eY)^{−C(f,M)A}. Right, and sharp for 𝖳 = −diag(t\_𝔫). T is injective, because T−id has a Lipschitz constant \< 1 on a convex set.
2. **Why a set which is good for the parameters is good for the initial value.** (v,ϑ) are the polar coordinates of Θ(𝐮\_N), and 𝐮\_N is the initial value. The bad set of the generation n depends only on the coordinates ≤ Y\_n, and for such a set the law of (v,ϑ) has at most the factor (eY\_n)^{A^{1/3}} against the uniform law. So P(bad at n) ≤ (eY\_n)^{A^{1/3}}·2·2^{−0.0027m\_n} ≤ 2^{−0.0026m\_n}. A bound of the density for all modes at once would not be uniform in N. It is essential that the bad set of each generation depends on few coordinates only, and this is Lemma 8.3.
3. **N → ∞.** ε\_j(L) in Proposition 9.5(c) does not depend on N, v, ϑ, so the functions g\_j^{(N)} are equicontinuous on 𝕋^ℤ. The event "good for infinitely many N" has a probability ≥ limsup P(good for N). The equation passes to the limit in its integrated form, since H^σ is an algebra. 𝒦(𝗑) = u(0) is exact, because 𝒦^{(r)}(𝗑^{(r)}) = 𝐮\_{N\_r}.
4. **Injectivity.** (2/π)·dist(θ\_j−θ'\_j) ≤ 2A^{1/2}·dist\_∞ for all j, so dist\_∞ = 0. Right.
5. **Rational independence.** For each k one generation n\_ι is chosen, which depends only on f, M, A, ι. Then |k·ω̂^{(r)}| ≥ ½χ\_{n\_ι+1} for all large r, and this lower bound survives the limit. The sum over ι is made small by 2^{−ι}. Right.
6. **Constants of (1.4), (1.5).** ((1+A^{1/2})/(1−A^{1/2}))²−1 ≤ 5A^{1/2} for small A, and 2A^{1/25}/⟨n⟩ is (9.1) with κ = 1/25.

### (e) Section 13

1. **Mixture.** If S has the density xe^{−x} and U is uniform and independent of S, then |γ|² = SU. Given S and the dyadic interval of U, |γ|² is uniform on (s/2, s], s = 2^{−i}S. So γ\_n = s\_n^{1/2}ζ\_n with independent sequences (s\_n), (ζ\_n). (13.2) is right.
2. **Small Gaussian values.** P(s\_n \< A^ε⟨n⟩^{−1.1} for some n) ≤ CA^ε. The new problem is a mode n with a small s\_n between modes with larger ones: the relative change of the mode n by the first transformation contains (s\_{n+d}/s\_n)^{1/2}. The gain 1/⟨n⟩ of the first transformation compensates it: τ\_n ≤ CA^{1/2−ε}⟨n⟩^{−0.4}. For the product of the factors 1+3τ\_j one needs more, namely Στ\_n ≤ A^{1/3}log(eY). This is Lemma 13.1; I checked the variances, the dependence of at most three indices, and the sum over the dyadic blocks.
3. **Changes in Sections 5–10.** I compared the list with all places where a\_j, M, K\_n occur. It is complete, except for the harmless F4. 𝒜\_n is defined with ā\_j, so 𝗐\_n, (6.8) and the whole of Section 7 do not change. Λ\_n^c is defined with a\_j, so it need not be an interval, and this is used nowhere.
4. **(13.6).** The margins are tiny: 0.99−0.99ε−0.3(1+μ)/q = 0.989990097 against 0.98999. But the additive constant is 3·10⁻⁵, so m\_0 ≥ 310 is enough.
5. **(R) for a fixed sequence s, with A\_\* independent of s.** Right. Only the third property in (13.4) (convergence in H^σ) and ε\_j(L) are not uniform in s, and they are used only for fixed s.
6. **The set of the exceptional A.** The set of the pairs (A,u(0)) for which (a)–(c) hold is a projection of a Borel set, so it is measurable for the completions, and Fubini's theorem can be used in (A,γ). Then E λ\_l ≤ 2^{−10⁻⁶l}, so λ\_l → 0 almost surely by Chebyshev and Borel–Cantelli, and the density at A = 0 is 0. Right.

## 5. Own second derivations

### 5.1 Lemma 7.1 with one or two coordinates instead of the direction k'

Let K = K\_{n+1}, and d\_ij = max(⟨i⟩,⟨j⟩) for i ≠ j, d\_ii = 1, as in the paper. By (6.2), (6.6) we have dΩ\_j/dv\_i = −b δ\_ij+E\_ji+T\_j with |E\_ji| ≤ C(f)A^κ/d\_ij, |T\_j| ≤ C(f)A^κ/⟨j⟩, and T\_j does not depend on i.

*Case 1: 𝒜\_n ≠ ℤ\_N, 𝗐\_n ≥ 32K.* Choose i ∈ 𝒜\_n for which |k\_i|⟨i⟩^{1/2} is maximal; then |k\_i| ≥ 1. We have Σ\_{j∈𝒜\_n}|k\_j|/d\_ij ≤ |k\_i|⟨i⟩^{1/2}Σ\_j⟨j⟩^{−1/2}/d\_ij ≤ C|k\_i|, and the j ∉ 𝒜\_n contribute at most K/𝗐\_n ≤ 1/32. There are at least 𝗐\_n−1 ≥ 32K−1 modes i' ∈ 𝒜\_n with ⟨i'⟩ ≥ 𝗐\_n/2, and at most K of them belong to supp k; choose i' outside supp k. Then Σ\_j|k\_j|/d\_{i'j} ≤ 2K/𝗐\_n ≤ 1/16. Along ξ = e\_i−e\_{i'} the terms T\_j cancel. So the derivative of k·Ω is −bk\_i(1+O(C(f)A^κ)), its absolute value is ≥ ½|b|, and ‖ξ‖\_1 = 2. By (7.2) the probability is at most (8/|b|)2^{m\_n}χ.

*Case 2: 𝒜\_n ≠ ℤ\_N, 𝗐\_n \< 32K.* Take ξ = e\_i, i ∈ supp k ∩ 𝒜\_n. The error is at most C(f)A^κK ≤ C(f)A^{κ/2} (as in the paper, m\_n ≤ 2.03m\_0+11M). The probability is at most (4/|b|)2^{m\_n}χ.

*Case 3: 𝒜\_n = ℤ\_N.* Take ξ = k. Then Σξ\_i = 0, the derivative is −b‖k‖²+O(C(f)A^κ‖k‖²) by Schur's test, and ‖k‖\_1 ≤ ‖k‖². The probability is at most (4/|b|)2^{m\_n}χ. ∎

So the bound holds even with 8/|b|, uniformly in k. The momentum and D(k) do not occur; Σk\_j = 0 is used only in case 3.

### 5.2 Lemma 8.1 with close and far modes

Notation of the paper: x = m\_n, x⁻ = m\_{n−1}, x' = m\_{n'}, τ = 2·10⁻⁷x; λ\_j ≤ 1 is the gain of a k-letter of the mode j. Let h be the mode with minimal unit in the new monomial. Only the case h ∈ supp k needs an argument. Otherwise nothing is lost, and the six k-letters give E\_1 with the following bound.

*Gain of a k-letter.* As j is not active at n−1, a\_j \< 2^{−0.99x⁻}. If j is close at n, then ⟨j⟩^q ≤ 2^τ by (5.3), and a\_j is compared with a unit ≥ 2^{−(1.2+2g)x'−τ}. If j is far at n, it is far at n', and the ratio of the units is ϱ(⟨j⟩), ϱ(w) = u\_n(w)/u\_{n'}(w) ≤ 2^{−1.2(x−x')}. In both cases λ\_j² ≤ 2^{2gx'+τ−(0.99x⁻−1.2x')\_+}.

*(i) h and its partner h' are far at n.* Here h' = h if |k\_h| ≥ 2; otherwise h' ≠ h and ⟨h'⟩ ≥ ⟨h⟩/r, by the momentum. The loss is at most 1/ϱ(⟨h⟩). The function ϱ is nonincreasing, and its logarithm has a slope ≥ −q with respect to log w. So loss·λ\_hλ\_{h'} ≤ (ϱ(⟨h'⟩)/ϱ(⟨h⟩))^{1/2} ≤ r^{q/2}. The four other k-letters give the exponent −2.385x'−2(0.99x⁻−1.2x')\_+ ≤ −1.967625x⁻, up to 4gx+2τ.

*(ii) h or h' is close at n.* Then ⟨h⟩^q ≤ r^q2^τ, so the loss is at most r^q2^{1.2(x−x')+2gx+τ}, and all six k-letters are left. The exponent is

−2.385x' − 3(0.99x⁻−1.2x')\_+ + 1.2(x−x') + 8gx + 4τ.

Its slope in x' is +0.015 for x' \< 0.825x⁻ and −3.585 for x' > 0.825x⁻. So it is at most 1.2x−2.957625x⁻+8gx+4τ ≤ −1.753866x+3. This is the number E\_2 of the paper. ∎

So case (ii), not case (i), is the dangerous one.

### 5.3 The determinant in Lemma 10.1

Let t = max t\_𝔫 \< 1. Then |(𝖳^j)\_{𝔫𝔫}| ≤ t\_𝔫t^{j−1}, so |log|det(1+𝖳)|| ≤ Σ\_{j≥1}|tr 𝖳^j|/j ≤ Σ\_𝔫t\_𝔫/(1−t) ≤ C(f,M)A log(eY). This is the same bound, from both sides. ∎

## 6. Exponents of Sections 5–10 and 13 in exact rational arithmetic

The program `exponents.py` (rational numbers only) checks 93 inequalities; none is violated. The most important ones are listed here as coefficients of m\_n, or of the quantity which is named. Additive constants are not included; they are absorbed for large m\_0.

| Place | Inequality | Margin |
|---|---|---|
| (5.2) | Y\_n^{100}: 3·10⁻⁶ \< 10⁻⁵ | 7·10⁻⁶ |
| 5.1 | Υ\_n ≤ 2^{0.01Δ\_n}: 10⁻⁵ ≤ 0.01μ | 0 (≤ is enough) |
| (5.3) | 1.21/(M−q) ≤ 1.3/M; 1.3q/M = 1.3·10⁻⁷ ≤ 2·10⁻⁷ | 7·10⁻⁸ |
| (5.5) | 3·10⁻⁸ \< 0.09·μ/(1+μ) = 8.99·10⁻⁵ | 9.0·10⁻⁵ |
| Lemma 5.1 | 2g(1+μ) = 2.002·10⁻⁴ ≤ 0.21μ = 2.1·10⁻⁴ | 9.8·10⁻⁶ |
| Lemma 5.1 | 0.24+0.021+0.01 = 0.271 ≤ 0.28 (per Δ\_n) | 0.009 |
| Lemma 5.5(a), (b) | 0.176979 ≥ 0.1769; 0.176682 ≥ 0.1765 (Υ\_n uses 10⁻⁵) | 7.9·10⁻⁵; 1.8·10⁻⁴ |
| (6.6) | 2.448−2.4 = 0.048 ≥ 0.047; 0.99κ = 0.0396 \< 0.047 | 10⁻³; 7.4·10⁻³ |
| (6.7) | 2.352/1.001 = 2.34966 and 0.852/1.001+1.5 = 2.35115 \< 2.4 | 0.049 |
| Lemma 6.3(a) | 1−2/M > 1−μ/8 | 1.25·10⁻⁴ |
| (6.11) | 0.1725−0.1(1−μ/8)(1+μ) = 0.0724125 ≥ 0.0724 | 1.25·10⁻⁵ |
| (6.12) | 0.0724+0.1725−10⁻⁵ ≥ 0.2448 | 9·10⁻⁵ |
| 6.5 | 0.0724−2sg−10⁻⁵ = 0.07237 ≥ 0.0723 | 7·10⁻⁵ |
| 7.1 (β) | 0.99/0.4895 = 2.0225 ≤ 2.03; 5/0.4895 = 10.215 ≤ 11; 0.5005·2.03 = 1.01602 ≤ 1.02; 1.02/M \< 0.99κ/2 | 7.5·10⁻³; 0.78; 4·10⁻³; 0.0198 |
| Lemma 8.1, E\_1 | −1.9650567 ≤ −1.965 (needed: ≤ −1.753) | 5.7·10⁻⁵ (0.212) |
| Lemma 8.1, E\_2 | −1.7538667 ≤ −1.75386 (needed: ≤ −1.753; Υ\_n uses 10⁻⁴ of it) | 6.8·10⁻⁶ (8.7·10⁻⁴) |
| 8.2 | 0.1753 > 0.1752 | 10⁻⁴ |
| 8.3 | 0.28−0.874875 = −0.594875 ≤ −0.59 (per Δ\_n) | 4.9·10⁻³ |
| 8.3 | 0.1752−0.1725 ≥ 0.0027; 0.99·0.002 \< 0.0027 | 0 (≥ is enough); 7.2·10⁻⁴ |
| Lemma 9.1 | 0.72−3·10⁻⁸−2g−10⁻⁵ ≥ 0.7 | 0.0198 |
| Lemma 9.3 | 1.9 ≥ 1.8; 2.4478 ≥ 1.8 | 0.1 |
| Lemma 9.4 | 1.725−2g ≥ 1.7 | 0.0248 |
| 9.5(b) | 0.99·0.7 \< 0.7 | 7·10⁻³ |
| Lemma 9.6 | 1.8 > 1.000875 | 0.8 |
| 10.2 | 0.874875 ≥ 0.87 (per Δ\_n); Y\_{n+1}: 3.003·10⁻⁸ ≤ 0.01μ | 4.9·10⁻³; 10⁻⁵ |
| Lemma 10.2 | 0.0026 \< 0.0027; 0.99·0.0015 \< 0.0026 | 10⁻⁴; 1.1·10⁻³ |
| Lemma 13.1 | ½−1/10 > 1/3; 1/6 \< 1/5; 10⁻⁶ \< ε/2 = 5·10⁻⁶ | 0.067; 0.033; 4·10⁻⁶ |
| Lemma 13.2 | 1−ε−½ > 1/3; 2(1−ε) > 3/2 | 0.167; 0.5 |
| (13.6), first | 0.99(1+ε)+1.1/M ≤ 0.99002 | 1.0·10⁻⁵ |
| (13.6), second | 0.99(1−ε)−0.3(1+μ)/q = 0.989990097 ≥ 0.98999 | **9.7·10⁻⁸** |
| (13.6), third | 0.99(1−ε) = 0.9899901 ≥ 0.98999 (per m\_0) | **1.0·10⁻⁷** |
| Lemma 5.3 in 13.3 | 1.98ε+6·10⁻⁸ ≤ 3ε | 1.0·10⁻⁵ |
| Lemma 5.5 in 13.3 | 0.176976 ≥ 0.1769; 0.176679 ≥ 0.1765 (Υ\_n uses 10⁻⁵) | 7.6·10⁻⁵; 1.8·10⁻⁴ |
| 6.5 in 13.3 | 0.0724−2.3·10⁻⁵−10⁻⁵ ≥ 0.0723 | 6.7·10⁻⁵ |
| Lemma 8.1 in 13.3, E\_2 | −1.7538369 ≤ −1.75383 (needed: ≤ −1.753) | 6.9·10⁻⁶ (8.4·10⁻⁴) |

**Smallest margins.** (i) In (13.6), 9.7·10⁻⁸ and 1.0·10⁻⁷; harmless, because the additive constant is only 3·10⁻⁵. (ii) The relations between the basic numbers: 1.3q/M against 2·10⁻⁷, Y\_n^{100} against Υ\_n, 2g(1+μ) against 0.21μ. (iii) The margins on which the scheme really depends: Lemma 8.1 (0.175387 against 0.1753), Lemma 5.5(a) (0.176979 against 0.1769) and (6.11).

**Why the scheme closes.** Let 2^{−βm\_n} be the size of the strong and weak terms, in relation to the units. The new error is 2^{−(2β−1.000875)m\_n}, and it must be smaller than the smallest unit 2^{−2.4m\_n}, because otherwise its second derivatives destroy the twist −b. So β > 1.70044. The weak terms allow β \< 1.75387 (Lemma 8.1). The paper takes β = 1.725 for the strong and 1.752 for the weak terms. So the numbers are not accidental: there is a window of the length 0.053. The exponent s of the quasi-norms has room, too: s(2.4+0.2+1.752) \< 0.875 is true for s \< 0.201, and s = 0.1. All numbers in both tables of Appendix A agree with my list.

## 7. Is a constant used before it is chosen?

No. The order is: q, M, μ, g, s, κ; then the constants of Sections 3 and 4, which depend on f and q (and M); then m\_\*(f,M); then A, which determines m\_0 and all sequences; then n\_ι and ε\_j(L), which depend also on A and on ι or j. The sets 𝒩(B\_{n+1}) depend on the box and on ϑ, but no estimate does. In Lemma 8.1 the constants C(q) are absorbed by (5.2), where C\_1 may depend on f and M; this is allowed, since m\_\* is chosen afterwards. In Section 13 the sequence s is fixed after A\_\* has been chosen. In Section 14 M is replaced by C\_\*, α\_\*.

## 8. Attempts to break the statements

**Resonant quadruples.** n\_1+n\_2 = n\_3+n\_4 and n\_1²+n\_2² = n\_3²+n\_4² imply {n\_1,n\_2} = {n\_3,n\_4}, since n\_1²+n\_2²−n\_3²−n\_4² = 2(n\_1−n\_3)(n\_1−n\_4). So a resonant quartic term contains only actions, and it gives the twist −b|u\_n|². This is why Lemma 3.2 gives |k| ≥ 6 for weak terms. With four letters the scheme would fail: the exponent of a weak term would be −1.98+1.2 = −0.78 instead of −1.77. The paper says this clearly: for Dirichlet conditions the method fails (l. 268), and with an exact resonance of four waves (𝕋^d, some Fourier multipliers) the statement (1.4) is false by Remark (2) in Section 3.7. I checked the proof of this remark; it is right.

**Six-wave resonances for f(y) = y+f\_2y².** For example k = 2e\_2+e\_{−1}−2e\_0−e\_3. The divisor is −b(2I\_2+I\_{−1}−2I\_0−I\_3)+…, and it is small on a thin set of data. There the term is not removed, and the box becomes bad. Inside the resonance one expects changes of the actions of the relative order A^{1/2}, outside it of the order A. So (1.4) with 5A^{1/2} is compatible with this mechanism for typical data. Direct integration of the Galerkin system (N = 4, a\_n = A⟨n⟩^{−2}) agrees: for data with k·I(0) = 0 the relative oscillation of the actions is 0.274, 0.187, 0.122, 0.0755 for f\_2 = 3 and A = 0.0024, 0.0012, 0.0006, 0.0003, i.e. 5.6, 5.4, 5.0, 4.4 times A^{1/2}. For f\_2 = 0 (integrable equation) nothing happens.

**Typical data in the resonant model.** I integrated the resonant terms of order four and six for f(y) = y+f\_2y², |n| ≤ N, and random Gaussian data. After scaling, ε = f\_2A is the only small parameter. The integration time is 500ε^{−1/2} in units of the nonlinear time 1/A. "Oscillation" is the maximum of | |u\_n(t)|/|u\_n(0)| − 1 | over all modes and all times.

| Case | ε | samples | median | > ε^{1/2} | > 3ε^{1/2} | > 10ε^{1/2} |
|---|---|---|---|---|---|---|
| \|n\| ≤ 3, variances A⟨n⟩^{−5} | 10⁻² | 400 | 4.7ε | 0.3100 | 0.0975 | 0.0175 |
| \|n\| ≤ 3, variances A⟨n⟩^{−5} | 10⁻³ | 400 | 5.0ε | 0.1075 | 0.0300 | 0.0000 |
| \|n\| ≤ 3, variances A⟨n⟩^{−5} | 10⁻⁴ | 400 | 5.0ε | 0.0350 | 0.0075 | 0.0000 |
| \|n\| ≤ 3, variances A⟨n⟩^{−5} | 10⁻⁵ | 400 | 5.0ε | 0.0050 | 0.0050 | 0.0025 |
| \|n\| ≤ 3, variances A⟨n⟩^{−5} | 10⁻⁶ | 400 | 5.0ε | 0.0050 | 0.0050 | 0.0000 |
| \|n\| ≤ 4, variances A⟨n⟩^{−3} | 10⁻² | 400 | 14.9ε | 0.6100 | 0.2900 | 0.0500 |
| \|n\| ≤ 4, variances A⟨n⟩^{−3} | 10⁻³ | 400 | 15.1ε | 0.3000 | 0.0750 | 0.0150 |
| \|n\| ≤ 4, variances A⟨n⟩^{−3} | 10⁻⁴ | 400 | 15.4ε | 0.0875 | 0.0225 | 0.0000 |
| \|n\| ≤ 4, variances A⟨n⟩^{−3} | 10⁻⁵ | 400 | 15.4ε | 0.0250 | 0.0025 | 0.0000 |

The median is proportional to ε. The fraction of data with an oscillation larger than ε^{1/2} decreases by a factor of about 0.3 per decade as long as more than a few samples are left, i.e. roughly like ε^{1/2}. This is what the proof predicts: O(A) for typical data, and thin resonance zones whose probability tends to 0. All lines of one case use the same 400 initial data, and for |n| ≤ 3 and ε = 10⁻⁵, 10⁻⁶ the same two of them are left. They lie almost exactly on a resonance: k·I(0) = 9·10⁻⁵ for k = e\_{−1}−2e\_0+2e\_2−e\_3, and k·I(0) = 3·10⁻³ for k = e\_{−2}−2e\_{−1}+2e\_1−e\_2. More generally, first order perturbation theory at the four resonant vectors k with six letters in |n| ≤ 3 agrees with the integrations (`res_distance.py`, ε ≤ 10⁻³): if the predicted oscillation is below 0.1ε^{1/2}, the measured one is between 0.5 and 1.8 times the prediction, with a median ratio of 0.95 to 0.99; and every sample with an oscillation above ε^{1/2} is one for which the prediction is above ½ε^{1/2}.

**The full Galerkin system** (N = 3, data as in Theorem 1 with a\_n = A⟨n⟩^{−2}, f(y) = y+3y², integration time 6.3A^{−3/2}; "oscillation" is here the maximum of | |u\_n(t)|²/|u\_n(0)|² − 1 |, the quantity in (1.4)):

| A | samples | median | median/A^{1/2} | > 5A^{1/2} | > 10A^{1/2} |
|---|---|---|---|---|---|
| 4·10⁻³ | 200 | 0.610 | 9.6 | 0.920 | 0.470 |
| 10⁻³ | 200 | 0.249 | 7.9 | 0.665 | 0.415 |
| 2.5·10⁻⁴ | 200 | 0.064 | 4.0 | 0.450 | 0.215 |

These amplitudes are only at the beginning of the asymptotic regime, because the coefficients of the six-wave terms are large. The tendency is the right one.

**Tiny actions |u\_n(0)|² for large n.** A small action would be fatal if a lower bound for a divisor had to come from it. It never has to. If a mode of k is active, this mode alone moves the divisor by about |b|2^{−m\_n} within the box. If no mode of k is active, then the divisor is ≥ ½, or D(k) = 0 and the term is weak, i.e. small enough to be kept. In the other direction, a mode n could be driven by large low modes. But by the momentum every term which changes |u\_n|² contains a second mode j with ⟨j⟩ ≥ ⟨n⟩/r, so it carries the factor a\_n, up to constants r^M which are absorbed by A ≤ A\_0(f,M). The simplest forced change, of u\_3 by u\_1²ū\_{−1}, gives exactly the restriction A\_0 ≤ C(f)3^{−M} of Section 11.

**Further tests**, all passed: 6226 vectors k in exact arithmetic for the identities of Lemma 7.1 (γ) and Lemma 7.2; the norm of the matrix (1/d\_hj) in ℓ² (7.4 for |h| ≤ 2000, Schur's bound 8.7); the strip inequality (7.2) on 200 random boxes; |det(1+𝖳)|/Π(1−t\_𝔫) ≥ 1 for 3000 random matrices; the mixture law and (13.2) with 4·10⁶ samples; the sums Στ\_n of Lemma 13.1 for 200 random sequences up to ⟨n⟩ ≤ 2¹⁷ (at most 98A^{1/2}log(eY), while A^{1/3}log(eY) is allowed).

Numerical evidence is not a proof, and no verdict in this report is based on it.

## 9. Form

The author line, the running head and the PDF metadata are exactly "Curated by Paata Ivanisvili". There is no affiliation, address or e-mail. The abstract says that the proofs were generated using Grok Bot using Grok Build, are unrefereed and have not been checked by a human; Section 1.7 and "Provenance" say it again. The paths in the bibliography are those of the public repository. There are no undefined references. Some places in "Provenance" were still open in this version. I compared the abstract, Sections 1.1–1.6 and Section 11 with the theorems sentence by sentence: nothing is claimed which is not proved, except for F1. The relation to the question of Bourgain and Kuksin is formulated carefully ("in this sense", small data).

## 10. Comparison with the public notes and audits (after my own opinion was fixed)

* The eleven public audits (six on the tori, two on the invariant measure for the variances A⟨n⟩^{−M}, three on smooth data) report no gap in the mathematics; my verdicts agree. The false sentence on the support and the missing sentence in part (c), which the two audits of the invariant measure mention, are corrected in the paper.
* The new proofs agree with second derivations in these audits: Lemmas 7.1 and 7.2 with audit 3, Lemma 8.1 with audit 4, Lemma 10.1 with audit 5, Lemma 15.1 for a power decay with audit A, the measures ν\_N with audit B. "Provenance" says this correctly, except for F5.
* All corrections which these audits ask for in my sections are carried out.
* A mechanical comparison of all numbers in Sections 5–10 and 13 with the note found no copying error.
* The note on smooth data, `NOTE-SMOOTH-DATA.md`, and its three audits were published in the repository on 31 December at 02:17 UTC, after this version of the paper. I read them when the rest of this report was finished. All three verdicts are VALID. I compared Section 14 with the note, also number by number, and found no copying error. The differences are the shorter proof of Lemma 14.3 and what the new proofs of Lemmas 7.1 and 8.1 make necessary; these changes are right. The correction of 31 December in the two notes on the invariant measure (the density of the constructed measure is not positive almost everywhere on 𝒳) concerns a sentence which the paper does not contain; Comment 5 (l. 217) has the right version.
* So two open places in "Provenance" can be filled now. Line 2305: the note is the file `NOTE-SMOOTH-DATA.md` in the folder of [N7]. Line 2311: its audits are `AUDIT-SMOOTH-DATA-A.md`, `-B.md`, `-C.md` in the same folder, and the third report is final. What the paragraph says about the contents of these audits is right.
* My second derivations of Lemmas 7.1 and 8.1 do not use the new proofs of the paper, but they are close in spirit to the first proofs in the note. They are independent checks of the paper, not new ideas.

## 11. Is the paper readable?

Yes, for an expert who is willing to work with many exponents. Section 1.5, the order of the choices in Appendix A, and the remarks "this is used only for …" help. Nothing in my part is superfluous. Six optional remarks, none of them necessary:

1. After Lemma 7.1 one could say that D(k) and the momentum are not used, and that the bound is never summed over k. The reason is given only in the proof of Proposition 8.2.
2. The number 32 in (γ) has no significance, and Lemma 7.2 is proved with 4/|b|.
3. In Section 8.1 one sentence on the critical configuration would help (six letters which just become close at the generation n', x' ≈ 0.825x⁻).
4. In Section 6.1 ("Convention"): the domains for different v ∈ B\_n are in general disjoint. "One function" means that R\_n and F\_n are given on the union of these domains by formulas which do not contain v.
5. At (13.6) one could say that the margin 9.7·10⁻⁸m\_n has to beat only the constant 3·10⁻⁵.
6. Comment 8 (l. 223: |ζ\_n|² ≥ α\_0 instead of ½, "with the obvious changes") is stated without proof. I agree with it: ½ enters only through the constants in (5.6), (5.7) and in v\_j ≥ ca\_j.

## 12. Limits of this audit

I am an AI agent, and my derivations are not formalized. Outside my part I checked the proofs once more, but not with the same number of passes. I did not compare the bibliography and the quotations with the sources. An audit is not an independent proof of the theorems; according to the paper such a proof does not exist yet.

**Programs** (in `checks/paper-3/`; the file `README.md` there says which program belongs to which part of this report): `exponents.py`, `lemma81_lp.py`, `test_section7.py`, `test_section10_13.py`, `m0_check.py`, `nls.c`, `resonant_model.c`, `res_distance.py`, the scripts for the runs, the outputs, and `experiments-summary.txt`.
