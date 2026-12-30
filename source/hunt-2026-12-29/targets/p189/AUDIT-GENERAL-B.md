*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the note. No human has checked it. The report is about the first version of `RESULT-GENERAL.md`; the corrections F1 to F6 are made in the present version. sha256 of the original report: 147586d6dc8cf79a7f1b0a1a4731962a36acf7340799c2ca9d29fecd0f9d36e0.*

# Audit of RESULT-GENERAL.md, Sections 5 to 9

Date: 30 December 2026.
Object: the first version of `RESULT-GENERAL.md`, sha256 `13c7602e5e09f82adedaf2d67f2d7a4ff705d4a063cbdad6bf28de09536096b2` (checked).

My part is Sections 5 to 9. Propositions 1 and 2 are used as stated. I read Sections 0 to 4 twice for the logic; another referee checks them line by line. I did not look at other reports.

## 1. Verdicts

The mathematics of Sections 5 to 8 is correct. I found no gap and no wrong formula. What must be changed is wording: some sentences about earlier results, and about what is new, are too strong.

| Statement | Verdict |
|---|---|
| Lemma 6 (good points and the modes of a larger box) | VALID |
| Lemma 7 (clusters of bad points) | VALID |
| Section 5.3 (inner sets; all boundary points are good) | VALID |
| Lemma 8 (almost no mass crosses the boundary) | VALID |
| Parameters (7.1), (7.2) | VALID |
| Lemma 9 | VALID |
| Lemma 10 | VALID |
| Section 7.2: events, (7.3), the set \(\Omega_0\) | VALID |
| Lemma 11 (main step) | VALID |
| Theorem A, with the moments of \(t^*\) | VALID |
| Corollary A | VALID |
| Theorem B, with (8.2) and (8.3) | VALID (cosmetic remark F4) |
| Corollary B | VALID |
| Section 9, with the sentences of Section 0 on earlier results | VALID WITH MINOR FIXES (F1, F2, F3, F5) |
| **Part as a whole** | **VALID WITH MINOR FIXES** |

The verdicts on Sections 5 to 8 are conditional on Propositions 1 and 2 as stated.

## 2. Findings

F1, F2 and F3 should be corrected before the note is shown to others. F4 and F5 are cosmetic. F6 and F7 are optional.

### F1. Two sentences are false as written: for special small data more is known

*Place.*

- Section 0, after Theorem A: "Theorem A is new information for all other data, in particular for small ones."
- Section 9.2, first item under "Not settled": "For all other data, in particular if \(|\lambda|\nu^p\) is small, it is not proved."

*What is wrong.* Two papers in the note's own reference list construct localized solutions for special small data. For these solutions the maximum stays away from 0 for all times.

- [LW, Theorem 1.1] has \(D=1\), hopping 1 and i.i.d. \(V_x\in[0,1]\) with bounded density. For \(V\) in a set of probability at least \(1-\epsilon\), small \(\delta>0\), and amplitudes \(a\) in a set of measure at least \(1-e^{-|\log\delta|^{1/2}}\) in \([1,2]^b\), there are solutions \(u=\sum_ka_ke^{-i\omega_kt}\varphi_{\alpha_k}+O(\delta^{1/2})\) for all \(t\), with exponential decay in space. After the scaling \(w=\delta^{1/(2p)}u\) these are small data for the coefficient 1.
- [BW, Section 1] has every dimension, small hopping and special small data (1.9): "So the answer to (1.4) is affirmative for such u(0)'s." The remark there also quotes time-periodic solutions of Albanese, Fröhlich and Spencer.

*Reason in one line.* If the mass outside \(\{|x|\le R\}\) is at most \(\kappa^2<\nu\) for all \(t\), then \(M(t)\ge(\nu-\kappa^2)/(2R+1)^D\) for all \(t\).

*Seriousness.* Minor. No theorem or proof is concerned, but the sentences are factually wrong and a specialist will notice.

*Corrected text.*

