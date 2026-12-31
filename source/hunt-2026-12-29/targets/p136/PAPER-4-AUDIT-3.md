# Audit 3 of "p136-drift-of-actions-non-local-perturbations" (43 pages)

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026, that had no part in writing the paper; the same agent had written the second report on the third paper on this problem. No human has checked the paper or this report. The object is the paper `papers/p136-drift-of-actions-non-local-perturbations.tex` in the version before the corrections (43 pages, sha256 of the .tex `2d8c15d7646ca8b4...`); line numbers refer to that version. The part of this auditor: the abstract, Sections 1, 5, 6 and 7, the Provenance and the bibliography, and after that also Lemma 2.2, Lemma 2.4(b) and Step 6 of the proof of Proposition 4.5. All findings are carried out in the published version, partly in other words. The programs are in `checks/paper-4-audit-3/`. sha256 of the original report: `d7ef770e682228df3cc218c339c11f0e263c1e151fb6bc7907533242de3dfa1d`.*

Part: Sections 5 and 6 (NLS, Benjamin-Ono) with Theorems 3, 4, 5 and Corollary 6, the abstract, Sections 1 and 7, Provenance, bibliography; Proposition 3.3 as a statement. The whole paper was read.

Added to this part later: Lemma 2.2, Lemma 2.4(b) and Step 6 of the proof of Proposition 4.5, with a derivation of every estimate. Second pass through these three passages: Section 10.

Object: the .tex with sha256 2d8c15d7646ca8b497b9069ac135daccae63a9fc01381f5d9277a2d7ae99fed1 (checked). Line numbers refer to this file. Date: 31 December 2026.

The public notes (Parts 6 to 9) and their audits were opened only after I had formed my own opinion on my part.

## 1. Verdict

**Paper as a whole: VALID WITH MINOR FIXES.**

I found no error in any proof. The findings concern sentences of the introduction, credits, two editorial remains, and a degenerate case in the wording of Lemma 2.2(ii). No theorem and no constant has to be changed.

### Passages that follow arguments of the other auditors (short form of Section 10)

| Passage | Verdict | Constants |
|---|---|---|
| (c) Step 6 of the proof of Prop. 4.5, l.1089-1145 | **VALID** | j\_1 (about 2^46), C\_1 and the bound for kappa are absolute |
| (a) Lemma 2.2 with its proof, l.362-387 | **VALID WITH MINOR FIXES** (finding 11: the proof is correct, the statement (ii) needs "of positive length" and no pauses) | none except those of (A2) |
| (b) The weights in Lemma 2.4(b), l.456-498 | **VALID** | c\_1 = 160^-4 absolute; the weights and K enter only through K\_c |

All three were read twice; none was left out. Details in Section 10 and in `checks/paper-4-audit-3/DERIVATIONS.md`.

How far each part was checked:
- *Sections 5, 6, Theorems 3 to 5, Corollary 6:* re-derived line by line, partly tested by exact computation.
- *Section 4 (not my part):* the signs, the formulas and the chain of estimates were re-derived, the numbers computed; the analyticity statements in (W1) and in "Variation of the actions" (l.965-969) were only read.
- *Sections 2 and 3 (not my part), except the statement of Prop. 3.3:* Lemma 2.2, Lemma 2.4, (N1), (N3) and Lemma 3.2(b) were derived for the three passages which were added later. The rest was read critically, not re-derived. My verdict on the whole paper relies there on the other auditors.

### Statements of my part

