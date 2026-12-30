*Written by an independent AI agent (Grok Bot using Grok Build) about the paper `papers/p189-random-discrete-nls-dimension-one.tex` in the version before the corrections. The corrections F1 to F6 are made in the published version. The programs are in `checks/paper-audit`. No human has checked the paper or this report. sha256 of the original report: d04ff924a864775c705d3b36f9a705fa8de856219cd670568dfb23e661c39e64.*

# Referee report on the paper p189, "The random discrete nonlinear Schrödinger equation in dimension one"

- **Object.** `p189-random-discrete-nls-dimension-one.tex`, sha256 `ed815fabe78213f8ac20a8ee5d004045e3ac93b36dba2103f456d9e7de200113` (as expected), and the .pdf with 24 pages, sha256 `ad4cb14552b0…`. The words of the two files agree.
- **Referee.** An AI agent that took no part in the work. No human has checked this report.
- **Date.** 30 December 2026.
- **Order of reading.** I first read the paper, derived everything myself and fixed all verdicts. Only then I read the note `RESULT.md`, the published report `AUDIT.md` and `CHECK.md`. Every proof was recomputed at least three times.

"l. 176" is a line of the .tex. Equation numbers are those of the .pdf. Labels such as [FKS09] are those of the paper.

## 1. Verdicts

| Statement | Lines of the .tex | Verdict |
|---|---|---|
| Theorem 1 | 98–104; proof 209–214, 697–761 | **VALID** |
| Corollary 1 | 106–110; proof 763–765 | **VALID** |
| Theorem 2 | 112–118; proof 772–807 | **VALID** |
| Corollary 2 | 120–123; proof 809–816 | **VALID** |
| Proposition 3 | 127–132; proof 392–556 | **VALID** |
| Lemma 1 (almost no mass crosses a good cut) | 253–265; proof 267–383 | **VALID** |
| Lemma 2 (Kunz and Souillard) | 582–586; proof 588–624 | **VALID** |
| Lemma 3 (good cuts are frequent) | 657–676 | **VALID** |
| Lemma 4 (change of the mass over the time T) | 678–695 | **VALID** |
| Lemma 5 (main step) | 715–748 | **VALID** |
| Not numbered: reduction 2.1; large data 1.3(3); Section 3.2; claim in 4.4; remarks 4.6(1)–(5); moments of the time in 6.4; Section 8 | 209–214; 139–141; 385–390; 478–508; 558–573; 767–770; 818–833 | **VALID** |
| **The paper as a whole** | | **VALID WITH MINOR FIXES** |

I found no mathematical error, no gap and no hidden hypothesis. No statement, proof, constant or exponent has to be changed. The fixes are F1 to F5 below. They concern single sentences about earlier work, the sign in one quotation, and the provenance.

## 2. Findings

### F1. Long times at fixed hopping: an earlier conditional result is not mentioned (l. 176, Section 1.4)

*What is wrong.* The text says: "For fixed hopping the refereed result that we know for (1.1) is that of Fishman, Krivolapov and Soffer [FKS08], for times of the order \(\lambda^{-2}\)." The later paper [FKS09] of the same authors is also in a refereed journal, and it treats all orders in \(\lambda\) at fixed hopping. [CSZ21, p. 3], cited in the next sentence, reports that it reaches times of order \(|\lambda|^{-A}\) for any \(A\ge2\), "but the proof is partly rigorous". [FKS09, p. 4] itself says: "The work is only partly rigorous. In some parts it relies on Conjectures that we test numerically." The paper uses [FKS09] here only as a source for [FKS08], and in the paragraph on integer combinations only for the conjecture. The note had the word "rigorous" at this place. The paper changed it to "refereed", and with this word the sentence is no longer exact.

*How serious.* Minor (credit). Theorem 2 is unconditional and reaches longer times. The omission even hides a point in favour of the paper: the conjectures in [FKS09] are bounds for small denominators, the kind of bound that Proposition 3 proves.

*Corrected text.*

> For fixed hopping the only unconditional result in a refereed paper that we know for (1.1) is that of Fishman, Krivolapov and Soffer [FKS08], for times of the order \(\lambda^{-2}\). The same authors study all orders in \(\lambda\) in [FKS09]. According to [CSZ21, p. 3] this gives times of the order \(|\lambda|^{-A}\) for every \(A\), but the work is "only partly rigorous" [FKS09, p. 4], because the bounds for the small denominators are conjectures there.

The words "according to" are needed: Theorem 14 of [FKS09] itself is stated for times of order \(|\lambda|^{-1}\) and assumes Conjecture 3.

### F2. Second moment: the withdrawn preprint should be named (l. 156, Section 1.4)

*Point.* The sentence that a bound for the constant coefficient is an open problem [MSWZ26, p. 2] is right. But the abstract of arXiv:2008.10171v1 (Cong and Shi, 24 August 2020) claims such a bound. The preprint was withdrawn on 6 March 2023; the authors write that the derivative estimates on page 19 cannot be obtained without a prior estimate. A reader who finds v1 will think that l. 156 is wrong. `CHECK.md` shows that the author knows the withdrawal and left it out on purpose.

