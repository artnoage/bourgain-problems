*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in finding the proofs or in writing the paper `papers/p206-winding-number-fourier-coefficients-up-to-sign.tex`. It is about the version of the paper with 28 pages (sha256 of the .tex `f973e098c898e6a8...`). The corrections that it suggests are carried out in the published version. The programs are in `checks/paper-audit-2`. No human has checked the paper or this report. sha256 of the original report: `6d5efb2721bc16c7528444ff9808c49822b702302dcaaf7d47f52af53ab8f754`.*

# Second audit of the paper "Circle maps with the same Fourier coefficients up to sign and different winding numbers"

Audited version: 28 pages, dated 30 December 2026.
sha256 of the .tex: `f973e098c898e6a854ddd1ce8d307729e667995f2670230a0e6701e5d9609a8b`; of the PDF: `11e503f8f6cab7143c5c54fa3171a496363fe9ac8454ac8703ae0d05e1009441`.
Audit by an AI agent, 30 December 2026. No human has checked it. I did not look for other audits, and I did not rely on the author's own checks.
Line numbers are those of the .tex. Numbers of statements and equations are those of the PDF.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES. Every numbered statement: VALID.**

- Theorems A and B are proved as stated. This includes n = 0, a = b, d = 0 and odd d.
- The proofs need no change. All fixes concern wording: a historical claim without "as far as we know" (two places), one incomplete reason and one unclear sentence in Section 9.2, and a sentence of the Provenance that has to be updated.
- I went through the whole text line by line four times and re-derived every step. I found no gap, no constant that is used before it is chosen, and no theorem or sentence of the abstract that is stronger than what is proved. So no repair was needed.
- I tested the identities and the single lemmas numerically and found no counterexample.

## 2. Findings

| No. | Place | What is wrong | How serious | Corrected text |
|---|---|---|---|---|
| 1 | l. 108 (0.1) and l. 137 (0.4) | "The first theorem in the direction of this question is due to L. Eriksson" is stated as a fact. I found nothing earlier, but this cannot be proved. | minor | "As far as we know, the first theorem in the direction of this question is due to L. Eriksson"; the same in l. 137 |
| 2 | l. 1119 (9.2, proof of β+γ ≤ 1) | "q and h have a common zero between y and y+t if q(y)h(y+t) ≠ 0". The obvious reason (the pair stays on the cross) covers only the case y+t ∉ C. If y+t ∈ C, the common zero is c_0. The conclusion is right. | minor, incomplete reason | "because q and h have a common zero in [y,y+t] if y ∉ C and q(y)h(y+t) ≠ 0; if y+t ∈ C, then this zero can be c_0" |
| 3 | l. 1119 (9.2) | "near c_3 also of 1−2h; the bound for the exponent is the same". Near c_3 the exponent that one gets can be lower. Only the upper bound 1/3 is the same. | minor, unclear | "... near c_3 also of 1−2h. So the exponent that one gets there is at most min(β/2,γ), and this is again at most 1/3." |
| 4 | l. 169 (after Definition 1.1) | Nothing is wrong. But a reader will ask why b may go up to π if the kink ends at b = π/2. The reason comes only in 5.1. | optional | "(By (1) and (3) we have ∫_C qh = 0, and qh = ¼ sin 2b on [c_1,c_2]. So b must be larger than π/2 somewhere on [c_1,c_2]; this is why values up to π are allowed.)" |
| 5 | l. 1014 (Proposition 7.1, part (3)) | Nothing is wrong. But a reader will look for the statement that the frozen sets fill the circle. They do not, and this is not needed. | optional | "(The frozen sets do not fill T, and this is not needed. We have O_i ⊂ O_{i+1} = {t : (t,N^{(i)}t) ∈ F_i}. If t lies in no O_i, then \|Q_i\|, \|H_i\| ≤ α_i at (t,N^{(i)}t) for every i, and so q(t) = h(t) = 0. Hence q = h = 0 outside a set of measure at most 5·10^{-4}.)" |
| 6 | l. 1139 (Provenance) | "Audits of the remaining sections and of the whole proof were not finished when this version was written." This is outdated now. | must be updated by the author, because I do not know the state of the other audits | for this audit: "One further AI agent, who had no part in finding the proofs, audited the whole version of 30 December 2026 and found no error in the proofs. The changes that it suggested concern the wording." |
| 7 | l. 1149 ([Er]) | Information only. The paper uses the title of Eriksson's PDF. The record page has the longer title "Sparse Phase Exceptions and Winding Number Rigidity for Continuous Circle-Valued Functions". | none | no change needed |