| Statement | Constants depend on | Verdict |
|---|---|---|
| Prop. 3.3 (as a statement) | eps-threshold: A, q and the functions rho, kappa, beta of eps. Exponent 45(A+1)beta explicit | VALID; hypotheses hold in all three applications (Section 3) |
| Theorem 3 | F: nothing (one F for all p). C(p), C\_p, eps\_p: only p | VALID |
| Theorem 4 | F: nothing. u\_0^\*: kappa. eps\_0: kappa (last sentence: also s). C in (1.10): absolute. C(s): s | VALID |
| Theorem 5 | G\_omega: omega, E (and F). eps\_k, t\_k, n\_k: u\_0 | VALID |
| Corollary 6 | the set: only E; one set for all a, b, C | VALID |
| Lemma 5.1 | r\_0, C absolute | VALID |
| Remark 5.2 | - | VALID |
| Lemma 6.1 | growth constant C(R), R = norm in h^0; C' in (b) on the two solutions | VALID |
| Lemma 6.2 | no constants, exact | VALID |
| Prop. 6.3 | eps\_0: kappa and the choice of rho; T and P do not depend on nu, N', zeta^low | VALID |
| Remark 6.4 | delta\_R, M\_R: R, N | VALID |
| Abstract | - | VALID WITH MINOR FIXES (finding 9) |
| Section 1 (text) | - | VALID WITH MINOR FIXES (findings 1 to 8) |
| Section 7 | - | VALID WITH MINOR FIXES (findings 7, 9) |
| Provenance | - | VALID WITH MINOR FIXES (finding 12) |
| Bibliography | - | VALID WITH MINOR FIXES (findings 5, 6) |

No constant is used before it is chosen. In Theorem 5 the order is: v, delta, s'; then N', zeta^low; then nu; then rho; then kappa (independent of eps); then eps. This is right, because T and P do not depend on nu.

### Statements outside my part

| Statement | What I did | Result |
|---|---|---|
| Theorem 1, Corollary 2 | deduction from Props. 3.3, 4.5 re-derived, numbers of 4.10 computed | no error found |
| Lemmas 4.1, 4.2, 4.4, 4.6 | re-derived; 4.6 also computed exactly and tested numerically | no error found |
| Prop. 4.5 | Steps 1 to 5 re-derived with all numerical constants; Step 6 see the table above | no error found |
| Lemma 4.7, Remark 4.3 | Lemma 4.7 read; quotations of Remark 4.3 compared with the sources | no error found |
| (N1), (N3), Lemma 3.2(b) | derived, because Step 6 uses them | no error found |
| Lemma 2.4(a), (c) | derived; they stand in the same range of lines as (b) | no error found |
| Prop. 2.1, Lemmas 2.3, 2.5, 2.6, 3.1, 3.2(a), 3.5, Remark 3.4, proof of Prop. 3.3 | read only | no error seen; no verdict of my own |

## 2. Findings

All are minor or optional.

**1. l.258 (Section 1.6), minor, wrong number.** "the gain in length, about 4^{-m}". In the proof the gain at a corner is at most about K 2^{-m} (the angle of the two lines), and it is compared with the cost of leaving the network, about sqrt(eps) up to eps^{o(1)}. With 4^{-m} against sqrt(eps) one would need only 4^m = eps^{-1/2}, and the time would be shorter than the trivial time.

> But the gain in length is at most about 2^{-m}, the angle between the two lines, and by the choice of m this is smaller than the cost of leaving the network, which is about sqrt(eps), up to factors eps^{o(1)}.

**2. l.272 (novelty), minor, too broad.** "nor a result for these equations with a change of an action which does not tend to 0". Without the word "Hamiltonian" this is false: with the dissipation eps u\_xx already J\_0 decreases by a fixed amount in a time of order 1/eps (compare [HK, Section 4.2]). Insert "Hamiltonian" twice and one explaining sentence.

**3. l.246 (comment 5), minor.** The sum over n > N is bounded from below only for eps below a bound which depends on N and kappa (for larger eps the chain may end before N), and the lower bound depends on N and kappa. The conclusion "no contradiction" is right.

**4. l.254, minor.** "after a scaling of the time (with a change of its direction)" is not right for KdV, where sigma = +1536 kappa t. Write "after a multiplication by a negative constant"; the direction of time changes only for NLS and Benjamin-Ono.

**5. Section 1.7, missing credits, minor, but should be done.** The paragraph "Other instability results" of Part 6, Section 38.3, was lost. The closest omitted result is H. Xu, Anal. PDE 7 (2014), 717-731, arXiv:1307.5284v3: the Hamiltonian term alpha(u|1) added to the cubic Szegő equation, an integrable equation on the circle, gives for alpha > 0 exponentially growing high Sobolev norms. Also missing: Bourgain 1995 (two papers), Colliander-Keel-Staffilani-Takaoka-Tao 2010, Giuliani 2021, Guardia-Hani-Haus-Maspero-Procesi 2023, Giuliani-Guardia 2024. None of them contradicts the claim of novelty, as far as I can see. I proposed a paragraph and the entries. *The sentences there on what was read describe what I read; the author must adapt them.*

