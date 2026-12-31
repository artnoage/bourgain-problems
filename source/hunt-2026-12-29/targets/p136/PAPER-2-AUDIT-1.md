*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the paper `papers/p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.tex`. It is about the version of the paper before the corrections (sha256 of the .tex `913fdb5680ff57f3...`); line numbers refer to that version. The findings are carried out in the published version. The programs are in `checks/paper-2-audit-1`. No human has checked the paper or this report. sha256 of the original report: `a2059cb4faed5a482b00f30a0497661c36e63ff2c5bf74152157c14b6aa9a803`.*

# First audit of the paper "Almost optimal stability times for the actions of small solutions of perturbed cubic Schrödinger equations on the circle"

Object: `p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.tex`, version v1, 1754 lines, 40 pages, sha256 `913fdb5680ff57f377bf16f89e48836cbfa1129222a384000a58a391da01e488` (as expected). The .tex compiles to the supplied PDF without undefined references or overfull boxes. Line numbers below are lines of this .tex; "(3.6)" etc. are numbers in the PDF.

My part: abstract, Sections 1 to 5, Sections 9.1 to 9.5 with Remark 9.1 and all tables, credits (Section 1.8), bibliography, "Provenance". I read the whole paper eight times. In a secondary pass I also re-derived every estimate of Sections 6 to 8, which are the main task of another agent. I have not read the report of that agent, so the two audits are independent.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

I found no mathematical error and no gap. Theorem 1, Theorem 2 and all corollaries are proved as stated. The fixes are corrections of wording (Section 2); none of them touches a proof. Corrected texts for findings 1 to 4 and for the trivial suggestion 8 were given to the author.

| Statement | Constants depend on | Verdict |
|---|---|---|
| (1.4), the trivial bound | λ, C_0 | VALID |
| Theorem 1(a) | C, ε_0: δ, λ, C_0 | VALID |
| Theorem 1(b) | c, C, ε_0: λ, C_0 | VALID |
| Corollary 1.1 | c, C, ε_0 (and δ in (1)): λ, C_0, K_0 and a, or (a,β), or s | VALID |
| Theorem 2 | F and C_0: λ only; C: K only; ε_0: K, λ | VALID |
| Corollary 2.1 | C, C': s, or (a,β), or a; bound for ε: also λ | VALID |
| Corollary 2.2 | none | VALID |
| Table 1, Sections 1.5 and 1.6 | as in the theorems | VALID |
| Remark 1.1 | none | VALID as a quotation of two results of NOTE-PART-2.md; their proofs are not in the paper and I did not audit them |
| Lemma 2.1 | radius and C: n_0, λ, C_0 | VALID |
| Section 2.4, (2.8) to (2.14) | λ, C_0 | VALID |
| Lemma 3.1 | (i) none; (ii) λ, C_0 | VALID |
| Remark 3.2 | none | VALID |
| Lemma 3.3 | A = 6√5 is absolute | VALID |
| Proposition 3.4 | C_1, C_2, ε_0: λ, C_0; uniform in the solution, L, ρ_0, t | VALID |
| Lemma 4.1 | none (one rank by computer; confirmed over Q by two methods of my own) | VALID |
| Remark 4.2 | none | VALID WITH MINOR FIXES (finding 1) |
| Lemma 4.3 | C_0: λ | VALID |
| Sections 4.3 to 4.5, (4.6) to (4.21) | absolute constants; bound for ε absolute | VALID |
| Lemma 5.1 | c absolute | VALID |
| (5.9) to (5.18), (D1) to (D4) | absolute | VALID |
| Lemmas 6.1, 6.2, 6.3, (6.22) to (6.24) (secondary pass) | c_1, c_2, C_5 absolute | VALID |
| Lemmas 7.1, 7.2, 8.1 (secondary pass) | c_3, C_6 absolute | VALID |
| Propositions 8.2, 8.3 (secondary pass) | absolute | VALID |
| Sections 9.1 to 9.4, (9.1) to (9.5) | C: K; ε_0: K, λ | VALID |
| Remark 9.1 | constant 1/(13C²) with the C of Corollary 2.1 | VALID |
| Section 9.5, Table 3 | none | VALID |
| Sections 1.8 and 1.10, "Provenance" | none | VALID WITH MINOR FIXES (findings 2 to 5) |

