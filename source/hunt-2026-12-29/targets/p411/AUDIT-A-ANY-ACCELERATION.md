*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is version 2 of `NOTE-ANY-ACCELERATION.md`. Findings 1 and 2 and the optional points (a) to (d) are carried out in the published version; (e) is settled, because `NOTE-TWO-FREQUENCIES.md` is published; (f) needs no change, it refers to the second proof of Step 1 of Proposition 4.1 in Section 5 of this report. Items 1 to 47 and N1 to N3 are the entries of the author's list of the changes from version 1 to version 2; this list and version 1 are not published. Line numbers refer to the audited file (two less than in the published text). The programs are in `checks/any-acceleration-audit-a` (in `testC_glue.log` the number `e33` has to be compared with 1, the constant in (3.3′)). sha256 of the original report: 41c941a511d322ade5e6b6706ff2a8d996eebdf8a3e7aae5de61d123b774b0cc.*

# Audit A of `NOTE-ANY-ACCELERATION.md`: Sections 1 to 4, 11 and 12

30 December 2026.

**Object.** All verdicts refer to **version 2** of `NOTE-ANY-ACCELERATION.md`, 142784 bytes, sha256 4a0798bf7d84ff531b6b18cf86fdc63584e6f2b5c86ea54a3183be76e54be8c8. I audited version 1 first (127915 bytes, sha256 f4592a5b57fdaae7f7a0e8bfaf598c5046b3af07673861247486fd23d5dafd9f). A script confirms that version 2 is version 1 plus the 47 listed changes and the three changes of notation N1–N3, character by character. So the list of changes is complete. Line numbers below are lines of the version 2 file.

## 1. Result

I found no gap, and no error in any lemma, proposition or theorem of my part. The part as a whole is **VALID WITH MINOR FIXES**. The fixes are wording only (Section 2 below); no mathematical statement and no proof has to change. For version 1 the verdict would have been the same.

*What the verdict rests on.* Section 11 and Theorem H use Sections 5–10, which were checked by the other auditors (`AUDIT-B-ANY-ACCELERATION.md`, `AUDIT-C-ANY-ACCELERATION.md`). I took (6.4), (9.1) and Propositions 8.4 and 9.2 as given. For Theorem R of [GP2] I checked that it is quoted exactly and that its hypotheses hold where it is used. I did not check its proof.

| Item (version 2) | Verdict | Remark |
|---|---|---|
| Theorem H (line 41) | VALID | given Sections 5–10 and Theorem R |
| Remarks on (b), "What 𝔼(ω) is" (51, 53) | VALID | |
| Corollary 1 (55) | VALID WITH MINOR FIXES | last sentence, Finding 1 |
| (Q6) | VALID | checked at the source |
| (Q7): (S), (P), (2.1), (2.2), (F1), (F2) | VALID | new in version 2; sources and proofs checked |
| Theorem R, quotation and use | VALID | |
| 3.1: L > 0 on C, (3.1)–(3.5′) | VALID | |
| Lemma 3.1 | VALID | |
| Lemma 3.2 | VALID | also for several phases |
| Lemma 3.3 | VALID | |
| Lemma 3.4 | VALID | range in (i) repaired in version 2 |
| Lemma 3.5 | VALID | |
| Lemma 3.6, (3.6), (3.7) | VALID | |
| Lemma 3.7 | VALID | new proof of (i) checked |
| Lemma 3.8 | VALID | |
| Lemma 3.9 | VALID | |
| Definition of A-relations, Proposition 4.1, (4.2) | VALID | second derivation in Section 5 |
| Lemma 11.1 | VALID | given (6.4) |
| Proposition 11.2 | VALID | given (9.1), 8.4, 9.2 |
| Proposition 11.3 | VALID | |
| Proposition 11.4 | VALID | given (6.4) |
| Proposition 11.5 | VALID | |
| Section 12 | VALID WITH MINOR FIXES | Finding 2 |
| Lemma 7.1 (not in my part) | VALID | checked because the null set 𝖭 rests on it |
| **Sections 1–4, 11, 12 as a whole** | **VALID WITH MINOR FIXES** | |