**6. l.264, l.1703, l.1705, minor.** (a) Bounemoura states the time eps^{-1-c} "for any c > 0"; add this. (b) [Bo00], [Bo04] are "not accessible", but the companion paper [P136b] cites the review Zbl 0964.35143 and the summary Zbl 1087.37056. The review says that [Bo00] ends with a diffusive Hamiltonian in a space of large finite dimension; this is relevant and should be said. (c) "whose linear frequencies are constructed as well" ([YL26]) is correct, but it is in Section 8 of that paper, not in the abstract, while the text says "we read the abstract".

**7. l.242, l.1661, optional.** "a series which contains all monomials" is not proved and not literally true. Write "in general a series with many other monomials".

**8. Editorial.** l.234: a comment of the author is left in the source. l.1685: the paragraph on the audits is still missing.

**9. Optional wording.**
- l.81: "change by an amount which does not depend on eps" should be "by at least a positive amount which does not depend on eps".
- l.81: "Hence, for the class of all ... perturbations of KdV" follows the sentence on NLS, but it is a consequence of the KdV result. Write "The result for KdV shows that ...".
- l.1669 (7(5)): "one would need" should be "our method would need".
- l.1512: say why omega\_n = 12 at four modes. With omega\_n = 6 everywhere the right side of Lemma 6.2(c) is -12 rho\_j, with the choice (6.8) it is 0.

**10. Optional, only here.**
- l.98: Kuksin's original Problem 7.5 also mentions constants C\_1, ..., C\_m, which do not occur in his inequality.
- Theorem 4, last sentence: solutions, T\_eps and eps\_0 then depend on s; one could say so.
- C(s, kappa) (bound of the norms) and C(s) (exponent) are different objects with nearly the same name.
- [KMon], comment (iv) after Theorem 1.1, expects that almost resonances of degree four may give instability; a possible additional credit.
- According to OpenAlex [BK05] is free at the publisher. I could not reach the full text from here.

**11. Lemma 2.2(ii), l.360 and l.365, minor, statement too strong in a degenerate case.** Curves are Lipschitz maps, so they may pause. Go along a minimal arc from A to B, stay at B for a while, leave B along a minimal arc in another direction. Every interior parameter value has a neighbouring arc which is minimal between its end points, so the curve is "locally minimizing" as defined. But it has a corner at B and is not the X-component of a solution of (2.6). Constant curves are another example. The proof is right for curves without pauses, and only these occur in Lemma 2.6 and in Step 2 of the chain, where the points X\_-, X\_+ are different from X\_i. The first paper of the series has the missing words ("a curve which is not constant on any interval"). Complete repair: a convention in l.360 and "of positive length" in (ii).

> "Curve" means Lipschitz curve. If its length is positive, we parametrize it so that it is not constant on any interval.
> (ii) If a curve of positive length is locally minimizing (...)

**12. l.1678 (provenance), minor, wrong credit.** "the treatment of the weights in Lemma 2.4(b) follows a second derivation of the first auditor of Part 9". The proof in the paper is the one of Part 6 with the weights inserted as in Part 9, Section 48, item 3: the whole length L\_1, delta = (6 cc eta)^{1/2}, the constant 80 cc^{1/2}. The auditor's second derivation (AUDIT-PART-9-A, Section 4) is a different one: it uses a window [0,T] with a free T and gives cc^{-1/2} in place of cc^{-2}. I checked it; it is correct. Either the sentence is corrected, or his derivation is inserted. *In an earlier version of this report I had called these credits correct; that was wrong for this one.*

**13. Optional reasons.** l.377: why T is C^1 at v = 0 (homogeneity). l.472: why eta \<= 1 may be assumed. l.1132: (4.28) gives |w-x| >= 2 varrho on the interval; the bound on the discs then needs the triangle inequality.

## 3. Proposition 3.3: are the hypotheses satisfied where it is applied?

Yes, in all three cases.