## 3. Verdict and constants for every statement

| Statement (line) | Verdict | What the constants depend on |
|---|---|---|
| Theorem A (115), Theorem B (119) | VALID | no constants |
| Definition 1.1 (154), Theorem 1 (171), Addendum (221), Remark (231) | VALID | no constants |
| Lemma 2.1 (243) | VALID | no constants |
| Lemma 2.2 (258) | VALID | c: θ, P, R. Not on the set of allowed frequencies |
| Lemma 2.3 (271) | VALID | c and `N_*`: θ, P, R, L. Not on N_1,…,N_m and not on w |
| Remark after 2.3 (308) | VALID | c: θ, P, R, L, N_0 |
| Lemma 2.4 (312) | VALID | C: s, d. The dependence on c and on the C^s-norm of θ is explicit |
| Lemma 2.5 (329) | VALID | `M_*`: F, δ. r: F, M |
| Lemma 2.6 (352) | VALID | no constants; e ≥ 7 is used |
| Lemma 3.1 (367) | VALID | absolute |
| Lemmas 3.2 (384), 3.3 (405) | VALID | the linear maps and functions depend on P and J only |
| Lemma 3.4 (413) | VALID | C: P only. n_c: P, F^(1), F^(2), F^(3). Not on Y', Φ, φ |
| Lemma 4.1 (443) | VALID | absolute (½ and 3), if a fibre has at most √q/16 points of the support |
| Lemma 4.2 (474) | VALID | q_1, ζ_1, n_1, M_1 and C_1 = 3^{n_1+1} are absolute |
| Lemma 4.3 (488) | VALID | σ: K, δ and the finite family of pairs |
| Lemmas 4.4 (496), 4.5 (531) | VALID | explicit in R, with l = R+2 and R ≥ 8. η and η_1 depend on l |
| Kink (550), Definition 5.2 (565) | consistent | ι |
| Proposition 5.3 (588) with Steps A to E | VALID | `R_*` = max(8, 256C_1) and C_2 = 8C_1+3 are absolute. They do not depend on ι, the kink, e, m or α |
| Lemma 6.1 (935) | VALID | `C_*` = 3+15√3·C(3^7) is absolute. L(p): p |
| Proposition 7.1 (963) | VALID | R_0: `R_*`. C_3: C_2, R_0. p: `C_*`, C_3. Then ι = 1/(400p) |
| Proposition 8.1 (1031), Remark (1086) | VALID | no constants |
| 9.1: conditions (i), (ii) and the direct arguments | VALID | – |
| 9.2: β+γ ≤ 1, min(β,γ/2) ≤ 1/3, and the parity statement in (3) | VALID | – (findings 2 and 3 concern the wording) |

## 4. The most delicate points

### (a) Consistency with what is known

*Where the pair leaves the known classes.* At every stage Q and H are smooth with disjoint spectra, so ∫∫ Q ∂_tH dt da = 0 exactly. The kink contributes exactly π/8 to this integral. The frozen parts outside the kink contribute 0, because Q_f H_f = 0 there. So the active parts satisfy ∫∫ x ∂_t y dt da = −π/8, although |x| ≤ α_i. Hence the L¹-norm of ∂_t y is at least π/(8α_i), and it tends to infinity.

