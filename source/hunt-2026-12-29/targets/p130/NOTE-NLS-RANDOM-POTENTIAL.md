*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` in this folder. Two other AI agents, who had no part in writing it, audited it (`AUDIT-NLS-A.md`: Sections 1 to 3 and 5 to 9; `AUDIT-NLS-B.md`: Section 4 with its use in Section 5) and found no error and no gap. Their corrections, and those of the author's own list, are made in this version; they concern credits, wording and explanations, and no theorem has changed. It is not refereed, and no human has checked it. sha256 of the version that was audited: 3a2e1dc628900895d325daa8ca8310269723da7f4548371befef2662a5377845.*

# Full-dimensional tori with polynomially decaying actions for the nonlinear Schrödinger equation with a random potential V(x) and Dirichlet conditions

## 0. Summary

We consider

\[ \mathrm iu_t=-u_{xx}+V(x)u+\mu\,g'(|u|^2)u,\qquad0<x<\pi,\quad u(t,0)=u(t,\pi)=0, \]

with a multiplicative potential \(V\) whose Fourier coefficients are random and decay polynomially, and a local polynomial nonlinearity (for instance \(\mu|u|^2u\)).

* **Theorem 1.** Let the \(i\)-th random Fourier coefficient of \(V\) be uniformly distributed in an interval of half-length \(\kappa_i\ge c_0i^{-K}\), \(\|V\|_\infty\) small, and \(M\ge100(K+5)\). For every sequence \(I_j\in[\frac12j^{-M},j^{-M}]\) and small \(\mu\) there is, with probability at least \(1-C|\mu|^{1/100}\), an invariant torus of full dimension, consisting of almost periodic \(H^2\)-solutions, with linear flow and rationally independent frequencies \(\omega_j=\lambda_j(V)+O(\mu)\), whose \(j\)-th symplectic action is exactly \(I_j\), and on which the coefficient of the \(j\)-th eigenfunction at the \(j\)-th frequency is \(I_j^{1/2}(1+O(|\mu|^{2/5}))\), uniformly in \(j\).
* **Corollaries.** For almost every potential of this kind the equation with \(\mu=1\) has such tori, with actions of the order \(Aj^{-M}\), in every neighbourhood of \(0\); there are uncountably many.
* **Theorem 2** is the KAM theorem behind it. It is an abstract statement on Hamiltonians with frequencies \(e_j+v_j+\zeta_j(v)\), independent \(v_j\) which are uniformly distributed in intervals of half-lengths \(\tau_j\le2^{-m_0}\), which may be arbitrarily small (longer intervals are first subdivided). It needs no lower bound for \(\tau_j\) except through a weight in the smallness condition.

The meaning of "actions of the order \(j^{-M}\)" is explained in Section 1.3. In short: the symplectic actions and the amplitudes at the basic frequencies have the exact order \(j^{-M}\) and \(j^{-M/2}\). The full coefficients \(\langle\psi_j,u(t)\rangle\) of the solution contain in addition a forced response to the low modes, for which we prove the bound \(Cj^{-7/2}\).

**Ideas.** (1) *A deterministic normal form* (Section 3). Polynomially small actions \(j^{-M}\) with large \(M\) are incompatible with the size of the terms \(q_{j_1}q_{j_2}\bar q_{j_3}\bar q_n\) with small \(j_1,j_2,j_3\) and large \(n\), which do not decay faster than a fixed power of \(n\), since there is no conservation of momentum. But the divisors of these terms are of the order \(n^2\). We remove them, for all parameters, in infinitely many steps over increasing shells of modes, and repeat this a fixed number of times. After that the perturbation is bounded with respect to the amplitudes \(j^{-M/2}\), and its terms without a factor \(|q_n|^2\) in the highest mode \(n\) are smaller by a factor \(n^{-(M-3)/8}\). This gain pays for the weak dependence of the frequencies on the parameters (\(\kappa_n\approx n^{-K}\)). (2) *A KAM iteration in \(\ell^s\)-quasi-norms, \(s=\frac1{10}\)*, in which terms with too small divisors are not removed but postponed, and are controlled by a conditional expectation. This method was developed in the first part of this work ([A], for lattice systems). Here it is modified: terms of the form \(|q_n|^2f_n(\theta)\), where \(f_n\) does not decay in \(n\), have to be admitted, and the frequencies are not independent.

**Conventions.** [A] denotes the first part of this work, the note "Full-dimensional tori with polynomially decaying actions for lattice Hamiltonians with random frequencies" of 30 December 2026 (file `RESULT.md` in this folder). The present text is self-contained; [A] is quoted only for comparison. Section 1 contains the results, Section 2 the linear part, Section 3 the normal form, Section 4 the abstract KAM theorem, Sections 5–7 the proofs of Theorem 1 and the corollaries, Section 8 says what this does and does not settle, Section 9 what is due to others.

## 1. Setting and results

### 1.1 The equation

Let \(V_1\in L^\infty(0,\pi)\) be real valued, let \(\kappa_i>0\) \((i\ge1)\), and let \(v=(v_i)_{i\ge1}\) be independent random variables, \(v_i\) uniformly distributed on \([-\kappa_i,\kappa_i]\). \(\mathbb P\) is the law of \(v\) on \(\mathcal V=\prod_i[-\kappa_i,\kappa_i]\). We consider the potentials

\[ V_v(x)=V_1(x)-2\sum_{i\ge1}v_i\cos2ix\quad(0<x<\pi),\qquad\kappa_i\ge c_0i^{-K}\ (i\ge1),\qquad\|V_1\|_\infty+2\sum_{i\ge1}\kappa_i\le\tau_*, \tag{1.1}\]

where \(K>1\), \(c_0>0\), and \(\tau_*\in(0,\frac18]\) is an absolute constant for which Lemma 2.1 holds; \(\tau_*=\frac1{30}\) is possible, see the proof of that lemma. For example \(\kappa_i=c_0i^{-K}\) with small \(c_0\): *a random potential with polynomially decaying Fourier coefficients.* \(K\) may be as large as we like. (Only the lower bound \(\kappa_i\ge c_0i^{-K}\) and the summability are used. Further random Fourier coefficients which are independent of \(v\), for instance those of \(\cos(2i-1)x\), can be included in \(V_1\). The results below are then to be read conditionally on \(V_1\): they hold for every fixed \(V_1\), with constants which do not depend on \(V_1\).)

The equation is

\[ \mathrm iu_t=-u_{xx}+V_v(x)u+\mu\,g'(|u|^2)u\quad(0<x<\pi),\qquad u(t,0)=u(t,\pi)=0, \tag{1.2}\]

with \(\mu\in\mathbb R\) and a real polynomial \(g(s)=\sum_{p=2}^{p_{\max}}g_ps^p\), \(|g_p|\le1\); \(g=\frac12s^2\) is the cubic equation. If \(u(t,x)\) is a solution of (1.2) then \(u(-t,x)\) is a solution of \(\mathrm iu_t=u_{xx}-V_vu-\mu g'(|u|^2)u\). The nonlinearity is local: it contains no smoothing operator, and \(V_v\) acts by multiplication.

\(\lambda_1(V)<\lambda_2(V)<\dots\) and \(\psi_1,\psi_2,\dots\) are the Dirichlet eigenvalues and the real normalised eigenfunctions of \(-\partial_x^2+V\) on \((0,\pi)\), with the sign for which \(\int_0^\pi\psi_j(x)\sin jx\,dx>0\) (for another choice of the signs the results hold with \(\theta_j+\pi\) in place of \(\theta_j\)); \(\langle f,h\rangle=\int_0^\pi\bar fh\,dx\). For \(\mu=0\) the equation has the invariant tori \(\{\sum_ja_je^{-\mathrm i\theta_j}\psi_j\}\), \(a_j\ge0\), with the frequencies \(\lambda_j(V)\) and the actions \(a_j^2\).

\(\mathbb T=\mathbb R/2\pi\mathbb Z\), and \(\mathbb T^{\mathbb N}\), \(\mathbb N=\{1,2,\dots\}\), carries the product topology.

### 1.2 The main theorem

**Theorem 1.** *Let \(K>1\), \(c_0>0\), \(p_{\max}\ge2\) and \(M\ge100(K+5)\). There are \(C\ge1\) and \(\mu_0>0\), which depend only on \(K,c_0,p_{\max},M\), with the following property. Let \(V_1\), \((\kappa_i)\), \(g\) be as above, \(0<|\mu|\le\mu_0\), and let \((I_j)_{j\ge1}\) be any sequence with*

\[ \tfrac12j^{-M}\le I_j\le j^{-M}\qquad(j\ge1). \tag{1.3}\]

*Then there is a Borel set \(\mathcal G\subset\mathcal V\) with \(\mathbb P(\mathcal G)\ge1-C|\mu|^{1/100}\), such that for every \(v\in\mathcal G\) there are \(\omega\in\mathbb R^{\mathbb N}\) and a continuous injective map \(\mathcal K:\mathbb T^{\mathbb N}\to H^2(0,\pi)\cap H_0^1(0,\pi)\) with the following properties. Let \(\psi_j,\lambda_j\) belong to \(V=V_v\), and \(\mathcal K(\theta)=\sum_j\mathbf q_j(\theta)\psi_j\).*

*(i) For every \(\theta\in\mathbb T^{\mathbb N}\) the function \(u(t)=\mathcal K(\theta+t\omega)\) is a solution of (1.2), \(u\in C(\mathbb R;H^2\cap H_0^1)\cap C^1(\mathbb R;L^2)\).*

*(ii) \(|\omega_j-\lambda_j|\le C|\mu|\) for all \(j\), and \(\sum_jl_j\omega_j\ne0\) for all finitely supported \(l\in\mathbb Z^{\mathbb N}\setminus\{0\}\).*

*(iii) (Actions.) \(\mathcal K\) is continuously differentiable with respect to each \(\theta_j\) as a map into \(L^2(0,\pi)\), and*

\[ -\frac1{2\pi}\int_0^{2\pi}\mathrm{Im}\,\langle\mathcal K,\partial_{\theta_j}\mathcal K\rangle\,d\theta_j=I_j\qquad\text{for all }j\ge1\text{ and all values of the other angles.} \]

*(iv) (Amplitudes.) \(\mathbf q_j(\theta)=\sum_l\mathbf q_{j,l}e^{\mathrm il\cdot\theta}\) (absolutely convergent sum over the finitely supported \(l\in\mathbb Z^{\mathbb N}\)), and for all \(j\ge1\) the coefficient of \(e^{-\mathrm i\theta_j}\) satisfies*

\[ |\mathbf q_{j,-\mathbf e_j}-I_j^{1/2}|\le C|\mu|^{2/5}I_j^{1/2};\qquad\text{moreover}\quad\sup_{\theta}\Bigl\|\mathcal K(\theta)-\sum_jI_j^{1/2}e^{-\mathrm i\theta_j}\psi_j\Bigr\|_{L^\infty}\le C|\mu|^{2/5}. \]

*(v) \(\frac12I_j^{1/2}\le\sup_\theta|\langle\psi_j,\mathcal K(\theta)\rangle|\le Cj^{-7/2}\) for all \(j\ge1\).*

*(vi) (Normal form coordinates.) There is a map \(\Xi=\mathrm{id}+\xi:\{q\in\mathbb C^{\mathbb N}:|q_j|\le2j^{-3/2}\}\to\mathbb C^{\mathbb N}\), depending on \(V,\mu,g,M\) but not on \((I_j)\), which is injective and satisfies \(|\xi_j|\le C|\mu|j^{-3/2}\), and whose coefficients are the limits of the coefficients of symplectic maps (Lemma 6.1), such that*

\[ \mathbf q(\theta)=\Xi(\mathbf q'(\theta)),\qquad\bigl||\mathbf q'_j(\theta)|^2/I_j-1\bigr|\le C|\mu|^{2/5}\quad\text{for all }j\ge1,\ \theta\in\mathbb T^{\mathbb N}. \]

By (ii) and the continuity of \(\mathcal K\), \(t\mapsto u(t)\in H^2\) is almost periodic, every orbit on the torus \(\mathcal K(\mathbb T^{\mathbb N})\) is dense in it, and there is one basic frequency \(\omega_j\) for each mode \(j\). This is what we mean by a "torus of full dimension". (Bernier and Procesi, arXiv:2610.26044v1, Definition 2.3, have proposed a stronger, geometric definition, which we do not discuss.) \(\mathcal K\) is a homeomorphism of \(\mathbb T^{\mathbb N}\) onto its image. The torus is an invariant set, because bounded solutions of (1.2) are determined by their initial values (Gronwall's lemma in \(L^2\)).

### 1.3 In which sense the actions decay like \(j^{-M}\)

1. *Symplectic actions.* The number in (iii) is the integral of the canonical one-form \(-\mathrm{Im}\sum_k\bar q_kdq_k\) over the \(j\)-th basic cycle of the torus, divided by \(2\pi\), i.e. the \(j\)-th action integral of the torus. Such integrals over closed curves do not change under exact symplectic changes of coordinates; the one here equals \(I_j\) *exactly*. For \(\mu=0\) it is \(|\langle\psi_j,u\rangle|^2\). An equivalent formula is \(I_j=-\sum_ll_j\|\sum_k\mathbf q_{k,l}\psi_k\|_{L^2}^2\). The basis of cycles is fixed by (ii) and (iv): the \(j\)-th angle belongs to the frequency \(\omega_j=\lambda_j+O(\mu)\), and the coefficient of \(\psi_j\) at this frequency is \(I_j^{1/2}(1+O(|\mu|^{2/5}))\). (Another choice of the basic cycles would give the same torus with other frequencies and other actions.)

2. *Amplitudes in the sense of Bourgain (1996).* He starts from a solution \(\sum_ja_j\psi_j\cos\lambda_jt\) of the linear equation, and the perturbed solution has the same coefficient \(a_j\) at the \(j\)-th eigenfunction and the \(j\)-th basic frequency, while all other coefficients are small ((6.3)–(6.8) there). By (iv), here the coefficient of \(\psi_j\) at the frequency \(\omega_j\) is \(a_j=I_j^{1/2}(1+O(|\mu|^{2/5}))\), uniformly in \(j\): *the amplitudes are of the exact order \(j^{-M/2}\)*, and all the rest is small in the maximum norm.

3. *Fourier coefficients of the solution.* For the full coefficients \(\langle\psi_j,u(t)\rangle\) we have the two-sided estimate (v). We do not claim \(|\langle\psi_j,u(t)\rangle|^2\approx I_j\) for large \(j\), and there is no reason for it: the low modes, which have amplitudes of order one, force in the mode \(j\) an oscillation with combinations of the low frequencies, whose size is limited only by the regularity of \(V\). With the bound \(j^{-7/2}\), which is proved in (v), it may be much larger than \(j^{-M/2}\). This forced response is no free oscillation: it is a function of the other angles. The map \(\Xi\) in (vi) removes it. In the coordinates \(q'\) *every point* of the torus satisfies \(|q_j'|^2=I_j(1+O(|\mu|^{2/5}))\) for all \(j\). (For equations with a Fourier multiplier instead of a potential one asks for tori with \(\frac12I_j^{1/2}\le|\langle\psi_j,u\rangle|\le2I_j^{1/2}\) for all \(j\) at every point, "maximal tori" in the terminology of Bernier and Procesi, arXiv:2610.26044v1, p. 4. Here this is proved in the coordinates \(q'\) only.)

   For typical \(v\) the forced response is much larger than \(j^{-M/2}\). To first order in \(\mu\) the response of an odd mode \(j\) to the first mode alone is \(-\mu I_1^{3/2}\langle\psi_j,\psi_1^3\rangle/(\lambda_j-\lambda_1)\) for the cubic equation, and for \(V_1=0\), \(\kappa_i=c_0i^{-K}\) this is typically of the order \(|\mu|j^{-K-4}\) (for even \(j\) the modes 1 and 2 together give the same order), whereas \(j^{-M/2}\le j^{-50(K+5)}\). (This is a first order computation, not a proof.) So the exact order \(j^{-M}\) is a statement on the symplectic actions, on the components of the solution with the frequency \(\omega_j\) and on the coordinates \(q'\). It is not a statement on the size of the full coefficients or on the smoothness of \(u\), which for every torus of this kind is limited by the smoothness of \(V\), also if the actions decrease super-exponentially.

By (v) \(\sup_t|\langle\psi_j,u(t)\rangle|\ge\frac14j^{-M/2}\) for all \(j\). This lower bound is far below the typical size.

### 1.4 Small solutions of a fixed equation

**Corollary 1.** *Let \(K,c_0,p_{\max},M,V_1,(\kappa_i),g,(I_j)\) be as in Theorem 1, and \(A_i=i^{-200}\). For almost every \(v\in\mathcal V\) there is \(i_0(v)\) such that for every \(i\ge i_0(v)\) the equation (1.2) with \(\mu=1\) has an invariant torus of full dimension with the properties (i)–(vi) of Theorem 1 up to scaling: the actions are \(A_iI_j\), \(C|\mu|\) and \(C|\mu|^{2/5}\) are replaced by \(CA_i\) and \(CA_i^{2/5}\), and all bounds for \(\mathcal K\), \(\mathbf q_j\), \(\xi_j\) are multiplied by \(A_i^{1/2}\). The tori tend to \(0\) in \(H^2(0,\pi)\) for \(i\to\infty\).*

**Corollary 2.** *Let in addition \(a=(a_j)_{j\ge1}\) be uniformly distributed on \([\frac12,1]^{\mathbb N}\), independent of \(v\), and \(I_j=I_j^a=a_jj^{-M}\).*

*(a) For \(0<|\mu|\le\mu_0\) there is a set of \(v\) of probability at least \(1-C|\mu|^{1/200}\) such that for every \(v\) in it the torus of Theorem 1 with \(I=I^a\) exists for all \(a\) outside a set of measure at most \(|\mu|^{1/200}\).*

*(b) For almost every \(v\) the following holds: every neighbourhood of \(0\) in \(H^2\cap H_0^1\) contains uncountably many pairwise disjoint invariant tori of full dimension of the equation (1.2) with \(\mu=1\), on each of which the flow is linear with rationally independent frequencies and the actions in the sense of (iii) lie between \(\frac12Aj^{-M}\) and \(Aj^{-M}\) for all \(j\), with some \(A>0\) depending on the torus.*

For given \(\mu\) (or \(A\)), \(g\), \(V_1\) and given \((I_j)\) the exceptional set of \(v\) depends on \((I_j)\). Theorem 1 is a statement of the type "for most potentials, one torus for each prescribed sequence of actions". Corollary 2 turns it by Fubini's theorem into a statement on most sequences \((a_j)\) for a fixed typical potential. We do not prove that the union of the tori has positive measure for some natural measure on the phase space. (Corollary 2(b) has a counterpart in Pöschel's paper of 2002, for a nonlinearity with a smoothing operator and without a rate of decay: uncountably many almost periodic solutions which accumulate at \(0\), for almost all potentials; see Section 9.)

## 2. The linear part and the nonlinearity in the coordinates of the eigenfunctions

### 2.1 Eigenvalues and eigenfunctions

Recall \(V_v=V_1-2\sum_{i\ge1}v_i\cos2ix\), \(|v_i|\le\kappa_i\), \(\|V_1\|_\infty+2\sum_i\kappa_i\le\tau_*\). For \(N\ge1\) let

\[ V^{(N)}=V_1-2\sum_{i=1}^Nv_i\cos2ix,\qquad v\in\mathcal V_N=\prod_{i=1}^N[-\kappa_i,\kappa_i]. \]

Then \(\|V^{(N)}\|_\infty\le\tau_*\). Let \(\lambda_1^{(N)}<\lambda_2^{(N)}<\dots\) be the Dirichlet eigenvalues of \(-\partial_x^2+V^{(N)}\) on \((0,\pi)\), \(\psi_j^{(N)}\) the real normalised eigenfunctions, \(\varphi_a=\sqrt{2/\pi}\sin ax\), \(\langle f,h\rangle=\int_0^\pi\bar fh\,dx\), \(U_{aj}=\langle\varphi_a,\psi^{(N)}_j\rangle\). The upper index \((N)\) is omitted in this subsection. For functions of \(v\in\mathcal V_N\) let \(\|f\|_*=\sup|f|+\sum_{i\le N}\sup|\partial_{v_i}f|\).

**Lemma 2.1.** *There are absolute constants \(\tau_0>0\) and \(C\) such that for \(\tau_*\le\tau_0\) and all \(N\) and \(j,a\ge1\) (with the sign of \(\psi_j\) such that \(U_{jj}>0\)):*

*(a) \(|\lambda_j-j^2|\le\tau_*\le\frac18\); \(\lambda_j\) and \(U_{aj}\) are \(C^1\) on \(\mathcal V_N\), and*

\[ \sum_{i\le N}\sup_{\mathcal V_N}|\partial_{v_i}(\lambda_j-v_j)|\le C\tau_*\le\tfrac14\quad(j\le N). \]

*(b) \(|U_{aj}|\le2\tau_*|a^2-j^2|^{-1}\) for \(a\ne j\), \(\|U_{aj}\|_*\le C|a^2-j^2|^{-1}\) for \(a\neq j\), \(\|U_{jj}\|_*\le C\). Consequently \(\sum_j\|U_{aj}\|_*\,j^{-3/2}\le Ca^{-3/2}\) and \(\sum_a\|U_{aj}\|_*\,a^{-3/2}\le Cj^{-3/2}\).*

*Proof.* The min–max principle gives \(|\lambda_j-j^2|\le\|V^{(N)}\|_\infty\le\tau_*\). In particular the eigenvalues are simple and \(|\lambda_j-a^2|,|\lambda_j-\lambda_a|\ge\frac12|j^2-a^2|\) for \(a\ne j\). Hence \(\lambda_j,\psi_j\) are real analytic in \(v\) in a neighbourhood of \(\mathcal V_N\) (choose the sign so that \(U_{jj}>0\), which is possible by the next estimate). From \((\lambda_j-a^2)U_{aj}=\langle\varphi_a,V^{(N)}\psi_j\rangle\) we get \(|U_{aj}|\le2\tau_*/|a^2-j^2|\) for \(a\neq j\). Put \(\bar u_{aj}=2\tau_*/|a^2-j^2|\) for \(a\ne j\) and \(\bar u_{jj}=1\). Since \(\sum_{a\ne j}|a^2-j^2|^{-1}\le\sum_{a\neq j}|a-j|^{-1}(a+j)^{-1}\le C\), we have \(\sum_{a\ne j}\bar u_{aj}\le C\tau_*\), and \(0\le1-U_{jj}^2=\sum_{a\ne j}U_{aj}^2\le C\tau_*^2\).

The matrix \(W_{ab}=\langle\varphi_a,V^{(N)}\varphi_b\rangle\) satisfies

\[ \partial_{v_i}W_{ab}=-\frac4\pi\int_0^\pi\cos2ix\,\sin ax\,\sin bx\,dx=\mathbf 1_{\{a+b=2i\}}-\mathbf 1_{\{|a-b|=2i\}},\qquad\sum_i|\partial_{v_i}W_{ab}|\le2, \tag{2.1}\]

for \(2\sin ax\sin bx=\cos(a-b)x-\cos(a+b)x\) and \(\int_0^\pi\cos2ix\cos mx\,dx=\frac\pi2\mathbf 1_{\{|m|=2i\}}\) for integers \(m\) and \(i\ge1\). In particular \(\partial_{v_i}W_{jj}=\delta_{ij}\). By first order perturbation theory \(\partial_{v_i}\lambda_j=\langle\psi_j,(\partial_{v_i}V^{(N)})\psi_j\rangle=\sum_{a,b}U_{aj}U_{bj}\partial_{v_i}W_{ab}\), so for \(j\le N\)

\[ \partial_{v_i}(\lambda_j-v_j)=\sum_{a,b}(U_{aj}U_{bj}-\delta_{aj}\delta_{bj})\,\partial_{v_i}W_{ab}. \]

The numbers \(\partial_{v_i}W_{ab}\) do not depend on \(v\). Hence \(\sum_i\sup|\partial_{v_i}(\lambda_j-v_j)|\le2\bigl[\sum_{a\ne j}\bar u_{aj}^2+2\sum_{a\ne j}\bar u_{aj}+(\sum_{a\neq j}\bar u_{aj})^2\bigr]\le C\tau_*\). This proves (a). (Explicitly: \(\sum_{a\ne j}|a^2-j^2|^{-1}=\frac1j\sum_{i\le2j}\frac1i-\frac3{4j^2}\le\frac{41}{48}\), with equality for \(j=2\), and \(\sum_{a\ne j}|a^2-j^2|^{-2}\le\frac13\cdot\frac{41}{48}\). For \(\tau_*=\frac1{30}\) the right hand side is at most \(2\,[\,0.0013+0.1139+0.0033\,]<\frac14\). So \(\tau_0=\frac1{30}\) is possible.)

(b) From \(\partial_{v_i}\psi_j=\sum_{b\ne j}\psi_b\langle\psi_b,(\partial_{v_i}V^{(N)})\psi_j\rangle(\lambda_j-\lambda_b)^{-1}\) and (2.1) we obtain

\[ \sum_i\sup|\partial_{v_i}U_{aj}|\le\sum_{b\ne j}\bar u_{ab}\,\frac2{|j^2-b^2|}\sum_{c,d}\bar u_{cb}\bar u_{dj}\sum_i|\partial_{v_i}W_{cd}|\le C\sum_{b\ne j}\frac{\bar u_{ab}}{|j^2-b^2|}. \]

For \(a=j\) this is \(\le C\). For \(a\ne j\) the term \(b=a\) is \(|j^2-a^2|^{-1}\), and for the others we use \(\frac1{xy}\le\frac{1}{x+y}(\frac1x+\frac1y)\) with \(x=|a^2-b^2|\), \(y=|b^2-j^2|\), \(x+y\ge|a^2-j^2|\); the sum is \(\le C|a^2-j^2|^{-1}\). The last assertion follows, since for \(j<a/2\) \(|a^2-j^2|^{-1}j^{-3/2}\le\frac43a^{-2}j^{-3/2}\), and for \(j\ge a/2\) \(j^{-3/2}\le3a^{-3/2}\); the bound is symmetric in \(a\) and \(j\). ∎

### 2.2 The nonlinearity

For \(q\in\mathbb C^N\) let \(u=\sum_{j\le N}q_j\psi_j^{(N)}\), and

\[ P^{(N)}(q,\bar q)=\mu\int_0^\pi g(|u|^2)\,dx,\qquad g(s)=\sum_{p=2}^{p_{\max}}g_ps^p. \]

As a function of the independent variables \(q,\bar q\) it is a real polynomial in the sense of Section 3.1, all monomials have \(|\lambda|\ge4\).

**Lemma 2.2.** *For every \(\rho\ge1\) there is a constant \(C(\rho,p_{\max})\) such that \(|P^{(N)}|_{3,\rho}\le C(\rho,p_{\max})|\mu|\) for all \(N\) (norm (3.1) with \(\mathcal V=\mathcal V_N\)).*

*Proof.* \(P^{(N)}\) is the sum over \(p\) and over \(j_1,\dots,j_{2p}\le N\) of \(\mu g_p\,q_{j_1}\cdots q_{j_p}\bar q_{j_{p+1}}\cdots\bar q_{j_{2p}}\int\psi_{j_1}\cdots\psi_{j_{2p}}dx\). Hence

\[ \sum_\lambda d_k(\lambda)\|P^{(N)}_\lambda\|_*\rho^{|\lambda|-2}\Pi(\lambda)^{-3/2}\le|\mu|\sum_p2p\,\rho^{2p-2}k^{-3/2}\sum_{j_2,\dots,j_{2p}}\Bigl\|\int\psi_k\psi_{j_2}\cdots\psi_{j_{2p}}dx\Bigr\|_*\prod_{i\ge2}j_i^{-3/2}. \]

We insert \(\psi_j=\sum_aU_{aj}\varphi_a\) (the series converge absolutely in the norm \(\sup_x\|\cdot\|_*\) by Lemma 2.1(b)). Let \(s(a)=\int_0^\pi\varphi_{a_1}\cdots\varphi_{a_{2p}}dx\); \(|s(a)|\le\pi\), and \(s(a)=0\) unless \(\pm a_1\pm\dots\pm a_{2p}=0\) for some choice of the signs, since a product of an even number of sines is a combination of the functions \(\cos(\pm a_1\pm\dots\pm a_{2p})x\). By Lemma 2.1(b) the inner sum is at most \(C^{2p}\sum_{a_1}\|U_{a_1k}\|_*\sum_{a_2,\dots,a_{2p}}|s(a)|\prod_{i\ge2}a_i^{-3/2}\). If \(s(a)\ne0\), then \(a_i\ge a_1/(2p-1)\) for some \(i\ge2\), and \(a_i\) is determined by the other \(a\)'s up to \(2^{2p-1}\) possibilities. So the sum over \(a_2,\dots,a_{2p}\) is at most \(C_pa_1^{-3/2}\), and by Lemma 2.1(b) again the sum over \(a_1\) is at most \(C_pk^{-3/2}\). Multiplying by \(k^3\) we get the claim. ∎

The bound does not become better if the \(q_j\) decay faster: \(V\) is only bounded, and for fixed \(j_2,j_3,j_4\) we know only that \(\int\psi_k\psi_{j_2}\psi_{j_3}\psi_{j_4}dx\) is bounded by a fixed power of \(k^{-1}\). Low modes with amplitudes of order one therefore force in the mode \(k\) a motion which may be much larger than \(k^{-M/2}\). This is the reason for the normal form of the next section.

## 3. A normal form without small divisors

In this section \(\Lambda=\{1,\dots,N\}\). *All constants are independent of \(N\).* The aim is to remove, by large divisors only and for all parameters, the terms which force large responses in the high modes. The result (Proposition 3.3) is a Hamiltonian whose perturbation is bounded with respect to amplitudes \(j^{-M/2}\) with a large \(M\), and whose non-diagonal terms are in addition very small.

### 3.1 Notation

\(q=(q_j)_{j\in\Lambda}\), \(\bar q=(\bar q_j)_{j\in\Lambda}\) are treated as independent complex variables. For \(\lambda=(\alpha,\beta)\in\mathbb N_0^\Lambda\times\mathbb N_0^\Lambda\), \(\lambda\ne0\), let

\[ q^\lambda=\prod_jq_j^{\alpha_j}\bar q_j^{\beta_j},\quad|\lambda|=\sum_j(\alpha_j+\beta_j),\quad d_j(\lambda)=\alpha_j+\beta_j,\quad\Pi(\lambda)=\prod_jj^{d_j(\lambda)},\quad n_1(\lambda)=\max\{j:d_j(\lambda)\ge1\}, \]

\(\operatorname{supp}\lambda=\{j:d_j(\lambda)\ge1\}\), and \(\mathcal E(\lambda)=n_1(\lambda)^2/\Pi(\lambda)\). If \(n_1\ge n_2\ge\dots\ge n_r\), \(r=|\lambda|\), are the modes of \(q^\lambda\) counted with multiplicity, then \(\mathcal E(\lambda)=n_1/(n_2n_3\cdots n_r)\le n_1(\lambda)\). This number is large if one high mode is coupled to low modes only.

\(\lambda\) is called *diagonal* if \(\alpha_{n_1}\ge1\) and \(\beta_{n_1}\ge1\) for \(n_1=n_1(\lambda)\), that is, if \(q^\lambda=|q_{n_1}|^2q^\varkappa\) with \(\operatorname{supp}\varkappa\subset\{1,\dots,n_1\}\); in this case \(\mathcal E(\lambda)=1/\Pi(\varkappa)\le1\). Otherwise \(\lambda\) is called *nondiagonal*.

Hamiltonians are series \(F=\sum_{|\lambda|\ge3}F_\lambda(v)q^\lambda\), whose coefficients are \(C^1\) functions of \(v\) in a closed box \(\mathcal V\subset\mathbb R^N\); we use \(\|f\|_*=\sup_{\mathcal V}|f|+\sum_{i\le N}\sup_{\mathcal V}|\partial_{v_i}f|\), so \(\|fh\|_*\le\|f\|_*\|h\|_*\). \(F\) is *real* if \(F_{(\beta,\alpha)}=\overline{F_{(\alpha,\beta)}}\). For \(M\ge0\) and \(\rho>0\) let

\[ |F|_{M,\rho}=\sup_{k\in\Lambda}\ k^M\sum_\lambda d_k(\lambda)\,\|F_\lambda\|_*\,\rho^{|\lambda|-2}\,\Pi(\lambda)^{-M/2}. \tag{3.1}\]

We speak of the norm of *class \(M\)*. It is nondecreasing in \(\rho\). It is the usual majorant norm of the Hamiltonian vector field on the polydisc \(\mathbb D_{M,\rho}=\{|q_j|,|\bar q_j|\le\rho j^{-M/2}\ (j\in\Lambda)\}\) with respect to the size of the polydisc: on \(\mathbb D_{M,\rho}\)

\[ |\partial_{q_k}F|,\ |\partial_{\bar q_k}F|\ \le\ \rho k^{-M/2}|F|_{M,\rho}. \tag{3.2}\]

*Change of class.* If \(k\in\operatorname{supp}\lambda\) and \(M'\ge M\), then \(k^{M'}\Pi(\lambda)^{-M'/2}=k^M\Pi(\lambda)^{-M/2}(k^2/\Pi(\lambda))^{(M'-M)/2}\le k^M\Pi(\lambda)^{-M/2}\mathcal E(\lambda)^{(M'-M)/2}\). Hence for \(\rho'\le\rho\), \(M'\ge M\) and any function \(w(\lambda)\ge0\)

\[ \Bigl|\sum_\lambda w(\lambda)F_\lambda q^\lambda\Bigr|_{M',\rho'}\le\ \sup_{\lambda:F_\lambda\ne0}\ w(\lambda)\,\mathcal E(\lambda)^{(M'-M)/2}\Bigl(\frac{\rho'}\rho\Bigr)^{|\lambda|-2}\cdot|F|_{M,\rho}. \tag{3.3}\]

*Equations of motion and brackets.* The equations of motion are \(\mathrm i\dot q_j=\partial_{\bar q_j}H\), \(-\mathrm i\dot{\bar q}_j=\partial_{q_j}H\). With \(\{F,G\}=-\mathrm i\sum_j(\partial_{q_j}F\partial_{\bar q_j}G-\partial_{\bar q_j}F\partial_{q_j}G)\) we have \(\frac d{dt}G\circ\varphi^t_F=\{G,F\}\circ\varphi_F^t\). Let \(\operatorname{ad}_FG=\{G,F\}\).

**Lemma 3.1.** *Let \(M\ge0\), \(0<\delta\le1\).*

*(a) \(|\{G,F\}|_{M,e^{-\delta}\rho}\le\frac6\delta|G|_{M,\rho}|F|_{M,\rho}\). (In (a) and (b) \(G\) may also contain quadratic monomials.)*

*(b) If \(|F|_{M,\rho}\le\delta/34\), then \(\sum_{n\ge1}\frac1{n!}|\operatorname{ad}_F^nG|_{M,e^{-\delta}\rho}\le\frac{34}\delta|F|_{M,\rho}|G|_{M,\rho}\); the flow \(\varphi_F^t\), \(|t|\le1\), maps \(\mathbb D_{M,e^{-\delta}\rho}\) into \(\mathbb D_{M,\rho}\), and \(G\circ\varphi_F^1=\sum_{n\ge0}\frac1{n!}\operatorname{ad}_F^nG\) there.*

*(c) Let \(X\ge1\), let all monomials of \(F\) have \(n_1(\lambda)<X\). Then \(\operatorname{ad}_F\) maps series of monomials with \(n_1<X\) to such series. A monomial \(q^\mu\) with \(n_1(\mu)\ge X\) is mapped to a combination of monomials \(q^\nu\) with \(n_1(\nu)=n_1(\mu)\) and with the same exponents of \(q_{n_1}\) and \(\bar q_{n_1}\); in particular \(\nu\) is diagonal if and only if \(\mu\) is.*

*Proof.* (a) A monomial \(q^\nu\) of \(\{G,F\}\) arises from \(q^\mu\) in \(G\) and \(q^\lambda\) in \(F\) by removing \(q_k\) from one and \(\bar q_k\) from the other factor. The coefficient is at most \(d_k(\mu)d_k(\lambda)\|G_\mu\|_*\|F_\lambda\|_*\) (both choices together), and \(|\nu|-2=(|\mu|-2)+(|\lambda|-2)\), \(\Pi(\nu)=\Pi(\mu)\Pi(\lambda)/k^2\), \(d_c(\nu)\le d_c(\mu)+d_c(\lambda)\). Put \(g_\mu=\|G_\mu\|_*\rho^{|\mu|-2}\Pi(\mu)^{-M/2}\) and define \(f_\lambda\) in the same way. The contribution of \(d_c(\mu)\) to the \(c\)-th sum in (3.1) is at most

\[ \sum_\mu c^Md_c(\mu)g_\mu e^{-\delta(|\mu|-2)}\sum_kd_k(\mu)\Bigl[k^M\sum_\lambda d_k(\lambda)f_\lambda\Bigr]\le|F|_{M,\rho}\sum_\mu c^Md_c(\mu)g_\mu\,|\mu|e^{-\delta(|\mu|-2)}\le\frac3\delta|F|_{M,\rho}|G|_{M,\rho}, \]

since \(ne^{-\delta(n-2)}\le\frac1{e\delta}+2\le\frac3\delta\) for \(n\ge2\). The contribution of \(d_c(\lambda)\) is estimated in the same way.

(b) Applying (a) \(n\) times with \(\delta/n\) in place of \(\delta\) and \(n^n\le e^nn!\) we get \(\frac1{n!}|\operatorname{ad}^n_FG|_{M,e^{-\delta}\rho}\le(6e|F|_{M,\rho}/\delta)^n|G|_{M,\rho}\), and \(6e<17\), so the sum over \(n\ge1\) is at most \(\frac{34}\delta|F|_{M,\rho}|G|_{M,\rho}\). By (3.2) the flow with complex time \(t\) stays in \(\mathbb D_{M,\rho}\) as long as \(|t|\,|F|_{M,\rho}<1-e^{-\delta}\), in particular for \(|t|\le2\). So \(t\mapsto G\circ\varphi_F^t\) is holomorphic for \(|t|<2\), its Taylor coefficients at \(0\) are \(\frac1{n!}\operatorname{ad}_F^nG\), and the claim follows.

(c) The variables removed in the bracket belong to \(q^\lambda\), hence have index \(<X\), and so have the variables which are added. ∎

The assertion (c) will be used as follows. Let \(w\) be a function of \(n_1(\mu)\) and of the alternative diagonal/nondiagonal. If \(F\) is as in (c) and \(G\) contains only monomials with \(n_1\ge X\), then \(\operatorname{ad}_F\) commutes with the multiplication of the coefficients by \(w\), and (a), (b) hold for \(G^w=\sum_\mu w(\mu)G_\mu q^\mu\):

\[ \sum_{n\ge1}\frac1{n!}\bigl|(\operatorname{ad}_F^nG)^w\bigr|_{M,e^{-\delta}\rho}\le\frac{34}\delta|F|_{M,\rho}\,|G^w|_{M,\rho}. \tag{3.4}\]

### 3.2 Large divisors

Let \(\lambda_j\in C^1(\mathcal V)\), \(j\in\Lambda\), be real functions with

\[ |\lambda_j(v)-j^2|\le\tfrac18,\qquad\sum_{i\le N}\sup_{\mathcal V}|\partial_{v_i}\lambda_j|\le\tfrac54\qquad(j\in\Lambda), \tag{3.5}\]

and for \(\lambda=(\alpha,\beta)\) let \(D_\lambda=\sum_j(\alpha_j-\beta_j)\lambda_j\). Let \(N_0\ge2\) and

\[ \mathcal R=\{\lambda:\ \lambda\text{ nondiagonal},\ n_1(\lambda)\ge N_0,\ |\lambda|\le n_1(\lambda)^{1/4},\ \mathcal E(\lambda)>n_1(\lambda)^{-1/4}\}. \]

**Lemma 3.2.** *If \(N_0\) is larger than an absolute constant, then \(|D_\lambda|\ge n_1(\lambda)\) on \(\mathcal V\) and \(\|1/D_\lambda\|_*\le2/n_1(\lambda)\) for all \(\lambda\in\mathcal R\).*

*Proof.* Let \(n_1\ge n_2\ge\dots\ge n_r\), \(r=|\lambda|\), be the modes of \(q^\lambda\) with multiplicity. Up to a common sign, \(\sum_j(\alpha_j-\beta_j)j^2=\sum_i\varepsilon_in_i^2\), \(\varepsilon_i=\pm1\), \(\varepsilon_1=1\), and \(\varepsilon_i=1\) whenever \(n_i=n_1\), because \(\lambda\) is nondiagonal. By \(\mathcal E(\lambda)>n_1^{-1/4}\) we have \(n_2n_3\cdots n_r<n_1^{5/4}\). We show that \(D^0=\sum_i\varepsilon_in_i^2\ge\frac54n_1\).

If \(n_2=n_1\), then \(n_3\cdots n_r<n_1^{1/4}\), so \(D^0\ge2n_1^2-rn_1^{1/2}\ge n_1^2\). If \(\frac12n_1\le n_2<n_1\), then \(n_3\cdots n_r<2n_1^{1/4}\), so \(D^0\ge n_1^2-n_2^2-4rn_1^{1/2}\ge(n_1-n_2)(n_1+n_2)-4n_1^{3/4}\ge\frac32n_1-4n_1^{3/4}\). If \(n_2<\frac12n_1\), then \(n_3^2\le n_2n_3<n_1^{5/4}\), so \(D^0\ge n_1^2-\frac14n_1^2-rn_1^{5/4}\ge\frac34n_1^2-n_1^{3/2}\). In all cases \(D^0\ge\frac54n_1\) for \(N_0\) large.

By (3.5) \(|D_\lambda|\ge\frac54n_1-\frac18n_1^{1/4}\ge n_1\) and \(\sum_i\sup|\partial_{v_i}D_\lambda|\le\frac54n_1^{1/4}\). Hence \(\|1/D_\lambda\|_*\le n_1^{-1}+\frac54n_1^{1/4}n_1^{-2}\le2/n_1\). ∎

### 3.3 The normal form

For a series \(P\) let \(P^{\mathrm{nd}}\) be the sum of its nondiagonal monomials. For \(p\ge0\) let \(w_p(\lambda)=n_1(\lambda)^p\) for nondiagonal and \(w_p(\lambda)=1\) for diagonal \(\lambda\), and \(|P|_{M,\rho;p}=|\sum_\lambda w_p(\lambda)P_\lambda q^\lambda|_{M,\rho}\). For \(f=\sum_\lambda f_\lambda q^\lambda\) let \(\|f\|_{3,\rho}^{\mathrm{maj}}=\sum_\lambda\|f_\lambda\|_*\rho^{|\lambda|}\Pi(\lambda)^{-3/2}\); it bounds \(|f|\) on \(\mathbb D_{3,\rho}\).

**Proposition 3.3.** *Let \(M\ge4\) and \(R\ge1\). There are constants \(C_1\ge1\) and \(\epsilon_1>0\), which depend only on \(M\) and \(R\), with the following property. Let (3.5) hold and let \(P=\sum_{|\lambda|\ge3}P_\lambda(v)q^\lambda\) be a real Hamiltonian with \(\epsilon:=|P|_{3,e^{3M+3}R}\le\epsilon_1\). Then for every \(v\in\mathcal V\) there is an analytic map \(\Xi=\mathrm{id}+\xi:\mathbb D_{3,R}\to\mathbb D_{3,2R}\), which maps real points to real points, preserves the form \(\mathrm i\sum_jdq_j\wedge d\bar q_j\), and satisfies*

\[ \Bigl(\sum_j\lambda_j|q_j|^2+P\Bigr)\circ\Xi=\sum_j\lambda_j|q_j|^2+P', \]
\[ |P'|_{3,R}\le C_1\epsilon,\qquad|P'|_{M,R}\le C_1\epsilon,\qquad|P'|_{M,R;p_0}\le C_1\epsilon\quad\text{with }p_0=\tfrac{M-3}8, \tag{3.6}\]
\[ \|\xi_j\|_{3,R}^{\mathrm{maj}}\le C_1\epsilon\,j^{-3/2},\qquad\|\bar\xi_j\|_{3,R}^{\mathrm{maj}}\le C_1\epsilon\,j^{-3/2}\qquad(j\in\Lambda). \tag{3.7}\]

(\(\xi_j,\bar\xi_j\) are the components of \(\xi\) belonging to \(q_j,\bar q_j\). For fixed \(N\) the first estimate in (3.6) of course implies estimates of the other two kinds; the point is that \(C_1\) does not depend on \(N\).)

*Proof.* Constants \(C\) depend on \(M,R\) only. Let \(\eta=\frac1{4(p_0+1)}\), \(N_{j+1}=N_j^{1+\eta}\), \(\delta_j=2^{-j-2}\) \((j\ge0)\), where \(N_0=N_0(M)\) is large. We call \(\mathcal S_j=\{\lambda:N_j\le n_1(\lambda)<N_{j+1}\}\) the \(j\)-th shell. *A sweep* is the following sequence of transformations. Let \(P^{(0)}\) be given, \(|P^{(0)}|_{3,\rho_0}\le1\), \(\rho_{j+1}=e^{-\delta_j}\rho_j\). If \(P^{(j)}\) has been defined, let

\[ F_j=\sum_{\lambda\in\mathcal R\cap\mathcal S_j}\frac{\mathrm i}{D_\lambda}P^{(j)}_\lambda q^\lambda . \]

\(F_j\) is real, and with \(\mathcal N=\sum_j\lambda_j|q_j|^2\) we have \(\{\mathcal N,F_j\}=\mathrm i\sum_\lambda D_\lambda F_{j,\lambda}q^\lambda=-P^{(j)}_{\mathcal R\cap\mathcal S_j}\), where the index \(\mathcal R\cap\mathcal S_j\) denotes the partial sum. By Lemma 3.1(b) \((\mathcal N+P^{(j)})\circ\varphi^1_{F_j}=\mathcal N+P^{(j+1)}\) (the norm of the quadratic function \(\mathcal N\) is finite for given \(N\); it depends on \(N\), but it is used only for the convergence of the series, since \(\operatorname{ad}_{F_j}\mathcal N\) is replaced by \(-P^{(j)}_{\mathcal R\cap\mathcal S_j}\) before anything is estimated) with

\[ P^{(j+1)}=P^{(j)}-P^{(j)}_{\mathcal R\cap\mathcal S_j}+\Delta_j,\qquad\Delta_j=\sum_{n\ge1}\frac1{n!}\operatorname{ad}_{F_j}^n\Bigl(P^{(j)}-\tfrac1{n+1}P^{(j)}_{\mathcal R\cap\mathcal S_j}\Bigr). \tag{3.8}\]

The sweep ends as soon as \(N_j>N\); then nothing is left to be removed, and formally all later \(F_j\) and \(\Delta_j\) vanish. The result is denoted by \(P^{(\infty)}\).

*Bounds which are kept during a sweep.* Let \(M'\in[3,M]\), and assume \(|P^{(0)}|_{M',\rho_0}\le A\le1\). We claim

\[ |P^{(j)}|_{M',\rho_j}\le2A,\qquad|F_j|_{M',\rho_j}\le4AN_j^{-1},\qquad|\Delta_j|_{M',\rho_{j+1}}\le C2^jN_j^{-1}A . \tag{3.9}\]

Indeed, if the first inequality holds for \(j\), then the second follows from Lemma 3.2, and, as \(4N_j^{-1}\le\delta_j/34\) for \(N_0\) large, Lemma 3.1(b) gives \(|\Delta_j|_{M',\rho_{j+1}}\le\frac{34}{\delta_j}\cdot\frac{4A}{N_j}\cdot2A\). (The coefficients of the series in brackets in (3.8) are bounded by those of \(P^{(j)}\).) Finally \(\sum_jC2^jN_j^{-1}\le1\) for \(N_0\) large, so \(|P^{(j+1)}|_{M',\rho_{j+1}}\le A+\sum_{i\le j}|\Delta_i|_{M',\rho_{i+1}}\le2A\).

*Structure of the result.* Let \(\nu\in\mathcal S_j\), or \(n_1(\nu)<N_0\) (then we put \(j=-1\)). Since a monomial of the shell \(\mathcal S_j\) is removed only in the step \(j\),

\[ P^{(\infty)}_\nu=\mathbf 1_{\{\nu\notin\mathcal R\}}\Bigl(P_\nu^{(0)}+\sum_{0\le i<j}\Delta_{i,\nu}\Bigr)+\sum_{i\ge\max(j,0)}\Delta_{i,\nu}. \tag{3.10}\]

In the first sum \(n_1(\nu)\ge N_{i+1}\), in the last sum \(n_1(\nu)<N_{i+1}\).

*Stage A: raising the class.* Let \(3\le M'\le M''\le M\), \(M''\le M'+\frac12\), and \(|P^{(0)}|_{3,\rho_0}\le A\), \(|P^{(0)}|_{M',\rho_0}\le A\) with \(A\le1\). We claim that after one sweep, with \(\rho'=e^{-1}\rho_0\),

\[ |P^{(\infty)}|_{3,\rho'}\le2A,\qquad|P^{(\infty)}|_{M'',\rho'}\le CA . \tag{3.11}\]

The first inequality is (3.9) for the class 3. For the second we use (3.3) with \(w=1\), where the relevant factor is \(\mathcal E(\nu)^{(M''-M')/2}\le\max\{1,\mathcal E(\nu)\}^{1/4}\), and (3.9) for the class \(M'\). Consider the first term in (3.10), \(\nu\notin\mathcal R\). There are three possibilities. Either \(\mathcal E(\nu)\le1\) (this is so if \(\nu\) is diagonal or if \(\mathcal E(\nu)\le n_1(\nu)^{-1/4}\)); or \(n_1(\nu)<N_0\), and then \(\mathcal E(\nu)^{1/4}\le N_0^{1/4}\); or \(|\nu|>n_1(\nu)^{1/4}\), and then \(\mathcal E(\nu)^{1/4}\le n_1(\nu)^{1/4}<|\nu|\), which is compensated by the loss of radius: \(\rho'=e^{-1/2}\rho_\infty\), \(\rho_\infty:=e^{-1/2}\rho_0\le\rho_j\), and \(ne^{-(n-2)/2}\le3\). By (3.10) the coefficients in the first term are bounded by \(\|P^{(0)}_\nu\|_*+\sum_i\|\Delta_{i,\nu}\|_*\); so the first terms together contribute at most \(C(A+\sum_iC2^iN_i^{-1}A)\le CA\). In the last sum of (3.10) \(\mathcal E(\nu)^{1/4}\le n_1(\nu)^{1/4}\le N_{i+1}^{1/4}\le N_i^{1/2}\), since \(1+\eta\le2\). So these terms contribute at most \(\sum_iN_i^{1/2}C2^iN_i^{-1}A\le CA\).

Starting with \(P\), \(M'=3\) and \(A=\epsilon\) (the norm of class 3 at the radius \(e^{3M+3}R\)), we reach the class \(M\) after at most \(2(M-3)+1\) sweeps. The result has norms \(\le C\epsilon\) in the classes \(3\) and \(M\). (At each sweep the number \(A\) is multiplied by a constant; \(A\le1\) is guaranteed by the choice of \(\epsilon_1\).)

*Stage B: decay of the nondiagonal terms.* Let \(0\le p\le p''\le p_0\), \(p''\le p+\frac18\), and \(|P^{(0)}|_{3,\rho_0}\le A\), \(|P^{(0)}|_{M,\rho_0;p}\le A\) with \(A\le1\). We claim that after one sweep, with \(\rho'=e^{-1}\rho_0\),

\[ |P^{(\infty)}|_{3,\rho'}\le2A,\qquad|P^{(\infty)}|_{M,\rho';p''}\le CA . \tag{3.12}\]

First we show by induction that \(|P^{(j)}|_{M,\rho_j;p}\le2A\). As \(F_j\) consists of nondiagonal monomials with \(n_1\ge N_j\), Lemma 3.2 gives \(|F_j|_{M,\rho_j}\le2N_j^{-1-p}\cdot2A\). Decompose \(P^{(j)}=P^<+P^\ge\), where \(P^<\) contains the monomials with \(n_1<N_{j+1}\), and \(\Delta_j=\Delta_j^<+\Delta_j^\ge\) correspondingly; \(P^{(j)}_{\mathcal R\cap\mathcal S_j}\) belongs to \(P^<\). By Lemma 3.1(c) with \(X=N_{j+1}\) the monomials of \(\Delta_j^<\) have \(n_1<N_{j+1}\), those of \(\Delta_j^\ge\) have \(n_1\ge N_{j+1}\). By (3.4)

\[ |\Delta_j^\ge|_{M,\rho_{j+1};p}\le\frac{34}{\delta_j}\cdot4AN_j^{-1-p}\cdot2A\le C2^jN_j^{-1}A, \]

and for every \(p'\ge0\), by Lemma 3.1(b),

\[ |\Delta_j^<|_{M,\rho_{j+1};p'}\le N_{j+1}^{p'}\,|\Delta_j^<|_{M,\rho_{j+1}}\le N_{j+1}^{p'}\,\frac{34}{\delta_j}\cdot4AN_j^{-1-p}\cdot2A\le C2^jN_j^{p'(1+\eta)-p-1}A . \tag{3.13}\]

For \(p'=p\) the exponent is \(p\eta-1\le-\frac34\). Hence \(\sum_j|\Delta_j|_{M,\rho_{j+1};p}\le A\) for \(N_0\) large, and the induction works as for (3.9).

Now consider (3.10) with the weight \(w_{p''}\). For diagonal \(\nu\) the weight is \(1\), and there is nothing to prove. Let \(\nu\) be nondiagonal. In the last sum \(n_1(\nu)<N_{i+1}\), so \(\Delta_{i,\nu}\) is a coefficient of \(\Delta_i^<\), and by (3.13) with \(p'=p''\) the contribution of these terms is at most \(\sum_iC2^iN_i^{-1/2}A\le CA\), because \(p''(1+\eta)-p-1\le\frac18+p''\eta-1\le\frac18+\frac14-1\). In the first term \(\nu\notin\mathcal R\), and there are again three possibilities. If \(n_1(\nu)<N_0\), the weight is at most \(N_0^{p_0}\), and we use the bound in the class \(M\). If \(|\nu|>n_1(\nu)^{1/4}\), then the weight is at most \(|\nu|^{4p_0}\), and \(\sup_nn^{4p_0}e^{-(n-2)/2}\le C\); we use again the class \(M\) and the loss of radius. If \(\mathcal E(\nu)\le n_1(\nu)^{-1/4}\), we use the bound in the class \(3\), (3.9) with \(M'=3\), and (3.3) for the change from the class \(3\) to the class \(M\): the factor is

\[ n_1(\nu)^{p''}\,\mathcal E(\nu)^{(M-3)/2}\le n_1(\nu)^{p''-(M-3)/8}\le1 . \]

This proves (3.12). After at most \(8p_0+1=M-2\) sweeps we reach \(p''=p_0\).

*Conclusion.* All in all there are at most \(3M-7\) sweeps, and the radius decreases by the factor \(e^{-1}\) in each. So the final \(P'\) satisfies (3.6) even with \(e^{10}R\) in place of \(R\).

*The transformation.* Let \(\varphi_1,\varphi_2,\dots\) be the maps \(\varphi^1_{F}\) in the order of their application (all sweeps), \(F_{(i)}\) the corresponding generating functions, \(\delta_{(i)}\) the corresponding losses, and \(\Xi_i=\varphi_1\circ\dots\circ\varphi_i=\mathrm{id}+\xi^{(i)}\). By (3.9) with \(M'=3\) we have \(\sum_i|F_{(i)}|_{3}/\delta_{(i)}\le C\epsilon\), where the norms are taken at the radii at which the transformations take place; all these radii are \(\geq e^{10}R\). For a series \(f\), \(\rho>0\), \(0<\delta\le1\),

\[ \|\{f,F\}\|^{\mathrm{maj}}_{3,e^{-\delta}\rho}\le\sum_\lambda\|f_\lambda\|_*(e^{-\delta}\rho)^{|\lambda|}\Pi(\lambda)^{-3/2}\sum_kd_k(\lambda)\,|F|_{3,\rho}\le\frac1{e\delta}|F|_{3,\rho}\|f\|^{\mathrm{maj}}_{3,\rho}, \]

because by (3.2) (for the majorants) the factor \(q_k\) or \(\bar q_k\), which is bounded by \(e^{-\delta}\rho k^{-3/2}\), is replaced by a series with majorant norm at most \(e^{-\delta}\rho k^{-3/2}|F|_{3,\rho}\). Iterating with \(\delta/n\) and using \(n^n\le e^nn!\) we get \(\|f\circ\varphi_F^1-f\|^{\mathrm{maj}}_{3,e^{-\delta}\rho}\le\sum_{n\ge1}(|F|_{3,\rho}/\delta)^n\|f\|_{3,\rho}^{\mathrm{maj}}\le\frac{2|F|_{3,\rho}}\delta\|f\|_{3,\rho}^{\mathrm{maj}}\) if \(|F|_{3,\rho}\le\frac\delta2\). We choose radii \(e^2R=\varrho_0>\varrho_1>\dots\ge eR\) with \(\varrho_i=e^{-\tilde\delta_i}\varrho_{i-1}\), where \(\tilde\delta_i=\delta_{(i)}/(3M)\); then \(\sum_i\tilde\delta_i\le1\). For \(\epsilon_1\) small we have \(|F_{(i)}|_{3}\le\tilde\delta_i/34\) for all \(i\), so by Lemma 3.1(b) \(\varphi_i\) maps \(\mathbb D_{3,\varrho_i}\) into \(\mathbb D_{3,\varrho_{i-1}}\), and \(\Xi_i\) is defined on \(\mathbb D_{3,\varrho_i}\). From \(\Xi_i=\Xi_{i-1}\circ\varphi_i\), \(\xi_j^{(i)}=\xi_j^{(i-1)}\circ\varphi_i+(q_j\circ\varphi_i-q_j)\), it follows that with \(t_i=2|F_{(i)}|_{3,\varrho_{i-1}}/\tilde\delta_i\)

\[ \|\xi_j^{(i)}\|^{\mathrm{maj}}_{3,\varrho_i}\le(1+t_i)\|\xi_j^{(i-1)}\|^{\mathrm{maj}}_{3,\varrho_{i-1}}+t_i\varrho_{i-1}j^{-3/2},\qquad\sum_it_i\le C\epsilon . \]

This gives (3.7), also with \(eR\) in place of \(R\), for the final map \(\Xi\) (for given \(N\) the number of factors is finite). For \(\epsilon_1\) small \(\Xi(\mathbb D_{3,R})\subset\mathbb D_{3,2R}\). The maps \(\varphi^1_F\) are symplectic and real, since \(F\) is real. ∎

*Remark.* The proposition uses only (3.5) and is purely deterministic: no parameters are removed. Diagonal terms \(|q_a|^2q^\varkappa\) are not removed although their divisors may be large. They are harmless later: either their Fourier index does not contain the high mode \(a\), or \(a\in\operatorname{supp}\varkappa\), and then \(\mathcal E=1/\Pi(\varkappa)\le1/a\).

## 4. An abstract KAM theorem

This section is independent of Sections 2 and 3. It is a variant of Theorem 3 of [A]. The differences are: the quasi-norm has the form \(\sum_l\sup_k\) (so that, for decreasing \(I_k\) like \(k^{-M}\), terms \(\sum_kI_ky_kf_k(\theta)\) with \(f_k\) not decaying in \(k\) are admitted; see Step 4 of the proof of Lemma 5.1); the coefficients are \(C^1\) functions of the parameters instead of power series; in (H1) only the sums over the parameters \(v_i\) for each fixed frequency are assumed to be small, and not the sums over the frequencies for a fixed parameter, which makes a new proof of Lemma 4.4(b) necessary; there is a free weight \(p\); and the exactness (e) is added. (On the other hand, here \(Q_0\) is measured in the same global quasi-norm as \(R_0\).) All proofs are given.

Throughout Section 4: \(s=\frac1{10}\), \(c_s=\sum_{q\ge1}(q!)^{-s}\); \(\Lambda\) is a finite set; \(I_j>0\) and \(p_j\ge1\) for \(j\in\Lambda\). "Absolute constant" means a number which depends on nothing, in particular not on \(\Lambda,I,p\); \(C\) denotes absolute constants, which may change from line to line.

### 4.1 Series and quasi-norms

The variables are \(\theta\in\mathbb T^\Lambda\), \(y\in\mathbb R^\Lambda\), with the complex domains \(D_\sigma=\{|\mathrm{Im}\,\theta_j|\le\sigma,\ |y_j|\le e^\sigma\ (j\in\Lambda)\}\). We consider series \(F=\sum_{l,m}F_{l,m}e^{\mathrm il\cdot\theta}y^m\), \((l,m)\in\mathbb Z^\Lambda\times\mathbb N_0^\Lambda\), and write \(|l|=\sum_j|l_j|\), \(|m|=\sum_jm_j\), \(|(l,m)|=|l|+|m|\), \(\operatorname{supp}(l,m)=\{j:(l_j,m_j)\ne0\}\), and \((l,m)\ni k\) for \(k\in\operatorname{supp}(l,m)\). \(F\) is called *real* if \(F_{-l,m}=\overline{F_{l,m}}\), i.e. if it is real for real \(\theta,y\). The coefficients are numbers or \(C^1\) functions on a closed box \(B\subset\mathbb R^\Lambda\) (the parameter domain, with variable \(v\)); for them we use, with a fixed \(\vartheta\in(0,1]\),

\[ \|f\|=\sup_B|f|+\vartheta\sum_{i\in\Lambda}\sup_B|\partial_{v_i}f|,\qquad\text{so that}\quad\|fh\|\le\|f\|\,\|h\|, \tag{4.1}\]

(and \(\|f\|=|f|\) for numbers). \(C^1(B)\) with \(\|\cdot\|\) is a Banach algebra.

*Weights.* Let \(\mathbf g:\mathbb Z^\Lambda\to[1,\infty)\) be a function with \(\mathbf g(0)=1\) and \(\mathbf g(l+l')\le\mathbf g(l)\mathbf g(l')\). For \(A\subset\Lambda\), \(k\in\Lambda\) put \(W_k(A)=\max_{j\in A\cup\{k\}}(I_k/I_j)^{s/2}\ge1\). \(W_k(A)\) is nondecreasing in \(A\), \(W_k(A)=W_k(A\cup\{k\})\), and

\[ W_j(A\cup A')\le W_j(A)\,W_k(A')\qquad\text{if }k\in A\cup\{j\}, \tag{4.2}\]

because \(I_j/I_i=(I_j/I_k)(I_k/I_i)\) for \(i\in A'\). We write \(W_k(l,m)=W_k(\operatorname{supp}(l,m))\).

*Families.* Let \(w=(w_\iota)_{\iota\in\mathcal J}\) be a finite family of series; to each \(\iota\) belongs a site \(k(\iota)\in\Lambda\). For \(\sigma\ge0\) let

\[ |w|_\sigma=\sum_l\mathbf g(l)\,\sup_{\iota\in\mathcal J}\sum_mW_{k(\iota)}(l,m)\,\|w_{\iota;l,m}\|^s\,e^{s\sigma|(l,m)|} . \]

For a matrix \(\mathsf M=(\mathsf M_{\iota\iota'})\) of series let \(|\mathsf M|^{\rm mat}_\sigma=\sum_l\mathbf g(l)\sup_\iota\sum_{\iota'}\sum_mW_{k(\iota)}(\operatorname{supp}(l,m)\cup\{k(\iota')\})\|\mathsf M_{\iota\iota';l,m}\|^se^{s\sigma|(l,m)|}\). If the series depend also on \(t\) through power series, \(w=\sum_{q\ge0}t^qw^{[q]}\), we *define* the quasi-norms by \(|w|_\sigma=\sum_q|w^{[q]}|_\sigma\), and in the same way \([\![\cdot]\!]_\sigma\) and \(|\cdot|^{\rm mat}_\sigma\) (this convention is essential: for \(s<1\) the quasi-norm of an integral over \(t\) is not bounded by the integral of the quasi-norm); for \(|t|\le1\) the value at \(t\) has at most this quasi-norm, and so has \(\int_0^1\psi(t)w(t)dt\) if \(|\psi|\le1\).

These quasi-norms are subadditive (\((\sum x_i)^s\le\sum x_i^s\)) and nondecreasing in \(\sigma\). From (4.2) and \(\mathbf g(l'+l'')\le\mathbf g(l')\mathbf g(l'')\) we get

\[ |\mathsf Mw|_\sigma\le|\mathsf M|_\sigma^{\rm mat}\,|w|_\sigma,\qquad\bigl|(w_\iota w'_\iota)_\iota\bigr|_\sigma\le|w|_\sigma|w'|_\sigma\ \text{ if }k(\iota)\text{ is the same for both families}. \tag{4.3}\]

*Proof of the first inequality.* The coefficient of \((\mathsf Mw)_\iota\) at \((l,m)\) is \(\sum_{\iota'}\sum\mathsf M_{\iota\iota';l',m'}w_{\iota';l'',m''}\) over \(l'+l''=l\), \(m'+m''=m\), and \(W_{k(\iota)}(l,m)\le W_{k(\iota)}(\operatorname{supp}(l',m')\cup\{k(\iota')\})W_{k(\iota')}(l'',m'')\) by (4.2). Hence, for fixed \(l\), \(\sup_\iota\sum_m(\dots)\) is at most \(\sum_{l'+l''=l}\) of the product of \(\sup_\iota\sum_{\iota'}\sum_{m'}(\dots)\) and \(\sup_{\iota'}\sum_{m''}(\dots)\). The second inequality is proved in the same way. ∎

Since \(s<1\), \(\sum_{l,m}|F_{l,m}|e^{\sigma|(l,m)|}\le(\sum_{l,m}|F_{l,m}|^se^{s\sigma|(l,m)|})^{1/s}\). So finite quasi-norms imply absolute convergence on \(D_\sigma\) (in \(C^1(B)\) with respect to \(v\)), and all rearrangements below are justified. We shall also use, for integers \(n\ge1\) and \(0<\delta\le1\),

\[ n^s\le n\le\tfrac4\delta e^{s\delta n}. \tag{4.4}\]

*Hamiltonians.* The Hamiltonian equations of \(F\) are always taken with respect to the form \(\sum_kI_kdy_k\wedge d\theta_k\):

\[ \dot\theta_k=I_k^{-1}\partial_{y_k}F,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}F\qquad(k\in\Lambda). \tag{4.5}\]

The right hand sides form the family \(X_F=(f_k,h_k)_{k\in\Lambda}\) (\(k\) is the site of \(f_k\) and \(h_k\)). \(\{F,G\}=\sum_kI_k^{-1}(\partial_{\theta_k}F\partial_{y_k}G-\partial_{y_k}F\partial_{\theta_k}G)\), so \(\frac{d}{dt}G\circ\varphi_F^t=\{G,F\}\circ\varphi^t_F\) for the flow \(\varphi^t_F\). The quasi-norm of a Hamiltonian is

\[ [\![F]\!]_\sigma=\sum_l\mathbf g(l)\,\sup_{k\in\Lambda}\ \sum_{m:\,(l,m)\ni k}I_k^{-s}\,W_k(l,m)\,\|F_{l,m}\|^s\,e^{s\sigma|(l,m)|}. \]

The constant term \((l,m)=(0,0)\) does not contribute. We have, for \(0<\delta\le1\) and, in the second inequality, \(\sigma\le1\),

\[ |X_F|_\sigma\le\tfrac4\delta[\![F]\!]_{\sigma+\delta},\qquad[\![F]\!]_\sigma\le3|X_F|_\sigma. \tag{4.6}\]

*Proof.* The coefficient of \(f_k\) at \((l,m-\mathbf e_k)\) is \(I_k^{-1}m_kF_{l,m}\), the one of \(h_k\) at \((l,m)\) is \(-\mathrm iI_k^{-1}l_kF_{l,m}\); only \((l,m)\ni k\) occur, and \(W_k(l,m-\mathbf e_k)=W_k(l,m)\) because \(W_k(A)=W_k(A\cup\{k\})\). With (4.4) the first inequality follows. If \((l,m)\ni k\), then \(I_k^{-1}\|F_{l,m}\|\) is at most \(\|h_{k;l,m}\|\) if \(l_k\ne0\), and at most \(\|f_{k;l,m-\mathbf e_k}\|\) if \(l_k=0\). As \(1+e^{s}\le3\), the second inequality follows. ∎

### 4.2 Substitutions and flows

**Lemma 4.1.** *Let \(0<\delta\le1\), \(\sigma\ge0\) and let \((a,b)=(a_k,b_k)_{k\in\Lambda}\) be a family (possibly depending on \(t\)) with \(|(a,b)|_\sigma\le u\), \(c_su\le\frac12s\delta\). Let \(T(\theta,y)=(\theta+a,y+b)\). Then for every family \(w\)*

\[ |w\circ T|_\sigma\le2|w|_{\sigma+\delta},\qquad|w\circ T-w|_\sigma\le\frac{2c_su}{s\delta}|w|_{\sigma+\delta}, \tag{4.7}\]

*and the same holds for matrices with \(|\cdot|^{\rm mat}\).*

*Proof.* Let \(\eta_k^\pm=e^{\pm\mathrm ia_k}-1=\sum_{q\ge1}(\pm\mathrm ia_k)^q/q!\) and let \(z\) be the family consisting of all \(\eta^+_k,\eta_k^-,b_k\). By (4.3) and \(u\le1\), \(|z|_\sigma\le u+\sum_{q\ge2}(q!)^{-s}u^q\le U:=c_su\). For \(l\in\mathbb Z^\Lambda\) let \(\hat u_l=\sup_z\sum_mW_k(l,m)\|z_{l,m}\|^se^{s\sigma|(l,m)|}\), the supremum over all members of the family \(z\); thus \(\sum_l\mathbf g(l)\hat u_l\le U\).

Consider a monomial \(e_\mu=e^{\mathrm iL\cdot\theta}y^m\), \(\mu=(L,m)\), of a component \(w_\iota\), \(k=k(\iota)\). It is a product of \(|\mu|\) factors \(e^{\pm\mathrm i\theta_j}\) or \(y_j\), \(j\in\operatorname{supp}\mu\). In \(e_\mu\circ T\) a factor \(e^{\pm\mathrm i\theta_j}\) becomes \(e^{\pm\mathrm i\theta_j}(1+\eta_j^\pm)\) and a factor \(y_j\) becomes \(y_j+b_j\). Expanding, \(e_\mu\circ T\) is a sum over all subsets \(S\) of the set of factors, where in the factors belonging to \(S\) the summand with \(\eta^\pm_j\) or \(b_j\) is chosen; \(S=\emptyset\) gives \(e_\mu\). Let \(\#S=q\) and expand the \(q\) chosen members of \(z\) into monomials \((l_1,m_1),\dots,(l_q,m_q)\). The result is a monomial with first index \(L+l_1+\dots+l_q\), whose support is contained in the union of \(\operatorname{supp}\mu\) and the \(\operatorname{supp}(l_i,m_i)\); by (4.2), applied once for every \(i\) (the site of the \(i\)-th member of \(z\) lies in \(\operatorname{supp}\mu\)), its weight \(W_k\) is at most \(W_k(\mu)\prod_iW_{k_i}(l_i,m_i)\). There are \(\binom{|\mu|}q\) sets \(S\) with \(q\) elements. Therefore

\[ |w\circ T|_\sigma\le\sum_{q\ge0}\sum_L\sum_{l_1,\dots,l_q}\mathbf g(L)\prod_i\mathbf g(l_i)\ \sup_\iota\sum_mW_{k(\iota)}(L,m)\|w_{\iota;L,m}\|^se^{s\sigma|(L,m)|}\binom{|(L,m)|}q\prod_i\hat u_{l_i}. \]

By \(\binom Nq\le(s\delta)^{-q}(1+s\delta)^N\le(s\delta)^{-q}e^{s\delta N}\) this is at most \(\sum_{q\ge0}(U/(s\delta))^q|w|_{\sigma+\delta}\). As \(U/(s\delta)\le\frac12\), the sum over \(q\ge0\) is \(\le2\) and the sum over \(q\ge1\), which bounds \(w\circ T-w\), is \(\le2U/(s\delta)\). For matrices replace \(\sup_\iota\sum_m\) by \(\sup_\iota\sum_{\iota'}\sum_m\) and \(W_{k(\iota)}(L,m)\) by \(W_{k(\iota)}(\operatorname{supp}(L,m)\cup\{k(\iota')\})\). If the series depend on \(t\), the powers of \(t\) are carried along as an additional summation index outside the suprema. ∎

**Lemma 4.2 (flows).** *Let \(c_1=s/(4c_s)\), \(0<\delta\le1\), \(\sigma\ge0\), and let \(X=(f_k,h_k)_{k\in\Lambda}\) be a family with \(|X|_{\sigma+\delta}\le c_1\delta\). Then for \(|t|\le1\) the flow of \(\dot\theta_k=f_k\), \(\dot y_k=h_k\) is defined on \(D_\sigma\) with values in \(D_{\sigma+\delta}\), and equals \(T_t=(\theta+a(t),y+b(t))\) with power series \(a,b\) in \(t\) and \(|(a,b)|_\sigma\le2|X|_{\sigma+\delta}\) (including the sum over the powers of \(t\)). If \(X\) is real, \(T_t\) maps real points to real points for real \(t\).*

*Proof.* We look for \(a=\sum_{q\ge1}a^{[q]}t^q\), \(b=\sum_{q\ge1}b^{[q]}t^q\) with \(\frac d{dt}(a,b)=X\circ T_t\). The coefficient of \(t^q\) in \(X\circ T_t\) depends only on \(a^{[q']},b^{[q']}\), \(q'\le q\); so \((a,b)^{[q+1]}=\frac1{q+1}(X\circ T_t)^{[q]}\) determines all coefficients recursively. Let \(u=2|X|_{\sigma+\delta}\); then \(c_su\le\frac12s\delta\). We claim \(\sum_{q\le n}|(a,b)^{[q]}|_\sigma\le u\) for all \(n\). For \(n=0\) this is trivial. If it holds for \(n\), let \(T^{(n)}\) be the substitution with the sums truncated at \(q\le n\); then \((X\circ T_t)^{[q]}=(X\circ T^{(n)})^{[q]}\) for \(q\le n\), and by (4.7) \(\sum_{q\le n}|(a,b)^{[q+1]}|_\sigma\le|X\circ T^{(n)}|_\sigma\le2|X|_{\sigma+\delta}=u\). This proves the claim. On \(D_\sigma\) and for \(|t|\le1\) we have \(|a_k|,|b_k|\le u^{1/s}\le u\le\delta/20\), hence \(T_t(D_\sigma)\subset D_{\sigma+\delta}\) (\(e^\sigma+\delta/20\le e^{\sigma+\delta}\)), and the series solve the equations. Reality is clear. ∎

**Lemma 4.3.** *There are absolute constants \(c_2\in(0,1)\), \(C\) with the following property. Let \(0<\delta\le1\), \(\sigma\ge0\), \(\sigma+3\delta\le1\), and let \(F\) be a real Hamiltonian with \([\![F]\!]_{\sigma+3\delta}\le c_2\delta^2\). Then for \(|t|\le1\) the flow \(\varphi^t\) of (4.5) satisfies*

\[ |\varphi^t-\mathrm{id}|_{\sigma+\delta}\le\tfrac8\delta[\![F]\!]_{\sigma+3\delta},\qquad[\![G\circ\varphi^t-G]\!]_\sigma\le C\delta^{-3}[\![F]\!]_{\sigma+3\delta}\,[\![G]\!]_{\sigma+3\delta} \tag{4.8}\]

*for every Hamiltonian \(G\) (both including the sum over the powers of \(t\)).*

*Proof.* Let \(c_2=c_1/8\). By (4.6) \(|X_F|_{\sigma+2\delta}\le\frac4\delta[\![F]\!]_{\sigma+3\delta}\le c_1\delta\). Lemma 4.2 (with \(\sigma+\delta\) in place of \(\sigma\)) gives \(\varphi^t=\mathrm{id}+w(t)\) with \(|w|_{\sigma+\delta}\le u:=\frac8\delta[\![F]\!]_{\sigma+3\delta}\), and \(c_su\le8c_sc_2\delta=\frac14s\delta\). The same bound holds for \(w(-t)\).

\(\varphi^t\) is symplectic, hence \(X_{G\circ\varphi^t}=(D\varphi^t)^{-1}(X_G\circ\varphi^t)\), and \((D\varphi^t)^{-1}=(D\varphi^{-t})\circ\varphi^t=1+\mathsf M\) with \(\mathsf M=(Dw(-t))\circ\varphi^t\). So

\[ X_{G\circ\varphi^t-G}=(X_G\circ\varphi^t-X_G)+\mathsf M\,(X_G\circ\varphi^t). \]

(\(\varphi^{-t}\circ\varphi^t\) is defined on \(D_\sigma\), because \(\varphi^t(D_\sigma)\subset D_{\sigma+\delta}\) by Lemma 4.2.) By (4.7) and by (4.6) with \(2\delta\) in place of \(\delta\) the first term has \(|\cdot|_\sigma\le\frac{2c_su}{s\delta}\cdot\frac2\delta[\![G]\!]_{\sigma+3\delta}\le C\delta^{-3}[\![F]\!]_{\sigma+3\delta}[\![G]\!]_{\sigma+3\delta}\). For the second term: the derivative with respect to \(\theta_i\) or \(y_i\) multiplies the coefficient of \(w_\iota\) at \((l,m)\) by \(\mathrm il_i\) or \(m_i\), and \(i\in\operatorname{supp}(l,m)\); by the definition of \(|\cdot|^{\rm mat}\), \(\sum_i(|l_i|^s+m_i^s)\le|(l,m)|\) and (4.4), \(|Dw|^{\rm mat}_{\sigma+\delta/2}\le\frac8\delta|w|_{\sigma+\delta}\). Lemma 4.1 with \(\delta/2\) (note \(c_su\le\frac12s\cdot\frac\delta2\)) gives \(|\mathsf M|^{\rm mat}_\sigma\le\frac{16}\delta u\), and \(|X_G\circ\varphi^t|_\sigma\le2|X_G|_{\sigma+\delta}\le\frac4\delta[\![G]\!]_{\sigma+3\delta}\). Now (4.3) and the second inequality of (4.6) finish the proof. ∎

### 4.3 The numbers of the iteration and the boxes

As in [A, Section 3.1] let \(m_0\in\mathbb N\), \(m_{n+1}=\lceil\frac54m_n\rceil\) and

\[ \chi_n=2^{-0.99m_n},\quad K_n=2^{m_n/2000},\quad\rho_n=2^{-5(m_{n+1}-m_n)},\quad\delta_n=2^{-n-5},\quad\sigma_n=\tfrac12+2^{-n-1}. \]

Then \(\sigma_n-\sigma_{n+1}=8\delta_n\), \(\frac54m_n\le m_{n+1}\le\frac54m_n+1\) and

\[ m_n-m_0\ge\tfrac n4m_0,\qquad\sum_{k<n}m_k\ge4(m_n-m_0)-4n. \tag{4.9}\]

For given absolute constants \(C,a>0\) there is \(m_*\) such that

\[ C2^{10n}\le2^{am_n}\ \text{ for all }n\ge0,\quad\text{if }m_0\ge m_*. \tag{4.10}\]

This is used finitely often, with absolute constants \(C\) and \(a\ge5\cdot10^{-4}\); "\(m_0\) large" means \(m_0\ge m_*\) with a suitable absolute constant \(m_*\).

*Boxes.* Let \(0<\tau_j\le2^{-m_0}\) (\(j\in\Lambda\)), \(v^0\in\mathbb R^\Lambda\), \(B_0=\prod_j[v_j^0-\tau_j,v_j^0+\tau_j]\), and let \(v\) be uniformly distributed in \(B_0\); \(\mathbb P,\mathbb E\) refer to this distribution. For \(n\ge0\) let \(b_{n,j}=\tau_j2^{-i}\), where \(i\ge0\) is the smallest integer with \(\tau_j2^{-i}\le2^{-m_n}\), and

\[ g_{n,j}=\max(1,2^{-m_n}/\tau_j),\qquad g_n(l)=\max_{j\in\operatorname{supp}l}g_{n,j},\qquad p(l)=\max_{j\in\operatorname{supp}l}p_j\quad(l\ne0),\qquad g_n(0)=p(0)=1. \]

We have \(b_{0,j}=\tau_j\) and

\[ b_{n,j}\le2^{-m_n},\qquad b_{n,j}^{-1}\le2\cdot2^{m_n}g_{n,j}, \tag{4.11}\]

(if \(i=0\) then \(b_{n,j}^{-1}=\tau_j^{-1}\le2^{m_n}g_{n,j}\), and if \(i\ge1\) then \(2b_{n,j}>2^{-m_n}\)). Divide \([v_j^0-\tau_j,v_j^0+\tau_j]\) into intervals of length \(2b_{n,j}\); the products of these intervals are the *boxes of generation \(n\)*. Since \(b_{n,j}/b_{n+1,j}\) is a power of \(2\), the boxes of generation \(n+1\) refine those of generation \(n\). For almost every \(v\) let \(B_n(v)\) be the box of generation \(n\) which contains \(v\), and \(c_n(v)\) its centre. Let \(\mathfrak F_n\) be the finite \(\sigma\)-algebra generated by the boxes of generation \(n\); given \(\mathfrak F_n\), \(v\) is uniformly distributed in \(B_n(v)\).

*Quasi-norms of generation \(n\).* For functions on a box \(B_n\) of generation \(n\) we use (4.1) with \(B=B_n\), \(\vartheta=2^{-m_n}\), and denote this norm by \(\|\cdot\|_n\). The quasi-norms of Section 4.1 formed with \(\|\cdot\|_n\) and with the weight \(\mathbf g_n(l)=p(l)g_n(l)\) are denoted by \(|\cdot|_{n,\sigma}\), \([\![\cdot]\!]_{n,\sigma}\). (\(\mathbf g_n(l+l')\le\mathbf g_n(l)\mathbf g_n(l')\), since \(\operatorname{supp}(l+l')\subset\operatorname{supp}l\cup\operatorname{supp}l'\) and all \(p_j,g_{n,j}\ge1\).) If \(B_{n+1}\subset B_n\), then for the restriction to \(B_{n+1}\)

\[ \|f\|_{n+1}\le\|f\|_n,\qquad g_{n+1}\le g_n,\qquad[\![F]\!]_{n+1,\sigma}\le[\![F]\!]_{n,\sigma}. \tag{4.12}\]

Finally, for all \(l\ne0\),

\[ \mathbf g_{n+1}(l)\,\min\{1,\,8\cdot2^{m_n}\chi_{n+1}g_n(l)\}\le8\cdot2^{m_n}\chi_{n+1}\,\mathbf g_n(l). \tag{4.13}\]

*Proof.* Divide by \(p(l)\). Let \(\tau=\min_{\operatorname{supp}l}\tau_j\), so \(g_n(l)=\max(1,2^{-m_n}/\tau)\). If \(\tau\ge2^{-m_{n+1}}\) then \(g_{n+1}(l)=1\) and the inequality is trivial. Otherwise \(g_{n+1}(l)=2^{-m_{n+1}}/\tau=2^{m_n-m_{n+1}}g_n(l)\) and \(2^{-m_{n+1}}\le\chi_{n+1}\). ∎

**Lemma 4.4.** *Let \(B_n\) be a box of generation \(n\), and let \(\omega:B_n\to\mathbb R^\Lambda\) be \(C^1\) with \(\sum_{i\in\Lambda}\sup_{B_n}|\partial_{v_i}(\omega_j-v_j)|\le\frac12\) for every \(j\in\Lambda\).*

*(a) Let \(m_0\) be large, \(B_{n+1}\subset B_n\) a box of generation \(n+1\) with centre \(c\), and \(0<|l|\le K_{n+1}\). Then \(|l\cdot\omega(v)-l\cdot\omega(c)|\le\frac12\chi_{n+1}\) on \(B_{n+1}\). If \(|l\cdot\omega(c)|\ge\chi_{n+1}\), then \(\|(l\cdot\omega)^{-1}\|_{n+1}\le3\chi_{n+1}^{-1}\).*

*(b) If \(v\) is uniformly distributed in \(B_n\), then for all \(l\ne0\) and \(\chi>0\)*

\[ \mathbb P\bigl(|l\cdot\omega(v)|\le\chi\bigr)\le\frac{2\chi}{\min_{j\in\operatorname{supp}l}b_{n,j}}\le4\cdot2^{m_n}g_n(l)\,\chi . \]

*Proof.* (a) \(\sum_i\sup|\partial_i(l\cdot\omega)|\le\frac32|l|\), and \(|v_i-c_i|\le b_{n+1,i}\le2^{-m_{n+1}}\). So the difference is at most \(\frac32K_{n+1}2^{-m_{n+1}}\le\frac1{12}\chi_{n+1}\) for \(m_0\) large. In the second case \(|l\cdot\omega|\ge\frac12\chi_{n+1}\) on \(B_{n+1}\), and \(\|(l\cdot\omega)^{-1}\|_{n+1}\le2\chi_{n+1}^{-1}+2^{-m_{n+1}}\cdot\frac32K_{n+1}\cdot4\chi_{n+1}^{-2}\le3\chi_{n+1}^{-1}\).

(b) Let \(e=(\operatorname{sgn}l_j)_{j}\), \(\operatorname{sgn}0=0\). Along the lines \(w+te\) we have \(\frac d{dt}\,l\cdot\omega=\sum_jl_je_j+\sum_jl_j\sum_ie_i\partial_i(\omega_j-v_j)\ge|l|-\frac12|l|=\frac12|l|\). So the set of \(t\) with \(w+te\in B_n\) and \(|l\cdot\omega(w+te)|\le\chi\) is contained in an interval of length \(4\chi/|l|\). We parametrise \(B_n\) by the points \(w\) of the part of the boundary where the direction \(e\) enters \(B_n\), and by \(t\ge0\): \(dv=|e\cdot\nu(w)|\,dS(w)\,dt\) with the unit normal \(\nu\). This part of the boundary consists of one face orthogonal to the \(j\)-th axis for every \(j\in\operatorname{supp}l\); there \(|e\cdot\nu|=1\), and the area of the face is \(\operatorname{vol}(B_n)/(2b_{n,j})\). Hence the probability is at most \(\frac{4\chi}{|l|}\sum_{j\in\operatorname{supp}l}\frac1{2b_{n,j}}\le\frac{2\chi\,\#\operatorname{supp}l}{|l|\min b_{n,j}}\). Use \(\#\operatorname{supp}l\le|l|\) and (4.11). ∎

### 4.4 The theorem

For families \(A=(A_k)_{k\in\Lambda}\) of functions \(A_k(\theta)=\sum_lA_{k,l}e^{\mathrm il\cdot\theta}\) let

\[ |A|^\circ_\sigma=\sum_lp(l)\,\sup_{k\in\Lambda}\max_{j\in\operatorname{supp}l\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^{s/2}|A_{k,l}|^s\,e^{s\sigma|l|}. \]

**Theorem 2.** *There is an absolute constant \(m_*\) with the following property. Let \(\Lambda\) be finite, \(I_j>0\), \(p_j\ge1\), \(m_0\ge m_*\), \(0<\tau_j\le2^{-m_0}\) \((j\in\Lambda)\), \(v^0\in\mathbb R^\Lambda\), and let \(v\) be uniformly distributed in \(B_0\). Let*

\[ H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(v)I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}(v)=e_j+v_j+\zeta_j(v),\quad e_j\in\mathbb R, \]

*be a real series in \((\theta,y)\) with coefficients in \(C^1(B_0)\), \(R_0\) of degree \(\le1\) in \(y\) and without constant term, \(Q_0\) containing only monomials of degree \(\ge2\) in \(y\), and assume*

* *(H1) \(\sum_{i\in\Lambda}\sup_{B_0}|\partial_{v_i}\zeta_j|\le\frac14\) for all \(j\in\Lambda\);*
* *(H2) \([\![R_0]\!]_{0,1}\le2^{-m_0/2}\);*
* *(H3) \([\![Q_0]\!]_{0,1}\le2^{-0.4m_0}\).*

*Then there is a Borel set \(G\subset B_0\) with \(\mathbb P(G)\ge1-2^{-0.07m_0}\), such that for every \(v\in G\) there are \(\omega=\omega(v)\in\mathbb R^\Lambda\) and real analytic \(A,B:\mathbb T^\Lambda\to\mathbb R^\Lambda\), such that with \(\mathbf K(\theta)=(\theta+A(\theta),B(\theta))\):*

*(a) for every \(\theta\in\mathbb T^\Lambda\) the function \(t\mapsto\mathbf K(\theta+t\omega)\), \(t\in\mathbb R\), is a solution of the equations (4.5) of \(H_0\) at the parameter value \(v\);*

*(b) \(|A|^\circ_{1/2}\le2^{-0.2m_0}\) and \(|B|^\circ_{1/2}\le2^{-0.2m_0}\);*

*(c) \(|\omega_j-\omega_j^{(0)}(v)|\le3\cdot2^{-5m_0}\) for all \(j\in\Lambda\);*

*(d) \(\omega\) is a Borel function of \(v\in G\); if \(l\in\mathbb Z^\Lambda\setminus\{0\}\) and \(n\ge0\) are such that (with the numbers \(m_n\) of Section 4.3) \(|l|\le2^{m_n}\) and \(2^{-m_n}\le\min_{\operatorname{supp}l}\tau_j\), then \(\mathbb P\bigl(v\in G,\ |l\cdot\omega(v)|\le2^{-2m_n}\bigr)\le8\cdot2^{-m_n}\);*

*(e) the one-form \(\alpha_0=\sum_kI_ky_kd\theta_k\) satisfies \(\int_\gamma\mathbf K^*\alpha_0=0\) for every piecewise \(C^1\) closed curve \(\gamma\) in \(\mathbb T^\Lambda\).*

All constants are independent of \(\Lambda,I,p,\tau\) and \(e_j\). In (H2), (H3) the weight is \(\mathbf g_0(l)=\max_{\operatorname{supp}l}p_j\cdot\max_{\operatorname{supp}l}\max(1,2^{-m_0}/\tau_j)\), and the coefficients are measured in \(\|f\|_0=\sup_{B_0}|f|+2^{-m_0}\sum_i\sup_{B_0}|\partial_{v_i}f|\).

### 4.5 Proof of Theorem 2: the inductive construction

Put \(G_{-1}=B_0\). For \(n=0,1,2,\dots\) we construct for every box \(B_n\subset G_{n-1}\) of generation \(n\) a real Hamiltonian

\[ H_n=N_n+R_n+Q_n,\qquad N_n=\sum_j\omega_j^{(n)}(v)I_jy_j\qquad(v\in B_n), \]

with coefficients in \(C^1(B_n)\), \(R_n\) of degree \(\le1\) in \(y\) and without constant term, \(Q_n\) containing only monomials of degree \(\ge2\) in \(y\), and

\[ \omega_j^{(n)}=\omega_j^{(0)}+\sum_{k<n}\eta_j^{(k)},\qquad\eta_j^{(k)}=I_j^{-1}(R_k)_{(0,\mathbf e_j)}, \tag{4.14}\]

\(\mathbf e_j\) the unit vector (\(\eta_j^{(k)}\) is a function on the box \(B_k\supset B_n\)). Put

\[ r_n=[\![R_n]\!]_{n,\sigma_n},\quad q_n=[\![Q_n]\!]_{n,\sigma_n},\quad G_n=\{v\in G_{n-1}:r_n\le2^{-0.4m_n},\ q_n\le2^{-0.4m_n}\}. \]

\(r_n,q_n\) are constant on the boxes of generation \(n\); \(G_n\) is a union of such boxes. For \(n=0\) the Hamiltonian is given and \(G_0=B_0\) by (H2), (H3).

*Frequencies.* Let \(B_n\subset G_{n-1}\) and \(k<n\). By the definition of \([\![R_k]\!]\) (term \(l=0\), \(m=\mathbf e_j\)) \(\|\eta_j^{(k)}\|_k^s\le r_k\), so

\[ \sup_{B_n}|\eta_j^{(k)}|\le r_k^{10}\le2^{-4m_k},\qquad\sum_i\sup_{B_n}|\partial_{v_i}\eta_j^{(k)}|\le2^{m_k}r_k^{10}\le2^{-3m_k}. \tag{4.15}\]

With (H1) it follows that \(\sum_i\sup_{B_n}|\partial_{v_i}(\omega_j^{(n)}-v_j)|\le\frac14+\sum_k2^{-3m_k}\le\frac12\) for all \(j\). So Lemma 4.4 applies to \(\omega^{(n)}\) on \(B_n\).

*Decision.* Let \(B_n\subset G_n\), and let \(B_{n+1}\subset B_n\) be a box of generation \(n+1\) with centre \(c_{n+1}\). By (4.12) the restrictions of \(R_n,Q_n\) to \(v\in B_{n+1}\) satisfy

\[ [\![R_n]\!]_{n+1,\sigma_n}\le r_n,\qquad[\![Q_n]\!]_{n+1,\sigma_n}\le q_n,\qquad r_n,q_n\le2^{-0.4m_n}. \tag{4.16}\]

Let \(\mathcal B=\mathcal B(B_{n+1})\) be the set of all \(l\ne0\) with \(|l|>K_{n+1}\) or \(|l\cdot\omega^{(n)}(c_{n+1})|<\chi_{n+1}\). Decompose \(R_n=Z+X+Y\): \(Z\) consists of the monomials with \(l=0\), \(X\) of those with \(l\in\mathcal B\), \(Y\) of the others. \(Z,X,Y\) are real, because \(\mathcal B=-\mathcal B\). The terms \(X\) are postponed.

*Transformation.* Let \(F=F_n=\sum_{l,m}Y_{l,m}e^{\mathrm il\cdot\theta}y^m/(\mathrm il\cdot\omega^{(n)}(v))\). It is real, and by Lemma 4.4(a)

\[ \sum_j\omega_j^{(n)}\partial_{\theta_j}F=Y,\qquad[\![F]\!]_{n+1,\sigma_n}\le3^s\chi_{n+1}^{-s}r_n\le2^{-0.27m_n}, \tag{4.17}\]

since \(\chi_{n+1}^{-s}=2^{0.099m_{n+1}}\le2^{0.12375m_n+0.1}\) and by (4.10). By (4.10) also \([\![F]\!]_{n+1,\sigma_n}\le c_2\delta_n^2\). So Lemma 4.3 applies with \(\delta=\delta_n\), \(\sigma=\sigma_n-3\delta_n\). Let \(\varphi=\varphi_F^1\). As \(\{N_n,F\}=-\sum_j\omega_j^{(n)}\partial_{\theta_j}F=-Y\), we have \(N_n\circ\varphi=N_n-\int_0^1Y\circ\varphi_F^tdt\) and

\[ H_n\circ\varphi=N_n+Z+X+Q_n+E,\qquad E=\bigl[(R_n+Q_n)\circ\varphi-(R_n+Q_n)\bigr]-\int_0^1(Y\circ\varphi_F^t-Y)\,dt . \]

By (4.8), (4.16), (4.17) and (4.10)

\[ [\![E]\!]_{n+1,\sigma_n-3\delta_n}\le C\delta_n^{-3}\chi_{n+1}^{-s}r_n(2r_n+q_n)\le2^{-0.27m_n}r_n. \tag{4.18}\]

*Rescaling.* For \(0<\rho\le1\) let \((S_\rho f)(\theta,y)=\rho^{-1}f(\theta,\rho y)\); a monomial of degree \(q\) in \(y\) is multiplied by \(\rho^{q-1}\). If \((\theta(t),\rho y(t))\) solves the equations (4.5) of a Hamiltonian \(H\), then \((\theta(t),y(t))\) solves those of \(S_\rho H\), and conversely. We define \(H_{n+1}\) as \(S_{\rho_n}(H_n\circ\varphi)\) without the constant term (a function of \(v\) only). The part \(Z=\sum_j\eta_j^{(n)}I_jy_j\) is added to \(N_n\); this is (4.14) for \(n+1\). Let \(E=E'+E''\), \(E'\) of degree \(\le1\), \(E''\) of degree \(\ge2\) in \(y\). Then \(R_{n+1}=S_{\rho_n}(X+E')\) (without constant term), \(Q_{n+1}=S_{\rho_n}(Q_n+E'')\), and, since \(\sigma_{n+1}\le\sigma_n-3\delta_n\),

\[ r_{n+1}\le\rho_n^{-s}\bigl([\![X]\!]_{n+1,\sigma_{n+1}}+2^{-0.27m_n}r_n\bigr),\qquad q_{n+1}\le\rho_n^s\bigl(q_n+2^{-0.27m_n}r_n\bigr). \tag{4.19}\]

As \(\rho_n^s=2^{-(m_{n+1}-m_n)/2}\) and \(m_{n+1}-m_n\ge m_0/4\), the second inequality gives

\[ q_{n+1}\le2\cdot2^{-0.4m_n-0.5(m_{n+1}-m_n)}=2\cdot2^{-0.1(m_{n+1}-m_n)}2^{-0.4m_{n+1}}\le2^{-0.4m_{n+1}}. \tag{4.20}\]

### 4.6 The postponed terms and the measure of the good set

Write \(X=X_1+X_2\), \(X_2\) the part with \(|l|>K_{n+1}\). Then \([\![X_2]\!]_{n+1,\sigma_{n+1}}\le e^{-s\delta_nK_{n+1}}r_n\le2^{-0.27m_n}r_n\), because \(m_n\le s\delta_nK_{n+1}\) for \(m_0\) large. (Indeed \(m_n\le C2^{10^{-4}m_n}\), so \(m_n/(s\delta_n)=320\cdot2^nm_n\le C2^n2^{10^{-4}m_n}\le2^{m_n/1600}\le K_{n+1}\) by (4.10) with \(a=\frac1{1600}-10^{-4}\). Of all conditions "\(m_0\) large" this is the most restrictive one.) To \(X_1\) belong the \(l\) with \(0<|l|\le K_{n+1}\) and \(|l\cdot\omega^{(n)}(c_{n+1})|<\chi_{n+1}\). For such \(l\), \(|l\cdot\omega^{(n)}(v)|<2\chi_{n+1}\) for all \(v\in B_{n+1}\) by Lemma 4.4(a). Therefore, on a box \(B_n\subset G_n\), Lemma 4.4(b) with \(2\chi_{n+1}\) in place of \(\chi\) gives

\[ \mathbb P\bigl(l\in\mathcal B(B_{n+1}(v))\mid\mathfrak F_n\bigr)\le8\cdot2^{m_n}\chi_{n+1}\,g_n(l)\qquad(0<|l|\le K_{n+1}). \tag{4.21}\]

For \(l\in\mathbb Z^\Lambda\) let \(x_l=\sup_k\sum_{m:(l,m)\ni k}I_k^{-s}W_k(l,m)\|(R_n)_{l,m}\|_n^se^{s\sigma_n|(l,m)|}\), so that \(r_n=\sum_l\mathbf g_n(l)x_l\). The numbers \(x_l\) are \(\mathfrak F_n\)-measurable, and by \(\|\cdot\|_{n+1}\le\|\cdot\|_n\)

\[ [\![X_1]\!]_{n+1,\sigma_n}\le\sum_{0<|l|\le K_{n+1}}\mathbf 1_{\{l\in\mathcal B(B_{n+1}(v))\}}\,\mathbf g_{n+1}(l)\,x_l . \]

We take the conditional expectation term by term, and use (4.21) and (4.13): on \(G_n\)

\[ \mathbb E\bigl([\![X_1]\!]_{n+1,\sigma_n}\mid\mathfrak F_n\bigr)\le\sum_{l\neq0}\mathbf g_{n+1}(l)\min\{1,8\cdot2^{m_n}\chi_{n+1}g_n(l)\}\,x_l\le8\cdot2^{m_n}\chi_{n+1}\,r_n\le8\cdot2^{-0.2375m_n}r_n, \tag{4.22}\]

because \(0.99m_{n+1}\ge1.2375m_n\). (Here it is essential that the supremum over \(k\) stands inside the sum over \(l\).)

Put \(r_{n+1}=0\) outside \(G_n\). By (4.19), (4.22) and \(\rho_n^{-s}=2^{(m_{n+1}-m_n)/2}\le2^{0.125m_n+0.5}\), on \(G_n\)

\[ \mathbb E(r_{n+1}\mid\mathfrak F_n)\le2^{0.125m_n+0.5}\bigl(8\cdot2^{-0.2375m_n}+2\cdot2^{-0.27m_n}\bigr)r_n\le2^{-0.11m_n}r_n . \]

Hence \(\mathbb E(r_{n+1}\mathbf 1_{G_n})\le2^{-0.11m_n}\mathbb E(r_n\mathbf 1_{G_{n-1}})\) for all \(n\ge0\), and by (4.9), (H2)

\[ \mathbb E(r_n\mathbf 1_{G_{n-1}})\le2^{-0.44(m_n-m_0)+0.44n}2^{-0.5m_0}\le2^{-0.43(m_n-m_0)-0.5m_0}=2^{-0.43m_n-0.07m_0} \]

(for \(m_0\ge176\), as \(m_n-m_0\ge nm_0/4\)). By (4.20) \(G_{n-1}\setminus G_n=\{v\in G_{n-1}:r_n>2^{-0.4m_n}\}\) for \(n\ge1\), so by Markov's inequality \(\mathbb P(G_{n-1}\setminus G_n)\le2^{-0.03m_n-0.07m_0}\). Let \(G\) be the intersection of all \(G_n\) without the points on the boundaries of boxes. Then \(\mathbb P(B_0\setminus G)\le2^{-0.07m_0}\sum_{n\ge1}2^{-0.03m_n}\le2^{-0.07m_0}\).

### 4.7 The torus

Let \(v\in G\). We insert the value \(v\) of the parameters everywhere. For families \(w=(w_k)_{k\in\Lambda}\) of series in \((\theta,y)\) with numerical coefficients let \(|w|_\sigma^\circ\) be the quasi-norm of Section 4.1 with \(\mathbf g=p\); it extends the definition in Section 4.4. Since \(\mathbf g_n\ge p\) and \(|f(v)|\le\|f\|_n\), we have \(|w|^\circ_\sigma\le|w|_{n,\sigma}\) for families defined on \(B_n(v)\). Lemma 4.1 holds for \(|\cdot|^\circ\).

*Convergence.* Let \(\Phi_n=\varphi^1_{F_n}=\mathrm{id}+(a^{(n)},b^{(n)})\). By (4.8), (4.17), (4.10)

\[ |(a^{(n)},b^{(n)})|^\circ_{\sigma_n-2\delta_n}\le\tfrac8{\delta_n}2^{-0.27m_n}\le f_n:=2^{-0.25m_n}. \]

Let \(\mathcal D_n(\theta,y)=(\theta,\rho_ny)\), \(\Psi_0=\mathrm{id}\), \(\Psi_{n+1}=\Psi_n\circ\Phi_n\circ\mathcal D_n\). By Lemma 4.2, \(\Phi_n\mathcal D_n(D_{\sigma_{n+1}})\subset\Phi_n(D_{\sigma_{n+1}})\subset D_{\sigma_n}\); so \(\Psi_n\) is defined on \(D_{\sigma_n}\), and by Section 4.5 it maps solutions of the equations of \(H_n\) to solutions of the equations of \(H_0\). Write \(\Psi_n(\theta,y)=(\theta+A^{(n)},P_ny+B^{(n)})\), \(P_n=\prod_{i<n}\rho_i\). Then

\[ A^{(n+1)}=(a^{(n)}+A^{(n)}\circ\Phi_n)\circ\mathcal D_n,\qquad B^{(n+1)}=(P_nb^{(n)}+B^{(n)}\circ\Phi_n)\circ\mathcal D_n . \]

Composition with \(\mathcal D_n\) does not increase \(|\cdot|^\circ_\sigma\). By Lemma 4.1 with \(\delta=\delta_n\), \(\sigma=\sigma_{n+1}\) (note \(c_sf_n\le\frac12s\delta_n\)), \(|A^{(n)}\circ\Phi_n|^\circ_{\sigma_{n+1}}\le(1+Cf_n/\delta_n)|A^{(n)}|^\circ_{\sigma_n}\). As \(\prod_n(1+Cf_n/\delta_n)\le2\) for \(m_0\) large, we obtain by induction

\[ |A^{(n)}|^\circ_{\sigma_n},\ |B^{(n)}|^\circ_{\sigma_n}\le2\sum_{i<n}f_i\le2^{-0.2m_0}. \tag{4.23}\]

Let \(\mathbf K_n(\theta)=\Psi_n(\theta,0)\). As \(\mathcal D_n(\theta,0)=(\theta,0)\), \(A^{(n+1)}(\theta,0)-A^{(n)}(\theta,0)=a^{(n)}(\theta,0)+(A^{(n)}\circ\Phi_n-A^{(n)})(\theta,0)\), and similarly for \(B\). By Lemma 4.1 the \(|\cdot|^\circ_{\sigma_{n+1}}\) of these differences are at most \(f_n+Cf_n/\delta_n\), which is summable. Hence \(\mathbf K_n\to\mathbf K=(\theta+A(\theta),B(\theta))\) uniformly on \(\{|\mathrm{Im}\,\theta_j|\le\frac12\}\), the Fourier coefficients converge, and (b) follows from (4.23) and Fatou's lemma, because \(\sigma_n\ge\frac12\).

*Dynamics.* By (4.15) \(\omega^{(n)}(v)\) converges to some \(\omega\), and

\[ |\omega_j-\omega_j^{(n)}(v)|\le\sum_{k\ge n}r_k^{10}\le2\cdot2^{-4m_n}\qquad(n\ge0). \tag{4.24}\]

Moreover \(|\omega_j-\omega_j^{(0)}(v)|\le r_0^{10}+\sum_{k\ge1}2^{-4m_k}\le2^{-5m_0}+2\cdot2^{-4m_1}\le3\cdot2^{-5m_0}\), which is (c). For real \(\theta\) and \(|y|_\infty\le1\) we have at the parameter \(v\), since \(n^s\le e^{s\sigma n}\) for \(\sigma\ge\frac12\),

\[ |I_j^{-1}\partial_{y_j}R_n|,\ |I_j^{-1}\partial_{\theta_j}R_n|\le r_n^{10},\qquad|I_j^{-1}\partial_{y_j}Q_n|\le q_n^{10}|y|_\infty,\quad|I_j^{-1}\partial_{\theta_j}Q_n|\le q_n^{10}|y|_\infty^2 . \]

Let \(\theta^0\in\mathbb T^\Lambda\), \(T>0\), and let \((\theta_n(t),y_n(t))\) be the solution of the equations of \(H_n\) with initial value \((\theta^0,0)\). As long as \(|y_n|_\infty\le1\) we have \(|\dot y_n|_\infty\le r_n^{10}+|y_n|_\infty^2\) and \(|\dot\theta_n-\omega^{(n)}|_\infty\le r_n^{10}+|y_n|_\infty\). If \(r_n>0\) and \(n\) is so large that \(4T^2r_n^{10}<1\) and \(2Tr_n^{10}<1\), it follows that \(|y_n(t)|_\infty\le2Tr_n^{10}\) for \(|t|\le T\) (as long as this holds, \(|y_n(t)|_\infty\le T(r_n^{10}+4T^2r_n^{20})<2Tr_n^{10}\)); in particular the solution exists on \([-T,T]\). If \(r_n=0\), then \(y_n=0\). So \(y_n(t)\to0\) and \(\theta_n(t)-\theta^0-t\omega^{(n)}\to0\) uniformly on \([-T,T]\). By (4.23) and Cauchy's estimate the maps \(\Psi_n\) are Lipschitz continuous on the set of real \(\theta,y\) with \(|y|_\infty\le1\), with a constant independent of \(n\). Hence \(\Psi_n(\theta_n(t),y_n(t))\to\mathbf K(\theta^0+t\omega)\) uniformly on \([-T,T]\). The left hand sides are solutions of the equations of \(H_0\); so is the limit. This proves (a).

*Divisors.* The map \(v\mapsto\omega(v)\) is Borel measurable on \(G\), because it is the limit of the maps \(v\mapsto\omega^{(n)}(v)\), which are continuous in the interior of each box of generation \(n\). Let \(l,n\) be as in (d). If \(v\in G\) and \(|l\cdot\omega(v)|\le2^{-2m_n}\), then \(|l\cdot\omega^{(n)}(v)|\le2^{-2m_n}+2|l|2^{-4m_n}\le2\cdot2^{-2m_n}\) by (4.24). Since \(G\subset G_n\) and \(g_n(l)=1\), Lemma 4.4(b) on the boxes \(B_n\subset G_n\) shows that the probability is at most \(4\cdot2^{m_n}\cdot2\cdot2^{-2m_n}\). This is (d). (Consequently, for almost every \(v\in G\) every \(l\ne0\) is postponed only finitely often in Section 4.5: by (d) \(l\cdot\omega(v)\ne0\) almost surely, and then \(|l\cdot\omega^{(n)}(v)|>2\chi_{n+1}\) and \(|l|\le K_{n+1}\) for all large \(n\). This remark is not used.)

*Exactness.* Let \(\alpha_0=\sum_kI_ky_kd\theta_k\). The flow \(\varphi^t\) of (4.5) for a Hamiltonian \(F\) which is \(2\pi\)-periodic in all \(\theta_k\) satisfies \((\varphi^t)^*\alpha_0-\alpha_0=dS_t\) with a function \(S_t\) which is \(2\pi\)-periodic in \(\theta\), because the Lie derivative of \(\alpha_0\) along \(X_F\) is \(d(\alpha_0(X_F))+\iota_{X_F}d\alpha_0=d(\alpha_0(X_F))-dF\). (With \(d\alpha_0=\sum_kI_kdy_k\wedge d\theta_k\) and (4.5), \(\iota_{X_F}d\alpha_0=\sum_kI_k(\dot y_kd\theta_k-\dot\theta_kdy_k)=-dF\).) Also \(\mathcal D_n^*\alpha_0=\rho_n\alpha_0\). By induction \(\Psi_n^*\alpha_0=P_n\alpha_0+dS^{(n)}\), \(S^{(n)}\) periodic in \(\theta\). Since \(\alpha_0\) vanishes on \(\{y=0\}\), \(\int_\gamma\mathbf K_n^*\alpha_0=0\) for every piecewise \(C^1\) closed curve \(\gamma\). The maps \(\mathbf K_n\) converge uniformly on a complex neighbourhood of \(\mathbb T^\Lambda\), hence together with their derivatives on \(\mathbb T^\Lambda\); this gives (e). Theorem 2 is proved. ∎

## 5. The truncated systems

Let the assumptions of Theorem 1 hold. \(C\) denotes constants which depend only on \(K,M,c_0,p_{\max}\), in particular not on \(N\), \(\mu\), \(V_1\), \((\kappa_i)\), \((I_j)\); "\(|\mu|\) small" means \(|\mu|\le\mu_0\) with such a constant. We fix \(R=2^{30}\) and \(\varsigma=2^{-12}\).

### 5.1 Verification of the hypotheses of Theorem 2

Let \(N\ge1\), \(\Lambda=\{1,\dots,N\}\) and

\[ H^{(N)}(q,\bar q)=\sum_{j\le N}\lambda_j^{(N)}|q_j|^2+P^{(N)}(q,\bar q). \tag{5.1}\]

By Lemma 2.1(a) the condition (3.5) holds on \(\mathcal V=\mathcal V_N\), and by Lemma 2.2 \(|P^{(N)}|_{3,e^{3M+3}R}\le C|\mu|\). So for \(|\mu|\) small Proposition 3.3 applies: \(H^{(N)}\circ\Xi=\sum_j\lambda_j^{(N)}|q_j|^2+P'\), where (3.6), (3.7) hold with \(\epsilon\le C|\mu|\).

*Action–angle variables.* Put

\[ q_j=I_j^{1/2}(1+\varsigma y_j)^{1/2}e^{-\mathrm i\theta_j},\qquad\bar q_j=I_j^{1/2}(1+\varsigma y_j)^{1/2}e^{\mathrm i\theta_j}. \tag{5.2}\]

The equations \(\mathrm i\dot q_j=\partial_{\bar q_j}\mathcal H\) become \(\dot\theta_j=\partial\mathcal H/\partial(|q_j|^2)=(\varsigma I_j)^{-1}\partial_{y_j}\mathcal H\), \(\dot y_j=-(\varsigma I_j)^{-1}\partial_{\theta_j}\mathcal H\). So they are the equations (4.5) of the Hamiltonian \(\varsigma^{-1}\mathcal H(q(\theta,y))\). Without the constant term this Hamiltonian is, for \(\mathcal H=H^{(N)}\circ\Xi\),

\[ H_0=\sum_j\omega_j^{(0)}I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}=\lambda_j^{(N)}(v)=j^2+v_j+\zeta_j(v), \tag{5.3}\]

where \(R_0\) and \(Q_0\) are the parts of degree \(\le1\) and \(\ge2\) in \(y\) of \(\varsigma^{-1}P'(q(\theta,y))\). By Lemma 2.1(a) (H1) holds, with \(e_j=j^2\).

*Boxes.* Let \(m_0\in\mathbb N\) (to be chosen in (5.7)). If \(\kappa_i\le2^{-m_0}\), put \(\tau_i=\kappa_i\). Otherwise divide \([-\kappa_i,\kappa_i]\) into \(2^{h_i}\) equal intervals, whose half-length \(\tau_i\) satisfies \(2^{-m_0-1}<\tau_i\le2^{-m_0}\). This gives a partition of \(\mathcal V_N\) into boxes \(B_0\) as in Section 4.3. Since \(\kappa_i\ge c_0i^{-K}\),

\[ g_{0,i}=\max(1,2^{-m_0}/\tau_i)\le\max(2,1/c_0)\,i^K\qquad\text{for every }m_0\in\mathbb N . \tag{5.4}\]

Let \(p_j=j\). Then \(\mathbf g_0(l)\le C\max_{i\in\operatorname{supp}l}i^{K+1}\) for \(l\ne0\) and \(\mathbf g_0(0)=1\).

**Lemma 5.1.** *For every \(m_0\in\mathbb N\) and on each of the corresponding boxes \([\![\varsigma^{-1}P'(q(\theta,y))]\!]_{0,1}\le C_2|\mu|^s\), where \(C_2\) depends on \(K,M,c_0,p_{\max}\) only, in particular not on \(m_0\).*

*Proof.* *Step 1: monomials.* For \(\lambda=(\alpha,\beta)\) we have \(q^\lambda=\prod_jI_j^{d_j/2}(1+\varsigma y_j)^{d_j/2}\,e^{\mathrm il(\lambda)\cdot\theta}\) with \(l(\lambda)=\beta-\alpha\). It is a sum of monomials with \(l=l(\lambda)\), \(\operatorname{supp}(l,m)\subset\operatorname{supp}\lambda\), \(|l|\le|\lambda|\). Let \(\Gamma(f)=\sum_m|f_m|^s(\varsigma e)^{sm}\) for a power series \(f=\sum f_mz^m\); \(\Gamma\) is submultiplicative, and \(\Gamma((1+z)^{1/2})\le\sum_m(\varsigma e)^{sm}\le2\), because \((\varsigma e)^s=2^{-1.2}e^{0.1}<\frac12\). So the sum over \(m\) of the \(s\)-th powers of the moduli of the coefficients of \(\prod_j(1+\varsigma y_j)^{d_j/2}\), multiplied by \(e^{s|m|}\), is at most \(2^{|\lambda|}\). Let \(k\in\operatorname{supp}\lambda\). For all \(j\in\operatorname{supp}\lambda\) we have \(I_k/I_j\le2(j/k)^M\le2(n_1(\lambda)/k)^M\); hence \(W_k(l,m)\le2(n_1(\lambda)/k)^{Ms/2}\). Further \(I_k^{-s}\le2k^{Ms}\), \(\prod_jI_j^{sd_j/2}\le\Pi(\lambda)^{-Ms/2}\), and \(\|\cdot\|_0\le\|\cdot\|_*\). Therefore

\[ [\![\varsigma^{-1}P'(q(\theta,y))]\!]_{0,1}\le C\sum_l\mathbf g_0(l)\sup_k\sum_{\lambda:\,l(\lambda)=l,\,\operatorname{supp}\lambda\ni k}(2e^s)^{|\lambda|}\Bigl(\frac k{n_1(\lambda)}\Bigr)^{Ms/2}t_\lambda^s,\qquad t_\lambda=\|P'_\lambda\|_*\,\mathcal E(\lambda)^{M/2}, \tag{5.5}\]

since \(k^{M}(n_1/k)^{M/2}\Pi^{-M/2}=(k/n_1)^{M/2}\,n_1^M\Pi^{-M/2}=(k/n_1)^{M/2}\mathcal E^{M/2}\).

*Step 2: bounds for \(t_\lambda\).* The term with \(k=n_1(\lambda)\) in the three norms in (3.6) gives

\[ t_\lambda\le C|\mu|R^{-|\lambda|},\qquad t_\lambda\le C|\mu|R^{-|\lambda|}\,\mathcal E(\lambda)^{(M-3)/2},\qquad t_\lambda\le C|\mu|R^{-|\lambda|}\,n_1(\lambda)^{-p_0}\ \text{ if }\lambda\text{ is nondiagonal}. \tag{5.6}\]

(For the second one: \(n_1^3\|P'_\lambda\|_*\Pi^{-3/2}=\|P_\lambda'\|_*\mathcal E^{3/2}\).)

*Step 3: nondiagonal monomials.* Let \(x=40/(M-3)\in(0,1)\). Taking the geometric mean of the last two bounds in (5.6) with the weights \(x\) and \(1-x\), and using \(\frac{sx(M-3)}2=2\) and \(sp_0(1-x)=\frac{M-43}{80}\), we get

\[ t_\lambda^s\le C|\mu|^sR^{-s|\lambda|}\,n_1(\lambda)^{-(M-43)/80}\,\mathcal E(\lambda)^2=C|\mu|^sR^{-s|\lambda|}\,n_1(\lambda)^{4-(M-43)/80}\,\Pi(\lambda)^{-2}. \]

Since \(\mathbf g_0(l(\lambda))\le Cn_1(\lambda)^{K+1}\) and \(\frac{M-43}{80}\ge K+5\) by \(M\ge100(K+5)\), the nondiagonal monomials contribute to (5.5) at most

\[ C|\mu|^s\sum_\lambda(2e^sR^{-s})^{|\lambda|}\Pi(\lambda)^{-2}\le C|\mu|^s\prod_{j\ge1}(1-\tfrac12j^{-2})^{-2}\le C|\mu|^s, \]

because \(2e^sR^{-s}=2e^{0.1}/8<\frac12\).

*Step 4: diagonal monomials.* Let \(\lambda=(\mathbf e_a,\mathbf e_a)+\varkappa\) with \(a=n_1(\lambda)\). Then \(l(\lambda)=l(\varkappa)\) does not depend on \(a\), \(\mathcal E(\lambda)=1/\Pi(\varkappa)\), \(\mathbf g_0(l(\varkappa))\le C\Pi(\varkappa)^{K+1}\), and by the second bound in (5.6) \(t_\lambda^s\le C|\mu|^sR^{-s|\lambda|}\Pi(\varkappa)^{-s(M-3)/2}\). Let \(k\in\operatorname{supp}\lambda\). Either \(a=k\), or \(k\in\operatorname{supp}\varkappa\) and \(a>k\); in the second case \(\sum_{a>k}(k/a)^{Ms/2}\le k\le\Pi(\varkappa)\), since \(Ms/2\ge2\). So the diagonal monomials contribute to (5.5) at most

\[ C|\mu|^s\sum_\varkappa(2e^sR^{-s})^{|\varkappa|}\,\Pi(\varkappa)^{K+1-s(M-3)/2}\,(1+\Pi(\varkappa))\le C|\mu|^s\sum_\varkappa2^{-|\varkappa|}\Pi(\varkappa)^{-2}\le C|\mu|^s, \]

because \(s(M-3)/2\ge K+4\). (Here the order "\(\sum_l\sup_k\)" in the quasi-norm is essential: the supremum over \(k\) must not be replaced by a sum.) ∎

*Choice of \(m_0\).* Let \(m_0\) be the largest integer with \(C_2|\mu|^s\le2^{-m_0/2}\). For \(|\mu|\) small we have \(m_0\ge m_*\), (H2) and (H3) hold on every box \(B_0\), and

\[ 2^{-m_0}\le C|\mu|^{1/5}. \tag{5.7}\]

\(m_0\) and the numbers \(\tau_i\) do not depend on \(N\).

### 5.2 Tori of the truncated systems

We apply Theorem 2 to \(H_0\) on each of the boxes \(B_0\). Let \(\mathcal G'_N\subset\mathcal V_N\) be the union of the sets \(G\); its probability (with respect to the uniform distribution on \(\mathcal V_N\)) is at least \(1-2^{-0.07m_0}\ge1-C|\mu|^{0.014}\).

*Rational independence.* Let \(l^{(1)},l^{(2)},\dots\) be an enumeration of all finitely supported \(l\in\mathbb Z^{\mathbb N}\setminus\{0\}\). For each \(i\) choose \(n_i\) with \(|l^{(i)}|\le2^{m_{n_i}}\), \(2^{-m_{n_i}}\le\min\{\tau_j:j\in\operatorname{supp}l^{(i)}\}\) and \(8\cdot2^{-m_{n_i}}\le2^{-i}|\mu|\), and put \(\gamma_i=2^{-2m_{n_i}}>0\). These numbers do not depend on \(N\). Let \(\mathcal G_N\) be the set of all \(v\in\mathcal G'_N\) with

\[ |l^{(i)}\cdot\omega(v)|>\gamma_i\qquad\text{for all }i\text{ with }\operatorname{supp}l^{(i)}\subset\{1,\dots,N\}. \tag{5.8}\]

By Theorem 2(d) \(\mathbb P(\mathcal V_N\setminus\mathcal G_N)\le C|\mu|^{0.014}+|\mu|\le C|\mu|^{0.014}\).

*The torus.* Let \(v\in\mathcal G_N\) and let \(\omega^{(N)}=\omega(v)\), \(A,B\) be as in Theorem 2. Define \(\mathbf q'=\mathbf q'^{(N)}\) and \(\mathbf q=\mathbf q^{(N)}:\mathbb T^N\to\mathbb C^N\) by

\[ \mathbf q'_j(\theta)=I_j^{1/2}\bigl(1+\varsigma B_j(\theta)\bigr)^{1/2}e^{-\mathrm i(\theta_j+A_j(\theta))}=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta)),\qquad\mathbf q=\Xi(\mathbf q'), \tag{5.9}\]

where \(\Xi(\mathbf q')\) means the \(q\)-components of \(\Xi\) at \((\mathbf q',\overline{\mathbf q'})\). For functions \(f(\theta)=\sum_lf_le^{\mathrm il\cdot\theta}\) let

\[ |f|_{\mathfrak w}=\sum_l\mathfrak w(l)|f_l|,\quad\mathfrak w(l)=e^{|l|/2}\max_{j\in\operatorname{supp}l}j,\ \mathfrak w(0)=1;\qquad|f|_{[j]}=\sum_{l:\,l_j\ne0}|f_l| . \]

\(\mathfrak w\) is submultiplicative, so \(|fh|_{\mathfrak w}\le|f|_{\mathfrak w}|h|_{\mathfrak w}\).

**Proposition 5.2.** *For \(|\mu|\) small and \(v\in\mathcal G_N\) the following holds, with \(C\) independent of \(N\).*

*(a) For every \(\theta\in\mathbb T^N\) the function \(t\mapsto\mathbf q(\theta+t\omega^{(N)})\) is a solution of \(\mathrm i\dot q_j=\partial_{\bar q_j}H^{(N)}\), \(j\le N\). \(|\omega_j^{(N)}-\lambda_j^{(N)}|\le C|\mu|\) for all \(j\le N\), and (5.8) holds.*

*(b) \(|\mathbf q'_j|_{\mathfrak w}\le4j^{1-M/2}\), \(|\mathbf q_j-\mathbf q_j'|_{\mathfrak w}\le C|\mu|j^{-3/2}\) and \(|\mathbf q_j|_{\mathfrak w}\le Cj^{-3/2}\) for all \(j\le N\).*

*(c) \(|\mathbf q_j(\theta)|\le Cj^{-7/2}\) for all \(j\le N\) and \(\theta\in\mathbb T^N\).*

*(d) Let \(\mathbf q_{j,l}\) be the Fourier coefficients of \(\mathbf q_j\). For all \(j\le N\)*

\[ \bigl|\mathbf q_{j,-\mathbf e_j}-I_j^{1/2}\bigr|+\sum_{l\ne-\mathbf e_j,\,l_j\ne0}|\mathbf q_{j,l}|\le C|\mu|^{2/5}I_j^{1/2}. \]

*(e) \(-\frac1{2\pi}\int_0^{2\pi}\mathrm{Im}\sum_{k\le N}\overline{\mathbf q_k}\,\partial_{\theta_j}\mathbf q_k\,d\theta_j=I_j\) for all \(j\le N\) and all values of the other angles.*

*Proof.* *Bounds for \(g_j\).* The quasi-norm \(|\cdot|^\circ\) satisfies (4.3). From \(|A|^\circ_{1/2},|B|^\circ_{1/2}\le2^{-0.2m_0}\) and the power series of the exponential function and of \((1+\varsigma z)^{1/2}\) we get \(|g|^\circ_{1/2}\le C2^{-0.2m_0}\). Raising this to the power \(1/s=10\) and using (5.7) we obtain

\[ \sum_l\mathfrak w(l)\sup_{k\le N}\max_{j\in\operatorname{supp}l\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}|g_{k,l}|\le C2^{-2m_0}\le C|\mu|^{2/5}. \tag{5.10}\]

In particular \(|g_j|_{\mathfrak w}\le C|\mu|^{2/5}\le\frac1{10}\). Since \(|e^{-\mathrm i\theta_j}|_{\mathfrak w}=e^{1/2}j\), we get \(|\mathbf q_j'|_{\mathfrak w}\le4jI_j^{1/2}\le4j^{1-M/2}\). As \(4j^{1-M/2}\le4j^{-3/2}\) and \(R\ge4\), (3.7) gives

\[ |\mathbf q_j-\mathbf q'_j|_{\mathfrak w}=|\xi_j(\mathbf q',\overline{\mathbf q'})|_{\mathfrak w}\le\sum_\lambda\|\xi_{j,\lambda}\|_*\prod_i(4i^{-3/2})^{d_i(\lambda)}\le\|\xi_j\|_{3,R}^{\mathrm{maj}}\le C|\mu|j^{-3/2}. \]

This is (b).

(a) By Theorem 2(a) \(\mathbf q'(\theta+t\omega^{(N)})\) is a solution of the equations of \(H^{(N)}\circ\Xi\) (note \(|B_j|\le1\), so (5.2) is a real analytic change of variables near the torus), and \(\Xi\) is symplectic. The frequencies are estimated by Theorem 2(c) and (5.7): \(3\cdot2^{-5m_0}\le C|\mu|\).

(c) Let \(\dot f=\sum_l\mathrm i(l\cdot\omega^{(N)})f_le^{\mathrm il\cdot\theta}\) denote the derivative along the flow. By (a), \(|\mathbf q'_i|\le2i^{-M/2}\) and (3.2), (3.6), \(|\dot{\mathbf q}'_i|=|\lambda_i^{(N)}\mathbf q'_i+\partial_{\bar q_i}P'(\mathbf q')|\le4i^{2-M/2}+C|\mu|i^{-M/2}\le Ci^{-3/2}\). Hence

\[ |\dot{\mathbf q}_j|\le|\dot{\mathbf q}_j'|+\sum_\lambda\|\xi_{j,\lambda}\|_*\sum_id_i(\lambda)\,Ci^{-3/2}\,(2i^{-3/2})^{-1}\prod_k(2k^{-3/2})^{d_k(\lambda)}\le Cj^{-3/2}+C\|\xi_j\|^{\mathrm{maj}}_{3,4}\le Cj^{-3/2} \]

(\(|\lambda|2^{|\lambda|}\le4^{|\lambda|}\)). By (b) \(|\mathbf q_k|\le Ck^{-3/2}\) for all \(k\), so by (3.2) and Lemma 2.2 \(|\partial_{\bar q_j}P^{(N)}(\mathbf q)|\le C|\mu|j^{-3/2}\). The equation \(\lambda_j^{(N)}\mathbf q_j=\mathrm i\dot{\mathbf q}_j-\partial_{\bar q_j}P^{(N)}(\mathbf q)\) and \(\lambda_j^{(N)}\ge\frac12j^2\) give (c).

(d) Let \(j\) be fixed. If \(l_j\ne0\), then (5.10) gives \(\sum_{l:l_j\ne0}(I_k/I_j)^{1/2}|g_{k,l}|\le C|\mu|^{2/5}\). Hence \(|g_k|_{[j]}\le C|\mu|^{2/5}\min\{1,(I_j/I_k)^{1/2}\}\), and so \(|\mathbf q'_k|_{[j]}\le2\min\{I_k^{1/2},I_j^{1/2}\}\) for all \(k\). For \(k=j\) it follows also that the left hand side of (d), with \(\mathbf q'\) in place of \(\mathbf q\), is at most \(CI_j^{1/2}|\mu|^{2/5}\); here we use \(\mathbf q'_{j,l}=I_j^{1/2}(\delta_{l,-\mathbf e_j}+g_{j,l+\mathbf e_j})\). So it suffices to show

\[ |\xi_j(\mathbf q',\overline{\mathbf q'})|_{[j]}\le C|\mu|I_j^{1/2}. \tag{5.11}\]

With \(|f|_1=\sum_l|f_l|\) we have \(|fh|_{[j]}\le|f|_{[j]}|h|_1+|f|_1|h|_{[j]}\) and \(|\mathbf q'_k|_1\le2I_k^{1/2}\le2k^{-M/2}\). Therefore a monomial \(\mathbf q'^\lambda\) satisfies

\[ |\mathbf q'^\lambda|_{[j]}\le|\lambda|2^{|\lambda|}\max_{i\in\operatorname{supp}\lambda}\min\{1,(I_j/I_i)^{1/2}\}\prod_kI_k^{d_k/2}. \]

If \(n_1(\lambda)\ge j\), then \(\prod_kI_k^{d_k/2}\le\Pi(\lambda)^{-M/2}\le\Pi(\lambda)^{-3/2}j^{-(M-3)/2}\). If \(n_1(\lambda)<j\), then we use \((I_j/I_i)^{1/2}\), omit the factor \(I_i^{1/2}\) from the product, and get for the maximum times the product the bound \(I_j^{1/2}\,i^{3/2}\,\Pi(\lambda)^{-3/2}\le I_j^{1/2}j^{3/2}\Pi(\lambda)^{-3/2}\). As \(j^{-(M-3)/2}\le2I_j^{1/2}j^{3/2}\), in both cases \(|\mathbf q'^\lambda|_{[j]}\le2\cdot4^{|\lambda|}I_j^{1/2}j^{3/2}\Pi(\lambda)^{-3/2}\). Multiplying by \(\|\xi_{j,\lambda}\|_*\) and summing over \(\lambda\) we get \(|\xi_j(\mathbf q')|_{[j]}\le2I_j^{1/2}j^{3/2}\|\xi_j\|_{3,4}^{\mathrm{maj}}\), and (3.7) gives (5.11).

(e) Let \(\alpha'=-\mathrm{Im}\sum_k\bar q_kdq_k\) on \(\mathbb C^N\). Then \(d\alpha'=-\mathrm i\sum_kdq_k\wedge d\bar q_k\), and in the coordinates (5.2) \(\alpha'=\sum_k|q_k|^2d\theta_k=\varsigma\alpha_0+\sum_kI_kd\theta_k\). Since \(\Xi\) preserves \(d\alpha'\), the form \(\Xi^*\alpha'-\alpha'\) is closed, hence exact, on the real points of the polydisc \(\mathbb D_{3,R}\), which form a contractible set. So for the closed curve \(\gamma_j\) in \(\mathbb T^N\), on which \(\theta_j\) runs from \(0\) to \(2\pi\) and the other angles are constant,

\[ \int_{\gamma_j}\mathbf q^*\alpha'=\int_{\gamma_j}\mathbf q'^*\alpha'=\varsigma\int_{\gamma_j}\mathbf K^*\alpha_0+\sum_kI_k\int_{\gamma_j}d(\theta_k+A_k)=2\pi I_j \]

by Theorem 2(e). ∎

## 6. Proof of Theorem 1

### 6.1 The set of good potentials and the limit \(N\to\infty\)

\((v_1,\dots,v_N)\) is uniformly distributed in \(\mathcal V_N\). Let \(\mathcal G\) be the set of all \(v=(v_i)_{i\ge1}\in\mathcal V\) with \((v_1,\dots,v_N)\in\mathcal G_N\) for infinitely many \(N\). It is a Borel set, and

\[ \mathbb P(\mathcal G)\ge\limsup_{N\to\infty}\mathbb P(\mathcal G_N)\ge1-C|\mu|^{0.014}\ge1-C|\mu|^{1/100}. \]

Let \(v\in\mathcal G\) be fixed, \(V=V_v\), \(\lambda_j=\lambda_j(V)\), \(\psi_j=\psi_j(V)\) with \(\langle\varphi_j,\psi_j\rangle>0\). For infinitely many \(N\) we have the maps \(\mathbf q^{(N)}\) and the frequencies \(\omega^{(N)}\) of Proposition 5.2; we extend them to \(\mathbb T^{\mathbb N}\) by \(\mathbf q^{(N)}(\theta)=\mathbf q^{(N)}(\theta_1,\dots,\theta_N)\), \(\omega_j^{(N)}=0\) for \(j>N\), \(\mathbf q_j^{(N)}=0\) for \(j>N\). Since \(V^{(N)}\to V\) uniformly on \([0,\pi]\) and the eigenvalues are simple, \(\lambda_j^{(N)}\to\lambda_j\), and \(\psi_j^{(N)}\to\psi_j\) uniformly on \([0,\pi]\), for every \(j\). By Lemma 2.1(b) (and its proof, which holds for \(V\) as well)

\[ \|\psi_j^{(N)}\|_\infty\le C,\qquad\|\psi_j\|_\infty\le C\qquad(j,N\ge1). \tag{6.1}\]

*Convergence.* Let \(\mathfrak w\) be the weight of Section 5.2, now for finitely supported \(l\in\mathbb Z^{\mathbb N}\). For given \(X\) there are only finitely many \(l\) with \(\mathfrak w(l)\le X\), because then \(|l|\le2\log X\) and \(\operatorname{supp}l\subset[1,X]\) (if \(l\neq0\)). By Proposition 5.2(b) \(\sum_l\mathfrak w(l)|\mathbf q^{(N)}_{j,l}|\le Cj^{-3/2}\). By a diagonal argument we may pass to a subsequence of the \(N\) such that \(\mathbf q_{j,l}^{(N)}\to\mathbf q_{j,l}\) and \(\omega_j^{(N)}\to\omega_j\) for all \(j\) and \(l\) (\(|\omega_j^{(N)}-\lambda_j^{(N)}|\le C|\mu|\)). Then \(\sum_l\mathfrak w(l)|\mathbf q_{j,l}|\le Cj^{-3/2}\), and

\[ \sum_l(1+|l|)\,|\mathbf q_{j,l}^{(N)}-\mathbf q_{j,l}|\longrightarrow0\qquad(j\ge1). \tag{6.2}\]

Indeed \(1+|l|\le2e^{|l|/4}\le2\mathfrak w(l)^{1/2}\), so the part of the sum with \(\mathfrak w(l)>X\) is at most \(CX^{-1/2}\) for all \(N\), and the other part has finitely many terms.

Put \(\mathbf q_j(\theta)=\sum_l\mathbf q_{j,l}e^{\mathrm il\cdot\theta}\). This is a continuous function on \(\mathbb T^{\mathbb N}\) with the product topology, \(\mathbf q_j^{(N)}\to\mathbf q_j\) uniformly on \(\mathbb T^{\mathbb N}\), and by Proposition 5.2(c), (d)

\[ |\mathbf q_j(\theta)|\le Cj^{-7/2},\qquad\bigl|\mathbf q_{j,-\mathbf e_j}-I_j^{1/2}\bigr|+\sum_{l\ne-\mathbf e_j,\,l_j\ne0}|\mathbf q_{j,l}|\le C|\mu|^{2/5}I_j^{1/2}. \tag{6.3}\]

We define \(\mathcal K(\theta)=\sum_{j\ge1}\mathbf q_j(\theta)\psi_j\). By (6.3) \(\sum_j\lambda_j^2|\mathbf q_j(\theta)|^2\) converges uniformly in \(\theta\); so \(\mathcal K\) is a continuous map from \(\mathbb T^{\mathbb N}\) into the domain \(H^2\cap H_0^1\) of \(L=-\partial_x^2+V\). By (6.1), (6.3) and Proposition 5.2(c)

\[ u^{(N)}(\theta,x):=\sum_{j\le N}\mathbf q_j^{(N)}(\theta)\psi_j^{(N)}(x)\longrightarrow\mathcal K(\theta)(x)\quad\text{uniformly on }\mathbb T^{\mathbb N}\times[0,\pi]. \tag{6.4}\]

### 6.2 The solutions

For \(j\le N\) we have \(\partial_{\bar q_j}P^{(N)}(\mathbf q^{(N)})=\mu\langle\psi^{(N)}_j,g'(|u^{(N)}|^2)u^{(N)}\rangle\), and by (6.4) this converges to \(\mu\langle\psi_j,g'(|\mathcal K|^2)\mathcal K\rangle\) uniformly on \(\mathbb T^{\mathbb N}\). By Proposition 5.2(a), for \(\theta\in\mathbb T^{\mathbb N}\) and \(t\in\mathbb R\),

\[ \mathrm i\,\mathbf q_j^{(N)}(\theta+t\omega^{(N)})-\mathrm i\,\mathbf q_j^{(N)}(\theta)=\int_0^t\bigl[\lambda_j^{(N)}\mathbf q_j^{(N)}+\mu\langle\psi^{(N)}_j,g'(|u^{(N)}|^2)u^{(N)}\rangle\bigr](\theta+t'\omega^{(N)})\,dt' . \]

The functions of \(\theta\) which occur here converge uniformly to continuous functions on \(\mathbb T^{\mathbb N}\), and \(\theta+t'\omega^{(N)}\to\theta+t'\omega\) in \(\mathbb T^{\mathbb N}\). So we can pass to the limit. With \(u(t)=\mathcal K(\theta+t\omega)\) and \(f(t)=Lu(t)+\mu g'(|u(t)|^2)u(t)\), a continuous function with values in \(L^2(0,\pi)\), the result is

\[ \mathrm i\langle\psi_j,u(t)-u(0)\rangle=\int_0^t\langle\psi_j,f(t')\rangle\,dt'\qquad(j\ge1), \]

that is, \(\mathrm i(u(t)-u(0))=\int_0^tf(t')dt'\) in \(L^2\). Hence \(u\in C^1(\mathbb R;L^2)\cap C(\mathbb R;H^2\cap H_0^1)\) is a solution of (1.2). This is (i).

(ii) follows from Proposition 5.2(a). Moreover \(|l^{(i)}\cdot\omega|\ge\gamma_i>0\) for all \(i\) by (5.8); so \(\omega\) is rationally independent.

### 6.3 Actions, amplitudes, injectivity

(iii) By (6.2) \(\mathbf q_k\) has a continuous partial derivative \(\partial_{\theta_j}\mathbf q_k\), \(\partial_{\theta_j}\mathbf q_k^{(N)}\to\partial_{\theta_j}\mathbf q_k\) uniformly, and \(|\partial_{\theta_j}\mathbf q_k^{(N)}|,|\partial_{\theta_j}\mathbf q_k|\le Ck^{-3/2}\). So \(\partial_{\theta_j}\mathcal K=\sum_k(\partial_{\theta_j}\mathbf q_k)\psi_k\) exists and is continuous with values in \(L^2(0,\pi)\), and \(\langle\mathcal K,\partial_{\theta_j}\mathcal K\rangle=\sum_k\overline{\mathbf q_k}\partial_{\theta_j}\mathbf q_k\) is the uniform limit of the corresponding sums for \(\mathbf q^{(N)}\), since the \(k\)-th term is bounded by \(Ck^{-5}\) for all \(N\). Proposition 5.2(e) gives (iii).

(iv) \(\langle\psi_j,\mathcal K\rangle=\mathbf q_j\); so the first assertion is (6.3). By (5.9), (5.10) and Proposition 5.2(b) \(|\mathbf q_j^{(N)}-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{2/5}I_j^{1/2}+C|\mu|j^{-3/2}\le C|\mu|^{2/5}j^{-3/2}\). With (6.1) the second assertion follows. (v) follows from (6.3), since \(\sup_\theta|\mathbf q_j(\theta)|\ge|\mathbf q_{j,-\mathbf e_j}|\).

*Normal form coordinates* (assertion (vi)) are treated in Section 6.4.

*Injectivity.* Let \(\mathcal K(\theta)=\mathcal K(\theta')\). The solutions \(\mathcal K(\theta+t\omega)\) and \(\mathcal K(\theta'+t\omega)\) of (1.2) have the same initial value and are bounded functions of \((t,x)\); by Gronwall's lemma in \(L^2\) they coincide. As \(\omega\) is rationally independent, \(\{t\omega:t\in\mathbb R\}\) is dense in \(\mathbb T^{\mathbb N}\) (Kronecker), so \(\mathcal K(\cdot+\theta)=\mathcal K(\cdot+\theta')\) on \(\mathbb T^{\mathbb N}\) by continuity. Comparing the Fourier coefficients of \(\langle\psi_j,\mathcal K\rangle\) at \(l=-\mathbf e_j\), which do not vanish by (6.3), we get \(e^{-\mathrm i\theta_j}=e^{-\mathrm i\theta_j'}\) for all \(j\), i.e. \(\theta=\theta'\). As \(\mathbb T^{\mathbb N}\) is compact, \(\mathcal K\) is a homeomorphism onto its image.

### 6.4 The normal form coordinates in the limit

In this subsection \(v\in\mathcal V\) is an arbitrary fixed point, and \(\Xi^{(N)}=\mathrm{id}+\xi^{(N)}\) is the map of Proposition 3.3 for the \(N\)-th system (5.1) at \((v_1,\dots,v_N)\), \(\xi_j^{(N)}=\sum_\lambda\xi^{(N)}_{j,\lambda}q^\lambda\); coefficients with \(\operatorname{supp}\lambda\not\subset\{1,\dots,N\}\) or \(j>N\) are defined to be \(0\). \(\Xi^{(N)}\) does not depend on the actions \(I_j\).

**Lemma 6.1.** *For all \(j\) and \(\lambda\) the limit \(\xi_{j,\lambda}=\lim_{N\to\infty}\xi_{j,\lambda}^{(N)}\) exists. Let \(\xi_j=\sum_\lambda\xi_{j,\lambda}q^\lambda\) and \(\mathfrak B_r=\{q\in\mathbb C^{\mathbb N}:|q_j|\le rj^{-3/2}\}\). Then \(\Xi=\mathrm{id}+\xi\) is defined on \(\mathfrak B_{R}\), \(|\xi_j|\le C|\mu|j^{-3/2}\) there, and \(\Xi\) is injective on \(\mathfrak B_R\).*

*Proof.* First, \(P_\lambda^{(N)}\) and \(\lambda_j^{(N)}\) converge for \(N\to\infty\), because \(\psi_j^{(N)}\to\psi_j\) uniformly. We go through the construction of Section 3.3 in its order: sweep by sweep, and in each sweep step by step, where now all steps \(j=0,1,2,\dots\) are considered for all \(N\) (those with \(N_j>N\) are trivial). Suppose that before a certain step all coefficients \(P^{(j)}_\lambda\) converge for \(N\to\infty\). Then the coefficients of \(F_j\) converge. \(F_j\) contains only the modes \(1,\dots,N_{j+1}\); hence a given coefficient of \(\operatorname{ad}_{F_j}^nG\) is, for every \(n\), a sum of a number of products of coefficients of \(F_j\) and \(G\) which is finite and independent of \(N\), and it converges if the coefficients of \(G\) do. By the proof of Lemma 3.1(b) the series over \(n\) in (3.8) converges uniformly in \(N\). So the coefficients of \(\Delta_j\) and \(P^{(j+1)}\) converge. By (3.9) for the class \(3\), \(\sum_{i\ge J}|\Delta_{i,\nu}|\) tends to \(0\) for \(J\to\infty\) uniformly in \(N\), for every fixed \(\nu\); so the coefficients of \(P^{(\infty)}\) converge, and the next sweep can start. The same holds for the maps. We number the steps by \((\sigma,i)\), \(\sigma\) the number of the sweep and \(i=0,1,2,\dots\) the number of the shell, including the trivial steps, and take the radii \(\varrho_{\sigma,i}=e^2R\exp(-\sum\tilde\delta_{\sigma',i'})\), \(\tilde\delta_{\sigma,i}=2^{-i-2}/(3M)\), the sum over all \((\sigma',i')\le(\sigma,i)\) in lexicographic order. These radii do not depend on \(N\) and are \(\ge eR\) (the number of sweeps is smaller than \(3M\)). For every \((\sigma,i)\) the coefficients of \(\xi_j^{(\sigma,i)}\) converge for \(N\to\infty\), by the argument used for \(\Delta_j\). By the estimates at the end of the proof of Proposition 3.3 \(\|\xi_j^{(\sigma,i)}-\xi_j^{(\sigma,i-1)}\|^{\rm maj}_{3,\varrho_{\sigma,i}}\le C|\mu|2^iN_i^{-1}j^{-3/2}\) uniformly in \(N\). So the limits \(i\to\infty\) and \(N\to\infty\) can be interchanged, the coefficients at the end of the sweep converge, and the next sweep can start.

By (3.7) and Fatou's lemma \(\sum_\lambda|\xi_{j,\lambda}|(eR)^{|\lambda|}\Pi(\lambda)^{-3/2}\le C|\mu|j^{-3/2}\) ((3.7) was proved with \(eR\) in place of \(R\)). This gives the bound for \(\xi_j\), and also \(\sup_jj^{3/2}|\xi_j(q)-\xi_j(q')|\le C|\mu|\sup_jj^{3/2}|q_j-q_j'|\) on \(\mathfrak B_R\). For \(C|\mu|<1\) the map \(\Xi\) is injective. ∎

Now let \(v\in\mathcal G\). By (5.10) we may assume, after passing to a further subsequence, that also the functions \(\mathbf q'^{(N)}_j\) converge, uniformly on \(\mathbb T^{\mathbb N}\), to functions \(\mathbf q'_j=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))\) with \(|g_j|\le C|\mu|^{2/5}\); in particular

\[ \bigl||\mathbf q_j'(\theta)|^2/I_j-1\bigr|\le C|\mu|^{2/5}\qquad(j\ge1,\ \theta\in\mathbb T^{\mathbb N}). \]

We have \(|\mathbf q'^{(N)}_i|\le2i^{-M/2}\). Hence the terms with \(|\lambda|>X\) or \(n_1(\lambda)>X\) contribute to \(\xi^{(N)}_j(\mathbf q'^{(N)},\overline{\mathbf q'^{(N)}})\) at most \((2^{-X}+X^{-(M-3)/2})\|\xi_j^{(N)}\|_{3,4}^{\mathrm{maj}}\), for all \(N\). The number of the other terms is finite. So we may pass to the limit in \(\mathbf q^{(N)}=\Xi^{(N)}(\mathbf q'^{(N)})\) and obtain \(\mathbf q=\Xi(\mathbf q')\). This is (vi). Theorem 1 is proved. ∎

## 7. Proofs of the corollaries

*Scaling.* Let \(0<A\le1\). If \(w\) is a solution of (1.2) with \(\mu=A\) and with \(\tilde g(s)=\sum_pA^{p-2}g_ps^p\) in place of \(g\), then \(u=A^{1/2}w\) is a solution of (1.2) with \(\mu=1\), because \(g'(A|w|^2)=A\,\tilde g'(|w|^2)\). The coefficients of \(\tilde g\) are bounded by \(1\). So Theorem 1 for \(\tilde g\) and \(\mu=A\) gives tori of (1.2) with \(\mu=1\) and the actions \(AI_j\).

*Corollary 1.* Apply this with \(A=A_i\) for \(A_i\le\mu_0\). The probability of the exceptional set is at most \(CA_i^{1/100}=Ci^{-2}\). By the Borel–Cantelli lemma almost every \(v\) belongs to only finitely many exceptional sets. By (6.3) \(\|\mathcal K(\theta)\|_{H^2}\le C\) for the tori of Theorem 1; so the \(H^2\)-norm on the \(i\)-th torus is at most \(CA_i^{1/2}\).

*Corollary 2.* *Measurability.* All constants in the proof of Theorem 1 are uniform for the sequences \(I^a\), \(a\in[\frac12,1]^{\mathbb N}\). The normal form, \(m_0\), the boxes and the numbers \(n_i,\gamma_i\) do not depend on \(a\). The coefficients of \(H_0\) in (5.3) are continuous functions of \((v_1,\dots,v_N,a_1,\dots,a_N)\) with continuous derivatives with respect to \(v\), and all objects of Section 4 (the coefficients of the Hamiltonians on the boxes, the decisions, the numbers \(r_n,q_n\), the sets \(G_n\), the frequencies) are obtained from them by countably many operations which preserve measurability. Hence \(\mathcal G_N\), considered as a subset of the space of all \((v,a)\), is a Borel set, and so is the set \(\mathcal Y(\mu)\) of all \((v,a)\) for which \(v\) belongs to the set \(\mathcal G\) of Section 6.1 for \(I=I^a\) (an upper limit of such sets). By Theorem 1 and Fubini's theorem the complement of \(\mathcal Y(\mu)\) has probability at most \(C|\mu|^{1/100}\). Chebyshev's inequality gives (a).

(b) Let \(\mathcal Y_i\) be the set \(\mathcal Y(A_i)\) for \(\tilde g\) with \(A=A_i\). By the Borel–Cantelli lemma in the product space almost every \((v,a)\) belongs to \(\mathcal Y_i\) for all large \(i\). By Fubini's theorem, for almost every \(v\) there are arbitrarily large \(i\) such that \(S_i=\{a:(v,a)\in\mathcal Y_i\}\) has positive measure. Fix such \(v\) and \(i\). For \(a\in S_i\) let \(\mathcal T_a\subset H^2\cap H_0^1\) be the torus with the actions \(A_iI_j^a\).

If two of these tori have a common point \(u_0\), they are equal: bounded solutions are determined by their initial values, and each torus is the closure of each of its orbits (Section 6.3). Let \(\mathcal T_a=\mathcal T_{a'}\) and let \(q'=\Xi^{-1}(\cdot)\) be the normal form coordinates of a point of this torus (after the scaling). By (vi), where \(\Xi\) does not depend on \(a\), \(a_jj^{-M}\) and \(a_j'j^{-M}\) both equal \(|q_j'|^2(1+O(A_i^{2/5}))\). So \(|a_j-a'_j|\le CA_i^{2/5}\) for all \(j\). For \(i\) large, given \(a'\), this is a sequence of independent conditions on the \(a_j\), each of which has probability at most \(\frac12\). Hence for a given torus \(\mathcal T\) the set \(\{a\in S_i:\mathcal T_a=\mathcal T\}\) is contained in a set of measure \(0\). Since \(S_i\) has positive measure, there are uncountably many different, hence pairwise disjoint tori \(\mathcal T_a\), \(a\in S_i\). They lie in the ball of radius \(CA_i^{1/2}\) of \(H^2\). ∎

## 8. What this does and does not settle

**What is proved.** For the nonlinear Schrödinger equation on \([0,\pi]\) with Dirichlet conditions, a local polynomial nonlinearity and a multiplicative random potential with polynomially decaying Fourier coefficients there are invariant tori of full dimension whose actions decay only polynomially. The amplitudes \(a_j\) in the sense of Bourgain's paper of 1996 are of the exact order \(j^{-M/2}\).

**The questions.** (The sources are given in Section 9.)

* *Bourgain 1998*, p. 20, asks for "a more realistic decay condition" than the "very rapidly (hardly explicit) decay of the amplitudes" in the constructions known then, for the Schrödinger equation (1.2) with a "typical" potential. Theorem 1 gives a partial answer in the sense of polynomial decay, for small random potentials of finite smoothness with independent, uniformly distributed coefficients, and with a large exponent \(M\ge100(K+5)\). Bourgain does not say which decay he considers realistic; in the next sentence he mentions tori which fill a set of positive Gibbs measure. Theorem 1 does not come near that range.
* *Kuksin's Problem 7.1* (2002/2004) asks: "What happens under perturbations to infinite-dimensional tori (3.5) with \(n=\infty\), where the actions \(I_j>0\) decays as \(j^{-M}\) for some \(M>0\)?" The tori (3.5) there are those of a linear Hamiltonian partial differential equation in one space dimension which depends on parameters; his first example is the Schrödinger equation with Dirichlet conditions and a parameter dependent potential \(V(x;a)\). For the variant of this example in which the potential has finite smoothness and depends on infinitely many parameters \(v_i\), the answer given here is: for \(M\ge100(K+5)\) the torus with the prescribed actions persists in the sense of Theorem 1, for all \(v\) outside a set of small probability. For smaller \(M\), and for other equations, the problem is not answered here.
* *Bourgain 1996*, p. 202 and p. 230, asks for a more realistic decay for the *wave equation* with a real analytic potential. This is not answered here, see items 3 and 5 below.

**The exact quantifiers.** \(\mu\), \(g\), \(V_1\), \((\kappa_i)\) and the sequence \((I_j)\) are given; then for all \(v\) outside a set of small probability, which depends on these data, there is one torus with the actions \(I_j\). Corollary 1 is the statement for almost every \(v\) and a sequence of amplitudes tending to \(0\), Corollary 2 the one for most sequences \((I_j)\).

**Not settled.**

1. *The threshold for \(M\).* The condition \(M\ge100(K+5)\) is far from optimal, and no attempt was made to improve it. We do not know the smallest possible \(M\) for given \(K\). In the lattice case the optimal power for prescribed power laws is known ([A]); here the loss comes from the small exponent \(s=\frac1{10}\), and from the crude choice of the set of terms which are removed in Section 3.

2. *The coefficients \(\langle\psi_j,u(t)\rangle\).* See Section 1.3: the estimate \(\frac12I_j^{1/2}\le|\langle\psi_j,u(t)\rangle|\le2I_j^{1/2}\) for all \(t\) is not claimed for large \(j\). It holds in the coordinates \(q'\) of (vi).

3. *Smooth and analytic potentials.* The proof needs the lower bound \(\kappa_i\ge c_0i^{-K}\) for some \(K\), so that a typical \(V_v\) has only finitely many derivatives. \(K\) is arbitrary, but \(M\) has to be large compared with \(K\). If \(\kappa_i\) decays faster than every power, the proof gives nothing for polynomially decaying actions. *Added later on 30 December 2026:* for such potentials, among them random real analytic ones, tori whose actions decrease at an explicit faster rate are constructed in `ADDENDUM-NLS-RAPID-DECAY.md`.

4. *Large potentials.* \(\|V_v\|_\infty\) is smaller than an absolute constant. (This is used for (H1) and for the large divisors.) *Added later on 30 December 2026:* this condition is removed in `ADDENDUM-NLS-RANDOM-POTENTIAL.md`.

5. *The wave equation* \(y_{tt}-y_{xx}+V(x)y+\varepsilon F'(y)=0\), which is the example in Section 6 of Bourgain's paper of 1996, is not treated. There the frequencies grow like \(j\), and the divisors of the terms \(q_{n+k}\bar q_n\) times low modes, which are large in Section 3, are bounded for \(n\to\infty\). *Periodic boundary conditions* are not treated either: the eigenvalues come in pairs whose differences are small, and Lemma 3.2 fails. The nonlinearity is a polynomial in \(|u|^2\) times \(u\), which does not depend on \(x\). Nonlinearities \(f(x,|u|^2)u\), and analytic ones which are not polynomials, are not treated.

6. *Frequencies, uniqueness, stability.* The frequencies are not prescribed. For \(N\to\infty\) the torus is obtained along a subsequence. We claim neither uniqueness nor a measurable dependence of \(\omega\) and \(\mathcal K\) on \(v\), nor linear or long time stability of the tori, nor positive measure of their union.

7. *Constants.* \(\mu_0\) is extremely small. The inequalities "for \(m_0\) large" in Section 4 require \(m_0\) of the order \(4\cdot10^4\), and \(|\mu|\le C_2^{-10}2^{-5m_0}\) with the constant \(C_2\) of Lemma 5.1. This constant contains the losses of the sweeps of Section 3 (fewer than \(3M\)), and it is what determines the size of \(\mu_0\).

**Remarks on the assumptions.** Condition (1.3) can be replaced by \(c\,j^{-M}\le I_j\le j^{-M}\) with any fixed \(c\in(0,1)\); the constants then depend on \(c\). In Sections 3 to 5 the nonlinearity enters only through Lemma 2.2, i.e. through \(|P^{(N)}|_{3,\rho}\le C|\mu|\) for one large \(\rho\). That the \(v_i\) are independent and uniformly distributed is used in Lemma 4.4(b), where all parameters \(v_j\), \(j\in\operatorname{supp}l\), are moved at the same time; for other densities this lemma would need a modification.

## 9. What is new and what is due to others; sources

*New (to our knowledge).* Theorem 1 and its corollaries: *polynomial decay* of the actions for tori of full dimension of the nonlinear Schrödinger equation with a non-constant, time independent, multiplicative potential and a local nonlinearity. The normal form of Section 3 (iteration over shells, repeated in order to raise the class of the amplitudes). Theorem 2.

*Not new* is the existence of tori of full dimension with very rapidly decreasing amplitudes: Bourgain writes in 1998 (see below) that for this equation with a "typical" potential such tori were constructed independently by Pöschel and by himself. (In the paper of 1996 the construction is carried out for the wave equation; the paper of Pöschel of 2002 treats a nonlinearity with a smoothing operator.)

We found no earlier result with an explicit rate of decay of the actions for an equation with a time independent, non-constant multiplicative potential. This is a statement on our search (literature up to 30 December 2026), not more. Statements of experts on the state of the art: Corsi, Gentile and Procesi, arXiv:2309.14276v1 (25 September 2023), p. 5: "so far, in the study of almost-periodic solutions, multiplicative potentials have been handled only in the case of the nonlinear wave equations, whereas all results in the case of the NLS equation, unless one allows a smoothing nonlinearity [65], require at best a convolution potential"; [65] is Pöschel's paper of 2002. Bernier and Procesi, arXiv:2610.26044v1 (19 October 2026), p. 3, on the results for infinite dimensional tori: they "all deal with models with external parameters and convolution potentials (with the notable exception of [Bou96, Pos02], where the potential is multiplicative)".

*The problem.*

* J. Bourgain, *Construction of approximative and almost periodic solutions of perturbed linear Schrödinger and wave equations*, Geom. Funct. Anal. 6 (1996), 201–230, p. 202 and p. 230 (read in the scan of the GDZ, Göttingen), for the wave equation.
* J. Bourgain, *On nonlinear Schrödinger equations*, Publ. Math. IHÉS S88 (1998), 11–21 (read in the Numdam scan), p. 20. He considers the equation \(\mathrm iu_t+u_{xx}=V(x)u+\varepsilon\,\partial H/\partial\bar u\) (his (3.8)) with a fixed nonlinearity and a "typical" potential, says that in the constructions of tori of full dimension by Pöschel and by himself "there is a very rapidly (hardly explicit) decay of the amplitudes", and that "refining the techniques to reach a more realistic decay condition is certainly a most interesting project".
* S. B. Kuksin, *Fifteen years of KAM for PDE*, Amer. Math. Soc. Transl. (2) 212 (2004), 237–258, Problem 7.1; read in the preprint of 2002 (ETH Zürich, doi 10.3929/ethz-a-004447062), p. 21, where the problem is called "the main open problem" of the KAM theory for equations in one space dimension. It is quoted in Section 8. The Schrödinger equation with a potential and Dirichlet conditions is his Example 3.2 (p. 12).

*Due to others.*

* Bourgain 1996: for the wave equation with a real analytic potential he constructs almost periodic solutions with a full set of frequencies and very rapidly decreasing amplitudes (Section 6 and Proposition 6.1.3 there); for the Schrödinger equation with a potential he proves stability for times \(|t|\le\varepsilon^{-M}\) (Proposition 4.18). The parameters \(v_i\) are his: in (4.16), (4.17) he uses that the coefficient of the \(j\)-th even cosine moves the eigenvalue \(\lambda_j\) to first order. He also uses that the divisors with one or two high modes are large, except for obvious cases (p. 203, after (1.9)). The notion of amplitude in Section 1.3 is taken from (6.3)–(6.8).
* J. Pöschel, *On the construction of almost periodic solutions for a nonlinear Schrödinger equation*, Ergodic Theory Dynam. Systems 22 (2002), 1537–1549: "for 'almost all' potentials \(V\) uncountably many almost-periodic solutions accumulating at the zero solution" (abstract), for a nonlinearity which is regularised by a smoothing convolution operator. The paper is not openly available and was not read; we rely on the abstract, the review Zbl 1020.37044 and the statements quoted above.
* Z. Tong and Y. Li, arXiv:2610.22072v4 (20 December 2026): for the quintic Schrödinger equation on the circle with a random Fourier multiplier, tori of full dimension with actions \(\langle j\rangle^{-M}\), \(M>4\), for almost every multiplier (Theorem 1.2 there). There the frequencies are independent parameters, the momentum is conserved and all Fourier coefficients of the solutions are comparable to \(\langle j\rangle^{-M/2}\). Two ideas of their proof, the deferral of terms with small divisors and the conditional estimate of their probability on dyadic boxes, are used in [A] and here in a different form.
* *Earlier results with explicit rates, for equations with a Fourier multiplier or a convolution potential.* J. Bourgain, *On invariant tori of full dimension for 1D periodic NLS*, J. Funct. Anal. 229 (2005), 62–94, constructed tori of full dimension with \(I_n\sim e^{-r|n|^{1/2}}\) for the quintic Schrödinger equation on the circle with a random multiplier. H. Cong, arXiv:2103.14777 (Math. Ann. 390 (2024), 671–719), reached \(I_n\sim e^{-\ln^\sigma|n|}\), \(\sigma>2\). See also H. Cong, J. Liu, Y. Shi, X. Yuan, arXiv:1705.01658 (J. Differential Equations 264 (2018), 4504–4563), H. Cong, X. Yuan, arXiv:1905.08398 (wave equation), and L. Biasco, J. E. Massetti, M. Procesi, arXiv:1903.07576 and arXiv:2106.00499 (also almost periodic solutions of finite regularity, mainly supported on sparse sets of modes).
* *Without conservation of momentum:* H. Cong, L. Mi, Y. Shi, Y. Wu, arXiv:1903.00127, and Y. Wu, arXiv:2512.16283, treat \(f(x)|u|^4u\) with \(f\) of Gevrey class, the second with \(I_n\sim e^{-2\ln^\sigma|n|}\), \(\sigma>2\); arXiv:1903.07576 also admits equations which are not translation invariant. There the coupling of low modes to a high mode \(n\) decays faster than every power of \(n\), because \(f\) is analytic or of Gevrey class in \(x\); here it decays only like a fixed power, and this is why the normal form of Section 3 is needed. J. Geng, *Invariant tori of full dimension for a nonlinear Schrödinger equation*, J. Differential Equations 252 (2012), 1–34, also has no conservation of momentum for his Dirichlet case (Theorem 2 there), for a *constant* potential \(m\) and under the assumption that "the frequencies, as a function of the amplitudes, can be regarded as the independent parameters". He notes himself (Remark 4) that his actions "decay super-exponentially", and asks whether the slower decay of Bourgain's paper of 2005 is possible there too.
* *Parameters which decrease like a power of \(n\)*, without a smoothing nonlinearity, were first admitted (as far as we know) by L. Corsi, G. Gentile, M. Procesi, arXiv:2309.14276: convolution potentials of class \(C^p\), \(p\) arbitrary, and solutions of Gevrey class.
* [A]: the \(\ell^s\)-quasi-norms with \(s<1\) and the control of the postponed terms by conditional expectations. The numbers of the iteration in Section 4.3 are those of [A].
* The use of a normal form to remove terms with large divisors, the choice of the actions as centre of the expansion, and the scheme "finite dimension with uniform constants, then compactness" are standard.

*Related results on other problems.* Bernier and Procesi, arXiv:2610.26044v1, Corollary 2.5: tori of full dimension for the Schrödinger equation on the circle without potential and without parameters, with fast decaying actions. Y. Dong, W. Jian and X. Yuan, arXiv:2609.22808v1 (cubic Schrödinger equation) and arXiv:2611.26634v1 (wave equation): white noise potential on \((0,\pi)\) with Dirichlet conditions, tori of finite dimension for almost every realisation (abstracts read). J. Rui, *Invariant tori of full dimension for a nonlinear Schrödinger equation with an almost periodic potential*, AIP Advances 13 (2023), 035235: only the abstract was read; we understand it to mean a potential which is almost periodic in time.
