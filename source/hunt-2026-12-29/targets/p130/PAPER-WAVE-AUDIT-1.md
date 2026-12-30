*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the paper `papers/p130-tori-wave-equation-random-potential.tex`, about its first version (sha256 `1304f6b8f0b3dc93...`). The findings are carried out in the published version. The programs are in `checks/paper-wave-audit-1`. No human has checked the paper or this report. sha256 of the original report: `33eafebd44eb4186d69c04ada2c32a39009cb05aff15059ac1490d5bb632c263`.*

# First audit of the paper "Invariant tori of full dimension for the cubic wave equation with a random potential"

Auditor: an AI agent that had no part in writing the paper, 30 December 2026.

Object: `p130-tori-wave-equation-random-potential.tex`, sha256 `1304f6b8f0b3dc93508ea31e586605f2bcd8dbdb350e85fa0d46be0482b269a4` (as expected), 29 pages. Line numbers refer to this .tex, numbers of statements and formulas to the PDF. I did not read the other audits on this problem in the repository.

## 1. Verdict

**Paper as a whole: VALID WITH MINOR FIXES. Every numbered statement: VALID.**

I re-derived the text in its order twice, line by line, and read the source a third time after the numerical work. I found no gap and no false statement in a proof. No constant depends on \(N\), the mode, the step, \(U\), \((\kappa_i)\) or \((I_j)\) where the paper says it does not. Two sentences outside the proofs do not say exactly what is proved (F1, F2). All other remarks are optional. No proof has to be changed.

## 2. Verdict for every numbered statement

| Statement | Line | Verdict | Its constants depend on |
|---|---|---|---|
| Theorem 1.1 | 115 | VALID | \(M\), \(r\) and \(C\) in (iv): absolute. \(\mu_0\): \(c_0\) only. Event \(G\): \(\mu,U,(\kappa_i),(I_j)\) |
| Corollary 1.2 | 152 | VALID | \(\mu_0(c_0)\), not on \(K\) |
| Corollary 1.3 | 160 | VALID | \(\mu_0(c_0)\), not on \(a\) |
| Corollary 1.4 | 166 | VALID | absolute, \(\mu_0(1)\) |
| Corollary 1.5 | 173 | VALID | \(\mu_1(v)\): \(v,(I_j),U,(\kappa_i),c_0\). \(c(\mu)\): \(\mu\) only |
| Lemma 2.1 | 225 | VALID | absolute; uniform in \(j\) and in the number of parameters |
| Lemma 2.2 | 264 | VALID | \(C_2=160\cdot8\sqrt3\cdot125\), absolute |
| Lemma 4.1 | 392 | VALID | constants 1, no \(N\) |
| Lemma 4.2 | 439 | VALID | constant 2 for every \(0<s\le1\), no \(N\) |
| Lemma 4.3 | 480 | VALID | constant 3, uses \(s\le1/100\) |
| Lemma 4.4 | 497 | VALID | threshold 1/8, no \(N\) |
| Lemma 5.1 | 539 | VALID | identity |
| Proposition 5.2 | 560 | VALID | 5, 6, 16, 1000, 2000: absolute, use \(s\le1/100\) |
| Remark 5.3 | 614 | VALID | as Proposition 5.2 |
| Lemma 6.1 | 679 | VALID | \(H_0\ge\) absolute constant |
| Lemma 6.2 | 715 | VALID | only the half-sides in the directions of \(S\) |
| Lemma 6.3 | 729 | VALID | \(C_4=85(6C_3)^s\), absolute |
| Lemma 7.1 | 763 | VALID | \(H_0\ge\) absolute constant |
| Lemma 7.2 | 797 | VALID | \(c_0,q_n,m_{n-1}\) as displayed; not on \(N,U,\kappa\) |
| Proposition 7.3 | 822 | VALID | \(H_*(c_0)\) |
| Remark 7.4 | 862 | VALID | none |
| Proposition 8.1 | 878 | VALID | \(H_{**}(c_0)\) |
| Lemmas 9.1, 9.2, 9.3 | 1016, 1039, 1047 | VALID | \(H_0\ge\) absolute constant, no \(N\) |
| Proposition 9.4 | 1083 | VALID | \(N\) fixed; only convergence is used |
| Lemma 9.5 | 1103 | VALID | \(\gamma_k\): \(k,(\kappa_i),H_0\); not on \(N\) |
| Remark 10.1 | 1209 | VALID | as Theorem 1.1 |
| Remark 11.1 | 1238 | VALID | needs \(C_1\mu\le\mu_0(c_0)\) |