| | KdV | NLS | Benjamin-Ono |
|---|---|---|---|
| A, q, beta | 1, 1536, 64(l+1)^{1/2} | 3, 64, 8 | 1, 48, 8 |
| omega\_n | 6 | 6 | 6, and 12 at 24c\_j+{5,8,17,20} |
| rho | 2^{-lambda^2/8} | l^{-(2p+3)} | l^{-(2s+3)} or exp(-l^{1/2}) |
| kappa | fixed, small | rho^2 l^{-5} = l^{-4p-11} | fixed, any size |
| (3.14) | l^{-1} beta log(1/rho) \~ l^{-1/2}(log l)^2 -> 0 | rho^3 \<= kappa \<= 1 | l^{-1/2} -> 0 in the worse case |
| (3.17) | (N1), (N2) | trivial | trivial |
| (3.20), Phi | Prop. 4.5 | (5.8), crude; needs p >= 2 | Phi = 0 |
| exponent 45(A+1)beta | 90 beta | 1440 | 720 |
| time | eps^{-1} exp(l^{2/3}) | eps^{-1} l^{4p+52+1440(2p+3)} | eps^{-1} l^{42+720(2s+3)} or eps^{-1} exp(721 l^{1/2}) |

Here l = log(1/eps). The lower bound sigma\_1 >= l^{40}/eps gives eps T -> infinity in all cases.

## 4. Answers to single questions

**(a) NLS.** The supports of D\_c = 24c+{1,5,8,12; 2,3,10,11} and Y\_c = 24c+{13,17,20,24; 14,15,22,23} and the switch mode 24c+4 are disjoint. The paper does not use Kappeler-Molnar here; it uses Kappeler-Montalto, Theorem 1.1, and (S1) to (S4) are quoted correctly, with {x\_n, y\_n} = -1. Lemma 5.1 is right: analyticity by restriction to y\_n = 0, and the averaging argument gives 2(sum I)^2 - sum I^2. The bounds (5.6), (5.8) hold; the second and third inequality of (5.6) need exactly p >= 2. The bound in H^p is C kappa. The limit 1440(3/sqrt(11/6) - 2/sqrt(4/3)) = 696.378... was computed.

