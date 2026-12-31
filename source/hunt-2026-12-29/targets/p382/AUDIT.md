*Written by an independent AI agent (Grok Bot using Grok Build) for the first version of the proof, a working file `RESULT.md` of 29 December 2026 with the sha256 given below. Line and section numbers refer to that file. The corrections and the credits that this report asks for are made in the paper `papers/p382-uniform-exponential-mixing-all-moduli.pdf`, which replaces that file. No human has checked the proof or this report.*

# P382: referee report on the claimed proof

Date: 29 December 2026.
Object: `RESULT.md` (606 lines, sha256 41aebdf8feaf77587dda7c5831285c2867387f94cec79f695b26f63434f788ad, verified), `check_newforms.py` and its output.

**Verdict: VALID WITH MINOR FIXES.** I checked every step and found no error and no gap. Theorem 1 answers the question of the sheet as stated. The required fixes concern credit and fairness to other authors, not the mathematics. Section 7 lists them.

**The three most serious issues.** None of them affects validity.

1. **Section 10, item 2 criticises a text that its authors had already corrected.** The file attacks Lemma 2.21 of the 2015 preprint arXiv:1507.07993v1. That preprint is superseded by arXiv:1601.03705v3 (J. reine angew. Math. 753 (2019)). There the lemma has a different statement, and the theorem that uses it has a new proof. The sheet itself names the journal version (Crelle 2019). The file admits that it was not compared.
2. **The novelty claim is too strong, and important credit is missing.** Magee, Oh and Winter published an operator bound of the same type for all moduli in 2019 (their Theorem 4). Magee published the repair of Section 10, item 1 in 2019 (Compositio Math.), in a paper that proves uniform exponential mixing for all moduli for the Teichmüller flow. For δ > 1/2 the statement can, by my own reading, be assembled from known theorems (Section 6, item 3). The really new case is δ ≤ 1/2.
3. **The bound for |b| > 1 is not a published statement in the form used.** Section 1.5(B) deduces it from Oh–Winter's Theorem 3.3, with the metric D. The deduction is correct. But the whole proof rests on Section 3 of Oh–Winter, and Lemma 3.19 there has a small slip that the file does not mention. The repair is short (step 3 of 3.1 below).

**Abbreviations.**