In the limit the pair (q,h) lies on the cross outside the kink. There it contributes nothing to the winding number, although the approximating curves have the area −π/8 there. This is possible, because the area is not continuous under uniform convergence. The classes in which the moduli determine the winding number exclude such a loss. The pair is in none of them.

In the first state I computed this exactly. We have Σ_{j≠0} κ_p(j)² = 1−1/p², so ∫Q_0 dH_0 = (π/8)·(1−(1−1/p²)^{-1}(1−1/p²)) = 0. The area −π/8 sits in p−1 copies of the kink of size about p^{-1/2}.

*Test against each obstruction.*

| Obstruction | What happens here |
|---|---|
| q or h of bounded variation or absolutely continuous | Excluded. ∫q dh would be 0 and also π/8 (Section 1, Remark; Section 9.1). |
| ∫q dh in the sense of Fejér or Abel means | It is 0, since the spectra are disjoint. The kink alone gives π/8. There is no contradiction: without bounded variation (or H^{1/2}) the means are not a sum of local contributions. |
| q and h both in H^{1/2} | Excluded. Replace both functions by their excess over ±ε. Outside C the supports are then separated, and the kink still gives π/8 as ε → 0. |
| f or g in H^{1/2} | Excluded. Then both would be in H^{1/2}, and both winding numbers would be Σ n\|f̂(n)\|². |
| wind = Σ n\|f̂(n)\|² in a summability sense | \|f̂\| = \|ĝ\|, so every method that uses only the moduli gives the same number for f and g, and it is wrong for one of them. In Theorem B \|f̂(−n)\| = \|f̂(n)\|, so all symmetric partial sums, Abel means and Riemann means are 0, although wind f = d. This does not contradict Korevaar, whose positive theorem needs bounded variation. |
| Hölder classes | β+γ ≤ 1 for (q,h), and f, g are in no class with an exponent larger than 1/3. This agrees with Kahane and with [TZ, Theorem 1.2(i)]. |
| lacunary spectrum | Excluded. q = h = 0 on the interval I. If the spectrum of q were lacunary, then multiplication by a bump supported in I would show that q is smooth, but q does not have bounded variation. The same holds for h. |
| periodic signs ([Er, Theorem 1]) | The method needs levels e_i that tend to infinity. For a fixed modulus P each stage may add 6·10^{-4}P frozen points to a fibre, and the bound P/400 would be used up after a few stages. So the method does not prove the false statement with periodic signs. |
| a kink with ∫qh ≠ 0 | The method fails exactly where it must. Step E needs ∫Q_kH_k = 0, and (1) forces the same condition, because ∫qh is the sum of all q̂(k) times the conjugate of ĥ(k). |

I found no sign that the paper proves too much.

### (b) Sections 6 and 7

- *First state.* The shifts of the kink by j/p have disjoint supports, so the active parts have size about p^{-1/2}. In a fibre with modulus pP there are at most 44 consecutive zeros of θ_0, and the progressions have length at least 3P/4−1 and P/4−1. The cover by two arcs in step (3) gives n_c = 5. All conditions (S1) to (S6) hold. (S5) follows from P'/(200p)+1 ≤ P'/400.
- *Uniform convergence.* 2^{l_i} ≤ 2^{R_0+4}(i+1)² and α_i = 2^{1−i}α_1. So the changes are summable, with a constant C_3 that does not depend on p. The limits are continuous.
- *Exactly disjoint spectra.* The coefficients of q_i and h_i at k are those of Q_i and H_i at (k,0). One of them is 0 at every stage, and this passes to the limit. The index k = 0 is included.
- *qh = 0 outside the kink.* At (t,N^{(i)}t) the product Q_iH_i is 0 on the frozen set and at most α_i² elsewhere. So |q_{i+1}h_{i+1}| ≤ α_i²+Cδ_i, which tends to 0.
- *Measure of the frozen sets.* They do not get full measure, and this is not needed (finding 5). The sets O_i increase, and their union has measure at most 5·10^{-4}. Outside it q = h = 0. So f = g = ±i on most of the circle.
- *End points and winding number.* On F_0 the functions Q_i and H_i are equal to the kink for every i. So the values at c_0,…,c_3 and on I are exact in the limit. The winding number is computed directly for the limit functions in Theorem 1, and no limit of winding numbers is needed.

