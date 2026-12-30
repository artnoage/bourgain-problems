*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the audited version of `NOTE-LATTICE-WITHOUT-PARAMETERS.md`, Sections 0, 1, 2, 3.1 and 4 to 7. The findings F1 and F3 to F6 are carried out in the published version. The quotations which are named in F2 as not checked are replaced there by the sentence of the abstract, and what the text said about the hypotheses of that article is removed. The programs are in `checks/lattice-audit-a`. sha256 of the original report: 68c167d511ea4f85962cff92d48d990cdf4cad5c394d240e45d50e83a3228b86.*

# Audit A of `NOTE-LATTICE-WITHOUT-PARAMETERS.md`: Sections 0, 1, 2, 3.1, 4, 5, 6, 7

Object: the audited version of `NOTE-LATTICE-WITHOUT-PARAMETERS.md`, 69229 bytes, sha256 0a529255305656983dbcd6d4c07400460bae88bc4eee06729b20b13577f0c18c (checked).
Date: 30 December 2026. [A] and [D] are the companions `RESULT.md` and `NOTE-GIVEN-DATUM.md`.

## 1. Result

**Verdict for the part as a whole: VALID WITH MINOR FIXES.**

I found no mathematical error in my part. Every inequality, constant and quantifier of Sections 1, 2, 3.1, 4 and 5 was derived again. The fixes concern Section 7 (a missing reference, which limits one claim of novelty) and some wording.

The verdicts on Theorems 1 and 2 are conditional. They take (3.20) to (3.23), Section 3.10 and Theorem D (Theorem 3 of [D]) as given; Section 3 is the subject of `AUDIT-LATTICE-B.md`, Theorem D a subject of `AUDIT-GIVEN-DATUM-A.md`. Proposition 1 does not depend on them.

| Statement | Verdict |
|---|---|
| Section 0 (summary) | VALID |
| Section 1: normalisation, example, comments 1 to 3, remarks after Theorem 2 and Proposition 1 | VALID |
| Section 2.1: exponents (2.1), cells, (1.4) with \(C_2=1\) | VALID |
| Section 2.2: \(\mathbb E\,S\le CA^\gamma\), (2.2) | VALID |
| Section 2.3: measurability of \(\mathcal A\) | VALID |
| Section 2.4 and **Theorem 1** (given Theorem 2) | VALID |
| Section 3.1: (3.1), (3.2), (3.3) | VALID |
| Section 4.1: the limit | VALID |
| Section 4.2 and **Theorem 2** (given Section 3): (1.6), (i) with uniqueness, (ii), (iii), (iv), (v) | VALID |
| **Proposition 1** (a), (b), and the conclusions drawn from it in Sections 0 and 1.4 | VALID |
| Section 6 | VALID WITH MINOR FIXES (F5, F6) |
| Section 7 | VALID WITH MINOR FIXES (F1 to F4) |

## 2. Findings

### F1. Missing reference, and a claim of novelty which is too wide (Section 7, first list). Minor, but should be corrected.

Z. Tong and Y. Li, arXiv:2508.13501v3 (31 March 2026), Theorem 3.1 (p. 13) with p. 15, treat chains without external parameters in which the actions modulate the frequencies. They get tori of full dimension whose actions may decay like a power, if the coupling constants are small and decrease fast with the site. The authors' own later description (arXiv:2610.22072v4, p. 7) is: for every \(M>1\), actions between \(a\langle n\rangle^{-M}\) and \(2a\langle n\rangle^{-M}\), where "the admissible coupling strengths depend on the site". [A], Section 9, quotes this paper; the present text does not.

So "the polynomial rate of decay" is not new as such for lattices without external parameters. New is the polynomial rate for a coupling which has the same strength at all sites. The theorems are not affected.

Corrected text, as a further item of the list:

