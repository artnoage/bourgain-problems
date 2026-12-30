*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the paper `papers/p130-tori-wave-equation-random-potential.tex`, about its first version (sha256 `1304f6b8f0b3dc93...`). The findings are carried out in the published version. The programs are in `checks/paper-wave-audit-2`. No human has checked the paper or this report. sha256 of the original report: `f67d1fda64ecf9616439a4383b948414bc87ce9d317df699c5f49ea12160ba07`.*

# Second audit of the paper "Invariant tori of full dimension for the cubic wave equation with a random potential"

The whole paper, greatest weight on Sections 7 to 13. 30 December 2026. The auditor is an AI agent; no human has checked this report.

Object: `p130-tori-wave-equation-random-potential.tex`, sha256 `1304f6b8f0b3dc93508ea31e586605f2bcd8dbdb350e85fa0d46be0482b269a4` (the expected value), and the PDF (29 pages), sha256 `647e680168f4a71541328d45b3bf87adb1cb8568b30266966efba41b2193e6a2`. My own compile of the .tex gives the same text. "Line" means a line of this .tex; notation is that of the paper.

## 1. Verdict

**The paper as a whole: VALID WITH MINOR FIXES.**

I found no mathematical error and no gap, so nothing had to be repaired. Theorem 1.1 and Corollaries 1.2 to 1.5 are proved as stated, and every numbered statement gets the verdict VALID. I read the paper four times from beginning to end and derived every display and every constant again. The two steps that I consider most critical I derived a second time in another way (Section 5).

The fixes concern only sentences about the results and the credits. No proof has to be changed. Findings 1 and 3 should be corrected before the paper is published.

## 2. Findings

**Finding 1. Two sentences say more than is proved.** Minor, but one of them is in the abstract.

* Line 72 (abstract): "For a fixed sequence of actions we obtain tori for almost every potential and all small \(\mu\)." Corollary 1.5 gives tori with the actions \(c(\mu)I_j\), \(1\le c(\mu)\le1+\mu^{1/13000}\), not with the actions \(I_j\). Section 12 (line 1253) says itself that exactly prescribed actions for all small \(\mu\) are not proved. Corrected text:

```latex
For a fixed sequence $(I_j)$ we obtain, for almost every potential and all small $\mu$, such tori with the actions $c(\mu)I_j$, where $c(\mu)\to1$ as $\mu\to0$.
```

* Line 101 (end of Section 1.1): "exponential decay with an explicit rate if the potential is real analytic". Corollary 1.3 needs the lower bound \(\kappa_i\ge c_0e^{-ai}\). For a real analytic potential whose coefficients decay faster, the paper needs a faster decay of the actions (Corollary 1.4). Corrected text:

```latex
... and exponential decay with an explicit rate if they decay exponentially, so that the potential is real analytic.
```

**Finding 2. The event \(G\) also depends on \(U\)** (line 148, after Theorem 1.1). Very minor. The construction uses \(U\) in the low modes (6.5) and in the weights (6.9). Corrected text:

```latex
The event $G$ which we construct depends on $\mu$, on $U$, on $(\kappa_i)$ and on the sequence $(I_j)$.
```

**Finding 3. The paragraph "Another proof" is incomplete** (line 1288). Irrelevant for the mathematics, but a question of credit. I compared it with Section 0 of the companion note only.

* What the paragraph says about the note is correct: title, odd polynomial nonlinearities, deterministic part of the potential, potentials that are not small, exponent \(2\cdot10^6(K+1)\), normal form for large momentum, decisions for whole classes of indices.
* It does not say that Section 0 of the note also contains results for coefficients that decay faster than every power (Theorem 4) and for small random real analytic potentials with \(I_j\approx j^{-M}e^{-2raj}\) (Theorem 5). The second one is the type of Corollary 1.3.
* It does not say that the note uses the same main tools: \(\ell^s\)-quasi-norms with an absolute exponent \(s\), postponed small divisors controlled by a conditional expectation with majorants that do not depend on them, and weights that change with the level. The paper lists these tools under "What is new here".
* "Audited by others" should say "by other AI agents". It should be said that no human has checked the note, and the repository should be named.
* "Theorem 1.1 for general \(U\) and Corollary 1.4 are proved only here" agrees with Section 0 of the note. "Found independently of this one" I cannot check.

