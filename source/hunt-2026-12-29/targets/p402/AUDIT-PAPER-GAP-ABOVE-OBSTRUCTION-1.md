*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper `papers/p402-essential-spectral-gap-above-obstruction.tex`, and that had audited another part of `NOTE-GAP-ABOVE-OBSTRUCTION.md` before. The part of this auditor: Sections 2 to 5; Sections 6 to 15 were checked by hand, too, and Sections 1 and 16 were read. The report is about the version of the paper before the corrections (43 pages, sha256 of the .tex `08c927f9b8c1f68d2024abc5b67053d8829baa438799bf54888afb98293a13a3`); numbers of lines refer to that version. It found no wrong statement. F1: the ball that contains the limit set and the poles of the maps was not normalised, so that the exponent in Lemma 9.5, and with it the number ε of Theorem 1, could have depended on the group; in the published version it is the closed unit ball (Section 3.1). F2: the end of the proof of Proposition 5.1 used three facts without saying so; they are written out. F3 and F4: more exact references. F5 to F7: a sentence and a clause were added, and a list of uses was completed. The second derivations in Section 5 of the report are not used in the paper; it refers to (I) at the end of the proof of Proposition 5.1. The programs are in `checks/paper-gap-above-obstruction-1/`. No human has checked the paper or this report. sha256 of the original report: `494e168a78579937c92ae536ec2e14e219627398adf01123cfc9192a6b4a775d`.*

# Audit A of `p402-essential-spectral-gap-above-obstruction.tex` (v1): Sections 2 to 5 line by line, the rest as a reader

31 December 2026. Written by an AI agent. No human has checked this.
Object: `papers/p402-essential-spectral-gap-above-obstruction.tex`, version before the corrections, .tex sha256 `08c927f9b8c1f68d2024abc5b67053d8829baa438799bf54888afb98293a13a3`, PDF with 43 pages, sha256 `4633d9d8ccc90a200ec8c9f51eb80634b4719309a6a31cea36834a89c57b2f5c`. "l. 123" is line 123 of the .tex. Greek letters are written out as in the .tex (varrho, varkappa, varpi, varsigma, vartheta).

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.** I found no numbered statement that is wrong, and no wrong sign or exponent. **One omission has to be repaired before the main claim is proved as stated (F1):** the exponent N of Lemma 9.5 is said to depend only on d, but the proof uses compactness on the ball B\_0, and B\_0 depends on Gamma. N enters the choice of eps(d, alpha\_\*), so as written the paper does not prove that eps is independent of Gamma. One sentence in Section 3.1 (after a similarity, B\_0 is the closed unit ball) closes this completely. I do not call it a GAP because the statement is true and the repair is one normalisation. The other findings are about citations and about reasons that are not given.

| Statement | Verdict |
|---|---|
| (2.1) to (2.5), Lemma 2.1 (Moebius maps, products) | VALID |
| (2.6) to (2.9), Lemma 2.2 (the space V, the lift) | VALID |
| Section 2.3: kappa, bracket, Ad; Lemma 2.3 (norm of Ad) | VALID |
| (2.10), (2.11) (chords, covariance) | VALID |
| Section 3.1 (normal position), (3.1), (3.2) | VALID (citation: F3; the normalisation missing in F1 belongs here) |
| Lemma 3.1 (counting) | VALID |
| Lemma 3.2 with (3.3), (3.4) (points near a subspace) | VALID |
| Section 4.1: (4.1), counting of words, (4.2) | VALID |
| Section 4.2: (4.3) to (4.6) | VALID |
| Section 4.3: (4.7), Lemma 4.1 | VALID |
| Section 4.4: windows, admissible sets, (4.8) | VALID |
| Proposition 5.1 with (5.1) to (5.8), Steps 1 to 5 | VALID (the end of Step 5 leaves out three short reasons: F2) |
| **Sections 2 to 5 together** | **VALID WITH MINOR FIXES** (F2 to F4) |
| Proposition 6.1 | VALID |
| Theorem 2; Proposition 7.1; Lemmas 7.2 to 7.6 | VALID |
| Proposition 8.1 | VALID |
| Lemmas 9.1 to 9.4 | VALID |
| Lemma 9.5 | VALID WITH MINOR FIXES (F1) |
| Lemma 10.1 | VALID |
| Proposition 11.1, Claims 1 and 2, Lemmas 11.2, 11.3 | VALID (that eps\_\* and N\_0 depend only on d and beta needs F1) |
| Propositions 12.1, 12.4, Lemmas 12.2, 12.3 | VALID |
| Proposition 13.1, Lemmas 13.2, 13.3 | VALID |
| Lemmas 14.1, 14.2, 15.1, 15.2 | VALID |
| Theorem 1 | VALID WITH MINOR FIXES (F1) |
| Corollary 1 | VALID WITH MINOR FIXES for d >= 5 (only F1, through Theorem 1). For d \<= 4 it quotes other texts, which I did not check |