*The changed items that contain mathematics or claims.* All of them are right. Details are in Section 4.

| Items | Content | Result |
|---|---|---|
| 10 | (Q7): sources and new proofs of (F1), (F2) | right, 4 (b) |
| 13 | second case in the proof of L > 0 on C | right, 4 (c) |
| 16, 17 | Lemma 3.4 (i) for e ∈ 𝖤; remark on (3.6) | right, 4 (c) |
| 18 | new proof of Lemma 3.7 (i) | right, 4 (c) |
| 5, 19, 33 | constants fixed as functions of v₁, v₂, ω | right, 4 (a) |
| 34, 35 | 𝔼_A is closed, 𝔼(ω) = ∩𝔼_A | right, 4 (e) |
| 36, 37 | uniform bound for A in 11.2; Propositions 11.4, 11.5 | right, 4 (e) |
| 38, 39 | choice of ε₀ and of the null set | right, 4 (e) |
| 6, 7, 8 | Remarks on (b); the example E = 0 | right, 4 (a) |
| 40, 41, 42 | what is proved and what is not | right, 4 (f) |
| 43–47 | earlier work and credits | right, 4 (f); the old "counterparts" sentence next to item 46 is Finding 2 |

## 2. Findings that remain in version 2

**Finding 1. Corollary 1, line 55, last sentence. Minor, wording.** The text says: "This contains the problem v₁ = v₂ = λv₀ with a non-constant v₀ and a fixed λ ≥ λ₀(v₀), and U = u(n₁−n₂)." This is stronger than what is proved. Theorem H says nothing about energies near 𝔼(ω), and u must have finite range or decay. Proposed text:

> At all energies with distance ≥ δ from 𝔼(ω) this covers the problem v₁ = v₂ = λv₀ with a non-constant v₀ and a fixed λ ≥ λ₀(v₀), and U = u(n₁−n₂), where u has finite range or |u(d)| ≤ Ce^{−|d|^c}, c > 0.

**Finding 2. Section 12, line 829. Minor, attribution inside the project.** The text says: "Lemmas 3.1, 3.2, 3.5 and 3.6 have counterparts in [GP2], Sections 12–14, and [TF], Section 11". This is not exact. I found no counterpart of Lemma 3.1 in these sections; in [GP2] its place is taken by the quoted Hölder continuity of L ((Q8) and Lemma 11.4 there). And Lemma 3.7 (iii) has a counterpart that is not named. Proposed text:

> Lemma 3.2 has counterparts in [GP2], Lemmas 12.1 and 13.1, and [TF], Lemma 11.1; Lemma 3.5 in [GP2], Lemma 13.2, and [TF], Lemma 11.2; Lemma 3.6 in the proof of [GP2], Lemma 14.3; Lemma 3.7 (iii) in [GP2], Lemma 14.1.

**Optional, cosmetic.**
- (a) Summary, line 5: add that the exceptional null set of frequencies depends on θ and U. Theorem H itself says it.
- (b) Line 99, proof of (F1): add "(B is now the constant for 𝖪′)".
- (c) Line 801, "apart from the size of ε₀": add "and of the exponents of decay", because these also depend on the constants in (LD).
- (d) Section 12: one more neighbour is M. Gaume, *Wegner-type bounds for a two-particle lattice model with a generic "rough" quasi-periodic potential*, arXiv:0904.4829v2 (28 May 2009). The external potential depends on auxiliary parameters, and the interaction has short range. The paper contains Wegner-type bounds and no localization theorem.
- (e) Corollary 1 needs [TF] = `NOTE-TWO-FREQUENCIES.md`. It has to be published together with this text, or the short proof in 13.3 there has to be copied.
- (f) Step 1 of Proposition 4.1 can be proved without a contour integral (Section 5 below).

## 3. Findings in version 1 and their status