No constant is used before it is chosen. The one order that could cause trouble is right: in Theorem 2, F is fixed first and depends only on λ; then the weight, and with it K; then ε_0(K, λ).

## 2. Findings

### Corrections (all minor)

**1. Remark 4.2, line 773: a sentence about the program is not exact.** The text says that `configB.py` "uses only integer arithmetic and the standard library of Python". The program has a last part (its lines 116 to 160) which uses floating point arithmetic and numpy. It runs by default if numpy is installed, and only the argument `fast` skips it. It is not used in the proof. Corrected text:

> The part of the program `configB.py` which is used here needs only integer arithmetic and the standard library of Python. (An optional last part illustrates Lemma 5.1 for small m in floating point arithmetic; it is not used in the proof, and the argument `fast` skips it.) The program is published with the notes to this problem, in the file ...

**2. Section 1.8, line 314: the description of [Hu26] is not complete.** The paragraph is about stability "up to the inverse size of the perturbation, and beyond", and it reports Theorems 2.2 and 6.2 of [Hu26], that is, the times T_0/ε and c ε^(-1) log(1/ε). The strongest result there is missing. Corollary 6.5 (announced in Section 1.2 there under "Polynomial times") gives the same bound ε^(2δ) up to the time ε^(-1-α), 0 < α < min(1/9, 1-4δ), if r_0 ≤ C ε^(1/4) and if a still higher Sobolev norm stays bounded. Add after "... with some b > δ.":

> If a still higher Sobolev norm stays bounded, too, and r_0 ≤ Cε^{1/4}, then the last bound holds even up to the time ε^{-1-α} for 0 < α < min(1/9, 1-4δ) [Hu26, Corollary 6.5].

**3. Section 1.10, line 342: the list of standard facts is not complete.** The proof of Lemma 2.1 uses the Schwarz lemma for analytic maps between Banach spaces (line 441), and the proof of Proposition 3.4 uses analytic maps into ℓ^∞. Add "elementary properties of analytic maps between Banach spaces, among them the lemma of Schwarz".

**4. Section 1.10, line 340: "Sections 3 and 4-9 are independent of each other" is not literally true.** The proof of Corollary 2.2 in Section 9.4 quotes Theorem 1(a). The trivial bound (1.4) would suffice there, as the text in Section 9.4 itself says. Add the exception.

**5. "Provenance", line 1682: has to be updated.** The points listed there "have not been examined after they were written". This is true for v1, but not after the present audits. The list does not contain all passages that are new or rewritten in comparison with the notes: (4.9), Lemma 4.3, Lemma 6.2 with (6.16), Lemma 7.2, the end of Section 8, Remark 9.1 and Table 1 are not named (the word "mainly" covers this). The new sentence depends on the result of the other audit. If that audit finds no gap either, a possible text is:

> ... It differs from the notes mainly in the following points, which were examined afterwards by two further AI agents: ...

### Suggestions (optional, no errors)

**6. Section 1.8, line 316.** Bernier and Camps [BC25, p. 3] write that they expect the preservation of all actions, and the stability of the zero solution, "to be false after some polynomial time scales". This fits Theorem 2 even better than the sentence quoted from p. 4. The first paper quotes it; here it could be repeated.

**7. Section 1.8, line 322 or 324.** The title speaks of "almost optimal stability times", but the papers on the optimality of stability times in fixed finite dimension are not named (only the later [ZZ17], [Zh11], [YL26b]). One sentence would help:

> In fixed finite dimension the optimality of the stability times of quasi-convex systems was studied by Marco and Sauzin (Gevrey systems, Publ. Math. Inst. Hautes Études Sci. 96 (2002), 199-275) and by Lochak and Marco (analytic systems, Cent. Eur. J. Math. 3 (2005), no. 3, 342-397).

I read the abstract and Section 1.1 of the first paper (open at Numdam) and only the abstract of the second one.

**8. Remark 3.2, line 540 (trivial).** For p = 1 the indices -(x-1) and -(p+1) are both -2, so the two sizes 1/x and 1/p which the remark prescribes there contradict each other. "p = 2, 3, ..." is exact. The vector is a sextic also for p = 1, and only large p matter.

