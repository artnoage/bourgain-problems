*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the text; it had audited Sections 1 to 4 and 7 of the second part before (`AUDIT-ROTATION-INVARIANT-SUBSPACES-2-1.md`). No human has checked it. The object is the audited version of `NOTE-ROTATION-INVARIANT-SUBSPACES-3.md`, the introduction and Sections 10 and 11 (Proposition 14 and Example 15) line by line, and Section 12 as a second reader. Its findings F1 to F4 are carried out in the published version and on the sheet of the problem, some of them in other words; for F5 the letters are not changed, but their meanings are explained. The second proofs in Section 3 are not printed there; the note refers to them, and they were not audited. The programs are in `checks/rotation-invariant-3-1/`. sha256 of the original report: 158e3e3888332162756314bf9995f65ba82902a19e5b34e651661c1f55714429.*

# Audit of `NOTE-ROTATION-INVARIANT-SUBSPACES-3.md` (auditor 1 of 2)

The auditor is an AI agent. My part: introduction, Sections 10 and 11 line by line, Section 12 as second reader. I read the whole text, including Section 13 and the text for the sheet of the problem.

**Object** (the audited versions). `NOTE-ROTATION-INVARIANT-SUBSPACES-3.md` (30193 bytes, sha256 e667d2dcbebc91e948d4eee820330239b5b032e41e94a73d3930965008484c4e) and the text for the sheet of the problem (1177 bytes, sha256 049083e2ebb63707890ab750d9c23140f7b825e3af5e99f85a2e49bc73bbabb2). The sheet of the problem and [I], [R], [R2] were used in their published versions. [I], [R], [R2] as in the note.

## 0. Result

**The part as a whole: VALID.** I found no error and no gap in the introduction, in Sections 10 and 11 and in Section 12. No statement and no proof has to be changed. One thing outside my part has to be corrected before it is used: the second replacement in the text for the sheet does not fit the sheet as it is now (F1). The other findings are optional.

| Statement | Verdict |
|---|---|
| Introduction: (i), (b), weights, the four quoted facts, "What is proved", "What stays open" | VALID |
| Condition (w); "an atom gives (w) and (i)"; the remark on the choice of the ν_ij | VALID |
| Proposition 14 | VALID |
| Example 15, Step 1: p_t, π_h, (11.1)–(11.3) | VALID |
| Example 15, Step 2: (11.4)–(11.7), Q is a w\*-continuous projection, the direct sum over L | VALID |
| Example 15, Step 3: (i) does not hold | VALID |
| Example 15, Step 4: ‖π_h−π_{h+1}‖ ≥ 1/4 for d ≥ d(h); (b) does not hold | VALID |
| Example 15, Step 5: X ≅ H^∞ | VALID |
| Remark after Step 5: (w) with c = 1/8 | VALID |
| (12.1), (12.2), (12.3), Proposition 16, Proposition 17 (second reader) | VALID |
| Section 13 (read) | correct; one optional reference (F3) |
| Text for the sheet (read; part of auditor 2) | VALID WITH MINOR FIXES (F1) |

I also give a second, shorter proof of Proposition 14 (Section 3.1) and a second derivation of "(i) and (b) both fail in the example" (Section 3.2). Both agree with the note.

## 1. Findings

**F1 (text for the sheet; small, but necessary).** The text to be replaced in B, `\texttt{2.md}, all in the folder`, does not occur in the published sheet. There it reads `\texttt{2.md} (the fourth note), all in the folder`. Corrected:

Old:

```latex
\texttt{2.md} (the fourth note), all in the folder
```

New:

```latex
\texttt{2.md} (the fourth note; for the converse see \texttt{\dots-}\allowbreak\texttt{SUBSPACES-}\allowbreak\texttt{3.md}), all in the folder
```