| Finding in version 1 (all minor) | Status in version 2 |
|---|---|
| Title and Section 12 said "localization outside 𝔼(ω)"; for a fixed U ≠ 0 one has it only outside a neighbourhood | repaired (items 1, 40, 42) |
| Section 12 described only the theorem of [BK] for potentials without symmetry | repaired (item 44) |
| Lemma 3.4 (i) was stated for a smaller set of e than it is used for | repaired (item 16) |
| 𝔼(ω) and 𝖭 depended on constants that were not fixed as functions of v₁, v₂, ω | repaired (items 5, 19, 27, 33; Proposition 11.4) |
| The independence of the null set of δ used the inner structure of the proof in [GP2] | repaired by a simpler argument (items 38, 39) |
| No convention for 𝔼(ω) = ∅ | repaired (item 6) |
| 𝔼_A is closed and 𝔼(ω) is the intersection of the 𝔼_A: true, but not said | added (items 34, 35) |
| The relation between 𝔼(ω) and the finite set of [GP2] was not clear | repaired (item 41, through Proposition 11.4) |
| Variation at a zero in Lemma 3.7 (i); intervals of length ϱ or 2ϱ | repaired (items 18, 3) |
| Last sentence of Corollary 1; "counterparts" sentence | remain: Findings 1 and 2 |

## 4. What I checked

I went through Sections 2, 3, 4 and 11 line by line several times, the last time in the final text of version 2.

### (a) Theorem H and Corollary 1

- *Order of the quantifiers.* First v₁, v₂, h₀, C_int. Then 𝖭 and 𝔼(ω): the constants behind them (h_*, y_b, γ, J, R₀, C₇) are fixed as functions of v₁, v₂, ω, and h₀, C_int do not enter. Then ε₀(ω,δ), which depends also on h₀, C_int, δ, but not on θ, U, W. Then θ, U, W, and at the end "for a.e. ω".
- *Null sets.* There are three: the complement of DC_♯; 𝖭 = 𝖦₀∖𝖦, a null set by Lemma 7.1; and the null set of Theorem R, which depends on θ, U, W. The last one is taken for δ = 1/m, m = 1, 2, …, and the union is a null set that does not depend on δ. All are accounted for in the text.
- *Closedness and dimension.* 𝔼(ω) is an intersection of closed sets. With s = log(1/ϱ), (a) says log N ≤ exp((log s)^{δ′}) = s^{o(1)}. So log N/log(1/ϱ) → 0, and the upper box dimension is 0.
- *Measurability.* Measurability of 𝖦₀, 𝖦 or ε₀ is not needed, because Theorem R allows any set Ω₀ ⊂ DC_*. Remark 3 works with outer measure and is right.
- *Example λ > 1, E = 0.* Conjugation with (−1)^n turns −h(t) into h(t+½). The function ψ on the diagonal needs θ₂ = θ₁+½. [BK], Remark 2.4 (5), prints θ₁ = θ₂ = ¼; the correction in the text is right.
- *Corollary 1.* [TF], 13.3, gives L(e) ≥ log(λc_v²/(16C_v)) for all real e and all irrational ω. So 𝖦₀ = DC_♯. Only the last sentence needs a change (Finding 1).

### (b) Section 2

- *(Q6).* A. Avila, arXiv:0905.3902v1, Section 1.3: continuity and convexity are stated there as quoted.
- *(Q7), sources.* I read [GS1] (ESI preprint 845, 23 February 2000, scanned pages) and [GS2] (arXiv:math-ph/0501005v2).
  - (S) is Theorem 3.8 with (3.10) of [GS1]. Its constants depend only on the strip and on ω, by (3.1), (3.2) and Lemma 4.1 there.
  - (P) is Proposition 2.2 of [GS1]. Its proof works for complex matrices.
  - Theorems 5.1 and 7.1 of [GS1], and (3.31), (4.1), (4.3), (4.4), Propositions 3.3 and 4.3 of [GS2], say what the text says. The remark on the translation by ω is right.