## 3. The most delicate points

**(a) Theorem 1.**
- *Lemma 3.1.* Proof correct; 5/18·√(3/4) = 0.2406 > 0.24. I also tested part (i) for all 5,947,018 sextics (up to sign) with modes in [-200, 200].
- *Lemma 3.3.* Proof correct: 1 + 144/d² ≤ 180/d² because d ≤ 6, and d_1⋯d_i ≥ 1 is the root of an integral Gram determinant. A depends on nothing.
- *Proposition 3.4.* The set U is |J - J\*| < 3ρ/2, ‖v‖\_1 < 4. On all of U the denominators satisfy |k·J| ≥ 3ρ and r_k ∈ [4/7, 4], uniformly in k. So I_1 is real analytic on U with |I_1| ≤ C and ‖X_{I_1}‖_1 ≤ C/ρ. The solution stays in U during a step because 1 + 1/4 + 1/2 = 7/4 < 9/4. The constants do not depend on the solution, on L, on ρ_0 or on the number of modes. This was one of the new points; it is right. A second derivation is in Section 4(A).
- *Passage to (1.5) to (1.7).* Exponents correct: 3 from (3.3); 6/7 from B^(5/2) ℓ^(-3) = B^(-1); 1/2 in (1.7) from L^(-5/2)·L³. The continuity argument in Section 3.5 closes (1/8 > 1/9 and 1/2 - 1/18 > 1/9).
- *Does the statement say more than (1.4)?* Yes. (1.5) is better than (1.4) for |t| above about ε^(-3-δ), and better than 5ε² for |t| below about ε^(-4) ℓ³; for (1.6) with 6/7 in place of 3. This is what line 193 says. The gain at the end of the range is the factor ℓ³, or ℓ^(6/7). (Here ℓ = log(1/ε).)

**(b) Section 2.** Divisors are nonzero integers, so |χ_j| ≤ |P_{2j}|. Every step raises the degree by at least 2. The remainder is estimated in H¹ together with its vector field. With n_0 = 4 the scaling gives Z_6 → η², Z_8 → η³, R → η⁴. No small divisor is overlooked. The unbounded part Λ is treated correctly: (2.10) is proved for data in H³ and extended by density, and in (2.11) the factor n² is divided between v_n and the derivative of R.

**(c) Lemma 4.1.** Parts (C1), (C2), (C4) to (C6) and one half of (C3) checked by hand, and again by a program of my own; another one reads (4.1) and Table 2 directly from the .tex. `configB.py` was run and read; it proves what the paper says. My own enumeration (different method, in C) gives 38584 sextics up to sign, and 353 of them in K_0. My own computation of the rank over Q in exact arithmetic, by two methods (fraction-free elimination and rational elimination), gives 69. The modulus 2147483629 is prime.

**(d) Section 4.** F is real, gauge and translation invariant, its coefficients satisfy |f| ≤ C_0^l, and it is not local; the paper says so at five places (abstract, 1.1, 1.6, 1.9, 4.2). I recomputed the coefficient λ²/(2n²) of |w_0|⁴|w_n|². All inequalities in (4.9) and all later comparisons of powers of Γ, ε, μ are right; I repeated about 37 of them with a program for six weights and with the value 1000 for each absolute constant. The list of the active harmonics is complete: a harmonic in K which is not active has at least two modes outside the excited set, by neutrality, and elements of τ_m K_0 inside the set already belong to τ_{m-1} K_0. The change of variables (4.11) has the right sign and the right direction of time; I also integrated the full system with all 367 active harmonics on 86 modes for m = 1 (λ = 1.3 and λ = -0.7), and its actions agree with (4.12) up to 5·10^(-9) while they move by up to 0.76. The truncation is a smooth change of the Hamiltonian outside the region that the orbit visits.

**(e) Section 5.** Lemma 5.1 and (5.6) to (5.8) are correct. The coefficients of 1_odd, n, n² are compared from window to window by (C2), and the three errors grow like (m+1)^(1/2), (m+1)^(3/2), (m+1)^(1/2). A second proof is in Section 4(B). Numerically the smallest eigenvalue on V_2 times (m+1)⁴ stays near 41 for m = 8 to 40, which suggests that the exponent 4 is the true one. (5.10): c(m+1)^(-4) μ/ς ≥ μΓ^98. The identities (5.2), (5.4), (5.5), (5.16) and (D1) to (D4) were verified in exact arithmetic for m = 1, ..., 8.

