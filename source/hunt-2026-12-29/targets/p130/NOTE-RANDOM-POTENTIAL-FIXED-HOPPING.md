*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md`, `NOTE-NLS-RANDOM-POTENTIAL.md`, `NOTE-GIVEN-DATUM.md`, `NOTE-LATTICE-WITHOUT-PARAMETERS.md` and `NOTE-MARYLAND-MODEL.md` in this folder. Theorem 1 is a theorem for dimension one and every \(W>0\). Theorem 2, for \(\mathbb Z^d\), is conditional: it assumes the hypothesis (H) of Section 1.3 on the linear operator, which is proved here only for \(d=1\) (Proposition 2). For hopping between nearest neighbours and \(W>32d^2\) it is proved in every dimension in the separate note `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`, which has its own audits. Initial data with finite support, in particular one excited site, are not covered. Four other AI agents, who had no part in writing the text, audited it (`AUDIT-FIXED-HOPPING-A.md`: Sections 2 and 3; `AUDIT-FIXED-HOPPING-B.md`: Sections 4 to 6; `AUDIT-FIXED-HOPPING-C.md`: Sections 7 to 9; `AUDIT-FIXED-HOPPING-D.md`: Sections 0, 1 and 10 to 12) and found no gap, and no error in a theorem, an exponent or a constant. The reports also contain second derivations of critical steps: Lemma 4 (A, Section 4), Lemma 10(3) (B, Section 5), the conditions of the KAM theorem in Section 9.2 (C, Section 11), and Sections 10.1, 10.2 and 10.4 (D, Section 4). The corrections of the auditors are made in this version. They concern explanations, wording and references; no theorem has changed. The remarks with the words "Added after the audit" or "Added on 30 December 2026" name related results of this collection and are not covered by the audits. On 30 December 2026 an inexact explanation in Section 11, item 5, was corrected (`AUDIT-FIXED-HOPPING-HIGHER-DIMENSION-A.md`, finding F2). The paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.pdf` of 31 December 2026 contains the theorems of this note and of `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md` with complete proofs in one text; three further AI agents audited it (`AUDIT-PAPER-ALL-TIMES-1.md` to `-3.md` in the folder `targets/p189`). It is not refereed, and no human has checked it. sha256 of the version that was audited: 785bb065b9dfa6fc87026ecb99121eb422365fd35c7cbbf8e51efbc3c8c089b6.*

# The discrete nonlinear Schrödinger equation with a random potential in one dimension: almost periodic solutions and no spreading for typical small initial data with polynomial or slow exponential decay

## 0. Summary

We study the equation

\[ \mathrm i\dot q_x=V_xq_x+q_{x+1}+q_{x-1}+b_x|q_x|^2q_x\qquad(x\in\mathbb Z), \]

where the \(V_x\) are independent random variables which are uniformly distributed on \([0,W]\), and the \(b_x\) are fixed numbers of one sign, \(1\le|b_x|\le b_*\) (for instance \(b_x=1\) for all \(x\)). The disorder \(W>0\) is arbitrary; the hopping is not small. The linear part is the one-dimensional Anderson model.

* **Theorem 1.** There are an absolute constant \(M_0\) and, for every \(W>0\), a number \(\rho_0>0\) with the following property. Let \(\mathfrak a:\mathbb Z\to(0,1]\) be a function which decreases at least like \(|x|^{-M_0}\) and at most exponentially with the rate \(\rho_0\) (see (1.4)), for instance \(\mathfrak a_x=\max(1,|x|)^{-M}\) with \(M\ge M_0\), or \(\mathfrak a_x=e^{-\rho|x|}\) with \(0<\rho\le\rho_0\). Let \(A\) be small and \(a_x=A\mathfrak a_x\). Then for most potentials and most initial data \(q_x(0)=a_x^{1/2}z_x\), with independent \(z_x\) which are uniformly distributed on the unit disc (probability at least \(1-CA^c\) for the pair of potential and data), the solution is almost periodic in time with values in \(\ell^2(\mathbb Z)\), it lies on an invariant torus of full dimension, and
\[ |q_x(t)|^2\le\bigl(C\log\tfrac1{a_x}\bigr)^2\max_{|y-x|\le C\log\frac1{a_x}}a_y\le a_x^{99/100}\qquad\text{for all }x\in\mathbb Z\text{ and all }t\in\mathbb R. \]
In particular solutions with \(a_x=Ae^{-\rho|x|}\) remain exponentially localised for all times, with nearly the same rate. The actions of the eigenfunctions of the linear operator change only by the relative amount \(a_j^{1/5}\), and the frequencies are the eigenvalues plus the usual first correction.
* **Theorem 2** is the same statement in \(\mathbb Z^d\) under the hypothesis (H) that the finite volume matrices have localised eigenvectors and that the numbers \(\lambda_a-\lambda_b\), \(\lambda_a+\lambda_b-\lambda_c-\lambda_d\) have polynomial lower bounds with large probability. For \(d=1\) this is proved here (Proposition 2).

So for these data the Anderson localisation of the linear equation survives the nonlinearity for all times. We know of no other proof, for this equation with a fixed hopping, that the solutions stay localised near their initial profile for all times, or that they lie on invariant tori, on a set of data of nearly full measure. (Data of large amplitude cannot spread to arbitrarily small amplitudes, by the conservation of norm and energy: Kopidakis, Komineas, Flach and Aubry, arXiv:0710.2621v1, pp. 1–2.) The statement says nothing about data with finite support; \(M_0\) is very large and \(\rho_0\) very small. See Section 11.

*The proof.* As in [E] and [F] the torus is constructed *through* the given point, by Theorem 3 of [D], and the parameters are taken from the initial data. New in comparison with [F] are the following points.

1. *Combinations of four eigenvalues (Section 3).* The Birkhoff normal form needs lower bounds for \(\lambda_a+\lambda_b-\lambda_c-\lambda_d\). It is sufficient to show that the gradient of this function of the potential is not small, i.e. that \(\varphi_a(y)^2+\varphi_b(y)^2-\varphi_c(y)^2-\varphi_d(y)^2\) is not small for some \(y\). If the four eigenvalues and the values of the four functions at two neighbouring sites are given (12 numbers), the functions are determined by the potential. For six consecutive sites the smallness of the gradient is an event of small probability, and for different groups of six sites the conditional probabilities can be multiplied. So 70 groups are sufficient to pay for a covering of the set of the 12 numbers.

2. *Resonant neighbours and the effective potential (Section 6).* Almost surely there are infinitely many pairs of eigenfunctions which are spread over the same sites. Then the matrix \(B\) which gives the dependence of the frequencies on the actions is far from a diagonal matrix, and it is not clear that it is invertible with good bounds. We use the potential as a further parameter: we vary the action of one eigenfunction and change the potential at the same time such that the effective potential \(g_x=V_x+2b_x\sum_i\varphi_i(x)^2|u_i|^2\) is constant. Then the frequency \(\omega_j\) depends in first approximation only on the action with the same index, with the non-zero factor \(-\sum_xb_x\varphi_j(x)^4\).

3. *Frozen eigenfunctions (Sections 5, 6, 10).* The eigenfunctions depend on the potential in a complicated way. We divide the set of the potentials into small boxes, choose in every box one good potential \(V^0\), and work with the eigenfunctions of \(V^0\) for all potentials of the box. The difference \(V-V^0\) is a small quadratic perturbation, which is treated together with the nonlinearity.

**Conventions.** [A] is `RESULT.md` with its list `CORRECTIONS.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`, [D] is `NOTE-GIVEN-DATUM.md`, [E] is `NOTE-LATTICE-WITHOUT-PARAMETERS.md`, [F] is `NOTE-MARYLAND-MODEL.md`; all are in this folder. The proof uses Theorem 3 of [D] and Section 2 of [A] (the quasi-norms and Lemmas 1, 2); both are quoted, in Sections 7.1 and 9.1. Everything else is proved here. [E] and [F] are not used; the plan of Sections 4–10 is similar to the one of [F]. \(C\) denotes constants which may change from line to line. The potential is \(V\), the hopping matrix is \(T\); \(T_1,\dots,T_5,T',T''\) are remainders in normal forms. \(\kappa,g,\eta,\epsilon,s\) have in Sections 2 and 3 a meaning which is different from the one in Sections 4–10. \(g_x\) is the effective potential in Section 6, \(g_{0,j}\) are fixed numbers, and \(g_j(\theta)\) are functions on the torus in Sections 9 and 10.

## 1. Results

### 1.1 The equation and the probability space

Let \(J=\mathbb Z^d\), \(|x|=|x|_\infty\), \(w_x=\max(1,|x|)\). We consider

\[ \mathrm i\dot q_x=V_xq_x+\sum_{y\in J}T_{xy}q_y+b_x|q_x|^2q_x\qquad(x\in J), \tag{1.1}\]

where \(T\) is a real symmetric matrix of finite range: \(T_{xy}=T_{yx}\), \(|T_{xy}|\le r_T\), \(T_{xy}=0\) for \(|x-y|>r_T\). The main case is \(d=1\) and

\[ T_{xy}=1\ \text{ for }|x-y|=1,\qquad T_{xy}=0\ \text{ otherwise}. \tag{1.2}\]

\(H_V=V+T\) is the linear operator in \(\ell^2(J)\). The *potential* \(V=(V_x)\) consists of independent random variables which are uniformly distributed on \([0,W]\), \(W>0\). The coefficients \(b_x\) are fixed real numbers of one sign,

\[ 1\le b_x\le b_*\ \text{ for all }x\in J,\qquad\text{or}\qquad-b_*\le b_x\le-1\ \text{ for all }x\in J. \tag{1.3}\]

*Profiles.* Let \(M_0,C_{\mathfrak a}\ge1\) and \(0<\rho_0\le1\). A function \(\mathfrak a:J\to(0,1]\) is called a *profile* with the constants \(M_0,\rho_0,C_{\mathfrak a}\) if

\[ \mathfrak a_x\le C_{\mathfrak a}\,w_x^{-M_0},\qquad\mathfrak a_x\le C_{\mathfrak a}\,e^{\rho_0|x-y|}\,\mathfrak a_y\qquad(x,y\in J). \tag{1.4}\]

So a profile decreases at least like a certain power of \(|x|\), and at most exponentially with the rate \(\rho_0\). Examples are \(\mathfrak a_x=w_x^{-M}\) with \(M\ge M_0\) (we have \(w_y\le w_x(1+|x-y|)\), and \((1+r)^M\le Ce^{\rho_0r}\)), \(\mathfrak a_x=e^{-\rho|x|}\) with \(0<\rho\le\rho_0\), and \(\mathfrak a_x=e^{-|x|^\varsigma}\) with \(0<\varsigma<1\). In these examples \(C_{\mathfrak a}\), and so also \(C_1,c_1,A_0\) in Theorem 1, depend on \(M\), \(\rho\) or \(\varsigma\). Profiles need not be monotone. For \(0<A\le1\) let \(a_x=A\mathfrak a_x\). The *initial data* are

\[ q_x(0)=a_x^{1/2}z_x\qquad(x\in J), \tag{1.5}\]

where the \(z_x\) are independent of each other and of \(V\), and uniformly distributed (with respect to the area) on \(\{z\in\mathbb C:\alpha_0\le|z|^2\le1\}\), with a fixed number \(\alpha_0\in[0,\frac12]\). For \(\alpha_0=0\) this is the unit disc, and \(q(0)\) is uniformly distributed on the product of the discs \(|q_x|^2\le a_x\). \(\mathbb P\) denotes the probability for the pair \((V,z)\). If \(M_0>d\), the data belong to \(\ell^2(J)\). Since \(H_V\) is bounded and the right hand side of (1.1) is locally Lipschitz continuous in \(\ell^2(J)\), and since \(\sum|q_x|^2\) is conserved, there is exactly one solution \(q:\mathbb R\to\ell^2(J)\).

\(\mathbb T=\mathbb R/2\pi\mathbb Z\), and \(\mathbb T^J\) has the product topology. \(\mathbb Z^J_{\rm fin}\) is the set of the \(l\in\mathbb Z^J\) with finite support \(\operatorname{supp}l=\{j:l_j\ne0\}\), and \(|l|=\sum_j|l_j|\). A continuous function \(q:\mathbb R\to X\) with values in a Banach space is almost periodic if it is a uniform limit of finite sums \(\sum_nx_ne^{\mathrm i\tau_nt}\), \(x_n\in X\), \(\tau_n\in\mathbb R\).

### 1.2 The one-dimensional Anderson model

**Theorem 1.** *There is an absolute constant \(M_0\), and for every \(W>0\) there are numbers \(\gamma_0,\rho_0\in(0,1]\), such that the following is true. Let \(d=1\), let \(T\) be given by (1.2), and let \(b_*,C_{\mathfrak a}\ge1\). There are \(C_1\ge1\) and \(c_1,A_0\in(0,1)\), which depend only on \(W,b_*,C_{\mathfrak a}\), such that for all \(b\) with (1.3), all profiles \(\mathfrak a\) with the constants \(M_0,\rho_0,C_{\mathfrak a}\), all \(\alpha_0\in[0,\frac12]\) and all \(0<A\le A_0\) the following assertions hold for all \((V,z)\) outside of a set of probability at most \(C_1A^{c_1}\).*

*(a) (No spreading.) The solution \(q\) of (1.1), (1.5) is an almost periodic function of \(t\) with values in \(\ell^2(\mathbb Z)\). With \(R_x=\frac8{\gamma_0}\log\frac1{a_x}\) we have for all \(x\in\mathbb Z\) and all \(t\in\mathbb R\)*

\[ |q_x(t)|^2\le(3R_x)^2\max_{|y-x|\le R_x}a_y\le a_x^{99/100},\qquad\sum_{|y-x|\le R_x}|q_y(t)|^2\ge\tfrac12|q_x(0)|^2 . \tag{1.6}\]

*(b) (Torus of full dimension.) There are \(\omega\in\mathbb R^{\mathbb Z}\) with \(l\cdot\omega\ne0\) for all \(l\in\mathbb Z^{\mathbb Z}_{\rm fin}\setminus\{0\}\), a point \(\mathsf x\in\mathbb T^{\mathbb Z}\) and a continuous injective map \(\mathcal K:\mathbb T^{\mathbb Z}\to\ell^2(\mathbb Z)\), such that \(t\mapsto\mathcal K(\theta+t\omega)\) is a solution of (1.1) for every \(\theta\in\mathbb T^{\mathbb Z}\), and \(q(t)=\mathcal K(\mathsf x+t\omega)\). The orbit of \(q\) is dense in the compact set \(\mathcal K(\mathbb T^{\mathbb Z})\). The estimates (1.6) hold for all points \(\mathcal K(\theta)\) in place of \(q(t)\).*

*(c) (Actions.) \(H_V\) has an orthonormal basis of real eigenfunctions \(\psi_j\), \(j\in\mathbb Z\), in \(\ell^2(\mathbb Z)\), with \(|\psi_j(x)|\le a_j^{-1/100}e^{-\gamma_0|x-j|}\), and for all \(j\in\mathbb Z\) and all \(\theta\in\mathbb T^{\mathbb Z}\)*

\[ \Bigl||\langle\psi_j,\mathcal K(\theta)\rangle|^2-|\langle\psi_j,q(0)\rangle|^2\Bigr|\le a_j^{1/5}\,|\langle\psi_j,q(0)\rangle|^2,\qquad|\langle\psi_j,q(0)\rangle|^2\ge\tfrac14a_j^{33/32}. \tag{1.7}\]

*(d) (Frequencies.) Let \(E_j\) be the eigenvalue of \(\psi_j\), and \(B_{ij}=(2-\delta_{ij})\sum_xb_x\psi_i(x)^2\psi_j(x)^2\). Then*

\[ \Bigl|\omega_j-E_j-\sum_iB_{ij}|\langle\psi_i,q(0)\rangle|^2\Bigr|\le a_j^{9/8}\qquad(j\in\mathbb Z). \tag{1.8}\]

*Comments.* 1. *What is new.* The potential is random, and the hopping \(T\) is not small. For every \(W>0\) the linear operator \(H_V\) has almost surely pure point spectrum with exponentially decaying eigenfunctions. The question is what remains of this localisation for the nonlinear equation. For a fixed hopping, solutions with finitely many frequencies are known (Liu and Wang), and localisation for long times has been proved for a related model (De Roeck, Huveneers and Prośniak); see Section 12. (*Added after the audit:* solutions of this equation with a fixed hopping and with infinitely many frequencies, on tori of full dimension, are also constructed in a paper on problem P218 of this collection, for special, extremely small data; see Section 12, "Tori of full dimension".) Here we have infinitely many frequencies, data which are typical for a product measure, and all times: for small data which decrease like a large power of \(|x|\), or exponentially with a small rate, and which are otherwise typical, the localisation is preserved, up to the small losses in (1.6).

2. *Examples.* If \(\mathfrak a_x=w_x^{-M}\) with \(M\ge M_0\), (1.6) gives \(|q_x(t)|^2\le(C\log\frac1{a_x})^{M+2}a_x\). So \(\sum_xw_x^{2\mathsf s}|q_x(t)|^2\) is bounded in \(t\) for every \(\mathsf s<\frac{M-1}2\). If \(\mathfrak a_x=e^{-\rho|x|}\) with \(0<\rho\le\rho_0\), the solution remains exponentially localised for all times, with nearly the same rate:

\[ |q_x(t)|^2\le\bigl(A\,e^{-\rho|x|}\bigr)^{99/100}\qquad(x\in\mathbb Z,\ t\in\mathbb R). \]

The number \(\rho_0\) is much smaller than the rate \(\gamma_0\) of the decay of the eigenfunctions. Data for which \(|q_x(0)|^2\) decreases faster than \(e^{-\rho_0|x|}\) are not covered, in particular data which decrease as fast as the eigenfunctions, and data with finite support; see Section 11.

3. *The parameters.* \(\mathbb P\) is a probability for the potential and the data together. By the theorem of Fubini and Chebyshev's inequality, for all \(V\) outside of a set of probability at most \(C_1^{1/2}A^{c_1/2}\) the assertions hold for all \(z\) outside of a set of probability at most \(C_1^{1/2}A^{c_1/2}\). The set of the potentials depends on \(A\), \(b\), \(\mathfrak a\) and \(\alpha_0\). With the lemma of Borel and Cantelli we obtain:

**Corollary.** *Let \(b\), \(\mathfrak a\) and \(\alpha_0\) as in Theorem 1 be fixed. For almost every potential \(V\) there is \(n_0(V)\) such that for \(A=2^{-n}\), \(n\ge n_0(V)\), the assertions (a)–(d) are true for all \(z\) outside of a set of probability at most \(A^{c_1/3}\). For almost every pair \((V,z)\) there is \(n_0(V,z)\) such that (a)–(d) are true for \(A=2^{-n}\) with every \(n\ge n_0(V,z)\).*

We do not know if for almost every pair \((V,z)\) the assertions are true for all small \(A\). The laws of the data for different \(A\) are mutually singular.

4. *Scaling.* If the hopping is \(\epsilon T\), \(\epsilon>0\), and \(V_x\) is uniformly distributed on an interval of length \(W'\), one obtains (1.1) with \(W=W'/\epsilon\) by a change of the unit of time, a transformation \(q\to e^{\mathrm i\tau t}q\), and \(q\to\epsilon^{1/2}q\). The number \(A\) becomes \(A/\epsilon\).

5. *The numbers \(M_0\) and \(\rho_0\).* We make no attempt to find good values. The proof gives a very large \(M_0\) and a very small \(\rho_0\); for \(M_0\) one reason is that the lower bound for the combinations of four eigenvalues in Section 3 has a very bad exponent.

6. *The sign of \(b\).* By (1.3) the numbers \(\sum_xb_x\psi_j(x)^4\) are not \(0\). They give the dependence of the frequency \(\omega_j\) on the action of the same eigenfunction.

### 1.3 The general theorem

The dimension \(d=1\) is used only for two properties of the finite matrices \(H_{V,N}=(V_x\delta_{xy}+T_{xy})_{x,y\in\Lambda_N}\), \(\Lambda_N=\{x\in J:|x|\le N\}\): the localisation of all eigenvectors, and a lower bound for the differences \(\lambda_a-\lambda_b\) and \(\lambda_a+\lambda_b-\lambda_c-\lambda_d\) of the eigenvalues. We formulate them as a hypothesis.

**(H)** *There are \(K_0,C_H,N_0\ge1\) and \(\gamma_0,c_H\in(0,1]\) such that for all \(N\ge N_0\) and all \(t\ge1\) the following is true with probability at least \(1-C_Ht^{-c_H}\). \(H_{V,N}\) has an orthonormal basis of real eigenvectors \(\varphi_j\), \(j\in\Lambda_N\), with eigenvalues \(\lambda_j\), such that for all \(j,x\in\Lambda_N\), and for all \(l\in\mathbb Z^{\Lambda_N}\) with \(|l|\in\{2,4\}\), \(\sum_il_i=0\), \(l_j\ne0\)*

\[ |\varphi_j(x)|\le(t\,w_j)^{K_0}e^{-\gamma_0|x-j|},\qquad\sum_{y\in\Lambda_N}\varphi_j(y)^4\ge(t\,w_j)^{-K_0},\qquad|l\cdot\lambda|\ge\bigl(t\,w_j\,(1+\operatorname{diam}\operatorname{supp}l)\bigr)^{-K_0}. \tag{1.9}\]

**Theorem 2.** *Let \(d\ge1\), and let \(T\) and \(W\) be such that (H) is true. There are \(M_0\), which depends only on \(d\) and \(K_0\), and \(\rho_0\in(0,1]\), which depends only on \(d\) and \(\gamma_0\), such that for all \(b_*,C_{\mathfrak a}\ge1\) all assertions of Theorem 1 are true for (1.1), with \(\mathbb Z^d\) in place of \(\mathbb Z\) and \((3R_x)^{2d}\) in place of \((3R_x)^2\). The constants \(C_1,c_1,A_0\) depend only on \(d,W,r_T,b_*,C_{\mathfrak a}\) and on the constants in (H).*

By Proposition 2 in Section 3 the hypothesis (H) is true for \(d=1\) and (1.2), with an absolute constant \(K_0\) and with constants \(\gamma_0,C_H,c_H,N_0\) which depend only on \(W\). So Theorem 1 is a consequence of Theorem 2.

*Remark.* The second inequality in (1.9) follows from the first one, if \(C_H\) is enlarged (use the inequality of Cauchy and Schwarz on a ball of radius \(C\log(t\,w_j)\)); it is included because it is used in this form. *Added on 30 December 2026:* for the Anderson model in dimension \(d\ge2\) with hopping between nearest neighbours and \(W>32d^2\) the hypothesis (H) is now proved in the separate note `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`, which has its own audits. So in this case the assertions of Theorem 2 are true without a hypothesis. For \(d\ge2\) and smaller \(W\), and for other hopping, (H) is not proved there.

## 2. Localisation in one dimension

In Sections 2 and 3 we have \(d=1\) and \(T_{xy}=1\) for \(|x-y|=1\), \(T_{xy}=0\) otherwise. For a finite interval \(B\subset\mathbb Z\) with \(n\) sites let \(H_B\) be the matrix

\[ (H_B\varphi)(x)=V_x\varphi(x)+\varphi(x+1)+\varphi(x-1)\qquad(x\in B),\quad\varphi=0\text{ outside of }B, \tag{2.1}\]

where the \(V_x\) are independent and uniformly distributed on \([0,W]\); \(\varrho=W^{-1}1_{[0,W]}\) is their density. For a given eigenvalue an eigenvector is determined by its value at one end of \(B\). So this value is not \(0\), and the eigenvalues \(E_1<\dots<E_n\) are simple. They are real analytic functions of \(V\in\mathbb R^B\), and they lie in \([-2,W+2]\) if \(V\in[0,W]^B\). Let \(\varphi_1,\dots,\varphi_n\) be real normalised eigenvectors. \(C\geq1\) and \(c>0\) denote constants which depend only on \(W\); constants which do not depend on \(W\) either are called absolute.

### 2.1 The estimate of Kunz and Souillard

**Lemma 1.** *There are \(\gamma\in(0,1]\) and \(C\), depending only on \(W\), such that for all \(n\) and all \(x,y\in B\)*

\[ \mathbb E\sum_{j=1}^n|\varphi_j(x)||\varphi_j(y)|\le C\,e^{-\gamma|x-y|}. \tag{2.2}\]

This estimate is due to Kunz and Souillard (see Section 12). We give a complete proof, because we need it for all finite intervals, with constants which depend only on \(W\).

*Proof.* Let \(B=\{1,\dots,n\}\) and \(x<y\) (for \(x=y\) the sum is \(1\)).

*Step 1. New variables.* For \(\lambda\in\mathbb R\) and \(z\in(\mathbb R\setminus\{0\})^{n-1}\) let \(V=V(\lambda,z)\) be given by

\[ V_1=\lambda-z_1,\qquad V_k=\lambda-z_k-z_{k-1}^{-1}\ (1<k<n),\qquad V_n=\lambda-z_{n-1}^{-1}. \]

Then \(\varphi(k)=\varphi(1)z_1\cdots z_{k-1}\) is an eigenvector of \(H_B\) for the potential \(V\) and the eigenvalue \(\lambda\), and every pair of an eigenvalue and an eigenvector (up to a factor) without zeros is obtained from exactly one \((\lambda,z)\), with \(z_k=\varphi(k+1)/\varphi(k)\). The potentials for which some eigenvector has a zero form a null set: if \(\varphi(k)=0\), then \(1<k<n\), and the eigenvalue is a common eigenvalue of the matrices belonging to \(\{1,\dots,k-1\}\) and \(\{k+1,\dots,n\}\); so the resultant of their characteristic polynomials vanishes, and this is a polynomial in \(V\) which is not identically \(0\). So almost every \(V\) has exactly \(n\) preimages.

*The Jacobian.* We have \(\partial V_k/\partial\lambda=1\), \(\partial V_k/\partial z_k=-1\), \(\partial V_{k+1}/\partial z_k=z_k^{-2}\), and the other derivatives are \(0\). Let \(\mathsf w_k=\varphi(k)^2/\varphi(1)^2\), so that \(\mathsf w_{k+1}=z_k^2\mathsf w_k\). The sum of the rows of the Jacobian matrix, multiplied by \(\mathsf w_1,\dots,\mathsf w_n\), is \((\sum_k\mathsf w_k,0,\dots,0)\). If the last row is replaced by this sum, the determinant is multiplied by \(\mathsf w_n\), and the rows \(1,\dots,n-1\) and the columns of the \(z_k\) form a triangular matrix with the diagonal \(-1\). So the modulus of the Jacobian determinant is \(\mathsf w_n^{-1}\sum_k\mathsf w_k\), i.e. \(\varphi(n)^{-2}\) if \(\varphi\) is normalised. By the formula for the change of variables, for every nonnegative Borel function \(\mathsf F\) with \(\mathsf F(\varphi)=\mathsf F(-\varphi)\),

\[ \mathbb E\sum_j\mathsf F(\varphi_j)=\int\!\!\int\prod_{k=1}^n\varrho(V_k(\lambda,z))\,\varphi(n)^{-2}\,\mathsf F(\varphi)\,dz\,d\lambda . \]

Only \(\lambda\in[-2,W+2]\) contribute, since \(\lambda\) is an eigenvalue. For \(\mathsf F(\varphi)=|\varphi(x)\varphi(y)|\) we have

\[ \varphi(n)^{-2}|\varphi(x)\varphi(y)|=\prod_{k=x}^{y-1}|z_k|^{-1}\prod_{k=y}^{n-1}z_k^{-2}. \]

*Step 2. Two operators.* Fix \(\lambda\). For functions \(g\ge0\) on \(\mathbb R\) let

\[ (T_0g)(z)=\int\varrho(\lambda-z-\zeta^{-1})g(\zeta)\,d\zeta,\qquad(T_1g)(z)=\int\varrho(\lambda-z-\zeta^{-1})|\zeta|^{-1}g(\zeta)\,d\zeta . \]

Let \(g_1(z)=\varrho(\lambda-z)\), \(g_x=T_0^{x-1}g_1\), and \(g_k=T_1^{k-x}g_x\) for \(k>x\). If \(y<n\), the integration over \(z_1,\dots,z_{y-1}\) gives the function \(g_y(z_y)\). In the remaining integral we substitute \(\zeta_k=z_k^{-1}\), \(d\zeta_k=z_k^{-2}dz_k\) \((y\le k<n)\); then \(V_k=\lambda-\zeta_k^{-1}-\zeta_{k-1}\) for \(y<k<n\) and \(V_n=\lambda-\zeta_{n-1}\). We estimate \(g_y\) by its supremum, and integrate over \(\zeta_y,\zeta_{y+1},\dots,\zeta_{n-1}\) in this order; every integral has the value \(1\). If \(y=n\), the integration over \(z_{n-1}\) gives \((T_1g_{n-1})(0)\). So in both cases

\[ \mathbb E\sum_j|\varphi_j(x)\varphi_j(y)|\le\int_{-2}^{W+2}\sup_z(T_1g_{y-1})(z)\,d\lambda . \]

Let \((\mathsf Jg)(\zeta)=|\zeta|^{-1}g(\zeta^{-1})\). \(\mathsf J\) is a unitary operator in \(L^2(\mathbb R)\), and with \(\zeta\to\zeta^{-1}\) we get \((T_1g)(z)=\int\varrho(\lambda-z-\zeta)(\mathsf Jg)(\zeta)\,d\zeta\). Hence \(\sup T_1g\le\|\varrho\|_2\|g\|_2\). Moreover \(\|T_0g\|_1=\|g\|_1\) for \(g\ge0\), \(\|T_0g\|_2\le\|\varrho\|_2\|g\|_1\), \(\|g_1\|_1=1\), \(\|g_1\|_2=\|\varrho\|_2\), so \(\|g_x\|_2\le\|\varrho\|_2=W^{-1/2}\). Therefore

\[ \mathbb E\sum_j|\varphi_j(x)\varphi_j(y)|\le\frac{W+4}W\,\sup_\lambda\|T_1^{\,y-x-1}\|_{L^2\to L^2}. \tag{2.3}\]

*Step 3. \(\|T_1^2\|<1\).* Let \(\hat f(k)=\int e^{-\mathrm ikz}f(z)dz\). \(T_1=\mathcal C\mathsf J\), where \((\mathcal Cf)(z)=(\varrho*f)(\lambda-z)\), so \(|\widehat{\mathcal Cf}(k)|=|\hat\varrho(-k)||\hat f(-k)|\). We have \(|\hat\varrho|\le1\), so \(\|T_1\|\le1\). Let \(\kappa=\frac18\) and \(\delta_1=1-\sup_{|k|\ge\kappa}|\hat\varrho(k)|\). As \(|\hat\varrho(k)|=|\sin(kW/2)/(kW/2)|\), \(\delta_1>0\). Let \(\delta=\frac1{100}\delta_1\). We claim \(\|T_1^2\|^2\le1-\delta\) for all \(\lambda\).

Suppose \(\|g\|=1\) and \(\|T_1^2g\|^2>1-\delta\). Let \(h=T_1g=\mathcal C\mathsf Jg\). Then \(\|\mathcal C\mathsf Jh\|^2>1-\delta\) and \(\|h\|^2>1-\delta\). Let \(\mathsf P\) be the projection onto the functions with \(\hat f(k)=0\) for \(|k|>\kappa\). From \(\|\mathcal Cf\|^2=\frac1{2\pi}\int|\hat\varrho|^2|\hat f|^2\) and \(1-|\hat\varrho|^2\ge\delta_1\) for \(|k|\ge\kappa\) we get, for \(f=\mathsf Jh\) and \(f=\mathsf Jg\),

\[ \|(1-\mathsf P)\mathsf Jh\|^2\le\delta/\delta_1=\tfrac1{100},\qquad\|(1-\mathsf P)h\|^2\le\|(1-\mathsf P)\mathsf Jg\|^2\le\tfrac1{100}. \]

For \(\|f\|\le1\) we have \(\sup|\mathsf Pf|\le(\kappa/\pi)^{1/2}\), so the norm of \(\mathsf Pf\) in \(L^2([-1,1])\) is at most \((2\kappa/\pi)^{1/2}<0.29\). So the norms of \(h\) and of \(\mathsf Jh\) in \(L^2([-1,1])\) are less than \(0.39\). But the norm of \(\mathsf Jh\) in \(L^2([-1,1])\) is the norm of \(h\) in \(L^2(\{|z|\ge1\})\). So \(\|h\|^2<2\cdot0.39^2<\frac12\), a contradiction.

So \(\|T_1^k\|\le(1-\delta)^{(k-1)/4}\) for \(k\ge0\) (for odd \(k\) use \(\|T_1\|\le1\)), and (2.3) gives (2.2). ∎

### 2.2 Localisation of all eigenvectors, and labels

Let \(\Lambda=\Lambda_N=\{-N,\dots,N\}\), \(H_N=H_\Lambda\), \(w_x=\max(1,|x|)\). We use \(w_x\le w_y(1+|x-y|)\).

**Lemma 2.** *There are \(t_0,C\ge1\), depending only on \(W\), such that for all \(N\in\mathbb N\) and all \(t\ge t_0\) the following is true with probability at least \(1-C/t\). There are points \(x_j\in\Lambda\), \(j\in\Lambda\), and a labelling \(\varphi_j\), \(j\in\Lambda\), of the normalised eigenvectors of \(H_N\), such that for all \(j,x\in\Lambda\)*

\[ |\varphi_j(x)|\le(t\,w_{x_j})^3e^{-\frac\gamma2|x-x_j|},\qquad|x_j-j|\le2+\tfrac8\gamma\log(t\,w_{x_j}),\qquad w_{x_j}\le(t\,w_j)^2, \tag{2.4}\]
\[ |\varphi_j(x)|\le(t\,w_j)^{24}e^{-\frac\gamma2|x-j|},\qquad\sum_{y\in\Lambda}\varphi_j(y)^4\ge(t\,w_j)^{-3}. \tag{2.5}\]

*Proof.* Let \(\mathcal L_t\) be the event that for all \(x,y\in\Lambda\)

\[ \sum_j|\varphi_j(x)||\varphi_j(y)|\le t\,w_y^2(1+|x-y|)^2e^{-\gamma|x-y|}. \tag{2.6}\]

By (2.2) and Chebyshev's inequality the probability of the complement is at most \(\sum_{x,y}Ct^{-1}w_y^{-2}(1+|x-y|)^{-2}\le C/t\). Assume (2.6). For an eigenvector \(\varphi\) let \(\bar x\) be the smallest of the points where \(|\varphi|\) is maximal, and \(\mathsf m=\varphi(\bar x)^2\). By (2.6) with \(y=\bar x\)

\[ \varphi(x)^2\le|\varphi(x)||\varphi(\bar x)|\le t\,w_{\bar x}^2(1+|x-\bar x|)^2e^{-\gamma|x-\bar x|}. \tag{2.7}\]

So \(\sum_{|x-\bar x|>R}\varphi(x)^2\le\frac12\) for \(R=C\log(t\,w_{\bar x})\), \(t\ge2\), with a suitable \(C\), and \((2R+1)\mathsf m\ge\frac12\). Hence \(\mathsf m\ge(C\log(t\,w_{\bar x}))^{-1}\), and for \(t\ge t_0\)

\[ |\varphi(x)|\le\mathsf m^{-1/2}t\,w_{\bar x}^2(1+|x-\bar x|)^2e^{-\gamma|x-\bar x|}\le(t\,w_{\bar x})^3e^{-\frac\gamma2|x-\bar x|},\qquad\sum_y\varphi(y)^4\ge\mathsf m^2\ge(t\,w_{\bar x})^{-1}. \tag{2.8}\]

Since \(\sum_j\varphi_j(x)^2=1\), at most \(C\log(t\,w_x)\) eigenvectors have \(\bar x=x\).

*Counting.* For \(y\in\Lambda\) let \(\mathsf P_y\) be the number of the eigenvectors with \(\bar x\le y\), \(\mathsf P_{-N-1}=0\), and \(R_y=\frac8\gamma\log(t\,w_y)\). We claim

\[ \mathsf P_y\le y+N+1+R_y+\tfrac12\ \ (y\in\Lambda),\qquad\mathsf P_y\ge y+N+1-R_{y+1}-\tfrac12\ \ (-N-1\le y<N). \tag{2.9}\]

In fact, \(\mathsf P_y\) is the sum of \(\varphi(x)^2\) over all \(x\) and all eigenvectors with \(\bar x\le y\). The \(x\le y+R_y\) contribute at most \(\sum_{x\le y+R_y}\sum_j\varphi_j(x)^2\le y+N+1+R_y\). By (2.8) the \(x>y+R_y\) contribute at most

\[ \sum_{x'\le y}C\log(t\,w_{x'})\,(t\,w_{x'})^6\,C\,e^{-\gamma(y+R_y-x')}\le C\,(t\,w_y)^7e^{-\gamma R_y}\sum_{r\ge0}(1+r)^7e^{-\gamma r}\le\frac C{t\,w_y}\le\frac12 \]