I checked Sections 2 to 5 line by line, with exact and numerical tests and second derivations. I re-derived Sections 6 to 15 by hand (11 to 15 twice), with exact tests only for Section 9. I read Sections 1 and 16.

*Independence.* I fixed my opinion on all parts before I opened a public note. In earlier tasks I audited other parts of two of the notes (Section 5 of the note on even dimensions; Sections 3 and 4 of the note above the obstruction), so for Sections 11 to 14 I was not a fresh reader; for Sections 2 to 5 I was.

*Comparison with the notes, afterwards.* Because of F1 I compared Sections 3 and 4 of the paper with the places in the notes from which they come, and searched the notes for other normalisations and hypotheses. Only the sentence of F1 was lost. Lemma 3.2 has a new proof and a better exponent (alpha/4; the note has alpha/8). The notes assume in the passage to resonances that Gamma preserves the orientation. The paper does not need this: from Section 2 to Section 15 only O\_gamma in O(d) is used, never SO(d) or the sign of a determinant.

## 2. Findings

**F1 (Lemma 9.5; l. 1110, 1113, 1130, 1201; cause: Section 3.1, l. 343). Must be fixed. The repair is complete.**
- *What is wrong.* l. 1110 and 1113 say that N, and all exponents of Section 9, depend only on d. In items (d), (e), (f), (h) the compact sets Xi contain the variable y or x in B\_0. By l. 343 the centre and the radius of B\_0 depend on Gamma. So it is not true that there are "finitely many triples (Xi,f,g) for every d" (l. 1130), and compactness gives an exponent that may depend on Gamma. (In addition, l. 1201 says that C of Lemma 9.5 depends only on d and beta, while l. 1110 lets it depend on the radius of B\_0; in fact it depends on the centre, too.)
- *Why it matters.* N decides how large Q\_0 must be in (11.1) ("F-small", l. 1424; also l. 1504 and 1537). So it enters all exponents there, then k, eps\_5, eps\_6, N\_0, eps\_\* and eps(d, alpha\_\*); l. 1695 says so itself. The independence of eps from Gamma is the main claim of Theorem 1.
- *Why the statement is true.* The lift M of a similarity x -> Rx + x\_0, that is M v(x) = R^(-1) v(Rx + x\_0), preserves fB, and L\_(Rx+x\_0) Ad(M) = R L\_x (exact test t6). So M carries over all relations of Lemma 9.5, and the errors change only by factors that depend on B\_0. Hence N and the power of 1/nu that belong to the unit ball work for every ball.
- *Repair.* Add to l. 343 (and adapt l. 239, 1110, 1113, 1130):

> After a further conjugation by a similarity x -> Rx + x\_0 of R^d, which maps p\_gamma, q\_gamma, Lambda to the corresponding objects of the new group and multiplies all lambda\_gamma by R^2, we may assume that B\_0 is the closed unit ball. So B\_0 does not depend on Gamma; this is used in Section 9.4, where exponents are obtained from compactness.

  Poles and the numbers alpha\_j do not change. Then the sets Xi depend only on d and p, and N and C only on d; l. 1201 is correct as it stands.
- *Other exponents.* I looked for the same defect everywhere and found it nowhere else. The exponents in Sections 5, 6, 8 and 10 and in Proposition 12.1 are explicit. In Section 7 the inequality of Lojasiewicz is used for finitely many algebras up to conjugation by O(d), by (A1), and C\_0 enters only through "varsigma small". The other exponents in Sections 11 to 15 are explicit or come from Lemma 9.5.
- *The public note is correct here.* After I had written this down I opened `NOTE-GAP-ABOVE-OBSTRUCTION.md`. Its Section 1.2 contains the missing sentence ("After a similarity the ball B\_0 ... is the closed unit ball"). It was lost on the way to the paper.