- Section 0: "Theorem A is new information for all other data, in particular for small ones, apart from special data: for the localized periodic and quasi-periodic solutions of [BW] and [LW, Theorem 1.1] the maximum stays away from 0 for all times."
- Section 9.2: "For general data, in particular if \(|\lambda|\nu^p\) is small, it is not proved. It is known for special data, namely for the localized quasi-periodic solutions of [BW] (small hopping) and [LW, Theorem 1.1] (\(D=1\), fixed hopping)."
- Section 0, "For *fixed* hopping the rigorous result known to me for (0.1) is ...": add "for general localized data", for the same reason.
- Reference list: add the Theorem of Section 1 to [BW], and Theorem 1.1 to [LW].

### F2. Going around clusters of bad points in dimension \(D\ge2\) is not new: Huveneers does it in every dimension

*Place.*

- Section 9.3, "New, as far as I could find: ... with \(\mathcal I\) adapted to clusters of bad points, which makes the scheme work for \(D\ge2\)".
- Section 9.3, "The scheme goes back to Huveneers [Huv]", which does not say that [Huv] treats all dimensions.
- The last paragraph of Section 5.3, "it is enough to walk around them".

*What is wrong.* The idea is in [Huv], which the note cites only for Sections 4.1 and 5.1.

- [Huv], arXiv:1203.3587v5, treats the lattice \(\mathbb Z_N^d\) for every \(d\ge1\) (Section 2: "Let also d ≥ 1"). The frequencies are i.i.d. with bounded density. The whole coupling of neighbours is weak, so there is no fixed linear hopping, and the states are thermal.
- [Huv, Section 4.2] partitions the resonant bonds into clusters. By conservation of energy, Lemma 3 replaces the currents inside a cluster by currents through its border, where all bonds are non-resonant. The paper calls this "the core of the argument that allows us to get rid of resonances". The exponential tail (14) of the cluster size is proved with disjoint balls along a path, as in Lemma 7 of the note. Figure 1 there shows \(d=2\).
- De Roeck and Huveneers, *Asymptotic quantum many-body localization from thermal disorder*, arXiv:1308.6263v2 (15 May 2014), Comm. Math. Phys. 332 (2014) 1017–1082, treat a quantum system on \(\mathbb Z^d\) with a surface that "slaloms" between the resonances (Section 3). In Definition 6.1 the left region is a half space together with all connected components of the resonant set that meet it. This is the construction of Section 5.3 of the note.

What remains new, as far as I could find, is the combination: an inner set defined with the centres of the modes of one box, fixed linear hopping, and single solutions in dimension \(D\ge2\).

*Seriousness.* Minor for the mathematics. As a claim of priority it is not correct, and it must be changed.

*Corrected text.*

- Section 9.3, scheme: "The scheme goes back to Huveneers [Huv], who treats \(\mathbb Z^d\) for every \(d\ge1\), for thermal states and without fixed linear hopping. There the currents inside clusters of resonant bonds are replaced, by conservation of energy, by currents through the boundaries of the clusters [Huv, Section 4.2, Lemma 3]. De Roeck and Huveneers [DH, Section 3 and Definition 6.1] use for a quantum system, in every dimension, a surface that 'slaloms' between the resonances. The scheme was carried out in the basis of the eigenmodes ..." (continue as before).
- Section 9.3, new: "Proposition 2 and its proof; the definition of the norm in an inner set \(\mathcal I\) by the centres of the modes of one box, which makes it possible to go around clusters of bad points, as in [Huv, Section 4.2] and [DH, Definition 6.1], also for fixed linear hopping and for single solutions; Theorems A and B with linear hopping."
- End of Section 5.3: add "The same idea is used in [Huv, Section 4.2]."

### F3. Two more credits and one description are incomplete

*(a) Benettin, Fröhlich and Giorgilli* are not mentioned: *A Nekhoroshev-type theorem for Hamiltonian systems with infinitely many degrees of freedom*, Comm. Math. Phys. 119 (1988) 95–108. They treat oscillators on \(\mathbb Z^d\) with i.i.d. Gaussian frequencies and a cubic coupling, without linear hopping. The paper already contains

- an order that grows when the amplitude \(\epsilon\) tends to 0, and times longer than every power of \(1/\epsilon\) (Theorem in Section 1; Section 4);
- the absence of resonant terms by parity (Section 2). This is the argument that the note takes from [DGHH, Section 4.2]. It is also in [Huv, Section 4.1].