### (c) Theorem A

With d = a−b and j = a−d·wind(f_1) the winding numbers are a and b for every a ≠ b and both signs of d. The exceptional frequencies lie in j+4KdZ, which is contained in j+KZ. For a = b one takes f = g. The case n = 0 needs nothing special, because (1) in Definition 1.1 includes k = 0. Every K ≥ 1 is covered, since the Addendum is used with the even number 4K ≥ 4.

### (d) Section 8

- The three formulas for (U_l,V_l) agree at the origin, have the form (8.1) and satisfy U²+V² = 1. The pieces fit at c_1, c_2, c_3 and at the ends of I. The closing relation (8.2) holds because δ_{l+1} = −δ_l.
- For n ≡ 2 mod 4 the coefficient of u is 0. For odd n the coefficient of v is 0. For n = 4j the two coefficients are 2ĥ(j) and q̂(j).
- The product of the four values is e^{−4ib} on [c_1,c_2] and 1 elsewhere. So the winding number is −1.
- The function x ↦ `f_*`(−dx) has winding number d for every d ≠ 0, also for odd d. For d = 0 one takes f = 1.
- The Remark on odd differences and on the explicit signs is correct.

### (e) Sections 5.8 and 5.9, order of the choices

- *New sign.* |N·d| ≥ N_1/2 for 0 < |d| ≤ N_1/4 makes S^D well defined. A frequency with the wrong sign after the substitution has |(n,k)| ≥ N_1/4−L. So the errors are O(N_1^{−A}) for every A.
- *Correction.* The constant of Lemma 2.3 depends on L but not on N_1. The C^s-norm of θ_D(t,Nt,a_n) is O(N_1^{ms}), which is harmless against O(N_1^{−A}). The corrected functions have exactly disjoint spectra and are unchanged near the frozen set.
- *Flux.* φ is smooth, zero near the frozen set, and has the group average −φ_0. Its integral is −∫Q^D H^D+∫_{F_0}Q_kH_k = 0. This is the only condition that Lemma 3.4 needs. The number n_c, the constant C(P) and |K_n| are known before N_1 is chosen, so (5.15) is a legitimate condition on L_1,…,N_1.
- *New state.* (S1) to (S6) and (a), (b), (c) hold. In (S5) it matters that u is a passive variable, and it is.
- *Order.* I looked for a circle at the following places and found none.
  - In Step A the constant depends on L_{j−1}, not on L_j.
  - In Step B the part of Q^{B*} that is cut at L_P is made from the given x, not from x^A.
  - ε_2 depends only on l, and δ_1 only on l, ε_2 and |K|.
  - The number of gadgets is fixed before L_1.
  - `R_*`, C_2 and `C_*` do not depend on ι, so p and ι can be chosen after them.

### (f) Section 9

Every statement has a proof or a source. I checked the integral −π/8, the Fejér argument, the argument about periodic signs, β+γ ≤ 1, the parity statement with both symmetries and its consequence for −if, and the count 2^{m''+1}+2. I found no answer to the open questions (1) to (4) in the literature. The text says only that they "remain open here", which is right.

### (g) Section 0, sources, literature

I opened the cited sources and compared every quotation and number.