> Z. Tong and Y. Li, arXiv:2508.13501v3 (31 March 2026), Theorem 3.1 (p. 13), consider chains \(x_n''+V'(x_n)=\varepsilon_nW'(x_{n+1}-x_n)-\varepsilon_{n-1}W'(x_n-x_{n-1})\) without external parameters and obtain almost periodic solutions on tori of full dimension with prescribed Diophantine frequencies. The actions may decay like a power (p. 15: \(\xi_n>\langle n\rangle^{-\varsigma-2}\)). The constants \(\varepsilon_n\) have to be small and to decrease rapidly with \(n\) (their example is \(\varepsilon_n\sim qe^{-R|n|}\)).

And in the item on Cong, Liu, Zhang and Zhao:

> Among the results for a coupling of the same strength at all sites this is the closest to ours. [...] New here are: the polynomial rate of decay for such couplings and its critical value, [...]

### F2. Quotations which I could not check (Section 7, Cong, Liu, Zhang, Zhao). To be confirmed by the author.

The article (J. Stat. Phys. 193 (2026), 132) is not openly available (OpenAlex also lists it as closed, without a copy in a repository), and I found no arXiv version. On the publisher's page I could read the abstract, the reference list and the appendix. They support: title, authors, "for any fixed potential V", short range, \(\mathbb Z^d\), weights \(e^{w\ln^\sigma}\) with \(\sigma>1\).

I could not check: the exact Hamiltonian, "for most initial actions" (the abstract says "plenty of"), Assumption 1.1, "could be relaxed", and "which leads to much weaker small-divisor estimates". The section begins with "Only texts which we have read are quoted", so the author should confirm these places and say how the article was accessed.

### F3. Imprecise description of arXiv:2610.26044v1 (Section 7, partial differential equations). Cosmetic.

"with amplitudes which decrease super-exponentially" should be "with reference actions \(\xi\) which decrease super-exponentially". The authors remark on p. 7 that this "does not imply that the solutions [...] have space Fourier coefficients which decay super-exponentially".

### F4. Further references (Section 7). Optional.

* Y. Wu and X. Yuan, arXiv:1810.03135v1, Theorem 1.1 and Corollary 1.2 (p. 4): full dimensional tori for chains of short range "in the absence of exterior parameters", with super-exponentially decaying actions.
* D. Dolgopyat, B. Fayad and J. Paradela, arXiv:2605.15928v1, Theorem A: full dimensional tori for weakly interacting particles without external parameters, with exponentially decaying masses.
* L. Chierchia and P. Perfetti, J. Differential Equations 116 (1995), 172–201 (read: mp_arc 93-25, Sections 1 and 6): infinitely many coupled rotators on \(\mathbb Z^d\) without external parameters. Couplings of finite range with the same strength at all sites are admitted, and no smallness is needed. Theorem 6.1 gives uncountably many maximal almost periodic solutions. Their frequencies, and hence their actions, grow very rapidly with \(|i|\). So the regime is opposite to the one of Theorem 1, but this is an older result on tori of full dimension for a lattice without parameters.
* W. De Roeck and F. Huveneers, arXiv:1305.5127v2 (introduction): in chains without disorder the energies of the sites play the part of random frequencies. They prove slow transport, not tori, but it is the same idea.

### F5. Section 6, item 3. Cosmetic.

"so that a coupling of higher order remains" is not complete. A Birkhoff normal form does not remove the integrable terms of low order, for example \(|q_i|^2|q_j|^2\). They change the twist, which may then degenerate: \(\frac12|q_1|^4+\frac12|q_2|^4+|q_1|^2|q_2|^2=\frac12(|q_1|^2+|q_2|^2)^2\). Suggested addition: "apart from integrable terms such as \(|q_i|^2|q_j|^2\), which change the twist and require a condition of non-degeneracy". Nothing is claimed there, so nothing is wrong.

### F6. Wording. Cosmetic.

* Section 6, item 2: "For a special \(V\) the critical power may be smaller. For almost every \(V\) ..." contradicts itself in tone. Better: "For other \(V\) the critical power may be smaller, for \(r<3\) even for almost every \(V\in[0,1]^J\): ...".
* Section 6, item 1: the mutual singularity for different \(A\) holds in case (U) too, by the law of large numbers.
* Section 1.4, last sentence: Proposition 1(b) is stated with the prefactor \(|q_j^0|\), which is the form of Theorem 1. The sentence speaks of deformations of any torus \(\{|q_j|^2=\text{const}\}\). The proof gives this without change if \(|q_j^0|\) is replaced by arbitrary \(r_j>0\); one could say so in (b).
* Conventions: the list of letters with two meanings lacks \(G\) (number in (3.2), function in Lemma 1(b) and in (H2), (H3)), \(X\) (Sections 3.4, 3.5, 4.1, 4.2 and the function in Section 5), \(a\), \(b\) (Section 5) and \(\delta\) (Sections 3.4, 4.2, 5).

## 3. What was checked, in six groups of questions

### (a) Section 2

* **The exponent.** \((2+2\kappa)(\frac12-\kappa)=(1+\kappa)(1-2\kappa)<1\) for every \(\kappa>0\). \(M(r-1-2\kappa)(\frac12-\kappa)>d\) is possible for small \(\kappa\) if and only if \(M>2d/(r-1)\). So the condition is exactly the one of the theorem.
* **Cells.** The four inequalities hold for all three types of cells. \(\Delta_j\le a_j\) gives \(1/a_j\le1/\Delta_j\), so \(C_2=1\) is right.
* **Suprema and infima over all sites.** \(a_i\le(1+|i-j|)^Ma_j\) holds in both directions; \(\min(1,u)\ge1/(1+u^{-1})\). So \(\overline\xi_j\le Ca_jU_j\) and \(\underline\xi_j\ge a_j/(CU_j')\) with constants which do not depend on \(j\).
* **Moments.** \(\mathbb E(1+u^{-1})^\beta<\infty\) exactly for \(\beta<1\) in case (G). Only \(p(2+\varsigma)(\frac12-\kappa)<1\) is used. Hölder's inequality with \(p\) for \(U'\) and \(p/(p-1)\) for \(U\) is right.
* **Measurability.** \(K_j(\theta+t\omega)\) is jointly continuous in \((x,\omega,\mathsf x,g)\) for fixed \((\theta,t)\), by dominated convergence. So all conditions are Borel conditions in a Polish space, and \(\mathcal A\) is analytic, hence universally measurable.
* **Fubini.** \(S\) depends on the cells only. For every pair (cells, \(\theta^0\)) with \(S\le\varepsilon\) the section of \(\mathcal A\) is universally measurable and contains the Borel set \(\mathcal G\) for this pair. So it does not matter that \(\mathcal G\) depends on the pair.
* **Order of the constants.** \(\kappa,\varsigma\) depend on \(d,r,M\) only and are fixed before \(\varepsilon_0,A_0,c\). \(c=\min(\frac12,\gamma\kappa/400)\) is consistent with \(\varepsilon^{\kappa/5}=A^{\gamma\kappa/10}\) and \(\varepsilon^{\kappa/200}=A^{\gamma\kappa/400}\).

### (b) Section 3.1

Every inequality of (3.1), (3.2), (3.3) is right. \(\overline\xi_j\le1\) follows from \(r+1>2+\varsigma\), as is said. In (3.2) \(G=2^{r+3}\) is enough.

### (c) Section 4

* **What is used from Section 3.** (3.20) to (3.23) are used in the form in which they are stated. Two more facts are used, and both are stated: \(K^{(N)}(\theta+t\omega^{(N)})\) solves the equations of \(H^{(N)}\) for every \(\theta\) (Section 3.10), and \(|l\cdot\omega^{(N)}|>t_l\) for \(\operatorname{supp}l\subset\Lambda_N\) (definition of \(\mathcal G_N\)).
* **Section 4.1.** \(\mathcal G\) is a limes superior of Borel sets, and \(\mathbb P(\limsup)\ge\limsup\mathbb P\). The three families of the diagonal argument are countable and bounded for fixed \(j\). \(\mathcal L_X\) is finite because \(I_i\to0\). The tail estimate is uniform in \(N\), so the convergence on \(\mathbb T^J\) is uniform.
* **(i).** The \(j\)-th equation of \(H^{(N)}\) is the one of (1.1) if \(B(j,2R)\subset\Lambda_N\). The change of \(\omega^{(N)}\) with \(N\) is controlled by the absolute convergence of \(g_j\), locally uniformly in \(t\).
* **Uniqueness.** With \(p_j=e^{\mathrm iV_jt}q_j\) the numbers \(V_j\) disappear from the estimate. So unbounded \(V\) is no problem.
* **(ii).** \(\dot\phi_j=\mathrm{Re}(\bar q_j\mathrm i\dot q_j)/|q_j|^2\) is right for \(q_j=\rho e^{-\mathrm i\phi_j}\). The choice of the argument is continuous because \(|g_j|<1\). The bound holds with one constant for all sites: \(|q_i|^2\le2^{2R+1}\overline\xi_j\) for \(|i-j|\le2R\), \(\mathcal J_j\ge\frac12\underline\xi_j\), \(e_j\le\mu_j\). There is no circle, since the second estimate of (1.6) comes from (3.23).
* **(iv).** The constants \(\frac{10}9\cdot\frac1{10}=\frac19\) and \(\frac\pi{18}<1\) are right. Density of the orbits needs Kronecker's theorem for finitely many coordinates only.
* **(v).** Right, with \(a=1/(2(\sup_j|V_j|+b_*+1))\).
* The remark at the end of Section 4.2 is right: for \(x\in\mathcal A\) all properties which are used are given.
* **Quotations from the companions.** Theorem D is Theorem 3 of [D] with \(p_j=1\) (hypotheses (H1) to (H4), conclusions (a) to (d), with the weaker form of (c) which is announced). (3.12) and (3.13) are (2.7), (2.9) and (2.10) of [A]. All of them are quoted correctly, and \(I_j\le1\), which [A] assumes, follows from (3.1).

### (d) Section 5

* **Conserved quantity.** \(4\mathsf H/\mathcal N^2=1+S^2+4\delta X\), checked by hand and symbolically for \(r=1,2,3,4\). \(\mathcal N\) and \(S^2+4\delta X\) commute with \(\mathsf H\). The coefficients of \(P_x\) are at most 1 and all terms have the degree \(2r+2\).
* **The event.** All constants are right: \(0.54\cdot40\ge20\), \(\frac1{40}\delta_i^{1/2}\le0.0177\), \(X\le-0.45\), \(\frac1{400}\delta_i-1.8\delta<0\). The bound of \(\mathbb P(E_i)\) holds in both cases (G) and (U).
* **Divergence.** The pairs are disjoint, so the events are independent. The sum diverges if and only if \(M(r-1)/2\le d\).
* **Part (b).** Right. The \(g_j\) need not be continuous, because continuity of \(\psi_j\) follows from that of \(q_j\).
* **"lies on no torus of the kind described in Theorem 1".** This is proved. In Theorem 1 the condition \(\omega_i\ne\omega_{i'}\) follows from (ii) with \(l=e_i-e_{i'}\), and \(\sup|g_j|<1\) from (iii).

### (e) Section 6

* **Bourgain 2004.** I read the Russian edition (Uspekhi Mat. Nauk 59:2 (2004), Section 3). It says, in translation, "apparently, the problem remains unsolved under the assumption of polynomial decay", in a paragraph on short range models in which \((V_i)\) are independent identically distributed random variables. So the relation is described correctly. I did not see the English edition; the wording and p. 243 are not checked there.
* **Comparison with [D] and [A] in item 2.** Correct. The on-site terms have degree 4, so \(r=1\) in [D], Corollary 1, and the condition is \(M>d\). If \(b_*>2\), the scaling of the amplitude is needed, as is said. \(d<2d/(r-1)\) holds exactly for \(r<3\).
* **Item 4.** Correct: for \(V=b=P=0\) all solutions are constant, which contradicts the injectivity of \(K\) and \(l\cdot\omega\ne0\).
* **Item 8.** \(m_*\ge33497\) agrees with [D].
* The other items are correct; see F5 and F6 for the wording.

### (f) Section 7 and novelty

I opened these papers and checked the places which are named:

| Paper | Result |
|---|---|
| arXiv:2404.09025v1, Theorem 2.6, (2.9) | described correctly |
| arXiv:2612.20670v1, Theorem 2.21, (2.31) | described correctly |
| arXiv:2412.11845v2 | described correctly |
| arXiv:2610.26044v1 | correct up to F3 |
| arXiv:2611.24652v1 | described correctly (sparse modes) |
| arXiv:2612.03140v2 | described correctly (sparse modes, positive product measure) |
| arXiv:2412.02648v2 | described correctly |
| J. Stat. Phys. 193 (2026), 132 | abstract, references and appendix only (F2) |

**Is Theorem 1, or the sharp power, known?** I found no paper which contains Theorem 1, Theorem 2 or the critical power \(2d/(r-1)\). I searched the arXiv interface (about 30 queries), OpenAlex (2 queries; others were refused because of a rate limit) and the web, up to 30 December 2026. The nearest results are those of F1, F2 and the two papers with rapidly decreasing coupling which the text quotes. An unsuccessful search does not prove novelty.

## 4. Second derivations

### 4.1 The passage to the infinite volume (the step which I find most critical)

This derivation replaces the limes superior and the subsequences by compactness.

Fix the data of Theorem 2. Let \(Z\) be the set of all \((\xi,\omega,\mathsf x,g)\) with \(\xi_j\in[\xi_j^-,\xi_j^+]\), \(|\omega_j-V_j-b_j\xi_j|\le1\), \(\mathsf x\in\mathbb T^J\) and

\[ \sum_l|g_{j,l}|^sW_j^\flat(l)e^{s|l|/2}\le C\varepsilon^{\kappa/50}\qquad(j\in J). \]

For fixed \(j\) the sequences \((g_{j,l})_l\) with this bound form a compact subset of the space with the norm \(\sum_l|g_l|e^{|l|/4}\): the set is closed by Fatou's lemma and totally bounded by the tail estimate of Section 4.1. So \(Z\) is compact and metrisable in the product topology.

Let \(Z_N\subset Z\) be the set of the points for which

1. \(t\mapsto K(\theta+t\omega)\) satisfies the integrated \(j\)-th equation of (1.1) for all \(\theta\), \(t\) and all \(j\) with \(B(j,2R)\subset\Lambda_N\);
2. \(K_j(\mathsf x)=\xi_j^{1/2}e^{-\mathrm i\theta_j^0}\) and \(\sup_\theta||K_j(\theta)|^2-\xi_j|\le\mu_j\underline\xi_j\) for \(j\in\Lambda_N\);
3. \(|l\cdot\omega|\ge t_l\) for all \(l\ne0\) with \(\operatorname{supp}l\subset\Lambda_N\).

For fixed \(\theta,t,j\) the number \(K_j(\theta+t\omega)\) is a continuous function on \(Z\). So \(Z_N\) is closed, and \(Z_{N+1}\subset Z_N\). If \(v|_N\in\mathcal G_N\), the torus of Section 3.10, completed by \(\omega_j=V_j+b_j\xi_j\), \(\mathsf x_j=0\), \(g_j=0\) outside of \(\Lambda_N\), is a point of \(Z_N\) over \(\xi\). Hence the projections \(\pi(Z_N)\) are compact and decreasing, and by (3.20) \(\mathbb P(\pi(Z_N))\ge1-C\varepsilon^{\kappa/200}\). Therefore \(\mathbb P(\bigcap_N\pi(Z_N))\ge1-C\varepsilon^{\kappa/200}\).

If \(\xi\) lies in this intersection, the fibres of the \(Z_N\) over \(\xi\) are non-empty, compact and decreasing. By Cantor's theorem they have a common point, and this point is the torus of Theorem 2. This confirms Section 4.1 and the existence part of (i). It also shows that the good set can be chosen compact.

### 4.2 Proposition 1(a)

Let \(c=a\bar b\). The equations give \(\mathrm i\dot c=\mathcal NS\,(c-\delta\mathcal N)\) with real \(\mathcal NS\). So \(c\) moves on a circle with the centre \(\delta\mathcal N>0\). Its radius \(\rho\) satisfies \(\rho^2=\frac14\mathcal N^2(1-Q+4\delta^2)\), where \(Q=S^2+4\delta X\). As \(|c|\le\frac12\mathcal N\) always,

\[ 2\delta\mathcal N\,\mathrm{Re}\,c=|c|^2+\delta^2\mathcal N^2-\rho^2\le\tfrac14\mathcal N^2Q,\qquad\text{i.e. }\ \mathrm{Re}\,c\le\frac{\mathcal NQ}{8\delta}. \]

So \(Q<0\) implies \(\mathrm{Re}\,c<0\) for all times. This is the assertion, without the use of \(X\) alone.

### 4.3 The estimate of \(\omega_j\) in (ii)

Along the orbit \(\mathrm i\dot q_j/q_j=\omega_j+\mathrm i\frac{d}{dt}\log(1+g_j(\mathsf x+t\omega))\) with the principal branch, which is bounded because \(|g_j|<1\). Taking the mean over \([0,t]\), \(t\to\infty\), and the real part gives

\[ \omega_j=V_j+\lim_{t\to\infty}\frac1t\int_0^t\Bigl(b_j|q_j|^2+|q_j|^{-2}\,\mathrm{Re}\bigl(\bar q_j\,\partial P/\partial\bar q_j\bigr)\Bigr)dt', \]

and the bounds of the text give the first estimate of (1.6). No continuous choice of an argument is needed.

### 4.4 The power \(2d/(r-1)\)

\(\overline\xi_j\) and \(\underline\xi_j\) are homogeneous in \(A\), so \(S=A^\gamma S_1\) exactly, where \(S_1\) is the sum for \(A=1\). Then (2.2) is Markov's inequality for \(S_1\), and \(\mathbb E\,S_1<\infty\) needs only \(M\gamma>d\). In the limit \(\kappa\to0\) this is \(\sum_jw_j^{-M(r-1)/2}<\infty\). The same sum decides in Proposition 1, where \(\mathbb P(E_i)\ge c'w_i^{-M(r-1)/2}\). So the upper and the lower bound fit together.

## 5. Numerical checks (no proofs)

* **One pair (Section 5).** Integration with relative tolerance \(10^{-12}\), \(r=1,2,3\), \(|i|=10\), \(A=\frac12\), \(M=1\). At the corners of \(E_i\): \(X(t)<-0.499\) for all times, no winding, \(S^2+4\delta X\) constant up to a relative error of \(2\cdot10^{-9}\). Far outside of the event (\(r=3\), \(|u-u'|=0.3\)) the relative phase makes 196 and 324 turns. For \(r=1,2\) some points outside of \(E_i\) still librate; this is no contradiction, since \(E_i\) is only sufficient.
* **Section 2.2.** Monte Carlo with \(4\cdot10^4\) samples for \(d=1\) and \((M,r)=(3,2),(2.6,2),(1.5,3)\). The inequalities for the cells hold on all samples, and \(\mathbb P(S>A^{\gamma/2})/A^{\gamma/2}\) stays below the empirical mean of \(S_1\) for \(A\) down to \(10^{-18}\).
* **Short chain.** \(d=1\), \(r=2\), \(V=0\), \(b=1\), \(P=\frac19\sum|q_{j+1}-q_j|^6\), \(M=3>2\), 13 sites, Gaussian data, symplectic splitting of order 6, times up to \(2\cdot10^5/A\), 64 samples for each \(A\). Let \(\delta_j=\sup_t||q_j(t)|^2/|q_j^0|^2-1|\). The drift is the largest relative difference of the frequencies measured on the two halves of the time interval; \(4\cdot10^{-9}\) is the level of the numerical errors.

| \(A\) | median of \(\sum_j\delta_j\) | fraction with \(\sum_j\delta_j\le A^{1/4}\) | median drift | fraction with drift \(<10^{-6}\) |
|---|---|---|---|---|
| \(10^{-1}\) | \(5.0\cdot10^3\) | 0.00 | \(6\cdot10^1\) | 0.00 |
| \(10^{-2}\) | 0.75 | 0.17 | \(3\cdot10^{-5}\) | 0.28 |
| \(10^{-3}\) | 0.068 | 0.83 | \(4\cdot10^{-9}\) | 0.89 |
| \(10^{-4}\) | 0.0072 | 0.98 | \(4\cdot10^{-9}\) | 0.95 |

  This agrees with Theorem 1: for \(A\to0\) the sum tends to 0, the frequencies do not drift, and the exceptional data become rare. For \(A=0.1\) the motion is chaotic, so "small \(A\)" is needed.
* **The same chain with \(M=1<2\).** \(A=10^{-3}\), 100 sites on each side, 24 samples, times up to \(10^6/A\). A pair of neighbours counts as locked if its relative phase varies by less than \(2\pi\) during the whole time. In the ranges \(|j|\le3\), \(3<|j|\le10\), \(10<|j|\le30\), \(30<|j|\le100\) there are 6, 5, 16 and 32 locked pairs in all samples together, i.e. 0.25, 0.21, 0.67 and 1.33 per sample. (At the time \(10^5/A\) the numbers were 6, 5, 16 and 35.) The sums of \((A/|j|)^{1/2}\) over the same ranges are 0.14, 0.17, 0.29 and 0.57, so the quotient is constant within the statistical error. This suggests that the number of the locked pairs grows like \(\sum_j(Aw_j^{-M})^{(r-1)/2}\) also for this translation invariant coupling, to which Proposition 1 does not apply.

## 6. What was not checked

* Sections 3.2 to 3.10, Theorem D and its proof, and Lemmas 1 and 2 of [A]. I read Sections 3.2 to 3.10 twice and saw no error, but this is not an audit.
* The full text of the article of Cong, Liu, Zhang and Zhao (F2).
* The English edition of Bourgain's article.
* Three older papers which I could not open: M. Vittot and J. Bellissard (preprint, 1985, on coupled rotators), J. Fröhlich, T. Spencer and C. E. Wayne (1986), J. Pöschel (Commun. Math. Phys. 127 (1990)). The author has read the last one (see [A], Section 9). He could add to Section 7 whether systems without random frequencies are treated there.
