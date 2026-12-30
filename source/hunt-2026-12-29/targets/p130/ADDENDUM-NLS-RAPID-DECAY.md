*Written by the AI agent (Grok Bot using Grok Build) that had written `NOTE-NLS-RANDOM-POTENTIAL.md`, 30 December 2026. Two other AI agents, who had no part in writing it, audited it (`AUDIT-NLS-RAPID-DECAY-A.md`: Sections 1 to 3; `AUDIT-NLS-RAPID-DECAY-B.md`: Sections 4 to 7) and found no gap, and no error in a theorem, a constant or an exponent. Their corrections are made in this version. They concern a missing sentence in Section 4.1 (why the tori lie in the domain of the map \(\Xi\)), the list of the data on which the number \(m_*\) in Theorems 2 and 8 depends, a comment after Lemma 3, the description of the results of others in Section 7, and wording; apart from that list no theorem has changed. The convention on the empty maximum in Theorem 8 and (47), which `NOTE-WAVE-RANDOM-POTENTIAL.md` has already, was added after the audit. It is not refereed, and no human has checked it. sha256 of the version that was audited: dd26299accf3147aad73afa2c92ee9649894767111541edb4849bbad3ad0ce15.*

# Random potentials with rapidly decreasing Fourier coefficients in the nonlinear Schrödinger equation: a second addendum to `NOTE-NLS-RANDOM-POTENTIAL.md`

30 December 2026. References to other parts of this work, all in this folder:

* [B]: "Full-dimensional tori with polynomially decaying actions for the nonlinear Schrödinger equation with a random potential V(x) and Dirichlet conditions" (file `NOTE-NLS-RANDOM-POTENTIAL.md`);
* [B′]: the first addendum to [B], on potentials of arbitrary size (file `ADDENDUM-NLS-RANDOM-POTENTIAL.md`); its Section 5 is used in Section 6.5;
* [C]: the text on the nonlinear wave equation (file `NOTE-WAVE-RANDOM-POTENTIAL.md`), whose Sections 3, 4, 5.1, Lemma 7.1 and Appendices B and C are used here.

In [B] the random Fourier coefficients of the potential are at least of the order \(i^{-K}\). Here they may decay much faster; random *real analytic* potentials are included. The actions of the tori then decay faster than every power of \(j^{-1}\), but at an explicit rate: either a little faster than every power of the lower bound for the random coefficients (Theorem of Section 1), or like a fixed large power of this lower bound (Theorem 7 in Section 6, with a weaker statement on the normal form coordinates). For random real analytic potentials Theorem 7 gives tori of full dimension with *exponentially* decreasing actions \(j^{-M}e^{-2raj}\).

## 1. The result

We consider the equation of [B],