**(b) Benjamin-Ono.** (G1) to (G4) agree with the sources. omega\_n = n^2 - 2 sum min(k,n) gamma\_k. Formula (6.15) for E\_4 agrees with my own derivation, made before I read Section 6 (Section 6 below), and with a floating point test of the Lax matrix. The change along the chain is -(4320/11) kappa^2 - (14580/11) kappa^3 in the limit; the cubic term has the favourable sign, so (iv) holds for every kappa > 0, also for large ones. (iii) follows from S\_{n+1}. C(s, kappa) -> 0 follows from (6.13) and (G1). (F1') holds for all s >= 0, because Psi maps H^s onto h^{s+1/2} and the field of P maps h^r to h^r for all r >= 0.

**(c) Baire argument.** Correct. U\_k is open: for *fixed* eps, t, n both sides are continuous in u\_0 in H^2; continuity in eps is not needed. U\_k is dense: finite sequences are dense, the chain nu with 2^nu - 1 >= N' does not touch the low modes, and 0.68 kappa > max(0.6 kappa, 0.61 kappa). For C^infinity one seminorm s' suffices, since l^a \<= exp(l^{1/2}). omega is arbitrary and may be discontinuous. Corollary 6 needs only omega = 1/log(2/eps), so one set serves all a, b, C.

**(d) Abstract, Sections 1 and 7.**
- "One functional", "independent of eps", "for all small eps", "as close to 0 as we like", "weak topology": all covered by the proofs.
- It is said clearly, four times (abstract, end of 1.1, comment (3), 7(1)), that the perturbations are constructed and not local and that Problems 7.5 and 7.6 stay open.
- Problem 4.18 of Huang and Kuksin is quoted literally. The paper states its reading ("long time" = eps^{-1-b} or longer, change tending to 0 uniformly on bounded sets) before it says that the answer is negative. This is fair.
- Too strong or inexact are only the places in findings 1 to 4, 7 and 9.

**(e) Credits.** Quotations of [HK], [Hu26], [BG], [Bm], [KM], [KMMT], [KMo], [KST], [KK], [GK], [GKT], [Ha], [GG], [Ban], [KL], [KLS] and Kuksin's preprint were compared with the sources and are correct. (KMo define their moments with the factor -1/pi; with this sign their Lemma 4.11 is (4.32).) The claim of novelty is acceptable after finding 2. Missing credits: finding 5. Volume, number, pages and year agree with Crossref for all entries.

**(f) Attempts to refute Theorems 3 and 4.** Unsuccessful, see Section 5.

## 5. Attempts to refute

1. *Mass and momentum.* The moments 0 and 1 of all vectors vanish, so sum gamma\_n and sum n gamma\_n are constant. Consistent; checked for the full vector field (test t3).
2. *Energy.* H + eps F is constant, so H changes by O(eps). In the construction |P| -> 1 at both ends, so the kinetic energy is the same. Consistent.
3. *NLS, second derivative.* sum n^2 I\_n is constant, so ||u\_x|| is nearly constant while sum n^4 I\_n grows by 696 kappa. No contradiction, since the actions move in both directions.
4. *Size against time.* On the chain every monomial with modes of Y\_0 has degree 80. Hence |d gamma\_n/dt| \<= C eps kappa^{40}, and a change of size kappa needs T >= c kappa^{-39}/eps. The orbit of the construction follows N = 2^{m-1} lines of length about 2^m, and 4^m >= c l^{40} rho^{-45(A+1)beta}/eps by the choice of m. So T is at least of the order rho^{-720}/eps (Benjamin-Ono) or rho^{-1440}/eps (NLS). This is larger than kappa^{-39}/eps: for Benjamin-Ono because rho \<= kappa for small eps, for NLS because kappa = rho^2 l^{-5} and rho \<= l^{-7} give kappa^{-39} \<= rho^{-106}. Consistent. (The lower bound in Prop. 3.3(iv) alone, l^{40}/eps, would not show this for NLS; it is weaker than what the construction gives.)
5. *Theorem of Bambusi and Gérard.* The limit of the initial values has infinitely many open gaps, so their smallness condition fails for every N once eps is small. No contradiction.
6. *Large kappa.* Exact computation for kappa = 1/3, 1, 50 (m = 14) agrees with the limit formula.

## 6. Second derivations of the two most critical steps

**A. E\_4 as a function of the actions (Theorem 4(iv)).** By Gérard-Kappeler, \<(1+eta L\_u)^{-1}1|1> = (1-eta S\_1)^{-1} prod\_n (1+eta(n-S\_n))/(1+eta(n-S\_{n+1})). With f(x) = log(1+eta x), shifting the index in the denominators gives

log \<...> = sum\_n { [f(n-S\_n)-f(n)] - [f(n-1-S\_n)-f(n-1)] }.

For g(x) = (x-S)^4 - x^4 one has g(n)-g(n-1) = -4S(3n^2-3n+1) + 6S^2(2n-1) - 4S^3. The coefficient of eta^4 is E\_4 - E\_2^2/2 on the left and -1/4 of this sum on the right. Since sum\_n (n^3-(n-1)^3) S\_n = sum n^3 gamma\_n,

E\_4 - E\_2^2/2 = sum n^3 gamma\_n - 3 sum (n-1/2) S\_n^2 + sum S\_n^3.

The orders eta^2, eta^3 give E\_2 = sum n gamma\_n and E\_3 = sum n^2 gamma\_n - sum S\_n^2 = H\_BO, a check of the signs.

**B. The reduction to the abstract Hamiltonian (Prop. 6.3, Step 2).** Restrict G = H\_BO + eps P to gamma = kappa(J^0+Delta(P)) and put X\_k = S\_k.phi. Then sum d gamma\_n ^ d phi\_n = kappa sum dP\_k ^ dX\_k. By Lemma 6.2 with the choice (6.8), G = const - 24 kappa^2 |P|^2 + eps P\_E = const - 48 kappa^2 H(P,X) with H from (6.11). Therefore

dX\_k/dt = kappa^{-1} dG/dP\_k = -48 kappa dH/dP\_k,  dP\_k/dt = -kappa^{-1} dG/dX\_k = 48 kappa dH/dX\_k,

which is (6.12). The low modes enter only through a common phase speed, which cancels because sum\_n (S\_k)\_n = 0. For NLS the same argument with |Delta(P)|^2 = 32|P|^2 gives G = const - 64 kappa^2 H, so q = 64 and sigma = -64 kappa t. Test t3 confirms both reductions for the full field.

## 7. Readability

Good for an expert. Section 1.6 helps, after finding 1 is corrected. Section 5 can be read without Section 4, as announced. The clash C(s,kappa)/C(s) and the use of omega for frequencies, for the sequence in Prop. 3.3 and for the function in Theorem 5 are harmless. I have no superfluous passage to name.

## 8. Files

In `checks/paper-4-audit-3/`:
- `t1_algebra.py`, `t1_out.txt`: exact fractions; moments, Lemma 6.2, E\_2, E\_3, E\_4, change of E\_4, quadratic forms.
- `t2_lax.py`: floating point; eigenvalues of the Lax matrix, E\_4 formula to about 8 decimals.
- `t3_field.py`, `t3_out.txt`: 100 digits; full vector field of all cells against the reduced equations, relative error below 1e-59 at random points.
- `t4_kdv.py`, `t4_out.txt`: exact; Riccati recursion, coefficient of 1/lambda in w^6, (4.32), numbers of Section 4.10.
- `DERIVATIONS.md`: every estimate of the three passages of Section 10, with a second derivation of the main step of each.
- `t6_constants.py`: grids; the elementary inequalities of Lemma 2.4(b), (N1), (N3), (4.26), Xi\_j. `t7_contour.py`: 50 digits; contour integral against inverse function, Lemma 3.2(b). `t8_maupertuis.py`: Lemma 2.2 in 2+2 dimensions. `t9_barrier.py`: search for small values in Lemma 2.4(b), m = 1, 2. Outputs `t6_out.txt` to `t9_out.txt`.
- `t10_finite_gap.py`, `t10_out.txt`, `t10_convergence.txt` (from the second pass): 40 digits; a true periodic finite gap curve with 7 gaps; (4.9), (4.12), (4.14), (4.27), (4.29).
- `t5_mathieu.py`, `t5_out.txt`: floating point; (W3), (W4), (4.32) for u = 2e cos(2 pi x), agreement to about 7 digits or better.

## 9. Limits

- The numerical tests are evidence, not proof. This report is not an independent second proof.
- Sections 2 and 3 were only read, except the places named in Section 1. In Section 4 the analyticity statements named in Section 1 were only read.
- Not reached: Bourgain's IHES preprint (server error; the quotation on l.92 agrees with the catalogue in the repository, the page number is unchecked); the full text of [BK05] (refused by the publisher's server and by core.ac.uk; a query to the web archive index was blocked and not repeated); [Bo00], [Bo04] beyond the zbMATH review and summary; Bourgain 1995 beyond [CKSTT, Section 1] and a zbMATH review. Of Xu, Giuliani, GHHMP and Giuliani-Guardia I read only the abstracts.
- *The three passages which were added later.* The audits of Parts 6 and 9 had been opened once before, for the credits; for these passages I used them only after `DERIVATIONS.md` was written. So the derivations are my own, but not blind. The test t7 uses point masses, not a KdV solution (t10 uses a true finite gap curve); t9 is a local search.