- *(Q7), proofs (item 10).* Rederived with uniform constants on 𝖪, for complex e and y ≠ 0:
  - An average over ⌊δn/(4B)⌋ shifts changes u_n by at most δ/4. Then (S) gives the estimate for one n.
  - L_n ≤ L+γ/50 holds uniformly by Dini for n = 2^k and then by subadditivity.
  - (2.1): there are at most 4N exceptional sets. The norms are ≥ e^{0.99γℓ}. The differences in (P) are ≤ 0.12γℓ and have to be below ½log m = γℓ/4. The average over r leaves O(ℓ) boundary terms.
  - (2.2) follows by integration.
  - (F2): the mean value is ≥ NL−H/4, and (S) is used for both sums. The cases cN < H ≤ NL and H > NL are treated correctly.
  - (F1): one ℓ serves all N′ ∈ [N,N²]. The disc of radius 1/N, Fubini and the slope bound 2B/d₀ are right.
- *Passage from L_n to L.* It is contained in (2.2) and the summation over N, N², N⁴, …
- *"The determinants do not vanish identically" (version 1).* The argument was correct. It is no longer needed, because (F3) is not used in version 2.
- *Theorem R.* The quotation agrees word for word with [GP2]; one sentence on the choice of c(ω) is left out. The definitions behind it (operators, interactions, DC_*, localization, (DL), E_max, (LD)) agree in both texts. The published `NOTE-GENERAL-POTENTIALS-2.md` has the same (LD), Theorem R and Proposition 17.1 as its audited version, which I used.

### (c) Section 3

- *3.1, L > 0 on C (item 13).* Both cases are right. In the second case only the equation at the sites −n, …, −1 is used, and it holds there.
- *Lemma 3.1.* H ≤ 1.25K_n, and n(L−L′) ≤ 2.4K_n+1 ≤ 3K_n. (3.4), (3.5), (3.5′) follow.
- *Lemma 3.2.* All steps (a)–(e) rederived.
  - In (d) 𝗁 ≤ (9/7)(T/(360q)+4K), so μ(D) ≥ q_s−1/(20q).
  - In (e) the centres have distance ≥ 2.75ρ, so the discs are disjoint.
  - The Riesz mass is ≥ N(2J+0.78) and ≤ 2JN+K/y_b, a contradiction.
  - J enters only through the slope bound in (3.1). Quantization of the acceleration is not used.
- *Lemma 3.3.* The greedy choice is right.
- *Lemma 3.4.* (i) ‖M‖ ≤ 2η^{−2}|P|, and Im S ≥ η for the Schur complement; the range e ∈ 𝖤 (item 16) fits the use at e+iη_M. (ii), (iii) Jensen in D(iη,2.5η) ⊂ D(iη,3η), Harnack with the factor 5. (iv) Cauchy's estimate.
- *Lemma 3.5.* Cramer's rule. The cases n = a, n = b and an empty Λ (|W| = 2) are covered, because s+2K ≥ 0.
- *Lemma 3.6.* The exponent is −(1/22−1/100)·200A ≈ −7.09A, and −1.8A is needed. The factors e^{m^{1/2}} from all steps together give only e^{O(N^{3/4})}. (3.6) and (3.7) are right; (3.6) is not used elsewhere (item 17).
- *Lemma 3.7.*
  - (i), new proof (item 18): the largest entry of M_Λ(0,e) is ≥ ½, Jensen in a rectangle gives ≤ Cn zeros, the variation is at most twice their number. There is a denominator q between n^{0.45}/C and n^{1/2}, and Denjoy–Koksma gives the error n^{0.55}. Right.
  - (ii) follows from 3.4 (iii).
  - (iii) is right; the proof even gives 4/3 in place of 2.
- *Lemma 3.8.* (ii) 2|Z|L ≥ 12s+6 ≥ 3s+4K+log 8, and the loss is ≤ 2s+K+log 8 ≤ 7s. (iii) All values of s are ≤ 98·49^{2J}A, and C₁₁ ≥ 100·49^{2J+2}/γ makes every overlap long enough. (i), (iv) are right, also for empty l or r.
- *Lemma 3.9.* The contradiction is 4s+2γ ≤ 3s.
- *Uniformity.* All constants depend only on v, h_*, ω, R₀. No constant is used before it is chosen, and I found no hidden assumption of genericity or smallness.