[CSZ] says that new ideas in its proof originate from this paper, and [DGHH] and [FKS2] cite it. Suggested sentence: "Approximate integrals whose order grows when the amplitude tends to 0, and the absence of resonant terms by parity, are already in Benettin, Fröhlich and Giorgilli, for oscillators on \(\mathbb Z^d\) without linear hopping."

*(b) Giacomin's thesis says that work on the missing estimate is in progress.* The note quotes "probabilistic estimates on linear combinations of Anderson eigenvalues" and "crucial to proving slow spreading in the DNLS", but not the end of the same section (2.2.5). She proposes to extend the method of Imbrie and Mavi (Schur complements; J. Stat. Phys. 162 (2016) 1451–1484, arXiv:1506.06692v3) and writes: "This work is currently in progress." In fairness this should be said. I searched arXiv up to 30 December 2026 for later papers of this group and found none on this question. Suggested sentence: "She suggests to derive it with the method of Imbrie and Mavi and writes that this work is in progress."

*(c) Cong, Shi and Wu 2024* (Section 0, "In dimension \(D\ge2\) there is a result ..."). Add that it is a result for small hopping. The source is Lemm, Rademacher and Zhang, arXiv:2511.08925v1 (12 November 2025), end of Section 6: the result of [WZ] "has been recently generalized to \(\mathbb Z^d\), \(d\ge1\)" there. The paper itself is not openly available.

*Seriousness.* Minor.

### F4. Cosmetic: one reason in the proof of Theorem B is too short

*Place.* Section 8.1, "because \(n\delta_0\le\mu^{-1/8}\mu^K\) is small".

*Remark.* Needed is \(6n\delta_0\le\frac34\mu^{p+1/2}\). "Small" is not enough, and with this bound \(K\ge9\) alone does not give it for \(p\ge9\). It is true for small \(s\), because \(K\to\infty\) as \(s\to0\).

*Corrected text.* "because \(6n\delta_0\le6\mu^{K-1/8}\le\frac34\mu^{p+1/2}\) for \(s\le s_0(p,\dots)\); note that \(K\to\infty\) as \(s\to0\)."

### F5. Cosmetic: "region" should be "ball"

*Place.* Section 9.2, second item under "Settled here": the mass "stays within a distance \((\log\frac1s)^4\) of the region where it started".

*Remark.* Theorem B is proved for a ball \(|x|\le X\) with \(X\le s^{-c}\), not for a general region.

*Corrected text.* "... of the ball \(|x|\le X\) in which it started (\(X\le s^{-c}\))".

### F6. Optional: one event for all \(X\) in Theorem B

Theorem B is stated for each \(X\) with its own event. The proof gives more. The event \(\mathfrak G(X_0,s)\) depends on \(X\) only through the integer \(X_0\le s^{-c}\), and there are at most \(s^{-c}+1\) such integers. \(\mathcal T(s)\) is larger than every power of \(1/s\), so the intersection of these events still has probability at least \(1-1/\mathcal T(s)\), after making \(c\) smaller. So "for all \(0\le X\le s^{-c}\)" can be moved inside the event.

### F7. Optional references for the open questions

- J. Bourgain, W.-M. Wang, *Diffusion bound for a nonlinear Schrödinger equation*, Ann. of Math. Stud. 163 (2007) 21–42. Not open; I know it only from its description in arXiv:2008.10171v1.
- H. Cong, Y. Shi, arXiv:2008.10171v1 (24 August 2020), withdrawn on 6 March 2023. It claimed a bound \(t^\kappa\) for the second moment, for \(D=1\), a cubic term and small hopping. If it is cited, it must be cited as withdrawn.
- M. Johansson, G. Kopidakis, S. Aubry, arXiv:1007.1912v1, EPL 91 (2010) 50001 (empirical), and S. Aubry, arXiv:2212.05771v1 (heuristic), on whether the maximum tends to 0.
- H. Cong, Y. Shi, W.-M. Wang, arXiv:2309.15706v1 (quasi-periodic potential on \(\mathbb Z^d\), small hopping, long finite times).

## 3. What was derived again

I derived every formula of Sections 5 to 8 twice by hand and read these sections a third time while writing this report.