## 10. Passages that follow arguments of the other auditors

**What was done.** The three passages were derived line by line; findings 11, 12 and 13 come from this. Then I went through them once more with the text open and completed what was missing: the inputs which Step 6 takes from Steps 1 to 5 (before, they were taken over), a list of the hypotheses which are really used, a comparison with the texts of the auditors, and a test on a true finite gap curve. The verdicts did not change.

| Passage | Whose argument | Verdict | Gap |
|---|---|---|---|
| (a) l.362-387, Lemma 2.2 | first auditor of Part 6 (AUDIT-PART-6-A, Section 5), almost word for word | **VALID WITH MINOR FIXES** | none in the proof; the statement (ii) is false for curves with pauses (finding 11) |
| (b) l.456-498, the weights in Lemma 2.4(b) | **not an auditor's**: Part 6, Lemma 34.4(b), with the weights of Part 9, Section 48, item 3 (finding 12) | **VALID** | none |
| (c) l.1089-1145, Step 6 of Prop. 4.5 | second auditor of Part 9 (AUDIT-PART-9-B, Section 4); only the last estimate of the kernel k is done in another way | **VALID** | none |

**Independence.** I had no part in Parts 6 to 9 or in their audits. But I had opened the auditors' reports once, for the credits, before I derived these passages; so I am an independent reader, not a blind one. My second derivations for (b) and (c) are not new ideas: the one for (b) is close to AUDIT-PART-6-A, Section 4.1, the one for (c) is the way of Part 9, Section 50. For (b) the auditors 1 and 2 can count as independent readers, too: the audited text is not theirs, and their reports on Lemma 34.4 changed nothing in it. This changes if the auditor's own derivation (window [0,T]) is put into the paper.