## 3. Findings

**Recommended (wording, minor)**

- **F1, l. 72, abstract (Corollary 1.5).** "For a fixed sequence of actions we obtain tori for almost every potential and all small \(\mu\)." Corollary 1.5 gives the actions \(c(\mu)I_j\) with \(1\le c(\mu)\le1+\mu^{1/13000}\), not \(I_j\). After the words "whose actions are exactly the numbers \(I_j\)" the reader will expect exact actions. Corrected text: "For a fixed sequence \((I_j)\) we obtain, for almost every potential and all small \(\mu\), such tori with the actions \(c(\mu)I_j\), where \(1\le c(\mu)\le1+\mu^{1/13000}\)."
- **F2, l. 148, after Theorem 1.1.** "The event \(G\) depends on \(\mu\), on \((\kappa_i)\) and on the sequence \((I_j)\)." The constructed event depends also on \(U\), through the sets \(\mathcal J_n\) and the weights. Corrected text: "The event \(G\) which we construct depends on \(\mu\), \(U\), \((\kappa_i)\) and \((I_j)\)." The same holds for l. 1253.

**Optional**

- **F3, l. 390, after (4.5).** Say that the norm is of \(\ell^s\) type only in \((p,k)\). In \(\mathfrak b\) it is an \(\ell^1\) norm with the weight \([\mathfrak b]\), and in \(\mathfrak a_1,\dots,\mathfrak a_p\) a supremum. So \(\rho^{1-p}g_{p,k}\) is the norm of a \(p\)-linear map from \(|\cdot|_0\) to \(|\cdot|_1\). This is why \(N\) does not enter, and the reader has to find it alone.
- **F4, l. 932, Step 3 of Proposition 8.1.** Say that \(d_k\) is a constant when one averages over the sub-cells. This is the purpose of Step 1.
- **F5, l. 248, Lemma 2.1(b).** "The iterates … are analytic": the sum over \(l'\) is infinite. It converges uniformly because \(|\eta_{l'}|\le5\varrho/|l'^2-j^2|\) for every iterate. Half a sentence is enough.
- **F6, l. 1251, Section 12.** Bourgain's solutions satisfy the bound (6.8) of his paper (p. 216). It has a factor \(e^{j^c}\), \(c>0\), for all Fourier coefficients except those at the basic frequencies. Nothing of this kind is proved here. It is fair to say so.
- **F7, l. 1252.** The condition \(\sum\kappa_i\le r_*\) is also used in (6.8) and in Lemma 7.1(c). There it is not essential.
- **F8, l. 1288.** The path of the second proof is of no use to an outside reader without the address of this repository.

## 4. The most delicate points

**(a) Section 2.**
- The entries of \(W(v)\) are bounded by \(2|v|_\infty\). The contraction acts on \((\Lambda,\eta)\in\mathbb C\times\ell^1\) with the constant \(7\varrho\le7/640\). So everything holds in the sup-norm ball, uniformly in \(j\) and in infinitely many parameters.
- There is no circularity. For complex \(v\) the function \(\Lambda_j\) is defined by the fixed point. The identification with the \(j\)-th eigenvalue is needed only for real \(v\) with \(\sum|v_i|\le r_*\), and follows there from the min-max principle.
- Derivatives: \(|g_j|\le20\varrho^2\) and Cauchy's estimate on a disc of radius \(2r_*\) give \(320r_*^2/(2r_*)=1/16\), for all directions \(|d|_\infty\le1\) at once. So for real \(v\) one has \(\sum_i|\partial\Lambda_j/\partial v_i-\delta_{ij}|\le1/16\). The diagonal derivative is positive, \(\partial\lambda_j/\partial v_j\approx1/(2j)\), and all the others together are at most 1/15 of it.
- Lemma 2.2: \(16\cdot2\cdot8\cdot5\sqrt3\cdot5^3\) is correct.

