*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. All findings are carried out in `NOTE-PART-2.md` and `CORRECTIONS.md`. sha256 of the original report: 3152ad3ce960b1a68aea79316b07961e15ed1857637e89e661d5ee96e688bb18.*

# Audit B of `NOTE-PART-2.md`: Theorem 6, Corollary 6.1, Section 10

30 December 2026. Object: the first version of `NOTE-PART-2.md`, 115328 bytes, sha256 `8095373b7a70ff7352dc7d952d6891290f00a7a35e28a48f76721431489442df` (checked). "l. n" is line n of this file. My part: Section 10 completely, and what concerns Theorem 6 in Sections 7, 11 and 12.

## 1. Result

**The mathematics of my part is correct.** I re-derived every lemma and every step of Section 10 by hand, in six complete readings. I found no error, no gap, no constant that is used before it is chosen or depends on something forbidden, and no unstated smallness or genericity assumption. For the decisive Lemma 10.8 I have a second proof (Section 4).

**What has to be changed is the credit in Section 12.** It calls the method standard without naming a source, one sentence lacks the qualifier "for the class \(\mathcal P\)", and two papers from the last three months should be compared.

Verdict for the part as a whole: **VALID WITH MINOR FIXES**. No fix touches a theorem or a proof.

Two limits. The lower bound in Corollary 6.1 rests on Corollary 1.1 of Part 1, which I took as given. And I could not read Bourgain–Kaloshin (2005) or Bourgain (2000), the two older sources that matter most for the novelty of Theorem 6; see F1.

## 2. Verdicts

| Statement | Lines | Verdict |
|---|---|---|
| Theorem 6, with the remark after Corollary 6.1 | 69–70, 76 | VALID |
| Corollary 6.1 (given Corollary 1.1 of Part 1 and S-9) | 72–74 | VALID |
| 10.1 with (10.1) | 307–326 | VALID |
| (10.2), (10.3) and the uniqueness | 328–340 | VALID |
| Lemma 10.1 | 342–372 | VALID |
| 10.3, \(F\in\mathcal P(C_0)\) | 374–385 | VALID |
| 10.4, (10.7)–(10.11) | 387–417 | VALID |
| 10.5, (10.12)–(10.18), (W1)–(W4) | 419–456 | VALID |
| Lemma 10.2 | 466–468 | VALID |
| Lemma 10.3 | 476–494 | VALID |
| Lemma 10.4 | 508–514 | VALID |
| Lemma 10.5 with (10.24) | 519–534 | VALID |
| Lemma 10.6 | 540–554 | VALID |
| Lemma 10.7 | 556–572 | VALID |
| Lemma 10.8 | 578–613 | VALID |
| 10.9 with Steps 1, 2, 3 | 615–639 | VALID |
| 10.10 with (10.27), (10.28) | 641–665 | VALID |
| Section 11, what concerns Theorem 6 | 676, 683–684 | VALID |
| Section 12, what concerns Theorem 6 | 691, 698 | VALID WITH MINOR FIXES (F1, F2) |
| **My part as a whole** | | **VALID WITH MINOR FIXES** |

## 3. Findings

### F1. Section 12, l. 691: the sources of the method are not named

*Seriousness:* minor for the mathematics; to be fixed before publication.

The text says that "minimization of the Jacobi length between sections and a cheap, slowly varying coupling are standard ideas for instability in finite dimension", without a reference. The scheme of 10.6–10.9 has close models:

* Kaloshin, Levi, Saprykina, arXiv:1104.0580v1, Section 2.2: Jacobi metric, geodesic pieces between sections, total length minimized over a product of sections. "Such an interior minimum corresponds to a true geodesic."
* Yu, Li, arXiv:2612.23816v1 (15 December 2026), Section 4.4: end points rounded to a lattice, action minimized over small balls around them, and a boundary point moved to the centre gives a contradiction. This is Step 1 of 10.9 in fixed finite dimension. Lemma 4.1 there uses the integer rows \(Ke_i-e_{i+1}\), orthogonal to \((K,K^2,\dots)\); compare \(B\eta_{j+1}-\eta_j\) in 10.2. The authors follow "Bessi [4, 5] and Ke Zhang [21]".