*How serious.* Very minor, but I recommend it.

*Corrected text*, at the end of l. 156:

> A preprint of 2020 that announced such a bound (Cong and Shi, arXiv:2008.10171) was withdrawn by its authors on 6 March 2023.

### F3. Quotation about the numerical works (l. 154, Section 1.4)

*Point.* The quotation from [DGHH26, p. 2], "numerical works consistently report that the wave packet spreads as a power law over time", is exact. But the next sentence of the source begins "A notable exception is [20]" (Mulansky, Ahnert and Pikovsky 2011), a work that sees deviations from the power law.

*How serious.* Very minor.

*Corrected text*, after the quotation: "(one exception is named there)".

### F4. The sign in the quotation of Bourgain (l. 84, Section 1.1)

*Point.* The paper prints "If \(\delta\ne0\) in (3.15)" inside a verbatim quotation. According to `problem.tex` of the repository the text that was read has "=" at this place, and "\(\ne\)" is an (obviously right) correction. The journal page was not open to me.

*How serious.* Trivial.

*Corrected text:* compare with the printed page, or write "If \(\delta\) [\(\ne\)] 0 in (3.15)" as `problem.tex` does.

### F5. Provenance (l. 836)

The sentence "The present text itself has not been audited" is out of date after this report. Proposal, if the additions are made:

> A further AI agent audited the present text line by line on 30 December 2026. It found all statements valid and asked for small additions in Section 1.4, which have been made.

The sentences that no human has checked the proofs, and that such agents may share systematic errors, should stay.

### F6. Optional references

- Pikovsky and Shepelyansky, arXiv:0708.3315v1 (24 August 2007), Phys. Rev. Lett. 100 (2008) 094101: numerical work on spreading for (1.1), cited in [CSZ21, p. 2] (abstract read).
- Rivkind, Krivolapov, Fishman and Soffer, arXiv:1102.2109v1 (10 February 2011): for every bounded potential in dimension one the gaps are at least \(Ce^{-bN}\) (abstract read).
- Dong, Jian and Yuan, arXiv:2609.22808v1 (19 September 2026): for white noise on an interval almost surely no integer combination of eigenvalues vanishes; a qualitative statement (abstract and introduction read). The published note names it, the paper dropped it.

### F7. Completeness of `CHECK.md`

`CHECK.md` is complete in all mathematical points. Its statement "No statement, hypothesis, constant or exponent of the source was changed" is correct. Only these trivial changes are not listed:

- Theorem 1 has \(t^{\ast}\in[1,\infty)\); the note has \(t^{\ast}<\infty\).
- l. 104 has the new and correct sentence that \(\Omega_0\) depends only on \(\varepsilon\) and \(\rho\).
- (4.3) has \(\log\frac1\kappa\ge32\,m\log n\); item 10 of the list in the note has \(24\,m\log n\) up to a constant. The paper needs and uses 32.
- "Rigorous" became "refereed" in l. 176 (see F1).
- The reference to Dong, Jian and Yuan was dropped.

*Outside the paper.* In my clone of the repository `source/CATALOG.md` (l. 245 and l. 4892 ff.) and `source/OPEN_STATUS.md` (l. 291 and l. 3253) still give P199 the status SOLVED because of the withdrawn preprint of F2. `README.md` is already corrected.

## 3. Answers to the special questions that I was asked

| Question | Answer |
|---|---|
| Reduction to hopping one (2.1) | Right; the constant doubles. |
| Truncated expansion in Lemma 1 | Right. (3.6) bounds the sum of the absolute values over all terms before they are collected. In fact \(J_1\) and \(G_i^{(j)}\) are \(J\) and \(G_i\) with \(a_i:=0\) for the far modes, so they inherit the bounds. |
| Net and Lipschitz constant in Proposition 3 | Right. My own computation gives \(7m^2w(2D)^{2w+m+4}\), which is of the stated form. |
| Conditions (4.3), (4.4) | Both follow from the hypotheses if \(C_W\) is large. \(C_3\) depends only on \(B,\rho_0\) and is fixed before \(C_W\), so there is no circle. |
| Lemma 2 | All details are right; see 4.7, where I also give my own proof of the contraction. |
| Table in 5.2 | All seven sizes are right. |
| Lemma 5: does \(j_1\) depend on \(V\)? | No. The complete list of the conditions "for large \(j\)" is in 4.9. |
| Moments of the time in Theorem 1 (6.4) | Right, for \(p,\lambda,u(0)\) that are not random. |
| Theorem 2: the event depends only on \(X\) and \(s\) | Right. It is the event that \(\lfloor X\rfloor+R+1\) is a good cut for \(V/\varepsilon\) and for its reflection, with \(\mu=s\). |
| Corollary 2: comparison of the logarithms | Right. The error contains the power \(1-\frac1{2p}>0\) of the modulus of \(\lambda\). |
| Large data 1.3(3) | Right for every hopping and all \(t\). |
| May \(u(0)\in\ell^2\) be arbitrary? | Yes, every non-zero datum. The quiet shell in step (a) of Lemma 5 replaces finite support. |
| Is \(\Omega_0\) independent of the datum? | Yes. It depends only on \(\varepsilon\) and \(\rho\), not on \(p,\lambda,u(0)\). This is stated correctly in l. 98–104 and l. 710. Only the time \(t^{\ast}\) depends on the datum. |
| Is it clear what is not proved? | Yes: abstract, end of 1.1, 1.3, 1.6. |