**F2 (l. 579 to 584, end of the proof of Proposition 5.1; minor, should be fixed).** Three facts are used without being said.
1. The equation R(s;z,w) = sum over gamma of G\_s(dist(gamma z,w)) is the method of images only for large Re s. For delta \< Re s it holds by analytic continuation: if delta \< Re s \<= d/2, then R(s) is not the L^2 resolvent.
2. The last formula was derived for Re s > delta. It has to be said that both sides continue to D\_T, so that it represents R(s;z,w) there away from poles.
3. The reason why the coefficients of the principal part have smooth kernels.

Text for l. 584 instead of "The first sum is finite, ... For a pole in D\_T they would vanish for z not in Gamma w, hence everywhere.":

> (The first equation is the method of images for large Re s; it holds for Re s > delta by analytic continuation.) The first sum is finite, and the second term is holomorphic in D\_T; so the last formula gives the kernel of R(s) for all s in D\_T that are not poles. The coefficients A of the principal part of R(s) at a pole s\_0 satisfy (Delta - s\_0(d-s\_0))^k A = 0 for some k in both variables, so they have smooth kernels. For a pole in D\_T they would vanish for z not in Gamma w, hence everywhere.

Section 5 (I) below is an independent proof of the same step that needs no kernels of residues.

**F3 (l. 349, citation of Sullivan; minor).** `\cite[Theorem~7]{Su}` should be `\cite[Theorems~7 and~8]{Su}`. Theorem 7 (p. 180 and 181) is about the Hausdorff measure of the limit set. That mu is this measure (up to a density bounded above and below in our coordinates) is Theorem 8. The statement (3.2) is correct; the proof of Theorem 7 on p. 180 even shows it directly for mu.

**F4 (l. 161, citation of [DZ16]; minor).** `see \cite{DZ16} and the references there` should be `see \cite[Section~4.2]{DZ16} and the references there`. The continuation of R(s) with poles of finite rank, in all dimensions, is (4.13) of arXiv:1504.06589v3.

**F5 (l. 466, after (4.8); optional).** A reader may ask whether S(Q;u,v) depends on the choice of Q^-, Q^+. It does not: for a word m for which both sections are non-empty they are determined by Q, and for the other m the integral is 0.

**F6 (l. 497; optional).** Say why sigma > 0 is needed: w\_a does not vanish near infinity, so |a'(z)|^s has to be bounded there. (sigma > 0 is used once more in Step 5, for F\_{s,w} in the space B. The condition N\_0 >= 1/delta serves only for sigma > 0.)

**F7 (l. 1691, Section 16.1; optional).** The list of the places where (3.4) is used is not complete: Step 2 of Section 13 (l. 1543, "As in Case II of the proof of Lemma 11.2") uses it, too. And (3.3) is also used in Step 0 of the proof of Proposition 12.1 (l. 1369) and for (Z2) (l. 1612).

**F8.** In the version that I read two places were left open for later additions (l. 225 and l. 1706-1707).

## 3. Four groups of questions, (a) to (d)

**(a) Section 2.** (2.1) to (2.11) and Lemmas 2.1 to 2.3 are correct, with the stated signs and with the correct order of the factors in O\_{g1g2} = O\_{g1} R\_e O\_{g2}, also if O\_gamma reverses the orientation. The proof of Lemma 2.1 is complete: |x|^2 gamma'(x) R\_x -> lambda O for |x| -> infinity. In Lemma 2.3 the term with lambda^(-2) vanishes because it is l(omega) l(omega\_bar) v(p) ^ v(p) = 0. Exact tests: Section 6, t1.

