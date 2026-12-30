*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` and `NOTE-NLS-RANDOM-POTENTIAL.md` in this folder. Four other AI agents, who had no part in writing it, audited it in a hostile way: `AUDIT-WAVE-A.md` (Section 4 and Section 5.1), `AUDIT-WAVE-B.md` with `AUDIT-WAVE-B-2.md` (Sections 0 to 3, 5.2, 6, 7), `AUDIT-WAVE-C.md` with `AUDIT-WAVE-C-2.md` (Appendices A and B, Sections 8 and 9, a second reading of Sections 4.4 to 4.8), and `AUDIT-WAVE-D.md` (Appendix C). They found no gap. Their corrections are made in this version. They concern a misprint in a display, hypotheses in the wording of Lemmas 4.5 and 7.1, a false bound in the wording of Theorem 4(vi), the dependence of the map in Theorem 3(vi), credits and explanations; no proof was replaced. The coordinating AI agent compared the audited versions with this one word by word. For the cubic equation with V_1 = 0, Theorem 1 (for large M) and Theorem 5 have a second, independent proof: `INDEPENDENT-PROOF-WAVE.md` and `INDEPENDENT-PROOF-WAVE-ANALYTIC.md`. The rest rests on the audits only. The text is unrefereed, and no human has checked it. sha256 of the version before the last corrections: 633eb8f6d2df85fdd166db544d9936a83df88d84d6b16008b5e77f150618f640; of the version audited by the first three agents: 6f07fe66bf76d30c435462c8607fdcc119d7fedb5b275a31d69637635a0711dc.*

# Full-dimensional tori with polynomially decaying actions for the nonlinear wave equation with a random potential V(x) and Dirichlet conditions

## 0. Summary

We consider

\[ y_{tt}-y_{xx}+V(x)y+\mu f(y)=0,\qquad0<x<\pi,\quad y(t,0)=y(t,\pi)=0, \]

with a multiplicative potential \(V\) whose Fourier coefficients are random and decay polynomially, and a local odd polynomial nonlinearity (for instance \(\mu y^3\)).

* **Theorem 1.** Let \(V=V_1-2\sum_iv_i\cos2ix\) with independent \(v_i\), uniformly distributed on \([-\kappa_i,\kappa_i]\), \(\kappa_i\ge c_0i^{-K}\), \(\|V\|_\infty\) small, and \(M\ge2\cdot10^6(K+1)\). For every sequence \(I_j\in[\frac12j^{-M},j^{-M}]\) and small \(\mu\) there is, with probability at least \(1-C|\mu|^{1/100}\), an invariant torus of full dimension, consisting of almost periodic solutions with values in \(H^2\), with linear flow and rationally independent frequencies \(\omega_j=\lambda_j(V)+O(|\mu|^{1/7}/j)\), whose \(j\)-th symplectic action is exactly \(I_j\), and on which the \(j\)-th eigenfunction oscillates at the \(j\)-th frequency with the amplitude \(a_j(1+O(|\mu|^{1/15}))\), \(a_j=(2I_j/\lambda_j)^{1/2}\), uniformly in \(j\). Here \(\lambda_j(V)^2\) are the Dirichlet eigenvalues of \(-\partial_x^2+V\).
* **Corollaries.** For almost every potential of this kind the equation with \(\mu=1\) has such tori, with actions of the order \(Aj^{-M}\), in every neighbourhood of \(0\); there are uncountably many.
* The same is true if \(V(x)y\) is replaced by \(V*y\) with a random Fourier multiplier \(V*\) (Corollary 3).
* **Theorem 3** (Appendix A): the smallness of \(\|V\|_\infty\) is not needed if \(-\partial_x^2+V>0\) and either all the coefficients of \(\cos kx\), \(k\ge1\), are random, with an arbitrary bounded deterministic part of \(V\), or \(V(\pi-x)=V(x)\). For instance, a mass term is admitted.
* **Theorem 4** (Appendix B): if the random Fourier coefficients decay faster than every power, for instance like \(e^{-ai^{\theta'}}\), \(0<\theta'<1\) (random potentials of Gevrey classes), there are such tori with the actions \(I_j\approx e^{-2\mathfrak rj^\theta}\) for every \(\theta\in(\theta',1)\) and \(\mathfrak r>0\).
* **Theorem 5** (Appendix C): for *small* random potentials up to *real analytic* ones, for instance with coefficients of the size \(\kappa_i=c_0e^{-ai}\), there are tori of full dimension with *exponentially* decreasing actions, \(I_j\approx j^{-M}e^{-2raj}\) with a large \(r\). Potentials of this smoothness are considered in Bourgain's paper of 1996, where the amplitudes decrease very rapidly. The statement on the normal form coordinates is weaker than in Theorem 1.
* **Theorem 2** is the KAM theorem behind it: an abstract statement on Hamiltonians with frequencies \(j+O(1/j)\), whose dependence on independent, uniformly distributed parameters may be polynomially weak.

The meaning of "actions of the order \(j^{-M}\)" is explained in Section 1.3. In short: the symplectic actions and the amplitudes at the basic frequencies have the exact order \(j^{-M}\) and \(j^{-(M+1)/2}\). The full coefficients \(\langle\psi_j,y(t)\rangle\) of the solution contain in addition a forced response to the low modes, for which we prove the bound \(Cj^{-3}\).

**Ideas.** For the Schrödinger equation with a potential the analogous theorem was proved in the second part of this work ([B]). There the terms which contain high modes have large divisors, except for obvious cases, and can be removed at once. For the wave equation this is not so: \(\lambda_a-\lambda_b\approx a-b\), and a combination of low frequencies can be close to \(\lambda_a-\lambda_b\) for infinitely many pairs \((a,b)\) at the same time. We use the following ideas.

(1) *Localisation in the momentum* (Section 3). There is no conservation of momentum, but a monomial \(q^\gamma\) with the momentum \(p(\gamma)=\sum_jj(\alpha'_j-\alpha_j)\) has a divisor of the order \(|p(\gamma)|\) if \(|p(\gamma)|\) is not small compared with the degree. The normalization flow of Treschev, a flow in the space of Hamiltonians which damps these terms, produces in the time \(1\) a factor \(e^{-|p(\gamma)|/4}\). After this the highest modes of a monomial come essentially in pairs, and polynomially small actions with a large exponent \(M\) are admissible.

(2) *Classes of indices* (Section 4.4). For large \(j\) the frequencies are \(j+O(1/j)\), and so all the divisors \(l\cdot\omega\) of vectors \(l\) with the same low part and the same charge and momentum of the high part nearly coincide. We decide for the whole class at once whether its terms are removed or postponed. The number of independent decisions is then finite at every level, although the number of terms is not, and the probability that a class is bad is small (Lemma 4.6(c)).

(3) *A KAM iteration in \(\ell^s\)-quasi-norms*, \(s=\frac1{1000}\), in which the terms of bad classes are not removed but postponed, and are controlled by a conditional expectation, as in [A] and [B]. To make this compatible with (2), all bounds are bounds for class functions, and the bad classes are fixed for \(200\) consecutive transformations, so that majorants are available which do not depend on them (Sections 4.6, 4.8).

(4) *Weights which change with the level* (Section 4.7). At the transition to the next level a class splits into many classes. Terms with at least three factors in the high modes would then lose more than they gain. The weights \(\beta_{n,j}=\max(1,j/J_{n-1})^D\) give a large factor for such terms, and the weight \(g_n\) in the momentum makes them harmless for the other terms.

(5) *Weights with losses* (Appendix C). For analytic potentials the weights \(\beta_{n,j}\) have to grow so fast that the other terms become larger at the transition. This is admissible: the loss is compensated by the small probability of the bad classes.

**Conventions.** [A] and [B] denote the first and the second part of this work, the notes "Full-dimensional tori with polynomially decaying actions for lattice Hamiltonians with random frequencies" (file `RESULT.md` in this folder) and "Full-dimensional tori with polynomially decaying actions for the nonlinear Schrödinger equation with a random potential V(x) and Dirichlet conditions" (file `NOTE-NLS-RANDOM-POTENTIAL.md` in this folder), both of 30 December 2026. The present text is self-contained, except for Remark 3 at the end of A.4, which uses a result of the addendum to [B] (file `ADDENDUM-NLS-RANDOM-POTENTIAL.md` in this folder; two auditors have checked this result, see `AUDIT-WAVE-C.md` and `AUDIT-NLS-ADDENDUM.md`); otherwise [A] and [B] are quoted only for comparison. Section 1 contains the results, Section 2 the linear part, Section 3 the localisation in the momentum, Section 4 the abstract KAM theorem, Sections 5–7 the proofs of Theorem 1 and the corollaries, Section 8 says what this does and does not settle, Section 9 what is due to others. The appendices contain three extensions; Theorem 1 does not depend on them. Some letters have two meanings: \(\mu\) is the coupling constant, but in Section 4 a pair \((l,m)\), and so is \(\lambda\) in Lemma 4.1 and in the proof of Lemma 5.1; \(s=\frac1{1000}\) is an exponent, but in Sections 3 and 6.4 also a time; \(\gamma\) is a multi-index, but \(\gamma_i\) in (5.7) are numbers; \(n_1,n_2,\dots\) are the modes of a monomial, but the \(n_i\) before (5.7) are levels; in Section 4.6 the index \(n\) is omitted, so that \(m\) stands there for \(m_n\) and also for the second component of \(\mu=(l,m)\), and \(K\) for \(K_n\); \(\sigma,\sigma',\sigma''\) are widths in Section 4, but \(\sigma,\sigma'\) are exponents in the case (L) of Appendix B.

## 1. Setting and results

### 1.1 The equation

Let \(V_1\in L^\infty(0,\pi)\) be real valued, let \(\kappa_i>0\) \((i\ge1)\), and let \(v=(v_i)_{i\ge1}\) be independent random variables, \(v_i\) uniformly distributed on \([-\kappa_i,\kappa_i]\). \(\mathbb P\) is the law of \(v\) on \(\mathcal V=\prod_i[-\kappa_i,\kappa_i]\). We consider the potentials

\[ V_v(x)=V_1(x)-2\sum_{i\ge1}v_i\cos2ix\quad(0<x<\pi),\qquad\kappa_i\ge c_0i^{-K}\ (i\ge1),\qquad\|V_1\|_\infty+2\sum_{i\ge1}\kappa_i\le\tau_*, \tag{1.1}\]

where \(K>1\), \(c_0>0\), and \(\tau_*\in(0,\frac18]\) is an absolute constant, chosen so small that Lemma 2.1 holds; \(\tau_*=\frac1{150}\) is possible, see the proof of that lemma. For example \(\kappa_i=c_0i^{-K}\) with small \(c_0\): *a random potential with polynomially decaying Fourier coefficients.* \(K\) may be as large as we like. (Other lower bounds, up to \(\kappa_i\ge c_0e^{-ai}\), are treated in Appendices B and C. Only the lower bound \(\kappa_i\ge c_0i^{-K}\) and the summability are used. Further random Fourier coefficients which are independent of \(v\), for instance those of \(\cos(2i-1)x\), can be included in \(V_1\); the results then hold conditionally on \(V_1\), with constants which do not depend on \(V_1\).) The last condition in (1.1), the smallness of the potential, is replaced in Appendix A by the positivity of \(-\partial_x^2+V_v\), if all the coefficients of \(\cos kx\), \(k\ge1\), are random, and also for symmetric potentials.

The equation is

\[ y_{tt}-y_{xx}+V_v(x)y+\mu f(y)=0\quad(0<x<\pi),\qquad y(t,0)=y(t,\pi)=0, \tag{1.2}\]

for a real valued function \(y(t,x)\), with \(\mu\in\mathbb R\) and \(f=G'\), \(G(y)=\sum_{p=2}^{p_{\max}}g_py^{2p}\), \(|g_p|\le1\); \(G=\frac14y^4\) is the cubic equation. The nonlinearity is local, and \(V_v\) acts by multiplication and does not depend on time.

\(0<\lambda_1(V)<\lambda_2(V)<\dots\) and \(\psi_1,\psi_2,\dots\) are the square roots of the Dirichlet eigenvalues and the real normalised eigenfunctions of \(-\partial_x^2+V\) on \((0,\pi)\), i.e. \(-\psi_j''+V\psi_j=\lambda_j^2\psi_j\); the sign of \(\psi_j\) is fixed by \(\psi_j'(0)>0\). \(\langle f,h\rangle=\int_0^\pi\bar fh\,dx\). For a pair \((y,z)\), \(z=y_t\), we use the complex coordinates

\[ q_j=\Bigl(\frac{\lambda_j}2\Bigr)^{1/2}\langle\psi_j,y\rangle+\mathrm i\,(2\lambda_j)^{-1/2}\langle\psi_j,z\rangle,\qquad y=\sum_j(2\lambda_j)^{-1/2}(q_j+\bar q_j)\psi_j . \tag{1.3}\]

For \(\mu=0\) the general solution is \(y=\sum_ja_j\cos(\lambda_jt+\phi_j)\psi_j\), so \(q_j=I_j^{1/2}e^{-\mathrm i(\lambda_jt+\phi_j)}\), with the actions \(I_j=|q_j|^2=\frac12\lambda_ja_j^2\).

\(\mathbb T=\mathbb R/2\pi\mathbb Z\), and \(\mathbb T^{\mathbb N}\), \(\mathbb N=\{1,2,\dots\}\), carries the product topology. \(\mathbf e_j\in\mathbb Z^{\mathbb N}\) is the \(j\)-th unit vector.

### 1.2 The main theorem

**Theorem 1.** *Let \(K>1\), \(c_0>0\), \(p_{\max}\ge2\) and \(M\ge2\cdot10^6(K+1)\). There are \(C\ge1\) and \(\mu_0>0\), which depend only on \(K,c_0,p_{\max},M\), with the following property. Let \(V_1\), \((\kappa_i)\), \(G\) be as above, \(0<|\mu|\le\mu_0\), and let \((I_j)_{j\ge1}\) be any sequence with*

\[ \tfrac12j^{-M}\le I_j\le j^{-M}\qquad(j\ge1). \tag{1.4}\]

*Then there is a Borel set \(\mathcal G\subset\mathcal V\) with \(\mathbb P(\mathcal G)\ge1-C|\mu|^{1/100}\), such that for every \(v\in\mathcal G\) there are \(\omega\in\mathbb R^{\mathbb N}\) and a continuous injective map*

\[ \mathcal K=(\mathcal Y,\mathcal Z):\ \mathbb T^{\mathbb N}\to\bigl(H^2(0,\pi)\cap H_0^1(0,\pi)\bigr)\times H_0^1(0,\pi) \]

*with the following properties. Let \(\psi_j,\lambda_j\) belong to \(V=V_v\), and let \(\mathbf q_j(\theta)\) be the coordinates (1.3) of \(\mathcal K(\theta)\).*

*(i) For every \(\theta\in\mathbb T^{\mathbb N}\) the function \(y(t)=\mathcal Y(\theta+t\omega)\) is a solution of (1.2) with \(y_t(t)=\mathcal Z(\theta+t\omega)\), and \(y\in C(\mathbb R;H^2\cap H_0^1)\cap C^1(\mathbb R;H_0^1)\cap C^2(\mathbb R;L^2)\).*

*(ii) \(|\omega_j-\lambda_j|\le C|\mu|^{1/7}/j\) for all \(j\), and \(\sum_jl_j\omega_j\ne0\) for all finitely supported \(l\in\mathbb Z^{\mathbb N}\setminus\{0\}\).*

*(iii) (Actions.) \(\mathcal K\) is continuously differentiable with respect to each \(\theta_j\) as a map into \(H_0^1\times L^2\), and*

\[ \frac1{2\pi}\int_0^{2\pi}\langle\mathcal Z,\partial_{\theta_j}\mathcal Y\rangle\,d\theta_j=I_j\qquad\text{for all }j\ge1\text{ and all values of the other angles.} \]

*(iv) (Amplitudes.) Let \(a_j=(2I_j/\lambda_j)^{1/2}\). For all \(j\ge1\) the Fourier coefficient of the function \(\theta\mapsto\langle\psi_j,\mathcal Y(\theta)\rangle\) at \(e^{-\mathrm i\theta_j}\) is \(\frac12a_j(1+\epsilon_j)\) with \(|\epsilon_j|\le C|\mu|^{1/15}\); moreover*

\[ \sup_\theta\Bigl\|\mathcal Y(\theta)-\sum_ja_j\cos\theta_j\,\psi_j\Bigr\|_{L^\infty}\le C|\mu|^{1/15}. \]

*(v) \(\frac14a_j\le\sup_\theta|\langle\psi_j,\mathcal Y(\theta)\rangle|\le Cj^{-3}\) for all \(j\ge1\).*

*(vi) (Normal form coordinates.) There is a map \(\Xi=\mathrm{id}+\xi:\{q\in\mathbb C^{\mathbb N}:|q_j|\le4j^{-3/2}\}\to\mathbb C^{\mathbb N}\), depending on \(V,\mu,G\) but not on \((I_j)\), which is injective and satisfies \(|\xi_j|\le C|\mu|j^{-5/2}\), and whose coefficients are the limits of the coefficients of symplectic maps (Lemma 6.1), and there are continuous functions \(\mathbf q_j':\mathbb T^{\mathbb N}\to\mathbb C\), \(|\mathbf q_j'|\le4j^{-3/2}\), such that*

\[ \mathbf q(\theta)=\Xi(\mathbf q'(\theta)),\qquad\bigl||\mathbf q'_j(\theta)|^2/I_j-1\bigr|\le C|\mu|^{1/15}\quad\text{for all }j\ge1,\ \theta\in\mathbb T^{\mathbb N}. \]

By (ii) and the continuity of \(\mathcal K\), \(t\mapsto(y(t),y_t(t))\) is almost periodic with values in \(H^2\times H^1\), every orbit on the torus \(\mathcal K(\mathbb T^{\mathbb N})\) is dense in it, and there is one basic frequency \(\omega_j\) for each mode \(j\). This is what we mean by a "torus of full dimension". \(\mathcal K\) is a homeomorphism of \(\mathbb T^{\mathbb N}\) onto its image. The torus is an invariant set, because bounded solutions of (1.2) are determined by their initial values (energy estimate and Gronwall's lemma in \(H_0^1\times L^2\)).

### 1.3 In which sense the actions decay like \(j^{-M}\)

1. *Symplectic actions.* The number in (iii) is the integral of the canonical one-form \(\int_0^\pi z\,dy\,dx\) over the \(j\)-th basic cycle of the torus, divided by \(2\pi\), i.e. the \(j\)-th action integral of the torus. Such integrals over closed curves do not change under exact symplectic changes of coordinates; the one here equals \(I_j\) *exactly*. For \(\mu=0\) it is \(|q_j|^2\). The integrals depend on the choice of the basis of the cycles. We take the basis given by the angles \(\theta_j\) of \(\mathcal K\): the \(j\)-th angle belongs to the frequency \(\omega_j=\lambda_j+O(|\mu|^{1/7}/j)\), and the coefficient of \(\psi_j\) at this frequency is \(\frac12a_j(1+O(|\mu|^{1/15}))\). This basis is distinguished by a property of the torus: among the Fourier coefficients of \(\mathbf q_j\) which belong to vectors \(l\) with \(l_i\ne0\) for some \(i\ge j\), the one at \(-\mathbf e_j\) has a modulus which is larger than the sum of the moduli of all the others, by (6.3); and among the parametrisations of the torus with a linear flow there is, up to a translation of the angles, only one with this property (Lemma 7.1(a)). (With another basis the same torus has other action integrals; for instance the angles \(\theta_1+\theta_2,\theta_2,\theta_3,\dots\) in place of \(\theta_1,\theta_2,\theta_3,\dots\) replace \(I_2\) by \(I_2-I_1\).)

2. *Amplitudes in the sense of Bourgain (1996).* He starts from the solution \(\sum_ja_j\psi_j\cos\lambda_jt\) of the linear equation, and the perturbed solution has the same coefficient \(a_j\) at the \(j\)-th eigenfunction and the \(j\)-th basic frequency, while all other coefficients are small ((6.3)–(6.8) there). By (iv), here the coefficient of \(\psi_j\cos\omega_jt\) in the solution \(\mathcal Y(t\omega)\) is \(a_j(1+O(|\mu|^{1/15}))\), uniformly in \(j\): *the amplitudes are of the exact order \(j^{-(M+1)/2}\)*, and all the rest is small in the maximum norm.

3. *Fourier coefficients of the solution.* For the full coefficients \(\langle\psi_j,y(t)\rangle\) we have the two-sided estimate (v). We do not claim \(|\mathbf q_j|^2\approx I_j\) for large \(j\), and there is no reason for it: the low modes, which have amplitudes of order one, force in the mode \(j\) an oscillation with combinations of the low frequencies, whose size is limited only by the regularity of \(V\). For typical \(v\) and large \(j\) it is much larger than \(a_j\). To first order in \(\mu\) the response of the mode \(j\) to the first mode alone is, for the cubic equation, \(-\mu a_1^3\langle\psi_j,\psi_1^3\rangle\bigl(\frac34\cos\theta_1/(\lambda_j^2-\lambda_1^2)+\frac14\cos3\theta_1/(\lambda_j^2-9\lambda_1^2)\bigr)\). For \(V_1=0\), odd \(j\ge5\) and to first order in \(v\) one has \(\langle\psi_j,\psi_1^3\rangle=(\pi j^2)^{-1}(v_{(j+3)/2}-3v_{(j+1)/2}+3v_{(j-1)/2}-v_{(j-3)/2})+O(j^{-3}\max|v_i|)\), the maximum over the four indices \(i\) which occur here. So for \(\kappa_i=c_0i^{-K}\) this response is typically of the order \(|\mu|j^{-K-4}\), whereas \(a_j\le2j^{-(M+1)/2}\) and \(M\ge2\cdot10^6(K+1)\). (This is a computation to first order, not a proof.) The exact order \(j^{-M}\) is therefore a statement on the symplectic actions, on the components of the solution with the frequencies \(\omega_j\) and on the coordinates \(q'\) of (vi). It is not a statement on the size of the full coefficients or on the smoothness of \(y\), which is limited by the smoothness of \(V\), for every decay of the actions. This forced response is no free oscillation: it is a function of the other angles. The map \(\Xi\) in (vi) removes it. In the coordinates \(q'\) *every point* of the torus satisfies \(|q_j'|^2=I_j(1+O(|\mu|^{1/15}))\) for all \(j\).

In any case the coefficients of the solutions do not decrease rapidly: \(\sup_t|\langle\psi_j,y(t)\rangle|\ge\frac14a_j\ge\frac18j^{-(M+1)/2}\) for all \(j\). By item 3 this lower bound is, for large \(j\), far below the typical size.

### 1.4 Small solutions of a fixed equation

**Corollary 1.** *Let \(K,c_0,p_{\max},M,V_1,(\kappa_i),G,(I_j)\) be as in Theorem 1, and \(A_i=i^{-200}\). For almost every \(v\in\mathcal V\) there is \(i_0(v)\) such that for every \(i\ge i_0(v)\) the equation (1.2) with \(\mu=1\) has an invariant torus of full dimension with the properties (i)–(vi) of Theorem 1 up to scaling: the actions are \(A_iI_j\), \(|\mu|\) is replaced by \(A_i\) in all error terms, and the bounds for \(\mathcal K\), \(\mathbf q_j\), \(\mathbf q'_j\), \(\xi_j\) and the radii in the domain of \(\Xi\) are multiplied by \(A_i^{1/2}\). The tori tend to \(0\) in \(H^2\times H^1\) for \(i\to\infty\).*

**Corollary 2.** *Let in addition \(\mathfrak a=(\mathfrak a_j)_{j\ge1}\) be uniformly distributed on \([\frac12,1]^{\mathbb N}\), independent of \(v\), and \(I_j=I_j^{\mathfrak a}=\mathfrak a_jj^{-M}\).*

*(a) For \(0<|\mu|\le\mu_0\) there is a set of \(v\) of probability at least \(1-C|\mu|^{1/200}\) such that for every \(v\) in it the torus of Theorem 1 with \(I=I^{\mathfrak a}\) exists for all \(\mathfrak a\) outside a set of measure at most \(|\mu|^{1/200}\).*

*(b) For almost every \(v\) the following holds: every neighbourhood of \(0\) in \((H^2\cap H_0^1)\times H_0^1\) contains uncountably many pairwise disjoint invariant tori of full dimension of the equation (1.2) with \(\mu=1\), on each of which the flow is linear with rationally independent frequencies and the actions in the sense of (iii) lie between \(\frac12Aj^{-M}\) and \(Aj^{-M}\) for all \(j\), with some \(A>0\) depending on the torus.*

In fact, for fixed \(v\) and \(\mu\) *all* the tori of Theorem 1 which belong to different sequences \((I_j)\) are disjoint: if \(|\mu|\) is small and \(v\) belongs to the sets \(\mathcal G\) of two such sequences, then the two tori have no common point (Lemma 7.1(b)).

### 1.5 Fourier multipliers

The proof also applies, with simplifications, to the equation in which the potential is replaced by a Fourier multiplier. This is the setting of most papers on tori of full dimension.

**Corollary 3.** *Let \(0<\tau\le\frac1{20}\), let \(V_j\) \((j\ge1)\) be independent and uniformly distributed on \([-\tau,\tau]\), and let \(V*\) be the operator with \(V*\sin jx=V_j\sin jx\). Theorem 1 and Corollaries 1 and 2 hold for the equation*

\[ y_{tt}-y_{xx}+V*y+\mu f(y)=0\quad(0<x<\pi),\qquad y(t,0)=y(t,\pi)=0, \]

*with \(\lambda_j=(j^2+V_j)^{1/2}\), \(\psi_j=(2/\pi)^{1/2}\sin jx\), for every \(M\ge2\cdot10^6\) and with constants which depend on \(\tau,p_{\max},M\) only.*

### 1.6 Remark on the quantifiers

For given \(\mu\) (or \(A\)), \(G\), \(V_1\) and given \((I_j)\) the exceptional set of \(v\) depends on \((I_j)\). Theorem 1 is a statement of the type "for most potentials, one torus for each prescribed sequence of actions". Corollary 2 turns it by Fubini's theorem into a statement on most sequences for a fixed typical potential. We do not prove that the union of the tori has positive measure for some natural measure on the phase space.

## 2. The linear part and the nonlinearity in the coordinates of the eigenfunctions

### 2.1 Eigenvalues and eigenfunctions

For \(N\ge1\) let \(V^{(N)}=V_1-2\sum_{i=1}^Nv_i\cos2ix\), \(v\in\mathcal V_N=\prod_{i=1}^N[-\kappa_i,\kappa_i]\). Then \(\|V^{(N)}\|_\infty\le\tau_*\). Let \(\psi^{(N)}_j\) \((j\ge1)\) be the real normalised Dirichlet eigenfunctions of \(-\partial_x^2+V^{(N)}\) on \((0,\pi)\) and \((\lambda_j^{(N)})^2\), \(\lambda_j^{(N)}>0\), the eigenvalues, in increasing order. \(\varphi_a=\sqrt{2/\pi}\sin ax\), \(\langle f,h\rangle=\int_0^\pi\bar fh\,dx\), \(U_{aj}=\langle\varphi_a,\psi_j^{(N)}\rangle\). The upper index \((N)\) is omitted in this section. The parameters which are adapted to the frequencies \(\lambda_j\) are

\[ \tilde v_i=\frac{v_i}{2i},\qquad\text{uniformly distributed in }[-\tilde\kappa_i,\tilde\kappa_i],\quad\tilde\kappa_i=\frac{\kappa_i}{2i}\ge\tfrac12c_0i^{-K-1}, \tag{2.1}\]

because \(\partial_{v_j}\lambda_j^2\approx1\) and \(\lambda_j\approx j\). For functions of \(v\in\mathcal V_N\) let

\[ \|f\|_{(0)}=\sup|f|,\qquad\|f\|_{(1)}=\sup|f|+\sum_{i\le N}\sup|\partial_{\tilde v_i}f|=\sup|f|+\sum_{i\le N}2i\,\sup|\partial_{v_i}f| . \]

Both norms are submultiplicative, and by the product rule

\[ \Bigl\|\prod_lf_l\Bigr\|_{(1)}\le\sum_l\|f_l\|_{(1)}\prod_{l'\ne l}\|f_{l'}\|_{(0)}. \tag{2.2}\]

**Lemma 2.1.** *There are absolute constants \(\tau_0>0\) and \(C\) such that for \(\tau_*\le\tau_0\), all \(N\) and all \(j,a\ge1\) (with the sign of \(\psi_j\) such that \(U_{jj}>0\)) the following holds. \(\lambda_j\) and \(U_{aj}\) are \(C^1\) on \(\mathcal V_N\), and*

*(a) \(|\lambda_j-j|\le\frac1{10j}\), and \(\sum_{i\le N}\sup|\partial_{\tilde v_i}(\lambda_j-\tilde v_j)|\le\frac1{16}\) for \(j\le N\);*

*(b) \(\|U_{aj}\|_{(0)}\le C|a^2-j^2|^{-1}\) and \(\|U_{aj}\|_{(1)}\le C|a-j|^{-1}\) for \(a\ne j\), \(\|U_{jj}\|_{(1)}\le C\);*

*(c) \(\|(2\lambda_j)^{-1/2}\|_{(1)}\le Cj^{-1/2}\) for \(j\le N\).*

*Proof.* The min–max principle gives \(|\lambda_j^2-j^2|\le\tau_*\), so \(|\lambda_j-j|\le\tau_*/j\). The eigenvalues are simple, \(|\lambda_j^2-a^2|,|\lambda_j^2-\lambda_a^2|\ge\frac12|j^2-a^2|\) for \(a\ne j\), and \(\lambda_j,\psi_j\) are real analytic in \(v\) in a neighbourhood of \(\mathcal V_N\).

*An \(\ell^2\) bound.* From \((\lambda_j^2-a^2)U_{aj}=\langle\varphi_a,V^{(N)}\psi_j\rangle\) we get \(|U_{aj}|\le\bar u_{aj}:=2\tau_*/|a^2-j^2|\) for \(a\ne j\); let \(\bar u_{jj}=1\). As \(\sum_{a\ne j}|a^2-j^2|^{-1}\le\frac{41}{48}\), \(\sum_a\bar u_{aj}\le1+2\tau_*\) and \(0\le1-U_{jj}^2=\sum_{a\ne j}U_{aj}^2\le4\tau_*^2\). The matrix \(W_{ab}=\langle\varphi_a,V^{(N)}\varphi_b\rangle\) satisfies

\[ \partial_{v_i}W_{ab}=\mathbf 1_{\{a+b=2i\}}-\mathbf 1_{\{|a-b|=2i\}},\qquad\sum_ii\,|\partial_{v_i}W_{ab}|\le\tfrac{a+b}2+\tfrac{|a-b|}2=\max(a,b), \tag{2.3}\]

since \(2\sin ax\sin bx=\cos(a-b)x-\cos(a+b)x\) and \(\int_0^\pi\cos2ix\cos mx\,dx=\frac\pi2\mathbf 1_{\{|m|=2i\}}\) for \(m\in\mathbb Z\), \(i\ge1\). Let \(W^1_{ab}=\langle\varphi_a,V_1\varphi_b\rangle\), \(W^\kappa_{ab}=\sum_{i\le N}\kappa_i|\partial_{v_i}W_{ab}|\), and

\[ s_{aj}=\sum_b\bar u_{bj}\bigl(|W^1_{ab}|+W^\kappa_{ab}\bigr). \]

Then \(|\langle\varphi_a,V^{(N)}\psi_j\rangle|\le s_{aj}\) for all \(v\). The \(\ell^2\)-norm of \(a\mapsto|W^1_{ab}|\) is \(\|V_1\varphi_b\|_{L^2}\le\|V_1\|_\infty\), and the \(\ell^1\)-norm of \(a\mapsto W^\kappa_{ab}\) is at most \(2\sum_i\kappa_i\) (for given \(b,i\) there are at most two \(a\)). Hence \(\|s_{\cdot j}\|_{\ell^2}\le\tau_*(1+2\tau_*)\). It follows that

\[ |U_{aj}|\le\tilde u_{aj}:=\frac{2s_{aj}}{|a^2-j^2|}\ (a\ne j),\quad\tilde u_{jj}:=1;\qquad\sum_{a\ne j}\max(a,j)\,\tilde u_{aj}\le2\sum_{a\ne j}\frac{s_{aj}}{|a-j|}\le C\tau_* . \tag{2.4}\]

(a) By first order perturbation theory \(\partial_{v_i}(\lambda_j^2-v_j)=\sum_{a,b}(U_{aj}U_{bj}-\delta_{aj}\delta_{bj})\partial_{v_i}W_{ab}\) for \(j\le N\), because \(\partial_{v_i}W_{jj}=\delta_{ij}\) by (2.3) with \(i\ge1\). Since \(\partial_{v_i}W_{ab}\) does not depend on \(v\), (2.3) and (2.4) give

\[ \sum_ii\sup|\partial_{v_i}(\lambda_j^2-v_j)|\le j\sum_{a\ne j}\tilde u_{aj}^2+2\sum_{a\ne j}\max(a,j)\tilde u_{aj}+\sum_{a,b\ne j}\max(a,b)\tilde u_{aj}\tilde u_{bj}\le C\tau_* . \]

As \(\partial_{\tilde v_i}(\lambda_j-\tilde v_j)=\frac i{\lambda_j}\partial_{v_i}(\lambda_j^2-v_j)+\delta_{ij}\bigl(\frac j{\lambda_j}-1\bigr)\), (a) follows if \(\tau_*\) is small. (By (2.4) with \(\sum_{a\neq j}|a-j|^{-2}\le\frac{\pi^2}3\) one sees that \(\tau_0=\frac1{150}\) is possible.)

(b) The first bound is clear. From \(\partial_{v_i}\psi_j=\sum_{b\ne j}\psi_b\langle\psi_b,(\partial_{v_i}V^{(N)})\psi_j\rangle(\lambda_j^2-\lambda_b^2)^{-1}\) and (2.3)

\[ \sum_i2i\sup|\partial_{v_i}U_{aj}|\le\sum_{b\ne j}\tilde u_{ab}\frac{2}{|j^2-b^2|}\sum_{c,d}\tilde u_{cb}\tilde u_{dj}\,2\max(c,d). \]

As \(\max(c,d)\le\max(c,b)+\max(d,j)\), the sum over \(c,d\) is at most \(C(b+j)\) by (2.4). So the right hand side is at most \(C\sum_{b\ne j}\tilde u_{ab}|j-b|^{-1}\). For \(a=j\) this is \(\le C\). For \(a\ne j\) the term \(b=a\) is \(|j-a|^{-1}\). For the others we use \(\tilde u_{ab}\le C|a-b|^{-1}(a+b)^{-1}\) and \(\frac1{|a-b||b-j|}\le\frac1{|a-j|}\bigl(\frac1{|a-b|}+\frac1{|b-j|}\bigr)\), and get at most \(\frac C{|a-j|}\sum_b\frac1b\bigl(\frac1{|a-b|}+\frac1{|b-j|}\bigr)\le\frac C{|a-j|}\).

(c) \(\partial_{\tilde v_i}(2\lambda_j)^{-1/2}=-\frac12(2\lambda_j)^{-1/2}\lambda_j^{-1}\partial_{\tilde v_i}\lambda_j\), and \(\sum_i\sup|\partial_{\tilde v_i}\lambda_j|\le2\) by (a). ∎

The condition \(U_{jj}>0\) is equivalent to \(\psi_j'(0)>0\): for the potentials \(\tau V^{(N)}\), \(0\le\tau\le1\), both numbers are different from \(0\) and depend continuously on \(\tau\), and for \(\tau=0\) they have the same sign.

### 2.2 The nonlinearity

Let \(q\in\mathbb C^N\), and let \(\bar q\) be treated as an independent variable. Put

\[ y=\sum_{j\le N}(2\lambda_j)^{-1/2}(q_j+\bar q_j)\psi_j,\qquad P^{(N)}(q,\bar q)=\mu\int_0^\pi G(y)\,dx,\qquad G(y)=\sum_{p=2}^{p_{\max}}g_py^{2p}. \]

For multi-indices \(\gamma=(\alpha,\alpha')\in\mathbb N_0^N\times\mathbb N_0^N\) let \(q^\gamma=\prod_jq_j^{\alpha_j}\bar q_j^{\alpha'_j}\), \(d_j(\gamma)=\alpha_j+\alpha_j'\), \(|\gamma|=\sum_jd_j(\gamma)\), \(\Pi(\gamma)=\prod_jj^{d_j(\gamma)}\). \(P^{(N)}=\sum_\gamma P_\gamma q^\gamma\) is a polynomial with \(|\gamma|\in\{4,6,\dots,2p_{\max}\}\), and it is real, i.e. \(P_{(\alpha',\alpha)}=\overline{P_{(\alpha,\alpha')}}\).

**Lemma 2.2.** *For \(\rho\ge1\) there is a constant \(C(\rho,p_{\max})\) such that for all \(N\), \(k\le N\) and \(i=0,1\)*

\[ k^{4-i}\sum_\gamma d_k(\gamma)\,\|P_\gamma\|_{(i)}\,\rho^{|\gamma|-2}\,\Pi(\gamma)^{-3/2}\le C(\rho,p_{\max})\,|\mu| . \]

*Proof.* \(P^{(N)}\) is the sum over \(p\) and \(j_1,\dots,j_{2p}\) of \(\mu g_p\prod_l(2\lambda_{j_l})^{-1/2}(q_{j_l}+\bar q_{j_l})\int\psi_{j_1}\cdots\psi_{j_{2p}}dx\). By (2.2) and Lemma 2.1(c) it suffices to show, with \(C\) depending on \(p\), that for \(i=0,1\)

\[ S_i(k)=\sum_{j_2,\dots,j_{2p}}\Bigl\|\int\psi_k\psi_{j_2}\cdots\psi_{j_{2p}}dx\Bigr\|_{(i)}\prod_{l\ge2}j_l^{-2}\le Ck^{-2+i}: \]

the factor \(k^{-3/2}k^{-1/2}\) comes from \(\Pi(\gamma)^{-3/2}\) and \((2\lambda_k)^{-1/2}\), and \(4-i-2-2+i=0\).

We need the following sums. By Lemma 2.1(b), for all \(a\), and in the same way with \(a\) and \(j\) interchanged,

\[ \sum_j\|U_{aj}\|_{(0)}j^{-2}\le Ca^{-2},\qquad\sum_j\|U_{aj}\|_{(1)}j^{-2}\le Ca^{-1},\qquad\sum_j\|U_{aj}\|_{(0)}j^{-1}\le Ca^{-1}: \tag{2.5}\]

consider separately \(j<\frac a2\), \(\frac a2\le j\le2a\) and \(j>2a\). (In the second sum the three parts are \(\le Ca^{-1}\), \(Ca^{-2}\log(2a)\), \(Ca^{-2}\).)

We insert \(\psi_j=\sum_aU_{aj}\varphi_a\). Let \(s(a)=\int_0^\pi\varphi_{a_1}\cdots\varphi_{a_{2p}}dx\); \(|s(a)|\le\pi\), and \(s(a)=0\) unless \(\pm a_1\pm\dots\pm a_{2p}=0\) for some choice of the signs, since a product of an even number of sines is a combination of the functions \(\cos(\pm a_1\pm\dots\pm a_{2p})x\). So, if \(s(a)\ne0\), each \(a_l\) is determined by the others up to \(2^{2p-1}\) possibilities, and \(a_l\ge a_1/(2p-1)\) for some \(l\ge2\).

\(i=0\): By (2.5) \(S_0(k)\le C\sum_{a_1}\|U_{a_1k}\|_{(0)}\sum_{a_2,\dots,a_{2p}}|s(a)|\prod_{l\ge2}a_l^{-2}\). The inner sum is at most \(Ca_1^{-2}\), and by (2.5) \(S_0(k)\le Ck^{-2}\).

\(i=1\): By (2.2) one factor is measured in \(\|\cdot\|_{(1)}\) and the others in \(\|\cdot\|_{(0)}\). (The derivatives \(\partial_{v_i}\psi_j\) belong to \(L^2(0,\pi)\) and the other factors are bounded functions, so the expansion of the differentiated factor in the \(\varphi_a\) may be inserted.) If this factor is \(\psi_k\), we get \(C\sum_{a_1}\|U_{a_1k}\|_{(1)}a_1^{-2}\le Ck^{-1}\). If it is \(\psi_{j_2}\), say, we get \(C\sum_{a_1}\|U_{a_1k}\|_{(0)}\,t(a_1)\) with \(t(a_1)=\sum_{a_2,\dots,a_{2p}}|s(a)|\,a_2^{-1}\prod_{l\ge3}a_l^{-2}\). In the terms with \(a_2\ge a_1/(2p-1)\) we sum over \(a_3,\dots,a_{2p}\), and in those with \(a_l\ge a_1/(2p-1)\), \(l\ge3\), we use \(a_2^{-1}\le1\) and \(\sum_{a\ge a_1/(2p-1)}a^{-2}\le Ca_1^{-1}\); in both cases \(a_2\) is determined by the others up to a bounded number of possibilities. So \(t(a_1)\le Ca_1^{-1}\), and by (2.5) the sum over \(a_1\) is at most \(Ck^{-1}\). ∎

In Lemma 2.2 the gain of the factor \(k^{-1}\) (for \(i=0\)) in comparison with the Schrödinger equation expresses that the nonlinearity of the wave equation is smoothing of order one in the variables \(q_j\).

## 3. A normal form without small divisors

### 3.1 The statement

\(N\) is fixed in this section, all constants are independent of \(N\). We use the notation of Section 2.2. The equations of a Hamiltonian \(H(q,\bar q)\) are \(\mathrm i\dot q_j=\partial_{\bar q_j}H\), \(-\mathrm i\dot{\bar q}_j=\partial_{q_j}H\), i.e. \(\dot x=\{x,H\}\) with

\[ \{A,B\}=-\mathrm i\sum_j\bigl(\partial_{q_j}A\,\partial_{\bar q_j}B-\partial_{\bar q_j}A\,\partial_{q_j}B\bigr). \]

For \(\gamma=(\alpha,\alpha')\) let

\[ p(\gamma)=\sum_jj(\alpha_j'-\alpha_j),\qquad D_\gamma=\sum_j(\alpha'_j-\alpha_j)\lambda_j,\qquad\{\mathcal N,q^\gamma\}=-\mathrm iD_\gamma q^\gamma\ \text{ for }\mathcal N=\sum_j\lambda_jq_j\bar q_j . \]

\(\gamma\) is called *fast* if \(|p(\gamma)|\ge\frac14|\gamma|\). By Lemma 2.1(a) \(|D_\gamma-p(\gamma)|\le\frac1{10}|\gamma|\). So for fast \(\gamma\)

\[ \operatorname{sgn}D_\gamma=\operatorname{sgn}p(\gamma),\qquad|D_\gamma|\ge\tfrac12|p(\gamma)|\qquad\text{on }\mathcal V_N . \tag{3.1}\]

We do not remove the fast monomials. The *normalization flow* of Treschev (see Section 9), which is a flow in the space of Hamiltonians, makes them small for large \(|p(\gamma)|\) already after the time \(1\), and this is all we need: *after the transformation the coefficients contain the factor \(e^{-|p(\gamma)|/4}\).*

**Proposition 3.1.** *There is an absolute constant \(\varepsilon_1>0\) such that the following holds for every \(\rho\ge1\). Let \(P=\sum_{|\gamma|\ge4}P_\gamma q^\gamma\) be a real series with coefficients in \(C^1(\mathcal V_N)\) and*

\[ \max_{i=0,1}\ \sup_kk^{4-i}\sum_\gamma d_k(\gamma)\|P_\gamma\|_{(i)}\,\rho^{|\gamma|-2}\Pi(\gamma)^{-3/2}\le\varepsilon\le\varepsilon_1 . \tag{3.2}\]

*Then there is for every \(v\in\mathcal V_N\) a real analytic symplectic map \(\Xi=\mathrm{id}+\xi\), defined on \(\{|q_j|,|\bar q_j|\le e^{-7}\rho j^{-3/2}\}\), such that \((\mathcal N+P)\circ\Xi=\mathcal N+P'\) with a real series \(P'=\sum_{|\gamma|\ge4}P'_\gamma q^\gamma\), and for \(i=0,1\), \(k\le N\)*

\[ k^{4-i}\sum_\gamma d_k(\gamma)\,\|P'_\gamma\|_{(i)}\,(e^{-6}\rho)^{|\gamma|-2}\,e^{|p(\gamma)|/4}\,\Pi(\gamma)^{-3/2}\le2\varepsilon , \tag{3.3}\]

\[ \sum_\gamma\|\xi_{k,\gamma}\|_{(0)}\,(e^{-7}\rho)^{|\gamma|}\,\Pi(\gamma)^{-3/2}\le\rho\,\varepsilon\,k^{-5/2}, \tag{3.4}\]

*where \(\xi_k=\sum_\gamma\xi_{k,\gamma}q^\gamma\) is the \(q_k\)-component of \(\xi\); the \(\bar q_k\)-component is obtained by complex conjugation.*

### 3.2 The flow in the space of Hamiltonians

*Proof of Proposition 3.1.* We look for a family \(P(t)=\sum_\gamma P_\gamma(t)q^\gamma\), \(0\le t\le1\), with \(P(0)=P\) and

\[ \frac d{dt}(\mathcal N+P(t))=\{\mathcal N+P(t),F(t)\},\qquad F(t)=-\mathrm i\sum_{\gamma\text{ fast}}\operatorname{sgn}(D_\gamma)P_\gamma(t)q^\gamma. \tag{3.5}\]

\(F(t)\) is real if \(P(t)\) is, since \(D_{(\alpha',\alpha)}=-D_{(\alpha,\alpha')}\). By (3.1) the signs do not depend on \(v\). As \(\{\mathcal N,F\}=-\sum_{\rm fast}|D_\gamma|P_\gamma q^\gamma\), (3.5) means

\[ \frac d{dt}P_\gamma=-\mathbf 1_{\{\gamma\text{ fast}\}}|D_\gamma|P_\gamma+\{P,F\}_\gamma . \tag{3.6}\]

All \(\gamma\) have \(|\gamma|\ge4\), and a bracket of monomials of degrees \(r_1,r_2\ge4\) has the degree \(r_1+r_2-2>\max(r_1,r_2)\). So for \(|\gamma|=r\) the bracket in (3.6) contains only finitely many coefficients, of degrees \(<r\), and (3.6) can be solved degree by degree: it is a linear equation for \(P_\gamma\) with a known inhomogeneity. The solutions are \(C^1\) functions of \(v\).

*Estimate.* Let \(i\in\{0,1\}\), \(w_\gamma(t)=(e^{-6t}\rho)^{|\gamma|-2}e^{t|p(\gamma)|/4}\) and

\[ \tilde P_\gamma=\sup_{0\le t\le1}w_\gamma(t)\|P_\gamma(t)\|_{(i)},\qquad\mathbf n_k(a)=k^{4-i}\sum_\gamma d_k(\gamma)\,a_\gamma\,\Pi(\gamma)^{-3/2},\quad\mathbf n(a)=\sup_k\mathbf n_k(a)\quad(a_\gamma\ge0). \]

*Duhamel's formula.* For \(0\le s\le t\le1\) we have

\[ w_\gamma(t)\,\bigl\|e^{-(t-s)|D_\gamma|\mathbf 1_{\rm fast}}\bigr\|_{(i)}\le e^{-(t-s)|\gamma|}\,w_\gamma(s). \tag{3.7}\]

Indeed, let \(\tau=t-s\); note \(|\gamma|-2\ge\frac12|\gamma|\). If \(\gamma\) is not fast, then \(w_\gamma(t)/w_\gamma(s)\le e^{-3\tau|\gamma|+\tau|\gamma|/16}\). If \(\gamma\) is fast, then by (3.1) and \(\sum_i\sup|\partial_{\tilde v_i}D_\gamma|\le\frac{17}{16}|\gamma|\) (Lemma 2.1(a)) the norm of the exponential is at most \(e^{-\tau|p(\gamma)|/2}(1+2\tau|\gamma|)\), and the left side divided by \(w_\gamma(s)\) is at most \(e^{-3\tau|\gamma|+\tau|p|/4-\tau|p|/2}(1+2\tau|\gamma|)\le e^{-3\tau|\gamma|+2\tau|\gamma|}\).

If \(q^{\gamma'}\) contains \(q_l\) and \(q^{\gamma''}\) contains \(\bar q_l\) (or conversely) and \(q^\gamma=q^{\gamma'}q^{\gamma''}/(q_l\bar q_l)\), then \(|\gamma|-2=(|\gamma'|-2)+(|\gamma''|-2)\), \(p(\gamma)=p(\gamma')+p(\gamma'')\), so \(w_\gamma(s)\le w_{\gamma'}(s)w_{\gamma''}(s)\). The coefficient of \(q^\gamma\) in \(\{q^{\gamma'},q^{\gamma''}\}\) which comes from the index \(l\) in the bracket is at most \(d_l(\gamma')d_l(\gamma'')\) in absolute value. As \(\|F_\gamma\|_{(i)}\le\|P_\gamma\|_{(i)}\), (3.6), (3.7) and \(\int_0^te^{-(t-s)|\gamma|}ds\le|\gamma|^{-1}\) imply

\[ \tilde P_\gamma\le\rho^{|\gamma|-2}\|P_\gamma\|_{(i)}+\frac1{|\gamma|}\sum_l\ \sum_{\gamma',\gamma''}d_l(\gamma')d_l(\gamma'')\,\tilde P_{\gamma'}\tilde P_{\gamma''}, \tag{3.8}\]

where the inner sum is over the pairs which produce \(\gamma\) by removing \(q_l\bar q_l\).

*Summation.* For \(r\ge2\) let \(u_r=\mathbf n(\tilde P\mathbf 1_{\{|\gamma|\le r\}})\), so \(u_2=0\). We insert (3.8) into the definition of \(\mathbf n_k\). In (3.8) we have \(\Pi(\gamma)^{-3/2}=\Pi(\gamma')^{-3/2}\Pi(\gamma'')^{-3/2}l^3\), \(d_k(\gamma)\le d_k(\gamma')+d_k(\gamma'')\) and \(|\gamma|=|\gamma'|+|\gamma''|-2\), so \(|\gamma'|,|\gamma''|\le|\gamma|-2\). In the terms with \(d_k(\gamma')\) we sum first over \(\gamma''\): since \(4-i\ge3\),

\[ \sum_{|\gamma''|\le r-2}l^3d_l(\gamma'')\tilde P_{\gamma''}\Pi(\gamma'')^{-3/2}\le l^{3-(4-i)}\,u_{r-2}\le u_{r-2}, \]

then over \(l\), using \(\sum_ld_l(\gamma')=|\gamma'|\le|\gamma|\), and then over \(\gamma'\). In the terms with \(d_k(\gamma'')\) the roles are interchanged. The result is

\[ u_r\le\varepsilon+2u_{r-2}^2\qquad(r\ge4). \]

By induction \(u_r\le2\varepsilon\) for all \(r\), if \(\varepsilon\le\frac18\). For \(r\to\infty\) and \(t=1\) this is (3.3) with \(P'=P(1)\).

### 3.3 The transformation

By (3.3), which holds for all \(t\in[0,1]\) with \(w_\gamma(t)\ge(e^{-6}\rho)^{|\gamma|-2}\) in place of the weight, the series \(P(t)\) and \(F(t)\) converge for \(|q_j|,|\bar q_j|\le e^{-6}\rho j^{-3/2}\). Let \(r_0=e^{-6}\rho\) and \(R=e^{-7}\rho\). For power series \(f=\sum_\gamma f_\gamma q^\gamma\) (for fixed \(v\), or with \(\|f_\gamma\|=\|f_\gamma\|_{(0)}\)) let \(|f|_R=\sum_\gamma\|f_\gamma\|R^{|\gamma|}\Pi(\gamma)^{-3/2}\); this norm is submultiplicative, and \(|q_j|_R=Rj^{-3/2}\). Let \(X_k(t)=-\mathrm i\partial_{\bar q_k}F(t)\), \(\bar X_k(t)=\mathrm i\partial_{q_k}F(t)\). If \(\eta=(\eta_j,\bar\eta_j)\) are power series with \(|q_j+\eta_j|_R,|\bar q_j+\bar\eta_j|_R\le r_0j^{-3/2}\), then by (3.3) with \(i=0\)

\[ |X_k(t)\circ(\mathrm{id}+\eta)|_R\le\sum_\gamma d_k(\gamma)\|F_\gamma(t)\|r_0^{|\gamma|-1}\Pi(\gamma)^{-3/2}k^{3/2}\le2\varepsilon r_0k^{-5/2}, \tag{3.9}\]

and the same for \(\bar X_k\). If \(\sup_jj^{3/2}|\eta_j|_R\le R\) and the same holds for \(\bar\eta_j\) and for a second family \(\eta'\), then, since \(2R=\frac2er_0\) and \(|\gamma|(2/e)^{|\gamma|-2}\le C\), the same estimate gives \(|X_k\circ(\mathrm{id}+\eta)-X_k\circ(\mathrm{id}+\eta')|_R\le C\varepsilon k^{-5/2}\sup_jj^{3/2}\max(|\eta_j-\eta'_j|_R,|\bar\eta_j-\bar\eta_j'|_R)\). Hence for \(\varepsilon\le\varepsilon_1\) the integral equation

\[ x(\tau)=\mathrm{id}+\int_\tau^1X_{F(s)}(x(s))\,ds,\qquad0\le\tau\le1, \]

has a unique solution \(x(\tau)=\mathrm{id}+\eta(\tau)\) with \(|\eta_k(\tau)|_R,|\bar\eta_k(\tau)|_R\le2\varepsilon r_0k^{-5/2}\) (contraction principle; \(2\varepsilon r_0\le R\)). It solves \(\frac{dx}{d\tau}=-X_{F(\tau)}(x)\), \(x(1)=\mathrm{id}\). We put \(\Xi=x(0)\); this gives (3.4). \(\Xi\) is symplectic as the solution map of Hamiltonian equations (with a Hamiltonian which depends on time), and it is real. Finally

\[ \frac d{d\tau}\Bigl[(\mathcal N+P(\tau))(x(\tau))\Bigr]=\{\mathcal N+P(\tau),F(\tau)\}(x(\tau))-\{\mathcal N+P(\tau),F(\tau)\}(x(\tau))=0, \]

so \((\mathcal N+P(0))(\Xi(q))=(\mathcal N+P(1))(q)\). ∎

*Remark.* The equation (3.5) is the one of Treschev's normalization flow, restricted to the fast monomials: \(\frac{dH}{dt}=\{H,F\}\), where \(F\) is chosen such that the linear part of the equation damps each fast monomial by the factor \(e^{-t|D_\gamma|}\). In finite dimension the flow is considered for \(t\to\infty\), and the domain shrinks. Here a fixed time is sufficient. (A complete elimination of the fast terms by infinitely many steps would be the more usual way, but brackets of slow and fast terms reproduce fast terms with an unbounded number of factors, and we do not know whether it converges.) Terms with \(|p(\gamma)|\) of order one, which remain, are harmless for the KAM theorem of Section 4: their divisors are not small, or are treated there like the others.

## 4. A KAM theorem with classes of indices

This section is independent of Sections 2 and 3. Throughout it \(s=\frac1{1000}\), \(\Lambda=\{1,\dots,N\}\), \(I_j>0\) for \(j\in\Lambda\). \(C\) denotes absolute constants, which may change from line to line.

### 4.1 Monomials

Let \(0<\varsigma\le1\) (the *scale*). The phase space is \(\mathbb C^{2N}\) with the independent variables \(z_j,\bar z_j\) \((j\in\Lambda)\); a point is called *real* if \(\bar z_j\) is the complex conjugate of \(z_j\) for all \(j\). We put

\[ y_j=\varsigma^{-1}(z_j\bar z_j-1),\qquad\{F,G\}=\sum_{k\in\Lambda}\frac{\mathrm i\varsigma}{I_k}\bigl(\partial_{z_k}F\,\partial_{\bar z_k}G-\partial_{\bar z_k}F\,\partial_{z_k}G\bigr). \tag{4.1}\]

The Hamiltonian equations of \(F\) are \(\dot x=\{x,F\}\), \(x\) any function on the phase space. In the coordinates \((\theta,y)\) given by \(z_j=(1+\varsigma y_j)^{1/2}e^{\mathrm i\theta_j}\), \(\bar z_j=(1+\varsigma y_j)^{1/2}e^{-\mathrm i\theta_j}\) we have \(\{F,G\}=\sum_kI_k^{-1}(\partial_{\theta_k}F\partial_{y_k}G-\partial_{y_k}F\partial_{\theta_k}G)\), so that these are the equations \(\dot\theta_k=I_k^{-1}\partial_{y_k}F\), \(\dot y_k=-I_k^{-1}\partial_{\theta_k}F\). We do not use the angles in the proof, because monomials in \(z,\bar z\) are better adapted to high modes.

For \(\mu=(l,m)\in\mathbb Z^\Lambda\times\mathbb N_0^\Lambda\) let

\[ e_\mu=z^{(l)}y^m,\quad z^{(l)}=\prod_{l_j>0}z_j^{l_j}\prod_{l_j<0}\bar z_j^{|l_j|},\qquad d_j(\mu)=|l_j|+2m_j,\quad|\mu|=\sum_jd_j(\mu),\quad\operatorname{supp}\mu=\{j:d_j(\mu)\ge1\}. \]

\(l\) is the *charge vector* of \(e_\mu\); \(|l|=\sum_j|l_j|\), \(|m|=\sum_jm_j\). For \(a,b\in\mathbb N_0\) we have \(z_j^a\bar z_j^b=z_j^{(a-b)}(1+\varsigma y_j)^{\min(a,b)}\) (\(z^{(r)}=\bar z^{|r|}\) for \(r<0\)). Hence every polynomial in \(z,\bar z\) is a linear combination of the \(e_\mu\), and

\[ e_\mu e_{\mu'}=z^{(l+l')}\,y^{m+m'}\prod_j(1+\varsigma y_j)^{c_j},\qquad c_j=\tfrac12\bigl(|l_j|+|l_j'|-|l_j+l_j'|\bigr). \tag{4.2}\]

With the unit vectors \(\mathbf e_k\) and \(l_k^\pm=\max(\pm l_k,0)\) we have

\[ \{y_k,e_\mu\}=-\frac{\mathrm i}{I_k}l_ke_\mu,\qquad\{z_k,e_\mu\}=\frac{\mathrm i}{I_k}\bigl(m_kz_k\,e_{l,m-\mathbf e_k}+\varsigma l_k^-\,e_{l+\mathbf e_k,m}\bigr),\qquad\{\bar z_k,e_\mu\}=-\frac{\mathrm i}{I_k}\bigl(m_k\bar z_k\,e_{l,m-\mathbf e_k}+\varsigma l_k^+\,e_{l-\mathbf e_k,m}\bigr). \tag{4.3}\]

*Series.* We consider series \(F=\sum_\mu F_\mu e_\mu\). The coefficients \(F_\mu\) are elements of a commutative Banach algebra \(\mathcal A\) of continuous functions of a parameter, whose norm satisfies \(\|f\|\ge\sup|f|\), \(\|fh\|\le\|f\|\|h\|\), \(\|1\|=1\) (numbers, or functions on a box; see Section 4.4). \(F\) is *real* if \(F_{-l,m}=\overline{F_{l,m}}\); then \(F\) is real at real points. If the series converges absolutely on a set \(\{|z_j|,|\bar z_j|\le1+\epsilon,\ |y_j|\le\epsilon\}\), then the coefficients are determined by the function \(F\): insert \(z_j=(1+\varsigma y_j)^{1/2}e^{\mathrm i\theta_j}\), \(\bar z_j=(1+\varsigma y_j)^{1/2}e^{-\mathrm i\theta_j}\); the \(l\)-th Fourier coefficient with respect to \(\theta\) is \(\prod_j(1+\varsigma y_j)^{|l_j|/2}\sum_mF_{l,m}y^m\).

### 4.2 Classes, weights and norms

*Classes.* Let \(\mathcal C\) be an abelian group and \(c:\mathbb Z^\Lambda\to\mathcal C\) a homomorphism; the *class* of \(\mu=(l,m)\) and of \(e_\mu\) is \(c(\mu)=c(l)\). For *class functions* \(u,u':\mathcal C\to[0,\infty]\) let \((u*u')(c)=\sum_{c'\in\mathcal C}u(c')u'(c-c')\); \(u^{*q}\) is the \(q\)-fold convolution, \(u^{*0}=\mathbf 1_{\{0\}}\). Inequalities between class functions are meant pointwise. Let \(g:\mathcal C\to[1,\infty)\) with \(g(0)=1\), \(g(c+c')\le g(c)g(c')\), and

\[ \|u\|_g=\sum_{c\in\mathcal C}g(c)u(c),\qquad\text{so that}\quad\|u*u'\|_g\le\|u\|_g\|u'\|_g. \]

*Weights.* Let \(\beta_j\ge1\) \((j\in\Lambda)\), \(\frac12\le\sigma\le1\), \(w_\sigma(\mu)=\prod_j(e^\sigma\beta_j)^{s\,d_j(\mu)}\). We always assume

\[ \varsigma^s\le1-e^{-s}. \tag{4.4}\]

**Lemma 4.1.** *If \(e_\mu e_{\mu'}=\sum_\lambda a_\lambda e_\lambda\), then \(a_\lambda\ge0\), \(\operatorname{supp}\lambda\subset\operatorname{supp}\mu\cup\operatorname{supp}\mu'\) and \(c(\lambda)=c(\mu)+c(\mu')\) if \(a_\lambda\ne0\), and \(\sum_\lambda a_\lambda^sw_\sigma(\lambda)\le w_\sigma(\mu)w_\sigma(\mu')\).*

*Proof.* The first assertions follow from (4.2). Let \(E_j=e^\sigma\beta_j\ge e^{1/2}\). As \(\binom cq^s\le\binom cq\), the sum is at most \(\prod_jE_j^{s(|l_j+l_j'|+2m_j+2m_j')}(1+\varsigma^sE_j^{2s})^{c_j}\). By (4.4) \(E_j^{-2s}+\varsigma^s\le e^{-s}+\varsigma^s\le1\), so \(1+\varsigma^sE_j^{2s}\le E_j^{2s}\), and \(|l_j+l_j'|+2c_j=|l_j|+|l_j'|\). ∎

For \(A\subset\Lambda\) let \(W_k(A)=\max_{j\in A\cup\{k\}}(I_k/I_j)^{s/2}\ge1\), \(W_k(\mu)=W_k(\operatorname{supp}\mu)\). \(W_k(A)\) is nondecreasing in \(A\), and since \(I_k/I_j=(I_k/I_i)(I_i/I_j)\),

\[ W_k(A\cup A')\le W_k(A)W_i(A')\qquad\text{if }i\in A\cup\{k\}. \tag{4.5}\]

*Families.* Let \(\mathcal X=\{z_k,\bar z_k,y_k:k\in\Lambda\}\). To \(x\in\mathcal X\) belong the *site* \(k(x)=k\), the *degree* \(d_x=1,1,2\) and the charge vector \(l_x=\mathbf e_k,-\mathbf e_k,0\) for \(x=z_k,\bar z_k,y_k\). Every monomial \(e_\mu\) is a product of \(\sum_j(|l_j|+m_j)\le|\mu|\) factors from \(\mathcal X\). Let \(\varkappa_k\ge1\) \((k\in\Lambda)\) be given. For a family \(w=(w_x)_{x\in\mathcal X}\) of series \(w_x=\sum_\mu w_{x,\mu}e_\mu\) and for a Hamiltonian \(G=\sum_\mu G_\mu e_\mu\) we define the class functions

\[ [w]_\sigma(c)=\sup_{x\in\mathcal X}\varkappa_k^s\beta_k^{-sd_x}\sum_{\mu:\,c(\mu)-c(l_x)=c}W_k(\mu)\|w_{x,\mu}\|^sw_\sigma(\mu)\quad(k=k(x)), \]

\[ [\![G]\!]_\sigma(c)=\sup_{k\in\Lambda}\varkappa_k^sI_k^{-s}\beta_k^{-2s}\sum_{\mu:\,c(\mu)=c,\ k\in\operatorname{supp}\mu}W_k(\mu)\|G_\mu\|^sw_\sigma(\mu). \tag{4.6}\]

The constant term \(G_0\) does not contribute to \([\![G]\!]\). Both are subadditive (\((\sum a_i)^s\le\sum a_i^s\)) and nondecreasing in \(\sigma\). If the series depend on \(t\) through power series, \(w=\sum_{q\ge0}t^qw^{[q]}\), we *define* \([w]_\sigma=\sum_q[w^{[q]}]_\sigma\), and similarly \([\![\cdot]\!]\); this dominates the value at every \(|t|\le1\) and also \(\int_0^1w(t)dt\).

If \(\|[w]_\sigma\|_g<\infty\), then, because \(s<1\), \(\sum_\mu\|w_{x,\mu}\|\prod_j(e^\sigma\beta_j)^{d_j(\mu)}\le\beta_{k(x)}^{d_x}\|[w]_\sigma\|_g^{1/s}\), and the series converge absolutely on

\[ \mathcal D_\sigma=\{|z_j|,|\bar z_j|\le e^\sigma\beta_j,\ |y_j|\le e^{2\sigma}\beta_j^2\ \ (j\in\Lambda)\}. \]

This is a subset of the phase space \(\mathbb C^{2N}\), \(y_j\) being the function (4.1). Where the \(y_j\) are treated as independent variables (in the proof of Lemma 4.4 and in Section 4.9), \(\mathcal D_\sigma\) is the polydisc in \(\mathbb C^{3N}\) with the same inequalities.

For a Hamiltonian \(F\) let \(X_F=(\{x,F\})_{x\in\mathcal X}\).

**Lemma 4.2.** *Let \(0<\delta\le1\), \(\frac12\le\sigma\), \(\sigma+\delta\le1\). Then \([X_F]_\sigma\le\frac2\delta[\![F]\!]_{\sigma+\delta}\) and \([\![F]\!]_\sigma\le4[X_F]_\sigma\).*

*Proof.* For \(n\in\mathbb N\) we have \(n^s\le\delta^{-1}e^{s\delta n}\), because \((\delta n)^s\le e^{s\delta n}\). For \(x=y_k\) only \(\mu\) with \(k\in\operatorname{supp}\mu\) occur in \(\{y_k,F\}\), and the estimate follows from \(|l_k|^sw_\sigma(\mu)\le\delta^{-1}w_{\sigma+\delta}(\mu)\). For \(x=z_k\), (4.3) and Lemma 4.1 show that \(\{z_k,e_\mu\}\) is a sum of two terms, whose monomials have their supports in \(\operatorname{supp}\mu\) and the class \(c(\mu)+c(\mathbf e_k)\), and whose weights are at most \(I_k^{-s}m_k^s\,w_\sigma(\mu)(e^\sigma\beta_k)^{s-2s}\) and \(I_k^{-s}\varsigma^s|l_k|^sw_\sigma(\mu)(e^\sigma\beta_k)^{-s}\). Multiplication by \(\beta_k^{-s}\) gives the first assertion; \(\bar z_k\) is similar.

Let \(k\in\operatorname{supp}\mu\). If \(l_k\ne0\), then \(I_k^{-1}\|F_\mu\|\le\|\{y_k,F\}_\mu\|\). If \(l_k=0\), then \(m_k\ge1\), and by (4.3) the coefficient of \(\{z_k,F\}\) at \(\mu'=(l+\mathbf e_k,m-\mathbf e_k)\) is \(\frac{\mathrm i}{I_k}m_kF_\mu\): other monomials \(e_{\tilde\mu}\) with the same charge vector \(l\) have \(l_k^-=0\) and contribute to \((l+\mathbf e_k,\tilde m-\mathbf e_k)\) only, and different charge vectors give different charge vectors. As \(w_\sigma(\mu)=(e^\sigma\beta_k)^sw_\sigma(\mu')\), \(W_k(\mu)=W_k(\mu')\), we obtain \([\![F]\!]_\sigma\le(1+e^{s\sigma})[X_F]_\sigma\le4[X_F]_\sigma\). ∎

### 4.3 Substitutions and flows

For a family \(u=(u_x)_{x\in\mathcal X}\) let \(T=\mathrm{id}+u\) be the substitution which replaces every \(x\in\mathcal X\) by \(x+u_x\); \(w\circ T\) is the family \((w_x\circ T)_x\). (At the moment \(z,\bar z,y\) are treated as \(3N\) independent variables in the target of \(T\); in the source, products of monomials are expanded by means of (4.2).)

**Lemma 4.3.** *Let \(0<\delta\le1\), \(\frac12\le\sigma\), \(\sigma+\delta\le1\), and let \(u,w\) be families, possibly depending on \(t\). Then*

\[ [w\circ T]_\sigma\le\sum_{q\ge0}(s\delta)^{-q}\,[u]_\sigma^{*q}*[w]_{\sigma+\delta},\qquad[w\circ T-w]_\sigma\le\sum_{q\ge1}(s\delta)^{-q}\,[u]_\sigma^{*q}*[w]_{\sigma+\delta}. \]

*For the family \(u\triangleright w\), \((u\triangleright w)_x=\sum_\mu u_{x,\mu}\sum_{x'}(e_\mu/x')\,w_{x'}\), where \(x'\) runs through the factors of \(e_\mu\), one has \([u\triangleright w]_\sigma\le(s\delta)^{-1}[w]_\sigma*[u]_{\sigma+\delta}\).*

*Proof.* Consider a monomial \(e_\mu\) of \(w_x\), \(k=k(x)\). In \(e_\mu\circ T\) every factor \(x'\in\mathcal X\) of \(e_\mu\) becomes \(x'+u_{x'}\). We expand: \(e_\mu\circ T\) is the sum over all subsets \(S\) of the set of factors, where in the factors \(x_1,\dots,x_q\) belonging to \(S\) (\(q=\#S\)) the summand \(u_{x_i}\) is chosen. Expanding also the series \(u_{x_i}\) we get products

\[ (e_\mu/x_1\cdots x_q)\cdot\prod_iu_{x_i,\nu_i}e_{\nu_i}. \]

By Lemma 4.1 the sum of the \(s\)-th powers of the coefficients, multiplied by \(w_\sigma\), of the expansion of such a product into monomials is at most \(\|w_{x,\mu}\|^sw_\sigma(\mu)\prod_i(e^\sigma\beta_{k_i})^{-sd_{x_i}}\|u_{x_i,\nu_i}\|^sw_\sigma(\nu_i)\), \(k_i=k(x_i)\in\operatorname{supp}\mu\). The monomials which occur have the class \(c(\mu)+\sum_i(c(\nu_i)-c(l_{x_i}))\), and by (4.5) their weight \(W_k\) is at most \(W_k(\mu)\prod_iW_{k_i}(\nu_i)\). For fixed \(c_i=c(\nu_i)-c(l_{x_i})\) the sum over \(\nu_i\) of \(\beta_{k_i}^{-sd_{x_i}}W_{k_i}(\nu_i)\|u_{x_i,\nu_i}\|^sw_\sigma(\nu_i)\) is at most \([u]_\sigma(c_i)\) (here \(\varkappa\ge1\) is used). The number of the sets \(S\) with \(q\) elements is at most \(\binom{|\mu|}q\le|\mu|^q/q!\le(s\delta)^{-q}e^{s\delta|\mu|}\), and \(e^{s\delta|\mu|}w_\sigma(\mu)=w_{\sigma+\delta}(\mu)\). Summing over \(\mu\) with \(c(\mu)-c(l_x)=c_0\) and taking the supremum over \(x\) we obtain for the terms with \(\#S=q\) the bound

\[ \sum_{c_0+c_1+\dots+c_q=c}(s\delta)^{-q}\,[w]_{\sigma+\delta}(c_0)\prod_i[u]_\sigma(c_i). \]

This proves the first two inequalities. The third one is the estimate of the terms with \(q=1\), with \(u\) in the role of \(w\) and \(w\) in the role of \(u\). If the series depend on \(t\), the powers of \(t\) are carried along as additional summation indices outside the suprema. ∎

A family \(X\) is called a *vector field* if \(\varsigma X_{y_k}=\bar z_kX_{z_k}+z_kX_{\bar z_k}\) for all \(k\) at the points with \(1+\varsigma y_k=z_k\bar z_k\). Then the equations \(\dot x=X_x\), \(x\in\mathcal X\), in \(\mathbb C^{3N}\) leave the set \(\{1+\varsigma y_k=z_k\bar z_k\ \forall k\}\) invariant, i.e. they define a flow on the phase space. \(X_F\) is a vector field in this sense, because \(\{\cdot,F\}\) is a derivation.

For a class function \(f\) with \(\|f\|_g\le\frac14s\delta\) let

\[ \mathcal V_\delta(f)=\sum_{n\ge1}\frac1n\binom{2n-2}{n-1}(s\delta)^{-(n-1)}f^{*n}. \]

The numbers \(\frac1n\binom{2n-2}{n-1}\) are the coefficients of \(\frac12(1-\sqrt{1-4x})=\sum_{n\ge1}\frac1n\binom{2n-2}{n-1}x^n\). Hence \(V=\mathcal V_\delta(f)\) satisfies

\[ V=\sum_{q\ge0}(s\delta)^{-q}V^{*q}*f,\qquad\|V\|_g\le2\|f\|_g, \tag{4.7}\]

for in the ring of formal power series \(X=\frac12(1-\sqrt{1-4x})\) solves \(X=x/(1-X)\), and \(\frac12(1-\sqrt{1-4x})\le2x\) for \(0\le x\le\frac14\).

**Lemma 4.4 (flows).** *Let \(0<\delta\le1\), \(\frac12\le\sigma\), \(\sigma+\delta\le1\), let \(X\) be a vector field and \([X]_{\sigma+\delta}\le f\), \(\|f\|_g\le\frac14s\delta\). For \(|t|\le1\) the flow \(\varphi^t\) of \(X\) is defined on \(\mathcal D_\sigma\) with values in \(\mathcal D_{\sigma+\delta}\), and \(\varphi^t=\mathrm{id}+u(t)\) with a power series \(u\) in \(t\) and \([u]_\sigma\le\mathcal V_\delta(f)\).*

*Proof.* We look for \(u=\sum_{q\ge1}t^qu^{[q]}\) with \(\frac d{dt}u=X\circ(\mathrm{id}+u)\). The coefficient of \(t^q\) on the right depends on \(u^{[1]},\dots,u^{[q]}\) only; so \(u^{[q+1]}=\frac1{q+1}(X\circ(\mathrm{id}+u))^{[q]}\) determines \(u\). Let \(U_n=\sum_{q\le n}[u^{[q]}]_\sigma\), \(U_0=0\), and \(V=\mathcal V_\delta(f)\). If \(U_n\le V\), then by Lemma 4.3, applied with \(u\) truncated at \(q\le n\), and by (4.7) \(U_{n+1}\le\sum_q(s\delta)^{-q}U_n^{*q}*f\le V\). So \([u]_\sigma\le V\). On \(\mathcal D_\sigma\) and for \(|t|\le1\) we get \(|u_x|\le\beta_k^{d_x}\|V\|_g^{1/s}\le\frac12\delta\beta_k^{d_x}\), since \(\|V\|_g\le\frac12s\delta\le1\). As \(e^{d\sigma}+\frac12\delta\le e^{d(\sigma+\delta)}\) for \(d=1,2\), \(\mathrm{id}+u(t)\) maps \(\mathcal D_\sigma\) into \(\mathcal D_{\sigma+\delta}\), where the series \(X\) converge, and it solves the differential equations. ∎

**Lemma 4.5.** *Let \(0<\delta\le1\), \(\frac12\le\sigma\), \(\sigma+4\delta\le1\), and let \(F\) be a Hamiltonian with \([\![F]\!]_{\sigma+4\delta}\le f\), \(\|f\|_g\le\frac18s\delta^2\). Then the flow \(\varphi^t\), \(|t|\le1\), of \(F\) is defined on \(\mathcal D_{\sigma+2\delta}\) with values in \(\mathcal D_{\sigma+3\delta}\), and for every Hamiltonian \(G\) with \(\bigl\|[\![G]\!]_{\sigma+4\delta}\bigr\|_g<\infty\)*

\[ [\![G\circ\varphi^t-G]\!]_\sigma\le\mathcal P_\delta(f)*[\![G]\!]_{\sigma+4\delta},\qquad\mathcal P_\delta(f):=\frac{16}\delta\sum_{q\ge1}(s\delta)^{-q}\,\mathcal V_\delta\bigl(\tfrac2\delta f\bigr)^{*q} \]

*(including the sum over the powers of \(t\)). We have \(\|\mathcal P_\delta(f)\|_g\le C\delta^{-3}\|f\|_g\), and \(\mathcal P_\delta(f)\le\mathcal P_\delta(f')\) if \(f\le f'\).*

*Proof.* By Lemma 4.2 \([X_F]_{\sigma+3\delta}\le\frac2\delta f\), and \(\|\frac2\delta f\|_g\le\frac14s\delta\). Lemma 4.4 with \(\sigma+2\delta\) in place of \(\sigma\) gives \(\varphi^t=\mathrm{id}+u(t)\) and \([u]_{\sigma+2\delta}\le V:=\mathcal V_\delta(\frac2\delta f)\), \(\|V\|_g\le\frac4\delta\|f\|_g\le\frac12s\delta\); the same holds for \(u^-(t)=u(-t)\). The maps \(\varphi^t\) preserve the bracket (4.1). Hence for \(x\in\mathcal X\)

\[ \{x,G\circ\varphi^t\}=\{x\circ\varphi^{-t},G\}\circ\varphi^t=\bigl(\{x,G\}+\{u_x^-,G\}\bigr)\circ\varphi^t, \]

and \(\{u^-_x,G\}=(u^-\triangleright X_G)_x\), since \(\{\cdot,G\}\) is a derivation. So \(X_{G\circ\varphi^t-G}=(X_G\circ\varphi^t-X_G)+(u^-\triangleright X_G)\circ\varphi^t\). By Lemma 4.3 (used twice for the second term, first with \(\sigma+\delta\) in place of \(\sigma\))

\[ [X_{G\circ\varphi^t-G}]_\sigma\le\Bigl(\sum_{q\ge1}(s\delta)^{-q}V^{*q}+\sum_{q\ge0}(s\delta)^{-q-1}V^{*(q+1)}\Bigr)*[X_G]_{\sigma+\delta}=2\sum_{q\ge1}(s\delta)^{-q}V^{*q}*[X_G]_{\sigma+\delta}. \]

With \([X_G]_{\sigma+\delta}\le\frac2\delta[\![G]\!]_{\sigma+4\delta}\) and the second inequality of Lemma 4.2 the estimate follows. (The coefficients of the functions which occur here are determined by the functions, see Section 4.1.) As \(\|V\|_g/(s\delta)\le\frac12\), \(\|\mathcal P_\delta(f)\|_g\le\frac{16}\delta\cdot\frac{2\|V\|_g}{s\delta}\le\frac{128}{s\delta^3}\|f\|_g\). ∎

Real Hamiltonians have real flows: if \(F\) is real, then \(\varphi^t\) maps real points to real points for real \(t\), and \(G\circ\varphi^t\) is real if \(G\) is.

### 4.4 Levels, boxes and small divisors

Fix \(c'\in(0,\frac1{1000}]\) and \(m_0\in\mathbb N\). For \(n\ge0\) let

\[ m_n=4^nm_0,\quad J_n=2^{c'm_n},\quad J_{-1}=2^{c'm_0/4},\qquad\chi_n=2^{-3.9m_n},\quad K_n=2^{m_n/20},\quad\delta_n=2^{-n-13}, \]

\[ \sigma_0=1,\quad\sigma_{n+1}=\sigma_n-804\,\delta_n,\qquad\rho_n^s=2^{-m_n/10},\quad\varsigma_n^s=2^{-m_n/30},\qquad D=\frac4{15sc'}. \]

(\(J_n\) are real numbers.) Then \(J_n/J_{n-1}=2^{\frac34c'm_n}\) for all \(n\ge0\), \(\varsigma_{n+1}=\rho_n\varsigma_n\), \(\sigma_n\ge1-\frac{804}{4096}\ge\frac34\), and

\[ (J_n/J_{n-1})^{sD}=2^{m_n/5}. \tag{4.8}\]

"\(m_0\) large" means \(m_0\ge m_*\) with a number \(m_*\) which depends only on \(c'\). If \(C,C'>0\) depend only on \(c'\) and \(a>0\) is an absolute constant, then \(C2^{C'n}\le2^{am_n}\) for all \(n\ge0\), if \(m_0\) is large. This is used finitely often.

*Classes and weights of level \(n\).* For \(l\in\mathbb Z^\Lambda\) let \(l_{\rm low}=(l_j)_{j\le J_n}\), \(p(l)=\sum_jjl_j\), and

\[ c_n(l)=\Bigl(l_{\rm low},\ \sum_{j>J_n}l_j,\ \sum_{j>J_n}jl_j\Bigr),\qquad g_n(l)=\Bigl(1+\frac{|p(l)|}{J_{n-1}}\Bigr)^{sD},\qquad\beta_{n,j}=\max\Bigl(1,\frac j{J_{n-1}}\Bigr)^D. \]

\(c_n\) is a homomorphism into \(\mathcal C_n=\mathbb Z^{\{j\in\Lambda:j\le J_n\}}\times\mathbb Z^2\). \(p(l)\) is a function of the class \(c_n(l)\); so \(g_n\) is a function on \(\mathcal C_n\) (extended to elements which are no classes by the same formula with \(p(c)=\sum_{j\le J_n}jc_j+c''\), \(c''\) the last component), \(g_n(0)=1\), and \(g_n(c+c')\le g_n(c)g_n(c')\). \(c_{n+1}(l)\) determines \(c_n(l)\).

*Boxes.* Let \(v^0\in\mathbb R^\Lambda\), \(0<\tau_j\le2^{-m_0}\), \(B_0=\prod_j[v_j^0-\tau_j,v_j^0+\tau_j]\), and let \(v\) be uniformly distributed in \(B_0\). We assume

\[ \tau_j\ge\tfrac122^{-m_n}\qquad\text{for all }j\in\Lambda\text{ and }n\ge0\text{ with }j\le J_n. \tag{4.9}\]

Let \(h_{n,j}=\tau_j2^{-i}\), \(i\ge0\) the smallest integer with \(\tau_j2^{-i}\le2^{-m_n}\). Dividing the sides of \(B_0\) into intervals of length \(2h_{n,j}\) we get the boxes of generation \(n\); those of generation \(n+1\) refine those of generation \(n\). \(B_n(v)\) is the box of generation \(n\) containing \(v\) (for almost every \(v\)), \(\mathfrak F_n\) the \(\sigma\)-algebra generated by these boxes. We have

\[ h_{n,j}\le2^{-m_n}\ (j\in\Lambda),\qquad h_{n,j}\ge\tfrac122^{-m_n}\ (j\le J_n). \]

*Norms of level \(n\).* For a box \(B\) and \(\vartheta>0\) let \(\|f\|_{B,\vartheta}=\sup_B|f|+\vartheta\sum_{i\in\Lambda}\sup_B|\partial_{v_i}f|\). We use the class functions (4.6) with the classes \(c_n\), the weights \(\beta_{n,j}\), the scale \(\varsigma=\varsigma_n\), in two versions: \([\![G]\!]^{(0)}\) with \(\varkappa_k=k\) and the coefficient norm \(\sup_B|f|\), and \([\![G]\!]^{(1)}\) with \(\varkappa_k=1\) and the coefficient norm \(\|f\|_{B,\vartheta}\). Let

\[ [\![G]\!]_{n,\sigma}=[\![G]\!]_\sigma^{(0)}+[\![G]\!]_\sigma^{(1)}\ \text{ with }B=B_n,\ \vartheta=2^{-m_n};\qquad[\![G]\!]'_{n,\sigma}\ \text{ the same with }B=B_{n+1}\subset B_n,\ \vartheta=2^{-m_{n+1}}. \]

(Classes and weights are those of level \(n\) in both cases.) Obviously \([\![G]\!]'_{n,\sigma}\le[\![G]\!]_{n,\sigma}\). (4.4) holds for \(\varsigma_n\) if \(m_0\) is large. Lemma 4.5 holds for the sums \([\![\cdot]\!]_{n,\sigma}\), \([\![\cdot]\!]_{n,\sigma}'\): if \([\![F]\!]_{\sigma+4\delta}\le f\), then \([\![F]\!]^{(i)}_{\sigma+4\delta}\le f\) for \(i=0,1\), and we add the two estimates.

*Small divisors.* A vector \(l\in\mathbb Z^\Lambda\) is called *\(n\)-admissible* if \(l\ne0\) and \(\sum_{j>J_n}|l_j|\le2\). For \(c\in\mathcal C_n\) let \(\mathcal L_n(c)\) be the set of all \(n\)-admissible \(l\) with \(c_n(l)=c\). The first component of \(c\) is denoted by \(c_{\rm low}\); so \(l_{\rm low}=c_{\rm low}\) for all \(l\in\mathcal L_n(c)\). We have \(\mathcal L_n(0)=\emptyset\): \(c_n(l)=0\) implies \(l_{\rm low}=0\) and \(l=\mathbf e_a-\mathbf e_b\) with \(a-b=0\).

Let \(\omega:B_n\to\mathbb R^\Lambda\) be \(C^1\) and

\[ |\omega_j-j|\le\frac1{5j},\qquad\sum_{i\in\Lambda}\sup_{B_n}|\partial_{v_i}(\omega_j-v_j)|\le\tfrac18\qquad(j\in\Lambda). \tag{4.10}\]

Let \(B_{n+1}\subset B_n\) be a box of generation \(n+1\) with centre \(v_*\). A class \(c\in\mathcal C_n\) is called *bad* for \(B_{n+1}\) if \(c_{\rm low}\ne0\) and

\[ |c_{\rm low}|>K_n,\quad\text{or}\quad|l\cdot\omega(v_*)|<\chi_n\ \text{ for some }l\in\mathcal L_n(c). \]

If \(c\) is bad, so is \(-c\).

**Lemma 4.6.** *Let \(m_0\) be large and let (4.10) hold.*

*(a) If \(c\) is not bad for \(B_{n+1}\) and \(l\in\mathcal L_n(c)\), then \(\|(l\cdot\omega)^{-1}\|_{B_{n+1},\,2^{-m_{n+1}}}\le3\chi_n^{-1}\).*

*(b) For \(l\in\mathcal L_n(c)\), \(c_{\rm low}\ne0\), and \(\chi>0\): \(\mathbb P(|l\cdot\omega(v)|\le\chi\mid v\in B_n)\le4\cdot2^{m_n}\chi\).*

*(c) If \(0<|c_{\rm low}|\le K_n\), then \(\mathbb P(c\text{ is bad for }B_{n+1}(v)\mid v\in B_n)\le16\cdot2^{-0.95m_n}\).*

*Proof.* Let \(l\in\mathcal L_n(c)\) and \(D_l=l\cdot\omega\). By (4.10) \(\sum_i\sup|\partial_{v_i}D_l|\le\frac98(|c_{\rm low}|+2)\).

(a) If \(c_{\rm low}=0\), then \(l=\pm\mathbf e_a\), \(l=\pm(\mathbf e_a+\mathbf e_b)\), or \(l=\mathbf e_a-\mathbf e_b\) with \(a\ne b\), and \(|D_l|\ge1-\frac25\ge\frac12\) on \(B_n\). If \(0<|c_{\rm low}|\le K_n\), then for \(v\in B_{n+1}\)

\[ |D_l(v)-D_l(v_*)|\le\tfrac98(K_n+2)2^{-m_{n+1}}\le4\cdot2^{-3.95m_n}\le\tfrac1{12}\chi_n. \tag{4.11}\]

So in both cases \(|D_l|\ge\frac{11}{12}\chi_n\) on \(B_{n+1}\), and the norm is at most \(\frac{12}{11}\chi_n^{-1}+2^{-m_{n+1}}\cdot\frac98(K_n+2)\cdot2\chi_n^{-2}\le3\chi_n^{-1}\).

(b) Let \(e_j=\operatorname{sgn}l_j\) for \(j\le J_n\) and \(e_j=0\) for \(j>J_n\). Along the lines \(w+te\)

\[ \tfrac d{dt}D_l=\sum_jl_je_j+\sum_jl_j\sum_ie_i\partial_{v_i}(\omega_j-v_j)\ge|c_{\rm low}|-\tfrac18(|c_{\rm low}|+2)\ge\tfrac12|c_{\rm low}|. \]

So on each such line the set of \(t\) with \(|D_l|\le\chi\) lies in an interval of length \(4\chi/|c_{\rm low}|\). We parametrise \(B_n\) by the points \(w\) of the part of the boundary at which the direction \(e\) enters \(B_n\), and by \(t\ge0\): \(dv=|e\cdot\nu(w)|dS(w)dt\) with the unit normal \(\nu\). This part of the boundary consists of one face orthogonal to the \(j\)-th axis for each \(j\le J_n\) with \(l_j\ne0\); there \(|e\cdot\nu|=1\), and its area is \(\operatorname{vol}(B_n)/(2h_{n,j})\le2^{m_n}\operatorname{vol}(B_n)\). The number of these faces is at most \(|c_{\rm low}|\). This gives (b).

(c) Let \(p_1\) be the last component of \(c\) and \(D_\infty=\sum_{j\le J_n}l_j\omega_j+p_1\), which is the same function for all \(l\in\mathcal L_n(c)\). The proof of (b) applies to \(D_\infty\) as well. For \(l\in\mathcal L_n(c)\) let \(\underline a(l)=\min\{j>J_n:l_j\ne0\}\), \(\min\emptyset=\infty\). By (4.10)

\[ |D_l-D_\infty|\le\sum_{j>J_n}\frac{|l_j|}{5j}\le\frac2{5\,\underline a(l)}. \]

\(l\) is determined by \(c\) and \(\underline a(l)\): the sum \(q_1\) of the \(l_j\), \(j>J_n\), is \(0,\pm1,\pm2\). If \(q_1=\pm1\) then \(l\) has the one high entry \(\pm1\) at \(j=|p_1|\); if \(q_1=\pm2\) then the high part of \(l\) is \(\pm(\mathbf e_a+\mathbf e_b)\) with \(a=\underline a(l)\), \(a+b=|p_1|\) (\(a=b\) is allowed); if \(q_1=0\) it is \(0\) (then \(p_1=0\)) or \(\operatorname{sgn}(p_1)(\mathbf e_b-\mathbf e_a)\), \(a=\underline a(l)\), \(b=a+|p_1|\).

Let \(\psi=\chi_n^{1/2}\). Suppose that \(c\) is bad for \(B_{n+1}(v)\). By (4.11) there is \(l\in\mathcal L_n(c)\) with \(|D_l(v)|<2\chi_n\). If \(\underline a(l)>1/\psi\), then \(|D_\infty(v)|<2\chi_n+\frac25\psi\le2\psi\). The number of the \(l\in\mathcal L_n(c)\) with \(\underline a(l)\le1/\psi\) is at most \(1/\psi\). Hence by (b) the conditional probability is at most \(4\cdot2^{m_n}(2\psi+\psi^{-1}\cdot2\chi_n)=16\cdot2^{m_n}\psi=16\cdot2^{-0.95m_n}\). ∎

The point of Lemma 4.6(c) is that a class contains infinitely many (for \(N\to\infty\)) vectors \(l\), but that their divisors accumulate only at the value \(D_\infty\). This is the only place where the decay of \(\omega_j-j\) for \(j\to\infty\) is used (in (a) the bound \(|\omega_j-j|\le\frac15\) would be sufficient); it is due to the smoothing by one derivative, which the wave equation provides.

### 4.5 The theorem

Let \(\alpha=\frac1{2\mathrm i}\sum_kI_k(\bar z_kdz_k-z_kd\bar z_k)\). At real points \(\alpha=\sum_kI_k|z_k|^2d\theta_k\), \(z_k=|z_k|e^{\mathrm i\theta_k}\). For families \(A=(A_k)_{k\in\Lambda}\) of functions \(A_k(\theta)=\sum_{l\in\mathbb Z^\Lambda}A_{k,l}e^{\mathrm il\cdot\theta}\) on \(\mathbb T^\Lambda\) let

\[ |A|^\circ=\sup_{k\in\Lambda}\sum_lW_k(\operatorname{supp}l)\,|A_{k,l}|^s\,e^{s|l|/2}. \]

**Theorem 2.** *For every \(c'\in(0,\frac1{1000}]\) there is \(m_*\) with the following property. Let \(m_0\ge m_*\), let \(\Lambda=\{1,\dots,N\}\), \(I_j>0\), let \(B_0\) be a box as in Section 4.4 with (4.9), and \(v\) uniformly distributed in \(B_0\). Let*

\[ H_0=\sum_{j\in\Lambda}\omega^{(0)}_j(v)I_jy_j+R_0+Q_0 \]

*(scale \(\varsigma_0\)) be a real series with coefficients in \(C^1(B_0)\), where \(R_0+Q_0\) has no constant term, and assume*

* *(H1) \(|\omega_j^{(0)}(v)-j|\le\frac1{10j}\) and \(\sum_{i\in\Lambda}\sup_{B_0}|\partial_{v_i}(\omega_j^{(0)}-v_j)|\le\frac1{16}\) for all \(j\in\Lambda\);*
* *(H2) \(\bigl\|[\![R_0]\!]_{0,1}\bigr\|_{g_0}\le2^{-m_0/100}\) and \(\bigl\|[\![Q_0]\!]_{0,1}\bigr\|_{g_0}\le2^{-m_0/100}\).*

*Then there is a Borel set \(G\subset B_0\) with \(\mathbb P(G)\ge1-2^{-m_0/2}\) such that for every \(v\in G\) there are \(\omega\in\mathbb R^\Lambda\) and real analytic \(A_k:\mathbb T^\Lambda\to\mathbb C\) with the following properties. Let \(\mathbf K(\theta)\) be the real point with \(z_k=e^{\mathrm i\theta_k}(1+A_k(\theta))\).*

*(a) For every \(\theta\in\mathbb T^\Lambda\) the function \(t\mapsto\mathbf K(\theta+t\omega)\), \(t\in\mathbb R\), is a solution of the Hamiltonian equations of \(H_0\) (bracket (4.1) with \(\varsigma=\varsigma_0\)) at the parameter value \(v\).*

*(b) \(|A|^\circ\le2^{-m_0/300}\).*

*(c) \(|\omega_j-\omega_j^{(0)}(v)|\le2^{-8m_0}/j\) for all \(j\in\Lambda\).*

*(d) \(\omega\) is a Borel function of \(v\in G\). If \(n\ge0\), \(l\ne0\), \(\operatorname{supp}l\subset[1,J_n]\) and \(|l|\le2^{m_n}\), then \(\mathbb P(v\in G,\ |l\cdot\omega(v)|\le2^{-2m_n})\le8\cdot2^{-m_n}\).*

*(e) \(\int_\gamma\mathbf K^*\alpha=\int_\gamma\sum_kI_kd\theta_k\) for every piecewise \(C^1\) closed curve \(\gamma\) in \(\mathbb T^\Lambda\).*

The decomposition of the perturbation into \(R_0\) and \(Q_0\) is arbitrary here; it will be fixed at once. A monomial \(e_\mu\), \(\mu=(l,m)\ne(0,0)\), is called *of type \(R\) at level \(n\)* if

\[ |m|\le1\quad\text{and}\quad a_n(\mu):=\sum_{j>J_n}d_j(\mu)\le2, \]

and *of type \(Q\) at level \(n\)* otherwise. For \(\mu\) of type \(R\), \(l=0\) or \(l\) is \(n\)-admissible. We assume, as we may (the assumption (H2) becomes \(\|\cdot\|\le2\cdot2^{-m_0/100}\), and this factor is irrelevant below), that \(R_0\) consists of the monomials of type \(R\) at level \(0\) and \(Q_0\) of the others.

### 4.6 Proof of Theorem 2: one level

Let \(\epsilon_n=2\cdot2^{-m_n/100}\). For \(n=0,1,2,\dots\) we construct, for every box \(B_n\) of generation \(n\) contained in a certain set \(G_{n-1}\) (\(G_{-1}=B_0\)), a real Hamiltonian

\[ H_n=\sum_j\omega_j^{(n)}(v)I_jy_j+R_n+Q_n\qquad(v\in B_n,\ \text{scale }\varsigma_n) \]

without constant term, where all monomials of \(R_n\) are of type \(R\) and all monomials of \(Q_n\) are of type \(Q\) at level \(n\), and where \(\omega^{(n)}\) satisfies (4.10). Let \(\hat r_n=[\![R_n]\!]_{n,\sigma_n}\), \(\hat q_n=[\![Q_n]\!]_{n,\sigma_n}\) (class functions on \(\mathcal C_n\) depending on the box \(B_n\)), \(\|\cdot\|=\|\cdot\|_{g_n}\), and

\[ G_n=\{v\in G_{n-1}:\ \|\hat r_n\|\le\epsilon_n,\ \|\hat q_n\|\le\epsilon_n\}. \]

\(G_n\) is a union of boxes of generation \(n\), and \(G_0=B_0\).

Let \(B_n\subset G_n\), and let \(B_{n+1}\subset B_n\) be a box of generation \(n+1\). We write \(m,\delta,\chi,K,\epsilon,\omega,\dots\) for \(m_n,\delta_n,\chi_n,K_n,\epsilon_n,\omega^{(n)},\dots\) and \(\mathcal N=\sum_j\omega_jI_jy_j\). The series below have coefficients in \(C^1(B_{n+1})\), and we use \([\![\cdot]\!]'_{\sigma}=[\![\cdot]\!]_{n,\sigma}'\). A Hamiltonian \(E\) without constant term is decomposed as follows:

\[ E=E^Z+E^{\rm good}+E^{\rm bad}+E^Q, \]

where \(E^Q\) consists of the monomials of type \(Q\) at level \(n\), \(E^Z\) of the monomials \(y_j\), and \(E^{\rm good}\), \(E^{\rm bad}\) of the monomials of type \(R\) with \(l\neq0\) whose class \(c_n(l)\) is not bad or bad for \(B_{n+1}\). Constant terms (functions of \(v\)) will be omitted without notice.

*Substeps.* Let \(H^{(0)}=H_n\), \(T^{(0)}=R_n+Q_n\), \(Y_0=R_n^{\rm good}\). For \(i=0,1,\dots,199\) let

\[ F_i=\sum_\mu\frac{(Y_i)_\mu}{\mathrm i\,l\cdot\omega}e_\mu\ \ (\mu=(l,m)),\qquad H^{(i+1)}=H^{(i)}\circ\varphi^1_{F_i}=\mathcal N+T^{(i+1)},\qquad Y_{i+1}=E_i^{\rm good}, \]

where \(E_i\) is defined as follows. By (4.3) \(\{\mathcal N,F_i\}=-Y_i\). Hence \(\mathcal N\circ\varphi_{F_i}^1=\mathcal N-\int_0^1Y_i\circ\varphi_{F_i}^tdt\), and

\[ T^{(i+1)}=T^{(i)}-Y_i+E_i,\qquad E_i=\bigl(T^{(i)}\circ\varphi^1_{F_i}-T^{(i)}\bigr)-\int_0^1\bigl(Y_i\circ\varphi^t_{F_i}-Y_i\bigr)dt. \tag{4.12}\]

*Majorants.* Put \(\sigma^{(i)}=\sigma_n-4i\delta\). We define class functions, which depend on \(\hat r_n,\hat q_n\) only and not on the box \(B_{n+1}\), by \(\hat y_0=\hat r_n\) and

\[ \hat e_i=2\,\mathcal P_\delta\bigl(3^s\chi^{-s}\hat y_i\bigr)*\Bigl(\hat r_n+\hat q_n+\sum_{i'<i}\hat e_{i'}\Bigr),\qquad\hat y_{i+1}=\hat e_i. \]

We claim that for \(m_0\) large, for all \(i\le199\),

\[ [\![Y_i]\!]'_{\sigma^{(i)}}\le\hat y_i,\quad[\![E_i]\!]'_{\sigma^{(i+1)}}\le\hat e_i,\qquad\|\hat e_i\|\le2^{-0.006(i+1)m}\|\hat r_n\|. \tag{4.13}\]

First the norms. \(\|3^s\chi^{-s}\hat y_0\|\le2\cdot2^{0.0039m}\epsilon\le4\cdot2^{-0.0061m}\le\frac18s\delta^2\). By Lemma 4.5 \(\|\mathcal P_\delta(3^s\chi^{-s}\hat y_i)\|\le C\delta^{-3}2^{0.0039m}\|\hat y_i\|\) as long as \(\|\hat y_i\|\le\epsilon\), hence, if the third assertion of (4.13) holds for the smaller indices, \(\|\hat e_i\|\le C\delta^{-3}2^{0.0039m}\|\hat y_i\|\cdot3\epsilon\le2^{-0.006m}\|\hat y_i\|\). This is the third assertion.

Now the first two, by induction. The first one is clear for \(i=0\) and follows from the second one with \(i-1\) for \(i\ge1\). By (4.12) and the definition of the \(Y_{i'}\), \(T^{(i)}\) arises from \(R_n+Q_n+\sum_{i'<i}E_{i'}\) by omitting certain monomials from each summand; so \([\![T^{(i)}]\!]'_{\sigma^{(i)}}\le\hat r_n+\hat q_n+\sum_{i'<i}\hat e_{i'}\), and the same bound holds for \(Y_i\), because \(Y_i\) is a part of \(R_n\) or of \(E_{i-1}\). The coefficient of \(F_i\) at \(\mu=(l,m)\) is \((Y_i)_\mu/(\mathrm il\cdot\omega)\), where \(l\) is \(n\)-admissible and its class is not bad. By Lemma 4.6(a) \([\![F_i]\!]'_{\sigma^{(i)}}\le3^s\chi^{-s}\hat y_i\). Lemma 4.5 with \(\sigma=\sigma^{(i+1)}\) yields the second assertion. (\(F_i\) is real, since \(Y_i\) is real and the set of bad classes is symmetric. The flow \(\varphi_{F_i}^t\) maps \(\mathcal D_{\sigma^{(i+1)}}\) into \(\mathcal D_{\sigma^{(i)}}\).)

The third assertion of (4.13) and \(\|\hat r_n\|\le\epsilon\) imply, for \(m_0\) large,

\[ \sum_{i\le199}\|\hat e_i\|\le\|\hat r_n\|,\qquad\|\hat e_{199}\|\le2^{-1.2m}\|\hat r_n\|. \tag{4.14}\]

*Result of the substeps.* Let \(\sigma'=\sigma^{(200)}=\sigma_n-800\delta\), and let \(\hat b=\hat r_n+\sum_{i\le199}\hat e_i\), \(\|\hat b\|\le2\|\hat r_n\|\). Then

\[ H^{(200)}=\mathcal N+Z+B^{\rm bad}+Y_{200}+Q',\quad Z=R_n^Z+\sum_iE_i^Z,\quad B^{\rm bad}=R_n^{\rm bad}+\sum_iE_i^{\rm bad},\quad Q'=Q_n+\sum_iE_i^Q, \]

\[ [\![B^{\rm bad}]\!]'_{\sigma'}(c)\le\mathbf 1_{\{c\text{ bad for }B_{n+1}\}}\,\hat b(c),\qquad\bigl\|[\![Y_{200}]\!]'_{\sigma'}\bigr\|\le2^{-1.2m}\epsilon,\qquad\bigl\|[\![Q']\!]'_{\sigma'}\bigr\|\le2\epsilon,\qquad\bigl\|[\![Z]\!]_{\sigma'}'\bigr\|\le2\epsilon. \tag{4.15}\]

*Frequencies.* Let \(Z=\sum_j\eta_jI_jy_j\), and \(\omega_j^{(n+1)}=\omega_j^{(n)}+\eta_j\). In (4.6) the row \(k=j\) and the monomial \(y_j\) (class \(0\), weight \((e^{\sigma'}\beta_j)^{2s}\)) give, with the two versions of the norm, \(j\sup_{B_{n+1}}|\eta_j|\le(2\epsilon)^{1/s}\) and \(\sup|\eta_j|+2^{-m_{n+1}}\sum_i\sup|\partial_{v_i}\eta_j|\le(2\epsilon)^{1/s}\). Since \((2\epsilon)^{1/s}=4^{1000}2^{-10m}\le2^{-9m}\) for \(m_0\) large,

\[ \sup_{B_{n+1}}|\eta_j|\le2^{-9m_n}/j,\qquad\sum_i\sup_{B_{n+1}}|\partial_{v_i}\eta_j|\le2^{4m_n-9m_n}=2^{-5m_n}. \tag{4.16}\]

By (H1) and (4.16) for all previous levels, (4.10) holds for \(\omega^{(n+1)}\) on \(B_{n+1}\).

### 4.7 Transition to the next level

\(H^{(200)}\) is a function on the phase space, written as a series in \(z,\bar z\) and \(y=\varsigma_n^{-1}(z\bar z-1)\). Let \(y'=\varsigma_{n+1}^{-1}(z\bar z-1)\), so \(y=\rho_ny'\), and

\[ H_{n+1}=\rho_n^{-1}H^{(200)}\quad\text{(without constant term), written as a series in }z,\bar z,y'. \]

The bracket (4.1) with \(\varsigma_{n+1}=\rho_n\varsigma_n\) is \(\rho_n\) times the bracket with \(\varsigma_n\). So \(H_{n+1}\) with \(\varsigma_{n+1}\) and \(H^{(200)}\) with \(\varsigma_n\) have the same Hamiltonian equations. The coefficient at \((l,m)\) is multiplied by \(\rho_n^{|m|-1}\). In particular the integrable part is \(\sum_j\omega_j^{(n+1)}I_jy_j'\). \(R_{n+1}\) and \(Q_{n+1}\) are the parts of \(\rho_n^{-1}(B^{\rm bad}+Y_{200}+Q')\) which are of type \(R\) and of type \(Q\) at level \(n+1\). The monomials of \(B^{\rm bad}\) and \(Y_{200}\) have \(|m|\le1\), \(a_n(\mu)\le2\), hence \(a_{n+1}(\mu)\le2\): they belong to \(R_{n+1}\).

We have to compare the norms of level \(n+1\) with those of level \(n\).

**Lemma 4.7.** *Let \(m_0\) be large, let \(E\) be a series with coefficients in \(C^1(B_{n+1})\), and let \(E_a\) be the part of \(E\) which consists of the monomials with \(a_n(\mu)=a\). Then for \(\sigma'-\delta_n\le\sigma''\le\sigma'\)*

\[ \bigl\|[\![E_a]\!]_{n+1,\sigma_{n+1}}\bigr\|_{g_{n+1}}\le\Theta_a\,\bigl\|[\![E_a]\!]'_{n,\sigma''}\bigr\|_{g_n},\qquad\Theta_a\le2^{0.005m_n}\ (a\le2),\qquad\sum_{a\ge3}\Theta_a\le2^{-0.18m_n}. \]

*(Here \([\![\cdot]\!]_{n+1,\sigma}\) is formed with the classes and weights of level \(n+1\) and the coefficients at \(\mu=(l,m)\) with respect to \(y\); the factor \(\rho_n^{|m|-1}\) is not included.)*

*Proof.* The coefficient norms are the same on both sides (\(B=B_{n+1}\), \(\vartheta=2^{-m_{n+1}}\)). So we have to compare the weights and the classes.

*Weights.* Let \(\phi(j)=\min\{\max(1,j/J_{n-1}),J_n/J_{n-1}\}\). Then \(\beta_{n,j}/\beta_{n+1,j}=\phi(j)^D\) (check the cases \(j\le J_{n-1}\), \(J_{n-1}<j\le J_n\), \(j>J_n\)). Consider the row \(k\) of (4.6) and a monomial \(\mu=(l,m)\) with \(k\in\operatorname{supp}\mu\), \(a=a_n(\mu)\). The quotient of the two weights is \(\Omega^{sD}e^{-s(\sigma''-\sigma_{n+1})|\mu|}\) with

\[ \Omega=\phi(k)^2\prod_j\phi(j)^{-d_j(\mu)}\cdot\frac{1+|p(l)|/J_n}{1+|p(l)|/J_{n-1}} . \]

*If \(a\ge3\)*, then \(\phi(k)\le J_n/J_{n-1}\), \(\prod_j\phi(j)^{d_j}\ge(J_n/J_{n-1})^a\) and the last factor is \(\le1\), so by (4.8) \(\Omega^{sD}\le(J_n/J_{n-1})^{-(a-2)sD}=2^{-(a-2)m_n/5}\).

*In every case* \(\Omega\le3|\mu|\). This is clear if \(d_k(\mu)\ge2\). Let \(d_k(\mu)=1\), so \(l_k=\pm1\). Let \(i\) be the largest index \(\ne k\) with \(l_i\ne0\) (\(i:=0\) if there is none). Then \(k\le|p(l)|+\sum_{j\ne k}j|l_j|\le|p(l)|+|\mu|\,i\). If \(|\mu|i\ge k/2\), then \(\phi(i)\ge\phi(k)/(2|\mu|)\), because \(\phi(j/b)\ge\phi(j)/b\) for \(b\ge1\); hence \(\Omega\le\phi(k)\phi(i)^{-1}\le2|\mu|\). Otherwise \(|p(l)|\ge k/2\). The last factor of \(\Omega\) is decreasing in \(|p(l)|\), so \(\Omega\le\phi(k)\frac{1+k/(2J_n)}{1+k/(2J_{n-1})}\). For \(k\le J_n\) this is at most \(\frac32\phi(k)/(1+\frac k{2J_{n-1}})\le3\); for \(k>J_n\) it is \(\frac{J_n+k/2}{J_{n-1}+k/2}\le3\).

Since \(\sigma''-\sigma_{n+1}\ge3\delta_n\), and \((3x)^{sD}e^{-3s\delta_nx}\le(D/\delta_n)^{sD}\) for all \(x>0\) (the maximum is at \(x=D/(3\delta_n)\)), the quotient of the weights is always at most

\[ \Gamma_n:=(D/\delta_n)^{sD}=(2^{n+13}D)^{sD}\le2^{0.0005m_n}\quad(m_0\text{ large}). \]

*Classes.* Let \(u(k,\mu)\ge0\) be the terms of (4.6) (level \(n\)), so \([\![E]\!]'(c)=\sup_k\sum_{\mu\in c}u(k,\mu)\) (for each of the two versions). A class \(\bar c\) of level \(n+1\) is contained in exactly one class \(c\) of level \(n\), and \(\sup_k\sum_{\mu\in\bar c}u\le\sup_k\sum_{\mu\in c}u\). Therefore the left hand side of the assertion is at most \(\sum_cg_n(c)\,\nu_a(c)\,[\![E_a]\!]'(c)\) times the bound for the quotient of the weights, where \(\nu_a(c)\) is the number of classes of level \(n+1\) in \(c\) which contain monomials with \(a_n(\mu)=a\).

Let \(\mu=(l,m)\) be such a monomial. Its class at level \(n+1\) is determined by \(c\) and by the vector \((l_j)_{J_n<j\le J_{n+1}}\), whose \(\ell^1\)-norm is at most \(a\). So \(\nu_a(c)\le(2J_{n+1}+1)^a\le(3J_{n+1})^a\), as every such vector is a sum of \(a\) vectors from \(\{0\}\cup\{\pm\mathbf e_j:J_n<j\le J_{n+1}\}\). If \(a\le2\), then \(l=0\) or \(l\) is \(n\)-admissible, and the part \((l_j)_{j>J_n}\) is determined by \(c\) and its smallest index \(\underline a\) (proof of Lemma 4.6(c)). If \(\underline a\le J_{n+1}\) there are at most \(J_{n+1}\) possibilities; if \(\underline a>J_{n+1}\), then \((l_j)_{J_n<j\le J_{n+1}}=0\). So \(\nu_a(c)\le J_{n+1}+1\le2J_{n+1}\) for \(a\le2\).

As \(J_{n+1}=2^{4c'm_n}\le2^{0.004m_n}\), \(\Theta_a\le2\cdot2^{0.004m_n}\Gamma_n\le2^{0.005m_n}\) for \(a\le2\), and for \(a\ge3\) \(\Theta_a\le(3\cdot2^{0.004m_n})^a2^{-(a-2)m_n/5}\). The sum over \(a\ge3\) is at most \(2\cdot27\cdot2^{(0.012-0.2)m_n}\le2^{-0.18m_n}\). ∎

*Estimate of \(Q_{n+1}\) and of a part of \(R_{n+1}\).* Let \(E=Q'\). By definition, a monomial of \(Q'\) has \(|m|\ge2\), or \(|m|\le1\) and \(a_n(\mu)\ge3\). The factor \((\rho_n^{|m|-1})^s\) is at most \(\rho_n^s=2^{-m_n/10}\) in the first case and at most \(\rho_n^{-s}=2^{m_n/10}\) in the second. By Lemma 4.7 and (4.15) the \([\![\cdot]\!]_{n+1,\sigma_{n+1}}\)-norm of \(\rho_n^{-1}Q'\) is at most

\[ \bigl(2^{-0.1m_n}\cdot4\cdot2^{0.005m_n}+2^{0.1m_n}\cdot2\cdot2^{-0.18m_n}\bigr)\cdot2\epsilon_n\le2^{-0.07m_n}\le\tfrac14\epsilon_{n+1}, \tag{4.17}\]

because \(\epsilon_{n+1}=2\cdot2^{-0.04m_n}\). (We apply Lemma 4.7 to the part of \(Q'\) with \(|m|\ge2\) and to the part with \(|m|\le1\), and use that \([\![\cdot]\!]\) of a part of a series is at most \([\![\cdot]\!]\) of the series.) So \(\|\hat q_{n+1}\|\le\frac14\epsilon_{n+1}\), and \(\rho_n^{-1}Q'\) contributes at most \(\frac14\epsilon_{n+1}\) to \(\|\hat r_{n+1}\|\).

*Estimate of the rest of \(R_{n+1}\).* By Lemma 4.7 (\(a\le2\)) the contribution of \(\rho_n^{-1}Y_{200}\) is at most \(3\cdot2^{0.1m_n+0.005m_n}2^{-1.2m_n}\epsilon_n\le\frac14\epsilon_{n+1}\). By Lemma 4.7 with \(\sigma''=\sigma'-\delta_n\) the contribution of \(\rho_n^{-1}B^{\rm bad}\) is at most

\[ 3\cdot2^{0.105m_n}\,\bigl\|[\![B^{\rm bad}]\!]'_{\sigma'-\delta_n}\bigr\|\le3\cdot2^{0.105m_n}(S_1+S_2),\qquad S_1=\sum_{c:\,0<|c_{\rm low}|\le K_n}g_n(c)\mathbf 1_{\{c\text{ bad for }B_{n+1}(v)\}}\hat b(c), \]

where \(S_2=\sum_{|c_{\rm low}|>K_n}g_n(c)[\![B^{\rm bad}]\!]'_{\sigma'-\delta_n}(c)\) is the sum over the classes with \(|c_{\rm low}|>K_n\). As \(|\mu|\ge|l|>K_n\) for the monomials in these classes, \(S_2\le e^{-s\delta_nK_n}\|\hat b\|\le2^{-m_n}\) for \(m_0\) large.

### 4.8 The measure of the good set

The class function \(\hat b\) is \(\mathfrak F_n\)-measurable, i.e. it depends on the box \(B_n(v)\) only: \(R_n,Q_n\) and \(\omega^{(n)}\) depend on \(B_n\) only, since the boxes are nested and the decisions at the levels \(<n\) were made with the centres of \(B_1,\dots,B_n\), and \(\hat b\) is a function of \(\hat r_n,\hat q_n\). This is the reason for working with majorants in Section 4.6: *in all \(200\) substeps the same classes are bad, and the bounds of all terms which are produced do not depend on the choice of the bad classes.* So Lemma 4.6(c) can be applied to every term of \(S_1\), and on \(G_n\)

\[ \mathbb E(S_1\mid\mathfrak F_n)\le16\cdot2^{-0.95m_n}\|\hat b\|\le64\cdot2^{-0.95m_n}. \]

By Markov's inequality \(3\cdot2^{0.105m_n}(S_1+S_2)\le\frac14\epsilon_{n+1}\) outside a set of conditional probability at most \(2^{-0.7m_n}\), if \(m_0\) is large. Outside this set \(\|\hat r_{n+1}\|\le\frac34\epsilon_{n+1}\). Consequently

\[ \mathbb P(G_n\setminus G_{n+1})\le2^{-0.7m_n}\qquad(n\ge0). \]

Let \(G\) be the intersection of all \(G_n\), without the points on the boundaries of boxes. Then \(\mathbb P(B_0\setminus G)\le\sum_n2^{-0.7m_n}\le2^{-m_0/2}\).

### 4.9 The torus

Let \(v\in G\); we insert this value of the parameters everywhere. The classes and weights of the previous sections change with the level. To estimate the transformations we use a norm which is the same at all levels. For families \(w=(w_x)_{x\in\mathcal X}\) and Hamiltonians \(G\) with numerical coefficients let

\[ [w]_\sigma^\circ=\sup_{x\in\mathcal X}\sum_\mu W_{k(x)}(\mu)|w_{x,\mu}|^se^{s\sigma|\mu|},\qquad[\![G]\!]_\sigma^\circ=\sup_kI_k^{-s}\sum_{\mu:\,k\in\operatorname{supp}\mu}W_k(\mu)|G_\mu|^se^{s\sigma|\mu|}. \]

This is the case \(\beta_j=\varkappa_j=1\), \(\mathcal C=\{0\}\), \(g=1\) of the definitions of Section 4.2; the scale is that of the level. Lemmas 4.1–4.5 hold for it; class functions are now numbers, and the convolution is the product. The domain is \(\mathcal D_\sigma^\circ=\{|z_j|,|\bar z_j|\le e^\sigma,|y_j|\le e^{2\sigma}\}\).

**Lemma 4.8.** *For \(\frac12\le\sigma\le1-\delta_n\) and every \(G\): \([\![G]\!]^\circ_\sigma\le\Gamma_n\bigl\|[\![G]\!]_{n,\sigma+\delta_n}\bigr\|_{g_n}\), and the same with \([\![\cdot]\!]'_n\).*

*Proof.* Let \(k\in\operatorname{supp}\mu\), \(\mu=(l,m)\). We claim

\[ \beta_{n,k}^2\le\bigl(2|\mu|\bigr)^D\Bigl(1+\frac{|p(l)|}{J_{n-1}}\Bigr)^D\prod_j\beta_{n,j}^{d_j(\mu)}. \]

This is clear if \(d_k(\mu)\ge2\). If \(d_k(\mu)=1\), let \(i\) be as in the proof of Lemma 4.7. Either \(|\mu|i\ge k/2\); then \(\beta_{n,k}\le(2|\mu|)^D\beta_{n,i}\). Or \(|p(l)|\ge k/2\); then \(\beta_{n,k}\le\max(1,2|p(l)|/J_{n-1})^D\le2^D(1+|p(l)|/J_{n-1})^D\). In both cases the claim follows. Raising it to the power \(s\) and using \((2x)^{sD}e^{-s\delta_nx}\le(D/\delta_n)^{sD}=\Gamma_n\) for \(x=|\mu|\) we get

\[ I_k^{-s}W_k(\mu)|G_\mu|^se^{s\sigma|\mu|}\le\Gamma_n\,g_n(l)\,I_k^{-s}\beta_{n,k}^{-2s}W_k(\mu)|G_\mu|^sw_{\sigma+\delta_n}(\mu). \]

Sum over all \(\mu\) with \(k\in\operatorname{supp}\mu\), first within the classes, and take the supremum over \(k\). ∎

*The transformations.* Let \(F_{n,i}\) \((0\le i\le199)\) be the functions of Section 4.6 for the box \(B_{n+1}(v)\), and \(\Phi_n=\varphi^1_{F_{n,0}}\circ\varphi^1_{F_{n,1}}\circ\dots\circ\varphi^1_{F_{n,199}}\), so \(H^{(200)}=H_n\circ\Phi_n\). By Lemma 4.8, the estimate \([\![F_{n,i}]\!]'\le3^s\chi_n^{-s}\hat y_i\) and Section 4.6,

\[ [\![F_{n,i}]\!]^\circ_{\sigma^{(i)}-\delta_n}\le\Gamma_n\cdot4\cdot2^{-0.0061m_n}\le2^{-0.0055m_n}. \]

By Lemma 4.2 and Lemma 4.4 \(\varphi^t_{F_{n,i}}=\mathrm{id}+u\) with \([u]^\circ_{\sigma^{(i)}-3\delta_n}\le\frac4{\delta_n}2^{-0.0055m_n}\le2^{-0.0053m_n}\), and by Lemma 4.3 a composition \(w\mapsto w\circ\varphi^1_{F_{n,i}}\) increases the norm at most by the factor \(1+2^{-0.005m_n}\) if \(\sigma\) is diminished by \(\delta_n\). As \(\sigma^{(i)}-\sigma^{(i+1)}=4\delta_n\), it follows that for \(m_0\) large

\[ [\Phi_n-\mathrm{id}]^\circ_{\sigma_{n+1}+\delta_n}\le f_n:=2^{-0.005m_n}. \tag{4.18}\]

Let \(\Psi_0=\mathrm{id}\), \(\Psi_{n+1}=\Psi_n\circ\Phi_n\). These are maps of the phase space (in the variables \(z,\bar z\)); there is no rescaling of \(z,\bar z\). If \(|y_j'|\le e^{2\sigma}\), \(y'=\varsigma_{n+1}^{-1}(z\bar z-1)\), then also \(|y_j|=\rho_n|y_j'|\le e^{2\sigma}\). So \(\Psi_n\) is defined on the set \(\mathcal D_{\sigma_n}^\circ\) of the level \(n\), and by Sections 4.6, 4.7 it maps solutions of the equations of \(H_n\) (scale \(\varsigma_n\)) to solutions of the equations of \(H_0\) (scale \(\varsigma_0\)). For \(x\in\{z_k,\bar z_k\}\) write \(x\circ\Psi_n=x+A^{(n)}_x\), a series in the monomials \(e_\mu\) of level \(n\). Then

\[ A_x^{(n+1)}=(\Phi_n-\mathrm{id})_x+A_x^{(n)}\circ\Phi_n, \]

rewritten in the variables of level \(n+1\), which multiplies the coefficient at \((l,m)\) by \(\rho_n^{|m|}\le1\). With Lemma 4.3 we get \([A^{(n+1)}]^\circ_{\sigma_{n+1}}\le f_n+(1+Cf_n/\delta_n)[A^{(n)}]^\circ_{\sigma_n}\) (only the components \(z_k,\bar z_k\) are considered), hence

\[ [A^{(n)}]_{\sigma_n}^\circ\le2\sum_{i<n}f_i\le2^{-0.004m_0}. \tag{4.19}\]

Let \(\mathbf K_n(\theta)=\Psi_n(z=e^{\mathrm i\theta},\bar z=e^{-\mathrm i\theta})\); in these points \(y=0\) at every level. The \(z_k\)-component of \(\mathbf K_n\) is \(e^{\mathrm i\theta_k}(1+A_k^{(n)}(\theta))\), \(A^{(n)}_{k,l}=\) the coefficient of \(A^{(n)}_{z_k}\) at \((l+\mathbf e_k,0)\). As \(\operatorname{supp}l\cup\{k\}=\operatorname{supp}(l+\mathbf e_k)\cup\{k\}\) and \(|l|\le|l+\mathbf e_k|+1\), (4.19) gives \(|A^{(n)}|^\circ\le e^{s/2}2^{-0.004m_0}\le2^{-m_0/300}\). By Lemma 4.3 and (4.18) the differences \(A^{(n+1)}-A^{(n)}\) at \(y=0\) are bounded in the same way by \(f_n+Cf_n/\delta_n\), which is summable. So \(\mathbf K_n\) converges uniformly on \(\{|\mathrm{Im}\,\theta_j|\le\frac12\}\) to \(\mathbf K\), \(z_k=e^{\mathrm i\theta_k}(1+A_k)\), and (b) follows. For real \(\theta\) the points \(\mathbf K_n(\theta)\), \(\mathbf K(\theta)\) are real.

*Dynamics.* By (4.16) \(\omega^{(n)}(v)\) converges to some \(\omega\), and

\[ |\omega_j-\omega_j^{(n)}(v)|\le\sum_{i\ge n}2^{-9m_i}/j\le2\cdot2^{-9m_n}/j. \tag{4.20}\]

For \(n=0\) this is (c). Let \(T=R_n+Q_n\). By Lemma 4.8 \([\![T]\!]^\circ_{\sigma_n-\delta_n}\le2\Gamma_n\epsilon_n\le2^{-0.0094m_n}\), and by Lemma 4.2 (with \(\delta=\frac18\)) \([X_T]^\circ_{1/2}\le16\cdot2^{-0.0094m_n}\). Hence \(|\{x,T\}|\le(16\cdot2^{-0.0094m_n})^{1/s}\le2^{-9m_n}\) on \(\mathcal D^\circ_{1/2}\) (level \(n\)) for all \(x\in\mathcal X\). The equations of \(H_n\) are

\[ \dot z_k=\mathrm i\omega_k^{(n)}z_k+\{z_k,T\},\qquad\dot y_k=\{y_k,T\}. \]

Let \(\theta^0\in\mathbb T^\Lambda\), \(\mathsf T>0\), and consider the (real) solution with the initial value \(z=e^{\mathrm i\theta^0}\), \(\bar z=e^{-\mathrm i\theta^0}\) for \(|t|\le\mathsf T\). If \(n\) is so large that \(\mathsf T2^{-9m_n}\le1\), then \(|y_k(t)|\le\mathsf T2^{-9m_n}\le1\), so \(|z_k|^2\le1+\varsigma_n\le e\), and the solution stays in \(\mathcal D_{1/2}^\circ\); moreover \(|z_k(t)-e^{\mathrm i(\theta_k^0+\omega_k^{(n)}t)}|\le\mathsf T2^{-9m_n}\). The functions \(A_x^{(n)}\), considered as functions of the independent variables \((z,\bar z,y)\) on \(\mathcal D_{1/2}^\circ\), are Lipschitz continuous with respect to the maximum norm with a constant which does not depend on \(n\), because \(\sum_\mu|\mu|\,|A^{(n)}_{x,\mu}|e^{|\mu|/2}\le C[A^{(n)}]^{\circ\,1/s}_{\sigma_n}\) and \(\sigma_n\ge\frac34\). Therefore \(\Psi_n\) of the solution converges to \(\mathbf K(\theta^0+t\omega)\) uniformly for \(|t|\le\mathsf T\). The functions on the left are solutions of the equations of \(H_0\). Their values lie in the compact set \(\mathcal D^\circ_{\sigma_1+\delta_0}\) of level \(0\): by (4.18), which contains the components \(y_k\), \(\Phi_i\) maps the set \(\mathcal D^\circ_{\sigma_{i+1}}\) of level \(i+1\) into the set \(\mathcal D^\circ_{\sigma_{i+1}+\delta_i}\subset\mathcal D_{\sigma_i}^\circ\) of level \(i\). On that compact set the vector field of \(H_0\) is continuous by Lemma 4.8 and Lemma 4.2. So the limit is a solution, too. This proves (a).

*Divisors.* \(\omega\) is a Borel function on \(G\) as the limit of the \(\omega^{(n)}(v)\). Let \(l,n\) be as in (d). If \(v\in G\) and \(|l\cdot\omega(v)|\le2^{-2m_n}\), then \(|l\cdot\omega^{(n)}(v)|\le2^{-2m_n}+2|l|2^{-9m_n}\le2\cdot2^{-2m_n}\) by (4.20). Since \(\operatorname{supp}l\subset[1,J_n]\), Lemma 4.6(b) on the boxes \(B_n\subset G_{n-1}\) gives the bound \(4\cdot2^{m_n}\cdot2\cdot2^{-2m_n}\). This is (d).

*Exactness.* We have \(d\alpha=\mathrm i\sum_kI_kdz_k\wedge d\bar z_k\), and the vector field of a Hamiltonian \(F\) with respect to (4.1) satisfies \(\iota_{X_F}d\alpha=-\varsigma dF\): \(\dot z_k=\frac{\mathrm i\varsigma}{I_k}\partial_{\bar z_k}F\), \(\dot{\bar z}_k=-\frac{\mathrm i\varsigma}{I_k}\partial_{z_k}F\), so \(\mathrm i\sum_kI_k(\dot z_kd\bar z_k-\dot{\bar z}_kdz_k)=-\varsigma dF\). Hence \(\frac d{dt}(\varphi^t)^*\alpha=(\varphi^t)^*(d(\alpha(X_F))+\iota_{X_F}d\alpha)=d\bigl((\alpha(X_F)-\varsigma F)\circ\varphi^t\bigr)\), and \((\varphi_F^1)^*\alpha-\alpha\) is the differential of a function which is defined on the domain of \(\varphi^1_F\) in the phase space. By induction \(\Psi_n^*\alpha-\alpha=dS^{(n)}\) near \(\{|z_j|=1\}\) with a function \(S^{(n)}\) on the phase space. So \(\int_\gamma\mathbf K_n^*\alpha=\int_\gamma\sum_kI_kd\theta_k\) for closed curves \(\gamma\) in \(\mathbb T^\Lambda\). The maps \(\mathbf K_n\) converge uniformly on a complex neighbourhood of \(\mathbb T^\Lambda\), hence with their derivatives on \(\mathbb T^\Lambda\), and (e) follows. Theorem 2 is proved. ∎

## 5. Tori of the truncated systems

### 5.1 The Hamiltonian in the coordinates of Section 4

Let \(K,c_0,p_{\max},M\) be as in Theorem 1. We fix

\[ c'=\min\Bigl\{\frac1{1000},\frac1{2(K+1)}\Bigr\},\qquad D=\frac4{15sc'}=\frac{800}{3c'},\qquad r_0=2e\cdot8^{1000},\quad\rho=e^6r_0,\quad R=e^{-1}r_0 . \]

Then \((2e/r_0)^s=\frac18\), and since \(1/c'\le1000(K+1)\), the hypothesis \(M\ge2\cdot10^6(K+1)\) implies

\[ s\Bigl(\frac M2-3-2D\Bigr)\ge2,\qquad s\Bigl(\frac{M-3}2-D\Bigr)\ge4 . \tag{5.1}\]

(\(4D\le\frac{3200}3\cdot1000(K+1)\), and \(M\ge4D+8003\) is sufficient.) Constants \(C\) depend only on \(K,c_0,p_{\max},M\) from now on.

Let \(N\ge1\) and

\[ H^{(N)}(q,\bar q)=\sum_{j\le N}\lambda_j^{(N)}q_j\bar q_j+P^{(N)}(q,\bar q). \tag{5.2}\]

By Lemma 2.2, for \(|\mu|\) small, Proposition 3.1 can be applied with this \(\rho\) and \(\varepsilon=C|\mu|\). We obtain \(\Xi\) and \(P'\) with (3.3), (3.4) and \(H^{(N)}\circ\Xi=\sum_j\lambda_jq_j\bar q_j+P'\).

Let \(I_j\in[\frac12j^{-M},j^{-M}]\), \(m_0\in\mathbb N\) (to be chosen in (5.5)), \(\varsigma_0=2^{-m_0/(30s)}\) as in Section 4.4, and

\[ q_j=I_j^{1/2}\bar z_j,\qquad\bar q_j=I_j^{1/2}z_j\qquad(j\le N). \tag{5.3}\]

The bracket of Section 3 becomes \(\{z_j,\bar z_j\}=\mathrm i/I_j\). So the equations of \(H^{(N)}\circ\Xi\) are the equations of \(\varsigma_0^{-1}H^{(N)}\circ\Xi\) with the bracket (4.1), \(\varsigma=\varsigma_0\). As \(q_j\bar q_j=I_j(1+\varsigma_0y_j)\), up to a constant term

\[ \varsigma_0^{-1}H^{(N)}\circ\Xi=H_0:=\sum_{j\le N}\lambda_jI_jy_j+\varsigma_0^{-1}P'. \]

(This identity is used only near the torus of Theorem 2. There \(|q_j|,|\bar q_j|<Rj^{-3/2}\) by Proposition 5.2(b) below, so these points belong to the domain of \(\Xi\). In the present section (5.3) even maps the whole domain \(\mathcal D_1\) of level \(0\) into the domain of \(\Xi\): there \(|q_j|,|\bar q_j|\le I_j^{1/2}e\,\beta_{0,j}\le e\,j^{D-M/2}\le Rj^{-3/2}\) by (5.1).)

*Boxes.* We use the parameters \(\tilde v_i\), \(i\le N\), of (2.1) in the role of the parameters \(v_i\) of Section 4. If \(\tilde\kappa_i\le2^{-m_0}\), let \(\tau_i=\tilde\kappa_i\). Otherwise divide \([-\tilde\kappa_i,\tilde\kappa_i]\) into \(2^h\) equal intervals of half-length \(\tau_i\in(2^{-m_0-1},2^{-m_0}]\). This gives a partition of the parameter domain into boxes \(B_0\). For \(j\le J_n\) we have \(\tilde\kappa_j\ge\frac{c_0}2J_n^{-K-1}\ge\frac{c_0}22^{-c'(K+1)m_n}\ge\frac{c_0}22^{-m_n/2}\ge2^{-m_n}\) if \(m_0\) is large (depending on \(c_0\)). So \(\tau_j\ge\min(\tilde\kappa_j,\frac122^{-m_0})\ge\frac122^{-m_n}\), which is (4.9). By Lemma 2.1(a), \(\omega_j^{(0)}=\lambda_j\) satisfies (H1).

**Lemma 5.1.** *For every integer \(m_0\ge300\) and on each of these boxes \(\bigl\|[\![\varsigma_0^{-1}P']\!]_{0,1}\bigr\|_{g_0}\le C_2\,J_0\,\varsigma_0^{-s}|\mu|^s\), where \(C_2\ge1\) depends on \(K,c_0,p_{\max},M\) only (not on \(N\), \(m_0\)).*

*Proof.* For \(m_0\ge300\) the scale \(\varsigma_0\) satisfies (4.4). *Step 1: one monomial.* Let \(\gamma=(\alpha,\alpha')\), \(r=|\gamma|\). We have \(q^\gamma=\prod_jI_j^{d_j(\gamma)/2}\,\bar z_j^{\alpha_j}z_j^{\alpha_j'}\), a product of \(r\) factors \(z_j,\bar z_j\). By Lemma 4.1 it is a sum of monomials \(e_\lambda\) with \(\operatorname{supp}\lambda\subset\operatorname{supp}\gamma\), with the charge vector \(l(\gamma)=\alpha'-\alpha\), and with \(\sum_\lambda a_\lambda^sw_1(\lambda)\le\prod_j(e\beta_{0,j})^{sd_j(\gamma)}\). Note \(p(l(\gamma))=p(\gamma)\). Moreover \(\|f\|_{B_0,2^{-m_0}}\le\|f\|_{(1)}\). Therefore, for the two versions \(i=0,1\) of (4.6) and every class \(c\) of level \(0\),

\[ [\![\varsigma_0^{-1}P']\!]_{0,1}^{(i)}(c)\le\varsigma_0^{-s}\sup_k\sum_{\gamma:\,l(\gamma)\in c,\ k\in\operatorname{supp}\gamma}T_{k,\gamma}^s,\quad T_{k,\gamma}=\varkappa_kI_k^{-1}\beta_{0,k}^{-2}W_k(\operatorname{supp}\gamma)^{1/s}\|P'_\gamma\|_{(i)}\prod_j(I_j^{1/2}e\beta_{0,j})^{d_j(\gamma)}, \]

with \(\varkappa_k=k^{1-i}\). Let \(n_1\ge n_2\ge\dots\ge n_r\) be the modes of \(\gamma\) (each \(j\) occurs \(d_j(\gamma)\) times), and \(p=p(\gamma)\). By (3.3) \(\varkappa_k\|P_\gamma'\|_{(i)}\le C|\mu|\,k^{-3}r_0^{2-r}e^{-|p|/4}\prod_in_i^{3/2}\). Further \(I_k^{-1}\le2k^M\), \(W_k(\operatorname{supp}\gamma)^{1/s}\le2(n_1/k)^{M/2}\), \(\prod_jI_j^{d_j/2}\le\prod_in_i^{-M/2}\). Since \(\beta_{0,j}=\max(1,j/J_{-1})^D\), we have \(\beta_{0,k}^{-2}\beta_{0,n_1}\beta_{0,n_2}\le(\beta_{0,n_1}/\beta_{0,k})^2\le(n_1/k)^{2D}\) and \(\beta_{0,n_i}\le n_i^D\). So

\[ T_{k,\gamma}\le C|\mu|\Bigl(\frac e{r_0}\Bigr)^re^{-|p|/4}\Bigl(\frac k{n_1}\Bigr)^{\frac M2-3-2D}\Bigl(\frac{n_1}{n_2}\Bigr)^{\frac{M-3}2}\prod_{i\ge3}n_i^{-\frac{M-3}2+D}, \]

because \(k^{M-3}(n_1/k)^{M/2}\prod_in_i^{-(M-3)/2}=(k/n_1)^{M/2-3}(n_1/n_2)^{(M-3)/2}\prod_{i\ge3}n_i^{-(M-3)/2}\). As \(p\) is a sum of the numbers \(\pm n_i\), \(n_1\le|p|+(r-1)n_2\le(|p|+r)n_2\), and \((|p|+r)^{(M-3)/2}\le C2^re^{|p|/8}\). With (5.1) we get

\[ T_{k,\gamma}^s\le A_\gamma\,\Bigl(\frac k{n_1}\Bigr)^2,\qquad A_\gamma=C|\mu|^s\,8^{-r}\,e^{-s|p|/8}\prod_{i\ge3}n_i^{-4}. \tag{5.4}\]

*Here the localisation in \(p(\gamma)\), i.e. Proposition 3.1, is indispensable: without it the factor \((n_1/n_2)^{(M-3)/2}\) could not be controlled.*

*Step 2: families.* Let \(\epsilon_i=1\) if the \(i\)-th mode belongs to a factor \(\bar q\) and \(\epsilon_i=-1\) if it belongs to a factor \(q\); so \(p=\sum_i\epsilon_in_i\). We combine all \(\gamma\) with the same \(\mathfrak f=(r;\epsilon_1,\dots,\epsilon_r;n_3,\dots,n_r;p)\) to a *family*. (Every \(\gamma\) belongs to at least one family.) In a family \(A_\gamma=A_{\mathfrak f}\) is constant, and \(\gamma\) is determined by \(n_1\), and also by \(n_2\), because \(\epsilon_1n_1+\epsilon_2n_2=p-\sum_{i\ge3}\epsilon_in_i\).

*The \(\gamma\) of a family \(\mathfrak f\) belong to at most \(J_0+1\le2J_0\) classes of level \(0\).* There are at most \(J_0\) elements with \(n_2\le J_0\). For the others \(n_1,n_2>J_0\); so \(l(\gamma)_{\rm low}\) and \(\sum_{j>J_0}l_j\) are determined by \(\mathfrak f\), and so is \(\sum_{j>J_0}jl_j=p-\sum_{j\le J_0}jl_j\). They belong to one class.

*For fixed \(k\)* we have \(\sum_{\gamma\in\mathfrak f,\,k\in\operatorname{supp}\gamma}(k/n_1)^2\le4n_3\): there is at most one \(\gamma\) with \(n_1=k\) and at most one with \(n_2=k\), and if \(k\in\{n_3,\dots,n_r\}\), then \(\sum_{n_1\ge k}(k/n_1)^2\le2k\le2n_3\).

*Step 3: summation.* On the classes of \(\mathfrak f\) we have \(g_0=(1+|p|/J_{-1})^{sD}\le(1+|p|)^{sD}\). Hence

\[ \bigl\|[\![\varsigma_0^{-1}P']\!]^{(i)}_{0,1}\bigr\|_{g_0}\le\varsigma_0^{-s}\sum_{\mathfrak f}2J_0(1+|p|)^{sD}\,4n_3A_{\mathfrak f}\le C|\mu|^sJ_0\varsigma_0^{-s}\sum_{r\ge4}2^r8^{-r}\sum_{p\in\mathbb Z}(1+|p|)^{sD}e^{-s|p|/8}\sum_{n_3,\dots,n_r\ge1}\prod_{i\ge3}n_i^{-3}, \]

where \(2^r\) counts the signs. The last sum is \(\zeta(3)^{r-2}\le2^{r/2}\), and \(\sum_r2^r8^{-r}2^{r/2}<\infty\). ∎

*Choice of \(m_0\).* We have \(J_0\varsigma_0^{-s}=2^{(c'+\frac1{30})m_0}\). Let \(m_0\) be the largest integer with

\[ C_2|\mu|^s2^{(c'+\frac1{30})m_0}\le2^{-m_0/100}. \tag{5.5}\]

For \(|\mu|\) small \(m_0\ge m_*\), and Theorem 2 can be applied to \(H_0\) on every box \(B_0\) (with \(R_0=\varsigma_0^{-1}P'\) without its constant term, \(Q_0=0\)). As \(c'+\frac1{30}+\frac1{100}\le\frac1{22}\) and \(m_0+1\) violates (5.5),

\[ 2^{-m_0}\le C|\mu|^{22s}\le C|\mu|^{1/50}. \tag{5.6}\]

### 5.2 The tori

Let \(\mathcal G'_N\subset\mathcal V_N\) be the union of the sets \(G\) of Theorem 2 over all boxes \(B_0\) (translated into the variables \(v_i=2i\tilde v_i\)). By Theorem 2 and (5.6) \(\mathbb P(\mathcal V_N\setminus\mathcal G_N')\le2^{-m_0/2}\le C|\mu|^{1/100}\).

*Rational independence.* Let \(l^{(1)},l^{(2)},\dots\) be an enumeration of all finitely supported \(l\in\mathbb Z^{\mathbb N}\setminus\{0\}\). For each \(i\) choose \(n_i\) with \(|l^{(i)}|\le2^{m_{n_i}}\), \(\operatorname{supp}l^{(i)}\subset[1,J_{n_i}]\) and \(8\cdot2^{-m_{n_i}}\le2^{-i}|\mu|\), and put \(\gamma_i=2^{-2m_{n_i}}>0\). These numbers do not depend on \(N\). Let \(\mathcal G_N\) be the set of all \(v\in\mathcal G'_N\) with

\[ |l^{(i)}\cdot\omega(v)|>\gamma_i\qquad\text{for all }i\text{ with }\operatorname{supp}l^{(i)}\subset\{1,\dots,N\}. \tag{5.7}\]

By Theorem 2(d) \(\mathbb P(\mathcal V_N\setminus\mathcal G_N)\le C|\mu|^{1/100}+|\mu|\le C|\mu|^{1/100}\).

*The torus.* Let \(v\in\mathcal G_N\), \(\omega^{(N)}=\omega(v)\), and let \(A_j\) be as in Theorem 2. By (5.3) the torus \(\mathbf K\) has in the variables \(q\) the components \(I_j^{1/2}\bar z_j\). Let \(g_j=\overline{A_j}\) (for real \(\theta\)) and

\[ \mathbf q'_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta)),\qquad\mathbf q=\Xi(\mathbf q')\quad\text{(the }q\text{-components of }\Xi\text{ at }(\mathbf q',\overline{\mathbf q'})). \tag{5.8}\]

For functions \(f(\theta)=\sum_lf_le^{\mathrm il\cdot\theta}\) let

\[ |f|_{\mathfrak w}=\sum_l\mathfrak w(l)|f_l|,\quad\mathfrak w(l)=e^{|l|/2}\max_{j\in\operatorname{supp}l}j,\ \mathfrak w(0)=1;\qquad|f|_{[j]}=\sum_{l:\,\operatorname{supp}l\not\subset\{1,\dots,j-1\}}|f_l| . \]

\(\mathfrak w\) is submultiplicative, so \(|fh|_{\mathfrak w}\le|f|_{\mathfrak w}|h|_{\mathfrak w}\).

**Proposition 5.2.** *For \(|\mu|\) small and \(v\in\mathcal G_N\) the following holds, with \(C\) independent of \(N\).*

*(a) For every \(\theta\in\mathbb T^N\) the function \(t\mapsto\mathbf q(\theta+t\omega^{(N)})\) is a solution of \(\mathrm i\dot q_j=\partial_{\bar q_j}H^{(N)}\), \(j\le N\). \(|\omega_j^{(N)}-\lambda_j^{(N)}|\le C|\mu|^{1/7}/j\) for all \(j\le N\), and (5.7) holds.*

*(b) \(|\mathbf q'_j|_{\mathfrak w}\le2j^{2-M/2}\), \(|\mathbf q_j-\mathbf q_j'|_{\mathfrak w}\le C|\mu|j^{-5/2}\) and \(|\mathbf q_j|_{\mathfrak w}\le Cj^{-5/2}\) for all \(j\le N\).*

*(c) Let \(\mathbf q_{j,l}\) be the Fourier coefficients of \(\mathbf q_j\). For all \(j\le N\)*

\[ \bigl|\mathbf q_{j,-\mathbf e_j}-I_j^{1/2}\bigr|+\sum_{\substack{l\ne-\mathbf e_j\\\operatorname{supp}l\not\subset\{1,\dots,j-1\}}}|\mathbf q_{j,l}|\le C|\mu|^{1/15}I_j^{1/2}. \]

*(d) \(-\frac1{2\pi}\int_0^{2\pi}\mathrm{Im}\sum_{k\le N}\overline{\mathbf q_k}\,\partial_{\theta_j}\mathbf q_k\,d\theta_j=I_j\) for all \(j\le N\) and all values of the other angles.*

*Proof.* *Bounds for \(g_j\).* From \(|A|^\circ\le2^{-m_0/300}\), \(\sum_lx_l\le(\sum_lx_l^s)^{1/s}\) and (5.6) (in the form \(2^{-m_0}\le C|\mu|^{22s}\)) we get for every \(k\le N\)

\[ \sum_l\ \max_{j\in\operatorname{supp}l\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}|g_{k,l}|\,e^{|l|/2}\le2^{-m_0/(300s)}\le C|\mu|^{22/300}\le C|\mu|^{1/15}. \tag{5.9}\]

If \(l\ne0\) and \(j=\max\operatorname{supp}l\), then \(j\le2k\max(1,(I_k/I_j)^{1/2})\), because for \(j>k\) \((I_k/I_j)^{1/2}\ge2^{-1/2}(j/k)^{M/2}\ge j/(2k)\). Hence (5.9) implies

\[ |g_k|_{\mathfrak w}\le Ck|\mu|^{1/15}\qquad(k\le N). \tag{5.10}\]

(b) Since \(|e^{-\mathrm i\theta_j}|_{\mathfrak w}=e^{1/2}j\), \(|\mathbf q'_j|_{\mathfrak w}\le j^{-M/2}e^{1/2}j(1+Cj|\mu|^{1/15})\le2j^{2-M/2}\) for \(|\mu|\) small. In particular \(|\mathbf q_j'|_{\mathfrak w}\le2j^{-3/2}\), and \(2\le R\). So (3.4) gives

\[ |\mathbf q_j-\mathbf q'_j|_{\mathfrak w}=|\xi_j(\mathbf q',\overline{\mathbf q'})|_{\mathfrak w}\le\sum_\gamma\|\xi_{j,\gamma}\|_{(0)}\,2^{|\gamma|}\Pi(\gamma)^{-3/2}\le C|\mu|j^{-5/2}, \]

and \(2-\frac M2\le-\frac52\).

(a) By Theorem 2(a) \(\mathbf q'(\theta+t\omega^{(N)})\) is a solution of the equations of \(H^{(N)}\circ\Xi\), and \(\Xi\) is symplectic. By Theorem 2(c) \(|\omega_j^{(N)}-\lambda_j|\le2^{-8m_0}/j\le C|\mu|^{8/50}/j\).

(c) Let \(j\) be fixed, and note that \(\mathbf q'_{k,l}=I_k^{1/2}(\delta_{l,-\mathbf e_k}+g_{k,l+\mathbf e_k})\) and \(I_i\le2I_j\) for \(i\ge j\). By (5.9) \(\sum_l|g_{k,l}|\le C|\mu|^{1/15}\) for all \(k\). For \(k=j\) this shows that the left hand side of (c), with \(\mathbf q'\) in place of \(\mathbf q\), is at most \(C|\mu|^{1/15}I_j^{1/2}\). Moreover \(|\mathbf q'_k|_{[j]}\le2\min\{I_k^{1/2},I_j^{1/2}\}\) for all \(k\): if \(k\ge j\), then \(|\mathbf q'_k|_{[j]}\le(1+C|\mu|^{1/15})I_k^{1/2}\) and \(I_k\le2I_j\). If \(k<j\), then \(-\mathbf e_k\) does not occur in the sum \(|\mathbf q'_k|_{[j]}\), and for every \(l\) in this sum \(\operatorname{supp}(l+\mathbf e_k)\) contains an \(i\ge j\); so the factors \((I_k/I_i)^{1/2}\ge(I_k/(2I_j))^{1/2}\) and \(1\) in (5.9) give \(|\mathbf q'_k|_{[j]}\le C|\mu|^{1/15}\min\{I_j^{1/2},I_k^{1/2}\}\). So it suffices to show

\[ |\xi_j(\mathbf q',\overline{\mathbf q'})|_{[j]}\le C|\mu|I_j^{1/2}. \tag{5.11}\]

With \(|f|_1=\sum_l|f_l|\) we have \(|fh|_{[j]}\le|f|_{[j]}|h|_1+|f|_1|h|_{[j]}\) and \(|\mathbf q'_k|_1\le2I_k^{1/2}\le2k^{-M/2}\). Therefore

\[ |\mathbf q'^\gamma|_{[j]}\le|\gamma|2^{|\gamma|}\max_{i\in\operatorname{supp}\gamma}\min\{1,(I_j/I_i)^{1/2}\}\prod_kI_k^{d_k(\gamma)/2}. \]

Let \(n_1(\gamma)\) be the largest element of \(\operatorname{supp}\gamma\). If \(n_1(\gamma)\ge j\), then \(\prod_kI_k^{d_k/2}\le\Pi(\gamma)^{-M/2}\le\Pi(\gamma)^{-3/2}j^{-(M-3)/2}\). If \(n_1(\gamma)<j\), then we use \((I_j/I_i)^{1/2}\), omit the factor \(I_i^{1/2}\) from the product, and get for the maximum times the product the bound \(I_j^{1/2}\,i^{3/2}\,\Pi(\gamma)^{-3/2}\le I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}\). As \(j^{-(M-3)/2}\le2I_j^{1/2}j^{3/2}\), in both cases \(|\mathbf q'^\gamma|_{[j]}\le2\cdot4^{|\gamma|}I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}\). Multiplying by \(\|\xi_{j,\gamma}\|_{(0)}\), summing over \(\gamma\) and using (3.4) (note \(4\le R\)) we get (5.11).

(d) Let \(\varpi=-\mathrm{Im}\sum_k\bar q_kdq_k\) on \(\mathbb C^N\). Then \(d\varpi=-\mathrm i\sum_kdq_k\wedge d\bar q_k\), and by (5.3) \(\varpi\) is the form \(\alpha\) of Section 4.5. Since \(\Xi\) preserves \(d\varpi\), the form \(\Xi^*\varpi-\varpi\) is closed, hence exact, on the real points of the polydisc \(\{|q_j|\le Rj^{-3/2}\}\), which form a contractible set. So for the closed curve \(\gamma_j\) in \(\mathbb T^N\), on which \(\theta_j\) runs from \(0\) to \(2\pi\) and the other angles are constant, Theorem 2(e) gives

\[ \int_{\gamma_j}\mathbf q^*\varpi=\int_{\gamma_j}\mathbf q'^*\varpi=\int_{\gamma_j}\mathbf K^*\alpha=\int_{\gamma_j}\sum_kI_kd\theta_k=2\pi I_j.\qquad∎ \]

## 6. Proof of Theorem 1

### 6.1 The set of good potentials and the limit \(N\to\infty\)

\((v_1,\dots,v_N)\) is uniformly distributed in \(\mathcal V_N\). Let \(\mathcal G\) be the set of all \(v=(v_i)_{i\ge1}\in\mathcal V\) with \((v_1,\dots,v_N)\in\mathcal G_N\) for infinitely many \(N\). It is a Borel set, and \(\mathbb P(\mathcal G)\ge\limsup_{N\to\infty}\mathbb P(\mathcal G_N)\ge1-C|\mu|^{1/100}\).

Let \(v\in\mathcal G\) be fixed, \(V=V_v\), \(\lambda_j=\lambda_j(V)\), \(\psi_j=\psi_j(V)\) with \(\psi_j'(0)>0\), i.e. \(\langle\varphi_j,\psi_j\rangle>0\), \(L=-\partial_x^2+V\) with the domain \(H^2(0,\pi)\cap H_0^1(0,\pi)\); \(L\) is positive, and \(L^{1/2}\) has the domain \(H^1_0(0,\pi)\). For infinitely many \(N\) we have the maps \(\mathbf q^{(N)}\) and the frequencies \(\omega^{(N)}\) of Proposition 5.2; we extend them to \(\mathbb T^{\mathbb N}\) by \(\mathbf q^{(N)}(\theta)=\mathbf q^{(N)}(\theta_1,\dots,\theta_N)\), \(\mathbf q_j^{(N)}=0\) and \(\omega_j^{(N)}=0\) for \(j>N\). Since \(V^{(N)}\to V\) uniformly on \([0,\pi]\) and the eigenvalues are simple, \(\lambda_j^{(N)}\to\lambda_j\), and \(\psi_j^{(N)}\to\psi_j\) uniformly on \([0,\pi]\), for every \(j\). By Lemma 2.1(b) (and its proof, which holds for \(V\) as well)

\[ \|\psi_j^{(N)}\|_\infty\le C,\qquad\|\psi_j\|_\infty\le C\qquad(j,N\ge1). \tag{6.1}\]

*Convergence.* Let \(\mathfrak w\) be the weight of Section 5.2, now for finitely supported \(l\in\mathbb Z^{\mathbb N}\). For given \(X\) there are only finitely many \(l\) with \(\mathfrak w(l)\le X\), because then \(|l|\le2\log X\) and \(\operatorname{supp}l\subset[1,X]\) (if \(l\neq0\)). By Proposition 5.2(b) \(\sum_l\mathfrak w(l)|\mathbf q^{(N)}_{j,l}|\le Cj^{-5/2}\). By a diagonal argument we may pass to a subsequence of the \(N\) such that \(\mathbf q_{j,l}^{(N)}\to\mathbf q_{j,l}\) and \(\omega_j^{(N)}\to\omega_j\) for all \(j\) and \(l\). Then \(\sum_l\mathfrak w(l)|\mathbf q_{j,l}|\le Cj^{-5/2}\), and

\[ \sum_l(1+|l|)\,|\mathbf q_{j,l}^{(N)}-\mathbf q_{j,l}|\longrightarrow0\qquad(j\ge1). \tag{6.2}\]

Indeed \(1+|l|\le2e^{|l|/4}\le2\mathfrak w(l)^{1/2}\), so the part of the sum with \(\mathfrak w(l)>X\) is at most \(CX^{-1/2}\) for all \(N\), and the other part has finitely many terms. Put \(\mathbf q_j(\theta)=\sum_l\mathbf q_{j,l}e^{\mathrm il\cdot\theta}\). This is a continuous function on \(\mathbb T^{\mathbb N}\) with the product topology, \(\mathbf q_j^{(N)}\to\mathbf q_j\) uniformly on \(\mathbb T^{\mathbb N}\), and by Proposition 5.2

\[ |\mathbf q_j(\theta)|\le Cj^{-5/2},\qquad\bigl|\mathbf q_{j,-\mathbf e_j}-I_j^{1/2}\bigr|+\sum_{\substack{l\ne-\mathbf e_j\\\operatorname{supp}l\not\subset\{1,\dots,j-1\}}}|\mathbf q_{j,l}|\le C|\mu|^{1/15}I_j^{1/2}. \tag{6.3}\]

We define

\[ \mathcal Y(\theta)=\sum_{j\ge1}\Bigl(\frac2{\lambda_j}\Bigr)^{1/2}\mathrm{Re}\,\mathbf q_j(\theta)\,\psi_j,\qquad\mathcal Z(\theta)=\sum_{j\ge1}(2\lambda_j)^{1/2}\,\mathrm{Im}\,\mathbf q_j(\theta)\,\psi_j,\qquad\mathcal K=(\mathcal Y,\mathcal Z), \]

and \(\mathcal Y^{(N)},\mathcal Z^{(N)}\) in the same way with \(\lambda_j^{(N)},\mathbf q_j^{(N)},\psi_j^{(N)}\), \(j\le N\). By (6.3) the coefficients of \(L\mathcal Y\) and of \(L^{1/2}\mathcal Z\) are bounded by \(Cj^{2-1/2-5/2}=Cj^{-1}\) and \(Cj^{1+1/2-5/2}=Cj^{-1}\), uniformly in \(\theta\). So \(\mathcal K\) is a continuous map from \(\mathbb T^{\mathbb N}\) into \((H^2\cap H_0^1)\times H_0^1\). By (6.1), (6.3) and Proposition 5.2(b) \(\mathcal Y^{(N)}(\theta)(x)\to\mathcal Y(\theta)(x)\) uniformly on \(\mathbb T^{\mathbb N}\times[0,\pi]\).

### 6.2 The solutions

Let \(f=G'\). The equations \(\mathrm i\dot q_j=\lambda_jq_j+\mu(2\lambda_j)^{-1/2}\langle\psi_j,f(y)\rangle\) of (5.2) are equivalent to

\[ \dot{\mathsf y}_j=\mathsf z_j,\qquad\dot{\mathsf z}_j=-\lambda_j^2\mathsf y_j-\mu\langle\psi_j,f(y)\rangle,\qquad\mathsf y_j=\Bigl(\frac2{\lambda_j}\Bigr)^{1/2}\mathrm{Re}\,q_j,\quad\mathsf z_j=(2\lambda_j)^{1/2}\,\mathrm{Im}\,q_j,\quad y=\sum_j\mathsf y_j\psi_j \tag{6.4}\]

(with the upper index \((N)\)); \(\mathsf y_j,\mathsf z_j\) are the coefficients of \(y\) and \(y_t\). By Proposition 5.2(a), for \(\theta\in\mathbb T^{\mathbb N}\) and \(t\in\mathbb R\), the functions \(\mathsf y_j^{(N)}(\theta+t\omega^{(N)})\), \(\mathsf z_j^{(N)}(\theta+t\omega^{(N)})\) solve (6.4). We write these equations in integrated form and let \(N\to\infty\). The functions of \(\theta\) which occur converge uniformly to continuous functions on \(\mathbb T^{\mathbb N}\) (for \(\langle\psi_j^{(N)},f(\mathcal Y^{(N)})\rangle\) we use the uniform convergence of \(\mathcal Y^{(N)}\)), and \(\theta+t'\omega^{(N)}\to\theta+t'\omega\) in \(\mathbb T^{\mathbb N}\). So, with \(y(t)=\mathcal Y(\theta+t\omega)\) and \(z(t)=\mathcal Z(\theta+t\omega)\),

\[ y(t)-y(0)=\int_0^tz(t')\,dt',\qquad z(t)-z(0)=-\int_0^t\bigl[Ly+\mu f(y)\bigr](t')\,dt', \]

first for each coefficient, and then, since \(z\) is continuous with values in \(H_0^1\) and \(Ly+\mu f(y)\) is continuous with values in \(L^2\), as identities in \(H_0^1\) and \(L^2\). Hence \(y\in C(\mathbb R;H^2\cap H_0^1)\cap C^1(\mathbb R;H_0^1)\cap C^2(\mathbb R;L^2)\) is a solution of (1.2) with \(y_t(t)=\mathcal Z(\theta+t\omega)\). This is (i).

(ii) follows from Proposition 5.2(a): \(|\omega_j-\lambda_j|\le C|\mu|^{1/7}/j\), and \(|l^{(i)}\cdot\omega|\ge\gamma_i>0\) for all \(i\) by (5.7).

### 6.3 Actions, amplitudes, injectivity

(iii) By (6.2) \(\mathbf q_k\) has a continuous partial derivative \(\partial_{\theta_j}\mathbf q_k\), \(\partial_{\theta_j}\mathbf q_k^{(N)}\to\partial_{\theta_j}\mathbf q_k\) uniformly, and \(|\partial_{\theta_j}\mathbf q_k^{(N)}|,|\partial_{\theta_j}\mathbf q_k|\le Ck^{-5/2}\). So \(\mathcal K\) is continuously differentiable with respect to \(\theta_j\) as a map into \(H_0^1\times L^2\), and

\[ \langle\mathcal Z,\partial_{\theta_j}\mathcal Y\rangle=\sum_k2\,\mathrm{Im}\,\mathbf q_k\,\partial_{\theta_j}\mathrm{Re}\,\mathbf q_k=-\sum_k\mathrm{Im}(\overline{\mathbf q_k}\,\partial_{\theta_j}\mathbf q_k)+\partial_{\theta_j}\sum_k\mathrm{Re}\,\mathbf q_k\,\mathrm{Im}\,\mathbf q_k . \]

The integral of the last term over \(\theta_j\in[0,2\pi]\) vanishes. The first sum is the uniform limit of the corresponding sums for \(\mathbf q^{(N)}\), since the \(k\)-th term is bounded by \(Ck^{-5}\) for all \(N\). Proposition 5.2(d) gives (iii).

(iv) We have \(\langle\psi_j,\mathcal Y\rangle=(2\lambda_j)^{-1/2}(\mathbf q_j+\overline{\mathbf q_j})\). Its Fourier coefficient at \(-\mathbf e_j\) is \((2\lambda_j)^{-1/2}(\mathbf q_{j,-\mathbf e_j}+\overline{\mathbf q_{j,\mathbf e_j}})\), and the first assertion follows from (6.3). By (5.8), (5.10) and Proposition 5.2(b) \(|\mathbf q_j^{(N)}-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{1/15}j^{1-M/2}+C|\mu|j^{-5/2}\le C|\mu|^{1/15}j^{-5/2}\). With (6.1) the second assertion follows. (v) follows from (6.3), since \(\sup_\theta|\langle\psi_j,\mathcal Y(\theta)\rangle|\) is not smaller than the modulus of a Fourier coefficient.

*Injectivity.* Let \(\mathcal K(\theta)=\mathcal K(\theta')\). The solutions \(\mathcal Y(\theta+t\omega)\) and \(\mathcal Y(\theta'+t\omega)\) of (1.2) have the same initial values \((y,y_t)\) and are bounded functions of \((t,x)\); by the energy estimate for the difference (Gronwall's lemma in \(H_0^1\times L^2\)) they coincide. As \(\omega\) is rationally independent, \(\{t\omega:t\in\mathbb R\}\) is dense in \(\mathbb T^{\mathbb N}\) (Kronecker), so \(\mathcal K(\cdot+\theta)=\mathcal K(\cdot+\theta')\) on \(\mathbb T^{\mathbb N}\) by continuity. \(\mathbf q_j\) is determined by \(\mathcal K\). Comparing the Fourier coefficients of \(\mathbf q_j\) at \(l=-\mathbf e_j\), which do not vanish by (6.3), we get \(e^{-\mathrm i\theta_j}=e^{-\mathrm i\theta_j'}\) for all \(j\), i.e. \(\theta=\theta'\). As \(\mathbb T^{\mathbb N}\) is compact, \(\mathcal K\) is a homeomorphism onto its image.

### 6.4 The normal form coordinates in the limit

In this subsection \(v\in\mathcal V\) is an arbitrary fixed point, and \(\Xi^{(N)}=\mathrm{id}+\xi^{(N)}\) is the map of Proposition 3.1 for the \(N\)-th system (5.2) at \((v_1,\dots,v_N)\), \(\xi_j^{(N)}=\sum_\gamma\xi^{(N)}_{j,\gamma}q^\gamma\); coefficients with \(\operatorname{supp}\gamma\not\subset\{1,\dots,N\}\) or \(j>N\) are defined to be \(0\). \(\Xi^{(N)}\) does not depend on the actions \(I_j\).

**Lemma 6.1.** *For all \(j\) and \(\gamma\) the limit \(\xi_{j,\gamma}=\lim_{N\to\infty}\xi_{j,\gamma}^{(N)}\) exists. Let \(\xi_j=\sum_\gamma\xi_{j,\gamma}q^\gamma\) and \(\mathfrak B_r=\{q\in\mathbb C^{\mathbb N}:|q_j|\le rj^{-3/2}\}\). Then \(\Xi=\mathrm{id}+\xi\) is defined on \(\mathfrak B_{4}\), \(|\xi_j|\le C|\mu|j^{-5/2}\) there, and for \(|\mu|\) small \(\Xi\) is injective on \(\mathfrak B_4\).*

*Proof.* First, \(P_\gamma^{(N)}\) and \(\lambda_j^{(N)}\) converge for \(N\to\infty\), because \(\psi_j^{(N)}\to\psi_j\) uniformly. We show by induction on \(|\gamma|\) that the solutions \(P_\gamma^{(N)}(t)\) of (3.6) converge uniformly for \(t\in[0,1]\). By (3.6) it suffices that \(\{P,F\}_\gamma\) converges uniformly. It is a sum over \(l\) and over the pairs \((\gamma',\gamma'')\) which produce \(\gamma\) by removing \(q_l\bar q_l\); for given \(l\) there are finitely many pairs, of degrees \(<|\gamma|\), and their contributions converge by the induction hypothesis. By the estimate of Section 3.2 with \(i=0\), in which a factor \(l^{3-4}=l^{-1}\) was not used, the terms with \(l>J\) contribute at most \(C(\gamma)J^{-1}\), uniformly in \(N\) and \(t\). This proves the claim.

The coefficients of the solution \(x(\tau)=\mathrm{id}+\eta(\tau)\) of the integral equation in Section 3.3 are determined degree by degree: \(X_k(s)\) contains only monomials of degree \(\ge3\), so the part of degree \(r\) of \(X_k(s)\circ(\mathrm{id}+\eta(s))\) depends only on the parts of degree \(\le r-2\) of the \(\eta_j(s)\). A given coefficient of it is a sum over the monomials of \(X_k(s)\) and over the choices, for each of its factors \(q_j\) (or \(\bar q_j\)), of \(q_j\) or of a monomial of \(\eta_j\). For fixed \(J\) those terms in which only modes \(j\le J\) occur in the factors which are replaced by a monomial of \(\eta_j\) are finitely many and converge by induction. The other terms contribute at most \(C(\gamma)J^{-1}\), uniformly in \(N\) and \(s\), because \(|\eta_j(s)|_R\le2\varepsilon r_0j^{-5/2}\le J^{-1}\,2\varepsilon r_0j^{-3/2}\) for \(j>J\). So the coefficients converge.

By (3.4) and Fatou's lemma \(\sum_\gamma|\xi_{j,\gamma}|R^{|\gamma|}\Pi(\gamma)^{-3/2}\le C|\mu|j^{-5/2}\). As \(R\ge8\), this gives the bound for \(\xi_j\) and also \(\sup_jj^{3/2}|\xi_j(q)-\xi_j(q')|\le C|\mu|\sup_jj^{3/2}|q_j-q_j'|\) on \(\mathfrak B_4\). For \(C|\mu|<1\) the map \(\Xi\) is injective. ∎

Now let \(v\in\mathcal G\). By (5.9), (5.10) we may assume, after passing to a further subsequence, that also the functions \(\mathbf q'^{(N)}_j\) converge, uniformly on \(\mathbb T^{\mathbb N}\), to functions \(\mathbf q'_j=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))\) with \(|g_j|\le C|\mu|^{1/15}\); in particular \(\bigl||\mathbf q_j'(\theta)|^2/I_j-1\bigr|\le C|\mu|^{1/15}\) for all \(j\) and \(\theta\). We have \(|\mathbf q'^{(N)}_i|\le2i^{-M/2}\). Hence the terms with \(|\gamma|>J\) or \(n_1(\gamma)>J\) contribute to \(\xi^{(N)}_j(\mathbf q'^{(N)},\overline{\mathbf q'^{(N)}})\) at most \(C(2^{-J}+J^{-(M-3)/2})\), for all \(N\). The number of the other terms is finite. So we may pass to the limit in \(\mathbf q^{(N)}=\Xi^{(N)}(\mathbf q'^{(N)})\) and obtain \(\mathbf q=\Xi(\mathbf q')\). This is (vi). Theorem 1 is proved. ∎

## 7. Proofs of the corollaries

**Lemma 7.1.** *Let \(|\mu|\) be small, let \((I_j)\) satisfy (1.4), let \(v\) belong to the set \(\mathcal G\) of Section 6.1, and let \(\mathcal K\) and \(\omega\) be the map and the frequencies which were constructed in Section 6; they have the properties (i)–(v) of Theorem 1 and satisfy (6.3).*

*(a) Let \(\check{\mathcal K}\) be a homeomorphism of \(\mathbb T^{\mathbb N}\) onto the torus \(\mathcal K(\mathbb T^{\mathbb N})\) and \(\check\omega\in\mathbb R^{\mathbb N}\), such that \(t\mapsto\check{\mathcal K}(\theta+t\check\omega)\) is a solution \((y,y_t)\) of (1.2) for every \(\theta\). Let \(\check{\mathbf q}_{j,l}\) be the Fourier coefficients of the coordinates (1.3) of \(\check{\mathcal K}\), and assume that for every \(j\)*

\[ |\check{\mathbf q}_{j,-\mathbf e_j}|>|\check{\mathbf q}_{j,l}|\qquad\text{for all }l\ne-\mathbf e_j\text{ with }\operatorname{supp}l\not\subset\{1,\dots,j-1\}. \tag{7.1}\]

*Then \(\check\omega=\omega\), and \(\check{\mathcal K}(\theta)=\mathcal K(\theta+\theta^0)\) for all \(\theta\), with some \(\theta^0\in\mathbb T^{\mathbb N}\).*

*(b) Let \((\check I_j)\) be a second sequence with (1.4), and let \(v\) belong also to the set \(\mathcal G\) of \((\check I_j)\). If the tori of the two sequences have a common point, then they are equal, and \(\check I_j=I_j\) for all \(j\).*

*Proof.* (a) By (6.3) the coordinates of \(\mathcal K\) have the property (7.1), if \(|\mu|\) is small. The map \(\mathsf w=\mathcal K^{-1}\circ\check{\mathcal K}\) is a homeomorphism of \(\mathbb T^{\mathbb N}\), and \(\mathsf w(\theta+t\check\omega)=\mathsf w(\theta)+t\omega\), because bounded solutions of (1.2) are determined by their initial values. As \(\{t\omega:t\in\mathbb R\}\) is dense in \(\mathbb T^{\mathbb N}\) (Section 6.3), \(\{t\check\omega:t\in\mathbb R\}\) is dense, too. So \(\mathsf a(\theta)=\mathsf w(\theta)-\mathsf w(0)\), which is additive on \(\{t\check\omega\}\), is a continuous automorphism of the group \(\mathbb T^{\mathbb N}\). For finitely supported \(l\in\mathbb Z^{\mathbb N}\) the function \(e^{\mathrm il\cdot\mathsf a(\theta)}\) is a character of \(\mathbb T^{\mathbb N}\); hence \(l\cdot\mathsf a(\theta)=l^*\cdot\theta\) with an automorphism \(l\mapsto l^*\) of the group of the finitely supported vectors. The coordinates (1.3) are functions of the point of the torus, so \(\check{\mathbf q}_j=\mathbf q_j\circ\mathsf w\), i.e.

\[ \check{\mathbf q}_{j,l^*}=e^{\mathrm il\cdot\mathsf w(0)}\,\mathbf q_{j,l}\qquad\text{for all }j\text{ and }l. \]

We show \(\mathbf e_j^*=\mathbf e_j\) by induction on \(j\). Let this be true for all indices smaller than \(j\). Then \(l\mapsto l^*\) is the identity on the set of the \(l\) with \(\operatorname{supp}l\subset\{1,\dots,j-1\}\), so it maps the complement of this set onto itself. By (7.1) \(-\mathbf e_j\) is the only point of the complement at which \(|\mathbf q_{j,l}|\) is maximal, and the only one at which \(|\check{\mathbf q}_{j,l}|\) is maximal. Hence \((-\mathbf e_j)^*=-\mathbf e_j\). So \(\mathsf a=\mathrm{id}\) and \(\check{\mathcal K}(\theta)=\mathcal K(\theta+\mathsf w(0))\); moreover \(t\check\omega=t\omega\) in \(\mathbb T^{\mathbb N}\) for all \(t\), so \(\check\omega=\omega\).

(b) The tori are equal, because bounded solutions are determined by their initial values and each torus is the closure of each of its orbits (Section 6.3). By (6.3) for \((\check I_j)\) the map \(\check{\mathcal K}\) which belongs to \((\check I_j)\) satisfies the assumptions of (a). So \(\check{\mathcal K}(\theta)=\mathcal K(\theta+\theta^0)\), and (iii) gives \(\check I_j=I_j\). ∎

*Scaling.* Let \(0<A\le1\). If \(w\) is a solution of (1.2) with \(\mu=A\) and with \(\tilde G(y)=\sum_pA^{p-2}g_py^{2p}\) in place of \(G\), then \(y=A^{1/2}w\) is a solution of (1.2) with \(\mu=1\), because \(A^{-1/2}G'(A^{1/2}w)=A\,\tilde G'(w)\). The coefficients of \(\tilde G\) are bounded by \(1\). So Theorem 1 for \(\tilde G\) and \(\mu=A\) gives tori of (1.2) with \(\mu=1\) and the actions \(AI_j\).

Lemma 7.1(b) holds also for two tori of (1.2) with \(\mu=1\) which come from different small amplitudes \(A,A'\) and sequences \((I_j),(I'_j)\), where \(v\) belongs to both sets \(\mathcal G\): if they have a common point, they are equal, and \(AI_j=A'I'_j\) for all \(j\). The proof is the same, because the coordinates (1.3) are linear and (7.1) does not change if \(\check{\mathbf q}\) is multiplied by a positive number.

*Corollary 1.* Apply this with \(A=A_i\) for \(A_i\le\mu_0\). The probability of the exceptional set is at most \(CA_i^{1/100}=Ci^{-2}\). By the Borel–Cantelli lemma almost every \(v\) belongs to only finitely many exceptional sets. By (6.3) the norm of \(\mathcal K(\theta)\) in \(H^2\times H^1\) is bounded by \(C\) for the tori of Theorem 1; so it is at most \(CA_i^{1/2}\) on the \(i\)-th torus.

*Corollary 2.* *Measurability.* All constants in the proof of Theorem 1 are uniform for the sequences \(I^{\mathfrak a}\), \(\mathfrak a\in[\frac12,1]^{\mathbb N}\). The normal form, \(m_0\), the boxes and the numbers \(n_i,\gamma_i\) do not depend on \(\mathfrak a\). The coefficients of \(H_0\) in Section 5.1 are continuous functions of \((v_1,\dots,v_N,\mathfrak a_1,\dots,\mathfrak a_N)\) with continuous derivatives with respect to \(v\), and all objects of Section 4 (the coefficients of the Hamiltonians on the boxes, the bad classes, the majorants, the sets \(G_n\), the frequencies) are obtained from them by countably many operations which preserve measurability. In detail: for fixed \(N\) there are at the level \(n\) only finitely many boxes and only finitely many \(n\)-admissible vectors \(l\) with \(|l_{\rm low}|\le K_n\) (classes with \(|c_{\rm low}|>K_n\) are always bad), so there are finitely many patterns of decisions at the levels \(0,\dots,n\) (which classes are bad for which box, which boxes belong to \(G_n\)); by induction on \(n\), each is given by inequalities for functions which are Borel in \(\mathfrak a\). On each box and on the set of one pattern all coefficients are \(C^1\) in \(v\) and, with their derivatives with respect to \(v\), Borel in \(\mathfrak a\), hence jointly Borel; and a supremum over a box is a supremum over its rational points. Hence \(\mathcal G_N\), considered as a subset of the space of all \((v,\mathfrak a)\), is a Borel set, and so is the set \(\mathcal S(\mu)\) of all \((v,\mathfrak a)\) for which \(v\) belongs to the set \(\mathcal G\) of Section 6.1 for \(I=I^{\mathfrak a}\) (an upper limit of such sets). By Theorem 1 and Fubini's theorem the complement of \(\mathcal S(\mu)\) has probability at most \(C|\mu|^{1/100}\). Chebyshev's inequality gives (a).

(b) Let \(\mathcal S_i\) be the set \(\mathcal S(A_i)\) for \(\tilde G\) with \(A=A_i\). By the Borel–Cantelli lemma in the product space almost every \((v,\mathfrak a)\) belongs to \(\mathcal S_i\) for all large \(i\). By Fubini's theorem, for almost every \(v\) there are arbitrarily large \(i\) such that \(S_i=\{\mathfrak a:(v,\mathfrak a)\in\mathcal S_i\}\) has positive measure. Fix such \(v\) and \(i\). For \(\mathfrak a\in S_i\) let \(\mathcal T_{\mathfrak a}\) be the torus with the actions \(A_iI_j^{\mathfrak a}\).

By Lemma 7.1(b), applied to \(\tilde G\) and \(\mu=A_i\) with \(i\) large, these tori are pairwise disjoint. \(S_i\) is uncountable, since it has positive measure. All the tori lie in the ball of radius \(CA_i^{1/2}\) of \(H^2\times H^1\). ∎

*Corollary 3.* We go through the proof of Theorem 1. The parameters are \(\tilde v_i=V_i/(2i)\), uniformly distributed in \([-\tilde\kappa_i,\tilde\kappa_i]\), \(\tilde\kappa_i=\tau/(2i)\); this is (2.1) with \(K=0\) and \(c_0=\tau\). (The assumption \(K>1\) was used only for the convergence of \(\sum_i\kappa_i\) in (1.1), and \(1/c'\le1000(K+1)\) holds for \(K=0\).) We have \(U_{aj}=\delta_{aj}\), \(|\lambda_j-j|\le\tau/j\le\frac1{10j}\), \(\partial_{\tilde v_i}\lambda_j=\delta_{ij}\,j/\lambda_j\) and \(|j/\lambda_j-1|\le\tau/(j\lambda_j)\le\frac1{16}\). So the assertions (a) and (c) of Lemma 2.1 hold, and (b) is trivial. In the proof of Lemma 2.2 the functions \(\psi_j=\varphi_j\) do not depend on the parameters, and \(S_1(k)\), \(S_0(k)\) are both bounded by \(\sum|s(k,j_2,\dots,j_{2p})|\prod_{l\ge2}j_l^{-2}\le Ck^{-2}\). Sections 3, 4 and 5 do not change. In Section 6 we have \(\lambda_j^{(N)}=\lambda_j\), \(\psi_j^{(N)}=\varphi_j\), \(L=-\partial_x^2+V*\), and nothing else changes. The same holds for the proofs of Lemma 7.1 (\(V*\) is bounded on \(L^2\), so bounded solutions are determined by their initial values) and of Corollaries 1 and 2. ∎

## 8. What this does and does not settle

**What is proved.** For the nonlinear wave equation on \([0,\pi]\) with Dirichlet conditions, a local odd polynomial nonlinearity and a multiplicative random potential with polynomially decaying Fourier coefficients there are invariant tori of full dimension whose actions decay only polynomially. The amplitudes \(a_j\) in the sense of Bourgain's paper of 1996 are of the exact order \(j^{-(M+1)/2}\). The same holds with a random Fourier multiplier in place of the potential (Corollary 3), and for potentials of arbitrary size, if \(-\partial_x^2+V\) is positive and either all the coefficients of \(\cos kx\), \(k\ge1\), are random or the potential is symmetric (Theorem 3). For smoother *small* random potentials we obtain only actions which decrease faster; we do not prove that this is necessary. If \(\kappa_i\ge c_0e^{-\Upsilon(i)}\) with a concave function \(\Upsilon\), they may be of the order \(j^{-M}e^{-2r\Upsilon(j)}\) with a large \(r\), hence \(j^{-M}e^{-2raj}\) for random real analytic potentials (Theorem 5).

**The questions.** (The sources are given in Section 9.)

* *Bourgain 1996* constructs almost periodic solutions \(\sum_ja_j\psi_j\cos\lambda_jt+\dots\) of the equation (1.2) "subject to a strong decay assumption \(|a_j|\to0\) on the initial amplitudes \(\{a_j\}\). The argument would need to be considerably refined to reach a more realistic decay" (p. 202); at the end (p. 230) he writes that it "looks worthwhile to try to reorganize it in order to get results for a less restrictive assumption". His potentials are "typical" real analytic periodic potentials (p. 201; "periodic even", p. 215), without a smallness condition; what "typical" means is indicated only by the excision of a set of frequencies of small measure (p. 229). Theorem 1 gives a partial answer in the sense of polynomial decay, *for small random potentials of finite smoothness* with independent, uniformly distributed coefficients, and with a very large exponent \(M\); for potentials of Gevrey classes Theorem 4 gives a decay which is slower than exponential. *For small random real analytic potentials* Theorem 5 gives a partial answer in the sense of exponential decay, \(a_j\approx j^{-(M+1)/2}e^{-raj}\). (On the construction of 1996 Bourgain writes in the abstract of his paper of 2005, see Section 9, that the tori were obtained "by successive small perturbations of finite-dimensional tori, resulting in very strong compactness properties and in fact a nonexplicit decay rate of the action variables". According to the paper of Corsi, Gentile and Procesi which is quoted in Section 9 the solutions decay "at least super-exponentially".) In 1996 Bourgain does not say which decay he considers realistic. In the abstract of 2005 he calls the decay conditions of that paper "explicit and realistic"; there the amplitudes are of the order \(e^{-r|n|^{1/2}}\), for a Schrödinger equation with a random Fourier multiplier. We do not claim that our exponents are realistic. Whether polynomial decay is possible for analytic potentials is not known to us, see item 3 below.
* *Kuksin's Problem 7.1* (2002/2004) asks: "What happens under perturbations to infinite-dimensional tori (3.5) with \(n=\infty\), where the actions \(I_j>0\) decays as \(j^{-M}\) for some \(M>0\)?" The tori (3.5) there are those of a linear Hamiltonian partial differential equation in one space dimension which depends on parameters; the nonlinear string equation with a smooth potential \(V(x;a)\), which depends on a parameter \(a\), and Dirichlet conditions is his Example 3.3. For the variant of this example in which the potential has finite smoothness and depends on infinitely many parameters \(v_i\), and for the same equation with a Fourier multiplier, the answer given here is: for \(M\ge2\cdot10^6(K+1)\) the torus with the prescribed actions persists in the sense of Theorem 1, for all \(v\) outside a set of small probability. For smaller \(M\) the problem is not answered here. Nor is it answered for potentials which are smooth in \(x\), as in his Example 3.3: there we have, under lower bounds for the \(\kappa_i\), only actions which decrease faster than every power of \(j\) (Theorems 4 and 5).

**The exact quantifiers.** \(\mu\), \(G\), \(V_1\), \((\kappa_i)\) and the sequence \((I_j)\) are given; then for all \(v\) outside a set of small probability, which depends on these data, there is at least one torus with the actions \(I_j\). Corollary 1 is the statement for almost every \(v\) and a sequence of amplitudes tending to \(0\), Corollary 2 the one for most sequences \((I_j)\).

**Not settled.**

1. *The threshold for \(M\).* The condition \(M\ge2\cdot10^6(K+1)\) is far from optimal, and no attempt was made to improve it. The large number has two sources: the small exponent \(s=\frac1{1000}\), and the weights \(\beta_{n,j}\) with the large power \(D\), which compensate the number of classes at the transition to the next level. The condition \(r\ge10^6\) in Theorem 5 is far from optimal, too.

2. *The coefficients \(\langle\psi_j,y(t)\rangle\).* See Section 1.3: an estimate \(\frac12I_j\le|\mathbf q_j|^2\le2I_j\) at all points of the torus is not claimed for large \(j\), and by the computation in item 3 there it is not to be expected for typical \(v\). In Theorems 1, 3 and 4 it holds in the coordinates \(q'\) of (vi); for Theorem 5 only the weaker statement (vi′) is proved. (Bernier and Procesi, arXiv:2610.26044v1, p. 4, call an invariant torus of full dimension *maximal* if such an estimate holds for every mode at all points of the torus. In this sense the tori of Theorem 1 are maximal in the coordinates \(q'\), and presumably not in the coordinates \(q\).)

3. *Actions which decay more slowly than the powers of \(\kappa_j\).* In all our theorems the actions \(I_j\) are, for large \(j\), smaller than a large power of the lower bounds which are assumed for the numbers \(\kappa_j\): \(\kappa_i\ge c_0i^{-K}\) with \(M\ge2\cdot10^6(K+1)\) in Theorem 1, \(\kappa_i\ge c_0e^{-\Upsilon(i)}\) and \(I_j\approx j^{-M}e^{-2r\Upsilon(j)}\) with \(r\ge10^6\) in Theorem 5. In particular *we do not get polynomially decaying actions for random analytic potentials*. The obstacle is the following. At the level with the precision \(2^{-m}\) such a potential provides parameters only for the modes \(j\le Cm\). Consider the term \(q_aq_b\bar q_c\bar q_d\), \(a+b=c+d\), with four modes slightly larger than \(Cm\). For actions \(j^{-M}\) its size, relative to the action of any of these modes, is only a power of \(1/m\), so that it cannot be ignored at this level. Its divisor \(\lambda_a+\lambda_b-\lambda_c-\lambda_d\) is small, of the order \(1/a\) or smaller, and it is not controlled by the parameters of these modes, but by the asymptotic expansion of \(\lambda_j\) in powers of \(1/j\). Such expansions would have to be controlled for the perturbed frequencies during the iteration. We have not tried to do this.

4. *Large potentials.* In Theorem 1 \(\|V_v\|_\infty\) is smaller than an absolute constant. By Theorem 3 this is not necessary if all the coefficients of \(\cos kx\), \(k\ge1\), are random, or if the potentials are symmetric with respect to \(\frac\pi2\). For large potentials without symmetry, of which only the coefficients of \(\cos2ix\) are random, we need the condition (ND) of Appendix A, which can fail; an example is \(V_1=\mathfrak m+\frac38\pi^2\cos x\) (Remark 2 at the end of A.4). But it fails only on a null set of parameters, and this is sufficient for a theorem without an explicit rate for the probability (Remark 3 there). If \(-\partial_x^2+V\) has negative eigenvalues, the problem is a different one.

5. *Boundary conditions and nonlinearities.* Periodic boundary conditions are not treated: the eigenvalues come in pairs whose differences are small, and Lemma 4.6 fails. The nonlinearity is an odd polynomial in \(y\) which does not depend on \(x\) and has no linear term. Even terms, for instance \(y^2\), are excluded: the proof of Lemma 2.2 uses that the product of an even number of sines is a finite combination of cosines, and Section 3 uses \(|\gamma|\ge4\). Nonlinearities \(f(x,y)\), and analytic \(f\) which are not polynomials, are not treated. The same is true for nonlinearities which contain derivatives of \(y\): the gain of one derivative (Lemma 2.2) is used in an essential way in Lemma 4.6(c), through \(\omega_j-j=O(1/j)\).

6. *Frequencies, uniqueness, stability.* The frequencies are not prescribed. For \(N\to\infty\) the torus is obtained along a subsequence. We claim neither uniqueness nor a measurable dependence of \(\omega\) and \(\mathcal K\) on \(v\), nor linear or long time stability of the tori, nor positive measure of their union.

7. *Constants.* \(\mu_0\) is extremely small. The inequalities "for \(m_0\) large" in Section 4 form a finite list of conditions for all \(n\ge0\), which depend on \(c'\) only. If \(c'=\frac1{1000}\), they hold for \(m_0\) of the order \(2\cdot10^7\) (the decisive one is \(\Gamma_0\le2^{0.0005m_0}\) in Section 4.7), and \(|\mu|\) is of the order \(2^{-44m_0}\) or smaller.

**Remarks on the assumptions.** Condition (1.4) can be replaced by \(c\,j^{-M}\le I_j\le j^{-M}\) with any fixed \(c\in(0,1)\); the constants then depend on \(c\). In Sections 3 to 6 the nonlinearity enters only through the following properties: \(P=\mu\int_0^\pi G(y)\,dx\), which gives the equation (1.2) in Section 6.2; \(P\) is real and contains only monomials with \(|\gamma|\ge4\); the estimate of Lemma 2.2 for one large \(\rho\); the convergence of the coefficients for \(N\to\infty\); and the local Lipschitz continuity of \(f\). That the \(v_i\) are independent and uniformly distributed is used in Lemma 4.6(b), where all parameters \(v_j\), \(j\in\operatorname{supp}l\), \(j\le J_n\), are moved at the same time.

## 9. What is new and what is due to others; sources

*New (to our knowledge).* Theorem 1 and its corollaries: *polynomial decay* of the actions for tori of full dimension of the nonlinear wave equation with a non-constant, time independent, multiplicative potential and a local nonlinearity. In the proof: the classes of indices (low modes, charge and momentum of the high modes) with the estimate of Lemma 4.6(c), the weights \(\beta_{n,j}\), \(g_n\) which change with the level (Lemma 4.7), and the combination of Treschev's normalization flow, as a localisation in the momentum, with the KAM theorem (Theorem 2). Also Theorems 3, 4 and 5, whose proofs are variants of the proof of Theorem 1; in the proof of Theorem 5 the weights \(\beta_{n,j}\) are chosen such that they admit losses at the transition to the next level, which are compensated by the small probability of the bad classes.

*Not new* is the existence of tori of full dimension with very rapidly decreasing amplitudes for this equation: this is the result of Section 6 of Bourgain's paper of 1996.

We found no earlier result with polynomial decay of the actions for tori of full dimension of a wave equation, neither with a multiplicative potential nor with a Fourier multiplier. This is a statement on our search (literature up to 30 December 2026), not more. In particular, one preprint which is exactly on the subject was not accessible to us, and we know only its title: S. Li, P. Wang and X. Wu, *The existence of full-dimensional KAM tori for 1-dimensional nonlinear wave equation*, SSRN 5554672 (1 October 2025). A statement of experts on the state of the art: Corsi, Gentile and Procesi, arXiv:2309.14276v1 (25 September 2023), p. 4, list as the first results in the field, among others, "at least super-exponentially decaying almost-periodic solutions to the nonlinear wave equation with analytic multiplicative potentials [14]", where [14] is Bourgain's paper of 1996.

*The problem.*

* J. Bourgain, *Construction of approximative and almost periodic solutions of perturbed linear Schrödinger and wave equations*, Geom. Funct. Anal. 6 (1996), 201–230, read in the scan of the GDZ, Göttingen. The equation is (6.1) there, the unperturbed solution (6.3), the result Proposition 6.1.3 (p. 229); the questions quoted in Section 8 are on p. 202 and p. 230.
* S. B. Kuksin, *Fifteen years of KAM for PDE*, Amer. Math. Soc. Transl. (2) 212 (2004), 237–258, Problem 7.1; read in the preprint of 2002 (ETH Zürich, doi 10.3929/ethz-a-004447062), p. 21; Example 3.3 on p. 12.
* J. Bourgain, *Recent progress on quasi-periodic lattice Schrödinger operators and Hamiltonian PDEs*, Russian Math. Surveys 59:2 (2004), 231–246, Section 3 (read in the English translation on mathnet.ru): the question of polynomial decay for lattice systems (p. 243), which is the subject of [A]. The paper of Tong and Li which is quoted below names it as a second source of the question.

*Due to others.*

* Bourgain 1996: the use of the potential as a source of parameters for the frequencies \(\lambda_j\), the notion of amplitude in Section 1.3 ((6.3)–(6.8) there), and the existence result for very rapidly decreasing amplitudes.
* Z. Tong and Y. Li, arXiv:2610.22072v4 (20 December 2026): for the quintic Schrödinger equation on the circle with a random Fourier multiplier, tori of full dimension with actions \(\langle j\rangle^{-M}\), \(M>4\), for almost every multiplier (Theorem 1.2 there). Two ideas of their proof, the deferral of terms with small divisors and the conditional estimate of their probability on dyadic boxes, are used in [A], [B] and here in a different form.
* [A], [B]: the \(\ell^s\)-quasi-norms with \(s<1\) and the control of the postponed terms by conditional expectations; the treatment of the eigenfunctions, the choice of the parameters \(\gamma_i\) and the passage to the limit \(N\to\infty\) are those of [B] with small changes.
* D. Treschev, *Normalization flow*, arXiv:2303.02992v2 (26 June 2023): the flow in the space of Hamiltonians which is used in Section 3. Our (3.5), (3.6) are (1.6), (2.9)–(2.12) there, restricted to the fast monomials. Treschev considers finitely many degrees of freedom near a nonresonant elliptic equilibrium; the method of *continuous averaging*, from which the flow comes, is described in his lecture in the Proceedings of the ICM 2002, Vol. III, 383–392, arXiv:math/0304459v1, (1.4)–(1.9). What we add in Proposition 3.1 are estimates for infinitely many modes, uniform in \(N\), with the factor \(e^{-|p(\gamma)|/4}\) after the time \(1\).
* The identity (A.2) is well known in the inverse spectral theory of the Dirichlet problem. An equivalent form is Theorem 1.2.3(ii) in the dissertation of M. Al Ghafli, *An inverse eigenvalue problem for the Schrödinger equation on the unit ball of \(\mathbb R^3\)*, 2019, doi 10.13023/etd.2019.464; there the case of our operator is attributed to the book *Inverse spectral theory* of J. Pöschel and E. Trubowitz, which was not accessible to us.
* The use of the asymptotics \(\omega_j=j+O(1/j)\) in order to treat infinitely many conditions for \(\omega_a-\omega_b\) by finitely many is standard in the KAM theory for wave equations with tori of finite dimension (see for instance the measure estimate in arXiv:2611.26634v1, Appendix A.2, (75), (76), where it is attributed to a paper of J. Pöschel of 1996); Lemma 4.6(c) is an argument of this kind. The scheme "finite dimension with uniform constants, then compactness" is standard as well.

*Related results on wave equations with a Fourier multiplier \(V*\) in place of the potential.* H. Cong and X. Yuan, arXiv:1905.08398v1 (21 May 2019; Ann. Inst. H. Poincaré C 38 (2021), 759–786), Theorem 1.4: for \(u_{tt}=u_{xx}-V*u-u^3\) with Dirichlet conditions, tori of full dimension with prescribed frequencies and \(\frac14\epsilon^2e^{-2rn^\theta}\le I_n\le4\epsilon^2e^{-2rn^\theta}\), \(0<\theta<1\). They quote Kuksin's question for actions \(I_n\sim|n|^{-C}\) (p. 3 there); Corollary 3 answers it for this kind of equation, for large \(C\) and small multipliers. H. Cong, S. Li and X. Wu, arXiv:2505.06526v2 (22 August 2026), Theorem 1.4: a Klein–Gordon equation on the circle, actions of the order \(|n|^{-2p}e^{-2r(\ln|n|)^\sigma}\), \(2<\sigma\le3\). Both papers show linear stability of the tori, which we do not. S. Marrocco, *Dynamics of some Kirchhoff-type PDEs*, doctoral thesis, 2026, hdl.handle.net/11590/547796, Chapter 4 (the introduction and the statements were read): an equation with linear dispersion, a Fourier multiplier and a nonlocal nonlinearity of Kirchhoff type; tori with all modes excited whose actions decay faster than every power (Theorem 1.2.9), and solutions of finite regularity which are supported on sparse sets of modes (Theorem 1.2.10).

*Related results on Schrödinger equations with a Fourier multiplier or a convolution potential, with explicit rates.* J. Bourgain, *On invariant tori of full dimension for 1D periodic NLS*, J. Funct. Anal. 229 (2005), 62–94: for the quintic equation on the circle and suitable multipliers, tori with \(\frac12e^{-r|n|^{1/2}}<|q_n|<2e^{-r|n|^{1/2}}\), \(r>0\) arbitrary. (Read: the abstract on the page of the publisher, which contains the theorem and a comparison with the earlier results; the paper itself was not read. The rate is also quoted in the introductions of the following papers.) H. Cong, arXiv:2103.14777v1 (27 March 2021; Math. Ann. 390 (2024), 671–719): \(I_n\sim e^{-\ln^\sigma|n|}\), \(\sigma>2\). L. Biasco, J. E. Massetti and M. Procesi, arXiv:1903.07576v2 (8 January 2020; Ann. Inst. H. Poincaré C 38 (2021), 711–758) and arXiv:2106.00499v3 (9 December 2022; Duke Math. J. 172 (2023), 2643–2714): almost periodic solutions with fewer restrictions on the actions, in the second paper also of finite regularity, "being mainly supported on sparse set of Fourier's modes". Without conservation of momentum: H. Cong, L. Mi, Y. Shi and Y. Wu, arXiv:1903.00127v1 (1 March 2019; Discrete Contin. Dyn. Syst. 39 (2019), 6599–6630), and Y. Wu, arXiv:2512.16283v1 (18 December 2025), for the nonlinearity \(f(x)|u|^4u\) with \(f\) of Gevrey class. L. Corsi, G. Gentile and M. Procesi, arXiv:2309.14276v1 (25 September 2023): convolution potentials of class \(C^p\), \(p\) arbitrary, and solutions of Gevrey class. (Read: abstracts and introductions.)

*Related results on other problems.* Bernier and Procesi, arXiv:2610.26044v1 (19 October 2026), Corollary 2.5: tori of full dimension for the Schrödinger equation on the circle without potential and without parameters, with fast decaying actions. Y. Dong, W. Jian and X. Yuan, arXiv:2611.26634v1 (12 October 2026): the nonlinear wave equation with a white noise potential on \((0,\pi)\) and Dirichlet conditions, tori of finite dimension for almost every realisation (Theorem 1.1 there; the introduction, the theorem and Appendix A.2 were read).

## Appendix A. Potentials which are not small

### A.1 The result

In Theorem 1 the maximum norm of the potential is small. Here we remove this assumption. For large potentials the parameters \(v_i\) in the even Fourier coefficients alone may not be sufficient to move the frequencies independently, and we admit that the other coefficients are random, too. Let \(V_1\in L^\infty(0,\pi)\) be real valued, \(K>1\), \(\kappa_i\ge c_0i^{-K}\), \(\kappa_i'\ge0\), \(\sum_i(\kappa_i+\kappa_i')<\infty\), and

\[ V_v(x)=V_1(x)-2\sum_{i\ge1}v_i\cos2ix-2\sum_{i\ge1}v_i'\cos(2i-1)x, \tag{A.1}\]

with independent random variables \(v_i,v_i'\), uniformly distributed in \([-\kappa_i,\kappa_i]\) and \([-\kappa_i',\kappa_i']\) (so \(v_i'=0\) if \(\kappa_i'=0\)). In this appendix \(v\) stands for all these parameters together, \(\mathcal V\) is the product of all the intervals, and \(\mathbb P\) is the law of \(v\) on \(\mathcal V\). We assume

* **(P)** \(-\partial_x^2+V_v\) (with Dirichlet conditions) is positive for every \(v\in\mathcal V\);
* **(ND)** for every \(v\in\mathcal V\): if \(\sum_jj|c_j|<\infty\), and if \(h=\sum_jc_j\,\psi_j(V_v)^2\) satisfies \(\int_0^\pi\cos(2ix)\,h\,dx=0\) for all \(i\ge1\) and \(\int_0^\pi\cos((2i-1)x)\,h\,dx=0\) for all \(i\) with \(\kappa_i'>0\), then \(c=0\).

**Theorem 3.** *Let \(p_{\max}\ge2\) and \(M\ge2\cdot10^6(K+1)\). If (P) and (ND) hold, then all assertions of Theorem 1 and of the Corollaries 1 and 2 are true for the equation (1.2) with the potentials (A.1), with constants \(C\) and \(\mu_0\) which depend on \(V_1,(\kappa_i),(\kappa_i'),K,c_0,p_{\max},M\). In (vi) the map \(\Xi\) depends not only on \(V,\mu,G\), but also on the constant \(C_0\) of A.4, i.e. on \(V_1,(\kappa_i),(\kappa_i')\); it does not depend on \((I_j)\). The condition (ND) is satisfied in each of the following cases:*

* *(F) \(\kappa_i'>0\) for all \(i\ge1\);*
* *(S) \(V_1(\pi-x)=V_1(x)\), and \(\kappa_i'=0\) for all \(i\).*

So if all the coefficients of \(\cos kx\), \(k\ge1\), are random, there is no condition on the bounded function \(V_1\) and no smallness condition on the random part, except for the positivity of the operator, without which \(y=0\) is not an elliptic equilibrium of the linear equation. (P) holds, for instance, if \(V_1-2\sum_i(\kappa_i+\kappa_i')>-1\) almost everywhere, since \(-\partial_x^2\ge1\). *Example.* \(V_1=\mathfrak m\) constant: then (1.2) is a nonlinear Klein–Gordon equation with the mass term \(\mathfrak my\) and a random potential; here (S) is sufficient. The numbers \(\kappa_i'\) in (F) may be as small as we like, only the constants depend on them.

In this appendix \(C,C_0,\dots\) depend on the data named in the theorem. Let \(\mathcal K_0=\{V_v:v\in\mathcal V\}\). Since \(\sum_i(\kappa_i+\kappa_i')<\infty\), \(v\mapsto V_v\) is a continuous map from the compact space \(\mathcal V\) (product topology) into \(L^\infty(0,\pi)\); so \(\mathcal K_0\) is compact in \(L^\infty(0,\pi)\). For \(N\ge1\) let \(V^{(N)}\) be the potential (A.1) with \(v_i=v_i'=0\) for \(i>N\), and \(\mathcal V_N\) the corresponding product of intervals. So \(V^{(N)}\in\mathcal K_0\). As in (2.1) we use the parameters \(\tilde v_i=v_i/(2i)\), \(\tilde v_i'=v_i'/(2i)\), and in the norm \(\|\cdot\|_{(1)}\) of Section 2.1 the sum is extended over all parameters \(\tilde v_i\), and \(\tilde v_i'\) with \(\kappa'_i>0\), \(i\le N\).

### A.2 Eigenvalues and eigenfunctions

**Lemma A.1.** *Let \(V\in L^\infty(0,\pi)\) be real valued, with the normalised Dirichlet eigenfunctions \(\psi_j\). If \(c\in\ell^1\) and \(\sum_jc_j\psi_j^2\) is constant, then \(c=0\). In the cases (F) and (S) the condition (ND) holds.*

*Proof.* (This is an argument from the inverse spectral theory of the Dirichlet problem, see Section 9.) Let \(\nu_j\) be the eigenvalues, \(m\ge1\), and let \(\chi\) be a solution of \(-\chi''+V\chi=\nu_m\chi\) with \(\psi_m\chi'-\psi_m'\chi=1\); \(\psi_j\) and \(\chi\) belong to \(W^{2,\infty}(0,\pi)\). We claim

\[ \int_0^\pi\psi_j^2\,(\psi_m\chi)'\,dx=\tfrac12\delta_{jm}\qquad(j\ge1). \tag{A.2}\]

Let \(f=\psi_j\), \(g=\psi_m\), \([f,g]=fg'-f'g\). As \(f(0)=f(\pi)=0\),

\[ 2\int_0^\pi f^2(g\chi)'dx=\int_0^\pi\bigl(f^2(g\chi)'-(f^2)'g\chi\bigr)dx=\int_0^\pi\bigl(f\chi\,[f,g]+fg\,[f,\chi]\bigr)dx . \]

For \(j=m\) we have \([f,g]=0\), \([f,\chi]=1\), and the right hand side is \(\int f^2=1\). For \(j\ne m\) we have \([f,g]'=(\nu_j-\nu_m)fg\) and \([f,\chi]'=(\nu_j-\nu_m)f\chi\), so the last integrand is \((\nu_j-\nu_m)^{-1}\bigl([f,g]\,[f,\chi]\bigr)'\), and \([f,g]\) vanishes at \(0\) and \(\pi\). This proves (A.2).

Let \(h=\sum_jc_j\psi_j^2\) be constant; the series converges uniformly, because \(\sup_j\|\psi_j\|_\infty<\infty\) (see the bound \(|U_{aj}|\le\bar u_{aj}\) in the proof of the next lemma, which holds with \(b_*=\|V\|_\infty\) for every \(V\)). By (A.2) \(\frac12c_m=\int_0^\pi h\,(\psi_m\chi)'dx=h\,\bigl[\psi_m\chi\bigr]_0^\pi=0\) for all \(m\).

Let \(h\) be as in (ND); \(h\) is continuous. In the case (F) \(h\) is orthogonal to \(\cos kx\) for all \(k\ge1\), hence constant, because the functions \(\cos kx\), \(k\ge0\), are complete in \(L^2(0,\pi)\). In the case (S) \(V_v\) is symmetric with respect to \(\frac\pi2\), and since the eigenvalues are simple, \(\psi_j(\pi-x)=\pm\psi_j(x)\); so the functions \(\psi_j^2\) and \(h\) are symmetric, too. The functions \(\cos2ix\), \(i\ge0\), are complete in the space of the symmetric functions in \(L^2(0,\pi)\), and again \(h\) is constant. So \(c=0\) in both cases. ∎

**Lemma A.2.** *Let the sign of \(\psi_j\) be fixed by \(\psi_j'(0)>0\). There is \(C\) such that for all \(N\) and \(a,j\ge1\) the functions \(\lambda_j,U_{aj}\) are \(C^1\) on \(\mathcal V_N\), (b) and (c) of Lemma 2.1 hold, \(\lambda_j\ge j/C\), and*

\[ |\lambda_j-j|\le\frac Cj\ (j\ge1),\qquad\sum_{i\le N}\bigl(\sup|\partial_{\tilde v_i}(\lambda_j-\tilde v_j)|+\sup|\partial_{\tilde v_i'}\lambda_j|\bigr)\le\frac Cj\ (j\le N). \tag{A.3}\]

*Proof.* Let \(b_*=\sup\{\|V\|_\infty:V\in\mathcal K_0\}\). Then \(|\lambda_j^2-j^2|\le b_*\). The eigenvalues are simple and depend continuously on \(V\in\mathcal K_0\). By (P) and the compactness of \(\mathcal K_0\) we get \(\lambda_j^2\ge j^2/C\) and \(|\lambda_j^2-\lambda_b^2|\ge|j^2-b^2|/C\) for \(b\ne j\), uniformly on \(\mathcal K_0\): this is clear for \(j^2\ge2b_*\) and \(|j^2-b^2|\ge4b_*\) respectively, and only finitely many cases remain. Now we follow the proof of Lemma 2.1. For the additional parameters we have, as in (2.3), \(\partial_{v_i'}W_{ab}=\mathbf 1_{\{a+b=2i-1\}}-\mathbf 1_{\{|a-b|=2i-1\}}\), so \(\partial_{v_i'}W_{jj}=0\) and

\[ \sum_ii\bigl(|\partial_{v_i}W_{ab}|+|\partial_{v_i'}W_{ab}|\bigr)\le\tfrac{a+b+1}2+\tfrac{|a-b|+1}2\le2\max(a,b). \]

We call the finitely many pairs \(a\ne j\) with \(|a^2-j^2|<2b_*\) exceptional. For the other pairs \(|\lambda_j^2-a^2|\ge\frac12|a^2-j^2|\). Let \(\bar u_{aj}=2b_*/|a^2-j^2|\) for \(a\neq j\) and \(\bar u_{jj}=1\); then \(|U_{aj}|\le\bar u_{aj}\) in all cases (note \(|U_{aj}|\le1\)). With these \(\bar u_{aj}\) let \(s_{aj}\) be defined as in Section 2.1 (with the additional terms \(\kappa_i'|\partial_{v_i'}W_{ab}|\) in \(W^\kappa_{ab}\)), so \(\|s_{\cdot j}\|_{\ell^2}\le C\), and let \(\tilde u_{aj}=2s_{aj}/|a^2-j^2|\) for the pairs \(a\ne j\) which are not exceptional, \(\tilde u_{aj}=1\) for \(a=j\) and for exceptional pairs. Then \(|U_{aj}|\le\tilde u_{aj}\) and \(\sum_{a\ne j}\max(a,j)\tilde u_{aj}\le C\). The rest of the proof is the same, except that the constants are no longer small. In (a) we obtain \(\sum_ii\bigl(\sup|\partial_{v_i}(\lambda_j^2-v_j)|+\sup|\partial_{v_i'}\lambda_j^2|\bigr)\le C\), and since \(\partial_{\tilde v_i}(\lambda_j-\tilde v_j)=\frac i{\lambda_j}\partial_{v_i}(\lambda_j^2-v_j)+\delta_{ij}(\frac j{\lambda_j}-1)\) and \(\partial_{\tilde v_i'}\lambda_j=\frac i{\lambda_j}\partial_{v_i'}\lambda_j^2\), (A.3) follows. ∎

The proof of Lemma 2.2 uses only (b) and (c) of Lemma 2.1. So Lemma 2.2 holds, with a constant which depends also on \(\mathcal K_0\).

### A.3 The potential as a source of parameters

For \(V\in\mathcal K_0\) and \(i,j\ge1\) let

\[ B_{ji}(V)=-\frac{2i}{\lambda_j(V)}\int_0^\pi\cos(2ix)\,\psi_j(V)^2\,dx,\qquad B_{ji}'(V)=-\frac{2i}{\lambda_j(V)}\int_0^\pi\cos((2i-1)x)\,\psi_j(V)^2\,dx\ \text{ if }\kappa_i'>0, \]

and \(B'_{ji}(V)=0\) if \(\kappa_i'=0\). For \(V=V^{(N)}\) and \(i,j\le N\) these are the derivatives \(\partial_{\tilde v_i}\lambda_j^{(N)}\) and \(\partial_{\tilde v_i'}\lambda_j^{(N)}\), by first order perturbation theory. Let \(E(V)=B(V)-1\). We consider \(E(V)\) and \(B'(V)\) as operators on \(\ell^\infty(\mathbb N)\) with the norm \(\|E\|=\sup_j\sum_i|E_{ji}|\).

**Lemma A.3.** *There are \(C_0\ge1\), \(J_*\in\mathbb N\) and \(\delta_0>0\) with the following property. Let \(N\ge J\ge J_*\), \(V\in\mathcal K_0\), and \(\varepsilon\in\{-1,0,1\}^N\) with \(\varepsilon_j=0\) for \(j>J\). There are \(e,e'\in\mathbb R^N\) with \(|e_i|,|e_i'|\le C_0\), \(e_i=0\) for \(i>J\), \(e_i'=0\) for \(i>J_*\) and for \(\kappa_i'=0\), and*

\[ \Bigl|\sum_i\bigl(e_i\,\partial_{\tilde v_i}+e_i'\,\partial_{\tilde v_i'}\bigr)\lambda_j^{(N)}(v)-\varepsilon_j\Bigr|\le\tfrac1{16}\qquad\text{for all }j\le N\text{ and all }v\in\mathcal V_N\text{ with }\|V_v^{(N)}-V\|_\infty\le\delta_0. \]

*Proof.* *Properties of \(E\) and \(B'\).* The entries \(E_{ji}(V)\), \(B'_{ji}(V)\) are continuous functions of \(V\in\mathcal K_0\). By (A.3), for \(N\to\infty\), \(\sum_i(|E_{ji}(V)|+|B'_{ji}(V)|)\le C/j\) for all \(j\) and \(V\in\mathcal K_0\). For fixed \(j\) the function \(h=\psi_j^2\) satisfies \(h'(0)=h'(\pi)=0\), so \(\int\cos(kx)h\,dx=-\frac1{k^2}\int\cos(kx)h''dx\), and by the Cauchy–Schwarz inequality \(\sum_{i>X}(|E_{ji}(V)|+|B'_{ji}(V)|)\le C(j)X^{-1/2}\) for \(X\ge j\), uniformly on \(\mathcal K_0\) (for fixed \(j\) the functions \(\psi_j,\psi_j',\psi_j''\) are bounded uniformly on \(\mathcal K_0\)). Consequently

\[ \eta(X)=\sup_{V\in\mathcal K_0}\sup_j\sum_{i>X}\bigl(|E_{ji}(V)|+|B'_{ji}(V)|\bigr)\to0\qquad(X\to\infty): \]

the rows \(j>Y\) contribute at most \(C/Y\), and for the finitely many rows \(j\le Y\) the tails are uniformly small. It follows also that \(E\) and \(B'\) are continuous functions of \(V\in\mathcal K_0\) in the norm of operators.

*A lower bound for the transposed operators.* Let \((E^{\mathsf T}c)_i=\sum_jc_jE_{ji}\) and \((B'^{\mathsf T}c)_i=\sum_jc_jB'_{ji}\) for \(c\in\ell^1(\mathbb N)\). We claim that there is \(C_1\) such that

\[ \|c\|_{\ell^1}\le C_1\bigl(\|c+E(V)^{\mathsf T}c\|_{\ell^1}+\|B'(V)^{\mathsf T}c\|_{\ell^1}\bigr)\qquad(c\in\ell^1,\ V\in\mathcal K_0). \tag{A.4}\]

Otherwise there are \(V_n\in\mathcal K_0\) and \(c^{(n)}\) with \(\|c^{(n)}\|_{\ell^1}=1\), for which the bracket tends to \(0\). We may assume \(V_n\to V\in\mathcal K_0\); by the continuity of \(E,B'\) the bracket with \(V\) in place of \(V_n\) tends to \(0\), too. The operator \(E(V)^{\mathsf T}\) on \(\ell^1\) is compact, as the limit in norm of the operators of finite rank which one gets by omitting the rows \(j>Y\) of \(E\). So for a subsequence \(E(V)^{\mathsf T}c^{(n)}\) converges, and then \(c^{(n)}\) converges to some \(c\) with \(\|c\|_{\ell^1}=1\), \(c+E(V)^{\mathsf T}c=0\), \(B'(V)^{\mathsf T}c=0\). This means \(\int_0^\pi\cos(2ix)h\,dx=0\) for all \(i\), and \(\int_0^\pi\cos((2i-1)x)h\,dx=0\) if \(\kappa_i'>0\), for \(h=\sum_jc_j\lambda_j^{-1}\psi_j^2\). As \(\lambda_j\ge j/C\), (ND) gives \(c=0\), a contradiction.

*Solution of a linear equation.* Let \(V\in\mathcal K_0\) and \(r\in\ell^\infty\). By (A.4) \((c+E^{\mathsf T}c,B'^{\mathsf T}c)\mapsto\sum_jr_jc_j\) is a well defined linear functional on a subspace of \(\ell^1\oplus\ell^1\), with a norm \(\le C_1\|r\|_\infty\). We extend it to \(\ell^1\oplus\ell^1\) with the same norm (Hahn–Banach). The extension is given by a pair \((\hat e,\hat e')\) of bounded sequences with \(\|\hat e\|_\infty,\|\hat e'\|_\infty\le C_1\|r\|_\infty\). Inserting the unit vectors \(c=\mathbf e_j\) we find

\[ \hat e_j+(E(V)\hat e)_j+(B'(V)\hat e')_j=r_j\qquad(j\ge1). \tag{A.5}\]

*Choice of \(e\), \(e'\).* Let \(\hat e,\hat e'\) be the solution of (A.5) for \(r=\varepsilon\). Let \(e_i=\hat e_i\) for \(i\le J\), \(e_i'=\hat e_i'\) for \(i\le J_*\) with \(\kappa_i'>0\), and \(e_i,e_i'=0\) otherwise. Put \(z_j=\sum_i(B_{ji}(V)e_i+B'_{ji}(V)e'_i)=e_j+(E(V)e)_j+(B'(V)e')_j\). For \(j\le J\) we have \(|z_j-\varepsilon_j|\le2C_1\sup_{X\ge J_*}\eta(X)\) by (A.5), and for \(j>J\) \(|z_j|\le C_1C/J\). Both are at most \(\frac1{32}\), if \(J_*\) is large. If \(V'\in\mathcal K_0\) and \(\|V'-V\|_\infty\le\delta_0\), we may replace \(V\) by \(V'\) in \(z_j\) with an error of at most \(C_1(\|E(V')-E(V)\|+\|B'(V')-B'(V)\|)\le\frac1{32}\), if \(\delta_0\) is small (uniform continuity). So the assertion holds with \(C_0=C_1\). ∎

### A.4 The changes in Sections 3 to 6

We enlarge \(C_0\) such that also \(|\lambda_j-j|\le C_0/j\) and \(\sum_i(\sup|\partial_{\tilde v_i}\lambda_j|+\sup|\partial_{\tilde v_i'}\lambda_j|)\le C_0\) for all \(j\le N\).

*Section 3.* We call \(\gamma\) fast if \(|p(\gamma)|\ge2C_0|\gamma|\). Then \(|D_\gamma-p(\gamma)|\le C_0|\gamma|\le\frac12|p(\gamma)|\) for fast \(\gamma\), so (3.1) holds. Let \(A=2C_0+6\) and \(w_\gamma(t)=(e^{-At}\rho)^{|\gamma|-2}e^{t|p(\gamma)|/4}\). Then (3.7) holds: with \(\tau=t-s\) and \(|\gamma|-2\ge\frac12|\gamma|\) the exponent is at most \(-(C_0+3)\tau|\gamma|+\frac12C_0\tau|\gamma|\) if \(\gamma\) is not fast, and for fast \(\gamma\) the norm of the exponential is at most \(e^{-\tau|p(\gamma)|/2}(1+C_0\tau|\gamma|)\), so that the exponent is at most \(-(C_0+3)\tau|\gamma|-\frac14\tau|p(\gamma)|+C_0\tau|\gamma|\). The rest of Section 3 does not change. So Proposition 3.1 holds with \(e^{-A}\) and \(e^{-A-1}\) in place of \(e^{-6}\) and \(e^{-7}\).

*Section 4.* In Theorem 2 we allow that there are more parameters than modes: let \(\Lambda'\) be a finite set disjoint from \(\Lambda\), \(B_0=\prod_{i\in\Lambda\cup\Lambda'}[v_i^0-\tau_i,v_i^0+\tau_i]\), \(0<\tau_i\le2^{-m_0}\). The boxes of generation \(n\) are defined as before, the sums over the derivatives \(\partial_{v_i}\) are extended over \(i\in\Lambda\cup\Lambda'\), and (4.9) is assumed for \(j\in\Lambda\). We replace (H1) by the following condition with a constant \(C_0\ge1\).

* **(H1′)** For all \(j\in\Lambda\) \(|\omega_j^{(0)}(v)-j|\le C_0/j\) and \(\sum_i\sup_{B_0}|\partial_{v_i}\omega_j^{(0)}|\le C_0\). There is \(\Lambda'_*\subset\Lambda'\) with at most \(J_0\) elements and with \(\tau_i\ge\frac122^{-m_0}\) for \(i\in\Lambda_*'\), such that for every \(n\ge0\) and every \(\varepsilon\in\{-1,0,1\}^\Lambda\) with \(\varepsilon_j=0\) for \(j>J_n\) there is \(e\in\mathbb R^{\Lambda\cup\Lambda'}\) with \(|e_i|\le C_0\), \(e_i=0\) for all \(i\in\Lambda\) with \(i>J_n\) and for all \(i\in\Lambda'\setminus\Lambda_*'\), and \(|\sum_ie_i\partial_{v_i}\omega_j^{(0)}(v)-\varepsilon_j|\le\frac1{16}\) for all \(j\in\Lambda\), \(v\in B_0\).

*Then Theorem 2 holds with \(m_*\) depending on \(c'\) and \(C_0\), and with the bound \(2^{-0.9m_n}\) in (d).* The condition (4.10) is replaced by

\[ |\omega_j-j|\le\frac{2C_0}j,\qquad\sum_i\sup_{B_n}\bigl|\partial_{v_i}(\omega_j-\omega_j^{(0)})\bigr|\le\frac1{16C_0}\qquad(j\in\Lambda), \tag{A.6}\]

which is preserved in the iteration by (4.16) for \(m_0\) large. (H1) and (4.10) were used only in the proof of Lemma 4.6, which changes as follows.

(a) If \(c_{\rm low}=0\), then \(|D_l|\ge1-4C_0/J_0\ge\frac12\) for \(m_0\) large (here the decay of \(\omega_j-j\) is used, too). In (4.11) and in the estimate of the norm \(\frac98(K_n+2)\) becomes \(2C_0(K_n+2)\), which is irrelevant for \(m_0\) large.

(b) Let \(\varepsilon_j=\operatorname{sgn}l_j\) for \(j\le J_n\), \(\varepsilon_j=0\) for \(j>J_n\), and let \(e\) be the vector in (H1′). By (A.6) \(\frac d{dt}D_l(w+te)\ge|c_{\rm low}|-(\frac1{16}+\frac1{16})(|c_{\rm low}|+2)\ge\frac12|c_{\rm low}|\). The faces of \(B_n\) through which the direction \(e\) enters are orthogonal to the axes \(i\) with \(e_i\ne0\); these are at most \(2J_n\) axes, \(|e\cdot\nu|=|e_i|\le C_0\) there, and the corresponding sides of \(B_n\) have at least the length \(2^{-m_n}\). So the conditional probability is at most \(2C_0J_n2^{m_n}\cdot4\chi\) instead of \(4\cdot2^{m_n}\chi\).

(c) \(|D_l-D_\infty|\le4C_0/\underline a(l)\). If \(\underline a(l)>1/\psi\), then \(|D_\infty(v)|<2\chi_n+4C_0\psi\le5C_0\psi\), and the conditional probability in (c) is at most \(8C_0J_n2^{m_n}(5C_0\psi+2\psi^{-1}\chi_n)\le CJ_n2^{-0.95m_n}\le2^{-0.94m_n}\), as \(J_n\le2^{0.001m_n}\).

In Section 4.8 we now have \(\mathbb E(S_1\mid\mathfrak F_n)\le4\cdot2^{-0.94m_n}\), and Markov's inequality gives the same bound \(2^{-0.7m_n}\), since \(0.105-0.94+0.04<-0.7\). The probability in (d) is at most \(8C_0J_n2^{m_n}\cdot2\cdot2^{-2m_n}\le2^{-0.9m_n}\). Nothing else changes in Section 4.

*Sections 5 and 6.* We take \(\rho=e^Ar_0\) and only \(N\ge J_*\). The modes are \(\Lambda=\{1,\dots,N\}\) with the parameters \(\tilde v_i\); \(\Lambda'\) is the set of the \(i\le N\) with \(\kappa_i'>0\), considered as different from the elements of \(\Lambda\), with the parameters \(\tilde v_i'\); \(\Lambda_*'\) consists of the \(i\in\Lambda'\) with \(i\le J_*\). The boxes \(B_0\) are defined as in Section 5.1, for the parameters \(\tilde v_i'\) in the same way as for the \(\tilde v_i\). If \(m_0\) is large, then \(J_0\ge J_*+1\), and \(\kappa_i'/(2i)>2^{-m_0}\) for the finitely many \(i\in\Lambda_*'\), so that \(\tau_i\ge\frac122^{-m_0}\) for these \(i\); and for two points \(v,v^*\) of \(B_0\) we have

\[ \|V_v-V_{v^*}\|_\infty\le2\sum_i\bigl(\min(2\kappa_i,4i2^{-m_0})+\min(2\kappa_i',4i2^{-m_0})\bigr)\le\delta_0. \]

So by (A.3) and Lemma A.3 with \(J=\min(\lfloor J_n\rfloor,N)\) the frequencies \(\omega_j^{(0)}=\lambda_j^{(N)}\) satisfy (H1′) on every box \(B_0\). In Section 5.2 the numbers \(n_i\) are chosen with \(2^{-0.9m_{n_i}}\le2^{-i}|\mu|\). In Section 6.1 the sign of \(\psi_j\) is fixed by \(\psi_j'(0)>0\); \(\psi_j^{(N)}\to\psi_j\) uniformly also in this case. The smallness of the potential was not used elsewhere, and the proofs of Lemma 7.1 and of the corollaries do not change. This proves Theorem 3. ∎

*Remarks.* 1. For small potentials and \(\kappa_i'=0\) (ND) holds without symmetry: \(\|E(V)\|\le\frac1{16}\) by Lemma 2.1(a), so \(1+E^{\mathsf T}\) is injective on \(\ell^1\), and this is (ND); so Theorem 1 is a special case of Theorem 3, except for the dependence of the constants.

2. *If only the even coefficients are random, (ND) can fail for large potentials which are not symmetric.* Let \(a\ne b\) be odd positive integers, \(\alpha=\frac{a\pi}2\), \(\beta=\frac{b\pi}2\), and \(V=\mathfrak m+t\cos x\) with \(\mathfrak m\in\mathbb R\), \(t=\frac12\alpha\beta\); for instance \(t=\frac38\pi^2\). *There is a function \(f\ne0\), \(f=-2\sum_{i\ge1}w_i\cos2ix\) with \(\sum_i|w_i|<\infty\), such that \(\int_0^\pi f\,\psi_j(V)^2dx=0\) for all \(j\).* So all eigenvalues of \(-\partial_x^2+V\) are stationary in the direction \(f\). For the proof let

\[ \Phi(x,y)=\cos(\alpha\mathsf p+\beta\mathsf r)-\cos(\beta\mathsf p+\alpha\mathsf r),\qquad\mathsf p=\cos\tfrac{x+y}2,\ \mathsf r=\cos\tfrac{x-y}2 . \]

In the variables \(\xi=\frac{x+y}2\), \(\eta=\frac{x-y}2\) we have \(\partial_x^2-\partial_y^2=\partial_\xi\partial_\eta\) and \(\Phi_{\xi\eta}=\sin\xi\sin\eta\,\Phi_{\mathsf p\mathsf r}=-\alpha\beta\sin\xi\sin\eta\,\Phi=t(\cos x-\cos y)\Phi\). So \(\Phi_{xx}-\Phi_{yy}=(V(x)-V(y))\Phi\), and \(\Phi=0\) for \(y=0\) (where \(\mathsf p=\mathsf r\)) and for \(x=\pi\) (where \(\mathsf p=-\mathsf r\)). The function \(\psi_j(x)\psi_j(y)\) has the same three properties. By Green's formula for these two functions in the triangle \(0<y<x<\pi\) only the diagonal contributes, and \(\int_0^\pi(f\psi_j^2-\Phi(x,x)(\psi_j^2)')dx=0\) with \(f(x)=\frac d{dx}\Phi(x,x)\); hence \(\int_0^\pi f\psi_j^2dx=0\). As \(\cos\alpha=\cos\beta=0\), \(\Phi(x,x)=\sin\alpha\sin(\beta\cos x)-\sin\beta\sin(\alpha\cos x)\). This function is smooth, not constant, vanishes at \(0\) and \(\pi\), and is odd with respect to \(x=\frac\pi2\). So \(f\) is smooth, \(f\ne0\), \(f\) has the mean value \(0\) and is even with respect to \(x=\frac\pi2\), and \(|w_i|\le Ci^{-2}\) after two integrations by parts. This proves the assertion. Now let \(\mathfrak m\) be so large that the operator is positive, \(V_1=V\), \(\kappa_i'=0\) for all \(i\), and consider the point \(v=0\). The bounded sequence \(\tilde w_i=w_i/(2i)\) satisfies \(\tilde w+E(V)\tilde w=0\), \(\tilde w\ne0\). As \(E(V)^{\mathsf T}\) is compact on \(\ell^1\), \(1+E(V)^{\mathsf T}\) has the index \(0\); its adjoint \(1+E(V)\) on \(\ell^\infty\) is not injective, so \(1+E(V)^{\mathsf T}\) is not surjective, and hence, because of the index \(0\), not injective. An element \(c\ne0\) of its kernel gives, with \(c_j/\lambda_j\) in place of \(c_j\), a violation of (ND). So Theorem 3 does not cover all \(V_1\), if only the even coefficients are random.

3. *Almost every potential.* In the situation of Remark 2 the exceptional points form a null set: *for every real valued \(V_1\in L^\infty(0,\pi)\) the set \(\mathcal Z\) of all \(v\in\mathcal V\), for which there is a \(c\in\ell^1\), \(c\ne0\), such that \(\sum_jc_j\psi_j(V_v)^2\) is orthogonal to \(\cos2ix\) for all \(i\ge1\), is closed, and \(\mathbb P(\mathcal Z)=0\).* This is proved in the addendum to [B] (file `ADDENDUM-NLS-RANDOM-POTENTIAL.md`, Prop. 4 there): \(\mathcal Z\) is the set of the zeros of a function which is real analytic in finitely many of the \(v_i\), and there is a (large, harmonic) symmetric function \(S\) such that this function does not vanish at \(V_1+S\). It has the following consequence. *Let (P) hold, \(p_{\max}\ge2\) and \(M\ge2\cdot10^6(K+1)\). For every \(\eta>0\) there are \(C_\eta\) and \(\mu_\eta>0\) such that for \(0<|\mu|\le\mu_\eta\) the assertions (i)–(vi) of Theorem 1 with \(C=C_\eta\) hold for the potentials (A.1), for all \(v\) in a set of probability at least \(1-\eta-C_\eta|\mu|^{1/100}\). The assertions of Corollary 1 (with \(C\) depending on \(v\)) and of Corollary 2(b) hold for almost every \(v\in\mathcal V\).* (In (vi) the map \(\Xi\) may depend also on \(\eta\), because \(C_0\) depends on \(\eta\); it does not depend on \((I_j)\). This can be avoided: Section 3 uses only the bounds for \(\lambda_j-j\) and for the derivatives of \(\lambda_j\), which hold on all of \(\mathcal K_0\) by Lemma A.2. With a separate constant for these bounds in the definition of "fast" the map \(\Xi\) does not depend on \(\eta\).) For the proof let \(\mathcal V_\eta\subset\mathcal V\setminus\mathcal Z\) be compact with \(\mathbb P(\mathcal V_\eta)\ge1-\eta\). The implication in (ND) is true at all points of \(\mathcal V_\eta\). So Lemma A.3 holds for all \(V\in\{V_v:v\in\mathcal V_\eta\}\), with constants which depend on \(\eta\), because (ND) was used only for the limit \(V\) in the proof of (A.4). In Section 5 we use only those boxes \(B_0\) which contain the first \(N\) coordinates \((v^*_i,v'^*_i)_{i\le N}\) of a point \(v^*\in\mathcal V_\eta\), and we take \(m_0\) and \(N\) so large that \(\|V^{(N)}_v-V_{v^*}\|_\infty\le\delta_0\) for all \(v\) in such a box; then (H1′) holds on it. These boxes contain the first \(N\) coordinates of all points of \(\mathcal V_\eta\), and we get \(\mathbb P(\mathcal V_\eta\setminus\mathcal G_N)\le C_\eta|\mu|^{1/100}\) for all large \(N\), if \(\mathcal G_N\) is considered as a subset of \(\mathcal V\). A point of \(\mathcal V_\eta\) which does not belong to the set \(\mathcal G\) of Section 6.1 belongs to \(\mathcal V_\eta\setminus\mathcal G_N\) for all large \(N\). So \(\mathbb P(\mathcal V_\eta\setminus\mathcal G)\le C_\eta|\mu|^{1/100}\) by Fatou's lemma. For the corollaries the Borel–Cantelli lemma is applied on \(\mathcal V_\eta\), \(\eta=\frac12,\frac13,\dots\). ∎

## Appendix B. Smooth random potentials

### B.1 The result

If the coefficients \(\kappa_i\) decay faster than every power of \(i\), Theorem 1 gives nothing. The proof can be adapted by a change of the weights in Section 4. In this proof the actions then have to decay faster than every power, too, but only a little faster than the \(\kappa_i\). We consider two families of functions \(\mathsf h:[0,\infty)\to[0,\infty)\) with corresponding lower bounds for the \(\kappa_i\); \(a,c_0>0\) are constants.

* **(G)** \(\mathsf h(x)=x^\theta\), \(\ \kappa_i\ge c_0\exp(-a\,i^{\theta'})\), where \(0<\theta'<\theta<1\).
* **(L)** \(\mathsf h(x)=\bigl(\log(e^{2\sigma}+x)\bigr)^\sigma\), \(\ \kappa_i\ge c_0\exp\bigl(-a(\log i)^{\sigma'}\bigr)\), where \(1\le\sigma'<\sigma\).

In the case (L) \(e^{-\mathsf h(j)}\) and \(e^{-(\log j)^\sigma}\) differ by bounded factors. The case (G) contains random potentials of every Gevrey class of order \(1/\theta'>1\), for instance \(\kappa_i=c_0e^{-ai^{\theta'}}\). In the case (L) with \(\sigma'=1\) the \(\kappa_i\) may decay like a power, and \(\sigma>1\) is arbitrary.

**Theorem 4.** *Let \(\mathsf h\) and \(\kappa_i\) be as in (G) or (L), \(\|V_1\|_\infty+2\sum_i\kappa_i\le\tau_*\), \(\mathfrak r>0\) and \(p_{\max}\ge2\). There are \(C\ge1\), \(R_1\ge4\) and \(\mu_0>0\), which depend only on \(\mathsf h\), on \(\theta'\) or \(\sigma'\), and on \(a,c_0,\mathfrak r,p_{\max}\), such that for \(0<|\mu|\le\mu_0\) and every sequence with*

\[ \tfrac12e^{-2\mathfrak r\mathsf h(j)}\le I_j\le e^{-2\mathfrak r\mathsf h(j)}\qquad(j\ge1) \tag{B.1}\]

*all assertions of Theorem 1 hold for the equation (1.2), where in (vi) the domain of \(\Xi\) is \(\{|q_j|\le R_1j^{-3/2}\}\) and the bound for \(\mathbf q_j'\) is \(|\mathbf q_j'|\le R_1j^{-3/2}\). The Corollaries 1 and 2 hold as well, with \(e^{-2\mathfrak r\mathsf h(j)}\) in place of \(j^{-M}\).*

So for random potentials of a Gevrey class there are tori of full dimension with the actions \(e^{-2\mathfrak rj^\theta}\), and in the case (L) with actions which are only slightly smaller than powers, \(e^{-2\mathfrak r(\log j)^\sigma}\). There is no condition on the size of \(\mathfrak r\). For analytic potentials, i.e. \(\theta'=1\), the weights of this appendix are not suitable; they are treated in Appendix C with other weights.

*Properties of \(\mathsf h\).* \(\mathsf h\) is continuous and increasing, and

\[ \mathsf h(x+y)\le\mathsf h(x)+(1-\eta)\,\mathsf h(y)\qquad(x\ge y\ge1) \tag{B.2}\]

with some \(\eta\in(0,1]\). In the case (G) \(\eta=2-2^\theta\): the function \(x\mapsto(x+y)^\theta-x^\theta\) is decreasing, so it is at most \((2^\theta-1)y^\theta\) for \(x\ge y\). In the case (L) \(\eta=\frac12\): with \(u=e^{2\sigma}+x\) we have \(\mathsf h'(x)=\sigma(\log u)^{\sigma-1}/u\), which is decreasing in \(x\) since \(\log u\ge2\sigma\); so \(\mathsf h(x+y)-\mathsf h(x)\le y\mathsf h'(x)\le y\mathsf h'(y)\le\sigma\bigl(\log(e^{2\sigma}+y)\bigr)^{\sigma-1}\le\frac12\mathsf h(y)\). By induction, for \(x_1\ge x_2\ge\dots\ge x_q\ge1\),

\[ \mathsf h(x_1+\dots+x_q)\le\mathsf h(x_1)+(1-\eta)\sum_{i\ge2}\mathsf h(x_i). \tag{B.3}\]

Moreover for every \(L\ge1\) there is a constant \(C_L\) with

\[ \mathsf h(y)-\mathsf h(x)\ge L\log\frac yx-C_L\quad(y\ge x\ge1),\qquad\mathsf h(x)\le\frac xL+C_L\quad(x\ge0). \tag{B.4}\]

For the first inequality note that \(x\mathsf h'(x)\to\infty\) for \(x\to\infty\), in the case (L) because of \(\sigma>1\).

### B.2 Theorem 2 with other weights

Let \(\varepsilon>0\) be defined by \(1+\varepsilon=\theta/\theta'\) or \(1+\varepsilon=\sigma/\sigma'\). With a small constant \(c_2>0\), which depends on \(a\) only, we replace the numbers \(J_n\) of Section 4.4 by

\[ J_n=(c_2m_n)^{1/\theta'}\ \text{ in the case (G)},\qquad J_n=\exp\bigl((c_2m_n)^{1/\sigma'}\bigr)\ \text{ in the case (L)}\qquad(n\ge0). \]

For \(m_0\) large we have, with \(\tilde\kappa_j=\kappa_j/(2j)\) as in (2.1),

\[ J_n\le2^{m_n/1000},\qquad\mathsf h(J_n)\ge(c_2m_n)^{1+\varepsilon},\qquad\tilde\kappa_j\ge2^{-m_n/2}\ \text{ for }j\le J_n . \tag{B.5}\]

(If \(c_2\le10^{-4}\) and \(ac_2\le\frac18\), then for \(j\le J_n\) \(\kappa_j\ge c_0e^{-ac_2m_n}\ge c_02^{-m_n/4}\), and \(2j\le2^{m_n/8}\).) Let

\[ \mathsf d_n=\frac{\log2}{5s\eta}\cdot\frac{m_n}{\mathsf h(J_n)},\qquad\mathsf b_n=\sum_{i\ge n}\mathsf d_i,\qquad\beta_{n,j}=e^{\mathsf b_n\mathsf h(j)},\qquad g_n(l)=e^{s\,\mathsf b_n\bar{\mathsf h}(p(l))}, \]

where \(\bar{\mathsf h}(p)=\mathsf h(|p|)\) for \(p\in\mathbb Z\setminus\{0\}\), \(\bar{\mathsf h}(0)=0\). By (B.5) \(\mathsf d_n\le Cm_n^{-\varepsilon}\), so \(\mathsf b_n\le Cm_n^{-\varepsilon}\le Cm_0^{-\varepsilon}\). Obviously \(\beta_{n,j}\ge1\) and \(g_n(0)=1\), and by (B.2) \(\bar{\mathsf h}(p+p')\le\bar{\mathsf h}(p)+\bar{\mathsf h}(p')\), i.e. \(g_n(c+c')\le g_n(c)g_n(c')\). The classes are defined as in Section 4.4 with the new \(J_n\).

**Lemma B.1.** *Let \(\mu=(l,m)\), \(k\in\operatorname{supp}\mu\), \(a_n(\mu)=\sum_{j>J_n}d_j(\mu)\) and \(\Delta=\sum_jd_j(\mu)\mathsf h(j)+\bar{\mathsf h}(p(l))-2\mathsf h(k)\). Then \(\Delta\ge0\), and \(\Delta\ge\eta\,(a_n(\mu)-2)\,\mathsf h(J_n)\) if \(a_n(\mu)\ge3\).*

*Proof.* If \(d_k(\mu)\ge2\), then \(\Delta\ge(d_k(\mu)-2)\mathsf h(k)+\sum_{j\ne k}d_j(\mu)\mathsf h(j)\); this is a sum of \(|\mu|-2\) values of \(\mathsf h\), of which at least \(a_n(\mu)-2\) belong to indices larger than \(J_n\). Let \(d_k(\mu)=1\), so \(l_k=\pm1\) and \(k\le|p(l)|+\sum_{j\ne k}|l_j|j\). Let \(x_1\ge\dots\ge x_q\) be the numbers \(j\ne k\), each repeated \(|l_j|\) times, together with \(|p(l)|\) if \(p(l)\ne0\); then \(q\ge1\). By (B.3) \(\mathsf h(k)\le\mathsf h(x_1)+(1-\eta)\sum_{i\ge2}\mathsf h(x_i)\), hence

\[ \Delta=\sum_i\mathsf h(x_i)+\sum_{j\ne k}2m_j\mathsf h(j)-\mathsf h(k)\ge\eta\sum_{i\ge2}\mathsf h(x_i)+\sum_{j\ne k}2m_j\mathsf h(j)\ge0 . \]

At least \(a_n(\mu)-1\) of the numbers \(j\ne k\), counted with the multiplicities \(d_j(\mu)=|l_j|+2m_j\), are larger than \(J_n\), and at most one of them is \(x_1\). The others contribute at least \(\eta\,\mathsf h(J_n)\) each. ∎

*Theorem 2 holds, with a constant \(m_*\) which depends on \(\mathsf h,\varepsilon,c_2\), for the numbers \(J_n\) and the weights \(\beta_{n,j}\), \(g_n\) of this section.* In the proof the numbers \(J_n\) and the weights were used only in the following places.

* *The definition of the classes and boxes, Lemma 4.6, Sections 4.6 and 4.8.* Here only \(J_n\le J_{n+1}\), \(\beta_{n,j}\ge1\), \(g_n(0)=1\), the submultiplicativity of \(g_n\) and (4.9) are used.
* *Lemma 4.7.* The quotient of the two weights is now \(e^{-s\mathsf d_n\Delta}e^{-s(\sigma''-\sigma_{n+1})|\mu|}\), because \(\mathsf b_n-\mathsf b_{n+1}=\mathsf d_n\). By Lemma B.1 it is at most \(1\), and for \(a=a_n(\mu)\ge3\) at most \(e^{-s\mathsf d_n\eta(a-2)\mathsf h(J_n)}=2^{-(a-2)m_n/5}\). The number of classes of level \(n+1\) in a class of level \(n\) is estimated as before; there \(J_{n+1}\le2^{0.004m_n}\) was used, which follows from (B.5). So Lemma 4.7 holds with the same bounds for \(\Theta_a\).
* *Lemma 4.8.* We need \(\beta_{n,k}^2\le e^{\mathsf b_n\bar{\mathsf h}(p(l))}\prod_j\beta_{n,j}^{d_j(\mu)}\) for \(k\in\operatorname{supp}\mu\). This is \(\Delta\ge0\). So Lemma 4.8 holds with \(\Gamma_n=1\).

### B.3 Proof of Theorem 4

Sections 2 and 3 do not change; the number \(r_0\), and with it \(\rho=e^6r_0\), \(R=e^{-1}r_0\), will be chosen later, depending on \(\mathsf h\) and \(\mathfrak r\) only. The coordinates (5.3), the scale and the boxes are those of Section 5.1; (4.9) follows from (B.5).

**Lemma B.2.** *Lemma 5.1 holds in the present situation for \(m_0\) large, if \(r_0\) is large enough (depending on \(\mathsf h\) and \(\mathfrak r\)).*

*Proof.* We use the notation of the proof of Lemma 5.1, with \(q=|\gamma|\) for the degree. Now \(I_k^{-1}\le2e^{2\mathfrak r\mathsf h(k)}\), \(W_k(\operatorname{supp}\gamma)^{1/s}\le2e^{\mathfrak r(\mathsf h(n_1)-\mathsf h(k))}\), \(\prod_jI_j^{d_j/2}\le e^{-\mathfrak r\sum_i\mathsf h(n_i)}\), so

\[ T_{k,\gamma}\le C|\mu|\,r_0^2\Bigl(\frac e{r_0}\Bigr)^qe^{-|p|/4}\,k^{-3}\prod_in_i^{3/2}\ e^{\mathsf E},\qquad\mathsf E=\mathfrak r\Bigl(\mathsf h(k)-\sum_{i\ge2}\mathsf h(n_i)\Bigr)+\mathsf b_0\Bigl(\sum_i\mathsf h(n_i)-2\mathsf h(k)\Bigr). \]

As \(n_1\le|p|+\sum_{i\ge2}n_i\), (B.3) gives \(\mathsf h(n_1)\le\mathsf h(n_2)+\bar{\mathsf h}(p)+(1-\eta)\sum_{i\ge3}\mathsf h(n_i)\). (The largest of the numbers \(n_2,\dots,n_q,|p|\) is \(n_2\) or \(|p|\).) Hence

\[ \mathsf E\le-(\mathfrak r-2\mathsf b_0)\bigl(\mathsf h(n_1)-\mathsf h(k)\bigr)+\mathfrak r\bar{\mathsf h}(p)-(\mathfrak r\eta-\mathsf b_0)\sum_{i\ge3}\mathsf h(n_i). \]

For \(m_0\) large \(\mathsf b_0\le\frac14\mathfrak r\eta\). We have \(k^{-3}n_1^{3/2}n_2^{3/2}\le(n_1/k)^3\), and by (B.4) with suitable \(L\)

\[ \Bigl(\frac{n_1}k\Bigr)^3e^{-\frac12\mathfrak r(\mathsf h(n_1)-\mathsf h(k))}\le C\Bigl(\frac k{n_1}\Bigr)^{2/s},\qquad n^{3/2}e^{-\frac12\mathfrak r\eta\mathsf h(n)}\le C_5n^{-4/s},\qquad\mathfrak r\bar{\mathsf h}(p)\le\tfrac18|p|+C, \]

where \(C_5\ge1\) depends on \(\mathsf h\) and \(\mathfrak r\) only. We choose \(r_0\ge8^{1/s}eC_5\). Then (5.4) holds (with \(C\) depending on \(r_0\)). In the second step of the proof of Lemma 5.1 nothing changes. In the third step we use \(g_0(l)=e^{s\mathsf b_0\bar{\mathsf h}(p)}\le Ce^{s|p|/16}\). ∎

The number \(m_0\) is chosen as in (5.5) with \(c'=\frac1{1000}\); by (B.5) \(J_0\le2^{m_0/1000}\), and (5.6) holds. The proof of Proposition 5.2 changes as follows.

* (5.9) does not change. For \(j=\max\operatorname{supp}l>k\) we have \((I_k/I_j)^{1/2}\ge2^{-1/2}e^{\mathfrak r(\mathsf h(j)-\mathsf h(k))}\ge cj/k\) with some \(c>0\) by (B.4). So (5.10) holds.
* (b) \(|\mathbf q_j'|_{\mathfrak w}\le e^{-\mathfrak r\mathsf h(j)}e^{1/2}j(1+Cj|\mu|^{1/15})\le2j^2e^{-\mathfrak r\mathsf h(j)}\le C_6j^{-5/2}\) for \(|\mu|\) small, with \(C_6\) depending on \(\mathsf h\) and \(\mathfrak r\) only. We choose \(r_0\) so large that \(R\ge2C_6\). Then (3.4) gives the estimate of \(\mathbf q_j-\mathbf q_j'\).
* (c) By (B.1) \(I_i\le2I_j\) for \(i\ge j\), because \(\mathsf h\) is increasing; so the part of the proof before (5.11) does not change. Let \(C_7\ge1\) (depending on \(\mathsf h\) and \(\mathfrak r\) only) be such that \(2e^{-\mathfrak r\mathsf h(n)}\le C_7n^{-3/2}\) and \(n^{3/2}e^{-\mathfrak r\mathsf h(n)}\le C_7j^{3/2}e^{-\mathfrak r\mathsf h(j)}\) for \(n\ge j\ge1\), see (B.4). If \(n_1(\gamma)\ge j\), then \(2^{|\gamma|}\prod_kI_k^{d_k/2}\le2C_7^{|\gamma|}j^{3/2}e^{-\mathfrak r\mathsf h(j)}\Pi(\gamma)^{-3/2}\). If \(n_1(\gamma)<j\), then as before the maximum times the product is at most \(I_j^{1/2}\) times the product with one factor omitted, whose index is \(i<j\); together with \(2^{|\gamma|}\) this is at most \(2C_7^{|\gamma|}I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}\). So \(|\mathbf q'^\gamma|_{[j]}\le4(2C_7)^{|\gamma|}I_j^{1/2}j^{3/2}\Pi(\gamma)^{-3/2}\) in both cases, and if \(R\ge2C_7\), (5.11) follows from (3.4).
* (a) and (d) do not change. The choice of the numbers \(n_i\) in Section 5.2 uses only \(J_n\to\infty\), which is clear from the definition of \(J_n\).

In Section 6 only the bounds \(|\mathbf q_j^{(N)}|_{\mathfrak w}\le Cj^{-5/2}\), \(|\mathbf q'^{(N)}_j-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{1/15}jI_j^{1/2}\) and Proposition 5.2 are used, and in Section 6.4 the set \(\mathfrak B_4\) is replaced by \(\mathfrak B_{R_1}\), \(R_1=\frac12R\), which contains the values of \(\mathbf q'\) and \(\mathbf q'^{(N)}\), since \(R\ge2C_7\). The terms with \(|\gamma|>J\) or \(n_1(\gamma)>J\) in \(\xi_j^{(N)}(\mathbf q'^{(N)},\overline{\mathbf q'^{(N)}})\) tend to \(0\) for \(J\to\infty\), uniformly in \(N\), since \(n^{3/2}e^{-\mathfrak r\mathsf h(n)}\to0\). The proofs of Lemma 7.1 and of the corollaries do not change. This proves Theorem 4. ∎

*Remark.* The changes in Appendix A concern Section 3 (the definition of "fast" and the number \(A\)), the additional parameters and the boxes, the condition (H1) and Lemma 4.6; those of the present appendix concern the weights, the numbers \(J_n\) and the choice of \(r_0\), which does not depend on \(C_0\). In Appendix A of the \(J_n\) only \(J_n\to\infty\), \(J_0\ge J_*+1\), \(J_0\) large and \(J_n\le2^{0.001m_n}\) are used. So the two theorems can be combined: Theorem 4 holds for the potentials (A.1) under the conditions (P), (ND) in place of the smallness of the potential, with \(\rho=e^Ar_0\) and with constants which depend also on \(V_1\), \((\kappa_i)\) and \((\kappa_i')\).

## Appendix C. Random potentials up to real analytic ones

### C.1 The result

In Theorem 1 the lower bound for \(\kappa_i\) is a power of \(i\), in Theorem 4 it is, for instance, \(e^{-ai^{\theta'}}\) with \(\theta'<1\). Now we treat all random potentials whose coefficients are bounded from below by \(e^{-\Upsilon(i)}\) with a *concave* function \(\Upsilon\). This includes random real analytic potentials, \(\kappa_i=c_0e^{-ai}\). The price is a weaker statement on the normal form coordinates \(\mathbf q_j'\). Let \(\Upsilon:[0,\infty)\to[0,\infty)\) be continuous, nondecreasing and concave with \(\Upsilon(0)=0\), let \(c_0>0\) and

\[ \kappa_i\ge c_0e^{-\Upsilon(i)}\ \ (i\ge1),\qquad\|V_1\|_\infty+2\sum_{i\ge1}\kappa_i\le\tau_* . \]

**Theorem 5.** *Let \(r\ge10^6\), \(M\ge2\cdot10^6\) and \(p_{\max}\ge2\). There are \(C\ge1\), \(R_1\ge4\) and \(\mu_0>0\), which depend only on \(\Upsilon,c_0,r,M,p_{\max}\), such that for \(0<|\mu|\le\mu_0\), for \(V_1\), \((\kappa_i)\), \(G\) as above and for every sequence with*

\[ \tfrac12j^{-M}e^{-2r\Upsilon(j)}\le I_j\le j^{-M}e^{-2r\Upsilon(j)}\qquad(j\ge1) \tag{C.1}\]

*there is a Borel set \(\mathcal G\subset\mathcal V\) with \(\mathbb P(\mathcal G)\ge1-C|\mu|^{1/100}\) and the following property. For every \(v\in\mathcal G\) there are \(\omega\in\mathbb R^{\mathbb N}\) and a continuous injective map \(\mathcal K\) as in Theorem 1 with the properties (i)–(v) stated there and with*

*(vi′) There is a map \(\Xi=\mathrm{id}+\xi\), defined and injective on \(\{q\in\mathbb C^{\mathbb N}:|q_j|\le R_1j^{-3/2}\}\), with \(|\xi_j|\le C|\mu|j^{-5/2}\), which depends on \(V,\mu,G,\Upsilon(1),r,M\) but not on \((I_j)\), and there are continuous functions \(\mathbf q'_j:\mathbb T^{\mathbb N}\to\mathbb C\), \(|\mathbf q_j'|\le R_1j^{-3/2}\), with \(\mathbf q=\Xi(\mathbf q')\), such that for all \(j\ge1\)*

\[ \sup_\theta\bigl|\mathbf q_j'(\theta)-I_j^{1/2}e^{-\mathrm i\theta_j}\bigr|\le C|\mu|^{1/15}j^{-M/4}e^{-\frac12r\Upsilon(j)},\qquad\sum_{\operatorname{supp}\lambda\not\subset\{1,\dots,j-1\}}\bigl|\mathbf q'_{j,\lambda}-I_j^{1/2}\delta_{\lambda,-\mathbf e_j}\bigr|\le C|\mu|^{1/15}I_j^{1/2} . \tag{C.2}\]

*(\(\mathbf q'_{j,\lambda}\), \(\lambda\in\mathbb Z^{\mathbb N}\) finitely supported, are the Fourier coefficients of \(\mathbf q'_j\).)*

*The Corollaries 1 and 2 hold as well, with \(j^{-M}e^{-2r\Upsilon(j)}\) in place of \(j^{-M}\) and (vi′) in place of (vi). Moreover, if \(v\) belongs to the sets \(\mathcal G\) of two different sequences (C.1), then the two tori have no common point.*

*Examples.* \(\Upsilon(x)=ax\), \(a>0\): *for random real analytic potentials, for instance \(\kappa_i=c_0e^{-ai}\) and a real analytic \(V_1\), there are tori of full dimension with the exponentially decreasing actions \(j^{-M}e^{-2raj}\).* \(\Upsilon(x)=ax^\theta\), \(0<\theta<1\): for potentials of a Gevrey class the actions may have the same exponent \(\theta\) as the \(\kappa_i\), if the factor \(r\) is large. \(\Upsilon(x)=K\log(1+x)\): polynomial decay. If \(\kappa_i=c_0e^{-\Upsilon(i)}\), the actions are, up to a constant factor, \(j^{-M}\) times a fixed (large) power of \(\kappa_j\). As \(\Upsilon\) may be replaced by a larger concave function, the actions may also be \(j^{-M}e^{-2H(j)}\) with any continuous concave function \(H:[0,\infty)\to[0,\infty)\), \(H\ge r\Upsilon\), \(H(0)=0\).

*The meaning of (C.2).* By (iii) and (iv) the \(j\)-th action integral is exactly \(I_j\), and the component of the solution at the eigenfunction \(\psi_j\) and the frequency \(\omega_j\) has the amplitude \(a_j(1+O(|\mu|^{1/15}))\), as in Theorem 1. By (C.2) \(\mathbf q_j'\) is the sum of a function which depends only on the angles \(\theta_1,\dots,\theta_{j-1}\) of the lower modes, and of \(I_j^{1/2}e^{-\mathrm i\theta_j}\) with a relative error \(O(|\mu|^{1/15})\). The first summand is a part of the forced response which the map \(\Xi\) does not remove. For it we have only the first estimate in (C.2), whose right hand side is larger than \(I_j^{1/2}\) for large \(j\). In Theorem 1(vi) this part is also small in comparison with \(I_j^{1/2}\).

*Idea.* For \(\kappa_j=c_0e^{-aj}\) the parameters which are available at the level \(n\) of the iteration belong to modes \(j\le J_n\approx Cm_n\) only. There are terms with three or more factors in higher modes which are not small enough in comparison with the action of the mode \(k\) whose equation is considered. An example is \(q_{a+b+c}\bar q_a\bar q_b\bar q_c\) in the equation of the mode \(k=a+b+c\): its relative size is \((k/(abc))^{M/2}\), for modes slightly larger than \(J_n\) only a power of \(1/m_n\), whereas a factor \(2^{-cm_n}\) is needed. But such a comparison is not necessary at this level. We measure the \(k\)-th component, for \(k>J_{n-1}\), in the larger unit \(I_k^{1/2}\beta_{n,k}\), where \(\beta_{n,k}\) grows with \(k\) like a power of \(1/\kappa_k\). In this unit the term just mentioned is small. The equation of the mode \(k\) is resolved with the precision \(I_k^{1/2}\) only at the levels with \(J_{n-1}\ge k\). The disadvantage: a monomial with one factor in the mode \(k\) and all the others in low modes becomes *larger* at the transition to the next level, by a factor of up to \(2^{m_n/5}\) in the \(\ell^s\)-quasi-norm. In Section 4 and in Appendix B such losses were avoided by the choice of the weights. Here we admit them. For the terms which are removed they do not matter, because only a remainder of the relative size \(2^{-1.2m_n}\) is left. For the terms of the bad classes they are compensated by the small probability \(2^{-0.95m_n}\) of these classes.

### C.2 The KAM theorem with losses

*Numbers and weights.* We keep the definitions of Section 4.4 with the following exceptions. Let \(c_2=\frac1{2000}\), \(\hat\Upsilon(x)=\Upsilon(x)+\log(1+x)\), \(m_{-1}=m_0/4\), and for \(n\ge-1\) let \(J_n>0\) be defined by \(\hat\Upsilon(J_n)=c_2m_n\) (\(\hat\Upsilon\) is continuous, strictly increasing and unbounded, and \(\hat\Upsilon(0)=0\)). Let

\[ \ell=\frac{4\log2}{15sc_2}<4\cdot10^5,\qquad\mathsf S_n(x)=\ell\,\bigl(\hat\Upsilon(x)-\hat\Upsilon(J_{n-1})\bigr)_+,\qquad\beta_{n,j}=e^{\mathsf S_n(j)},\qquad g_n=1\qquad(n\ge0), \]

\((x)_+=\max(x,0)\). Then \(\log(1+J_n)\le c_2m_n\), and with \(\tilde\kappa_j=\kappa_j/(2j)\) as in (2.1)

\[ J_n\le2^{m_n/1000},\qquad\tilde\kappa_j\ge\tfrac12c_0e^{-\hat\Upsilon(j)}\ge\tfrac12c_02^{-m_n/1000}\ \text{ for }j\le J_n. \tag{C.3}\]

\(\beta_{n,j}\ge1\) is nondecreasing in \(j\) and nonincreasing in \(n\), and \(\beta_{n,j}=1\) for \(j\le J_{n-1}\). As \(\hat\Upsilon(J_n)-\hat\Upsilon(J_{n-1})=\frac34c_2m_n\), the numbers \(\mathsf d_n(j)=\log(\beta_{n,j}/\beta_{n+1,j})=\min\{\mathsf S_n(j),\frac34\ell c_2m_n\}\) satisfy

\[ 0\le\mathsf d_n(j)\le\bar{\mathsf d}_n:=\frac{\log2}{5s}\,m_n\quad(j\ge1),\qquad\mathsf d_n(j)=\bar{\mathsf d}_n\quad(j\ge J_n). \tag{C.4}\]

The classes \(c_n(l)\), the boxes, the norms of level \(n\), the \(n\)-admissible vectors and the bad classes are defined as in Section 4.4 with the new numbers and weights.

*Types.* A monomial \(e_\mu\), \(\mu=(l,m)\ne(0,0)\), is now called of type \(R\) at level \(n\) if \(l\ne0\) and \(a_n(\mu)=\sum_{j>J_n}d_j(\mu)\le2\), or if \(e_\mu\) is one of the \(y_j\). Otherwise it is of type \(Q\); so then \(l\ne0\) and \(a_n(\mu)\ge3\), or \(l=0\) and \(|m|\ge2\).

*Actions.* We assume that for all \(n\ge0\)

\[ I_j^{1/2}\beta_{n,j}\le\sqrt2\,I_i^{1/2}\beta_{n,i}\qquad(i,j\in\Lambda,\ i\le j). \tag{C.5}\]

**Theorem 2′.** *There is an absolute constant \(m_*\) with the following property. Let \(m_0\ge m_*\), \(\Lambda=\{1,\dots,N\}\), let \(I_j>0\) satisfy (C.5), let \(B_0\) be a box as in Section 4.4 with (4.9), and let \(H_0\) be as in Theorem 2 with (H1) and (H2) (with the present weights and \(g_0=1\)). Then there is a Borel set \(G\subset B_0\) with \(\mathbb P(G)\ge1-2^{-m_0/2}\), such that for every \(v\in G\) there are \(\omega\) and \(A_k\) as in Theorem 2 with the properties (a), (c), (d), (e) and, in place of (b),*

*(b′) \(\displaystyle\sum_{l\in\mathbb Z^\Lambda}V_k(l)^s\,|A_{k,l}|^s\,e^{s|l|/2}\le2^{-m_0/300}\) for all \(k\in\Lambda\), where \(\displaystyle V_k(l)=\max\Bigl\{\beta_{0,k}^{-1},\max_{j\in\operatorname{supp}(l+\mathbf e_k)}\Bigl(\frac{I_k}{I_j}\Bigr)^{1/2}\Bigr\}\).* (The maximum over the empty set is \(0\), so \(V_k(-\mathbf e_k)=\beta_{0,k}^{-1}\). The same convention is used for \(V_{n,k}(0)\) and \(\mathsf V_j(0)\) below.)

*Proof.* We go through the proof of Theorem 2. Sections 4.1–4.3 hold for arbitrary weights \(\beta_j\ge1\). In Section 4.4 the numbers \(J_n\) are used only through (4.9), \(J_n\le J_{n+1}\) and \(J_n\to\infty\); so Lemma 4.6 does not change.

*Section 4.6.* We use the new types; \(E^Z\) consists of the monomials \(y_j\), \(E^{\rm good}\) and \(E^{\rm bad}\) of those with \(l\ne0\), \(a_n(\mu)\le2\), whatever \(|m|\) is, and \(E^Q\) of those of type \(Q\). If \(l\ne0\) and \(a_n(\mu)\le2\), then \(l\) is \(n\)-admissible. By (4.3) \(\{\mathcal N,e_\mu\}=-\mathrm i(l\cdot\omega)e_\mu\) for every \(\mu=(l,m)\), so \(\{\mathcal N,F_i\}=-Y_i\). That \(|m|\le1\) for the monomials of type \(R\) was not used in Section 4.6. All formulas and estimates up to (4.16) hold without change.

*Section 4.7.* The monomials of \(B^{\rm bad}\) and \(Y_{200}\) have \(l\ne0\) and \(a_{n+1}(\mu)\le a_n(\mu)\le2\); they belong to \(R_{n+1}\). Lemma 4.7 is replaced by the following lemma.

**Lemma C.1.** *Let \(m_0\) be large, let \(E\) be a series with coefficients in \(C^1(B_{n+1})\), let \(E_*\) be the part of \(E\) which consists of the monomials with \(l=0\), and \(E_a\) the part which consists of the monomials with \(l\neq0\) and \(a_n(\mu)=a\). For \(\sigma_{n+1}\le\sigma''\le1\)*

\[ \bigl\|[\![E_*]\!]_{n+1,\sigma_{n+1}}\bigr\|\le\bigl\|[\![E_*]\!]'_{n,\sigma''}\bigr\|,\qquad\bigl\|[\![E_a]\!]_{n+1,\sigma_{n+1}}\bigr\|\le\Theta_a\bigl\|[\![E_a]\!]'_{n,\sigma''}\bigr\|, \]

*with \(\Theta_a\le2^{0.205m_n}\) for \(a\le2\) and \(\sum_{a\ge3}\Theta_a\le2^{-0.18m_n}\). (As in Lemma 4.7 the factor \(\rho_n^{|m|-1}\) is not included.)*

*Proof.* The coefficient norms are the same on both sides. In the row \(k\) of (4.6) and for a monomial \(\mu\) with \(k\in\operatorname{supp}\mu\) the quotient of the weights of the levels \(n+1\) and \(n\) is at most

\[ \exp\Bigl(2s\,\mathsf d_n(k)-s\sum_jd_j(\mu)\,\mathsf d_n(j)\Bigr). \]

Since \(d_k(\mu)\ge1\), this is at most \(e^{s\bar{\mathsf d}_n}=2^{m_n/5}\) by (C.4). If \(l=0\), then \(d_k(\mu)=2m_k\ge2\), and it is at most \(1\). If \(a_n(\mu)=a\ge3\), then \(\sum_jd_j(\mu)\mathsf d_n(j)\ge a\bar{\mathsf d}_n\), and it is at most \(e^{-s(a-2)\bar{\mathsf d}_n}=2^{-(a-2)m_n/5}\).

The monomials with \(l=0\) belong to the class \(0\) at both levels. For \(l\ne0\) the number \(\nu_a(c)\) of the classes of level \(n+1\) in a class \(c\) of level \(n\), which contain monomials with \(a_n(\mu)=a\), is estimated as in the proof of Lemma 4.7: \(\nu_a(c)\le J_{n+1}+1\le2\cdot2^{0.004m_n}\) for \(a\le2\), and \(\nu_a(c)\le(2J_{n+1}+1)^a\le(3\cdot2^{0.004m_n})^a\) in general. So \(\Theta_a\le2\cdot2^{0.204m_n}\) for \(a\le2\), and \(\sum_{a\ge3}\Theta_a\le\sum_{a\ge3}(3\cdot2^{0.004m_n})^a2^{-(a-2)m_n/5}\le2^{-0.18m_n}\). ∎

\(Q'\) consists of monomials with \(l=0\), \(|m|\ge2\), for which \((\rho_n^{|m|-1})^s\le2^{-0.1m_n}\), and of monomials with \(l\ne0\), \(a_n(\mu)\ge3\), for which \((\rho_n^{|m|-1})^s\le2^{0.1m_n}\). By Lemma C.1 and (4.15) the norm of \(\rho_n^{-1}Q'\) at the level \(n+1\) is at most

\[ \bigl(2^{-0.1m_n}+2^{0.1m_n}2^{-0.18m_n}\bigr)\cdot2\epsilon_n\le2^{-0.07m_n}\le\tfrac14\epsilon_{n+1}. \]

The contribution of \(\rho_n^{-1}Y_{200}\) is at most \(3\cdot2^{(0.1+0.205-1.2)m_n}\epsilon_n\le\frac14\epsilon_{n+1}\), and for \(\rho_n^{-1}B^{\rm bad}\) we get \(3\cdot2^{0.305m_n}(S_1+S_2)\) with \(S_1,S_2\) as in Section 4.7 and \(S_2\le2^{-m_n}\).

*Section 4.8.* As before \(\mathbb E(S_1\mid\mathfrak F_n)\le64\cdot2^{-0.95m_n}\) on \(G_n\). By Markov's inequality \(3\cdot2^{0.305m_n}(S_1+S_2)\le\frac14\epsilon_{n+1}\) outside a set of conditional probability at most \(2^{-0.6m_n}\), because \(0.305-0.95+0.04<-0.6\). So \(\mathbb P(G_n\setminus G_{n+1})\le2^{-0.6m_n}\) and \(\mathbb P(B_0\setminus G)\le2^{-m_0/2}\).

*Section 4.9.* Let \(v\in G\) be fixed. Let \([\cdot]^\bullet_{n,\sigma}\) and \([\![\cdot]\!]^\bullet_{n,\sigma}\) be the norms of Section 4.2 for series with numerical coefficients, with the weights \(\beta_j=\beta_{n,j}\), \(\varkappa_j=1\), and with \(\mathcal C=\{0\}\), \(g=1\); the scale is \(\varsigma_n\). Lemmas 4.1–4.5 hold for these norms (they are numbers now, and the convolution is the product). The domain is \(\mathcal D_{n,\sigma}=\{|z_j|,|\bar z_j|\le e^\sigma\beta_{n,j},\,|y_j|\le e^{2\sigma}\beta_{n,j}^2\}\). Obviously \([\![G]\!]^\bullet_{n,\sigma}\le\|[\![G]\!]_{n,\sigma}\|\), and the same for \([\![\cdot]\!]'\). So Lemma 4.8 is not needed, and we get as in Section 4.9 for the map \(\Phi_n\) defined there

\[ [\Phi_n-\mathrm{id}]^\bullet_{n,\sigma_{n+1}+\delta_n}\le f_n:=2^{-0.005m_n}. \tag{C.6}\]

As \(\beta_{n+1,j}\le\beta_{n,j}\) and \(\varsigma_{n+1}\le\varsigma_n\), the set \(\mathcal D_{n+1,\sigma}\) of the level \(n+1\) is contained in the set \(\mathcal D_{n,\sigma}\) of the level \(n\) (as sets of points \((z,\bar z)\)), and \(\Phi_n\) maps \(\mathcal D_{n+1,\sigma_{n+1}}\) into \(\mathcal D_{n,\sigma_{n+1}+\delta_n}\subset\mathcal D_{n,\sigma_n}\). Hence \(\Psi_n=\Phi_0\circ\dots\circ\Phi_{n-1}\) is defined on \(\mathcal D_{n,\sigma_n}\), with values in \(\mathcal D_{0,\sigma_1+\delta_0}\) (for \(n\ge1\)).

*A norm for \(\Psi_n\).* The components of \(\Psi_n\) belong to the level \(0\), its arguments to the level \(n\). For families \(A=(A_x)\), \(x\in\{z_k,\bar z_k:k\in\Lambda\}\), of series in the monomials of the level \(n\) let

\[ N_{n,\sigma}(A)=\sup_x\sum_\mu V_{n,k}(\mu)^s\,|A_{x,\mu}|^s\,w_{n,\sigma}(\mu)\ \ (k=k(x)),\qquad V_{n,k}(\mu)=\max\Bigl\{\beta_{0,k}^{-1},\max_{j\in\operatorname{supp}\mu}\frac{I_k^{1/2}}{I_j^{1/2}\beta_{n,j}}\Bigr\}, \]

\(w_{n,\sigma}(\mu)=\prod_j(e^\sigma\beta_{n,j})^{s\,d_j(\mu)}\).

**Lemma C.2.** *(a) \(V_{n,k}(\mu)\le\sqrt2\,\beta_{n,k}^{-1}W_k(\mu)^{1/s}\).*

*(b) If \(i\in\operatorname{supp}\mu\) and \(j\in\operatorname{supp}\nu\), then \(I_k^{1/2}/(I_j^{1/2}\beta_{n,j})\le\sqrt2\,V_{n,k}(\mu)\,W_i(\nu)^{1/s}\).*

*(c) \(V_{n+1,k}(\mu)^sw_{n+1,\sigma}(\mu)\le V_{n,k}(\mu)^sw_{n,\sigma}(\mu)\).*

*(d) Let \(0<\delta\le1\), \(\frac12\le\sigma\), \(\sigma+\delta\le1\), and let \(u=(u_x)_{x\in\mathcal X}\) be a family with \([u]^\bullet_{n,\sigma}\le\frac14s\delta\). Then \(N_{n,\sigma}\bigl(A\circ(\mathrm{id}+u)-A\bigr)\le\frac4{s\delta}[u]_{n,\sigma}^\bullet N_{n,\sigma+\delta}(A)\).*

*Proof.* For all \(i,j\in\Lambda\) we have

\[ \frac{I_i^{1/2}\beta_{n,i}}{I_j^{1/2}\beta_{n,j}}\le\sqrt2\max\Bigl\{1,\Bigl(\frac{I_i}{I_j}\Bigr)^{1/2}\Bigr\}, \]

for \(i\le j\) because of \(\beta_{n,i}\le\beta_{n,j}\), and for \(i>j\) by (C.5). For \(i=k\), \(j\in\operatorname{supp}\mu\), together with \(\beta_{n,k}\le\beta_{0,k}\), this gives (a). For \(i\in\operatorname{supp}\mu\), \(j\in\operatorname{supp}\nu\) the left side is at most \(\sqrt2\,W_i(\nu)^{1/s}\), and \(I_k^{1/2}/(I_i^{1/2}\beta_{n,i})\le V_{n,k}(\mu)\). The product of these two inequalities is (b). (c) The numbers \(\beta_{n,j}\) do not increase with \(n\), and for \(j\in\operatorname{supp}\mu\) \(\beta_{n,j}^{-1}\prod_i\beta_{n,i}^{d_i(\mu)}\) is a product of nonnegative powers of them.

(d) We repeat the proof of Lemma 4.3 for \(w=A\), with \(V_{n,k}(\mu)^s\) in place of \(\beta_k^{-sd_x}W_k(\mu)\) in the rows of \(A\). Consider a term in which the factors \(x_1,\dots,x_q\) of \(e_\mu\), at the sites \(k_1,\dots,k_q\in\operatorname{supp}\mu\), are replaced by monomials \(e_{\nu_1},\dots,e_{\nu_q}\) of \(u_{x_1},\dots,u_{x_q}\). The monomials of its expansion have their supports in \(\operatorname{supp}\mu\cup\bigcup_i\operatorname{supp}\nu_i\), so by (b) their \(V_{n,k}\) is at most \(V_{n,k}(\mu)\prod_i\sqrt2\,W_{k_i}(\nu_i)^{1/s}\). This replaces (4.5). The rest of the proof is the same and gives the bound \(\sum_{q\ge1}\bigl(2^{s/2}(s\delta)^{-1}[u]^\bullet_{n,\sigma}\bigr)^qN_{n,\sigma+\delta}(A)\), a geometric series whose quotient is at most \(\frac12\). ∎

As in Section 4.9 write \(x\circ\Psi_n=x+A_x^{(n)}\) for \(x\in\{z_k,\bar z_k\}\), so \(A^{(0)}=0\) and

\[ A^{(n+1)}=(\Phi_n-\mathrm{id})+A^{(n)}\circ\Phi_n, \]

rewritten in the variables of level \(n+1\), which multiplies the coefficients by \(\rho_n^{|m|}\le1\). By Lemma C.2(a) and (C.6) \(N_{n,\sigma_{n+1}}(\Phi_n-\mathrm{id})\le2f_n\). With Lemma C.2(c) and (d) we obtain

\[ N_{n+1,\sigma_{n+1}}(A^{(n+1)})\le2f_n+\bigl(1+Cf_n/\delta_n\bigr)N_{n,\sigma_n}(A^{(n)}),\qquad\text{hence}\quad N_{n,\sigma_n}(A^{(n)})\le5\sum_{i<n}f_i\le2^{-0.004m_0}. \tag{C.7}\]

In the same way \(N_{n+1,\sigma_{n+1}}(A^{(n+1)}-A^{(n)})\le2f_n+Cf_n/\delta_n\), where \(A^{(n)}\) is rewritten in the variables of level \(n+1\).

*The limit \(n\to\infty\).* \(N\) is fixed. There is \(n_N\) such that \(J_{n-1}\ge N\), i.e. \(\beta_{n,j}=1\) for all \(j\in\Lambda\), if \(n\ge n_N\). For these \(n\) the norms \([\cdot]^\bullet_{n,\sigma}\), \([\![\cdot]\!]^\bullet_{n,\sigma}\) are the norms \([\cdot]^\circ_\sigma\), \([\![\cdot]\!]^\circ_\sigma\) of Section 4.9. Let \(\mathbf K_n(\theta)=\Psi_n(z=e^{\mathrm i\theta},\bar z=e^{-\mathrm i\theta})\) and \(A_{k,l}^{(n)}\) be as there; \(A_{k,l}^{(n)}\) is the coefficient of \(A_{z_k}^{(n)}\) at \(\mu=(l+\mathbf e_k,0)\), and for \(n\ge n_N\) we have \(V_{n,k}(\mu)=V_k(l)\) for this \(\mu\). By (C.7) and \(|l|\le|l+\mathbf e_k|+1\) the left side of (b′), with \(A^{(n)}\) in place of \(A\), is at most \(e^{s/2}2^{-0.004m_0}\le2^{-m_0/300}\) for \(n\ge n_N\). The bound for the differences shows that \(\mathbf K_n\) converges uniformly on \(\{|\mathrm{Im}\,\theta_j|\le\frac12\}\) (here \(V_k(l)\ge\min_j\beta_{0,j}^{-1}>0\) is sufficient, since \(N\) is fixed), and (b′) follows. The proofs of (a), (c), (d), (e) in Section 4.9 deal with the limit \(n\to\infty\) for fixed \(N\), with Lemma 4.6(b), and with exactness. They hold here, if in the proof of (a) we consider only \(n\ge n_N\). (There the Lipschitz constant of \(A_x^{(n)}\) on \(\mathcal D^\circ_{1/2}\) is bounded independently of \(n\) by (C.7), and the values of \(\Psi_n\) lie in the compact set \(\mathcal D_{0,\sigma_1+\delta_0}\), on which the vector field of \(H_0\) is continuous by (H2) and Lemma 4.2.) ∎

### C.3 The normal form for a longer time

**Lemma C.3.** *Let \(\mathsf T\ge1\). Proposition 3.1 remains true if \(\varepsilon_1\) is replaced by a number \(\varepsilon_1(\mathsf T)>0\), \(e^{-6}\) and \(e^{-7}\) by \(e^{-6\mathsf T}\) and \(e^{-6\mathsf T-1}\), and \(e^{|p(\gamma)|/4}\) by \(e^{\mathsf T|p(\gamma)|/4}\). Moreover, let \(R=e^{-6\mathsf T-1}\rho\), and let \(n_1(\gamma)\) be the largest element of \(\operatorname{supp}\gamma\). Then for \(k\le N\)*

\[ \sum_\gamma\|\xi_{k,\gamma}\|_{(0)}\max\Bigl\{1,\frac{n_1(\gamma)}k\Bigr\}^{3/2}R^{|\gamma|}\,\Pi(\gamma)^{-3/2}\le C(\mathsf T)\,\rho\,\varepsilon\,k^{-3/2}. \tag{C.8}\]

*Proof.* We consider (3.5) for \(0\le t\le\mathsf T\), with the same weights \(w_\gamma(t)=(e^{-6t}\rho)^{|\gamma|-2}e^{t|p(\gamma)|/4}\). The inequality (3.7) and its proof are correct for all \(0\le s\le t\), and \(\int_0^te^{-(t-s)|\gamma|}ds\le|\gamma|^{-1}\) for all \(t\). So the estimates of Section 3.2 hold with \(\sup_{0\le t\le\mathsf T}\), and for \(t=\mathsf T\) we get (3.3) in the new form. In Section 3.3 we put \(r_0=e^{-6\mathsf T}\rho\), \(R=e^{-1}r_0\) and solve \(x(\tau)=\mathrm{id}+\int_\tau^{\mathsf T}X_{F(t)}(x(t))dt\), \(0\le\tau\le\mathsf T\). The bounds for \(\eta\) get an additional factor \(\mathsf T\); so \(\varepsilon\) has to be small depending on \(\mathsf T\), and \(2\varepsilon\mathsf Tr_0\le\rho\varepsilon\) gives (3.4).

For (C.8) let \(\Lambda_k(\gamma)=\max\{1,n_1(\gamma)/k\}^{3/2}\) and \(|f|_{R,k}=\sum_\gamma\|f_\gamma\|_{(0)}\Lambda_k(\gamma)R^{|\gamma|}\Pi(\gamma)^{-3/2}\). If in a monomial \(q^\gamma\) some of the factors \(q_l\), \(\bar q_l\) are replaced by monomials \(q^{\nu_l}\), then \(\Lambda_k\) of the result is at most \(\Lambda_k(\gamma)\prod_l\Lambda_l(\nu_l)\), because \(n_1(\nu_l)/k=(n_1(\nu_l)/l)\cdot(l/k)\). Let \(r_1=e^{-1/2}r_0>R\). If \(\eta\) is a family with \(|q_l+\eta_l|_{R,l},|\bar q_l+\bar\eta_l|_{R,l}\le r_1l^{-3/2}\) for all \(l\), then it follows that

\[ \bigl|X_k(t)\circ(\mathrm{id}+\eta)\bigr|_{R,k}\le\sum_\gamma d_k(\gamma)\,\|F_\gamma(t)\|_{(0)}\,\Lambda_k(\gamma)\,r_1^{|\gamma|-1}\,\Pi(\gamma)^{-3/2}k^{3/2}. \]

Here \(\Lambda_k(\gamma)\le1+\sum_{i\in\operatorname{supp}\gamma,\,i>k}(i/k)^{3/2}\), \(d_k(\gamma)(r_1/r_0)^{|\gamma|-2}\le C\) and \(\|F_\gamma\|_{(0)}\le\|P_\gamma\|_{(0)}\). By (3.3) for the norm \(\|\cdot\|_{(0)}\) at the time \(t\), used for the row \(k\) and for all the rows \(i>k\), the right hand side is at most

\[ C\varepsilon r_0\Bigl(k^{3/2}k^{-4}+\sum_{i>k}\Bigl(\frac ik\Bigr)^{3/2}k^{3/2}i^{-4}\Bigr)\le C\varepsilon r_0k^{-3/2}. \]

As \(|q_l|_{R,l}=Rl^{-3/2}\), for small \(\varepsilon\) the iterates \(\eta^{(0)}=0\), \(\eta^{(\nu+1)}(\tau)=\int_\tau^{\mathsf T}X_{F(t)}\circ(\mathrm{id}+\eta^{(\nu)}(t))dt\) satisfy \(|\eta_k^{(\nu)}|_{R,k}\le C\mathsf T\varepsilon r_0k^{-3/2}\le(r_1-R)k^{-3/2}\) for all \(\nu\). Each coefficient of \(\eta^{(\nu)}\) does not depend on \(\nu\) for large \(\nu\), since \(X_{F(t)}\) contains only monomials of degree \(\ge3\). So the limit \(\eta\), which is the solution of the integral equation, has the same bound, and \(\xi=\eta(0)\). ∎

### C.4 Proof of Theorem 5

*Preparations.* Let \(\mathsf h(x)=r\Upsilon(x)+\frac M2\log x\) for \(x\ge1\) and \(\mathsf B=\frac M2-\ell\). So \(\frac12e^{-2\mathsf h(j)}\le I_j\le e^{-2\mathsf h(j)}\), and \(r\ge2\ell\), \(\frac M2-2\ell\ge2\cdot10^5\), \(\mathsf B\ge6\cdot10^5\). For \(1\le i\le j\) and \(n\ge0\)

\[ 0\le\mathsf S_n(j)-\mathsf S_n(i)\le\ell\bigl(\hat\Upsilon(j)-\hat\Upsilon(i)\bigr)\le\ell\bigl(\Upsilon(j)-\Upsilon(i)\bigr)+\ell\log\tfrac ji, \tag{C.9}\]

hence \(\mathsf h-\mathsf S_n\) is nondecreasing, and \(I_j^{1/2}\beta_{n,j}\le e^{-\mathsf h(j)+\mathsf S_n(j)}\le e^{-\mathsf h(i)+\mathsf S_n(i)}\le\sqrt2\,I_i^{1/2}\beta_{n,i}\). This is (C.5). Moreover, since \(\mathsf S_0(j)\le\ell\hat\Upsilon(j)\),

\[ I_j^{1/2}\beta_{0,j}\le(1+j)^\ell j^{-M/2}e^{-(r-\ell)\Upsilon(j)}\le2^\ell j^{-\mathsf B}e^{-\frac12r\Upsilon(j)}. \tag{C.10}\]

We put \(\mathsf T=4(r\Upsilon(1)+M)\) and choose \(r_0\), depending on \(M\) only, so large that

\[ r_0\ge8^{1/s}e^{1+M/2},\qquad R=e^{-1}r_0\ge2C_6,\quad C_6:=2^{\ell+2};\qquad\rho=e^{6\mathsf T}r_0,\quad R_1=\tfrac12R . \]

Sections 2.1 and 2.2 do not depend on the lower bound for \(\kappa_i\). By Lemma 2.2, for \(|\mu|\) small Lemma C.3 can be applied to (5.2) with \(\varepsilon=C|\mu|\). Constants \(C\) depend on \(\Upsilon,c_0,r,M,p_{\max}\) from now on. The coordinates (5.3), the scale and the boxes are those of Section 5.1. By (C.3) \(\tau_j\ge\min(\tilde\kappa_j,\frac122^{-m_0})\ge\frac122^{-m_n}\) for \(j\le J_n\), if \(m_0\) is large depending on \(c_0\); this is (4.9).

**Lemma C.4.** *For every integer \(m_0\ge300\) and on each of the boxes \(\bigl\|[\![\varsigma_0^{-1}P']\!]_{0,1}\bigr\|\le C_2\,2^{m_0/1000}\varsigma_0^{-s}|\mu|^s\), where \(C_2\) does not depend on \(N\) and \(m_0\).*

*Proof.* We follow the proof of Lemma 5.1 and use its notation, with \(q=|\gamma|\) for the degree. We have \(I_k^{-1}\le2e^{2\mathsf h(k)}\), \(W_k(\operatorname{supp}\gamma)^{1/s}\le2e^{\mathsf h(n_1)-\mathsf h(k)}\) and \(\prod_jI_j^{d_j/2}\le e^{-\sum_i\mathsf h(n_i)}\). With (3.3) in the form of Lemma C.3

\[ T_{k,\gamma}\le C|\mu|\,r_0^2\Bigl(\frac e{r_0}\Bigr)^qe^{-\mathsf T|p|/4}\,k^{-3}\prod_in_i^{3/2}\,e^{\mathsf E},\qquad\mathsf E=\mathsf h(k)-\sum_{i\ge2}\mathsf h(n_i)+\sum_{i\ge1}\mathsf S_0(n_i)-2\mathsf S_0(k). \]

Let \(\mathsf u=\mathsf h-\mathsf S_0\). Then

\[ \mathsf E=-\bigl[(\mathsf h-2\mathsf S_0)(n_1)-(\mathsf h-2\mathsf S_0)(k)\bigr]+\mathsf u(n_1)-\sum_{i\ge2}\mathsf u(n_i). \]

By (C.9) and \(r\ge2\ell\) the bracket is at least \((\frac M2-2\ell)\log\frac{n_1}k\). Since \(\mathsf S_0(x)=\ell\hat\Upsilon(x)-\ell\min\{\hat\Upsilon(x),\hat\Upsilon(J_{-1})\}\), we have \(\mathsf u=\mathsf u_1+\mathsf u_2\) with

\[ \mathsf u_1(x)=(r-\ell)\Upsilon(x)+\ell\min\{\hat\Upsilon(x),\hat\Upsilon(J_{-1})\},\qquad\mathsf u_2(x)=\tfrac M2\log x-\ell\log(1+x). \]

\(\mathsf u_1\) is concave and nondecreasing on \([0,\infty)\) with \(\mathsf u_1(0)=0\). Hence it is subadditive, and \(\mathsf u_1(x)\le x\,\mathsf u_1(1)\le(r\Upsilon(1)+\ell)x\) for \(x\ge1\). As \(n_1\le|p|+\sum_{i\ge2}n_i\), we get \(\mathsf u_1(n_1)\le\sum_{i\ge2}\mathsf u_1(n_i)+(r\Upsilon(1)+\ell)|p|\). *This is the place where the concavity of \(\Upsilon\) is used.* For \(x\ge1\) we have \(\mathsf B\log x-\ell\le\mathsf u_2(x)\le\mathsf B\log x\), and \(n_1\le(|p|+q)n_2\), \(\log(|p|+q)\le|p|+q\); so \(\mathsf u_2(n_1)-\sum_{i\ge2}\mathsf u_2(n_i)\le\mathsf B(|p|+q)+\ell q-\mathsf B\sum_{i\ge3}\log n_i\). As \(\mathsf B+\ell=\frac M2\), together

\[ \mathsf E\le-\bigl(\tfrac M2-2\ell\bigr)\log\frac{n_1}k+\bigl(r\Upsilon(1)+\tfrac M2\bigr)|p|+\tfrac M2q-\mathsf B\sum_{i\ge3}\log n_i . \]

With \(k^{-3}n_1^{3/2}n_2^{3/2}\le(n_1/k)^3\) and the choice of \(\mathsf T\) it follows that

\[ T_{k,\gamma}\le C|\mu|\,\Bigl(\frac{e^{1+M/2}}{r_0}\Bigr)^qe^{-|p|}\Bigl(\frac k{n_1}\Bigr)^{\frac M2-2\ell-3}\prod_{i\ge3}n_i^{-\mathsf B+\frac32}, \]

and (5.4) holds by the choice of \(r_0\) and because \(s(\frac M2-2\ell-3)\ge2\), \(s(\mathsf B-\frac32)\ge4\). Steps 2 and 3 of the proof of Lemma 5.1 do not change; there \(g_0=1\) now, and the \(\gamma\) of a family belong to at most \(J_0+1\le2\cdot2^{m_0/1000}\) classes. ∎

\(m_0\) is chosen as in (5.5) with \(c'=\frac1{1000}\), and (5.6) holds. By (C.5), Lemma 2.1(a) and Lemma C.4 Theorem 2′ can be applied on every box \(B_0\). The sets \(\mathcal G_N'\) and \(\mathcal G_N\) are defined as in Section 5.2, with the present numbers \(J_n\).

*The tori.* Let \(v\in\mathcal G_N\), let \(A_j\) be the functions of Theorem 2′, and let \(\mathbf q_j'=I_j^{1/2}e^{-\mathrm i\theta_j}(1+\overline{A_j})\), \(\mathbf q=\Xi(\mathbf q')\) as in (5.8). The Fourier coefficient of \(\mathbf q_j'\) at \(\lambda=-(l+\mathbf e_j)\) is \(I_j^{1/2}(\delta_{l,0}+\overline{A_{j,l}})\), and \(\operatorname{supp}\lambda=\operatorname{supp}(l+\mathbf e_j)\). So (b′), \(\sum_lx_l\le(\sum_lx_l^s)^{1/s}\) and (5.6) give, as in (5.9),

\[ \sum_\lambda\mathsf V_j(\lambda)\,\bigl|\mathbf q'_{j,\lambda}-I_j^{1/2}\delta_{\lambda,-\mathbf e_j}\bigr|\,e^{|\lambda|/2}\le C|\mu|^{1/15}I_j^{1/2},\qquad\mathsf V_j(\lambda)=\max\Bigl\{\beta_{0,j}^{-1},\max_{i\in\operatorname{supp}\lambda}\Bigl(\frac{I_j}{I_i}\Bigr)^{1/2}\Bigr\}. \tag{C.11}\]

*Proposition 5.2 holds for these tori, with \(|\mathbf q_j'|_{\mathfrak w}\le C_6j^{-5/2}\) in place of the first estimate in (b).* Indeed:

* (b) Let \(\lambda\ne0\) and \(i=\max\operatorname{supp}\lambda\). If \(i\le j\), then \(i\le j\beta_{0,j}\mathsf V_j(\lambda)\). If \(i>j\), then \(\mathsf V_j(\lambda)\ge(I_j/I_i)^{1/2}\ge2^{-1/2}(i/j)^{M/2}\ge i/(2j)\). So \(\mathfrak w(\lambda)\le2j\beta_{0,j}\mathsf V_j(\lambda)e^{|\lambda|/2}\) in both cases, and also for \(\lambda=0\). By (C.11) and (C.10) \(|\mathbf q'_j|_{\mathfrak w}\le I_j^{1/2}\bigl(e^{1/2}j+C|\mu|^{1/15}j\beta_{0,j}\bigr)\le2j\,I_j^{1/2}\beta_{0,j}\le2^{\ell+1}j^{1-\mathsf B}\le C_6j^{-5/2}\) for \(|\mu|\) small. As \(R\ge2C_6\), (3.4) gives \(|\mathbf q_j-\mathbf q_j'|_{\mathfrak w}\le C|\mu|j^{-5/2}\).
* (a) does not change.
* (c) If \(\operatorname{supp}\lambda\not\subset\{1,\dots,j-1\}\), then there is \(i\in\operatorname{supp}\lambda\) with \(i\ge j\), so \(I_i\le2I_j\) and \(\mathsf V_k(\lambda)\ge(I_k/(2I_j))^{1/2}\) for every \(k\). By (C.11) the sum of \(|\mathbf q'_{k,\lambda}-I_k^{1/2}\delta_{\lambda,-\mathbf e_k}|\) over these \(\lambda\) is at most \(C|\mu|^{1/15}I_j^{1/2}\). For \(k=j\) this shows that the left side of (c) with \(\mathbf q'\) in place of \(\mathbf q\) is at most \(C|\mu|^{1/15}I_j^{1/2}\). The vector \(-\mathbf e_k\) is among these \(\lambda\) only if \(k\ge j\), and then \(I_k\le2I_j\); so \(|\mathbf q'_k|_{[j]}\le2I_j^{1/2}\) for all \(k\). With \(|\mathbf q'_i|_1\le C_6i^{-3/2}\) it follows that

\[ |\mathbf q'^\gamma|_{[j]}\le|\gamma|\cdot2I_j^{1/2}\,C_6^{|\gamma|}\,\Pi(\gamma)^{-3/2}\max_{i\in\operatorname{supp}\gamma}i^{3/2}\le2I_j^{1/2}j^{3/2}\,(2C_6)^{|\gamma|}\,\Pi(\gamma)^{-3/2}\max\Bigl\{1,\frac{n_1(\gamma)}j\Bigr\}^{3/2}. \]

  As \(2C_6\le R\), (C.8) gives \(|\xi_j(\mathbf q',\overline{\mathbf q'})|_{[j]}\le C|\mu|I_j^{1/2}\), which is (5.11).
* (d) does not change; the values of \(\mathbf q'\) lie in the polydisc \(\{|q_j|\le Rj^{-3/2}\}\).

*The limit \(N\to\infty\).* Sections 6.1–6.3 use only Proposition 5.2 and the estimate \(|\mathbf q_j^{(N)}-I_j^{1/2}e^{-\mathrm i\theta_j}|\le C|\mu|^{1/15}j^{-5/2}\), which follows from (C.11), (C.10) and (b). So (i)–(v) hold. In Section 6.4 Lemma 6.1 holds for the map of Lemma C.3, with \(\mathfrak B_{R_1}\) in place of \(\mathfrak B_4\), by the same proof (the time interval is \([0,\mathsf T]\), and \(R=2R_1\)). By (b) and the diagonal argument of Section 6.1 we may assume that also the functions \(\mathbf q'^{(N)}_j\) and all their Fourier coefficients converge, uniformly on \(\mathbb T^{\mathbb N}\), to \(\mathbf q'_j\) and its Fourier coefficients. The terms with \(|\gamma|>J\) or \(n_1(\gamma)>J\) contribute at most \(C(2^{-J}+J^{-1})\) to \(\xi_j^{(N)}(\mathbf q'^{(N)},\overline{\mathbf q'^{(N)}})\), because \(|\mathbf q_i'^{(N)}|\le C_6i^{-5/2}\). So \(\mathbf q=\Xi(\mathbf q')\). (C.11) holds also in the limit, since \(m_0\) and \(\beta_{0,j}\) do not depend on \(N\) (Fatou). The first estimate in (C.2) follows from \(\mathsf V_j(\lambda)\ge\beta_{0,j}^{-1}\) and (C.10), as \(\mathsf B\ge\frac M4\). If \(\operatorname{supp}\lambda\not\subset\{1,\dots,j-1\}\), then there is \(i\in\operatorname{supp}\lambda\) with \(i\ge j\), so \(I_i\le2I_j\) and \(\mathsf V_j(\lambda)\ge2^{-1/2}\); this gives the second estimate. So (vi′) is proved.

*Different sequences give disjoint tori, and the corollaries.* The proof of Lemma 7.1 uses of the special form of the actions only that (6.3) holds and that \(|\mu|\) is small. (The property (vi) is not used in the proof.) So Lemma 7.1 holds with (C.1) in place of (1.4), and the proofs of the corollaries do not change. Theorem 5 is proved. ∎

### C.5 Remarks

1. *Comparison of (vi) and (vi′).* In the situation of Theorems 1, 3 and 4 the estimate (5.9), which is preserved in the limit \(N\to\infty\), gives \(\sum_\lambda|\mathbf q'_{j,\lambda}-I_j^{1/2}\delta_{\lambda,-\mathbf e_j}|\le C|\mu|^{1/15}I_j^{1/2}\), the sum over all \(\lambda\). In (C.2) the terms which contain only the angles of the modes \(1,\dots,j-1\) are excluded from this estimate; for them there is only the first, weaker estimate.

2. *Comparison with Theorem 4.* If \(\kappa_i\ge c_0e^{-ai^{\theta'}}\) and \(\theta'<\theta<1\), then \(\kappa_i\ge c\,e^{-bi^\theta}\) for every \(b>0\) with some \(c>0\). So Theorem 5 gives actions \(j^{-M}e^{-2\mathfrak rj^\theta}\) with every \(\mathfrak r>0\), as Theorem 4 does up to the factor \(j^{-M}\). But the statement (vi) of Theorem 4 on the normal form coordinates is stronger than (vi′).

3. *Large potentials.* Theorem 5 can be combined with Theorem 3: it holds for the potentials (A.1) with \(\kappa_i\ge c_0e^{-\Upsilon(i)}\), \(\kappa_i'\ge0\), \(\sum_i(\kappa_i+\kappa_i')<\infty\), under the conditions (P) and (ND), with constants which depend also on \(V_1,(\kappa_i),(\kappa_i')\). The changes are independent of each other. (The number \(m_*\) of Theorem 2′ then depends on \(C_0\) and \(\Upsilon\), and \(m_0\) has to be large depending also on \(J_*\) and \((\kappa_i')\), because \(J_0\ge\max(J_*+1,8C_0)\) and \(\kappa_i'/(2i)>2^{-m_0}\) for \(i\in\Lambda_*'\) are needed.) In Lemma C.3 "fast" and the number \(A\) are those of A.4, so that \(\rho=e^{A\mathsf T}r_0\). In A.4 of the numbers \(J_n\) only \(J_n\to\infty\), \(J_0\ge J_*+1\), \(J_0\) large and \(J_n\le2^{0.001m_n}\) are used. In Section 4.8 the exponent becomes \(0.305-0.94+0.04<-0.55\), which is sufficient.

4. *Fourier multipliers.* Corollary 3 has the following version: let the \(V_j\) be independent and uniformly distributed on \([-\tau_j,\tau_j]\), \(c_0e^{-\Upsilon(j)}\le\tau_j\le\frac1{20}\). Then Theorem 5 holds for the equation with \(V*\) in place of the potential. The proof is the same as in Section 7, with \(\tilde\kappa_j=\tau_j/(2j)\).

5. *Limits of the method.* For functions \(\Upsilon\) which are not concave, for instance \(\Upsilon(x)=x^2\), the proof fails: \(\mathsf u_1\) is not subadditive, and in the equation of the mode \(k=a+b+c\) the monomial \(q_{a+b+c}\bar q_a\bar q_b\bar q_c\) is too large already at the level \(0\). For actions which decay more slowly than every power of \(\kappa_j\), for instance for polynomially decaying actions and analytic potentials, it fails for another reason: at the level \(n\) the terms with four factors in modes slightly larger than \(J_n\) are not small enough, see Section 8, item 3.
