*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in finding the proofs or in writing the paper `papers/p206-winding-number-fourier-coefficients-up-to-sign.tex`. It is about the version of the paper with 28 pages (sha256 of the .tex `f973e098c898e6a8...`). The corrections that it suggests are carried out in the published version. The programs are in `checks/paper-audit-1`. No human has checked the paper or this report. sha256 of the original report: `d4edaaaf67e42619f00e3f184d713ef8cbb6c5b0bcc0313466fafcde93d96d23`.*

# First audit of the paper "Circle maps with the same Fourier coefficients up to sign and different winding numbers"

Object: `p206-winding-number-fourier-coefficients-up-to-sign.tex/.pdf`, 28 pages, sha256 of the .tex `f973e098c898...609a8b` (checked; the .tex compiles without undefined references to exactly the text of the released PDF). Audit of 30 December 2026. Line numbers are those of the .tex; the theorem of Section 1 has the number "Theorem 1" in the PDF. I did not look for other reports and I did not rely on the author's checks.

## 1. Verdict

**The paper as a whole: VALID.** Theorems A and B are proved. I read the complete text line by line four times and derived every step again. I found no error, no gap, no circle in the choice of the constants and no constant that is used before it is chosen. The five findings in Section 5 are optional changes of the wording; no proof depends on them.

What this verdict is: the judgement of one AI agent, by hand derivation, supported by computations. It is not a formal verification, and no human has checked it.

| Statement | Lines | Verdict | On what do the constants depend? |
|---|---|---|---|
| Theorem A | 115-117, 1019-1025 | VALID | - |
| Theorem B, and the consequence for f and its conjugate | 119-123, 1082-1084 | VALID | - |
| Definition 1.1, Theorem 1 | 154-219 | VALID | none |
| Addendum to Theorem 1 | 221-229 | VALID | K even, K >= 4 |
| Remark after Theorem 1 | 231-233 | VALID (wording, F2) | - |
| Lemma 2.1 | 243-255 | VALID | none |
| Lemma 2.2 | 257-269 | VALID | c on theta, P, R; not on the set of the allowed frequencies |
| Lemma 2.3 | 271-306 | VALID | c and N_\* on theta, P, R, L; **not on N** |
| Remark after 2.3 | 308-310 | VALID | (second proof for multiples of one N_0) |
| Lemma 2.4 | 312-327 | VALID | C(s,d) c^(-s-1) (1+\|theta\|_{C^s})^s |
| Lemma 2.5 | 329-341 | VALID | M_\* on F, delta; r on F, M |
| Lemma 2.6 | 352-363 | VALID | none (needs P >= 800; P >= 2187 here) |
| Lemma 3.1 | 367-377 | VALID | absolute |
| Lemmas 3.2, 3.3 | 384-411 | VALID | on P and J (finitely many J) |
| Lemma 3.4 | 413-436 | VALID | C on P only; n_c on P, F^(1), F^(2), F^(3); not on Y', Phi, phi |
| Lemma 4.1 | 443-466 | VALID | absolute |
| Lemma 4.2 | 474-486 | VALID | q_1, zeta_1, n_1, M_1, C_1 absolute |
| Lemma 4.3 | 488-494 | VALID | sigma on the finitely many pairs and on delta |
| Lemmas 4.4, 4.5 | 496-545 | VALID | only on R, l (and eta, eta_1) |
| Definition 5.2 | 565-582 | VALID (consistent; every property is used) | - |
| Proposition 5.3 (Steps A-E) | 586-931 | VALID | R_\*, C_2 absolute; the rest on the old state, R, delta |
| Lemma 6.1 | 935-959 | VALID | C_\* absolute; L on p |
| Proposition 7.1 | 963-1017 | VALID | R_0 on R_\*; C_3 on C_2, R_0; p on C_\*, C_3 |
| Proposition 8.1, remark after it | 1031-1090 | VALID | none |
| Section 9.1 | 1094-1114 | VALID | - |
| Section 9.2 (remarks and open questions) | 1116-1134 | VALID WITH MINOR FIXES (one imprecise sentence, F1; the statement proved in question (3) is VALID) | - |