*Proposed text:* "For Theorem 6, as for Theorem 3: minimizing the action over the successive turns of a pendulum that is weakly coupled to rotators goes back to Bessi (Nonlinear Anal. 26 (1996), 1115–1135; Nonlinearity 10 (1997), 763–781) and was extended by K. Zhang (Invent. Math. 186 (2011), 255–290); see also Berti, Biasco, Bolle (J. Math. Pures Appl. 82 (2003), 613–664; arXiv:math/0205307). For the version with the Jacobi metric and sections see Kaloshin, Levi (Bull. AMS 45 (2008), 409–427; SIAM Rev. 50 (2008), 702–720) and Kaloshin, Levi, Saprykina (arXiv:1104.0580). The rounding to a lattice and integer vectors of the form \(Ke_i-e_{i+1}\) are also used, in fixed finite dimension, by Yu, Li (arXiv:2612.23816). On instability with about \(\log\frac1\varepsilon\) degrees of freedom see Bourgain (J. Anal. Math. 80 (2000), 1–35, end of the paper, according to the review Zbl 0964.35143), Bourgain, Kaloshin (J. Funct. Anal. 229 (2005), 1–61) and Bounemoura (arXiv:1006.2296). For infinitely many pendula, by Arnold's original mechanism, see Giuliani, Guardia (arXiv:2204.10602)." The author should say which of these were read.

*Before novelty of the mechanism is claimed,* Bourgain–Kaloshin and Bourgain (2000) should be read in full. The abstract of the former promises "simple and explicit examples" once the dimension is as large as \(\log1/\varepsilon\), and "Mather's variational methods" in its second part.

### F2. Section 12, l. 698: a qualifier and a comparison

*Seriousness:* minor.

(i) "the exact exponential rate of the stability power for data in a strip" should read "**for the class \(\mathcal P\)**, the exact exponential rate …", as in l. 9, 69 and 676. For local nonlinearities nothing of this kind is proved.

(ii) *Text to be added:* "B. Yu and Y. Li (arXiv:2610.29307, October 2026) construct two fixed analytic nonlocal Hamiltonian equations on the circle with solutions of finite support whose Gevrey or logarithmic norm is amplified, along a sequence \(\varepsilon_n\to0\), on the time scale on which all small solutions are stable. There the linear frequencies are non-resonant, and the transfer is explicitly integrable in exactly invariant finite modules. Here the frequencies are \(n^2\), the data are analytic in a strip, the statement concerns one action and every small \(\varepsilon\), and the orbit comes from a minimization." Neither result contains the other.

### F3. Correction S-13 of Part 1 (outside my part)

*Seriousness:* minor. It describes arXiv:2512.16299 and arXiv:2610.29307 together as "all small data under non-resonance conditions on the linear frequencies". This is right for the second and wrong for the first.

*Corrected text:* "arXiv:2610.29307 (all small data, under non-resonance conditions on the linear frequencies, which the frequencies \(n^2\) violate); arXiv:2512.16299 (a nonlocal Schrödinger equation without external parameters, by rational normal forms, for data outside an exceptional set of small relative measure)." For Bourgain (2000) add that the end of the paper contains an example of instability in high finite dimension (Zbl 0964.35143).

### F4. Optional remark on Bourgain's time scale

According to arXiv:2610.29307v1, Section 1.1, eq. (2.14) of Bourgain (Ergodic Theory Dynam. Systems 24 (2004), 1331–1357) gives the time \(\exp(cL^2/\log L)\), \(L=\log\frac1\varepsilon\), for exponentially decaying data and independently variable frequencies. This is longer than every power. Theorems 3 and 6 show that with the frequencies \(n^2\) no such time can hold for every perturbation in \(\mathcal P\) and uniformly for all data of a fixed strip. The setting is different, so there is no contradiction. One sentence would help the reader.

### F5. Two places where half a sentence would help (no errors)

(i) l. 486 uses \(c_*^2\le\mu\), which is not listed at the choice of \(D_*\). It follows from (10.14) and (W3): \(c_*^2|Q|^2\le\mathsf W_L\le\mu|Q|^2\) for \(0<|Q|\le r_1\).