- **Lemma 6.** \(m\ge4\) gives \(n\theta\le\frac1{48D}\), \(3Dn^{1/2}\theta\le\frac{\gamma_0}{4m}\) and \(\delta_0\le\frac1{4m}n^{-1/2}\). So \(j(i)\) exists, is unique by (G1), and the map is injective. The centre estimate has room: \(\sqrt2(\theta+\delta_0)<n^{-1/2}\) and \((2K+1)r\le R/2=4(K+1)r\). The loss in the combination is at most \(\kappa/4\); the note needs \(\kappa/2\).
- **Lemma 7.** \(s(2R+1)\) is an integer \(\le\lfloor\ell/8\rfloor\), so the path meets every sphere that is used. Independence is used only for \(q+1\) points at mutual distance \(\ge2R+1\). Infinite clusters are included.
- **Section 5.3.** The case distinction is complete. No topological lemma is needed, because the boundary is defined as the set of all outer \(*\)-neighbours. Holes of the inner set are harmless.
- **Lemma 8.** (6.2) to (6.11) and Step 5 are correct. The current is one polynomial, not a sum over boundary points, and every monomial needs only one point \(b\); so the number of boundary points does not enter. The diagonal coefficients vanish at every order, because the recursion preserves \(J_j^*=-J_j\). The error \(e_i\) is needed only for modes with centre in \(\mathcal I\) or within \(2Kr\) of a boundary point, and for these (6.3) holds. The telescoping identity (6.11) is exact.
- **(7.1), (7.2).** \(8\cdot\frac2g c_0^2\le0.08\), \(\ell/8\le\frac12L^4+\frac12L^2\), \(32C_*p^2c_0^2\le\frac14\).
- **Lemma 9.** Proposition 2 is used with \(A=5D\), \(\kappa=e^{-L/4}\), \(R\ge\frac L4\ge C_*m^2\log R\). These are exactly its hypotheses. In (ii), \(q\ge\frac53L^2-1\ge L^2\).
- **Lemma 10.** The three terms have the exponents \(p+\frac{19}{32}\), at least \(p+\frac{11}{16}\), and one that tends to infinity. Needed is more than \(p+\frac12\).
- **Lemma 11.** The quiet shell, the last time with maximum \(\mu\), and the comparison \(\frac\mu2-\frac\mu8>\frac\mu4\) are correct. \(j_1\) is not random.
- **Section 7.4.** \(j^{3/2}(\log j)^{-1/2}\le C\log t\) gives \(j\le C(\log t)^{2/3}(\log\log t)^{1/3}\). For the moments, \(\{j_2>i\}\subset\bigcup_{j\ge i}\mathfrak B_j\), and \(T_{i+1}\le T_i^2\) with \(q=2a+1\) gives a convergent sum.
- **Theorem B and Corollary B.** (8.3), the factor \(s^{p-1/2}\nu_0\) and the choice \(\nu_0=2^{-j}|\lambda|^{-1/p}\), \(\nu\le\nu_0<2\nu\), are correct.
- **Sections 9.1, 9.2.** The table agrees with version 1, and the sentence on the companion note agrees with that note. The energy bound and the condition \(|\lambda|\nu^p>2(p+1)(D|\varepsilon|+B)\) for one-site data are correct.

## 4. Special care points

**(a) Good points.** The construction works in every \(D\ge1\): every \(*\)-path that leaves the inner set meets its boundary. Neighbouring points are strongly dependent, and the proof never treats them as independent. The events that are used depend on finitely many \(V_x\), so they are measurable. They do not depend on \(\lambda\) or on the datum. They depend on \(p\), but \(\Omega_0\) is a countable intersection over \(p\) and does not.

**(b) Flux.** There is no loss that grows with the boundary of the inner set. The cancellation of resonant monomials, the degrees, the norms and the terms from the ends of the box are correct.

**(c) Theorem A.** The order of the constants is \(C_*\) (for \(A=5D\)), then \(c_0\), \(\mu_0\), \((\lambda_*,\nu_*)\), \(\mu_1\), \(j_1\). There is no circle. Data without finite support are covered by the quiet shell. No smallness is needed, because \(\lambda\) and \(u(0)\) enter only through \(j_1\).