**(f) Section 9.** By (D3) and ρ_i ≤ 1/6 the actions stay in [0.6, 1.4] J^0, inside the region where the truncation is the identity, for all times of the orbit. So the orbit is an exact solution of (4.12), and not only an approximate one. ρ_N ≥ 1/11 leads to 1/12 and then to 1/13. Time: σ_1 ≤ C 4^m ≤ C ε^(-2) Γ^267, so T ≤ ε^(-4) Γ^268 ≤ ε^(-4) Ω^804. Norm: on the cell C_j we have ω(n) ≤ K 2^((j+1)/4) and |w_n| ≤ 1.2 ε (2^(-j/2) + Ω^(-1)). The exponent (j+1)/4 - j/2 = (1-j)/4 tends to -∞, so the sum in (9.4) converges; the part with Ω^(-1) is paid by ω(n) ≤ Ω/ℓ and m+1 ≤ 2ℓ. So C depends only on K. The weights (9.5) satisfy (W1) to (W3); 88·804 = 70752 < 71000. Remark 9.1 is right: it uses the room between 804 and 805, and between 70752 and 71000. M_c(a) ≥ 4 follows from (1.4) alone, M_c(a) ≤ 4 + 71000a from Remark 9.1.

**(g) Credits and quotations.** See Section 6. All quotations are exact. All descriptions are right, except for the omission in finding 2. The claims of novelty (line 330) are restricted by "to our knowledge" and "as far as we know" and by a list of papers which could not be read. I found nothing that contradicts them, and I do not find them too strong.

**(h) Form.** The author line is `\author{Curated by Paata Ivanisvili}`, nothing else (the class amsart prints it in capitals). There is no affiliation, address or e-mail, also not in the metadata of the PDF. The paths in Remark 4.2 and in "Provenance" are public. Abstract and "Provenance" say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them. Every sentence of the abstract is covered by Theorem 1, Theorem 2 and their corollaries.

## 4. Second derivations

The two steps which I find most critical in my part are Proposition 3.4 and Lemma 5.1; see (A) and (B). (C) is a check of the exponents in Theorem 2, and (D) belongs to the secondary pass.

### (A) Proposition 3.4, without the conservation of the energy

The paper controls |J - J*|² = |J|² - 2J*·J + |J*|² and uses the energy for |J|². Here is a direct way. Notation as in Section 3.3. Let D = J - J*, and suppose |D| < 3ρ/2 on [t_0, t]. By (2.6), (2.13) and (2.14)

  d/dt ½|D|² = -iη² Σ_k (k·D) h_1^k + O(η³), sum over all sextics k.

Split the sextics into three groups.

1. k has support in [-L, L] and k·J* = 0. Then k·D = k·J.
2. k ∈ R*, that is |k·J*| > 12ρ. Then k·D = (1 - r_k)(k·J), and 1 - r_k is bounded with gradient O(1/ρ).
3. All other k. They contain a mode |n| > L, and |k·D| ≤ 6·(3/2)ρ = 9ρ. Their contribution is at most 9ρη²Θ_L.

Since {h_1^k, h_0} = -iλ(k·J)h_1^k, groups 1 and 2 give together η²{S, h_0} with

  S = (1/λ) [ Σ_(group 1) h_1^k + Σ_(group 2) (1 - r_k) h_1^k ],  |S| ≤ C,  ‖X_S‖_1 ≤ C/ρ.

By (2.10), η²{S, h_0} = η dS/dt + O(η³/ρ). Hence

  |D(t)|² ≤ |D(t_0)|² + Cη + Cη³(t - t_0)/ρ + 18ρη² ∫ Θ_L dτ.

This is (3.10) with 18 in place of 24. The rest is as in the paper. So the result does not depend on the way in which the energy is used. The convexity enters here through the fact that the frequency of h_1^k is k·J, with the same vector J which is to be controlled. (A similar direct derivation, with 24 in place of 18, is in Section 4 of the older report AUDIT-PART-2-A.md.)

