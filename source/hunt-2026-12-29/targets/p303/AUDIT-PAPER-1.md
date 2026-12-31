*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p303-simple-site-return-spectrum-almost-every-coin.tex`. It is about the version of the paper before the corrections (84 pages, sha256 of the .tex `30a248021c40894bb9f94acd0f17d6133e9ff5880886ee099af992e660b4e0e3`), which had another title; line numbers refer to that version. The part of this auditor: the abstract, Sections 1 to 5, 13.1 and 14, "Provenance", and the credits in the whole paper. The findings F1 to F15 and R1 to R5 are carried out in the published version. Section 5.3 of the published version refers to the second proof in Section 6(A) of this report. The programs are in `checks/paper-audit-1/`. No human has checked the paper or this report. sha256 of the original report: `7211116c9a57b8b5fe4b77655319e58b688bb50f16eef54c09977d94aacb7b2a`.*

# Audit of the P303 paper, part 1: abstract, Sections 1 to 5, 13.1, 14, Provenance, credits

31 December 2026. The auditor is an AI agent. No human has checked this report.

**Object.** `p303-simple-site-return-spectrum-almost-every-coin.tex` (3093 lines, 84 pages), sha256 `30a248021c40894bb9f94acd0f17d6133e9ff5880886ee099af992e660b4e0e3`, as expected. "l." means a line of this file. Statement numbers are those of the PDF (Theorem 4 = `thm:fold`, Theorem 5 = `thm:face`).

## 1. Verdict

**The paper as a whole, as far as my part decides it: VALID WITH MINOR FIXES.**

I re-derived every statement of my part from the text and found no mathematical error.

- **Theorem 1** (triangular lattice): VALID. **Theorem 3** (continuity for all steps): VALID.
- **Theorem 2** (square lattice): everything it takes from my sections (Theorem 3, Propositions 4.2 and 4.3, Corollary 4.4) and the final deduction (l. 2911) is valid. The rest depends on Sections 6 to 12. I only read those quickly and give no verdict on them.
- No finding changes a theorem. Five places need one or two more sentences (F1, F2, F3, F9, F14).
- The one important finding is about credit, not mathematics (F11): the sentence "the proofs are his" on Eriksson and the preliminary report is not correct, and the paper does not say that its two main theorems were stated as a conjecture in that report. A second, smaller one: the paper that introduced this notion of recurrence is not cited (F15).
- Corrected texts for F1 to F15 and R1 came with this report (16 places of the `.tex`).

## 2. Verdict for every numbered statement

| Statement | l. | Verdict | Remark |
|---|---|---|---|
| Theorem 1 | 148, proof 1021 | VALID | |
| Theorem 2 | 152, proof 2911 | my part of it: VALID | rest: Sections 6 to 12 |
| Lemma 2.1, (2.3) | 228 | VALID | known from [BGVW], see F13 |
| (S1) to (S4), (2.4) to (2.7) | 260 to 299 | VALID | wording F4 |
| Definitions 2.2, 3.1, 4.1 | 284, 305, 388 | VALID | consistent with each other |
| Lemma 3.2 | 315 | VALID | also with multiple eigenvalues |
| Lemma 3.3 | 327 | VALID | |
| "Uniqueness" after Lemma 3.3 | 361 | VALID WITH MINOR FIXES | F1 |
| (3.2), (3.3) | 363 | VALID | |
| Theorem 3 | 372 | VALID | |
| Remark 3.4 | 382 | VALID | |
| Proposition 4.2 | 400 | VALID WITH MINOR FIXES | F3, only the sign of a constant |
| Proposition 4.3 | 504 | VALID | both lattices |
| Corollary 4.4 | 528 | VALID | |
| Closing remark of Section 4 | 536 | VALID WITH MINOR FIXES | F9, true but not proved |
| Reduction to the normal form (5.2) | 552 | VALID | one sentence missing, F14 |
| Lemma 5.1 | 561 | VALID | |
| Lemma 5.2 | 595 | VALID | F2 is best repaired in its proof |
| (5.5) to (5.10) | 613 to 645 | VALID | |
| Lemma 5.3 | 659 | VALID WITH MINOR FIXES | F2; second proof in Section 6 |
| Lemma 5.4 | 713 | VALID | |
| Lemma 5.5 | 725 | VALID | |
| Lemma 5.6 | 746 | VALID | |
| Lemma 5.7 | 803 | VALID | |
| Corollary 5.8 | 823 | VALID | |
| Proposition 5.9 | 840 | VALID | no component forgotten |
| Proposition 5.10 | 922, proof 1017 | VALID | computer-assisted |
| Lemma 5.11 with 13.1 | 987, 2919 | VALID | code read, run and checked |
| Proposition 14.1 | 3018 | VALID | |

## 3. Findings

"Diff" means that a corrected text came with this report. (That file is not published; the published version of the paper has these texts, with small changes.)

### Mathematics

**F1. l. 361, "Uniqueness" after Lemma 3.3. Minor. Diff.**
The text says that the extensions for different base points agree "(we take small balls for O)". That is not enough. Two small balls around points of S^1 x U(d) can meet in a thin lens that contains no point (z,C') with |z|<1 and C' unitary, and only such points give uniqueness.
*Repair (complete):* if the lemma holds for the ball of radius 3ϱ around (z_0,C), take the ball of radius ϱ as O. If two such balls with ϱ ≥ ϱ' meet, the centre of the second lies in the ball of radius 3ϱ of the first. So the intersection of the two larger balls is convex and contains points with |z|<1 and C' unitary, and the two extensions agree there.

**F2. l. 608 (proof of Lemma 5.2(c)), needed in Lemma 5.3. Minor. Diff.**
Lemma 5.3 needs a coin C over every point of O_3, because its proof uses the eigenphases of D(k)C and Poincaré–Hopf. The paper says "onto, if U_ε is not empty", but never that U_+ and U_- are not empty.
*Repair (complete):* for the permutation matrix with c_01 = c_12 = c_20 = 1 we have J = 1, and the derivative of C ↦ (c_00,c_11,c_22) there is onto C^3. So there are coins near it with 0<r_0<r_1<r_2 and J>0. The map C ↦ C^T changes the sign of J and keeps (r,δ).

**F3. l. 427 and l. 460, Proposition 4.2, Step 1. Very minor. Diff.**
If the Morse chart reverses the orientation, the formula for g(y,C) has the wrong sign. Only β ≠ 0 is used, so nothing else changes. Add: "We choose the sign of y_1 such that det ∂κ/∂y > 0 for real arguments."

**F9. l. 106 (abstract), 175, 536: "G is not connected". Minor. Diff.**
This is asserted without proof. The reason given (the complement contains hypersurfaces) does not prove it. The statement is true, because the number of critical points is locally constant on G but not constant:
- d=3, r=(1/5,2/5,1/2), δ=0: type I, four critical orbits.
- d=3, r=(3/10,2/5,1/2), e^{iδ}=(3+4i)/5: κ=0, σ=(−3/10,2/5,1/2), c=−4/5 is a middle saddle (e_2=−7/100, J^2=(12/25)^2, f=49/10000), so there are six critical orbits. Both coins are in G by Lemma 5.6(a).
- d=4: the number differs on the two sides of a fold point (Section 7.5), and fold points exist by Theorem 5.

The published audit of the original text had already asked for this argument (its correction 11). It was lost when the paper was written.

**F14. l. 552, reduction to the normal form (5.2). Very minor. Diff.**
The paper justifies the reduction by (2.4), which concerns only R. Lemma 5.6(a) and the proof of Theorem 1 also use that C ↦ LC and C ↦ CL (L diagonal and unitary) preserve G and the critical points. This is true: for L = e^{ia}D(k_0) the matrices D(k)LC and D(k)CL have the same eigenvalues as e^{ia}D(k+k_0)C. One sentence is enough.

**F4. l. 292. Wording. Diff.** p_C(z,·) vanishes at k "*at least* to the order l ≥ 2".

**F6. l. 380. Wording. Diff.** "At almost every level all critical momenta are regular" contradicts itself. The hypothesis of Eriksson's Lemma 3 is: for almost every z, ∇_k p_C(z,k) ≠ 0 at all real zeros k of p_C(z,·). The following sentence should cite Lemma 3.3 together with Lemma 3.2.

**F5. l. 177. Optional. Diff.** "Every component (after the removal of a further null set)": it is the components of the smaller open set that are treated. (The statement is also true for the components of G themselves, because each of them contains a component of the smaller set.)

### Credits and quotations

**F11. l. 161, 168, 3010, 3081. The most important finding. Diff.**
The paper says that the preliminary report "contained explanations of this kind and a numerical guess of the last eigenvalue; the proofs are his" (Eriksson's). I read the report (`source/targets/candidates/qw_doubling/SCOUT.md`, 5 December 2026, in the version that Eriksson cites; the file in the present repository is identical) and Eriksson's paper.
- Sections 4.1 to 4.4 of the report contain written-out proofs for the double eigenvalue in all four rows of the table, tagged "PROVED (unaudited)". For C_0^3 they include R = (2/π)·1_2 ⊕ s. Only s = 8/π − 2 is numerical there.
- Eriksson says this himself: "The bank's preliminary report [4] gives symmetry and one-dimensional explanations for the table in [1]. We include the arguments to distinguish that observation from the universal question. We also evaluate the remaining scalar integral for the last row, conjectured numerically in [4]."
- Section 6 of the report states the assertions of Theorems 1 and 2 as "Conjecture G", with numerical evidence in its Section 3.2. The paper should say so.
- Section 3.4 of the report has numerical evidence that the coins with a double eigenvalue form a set of codimension 3 with many coins without symmetry. l. 3010 asks exactly this question and should mention it.

Corrected text for l. 161: "Explanations of this kind for all four walks, with proofs that were marked as not audited, were already in a preliminary report of 5 December 2026 in the problem collection [PC], which Eriksson credits; the report found the value 8/π−2 numerically, and the evaluation of this eigenvalue is due to Eriksson. The report also states the assertions of Theorems 1 and 2 as a conjecture, supported by numerical experiments with random coins." The file of corrected texts also changes l. 168, 3010 and the entry [PC].

**F8. l. 159. Diff.** "was the first to show" → "proved". The report had numerical evidence before.

**F13. l. 226 to 239, Lemma 2.1. Diff.** The renewal equation, the invertibility of M, ||A|| ≤ 1, the boundary values and the first formula in (2.3) are in [BGVW, Sections 2.1 and 2.2], in the language of Schur functions. A reference is missing. Add before the lemma: "The facts in the following lemma are contained in [BGVW, Sections 2.1 and 2.2], in the language of Schur functions; we include the short proofs."

**F15. l. 125 and 226. Minor. Diff.** The paper does not cite the origin of the notion that it studies. [BGVW] begins with the words "A notion of monitored recurrence for discrete-time quantum processes was recently introduced in [GVWW] taking the initial state as an absorbing one". This is F. A. Grünbaum, L. Velázquez, A. H. Werner, R. F. Werner, *Recurrence for discrete time unitary evolutions*, Comm. Math. Phys. 320 (2013), 543–569 (read as arXiv:1202.3903v3). It has the definition with a measurement after every step (Section 2.3), the renewal equation for one state (Section 3.2) and the formula M(z) = ∫(1−zU(p))^{-1}dp for walks in any dimension (Section 6.2). Text for l. 125: "This kind of recurrence, with a measurement after every step, was introduced by Grünbaum, Velázquez, Werner and Werner for arbitrary unitary operators and one initial state [GVWW, Section 2.3]. Bourgain, Grünbaum, Velázquez and Wilkening developed the theory for finite-dimensional subspaces [BGVW]."

**F10. l. 3010. Diff.** That the exceptional sets are not empty should be derived from [Er, Proposition 4], not from a table of approximate values.

**F7. l. 3067, [Er]. Diff.** "source and Lean files" → "programs and Lean files". Folder P303 at commit de16b7d has `Doubling.lean`, `exact.py`, `lakefile.toml`, `lean-toolchain`, `verify.sh`, and no source of the paper.

**F12. l. 3029, Provenance. Diff.** "The original texts, the programs and the reports of the audits are in the folder" is not quite true. `SQUARE-LATTICE.md` says that the reports of the first round "are not published", and the first version of that text is not there either. The corrected text is: "The final versions of the original texts, the programs and the reports of the audits, except those of the first round on Theorem 2 (see below), are in the folder".

### Remarks

**R1. l. 142. Optional. Diff.** The table of [BGVW] seems to show finite-time values: all 14 numbers are the eigenvalues of R_N, 102 ≤ N ≤ 107, cut to four digits. The exact last value is 8/π−2 = 0.54647…, not 0.5462. The preliminary report had already noticed the truncation. One sentence would help a reader who compares the numbers.

**R2. l. 3031.** "Every part of the text was read by at least two of the four agents" is true only if the single complete reading by the fourth agent counts. Sections 0 to 3.3 and 11 of `SQUARE-LATTICE.md` were read line by line by one agent only.

**R3. l. 685.** In the proof of Lemma 5.3 the winding argument for Q_1 ≠ 0 is not needed: Q_1 = −∂G/∂x_0 in the notation of Section 6(A) below, and this is −λ/x_0 ≠ 0 because the eigenvalue is simple.

**R4. l. 97, 110 (title).** Read literally, the title is false for some two-dimensional walks (for instance d=2 with steps ±e_1 in Z^2). The abstract makes it clear. A safer title: "Quantum walks on the triangular and the square lattice: the site return operator has simple spectrum for almost every coin".

**R5. Trivial.** "Scalar products are linear in the second factor" stands in l. 189 and in l. 217. U, S, P, a_n and R are defined twice (1.1 and 2.1). In 13.1 "the first two lines … are exact" holds for the third line, too.

## 4. Answers to the questions (a) to (i)

**(a) Lemma 2.1, boundary values, (2.3).** Correct. The only delicate point is that M = N^{-1} has boundary values almost everywhere. The paper gives the right reason: det N is bounded, holomorphic and det N(0) = 1.

**(b) Section 3.** Correct.
- *Lemma 3.2.* On a smooth semialgebraic curve in the set of triples the level is constant, because both expectation values ⟨φ,V_iφ⟩ vanish. This does not use that eigenvalues are simple. Definition 3.1 is the right one: for a direct sum of two 2x2 coins on the square lattice the critical points of Definition 2.2 fill intervals of levels, but Λ(C) is finite.
- *Lemma 3.3.* The vector field exists by Toeplitz–Hausdorff and compactness. It is positive on all vectors of the eigenspace at once, so multiple eigenvalues are covered. The contradiction argument for invertibility is correct. The holomorphic extension is unique up to F1.
- *Theorem 3.* For z outside the finite set Λ(C) the extension gives N_{C_n}(z) → N_C(z); ||N|| ≤ 2 is an integrable majorant. Nothing is needed near the exceptional levels, where M is unbounded. The proof holds for all steps.

**(c) Section 4.** Correct. R is real-analytic on all of G.
- *The chain T_C.* Its pieces fit together at |x| = r. It depends holomorphically on C, and the matrix is invertible on it except at (s,x) = (0,0). (4.5) is first proved near one point s_0 and then continued in s; that is legitimate.
- *Logarithm.* The value of b(0,C) is right (second derivation in 6(B), numerical test in Section 7).
- *Several critical points.* By Definition 4.1 different critical points have different levels, also the points of one orbit. So each level z_j has exactly one critical point.
- *(4.6).* For real s, 1/conj(z_j(C)e^{is}) = z_j(C^+)e^{is}; so the integrand is holomorphic in C for each s ≠ 0 and bounded by K^2. The path that follows the critical levels closes up for unitary C.
- *Proposition 4.3.* The four null sets cover the complement. (1) codimension ≥ 3 minus the two parameters k; (3) parametric transversality, with the zero components excluded in (2); (4) equal levels would force the same eigenvector and then the same k. This holds for both lattices.

**(d) Section 5.** Correct, and I found no forgotten component. I checked J^2, f, the count of critical orbits, K_3, T_3 and all cases of Proposition 5.9 by hand, the identities also by computer algebra. The condition 1/r_0 < 1/r_1 + 1/r_2 in the definition of T_3 is needed and right: for f = 0 and 1/r_0 > 1/r_1 + 1/r_2 the discriminant has a double unimodular root too, but there κ in (5.23) is imaginary. So this root belongs to a pair of non-real critical points, and the real levels stay apart. (For equality κ = 0, and the point is in K_3.) My flood fill (about 110000 grid points, types read off from the roots of the discriminant only) shows five large components for 0 ≤ δ ≤ π, all covered by the proof. I followed the paths of the proof from 10800 random starting points with 60 digits; every branch of the proof occurred, and no path failed.

**(e) Why the closure suffices.** Theorem 3 gives the continuity of Δ on all of U(3), without any assumption on the coin. C_\* itself lies in the bad set (J = 0 and r_1 = r_2). Coins C_n of a component converge to a coin C' = L_1C_\*L_2, so Δ(C_n) → Δ(C') = Δ(C_\*) ≠ 0. So Δ is not identically zero on the component, and it is analytic there.

**(f) Proposition 5.10, Lemma 5.11, 13.1.** Correct. I read `cert_cstar.py` and `exactR.py` line by line and ran them; the output is identical to the stored one. These points could have gone wrong and are right:
- the pruning in the exact propagation loses nothing;
- the densities are decreasing in v, so right end points give lower bounds;
- the functionals are monotone in the measure, so parts may be dropped;
- the tail uses s_0^3 ≤ 32/(π−x) with the correct sign of the logarithm;
- the final comparison is the one that is needed.

I repeated the last step from the rounded constants of Lemma 5.11 in ball arithmetic. My own time evolution (600 steps) gives R(C_\*) ≈ 0.43275, 0.22730, 0.06097: three different eigenvalues, inside the certified intervals.

**(g) Quotations, table, credits.** Both quotations from [BGVW], the table, the coins and the channel order E, N, W, S agree with arXiv:1302.7286v1. (With the order E, W, N, S the Fourier coin has no double eigenvalue, so the remark on the order matters.) Equations (33), (35), (38) of Kollár, Štefaňák, Kiss and Jex and Eriksson's Theorem 1, Lemma 3 and Proposition 4 are quoted correctly. The credit to Kollár et al. is correct and complete. The credit around Eriksson's paper is not (F11, F8, F6, F7), and the origin of the notion of recurrence is missing (F15). The reading of the question in 1.4 is fair. A web search found no other work on the doubling.

**(h) Proposition 14.1.** VALID. N_0 depends only on one fixed simple coin C_0, so only on the lattice.

**(i) Form.** The author line is exactly "Curated by Paata Ivanisvili", also in the PDF metadata. There is no affiliation, address, e-mail, internal path or name of an agent. The abstract and "Provenance" say that the proofs were generated using Grok Bot using Grok Build and that no human has checked them. The abstract and the introduction claim nothing that is not proved, except for F9 (not connected) and the literal reading of the title (R4).

## 5. On what the constants depend

No constant is used before it is chosen.

- Lemma 2.1: the bounds 1 and 2 are universal.
- Lemma 3.3: v, η and O depend on the steps and on (z_0,C). They are not uniform near Λ(C), and no uniformity is claimed or used.
- Theorem 3: no rate, no modulus of continuity.
- Proposition 4.2: the order is Morse radius r, then η, then s_\*, then W, then ε and K. All depend on C_0. β(C) depends on the Hessian: |β| = 1/(2π |det Hess ω|^{1/2}).
- Lemma 5.2(c): the lifted path depends on the start coin.
- Proposition 5.9: the shifts ε(t) depend on the path and are chosen pointwise in t; this is stated.
- Lemma 5.11: c_1 = 3/16 and c_2 = −1/8 are fixed numbers.
- Proposition 14.1: N_0 depends only on C_0.

## 6. Second derivations of the two steps that I find most critical

### (A) Lemma 5.3: at most six critical orbits

This proof needs no discriminant, no special case r_0 = r_1r_2 and no winding argument.

For C in the normal form (5.2) put

G(x_0,x_1,x_2) = det(1 − diag(x)C) = 1 − Σ r_jx_j + e^{iδ}(r_0x_1x_2 + r_1x_0x_2 + r_2x_0x_1) − e^{iδ}x_0x_1x_2.

It has degree at most 1 in each variable. With x_j = e^{i(θ_j−ω)} we have G(x) = p_C(e^{−iω},k). The map (ω,k) ↦ x is a covering of (S^1)^3 with three sheets and the deck group generated by g of (5.8). Since ∂_{k_1} and ∂_{k_2} act as x_1∂_1 − x_0∂_0 and x_2∂_2 − x_0∂_0, the critical orbits are exactly the points of (S^1)^3 with

G = 0, x_0G_0 = x_1G_1 = x_2G_2 =: λ.

*Count.* G, x_0G_0 − x_1G_1 and x_1G_1 − x_2G_2 are three sections of O(1,1,1) on (P^1)^3, and (h_0+h_1+h_2)^3 = 6. The bundle is globally generated, so a generic small perturbation has exactly six simple zeros, and m of them are near an isolated zero of multiplicity m. So the isolated solutions, counted with multiplicity, are at most six.

*Multiplicity = Milnor number.* Write log x = s(1,1,1) + a(−1,1,0) + b(−1,0,1), so s = −iω, a = ik_1, b = ik_2. The system is G = G_a = G_b = 0, and ∂_sG = 3λ at a solution. If λ were 0, then z^{-1} would be a multiple eigenvalue of D(k)C, which is excluded for J ≠ 0. So G = unit·(s − S(a,b)), the ideal of the system is (s−S, S_a, S_b), and its multiplicity is the Milnor number of the eigenphase S.

*Isolated.* On a curve of solutions through a point of (S^1)^3, S would be constant, hence also w = x_0x_1x_2. Then the plane curve p(·;w) = 0 would have infinitely many singular points near |x| = 1. By (5.12) they are zeros of q_w of order ≥ 2 at different points x. This is impossible, because q_w has the leading coefficient r_1^2 ≠ 0.

So the sum of the Milnor numbers is at most 6. The sum of the indices is 0 by Poincaré–Hopf. (In the special case r_0 = r_1r_2, δ = 0 one of the six solutions lies at x_0 = ∞.)

### (B) Formula (4.1): the logarithm, by monodromy

After the deformation of the torus only the local part is singular. In Morse coordinates it is

I(s,C) = ∫_Γ h(y,C) dy_1dy_2/(s+Ω), Ω = ε_1y_1^2 + ε_2y_2^2, h = iΠ·det(∂κ/∂y)/(4π^2),

where s + Ω ≠ 0 near the boundary of Γ for |s| < s_\*, and Γ does not depend on C.

*Continuation.* Over 0 < |s| < s_\* the complement of Q_s = {s+Ω = 0} in the ball B is a locally trivial fibration, trivial near ∂Γ. So Γ can be moved away from Q_s along every path of s, and I continues along every such path, holomorphically in (s,C).

*Variation.* After one turn around s = 0 the chain changes by a closed 2-cycle in B∖Q_s. We have H_2(B∖Q_s) ≅ H_1(Q_s) = Z, generated by the tube over the vanishing circle, whose radius is of the order |s|^{1/2}. The monodromy fixes this class (the antipodal map of the circle is a rotation). So b := Var I/(2πi) is single-valued. It is bounded, because the residue form of h dy_1dy_2/(s+Ω) is a bounded multiple of dθ on this circle. So b is holomorphic at s = 0.

*Remainder.* a := I − b Log s is single-valued. For every argument of s the chain can be turned to {ε_jy_j^2 = e^{iφ}x_j^2} near 0 with |s + e^{iφ}u| ≥ c(|s|+u), so I = O(1+|log|s||). So a has a removable singularity, jointly in (s,C). This is (4.1).

*Value at s = 0.* On that chain ∫ dy_1dy_2/(s+Ω) = π(ε_1ε_2)^{−1/2}(Log(s+e^{iφ}ϱ^2) − Log s), with ε^{−1/2} = 1 for ε = 1 and −i for ε = −1. Hence b(0,C) = β(C)Π(C) with

β(C) = −(i/4π)(ε_1ε_2)^{−1/2} det(∂κ/∂y)(0,C) ≠ 0.

This is equal to the value −½∫G(0,θ;C)dθ/e(θ) of the paper.

## 7. Own computations (evidence, not proof)

The programs and outputs are in `checks/paper-audit-1/`; the file `README.md` there gives a list.

- **Identities of Section 5** (`sym5.py`, exact): (5.4), (5.9) to (5.13), (5.19), (5.23), J^2 at r_2 = 1, the degrees 3 and 9 of Disc_3: all correct.
- **R by my own time evolution** (`evolve.py`, `evolve2.py`). C_G^4: 0.6594, 0.4069, 0.4069, 0.2879. C_F^4: 0.5518, 0.3883, 0.3883, 0.2885. C_G^3: 0.8017, 0.2412, 0.2412. C_0^3: 0.6366, 0.6366, 0.5465. Eriksson's coins: 0.6880, 0.2879, 0.1511 and 0.7293, 0.6205, 0.4771, 0.1797 (all gaps larger than 3/100).
- **Table of [BGVW]** (`finite_table.py`): the printed digits are those of R_N for N = 102, …, 107, in all rows at once.
- **Density for C_\*** (`density_check.py`): (5.24) and (5.25) agree with 2Re M − 1 from the time evolution to 1.5e-8 at four points; both densities have integral 1.
- **Last step of Proposition 5.10** (`final510.py`, balls): Γ^2 ≥ 0.45109, 1 − λ_2 ≥ 0.7949, R_- ≤ 0.2785.
- **Logarithm** (`logcheck.py`): the measured coefficient agrees with the formula for β at all six critical orbits of a random coin.
- **Six orbits** (`six.py`): the system of 6(A) has six complex solutions at each tested point of O_3 (one of them at infinity in the special case); 4 or 6 of them are real, as in the paper.
- **Components** (`flood.py`): five large components for 0 ≤ δ ≤ π (type I: two; type II: three) and small slivers at the limit of the resolution.
- **Paths of Proposition 5.9** (`follow2.py`, 60 digits): 10800 starting points (uniform, near the edges, near T_3, case 4(ii)). The type was counted independently along the paths (except for 34 short paths with J^2 ≤ 1e-5 everywhere, where only the signs and the order were checked). 0 failures; the end points are within 3e-9 of r_\*. An earlier test in double precision (`follow.py`) reported sign changes of f; they were rounding errors where f and J^2 are below 1e-15.
- **Coinciding levels** (`levels_test*.py`): among 300000 random points two real levels are close only next to T_3, K_3 or r_i = r_j. On T_3 they coincide (60 digits).
- **Theorem 3 at bad coins** (`cont_test.py`, `cont_test2.py`): R(Ce^{iεH}) → R(C) at the identity (R = 0), the Grover coin (two flat bands), a 3-cycle on the triangular lattice (R = 1), a block swap, and a direct sum of two 2x2 coins for which the levels of the critical points fill intervals.
- **Attempts to break Theorems 1 and 2** (`breakit.py`): 60 coins in each kind of component for d = 3 and 1500 Haar coins for d = 4. No component with Δ = 0 is visible.

## 8. Comparison with the original texts

I fixed my opinion in writing before I opened the folder with the original texts. The verdicts did not change afterwards. From the comparison come the origin of F9 (a correction of the published audit that was lost) and F12. F13 to F15 were found in my last readings of the paper. The published audit of the original text contains a second rigorous certificate for C_\*; its result is consistent with mine.

The sources that I could open and used: arXiv:1302.7286v1, arXiv:1202.3903v3, arXiv:1005.0688v2, Eriksson's PDF (version 1, 15 December 2026) and his repository at commit de16b7d, the preliminary report, Coste's notes (arXiv:2611.31550v1, Theorem 3.12) and Davis 1971. The last two say what the paper uses.

## 9. Readability

Sections 2 to 5 can be read by an expert without other sources. The proofs are complete and in a good order.

- A picture of one slice over fixed r (δ against type I, II, K_3 and T_3) would help more than any other change in Section 5.
- Letters with several meanings: δ (angle in Section 5, fold coordinate in Section 7), κ (inverse Morse map in 4.2, critical value in Section 5), S and G in different fonts. The paper says that this happens. A reader of Section 5 after Section 4 will notice κ.
- Superfluous: the winding argument in Lemma 5.3 (R3) and the double definitions in 1.1 and 2.1 (R5).
- I found no wrong passage apart from the findings above.

## 10. Limits of this audit

- Sections 6 to 13.3 were only read quickly (6 and 7.1 to 7.5 twice). I saw nothing contradictory. All places there that use Lemma 3.3, Remark 3.4, Propositions 4.2 and 4.3, Corollary 4.4 and Theorem 3 use only what is proved. This is not a verdict on those sections.
- The programs of 13.2 and 13.3 were only run again (identical output), not checked.
- The certificate for C_\* relies on python-flint/Arb.
- "Provenance" still had two marked gaps, for the independent proofs and for the audits of this paper. I left them as they are.