**(d) Theorem B.** The scaling is correct. For given \(s\) the event depends only on \(p\), \(X_0\), \(s\) and \(V/|\varepsilon|\), so it is uniform in \(\lambda\), \(\nu_0\) and \(u(0)\). Negative times follow on the same event with \(\overline{u(x,-t)}\). For all \(X\) at once see F6. In the almost sure form the exceptional set is a countable union over \(p\) and \(X\).

**(e) Attempts to break the theorems.** All failed.

- Large \(\lambda\): only \(j_1\) grows, and the result is consistent with self-trapping.
- \(\lambda=0\): the scheme is trivial and the statement is true.
- Large \(p\): \(K\) gets smaller but still tends to infinity.
- Data in \(\ell^2\) with very slow decay: \(j_1\) is large but finite.
- \(X=s^{-c}\) and \(s=s_0\) in Theorem B: the bounds for \(n\) and for the probability still hold.
- \(D=2\) with small hopping: large clusters, inner sets with holes and irregular boundaries do no harm.

**(f) Literature.** I found no earlier or parallel result that contains Theorem A, Theorem B or one of the corollaries. The credit is fair except for F1, F2 and F3. I compared the quotations, descriptions and bibliographic data of Sections 0 and 9 with the sources that are open; apart from F1 to F3 they are correct.

## 5. General points

- *Constants used before they are chosen:* none.
- *Constants that depend on something forbidden:* none. \(C\) in Theorem A, and \(c,s_0\) in Theorem B, depend only on \(p,D,\varepsilon,\rho\).
- *Statements used against statements proved:* they agree, for Propositions 1 and 2 and for (2.6).
- *Sentences stronger than what is proved or known:* F1, F2, F5.

## 6. Tests (evidence, not proof)

Scripts and outputs are in the folder `checks/general-audit-b`.

1. **Parameters** (`test_parameters.py`). All inequalities "for small \(\mu\)" of (7.1) to (7.3), Lemmas 9 to 11, Section 7.4 and Theorem B, with \(p\in\{1,2,5,50\}\), \(D\in\{1,2,3\}\), \(g\) down to 0.001, \(C_*\) up to \(10^6\) and bad values of the other constants. They hold on the whole grid from the first \(L\) with \(K\ge9\) up to \(L=10^{60}\).
2. **Lemma 8** (`test_lemma8.py`). The scheme with real boxes: \(D=1\) with \(n\) up to 109, \(p\le3\), \(K\le3\); \(D=2\) with \(n=1681\), \(p=K=1\) and irregular inner sets.
   - Antisymmetry, absence of diagonal terms, locality, degrees and norms are as stated.
   - The equation for \(\frac d{dt}U_j\) holds along the flow with relative error at most \(5\cdot10^{-12}\).
   - (6.11) holds up to the rounding error of the difference quotient (\(10^{-9}\) to \(7\cdot10^{-5}\)).
   - All bounds of the lemma hold with a large margin.
3. **Lemma 6, (6.8), Section 5.3, (8.3)** (`test_lemma6_sets_83.py`). Lemma 6 with real boxes in \(D=1,2,3\); (6.8) by complete enumeration for \(D=p=1\); 954 random inner sets; (8.3) with random and extremal functions. No violation.

In \(D=2\) the scheme was tested only for \(p=K=1\), because the number of monomials grows too fast.

## 7. What could not be read

These papers are not openly available. I know them only from abstracts, titles or descriptions in other papers.

- Fishman, Krivolapov, Soffer, J. Stat. Phys. 131 (2008) 843–865.
- Cong, Shi, Wu, J. Stat. Phys. 191 (2024) 116.
- Bourgain, Wang 2007 (see F7).
- W.-M. Wang, Canad. Math. Bull. (9 November 2026), doi:10.4153/S0008439526102884. The abstract announces quasi-periodic localized solutions "of order one", so it concerns special solutions as in F1.
- Geng, Sun, Wang 2026 (Potential Analysis 65; Math. Z. 313) and Cong, Sun, Zhang, Zhao, J. Differential Equations 490 (2027) 114957: titles only.

I read Benettin, Fröhlich and Giorgilli in a scanned text on an academic sharing page, not on the journal page.