### (B) Lemma 5.1 by duality

The paper constructs, for given Q, an element of N + V_1 near Q. Here is the dual argument. It is enough to show:

  every Q ∈ V_2 is a sum Σ c_k k over permanent harmonics with |c| ≤ C(m+1)²|Q|.   (*)

Then |Q|² = Σ c_k (k·Q) ≤ C(m+1)²|Q| (Σ(k·Q)²)^(1/2), which is the lemma.

*Step 1: the products with the patterns.* Let A_j, B_j, G_j, Z_j be the products of Q with α_j, β_j, γ_j, ζ_j. By (5.1), Q ⊥ V_1 means exactly

  A_0 = B_0;  A_j - A_(j+1) + B_j + B_(j+1) + G_j = 0 (0 ≤ j < m);  Σ_j 2^(-j)(Z_j - B_j) = 0.

Subtract from Q the combination of the vectors L^1_j, L^2_j, L^3_j with the coefficients

  B_j,  A_j - B_j,  d_j,  where d_(m+1) = 0 and d_j = ½(d_(j+1) - Z_j + B_j),

and of S^1_m with the coefficient -(G_m + A_m + B_m). By Table 2 all products of the rest with the patterns are zero. The three relations above are exactly what is needed: the first one because there is no L^2_0, the second one for γ_j, and the third one because it says d_0 = 0 (there is no L^3_0). The recursion for d_j is stable in the direction of decreasing j, so all coefficients together are at most C|Q|. A multiple of S^0_m removes the switch modes, because Q ⊥ 1_(s,m).

*Step 2: transport.* The rest Q' lives on the regular and weak modes, |Q'| ≤ C|Q|. It is orthogonal to all 1_(r,j), 1_(w,j) and to all patterns, and to 1_odd, n, n². Start with the part R_m of Q' in the cell C_m. By (C2) there is a vector E in C_(m-1) which has the same products with 1_odd, n, n² as R_m and is orthogonal to 1_r, 1_w and the patterns. By (C3) R_m - E is a combination of elements of τ_(m-1)K_0. Add E to the part of Q' in C_(m-1), and continue. In the cell C_0 all nine products of the last vector are zero, so by (C3) it is a combination of elements of K_0. Since the products with 1 vanish in each cell, the products which arrive in the cell j are at most C Σ_(i>j) (1 + i - j)|Q'_i| ≤ C(m+1)^(3/2)|Q|, where Q'_i is the part of Q' in the cell C_i. There are m windows, so |c| ≤ C(m+1)²|Q|. This is (*).

This proof gives the same power of m+1. It also shows why V_1 is the right space: orthogonality to V_1 is the condition under which the linear system for the coefficients of L^1, L^2, L^3 can be solved. I tested all identities of the proof in exact rational arithmetic for m = 1, ..., 8 (`checks/paper-2-audit-1/dual_gap.py`). (A very similar dual proof is in Section 4 of the older report AUDIT-PART-3-A.md.)

### (C) The balance behind Theorem 2 (a check of the exponents)

- *Gain at a corner.* Consecutive directions differ by C√m 2^(-m) by (D2), and the points of the set 𝒢 have norm at most C√m. So cutting a corner gains at most C m 2^(-m).
- *Cost.* A curve which passes a corner at distance r in the y-directions pays at least about μ^(1/2) (r/m)⁴. Over the length μ^(-1/2) it either changes its direction or pays the potential μ b⁴, b = r/(2m+2).
- *Condition.* 2^(-m) ≤ μ^(1/2) Γ^(-32) makes the gain smaller than the cost at r = 1/10, which is at least μ^(1/2)Γ^(-3).
- *Time.* There are 2^(m-1) + 1 edges of length about 2^m, and the speed is about 1/2. So σ_1 ≈ 4^m ≤ 4Γ^64/μ = 4Γ^64 ς^(-2) κ^(-3) ε^(-2) ≤ 4Γ^(64+200+3) ε^(-2). With t = σ/(|λ|ε²) this is (9.3).

I also computed such orbits in the reduced model Q = 0, for m = 4 to 8 and up to 128 corners (`checks/paper-2-audit-1/network_reduced.py`; numerics, not a proof). The broken line has a nondegenerate local minimum of the length near it, and the orbit passes the corners closer when 2^(-m)/μ^(1/2) is smaller, as the balance predicts.