## 2. The inductive step (Section 5), property by property

**Order of the choices (Table 1): no circle.** I followed each object back to its first use.
* Lines 1-8 use only the old state, R, delta. In particular eps_2 depends on l (and on the absolute C_1), delta_1 on l, eps_2, |K|; M_0 on delta_1 and r_0; sigma on the finite set of reference points; M, q, eps on M_0, sigma, m. The functions x-hat, y-hat, A_nu, B_nu of 5.6(4) and Gamma_G are made from x, y and not from x^A, y^A. So the bound (5.15) for phi_0 is known before L_1.
* The positivity constants: in Step A c_p depends on L_{j-1} and not on L_j; in 5.6(7) and 5.7(6) it depends on the design only; in Step D it depends on L and not on N_1. In each case the function that is corrected becomes small in the parameter on which c_p does not depend. In Step D the loss N_1^{ms} in Lemma 2.4 is beaten by O(N_1^{-A}) for every A.
* "Negligible" is used for all C^s norms, "sup-negligible" only for the flux and for sizes. This distinction is used correctly: Lemma 3.4 needs only the sup norm of phi.
* Constants that must be uniform over the stages: R_*, C_2 (absolute), and the bounds 1/400 and 5e-4 in (S5). None of them depends on the stage. The bound 1/400 is not lost from stage to stage: at the new level the count comes from the measures |O| <= 5e-4, |E_a| <= 5e-4 and |On(u)| <= 5e-4 by Lemma 2.5(i), and not from the old count.

**The new state.**

| Property | Reason, checked |
|---|---|
| (S1) | Steps A-D: after each correction the forbidden part is exactly 0. A correction theta*w has no other new frequencies, because theta does not depend on the variables whose parity enters Tables 2 and 3 (K-invariance in a''). New pairs: Lemma 3.4, with (0,0) given to H if g = g^2 |
| (S2) | k_{b+} = 0: S^D = g_{e+} for \|n\| > L(1+N_1+...+N_m); exactly one k_{b+} not 0: one pattern for all n not 0; all others g_{e+} |
| (S3) | U_G lies in the set U, which does not meet F^[2r_0]; on W_G Psi = 0 and chi~ = 0 or chi'~ = 0; x_+ = y_+ = 0 on Phi^{-1}(F^(1)) |
| (S4) | alpha/16 + alpha/16, then alpha/8, alpha/4, and alpha/4 + sqrt3 n_c C(P) \|phi\|^{1/2} <= alpha/2 with (5.15) |
| (S5) | u is passive, so the translations in K_+ do not change On(u). Count 1.1e-3 + 6e-4 = 1.7e-3 <= 1/400. P' <= N_1: Nt is constant on P'-fibres; P' > N_1: a P'-fibre is a union of N_1-fibres |
| (S6) | average over b_+: x^D y^D + phi; average over K_n: phi_0 - phi_0 = 0. Exact |
| (a), (b), (c) | the part k_n = 0 of Q^C is Q^A; at most one gadget at each point gives C_1 2^{l+3} alpha; F is closed, so limsup \|{t:(t,Nt) in F}\| <= \|F\| |

The case m = 0 (line 855) and the case m'' = 0 are also correct.

## 3. The most delicate points

**(a) Section 1.** All values at the joints fit: (i,i,-i,-i) at c_0, (i,i,i,-i) at c_2, (i,i,1,-1) at c_3, (i,-i,-i,i) at the end, so p_l(1) = p_{l+1}(0) for all four l. The sum is 4ih everywhere. Only the sheet l = 3 on [c_0,c_2] turns F_l/G_l once (F_3/G_3 = -e^{2ib}); outside C |F_l-G_l| = 2|q| < 2. This remains correct if b exceeds pi/2, as the kink of Section 5.1 does. Residue class: with 4K sheets n lies in j+4KdZ, also for d < 0 and odd K. Example: random (q,h) with (2)-(4) of Definition 1.1, K = 4, 6, 8, 12, 20: all Fourier identities to 1e-15, winding difference exactly 1; Proposition 8.1: winding number -1.