### 10.1 (a) Lemma 2.2, l.362-387: VALID WITH MINOR FIXES

*Hypotheses used.* Only two parts of (A2): |H - |P|^2/2| \<= 1/100 and d\_P^2 H >= 0.99, for all (P,X), and the smoothness of H. The bound for d\_P H, (A1), (A3), (A4) are not used. The weights enter only through the scalar product; all formulas of the proof are independent of the coordinates.

*Constants.* {|P|^2 \<= 0.98} is in D\_X and D\_X is in {|P|^2 \<= 1.02}, so (2.9) holds with 0.98995 and 1.00995, better than 0.98 and 1.02. q.d\_P H(q,X) >= H(q,X) - H(0,X) >= 0.49.

*Derived.* The characterization of p and its converse; injectivity of the linearization; the three formulas for L; (i) with weak-\* convergence; the first variation; the inversion of Q = d\_v T(X,v) in both directions; the equations with kap = 1/(Q.d\_P H).

*Places where a gap could be.*
- T = L^2/2 is C^1 at v = 0: the text gives no reason, but it is true. p is homogeneous of degree 0, lambda of degree -1, so d\_v T = L p = O(|v|) and d\_X T = L d\_X L = O(|v|^2), locally uniformly in X.
- (i), where gamma' = 0: Q = 0 is allowed because 0 is in D\_X; both sides are 0 there.
- "No other solution" of Q = d\_v T(X,v): Q != 0 forces v != 0, then tau = L(X,v) and q = p(X,v). Right.
- Q != 0 along the arc: |Q|^2 >= 0.98 almost everywhere, hence everywhere, since Q is continuous.
- "The arcs fit together": right for curves without pauses. With a pause at a corner every interior point still has a minimal neighbouring arc, and the statement fails. This is finding 11. It does no harm in the paper: in Step 2 (l.565-571) X\_- and X\_+ are different from X\_i, so the minimal arcs contain the corner.
- End points: "locally minimizing" says nothing about them. P stays in a compact set and the sigma-length is finite, so the solution extends to the closed interval.

### 10.2 (b) The weights in Lemma 2.4(b), l.456-498: VALID

*Hypotheses used.* The lower bound for W\_j in (A1), through (2.11); c\_k \<= cc and cc >= 1; from (A4) only r\_e \<= 1/(20 K\_c); (D1); g in 2 pi Z^{2m+3}. Not used: c\_0 = 1, Lambda, the upper bounds in (A1), the number N of the lines. u enters only through r\_e.

*Direction of the weights.* |X|^2 = sum X\_k^2/c\_k, so the norm of a form s is (sum c\_k s\_k^2)^{1/2}: the weights make the forms larger, by at most cc^{1/2}. This is the unfavourable direction, and the text takes it into account. Angle, arc length, L\_1 = w^{-1/2} and Lemma 2.3 belong to the same scalar product. |y|, |e| and the lattice are those of the original coordinates, as they must be.

*Constants.* delta^2 = 3 cc \* 2 eta = 6 cc eta; 1000 delta^2 = 6000 cc eta, 6000^{1/2} = 77.5 \<= 80; 0.2 - 0.05 = 0.15; 0.009/2 - 0.0005 = 0.004; 0.15 \* 0.004 = 0.0006; 1/0.0006 = 1667 \<= 1700, 1700^{1/4} = 6.42 \<= 7 \<= 80 cc^{1/2}. In (2.16): 0.4/4 = 0.1, and 0.15/16 = 0.0094 >= 0.009 with 1 - |sin x|/x >= 0.158 min(1,x^2). |a|, |b| \<= 0.2 + 1/60. Descent: at most (m+2)|e| + (m+1) \* 80 cc^{1/2} eta^{1/4}; 2 \* 80 = 160.