(ii) The constant \(c_1\) of (7.7) is not named in 10.10. \(c_1=c_r\) works for small \(\varepsilon\), because l. 653 has the margin \(J_{\nu_1}(T)\ge2c_r\), \(J_{\nu_1}(0)\le C\alpha_0\).

I had first listed both as defects and withdrew them.

## 4. The critical step: a second proof of Lemma 10.8

The difficulty: the first coupling has size \(A_1\sim1\), while the gain is only \(a_*(e)\varsigma\sqrt\mu\), with \(a_*(e)\) down to the order \(\kappa^{4r-2}\).

**Lemma A.** Let \(m\ge m_0\), \(e\in\mathfrak E\), \(b\in\{1,2\}\), \(A_b=A_b(Re)\), \(\mathsf g=(Q_0,X_0,\pi(l+\frac12))\), \(|Q_0|\le\rho_Q\), and
\[\eta_b=C'A_b\frac{\kappa_b}{\sqrt\mu}+3\cdot10^{-4}a_*(e),\qquad f(X)=f_e+A_b\big(1+\cos\varphi_b(0,X)\big)-\eta_b .\]
If \(C'=C'(r)\) is large, then \(S_e^\pm(\mathsf g)\ge\frac12S(f(X_0))+\frac12c_*|Q_0|^2\).

*Proof for \(S_e^+\).* The values of \(f\) lie in \([-f_{\max},f_{\max}]\). By Lemma 10.6 a nearly minimal curve satisfies \(|Q|\le\kappa^4\) and \(|q-\pi(l+1)|\le\frac\pi2+0.1\). On this region put
\[\Sigma(q,X)=\int_q^{\pi(l+1)}\varpi_{f(X)},\qquad u=Re\cdot X-\Sigma(q,X)-\tfrac12c_*|Q|^2 .\]
From \(\mathsf g\) to \(\Pi_{l+1}\) the function \(u\) increases by \(Re\cdot\Delta X+\frac12S(f(X_0))+\frac12c_*|Q_0|^2\). So it is enough to show that \(p=\partial_xu\) lies in \(D_x\); then \(\mathcal L(\gamma,\dot\gamma)\ge\frac d{dt}u(\gamma)\). The components of \(p\) are \(p_U=Re-\partial_X\Sigma\), \(\varpi=\varpi_f(q)\), \(p_V=-c_*Q\).

With \(y=|q-\pi(l+1)|\) we have \(|\partial_f\Sigma|\le C\varsigma\sqrt\mu(1-\cos y)\le C\varsigma\sqrt\mu\sin^2q\), since \(1+\cos y\ge0.9\); and \(|\nabla f|\le A_b\kappa_b\). Hence
\[\tfrac12|p|^2\le\mathsf E+C\,A_b\kappa_b\,\varsigma\sqrt\mu\,\sin^2q+10\varpi_f^2+\tfrac12c_*^2|Q|^2 .\]
In \(\mathsf W\) I drop the other coupling term, \(A_{b'}(1+\cos\varphi_{b'})\ge0\). As \(|p_V+p_U-Re|\le c_*\), the choice of \(D_*\) gives \(|A_b(p)-A_b(Re)|\le10^{-4}a_{**}\) for both indices. With \(|4Y_b\cdot Q|\le C|Q|\), (10.20) and (10.14)
\[\mathsf W(p,x)\ge10\varpi_f^2+\mu\varsigma\,m_P\sin^2q\,\big[\eta_b-2\cdot10^{-4}a_*(e)-C|Q|\big]+c_*^2|Q|^2 .\]
The first part of \(\eta_b\) absorbs the term with \(\kappa_b\). The term \(C|Q|\) is absorbed by the remaining \(10^{-4}a_*(e)\) if \(C|Q|\le10^{-4}a_*(e)\), and by \(\frac12c_*^2|Q|^2\) otherwise, because \(\mu\varsigma c_*^{-2}\) is much smaller than \(a_{**}\) by (10.17). So \(\mathsf H(p,x)\le\mathsf E\). For \(S_e^-\) use \(\int_{\pi l}^q\varpi_{f(X)}\) and \(+\frac12c_*|Q|^2\). ∎

*Consequence.* \(\kappa_b/\sqrt\mu\le CB\kappa^{4/5}\to0\).