**(b) Section 2.** c does not depend on N: the compactness proof is complete, the remark after it is a correct second proof for the powers of 3 that are used, and Section 4(A) below gives a third, quantitative proof. Corrections theta*w vanish exactly where theta = 0, lie in the allowed spectrum, and are small in all H^s. Fibre counts used: 1/400 (Step A, B), 3.1e-3 (5.7(6)), 1.7e-3 (Steps D, E) against |R|/P >= 1/5 or 1/100; the factor 2 needed in Lemma 2.3 is there.

**(c) Section 3.** The removal is exact. The first pair carries the fibre mean, the other pairs carry a function with sum 0 on each P-fibre, and Lemma 3.2 writes such a function exactly as A_0B_0 + A_1B_1 with the prescribed bands (second derivation in Section 4(B)). The new frequencies k_{b+} not 0 are new, so nothing collides with the old spectra.

**(d) Section 4.** Lemma 4.4 in exact rational arithmetic for R = 8, 9, 10, 12 (l = 10, 11, 12, 14): all identities hold; sup|lambda| R <= 1.095, mu R <= 1.011, sup|lambda^0| <= 1.076, trace G = 0.1074, factor 0.3992 <= 0.41. General case: omega = 1 with w_1 = 1 forces exactly one +1 among R+1 signs, w_1 = -1 forces all +1; so |Z^+| = l, the weights have sum 1, first moment 1/R and the other moments 0. G = E(1_Z psi psi^T) >= 0 has the trace l(l+1)2^{-l}, and the factor of |v| decreases for l >= 10. So the lemma holds for all R >= 8. A consistency check: E(chi omega) = 0 and omega = 1 on Z give 1 <= sup_{off Z}|chi| E|omega-1|, so the size 1/R off Z^- is the best possible order. This explains why R_* has to be large compared with C_1. Lemma 4.3: the recipe of the proof on 300 random rational inputs. Lemma 4.1: the constants in the proof give c/(1-zeta) in [0.77, 1.28] and c'/(1-zeta) in [0.75, 1.25]; for q = 257, 1009, 4177 with the largest allowed supports I see c/(1-zeta) in [0.93, 1.07].

**(e) Section 5.** See Section 2 above. Substitution of the old fast variables: the representation n' = n+N.k with |n|,|k| <= L is unique, and a wrong frequency needs |(n,k)| >= N_1/4-L (hand proof; and by enumeration for m = 1, 2, 3). The flux is exactly 0 at the end because the integral of phi is -int Q^D H^D + int Q_K H_K = 0 + 0.

**(f) Toy models.** See Section 6. One stage was computed completely. I could not break it.

**Attacks that failed.**
* *Does the constant in Step D depend on N_1 through theta_D(t,Nt,.)?* No. Lemma 2.3 is applied to theta_D on T x T^m x T^{m_n}, and N enters only through cosets on which Nt is constant.
* *Is S^D well defined, and can a correction create a wrong frequency?* Yes, and no: see (e) and the row (S1) in Section 2. Each cut-off theta, theta_C, theta_D is independent of exactly those variables whose parity decides the sign, or (Step D) the whole forbidden set is corrected at once.
* *Is the flux left over in the transition zone 2 eps_2 <= rho <= 4 eps_2, where the average of XX' is not 0?* The carrier b^G removes Gamma_G there exactly, and it is small because c, c' <= C_1 rho.
* *Can two gadgets act at one point, or a gadget meet the old frozen set or a wall?* No: the sets U_G are disjoint and lie in U, and c, c' vanish near the walls.
* *Is the integral of phi exactly 0?* Yes. For this the kink needs int Q_K H_K = 0, and b was chosen so (it exceeds pi/2 for a while).
* *Are the hypotheses of the lemmas needed?* Yes, which is a good sign: Lemma 2.3 fails for |R| < nu, and also without N_1 >= N_*(L) (non-trivial kernel for N_1 up to about 2L); the bound 3P/100 in Lemma 2.6 fails for P = 3^5; Lemma 3.4 needs the exception at (0,0).