**(b) Section 3.**
- *Normal position.* delta \<= d/2 \< d, so Lambda is not the whole sphere, and infinity can be moved into the domain of discontinuity. Its stabiliser is finite, hence trivial. A neighbourhood |x| > R\_1 of infinity is disjoint from its translates; this gives |p|,|q| \<= R\_1, and lambda\_gamma = |x-q||gamma x-p| \<= C at a point with |x| of size R\_1.
- *Measure.* (3.1) is the conformal property for the Euclidean metric; it holds because the density between the spherical and the Euclidean metric is bounded above and below near Lambda, and mu is changed accordingly.
- *c\_Gamma* is restricted exactly twice: in (4.2), where c' is independent of c\_Gamma, so there is no circle; and by 4 c\_Gamma \<= 1/(C\_1(C\_1+3)) in Section 5.1. It depends only on Gamma.
- *Lemma 3.1.* Correct for all t in (0,1]. For orientation reversing gamma nothing changes.
- *Lemma 3.2.* Both cases are correct. If n\_1 \< eps^(1/2), the set is in a ball of radius C eps^(1/4). If n\_1 >= eps^(1/2), S\_1 is nondegenerate of signature (1,k-1), k = dim S\_1; its isotropic lines form a round (k-2)-sphere (two points for k = 2, nothing for k = 1), and every x of the set is within C eps^(1/4) of it. The subspaces that are nearly degenerate are the dangerous ones; test t5 attacks them.
- *The hypothesis* alpha\_(p-1)(Gamma) >= alpha\_\* is used exactly in this form: one takes alpha in (4 alpha\_\*/5, alpha\_\*), so alpha \< alpha\_(p-1)(Gamma) and alpha/4 > beta. That alpha\_(p-1)(Gamma) is a supremum, perhaps not attained, does no harm.
- *Groups that are not Zariski dense* are really allowed. Sections 2 to 5 use only (3.3) and (3.4). These exclude that Lambda lies in a round (p-1)-sphere, because then alpha\_(p-1)(Gamma) = 0. Lambda may lie in a round sphere of dimension p or larger.