- [BK] arXiv:math/0612192v1: the quotation is exact. The statements about Section 1.1, Korevaar and de Leeuw–Kahane–Katznelson are correct.
- [Br], open copy on the author's page: Open Problem 2 and Corollary 3 are as cited. Remark 3 there also contains Korevaar's theorem, so it could be cited in 9.1 next to [BK]. This is optional.
- [TZ] arXiv:2612.23661v1: Theorems 1.1 and 1.2(i) and Sections 2, 3 and 4.3 are as cited.
- [Er] AIRR record of 14 December 2026: Theorems 1 and 2 and the sentence of the abstract are as cited.
- [Iv]: Theorem A and Corollary 1 are as cited.
- [BV] arXiv:1901.09023v2, (4.3) and (4.4), and [KN] arXiv:1210.6383v2, Section 3, Lemma 2: as cited.
- The journal data of [BK], [Br], [BV] and [KN] agree with Crossref.

I searched the literature again on 30 December 2026: arXiv, Hexagon, Semantic Scholar (papers that cite [BK]), AIRR, Zenodo and GitHub. I found no other solution of the question. The nearest papers are arXiv:2612.23661 and arXiv:2607.25862. The list of what is new is qualified by "as far as we know", and I agree with it. The only claim that is too strong is finding 1.

### (h) Form

The author line is exactly "Curated by Paata Ivanisvili". There is no affiliation, address or e-mail, neither in the text nor in the metadata of the PDF. The abstract and the Provenance say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them. There is no internal path and no name of an agent. The abstract claims nothing that is not proved. My own compilation of the .tex gives the same text as the PDF.

## 5. Second derivations of two critical steps

I take the lower bound that is uniform in N (Lemma 2.3) and the algebraic core of the exact flux removal (Lemma 3.2). If one of them were false, the exactness of the spectra or of the flux would be lost.

### 5.1 Lemma 2.3, directly and without a limit argument

As in the paper it is enough to treat v on Z/N_1 with v̂(s) = 0 whenever s mod P ∈ R and |s| > L (distance modulo N_1). Let ν = ν_P(θ), so |R| ≥ 2ν, and let N_1 > 2L.

1. By compactness there is δ ∈ (0,1] such that every P-fibre has at most ν points with θ ≤ δ.
2. For i ∈ Z/N_1 let W_i = (v(i+jN_1/P))\_j. Let J_i be the set of the j with θ ≤ δ at the j-th point of the fibre of i, so |J_i| ≤ ν. Put a_i² = Σ_{j∉J_i}|W_i(j)|². Then avg_i a_i² ≤ δ^{-1}P·avg(θ|v|²).
3. For r ∈ R let p_r(τ) = Σ v̂(s)e(sτ), summed over s ≡ r mod P with |s| ≤ L, and let p = (p_r). Then p(i/N_1) = P^{-1}Σ_j W_i(j)V_j. So the distance of p(i/N_1) to V(J_i) is at most a_i.
4. On the finite-dimensional space of all such p let G(p) = ∫ min_{|J|≤ν} dist(p(τ),V(J))² dτ. If G(p) = 0, then one set J_1 occurs on a set of positive measure, and so p(τ) ∈ V(J_1) for all τ. Since p(τ+g/P) is the image of p(τ) under a diagonal matrix that permutes the V_j, p(τ) lies in V(J_1−g) for all g. By |R| ≥ 2ν and Lemma 2.1(ii) this gives p = 0. By compactness G(p) ≥ c_1‖p‖² with c_1 = c_1(P,R,L,ν) > 0.
5. The integrand in G has a Lipschitz constant at most C(P,L)‖p‖². So avg_i a_i² ≥ (c_1/2)‖p‖² for all N_1 that are large enough, depending on P, R, L and ν.
6. The vectors V_j, j ∈ J_i, are independent. So |W_i|² ≤ C(P,R)(|p(i/N_1)|²+a_i²). Averaging over i gives avg|v|² ≤ C(P,R)(1+2/c_1)δ^{-1}·avg(θ|v|²).

This proves the lemma. It also shows that c depends on θ only through ν and δ. ∎

### 5.2 Lemma 3.2, with one polynomial instead of values on J

Let B_0(x) = ∏2sin π(x−z_i) and D(x) = ∏2cos π(x−z_i), where i = 1,…,2s. Then B_1 = B_0D and D(x+½) = B_0(x).