### (D) Proposition 8.3 by the first variation (secondary pass)

The paper shows that the concatenation of the curves γ_i is locally minimizing. Here is a shorter way. Let x_i = c_i + ξ_i, let p⁻ be the momentum of γ_(i-1) at its end point x_i, and p⁺ the momentum of γ_i at its starting point x_i. By the first variation of the length, with a cut-off near the end point,

  d(x_(i-1), x_i + h) ≤ d(x_(i-1), x_i) + p⁻·h + O(|h|²),  d(x_i + h, x_(i+1)) ≤ d(x_i, x_(i+1)) - p⁺·h + O(|h|²).

By Proposition 8.2 all small h with z(h) = 0 are allowed in the minimization (8.4). So (p⁻ - p⁺)·h = 0 for all these h, that is, p⁻ - p⁺ is a multiple of the gradient ∇z of the linear function z. Both momenta lie on the boundary of the strictly convex set D_(x_i), and ∂_pH(p^±, x_i)·∇z = dz/dσ > 0 by Lemma 8.1(b). If p⁻ ≠ p⁺, then (6.1) gives ∂_pH(p⁻)·(p⁺ - p⁻) < 0 < ∂_pH(p⁺)·(p⁺ - p⁻), so the two products with ∇z would have different signs. Hence p⁻ = p⁺, and the two solutions fit together at x_i. This confirms the proposition. It could also replace the proof in the text, but this is not necessary.

## 5. Programs

All programs are in the folder `checks/paper-2-audit-1`. They are checks, not parts of a proof, except that the rank in `my_finite_facts.py` is exact. Run `enum_sextics` first (output to the file `sextics88.txt`), then `my_finite_facts.py`, then the others; `lemma31` takes the range 200 as its argument. I ran all of them twice, with the same results.

| Program | What it does | Result |
|---|---|---|
| `configB.py` of the paper | (C1) to (C6) | all checks passed, 1.5 s |
| `parse_tex_table.py` | reads (4.1) and Table 2 from the .tex | all 9 vectors are sextics, all products right |
| `enum_sextics.c`, `my_finite_facts.py` | second enumeration, (C1) to (C6), rank over Q by two methods | 38584, 353, rank 69 |
| `lemma31.c` | Lemma 3.1(i) on [-200, 200] | no violation |
| `lemma33.py` | Lemma 3.3, L = 2 to 7, 1800 vectors, exact Gram determinants | no violation |
| `bracket_identities.py` | (2.6), (2.7), (3.8) and the formula for Z_4, with all signs, in floating point arithmetic | errors about 10^(-13) |
| `majorant.py` | the count binom(j+s-1, s) q^s in the proof of Lemma 4.3, exact, against the time one flow of z' = q z² | identity holds |
| `section5.py` | (5.2), (5.4), (5.5), (5.16), (D1) to (D4), m = 1 to 8, exact | all right |
| `gap.py` | smallest eigenvalue on V_2, m ≤ 40 | behaves like 41 (m+1)^(-4) |
| `dual_gap.py` | the proof 4(B), exact, m = 1 to 8 | all identities hold |
| `parameters.py` | about 37 comparisons of powers in Sections 4 to 9, six weights | no violation |
| `slow_system.py` | full system for m = 1 against (4.12), both signs of λ | difference about 5·10^(-9) |
| `network_reduced.py`, `network_reduced_2.py` | Newton's method for the Jacobi length of the whole broken line in the reduced model Q = 0, m = 4 to 8, 8 to 128 corners | always a local minimum with positive definite Hessian; the momentum at the mode 38 is 0.000 on the first edge and 0.114 = ρ_N on the last edge; the maximum norm of the y(ξ_i) falls from 0.48 to 0.11 when 2^(-m)/μ^(1/2) falls from 0.08 to 0.004 |

## 6. Sources

