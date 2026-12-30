*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that knew only the statements of three claims, not `NOTE.md`: Claims 1 and 2 are Corollaries 1.1 and 1.2 of `NOTE.md` (there with another bound for the width of the strip), Claim 3 is Theorem 2 of `NOTE.md`. The coordinating AI agent read the text line by line and found no error. Theorems 1, 3 and 4 go beyond the three claims; a third AI agent audited the whole text in a hostile way and found it valid: `AUDIT-OF-INDEPENDENT-PROOF-1.md`. Its corrections, which concern only wording, credit and references in Sections 1 and 11, are made in the text. The text is unrefereed, and no human has checked it. sha256 of the original file: a35859fb70dbadfc49ac2e7eb6be1832e00e3467e34cb356bede30823d07446e; apart from these corrections only the title and one sentence on the files that were read are changed. The programs are in the folder `checks` (names that begin with `proof1-`).*

# Long-time stability of all actions for small solutions of the perturbed cubic NLS on the circle

**Verdict: SOLVED-CLAIM.** Claims 1, 2 and 3 of the task are all true. Claim 1 holds with the explicit value \(a_0(M)=\log(108(M+6))\) (\(M\) an integer). Claim 3 holds in the stronger form with the weights \(\langle n\rangle^2\) in the sum, and with a rate that is uniform in \(F\in P(C_0)\). In addition I prove a result for analytic data in an *arbitrarily narrow* strip, for times \(\varepsilon^{-4}\exp(c\sqrt{\log(1/\varepsilon)})\) (Theorem 4). The proofs are self-contained: they use only Picard–Lindelöf, Gronwall, Cauchy estimates, Young's inequality, the differentiability almost everywhere of Lipschitz functions, and Arzelà–Ascoli.

---

## 1. Setting and results

**Notation.** \(\langle n\rangle=(1+n^2)^{1/2}\); \(\|u\|=\|u\|_1=(\sum_n\langle n\rangle^2|u_n|^2)^{1/2}\) is the \(H^1\) norm; \(|x|_p\) is the norm of \(\ell^p\); \(I_n=|u_n|^2\); \(h_0(u)=\sum_n n^2|u_n|^2\), \(L(u)=\sum_n|u_n|^2\), so that \(\|u\|^2=h_0(u)+L(u)\). The equations are \(i\dot u_n=\partial H/\partial\bar u_n\) with
\[
H=h_0+\frac\lambda2\sum_{n_1+n_2=m_1+m_2}u_{n_1}u_{n_2}\bar u_{m_1}\bar u_{m_2}+F,\qquad \lambda\in\mathbb R\setminus\{0\},\quad F\in P(C_0),
\]
where \(P(C_0)\) is the class of the task: \(F=\sum_{j\ge3}F_{2j}\) is real valued, \(F_{2j}=\sum f_{n,m}u_{n_1}\cdots u_{n_j}\bar u_{m_1}\cdots\bar u_{m_j}\) over \(n,m\in\mathbb Z^j\) with \(\sum n_i=\sum m_i\), and \(|f_{n,m}|\le C_0^j\). We may assume \(C_0\ge1\). Replacing \(f_{n,m}\) by \((f_{n,m}+\overline{f_{m,n}})/2\) changes neither the real valued function \(F\) nor the bound, so we also assume \(f_{m,n}=\overline{f_{n,m}}\).

**The claims.** *Claim 1:* for every \(M\) there is \(a_0(M)\) such that for all \(a>a_0(M)\), \(K_0\), \(F\in P(C_0)\) there are \(\delta>0\), \(C\), \(\varepsilon_0\) with: if \(|u_n(0)|\le K_0\varepsilon e^{-a|n|}\) for all \(n\) and \(0<\varepsilon\le\varepsilon_0\), then \(\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}\) for \(|t|\le\varepsilon^{-M}\). *Claim 2:* the same conclusion for every \(M\), if \(u(0)=\varepsilon v\) with \(v\) in a bounded set of the space of entire functions (\(|v_n|\le K_ae^{-a|n|}\) for every \(a>0\)). *Claim 3:* for every \(S\), \(\sup\{\varepsilon^{-2}\sum_n|I_n(t)-I_n(0)|:\|u(0)\|\le\varepsilon,|t|\le S\varepsilon^{-4}\}\to0\) as \(\varepsilon\to0\).