for \(t\ge t_0\). This is the upper estimate. By reflection, the number of the eigenvectors with \(\bar x\ge y+1\) is at most \(N-y+R_{y+1}+\frac12\), and the total number is \(2N+1\). This is the lower estimate.

*Labels* (compare Liu and Wang, arXiv:2201.00173v1, Section 3 and Appendix A). Order the eigenvectors such that \(\bar x\) is nondecreasing, and denote them by \(\varphi_{-N},\dots,\varphi_N\) in this order, and the points \(\bar x\) by \(x_j\). If \(x_j=y\), then \(\mathsf P_{y-1}<j+N+1\le\mathsf P_y\), hence \(y-1-R_y-\frac12<j\le y+R_y+\frac12\). This is the second estimate in (2.4), and the first one is (2.8). For \(t\ge t_0\) we get \(w_{x_j}\le w_j(1+|x_j-j|)\le w_j(t\,w_{x_j})^{1/3}\), so \(w_{x_j}\le w_j^{3/2}t^{1/2}\le(t\,w_j)^2\). Finally

\[ |\varphi_j(x)|\le(t\,w_{x_j})^3e^{\frac\gamma2|x_j-j|}e^{-\frac\gamma2|x-j|}\le e^{\gamma}(t\,w_{x_j})^7e^{-\frac\gamma2|x-j|}\le(t\,w_{x_j})^8e^{-\frac\gamma2|x-j|}\le(t\,w_j)^{24}e^{-\frac\gamma2|x-j|} \]

if \(t\ge t_0\ge e\), since \(t\,w_{x_j}\le t(t\,w_j)^2\le(t\,w_j)^3\); and \(\sum_y\varphi_j(y)^4\ge(t\,w_{x_j})^{-1}\ge(t\,w_j)^{-3}\). ∎

## 3. Combinations of two and four eigenvalues

The aim of this section is a lower bound for all numbers \(\sum_il_iE_i\) with \(|l|\in\{2,4\}\), \(\sum_il_i=0\), i.e. for \(E_a-E_b\) and \(E_a+E_b-E_c-E_d\). For two eigenvalues this is the estimate of Minami. For more than two eigenvalues there are results of Fishman, Krivolapov and Soffer, of Aizenman and Warzel, and of De Roeck, Huveneers and Prośniak. They are compared with Proposition 1 in Section 12; as far as we can see, the estimate which we need is not contained in them. (*Added after the audit:* it is contained in other texts of this collection; see Section 12, "Combinations of more than two eigenvalues".) In 3.1–3.3 \(B\) is an interval with \(n\) sites, and \(E_1<\dots<E_n\), \(\varphi_1,\dots,\varphi_n\) are as in Section 2. Let \(\mathsf g(V)=\min_{i\ne j}|E_i-E_j|\).

### 3.1 Two eigenvalues

**Lemma 3.** *Let \(I\subset\mathbb R\) be an interval of length \(|I|\), and \(N_I\) the number of the eigenvalues of \(H_B\) in \(I\). Then \(\mathbb EN_I\le n|I|/W\) and \(\mathbb EN_I(N_I-1)\le(n|I|/W)^2\). Hence \(\mathbb P(\mathsf g\le g)\le Cn^2g\) for \(0<g\le1\).*