1. Let μ on J^c be orthogonal to all admissible sums A_0B_0+A_1B_1. As in the paper, μB_0 = p_0 and μB_1 = p_1 on J^c. Here p_0 has degree at most s, and p_1 has only even frequencies and degree at most 2s.
2. So p_1 = p_0D on J^c. The polynomial p_0D−p_1 has degree at most 2s and at least P−2s ≥ 4s+1 zeros. So p_1 = p_0D everywhere.
3. p_1 has the period ½. Hence p_0(x+½)B_0(x) = p_0(x)D(x) for all x.
4. B_0 and D have no common zero. So p_0 vanishes at the 2s zeros of B_0, and p_0 = const·B_0. So μ is constant.

Conversely, every admissible sum has mean 0, because the spectra of A_i and B_i are disjoint. Hence the admissible sums are exactly the functions with φ = 0 on J and Σφ = 0. The only obstruction to an exact removal of a small flux is its total mean. In Step E this mean is 0, because the spectra of Q^D and H^D are disjoint and ∫Q_kH_k = 0. ∎

## 6. Attempts to break the statements numerically

Numerical evidence is not proof. These tests only look for errors in identities and in single lemmas. No complete stage can be simulated, because it has far too many variables.

| Test | Result |
|---|---|
| Theorem 1 and Addendum, K = 4, 6, 8, 12, 20, for a toy pair (q,h) with (2) to (4) | all identities to rounding error; wind f − wind g = 1; f̂ = ĝ outside KZ |
| Proposition 8.1, same pair | spectra as stated; winding number −1 |
| Lemma 2.3, P = 9 and 27, N_1 up to 2187, with exceptional frequencies in R | the smallest eigenvalue is positive and stable in N_1. In the hardest case it is 2.0·10^{-16}, computed with 80 digits. With too many zeros it is 0, as it must be |
| Lemma 2.6, e = 7 to 10 | correct |
| Lemma 3.2, P = 81, 243, 2187, several sets J, exact ranks modulo a prime | the annihilator has dimension 1. In the control case 6s+1 > P it has dimension 5 |
| Lemma 3.4, complete construction for P = 81 | sum of products equals φ to 10^{-12} (relative); zero on F^(1); spectra correct |
| Lemma 4.1, q = 257, 313, 1009, 2017 | spectra correct; c/(1−ζ) and c'/(1−ζ) between 0.94 and 1.07 |
| Lemma 4.4, exact rational arithmetic, R = 8, 9, 10, 12, 16, 20 | all moments exact; all bounds hold |
| Lemma 6.1(1), p = 13 to 1009 | disjoint spectra; sizes about p^{-1/2}; ∫Q_0 dH_0 = 0 |
| Steps B and C on finite groups, \|K\| = 4, σ = 3, l = 10, with frozen sheets | (5.7), Tables 2 and 3, zero flux and zero product on W_G are correct to rounding error |
| Step D with random spectra, P = 27, N_1 = 243 and 729 | wrong frequencies up to 10^{-1} before the correction and below 10^{-15} after it; no change on the zero set of θ_D |

## 7. Readability

An expert can follow the paper. Section 0.3, Tables 1 to 4 and the list of letters with two meanings in 0.5 help very much. The hardest part is Step C, where (3) and (5) are dense. Three letters still cost time: w is a variable and a correction, the index n means "new" and a frequency, and D is a dimension and a label of Step D. The text warns of the first two. I do not ask for changes.

## 8. Limits of this audit

- It was made by an AI agent. No part of the proof was formally verified.
- I did not open the original papers of Korevaar, of Kahane and of de Leeuw, Kahane and Katznelson. I checked what [BK] and [Br] say about them.
- I compared [BK], [BV] and [KN] in the arXiv versions that the paper cites, not in the journal versions.
- I did not repeat the author's own programs of Section 9.3. The tests in Section 6 are mine.
- I cannot check what the Provenance says about the work of other agents.