### (d) Section 4

- *Claim in Step 1.* |n_i| ≤ c₇M/β = M/2, and the error e^{−4A+βC₇A} = e^{−2A} is exactly what Lemma 3.6 needs.
- *Contour.* The excluded set of λ has measure < 1/6. The closed discs do not meet E−𝒮_B. The residues are −ψ_e(0)ψ_e at z = e and +ψ′_b(0)ψ′_b at z = E−b; the signs in the text are right. 𝒮_A is not empty. The cut-offs χ_z are Borel functions of z, because they are defined by closed conditions.
- *The function g.* ‖g‖ ≤ CMe^{10A} ≤ ¼e^{M^{0.95}} since A = M^{0.85}. The support is in Q_M(0), and Re g₀ has the same properties because H₀ and E are real.
- *Step 2.* 𝖡𝖺𝖽 is a finite union of closed sets. Only t ∈ [0,1] is used, so nothing happens beyond the ends. The parameter s = te₁ runs through an interval of length |e₁| ∈ [¼,4], which costs a factor ≥ 1/16. For |e₁| < |e₂| the particles are exchanged, and the relation is one for (v₂,v₁).
- *Exponents.* A^{1/4} = M^{0.2125} beats M^{1/5}. So (LD) follows with γ = c₆, σ₀ = 1/5, 0.95 and ¼ ≤ max|e_i| ≤ 4, exactly as Theorem R needs it.

### (e) Section 11

- *Lemma 11.1.* The descent argument is right: from a₀ ≥ A² one gets (log a₀)^5 ≥ A² again, with a factor ≤ ½ each time. 𝔼_A is closed (item 35): limits of points of 𝖳_A stay in 𝖳_A of the limit data, and measure is continuous from above. With the inclusion this gives 𝔼(ω) = ∩_{A≥C}𝔼_A.
- *Proposition 11.2.* Five parameters at the scale e^{−𝖪}, the numbers q_i and the order of the particles give ≤ Cκ⁴e^{5𝖪} ≤ e^{6𝖪} cells. By (9.1) log(6𝖪) ≤ C(log A)^{δ′/25}, and log A = 2.5·loglog(1/ϱ). This gives the rate.
- *Proposition 11.3.* A decreasing sequence of compact sets with empty intersection; right.
- *Proposition 11.4 (item 37).* The case A′ = A^{0.7} of (6.4) gives relations on a set of measure ≥ ℓ(A)(log A)^{−2A₀−14}. This is larger than (2C₇A′+1)²e^{−M^{σ₀}} for every σ₀ ∈ (0,1). Then |ψ(n)| ≤ ½e^{−A′+M^{0.95}}+e^{−γ_*M} contradicts ‖ψ‖ = 1. For the other order of the particles the direction is (μ,1). The consequences drawn in line 801 are right.
- *Proposition 11.5 (item 37).* H_tΨ = E₀Ψ holds for all t: a site next to the diagonal has two neighbours on it, with opposite signs. The pairing with g gives 0 = 1+O((2M+3)^{1/2}e^{−γ_*M}). Right.
- *Proof of Theorem H (items 38, 39).* ‖H‖ ≤ E_max−½. K′ is a compact subset of the interior of 𝓔(ω). For |E| > E_max−½ there are neither spectrum nor polynomially bounded solutions. The step from δ = 1/m to all δ with m = ⌈1/δ⌉ is right.

### (f) Section 12 and other claims on earlier work (items 8, 40–47)

I read every passage named here at the source. What the text says about them is right.