* If \(1+\cos\varphi_b(0,X_0)\ge0.05\), then \(f(X_0)\ge f_e+0.049\,a_*(e)\). By (10.25) and (10.21) the gain is at least \(\frac12\cdot0.3\cdot0.047\,a_*\varsigma\sqrt\mu\) minus an exponentially small term, hence \(\ge0.006\,a_*\varsigma\sqrt\mu\).
* If \(|Q_0|\ge\frac12\rho_Q\), then \(\frac12c_*|Q_0|^2\ge f_{\max}\varsigma\sqrt\mu\ge4\varsigma\sqrt\mu\), and the gain is \(\ge3\varsigma\sqrt\mu\).

This proves Lemma 10.8 with \(c_4=0.006\), without the comparison curve and the halving argument of l. 594–610. It is essential that the other coupling term is dropped: \(A_1\kappa_1/\sqrt\mu\) is not small compared with \(a_*(e)\) near \(\alpha_0\).

**The two opposite conditions on \(\alpha_0\).** *From below:* on a ray of length \(\varrho_*=\kappa^{-1/2}\), which gives the pendulum enough time, the first phase must cost less than \(10^{-3}a_*\). So \(\kappa_1^2\varrho_*^2\sim B^2\kappa^{4r-1}\ll\sin^2\alpha_0\), i.e. \(\alpha_0\gg B\kappa^{2r-1/2}\). *From above:* the data at the last node must satisfy \(\alpha_0B\kappa\le C_B\kappa^{2r}\), i.e. \(\alpha_0\le C_B\kappa^{2r-1}\). The window is not empty, and the text takes its upper end \(\alpha_0=\kappa^{2r-1}\).

## 5. The most delicate points

The delicate points which the author had listed for the auditors are all confirmed; they are covered here and in Section 4.

**(a) One F for all a and all small \(\varepsilon\).** F depends only on \(\lambda\) and \(r\). The coefficient \(\beta_b\) contains only \(B,m,r\), because \(\mathsf j=B^{-2r|s|/d}\). The integer \(\beta_0\) is one number for all \(B\), because every exponent \(D\) is \(\le C(r)B\). \(D_*(B)\) is fixed before \(\beta_0\), and \(c_6,M_1,m_0\) after F. The frequencies \(s(B,m)\) are pairwise different, since \(B<2(i+B)+1\). On the subspace of one pair \((B,m)\) all other terms vanish to second order. All coefficients of P are \(\le C|\lambda|\), the lowest degree is 18, and the Lie series bound gives \(F\in\mathcal P(C_0(\lambda,r))\).

**(b) Lemma 10.1.** The general proof is complete. It rests on the claim that \(x\in\mathbb H_2\), \(x\perp V_2\) implies \(x\in\mathbb RE_2\); counting dimensions then gives the independence. My own program, written from the text only and in exact rational arithmetic, confirms all statements of the lemma, (10.1)–(10.3) and the uniqueness for \((r,B,m)\) = (1,4,5), (1,5,6), (1,7,8), (1,4,16), (2,4,5), (2,9,6), (3,4,7), (3,6,5), (4,5,6), (6,4,5), (10,4,5), (10,11,6). The author's program, run afterwards, gives the same number of locks, \(\max|k|_1\) and \(d_0\) in three cases.

**(c) Slow system.** (10.8) and (10.9) hold for both signs of \(\lambda\); the powers of \(\varepsilon\) are 14, \(2\mathsf G\) and \(4|k|_1-2\). The window for \(m\) has ratio 2, so it contains a power of 2. The reduction to \(\mathbb H\) is exact. The truncation is inactive along the whole orbit: (10.27) gives \(|p_V|+|p_U-Re_l|\le\frac12\kappa^{2r+1}\le\frac12J_\nu^-\), and on \(S_{-1}\) the components stay in \([0.7,1.3]\).

**(d) Metric, subsolutions, test curves.** Lemma 10.4 loses \(2\cdot10^{-4}a_*\), less than the \(10^{-3}a_*\) in its hypothesis. (10.24) needs \(\Delta\ge2|\zeta|^2\), i.e. \(\varsigma\mu\kappa^{-C}\le a_{**}\); this is among the conditions listed after (10.17). For Lemma 10.8 see Section 4.

