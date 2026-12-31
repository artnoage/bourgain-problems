*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text; it had audited Sections 1, 2, 5, 6 and 8 of the second part before (`AUDIT-ROTATION-INVARIANT-SUBSPACES-2-2.md`). No human has checked it. The object is the audited version of `NOTE-ROTATION-INVARIANT-SUBSPACES-3.md`, the introduction, Steps 1 to 4 of Section 11, Sections 12 and 13 (Propositions 16 and 17) and the text for the sheet of the problem line by line, and the other parts as a second reader. Its findings F1, F2, F4, F5, F6 and F8 are carried out in the published version, in the first two parts of the text and on the sheet of the problem, some of them in other words; F3 concerns a sentence which is not published. Of the remarks in F7 the first two and the two in the last item are added. The second proofs in Section 5 are not printed there; the note refers to two of them, and they were not audited. The programs are in `checks/rotation-invariant-3-2/`. sha256 of the original report: 7767d39fd9bd01520a9c5f82202769c874afce341d11c147940462fe41d6c238.*

# Audit 2 of the third part, "the remaining case occurs" (P021)

Object: `NOTE-ROTATION-INVARIANT-SUBSPACES-3.md` and the text for the sheet of the problem.

The auditor is an AI agent. It had no part in writing the text. It audited Sections 1, 2, 5, 6 and 8 of the second part [R2] before, so it is not new to the subject. It did not look for other reports on the text, in particular not for the report of the other auditor. No human has checked this report.

My part: introduction, Section 11 (Steps 1 to 4), Sections 12 and 13 and the text for the sheet, line by line; Section 10, Step 5 and the Remark at the end of Section 11 as second reader. I read the whole text more than once and re-derived every line of Sections 10, 11 and 12 by hand.

## 1. Object and verdicts

| file | bytes | sha256 |
|---|---|---|
| `NOTE-ROTATION-INVARIANT-SUBSPACES-3.md` | 30193 | `e667d2dcbebc91e948d4eee820330239b5b032e41e94a73d3930965008484c4e` |
| the text for the sheet of the problem | 1177 | `049083e2ebb63707890ab750d9c23140f7b825e3af5e99f85a2e49bc73bbabb2` |
| the sheet of the problem as it was published before this note | 25100 | `ce80bb9467720ad122b9a0e8184d98f0cd2a7925a0a1ac0833af831174d84c04` |

| part | verdict |
|---|---|
| Introduction | VALID WITH MINOR FIXES (one wording, F6) |
| Proposition 14 (second reader) | VALID |
| Example 15, Step 1: (11.1) to (11.3) | VALID |
| Example 15, Step 2: (11.4) to (11.7), idempotence | VALID |
| Example 15, Step 3: (i) does not hold | VALID |
| Example 15, Step 4: the numbers d_L; (b) does not hold | VALID |
| Example 15, Step 5: X ≅ H^∞ (second reader) | VALID |
| Remark at the end of Section 11: (w) holds (second reader) | VALID |
| Example 15 as a whole | VALID |
| (12.1) | VALID |
| (12.2) | VALID |
| (12.3) | VALID |
| Proposition 16 | VALID |
| Proposition 17 | VALID |
| Section 13 | VALID WITH MINOR FIXES (credits, F4 and F5) |
| Text for the sheet | VALID WITH MINOR FIXES (the new sentence is right; one "old" text does not occur in the sheet, F1 to F3) |
| **My part as a whole** | **VALID WITH MINOR FIXES** |

There is no gap. No statement and no proof has to be changed. The one point that must be corrected before use is F1.

## 2. Findings

**F1. Text for the sheet, part B. Must be corrected before use; harmless for the mathematics.** The old text `\texttt{2.md}, all in the folder` does not occur in the published sheet (0 occurrences). The published text is `\texttt{2.md} (the fourth note), all in the folder` (1 occurrence). The old text of part A occurs exactly once. Corrected part B:

Old:

```latex
\texttt{2.md} (the fourth note), all in the folder
```

New:

```latex
\texttt{2.md} (the fourth note; for the converse in (14) see its continuation \texttt{\dots-}\allowbreak\texttt{SUBSPACES-}\allowbreak\texttt{3.md}, the fifth note), all in the folder
```

**F2. Text for the sheet, what is missing. Minor.** The insertions for the fourth note are published; so the two places where the text refers to them as insertions that are still to be made are out of date. Other places change with the new note:

* The label of the sheet says "four notes, which passed hostile audits by eight auditors". It becomes "five notes". "Eight" stays right if the two auditors of this note are the two auditors of the fourth note; I know this only for myself.
* The last paragraph of the sheet lists the audits. After "The corrections, mostly credits, are made in the text." a sentence on the new note is needed, for example: "The same two agents divided the fifth note between them and audited it: `AUDIT-ROTATION-INVARIANT-SUBSPACES-3-1.md` (…) and `-2.md` (Sections 11 to 13, with the statement on the converse in (14)); [result]."
* The words "four notes" and "eight auditors" occur also in the lines on P021 in `problems.yaml` (`our_progress`) and `scripts/target_pages.py`.

Optional: "What remains open" says "Not settled are also … the infinite-dimensional spaces X ≇ l^∞ in (14) for which the condition on the dyadic blocks does not hold". The new sentence in (14) gives such a space for which the question is settled. "… (13), in general the infinite-dimensional spaces …" would be exact.