**(b) Section 4.**
- Only these inequalities are used: \((\sum x)^s\le\sum x^s\), \(\sum x\le(\sum x^s)^{1/s}\), homogeneity \(|c|^s\), and \(w(k+k')\le w(k)w(k')\). All estimates are made for the \(s\)-th powers, where the triangle inequality has the constant 1. No quasi-triangle constant \(2^{1/s}\) appears.
- The recursion in Lemma 4.2(b) and the factor \((p+1)x^{p-1}\le1/(x(1-x))\) are correct. The sum over the inner letter is an \(\ell^1\)–\(\ell^\infty\) duality, so \(N\) does not enter.
- Radii: the only loss under shrinking is \((\rho/\rho')^s\), from \(p=0\). In Lemma 4.3 it is \(((8l)^l/l!)^s\,2^l\le3^l\).
- Reality: (4.7) is preserved by brackets and by \(i/(k\cdot\omega)\) under \((k,v)\to(-k,\bar v)\). The maps are time-one flows, hence symplectic.

**(c) Section 5.**
- \(\{U_kJ^m,U_{k'}\}\) has \(J\)-degree \(\ge|m|_1-1\), and \(\{U_kJ^m,U_{k'}J_j\}\) has degree \(\ge|m|_1\). This gives \(P_{\le1}\{Q,F\}=P_1\{Q,F^0\}\).
- The balance of degree \(\le1\) is complete: \(E+P_1\{Q,F^0\}=Y\). The part of \(Y\) in \(\mathcal R\) is removed, \(Y_0=\langle\sigma,J\rangle\) goes into the frequencies, the rest of \(Y\) and all of \(P_{\le1}W\) stay in \(E_+\). The part of \(P_{\le1}W\) with \(k=0\) also stays in \(E_+\) and is absorbed one step later.
- Sizes: \(16+495+150=661\le1000\), \(5\cdot2^s+\frac12\le6\), \(15+\frac12\le16\).

**(d) Section 6.** All inequalities were recomputed with exact fractions and interval arithmetic (`constants.py`, `constants.log`). All are true. Part 6 below lists the conditions on \(H_0\).

**(e) Cells.**
- Let \(\mathcal F_n\) be the finite algebra generated by the cells of level \(n\). \(H^{(n)}\), \(\omega^{(n)}\), the majorants with a hat and the numbers \(d_k\) are attached to the cell \(\mathcal C\) of level \(n\), that is, \(\mathcal F_n\)-measurable. \(\mathcal R(\mathcal C')\) and the event \(\{\mathcal C'\in\mathcal D(k)\}\) are \(\mathcal F_{n+1}\)-measurable.
- The conditional expectation given \(\mathcal C\) is taken with \(d_k\) frozen. The terms \(Y_i\) that depend on the sub-cell are used only through \(Y_i\prec\hat Y_i\), and this holds on every sub-cell, good or bad (Step 2). So the order is correct.
- \(\mathcal D(k)\) is computed with \(\omega^{(n)}\), not with the later \(\omega^{(n,i)}\). The change of the divisors is at most \(L_n2^{-20H_n}\).

## 5. Order of the choices

\(r_*,M,r,\alpha,s\); then \(C_2,C_3,C_4\); then \(c_0\), \(H_*(c_0)\), \(H_{**}(c_0)\), \(\mu_0(c_0)\); then \(U,(\kappa_i),(I_j),\mu\); then \(n(k)\) and \(\gamma_k\); then \(N\); then \(v\). No constant is used before it is chosen.

## 6. All lower bounds for \(H_0=\frac1{640}\log_2\frac1\mu\)

Each condition is monotone in \(H_0\), \(n\) and \(i\), so there are finitely many.

| Condition | \(H_0\ge\) |
|---|---|
| Lemma 7.1; Step 2b of Proposition 7.3; Lemma 9.3 | 3 |
| Proposition 8.1, Step 4 (4) | 21.1 |
| Section 10, \(3\cdot2^{-H_0/8}\le\mu^{1/6000}\) | 86.5 |
| (6.7), \(L_0\ge10\) | 664.4 |
| Lemma 6.1(a), \(18\sum\tau_n\le1\) | 5756 |
| Lemma 6.3 | 11860 |
| Lemma 9.2 | 24005 |
| Proposition 8.1, Step 4 (3), (2), (1) | 20777, 118605, 447912 |
| Proposition 8.1, Step 3 and (8.8) | 509050, 515574 |
| Proposition 8.1, Step 1 | 641712 |
| (8.6) | \(5.1366\cdot10^6\) (the largest) |

Only two conditions depend on \(c_0\): (6.7), that is \(\mu\le(1+r_*/c_0)^{-256000}\), and the end of Proposition 7.3, that is \(\mu\le(c_0/1392)^{32000}\). This agrees with Section 12 of the paper.

## 7. Sections 7 to 11 of the paper

- **Lemma 7.2(b).** The low part contributes at least \(\frac7{16}/\lambda_{i_0}\), the high letters at most \(\frac2{16}/\lambda_{i_0}\), because every high mode is larger than every low mode.
- **Proposition 7.3.** The counts \(81q^8\), \(4\cdot2^{H/3}q^4\) and \(4q^4\) and the sum \(648+32+16=696\) are correct. The exponent is \(\frac13-\frac1{27}-\frac9{400}=0.2738>\frac14+\frac1{50}\). The case \(k=0\) is included.
- **Proposition 8.1.** Correct; part 9 below is my own derivation.
- **Section 9.** The bounds (9.8) are relative to \(A_j\), so arbitrarily small actions do no harm. The actions are exact because \(\oint\sum p\,dy\) is invariant and \(T\) has the actions \(\mu I_j\). In Lemma 9.5 all letters of \(k\) are used; the constant \(C_k\) is huge but finite and independent of \(N\).
- **Section 10.** \(\mathbb P(\limsup)\ge\limsup\mathbb P\) is Fatou's lemma. The compactness in the energy norm works because \(w_\infty\) does not depend on \(N\) and \(\{w_\infty\le\Lambda\}\) is finite. Injectivity needs \(4/\pi>2\eta\). Parity gives \(h_0=0\). All correct.
- **Section 11.** The scalings in Corollary 1.5 and Remark 11.1 are correct.

## 8. Second derivation I: the bracket inequality (Lemma 4.2(b))

For \(B\ge0\) let \(V_B=(\partial_{\mathfrak b}B)_{\mathfrak b}\). Let \(V_{B,p,k}\) be the \(k\)-th Fourier coefficient of \(\frac1{p!}D^pV_B\) along \(T\), a \(p\)-linear map from \(|\cdot|_0\) to \(|\cdot|_1\). Multilinear maps on \(\ell^1\) attain their norm on unit vectors, so \(\|V_{B,p,k}\|=\rho^{1-p}g_{p,k}(B;\rho)\).

Let \(\iota\) exchange \(z_j\) and \(\bar z_j\). It preserves both norms. Differentiating \(\{A,B\}_+=\sum_{\mathfrak c}\partial_{\mathfrak c}A\,\partial_{\bar{\mathfrak c}}B\) gives

\[V_{\{A,B\}_+}=DV_A[\iota V_B]+DV_B[\iota V_A].\]

The part of the first term with homogeneity \(p\) in \(h\) and Fourier index \(k\) is \(\sum_a\sum_{k_1+k_2=k}(a+1)V_{A,a+1,k_1}(h^a,\iota V_{B,p-a,k_2}(h^{p-a}))\). Its norm is at most \(\sum(a+1)\|V_{A,a+1,k_1}\|\,\|V_{B,p-a,k_2}\|\), since \(|\cdot|_0\le|\cdot|_1\) and since symmetrisation does not increase norms. With the powers of \(\rho\) this is

\[\gamma_{p,k}\le\sum_{a}\sum_{k_1+k_2=k}\bigl[(a+1)\alpha_{a+1,k_1}\beta_{p-a,k_2}+(p-a+1)\alpha_{a,k_1}\beta_{p-a+1,k_2}\bigr].\]

At the radius \(\rho'=x\rho\) the factor is \((a+1)x^{p-1}\le(p+1)x^{p-1}\le\frac1{x(1-x)}\). Take \(s\)-th powers, multiply by \(w(k)\le w(k_1)w(k_2)\) and sum. Each pair of entries occurs at most once in each of the two sums. This gives the factor \(2\bigl(\rho^2/(\rho'(\rho-\rho'))\bigr)^s\). The number of modes occurs nowhere.

## 9. Second derivation II: postponement and closing of the induction

Fix the level \(n\); \(H=H_n\), \(q=2^{H/400}\), \(L=q^2\). The cell \(\mathcal C\) has the half-sides \(\kappa_i2^{-m}\) with \(m=m_{n-1}\le H/27+1\). Let \(\hat Y\ge0\) be fixed on \(\mathcal C\), and let \(\Pi_{\mathcal C'}\) be the restriction to the postponed indices in \(\mathcal K_n\) for the sub-cell \(\mathcal C'\).

**A. Two letters only.** For \(p\le1\) an entry at \(k\) is built from indices \(k'\) with \(|k'-k|_1\le2\). So for low \(k\), \(g_{p,k}(\Pi_{\mathcal C'}\hat Y)\le\mathbf 1[\mathcal C'\in\mathcal D(k)]\,g_{p,k}(\hat Y)\). As \(\hat Y\) is frozen,

\[\mathbb E\Bigl[\sum_{k\text{ low},\,p\le1}w(k)\,g_{p,k}(\Pi_{\mathcal C'}\hat Y)^s\Big|\mathcal C\Bigr]\le\sup_k\mathbb P(\mathcal D(k)|\mathcal C)\cdot[[\hat Y]].\]

The probability enters with the power 1, the size with the power \(s\). This is the whole gain.

**B. One line.** Let \(d=\operatorname{sgn}k'\) on the low part of \(k'\), and move \(v\) in the direction \(d\). The derivative of \(k'\cdot\omega\) is at least \(\frac5{16L}\). So \(|k'\cdot\omega-c|\le u\) has conditional probability at most \(\frac{16}5c_0^{-1}\,q^5\,2^m\,u\).

**C. The union over \(k'=k+\delta\).** Let \(u_0=2\cdot2^{-H}\) and \(J_*=2^{\theta H}\).
- All letters of \(\delta\) are \(<4L^2\): at most \(81L^4\) events with \(u=u_0\).
- \(\delta=\pm(e_b-e_j)\), \(b\ge4L^2\), \(j\) high, \(j\le J_*\): as \(|k\cdot\omega|\le L^2\), only \(b-j\le L^2+1\) matters. This gives at most \(2J_*(L^2+1)\) events with \(u=u_0\).
- The same with \(j>J_*\): \(k'\cdot\omega=k\cdot\omega\pm(b-j)+O(\frac1{50J_*})\). This gives at most \(2(L^2+1)\) events with \(u=u_0+\frac1{50J_*}\), for infinitely many pairs together.
- All other \(\delta\) with a letter \(\ge4L^2\): \(|k'\cdot\omega|\ge3L^2-1\).

The sum is at most \(2^{-H/4}\) for large \(H\) if \(\min(\theta,1-\theta)>\frac14+\frac1{27}+\frac9{400}=0.3095\ldots\) The paper takes \(\theta=\frac13\). With \(\theta=\frac12\) one gets about \(2^{-0.44H}\). So the step has room and does not hang on a constant.

**D. Closing.** Let \(x_i=[[E_i]]\) at the sub-step \(i\), \(\mathsf H=H_{n,i}\), \(\rho/\rho'=2^{20\mathsf H}\). Then

\[x_{i+1}\le C\Bigl[\Delta^{4s}x_i^2(\rho/\rho')^s+\Delta^sx_i\bigl((\rho'/\rho)^s+(\rho/\rho')^s2^{-80\alpha sH}\bigr)\Bigr]+2^{80\alpha sH}\Sigma(\mathcal C').\]

| Contribution | Exponent in units of \(s\mathsf H\) | Needed |
|---|---|---|
| \(W\) | \(-80+4+20=-56\) | \(-50\) |
| \(p\ge2\) | \(-40+1-20=-59\) | \(-50\) |
| \(p\le1\), \(k\) not low (weight) | \(-40+1+20-80=-99\) | \(-50\) |
| \(p\le1\), \(k\) low (postponed) | \((\frac1{50}-\frac18)H\) in total | \(-\frac1{100}H\) in total |

Terms with three or more high letters occur, for \(p\le1\), only at indices \(k\) that are not low. So they are controlled by the weight until their modes become low. One Markov inequality per level costs the probability \(2^{-H_n/8}\), and this is summable.

## 10. Attempts to break the theorem (all failed)

- **Infinitely many pairs of high modes with nearly the same divisor.** Controlled by one event per integer (9.C).
- **\(U\) growing arbitrarily fast, \(\kappa_i\) extremely small.** The mode is then high for a long time. The loss of its weight is a geometric sum, at most \(e^{rU(j)/3}\), and the actions pay for it.
- **The complex neighbourhood (6.11) is much wider than the cell in directions with small \(\kappa_i\).** Legitimate, because Section 2 is uniform in the sup-norm ball.
- **Resonances such as \(e_1+e_2-e_3\) or \(2e_2-e_1-e_3\), and combinations with one low letter.** The low letters move the divisor. A combination with more than two high letters is not treated before enough of these modes have become low; until then its size is controlled by the weight.
- **The case \(k=0\), the empty set \(\mathcal J_n\), \(N\) smaller than the low modes.** Harmless.
- **Extremely small actions.** All bounds are relative to \(A_j\).
- **The nonpersistence theorem of Tong and Li.** It concerns special multipliers and does not contradict a statement on typical potentials.

## 11. Numerical evidence (not proof)

- **Section 2.** Fixed point against a collocation solution of the differential equation: difference at most 6.4e-12 for \(j\le30\). Over random and adversarial potentials with 400 modes, \(\max_j\sum_i|\partial\Lambda_j/\partial v_i-\delta_{ij}|=0.0016\) (bound 1/16). The derivative formula agrees with difference quotients to 1e-8.
- **Section 4.** Lemma 4.2(b): left/right at most 0.41 for \(s\) between 0.01 and 1. Lemma 4.3: at most 0.33.
- **Section 5.** (5.6) holds to 1e-16 for \(N=2,3\).
- **Sections 6 and 7.** Slicing: ratio at most 0.984. For \(k=e_1\) and 4000 modes, at \(u=10^{-6}\) the sum of the probabilities over all pairs is 26, the probability of the union is 0.025, and the bound of Step 2b is 0.18 (with the actual constant of these potentials in place of 1/50).
- **The whole scheme with three modes and a true potential** (`toy3.py`). The four-wave divisor \(\lambda_1+\lambda_3-2\lambda_2=3.6\cdot10^{-4}\) is postponed at the first level and removed at the second. The torus agrees with the integrated Galerkin system over a time 4000 up to 1e-14 (with the unperturbed frequencies the error is 1e-4). The three actions agree with the prescribed ones to 2e-16 in relative size, also when one of them is 1e-14.

## 12. Readability

An expert can read the paper from the first to the last line without outside help. The definitions stand before their use, and the constants are explicit. The two places where a first reader loses time are the meaning of the quasi-norm (F3) and the frozen majorants (F4). I found no passage that is superfluous for the proof.

## 13. Literature (Sections 1.1 and 13 of the paper)

Consulted in open sources: Bourgain 1996 (scan of the Göttingen Digitisation Centre; pp. 201, 202, 215, 216, 224, 225, 229, 230) and the arXiv versions named in the list of references (of BMP1, BMP2, BCGP, CGP2 and DJY only the abstracts).
- Both quotations of Bourgain (p. 202 and p. 230) are exact, and Proposition 6.1.3 is described correctly.
- The statements on Cong–Yuan (Theorem 1.4), Cong–Li–Wu (Theorem 1.4), Tong–Li, Yuan (Problem 1) and the quotation from Corsi–Gentile–Procesi are correct.
- The descriptions of BMP1, BMP2, BCGP, CGP2 and DJY agree with the abstracts.
- A short search on arXiv found no competing result.

## 14. Not checked

The preprint SSRN 5554672 (not openly available), the journal versions of the cited papers, the truth of the cited theorems (the proof does not use them), and the correctness of the "second proof" named in Section 13. I compared only its summary with the paper's description, and they agree.