**(e) The chain.** Conditions (i)–(iv) are lower bounds for \(M_1\) by numbers fixed before, so \(M_1=D\) exists. In Step 1 the sum of lengths drops by at least \(2c_4-\frac12c_4-\frac12c_4=c_4\) in units of \(a_{**}\varsigma\sqrt\mu\). There is no corner: every nearby curve crosses \(q=\pi(l+\frac12)\) inside \(G_l\) (Step 2), so the concatenation is locally minimal and therefore a geodesic. There are \(N_0\le\kappa^{-\beta-C}\) crossings; the slow time is \(\sigma_1\le12N_0\ell/R\le\kappa^{-\beta-C-M_1}\).

**(f) Back to the equation.** There is no normal form error to propagate: \(H_\lambda+F\) is by definition conjugate to \(\Lambda+Z_4+P\) under the exact map \(\Phi\). One needs only that \(w(t)\) stays in a small ball of \(H^1\), which l. 665 proves for all \(t\in[0,T]\), and the size of \(\Phi-\mathrm{id}\) at the times 0 and T. \(M=80(\beta+M_1+C)+3\le C_re^{(1+9/r)a}\) is linear in \(B\) with a constant depending on \(r\) only. (10.28) holds at every node: the quotient is at most \(CB^{2r+1-(2r-1)(m-t)}\le CB^{2r+1}\). The growth at \(\nu_1=2r+16\) is bounded below by a constant that depends only on \(r\).

**(g) Corollary 6.1.** If \(e^a>6\sqrt5\) and \(N\) is maximal with \(6\sqrt5N<e^a\), then \(2N+4>2N+2\ge e^a/(3\sqrt5)\), and Corollary 1.1 with \(K_0=1\) applies to the class of data. If \(e^a\le6\sqrt5\), every \(M<4\) is admissible, and \(4>2\ge e^a/(3\sqrt5)\). The upper bound uses one fixed F, as the definition in S-9 requires. The limit follows by \(a\to\infty\), then \(\delta\to0\).

**Scope.** The limits of the theorem are stated correctly in l. 76 and Section 11: F is explicit but not local, the profile of the data depends on \(\varepsilon\), and nothing new follows for narrow strips.

## 6. Numerical evidence (item (h); not proof)

The models have moderate parameters; the numbers \(\kappa=B^{-m}\) of the theorem are far out of reach.