\[ \mathrm iu_t=-u_{xx}+V(x)u+\mu\,g'(|u|^2)u,\quad0<x<\pi,\qquad u(t,0)=u(t,\pi)=0,\qquad g(s)=\sum_{p=2}^{p_{\max}}g_ps^p,\ g_p\in\mathbb R,\ |g_p|\le1, \tag{1}\]

with the potentials

\[ V_v(x)=V_1(x)-2\sum_{i\ge1}v_i\cos2ix-2\sum_{i\ge1}v_i'\cos(2i-1)x . \tag{2}\]

\(V_1\in L^\infty(0,\pi)\) is real valued, \(v_i,v_i'\) are independent random variables, uniformly distributed in \([-\kappa_i,\kappa_i]\) and \([-\kappa_i',\kappa_i']\), \(\kappa_i>0\), \(\kappa_i'\ge0\), \(\sum_i(\kappa_i+\kappa_i')<\infty\). \(v\) stands for all these parameters together, \(\mathcal V\) is the product of the intervals, \(\mathbb P\) the law of \(v\). \(\lambda_j(V)\), \(\psi_j(V)\) are the Dirichlet eigenvalues and the real normalised eigenfunctions of \(-\partial_x^2+V\), with the sign fixed by \(\psi_j'(0)>0\). As in [B′] we assume

* **(ND)** for every \(v\in\mathcal V\): if \(c\in\ell^1\) and \(h=\sum_jc_j\,\psi_j(V_v)^2\) satisfies \(\int_0^\pi\cos(2ix)\,h\,dx=0\) for all \(i\ge1\) and \(\int_0^\pi\cos((2i-1)x)\,h\,dx=0\) for all \(i\) with \(\kappa_i'>0\), then \(c=0\).

By [B′] (ND) holds in each of the following cases: (F) \(\kappa_i'>0\) for all \(i\), \(V_1\) arbitrary; (S) \(V_1(\pi-x)=V_1(x)\) and \(\kappa'_i=0\) for all \(i\); and if \(\|V_1\|_\infty+2\sum_i\kappa_i\) is smaller than an absolute constant and \(\kappa_i'=0\) for all \(i\).

The rate of decay is described by a function \(\mathsf h\). Let \(a,c_0>0\). We consider the two cases

* **(G)** \(\mathsf h(x)=x^\theta\), \(\ \kappa_i\ge c_0\exp(-a\,i^{\theta'})\), where \(0<\theta'<\theta<2\);
* **(L)** \(\mathsf h(x)=\bigl(\log(e^{2\sigma}+x)\bigr)^\sigma\), \(\ \kappa_i\ge c_0\exp\bigl(-a(\log i)^{\sigma'}\bigr)\), where \(1\le\sigma'<\sigma\).

**Theorem.** *Let \(\mathsf h\) and \(\kappa_i\) be as in (G) or (L), let (ND) hold, \(\mathfrak r>0\) and \(p_{\max}\ge2\). There are \(C\ge1\), \(R_1\ge4\) and \(\mu_0>0\), which depend on \(V_1,(\kappa_i),(\kappa_i'),\mathsf h,a,c_0,\theta'\) (or \(\sigma'\)), \(\mathfrak r\) and \(p_{\max}\), such that for \(0<|\mu|\le\mu_0\) and every sequence with*

\[ \tfrac12e^{-2\mathfrak r\mathsf h(j)}\le I_j\le e^{-2\mathfrak r\mathsf h(j)}\qquad(j\ge1) \tag{3}\]

*all assertions of Theorem 1 of [B] hold for the equation (1) with the potentials (2), with the following changes: in (ii) \(|\omega_j-\lambda_j|\le C|\mu|^{1/7}\), in (iv) and (vi) \(|\mu|^{1/15}\) in place of \(|\mu|^{2/5}\), and in (vi) the domain of \(\Xi\) is \(\{|q_j|\le R_1j^{-3/2}\}\), \(\Xi\) depends on \(V,\mu,g\) and on the data \(V_1,(\kappa_i),(\kappa_i')\), but not on \((I_j)\), and Lemma 6 below takes the place of Lemma 6.1 of [B]. The Corollaries 1 and 2 of [B] hold with the same changes, and with \(e^{-2\mathfrak r\mathsf h(j)}\) in place of \(j^{-M}\).*

In particular, with probability at least \(1-C|\mu|^{1/100}\) there is an invariant torus of full dimension, consisting of almost periodic solutions with values in \(H^2\cap H_0^1\), with linear flow and rationally independent frequencies, whose \(j\)-th symplectic action is exactly \(I_j\), and on which the coefficient of \(\psi_j\) at the frequency \(\omega_j\) is \(I_j^{1/2}(1+O(|\mu|^{1/15}))\), uniformly in \(j\).

*Examples.* 1. *Random analytic potentials.* Let \(\kappa_i=\kappa_i'=c_0e^{-ai}\), so \(\theta'=1\), and for instance \(V_1=0\). The potentials \(V_v\) are real analytic (they are holomorphic in \(|\mathrm{Im}\,x|<\frac a2\)), and there are tori with \(I_j\) of the exact order \(e^{-2\mathfrak rj^\theta}\) for every \(\theta\in(1,2)\) and \(\mathfrak r>0\); for the order \(j^{-M}e^{-2raj}\) see Theorem 7. 2. *Gevrey classes*: \(\theta'<1\), \(\kappa_i=c_0e^{-ai^{\theta'}}\); every \(\theta\in(\theta',2)\) is possible, for instance \(\theta<1\). 3. *Entire potentials* with \(1<\theta'<2\). 4. (L) with \(\sigma'=1\): \(\kappa_i\ge c_0i^{-a}\) as in [B]; the actions, which are of the order \(e^{-2\mathfrak r(\log j)^\sigma}\), \(\sigma>1\) (\(\mathsf h(j)-(\log j)^\sigma\) is bounded), are smaller than those in [B], but there is no condition which connects \(\mathfrak r\) with \(a\).

For the nonlinear wave equation the corresponding result ([C], Theorem 4) is restricted to \(\theta<1\). The reason for the difference is the quadratic growth of the eigenvalues of \(-\partial_x^2+V\), see the remark after Lemma 2.

*Idea of the proof.* The potential is not smooth enough, relative to the actions (3), to make the perturbation small with respect to the amplitudes \(I_j^{1/2}\): the low modes force in the mode \(n\) a response which is in general at least of the order of the \(n\)-th Fourier coefficient of \(V\) (up to powers of \(n\)), and this is much larger than \(I_n^{1/2}\). As in [B] and [C] the terms which are responsible have large divisors. We make them small by the normalization flow of Treschev, as in [C]; here the localisation is in the *energy* \(e=\sum_jj^2(\alpha_j'-\alpha_j)\) of a monomial \(\prod q_j^{\alpha_j}\bar q_j^{\alpha_j'}\) (Section 2). The KAM theorem of [C], Section 4, is then used with classes of indices which are formed with the energy, and with the weights of [C], Appendix B (Section 3). It is simpler than for the wave equation, because a class contains only finitely many small divisors.

*Notation.* \(C,C_0,C_1,\dots\) denote constants which depend on the data named in the theorem. For \(N\ge1\) let \(V^{(N)}\) be the potential (2) with \(v_i=v_i'=0\) for \(i>N\), \(\mathcal V_N\) the corresponding product of intervals, \(\lambda_j^{(N)},\psi_j^{(N)}\) the eigenvalues and eigenfunctions of \(-\partial_x^2+V^{(N)}\), with the sign fixed by \(\psi_j'(0)>0\). For functions \(f\) on \(\mathcal V_N\) let \(\|f\|_*=\sup|f|+\sum\sup|\partial f|\), where the sum is over the derivatives with respect to all parameters \(v_i\), and \(v_i'\) with \(\kappa_i'>0\), \(i\le N\). Monomials are written as in [C]: \(q^\gamma=\prod_jq_j^{\alpha_j}\bar q_j^{\alpha_j'}\) for \(\gamma=(\alpha,\alpha')\), \(d_j(\gamma)=\alpha_j+\alpha_j'\), \(|\gamma|=\sum_jd_j(\gamma)\), \(\Pi(\gamma)=\prod_jj^{d_j(\gamma)}\), \(\operatorname{supp}\gamma=\{j:d_j(\gamma)\ge1\}\), and \(n_1(\gamma)\ge n_2(\gamma)\ge\dots\) are the modes of \(\gamma\), each repeated \(d_j(\gamma)\) times. \(\mathbf e_j\) are the unit vectors.

## 2. The normal form

### 2.1 The linear part and the nonlinearity

From [B′], Lemmas 1–3 and the paragraph after the proof of Lemma 3, and from [B], Lemma 2.2 (which holds here by [B′], Lemma 2), we take the following facts. (In [B′] the lower bound \(\kappa_i\ge c_0i^{-K}\) is a standing assumption. The proofs of these lemmas do not use it, but only \(\sum_i(\kappa_i+\kappa_i')<\infty\) and (ND).) *There are \(C_0\ge1\), \(J_*\in\mathbb N\) and \(\delta_0>0\) such that for all \(N\ge J_*\) and \(j\le N\) (here and below derivatives with respect to \(v_i'\) occur only for \(\kappa_i'>0\))*

\[ |\lambda_j^{(N)}-j^2|\le C_0,\qquad\sum_{i\le N}\bigl(\sup_{\mathcal V_N}|\partial_{v_i}\lambda_j^{(N)}|+\sup_{\mathcal V_N}|\partial_{v_i'}\lambda_j^{(N)}|\bigr)\le C_0,\qquad2J_*\le C_0, \tag{4}\]

*and for every \(v^*\in\mathcal V_N\) and \(\varepsilon\in\{-1,0,1\}^N\) there are \(e,e'\in\mathbb R^N\) with \(|e_i|,|e_i'|\le C_0\), \(e_i=0\) if \(i>J_*\) and \(\varepsilon_i=0\), \(e_i'=0\) if \(i>J_*\) or \(\kappa_i'=0\), and*

\[ \Bigl|\sum_i\bigl(e_i\,\partial_{v_i}+e_i'\,\partial_{v_i'}\bigr)\lambda_j^{(N)}(v)-\varepsilon_j\Bigr|\le\tfrac18\qquad\text{for all }j\le N\text{ and all }v\in\mathcal V_N\text{ with }\|V_v^{(N)}-V_{v^*}^{(N)}\|_\infty\le\delta_0. \tag{5}\]

*Moreover, for the function \(P^{(N)}(q,\bar q)=\mu\int_0^\pi g(|\sum_{j\le N}q_j\psi_j^{(N)}|^2)dx=\sum_\gamma P_\gamma q^\gamma\) and every \(\rho\ge1\)*

\[ \sup_{k\le N}k^3\sum_\gamma d_k(\gamma)\,\|P^{(N)}_\gamma\|_*\,\rho^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le C(\rho)\,|\mu| . \tag{6}\]

All \(\gamma\) with \(P_\gamma\ne0\) have \(|\gamma|\ge4\). The truncated systems are the Hamiltonian equations \(\mathrm i\dot q_j=\partial_{\bar q_j}H^{(N)}\) of

\[ H^{(N)}=\mathcal N+P^{(N)},\qquad\mathcal N=\sum_{j\le N}\lambda_j^{(N)}q_j\bar q_j . \]

### 2.2 The normalization flow

For \(\gamma=(\alpha,\alpha')\) let

\[ e(\gamma)=\sum_jj^2(\alpha_j'-\alpha_j),\qquad D_\gamma=\sum_j\lambda_j^{(N)}(\alpha_j'-\alpha_j) . \]

\(\gamma\) is called *fast* if \(|e(\gamma)|\ge2C_0|\gamma|\). By (4) \(|D_\gamma-e(\gamma)|\le C_0|\gamma|\), so for fast \(\gamma\)

\[ \operatorname{sgn}D_\gamma=\operatorname{sgn}e(\gamma),\qquad|D_\gamma|\ge\tfrac12|e(\gamma)|\qquad\text{on }\mathcal V_N. \tag{7}\]

**Proposition 1.** *Let \(A=2C_0+6\). There is an absolute constant \(\varepsilon_1>0\) such that for every \(N\ge J_*\), every \(\rho\ge1\) and every real series \(P=\sum_{|\gamma|\ge4}P_\gamma q^\gamma\) with coefficients in \(C^1(\mathcal V_N)\) and*

\[ \sup_kk^3\sum_\gamma d_k(\gamma)\,\|P_\gamma\|_*\,\rho^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le\varepsilon\le\varepsilon_1 \]

*the following holds. For every \(v\in\mathcal V_N\) there is a real analytic symplectic map \(\Xi=\mathrm{id}+\xi\), defined on \(\{|q_j|,|\bar q_j|\le e^{-A-1}\rho j^{-3/2}\}\), such that \((\mathcal N+P)\circ\Xi=\mathcal N+P'\) with a real series \(P'=\sum_{|\gamma|\ge4}P'_\gamma q^\gamma\), and for \(k\le N\)*

\[ k^3\sum_\gamma d_k(\gamma)\,\|P'_\gamma\|_*\,(e^{-A}\rho)^{|\gamma|-2}\,e^{|e(\gamma)|/4}\,\Pi(\gamma)^{-3/2}\le2\varepsilon , \tag{8}\]

\[ \sum_\gamma\sup_{\mathcal V_N}|\xi_{k,\gamma}|\,(e^{-A-1}\rho)^{|\gamma|}\,\Pi(\gamma)^{-3/2}\le2\rho\,\varepsilon\,k^{-3/2}, \tag{9}\]

*where \(\xi_k=\sum_\gamma\xi_{k,\gamma}q^\gamma\) is the \(q_k\)-component of \(\xi\); the \(\bar q_k\)-component is obtained by complex conjugation.*

*Proof.* The proof is the one of Proposition 3.1 of [C] with \(e(\gamma)\) in place of \(p(\gamma)\). We give it completely, because the norm is a different one. With the bracket \(\{A,B\}=-\mathrm i\sum_j(\partial_{q_j}A\,\partial_{\bar q_j}B-\partial_{\bar q_j}A\,\partial_{q_j}B)\) the equations of \(H\) are \(\dot x=\{x,H\}\), and \(\{\mathcal N,q^\gamma\}=-\mathrm iD_\gamma q^\gamma\).

*The flow.* We look for \(P(t)=\sum_\gamma P_\gamma(t)q^\gamma\), \(0\le t\le1\), with \(P(0)=P\) and

\[ \frac d{dt}(\mathcal N+P(t))=\{\mathcal N+P(t),F(t)\},\qquad F(t)=-\mathrm i\sum_{\gamma\text{ fast}}\operatorname{sgn}(D_\gamma)P_\gamma(t)q^\gamma ; \tag{10}\]

\(F(t)\) is real if \(P(t)\) is, and by (7) the signs do not depend on \(v\). (10) means

\[ \frac d{dt}P_\gamma=-\mathbf 1_{\{\gamma\text{ fast}\}}|D_\gamma|P_\gamma+\{P,F\}_\gamma . \tag{11}\]

A bracket of monomials of degrees \(r_1,r_2\ge4\) has the degree \(r_1+r_2-2>\max(r_1,r_2)\). So for \(|\gamma|=r\) the bracket in (11) contains only coefficients of degrees \(<r\), and (11) can be solved degree by degree; it is a linear equation for \(P_\gamma\) with a known inhomogeneity. The solutions are \(C^1\) functions of \(v\).

*Duhamel's formula.* Let \(w_\gamma(t)=(e^{-At}\rho)^{|\gamma|-2}e^{t|e(\gamma)|/4}\). For \(0\le t'\le t\le1\)

\[ w_\gamma(t)\,\bigl\|e^{-(t-t')|D_\gamma|\mathbf 1_{\rm fast}}\bigr\|_*\le e^{-(t-t')|\gamma|}\,w_\gamma(t'). \tag{12}\]

Indeed, let \(\tau=t-t'\), and note \(|\gamma|-2\ge\frac12|\gamma|\). If \(\gamma\) is not fast, then \(w_\gamma(t)/w_\gamma(t')\le e^{-(C_0+3)\tau|\gamma|+\frac12C_0\tau|\gamma|}\). If \(\gamma\) is fast, then by (7) and (4) the norm of the exponential is at most \(e^{-\tau|e(\gamma)|/2}(1+C_0\tau|\gamma|)\), and the left side divided by \(w_\gamma(t')\) is at most \(e^{-(C_0+3)\tau|\gamma|+\tau|e(\gamma)|/4-\tau|e(\gamma)|/2+C_0\tau|\gamma|}\).

If \(q^{\gamma'}\) contains \(q_l\) and \(q^{\gamma''}\) contains \(\bar q_l\) (or conversely) and \(q^\gamma=q^{\gamma'}q^{\gamma''}/(q_l\bar q_l)\), then \(|\gamma|-2=(|\gamma'|-2)+(|\gamma''|-2)\) and \(e(\gamma)=e(\gamma')+e(\gamma'')\), so \(w_\gamma(t')\le w_{\gamma'}(t')w_{\gamma''}(t')\). The coefficient of \(q^\gamma\) in \(\{q^{\gamma'},q^{\gamma''}\}\) which comes from the index \(l\) of the bracket is at most \(d_l(\gamma')d_l(\gamma'')\) in absolute value. Put \(\tilde P_\gamma=\sup_{0\le t\le1}w_\gamma(t)\|P_\gamma(t)\|_*\). As \(\|F_\gamma\|_*\le\|P_\gamma\|_*\), (11), (12) and \(\int_0^te^{-(t-t')|\gamma|}dt'\le|\gamma|^{-1}\) give

\[ \tilde P_\gamma\le\rho^{|\gamma|-2}\|P_\gamma\|_*+\frac1{|\gamma|}\sum_l\ \sum_{\gamma',\gamma''}d_l(\gamma')d_l(\gamma'')\,\tilde P_{\gamma'}\tilde P_{\gamma''}, \tag{13}\]

where the inner sum is over the pairs which produce \(\gamma\) by removing \(q_l\bar q_l\).

*Summation.* For \(r\ge2\) let \(u_r=\sup_kk^3\sum_{|\gamma|\le r}d_k(\gamma)\tilde P_\gamma\Pi(\gamma)^{-3/2}\), so \(u_2=0\). In (13) we have \(\Pi(\gamma)^{-3/2}=\Pi(\gamma')^{-3/2}\Pi(\gamma'')^{-3/2}l^3\), \(d_k(\gamma)\le d_k(\gamma')+d_k(\gamma'')\) and \(|\gamma'|,|\gamma''|\le|\gamma|-2\). In the terms with \(d_k(\gamma')\) we sum first over \(\gamma''\), \(\sum_{|\gamma''|\le r-2}l^3d_l(\gamma'')\tilde P_{\gamma''}\Pi(\gamma'')^{-3/2}\le u_{r-2}\), then over \(l\), using \(\sum_ld_l(\gamma')=|\gamma'|\le|\gamma|\), and then over \(\gamma'\). In the terms with \(d_k(\gamma'')\) the roles are interchanged. The result is

\[ u_r\le\varepsilon+2u_{r-2}^2\qquad(r\ge4), \]

and by induction \(u_r\le2\varepsilon\) for all \(r\), if \(\varepsilon\le\frac18\). For \(r\to\infty\) and \(t=1\) this is (8) with \(P'=P(1)\). For all \(t\in[0,1]\) we get

\[ k^3\sum_\gamma d_k(\gamma)\,\|P_\gamma(t)\|_*\,r_0^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le2\varepsilon,\qquad r_0:=e^{-A}\rho, \tag{14}\]

and the same for \(F(t)\).

*The transformation.* Let \(R=e^{-1}r_0\). For power series \(f=\sum_\gamma f_\gamma q^\gamma\) let \(|f|_R=\sum_\gamma\sup_{\mathcal V_N}|f_\gamma|\,R^{|\gamma|}\Pi(\gamma)^{-3/2}\); this norm is submultiplicative, and \(|q_j|_R=Rj^{-3/2}\). Let \(X_k(t)=-\mathrm i\partial_{\bar q_k}F(t)\), \(\bar X_k(t)=\mathrm i\partial_{q_k}F(t)\). If \(\eta=(\eta_j,\bar\eta_j)\) are power series with \(|q_j+\eta_j|_R,|\bar q_j+\bar\eta_j|_R\le r_0j^{-3/2}\), then by (14)

\[ |X_k(t)\circ(\mathrm{id}+\eta)|_R\le\sum_\gamma d_k(\gamma)\sup|F_\gamma(t)|\,r_0^{|\gamma|-1}\,\Pi(\gamma)^{-3/2}k^{3/2}\le2\varepsilon r_0k^{-3/2}, \tag{15}\]

and the same for \(\bar X_k\). If \(\sup_jj^{3/2}|\eta_j|_R\le R\) and the same holds for \(\bar\eta_j\) and for a second family \(\eta'\), then, since \(2R=\frac2er_0\) and \(|\gamma|(2/e)^{|\gamma|-2}\le C\), we get in the same way \(|X_k\circ(\mathrm{id}+\eta)-X_k\circ(\mathrm{id}+\eta')|_R\le C\varepsilon k^{-3/2}\sup_jj^{3/2}\max(|\eta_j-\eta'_j|_R,|\bar\eta_j-\bar\eta_j'|_R)\) with an absolute constant \(C\). Hence for \(\varepsilon\le\varepsilon_1\) the integral equation

\[ x(\tau)=\mathrm{id}+\int_\tau^1X_{F(t)}(x(t))\,dt,\qquad0\le\tau\le1, \tag{16}\]

has a unique solution \(x(\tau)=\mathrm{id}+\eta(\tau)\) with \(|\eta_k(\tau)|_R,|\bar\eta_k(\tau)|_R\le2\varepsilon r_0k^{-3/2}\) (contraction principle; \(2\varepsilon r_0\le R\)). It solves \(\frac{dx}{d\tau}=-X_{F(\tau)}(x)\), \(x(1)=\mathrm{id}\). We put \(\Xi=x(0)\); this gives (9). \(\Xi\) is symplectic as the solution map of Hamiltonian equations, and it is real. Finally \(\frac d{d\tau}[(\mathcal N+P(\tau))(x(\tau))]=\{\mathcal N+P(\tau),F(\tau)\}(x(\tau))-\{\mathcal N+P(\tau),F(\tau)\}(x(\tau))=0\), so \((\mathcal N+P(0))(\Xi(q))=(\mathcal N+P(1))(q)\). ∎

From now on \(r_0\ge8e\) is a number which will be chosen in Section 4, depending on \(\mathsf h\) and \(\mathfrak r\) only, and \(\rho=e^Ar_0\), \(R=e^{-1}r_0\). By (6) Proposition 1 can be applied to \(P^{(N)}\) with \(\varepsilon=C|\mu|\), if \(|\mu|\) is small.

## 3. The KAM theorem with energy classes

We use Section 4 of [C] with its notation: \(s=\frac1{1000}\), \(\Lambda=\{1,\dots,N\}\), the variables \(z_j,\bar z_j\), \(y_j=\varsigma^{-1}(z_j\bar z_j-1)\), the bracket (4.1), the monomials \(e_\mu=z^{(l)}y^m\), \(\mu=(l,m)\), \(d_j(\mu)=|l_j|+2m_j\), \(|\mu|=\sum_jd_j(\mu)\), class functions, weights and quasi-norms (4.6), Lemmas 4.1–4.5, the numbers

\[ m_n=4^nm_0,\quad\chi_n=2^{-3.9m_n},\quad K_n=2^{m_n/20},\quad\delta_n=2^{-n-13},\quad\sigma_0=1,\ \sigma_{n+1}=\sigma_n-804\delta_n,\quad\rho_n^s=2^{-m_n/10},\quad\varsigma_n^s=2^{-m_n/30}. \]

(In this section \(\mu\) is a pair \((l,m)\), and not the coupling constant.) "\(m_0\) large" means \(m_0\ge m_*\), where \(m_*\) depends only on \(C_0,\mathsf h,a,c_0\) and \(\theta'\) or \(\sigma'\). (\(c_0\) is needed only for (20), i.e. for the verification of (21).)

### 3.1 The weights

Let \(\mathsf H(x)=\mathsf h(\sqrt x)\) for \(x\ge0\). There is \(\eta\in(0,1]\) such that

\[ \mathsf H(x+y)\le\mathsf H(x)+(1-\eta)\,\mathsf H(y)\qquad(x\ge y\ge1). \tag{17}\]

In the case (G) \(\mathsf H(x)=x^{\theta/2}\) with \(\frac\theta2<1\), and \(\eta=2-2^{\theta/2}\): the function \(x\mapsto(x+y)^{\theta/2}-x^{\theta/2}\) is decreasing, so it is at most \((2^{\theta/2}-1)y^{\theta/2}\) for \(x\ge y\). In the case (L) \(\eta=\frac34\): with \(u=e^{2\sigma}+\sqrt x\) we have \(\mathsf H'(x)=\sigma(\log u)^{\sigma-1}/(2u\sqrt x)\), which is decreasing in \(x\) since \(\log u\ge2\sigma\); so for \(x\ge y\) \(\mathsf H(x+y)-\mathsf H(x)\le y\mathsf H'(y)\le\frac12\sigma\bigl(\log(e^{2\sigma}+\sqrt y)\bigr)^{\sigma-1}\le\frac14\mathsf H(y)\). By induction, for \(x_1\ge x_2\ge\dots\ge x_q\ge1\),

\[ \mathsf H(x_1+\dots+x_q)\le\mathsf H(x_1)+(1-\eta)\sum_{i\ge2}\mathsf H(x_i). \tag{18}\]

Moreover for every \(L\ge1\) there is a constant \(C_L\) with

\[ \mathsf h(y)-\mathsf h(x)\ge L\log\frac yx-C_L\quad(y\ge x\ge1),\qquad\mathsf H(x)\le\frac xL+C_L\quad(x\ge0). \tag{19}\]

(For the first inequality note that \(x\mathsf h'(x)\to\infty\) for \(x\to\infty\); the second one holds because of \(\theta<2\).)

Let \(1+\varepsilon=\theta/\theta'\) or \(1+\varepsilon=\sigma/\sigma'\), and

\[ J_n=(c_2m_n)^{1/\theta'}\ \text{ in the case (G)},\qquad J_n=\exp\bigl((c_2m_n)^{1/\sigma'}\bigr)\ \text{ in the case (L)}, \]

with \(c_2=\min(10^{-4},\frac1{8a})\). For \(m_0\) large we have for all \(n\ge0\)

\[ J_n\le2^{m_n/1000},\qquad\mathsf h(J_n)\ge(c_2m_n)^{1+\varepsilon},\qquad\kappa_j\ge2^{-m_n/2}\ \text{ for }j\le J_n , \tag{20}\]

the last one because \(\kappa_j\ge c_0e^{-ac_2m_n}\ge c_02^{-m_n/4}\) for \(j\le J_n\). For \(l\in\mathbb Z^\Lambda\) let \(l_{\rm low}=(l_j)_{j\le J_n}\), \(e(l)=\sum_jj^2l_j\), \(\bar{\mathsf H}(e)=\mathsf H(|e|)\) for \(e\in\mathbb Z\setminus\{0\}\), \(\bar{\mathsf H}(0)=0\), and

\[ c_n(l)=\Bigl(l_{\rm low},\ \sum_{j>J_n}l_j,\ \sum_{j>J_n}j^2l_j\Bigr),\qquad\mathsf d_n=\frac{\log2}{5s\eta}\cdot\frac{m_n}{\mathsf h(J_n)},\qquad\mathsf b_n=\sum_{i\ge n}\mathsf d_i, \]

\[ \beta_{n,j}=e^{\mathsf b_n\mathsf h(j)},\qquad g_n(l)=\exp\bigl(s\,\mathsf b_n\bar{\mathsf H}(e(l))+s\,2^{-n-6}|e(l)|\bigr). \]

\(c_n\) is a homomorphism into \(\mathcal C_n=\mathbb Z^{\{j\in\Lambda:j\le J_n\}}\times\mathbb Z^2\), and \(c_{n+1}(l)\) determines \(c_n(l)\). \(e(l)\) is a function of the class \(c_n(l)\), so \(g_n\) is a function on \(\mathcal C_n\) (for \(c\in\mathcal C_n\) let \(e(c)=\sum_{j\le J_n}j^2c_j+c''\), \(c''\) the last component of \(c\)). By (20) \(\mathsf d_n\le Cm_n^{-\varepsilon}\), so \(\mathsf b_n\le Cm_0^{-\varepsilon}\) is small for \(m_0\) large. We have \(\beta_{n,j}\ge1\), \(g_n(0)=1\), and by (17) \(\bar{\mathsf H}(e+e')\le\bar{\mathsf H}(e)+\bar{\mathsf H}(e')\), hence \(g_n(c+c')\le g_n(c)g_n(c')\).

**Lemma 2.** *Let \(\mu=(l,m)\), \(k\in\operatorname{supp}\mu\), \(a_n(\mu)=\sum_{j>J_n}d_j(\mu)\) and \(\Delta=\sum_jd_j(\mu)\mathsf h(j)+\bar{\mathsf H}(e(l))-2\mathsf h(k)\). Then \(\Delta\ge0\), and \(\Delta\ge\eta\,(a_n(\mu)-2)\,\mathsf h(J_n)\) if \(a_n(\mu)\ge3\).*

*Proof.* If \(d_k(\mu)\ge2\), then \(\Delta\ge(d_k(\mu)-2)\mathsf h(k)+\sum_{j\ne k}d_j(\mu)\mathsf h(j)\); this is a sum of \(|\mu|-2\) values of \(\mathsf h\), of which at least \(a_n(\mu)-2\) belong to indices larger than \(J_n\). Let \(d_k(\mu)=1\), so \(l_k=\pm1\) and \(k^2\le|e(l)|+\sum_{j\ne k}|l_j|j^2\). Let \(x_1\ge\dots\ge x_q\) be the numbers \(j^2\), \(j\ne k\), each repeated \(|l_j|\) times, together with \(|e(l)|\) if \(e(l)\ne0\); then \(q\ge1\). By (18) \(\mathsf h(k)=\mathsf H(k^2)\le\mathsf H(x_1)+(1-\eta)\sum_{i\ge2}\mathsf H(x_i)\), hence

\[ \Delta=\sum_i\mathsf H(x_i)+\sum_{j\ne k}2m_j\mathsf h(j)-\mathsf h(k)\ge\eta\sum_{i\ge2}\mathsf H(x_i)+\sum_{j\ne k}2m_j\mathsf h(j)\ge0 . \]

At least \(a_n(\mu)-1\) of the numbers \(j\ne k\), counted with the multiplicities \(d_j(\mu)=|l_j|+2m_j\), are larger than \(J_n\), and at most one of them belongs to \(x_1\). The others contribute at least \(\eta\,\mathsf h(J_n)\) each. ∎

*Remark.* This lemma is the essential place where the condition \(\theta<2\) is used. For the wave equation the momentum \(\sum_jjl_j\) takes the place of \(e(l)\), and one needs the strict subadditivity of \(\mathsf h\) itself, i.e. \(\theta<1\).

### 3.2 The theorem

The *parameters* are \(v_i\), \(i\in\Lambda\cup\Lambda'\), where \(\Lambda'\) is a finite set disjoint from \(\Lambda\). Let \(B_0=\prod_{i\in\Lambda\cup\Lambda'}[v_i^0-\tau_i,v_i^0+\tau_i]\), \(0<\tau_i\le2^{-m_0}\), and let \(v\) be uniformly distributed in \(B_0\). We assume

\[ \tau_j\ge\tfrac122^{-m_n}\qquad\text{for all }j\in\Lambda\text{ and }n\ge0\text{ with }j\le J_n. \tag{21}\]

The boxes of generation \(n\) (half-sides \(h_{n,i}\), \(i\in\Lambda\cup\Lambda'\)), \(B_n(v)\) and the \(\sigma\)-algebra \(\mathfrak F_n\) are defined as in [C], Section 4.4. For a box \(B\) and \(\vartheta>0\) let \(\|f\|_{B,\vartheta}=\sup_B|f|+\vartheta\sum_{i\in\Lambda\cup\Lambda'}\sup_B|\partial_{v_i}f|\). \([\![G]\!]_{n,\sigma}\) is the class function (4.6) of [C], formed with the classes \(c_n\), the weights \(\beta_{n,j}\), the scale \(\varsigma_n\), \(\varkappa_k=1\), and the coefficient norm \(\|\cdot\|_{B_n,\vartheta}\), \(\vartheta=2^{-m_n}\); \([\![G]\!]'_{n,\sigma}\) is the same with \(B=B_{n+1}\subset B_n\) and \(\vartheta=2^{-m_{n+1}}\). (In [C] a second version of the norm is used in order to preserve the decay of \(\omega_j-j\). This is not necessary here.)

**Theorem 2.** *There is \(m_*\), which depends only on \(C_0,\mathsf h,a\) and \(\theta'\) or \(\sigma'\), in particular not on \(N,\Lambda',\Lambda_*,(\tau_i),(I_j)\) and \(H_0\), with the following property. Let \(m_0\ge m_*\), \(I_j>0\), and let \(B_0\) be a box with (21). Let*

\[ H_0=\sum_{j\in\Lambda}\omega^{(0)}_j(v)I_jy_j+R_0+Q_0 \]

*(scale \(\varsigma_0\)) be a real series with coefficients in \(C^1(B_0)\), where \(R_0+Q_0\) has no constant term, and assume*

* *(H1) \(|\omega_j^{(0)}-j^2|\le C_0\) and \(\sum_{i\in\Lambda\cup\Lambda'}\sup_{B_0}|\partial_{v_i}\omega_j^{(0)}|\le C_0\) for all \(j\in\Lambda\); there is \(\Lambda_*\subset\Lambda\cup\Lambda'\) with at most \(C_0\) elements and with \(\tau_i\ge\frac122^{-m_0}\) for \(i\in\Lambda_*\), such that for every \(\varepsilon\in\{-1,0,1\}^\Lambda\) there is \(e\in\mathbb R^{\Lambda\cup\Lambda'}\) with \(|e_i|\le C_0\), \(e_i=0\) unless \(i\in\Lambda_*\), or \(i\in\Lambda\) and \(\varepsilon_i\ne0\), and*

\[ \Bigl|\sum_ie_i\,\partial_{v_i}\omega_j^{(0)}(v)-\varepsilon_j\Bigr|\le\tfrac18\qquad(j\in\Lambda,\ v\in B_0); \]

* *(H2) \(\bigl\|[\![R_0]\!]_{0,1}\bigr\|_{g_0}\le2^{-m_0/100}\) and \(\bigl\|[\![Q_0]\!]_{0,1}\bigr\|_{g_0}\le2^{-m_0/100}\).*

*Then there is a Borel set \(G\subset B_0\) with \(\mathbb P(G)\ge1-2^{-m_0/2}\) such that for every \(v\in G\) there are \(\omega\in\mathbb R^\Lambda\) and real analytic \(A_k:\mathbb T^\Lambda\to\mathbb C\) with the following properties. Let \(\mathbf K(\theta)\) be the real point with \(z_k=e^{\mathrm i\theta_k}(1+A_k(\theta))\).*

*(a) For every \(\theta\in\mathbb T^\Lambda\) the function \(t\mapsto\mathbf K(\theta+t\omega)\) is a solution of the Hamiltonian equations of \(H_0\) (bracket (4.1) of [C] with \(\varsigma=\varsigma_0\)) at the parameter value \(v\).*

*(b) \(|A|^\circ:=\sup_{k}\sum_l\max_{j\in\operatorname{supp}l\cup\{k\}}(I_k/I_j)^{s/2}\,|A_{k,l}|^s\,e^{s|l|/2}\le2^{-m_0/300}\), where \(A_{k,l}\) are the Fourier coefficients of \(A_k\).*

*(c) \(|\omega_j-\omega_j^{(0)}(v)|\le2^{-8m_0}\) for all \(j\in\Lambda\).*

*(d) \(\omega\) is a Borel function of \(v\in G\). If \(n\ge0\), \(l\ne0\), \(\operatorname{supp}l\subset[1,J_n]\) and \(|l|\le2^{m_n}\), then \(\mathbb P(v\in G,\ |l\cdot\omega(v)|\le2^{-2m_n})\le2^{-0.9m_n}\).*

*(e) \(\int_\gamma\mathbf K^*\alpha=\int_\gamma\sum_kI_kd\theta_k\) for every piecewise \(C^1\) closed curve \(\gamma\) in \(\mathbb T^\Lambda\), where \(\alpha=\frac1{2\mathrm i}\sum_kI_k(\bar z_kdz_k-z_kd\bar z_k)\).*

As in [C], \(J_n\) is a real number, and \(e_\mu\), \(\mu=(l,m)\ne(0,0)\), is of type \(R\) at level \(n\) if \(|m|\le1\) and \(a_n(\mu)\le2\), of type \(Q\) otherwise. We may assume that \(R_0\) and \(Q_0\) are the parts of type \(R\) and \(Q\) at level \(0\); then (H2) holds with \(\epsilon_0=2\cdot2^{-m_0/100}\).

### 3.3 Small divisors

A vector \(l\in\mathbb Z^\Lambda\) is called \(n\)-admissible if \(l\ne0\) and \(\sum_{j>J_n}|l_j|\le2\). For \(c\in\mathcal C_n\) let \(c_{\rm low}\) be the first component of \(c\), and \(\mathcal L_n(c)\) the set of all \(n\)-admissible \(l\) with \(c_n(l)=c\); so \(l_{\rm low}=c_{\rm low}\) for these \(l\). \(\mathcal L_n(0)=\emptyset\), because \(c_n(l)=0\) implies \(l_{\rm low}=0\) and \(l=\mathbf e_a-\mathbf e_b\) with \(a^2=b^2\). Let \(\omega:B_n\to\mathbb R^\Lambda\) be \(C^1\) with

\[ |\omega_j-j^2|\le2C_0,\qquad\sum_{i\in\Lambda\cup\Lambda'}\sup_{B_n}|\partial_{v_i}(\omega_j-\omega_j^{(0)})|\le\frac1{8C_0}\qquad(j\in\Lambda). \tag{22}\]

Let \(E_n=2^{m_n/20}\), and let \(B_{n+1}\subset B_n\) be a box of generation \(n+1\) with centre \(v_*\). A class \(c\in\mathcal C_n\) is called *bad* for \(B_{n+1}\) if \(c_{\rm low}\ne0\) and

\[ |c_{\rm low}|>K_n,\quad\text{or}\quad|e(c)|>E_n,\quad\text{or}\quad|l\cdot\omega(v_*)|<\chi_n\ \text{ for some }l\in\mathcal L_n(c). \tag{23}\]

If \(c\) is bad, so is \(-c\).

**Lemma 3.** *Let \(m_0\) be large and let (22) hold.*

*(a) If \(c\) is not bad for \(B_{n+1}\) and \(l\in\mathcal L_n(c)\), then \(\|(l\cdot\omega)^{-1}\|_{B_{n+1},\,2^{-m_{n+1}}}\le3\chi_n^{-1}\).*

*(b) For \(l\in\mathcal L_n(c)\), \(c_{\rm low}\ne0\), and \(\chi>0\): \(\mathbb P(|l\cdot\omega(v)|\le\chi\mid v\in B_n)\le16C_0^2\,2^{m_n}\chi\).*

*(c) If \(0<|c_{\rm low}|\le K_n\) and \(|e(c)|\le E_n\), then \(\mathbb P(c\text{ is bad for }B_{n+1}(v)\mid v\in B_n)\le2^{-2m_n}\).*

*Proof.* Let \(l\in\mathcal L_n(c)\) and \(D_l=l\cdot\omega\). By (H1) and (22) \(\sum_i\sup_{B_n}|\partial_{v_i}D_l|\le2C_0(|c_{\rm low}|+2)\).

(a) If \(c_{\rm low}=0\), then \(l=\pm\mathbf e_a\), \(l=\pm(\mathbf e_a+\mathbf e_b)\), or \(l=\mathbf e_a-\mathbf e_b\) with \(a\ne b\), where \(a,b>J_n\). As \(|a^2-b^2|\ge a+b\), \(|D_l|\ge J_n-4C_0\ge\frac12\) on \(B_n\). If \(0<|c_{\rm low}|\le K_n\), then for \(v\in B_{n+1}\)

\[ |D_l(v)-D_l(v_*)|\le2C_0(K_n+2)2^{-m_{n+1}}\le\tfrac1{12}\chi_n. \tag{24}\]

So in both cases \(|D_l|\ge\frac{11}{12}\chi_n\) on \(B_{n+1}\), and the norm is at most \(\frac{12}{11}\chi_n^{-1}+2^{-m_{n+1}}\cdot2C_0(K_n+2)\cdot2\chi_n^{-2}\le3\chi_n^{-1}\).

(b) Let \(\varepsilon_j=\operatorname{sgn}l_j\) for \(j\le J_n\), \(\varepsilon_j=0\) for \(j>J_n\), and let \(e\) be the vector in (H1). Along the lines \(w+te\)

\[ \tfrac d{dt}D_l=\sum_jl_j\sum_ie_i\partial_{v_i}\omega_j\ge|c_{\rm low}|-\bigl(\tfrac18+\tfrac18\bigr)(|c_{\rm low}|+2)\ge\tfrac14|c_{\rm low}| . \]

So on each such line the set of \(t\) with \(w+te\in B_n\) and \(|D_l|\le\chi\) lies in an interval of length \(8\chi/|c_{\rm low}|\). We parametrise \(B_n\) by the points \(w\) of the part of the boundary at which the direction \(e\) enters \(B_n\), and by \(t\ge0\): \(dv=|e\cdot\nu(w)|dS(w)dt\) with the unit normal \(\nu\). This part of the boundary consists of one face orthogonal to the \(i\)-th axis for each \(i\) with \(e_i\ne0\); there \(|e\cdot\nu|=|e_i|\le C_0\), and the area is \(\operatorname{vol}(B_n)/(2h_{n,i})\). These \(i\) belong to \(\Lambda_*\), or they are elements of \(\Lambda\) with \(i\le J_n\), \(l_i\ne0\). So there are at most \(|c_{\rm low}|+C_0\) of them, and \(h_{n,i}\ge\frac122^{-m_n}\) by (21) and the assumption on \(\Lambda_*\). Hence the conditional probability is at most \(\frac{8\chi}{|c_{\rm low}|}\,C_0\,2^{m_n}(|c_{\rm low}|+C_0)\le16C_0^2\,2^{m_n}\chi\).

(c) Let \(e_1\) be the last component of \(c\). Then \(|e_1|\le|e(c)|+J_n^2|c_{\rm low}|\le E_n+J_n^2K_n\le2^{0.06m_n}\). The part \((l_j)_{j>J_n}\) of a vector \(l\in\mathcal L_n(c)\) is \(0\), or \(\pm\mathbf e_a\) with \(a^2=|e_1|\), or \(\pm(\mathbf e_a+\mathbf e_b)\) with \(a\le b\), \(a^2+b^2=|e_1|\), or \(\pm(\mathbf e_b-\mathbf e_a)\) with \(a<b\), \(b^2-a^2=|e_1|\). The second and the third component of \(c\) determine which of these cases occurs, and the sign; and in each case \(l\) is determined by \(c\) and \(a\). As \(a\le|e_1|\) in all cases, \(\mathcal L_n(c)\) has at most \(|e_1|+1\) elements. If \(c\) is bad for \(B_{n+1}(v)\), then by (24) \(|D_l(v)|<2\chi_n\) for one of these \(l\). So by (b) the conditional probability is at most \((2^{0.06m_n}+1)\cdot16C_0^2\,2^{m_n}\cdot2\chi_n\le2^{-2m_n}\). ∎

For the wave equation a class contains infinitely many (for \(N\to\infty\)) divisors, which accumulate at one point, and the decay of \(\omega_j-j\) is needed in order to treat them. Here a class \(c\) contains at most \(|e(c)|+J_n^2|c_{\rm low}|+1\) divisors. The classes with \(0<|c_{\rm low}|\le K_n\), \(|e(c)|>E_n\) are postponed for convenience, and the second factor in \(g_n\) serves only this purpose. (With a slightly larger \(E_n\) they have no small divisors, because \(|l\cdot\omega|\ge|e(c)|-2C_0(K_n+2)\).)

### 3.4 Proof of Theorem 2

We go through Sections 4.6–4.9 of [C]. Let \(\epsilon_n=2\cdot2^{-m_n/100}\).

*One level (Section 4.6).* The construction of the \(H_n\), the decomposition \(E=E^Z+E^{\rm good}+E^{\rm bad}+E^Q\), the \(200\) substeps and the majorants \(\hat y_i,\hat e_i,\hat b\) are the same, with (22) in place of (4.10) and Lemma 3(a) in place of Lemma 4.6(a). It is used that \(g_n\) is submultiplicative, \(g_n(0)=1\), \(\beta_{n,j}\ge1\), and that the set of the bad classes is symmetric. In particular \(\hat b\) does not depend on the choice of the bad classes, \(\|\hat b\|\le2\|\hat r_n\|\le2\epsilon_n\), and (4.15) holds. As \(\varkappa_k=1\) now, (4.16) becomes

\[ \sup_{B_{n+1}}|\omega_j^{(n+1)}-\omega_j^{(n)}|\le2^{-9m_n},\qquad\sum_i\sup_{B_{n+1}}|\partial_{v_i}(\omega_j^{(n+1)}-\omega_j^{(n)})|\le2^{-5m_n}, \tag{25}\]

so (22) is preserved in the iteration, if \(m_0\) is large.

*Transition to the next level (Section 4.7).* *Lemma 4.7 of [C] holds, with the same bounds for \(\Theta_a\), and for the part of \(E\) which consists of the monomials with \(|e(l)|>E_n\) with the additional factor \(\exp(-s2^{-n-7}E_n)\) on the right hand side.* Indeed, with \(\Delta\) from Lemma 2 the quotient of the weights of the levels \(n+1\) and \(n\) for the row \(k\) and the monomial \(\mu=(l,m)\) is

\[ \exp\bigl(-s\,\mathsf d_n\Delta-s\,2^{-n-7}|e(l)|-s(\sigma''-\sigma_{n+1})|\mu|\bigr), \]

since \(\mathsf b_n-\mathsf b_{n+1}=\mathsf d_n\). By Lemma 2 it is at most \(1\), and for \(a=a_n(\mu)\ge3\) at most \(e^{-s\mathsf d_n\eta(a-2)\mathsf h(J_n)}=2^{-(a-2)m_n/5}\). The number of classes of level \(n+1\) which are contained in a given class \(c\) of level \(n\) and contain monomials with \(a_n(\mu)=a\) is at most \((3J_{n+1})^a\), as in [C]. If \(a\le2\), then \(l=0\) or \(l\) is \(n\)-admissible, and \((l_j)_{j>J_n}\) is determined by \(c\) and its smallest index (see the proof of Lemma 3(c)); so this number is at most \(J_{n+1}+1\). By (20) \(J_{n+1}\le2^{0.004m_n}\), and the bounds for \(\Theta_a\) follow as in [C].

(4.17) and the estimate of the contribution of \(Y_{200}\) do not change. The contribution of \(\rho_n^{-1}B^{\rm bad}\) to \(\|\hat r_{n+1}\|\) is at most \(3\cdot2^{0.105m_n}(S_1+S_2+S_3)\), where \(S_1=\sum g_n(c)\mathbf 1_{\{c\text{ bad for }B_{n+1}(v)\}}\hat b(c)\) is the sum over the classes with \(0<|c_{\rm low}|\le K_n\), \(|e(c)|\le E_n\), \(S_2\) belongs to the classes with \(|c_{\rm low}|>K_n\), and \(S_3\) to those with \(0<|c_{\rm low}|\le K_n\), \(|e(c)|>E_n\). As in [C] \(S_2\le e^{-s\delta_nK_n}\|\hat b\|\le2^{-m_n}\), and by the additional factor \(S_3\le\exp(-s2^{-n-7}E_n)\|\hat b\|\le2^{-m_n}\) for \(m_0\) large.

*The measure (Section 4.8).* \(\hat b\) is \(\mathfrak F_n\)-measurable (it is formed from \(\hat r_n,\hat q_n\) alone, and these depend only on \(B_n(v)\), which determines the boxes and all decisions of the levels \(<n\)), so by Lemma 3(c) \(\mathbb E(S_1\mid\mathfrak F_n)\le2^{-2m_n}\|\hat b\|\) on \(G_n\), and the conclusion \(\mathbb P(G_n\setminus G_{n+1})\le2^{-0.7m_n}\), \(\mathbb P(B_0\setminus G)\le2^{-m_0/2}\) is the same.

*The torus (Section 4.9).* Lemma 4.8 of [C] holds with \(\Gamma_n=1\): we need \(\beta_{n,k}^2\le e^{\mathsf b_n\bar{\mathsf H}(e(l))}\prod_j\beta_{n,j}^{d_j(\mu)}\) for \(k\in\operatorname{supp}\mu\), and this is \(\Delta\ge0\). In (4.20) the factor \(1/j\) has to be omitted: \(|\omega_j-\omega^{(n)}_j(v)|\le2\cdot2^{-9m_n}\) by (25). This gives (c). The construction of \(\mathbf K\), the proofs of (a), (b), (e) do not change. For (d) let \(v\in G\) and \(|l\cdot\omega(v)|\le2^{-2m_n}\). Then \(|l\cdot\omega^{(n)}(v)|\le2^{-2m_n}+2|l|2^{-9m_n}\le2\cdot2^{-2m_n}\), and Lemma 3(b) on the boxes \(B_n\subset G_{n-1}\) gives the bound \(16C_0^2\,2^{m_n}\cdot2\cdot2^{-2m_n}\le2^{-0.9m_n}\). ∎

## 4. Tori of the truncated systems

### 4.1 The Hamiltonian in the coordinates of Section 3

Let \(N\ge J_*\), and let \(\Xi=\Xi^{(N)}\) and \(P'\) be the map and the series of Proposition 1 for \(P^{(N)}\), so \(H^{(N)}\circ\Xi=\mathcal N+P'\). By (8), as \(d_k(\gamma)\ge1\) for \(k\in\operatorname{supp}\gamma\),

\[ \|P'_\gamma\|_*\le C|\mu|\,k^{-3}\,r_0^{2-|\gamma|}\,e^{-|e(\gamma)|/4}\,\Pi(\gamma)^{3/2}\quad(k\in\operatorname{supp}\gamma),\qquad\text{and (8) holds with }\varepsilon=C|\mu| . \tag{26}\]

Let \(I_j\) be as in (3), \(m_0\in\mathbb N\) (to be chosen in (29)), \(\varsigma_0=2^{-m_0/(30s)}\) and

\[ q_j=I_j^{1/2}\bar z_j,\qquad\bar q_j=I_j^{1/2}z_j\qquad(j\le N). \tag{27}\]

As in [C], Section 5.1, the equations of \(H^{(N)}\circ\Xi\) are the equations of

\[ H_0=\sum_{j\le N}\lambda_j^{(N)}I_jy_j+\varsigma_0^{-1}P' \]

with the bracket (4.1) of [C], \(\varsigma=\varsigma_0\). The identity \((\mathcal N+P^{(N)})\circ\Xi=\mathcal N+P'\) is used only near the torus of Theorem 2 (Theorem 8). There \(|\mathbf q'_j|,|\overline{\mathbf q'_j}|\le C_4j^{-3/2}<Rj^{-3/2}\) by Proposition 5(b), so these points belong to the domain of \(\Xi\). In Section 6.4 \(|\mathbf q'_j|\le C_6j^{-5/2}\). As \(C_4,C_6<R\), a neighbourhood of the torus belongs to the domain of \(\Xi\). For \(m_0\) large (27) even maps the whole domain of level \(0\) into it. In Section 4 \(\mathsf b_0\le\frac14\mathfrak r\), and (33) gives \(\mathrm eI_j^{1/2}\beta_{0,j}\le\mathrm e\,(e^{-\mathfrak r\mathsf h(j)})^{3/4}\le\mathrm eC_4j^{-21/8}\le Rj^{-3/2}\). In Section 6.4 \(\mathrm eI_j^{1/2}\beta_{0,j}\le\mathrm e\,2^\ell j^{-\mathsf B}\le Rj^{-3/2}\) by (46) and \(R\ge2C_6\). There is no circle: the first estimate in Proposition 5(b) follows from Theorem 2(b), (30) and (33) alone.

*Boxes.* \(\Lambda=\{1,\dots,N\}\), with the parameters \(v_i\); \(\Lambda'\) is the set of the \(i\le N\) with \(\kappa'_i>0\), considered as different from the elements of \(\Lambda\), with the parameters \(v'_i\); \(\Lambda_*\) consists of the \(i\in\Lambda\) and the \(i\in\Lambda'\) with \(i\le J_*\), so it has at most \(2J_*\le C_0\) elements. If \(\kappa_i\le2^{-m_0}\), let \(\tau_i=\kappa_i\). Otherwise divide \([-\kappa_i,\kappa_i]\) into \(2^h\) equal intervals of half-length \(\tau_i\in(2^{-m_0-1},2^{-m_0}]\). The same is done for the parameters \(v_i'\). This gives a partition of \(\mathcal V_N\) into boxes \(B_0\). For \(j\in\Lambda\), \(j\le J_n\) we have \(\kappa_j\ge2^{-m_n/2}\) by (20), so \(\tau_j\ge\min(\kappa_j,\frac122^{-m_0})\ge\frac122^{-m_n}\), which is (21). If \(m_0\) is large, then \(\kappa_i>2^{-m_0}\) or \(\kappa_i'>2^{-m_0}\), respectively, for the finitely many elements of \(\Lambda_*\), hence \(\tau_i\ge\frac122^{-m_0}\) for them, and for two points \(v,v^*\) of a box \(B_0\)

\[ \|V_v^{(N)}-V_{v^*}^{(N)}\|_\infty\le4\sum_i\bigl(\min(\kappa_i,2^{-m_0})+\min(\kappa_i',2^{-m_0})\bigr)\le\delta_0 . \]

So by (4) and (5) the frequencies \(\omega_j^{(0)}=\lambda_j^{(N)}\) satisfy (H1) on every box \(B_0\).

**Lemma 4.** *There is a number \(r_*\), which depends on \(\mathsf h\) and \(\mathfrak r\) only, such that for \(r_0\ge r_*\) and for \(m_0\) large (depending also on \(\mathfrak r\)) on each of these boxes*

\[ \bigl\|[\![\varsigma_0^{-1}P']\!]_{0,1}\bigr\|_{g_0}\le C_2\,J_0\,\varsigma_0^{-s}|\mu|^s, \]

*where \(C_2\) does not depend on \(N\) and \(m_0\) (but on \(r_0\)).*

*Proof.* *Step 1: one monomial.* Let \(\gamma=(\alpha,\alpha')\), \(q=|\gamma|\). We have \(q^\gamma=\prod_jI_j^{d_j(\gamma)/2}\bar z_j^{\alpha_j}z_j^{\alpha_j'}\). By Lemma 4.1 of [C] this is a sum of monomials \(e_\nu\) with coefficients \(a_\nu\ge0\), with \(\operatorname{supp}\nu\subset\operatorname{supp}\gamma\), with the charge vector \(l(\gamma)=\alpha'-\alpha\), and with \(\sum_\nu a_\nu^sw_1(\nu)\le\prod_j(e\beta_{0,j})^{sd_j(\gamma)}\) (without the factors \(I_j\)). Note \(e(l(\gamma))=e(\gamma)\), and \(\|\cdot\|_{B_0,2^{-m_0}}\le\|\cdot\|_*\). Therefore for every class \(c\) of level \(0\)

\[ [\![\varsigma_0^{-1}P']\!]_{0,1}(c)\le\varsigma_0^{-s}\sup_k\sum_{\gamma:\,l(\gamma)\in c,\ k\in\operatorname{supp}\gamma}T_{k,\gamma}^s,\qquad T_{k,\gamma}=I_k^{-1}\beta_{0,k}^{-2}\max_{j\in\operatorname{supp}\gamma}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}\|P'_\gamma\|_*\prod_j(I_j^{1/2}e\beta_{0,j})^{d_j(\gamma)} . \]

Let \(n_1\ge n_2\ge\dots\ge n_q\) be the modes of \(\gamma\) and \(e=e(\gamma)\). By (3) \(I_k^{-1}\le2e^{2\mathfrak r\mathsf h(k)}\), the maximum is at most \(2e^{\mathfrak r(\mathsf h(n_1)-\mathsf h(k))}\), and \(\prod_jI_j^{d_j/2}\le e^{-\mathfrak r\sum_i\mathsf h(n_i)}\). With (26) we get

\[ T_{k,\gamma}\le C|\mu|\,r_0^2\Bigl(\frac{\mathrm e}{r_0}\Bigr)^qe^{-|e|/4}\,k^{-3}\prod_in_i^{3/2}\,\exp(\mathsf E),\qquad\mathsf E=\mathfrak r\Bigl(\mathsf h(k)-\sum_{i\ge2}\mathsf h(n_i)\Bigr)+\mathsf b_0\Bigl(\sum_i\mathsf h(n_i)-2\mathsf h(k)\Bigr), \]

where \(\mathrm e\) is Euler's number. As \(e\) is a sum of the numbers \(\pm n_i^2\), \(n_1^2\le|e|+\sum_{i\ge2}n_i^2\), and (18) gives

\[ \mathsf h(n_1)\le\mathsf h(n_2)+\bar{\mathsf H}(e)+(1-\eta)\sum_{i\ge3}\mathsf h(n_i) \]

(the largest of the numbers \(n_2^2,\dots,n_q^2,|e|\) is \(n_2^2\) or \(|e|\)). Hence

\[ \mathsf E\le-(\mathfrak r-2\mathsf b_0)\bigl(\mathsf h(n_1)-\mathsf h(k)\bigr)+\mathfrak r\bar{\mathsf H}(e)-(\mathfrak r\eta-\mathsf b_0)\sum_{i\ge3}\mathsf h(n_i). \]

For \(m_0\) large \(\mathsf b_0\le\frac14\mathfrak r\eta\). We have \(k^{-3}n_1^{3/2}n_2^{3/2}\le(n_1/k)^3\), and by (19) with suitable \(L\)

\[ \Bigl(\frac{n_1}k\Bigr)^3e^{-\frac12\mathfrak r(\mathsf h(n_1)-\mathsf h(k))}\le C\Bigl(\frac k{n_1}\Bigr)^{2/s},\qquad n^{3/2}e^{-\frac12\mathfrak r\eta\mathsf h(n)}\le C_3n^{-4/s},\qquad\mathfrak r\bar{\mathsf H}(e)\le\tfrac18|e|+C, \]

where \(C_3\ge1\) depends on \(\mathsf h\) and \(\mathfrak r\) only. If \(r_0\ge8^{1/s}\mathrm eC_3\), it follows that

\[ T_{k,\gamma}^s\le A_\gamma\,\Bigl(\frac k{n_1}\Bigr)^2,\qquad A_\gamma=C|\mu|^s\,8^{-q}\,e^{-s|e|/8}\prod_{i\ge3}n_i^{-4}. \tag{28}\]

*Step 2: families.* Let \(\epsilon_i=1\) if the \(i\)-th mode belongs to a factor \(\bar q\) and \(\epsilon_i=-1\) if it belongs to a factor \(q\); so \(e=\sum_i\epsilon_in_i^2\). We combine all \(\gamma\) with the same \(\mathfrak f=(q;\epsilon_1,\dots,\epsilon_q;n_3,\dots,n_q;e)\) to a *family*. (Every \(\gamma\) belongs to at least one family.) In a family \(A_\gamma=A_{\mathfrak f}\) is constant, and \(\gamma\) is determined by \(n_1\), and also by \(n_2\), because \(\epsilon_1n_1^2+\epsilon_2n_2^2=e-\sum_{i\ge3}\epsilon_in_i^2\).

*The \(\gamma\) of a family \(\mathfrak f\) belong to at most \(2J_0\) classes of level \(0\).* There are at most \(J_0\) elements with \(n_2\le J_0\). For the others \(n_1,n_2>J_0\); so \(l(\gamma)_{\rm low}\) and \(\sum_{j>J_0}l_j\) are determined by \(\mathfrak f\), and so is \(\sum_{j>J_0}j^2l_j=e-\sum_{j\le J_0}j^2l_j\). They belong to one class.

*For fixed \(k\)* we have \(\sum_{\gamma\in\mathfrak f,\,k\in\operatorname{supp}\gamma}(k/n_1)^2\le4n_3\): there is at most one \(\gamma\) with \(n_1=k\) and at most one with \(n_2=k\), and if \(k\in\{n_3,\dots,n_q\}\), then \(\sum_{n_1\ge k}(k/n_1)^2\le2k\le2n_3\).

*Step 3: summation.* As \(\mathsf b_0\) is small for \(m_0\) large, (19) gives \(g_0(l(\gamma))=\exp(s\mathsf b_0\bar{\mathsf H}(e)+s2^{-6}|e|)\le Ce^{s|e|/16}\). Hence

\[ \bigl\|[\![\varsigma_0^{-1}P']\!]_{0,1}\bigr\|_{g_0}\le\varsigma_0^{-s}\sum_{\mathfrak f}2J_0\,Ce^{s|e|/16}\,4n_3A_{\mathfrak f}\le C|\mu|^sJ_0\varsigma_0^{-s}\sum_{q\ge4}2^q8^{-q}\sum_{e\in\mathbb Z}e^{-s|e|/16}\sum_{n_3,\dots,n_q\ge1}\prod_{i\ge3}n_i^{-3}, \]

where \(2^q\) counts the signs. The last sum is \(\zeta(3)^{q-2}\le2^{q/2}\), and \(\sum_q2^q8^{-q}2^{q/2}<\infty\). ∎

*Choice of \(m_0\).* By (20) \(J_0\le2^{m_0/1000}\). Let \(m_0\) be the largest integer with

\[ C_2|\mu|^s2^{(\frac1{1000}+\frac1{30})m_0}\le2^{-m_0/100}. \tag{29}\]

For \(|\mu|\) small \(m_0\) is large, and Theorem 2 can be applied to \(H_0\) on every box \(B_0\) (with \(R_0=\varsigma_0^{-1}P'\) without its constant term, \(Q_0=0\)). As \(\frac1{1000}+\frac1{30}+\frac1{100}\le\frac1{22}\) and \(m_0+1\) violates (29),

\[ 2^{-m_0}\le C|\mu|^{22s}. \tag{30}\]

### 4.2 The tori

Let \(\mathcal G'_N\subset\mathcal V_N\) be the union of the sets \(G\) of Theorem 2 over all boxes \(B_0\). By (30) \(\mathbb P(\mathcal V_N\setminus\mathcal G_N')\le2^{-m_0/2}\le C|\mu|^{1/100}\). Let \(l^{(1)},l^{(2)},\dots\) be an enumeration of all finitely supported \(l\in\mathbb Z^{\mathbb N}\setminus\{0\}\). For each \(i\) choose \(n_i\) with \(|l^{(i)}|\le2^{m_{n_i}}\), \(\operatorname{supp}l^{(i)}\subset[1,J_{n_i}]\) and \(2^{-0.9m_{n_i}}\le2^{-i}|\mu|\), and put \(\gamma_i=2^{-2m_{n_i}}\). These numbers do not depend on \(N\). Let \(\mathcal G_N\) be the set of all \(v\in\mathcal G'_N\) with

\[ |l^{(i)}\cdot\omega(v)|>\gamma_i\qquad\text{for all }i\text{ with }\operatorname{supp}l^{(i)}\subset\{1,\dots,N\}. \tag{31}\]

By Theorem 2(d) \(\mathbb P(\mathcal V_N\setminus\mathcal G_N)\le C|\mu|^{1/100}\).

Let \(v\in\mathcal G_N\), \(\omega^{(N)}=\omega(v)\), let \(A_j\) be as in Theorem 2, \(g_j=\overline{A_j}\) (for real \(\theta\)), and

\[ \mathbf q'_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta)),\qquad\mathbf q=\Xi(\mathbf q')\quad\text{(the }q\text{-components of }\Xi\text{ at }(\mathbf q',\overline{\mathbf q'})). \tag{32}\]

For \(f(\theta)=\sum_lf_le^{\mathrm il\cdot\theta}\) let \(|f|_{\mathfrak w}=\sum_l\mathfrak w(l)|f_l|\), \(\mathfrak w(l)=e^{|l|/2}\max_{j\in\operatorname{supp}l}j\), \(\mathfrak w(0)=1\), and \(|f|_{[j]}=\sum_{l:\,\operatorname{supp}l\not\subset\{1,\dots,j-1\}}|f_l|\). \(\mathfrak w\) is submultiplicative, so \(|fh|_{\mathfrak w}\le|f|_{\mathfrak w}|h|_{\mathfrak w}\).

By (19) there are constants \(C_4,C_5\ge1\), which depend on \(\mathsf h\) and \(\mathfrak r\) only, with

\[ 2n^2e^{-\mathfrak r\mathsf h(n)}\le C_4n^{-3/2}\ (n\ge1),\qquad n^{3/2}e^{-\mathfrak r\mathsf h(n)}\le C_5\,j^{3/2}e^{-\mathfrak r\mathsf h(j)}\ (n\ge j\ge1). \tag{33}\]

*Now we fix \(r_0\)* so large that \(r_0\ge r_*\) (Lemma 4) and \(R=e^{-1}r_0\ge8C_4\). This is no circle: \(r_*,C_3,C_4,C_5\) depend on \(\mathsf h\) and \(\mathfrak r\) only, and \(\rho=e^Ar_0\), the constant in (26), \(C_2\), the lower bound for \(m_0\) and \(\mu_0\) are chosen after \(r_0\), in this order.

**Proposition 5.** *For \(|\mu|\) small and \(v\in\mathcal G_N\) the following holds, with \(C\) independent of \(N\).*

*(a) For every \(\theta\in\mathbb T^N\) the function \(t\mapsto\mathbf q(\theta+t\omega^{(N)})\) is a solution of \(\mathrm i\dot q_j=\partial_{\bar q_j}H^{(N)}\), \(j\le N\). \(|\omega_j^{(N)}-\lambda_j^{(N)}|\le C|\mu|^{1/7}\) for all \(j\le N\), and (31) holds.*

*(b) \(|\mathbf q'_j|_{\mathfrak w}\le C_4j^{-3/2}\), \(|\mathbf q_j-\mathbf q_j'|_{\mathfrak w}\le C|\mu|j^{-3/2}\) and \(|\mathbf q_j|_{\mathfrak w}\le Cj^{-3/2}\) for all \(j\le N\).*

*(c) \(|\mathbf q_j(\theta)|\le Cj^{-7/2}\) for all \(j\le N\) and \(\theta\in\mathbb T^N\).*

*(d) Let \(\mathbf q_{j,l}\) be the Fourier coefficients of \(\mathbf q_j\). For all \(j\le N\)*

\[ \bigl|\mathbf q_{j,-\mathbf e_j}-I_j^{1/2}\bigr|+\sum_{\substack{l\ne-\mathbf e_j\\\operatorname{supp}l\not\subset\{1,\dots,j-1\}}}|\mathbf q_{j,l}|\le C|\mu|^{1/15}I_j^{1/2}. \]

*(e) \(-\frac1{2\pi}\int_0^{2\pi}\mathrm{Im}\sum_{k\le N}\overline{\mathbf q_k}\,\partial_{\theta_j}\mathbf q_k\,d\theta_j=I_j\) for all \(j\le N\) and all values of the other angles.*

*Proof.* *Bounds for \(g_j\).* From Theorem 2(b), \(\sum_lx_l\le(\sum_lx_l^s)^{1/s}\) and (30) we get for every \(k\le N\)

\[ \sum_l\ \max_{j\in\operatorname{supp}l\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}|g_{k,l}|\,e^{|l|/2}\le2^{-m_0/(300s)}\le C|\mu|^{22/300}\le C|\mu|^{1/15}. \tag{34}\]

If \(l\ne0\) and \(j=\max\operatorname{supp}l>k\), then by (19) \((I_k/I_j)^{1/2}\ge2^{-1/2}e^{\mathfrak r(\mathsf h(j)-\mathsf h(k))}\ge j/(Ck)\). Hence \(\max\operatorname{supp}l\le Ck\max(1,(I_k/I_j)^{1/2})\) in all cases, and (34) implies

\[ |g_k|_{\mathfrak w}\le Ck|\mu|^{1/15}\qquad(k\le N). \tag{35}\]

(b) Since \(|e^{-\mathrm i\theta_j}|_{\mathfrak w}=e^{1/2}j\), \(|\mathbf q'_j|_{\mathfrak w}\le e^{-\mathfrak r\mathsf h(j)}e^{1/2}j(1+Cj|\mu|^{1/15})\le2j^2e^{-\mathfrak r\mathsf h(j)}\le C_4j^{-3/2}\) for \(|\mu|\) small. As \(C_4\le R\), (9) gives

\[ |\mathbf q_j-\mathbf q'_j|_{\mathfrak w}=|\xi_j(\mathbf q',\overline{\mathbf q'})|_{\mathfrak w}\le\sum_\gamma\sup|\xi_{j,\gamma}|\,C_4^{|\gamma|}\Pi(\gamma)^{-3/2}\le C|\mu|j^{-3/2}. \]

(a) By Theorem 2(a) \(\mathbf q'(\theta+t\omega^{(N)})\) is a solution of the equations of \(H^{(N)}\circ\Xi\), and \(\Xi\) is symplectic. By Theorem 2(c) \(|\omega_j^{(N)}-\lambda_j^{(N)}|\le2^{-8m_0}\le C|\mu|^{0.17}\).

(c) Let \(\dot f=\sum_l\mathrm i(l\cdot\omega^{(N)})f_le^{\mathrm il\cdot\theta}\) denote the derivative along the flow. \(\mathbf q'\) solves the equations of \(\mathcal N+P'\), so \(\mathrm i\dot{\mathbf q}'_i=\lambda_i^{(N)}\mathbf q_i'+\partial_{\bar q_i}P'(\mathbf q')\). By (4) and (33) \(|\lambda_i^{(N)}\mathbf q'_i|\le(i^2+C_0)\cdot2e^{-\mathfrak r\mathsf h(i)}\le Ci^{-3/2}\). As \(|\mathbf q'_j|\le C_4j^{-3/2}\le r_0j^{-3/2}\), (8) gives \(|\partial_{\bar q_i}P'(\mathbf q')|\le\sum_\gamma d_i(\gamma)\|P'_\gamma\|_*r_0^{|\gamma|-1}\Pi(\gamma)^{-3/2}i^{3/2}\le C|\mu|i^{-3/2}\). So \(|\dot{\mathbf q}'_i|\le Ci^{-3/2}\). Differentiating \(\mathbf q_j=\mathbf q'_j+\xi_j(\mathbf q',\overline{\mathbf q'})\) we obtain

\[ |\dot{\mathbf q}_j|\le Cj^{-3/2}+\sum_\gamma\sup|\xi_{j,\gamma}|\sum_id_i(\gamma)\,Ci^{-3/2}\,(C_4i^{-3/2})^{-1}\prod_k(C_4k^{-3/2})^{d_k(\gamma)}\le Cj^{-3/2} \]

by (9), because \(|\gamma|C_4^{|\gamma|}\le(2C_4)^{|\gamma|}\le R^{|\gamma|}\). By (b) \(|\mathbf q_k|\le Ck^{-3/2}\) for all \(k\), so (6) gives \(|\partial_{\bar q_j}P^{(N)}(\mathbf q)|\le C|\mu|j^{-3/2}\). The equation \(\lambda_j^{(N)}\mathbf q_j=\mathrm i\dot{\mathbf q}_j-\partial_{\bar q_j}P^{(N)}(\mathbf q)\) and \(\lambda_j^{(N)}\ge\frac12j^2\) for \(j^2\ge2C_0\) give (c) for these \(j\). For the finitely many other \(j\) (c) follows from (b).

(d) Let \(j\) be fixed, and note that \(\mathbf q'_{k,l}=I_k^{1/2}(\delta_{l,-\mathbf e_k}+g_{k,l+\mathbf e_k})\) and \(I_i\le2I_j\) for \(i\ge j\). By (34) \(\sum_l|g_{k,l}|\le C|\mu|^{1/15}\) for all \(k\). For \(k=j\) this shows that the left hand side of (d), with \(\mathbf q'\) in place of \(\mathbf q\), is at most \(C|\mu|^{1/15}I_j^{1/2}\). Moreover \(|\mathbf q'_k|_{[j]}\le2\min\{I_k^{1/2},I_j^{1/2}\}\) for all \(k\): if \(k\ge j\), then \(|\mathbf q'_k|_{[j]}\le(1+C|\mu|^{1/15})I_k^{1/2}\) and \(I_k\le2I_j\). If \(k<j\), then \(-\mathbf e_k\) does not occur in the sum \(|\mathbf q'_k|_{[j]}\), and for every \(l\) in this sum \(\operatorname{supp}(l+\mathbf e_k)\) contains an \(i\ge j\); so the factors \((I_k/I_i)^{1/2}\ge(I_k/(2I_j))^{1/2}\) and \(1\) in (34) give \(|\mathbf q'_k|_{[j]}\le C|\mu|^{1/15}\min\{I_j^{1/2},I_k^{1/2}\}\). So it suffices to show

\[ |\xi_j(\mathbf q',\overline{\mathbf q'})|_{[j]}\le C|\mu|I_j^{1/2}. \tag{36}\]

With \(|f|_1=\sum_l|f_l|\) we have \(|fh|_{[j]}\le|f|_{[j]}|h|_1+|f|_1|h|_{[j]}\) and \(|\mathbf q'_k|_1\le2I_k^{1/2}\). Therefore

\[ |\mathbf q'^\gamma|_{[j]}\le|\gamma|2^{|\gamma|}\max_{i\in\operatorname{supp}\gamma}\min\{1,(I_j/I_i)^{1/2}\}\prod_kI_k^{d_k(\gamma)/2}. \]

By (33) \(2I_k^{1/2}\le2e^{-\mathfrak r\mathsf h(k)}\le C_4k^{-3/2}\). If \(n_1=n_1(\gamma)\ge j\), then we separate one factor with the index \(n_1\) and get \(2^{|\gamma|}\prod_kI_k^{d_k/2}\le2\,n_1^{3/2}e^{-\mathfrak r\mathsf h(n_1)}C_4^{|\gamma|-1}\Pi(\gamma)^{-3/2}\le2C_5C_4^{|\gamma|}j^{3/2}e^{-\mathfrak r\mathsf h(j)}\Pi(\gamma)^{-3/2}\). If \(n_1<j\), then we use \((I_j/I_i)^{1/2}\), omit the factor \(I_i^{1/2}\) from the product, and get for \(2^{|\gamma|}\) times the maximum times the product the bound \(2I_j^{1/2}\,i^{3/2}\,C_4^{|\gamma|-1}\,\Pi(\gamma)^{-3/2}\le2C_4^{|\gamma|}I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}\). As \(e^{-\mathfrak r\mathsf h(j)}\le2^{1/2}I_j^{1/2}\), in both cases \(|\mathbf q'^\gamma|_{[j]}\le4C_5(2C_4)^{|\gamma|}I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}\). Multiplying by \(\sup|\xi_{j,\gamma}|\), summing over \(\gamma\) and using (9) and \(2C_4\le R\) we get (36).

(e) Let \(\varpi=-\mathrm{Im}\sum_k\bar q_kdq_k\) on \(\mathbb C^N\). Then \(d\varpi=-\mathrm i\sum_kdq_k\wedge d\bar q_k\), and by (27) \(\varpi\) is the form \(\alpha\) of Theorem 2(e). Since \(\Xi\) preserves \(d\varpi\), the form \(\Xi^*\varpi-\varpi\) is closed, hence exact, on the real points of the polydisc \(\{|q_j|\le Rj^{-3/2}\}\), which form a contractible set. So for the closed curve in \(\mathbb T^N\) on which \(\theta_j\) runs from \(0\) to \(2\pi\) and the other angles are constant, the integral of \(\mathbf q^*\varpi\) is equal to the integral of \(\mathbf q'^*\varpi=\mathbf K^*\alpha\), which is \(2\pi I_j\) by Theorem 2(e). ∎

## 5. The limit \(N\to\infty\)

We follow Section 6 of [B]. Let \(\mathcal G\) be the set of all \(v\in\mathcal V\) whose truncations \((v_i,v_i')_{i\le N}\) belong to \(\mathcal G_N\) for infinitely many \(N\); then \(\mathbb P(\mathcal G)\ge1-C|\mu|^{1/100}\). Let \(v\in\mathcal G\). The sign of \(\psi_j\) and \(\psi_j^{(N)}\) is fixed by \(\psi_j'(0)>0\); since \(V^{(N)}\to V\) uniformly and the eigenvalues are simple, \(\lambda_j^{(N)}\to\lambda_j\) and \(\psi_j^{(N)}\to\psi_j\) uniformly on \([0,\pi]\), and \(\|\psi_j^{(N)}\|_\infty,\|\psi_j\|_\infty\le C\) by [B′], Lemma 2.

*Sections 6.1–6.3 of [B] apply with the changes stated in [B′], Section 4* (the choice of the signs just mentioned, and after (6.3) of [B] the sum \(\sum_j(1+\lambda_j^2)|\mathbf q_j(\theta)|^2\) is used, because eigenvalues may be \(\le0\)), with Proposition 5 in place of Proposition 5.2 of [B]. Of the tori \(\mathbf q^{(N)}\) only the bounds \(|\mathbf q_j^{(N)}|_{\mathfrak w}\le Cj^{-3/2}\), \(|\mathbf q_j^{(N)}|\le Cj^{-7/2}\) and the assertions (a), (d), (e) are used there, and for (iv) also \(|\mathbf q_j^{(N)}-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{1/15}I_j^{1/2}+C|\mu|j^{-3/2}\), which follows from (34) and Proposition 5(b). So along a subsequence \(\mathbf q_j^{(N)}\to\mathbf q_j\) and \(\omega_j^{(N)}\to\omega_j\), and \(\mathcal K(\theta)=\sum_j\mathbf q_j(\theta)\psi_j\) has the properties (i)–(v) and is injective.

It remains to consider (vi). In the following lemma \(v\in\mathcal V\) is arbitrary, and \(\Xi^{(N)}=\mathrm{id}+\xi^{(N)}\) is the map of Proposition 1 for \(P^{(N)}\), \(\xi_j^{(N)}=\sum_\gamma\xi^{(N)}_{j,\gamma}q^\gamma\); coefficients with \(j>N\) or \(\operatorname{supp}\gamma\not\subset\{1,\dots,N\}\) are defined to be \(0\). \(\Xi^{(N)}\) does not depend on the actions.

**Lemma 6.** *For all \(j\) and \(\gamma\) the limit \(\xi_{j,\gamma}=\lim_{N\to\infty}\xi_{j,\gamma}^{(N)}\) exists. Let \(\xi_j=\sum_\gamma\xi_{j,\gamma}q^\gamma\) and \(R_1=\frac12R\). Then \(\Xi=\mathrm{id}+\xi\) is defined on \(\mathfrak B=\{q\in\mathbb C^{\mathbb N}:|q_j|\le R_1j^{-3/2}\}\), \(|\xi_j|\le C|\mu|j^{-3/2}\) there, and \(\Xi\) is injective on \(\mathfrak B\).*

*Proof.* \(P_\gamma^{(N)}\) and \(\lambda_j^{(N)}\) converge for \(N\to\infty\), because \(\psi_j^{(N)}\to\psi_j\) uniformly. We show by induction on \(|\gamma|\) that the solutions \(P_\gamma^{(N)}(t)\) of (11) converge uniformly for \(t\in[0,1]\). It suffices that \(\{P,F\}_\gamma\) converges uniformly. (The sign of \(D_\gamma\) for fast \(\gamma\) does not depend on \(N\).) This is a sum over \(l\) and over the pairs \((\gamma',\gamma'')\) which produce \(\gamma\) by removing \(q_l\bar q_l\). For given \(l\) there are finitely many pairs, of degrees \(<|\gamma|\), and their contributions converge by the induction hypothesis. By the summation in the proof of Proposition 1, \(\sum_{\gamma''}d_l(\gamma'')\tilde P_{\gamma''}\Pi(\gamma'')^{-3/2}\le2\varepsilon l^{-3}\), and the same holds for \(\gamma'\); as \(\Pi(\gamma)^{-3/2}=\Pi(\gamma')^{-3/2}\Pi(\gamma'')^{-3/2}l^3\), the contribution of \(l\) is at most \(C(\gamma)l^{3-6}\). So the terms with \(l>J\) contribute at most \(C(\gamma)J^{-2}\), uniformly in \(N\) and \(t\). This proves the claim.

The coefficients of the solution \(x(\tau)=\mathrm{id}+\eta(\tau)\) of (16) are determined degree by degree: \(X_k(t)\) contains only monomials of degree \(\ge3\), so the part of degree \(r\) of \(X_k(t)\circ(\mathrm{id}+\eta(t))\) depends only on the parts of degree \(\le r-2\) of the \(\eta_j(t)\). A given coefficient of it, at \(q^\beta\), is a sum over the monomials of \(X_k(t)\) and over the choices, for each of its factors \(q_j\) or \(\bar q_j\), of this factor or of a monomial of \(\eta_j\) or \(\bar\eta_j\), respectively. For fixed \(J\) the terms in which only modes \(j\le J\) occur in the factors which are replaced are finitely many, and they converge by induction. The other terms belong to coefficients \(F_\gamma\) with \(k\in\operatorname{supp}\gamma\), \(|\gamma|\le|\beta|+1\), which contain a mode \(n>J\). By the estimate (15), and by (14) for the row \(n\), they contribute at most

\[ C(\beta)\sum_{n>J}\ \sum_{\gamma:\,n\in\operatorname{supp}\gamma}\sup|F_\gamma(t)|\,r_0^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le C(\beta)\sum_{n>J}2\varepsilon n^{-3}\le C(\beta)J^{-2}, \]

uniformly in \(N\) and \(t\). So the coefficients converge.

By (9) and Fatou's lemma \(\sum_\gamma|\xi_{j,\gamma}|R^{|\gamma|}\Pi(\gamma)^{-3/2}\le C|\mu|j^{-3/2}\). This gives the bound for \(\xi_j\), and also \(\sup_jj^{3/2}|\xi_j(q)-\xi_j(q')|\le C|\mu|\sup_jj^{3/2}|q_j-q_j'|\) on \(\mathfrak B\), because \(|\gamma|2^{-|\gamma|}\le1\). For \(C|\mu|<1\) the map \(\Xi\) is injective. ∎

Now let \(v\in\mathcal G\). By (34), (35) we may assume, after passing to a further subsequence, that also the functions \(\mathbf q'^{(N)}_j\) converge, uniformly on \(\mathbb T^{\mathbb N}\), to functions \(\mathbf q'_j=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))\) with \(|g_j|\le C|\mu|^{1/15}\); in particular \(\bigl||\mathbf q_j'(\theta)|^2/I_j-1\bigr|\le C|\mu|^{1/15}\) for all \(j\) and \(\theta\). We have \(|\mathbf q'^{(N)}_n|\le2e^{-\mathfrak r\mathsf h(n)}\le C_4n^{-3/2}\le\frac14R_1n^{-3/2}\), and \(n^{3/2}e^{-\mathfrak r\mathsf h(n)}\to0\) for \(n\to\infty\). Hence the terms with \(|\gamma|>J\) or \(n_1(\gamma)>J\) contribute to \(\xi^{(N)}_j(\mathbf q'^{(N)},\overline{\mathbf q'^{(N)}})\) at most a quantity which tends to \(0\) for \(J\to\infty\), uniformly in \(N\). The number of the other terms is finite. So we may pass to the limit in \(\mathbf q^{(N)}=\Xi^{(N)}(\mathbf q'^{(N)})\) and obtain \(\mathbf q=\Xi(\mathbf q')\). This is (vi).

*The corollaries.* The proofs in Section 7 of [B] do not change. For Corollary 2 let \(I_j^a=a_je^{-2\mathfrak r\mathsf h(j)}\), \(a_j\in[\frac12,1]\); \(\Xi\), \(m_0\), the boxes and the numbers \(n_i,\gamma_i\) do not depend on \(a\). The Theorem is proved. ∎

*The angles, and different sequences.* By Fatou's lemma Proposition 5(d) holds also in the limit \(N\to\infty\):

\[ \bigl|\mathbf q_{j,-\mathbf e_j}-I_j^{1/2}\bigr|+\sum_{\substack{l\ne-\mathbf e_j\\\operatorname{supp}l\not\subset\{1,\dots,j-1\}}}|\mathbf q_{j,l}|\le C|\mu|^{1/15}I_j^{1/2}\qquad(j\ge1). \tag{36′}\]

This is more than the first estimate in (iv). Lemma 7.1 of [C] and its proof are true here, with (36′) in place of (6.3) of [C], with the solutions \(u\) of (1) in place of the pairs \((y,y_t)\), and with the coordinates \(\mathbf q_j=\langle\psi_j,u\rangle\) in place of (1.3) of [C]. Besides this estimate the proof uses only (i), that \(\mathcal K\) is a homeomorphism onto its image, that bounded solutions are determined by their initial values, that every orbit is dense in its torus, and (iii). So, for small \(|\mu|\), among the parametrisations of the torus with a linear flow \(\mathcal K\) is determined by the property (7.1) of [C] up to a translation of the angles; and *if \(v\) belongs to the sets \(\mathcal G\) of two different sequences (3), then the two tori have no common point.*

## 6. Actions of the order of a power of \(\kappa_j\)

In the Theorem of Section 1 the actions decrease a little faster than every power of the lower bound for \(\kappa_j\). Now we show that a fixed, large power is sufficient, at the price of a weaker statement on the coordinates \(\mathbf q'\). We use the weights with losses of [C], Appendix C. *In particular, for random real analytic potentials there are tori of full dimension with exponentially decreasing actions.*

### 6.1 The result

Let \(\Upsilon:[0,\infty)\to[0,\infty)\) be continuous, nondecreasing and concave with \(\Upsilon(0)=0\), let \(c_0>0\) and

\[ \kappa_i\ge c_0e^{-\Upsilon(i^2)}\qquad(i\ge1). \tag{37}\]

**Theorem 7.** *Let (37) and (ND) hold, \(r\ge10^6\), \(M\ge2\cdot10^6\) and \(p_{\max}\ge2\). There are \(C\ge1\), \(R_1\ge4\) and \(\mu_0>0\), which depend on \(V_1,(\kappa_i),(\kappa_i'),\Upsilon,c_0,r,M\) and \(p_{\max}\), such that for \(0<|\mu|\le\mu_0\) and every sequence with*

\[ \tfrac12j^{-M}e^{-2r\Upsilon(j^2)}\le I_j\le j^{-M}e^{-2r\Upsilon(j^2)}\qquad(j\ge1) \tag{38}\]

*the assertions (i)–(v) hold as in the Theorem of Section 1, and in place of (vi)*

*(vi′) There is a map \(\Xi=\mathrm{id}+\xi\), defined and injective on \(\{q\in\mathbb C^{\mathbb N}:|q_j|\le R_1j^{-3/2}\}\), with \(|\xi_j|\le C|\mu|j^{-3/2}\), which depends on \(v,\mu,g\), on the data \(V_1,(\kappa_i),(\kappa_i')\) and on \(r,M,\Upsilon(1)\), but not on \((I_j)\), and there are continuous functions \(\mathbf q'_j:\mathbb T^{\mathbb N}\to\mathbb C\), \(|\mathbf q_j'|\le R_1j^{-3/2}\), with \(\mathbf q=\Xi(\mathbf q')\), such that for all \(j\ge1\)*

\[ \sup_\theta\bigl|\mathbf q_j'(\theta)-I_j^{1/2}e^{-\mathrm i\theta_j}\bigr|\le C|\mu|^{1/15}j^{-M/4}e^{-\frac12r\Upsilon(j^2)},\qquad\sum_{\operatorname{supp}\lambda\not\subset\{1,\dots,j-1\}}\bigl|\mathbf q'_{j,\lambda}-I_j^{1/2}\delta_{\lambda,-\mathbf e_j}\bigr|\le C|\mu|^{1/15}I_j^{1/2}, \tag{39}\]

*where \(\mathbf q'_{j,\lambda}\) are the Fourier coefficients of \(\mathbf q'_j\).*

*The Corollaries 1 and 2 of [B] hold with the same changes and with \(j^{-M}e^{-2r\Upsilon(j^2)}\) in place of \(j^{-M}\). If \(v\) belongs to the sets \(\mathcal G\) of two different sequences (38), then the two tori have no common point.*

*Examples.* \(\Upsilon(x)=a\sqrt x\): \(\kappa_i\ge c_0e^{-ai}\), *random real analytic potentials, with the actions \(j^{-M}e^{-2raj}\).* More generally \(\Upsilon(x)=ax^{\theta/2}\), \(0<\theta\le2\): \(\kappa_i\ge c_0e^{-ai^\theta}\), and the actions are \(j^{-M}e^{-2raj^\theta}\); the case \(\theta=2\) is included. \(\Upsilon(x)=K\log(1+\sqrt x)\): polynomial decay as in [B], with a larger exponent. If \(\kappa_i=c_0e^{-\Upsilon(i^2)}\), the actions are, up to a constant factor, \(j^{-M}\) times a power of \(\kappa_j\). As \(\Upsilon\) may be replaced by a larger concave function, the actions may also be \(j^{-M}e^{-2H(j^2)}\) with any continuous concave function \(H:[0,\infty)\to[0,\infty)\), \(H\ge r\Upsilon\), \(H(0)=0\).

*Comparison with Section 1.* In the case (G) we have \(\kappa_i\ge c\,e^{-bi^\theta}\) for every \(b>0\) with some \(c>0\). So Theorem 7 gives the actions \(j^{-M}e^{-2\mathfrak rj^\theta}\) for every \(\mathfrak r>0\), as the Theorem of Section 1 does up to the factor \(j^{-M}\); but (vi) is stronger than (vi′). The meaning of (39) is explained in [C], Section C.1: \(\mathbf q'_j\) is the sum of \(I_j^{1/2}e^{-\mathrm i\theta_j}(1+O(|\mu|^{1/15}))\) and of a function of the angles \(\theta_1,\dots,\theta_{j-1}\), a part of the forced response, for which only the first estimate in (39) is proved.

### 6.2 The normal form

For \(\gamma\) and \(k\ge1\) let \(\Lambda_k(\gamma)=\max\{1,n_1(\gamma)/k\}^{3/2}\). *For every \(\rho\ge1\)*

\[ \sup_{k\le N}k^3\sum_\gamma d_k(\gamma)\,\Lambda_k(\gamma)\,\|P^{(N)}_\gamma\|_*\,\rho^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le C(\rho)\,|\mu| . \tag{40}\]

Indeed, as in the proof of Lemma 2.2 of [B] the sum over \(\gamma\) is at most

\[ |\mu|\sum_p2p\,\rho^{2p-2}\sum_{j_2,\dots,j_{2p}}\Lambda\,(kj_2\cdots j_{2p})^{-3/2}\,\Bigl\|\int_0^\pi\psi_k\psi_{j_2}\cdots\psi_{j_{2p}}dx\Bigr\|_*,\qquad\Lambda\le1+\sum_{i\ge2}\Bigl(\frac{j_i}k\Bigr)^{3/2}. \]

The summand \(1\) gives (6). For the summand \((j_2/k)^{3/2}\) the factor in front of the norm is \(k^{-3}(j_3\cdots j_{2p})^{-3/2}\). We insert \(\psi_j=\sum_aU_{aj}\varphi_a\), \(\varphi_a=\sqrt{2/\pi}\sin ax\). By [B′], Lemma 2, \(\sum_j\|U_{aj}\|_*\le C\), \(\sum_a\|U_{aj}\|_*\le C\) and \(\sum_j\|U_{aj}\|_*j^{-3/2}\le Ca^{-3/2}\). So the contribution to the inner sum is at most

\[ C^{2p}k^{-3}\sum_{a_1}\|U_{a_1k}\|_*\sum_{a_3,\dots,a_{2p}}\prod_{i\ge3}a_i^{-3/2}\sum_{a_2}\Bigl|\int_0^\pi\varphi_{a_1}\cdots\varphi_{a_{2p}}dx\Bigr|\le C_pk^{-3}, \]

because for given \(a_1,a_3,\dots,a_{2p}\) the integral is different from \(0\) for at most \(2^{2p-1}\) numbers \(a_2\). The same holds for the other \(i\).

**Proposition 1′.** *Let \(\mathsf T\ge1\) and \(A=2C_0+6\). There is \(\varepsilon_1(\mathsf T)>0\) such that for every \(N\ge J_*\), every \(\rho\ge1\) and every real series \(P=\sum_{|\gamma|\ge4}P_\gamma q^\gamma\) with coefficients in \(C^1(\mathcal V_N)\) and*

\[ \sup_kk^3\sum_\gamma d_k(\gamma)\,\Lambda_k(\gamma)\,\|P_\gamma\|_*\,\rho^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le\varepsilon\le\varepsilon_1(\mathsf T) \]

*the following holds with \(R=e^{-A\mathsf T-1}\rho\). For every \(v\in\mathcal V_N\) there is a real analytic symplectic map \(\Xi=\mathrm{id}+\xi\) on \(\{|q_j|,|\bar q_j|\le Rj^{-3/2}\}\) with \((\mathcal N+P)\circ\Xi=\mathcal N+P'\), where \(P'=\sum_{|\gamma|\ge4}P'_\gamma q^\gamma\) is real, and for \(k\le N\)*

\[ k^3\sum_\gamma d_k(\gamma)\,\Lambda_k(\gamma)\,\|P'_\gamma\|_*\,(eR)^{|\gamma|-2}\,e^{\mathsf T|e(\gamma)|/4}\,\Pi(\gamma)^{-3/2}\le2\varepsilon , \tag{41}\]

\[ \sum_\gamma\sup_{\mathcal V_N}|\xi_{k,\gamma}|\,\Lambda_k(\gamma)\,R^{|\gamma|}\,\Pi(\gamma)^{-3/2}\le2e\,\mathsf T\,R\,\varepsilon\,k^{-3/2}. \tag{42}\]

*Proof.* We follow the proof of Proposition 1 on the time interval \([0,\mathsf T]\). (12) and its proof are correct for all \(0\le t'\le t\), and \(\int_0^te^{-(t-t')|\gamma|}dt'\le|\gamma|^{-1}\) for all \(t\). Let \(q^\gamma=q^{\gamma'}q^{\gamma''}/(q_l\bar q_l)\) with \(l\in\operatorname{supp}\gamma'\cap\operatorname{supp}\gamma''\), and \(k\in\operatorname{supp}\gamma'\). Then

\[ \Lambda_k(\gamma)\le\Lambda_k(\gamma')\,\Lambda_l(\gamma''), \]

since \(n_1(\gamma)\le\max\{n_1(\gamma'),n_1(\gamma'')\}\), \(n_1(\gamma'')/k=(n_1(\gamma'')/l)\cdot(l/k)\) and \(l\le n_1(\gamma')\). So the summation gives \(u_r\le\varepsilon+2u_{r-2}^2\) also for the numbers \(u_r\) which are formed with the additional weight \(\Lambda_k(\gamma)\). This proves (41), and the corresponding inequality for \(P(t)\) and \(F(t)\), \(0\le t\le\mathsf T\), with \(r_0:=eR=e^{-A\mathsf T}\rho\).

For the \(k\)-th components of the transformation we use the norms \(|f|_{R,k}=\sum_\gamma\sup_{\mathcal V_N}|f_\gamma|\Lambda_k(\gamma)R^{|\gamma|}\Pi(\gamma)^{-3/2}\) in place of \(|f|_R\). If in a monomial some factors \(q_l\) or \(\bar q_l\) are replaced by monomials \(q^{\nu_l}\), then for the same reason \(\Lambda_k\) of the result is at most \(\Lambda_k\) of the given monomial times \(\prod_l\Lambda_l(\nu_l)\). Therefore, if \(|q_l+\eta_l|_{R,l},|\bar q_l+\bar\eta_l|_{R,l}\le r_0l^{-3/2}\) for all \(l\), then as in (15)

\[ |X_k(t)\circ(\mathrm{id}+\eta)|_{R,k}\le\sum_\gamma d_k(\gamma)\sup|F_\gamma(t)|\,\Lambda_k(\gamma)\,r_0^{|\gamma|-1}\,\Pi(\gamma)^{-3/2}k^{3/2}\le2\varepsilon r_0k^{-3/2}, \]

and the estimate of the differences holds in the same way. So for \(\varepsilon\le\varepsilon_1(\mathsf T)\) the equation \(x(\tau)=\mathrm{id}+\int_\tau^{\mathsf T}X_{F(t)}(x(t))dt\), \(0\le\tau\le\mathsf T\), has a unique solution \(\mathrm{id}+\eta(\tau)\) with \(|\eta_k|_{R,k},|\bar\eta_k|_{R,k}\le2\varepsilon\mathsf Tr_0k^{-3/2}\); this gives (42). The rest of the proof does not change. ∎

### 6.3 The KAM theorem with losses

*Numbers and weights.* We keep the definitions of Section 3 except for \(J_n\), \(\beta_{n,j}\) and \(g_n\). Let \(c_2=\frac1{2000}\), \(\hat\Upsilon(x)=\Upsilon(x^2)+\log(1+x)\), \(m_{-1}=m_0/4\), and for \(n\ge-1\) let \(J_n>0\) be defined by \(\hat\Upsilon(J_n)=c_2m_n\). Let

\[ \ell=\frac{4\log2}{15sc_2}<4\cdot10^5,\qquad\mathsf S_n(x)=\ell\,\bigl(\hat\Upsilon(x)-\hat\Upsilon(J_{n-1})\bigr)_+,\qquad\beta_{n,j}=e^{\mathsf S_n(j)},\qquad g_n(l)=\exp\bigl(s\,2^{-n-6}|e(l)|\bigr)\qquad(n\ge0). \]

As in [C], Section C.2, \(J_n\le2^{m_n/1000}\), and \(\kappa_j\ge c_0e^{-c_2m_n}\ge2^{-m_n/2}\) for \(j\le J_n\), if \(m_0\) is large; \(\beta_{n,j}\ge1\) is nondecreasing in \(j\) and nonincreasing in \(n\), \(\beta_{n,j}=1\) for \(j\le J_{n-1}\), and the numbers \(\mathsf d_n(j)=\log(\beta_{n,j}/\beta_{n+1,j})\) satisfy

\[ 0\le\mathsf d_n(j)\le\bar{\mathsf d}_n:=\frac{\log2}{5s}\,m_n\quad(j\ge1),\qquad\mathsf d_n(j)=\bar{\mathsf d}_n\quad(j\ge J_n). \tag{43}\]

\(g_n\) is submultiplicative and \(g_n(0)=1\). The classes \(c_n(l)\), the boxes, the norms, the \(n\)-admissible vectors and the bad classes are defined as in Section 3, with the new numbers and weights. In the proof of Lemma 3 only \(J_n\le2^{m_n/1000}\), (21), (22) and (H1) are used, and that \(J_0\) is large. So this lemma holds. A monomial \(e_\mu\), \(\mu=(l,m)\ne(0,0)\), is now of *type \(R\)* at level \(n\) if \(l\ne0\) and \(a_n(\mu)\le2\), or if \(e_\mu\) is one of the \(y_j\); otherwise it is of *type \(Q\)*.

**Theorem 8.** *There is \(m_*\), which depends only on \(C_0\) and \(\Upsilon\), with the following property. Let \(m_0\ge m_*\), and let \(I_j>0\) satisfy*

\[ I_j^{1/2}\beta_{n,j}\le\sqrt2\,I_i^{1/2}\beta_{n,i}\qquad(n\ge0,\ 1\le i\le j\le N). \tag{44}\]

*Let \(B_0\) be a box with (21), and let \(H_0\) be as in Theorem 2 with (H1) and (H2) (with the present weights). Then the assertions of Theorem 2 hold with*

*(b′) \(\displaystyle\sum_{l\in\mathbb Z^\Lambda}V_k(l)^s\,|A_{k,l}|^s\,e^{s|l|/2}\le2^{-m_0/300}\) for all \(k\in\Lambda\), \(\displaystyle V_k(l)=\max\Bigl\{\beta_{0,k}^{-1},\max_{j\in\operatorname{supp}(l+\mathbf e_k)}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}\Bigr\}\),*

*in place of (b).* (The maximum over the empty set is \(0\), so \(V_k(-\mathbf e_k)=\beta_{0,k}^{-1}\). The same convention is used in (47).)

*Proof.* We go through Section 3.4 again, with the changes which are made in the proof of Theorem 2′ in [C], Section C.2.

*One level.* \(E^{\rm good}\) and \(E^{\rm bad}\) now contain the monomials with \(l\ne0\) and \(a_n(\mu)\le2\), whatever \(|m|\) is. For them \(l\) is \(n\)-admissible, and \(\{\mathcal N,e_\mu\}=-\mathrm i(l\cdot\omega)e_\mu\). Nothing else changes.

*Transition to the next level.* The quotient of the weights of the levels \(n+1\) and \(n\) for the row \(k\) and a monomial \(\mu=(l,m)\) with \(k\in\operatorname{supp}\mu\) is at most

\[ \exp\Bigl(2s\,\mathsf d_n(k)-s\sum_jd_j(\mu)\,\mathsf d_n(j)-s\,2^{-n-7}|e(l)|\Bigr). \]

By (43) and \(d_k(\mu)\ge1\) this is at most \(2^{m_n/5}\); it is at most \(1\) if \(l=0\), because then \(d_k(\mu)\ge2\); and it is at most \(2^{-(a-2)m_n/5}\) if \(a=a_n(\mu)\ge3\). A class of level \(n\) contains at most \((3J_{n+1})^a\) classes of level \(n+1\) in which there are monomials with \(a_n(\mu)=a\), and at most \(J_{n+1}+1\) if \(a\le2\) (Section 3.4). Hence Lemma C.1 of [C] holds here with the same bounds: \(1\) for the monomials with \(l=0\), \(\Theta_a\le2^{0.205m_n}\) for \(a\le2\), \(\sum_{a\ge3}\Theta_a\le2^{-0.18m_n}\); and for the monomials with \(|e(l)|>E_n\) there is the additional factor \(\exp(-s2^{-n-7}E_n)\). As in [C] the norms of \(\rho_n^{-1}Q'\) and \(\rho_n^{-1}Y_{200}\) at the level \(n+1\) are at most \(\frac14\epsilon_{n+1}\), and the norm of \(\rho_n^{-1}B^{\rm bad}\) is at most \(3\cdot2^{0.305m_n}(S_1+S_2+S_3)\) with the sums \(S_1,S_2,S_3\) of Section 3.4, where \(S_2,S_3\le2^{-m_n}\).

*The measure.* By Lemma 3(c) \(\mathbb E(S_1\mid\mathfrak F_n)\le2^{-2m_n}\|\hat b\|\) on \(G_n\). By Markov's inequality \(\mathbb P(G_n\setminus G_{n+1})\le2^{-m_n}\), because \(0.305-2+0.04<-1\).

*The torus.* The construction in [C], Section C.2, does not depend on the choice of the classes: since \(g_n\ge1\), the norms \([\cdot]^\bullet_{n,\sigma}\) and \([\![\cdot]\!]^\bullet_{n,\sigma}\) used there are bounded by the norms of level \(n\), (44) is the condition (C.5) of [C], and Lemma C.2 there concerns only the weights \(\beta_{n,j}\). This gives (b′), (a) and (e). (c) and (d) follow from (25) and Lemma 3(b) as in Section 3.4. ∎

### 6.4 Proof of Theorem 7

*Preparations.* Let \(\mathsf h(x)=r\Upsilon(x^2)+\frac M2\log x\) for \(x\ge1\) and \(\mathsf B=\frac M2-\ell\). (In this section \(\mathsf h\) is this function.) So \(\frac12e^{-2\mathsf h(j)}\le I_j\le e^{-2\mathsf h(j)}\), and \(r\ge2\ell\), \(\frac M2-2\ell\ge2\cdot10^5\), \(\mathsf B\ge6\cdot10^5\). For \(1\le i\le j\) and \(n\ge0\)

\[ 0\le\mathsf S_n(j)-\mathsf S_n(i)\le\ell\bigl(\Upsilon(j^2)-\Upsilon(i^2)\bigr)+\ell\log\tfrac ji, \tag{45}\]

so \(\mathsf h-\mathsf S_n\) is nondecreasing and (44) holds. As \(\mathsf S_0(j)\le\ell\hat\Upsilon(j)\),

\[ I_j^{1/2}\beta_{0,j}\le(1+j)^\ell j^{-M/2}e^{-(r-\ell)\Upsilon(j^2)}\le2^\ell j^{-\mathsf B}e^{-\frac12r\Upsilon(j^2)}. \tag{46}\]

We put \(\mathsf T=4(r\Upsilon(1)+M)\), \(C_6=2^{\ell+2}\), and choose \(r_0\), depending on \(M\) only, with

\[ r_0\ge8^{1/s}e^{1+M/2},\qquad R=e^{-1}r_0\ge2C_6 ;\qquad\text{then}\quad\rho=e^{A\mathsf T}r_0,\quad R_1=\tfrac12R . \]

By (40) Proposition 1′ can be applied to \(P^{(N)}\) with \(\varepsilon=C|\mu|\), if \(|\mu|\) is small. Let \(\Xi=\Xi^{(N)}\) and \(P'\) be the resulting map and series. The coordinates (27), the scale \(\varsigma_0\) and the boxes \(B_0\) are those of Section 4.1. (21) holds because of \(\kappa_j\ge2^{-m_n/2}\) for \(j\le J_n\), and (H1) as in Section 4.1.

**Lemma 9.** *For \(m_0\) large on each of the boxes \(\bigl\|[\![\varsigma_0^{-1}P']\!]_{0,1}\bigr\|_{g_0}\le C_2\,J_0\,\varsigma_0^{-s}|\mu|^s\), where \(C_2\) does not depend on \(N\) and \(m_0\).*

*Proof.* We follow the proof of Lemma 4. With the present \(\mathsf h\), \(\beta_{0,j}\) and with (41) we get

\[ T_{k,\gamma}\le C|\mu|\,r_0^2\Bigl(\frac{\mathrm e}{r_0}\Bigr)^qe^{-\mathsf T|e|/4}\,k^{-3}\prod_in_i^{3/2}\,\exp(\mathsf E),\qquad\mathsf E=\mathsf h(k)-\sum_{i\ge2}\mathsf h(n_i)+\sum_{i\ge1}\mathsf S_0(n_i)-2\mathsf S_0(k). \]

Let \(\mathsf u=\mathsf h-\mathsf S_0\). Then

\[ \mathsf E=-\bigl[(\mathsf h-2\mathsf S_0)(n_1)-(\mathsf h-2\mathsf S_0)(k)\bigr]+\mathsf u(n_1)-\sum_{i\ge2}\mathsf u(n_i), \]

and by (45) and \(r\ge2\ell\) the bracket is at least \((\frac M2-2\ell)\log\frac{n_1}k\). Since \(\mathsf S_0(x)=\ell\hat\Upsilon(x)-\ell\min\{\hat\Upsilon(x),\hat\Upsilon(J_{-1})\}\), we have \(\mathsf u(x)=\mathsf u_1(x^2)+\mathsf u_2(x)\) with

\[ \mathsf u_1(y)=(r-\ell)\Upsilon(y)+\ell\min\bigl\{\Upsilon(y)+\log(1+\sqrt y),\ \hat\Upsilon(J_{-1})\bigr\},\qquad\mathsf u_2(x)=\tfrac M2\log x-\ell\log(1+x). \]

The function \(\log(1+\sqrt y)\) is concave. So \(\mathsf u_1\) is concave and nondecreasing on \([0,\infty)\) with \(\mathsf u_1(0)=0\); hence it is subadditive, and \(\mathsf u_1(y)\le y\,\mathsf u_1(1)\le(r\Upsilon(1)+\ell)\,y\) for \(y\ge1\). From \(n_1^2\le|e|+\sum_{i\ge2}n_i^2\) we get \(\mathsf u_1(n_1^2)\le\sum_{i\ge2}\mathsf u_1(n_i^2)+(r\Upsilon(1)+\ell)|e|\). For \(x\ge1\) we have \(\mathsf B\log x-\ell\le\mathsf u_2(x)\le\mathsf B\log x\), and \(n_1^2\le(|e|+q)n_2^2\), \(\log(|e|+q)\le|e|+q\). So \(\mathsf u_2(n_1)-\sum_{i\ge2}\mathsf u_2(n_i)\le\mathsf B(|e|+q)+\ell q-\mathsf B\sum_{i\ge3}\log n_i\). As \(\mathsf B+\ell=\frac M2\), together

\[ \mathsf E\le-\bigl(\tfrac M2-2\ell\bigr)\log\frac{n_1}k+\bigl(r\Upsilon(1)+\tfrac M2\bigr)|e|+\tfrac M2q-\mathsf B\sum_{i\ge3}\log n_i . \]

With \(k^{-3}n_1^{3/2}n_2^{3/2}\le(n_1/k)^3\) and the choice of \(\mathsf T\) and \(r_0\)

\[ T_{k,\gamma}\le C|\mu|\Bigl(\frac{e^{1+M/2}}{r_0}\Bigr)^qe^{-|e|}\Bigl(\frac k{n_1}\Bigr)^{\frac M2-2\ell-3}\prod_{i\ge3}n_i^{-\mathsf B+\frac32},\qquad T_{k,\gamma}^s\le C|\mu|^s\,8^{-q}\,e^{-s|e|}\Bigl(\frac k{n_1}\Bigr)^2\prod_{i\ge3}n_i^{-4}. \]

This is (28), with a better factor \(e^{-s|e|}\). Now \(g_0(l(\gamma))=\exp(s2^{-6}|e|)\), and Steps 2 and 3 of the proof of Lemma 4 do not change. ∎

\(m_0\) is chosen by (29), and (30) holds. By (44) and Lemma 9 Theorem 8 can be applied on every box \(B_0\). The sets \(\mathcal G'_N\) and \(\mathcal G_N\) are defined as in Section 4.2, with the present numbers \(J_n\).

*The tori.* Let \(v\in\mathcal G_N\), let \(A_j\) be the functions of Theorem 8, \(\mathbf q'_j=I_j^{1/2}e^{-\mathrm i\theta_j}(1+\overline{A_j})\) and \(\mathbf q=\Xi(\mathbf q')\). The Fourier coefficient of \(\mathbf q_j'\) at \(\lambda=-(l+\mathbf e_j)\) is \(I_j^{1/2}(\delta_{l,0}+\overline{A_{j,l}})\). So (b′) and (30) give

\[ \sum_\lambda\mathsf V_j(\lambda)\,\bigl|\mathbf q'_{j,\lambda}-I_j^{1/2}\delta_{\lambda,-\mathbf e_j}\bigr|\,e^{|\lambda|/2}\le C|\mu|^{1/15}I_j^{1/2},\qquad\mathsf V_j(\lambda)=\max\Bigl\{\beta_{0,j}^{-1},\max_{i\in\operatorname{supp}\lambda}\Bigl(\frac{I_j}{I_i}\Bigr)^{1/2}\Bigr\}. \tag{47}\]

*Proposition 5 holds for these tori, with \(|\mathbf q'_j|_{\mathfrak w}\le C_6j^{-5/2}\) in place of the first estimate in (b).* The proof is the one of [C], Section C.4:

* (b) Let \(\lambda\ne0\) and \(i=\max\operatorname{supp}\lambda\). If \(i\le j\), then \(i\le j\beta_{0,j}\mathsf V_j(\lambda)\). If \(i>j\), then \(\mathsf V_j(\lambda)\ge(I_j/I_i)^{1/2}\ge2^{-1/2}(i/j)^{M/2}\ge i/(2j)\). So \(\mathfrak w(\lambda)\le2j\beta_{0,j}\mathsf V_j(\lambda)e^{|\lambda|/2}\), and by (47), (46) \(|\mathbf q_j'|_{\mathfrak w}\le I_j^{1/2}(e^{1/2}j+C|\mu|^{1/15}j\beta_{0,j})\le2jI_j^{1/2}\beta_{0,j}\le2^{\ell+1}j^{1-\mathsf B}\le C_6j^{-5/2}\) for \(|\mu|\) small. As \(2C_6\le R\), (42) gives \(|\mathbf q_j-\mathbf q'_j|_{\mathfrak w}\le C|\mu|j^{-3/2}\).
* (a), (e) do not change. In the proof of (c) \(C_4\) is replaced by \(C_6\), and \(|\lambda_i^{(N)}\mathbf q'_i|\le(i^2+C_0)C_6'i^{-\mathsf B}\le Ci^{-3/2}\) with \(C_6'=2^{\ell+1}\).
* (d) If \(\operatorname{supp}\lambda\not\subset\{1,\dots,j-1\}\), then there is \(i\in\operatorname{supp}\lambda\) with \(i\ge j\), so \(I_i\le2I_j\) and \(\mathsf V_k(\lambda)\ge(I_k/(2I_j))^{1/2}\) for every \(k\). By (47) the sum of \(|\mathbf q'_{k,\lambda}-I_k^{1/2}\delta_{\lambda,-\mathbf e_k}|\) over these \(\lambda\) is at most \(C|\mu|^{1/15}I_j^{1/2}\). For \(k=j\) this shows that the left hand side of (d), with \(\mathbf q'\) in place of \(\mathbf q\), is at most \(C|\mu|^{1/15}I_j^{1/2}\). The vector \(-\mathbf e_k\) is among these \(\lambda\) only if \(k\ge j\), and then \(I_k\le2I_j\); so \(|\mathbf q'_k|_{[j]}\le2I_j^{1/2}\) for all \(k\). With \(|\mathbf q_i'|_1\le C_6i^{-3/2}\) it follows that

\[ |\mathbf q'^\gamma|_{[j]}\le|\gamma|\cdot2I_j^{1/2}\,C_6^{|\gamma|}\,\Pi(\gamma)^{-3/2}\max_{i\in\operatorname{supp}\gamma}i^{3/2}\le2I_j^{1/2}j^{3/2}\,(2C_6)^{|\gamma|}\,\Lambda_j(\gamma)\,\Pi(\gamma)^{-3/2}, \]

  and (42) gives \(|\xi_j(\mathbf q',\overline{\mathbf q'})|_{[j]}\le C|\mu|I_j^{1/2}\), which is (36).

*The limit \(N\to\infty\).* We follow Section 5. For (iv) the estimate \(|\mathbf q_j^{(N)}-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{1/15}j^{-3/2}\) is used, which follows from (47), (46) and (b). So (i)–(v) hold. Lemma 6 and its proof hold for the map \(\Xi\) of Proposition 1′ (the time interval is \([0,\mathsf T]\)). By (b) we may assume that the functions \(\mathbf q_j'^{(N)}\) and all their Fourier coefficients converge, uniformly on \(\mathbb T^{\mathbb N}\), to \(\mathbf q'_j\) and its Fourier coefficients. Since \(|\mathbf q_n'^{(N)}|\le C_6n^{-5/2}\), \(2C_6\le R\), the terms with \(|\gamma|>J\) or \(n_1(\gamma)>J\) contribute to \(\xi_j^{(N)}(\mathbf q'^{(N)},\overline{\mathbf q'^{(N)}})\) at most \(C(2^{-J}+J^{-1})\), and we get \(\mathbf q=\Xi(\mathbf q')\) as in Section 5. (47) holds also in the limit, because \(m_0\) and \(\beta_{0,j}\) do not depend on \(N\). The first estimate in (39) follows from \(\mathsf V_j(\lambda)\ge\beta_{0,j}^{-1}\) and (46), as \(\mathsf B\ge\frac M4\). If \(\operatorname{supp}\lambda\not\subset\{1,\dots,j-1\}\), then there is \(i\in\operatorname{supp}\lambda\) with \(i\ge j\), so \(I_i\le2I_j\) and \(\mathsf V_j(\lambda)\ge2^{-1/2}\); this gives the second estimate. So (vi′) is proved.

*Different sequences give disjoint tori, and the corollaries.* By Proposition 5(d) the estimate (36′) holds here, too, and what is said at the end of Section 5 applies without change. The proofs of Corollary 1 and Corollary 2(a) do not change. In the proof of Corollary 2(b) the tori \(\mathcal T_a\), \(a\in S_i\), are pairwise disjoint, and \(S_i\) is uncountable, since it has positive measure. Theorem 7 is proved. ∎

### 6.5 Without the condition (ND)

If (ND) is not assumed, the Theorem of Section 1 and Theorem 7 remain true in the sense of [B′], Theorem B: *for every bounded \(V_1\), all \(\kappa_i'\ge0\) with \(\sum_i\kappa_i'<\infty\) and every \(\eta>0\) there are \(C_\eta\) and \(\mu_\eta>0\) such that for \(0<|\mu|\le\mu_\eta\) the assertions hold with \(C=C_\eta\) for all \(v\) in a set of probability at least \(1-\eta-C_\eta|\mu|^{1/100}\); the assertions of Corollary 1 (with a constant which depends on \(v\)) and of Corollary 2(b) hold for almost every \(v\).* (The map \(\Xi\) in (vi) and (vi′) may depend also on \(\eta\), because \(C_0\) does; it does not depend on \((I_j)\). The dependence on \(\eta\) can be avoided as in [B′], remark after Theorem B: Propositions 1 and 1′ use only the first two bounds in (4), and these hold on all of \(\mathcal V\) without (ND). With a separate constant for them in the definition of "fast" and in \(A\), \(\Xi\) does not depend on \(\eta\).) Indeed, (ND) was used only for (5), and (5) only for (H1) on the boxes \(B_0\). Proposition 4 of [B′] is true for all \(\kappa_i>0\) with \(\sum_i\kappa_i<\infty\); its proof does not use a lower bound for \(\kappa_i\). So for given \(\eta\) there is a compact set \(\mathcal V_\eta\subset\mathcal V\) of probability at least \(1-\eta\), such that (5) holds, with constants which depend on \(\eta\), for the potentials near the \(V_v\), \(v\in\mathcal V_\eta\), and (H1) holds on all boxes \(B_0\) which contain the first \(N\) coordinates of a point of \(\mathcal V_\eta\), if \(m_0\) and \(N\) are large. The rest is the proof of Theorem B in [B′].

## 7. What this does and does not settle

*What is proved.* For the nonlinear Schrödinger equation on \([0,\pi]\) with Dirichlet conditions, small \(|\mu|\), and a random multiplicative potential (2) with independent, uniformly distributed Fourier coefficients there are, with high probability, invariant tori of full dimension with an *explicit* rate of decay of the actions, also if the intervals for the coefficients of \(\cos2ix\) decrease much faster than every power of \(i^{-1}\). If \(\kappa_i\ge c_0e^{-\Upsilon(i^2)}\) with a concave function \(\Upsilon\), the actions can be of the exact order \(j^{-M}e^{-2r\Upsilon(j^2)}\) with \(r\ge10^6\) and \(M\ge2\cdot10^6\) (Theorem 7), so for random real analytic potentials with \(\kappa_i\ge c_0e^{-ai}\) of the order \(j^{-M}e^{-2raj}\). With actions which decrease a little faster than every power of the assumed lower bound for \(\kappa_j\) we have in addition a precise description in the normal form coordinates (Theorem of Section 1); for random real analytic potentials this is possible for the order \(e^{-2\mathfrak rj^\theta}\) with every \(\theta\in(1,2)\), \(\mathfrak r>0\). The probability is at least \(1-C|\mu|^{1/100}\) under the condition (ND); without it we have no rate: for every \(\eta>0\) the probability is at least \(1-\eta-C_\eta|\mu|^{1/100}\) if \(0<|\mu|\le\mu_\eta\), and the assertions of the Corollaries 1 and 2(b) hold for almost every \(v\) (Section 6.5).

In 1998 Bourgain wrote about the tori of full dimension for the Schrödinger equation with a "typical" potential (constructed by J. Pöschel and by himself) that there is "a very rapidly (hardly explicit) decay of the amplitudes", and that "refining the techniques to reach a more realistic decay condition is certainly a most interesting project" (*On nonlinear Schrödinger equations*, Publ. Math. IHÉS S88 (1998), 11–21, p. 20). For random potentials with polynomially decreasing Fourier coefficients [B] gives a polynomial decay of the actions. For smoother random potentials the present text gives actions which decrease like a fixed large power of the lower bound for the random coefficients.

In 1996 Bourgain constructed, for the wave equation \(u_{tt}-u_{xx}+Vu+\varepsilon f(u)=0\) with Dirichlet conditions and "typical real analytic \(V\)", almost periodic solutions with a full set of frequencies, for amplitudes with \(|a_j|\to0\) "sufficiently fast" (Geom. Funct. Anal. 6 (1996), Proposition 6.1.3, p. 229). The decay conditions are not made explicit there, and he writes that it "looks worthwhile to try to reorganize it in order to get results for a less restrictive assumption" (p. 230). Theorem 7 gives an explicit condition of this kind for the Schrödinger equation and for random real analytic potentials with independent coefficients; for the wave equation see [C], Theorem 5.

*Not settled.*

1. *Slower decay for smooth potentials.* In all our theorems the actions are, for large \(j\), smaller than a large power of \(\kappa_j\). In particular we get no tori with polynomially decreasing actions for random analytic potentials. The obstacle is the one which is described for the wave equation in [C], Section 8, item 3: at the level with the precision \(2^{-m}\) such a potential provides parameters only for the modes \(j\le Cm\), and terms with four factors in modes which are slightly larger than \(Cm\) are not small relative to the action in whose equation they occur. For the exponent \(r\ge10^6\) in Theorem 7 there is no reason but the method.

2. *Potentials with \(\kappa_i\le Ce^{-ai^\theta}\), \(\theta>2\).* The proofs use that the function \(\Upsilon\) (or \(\mathsf H\) in Section 3) is concave in the variable \(j^2\). For \(\theta>2\) the terms \(q_k\bar q_a\bar q_bq_c\) with \(k^2=a^2+b^2-c^2\) are too large already at the level \(0\). In the Theorem of Section 1 also \(\theta=2\) is excluded: for \(\mathsf h(x)=x^2\) and bounded \(c\) the product of the amplitudes in these terms is not small relative to \(I_k\), however large \(a,b\) are: \((I_aI_bI_c/I_k)^{1/2}\) is of the order \(e^{-2\mathfrak rc^2}\). So Lemma 2 is false. (The coefficients \(\int\psi_k\psi_a\psi_b\psi_c\,dx\) tend to \(0\) for \(a,b\to\infty\), but our bounds contain only \(e(\gamma)\) and do not use this.) In Theorem 7 the factor \(j^{-M}\) in the actions helps.

3. *Deterministic potentials*, for instance one fixed analytic \(V\). If only the even coefficients are random and the potential is large and not symmetric, (ND) can fail ([B′], Remark 2); then we have only the statement of Section 6.5.

4. *The full coefficients.* For \(\langle\psi_j,u(t)\rangle\) we have only the bound \(Cj^{-7/2}\), as in [B]. If the potential is analytic one expects much more. We have not examined this. In the coordinates \(q'\) of (vi) every point of the torus satisfies \(|q_j'|^2=I_j(1+O(|\mu|^{1/15}))\) for all \(j\). In the situation of Theorem 7 we prove this only up to a function of the angles of the lower modes.

5. What is said in Section 8 of [B] and in Section 6, item 4, of [B′] on the constants, the uniqueness, the stability and the measure of the tori applies here as well, except for the numbers: by (29) \(|\mu|\le C_2^{-1000}2^{-44m_0}\).

*Sources.* The method is that of [B], [B′] and [C], and what is said there about the work of others applies here. In particular: the normalization flow is due to D. Treschev (*Normalization flow*, arXiv:2303.02992v2, (1.6), (2.9)–(2.12)); the parameters \(v_i\) are those of J. Bourgain (*Construction of approximative and almost periodic solutions of perturbed linear Schrödinger and wave equations*, Geom. Funct. Anal. 6 (1996), 201–230, (4.16), (4.17)). For the quintic Schrödinger equation on the circle with a random Fourier multiplier in place of the potential Z. Tong and Y. Li (arXiv:2610.22072v4) obtain tori with polynomially decreasing actions; there the random numbers \(v_j\) are uniformly distributed in one fixed interval and do not decrease with \(j\). We have found no earlier result with an explicit rate for an equation with a time independent, non-constant multiplicative potential. (J. Rui, AIP Advances 13 (2023), 035235, Theorem 1.1, has an explicit super-exponential rate for a potential which is almost periodic in time; this theorem was read by the auditor of the present section, see `AUDIT-NLS-RAPID-DECAY-B.md`, Section 11. The preprint SSRN 5554672 of S. Li, P. Wang and X. Wu on the wave equation was not accessible to us.) This is a statement on our search, see Section 9 of [B].