- J. Bourgain, I. Kachkovskiy, arXiv:1811.09692v2 (24 December 2018): Theorems 2.2, 2.3, Remark 2.4 (5). Large λ, frequencies outside a set of small measure, |U| ≤ C|λ|; all energies without symmetry, |E−U_j| ≥ λexp(−(log λ)^μ) with symmetry.
- J. Bourgain, M. Goldstein, W. Schlag, Acta Math. 188 (2002), 41–86: Theorem 6.2.
- R. Han, W. Schlag, arXiv:2212.05988v2 (4 January 2023): Theorem 1.2, about 2κ₀n zeros.
- L. Ge, S. Jitomirskaya, arXiv:2612.25132v1 (15 December 2026): Theorem 1.2; Section 6.2 with Lemma 6.2.
- V. Chulaevsky, arXiv:1402.6869v1 (27 February 2014): introduction, Section 4.3 and the main theorem.
- W. Liu, arXiv:2007.00578v1 (1 July 2020): Theorem 2.4.
- V. Mastropietro, arXiv:2102.07822v1 (15 February 2021): abstract.
- [GP2], Proposition 17.1: together with Proposition 11.4 it gives that 𝔼(ω) is contained in the finite set of [GP2] for a.e. ω in question (item 41).

The paragraph "What is not proved" is honest and complete. The statement "I did not find a treatment …" agrees with my own search (Section 7).

## 5. Second derivation of the most critical step (Proposition 4.1, Step 1)

This is the step from "no relation" to the approximate inverse g. The following proof uses no contour integral. Notation is that of Step 1 in the text. The Claim |e+b−E| > e^{−4A} for e ∈ 𝒮_A, b ∈ 𝒮_B is kept. Put c = c₇/6 and c* = γ/(22(J+1)); so c* > 54c.

1. *A better energy.* There is a real E′ with |E′−E| ≤ e^{−2cM} and |e+b−E′| ≥ e^{−3cM} for **all** eigenvalues e of 𝖠 and b of 𝖡, because the excluded set has measure ≤ (2M+1)²·2e^{−3cM} < 2e^{−2cM}. For e ∈ 𝒮_A, b ∈ 𝒮_B we also have |e+b−E′| ≥ ½e^{−4A}.
2. *Norm.* Let g₁ = (𝖠⊗1+1⊗𝖡−E′)^{−1}(δ₀⊗δ₀) = Σ_{e,b}ψ_e(0)ψ′_b(0)(e+b−E′)^{−1}ψ_e⊗ψ′_b. It is real. For e ∈ 𝒮_A, b ∈ 𝒮_B the coefficient is ≤ 2e^{4A}|ψ_e(0)ψ′_b(0)|. Otherwise it is ≤ e^{−c₇M+3cM} = e^{−c₇M/2}. So ‖g₁‖ ≤ 2e^{4A}+(2M+1)e^{−c₇M/2} ≤ ¼e^{M^{0.95}}.
3. *Decay in n₁.* We have g₁ = Σ_bu_b⊗ψ′\_b(0)ψ′\_b with u_b = (𝖠−(E′−b))^{−1}δ₀, and this resolvent has norm ≤ e^{3cM}. Lemmas 3.2 and 3.5 (i), used as in the proof of Lemma 3.6, give |u_b| ≤ e^{−c\*M+3cM} at n₊, n₊+1, −n₋, −n₋−1 with some n_± ∈ [M/4,3M/4]. Let χ = 1_{[−n₋,n₊]}. Then (𝖠−(E′−b))χu_b = δ₀+f with ‖f‖ ≤ 4e^{−c\*M+3cM}. So ‖(1−χ)u_b‖ ≤ 4e^{−c\*M+6cM} ≤ e^{−c\*M/2}. As the ψ′_b are orthonormal and Σ_b|ψ′_b(0)|² = 1, we get ‖g₁(n₁,·)‖ ≤ e^{−c\*M/2} for |n₁| > 3M/4.
4. *Decay in n₂.* Exchange the particles: ‖g₁(·,n₂)‖ ≤ e^{−c*M/2} for |n₂| > 3M/4.
5. *Conclusion.* Extend g₁ by 0. Then (H₀−E)g₁−δ₀⊗δ₀ is (E′−E)g₁ inside Q_M(0), and outside it consists of boundary values of g₁. So its norm is ≤ e^{−2cM}·3e^{4A}+2e^{−c*M/2} ≤ e^{−cM}. ∎