| Test | Result |
|---|---|
| Vector field of \(\Lambda+Z_4+P\) against (10.8), (10.9); 27 modes, \(\lambda=1.3\) and \(-0.8\) | deviation \(\le4\cdot10^{-32}\) at 60 digits |
| (10.10) and (10.28), 40 cases, r = 1 to 4 | true; the constant in (10.28) divided by \(B^{2r+1}\) does not depend on \(m\). With \(\alpha_1\) instead of \(\alpha_0\) it grows like a power of \(1/\kappa\) |
| **One crossing**, true minimal excess from the stable manifold of \(\Pi_{l+1}\); angles 0.02, 0.1, 0.4, \(\pi/4\) | smallest gain 0.0079 in units of \(a_*\varsigma\sqrt\mu\), at the edge of the hypothesis (predicted 0.158·0.05; the text needs 0.003) |
| Lemma A against the true minimal excess, 56 points per angle | never violated |
| (10.25) in the model | true for \(\varsigma\le10^{-4}\); false at \(\alpha=0.02\), \(\varsigma=10^{-3}\), where (10.17) is violated |
| (10.24), 1500 random tests | 0 violations if (10.17) holds; 775 if it is violated |
| Chain, reduced energy, 80 cases | all agree with the predicted force balance; the minimum leaves the interior where predicted, so a small \(c_6\) is needed |
| Chain, orbits of the differential equation itself, up to 12 interior crossings, \(\varsigma=10^{-3}\) | orbits exist; phase shifts below \(\frac12\) and within 7 per cent of the first order prediction; energy error \(\le4\cdot10^{-13}\) |
| Lemma 10.7(c) in the model | error about \(3.8\cdot10^{-8}/\ell'\) |
| Order of choices, 22 exponent conditions, 6 pairs \((r,B)\) | solvable in the order \(D_*,\beta,D_1,M_1\). This tests the consistency of the order, not the bounds themselves |

Failed or misleading runs:

* The first one-crossing run violated (10.17): (10.25) came out false and the integration overflowed. I then changed the parameters (smaller \(\varsigma\), \(\kappa_b\) and \(|Q_0|\), a milder \(A_1\)); all results in the table are from after this change. The program still prints "False" for (10.25) at \(\alpha=0.02\), because of a constant error \(-4\cdot10^{-14}\) in its reference integral. With an accurate integral the value is within the allowed bound.
* Two earlier versions of the reduced chain test violated condition (ii) of 10.9. In them the minimum was at the boundary in 2 of 6 and in 16 of 16 cases. This lies outside the hypotheses and shows only that (ii) is needed.
* Three programs for the full orbit failed (no convergence, too slow, no orbit even in the control case). The fourth works. At \(\varsigma=0.05\), where (10.17) is violated, it also finds the orbit, but one phase shift is 50 per cent larger than the first order prediction.
* At a force ratio of 1.46, where no orbit is predicted, the fourth program found none. This is weak evidence.

## 7. Literature (item (i)), up to 30 December 2026

No source that I found contains or contradicts Theorem 6 or Corollary 6.1.

*Read in the parts that matter here:* arXiv:2612.23816v1 (Sections 1, 4); 1104.0580v1 (1, 2.1, 2.2); 2610.29307v1 (1, 2, start of 8); 2512.16299v3 (abstract, theorems); 1006.2296v2 (1, 2). *Introductions, in part:* 2204.10602v1; 2009.04228v2 (non-convex resonant Hamiltonian, unlike here); math/0205307v1; 2310.16476v2; 1701.06026v1 (Bessi's result for n = 3, 4 was generalized to n ≥ 5 by K. Zhang); Kaloshin–Levi, Bull. AMS 45 (also Theorem 1).

*Abstracts or first page only:* Colliander–Keel–Staffilani–Takaoka–Tao 0808.1742v2 (2-torus, growth of Sobolev norms, no perturbation); Bernard–Kaloshin–Zhang 1112.2773v2; Kaloshin–Zhang 1212.1150v3; Cheng 1207.4016v2; Cheng–Xue 1503.04153v5; Berti–Bolle math/0103065, math/0011017, math/0009176; Berti–Biasco–Bolle math/0203188; Corsi–Procesi 2607.17254v1; Bernier–Procesi 2610.26044v1; Yu–Li 2612.44291v1 (28 December 2026); Tong–Li 2610.22072v4; Bourgain–Kaloshin 2005; Bourgain 2004.

*Not read:* Bourgain 2000 (only the review Zbl 0964.35143); the full texts of Bourgain 2004 and Bourgain–Kaloshin 2005 (for the latter I found no open copy); Bessi 1996 and 1997, K. Zhang 2011, Kaloshin–Levi in SIAM Rev. (an excerpt only), Cheng–Yan 2004 and 2009. What I say about Bessi and Zhang comes from the papers above.

*Searches:* two sets of arXiv queries (464 and 102 items), the arXiv postings from 15 November to 30 December 2026 for the main keywords, Hexagon, and citing works in OpenAlex. The citing lists were complete for Bourgain–Kaloshin (34), Bourgain 2000 (95) and Zhang (44), and incomplete for Bourgain 2004 (67 of 73), Pöschel 1999 (21 of 23), Bernier–Faou–Grébert (63 of 67), Bambusi 1999 (50 of 115) and Colliander et al. (200 of 354). I judged by titles. Absence of hits is weak evidence.

## 8. What was not checked

* The proof of Theorem 1 and Corollary 1.1 of Part 1. From Part 1 I checked only what Theorem 6 uses: (1.1), (1.2), the construction of \(\Phi\) and of F with T-6, and the change of variables of 4.2.
* Theorems 4 and 5 (the other auditor).
* The reports of earlier readers and of the other auditor: not opened.
* This auditor is an AI system too. A reading of 10.6–10.9 by a human specialist in variational methods would still be worth having.

The programs are in `checks/part-2-audit-b`.