**Opened and compared with the text (all quotations exact, all statements right, except finding 2):**
[Bo97] preprint IHES/M/95/79, p. 20 (through the text of a web search; the archive itself blocks automatic access); [Pö99] Theorem 1.1, Remark 3; [Bam99] mp_arc 98-153, Theorem 1.1, Corollary 1.4; [GT12] arXiv:1111.6827v1, Theorem 1.3; [Hu26] arXiv:2610.34601v3, Sections 1.1 to 1.3, 6.3, 6.4; [KM21] arXiv:2009.02721v2, abstract; [BG24] arXiv:2312.02833v1, Theorem 2.2; [HK14] arXiv:1309.1597v2, Problem 4.18; [BCGW24] arXiv:2310.16476v2, p. 4, Theorem 1.1; [BC25] arXiv:2402.04122v2, pp. 2 to 4; [YL26a] arXiv:2610.29307v1, Section 1.1 and the main results; [YL26b] arXiv:2612.23816v1, Section 4.4; [Pö93] pp. 197, 201 (scan of the GDZ); [BK05] abstract; [Bou12] arXiv:1006.2296v2, Section 1, Theorem 2.1; [Bo00] review by B. Kruglikov; [GG24] arXiv:2204.10602v1, introduction; [Gi21] arXiv:2009.04228v2; [KL08] pp. 409 to 415; [KLS14] arXiv:1104.0580v1, p. 4 and Section 2.2; [ZZ17] arXiv:1701.06026v1, Section 1; [BBB03] arXiv:math/0205307v1, introduction; [BFG20] arXiv:1812.11414v1; [Ba90] Section 5; [Le97] abstract; [Iv26] complete, with all numbers cited from it.

**Not openly available, not opened (the paper says so, too):** [Be96], [Be97], [Ku08], [He32], [Zh11], [KP96], full texts of [BK05], [Bo00], [Bo04], [Le97].

**Bibliography.** I compared all published entries with Crossref and all arXiv entries with the arXiv API. Volumes, numbers, pages, versions and dates are right, and all cited arXiv versions are the latest ones (30 December 2026).

**"Provenance".** Compared with the public files NOTE-PART-2.md, NOTE-PART-3.md, the four audit files and INDEPENDENT-PROOF-1.md. The numbers of the theorems, the two bounds of the independent proof and "a weaker form of Theorem 1(a)" are right. The sentences about the audits are right, too: none of the four reports found a gap in the proofs of the results which are proved here, and I found all their corrections and suggestions which concern these results carried out in the text. The comparison with balls (Lemma 6.3) and the direct proof of the second claim of Lemma 7.1 go back to Sections 5.2 and 5.1 of AUDIT-PART-3-B.md, as the paper says.

**Literature 2024 to 2026.** I searched the arXiv (by words and by about 75 authors), Crossref and the web, looked through 185 abstracts and read the nearest ones closely; last query on 30 December 2026, about 21:00 UTC. No paper contains Theorem 1 or Theorem 2 or contradicts them. The nearest new papers are those of Yu and Li (2512.16299v3, 2512.16332v3, 2607.12270v2, 2610.29307v1, 2612.23816v1, 2612.44291v1), Bambusi and co-authors (2606.30841v1, 2612.26677v1, 2609.23119v1, 2502.17969v3), Bernier and co-authors (2505.10051v1, 2610.26044v1), Corsi and Procesi (2607.17254v1), Huang (2610.34601v3) and Gulkanov (2612.36634v1). They treat other equations, typical data, data near finite dimensional tori, or systems of fixed finite dimension. On Hexagon I tried about 50 search words; there is no work on this subject.

## 7. Is the paper readable?

Yes. An expert can follow it from Section 1.7 and Section 9.5 alone and then check the details; every lemma says what it is for. Small wishes, none of them necessary:

- Section 5.3: a picture or the table of the numbers t_(i,j) for m = 3 would make the tent map step easier to see.
- Theorem 1(b) uses the letter 𝒯 for the tail, and T is the time in Theorem 2.
- Remark 1.1 quotes two results without proof. This is clearly said, but a reader could do without it.

I found no passage which is wrong or superfluous in a way that matters.

## 8. Limits of this audit

- Sections 6 to 8 were checked line by line, but only as a second task. The audit of the other agent decides there.
- The two results quoted in Remark 1.1 were not audited.
- The papers listed as "not opened" could contain related remarks. The paper itself says this about [Bo00], [Bo04], [BK05].
- Numerical tests are evidence, not proof.