## 4. Second derivations of the two most critical steps

**(A) Lemma 2.3, quantitative, without a limit N_1 -> infinity.** Let nu = nu_P(theta), |R| >= 2nu. By compactness there is delta > 0 such that every P-fibre has at most nu points with theta < delta. Let v be as in the Claim, avg|v|^2 = 1, eps = avg theta|v|^2, and let J(i) be the set of the j with theta < delta at t_0+i/N_1+j/P. So |J(i)| <= nu.
1. Let p(i) = (v_r(i))_{r in R} = P^{-1} sum_j v(i+jN_1/P) V_j. This is the restriction of a C^R-valued trigonometric polynomial of degree at most L to the points i/N_1. The terms with j not in J(i) have mean square at most P eps/delta, so p(i) is close to V(J(i)) in the mean square.
2. One set J_1 is equal to J(i) for at least 2^{-P}N_1 indices i. Let l be a unit functional with l = 0 on V(J_1). Then l(p) is small in the mean square on this set of indices. For polynomials of degree at most L and N_1 >= N_*(P,L) an inequality of Remez type (split the index set into 2(2L+1) consecutive blocks and interpolate at the best point of every second block; these points are separated) gives sup|l(p)|^2 <= C(P,L) eps/delta on the whole circle.
3. p(tau+g/P) = D_g p(tau) with D_g = diag(e(rg/P)). So the same bound holds for l(D_g .), for all g. The common kernel V_0 of all these functionals is invariant under all D_g, so it is spanned by coordinate vectors e_r. If e_r were in V(J_1), then there would be phi, not 0, supported in J_1, with phi-hat = 0 on R without r. But R without r contains a progression of at least nu elements (here |R| >= 2nu is used), and Vandermonde gives phi = 0. So V_0 = 0 and sup|p|^2 <= C' eps.
4. The V_j, j in J(i), are independent. So |v|^2 <= C''(|p|^2+|error|^2) at the points with j in J(i), and |v|^2 <= theta|v|^2/delta at the others. The average gives 1 <= C''' eps with C''' = C'''(P,L,delta).

So the constant depends on theta only through delta, and not on N. QED

**(B) Lemma 3.2 (the exact transport).** Let mu on J^c annihilate all A_0B_0+A_1B_1. As in the paper mu B_0 = p_0 and mu B_1 = p_1 on J^c, with deg p_0 <= s and p_1 with even frequencies of size at most 2s, and p_0B_1 = p_1B_0 identically, since 6s+1 <= P. Consider F = p_0/B_0 = p_1/B_1 as a rational function of z = e(x). The second form is invariant under x -> x+1/2. The first form has poles only among the points z_i. By the invariance the poles lie also among the points z_i+1/2. These two sets are disjoint, so there are no poles on the circle, and none elsewhere, because all zeros of B_0 are on the circle. F is finite at z = 0 and z = infinity, because deg p_0 <= s = deg B_0. So F is constant, mu is constant on J^c, and every phi with phi = 0 on J and sum 0 has the form A_0B_0+A_1B_1. QED

This also shows why one band is not enough: with B_0 alone mu could be any p_0/B_0.

## 5. Findings

None of them affects a proof. Corrected text for all of them was given to the author.

**F1. Line 1119, Section 9.2 (remark on regularity). Imprecise. Seriousness: low.** "In Section 8 square roots of |q| occur instead of those of |h|, and near c_3 also of 1-2h; the bound for the exponent is the same." As an upper bound (at most 1/3) this is true. But the square root of 1-4h^2 is singular at every point with |h| = 1/2, not only at c_3, and also for h = -1/2. If h is smooth near these points (as near c_3 for the solution of Section 7), one gets the exponent min(beta/2, gamma); in general only min(beta/2, gamma/2), which is at most 1/4. Corrected text: "In Section 8 square roots of |q| occur instead of those of |h|, and also of 1-2|h|, which matters where |h| is close to 1/2, for example near c_3. So there we get the exponent min(beta/2, gamma) if h is smooth near the points with |h| = 1/2, and only min(beta/2, gamma/2) in general. Both numbers are at most 1/3."

**F2. Line 232, remark after Theorem 1. Cosmetic.** "(Not used in the proofs.)": the remark is used in Section 9.1 (line 1102). Better: "(Not used in the proofs of the theorems; it is used in Section 9.1.)"

**F3. Line 655, Step B (1). Cosmetic.** Lemma 4.3 is applied with delta_1/2 in place of its delta, and (S4) is needed too (values in [-1,1]). The bounds after it are correct. Better: "By (S4) and (S6) we can apply Lemma 4.3, with delta_1/2 in place of delta, ..."

**F4. Line 861, Step D (1). Cosmetic.** S^D(n+N.k, k_n) = S^C(n,k,k_n) is meant for |n|,|k| <= L and *all* k_n. Say so.

**F5. Line 150, list of letters with two meanings. Cosmetic.** J (a set of indices in Sections 2, 3; the number e_+-e in Section 5.5) and k (a frequency; the function 2h in Section 8) are missing.

Correct but not sharp, no change needed: |X|,|X'| <= 2^{l+2} (2^{l+1} holds); |chi| <= 4/R (3/R holds). Line 1136 "no complete stage was simulated" speaks about the author's tests; this audit did compute one with toy parameters.

Sentences stronger than what is proved: none, apart from the nuance in F1. Gaps that had to be repaired: none.

## 6. Computations (evidence, not proof)

All programs are in the folder `checks/paper-audit-1`.

* **Toy I (exact arithmetic over a prime field; `toy1_exact.py`).** Steps B and C with |K| = 4, sigma = 2, the true gadget R = 8, l = 10, walls on Z/13, labels on Z/5, up to 96 cells and 1920 gadgets, all values n_U = 0,...,4. (5.6), (5.7) exact; Table 2: about 1e5 non-zero coefficients, none on the wrong side; Table 3: about 1e7 non-zero coefficients of 48 gadgets of all four kinds, none on the wrong side; flux 0 at all points; no violation of the claims on the frozen set. Six deliberate mistakes (the coefficients m_1, m_2 of Gamma_G exchanged; type 1 and type 2 exchanged; |K| for n_U; one carrier missing; chi for chi'; mu = 0) are all detected.
* **Toy II (one complete stage A-E, double precision; `toy2_stage.py`, `toy2_stepE.py`).** P = 27, |K| = 2, sigma = 1, R = 2, l = 4, N_1 = 243 and 729, both types of pairs. See the table.
* **Lemma 2.3 for the weight of Toy II (`toy2_uniform.py`).** L = 14 fixed, N_1 = 81, 243, 729, 2187: smallest eigenvalue 3.1e-3, 4.1e-3, 8.7e-3, 8.7e-3 for one sign pattern and 0.137, 0.147, 0.147, 0.147 for another. N_1 = 729 fixed, L = 0,...,44: it falls from 7e-2 to 3e-5. So the constant is uniform in N_1, but not in L. This is what the paper says and needs, since L is chosen before N_1.
* **Section 3.** Ranks modulo a prime for P = 9,...,6561, also with the true s = 136 and 410: the annihilator is one-dimensional. Lemma 3.4 built literally for P = 27: |sum AB - phi| = 6e-13, forbidden coefficients 2e-13.
* **Section 5.8, arithmetic (`sec5_descent_arith.py`).** m = 1, 2, 3: injectivity, (5.13) and the claim in (2) by enumeration in exact integers.

Toy II, results (pattern A: pairs of type 1, pattern B: pairs of type 2):

| N_1, pattern | largest forbidden coefficient after Step B / C / D | product on W_G | int Q^D H^D | sup of phi_0 | Step E: error of sum AB = phi | Step E: forbidden coefficients mod P | flux of the new state |
|---|---|---|---|---|---|---|---|
| 243, A | 9.4e-17 / 2e-18 / 4.3e-17 | 0 | 2e-18 | 0.48 | 1.1e-12 | 9.6e-13 | 8.3e-17 |
| 243, B | 9.4e-17 / 1.9e-18 / 4.3e-17 | 0 | 2.3e-18 | 3.97 | 1.1e-12 | 3.0e-13 | 5.6e-16 |
| 729, A | 3.6e-17 / 1.8e-18 / 3.6e-15 | 0 | 3.6e-17 | 2.63 | 3.2e-11 | 5.3e-12 | 1.4e-16 |
| 729, B | 3.6e-17 / 1.8e-18 / 3.6e-15 | 0 | 1.4e-16 | 7.32 | 3.3e-11 | 3.2e-12 | 5.6e-16 |

All these numbers are rounding errors, except sup of phi_0: a flux of size about 1 is created by the crude Steps A-D with toy parameters, and Step E removes it down to rounding. (In the paper phi_0 is tiny; the toy shows only that the removal is exact and does not depend on smallness.) The smallest frequency (n,k) that can go wrong in Step D is 229-240 for N_1 = 243 (claimed: at least 46.75) and 685-699 for N_1 = 729 (claimed: at least 138.25).

Limits of the toys. Sizes are not represented (R and L are tiny, so (S4) and (a), (b) cannot be seen; in Toy II L grows with N_1, which is not the order of the paper). The labels u occur only in Toy I. The groups are finite, so smoothness is not tested. The sizes rest on the hand proof of 5.7(5).

## 7. Sources (read at the cited places)

All quotations and attributions that I could check are correct.
* Bourgain-Kozma, arXiv:math/0612192v1 (7 December 2006): the question in the introduction, the statement on de Leeuw-Kahane-Katznelson in "About the proof", Korevaar's theorem in the introduction.
* Tao-Zou, arXiv:2612.23661v1 (15 December 2026): Theorem 1.1, Theorem 1.2(i), "Circle-valued maps on the line", "Passage to the circle", beginning of Section 3, Section 4.3.
* Eriksson, AIRR ARR-2026-661T1SYYZ48Q8VYP v1 (14 December 2026): Theorems 1 and 2, last sentence of the abstract.
* Brezis, author's copy: Open Problem 2, Corollary 3. Buckmaster-Vicol, arXiv:1901.09023v2: (4.3), (4.4). Kozma-Nitzan, arXiv:1210.6383v2: Section 3, Lemma 2. The repository paper [Iv] of 29 December 2026: Theorem A, Corollary 1.

The result does not contradict the known obstructions: Kahane and Tao-Zou need Hölder exponents above 1/3, and the paper claims only continuity; bounded variation of f-g or f+g and eventually periodic signs are excluded, and Section 9.1 shows correctly that the construction has neither. A search (arXiv listing and web, 30 December 2026) found no earlier answer to the question; Eriksson's abstract still calls it open. This is not a complete search of the literature.

## 8. Is the paper readable?

Yes, for an expert who sees it for the first time. The reduction, Table 1 (order of choices), Tables 2 and 3 (signs), Table 4 and the notion of a design object make the induction checkable. The densest parts are 5.6(4)-(6) and 5.7(1)-(5); there one needs paper and pencil. One orienting sentence at the beginning of 5.7(1) would help (optional): *on a pair of type 1 the large parts are the even part of x^B (about c q_0) and the odd part of y^B (about c' h_0); they get the factors X and X', whose product has the average 0 for rho >= 4 eps_2, and the small parts get the factor Psi, which is 0 on the new frozen set.* Superfluous, but correct and harmless: the remark after Lemma 2.3. The constants C_1 and R_* are astronomically large; this does not matter for the theorems.

## 9. Limits of this audit

No formal verification. The author and the auditor are both AI systems and may share blind spots; if a human expert has little time, I would ask him or her to read Lemma 2.3, Lemmas 3.2-3.4 and Sections 5.6-5.9 first. The numerical results are evidence and not proof. The priority statement ("as far as we know it is new", Section 0.4) was only spot-checked. The statements about the author's own tests (Section 9.3) and about the history of the text (Provenance) cannot be checked from the paper.