Corrected text (complete paragraph):

```latex
\head{Another proof.} A second proof of results of the type of Corollaries~\ref{cor:poly} and \ref{cor:analytic}, found independently of this one, is in the note \emph{Full-dimensional tori with polynomially decaying actions for the nonlinear wave equation with a random potential $V(x)$ and Dirichlet conditions} (file \texttt{NOTE-WAVE-RANDOM-POTENTIAL.md} in the folder \texttt{source/}\allowbreak\texttt{hunt-2026-12-29/}\allowbreak\texttt{targets/p130} of the repository \url{https://github.com/paatai/bourgain-problems}). It was also written by an AI agent and audited by other AI agents; it is not refereed, and no human has checked it. That proof, too, works with $\ell^s$-quasi-norms with an absolute exponent $s$ and with weights that change with the level, and it postpones terms with small divisors and controls them by a conditional expectation. It treats the high modes in a different way: it removes the terms with a large momentum by a normal form, and decides for whole classes of Fourier indices whether they are removed or postponed. It treats odd polynomial nonlinearities and potentials with an additional deterministic part, for polynomially decaying coefficients and under additional assumptions also potentials that are not small, and the exponent $2\cdot10^6(K+1)$ of the actions is smaller than the one in Corollary~\ref{cor:poly}. It also contains results for coefficients which decay faster than every power and, with exponentially decaying actions, for small random real analytic potentials. Theorem~\ref{thm:main} for general $U$, with constants that do not depend on $U$, and Corollary~\ref{cor:nolower} are proved only here.
```

**Finding 4. Two references have appeared in journals** (lines 1302 and 1312). Very minor; data from Crossref. [CGP2]: Regul. Chaotic Dyn. 29 (2024), no. 4, 677–715, with the spelling "Renormalisation". [Yu]: Sci. China Math. 57 (2014), no. 7, 1479–1486.

**Finding 5 (optional). Literature** (lines 1264 and 1266).

* Yuan's Problem 1 stands in a survey of systems with interactions of short range; this could be said. According to Tong and Li the question of polynomial decay is stated in S. Kuksin, Amer. Math. Soc. Transl. Ser. 2, 212 (2004), 237–258, Problem 7.1, and in J. Bourgain, Russian Math. Surveys 59 (2004), 231–246, Section 3. I have not read these two papers.
* J. Pöschel, Ergodic Theory Dynam. Systems 22 (2002), no. 5, 1537–1549, treats a Schrödinger equation with a true potential \(V(x)\) and a smoothing nonlinearity. It is an exception to "a Fourier multiplier supplies the parameters". I know it from its abstract and from the description in [BMP1].
* J. Bernier and M. Procesi, arXiv:2610.26044v1 (19 October 2026), construct full-dimensional tori of Schrödinger equations on the circle without external parameters; the actions are found in the proof, not prescribed.

**Finding 6 (optional). Readability.**

* Line 191: "at most two of its letters belong to high modes" is used before "letter" is defined. Better: the length is \(\sum_j|k_j|\), and the sum of \(|k_j|\) over the high modes is at most 2.
* Line 199: the list of letters with several meanings lacks \(H\) (Hamiltonians and scales), \(G\) (events and series) and \(u\) (torus map, number, point).
* Line 1252: \(\sum_i\kappa_i\le r_*\) is also used in (6.8), where any other bound would do.

## 3. The numbered statements

"Absolute" means: independent of \(N,n,j,\mu,U,(\kappa_i),(I_j),c_0\).