## 4. What I verified, step by step

**4.1 Reduction (l. 209–214).** \((-1)^xu\) changes only the sign of \(\varepsilon\). \(\tilde u(x,t)=u(x,t/\varepsilon)\) has the coefficients \(1,V/\varepsilon,\lambda/\varepsilon\). For \(t\ge\max\{1,\varepsilon,\tilde t^{\ast}/\varepsilon\}\) we have \(1\le\varepsilon t\le t^2\), so \(0\le\log(\varepsilon t)\le2\log t\).

**4.2 Large data (l. 139–141).** The difference of \(h_0\) and \(\langle u,(\varepsilon\Delta+V)u\rangle/\nu\) is \(\frac\lambda{p+1}\sum|u|^{2p+2}/\nu\), of modulus at most \(\frac{|\lambda|}{p+1}M(t)^p\), and the quotient lies in the convex hull of the spectrum. For one site \(h_0=V_{x_0}+\frac\lambda{p+1}|u(x_0)|^{2p}\) leaves the hull if the amplitude is large.

**4.3 Lemma 1 (l. 253–383).**

- *Step 1.* At \(b+R\) the end terms combine to a term with \(u_\le(b+R)\); at \(b-R\) only \(u_>(b-R)\) is left. The centres that occur are at distance at least \(R\ge r\) from these points, so \(|\mathcal E_0|\le4n^{1/2}\nu\theta\).
- *Step 3.* In each term of \(J\) one centre is \(>b\) and one is \(\le b\). If all factors were \(>\theta\) at \(x\), then \(|x-b|<r\), and every centre would be within \(2r\) of \(b\). So a far index forces a factor \(\le\theta\). The true powers in (3.9) are \(n^{p+5/2}\) and \(n^{p+3/2}\). For \(i\in I_K\) the ends of the box are farther than \(2r\) from \(x_i\); this is (3.10).
- *Step 4.* \(0<|\alpha-\beta|_1\le2q_j\le2pK+2=m\) for \(j\le K\), so (NR) is used only up to its order. \(J_j\) odd implies \((J_j)_{\alpha\alpha}=0\); then \(U_j\) is even and \(J_{j+1}\) is odd. \((-i)(-i)=-1\), and the sum telescopes to the exact identity (3.15).
- *Step 5.* \(\Gamma A^{2p}=\varpi\), \(|U_j|\le n^2\mu\varpi^j\), \(|J_{K+1}|\le2|\lambda|n^{p+3}\mu\varpi^K\). The four error terms are at most \(Kn^{p+3}\theta\) times \(4(p+1)|\lambda|\), \(4(p+1)^2|\lambda|\), \(4(p+1)(1+\nu)\) and \(4\nu\). Each of these is at most \(4(p+1)^2(1+|\lambda|)(1+\nu)\). The time enters only linearly.
- \(|u|^2\le\mu\) is used only in the box; outside only \(|u|\le\nu^{1/2}\) is used. This is what Lemma 5 needs.

**4.4 Section 3.2.** \(\{F,G\}^{\ast}=-\{F^{\ast},G^{\ast}\}\), \(\partial_{\bar a_i}P_0=\lambda G_i\) and the parities are right. It is also right that (NR) is needed only for vectors with sum zero.

**4.5 Proposition 3 (l. 392–556).**