*Proof.* The second estimate is due to Minami; the following argument is the one of Combes, Germinet and Klein (see Section 12). Let \(x\in B\), and fix \(V_y\), \(y\ne x\). As functions of \(V_x=\mathsf s\in\mathbb R\) the eigenvalues satisfy \(E_i'(\mathsf s)=\varphi_i(x)^2\ge0\) and \(E_i(\mathsf s)\leq E_i(\mathsf s')\leq E_{i+1}(\mathsf s)\) for \(\mathsf s<\mathsf s'\), because the perturbation has rank one. So the images of the functions \(E_i\) are intervals with disjoint interiors, and

\[ \int\sum_i\varphi_i(x)^21_I(E_i(\mathsf s))\,d\mathsf s=\sum_i|I\cap E_i(\mathbb R)|\le|I| . \tag{3.1}\]

So \(\mathbb E\langle\delta_x,1_I(H_B)\delta_x\rangle\le|I|/W\), and the sum over \(x\) is the first estimate. By the interlacing \(N_I(H_B)\le1+N_I(H_B^{x,\tau})\), where \(H_B^{x,\tau}\) is the matrix with \(V_x\) replaced by \(\tau\). Take \(\tau\) uniformly distributed on \([0,W]\) and independent of \(V\). As \(H_B^{x,\tau}\) does not depend on \(V_x\),

\[ \mathbb EN_I(N_I-1)\le\sum_x\mathbb E\bigl[\langle\delta_x,1_I(H_B)\delta_x\rangle N_I(H_B^{x,\tau})\bigr]\le\sum_x\frac{|I|}W\,\mathbb EN_I(H_B^{x,\tau})\le\Bigl(\frac{n|I|}W\Bigr)^2. \]

Cover \([-2,W+2]\) by at most \(C/g\) intervals of length \(2g\) such that every two points of \([-2,W+2]\) with a distance of at most \(g\) lie in one of them. If \(\mathsf g\le g\), then \(N_I(N_I-1)\ge2\) for one of these \(I\). So \(\mathbb P(\mathsf g\le g)\le\frac12\sum_I\mathbb EN_I(N_I-1)\le Cg^{-1}(ng)^2\). ∎

### 3.2 The gradient of a combination of four eigenvalues

A *pattern* is a vector \(\mathbf l=(l_1,\dots,l_m)\) with \(m\in\{3,4\}\), \(l_i\in\{\pm1,\pm2\}\), \(\sum|l_i|=4\), \(\sum l_i=0\). For an injective map \(\iota:\{1,\dots,m\}\to\{1,\dots,n\}\) let \(f_{\mathbf l,\iota}(V)=\sum_il_iE_{\iota(i)}(V)\). Its gradient is

\[ \frac{\partial f_{\mathbf l,\iota}}{\partial V_y}=\sum_{i=1}^ml_i\varphi_{\iota(i)}(y)^2 . \tag{3.2}\]

**Lemma 4.** *There is \(c_3>0\), depending only on \(W\), with the following property. Let \(n\ge1000\), \(0<g\le1\), \(\kappa=(c_3g^3/n)^5\). The probability that \(\mathsf g\ge g\) and that \(\max_{y\in B}|\partial f_{\mathbf l,\iota}/\partial V_y|\le\kappa\) for at least one pair \((\mathbf l,\iota)\) is at most \(Cn\kappa^2\).*

*Proof.* The idea is as follows. The functions \(\varphi_{\iota(i)}\) are solutions of a difference equation of second order. If the eigenvalues and the values of the \(m\) functions at two neighbouring sites are given, i.e. at most \(12\) real numbers, then all other values are determined by the potential. For fixed values of these \(12\) numbers the smallness of (3.2) at six consecutive sites is an event of small probability, and for different groups of six sites the conditional probabilities can be multiplied. So with sufficiently many groups we can afford a covering of the set of the \(12\) numbers.

*Step 1. Relations.* Let \(E_1,\dots,E_4\in[-3,W+3]\) (new notation; not necessarily eigenvalues), let \(\mathcal I\) be an interval of \(\mathbb Z\), and let \(\psi_i\), \(i\le m\), be real functions with

\[ \psi_i(x+1)+\psi_i(x-1)=(E_i-V_x)\psi_i(x)\qquad(x\in\mathcal I). \tag{3.3}\]

For \(k\ge0\) let

\[ S^k(x)=\sum_{i=1}^ml_iE_i^k\psi_i(x)^2,\qquad C^k(x)=\sum_{i=1}^ml_iE_i^k\psi_i(x)\psi_i(x+1). \]

If (3.3) is multiplied by \(\psi_i(x)\), by \(\psi_i(x+1)\) and by \(\psi_i(x-1)\), the first product gives (3.4), and the difference of the two others gives (3.5):

\[ S^{k+1}(x)=V_xS^k(x)+C^k(x)+C^k(x-1), \tag{3.4}\]
\[ C^{k+1}(x-1)-C^{k+1}(x)=V_x\bigl(C^k(x-1)-C^k(x)\bigr)+S^k(x-1)-S^k(x+1). \tag{3.5}\]

Squaring \(\psi_i(x+2)=(E_i-V_{x+1})\psi_i(x+1)-\psi_i(x)\) we obtain

\[ S^0(x+2)=V_{x+1}^2S^0(x+1)+\beta(x)V_{x+1}+\beta'(x),\quad\beta(x)=2\bigl(C^0(x)-S^1(x+1)\bigr),\quad\beta'(x)=S^2(x+1)-2C^1(x)+S^0(x), \tag{3.6}\]

and by (3.4)

\[ \beta(x)=-2C^0(x+1)-2V_{x+1}S^0(x+1). \tag{3.7}\]

If (3.3) is solved from the left to the right, starting with given values at two neighbouring sites, then \(\psi_i(x)\) depends on \(V_z\) with \(z\le x-1\) only. So \(S^k(x)\) depends on \(V_z\), \(z\le x-1\), and \(C^k(x)\), \(\beta(x)\), \(\beta'(x)\) depend on \(V_z\), \(z\le x\).

*Step 2. Six consecutive sites.* Let \(0<\kappa_2\le1\), \(\kappa_1=\kappa_2^3\), \(\kappa=\kappa_2^5\). In this step \(E_1,\dots,E_4\) are fixed; for \(m=3\) let \(E_4=0\). Let \(y-3,\dots,y+2\) be six consecutive sites. Suppose that (3.3) is true at the sites \(y-3,\dots,y+1\), and that

\[ |S^0(x)|\le13\kappa\qquad(x=y-3,\dots,y+2). \tag{3.8}\]

(a) Let \(x+1\in\{y-3,\dots,y+1\}\). By (3.6), (3.8) \(|\beta(x)V_{x+1}+\beta'(x)|\le C\kappa\). So either \(|\beta(x)|\ge\kappa_1\), and \(V_{x+1}\) lies in an interval of length \(C\kappa/\kappa_1=C\kappa_2^2\), which depends only on \(V_z\), \(z\le x\); or \(|\beta(x)|<\kappa_1\), and then \(|C^0(x+1)|\le C\kappa_1\) by (3.7).

(b) Suppose that the second alternative is true for these five sites, i.e. \(C^0(z)=O(\kappa_1)\) for \(z=y-3,\dots,y+1\). (\(O(\kappa_1)\) is a quantity with a modulus of at most \(C\kappa_1\).) Let \(c=C^1(y-1)\), \(c'=C^2(y-1)\), \(c''=C^3(y-1)\). These numbers depend on \(V_z\), \(z\le y-1\), only. Then

* \(S^1(z)=O(\kappa_1)\) for \(z=y-2,\dots,y+1\), by (3.4) with \(k=0\);
* \(C^1(z)=c+O(\kappa_1)\) for \(z=y-3,\dots,y+1\), by (3.5) with \(k=0\) at the sites \(y-2,\dots,y+1\);
* \(S^2(z)=2c+O(\kappa_1)\) for \(z=y-2,\dots,y+1\), by (3.4) with \(k=1\);
* \(C^2(z)=c'+O(\kappa_1)\) for \(z=y-2,y-1,y\), by (3.5) with \(k=1\) at the sites \(y-1\), \(y\);
* \(S^3(z)=2cV_z+2c'+O(\kappa_1)\) for \(z=y-1,y\), by (3.4) with \(k=2\);
* \(C^3(y)=c''+O(\kappa_1)\), by (3.5) with \(k=2\) at the site \(y\), since \(S^2(y-1)-S^2(y+1)=O(\kappa_1)\);
* \(S^4(y)=V_yS^3(y)+2c''+O(\kappa_1)=2cV_y^2+2c'V_y+2c''+O(\kappa_1)\).

Let \(E^4-e_1E^3+e_2E^2-e_3E+e_4=\prod_{i\le4}(E-E_i)\). This polynomial vanishes at \(E_1,\dots,E_m\). So \(S^4-e_1S^3+e_2S^2-e_3S^1+e_4S^0=0\), and at the site \(y\) this gives

\[ \bigl|2c\,V_y^2+(2c'-2e_1c)V_y+(2c''-2e_1c'+2e_2c)\bigr|\le C\kappa_1. \tag{3.9}\]

(b1) If \(\max(|c|,|c'|)\ge\kappa_2\), then the larger one of the moduli of the coefficients of \(V_y^2\) and \(V_y\) is at least \(c_0\kappa_2\) with \(c_0>0\) depending only on \(W\), since \(|e_1|\le C\). So (3.9) restricts \(V_y\) to a subset of \([0,W]\) of measure at most \(C(\kappa_1/\kappa_2)^{1/2}=C\kappa_2\), which depends only on \(V_z\), \(z\le y-1\). (For \(p(V)=\alpha V^2+\alpha'V+\alpha''\) with \(\max(|\alpha|,|\alpha'|)\ge\mu\) and \(0<\varepsilon\le\mu\) the set \(\{V\in[0,W]:|p(V)|\le\varepsilon\}\) has at most the measure \(C(\varepsilon/\mu)^{1/2}\): if \(|\alpha|\ge\mu/(4+4W)\), factorise \(p\); otherwise \(|\alpha'|\ge\mu\) and \(|p'|\ge\mu/2\) on \([0,W]\).)

(b2) If \(\max(|c|,|c'|)<\kappa_2\), then \(S^0,S^1,S^2,S^3=O(\kappa_2)\) at the sites \(y-1\) and \(y\). If moreover \(|E_i-E_j|\ge g/2\) for \(i\neq j\), \(i,j\le m\), we solve the first \(m\) of these equations for the numbers \(l_i\psi_i(z)^2\). The inverse of the Vandermonde matrix of \(E_1,\dots,E_m\) has entries of modulus at most \(Cg^{-(m-1)}\). So

\[ \psi_1(y-1)^2+\psi_1(y)^2\le C_4\,g^{-3}\kappa_2 \tag{3.10}\]

with \(C_4\) depending only on \(W\).

*Step 3. Seventy groups.* Let \(x_0\in B\) be such that the \(421\) sites \(x_0+1,\dots,x_0+421\) belong to \(B\). Let \(E_1,\dots,E_m\in[-3,W+3]\) with \(|E_i-E_j|\ge g/2\) and initial values \((\psi_i(x_0),\psi_i(x_0+1))\in[-2,2]^2\), \(i\le m\), be given, \(|\psi_1(x_0)|\ge\frac12n^{-1/2}\), and let \(\psi_i(x)\), \(x_0+2\le x\le x_0+421\), be determined by (3.3) at the sites \(x_0+1,\dots,x_0+420\). Then \(|\psi_i|\le C\) at the sites \(x_0,\dots,x_0+421\), and since the transfer matrices of (3.3) and their inverses are bounded, \(\psi_1(x-1)^2+\psi_1(x)^2\ge c/n\) for \(x_0+1\le x\le x_0+421\). Let \(\kappa_2=c_3g^3/n\). If \(c_3\) is small, depending only on \(W\), (3.10) is impossible. We divide the \(420\) sites \(x_0+2,\dots,x_0+421\) into \(70\) groups of six consecutive sites. By Step 2, the conditional probability that (3.8) holds for a group, given all \(V_z\) with \(z\) to the left of this group, is at most \(5C\kappa_2^2+C\kappa_2\le C_5\kappa_2\). Whether (3.8) holds for the group \(y-3,\dots,y+2\) depends only on the \(V_z\) with \(z\le y+1\), and the next group begins at \(y+3\). So the conditional probabilities can be multiplied, and

\[ \mathbb P\bigl(|S^0(x)|\le13\kappa\text{ for }x_0+2\le x\le x_0+421\bigr)\le(C_5\kappa_2)^{70}=C\kappa^{14}. \tag{3.11}\]

*Step 4. Covering.* Assume \(\mathsf g(V)\ge g\) and \(\max_y|\sum_il_i\varphi_{\iota(i)}(y)^2|\le\kappa\) for some \((\mathbf l,\iota)\). Let \(x_0\) be a point where \(|\varphi_{\iota(1)}|\) is maximal, so \(|\varphi_{\iota(1)}(x_0)|\ge n^{-1/2}\). As \(n\ge1000\), one of the two sides of \(x_0\) in \(B\) contains at least \(421\) sites; by reflection we may assume that it is the right side. Consider the \(3m\le12\) numbers \(E_{\iota(i)}\), \(\varphi_{\iota(i)}(x_0)\), \(\varphi_{\iota(i)}(x_0+1)\). Choose a point of a fixed \(\kappa/C_6\)-net in \([-3,W+3]^m\times[-2,2]^{2m}\) which approximates them, and let \(\psi_i\) be the solutions of (3.3) which belong to it. If \(C_6\) is large, depending only on \(W\), then \(|\psi_i-\varphi_{\iota(i)}|\le\kappa\) on \(\{x_0,\dots,x_0+421\}\), because the solutions depend Lipschitz continuously on these numbers. As \(|\varphi_{\iota(i)}|\le1\), we get \(|S^0(x)|\le\kappa+4\cdot3\kappa=13\kappa\) for \(x_0+2\le x\le x_0+421\) (this is the constant in (3.8) and (3.11), so the choice of \(C_6\) has no influence on \(c_3\)), and the net point satisfies the conditions of Step 3 (as \(\kappa\le g/4\) and \(\kappa\le\frac12n^{-1/2}\)). There are at most \(n\) choices of \(x_0\), two directions, finitely many \(\mathbf l\), and at most \((C/\kappa)^{12}\) points of the net. By (3.11) the probability is at most \(Cn\,\kappa^{-12}\kappa^{14}=Cn\kappa^2\). ∎

*Remark.* The smallness of \(S^0\) on a long interval cannot be excluded for all potentials. Let \(V_x=v_1\) for even \(x\), \(V_x=v_2\) for odd \(x\), \(v_1\ne v_2\), let \(E_1,E_2\) be the solutions of \((E-v_1)(E-v_2)=4\), and \(E_3=v_1\), \(E_4=v_2\). Let \(\psi_1,\psi_2\) be the solutions of (3.3) with the period \(2\) whose values at the sites \(0,1\) are the orthonormal eigenvectors of \(\begin{pmatrix}v_1&2\\2&v_2\end{pmatrix}\), let \(\psi_3\) have the values \(1,0,-1,0,\dots\), and \(\psi_4\) the values \(0,1,0,-1,\dots\) at the sites \(0,1,2,3,\dots\) Then \(\psi_1^2+\psi_2^2-\psi_3^2-\psi_4^2=0\) at all sites, and \(E_1+E_2-E_3-E_4=0\).

### 3.3 All combinations in a box

**Proposition 1.** *For all intervals \(B\) with \(n\ge1000\) sites and all \(0<\eta\le1\)*

\[ \mathbb P\bigl(|l\cdot E|\le\eta\text{ for some }l\in\mathbb Z^n,\ |l|\in\{2,4\},\ \textstyle\sum l_i=0\bigr)\le C\,n^{15}\eta^{1/32}. \]

*Proof.* For \(|l|=2\), and for \(l\) with two non-vanishing components \(2,-2\), use Lemma 3. The other \(l\) are given by the pairs \((\mathbf l,\iota)\) of Section 3.2; their number is at most \(Cn^4\). Let \(0<g\le1\) and \(\kappa=(c_3g^3/n)^5\). Outside of events of probability \(Cn^2g+Cn\kappa^2\le Cn^2g\) we have \(\mathsf g\ge g\), and for every \((\mathbf l,\iota)\) there is \(y\) with \(|\partial f_{\mathbf l,\iota}/\partial V_y|>\kappa\). Fix \((\mathbf l,\iota)\), \(y\), and the \(V_x\), \(x\ne y\), and divide \([0,W]\) into at most \(C/(\kappa g)\) intervals \(Q\) of length at most \(\frac1{32}\kappa g\). Let \(V_y\in Q\) be a point with \(\mathsf g\ge g\) and \(|\partial_yf|>\kappa\), \(f=f_{\mathbf l,\iota}\). Since \(|\partial E_i/\partial V_y|\le1\), \(\mathsf g\ge\frac g2\) on \(Q\). By perturbation theory

\[ \frac{\partial^2E_i}{\partial V_y^2}=2\sum_{k\ne i}\frac{\varphi_i(y)^2\varphi_k(y)^2}{E_i-E_k}, \]

so \(|\partial_y^2E_i|\le4/g\), \(|\partial_y^2f|\le16/g\) and \(|\partial_yf|\ge\frac\kappa2\) on \(Q\). Hence \(|f|\le\eta\) on a subset of \(Q\) of length at most \(4\eta/\kappa\). Therefore

\[ \mathbb P\bigl(\exists\,l\dots\bigr)\le Cn^2g+C\eta n^2+C\,n^4\cdot n\cdot\frac1{\kappa g}\cdot\frac\eta\kappa\le Cn^2g+C\eta n^2+C\,n^{15}g^{-31}\eta , \]

and \(g=\eta^{1/32}\) gives the assertion. ∎

### 3.4 The whole interval \(\Lambda_N\)

**Proposition 2.** *Let \(d=1\) and \(T\) as in Section 2. The hypothesis (H) of Section 1.3 is true with \(\gamma_0=\frac\gamma2\), an absolute constant \(K_0\), \(c_H=1\), and with constants \(C_H,N_0\) of which \(C_H\) depends only on \(W\) and \(N_0=1000\).*

*Proof.* Let \(N\ge1000\), and let \(\lambda_j\) be the eigenvalue of \(\varphi_j\), in the labelling of Lemma 2. Let \(\varsigma_0=576\). For \(x\in\Lambda=\Lambda_N\) and integers \(1000\le r\le2N\) let \(B(x,r)=[x-r,x+r]\cap\Lambda\). This interval has at least \(r+1\) and at most \(2r+1\) sites. Let \(\mathcal N_t\) be the event that for all these \(x,r\) and all \(l\in\mathbb Z^{B(x,r)}\) with \(|l|\in\{2,4\}\), \(\sum l_i=0\), where the eigenvalues of \(H_{B(x,r)}\) are numbered by the sites of \(B(x,r)\) in an arbitrary way,

\[ |l\cdot E(H_{B(x,r)})|\ge\eta(x,r):=(t\,w_x\,r)^{-\varsigma_0}. \tag{3.12}\]

By Proposition 1 the probability of the complement is at most \(\sum_{x,r}C(2r+1)^{15}(t\,w_xr)^{-18}\le Ct^{-18}\). Let \(t\ge t_1\), where \(t_1\ge t_0\) is sufficiently large, depending only on \(W\). We show that on the intersection of \(\mathcal N_t\) with the event of Lemma 2

\[ |l\cdot\lambda|\ge\bigl(t\,w_j(1+\operatorname{diam}\operatorname{supp}l)\bigr)^{-K_0}\qquad(|l|\in\{2,4\},\ \textstyle\sum_il_i=0,\ j\in\operatorname{supp}l) \tag{3.13}\]

with \(K_0=8\varsigma_0\). With (2.5) this proves the proposition for \(t\ge t_1\); for \(t<t_1\) there is nothing to prove, if \(C_H\ge t_1\).

Let \(l,j\) be as in (3.13), \(R=\operatorname{diam}\operatorname{supp}l\), \(\mathsf Q=t\,w_j(1+R)\). For \(i\in\operatorname{supp}l\) we have \(w_i\le w_j(1+R)\), so by (2.4) \(t\,w_{x_i}\le\mathsf Q^3\) and \(|x_i-i|\le C\log\mathsf Q\), hence \(|x_i-x_j|\le R+C\log\mathsf Q\). Let \(K\) be a large number which depends only on \(W\); it is chosen before \(t_1\). Let \(r=\min(2N,R+\lceil K\log\mathsf Q\rceil+1000)\) and \(B=B(x_j,r)\). We have \(w_{x_j}\le\mathsf Q^2\) and \(r\le\mathsf Q^2\) for \(t\ge t_1\), hence \(\eta(x_j,r)\ge\mathsf Q^{-6\varsigma_0}\). If \(r=2N\), then \(B=\Lambda\), and (3.13) follows from (3.12).

Let \(r<2N\). For \(i\in\operatorname{supp}l\) let \(\varphi_i'\) be the restriction of \(\varphi_i\) to \(B\). Then \((H_B-\lambda_i)\varphi_i'\) vanishes except possibly at the two ends of \(B\), where its values are the values of \(-\varphi_i\) at the neighbouring sites \(x_j\pm(r+1)\) (if they belong to \(\Lambda\)). The distance of the sites of \(\Lambda\setminus B\) from \(x_i\) is at least \(r+1-|x_i-x_j|\ge\frac12K\log\mathsf Q\). By (2.4)

\[ \|(H_B-\lambda_i)\varphi_i'\|\le\epsilon,\qquad\|\varphi_i-\varphi_i'\|\le\epsilon,\qquad\epsilon:=C\,\mathsf Q^{9}\,\mathsf Q^{-\gamma K/4}. \]

We choose \(K\) such that \(\epsilon\le\frac1{100}\mathsf Q^{-6\varsigma_0}\le\frac1{100}\eta\), \(\eta=\eta(x_j,r)\). Let \(\psi_k,E_k\) be the normalised eigenvectors and eigenvalues of \(H_B\). By (3.12) with \(|l|=2\) the distances of the \(E_k\) are at least \(\eta\). Let \(k(i)\) be such that \(|E_k-\lambda_i|\) is minimal for \(k=k(i)\). From \(\sum_k\langle\psi_k,\varphi_i'\rangle^2(E_k-\lambda_i)^2\le\epsilon^2\) and \(|E_k-\lambda_i|\ge\frac\eta2\) for \(k\ne k(i)\) we get \(\sum_{k\ne k(i)}\langle\psi_k,\varphi_i'\rangle^2\le4\epsilon^2/\eta^2\le\frac1{100}\). So \(\langle\psi_{k(i)},\varphi_i'\rangle^2\ge\frac9{10}\) and \(|E_{k(i)}-\lambda_i|\le2\epsilon\). If \(k(i)=k(i')\) for \(i\ne i'\), then \(|\langle\varphi_i',\varphi_{i'}'\rangle|\ge\frac9{10}-\frac1{100}\); but \(\langle\varphi_i,\varphi_{i'}\rangle=0\) implies \(|\langle\varphi_i',\varphi'_{i'}\rangle|\le3\epsilon\). So the \(k(i)\) are different, and (3.12) gives \(|\sum_il_iE_{k(i)}|\ge\eta\). Therefore \(|l\cdot\lambda|\ge\eta-8\epsilon\ge\frac12\eta\ge\frac12\mathsf Q^{-6\varsigma_0}\ge\mathsf Q^{-8\varsigma_0}\). ∎

## 4. Good potentials, scales, functions of logarithmic range

Sections 4–10 contain the proof of Theorem 2. So (H) is assumed, and \(d,T,W,b_*\) and \(C_{\mathfrak a}\) are given. \(C\) and \(c>0\) denote constants which depend only on these quantities and on the constants in (H), and "\(A\) small" means \(0<A\le A_0\) with \(A_0\) depending only on them. No constant depends on \(N\), on \(b\) with (1.3), on the profile \(\mathfrak a\), on \(\alpha_0\in[0,\frac12]\), or on the choice of a good potential below.

### 4.1 Numbers

Let \(s=\frac1{10}\), as in [A] and [D], \(\kappa=\frac1{32}\), \(n_*=\frac{11}8\), and for \(j\in J\)

\[ \nu_j=a_j^{\,n_*-3\kappa},\qquad\tau_j=a_j^{\,n_*-2\kappa},\qquad I_j=a_j^{\,n_*-\kappa},\qquad\hat I_j=2^{-16}a_j^{1+\kappa}, \]

\(m_0=\lfloor\frac\kappa{10}\log_2\frac1A\rfloor\) and \(g_{0,j}=2^{-m_0}/\tau_j\). The exponents of \(\nu_j,\tau_j,I_j\) are \(\frac{41}{32},\frac{42}{32},\frac{43}{32}\). We have \(I_j\le\tau_j\le\nu_j\le a_j\le A\), and

\[ A^{\kappa/10}\le2^{-m_0}\le2A^{\kappa/10},\qquad\tau_j\le2^{-m_0},\qquad1\le g_{0,j}\le\tau_j^{-1}, \tag{4.1}\]
\[ I_j^2=\nu_jI_j\,a_j^{2\kappa},\qquad a_j^{2n_*}=\nu_jI_j\,a_j^{4\kappa},\qquad2n_*=\tfrac{11}4 . \tag{4.2}\]

\(\nu_j\) will be the lower bound for the divisors at the site \(j\), \(I_j\) the unit of the action variable, and \(2\tau_j\) the length of the edges of the boxes of parameters. The first relation in (4.2) says that the twist, in the unit \(I_j\), is smaller than the divisors. The second one says the same of the coupling which remains after the first normal form; its size will be nearly \(a_j^3\le a_j^{2n_*}\).

*The numbers \(\beta\), \(\ell_*\), \(C_0\), \(M_0\), \(\rho_0\).* All losses which come from the potential and from the profile will be absorbed in factors \(a_j^{-\beta}\). Here \(\beta\in(0,\frac1{100}]\) is a small number which depends only on \(d\). \(\ell_*\in\mathbb N\) also depends only on \(d\); it is the largest range (in a logarithmic unit) which occurs. Both are chosen at the end of the proof (Section 10.5). Then let

\[ C_0=\tfrac{40}{\gamma_0}(3n_*+24+2d),\qquad M_0=\max\bigl(4K_0/\beta,\,200\,d\bigr),\qquad\rho_0=\frac\beta{\ell_*C_0}, \]

so that \(\rho_0\le10^{-5}\gamma_0\). *Let \(\mathfrak a\) be a profile with the constants \(M_0,\rho_0,C_{\mathfrak a}\), and \(a_x=A\mathfrak a_x\).* By (1.4)

\[ a_x^p\le C_{\mathfrak a}^{|p|}\,e^{|p|\rho_0|x-y|}\,a_y^p\qquad(x,y\in J,\ p\in\mathbb R), \tag{4.3}\]

and, since \(M_0\ge200d\), \(\sum_{j\in J}a_j^x\le CA^x\) for \(x\ge\frac1{128}\), where \(C\) depends also on \(x\). If \(|p|\le100\), the factor \(e^{|p|\rho_0|x-y|}\) in (4.3) is at most \(e^{\gamma_0|x-y|/1000}\), and it is negligible in comparison with the exponential decay of the eigenfunctions. In particular

\[ \sum_{j\in J}a_j^{p}\,e^{-\gamma|x-j|}\le C\,a_x^p\qquad(x\in J,\ |p|\le100,\ \gamma\ge\tfrac1{100}\gamma_0). \tag{4.4}\]

*The relation \(\prec\).* For families \(X=(X_k)\), \(Y=(Y_k)\) of nonnegative numbers, \(X\prec Y\) (or \(X_k\prec Y_k\)) means: there are a number \(C'\) which depends only on \(d\), uniformly for \(\beta\in(0,\frac1{100}]\), and a constant \(C\), which may depend also on the integers \(\ell,n,\dots\) which occur in the context, such that \(X_k\le Ca_k^{-C'\beta}Y_k\) for all \(k\) and all small \(A\). The relation is transitive and compatible with sums and products of a finite number of terms, and with positive powers. It is used finitely often in Sections 4–10. The number of these uses and the numbers \(C'\) do not depend on \(\beta\), \(K_0\) and \(\gamma_0\). We shall choose \(\beta\) such that \(C'\beta\le\frac\kappa{1000}\) for all numbers \(C'\) which occur. So

\[ X_k\prec a_k^x\quad\text{implies}\quad X_k\le a_k^{x-\kappa/500}\ \text{ for all }k,\text{ if }A\text{ is small}. \tag{4.5}\]

### 4.2 Good potentials

Let \(N\in\mathbb N\cup\{\infty\}\), \(\Lambda_\infty=J\). A potential \(V\in[0,W]^{\Lambda_N}\) is called *good*, if \(H_{V,N}\) (the restriction of \(V+T\) to \(\ell^2(\Lambda_N)\)) has an orthonormal basis of real eigenvectors \(\varphi_j\), \(j\in\Lambda_N\), of \(\ell^2(\Lambda_N)\), with eigenvalues \(\lambda_j\), such that for all \(j,x\in\Lambda_N\) and all \(l\in\mathbb Z^{\Lambda_N}\) with finite support, \(|l|\in\{2,4\}\), \(\sum_il_i=0\), \(l_j\ne0\)

\[ |\varphi_j(x)|\le a_j^{-\beta}e^{-\gamma_0|x-j|},\qquad\sum_{y\in\Lambda_N}\varphi_j(y)^4\ge a_j^\beta,\qquad|l\cdot\lambda|\ge a_j^\beta\,(1+\operatorname{diam}\operatorname{supp}l)^{-K_0}. \tag{4.6}\]

We use (H) with \(t=A^{-\beta/(4K_0)}\). By (1.4) \(w_j^{M_0}\le C_{\mathfrak a}A/a_j\), and \(M_0\ge4K_0/\beta\). So for small \(A\)

\[ (t\,w_j)^{K_0}\le A^{-\beta/4}\Bigl(\frac{C_{\mathfrak a}A}{a_j}\Bigr)^{K_0/M_0}\le A^{-\beta/4}\Bigl(\frac{C_{\mathfrak a}A}{a_j}\Bigr)^{\beta/4}\le C\,a_j^{-\beta/4}\le a_j^{-\beta/2}. \]

Hence for \(N\ge N_0\) and small \(A\)

\[ \mathbb P\bigl(V|_{\Lambda_N}\text{ is good}\bigr)\ge1-CA^{c}. \tag{4.7}\]

### 4.3 Sets of logarithmic diameter

Let

\[ \varrho_k=C_0\log\tfrac1{a_k}\quad(k\in J);\qquad\text{we have}\quad\tfrac1{40}\gamma_0C_0=3n_*+24+2d . \tag{4.8}\]

For \(\ell\in\mathbb N\) let \(\mathcal R_\ell\) be the set of the finite non-empty sets \(\mathsf A\subset J\) with \(\operatorname{diam}\mathsf A\le\ell\varrho_k\) for all \(k\in\mathsf A\). Non-empty subsets of elements of \(\mathcal R_\ell\) are elements of \(\mathcal R_\ell\). Let \(1\le\ell\le\ell_*\). For small \(A\) the following is true.

* (R1) If \(j,k\in\mathsf A\in\mathcal R_\ell\), or if \(|j-k|\le\ell\varrho_k\), then \(a_j^x\le C_{\mathfrak a}^{|x|}a_k^{x-|x|\beta}\) for \(x\in\mathbb R\), and \(\varrho_j\le2\varrho_k\). So \(a_j^x\prec a_k^x\), if \(|x|\) is bounded by a number which depends only on \(d\).
* (R2) If \(\mathsf A,\mathsf A_1,\mathsf A_2,\dots\in\mathcal R_\ell\) (finitely many sets, their number is arbitrary) and \(\mathsf A\cap\mathsf A_i\ne\emptyset\) for all \(i\), then \(\mathsf A\cup\bigcup_i\mathsf A_i\in\mathcal R_{10\ell}\).
* (R3) The number of the \(j\in J\) with \(|j-k|\le\ell\varrho_k\) is \(\prec1\), and \((1+\ell\varrho_k)^{K_0}\prec1\).
* (R4) If \(\{j,k\}\notin\mathcal R_1\), then \(|j-k|>\frac12\varrho_j\) and \(|j-k|>\frac12\varrho_k\).

*Proof.* (R1) As \(|j-k|\le\ell\varrho_k\), we have \(\rho_0|j-k|\le\rho_0\ell_*C_0\log\frac1{a_k}=\beta\log\frac1{a_k}\), and (4.3) gives the first inequality. With \(x=-1\) it follows that \(\log\frac1{a_j}\le\log C_{\mathfrak a}+(1+\beta)\log\frac1{a_k}\le2\log\frac1{a_k}\) for small \(A\). (R3) A power of \(1+\ell\varrho_k\) is at most \(Ca_k^{-\beta}\). (R2) If \(k\in\mathsf A\), then with \(j\in\mathsf A\cap\mathsf A_i\) \(\operatorname{diam}\mathsf A_i\le\ell\varrho_j\le2\ell\varrho_k\), so the union has at most the diameter \(5\ell\varrho_k\). If \(k\in\mathsf A_i\), choose \(j\in\mathsf A\cap\mathsf A_i\); then the diameter is at most \(5\ell\varrho_j\le10\ell\varrho_k\). (R4) If \(|j-k|\le\frac12\varrho_k\), then by (R1) with \(x=1\) \(\log\frac1{a_j}\ge(1-\beta)\log\frac1{a_k}-\log C_{\mathfrak a}\ge\frac12\log\frac1{a_k}\) for small \(A\), so \(|j-k|\le\min(\varrho_j,\varrho_k)\), i.e. \(\{j,k\}\in\mathcal R_1\). By symmetry the same is true if \(|j-k|\le\frac12\varrho_j\). ∎

Only finitely many values of \(\ell\) will occur, they depend only on \(d\), and \(\ell_*\) is their maximum. "\(A\) small" includes that (R1)–(R4) hold for them.

### 4.4 Polynomials

*In the rest of Sections 4–9 we fix \(N\in\mathbb N\), \(N\ge N_0\), \(\Lambda=\Lambda_N\), and a good potential \(V^0\in[0,W]^\Lambda\) with \(\varphi_j,\lambda_j\) as in (4.6). \(U=(\varphi_j(x))_{x,j\in\Lambda}\) is an orthogonal matrix.* All estimates are uniform in \(N\) and \(V^0\).

We use complex variables \(u_j\), \(j\in\Lambda\), and real variables \(h_x\), \(x\in\Lambda\). The \(h_x\) are parameters (changes of the potential), and they are counted with the degree \(2\). For \(n\ge2\), \(\ell\ge1\) let \(\mathcal P_{n,\ell}\) be the set of the polynomials

\[ G=\sum G_{\mathbf a\mathbf a'\mathbf c}\,u^{\mathbf a}\bar u^{\mathbf a'}h^{\mathbf c},\qquad|\mathbf a|+|\mathbf a'|+2|\mathbf c|=n,\qquad\operatorname{supp}(\mathbf a,\mathbf a',\mathbf c)\in\mathcal R_\ell\text{ if }G_{\mathbf a\mathbf a'\mathbf c}\ne0, \]

and we write \(G\prec1\) if \(\max\{|G_{\mathbf a\mathbf a'\mathbf c}|:k\in\operatorname{supp}(\mathbf a,\mathbf a',\mathbf c)\}\prec1\) \((k\in\Lambda)\). The Poisson bracket is

\[ \{G,H\}=-\mathrm i\sum_{j\in\Lambda}\Bigl(\frac{\partial G}{\partial u_j}\frac{\partial H}{\partial\bar u_j}-\frac{\partial G}{\partial\bar u_j}\frac{\partial H}{\partial u_j}\Bigr),\qquad\mathrm{ad}_FG=\{G,F\}. \tag{4.9}\]

If \(H\) is real, \(\frac d{dt}G(u(t))=\{G,H\}(u(t))\) for the solutions of \(\mathrm i\dot u_j=\partial H/\partial\bar u_j\). With \(N_\lambda=\sum_{j\in\Lambda}\lambda_j|u_j|^2\) we have

\[ \{N_\lambda,u^{\mathbf a}\bar u^{\mathbf a'}h^{\mathbf c}\}=\mathrm i\bigl((\mathbf a-\mathbf a')\cdot\lambda\bigr)u^{\mathbf a}\bar u^{\mathbf a'}h^{\mathbf c}. \tag{4.10}\]

**Lemma 5.** *Let \(G\in\mathcal P_{n,\ell}\), \(H\in\mathcal P_{n',\ell'}\), \(G\prec1\), \(H\prec1\). Then \(\{G,H\}\in\mathcal P_{n+n'-2,\,10(\ell+\ell')}\) and \(\{G,H\}\prec1\).*

*Proof.* A monomial of \(\{G,H\}\) comes from a monomial of \(G\) and a monomial of \(H\) with a common index \(j\). Its support is contained in the union \(\mathsf A\) of the two supports, and \(\mathsf A\in\mathcal R_{10(\ell+\ell')}\) by (R2). Let \(k\in\mathsf A\). By (R3) the number of these pairs is \(\prec1\), since all elements of \(\mathsf A\) lie in the ball of radius \(10(\ell+\ell')\varrho_k\) around \(k\). By (R1) the coefficients are \(\prec1\) also with respect to \(k\), and the differentiations give a factor of at most \(nn'\). ∎

*Sizes.* If \(|u_i|\le a_i^{1/2-2\beta}\) and \(|h_x|\le a_x\) for all \(i,x\), then by (R1) a monomial of a polynomial \(G\in\mathcal P_{n,\ell}\), \(G\prec1\), whose support contains \(k\), has a modulus \(\prec a_k^{n/2}\).

### 4.5 Series

We use series in \((\theta,y,\eta)\). For \(\lambda=(l,m,\alpha)\in\mathbb Z^\Lambda\times\mathbb N_0^\Lambda\times\mathbb N_0^\Lambda\) let \(e_\lambda=e^{\mathrm il\cdot\theta}y^m\eta^\alpha\), \(|\lambda|=|l|+|m|+|\alpha|\), \(\operatorname{supp}\lambda=\{j:(l_j,m_j,\alpha_j)\ne0\}\), and \(\lambda\ni k\) means \(k\in\operatorname{supp}\lambda\). (From here on \(\lambda\) without an index is such a triple; the numbers \(\lambda_j\) are the eigenvalues.) Let \(\mathcal F_\ell\) be the set of the series \(F=\sum_\lambda F_\lambda e_\lambda\) such that \(|l|\le\ell\) and \(\operatorname{supp}\lambda\in\mathcal R_\ell\) for all \(\lambda\ne0\) with \(F_\lambda\ne0\). For \(0\le\sigma\le2\) let

\[ \mathsf n_{k,\sigma}(F)=\Bigl(\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|}\Bigr)^{1/s}\qquad(k\in\Lambda). \tag{4.11}\]

For \(\mathsf I=I\) or \(\mathsf I=\hat I\) let \(\{F,G\}_{\mathsf I}=\sum_j\mathsf I_j^{-1}(\partial_{\theta_j}F\,\partial_{y_j}G-\partial_{y_j}F\,\partial_{\theta_j}G)\).

**Lemma 6.** *Let \(F\in\mathcal F_\ell\), \(G\in\mathcal F_{\ell'}\), \(\mathsf n_{k,\sigma}(F)\prec a_k^x\), \(\mathsf n_{k,\sigma}(G)\prec a_k^{x'}\), \(0<\delta\le1\), \(\delta\le\sigma\le2\). Then \(\{F,G\}_{\mathsf I}\in\mathcal F_{10(\ell+\ell')}\) and \(\mathsf n_{k,\sigma-\delta}(\{F,G\}_{\mathsf I})\prec\mathsf I_k^{-1}a_k^{x+x'}\) (with constants which depend also on \(\delta\)).*

*Proof.* We have \(\{F,G\}_{\mathsf I}=\sum_j\mathsf I_j^{-1}\sum_{\lambda\ni j,\,\mu\ni j}\mathrm i(l_jm_j'-m_jl_j')F_\lambda G_\mu\,y_j^{-1}e_{\lambda+\mu}\) with \(\lambda=(l,m,\alpha)\), \(\mu=(l',m',\alpha')\). The support of such a monomial is contained in \(\operatorname{supp}\lambda\cup\operatorname{supp}\mu\in\mathcal R_{10(\ell+\ell')}\). If it contains \(k\), then \(k\in\operatorname{supp}\lambda\), \(|j-k|\le\ell\varrho_k\), or \(k\in\operatorname{supp}\mu\), \(|j-k|\le\ell'\varrho_k\). As \(|l_jm_j'-m_jl_j'|\le|\lambda||\mu|\) and \(n^s\le n\le\frac4\delta e^{s\delta n}\) for \(n\in\mathbb N\), \(\mathsf n_{k,\sigma-\delta}(\{F,G\}_{\mathsf I})^s\) is at most

\[ \Bigl(\frac4\delta\Bigr)^2\Bigl[\mathsf n_{k,\sigma}(F)^s\sum_{|j-k|\le\ell\varrho_k}{}^{\!\!\!\!*}\,\mathsf I_j^{-s}\mathsf n_{j,\sigma}(G)^s+\mathsf n_{k,\sigma}(G)^s\sum_{|j-k|\le\ell'\varrho_k}{}^{\!\!\!\!*}\,\mathsf I_j^{-s}\mathsf n_{j,\sigma}(F)^s\Bigr], \]

where the star means that \(j\) and \(k\) belong to a common element of \(\mathcal R_\ell\), respectively \(\mathcal R_{\ell'}\). Now use (R1) and (R3). ∎

## 5. The first normal form

### 5.1 The Hamiltonian in the eigenfunctions of \(H_{V^0,N}\)

We consider (1.1) on \(\Lambda=\Lambda_N\), with the potential \(V=V^0+h\), \(h\in\mathbb R^\Lambda\), and the restriction of \(T\) to \(\Lambda\times\Lambda\). It is the system \(\mathrm i\dot q_x=\partial H/\partial\bar q_x\) with the Hamiltonian \(\langle q,H_{V,N}q\rangle+\frac12\sum_{x\in\Lambda}b_x|q_x|^4\). We put

\[ q=Uu,\qquad\text{i.e.}\quad q_x=\sum_{j\in\Lambda}\varphi_j(x)u_j,\qquad u_j=\sum_{x\in\Lambda}\varphi_j(x)q_x . \tag{5.1}\]

As \(U\) is real and orthogonal, the system becomes \(\mathrm i\dot u_j=\partial H^{(N)}/\partial\bar u_j\) \((j\in\Lambda)\) with

\[ H^{(N)}=N_\lambda+P,\qquad N_\lambda=\sum_{j\in\Lambda}\lambda_j|u_j|^2,\qquad P=\sum_{x\in\Lambda}h_x|(Uu)_x|^2+\frac12\sum_{x\in\Lambda}b_x|(Uu)_x|^4 . \tag{5.2}\]

\(P\) is a polynomial in \(u,\bar u,h\) of degree \(4\) in the sense of Section 4.4. Its monomials are \(h_xu_i\bar u_j\) with the coefficient \(\varphi_i(x)\varphi_j(x)\), and \(u_iu_j\bar u_m\bar u_n\) with coefficients which are bounded by \(2b_*\sum_x|\varphi_i\varphi_j\varphi_m\varphi_n|(x)\). Let \(\mathsf A=\operatorname{supp}(\mathbf a,\mathbf a',\mathbf c)\) be the support of a monomial. In the first case \(\operatorname{diam}\mathsf A\le|x-i|+|x-j|\). In the second case \(\operatorname{diam}\mathsf A\le|x-i|+|x-j|+|x-m|+|x-n|\) for every \(x\). So by (4.6)

\[ |P_{\mathbf a\mathbf a'\mathbf c}|\le C\,\bigl(\max_{j\in\mathsf A}a_j^{-\beta}\bigr)^4e^{-\gamma_0\operatorname{diam}\mathsf A/2}. \tag{5.3}\]

We write \(P=P^\le+P^>\), where \(P^\le\) contains the terms with \(\mathsf A\in\mathcal R_1\). By (5.3) and (R1) \(P^\le\in\mathcal P_{4,1}\), \(P^\le\prec1\).

*The diagonal part.* Let

\[ S_{jx}=\varphi_j(x)^2,\qquad G_j=\sum_{x\in\Lambda}b_x\varphi_j(x)^4,\qquad B_{ij}=(2-\delta_{ij})\sum_{x\in\Lambda}b_xS_{ix}S_{jx}\qquad(i,j,x\in\Lambda), \tag{5.4}\]

so \(G_j=B_{jj}\). Let \(S^\le_{jx}=S_{jx}\) if \(\{j,x\}\in\mathcal R_1\), and \(S^\le_{jx}=0\) otherwise; \(B^\le_{ij}=B_{ij}\) if \(\{i,j\}\in\mathcal R_1\), and \(B^\le_{ij}=0\) otherwise. By (1.3) and (4.6) all \(G_j\) have the same sign, and

\[ a_j^\beta\le|G_j|\le b_*,\qquad0\le S_{jx}\le a_j^{-2\beta}e^{-2\gamma_0|x-j|},\qquad|B_{ij}|\le2b_* . \tag{5.5}\]

(For the last inequality use \(S_{jx}\le1\) and \(\sum_xS_{ix}=1\).) The condition on the signs in (1.3) is used below only through the lower bound \(|G_j|\ge a_j^\beta\). The sum of the terms of \(P^\le\) with \(\mathbf a=\mathbf a'\) is

\[ Z_4=\sum_{j\in\Lambda}(S^\le h)_j|u_j|^2+\frac12\sum_{i,j\in\Lambda}B^\le_{ij}|u_i|^2|u_j|^2 . \tag{5.6}\]

### 5.2 The transformation

Let \(K_1\) be the smallest integer with

\[ \tfrac1{10}K_1\ge3n_*+23+2d . \tag{5.7}\]

If the flow \(\varphi_F^t\) of \(\mathrm i\dot u_j=\partial F/\partial\bar u_j\), \(F\) real, is defined for \(0\le t\le1\), Taylor's formula in \(t\) gives, by \(\frac d{dt}G\circ\varphi_F^t=(\mathrm{ad}_FG)\circ\varphi_F^t\),

\[ G\circ\varphi_F^1=\sum_{n=0}^{K_1}\frac1{n!}\mathrm{ad}_F^nG+\int_0^1\frac{(1-t)^{K_1}}{K_1!}(\mathrm{ad}_F^{K_1+1}G)\circ\varphi_F^t\,dt . \tag{5.8}\]

The variables \(h_x\) are constant along these flows.

**Lemma 7.** *There are \(\ell_0,n_{\max}\in\mathbb N\), depending only on \(d\), and real polynomials \(F_B\in\mathcal P_{4,\ell_0}\), \(T_{1,n}\in\mathcal P_{n,\ell_0}\) \((6\le n\le n_{\max})\), \(T_{2,n}\in\mathcal P_{n,\ell_0}\) \((2K_1+4\le n\le n_{\max})\), all of them \(\prec1\), such that with \(T_i=\sum_nT_{i,n}\), wherever the flow is defined,*

\[ (N_\lambda+P^\le)\circ\varphi_{F_B}^1=N_\lambda+Z_4+T_1+\int_0^1\frac{(1-t)^{K_1}}{K_1!}\,T_2\circ\varphi_{F_B}^t\,dt . \tag{5.9}\]

*Proof.* Let \(F_B\) have the coefficients

\[ (F_B)_{\mathbf a\mathbf a'\mathbf c}=\frac{\mathrm i\,P_{\mathbf a\mathbf a'\mathbf c}}{(\mathbf a-\mathbf a')\cdot\lambda}\quad\text{if }\mathbf a\ne\mathbf a',\ \operatorname{supp}(\mathbf a,\mathbf a',\mathbf c)\in\mathcal R_1, \]

and all other coefficients \(0\). For these monomials \(|\mathbf a|=|\mathbf a'|\in\{1,2\}\). So \(l=\mathbf a-\mathbf a'\) satisfies \(\sum_il_i=0\) and \(|l|\in\{2,4\}\). Let \(k\in\mathsf A=\operatorname{supp}(\mathbf a,\mathbf a',\mathbf c)\in\mathcal R_1\) and \(j\in\operatorname{supp}l\subset\mathsf A\). By (4.6), (R1) and (R3) \(|l\cdot\lambda|^{-1}\le a_j^{-\beta}(1+\varrho_k)^{K_0}\prec1\). Hence \(F_B\prec1\). The coefficients of \(P\) are real and symmetric in \((\mathbf a,\mathbf a')\), so \(F_B\) is real. By (4.10)

\[ \mathrm{ad}_{F_B}N_\lambda=\{N_\lambda,F_B\}=Z_4-P^\le . \]

Insert this into (5.8) for \(G=N_\lambda+P^\le\), \(F=F_B\). The sum over \(n\) is \(N_\lambda+Z_4+T_1\) with

\[ T_1=\sum_{n=1}^{K_1}\frac1{n!}\mathrm{ad}_{F_B}^nP^\le+\sum_{n=1}^{K_1-1}\frac1{(n+1)!}\mathrm{ad}_{F_B}^n(Z_4-P^\le), \]

and \(T_2=\mathrm{ad}_{F_B}^{K_1+1}(N_\lambda+P^\le)=\mathrm{ad}_{F_B}^{K_1}(Z_4-P^\le)+\mathrm{ad}_{F_B}^{K_1+1}P^\le\). The operator \(\mathrm{ad}_{F_B}\) raises the degree by \(2\). So the terms of \(T_1\) have at least the degree \(6\), and those of \(T_2\) at least the degree \(4+2K_1\). By Lemma 5 all these polynomials are \(\prec1\), with supports in \(\mathcal R_{\ell_0}\) for some \(\ell_0\) which depends only on \(K_1\), i.e. only on \(d\). The bracket (4.9) of two real functions is real, so \(T_1,T_2\) are real. ∎

*The sizes.* At the points which we shall consider, \(T_1\) has at the site \(k\) nearly the size \(a_k^3\), and \(3>2n_*\). So by (4.2) one normal form step is sufficient. The terms \(h_x|(Uu)_x|^2\) will have nearly the size \(a_x^{2+\kappa}\).

## 6. The effective potential, boxes of parameters, first exclusion

### 6.1 Boxes of potentials

For \(x\in\Lambda=\Lambda_N\) let \(\mathsf w_x=W/\lceil Wa_x^{-1-\kappa}\rceil\). For small \(A\) \(\frac12a_x^{1+\kappa}\le\mathsf w_x\le a_x^{1+\kappa}\). The interval \([0,W]\) is the union of the intervals \([n\mathsf w_x,(n+1)\mathsf w_x]\), \(0\le n<W/\mathsf w_x\), and \([0,W]^\Lambda\) is the union of the corresponding boxes \(\mathsf Q=\prod_{x\in\Lambda}\mathsf Q_x\), whose interiors are disjoint. *For every box \(\mathsf Q\) which contains a good potential we choose one, \(V^0=V^0(\mathsf Q)\in\mathsf Q\).* In Sections 6–9 a box \(\mathsf Q\) and \(V^0\) are fixed, and \(\varphi_j,\lambda_j,U,S,G_j,B,F_B,\dots\) belong to this \(V^0\). Let

\[ \mathsf{An}_N=\{q\in\mathbb C^\Lambda:\alpha_0a_x\le|q_x|^2\le a_x\ (x\in\Lambda)\},\qquad\mathcal U=\{(h,u)\in\mathbb R^\Lambda\times\mathbb C^\Lambda:\ V^0+h\in\mathsf Q,\ Uu\in\mathsf{An}_N\}. \]

\(\mathcal U\) is compact. Let \(\mathbf P\) be the uniform distribution on \(\mathcal U\). Given that \(V|_\Lambda\in\mathsf Q\), the pair \((V|_\Lambda,q(0)|_\Lambda)\) is uniformly distributed on \(\mathsf Q\times\mathsf{An}_N\). So \((h,u)=(V|_\Lambda-V^0,U^Tq(0)|_\Lambda)\) has the conditional distribution \(\mathbf P\), since \(U\) is orthogonal. For \((h,u)\in\mathcal U\) and small \(A\)

\[ |h_x|\le a_x^{1+\kappa},\qquad|u_j|\le\sum_{x\in\Lambda}|\varphi_j(x)|a_x^{1/2}\le a_j^{-\beta}\sum_{x\in\Lambda}e^{-\gamma_0|x-j|}a_x^{1/2}\le a_j^{\frac12-2\beta}. \tag{6.1}\]

(For the last inequality see (4.4).)

### 6.2 The effective potential

For \((h,u)\in\mathcal U\) with \(u_j\ne0\) for all \(j\) let \(\xi_j=|u_j|^2\) and

\[ v_j=-G_j\xi_j,\qquad\theta_j^0=-\arg u_j\in\mathbb T,\qquad g_x=h_x+2b_x\sum_{j\in\Lambda}S^\le_{jx}\xi_j\qquad(j,x\in\Lambda). \tag{6.2}\]

We use \((g,v,\theta^0)\) as coordinates. The Lebesgue measure on \(\mathbb C^\Lambda\) is a constant multiple of \(\prod_jd\xi_jd\theta_j^0\), and for fixed \(u\) the map \(h\mapsto g\) is a translation. So in these coordinates \(\mathbf P\) has a constant density on (the image of) \(\mathcal U\).

*Remark (why these coordinates).* By perturbation theory and (5.6) the frequency of the \(j\)-th eigenfunction is \(\omega_j\approx\lambda_j+(Sh)_j+\sum_iB_{ji}|u_i|^2\). Here

\[ (Sh)_j+\sum_iB_{ji}|u_i|^2=\sum_x\varphi_j(x)^2\Bigl(h_x+2b_x\sum_i\varphi_i(x)^2|u_i|^2\Bigr)-G_j|u_j|^2 . \]

The bracket is the potential which acts on a small perturbation of the solution, averaged over the angles. If this effective potential is kept fixed, \(\omega_j\) depends in first approximation only on the action of the same eigenfunction. The matrix \(B\) itself is not diagonally dominant, because neighbouring eigenfunctions may overlap strongly. This difficulty disappears, since the potential can be used as a further parameter.

**Lemma 8.** *For small \(A\)*

\[ S^\le h+B^\le\xi=S^\le g+v+\Delta\xi,\qquad\Delta_{ij}\ne0\Rightarrow\{i,j\}\in\mathcal R_{10},\qquad|\Delta_{ij}|\le a_j^{10}\quad(i,j\in\Lambda). \tag{6.3}\]

*Proof.* The equation holds with \(\Delta_{ij}=B^\le_{ij}+\delta_{ij}G_j-2\sum_xb_xS^\le_{ix}S^\le_{jx}\). \(\Delta\) is symmetric. If \(\{i,j\}\in\mathcal R_1\), then by (5.4) \(\Delta_{ij}=2\sum_xb_x(S_{ix}S_{jx}-S^\le_{ix}S^\le_{jx})\), and only those \(x\) contribute for which \(\{i,x\}\notin\mathcal R_1\) or \(\{j,x\}\notin\mathcal R_1\). By (R4) \(|i-x|>\frac12\varrho_i\) or \(|j-x|>\frac12\varrho_j\). If \(\{i,j\}\notin\mathcal R_1\), then \(\Delta_{ij}=-2\sum_xb_xS_{ix}^\le S_{jx}^\le\), and only the \(x\) with \(\{i,x\},\{j,x\}\in\mathcal R_1\) contribute. If there is such an \(x\), \(\{i,j\}\in\mathcal R_{10}\) by (R2), and \(|i-j|>\frac12\varrho_i\) by (R4). So in both cases \(\{i,j\}\in\mathcal R_{10}\), and \(|i-x|+|j-x|>\frac12\min(\varrho_i,\varrho_j)\) for all \(x\) which contribute. By (5.5)

\[ |\Delta_{ij}|\le2b_*a_i^{-2\beta}a_j^{-2\beta}\sum_xe^{-\gamma_0(|i-x|+|j-x|)}e^{-\frac12\gamma_0\min(\varrho_i,\varrho_j)}\le Ca_i^{-2\beta}a_j^{-2\beta}\max(a_i,a_j)^{\gamma_0C_0/2} . \]

By (4.8) \(\gamma_0C_0/2\ge20\). So the last factor is at most \(\max(a_i,a_j)^{20}\), and by (R1) \(a_i\) can be replaced by \(a_j\) with a small loss. ∎

### 6.3 Boxes of actions

The boxes

\[ \mathsf B=\prod_{j\in\Lambda}[v_j^0-\tau_j,v_j^0+\tau_j],\qquad v_j^0\in(2\mathbb Z+1)\tau_j, \]

cover \(\mathbb R^\Lambda\), and their interiors are disjoint. We use only the boxes with \(v_j^0/G_j<0\) for all \(j\in\Lambda\); they cover all \(v\) which occur in (6.2). (The boundaries of the boxes \(\mathsf B\) and \(\mathsf Q\) form null sets, which are removed from all sets of good points.) \(\mathsf B\times\{(g,\theta^0)\}\) denotes the set of the points with the coordinates \((g,v,\theta^0)\), \(v\in\mathsf B\). *We shall always fix \(\mathsf B\), \(g\) and \(\theta^0\), and use \(v\in\mathsf B\), or \(\eta\in[-1,1]^\Lambda\) with \(v_j=v_j^0+\tau_j\eta_j\), as the parameter.* So \(\xi_j=-v_j/G_j\) and \(h_x=g_x-2b_x\sum_jS_{jx}^\le\xi_j\) are the functions

\[ \xi_j=\xi_j^0-\frac{\tau_j}{G_j}\eta_j,\qquad h_x=h_x^0+2b_x\sum_{j\in\Lambda}S^\le_{jx}\frac{\tau_j}{G_j}\eta_j, \tag{6.4}\]

where \(\xi_j^0,h_x^0\) are the values at \(\eta=0\). By (5.5) and (R1), (R3) the coefficients of the \(\eta_j\) in \(\xi_j\) are \(\prec\tau_j\), and those in \(h_x\) are \(\prec\tau_x\), and their number is \(\prec1\).

Assume that \(\mathsf B\times\{(g,\theta^0)\}\subset\mathcal U\), and that \(\xi_j\ge a_j^{1+\kappa}\) for all \(j\) at one point of this set. As \(\tau_j/|G_j|\le a_j^{n_*-2\kappa-\beta}\) and \(n_*-2\kappa-\beta>1+\kappa\), and by (6.1), for small \(A\)

\[ \tfrac12a_j^{1+\kappa}\le\xi_j,\xi_j^0\le a_j^{1-4\beta},\qquad|h_x|,|h_x^0|\le a_x^{1+\kappa}\qquad\text{for all }\eta\in[-1,1]^\Lambda . \tag{6.5}\]

### 6.4 The approximate normal coordinates of the given point

Let \(\mathcal J_j=|u_j|^2\). For \((h,u)\in\mathbb R^\Lambda\times\mathbb C^\Lambda\) let

\[ \xi_j'(h,u)=\sum_{n=0}^{K_1}\frac{(-1)^n}{n!}\bigl(\mathrm{ad}_{F_B}^n\mathcal J_j\bigr)(h,u),\qquad\omega_j^B(h,u)=\lambda_j+(S^\le h)_j+\sum_{i\in\Lambda}B^\le_{ji}\,\xi_i'(h,u). \tag{6.6}\]

By Taylor's formula \(\xi'_j\) is an approximate value of \(\mathcal J_j\) at the point \(\varphi_{F_B}^{-1}(u)\), and by (5.6) \(\omega^B\) is approximately the frequency vector of \(N_\lambda+Z_4\) at this point. By (6.3)

\[ \omega_j^B=\lambda_j+(S^\le g)_j+v_j+r_j,\qquad r_j=\sum_{i\in\Lambda}\Delta_{ji}\mathcal J_i+\sum_{i\in\Lambda}B_{ji}^\le(\xi_i'-\mathcal J_i). \tag{6.7}\]

For a function \(f\) of \(\eta\), \(f=\sum_\alpha f_\alpha\eta^\alpha\), let \(\mathsf n(f)=(\sum_\alpha|f_\alpha|^se^{2s|\alpha|})^{1/s}\).

**Lemma 9.** *There is \(\ell_1\), depending only on \(d\), such that for small \(A\):*

*(a) At all points with \(\frac12a_i^{1+\kappa}\le|u_i|^2\le a_i^{1-4\beta}\), \(|h_x|\le a_x\) \((i,x\in\Lambda)\) we have \(|\xi_j'-\mathcal J_j|\prec a_j^2\), \(|r_j|\prec a_j^2\), and for the partial derivatives in the coordinates \((g,v,\theta^0)\)*

\[ \Bigl|\frac{\partial r_i}{\partial v_j}\Bigr|\prec a_j^{1-\kappa}\quad(i,j\in\Lambda),\qquad\frac{\partial r_i}{\partial v_j}=0\ \text{ if }\{i,j\}\notin\mathcal R_{\ell_1}. \]

*(b) Let (6.5) hold for \(\mathsf B,g,\theta^0\), and regard \(\xi_j',r_j,\omega_j^B\) as functions of \(\eta\) by (6.4) and \(u_i=\xi_i^{1/2}e^{-\mathrm i\theta_i^0}\). They are power series in \(\eta\) which contain only \(\eta^\alpha\) with \(\operatorname{supp}\alpha\cup\{j\}\in\mathcal R_{\ell_1}\), and*

\[ \mathsf n(\xi_j'-\xi_j)\prec a_j^2,\qquad\mathsf n(r_j)\prec a_j^2,\qquad\mathsf n(r_j-r_j|_{\eta=0})\prec\tau_ja_j^{1-\kappa},\qquad\mathsf n(\omega_j^B-\omega_j^B|_{\eta=0})\prec\tau_j . \]

*Proof.* By (4.9) \(\{\mathcal J_j,F_B\}\) consists of the monomials of \(F_B\) which contain \(u_j\) or \(\bar u_j\), multiplied by \(\mathrm i(\mathbf a_j-\mathbf a_j')\). So by Lemmas 5 and 7 \(\mathrm{ad}_{F_B}^n\mathcal J_j\) \((n\ge1)\) is a polynomial of degree \(2n+2\ge4\) with coefficients \(\prec1\). By (R2) every monomial comes from sets with common indices whose union contains \(j\) and belongs to some \(\mathcal R_\ell\), and by (R3) the number of the monomials is \(\prec1\). So \(\xi_j'-\mathcal J_j\) and the second part of \(r_j\) are sums of \(\prec1\) monomials of this kind, with degrees between \(4\) and \(2K_1+2\). The first part of \(r_j\) consists of \(\prec1\) terms \(\Delta_{ji}|u_i|^2\) with \(|\Delta_{ji}|\le a_j^{10}\), \(\{i,j\}\in\mathcal R_{10}\).

(a) At the points in question \(|u_i|\prec a_i^{1/2}\), \(|h_x|\le a_x\), so a monomial of degree \(n\ge4\) of the kind described is \(\prec a_j^{n/2}\prec a_j^2\). This gives the first two estimates. By (6.2), in the coordinates \((g,v,\theta^0)\) only \(u_j\), \(\bar u_j\) and the \(h_x\) with \(\{j,x\}\in\mathcal R_1\) depend on \(v_j\), and

\[ \Bigl|\frac1{u_j}\frac{\partial u_j}{\partial v_j}\Bigr|=\frac1{2|G_j|\xi_j}\prec a_j^{-1-\kappa},\qquad\Bigl|\frac{\partial h_x}{\partial v_j}\Bigr|=\Bigl|2b_x\frac{S^\le_{jx}}{G_j}\Bigr|\prec1 . \]

So the derivative of a monomial of degree \(n\geq 4\) with respect to \(v_j\) is \(\prec a_j^{n/2}(a_j^{-1-\kappa}+a_j^{-1})\prec a_j^{1-\kappa}\). The terms with \(\Delta\) are much smaller. The statement on the supports follows from (R2).

(b) By (6.4) \(u_i=(\xi_i^0)^{1/2}(1-X_i)^{1/2}e^{-\mathrm i\theta_i^0}\) with \(X_i=\frac{\tau_i}{G_i\xi_i^0}\eta_i\), and by (6.5) \(|\frac{\tau_i}{G_i\xi_i^0}|\le2\tau_ia_i^{-1-\kappa-\beta}\le2a_i^{1/4}\). So for small \(A\) the powers \((1-X_i)^{n/2}\) are power series in \(\eta_i\) with \(\mathsf n((1-X_i)^{n/2})\le C\) and \(\mathsf n((1-X_i)^{n/2}-1)\prec\tau_ia_i^{-1-\kappa}\). By (6.4), (6.5) \(\mathsf n(h_x)\prec a_x^{1+\kappa}\) and \(\mathsf n(h_x-h_x^0)\prec\tau_x\). Hence a monomial of degree \(n\ge4\) of the kind described has \(\mathsf n(\cdot)\prec a_j^{n/2}\). If its value at \(\eta=0\) is subtracted, every remaining term contains at least one of the small factors, and \(\mathsf n(\cdot)\prec a_j^{n/2}(\tau_ja_j^{-1-\kappa}+\tau_ja_j^{-1})\prec\tau_ja_j^{1-\kappa}\). For the terms with \(\Delta\) we have \(\mathsf n(\Delta_{ji}\xi_i)\prec a_j^{10}\), \(\mathsf n(\Delta_{ji}(\xi_i-\xi_i^0))\prec a_j^{10}\tau_j\). The last assertion follows from (6.7), since \(g\) is fixed and \(v_j=v_j^0+\tau_j\eta_j\). ∎

### 6.5 The first exclusion

Let \(L\) be a natural number which depends only on \(d\). It will be fixed in Section 8. For \(l\in\mathbb Z^\Lambda\setminus\{0\}\) let \(\nu(l)=\max_{j\in\operatorname{supp}l}\nu_j\).

**Lemma 10.** *Let \(\mathcal U^1\) be the set of the points \((h,u)\in\mathcal U\), with the coordinates \((g,v,\theta^0)\), which have the following three properties.*

*(1) \(|u_j|^2\ge a_j^{1+\kappa}\) for all \(j\in\Lambda\).*

*(2) \(\mathsf B\times\{(g,\theta^0)\}\subset\mathcal U\) for the box \(\mathsf B\) which contains \(v\).*

*(3) \(|l\cdot\omega^B(h,u)|\ge2\nu(l)\) for all \(l\in\mathbb Z^\Lambda\) with \(0<|l|\le L\), \(\operatorname{supp}l\in\mathcal R_L\).*

*Then \(\mathbf P(\mathcal U\setminus\mathcal U^1)\le CA^c\) for small \(A\).*

*Proof.* Under \(\mathbf P\) the variables \(h_x\) and \(q_x=(Uu)_x\), \(x\in\Lambda\), are independent; \(V_x^0+h_x\) is uniformly distributed on the interval \(\mathsf Q_x\) of length \(\mathsf w_x\ge\frac12a_x^{1+\kappa}\), and \(q_x\) on the annulus (or disc) \(\alpha_0a_x\le|q_x|^2\le a_x\), whose area is at least \(\frac\pi2a_x\).

*(1)* Let \(j\in\Lambda\), and let \(x\) be a point where \(|\varphi_j|\) is maximal. By (4.6) \(a_j^\beta\le\sum_y\varphi_j(y)^4\le\varphi_j(x)^2\le a_j^{-2\beta}e^{-2\gamma_0|x-j|}\). So \(|x-j|\le\frac{3\beta}{2\gamma_0}\log\frac1{a_j}\le\varrho_j\), and \(a_x^{-1}\prec a_j^{-1}\) by (R1). Fix all \(q_y\), \(y\ne x\). Since \(u_j=\sum_y\varphi_j(y)q_y\), the inequality \(|u_j|^2<a_j^{1+\kappa}\) means that \(q_x\) lies in a disc of area \(\pi a_j^{1+\kappa}\varphi_j(x)^{-2}\). So its probability is at most \(2a_j^{1+\kappa}\varphi_j(x)^{-2}a_x^{-1}\prec a_j^\kappa\). The sum over \(j\) is at most \(CA^{\kappa/2}\) by (4.5).

*(2)* Let \((h,u)\in\mathcal U\) have the property (1), \(v\in\mathsf B\), \(\tilde v\in\mathsf B\). Then \(\tilde\xi_j=-\tilde v_j/G_j\) satisfies \(|\tilde\xi_j-\xi_j|\le2\tau_j/|G_j|\prec\tau_j\), so \(\tilde\xi_j>0\) for small \(A\). Let \((\tilde h,\tilde u)\) be the point with the coordinates \((g,\tilde v,\theta^0)\). By (6.2)

\[ |\tilde h_x-h_x|\prec\tau_x,\qquad|\tilde u_j-u_j|=\bigl|\tilde\xi_j^{1/2}-\xi_j^{1/2}\bigr|\le\frac{|\tilde\xi_j-\xi_j|}{\xi_j^{1/2}}\prec\tau_ja_j^{-(1+\kappa)/2}. \]

Let \(q=Uu\), \(\tilde q=U\tilde u\). By (4.6) and (4.4) \(|\tilde q_x-q_x|\le\sum_ja_j^{-\beta}e^{-\gamma_0|x-j|}|\tilde u_j-u_j|\prec\tau_xa_x^{-(1+\kappa)/2}\). As \(n_*-2\kappa-\frac{1+\kappa}2>\frac12\), it follows that \(|\tilde q_x|\le2a_x^{1/2}\) and

\[ \bigl||\tilde q_x|^2-|q_x|^2\bigr|\prec\tau_xa_x^{-\kappa/2} . \]

So by (4.5), for small \(A\), \(|\tilde h_x-h_x|\le\epsilon_x:=\tau_xa_x^{-\kappa}\) and \(||\tilde q_x|^2-|q_x|^2|\le\epsilon_x\). Hence (2) is true if (1) holds and if for all \(x\in\Lambda\) the distances of \(V_x^0+h_x\) to the end points of \(\mathsf Q_x\), and those of \(|q_x|^2\) to \(\alpha_0a_x\) and \(a_x\), are at least \(\epsilon_x\). The probability that this fails for some \(x\) is at most

\[ \sum_x\Bigl(\frac{2\epsilon_x}{\mathsf w_x}+\frac{4\epsilon_x}{a_x}\Bigr)\le8\sum_x\tau_xa_x^{-1-2\kappa}=8\sum_xa_x^{\frac14}\le CA^{1/4}. \]

*(3)* Let \(l\) be as in (3), and let \(j\in\operatorname{supp}l\) be such that \(|l_j|=\max_i|l_i|\). Let \(\mathsf t_j=a_j^{1+2\kappa}\), and let \(\mathcal E_l\) be the set of the points of \(\mathcal U\) which have the property (1) and satisfy \(|l\cdot\omega^B|<2\nu(l)\). Let \(\mathcal U^+\) be the set of the \((h,u)\) such that for all \(x\in\Lambda\), with \(q=Uu\),

\[ \operatorname{dist}(V_x^0+h_x,\mathsf Q_x)\le a_x^{1+3\kappa/2},\qquad\alpha_0a_x-a_x^{1+\kappa}\le|q_x|^2\le a_x+a_x^{1+\kappa}. \]

Its volume is at most \(\prod_x(1+4a_x^{\kappa/2})(1+4a_x^\kappa)\le\exp(8\sum_xa_x^{\kappa/2})\le2\) times the volume of \(\mathcal U\), if \(A\) is small (note that \(\frac\kappa2=\frac1{64}\)).

We change only the coordinate \(v_j\). Let \((h,u)\in\mathcal E_l\) have the coordinates \((g,v,\theta^0)\), let \(|\tilde v_j-v_j|\le\mathsf t_j\), \(\tilde v_i=v_i\) for \(i\ne j\), and let \((\tilde h,\tilde u)\) be the point with the coordinates \((g,\tilde v,\theta^0)\), \(\tilde q=U\tilde u\). Then \(|\tilde\xi_j-\xi_j|\le\mathsf t_j/|G_j|\prec a_j^{1+2\kappa}\). So \(\frac12a_j^{1+\kappa}\le\tilde\xi_j\le2a_j^{1-4\beta}\) for small \(A\), and as in (2), by (R1) and (4.3),

\[ |\tilde h_x-h_x|\prec a_x^{1+2\kappa},\quad|\tilde u_j-u_j|\prec a_j^{\frac12+\frac{3\kappa}2},\quad|\tilde q_x-q_x|=|\varphi_j(x)||\tilde u_j-u_j|\prec a_x^{\frac12+\frac{3\kappa}2},\quad\bigl||\tilde q_x|^2-|q_x|^2\bigr|\prec a_x^{1+\frac{3\kappa}2} . \]

So \((\tilde h,\tilde u)\in\mathcal U^+\) for small \(A\), and \(|\tilde h_x|\le a_x\), since \(|h_x|\le a_x^{1+\kappa}\). By (6.7) and Lemma 9(a) (whose proof is not changed by the factor \(2\)), at all these points

\[ \Bigl|\frac{\partial(l\cdot\omega^B)}{\partial v_j}-l_j\Bigr|=\Bigl|\sum_il_i\frac{\partial r_i}{\partial v_j}\Bigr|\prec|l|\,a_j^{1-\kappa},\qquad\text{hence}\quad\Bigl|\frac{\partial(l\cdot\omega^B)}{\partial v_j}\Bigr|\ge\frac12\ \text{ for small }A. \]

Now fix \(g,\theta^0\) and all \(v_i\), \(i\ne j\), and let \(\mathsf E\subset\mathbb R\) be the set of the \(v_j\) for which the point belongs to \(\mathcal E_l\). Divide \(\mathbb R\) into intervals of length \(\mathsf t_j\). If such an interval \(\mathsf q\) contains a point of \(\mathsf E\), then for all \(v_j\in\mathsf q\) the point belongs to \(\mathcal U^+\), and the derivative above has a constant sign and a modulus \(\ge\frac12\) on \(\mathsf q\). So \(|\mathsf E\cap\mathsf q|\le8\nu(l)=8\nu(l)\mathsf t_j^{-1}|\mathsf q|\). We sum over the intervals \(\mathsf q\) and integrate over the other coordinates. As \(\mathbf P\) and the volume have constant densities in the coordinates \((g,v,\theta^0)\), this gives

\[ \mathbf P(\mathcal E_l)\le\frac{8\nu(l)}{\mathsf t_j}\cdot\frac{\operatorname{Vol}(\mathcal U^+)}{\operatorname{Vol}(\mathcal U)}\le\frac{16\nu(l)}{\mathsf t_j}\prec\nu_ja_j^{-1-2\kappa}=a_j^{\frac7{32}} . \]

The number of the \(l\) in (3) with \(j\in\operatorname{supp}l\) is \(\prec1\). So the probability that (1) holds and (3) fails is at most \(\sum_ja_j^{1/8}\le CA^{1/8}\). ∎

\(\mathcal U^1\) is a Borel set: \(\mathcal U\) is compact, so \(\{(g,\theta^0):\mathsf B\times\{(g,\theta^0)\}\subset\mathcal U\}\) is closed for every \(\mathsf B\), and (1), (3) are finitely many inequalities between continuous functions.

## 7. Coordinates around the normal form of the given point

*From now on we fix also a box \(\mathsf B\), an effective potential \(g\in\mathbb R^\Lambda\) and angles \(\theta^0\in\mathbb T^\Lambda\) such that \(\mathsf B\times\{(g,\theta^0)\}\subset\mathcal U\), and such that (1) and (3) of Lemma 10 are true at one point of this set, with the coordinate \(\eta^1\in[-1,1]^\Lambda\).* We call \((\mathsf B,g,\theta^0)\) *admissible*. We fix representatives \(\theta^0_j\in\mathbb R\) of the angles. So (6.5) holds. All estimates are uniform in \(N\), \(\mathsf Q\), \(V^0\) and in the admissible triples. For \(\eta\in[-1,1]^\Lambda\) let \((h(\eta),u^0(\eta))\) be the point with the coordinates \((g,v,\theta^0)\); so \(u_j^0=\xi_j^{1/2}e^{-\mathrm i\theta_j^0}\), with \(\xi_j\) and \(h_x\) from (6.4). \(u^0(\eta)\) is the *given point*, and \(V^0+h(\eta)\) the *given potential*. We write \(\xi'_j(\eta),\omega_j^B(\eta),r_j(\eta)\) for the values of (6.6), (6.7) at \((h(\eta),u^0(\eta))\). In all Hamiltonians the variables \(h_x\) are replaced by the functions \(h_x(\eta)\), and \(\eta\) is a parameter.

### 7.1 Weighted quasi-norms

We quote what we need from [A], Sections 2.2–2.4. Let \(\mathsf p,\mathsf q:\Lambda\to(0,\infty)\). The weight generated by \(\mathsf p\) and \(\mathsf q\) is the function \(\mathcal W(\mathsf A)=\max_{j\in\mathsf A}\mathsf p_j\cdot\max_{j\in\mathsf A}\mathsf q_j\) of the non-empty sets \(\mathsf A\subset\Lambda\), with the relative weights \(\mathcal W_k(\mathsf A)=\mathcal W(\mathsf A\cup\{k\})/\mathcal W(\{k\})\ge1\) \((k\in\Lambda,\ \mathsf A\subset\Lambda)\). They are nondecreasing in \(\mathsf A\), and

\[ \mathcal W(\mathsf A\cup\mathsf A')\le\mathcal W(\mathsf A)\,\mathcal W_k(\mathsf A')\quad\text{if }k\in\mathsf A . \tag{7.1}\]

\(\mathcal W(\lambda)\), \(\mathcal W_k(\lambda)\) stand for the values at \(\operatorname{supp}\lambda\). For a family \(\mathsf I=(\mathsf I_k)\), \(0<\mathsf I_k\le1\), let

\[ [F]_{\mathcal W,\sigma}=\sum_{\lambda\ne0}|F_\lambda|^s\mathcal W(\lambda)e^{s\sigma|\lambda|},\quad\langle F\rangle^{\mathsf I}_{\mathcal W,k,\sigma}=\mathsf I_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^s\mathcal W_k(\lambda)e^{s\sigma|\lambda|},\quad|f|_{\mathcal W,k,\sigma}=\sum_\lambda|f_\lambda|^s\mathcal W_k(\lambda)e^{s\sigma|\lambda|}. \]

If the coefficients are power series in \(t\), these expressions contain also the sum over the powers of \(t\). For \(|t|\le1\) the value at \(t\) has at most this quasi-norm, and so has \(\int_0^1\psi(t)F(t)\,dt\), if \(|\psi|\le1\). \(|\cdot|_{\mathcal W,k,\sigma}\) is submultiplicative. Since \(s<1\), \(\sum x_i\le(\sum x_i^s)^{1/s}\) for \(x_i\ge0\). \(D_\sigma\) is the set of the \((\theta,y,\eta)\) with \(|\mathrm{Im}\,\theta_j|\le\sigma\), \(|y_j|,|\eta_j|\le e^\sigma\). There are absolute constants \(c_\star\in(0,1)\) and \(C_\star\) with the following properties, for every weight \(\mathcal W\) which is generated by two functions, and every \(\mathsf I\). (In [A] the family \(\mathsf I\) is denoted by \(I\); it is an arbitrary family of numbers in \((0,1]\). The functions \(a_k,b_k\) in (7.2) and (7.3) should not be confused with the numbers \(a_k\) and \(b_k\) of Section 1.)

* *([A], Lemma 1.)* Let \(0<\delta\le1\), \(\sigma\ge0\), let \(\mathsf T(\theta,y,\eta)=(\theta+a,y+b,\eta)\) with \(|a_k|_{\mathcal W,k,\sigma},|b_k|_{\mathcal W,k,\sigma}\le c_\star\delta\) for all \(k\). Then for all \(\mu=(l,m,\alpha)\) and \(j\)

\[ [e_\mu\circ\mathsf T]_{\mathcal W,\sigma}\le\mathcal W(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (\mu\ne0),\qquad|e_\mu\circ\mathsf T|_{\mathcal W,j,\sigma}\le\mathcal W_j(\mu)e^{s(\sigma+\delta/4)|\mu|}. \tag{7.2}\]

* *([A], Lemma 2.)* If \(0<\delta\le1\), \(\sigma\ge0\) and \(\sup_k\langle F\rangle^{\mathsf I}_{\mathcal W,k,\sigma+\delta}\le c_\star\delta^2\), then for \(|t|\le1\) the flow \(\varphi_F^t=(\theta+a(t),y+b(t),\eta)\) of the equations \(\dot\theta_k=\mathsf I_k^{-1}\partial_{y_k}F\), \(\dot y_k=-\mathsf I_k^{-1}\partial_{\theta_k}F\) is defined on \(D_\sigma\), with values in \(D_{\sigma+\delta}\), and

\[ |a_k|_{\mathcal W,k,\sigma},|b_k|_{\mathcal W,k,\sigma}\le C_\star\delta^{-1}\langle F\rangle^{\mathsf I}_{\mathcal W,k,\sigma+\delta},\quad[G\circ\varphi_F^t]_{\mathcal W,\sigma}\le[G]_{\mathcal W,\sigma+\delta},\quad|f\circ\varphi_F^t|_{\mathcal W,j,\sigma}\le|f|_{\mathcal W,j,\sigma+\delta}. \tag{7.3}\]

If \(F\) is real, \(\varphi_F^t\) maps real points to real points.

*Two weights.* From now on let \(\mathcal W\) be the weight generated by \(\mathsf p_j=I_j^{-s}\) and \(\mathsf q_j=g_{0,j}^2\), and let \(\mathcal W^\flat\) be the weight generated by \(I_j^{-s/2}\) and \(1\), so that \(\mathcal W_k^\flat(\mathsf A)=\max_{j\in\mathsf A\cup\{k\}}(I_k/I_j)^{s/2}\le\mathcal W_k(\mathsf A)\).

*Functions of logarithmic range.* Let \(F\in\mathcal F_\ell\) and \(\mathsf n_{k,\sigma}(F)\prec X_k\). As \(I_j\), \(g_{0,j}\) are, up to common factors, powers of \(a_j\), (R1) shows \(\mathcal W_k(\lambda)\prec1\) if \(\lambda\ni k\), \(F_\lambda\ne0\). By (4.1) \(I_j^{-s}g_{0,j}^2\le a_j^{-\frac1{10}n_*-2n_*}\); so \(\mathcal W(\lambda)\le a_k^{-3n_*}\) for small \(A\) and these \(\lambda,k\). Hence

\[ \langle F\rangle^{\mathsf I}_{\mathcal W,k,\sigma}\prec(X_k/\mathsf I_k)^s,\qquad[F]_{\mathcal W,\sigma}\le\sum_{k\in\Lambda}a_k^{-3n_*}\,\mathsf n_{k,\sigma}(F)^s . \tag{7.4}\]

### 7.2 Polar coordinates and the flow of \(F_B\)

Let

\[ u_j=(\xi_j+\hat I_jy_j)^{1/2}e^{-\mathrm i\theta_j}\qquad(j\in\Lambda), \tag{7.5}\]

with \(\xi_j=\xi_j^0-\tau_j\eta_j/G_j\). So \(\mathcal J_j=\xi_j+\hat I_jy_j\). In the coordinates \((\theta,y)\), for fixed \(\eta\), the equations \(\mathrm i\dot u_j=\partial H/\partial\bar u_j\) are \(\dot\theta_k=\hat I_k^{-1}\partial_{y_k}H\), \(\dot y_k=-\hat I_k^{-1}\partial_{\theta_k}H\), and the bracket (4.9) is \(\{\cdot,\cdot\}_{\hat I}\). The given point is \((\theta^0,0)\).

**Lemma 11.** *Let \(A\) be small. (a) If \(G\in\mathcal P_{n,\ell}\) and \(G\prec1\), then \(G\), as a function of \((\theta,y,\eta)\), belongs to \(\mathcal F_{10\ell+n}\), and \(\mathsf n_{k,2}(G)\prec a_k^{n/2}\).*

*(b) \([P^>]_{\mathcal W,2}\le A^{20}\) and \([T_2]_{\mathcal W,2}\le A^{20}\).*

*Proof.* (a) \(u_j=(\xi_j^0)^{1/2}(1+X_j)^{1/2}e^{-\mathrm i\theta_j}\) with \(X_j=-\frac{\tau_j}{G_j\xi_j^0}\eta_j+\frac{\hat I_j}{\xi_j^0}y_j\). By (6.5) \(\hat I_j/\xi_j^0\le2^{-15}\) and \(|\tau_j/(G_j\xi_j^0)|\le2a_j^{1/4}\). The sum of the \(s\)-th powers of the two coefficients, multiplied by \(e^{2s}\), is at most \(2^{-3/2}e^{1/5}+CA^{1/40}<\frac12\). Hence the binomial series of \((1+X_j)^{n/2}\) has a sum of the \(s\)-th powers of its coefficients, weighted with \(e^{2s|\cdot|}\), of at most \(\sum_{i\ge0}|\binom{n/2}i|^s2^{-i}\le C\). By (6.4) and (6.5) \(h_x\) is a polynomial of degree \(1\) in the \(\eta_i\) with \(\{i,x\}\in\mathcal R_1\), and the sum of the \(s\)-th powers of its coefficients, weighted in the same way, is \(\prec a_x^{(1+\kappa)s}\). So a monomial \(u^{\mathbf a}\bar u^{\mathbf a'}h^{\mathbf c}\) of degree \(n\) with the support \(\mathsf A\in\mathcal R_\ell\) becomes the product of \(\prod_j(\xi_j^0)^{(\mathbf a_j+\mathbf a_j')/2}\), of \(e^{-\mathrm i(\mathbf a-\mathbf a')\cdot\theta}\), and of at most \(n\) such series. Its quasi-norm is \(\prec a_i^{n/2}\) for \(i\in\mathsf A\), and by (R2) all resulting monomials have supports in one set of \(\mathcal R_{10\ell}\) which contains \(\mathsf A\). By (R3) the number of the \(\mathsf A\) for which this set contains a given \(k\) is \(\prec1\).

(b) Let \(\mathsf A\) be the support of a monomial of \(P^>\) and \(R=\operatorname{diam}\mathsf A\). There is \(k\in\mathsf A\) with \(R>\varrho_k\), and \(a_j^{-1}\le Ce^{\rho_0R}a_k^{-1}\) for \(j\in\mathsf A\) by (4.3). The supports of the monomials in \((\theta,y,\eta)\) which come from it consist of elements of \(\mathsf A\) and, if \(\mathsf A\) contains a site \(x\) of the variable \(h_x\), of one element \(i\) with \(\{i,x\}\in\mathcal R_1\), for which \(a_i^{-1}\le Ca_x^{-1-\beta}\le Ce^{2\rho_0R}a_k^{-1-\beta}\) by (R1) and (4.3). As \(\mathcal W(\mathsf A')\le C\max_{\mathsf A'}a_j^{-2.1n_*}\), all these supports have a weight \(\mathcal W\le Ce^{6\rho_0R}a_k^{-3n_*}\). By (5.3) the \(s\)-th power of the coefficient is at most \(Ce^{\rho_0R}a_k^{-4s\beta}e^{-\gamma_0R/20}\), and \(e^{-\gamma_0R/20}\le e^{-\gamma_0R/40}a_k^{\gamma_0C_0/40}\). The number of the monomials with given \(k\) and \(R\) is at most \(C(1+R)^{4d}\), and the series of the monomial has been estimated in (a) (the prefactors are at most \(1\)). So by (4.8), and since \(\rho_0\le10^{-5}\gamma_0\),

\[ [P^>]_{\mathcal W,2}\le C\sum_k\sum_R(1+R)^{4d}e^{7\rho_0R-\gamma_0R/40}a_k^{\gamma_0C_0/40-3n_*-4s\beta}\le C\sum_ka_k^{23+2d}\le CA^{23}\le A^{20}. \]

By Lemma 7 and (a) \(\mathsf n_{k,2}(T_2)\prec a_k^{K_1+2}\), as the degrees are at least \(2K_1+4\). So by (7.4), (5.7) and (4.5) \([T_2]_{\mathcal W,2}\le\sum_ka_k^{-3n_*+\frac1{10}K_1}\le\sum_ka_k^{23+2d}\le A^{20}\). ∎

By Lemmas 7 and 11(a) \(\mathsf n_{k,2}(F_B)\prec a_k^2\), so by (7.4) \(\langle F_B\rangle^{\hat I}_{\mathcal W,k,2}\prec a_k^{s(1-\kappa)}\). For small \(A\) (7.3) can be used with \(\mathsf I=\hat I\), \(\sigma=\frac{15}8\), \(\delta=\frac18\). So \(\varphi_{F_B}^t=(\theta+a^B(t),y+b^B(t),\eta)\), \(|t|\le1\), is defined on \(D_{15/8}\), and

\[ |a_k^B(t)|_{\mathcal W,k,\frac{15}8},\ |b_k^B(t)|_{\mathcal W,k,\frac{15}8}\prec a_k^{s(1-\kappa)} . \tag{7.6}\]

By (5.9) at the real points, and since both sides are analytic, we have on \(D_{15/8}\)

\[ H^{(N)}\circ\varphi_{F_B}^1=N_\lambda+Z_4+T_1+T_3,\qquad T_3=\int_0^1\frac{(1-t)^{K_1}}{K_1!}T_2\circ\varphi_{F_B}^tdt+P^>\circ\varphi_{F_B}^1,\qquad[T_3]_{\mathcal W,\frac{15}8}\le2A^{20}. \tag{7.7}\]

### 7.3 The new coordinates

We introduce new coordinates \((\theta,y)\) in place of \((\theta,\hat y)\), where \(\hat y\) denotes from now on the variable \(y\) of (7.5), by

\[ \Psi:(\theta,y,\eta)\mapsto(\theta,\hat y,\eta),\qquad\hat y_j=\hat I_j^{-1}\bigl(\xi_j'(\eta)-\xi_j(\eta)+I_jy_j\bigr),\qquad\text{so that}\quad\mathcal J_j\circ\Psi=\xi_j'(\eta)+I_jy_j . \tag{7.8}\]

For fixed \(\eta\) we have \(\hat I_jd\hat y_j=I_jdy_j\), so \(\Psi\) maps the form \(\sum I_jdy_j\wedge d\theta_j\) to \(\sum\hat I_jd\hat y_j\wedge d\theta_j\). So in the coordinates \((\theta,y)\) the equations of a Hamiltonian \(H\) are

\[ \dot\theta_k=I_k^{-1}\partial_{y_k}H,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}H\qquad(k\in\Lambda). \tag{7.9}\]

By Lemma 9(b) \(\hat y_j=\hat b_j(y,\eta)\) with

\[ \sum_\lambda|\hat b_{j,\lambda}|^s\mathcal W_j(\lambda)e^{2s|\lambda|}\prec a_j^{s(1-\kappa)}+a_j^{s(n_*-1-2\kappa)}\prec a_j^{\frac5{16}s},\quad\text{so}\quad|\hat b_j|_{\mathcal W,j,2}\le1\text{ for small }A . \tag{7.10}\]

**Lemma 12.** *Let \(A\) be small. Up to a function of \(\eta\)*

\[ H^{(N)}\circ\varphi_{F_B}^1\circ\Psi=N_0+P_*+T_4,\qquad N_0=\sum_{j\in\Lambda}\omega_j^B(\eta)I_jy_j, \]

*where \(P_*\in\mathcal F_{\ell_2}\) with \(\ell_2\) depending only on \(d\), and*

\[ \mathsf n_{k,\frac{15}8}(P_*)\prec\nu_kI_k\,a_k^{2\kappa},\qquad[T_4]_{\mathcal W,\frac{15}8}\le2A^{20}. \]

*Proof.* \(T_4=T_3\circ\Psi\). For \(\mu=(l,m,\alpha)\) we have \(e_\mu\circ\Psi=e^{\mathrm il\cdot\theta}\eta^\alpha\prod_j\hat b_j^{m_j}\). Expand the factors into monomials. By (7.1), used once for every factor, the weight \(\mathcal W\) of a resulting monomial is at most \(\mathcal W(\mu)\) times the product of the weights \(\mathcal W_j\) of the monomials of the factors \(\hat b_j\), \(j\in\operatorname{supp}\mu\). So by (7.10) \([e_\mu\circ\Psi]_{\mathcal W,\sigma}\le\mathcal W(\mu)e^{s\sigma|\mu|}\) for \(\sigma\le2\), and \([T_4]_{\mathcal W,\frac{15}8}\le[T_3]_{\mathcal W,\frac{15}8}\).

By (5.6), (6.6) and (7.8)

\[ (N_\lambda+Z_4)\circ\Psi=\sum_j\bigl(\lambda_j+(S^\le h)_j\bigr)(\xi_j'+I_jy_j)+\frac12\sum_{i,j}B^\le_{ij}(\xi_i'+I_iy_i)(\xi_j'+I_jy_j) \]

is, up to a function of \(\eta\), equal to \(N_0+\frac12\sum_{i,j}B_{ij}^\le I_iI_jy_iy_j\). Let \(P_*=\frac12\sum_{i,j}B_{ij}^\le I_iI_jy_iy_j+T_1\circ\Psi\).

*The first part* has \(\mathsf n_{k,2}(\cdot)\prec I_k^2=\nu_kI_ka_k^{2\kappa}\) by (5.5), (R1), (R3) and (4.2).

*The second part.* By Lemmas 7 and 11(a) \(\mathsf n_{k,2}(T_1)\prec a_k^3\le a_k^{2n_*}=\nu_kI_ka_k^{4\kappa}\), see (4.2). \(e_\mu\circ\Psi\) consists of monomials whose support is contained in the union of \(\operatorname{supp}\mu\) and of sets \(\mathsf A_j\), \(j\in\operatorname{supp}\mu\), with \(\mathsf A_j\cup\{j\}\in\mathcal R_{\ell_1}\) (Lemma 9(b)). By (R2) \(T_1\circ\Psi\in\mathcal F_\ell\) for some \(\ell\). If the support of such a monomial contains \(k\), then \(k\in\mathsf A_j\cup\{j\}\) for some \(j\in\operatorname{supp}\mu\). The number of these \(j\) is \(\prec1\), and by (7.10) \(\sum_\lambda|(e_\mu\circ\Psi)_\lambda|^se^{s\sigma|\lambda|}\le e^{s\sigma|\mu|}\). So \(\mathsf n_{k,2}(T_1\circ\Psi)^s\le\sum_j\mathsf n_{j,2}(T_1)^s\), the sum over these \(j\), and with (R1) \(\mathsf n_{k,2}(T_1\circ\Psi)\prec\nu_kI_ka_k^{4\kappa}\). ∎

*The given point in the new coordinates.* Let \((\theta^1(\eta),\hat y^1(\eta))\) be the coordinates (7.5) of \(\varphi_{F_B}^{-1}(u^0(\eta))\). By (7.6) with \(t=-1\), at the point \((\theta^0,0)\), \(|\theta_k^1-\theta_k^0|_{\mathcal W,k,\frac{15}8}\prec a_k^{s(1-\kappa)}\). By Taylor's formula, as in (5.8),

\[ \mathcal J_j\circ\varphi_{F_B}^{-1}=\sum_{n=0}^{K_1}\frac{(-1)^n}{n!}\mathrm{ad}_{F_B}^n\mathcal J_j+(-1)^{K_1+1}\int_0^1\frac{(1-t)^{K_1}}{K_1!}(\mathrm{ad}_{F_B}^{K_1+1}\mathcal J_j)\circ\varphi_{F_B}^{-t}\,dt . \]

At the given point the finite sum is \(\xi'_j(\eta)\) by (6.6). By the proof of Lemma 9, and by Lemma 11(a), \(|\mathrm{ad}_{F_B}^{K_1+1}\mathcal J_j|_{\mathcal W,j,2}\prec a_j^{s(K_1+2)}\), and \(K_1\ge n_*+2\). So \(\xi_j+\hat I_j\hat y_j^1=\xi_j'+I_jy_j^1\) with

\[ |y_j^1|_{\mathcal W,j,\frac{15}8}\prec a_j^{3s},\qquad|\theta_j^1-\theta_j^0|_{\mathcal W,j,\frac{15}8}\prec a_j^{s(1-\kappa)} . \tag{7.11}\]

By (7.8) this means \(\varphi_{F_B}^{-1}(u^0(\eta))=\Psi(\theta^1(\eta),y^1(\eta),\eta)\). So \((\theta^1,y^1)\) are the coordinates of the given point after the first normal form, and \(y^1\) is very small: the origin of the new coordinates has been placed at the (approximate) actions \(\xi'\) of the given point.

## 8. The second normal form

The Hamiltonian \(N_0+P_*\) of Lemma 12 has a coupling which is smaller than the divisors \(\nu\) by the factor \(a^{2\kappa}\), in the unit \(I\). A normal form of finite order makes the terms which depend on the angles as small as we like. The bracket is \(\{\cdot,\cdot\}_I\), \(\mathrm{ad}_FG=\{G,F\}_I\), and \(\varphi_F^t\) is the flow of (7.9). Let \(K_2\) be the smallest integer with

\[ \tfrac15(K_2+1)\kappa\ge3n_*+23+2d . \tag{8.1}\]

**Lemma 13.** *There is \(L\in\mathbb N\), depending only on \(d\), such that, if Lemma 10 is used with this \(L\), the following is true for small \(A\) and every admissible triple. There are real \(F,Z,T',T''\in\mathcal F_L\) such that \(Z\) contains only monomials with \(l=0\),*

\[ \mathsf n_{k,\frac32}(F)\prec I_ka_k^{2\kappa},\qquad\mathsf n_{k,\frac32}(Z)\prec\nu_kI_ka_k^{2\kappa},\qquad\mathsf n_{k,\frac32}(T'),\ \mathsf n_{k,\frac32}(T'')\prec\nu_kI_ka_k^{2(K_2+1)\kappa}, \]

*and, wherever \(\varphi_F^t\), \(0\le t\le1\), is defined,*

\[ (N_0+P_*)\circ\varphi_F^1=N_0+Z+T'+\int_0^1\frac{(1-t)^{K_2}}{K_2!}\,T''\circ\varphi_F^t\,dt. \tag{8.2}\]

*Proof.* *The homological equation.* Let \(\ell\le L\), and let \(Y\in\mathcal F_\ell\) contain only monomials with \(l\ne0\), \(\mathsf n_{k,\sigma}(Y)\prec X_k\), where \(X_k\) is a power of \(a_k\), and \(\sigma\le2\). We claim that

\[ F=\sum_\lambda\frac{Y_\lambda e_\lambda}{\mathrm il\cdot\omega^B(\eta)}\quad(\lambda=(l,m,\alpha))\qquad\text{belongs to }\mathcal F_{\ell'},\qquad\mathsf n_{k,\sigma}(F)\prec\nu_k^{-1}X_k, \tag{8.3}\]

with \(\ell'=10\max(\ell,\ell_1)\). By Lemma 9(b) \(l\cdot\omega^B(\eta)=l\cdot\omega^B(0)+\mathsf r_l(\eta)\), where \(\mathsf r_l\) is a series in \(\eta\) without constant term with \(\mathsf n(\mathsf r_l)\prec\tau_j=\nu_ja_j^\kappa\) for every \(j\in\operatorname{supp}l\). In particular \(|\mathsf r_l(\eta)|\le\frac14\nu(l)\) for \(\eta\in[-1,1]^\Lambda\) and small \(A\). As the triple is admissible and \(|l|\le\ell\le L\), \(\operatorname{supp}l\in\mathcal R_L\), \(|l\cdot\omega^B(\eta^1)|\ge2\nu(l)\). So \(|l\cdot\omega^B(0)|\ge\nu(l)\), and \(l\cdot\omega^B(\eta)=l\cdot\omega^B(0)(1+X)\) with \(\mathsf n(X)^s\le\frac12\) for small \(A\). We expand \(1/(1+X)\) into a geometric series. The monomials \(\eta^{\alpha'}\) which occur have supports in unions of sets \(\mathsf A_i\) with \(\mathsf A_i\cup\{j\}\in\mathcal R_{\ell_1}\) for some \(j\in\operatorname{supp}l\), and \(\mathsf n(1/(l\cdot\omega^B))\le C\nu(l)^{-1}\). By (R2) \(F\in\mathcal F_{\ell'}\). If the support of a resulting monomial contains \(k\), then \(k\in\operatorname{supp}\lambda\), or \(k\in\mathsf A_i\) for some \(j\in\operatorname{supp}l\subset\operatorname{supp}\lambda\); in both cases \(\lambda\ni j\) for some \(j\) in a set of \(\prec1\) sites at a logarithmic distance from \(k\). With \(\nu(l)^{-1}\prec\nu_k^{-1}\) and (R1) we obtain (8.3).

\(F\) is real if \(Y\) is real, and \(\{N_0,F\}_I=-\sum_j\omega_j^B(\eta)\partial_{\theta_j}F=-Y\).

*The recursion.* For \(q=1,\dots,K_2\) let

\[ Y^{(q)}=\sum_{n\ge2}\frac1{n!}\sum_{q_1+\dots+q_n=q}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}N_0+\sum_{n\ge0}\frac1{n!}\sum_{q_1+\dots+q_n=q-1}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}P_*, \]

\(q_i\ge1\) (finite sums in which only \(F^{(q')}\) with \(q'<q\) occur; \(Y^{(1)}=P_*\)). \(Z^{(q)}\) is the part of \(Y^{(q)}\) with \(l=0\), and \(F^{(q)}\) is given by (8.3) for \(Y=Y^{(q)}-Z^{(q)}\). So \(\mathrm{ad}_{F^{(q)}}N_0=\{N_0,F^{(q)}\}_I=Z^{(q)}-Y^{(q)}\).

*Claim: there are \(\ell^{(q)}\), depending only on \(q\) and \(d\), and \(\sigma^{(q)}\in[\frac{13}8,\frac{15}8]\) such that \(Y^{(q)},Z^{(q)},F^{(q)}\in\mathcal F_{\ell^{(q)}}\), \(\mathsf n_{k,\sigma^{(q)}}(Y^{(q)})\prec\nu_kI_ka_k^{2q\kappa}\), \(\mathsf n_{k,\sigma^{(q)}}(F^{(q)})\prec I_ka_k^{2q\kappa}\).* For \(q=1\) this is Lemma 12 and (8.3). Let it be true for smaller indices. In the first sum the innermost term is \(Z^{(q_n)}-Y^{(q_n)}\), of the size \(\nu_kI_ka_k^{2q_n\kappa}\). By Lemma 6 (with \(\mathsf I=I\)) every further operator \(\mathrm{ad}_{F^{(q_i)}}\) multiplies the size by \(I_k^{-1}\cdot I_ka_k^{2q_i\kappa}=a_k^{2q_i\kappa}\). So all terms have the size \(\nu_kI_ka_k^{2q\kappa}\). In the second sum we start with \(P_*\), of the size \(\nu_kI_ka_k^{2\kappa}\), and obtain the same. The number of the brackets is bounded in terms of \(K_2\), so the losses in \(\sigma\) can be fixed in advance.

Let \(F=\sum_{q\le K_2}F^{(q)}\), \(Z=\sum_{q\le K_2}Z^{(q)}\). Apply Taylor's formula (5.8) (with \(K_2\) in place of \(K_1\)) to \(G=N_0+P_*\), and put \(T''=\mathrm{ad}_F^{K_2+1}(N_0+P_*)\). In the finite sum insert \(F=\sum F^{(q)}\), and call \(q_1+\dots+q_n\), respectively \(q_1+\dots+q_n+1\), the order of \(\frac1{n!}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}N_0\), respectively of the same expression with \(P_*\). The term of order \(0\) is \(N_0\). For \(1\le q\le K_2\) all terms of order \(q\) occur (they have \(n\le q\)), and their sum is \(Y^{(q)}+\mathrm{ad}_{F^{(q)}}N_0=Z^{(q)}\). Let \(T'\) be the sum of the remaining terms, which have orders \(q>K_2\). There are finitely many, and a term of order \(q\) has the size \(\nu_kI_ka_k^{2q\kappa}\). In \(T''\) all orders are at least \(K_2+1\). All ranges which occur are bounded by a number \(L\) which depends only on \(K_2,\ell_1,\ell_2\), and these numbers were defined without reference to \(L\). ∎

By (7.4) and Lemma 13 \(\langle F\rangle^I_{\mathcal W,k,\frac32}\prec a_k^{2\kappa s}\). So for small \(A\) (7.3) can be applied with \(\mathsf I=I\), \(\sigma=\frac{11}8\), \(\delta=\frac18\). We write \(\varphi_F^{\pm1}=(\theta+a^\pm,y+b^\pm,\eta)\); then

\[ |a_k^\pm|_{\mathcal W,k,\frac{11}8},\ |b_k^\pm|_{\mathcal W,k,\frac{11}8}\prec a_k^{2\kappa s}. \tag{8.4}\]

Together with Lemma 12 we obtain, up to a function of \(\eta\),

\[ H^{(N)}\circ\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1=N_0+Z+T_5,\qquad T_5=T'+\int_0^1\frac{(1-t)^{K_2}}{K_2!}T''\circ\varphi_F^tdt+T_4\circ\varphi_F^1, \]

and by (7.3), (7.4), (8.1) and Lemmas 12, 13 (the factor \((\nu_kI_k)^s\) absorbs the losses in \(\prec\) and the factor \(2\) for the two terms \(T',T''\))

\[ [T_5]_{\mathcal W,\frac{11}8}\le[T']_{\mathcal W,\frac32}+[T'']_{\mathcal W,\frac32}+[T_4]_{\mathcal W,\frac32}\le\sum_ka_k^{-3n_*+\frac15(K_2+1)\kappa}+2A^{20}\le3A^{20}. \tag{8.5}\]

## 9. The torus through the given point in finite volume

### 9.1 The theorem on tori through a given point

*From series in \(\eta\) to functions of \(v\).* For \(f\in C^1(\mathsf B)\) let \(\|f\|_0=\sup_{\mathsf B}|f|+2^{-m_0}\sum_i\sup_{\mathsf B}|\partial_{v_i}f|\). Let \(f=\sum_\alpha f_\alpha\eta^\alpha\) with \(v_i=v_i^0+\tau_i\eta_i\). Then \(\partial_{v_i}=\tau_i^{-1}\partial_{\eta_i}=2^{m_0}g_{0,i}\partial_{\eta_i}\). With \(g_0(\alpha)=\max_{\operatorname{supp}\alpha}g_{0,i}\), \(g_0(0)=1\), it follows that

\[ \|f\|_0\le\sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha),\qquad\sum_i\sup_{\mathsf B}|\partial_{v_i}f|\le2^{m_0}\sum_\alpha|f_\alpha||\alpha|g_0(\alpha). \tag{9.1}\]

We have \(g_0(\alpha)\le g_{0,k}\mathcal W_k(\alpha)^{1/2}\) for every \(k\). Hence, by \(1+n\le4e^{n/4}\),

\[ \sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha)\le4g_{0,k}\bigl(|f|_{\mathcal W,k,\frac14}\bigr)^{1/s}\qquad(k\in\Lambda). \tag{9.2}\]

We quote Theorem 3 of [D] in the case \(p_j=1\) (the numbers \(p_j\) there are weights which are needed only for partial differential equations). Let \(g_0(l)=\max_{\operatorname{supp}l}g_{0,j}\) for \(l\ne0\) and \(g_0(0)=1\), and for a series \(F=\sum_{l,m}F_{l,m}(v)e^{\mathrm il\cdot\theta}y^m\) with coefficients in \(C^1(\mathsf B)\)

\[ [\![F]\!]=\sum_lg_0(l)\sup_{k\in\Lambda}\ \sum_{m:(l,m)\ni k}I_k^{-s}\mathcal W_k^\flat(l,m)\,\|F_{l,m}\|_0^s\,e^{s|(l,m)|}. \]

(This is \([\![F]\!]_{0,1}\) in [D], (2.2). \(\mathcal W^\flat_k\) is the weight \(W_k\) of [D], and \(\|\cdot\|_0\) is the norm \(\|\cdot\|_0\) of [D].)

**Theorem D** ([D], Theorem 3). *There is an absolute constant \(m_*\) with the following property. Let \(\Lambda\) be finite, \(I_j>0\), \(m_0\in\mathbb N\), \(m_0\ge m_*\), \(0<\tau_j\le2^{-m_0}\), \(v^0\in\mathbb R^\Lambda\), \(g_{0,j}=2^{-m_0}/\tau_j\), \(\mathsf B=\prod_{j\in\Lambda}[v_j^0-\tau_j,v_j^0+\tau_j]\). Let*

\[ H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(v)I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}(v)=\mathsf e_j+v_j+\zeta_j(v),\quad\mathsf e_j\in\mathbb R, \]

*be a real series in \((\theta,y)\) with coefficients in \(C^1(\mathsf B)\), \(R_0\) of degree \(\le1\) in \(y\) and without constant term, \(Q_0\) with monomials of degree \(\ge2\) in \(y\) only, let \(\theta^*:\mathsf B\to\mathbb R^\Lambda\) be \(C^1\), and assume*

* *(H1) \(\sum_i\sup_{\mathsf B}|\partial_{v_i}\zeta_j|\le\frac14\) for all \(j\);*
* *(H2) \([\![R_0]\!]\le2^{-m_0/2}\);*
* *(H3) \([\![Q_0]\!]\le2^{-0.4m_0}\);*
* *(H4) \(\tau_j\sum_i\sup_{\mathsf B}|\partial_{v_i}\theta^*_j|\le\frac1{16}\) for all \(j\).*

*Then there is a Borel set \(\mathbf G\subset\mathsf B\), whose complement in \(\mathsf B\) has at most the probability \(2^{-0.07m_0}\) with respect to the uniform distribution on \(\mathsf B\), and for \(v\in\mathbf G\) there are \(\omega,z^*,\mathsf x^*\in\mathbb R^\Lambda\) and real analytic maps \(\mathsf a,\mathsf b:\mathbb T^\Lambda\to\mathbb R^\Lambda\), such that with \(\mathbf K(\theta)=(\theta+\mathsf a(\theta),z^*+\mathsf b(\theta))\):*

*(a) for every \(\theta\in\mathbb T^\Lambda\) the function \(t\mapsto\mathbf K(\theta+t\omega)\) is a solution of the equations (7.9) of \(H_0\) at the parameter value \(v\);*

*(b) \(\mathbf K(\mathsf x^*)=(\theta^*(v),0)\);*

*(c) \(\sum_l\mathcal W_k^\flat(l)|\mathsf a_{k,l}|^se^{s|l|/2}\le2^{-0.2m_0}\), \(\sum_l\mathcal W_k^\flat(l)|\mathsf b_{k,l}|^se^{s|l|/2}\le2^{-0.2m_0}\) and \(|z^*_k|\le2^{-2.6m_0}\) for all \(k\);*

*(d) \(|\omega_j-\omega_j^{(0)}(v)|\le3\cdot2^{-5m_0}\) for all \(j\), and \(\omega\) is a Borel function of \(v\in\mathbf G\). There are integers \(m_0<m_1<m_2<\dots\), which depend only on \(m_0\), such that for the uniform distribution on \(\mathsf B\) the set \(\{v\in\mathbf G:|l\cdot\omega(v)|\le2^{-2m_n}\}\) has at most the probability \(8\cdot2^{-m_n}\), if \(l\in\mathbb Z^\Lambda\setminus\{0\}\) and \(n\ge0\) satisfy \(|l|\le2^{m_n}\) and \(2^{-m_n}\le\min_{\operatorname{supp}l}\tau_j\).*

(In [D] the supremum over \(k\) in (c) stands inside the sum over \(l\); so (c) is a consequence of the statement there. The estimate of \(\mathsf x^*-\theta^*\) and part (e) of that theorem are not needed here.)

### 9.2 Verification of the hypotheses

Let \((\mathsf B,g,\theta^0)\) be an admissible triple, and let \(F,Z,T_5\) be as in Section 8. Let

\[ (\theta^*(\eta),y^*(\eta))=\varphi_F^{-1}(\theta^1(\eta),y^1(\eta),\eta),\qquad\mathsf S(\theta,y,\eta)=(\theta,y+y^*(\eta),\eta). \]

These are the coordinates of the given point after both normal forms. By (8.4), (7.11) and (7.2) (for the substitution \((\theta,y)\mapsto(\theta+\theta^1(\eta)-\theta^0,y+y^1(\eta))\) with \(\sigma=\frac54\), \(\delta=\frac12\), and then \(\theta=\theta^0\), \(y=0\))

\[ |\theta_k^*-\theta_k^0|_{\mathcal W,k,\frac54},\ |y_k^*|_{\mathcal W,k,\frac54}\prec a_k^{2\kappa s}. \tag{9.3}\]

Let \(H_0=(N_0+Z+T_5)\circ\mathsf S\), without the monomials in \(\eta\) only. By (7.2) (with \(\sigma=\frac54\), \(\delta=\frac12\)) and (8.5)

\[ [T_5\circ\mathsf S]_{\mathcal W,\frac54}\le[T_5]_{\mathcal W,\frac{11}8}\le3A^{20}. \tag{9.4}\]

\(N_0\circ\mathsf S\) is \(\sum_j\omega_j^B(\eta)I_jy_j\) up to a function of \(\eta\). \(Z\circ\mathsf S=Z(y+y^*(\eta),\eta)\) does not depend on \(\theta\); its part of degree one in \(y\) is \(\sum_j\zeta_j^{(2)}I_jy_j\) with \(\zeta^{(2)}_j(\eta)=I_j^{-1}(\partial_{y_j}Z)(y^*(\eta),\eta)\). By (6.7), and since \(g\) is fixed, \(H_0\) has the form required in Theorem D, with

\[ \mathsf e_j=\lambda_j+(S^\le g)_j,\qquad\omega_j^{(0)}=\mathsf e_j+v_j+\zeta_j,\qquad\zeta_j=r_j+\zeta^{(2)}_j, \]
\[ R_0=(T_5\circ\mathsf S)_{\le1}\text{ (without monomials in }\eta\text{ only)},\qquad Q_0=(Z\circ\mathsf S)_{\ge2}+(T_5\circ\mathsf S)_{\ge2}; \]

the indices denote the parts of degree \(\le1\) and \(\ge2\) in \(y\). We verify the hypotheses for small \(A\). \(0<\tau_j\le2^{-m_0}\) is contained in (4.1), and \(m_0\) is large if \(A\) is small.

*(H1).* For \(r_j\) we use (9.1). Only \(\alpha\ne0\) contribute, and for these \(g_0(\alpha)\prec g_{0,j}\), since \(\operatorname{supp}\alpha\cup\{j\}\in\mathcal R_{\ell_1}\). So by Lemma 9(b) \(\sum_i\sup|\partial_{v_i}r_j|\prec2^{m_0}g_{0,j}\,\mathsf n(r_j-r_j|_{\eta=0})\prec\tau_j^{-1}\tau_ja_j^{1-\kappa}=a_j^{1-\kappa}\). For the second term: differentiation with respect to \(y_j\) multiplies a coefficient by \(m_j\le|\lambda|\) and does not enlarge the support. So (7.2) (with \(\sigma=\delta=1\), and then \(y=0\)) and (7.4) give

\[ |\zeta^{(2)}_j|_{\mathcal W,j,1}\le C\langle Z\rangle^I_{\mathcal W,j,\frac32}\prec(\nu_ja_j^{2\kappa})^s, \tag{9.5}\]

and by (9.1), (9.2) \(\sum_i\sup|\partial_{v_i}\zeta^{(2)}_j|\le4\cdot2^{m_0}g_{0,j}(|\zeta_j^{(2)}|_{\mathcal W,j,1})^{1/s}\prec\tau_j^{-1}\nu_ja_j^{2\kappa}=a_j^\kappa\). For small \(A\) the sum of the two contributions is at most \(\frac14\).

*(H2), (H3).* Let \(G\) be a series in \((\theta,y,\eta)\). By (9.1) \(\|G_{l,m}\|_0^s\le C\sum_\alpha|G_{l,m,\alpha}|^sg_0(\alpha)^se^{s|\alpha|/4}\). For \(k\in\operatorname{supp}(l,m)\) we have \(I_k^{-s}\mathcal W_k^\flat(l,m)=\max_{\operatorname{supp}(l,m)}(I_kI_j)^{-s/2}\le\max_{\operatorname{supp}(l,m)}I_j^{-s}\), and \(g_0(l)g_0(\alpha)^s\le\max_{\operatorname{supp}\lambda}g_{0,j}^2\) for \(\lambda=(l,m,\alpha)\). Hence \([\![G]\!]\le C[G]_{\mathcal W,\frac54}\). With (9.4) this gives \([\![R_0]\!]\le CA^{20}\le A^{\kappa/20}\le2^{-m_0/2}\), and the contribution of \(T_5\circ\mathsf S\) to \([\![Q_0]\!]\) is at most \(CA^{20}\).

\((Z\circ\mathsf S)_{\ge2}\) contains only monomials with \(l=0\). Let \(k\in\operatorname{supp}m\). Since \(\mathsf S\) replaces \(y_j\) by \(y_j+y_j^*(\eta)\), the monomials \(y^m\eta^\alpha\) of \(Z\circ\mathsf S\) come only from monomials \(e_\mu\) of \(Z\) with \(k\in\operatorname{supp}\mu\). As \(\mathcal W_k^\flat(m)g_0(\alpha)^s\le g_{0,k}^s\mathcal W_k(m,\alpha)\), (7.2) (with \(\sigma=\delta=1\)), (7.4) and (4.5) show

\[ [\![(Z\circ\mathsf S)_{\ge2}]\!]\le C\sup_kg_{0,k}^s\langle Z\rangle^I_{\mathcal W,k,\frac32}\le C\sup_k\bigl(2^{-m_0}\tau_k^{-1}\nu_ka_k^{2\kappa-\kappa/2}\bigr)^s=C\sup_k\bigl(2^{-m_0}a_k^{\kappa/2}\bigr)^{1/10}\le CA^{0.06\kappa} \]

by (4.1). As \(2^{-0.4m_0}\ge A^{0.04\kappa}\), (H3) holds for small \(A\).

*(H4).* We have \(\tau_j2^{m_0}=g_{0,j}^{-1}\). By (9.1), (9.2), (9.3) \(\tau_j\sum_i\sup|\partial_{v_i}\theta_j^*|\le g_{0,j}^{-1}\cdot4g_{0,j}\bigl(|\theta_j^*-\theta_j^0|_{\mathcal W,j,\frac14}\bigr)^{1/s}\prec a_j^{2\kappa}\), which is at most \(\frac1{16}\) for small \(A\).

So Theorem D provides a set \(\mathbf G=\mathbf G(\mathsf B,g,\theta^0)\) for every admissible triple.

*Non-resonance.* Let \(m_n\) be the integers of Theorem D(d). For each \(l\in\mathbb Z^J_{\rm fin}\setminus\{0\}\) choose \(n_l\in\mathbb N_0\) such that

\[ |l|\le2^{m_{n_l}},\qquad2^{-m_{n_l}}\le\min_{\operatorname{supp}l}\tau_j,\qquad\sum_l8\cdot2^{-m_{n_l}}\le A, \]

and put \(t_l=2^{-2m_{n_l}}>0\). These choices depend only on \(A\), on \(\mathfrak a\) and on the given quantities, and not on \(N\). Let \(\mathbf G'(\mathsf B,g,\theta^0)\) be the set of the \(v\in\mathbf G(\mathsf B,g,\theta^0)\) with \(|l\cdot\omega(v)|>t_l\) for all \(l\ne0\) with \(\operatorname{supp}l\subset\Lambda\). The probability of its complement for the uniform distribution on \(\mathsf B\) is at most

\[ 2^{-0.07m_0}+A\le3A^{0.007\kappa}. \tag{9.6}\]

### 9.3 The torus in the variables \(u\)

Let \(v\in\mathbf G'(\mathsf B,g,\theta^0)\); all functions are taken at this parameter value, \(h=h(\eta)\), and \(u^0\) is the given point, \(|u_j^0|^2=\xi_j\). Let

\[ K=\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1\circ\mathsf S\circ\mathbf K:\mathbb T^\Lambda\to\mathbb C^\Lambda, \]

where the values of \(\varphi_{F_B}^1\) are read as points of \(\mathbb C^\Lambda\) by (7.5). \(\mathsf S,\varphi_F^1\) preserve the form \(\sum_kI_kdy_k\wedge d\theta_k\), \(\Psi\) maps it to \(\sum\hat I_kd\hat y_k\wedge d\theta_k\), and \(\varphi_{F_B}^1\) preserves the latter. So by Theorem D(a) \(t\mapsto K(\theta+t\omega)\) is a solution of the equations \(\mathrm i\dot u_j=\partial H^{(N)}/\partial\bar u_j\) (with the potential \(V^0+h\)) for every \(\theta\in\mathbb T^\Lambda\), and by Theorem D(b) and the definitions of \(\theta^*,y^*,\theta^1,y^1\)

\[ K(\mathsf x^*)=\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1(\theta^*,y^*)=\varphi_{F_B}^1\circ\Psi(\theta^1,y^1)=u^0. \tag{9.7}\]

*Estimates.* For functions \(f\) of \(\theta\) let \(|f|^\flat_k=\sum_l\mathcal W_k^\flat(l)|f_l|^se^{s|l|/2}\); this is submultiplicative. By Theorem D(c), (9.3) and \(2^{-0.2m_0}\le2A^{\kappa/50}\) we have \(|\mathsf a_k|^\flat_k\), \(|z^*_k+y_k^*+\mathsf b_k|^\flat_k\le CA^{\kappa/50}\). For fixed \(\eta\in[-1,1]^\Lambda\) the quasi-norms of \(a_k^\pm,b_k^\pm,a_k^B,b_k^B\), as functions of \((\theta,y)\), with the weight \(\mathcal W^\flat\) are not larger than those in (8.4), (7.6), because \(\mathcal W_k^\flat\le\mathcal W_k\). We use (7.2) for the weight \(\mathcal W^\flat\), with \(\sigma=\delta=\frac12\), first for \(\varphi_F^1\) and the substitution \((\theta,y)\mapsto(\theta+\mathsf a(\theta),y+z^*+y^*+\mathsf b(\theta))\), at \(y=0\):

\[ \varphi_F^1\circ\mathsf S\circ\mathbf K(\theta)=(\theta+a^{(1)}(\theta),b^{(1)}(\theta)),\qquad|a_k^{(1)}|_k^\flat,\ |b_k^{(1)}|_k^\flat\le CA^{\kappa/50}. \tag{9.8}\]

Then \(\Psi(\theta+a^{(1)},b^{(1)})=(\theta+a^{(1)},b^{(2)})\) with \(b_k^{(2)}=\hat I_k^{-1}(\xi_k'-\xi_k+I_kb_k^{(1)})\), and by Lemma 9(b) \(|b_k^{(2)}|_k^\flat\prec a_k^{s(1-\kappa)}+a_k^{s(n_*-1-2\kappa)}\prec a_k^{10\kappa s}\), as \(n_*-1-2\kappa=\frac5{16}=10\kappa\). Finally, by (7.6), \(\varphi_{F_B}^1(\theta+a^{(1)},b^{(2)})=(\theta+a^{(3)},b^{(3)})\) with

\[ |a_k^{(3)}|_k^\flat\le CA^{\kappa/50},\qquad|b_k^{(3)}|_k^\flat\prec a_k^{10\kappa s}. \]

So \(K_k(\theta)=(\xi_k+\hat I_kb_k^{(3)})^{1/2}e^{-\mathrm i(\theta_k+a_k^{(3)})}=:|u_k^0|e^{-\mathrm i\theta_k}(1+g_k(\theta))\). (The function \(g_k(\theta)\) should not be confused with the number \(g_x\) of (6.2).) As \(\hat I_k\le\xi_k\) by (6.5), the power series of \((1+x)^{1/2}\) and \(e^x\) give, together with \(|b_k^{(3)}(\theta)|\le(|b_k^{(3)}|_k^\flat)^{1/s}\prec a_k^{10\kappa}\) for real \(\theta\), and with \(8\kappa=\frac14\), for small \(A\)

\[ |g_k|_k^\flat\le A^{\kappa/60},\qquad\bigl||K_k(\theta)|^2-|u_k^0|^2\bigr|=\hat I_k|b_k^{(3)}(\theta)|\le a_k^{1/4}|u_k^0|^2\qquad(k\in\Lambda,\ \theta\in\mathbb T^\Lambda). \tag{9.9}\]

*Frequencies.* In the coordinates \((\theta,y)\) of Lemma 12 the solution is \((\theta(t),y(t))=(\theta+t\omega+a^{(1)}(\theta+t\omega),b^{(1)}(\theta+t\omega))\), and \(|y_k(t)|\le1\) by (9.8). So \(\omega_k\) is the mean value of \(\dot\theta_k\), and by (7.9) and Lemma 12

\[ \dot\theta_k-\omega_k^B=I_k^{-1}\partial_{y_k}P_*+I_k^{-1}\partial_{y_k}T_4 . \]

At real points with \(|y_j|\le1\) the first term is bounded by \(CI_k^{-1}\mathsf n_{k,\frac{15}8}(P_*)\prec\nu_ka_k^{2\kappa}=a_k^{n_*-\kappa}\). For the second one we use that \(\mathcal W(\lambda)\ge I_k^{-s}g_{0,k}^2\) for \(\lambda\ni k\), so that \(\sum_{\lambda\ni k}|T_{4,\lambda}|^se^{\frac{15}8s|\lambda|}\le2A^{20}I_k^sg_{0,k}^{-2}\) and

\[ I_k^{-1}|\partial_{y_k}T_4|\le C\bigl(2A^{20}g_{0,k}^{-2}\bigr)^{1/s}=C'A^{200}(2^{m_0}\tau_k)^{20}\le\tau_k . \]

As \(\tau_k=a_k^{21/16}\), we obtain \(|\omega_k-\omega_k^B|\prec a_k^{21/16}\). By (6.6) and Lemma 9 \(|\omega_k^B-\lambda_k-(S^\le h)_k-\sum_mB_{km}^\le|u_m^0|^2|\prec a_k^2\). Finally, if \(\{k,x\}\notin\mathcal R_1\) or \(\{k,m\}\notin\mathcal R_1\), then \(|k-x|>\frac12\varrho_k\), respectively \(|k-m|>\frac12\varrho_k\), by (R4). By (5.5) and (4.3) \(S_{kx}\le a_k^{-2\beta}e^{-2\gamma_0|k-x|}\) and

\[ |B_{km}|\le2b_*\sum_xS_{kx}S_{mx}\le Ca_k^{-2\beta}a_m^{-2\beta}e^{-\gamma_0|k-m|}\le Ca_k^{-4\beta}e^{-\gamma_0|k-m|/2} . \]

So by (4.8) \(\sum_x|S_{kx}-S_{kx}^\le||h_x|\) and \(\sum_m|B_{km}-B_{km}^\le||u_m^0|^2\) are at most \(a_k^2\) for small \(A\). Altogether, for small \(A\),

\[ \Bigl|\omega_k-\lambda_k-(Sh)_k-\sum_{m\in\Lambda}B_{km}|u_m^0|^2\Bigr|\le a_k^{5/4}\qquad(k\in\Lambda). \tag{9.10}\]

## 10. Infinite volume: proof of Theorem 2

### 10.1 The sets of good points

Let \(\Lambda_\infty=J\) and \(H_{V,\infty}=H_V\). For \(l\in\mathbb Z^J_{\rm fin}\) let \(\mathcal W_j^\flat(l)=\max_{i\in\operatorname{supp}l\cup\{j\}}(I_j/I_i)^{s/2}\); for \(\operatorname{supp}l\cup\{j\}\subset\Lambda_N\) this is the number used before. For \(N\in\mathbb N\cup\{\infty\}\) let \(\mathcal A_N\) be the set of all pairs \((V,q)\in[0,W]^{\Lambda_N}\times\mathbb C^{\Lambda_N}\) with \(|q_x|^2\le a_x\) \((x\in\Lambda_N)\), for which there are

* a good potential \(V^0\in[0,W]^{\Lambda_N}\) with \(|V_x-V_x^0|\le a_x^{1+\kappa}\) for all \(x\in\Lambda_N\), and a basis \((\varphi_j)\) with eigenvalues \(\lambda_j\) as in (4.6) for \(V^0\); we write \(h=V-V^0\), \(u_j=\sum_x\varphi_j(x)q_x\), and \(S,B\) are defined by (5.4), with sums over \(\Lambda_N\);
* \(\omega\in\mathbb R^{\Lambda_N}\), \(\mathsf x\in\mathbb T^{\Lambda_N}\) and functions \(g_j(\theta)=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}\) on \(\mathbb T^{\Lambda_N}\) \((j\in\Lambda_N\), \(l\in\mathbb Z^J_{\rm fin}\), \(\operatorname{supp}l\subset\Lambda_N)\);

such that with \(K_j(\theta)=|u_j|e^{-\mathrm i\theta_j}(1+g_j(\theta))\) and \(\mathcal K_x(\theta)=\sum_{j\in\Lambda_N}\varphi_j(x)K_j(\theta)\)

1. \(\sum_l|g_{j,l}|^s\,\mathcal W_j^\flat(l)\,e^{s|l|/2}\le A^{\kappa/60}\) for all \(j\in\Lambda_N\);
2. \(|\omega_j-\lambda_j-(Sh)_j-\sum_{i\in\Lambda_N}B_{ji}|u_i|^2|\le a_j^{5/4}\) for all \(j\in\Lambda_N\);
3. \(|l\cdot\omega|\ge t_l\) for all \(l\ne0\) with \(\operatorname{supp}l\subset\Lambda_N\);
4. \(K(\mathsf x)=u\), \(|u_j|^2\ge\frac12a_j^{1+\kappa}\), and \(\bigl||K_j(\theta)|^2-|u_j|^2\bigr|\le a_j^{1/4}|u_j|^2\) for all \(j\in\Lambda_N\), \(\theta\in\mathbb T^{\Lambda_N}\);
5. for every \(\theta\in\mathbb T^{\Lambda_N}\) the function \(Q(t)=\mathcal K(\theta+t\omega)\) satisfies

\[ Q_x(t)=Q_x(0)-\mathrm i\int_0^t\Bigl(V_xQ_x+\sum_{y\in\Lambda_N}T_{xy}Q_y+b_x|Q_x|^2Q_x\Bigr)(t')\,dt'\qquad(x\in\Lambda_N,\ t\in\mathbb R). \]

*Convergence of the sums.* Let \((\varphi_j)\) be as in (4.6), \(|q_x|^2\le a_x\), \(|h_x|\le1\). As in (6.1) \(|u_j|\le a_j^{1/2-2\beta}\) for small \(A\). The inequalities

\[ |\varphi_j(x)|\le a_j^{-\beta}e^{-\gamma_0|x-j|},\quad|B_{ij}|\le Ca_i^{-2\beta}a_j^{-2\beta}e^{-\gamma_0|i-j|},\quad|K_j(\theta)|\le2|u_j|\le2a_j^{\frac12-2\beta} \tag{10.1}\]

show, with (4.4), that all sums which occur are dominated by convergent series which do not depend on \(N\), \(V\), \(q\), \(\theta\).

**Lemma 14.** *Let \(A\) be small. Let \(N_n\in\mathbb N\) \((n\in\mathbb N)\) and \(N\in\mathbb N\cup\{\infty\}\) be such that either \(N_n=N\) for all \(n\), or \(N=\infty\) and \(N_n\to\infty\).*

*(a) If \(V^{(n)}\in[0,W]^{\Lambda_{N_n}}\) is good and \(V_x^{(n)}\to V_x\) for all \(x\in\Lambda_N\), then \(V\) is good.*

*(b) If \((V^{(n)},q^{(n)})\in\mathcal A_{N_n}\) and \(V^{(n)}_x\to V_x\), \(q_x^{(n)}\to q_x\) for all \(x\in\Lambda_N\), then \((V,q)\in\mathcal A_N\).*

*In particular the set of the good potentials and \(\mathcal A_N\) are compact for \(N<\infty\).*

*Proof.* (a) Let \(\varphi_j^{(n)},\lambda_j^{(n)}\) belong to \(V^{(n)}\). The numbers \(\varphi_j^{(n)}(x)\), \(\lambda_j^{(n)}\) are bounded. By a diagonal argument we may assume, after passing to a subsequence, that \(\varphi_j^{(n)}(x)\to\varphi_j(x)\), \(\lambda_j^{(n)}\to\lambda_j\) for all \(j,x\in\Lambda_N\). The equation \(H_{V^{(n)},N_n}\varphi_j^{(n)}=\lambda_j^{(n)}\varphi_j^{(n)}\) at the point \(x\) contains only finitely many values of \(\varphi_j^{(n)}\); so it holds in the limit. By (4.6) and dominated convergence \(\sum_x\varphi_i(x)\varphi_j(x)=\delta_{ij}\) and \(\sum_x\varphi_j(x)^4\ge a_j^\beta\), and the other inequalities in (4.6) are clear. *Completeness:* for every \(x\) we have \(\sum_{j\in\Lambda_{N_n}}\varphi_j^{(n)}(x)^2=1\), if \(n\) is large, and the terms are bounded by \(a_j^{-2\beta}e^{-2\gamma_0|x-j|}\), which is summable over \(j\in J\). So \(\sum_j\varphi_j(x)^2=1\) for all \(x\in\Lambda_N\), i.e. the unit vectors of \(\ell^2(\Lambda_N)\) belong to the closed span of the orthonormal system \((\varphi_j)\).

(b) Let \(V^{0(n)},\varphi^{(n)},\lambda^{(n)},\omega^{(n)},\mathsf x^{(n)},g^{(n)},K^{(n)}\) belong to \((V^{(n)},q^{(n)})\). By (a) we may assume that \(V^{0(n)}\), \(\varphi^{(n)}\), \(\lambda^{(n)}\) converge to \(V^0\), \(\varphi\), \(\lambda\), where \(V^0\) is good with the basis \(\varphi\). By dominated convergence \(u_j^{(n)}\to u_j\), \((S^{(n)}h^{(n)})_j\to(Sh)_j\), \(B_{ij}^{(n)}\to B_{ij}\), \(\sum_iB_{ji}^{(n)}|u_i^{(n)}|^2\to\sum_iB_{ji}|u_i|^2\). We regard \(g_j^{(n)}\) as functions on \(\mathbb T^{\Lambda_N}\), and put \(g_{j,l}^{(n)}=0\) if \(\operatorname{supp}l\not\subset\Lambda_{N_n}\). By 1. and 2. all coefficients \(g_{j,l}^{(n)}\) and, for fixed \(j\), the numbers \(\omega_j^{(n)}\) are bounded. So we may assume that \(g_{j,l}^{(n)}\to g_{j,l}\), \(\omega_j^{(n)}\to\omega_j\), \(\mathsf x_j^{(n)}\to\mathsf x_j\) in \(\mathbb T\) for all \(j,l\). By Fatou's lemma 1. holds for \(g_{j,l}\), and 2., 3. are clear.

*Uniform convergence.* Let \(j\) and \(X>0\) be given. The set \(\mathcal L_X=\{l:\mathcal W_j^\flat(l)e^{s|l|/4}\le X\}\) is finite, since \(\mathcal W_j^\flat(l)\ge(I_j/I_i)^{s/2}\) for \(i\in\operatorname{supp}l\), and \(I_i\to0\) for \(|i|\to\infty\). By 1. and \(\sum x_l\le(\sum x_l^s)^{1/s}\)

\[ \sum_{l\notin\mathcal L_X}|g_{j,l}^{(n)}|\le\Bigl(\sum_{l\notin\mathcal L_X}|g_{j,l}^{(n)}|^s\Bigr)^{1/s}\le\Bigl(\frac{A^{\kappa/60}}X\Bigr)^{1/s} \]

uniformly in \(n\), and the same is true for \(g_{j,l}\). Hence \(g_j^{(n)}\to g_j:=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}\) uniformly on \(\mathbb T^{\Lambda_N}\), and \(g_j\) is continuous. So \(K_j^{(n)}\to K_j\) uniformly. This gives 4.: \(K_j(\mathsf x)=\lim K_j^{(n)}(\mathsf x^{(n)})=\lim u_j^{(n)}=u_j\), and the estimates pass to the limit.

*The equations.* For \(\theta\in\mathbb T^{\Lambda_N}\)

\[ |g_j^{(n)}(\theta+t\omega^{(n)})-g_j(\theta+t\omega)|\le\sup|g_j^{(n)}-g_j|+|g_j(\theta+t\omega^{(n)})-g_j(\theta+t\omega)|\to0 \]

locally uniformly in \(t\), because the Fourier series of \(g_j\) converges absolutely and \(\omega^{(n)}\to\omega\) componentwise. (If \(N=\infty\), the components of \(\theta\) and \(\omega^{(n)}\) outside of \(\Lambda_{N_n}\) do not occur in \(g^{(n)}\); let these components of \(\omega^{(n)}\) be \(0\).) So \(K_j^{(n)}(\theta+t\omega^{(n)})\to K_j(\theta+t\omega)\) locally uniformly in \(t\), for every \(j\), and by (10.1) and dominated convergence \(\mathcal K_x^{(n)}(\theta+t\omega^{(n)})\to\mathcal K_x(\theta+t\omega)\) locally uniformly in \(t\), for every \(x\). As \(T\) has finite range, the equation in 5. at the point \(x\) contains only finitely many components. So it holds in the limit.

Finally, for \(N<\infty\) both sets are bounded, and closed by (a), (b). ∎

### 10.2 Probability

**Lemma 15.** *There are \(C\ge1\) and \(c>0\) such that for small \(A\) and all \(N\in\mathbb N\), \(N\ge N_0\)*

\[ \mathbb P\bigl(V|_{\Lambda_N}\text{ is good and }(V|_{\Lambda_N},q(0)|_{\Lambda_N})\in\mathcal A_N\bigr)\ge1-CA^c . \]

*Proof.* Let \(\Lambda=\Lambda_N\). If \(V|_\Lambda\) is good, it belongs to a box \(\mathsf Q\) of Section 6.1 which contains a good potential. By (4.7) it is sufficient to show that for every such box, with the good potential \(V^0=V^0(\mathsf Q)\) and with \(\mathcal U,\mathbf P\) as in Section 6.1,

\[ \mathbf P\bigl\{(h,u)\in\mathcal U:\ (V^0+h,Uu)\notin\mathcal A_N\bigr\}\le CA^c . \tag{10.2}\]

Let \(\mathcal U^2\) be the set of the \((h,u)\in\mathcal U\) with \((V^0+h,Uu)\in\mathcal A_N\); it is compact by Lemma 14. If \((\mathsf B,g,\theta^0)\) is admissible and \(v\in\mathbf G'(\mathsf B,g,\theta^0)\), the point with the coordinates \((g,v,\theta^0)\) belongs to \(\mathcal U^2\): this is (6.1), (6.5), (9.9), (9.10), the definition of \(\mathbf G'\), (9.7) and the statement before it. (The equations for \(u\) are those for \(q=Uu\), see (5.1), (5.2).)

For a point of \(\mathcal U^1\) (Lemma 10) with the coordinates \((g,v,\theta^0)\) let \(\mathsf B(v)\) be the box which contains \(v\). Then \((\mathsf B(v),g,\theta^0)\) is admissible. For every admissible triple \(\mathsf B\times\{(g,\theta^0)\}\subset\mathcal U\), and by (9.6) the set of the \(v\in\mathsf B\) for which \((g,v,\theta^0)\) does not belong to \(\mathcal U^2\) has at most the measure \(3A^{0.007\kappa}|\mathsf B|\). \(\mathbf P\) has a constant density \(\rho\) in the coordinates \((g,v,\theta^0)\). So by Fubini's theorem

\[ \mathbf P(\mathcal U^1\setminus\mathcal U^2)\le\sum_{\mathsf B}\int_{\{(g,\theta^0):\,\mathsf B\times\{(g,\theta^0)\}\subset\mathcal U\}}3A^{0.007\kappa}\,|\mathsf B|\,\rho\;dg\,d\theta^0\le3A^{0.007\kappa} \]

(if \((\mathsf B,g,\theta^0)\) is not admissible for some \((g,\theta^0)\) in the domain of integration, then \(\mathsf B\times\{(g,\theta^0)\}\) does not meet \(\mathcal U^1\)). Together with Lemma 10 this proves (10.2). ∎

Let \(\mathcal G\) be the set of all \((V,z)\) for which the event in Lemma 15 takes place for infinitely many \(N\in\mathbb N\), and for which \(|q_x(0)|^2\ge a_x^{3/2}\) for all \(x\in J\). It is a Borel set by Lemma 14. The probability that the event takes place for infinitely many \(N\) is at least the upper limit of the probabilities in Lemma 15, and \(|q_x(0)|^2<a_x^{3/2}\) means \(|z_x|^2<a_x^{1/2}\), which has at most the probability \(2a_x^{1/2}\). So \(\mathbb P(\mathcal G)\ge1-CA^c-\sum_x2a_x^{1/2}\ge1-CA^{c'}\) with some \(c'>0\). *From now on let \((V,z)\in\mathcal G\).* By Lemma 14 \(V\) is good and \((V,q(0))\in\mathcal A_\infty\). Let \(V^0,\varphi_j,\lambda_j,h,u,\omega,\mathsf x,K,\mathcal K\) be as in the definition of \(\mathcal A_\infty\).

### 10.3 The solution, and proof of (a) and (b)

*Continuity.* By (10.1) \(|\mathcal K_x(\theta)|\le\sum_j2a_j^{\frac12-3\beta}e^{-\gamma_0|x-j|}\le Ca_x^{\frac12-3\beta}\) (see (4.4)), and this sequence belongs to \(\ell^2(J)\). The components \(\mathcal K_x\) are continuous on \(\mathbb T^J\) (uniformly convergent series of continuous functions). So \(\mathcal K:\mathbb T^J\to\ell^2(J)\) is continuous. By 5. \(t\mapsto\mathcal K(\theta+t\omega)\) is a solution of (1.1) in \(\ell^2(J)\) for every \(\theta\). By 4. \(\mathcal K(\mathsf x)=\sum_ju_j\varphi_j=q(0)\), since \((\varphi_j)\) is an orthonormal basis. As the solution of (1.1), (1.5) in \(\ell^2(J)\) is unique,

\[ q(t)=\mathcal K(\mathsf x+t\omega)\qquad(t\in\mathbb R). \]

*Injectivity and density.* From 1., \(\mathcal W_j^\flat\ge1\) and \(1/s=10\) we get \(\sum_l|g_{j,l}|e^{|l|/2}\le A^{\kappa/6}\le\frac1{10}\) for small \(A\). Let \(\mathcal K(\theta)=\mathcal K(\theta')\). Then \(K_j(\theta)=\langle\varphi_j,\mathcal K(\theta)\rangle=K_j(\theta')\) for all \(j\), and \(u_j\ne0\). Let \(d_j\in[0,\pi]\) be the distance of \(\theta_j-\theta_j'\) to \(2\pi\mathbb Z\). From \(e^{-\mathrm i(\theta_j-\theta_j')}=(1+g_j(\theta'))/(1+g_j(\theta))\) and \(|l|\le e^{|l|/2}\)

\[ \tfrac2\pi d_j\le|e^{-\mathrm i(\theta_j-\theta'_j)}-1|\le\tfrac{10}9|g_j(\theta)-g_j(\theta')|\le\tfrac{10}9\sum_l|g_{j,l}||l|\,\sup_id_i\le\tfrac19\sup_id_i . \]

So \(\sup_jd_j\le\frac\pi{18}\sup_id_i\), i.e. \(\theta=\theta'\). As \(\mathbb T^J\) is compact, \(\mathcal K\) is a homeomorphism onto its image. By 3. \(l\cdot\omega\ne0\) for \(l\ne0\). So \(\{\mathsf x+t\omega:t\in\mathbb R\}\) is dense in \(\mathbb T^J\) by Kronecker's theorem (applied to finitely many coordinates), and the orbit of \(q\) is dense in \(\mathcal K(\mathbb T^J)\).

*Almost periodicity.* \(\mathcal K\) is uniformly continuous on the compact group \(\mathbb T^J\). So it is a uniform limit of continuous functions of finitely many variables \(\theta_j\), and these are uniform limits of their Fejér means, which are trigonometric polynomials with coefficients in \(\ell^2(J)\). Hence \(q(t)=\mathcal K(\mathsf x+t\omega)\) is a uniform limit of finite sums \(\sum_nx_ne^{\mathrm i\tau_nt}\), \(x_n\in\ell^2(J)\).

*The upper bound in (1.6).* Let \(\theta\in\mathbb T^J\). By 4. \(|K_j(\theta)|\le\sqrt2\,|u_j|\le\sqrt2\sum_y|\varphi_j(y)|a_y^{1/2}\). So

\[ |\mathcal K_x(\theta)|\le\sqrt2\sum_{y\in J}D_{xy}a_y^{1/2},\qquad D_{xy}=\sum_{j\in J}|\varphi_j(x)\varphi_j(y)| . \]

We have \(D_{xy}\le1\) by the inequality of Cauchy and Schwarz and \(\sum_j\varphi_j(x)^2=1\). On the other hand (4.6) and (4.3) give \(D_{xy}\le Ca_x^{-2\beta}e^{-\gamma_0|x-y|/2}\). Let \(R=R_x=\frac8{\gamma_0}\log\frac1{a_x}\). If \(|x-y|>R\), then \(e^{-\gamma_0|x-y|/2}\le a_x^2e^{-\gamma_0|x-y|/4}\). As \(a_y\le1\),

\[ |\mathcal K_x(\theta)|\le\sqrt2\,\Bigl((2R+1)^d\max_{|y-x|\le R}a_y^{1/2}+Ca_x^{2-2\beta}\Bigr)\le(3R)^d\max_{|y-x|\le R}a_y^{1/2} \]

for small \(A\), since \(R\) is then large. This is the first inequality in (1.6). By (4.3) \(\max_{|y-x|\le R}a_y\le Ce^{\rho_0R}a_x=Ca_x^{1-8\rho_0/\gamma_0}\) and \(8\rho_0/\gamma_0\le10^{-4}\). So the second inequality holds for small \(A\).

*The lower bound in (1.6).* Let \(x\in J\), \(r=\frac12R_x=\frac4{\gamma_0}\log\frac1{a_x}\), \(\mathsf J=\{j:|j-x|\le r\}\). If \(|x-j|>r\), then \(e^{-\gamma_0|x-j|}\le a_x^2e^{-\gamma_0|x-j|/2}\). So by (10.1) and (4.4) \(|\sum_{j\notin\mathsf J}\varphi_j(x)u_j|\le a_x^2\). As \(|q_x(0)|\ge a_x^{3/4}\) and \(\sum_j\varphi_j(x)^2=1\),

\[ \Bigl(\sum_{j\in\mathsf J}|u_j|^2\Bigr)^{1/2}\ge\Bigl|\sum_{j\in\mathsf J}\varphi_j(x)u_j\Bigr|\ge|q_x(0)|-a_x^2\ge(1-a_x)|q_x(0)| . \]

For small \(A\) it follows with 4. that \(\sum_{j\in\mathsf J}|K_j(\theta)|^2\ge\frac9{10}|q_x(0)|^2\) for all \(\theta\). Let \(w=\mathcal K(\theta)\), and let \(w'\) be its restriction to \(\{y:|y-x|\le2r\}\). For \(j\in\mathsf J\) and \(|y-x|>2r\) we have \(|y-j|\ge\frac12|y-x|\), \(a_j^{-\beta}\le Ca_x^{-2\beta}\) by (4.3), and \(|w_y|\le1\). So \(|\langle\varphi_j,w-w'\rangle|\le Ca_x^{-2\beta}\sum_{|y-x|>2r}e^{-\gamma_0|y-x|/2}\le Ca_x^{2-2\beta}\), and

\[ \bigl(\tfrac9{10}\bigr)^{1/2}|q_x(0)|\le\Bigl(\sum_{j\in\mathsf J}|\langle\varphi_j,w\rangle|^2\Bigr)^{1/2}\le\|w'\|_{\ell^2}+C(2r+1)^{d/2}a_x^{2-2\beta}\le\|w'\|_{\ell^2}+a_x|q_x(0)| . \]

Hence \(\sum_{|y-x|\le2r}|\mathcal K_y(\theta)|^2\ge\frac12|q_x(0)|^2\) for small \(A\), and \(2r=R_x\). (a) and (b) are proved.

### 10.4 The eigenfunctions of \(H_V\), and proof of (c) and (d)

\(V\) and \(V^0\) are good. Let \((\psi_k)\), \((E_k)\) be the basis and the eigenvalues in (4.6) for \(V\), and \((\varphi_i),(\lambda_i)\) those for \(V^0\); so \(V=V^0+h\), \(|h_x|\le a_x^{1+\kappa}\).

**Lemma 16.** *Let \(A\) be small. There is a bijection \(\pi:J\to J\) with \(e^{\gamma_0|\pi(j)-j|}\prec1\), and there are signs \(\epsilon_j\in\{1,-1\}\), such that for \(\hat\psi_j=\epsilon_j\psi_{\pi(j)}\), \(\hat E_j=E_{\pi(j)}\)*

\[ |\hat\psi_j(x)-\varphi_j(x)|\prec a_j^{1+\kappa}e^{-\gamma_0|x-j|/8},\qquad|\hat E_j-\lambda_j-(Sh)_j|\prec a_j^{2+2\kappa}\qquad(j,x\in J). \tag{10.3}\]

*Proof.* Let \(O_{ki}=\langle\psi_k,\varphi_i\rangle\). The matrix \((O_{ki})\) is orthogonal, and

\[ (E_k-\lambda_i)O_{ki}=\langle\psi_k,(H_V-H_{V^0})\varphi_i\rangle=\langle\psi_k,h\varphi_i\rangle . \tag{10.4}\]

By (4.6) and (4.3)

\[ |O_{ki}|\le Ca_i^{-2\beta}e^{-\gamma_0|k-i|/2},\qquad|\langle\psi_k,h\varphi_i\rangle|\le Ca_i^{1+\kappa-2\beta}e^{-\gamma_0|k-i|/2}. \tag{10.5}\]

We fix \(i\). By (10.5) and (4.8) \(\sum_{|k-i|>\varrho_i}O_{ki}^2\le a_i^{10}\). For \(|k-i|\le\varrho_i\) and \(|E_k-\lambda_i|>a_i^{2\beta}\) (10.4), (10.5) give \(|O_{ki}|\le Ca_i^{1+\kappa-4\beta}\). Since \(\sum_kO_{ki}^2=1\), there is a \(k\) with \(|k-i|\le\varrho_i\) and \(|E_k-\lambda_i|\le a_i^{2\beta}\). If there were two, \(k\ne k'\), then \(|E_k-E_{k'}|\le2a_i^{2\beta}\), but by (4.6) for \(V\) (with \(|l|=2\)) and (R1)

\[ |E_k-E_{k'}|\ge a_k^\beta(1+2\varrho_i)^{-K_0}\ge c\,a_i^{\beta+\beta^2}(1+2\varrho_i)^{-K_0}, \]

which is larger than \(2a_i^{2\beta}\) for small \(A\), since \(\beta<1\). So there is exactly one such \(k\). We call it \(\pi(i)\), and we have

\[ 1-O_{\pi(i)i}^2=\sum_{k\ne\pi(i)}O_{ki}^2\prec a_i^{2+2\kappa}. \tag{10.6}\]

*\(\pi\) is a bijection.* If \(\pi(i)=\pi(i')=k\), \(i\ne i'\), then \(O_{ki}^2+O_{ki'}^2>1\), which is impossible since \(\sum_iO_{ki}^2=1\). We can exchange the roles of \(V\) and \(V^0\) (all assumptions are symmetric). So for every \(k\) there is an \(i\) with \(O_{ki}^2>\frac12\). By (10.6) this implies \(k=\pi(i)\).

By (10.5) and \(O_{\pi(i)i}^2\ge\frac12\) we have \(e^{\gamma_0|\pi(i)-i|/2}\le2Ca_i^{-2\beta}\). This gives the first assertion. Let \(\epsilon_i\) be the sign of \(O_{\pi(i)i}\).

*Estimate of \(O_{ki}\) for \(k=\pi(j)\), \(i\ne j\).* If \(|i-j|\le\varrho_j\), then by (4.6) for \(V^0\), and \(|E_k-\lambda_j|\le a_j^{2\beta}\), \(|E_k-\lambda_i|\ge|\lambda_j-\lambda_i|-a_j^{2\beta}\ge\frac12a_j^\beta(1+\varrho_j)^{-K_0}\), so by (10.4), (10.5), (R1) \(|O_{ki}|\prec a_j^{1+\kappa}e^{-\gamma_0|k-i|/2}\). If \(|i-j|>\varrho_j\), then \(|k-i|\ge\frac12|i-j|\ge\frac12\varrho_j\), and the first inequality in (10.5), with \(a_i^{-2\beta}\le Ce^{2\beta\rho_0|i-j|}a_j^{-2\beta}\), gives \(|O_{ki}|\le a_j^2e^{-\gamma_0|k-i|/4}\) for small \(A\), by (4.8). As \(e^{\gamma_0|k-j|}\prec1\), in all cases

\[ |O_{\pi(j)i}|\prec a_j^{1+\kappa}e^{-\gamma_0|i-j|/4}\qquad(i\ne j). \tag{10.7}\]

Since \(\hat\psi_j=\epsilon_j\sum_iO_{\pi(j)i}\varphi_i\), (10.6), (10.7) and (4.6) imply the first estimate in (10.3). For the second one we use (10.4) with \(k=\pi(j)\) and \(i=j\):

\[ (E_k-\lambda_j)O_{kj}=\langle\psi_k,h\varphi_j\rangle=\sum_iO_{ki}\langle\varphi_i,h\varphi_j\rangle=O_{kj}(Sh)_j+\sum_{i\ne j}O_{ki}\langle\varphi_i,h\varphi_j\rangle . \]

As \(|\langle\varphi_i,h\varphi_j\rangle|\le Ca_j^{1+\kappa-2\beta}e^{-\gamma_0|i-j|/2}\) and \(|O_{kj}|\ge\frac12\), (10.7) gives the assertion. ∎

*Proof of (c).* The functions \(\hat\psi_j\) form an orthonormal basis of eigenfunctions of \(H_V\). By (4.6) for \(V\) and Lemma 16 \(|\hat\psi_j(x)|\le a_{\pi(j)}^{-\beta}e^{\gamma_0|\pi(j)-j|}e^{-\gamma_0|x-j|}\prec e^{-\gamma_0|x-j|}\). So by (4.5) \(|\hat\psi_j(x)|\le a_j^{-1/100}e^{-\gamma_0|x-j|}\) for small \(A\).

Let \(w=\mathcal K(\theta)\) for some \(\theta\in\mathbb T^J\). (\(q(0)\) is of this form.) By (10.6), (10.7) and \(|\langle\varphi_i,w\rangle|=|K_i(\theta)|\prec a_i^{1/2}\)

\[ \bigl|\langle\hat\psi_j,w\rangle-\langle\varphi_j,w\rangle\bigr|\le\bigl||O_{\pi(j)j}|-1\bigr||K_j(\theta)|+\sum_{i\ne j}|O_{\pi(j)i}||K_i(\theta)|\prec a_j^{\frac32+\kappa}, \]
\[ \bigl||\langle\hat\psi_j,w\rangle|^2-|K_j(\theta)|^2\bigr|\prec a_j^{2+\kappa}. \tag{10.8}\]

By 4. \(|u_j|^2\ge\frac12a_j^{1+\kappa}\) and \(||K_j(\theta)|^2-|u_j|^2|\le a_j^{1/4}|u_j|^2\). By (10.8), also for \(w=q(0)\), \(|\langle\hat\psi_j,\mathcal K(\theta)\rangle|^2\) and \(|\langle\hat\psi_j,q(0)\rangle|^2\) differ from \(|K_j(\theta)|^2\) and \(|u_j|^2\) by at most \(a_j^{1/2}|u_j|^2\). This gives (1.7) for \(\hat\psi_j\) in place of \(\psi_j\), as \(\kappa=\frac1{32}\).

*Proof of (d).* Let \(\hat B_{ij}=(2-\delta_{ij})\sum_xb_x\hat\psi_i(x)^2\hat\psi_j(x)^2\). By (10.3) and (4.6) \(|\hat\psi_i(x)^2-\varphi_i(x)^2|\prec a_i^{1+\kappa}e^{-\gamma_0|x-i|/8}\). With (10.8) for \(w=q(0)\), and \(|u_i|^2\prec a_i\), we obtain

\[ \Bigl|\sum_i\hat B_{ji}|\langle\hat\psi_i,q(0)\rangle|^2-\sum_iB_{ji}|u_i|^2\Bigr|\prec\sum_{i,x}e^{-\gamma_0(|x-i|+|x-j|)/8}\bigl(a_i^{1+\kappa}a_i+a_j^{1+\kappa}a_i+a_i^{2+\kappa}\bigr)\prec a_j^{2+\kappa}. \]

(The powers of \(a_i\), also the factors \(a_i^{-C'\beta}\) which are contained in \(\prec\), are estimated by (4.3).) Together with 2. and (10.3) this gives (1.8) for \(\hat\psi_j,\hat E_j,\hat B\), as \(\frac98<\frac54\).

So (c) and (d) hold for the basis \((\hat\psi_j)\).

### 10.5 The choice of \(\ell_*\) and \(\beta\)

The relation \(\prec\) and the sets \(\mathcal R_\ell\) have been used in Sections 4–10 finitely often. The number of these uses, the numbers \(C'\) and the numbers \(\ell\) are determined by the integers \(K_1,K_2,\ell_0,\ell_1,\ell_2,L,n_{\max}\), by the number of the terms and factors in the finite sums and products, and by the exponents. All these numbers depend only on \(d\), and not on \(\beta,K_0,\gamma_0\) and \(\rho_0\). (A factor \((1+\ell\varrho_k)^x\) is at most \(Ca_k^{-\beta}\) for every \(x\), with \(C\) depending on \(x,\ell,\beta,\gamma_0\) and so on. If \(a_j^x\) is replaced by \(a_k^x\) for some \(j\) with \(|j-k|\le\ell\varrho_k\), \(\ell\le\ell_*\), the loss is \(Ca_k^{-|x|\beta}\) by (R1).) So we can choose \(\ell_*\) as the maximum of all \(\ell\) which occur, then \(\beta\in(0,\frac1{100}]\), depending only on \(d\), such that \(C'\beta\le\frac\kappa{1000}\) for all \(C'\) which occur, and then \(C_0,M_0,\rho_0\) as in Section 4.1. Theorem 2 is proved. ∎

## 11. What this does and does not settle

*What is proved.* For the one-dimensional Anderson model with a cubic nonlinearity of one sign, with an arbitrary fixed disorder and a fixed hopping, most small initial data with a given profile \(a_x=A\mathfrak a_x\) (with respect to the product measure of Section 1, jointly with the potential) lie on invariant tori of full dimension. The profile decreases at least like \(|x|^{-M_0}\) and at most like \(e^{-\rho_0|x|}\). The solutions are almost periodic with values in \(\ell^2\), and for all times they keep the profile, up to a power of \(\log\frac1{a_x}\) and up to a shift by a multiple of \(\log\frac1{a_x}\).

*What is not proved.*

1. *Localised data.* The data have full support, and with large probability they are not too small far away: \(|q_x(0)|^2\ge a_x^{3/2}\), and \(a_x\ge cAe^{-\rho_0|x|}\) with \(c=\mathfrak a_0/C_{\mathfrak a}\). Data for which \(|q_x(0)|^2\) decays faster than \(e^{-\rho_0|x|}\) are not treated, in particular data with finite support and data which decay as fast as the eigenfunctions of \(H_V\). The parameters of the proof are the actions of the eigenfunctions, and for data of the last two kinds the action of a distant eigenfunction is not larger than the contribution of the tails of the other ones at the same place. For these data the question whether the solution can spread for \(t\to\infty\) remains open. Theorem 1 does not contradict the numerical observations of slow spreading for such data and larger amplitudes.

2. *All data, all small amplitudes.* For every \(A\) there is an exceptional set of pairs \((V,z)\) of probability at most \(CA^c\), about which nothing is said. We do not know whether for almost every fixed \(V\) the statement holds for all small \(A\) at the same time (see Comment 3 in Section 1). No stability of the tori or of the solutions is claimed, and the good set is not shown to contain an open set.

3. *The numbers \(M_0\) and \(\rho_0\).* \(M_0\) is absolute, but very large, and \(\rho_0\) is a very small multiple of the rate \(\gamma_0\). Three steps of the proof are wasteful: the exponent \(K_0\) in Proposition 2 (only for \(M_0\)), the number \(\beta\), which has to be small in comparison with the reciprocal of the number of the steps of the two normal forms, and (only for \(\rho_0\)) the range \(\ell_*\), which grows exponentially with the number of these steps. \(A_0\) and \(c_1\) are extremely small as well.

4. *The sign of \(b\).* If the \(b_x\) have different signs, \(\sum_xb_x\varphi_j(x)^4\) can vanish or be very small. We have not studied this case.

5. *Dimension \(d\ge2\).* For large disorder the first two properties in (H) are well known (localisation; labels \(j\in\Lambda_N\) can be found with Hall's marriage theorem), and the third one for \(|l|=2\) follows from the estimate of Minami. For \(|l|=4\) our proof uses transfer matrices and does not extend. There is also a new difficulty. For four sites which form a unit square, with equal values \(p\) of the potential at two opposite corners and \(p'\) at the two others, the eigenvalues are \(p\), \(p'\) and two numbers \(r_+,r_-\) with \(r_++r_-=p+p'\). For the matrix of these four sites alone \(r_++r_--p-p'\) and its gradient vanish at these potentials. In a larger box with large disorder the gradient of the corresponding combination of eigenvalues is small, according to second-order perturbation theory, near a slightly different set of potentials. It is again given by two conditions: for each pair of opposite corners the difference of the two values is a certain number, typically of the size \(1/W\), which depends on the potential at the neighbours of the square. (*Corrected on 30 December 2026:* before, the text said that in a larger box the combination and its gradient are small at the potentials named above. This is true for the combination, but in general not for its gradient. No proof uses this explanation.) So the gradient can be small on a set of potentials which is determined by two conditions on four sites only. The proof of Lemma 4, which gains a small factor from each of many groups of sites, has no analogue in this situation, and it seems that second derivatives would have to be used. *Added on 30 December 2026:* for hopping between nearest neighbours and \(W>32d^2\) the hypothesis (H) is now proved in every dimension in the separate note `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`. The proof uses a lower bound for such combinations from a paper of this collection, with constants that depend on \(W\) and without second derivatives; see Section 12, "Combinations of more than two eigenvalues". In all other cases with \(d\ge2\) Theorem 2 is a conditional result.

6. *Other distributions.* The uniform distribution is used in Section 6 (boxes of potentials) and in Sections 2, 3 (bounded density). It seems that a density which is bounded from above and below and Lipschitz continuous on an interval would be sufficient, but we have not checked this.

7. *Regularity in time.* The components \(q_x\) are infinitely often differentiable by the equation. We do not claim more.

## 12. What is due to others

Only texts which were read are cited for a statement, at the place given. Works which were not available are named only through the text in which they are quoted.

* *The question.* S. Fishman, Y. Krivolapov and A. Soffer, arXiv:1108.2956v1 (15 August 2011), a review of the equation of Theorem 1 with constant \(b\), write on p. 2: "will an initial wave function \(\psi(x,t=0)\), which is localized in space, spread indefinitely for large times, and in particular in the asymptotic limit, \(t\to\infty\). Surprisingly, the answer to this elementary question is not known in spite of extensive research in the last two decades". Theorem 1 is an answer only for typical small data with a full support and at most a slow exponential decay. In their list of open problems (Section 5.1) they ask (vi): "Are there KAM tori?" M. Johansson, G. Kopidakis and S. Aubry, arXiv:1007.1912v1 (12 July 2010), suggested, with empirical arguments and numerical results, that a part of the initial data of this equation generates almost periodic solutions on KAM tori of infinite dimension; S. Aubry, arXiv:2212.05771v1 (12 December 2022), expects that the probability of such solutions tends to one when the amplitude tends to zero. Theorem 1 proves statements of this kind for the measures considered here. W.-M. Wang and Z. Zhang, arXiv:0805.3520v1 (22 May 2008), p. 2, write about the validity for \(t\to\infty\) of the localisation in \(\ell^2\): "for more general initial data remains essentially an open problem".

* *Periodic and quasi-periodic solutions.* C. Albanese and J. Fröhlich, Comm. Math. Phys. 116 (1988), 475–502, and both with T. Spencer, Comm. Math. Phys. 119 (1988), 677–699, found solutions of the form \(\varphi(x)e^{-\mathrm iEt}\), localised and periodic in time, of the same equation on \(\mathbb Z^d\), as quoted by Bourgain and Wang, arXiv:0805.4632v1, p. 4. J. Bourgain and W.-M. Wang, arXiv:0805.4632v1 (29 May 2008): time quasi-periodic solutions for the nonlinear random Schrödinger equation on \(\mathbb Z^d\) with small hopping and small nonlinearity. W. Liu and W.-M. Wang, arXiv:2201.00173v1 (1 January 2022), Theorem 1.1: for \(d=1\) and arbitrary disorder, solutions with \(b\) frequencies near \(b\) eigenfunctions, for most amplitudes in \([1,2]^b\) and small \(\delta\). They also fix a good potential and work in the basis of its eigenfunctions, and they use the estimates of Wegner and Minami for the combinations of eigenvalues in their problem. More results on solutions with finitely many frequencies, which we know only from the abstracts or, in the second case, from a review: J. Geng, Y. Sun and W.-M. Wang, J. Math. Phys. 64 (2023), 032701, doi 10.1063/5.0134120, and Potential Anal. 65 (2026), no. 1, paper 5, doi 10.1007/s11118-026-10279-8 (both for small hopping and a fixed realisation of the potential; in the second paper the hopping decreases exponentially in space); W.-M. Wang, Canad. Math. Bull. (9 November 2026), doi 10.4153/S0008439526102884.

* *Long times.* W. De Roeck, F. Huveneers and O. A. Prośniak, arXiv:2308.11243v2 (2 January 2025), consider the disordered Klein–Gordon chain with a quartic potential and a fixed harmonic coupling, at positive temperature, and show that decorrelation and transport need times which grow faster than every power of the inverse of the anharmonicity. Wang and Zhang (as above), Theorem 1.1: for small hopping and nonlinearity \(\epsilon\) and all data in \(\ell^2\), localisation for the times \(t\le(\delta/C)\epsilon^{-A}\) with large probability. J. Bourgain and W.-M. Wang, Ann. of Math. Stud. 163 (2007), 21–42: an upper bound for the second moment by an arbitrarily small power of the time, if the coefficient of the nonlinear term is small and decays polynomially in space (as quoted in the next paper, p. 2, and by Cong and Shi, arXiv:2008.10171v1, p. 3). L. Mi, Y. Sun, P. Wang and J. Zhao, arXiv:2612.26818v1 (16 December 2026): bounds for the second moment for super-polynomial times. (A preprint of H. Cong and Y. Shi, arXiv:2008.10171 (24 August 2020), which announced a power-law upper bound for the diffusion in the one-dimensional nonlinear Anderson model, was withdrawn by its authors on 6 March 2023.) The results of Wang and Zhang and of Mi, Sun, Wang and Zhao concern small hopping, but much more general data than Theorem 1. For a fixed hopping the last paper writes (Section 1.3): "A more challenging problem is to establish long-time localization beyond the atomic limit", and quotes a result of Fishman, Krivolapov and Soffer (2008) for times of the order of the inverse square of the coefficient of the nonlinear term. *Added after the audit:* for the equation of Theorem 1 with constant \(b\) and a fixed hopping, localisation for times longer than any given power of the inverse of the small parameter is proved in `papers/p218-eigenvalues-anderson-model-nonresonance.pdf` (Theorem 7) and in the folder `targets/p189` (`RESULT.md`, Theorem 2). There the data are more general; data with finite support are admitted.

* *Localisation in one dimension.* Lemma 1 is due to H. Kunz and B. Souillard (Commun. Math. Phys. 78 (1980), as quoted by Damanik). We know the method from the notes of D. Damanik, arXiv:1107.1094v1 (6 July 2011), Section 4.1: the change of variables is (38) there, the determinant is (39), and the sum \(\sum_k|\varphi_k(x)\varphi_k(y)|\) is estimated for symmetric intervals in the proof of Theorem 4.1. We give a complete proof, because we need the estimate for all finite intervals, with constants which depend only on \(W\). A continuum version is due to Damanik and G. Stolz, arXiv:0912.3568v1.

* *Eigenvalue statistics.* Lemma 3 is contained in Theorem 2.1 of J.-M. Combes, F. Germinet and A. Klein, arXiv:0804.3202v3 (19 March 2009), and the proof is theirs; the estimates go back to F. Wegner and N. Minami, as quoted there. For two eigenvalues of the one-dimensional Anderson model near two fixed different energies F. Klopp, arXiv:1004.1261v2 (5 September 2010), Lemma 2.4 (2), shows that their gradients with respect to the potential are different with large probability; he uses the difference equation in one dimension in another way.

* *Combinations of more than two eigenvalues.* S. Fishman, Y. Krivolapov and A. Soffer, arXiv:0809.0121v1 (31 August 2008), Theorem 7, consider \(f=\sum_{k\le R}c_kE_{i_k}\) in the one-dimensional Anderson model, for eigenvalues with given localisation centres, and derive a bound, uniform in the volume, for the mean value of \(|f|^{-s}\) over a set of potentials of probability \(1-\delta\); the dependence of the bound on \(\delta\) is not given. They use a site far from the centres, where one of the eigenfunctions dominates the gradient of \(f\). In their later review (arXiv:1108.2956v1, p. 16 and Section 5.1, (iv)) the control of such combinations is in the list of open problems. M. Aizenman and S. Warzel, arXiv:0804.4231v2 (4 November 2008), Theorem 3.1, treat the joint distribution of eigenvalues whose eigenfunctions have distinct profiles, and leave the case of overlapping eigenfunctions open (p. 5). De Roeck, Huveneers and Prośniak (as above), Theorem 5, have a quantitative estimate for \(\sum_k\sigma_k\nu_k\), where the \(\nu_k^2\) are the eigenvalues; they use translations of the potential, and remark (p. 4) that this would not work for the nonlinear Schrödinger equation. In fact \(\sum_il_iE_i\) with \(\sum_il_i=0\) does not change under a translation of the potential. Proposition 1 gives a power of \(\eta\), uniformly for all quadruples of eigenvalues in a box, with a polynomial dependence on the size of the box, and the proof of Lemma 4 is different from the arguments in these papers. We have searched arXiv for such estimates and have not found Lemma 4 and Proposition 1 there. *Added after the audit:* such estimates are also proved in other texts of this collection, which are written by AI agents and not refereed, either. For \(d=1\) the note `NOTE-SHARP-DENOMINATORS.md` in the folder `targets/p189`, Theorem A(b), gives the bound of Proposition 1 with \(n^{13}\eta^{1/2}\) in place of \(n^{15}\eta^{1/32}\), for all \(n\ge2\). Part (a) of that theorem is an estimate of the kind of Lemma 4, for all real coefficients at once and without a condition on the distances of the eigenvalues. For every \(d\) the paper `papers/p218-eigenvalues-anderson-model-nonresonance.pdf` of 22 December 2026, Theorem 3(iv), has such a bound for all sufficiently large boxes. It is true for hopping between nearest neighbours of any strength, for independent \(V_x\) with bounded densities and supports, and for all real linear combinations of a fixed number of eigenvalues; the proof uses only first derivatives of the eigenvalues. A bound of this kind with another proof, which varies the potential at one site, is in `RESULT-GENERAL.md` in the folder `targets/p189`, Proposition 2: for every dimension and disorder for which all eigenfunctions are localised, for cubes and for eigenvectors with centres in the inner half of the cube; see also `NOTE-HIGHER-DIMENSIONS.md` there, Theorem 1. For \(d\ge2\) and \(W>32d^2\) the localisation in all boxes \(\Lambda_N\) is proved in `papers/p218-full-dimensional-tori-random-nls.pdf` (Proposition 1). *Added on 30 December 2026:* for hopping between nearest neighbours and \(W>32d^2\) the hypothesis (H) follows from the results of these two papers in the same way as in Section 3.4, with labels from Hall's theorem. The proof is in the separate note `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`. The formulation of Theorem 2 as a conditional result has not been changed.

* *Tori of full dimension.* The line of work which begins with J. Fröhlich, T. Spencer and C. E. Wayne, J. Pöschel, and J. Bourgain is described in [A], [B] and [D]. The use of the initial datum as the parameter together with a KAM theorem for the torus through a given point is that of [D], [E] and [F]. *Added after the audit:* the paper `papers/p218-full-dimensional-tori-random-nls.pdf` of this collection (22 December 2026) constructs invariant tori of full dimension for the equation of Theorem 1 with constant \(b\), for almost every potential, for \(d=1\) and every \(W>0\), and for \(d\ge2\) and \(W>32d^2\). The solutions on them are almost periodic and stay localised for all times. Their actions decrease faster than every power of \(|x|^{-1}\) (Theorems 1 and 3 there). This is a theorem on the existence of such solutions; it says nothing about typical initial data. Three more papers on P218, `papers/p218-almost-periodic-solutions-*.pdf`, construct almost periodic solutions with infinitely many, but not all frequencies.
