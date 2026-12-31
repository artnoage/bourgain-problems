*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md`, `NOTE-NLS-RANDOM-POTENTIAL.md`, `NOTE-GIVEN-DATUM.md` and `NOTE-LATTICE-WITHOUT-PARAMETERS.md` in this folder. Three other AI agents, who had no part in writing it, audited it (`AUDIT-MARYLAND-A.md`: Sections 1, 2, 3 and 5; `AUDIT-MARYLAND-B.md`: Sections 4, 6, 7 and 8; `AUDIT-MARYLAND-C.md`: Sections 0 and 9 to 12) and found no gap, and no error in a theorem, an exponent or a constant. Their corrections, and one of the author, are made in this version. They concern a bound for complex arguments in the proof of Lemma 4(b), two missing conventions (in Sections 6.2 and 9.1), a sentence of the summary which said more than Theorem 2 (for \(M\le d\) the space is \(c_0\)), credits (several papers are added in Section 12), wording and explanations; no theorem has changed. The remark at the end of Section 11 was added after the audit. It is not refereed, and no human has checked it. sha256 of the version that was audited: ac94fb2b273eee5f14d12255a61a187bb745e3fb6168762cc80aeb419071ed5b.*

# The nonlinear Maryland model: invariant tori of full dimension and almost periodic solutions through most small initial data of polynomial decay

## 0. Summary

We study the discrete nonlinear Schrödinger equation *with hopping*

\[ \mathrm i\dot q_x=V_xq_x+\varepsilon\sum_{|y-x|_1=1}q_y+b_x|q_x|^2q_x\qquad(x\in\mathbb Z^d),\qquad1\le|b_x|\le b_*, \]

with a fixed potential \(V\) and random initial data of polynomial decay. The first example is the *nonlinear Maryland model* \(V_x=\tan\pi(\vartheta+\alpha\cdot x)\) with a Diophantine vector \(\alpha\).

* **Theorem 1.** Let \(M>4d\) and let \(|\varepsilon|\) be small. For almost every \(\vartheta\) and small \(A\) the following is true for most initial data \(q_x(0)=A^{1/2}w_x^{-M/2}z_x\), \(w_x=\max(1,|x|)\), with independent \(z_x\) which are uniformly distributed on the annulus \(\frac12\le|z|^2\le1\) (probability at least \(1-CA^c\)): the solution lies on an invariant torus of full dimension, it is an almost periodic function of time with values in \(\ell^2(\mathbb Z^d)\), and
\[ \tfrac14Aw_x^{-M}\le|q_x(t)|^2\le2Aw_x^{-M}\qquad\text{for all }x\in\mathbb Z^d\text{ and all }t\in\mathbb R. \]
* **Theorem 2.** For certain limit-periodic potentials \(V\), in every dimension, the same is true for *every* \(M>0\), if for \(M\le d\) the space \(\ell^2(\mathbb Z^d)\) is replaced by the space \(c_0(\mathbb Z^d)\) of the sequences which tend to \(0\). This includes data of infinite \(\ell^2\)-norm.
* **Theorem 3** is a general theorem for lattice Hamiltonians \(\sum_j\lambda_j|u_j|^2+P(u,\bar u)\) with fixed \(\lambda\), quartic and higher terms with exponentially decaying coefficients, a quartic resonant part \(\frac12\sum B_{ij}|u_i|^2|u_j|^2\) with a diagonally dominant matrix \(B\), and a polynomial lower bound for the divisors \(l\cdot\lambda\) with \(|l|\le p\) only. The condition is \(M>\frac{4d}{p-3}+\varsigma\), where \(\varsigma\) is the exponent of the decay of the divisors with the distance from the origin.

S. Liu, Y. Shi and Z. Zhang construct quasi-periodic solutions of the nonlinear Maryland model on \(\mathbb Z^d\), and write (arXiv:2502.16397v1, Remark 1.1 (3)): "It would be very interesting if one could prove the existence of almost-periodic solutions for the nonlinear Maryland model." Theorem 1 answers this for the cubic equation, small \(|\varepsilon|\) and almost every phase, and shows more: such solutions are typical for the data considered here.

*The proof.* As in [E], the parameters are the initial data themselves, and the torus is constructed *through* the given point, by Theorem 3 of [D]. New in comparison with [D] and [E] are: (1) The linear part is diagonalised (for the Maryland model by the explicit solution, Section 2), and the randomness of the values \(q_x(0)\) at the sites is transported to the amplitudes \(u_j\) of the eigenfunctions. (2) The coupling of the eigenfunctions is now of degree 4, like the twist. It is removed up to a high order by a Birkhoff normal form, for which only finitely many types of divisors \(l\cdot\lambda\), \(|l|\le p\), have to be bounded from below. For the Maryland model and \(p=5\) this is done with a generalised Vandermonde determinant (Lemma 3; a similar determinant is used by Liu, Shi and Zhang, see Section 12). (3) The parameters remain the actions \(|u_j(0)|^2\) of the original datum, at given angles, although the KAM theorem is applied after the normal form; so no transformation of measures by the normal form is needed. (4) The coupling between the eigenfunctions has exponential tails and no finite range; all local estimates are made on sets whose diameter is at most a multiple of the logarithm of the amplitude.

**Conventions.** [A] is `RESULT.md` with its list `CORRECTIONS.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`, [D] is `NOTE-GIVEN-DATUM.md`, [E] is `NOTE-LATTICE-WITHOUT-PARAMETERS.md`; all are in this folder. The proof uses Theorem 3 of [D] and Section 2 of [A] (the quasi-norms and Lemmas 1, 2); both are quoted, in Sections 7.1 and 9.1 (the proof of Theorem 3 of [D] uses Sections 4.1–4.4 of [B]). Everything else is proved here, with one exception: in Theorem 2 a theorem of J. Pöschel is used in the form in which it is quoted by D. Damanik and Z. Gan. [E] is not used; the plan of Sections 8 and 9 is the one of [E]. \(C\) denotes constants which may change from line to line. \(\alpha\) is the frequency vector in Sections 1–3 and a multi-index in Sections 4–10; \(\varepsilon\) is always the strength of the hopping; \(K\) is an embedding of the torus, \(K_1,K_2\) are orders of normal forms.

## 1. Results

### 1.1 Notation and initial data

\(J=\mathbb Z^d\), \(d\ge1\), \(|x|=\max_a|x_a|\), \(|x|_1=\sum_a|x_a|\), \(w_x=\max(1,|x|)\), and \(\operatorname{diam}\) is taken with respect to \(|\cdot|\). \(\mathbb T=\mathbb R/2\pi\mathbb Z\); \(\mathbb T^J\) and \(\mathbb C^J\) carry the product topology. \(\mathbb Z^J_{\rm fin}\) is the set of the finitely supported \(l\in\mathbb Z^J\), \(|l|=\sum_j|l_j|\). \(\|t\|\) is the distance of \(t\in\mathbb R\) to \(\mathbb Z\). A *solution* of a system of differential equations for \(q=(q_x)_{x\in J}\) is a function of \(t\) with values in \(\mathbb C^J\) whose components are continuously differentiable and satisfy the equations.

Let \(z_x\) \((x\in J)\) be independent random variables which are uniformly distributed, with respect to the area, on the annulus \(\{z\in\mathbb C:\frac12\le|z|^2\le1\}\), and let \(\mathbf m\) be the law of \(z=(z_x)\) on \(\mathbb C^J\). For \(0<A\le1\) and \(M>0\) let

\[ a_x=Aw_x^{-M},\qquad q_x^0=a_x^{1/2}z_x\qquad(x\in J). \tag{1.1}\]

All theorems have the following form. *The equation is fixed.* For all \(z\) outside of a set of \(\mathbf m\)-measure at most \(CA^c\) the solution with the initial value \(q^0\) lies on an invariant torus. The exceptional set depends on \(A\) and on the equation (for instance on \(b\)). So the theorems are statements about a set of initial data of large measure, for one equation. They are not statements about one torus with prescribed actions for most equations.

### 1.2 The nonlinear Maryland model

Let \(\alpha\in\mathbb R^d\) be a Diophantine vector: there are \(c_\alpha,\sigma_\alpha>0\) such that

\[ \|\alpha\cdot n\|\ge c_\alpha|n|^{-\sigma_\alpha}\qquad(n\in\mathbb Z^d\setminus\{0\}). \tag{1.2}\]

Let \(\varepsilon\in\mathbb R\), \(b\in\mathbb R^J\), and let \(\vartheta\in\mathbb R\) be such that \(\vartheta+\alpha\cdot x\notin\frac12+\mathbb Z\) for all \(x\in J\). We consider

\[ \mathrm i\dot q_x=\tan\pi(\vartheta+\alpha\cdot x)\,q_x+\varepsilon\sum_{|y-x|_1=1}q_y+b_x|q_x|^2q_x\qquad(x\in J). \tag{1.3}\]

(As \(\cot\pi(\theta+\alpha\cdot x)=\tan\pi(\frac12-\theta-\alpha\cdot x)\), the potential \(\cot\pi(\theta+\alpha\cdot x)\) is included.) The linear part is a self-adjoint operator \(H_{\varepsilon,\vartheta}\) in \(\ell^2(J)\). For small \(|\varepsilon|\) it has simple eigenvalues \(\lambda_j\) \((j\in J)\), and there is an orthonormal basis of eigenfunctions \(\varphi_j\) with \(|\varphi_j(x)-\delta_{jx}|\le C|\varepsilon|e^{-|x-j|_1/2}\). (This is well known; see Lemma 1.) Let

\[ B_{jj}=\sum_xb_x|\varphi_j(x)|^4,\qquad B_{ij}=2\sum_xb_x|\varphi_i(x)|^2|\varphi_j(x)|^2\quad(i\ne j). \tag{1.4}\]

**Theorem 1.** *Let \(\alpha\) satisfy (1.2), let \(M>4d\) and \(b_*\ge1\). There is \(\varepsilon_0>0\), which depends only on \(d,\alpha,b_*,M\), such that the following is true for every \(\varepsilon\in[-\varepsilon_0,\varepsilon_0]\) and for all \(\vartheta\in\mathbb R\) outside of a Lebesgue null set, which depends only on \(\varepsilon\) and \(\alpha\). There are \(C\ge1\) and \(c,A_0\in(0,1)\), which depend only on \(d,\alpha,b_*,M,\varepsilon,\vartheta\), such that for all \(b\in\mathbb R^J\) with \(1\le|b_x|\le b_*\), all \(0<A\le A_0\) and all \(z\) outside of a set of \(\mathbf m\)-measure at most \(CA^c\) there are \(\omega\in\mathbb R^J\), \(\mathsf x\in\mathbb T^J\) and a map \(\mathcal K:\mathbb T^J\to\ell^2(J)\) with the following properties.*

*(a) For every \(\theta\in\mathbb T^J\) the function \(t\mapsto\mathcal K(\theta+t\omega)\), \(t\in\mathbb R\), is a solution of (1.3), and \(\mathcal K(\mathsf x)=q^0\). So \(q(t)=\mathcal K(\mathsf x+t\omega)\) is a solution with the initial value \(q^0\); it is the only one among the functions which are bounded in \(x\), locally uniformly in \(t\).*

*(b) \(\mathcal K\) is continuous and injective, and \(l\cdot\omega\ne0\) for all \(l\in\mathbb Z^J_{\rm fin}\setminus\{0\}\). So \(\mathcal K(\mathbb T^J)\) is a compact invariant subset of \(\ell^2(J)\) which is homeomorphic to \(\mathbb T^J\), every orbit in it is dense in it, and \(q\) is an almost periodic function with values in \(\ell^2(J)\).*

*(c) \(\frac14a_x\le|\mathcal K_x(\theta)|^2\le2a_x\) for all \(x\in J\), \(\theta\in\mathbb T^J\). In particular \(\frac14a_x\le|q_x(t)|^2\le2a_x\) for all \(x\in J\), \(t\in\mathbb R\).*

*(d) Let \(u_j(t)=\sum_x\overline{\varphi_j(x)}\,q_x(t)\). For all \(j\in J\)*

\[ \sup_{t\in\mathbb R}\Bigl|\frac{|u_j(t)|^2}{|u_j(0)|^2}-1\Bigr|\le a_j^{\,c},\qquad\Bigl|\omega_j-\lambda_j-\sum_{i\in J}B_{ij}|u_i(0)|^2\Bigr|\le a_j^{1+c}. \]

*Comments.* 1. By (c) \(\sum_x|x|^{2\kappa}|q_x(t)|^2\) is bounded in \(t\) for \(2\kappa<M-d\), and the energy does not move to infinity. The tori have full dimension: all eigenfunctions are excited.

2. By the lemma of Borel and Cantelli the statement holds for \(\mathbf m\)-almost every \(z\) and all \(A=2^{-i}\) with \(i\ge i_0(z)\).

3. On the right hand side of (1.3) one may add \(\partial Q/\partial\bar q_x\), where \(Q\) is a sum of monomials in \(q,\bar q\) of degrees between \(6\) and some \(D\), which is real and invariant under \(q\mapsto e^{\mathrm i\tau}q\), with coefficients bounded by \(c_Qe^{-\gamma_Q\operatorname{diam}}\), where \(\operatorname{diam}\) is the diameter of the set of the sites in the monomial. Then \(\varepsilon_0\) depends also on \(\gamma_Q\), and \(C,c,A_0\) depend also on \(D,c_Q,\gamma_Q\). See the remark in Section 2.5.

4. The condition \(M>4d\) is (1.8) with \(p=5\) and the exponent \(\varsigma>2d\) of Lemma 5, i.e. of the lower bound for the numbers \(\lambda_{j_1}+\lambda_{j_2}-\lambda_{j_3}-\lambda_{j_4}\) which is valid for almost every \(\vartheta\) (Section 2.4). We do not claim that \(4d\) is optimal.

### 1.3 Limit-periodic potentials

A function \(V:\mathbb Z^d\to\mathbb R\) is *limit-periodic* if it is a uniform limit of periodic functions. Let \(g_n(\rho)\), \(n\ge1\), \(\rho\in(\mathbb Z/2^n\mathbb Z)^d\), be independent random variables with the uniform distribution on \([0,1]\), and

\[ \mathsf E_x=\sum_{n\ge1}2^{-n^3}g_n(x\bmod2^n)\qquad(x\in\mathbb Z^d). \tag{1.5}\]

**Theorem 2.** *With probability one \(\mathsf E\) has the following property. For all \(M>0\) and \(b_*\ge1\) there is \(\varepsilon_0>0\) such that for every \(\varepsilon\in[-\varepsilon_0,\varepsilon_0]\) there is a limit-periodic \(V\) with \(\|V-\mathsf E\|_\infty\le C_{\mathsf E}\varepsilon^2\), such that*

*(1) the operator \((Hq)_x=V_xq_x+\varepsilon\sum_{|y-x|_1=1}q_y\) has the eigenvalues \(\lambda_j=\mathsf E_j\) \((j\in J)\), with an orthonormal basis of eigenfunctions \(\varphi_j\), \(|\varphi_j(x)-\delta_{jx}|\le C_{\mathsf E}|\varepsilon|e^{-|x-j|}\);*

*(2) there are \(C\ge1\) and \(c,A_0\in(0,1)\), which depend only on \(d,\mathsf E,M,b_*,\varepsilon\), such that for \(1\le|b_x|\le b_*\) and \(0<A\le A_0\) all statements of Theorem 1 are true for the equation*

\[ \mathrm i\dot q_x=V_xq_x+\varepsilon\sum_{|y-x|_1=1}q_y+b_x|q_x|^2q_x\qquad(x\in J) \tag{1.6}\]

*in place of (1.3). If \(M\le d\), the space \(\ell^2(J)\) has to be replaced by the space \(c_0(J)\) of the sequences which tend to \(0\).*

Part (1) is an application of a theorem of J. Pöschel. For \(M\le d\) we have \(\sum_x|q_x^0|^2=\infty\) for all \(z\).

### 1.4 The general theorem

Let \(\lambda\in\mathbb R^J\) be arbitrary (not necessarily bounded), and let

\[ P(u,\bar u)=\sum_{(\mathbf a,\mathbf a')}P_{\mathbf a\mathbf a'}u^{\mathbf a}\bar u^{\mathbf a'},\qquad u^{\mathbf a}=\prod_ju_j^{\mathbf a_j}, \]

be a formal sum over pairs of finitely supported \(\mathbf a,\mathbf a'\in\mathbb N_0^J\) with \(4\le|\mathbf a|+|\mathbf a'|\le D\). Let \(\operatorname{supp}(\mathbf a,\mathbf a')=\{j:\mathbf a_j+\mathbf a_j'\ne0\}\). \(P\) is called *gauge invariant* if \(P_{\mathbf a\mathbf a'}=0\) for \(|\mathbf a|\ne|\mathbf a'|\). The system is

\[ \mathrm i\dot u_j=\lambda_ju_j+\frac{\partial P}{\partial\bar u_j}(u,\bar u)\qquad(j\in J). \tag{1.7}\]

*Assumptions.* Let \(c_0,b_*\ge1\), \(b_0,\gamma\in(0,1]\), \(p\in\mathbb N\), \(p\ge4\), \(\varsigma\ge0\), and let \(\Omega:[0,\infty)\to[1,\infty)\) be nondecreasing with \(\lim_{r\to\infty}r^{-1}\log\Omega(r)=0\).

* (P) \(P_{\mathbf a'\mathbf a}=\overline{P_{\mathbf a\mathbf a'}}\) and \(|P_{\mathbf a\mathbf a'}|\le c_0e^{-\gamma\operatorname{diam}\operatorname{supp}(\mathbf a,\mathbf a')}\).
* (T) The part of \(P\) of degree \(4\) with \(\mathbf a=\mathbf a'\) is \(\frac12\sum_{i,j}B_{ij}|u_i|^2|u_j|^2\) with a real symmetric matrix \(B\), \(b_0\le|B_{jj}|\le b_*\) and \(\sum_{i\ne j}|B_{ij}|\le\frac18b_0\) for all \(j\).
* (N) \(|l\cdot\lambda|\ge w_j^{-\varsigma}\,\Omega(\operatorname{diam}\operatorname{supp}l)^{-1}\) for all \(l\in\mathbb Z^J_{\rm fin}\) with \(1\le|l|\le p\) and all \(j\in\operatorname{supp}l\). If \(P\) is gauge invariant, this is required only for the \(l\) with \(\sum_jl_j=0\).

The initial value is \(u^0=Eq^0\), i.e. \(u_j^0=\sum_xE_{jx}q_x^0\), with (1.1) and a complex matrix \(E\) with

* (E) \(|E_{jx}-\delta_{jx}|\le\varepsilon_1e^{-\gamma|j-x|}\) \((j,x\in J)\).

**Theorem 3.** *Let \(d,D,c_0,\gamma,b_0,b_*,p,\varsigma,\Omega,M\) be given with*

\[ M>\frac{4d}{p-3}+\varsigma . \tag{1.8}\]

*There is \(\varepsilon_1>0\), which depends only on \(d,\gamma,b_0,b_*,M\), and there are \(C\ge1\) and \(c,A_0\in(0,1)\), which depend only on the given quantities, such that the following is true. Let \(\lambda,P,E\) satisfy (P), (T), (N), (E), and let \(0<A\le A_0\). For all \(z\) outside of a set of \(\mathbf m\)-measure at most \(CA^c\) we have \(u_j^0\ne0\) for all \(j\), and there are \(\omega\in\mathbb R^J\), \(\mathsf x\in\mathbb T^J\) and functions \(g_j:\mathbb T^J\to\mathbb C\), for which the map*

\[ K:\mathbb T^J\to\mathbb C^J,\qquad K_j(\theta)=|u_j^0|\,e^{-\mathrm i\theta_j}\bigl(1+g_j(\theta)\bigr), \]

*satisfies:*

*(i) for every \(\theta\in\mathbb T^J\) the function \(t\mapsto K(\theta+t\omega)\), \(t\in\mathbb R\), is a solution of (1.7), and \(K(\mathsf x)=u^0\). The function \(u(t)=K(\mathsf x+t\omega)\) is the only solution with \(u(0)=u^0\) which is bounded in \(j\), locally uniformly in \(t\);*

*(ii) \(l\cdot\omega\ne0\) for all \(l\in\mathbb Z^J_{\rm fin}\setminus\{0\}\), and \(\bigl|\omega_j-\lambda_j-\sum_iB_{ij}|u_i^0|^2\bigr|\le a_j^{1+c}\) for all \(j\);*

*(iii) \(g_j(\theta)=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}\), \(l\in\mathbb Z^J_{\rm fin}\), with \(\sum_l|g_{j,l}|e^{|l|/2}\le A^c\), and \(\sup_\theta\bigl||K_j(\theta)|^2/|u_j^0|^2-1\bigr|\le a_j^{\,c}\) for all \(j\);*

*(iv) \(K\) is a homeomorphism of \(\mathbb T^J\) onto \(K(\mathbb T^J)\), and every orbit in \(K(\mathbb T^J)\) is dense in it;*

*(v) every component of \(t\mapsto K(\theta+t\omega)\) is an almost periodic function.*

*Comments.* 1. *The numerology.* After the normal form of Section 5 the coupling between the actions and the angles has the degree \(p+1=2r+2\), \(r=\frac{p-1}2\). For systems without any non-resonance condition, whose coupling has the degree \(2r+2\) from the beginning, the corresponding condition is \(M>\frac{2d}{r-1}=\frac{4d}{p-3}\) ([E], Theorem 1), and there it is sharp for integers \(r\ge2\) ([E], Proposition 1). So (1.8) is this condition with a loss due to the small divisors of \(\lambda\).

2. If (N) holds for every \(p\) with \(\varsigma=0\) (and \(\Omega\) depending on \(p\)), then every \(M>0\) is admitted. This is used for Theorem 2.

3. Non-resonance conditions are required only for \(|l|\le p\). There may be exact resonances \(l\cdot\lambda=0\) with \(|l|>p\). The frequencies \(\omega\) are made non-resonant by the amplitudes, i.e. by the term \(\sum_iB_{ij}|u_i^0|^2\).

## 2. The Maryland model: proof of Theorem 1 from Theorem 3

In this section \(C_d\) denotes constants which depend only on \(d\), and \(C\) constants which depend only on \(d\) and \(\alpha\). Let \(\mathbf T\) be the operator \((\mathbf Tq)_x=\sum_{|y-x|_1=1}q_y\), \(t(k)=2\sum_{i=1}^d\cos2\pi k_i\), and \(\mathbb T_1=\mathbb R/\mathbb Z\).

### 2.1 Eigenvalues and eigenfunctions

For \(h\in\mathbb R\) let \(\operatorname{arccot}h=\arg(h+\mathrm i)\in(0,\pi)\); this is a decreasing function with the derivative \(-1/(1+h^2)\), and

\[ \frac{h+\mathrm i}{h-\mathrm i}=e^{2\mathrm i\operatorname{arccot}h}. \tag{2.1}\]

For \(E\in\mathbb R\) let

\[ \mathcal N_\varepsilon(E)=\frac1\pi\int_{\mathbb T_1^d}\operatorname{arccot}(\varepsilon t(k)-E)\,dk . \]

\(\mathcal N_\varepsilon\) is an increasing bijection of \(\mathbb R\) onto \((0,1)\). For \(\phi\in\mathbb R\setminus(\frac12+\mathbb Z)\) let \(\Lambda_\varepsilon(\phi)\) be the number with

\[ \mathcal N_\varepsilon(\Lambda_\varepsilon(\phi))\equiv\tfrac12+\phi\pmod1 . \tag{2.2}\]

\(\Lambda_\varepsilon\) has the period \(1\), and \(\Lambda_0(\phi)=\tan\pi\phi\), since \(\operatorname{arccot}(-E)=\frac\pi2+\arctan E\).

**Lemma 1.** *There are \(\varepsilon_2>0\) and \(C_1\), depending only on \(d,\alpha\), such that for \(|\varepsilon|\le\varepsilon_2\) and all \(\vartheta\) with \(\vartheta+\alpha\cdot x\notin\frac12+\mathbb Z\) \((x\in J)\) the operator \(H_{\varepsilon,\vartheta}=\varepsilon\mathbf T+\tan\pi(\vartheta+\alpha\cdot x)\) has the pairwise different eigenvalues \(\lambda_j=\Lambda_\varepsilon(\vartheta+\alpha\cdot j)\), \(j\in J\), and an orthonormal basis of eigenfunctions \(\varphi_j\), \(H_{\varepsilon,\vartheta}\varphi_j=\lambda_j\varphi_j\), with \(|\varphi_j(x)-\delta_{jx}|\le C_1|\varepsilon|e^{-|x-j|_1/2}\).*

This is the explicit solution of the Maryland model by the Cayley transform. We give the short proof, because the estimate of \(\varphi_j\) uniformly in the energy is needed.

*Proof.* Let \(|\varepsilon|\le\frac1{8d}\), \(E\in\mathbb R\), and \(\chi_E(k)=\operatorname{arccot}(\varepsilon t(k)-E)-\operatorname{arccot}(-E)\), i.e.

\[ \chi_E(k)=-\int_0^1\frac{\varepsilon t(k)}{1+(\mathsf s\varepsilon t(k)-E)^2}\,d\mathsf s . \tag{2.3}\]

For complex \(k\) with \(|\mathrm{Im}\,k_i|\le\frac1{2\pi}\) we have \(|t(k)|\le2d\cosh1\le4d\), so \(|\varepsilon t(k)|\le\frac12\). For \(w=\mathsf s\varepsilon t-E\) then \(|\mathrm{Im}\,w|\le\frac12\) and \(|1+w^2|=|w+\mathrm i||w-\mathrm i|\ge1-(\mathrm{Im}\,w)^2\ge\frac34\). So \(\chi_E\) is holomorphic in this domain, periodic, and \(|\chi_E|\le6d|\varepsilon|\). Its Fourier coefficients satisfy \(|\hat\chi_E(n)|\le6d|\varepsilon|e^{-|n|_1}\), \(n\in\mathbb Z^d\). Let \(\psi_E\) be the function with the Fourier coefficients

\[ \hat\psi_E(0)=0,\qquad\hat\psi_E(n)=\frac{-2\hat\chi_E(n)}{1-e^{-2\pi\mathrm in\cdot\alpha}}\quad(n\ne0),\qquad\text{so that}\quad\psi_E(k)-\psi_E(k-\alpha)=-2\bigl(\chi_E(k)-\hat\chi_E(0)\bigr). \tag{2.4}\]

As \(|1-e^{-2\pi\mathrm in\cdot\alpha}|=2|\sin\pi n\cdot\alpha|\ge4\|n\cdot\alpha\|\), (1.2) shows that \(\psi_E\) is holomorphic for \(|\mathrm{Im}\,k_i|<\frac1{2\pi}\), and \(|\psi_E|\le C|\varepsilon|\) for \(|\mathrm{Im}\,k_i|\le\frac1{4\pi}\), uniformly in \(E\). For real \(k\) it is real.

Let \(j\in J\), \(E=\lambda_j\), and

\[ \varphi_j(x)=\varrho_j\int_{\mathbb T_1^d}G_j(k)e^{2\pi\mathrm ik\cdot(x-j)}dk,\qquad G_j(k)=e^{\mathrm i\psi_E(k)}\Bigl(1-\frac{\varepsilon t(k)}{E+\mathrm i}\Bigr)^{-1},\qquad\varrho_j=\Bigl(\int_{\mathbb T_1^d}|G_j(k)|^2dk\Bigr)^{-1/2}. \]

For small \(|\varepsilon|\) we have \(|\varrho_jG_j-1|\le C|\varepsilon|\) for \(|\mathrm{Im}\,k_i|\le\frac1{4\pi}\). Shifting the integration to \(\mathrm{Im}\,k_i=\pm\frac1{4\pi}\) we get the estimate of \(\varphi_j\) in the lemma. By construction \(\sum_x|\varphi_j(x)|^2=1\).

*Eigenfunctions.* Let \(z_x=e^{2\pi\mathrm i(\vartheta+\alpha\cdot x)}\), \(z_x\ne-1\). Then \(\tan\pi(\vartheta+\alpha\cdot x)=\mathrm i\frac{1-z_x}{1+z_x}\). Multiplying the equation \((\varepsilon\mathbf T-E)\varphi+\mathrm i\frac{1-z}{1+z}\varphi=0\) by \(1+z_x\) we see that it is equivalent to

\[ (\varepsilon\mathbf T-E+\mathrm i)\varphi=-z\,w,\qquad w=(\varepsilon\mathbf T-E-\mathrm i)\varphi . \tag{2.5}\]

\(\varphi_j\) is, up to a constant factor, \(\int\hat\varphi(k)e^{2\pi\mathrm ik\cdot x}dk\) with \(\hat\varphi(k)=e^{-2\pi\mathrm ik\cdot j+\mathrm i\psi_E(k)}(\varepsilon t(k)-E-\mathrm i)^{-1}\). Hence \(w=\int\hat w(k)e^{2\pi\mathrm ik\cdot x}dk\) with \(\hat w(k)=e^{-2\pi\mathrm ik\cdot j+\mathrm i\psi_E(k)}\), and by (2.1) the function \((\varepsilon\mathbf T-E+\mathrm i)\varphi\) is represented in the same way by \(e^{2\mathrm i\operatorname{arccot}(\varepsilon t(k)-E)}\hat w(k)\), while \(z_xw(x)\) is represented by \(e^{2\pi\mathrm i\vartheta}\hat w(k-\alpha)\). So (2.5) is

\[ 2\operatorname{arccot}(\varepsilon t(k)-E)-2\pi k\cdot j+\psi_E(k)\equiv\pi+2\pi\vartheta-2\pi(k-\alpha)\cdot j+\psi_E(k-\alpha)\pmod{2\pi}, \]

that is \(2\chi_E(k)+2\operatorname{arccot}(-E)+\psi_E(k)-\psi_E(k-\alpha)\equiv2\pi(\frac12+\vartheta+\alpha\cdot j)\). By (2.4) the left hand side is equal to \(2\operatorname{arccot}(-E)+2\hat\chi_E(0)=2\pi\mathcal N_\varepsilon(E)\), and the congruence is (2.2) for \(\phi=\vartheta+\alpha\cdot j\).

*Basis.* For \(i\ne j\) \(\alpha\cdot(i-j)\notin\mathbb Z\) by (1.2), so \(\lambda_i\ne\lambda_j\). Since \(H_{\varepsilon,\vartheta}\) is self-adjoint and \(\varphi_j\in\ell^2\), \(\tan\pi(\vartheta+\alpha\cdot x)\varphi_j=\lambda_j\varphi_j-\varepsilon\mathbf T\varphi_j\in\ell^2\), the \(\varphi_j\) are orthonormal. So the matrix \(U=(\varphi_j(x))_{x,j}\) defines an isometry of \(\ell^2(J)\). By the estimate of \(\varphi_j\) and Schur's test \(\|U-1\|\le C|\varepsilon|<1\) for small \(|\varepsilon|\). So \(U\) is invertible, and the \(\varphi_j\) form a basis. ∎

### 2.2 The function \(\Lambda_\varepsilon\)

**Lemma 2.** *There is \(\varepsilon_3>0\), depending only on \(d\), such that for \(|\varepsilon|\le\varepsilon_3\) there is a holomorphic function \(\delta_\varepsilon\) on \(\{|\mathrm{Im}\,\phi|<\frac12\}\), real for real \(\phi\), with the period \(1\), with \(\delta_\varepsilon(\frac12)=0\), \(|\delta_\varepsilon|\le C_d\varepsilon^2\) and*

\[ \Lambda_\varepsilon(\phi)=\tan\pi\bigl(\phi+\delta_\varepsilon(\phi)\bigr)\qquad(\phi\in\mathbb R\setminus(\tfrac12+\mathbb Z)). \]

*Proof.* Let \(\phi\in(-\frac12,\frac12)\), \(E=\tan\pi\phi=\mathsf s_\phi/\mathsf c_\phi\) with \(\mathsf s_\phi=\sin\pi\phi\), \(\mathsf c_\phi=\cos\pi\phi\). Then \(\mathcal N_\varepsilon(E)=\frac12+\phi+\nu_\varepsilon(\phi)\) with \(\nu_\varepsilon(\phi)=\frac1\pi\int\chi_E\,dk\). Since \(\int t(k)dk=0\), we can subtract \(\varepsilon t/(1+E^2)\) from the integrand in (2.3). With \(1+E^2=\mathsf c_\phi^{-2}\) and \(1+(\mathsf s\varepsilon t-E)^2=\mathsf c_\phi^{-2}(1-2\mathsf s\varepsilon t\,\mathsf s_\phi\mathsf c_\phi+\mathsf s^2\varepsilon^2t^2\mathsf c_\phi^2)\) we obtain

\[ \nu_\varepsilon(\phi)=-\frac{\varepsilon^2\mathsf c_\phi^3}\pi\int_{\mathbb T_1^d}\int_0^1\frac{\mathsf s\,t(k)^2\,(2\mathsf s_\phi-\mathsf s\varepsilon t(k)\mathsf c_\phi)}{1-2\mathsf s\varepsilon t(k)\,\mathsf s_\phi\mathsf c_\phi+\mathsf s^2\varepsilon^2t(k)^2\mathsf c_\phi^2}\,d\mathsf s\,dk . \tag{2.6}\]

For small \(|\varepsilon|\) this is a holomorphic function for \(|\mathrm{Im}\,\phi|\le1\), bounded by \(C_d\varepsilon^2\), with the period \(1\) (if \(\phi\) is replaced by \(\phi+1\), both \(\mathsf s_\phi\) and \(\mathsf c_\phi\) change the sign), and \(\nu_\varepsilon(\frac12)=0\). By the contraction principle the equation \(\phi'+\nu_\varepsilon(\phi')=\phi\) has for \(|\mathrm{Im}\,\phi|<\frac12\) a unique solution \(\phi'=\phi+\delta_\varepsilon(\phi)\) with \(|\phi'-\phi|\le\frac14\); \(\delta_\varepsilon\) is holomorphic, periodic, bounded by \(C_d\varepsilon^2\), real for real \(\phi\), and \(\delta_\varepsilon(\frac12)=0\). Let \(\phi\in\mathbb R\setminus(\frac12+\mathbb Z)\), and \(\Lambda_\varepsilon(\phi)=\tan\pi\phi'\) with \(\phi'\in(-\frac12,\frac12)\). By (2.2) \(\phi'+\nu_\varepsilon(\phi')\equiv\phi\) mod \(1\), so \(\phi'\equiv\phi+\delta_\varepsilon(\phi)\) mod \(1\). ∎

By this lemma \(\Lambda_\varepsilon\) is a meromorphic function on \(\{|\mathrm{Im}\,\phi|<\frac12\}\). Its poles are the points of \(\frac12+\mathbb Z\), and they are simple.

**Lemma 3.** *Let \(\mathsf w_\varepsilon(\phi)=\cos^3(\pi\phi)\,(1,\Lambda_\varepsilon(\phi),\Lambda_\varepsilon'(\phi),\Lambda_\varepsilon''(\phi))\). For \(|\varepsilon|\le\varepsilon_4\), \(0<\varepsilon_4\le\varepsilon_3\) depending only on \(d\), and all \(\phi_1,\dots,\phi_4\in\mathbb R\)*

\[ \bigl|\det(\mathsf w_\varepsilon(\phi_1),\dots,\mathsf w_\varepsilon(\phi_4))\bigr|\ge\pi^3\prod_{i<i'}|\sin\pi(\phi_{i'}-\phi_i)|,\qquad|\mathsf w_\varepsilon(\phi_i)|\le C_d . \]

*Proof.* \(\mathsf w_\varepsilon\) is holomorphic for \(|\mathrm{Im}\,\phi|<\frac12\), because \(\Lambda_\varepsilon''\) has poles of order \(3\); and \(\mathsf w_\varepsilon(\phi+1)=-\mathsf w_\varepsilon(\phi)\). For \(\varepsilon=0\)

\[ \mathsf w_0=(\mathsf c_\phi^3,\ \mathsf c_\phi^2\mathsf s_\phi,\ \pi\mathsf c_\phi,\ 2\pi^2\mathsf s_\phi). \]

On the set of the \(\phi\) with \(|\mathrm{Im}\,\phi|\le\frac14\) and distance at least \(\frac18\) from \(\frac12+\mathbb Z\), Lemma 2 and Cauchy's estimates give \(|\mathsf w_\varepsilon-\mathsf w_0|\le C_d\varepsilon^2\). By the maximum principle in the discs of radius \(\frac18\) around the points of \(\frac12+\mathbb Z\) this holds for all \(\phi\) with \(|\mathrm{Im}\,\phi|\le\frac14\).

Since \(\mathsf c=\mathsf c^3+\mathsf c\mathsf s^2\) and \(\mathsf s=\mathsf s\mathsf c^2+\mathsf s^3\), column operations and the formula of Vandermonde give

\[ \Delta_0:=\det(\mathsf w_0(\phi_i))=2\pi^3\det(\mathsf c_i^3,\mathsf c_i^2\mathsf s_i,\mathsf c_i\mathsf s_i^2,\mathsf s_i^3)=2\pi^3\prod_{i<i'}(\mathsf c_i\mathsf s_{i'}-\mathsf s_i\mathsf c_{i'})=2\pi^3\prod_{i<i'}\sin\pi(\phi_{i'}-\phi_i). \]

Let \(\Delta_\varepsilon=\det(\mathsf w_\varepsilon(\phi_i))\) and \(\Sigma=\prod_{i<i'}\sin\pi(\phi_{i'}-\phi_i)\). If \(\phi_{i'}-\phi_i\in\mathbb Z\), two rows of \(\Delta_\varepsilon\) are equal up to the sign. So \(\mathcal Q=(\Delta_\varepsilon-\Delta_0)/\Sigma\) is holomorphic for \(|\mathrm{Im}\,\phi_i|\le\frac14\), and \(|\mathcal Q|\) has the period \(1\) in every variable. By the maximum principle, applied successively in the variables \(\phi_i\) in the strips \(|\mathrm{Im}\,\phi_i|\le\frac i{20}\), \(|\mathcal Q|\) is for real arguments not larger than its supremum over the set \(|\mathrm{Im}\,\phi_i|=\frac i{20}\) \((i=1,\dots,4)\). There \(|\sin\pi(\phi_{i'}-\phi_i)|\ge\sinh(\pi|\mathrm{Im}(\phi_{i'}-\phi_i)|)\ge\sinh\frac\pi{20}\), so \(|\mathcal Q|\le C_d\varepsilon^2\). For small \(|\varepsilon|\) it follows that \(|\Delta_\varepsilon|\ge(2\pi^3-C_d\varepsilon^2)|\Sigma|\ge\pi^3|\Sigma|\). ∎

### 2.3 Combinations of eigenvalues

**Lemma 4.** *Let \(|\varepsilon|\le\varepsilon_4\), \(2\le m\le4\), \(\beta_1,\dots,\beta_m\in\mathbb R\), \(\rho=\min_{i\ne i'}\|\beta_i-\beta_{i'}\|>0\), let \(l_1,\dots,l_m\) be integers different from \(0\) with \(\sum_il_i=0\), \(\sum_i|l_i|\le5\), and*

\[ f(\phi)=\sum_{i=1}^ml_i\Lambda_\varepsilon(\phi+\beta_i). \]

*(a) If no \(\phi+\beta_i\) belongs to \(\frac12+\mathbb Z\), then \(\max_{0\le k\le2}|f^{(k)}(\phi)|\ge c_d\,\rho^6\).*

*(b) For \(0<\eta\le1\) the set \(\{\phi\in[0,1]:|f(\phi)|\le\eta\}\) has at most the measure \(C_d\,\rho^{-13}\eta^{1/2}\).*

*Here \(c_d,C_d>0\) depend only on \(d\).*

*Proof.* (a) Let \(\phi_i=\phi+\beta_i\) for \(i\le m\). If \(m<4\), choose \(\phi_i\), \(m<i\le4\), such that \(\|\phi_i-\phi_{i'}\|\ge\frac1{10}\) for \(i'<i\), and put \(l_i=0\) for these \(i\). (The condition excludes a set of measure at most \(\frac35\) in \([0,1]\).) We may also assume \(\cos\pi\phi_i\ne0\) for all \(i\). Then

\[ \sum_{i=1}^4\frac{l_i}{\cos^3\pi\phi_i}\,\mathsf w_\varepsilon(\phi_i)=\Bigl(\sum_il_i,\,f(\phi),\,f'(\phi),\,f''(\phi)\Bigr)=(0,f(\phi),f'(\phi),f''(\phi)). \]

By Cramer's rule \(l_1\cos^{-3}(\pi\phi_1)\Delta_\varepsilon\) is the determinant with the first row \((0,f,f',f'')\) and the rows \(\mathsf w_\varepsilon(\phi_i)\), \(i\ge2\). So \(|\Delta_\varepsilon|\le C_d\max_{k\le2}|f^{(k)}(\phi)|\). By Lemma 3 and \(|\sin\pi t|\ge2\|t\|\) we have \(|\Delta_\varepsilon|\ge\pi^3(2\min(\rho,\frac1{10}))^6\ge c_d\rho^6\), as \(\rho\le\frac12\).

(b) We may assume that \(\varepsilon_4\) is so small that \(|\delta_\varepsilon'|\le\frac1{10}\) for \(|\mathrm{Im}\,\phi|\le\frac14\) (Lemma 2 and Cauchy's estimate). As \(\delta_\varepsilon\) vanishes on \(\frac12+\mathbb Z\), the distance of \(\phi+\delta_\varepsilon(\phi)\) to \(\frac12+\mathbb Z\) is for these complex \(\phi\) at least \(\frac9{10}\) of the distance of \(\phi\), hence \(|\Lambda_\varepsilon(\phi)|\le C_d/\operatorname{dist}(\phi,\frac12+\mathbb Z)\) for \(|\mathrm{Im}\,\phi|\le\frac14\). If \(D\) is the distance of \(\phi\in\mathbb R\) to \(\frac12+\mathbb Z\), the distance \(D'\) of \(\phi+\delta_\varepsilon(\phi)\) to \(\frac12+\mathbb Z\) satisfies \(\frac9{10}D\le D'\le\frac{11}{10}D\), and \(|\Lambda_\varepsilon(\phi)|=\cot\pi D'\).

*Near the poles.* Assume that \(\phi+\beta_i\) has a distance \(D\le\rho/40\) from \(\frac12+\mathbb Z\) for some \(i\). Then \(|\Lambda_\varepsilon(\phi+\beta_i)|\ge\cot(\frac{11\pi\rho}{400})\ge\frac{11}\rho\), because \(\tau\cot\tau\ge0.99\) for \(0<\tau\le\frac{11\pi}{800}\). For \(i'\ne i\) the distance of \(\phi+\beta_{i'}\) to \(\frac12+\mathbb Z\) is at least \(\frac{39}{40}\rho\), so \(|\Lambda_\varepsilon(\phi+\beta_{i'})|\le(\pi\cdot\frac9{10}\cdot\frac{39}{40}\rho)^{-1}\le\frac{0.4}\rho\). Since \(\sum_{i'\ne i}|l_{i'}|\le4\), \(|f(\phi)|\ge\frac{11-1.6}\rho>1\ge\eta\).

*Away from the poles.* Let \(\mathcal S\) be the set of the \(\phi\in[0,1]\) for which all \(\phi+\beta_i\) have at least the distance \(\rho/40\) from \(\frac12+\mathbb Z\). It is a union of at most \(5\) intervals, and by Cauchy's estimates \(|f^{(k)}|\le C_d\rho^{-k-1}\le C_d\rho^{-4}\) on \(\mathcal S\) for \(k\le3\). Divide \(\mathcal S\) into at most \(C_d\rho^{-10}\) intervals of length at most \(c'\rho^{10}\). If \(c'\) is a small constant depending only on \(d\), then by (a) on every such interval \(\mathcal I\) there is \(k\in\{0,1,2\}\) with \(|f^{(k)}|\ge\mu:=\frac12c_d\rho^6\) on \(\mathcal I\). If \(k=0\), then \(|f|\le\eta\) is possible only for \(\eta\ge\mu\), and then \(|\mathcal I|\le c'\rho^{10}(\eta/\mu)^{1/2}\). If \(k=1\), then \(|\{\phi\in\mathcal I:|f|\le\eta\}|\le\min(2\eta/\mu,c'\rho^{10})\le(2c'\rho^{10}\eta/\mu)^{1/2}\). If \(k=2\), this measure is at most \(6(\eta/\mu)^{1/2}\) (the set where \(|f'|\le(\eta\mu)^{1/2}\) is an interval of length at most \(2(\eta/\mu)^{1/2}\), and on the at most two remaining intervals \(f\) is monotone with \(|f'|\ge(\eta\mu)^{1/2}\)). In all cases it is at most \(C_d\rho^{-3}\eta^{1/2}\), and the sum over all \(\mathcal I\) is at most \(C_d\rho^{-13}\eta^{1/2}\). ∎

### 2.4 The non-resonance condition

**Lemma 5.** *Let \(|\varepsilon|\le\min(\varepsilon_2,\varepsilon_4)\). For all \(\vartheta\in\mathbb R\) outside of a null set, which depends only on \(\varepsilon,\alpha\), the following is true for every \(\varsigma>2d\): there are \(C_\vartheta\ge1\) and \(\mathsf q\in\mathbb N\) such that the numbers \(\lambda_j=\Lambda_\varepsilon(\vartheta+\alpha\cdot j)\) satisfy*

\[ |l\cdot\lambda|\ge C_\vartheta^{-1}w_j^{-\varsigma}(1+\operatorname{diam}\operatorname{supp}l)^{-\mathsf q}\qquad\text{for all }l\in\mathbb Z^J_{\rm fin},\ 1\le|l|\le5,\ \textstyle\sum_il_i=0,\ j\in\operatorname{supp}l . \]

*So (N) holds with \(p=5\) for gauge invariant \(P\).* (\(C_\vartheta\) depends also on \(\varsigma\), \(\mathsf q\) only on \(d\) and \(\sigma_\alpha\).)

*Proof.* It is sufficient to consider \(\vartheta\in[0,1]\) and one \(\varsigma>2d\); then take the union of the null sets for a sequence \(\varsigma_i\downarrow2d\). As \(\sum l_i=0\), \(|l|\) is even, so \(|l|\in\{2,4\}\) and \(\operatorname{supp}l\) has \(m\in\{2,3,4\}\) elements \(j_1=j,j_2,\dots,j_m\). Let \(R=\operatorname{diam}\operatorname{supp}l\). We have \(l\cdot\lambda=f(\vartheta+\alpha\cdot j)\) with \(f\) as in Lemma 4, \(\beta_i=\alpha\cdot(j_i-j)\), and \(\rho\ge c_\alpha R^{-\sigma_\alpha}\) by (1.2). So

\[ \bigl|\{\vartheta\in[0,1]:|l\cdot\lambda|\le\eta\}\bigr|\le C(1+R)^{13\sigma_\alpha}\eta^{1/2}\qquad(0<\eta\le1). \]

For \(\eta=w_j^{-\varsigma}(1+R)^{-\mathsf q}\) the sum of these bounds over all \(j\) and all \(l\) with \(j\in\operatorname{supp}l\) is at most \(C\sum_jw_j^{-\varsigma/2}\sum_R(1+R)^{3d+13\sigma_\alpha-\mathsf q/2}<\infty\), if \(\mathsf q\) is large. By the lemma of Borel and Cantelli for almost every \(\vartheta\) the inequality \(|l\cdot\lambda|\ge w_j^{-\varsigma}(1+R)^{-\mathsf q}\) fails only for finitely many pairs \((l,j)\). For each \(l\) the set \(\{l\cdot\lambda=0\}\) is a null set (\(\eta\to0\)). ∎

### 2.5 From the eigenfunctions to the sites

**Proposition 1.** *Let \(C_1,b_*\ge1\), \(\gamma_1\in(0,1]\), \(p\ge4\), \(\varsigma\ge0\), \(\Omega\) as in Section 1.4 and \(M>\frac{4d}{p-3}+\varsigma\). There is \(\varepsilon_0>0\), depending only on \(d,C_1,\gamma_1,b_*,M\), with the following property. Let \(|\varepsilon|\le\varepsilon_0\), \(V\in\mathbb R^J\), and let \(U=(U_{xj})_{x,j\in J}\) be a unitary matrix on \(\ell^2(J)\) and \(\lambda\in\mathbb R^J\) such that*

\[ |U_{xj}-\delta_{xj}|\le C_1|\varepsilon|e^{-\gamma_1|x-j|},\qquad V_xU_{xj}+\varepsilon\sum_{|y-x|_1=1}U_{yj}=\lambda_jU_{xj}\qquad(x,j\in J). \tag{2.7}\]

*Let \(\lambda\) satisfy (N) for the \(l\) with \(\sum l_j=0\). Then the statements of Theorem 1 (from "There are \(C\ge1\)" on) are true for the equation (1.6), with \(\varphi_j(x)=U_{xj}\), and with \(c_0(J)\) in place of \(\ell^2(J)\) if \(M\le d\). The constants \(C,c,A_0\) depend only on \(d,C_1,\gamma_1,b_*,p,\varsigma,\Omega,M\).*

*Proof.* We put \(q=Uu\), i.e. \(q_x=\sum_jU_{xj}u_j\), and

\[ P(u,\bar u)=\tfrac12\sum_xb_x\Bigl|\sum_jU_{xj}u_j\Bigr|^4,\qquad E=U^*,\ E_{jx}=\overline{U_{xj}},\qquad\gamma=\tfrac12\gamma_1 . \]

*The assumptions of Theorem 3.* \(P\) is gauge invariant, \(D=4\). The coefficient of \(u_iu_{i'}\bar u_k\bar u_{k'}\) is bounded by \(Cb_*\sum_x|U_{xi}U_{xi'}U_{xk}U_{xk'}|\). As \(|U_{xj}|\le Ce^{-\gamma_1|x-j|}\) and the sum of the distances of \(x\) to two of the four points is at least their distance, this is at most \(Ce^{-\frac12\gamma_1\operatorname{diam}\{i,i',k,k'\}}\sum_xe^{-\frac12\gamma_1|x-i|}\le Ce^{-\gamma\operatorname{diam}\{i,i',k,k'\}}\). This is (P). The numbers \(B_{ij}\) in (T) are those of (1.4). Since \(U\) is unitary, \(\sum_i|U_{xi}|^2=1\) for every \(x\), and so

\[ \sum_{i\ne j}|B_{ij}|\le2b_*\sum_x|U_{xj}|^2(1-|U_{xj}|^2)\le2b_*\Bigl(\sum_{i\ne j}|U_{ji}|^2+\sum_{x\ne j}|U_{xj}|^2\Bigr)\le C\varepsilon^2\le\tfrac1{16}, \]

if \(|\varepsilon|\) is small, and \(\frac12\le|b_j||U_{jj}|^4-b_*\sum_{x\ne j}|U_{xj}|^4\le|B_{jj}|\le b_*\sum_x|U_{xj}|^4\le b_*\). So (T) holds with \(b_0=\frac12\). (E) holds, if \(C_1|\varepsilon|\le\varepsilon_1(d,\gamma,\frac12,b_*,M)\). So Theorem 3 applies, and we obtain \(\omega,\mathsf x,K\) for \(u^0=U^*q^0\). We put

\[ \mathcal K(\theta)=UK(\theta),\qquad\mathcal K_x(\theta)=\sum_jU_{xj}K_j(\theta). \]

*(c)* By \(a_j\le(1+|x-j|)^Ma_x\) and (2.7) \(|u_x^0-q_x^0|\le C|\varepsilon|a_x^{1/2}\). By Theorem 3 (iii) \(|K_j|^2=|u_j^0|^2(1+O(a_j^c))\), so \(|K_j|\le Ca_j^{1/2}\) and \(|\mathcal K_x(\theta)-K_x(\theta)|\le C|\varepsilon|a_x^{1/2}\). As \(\frac12a_x\le|q_x^0|^2\le a_x\), we obtain (c) for small \(\varepsilon\) (independently of \(p,\varsigma,\Omega\)) and small \(A\).

*(a)* Let \(u(t)=K(\theta+t\omega)\) and \(q=Uu\). By (2.7) \(|U_{xj}\lambda_j|\le|V_x||U_{xj}|+|\varepsilon|\sum_{|y-x|_1=1}|U_{yj}|\). So the series \(\sum_jU_{xj}\dot u_j\) converges uniformly in \(t\), and

\[ \mathrm i\dot q_x=\sum_jU_{xj}\lambda_ju_j+\sum_jU_{xj}\frac{\partial P}{\partial\bar u_j}=V_xq_x+\varepsilon\sum_{|y-x|_1=1}q_y+\sum_y\Bigl(\sum_jU_{xj}\overline{U_{yj}}\Bigr)b_y|q_y|^2q_y . \]

The bracket is \(\delta_{xy}\). So \(q\) is a solution of (1.6). As \(UU^*=1\) and the entries decay exponentially, \(\mathcal K(\mathsf x)=UU^*q^0=q^0\), also if \(q^0\notin\ell^2(J)\). For the uniqueness let \(q,q'\) be solutions on \([-\tau,\tau]\) with \(q(0)=q'(0)\) and \(|q_x|,|q_x'|\le X\). The functions \(e^{\mathrm iV_xt}(q_x-q'_x)\) have derivatives which are bounded by \((2d|\varepsilon|+3b_*X^2)\sup_y|q_y-q_y'|\). So \(\sup_x|q_x(t)-q_x'(t)|=0\) by Gronwall's lemma.

*(b)* Every component of \(\mathcal K\) is a uniformly convergent series of continuous functions, and \(|\mathcal K_x(\theta)|^2\le2a_x\). So \(\mathcal K\) is a continuous map into \(\ell^2(J)\) if \(M>d\), and into \(c_0(J)\) for every \(M>0\). \(\mathcal K(\theta)=\mathcal K(\theta')\) implies \(K(\theta)=U^*\mathcal K(\theta)=K(\theta')\) and \(\theta=\theta'\). Since \(l\cdot\omega\ne0\) for \(l\ne0\), \(\{\theta+t\omega\}\) is dense in \(\mathbb T^J\) by Kronecker's theorem. A continuous function on the compact group \(\mathbb T^J\), evaluated along \(t\mapsto\mathsf x+t\omega\), is almost periodic.

*(d)* \(U^*q(t)=u(t)\), and (d) is contained in Theorem 3 (ii), (iii). ∎

*Remark.* Let \(Q\) be as in Comment 3 after Theorem 1. Then \(P(u,\bar u)=\frac12\sum_xb_x|(Uu)_x|^4+Q(Uu,\overline{Uu})\) satisfies (P) with \(\gamma=\frac12\min(\gamma_1,\gamma_Q)\): the coefficient of a monomial with the sites \(j_1,\dots,j_n\) is bounded by \(C\sum_{x_1,\dots,x_n}e^{-\gamma_Q\operatorname{diam}\{x_i\}}\prod_ie^{-\gamma_1|x_i-j_i|}\), and \(\operatorname{diam}\{j_i\}\le\operatorname{diam}\{x_i\}+2\max_i|x_i-j_i|\), which gives the exponential decay with the rate \(\frac12\min(\gamma_1,\gamma_Q)\) and a convergent sum. (T) concerns only the quartic part. The rest of the proof is the same, and \(\partial Q/\partial\bar q_x\) is Lipschitz on \(\{\sup|q_y|\le X\}\) in the supremum norm, with a constant depending on \(d,D,c_Q,\gamma_Q,X\), since at most \(C(1+r)^{(D-1)d}\) monomials of diameter \(r\) contain \(x\).

### 2.6 Proof of Theorem 1

Let \(M>4d\). Choose \(\varsigma\) with \(2d<\varsigma<M-2d\); this is possible, because \(M-2d>2d\). Then (1.8) holds with \(p=5\): \(\frac{4d}{p-3}+\varsigma=2d+\varsigma<M\). By Lemma 1 the matrix \(U_{xj}=\varphi_j(x)\) is unitary and satisfies (2.7) with \(V_x=\tan\pi(\vartheta+\alpha\cdot x)\), \(\gamma_1=\frac12\) (as \(|x|_1\ge|x|\)). By Lemma 5 (N) holds for all \(\vartheta\) outside of a null set which depends only on \(\varepsilon\) and \(\alpha\) (we include the countable set of the \(\vartheta\) with \(\vartheta+\alpha\cdot x\in\frac12+\mathbb Z\) for some \(x\)). So Theorem 1 follows from Proposition 1. The number \(\varepsilon_0\) depends only on \(d,\alpha,b_*,M\), and not on \(\vartheta\), as \(\varepsilon_0\) in Proposition 1 does not depend on \(\Omega\). ∎

## 3. Limit-periodic potentials: proof of Theorem 2 from Theorem 3

### 3.1 The non-resonance condition

**Lemma 6.** *With probability one the sequence (1.5) has the following property. For every \(p\ge2\) there is \(C_{\mathsf E,p}\) such that*

\[ |l\cdot\mathsf E|\ge\Omega_p(\operatorname{diam}\operatorname{supp}l)^{-1}\quad(l\in\mathbb Z^J_{\rm fin},\ 1\le|l|\le p),\qquad\Omega_p(r)=C_{\mathsf E,p}\,e^{30\log^3(2+r)} . \tag{3.1}\]

*So (N) holds for every \(p\) with \(\varsigma=0\).*

*Proof.* Fix \(p\). For \(n\in\mathbb N\) let \(S_n(l)=\sum_{m\le n}2^{-m^3}\sum_jl_jg_m(j\bmod2^m)\). If \(\operatorname{diam}\operatorname{supp}l<2^n\), the points of \(\operatorname{supp}l\) are pairwise different modulo \(2^n\). So under the condition that all \(g_m\), \(m<n\), are given, \(S_n(l)\) is the sum of a constant and of independent variables \(2^{-n^3}l_jg_n(j\bmod2^n)\), each of which has a density of at most \(2^{n^3}\). Hence the probability of \(|S_n(l)|\le\eta\) is at most \(2^{1+n^3}\eta\). \(S_n(l)\) depends only on the residues of the points \(j\in\operatorname{supp}l\) modulo \(2^n\) and on the numbers \(l_j\); so for the \(l\) with \(1\le|l|\le p\), \(\operatorname{diam}\operatorname{supp}l<2^n\) there are at most \((C_p2^{nd})^p\) different random variables \(S_n(l)\). With \(\eta_n=2^{-n^3-n^2}\) the probability that one of them has a modulus \(\le\eta_n\) is at most \(2(C_p2^{nd})^p2^{-n^2}\), and the sum over \(n\) is finite. So with probability one there is \(n_0\) such that \(|S_n(l)|>\eta_n\) for \(n\ge n_0\) and all these \(l\). The rest of the series is at most \(p\sum_{m>n}2^{-m^3}\le2p\,2^{-(n+1)^3}\le\frac12\eta_n\), if \(n_0\) is large enough. So

\[ |l\cdot\mathsf E|\ge\tfrac12\,2^{-n^3-n^2}\qquad\text{if }n\ge n_0,\ 1\le|l|\le p,\ \operatorname{diam}\operatorname{supp}l<2^n . \]

For \(r=\operatorname{diam}\operatorname{supp}l\) take \(n=n_0+1+\lfloor\log_2(1+r)\rfloor\). Then \(n^3+n^2\le2n^3\le8(n_0+1)^3+8\log_2^3(1+r)\), and \(8\log2\,(\log2)^{-3}<30\). ∎

### 3.2 The potential

We use a theorem of J. Pöschel in the form in which it is quoted by D. Damanik and Z. Gan (arXiv:1207.5881v1, Definitions 3.1 and 3.2, Theorem 4.1, and arXiv:1003.1695v3 (3 May 2010), Theorem 5.1, p. 9; the assertion that \(\tilde D-D\) has its diagonal in \(\mathcal M\), which is needed here, is misprinted in the first source and correct in the second; the original paper was not available to us). Let \(\mathcal M\) be a translation invariant Banach algebra of real sequences on \(\mathbb Z^d\) which contains the constants. A function \(\mathcal Q:[0,\infty)\to[1,\infty)\) is an *approximation function* if \(\mathsf q(t)=t^{-4}\sup_{x\ge0}\mathcal Q(x)e^{-tx}\) and \(\inf\prod_{i\ge0}\mathsf q(t_i)^{2^{-i-1}}\) (the infimum over the sequences \(t\ge t_0\ge t_1\ge t_2\ge\dots\ge0\) with \(\sum_{i\ge0}t_i\le t\)) are finite for all \(t>0\). For matrices \(\mathcal A=(\mathcal A_{i,j})\) let \(\|\mathcal A\|_s=\sup_k\|(\mathcal A_{i,i+k})_i\|_{\mathcal M}e^{|k|s}\). The theorem says: *Let \(D\) be the diagonal matrix with the diagonal \(\mathsf E\in\mathcal M\), and let \(\mathsf E\) be distal for \(\mathcal M\), i.e. \(|\mathsf E_i-\mathsf E_{i+k}|\ge\mathcal Q(|k|)^{-1}\) for all \(i\) and \(k\ne0\) with an approximation function \(\mathcal Q\). If \(\|\mathcal P\|_s\) is small enough (depending on \(d,s,\sigma,\mathcal Q\)), \(0<\sigma\le\min(1,\frac s2)\), there are a diagonal matrix \(\tilde D\) with diagonal in \(\mathcal M\) and an invertible \(\mathcal U\) with \(\mathcal U^{-1}(\tilde D+\mathcal P)\mathcal U=D\), \(\|\mathcal U-1\|_{s-\sigma}\le C\|\mathcal P\|_s\) and \(\|\tilde D-D+[\mathcal P]\|_\infty\le C\|\mathcal P\|_s^2\), where \([\mathcal P]\) is the diagonal part of \(\mathcal P\).* (In general the condition "distal for \(\mathcal M\)" means that the sequences \((\mathsf E_i-\mathsf E_{i+k})^{-1}\) belong to \(\mathcal M\) and have at most the norm \(\mathcal Q(|k|)\).)

Let \(\mathcal M\) be the closure in \(\ell^\infty(\mathbb Z^d)\) of the set of the real sequences which are periodic with respect to \(2^n\mathbb Z^d\) for some \(n\). It is a translation invariant Banach algebra. If \(v\in\mathcal M\) and \(\inf|v_i|>0\), then \(1/v\in\mathcal M\). All elements of \(\mathcal M\) are limit-periodic, and \(\mathsf E\in\mathcal M\). By (3.1) with \(p=2\), \(l=\delta_i-\delta_{i+k}\), \(\mathsf E\) is distal with \(\mathcal Q=\Omega_2\). This is an approximation function: \(\sup_x\Omega_2(x)e^{-tx}\le C\exp(C\log^3(2+t^{-1}))\), and for \(t_i=2^{-i-1}t\) we have \(\log\mathsf q(t_i)\le C_t(1+i)^3\), so \(\sum_i2^{-i-1}\log\mathsf q(t_i)<\infty\).

We apply the theorem with \(\mathcal P=\varepsilon\mathbf T\), \(s=2\), \(\sigma=1\). We have \(\|\mathcal P\|_2=e^2|\varepsilon|\) and \([\mathcal P]=0\). For \(|\varepsilon|\le\varepsilon_{\mathsf E}\) we obtain a diagonal matrix with the diagonal \(V\in\mathcal M\), \(\|V-\mathsf E\|_\infty\le C_{\mathsf E}\varepsilon^2\), and a real matrix \(\mathcal U\) with \((V+\varepsilon\mathbf T)\,\mathcal U_{\cdot j}=\mathsf E_j\,\mathcal U_{\cdot j}\) and \(|\mathcal U_{xj}-\delta_{xj}|\le C_{\mathsf E}|\varepsilon|e^{-|x-j|}\). The columns of \(\mathcal U\) are eigenvectors of a bounded symmetric operator for pairwise different eigenvalues, hence orthogonal, and their norms are \(1+O(\varepsilon)\). Let \(U_{xj}=\mathcal U_{xj}/\|\mathcal U_{\cdot j}\|\). This is an isometry of \(\ell^2(J)\) with \(|U_{xj}-\delta_{xj}|\le C_{\mathsf E}'|\varepsilon|e^{-|x-j|}\), and for small \(|\varepsilon|\) it is invertible, hence unitary. This proves part (1) of Theorem 2 with \(\varphi_j(x)=U_{xj}\).

### 3.3 Proof of Theorem 2

Let \(\mathsf E\) have the property of Lemma 6. Given \(M>0\) and \(b_*\ge1\), choose \(p\ge4\) with \(M>\frac{4d}{p-3}\). \(U\) satisfies (2.7) with \(\lambda=\mathsf E\), \(\gamma_1=1\) and \(C_1=C_{\mathsf E}'\), and \(\lambda\) satisfies (N) with \(\varsigma=0\), \(\Omega=\Omega_p\). So part (2) follows from Proposition 1 for \(|\varepsilon|\le\min(\varepsilon_{\mathsf E},\varepsilon_0(d,C_{\mathsf E}',1,b_*,M))\). ∎

## 4. Scales and functions of logarithmic range

In Sections 4–10 the assumptions of Theorem 3 hold. \(C\) and \(c>0\) denote constants which depend only on the given quantities \(d,D,c_0,\gamma,b_0,b_*,p,\varsigma,\Omega,M\), and "\(A\) small" means \(0<A\le A_0\) with \(A_0\) depending only on these quantities. The number \(\varepsilon_1\) is fixed in (6.1). The letters \(\alpha\), \(E\), \(\rho\) have no longer the meaning of Sections 2 and 3.

### 4.1 The scales

Let \(s=\frac1{10}\), as in [A] and [D], and

\[ \beta=\frac\varsigma M,\qquad n_*=1+\frac{(p-3)(1-\beta)}4 . \]

By (1.8) \(\beta<1\) and \(M(n_*-1)=\frac{(p-3)(M-\varsigma)}4>d\). Fix \(\kappa\in(0,\frac18]\), \(\kappa\le\frac{1-\beta}4\), depending only on the given quantities, with

\[ M(n_*-1-3\kappa)>d . \tag{4.1}\]

In particular \(n_*>1+3\kappa\). For \(j\in J\) let

\[ \nu_j=a_j^{\,n_*-3\kappa},\qquad\tau_j=a_j^{\,n_*-2\kappa},\qquad I_j=a_j^{\,n_*-\kappa},\qquad\hat I_j=2^{-15}a_j, \]

\(m_0=\lfloor\frac\kappa{10}\log_2\frac1A\rfloor\) and \(g_{0,j}=2^{-m_0}/\tau_j\). So \(I_j\le\tau_j\le\nu_j\le a_j\le A\), and

\[ A^{\kappa/10}\le2^{-m_0}\le2A^{\kappa/10},\qquad\tau_j\le2^{-m_0},\qquad1\le g_{0,j}\le\tau_j^{-1}. \tag{4.2}\]

\(\nu_j\) will be the lower bound for the divisors at the site \(j\), \(I_j\) the unit of the action variable, and \(2\tau_j\) the length of the edges of the boxes of parameters. The choice is explained by the relations

\[ I_j^2=\nu_jI_j\,a_j^{2\kappa},\qquad a_j^{2n_*}=\nu_jI_j\,a_j^{4\kappa},\qquad2n_*=\tfrac{p+1}2-\tfrac{p-3}2\beta,\qquad\sum_j\frac{\nu_j}{a_j}=\sum_ja_j^{\,n_*-1-3\kappa}\le CA^{n_*-1-3\kappa}. \tag{4.3}\]

The first one says that the twist, in the unit \(I_j\), is smaller than the divisors. The second one says the same of the coupling which remains after the first normal form; its size will be \(a_j^{2n_*}\). The last one will be the probability of a resonance.

*The relation \(\prec\).* For families \(X=(X_k)\), \(Y=(Y_k)\) of nonnegative numbers, \(X\prec Y\) (or \(X_k\prec Y_k\)) means: for every \(\delta>0\) there is a constant \(C_\delta\), depending only on \(\delta\), on the given quantities, and on the integers \(\ell,n,\dots\) which occur in the context, such that \(X_k\le C_\delta a_k^{-\delta}Y_k\) for all \(k\) and all \(A\in(0,1]\) (or all small \(A\)). In particular the constants do not depend on \(N\) (the size of the volume), on \(\lambda\) and on the parameters. If the families depend on further indices (sites, monomials, vectors \(l\)), the constants \(C_\delta\) do not depend on them. The relation is transitive, and compatible with finite sums, products, and with positive powers. Since \(a_k\le A\), \(X_k\prec a_k^x\) implies \(X_k\le a_k^{x'}\) for every \(x'<x\), if \(A\) is small.

### 4.2 Sets of logarithmic diameter

Let \(C_0\ge1\) be such that

\[ \tfrac1{20}\gamma C_0\ge3n_*+23+\tfrac{2d}M,\qquad\varrho_k=C_0\log\tfrac1{a_k}\quad(k\in J). \tag{4.4}\]

For \(\ell\in\mathbb N\) let \(\mathcal R_\ell\) be the set of the finite non-empty sets \(\mathsf A\subset J\) with \(\operatorname{diam}\mathsf A\le\ell\varrho_k\) for all \(k\in\mathsf A\). Non-empty subsets of elements of \(\mathcal R_\ell\) are elements of \(\mathcal R_\ell\). If \(\ell\) is fixed and \(A\) is small (depending also on \(\ell\)), the following is true.

* (R1) If \(j,k\in\mathsf A\in\mathcal R_\ell\), then \(a_j\le(1+\ell\varrho_k)^Ma_k\) and \(\varrho_j\le2\varrho_k\). So \(a_j^x\prec a_k^x\) for every \(x\in\mathbb R\).
* (R2) If \(\mathsf A,\mathsf A_1,\mathsf A_2,\dots\in\mathcal R_\ell\) (finitely many sets, their number is arbitrary) and \(\mathsf A\cap\mathsf A_i\ne\emptyset\) for all \(i\), then \(\mathsf A\cup\bigcup_i\mathsf A_i\in\mathcal R_{10\ell}\).
* (R3) The number of the \(j\in J\) with \(|j-k|\le\ell\varrho_k\) is \(\prec1\), and \(\Omega(\ell\varrho_k)\prec1\).

*Proof.* (R1) \(w_k\le w_j(1+|j-k|)\) gives the first inequality, and \(\log\frac1{a_j}\le\log\frac1{a_k}+M\log(1+\ell\varrho_k)\) if the roles of \(j,k\) are exchanged. For small \(A\) \(\log\frac1{a_k}\) is large, and the last term is at most \(\log\frac1{a_k}\). (R2) If \(k\in\mathsf A\), then with \(j\in\mathsf A\cap\mathsf A_i\) \(\operatorname{diam}\mathsf A_i\le\ell\varrho_j\le2\ell\varrho_k\), so the union has at most the diameter \(5\ell\varrho_k\). If \(k\in\mathsf A_i\), choose \(j\in\mathsf A\cap\mathsf A_i\); then the diameter is at most \(5\ell\varrho_j\le10\ell\varrho_k\). (R3) follows from \(\log\Omega(r)=o(r)\). ∎

Only finitely many values of \(\ell\) will occur, and they depend only on the given quantities. "\(A\) small" includes that (R1)–(R3) hold for them.

### 4.3 Polynomials

Let \(\Lambda=\Lambda_N=\{j\in J:|j|\le N\}\). For \(n\ge2\), \(\ell\ge1\) let \(\mathcal P_{n,\ell}\) be the set of the polynomials \(G=\sum G_{\mathbf a\mathbf a'}u^{\mathbf a}\bar u^{\mathbf a'}\) in \(u_j,\bar u_j\), \(j\in\Lambda\), which are homogeneous of degree \(n\), such that \(\operatorname{supp}(\mathbf a,\mathbf a')\in\mathcal R_\ell\) if \(G_{\mathbf a\mathbf a'}\ne0\). For \(x\in\mathbb R\) we write

\[ G\prec a^x\qquad\text{if}\qquad\max\{|G_{\mathbf a\mathbf a'}|:k\in\operatorname{supp}(\mathbf a,\mathbf a')\}\prec a_k^x\quad(k\in\Lambda). \]

The Poisson bracket is

\[ \{G,H\}=-\mathrm i\sum_{j\in\Lambda}\Bigl(\frac{\partial G}{\partial u_j}\frac{\partial H}{\partial\bar u_j}-\frac{\partial G}{\partial\bar u_j}\frac{\partial H}{\partial u_j}\Bigr),\qquad\mathrm{ad}_FG=\{G,F\}. \tag{4.5}\]

If \(H\) is real, \(\frac d{dt}G(u(t))=\{G,H\}(u(t))\) for the solutions of \(\mathrm i\dot u_j=\partial H/\partial\bar u_j\). With \(N_\lambda=\sum_{j\in\Lambda}\lambda_j|u_j|^2\) we have

\[ \{N_\lambda,u^{\mathbf a}\bar u^{\mathbf a'}\}=\mathrm i\bigl((\mathbf a-\mathbf a')\cdot\lambda\bigr)u^{\mathbf a}\bar u^{\mathbf a'}. \tag{4.6}\]

**Lemma 7.** *Let \(G\in\mathcal P_{n,\ell}\), \(H\in\mathcal P_{n',\ell'}\), \(G\prec a^x\), \(H\prec a^{x'}\). Then \(\{G,H\}\in\mathcal P_{n+n'-2,\,10(\ell+\ell')}\) and \(\{G,H\}\prec a^{x+x'}\).*

*Proof.* A monomial of \(\{G,H\}\) comes from a monomial of \(G\) and a monomial of \(H\) with a common site \(j\). Its support is contained in the union \(\mathsf A\) of the two supports, and \(\mathsf A\in\mathcal R_{10(\ell+\ell')}\) by (R2). Let \(k\in\mathsf A\). By (R3) the number of these pairs is \(\prec1\), since all sites of \(\mathsf A\) lie in the ball of radius \(10(\ell+\ell')\varrho_k\) around \(k\). By (R1) the coefficients are \(\prec a_j^x\prec a_k^x\) and \(\prec a_j^{x'}\prec a_k^{x'}\), and the differentiations give a factor of at most \(nn'\). ∎

### 4.4 Series

We use series in \((\theta,y,\eta)\). For \(\lambda=(l,m,\alpha)\in\mathbb Z^\Lambda\times\mathbb N_0^\Lambda\times\mathbb N_0^\Lambda\) let \(e_\lambda=e^{\mathrm il\cdot\theta}y^m\eta^\alpha\), \(|\lambda|=|l|+|m|+|\alpha|\), \(\operatorname{supp}\lambda=\{j:(l_j,m_j,\alpha_j)\ne0\}\), and \(\lambda\ni k\) means \(k\in\operatorname{supp}\lambda\). (From here on \(\lambda\) without an index is such a triple; the numbers \(\lambda_j\) are those of (1.7).) Let \(\mathcal F_\ell\) be the set of the series \(F=\sum_\lambda F_\lambda e_\lambda\) such that \(|l|\le\ell\) and \(\operatorname{supp}\lambda\in\mathcal R_\ell\) for all \(\lambda\ne0\) with \(F_\lambda\ne0\). For \(0\le\sigma\le2\) let

\[ \mathsf n_{k,\sigma}(F)=\Bigl(\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|}\Bigr)^{1/s}\qquad(k\in\Lambda). \tag{4.7}\]

For \(h=I\) or \(h=\hat I\) let \(\{F,G\}_h=\sum_jh_j^{-1}(\partial_{\theta_j}F\,\partial_{y_j}G-\partial_{y_j}F\,\partial_{\theta_j}G)\).

**Lemma 8.** *Let \(F\in\mathcal F_\ell\), \(G\in\mathcal F_{\ell'}\), \(\mathsf n_{k,\sigma}(F)\prec a_k^x\), \(\mathsf n_{k,\sigma}(G)\prec a_k^{x'}\), \(0<\delta\le1\), \(\delta\le\sigma\le2\). Then \(\{F,G\}_h\in\mathcal F_{10(\ell+\ell')}\) and \(\mathsf n_{k,\sigma-\delta}(\{F,G\}_h)\prec h_k^{-1}a_k^{x+x'}\) (with constants which depend also on \(\delta\)).*

*Proof.* We have \(\{F,G\}_h=\sum_jh_j^{-1}\sum_{\lambda\ni j,\,\mu\ni j}\mathrm i(l_jm_j'-m_jl_j')F_\lambda G_\mu\,y_j^{-1}e_{\lambda+\mu}\) with \(\lambda=(l,m,\alpha)\), \(\mu=(l',m',\alpha')\). The support of such a monomial is contained in \(\operatorname{supp}\lambda\cup\operatorname{supp}\mu\in\mathcal R_{10(\ell+\ell')}\). If it contains \(k\), then \(k\in\operatorname{supp}\lambda\), \(|j-k|\le\ell\varrho_k\), or \(k\in\operatorname{supp}\mu\), \(|j-k|\le\ell'\varrho_k\). As \(|l_jm_j'-m_jl_j'|\le|\lambda||\mu|\) and \(n^s\le n\le\frac4\delta e^{s\delta n}\) for \(n\in\mathbb N\), \(\mathsf n_{k,\sigma-\delta}(\{F,G\}_h)^s\) is at most

\[ \Bigl(\frac4\delta\Bigr)^2\Bigl[\mathsf n_{k,\sigma}(F)^s\sum_{|j-k|\le\ell\varrho_k}{}^{\!\!\!\!*}\,h_j^{-s}\mathsf n_{j,\sigma}(G)^s+\mathsf n_{k,\sigma}(G)^s\sum_{|j-k|\le\ell'\varrho_k}{}^{\!\!\!\!*}\,h_j^{-s}\mathsf n_{j,\sigma}(F)^s\Bigr], \]

where the star means that \(j\) and \(k\) belong to a common element of \(\mathcal R_\ell\), respectively \(\mathcal R_{\ell'}\). Now use (R1) and (R3). ∎

## 5. The first normal form

Let \(P^{(N)}\) be the sum of the terms of \(P\) with \(\operatorname{supp}(\mathbf a,\mathbf a')\subset\Lambda=\Lambda_N\), and \(H^{(N)}=N_\lambda+P^{(N)}\) on \(\mathbb C^\Lambda\). We write

\[ P^{(N)}=P^{\le}+P^>,\qquad P^{\le}=\sum_{n=4}^DP_n,\quad P_n\in\mathcal P_{n,1}, \]

where \(P^\le\) contains the terms with \(\operatorname{supp}(\mathbf a,\mathbf a')\in\mathcal R_1\), and \(P_n\) is its part of degree \(n\). By (P) \(P_n\prec1\) \((=a^0)\). Let \(K_1\) be the smallest integer with

\[ K_1\ge p,\qquad\tfrac1{10}K_1(1-\beta)\ge3n_*+23+\tfrac{2d}M,\qquad(K_1+1)(1-\beta)\ge n_*+2 . \tag{5.1}\]

If the flow \(\varphi_F^t\) of \(\mathrm i\dot u_j=\partial F/\partial\bar u_j\), \(F\) real, is defined for \(0\le t\le1\), Taylor's formula in \(t\) gives, by \(\frac d{dt}G\circ\varphi_F^t=(\mathrm{ad}_FG)\circ\varphi_F^t\),

\[ G\circ\varphi_F^1=\sum_{n=0}^{K_1}\frac1{n!}\mathrm{ad}_F^nG+\int_0^1\frac{(1-t)^{K_1}}{K_1!}(\mathrm{ad}_F^{K_1+1}G)\circ\varphi_F^t\,dt . \tag{5.2}\]

**Lemma 9.** *There are \(\ell_0,n_{\max}\in\mathbb N\), depending only on the given quantities, and real polynomials \(F_n,Z_n\in\mathcal P_{n,\ell_0}\) \((4\le n\le p)\), \(T_{1,n}\in\mathcal P_{n,\ell_0}\) \((p<n\le n_{\max})\), \(T_{2,n}\in\mathcal P_{n,\ell_0}\) \((2K_1+4\le n\le n_{\max})\), such that \(Z_n\) contains only monomials with \(\mathbf a=\mathbf a'\), \(Z_4=\frac12\sum_{\{i,j\}\in\mathcal R_1}B_{ij}|u_i|^2|u_j|^2\) (the sum over the \(i,j\in\Lambda\) with \(\{i,j\}\in\mathcal R_1\)),*

\[ F_n\prec a^{-\frac{n-2}2\beta},\qquad Z_n,\ T_{1,n},\ T_{2,n}\prec a^{-\frac{n-4}2\beta}, \tag{5.3}\]

*and with \(F_B=\sum_{n=4}^pF_n\), \(Z_B=\sum_{n=4}^pZ_n\), \(T_i=\sum_nT_{i,n}\), wherever the flow is defined,*

\[ (N_\lambda+P^\le)\circ\varphi_{F_B}^1=N_\lambda+Z_B+T_1+\int_0^1\frac{(1-t)^{K_1}}{K_1!}\,T_2\circ\varphi_{F_B}^t\,dt . \tag{5.4}\]

*Proof.* For \(n=4,\dots,p\) we define recursively

\[ Y_n=\sum_{k\ge2}\frac1{k!}\sum\mathrm{ad}_{F_{n_1}}\cdots\mathrm{ad}_{F_{n_k}}N_\lambda+\sum_{k\ge0}\frac1{k!}\sum\mathrm{ad}_{F_{n_1}}\cdots\mathrm{ad}_{F_{n_k}}P_m, \]

where the inner sums run over all \(n_i\ge4\), \(m\ge4\), for which the term has the degree \(n\), i.e. \(2+\sum_i(n_i-2)=n\), respectively \(m+\sum_i(n_i-2)=n\). (An operator \(\mathrm{ad}_{F_{n_i}}\) raises the degree by \(n_i-2\ge2\). So the sums are finite, and only \(F_{n_i}\) with \(n_i<n\) occur; \(Y_4=P_4\).) \(Z_n\) is the part of \(Y_n\) with \(\mathbf a=\mathbf a'\), and \(F_n\) has the coefficients

\[ (F_n)_{\mathbf a\mathbf a'}=\frac{\mathrm i\,(Y_n)_{\mathbf a\mathbf a'}}{(\mathbf a-\mathbf a')\cdot\lambda}\quad(\mathbf a\ne\mathbf a'),\qquad(F_n)_{\mathbf a\mathbf a}=0 . \]

By (4.6) \(\mathrm{ad}_{F_n}N_\lambda=\{N_\lambda,F_n\}=Z_n-Y_n\). If \(P\) is gauge invariant, so are all these polynomials. If \(Y_n\) is real, then \(F_n\) and \(Z_n\) are real.

*The divisors.* Let \((Y_n)_{\mathbf a\mathbf a'}\ne0\), \(\mathbf a\ne\mathbf a'\), \(l=\mathbf a-\mathbf a'\). Then \(1\le|l|\le n\le p\), and \(\sum_jl_j=0\) in the gauge invariant case. Let \(k\in\mathsf A=\operatorname{supp}(\mathbf a,\mathbf a')\in\mathcal R_\ell\) and \(j\in\operatorname{supp}l\subset\mathsf A\). As \(w_j^{-\varsigma}=(a_j/A)^\beta\ge a_j^\beta\), (N), (R1) and (R3) give \(|l\cdot\lambda|^{-1}\le a_j^{-\beta}\Omega(\ell\varrho_k)\prec a_k^{-\beta}\).

*Estimates.* We claim \(Y_n,Z_n\prec a^{-\frac{n-4}2\beta}\), \(F_n\prec a^{-\frac{n-2}2\beta}\), and that the supports belong to \(\mathcal R_\ell\) with some \(\ell\) which depends only on \(n\). For \(n=4\) this is clear. Let it be true for smaller indices. By Lemma 7 a term \(\mathrm{ad}_{F_{n_1}}\cdots\mathrm{ad}_{F_{n_k}}P_m\) is \(\prec a^{-\sum\frac{n_i-2}2\beta}\), and \(\sum_i(n_i-2)=n-m\le n-4\). In a term \(\mathrm{ad}_{F_{n_1}}\cdots\mathrm{ad}_{F_{n_k}}N_\lambda\) the innermost factor is \(Z_{n_k}-Y_{n_k}\prec a^{-\frac{n_k-4}2\beta}\); so the term is \(\prec a^{-x\beta}\) with

\[ x=\tfrac12(n_k-4)+\tfrac12\sum_{i<k}(n_i-2)=\tfrac12\sum_{i\le k}(n_i-2)-1=\tfrac{n-4}2 . \]

This gives the claim for \(Y_n,Z_n\), and with the estimate of the divisors for \(F_n\).

*The formula (5.4).* Apply (5.2) to \(G=N_\lambda+P^\le\), \(F=F_B\), and insert \(F_B=\sum F_n\) into the finite sum. The terms of degree \(2\) give \(N_\lambda\). A term with \(k\) operators has at least the degree \(2+2k\). So for \(n\le p\) all terms of degree \(n\) have \(k\le p\le K_1\), and their sum is \(Y_n+\mathrm{ad}_{F_n}N_\lambda=Z_n\). Let \(T_1\) be the sum of the terms of degree \(>p\), and \(T_2=\mathrm{ad}_{F_B}^{K_1+1}(N_\lambda+P^\le)\), whose terms have at least the degree \(2+2(K_1+1)\). The estimates of \(T_{i,n}\) are obtained by the same computation as those of \(Y_n\) (the computation of \(x\) is valid for all \(k\ge1\)). ∎

*The sizes.* If \(|u_j|\) is of the order \(a_j^{1/2}\), a polynomial \(G\in\mathcal P_{n,\ell}\) with \(G\prec a^{-\frac{n-4}2\beta}\) has at the site \(k\) the size \(a_k^{\frac n2-\frac{n-4}2\beta}=a_k^{2+\frac{n-4}2(1-\beta)}\), up to factors \(a_k^{-\delta}\). As \(\beta<1\), it decreases with \(n\). (A term of degree \(n\) contains at most \(\frac{n-4}2\) divisors, because every bracket with some \(F_{n_i}\) raises the degree by at least \(2\).) For \(n=p+1\) it is \(a_k^{2n_*}\), see (4.3).

## 6. The given point, boxes of parameters, first exclusion

### 6.1 The amplitudes in finite volume

Let \(\rho_{jx}=e^{\gamma|j-x|/2}(1+|j-x|)^{M/2}\). Since \(\rho_{jx}\le\rho_{ji}\rho_{ix}\),

\[ \|X\|_\rho=\max\Bigl(\sup_j\sum_x\rho_{jx}|X_{jx}|,\ \sup_x\sum_j\rho_{jx}|X_{jx}|\Bigr) \]

is a norm of matrices with \(\|XX'\|_\rho\le\|X\|_\rho\|X'\|_\rho\). Let \(E_N=(E_{jx})_{j,x\in\Lambda_N}\). By (E) \(\|E_N-1\|_\rho\le\varepsilon_1\sum_{x\in\mathbb Z^d}e^{-\gamma|x|/2}(1+|x|)^{M/2}\). We choose \(\varepsilon_1\), depending only on \(d,\gamma,b_0,b_*,M\), such that for all \(N\)

\[ \|E_N-1\|_\rho\le e_*:=\frac{b_0}{100\,b_*}\le\frac1{100},\qquad\text{and the same for }E . \tag{6.1}\]

Let \(\mathsf{An}_N=\{q\in\mathbb C^\Lambda:\frac12a_x\le|q_x|^2\le a_x\ (x\in\Lambda)\}\), \(\Lambda=\Lambda_N\), and \(\mathcal U_N=E_N(\mathsf{An}_N)\). For \(q\in\mathsf{An}_N\), \(u=E_Nq\) we have \(|q_x|\le a_x^{1/2}\le(1+|j-x|)^{M/2}a_j^{1/2}\), hence

\[ |u_j-q_j|\le e_*a_j^{1/2}\le\tfrac1{100}a_j^{1/2},\qquad0.48\,a_j\le|u_j|^2\le1.03\,a_j\qquad(j\in\Lambda). \tag{6.2}\]

The random vector \(q^0|_\Lambda\) is uniformly distributed on \(\mathsf{An}_N\). So \(u^{(N)}:=E_N(q^0|_\Lambda)\) is uniformly distributed (with respect to the Lebesgue measure) on the compact set \(\mathcal U_N\). \(\mathbb P\) denotes probabilities with respect to \(\mathbf m\).

### 6.2 Coordinates and boxes

For \(u\in\mathbb C^\Lambda\) with \(u_j\ne0\) for all \(j\) let

\[ v_j=B_{jj}|u_j|^2,\qquad\theta_j^0=-\arg u_j\in\mathbb T,\qquad\text{i.e.}\quad u_j=(v_j/B_{jj})^{1/2}e^{-\mathrm i\theta_j^0}. \tag{6.3}\]

The Lebesgue measure on \(\mathbb C^\Lambda\) is a constant multiple of \(\prod_jdv_jd\theta_j^0\). So in the coordinates \((v,\theta^0)\) the law of \(u^{(N)}\) has a constant density on (the image of) \(\mathcal U_N\). The boxes

\[ \mathsf B=\prod_{j\in\Lambda}[v_j^0-\tau_j,v_j^0+\tau_j],\qquad v_j^0\in(2\mathbb Z+1)\tau_j, \]

cover \(\mathbb R^\Lambda\), and their interiors are disjoint. We use only the boxes with \(v_j^0/B_{jj}>0\) for all \(j\in\Lambda\); they cover all \(v\) which occur in (6.3). (Their boundaries form a null set, which is removed from all sets of good points.) On a box \(\mathsf B\) we write

\[ v_j=v_j^0+\tau_j\eta_j,\quad\eta\in[-1,1]^\Lambda,\qquad\xi_j=v_j/B_{jj},\qquad\xi_j^0=v_j^0/B_{jj}. \tag{6.4}\]

*We shall always fix a box \(\mathsf B\) and the angles \(\theta^0\), and use \(\eta\), or \(v\in\mathsf B\), as the parameter.* If \(\mathsf B\times\{\theta^0\}\) contains a point of \(\mathcal U_N\), then for small \(A\), since \(\tau_j\le a_j^{1+\kappa}\),

\[ 0.4\,a_j\le\xi_j,\xi_j^0\le1.1\,a_j\qquad\text{for all }\eta\in[-1,1]^\Lambda . \tag{6.5}\]

### 6.3 The approximate normal coordinates of the given point

Let \(\mathcal J_j=|u_j|^2\). For \(u\in\mathbb C^\Lambda\) let

\[ \xi_j'(u)=\sum_{n=0}^{K_1}\frac{(-1)^n}{n!}\bigl(\mathrm{ad}_{F_B}^n\mathcal J_j\bigr)(u),\qquad\omega_j^B(u)=\lambda_j+\frac{\partial Z_B}{\partial\mathcal J_j}(\xi'(u)), \tag{6.6}\]

where \(Z_B\) is regarded as a polynomial in the \(\mathcal J_i\). By Taylor's formula \(\xi'_j(u)\) is an approximate value of \(\mathcal J_j\) at the point \(\varphi_{F_B}^{-1}(u)\), and \(\omega^B(u)\) is approximately the frequency vector of \(N_\lambda+Z_B\) at this point. Let \(B^\le_{jm}=B_{jm}\) if \(\{j,m\}\in\mathcal R_1\), and \(B^\le_{jm}=0\) otherwise. By Lemma 9

\[ \omega_j^B=\lambda_j+\sum_{m\in\Lambda}B^\le_{jm}\mathcal J_m+r_j,\qquad r_j=\sum_{m\in\Lambda}B_{jm}^\le(\xi_m'-\mathcal J_m)+\sum_{n=5}^p\frac{\partial Z_n}{\partial\mathcal J_j}(\xi'). \tag{6.7}\]

\(\xi'_j\) and \(r_j\) are polynomials in \(u,\bar u\). For a function \(f\) of \(\eta\), \(f=\sum_\alpha f_\alpha\eta^\alpha\), let \(\mathsf n(f)=(\sum_\alpha|f_\alpha|^se^{2s|\alpha|})^{1/s}\).

**Lemma 10.** *There is \(\ell_1\), depending only on the given quantities, such that:*

*(a) \(\xi_j'-\mathcal J_j\) and \(r_j\) are sums of monomials in \(u,\bar u\), the union of whose supports with \(\{j\}\) belongs to \(\mathcal R_{\ell_1}\). Their number is \(\prec1\), their degrees are bounded, and the modulus of each of them, at all \(u\) with \(|u_i|\le2a_i^{1/2}\) \((i\in\Lambda)\), is \(\prec a_j^{2-\beta}\).*

*(b) Let (6.5) hold for \(\mathsf B\), let \(\theta^0\) be fixed, and regard these polynomials as functions of \(\eta\) by (6.3), (6.4). They are power series in \(\eta\) which contain only \(\eta^\alpha\) with \(\operatorname{supp}\alpha\cup\{j\}\in\mathcal R_{\ell_1}\), and*

\[ \mathsf n(\xi_j'-\xi_j)\prec a_j^{2-\beta},\qquad\mathsf n(r_j)\prec a_j^{2-\beta},\qquad\mathsf n(r_j-r_j|_{\eta=0})\prec\tau_ja_j^{1-\beta},\qquad\mathsf n(\omega_j^B-\omega_j^B|_{\eta=0})\prec\tau_j . \]

*Proof.* (a) By (4.5) \(\{\mathcal J_j,F_n\}\) consists of the monomials of \(F_n\) which contain \(j\), multiplied by \(\mathrm i(\mathbf a_j-\mathbf a'_j)\). Let \(G\) be a sum of \(\prec1\) monomials with coefficients \(\prec a_j^x\), to each of which a set \(\mathsf A\in\mathcal R_\ell\) with \(j\in\mathsf A\) is attached that contains its support. The proof of Lemma 7 shows the same for \(\{G,F_n\}\), with \(x-\frac{n-2}2\beta\) in place of \(x\) and \(\ell'=10(\ell+\ell_0)\) in place of \(\ell\). So by (5.3) and Lemma 7 \(\mathrm{ad}_{F_{n_k}}\cdots\mathrm{ad}_{F_{n_1}}\mathcal J_j\) \((k\ge1)\) is a homogeneous polynomial of degree \(2+\sum_i(n_i-2)\) with coefficients \(\prec a_j^{-\sum\frac{n_i-2}2\beta}\), all of whose monomials come from sets of \(\mathcal R_\ell\) which contain \(j\). For \(|u_i|\le2a_i^{1/2}\) their moduli are \(\prec a_j^x\) with

\[ x=1+\sum_{i=1}^k\frac{n_i-2}2(1-\beta)\ge2-\beta . \]

This is the assertion for \(\xi'_j-\mathcal J_j\). In (6.7) the first sum is \(\prec a_j^{2-\beta}\). \(\partial Z_n/\partial\mathcal J_j\) is a homogeneous polynomial of degree \(\frac n2-1\) in the \(\mathcal J_i\), \(n\ge6\) (\(Z_5=0\), since \(|\mathbf a|=|\mathbf a'|\) for \(\mathbf a=\mathbf a'\)), with coefficients \(\prec a_j^{-\frac{n-4}2\beta}\), and \(\xi_i'=\mathcal J_i+(\xi_i'-\mathcal J_i)\). So its size is \(\prec a_j^{\frac n2-1-\frac{n-4}2\beta}\), and \(\frac n2-1-\frac{n-4}2\beta=1+\frac{n-4}2(1-\beta)\ge2-\beta\). The supports are treated with (R2).

(b) By (6.3), (6.4) \(u_i=(\xi_i^0)^{1/2}(1+\frac{\tau_i}{v_i^0}\eta_i)^{1/2}e^{-\mathrm i\theta_i^0}\), and by (6.5) \(|\tau_i/v_i^0|\le Ca_i^{\kappa}\). So for small \(A\) the powers \((1+\frac{\tau_i}{v_i^0}\eta_i)^{n/2}\) are power series in \(\eta_i\) with \(\mathsf n(\cdot)\le C\), and a monomial in \(u,\bar u\) has at most the \(\mathsf n\) of the order of its size. If the value at \(\eta=0\) is subtracted, only terms with at least one factor \(\frac{\tau_i}{v_i^0}\eta_i\) remain, where \(i\) and \(j\) belong to a common set of \(\mathcal R_{\ell_1}\). This gives the additional factor \(\tau_i/a_i\prec\tau_j/a_j\). The last statement follows from (6.7), \(\mathcal J_m=\xi_m\) and \(|B_{jm}|\le c_0+b_*\), the number of the \(m\) with \(B_{jm}^\le\ne0\) being \(\prec1\). ∎

### 6.4 The first exclusion

Let \(L\) be a natural number which depends only on the given quantities. It will be fixed in Section 8. For \(l\in\mathbb Z^\Lambda\setminus\{0\}\) let \(\nu(l)=\max_{j\in\operatorname{supp}l}\nu_j\).

**Lemma 11.** *Let \(\mathcal U_N^1\) be the set of the points \(u=(v,\theta^0)\in\mathcal U_N\) with the following two properties.*

*(1) \(\mathsf B\times\{\theta^0\}\subset\mathcal U_N\) for the box \(\mathsf B\) which contains \(v\).*

*(2) \(|l\cdot\omega^B(u)|\ge2\nu(l)\) for all \(l\in\mathbb Z^\Lambda\) with \(0<|l|\le L\), \(\operatorname{supp}l\in\mathcal R_L\).*

*Then \(\mathbb P(u^{(N)}\notin\mathcal U_N^1)\le CA^c\) for small \(A\).*

*Proof.* *(1)* Let \(u=E_Nq\in\mathcal U_N\), \(v\in\mathsf B\), \(v'\in\mathsf B\), and let \(u'\) be the point with the coordinates \((v',\theta^0)\). By (6.2) \(|u_j'-u_j|=\bigl||u_j'|-|u_j|\bigr|\le\frac{2\tau_j}{b_0|u_j|}\le C\tau_ja_j^{-1/2}\). Since \(\|E_N^{-1}\|_\rho\le2\), the entries of \(E_N^{-1}\) are bounded by \(2e^{-\gamma|x-j|/2}\), and the numbers \(\tau_ja_j^{-1/2}=a_j^{n_*-2\kappa-\frac12}\) are at most \((1+|x-j|)^{Mn_*}\tau_xa_x^{-1/2}\). So \(q'=E_N^{-1}u'\) satisfies \(|q_x'-q_x|\le C\tau_xa_x^{-1/2}\) and \(\bigl||q_x'|^2-|q_x|^2\bigr|\le C_3\tau_x\). If \(\frac12a_x+C_3\tau_x\le|q_x|^2\le a_x-C_3\tau_x\) for all \(x\in\Lambda\), then \(q'\in\mathsf{An}_N\) for all \(v'\in\mathsf B\), and (1) is true. Since \(|q^0_x|^2\) is uniformly distributed on \([\frac12a_x,a_x]\), the probability that this fails for some \(x\) is at most \(\sum_x4C_3\tau_x/a_x\le C\sum_xa_x^{n_*-1-2\kappa}\le CA^{n_*-1-2\kappa}\), by (4.1).

*(2)* Let \(l\) be as in (2), and let \(j\in\operatorname{supp}l\) be such that \(|l_j|=\max_i|l_i|\). Fix all \(q_x\), \(x\ne j\), and \(\arg q_j\), and regard \(u=E_Nq\) as a function of \(\mathsf s=|q_j|^2\in[\frac12a_j,a_j]\). Then \(\partial u_m/\partial\mathsf s=E_{mj}q_j/(2\mathsf s)\) and

\[ \mathsf d_m:=\frac{\partial|u_m|^2}{\partial\mathsf s}=\frac1{\mathsf s}\mathrm{Re}\,(\bar u_mE_{mj}q_j). \]

By (6.1), (6.2) \(|\mathsf d_j-1|\le|E_{jj}-1|+|u_j-q_j||E_{jj}|/|q_j|\le3e_*\), and for \(m\ne j\) \(|\mathsf d_m|\le|u_m||E_{mj}|/|q_j|\le1.5\,(1+|m-j|)^{M/2}|E_{mj}|\); so \(\sum_m|\mathsf d_m-\delta_{mj}|\le5e_*\). Let \(l_m'=\sum_il_iB^\le_{im}\). By (T) \(|l_m'|\le2b_*|l_j|\) for all \(m\) and \(|l_j'|\ge\frac78b_0|l_j|\). Therefore

\[ \Bigl|\frac\partial{\partial\mathsf s}\sum_il_i\sum_mB^\le_{im}|u_m|^2\Bigr|=\Bigl|\sum_ml_m'\mathsf d_m\Bigr|\ge|l_j|\bigl(\tfrac78b_0-10b_*e_*\bigr)\ge\tfrac34b_0|l_j| . \]

For \(i\in\operatorname{supp}l\) \(\partial r_i/\partial\mathsf s\) is by Lemma 10(a) a sum of \(\prec1\) terms, each of which is the derivative of a monomial with respect to some \(u_m\) or \(\bar u_m\), which is \(\prec a_i^{2-\beta-\frac12}\), multiplied by \(\frac{E_{mj}q_j}{2\mathsf s}\) or its conjugate, whose modulus is at most \(Ca_j^{-1/2}\). Here \(m\) and \(i\), and \(i\) and \(j\), belong to common sets of logarithmic diameter. So \(\partial r_i/\partial\mathsf s\prec a_j^{1-\beta}\), and for small \(A\) \(|\sum_il_i\partial r_i/\partial\mathsf s|\le\frac14b_0\). By (6.7)

\[ \Bigl|\frac\partial{\partial\mathsf s}\,l\cdot\omega^B\Bigr|\ge\tfrac12b_0\qquad(\tfrac12a_j\le\mathsf s\le a_j). \]

So the set of the \(\mathsf s\) with \(|l\cdot\omega^B|<2\nu(l)\) has at most the length \(8\nu(l)/b_0\), and (as \(\mathsf s\) is uniformly distributed on an interval of length \(\frac12a_j\)) the probability of this event is at most \(16\nu(l)/(b_0a_j)\prec\nu_j/a_j\). The number of the \(l\) with \(j\in\operatorname{supp}l\) which occur in (2) is \(\prec1\). So the probability that (2) fails is at most \(C_\delta\sum_ja_j^{n_*-1-3\kappa-\delta}\) for every \(\delta>0\), and by (4.1) this is at most \(CA^c\) if \(\delta\) is small. ∎

*Remark.* The estimate is made in the variables \(|q_j|^2\), which are independent. The actions \(|u_j|^2\) of the eigenfunctions are not independent, and the set \(\mathcal U_N\) is not a product in the variables \((v,\theta^0)\). That \(\mathcal U_N\) is not a product matters only for the boxes at the boundary of \(\mathcal U_N\); these are excluded by (1).

\(\mathcal U_N^1\) is a Borel set: \(\mathcal U_N\) is compact, so \(\{\theta^0:\mathsf B\times\{\theta^0\}\subset\mathcal U_N\}\) is closed for every \(\mathsf B\), and (2) is a finite number of inequalities between continuous functions.

## 7. Coordinates around the normal form of the given point

*From now on we fix \(N\), a box \(\mathsf B\) and angles \(\theta^0\in\mathbb T^\Lambda\) such that \(\mathsf B\times\{\theta^0\}\subset\mathcal U_N\), and such that (2) of Lemma 11 is true at one point of \(\mathsf B\times\{\theta^0\}\), with the coordinate \(\eta^1\in[-1,1]^\Lambda\).* We call \((\mathsf B,\theta^0)\) *admissible*. All estimates are uniform in \(N\) and in the admissible pairs. For \(\eta\in[-1,1]^\Lambda\) let \(u^0(\eta)\) be the point with the coordinates \((v,\theta^0)\), i.e. \(u_j^0=\xi_j^{1/2}e^{-\mathrm i\theta_j^0}\). This is the *given point*. We write \(\xi'_j(\eta)=\xi'_j(u^0(\eta))\), and similarly \(\omega_j^B(\eta)\), \(r_j(\eta)\).

### 7.1 Weighted quasi-norms

We quote what we need from [A], Sections 2.2–2.4. Let \(\mathsf p,\mathsf q:\Lambda\to(0,\infty)\). The weight generated by \(\mathsf p\) and \(\mathsf q\) is the function \(W(\mathsf A)=\max_{j\in\mathsf A}\mathsf p_j\cdot\max_{j\in\mathsf A}\mathsf q_j\) of the non-empty sets \(\mathsf A\subset\Lambda\), with the relative weights \(W_k(\mathsf A)=W(\mathsf A\cup\{k\})/W(\{k\})\ge1\) \((k\in\Lambda,\ \mathsf A\subset\Lambda)\). They are nondecreasing in \(\mathsf A\), and

\[ W(\mathsf A\cup\mathsf A')\le W(\mathsf A)\,W_k(\mathsf A')\quad\text{if }k\in\mathsf A . \tag{7.1}\]

\(W(\lambda)\), \(W_k(\lambda)\) stand for the values at \(\operatorname{supp}\lambda\). For a family \(h=(h_k)\), \(0<h_k\le1\), let

\[ [F]_{W,\sigma}=\sum_{\lambda\ne0}|F_\lambda|^sW(\lambda)e^{s\sigma|\lambda|},\quad\langle F\rangle^h_{W,k,\sigma}=h_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|},\quad|f|_{W,k,\sigma}=\sum_\lambda|f_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|}. \]

If the coefficients are power series in \(t\), these expressions contain also the sum over the powers of \(t\). For \(|t|\le1\) the value at \(t\) has at most this quasi-norm, and so has \(\int_0^1\psi(t)F(t)\,dt\), if \(|\psi|\le1\). \(|\cdot|_{W,k,\sigma}\) is submultiplicative. Since \(s<1\), \(\sum x_i\le(\sum x_i^s)^{1/s}\) for \(x_i\ge0\). \(D_\sigma\) is the set of the \((\theta,y,\eta)\) with \(|\mathrm{Im}\,\theta_j|\le\sigma\), \(|y_j|,|\eta_j|\le e^\sigma\). There are absolute constants \(c_1\in(0,1)\) and \(C\) with the following properties, for every weight \(W\) which is generated by two functions, and every \(h\). (In [A] the family \(h\) is denoted by \(I\); it is an arbitrary family of numbers in \((0,1]\).)

* *([A], Lemma 1.)* Let \(0<\delta\le1\), \(\sigma\ge0\), let \(T(\theta,y,\eta)=(\theta+a,y+b,\eta)\) with \(|a_k|_{W,k,\sigma},|b_k|_{W,k,\sigma}\le c_1\delta\) for all \(k\). Then for all \(\mu=(l,m,\alpha)\) and \(j\)

\[ [e_\mu\circ T]_{W,\sigma}\le W(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (\mu\ne0),\qquad|e_\mu\circ T|_{W,j,\sigma}\le W_j(\mu)e^{s(\sigma+\delta/4)|\mu|}. \tag{7.2}\]

* *([A], Lemma 2.)* If \(0<\delta\le1\), \(\sigma\ge0\) and \(\sup_k\langle F\rangle^h_{W,k,\sigma+\delta}\le c_1\delta^2\), then for \(|t|\le1\) the flow \(\varphi_F^t=(\theta+a(t),y+b(t),\eta)\) of the equations \(\dot\theta_k=h_k^{-1}\partial_{y_k}F\), \(\dot y_k=-h_k^{-1}\partial_{\theta_k}F\) is defined on \(D_\sigma\), with values in \(D_{\sigma+\delta}\), and

\[ |a_k|_{W,k,\sigma},|b_k|_{W,k,\sigma}\le C\delta^{-1}\langle F\rangle^h_{W,k,\sigma+\delta},\quad[G\circ\varphi_F^t]_{W,\sigma}\le[G]_{W,\sigma+\delta},\quad|g\circ\varphi_F^t|_{W,j,\sigma}\le|g|_{W,j,\sigma+\delta}. \tag{7.3}\]

If \(F\) is real, \(\varphi_F^t\) maps real points to real points.

*Two weights.* From now on let \(W\) be the weight generated by \(\mathsf p_j=I_j^{-s}\) and \(\mathsf q_j=g_{0,j}^2\), and let \(W^\flat\) be the weight generated by \(I_j^{-s/2}\) and \(1\), so that \(W_k^\flat(\mathsf A)=\max_{j\in\mathsf A\cup\{k\}}(I_k/I_j)^{s/2}\le W_k(\mathsf A)\).

*Functions of logarithmic range.* Let \(U\in\mathcal F_\ell\) and \(\mathsf n_{k,\sigma}(U)\prec X_k\). As \(I_j\), \(g_{0,j}\) are, up to common factors, powers of \(a_j\), (R1) shows \(W_k(\lambda)\prec1\) if \(\lambda\ni k\), \(U_\lambda\ne0\). By (4.2) \(I_j^{-s}g_{0,j}^2\le a_j^{-\frac1{10}n_*-2n_*}\); so \(W(\lambda)\le a_k^{-3n_*}\) for small \(A\) and these \(\lambda,k\). Hence

\[ \langle U\rangle^h_{W,k,\sigma}\prec(X_k/h_k)^s,\qquad[U]_{W,\sigma}\le\sum_{k\in\Lambda}a_k^{-3n_*}\,\mathsf n_{k,\sigma}(U)^s . \tag{7.4}\]

### 7.2 Polar coordinates and the flow of \(F_B\)

Let

\[ u_j=(\xi_j+\hat I_jy_j)^{1/2}e^{-\mathrm i\theta_j}\qquad(j\in\Lambda), \tag{7.5}\]

with \(\xi_j=\xi_j^0+\tau_j\eta_j/B_{jj}\). So \(\mathcal J_j=\xi_j+\hat I_jy_j\). In the coordinates \((\theta,y)\), for fixed \(\eta\), the equations \(\mathrm i\dot u_j=\partial H/\partial\bar u_j\) are \(\dot\theta_k=\hat I_k^{-1}\partial_{y_k}H\), \(\dot y_k=-\hat I_k^{-1}\partial_{\theta_k}H\), and the bracket (4.5) is \(\{\cdot,\cdot\}_{\hat I}\). The given point is \((\theta^0,0)\).

**Lemma 12.** *Let \(A\) be small. (a) If \(G\in\mathcal P_{n,\ell}\) and \(G\prec a^x\), then \(G\), as a function of \((\theta,y,\eta)\), belongs to \(\mathcal F_{\max(\ell,n)}\), and \(\mathsf n_{k,2}(G)\prec a_k^{x+n/2}\).*

*(b) \([P^>]_{W,2}\le A^{20}\) and \([T_2]_{W,2}\le A^{20}\).*

*Proof.* (a) \(u_j=(\xi_j^0)^{1/2}(1+X_j)^{1/2}e^{-\mathrm i\theta_j}\) with \(X_j=\frac{\tau_j}{v_j^0}\eta_j+\frac{\hat I_j}{\xi_j^0}y_j\). By (6.5) \(\hat I_j/\xi_j^0\le2.5\cdot2^{-15}\) and \(|\tau_j/v_j^0|\le Ca_j^\kappa\). The sum of the \(s\)-th powers of the two coefficients, multiplied by \(e^{2s}\), is at most \((2.5\cdot2^{-15})^{1/10}e^{1/5}+CA^{\kappa/10}<\frac12\). Hence the binomial series of \((1+X_j)^{n/2}\) has a sum of the \(s\)-th powers of its coefficients, weighted with \(e^{2s|\cdot|}\), of at most \(\sum_{i\ge0}|\binom{n/2}i|^s2^{-i}\le C\). A monomial \(u^{\mathbf a}\bar u^{\mathbf a'}\) of degree \(n\) becomes the product of \(\prod_j(\xi_j^0)^{(\mathbf a_j+\mathbf a_j')/2}\prec a_k^{n/2}\), of \(e^{-\mathrm i(\mathbf a-\mathbf a')\cdot\theta}\), and of at most \(n\) such series. By (R3) the number of the monomials with a given \(k\) is \(\prec1\).

(b) Let \(\mathsf A=\operatorname{supp}(\mathbf a,\mathbf a')\) for a term of \(P^>\), \(R=\operatorname{diam}\mathsf A\). There is \(k\in\mathsf A\) with \(R>\varrho_k\). As \(a_j^{-1}\le(1+R)^Ma_k^{-1}\) for \(j\in\mathsf A\), we have \(W(\mathsf A')\le(1+R)^{3Mn_*}a_k^{-3n_*}\) for all non-empty \(\mathsf A'\subset\mathsf A\). By (P) \(|P_{\mathbf a\mathbf a'}|^s\le c_0e^{-\gamma R/10}\le c_0e^{-\gamma R/20}a_k^{\gamma C_0/20}\). The number of the terms with given \(k\) and \(R\) is at most \(C(1+R)^{dD}\), and the series of the monomial has been estimated in (a) (the prefactor is at most \(1\)). So by (4.4)

\[ [P^>]_{W,2}\le C\sum_k\sum_R(1+R)^{C}e^{-\gamma R/20}a_k^{\gamma C_0/20-3n_*}\le C\sum_ka_k^{23+2d/M}\le CA^{23}\le A^{20}. \]

By (5.3) and (a) \(\mathsf n_{k,2}(T_2)\prec a_k^{2+K_1(1-\beta)}\), as the degrees are at least \(2K_1+4\). So by (7.4) and (5.1) \([T_2]_{W,2}\le\sum_ka_k^{-3n_*+\frac1{10}K_1(1-\beta)}\le\sum_ka_k^{23+2d/M}\le A^{20}\). (The factor \(a_k^{2s}\) absorbs the \(a_k^{-\delta}\).) ∎

By (5.3) and Lemma 12(a) \(\mathsf n_{k,2}(F_n)\prec a_k^{\frac n2-\frac{n-2}2\beta}\), and \(\frac n2-\frac{n-2}2\beta=2-\beta+\frac{n-4}2(1-\beta)\). So

\[ \mathsf n_{k,2}(F_B)\prec a_k^{2-\beta},\qquad\langle F_B\rangle^{\hat I}_{W,k,2}\prec a_k^{s(1-\beta)} . \]

For small \(A\) (7.3) can be used with \(h=\hat I\), \(\sigma=\frac{15}8\), \(\delta=\frac18\). So \(\varphi_{F_B}^t=(\theta+a^B(t),y+b^B(t),\eta)\), \(|t|\le1\), is defined on \(D_{15/8}\), and

\[ |a_k^B(t)|_{W,k,\frac{15}8},\ |b_k^B(t)|_{W,k,\frac{15}8}\prec a_k^{s(1-\beta)} . \tag{7.6}\]

By (5.4) on \(D_{15/8}\)

\[ H^{(N)}\circ\varphi_{F_B}^1=N_\lambda+Z_B+T_1+T_3,\qquad T_3=\int_0^1\frac{(1-t)^{K_1}}{K_1!}T_2\circ\varphi_{F_B}^tdt+P^>\circ\varphi_{F_B}^1,\qquad[T_3]_{W,\frac{15}8}\le2A^{20}. \tag{7.7}\]

### 7.3 The new coordinates

We introduce new coordinates \((\theta,y)\) in place of \((\theta,\hat y)\), where \(\hat y\) denotes from now on the variable \(y\) of (7.5), by

\[ \Psi:(\theta,y,\eta)\mapsto(\theta,\hat y,\eta),\qquad\hat y_j=\hat I_j^{-1}\bigl(\xi_j'(\eta)-\xi_j(\eta)+I_jy_j\bigr),\qquad\text{so that}\quad\mathcal J_j\circ\Psi=\xi_j'(\eta)+I_jy_j . \tag{7.8}\]

For fixed \(\eta\) we have \(\hat I_jd\hat y_j=I_jdy_j\), so \(\Psi\) maps the form \(\sum I_jdy_j\wedge d\theta_j\) to \(\sum\hat I_jd\hat y_j\wedge d\theta_j\). So in the coordinates \((\theta,y)\) the equations of a Hamiltonian \(H\) are

\[ \dot\theta_k=I_k^{-1}\partial_{y_k}H,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}H\qquad(k\in\Lambda). \tag{7.9}\]

By Lemma 10(b) and \(n_*>1+3\kappa\), \(\hat y_j=\hat b_j(y,\eta)\) with

\[ \sum_\lambda|\hat b_{j,\lambda}|^sW_j(\lambda)e^{2s|\lambda|}\prec a_j^{s(1-\beta)}+a_j^{s(n_*-1-\kappa)},\quad\text{so}\quad|\hat b_j|_{W,j,2}\le1\text{ for small }A . \tag{7.10}\]

**Lemma 13.** *Let \(A\) be small. Up to a function of \(\eta\)*

\[ H^{(N)}\circ\varphi_{F_B}^1\circ\Psi=N_0+P_*+T_4,\qquad N_0=\sum_{j\in\Lambda}\omega_j^B(\eta)I_jy_j, \]

*where \(P_*\in\mathcal F_{\ell_2}\) with \(\ell_2\) depending only on the given quantities, and*

\[ \mathsf n_{k,\frac{15}8}(P_*)\prec\nu_kI_k\,a_k^{2\kappa},\qquad[T_4]_{W,\frac{15}8}\le2A^{20}. \]

*Proof.* \(T_4=T_3\circ\Psi\). For \(\mu=(l,m,\alpha)\) we have \(e_\mu\circ\Psi=e^{\mathrm il\cdot\theta}\eta^\alpha\prod_j\hat b_j^{m_j}\). Expand the factors into monomials. By (7.1), used once for every factor, the weight \(W\) of a resulting monomial is at most \(W(\mu)\) times the product of the weights \(W_j\) of the monomials of the factors \(\hat b_j\), \(j\in\operatorname{supp}\mu\). So by (7.10) \([e_\mu\circ\Psi]_{W,\sigma}\le W(\mu)e^{s\sigma|\mu|}\) for \(\sigma\le2\), and \([T_4]_{W,\frac{15}8}\le[T_3]_{W,\frac{15}8}\).

\(N_\lambda\circ\Psi=\sum\lambda_j(\xi_j'+I_jy_j)\), and by Taylor's formula and (6.6)

\[ (N_\lambda+Z_B)\circ\Psi=\text{function of }\eta+\sum_j\omega_j^B(\eta)I_jy_j+Z_{\ge2}, \]

where \(Z_{\ge2}\) is the part of \(Z_B(\xi'+Iy)\) of degree \(\ge2\) in \(y\). Let \(P_*=Z_{\ge2}+T_1\circ\Psi\).

*The part \(Z_{\ge2}\).* We have \(\xi_j'+I_jy_j=\xi_j^0(1+X_j')\) with \(X_j'=\frac{\tau_j}{v_j^0}\eta_j+\frac{\xi_j'-\xi_j}{\xi_j^0}+\frac{I_j}{\xi_j^0}y_j\), whose quasi-norm is small. A monomial of \(Z_n\), as a function of \(\mathcal J\), has the degree \(\frac n2\) and a coefficient \(\prec a_k^{-\frac{n-4}2\beta}\), if it contains \(k\). In \(Z_{\ge2}\) at least two factors \(\frac{I_j}{\xi_j^0}y_j\prec I_k/a_k\) occur. So the contribution of \(Z_n\) to \(\mathsf n_{k,2}(Z_{\ge2})\) is \(\prec a_k^{\frac n2-\frac{n-4}2\beta}(I_k/a_k)^2=a_k^{\frac{n-4}2(1-\beta)}I_k^2\le I_k^2=\nu_kI_ka_k^{2\kappa}\) (the sites \(j\) of the monomials and the site \(k\) belong to common sets of logarithmic diameter, and the number of the monomials is \(\prec1\)).

*The part \(T_1\circ\Psi\).* By Lemma 9 and Lemma 12(a) \(\mathsf n_{k,2}(T_1)\prec a_k^{2+\frac{p-3}2(1-\beta)}=a_k^{2n_*}=\nu_kI_ka_k^{4\kappa}\), see (4.3). \(e_\mu\circ\Psi\) consists of monomials whose support is contained in the union of \(\operatorname{supp}\mu\) and of sets \(\mathsf A_j\), \(j\in\operatorname{supp}\mu\), with \(\mathsf A_j\cup\{j\}\in\mathcal R_{\ell_1}\) (Lemma 10(b)). By (R2) \(T_1\circ\Psi\in\mathcal F_\ell\) for some \(\ell\). If the support of such a monomial contains \(k\), then \(k\in\mathsf A_j\cup\{j\}\) for some \(j\in\operatorname{supp}\mu\). The number of these \(j\) is \(\prec1\), and by (7.10) \(\sum_\lambda|(e_\mu\circ\Psi)_\lambda|^se^{s\sigma|\lambda|}\le e^{s\sigma|\mu|}\). So \(\mathsf n_{k,2}(T_1\circ\Psi)^s\le\sum_j\mathsf n_{j,2}(T_1)^s\), the sum over these \(j\), and with (R1) \(\mathsf n_{k,2}(T_1\circ\Psi)\prec\nu_kI_ka_k^{4\kappa}\). ∎

*The given point in the new coordinates.* Let \((\theta^1(\eta),\hat y^1(\eta))\) be the coordinates (7.5) of \(\varphi_{F_B}^{-1}(u^0(\eta))\). By (7.6) with \(t=-1\), at the point \((\theta^0,0)\), \(|\theta_k^1-\theta_k^0|_{W,k,\frac{15}8}\prec a_k^{s(1-\beta)}\). By Taylor's formula, as in (5.2),

\[ \mathcal J_j\circ\varphi_{F_B}^{-1}=\sum_{n=0}^{K_1}\frac{(-1)^n}{n!}\mathrm{ad}_{F_B}^n\mathcal J_j+(-1)^{K_1+1}\int_0^1\frac{(1-t)^{K_1}}{K_1!}(\mathrm{ad}_{F_B}^{K_1+1}\mathcal J_j)\circ\varphi_{F_B}^{-t}\,dt . \]

At the given point the finite sum is \(\xi'_j(\eta)\) by (6.6). By the proof of Lemma 10(a) and Lemma 12(a) \(|\mathrm{ad}_{F_B}^{K_1+1}\mathcal J_j|_{W,j,2}\prec a_j^{s(1+(K_1+1)(1-\beta))}\), which is \(\prec a_j^{s(n_*+3)}\) by (5.1). So \(\xi_j+\hat I_j\hat y_j^1=\xi_j'+I_jy_j^1\) with

\[ |y_j^1|_{W,j,\frac{15}8}\prec a_j^{3s},\qquad|\theta_j^1-\theta_j^0|_{W,j,\frac{15}8}\prec a_j^{s(1-\beta)} . \tag{7.11}\]

By (7.8) this means \(\varphi_{F_B}^{-1}(u^0(\eta))=\Psi(\theta^1(\eta),y^1(\eta),\eta)\). So \((\theta^1,y^1)\) are the coordinates of the given point after the first normal form, and \(y^1\) is very small: the origin of the new coordinates has been placed at the (approximate) actions \(\xi'\) of the given point.

## 8. The second normal form

The Hamiltonian \(N_0+P_*\) of Lemma 13 has a coupling which is smaller than the divisors \(\nu\) by the factor \(a^{2\kappa}\), in the unit \(I\). A normal form of finite order makes the terms which depend on the angles as small as we like. This section is similar to Sections 3.5 and 3.6 of [E]; the difference is that the frequencies \(\omega_j^B(\eta)\) depend on the parameters \(\eta_i\) at neighbouring sites, and that "neighbouring" means here a logarithmic distance. The bracket is \(\{\cdot,\cdot\}_I\), \(\mathrm{ad}_FG=\{G,F\}_I\), and \(\varphi_F^t\) is the flow of (7.9). Let \(K_2\) be the smallest integer with

\[ \tfrac15(K_2+1)\kappa\ge3n_*+23+\tfrac{2d}M . \tag{8.1}\]

**Lemma 14.** *There is \(L\in\mathbb N\), depending only on the given quantities, such that, if Lemma 11 is used with this \(L\), the following is true for small \(A\) and every admissible pair. There are real \(F,Z,T',T''\in\mathcal F_L\) such that \(Z\) contains only monomials with \(l=0\),*

\[ \mathsf n_{k,\frac32}(F)\prec I_ka_k^{2\kappa},\qquad\mathsf n_{k,\frac32}(Z)\prec\nu_kI_ka_k^{2\kappa},\qquad\mathsf n_{k,\frac32}(T'),\ \mathsf n_{k,\frac32}(T'')\prec\nu_kI_ka_k^{2(K_2+1)\kappa}, \]

*and, wherever \(\varphi_F^t\), \(0\le t\le1\), is defined,*

\[ (N_0+P_*)\circ\varphi_F^1=N_0+Z+T'+\int_0^1\frac{(1-t)^{K_2}}{K_2!}\,T''\circ\varphi_F^t\,dt. \tag{8.2}\]

*Proof.* *The homological equation.* Let \(\ell\le L\), and let \(Y\in\mathcal F_\ell\) contain only monomials with \(l\ne0\), \(\mathsf n_{k,\sigma}(Y)\prec X_k\), where \(X_k\) is a product of powers of \(a_k\), and \(\sigma\le2\). We claim that

\[ F=\sum_\lambda\frac{Y_\lambda e_\lambda}{\mathrm il\cdot\omega^B(\eta)}\quad(\lambda=(l,m,\alpha))\qquad\text{belongs to }\mathcal F_{\ell'},\qquad\mathsf n_{k,\sigma}(F)\prec\nu_k^{-1}X_k, \tag{8.3}\]

with \(\ell'=10\max(\ell,\ell_1)\). By Lemma 10(b) \(l\cdot\omega^B(\eta)=l\cdot\omega^B(0)+\mathsf r_l(\eta)\), where \(\mathsf r_l\) is a series in \(\eta\) without constant term with \(\mathsf n(\mathsf r_l)\prec\tau_j=\nu_ja_j^\kappa\) for every \(j\in\operatorname{supp}l\). In particular \(|\mathsf r_l(\eta)|\le\frac14\nu(l)\) for \(\eta\in[-1,1]^\Lambda\) and small \(A\). As the pair is admissible and \(|l|\le\ell\le L\), \(\operatorname{supp}l\in\mathcal R_L\), \(|l\cdot\omega^B(\eta^1)|\ge2\nu(l)\). So \(|l\cdot\omega^B(0)|\ge\nu(l)\), and \(l\cdot\omega^B(\eta)=l\cdot\omega^B(0)(1+X)\) with \(\mathsf n(X)^s\le\frac12\) for small \(A\). We expand \(1/(1+X)\) into a geometric series. The monomials \(\eta^{\alpha'}\) which occur have supports in unions of sets \(\mathsf A_i\) with \(\mathsf A_i\cup\{j\}\in\mathcal R_{\ell_1}\) for some \(j\in\operatorname{supp}l\), and \(\mathsf n(1/(l\cdot\omega^B))\le C\nu(l)^{-1}\). By (R2) \(F\in\mathcal F_{\ell'}\). If the support of a resulting monomial contains \(k\), then \(k\in\operatorname{supp}\lambda\), or \(k\in\mathsf A_i\) for some \(j\in\operatorname{supp}l\subset\operatorname{supp}\lambda\); in both cases \(\lambda\ni j\) for some \(j\) in a set of \(\prec1\) sites at a logarithmic distance from \(k\). Moreover \(\nu(l)^{-1}\prec\nu_k^{-1}\), also for \(k\in\operatorname{supp}\lambda\), \(k\notin\operatorname{supp}l\): take \(j\in\operatorname{supp}l\); \(j\) and \(k\) belong to \(\operatorname{supp}\lambda\in\mathcal R_\ell\), so \(\nu(l)^{-1}\le\nu_j^{-1}\), which is \(\prec\nu_k^{-1}\) by (R1). With (R1) we obtain (8.3).

\(F\) is real if \(Y\) is real, and \(\{N_0,F\}_I=-\sum_j\omega_j^B(\eta)\partial_{\theta_j}F=-Y\).

*The recursion.* For \(q=1,\dots,K_2\) let

\[ Y^{(q)}=\sum_{n\ge2}\frac1{n!}\sum_{q_1+\dots+q_n=q}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}N_0+\sum_{n\ge0}\frac1{n!}\sum_{q_1+\dots+q_n=q-1}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}P_*, \]

\(q_i\ge1\) (finite sums in which only \(F^{(q')}\) with \(q'<q\) occur; \(Y^{(1)}=P_*\)). \(Z^{(q)}\) is the part of \(Y^{(q)}\) with \(l=0\), and \(F^{(q)}\) is given by (8.3) for \(Y=Y^{(q)}-Z^{(q)}\). So \(\mathrm{ad}_{F^{(q)}}N_0=\{N_0,F^{(q)}\}_I=Z^{(q)}-Y^{(q)}\).

*Claim: there are \(\ell^{(q)}\), depending only on \(q\) and the given quantities, and \(\sigma^{(q)}\in[\frac{13}8,\frac{15}8]\) such that \(Y^{(q)},Z^{(q)},F^{(q)}\in\mathcal F_{\ell^{(q)}}\), \(\mathsf n_{k,\sigma^{(q)}}(Y^{(q)})\prec\nu_kI_ka_k^{2q\kappa}\), \(\mathsf n_{k,\sigma^{(q)}}(F^{(q)})\prec I_ka_k^{2q\kappa}\).* For \(q=1\) this is Lemma 13 and (8.3). Let it be true for smaller indices. In the first sum the innermost term is \(Z^{(q_n)}-Y^{(q_n)}\), of the size \(\nu_kI_ka_k^{2q_n\kappa}\). By Lemma 8 (with \(h=I\)) every further operator \(\mathrm{ad}_{F^{(q_i)}}\) multiplies the size by \(I_k^{-1}\cdot I_ka_k^{2q_i\kappa}=a_k^{2q_i\kappa}\). So all terms have the size \(\nu_kI_ka_k^{2q\kappa}\). In the second sum we start with \(P_*\), of the size \(\nu_kI_ka_k^{2\kappa}\), and obtain the same. The number of the brackets is bounded in terms of \(K_2\), so the losses in \(\sigma\) can be fixed in advance.

Let \(F=\sum_{q\le K_2}F^{(q)}\), \(Z=\sum_{q\le K_2}Z^{(q)}\). Apply Taylor's formula (5.2) (with \(K_2\) in place of \(K_1\)) to \(G=N_0+P_*\), and put \(T''=\mathrm{ad}_F^{K_2+1}(N_0+P_*)\). In the finite sum insert \(F=\sum F^{(q)}\), and call \(q_1+\dots+q_n\), respectively \(q_1+\dots+q_n+1\), the order of \(\frac1{n!}\mathrm{ad}_{F^{(q_1)}}\cdots\mathrm{ad}_{F^{(q_n)}}N_0\), respectively of the same expression with \(P_*\). The term of order \(0\) is \(N_0\). For \(1\le q\le K_2\) all terms of order \(q\) occur (they have \(n\le q\)), and their sum is \(Y^{(q)}+\mathrm{ad}_{F^{(q)}}N_0=Z^{(q)}\). Let \(T'\) be the sum of the remaining terms, which have orders \(q>K_2\). There are finitely many, and a term of order \(q\) has the size \(\nu_kI_ka_k^{2q\kappa}\). In \(T''\) all orders are at least \(K_2+1\). All ranges which occur are bounded by a number \(L\) which depends only on \(K_2,\ell_1,\ell_2\), and these numbers were defined without reference to \(L\). ∎

By (7.4) and Lemma 14 \(\langle F\rangle^I_{W,k,\frac32}\prec a_k^{2\kappa s}\). So for small \(A\) (7.3) can be applied with \(h=I\), \(\sigma=\frac{11}8\), \(\delta=\frac18\). We write \(\varphi_F^{\pm1}=(\theta+a^\pm,y+b^\pm,\eta)\); then

\[ |a_k^\pm|_{W,k,\frac{11}8},\ |b_k^\pm|_{W,k,\frac{11}8}\prec a_k^{2\kappa s}. \tag{8.4}\]

Together with Lemma 13 we obtain, up to a function of \(\eta\),

\[ H^{(N)}\circ\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1=N_0+Z+T,\qquad T=T'+\int_0^1\frac{(1-t)^{K_2}}{K_2!}T''\circ\varphi_F^tdt+T_4\circ\varphi_F^1, \]

and by (7.3), (7.4), (8.1) and Lemmas 13, 14

\[ [T]_{W,\frac{11}8}\le[T']_{W,\frac32}+[T'']_{W,\frac32}+[T_4]_{W,\frac32}\le\sum_ka_k^{-3n_*+\frac15(K_2+1)\kappa}+2A^{20}\le3A^{20}. \tag{8.5}\]

## 9. The torus through the given point in finite volume

### 9.1 The theorem on tori through a given point

*From series in \(\eta\) to functions of \(v\).* For \(f\in C^1(\mathsf B)\) let \(\|f\|_0=\sup_{\mathsf B}|f|+2^{-m_0}\sum_i\sup_{\mathsf B}|\partial_{v_i}f|\). Let \(f=\sum_\alpha f_\alpha\eta^\alpha\), and let \(\eta\) be given by (6.4). Then \(\partial_{v_i}=\tau_i^{-1}\partial_{\eta_i}=2^{m_0}g_{0,i}\partial_{\eta_i}\). With \(g_0(\alpha)=\max_{\operatorname{supp}\alpha}g_{0,i}\), \(g_0(0)=1\), it follows that

\[ \|f\|_0\le\sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha),\qquad\sum_i\sup_{\mathsf B}|\partial_{v_i}f|\le2^{m_0}\sum_\alpha|f_\alpha||\alpha|g_0(\alpha). \tag{9.1}\]

We have \(g_0(\alpha)\le g_{0,k}W_k(\alpha)^{1/2}\) for every \(k\). Hence, by \(1+n\le4e^{n/4}\),

\[ \sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha)\le4g_{0,k}\bigl(|f|_{W,k,\frac14}\bigr)^{1/s}\qquad(k\in\Lambda). \tag{9.2}\]

We quote Theorem 3 of [D] in the case \(p_j=1\) (the numbers \(p_j\) there are weights which are needed only for partial differential equations). Let \(g_0(l)=\max_{\operatorname{supp}l}g_{0,j}\) for \(l\ne0\), \(g_0(0)=1\), and for a series \(F=\sum_{l,m}F_{l,m}(v)e^{\mathrm il\cdot\theta}y^m\) with coefficients in \(C^1(\mathsf B)\)

\[ [\![F]\!]=\sum_lg_0(l)\sup_{k\in\Lambda}\ \sum_{m:(l,m)\ni k}I_k^{-s}W_k^\flat(l,m)\,\|F_{l,m}\|_0^s\,e^{s|(l,m)|}. \]

(This is \([\![F]\!]_{0,1}\) in [D], (2.2).)

**Theorem D** ([D], Theorem 3). *There is an absolute constant \(m_*\) with the following property. Let \(\Lambda\) be finite, \(I_j>0\), \(m_0\in\mathbb N\), \(m_0\ge m_*\), \(0<\tau_j\le2^{-m_0}\), \(v^0\in\mathbb R^\Lambda\), \(g_{0,j}=2^{-m_0}/\tau_j\), \(\mathsf B=\prod_{j\in\Lambda}[v_j^0-\tau_j,v_j^0+\tau_j]\). Let*

\[ H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(v)I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}(v)=\mathsf e_j+v_j+\zeta_j(v),\quad\mathsf e_j\in\mathbb R, \]

*be a real series in \((\theta,y)\) with coefficients in \(C^1(\mathsf B)\), \(R_0\) of degree \(\le1\) in \(y\) and without constant term, \(Q_0\) with monomials of degree \(\ge2\) in \(y\) only, let \(\theta^*:\mathsf B\to\mathbb R^\Lambda\) be \(C^1\), and assume*

* *(H1) \(\sum_i\sup_{\mathsf B}|\partial_{v_i}\zeta_j|\le\frac14\) for all \(j\);*
* *(H2) \([\![R_0]\!]\le2^{-m_0/2}\);*
* *(H3) \([\![Q_0]\!]\le2^{-0.4m_0}\);*
* *(H4) \(\tau_j\sum_i\sup_{\mathsf B}|\partial_{v_i}\theta^*_j|\le\frac1{16}\) for all \(j\).*

*Then there is a Borel set \(\mathbf G\subset\mathsf B\), whose complement in \(\mathsf B\) has at most the probability \(2^{-0.07m_0}\) with respect to the uniform distribution on \(\mathsf B\), and for \(v\in\mathbf G\) there are \(\omega,z,\mathsf x^*\in\mathbb R^\Lambda\) and real analytic maps \(\mathsf a,\mathsf b:\mathbb T^\Lambda\to\mathbb R^\Lambda\), such that with \(\mathbf K(\theta)=(\theta+\mathsf a(\theta),z+\mathsf b(\theta))\):*

*(a) for every \(\theta\in\mathbb T^\Lambda\) the function \(t\mapsto\mathbf K(\theta+t\omega)\) is a solution of the equations (7.9) of \(H_0\) at the parameter value \(v\);*

*(b) \(\mathbf K(\mathsf x^*)=(\theta^*(v),0)\);*

*(c) \(\sum_lW_k^\flat(l)|\mathsf a_{k,l}|^se^{s|l|/2}\le2^{-0.2m_0}\), \(\sum_lW_k^\flat(l)|\mathsf b_{k,l}|^se^{s|l|/2}\le2^{-0.2m_0}\) and \(|z_k|\le2^{-2.6m_0}\) for all \(k\);*

*(d) \(|\omega_j-\omega_j^{(0)}(v)|\le3\cdot2^{-5m_0}\) for all \(j\), and \(\omega\) is a Borel function of \(v\in\mathbf G\). There are integers \(m_0<m_1<m_2<\dots\), which depend only on \(m_0\), such that for the uniform distribution on \(\mathsf B\) the set \(\{v\in\mathbf G:|l\cdot\omega(v)|\le2^{-2m_n}\}\) has at most the probability \(8\cdot2^{-m_n}\), if \(l\in\mathbb Z^\Lambda\setminus\{0\}\) and \(n\ge0\) satisfy \(|l|\le2^{m_n}\) and \(2^{-m_n}\le\min_{\operatorname{supp}l}\tau_j\).*

(In [D] the supremum over \(k\) in (c) stands inside the sum over \(l\); so (c) is a consequence of the statement there. The estimate of \(\mathsf x^*-\theta^*\) and part (e) of that theorem are not needed here.)

### 9.2 Verification of the hypotheses

Let \((\mathsf B,\theta^0)\) be an admissible pair, and let \(F,Z,T\) be as in Section 8. Let

\[ (\theta^*(\eta),y^*(\eta))=\varphi_F^{-1}(\theta^1(\eta),y^1(\eta),\eta),\qquad S(\theta,y,\eta)=(\theta,y+y^*(\eta),\eta). \]

These are the coordinates of the given point after both normal forms. By (8.4), (7.11) and (7.2) (for the substitution \((\theta,y)\mapsto(\theta+\theta^1(\eta)-\theta^0,y+y^1(\eta))\) with \(\sigma=\frac54\), \(\delta=\frac12\), and then \(\theta=\theta^0\), \(y=0\)), as \(1-\beta\ge4\kappa\),

\[ |\theta_k^*-\theta_k^0|_{W,k,\frac54},\ |y_k^*|_{W,k,\frac54}\prec a_k^{2\kappa s}. \tag{9.3}\]

Let \(H_0=(N_0+Z+T)\circ S\), without the monomials in \(\eta\) only. By (7.2) (with \(\sigma=\frac54\), \(\delta=\frac12\)) and (8.5)

\[ [T\circ S]_{W,\frac54}\le[T]_{W,\frac{11}8}\le3A^{20}. \tag{9.4}\]

\(N_0\circ S\) is \(\sum_j\omega_j^B(\eta)I_jy_j\) up to a function of \(\eta\). \(Z\circ S=Z(y+y^*(\eta),\eta)\) does not depend on \(\theta\); its part of degree one in \(y\) is \(\sum_j\zeta_j^{(2)}I_jy_j\) with \(\zeta^{(2)}_j(\eta)=I_j^{-1}(\partial_{y_j}Z)(y^*(\eta),\eta)\). By (6.7) and \(\mathcal J_m=\xi_m\) at the given point, \(\omega_j^B=\lambda_j+v_j+\sum_{m\ne j}B_{jm}^\le\xi_m+r_j\). So \(H_0\) has the form required in Theorem D, with \(\mathsf e_j=\lambda_j\),

\[ \omega_j^{(0)}=\lambda_j+v_j+\zeta_j,\qquad\zeta_j=\sum_{m\ne j}B_{jm}^\le\frac{v_m}{B_{mm}}+r_j+\zeta^{(2)}_j, \]
\[ R_0=(T\circ S)_{\le1}\text{ (without monomials in }\eta\text{ only)},\qquad Q_0=(Z\circ S)_{\ge2}+(T\circ S)_{\ge2}; \]

the indices denote the parts of degree \(\le1\) and \(\ge2\) in \(y\). We verify the hypotheses for small \(A\). \(0<\tau_j\le2^{-m_0}\) is contained in (4.2), and \(m_0\) is large if \(A\) is small.

*(H1).* The first term of \(\zeta_j\) contributes at most \(\sum_{m\ne j}|B_{jm}|/|B_{mm}|\le\frac18\), by (T). For \(r_j\) we use (9.1). Only \(\alpha\ne0\) contribute, and for these \(g_0(\alpha)\prec g_{0,j}\), since \(\operatorname{supp}\alpha\cup\{j\}\in\mathcal R_{\ell_1}\). So by Lemma 10(b) \(\sum_i\sup|\partial_{v_i}r_j|\prec2^{m_0}g_{0,j}\,\mathsf n(r_j-r_j(0))\prec\tau_j^{-1}\tau_ja_j^{1-\beta}=a_j^{1-\beta}\). For the third term: differentiation with respect to \(y_j\) multiplies a coefficient by \(m_j\le|\lambda|\) and does not enlarge the support. So (7.2) (with \(\sigma=\delta=1\), and then \(y=0\)) and (7.4) give

\[ |\zeta^{(2)}_j|_{W,j,1}\le C\langle Z\rangle^I_{W,j,\frac32}\prec(\nu_ja_j^{2\kappa})^s, \tag{9.5}\]

and by (9.1), (9.2) \(\sum_i\sup|\partial_{v_i}\zeta^{(2)}_j|\le4\cdot2^{m_0}g_{0,j}(|\zeta_j^{(2)}|_{W,j,1})^{1/s}\prec\tau_j^{-1}\nu_ja_j^{2\kappa}=a_j^\kappa\). For small \(A\) the sum of the last two contributions is at most \(\frac18\).

*(H2), (H3).* Let \(G\) be a series in \((\theta,y,\eta)\). By (9.1) \(\|G_{l,m}\|_0^s\le C\sum_\alpha|G_{l,m,\alpha}|^sg_0(\alpha)^se^{s|\alpha|/4}\). For \(k\in\operatorname{supp}(l,m)\) we have \(I_k^{-s}W_k^\flat(l,m)=\max_{\operatorname{supp}(l,m)}(I_kI_j)^{-s/2}\le\max_{\operatorname{supp}(l,m)}I_j^{-s}\), and \(g_0(l)g_0(\alpha)^s\le\max_{\operatorname{supp}\lambda}g_{0,j}^2\) for \(\lambda=(l,m,\alpha)\). Hence \([\![G]\!]\le C[G]_{W,\frac54}\). With (9.4) this gives \([\![R_0]\!]\le CA^{20}\le A^{\kappa/20}\le2^{-m_0/2}\), and the contribution of \(T\circ S\) to \([\![Q_0]\!]\) is at most \(CA^{20}\).

\((Z\circ S)_{\ge2}\) contains only monomials with \(l=0\). Let \(k\in\operatorname{supp}m\). Since \(S\) replaces \(y_j\) by \(y_j+y_j^*(\eta)\), the monomials \(y^m\eta^\alpha\) of \(Z\circ S\) come only from monomials \(e_\mu\) of \(Z\) with \(k\in\operatorname{supp}\mu\). As \(W_k^\flat(m)g_0(\alpha)^s\le g_{0,k}^sW_k(m,\alpha)\), (7.2) (with \(\sigma=\delta=1\)) and (7.4) show

\[ [\![(Z\circ S)_{\ge2}]\!]\le C\sup_kg_{0,k}^s\langle Z\rangle^I_{W,k,\frac32}\le\sup_kC_\delta\bigl(2^{-m_0}\tau_k^{-1}\nu_ka_k^{2\kappa-\delta}\bigr)^s=\sup_kC_\delta\bigl(2^{-m_0}a_k^{\kappa-\delta}\bigr)^{1/10}\le CA^{0.06\kappa}, \]

with \(\delta=\frac\kappa2\) and (4.2). As \(2^{-0.4m_0}\ge A^{0.04\kappa}\), (H3) holds for small \(A\).

*(H4).* We have \(\tau_j2^{m_0}=g_{0,j}^{-1}\). By (9.1), (9.2), (9.3) \(\tau_j\sum_i\sup|\partial_{v_i}\theta_j^*|\le g_{0,j}^{-1}\cdot4g_{0,j}\bigl(|\theta_j^*-\theta_j^0|_{W,j,\frac14}\bigr)^{1/s}\prec a_j^{2\kappa}\), which is at most \(\frac1{16}\) for small \(A\).

So Theorem D provides a set \(\mathbf G=\mathbf G(\mathsf B,\theta^0)\) for every admissible pair.

*Non-resonance.* Let \(m_n\) be the integers of Theorem D(d). For each \(l\in\mathbb Z^J_{\rm fin}\setminus\{0\}\) choose \(n_l\in\mathbb N_0\) such that

\[ |l|\le2^{m_{n_l}},\qquad2^{-m_{n_l}}\le\min_{\operatorname{supp}l}\tau_j,\qquad\sum_l8\cdot2^{-m_{n_l}}\le A, \]

and put \(t_l=2^{-2m_{n_l}}>0\). These choices depend only on \(A\) and on the given quantities. Let \(\mathbf G'(\mathsf B,\theta^0)\) be the set of the \(v\in\mathbf G(\mathsf B,\theta^0)\) with \(|l\cdot\omega(v)|>t_l\) for all \(l\ne0\) with \(\operatorname{supp}l\subset\Lambda\). The probability of its complement for the uniform distribution on \(\mathsf B\) is at most

\[ 2^{-0.07m_0}+A\le3A^{0.007\kappa}. \tag{9.6}\]

### 9.3 The torus in the original variables

Let \(v\in\mathbf G'(\mathsf B,\theta^0)\); all functions are taken at this parameter value, and \(u^0\) is the given point, \(|u_j^0|^2=\xi_j\). Let

\[ K^{(N)}=\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1\circ S\circ\mathbf K:\mathbb T^\Lambda\to\mathbb C^\Lambda, \]

where the values of \(\varphi_{F_B}^1\) are read as points of \(\mathbb C^\Lambda\) by (7.5). \(S,\varphi_F^1\) preserve the form \(\sum_kI_kdy_k\wedge d\theta_k\), \(\Psi\) maps it to \(\sum\hat I_kd\hat y_k\wedge d\theta_k\), and \(\varphi_{F_B}^1\) preserves the latter. So by Theorem D(a) \(t\mapsto K^{(N)}(\theta+t\omega)\) is a solution of the equations \(\mathrm i\dot u_j=\partial H^{(N)}/\partial\bar u_j\) for every \(\theta\in\mathbb T^\Lambda\), and by Theorem D(b) and the definitions of \(\theta^*,y^*,\theta^1,y^1\)

\[ K^{(N)}(\mathsf x^*)=\varphi_{F_B}^1\circ\Psi\circ\varphi_F^1(\theta^*,y^*)=\varphi_{F_B}^1\circ\Psi(\theta^1,y^1)=u^0. \tag{9.7}\]

*Estimates.* For functions \(f\) of \(\theta\) let \(|f|^\flat_k=\sum_lW_k^\flat(l)|f_l|^se^{s|l|/2}\); this is submultiplicative. By Theorem D(c), (9.3) and \(2^{-0.2m_0}\le2A^{\kappa/50}\) we have \(|\mathsf a_k|^\flat_k\), \(|z_k+y_k^*+\mathsf b_k|^\flat_k\le CA^{\kappa/50}\). For fixed \(\eta\in[-1,1]^\Lambda\) the quasi-norms of \(a_k^\pm,b_k^\pm,a_k^B,b_k^B\), as functions of \((\theta,y)\), with the weight \(W^\flat\) are not larger than those in (8.4), (7.6), because \(W_k^\flat\le W_k\). We use (7.2) for the weight \(W^\flat\), with \(\sigma=\delta=\frac12\), first for \(\varphi_F^1\) and the substitution \((\theta,y)\mapsto(\theta+\mathsf a(\theta),y+z+y^*+\mathsf b(\theta))\), at \(y=0\):

\[ \varphi_F^1\circ S\circ\mathbf K(\theta)=(\theta+a^{(1)}(\theta),b^{(1)}(\theta)),\qquad|a_k^{(1)}|_k^\flat,\ |b_k^{(1)}|_k^\flat\le CA^{\kappa/50}. \tag{9.8}\]

Then \(\Psi(\theta+a^{(1)},b^{(1)})=(\theta+a^{(1)},b^{(2)})\) with \(b_k^{(2)}=\hat I_k^{-1}(\xi_k'-\xi_k+I_kb_k^{(1)})\), and by Lemma 10(b) \(|b_k^{(2)}|_k^\flat\prec a_k^{s(1-\beta)}+a_k^{s(n_*-1-\kappa)}\). Since \(1-\beta\ge4\kappa>2\kappa\) and \(n_*-1-\kappa>2\kappa\), this is \(\prec a_k^{2\kappa s}\). Finally, by (7.6), \(\varphi_{F_B}^1(\theta+a^{(1)},b^{(2)})=(\theta+a^{(3)},b^{(3)})\) with

\[ |a_k^{(3)}|_k^\flat\le CA^{\kappa/50},\qquad|b_k^{(3)}|_k^\flat\prec a_k^{2\kappa s}. \]

So \(K_k^{(N)}(\theta)=(\xi_k+\hat I_kb_k^{(3)})^{1/2}e^{-\mathrm i(\theta_k+a_k^{(3)})}=:|u_k^0|e^{-\mathrm i\theta_k}(1+g_k(\theta))\). As \(\hat I_k\le\xi_k\), the power series of \((1+x)^{1/2}\) and \(e^x\) give, together with \(|b_k^{(3)}(\theta)|\le(|b_k^{(3)}|_k^\flat)^{1/s}\prec a_k^{2\kappa}\) for real \(\theta\), for small \(A\)

\[ |g_k|_k^\flat\le A^{\kappa/60},\qquad\bigl||K_k^{(N)}(\theta)|^2-|u_k^0|^2\bigr|=\hat I_k|b_k^{(3)}(\theta)|\le a_k^\kappa|u_k^0|^2\qquad(k\in\Lambda,\ \theta\in\mathbb T^\Lambda). \tag{9.9}\]

*Frequencies.* In the coordinates \((\theta,y)\) of Lemma 13 the solution is \((\theta(t),y(t))=(\theta+t\omega+a^{(1)}(\theta+t\omega),b^{(1)}(\theta+t\omega))\), and \(|y_k(t)|\le1\) by (9.8). So \(\omega_k\) is the mean value of \(\dot\theta_k\), and by (7.9) and Lemma 13

\[ \dot\theta_k-\omega_k^B=I_k^{-1}\partial_{y_k}P_*+I_k^{-1}\partial_{y_k}T_4 . \]

At real points with \(|y_j|\le1\) the first term is bounded by \(CI_k^{-1}\mathsf n_{k,\frac{15}8}(P_*)\prec\nu_ka_k^{2\kappa}=a_k^{n_*-\kappa}\). For the second one we use that \(W(\lambda)\ge I_k^{-s}g_{0,k}^2\) for \(\lambda\ni k\), so that \(\sum_{\lambda\ni k}|T_{4,\lambda}|^se^{\frac{15}8s|\lambda|}\le2A^{20}I_k^sg_{0,k}^{-2}\) and

\[ I_k^{-1}|\partial_{y_k}T_4|\le C\bigl(2A^{20}g_{0,k}^{-2}\bigr)^{1/s}=C'A^{200}(2^{m_0}\tau_k)^{20}\le\tau_k . \]

As \(\tau_k=a_k^{n_*-2\kappa}\) and \(n_*-2\kappa>1+\kappa\), we obtain \(|\omega_k-\omega_k^B|\prec a_k^{1+\kappa}\). By (6.7) and Lemma 10 \(|\omega_k^B-\lambda_k-\sum_mB_{km}^\le|u_m^0|^2|\prec a_k^{2-\beta}\). Finally let \(m\in\Lambda\), \(\{k,m\}\notin\mathcal R_1\). Then \(|k-m|>\frac12\varrho_k\): otherwise \(\log\frac1{a_m}\ge\log\frac1{a_k}-M\log(1+|k-m|)\ge\frac12\log\frac1{a_k}\) for small \(A\), so \(|k-m|\le\frac12\varrho_k\le\min(\varrho_k,\varrho_m)\) and \(\{k,m\}\in\mathcal R_1\). So by (P) and (4.4) \(|B_{km}|\le c_0e^{-\gamma|k-m|}\le c_0e^{-\gamma|k-m|/2}a_k^{\gamma C_0/4}\le c_0e^{-\gamma|k-m|/2}a_k^2\). Altogether, with \(c_2=\frac12\min(\kappa,1-\beta)\) and small \(A\),

\[ \Bigl|\omega_k-\lambda_k-\sum_{m\in\Lambda}B_{km}|u_m^0|^2\Bigr|\le a_k^{1+c_2}\qquad(k\in\Lambda). \tag{9.10}\]

## 10. Infinite volume: proof of Theorem 3

### 10.1 The sets of good points

Let \(\Lambda_\infty=J\). For \(l\in\mathbb Z^J_{\rm fin}\) let \(W_j^\flat(l)=\max_{i\in\operatorname{supp}l\cup\{j\}}(I_j/I_i)^{s/2}\); for \(\operatorname{supp}l\cup\{j\}\subset\Lambda_N\) this is the number used before. For \(N\in\mathbb N\cup\{\infty\}\) let \(\mathcal A_N\) be the set of all \(u\in\mathbb C^{\Lambda_N}\) with \(0.4a_j\le|u_j|^2\le1.1a_j\) \((j\in\Lambda_N)\) for which there are \(\omega\in\mathbb R^{\Lambda_N}\), \(\mathsf x\in\mathbb T^{\Lambda_N}\) and functions \(g_j(\theta)=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}\) on \(\mathbb T^{\Lambda_N}\) \((j\in\Lambda_N\), \(l\in\mathbb Z^J_{\rm fin}\), \(\operatorname{supp}l\subset\Lambda_N)\) such that with \(K_j(\theta)=|u_j|e^{-\mathrm i\theta_j}(1+g_j(\theta))\)

1. \(\sum_l|g_{j,l}|^s\,W_j^\flat(l)\,e^{s|l|/2}\le A^{\kappa/60}\) for all \(j\in\Lambda_N\);
2. \(|\omega_j-\lambda_j-\sum_{i\in\Lambda_N}B_{ij}|u_i|^2|\le a_j^{1+c_2}\) for all \(j\in\Lambda_N\);
3. \(|l\cdot\omega|\ge t_l\) for all \(l\ne0\) with \(\operatorname{supp}l\subset\Lambda_N\);
4. \(K(\mathsf x)=u\), and \(\bigl||K_j(\theta)|^2-|u_j|^2\bigr|\le a_j^\kappa|u_j|^2\) for all \(j\in\Lambda_N\), \(\theta\in\mathbb T^{\Lambda_N}\);
5. for every \(\theta\in\mathbb T^{\Lambda_N}\) the function \(t\mapsto K(\theta+t\omega)\) is a solution of \(\mathrm i\dot u_j=\partial H^{(N)}/\partial\bar u_j\) \((j\in\Lambda_N)\), respectively of (1.7) if \(N=\infty\).

**Lemma 15.** *Let \(A\) be small. Let \(N_n\in\mathbb N\) \((n\in\mathbb N)\) and \(N\in\mathbb N\cup\{\infty\}\) be such that either \(N_n=N\) for all \(n\), or \(N=\infty\) and \(N_n\to\infty\). Let \(u^{(n)}\in\mathcal A_{N_n}\) and \(u^{(n)}_j\to u_j\) for all \(j\in\Lambda_N\). Then \(u\in\mathcal A_N\). In particular \(\mathcal A_N\) is closed for \(N<\infty\).*

*Proof.* Let \(\omega^{(n)},\mathsf x^{(n)},g^{(n)},K^{(n)}\) belong to \(u^{(n)}\). We regard \(g_j^{(n)}\) as functions on \(\mathbb T^{\Lambda_N}\), and put \(g_{j,l}^{(n)}=0\) if \(\operatorname{supp}l\not\subset\Lambda_{N_n}\). By 1. and 2. all coefficients \(g_{j,l}^{(n)}\) and, for fixed \(j\), the numbers \(\omega_j^{(n)}\) are bounded. By a diagonal argument we may assume, after passing to a subsequence, that \(g_{j,l}^{(n)}\to g_{j,l}\), \(\omega_j^{(n)}\to\omega_j\), \(\mathsf x_j^{(n)}\to\mathsf x_j\) in \(\mathbb T\) for all \(j,l\). By Fatou's lemma 1. holds for \(g_{j,l}\). As \(\sum_i|B_{ij}|<\infty\) and \(|u_i^{(n)}|^2\le1.1a_i\), 2. holds in the limit, and 3. is clear.

*Uniform convergence.* Let \(j\) and \(X>0\) be given. The set \(\mathcal L_X=\{l:W_j^\flat(l)e^{s|l|/4}\le X\}\) is finite, since \(W_j^\flat(l)\ge(I_j/I_i)^{s/2}\) for \(i\in\operatorname{supp}l\), and \(I_i\to0\) for \(|i|\to\infty\). By 1. and \(\sum x_l\le(\sum x_l^s)^{1/s}\)

\[ \sum_{l\notin\mathcal L_X}|g_{j,l}^{(n)}|e^{|l|/4}\le\Bigl(\sum_{l\notin\mathcal L_X}|g_{j,l}^{(n)}|^se^{s|l|/4}\Bigr)^{1/s}\le\Bigl(\frac{A^{\kappa/60}}X\Bigr)^{1/s} \]

uniformly in \(n\), and the same is true for \(g_{j,l}\). Hence \(g_j^{(n)}\to g_j:=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}\) uniformly on \(\mathbb T^{\Lambda_N}\), and \(g_j\) is continuous. Let \(K_j(\theta)=|u_j|e^{-\mathrm i\theta_j}(1+g_j(\theta))\). Then \(K_j^{(n)}\to K_j\) uniformly. This gives 4.: \(K_j(\mathsf x)=\lim K_j^{(n)}(\mathsf x^{(n)})=\lim u_j^{(n)}=u_j\), and the estimate passes to the limit.

*The equations.* For \(\theta\in\mathbb T^{\Lambda_N}\)

\[ |g_j^{(n)}(\theta+t\omega^{(n)})-g_j(\theta+t\omega)|\le\sup|g_j^{(n)}-g_j|+|g_j(\theta+t\omega^{(n)})-g_j(\theta+t\omega)|\to0 \]

locally uniformly in \(t\), because the Fourier series of \(g_j\) converges absolutely and \(\omega^{(n)}\to\omega\) componentwise. (If \(N=\infty\), the components of \(\theta\) and \(\omega^{(n)}\) outside of \(\Lambda_{N_n}\) do not occur in \(g^{(n)}\); let these components of \(\omega^{(n)}\) be \(0\).) So \(K_j^{(n)}(\theta+t\omega^{(n)})\to K_j(\theta+t\omega)\) locally uniformly in \(t\), for every \(j\). All these functions are bounded by \(2\). By (P) the series \(\partial P/\partial\bar u_j\) converges absolutely and uniformly on \(\{|u_i|\le2\ \forall i\}\), and \(\partial P^{(N_n)}/\partial\bar u_j\) is a partial sum of it, which for \(N_n\to\infty\) contains every given term if \(n\) is large. So one can pass to the limit in the integrated equations. This is 5. ∎

### 10.2 Probability

**Lemma 16.** *There are \(C\ge1\) and \(c>0\), depending only on the given quantities, such that \(\mathbb P(u^{(N)}\notin\mathcal A_N)\le CA^c\) for small \(A\) and all \(N\in\mathbb N\), where \(u^{(N)}=E_N(q^0|_{\Lambda_N})\).*

*Proof.* If \((\mathsf B,\theta^0)\) is admissible and \(v\in\mathbf G'(\mathsf B,\theta^0)\), the point \(u=(v,\theta^0)\) belongs to \(\mathcal A_N\): this is (6.5), (9.9), (9.10), the definition of \(\mathbf G'\), (9.7) and the statement before it. For \(u=(v,\theta^0)\in\mathcal U_N^1\) (Lemma 11) let \(\mathsf B(v)\) be the box which contains \(v\). Then \((\mathsf B(v),\theta^0)\) is admissible. For every admissible pair \(\mathsf B\times\{\theta^0\}\subset\mathcal U_N\), and by (9.6) the set \(\{v\in\mathsf B:(v,\theta^0)\notin\mathcal A_N\}\), which is a Borel set by Lemma 15, has at most the measure \(3A^{0.007\kappa}|\mathsf B|\). The law of \(u^{(N)}\) has a constant density \(\rho_N\) on \(\mathcal U_N\) in the coordinates \((v,\theta^0)\). So by Fubini's theorem

\[ \mathbb P(u^{(N)}\in\mathcal U_N^1\setminus\mathcal A_N)\le\sum_{\mathsf B}\int_{\{\theta^0:\,\mathsf B\times\{\theta^0\}\subset\mathcal U_N\}}3A^{0.007\kappa}\,|\mathsf B|\,\rho_N\,d\theta^0\le3A^{0.007\kappa}\,\mathbb P(u^{(N)}\in\mathcal U_N)=3A^{0.007\kappa} \]

(for the \(\theta^0\) in the domain of integration for which \((\mathsf B,\theta^0)\) is not admissible, \(\mathsf B\times\{\theta^0\}\) does not meet \(\mathcal U_N^1\)). Together with Lemma 11 this proves the lemma. ∎

### 10.3 Proof of Theorem 3

Let \(\mathcal G\) be the set of all \(z\in\operatorname{supp}\mathbf m\) with \(u^{(N)}\in\mathcal A_N\) for infinitely many \(N\in\mathbb N\). It is a Borel set, and \(\mathbf m(\mathcal G)\ge\limsup_N\mathbb P(u^{(N)}\in\mathcal A_N)\ge1-CA^c\) by Lemma 16. Let \(z\in\mathcal G\). By (E) \(u_j^{(N)}=\sum_{|x|\le N}E_{jx}q_x^0\to u_j^0\) for every \(j\). So by Lemma 15 \(u^0\in\mathcal A_\infty\). In particular \(u_j^0\ne0\) for all \(j\). Let \(\omega,\mathsf x,g_j,K\) be as in the definition of \(\mathcal A_\infty\) for \(u=u^0\). They have the properties required in Theorem 3:

*(iii)* From 1., \(W_j^\flat\ge1\) and \(1/s=10\) we get \(\sum_l|g_{j,l}|e^{|l|/2}\le A^{\kappa/6}\). The second estimate is contained in 4.

*(ii)* is 3. and 2.

*(i)* The first statement is 5. and 4. *Uniqueness:* let \(u,u'\) be two solutions of (1.7) on \([-\tau,\tau]\) with \(u(0)=u'(0)\) and \(|u_j(t)|,|u_j'(t)|\le X\) for all \(j,t\). The functions \(e^{\mathrm i\lambda_jt}(u_j-u_j')\) have the derivatives \(-\mathrm ie^{\mathrm i\lambda_jt}(\partial P/\partial\bar u_j(u)-\partial P/\partial\bar u_j(u'))\). By (P) their moduli are at most \(C(X)\sup_i|u_i-u_i'|\) with \(C(X)\) independent of \(j\). So \(\mathsf u(t)=\sup_j|u_j(t)-u'_j(t)|\le2X\) satisfies \(\mathsf u(t)\le C(X)|\int_0^t\mathsf u(t')dt'|\), hence \(\mathsf u=0\). The solution \(K(\mathsf x+t\omega)\) is bounded in \(j\) and \(t\) by 4.

*(iv)* By (iii) \(\sum_l|g_{j,l}|e^{|l|/2}\le\frac1{10}\) for small \(A\). So \(|g_j|\le\frac1{10}\), and \(K\) is continuous. Let \(K(\theta)=K(\theta')\), and let \(d_j\in[0,\pi]\) be the distance of \(\theta_j-\theta_j'\) to \(2\pi\mathbb Z\). From \(e^{-\mathrm i(\theta_j-\theta_j')}=(1+g_j(\theta'))/(1+g_j(\theta))\) and \(|l|\le e^{|l|/2}\)

\[ \tfrac2\pi d_j\le|e^{-\mathrm i(\theta_j-\theta'_j)}-1|\le\tfrac{10}9|g_j(\theta)-g_j(\theta')|\le\tfrac{10}9\sum_l|g_{j,l}||l|\,\sup_id_i\le\tfrac19\sup_id_i . \]

So \(\sup_jd_j\le\frac\pi{18}\sup_id_i\), i.e. \(\theta=\theta'\). As \(\mathbb T^J\) is compact, \(K\) is a homeomorphism onto its image. Since \(l\cdot\omega\ne0\) for \(l\ne0\), \(\{\theta+t\omega:t\in\mathbb R\}\) is dense in \(\mathbb T^J\) by Kronecker's theorem (applied to finitely many coordinates).

*(v)* \(K_j(\theta+t\omega)=|u_j^0|e^{-\mathrm i(\theta_j+t\omega_j)}\sum_l(\delta_{l,0}+g_{j,l})e^{\mathrm il\cdot\theta}e^{\mathrm itl\cdot\omega}\) is an absolutely and uniformly convergent series of exponentials \(e^{\mathrm it\tau}\), \(\tau\in\mathbb R\), hence almost periodic. Theorem 3 is proved. ∎

## 11. What this does and does not settle

*What is proved.* For fixed equations with hopping between the sites, in every dimension, most initial data of a given polynomial decay (with respect to the product measure \(\mathbf m\), for small amplitude \(A\)) lie on invariant tori of full dimension. The solutions are almost periodic, and their profile \(|q_x(t)|^2\sim Aw_x^{-M}\) is preserved for all times. For the Maryland model this holds for \(M>4d\), small \(|\varepsilon|\) and almost every phase \(\vartheta\); for certain limit-periodic potentials it holds for every \(M>0\).

*What is not proved.*

1. *All data.* For every \(A\) there remains an exceptional set of data of measure at most \(CA^c\), about which nothing is said. (For all data in \(\ell^2\), every hopping and every phase without a pole there are bounds for the decay of the maximum and for the growth of the moments in the note with the same file name in the folder `targets/p189`.) The good set is not shown to contain an open set, and no stability of the tori or of the solutions on them is claimed.

2. *The random potential.* If the \(V_x\) are independent random variables with a common density and \(\varepsilon\ne0\), Theorem 3 does not apply directly, for two reasons. First, it needs the non-resonance condition (N) with \(p=5\) for the eigenvalues of \(\varepsilon\mathbf T+V\), i.e. a polynomial lower bound for \(|\lambda_{j_1}+\lambda_{j_2}-\lambda_{j_3}-\lambda_{j_4}|\) which holds for almost every \(V\) and all quadruples, with a loss which is subexponential in their diameter. Such a bound is not proved here. Secondly, almost surely there are infinitely many pairs of neighbouring sites with \(|V_x-V_y|\ll|\varepsilon|\). There two eigenfunctions are spread over both sites, so that (E) and (T) are violated. These resonant groups of sites need a separate treatment. (For \(\varepsilon=0\), or for a coupling in the nonlinear part only, see [A] and [D].) *Added later on 30 December 2026:* for \(d=1\) and independent \(V_x\) with a uniform distribution both difficulties are treated in `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`, for data which decrease at least like a very large power of \(|x|\). For \(d\ge2\) and large disorder see `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`.

3. *Optimality.* The bound \(4d\) is what the simple estimate of Section 2.4 gives. In (1.8) the term \(\varsigma\) is due to the use of absolute values of the small divisors in the normal form. We do not know if it is necessary.

4. *Other rates of decay.* The proof uses the polynomial decay in (R1): on sets of logarithmic diameter the amplitudes are comparable up to factors \(a^{-\delta}\). Exponentially decaying data, or data which are concentrated on finitely many sites, are not treated.

5. *Order of the constants.* First \(\varepsilon_0\) is chosen, depending on \(d,\alpha,b_*,M\); then \(A_0\) depends also on \(\varepsilon\) and \(\vartheta\), and Theorem 1 contains no lower bound for \(A_0\). The null set of the phases depends on \(\varepsilon\).

6. *Powers of the nonlinearity.* The term \(b_x|q_x|^2q_x\) produces the twist. Pure higher nonlinearities \(|q_x|^{2m}q_x\), \(m\ge2\), are not treated as the leading term.

7. *Regularity in time.* The frequencies \(\lambda_j\) of the Maryland model are unbounded. We claim only that the components are almost periodic functions of \(t\) which are, by the equation, infinitely often differentiable. If \(\sup_j|\lambda_j|<\infty\), as in Theorem 2, then \(\sup_j|\omega_j|<\infty\), and by (iii) every component \(u_j\) extends to a bounded holomorphic function in a strip \(|\mathrm{Im}\,t|<c\).

*Remark, added after the audit.* One of the auditors found a shorter proof of a stronger form of Lemma 5: the lower bound holds for every exponent \(\varsigma>d\). With \(\varsigma\in(d,M-2d)\) Section 2.6 would then give Theorem 1 for \(M>3d\). The proof is in Section 5.1 of `AUDIT-MARYLAND-A.md`. Nobody else has checked it, and Theorem 1 was not changed.

## 12. What is due to others

Only texts which were read are cited for a statement, at the place given. Works which were not available are named only through the text in which they are quoted. The references which were added after the audit were read by the auditors, as far as is said in Section 7 of `AUDIT-MARYLAND-A.md` and in Section 11 of `AUDIT-MARYLAND-C.md`.

* *The Maryland model.* The explicit diagonalisation by the Cayley transform (Lemma 1) is well known. S. Jitomirskaya and F. Yang (arXiv:1909.12336v1, p. 1) describe the known proofs as "based on a Cayley transform that reduced the eigenvalue problem to solving certain explicit cohomological equation". The model was introduced by S. Fishman, D. R. Grempel and R. E. Prange (Phys. Rev. Lett. 49 (1982), 509–512 and 833–836), and the second paper shows that it is solvable. Localisation for small \(|\varepsilon|\) is due to J. Bellissard, R. Lima and E. Scoppola (Comm. Math. Phys. 88 (1983), 465–477), and for all couplings to A. L. Figotin and L. A. Pastur (Comm. Math. Phys. 95 (1984), 401–425) and B. Simon (Ann. Physics 159 (1985), 157–183); all as quoted in arXiv:2502.16397v1, pp. 2–4.

* *The question.* S. Liu, Y. Shi and Z. Zhang, arXiv:2502.16397v1 (23 February 2025), Theorem 1.1: for the nonlinearity \(\delta|u|^{2p}u\), small \(\delta\), a set of phases of measure close to \(1\) and \(0<\varepsilon<\tilde\varepsilon(\delta)\), where \(\tilde\varepsilon(\delta)\to0\) for \(\delta\to0\), quasi-periodic solutions with \(b\) frequencies and exponential decay in \(x\) near \(\sum_{k\le b}a_ke^{-\mathrm i\mu_{\beta_k}t}\phi_{\beta_k}\) for most \(a\in[1,2]^b\). (In Theorem 1 above \(\varepsilon\) is fixed and the amplitude is small, and the decay is polynomial.) Their equation with \(p=1\), \(\delta\ne0\) is (1.3) with \(b_x=\operatorname{sgn}\delta\) after \(q=|\delta|^{1/2}u\). Remark 1.1 (3), p. 3, asks for almost periodic solutions. Their Theorem 2.4 contains lower bounds for integer combinations of eigenvalues. As in our Lemmas 3 and 4, these are obtained from a Wronskian of the functions \(\cot\pi(\theta+j\cdot\alpha)\), which is a Vandermonde determinant ((2.16) and Remark 2.4 (2) there), and from the Diophantine condition. Lemmas 3–5 differ in the following points: they concern the exact function \(\Lambda_\varepsilon\) for a fixed \(\varepsilon\) and all quadruples of sites, and the relation \(\sum_il_i=0\) is used, which gives the power \(\eta^{1/2}\) in Lemma 4. Quasi-periodic solutions for \(d=1\) were constructed before by J. Geng and Z. Zhao (SIAM J. Math. Anal. 45 (2013), 3651–3689, as quoted in arXiv:2502.16397v1, p. 4). For other fixed quasi-periodic potentials they were constructed by J. Geng, J. You and Z. Zhao (Geom. Funct. Anal. 24 (2014), 116–158, \(d=1\)) and by Y. Shi and W.-M. Wang (arXiv:2405.17513v2; Forum Math. Sigma 14 (2026), e88, all \(d\)).

* *Long times.* R. Cui and Z. Zhao, arXiv:2605.16624v1 (15 May 2026; version 2 is a withdrawal, "covered by a submitted preprint"), Theorem 1.1: for the same equation with \(b_x=1\), small \(\varepsilon>0\) and most phases, if \(\|q(0)\|_s\le c\,\delta\) with small \(\delta\) in a weighted \(\ell^2\)-space of high order \(s\), then \(\|q(t)\|_s=O(\delta)\) for \(|t|\le\varepsilon^{-1}\delta^{-M_*}\). H. Cong, Y. Sun, Z. Zhang and J. Zhao (J. Differential Equations 490 (2027), as quoted in arXiv:2612.26818v1, p. 2) prove localisation of sufficiently localised data on arbitrarily long polynomial time scales for the nonlinear Maryland model on higher-dimensional lattices. For \(d=1\) and the tangent potential long times are the subject of X. Wu and Z. Zhang (Discrete Contin. Dyn. Syst. 56 (2026), 476–500, doi 10.3934/dcds.2026114), who by their introduction also bound the divisors by a Wronskian of Vandermonde type, and of H. Cong, Z. Cui, Y. Shi and Z. Zhang (J. Math. Phys. 67 (2026), 012701, doi 10.1063/5.0238889). L. Mi, Y. Sun, P. Wang and J. Zhao, arXiv:2612.26818v1 (16 December 2026): bounds for the second moment on super-polynomial times for \(d=1\) and random or cosine potentials. They write on p. 3 about the constructions by KAM theory: "The essential restriction is that these constructions establish localization only for initial data in a set of very small measure." The theorems above concern sets of large measure (for the measures \(\mathbf m\) and the potentials considered here). M. Johansson, G. Kopidakis and S. Aubry, arXiv:1007.1912v1 (12 July 2010), suggested on the basis of empirical arguments and numerical results that in the one-dimensional discrete nonlinear Schrödinger equation with a random potential part of the initial data generates almost periodic solutions on KAM tori.

* *The inverse spectral theorem* used for Theorem 2 is due to J. Pöschel (Comm. Math. Phys. 88 (1983), 447–463). It is quoted from D. Damanik and Z. Gan, arXiv:1207.5881v1, Theorem 4.1, and arXiv:1003.1695v3 (3 May 2010), Theorem 5.1 (p. 9). On p. 10 of the second paper Pöschel's own example with the algebra \(\mathcal M\) of Section 3.2 is given.

* *Tori of full dimension.* The line of work which begins with J. Fröhlich, T. Spencer and C. E. Wayne, J. Pöschel, and J. Bourgain is described in [A], [B] and [D]. The method of this note, the use of the initial datum itself as the parameter together with a KAM theorem for the torus through a given point, is that of [D] and [E]. For lattices with a fixed potential and without external parameters the closest result is due to H. Cong, Z. Liu, Z. Zhang and J. Zhao (J. Stat. Phys. 193 (2026), article 132, doi 10.1007/s10955-026-03701-3). From the abstract: "We prove that, for any fixed potential V, there are plenty of full-dimensional KAM tori in infinite-dimensional Hamiltonian systems with short-range interactions." There the actions decay faster than every power. (The article is not openly available, and its exact hypotheses on the coupling could not be compared.) See Section 7 of [E], where results on infinitely many rotators are described too. Tori of full dimension with a faster decay, for couplings of all pairs of sites, are constructed by H. Cong, W. Ding, Z. Zhang and J. Zhao, arXiv:2607.10259v1, and by D. Dolgopyat, B. Fayad and J. Paradela, arXiv:2605.15928v1; see Section 7 of [D].