**Theorem 1.** Let \(M\ge1\) be an integer, \(R\ge1\) and \(B:=108(M+6)\). There are \(C\ge1\) and \(\varepsilon_0\in(0,1)\), depending only on \(M,R,\lambda,C_0\), with the following property. Let \(F\in P(C_0)\), \(0<\varepsilon\le\varepsilon_0\), \(0<\tau<\frac14\), and let \(A\subset\mathbb Z\) be a finite set with
\[
B^{\#A}\le\varepsilon^{-\frac14+\tau}. \tag{1.1}
\]
Let \(\|u(0)\|\le R\varepsilon\). Then the solution is global, and for all \(|t|\le\varepsilon^{-M}\):
\[
\text{(a) if }\sum_{n\notin A}|u_n(0)|^2\le\varepsilon^{2+\frac14},\text{ then }\sum_n|I_n(t)-I_n(0)|\le C(1+\#A)^{1/2}\,\varepsilon^{2+\tau}; \tag{1.2}
\]
\[
\text{(b) if }\sum_{n\notin A}\langle n\rangle^2|u_n(0)|^2\le\varepsilon^{2+\frac14},\text{ then }\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C(1+\#A)^{1/2}a_*\,\varepsilon^{2+\tau},\quad a_*:=\max_{n\in A\cup\{0\}}\langle n\rangle^2. \tag{1.3}
\]

By (1.1), \(\#A\le\log(1/\varepsilon)\), so \((1+\#A)^{1/2}\) is only logarithmic. The theorem covers all small \(H^1\) data with at most \(c(M)\log(1/\varepsilon)\) active modes, wherever these modes are (in (b) at the price of the factor \(a_*\)) and however the energy is distributed among them.

**Corollary 1 (Claim 1).** Let \(M\ge1\) be an integer, \(a>a_0(M):=\log(108(M+6))\), \(K_0>0\), \(F\in P(C_0)\). There are \(\delta>0\), \(C\), \(\varepsilon_0>0\), depending only on \(M,a,K_0,\lambda,C_0\), such that \(|u_n(0)|\le K_0\varepsilon e^{-a|n|}\) for all \(n\) and \(0<\varepsilon\le\varepsilon_0\) imply \(\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}\) for all \(|t|\le\varepsilon^{-M}\). (For real \(M\) use the next integer.)

**Corollary 2 (Claim 2).** Let \(\mathcal V\) be a set of sequences such that for every \(a>0\) there is \(K_a\) with \(|v_n|\le K_ae^{-a|n|}\) for all \(v\in\mathcal V\), \(n\in\mathbb Z\). For \(u(0)=\varepsilon v\), \(v\in\mathcal V\), the conclusion of Corollary 1 holds for every \(M\), with constants depending only on \(M,(K_a)_a,\lambda,C_0\). Moreover there is \(T(\varepsilon)\), with \(\varepsilon^MT(\varepsilon)\to\infty\) for every \(M\), such that \(\sup_{v\in\mathcal V}\sup_{|t|\le T(\varepsilon)}\varepsilon^{-2}\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\to0\) as \(\varepsilon\to0\).

**Theorem 2 (Claim 3, with weights).** For every \(F\in P(C_0)\) and every \(S>0\)
\[
\sup\Big\{\varepsilon^{-2}\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\;:\;\|u(0)\|\le\varepsilon,\ |t|\le S\varepsilon^{-4}\Big\}\longrightarrow0\qquad(\varepsilon\to0).
\]

**Theorem 3 (Claim 3 with a rate).** There are \(C,\varepsilon_0\), depending only on \(\lambda,C_0\), such that for all \(F\in P(C_0)\), \(0<\varepsilon\le\varepsilon_0\), \(\|u(0)\|\le\varepsilon\) and \(t\in\mathbb R\)
\[
\sum_n|I_n(t)-I_n(0)|\le C\varepsilon^2\,\frac{1+\varepsilon^4|t|}{\log(1/\varepsilon)},\qquad
\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2\,\frac{1+\varepsilon^4|t|}{(\log(1/\varepsilon))^{5/44}} .
\]

**Theorem 4 (analytic data in an arbitrary strip).** Let \(a>0\), \(K_0>0\). There are \(c\in(0,1)\), \(C\), \(\varepsilon_0>0\), depending only on \(a,K_0,\lambda,C_0\), such that for all \(F\in P(C_0)\), \(0<\varepsilon\le\varepsilon_0\) and all data with \(|u_n(0)|\le K_0\varepsilon e^{-a|n|}\), \(n\in\mathbb Z\),
\[
\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+c}\qquad\text{for all }|t|\le\varepsilon^{-4}\exp\!\big(c\,(\log\tfrac1\varepsilon)^{1/2}\big).
\]

Theorem 3 implies Theorem 2. So Claim 3 is proved twice, by two different arguments that share the first normal form (Sections 2–4) and, for the weighted sums, the high-mode estimate 9B: a short one by compactness (Section 9), and a quantitative one (Section 10). Claims 1 and 2 need only Sections 2–8.

**Idea.** (a) A polynomial normal form removes the monomials that do not commute with \(h_0\). What remains is \(h_0+\lambda\varepsilon^2(L^2-\frac12|J|_2^2)\) plus terms of size \(\varepsilon^4\) commuting with \(h_0\); here \(J_n=\varepsilon^{-2}I_n\), and, up to a common one and the integers \(n^2\), the angles have the small frequencies \(\lambda\varepsilon^2J_n\). (b) *For times \(\varepsilon^{-M}\) only monomials of bounded degree matter*, so only resonances \(k\cdot J\approx0\) with \(|k|_1\le2r(M)\) matter. A greedy choice produces a subspace \(W\) such that the datum is \(\delta\)-close to \(W^\perp\) and \(K\delta\)-far from all resonances \(k\notin W\). Because Gram determinants of integer vectors are \(\ge1\), this costs only a factor \(\mathrm{const}^{\nu}\) for \(\nu\) active modes (Lemma 5.1), and not \(\nu^{\nu}\) or \(\mathrm{const}^{\nu^2}\); for \(\nu\le c(M)\log(1/\varepsilon)\) this is a small power of \(1/\varepsilon\). (c) A second normal form, with coefficients that are rational in \(J\), removes all monomials with \(k\notin W\). (d) Then the actions can move only along \(W\), and definiteness of \(|J|_2^2\) with conservation of energy confines them. For Claim 3, (b)–(d) are replaced by this argument: in the slow time \(s=\varepsilon^4t\) the actions form a Lipschitz curve whose velocity is a combination of the resonances \(k\) with \(k\cdot J(s)\approx0\), while \(k\cdot J=0\) on a set of times forces \(k\cdot J'=0\) at almost all of these times; hence \(|J'|^2=0\). For Theorems 3 and 4 the resonance analysis is applied only to the \(c\log(1/\varepsilon)\) lowest modes; resonances that involve higher modes move the actions with a small speed \(\varepsilon^4\alpha\) and almost orthogonally to \(J\); on time intervals of length \(\sim\delta/(\varepsilon^4\alpha)\) the actions move by at most \(4\delta\), and one re-centres the normal form after each interval.

---

## 2. Preliminaries

**2A. Index sets and sums.** For nonnegative sequences on \(\mathbb Z\)
\[
|a|_1\le2\|a\|,\qquad \|a^{1}*\cdots*a^{p}\|\le p\,2^{p-1}\|a^{1}\|\cdots\|a^{p}\|, \tag{2.1}
\]
because \(\sum\langle n\rangle^{-2}=\pi\coth\pi<4\), \(\langle n_1+\dots+n_p\rangle\le\sum\langle n_i\rangle\), and \(|b*a^2*\cdots*a^p|_2\le|b|_2|a^2|_1\cdots|a^p|_1\). Let \(\mathcal Z_j=\{(n,m)\in\mathbb Z^j\times\mathbb Z^j:\sum n_i=\sum m_i\}\) and for \((n,m)\in\mathcal Z_j\)
\[
v^{(n,m)}=\prod_{i=1}^jv_{n_i}\bar v_{m_i},\qquad k(n,m)=\sum_{i=1}^j(e_{n_i}-e_{m_i}),\qquad \Omega(n,m)=\sum_{i=1}^j(n_i^2-m_i^2)=\sum_l l^2k_l(n,m).
\]
Then \(k(n,m)\) is an integer vector, \(\sum_lk_l=0\), \(|k|_2\le|k|_1\le2j\), \(k(m,n)=-k(n,m)\). Moreover
\[
\sum_{(n,m)\in\mathcal Z_j}|v^{(n,m)}|\le(2\|v\|)^{2j}. \tag{2.2}
\]
For each position \(i\) the sequence \(l\mapsto\sum_{(n,m)\in\mathcal Z_j,\,m_i=l}|v^{(n,m)}/\bar v_{m_i}|\) (the product without the factor \(\bar v_{m_i}\)) is a convolution of \(2j-1\) sequences \((|v_n|)_n\) or \((|v_{-n}|)_n\), so by (2.1)
\[
\text{its norm }\|\cdot\|\text{ is}\le(2j-1)(2\|v\|)^{2j-2}\|v\|,\ \text{ and the same holds with }n_i\text{ instead of }m_i. \tag{2.3}
\]
By (2.3) and Cauchy–Schwarz
\[
\sum_{(n,m)\in\mathcal Z_j}\sum_{i=1}^j(\langle n_i\rangle^2+\langle m_i\rangle^2)\,|v^{(n,m)}|\le4j^2(2\|v\|)^{2j}. \tag{2.4}
\]

**2B. Hamiltonian formalism.** For \(\Gamma\in\mathbb N\) let \(V_\Gamma=\{v:v_n=0\text{ for }|n|>\Gamma\}\) and let \(\Pi_\Gamma\) be the projection onto it. All functions on \(V_\Gamma\) below are real valued and real analytic on open sets. Put \(X_G=(-i\,\partial G/\partial\bar v_l)_l\); then \(i\dot v_l=\partial G/\partial\bar v_l\) is \(\dot v=X_G(v)\). Put
\[
\{\Psi,G\}:=d\Psi[X_G]=-i\sum_l\Big(\frac{\partial\Psi}{\partial v_l}\frac{\partial G}{\partial\bar v_l}-\frac{\partial\Psi}{\partial\bar v_l}\frac{\partial G}{\partial v_l}\Big),\qquad |\{\Psi,G\}(v)|\le2\|X_\Psi(v)\|\,\|X_G(v)\|, \tag{2.5}
\]
the inequality because \(d\Psi[\xi]=2\,\mathrm{Re}\sum_l\partial_{v_l}\Psi\,\xi_l\). The second expression defines \(\{\Psi,G\}\) also for complex valued functions such as monomials; it is complex bilinear, and \(\{\Psi,G\}=d\Psi[X_G]\) holds for complex valued \(\Psi\) and real valued \(G\). Write \(J_l=J_l(v)=|v_l|^2\). Then \(\{J_l,G\}=2\,\mathrm{Re}(\bar v_l(X_G)_l)\), hence
\[
\sum_l\langle l\rangle^2|\{J_l,G\}(v)|\le2\|v\|\,\|X_G(v)\|. \tag{2.6}
\]
From the definition \(\{J_l,v^{(n,m)}\}=i\,k_l(n,m)v^{(n,m)}\). So for \(C^1\) functions \(g,\tilde g\) of \(J\)
\[
\{g(J),v^{(n,m)}\}=i\,\big(k(n,m)\cdot\nabla g(J)\big)v^{(n,m)},\qquad \{g(J),\tilde g(J)\}=0. \tag{2.7}
\]
In particular \(\{h_0,v^{(n,m)}\}=i\Omega(n,m)v^{(n,m)}\), \(\{L,v^{(n,m)}\}=0\), \(\{|J|_2^2,v^{(n,m)}\}=2i(k(n,m)\cdot J)v^{(n,m)}\). If \(\Phi\) is symplectic with invertible differential, then \(X_{G\circ\Phi}(v)=D\Phi(v)^{-1}X_G(\Phi(v))\); so if \(v(t)=\Phi(w(t))\) with \(w\) of class \(C^1\), then \(\dot v=X_G(v)\) if and only if \(\dot w=X_{G\circ\Phi}(w)\).

**2C. Cauchy problem and truncation.** The truncated system is the Hamiltonian system of \(H|_{V_\Gamma}\). It has the same form as the full one, all indices being restricted to \([-\Gamma,\Gamma]\).

*Lemma 2.1.* There is \(\varepsilon_*>0\), depending only on \(\lambda,C_0\), such that for \(\|u(0)\|\le\eta\le\varepsilon_*\):
(a) for every \(\Gamma\) the truncated system with datum \(\Pi_\Gamma u(0)\) has a global solution \(u^\Gamma\), and \(\|u^\Gamma(t)\|\le2\eta\) for all \(t\);
(b) the full system has a unique solution \(u\in C(\mathbb R;H^1)\) (in the sense of Duhamel's formula), \(\|u(t)\|\le2\eta\), and \(\sup_{|t|\le T}\|u(t)-u^\Gamma(t)\|\to0\) as \(\Gamma\to\infty\) for every \(T\).

*Proof.* Let \(f(u)=\partial(H-h_0)/\partial\bar u\). By (2.2), (2.3) and multilinearity there are \(r_0,\Lambda>0\) (depending on \(\lambda,C_0\)) with \(|(H-h_0)(u)|\le \Lambda\|u\|^4\), \(\|f(u)\|\le \Lambda\|u\|^3\), \(\|f(u)-f(u')\|\le \Lambda\|u-u'\|\) for \(\|u\|,\|u'\|\le r_0\). Let \(3\eta\le r_0\), \(17\Lambda\eta^2<3\).
(a) The truncated system is the ODE \(i\dot u_n=n^2u_n+(\Pi_\Gamma f(u))_n\) on \(V_\Gamma\). \(H\) and \(L\) are conserved, and \(\|u\|^2=L+h_0\); hence \(\|u^\Gamma(t)\|^2\le\|u^\Gamma(0)\|^2+\Lambda\|u^\Gamma(0)\|^4+\Lambda\|u^\Gamma(t)\|^4\) as long as \(\|u^\Gamma(t)\|\le r_0\). At a first time with \(\|u^\Gamma(t)\|=2\eta\) we would get \(4\eta^2\le\eta^2+17\Lambda\eta^4\), which is impossible.
(b) Let \(u\in C([-T,T];H^1)\) be a solution with \(\|u\|\le3\eta\), and \(U(t)=\mathrm{diag}(e^{-in^2t})\), an isometry. Then \(u(t)-u^\Gamma(t)=U(t)(1-\Pi_\Gamma)u(0)-i\int_0^tU(t-s)\big[(1-\Pi_\Gamma)f(u(s))+\Pi_\Gamma(f(u(s))-f(u^\Gamma(s)))\big]ds\). The set \(\{f(u(s)):|s|\le T\}\) is compact in \(H^1\), so \(\sup_s\|(1-\Pi_\Gamma)f(u(s))\|\to0\), and Gronwall gives \(u^\Gamma\to u\) uniformly on \([-T,T]\). Hence \(\|u\|\le2\eta\) on \([-T,T]\). By the contraction principle, from every point of norm \(\le2\eta\) there starts a solution of norm \(\le3\eta\) on a time interval whose length depends only on \(\eta,\Lambda\); so \(u\) extends to all times. If \(\tilde u\) is another solution with the same datum, then by Gronwall \(\tilde u=u\) on every interval around \(0\) on which \(\|\tilde u\|\le r_0\); as \(\|u\|\le2\eta<r_0\), the set of times \(t\) such that \(\tilde u=u\) on \([0,t]\) is open and closed. \(\square\)

Consequently **it suffices to prove the estimates of Theorems 1–4 for truncated solutions, with constants independent of \(\Gamma\)**: the hypotheses pass to \(\Pi_\Gamma u(0)\), and for fixed \(t\) we can let \(\Gamma\to\infty\) because \(\sum\langle n\rangle^2\big||u_n|^2-|u^\Gamma_n|^2\big|\le\|u-u^\Gamma\|(\|u\|+\|u^\Gamma\|)\). *From now on \(\Gamma\) is fixed, all indices are in \([-\Gamma,\Gamma]\), \(\mathbb R^{2\Gamma+1}\) carries the Euclidean norm \(|\cdot|_2\), and no constant depends on \(\Gamma\).*

**2D. Scaling.** \(v=u/\varepsilon\) solves the Hamiltonian system on \(V_\Gamma\) with Hamiltonian \(\varepsilon^{-2}H(\varepsilon v)\), that is
\[
\mathcal H=h_0+\varepsilon^2T_4+\sum_{j\ge3}\varepsilon^{2j-2}F_{2j},\qquad T_4=\frac\lambda2\sum_{n_1+n_2=m_1+m_2}v_{n_1}v_{n_2}\bar v_{m_1}\bar v_{m_2}. \tag{2.8}
\]
If \(\|u(0)\|\le R\varepsilon\le\varepsilon_*\), then \(\|v(t)\|\le2R\) for all \(t\). By (2.2), for \(\|v\|\le5R\) and \(\varepsilon\) small (depending on \(R,\lambda,C_0\)),
\[
|\mathcal H(v)-h_0(v)|\le C(R,\lambda,C_0)\,\varepsilon^2. \tag{2.9}
\]

---

## 3. Hamiltonians whose coefficients are functions of the actions

Fix \(J^0\in\mathbb R^{2\Gamma+1}\) and let \(B_\rho=\{J\in\mathbb C^{2\Gamma+1}:|J-J^0|_2<\rho\}\). For \(j\ge2\) let \(\mathcal P_j(\rho)\) be the set of families \((f_{n,m})\), indexed by the \((n,m)\in\mathcal Z_j\) with entries in \([-\Gamma,\Gamma]\), of bounded holomorphic functions on \(B_\rho\) which are *real*: \(f_{m,n}(J)=\overline{f_{n,m}(\bar J)}\). Put \([F]_\rho=\sup_{(n,m)}\sup_{B_\rho}|f_{n,m}|\). The family defines the real valued function
\[
F(v)=\sum_{(n,m)}f_{n,m}(J(v))\,v^{(n,m)}\qquad\text{on }\{v\in V_\Gamma:|J(v)-J^0|_2<\rho\}.
\]
The same letter denotes the family and the function; norms, degrees and splittings always refer to the family that is given by the construction (a function may have several families). If a real valued function is given by a family that is bounded by \(c\) but not real, then it is also given by the family \(\frac12(f_{n,m}(J)+\overline{f_{m,n}(\bar J)})\), which is real and bounded by \(c\); we always pass to it. Families with constant coefficients are called *constant*; for them \(\rho\) plays no role. For finite sums \(F=\sum_jF_j\), \(F_j\in\mathcal P_j(\rho)\), put \([F]_\rho=\sum_j[F_j]_\rho\). "\(F\) contains only monomials with a property" means that \(f_{n,m}=0\) for all other \((n,m)\). Since \(k(m,n)=-k(n,m)\), the part of a real family with \(\Omega(n,m)=0\), or with \(k(n,m)\) in a given subspace, is a real family.

**Lemma 3.1.** Let \(F=\sum_{2\le j\le D}F_j\), \(F_j\in\mathcal P_j(\rho)\), \(0<\sigma<\rho\), \(\sigma\le1\), \(v\in V_\Gamma\), \(\|v\|\le R_*\). With \(C=C(D,R_*)\):
(a) if \(|J(v)-J^0|_2<\rho\), then \(|F(v)|\le C[F]_\rho\) and \(\sum_l\langle l\rangle^2|\{J_l,F\}(v)|\le C[F]_\rho\);
(b) if \(|J(v)-J^0|_2<\rho-\sigma\), then \(\|X_F(v)\|\le C\sigma^{-1}[F]_\rho\);
(c) if \(|J(v)-J^0|_2<\rho-\sigma\), then \(\|DX_F(v)\|\le C\sigma^{-2}[F]_\rho\) (operator norm with respect to \(\|\cdot\|\)).
For constant families (b) and (c) hold for all \(\|v\|\le R_*\) with \(\sigma=1\).

*Proof.* (a) The first bound is (2.2). By (2.7) \(\{J_l,F\}=\sum i\,k_l(n,m)f_{n,m}(J)v^{(n,m)}\), and \(\sum_l\langle l\rangle^2|k_l(n,m)|\le\sum_i(\langle n_i\rangle^2+\langle m_i\rangle^2)\); use (2.4).
(b) \(i(X_F)_l=\sum f_{n,m}(J)\,\partial v^{(n,m)}/\partial\bar v_l+v_l\sum(\partial f_{n,m}/\partial J_l)(J)\,v^{(n,m)}\). By (2.3) the first sum has norm \(\le\sum_j[F_j]_\rho\,j(2j-1)(2R_*)^{2j-1}\). By Cauchy's estimate \(|\partial f_{n,m}/\partial J_l|\le[F_j]_\rho/\sigma\), so by (2.2) the second term is at most \(|v_l|\,\sigma^{-1}\sum_j[F_j]_\rho(2R_*)^{2j}\).
(c) Differentiate in a direction \(\xi\), \(\|\xi\|=1\). Then \(dJ[\xi]_l=2\,\mathrm{Re}(\bar v_l\xi_l)\), \(|dJ[\xi]|_2\le2R_*\). By Cauchy's estimates, on \(B_{\rho-\sigma}\) we have \(|\nabla f\cdot\eta|\le\sigma^{-1}|\eta|_2[f]_\rho\) and \(|\partial_{J_l}(\nabla f\cdot\eta)|\le4\sigma^{-2}|\eta|_2[f]_\rho\). The product rule gives terms of the five kinds \(f\,D_\xi(\partial v^{(n,m)}/\partial\bar v_l)\), \((\nabla f\cdot dJ[\xi])\,\partial v^{(n,m)}/\partial\bar v_l\), \((\partial_{J_l}f)\xi_lv^{(n,m)}\), \((\partial_{J_l}f)v_lD_\xi v^{(n,m)}\), \(\partial_{J_l}(\nabla f\cdot dJ[\xi])\,v_lv^{(n,m)}\). They are estimated as in (b), with one factor \(v\) in the convolutions replaced by \(\xi\) where necessary; the worst factor is \(\sigma^{-2}\). \(\square\)

**Lemma 3.2.** Let \(F\in\mathcal P_i(\rho)\), \(G\in\mathcal P_j(\rho)\), \(0<\sigma<\rho\). Then \(\{F,G\}=\Theta_1+\Theta_2\) with \(\Theta_1\in\mathcal P_{i+j-1}(\rho)\), \(\Theta_2\in\mathcal P_{i+j}(\rho-\sigma)\) and
\[
[\Theta_1]_\rho\le2ij\,[F]_\rho[G]_\rho,\qquad[\Theta_2]_{\rho-\sigma}\le2(i+j)\sigma^{-1}[F]_\rho[G]_\rho .
\]
If \(F,G\) are constant, then \(\Theta_2=0\) and \(\Theta_1\) is constant. If \(F,G\) contain only monomials with \(\Omega=0\), so do \(\Theta_1,\Theta_2\).

*Proof.* By the product rule and (2.7), \(\{F,G\}=\Theta_1+\Theta_2\) with
\[
\Theta_1=\sum f_{n,m}g_{n',m'}\{v^{(n,m)},v^{(n',m')}\},\qquad
\Theta_2=\sum\big[-if_{n,m}\,(k(n,m)\cdot\nabla g_{n',m'})+ig_{n',m'}\,(k(n',m')\cdot\nabla f_{n,m})\big]v^{(n,m)}v^{(n',m')} .
\]
In \(\Theta_2\) the coefficient at \(((n,n'),(m,m'))\) is the square bracket, and \(|k\cdot\nabla g|\le|k|_2[G]_\rho/\sigma\) on \(B_{\rho-\sigma}\) by Cauchy's estimate, with \(|k(n,m)|_2\le2i\), \(|k(n',m')|_2\le2j\). In \(\Theta_1\), \(\{v^{(n,m)},v^{(n',m')}\}\) is \(-i\) times the sum over the pairs \((p,q)\) with \(n_p=m'_q\) of the monomial obtained from \(v^{(n,m)}v^{(n',m')}\) by deleting \(v_{n_p}\) and \(\bar v_{m'_q}\), plus \(i\) times the sum over the pairs with \(m_p=n'_q\) of the monomial obtained by deleting \(\bar v_{m_p}\) and \(v_{n'_q}\). The remaining index lies in \(\mathcal Z_{i+j-1}\). For fixed \((p,q)\) and a fixed remaining index, \((n,m)\) and \((n',m')\) are determined, because the deleted value is \(n_p=\sum_im_i-\sum_{i\ne p}n_i\) by momentum conservation (and similarly in the second case). So each coefficient of \(\Theta_1\) is a sum of at most \(2ij\) products \(\pm if_{n,m}g_{n',m'}\). \(\Theta_1\) and \(\Theta_2\) are real valued since \(\overline{\{v^{(n,m)},v^{(n',m')}\}}=\{v^{(m,n)},v^{(m',n')}\}\). Finally, in all cases the vector \(k\) of the resulting monomial is \(k(n,m)+k(n',m')\), so \(\Omega\) is additive too. \(\square\)

**Lemma 3.3 (Lie transforms).** Let \(U\subset V_\Gamma\) be open, \(\chi:U\to\mathbb R\) real analytic, \(U',U''\subset U\) open, such that for \(v\in U'\) the solution \(\Phi^s_\chi(v)\) of \(\dot z=X_\chi(z)\), \(z(0)=v\), exists and lies in \(U''\) for \(|s|\le1\), and let \(\|DX_\chi\|\le\frac14\) on \(U''\). Then \(\Phi^s_\chi:U'\to U''\) (\(|s|\le1\)) is symplectic and real analytic, \(\|D\Phi^s_\chi-1\|\le\frac12\), \(\|(D\Phi^s_\chi)^{-1}\|\le2\), and for real analytic \(\Psi\) on \(U\), with \(\mathrm{ad}_\chi\Psi:=\{\Psi,\chi\}\),
\[
\|X_{\Psi\circ\Phi^s_\chi}(v)\|\le2\,\|X_\Psi(\Phi^s_\chi(v))\|, \tag{3.1}
\]
\[
\Psi\circ\Phi^1_\chi=\sum_{i=0}^{i_0}\frac1{i!}\,\mathrm{ad}^i_\chi\Psi+\frac1{i_0!}\int_0^1(1-s)^{i_0}\,(\mathrm{ad}_\chi^{i_0+1}\Psi)\circ\Phi^s_\chi\,ds\qquad(i_0\ge0). \tag{3.2}
\]

*Proof.* The variational equation gives \(\|D\Phi^s_\chi-1\|\le e^{1/4}-1<\frac12\). (3.1) follows from \(X_{\Psi\circ\Phi}=(D\Phi)^{-1}X_\Psi\circ\Phi\). (3.2) is Taylor's formula, because \(\frac d{ds}\Psi\circ\Phi^s_\chi=\{\Psi,\chi\}\circ\Phi^s_\chi\). \(\square\)

---

## 4. First normal form: removal of \(\Omega\ne0\)

**Proposition 4.1.** Let \(p\ge3\) be an integer and \(R\ge1\). There are \(C_1\ge1\), \(\varepsilon_1>0\), depending only on \(p,R,\lambda,C_0\), such that for \(0<\varepsilon\le\varepsilon_1\) there are symplectic real analytic maps \(\Phi_1,\Phi_1^-:\{\|y\|<4R\}\to\{\|y\|<5R\}\) with \(\|\Phi_1(y)-y\|\le C_1\varepsilon^2\), \(\|\Phi_1^-(y)-y\|\le C_1\varepsilon^2\), \(\Phi_1(\Phi_1^-(v))=v\) for \(\|v\|<3R\), and on \(\{\|y\|<4R\}\)
\[
\mathcal H\circ\Phi_1=h_0+h_2+\sum_{j=3}^p\varepsilon^{2j-2}Z_j+\mathcal R_1,\qquad h_2:=\lambda\varepsilon^2\big(L^2-\tfrac12|J|_2^2\big), \tag{4.1}
\]
where the \(Z_j\in\mathcal P_j\) are constant families with \([Z_j]\le C_1\) that contain only monomials with \(\Omega=0\), and \(\|X_{\mathcal R_1}(y)\|\le C_1\varepsilon^{2p}\).

*Proof.* \(C\) denotes constants depending only on \(p,R,\lambda,C_0\). Let \(r_q=5R-(q-2)R/(p-1)\) and \(\mathcal B_q=\{\|y\|<r_q\}\), \(2\le q\le p+1\); so \(r_2=5R\), \(r_{p+1}=4R\). We construct \(\Phi^{(q)}:\mathcal B_q\to\mathcal B_2\) with
\[
\mathcal H\circ\Phi^{(q)}=h_0+\sum_{2\le j<q}\varepsilon^{2j-2}Z_j+\sum_{q\le j\le p}\varepsilon^{2j-2}Y^{(q)}_j+\mathcal R^{(q)}, \tag{4.2}
\]
where \(Z_j,Y_j^{(q)}\in\mathcal P_j\) are constant and bounded by \(C\), \(\Omega=0\) in \(Z_j\), and \(\|X_{\mathcal R^{(q)}}\|\le C\varepsilon^{2p}\) on \(\mathcal B_q\). For \(q=2\) take \(\Phi^{(2)}=\mathrm{id}\), \(Y^{(2)}_2=T_4\), \(Y_j^{(2)}=F_{2j}\), \(\mathcal R^{(2)}=\sum_{j>p}\varepsilon^{2j-2}F_{2j}\); by (2.3) \(\|X_{\mathcal R^{(2)}}\|\le\sum_{j>p}\varepsilon^{2j-2}C_0^j\,2j^2(10R)^{2j-1}\le C\varepsilon^{2p}\) for small \(\varepsilon\).

*Step \(q\to q+1\), \(2\le q\le p\).* Let \(Z_q\) be the part of \(Y_q^{(q)}\) with \(\Omega=0\), and let \(\chi_q\in\mathcal P_q\) have the coefficients \(i\varepsilon^{2q-2}(Y^{(q)}_q)_{n,m}/\Omega(n,m)\) if \(\Omega(n,m)\neq0\), and \(0\) otherwise (a real family). As \(|\Omega|\ge1\), \([\chi_q]\le C\varepsilon^{2q-2}\); by (2.7) \(\{h_0,\chi_q\}=-\varepsilon^{2q-2}(Y_q^{(q)}-Z_q)\). By Lemma 3.1 \(\|X_{\chi_q}\|,\|DX_{\chi_q}\|\le C\varepsilon^2\) on \(\mathcal B_2\). So for small \(\varepsilon\) Lemma 3.3 applies with \(U'=\mathcal B_{q+1}\), \(U=U''=\mathcal B_q\). Let \(Y\) be the sum of the two sums in (4.2) and apply (3.2) with \(i_0=p\) to \(\Psi=h_0+Y\), where \(\mathrm{ad}^i_{\chi_q}h_0=-\varepsilon^{2q-2}\mathrm{ad}^{i-1}_{\chi_q}(Y_q^{(q)}-Z_q)\) for \(i\ge1\). By Lemma 3.2, \(\mathrm{ad}_{\chi_q}\) maps \(\varepsilon^{2j-2}\times\)(constant family in \(\mathcal P_j\) bounded by \(c\)) to \(\varepsilon^{2j'-2}\times\)(constant family in \(\mathcal P_{j'}\) bounded by \(Cc\)), \(j'=j+q-1\). So every term of (3.2) has the form \(\varepsilon^{2j'-2}\times\)(constant family in \(\mathcal P_{j'}\) bounded by \(C\)). The terms \(\mathrm{ad}^i_{\chi_q}Y\), \(i\ge1\), have only \(j'\ge2+(q-1)=q+1\), and \(\mathrm{ad}^{i-1}_{\chi_q}(Y_q^{(q)}-Z_q)\), \(i\ge2\), has \(j'\ge q+(q-1)\ge q+1\). Hence the terms with \(j'<q\) are unchanged, the term with \(j'=q\) is \(Y_q^{(q)}-(Y_q^{(q)}-Z_q)=Z_q\), and the terms with \(q<j'\le p\) define \(Y_{j'}^{(q+1)}\). The finitely many terms with \(j'>p\) have vector fields \(\le C\varepsilon^{2p}\). In the integral, \(\mathrm{ad}^{p+1}_{\chi_q}(h_0+Y)\) contains only terms with \(j'>p\), so by (3.1) its vector field is \(\le C\varepsilon^{2p}\), and so is that of \(\mathcal R^{(q)}\circ\Phi^1_{\chi_q}\). This is (4.2) for \(q+1\), with \(\Phi^{(q+1)}=\Phi^{(q)}\circ\Phi^1_{\chi_q}\).

Let \(\Phi_1=\Phi^1_{\chi_2}\circ\cdots\circ\Phi^1_{\chi_p}\) and \(\Phi_1^-=\Phi^{-1}_{\chi_p}\circ\cdots\circ\Phi^{-1}_{\chi_2}\). The \(\chi_q\) are polynomials with \(\|X_{\chi_q}\|\le C\varepsilon^2\) on \(\mathcal B_2\), so each factor moves the points of \(\{\|y\|<\frac92R\}\) by at most \(C\varepsilon^2\). Hence for small \(\varepsilon\) both maps are defined on \(\{\|y\|<4R\}\) with values in \(\{\|y\|<5R\}\), and for \(\|v\|<3R\) all intermediate points stay in \(\{\|y\|<4R\}\), whence \(\Phi_1(\Phi_1^-(v))=v\) by the group property.

Finally we compute \(Z_2\): \(n_1+n_2=m_1+m_2\) and \(n_1^2+n_2^2=m_1^2+m_2^2\) imply \(\{n_1,n_2\}=\{m_1,m_2\}\). So the part of \(T_4\) with \(\Omega=0\) is \(\frac\lambda2\big(2\sum_{a\ne b}J_aJ_b+\sum_aJ_a^2\big)=\frac\lambda2(2L^2-|J|_2^2)\), that is \(\varepsilon^2Z_2=h_2\). \(\square\)

---

## 5. Geometry of resonances, with a loss that is only exponential in the number of modes

For a subspace \(W\) of \(\mathbb R^{2\Gamma+1}\) let \(P_W\) be the orthogonal projection onto \(W\).

**Lemma 5.1.** Let \(r,K\ge1\) be integers, \(A\subset\mathbb Z\) a finite set, \(J^0\in\mathbb R^{2\Gamma+1}\), \(W_0=\mathrm{span}\{e_n:|n|\le\Gamma,\ n\notin A\}\), \(\delta_0>0\), \(|P_{W_0}J^0|_2\le\delta_0\). There are a subspace \(W\supset W_0\) and a number \(\delta\) with
\[
\delta_0\le\delta\le(K+4r)^{\#A}\delta_0
\]
such that (i) \(|P_WJ^0|_2\le\delta\), and (ii) \(|k\cdot J^0|\ge K\delta\) for every \(k\in\mathbb Z^{2\Gamma+1}\setminus W\) with \(|k|_1\le2r\).

*Proof.* Let \(W_{j-1}\supset W_0\) and \(\delta_{j-1}\) with \(|P_{W_{j-1}}J^0|_2\le\delta_{j-1}\) be constructed. If (ii) holds for \(W_{j-1},\delta_{j-1}\), stop. Otherwise choose \(k_j\in\mathbb Z^{2\Gamma+1}\setminus W_{j-1}\) with \(|k_j|_1\le2r\) and \(|k_j\cdot J^0|<K\delta_{j-1}\), and put
\[
W_j=W_{j-1}+\mathbb Rk_j,\qquad k_j'=k_j-P_{W_{j-1}}k_j\ne0,\qquad\delta_j=\frac{K+4r}{|k_j'|_2}\,\delta_{j-1}.
\]
Since \(|k_j'|_2\le|k_j|_2\le2r\), we have \(\delta_j\ge\delta_{j-1}\). As \(k_j'\cdot J^0=k_j\cdot J^0-k_j\cdot P_{W_{j-1}}J^0\), \(|k_j'\cdot J^0|\le(K+2r)\delta_{j-1}\), and
\[
|P_{W_j}J^0|_2\le|P_{W_{j-1}}J^0|_2+\frac{|k_j'\cdot J^0|}{|k_j'|_2}\le\delta_{j-1}\Big(1+\frac{K+2r}{|k_j'|_2}\Big)\le\delta_{j-1}\frac{K+4r}{|k_j'|_2}=\delta_j,
\]
because \(1\le2r/|k_j'|_2\). As \(\dim W_j/W_0=j\), the procedure stops after \(s\le\#A\) steps (if \(W_s\) is the whole space, (ii) is empty). Let \(W=W_s\), \(\delta=\delta_s=(K+4r)^s\delta_0/\prod_{j\le s}|k_j'|_2\).

Let \(\kappa_j=k_j-P_{W_0}k_j\), that is, \(k_j\) with the entries at \(n\notin A\) replaced by \(0\); this is an integer vector. \(W_{j-1}\) is the orthogonal sum of \(W_0\) and \(\mathrm{span}(\kappa_1,\dots,\kappa_{j-1})\), so \(k_j'\) is the component of \(\kappa_j\) orthogonal to \(\kappa_1,\dots,\kappa_{j-1}\) (Gram–Schmidt), and
\[
\prod_{j=1}^s|k_j'|_2^2=\det\big(\kappa_i\cdot\kappa_j\big)_{1\le i,j\le s}.
\]
This is the Gram determinant of linearly independent integer vectors, hence a positive integer, hence \(\ge1\). So \(\delta\le(K+4r)^s\delta_0\le(K+4r)^{\#A}\delta_0\). \(\square\)

---

## 6. Second normal form: removal of the non-resonant \(k\)

In Sections 6 and 7, \(M\) and \(R\) are as in Theorem 1, \(C\) denotes constants depending only on \(M,R,\lambda,C_0\), "\(\varepsilon\) small" means \(\varepsilon\le\varepsilon_0(M,R,\lambda,C_0)\), and
\[
E=M+6,\qquad p=E,\qquad r=3E,\qquad K=32r,\qquad Q=2E;\qquad\text{so }K+4r=36r=108(M+6)=B. \tag{6.1}
\]
Let \(J^0\in\mathbb R^{2\Gamma+1}\), let \(\mathcal K\subset\mathbb Z^{2\Gamma+1}\) be a set with \(\mathcal K=-\mathcal K\) (the resonant vectors) and \(\delta\) a number with
\[
\varepsilon^{1/4}\le\delta\le1,\qquad|k\cdot J^0|\ge K\delta\ \text{ for all }k\in\mathbb Z^{2\Gamma+1}\setminus\mathcal K\text{ with }|k|_1\le2r. \tag{6.2}
\]
(For \(k=0\) this says \(0\in\mathcal K\).) Families refer to this \(J^0\). Let \(\mathcal D(\rho)=\{y\in V_\Gamma:\|y\|<4R,\ |J(y)-J^0|_2<\rho\}\). For \(J\in B_{8\delta}\) and \(k\in\mathbb Z^{2\Gamma+1}\setminus\mathcal K\), \(|k|_1\le2r\),
\[
|k\cdot J|\ge K\delta-|k|_2\,8\delta\ge32r\delta-16r\delta\ge\delta. \tag{6.3}
\]

**Proposition 6.1.** For \(\varepsilon\) small there are symplectic real analytic maps \(\Phi_2:\mathcal D(\frac92\delta)\to\mathcal D(8\delta)\) and \(\Phi_2^-:\mathcal D(4\delta)\to\mathcal D(\frac92\delta)\) with \(\Phi_2(\Phi_2^-(y))=y\) and \(\sum_l\langle l\rangle^2|J_l(\Phi_2^-(y))-J_l(y)|\le C\varepsilon^{7/4}\) on \(\mathcal D(4\delta)\), such that on \(\mathcal D(\frac92\delta)\)
\[
\mathcal H\circ\Phi_1\circ\Phi_2=h_0+h_2+Z+\mathcal R_2,
\]
where \(Z=\sum_{3\le j\le r}Z_j\), \(Z_j\in\mathcal P_j(5\delta)\), contains only monomials with \(\Omega(n,m)=0\) **and** \(k(n,m)\in\mathcal K\), \([Z]_{5\delta}\le C\varepsilon^4\), and \(\|X_Z\|\le C\varepsilon^2\), \(\|X_{\mathcal R_2}\|\le C\varepsilon^E\) on \(\mathcal D(\frac92\delta)\).

*Proof.* For finite sums \(F=\sum_{j\ge3}F_j\) put \([F]^*_\rho=\sum_j\varepsilon^{-j/3}[F_j]_\rho\). Then
\[
[F]_\rho\le\varepsilon\,[F]^*_\rho;\qquad[F]_\rho\le\varepsilon^E[F]^*_\rho\ \text{ if }F\text{ has only components with }j>r=3E; \tag{6.4}
\]
\[
[\{F,G\}]^*_{\rho-\sigma'}\le C(D)\,\sigma'^{-1}[F]^*_\rho[G]^*_\rho\quad\text{if }0<\sigma'\le1\text{ and }F,G\text{ have only components with }3\le j\le D; \tag{6.5}
\]
(6.5) follows from Lemma 3.2, because \(\varepsilon^{-(i+j-1)/3}\le\varepsilon^{-(i+j)/3}=\varepsilon^{-i/3}\varepsilon^{-j/3}\).

Let \(\sigma=\delta/Q\) and \(\rho_q=8\delta-3(q-1)\sigma\), \(1\le q\le Q+1\), so \(\rho_{Q+1}=5\delta\). By induction on \(q\) we construct symplectic \(\Phi^{(q)}:\mathcal D(\rho_q)\to\mathcal D(8\delta)\) with
\[
\mathcal H\circ\Phi_1\circ\Phi^{(q)}=h_0+h_2+Z^{(q)}+P^{(q)}+\mathcal R^{(q)}\quad\text{on }\mathcal D(\rho_q), \tag{6.6}
\]
where \(Z^{(q)},P^{(q)}\) are finite sums of elements of \(\mathcal P_j(\rho_q)\), \(3\le j\le D_q\) (\(D_q\) depends only on \(M\)), with \(\Omega=0\) in all monomials; \(Z^{(q)}\) contains only monomials with \(j\le r\) and \(k(n,m)\in\mathcal K\); and
\[
[Z^{(q)}]^*_{\rho_q}\le C\varepsilon^3,\qquad[P^{(q)}]^*_{\rho_q}\le C\varepsilon^{3+\frac{q-1}2},\qquad\|X_{\mathcal R^{(q)}}\|\le C\varepsilon^E\text{ on }\mathcal D(\rho_q). \tag{6.7}
\]

*\(q=1\).* \(\Phi^{(1)}=\mathrm{id}\), \(Z^{(1)}=0\), \(\mathcal R^{(1)}=\mathcal R_1\), \(P^{(1)}=\sum_{j=3}^p\varepsilon^{2j-2}Z_j\) from (4.1). Here \([P^{(1)}]^*\le C\sum_{j\ge3}\varepsilon^{2j-2-j/3}\le C\varepsilon^3\), and \(2p\ge E\).

*\(q\to q+1\), \(1\le q\le Q\).* Split \(P^{(q)}=P^>+P^{\mathcal K}+P^\#\): \(P^>\) consists of the components with \(j>r\), \(P^{\mathcal K}\) of the monomials with \(j\le r\), \(k(n,m)\in\mathcal K\), and \(P^\#\) of those with \(j\le r\), \(k(n,m)\notin\mathcal K\); these are real families because \(\mathcal K=-\mathcal K\). Let \(\chi=\chi_q\) be the family
\[
\chi_{n,m}(J)=\frac{P^\#_{n,m}(J)}{i\lambda\varepsilon^2\,k(n,m)\cdot J}\qquad(j\le r,\ k(n,m)\notin\mathcal K).
\]
It is real, and by (6.3) it is holomorphic on \(B_{\rho_q}\) with
\[
[\chi]^*_{\rho_q}\le C\varepsilon^{-2}\delta^{-1}[P^{(q)}]^*_{\rho_q}\le C\delta^{-1}\varepsilon^{1+\frac{q-1}2},\qquad[\chi]_{\rho_q}\le C\varepsilon^2/\delta. \tag{6.8}
\]
By (2.7) \(\{h_2,\chi\}=-\frac{\lambda\varepsilon^2}2\{|J|_2^2,\chi\}=-i\lambda\varepsilon^2\sum(k(n,m)\cdot J)\chi_{n,m}(J)v^{(n,m)}=-P^\#\), and \(\{h_0,\chi\}=\{L,\chi\}=0\).

*The flow of \(\chi\).* It preserves \(h_0+L=\|y\|^2\). By Lemma 3.1(a) and (6.8), \(\sum_l\langle l\rangle^2|\{J_l,\chi\}|\le C\varepsilon^2/\delta\le C\varepsilon^{7/4}\) on \(\mathcal D(\rho_q)\), which is \(<\sigma\) for small \(\varepsilon\) because \(\sigma\ge\varepsilon^{1/4}/Q\). So for \(|s|\le1\) the flow maps \(U'=\mathcal D(\rho_{q+1})=\mathcal D(\rho_q-3\sigma)\) into \(U''=\mathcal D(\rho_q-2\sigma)\) and moves \(J\) by at most \(C\varepsilon^{7/4}\) in the norm \(\sum_l\langle l\rangle^2|\cdot|\). By Lemma 3.1(c) \(\|DX_\chi\|\le C\sigma^{-2}\varepsilon^2/\delta\le C\varepsilon^2/\delta^3\le C\varepsilon^{5/4}\le\frac14\) on \(U''\). So Lemma 3.3 applies with \(U=\mathcal D(\rho_q)\).

*The new Hamiltonian.* Apply (3.2) with \(i_0=Q\) to \(\Psi=h_0+h_2+Z^{(q)}+P^{\mathcal K}+P^\#\). Since \(\mathrm{ad}_\chi(h_0+h_2)=-P^\#\), we get \(\Psi\circ\Phi^1_\chi=h_0+h_2+(Z^{(q)}+P^{\mathcal K})+P^{(q+1)}+\mathcal R'\) with
\[
P^{(q+1)}=-\sum_{i=2}^Q\frac1{i!}\mathrm{ad}_\chi^{i-1}P^\#+\sum_{i=1}^Q\frac1{i!}\mathrm{ad}_\chi^i(Z^{(q)}+P^{\mathcal K}+P^\#),
\]
\[
\mathcal R'=\frac1{Q!}\int_0^1(1-s)^Q\,\Sigma\circ\Phi^s_\chi\,ds,\qquad\Sigma=-\mathrm{ad}^Q_\chi P^\#+\mathrm{ad}_\chi^{Q+1}(Z^{(q)}+P^{\mathcal K}+P^\#).
\]
By (6.5) with \(\sigma'=\sigma/(Q+1)\) and (6.8), each of the at most \(Q+1\) successive applications of \(\mathrm{ad}_\chi\) multiplies \([\cdot]^*\) by at most \(C\delta^{-1}\cdot\delta^{-1}\varepsilon^{1+\frac{q-1}2}\le C\varepsilon^{q/2}\) (as \(\delta^2\ge\varepsilon^{1/2}\)) and decreases the radius by \(\sigma'\). Hence
\[
[P^{(q+1)}]^*_{\rho_q-\sigma}\le C\varepsilon^{q/2}\varepsilon^3,\qquad[\Sigma]^*_{\rho_q-\sigma}\le C\varepsilon^{qQ/2}\varepsilon^3\le C\varepsilon^{E+3}.
\]
By Lemma 3.1(b) (with margin \(\sigma\)), (6.4) and (3.1), on \(\mathcal D(\rho_{q+1})\): \(\|X_{\mathcal R'}\|\le C\sigma^{-1}\varepsilon[\Sigma]^*_{\rho_q-\sigma}\le C\varepsilon^E\) and \(\|X_{P^>\circ\Phi^1_\chi}\|\le C\sigma^{-1}[P^>]_{\rho_q}\le C\varepsilon^{-1/4}\varepsilon^E[P^{(q)}]^*_{\rho_q}\le C\varepsilon^E\). So (6.6) and (6.7) hold for \(q+1\) with \(\Phi^{(q+1)}=\Phi^{(q)}\circ\Phi^1_\chi\), \(Z^{(q+1)}=Z^{(q)}+P^{\mathcal K}\), \(\mathcal R^{(q+1)}=\mathcal R'+(P^>+\mathcal R^{(q)})\circ\Phi^1_\chi\).

*End of the proof.* Let \(\Phi_2\) be the restriction of \(\Phi^{(Q+1)}=\Phi^1_{\chi_1}\circ\cdots\circ\Phi^1_{\chi_Q}\) to \(\mathcal D(\frac92\delta)\), \(Z=Z^{(Q+1)}\), \(\mathcal R_2=P^{(Q+1)}+\mathcal R^{(Q+1)}\). By (6.7) and (6.4) \([Z]_{5\delta}\le C\varepsilon^4\). By Lemma 3.1(b) with margin \(\delta/2\), on \(\mathcal D(\frac92\delta)\): \(\|X_Z\|\le C\delta^{-1}\varepsilon^4\le C\varepsilon^2\) and \(\|X_{P^{(Q+1)}}\|\le C\delta^{-1}\varepsilon[P^{(Q+1)}]^*_{5\delta}\le C\varepsilon^{3/4}\varepsilon^{3+E}\le C\varepsilon^E\).
Let \(\Phi_2^-=\Phi^{-1}_{\chi_Q}\circ\cdots\circ\Phi^{-1}_{\chi_1}\). Each factor preserves \(\|y\|\) and moves \(J\) by at most \(C\varepsilon^{7/4}<\delta/(2Q)\) in the norm \(\sum_l\langle l\rangle^2|\cdot|\). So, starting in \(\mathcal D(4\delta)\), all intermediate points are in \(\mathcal D(\frac92\delta)\subset\mathcal D(\rho_{q+1})\), where all these flows are defined for \(|s|\le1\), and \(\Phi_2(\Phi_2^-(y))=y\) by the group property. \(\square\)

---

## 7. Data with a resonance gap; proof of Theorem 1

**Proposition 7.1 (a resonance gap at scale \(\delta\) implies stability at scale \(\delta\)).** Let (6.1) hold, \(\varepsilon\) small, and let \(v(t)\in V_\Gamma\) be a solution of the system of \(\mathcal H\) with \(\|v(t)\|\le2R\) for all \(t\). Suppose that for \(J^0:=J(v(0))\) there are a subspace \(W\subset\mathbb R^{2\Gamma+1}\) and a number \(\delta\) such that \(|P_WJ^0|_2\le\delta\) and (6.2) holds with \(\mathcal K=W\cap\mathbb Z^{2\Gamma+1}\). Then
\[
|J(v(t))-J(v(0))|_2\le4\delta\qquad\text{for all }|t|\le\varepsilon^{-M}. \tag{7.1}
\]

*Proof.* Let \(y(t)=\Phi_1^-(v(t))\). Then \(\|y(t)-v(t)\|\le C\varepsilon^2\), \(\|y(t)\|<3R\), \(\Phi_1(y(t))=v(t)\), so \(y\) solves the system of \(\mathcal H\circ\Phi_1\) for all \(t\), and
\[
\sum_l\langle l\rangle^2|J_l(v(t))-J_l(y(t))|\le\|v(t)-y(t)\|\,(\|v(t)\|+\|y(t)\|)\le C\varepsilon^2. \tag{7.2}
\]
Consider \(t\ge0\); negative times are treated in the same way. Let \(t_{\rm ex}\) be the supremum of the \(t'\in(0,\varepsilon^{-M}]\) such that \(y(t)\in\mathcal D(4\delta)\) for \(0\le t<t'\). By (7.2) \(|J(y(0))-J^0|_2\le C\varepsilon^2<\delta/20\), so \(t_{\rm ex}>0\). For \(0\le t<t_{\rm ex}\) let \(w(t)=\Phi_2^-(y(t))\in\mathcal D(\frac92\delta)\). Then \(y=\Phi_2(w)\),
\[
\sum_l\langle l\rangle^2|J_l(w(t))-J_l(y(t))|\le C\varepsilon^{7/4}<\delta/20,\qquad|J(w(0))-J^0|_2<\delta/10, \tag{7.3}
\]
and \(w\) solves the system of \(h_0+h_2+Z+\mathcal R_2\).

*(A)* Let \(\xi\in\mathbb R^{2\Gamma+1}\), \(\xi\perp W\), \(|\xi|_2=1\). By (2.7) \(\xi\cdot J\) commutes with \(h_0\) and \(h_2\), and \(\{\xi\cdot J,Z\}=\sum i(\xi\cdot k(n,m))z_{n,m}(J)w^{(n,m)}=0\), since only \(k(n,m)\in W\) occur in \(Z\). So \(\frac d{dt}\xi\cdot J(w)=\{\xi\cdot J,\mathcal R_2\}(w)\), and this is at most \(2\|w\|\|X_{\mathcal R_2}\|\le C\varepsilon^E\) by (2.6). In the same way \(|\frac d{dt}L(w)|=|\{L,\mathcal R_2\}(w)|\le C\varepsilon^E\). As \(t\le\varepsilon^{-M}\) and \(E-M=6\),
\[
|P_{W^\perp}(J(w(t))-J(w(0)))|_2\le C\varepsilon^6,\qquad|L(w(t))-L(w(0))|\le C\varepsilon^6. \tag{7.4}
\]

*(B)* \(Z\) commutes with \(h_0\) because \(\Omega=0\) in \(Z\), and \(h_2\) commutes with \(h_0\). Hence \(\frac d{dt}(h_2+Z)(w)=\{h_2+Z,h_0+\mathcal R_2\}(w)=\{h_2+Z,\mathcal R_2\}(w)\), which by (2.5) is at most \(2(\|X_{h_2}\|+\|X_Z\|)\|X_{\mathcal R_2}\|\le C\varepsilon^{2+E}\); here \(i(X_{h_2})_l=\lambda\varepsilon^2(2L-J_l)w_l\). So \(h_2+Z\) changes by at most \(C\varepsilon^8\). Since \(|Z(w)|\le C\varepsilon^4\) (Lemma 3.1(a)) and \(h_2=\lambda\varepsilon^2(L^2-\frac12|J|_2^2)\), (7.4) gives \(\frac{|\lambda|\varepsilon^2}2\big||J(w(t))|_2^2-|J(w(0))|_2^2\big|\le C\varepsilon^8+C\varepsilon^4\), so
\[
\big||J(w(t))|_2^2-|J(w(0))|_2^2\big|\le C\varepsilon^2. \tag{7.5}
\]

*(C)* Let \(\Delta=J(w(t))-J(w(0))\). Then \(|\Delta|_2^2=|J(w(t))|_2^2-|J(w(0))|_2^2-2J(w(0))\cdot\Delta\), and by (7.3), (7.4)
\[
|J(w(0))\cdot\Delta|\le|P_WJ(w(0))|_2|\Delta|_2+|J(w(0))|_2|P_{W^\perp}\Delta|_2\le\big(|P_WJ^0|_2+\tfrac\delta{10}\big)|\Delta|_2+C\varepsilon^6\le\tfrac{11}{10}\delta|\Delta|_2+C\varepsilon^6 .
\]
With (7.5), \(|\Delta|_2^2\le\frac{11}5\delta|\Delta|_2+C\varepsilon^2\), hence \(|\Delta|_2\le\frac{11}5\delta+C\varepsilon\le\frac{12}5\delta\) for small \(\varepsilon\), as \(\delta\ge\varepsilon^{1/4}\).

By (7.3) \(|J(y(t))-J^0|_2\le\frac\delta{20}+\frac{12}5\delta+\frac\delta{10}<3\delta\) for \(0\le t<t_{\rm ex}\), and \(\|y(t)\|<3R\). By continuity \(y\) cannot leave \(\mathcal D(4\delta)\) before the time \(\varepsilon^{-M}\), so \(t_{\rm ex}=\varepsilon^{-M}\). With (7.2) we get (7.1). \(\square\)

**Proof of Theorem 1.** Let (1.1) hold and let \(u(0)\) satisfy the hypothesis of (a) or of (b). By 2C we may consider a truncated solution; \(v=u^\Gamma/\varepsilon\in V_\Gamma\) satisfies \(\|v(0)\|\le R\), \(\|v(t)\|\le2R\) for all \(t\) (see 2D), and, for \(J^0:=J(v(0))\) and \(W_0=\mathrm{span}\{e_n:|n|\le\Gamma,n\notin A\}\), \(|P_{W_0}J^0|_2\le\sum_{n\notin A}|v_n(0)|^2\le\varepsilon^{1/4}=:\delta_0\). Lemma 5.1 with \(r,K\) from (6.1) gives \(W\) and \(\delta\) with \(|P_WJ^0|_2\le\delta\), (6.2) for \(\mathcal K=W\cap\mathbb Z^{2\Gamma+1}\), and
\[
\varepsilon^{1/4}\le\delta\le B^{\#A}\varepsilon^{1/4}\le\varepsilon^\tau\le1. \tag{7.6}
\]
So (7.1) holds. Let \(d_n=J_n(v(t))-J_n(v(0))\), \(|t|\le\varepsilon^{-M}\).

(b) By (7.1) and Cauchy–Schwarz \(\sum_{n\in A}\langle n\rangle^2|d_n|\le4a_*(\#A)^{1/2}\delta\). As \(\mathcal H\) and \(L\) are conserved, (2.9) gives \(|\sum_n\langle n\rangle^2d_n|=\big|\|v(t)\|^2-\|v(0)\|^2\big|\le C\varepsilon^2\). As \(J_n\ge0\), \(|d_n|\le d_n+2J_n(v(0))\), so
\[
\sum_{n\notin A}\langle n\rangle^2|d_n|\le\sum_{n\notin A}\langle n\rangle^2d_n+2\sum_{n\notin A}\langle n\rangle^2J_n(v(0))\le C\varepsilon^2+4a_*(\#A)^{1/2}\delta+2\varepsilon^{1/4}.
\]
Hence \(\sum_n\langle n\rangle^2|d_n|\le8a_*(\#A)^{1/2}\delta+2\varepsilon^{1/4}+C\varepsilon^2\le C(1+\#A)^{1/2}a_*\varepsilon^\tau\) by (7.6). Multiply by \(\varepsilon^2\) and let \(\Gamma\to\infty\).

(a) The same argument without the weights, with \(\sum_nd_n=L(v(t))-L(v(0))=0\) instead of the energy, gives \(\sum_n|d_n|\le8(\#A)^{1/2}\delta+2\varepsilon^{1/4}\). \(\square\)

---

## 8. Proof of the corollaries

**Corollary 1.** Let \(b=\log B=a_0(M)\), \(a>b\), \(\tau:=\frac{a-b}{8(a+b)}\in(0,\frac18)\). Then \((\frac14-\tau)\frac ab-\frac14-\tau=\frac{a-b}{4b}-\tau\frac{a+b}b=\frac{a-b}{8b}>0\). For \(\varepsilon\) small let \(N\ge0\) be the largest integer with \(B^{2N+1}\le\varepsilon^{-1/4+\tau}\), and let \(A=\{n:|n|\le N\}\), \(\#A=2N+1\). Then \(B^{2N+3}>\varepsilon^{-1/4+\tau}\), i.e. \(2(N+1)b>(\frac14-\tau)\log\frac1\varepsilon-b\), so \(e^{-2a(N+1)}\le e^a\varepsilon^{(\frac14-\tau)a/b}\le e^a\varepsilon^{\frac14+\tau}\). For \(n=N+1+l\), \(l\ge0\), \(\langle n\rangle^2\le2n^2\le2(N+1)^2(1+l)^2\). Hence
\[
\sum_{|n|>N}\langle n\rangle^2|u_n(0)|^2\le4K_0^2\varepsilon^2(N+1)^2e^{-2a(N+1)}\sum_{l\ge0}(1+l)^2e^{-2al}\le C(a,K_0)(N+1)^2\varepsilon^{2+\frac14+\tau}\le\varepsilon^{2+\frac14}
\]
for \(\varepsilon\) small, as \(N\le\log(1/\varepsilon)\). Also \(\|u(0)\|\le R\varepsilon\) with \(R=\max(1,K_0(\sum\langle n\rangle^2e^{-2a|n|})^{1/2})\). Theorem 1(b) bounds the sum by \(C(2N+2)^{1/2}(1+N^2)\varepsilon^{2+\tau}\le C\varepsilon^{2+\tau/2}\). So the claim holds with \(\delta=\tau/2\). \(\square\)

**Corollary 2.** Given \(M\), apply Corollary 1 with \(a=a_0(M)+1\), \(K_0=K_a\). For the last statement: for every integer \(M\ge1\) there is \(\varepsilon_M>0\) such that for \(\varepsilon\le\varepsilon_M\), \(v\in\mathcal V\), \(|t|\le\varepsilon^{-M}\) the sum is at most \(\varepsilon^2/M\); we may take \(\varepsilon_M\) strictly decreasing to \(0\). Let \(T(\varepsilon)=\varepsilon^{-M}\) for \(\varepsilon_{M+1}<\varepsilon\le\varepsilon_M\). \(\square\)

---

## 9. Proof of Theorem 2 by compactness

**9A. Set-up.** Use Sections 2–4 with \(R=1\), \(p=3\); \(C\) depends only on \(\lambda,C_0\). Let \(\|u(0)\|\le\varepsilon\), \(\varepsilon\) small, \(v=u^\Gamma/\varepsilon\), \(y(t)=\Phi_1^-(v(t))\). As before \(\|y(t)\|<3\), (7.2) holds, and \(y\) solves the system of \(h_0+h_2+\varepsilon^4Z_3+\mathcal R_1\), \(\|X_{\mathcal R_1}\|\le C\varepsilon^6\), \(Z_3=\sum_{(n,m)\in\mathrm{Res}}z_{n,m}y^{(n,m)}\), \(|z_{n,m}|\le C\), where \(\mathrm{Res}=\{(n,m)\in\mathcal Z_3:\Omega(n,m)=0\}\). By (2.7), (2.6) and Lemma 3.1(a), along \(y\)
\[
\frac d{dt}J_l=\varepsilon^4\!\!\sum_{(n,m)\in\mathrm{Res}}\!\!i\,k_l(n,m)z_{n,m}y^{(n,m)}+\{J_l,\mathcal R_1\},\qquad\sum_l\langle l\rangle^2|\{J_l,\mathcal R_1\}|\le C\varepsilon^6,\qquad\sum_l\langle l\rangle^2\Big|\frac d{dt}J_l\Big|\le C\varepsilon^4. \tag{9.1}
\]

**9B. High modes.** *For every integer \(N\ge1\), along \(y\): \(\ \sum_{|l|>N}\langle l\rangle^2|\frac d{dt}J_l|\le C\varepsilon^4(N^{-1/4}+\varepsilon^2)\).*

*Proof.* Let \((n,m)\in\mathrm{Res}\) with \(k_l(n,m)\ne0\) for some \(|l|>N\), and let \(\mu_1\ge\dots\ge\mu_6\) be the decreasing rearrangement of \(|n_1|,|n_2|,|n_3|,|m_1|,|m_2|,|m_3|\). We claim \(\mu_3\ge\sqrt N/2\). Suppose \(\mu_3<\sqrt N/2\). We have \(\mu_1\ge|l|>N\); by symmetry let \(\mu_1=|n_1|\). If \(\mu_2\) were also the modulus of some \(n_i\), \(i\neq1\), then \(m_1^2+m_2^2+m_3^2\le3\mu_3^2<N<n_1^2\), contradicting \(\Omega=0\). So, say, \(\mu_2=|m_1|\), and the other four entries have modulus \(\le\mu_3\). If \(n_1=m_1\), then \(k(n,m)=e_{n_2}+e_{n_3}-e_{m_2}-e_{m_3}\) vanishes at all \(|l|>N\): contradiction. If \(m_1=-n_1\), then \(2N<2|n_1|=|m_2+m_3-n_2-n_3|\le4\mu_3<2\sqrt N\): contradiction. If \(|m_1|\ne|n_1|\), then \(N<|n_1|+|m_1|\le|n_1^2-m_1^2|=|m_2^2+m_3^2-n_2^2-n_3^2|\le2\mu_3^2<N/2\): contradiction.

By momentum conservation \(\mu_1\le5\mu_2\), so \(\langle\mu_1\rangle\le5\langle\mu_2\rangle\) and \(\sum_l\langle l\rangle^2|k_l|\le6\langle\mu_1\rangle^2\le30\langle\mu_1\rangle\langle\mu_2\rangle\). Hence the contribution of \(Z_3\) is at most \(C\varepsilon^4\) times the sum of \(\langle\mu_1\rangle\langle\mu_2\rangle|y^{(n,m)}|\) over the \((n,m)\in\mathcal Z_3\) with \(\mu_3\ge\sqrt N/2\). There are at most 120 choices of the positions of \(\mu_1,\mu_2,\mu_3\) among the six entries. For each choice, fix the entries at the other four positions; the entries at the first two positions then satisfy one linear relation (their sum or their difference is given), and by Cauchy–Schwarz the sum over them of \(\langle\cdot\rangle|y_\cdot|\langle\cdot\rangle|y_\cdot|\) is \(\le\|y\|^2\). So each choice contributes at most \(\|y\|^2|y|_1^3\sum_{|c|\ge\sqrt N/2}|y_c|\le C\big(\sum_{|c|\ge\sqrt N/2}\langle c\rangle^{-2}\big)^{1/2}\le CN^{-1/4}\). The contribution of \(\mathcal R_1\) is \(\le C\varepsilon^6\) by (9.1). \(\square\)

**9C. Compactness.** Suppose Theorem 2 is false for some \(F,S\). Then there are \(c>0\), \(\varepsilon_j\to0\), data \(u^j(0)\) with \(\|u^j(0)\|\le\varepsilon_j\) and \(|t_j|\le S\varepsilon_j^{-4}\) with \(\varepsilon_j^{-2}\sum\langle n\rangle^2|I_n(t_j)-I_n(0)|\ge4c\). By Lemma 2.1 there are \(\Gamma_j\) such that the truncated solutions satisfy this with \(3c\). Let \(y^j\) be the functions of 9A. By (7.2), for large \(j\), \(\sum_l\langle l\rangle^2|J_l(y^j(t_j))-J_l(y^j(0))|\ge2c\). By 9B the part \(|l|>N\) of this sum is at most \(CS(N^{-1/4}+\varepsilon_j^2)\); fix \(N\) such that this is \(\le c\) for large \(j\). Then the part \(|l|\le N\) is \(\ge c\), and after passing to a subsequence there are a fixed index \(l_*\) and \(c'>0\) with
\[
|J_{l_*}(y^j(t_j))-J_{l_*}(y^j(0))|\ge c'\qquad\text{for all }j. \tag{9.2}
\]
Let \(\mathcal J^j(s)=J(y^j(s/\varepsilon_j^4))\in\ell^1(\mathbb Z)\), \(|s|\le S\) (entries \(0\) for \(|l|>\Gamma_j\)). By (9.1) these curves are Lipschitz in \(\ell^1\) with a common constant \(C\). They take values in \(\{x\in\ell^1:x_l\ge0,\ \sum\langle l\rangle^2x_l\le9\}\), which is compact in \(\ell^1\). By Arzelà–Ascoli a subsequence converges in \(\ell^1\), uniformly on \([-S,S]\), to a Lipschitz curve \(\mathcal J\), and we may assume \(\varepsilon_j^4t_j\to s_*\). By (9.2) \(\mathcal J_{l_*}(s_*)\ne\mathcal J_{l_*}(0)\). **We show that \(\mathcal J\) is constant**, which is a contradiction.

*A set of full measure.* For an integer vector \(k\) of finite support, \(k\cdot\mathcal J\) is a Lipschitz function of \(s\). At a non-isolated point of its zero set at which it is differentiable, its derivative vanishes; the isolated points of the zero set are countably many. As there are countably many \(k\), for almost every \(s\in(-S,S)\):
\[
\text{all }\mathcal J_l\text{ are differentiable at }s,\text{ and }(k\cdot\mathcal J)'(s)=0\text{ for every }k\text{ with }k\cdot\mathcal J(s)=0. \tag{9.3}
\]

*The derivative.* Fix such an \(s\). For \((n,m)\in\mathrm{Res}\) let \(\eta^j_{n,m}(s')=(y^j)^{(n,m)}(s'/\varepsilon_j^4)\), \(k=k(n,m)\). By (2.7) \(\{y^{(n,m)},h_0\}=0\) and \(\{y^{(n,m)},h_2\}=i\lambda\varepsilon^2(k\cdot J)y^{(n,m)}\), and the derivative of \(y^{(n,m)}\) in the direction \(\varepsilon^4X_{Z_3}+X_{\mathcal R_1}\) is \(O(\varepsilon^4)\), as \(|y_l|\le3\). So
\[
\frac d{ds'}\eta^j_{n,m}=i\lambda\varepsilon_j^{-2}(k\cdot\mathcal J^j)\,\eta^j_{n,m}+g^j,\qquad|g^j|\le C,\quad|\eta^j_{n,m}|\le C. \tag{9.4}
\]
Suppose \(k\cdot\mathcal J(s)\ne0\). There are \(h(k)>0\), \(\kappa>0\) such that for \(0<h\le h(k)\) and large \(j\) we have \(|k\cdot\mathcal J^j|\ge\kappa\) on \([s,s+h]\). Dividing (9.4) by \(i\lambda\varepsilon_j^{-2}k\cdot\mathcal J^j\) and integrating by parts (\(k\cdot\mathcal J^j\) is Lipschitz with constant \(6C\)), we get
\[
\int_s^{s+h}\eta^j_{n,m}\,ds'=O(\varepsilon_j^2)\Big(\frac1\kappa+\frac h{\kappa^2}+\frac h\kappa\Big)\to0\qquad(j\to\infty). \tag{9.5}
\]
From (9.1), \(\mathcal J^j_l(s+h)-\mathcal J^j_l(s)=\sum_{(n,m)\in\mathrm{Res}}i\,k_l(n,m)\,z^j_{n,m}\int_s^{s+h}\eta^j_{n,m}ds'+O(\varepsilon_j^2h)\). Here
\[
\Big|z^j_{n,m}\int_s^{s+h}\eta^j_{n,m}\Big|\le Ch\,b_{n,m},\qquad b_{n,m}:=\prod_{i=1}^3\langle n_i\rangle^{-1}\langle m_i\rangle^{-1},\qquad\sum_{(n,m)\in\mathcal Z_3}b_{n,m}<\infty, \tag{9.6}
\]
because \(|y_l|\le3/\langle l\rangle\), and the last sum is a 6-fold convolution at \(0\) of the sequence \(\langle\cdot\rangle^{-1}\in\ell^{6/5}\) (Young: \(6\cdot\frac56=5=6-1\)). Take \(h_i\downarrow0\) and, by a diagonal procedure, a subsequence of \(j\) along which \(z^j_{n,m}\int_s^{s+h_i}\eta^j_{n,m}\to\beta^i_{n,m}\) for all \((n,m)\) and \(i\). By dominated convergence \(\mathcal J_l(s+h_i)-\mathcal J_l(s)=\sum i\,k_l(n,m)\beta^i_{n,m}\), with \(|\beta^i_{n,m}|\le Ch_ib_{n,m}\), and by (9.5) \(\beta^i_{n,m}=0\) if \(k(n,m)\cdot\mathcal J(s)\ne0\) and \(h_i\le h(k(n,m))\). Divide by \(h_i\), pass to a subsequence with \(\beta^i_{n,m}/h_i\to\beta_{n,m}\) for all \((n,m)\), and use dominated convergence again:
\[
\mathcal J_l'(s)=\sum_{\substack{(n,m)\in\mathrm{Res}\\k(n,m)\cdot\mathcal J(s)=0}}i\,k_l(n,m)\beta_{n,m}\quad\text{for all }l,\qquad\sum|\beta_{n,m}|<\infty. \tag{9.7}
\]

*Conclusion.* The numbers \(\mathcal J_l'(s)\) are bounded in \(l\). So we may multiply (9.7) by \(\mathcal J_l'(s)\) and sum over \(l\), and by (9.3)
\[
\sum_l|\mathcal J_l'(s)|^2=\sum_{\substack{(n,m)\in\mathrm{Res}\\k(n,m)\cdot\mathcal J(s)=0}}i\,\beta_{n,m}\,(k(n,m)\cdot\mathcal J)'(s)=0 .
\]
So \(\mathcal J_l'=0\) almost everywhere for every \(l\), and the Lipschitz functions \(\mathcal J_l\) are constant. \(\square\)

---

## 10. Re-centring: proof of Theorems 3 and 4

In this section Section 6 is used with \(M=5\), that is \(E=11\), \(r=33\), \(K=32r\), \(Q=22\), \(B=36r\); these are now absolute constants. \(C\) and \(c_1\) denote constants depending only on \(R,\lambda,C_0\), and "\(\varepsilon\) small" means \(\varepsilon\le\varepsilon_0(R,\lambda,C_0)\). For \(x>0\) let \(\mathcal T_x(v)=\sum_{|l|\ge x}\langle l\rangle^2|v_l|^2\). As \(\sum_{|l|\ge x}\langle l\rangle^{-2}\le4/x\),
\[
\sum_{|l|\ge x}|v_l|\le2x^{-1/2}\,\mathcal T_x(v)^{1/2}. \tag{10.1}
\]
Let \(N\ge1\) be an integer. We call \(k\in\mathbb Z^{2\Gamma+1}\) *high* if \(k_l\ne0\) for some \(|l|>N\), and *low* otherwise.

**10A. High monomials.** *Lemma 10.1.* Let \(3\le j\le r\), \((n,m)\in\mathcal Z_j\), \(\Omega(n,m)=0\), \(k(n,m)\) high, and let \(\mu_1\ge\dots\ge\mu_{2j}\) be the decreasing rearrangement of the moduli of the \(2j\) entries of \((n,m)\). Then \(\mu_2\ge N/(2r)\) and \(\mu_3\ge\sqrt N/r\). Consequently, for \(\|w\|\le4R\),
\[
\sum|k(n,m)|_1\,|w^{(n,m)}|\le C\,N^{-5/4}\,\mathcal T_{N/2r}(w)\,\mathcal T_{\sqrt N/r}(w)^{1/2}, \tag{10.2}
\]
where the sum is over all these \((n,m)\) and all \(3\le j\le r\).

*Proof.* We have \(\mu_1>N\), and \(\mu_1\le(2j-1)\mu_2\) by momentum conservation; so \(\mu_2\ge N/(2r)\). Suppose \(\mu_3<\sqrt N/r\), and by symmetry let \(\mu_1=|n_1|\). If \(\mu_2\) is the modulus of another \(n_i\), then \(\sum_im_i^2\le j\mu_3^2<N<n_1^2\), contradicting \(\Omega=0\). So let \(\mu_2=|m_1|\); all other entries have modulus \(\le\mu_3\). If \(n_1=m_1\), these two entries cancel in \(k(n,m)\), and \(k(n,m)\) is not high. If \(m_1=-n_1\), momentum conservation gives \(2N<2|n_1|\le(2j-2)\mu_3<2\sqrt N\), a contradiction. If \(|m_1|\ne|n_1|\), then \(N<|n_1|+|m_1|\le|n_1^2-m_1^2|\le(j-1)\mu_3^2<N\), a contradiction. For (10.2) fix \(j\) and the positions of \(\mu_1,\mu_2,\mu_3\), use \(|k(n,m)|_1\le2r\), and sum over all values of the entries, dropping the conservation laws: by (10.1) and (2.1) the sum is at most \(C\big(\sum_{|l|\ge N/2r}|w_l|\big)^2\big(\sum_{|l|\ge\sqrt N/r}|w_l|\big)\|w\|^{2j-3}\). \(\square\)

**10B. The main estimate.** *Proposition 10.2.* Let \(\varepsilon\) be small, let \(N\ge1\) be an integer with \(B^{2N+1}\le\varepsilon^{-1/8}\), and let \(v(t)\in V_\Gamma\) be a solution of the system of \(\mathcal H\) with \(\|v(t)\|\le2R\) for all \(t\). Let \(t_0<t_1\) and \(\alpha\ge\varepsilon^{1/2}\) be such that
\[
N^{-5/4}\,\mathcal T_{N/2r}(v(t))\,\mathcal T_{\sqrt N/r}(v(t))^{1/2}\le\alpha\qquad\text{for }t_0\le t\le t_1. \tag{10.3}
\]
Then
\[
|J(v(t))-J(v(t_0))|_2\le C\big(\varepsilon^4\alpha\,(t-t_0)+\varepsilon^{1/8}\big)\qquad\text{for }t_0\le t\le t_1. \tag{10.4}
\]

*Proof. One step.* We first show that there are \(c_1\in(0,1]\), depending only on \(R,\lambda,C_0\), and \(\delta\in[\varepsilon^{1/4},\varepsilon^{1/8}]\) (depending on \(v(t_0)\)) such that
\[
|J(v(t))-J(v(t_0))|_2\le4\delta\qquad\text{for all }t\in[t_0,t_1]\text{ with }t-t_0\le c_1\delta/(\varepsilon^4\alpha). \tag{10.5}
\]
All constants \(C\) in this step are independent of \(c_1\in(0,1]\); \(c_1\) is chosen after them, and \(\varepsilon_0\) after \(c_1\). The system is autonomous, so let \(t_0=0\). Let \(J^0=J(v(0))\). Apply Lemma 5.1 in the space \(\mathrm{span}\{e_l:|l|\le\min(N,\Gamma)\}\) to the restriction of \(J^0\) to \(|l|\le N\), with \(A=\{|l|\le N\}\), hence \(W_0=\{0\}\), and with \(\delta_0=\varepsilon^{1/4}\). We get a subspace \(W\) consisting of vectors supported in \(|l|\le N\), and \(\delta\) with \(\varepsilon^{1/4}\le\delta\le B^{2N+1}\varepsilon^{1/4}\le\varepsilon^{1/8}\), such that \(|P_WJ^0|_2\le\delta\) and \(|k\cdot J^0|\ge K\delta\) for all low \(k\in\mathbb Z^{2\Gamma+1}\setminus W\) with \(|k|_1\le2r\). Let \(\mathcal K\) be the set of the integer vectors \(k\) that are either low and in \(W\), or high with \(|k\cdot J^0|<K\delta\). Then \(\mathcal K=-\mathcal K\) and (6.2) holds, so Proposition 6.1 applies.

Define \(y,w,t_{\rm ex}\) as in the proof of Proposition 7.1, but with \(\min(t_1,c_1\delta/(\varepsilon^4\alpha))\) in place of \(\varepsilon^{-M}\); this number is at most \(\varepsilon^{-5}\). Then (7.2), (7.3), \(|L(w(t))-L(w(0))|\le C\varepsilon^6\) and (7.5) hold for \(0\le t<t_{\rm ex}\) with the same proofs, since these use only that \(Z\) commutes with \(h_0\) and \(L\). By (2.7), \(\frac d{dt}J(w)=\Sigma_W+\Sigma_h+\Sigma_{\mathcal R}\), where \(\Sigma_W\) and \(\Sigma_h\) are the sums of \(i\,k(n,m)z_{n,m}(J(w))w^{(n,m)}\) over the monomials of \(Z\) with \(k(n,m)\in W\) and with high \(k(n,m)\), respectively, and \(\Sigma_{\mathcal R}=(\{J_l,\mathcal R_2\}(w))_l\). Let \(\Delta=J(w(t))-J(w(0))=\Delta_W+\Delta_h+\Delta_{\mathcal R}\) be the corresponding decomposition of the integral over \([0,t]\). Then \(\Delta_W\in W\), and \(|\Delta_{\mathcal R}|_1\le C\varepsilon^{E-5}=C\varepsilon^6\) by (2.6).

By (7.2) and (7.3) \(\mathcal T_x(w)\le \mathcal T_x(v)+C\varepsilon^{7/4}\) for all \(x\). So by (10.2), \([Z]_{5\delta}\le C\varepsilon^4\), (10.3) and \(\alpha\ge\varepsilon^{1/2}\), the sum of the absolute values of the terms of \(\Sigma_h\) satisfies
\[
\sum_{k(n,m)\text{ high}}|k(n,m)|_1|z_{n,m}(J(w))||w^{(n,m)}|\le C\varepsilon^4(\alpha+\varepsilon^{7/8})\le C\varepsilon^4\alpha,\qquad\text{hence }|\Delta_h|_1\le C\varepsilon^4\alpha t\le Cc_1\delta. \tag{10.6}
\]
If \(k=k(n,m)\) is high and occurs in \(Z\), then \(|k\cdot J(w(0))|\le|k\cdot J^0|+2r\,\delta/10\le2K\delta\) by (7.3). So (10.6) also gives \(|J(w(0))\cdot\Delta_h|\le C\delta\,\varepsilon^4\alpha t\le Cc_1\delta^2\). Since \(\Delta_W\in W\),
\[
|J(w(0))\cdot\Delta|\le|P_WJ(w(0))|_2|\Delta_W|_2+Cc_1\delta^2+C\varepsilon^6\le\tfrac{11}{10}\delta\,(|\Delta|_2+Cc_1\delta+C\varepsilon^6)+Cc_1\delta^2+C\varepsilon^6 .
\]
As \(|\Delta|_2^2=|J(w(t))|_2^2-|J(w(0))|_2^2-2J(w(0))\cdot\Delta\), (7.5) yields \(|\Delta|_2^2\le\frac{11}5\delta|\Delta|_2+Cc_1\delta^2+C\varepsilon^2\). If \(c_1\) is chosen small enough (depending only on \(R,\lambda,C_0\)), then \(|\Delta|_2\le\frac{12}5\delta\) for small \(\varepsilon\). Now (10.5) follows as at the end of the proof of Proposition 7.1.

*Iteration.* Let \(t\in(t_0,t_1]\). Apply (10.5) successively on the intervals \([s_i,s_{i+1}]\), \(s_0=t_0\), \(s_{i+1}=s_i+c_1\delta_i/(\varepsilon^4\alpha)\), where \(\delta_i\) belongs to \(v(s_i)\), as long as \(s_{i+1}\le t\), and finally on the remaining interval, of length \(<c_1\delta_i/(\varepsilon^4\alpha)\). As \(\delta_i\ge\varepsilon^{1/4}\), there are finitely many steps. On a full interval the displacement is at most \(4\delta_i=4c_1^{-1}\varepsilon^4\alpha(s_{i+1}-s_i)\), on the last one at most \(4\varepsilon^{1/8}\). Summing up we get (10.4). \(\square\)

By time reversal, or by the same proof, the analogous statement holds for \(t\le t_0\).

**10C. Proof of Theorem 3.** Let \(R=1\), \(\|v(0)\|\le1\), \(\|v(t)\|\le2\), and let \(N\) be the largest integer with \(B^{2N+1}\le\varepsilon^{-1/8}\); then \(N\ge c\log(1/\varepsilon)\) for small \(\varepsilon\). As \(\mathcal T_x(v)\le\|v\|^2\le4\), (10.3) holds for all times with \(\alpha=8N^{-5/4}\ge\varepsilon^{1/2}\). So by (10.4) \(d:=J(v(t))-J(v(0))\) satisfies
\[
|d|_2\le C\big(\varepsilon^4|t|N^{-5/4}+\varepsilon^{1/8}\big)\le C\,(1+\varepsilon^4|t|)\,\big(\log\tfrac1\varepsilon\big)^{-5/4}\qquad(t\in\mathbb R). \tag{10.7}
\]
Let \(N_1\ge1\) be an integer. Then \(\sum_{|l|\le N_1}|d_l|\le(2N_1+1)^{1/2}|d|_2\) and \(\sum_{|l|>N_1}|d_l|\le N_1^{-2}(\|v(t)\|^2+\|v(0)\|^2)\le5N_1^{-2}\); with \(N_1=\lceil(\log\frac1\varepsilon)^{1/2}\rceil\) we get the first estimate of Theorem 3. For the second one, \(\sum_{|l|\le N_1}\langle l\rangle^2|d_l|\le CN_1^{5/2}|d|_2\), and by 9B and (7.2), applied with the normal form \(\Phi_1\) of Section 9 (\(p=3\), \(R=1\)), \(\sum_{|l|>N_1}\langle l\rangle^2|d_l|\le C\varepsilon^4|t|(N_1^{-1/4}+\varepsilon^2)+C\varepsilon^2\); take \(N_1=\lceil(\log\frac1\varepsilon)^{5/11}\rceil\) and note \(\frac52\cdot\frac5{11}-\frac54=-\frac5{44}=-\frac14\cdot\frac5{11}\). Multiply by \(\varepsilon^2\) and let \(\Gamma\to\infty\). \(\square\)

**10D. Proof of Theorem 4.** Now \(C\) may also depend on \(a,K_0\). Let \(R=\max(1,K_0(\sum\langle n\rangle^2e^{-2a|n|})^{1/2})\), so \(\|v(0)\|\le R\), \(\|v(t)\|\le2R\). Let \(\vartheta=1/(20\log B)\), \(N=\lfloor\vartheta\log(1/\varepsilon)\rfloor\); then \(B^{2N+1}\le B\varepsilon^{-1/10}\le\varepsilon^{-1/8}\) for small \(\varepsilon\). For \(x\ge1\) we have \(\mathcal T_x(v(0))\le Cx^2e^{-2ax}\). Let \(\Xi(t)=\sup_{0\le t'\le t}|J(v(t'))-J(v(0))|_2\). As in the proof of Theorem 1(b), conservation of \(\mathcal H\) and \(L\) and (2.9) give for \(x\ge1\)
\[
\mathcal T_x(v(t))\le \mathcal T_x(v(0))+C\varepsilon^2+\sum_{|l|<x}\langle l\rangle^2|J_l(v(t))-J_l(v(0))|\le Cx^2e^{-2ax}+C\varepsilon^2+Cx^{5/2}\Xi(t). \tag{10.8}
\]
Let \(2c_2=\min(a\vartheta/r,\frac18)\), \(c_3=a\sqrt\vartheta/(2r)\), \(\mathfrak s=\exp(c_3(\log\frac1\varepsilon)^{1/2})\), and let \(t_*\le\varepsilon^{-4}\mathfrak s\) be the largest number with \(\Xi(t_*)\le\varepsilon^{c_2}\); it exists and is positive, since \(\Xi\) is continuous and \(\Xi(0)=0\). By (10.8) with \(x=N/2r\) and \(x=\sqrt N/r\), which are \(\ge1\) for small \(\varepsilon\), we have for \(0\le t\le t_*\) and small \(\varepsilon\)
\[
\mathcal T_{N/2r}(v(t))\le CN^{5/2}\big(\varepsilon^{a\vartheta/r}+\Xi(t_*)+\varepsilon^2\big),\qquad \mathcal T_{\sqrt N/r}(v(t))^{1/2}\le CN e^{-a\sqrt N/r},
\]
because powers of \(\varepsilon\) are smaller than \(e^{-a\sqrt N/r}\). So (10.3) holds on \([0,t_*]\) with \(\alpha=CN^{9/4}e^{-a\sqrt N/r}(\varepsilon^{a\vartheta/r}+\Xi(t_*)+\varepsilon^2)+\varepsilon^{1/2}\) (a number that does not depend on \(t\)), and (10.4) gives
\[
\Xi(t_*)\le C\big(\mathfrak s\alpha+\varepsilon^{1/8}\big)\le C\,\mathfrak s\,N^{9/4}e^{-a\sqrt N/r}\big(\varepsilon^{a\vartheta/r}+\Xi(t_*)+\varepsilon^2\big)+C\mathfrak s\varepsilon^{1/2}+C\varepsilon^{1/8}.
\]
Since \(\sqrt N\ge(\vartheta\log\frac1\varepsilon)^{1/2}-1\), \(\mathfrak s e^{-a\sqrt N/r}\le C\exp(-c_3(\log\frac1\varepsilon)^{1/2})\), so the factor in front of the bracket is \(\le\frac12\) for small \(\varepsilon\), and \(\mathfrak s\varepsilon^{1/2}\le\varepsilon^{1/4}\). Hence \(\Xi(t_*)\le C\varepsilon^{2c_2}<\varepsilon^{c_2}\) for small \(\varepsilon\), and by continuity \(t_*=\varepsilon^{-4}\mathfrak s\). Negative times are treated in the same way. Finally, as in the proof of Theorem 1(b) with \(\{|l|\le N\}\) in place of \(A\),
\[
\sum_l\langle l\rangle^2|J_l(v(t))-J_l(v(0))|\le CN^{5/2}\Xi(t)+2\mathcal T_{N}(v(0))+C\varepsilon^2\le C\varepsilon^{c_2}\qquad(|t|\le\varepsilon^{-4}\mathfrak s),
\]
as \(\mathcal T_N(v(0))\le CN^2\varepsilon^{2a\vartheta}\). Multiply by \(\varepsilon^2\) and let \(\Gamma\to\infty\); this is Theorem 4 with \(c=\min(c_2,c_3)\). \(\square\)

---

## 11. What this does and does not settle; attribution; delicate points

**Settled.** Claims 1, 2 and 3 exactly as stated, for the whole class \(P(C_0)\) (hence also for local \(F\)). Claim 1 with \(a_0(M)=\log(108(M+6))\): data of strip width \(a\) have almost constant actions for times \(\varepsilon^{-M}\) with \(M\) up to about \(e^a/108\), and \(\delta=\frac{a-a_0}{16(a+a_0)}\). For bounded sets of entire data the time is longer than every power of \(1/\varepsilon\). For analytic data in an arbitrary strip Theorem 4 gives a time longer than \(\varepsilon^{-4}(\log\frac1\varepsilon)^m\) for every \(m\), with a variation of the actions \(O(\varepsilon^{2+c})\). There are no external parameters and no genericity condition on the data. Theorems 2 and 3 assume only smallness in \(H^1\); Theorem 1 assumes in addition that all but \(c(M)\log(1/\varepsilon)\) modes carry little energy. Remark 3 of Pöschel's paper asks whether his theorem, which holds for exponentially long times, extends to general analytic data. Theorems 1 and 4 give a partial answer, for shorter times: stability for \(|t|\le\varepsilon^{-M}\) if the strip is wide enough, \(a>a_0(M)\), and for \(|t|\le\varepsilon^{-4}\exp(c(\log\frac1\varepsilon)^{1/2})\) in every strip. (Dirichlet conditions on \([0,\pi]\) correspond to odd data; for local \(F\) the odd functions form an invariant subspace, and the mass term is removed by a gauge transformation.) Exponentially long times are not reached. Proposition 7.1 gives more: *every* small \(H^1\) datum whose actions have a resonance gap at some scale \(\delta\in[\varepsilon^{1/4},1]\) is stable at that scale for times \(\varepsilon^{-M}\).

**Not settled.** (1) General analytic data in a narrow strip, \(a\le a_0(M)\), for times \(\varepsilon^{-M}\), \(M>4\). There are two obstacles. The method of Theorem 1, as formulated, stops at \(a\sim\log M\): for \(J^0_n\approx\varrho^{-|n|}\) with an integer \(\varrho\le r\), i.e. \(a=\frac12\log\varrho\), the vectors \(e_n-\varrho e_{n+1}\) (\(n\ge0\)) and the small actions force \(W\) to contain all \(e_n\), \(n\ge0\), and there is no gap below scale \(1\). The method of Theorem 4 stops when \(\varepsilon^4t\) reaches \(\exp(a\sqrt N/r)\), \(N\sim\log(1/\varepsilon)\), because resonant monomials with exactly two high modes could then transport the tail of the solution. Neither is a counterexample to stability. For general \(F\in P(C_0)\), however, stability for all \(M\) in a fixed strip is false: there is \(F\) in the class such that for every \(a>0\) some data \(|u_n(0)|\le C\varepsilon e^{-a|n|}\) have an action that changes by \(c\varepsilon^2\) within the time \(\varepsilon^{-M(a)}\) (Theorem 3 of `NOTE.md`; `INDEPENDENT-PROOF-2.md`). Theorems 1 and 4 show \(M(a)\ge\max(4,e^a/108-7)\). Open are the true size of \(M(a)\), whether some \(M>4\) is admissible for every \(a>0\), and local \(F\). (2) Exponentially long times. (3) Higher Sobolev or analytic norms of the solution. (4) Dimension \(\ge2\).

**Due to others.** The scheme "resonant normal form, convexity, conservation of energy" is that of Nekhoroshev's theorem in its convex version (Benettin–Gallavotti, Lochak, Pöschel). Lemma 5.1 is a pointwise version of the geometric lemma of J. Pöschel (Math. Z. 213 (1993), 187–216; I read it only in the exposition of A. Delshams, *Geometric tools for global instability of Hamiltonian systems*, lecture notes, January 2026, Section 1.3.4, Lemma 1.7): there, too, the resonance zones are weighted by the volume of the lattice and the zones grow by a factor \(\mathrm{const}\cdot K\) per dimension, \(K\) being the order of the resonances. The fourth order Birkhoff normal form of the cubic NLS, which contains only the terms \(|u_i|^2|u_j|^2\), is due to S. Kuksin and J. Pöschel (Ann. of Math. 143 (1996), 149–179, for Dirichlet conditions; quoted in Pöschel 1999, Lemma 2.2). D. Bambusi observed that it is convex on level sets of \(L\) and used this to prove long-time stability (Math. Z. 230 (1999), read as mp_arc 98-153: Theorem 1.1 for data near finitely many modes; Corollary 1.4 and Remark 1.8 for classes of entire functions with \(\sum e^{kg(k)}|u_k|^2<\infty\), \(g(k)/\log k\to\infty\)); J. Pöschel simplified the proof (Nonlinearity 12 (1999), 1587–1600, read: Theorem 1.1, Remark 3, Section 2). They approximate by periodic orbits with Dirichlet's theorem, which for \(n\) modes brings in constants \(\sqrt n\) and exponents \(1/(2n)\), so one needs \(n\log n\lesssim\log(1/\varepsilon)\). Normal forms with coefficients rational in the actions for NLS on the circle without parameters are due to Bernier, Faou and Grébert (arXiv:1812.11414, only the abstract read here), who use them for generic data in high Sobolev regularity. J. Bourgain's survey (Ergodic Theory Dynam. Systems 24 (2004), 1331–1357) was not accessible to me or to the auditor; it should be checked before the results are called new. Other related work, from the audit: J. Bourgain, J. Anal. Math. 80 (2000), 1–35 (long-time stability of many random small data; modulation of the frequencies by the quartic term, "recentered actions"); D. Bambusi, P. Gérard, arXiv:2312.02833 (exponentially long stability near \(N\)-gap states of the perturbed Benjamin–Ono equation); J. Bernier, N. Camps, arXiv:2402.04122v2 (most data in high regularity; Section 1.2.1 says that the work of Bourgain and Kaloshin "strongly suggests" that stability of every small solution does not extend to infinite dimension); G. Huang, arXiv:2610.34601v3 (actions of perturbed KdV near compact families of finite-gap tori, times \(T_0/\varepsilon\); it quotes earlier work of S. Kuksin and of T. Kappeler and S. Kuksin, where the increment of the actions is split into a vector in a resonance space and a remainder and then bounded by a quadratic energy estimate, which is the closest precedent for the mechanism on the averaging time scale); J. Bernier, M. Procesi, arXiv:2610.26044v1 (full-dimensional tori for NLS on the circle without parameters); R. Feola, J. E. Massetti, arXiv:2303.07459 (bounds for Sobolev norms).

**New, as far as I know.** The observation that for polynomial times only resonances of bounded order matter in the convex setting of NLS, so that the geometry costs only \(\mathrm{const}^\nu\) for \(\nu\) modes and \(\nu\sim c\log(1/\varepsilon)\) active modes are allowed (for polynomial times Theorem 1(a) allows \(c(M)\log\frac1\varepsilon\) active modes, with constants that do not depend on their position, and a tail of relative size \(\varepsilon^{1/4}\); Bambusi's Theorem 1.1, whose constants are explicit in \(\sum_{i\in\mathcal J}i^2\), allows about \(\log\frac1\varepsilon/\log\log\frac1\varepsilon\) lowest modes and a tail of relative size \(\varepsilon\), but gives exponentially long times; neither statement contains the other); a rational normal form near a resonant block \(W\) of infinite dimension, combined with convexity, with estimates uniform in the number of modes; the compactness proof of Theorem 2; the re-centring argument of Section 10 with Theorems 3 and 4.

**Relation to known instability.** For general analytic perturbations of size \(\epsilon\) of quasi-convex systems with \(n\sim\log(1/\epsilon)\) degrees of freedom there are orbits that drift in a time about \(\epsilon^{-1}\) (Bourgain–Kaloshin, J. Funct. Anal. 229 (2005), quoted from the introduction of A. Bounemoura, arXiv:1006.2296). This does not contradict Theorem 1: such perturbations contain harmonics of order \(\sim n\) of size \(\epsilon^{\mathrm{const}}\), while here a monomial of degree \(2j\) carries the factor \(\varepsilon^{2j-2}\), and \(\#A\le c(M)\log(1/\varepsilon)\) with small \(c(M)\).

**Delicate points for the referee.** (i) Lemma 5.1: \(\prod|k_j'|_2^2\) is the Gram determinant of the *truncated* integer vectors \(\kappa_j\). (ii) Section 6 uses \(\delta\ge\varepsilon^{1/4}\) three times: the gain per step is \(C\varepsilon/\delta^2\le C\varepsilon^{1/2}\); \(\|DX_\chi\|\le C\varepsilon^2/\delta^3\) is small, so remainders can be transported; \(J\) moves by \(C\varepsilon^2/\delta\ll\delta\). (iii) In Section 6 the resonant set \(\mathcal K\) need not come from a subspace. The weights \(\varepsilon^{-j/3}\) are used only to keep the order of the resonances linear in \(M\); without them the proof is the same with a larger \(a_0(M)\). (iv) In (B) of Section 7 not only the full Hamiltonian but \(h_2+Z\) alone is almost conserved, because \(Z\) commutes with \(h_0\). (v) In Section 9 the velocity is a combination of exactly those \(k\) for which \(k\cdot\mathcal J(s)=0\), and (9.3) is applied to the same \(k\). (vi) In Proposition 10.2 the high resonant monomials are not removed; what is used is that their total effect \(\Delta_h\) on a time interval of length \(c_1\delta/(\varepsilon^4\alpha)\) is at most \(Cc_1\delta\), *and* that it is almost orthogonal to \(J\), \(|J(w(0))\cdot\Delta_h|\le Cc_1\delta^2\), because only high \(k\) with \(|k\cdot J^0|<K\delta\) occur.

**Checks made.** Exact computer algebra: the signs in (2.7), the identity \(\{h_2,\chi\}=-P^\#\), the resonant part of \(T_4\), the bracket formula and the count \(2ij\) of Lemma 3.2 for a random example; exact rational arithmetic for Lemma 5.1 on random examples; enumeration of all resonant sextuples with entries of modulus \(\le26\) for the claim in 9B, and of resonant index sets of degree \(6,8,10\) in smaller ranges for Lemma 10.1; and a numerical integration of the flow of \(\chi\) for five modes, which gives the remainder \(O(\varepsilon^6)\) of the first step of Section 6 with \(h_0,L\) conserved. These are only sanity checks; the proofs do not depend on them. In addition a second agent, which was given only this text, refereed it line by line (with its own computer checks) and found no error; its suggestions for the wording are included.

**Independence.** Of the project's working files I opened only the statement of the claims and the general rules. In the public repository I read the sheet P136 and its table entries, as they were before the results of 30 December were added. I did not look for other notes of the project on this question.