I compiled the sheet with part A as proposed, the corrected part B, the new label, "in general" and a sentence on the audits: 6 pages, item (14) has 7 printed lines, no error, no overfull box. (`problem.pdf` has to be made again.)

**F3. Text for the sheet, first paragraph. Minor.** "The sentence is proved in Example 15 of the note (Step 3; it uses Corollary 6 …)" is not exact. X ≅ H^∞ is Step 5. That the number of blocks is bounded for every c > 0 follows from Σ_sM_i(s) ≤ 42 in Step 3 without any quotation: at most 42/c blocks. Corollary 6 is used in Step 3 only for "(i) does not hold". Better: "(Steps 2, 3 and 5)".

**F4. Section 13, second bullet: credits for Section 11. Minor.** The bullet is right. The introduction of [R], to which it refers, names Acuaviva's semigroup on {−1,1}^ℕ and his Lemma 4.1, but for other statements. For the present text two things are missing.

* The semigroup of Step 1 is the analogue of his. For P_a = 2 the factor e^{−t}δ_1+(1−e^{−t})θ_{P_a} is the factor in his (3.1), p. 4, with λ_j = 1 (this choice is his Section 5, p. 9); the note takes groups of different prime orders in the place of {−1,1}, so that the product is a subgroup of T. The argument of Step 4 (the measures p_t with t < t_0 and with t > t_0 are separated by the number of the coordinates equal to 1 and Chebyshev's inequality) is close to that of his Lemma 4.1, p. 8, where the measures μ_u, u > 0, are separated from the Haar measure by the mean of the coordinates.
* "Well known (cut-off phenomenon)" and "a standard argument" have no reference.

Proposed addition after "(see the introduction of [R])": "The semigroup of Step 1 is the analogue, for the groups T_{P_a} in the place of {−1,1}, of the semigroup (3.1), p. 4, in A. Acuaviva, arXiv:2609.17283v1, with λ_j = 1, and the argument of Step 4 is close to his Lemma 4.1, p. 8." And at the end: "see D. A. Levin and Y. Peres, *Markov Chains and Mixing Times*, 2nd ed., with contributions by E. L. Wilmer: Section 7.3 (distinguishing statistics), Proposition 7.14, pp. 95–96 (the random walk on the hypercube; the statistic is the number of the ones), and Chapter 18, Theorem 18.3, p. 265 (cut-off)." (Page numbers of the authors' online copy.)

**F5. Section 13: credits for Section 12 are missing. Minor.** Three ingredients are known; I found no source for (12.2), (12.3) as stated, Proposition 16 or Proposition 17. Proposed bullet:

"*Section 12.* 1−F is the Schur complement of 1−D in the idempotent matrix 1−P; that it is idempotent is known, for complex matrices see J. K. Baksalary, O. M. Baksalary and T. Szulc, *Properties of Schur complements in partitioned idempotent matrices*, Linear Algebra Appl. 379 (2004), 303–318, Theorem 2.1. The series in the proof of (12.3) is the usual one by which one passes from an almost idempotent element of a Banach algebra to an idempotent; see M. Daws and B. Horváth, *Ring-theoretic (in)finiteness in reduced products of Banach algebras*, arXiv:1912.07108v2 (Canad. J. Math. 73 (2021), 1423–1458), Proposition 2.6, p. 7, where it is called well known. Algebras of bounded sequences modulo null sequences, like 𝔄 in the proof of Proposition 16, are the asymptotic sequence algebras of that paper (p. 2)."

(In the theorem of Baksalary, Baksalary and Szulc the condition (2.1) is trivial if the block D there is invertible, and so is (2.2).)

**F6. Introduction, bullet on Proposition 14. Minor, wording.** "It says that on arbitrarily long intervals of scales a part of a row of the measures looks like a sum of point masses." As it stands this says nothing, because the part could be very small. Section 10 has the right formulation ("a part of the i-th row, which is not small"). Corrected: "It says that there is c > 0 such that on arbitrarily long intervals of scales a part of size at least c of some row of the measures looks like a sum of point masses."

**F7. Remarks; no change is necessary.**

* (12.3): the sentence "the binomial series gives (1−4(z−z²))^{1/2} = 1−2z" is right, but the reader has to find the reason. One could add: "because this is an identity between power series in one variable, and the double series converges absolutely if 4(‖z‖+‖z‖²) < 1".
* (12.3) remains true if "≤ 1/8" is replaced by "≤ 1/2", and J' need not be finite (Section 5.1 below).
* (12.1): the commutativity of 𝔄 is not used.
* Proposition 17: C ≥ 1 is not used. The hypothesis is needed only for one choice of Q and the ν_{ij} (with its own C), because (i) and (b) depend only on X.
* Step 3 needs only the easy half of [R2, Corollary 6] (a bounded sum excludes (i)); Proposition 17 needs the other half, which rests on [R2, Theorem C].
* Two possible remarks for the text. (1) In Proposition 17 "blocks with at most p elements" cannot be replaced by "at most p entries in each row": in Example 15 every row has, for every δ > 0, a set of at most p(δ) entries outside of which Σ_j‖ν_{ij}‖ ≤ δ (take |h−h'| ≤ B in (11.7)). (2) In Example 15 the direct summand which belongs to a single L satisfies (b), so it is ≅ l^∞ (Section 6); (b) is lost only in the l^∞-sum over L.

**F8. For the publication.** The note has no heading of the kind which [R2] has (date, who wrote it, the audits, "no human has checked it"); I assume that it will be added. In [R2, Section 8] ("The remaining case …") and in [R], in the item on rotation-invariant subspaces of H^∞(D;l^∞) (there is already an addition which points to [R2]), a pointer would help: "(Added: this case occurs; see the third part.)"

## 3. The main questions

**(a) Introduction.** (i) and (b) are those of [R2]; n'+N is the first term of the progression n'+lN, l = 1,…,k, and 0 ≤ n' < N gives "less than twice the difference". The four quoted facts agree with [R2, Proposition 2, Theorem A, Theorem B, Corollary 6], with the definition of uniform factorisation at the end of [R2, Section 1], and with [I, Section 0 and Theorem 1] and [R, Proposition 1.1]. "They depend only on X" is proved in [R2, Section 8]. "What stays open" is right and complete: by Theorem B the conjecture for these X is the statement "(b) does not hold ⟹ X ≅ H^∞", and this is the question which is named. No sentence claims more than is proved. One sentence says too little (F6).

**(b) Example 15, Steps 1 to 4.** Right; the details are in Section 4. There is no circularity: C_1 in (11.7) does not depend on d and on the primes, so d_L can be fixed in Step 4. Small instances are in Section 7.

**(c) (12.1).** P² = P gives A²+BB' = A, AB+BD = B, B'A+DB' = B', B'B+D² = D; these are the four identities. J_1 and J_2 may be infinite: the matrices with sup_iΣ_j‖P_{ij}‖ < ∞ form a unital Banach algebra (rows in l^1, absolutely convergent products, associative by Fubini, complete), and the same holds for the products of rectangular blocks; so ‖D‖ < 1 gives (1−D)^{−1} = ΣD^p. The conclusions AF = A, B'F = B', F² = F and "F = 0 ⟹ A = B' = 0 ⟹ B(1−D) = 0, D(1−D) = 0 ⟹ B = D = 0" are right. *Second derivation:* let V be the J×J_1-matrix with the blocks 1 and (1−D)^{−1}B'. As 1+D(1−D)^{−1} = (1−D)^{−1}, PV has the blocks F and (1−D)^{−1}B'. So V−PV has the blocks 1−F and 0, and 0 = PV−P²V = P(V−PV) says A(1−F) = 0 and B'(1−F) = 0. Then F² = AF+B(1−D)^{−1}B'F = F.

**(d) (12.2).** The inequalities in the definition of I_s are strict; so I_s is exactly the set of the integers n with w_s(n) ≠ 0. Hence W_s ∈ L_s, and w̃_s = 1 on I_s. For s = 1 we have I_1 = {2,3}, W_1 = z²+½z³, W̃_1 = W_0+W_1+W_2, and w_0+w_1+w_2 = 1 at 2 and 3. For f ∈ L_s we have μ∗f = (μ∗W̃_s)∗f; this is the first inequality. ‖μ∗W_s‖\_1 ≤ |μ|\_s‖W_s‖\_1 ≤ (3/2)|μ|\_s. All three inequalities are right for all s ≥ 1.

**(e) (12.3).** Let B(u) = (1−u)^{1/2} be the binomial series with constant term 1. In ℂ[[t]] we have B(4(t−t²)) = 1−2t, because both sides have the same square and the constant term 1; this fixes the branch. If 4(‖z‖+‖z‖²) < 1, the double series converges absolutely with t = z, so the identity holds for the matrix z. For ‖Ĝ(n)‖ ≤ 1/8 we have 4(1/8+1/64) = 9/16 < 1. For n ∈ I_s the map T ↦ T̂(n) is a contractive unital homomorphism from the matrix algebra over the convolution operators in L_s to the complex matrices; so the coefficient of B(4r) at n is B(4r̂(n)) = 1−2Ĝ(n). A convolution operator in L_s is determined by its coefficients on I_s, and the limits stay in this finite-dimensional algebra; hence B(4r) = 1−2G. As 1−B(u) has coefficients ≥ 0, 2‖G‖ ≤ 1−(1−4‖r‖)^{1/2} ≤ 4‖r‖. The constants are right.

**(f) Proposition 16.** Right.

* *Subsequence:* J×J is countable and |ν_{ij}|\_s ≤ ‖ν_{ij}‖; a diagonal sequence gives lim_t|ν_{ij}|\_{s_t} for all i, j. The limit (not only limsup) is needed for the inequality Σ_jlim ≤ liminf Σ_j, and the text has it.
* *𝔄, π, P:* 𝔄 is commutative with unit, its quotient norm is limsup‖T_t‖, and π is a contractive homomorphism. So Σ_j‖π(ν_{ij})‖ ≤ C, and π(Σ_lν_{il}∗ν_{lj}) = Σ_lπ(ν_{il})π(ν_{lj}), because the sum converges absolutely in M(T). The coefficients of Σ_lν_{il}∗ν_{lj} and ν_{ij} agree for n ≥ 0, and I_s ⊂ {n ≥ 1}; so P² = P.
* *3/6 = ½:* for a single i ∈ J_2 at most N of the α_i(s) are ≥ 1/6; so α_i(s−1), α_i(s), α_i(s+1) < 1/6 for all large s. "Large" depends on i. This is enough, because the limit is taken for each row separately. Hence ‖D‖ ≤ ½.
* *G:* J_1 is finite, and each of the finitely many entries of F is an absolutely convergent series of products of entries of P; so finite partial sums give G. The coefficients of a convolution product of measures ν_{kl} tend to 0, because one factor tends to 0 and the others are bounded.
* *Estimates:* π(G) = F+Δ, ‖Δ‖ ≤ ε, and F² = F give ‖π(G)−π(G)²‖ ≤ ε+2ε‖F‖+ε² ≤ η. From the entries to the norm: for the finite matrix G_t−G_t² the limsup of the row sums is ≤ the sum of the limsups ≤ η < 2η. For ‖π(G)‖ the factor |J_1| appears, because the limsup is taken entry by entry; it does not depend on ε.
* *Last step:* |ν_{i_0j}|\_{s_t} ≤ ‖ν_{i_0j}‖, summable in j; dominated convergence applies.
* *"Then (b) holds":* right. For i ∈ J_1 let N_i be the number of the s with α_i(s) ≥ 1/6; it is finite because α_i(s) → 0. As J_1 is finite, max(N, max_{i∈J_1}N_i) is a bound for all rows.

**(g) Proposition 17.** Right. In L_s we have (G−G²)\_{ij} = Σ_{l∉J_m}ν_{il}∗ν_{lj}; so ‖G−G²‖ ≤ (max_iΣ_{l∉J_m}|ν_{il}|\_s)·C ≤ Cδ < 1/20 unless s is exceptional for one of the at most p rows: at most pN values. If ‖Ĝ(n)‖ > 1/8 for some n ∈ I_s, then M_i(s−1) > 1/8 or M_i(s) > 1/8 for some i ∈ J_m; each row has at most 8K indices s' with M_i(s') > 1/8, and each s' belongs to two values of s: at most 16pK values. s = 0 is not covered by "s ≥ 1"; this is the +1. Then 4‖r‖ < 1/5 and (12.3) gives ‖G‖ ≤ 2Cδ, and α_i(s) ≤ (3/2)(2C+1)δ = 3/20 < 1/6. The number pN+16pK+1 does not depend on m and i. J_m may have fewer than p elements. C ≥ 1 is not used (Cδ < 1/20 holds for every C > 0).

**(h) Section 13.** Every sentence is right as far as I can check it. The identification i = −h, j = −h' gives 2^{(i−j)/2}(1−S_h)S_{h'+1} = e_{hh'}. In Example 15 the coefficients of p_t outside of Nℤ are at most e^{−t}, while p_t stays far from its limit at least until t is about ½log d (the statistic Y of Step 4 shows this); so the sentence on the cut-off phenomenon is right. Credits are missing: F4 and F5. The history of the proofs (last bullet) cannot be checked by me.

**(i) The sheet.** The old text A occurs once, the old text B does not occur (F1). *The new sentence is right, and it is exactly what the note proves.* The statement in (14) is: if for some c > 0 the number of the s for which [2^s,2^{s+1}) contains an n with r_i(n) ≥ c is not bounded uniformly in i, then X ≅ H^∞. The negation of its converse is: there is X ≅ H^∞ for which this number is bounded uniformly in i for every c > 0. In Example 15 the number is #{s : M_i(s) ≥ c} ≤ 42/c by Step 3, and X ≅ H^∞ by Step 5. The sentence does not depend on the choice of the projection: if the number is bounded for every c > 0 for one choice, then (i) does not hold; (i) depends only on X; so by [R2, Corollary 6] the number is bounded for every choice. "What remains open" stays right (see the optional remark in F2). An optional, shorter wording, which makes clear that X is a space as in (14): `The converse is false: for some such \(X\cong H^\infty\) this number is bounded uniformly in \(i\) for every \(c>0\).` (also 7 printed lines).

## 4. Line-by-line record

**Section 11, Step 1.** p̂_t(n) = Π_a(e^{−t}+(1−e^{−t})1_{P_a|n}) = e^{−tψ(n)}; S_h = ∫e^{−v(1+2^hψ)}dv. Both expressions in (11.1) equal 2^{(h+h')/2}ψS_hS_{h'+1}. (11.2): for h' ≤ h the first one gives 2^{−(h−h')/2}‖δ_1−π_h‖‖π_{h'+1}‖ ≤ 2·2^{−|h−h'|/2}, for h' ≥ h the second one gives half of this. u_hv_h = S_h−S_{h+1} is a telescoping sum with the limits 1 and 0 if ψ(n) ≥ 1.

**Step 2.** V̂_s = w_0+…+w_s on n ≥ 0 (also for s = 0), ‖V_s‖\_1 ≤ 3, so ω_σ and ω̃_σ have norms ≤ 6; (11.5) holds also for s_1 = 0. E(n) = a(n)⊗b(n) with a = u_hw_σ, b = v_{h'}w̃_{σ'} and Σab = 1 or E(n) = 0; all terms are ≥ 0, so the order of summation does not matter. 72 = 2·6·6. σ' must meet an interval of m_h+4 integers; at most (m_h+4)/m_{h'}+2 members of 𝒫_{h'} do. m_h/m_{h'} ≤ 2·2^{|h−h'|/4} also if one or both of h, h' are negative. The series in (11.7) converges like Σ2^{−|h−h'|/4}. Q is the adjoint of an operator in l^1(J;L^1/H^1_0), and (Q²f)^(n) = E(n)²f̂(n) = (Qf)^(n).

**Step 3.** Each s lies in at most three of the enlarged intervals; Σ_{h'}v_{h'}(n) ≤ 2/(1−2^{−1/2}) = 6.83; 21 = 3·7. For 2^s ≤ n < 2^{s+1} only w_s(n) and w_{s+1}(n) can be ≠ 0; so at most m_h+1 values of s occur for one row. 2^{−h/2}m_h ≤ 2^{−h/4} for h ≥ 0. r_i(0) = 0, so nothing is lost by the blocks.

**Step 4.** With q = exp(−2^{−h−1}t): g = 2^{−h}(q²−q/2) changes its sign only at q = ½, |g| ≤ 2^{−h}·½, and the two integrals are ±1/4. Mean and variance of Y are right (d' ≤ d/2 because P_a ≥ 2); y(t_0−1)−y(t_0+1) = (d−d')e^{−t_0}(e−1/e). The estimate for (π_h−π_{h+1})(B) uses g ≥ 0 on [t_0−1,t_0], −2^{−h−1} on [t_0,t_0+1] and η/4 beyond. (For η > 1 the inequality is true too, because the integral over [0,t_0−1] is ≥ 0; for d ≥ 8e^{2t_0} we have η ≤ 1/8.) The factor 2 comes from the total mass 0. Dyadic pieces: for s_1 < s < s_2 the support of w_s lies in [2^{s_1},2^{s_2}], so ν_{ii}∗W_s = κ_L∗W_s; w_s = Δ(·−2H)+½Δ(·−3H) is right on all three pieces of (H,4H); ‖W''‖\_1 ≤ 3N/2^s ≤ 1/6; α_i(s) ≥ ¼(1−1/3) = 1/6. There are m_L−2 such s, and m_L → ∞.

**Step 5 (second reader).** N exists because N_L ≤ 2^{s_1}. All frequencies lN+r with 1 ≤ l ≤ K, |r| ≤ R lie in [2^{s_1},2^{s_2}], where w_σ = w̃_σ = 1. ba(z^l) = γz^l because F·(κ∗Φ) has degree < N. γ = ∫(F∗F∗Ψ)(x̄)dκ(x), as F is even; γ ≥ ½‖κ‖ ≥ 1/8. The constant 8C_1 does not depend on K.

**Remark (second reader).** τ ≤ πkN2^{−s_2} = 64πk³2^{−(m_L−1)} ≤ π/(64k); τ' ≤ (1+π²/3)(2/π)2^{s_1}ρ ≤ 3·2^{s_1}ρ = 3/(64k); both are ≤ 1/(16k). The second sum in (10.1) is ≤ 2·(1/(8k)) ≤ 1/k, the first one ≥ ¼(1−3/16) > 1/8.

**Section 10 (second reader).** The Lipschitz constant 4N/k is right, because the terms have disjoint supports and one leaves one support before entering the next one; min(2,a) ≤ (2a)^{1/2}; M ≥ N/2 gives (10.2), and M−1 < N/2 gives the degree. All frequencies of f_j are > 0. k ≥ 20 is used in k^{1/2}+1/k ≤ k/4. In (10.3) the three parts give C·C_0Kk^{−1/2}, 1/k and C·C_0k^{−1/2}. The tail of the sum over ω^N = z is ≤ 4π²k^{−1/2}. κ may depend on k; ‖a‖‖κ^{−1}b‖ ≤ C/c. Small N (k/N ≥ π) and infinitely many non-empty A_j do no harm.

**Section 12.** See Section 3, (c) to (g).

## 5. Second derivations

### 5.1 (12.3)

Let 𝔅 be the algebra of the convolution operators in L_s, and 𝔐 the unital Banach algebra of the J'×J'-matrices over 𝔅 with the norm of the row sums. Let r = G−G², 4‖r‖ < 1, and let ‖Ĝ(n)‖ ≤ ½ for all n ∈ I_s. Let c_k ≥ 0 be the Catalan numbers and H = Σ_{k≥0}c_kr^{k+1}. The function y(x) = Σc_kx^{k+1} = ½(1−(1−4x)^{1/2}) satisfies y = x+y². So

H = r+H², ‖H‖ ≤ y(‖r‖) < ½ and ‖H‖ ≤ 2‖r‖.

G commutes with r, hence with H, and (G−H)(1−G−H) = (G−G²)−(H−H²) = r−r = 0. At n ∈ I_s this gives (Ĝ(n)−Ĥ(n))(1−Ĝ(n)−Ĥ(n)) = 0, and ‖Ĝ(n)+Ĥ(n)‖ < ½+½ = 1. So the second factor is invertible and Ĝ(n) = Ĥ(n). As this holds for all n ∈ I_s, G = H and ‖G‖ ≤ 2‖r‖. ∎ (No branch has to be chosen, and ½ replaces 1/8.)

*A third derivation, from the known lemma.* Let b_k = (2k)!/(k!)². By [Daws–Horváth, Proposition 2.6] the element p = ½+(G−½)Σ_{k≥0}b_kr^k of 𝔐 is idempotent. If ‖Ĝ(n)‖ ≤ 1/8, the proof of this proposition, applied to the matrix Ĝ(n), gives ‖p̂(n)−Ĝ(n)‖ ≤ (5/8)((1−9/16)^{−1/2}−1) < 0.33. So the idempotent matrix p̂(n) has norm < 1 and is 0. Hence p = 0, i.e. 1−2G is the inverse of Σ_{k≥0}b_kr^k = (1−4r)^{−1/2}. This is the identity in the text.

### 5.2 Proposition 16, a direct proof

It uses no subsequence, no limit algebra, no Fatou, not (12.1), and no contradiction. As in the text let E(n)\_{ij} → 0 for all i, j ∈ J. *Claim: α_i(s) → 0 for i ∈ J_1.* Then (b) holds.

*Choices.* Let ε ∈ (0,1) and q ≥ 1. Choose finite sets J_1 = Λ_0 ⊂ Λ_1 ⊂ … ⊂ Λ_q ⊂ J with

(1) Σ_{j∉Λ_{p+1}}‖ν_{ij}‖ ≤ ε for i ∈ Λ_p, 0 ≤ p < q,

and let Λ'\_p = Λ_p∖J_1. By the hypothesis and (12.2) there is s_0 with

(2) Σ_{j∈J}|ν_{ij}|\_s ≤ α_i(s−1)+α_i(s)+α_i(s+1) ≤ ½ for all i ∈ Λ'\_q and s ≥ s_0,

because Λ'\_q is finite. Fix s ≥ s_0. Let P_{ij} be the operator f ↦ ν_{ij}∗f in L_s, an element of 𝔅, and let x_i = (P_{ij})\_{j∈J} ∈ l^1(J;𝔅), with the norm Σ_j|ν_{ij}|\_s ≤ C. E(n)² = E(n) for n ∈ I_s means x_i = Σ_{l∈J}P_{il}x_l.

*Elimination of the rows outside of J_1.* Let H^{(q)} = 0 and, for p = q−1,…,1, l ∈ Λ'\_p, j ∈ J_1,

H^{(p)}\_{lj} = P_{lj}+Σ_{l'∈Λ'\_{p+1}}P_{ll'}H^{(p+1)}\_{l'j}.

By (2) and induction Σ_{j∈J_1}‖H^{(p)}\_{lj}‖ ≤ ½. Let e_p = max_{l∈Λ'\_p}‖x_l−Σ_{j∈J_1}H^{(p)}\_{lj}x_j‖. Then e_q ≤ ½ by (2). For p < q we split x_l = Σ_kP_{lk}x_k into the parts k ∈ J_1, k ∈ Λ'\_{p+1} and k ∉ Λ_{p+1}; the last part is ≤ εC by (1), and so e_p ≤ ½e_{p+1}+εC. Hence e_1 ≤ 2^{−q}+2εC.

*The matrix on J_1.* For i, j ∈ J_1 let G_{ij} = P_{ij}+Σ_{l∈Λ'\_1}P_{il}H^{(1)}\_{lj}. In the same way

(3) ‖x_i−Σ_{j∈J_1}G_{ij}x_j‖ ≤ C·e_1+εC ≤ ρ := C(2^{−q}+2εC+ε) for i ∈ J_1.

Let d_{ij} = P_{ij}−Σ_{k∈J_1}G_{ik}P_{kj} for i ∈ J_1, j ∈ J; so Σ_{j∈J}‖d_{ij}‖ ≤ ρ by (3). A direct computation gives

(G−G²)\_{ij} = d_{ij}+Σ_{l∈Λ'\_1}d_{il}H^{(1)}\_{lj} (i, j ∈ J_1), hence ‖G−G²‖ ≤ ρ.

*Coefficients.* For n ∈ I_s the evaluation T ↦ T̂(n) is contractive and multiplicative; so Σ_{j∈J_1}|Ĝ(n)\_{ij}| ≤ Σ_{j∈J}|E(n)\_{ij}| = r_i(n). By dominated convergence r_i(n) → 0 for n → ∞, uniformly for i in the finite set J_1.

*End.* Let ε and q be such that 4ρ < 1. For all large s the hypotheses of (12.3) hold, and ‖G‖ ≤ 2ρ. By (3) Σ_j|ν_{ij}|\_s = ‖x_i‖ ≤ ρ+2ρC, and by (12.2) α_i(s) ≤ (3/2)(1+2C)ρ for i ∈ J_1. ρ can be chosen arbitrarily small. ∎

This proof also shows where the hypotheses enter. That J_1 is finite is used in (1), for r_i(n) → 0 uniformly on J_1, and for the step from the claim to (b). For the claim one needs only "α_i(s) < 1/6 for all large s" for each single row outside of J_1; the common bound N is used only for (b).

### 5.3 Step 4: the exact limit 1/2

The example needs only this: *if P_1, P_2, … is a sequence of different primes, then for every h ∈ ℤ the norm ‖π_h−π_{h+1}‖, formed with the first d primes, increases to 1/2 for d → ∞.*

Proof. Let G be the product of the groups T_{P_a}, a ≥ 1, and let p_t^∞ be the product of the measures e^{−t}δ_1+(1−e^{−t})θ_{P_a}. By the strong law of large numbers Λ(x) = lim_dd^{−1}#{a ≤ d : x_a = 1} exists and is e^{−t} for p_t^∞-almost all x, because 1/P_a → 0. So the measures p_t^∞, t > 0, live on the disjoint sets {Λ = e^{−t}}. For g ∈ L^1(0,∞) and μ = ∫g(t)p_t^∞dt this gives μ(Λ ∈ {e^{−t} : t ∈ S}) = ∫\_Sg dt for all Borel sets S; hence ‖μ‖ = ∫|g|dt. The images of μ in the products of the first d groups have norms which increase to ‖μ‖, because the cylinder sets generate the Borel sets. For g(t) = 2^{−h}e^{−2^{−h}t}−2^{−h−1}e^{−2^{−h−1}t} these images are π_h−π_{h+1}, and ∫|g|dt = 1/4+1/4 = 1/2. ∎

So one can take for P_1,…,P_{d_L} the first d_L members of a fixed sequence and d_L so large that ‖κ_L‖ ≥ 1/4. The proof in the text has the advantage that d(h) is explicit and does not depend on the primes.

### 5.4 (12.1)

See Section 3 (c).

### 5.5 Two statements of Example 15 which have two proofs

* *(b) does not hold.* The second half of Step 4 proves it directly. It follows also from Step 5: X ≅ H^∞, and H^∞ is not ≅ l^∞; so (b) does not hold by [R2, Theorem B]. Step 5 uses from Step 4 only ‖κ_L‖ ≥ 1/4.
* *X ≅ H^∞.* Step 5 proves it directly. It follows also from the Remark (X satisfies (w)) and Proposition 14.

## 6. Attempts to break the statements

**Proposition 16.**

* *Rank one, as a model.* For a fixed n let E(n) = a⊗b, J_1 = {0}, and suppose that the rows |a_i|‖b‖\_1, i ∈ Λ∖{0}, are ≤ ½ and Σ_{j∉Λ}|a_0b_j| ≤ ε. From a_0 = a_0Σ_ja_jb_j one gets |a_0|‖b‖\_1(½−|E(n)\_{00}|) ≤ εC. So the row 0 of E(n) is small when E(n)\_{00} → 0. This concerns only the coefficients; the proof in 5.2 is the same computation with operators in L_s in the place of numbers.
* *Rows outside of J_1 which become small later and later.* They are allowed (the "large s" depends on the row), and they do no harm: row i_0 is in l^1, so all but finitely many of them have a total weight ≤ ε in it.
* *A row of J_1 whose large entry moves through the columns:* j(s) → ∞. Then |ν_{i_0j(s)}|\_s ≤ ‖ν_{i_0j(s)}‖ → 0, because the row is absolutely summable.
* *J_1 infinite.* The statement is false (Example 15 with J_1 = J). *E(n)\_{ij} not tending to 0:* (b) can fail with J_1 = J = {1} (X = H^∞, E(n) = 1, α(s) ≥ 1 for all s), and then (i) holds. So both alternatives are needed.
* *J finite, J_1 = J:* the proposition reduces to [R2, Theorem A and Theorem B] and is consistent with [R2, Corollary 4].

**(12.3).** Without the condition on the coefficients it is false: for the Haar measure of the group T_M, M ≤ 2^s, as an operator in L_s, r = 0 and ‖G‖ = 1. With the condition (in the form ‖Ĝ(n)‖ ≤ ½) a G of norm 1 must have 4‖r‖ ≥ 1; for the measures κ_h/‖κ_h‖, h = 1,…,5, κ_h = π_h−π_{h+1} on T_{210}, whose coefficients are ≤ 0.49, I find ‖r‖ between 0.51 and 0.53 (norms in M(T); by the argument of Step 4 they are the limits of the norms |·|\_s for s → ∞).

**Proposition 17.** Example 15 shows that "blocks of bounded size" cannot be replaced by "blocks" (there J is the union of the infinite blocks L = 4,5,…), nor by "at most p entries in each row" (F7).

**Example 15.** Truncation of the h-sum destroys the idempotence only by the factor S_{−H}−S_{H+1}, as it should (exact computation). The estimate (11.7) would be lost for m_h = 2^{⌊h/2⌋}, and Step 3 needs only m_h ≤ 2^{h/2}; the choice ⌊h/4⌋ is compatible with both. *A single L:* let N = N_L be fixed and θ = θ_N. As (δ_1−π_h)∗θ = 0, we have ε_{hh'} = 2^{(h'−h)/2}(δ_1−π_h)∗(π_{h'+1}−θ) = 2^{(h−h')/2−1}(π_h−θ)∗(δ_1−π_{h'+1}), and ‖π_h−θ‖ ≤ C(N)2^{−h}. So the sums on the left of (11.7) tend to 0 for h → ∞, and for bounded h each row has a bounded number of dyadic pieces. Hence the summand X_L satisfies (b), and X_L ≅ l^∞. The l^∞-sum X of these spaces does not satisfy (b), and X ≅ H^∞. There is no contradiction, because the bound N in (b) tends to ∞ with L, as the text says.

*Consistency with [R2].* [R2] proves "(i) or (b)" for several classes; so Example 15 must not belong to them. It does not. *Theorem D:* let i = (L,L,σ), L ≥ 8, and s_1 < s < s_2. On [2^s,2^{s+1}] the entry E(n)\_{ii} is κ̂_L(n), which is N_L-periodic and not constant; so its second differences are not all 0, and the sum in [R2, (6.1)] is ≥ c·4^s, where c > 0 depends only on L, for all s with 2^s ≥ N_L. As s_1 can be arbitrarily large, (6.1) does not hold. *Theorem E:* by Step 3 a set F of at most p rows satisfies max_{i∈F}r_i(n) ≥ c_0 for some n in at most 42p/c_0 dyadic blocks. But if F contains a row (L,h,σ) with m_h ≥ 42p/c_0+3, this row is ≠ 0 at some n in more than 42p/c_0 blocks (each block with at least two elements contains an n which is not divisible by N_L). So [R2, (7.1)] does not hold for any covering, and Corollary 12 does not apply. Corollaries 4 and 13 do not apply: if N_L does not divide n, the L-th part of ran E(n) is spanned by one vector, and this vector has infinitely many coordinates ≠ 0; so X is not an l^∞-sum over finite blocks of J. The conditions which [R2] gives for the remaining case are satisfied: E(n)\_{ij} = 0 for all large n (for fixed i), and Σ_sM_i(s) ≤ 42.

**Proposition 14.** "For every k" cannot be weakened to a fixed k, even with a fixed c: by the proof of the Remark the space X_L ≅ l^∞ just considered satisfies (10.1) with c = 1/8 for every k with 2^{12}k⁴ ≤ 2^{m_L−1}. (w) excludes (b), in agreement with [R2, Theorem B].

## 7. Numerical checks (no proof)

The programs and outputs are in `checks/rotation-invariant-3-2/`.

* `ex15_exact.py` (rational arithmetic, N = 30): partition of unity and V̂_s for n < 1100; both expressions in (11.1); E(n)² = (S_{−H}−S_{H+1})(n)E(n) for the truncation |h| ≤ H = 24; the largest deviation of the factor from 1 is 1.9·10^{−7}.
* `ex15_norms.py`: ‖ε_{hh'}‖ is at most 0.97, 0.995, 0.9991, 0.9994 times the bound (11.2) for N = 30, 210, 2310, 30030. max_h‖π_h−π_{h+1}‖ = 0.313, 0.356, 0.387, 0.401 for these N.
* `ex15_rows.py` (N = 30): true row sums in (11.7) between 0.4 and 13.7; r_i(n) ≤ 0.44 times the bound in Step 3; max_iΣ_sM_i(s) = 9.3 (bound 42). Dyadic pieces for h = 0, s = 12: ‖κ∗W_s‖\_1 = 0.3074, ‖κ‖‖W_s‖\_1 = 0.3079, lower bound of the text 0.2952.
* `step4.py`, `limit_half.py`: the integrals of g; the law of Y; for the first 14 primes ‖π_h−π_{h+1}‖ = 0.460, 0.465, 0.428, 0.324 for h = −1, 0, 1, 2, for 14 primes from 1117 on 0.467, 0.476, 0.466, 0.416. For h = 4 and large primes the law of Y gives lower bounds 0.156, 0.251, 0.328, 0.429, 0.4998 for d = 10, 10², 10³, 10⁵, 10^{10}. This agrees with the limit 1/2 in 5.3.
* `sec12.py` (the algebra M(T_{210}) takes the place of the convolution operators in L_s): (12.1) for 200 random idempotents (errors ≤ 10^{−15}); (12.3) for 3340 random G: ‖G‖ ≤ 0.57·2‖r‖, and the Catalan series gives G. The proof in 5.2 on 1672 random systems with C up to 5.2 and rows outside of J_1 up to ½: all inequalities hold. `lift.py`: the third derivation in 5.1. `single_L.py`: the bound for the rows of X_L in Section 6 for N = 30 and 210; it decreases like 2^{−h/4}.
* `w_remark.py`: the two sums in the Remark for N_L = 30, k = 1, 2, 3; the operators a, b in the proof of Proposition 14 for a purely atomic row: the largest sum over q of the absolute values of the q-th coefficients of ba(z^l)−κz^l, l ≤ K, is 0.155, 0.043, 0.011, 0.003 for K = 3 and k = 20, 80, 320, 1280.
* `consistency_R2.py` (N = 30): for h = 8 a lower bound for the sum in [R2, (6.1)] grows by a factor of about 4 from block to block, up to 1.2·10⁵ for s = 13; for h = 0, 8, 16, 24 the numbers r_i(n) are, up to a factor in [1,3], about 1.5, 0.15, 10^{−2}, 6·10^{−4}, wherever they are not 0 and w_σ(n) = 1.
* The sheet was compiled with the insertions (F2).

## 8. Literature read for this audit

* A. Acuaviva, *On complemented subspaces of L_1[0,1]*, arXiv:2609.17283v1 (15 September 2026), pp. 4–9.
* J. K. Baksalary, O. M. Baksalary, T. Szulc, *Properties of Schur complements in partitioned idempotent matrices*, Linear Algebra Appl. 379 (2004), 303–318: Introduction and Theorem 2.1 with its proof (full text without page numbers).
* M. Daws, B. Horváth, *Ring-theoretic (in)finiteness in reduced products of Banach algebras*, arXiv:1912.07108v2 (23 June 2020): p. 2 and Proposition 2.6 with its proof. The journal reference is quoted from arXiv.
* D. A. Levin, Y. Peres, with contributions by E. L. Wilmer, *Markov Chains and Mixing Times*, 2nd ed., authors' online copy: Section 7.3 (pp. 92–96) and parts of Chapter 18 (p. 261 and pp. 265–266).

I made no systematic search for Propositions 14, 16, 17 and Example 15. I know no place where they are stated.

## 9. Limits

The statements quoted from [R2], [R] and [I] were compared with their texts, but their proofs were not checked again here. The proofs in Section 5 were written by me and have been read by nobody else. This report was not written by a human.