I tested A and this form of B in a private copy of the present sheet: 6 pages, no error, no overfull box, item (14) has 7 printed lines. The replacement A fits (its old text occurs exactly once). Three details in the same text:
- The words in which it refers to the insertions for the fourth note are out of date, because those insertions are published.
- The new sentence needs Step 3 only up to the inequality Σ_sM_i(s) ≤ 42 (so the number in question is ≤ 42/c), and Step 5 for X ≅ H^∞. It does not need Corollary 6 of [R2].
- The sheet lists the audits of every note; a sentence for the audits of this note is still missing.

The sentence itself is correct. It does not depend on the choice of the projection, because r_i(n) changes at most by a constant factor [R2, Section 8].

**F2 (Step 3; optional).** Of [R2, Corollary 6] only (γ) ⟹ (α) is used. This is the elementary implication: a progression as in (i) meets more than log_2k−1 dyadic blocks. It is worth saying so, because then the failure of (i) does not depend on Theorem C of [R2] and on the theorems of probability theory used there. Suggested addition at the end of Step 3: "(Only the elementary implication (γ) ⟹ (α) of this corollary is used.)"

**F3 (Section 13; optional credit).** For the cut-off phenomenon on products there is an open source which is close to Step 4: B. Ycart, *Cutoff for samples of Markov chains*, ESAIM: Probability and Statistics 3 (1999), 89–106. Proposition 3.5, p. 100: for n > n_0(c) independent copies of a reversible continuous-time chain on a finite set the total variation distance from the limit is > 1−4exp(−ae^c) for all times < (log n−c)/(2(1−α')). Here 1−α' is the spectral gap of one copy, and a > 0 depends on the chain and on the starting point (for which a condition w'(i) > 0 is assumed). I read pp. 89–93 and the statements on pp. 99–101, not the whole paper. The groups T_{P_a} are not copies of each other, so the note's own proof is needed.

**F4 (Section 10; optional).** The proof in Section 3.1 below is shorter than the one in the note. It does not need the functions c_j, the substitution f(ζ^Nc_j(ζ)) and the modulus of continuity, and its error is O(K/k) in place of O(Kk^{−1/2}).

**F5 (letters; optional).** κ is a number in Section 10 and a measure in Section 11. N is a bound in (b) and in Propositions 16 and 17, a frequency in (w) and Step 5, and the order of the group in Steps 1 to 4. C_2 has two values in the proof of Proposition 14 (take the larger one). I found no place where this leads to an error.

## 2. The main points

**(a) Introduction.**
- (i) and (b) are word for word the conditions of [R2, Section 2] and [R2, Theorem B (b)]: same weights w_s, same number 1/6, same "at most N of the numbers α_i(s), s ≥ 0". Σ_sw_s = 1 on the integers ≥ 0, w_rw_s = 0 for |r−s| ≥ 2 and ‖W_s‖\_1 ≤ 3/2 are right, also for s = 0 and s = 1.
- The first term of the progression in (i) is n'+N < 2N; so "less than twice the difference" is right.
- The quoted facts are in the sources in this form: [R2, Proposition 2], [R2, Theorem A], [R2, Theorem B, (a) ⟺ (b)], [R2, Corollary 6, (α) ⟺ (γ)]. The reduction to the Z_K is [R2, end of Section 1], with [I, Section 0], [I, Theorem 1] and [R, Proposition 1.1]. "Factor uniformly" is defined in [I, Section 0] with the same ‖ba−ι_K‖ ≤ ε, so nothing has to be added.
- (i) and (b) depend only on X. For (i) this is E(n) = E'(n)E(n), for (b) it is Theorem B. The kernels W_s have no negative frequencies, so the choice of the ν_ij does not matter either.
- All "if and only if" are right.

**(b) Condition (w).**
- The order of the quantifiers (c first, then for every k some i, N, A_j) is what the proof needs.
- *Atom.* Let c = |ν_ij({y})|/2 and let N be so large that |ν_ij|(B(y,k/N)∖{y}) ≤ min(c,1/k). Then κ ≥ 2c−c = c, and the second sum is ≤ 1/k. c does not depend on k.
- *Atom gives (i).* M^{−1}Σ_{n≤M}(x̄y)^n → 1_{x=y} boundedly, so the means tend to ν_ij({y}) ≠ 0. Hence E(n)\_ij does not tend to 0, and [R2, Theorem A] applies.
- *Choice of the measures.* The proof of Proposition 14 uses only (Qf)\_i = Σ_jν_ij∗f_j and sup_iΣ_j‖ν_ij‖ < ∞. So one good choice is enough, as the note says.

**(c) Proposition 14.** Every line is right.
- *Functions G_j^0, c_j^0.* The supports lie in the open arcs of radius k/(2N) and k/N around ȳ. A sum of terms with disjoint supports which are Lipschitz with the constant 4N/k has this constant too (go along the shorter arc). min(2,t) ≤ (2t)^{1/2}.
- *Degrees.* F_M has the degree M−1 < N/2, also for N = 1 (M = 1, F_1 = 1) and N = 2 (M = 1). With M ≥ N/2 one gets (10.2).
- *f_j.* The l-th term has frequencies ≥ lN−(l+1)(M−1) > (l−1)N/2 ≥ 0. As |ζ^Nc_j(ζ)| ≤ 1, the maximum principle gives |f_j| ≤ ‖f‖ on T. So (f_j) is in the domain of Q, and f_j = 0 if A_j = ∅.
- *b.* It is defined on all of H^∞(D;l^∞). For l < 0 we have lN−r ≤ −1. The coefficient l = 0 need not vanish, and this is not used. ‖b‖ ≤ 1 because F_N ≥ 0 and N^{−1}Σ_{ω^N=z}F_N(ω) = 1.
- *(10.3).* Case (1) needs k^{1/2}+1/k ≤ k/4, which holds for k ≥ 17. Case (3) needs k ≥ 4. In case (1) both points at which f is compared lie in the closed disc, so |f'| ≤ K can be used. If k/N ≥ π, everything remains true with empty cases.
- *Sum over the roots.* On each side the p-th point has |t| ≥ (k^{1/2}+p)/N, and Σ_{p≥0}(a+p)^{−2} ≤ 2/a for a ≥ 1.
- *Constants.* They depend on C only, apart from the factor Kk^{−1/2}. As c ≤ κ ≤ C, the division by κ costs the factor 1/c. For fixed K let k → ∞.

**(d) Example 15, Steps 1 and 2.**
- p_t is a convolution product and π_h an average of probability measures. The coefficients S_h(n), both forms in (11.1), (11.2) and u_hv_h = S_h−S_{h+1} are right. (11.3) is a telescoping sum.
- V_s: the coefficients are 1 for |n| ≤ 2^s and 2−2^{−s}|n| up to 2^{s+1}; so V̂_s = w_0+…+w_s on n ≥ 0. The cases s_1 = 0, 1 in ω̃_σ are right with V_{−1} = V_{−2} = 0. (11.4) and (11.5) follow.
- For fixed L: if N divides n, then E(n) = 0. Otherwise E(n) has rank one, and its trace Σ_hu_hv_hΣ_σw_σw̃_σ is 1; all terms are ≥ 0, so there is no question of convergence. Hence E(n)² = E(n) in both cases.
- *Count of the σ'.* If w_σ(n)w̃_{σ'}(n) ≠ 0, there are s ∈ σ and s' with |s−s'| ≤ 1 and s' at a distance ≤ 1 from σ'. An interval of m_h+4 integers meets at most (m_h+4)/m_{h'}+2 blocks. m_h/m_{h'} ≤ 2·2^{|h−h'|/4} because of the two integer parts. So (11.7) holds with an absolute C_1 (the bound in the note gives C_1 ≈ 9170).
- *Direct sum.* The rows of different L do not interact, and the bound does not depend on d and the primes. J is countable. Q is w\*-continuous by dominated convergence, commutes with the rotations, and Q² = Q on the w\*-dense span of the z^nv. X ≠ {0}, because E(1) ≠ 0.

**(e) Step 3.** At most three of the enlarged intervals contain a given s (at most two, if the blocks have a length ≥ 2). Σ_{h'}v_{h'}(n) ≤ 2/(1−2^{−1/2}) < 7. The number of the s for which w_σ does not vanish on [2^s,2^{s+1}) is at most m_h+1. As 2^{−h/2}m_h ≤ 1 for h ≥ 0, the bound 42 is right, uniformly in L, h, σ. The hypotheses of [R2, Corollary 6] hold; see also F2.

**(f) Step 4.**
- g = 2^{−h}(q²−q/2) with q = exp(−2^{−h−1}t); it changes its sign at q = 1/2, |g| ≤ 2^{−h−1}, and both parts have the integral 1/4.
- As the primes are different, p_t is a product measure. The mean and the variance of Y are right, and d' ≤ d/2. The difference of the means at t_0−1 and t_0+1 is ≥ (d/2)e^{−t_0}(e−1/e) ≥ de^{−t_0}. Chebyshev gives η = e^{2t_0}/d.
- The four parts of the integral over [0,t_0−1], [t_0−1,t_0], [t_0,t_0+1], [t_0+1,∞) give the stated lower bound. The first step is also right for η > 1, because then its right side is ≤ 0. For h ≥ 4 and d ≥ 8e^{2t_0} the result is ≥ 1/2−1/8−1/8. This d(h) does not depend on the primes.
- *(b).* For s_1 < s < s_2 the support of w_s lies in [2^{s_1},2^{s_2}], so ν_ii∗W_s = κ_L∗W_s. The translates xU are disjoint. ‖W''‖\_1 ≤ 3N·2^{−s} ≤ 1/6, and α_i(s) ≥ (1/4)(1−1/3) = 1/6. This is the number in (b), and (b) has "≥ 1/6". (As s ≥ s_1+1, one even gets 5/24.) m_L−2 → ∞.

**(g) Step 5 and the remark.**
- A multiple N of N_L exists in [2^{s_1+1},2^{s_1+2}], because this interval has the length 2^{s_1+1} ≥ N_L. The chain 2^{s_1} ≤ N/2 ≤ lN+r ≤ 2^{s_2} is right. F is even, so γ = ∫(F∗F∗Ψ)(x̄)dκ(x) ≥ ½‖κ‖ ≥ 1/8.
- *Remark.* 2F_{2^{s+1}} and F_{2^s} are both ≤ min(2^{s+2},π²/(2^st²)). τ ≤ 64πk³2^{−(m_L−1)} ≤ π/(64k) < 1/(16k). On the arcs with p ≠ 0 the bound 2^{s_1+1}/p² uses N_L ≤ 2^{s_1}. τ' ≤ (ρ/π)2^{s_1+1}(1+π²/3) < 2.74·2^{s_1}ρ ≤ 3/(64k). So the second sum is ≤ 2·(1/(8k)) ≤ 1/k and the first one is ≥ (1/4)(13/16) > 1/8.

**General points.** No constant is used before it is chosen. The orders of the choices are:
- Proposition 14: K, then k, then i, N, A_j (from (w)), then M.
- Example 15: L, then d_L = d(L), then the primes; C_1 is absolute. For the failure of (b): L, then σ.
- Step 5: K, then L, then Ψ, F, R, then σ, then N.
- Remark: k, then L, then σ, then N and A_i.

I found no hidden assumption and no sentence which is stronger than what is proved.

## 3. Second derivations

### 3.1. A second proof of Proposition 14 (partition of unity)

Let k ≥ 8, i, N, A_j, g_{jy}, M, F_M and b be as in the note. For y ∈ A_j let I_y = B(ȳ,k/(2N)) and u_{jy} = F_M∗1_{I_y}. The arcs I_y, y ∈ A_j, are disjoint. So u_{jy} ≥ 0, Σ_{y∈A_j}u_{jy} ≤ 1, and the degree of u_{jy} is < N/2. For f ∈ Z_K let

f_j(ζ) = Σ_{y∈A_j}g_{jy}u_{jy}(ζ)f(y^Nζ^N), a(f) = Q((f_j)\_j).

The frequencies are > N/2, and |f_j| ≤ Σ_yu_{jy}‖f‖ ≤ ‖f‖. So a : Z_K → X and ‖a‖ ≤ C.

The mass of F_M outside of B(1,r) is ≤ π/(Mr); for r = k/(4N) this is ≤ 8π/k. Let ‖f‖ = 1, let h be the i-th coordinate of a(f), and let d(ζ,1) ≤ k/(8N).

1. Let x ∈ B(y,1/(kN)), y ∈ A_j. Then d(ζx̄,ȳ) ≤ k/(4N), so 1−u_{jy}(ζx̄) ≤ 8π/k, and the other u_{jy'}(ζx̄) have a sum ≤ 8π/k. Hence |f_j(ζx̄)−g_{jy}f((yx̄)^Nζ^N)| ≤ 16π/k. By Bernstein's inequality f((yx̄)^Nζ^N) differs from f(ζ^N) by at most K/k.
2. The annuli contribute at most 1/k, by (10.1).
3. If x is in none of the arcs B(y,k/N), then d(ζx̄,ȳ) > 7k/(8N) for all y ∈ A_j. So the distance of ζx̄ from every I_y is ≥ k/(4N), and |f_j(ζx̄)| ≤ 8π/k.

So |h(ζ)−κf(ζ^N)| ≤ (C(24π+K)+1)/k for d(ζ,1) ≤ k/(8N). For the other ζ the difference is ≤ 2C, and the part of N^{−1}Σ_{ω^N=z}F_N(ω) with |t| > k/(8N) is ≤ 2π²Σ_{p≥0}(k/8+p)^{−2} ≤ 32π²/k. Together ‖ba−κι_K‖ ≤ C_2K/k, and the end of the proof is as in the note. ∎

### 3.2. (i) and (b) both fail in the example: a second derivation, without the explicit constants of Step 4

**The norm of π_h−π_{h+1}.** *For every h ∈ ℤ the norm ‖π_h−π_{h+1}‖ is ≤ 1/2, and it tends to 1/2 for d → ∞, uniformly in the choice of the d different primes.* "≤" is ∫|g|dt = 1/2. For the lower bound consider Y/d. Under p_t it has the mean e^{−t}+(1−e^{−t})d'/d and a variance ≤ 1/(4d). As the primes are different, d' ≤ Σ_{a≤d}1/(a+1) ≤ ln(d+1). So for φ ∈ C[0,1] we have ∫φ(Y/d)dp_t → φ(e^{−t}), uniformly in t and in the primes (Chebyshev and the modulus of continuity of φ). Hence

∫φ(Y/d)d(π_h−π_{h+1}) → ∫\_0^∞g(t)φ(e^{−t})dt.

Choose φ with |φ| ≤ 1 which is 1 for u ≥ e^{−t_0}+δ and −1 for u ≤ e^{−t_0}−δ; for δ → 0 the right side tends to ∫|g|dt = 1/2. ∎

**(b) fails.** Let κ_L = π_{L,L}−π_{L,L+1} have a norm ≥ 1/4. For fixed L and s → ∞ the kernels W_s concentrate at the point 1, i.e. ∫\_{|t|≥δ}|W_s|dm → 0 for every δ > 0. As κ_L has finitely many atoms and ‖W_s‖\_1 ≥ 1, liminf_s‖κ_L∗W_s‖\_1 ≥ ‖κ_L‖ ≥ 1/4. So there is s(L) with ‖κ_L∗W_s‖\_1 ≥ 1/6 for s ≥ s(L). For σ ∈ 𝒫_L with min σ ≥ s(L) the row (L,L,σ) has at least m_L−2 numbers α_i(s) ≥ 1/6.

**(b) fails, another way.** Step 5 uses only ‖κ_L‖ ≥ 1/4 and gives X ≅ H^∞. As H^∞ is not isomorphic to l^∞, (b) fails by [R2, Theorem B].

**(i) fails, directly.** Let c > 0. If r_i(n) ≥ c for i = (L,h,σ), then 21·min(1,2^{−h/2}) ≥ c and w_σ(n) ≠ 0. So at most m_h+1 ≤ 1+(21/c)^{1/2} dyadic blocks contain such an n. A progression as in (i) with k terms meets more than log_2k−1 dyadic blocks. So (i) fails for every c. This uses the bound for r_i(n) in Step 3, but no theorem of [R2].

## 4. Attempts to break the statements

* **The place of the absolute value in (10.1) matters, and it is right.** Let X_0 be the range which belongs to E(n)\_{ss'} = w_s(n)w̃_{s'}(n), s, s' ≥ 0. Each row meets at most three blocks, so (b) holds and X_0 ≅ l^∞. With |ν_ij|(B) in the place of |ν_ij(B)| the condition would hold for X_0 (N = 1 and s large: the kernel V_s−V_{s−1} has almost all of its variation in B(1,1/k)), and Proposition 14 would be false. With |ν_ij(B)|, as in the note, the masses cancel, because the kernel has the mean value 0. Without the second inequality in (10.1) the condition would also hold for X_0 (1/(kN) ≈ 2^{−s}; the small arc then has mass ≈ 0.37). So both halves of (10.1) are needed, and the note has the right form.
* **Consistency with [R2, Theorem B].** (w) gives directly, without Proposition 14, that X is not ≅ l^∞. Let Nk^{−1/2} ≤ 2^s ≤ Nk^{1/2}, s ≥ 1. On B(y,k/(2N)) the function ν_ij∗W_s is close to ν_ij(B(y,1/(kN)))W_s(·ȳ) in L^1; the errors (translation by ≤ 1/(kN), annuli, tails of W_s) have a sum ≤ C_3k^{−1/2}, with C_3 depending on C. So α_i(s) ≥ κ−C_3k^{−1/2} for at least ½log_2k−2 numbers s. So (c) in Theorem B fails.
* **Windows at arbitrary places, complex masses.** I tested both proofs of Proposition 14 with windows at random places (no group structure), three complex masses in each small arc, two of which cancel for the most part, and further masses outside of the windows. There were five cases (k from 20 to 80, K = 2 and 5), each with one random f ∈ Z_K, ‖f‖ = 1, and three points z. The largest values of |ba(f)(z)−κf(z)| were 0.012 to 0.037 for the first proof and 0.0065 to 0.019 for the second one. They are below K/k^{1/2} and K/k. This is a test at single points and not an estimate of the operator norm.
* **Each single X_L is ≅ l^∞.** For fixed L we have ‖ε_{hh'}‖ → 0 for h → ∞ with h−h' fixed (the group is finite), so by dominated convergence α_{(h,σ)}(s) < 1/6 for all h ≥ h_0(L), and for h < h_0(L) only m_h+2 blocks matter. So (b) holds for X_L. The example needs the sum over L and does not contradict Theorem B. The rows are neither smooth nor bounded below, so there is no conflict with Theorems D and E of [R2].
* **Numerical checks** (programs and outputs in `checks/rotation-invariant-3-1/`; they are not part of a proof):
  - `exact_example.py`: total mass, positivity and Fourier coefficients of π_h (−3 ≤ h ≤ 4) and (11.1) for six sets of primes, and the telescoping sum behind (11.3) for |h| ≤ 40 and ψ = 1,…,7; all in rational arithmetic.
  - `matrices.py`: (11.4), (11.5) for n < 300 in rational arithmetic; the count of the σ'; for the primes 2, 3, 5, 7 and 71 values of n, in floating-point arithmetic, the trace identity and r_i(n) ≤ 21·min(1,2^{−h/2}) (largest value found: 4.63).
  - `step4_second.py`: the exact formula π_h = Σ_Aβ(|A|)θ_{A^c}, where |A| has the distribution function Π_{j=m+1}^dj/(j+2^{−h}) at m; it agrees with the definition in rational arithmetic. In the limit of large primes (d fixed) and for h = 4 the norm is ≈ 0.386 for d = 10^4 and ≈ 0.4988 for d = 10^9 (floating-point arithmetic); the d(4) ≈ 1.5·10^{20} of the note is on the safe side.
  - `small_primes_limit.py`: for the first d primes and h = 0, 1, 2 the lower bounds from the law of Y increase to 0.4996, 0.4995, 0.4963 at d = 1000.
  - `step4_alpha.py`: ‖W''‖\_1 ≤ 3N·2^{−s} and the lower bound of ‖κ∗W_s‖\_1 in six examples.
  - `remark_w.py`: both sums in (10.1) for the remark (four examples with small groups, k = 1 and 2) and γ in Step 5, computed in two ways (three examples).
  - `section12.py`: (12.1) for 1857 random idempotents, (12.3) for 2529 random matrices.
  - `prop14.py`, `w_variants.py`: see the first and third point.

## 5. Section 12 (second reader)

* *(12.1).* The four block equations and AF = A, B'F = B', F² = F are right; the Neumann series gives (1−D)^{−1}. F = 0 implies A = 0 and B' = 0, then B(1−D) = 0 and D(1−D) = 0, so P = 0.
* *(12.2).* μ∗f = (μ∗W̃_s)∗f for f ∈ L_s, and W_s ∈ L_s with ‖W_s‖\_1 ≤ 3/2.
* *(12.3).* (1−4(z−z²))^{1/2} = 1−2z holds as an identity of formal power series; the condition 4(‖z‖+‖z‖²) < 1 allows the rearrangement, and 4(1/8+1/64) = 9/16. The coefficients of the series are ≤ 0 after the constant term, so 2‖G‖ ≤ 1−(1−4‖r‖)^{1/2} ≤ 4‖r‖.
* *Proposition 16.* Right. The diagonal choice of the subsequence makes ‖π(ν_ij)‖ a limit, which is what Fatou's lemma needs in Σ_jlim ≤ liminfΣ_j ≤ ½. By the absolutely convergent expansion of F the entries of G are finite sums of products, so ĝ_ij(n) → 0. That J_1 is finite is used for ‖Ĝ(n)‖ ≤ 1/8, for the passage from 𝔄 to large t, and for ‖π(G)‖ ≤ 4η|J_1|. P² = P in 𝔄, because the spectra I_s lie in n ≥ 1.
* *Proposition 17.* Right. The entry (G−G²)\_ij is the sum over l ∉ J_m; ‖G−G²‖ ≤ Cδ < 1/20. I_s lies in the union of the blocks s−1 and s, so at most 2·8K indices per row are lost. (3/2)(2C+1)δ = 3/20 < 1/6. All bounds are uniform in m.

## 6. The rest, sources, limits

* *Section 13.* The matrix (e_{hh'}) is the matrix of D_iE_j in [R, Section 2.1] with i = −h, j = −h': 2^{(i−j)/2}(1−s_i)s_{j−1} with s_i = S_{−i} is the first expression in (11.1). The list of what is not settled agrees with the statements.
* *"What stays open".* The note does not claim more than it proves. In particular it does not say that X ≅ H^∞ whenever (b) fails.
* *Read:* the note and the sheet text completely; [R2] completely in the last audit (Sections 1 to 4 and 7 line by line), and now again the changes in the published version and Sections 1, 2, 4, 5 (up to the proof of Corollary 6), 6 and 8; in [I] Section 0 with Theorem 1; in [R] the introduction, Section 0, Proposition 1.1 and Section 2.1; the paper of Ycart as said in F3.
* *Not checked here:* the proofs of the quoted theorems of [I], [R] and [R2] (audited separately), and whether the results are known (no search, except for the source in F3).
* I had no contact with the other auditor and did not look for other reports.