**(c) Section 4.** There is no stopping rule in this version: every letter has a size between r/C\_1 and C\_1 r, and the words have fixed lengths. (4.1) follows by induction from Lemma 2.1; the constants grow with the length, which is \<= 9 N\_0. Every gamma has at most C representations as a weak word of a given length, so Lemma 3.1(a) gives the counting of words. (4.2) is correct, also for words of one letter, where both conditions concern the same letter; each letter costs at most a constant factor. (4.3) to (4.6) are correct; the powers r^(-2a) and r^(-4a) are what (4.4) gives. (4.7) and the statement on y\_i and p\_(e\_(i+1)...e\_n) are correct. Lemma 4.1 is correct; the number of words l for given z is bounded because all q\_l are within C r^i of z. In (4.8) the size of T lambda\_m is r^(-K'), and the distances are >= c\_Gamma/3.

**(d) Section 5.**
- *What is proved.* No poles with Re s >= delta - eps and |Im s| >= T\_0. *Is it the same notion as in Theorem 1?* Yes: for every eps\_1 > 0 the poles with Re s > delta - eps + eps\_1 lie in the compact set delta - eps \<= Re s \<= delta, |Im s| \<= T\_0, so they are finitely many, and i(Gamma) >= eps in the sense of the definition in Section 1.
- *Why no theorem on the continuation of the kernel is needed.* The formula in Step 5 itself continues the kernel to D\_T. The theorem quoted from [DZ16] only says what a pole is. The finite rank of the residues is not used.
- *The operator L\_s on Lipschitz functions.* Bounded and holomorphic in s: Z is convex, so the gradient bounds of Step 1 are global Lipschitz bounds; near infinity one needs sigma > 0 (F6); near q\_a the weights vanish. The norm with T^(-1) Lip is the correct one, because |s| \<= 3T.
- *Elliptic elements* do not exist (torsion-free). *Orientation reversing elements* are covered, since O\_gamma is in O(d) everywhere. Test t4 contains such a generator.
- *Inequalities.* 6K+1 \<= N\_0 is used only for T lambda\_m^2 \<= C r^(N\_0-2K') \<= C r^(N\_0-6K) \<= C r (K' \<= 3K), and then lambda\_m \<= C r is clear. N\_0 >= 1/delta is used only for sigma > 0: eps \<= 1/(20 N\_0) \<= delta/20. Exponents in Step 3: 1.01 (8N\_0+2)/N\_0 \<= 8.37 \<= 9 for N\_0 >= 7, and T^(-eps\_\*), r \<= T^(-20 eps); so the norm of L\_s^(8N\_0+2) is \<= C T^(9 eps) \* 3 T^(-20 eps) \<= 1/2.
- *Step 2* is the critical step; the phase has the correct sign and the correct factor 2. Second derivation: Section 5 (II); numerical test: t2.

## 4. On what the constants depend

*Sections 2 to 5.*

| Constant | Depends on |
|---|---|
| C' in Lemma 2.3 | C, d, the ball |
| (3.2), C\_1, c\_Gamma | Gamma |
| Lemma 3.1 | Gamma, varsigma |
| Lemma 3.2, (3.3), (3.4) | Gamma, alpha (or alpha\_\*), p |
| (4.1) to (4.7), C\_2, Lemma 4.1 | Gamma, N\_0 |
| (5.2) and the bounds of w\_a | Gamma |
| (5.5) | Gamma, N\_0; uniform for s in D\_T and T large |
| (5.6) | Gamma, N\_0, K, C\_3 |
| eps in Proposition 5.1 | eps\_\*, N\_0 only |
| T\_0 in Proposition 5.1 | Gamma, N\_0, K, eps\_\*, C\_3, T\_1 |

So the gap eps does not depend on Gamma beyond the numbers eps\_\*, N\_0. The uniformity in Theorem 1 is not lost in Section 5.

*Sections 6 to 15.*

| Statement | Exponents and integers depend on | Other constants, "large" and "small" depend on |
|---|---|---|
| Proposition 6.1 | d, beta | Gamma, N\_0 |
| Theorem 2 | k, eps\_5, eps\_6: d, varkappa, varpi, eps | M\_0: also C\_0 |
| Proposition 7.1; Lemmas 7.4, 7.6 | d, varkappa and the given exponent | also C\_0 (Lemma 7.4: and k) |
| Lemmas 7.2; 7.3; 7.5 | explicit | none; d; d and C\_0 |
| Proposition 8.1 | those of Theorem 2 | T large: Gamma, N\_0, not the functions that define Q |
| Lemma 9.5 | N and the power of 1/nu: d, **with F1** (as written: also B\_0, hence Gamma) | C: d with F1 |
| Lemma 10.1 | explicit in D\_0 | C\_0, D\_0 |
| Proposition 11.1 and Sections 11 to 15 | all numbers in (11.1), k, N\_0, eps\_\*, Q\_1 to Q\_4: d and beta, with F1 | T large: Gamma, beta |

I found no constant that is used before it is chosen. The order (11.1) covers every inequality between exponents that I met in Sections 11 to 15.

## 5. Second derivations

**(I) Steps 4 and 5 without kernels of residues.** Let phi be in C\_c^infinity(H^(d+1)) and phi\_Gamma = sum over gamma of phi o gamma. These functions are all of C\_c^infinity(M). For Re s > 0 let u\_s(z) = int G\_s(dist(z,w)) phi(w) dw and v\_s = h^(-s) u\_s. With N = |x\_z-x\_w|^2 + h\_z^2 + h\_w^2 one has h\_z^(-s) G\_s = c\_d Gamma(s) h\_w^s N^(-s) F(s/2,(s+1)/2; s-d/2+1; 4 h\_z^2 h\_w^2/N^2). So v\_s is smooth up to h = 0, bounded with bounded gradient, i.e. in the space B, and holomorphic in s for Re s > 0.
Let U\_s = sum over gamma of u\_s o gamma = h^s P\_s v\_s; it converges for Re s > delta and is holomorphic there. There is a compact subset D of Z u {infinity} minus Lambda whose translates cover this set, and on D one has |U\_s| \<= C (h/(1+|z|^2))^sigma. So U\_s is in L^2(M) if 2 sigma > d. As (Delta - s(d-s)) U\_s = phi\_Gamma, U\_s = R(s) phi\_Gamma for Re s > d. By analytic continuation R(s) phi\_Gamma = h^s P\_s v\_s for Re s > delta. So there is no pole in Re s > delta.
In D\_T, (5.8) gives R(s) phi\_Gamma = h^s q\_s (1-L\_s)^(-1) v\_s for Re s > delta. The right side is holomorphic in D\_T with values in L^infinity\_loc. So all coefficients of the principal part of R(s) at a point of D\_T vanish on C\_c^infinity(M). They are continuous from L^2\_comp to L^2\_loc, so they are 0. This proves the statement without the cut-off chi\_0 and without elliptic regularity.

**(II) Step 2, the phase, only from the identity (2.3).** Let g = l m R, x = p\_R, y = l(y'). Then p\_g = l(m x) and lambda\_g = lim |xi|^2 |g'(xi)| = |l'(m x)| |m'(x)| lambda\_R. By (2.3) |y-p\_g|^2 = |l'(y')| |l'(m x)| |y'-m x|^2. So

|(g^(-1))'(y)| = lambda\_g |y-p\_g|^(-2) = |l'(y')|^(-1) |m'(x)| lambda\_R |y'-m x|^(-2), |m'(x)| = lambda\_m |x-q\_m|^(-2).

This is the formula on l. 533, without Lemma 2.1. Let m x = p\_m + lambda zeta, zeta = O\_m J(x-q\_m), lambda = lambda\_m, and f(lambda) = log |y'-p\_m-lambda zeta|^2. Then f'(0) = -2 \<J(y'-p\_m), zeta> and f'' = O(1), so

|y'-m x|^(-2s) = |y'-p\_m|^(-2s) exp(2 s lambda \<J(y'-p\_m), zeta> + O(|s| lambda^2)).

With s = iT + O(1) the phase is +2 T lambda\_m \<J(y'-p\_m), O\_m J(x-q\_m)>, as in (4.8), and the error is O(lambda + T lambda^2) = O(r). The powers of r add up: k\_0 + u from alpha\_m, v - u from lambda\_m, n - v from beta\_m, together m(sigma - delta).

**(III) Lemma 3.2 without the number n\_1.** Let E = S\_1^[eps]. If diam E \<= C\_0 eps^(1/2), E lies in a ball. Otherwise for every x in E there is x\_1 in E with |x-x\_1| >= C\_0 eps^(1/2)/2. Choose omega, omega\_1 in S\_1 within eps of v(x), v(x\_1). For the form fB of Section 2 we have fB(omega,omega), fB(omega\_1,omega\_1) = O(eps) and fB(omega,omega\_1) = |x-x\_1|^2 + O(eps). For large C\_0 the equation fB(omega+tau omega\_1, omega+tau omega\_1) = 0 has a root |tau| \<= C eps/|x-x\_1|^2, which is small. So omega + tau omega\_1 is a multiple of some v(y) in S\_1, and |y-x| \<= C|tau||x-x\_1| + C eps \<= C eps^(1/2). This gives the lemma, even with alpha/2 in the place of alpha/4. (Not needed for the paper.)

**(IV) Lemma 2.3 by singular values.** In a Euclidean norm on V that is invariant under a maximal compact subgroup of O(fB), the lift of gamma has the singular values e^t, 1, ..., 1, e^(-t). So Lambda^2 of it has the largest singular value e^t, the same as the lift itself and as its inverse. With (2.9) the norm is \<= C'/lambda.

## 6. Tests

Programs and outputs are in `checks/paper-gap-above-obstruction-1/`. Numerical evidence is not proof; no step of the audit depends on it.

| Test | What was compared | Result |
|---|---|---|
| t1 (exact rational arithmetic; d = 1, 2, 3, 5; half of the maps reverse the orientation) | (2.1) to (2.11), Lemmas 2.1, 2.2, 2.3, bracket, kappa, Ad = conjugation, data of the inverse, signature | all identities exact in 42 cases each; lambda^2 Ad(gamma) is a polynomial in lambda without the terms lambda^0 and lambda^4, so Ad has no lambda^(-2) term |
| t2 (700 digits; d = 1, 2, 3, 5; N\_0 = 7, K = 1, words with 57 letters, all 69 windows, T = r^(-7)) | the power \|(jg)'(z)\|^s from the chain rule against the product with the phase of (4.8) in Step 2 | error/r stays bounded for r from 1e-2 to 1e-6 (at most 9.153); without the phase, or with the opposite sign, the quotient differs from 1 by more than 0.1 in at least 63 of 69 windows |
| t3 (d = 1 to 7) | formula for G\_s: differential equation, singularity at rho = 0, closed form for d = 2, recursion in d, smooth formula for h^(-s) G\_s | relative errors \<= 1.7e-40 (equation), 2.7e-40 (closed form, recursion), 6e-30 (smooth formula); the ratio to the leading singular term at rho = 0.02 is 1 up to 3 percent |
| t4 (Schottky group in Isom(H^3), one generator reverses the orientation, delta about 0.36, 4372 elements, 28 letters) | P\_s(L\_s F) = P\_s(Psi F), which is (5.8), and the last formula of Step 5, for three values of s with Re s > delta | relative errors between 5.4e-15 and 2.0e-11 for the first, between 1.9e-12 and 7.9e-10 for the second |
| t5 (d = 2, 3, 5; eps from 1e-2 to 1e-10; 1500 random subspaces for each pair, many nearly degenerate; 437 to 901 of them with sample points to test) | the geometric part of Lemma 3.2 for points of the unit ball | first case: all points within 2.2 eps^(1/4) of one of them; second case: distance to the sphere \<= 0.096 eps^(1/4), and decreasing |
| t6 (exact rational arithmetic; d = 2, 3, 4, 5, 7 for the identities) | (9.3), (9.4), (9.5); Lemma 9.1(d); Lemma 9.4 for d = 3p+2; the lift of a similarity in F1 | identities exact in 35 cases, Lemma 9.1(d) in 22; for d = 3p+2, p = 1, 2, 3, the orthogonalities excluded by Lemma 9.4(a) and (c) do occur, so d \<= 3p+1 is sharp there; the relations for the similarity exact in 15 cases (d = 2, 3, 5) |

t4 does not test the continuation to Re s \< delta.

## 7. Literature

Read at the source: Sullivan 1979, Theorems 7 and 8 (Numdam); Dyatlov and Zahl, arXiv:1504.06589v3, Section 4.2, (4.13). Outside my part I also compared the quotations in Section 7.2 with the cited versions, including the definitions: (Q1) with arXiv:1806.06375v3, Theorem 2.3; (Q2) with arXiv:2305.00527v3, Theorem 11.10 (the form in the paper follows with eps' = 1); (Q3) with arXiv:1611.09639v2, Lemma 10, Theorem 13, Lemma 30. All agree. I did not see the book [TV].

## 8. The rest of the paper: what I checked by hand

No error except F1 and the incomplete list F7. The places where an error seemed most likely:
- *Section 6.* The word b\_3 has at least 252 L\_0 xi\_1 letters. The matrix has d+3 rows and rank \<= d+2. In the determinant the exponent 1/32 stands against 7/8 + 7/(32 L\_0).
- *Section 7.* (A1) to (A4); the hypotheses of (Q1); the order of the constants (eps\_3 after s and eps\_4, k\_1 after eps\_3, eps\_6 after k\_1) has no circle; one convex body for many pairs in Lemma 7.6.
- *Section 8.* (12k+7)K' \<= 57kK \<= N\_0; 64(d+3) \<= K eps\_5/10; c\_\* \<= min(eps\_5, eps\_6, varpi)/8 is enough in all three places; the order of the reflections and of the matrices O in the linearisation; (4.2) is used with c\_Gamma/2.
- *Section 9.* (9.3) to (9.5) and Lemma 9.3; the ranks in Lemma 9.4; continuity of n(B)g\_1 on the closures of the sets of a given type.
- *Section 10.* Lemma 10.1 (a) to (c) with the nodes from the top downwards.
- *Section 11.* It satisfies the hypotheses of Proposition 5.1: 6K+1 \<= N\_0, N\_0 >= 1/beta >= 1/delta, C\_3 independent of T, all windows with K' = K or 3K and v \<= 4N\_0. Also 6L \<= 2K, both cases of Lemma 11.2, and the sign and the lower bound in Lemma 11.3.
- *Section 12.* In Proposition 12.1: r^s \<= vartheta^(p+8), R\_0 \<= C r^(-2s), iota \<= C r^(-7s) eps. The levels suffice, since 2(D-1) \< m = 2D. There are at most varrho^(-3 c\_sharp) classes in Lemma 12.3.
- *Section 13.* The chain of short steps, in particular that Step 1 has no loss that accumulates, and the space Z\_1 in Step 2.
- *Section 14.* The order A, ..., A, B, ..., B; both cases of Claim 1 and the mirror image; p+2 \<= dim Z\_(d+2) \<= ... \<= dim Z\_0 \<= d+2 gives two equal neighbours; the length 2l+(d+1)s \<= L.
- *Section 15.* a\_1^(-1) h\_j w a\_3 = h^\*; both contradictions with Lemma 9.5(g); Claim 2 also if j = u or j + s\_1 = v.

## 9. Readability

Sections 2 to 5 are dense, but complete and in the right order. An expert can read them once from the beginning to the end. Such a reader will stop at two places: at the end of Step 5 (F2), and in Section 9.4 at "exponents only on d" (F1). Nothing in Sections 2 to 5 is superfluous.

## 10. What this audit does not cover

No numerical tests for Sections 6 to 8 and 10 to 15. (Q1) to (Q3), Sullivan's theorems and the meromorphic continuation of R(s) were compared with the sources but not proved again. Corollary 1 for d \<= 4 and the credits in Sections 1 and 16 were read, not checked.