*Places where a gap could be.*
- "We may assume eta \<= 1" has no reason in the text; it is right, since c\_1 K\_c^{-4} r^4 \< 1.
- (2.16) must hold for every slope b', also when s' runs through many periods: it does, no case is left out.
- delta may be large: then a^2 \< 10 delta^2 and the first case applies.
- All j are treated with the same curve and the same eta, so the error does not add up over j; only the descent gives the factor K.
- Both forms may vanish on v\_i: either choice works, because only s(n\_i) = 0 is used.
- Use in part (c) and in Step 1 of the chain: K\_c^{-4} there is the same power, and r\_1^2 = c\_2/(5000 K\_c^5 Lambda) fits: 100 K Lambda r\_1^2 \<= c\_2 K\_c^{-4}/50 because K \<= K\_c.
- Parts (a) and (c) of the lemma stand in the same lines. They were derived, too (end of `DERIVATIONS.md`); no error found.

### 10.3 (c) Step 6 of Proposition 4.5, l.1089-1145: VALID

*Hypotheses used.* (4.17), (N1), (N3), Lemma 3.2(b), and from the earlier steps (4.9), (4.12), (4.19) to (4.21), (4.24), (4.25). All of these were derived (`DERIVATIONS.md`, c0 to c2 and c9). Only read: (W1) to (W4), which are quoted from [KMMT], and the analyticity in (lambda, I) in the proof of Lemma 4.2. (N3) needs j >= 1 and theta = 1/(4 lambda\_j) \<= 1/4; both hold.

*Constants.* Everything follows from theta n\_0 >= 10:

| Statement | needs theta n\_0 >= |
|---|---|
| distance of g\_k, k in E\_\<, from the disc >= theta n\_0/2 | 0.78 |
| (4.28), 0.295 -> 0.29 | 3.19 |
| x\_n in the disc of radius 0.405 pi theta n\_0 | 9.55 |

2 pi/varrho = 13.8/(theta n\_0) \<= 14/(theta n\_0). The factor of C kappa^{3/2} Xi\_j is 0.7 \* 1.5/0.145 = 7.24, independent of j. (4.26) holds for j >= 4095 (5 lambda\_j (j+1)^{1/2} \<= j). The last condition on j\_1 is lambda\_j >= 46.26, so j\_1 is about 2^46.3, an absolute constant.

*Places where a gap could be.*
- Every mode n of supp S is in E\_>=, so W\_(n) = q + (sum over E\_>=, k != n) is exact, and q, G\_\< are the same for all n in supp S.
- E\_>= contains negative k, b\_m and modes inside of the circle. They are covered by I\_k \<= 30 kappa rho\_j; the sums over k are bounded uniformly in n.
- For S = Y\_{m+1} the block m+1 has no D and no b; nothing changes.
- Taylor's formula is used on g\_n only, and g\_n is in the disc.
- Rouche and the residue are used on the circle of radius 0.7, inside of the disc of radius 0.8 where q and G\_\< are analytic. The zero is simple, and c\_n is this zero for x = x\_n.
- The bound 1/varrho on the discs around the points x needs |w - x| >= 2 varrho and the triangle inequality (finding 13). The auditor's text avoids this: it takes the derivative of 1/(w-x) directly and gets 6.9 in the place of 14. Both are right.
- Order of the choices: j\_1 depends on nothing; the bound for kappa does not depend on j\_1, j, m or S; only C\_1 depends on j\_1, through 1/rho\_{j\_1} in Step 5.

*Test t10.* On a true periodic finite gap curve (gaps n = 1, 3, 17, 31, 33, 35, 37) (4.9) holds for all seven modes with relative error below 1e-13, the residue identity up to 1e-46, and S.dV\_3 = -2.35780e-10 agrees with the main term -2.35803e-10 of (4.29). This is evidence, not proof. The parameters are small (B = 4), so the test does not reach the range j >= j\_1.

### 10.4 The author's next draft

I compared the three passages in the next draft of the author with the audited version. There are five changed lines, all from findings 11 and 13: the convention on curves and "of positive length" in (ii), the reason why T is C^1 at v = 0, the reason for eta \<= 1, and "|w - x| >= 2 varrho". The new words are correct. The sentence on the weights in the provenance is corrected as in finding 12.

*One wording to consider.* The new provenance says that the third auditor "had not worked on these parts" and derived the passages. This is true. If the reader is to know that it was not a blind check, add: "he had read their reports before".