| Statement (line) | Verdict | Constants depend on | Main points checked |
|---|---|---|---|
| Theorem 1.1 (115) | VALID | \(\mu_0\) on \(c_0\) only; \(C\) absolute; \(G\) on \(\mu,U,(\kappa_i),(I_j)\) | each of (0)–(iv) traced to its display; \(19/640>1/40\), \(9/160>1/40\), \(1/5120>1/6000\) |
| Corollary 1.2 (152) | VALID | \(\mu_0(c_0)\), not on \(K\) | \(U(i)=K\log i\) |
| Corollary 1.3 (160) | VALID | \(\mu_0(c_0)\), not on \(a\) | \(U(i)=ai\); strip and amplitudes in line 164 |
| Corollary 1.4 (166) | VALID | \(\bar\mu_0=\mu_0(1)\) absolute | \(U\ge0\) and nondecreasing because \(\kappa_i\le r_*<1\) |
| Corollary 1.5 (173) | VALID | \(\mu_1(v)\) on \(v,(I_j),(\kappa_i),U,c_0\); \(c(\mu)\) on \(\mu\) only | Borel–Cantelli with \(\mu_n=n^{-12000}\), scaling of all five items |
| Lemma 2.1 (225) | VALID | absolute | contraction, Cauchy \(160r_*=1/16\), identification of the eigenvalue |
| Lemma 2.2 (264) | VALID | \(C_2\) absolute | (2.4); at most 8 values \(b'\) |
| Lemma 4.1 (392) | VALID | no constants; nothing depends on \(N\) | convergence in (d), positivity of all Taylor coefficients |
| Lemma 4.2 (439) | VALID | absolute; not on \(N\) | combinatorial factors, injectivity of the index maps |
| Lemma 4.3 (480) | VALID | absolute, for \(s\le1/100\) | \(2(8e)^s\le3\) |
| Lemma 4.4 (497) | VALID | absolute | domains, formal series equals function |
| Lemma 5.1 (539) | VALID | none | \(J\)-degrees; also tested in exact arithmetic |
| Proposition 5.2 (560) | VALID | absolute; not on \(N,\omega,\mathcal R,\mathcal K\) | all signs, \(16+495+150\le1000\) |
| Remark 5.3 (614) | VALID | none | part (4) is what Section 8 needs |
| Lemma 6.1 (679) | VALID | \(H_0\ge\) absolute | \(1440\cdot1.02\cdot400=587520\), \(587520\,\alpha<r/3\) |
| Lemma 6.2 (715) | VALID | none | second derivation in Section 5 |
| Lemma 6.3 (729) | VALID | \(C_4\) absolute; \(H_0\ge\) absolute | four contributions \(p=0,\dots,3\), uniform in \(N\) |
| Lemma 7.1 (763) | VALID | \(H_0\ge\) absolute | Cauchy on the ancestors' neighbourhoods |
| Lemma 7.2 (797) | VALID | \(4/c_0\); \(H_0\ge\) absolute and (6.7) | see (a) below |
| Proposition 7.3 (822) | VALID | \(H_*(c_0)\): absolute, (6.7), \(2^{H_0/50}\ge1392/c_0\) | see (a) and Section 5 |
| Remark 7.4 (862) | VALID | none | \(\mathcal J_n\) empty is harmless |
| Proposition 8.1 (878) | VALID | \(H_{**}(c_0)\): absolute, (6.7), \(H_*(c_0)\) | see (b) and Section 5 |
| Bound (8.9) (991–995) | VALID | absolute | selected cells, sum over the levels |
| Lemma 9.1 (1016) | VALID | absolute | Taylor series, Picard iterates, Fatou |
| Lemma 9.2 (1039) | VALID | \(H_0\ge\) absolute | downward induction |
| Lemma 9.3 (1047) | VALID | \(H_0\ge\) absolute | compositions stay in the domains |
| Proposition 9.4 (1083) | VALID | none | see (c) |
| Lemma 9.5 (1103) | VALID | \(\gamma_k\) on \(k\), \(\kappa_i\) (\(i\in\operatorname{supp}k\)), \(H_0\) and the chosen \(\varsigma_k\); not on \(N\) | level \(n(k)\) chosen after \(k\) |
| Remark 10.1 (1209) | VALID | none | follows from (9.7) and Lemma 6.1(a) |
| Remark 11.1 (1238) | VALID | \(C_1\mu\le\mu_0(c_0)\) | scaling |
| Section 12 | VALID | — | the numbers \(5\cdot10^6\), 256000 and 32000 are confirmed |
| Abstract, text of Sections 1.1 and 1.2 | VALID WITH MINOR FIXES | — | Findings 1 and 2 |
| Section 13 | VALID WITH MINOR FIXES | — | Findings 3 to 5 |

**Order of the choices.** First \(r_*,\alpha,s\); then \(M\) and \(r\) from (6.2); then \(H_0\), larger than an absolute constant and than two bounds that depend on \(c_0\); then \(\mu=2^{-640H_0}\). No constant is used before it is chosen. The largest absolute lower bound is \(H_0\ge5136601.2\), from (8.6); this agrees with "\(H_0>5\cdot10^6\)" in Section 12.

## 4. The most delicate points

**(a) Section 7, the probability of a small divisor.**

* *Only low parameters are moved.* The direction is \(d=\operatorname{sgn}k'^\flat\). Along \(d\) the derivative of \(\lambda_j^2\) is \(d_j\) up to \(1/16\), uniformly in \(j\) (Lemma 2.1(c)). With the earlier frequency corrections the derivative of \(\omega_j^{(n)}\) is \((d_j+\vartheta_j)/(2\lambda_j)\), \(|\vartheta_j|\le1/8\) (Lemma 7.1(b)). Every high mode is larger than every low mode. So the derivative of \(k'\cdot\omega^{(n)}\) is at least \((7/16-2/16)/\lambda_{i_0}\ge5/(16L_n)\ge1/(4L_n)\). This is correct.
* *One or two high letters.* With a nonzero low part they are covered by this bound. Without low part the index has length at most 2, \(\sum_jjk'_j\) is a nonzero integer, and the divisor is at least 0.98.
* *All pairs with the same difference.* If \(b\ge4L_n^2\), only \(\delta=\pm(e_b-e_j)\) with \(j\) high can give a small divisor. In all other cases, also for a low partner \(j\), the divisor is at least \(3L_n^2-1/100\). Then \(b-j\le L_n^2+1\). For \(j>2^{H_n/3}\) one event for each integer \(c\) contains all pairs with \(b-j=\mp c\); for \(j\le2^{H_n/3}\) there are few pairs. The sum \(648+32+16=696\) and the exponent \(\frac13-\frac1{27}-\frac9{400}=0.2737\ldots>\frac14+\frac1{50}\) are right.
* *Combinations that vanish identically or are always small* do not exist in \(\mathcal K_n\), because of the lower bound for the derivative and the bound 0.98.
* *No index escapes.* If \(k\) is low and \(|k'-k|_1\le2\), \(k'\ne0\), then \(k'\in\mathcal K_n\). So an index outside \(\mathcal K_n\) contributes only to entries with \(k\) not low, which gain from the weights, or to entries with \(p\ge2\), which gain from the radius. An index in \(\mathcal K_n\) is removed or postponed, and the postponed ones are controlled by \(\mathcal D(k)\). The index 0 goes into the frequencies.
* *The frequencies depend on the parameters.* \(\mathcal R(\mathcal C')\) and \(\mathcal D(k)\) are defined with \(\omega^{(n)}\) from the start of the level, a fixed analytic function on \(\mathcal C_*\). So the conditional probability given \(\mathcal C\) makes sense. During the 18 sub-steps \(k\cdot\omega\) changes by at most \(L_n2^{-20H_n}\), so the divisors stay above \(\frac12\,2^{-H_n}\).

**(b) Section 8, the iteration.**

* *One Markov inequality for each scale.* The numbers \(d_k\) come from majorants on the parent cell, built with \(\mathcal K_n\) instead of \(\mathcal R(\mathcal C')\); they are the same for all sub-cells, and \(\sum_kd_k\le1\). Hence the average of \(\sum_kd_k\mathbf 1[\mathcal C'\in\mathcal D(k)]\) is at most \(2^{-H_n/4}\). There is no circularity.
* *Every entry of \(E_{i+1}\) is covered.* With \(\mathsf H=H_{n,i}\) the four contributions are \(1100\cdot2^{-56s\mathsf H}\), \(7\cdot2^{-59s\mathsf H}\), \(6\cdot2^{-99s\mathsf H}\) and \(2^{(1/50-1/8)H_n}\). The target is \(2^{-50s\mathsf H}\ge2^{-H_n/100}\). The part of \(P_{\le1}W_i\) with index 0 stays in \(E_{i+1}\) and goes into the frequencies in the next sub-step. Postponed indices are examined again at the next level.
* *Measure.* The bad sets have total probability at most \(2\cdot2^{-H_0/8}\), with Lemma 9.5 at most \(3\cdot2^{-H_0/8}=3\mu^{1/5120}\le\mu^{1/6000}\).
* *Domains.* Every selected cell has selected sub-cells, because \(2^{-H_n/8}<1\), and \(\mathbb P(G_N)>0\). The complex neighbourhoods have the width \(r_*2^{-m_{n-1}}\) in the sup norm of \(v\); Cauchy's estimate costs \(2^{2H_{n'}+1}\) against the gain \(2^{-20H_{n'}}\). The maps \(\mathcal T_{\rho_{n,i}/4}\to\mathcal T_{3\rho_{n,i}/8}\) can be composed.

**(c) Section 9, the systems with \(N\) modes.** The iteration converges for every \(v\in G_N\), a set of probability at least \(1-2\cdot2^{-H_0/8}\). \(\{J=0\}\) is invariant in the limit, because \(Q\) has \(J\)-degree at least 2 and \(E\to0\). The torus has dimension \(N\): all \(A_j>0\), and (9.8) gives injectivity. The bounds (9.7) and (9.8) do not depend on \(N\). It is essential that (9.8) is relative to \(A_j\), and it is, because \(\partial_{\theta_j}z_0\) has size \(A_j\) and \(\|D\Psi_l-I\|_{0\to1}\le\eta\). The actions are exactly \(\mu I_j\), because the maps are symplectic and the loop integral passes to the limit. Rational independence needs one more exclusion of parameters. Lemma 9.5 does it correctly, with numbers \(\gamma_k\) that do not depend on \(N\).

**(d) Section 10, the limit.** \(G\) is the limes superior of the events \(\{v^N\in G'_N\}\). So it is a Borel set, and Fatou's lemma for the complements gives the bound. For fixed \(v\in G\) a subsequence is chosen that depends on \(v\); uniqueness or a measurable choice is neither claimed nor needed. Compactness is correct: the tail bound (10.1) is uniform in \(N\), only finitely many \(k\) have \(w_\infty(k)\le\Lambda\), and \(\{|\zeta|_1\le1\}\) is compact in the energy norm. The eigenvalues and eigenfunctions for \(v^N\) converge to those for \(v\). In the equation \(\Pi^N\) is moved to the test function, and the cubic term converges in \(L^2\). Injectivity follows from (10.2) and \(\eta<2/\pi\). The actions pass to the limit (strong times weak-\(*\) convergence), and \(|k\cdot\omega|\ge\gamma_k\) survives.

**(e) Section 11, the corollaries.** All correct. In Corollary 1.5 the number \(c(\mu)=\mu_n/\mu\), \(\mu_{n+1}<\mu\le\mu_n\), depends on \(\mu\) only; how small \(\mu\) has to be depends on \(v\). The exceptional null set depends on \((I_j)\), as Section 12 says. In Corollary 1.4 the function \(U(j)=\log(1/\min_{i\le j}\kappa_i)\) is allowed for every sequence \(\kappa_i>0\) with \(\sum\kappa_i\le r_*\), and \(c_0=1\).

**(f) Does the theorem prove too much?** I found no contradiction with known facts.

* *Tong and Li, arXiv:2610.22072v4.* Their non-persistence theorem concerns special multipliers of another equation. Theorem 1.1 speaks of events of large probability and Corollary 1.5 of almost every \(v\), so exceptional potentials are allowed.
* *Resonances that no parameter can move.* Example: \(\lambda_b-\lambda_j-\lambda_{b'}+\lambda_{j'}\) with \(b-j=b'-j'\) and four high modes. The proof does not try to move them. Such an index is not in \(\mathcal K_n\), it keeps at least two high letters in all entries with \(p\le1\), and it gains from the weights until its modes become low. At that level the parameters are large enough compared with the threshold.
* *The resonant limit \(V\to0\).* Corollary 1.4 then allows only actions below \((\min_{i\le j}\kappa_i)^{2r}\). The nonlinear effect is far smaller than the effect of the potential.
* *Forced oscillations.* \(y_1^3\) forces the mode 3 with an amplitude that can be much larger than \(a_3\). This agrees with the theorem: (iii) concerns only the coefficient at \(e^{-i\theta_j}\), and Section 12 says so.
* *Exact resonances such as \(3\lambda_1=\lambda_3\)* (near \(v_3=9v_1\)) occur only for a null set of parameters.
* *Extreme data.* I also tried \(U(1)\) huge, \(U\) with jumps, super-exponentially small \(\kappa_i\), tiny \(c_0\), \(N<L_n\) and actions for which the torus is almost finite-dimensional. Nothing breaks.

**(g) Sections 1.1, 12, 13 and the references.**

* *Quotations.* Both quotations from Bourgain (pp. 202 and 230), the number "Proposition 6.1.3" (p. 229) and the hypotheses of his Section 6 agree with the page scans of the journal. The quotation from [CGP1] (p. 4), Yuan's Problem 1, Theorem 1.4 of [CY], Theorem 1.4 of [CLW], and the statements and ideas attributed to [TL] (v4) are correct.
* *Use of the literature.* It is true that the proofs use only textbook facts.
* *Bibliography.* All versions and dates of the arXiv papers agree with the arXiv data, the journal data with Crossref. Only the two entries of Finding 4 are not up to date.
* *Priority.* I searched again on 30 December 2026: arXiv, Crossref, zbMATH Open, the web, and one query on Hexagon. I found no paper with an explicit decay of the actions for full-dimensional tori of a wave equation with a multiplicative potential. The sentence in line 1268 is careful and fair.
* *"Another proof":* Finding 3.

**(h) Form.** The author line and the author field of the PDF are exactly "Curated by Paata Ivanisvili", without affiliation, address or e-mail. The abstract says that the proofs were generated using Grok Bot using Grok Build, are unrefereed and have not been checked by a human. No name of an agent appears. The only path is the public repository path in "Another proof". The abstract claims nothing unproved apart from the sentence in Finding 1.

## 5. Second derivations of the two most critical steps

**First step: Proposition 7.3 together with Steps 3 and 4 of Proposition 8.1.** Fix a level \(n\) and a cell \(\mathcal C\). Write \(H=H_n\), \(q=2^{H/400}\), \(L=q^2\), \(m=m_{n-1}\), and \(\ell_i=\kappa_i2^{-m}\) for the half-sides.

1. *Derivative, by the Feynman–Hellmann formula.* With \(W(\cdot)\) from (2.1), \(D\Lambda_j[d]=c_j^2\sum_{l,l'}\eta_{jl}\eta_{jl'}W(d)_{ll'}\). Here \(|W(d)_{ll'}|\le2\), \(W(d)_{jj}=d_j\) and \(\sum_{l\ne j}|\eta_{jl}|\le10r_*\) on the real cell. Hence \(|D\Lambda_j[d]-d_j|\le40r_*+300r_*^2<0.0157<1/16\). The earlier corrections \(\sigma^{(n')}\) add at most \(0.0202\) to \(\vartheta_j\) in Lemma 7.1(b). So \(|\vartheta_j|<1/8\), with room.
2. *Density, by the divergence theorem.* Let \(X=k'\cdot\omega^{(n)}\) with \(k'^\flat\ne0\), \(d=\operatorname{sgn}k'^\flat\), \(S=\operatorname{supp}d\) and \(\partial_dX\ge\beta=1/(4L)\). For continuous \(g\ge0\) with compact support and \(\Gamma'=g\), \(\Gamma(-\infty)=0\), we have \(\beta\int_{\mathcal C}g(X)\,dv\le\int_{\mathcal C}\partial_d(\Gamma\circ X)\,dv\le\|g\|_1\sum_{i\in S}|\mathcal C|/(2\ell_i)\). So \(X\) has a density bounded by \(\varrho_0=\sum_{i\in S}1/(2\ell_i\beta)\le2c_0^{-1}q^5\,2^m\). This is (7.5) again.
3. *Counting with a free cut \(R\).* For low \(k\) let \(B_k\) be the event that some \(k'\in\mathcal K_n\) with \(|k'-k|_1\le2\) has \(|k'\cdot\omega^{(n)}|\le u_0:=2\cdot2^{-H}\). There are at most \(81q^8\) indices with all changes below \(4L^2\), at most \(4Rq^4\) pairs with \(j\le R\), and at most \(4q^4\) integers \(c\) for the pairs with \(j>R\). The density bound gives \(\mathbb P(B_k|\mathcal C)\le2\varrho_0\bigl[81q^8u_0+4Rq^4u_0+4q^4\bigl(u_0+\frac1{50R}\bigr)\bigr]\). With \(R=2^{H/2}\) and \(m\le H/27+1\) this is at most \(1432\,c_0^{-1}2^{-0.44H}\). So the exponent \(1/4\) of the paper is not borderline.
4. *Conclusion.* \(\mathbb E\bigl[\sum_kd_k\mathbf 1_{\mathcal D(k)}\big|\mathcal C\bigr]\le\sup_k\mathbb P(B_k|\mathcal C)\sum_kd_k\le2^{-H/4}\). So outside a proportion \(2^{-H/8}\) of the sub-cells the postponed low entries contribute at most \(2^{-H/8}\) to the quasi-norm at the radius \(r_i/2\). The passage to the new radius costs at most \(2^{80\alpha sH}=2^{H/50}\). The result \(2^{-0.105H}\) is far below the target \(2^{-H/100}\).

Remark: a union bound over the at most \(2^{H/8}\) indices with \(d_k\ge2^{-H/8}\) would not control the sum of the small \(d_k\). Markov's inequality does, and this is why it is the right tool.

**Second step: the limit \(N\to\infty\).** The metric \(\sum_jA_j\operatorname{dist}(\theta_j,\theta'_j)\) gives the product topology of \(\mathbb T^{\mathbb N}\), which is compact. By (9.8) the maps \(h^N\) are equi-Lipschitz for this metric. Since \(h^N_0=0\) (the Hamiltonian is even), (9.8) also gives \(|h^N|_1\le2\pi\eta\sum_jA_j\le1\). The set \(\{|\zeta|_1\le1\}\) is compact in the energy norm. The Arzelà–Ascoli theorem gives a uniformly convergent subsequence; the tail bound (10.1) is not needed. By Duhamel's formula the limit is a mild solution, since \(V^N\to V\) uniformly and \(\Pi^N\to1\) strongly. For the actions no weak-\(*\) limit is needed. If two loops \((Y,Z)\), \((Y',Z')\) are Lipschitz in \(L^2\) with constant \(\Lambda\), then integration by parts in \(\theta_j\) shows that their actions differ by at most \(\Lambda(\sup\|Z-Z'\|+\sup\|Y-Y'\|)\). Injectivity and \(|k\cdot\omega|\ge\gamma_k\) follow as in the paper. The result is the same.

## 6. Tests

The tests cannot replace the proof. The regime of the theorem, \(H_0>5\cdot10^6\), cannot be simulated; the tests check algebra, signs and single inequalities.

| Script | Test | Result |
|---|---|---|
| `t_algebra.py` | (4.1), (4.2), (4.6), Lemmas 4.2(a) and 5.1, (5.2), Proposition 5.2(b) to order 3; exact rational arithmetic, \(N=3\) | all identities exact |
| `t_norms.py` | Lemma 4.2(b) on 400 random pairs; Lemma 4.1(d) | left side at most 0.42 of the right side in Lemma 4.2(b), at most 1.0 (attained) in Lemma 4.1(d) |
| `t_linear.py` | Lemmas 2.1 and 2.2 | far inside the bounds; derivative error 0.0016 against 1/16 |
| `t_prob.py` | Lemmas 6.2 and 7.2(b), Monte Carlo, 40 random boxes and indices | probability at most 0.74 times the bound |
| `t_freq.py` | iteration (5.3), (5.6), exact arithmetic, \(N=1,2,3\) | frequencies agree exactly with classical perturbation theory to second order at \(I_j=A_j^2\) |
| `t_torus.py` | the torus of system (3.1) with \(N=3\) and a true potential, compared with direct integration up to \(t=3000\) | relative error down to \(1.6\cdot10^{-9}\) (linear torus: 0.24); errors of the solution and of the actions have the expected order in \(A^2\) |
| `t_constants.py` | all fixed inequalities and all lower bounds for \(H_0\) | all hold; the \(c_0\)-conditions are those of Section 12 |

## 7. Readability

An expert can read the paper without outside help. Section 1.3 is a good guide, and the constants are explicit, so every inequality can be checked. Apart from Finding 6 I have only remarks:

* Nothing is wrong or misleading in the proofs. Lemmas 9.1 and 9.2 and the bound (9.7) are needed only for the tail bound (10.1) and for Remark 10.1; Theorem 1.1 follows without them (Section 5, second step). They could be kept for Remark 10.1. Remark 11.1 is not needed.
* Section 12 says that the torus lies in \(H^1_0\times L^2\). It even lies in \(H^2\times H^1_0\): by (10.2) and \(\sum_jj^2A_j<\infty\) the map \(t\mapsto u(\theta+t\omega)\) is Lipschitz in \(|\cdot|_1\), so \(y_t\in H^1_0\), \(y_{tt}\in L^2\), and the equation gives \(y_{xx}\in L^2\). No change is needed.
* The header of the companion note names two files with an independent proof of its Theorems 1 and 5 for the cubic equation. I have not opened them. If this paper grew out of them, one sentence in "Another proof" could say so.

## 8. Limits of this audit

* The preprint SSRN 5554672 (Li, Wang, Wu, 2025) could not be opened; neither text nor abstract is freely accessible. The paper says this honestly. It is the only text known to me that could affect the priority statement.
* Pöschel 2002 I know only from the abstract and from other papers.
* OpenAlex (daily limit) and Zenodo (access refused) could not be searched. On Hexagon I made only one query.
* Of the companion note I read only the header and Section 0. I read no report about it.
