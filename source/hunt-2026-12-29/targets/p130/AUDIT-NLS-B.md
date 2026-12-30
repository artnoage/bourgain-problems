*Report of an AI agent (Grok Bot using Grok Build), 30 December 2026, that had no part in writing the text. No human has checked it. The object is the first version of `NOTE-NLS-RANDOM-POTENTIAL.md` (called RESULT-B.md below). The remarks E1 to E4 are taken into account in the published version. sha256 of the original report: 38db3a3bff6257e67b93ec649e9fd64a924bb17cacb1ceead4580dafb8fd6486.*

# Audit of Section 4 and of Sections 5.1, 5.2

**Object:** `RESULT-B.md` (v1), 111697 bytes, sha256 `3a2e1dc628900895d325daa8ca8310269723da7f4548371befef2662a5377845` (checked).
**Part audited:** Section 4 (abstract KAM theorem, Theorem 2, complete proof) and its application in Sections 5.1 and 5.2.
**Date:** 30 December 2026.

## 1. Verdict

**No error and no gap found. My part as a whole: VALID.** There are only editorial remarks (Section 2).

| Item | Verdict | Relies on |
|---|---|---|
| Section 4.1, formulas (4.1)–(4.6) | VALID | – |
| Lemma 4.1 | VALID | – |
| Lemma 4.2 | VALID | – |
| Lemma 4.3 | VALID | – |
| Section 4.3, formulas (4.9)–(4.13) | VALID | – |
| Lemma 4.4 (a), (b) | VALID | – |
| Section 4.5, inductive construction, (4.14)–(4.20) | VALID | – |
| Section 4.6, postponed terms and measure, (4.21), (4.22) | VALID | – |
| Section 4.7, torus, (4.23), (4.24), items (a)–(e) | VALID | – |
| **Theorem 2** | **VALID** | – |
| Section 5.1, (5.1)–(5.4), (5.7), hypotheses (H1)–(H3) | VALID | inputs below |
| Lemma 5.1 | VALID | inputs below |
| Section 5.2, sets \(\mathcal G'_N,\mathcal G_N\), (5.8), probability | VALID | inputs below |
| Proposition 5.2 (a)–(e) | VALID | inputs below |
| **Sections 4, 5.1, 5.2 as a whole** | **VALID** | inputs below |

**Inputs.** Sections 5.1 and 5.2 use the statements of Lemma 2.1(a), Lemma 2.2 and Proposition 3.3 with (3.6), (3.7), and the elementary bound (3.2). They belong to the other referee, and my verdict takes them as given. I also read their proofs and have no objection. There is no corollary in my part.

## 2. Findings (all editorial)

None of these affects a lemma, a theorem, a constant or an argument.

**E1. Section 0, third bullet (outside my part, but about Theorem 2).** The text says the \(v_j\) are uniformly distributed "in intervals of arbitrary lengths \(2\tau_j\)". Theorem 2 assumes \(0<\tau_j\le2^{-m_0}\). Seriousness: wording only; Section 5.1 treats longer intervals correctly by subdivision.
Corrected text: "…uniformly distributed in intervals of half-lengths \(\tau_j\le2^{-m_0}\), which may be arbitrarily small (longer intervals are first subdivided); no lower bound for \(\tau_j\) is needed except through a weight in the smallness condition."

**E2. Lemma 5.1.** \(m_0\) is chosen after \(C_2\), but the quasi-norm in the lemma contains \(m_0\) (through \(\mathbf g_0\) and \(\|\cdot\|_0\)). There is no circle, because (5.4) holds with the constant \(\max(2,1/c_0)\) and \(\|\cdot\|_0\le\|\cdot\|_*\). A reader has to check this.
Suggested text: "…where \(C_2\) depends on \(K,M,c_0,p_{\max}\) only, in particular not on \(m_0\)."

**E3. (4.21).** Say that Lemma 4.4(b) is used with \(2\chi_{n+1}\) in place of \(\chi\). That gives the factor \(8=4\cdot2\).

**E4. Section 4.1.** The convention for \(t\)-dependent series is stated for \(|\cdot|_\sigma\) "etc."; it is also needed for \([\![\cdot]\!]_\sigma\), in \(\int_0^1(Y\circ\varphi^t_F-Y)dt\) in (4.18).
Suggested text: "…and in the same way \([\![\cdot]\!]_\sigma\) and \(|\cdot|^{\rm mat}_\sigma\)." This convention is essential: for \(s<1\) the quasi-norm of an integral is not bounded by the integral of the quasi-norm. The text uses it correctly.

**E5. Notation.** Several letters are used twice: \(K\) (exponent) and \(K_n\) (cut-off), \(\mathbf K\) and \(\mathcal K\); \(B_n\) (boxes) and \(B\) (component of the torus); \(M\) (exponent) and \(\mathsf M\) (matrix). No ambiguity arises.

## 3. How I worked

- I read the whole text once, then my part three times, slowly, and recomputed every displayed formula by hand. I compared the way 5.1 and 5.2 use Lemma 2.1(a), Lemma 2.2, (3.2), (3.6), (3.7) with their exact statements; they agree.
- I tried to break each lemma with simple examples (Section 9) and ran 17 small numerical tests (Section 10). **The tests are not proof.**
- I made my own derivation of the step I consider most critical (Section 5), and of a bracket estimate (Section 7(a)).
- I did not open the author's working files or the internal reports, neither before nor after forming my opinion.

## 4. Check of Section 4

### 4.1 Quasi-norms

- (4.1): product rule, sup inside the sum over \(i\). Correct.
- (4.2): trivial for \(i\in A\cup\{j\}\); for \(i\in A'\) use \(I_j/I_i=(I_j/I_k)(I_k/I_i)\), and \(k\in A\cup\{j\}\) gives \((I_j/I_k)^{s/2}\le W_j(A)\). Correct.
- (4.3): (4.2) is used with \(A=\operatorname{supp}(l',m')\cup\{k(\iota')\}\). The sup over \(\iota\) stays inside the sum over \(l\). Correct for the matrix and for the product version.
- (4.4): \(e^x\ge ex\) gives \(n\le\frac{3.68}\delta e^{s\delta n}\). Correct.
- (4.6): for fixed \(l,k\) either \(l_k\ne0\) for all \(m\) (use \(h_k\)) or \(l_k=0\) for all \(m\) (use \(f_k\)), so the second inequality even holds with \(e^{s\sigma}\). \(W_k(l,m-\mathbf e_k)=W_k(l,m)\) holds because \(k\) is always included in \(W_k\). Correct.

### 4.2 Lemmas 4.1–4.3

**Lemma 4.1.**
- The order of sums is \(\sum_q\sum_L\sum_{l_1,\dots,l_q}\sup_\iota\sum_m\). The members of \(z\) chosen in the expansion depend on the subset \(S\), but each is bounded by \(\hat u_{l_i}\), which is a sup over all members. So the interchange is allowed.
- The site of each member lies in \(\operatorname{supp}\mu\), so (4.2) applies \(q\) times.
- \(\binom Nq\le(s\delta)^{-q}(1+s\delta)^N\) is the binomial theorem. The matrix and the \(t\)-dependent versions follow in the same way.

**Lemma 4.2.**
- \(c_su\le\frac12s\delta\) is exactly what \(|X|_{\sigma+\delta}\le c_1\delta\) gives.
- The domain \(\sigma\to\sigma+\delta\) is lost once for all orders in \(t\), not once per order. This is important. A Lie series estimated order by order would not close for \(s<1\), because \((q!)^{-s}\) does not compensate \(q^{(1+s)q}\). The recursion in the text avoids this.
- \(|a_k|,|b_k|\le u^{1/s}\le\delta/20\) gives \(T_t(D_\sigma)\subset D_{\sigma+\delta}\) for \(|t|\le1\). The flows really are defined on the stated domains.

**Lemma 4.3.**
- \(c_2=c_1/8\) gives \(c_su\le\frac14s\delta\), which is what Lemma 4.1 needs with \(\delta/2\).
- \(X_{G\circ\varphi}=(D\varphi)^{-1}(X_G\circ\varphi)\) and \((D\varphi^t)^{-1}=(D\varphi^{-t})\circ\varphi^t\) are used on domains where they are defined.
- \(\sum_i(|l_i|^s+m_i^s)\le|(l,m)|\) holds for integers, so the matrix norm of \(Dw\) loses \(8/\delta\) and no dimension.
- The constant in (4.8) is \(960c_s+1536\approx7913\).

### 4.3 Numbers, boxes, Lemma 4.4

- (4.9)–(4.12) are correct. (4.13) follows from the cases \(\tau\ge2^{-m_{n+1}}\) and \(\tau<2^{-m_{n+1}}\).
- **Lemma 4.4(a):** \(\frac32K_{n+1}2^{-m_{n+1}}\le\frac1{12}\chi_{n+1}\), then \(\frac2\chi+\frac1{12}\cdot\frac4\chi\le\frac3\chi\). Correct.
- **Lemma 4.4(b):** the derivative of \(l\cdot\omega\) in the direction \(e=\operatorname{sgn}l\) is at least \(\frac12|l|\), using only the sums over \(i\) for fixed \(j\). Entering faces, area \(\operatorname{vol}(B_n)/(2b_{n,j})\), and \(\#\operatorname{supp}l\le|l|\) are correct. The map \(v\mapsto\omega\) is never inverted. The bound is sharp for \(\omega_j=v_j/2\) with one mode.

### 4.5 Construction

- (4.15): the term \(l=0,m=\mathbf e_j\) of \([\![R_k]\!]\) gives \(\|\eta_j^{(k)}\|_k\le r_k^{10}\), and \(\vartheta=2^{-m_k}\) gives the derivative sum \(\le2^{m_k}r_k^{10}\le2^{-3m_k}\). With (H1) the hypothesis of Lemma 4.4 holds at every step.
- (4.17): \(0.4-0.12375=0.27625>0.27\). Correct.
- \(\{N_n,F\}=-Y\) with the sign convention of (4.5). \(N_n\) itself, whose norm would depend on \(\Lambda\), is never estimated. The formula for \(H_n\circ\varphi\) and \(E\) is an exact identity.
- (4.18)–(4.20) are correct. Restriction to a smaller box costs nothing, by (4.12).
- Degree 0 is multiplied by \(\rho_n^{-1}\), degree 1 by \(1\), degree \(\ge2\) by at most \(\rho_n\).

### 4.6 Measure

- \(\omega^{(n)}\) (as a function on \(B_n\)), \(x_l\) and \(r_n\) are determined by \(B_n\). So, given \(\mathfrak F_n\) on \(G_n\), \(v\) is uniform on \(B_n\) and nothing else is random. (4.21) is a statement about this law and holds on every box \(B_n\subset G_n\) with the same constant.
- (4.22): term by term, by monotone convergence. \(\sup_k\) sits inside \(x_l\).
- \(\rho_n^{-s}(8\cdot2^{-0.2375m_n}+2\cdot2^{-0.27m_n})\le2^{-0.11m_n}\) for large \(m_0\). Iteration with (4.9) gives \(\mathbb E(r_n\mathbf 1_{G_{n-1}})\le2^{-0.43m_n-0.07m_0}\), and Markov gives \(\mathbb P(G_{n-1}\setminus G_n)\le2^{-0.03m_n-0.07m_0}\), which is summable.
- On \(G_{n-1}\) the condition on \(q_n\) is automatic, by (4.20).

### 4.7 Torus

- \(\Psi_{n+1}=\Psi_n\circ\Phi_n\circ\mathcal D_n\) maps \(D_{\sigma_{n+1}}\) into \(\Psi_n(D_{\sigma_n})\). The recursions for \(A^{(n)},B^{(n)}\), (4.23) and the convergence are correct. (b) follows by Fatou.
- (c): \(r_0^{10}\le2^{-5m_0}\) and \(4m_1\ge5m_0\).
- (a): the bootstrap \(|y_n|_\infty\le2Tr_n^{10}\) closes. The Lipschitz constant of \(\Psi_n\) in the sup norm is \(1+\) small, uniformly in \(n\) and \(\Lambda\). The limit of solutions of the fixed system \(H_0\) is a solution.
- (d): \(|l\cdot\omega^{(n)}|\le2^{-2m_n}+2|l|2^{-4m_n}\le2\cdot2^{-2m_n}\), \(g_n(l)=1\), and Lemma 4.4(b) has no restriction on \(|l|\). \(\omega\) is a pointwise limit of Borel functions.
- (e): \(L_{X_F}\alpha_0=d(\alpha_0(X_F)-F)\), \(\mathcal D_n^*\alpha_0=\rho_n\alpha_0\), so \(\Psi_n^*\alpha_0=P_n\alpha_0+dS^{(n)}\) with \(S^{(n)}\) periodic. Correct.

## 5. The most critical step: my own derivation

The most critical step is the control of the postponed terms, (4.21)–(4.22), together with the resulting measure estimate. This is an independent short proof.

Write \(A=2^{m_n}\), \(A'=2^{m_{n+1}}\), \(\chi=\chi_{n+1}\). Let \(B\subset G_n\) be a box of generation \(n\) with half-lengths \(b_j\), \(f=l\cdot\omega^{(n)}\) on \(B\), \(J=\operatorname{supp}l\), \(e=\operatorname{sgn}l\), \(\tau=\min_J\tau_j\).

1. *Probability.* If \(l\), \(0<|l|\le K_{n+1}\), is postponed on \(B_{n+1}(v)\) because of its divisor, then \(|f(v)|<2\chi\), by Lemma 4.4(a). By the hypothesis on \(\omega^{(n)}\), \(D_ef\ge\frac12|l|\). Let \(\Theta(r)=|[-2\chi,2\chi]\cap(-\infty,r]|\in[0,4\chi]\). \(\Theta\circ f\) is Lipschitz with \(D_e(\Theta\circ f)=\mathbf 1_{\{|f|\le2\chi\}}D_ef\) almost everywhere. By the divergence theorem
\[ \tfrac{|l|}2\operatorname{vol}\{|f|\le2\chi\}\le\int_BD_e(\Theta\circ f)\,dv=\int_{\partial B}(\Theta\circ f)(e\cdot\nu)\,dS\le4\chi\sum_{j\in J}\frac{\operatorname{vol}(B)}{2b_j}. \]
Since \(\#J\le|l|\), \(\mathbb P_B(|f|\le2\chi)\le4\chi/\min_Jb_j\). Now \(b_j=\tau_j\) or \(b_j>1/(2A)\), so
\[ \mathbb P_B(l\text{ postponed})\le\min\{1,\ 4\chi\max(1/\tau,2A)\}. \]
2. *Weight times probability.* Let \(g=\max(1,1/(A\tau))\) and \(g'=\max(1,1/(A'\tau))\). Then \(g'\,\mathbb P_B(l\text{ postponed})\le8A\chi\,g\) in all cases:
   - \(\tau\ge1/A\): \(g=g'=1\) and the probability is at most \(8A\chi\).
   - \(1/A'\le\tau<1/A\): \(g'=1\) and the probability is at most \(8\chi/\tau=8A\chi g\).
   - \(\tau<1/A'\): the probability may be 1, but \(g'=(A/A')g\le A\chi g\), because \(1/A'\le\chi\).
3. *Sum over \(l\).* \(x_l\) and \(p(l)\) are constant on \(B\), so \(\mathbb E([\![X_1]\!]\mid\mathfrak F_n)\le8A\chi\sum_lp(l)g_n(l)x_l\le8A\chi\,r_n\). There is no union bound and no counting of the \(l\), hence no dependence on \(N\).
4. *Unscaled variable.* Let \(u_n=2^{-(m_n-m_0)/2}r_n\). The tail \(|l|>K_{n+1}\) and \(E\) contribute at most \(2^{-0.27m_n}r_n\) each. In (4.19) the factor \(\rho_n^{-s}=2^{(m_{n+1}-m_n)/2}\) cancels:
\[ \mathbb E(u_{n+1}\mathbf 1_{G_n}\mid\mathfrak F_n)\le(8\cdot2^{m_n}\chi_{n+1}+2\cdot2^{-0.27m_n})\,u_n\le2^{4-0.2375m_n}u_n . \]
5. *Iteration.* By (4.9), \(\mathbb E(u_n\mathbf 1_{G_{n-1}})\le2^{-m_0/2-0.95(m_n-m_0)+4.95n}\).
6. *Markov.* \(\mathbb P(G_{n-1}\setminus G_n)\le2^{0.4m_n+0.5(m_n-m_0)}\,\mathbb E(u_n\mathbf 1_{G_{n-1}})\le2^{-0.1m_0-0.05(m_n-m_0)+4.95n}\le2^{-0.1m_0-n}\) for \(m_0\ge476\). The sum over \(n\ge1\) is at most \(2^{-0.1m_0}\), which implies the claimed \(2^{-0.07m_0}\).

**What the scheme rests on.** Four exponent inequalities, all strict:

| Mechanism | Inequality |
|---|---|
| Postponed terms, gain by probability | \(4(\frac54\cdot0.99-1)=0.95>0.9=0.4+0.5\) |
| New terms \(E\) | \(4(0.4-\frac54\cdot0.099)=1.105>0.9\) |
| \(Q_n\) | \(0.5>0.4\) |
| Postponed terms with tiny \(\tau\), gain by weight only | \(1-0.5=0.5>0.4\) |

The last line is deterministic. As long as \(2^{-m_n}\ge\tau\), a term of \(R_0\) postponed at every step contributes to \(r_n\) at most \(2^{-0.5(m_n-m_0)}\) times its contribution to \(r_0\), i.e. at most \(2^{-0.5m_n}\), below the threshold \(2^{-0.4m_n}\).

## 6. Check of Sections 5.1 and 5.2

**Section 5.1**
- \(H^{(N)}\circ\Xi\): Lemma 2.1(a) gives (3.5), and Lemma 2.2 gives \(\epsilon\le C|\mu|\) at the radius \(e^{3M+3}R\). So (3.6), (3.7) hold with constants independent of \(N\).
- (5.2) turns \(\mathrm i\dot q_j=\partial_{\bar q_j}\mathcal H\) into (4.5) for \(\varsigma^{-1}\mathcal H\), with the correct signs. \(\varsigma e<1\) makes the square roots analytic on \(D_1\).
- (H1) is exactly Lemma 2.1(a), with \(e_j=j^2\) and \(\zeta_j=\lambda_j^{(N)}-j^2-v_j\).
- Boxes: \(\tau_i=\kappa_i\) or \(2^{-m_0-1}<\tau_i\le2^{-m_0}\). The boxes partition \(\mathcal V_N\), and the conditional law on each is uniform. (5.4) holds with \(\max(2,1/c_0)\).
- **Lemma 5.1, Step 1:** \(\Gamma((1+z)^{1/2})\le1.93\), \(W_k\le2(n_1/k)^{Ms/2}\), \(I_k^{-s}\le2k^{Ms}\). The exponents combine to \((k/n_1)^{Ms/2}\mathcal E^{Ms/2}\). Correct.
- **Step 2:** (5.6) is the term \(k=n_1(\lambda)\) in the three norms of (3.6). Correct.
- **Step 3:** \(\frac{sx(M-3)}2=2\), \(sp_0(1-x)=\frac{M-43}{80}\ge K+5\). The total power of \(n_1\) is \(4+(K+1)-\frac{M-43}{80}\le0\). Correct.
- **Step 4:** \(l(\lambda)=l(\varkappa)\) is independent of \(a\); \(\sum_{a>k}(k/a)^{Ms/2}\le k\le\Pi(\varkappa)\); the final exponent is \(K+1-(K+4)+1=-2\). This is the place where \(\sum_l\sup_k\) is needed. Correct.
- (5.7), (H2), (H3): \(2^{-m_0/2}\le2^{-0.4m_0}\), and \([\![R_0]\!],[\![Q_0]\!]\le[\![\varsigma^{-1}P']\!]\). \(m_0\) and \(\tau_i\) do not depend on \(N\).

**Section 5.2**
- \(\mathbb P(\mathcal V_N\setminus\mathcal G'_N)\le2^{-0.07m_0}\le C|\mu|^{0.014}\). \(n_i,\gamma_i\) depend only on \(l^{(i)}\), \((\tau_j)\), \(\mu\), not on \(N\). The sum over \(i\) is at most \(|\mu|\). Correct.
- **Bounds for \(g\), (5.10):** \((\sum b_l)^{10}\ge\sum b_l^{10}\) and \(p^{10}\ge p\). \(2^{-2m_0}\le C|\mu|^{2/5}\). Correct.
- **Prop. 5.2(a):** \(3\cdot2^{-5m_0}\le C|\mu|\). Correct.
- **(b):** \(R\ge4\) suffices for (3.7). Correct.
- **(c):** \(|\dot{\mathbf q}'_i|\le Ci^{2-M/2}\le Ci^{-3/2}\), then division by \(\lambda_j\ge\frac12j^2\). Correct.
- **(d):** the cases \(n_1(\lambda)\ge j\) and \(n_1(\lambda)<j\) both give \(CI_j^{1/2}j^{3/2}\Pi(\lambda)^{-3/2}\), and the factor \(j^{3/2}\) is absorbed by (3.7). Correct.
- **(e):** \(\alpha'=\varsigma\alpha_0+\sum_kI_kd\theta_k\) in the coordinates (5.2). \(\Xi^*\alpha'-\alpha'\) is closed on a convex set, hence exact. With Theorem 2(e) the action is exactly \(I_j\). Correct.

## 7. Answers to the points of special care

**(a) Quasi-norms, flows, terms \(|q_n|^2f_n(\theta)\).** Correct.
- The algebra property and the behaviour under substitutions hold with constants independent of \(\Lambda\). As a cross-check I derived a direct bracket estimate:
\[ [\![\{G,F\}]\!]_\sigma\le7\,\delta^{-1-s}\,[\![G]\!]_{\sigma+\delta}[\![F]\!]_{\sigma+\delta}\qquad(0<\delta\le1). \]
  Proof: let \(a\) be the contracted mode and \(k\in\operatorname{supp}(l',m')\). By (4.2) \(W_k(l,m)\le W_k(l',m')W_a(l'',m'')\). For fixed \(l''\) take the sup over \(a\) of the \(F\)-factor. The remaining sum is \(\sum_a(|l'_a|+m'_a)=|(l',m')|\le\frac{3.68}\delta e^{s\delta|(l',m')|}\). The case \(k\in\operatorname{supp}(l'',m'')\) is symmetric.
- For \(F=\sum_kI_ky_kf_k(\theta)\) with non-decaying \(f_k\): if \(k\notin\operatorname{supp}l\), only the term \(m=\mathbf e_k\) counts. If \(k_0\in\operatorname{supp}l\), the terms with \(I_k\le I_{k_0}\) carry the factor \((I_k/I_{k_0})^{s/2}\), up to the weight of \(\operatorname{supp}l\), so their sum converges uniformly in \(N\). The other terms are finitely many, independently of \(N\).
- Frequency shifts are needed only in the sup norm over \(j\), and this is what (4.15) gives.

**(b) Parameters.** Correct. Only \(C^1\) is used, with the weight \(\vartheta=2^{-m_n}\). There is no loss of derivatives, because restriction to smaller boxes does not increase the norms. The dependence of \(\zeta_j\) on all \(v_i\) enters only through \(D_e(l\cdot\omega)\ge\frac12|l|\). No constant depends on \(N\) or \(\min\tau_j\), except through \(\mathbf g_0\). Finiteness of \(\Lambda\) is used only qualitatively.

**(c) Postponed terms.**
- Measurability, uniform conditional probability, expectation of the \(s\)-th power sum, Markov and summability are correct (Sections 4.6 and 5 above).
- *A term resonant for infinitely many steps:* on \(G\) we have \(r_n\le2^{-0.4m_n}\) for all \(n\), and \(r_n\) contains the postponed terms after amplification. So \(R_n\to0\), and the dynamical argument in 4.7 needs no divisor condition. Either \(v\) leaves the good set through \(r_n>2^{-0.4m_n}\), or the term is harmless. By (d) the case has probability zero anyway.

**(d) Numbers, order of constants, start.** Correct; see Section 8.

**(e) Section 4.7.** Correct. The flow is linear, \(A,B\) are real analytic with the bounds (b), and the actions are exactly \(I_j\).

**(f) Hypotheses of Theorem 2 for the truncated systems.** Yes. (H1), (H2), (H3) are verified exactly as stated, on every box \(B_0\) and uniformly in \(N\). The other requirements (\(0<\tau_j\le2^{-m_0}\), \(m_0\ge m_*\), \(p_j\ge1\), real series, \(C^1\) coefficients, no constant term) hold by construction.

## 8. Constants

**Order of choice.** No constant is used before it is fixed.
- Section 4: \(s\to c_s\to c_1,c_2,C\text{ of (4.8)}\to m_*\).
- Section 5: \(K,c_0,p_{\max},M\to R=2^{30},\varsigma=2^{-12}\to C(\rho,p_{\max}),C_1,\epsilon_1\to\max(2,1/c_0)\to C_2\to m_0(\mu)\to\tau_i,B_0\to n_i,\gamma_i\).

**Induction hypotheses** at step \(n\): coefficients \(C^1\) on \(B_n\); \(\sum_i\sup|\partial_{v_i}(\omega^{(n)}_j-v_j)|\le\frac12\); \(r_n,q_n\le2^{-0.4m_n}\) on \(G_n\). Each is reproduced. Start: \(r_0\le2^{-0.5m_0}\), \(q_0\le2^{-0.4m_0}\), \(G_0=B_0\).

**Explicit check of all conditions "\(m_0\) large"** with \(c_s=6.643\), \(c_2=4.70\cdot10^{-4}\), \(C=7913\): all hold for \(m_0=40000\) and \(n=0,\dots,300\). In a scan with step 1000 everything holds from 38000. At 37000 only \(m_n\le s\delta_nK_{n+1}\) fails, the condition the text itself calls the most restrictive. The margins grow with \(n\), since \(m_n\) grows geometrically and the losses \(2^{Cn}\) contribute only linearly in \(n\). This agrees with Section 8, item 7 of the text.

## 9. Attempts to break the statements

- **Sharpness of Lemma 4.4(b).** For one mode and \(\omega_1=v_1/2\) the first inequality of the lemma is an equality. The constant is right and cannot be improved.
- **Coincident frequencies.** Could \(\zeta\) make \(\omega_1-\omega_2\) constant? No: with (H1) its derivative in the direction \((1,-1)\) is at least \(2(1-\frac14)>0\).
- **One mode.** \(H=\omega Iy+\varepsilon I\cos\theta\) has the torus \(y=-(\varepsilon/\omega)\cos\theta\). For \(\tau=2^{-m_0}\) the set where (b) fails has probability of the order \(2^{-2m_0}\), far below \(2^{-0.07m_0}\). No contradiction.
- **Tiny \(\tau\).** A term with \(\tau\ll2^{-m_0}\) may be resonant with probability one for many steps. Until \(2^{-m_n}\approx\tau\) its amplitude is amplified by the factor \((2^{-m_0}/\tau)^5\). The weight in (H2) forces the amplitude to be smaller by the factor \((2^{-m_0}/\tau)^{-10}\) from the start. This is sufficient.
- **Many undamped couplings.** \(R_0=\varepsilon\sum_{j<N}I_j\cos(\theta_j-\theta_{j+1})\), \(I_j=1\): \([\![R_0]\!]\) grows like \(N\varepsilon^s\), so the theorem does not apply for \(N\to\infty\). This is as it must be: for suitable \(e_j\) a resonance then occurs somewhere with probability close to one.
- **Replacing \(\sum_l\sup_k\) by \(\sum_l\sum_k\).** Step 4 of Lemma 5.1 then fails, as the text says.

## 10. Numerical tests (evidence only, not proof)

Scripts are in `checks/nls-audit-b`. "Max ratio" is left hand side divided by right hand side; at most 1 is required.

| Script | What was tested | Result |
|---|---|---|
| t1 | all "\(m_0\) large" conditions, explicit constants | hold for \(m_0=40000\), \(n\le300\) |
| t2 | (4.2), (4.3), (4.6), first order of (4.8); 900 random cases | 0 violations |
| t3, t14 | (4.7) up to order 5 and (4.8) up to order 3, at the largest allowed size; t14 with \(I_k\sim k^{-620}\) | 0 violations |
| t4 | brackets of \(\sum_kI_ky_kf_k(\theta)\), \(f_k\) not decaying, \(N=2,\dots,24\) | no growth with \(N\) |
| t5 | Lemma 4.4(b), dependent frequencies, 300 cases | max ratio 0.98 after subtracting 4 standard errors (extremal case) |
| t6 | (4.11), (4.13); 200000 exact cases | 0 violations |
| t7 | iteration of 4.5 and 4.7, two modes, one resonance postponed once | invariance residual \(2^{-321}\) for \(R_0\sim2^{-60}\) |
| t12 | same, three modes, a resonance postponed three times | residual \(2^{-238}\) (truncation \(2^{-260}\)) |
| t8 | (5.5), exponents of Steps 3 and 4 | max ratio 0.40; exponents exact |
| t9 | monomial bound in Prop. 5.2(d) | max ratio 0.0084 |
| t10 | (4.21), (4.22), tiny \(\tau_j\), dependent frequencies | max ratios 0.066, 0.0022 |
| t11 | (H1) for the Dirichlet operator, \(\tau_*=\frac1{30}\) | max 0.011, needed 0.25 |
| t13 | signs in (5.2), (4.5), \(\alpha'\) | deviation \(10^{-15}\) |
| t15 | truncated cubic equation, \(N=2\), true eigenfunctions, \(\mu=2^{-75}\), \(\Xi=\mathrm{id}\) | equation of motion up to \(2^{-318}\), actions equal \(I_j\) up to \(2^{-318}\) |
| t16 | sum over the powers of \(t\) in Lemmas 4.2, 4.3, up to order 40 (one mode) and 12 (two modes) | geometric decay, within the bounds |
| t17 | my bracket estimate of Section 7(a); 367 cases | max ratio 0.10 |

Two limits of these tests:
- t7, t12 and t15 use \(m_0=12\), far below \(m_*\). They test the algebra of the scheme, not the estimates.
- In t12 the parameter value is not in \(G\) (at step 3 the postponed term exceeds the threshold). Only the identities are tested there.

## 11. Limits of this audit

- This is a check by hand with numerical spot checks, not a machine verification.
- Sections 2, 3, 6, 7 were read critically without objection, but they belong to the other referee.
- I did not check the statements on literature and novelty (Sections 0, 8, 9) or the comparison with [A].
- No step was stopped by the platform. Nothing in the repository was changed, and nothing was posted.