- *Exhaustion.* The event is contained in \(\mathrm{Gap}^c\cup\mathrm{Steep}\cup\mathrm{Flat}\).
- *Step 0.* At most \(2D/\kappa_2+3\) intervals of length \(2\kappa_2\), each with probability at most \(2\rho_0^2\kappa_2^2n^2\). Of the density only the bound \(\rho_0\) is used, and the laws may differ.
- *Step 1.* For \(|v-v_0|\le\zeta\) the gaps stay \(\ge\kappa_2/2\), \(|\partial_v^2f_k|\le4m/\kappa_2\) and \(|\partial_vf_k|\ge\kappa_1/2\). So \(|Z|\le96Bm\,\kappa^{1/2-1/(16m)}\). The union over \(k\) and \(x\) costs at most \(n^{4m}\le\kappa^{-1/8}\).
- *Step 2.* (4.10) and (4.11) are identities. \(d=1\) is impossible. The induction (4.14) loses one site at each end per stage and leaves exactly two sites for \(j=d-1\). The Lagrange coefficients have sum at most \((D/\kappa_2)^{d-1}\), so \(\varphi_{i_\ast}^2\le D^{2m}\kappa_1^{1/2}\) at two neighbours. The inverse transfer matrices have norm at most \(D\), so the sum of the two squares is at least \(1/(nD^{2w})\). This contradicts (4.4). \(y_0+w\le n\) follows from \(n\ge2w+1\), after a reflection if necessary. The \(h\) blocks fit, also for \(d=m\).
- *Step 3, conditioning.* For fixed \(\vartheta'\) the numbers \(\mathcal B_j^{\vartheta'}(z),\mathcal C_j^{\vartheta'}(z)\) depend only on \(V_x\), \(y_0\le x<z\). The true data depend on the whole potential, but they serve only to choose a point of a deterministic net, and the union over all choices is taken. So nothing is conditioned on later values. \(\mathsf F_1,\dots,\mathsf F_{\sigma-1}\) are functions of \(V_x\), \(x<z_\sigma\), and given these values \(\mathsf F_\sigma\) has probability at most \(8B^2\rho_0\kappa_2\). The constant \(4B^2\) in (4.17) is right also for \(B=1\).
- *Step 3, counting.* The net gives \(\kappa_1^{-3m}\), the determined sites give \(\kappa_2^h=\kappa_1^{4m}\), the product is \(\kappa_1^m\), and \(e^{C_3m^4}\kappa_1^{m/2}\le1\) by (4.4). The set \(S\) need not be counted.

**4.6 Remarks 4.6.** (1), (3) and (4) are right. (2): the six indices are different, \(f=4(\cos\frac\pi5-\cos\frac{2\pi}5-\frac12)=0\), the gradient is 0, the gaps are at least \(12/(n+1)^2\ge n^{-2}\), and \(\kappa_2\le n^{-2}\) by (4.3). (5): with \(\nu=\frac12\), \(u=\kappa^{2/17}\) Proposition 20 of [EV26] gives the stated bound, and \(\frac2{17}>\frac1{32}\ge\frac1{16m}\).

**4.7 Lemma 2 (l. 582–624).** I checked the null set, (5.1), the disjoint images and that they fill the space, \(|\det\mathcal J|=\varphi(x)^{-2}\), (5.2), the order of the integrations (also for \(x=1\), \(y=n\), \(y=x+1\)), (5.3), \(\mathcal T_1=\mathcal S_E\mathcal P\mathcal K\mathcal U\), \(\mathcal T_1^2=\mathcal S_E\mathcal P(\mathcal K\,\mathcal U\tilde{\mathcal K})\mathcal S_E\mathcal P\,\mathcal U\), and \(C_1=\max\{1,2(B+2)\rho_0e^{2g}\}\).

*My own proof of \(\|\mathcal K\,\mathcal U\tilde{\mathcal K}\|<1\).* Since \(\rho\) is a density, \(|\hat\rho(k)|<1\) for \(k\ne0\), and \(\hat\rho(k)\to0\) at infinity. Let \(\Pi_\delta\) be the projection onto the frequencies \(|k|\le\delta\). Suppose that \(\|f_l\|=1\) and \(\|\mathcal K\,\mathcal U\tilde{\mathcal K}f_l\|\to1\). Then \(g_l=\tilde{\mathcal K}f_l\) and \(\mathcal Ug_l\) have norms tending to 1, and their parts with \(|k|>\delta\) tend to 0, for every \(\delta>0\). So \(\|\Pi_\delta\,\mathcal U\,\Pi_\delta\|=1\) for every \(\delta>0\). But a function \(f\) in the range of \(\Pi_\delta\) satisfies \(\|f\|_\infty\le(\delta/\pi)^{1/2}\|f\|_2\). Since \(\mathcal Uf(\xi)=|\xi|^{-1}f(\xi^{-1})\), we can split \(\langle h,\mathcal Uf\rangle\) at \(|\xi|=1\), estimate \(f\) by its maximum for \(|\xi|>1\) and \(h\) by its maximum for \(|\xi|<1\) (there we substitute \(\xi\mapsto1/\xi\)), and get \(\|\Pi_\delta\,\mathcal U\,\Pi_\delta\|\le2(2\delta/\pi)^{1/2}\). This is a contradiction for small \(\delta\).

**4.8 Section 5.2, Lemmas 3 and 4 (l. 626–695).** The constants are chosen in the order \(g,C_1,C_W\), then \(c_0\), then \(\bar\mu\). *Lemma 3:* \(e^{-gr}\le\theta^2\); \(n\ge\frac8gK^5\), so \(n\ge C_Wm^3\) for small \(\mu\); \(C_Wm^3\le\frac18\log\frac1\mu\) by (5.6); \(\kappa^{1/(16m)}\le\exp(-(\log\frac1\mu)^{2/3}/(256pc_0))\). *Lemma 4:* \(\varpi\le\mu^{p-3/8}\le\mu^{5/8}\); after multiplication by \(T=\frac18\mu^{-K/4}\) the second term still contains \(\mu^{3K/8}\) and the third one \(\mu^{3K/4}\); each of the three terms is at most \(\frac16\mu^{p+1/2}\).

**4.9 Section 6 (l. 697–770).**

- *6.1.* The boxes of points at mutual distance \(\ge n_j\) are disjoint, so the events are independent. (6.1) is summable, since \(\log T_j=O(j^{4/3})\) and \(2^j/n_j\ge c\,2^jj^{-5/3}\). \(\Omega_0\) is a countable intersection over \(p\).
- *Lemma 5.* The conditions on \(j\) are: \(j\ge j_0(p,\rho)\); \(M(0)>\mu\); \(|x_0|\le3T^2\), so that \(|x_0|\le X\); \((2\lceil T\rceil+1)\lceil T^2\rceil\le T^4\); \(5\nu/T<\mu^2\); \(Y+R\le L/2\); \(\mu\le\mu_\ast(p,\rho,|\lambda|,\nu)\) from Lemma 4; \(\frac1{20\mu}+n\le\frac1{8\mu}\). None of them contains \(V\). After "\(\mathrm{Bad}_j\) does not occur" the argument is deterministic, so \(y\) and the cuts may depend on the solution. \(Q\ge\mu\) at \(t_1\) and \(Q\le\mu/8\) at \(t_2\), but the change is at most \(\mu/2\).
- *6.3, 6.4.* \(\mathrm{Bad}_j\) does not occur for \(j\ge j^{\ast}\). \(C=2(\log2)c_2^{-3/4}\). \(\{j^{\ast}>j\}\subset\bigcup_{i\ge j}\mathrm{Bad}_i\) for \(j\ge j_1\). All moments of \(T_{j^{\ast}}\) are finite.

**4.10 Section 7 (l. 772–816).** After (7.1) the coefficient is \(\mathrm{sgn}(\lambda)/\varepsilon\) and the mass is at most \(s<1\), so the threshold in Lemma 4 depends only on \(p,\varepsilon,\rho\). \(b_+-R=\lfloor X\rfloor+1\) and \(b_++R\le X+n\). \(s^{p+1/2}|\lambda|^{-1/p}=s^{p-1/2}\nu_0\). The factor 2 in the probability is absorbed. Negative times follow by conjugation. In Corollary 2 the sum over \(j\) for fixed \(X\in\mathbb N\) is finite, and \(\mu_j<2s\) gives the error \((2\nu)^{p+1/2}|\lambda|^{1-1/(2p)}\).

**4.11 Section 8.** All five remarks are right. In (4) the expectation of better exponents is marked as not carried out.

**4.12 Attempts to break the statements.** I tried \(\lambda=0\); very small \(M(0)\); slowly decaying tails; mass that comes from outside \([-X,X]\); \(X=0\) and \(X\notin\mathbb Z\); the constant potential of 4.6(2), where Step 1 alone fails; the extreme cases \(d=1\), \(d=m\), \(B=1\), \(x=1\), \(y=n\) in the proofs; \(\varepsilon\to0\) and \(\varepsilon\to\infty\), where the constants degenerate, as 1.3(6) says. The proofs cover all of these.

## 5. Second derivations of the two most critical steps

### A. Lemma 1: repeated integration by parts, and mean value zero

Let \(c_i=e^{iE_it}a_i\). By (3.2) \(c_i'=-ie^{iE_it}(\lambda G_i+e_i)\), so the linear part is gone, and for a polynomial \(F\)
\[F(a(t))=\sum_{\alpha,\beta}F_{\alpha\beta}\,e^{-if_{\alpha-\beta}t}\,c^\alpha\bar c^\beta .\]

*No mean value.* Let \(\langle F\rangle(a)\) be the average of \(F(e^{i\phi_1}a_1,\dots,e^{i\phi_n}a_n)\) over all phases. Then \(\langle F\rangle=\sum_\alpha F_{\alpha\alpha}|a^\alpha|^2\) depends only on the \(|a_i|\). Let \(S\) be the complex conjugation \(a\mapsto\bar a\). It turns the rotation by \(\phi\) into the rotation by \(-\phi\) and keeps the \(|a_i|\). So \(\langle F\circ S\rangle=\langle F\rangle\), and \(F\circ S=-F\) implies \(F_{\alpha\alpha}=0\) for all \(\alpha\). The current \(J=2\lambda\sum_x|u|^{2p}\,\mathrm{Im}(\bar u_>u_\le)\) is odd in this sense, because the \(\varphi_i\) are real. \(J_1\) is the same formula for the field \(\sum_{i\in I_1}a_i\varphi_i\), so \(J_1\) is odd, too.

*One step.* Let \(F\) be odd with \(|f_{\alpha-\beta}|\ge\kappa\) for all its monomials, and let \(U_{\alpha\beta}=-iF_{\alpha\beta}/f_{\alpha-\beta}\). Integration by parts gives
\[\int_{t_1}^{t_2}F\,dt=-\bigl[U\bigr]_{t_1}^{t_2}-i\int_{t_1}^{t_2}\sum_i\bigl[\partial_{a_i}U\,(\lambda G_i+e_i)-\partial_{\bar a_i}U\,(\lambda\bar G_i+\bar e_i)\bigr]dt .\]
\(U\) is even, since \(F_{\alpha\beta}\) and \(f_{\alpha-\beta}\) both change sign if \(\alpha\) and \(\beta\) are exchanged. \(S\) exchanges \(\partial_{a_i}U\,G_i\) and \(\partial_{\bar a_i}U\,\bar G_i\), so the part of the new integrand with \(G_i\) is odd again, also after the truncation to near modes. Hence the step can be repeated, and there is no secular term at any order.

*Sizes.* With \(A^2=n\mu\) one step multiplies the bound by at most \(2q_j|\lambda|n^{p+1}\kappa^{-1}A^{2p}\le\varpi\). After \(K\) steps
\[N_b(u(t_2))-N_b(u(t_1))=-\sum_{j\le K}\bigl[U_j\bigr]_{t_1}^{t_2}+\int_{t_1}^{t_2}\bigl(J_{K+1}+O(\theta)\bigr)dt .\]
The first sum is at most \(4n^2\mu\varpi\), and \(|J_{K+1}|\le2|\lambda|n^{p+3}\mu\varpi^K\). The terms \(O(\theta)\) come from far modes and from the ends of the box, as in Step 3. This is Lemma 1. With the parameters of Section 5, \(T\mu\varpi^K\le\mu\cdot\mu^{3K/8}\) and \(T\theta\le\mu^{3K/4+2}\).

### B. Proposition 3, the event Flat: sublevel sets of a quadratic polynomial

Let \(V\in\mathrm{Flat}\), let \(S,d,i_\ast,y_0,\delta_j\) be as in the paper, \(\mathbf A=\sum_ik_iP_i\) and \(M_j=H^j\mathbf A\). Put \(D_j(x)=M_j(x,x)=\mathcal A_j(x)\) and \(O_j(x)=M_j(x,x+1)=\sum_ik_iE_i^j\varphi_i(x)\varphi_i(x+1)\).

(a) The diagonal of \(M_{j+1}=HM_j\) is
\[D_{j+1}(x)=O_j(x-1)+O_j(x)+V_xD_j(x).\]

(b) Fix the \(E_i\), the values of the \(\varphi_i\) at \(y_0-1\) and \(y_0\), and \(V\) at the sites \(y_0,\dots,x-1\). Then \(\varphi_i(x+1)=(E_i-v)\varphi_i(x)-\varphi_i(x-1)\) is a function of \(v=V_x\). So \(q(v)=\sum_ik_iE_i^j\varphi_i(x+1)^2\) is a polynomial of degree at most 2 with
\[q(V_x)=D_j(x+1),\qquad q'(V_x)=-2\,O_j(x).\]

*Caught sites.* Say that \(x\) is caught at stage \(j\le d-2\) if \(|D_j(x+1)|\le\delta_j\) and \(|O_j(x)|>\delta_j/\kappa_2\). Each block \([y,y+2d-1]\) contains a caught site. Suppose not. \(|D_0|\le\delta_0\) holds everywhere. If \(|D_j|\le\delta_j\) on \([y+j,y+2d-1-j]\), then \(|O_j|\le\delta_j/\kappa_2\) on this interval without its last site, and (a) gives \(|D_{j+1}|\le(2/\kappa_2+B)\delta_j\le\delta_{j+1}\) on \([y+j+1,y+2d-2-j]\). After \(d-1\) stages \(|D_j|\le\delta_{d-1}\) for all \(j\le d-1\) at two neighbouring sites. Since \(\Pi(H)\mathbf A=k_{i_\ast}P_{i_\ast}\), we get \(\varphi_{i_\ast}^2\le D^{2m}\kappa_1^{1/2}\) at both sites. This is too small so close to the maximum of \(\varphi_{i_\ast}\), as in the paper.

*Probability.* Replace the data by a point \(\vartheta'\) of a net for which \(D_j(x+1)\) and \(O_j(x)\) change by at most \(\kappa_1/2\), for all potentials with values in \([-B,B]\). If \(x\) is caught, then the polynomial \(q\) that belongs to \(\vartheta'\) satisfies \(|q(V_x)|\le\frac32\delta_j\) and \(|q'(V_x)|\ge\delta_j/\kappa_2\). The set of all \(v\) with \(|q'(v)|\ge\delta_j/\kappa_2\) is empty, the whole line, or a union of two half-lines, and \(q\) is monotone on each piece. So the set of all \(v\) with both properties has measure at most \(2\cdot3\delta_j\cdot\kappa_2/\delta_j=6\kappa_2\). It depends only on \(\vartheta'\) and on the potential at the sites \(y_0,\dots,x-1\). Given these values, the probability is at most \(6\rho_0\kappa_2\). For \(h=16m^2\) sites in disjoint blocks this gives \((6\rho_0\kappa_2)^h=(6\rho_0)^h\kappa_1^{4m}\). The number of choices is at most \(n\,e^{Cm^4}\kappa_1^{-3m}\). So \(\mathbb P(\mathrm{Flat})\le n\,e^{Cm^4}\kappa_1^m\).

This version does not use the quotient \(\mathcal C_j/(2\mathcal B_j)\), so (4.13), (4.17) and the bound \(|\mathcal C/(2\mathcal B)|\le2B^2\) are not needed.

## 6. The quoted theorems

- **Minami's estimate**, [CGK09, Corollary 2.4], arXiv:0804.3202v3 (19 March 2009). The source has \(\mathbb P(\mathrm{tr}\,P(I)\ge n)\le\frac1{n!}(Q(|I|)|\Lambda|)^n\) for independent variables whose laws may differ, with \(Q(s)=\|\rho\|_\infty s\) for bounded densities. The paper uses \(n=2\) in a finite box. Quoted correctly, used within the hypotheses.
- **Norms of the integral operators**, [Dam11, Lemma 4.7(a), (b), (c), (e)], arXiv:1107.1094v1 (6 July 2011). The hypothesis there is a bounded density with compact support, which is (1.2). Quoted correctly, used within the hypotheses. The computation for general points \(x,y\) is in the paper itself; for the middle point of a symmetric interval (5.3) agrees with Lemma 4.6 there. For the contraction there is a second proof in 4.7 above.
- Nothing else is quoted for a proof. [EV26] is not used.

I have read these statements and their hypotheses. I have not derived Minami's estimate again.

## 7. Literature and credit

I compared all quotations in quotation marks with those sources that are open. They are exact.

| Source and version | Read at | Used in l. | Result |
|---|---|---|---|
| [DGHH26] arXiv:2502.02344v1, 4 February 2025 | whole paper | 152, 154, 186 | correct; F3 |
| [Gia25] HAL tel-05546338v1, 10 March 2026 | Section 2.2.5 | 152 | correct, also that the work is in progress |
| [WZ09] arXiv:0805.3520v1, 22 May 2008 | Theorem 1.1, p. 2 | 166, 176 | correct |
| [CSZ21] arXiv:2006.04332v2, 19 November 2020 | pp. 2–3, Theorem 1.2, Conjecture 1.1 | 154, 167, 176, 178 | correct; F1 |
| [MSWZ26] arXiv:2612.26818v1, 16 December 2026 | Theorem 1.1, p. 2, Section 1.3 | 156, 168, 176 | correct |
| [DHP25] arXiv:2308.11243v2, 2 January 2025 | p. 4, Sections 4.1, 4.2, 6.1, Theorem 5 | 176, 182, 186 | correct |
| [DHP24] arXiv:2308.10572v2, 2 January 2025 | abstract | 154 | correct |
| [Huv13] arXiv:1203.3587v5, 16 April 2014 | Sections 4.1, 5.1 | 186 | correct |
| [Bas11] arXiv:1005.5033v3, 22 September 2011 | (3.8) and the text around it | 154 | correct, with its caveat |
| [KKFA08] arXiv:0710.2621v1, 13 October 2007 | p. 2 | 139 | correct |
| [BW08] arXiv:0805.4632v1, 29 May 2008 | (1.4) and the text around it | 88–92, 180 | (1.4) is verbatim |
| [AW09] arXiv:0804.4231v2, 4 November 2008 | p. 3, Theorem 3.1 | 182 | correct |
| [FKS08a] arXiv:0809.0121v1, 31 August 2008 | Theorem 7 | 182 | correct |
| [FKS09] arXiv:0901.4951v2, 7 September 2009 | pp. 3–4, Conjectures 3, 5, 6, Corollary 4, Theorem 14, Section 8 | 176, 182 | correct; F1 |
| [FKS12] arXiv:1108.2956v1, 15 August 2011 | Sections 3.3, 5.1(iv) | 182 | correct |
| [Kl11] arXiv:1004.1261v2, 5 September 2010 | Lemma 2.4 and its proof | 182 | correct |
| [LW24] arXiv:2201.00173v1, 1 January 2022 | Theorems 1.1, 2.1, 2.5 | 180, 182 | correct |
| [JKA10] arXiv:1007.1912v1, 12 July 2010 | abstract | 180 | correct |
| [EV26] file in the repository, 22 December 2026 | Theorem 7, Proposition 20, Section 1.7 | 132, 170, 176, 184, 573 | correct |

*Not accessible to me.* [Bo04]: closed at the publisher, and Math-Net.Ru did not deliver it. I saw only the transcription in `problem.tex`; it agrees with the paper, see F4. [Bo06]: Project Euclid answered twice with a page for robots, and I stopped there. I saw only text in a search index, and it agrees. So I could not check at the source what the paper takes from [BW07] and [FSW86] through these two surveys. Short descriptions in open papers agree with it: [MSWZ26, p. 2] for [BW07], [CSZ21, p. 2] and [JKA10, p. 2] for [FSW86]. The other second-hand citations ([BFG88] through [CSZ21, p. 2], [CSW24] through [MSWZ26, p. 2], [FKS08] through three papers) agree with the quoting papers. The landing page of the thesis [Gia25] also answered with a page for robots; the open interface of HAL lists the file as openly accessible, and a plain request to its address delivered it.

*Bibliography.* The data of all 25 references with a DOI agree with Crossref. The 19 arXiv numbers, versions and dates are right, and each version is the latest one.

*Is the credit fair?* Yes, apart from F1. The plan of Theorem 1, the two cuts and the growing order are given to [DGHH26]; the extension to linear hopping and the missing estimate to [Gia25]; the scheme to [Huv13] and [DHP25]; the idea of Step 2 for two eigenvalues to [Kl11]. For Proposition 3 the paper claims novelty only for the proof, because [EV26] has a stronger statement.

*Is a sentence stronger than the theorem behind it?* I found none. "Slower than every power" is always tied to "if it decays at all".

*Novelty.* My searches of 30 December 2026 found no earlier proof of Theorem 1 or Theorem 2 for linear hopping. [MSWZ26, Section 1.3] names fixed hopping as a problem for future work, and [Gia25] says that work on the missing estimate is in progress. So an overlap with unpublished work of others is possible.

## 8. What is not proved

The paper says all of this clearly:

- no localization for all times, so the question (1.4) of Bourgain and Wang stays open (1.1, 1.3(1), 1.6);
- no bound for the second moment (abstract, 1.3(4));
- no bound for the mass outside a ball as \(t\to\infty\) for fixed \(\lambda\) (1.3(4), 1.6);
- no claim that \(M(t)\to0\) (1.3(2));
- nothing for other dimensions, for unbounded or singular laws, or for quasi-periodic potentials (1.3(5));
- no uniformity in \(\varepsilon\) (1.3(6)).

## 9. Numerical tests (evidence, not proof)

The files are in `num/` of the output folder.

- `identity.py`, `identity_p2k2.py`: the identity (3.15) for \(p=1\) (\(K=1,2,3\)), \(p=2\) (\(K=1,2\)) and \(p=3\) (\(K=1\)), \(n\) from 3 to 9, for the sets \(I_j\) of the paper and for arbitrary nested sets (for \(p=K=2\), \(p=3\) and \(K=3\) only the latter). In 17 cases \(J_1\ne0\). Error at most \(8.3\cdot10^{-15}\). The parities hold, no diagonal coefficient occurs, and the norm bounds hold.
- `prop3_checks.py`: (4.10), (4.11) as exact polynomial identities and for 200 random potentials; the operator formulas in 4.6(3); (4.6) by difference quotients; the example 4.6(2) for \(n=14,29,44,59\) with 40 digits: \(f=0\), gradient 0, smallest gap times \(n^2\) at least 25.
- `second_derivation_checks.py`: the identities (a), (b) of 5B for 300 random potentials (error at most \(2.3\cdot10^{-14}\)); the bound \(6\kappa_2\) for 300000 polynomials (it is attained); in the example 4.6(2) each block of \(2d=12\) sites contains a caught site; the bound for \(\Pi_\delta\,\mathcal U\,\Pi_\delta\) in 4.7.
- `ks_check.py`, `ks_check2.py`: \(|\det\mathcal J|\varphi(x)^2=1\) up to \(3\cdot10^{-15}\); both sides of (5.2) for 8 triples \((n,x,y)\) agree within the statistical errors. The triple with the largest deviation (2.6 standard errors) was repeated with more points: 0.781168(21) against 0.781160(60).
- `quotes.py`, `crossref_check.py`, `tex_vs_pdf.py`: quotations, bibliographic data, and the .tex against the .pdf.

## 10. Comparison with the note, the earlier report and `CHECK.md`

- The proofs in the paper are those of the note, with more details. I compared statement by statement; the differences are those in `CHECK.md` and in F7.
- The earlier report comes to the same verdicts. Its findings F1 to F7 are taken into account in the paper. Its F2 says that [FKS09] is only partly rigorous, but the text proposed there left this paper out. This is how my F1 arose.
- My second derivation A uses the same symmetry as the one in the earlier report. B differs from it in the probabilistic part.
- The Provenance (l. 836) describes the earlier audits correctly.

## 11. Limits of this report

I am an AI agent, as the author and the earlier auditors are. Such agents may share systematic errors. I checked the mathematics by hand, not with a proof assistant. The inputs from outside are Minami's estimate and the lemma in Damanik's notes; for the decisive inequality of the second one I give my own proof in 4.7. Nothing was committed, pushed or posted anywhere.