This confirms Proposition 4.1 and (4.2) with the same exponents and c₆ = c₇/6.

## 6. Numerical tests

These are tests, not proofs. No test contradicts a statement. Scripts and logs are in `checks/any-acceleration-audit-a`.

- *Lemmas 3.2, 3.3.* Numbers of disjoint bad intervals for 2λcos2πx, 6cos4πx and 4cos2πx+5cos4πx, for one and for several phases. The bound 2J is attained (2 of 2, 4 of 4) and never exceeded.
- *Proposition 4.1.* The contour construction for λ = 3 has residual 0.032, 0.017, 0.0030, 0.0009 for M = 20, 30, 40, 60. Very near a relation only ‖g‖ grows (to 4.6·10⁵), as in the proof.
- *Second derivation.* With 60 digits the boundary values fall from 3·10^{−5} to 2·10^{−14} for M = 10, …, 28.
- *(3.3′), Lemmas 3.8, 3.9.* More than 6·10⁵ random cases for 3.8 and 23538 for 3.9 without a violation.
- *Lemmas 3.4 (ii), (iv), 3.7 (i), (iii).* Three potentials. The deviation in 3.7 (i) is at most 3 for |Λ| ≤ 400; the ratio of the two sides in 3.7 (iii) is at most 0.43.
- *(2.1), (2.2), Proposition 11.5 (new in version 2).* Real and complex energies, y = 0 and y ≠ 0. The error in (2.1) is at most 12 for N = 2000 and ℓ = 10, …, 80. The error in (2.2) times N/ℓ is at most 0.065 for N = 640. |(H_t−E₀)Ψ| ≤ 8·10^{−14}.

## 7. Literature search (up to 30 December 2026)

I made about 40 queries to the arXiv interface (the last ones at about 19:20 UTC on 30 December), looked through the list of papers of I. Kachkovskiy, and searched the web. I found no result on two or more interacting quasiperiodic particles with weak interaction at fixed coupling, apart from the earlier texts of this project. The nearest items are:

- [BK], arXiv:1811.09692v2. Its introduction calls the question "largely open" in the quasiperiodic case.
- J. Bourgain, S. Jitomirskaya, I. Kachkovskiy, on interacting quasiperiodic particles at large energies. It is announced as "in preparation" in [BK], and the CV of S. Jitomirskaya still lists it among the preprints in preparation. I found no public text.
- One particle: Ge–Jitomirskaya, arXiv:2612.25132v1 (cited in the text); D. Fan, X. Li, Q. Zhou, arXiv:2612.44182v1 (28 December 2026; abstract read).
- Lattice Z^d with one phase, perturbative: H. Cao, Y. Shi, Z. Zhang, arXiv:2603.07180v2 (13 April 2026; abstract and beginning of the introduction read).
- Many particles, ground state: V. Mastropietro, arXiv:1509.03246v1 and arXiv:1604.08264v1 (abstracts read).
- Weakly interacting spin chain in a quasi-periodic field: Y. Sun, arXiv:2611.34827v1 (25 November 2026; abstract read).
- M. Gaume, arXiv:0904.4829v2, see Section 2 (d).

None of these contains Theorem H or contradicts it. Section 12 describes the situation correctly.

## 8. What I did not check

- The proof of Theorem R in [GP2], Sections 4–9 there.
- Sections 5–10 of the object, except Lemma 7.1. I read most of them to see what they use from my part and what they give to Section 11. I give no verdict on them.
- [TF], except Corollary 3 and 13.3, which I checked, and Section 11 and 12.1–12.5, which I read for comparison.
- The proofs in the quoted papers. Of (P) and (S) I read as much as is needed to see that the matrices may be complex and on what the constants depend.

I did not look for reports of other AI agents on this text. I saw their findings only as they are named in the list of changes.