| Short | Text |
|---|---|
| [OW] | Oh–Winter, [arXiv:1410.4401v3](https://arxiv.org/abs/1410.4401v3), J. Amer. Math. Soc. 29 (2016) |
| [BV] | Bourgain–Varjú, [arXiv:1006.3365](https://arxiv.org/abs/1006.3365), Invent. Math. 188 (2012) |
| [BKM15] | Bourgain–Kontorovich–Magee, [arXiv:1507.07993v1](https://arxiv.org/abs/1507.07993v1), 2015 preprint |
| [MOW] | Magee–Oh–Winter with an appendix by Bourgain–Kontorovich–Magee, [arXiv:1601.03705v3](https://arxiv.org/abs/1601.03705v3), J. reine angew. Math. 753 (2019) 89–135 |
| [Mag] | Magee, *On Selberg's eigenvalue conjecture for moduli spaces of abelian differentials*, [arXiv:1609.05500v4](https://arxiv.org/abs/1609.05500v4), Compositio Math. 155 (2019) 2354–2398 |
| [Sar] | Sarkar, [arXiv:2006.07787v2](https://arxiv.org/abs/2006.07787v2), Adv. Math. 409 (2022) 108610 |
| [Sar26] | Sarkar, [arXiv:2606.18674v1](https://arxiv.org/abs/2606.18674v1), 2026 preprint |
| [BGS] | Bourgain–Gamburd–Sarnak, [arXiv:0912.5021](https://arxiv.org/abs/0912.5021), Acta Math. 207 (2011) |
| [EO] | Edwards–Oh, [arXiv:2001.03377v2](https://arxiv.org/abs/2001.03377v2), Duke Math. J. 170 (2021) |
| [Soa] | Soares, [arXiv:2101.05757v6](https://arxiv.org/abs/2101.05757v6), preprint |

---

## 1. Claim as stated

Setting: Γ < SL_2(Z) is non-elementary and convex cocompact, contains −e and has no other torsion. δ is its critical exponent, G = SL_2(R), a_t = diag(e^{t/2}, e^{−t/2}), Γ(q) = {γ ∈ Γ : γ ≡ e mod q}, G_q = SL_2(Z/q).

**Theorem 1 (Haar form).** "There are η>0, C>0 and q_0>1, depending only on Γ, such that the following holds for **every** integer q≥1 with (q,q_0)=1. Let 𝒬⊂Γ\G be compact. There is C_𝒬, depending only on Γ and 𝒬, such that for all real ψ_1,ψ_2∈C_c^1(Γ(q)\G) whose supports project into 𝒬, and all t≥0,

|e^{(1−δ)t} ∫ ψ_1(ga_t)ψ_2(g) dg − m_q^{BR}(ψ_1) m_q^{BR_\*}(ψ_2) / m_q^{BMS}(Γ(q)\G)| ≤ C_𝒬 ‖ψ_1‖\_{C^1} ‖ψ_2‖\_{C^1} q^C e^{−ηt}."

**Theorem 2 (BMS form).** The same with m_q^{BMS} in place of dg and without the factor e^{(1−δ)t}. The constants depend only on Γ, not on the supports.

**Theorem 3 (congruence transfer operators).** ‖M̂^m_{ab,q}H‖\_{L²(ν;L²(G_q))} ≤ C q^C e^{−εm} ‖H‖\_{D,b} for (q,q_0)=1, |a| ≤ a_0, all real b, all m ≥ 0 and all H : Û → L_0²(G_q).

**Method.** For |b| > 1 the file uses the Dolgopyat operators of [OW], which do not see q. For |b| ≤ 1, [OW] use the ℓ²-flattening lemma, which needs q square-free. The file replaces it by three things: a decoupling argument, the expansion theorem of [BV] for finitely many fixed sets, and a lower bound for the dimension of new representations of G_q. A Laplace transform then gives Theorem 2, and a direct argument passes to Haar measure.

---

## 2. Does it answer the question?

**Yes, exactly as stated, and slightly more.**

| Point | Sheet P382 | Theorem 1 of the file | Comparison |
|---|---|---|---|
| Group | "non-elementary convex cocompact subgroup containing −e and no other torsion" | the same | same |
| Constants | "Do there exist η>0, C>0 and q_0>1 such that for every integer q≥1 with (q,q_0)=1, not only square-free q, …" | "There are η>0, C>0 and q_0>1, depending only on Γ, such that the following holds for every integer q≥1 with (q,q_0)=1" | same order of quantifiers |
| Functions | "all ψ_1,ψ_2∈C^1_c(Γ(q)\G)" | "all real ψ_1,ψ_2∈C^1_c(Γ(q)\G)" | [OW] also define the matrix coefficient for real-valued functions. Complex functions follow by bilinearity |
| Formula | "e^{(1−δ)t}⟨a_tψ_1,ψ_2⟩ = m^{BR}\_q(ψ_1) m^{BR_\*}\_q(ψ_2)/m^{BMS}\_q(Γ(q)\G) + O(‖ψ_1‖\_{C^1}‖ψ_2‖\_{C^1} q^C e^{−ηt}) (t→+∞)" | the same main term and error, for all t≥0 | slightly stronger |
| Implied constant | "uniform over ψ_1,ψ_2 whose supports project into a fixed compact subset of Γ\G" | C_𝒬 depends only on Γ and 𝒬 | same. η, C, q_0 do not depend on 𝒬 |
| Odd functions | included in "all ψ" when q≥3 | included. The proof never passes to PSL_2 or divides by the centre | covered |

- The measures and their normalisation agree with [OW, Sections 2 and 5.2]. m^{BR} (Lebesgue class on g^+, Patterson–Sullivan on g^−) goes with ψ_1, the function that is translated.
- q_0 is not computed. It contains every prime up to max(q_1, 11) and the integers coming from [BV]. The sheet allows this ("all integers q coprime to a fixed q_0").
- All three items that the sheet lists as unwritten are covered: q not square-free for convex cocompact Γ, the Haar form for such q, and functions odd under −e.

---

## 3. Step-by-step check

Every step is **OK**. I found no GAP and no ERROR.

### 3.1 The four places the author wants read first

**1. Proposition 3.1 (decoupling): OK.**
- *Independence of the windows.* Each block has a window W_j of p letters and a fixed part F_j of l−p ≥ 1 letters. So two windows are always separated by a fixed letter. Once F_1,…,F_{r'} are fixed, W_j runs through all of 𝒲_p(y_j,z_j), whatever the other windows are.
- *Weights.* In (3.1), b_j depends only on F_j. The index sets I_0,…,I_{r'} partition [1,r]. For i ∈ I_j, j ≥ 1, the letters below F_j are replaced by a fixed sequence. Hence E_j depends only on W_j, F_j and F_{j+1}, and the error per block is at most κ_l = Lθ^{l−p+1}/(1−θ).
- *Order of the operators* in (3.3): correct.
- *ρ_0 does not depend on l.* E(W)/E(W') is at most K_0 = e^{2pM+L'}. The p letters of the window give 2pM. All later letters together give a geometric series, at most L', however many there are. So ρ_0 = (1 − ε_0²/(2K_0²k^{2p}))^{1/2} depends only on p, k, M, L' and ε_0. The constants are chosen in the order p; ε_0 and K_0; ρ_0; l; r'(q). Nothing is circular.
- *Numbers.* ρ_0^{r'} ≤ q^{−3/2} ≤ |G_q|^{−1/2}. With κ_l ≤ |log ρ_0|/30 the loss is q^{1/10}, and C_3 = 2C_1ρ_0^{−1/15}.
- ν_0 and ν_1 are compared only in ℓ¹ and ℓ² norms of positive measures. That is legitimate.

**2. Proposition 5.1, Lipschitz part and (5.5): OK.**
- If x_0 ≠ x_0', the difference is at most twice the supremum. If x_0 = x_0', the same words are admissible and the group elements coincide.
- By (1.8) and |b| ≤ 1, |w(x)−w(x')| ≤ 2L'Δ. This gives (5.5) with the constant 2L'e^{L'}.
- What remains is a complex measure μ'_β with |μ'_β| ≤ CΔB_βν_0, applied to φ_β, which lies in E_q^q. So Lemma 4.3 applies. This is the point where the text of [Sar] slips (Section 4, item 3).
- C_5q^{−7/30} ≤ q^{−1/5} holds exactly for q ≥ C_5^{30} = q_1.

**3. Section 1.5(B), Oh–Winter's Theorem 3.3 with the metric D: OK. It is a deduction, not a quotation.**
- [OW, Theorem 3.1] holds "for any normal subgroup Γ(q) of Γ of finite index", and b_0 = 1 is fixed after (3.13). It is stated for a norm built from the metric d. The file needs D, and Theorem 3.3(3) is formulated with D.
- Take the constant h_0 = 2‖H‖\_{D,b}. Then |H| ≤ h_0, and Lip_D(H) ≤ (1+|b|)‖H‖\_{D,b} ≤ |b|h_0 for |b| > 1. So Theorem 3.3(3) applies and can be iterated. The factor is (1−ε)^{j/2}, as the file says.
- I read [OW, Section 3] for hidden uses of q. The finite group enters only because the cocycle is locally constant and the representation is unitary. No constant depends on q.
- *A slip in [OW, proof of Lemma 3.19], not mentioned in the file.* "Without loss of generality, we assume that |v| ≤ |w|" is decided at one point u''. But the index i in χ^{(i)} must be the same for all u'' in Ẑ_{j''}. *Repair:* |H∘v_i| and the weights vary on Ẑ_{j''} only by bounded factors. So |v| ≤ |w| at one point gives |v| ≤ K|w| on the whole set, with K independent of N, q and b. The final inequality then holds once μ is small enough in terms of K and of the fixed lower bound c_2ε_1/4 for the angle between v and w. This is harmless: μ is the last constant chosen, and [OW, (3.13)] bounds it only from above.

**4. Section 8, Step 1, the count #𝒢 ≤ Ce^{δt}: OK.**
- Each γ ∈ 𝒢 gives an arc J_γ of the leaf yN, contained in {yn_s : |s| ≤ 5R}. By (8.2) and Lemma 8.1 its δ-measure is at least C^{−1}e^{−δt}.
- A point w lies in at most C_K arcs, because γwa_t, γ'wa_t ∈ zK_2 forces γ'γ^{−1} ∈ Γ ∩ zK_2K_2^{−1}z^{−1}. The set {yn_s : |s| ≤ 5R} has bounded δ-measure. This gives the count.
- *Uniformity over Γ-translates.* For z = κx_i with κ ∈ Γ, the set Γ ∩ zK_2K_2^{−1}z^{−1} is conjugate by κ to the one for x_i, so C_K does not change. The functions Z^±, the leaf measures and κ_z are Γ-invariant or Γ-equivariant. So the constants are the same for all boxes κx_iB.
- Each element of 𝒢 contributes an error of size e^{−δt}e^{−t}. The sum is O(e^{−t}).

### 3.2 The remaining steps, in order

| No. | Step | Result | What I checked |
|---|---|---|---|
| 5 | 1.1–1.2: groups, norms, measures | OK | (1.1), (1.4), (1.5). m̃^{δ,δ}, m̃^{1,δ}, m̃^{δ,1}, m̃^{1,1} are BMS, BR, BR_* and Haar of [OW]. The factor c^{1/2} is consistent |
| 6 | 1.3: coding with SL_2(Z)-valued cocycle | OK | Lifts to SL_2(R) are legitimate, since d(g,−g) is a positive constant. c is constant on R_i ∩ 𝒫^{−1}R_j. (1.6) holds. Topological mixing of Tr is used without a reference. It is in [OW, Section 2.1] (argument of Bowen and Ruelle) |
| 7 | 1.4: (1.7)–(1.10), (F1)–(F3) | OK | (F1) through the eigenfunction h_a/h_0. (F3) is [OW, Lemma 4.13]. It holds for the signed cocycle, because the set of words can only become smaller |
| 8 | 1.5(A) and 1.5(C) | OK | Quoted correctly. See 3.3 |
| 9 | Lemma 2.1: S_p(y,z) generates a Zariski dense group | OK | If not, the group lies in {±h^n}, so g_W takes at most C'p values. (F2) and (F3) give at least c·e^{δp·inf τ} values. Contradiction for large p |
| 10 | Lemma 2.2, Corollary 2.3: displacement at least ε_0 | OK | Median and coarea argument, factor 1/√2 for complex functions, loops and coincidences harmless. No division by the centre |
| 11 | Lemma 4.1: decomposition into new functions | OK | N_dN_{d'} = N_{gcd(d,d')} by the Chinese remainder theorem, for all q |
| 12 | Lemma 4.2: dim V ≥ ∏p^{r−1}(p−1)/2 ≥ q^{2/3} | OK | The normal closure of u(p^{r−1}) is the kernel K. Orbits of characters have p^{r−1}(p−1)/2 elements. (p−1)³ ≥ 8p² for p ≥ 11 (1000 ≥ 968) |
| 13 | Lemma 4.3: trace bound | OK | Eigenspaces are invariant under left translations. 1/10 − 1/3 = −7/30 |
| 14 | Corollary 5.2 and Section 6: Theorem 3 | OK | The last incomplete block costs q^{1/5}, the sum over at most q divisors costs q. Every divisor d ≠ 1 of an admissible q has only primes > max(q_1,11), so d > q_1 |
| 15 | 7.1: coordinates, conditional measures | OK | (7.1), (7.2), and (7.3) by smoothness of the density |
| 16 | Proposition 7.1: Laplace transform | OK | (7.5) including λ_a^n and the shift of γ. (7.6)–(7.8). Continuity of ρ, Fourier inversion, shift to Re ξ = −a_1/2 |
| 17 | 7.3: end of Theorem 2 | OK | The invariant part through (C) gives the main term. (7.9) from contraction along H. η = min(η_1, η_2/2, 1/2) |
| 18 | 8.1–8.3: leaf measures, Z^±, partition into boxes | OK | (8.2)–(8.4), κ_{γz} = κ_z, Lemma 8.1. There are at most (Iq³)² pairs of boxes, so C becomes C+6 |
| 19 | 8.4: (8.5), (8.6), Steps 2 and 3 | OK | m_q^{BMS}(Ψ') = m_q^{BR}(Ψ) and m_q^{BMS}(Φ†) = m_q^{BR_\*}(Φ). ‖Ψ'‖\_{C^1} and ‖Φ†‖\_{C^1} are bounded uniformly |
| 20 | Dependence of constants | OK | p, ε_0, q_2, ρ_0, K_0, l, C_1–C_5 and q_1 depend only on Γ and the coding. Nothing depends on q, a, b, m, t or the functions unless stated. Measurability is unproblematic |

### 3.3 Cited results: hypotheses and hidden conditions on q

| Result | Hypotheses | Where used | Satisfied? |
|---|---|---|---|
| [BV, Theorem 1] | S ⊂ SL_d(Z) finite and symmetric, generating a Zariski dense group; "q runs through the integers" | a generating set of Γ and the finitely many sets S_p(y,z) | Yes, by Lemma 2.1. The expansion statement has no condition on q. The surjectivity statement needs q prime to an integer, which is put into q_2 |
| [OW, Section 2, Lemma 3.5] | convex cocompact Γ | coding, diameters of cylinders | Yes, no q |
| [OW, Lemma 4.13] | any γ ∈ Γ, any length | (F3) | Yes, no q |
| [OW, Theorem 3.3] | any normal subgroup of finite index, \|b\| > 1 | 1.5(B) | Yes, no q |
| [OW, Theorem 1.5] | square-free q coprime to q_0 | only for q = 1 | Yes, q = 1 is allowed |

### 3.4 Attempts to break the theorem (all failed)

- **q = 1:** L_0² = 0, and the statement is (C) together with Section 8.
- **Small q:** small primes are excluded through q_0. For Theorem 3 on L_0²(G_q) some exclusion is necessary. For Γ = {±1}⟨[[2,3],[1,2]], [[5,24],[1,5]]⟩ and q = 7, the group ⟨A,B⟩ has index 42 in SL_2(Z/7), and the operator on L_0²(G_7) has spectral radius 1.
- **q = p^n with n large:** the bound of Lemma 4.2 is a fixed fraction (p−1)/(2p) of q, so it only gets better compared with q^{2/3}. In the cases I computed with n ≥ 2 the smallest new degree is p^{n−2}(p²−1)/2, slightly more than the bound. The numerical spectral radii show no upward trend along prime powers (Section 5).
- **q with many prime factors:** the loss 2^{ω(q)} is included in the bound of Lemma 4.2, which stays ≥ q^{2/3}.
- **Functions odd under −e:** covered by (2.1) on all of L_0²(G_q), and by Lemma 4.2 for representations in which −1 acts non-trivially.
- **Functions with small support:** only C^1 norms enter.
- **t near 0:** the left side is at most a constant times q^C times the norms.
- **Periodic obstructions of the coding:** none, because Tr is topologically mixing.
- **Consistency for δ > 1/2:** the theorem agrees with representation theory (Section 6). For odd functions all representations are tempered, so e^{(1−δ)t} times the coefficient decays like (1+t)e^{−(δ−1/2)t}, and m^{BR} of an odd function is 0.

### 3.5 An independent cross-check of Theorem 3 for |b| ≤ 1

This is my own sketch. Nobody has reviewed it, and the verdict does not depend on it.

1. Normalise the operator by w = h_a/h_0, so that the weights sum to 1. Put the free window next to x and replace H by its value at a reference point.
2. For fixed F the sum over the window is Σ_W E(W)u(W)R(g_W^{−1})φ with E(W) ≤ K_0E(W') and arbitrary phases |u(W)| = 1.
3. If this did not contract by a fixed factor, every s ∈ S_p(y,z) would act on φ almost as a scalar. Then all commutators [s,t] would almost fix φ.
4. These commutators form a finite symmetric set that again generates a Zariski dense group. Reason: S_p(y,z) contains two elements s, t that do not commute modulo ±1. They freely generate a free group modulo ±1, and [s,t] and [s^{−1},t^{−1}] do not commute there. So [BV, Theorem 1] for this set gives a contradiction.
5. In the norm max(sup|H|, κ·Lip H), with κ small and then l large, the l-th iterate contracts by a factor independent of q.

This gives exponential decay for |b| ≤ 1 with no power of q. It uses Section 2 of the file, but not Sections 3–5. So it confirms Theorem 3 for |b| ≤ 1 by a second route, and it suggests a much shorter proof. The numbers in Section 5 below agree with it. The principle is known: [Soa] derives resonance-free strips from expansion alone, without lower bounds for dimensions of representations.

---

## 4. The remarks on published texts (Section 10 of the file)

All eight mathematical observations are right about the versions that the file quotes, and all eight repairs are correct. But item 2 is unfair as written, and the repair of item 1 is not new.

| Item | Right? | Slip or real gap? | Repair correct? | Comment |
|---|---|---|---|---|
| 1. ν_0 ≤ Kν_1 used for ‖ν_0∗φ‖ with φ of mean zero ([BKM15] Cor. 2.29, [Sar] Lemma 9.7) | Yes | Real but local gap in the written arguments | Yes | Still in the final version ([MOW] Corollary 43, first step, from (A.20)) and in Sarkar's thesis (Lemma 4.4.9). [Sar26] proves its version "as in" this lemma. The repair is in [Mag, Proposition 5.8 and Lemmas 5.9–5.10] |
| 2. Weights differ by exp(cγ^{−L+1}) ([BKM15] Lemma 2.21) | Yes, for the 2015 preprint only | Real gap there, **already corrected by the authors** | Yes | See below |
| 3. Term K_3 with \|H\| ([Sar] Lemma 10.3) | Yes | Real gap, easily repaired | Yes | \|H\| is not in E_q^q. Keeping the complex weights is enough. Same text in the thesis |
| 4. Exponent A_f a_0' instead of kA_f a_0' ([Sar] Lemma 7.1) | Yes | Slip. The lemma is true | Yes | Same text in the thesis |
| 5. Multiplicity ≥ Cq ([BKM15] Lemma 2.32) | Yes | Harmless slip, a loss of 2^{ω(q)} = q^{o(1)} | Yes | Still in [MOW] Lemma 44. [Mag, Proposition 6.1] treats the point properly. The constant C_1 in the proof of [Sar] Lemma 9.8 should likewise be C_1^{ω(q)}; the file does not mention this |
| 6. Lip_d(τ) for all u, u' ([OW] Lemma 5.4) | Yes | Minor slip. [OW] say themselves before (3.4) that τ is not globally d-Lipschitz | Yes | |
| 7. One common box ([OW] end of 5.2) | Yes | Minor omission | Yes | |
| 8. (1−ε)^l instead of (1−ε)^{l/2} ([OW], Theorem 3.3 ⇒ 3.1) | Yes | Slip | Yes | |

**Item 1 in detail.** The first line of Sarkar's proof is ‖ν_0∗φ‖_2 ≤ e^{r'C_1θ^l}‖ν_1∗φ‖_2, deduced from a pointwise comparison of positive measures. As the file says, this is false in general for φ of mean zero. In [MOW] and [Sar] the bound is needed only to estimate ℓ² norms of positive measures, so a comparison of norms repairs it. [Mag] discusses exactly this point after his Proposition 5.8. From the pointwise bound "it is not obvious how to convert (5.12)", and "The solution is to first use Proposition 5.8 to deduce that the ℓ² norm of μ̃_2 ∗ μ_2 is small". His Proposition 5.8 also has the key order of quantifiers of Proposition 3.1 of the file. The gain ε per block is fixed first. For every B > 1 the blocks can then be taken so long that the loss per block is at most B. That is the repair in the file.

**Item 2 in detail.** The arXiv comment on 1601.03705v3 (7 September 2017) reads: "This article supersedes arXiv:1412.4284 and arXiv:1507.07993. This is the final version accepted to Crelle's journal. The proof of Theorem 41 has been corrected". In that version Lemma 40 claims only β'_j/β_j ≤ c', with c' independent of L. Theorem 41 has a new proof through a spectral gap in displacement form (Proposition 42). That is the mechanism of (3.4)–(3.5) in the file. One caution: the journal put the article online on 12 January 2017, before v3 was posted. I have not seen the journal text, so I cannot say whether it contains the correction. The arXiv version certainly does.

**Closing paragraph (l. 566).** "Items 1-5 concern the texts one would quote for the case of general q" must change accordingly. For SL_2 the text one would quote is [MOW], and of the three [BKM15] items only 1 and 5 remain there. Items 3 and 4 concern [Sar] and can stay as they are.

---

## 5. Computations rerun

All scripts and outputs are in `audit_checks/`. None is part of the proof.

- **`check_newforms.py` rerun** (9 min 35 s). The output agrees with the author's except for round-off columns of size 10^{−17} at q = 9 and 15. The script tests only q = 5, 7, 9, 15. None of these is in the range used in the proof (all primes ≥ 11), and only q = 9 is not square-free.
- **Lemma 4.1, exact** (`lemma41.py`). |N_d||N_{d'}|/|N_{lcm}| = |N_{gcd}| for all 320,698 pairs with q ≤ 3000. N_dN_{d'} = N_{gcd} by brute force for q = 4, 6, 8, 9, 10, 12. The ranks of the e_d sum to |G_q| for all q ≤ 3000.
- **Lemma 4.2, exact character theory in GAP** (`newdegrees.g`). The smallest degree of a new representation, against the bound p^{r−1}(p−1)/2:

| q | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 9 | 25 | 27 | 49 | 81 | 121 | 125 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| smallest new degree | 2 | 3 | 5 | 6 | 8 | 9 | 11 | 4 | 12 | 12 | 24 | 36 | 60 | 60 |
| bound | 2 | 3 | 5 | 6 | 8 | 9 | 11 | 3 | 10 | 9 | 21 | 27 | 55 | 50 |

In all cases the normal closure of u(p^{r−1}) is the kernel K, and the squares of the new degrees sum to |G_q| − |G_{q/p}|.

- **The exponent 2/3, exact** (`lemma41.py`). (p−1)³ ≥ 8p² for all primes 11 ≤ p < 10⁶. It fails for p = 2, 3, 5, 7. The product bound is ≥ q^{2/3} for all 45,714 moduli q ≤ 200,000 whose prime factors are all ≥ 11.
- **Lemma 4.3 and Proposition 3.1** (`check_nu.py`), for the Schottky group ⟨A,B⟩ with A = [[2,3],[1,2]], B = [[5,24],[1,5]], δ = 0.3620082. The inequality of Lemma 4.3 holds in all tests (q = 11, 13, 23, 25, 121, 143). |G_q|^{1/2}‖ν‖_2/‖ν‖_1 − 1 decays exponentially in the word length.
- **The algebra of Sections 3 and 5** (`check_blocks.py`). On eight random toy codings with values in SL_2(Z/5), brute force over all words confirms (3.1)–(3.5), (5.1) and (5.5). This includes the independence of the windows and the order of the operators.
- **The leaf formulas of Section 8** (`check_leaf.py`). (1.1), (8.1)–(8.4) and (8.7) hold numerically for 20,000 random matrices.
- **Theorem 3, numerical evidence** (`schottky_gap.py`). The table gives the spectral radius on new functions, even / odd under −e, of the transfer operator of the boundary coding at s = δ + ib, for the group above. This is the kind of operator used in [MOW]. The file's operator uses a Markov section of the flow instead, so this is supporting evidence, not a direct test. The trivial representation has radius 1. The values come from power iteration. They are good to about 0.01 for small q and may be slightly low for the largest q.

| q | b = 0 | b = 0.5 | b = 1 |
|---|---|---|---|
| primes from 11 to 103 | at most .86 (q = 47) | at most .78 (q ≤ 31 tested) | at most .75 (q ≤ 31 tested) |
| 121 = 11² | .72 / .63 | .68 / .66 | .65 / .64 |
| 143 = 11·13 | .78 / .64 | .70 / .72 | .68 / .68 |
| 169 = 13² | .74 / .70 | .68 / .65 | .67 / .63 |
| 187 = 11·17 | .74 / .69 | .68 / .67 | .66 / .65 |
| 209 = 11·19 | .77 / .78 | .72 / .73 | .69 / .69 |
| 221 = 13·17 | .80 / .63 | .74 / .63 | .69 / .62 |
| 289 = 17² | .77 / .62 | not run | .65 / .63 |
| 361 = 19² | .70 / .70 | not run | .65 / .65 |
| 529 = 23² | .71 / .62 | not run | .63 / .62 |
| 841 = 29² | .64 / .62 | not run | .61 / .61 |
| 961 = 31² | .66 / .63 | not run | .61 / .61 |
| 1331 = 11³ | .63 / .62 | not run | .61 / .61 |
| 25, 125, 625 | .72/.66, .76/.64, .73/.69 | not run | not run |
| 7 (bad prime) | 1.00 / .43 | .89 / .63 | .70 / .67 |
| 49, 343 (same bad prime) | .93/.74, .89/.74 | not run | not run |

There is no sign of deterioration along prime powers or products.

- **No loss in q** (`check_noloss.py`). The norm of T_ν on new functions divided by ‖ν‖_1, for 13 moduli and word lengths n = 1 to 16, lies between .93 and .99 for n = 1 and below .11 for n = 16. It shows no growth with q. This supports 3.5.

---

## 6. Literature and credit

**Is there a written proof anywhere for convex cocompact Γ and q not square-free? I found none.** I searched arXiv and the web on 29 December 2026 and went through the citation lists of [OW], [MOW], [Sar] and its earlier version arXiv:1903.00825. The file quotes the four announcements correctly:

- [OW, remark at the end of Section 1]: new arguments allow Theorem 1.1 to be proved without the assumption that q be square-free, and they "should require only minor modification to apply in our setting".
- [BKM15]: "We expect analogous arguments will also prove the uniform exponential mixing result". The final version [MOW] no longer contains this sentence, nor the resonance-free strip [BKM15, Theorem 1.1].
- [Sar, remark after Theorem 1.3] removes the hypothesis for n ≠ 3 in one sentence.
- [Sar26, Theorem 1.1] is proved for groups with parabolic elements. For the convex cocompact case it refers to [Sar] and to Sarkar's thesis (Ph.D. thesis, 2022, open copy on the author's home page). The thesis also proves the square-free case only and repeats the one-sentence remark.

So the file is the first written proof that I know of. The positive answer itself was expected and had been announced.

**Missing in the file:**

1. **[MOW, Theorem 4].** For Schottky semigroups in SL_2(Z): ‖L^m_{s,q}f‖\_{C^1} ≤ Cq^Cρ_0^m‖f‖\_{C^1} for |b| ≤ b_0, f orthogonal to constants and all q coprime to a fixed Q_0; and ‖L^m_{s,q}‖\_{C^1} ≤ C_η|b|^{1+η}ρ_η^m uniformly in q for |b| > b_0. The setting includes Schottky groups: the definition is extended "to include Schottky groups in our discussion of Schottky semigroups", and the appendix says that "this setting contains the case that Γ is a Schottky group". By a theorem of Button, quoted in [Soa], these are the groups of P382 up to the factor ±e. So this is the closest refereed predecessor of the file's Theorem 3. The coding is different (boundary map instead of a Markov section of the flow), and the application is counting ([MOW, Theorem 1]), not mixing. I expect that the BMS form could also be deduced from [MOW, Theorem 4] by an argument like Section 7 of the file. I have not carried this out, and I have not seen it written.
2. **[Mag, Theorems 1.4(C) and 3.5].** Uniform exponential mixing of the Teichmüller flow on congruence covers, for all q coprime to Q_0. The functions are C^1 with supports projecting into a fixed compact set K, and the error is C(K)‖u‖\_{C^1}‖v‖\_{C^1}q^ηe^{−δt}. The chain of arguments is the same: Laplace transform, Dolgopyat for high frequencies, decoupling with a corrected comparison for low frequencies, quasirandomness for general moduli. It is another flow, so it does not contain P382. But the repair of item 1 and a proper version of item 5 were in print in 2019.
3. **The case δ > 1/2.** [OW] say after Theorem 1.1 that for δ > 1/2 a version was already known, and that their main contribution is δ ≤ 1/2. The same holds for all moduli:
   - [BV, Theorem 1] gives expansion for all q. [BGS, Theorem 1.2] turns it into a uniform spectral gap, for any family of normal subgroups of finite index.
   - [EO, Theorem 1.1] turns the gap into mixing, with an implied constant that depends only on ε. Smoothing passes to C^1 norms.
   - Odd functions are handled by temperedness.

   This assembly is my own inference. I have not seen it written out. [EO] remark in a footnote that the square-free condition "may be removed". [Calderón–Magee, arXiv:2303.17950v2](https://arxiv.org/abs/2303.17950v2) (Theorem 2) give an explicit gap for general moduli when δ > 4/5.
4. **[Sar, Theorem 1.4]** is the Haar form for square-free ideals.
5. **[Sarkar, arXiv:2108.00545v3](https://arxiv.org/abs/2108.00545v3)** (J. Anal. Math. 157 (2025) 617–672) is about counting for semigroups of SO(n,1). It says that Magee–Oh–Winter "do not require the square-free hypothesis since they can use the expander machinery of Bourgain–Varjú", and it also removes the hypothesis for n ≠ 3 in one sentence.
6. **[Zhang, arXiv:2605.02518v2](https://arxiv.org/abs/2605.02518v2)** (2026 preprint, not checked by me), Theorem 2.4, states an ℓ²-flattening theorem for arbitrary q under a non-concentration hypothesis. [OW, Remark 1.2(3)] called the flattening lemma "the missing piece". This belongs next to the sentence in Section 11 that a flattening lemma is "avoided, not proved".

**One text that is easy to misread.** [Sarkar, arXiv:1903.00825v2](https://arxiv.org/abs/1903.00825v2), the earlier geodesic-flow version of [Sar], announces its result in the introduction "for all congruence covers of Γ\H^n corresponding to ideals q ⊂ O_K avoiding finitely many prime ideals". Its Theorem 1.1 (BMS form) and Corollary 1.1.1 (Haar form) are for square-free ideals only. So it does not settle P382. A sentence about it in the priority section would help readers.

**Checked, no overlap:** [Soa, Theorem 1.10] (resonance-free strip for all q coprime to q_0, no mixing; already cited in the file); [Dougall, arXiv:2609.05271v2](https://arxiv.org/abs/2609.05271v2) (expanding maps, constants depend on q; "We won't study the geodesic flow case"); [Lutsko, arXiv:2608.18236v2](https://arxiv.org/abs/2608.18236v2) (eigenvalue multiplicities); Oh's ICM 2026 survey, [arXiv:2510.10771v2](https://arxiv.org/abs/2510.10771v2) (square-free q only).

**What is new in the file, precisely:**
- a written proof of uniform exponential mixing, BMS and Haar form, for convex cocompact Γ < SL_2(Z) and all q coprime to q_0; the content that does not follow from known theorems is δ ≤ 1/2;
- the explicit treatment of functions odd under −e;
- the transfer to Haar measure with constants uniform over Γ-translates and in q;
- the short counting proof of Lemma 2.1.

The strategy for |b| ≤ 1 is that of [BKM15], [MOW], [Mag] and [Sar].

---

## 7. Verdict

**VALID WITH MINOR FIXES.** The mathematics needs no change. Line numbers refer to `RESULT.md`.

**Required before the file is published:**

1. **Section 10, item 2 (l. 557–558).** Say that it concerns the 2015 preprint only, and that the authors corrected it in arXiv:1601.03705v3 (Lemma 40, Proposition 42, Theorem 41). Adjust the preface (l. 553), the closing paragraph (l. 566), the plan sentence (l. 48) and the entry [BKM] in Section 12 (l. 601). Also say at l. 580 and l. 586 that the resonance-free strip and the sentence "We expect …" are only in the 2015 preprint, not in the final version.
2. **Section 10, items 1 and 5 (l. 555, 561).** Give the places in the final version ([MOW], Corollary 43 and Lemma 44). Cite [Mag, Proposition 5.8, Lemmas 5.9–5.10, Proposition 6.1] for the repairs.
3. **"What is new here" (l. 591).** The repairs of items 1, 2 and 5 were in print. Remove them from the claim, and state the new content as at the end of Section 6 above.
4. **Priority section (l. 585–591).** Add [MOW, Theorems 1 and 4], [Mag, Theorems 1.4(C) and 3.5], the remark on δ > 1/2 and [Sar, Theorem 1.4]. Zhang's preprint belongs at l. 578.

**Recommended:**

5. **Section 1.5(B) (l. 154–167).** Present the statement as a lemma deduced from [OW, Theorem 3.3], not under the heading "[OW, Theorems 3.1 and 3.3]". Add the short repair of [OW, proof of Lemma 3.19].
6. **l. 103.** Give the reference for topological mixing of Tr: [OW, Section 2.1].
7. **l. 582.** Say that `check_newforms.py` does not reach the range p ≥ 11 used in the proof. The exact checks in `audit_checks/` do.
8. **l. 23.** Say that complex ψ_1, ψ_2 follow by bilinearity.
9. **Section 5 (l. 309).** Rename the word length t, which is time everywhere else.
10. **l. 589.** [Sar22b] is Sarkar's thesis, not [Sar]. It proves the square-free case only.
11. **Section 10.** Optionally add that [Sar, Lemma 9.8] has the same harmless loss as item 5.

---

## 8. What I did not check

- The proof of [BV, Theorem 1], the results of Stoyanov used in [OW, Section 3], and the proof of [OW, Theorem 1.5]. I took them as published.
- The printed version of [MOW]. I read arXiv v3, which its authors call the final accepted version.
- Zhang's preprint.

No step was stopped by the platform. The repository that hosts Sarkar's thesis answered with a browser check. I did not work around it and used the public copy on the author's home page. Nothing was committed, pushed, posted or e-mailed, and no author was contacted.
