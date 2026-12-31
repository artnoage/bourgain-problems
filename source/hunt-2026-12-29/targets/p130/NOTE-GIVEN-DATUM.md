*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` and `NOTE-NLS-RANDOM-POTENTIAL.md` in this folder. Two other AI agents, who had no part in writing it, audited it (`AUDIT-GIVEN-DATUM-A.md`: Sections 1.4, 2 and 5; `AUDIT-GIVEN-DATUM-B.md`: Sections 0, 1.1 to 1.3, 3, 4, 6 and 7) and found no error and no gap in the theorems and proofs. Their corrections are made in this version. They concern credits (several papers are added in Section 7), a wrong sentence on the comparison with `RESULT.md`, wording and explanations, and two short additions to the proofs (in Sections 3.6 and 4.3); no theorem has changed. Item 9 of Section 6 was added after the audit. The abstract Theorem 3 is proved once more, in the form which is needed there, in Appendix B of the paper `papers/p189-random-discrete-nls-typical-data-localized-for-all-times.pdf` of 31 December 2026, which three further AI agents audited (`AUDIT-PAPER-ALL-TIMES-1.md` to `-3.md` in the folder `targets/p189`). It is not refereed, and no human has checked it. sha256 of the version that was audited: c8d4eb3019274bd119eeab5fe74fbc34185a724e0270d40d37e5d0623ee15906.*

# A torus of full dimension through a given initial datum: lattices with random frequencies, and the nonlinear Schrödinger equation with a random potential

## 0. Summary

In [A] and [B] we proved, for most values of the random parameters, that there is an invariant torus of full dimension with *prescribed actions* of polynomial decay. Such a theorem does not say whether a given initial datum lies on a torus. Here we prescribe *the initial datum* (for the Schrödinger equation: its normal form coordinates) and not the actions.

* **Theorem 1.** For the lattice systems of [A] (sites \(j\in\mathbb Z^d\), i.i.d. random frequencies \(v_j\), coupling of finite range and of order \(2r+2\) with the coupling constant \(\varepsilon\)) let \(z^0\) be an initial datum of polynomial decay, \(|z_j^0|^2\approx w_j^{-M}\), \(w_j=\max(1,|j|)\), \(M>d/r\), or more generally one with the summability condition (1.2). With probability at least \(1-C\varepsilon^{1/100}\) the solution with the initial value \(z^0\) lies on an invariant torus of full dimension. It is almost periodic in time, and \(|z_j(t)|^2=|z_j^0|^2(1+O(\varepsilon^{2/5}))\) for all times, uniformly in \(j\).
* **Corollary 1.** Let \(M>d/r\) and \(z_j^0=w_j^{-M/2}x_j\) with independent \(x_j\) which satisfy two moment conditions, for instance complex Gaussian variables. For most \(v\) the solutions of most of these initial data lie on such tori: the exceptional set has small measure with respect to the law of \(z^0\). For a fixed system (coupling constant \(1\)), the data \(A^{1/2}z^0\) and almost every \(v\) the measure of the exceptional set tends to \(0\) along the amplitudes \(A=2^{-i}\), \(i\to\infty\).
* **Proposition 1.** For integers \(r\) and a special coupling of the class the power \(d/r\) is sharp in these estimates, for fixed and for random data: if \(0<M\le d/r\), then for almost every \(v\) (and almost all of the random data) and for every \(\varepsilon\in(0,1]\) there are infinitely many sites \(j\) at which \(|z_j(t)|^2\) differs at some time from \(|z_j^0|^2\) by at least \(\frac1{32}|z_j^0|^2\).
* **Theorem 2, Corollary 2.** Analogous statements for the nonlinear Schrödinger equation with a random potential and Dirichlet conditions of [B], if the initial datum is given in the normal form coordinates \(q'\) of [B], Theorem 1(vi), and satisfies \(\frac12j^{-M}\le|q_j'|^2\le j^{-M}\) with \(M\ge100(K+5)\); in Corollary 2 the components are uniformly distributed on annuli (Gaussian data are not treated).

The new element of the proof is in the abstract KAM theorem (Theorem 3). In every step of the iteration the action variables are not centred at the torus but at a point which is chosen such that the approximate torus passes through the given point. The shifts of the centre are functions of the parameters. They are very small, because the given point lies, up to a small error, on the approximate torus of the step before.

**Conventions.** [A] is `RESULT.md` with its list `CORRECTIONS.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`; both are in this folder. This text is a continuation and not self-contained: Section 2 uses Sections 4.1–4.4 of [B], Section 3 uses Sections 2, 5.1, 5.4 and 5.6 of [A], Section 4 uses Section 6.2 of [A], Section 5 uses [B], and Section 6 quotes Theorem 2 of [A]. [C], which is mentioned in Section 6, item 7, is `NOTE-WAVE-RANDOM-POTENTIAL.md`. What is used is quoted at its place. \(C\) denotes constants which may change from line to line.

## 1. Setting and results

### 1.1 The lattice systems

As in [A], Section 1.1, let \(J=\mathbb Z^d\), \(d\ge1\), \(|j|=\max_a|j_a|\), \(w_j=\max(1,|j|)\), \(B(x,R)=\{j\in J:|j-x|\le R\}\), and let \(v=(v_j)_{j\in J}\) be independent random variables which are uniformly distributed on \([0,1]\); \(\mathbb P\) is their law. Let \(2r\in\{1,2,\dots\}\), \(R,D\in\mathbb N\), \(D\ge2r+2\), and let \(\mathcal P=\mathcal P(d,r,R,D)\) be the set of the formal sums \(P=\sum_{x\in J}P_x\), where \(P_x\) is a real valued polynomial in \(z_j,\bar z_j\), \(j\in B(x,R)\), of degree at most \(D\), without terms of degree less than \(2r+2\), and with coefficients of modulus at most \(1\). The system is

\[ \mathrm i\,\dot z_j=v_jz_j+\varepsilon\,\frac{\partial P}{\partial\bar z_j}(z,\bar z)\qquad(j\in J). \tag{1.1}\]

A solution is a function with values in \(\mathbb C^J\) whose components are \(C^1\) and satisfy (1.1). There is no linear coupling between the sites.

### 1.2 The initial datum

Let \(z^0\in\mathbb C^J\), \(I_j=|z_j^0|^2\) and \(M_j=\max_{|i-j|\le2R}I_i\). We assume that there are \(C_0\ge1\) and \(\vartheta\in[\frac12,1)\) with

\[ 0<|z_j^0|\le1\quad(j\in J),\qquad\sum_{j\in J}\Bigl(\frac{M_j^{r+1}}{I_j}\Bigr)^\vartheta\le C_0. \tag{1.2}\]

*Examples.* If the quotients \(I_j/I_k\), \(|j-k|\le1\), are bounded, then (1.2) means \(\sum_jI_j^{\vartheta r}<\infty\), which is the condition of [A]. So \(|z_j^0|^2=w_j^{-M}\) is admitted if and only if \(M>d/r\). But (1.2) admits also data whose quotients \(I_j/I_k\) are not bounded. This is necessary, for instance, for Gaussian data with independent components.

### 1.3 Results for the lattice

\(\mathbb T=\mathbb R/2\pi\mathbb Z\), \(\mathbb T^J\) and \(\mathbb C^J\) carry the product topology, \(\mathbb Z^J_{\rm fin}\) is the set of the finitely supported \(l\in\mathbb Z^J\), \(|l|=\sum_j|l_j|\).

**Theorem 1.** *Let \(d,r,R,D,C_0,\vartheta\) be given. There are \(C\ge1\) and \(\varepsilon_0>0\), depending only on these numbers, with the following property. For every \(P\in\mathcal P\), every \(z^0\) with (1.2) and every \(0<\varepsilon\le\varepsilon_0\) there is a Borel set \(\mathcal G(z^0)\subset[0,1]^J\) with \(\mathbb P(\mathcal G(z^0))\ge1-C\varepsilon^{1/100}\), such that for every \(v\in\mathcal G(z^0)\) there are \(\omega\in\mathbb R^J\), \(\mathsf x\in\mathbb T^J\) and functions \(g_j:\mathbb T^J\to\mathbb C\) for which the map*

\[ K:\mathbb T^J\to\mathbb C^J,\qquad K_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}\bigl(1+g_j(\theta)\bigr), \]

*satisfies:*

*(i) for every \(\theta\in\mathbb T^J\) the function \(t\mapsto K(\theta+t\omega)\), \(t\in\mathbb R\), is a solution of (1.1), and \(K(\mathsf x)=z^0\). So \(z(t)=K(\mathsf x+t\omega)\) is the solution with the initial value \(z(0)=z^0\); it is the only one among the functions which are bounded in \(j\), locally uniformly in \(t\);*

*(ii) \(|\omega_j-v_j|\le C\varepsilon\) for all \(j\), and \(l\cdot\omega\ne0\) for all \(l\in\mathbb Z^J_{\rm fin}\setminus\{0\}\);*

*(iii) \(g_j(\theta)=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}\), \(l\in\mathbb Z^J_{\rm fin}\), with \(\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le C\varepsilon^{2/5}\). In particular*

\[ \sup_{t\in\mathbb R}\,\sup_{j\in J}\Bigl|\frac{|z_j(t)|^2}{|z_j^0|^2}-1\Bigr|\le3C\varepsilon^{2/5}; \]

*(iv) \(K\) is continuous and injective. So \(K(\mathbb T^J)\) is a compact invariant set which is homeomorphic to \(\mathbb T^J\), and each orbit in it is dense in it;*

*(v) every component of \(t\mapsto K(\theta+t\omega)\) is an almost periodic function, which extends to a bounded holomorphic function in the strip \(|\mathrm{Im}\,t|<\frac13\).*

For the statement on random data we say, for \(\eta\in(0,1)\) and a datum \(z^0\) with \(z_j^0\ne0\) for all \(j\), that *the solution of a system of the form (1.1) with the initial value \(z^0\) is \(\eta\)-regular*, if there are \(\omega,\mathsf x,g\) such that (i), (iv) and (v) are true, \(\omega\) is rationally independent as in (ii), \(|\omega_j-v_j|\le\eta\) for all \(j\), and \(\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le\eta\). Then \(\bigl||z_j(t)|^2/|z_j^0|^2-1\bigr|\le3\eta\) for all \(j\) and \(t\).

**Corollary 1.** *Let \(P\in\mathcal P\), \(M>d/r\), \(\vartheta\in[\frac12,1)\), \(\vartheta>\frac d{rM}\), and let \(x_j\) \((j\in J)\) be independent complex random variables, which are independent of \(v\), with*

\[ \sup_{j\in J}\mathbb E|x_j|^{-2\vartheta}<\infty,\qquad\sup_{j\in J}\mathbb E|x_j|^{2(r+1)}<\infty. \]

*Let \(z_j^0=w_j^{-M/2}x_j\), let \(\mathbf m\) be the law of \(z^0\) on \(\mathbb C^J\), and \(c_3=\frac12\min\bigl(\frac1{200},\frac{r\vartheta}{D-2}\bigr)\).*

*(a) There are \(C\) and \(\varepsilon_1>0\), which depend only on \(d,r,R,D,M,\vartheta\) and the two suprema, but not on \(P\in\mathcal P\), such that for every \(0<\varepsilon\le\varepsilon_1\) and all \(v\) outside of a set of probability at most \(C\varepsilon^{c_3}\)*

\[ \mathbf m\bigl\{z^0:\text{ the solution of (1.1) with the initial value }z^0\text{ is not }\varepsilon^{1/6}\text{-regular}\bigr\}\le\varepsilon^{c_3}. \]

*(b) Consider the fixed system \(\mathrm i\dot z_j=v_jz_j+\partial P/\partial\bar z_j\), and let \(A_i=2^{-i}\), \(i\in\mathbb N\). For almost every \(v\) and \(\mathbf m\)-almost every \(z^0\) the solution with the initial value \(A_i^{1/2}z^0\) is \(A_i^{r/6}\)-regular for all sufficiently large \(i\). For almost every \(v\) the \(\mathbf m\)-measure of the set of the \(z^0\), for which this solution is not \(A_i^{r/6}\)-regular, is at most \(A_i^{rc_3}\) for all sufficiently large \(i\).*

*Examples.* The conditions on \(x_j\) are satisfied for every \(\vartheta<1\) if the \(x_j\) are complex Gaussian variables with \(\mathbb E|x_j|^2=1\), or if they are uniformly distributed on a disc or on an annulus. In the Gaussian case \(\mathbf m\) is the Gaussian measure on \(\mathbb C^J\) with independent components of variance \(w_j^{-M}\). Almost surely \(\sup_j|z_j^0|^2w_j^M=\infty\) and \(\inf_j|z_j^0|^2w_j^M=0\).

*No spreading.* If the solution is \(\eta\)-regular and \(3\eta\le1\), then \(|z_j(t)|^2\le2|z_j^0|^2\) for all \(j\) and \(t\), hence \(\sum_jw_j^b|z_j(t)|^2\le2\sum_jw_j^b|z_j^0|^2\) for all \(t\in\mathbb R\) and \(b\ge0\). In the situation of Corollary 1, if \(M>d\) (for \(r\le1\) this is no restriction), the right hand side is almost surely finite for every \(b\in[0,M-d)\), because \(\sup_j\mathbb E|x_j|^2<\infty\). So for small \(\varepsilon\), most \(v\) and most data of this kind there is no transport to infinity, for all times.

*For integers \(r\) the exponent \(d/r\) is sharp*, within the class \(\mathcal P\) (for a special \(P\)) and as far as the estimate of the numbers \(|z_j(t)|^2\) is concerned, for fixed and for random data:

**Proposition 1.** *Let \(r\ge1\) be an integer, \(J_0=\{i\in\mathbb Z^d:i_1\text{ even}\}\), \(i'=i+e_1\) with the first unit vector \(e_1\), and*

\[ P(z,\bar z)=\sum_{i\in J_0}\bigl(|z_i|^2+|z_{i'}|^2\bigr)^r\bigl(z_i\bar z_{i'}+\bar z_iz_{i'}\bigr) \]

*as in [A], Theorem 2 \((2^{-r}P\in\mathcal P(d,r,1,2r+2))\). For \(z^0\in\mathbb C^J\) let \(N_i=|z_i^0|^2+|z_{i'}^0|^2\) \((i\in J_0)\).*

*(a) Let \(z^0\in\mathbb C^J\) be fixed, and let \(J_1\subset J_0\) be a set with \(N_i\to0\) for \(i\in J_1\), \(|i|\to\infty\), and \(\sum_{i\in J_1}N_i^r=\infty\). Then for almost every \(v\) and for every \(\varepsilon\in(0,1]\) the solution of (1.1) with the initial value \(z^0\) satisfies*

\[ \sup_{0\le t\le\pi/(\varepsilon N_i^r)}\bigl||z_i(t)|^2-|z_i^0|^2\bigr|\ge\tfrac1{32}N_i\qquad\text{for infinitely many }i\in J_1\text{ with }N_i>0. \]

*(b) Let \(0<M\le d/r\) and \(z_j^0=w_j^{-M/2}x_j\), where the \(x_j\) are independent complex random variables, independent of \(v\), which are identically distributed and not almost surely equal to \(0\), or which satisfy the two moment conditions of Corollary 1 for some \(\vartheta>0\). Then almost surely for every \(\varepsilon\in(0,1]\) there are infinitely many \(i\in J_0\) with \(z_i^0\ne0\) and*

\[ \sup_{0\le t\le\pi/(\varepsilon N_i^r)}\Bigl|\frac{|z_i(t)|^2}{|z_i^0|^2}-1\Bigr|\ge\frac1{32}. \]

For instance, the datum \(z_j^0=w_j^{-M/2}\) satisfies (1.2) if \(M>d/r\), and the hypothesis of (a), with \(J_1=J_0\), if \(0<M\le d/r\). For the present \(P\), complex Gaussian \(x_j\) and \(M>d/r\) the left hand side in (b) is, by Corollary 1, with a probability close to \(1\) at most \(3(2^r\varepsilon)^{1/6}\) for small \(\varepsilon\), for all \(i\) and with the supremum over all \(t\in\mathbb R\).

The system in Proposition 1 consists of uncoupled pairs of sites and is integrable, and every component of each of its solutions is quasi-periodic with at most two basic frequencies (Section 4.4). So the proposition does not say that the solutions are not almost periodic. It says that the numbers \(|z_i(t)|^2\) do not stay near their initial values with a small relative error which is uniform in \(i\); in the situation of (b) the solution is almost surely not \(\eta\)-regular for any \(\eta<\frac1{96}\), whatever \(\varepsilon\in(0,1]\) is, if \(x_j\ne0\) almost surely for all \(j\). At the site \(i\) a change of \(|z_i|^2\) by \(\frac1{32}N_i\) needs at least the time \(1/(32\varepsilon N_i^r)\), because \(\bigl|\frac d{dt}|z_i|^2\bigr|\le\varepsilon N_i^{r+1}\); this time tends to infinity with \(|i|\), if \(N_i\to0\). (At sites with \(|z_i^0|^2\ll N_i\) a relative change by \(\frac1{32}\) may be seen earlier.)

### 1.4 The nonlinear Schrödinger equation

We use the setting of [B], Section 1.1, and quote: \(V=V_v=V_1-2\sum_{i\ge1}v_i\cos2ix\), \(v_i\) independent and uniformly distributed on \([-\kappa_i,\kappa_i]\), \(\kappa_i\ge c_0i^{-K}\), \(K>1\), \(\|V_1\|_\infty+2\sum\kappa_i\le\tau_*\); \(\lambda_j\), \(\psi_j\) are the Dirichlet eigenvalues and the real normalised eigenfunctions of \(-\partial_x^2+V\) on \((0,\pi)\), with \(\int_0^\pi\psi_j\sin jx\,dx>0\); the equation is

\[ \mathrm iu_t=-u_{xx}+V(x)u+\mu\,g'(|u|^2)u,\qquad u(t,0)=u(t,\pi)=0, \tag{1.3}\]

with a real polynomial \(g(s)=\sum_{p=2}^{p_{\max}}g_ps^p\), \(|g_p|\le1\). By [B], Lemma 6.1 and Theorem 1(vi), there is for \(|\mu|\le\mu_0\) and for every \(v\) (not only for the good ones) an injective map \(\Xi=\mathrm{id}+\xi:\{q'\in\mathbb C^{\mathbb N}:|q_j'|\le2j^{-3/2}\}\to\mathbb C^{\mathbb N}\), \(|\xi_j|\le C|\mu|j^{-3/2}\), which depends on \(V,\mu,g,M\) only. We use \(q'\) as coordinates of the function

\[ u=\sum_{j\ge1}\Xi_j(q')\,\psi_j. \tag{1.4}\]

**Theorem 2.** *Let \(K,c_0,p_{\max},M\ge100(K+5)\), \(V_1,(\kappa_i),g\) be as in Theorem 1 of [B]. There are \(C\ge1\) and \(\mu_0>0\), which depend only on \(K,c_0,p_{\max},M\), with the following property. Let \(0<|\mu|\le\mu_0\), and let \(q'^0\in\mathbb C^{\mathbb N}\) satisfy*

\[ \tfrac12j^{-M}\le|q_j'^0|^2\le j^{-M}\qquad(j\ge1). \tag{1.5}\]

*For all \(v\) in a Borel set \(\mathcal G(q'^0)\) of probability at least \(1-C|\mu|^{1/100}\) the solution \(u\) of (1.3) with the initial value \(u^0=\sum_j\Xi_j(q'^0)\psi_j\) lies on an invariant torus of full dimension: there are \(\omega\in\mathbb R^{\mathbb N}\), \(\mathsf x\in\mathbb T^{\mathbb N}\) and a continuous injective map \(\mathcal K:\mathbb T^{\mathbb N}\to H^2(0,\pi)\cap H_0^1(0,\pi)\) with \(\mathcal K(\mathsf x)=u^0\), \(u(t)=\mathcal K(\mathsf x+t\omega)\), which have the properties (i)–(vi) of Theorem 1 of [B] with \(I_j=|q_j'^0|^2\) in (iv)–(vi), while the actions in (iii) are numbers \(\hat I_j\) with \(|\hat I_j/I_j-1|\le C|\mu|^{1/2}\).*

What is fixed before \(v\) is drawn is the sequence \(q'^0\), not the function \(u^0\). The map \(\Xi\) and the functions \(\psi_j\) depend on \(V=V_v\) and on \(\mu\), hence so does \(u^0=\sum_j\Xi_j(q'^0)\psi_j\). The theorem is no statement on a function \(u^0\) which is given independently of the potential; see Section 6, item 6. The numbers \(\hat I_j\) depend on \(v\), \(\mu\) and \(q'^0\).

Here "the solution" is the only one in the class of all \(u\in C(\mathbb R;L^2(0,\pi))\) which are bounded on \([-T,T]\times(0,\pi)\) for every \(T\) and satisfy (1.3) in the integrated form \(u(t)=e^{-\mathrm itL}u^0-\mathrm i\mu\int_0^te^{-\mathrm i(t-t')L}g'(|u|^2)u\,dt'\), \(L=-\partial_x^2+V\) with Dirichlet conditions. In particular \(u\) is almost periodic in \(H^2\), and \(\bigl||q_j'(t)|^2/|q_j'^0|^2-1\bigr|\le C|\mu|^{2/5}\) for all \(j\) and \(t\), where \(q'(t)\) are the coordinates (1.4) of \(u(t)\).

**Corollary 2.** *Let \(K,c_0,p_{\max},M,V_1,(\kappa_i),g\) be as in Theorem 2. Let the components of \(q'^0\) be independent, independent of \(v\), and let \(q_j'^0\) be uniformly distributed (with respect to the area) on the annulus \(\frac12j^{-M}\le|q|^2\le j^{-M}\). Let \(\mathbf m\) be the law of \(q'^0\).*

*(a) With constants \(C\) and \(\mu_0\) which depend only on \(K,c_0,p_{\max},M\): for \(0<|\mu|\le\mu_0\) and all \(v\) outside of a set of probability at most \(C|\mu|^{1/200}\) the assertion of Theorem 2 holds for all \(q'^0\) outside of a set of \(\mathbf m\)-measure at most \(|\mu|^{1/200}\).*

*(b) Let \(\mu=1\) in (1.3) and \(A_i=2^{-i}\). For almost every \(v\) and all sufficiently large \(i\) the solutions with the initial values \(A_i^{1/2}\sum_j\Xi_j^{(i)}(q'^0)\psi_j\) lie, for all \(q'^0\) outside of a set of \(\mathbf m\)-measure at most \(A_i^{1/200}\), on invariant tori of full dimension with the properties of Theorem 2 after scaling. Here \(\Xi^{(i)}\) is the map \(\Xi\) for \(\mu=A_i\) and the polynomial \(\sum_pA_i^{p-2}g_ps^p\).*

So for small \(\mu\) and most potentials (all \(v\) outside of a set of probability at most \(C|\mu|^{1/200}\)) the union of the invariant tori has nearly full measure with respect to the law of the random function (1.4). (Here \(v\) is fixed; this law depends on \(V\) and \(\mu\).)

## 2. An abstract KAM theorem for the torus through a given point

### 2.1 Notation and facts from [B]

This section uses Sections 4.1–4.4 of [B]. We repeat the definitions; the facts (2.4)–(2.9) are proved there, and the numbers in brackets are those of [B].

Let \(s=\frac1{10}\), \(\Lambda\) a finite set, \(I_j>0\) and \(p_j\ge1\) for \(j\in\Lambda\). The variables are \(\theta\in\mathbb T^\Lambda\), \(y\in\mathbb R^\Lambda\), with the complex domains \(D_\sigma=\{|\mathrm{Im}\,\theta_j|\le\sigma,|y_j|\le e^\sigma\}\). We consider real series \(F=\sum_{l,m}F_{l,m}e^{\mathrm il\cdot\theta}y^m\), \((l,m)\in\mathbb Z^\Lambda\times\mathbb N_0^\Lambda\), whose coefficients are \(C^1\) functions of the parameters \(v\) in a closed box \(B\subset\mathbb R^\Lambda\). The Hamiltonian equations of \(F\) are

\[ \dot\theta_k=I_k^{-1}\partial_{y_k}F,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}F\qquad(k\in\Lambda), \tag{2.1}\]

i.e. they are taken with respect to \(\sum_kI_kdy_k\wedge d\theta_k\). \(\varphi_F^t\) is their flow. \(\{F,G\}=\sum_kI_k^{-1}(\partial_{\theta_k}F\partial_{y_k}G-\partial_{y_k}F\partial_{\theta_k}G)\).

*Numbers.* \(m_0\in\mathbb N\), \(m_{n+1}=\lceil\frac54m_n\rceil\), \(\chi_n=2^{-0.99m_n}\), \(K_n=2^{m_n/2000}\), \(\rho_n=2^{-5(m_{n+1}-m_n)}\), \(\delta_n=2^{-n-5}\), \(\sigma_n=\frac12+2^{-n-1}\), \(P_n=\prod_{i<n}\rho_i=2^{-5(m_n-m_0)}\). For given absolute constants \(C,a>0\) we have \(C2^{10n}\le2^{am_n}\) for all \(n\ge0\), if \(m_0\) is large; this is used finitely often. We have \(\frac54m_n\le m_{n+1}\le\frac54m_n+1\) and \(m_{n+1}-m_n\ge\frac14m_0\).

*Boxes of the parameters.* Let \(0<\tau_j\le2^{-m_0}\), \(v^0\in\mathbb R^\Lambda\), \(B_0=\prod_j[v_j^0-\tau_j,v_j^0+\tau_j]\). \(\mathbb P\) is the uniform distribution on \(B_0\). The boxes \(B_n\) of generation \(n\) have the half-lengths \(b_{n,j}=\tau_j2^{-i}\), \(i\ge0\) minimal with \(\tau_j2^{-i}\le2^{-m_n}\); they are nested. For almost every \(v\) (for all \(v\) which lie on no boundary of a box) \(B_n(v)\) is the box of generation \(n\) which contains \(v\), and \(\mathfrak F_n\) is the \(\sigma\)-algebra generated by the boxes of generation \(n\). Let \(g_{n,j}=\max(1,2^{-m_n}/\tau_j)\) and, for \(l\ne0\),

\[ \mathbf g_n(l)=p(l)g_n(l),\qquad p(l)=\max_{j\in\operatorname{supp}l}p_j,\quad g_n(l)=\max_{j\in\operatorname{supp}l}g_{n,j},\qquad p(0)=g_n(0)=\mathbf g_n(0)=1. \]

*Quasi-norms.* On a box \(B_n\) let \(\|f\|_n=\sup_{B_n}|f|+2^{-m_n}\sum_i\sup_{B_n}|\partial_{v_i}f|\). For \(A\subset\Lambda\) let \(W_k(A)=\max_{j\in A\cup\{k\}}(I_k/I_j)^{s/2}\ge1\), \(W_k(l,m)=W_k(\operatorname{supp}(l,m))\), and

\[ [\![F]\!]_{n,\sigma}=\sum_l\mathbf g_n(l)\sup_{k\in\Lambda}\sum_{m:(l,m)\ni k}I_k^{-s}W_k(l,m)\|F_{l,m}\|_n^s\,e^{s\sigma|(l,m)|}, \tag{2.2}\]

where \((l,m)\ni k\) means \(k\in\operatorname{supp}(l,m)\) and \(|(l,m)|=|l|+|m|\). Constant terms do not contribute. For a family \(w=(w_k)_{k\in\Lambda}\) of series with numerical coefficients let

\[ |w|^\circ_\sigma=\sum_lp(l)\sup_{k\in\Lambda}\sum_mW_k(l,m)|w_{k;l,m}|^se^{s\sigma|(l,m)|}. \tag{2.3}\]

If several members of a family belong to the same site \(k\), as for \((a_k,b_k)_{k\in\Lambda}\), then the supremum in (2.3) is taken over all members, with the weight \(W_k\) of their site. For families of series with coefficients in \(C^1(B_n)\) let \(|w|_{n,\sigma}\) be defined by the same formula with \(\mathbf g_n(l)\) in place of \(p(l)\) and \(\|w_{k;l,m}\|_n\) in place of \(|w_{k;l,m}|\); so \(|w|^\circ_\sigma\le|w|_{n,\sigma}\) for the values at a point \(v\in B_n\). These quasi-norms are subadditive and nondecreasing in \(\sigma\), and finite quasi-norms imply absolute convergence on \(D_\sigma\), since \(\sum x_i\le(\sum x_i^s)^{1/s}\) for \(x_i\ge0\). \(\|\cdot\|_n\) is submultiplicative.

*Facts.* If \(B_{n+1}\subset B_n\), then for the restrictions to \(B_{n+1}\) (4.12)

\[ \|f\|_{n+1}\le\|f\|_n,\qquad[\![F]\!]_{n+1,\sigma}\le[\![F]\!]_{n,\sigma}. \tag{2.4}\]

There are absolute constants \(c_2\in(0,1)\) and \(C\) such that for \(0<\delta\le1\), \(\sigma\ge0\), \(\sigma+3\delta\le1\) and every real \(F\) with \([\![F]\!]_{n,\sigma+3\delta}\le c_2\delta^2\) the flow maps \(D_\sigma\) into \(D_{\sigma+\delta}\) for \(|t|\le1\), and (Lemmas 4.2, 4.3)

\[ |\varphi_F^t-\mathrm{id}|_{n,\sigma+\delta}\le\tfrac8\delta[\![F]\!]_{n,\sigma+3\delta},\qquad[\![G\circ\varphi^t_F-G]\!]_{n,\sigma}\le C\delta^{-3}[\![F]\!]_{n,\sigma+3\delta}[\![G]\!]_{n,\sigma+3\delta}; \tag{2.5}\]

here \(\varphi_F^t-\mathrm{id}\) stands for the family of all its components, the ones with the index \(k\) for \(\theta_k\) and for \(y_k\). As in [B], the quasi-norms of functions of \(t\) contain the sum over the powers of \(t\); so the estimates are not affected by integrals \(\int_0^1\dots dt\). If \(0<\delta\le1\), \(\sigma\ge0\), \(T(\theta,y)=(\theta+a,y+b)\), \(|(a,b)|^\circ_\sigma\le u\) and \(Cu\le\delta\), then for every family \(w\) of series with numerical coefficients (Lemma 4.1)

\[ |w\circ T-w|^\circ_\sigma\le\frac{Cu}\delta|w|^\circ_{\sigma+\delta}. \tag{2.6}\]

Let \(\omega:B_n\to\mathbb R^\Lambda\) be \(C^1\) with \(\sum_i\sup_{B_n}|\partial_{v_i}(\omega_j-v_j)|\le\frac12\) for all \(j\), and let \(m_0\) be large. If \(B_{n+1}\subset B_n\) has the centre \(c\) and \(0<|l|\le K_{n+1}\), then (Lemma 4.4(a))

\[ |l\cdot\omega(v)-l\cdot\omega(c)|\le\tfrac12\chi_{n+1}\ \text{ on }B_{n+1},\qquad\|(l\cdot\omega)^{-1}\|_{n+1}\le3\chi_{n+1}^{-1}\ \text{ if }|l\cdot\omega(c)|\ge\chi_{n+1}, \tag{2.7}\]

and if \(v\) is uniformly distributed in \(B_n\), then for all \(l\ne0\) and \(\chi>0\) (Lemma 4.4(b))

\[ \mathbb P(|l\cdot\omega(v)|\le\chi)\le4\cdot2^{m_n}g_n(l)\chi . \tag{2.8}\]

Finally, for \(l\ne0\) (4.13)

\[ \mathbf g_{n+1}(l)\min\{1,8\cdot2^{m_n}\chi_{n+1}g_n(l)\}\le8\cdot2^{m_n}\chi_{n+1}\mathbf g_n(l). \tag{2.9}\]

### 2.2 Shifts which depend on the parameters

Let \(\varkappa_n=2^{-2.65m_n}\) for \(n\ge0\).

**Lemma 2.1 (shift).** *Let \(0<\varkappa\le\rho\), \(\rho^s\le\frac14\), \(0\le\sigma\le1\), and let \(c=(c_j)_{j\in\Lambda}\), \(c_j\in C^1(B_n)\), \(\|c_j\|_n\le\varkappa\). For a series \(f\) with coefficients in \(C^1(B_n)\) let \((\mathcal Sf)(\theta,y)=\rho^{-1}f(\theta,c+\rho y)\), and let \(f_{\le1}\), \(f_{\ge2}\) be the parts of degree \(\le1\) and \(\ge2\) in \(y\). Then, with \([\![\cdot]\!]_\sigma=[\![\cdot]\!]_{n,\sigma}\),*

\[ [\![\mathcal S(f_{\le1})]\!]_\sigma\le2\rho^{-s}[\![f_{\le1}]\!]_\sigma,\quad[\![(\mathcal S(f_{\ge2}))_{\le1}]\!]_\sigma\le(2\varkappa^s+\rho^{-s}\varkappa^{2s})[\![f_{\ge2}]\!]_\sigma,\quad[\![(\mathcal S(f_{\ge2}))_{\ge2}]\!]_\sigma\le4\rho^s[\![f_{\ge2}]\!]_\sigma . \]

*Moreover \(|w(\theta,c+\rho y)|^\circ_\sigma\le|w|^\circ_\sigma\) for all families \(w\) and all \(c\in\mathbb R^\Lambda\) with \(|c|_\infty\le\varkappa\).*

*Proof.* A monomial \(f_{l,m}e^{\mathrm il\cdot\theta}y^m\) gives the monomials \(\rho^{-1}\binom m{m'}c^{m-m'}\rho^{|m'|}f_{l,m}e^{\mathrm il\cdot\theta}y^{m'}\), \(m'\le m\), and \(\|c^{m-m'}f_{l,m}\|_n\le\varkappa^{|m-m'|}\|f_{l,m}\|_n\). If \(k\in\operatorname{supp}(l,m')\) then \(k\in\operatorname{supp}(l,m)\), and \(W_k(l,m')\le W_k(l,m)\). Therefore it is sufficient to estimate, for fixed \(m\) with \(|m|=q\), the sum \(\Sigma\) of the numbers \((\rho^{-1}\binom m{m'}\varkappa^{q-|m'|}\rho^{|m'|})^se^{s\sigma|m'|}\) over the \(m'\) under consideration and to compare it with \(e^{s\sigma q}\). For \(q=0\) we have \(\Sigma=\rho^{-s}\). For \(q=1\), \(\Sigma\le\rho^{-s}\varkappa^s+e^{s\sigma}\le2\rho^{-s}e^{s\sigma}\). Let \(q\ge2\). The term \(m'=0\) is at most \(\rho^{-s}\varkappa^{qs}\le\rho^{-s}\varkappa^{2s}\), and the terms with \(|m'|=1\) give at most \(\sum_jm_j^s\varkappa^{(q-1)s}e^{s\sigma}\le q\varkappa^{(q-1)s}e^{s\sigma}\le2\varkappa^se^{s\sigma q}\), since \(q\varkappa^{(q-2)s}\le q4^{-(q-2)}\le2\). By \(\sum_{|m'|=q'}\binom m{m'}=\binom q{q'}\) the terms with \(|m'|=q'\ge2\) give at most

\[ \sum_{q'=2}^q\binom q{q'}\rho^{(q'-1)s}\varkappa^{(q-q')s}e^{s\sigma q'}\le\rho^se^{s\sigma q}\,2^q\,4^{-(q-2)}\le4\rho^se^{s\sigma q}. \]

The last assertion follows from \(\prod_j(\varkappa^s+\rho^se^{s\sigma})^{m_j}\le1\). ∎

### 2.3 The theorem

**Theorem 3.** *There is an absolute constant \(m_*\) with the following property. Let \(\Lambda\) be finite, \(I_j>0\), \(p_j\ge1\), \(m_0\ge m_*\), \(0<\tau_j\le2^{-m_0}\) \((j\in\Lambda)\), \(v^0\in\mathbb R^\Lambda\). Let*

\[ H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(v)I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}(v)=\mathsf e_j+v_j+\zeta_j(v),\quad\mathsf e_j\in\mathbb R, \]

*be a real series in \((\theta,y)\) with coefficients in \(C^1(B_0)\), \(R_0\) of degree \(\le1\) in \(y\) and without constant term, \(Q_0\) containing only monomials of degree \(\ge2\) in \(y\), let \(\theta^*:B_0\to\mathbb R^\Lambda\) be \(C^1\), and assume*

* *(H1) \(\sum_i\sup_{B_0}|\partial_{v_i}\zeta_j|\le\frac14\) for all \(j\in\Lambda\);*
* *(H2) \([\![R_0]\!]_{0,1}\le2^{-m_0/2}\);*
* *(H3) \([\![Q_0]\!]_{0,1}\le2^{-0.4m_0}\);*
* *(H4) \(\tau_j\sum_i\sup_{B_0}|\partial_{v_i}\theta^*_j|\le\frac1{16}\) for all \(j\in\Lambda\).*

*Then there is a Borel set \(\mathbf G\subset B_0\) with \(\mathbb P(\mathbf G)\ge1-2^{-0.07m_0}\), and for \(v\in\mathbf G\) there are vectors \(\omega,z,\mathsf x^*\in\mathbb R^\Lambda\) and real analytic maps \(A,B:\mathbb T^\Lambda\to\mathbb R^\Lambda\), all depending on \(v\), such that with \(\mathbf K(\theta)=(\theta+A(\theta),z+B(\theta))\):*

*(a) for every \(\theta\in\mathbb T^\Lambda\) the function \(t\mapsto\mathbf K(\theta+t\omega)\), \(t\in\mathbb R\), is a solution of the equations (2.1) of \(H_0\) at the parameter value \(v\);*

*(b) \(\mathbf K(\mathsf x^*)=(\theta^*(v),0)\);*

*(c) \(|A|^\circ_{1/2},|B|^\circ_{1/2}\le2^{-0.2m_0}\), and \(|z_j|,|\mathsf x^*_j-\theta^*_j(v)|\le2^{-2.6m_0}\) for all \(j\in\Lambda\);*

*(d) \(|\omega_j-\omega_j^{(0)}(v)|\le3\cdot2^{-5m_0}\) for all \(j\); \(\omega\) is a Borel function of \(v\in\mathbf G\); if \(l\in\mathbb Z^\Lambda\setminus\{0\}\) and \(n\ge0\) are such that \(|l|\le2^{m_n}\) and \(2^{-m_n}\le\min_{\operatorname{supp}l}\tau_j\), then \(\mathbb P\{v\in\mathbf G:|l\cdot\omega(v)|\le2^{-2m_n}\}\le8\cdot2^{-m_n}\);*

*(e) \(\int_\gamma\mathbf K^*\bigl(\sum_kI_ky_kd\theta_k\bigr)=\sum_kI_kz_k\int_\gamma d\theta_k\) for every piecewise \(C^1\) closed curve \(\gamma\) in \(\mathbb T^\Lambda\).*

*Remarks.* 1. Theorem 2 of [B] gives, under (H1)–(H3), a torus \(\mathbf K(\theta)=(\theta+A(\theta),B(\theta))\) with \(z=0\), i.e. with prescribed actions \(I_j\), *near* the points \((\theta,0)\). Here the torus passes *through* the given point \((\theta^*(v),0)\), and its actions \(I_jz_j\) (relative to \(y=0\)) are not prescribed. The new element of the proof is the choice of the centre in every step of the iteration, see (2.13).

2. All constants are independent of \(\Lambda\). In the application to the lattice (Section 3) the given point depends on \(v\), because it is the image of a fixed point under a transformation which depends on \(v\); this is the reason for \(\theta^*(v)\). (In Section 5 \(\theta^*\) is constant.) In (H4) \(\theta_j^*\) may vary by an amount of order \(1\), and by more if \(\tau_j\) is much smaller than other \(\tau_i\), when \(v\) varies in \(B_0\).

3. (e) with the \(j\)-th basic cycle \(\gamma_j\) (on which \(\theta_j\) runs from \(0\) to \(2\pi\) and the other angles are constant) shows \(z_j=(2\pi I_j)^{-1}\int_{\gamma_j}\mathbf K^*\bigl(\sum_kI_ky_kd\theta_k\bigr)\). So \(z\) is determined by the torus, although \(B\) is not normalised to mean value zero.

### 2.4 Proof of Theorem 3: the iteration

The proof is the one of Theorem 2 of [B] (Sections 4.5–4.7 there) with one additional operation, the shift of the centre. We give it completely.

Put \(\mathbf G_{-1}=B_0\). For \(n=0,1,2,\dots\) we construct for every box \(B_n\subset\mathbf G_{n-1}\) of generation \(n\) a \(C^1\) map \(\mathsf x_n:B_n\to\mathbb R^\Lambda\) with

\[ 2^{-m_n}\sum_i\sup_{B_n}|\partial_{v_i}\mathsf x_{n,j}|\le\tfrac1{16}g_{n,j}+\sum_{k<n}\varkappa_k\le\tfrac18g_{n,j}\qquad(j\in\Lambda), \tag{2.10}\]

and a real Hamiltonian

\[ H_n=N_n+R_n+Q_n,\qquad N_n=\sum_j\omega_j^{(n)}(v)I_jy_j\qquad(v\in B_n), \]

with coefficients in \(C^1(B_n)\), \(R_n\) of degree \(\le1\) in \(y\) and without constant term, \(Q_n\) containing only monomials of degree \(\ge2\) in \(y\), and

\[ \omega_j^{(n)}=\omega_j^{(0)}+\sum_{k<n}\eta_j^{(k)},\qquad\eta_j^{(k)}=I_j^{-1}(R_k)_{(0,\mathbf e_j)}, \tag{2.11}\]

where \(\mathbf e_j\) is the unit vector and \(R_k\) belongs to the box of generation \(k\) which contains \(B_n\). Put

\[ r_n=[\![R_n]\!]_{n,\sigma_n},\quad q_n=[\![Q_n]\!]_{n,\sigma_n},\quad\mathbf G_n=\{v\in\mathbf G_{n-1}:r_n\le2^{-0.4m_n},\ q_n\le2^{-0.4m_n}\}. \]

\(r_n,q_n\) are constant on the boxes of generation \(n\), so \(\mathbf G_n\) is a finite union of such boxes. For \(n=0\) the Hamiltonian is given, \(\mathsf x_0=\theta^*\), and \(\mathbf G_0=B_0\) by (H2), (H3); (2.10) for \(n=0\) is (H4), because \(g_{0,j}=2^{-m_0}/\tau_j\).

*Frequencies.* Let \(B_n\subset\mathbf G_{n-1}\) and \(k<n\). The term \(l=0\), \(m=\mathbf e_j\) of \([\![R_k]\!]\) shows \(\|\eta_j^{(k)}\|_k^s\le r_k\), so

\[ \sup|\eta_j^{(k)}|\le r_k^{10}\le2^{-4m_k},\qquad\sum_i\sup|\partial_{v_i}\eta_j^{(k)}|\le2^{m_k}r_k^{10}\le2^{-3m_k}, \tag{2.12}\]

and with (H1) \(\sum_i\sup_{B_n}|\partial_{v_i}(\omega_j^{(n)}-v_j)|\le\frac14+\sum_k2^{-3m_k}\le\frac12\). So (2.7), (2.8) hold for \(\omega^{(n)}\).

*Decision and transformation.* Let \(B_n\subset\mathbf G_n\), and let \(B_{n+1}\subset B_n\) be a box of generation \(n+1\) with centre \(v^{(n+1)}\). Let \(\mathcal B\) be the set of all \(l\ne0\) with \(|l|>K_{n+1}\) or \(|l\cdot\omega^{(n)}(v^{(n+1)})|<\chi_{n+1}\). Decompose \(R_n=Z+X+Y\): \(Z\) consists of the monomials with \(l=0\), \(X\) of those with \(l\in\mathcal B\), \(Y\) of the others; \(Z,X,Y\) are real, because \(\mathcal B=-\mathcal B\). Let

\[ F_n=\sum_{l,m}\frac{Y_{l,m}}{\mathrm il\cdot\omega^{(n)}(v)}e^{\mathrm il\cdot\theta}y^m,\qquad\Phi_n=\varphi^1_{F_n}=\mathrm{id}+(a^{(n)},b^{(n)}),\qquad\Phi_n^{-1}=\varphi^{-1}_{F_n}=\mathrm{id}+(\tilde a^{(n)},\tilde b^{(n)}). \]

By (2.7), (2.4) and \(\chi_{n+1}^{-s}=2^{0.099m_{n+1}}\le2^{0.12375m_n+0.1}\)

\[ [\![F_n]\!]_{n+1,\sigma_n}\le3^s\chi_{n+1}^{-s}r_n\le2^{-0.27m_n}\le c_2\delta_n^2 , \]

so (2.5) can be applied with \(\delta=\delta_n\), \(\sigma=\sigma_n-3\delta_n\); for \(t=1\) and \(t=-1\) it gives

\[ |(a^{(n)},b^{(n)})|_{n+1,\sigma_n-2\delta_n},\ |(\tilde a^{(n)},\tilde b^{(n)})|_{n+1,\sigma_n-2\delta_n}\le\tfrac8{\delta_n}2^{-0.27m_n}\le f_n:=2^{-0.265m_n}. \]

As \(\{N_n,F_n\}=-\sum_j\omega_j^{(n)}\partial_{\theta_j}F_n=-Y\), we have \(N_n\circ\Phi_n=N_n-\int_0^1Y\circ\varphi^t_{F_n}dt\) and

\[ H_n\circ\Phi_n=N_n+Z+X+Q_n+E,\qquad E=\bigl[(R_n+Q_n)\circ\Phi_n-(R_n+Q_n)\bigr]-\int_0^1(Y\circ\varphi_{F_n}^t-Y)\,dt, \]

and by (2.5)

\[ [\![E]\!]_{n+1,\sigma_n-3\delta_n}\le C\delta_n^{-3}\chi_{n+1}^{-s}r_n(2r_n+q_n)\le2^{-0.27m_n}r_n. \]

*The new centre.* For \(v\in B_{n+1}\) we define \(\mathsf x_{n+1}(v)\) and \(c^{(n)}(v)\in\mathbb R^\Lambda\) by

\[ \bigl(\mathsf x_{n+1}(v),c^{(n)}(v)\bigr)=\Phi_n^{-1}(\mathsf x_n(v),0),\qquad\text{i.e.}\quad\mathsf x_{n+1}=\mathsf x_n+\tilde a^{(n)}(\mathsf x_n,0),\quad c^{(n)}=\tilde b^{(n)}(\mathsf x_n,0) \tag{2.13}\]

(all functions at the parameter \(v\)). As \(F_n\) is real, \(\Phi_n^{\pm1}\) map real points to real points (Lemma 4.2 of [B]); so \(\mathsf x_{n+1}\) and \(c^{(n)}\) are real, and \(\Phi_n(\mathsf x_{n+1},c^{(n)})=(\mathsf x_n,0)\). *We claim that*

\[ \|c_j^{(n)}\|_{n+1}\le\varkappa_n,\qquad\|\mathsf x_{n+1,j}-\mathsf x_{n,j}\|_{n+1}\le\varkappa_n\qquad(j\in\Lambda). \tag{2.14}\]

Since \(2^{m_n-m_{n+1}}g_{n,j}=\max(2^{m_n-m_{n+1}},2^{-m_{n+1}}/\tau_j)\le g_{n+1,j}\), (2.10) gives for \(l\in\mathbb Z^\Lambda\)

\[ \|e^{\mathrm il\cdot\mathsf x_n}\|_{n+1}\le1+2^{-m_{n+1}}\sum_i\sup_{B_{n+1}}|\partial_{v_i}(l\cdot\mathsf x_n)|\le1+\tfrac18|l|\,g_{n+1}(l)\le g_{n+1}(l)e^{|l|/8}. \]

(\(g_{n+1}(0)=1\).) As \(c_j^{(n)}=\sum_l\tilde b^{(n)}_{j;l,0}e^{\mathrm il\cdot\mathsf x_n}\) and \(g_{n+1}(l)^s\le\mathbf g_{n+1}(l)\), it follows that

\[ \|c_j^{(n)}\|_{n+1}\le\sum_l\|\tilde b_{j;l,0}^{(n)}\|_{n+1}\,g_{n+1}(l)e^{|l|/8}\le\Bigl(\sum_l\mathbf g_{n+1}(l)\|\tilde b_{j;l,0}^{(n)}\|^s_{n+1}e^{s|l|/8}\Bigr)^{1/s}\le f_n^{1/s}=\varkappa_n, \]

and the same estimate holds for \(\tilde a^{(n)}(\mathsf x_n,0)\). This proves (2.14); in particular \(\mathsf x_{n+1}\) and \(c^{(n)}\) are \(C^1\) functions on \(B_{n+1}\). (2.10) for \(n+1\) follows from (2.10) for \(n\), (2.14) and \(2^{m_n-m_{n+1}}g_{n,j}\le g_{n+1,j}\); note that \(\sum_k\varkappa_k\le\frac1{16}\).

*Shift and rescaling.* Let

\[ \mathcal D_n(\theta,y)=(\theta,c^{(n)}(v)+\rho_ny). \]

If \((\theta(t),c^{(n)}+\rho_ny(t))\) solves the equations (2.1) of a Hamiltonian \(H\) at the parameter \(v\), then \((\theta(t),y(t))\) solves those of \(\rho_n^{-1}H\circ\mathcal D_n\), and conversely. We define \(H_{n+1}\) on \(B_{n+1}\) as \(\rho_n^{-1}H_n\circ\Phi_n\circ\mathcal D_n\) without the constant term (a function of \(v\) only). The linear function \(N_n+Z=\sum_j(\omega_j^{(n)}+\eta_j^{(n)})I_jy_j\) is reproduced up to a constant term; this is \(N_{n+1}\), in accordance with (2.11). \(R_{n+1}\) and \(Q_{n+1}\) are the parts of degree \(\le1\) (without the constant term) and \(\ge2\) of \(\mathcal S(X+Q_n+E)\), \(\mathcal S\) as in Lemma 2.1, for the box \(B_{n+1}\), with \(\rho=\rho_n\), \(\varkappa=\varkappa_n\), \(c=c^{(n)}\). (\(\varkappa_n\le\rho_n\), since \(\rho_n\ge2^{-1.25m_n-5}\), and \(\rho_n^s\le2^{-m_0/8}\le\frac14\).) We have \(\varkappa_n^s=2^{-0.265m_n}\) and \(\rho_n^{-s}\varkappa_n^{2s}\le2^{0.125m_n+0.5-0.53m_n}\le2^{-0.25m_n}\). As \(\sigma_{n+1}\le\sigma_n-3\delta_n\), Lemma 2.1 and the estimate of \(E\) give

\[ \begin{aligned} r_{n+1}&\le2\rho_n^{-s}\bigl([\![X]\!]_{n+1,\sigma_{n+1}}+2^{-0.27m_n}r_n\bigr)+3\cdot2^{-0.25m_n}\bigl(q_n+2^{-0.27m_n}r_n\bigr),\\ q_{n+1}&\le4\rho_n^s\bigl(q_n+2^{-0.27m_n}r_n\bigr). \end{aligned}\tag{2.15}\]

The second line gives \(q_{n+1}\le8\cdot2^{-0.4m_n-0.5(m_{n+1}-m_n)}=8\cdot2^{-0.1(m_{n+1}-m_n)}2^{-0.4m_{n+1}}\le2^{-0.4m_{n+1}}\). So only the condition on \(r_n\) in the definition of \(\mathbf G_n\) can be violated.

### 2.5 The measure of the good set

Let \(X=X_1+X_2\), \(X_2\) the part with \(|l|>K_{n+1}\). Then \([\![X_2]\!]_{n+1,\sigma_{n+1}}\le e^{-s\delta_nK_{n+1}}r_n\le2^{-0.27m_n}r_n\) for \(m_0\) large. To \(X_1\) belong the \(l\) with \(0<|l|\le K_{n+1}\) and \(|l\cdot\omega^{(n)}(v^{(n+1)})|<\chi_{n+1}\); for them \(|l\cdot\omega^{(n)}|<2\chi_{n+1}\) on \(B_{n+1}\) by (2.7).

\(r_n,q_n\) and the set \(\mathbf G_n\) are \(\mathfrak F_n\)-measurable. By (2.8), on \(\mathbf G_n\)

\[ \mathbb P\bigl(l\in\mathcal B(B_{n+1}(v))\mid\mathfrak F_n\bigr)\le8\cdot2^{m_n}\chi_{n+1}g_n(l)\qquad(0<|l|\le K_{n+1}). \]

Let \(x_l=\sup_k\sum_{m:(l,m)\ni k}I_k^{-s}W_k(l,m)\|(R_n)_{l,m}\|_n^se^{s\sigma_n|(l,m)|}\), so that \(r_n=\sum_l\mathbf g_n(l)x_l\). Since the supremum over \(k\) stands inside the sum over \(l\), we can take the conditional expectation term by term, and by (2.9)

\[ \mathbb E\bigl([\![X_1]\!]_{n+1,\sigma_{n+1}}\mid\mathfrak F_n\bigr)\le\sum_{l\ne0}\mathbf g_{n+1}(l)\min\{1,8\cdot2^{m_n}\chi_{n+1}g_n(l)\}x_l\le8\cdot2^{m_n}\chi_{n+1}r_n\le8\cdot2^{-0.2375m_n}r_n . \]

With (2.15), \(\rho_n^{-s}\le2^{0.125m_n+0.5}\) and \(r_n,q_n\le2^{-0.4m_n}\) on \(\mathbf G_n\) we obtain there, for \(m_0\) large,

\[ \mathbb E(r_{n+1}\mid\mathfrak F_n)\le2^{0.125m_n+1.5}\bigl(8\cdot2^{-0.2375m_n}+2\cdot2^{-0.27m_n}\bigr)r_n+6\cdot2^{-0.65m_n}\le2^{-0.11m_n}r_n+2^{-0.64m_n}. \]

Let \(\epsilon_n=\mathbb E(r_n\mathbf 1_{\mathbf G_{n-1}})\). We claim \(\epsilon_n\le2^{-0.43m_n-0.07m_0}\). This is (H2) for \(n=0\). If it holds for \(n\), then, by \(0.43m_{n+1}\le0.5375m_n+0.43\),

\[ \epsilon_{n+1}\le2^{-0.54m_n-0.07m_0}+2^{-0.64m_n}\le2^{-0.43m_{n+1}-0.07m_0}\bigl(2^{0.43-0.0025m_n}+2^{0.43-0.1025m_n+0.07m_0}\bigr)\le2^{-0.43m_{n+1}-0.07m_0} \]

for \(m_0\) large. By Markov's inequality \(\mathbb P(\mathbf G_{n-1}\setminus\mathbf G_n)\le2^{0.4m_n}\epsilon_n\le2^{-0.03m_n-0.07m_0}\) for \(n\ge1\). Let \(\mathbf G\) be the intersection of all \(\mathbf G_n\) without the points \(v\) on the boundaries of boxes. Summing over \(n\ge1\) we get \(\mathbb P(\mathbf G)\ge1-2^{-0.07m_0}\).

### 2.6 The tori

Let \(v\in\mathbf G\). We insert the value \(v\), and use the boxes \(B_n(v)\). As \(|\cdot|^\circ_\sigma\le|\cdot|_{n+1,\sigma}\),

\[ |(a^{(n)},b^{(n)})|^\circ_{\sigma_n-2\delta_n}\le f_n. \tag{2.16}\]

Let \(\Psi_0=\mathrm{id}\), \(\Psi_{n+1}=\Psi_n\circ\Phi_n\circ\mathcal D_n\), \(z_n=\sum_{i<n}P_ic^{(i)}(v)\). Since \(\varkappa_n+\rho_ne^\sigma\le e^\sigma\) for \(\sigma\ge0\), we have \(\mathcal D_n(D_{\sigma_{n+1}})\subset D_{\sigma_{n+1}}\), and by (2.5) \(\Phi_n(D_{\sigma_{n+1}})\subset D_{\sigma_n}\). So \(\Psi_n\) is defined on \(D_{\sigma_n}\) and maps solutions of the equations of \(H_n\) to solutions of the equations of \(H_0\). We have \(\Psi_n(\theta,y)=(\theta+A^{(n)},z_n+P_ny+B^{(n)})\) with \(A^{(0)}=B^{(0)}=0\) and

\[ A^{(n+1)}=(a^{(n)}+A^{(n)}\circ\Phi_n)\circ\mathcal D_n,\qquad B^{(n+1)}=(P_nb^{(n)}+B^{(n)}\circ\Phi_n)\circ\mathcal D_n. \]

*The given point.* We have

\[ \Psi_n(\mathsf x_n(v),0)=(\theta^*(v),0)\qquad(n\ge0). \tag{2.17}\]

For \(n=0\) this is the definition of \(\mathsf x_0\), and by (2.13) \(\Psi_{n+1}(\mathsf x_{n+1},0)=\Psi_n(\Phi_n(\mathsf x_{n+1},c^{(n)}))=\Psi_n(\mathsf x_n,0)\).

*Convergence.* By Lemma 2.1 the composition with \(\mathcal D_n\) does not increase \(|\cdot|^\circ_\sigma\), and by (2.6) \(|A^{(n)}\circ\Phi_n|^\circ_{\sigma_{n+1}}\le(1+Cf_n/\delta_n)|A^{(n)}|^\circ_{\sigma_n}\). As \(\prod_n(1+Cf_n/\delta_n)\le2\), we obtain

\[ |A^{(n)}|^\circ_{\sigma_n},\ |B^{(n)}|^\circ_{\sigma_n}\le2\sum_{i<n}f_i\le2^{-0.2m_0}. \tag{2.18}\]

By (2.14) \(z_n\) and \(\mathsf x_n(v)\) converge to limits \(z\) and \(\mathsf x^*\), and \(|z_j|,|\mathsf x_j^*-\theta_j^*(v)|\le\sum_n\varkappa_n\le2^{-2.6m_0}\). Let \(\mathbf K_n(\theta)=\Psi_n(\theta,0)\). The values at \(y=0\) satisfy

\[ A^{(n+1)}(\theta,0)-A^{(n)}(\theta,0)=a^{(n)}(\theta,c^{(n)})+\bigl[A^{(n)}\bigl(\theta+a^{(n)}(\theta,c^{(n)}),c^{(n)}+b^{(n)}(\theta,c^{(n)})\bigr)-A^{(n)}(\theta,0)\bigr], \]

and similarly for \(B\). The family \((a^{(n)}(\theta,c^{(n)}),c^{(n)}+b^{(n)}(\theta,c^{(n)}))\) has \(|\cdot|^\circ\le f_n+\varkappa_n^s=2f_n\); by (2.6) the differences have \(|\cdot|^\circ_{\sigma_{n+1}}\le Cf_n/\delta_n\), which is summable. Hence \(\mathbf K_n\to\mathbf K=(\theta+A(\theta),z+B(\theta))\) uniformly for \(|\mathrm{Im}\,\theta_j|\le\frac12\), and (c) follows from (2.18) and Fatou's lemma. (2.17) gives (b) in the limit.

*Dynamics.* By (2.12) \(\omega^{(n)}(v)\) converges to some \(\omega\), and \(|\omega_j-\omega_j^{(n)}(v)|\le\sum_{k\ge n}r_k^{10}\le2\cdot2^{-4m_n}\); for \(n=0\), by (H2), \(|\omega_j-\omega_j^{(0)}(v)|\le2^{-5m_0}+2\cdot2^{-4m_1}\le3\cdot2^{-5m_0}\), the first part of (d). For real \(\theta\) and \(|y|_\infty\le1\) we have at the parameter \(v\), since \(q\le e^{\sigma q}\) for \(\sigma\ge\frac12\) and \(q\ge1\),

\[ |I_j^{-1}\partial_{y_j}R_n|,\ |I_j^{-1}\partial_{\theta_j}R_n|\le r_n^{10},\qquad|I_j^{-1}\partial_{y_j}Q_n|\le q_n^{10}|y|_\infty,\quad|I_j^{-1}\partial_{\theta_j}Q_n|\le q_n^{10}|y|_\infty^2 . \]

Let \(\theta^0\in\mathbb T^\Lambda\), \(T>0\), and let \((\theta_n(t),y_n(t))\) be the solution of the equations of \(H_n\) with the initial value \((\theta^0,0)\). As long as \(|y_n|_\infty\le1\) we have \(|\dot y_n|_\infty\le r_n^{10}+|y_n|_\infty^2\) and \(|\dot\theta_n-\omega^{(n)}|_\infty\le r_n^{10}+|y_n|_\infty\). If \(u_n:=\max(r_n^{10},2^{-m_n})\) and \(n\) is so large that \(4T^2u_n<1\) and \(2Tu_n<1\), it follows that \(|y_n(t)|_\infty\le2Tu_n\) for \(|t|\le T\) (as long as this holds, \(|y_n(t)|_\infty\le T(u_n+4T^2u_n^2)<2Tu_n\) for \(t\neq0\)). So \(y_n(t)\to0\) and \(\theta_n(t)-\theta^0-t\omega\to0\) uniformly on \([-T,T]\). By (2.18) and Cauchy's estimate the maps \(\Psi_n\) are Lipschitz continuous on \(\{\theta\text{ real},|y|_\infty\le1\}\) with a constant independent of \(n\). Hence \(\Psi_n(\theta_n(t),y_n(t))\to\mathbf K(\theta^0+t\omega)\) uniformly on \([-T,T]\). The left hand sides are solutions of the equations of \(H_0\), so is the limit. This is (a).

*Divisors.* \(\omega\) is a Borel function on \(\mathbf G\), as a limit of functions which are continuous in the interior of the boxes. Let \(l,n\) be as in (d). If \(v\in\mathbf G\) and \(|l\cdot\omega|\le2^{-2m_n}\), then \(|l\cdot\omega^{(n)}(v)|\le2^{-2m_n}+2|l|2^{-4m_n}\le2^{-2m_n}+2\cdot2^{-3m_n}\le2\cdot2^{-2m_n}\). As \(\mathbf G\subset\mathbf G_n\) and \(g_n(l)=1\), (2.8) on the boxes \(B_n\subset\mathbf G_n\) bounds the probability by \(4\cdot2^{m_n}\cdot2\cdot2^{-2m_n}\). This proves (d).

*Exactness.* Let \(\alpha_0=\sum_kI_ky_kd\theta_k\) and \(\beta_c=\sum_kI_kc_kd\theta_k\) for \(c\in\mathbb R^\Lambda\). The Lie derivative of \(\alpha_0\) along the vector field \(X_F\) of (2.1) is \(d(\alpha_0(X_F))-dF\); so \(\Phi_n^*\alpha_0=\alpha_0+dS\) with \(S\) periodic in \(\theta\). Also \(\Phi_n^*\beta_c=\beta_c+d\sum_kI_kc_ka_k^{(n)}\), \(\mathcal D_n^*\alpha_0=\rho_n\alpha_0+\beta_{c^{(n)}}\), \(\mathcal D_n^*\beta_c=\beta_c\). By induction \(\Psi_n^*\alpha_0=P_n\alpha_0+\beta_{z_n}+dS^{(n)}\) with \(S^{(n)}\) periodic in \(\theta\), because \(P_nc^{(n)}+z_n=z_{n+1}\). On \(\{y=0\}\) this gives \(\int_\gamma\mathbf K_n^*\alpha_0=\sum_kI_kz_{n,k}\int_\gamma d\theta_k\). The maps \(\mathbf K_n\) converge uniformly on a complex neighbourhood of \(\mathbb T^\Lambda\), hence together with their derivatives; (e) follows. Theorem 3 is proved. ∎

## 3. The lattice in a finite volume

### 3.1 The data

Let \(d,r,R,D\), \(\vartheta\in[\frac12,1)\), \(C_0\) be as in Theorem 1, \(\kappa=1-\vartheta\in(0,\frac12]\), \(P\in\mathcal P(d,r,R,D)\), and let \(z^0\in\mathbb C^J\) satisfy (1.2). \(C\) denotes constants which depend only on \(d,r,R,D,C_0,\vartheta\), and "\(\varepsilon\) small" means \(0<\varepsilon\le\varepsilon_0\) with \(\varepsilon_0\) depending only on these numbers. Let

\[ I_j=|z_j^0|^2,\qquad M_j=\max_{|i-j|\le2R}I_i,\qquad e_j=\sup_{i\in J}2^{-|i-j|}\,\frac{M_i^{r+1}}{I_i}\qquad(j\in J). \]

By (1.2)

\[ \frac{M_j^{r+1}}{I_j}\le e_j\le C,\qquad e_j\le2^{|i-j|}e_i,\qquad\sum_{j\in J}e_j^\vartheta\le\sum_{i\in J}\Bigl(\frac{M_i^{r+1}}{I_i}\Bigr)^\vartheta\sum_{j\in J}2^{-\vartheta|i-j|}\le C. \tag{3.1}\]

As \(I_j^r\le M_j^{r+1}/I_j\), also \(\sum_jI_j^{\vartheta r}\le C_0\), and \(I_j\to0\) for \(|j|\to\infty\). The numbers \(e_j\) measure the size of the coupling at the site \(j\) relative to the action \(I_j\). Their quotients for neighbouring sites are bounded; this is not assumed for the \(I_j\).

*Coordinates.* Let \(\Lambda=\Lambda_N=\{j\in J:|j|\le N\}\), \(P^{(N)}=\sum_{x:B(x,R)\subset\Lambda}P_x\), \(H^{(N)}=\sum_{j\in\Lambda}v_j|z_j|^2+\varepsilon P^{(N)}\) on \(\mathbb C^\Lambda\), \(\varrho=e^{-3}\), and

\[ z_j=\bigl(I_j(1+\varrho y_j)\bigr)^{1/2}e^{-\mathrm i\theta_j}\qquad(j\in\Lambda). \tag{3.2}\]

As in [A], Section 5.1, the equations \(\mathrm i\dot z_j=\partial H^{(N)}/\partial\bar z_j\) are, as long as \(|y_j|<e^3\), the equations (2.1) of

\[ H_*=N_0+P_*,\qquad N_0=\sum_{j\in\Lambda}v_jI_jy_j,\qquad P_*=\frac\varepsilon\varrho P^{(N)}. \]

Let \(z_j^0=I_j^{1/2}e^{-\mathrm i\theta_j^0}\). *The given point \(z^0|_\Lambda\) has the coordinates \((\theta^0,0)\).*

### 3.2 Functions of finite range

In this section we use, as in [A], series in \((\theta,y,\xi)\), where \(\xi\in[-1,1]^\Lambda\) are coordinates in a box of parameters, see (3.5). For \(\lambda=(l,m,\alpha)\in\mathbb Z^\Lambda\times\mathbb N_0^\Lambda\times\mathbb N_0^\Lambda\) let \(e_\lambda=e^{\mathrm il\cdot\theta}y^m\xi^\alpha\), \(|\lambda|=|l|+|m|+|\alpha|\), \(\operatorname{supp}\lambda=\{j:(l_j,m_j,\alpha_j)\ne0\}\), and \(\lambda\ni k\) means \(k\in\operatorname{supp}\lambda\). For \(L\in\mathbb N\) let \(\mathcal F_L\) be the set of the series \(F=\sum_\lambda F_\lambda e_\lambda\) such that \(|l|\le L\) and \(\operatorname{diam}\operatorname{supp}\lambda\le L\) if \(F_\lambda\ne0\). For \(a,\gamma\ge0\), \(0\le\sigma\le2\) let

\[ N_{k,\sigma}(F)=I_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|},\qquad|||F|||_{a,\gamma,\sigma}=\sup_{k\in\Lambda}\,(\varepsilon^ae_k^\gamma)^{-s}N_{k,\sigma}(F). \]

If \(a'\le a\), \(\gamma'\le\gamma\), then \(|||F|||_{a',\gamma',\sigma}\le C(\gamma)|||F|||_{a,\gamma,\sigma}\), because \(\varepsilon\le1\) and \(e_k\le C\).

**Lemma 3.1.** *(a) \(P_*\in\mathcal F_{L_1}\) with \(L_1=\max(2R,D)\), \(P_*\) does not depend on \(\xi\), and \(|||P_*|||_{1,1,2}\le C\).*

*(b) If \(F\in\mathcal F_L\), \(G\in\mathcal F_{L'}\), \(0<\delta\le1\), \(\delta\le\sigma\le2\), then \(\{F,G\}\in\mathcal F_{L+L'}\) and \(|||\{F,G\}|||_{a+a',\gamma+\gamma',\sigma-\delta}\le C'\delta^{-2}|||F|||_{a,\gamma,\sigma}|||G|||_{a',\gamma',\sigma}\), where \(C'\) depends only on \(d,L,L',\gamma,\gamma'\).*

*Proof.* (a) Let \(k\in\Lambda\). Only the \(P_x\) with \(|x-k|\le R\) contribute to \(N_{k,2}(P_*)\), and they contain only the variables \(z_j\) with \(|j-k|\le2R\). A monomial \(z^a\bar z^b\) of \(P_x\) becomes, with \(q=a+b\), \(2r+2\le|q|\le D\), the function \(\prod_jI_j^{q_j/2}\cdot e^{-\mathrm i(a-b)\cdot\theta}\prod_j(1+\varrho y_j)^{q_j/2}\). Since \(M_k\le1\), the first factor is at most \(M_k^{|q|/2}\le M_k^{r+1}\le I_ke_k\). In \((1+\varrho y_j)^{q_j/2}=\sum_m\binom{q_j/2}m\varrho^my_j^m\) the binomial coefficients are bounded, and \(\sum_m(\varrho e^2)^{sm}<\infty\). The number of the monomials and of the \(x\) is bounded. So \(N_{k,2}(P_*)\le C(\varepsilon e_k)^s\).

(b) We have \(\{F,G\}=\sum_kI_k^{-1}\sum_{\lambda\ni k,\,\mu\ni k}\mathrm i(l_km_k'-m_kl_k')F_\lambda G_\mu\,y_k^{-1}e_{\lambda+\mu}\) with \(\lambda=(l,m,\alpha)\), \(\mu=(l',m',\alpha')\) (only terms with \(m_k+m_k'\ge1\) occur). The support of such a monomial is contained in \(\operatorname{supp}\lambda\cup\operatorname{supp}\mu\), and both sets contain \(k\); so its diameter is at most \(L+L'\). If it contains \(i\), then \(i\in\operatorname{supp}\lambda\), and then \(|i-k|\le L\), or \(i\in\operatorname{supp}\mu\), and then \(|i-k|\le L'\). As \(|l_km_k'-m_kl_k'|\le|\lambda||\mu|\) and \(n\le\frac4\delta e^{s\delta n}\) for \(n\in\mathbb N\),

\[ N_{i,\sigma-\delta}(\{F,G\})\le\Bigl(\frac4\delta\Bigr)^2\Bigl[N_{i,\sigma}(F)\sum_{k:|k-i|\le L}N_{k,\sigma}(G)+N_{i,\sigma}(G)\sum_{k:|k-i|\le L'}N_{k,\sigma}(F)\Bigr]. \]

Now use \(e_k\le2^{|k-i|}e_i\). ∎

### 3.3 Boxes and the first exclusion of parameters

Let

\[ K=\lceil40/\kappa\rceil\ge80,\quad L=KL_1,\qquad m_0=\Bigl\lfloor\tfrac15\log_2\tfrac1\varepsilon\Bigr\rfloor,\ \text{ so }\ \varepsilon^{1/5}\le2^{-m_0}\le2\varepsilon^{1/5},\qquad\nu_j=\varepsilon^{1/10}e_j^\vartheta\quad(j\in J). \]

Let \(\beta_1\in(0,1)\) be such that \(L\beta_1\le1\) and \(L\beta_1^se^{2s}\le\frac12\), and let \(\tau_j\) be the largest number in \(\{2^{-1},2^{-2},\dots\}\) with \(\tau_j\le\min(2^{-m_0},\beta_1\nu_j)\). Then \(\tau_j>\frac12\min(2^{-m_0},\beta_1\nu_j)\), and with (3.1)

\[ g_{0,j}:=\frac{2^{-m_0}}{\tau_j}\ge1,\qquad g_{0,j}\le C\max(1,\varepsilon^{1/10}e_j^{-\vartheta})\le Ce_j^{-\vartheta},\qquad\frac{g_{0,i}}{g_{0,j}}=\frac{\tau_j}{\tau_i}\le2^{|i-j|+1}. \tag{3.3}\]

Divide \([0,1]\), for \(j\in\Lambda\), into intervals of length \(2\tau_j\). The products of these intervals are boxes \(B_0\subset[0,1]^\Lambda\). For \(l\ne0\) let \(\nu(l)=\max_{j\in\operatorname{supp}l}\nu_j\), and let \(\mathcal G_N^1\) be the union of the boxes \(B_0\) for whose centre \(v^0\)

\[ |l\cdot v^0|\ge\nu(l)\qquad\text{for all }l\in\mathbb Z^\Lambda\setminus\{0\}\text{ with }|l|\le L,\ \operatorname{diam}\operatorname{supp}l\le L. \tag{3.4}\]

*We have \(\mathbb P([0,1]^\Lambda\setminus\mathcal G_N^1)\le C\varepsilon^{1/10}\).* Indeed, if (3.4) fails for the box of \(v\) and for \(l\), then \(|l\cdot v|\le\nu(l)+|l|\max_{\operatorname{supp}l}\tau_j\le2\nu(l)\). For given \(l\) this has probability at most \(4\nu(l)\) (fix all \(v_j\) but one \(v_k\) with \(l_k\ne0\)). The number of the \(l\) for which the maximum \(\nu(l)\) is attained at a given \(j\) is at most \(C\). So the probability is at most \(C\sum_j\nu_j\le C\varepsilon^{1/10}\).

On a box \(B_0\subset\mathcal G^1_N\) with centre \(v^0\) we write

\[ v_j=v_j^0+\tau_j\xi_j,\qquad\xi\in[-1,1]^\Lambda. \tag{3.5}\]

**Lemma 3.2.** *Let \(B_0\subset\mathcal G^1_N\), and let \(Y\in\mathcal F_L\) contain only monomials with \(l\ne0\), \(|||Y|||_{a,\gamma,\sigma}<\infty\), \(a\ge\frac1{10}\), \(\gamma\ge\vartheta\), \(\sigma\le2\). Then \(F=\sum_\lambda Y_\lambda e_\lambda/(\mathrm il\cdot v)\), with (3.5), belongs to \(\mathcal F_L\), \(\sum_jv_j\partial_{\theta_j}F=Y\), and \(|||F|||_{a-0.1,\gamma-\vartheta,\sigma}\le C|||Y|||_{a,\gamma,\sigma}\).*

*Proof.* \(l\cdot v=l\cdot v^0(1+X)\) with \(X=\sum_jl_j\tau_j\xi_j/(l\cdot v^0)\). For \(j\in\operatorname{supp}l\) \(\tau_j\le\beta_1\nu_j\le\beta_1|l\cdot v^0|\), so the sum of the \(s\)-th powers of the coefficients of \(X\), weighted with \(e^{s\sigma}\), is at most \(\sum_j|l_j|^s\beta_1^se^{2s}\le\frac12\). Expanding \(1/(1+X)\) we see that \(e_\lambda/(l\cdot v)\) is a series of monomials with the same \(l\), \(m\) and the same support as \(\lambda\), whose coefficients have the weighted \(\ell^s\)-sum at most \(2|l\cdot v^0|^{-s}e^{s\sigma|\lambda|}\). If \(k\in\operatorname{supp}\lambda\) and \(j\in\operatorname{supp}l\), then \(|j-k|\le L\) and \(|l\cdot v^0|^{-1}\le\nu_j^{-1}\le C\nu_k^{-1}=C\varepsilon^{-1/10}e_k^{-\vartheta}\). ∎

### 3.4 The normal form of finite order

Let \(\mathrm{ad}_FG=\{G,F\}\). Wherever the flow is defined for \(0\le t\le1\), Taylor's formula in \(t\) gives

\[ G\circ\varphi_F^1=\sum_{n=0}^K\frac1{n!}\mathrm{ad}_F^nG+\int_0^1\frac{(1-t)^K}{K!}\,(\mathrm{ad}_F^{K+1}G)\circ\varphi_F^t\,dt. \tag{3.6}\]

**Lemma 3.3.** *Let \(B_0\subset\mathcal G^1_N\). There are \(L'\) (depending only on \(K,L_1\)) and real \(F,Z^{(1)},Z',T',T''\in\mathcal F_{L'}\) such that \(Z^{(1)}\) and \(Z'\) contain only monomials with \(l=0\), \(Z^{(1)}\) does not depend on \(\xi\),*

\[ |||F|||_{0.9,\kappa,3/2}\le C,\quad|||Z^{(1)}|||_{1,1,3/2}\le C,\quad|||Z'|||_{1.9,1+\kappa,3/2}\le C,\quad|||T'|||_{1+0.9K,1+K\kappa,3/2},\ |||T''|||_{1+0.9K,1+K\kappa,3/2}\le C, \]

*and, wherever \(\varphi_F^t\), \(0\le t\le1\), is defined, with \(Z=Z^{(1)}+Z'\),*

\[ H_*\circ\varphi_F^1=N_0+Z+T'+\int_0^1\frac{(1-t)^K}{K!}\,T''\circ\varphi_F^t\,dt. \]

*Proof.* This is the proof of Lemma 9 of [A] with two exponents in place of one. For \(p=1,\dots,K\) we define recursively

\[ Y^{(p)}=\sum_{n\ge2}\frac1{n!}\sum_{p_1+\dots+p_n=p}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}N_0+\sum_{n\ge0}\frac1{n!}\sum_{p_1+\dots+p_n=p-1}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}P_*, \]

\(p_i\ge1\) (finite sums in which only \(F^{(p')}\) with \(p'<p\) occur; \(Y^{(1)}=P_*\)); \(Z^{(p)}\) is the part of \(Y^{(p)}\) with \(l=0\), and \(F^{(p)}\) is the solution of \(\sum_jv_j\partial_{\theta_j}F^{(p)}=Y^{(p)}-Z^{(p)}\) given by Lemma 3.2. Then \(\mathrm{ad}_{F^{(p)}}N_0=\{N_0,F^{(p)}\}=-\sum_jv_j\partial_{\theta_j}F^{(p)}=Z^{(p)}-Y^{(p)}\).

*Claim: \(Y^{(p)},Z^{(p)},F^{(p)}\in\mathcal F_{pL_1}\), \(|||Y^{(p)}|||_{1+0.9(p-1),\,1+(p-1)\kappa,\,\sigma}\le C\) and \(|||F^{(p)}|||_{0.9p,\,p\kappa,\,\sigma}\le C\) for some \(\sigma=\sigma^{(p)}\in[\frac74,2]\).* For \(p=1\) this is Lemma 3.1(a) and Lemma 3.2 (\(1-0.1=0.9\), \(1-\vartheta=\kappa\)). Let \(p\ge2\), and let the claim be true for smaller indices. In the first sum the innermost term is \(\mathrm{ad}_{F^{(p_n)}}N_0=Z^{(p_n)}-Y^{(p_n)}\) with the exponents \((1+0.9(p_n-1),1+(p_n-1)\kappa)\) and the range \(p_nL_1\). By Lemma 3.1(b) every further operator \(\mathrm{ad}_{F^{(p_i)}}\) adds \((0.9p_i,p_i\kappa)\) to the exponents and \(p_iL_1\) to the range. So the terms of the first sum have the exponents \((1+0.9(p-1),1+(p-1)\kappa)\) and the range \(pL_1\). In the second sum we start with \(P_*\), the exponents \((1,1)\) and the range \(L_1\), and obtain the same result. The number of brackets is bounded in terms of \(K\), so the losses in \(\sigma\) can be fixed in advance such that all \(\sigma^{(p)}\ge\frac74\). Lemma 3.2 (note \(pL_1\le L\)) gives \(F^{(p)}\) with the exponents \((1+0.9(p-1)-0.1,1+(p-1)\kappa-\vartheta)=(0.9p,p\kappa)\).

Let \(F=\sum_{p\le K}F^{(p)}\), \(Z'=\sum_{2\le p\le K}Z^{(p)}\); the estimates for \(F,Z^{(1)},Z'\) follow, and \(Z^{(1)}\), a part of \(P_*\), does not depend on \(\xi\). Apply (3.6) to \(G=N_0+P_*=H_*\), and put \(T''=\mathrm{ad}_F^{K+1}(N_0+P_*)\). In the finite sum insert \(F=\sum F^{(p)}\), and call \(p_1+\dots+p_n\), respectively \(p_1+\dots+p_n+1\), the order of \(\frac1{n!}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}N_0\), respectively of the same expression with \(P_*\). The term of order \(0\) is \(N_0\). For \(1\le p\le K\) all terms of order \(p\) occur (they have \(n\le p\)), and their sum is \(Y^{(p)}+\mathrm{ad}_{F^{(p)}}N_0=Z^{(p)}\). Let \(T'\) be the sum of the remaining terms, which have orders \(p>K\); there are finitely many, and by the computation above a term of order \(p\) has the exponents \((1+0.9(p-1),1+(p-1)\kappa)\). In \(T''\) all orders are \(\ge K+1\). This gives the bounds for \(T',T''\). Everything is real, since \(N_0\), \(P_*\) are real and the solution in Lemma 3.2 is real for real \(Y\). ∎

### 3.5 Weights

Let \(W\) be the weight generated by \(p_j=I_j^{-s}\) and \(q_j=g_{0,j}^2\) in the sense of [A], Section 2.2, i.e. for sets \(A\subset\Lambda\)

\[ W(A)=\max_{j\in A}I_j^{-s}\cdot\max_{j\in A}g_{0,j}^2\ (A\ne\emptyset),\qquad W_k(A)=\max_{j\in A\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^s\cdot\max_{j\in A\cup\{k\}}\frac{g_{0,j}^2}{g_{0,k}^2}\ \ge1, \]

\(W(\lambda)=W(\operatorname{supp}\lambda)\), \(W_k(\lambda)=W_k(\operatorname{supp}\lambda)\). The smaller weights which were called \(W_k\) in Section 2.1 are denoted by \(W_k^\flat(A)=\max_{j\in A\cup\{k\}}(I_k/I_j)^{s/2}\) from now on; they are generated by \(p_j=I_j^{-s/2}\), \(q_j=1\). We use the quasi-norms of [A], Section 2.3,

\[ [G]_{W,\sigma}=\sum_{\lambda\ne0}|G_\lambda|^sW(\lambda)e^{s\sigma|\lambda|},\quad\langle G\rangle_{W,k,\sigma}=I_k^{-s}\sum_{\lambda\ni k}|G_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|},\quad|f|_{W,k,\sigma}=\sum_\lambda|f_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|}, \]

and the following two lemmas, which are proved there. \(c_1\in(0,1)\) and \(C\) are absolute constants.

* *([A], Lemma 1.)* Let \(0<\delta\le1\), \(\sigma\ge0\), let \(T(\theta,y,\xi)=(\theta+a,y+b,\xi)\) with \(|a_k|_{W,k,\sigma},|b_k|_{W,k,\sigma}\le u_k\le c_1\delta\) for all \(k\). Then for all \(\mu\) and \(j\)

\[ [e_\mu\circ T]_{W,\sigma}\le W(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (\mu\ne0),\qquad|e_\mu\circ T|_{W,j,\sigma}\le W_j(\mu)e^{s(\sigma+\delta/4)|\mu|}, \tag{3.7}\]
\[ |e_\mu\circ T-e_\mu|_{W,j,\sigma}\le\frac C\delta\Bigl(\sum_{k\in\operatorname{supp}\mu}u_k\Bigr)W_j(\mu)e^{s(\sigma+\delta/2)|\mu|}. \tag{3.8}\]

* *([A], Lemma 2.)* If \(0<\delta\le1\) and \(\sup_k\langle F\rangle_{W,k,\sigma+\delta}\le c_1\delta^2\), then for \(|t|\le1\) the flow \(\varphi_F^t=(\theta+a(t),y+b(t),\xi)\) is defined on \(D_\sigma\), with values in \(D_{\sigma+\delta}\), and

\[ |a_k|_{W,k,\sigma},|b_k|_{W,k,\sigma}\le C\delta^{-1}\langle F\rangle_{W,k,\sigma+\delta},\qquad[G\circ\varphi_F^t]_{W,\sigma}\le[G]_{W,\sigma+\delta}. \tag{3.9}\]

(The quasi-norms of functions which depend on \(t\) contain the sum over the powers of \(t\); so they are not increased by the integral over \(t\) in Lemma 3.3.) \(D_\sigma\) is here the set of the \((\theta,y,\xi)\) with \(|\mathrm{Im}\,\theta_j|\le\sigma\), \(|y_j|,|\xi_j|\le e^\sigma\). These lemmas hold for all weights which are generated by two positive functions on \(\Lambda\).

*For \(U\in\mathcal F_{L'}\), \(a,\gamma\ge0\), \(\sigma\le2\) we have, with constants which depend also on \(L',\gamma\),*

\[ \langle U\rangle_{W,k,\sigma}\le C(\varepsilon^ae_k^\gamma)^s|||U|||_{a,\gamma,\sigma},\qquad[U]_{W,\sigma}\le C\,|||U|||_{a,\gamma,\sigma}\sum_{k\in\Lambda}g_{0,k}^2(\varepsilon^ae_k^\gamma)^s . \tag{3.10}\]

Indeed, if \(U_\lambda\ne0\) and \(\lambda\ni k\), then \(\max_{\operatorname{supp}\lambda}g_{0,j}^2\le Cg_{0,k}^2\) by (3.3), and \(I_k^{-s}\max_{\operatorname{supp}\lambda}(I_k/I_j)^s=\max_{\operatorname{supp}\lambda}I_j^{-s}\le\sum_{j\in\operatorname{supp}\lambda}I_j^{-s}\). So the first quantity is at most \(C\sum_{|j-k|\le L'}N_{j,\sigma}(U)\), and \(e_j\le2^{L'}e_k\). For the second one use \(W(\lambda)\le C\sum_{k\in\operatorname{supp}\lambda}I_k^{-s}g_{0,k}^2\).

*From series in \(\xi\) to functions of \(v\).* Let \(f=\sum_\alpha f_\alpha\xi^\alpha\) and let \(\xi\) be given by (3.5). Then \(\partial_{v_i}=\tau_i^{-1}\partial_{\xi_i}=2^{m_0}g_{0,i}\partial_{\xi_i}\). With \(g_0(\alpha)=\max_{\operatorname{supp}\alpha}g_{0,i}\), \(g_0(0)=1\), it follows that

\[ \|f\|_0\le\sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha),\qquad\sum_i\sup_{B_0}|\partial_{v_i}f|\le2^{m_0}\sum_\alpha|f_\alpha||\alpha|g_0(\alpha). \tag{3.11}\]

We have \(g_0(\alpha)\le g_{0,k}W_k(\alpha)^{1/2}\) for every \(k\). Hence, by \(n\le1+n\le4e^{n/4}\) and \(\sum x_\alpha\le(\sum x_\alpha^s)^{1/s}\),

\[ \sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha)\le Cg_{0,k}\bigl(|f|_{W,k,\frac14}\bigr)^{1/s}\qquad(k\in\Lambda). \tag{3.12}\]

### 3.6 Application of Theorem 3

Let \(B_0\subset\mathcal G_N^1\), and let \(F,Z=Z^{(1)}+Z',T',T''\) be as in Lemma 3.3. By (3.10) \(\langle F\rangle_{W,k,3/2}\le C(\varepsilon^{0.9}e_k^\kappa)^s\le C\varepsilon^{0.09}\), so for small \(\varepsilon\) (3.9) can be applied with \(\sigma=\frac{11}8\), \(\delta=\frac18\). We write \(\varphi_F^{1}=(\theta+a,y+b,\xi)\), \(\varphi_F^{-1}=(\theta+\tilde a,y+\tilde b,\xi)\); then

\[ |a_k|_{W,k,\frac{11}8},\ |b_k|_{W,k,\frac{11}8},\ |\tilde a_k|_{W,k,\frac{11}8},\ |\tilde b_k|_{W,k,\frac{11}8}\le C(\varepsilon^{0.9}e_k^\kappa)^s . \tag{3.13}\]

*The given point.* \((\theta^0,0)\) are the coordinates of \(z^0|_\Lambda\). For \(\xi\in[-1,1]^\Lambda\) let

\[ (\theta^*(\xi),y^*(\xi))=\varphi_F^{-1}(\theta^0,0,\xi),\quad\text{i.e. }\ \theta^*=\theta^0+\tilde a(\theta^0,0,\xi),\ y^*=\tilde b(\theta^0,0,\xi),\qquad S(\theta,y,\xi)=(\theta,y+y^*(\xi),\xi). \]

As \(\theta^0\) is real, (3.13) shows

\[ |\theta_k^*-\theta_k^0|_{W,k,\frac{11}8},\ |y_k^*|_{W,k,\frac{11}8}\le C(\varepsilon^{0.9}e_k^\kappa)^s . \tag{3.14}\]

Let

\[ T=T'+\int_0^1\frac{(1-t)^K}{K!}T''\circ\varphi_F^tdt,\qquad H_0=H_*\circ\varphi_F^1\circ S=N_0\circ S+Z\circ S+T\circ S, \]

without the monomials in \(\xi\) only. By (3.7), (3.9), (3.10), \(g_{0,k}^2\le Ce_k^{-2\vartheta}\) and \(K\ge80\), \(K\kappa\ge40\)

\[ [T\circ S]_{W,\frac54}\le[T]_{W,\frac{11}8}\le[T']_{W,\frac32}+[T'']_{W,\frac32}\le C\sum_ke_k^{-2\vartheta}\bigl(\varepsilon^{1+0.9K}e_k^{1+K\kappa}\bigr)^s\le C\varepsilon^7\sum_ke_k^{\vartheta}\le C\varepsilon^7, \tag{3.15}\]

because \((1+K\kappa)s-2\vartheta\ge4.1-2\ge\vartheta\).

\(N_0\circ S\) is \(\sum_jv_jI_jy_j\) up to a function of \(\xi\). \(Z\circ S=Z(y+y^*(\xi),\xi)\) does not depend on \(\theta\); its part of degree one in \(y\) is \(\sum_j\hat\zeta_j(\xi)I_jy_j\) with \(\hat\zeta_j(\xi)=I_j^{-1}(\partial_{y_j}Z)(y^*(\xi),\xi)\). So \(H_0\) has the form required in Theorem 3, with

\[ \omega_j^{(0)}=v_j+\hat\zeta_j,\quad R_0=(T\circ S)_{\le1}\text{ (without monomials in }\xi\text{ only)},\quad Q_0=(Z\circ S)_{\ge2}+(T\circ S)_{\ge2}. \]

We put \(\mathsf e_j=I_j^{-1}(\partial_{y_j}Z^{(1)})(0)\) and \(\zeta_j=\hat\zeta_j-\mathsf e_j\), and we verify the hypotheses of Theorem 3 with \(p_j=1\) for all \(j\), if \(\varepsilon\) is small; in particular \(\varepsilon_0\) is chosen such that \(m_0\ge m_*\) with the constant of Theorem 3. \(\tau_j\le2^{-m_0}\) holds by definition, and the numbers \(g_{0,j}\) of (3.3) are those of Section 2.1.

*(H1).* Let \(f_j=I_j^{-1}\partial_{y_j}Z^{(1)}\), a function of \(y\) only. By (3.10) and Lemma 3.3 \(|f_j|_{W,j,\frac54}\le C\langle Z^{(1)}\rangle_{W,j,\frac32}\le C(\varepsilon e_j)^s\), and its monomials contain only variables with index at a distance \(\le L'\) from \(j\). For such indices \(k\) the right hand side of (3.14) is at most \(C(\varepsilon^{0.9}e_j^\kappa)^s\). So (3.8) (with \(T=S\), \(\delta=\frac14\), \(\sigma=1\), and then \(y=0\)) gives \(|f_j(y^*(\xi))-f_j(0)|_{W,j,1}\le C(\varepsilon^{0.9}e_j^\kappa)^s(\varepsilon e_j)^s\). Similarly, by (3.7), \(|I_j^{-1}(\partial_{y_j}Z')(y^*(\xi),\xi)|_{W,j,1}\le C\langle Z'\rangle_{W,j,\frac32}\le C(\varepsilon^{1.9}e_j^{1+\kappa})^s\). Together

\[ |\zeta_j|_{W,j,1}\le C(\varepsilon^{1.9}e_j^{1+\kappa})^s,\qquad|\hat\zeta_j(\xi)|\le C\varepsilon e_j\quad(\xi\in[-1,1]^\Lambda). \tag{3.16}\]

By (3.11), (3.12) and \(g_{0,j}\le Ce_j^{-\vartheta}\), \(2^{m_0}\le\varepsilon^{-1/5}\): \(\sum_i\sup|\partial_{v_i}\zeta_j|\le C2^{m_0}g_{0,j}\varepsilon^{1.9}e_j^{1+\kappa}\le C\varepsilon^{1.7}\le\frac14\).

*(H2), (H3).* Let \(G\) be a series in \((\theta,y,\xi)\). By (3.11) \(\|G_{l,m}\|_0^s\le C\sum_\alpha|G_{l,m,\alpha}|^sg_0(\alpha)^se^{s|\alpha|/4}\). For \(k\in\operatorname{supp}(l,m)\) we have \(I_k^{-s}W_k^\flat(l,m)\le\max_{\operatorname{supp}(l,m)}I_j^{-s}\), and \(g_0(l)g_0(\alpha)^s\le\max_{\operatorname{supp}\lambda}g_{0,j}^2\) for \(\lambda=(l,m,\alpha)\). Hence

\[ [\![G]\!]_{0,1}\le C[G]_{W,\frac54}. \]

With (3.15) this gives \([\![R_0]\!]_{0,1}\le C\varepsilon^7\le2^{-m_0/2}\), and the contribution of \(T\circ S\) to \([\![Q_0]\!]_{0,1}\) is at most \(C\varepsilon^7\). \((Z\circ S)_{\ge2}\) contains only monomials with \(l=0\). Let \(k\in\operatorname{supp}m\). Since \(S\) replaces \(y_j\) by \(y_j+y_j^*(\xi)\), the monomials \(y^m\xi^\alpha\) of \(Z\circ S\) come only from monomials \(e_\mu\) of \(Z\) with \(k\in\operatorname{supp}\mu\). As \(W_k^\flat(m)g_0(\alpha)^s\le g_{0,k}^sW_k(m,\alpha)\), (3.7) and (3.10) show

\[ [\![(Z\circ S)_{\ge2}]\!]_{0,1}\le C\sup_kg_{0,k}^s\langle Z\rangle_{W,k,\frac32}\le C\sup_k\bigl(g_{0,k}\varepsilon e_k\bigr)^s\le C\varepsilon^s\sup_ke_k^{\kappa s}\le C\varepsilon^{0.1} . \]

As \(2^{-0.4m_0}\ge\varepsilon^{0.08}\), (H3) holds.

*(H4).* \(\theta^*\) is given by a power series in \(\xi\) which converges absolutely for \(|\xi_j|\le e\), and \(\tau_j2^{m_0}=g_{0,j}^{-1}\). By (3.11), (3.12), (3.14) \(\tau_j\sum_i\sup|\partial_{v_i}\theta_j^*|\le g_{0,j}^{-1}\cdot Cg_{0,j}\varepsilon^{0.9}e_j^\kappa\le\frac1{16}\).

So for every box \(B_0\subset\mathcal G_N^1\) Theorem 3 provides a set \(\mathbf G(B_0)\) with \(\mathbb P(\mathbf G(B_0)\mid B_0)\ge1-2^{-0.07m_0}\ge1-2\varepsilon^{0.014}\). Let \(\mathcal G_N'\) be the union of these sets, and for \(v\in\mathcal G_N'\) let \(\omega^{(N)}(v)\), \(\mathbf K(\theta)=(\theta+A(\theta),z+B(\theta))\), \(\mathsf x^*\) be the objects of Theorem 3.

### 3.7 Non-resonance

This is as in [A], Section 5.6. For each \(l\in\mathbb Z^J_{\rm fin}\setminus\{0\}\) choose \(n_l\in\mathbb N_0\) such that

\[ |l|\le2^{m_{n_l}},\qquad2^{-m_{n_l}}\le\min_{\operatorname{supp}l}\tau_j,\qquad\sum_l8\cdot2^{-m_{n_l}}\le\varepsilon, \]

and put \(t_l=2^{-2m_{n_l}}>0\). These choices depend on \(z^0\), \(\varepsilon\) and the data, but not on \(N\) and \(v\). Let \(\mathcal G_N\) be the set of the \(v\in\mathcal G_N'\) with \(|l\cdot\omega^{(N)}(v)|>t_l\) for all \(l\ne0\) with \(\operatorname{supp}l\subset\Lambda_N\). By Theorem 3(d), Section 3.3 and the last estimate

\[ \mathbb P(\mathcal G_N)\ge1-C\varepsilon^{1/10}-2\varepsilon^{0.014}-\varepsilon\ge1-C\varepsilon^{1/100}. \tag{3.17}\]

### 3.8 The torus through the given point

Let \(v\in\mathcal G_N\); all functions are taken at this parameter value. \(\varphi_F^1\) and \(S\) preserve \(\sum_kI_kdy_k\wedge d\theta_k\). So by Theorem 3(a) \(t\mapsto\varphi_F^1\circ S\circ\mathbf K(\theta+t\omega^{(N)})\) is a solution of the equations of \(H_*\) for every \(\theta\), and by Theorem 3(b)

\[ \varphi_F^1\circ S\circ\mathbf K(\mathsf x^*)=\varphi_F^1(\theta^*,y^*)=(\theta^0,0). \tag{3.18}\]

For functions \(f\) of \(\theta\) let \(|f|^\flat_{k,\sigma}=\sum_lW_k^\flat(l)|f_l|^se^{s\sigma|l|}\). We have \(W_k^\flat\le W_k\), and for \(\xi\in[-1,1]^\Lambda\) the quasi-norms of the functions \(a_k(\cdot,\cdot,\xi)\), \(b_k(\cdot,\cdot,\xi)\) with the weight \(W^\flat\) are not larger than those in (3.13). By Theorem 3(c) (with \(p_j=1\)), (3.14) and \(2^{-0.2m_0}\le2\varepsilon^{0.04}\)

\[ |A_k|^\flat_{k,\frac12},\ |z_k+y_k^*+B_k|^\flat_{k,\frac12}\le2\varepsilon^{0.04}+2^{-0.26m_0}+C\varepsilon^{0.09}\le C\varepsilon^{0.04}. \]

By (3.13) and (3.7) for the weight \(W^\flat\) (with \(\sigma=\delta=\frac12\), the substitution \((\theta,y)\mapsto(\theta+A(\theta),y+z+y^*+B(\theta))\), and then \(y=0\)) we have \(\varphi_F^1\circ S\circ\mathbf K(\theta)=(\theta+\hat A(\theta),\hat B(\theta))\) with

\[ |\hat A_k|^\flat_{k,\frac12},\ |\hat B_k|^\flat_{k,\frac12}\le C\varepsilon^{0.04}. \]

In the original variables (3.2) the solutions are \(K^{(N)}(\theta+t\omega^{(N)})\) with

\[ K_k^{(N)}(\theta)=I_k^{1/2}(1+\varrho\hat B_k)^{1/2}e^{-\mathrm i(\theta_k+\hat A_k)}=:I_k^{1/2}e^{-\mathrm i\theta_k}\bigl(1+g_k^{(N)}(\theta)\bigr), \]

and, as \(|\cdot|^\flat_{k,\sigma}\) is submultiplicative ([A], (2.4)), the power series of \((1+x)^{1/2}\) and \(e^x\) give the first of the following statements; the second one is (3.18), and the third one follows from Theorem 3(d), (3.16) and \(2^{-5m_0}\le2^5\varepsilon\):

\[ \sum_l|g_{k,l}^{(N)}|^s\,W_k^\flat(l)\,e^{s|l|/2}\le C\varepsilon^{0.04}\quad(k\in\Lambda_N),\qquad K^{(N)}(\mathsf x^{(N)})=z^0|_{\Lambda_N},\qquad|\omega_j^{(N)}-v_j|\le C\varepsilon\quad(j\in\Lambda_N), \tag{3.19}\]

where \(\mathsf x^{(N)}=\mathsf x^*\) is the point of Theorem 3(b).

## 4. Infinite volume: proof of Theorem 1, Corollary 1 and Proposition 1

### 4.1 The limit

For \(v\in[0,1]^J\) let \(v|_N\) be the restriction to \(\Lambda_N\), and let \(\mathcal G=\mathcal G(z^0)\) be the set of all \(v\) with \(v|_N\in\mathcal G_N\) for infinitely many \(N\). It is a Borel set, and by (3.17) \(\mathbb P(\mathcal G)\ge\limsup_N\mathbb P(\mathcal G_N)\ge1-C\varepsilon^{1/100}\).

Fix \(v\in\mathcal G\). For the \(N\) with \(v|_N\in\mathcal G_N\) we regard \(g_j^{(N)}\) as functions on \(\mathbb T^J\), with the coefficients \(g^{(N)}_{j,l}\), \(l\in\mathbb Z^J_{\rm fin}\) (zero if \(\operatorname{supp}l\not\subset\Lambda_N\)), and \(\mathsf x^{(N)}\) as a point of \(\mathbb T^J\) (with the components \(0\) outside of \(\Lambda_N\)). By (3.19) and a diagonal argument there is a sequence \(N_1<N_2<\dots\) of such \(N\), along which

\[ g_{j,l}^{(N)}\to g_{j,l},\qquad\omega_j^{(N)}\to\omega_j,\qquad\mathsf x_j^{(N)}\to\mathsf x_j\ \text{ in }\mathbb T\qquad\text{for all }j\in J,\ l\in\mathbb Z^J_{\rm fin}. \]

By Fatou's lemma

\[ \sum_l|g_{j,l}|^s\,W_j^\flat(l)\,e^{s|l|/2}\le C\varepsilon^{0.04}\qquad(j\in J). \tag{4.1}\]

Let \(j\in J\) and \(X>0\). The set \(\mathcal L_X=\{l:W_j^\flat(l)e^{s|l|/4}\le X\}\) is finite, since \(W_j^\flat(l)\ge(I_j/I_i)^{s/2}\) for \(i\in\operatorname{supp}l\), and \(I_i\to0\) for \(|i|\to\infty\) (Section 3.1). By \(\sum x_l\le(\sum x_l^s)^{1/s}\) and (3.19)

\[ \sum_{l\notin\mathcal L_X}|g_{j,l}^{(N)}|e^{|l|/4}\le\Bigl(\sum_{l\notin\mathcal L_X}|g_{j,l}^{(N)}|^se^{s|l|/4}\Bigr)^{1/s}\le\Bigl(\frac{C\varepsilon^{0.04}}X\Bigr)^{1/s} \]

uniformly in \(N\), and the same is true for \(g_{j,l}\). Hence \(g_j^{(N_i)}\to g_j:=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}\) uniformly on \(\mathbb T^J\), and \(g_j\) is continuous. Put \(K_j(\theta)=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))\).

### 4.2 Proof of Theorem 1

*(i)* That \(K(\theta+t\omega)\) is a solution of (1.1) for every \(\theta\in\mathbb T^J\) is shown as in [A], Section 6.2: if \(B(j,2R)\subset\Lambda_N\), the \(j\)-th equation of \(H^{(N)}\) is the \(j\)-th equation of (1.1); \(K_j^{(N_i)}(\theta+t\omega^{(N_i)})\to K_j(\theta+t\omega)\) locally uniformly in \(t\), because \(g_j^{(N_i)}\to g_j\) uniformly, the Fourier series of \(g_j\) is absolutely convergent, and \(\omega^{(N_i)}\to\omega\) componentwise; so one can pass to the limit in the integrated equations, whose right hand sides are polynomials in finitely many variables. By the uniform convergence and \(\mathsf x^{(N_i)}\to\mathsf x\)

\[ K_j(\mathsf x)=\lim_iK_j^{(N_i)}(\mathsf x^{(N_i)})=z_j^0\qquad(j\in J). \]

*Uniqueness.* Let \(z,z'\) be two solutions of (1.1) on an interval \([-\tau,\tau]\) with \(z(0)=z'(0)\) and \(|z_j(t)|,|z_j'(t)|\le X\) for all \(j,t\). The right hand side of the \(j\)-th equation is a polynomial whose degree, number of variables and coefficients are bounded independently of \(j\). So \(u(t)=\sup_j|z_j(t)-z_j'(t)|\le2X\) satisfies \(u(t)\le C(X)\int_0^{|t|}u(\pm t')dt'\), hence \(u=0\). So \(K(\mathsf x+t\omega)\) is *the* solution with the initial value \(z^0\) in the class of functions which are bounded in \(j\), locally uniformly in \(t\).

*(ii)* follows from (3.19) and \(|l\cdot\omega|=\lim|l\cdot\omega^{(N_i)}|\ge t_l>0\).

*(iii)* From (4.1), \(W_j^\flat\ge1\) and \(\sum x_l\le(\sum x_l^s)^{1/s}\) we get \(\sum_l|g_{j,l}|e^{|l|/2}\le(C\varepsilon^{0.04})^{10}=C'\varepsilon^{2/5}\); and \(\bigl||1+g_j|^2-1\bigr|\le2|g_j|+|g_j|^2\).

*(iv), (v)* follow from (ii) and (iii) as in [A], Section 6.2. (Injectivity: if \(K(\theta)=K(\theta')\) and \(d_j\) is the distance of \(\theta_j-\theta_j'\) to \(2\pi\mathbb Z\), then \(\frac2\pi d_j\le|e^{-\mathrm i(\theta_j-\theta_j')}-1|\le2|g_j(\theta)-g_j(\theta')|\le C\varepsilon^{2/5}\sup_id_i\), so \(\theta=\theta'\) for small \(\varepsilon\). The orbits are dense by Kronecker's theorem. For small \(\varepsilon\) \(|\omega_i|\le\frac54\), so \(|e^{\mathrm itl\cdot\omega}|\le e^{|l|/2}\) for \(|\mathrm{Im}\,t|\le\frac13\).) ∎

### 4.3 Proof of Corollary 1

*Scaling.* Let \(\lambda\ge1\) and \(z=\lambda\tilde z\). If \(P=\sum_{q=2r+2}^DP^{(q)}\) is the decomposition into homogeneous parts, then (1.1) is equivalent to

\[ \mathrm i\dot{\tilde z}_j=v_j\tilde z_j+\tilde\varepsilon\,\partial\tilde P/\partial\bar z_j(\tilde z),\qquad\tilde\varepsilon=\varepsilon\lambda^{D-2},\quad\tilde P=\sum_q\lambda^{q-D}P^{(q)}\in\mathcal P. \tag{4.2}\]

*One fixed datum.* Let \(z^0\in\mathbb C^J\), \(z_j^0\ne0\) for all \(j\), \(I_j=|z_j^0|^2\), \(S_0(z^0)=\sum_j(M_j^{r+1}/I_j)^\vartheta\in(0,\infty]\). If \(S_0<\infty\), let \(\lambda=\max(1,S_0^{1/(2r\vartheta)})\) and \(\tilde z^0=\lambda^{-1}z^0\). Then \(\sum_j\tilde I_j^{r\vartheta}\le\sum_j(\tilde M_j^{r+1}/\tilde I_j)^\vartheta=\lambda^{-2r\vartheta}S_0\le1\); so \(\tilde z^0\) satisfies (1.2) with \(C_0=1\), in particular \(\tilde I_j\le1\). Let \(\varepsilon_0\) and \(C\) be the numbers of Theorem 1 for \(C_0=1\). If \(\varepsilon\lambda^{D-2}\le\varepsilon_0\), then by Theorem 1 the assertions (i)–(v), with \(\tilde\varepsilon\) in place of \(\varepsilon\), hold for all \(v\) outside of a set of probability at most \(C(\varepsilon\lambda^{D-2})^{1/100}\). (In (iii) the relative errors do not depend on the scaling.) If \(\lambda^{D-2}\le\varepsilon^{-1/2}\), then \(\tilde\varepsilon\le\varepsilon^{1/2}\), and for small \(\varepsilon\) the error in (iii) is at most \(\varepsilon^{1/6}\).

*Measurability.* Let \(\mathcal A_\varepsilon\) be the set of all \((v,z^0)\in[0,1]^J\times\mathbb C^J\), \(z_j^0\ne0\) for all \(j\) and \(\sup_j|z_j^0|<\infty\), for which there are \(\omega\in\mathbb R^J\), \(\mathsf x\in\mathbb T^J\) and \(g=(g_{j,l})\) with

\[ \sup_j\sum_l|g_{j,l}|e^{|l|/2}\le\varepsilon^{1/6},\quad|\omega_j-v_j|\le\varepsilon^{1/3}\ (j\in J),\quad l\cdot\omega\ne0\ (l\in\mathbb Z^J_{\rm fin}\setminus\{0\}),\quad K(\mathsf x)=z^0, \tag{4.3}\]

such that \(t\mapsto K(\theta+t\omega)\) is a solution of (1.1) for all \(\theta\in\mathbb T^J\), \(K_j(\theta)=|z_j^0|e^{-\mathrm i\theta_j}(1+\sum_lg_{j,l}e^{\mathrm il\cdot\theta})\). By continuity it is sufficient to demand the integrated equations for a countable dense set of \((\theta,t)\). So all these conditions define a Borel set in the Polish space of all \((v,z^0,\omega,\mathsf x,g)\) (for \(g\) we take the countable product over \(j\) of the separable Banach spaces with the norms \(\sum_l|g_{j,l}|e^{|l|/2}\)). \(\mathcal A_\varepsilon\) is its projection, hence an analytic set, and therefore measurable with respect to the completion of \(\mathbb P\times\mathbf m\) for every Borel probability measure \(\mathbf m\) on \(\mathbb C^J\). For small \(\varepsilon\) (iv) and (v) follow from the other conditions. So, up to the null set of the unbounded data, the set of the \(z^0\) with an \(\varepsilon^{1/6}\)-regular solution is for every \(v\) the section of an analytic set (defined like \(\mathcal A_\varepsilon\), with \(|\omega_j-v_j|\le\varepsilon^{1/6}\)), hence measurable with respect to the completion of \(\mathbf m\).

*(a)* For \(j\in J\)

\[ \mathbb E\Bigl(\frac{M_j^{r+1}}{I_j}\Bigr)^\vartheta\le Cw_j^{-Mr\vartheta}\sum_{|i-j|\le2R}\mathbb E\,\frac{|x_i|^{2(r+1)\vartheta}}{|x_j|^{2\vartheta}}\le Cw_j^{-Mr\vartheta}, \]

since for \(i\ne j\) the expectation is the product of two finite numbers, and for \(i=j\) it is \(\mathbb E|x_j|^{2r\vartheta}\). As \(Mr\vartheta>d\), \(\mathbb E S_0<\infty\). Let \(p=\min(\frac1{200},\frac{r\vartheta}{D-2})\). By the first two steps, if \(\varepsilon\) is small,

\[ (\mathbb P\times\mathbf m)(\mathcal A_\varepsilon^c)\le\mathbf m(\lambda^{D-2}>\varepsilon^{-1/2})+C\,\varepsilon^{1/200}\le\varepsilon^{p}\,\mathbb E\lambda^{2p(D-2)}+C\varepsilon^{1/200}\le C\varepsilon^{p}, \]

because \(2p(D-2)\le2r\vartheta\) and so \(\lambda^{2p(D-2)}\le1+S_0\). Let \(c_3=p/2\). By Fubini's theorem and Markov's inequality \(\mathbb P\{v:\mathbf m\{z^0:(v,z^0)\notin\mathcal A_\varepsilon\}>\varepsilon^{c_3}\}\le C\varepsilon^{c_3}\). For \((v,z^0)\in\mathcal A_\varepsilon\) the solution with the initial value \(z^0\) is \(K(\mathsf x+t\omega)\), and (4.3) gives the assertions, since for small \(\varepsilon\) the proofs of (iv) and (v) use only (4.3), and the uniqueness in (i) uses only that \(z^0\) is bounded. (If \(S_0(z^0)<\infty\), then \(z^0\) is bounded, because \(I_j^r\le M_j^{r+1}/I_j\le S_0^{1/\vartheta}\).)

*(b)* If \(A>0\) and \(z=A^{1/2}\hat z\), then \(\mathrm i\dot z_j=v_jz_j+\partial P/\partial\bar z_j(z)\) is equivalent to the system for \(\hat z\) with \(\varepsilon=A^r\) and the function \(\sum_qA^{q/2-r-1}P^{(q)}\) in place of \(P\), which belongs to \(\mathcal P\) if \(A\le1\). So (a) can be applied with \(\varepsilon_i=A_i^r=2^{-ri}\). As \(\sum_i\varepsilon_i^{c_3}<\infty\), the lemma of Borel and Cantelli gives both assertions: for almost every \((v,z^0)\) we have \((v,z^0)\in\mathcal A_{\varepsilon_i}\) for all large \(i\) (with the functions \(P\) which belong to \(A_i\)), and for almost every \(v\) the \(\mathbf m\)-measure of the exceptional \(z^0\) is at most \(\varepsilon_i^{c_3}\) for all large \(i\). ∎

### 4.4 Proof of Proposition 1

*One pair.* Let \(i\in J_0\), \(a=z_i\), \(b=z_{i'}\), \(\Delta=v_i-v_{i'}\). The equations (1.1) for \(a,b\) are

\[ \mathrm i\dot a=v_ia+\varepsilon N^rb+\varepsilon rN^{r-1}(a\bar b+\bar ab)a,\qquad\mathrm i\dot b=v_{i'}b+\varepsilon N^ra+\varepsilon rN^{r-1}(a\bar b+\bar ab)b,\qquad N=|a|^2+|b|^2. \]

\(N\) is constant; so the solution exists for all times and is unique. Let \(N>0\), \(X+\mathrm iY=2a\bar b/N\), \(S=(|a|^2-|b|^2)/N\) and \(A=2\varepsilon N^r\). Then \(X^2+Y^2+S^2=1\) and

\[ \dot X=\Delta Y,\qquad\dot Y=-\Delta X+AS,\qquad\dot S=-AY . \]

This is a rotation of the vector \((X,Y,S)\) about the axis \(n=\Omega^{-1}(A,0,\Delta)\) with the angular velocity \(\Omega=(A^2+\Delta^2)^{1/2}\). (Hence \(\int_0^t(a\bar b+\bar ab)\,dt'\) is the sum of a linear and of a \(2\pi/\Omega\)-periodic function. If the corresponding phase factor is split off, the equations for \(a,b\) become linear with constant coefficients and with the frequencies \(\frac12(v_i+v_{i'}\pm\Omega)\). So \(a\) and \(b\) are quasi-periodic with at most two basic frequencies.) Let \(p\) be the component of the initial vector which is orthogonal to \(n\). The third unit vector has the distance \(A/\Omega\) from the line \(\mathbb Rn\). So \(S(t)\) is the sum of a constant and of \(|p|\frac A\Omega\cos(\Omega t+\varphi)\) for some \(\varphi\), and there is \(t\in[0,2\pi/\Omega]\) with \(|S(t)-S(0)|\ge|p|A/\Omega\).

From now on \((X,Y,S)\) is the initial vector. Let \(\mathsf t=\Delta/A\). Then \(A/\Omega=(1+\mathsf t^2)^{-1/2}\) and

\[ |p|^2=1-\frac{(X+\mathsf tS)^2}{1+\mathsf t^2}=Y^2+\frac{(\mathsf tX-S)^2}{1+\mathsf t^2}. \]

As \(|a|^2=\frac12N(1+S)\) and \(2\pi/\Omega\le2\pi/A=\pi/(\varepsilon N^r)\), we get for \(|\mathsf t|\le1\)

\[ \sup_{0\le t\le\pi/(\varepsilon N^r)}\bigl||a(t)|^2-|a(0)|^2\bigr|\ge\tfrac12N\,\alpha(\mathsf t),\qquad\alpha(\mathsf t):=\bigl(\tfrac12Y^2+\tfrac14(\mathsf tX-S)^2\bigr)^{1/2}. \tag{4.4}\]

*The set \(\mathcal T=\{\mathsf t\in[-1,1]:\alpha(\mathsf t)\ge\frac18\}\) has at least the length \(1\).* If \(Y^2\ge\frac1{32}\), then \(\mathcal T=[-1,1]\). Otherwise \(X^2+S^2\ge\frac{31}{32}\), and \(|\mathsf tX-S|<\frac14\) for \(\mathsf t\in[-1,1]\setminus\mathcal T\). If \(|X|\ge\frac12\), these \(\mathsf t\) are contained in an interval of the length \(1/(2|X|)\le1\). If \(|X|<\frac12\), then \(|S|>0.84\) and \(|\mathsf tX-S|>0.34\), so there are none.

*(a)* Let \(\varepsilon_k=(\frac78)^k\), \(k\ge0\). For \(i\in J_1\) with \(N_i>0\) let \(\mathcal T_i\) be the set \(\mathcal T\) for the initial vector of the pair \(z_i,z_{i'}\); it does not depend on \(\varepsilon\) and \(v\). Let \(A_{i,k}=2\varepsilon_kN_i^r\), and let \(E_{i,k}\) be the event \((v_i-v_{i'})/A_{i,k}\in\mathcal T_i\). The difference \(v_i-v_{i'}\) has the density \(1-|x|\) on \([-1,1]\). For all but finitely many \(i\in J_1\) we have \(A_{i,k}\le\frac12\) for all \(k\); then \(\mathbb P(E_{i,k})\ge\frac12A_{i,k}=\varepsilon_kN_i^r\). For fixed \(k\) the events \(E_{i,k}\), \(i\in J_1\), are independent. By the second lemma of Borel and Cantelli, for almost every \(v\) and for every \(k\ge1\) infinitely many of them occur.

Let \(v\) be of this kind, \(\varepsilon\in(0,1]\), and let \(k\ge1\) be such that \(\varepsilon_k<\varepsilon\le\varepsilon_{k-1}\). If \(E_{i,k}\) occurs, then \(\mathsf t:=(v_i-v_{i'})/A_{i,k}\in\mathcal T_i\), and for the system with the coupling constant \(\varepsilon\) the quotient \(\Delta/A\) of the pair \(i\) is \(\mathsf t'=\mathsf t\,\varepsilon_k/\varepsilon\). So \(|\mathsf t'|\le1\) and \(|\mathsf t-\mathsf t'|\le1-\varepsilon_k/\varepsilon\le\frac18\). The function \(\alpha\) has the Lipschitz constant \(\frac12|X|\le\frac12\), hence \(\alpha(\mathsf t')\ge\frac18-\frac1{16}=\frac1{16}\), and (4.4) gives the assertion for this \(i\).

*(b)* Let \(\chi_i\) be the indicator function of the event \(|x_i|^2+|x_{i'}|^2\le X_0\), where \(X_0\) is so large that \(\inf_{i\in J_0}\mathbb E(|x_i|^{2r}\chi_i)>0\). (For identically distributed \(x_j\) the expectation does not depend on \(i\). Under the moment conditions \(\mathbb P(|x_i|^2<\delta)\le C\delta^\vartheta\) and \(\mathbb P(|x_i|^2+|x_{i'}|^2>X_0)\le CX_0^{-(r+1)}\), so that \(\mathbb E(|x_i|^{2r}\chi_i)\ge\frac12\delta^r\) for small \(\delta\) and large \(X_0\).) Let \(J_1\) be the set of the \(i\in J_0\) with \(x_i\ne0\) and \(\chi_i=1\). As \(\frac12w_i\le w_{i'}\le2w_i\), \(N_i\le(w_i/2)^{-M}X_0\to0\) for \(i\in J_1\), \(|i|\to\infty\). Moreover

\[ \sum_{i\in J_1}N_i^r\ge\sum_{i\in J_0}w_i^{-Mr}|x_i|^{2r}\chi_i . \]

The right hand side is a sum of independent non-negative random variables which are bounded by \(X_0^r\), and the sum of their expectations is infinite, because \(Mr\le d\). So it is almost surely infinite: the variance of a partial sum is at most \(X_0^r\) times its expectation, and Chebyshev's inequality can be applied. Therefore almost every \(z^0\) satisfies the hypothesis of (a) with this \(J_1\). Let \(G\) be the set of all \((v,z^0)\) for which for every \(k\ge1\) the event \(E_{i,k}\) occurs for infinitely many \(i\in J_1=J_1(z^0)\). It is a Borel set: \(i\in J_1\) is a Borel condition on \(z^0\), on \(\{N_i>0\}\) the number \(N_i\) and the initial vector of the pair \(i\) are continuous functions of \(z^0\), and \(\alpha(\mathsf t)\) is a continuous function of \(\mathsf t\) and of this vector. By the proof of (a) \(\mathbb P\{v:(v,z^0)\in G\}=1\) for almost every \(z^0\); as \(v\) is independent of \(z^0\), \(G\) has probability \(1\) by Fubini's theorem. For \((v,z^0)\in G\) the proof of (a) gives the assertion for every \(\varepsilon\in(0,1]\), because \(0<|z_i^0|^2\le N_i\) for \(i\in J_1\). ∎

## 5. The Schrödinger equation: proof of Theorem 2

We use the notation of [B]; the numbers of formulas and sections in this section are those of [B], except for (D.1) and (D.2), and "Theorem 3" is Theorem 3 of the present text; in the proof of Corollary 2 below "Theorem 2" and "Corollary 1" are those of the present text, if nothing else is said. Let \(I_j=|q_j'^0|^2\), so (1.3) of [B] is satisfied, and write \(q_j'^0=I_j^{1/2}e^{-\mathrm i\theta_j^0}\).

*The truncated systems.* Section 5.1 of [B] does not change. In the coordinates (5.2) of [B] the point \((q_j'^0)_{j\le N}\) is \((\theta^0,0)\). The boxes, the number \(m_0\), and \(R_0,Q_0\) are those of [B]; \(\mu_0\) is chosen so small that \(m_0\ge m_*\) with the constant \(m_*\) of the present Theorem 3 (so \(\mu_0\) may be smaller than in [B]); by Lemma 5.1 and the choice of \(m_0\) there the hypotheses (H1), (H2), (H3) are satisfied with \(\mathsf e_j=j^2\), \(p_j=j\). ((H1) of the present Theorem 3 is (H1) of [B]; (H2) and (H3) are the same.) We apply Theorem 3, with the constant function \(\theta^*=\theta^0\), so that (H4) is trivial, in place of Theorem 2 of [B]. As its measure estimates are the same, the sets \(\mathcal G_N'\), \(\mathcal G_N\) can be defined as in Section 5.2 of [B], and \(\mathbb P(\mathcal V_N\setminus\mathcal G_N)\le C|\mu|^{0.014}\).

Let \(v\in\mathcal G_N\), let \(\mathbf K(\theta)=(\theta+A(\theta),z+B(\theta))\), \(\mathsf x^*\) be as in Theorem 3, and

\[ \mathbf q'_j(\theta)=I_j^{1/2}\bigl(1+\varsigma(z_j+B_j(\theta))\bigr)^{1/2}e^{-\mathrm i(\theta_j+A_j(\theta))}=I_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta)),\quad\mathbf q=\Xi(\mathbf q'),\quad\hat I_j=I_j(1+\varsigma z_j). \tag{D.1}\]

By Theorem 3(b) and (c), and by \(2^{-m_0}\le C|\mu|^{1/5}\) ((5.7) of [B])

\[ \mathbf q_j'(\mathsf x^*)=q_j'^0\quad(j\le N),\qquad|\hat I_j/I_j-1|\le2^{-2.6m_0}\le C|\mu|^{1/2}. \tag{D.2}\]

The constant family \(z\) has \(|z|^\circ_{1/2}=\sup_k|z_k|^s\le2^{-0.26m_0}\) (for \(l=0\), \(m=0\) all weights are equal to \(1\)). So we have again \(|g|^\circ_{1/2}\le C2^{-0.2m_0}\), and (5.10) of [B] holds. *Proposition 5.2 of [B] holds for these functions with \(\hat I_j\) in place of \(I_j\) in (e).* Indeed, the proofs of (a)–(d) use only (5.10), Theorem 2(a), (c), (d) of [B], which are contained in Theorem 3, and \(|z_j+B_j|\le1\). For (e) we have in the last formula of the proof, by Theorem 3(e),

\[ \int_{\gamma_j}\mathbf q'^*\alpha'=\varsigma\int_{\gamma_j}\mathbf K^*\alpha_0+\sum_kI_k\int_{\gamma_j}d(\theta_k+A_k)=2\pi(\varsigma I_jz_j+I_j)=2\pi\hat I_j. \]

By (D.2) one can write \(\hat I_j\) in place of \(I_j\) also in (d), and in all other assertions of Theorem 1 of [B].

*The limit \(N\to\infty\).* Section 6 of [B] does not change, if we choose the subsequence such that also \(\hat I_j^{(N)}\) and the points \(\mathsf x^{*(N)}\in\mathbb T^{\mathbb N}\) (with the components \(0\) for \(j>N\)) converge, to \(\hat I_j\) and \(\mathsf x\). As \(\mathbf q_j'^{(N)}\to\mathbf q'_j\) uniformly on \(\mathbb T^{\mathbb N}\) along the subsequence (Section 6.4 of [B]), (D.2) gives \(\mathbf q'(\mathsf x)=q'^0\), hence \(\mathbf q(\mathsf x)=\Xi(q'^0)\) and \(\mathcal K(\mathsf x)=\sum_j\Xi_j(q'^0)\psi_j=u^0\). The function \(\mathcal K(\mathsf x+t\omega)\) is a solution of (1.2) of [B], and it is the only one with this initial value in the class which is named after Theorem 2 in Section 1.4 of the present text (Gronwall's lemma in \(L^2(0,\pi)\)). Theorem 2 is proved. ∎

*Proof of Corollary 2.* Let \(\mathcal Y_\mu\) be the set of all \((v,q'^0)\) such that \(q'^0\) satisfies (1.5) of the present text and \(v\) belongs to the set \(\mathcal G(q'^0)\) which was constructed above, i.e. \((v_1,\dots,v_N)\in\mathcal G_N\) for infinitely many \(N\). For these \((v,q'^0)\) all assertions of Theorem 2 hold. \(\mathcal Y_\mu\) is a Borel set, for the same reasons as in the proof of Corollary 2 of [B] (Section 7 there): the normal form, \(m_0\), the boxes and the numbers \(n_i,\gamma_i\) do not depend on \(q'^0\); the coefficients of \(H_0\) and their derivatives with respect to \(v\) are continuous functions of \((v_1,\dots,v_N,|q_1'^0|^2,\dots,|q_N'^0|^2)\), and \(\theta^0\) is a Borel function of \(q'^0\); all other objects of Section 2 of the present text (the coefficients of the Hamiltonians on the boxes, the decisions, \(\mathsf x_n\), \(c^{(n)}\), \(r_n\), \(q_n\), the good sets, \(\omega^{(n)}\)) are obtained from these by countably many operations which preserve measurability; and \(\mathcal Y_\mu\) is an upper limit of such sets. By Theorem 2 and Fubini's theorem \((\mathbb P\times\mathbf m)(\mathcal Y_\mu^c)\le C|\mu|^{1/100}\), and Markov's inequality gives (a). (b) follows from (a) with \(\mu=A_i\) as in the proof of Corollary 1 of [B]: \(u=A_i^{1/2}\tilde u\), where \(\tilde u\) solves the equation with \(\mu=A_i\) and with the coefficients \(g_pA_i^{p-2}\), and \(\sum_iA_i^{1/200}<\infty\). ∎

## 6. What this does and does not settle

*What is new compared with [A] and [B].* In [A], Theorem 1, and [B], Theorem 1, the actions are prescribed, and a torus is found for most parameters. Here a point of the phase space is prescribed, and a torus through it is found for most parameters. The actions of this torus are not prescribed; they are close to \(|z_j^0|^2\). By Fubini's theorem the second kind of statement implies that for most parameters most points of the phase space, with respect to a given probability measure which is carried by data with (1.2), lie on invariant tori. (If the data satisfy (1.2) only after a scaling, i.e. if only \(S_0<\infty\) almost surely, the same is true for small \(\varepsilon\), and a moment of \(S_0\) gives in addition a power of \(\varepsilon\) as a bound for the exceptional sets, as in the proof of Corollary 1.) From the first kind of statement one gets this only if in addition one controls how the torus depends on its actions. Theorem 1, applied to \(z_j^0=I_j^{1/2}\), contains Theorem 1 of [A], where the actions are prescribed only up to a relative error, with the exponent \(\frac25\) in place of \(c\): under (1.2) of [A] we have \(M_j\le C_0^{2R}I_j\), so (1.2) of the present text holds with another \(C_0\). It does not contain Theorem 2 of [A], nor Theorem 1 of [B], where the actions of the torus are exactly the prescribed numbers.

*What is proved is exactly this:*

1. *One datum.* The set \(\mathcal G(z^0)\) of good parameters depends on the datum, on \(P\) and on \(\varepsilon\). For fixed \(\varepsilon>0\) we prove only that its probability is close to \(1\); we do not know whether for almost every \(v\) there is a torus through \(z^0\). We do not prove that for a typical \(v\) *all* data with (1.2) lie on tori. This is not to be expected.

2. *Random data.* In Corollary 1 and Corollary 2 the exceptional set depends on \(v\), and its measure is small, but we do not say that it is zero for fixed \(\varepsilon\) (or \(\mu\)). The measure \(\mathbf m\) is a product measure on data with a polynomial rate of decay. It is chosen for convenience and is in general not invariant under the flow. In the Gaussian case \(\mathbf m\) and its image under the scaling \(z\mapsto A^{1/2}z\), \(A\ne1\), are mutually singular (law of large numbers). So "most" is always to be understood with respect to the measure which is named. Nothing is said about Gibbs measures; for typical data of a Gibbs measure of a lattice system the \(|z_j|\) do not decay.

3. *The role of the decay.* The condition (1.2) requires \(M>d/r\) in the case of a power law. For integers \(r\ge1\), \(0<M\le d/r\) and a special \(P\in\mathcal P\) (up to a constant factor) the estimate of \(|z_j(t)|^2\) in Theorem 1 and in Corollary 1 fails for almost every \(v\) and all small \(\varepsilon\) (Proposition 1); compare [A], Theorem 2, where all solutions with \(|z_j(t)|^2\) close to \(w_j^{-M}\) for all \(j\) and \(t\ge0\) are excluded. The obstruction is the exchange of \(|z_j|^2\) between neighbouring sites whose frequencies are nearly equal. It does not exclude tori on which the \(|z_j|^2\) vary by a bounded factor: the solutions of that system are almost periodic nevertheless. Whether for \(M\le d/r\) the solutions with typical data are almost periodic for all \(P\in\mathcal P\) is not known to us, and for non-integer \(r\) we have no negative result. The condition (1.2) also requires \(z_j^0\ne0\) for all \(j\), and \(|z_j^0|\) must not be too small compared with the values at the neighbouring sites. So finitely supported data, the usual "wave packets", are not covered; they form a null set for the measures of Corollary 1.

4. *No linear coupling.* The linear part of (1.1) is diagonal in the sites. The nonlinear Anderson model, where the sites are coupled linearly, is not treated. *Added later on 30 December 2026:* in dimension one it is treated, for typical small data of another class, in `NOTE-RANDOM-POTENTIAL-FIXED-HOPPING.md`. For \(d\ge2\) and large disorder see `NOTE-FIXED-HOPPING-HIGHER-DIMENSION.md`.

5. *No stability.* The almost periodic solutions satisfy \(|z_j(t)|\approx|z_j^0|\) for all times, for the data under consideration. We do not prove anything on the solutions with neighbouring initial values. In general the frequencies on nearby tori are different, so the solutions on them separate slowly in the course of time. The set of the good data is not shown to have interior points in any of the usual topologies; we expect that it has none.

6. *Schrödinger equation.* The datum in Theorem 2 is given by its normal form coordinates \(q'\), and \(\Xi\) depends on the potential and on \(\mu\). So the initial function \(u^0\) is not independent of \(v\). For given \(v\) the map \(q'\mapsto u\) in (1.4) is injective, and \(\|u-\sum_jq_j'\psi_j\|_{L^2}\le C|\mu|\). But we do not have a theorem for given Fourier coefficients of \(u^0\) (with respect to the functions \(\psi_j\) or \(\sin jx\)). The reason is explained in [B], Section 1.3: for data with given coefficients of the order \(j^{-M/2}\) the forced response to the low modes, which may be much larger than \(j^{-M/2}\), would have to be compensated by free oscillations of the same size, and then the actions would not be of the order \(j^{-M}\).

7. *The wave equation* of [C] has the same structure as the Schrödinger equation in [B], and we expect the same result in the coordinates \(q'\) there. We have not checked the details and do not claim it.

8. *Constants.* The exponents \(\frac1{100}\), \(\frac25\), \(\frac1{200}\) and \(c_3\) are not optimal, and neither is \(M\ge100(K+5)\). The numbers \(\varepsilon_0\) and \(\mu_0\) are extremely small: the estimate of \(X_2\) in Section 2.5 requires \(m_0\ge33497\), so that \(\varepsilon_0<2^{-160000}\).

9. *Added after the audit: a weaker condition.* (Found by the auditor of Sections 3, 4 and 6, not checked by a third agent.) The condition (1.2) is slightly stronger than the proof needs. Every monomial which is counted in \(N_{k,\sigma}(P_*)\) contains \(z_k\) or \(\bar z_k\), so its size is at most \(I_k^{1/2}M_k^{r+1/2}\). Hence Lemma 3.1(a) holds with \((M_j^{2r+1}/I_j)^{1/2}\) in place of the larger quantity \(M_j^{r+1}/I_j\) in the definition of \(e_j\). The other places where \(M_j\) occurs ((3.1) and Section 4.3) work without change, because \(I_j^r\le(M_j^{2r+1}/I_j)^{1/2}\) and the scaling behaviour is the same. The first moment condition of Corollary 1 would become \(\sup_j\mathbb E|x_j|^{-\vartheta}<\infty\). This would include *real* Gaussian \(x_j\) for all \(M>d/r\), which are excluded at present.

On the other hand the values at the neighbouring sites cannot be dropped. Take the \(P\) of Proposition 1 and the notation of Section 4.4. Let \(I\) be the smaller of the two actions of a pair, say \(I=|z_i^0|^2\le\frac12N\), and let \(\mathsf t=\Delta/A\) with \(|\mathsf t|\ge1\) have the sign for which \(\mathsf tX\ge0\). As \(S\le0\), the formula for \(|p|^2\) gives \(|p|^2\ge Y^2+\frac12X^2\ge I/N\). So \(|z_i|^2\) changes at some time by at least

\[ \tfrac12N\,|p|\,(1+\mathsf t^2)^{-1/2}\ge\frac{(IN)^{1/2}}{2\sqrt2\,|\mathsf t|}\ge\tfrac1{32}I\qquad\text{if }1\le|\mathsf t|\le11(N/I)^{1/2}. \]

If \(\varepsilon N^r\le\frac18\), this has probability at least \(\min(\frac18,10\,\varepsilon(N^{2r+1}/I)^{1/2})\). The pairs are independent. So, if \(z_j^0\ne0\) for all \(j\), \(N_i\to0\) and \(\sum_{i\in J_0}\min(1,(N_i^{2r+1}/I_i)^{1/2})=\infty\), where \(I_i\) is here the smaller action of the pair \(i\), then for fixed \(\varepsilon\) and almost every \(v\) there are infinitely many sites with a relative change of at least \(\frac1{32}\), and (iii) of Theorem 1 fails for small \(\varepsilon\). An example with \(r=1\): \(|z_i^0|^2=w_i^{-1.5d}\) and \(|z_{i'}^0|^2=w_i^{-1.1d}\) for \(i\in J_0\). Then \(\sum_jI_j^{\vartheta r}<\infty\) for \(\vartheta=0.95\), but (iii) fails almost surely.

## 7. What is due to others

Only texts which we have read are quoted, at the places which are named; the others are quoted after reviews or later papers, and this is said. The references which were added after the audit were read by the auditor of this section, at the places which are named.

*Tori near prescribed actions.* J. Fröhlich, T. Spencer and C. E. Wayne (J. Stat. Phys. 42 (1986), 247–274; not openly available, quoted after X. Yuan, arXiv:1212.4559v1, Section 1) and J. Pöschel (Commun. Math. Phys. 127 (1990), 351–393, Section 3) construct, for lattice systems of the type (1.1) and for given initial actions \(I^0\) of rapid decay, tori "localized like \(I^0\)" for most frequencies. These are statements of the type of [A]; no assertion is made that a given point of the phase space lies on a torus. Pöschel also remarks (Section 4, without details) that for a lattice of identical rotators with nearest neighbour couplings there are tori localised like \(e^{-\log^\gamma|i|}\) which fill a set of positive measure.

*Tori for most initial data.* The first result of this kind for a partial differential equation which is not integrable is due to L. Biasco, L. Corsi, G. Gentile and M. Procesi, *Asymptotically full measure sets of almost-periodic solutions for the NLS equation*, arXiv:2412.02648v2 (25 January 2025). They consider the quintic Schrödinger equation on the circle with a random convolution potential and initial data \(W_j=e^{-s\langle j\rangle^\alpha}w_j\), \(0<\alpha<1\), with independent \(w_j\) which are uniformly distributed on a disc, and prove (Theorem 2.3, p. 11) that for most potentials the solutions of most of these initial data are almost periodic; Theorem 2.11 (p. 13) is a statement of stability for most data. They write that this "is first result in KAM Theory for PDEs that regards the persistence of a large measure set of invariant tori" (p. 1), and on Gaussian data: "we did not investigate further such an issue" (Remark 2.7, p. 12). As here, their tori are parametrised by the initial data. The proofs are different: there the solution is a convergent series over renormalised trees, for data of Gevrey regularity. Their estimate of the small divisors (Lemma 6.2, p. 34, (6.3)) holds for each fixed datum \(W\) of the ball, also if some \(W_j\) vanish. Summed over \(\nu\) as in the proof of their Proposition 6.4 (p. 35) it shows that for every given datum of this class and a small coupling the solution is almost periodic for most potentials. This is not stated there as a theorem, but it is the analogue of our Theorem 1. Their Theorem 2.9 (p. 12) is the analogue of Corollary 1(b). For integrable equations it is known that all or typical data lie on tori; see p. 3 of the same paper and, for the Benjamin–Ono equation on the circle, P. Gérard, T. Kappeler and P. Topalov, arXiv:2004.04857v1, Theorem 3 and Remark 3.

So the *type* of the statements of Theorem 1 and of Corollaries 1 and 2 is not new. New, as far as we know, are such statements for lattices which are in general not integrable, with a coupling of finite range and one coupling constant for all sites, for data with a polynomial rate of decay, for Gaussian data, and for a Schrödinger equation with a multiplicative potential. (For the last one the restriction in item 6 of Section 6 has to be kept in mind.) J. Bernier and M. Procesi, arXiv:2610.26044v1 (19 October 2026), p. 2, write on the preservation of the actions for all times for most data: "Such a result has been recently proven in [BCGP24], for solutions in Gevrey space, when adding a random convolution potential to (NLS)", and: "However, apart from this particular case, this problem is still fully open." ([BCGP24] is arXiv:2412.02648.)

*Further related results.*

* L. Corsi, G. Gentile and M. Procesi, arXiv:2404.09025v1, Theorem 2.6 (p. 6): infinitely many coupled rotators; tori for asymptotically almost all frequency vectors in balls of \(\ell^{q,\infty}\), i.e. with actions of polynomial decay. By the condition (2.9) there the coupling decreases faster than every power of the index of the site. R. Bottini and L. Corsi, arXiv:2612.20670v1 (13 December 2026), Theorem 2.21, extend this to more general unperturbed parts \(h(I)\) with a quantitative twist condition and to perturbations which depend also on the actions (neither paper uses external parameters); if the unperturbed part is quadratic, the set of the initial actions of the tori has asymptotically full measure with respect to a product measure on a ball of \(\ell^{q,\infty}\), \(q>1\) (their (2.31)). By the weights \(e^{s|\nu|_\star}\), \(|\nu|_\star=\sum_j\langle j\rangle^\alpha|\nu_j|\), \(\alpha>2\), in their norms the coupling again decreases fast with the index. These are statements on the actions of the tori, not on given points of the phase space.
* H. Cong, Z. Liu, Z. Zhang and J. Zhao, *The Existence of Full Dimensional KAM Tori for Infinite Dimensional Hamiltonian Systems Without External Parameters*, J. Stat. Phys. 193 (2026), article 132 (doi 10.1007/s10955-026-03701-3): lattice systems on \(\mathbb Z^d\) without random parameters, with the integrable part \(\sum V_jI_j+\sum I_j^2\) and with tori with \(I_j\sim e^{-\ln^\sigma|j|}\), \(\sigma>1\). From the abstract: "We prove that, for any fixed potential V, there are plenty of full-dimensional KAM tori in infinite-dimensional Hamiltonian systems with short-range interactions." (The article is not openly available. Its abstract, its list of references and its appendix were compared with the page of the publisher; the form of the integrable part, which is given here, could not be compared.)
* For *all* data of a certain class (small data, or all \(\ell^2\) data and small couplings) it is known that they stay localised in random lattices for finite, very long times; see for instance G. Benettin, J. Fröhlich and A. Giorgilli, Commun. Math. Phys. 119 (1988), 95–108, and W.-M. Wang and Z. Zhang, arXiv:0805.3520v1. L. Mi, Y. Sun, P. Wang and J. Zhao, arXiv:2612.26818v1 (16 December 2026), Theorem 1.1 (p. 4), treat \(\mathrm i\dot q_j=v_jq_j+\varepsilon_1(q_{j-1}+q_{j+1})+\varepsilon_2|q_j|^2q_j\) on \(\mathbb Z\) with independent \(v_j\), uniformly distributed on \([0,1]\). With high probability the norm \((\sum_j(1+j^2)|q_j|^2)^{1/2}\) stays below \(11\) times its initial value up to the time \(\exp(|\ln\varepsilon|^2/(6000\ln|\ln\varepsilon|))\), \(\varepsilon=\varepsilon_1+\varepsilon_2\), simultaneously for all data of norm at most \(1\). On the KAM constructions for such equations they write: "these constructions establish localization only for initial data in a set of very small measure" (p. 3). Our result holds for all times, but only for most data.
* For nonlinear Schrödinger equations on the circle with a Fourier multiplier or a convolution potential, tori of full dimension with prescribed frequencies or actions of rapid decay are known since J. Bourgain, J. Funct. Anal. 229 (2005), 62–94; see also arXiv:1705.01658v1, arXiv:2103.14777v1 and arXiv:1903.07576v2. These papers are described in Section 9 of [B]. L. Biasco, J. E. Massetti and M. Procesi, arXiv:2009.04312v1 (9 September 2020), Theorem 1 (p. 3), construct almost periodic solutions of finite regularity with actions which are prescribed on a sparse set of modes and vanish on the others.
* Z. Tong and Y. Li, arXiv:2610.22072v4 (20 December 2026), Theorem 1.2 (p. 4): for \(M>4\) and almost every choice of a random Fourier multiplier the periodic quintic Schrödinger equation has a torus of full dimension with actions close to \(A\langle j\rangle^{-M}\), uniformly in \(j\), if \(\mu A^2\) is small. The actions are prescribed there, not the datum. (This paper is also cited in [A] and [B].)
* D. Dolgopyat, B. Fayad and J. Paradela, arXiv:2605.15928v1 (15 May 2026): particle systems with a coupling of all pairs and exponentially decreasing masses. By Theorem 3.2 (p. 10) the good frequencies have nearly full measure in a product of intervals with polynomially decreasing lengths around a sequence of box dimension less than one. This is a statement on frequencies and actions, not on given points. H. Cong, W. Ding, Z. Zhang and J. Zhao, arXiv:2607.10259v1 (11 July 2026), p. 3: coupling of all pairs, tori with actions \(I_j\sim e^{-\ln^\sigma|j|}\), \(\sigma>2\), for uncountably many frequency vectors, without a statement on their measure.
* L. Corsi and M. Procesi, arXiv:2607.17254v1 (19 July 2026), Theorem 2.11: the tori of arXiv:2404.09025 are stable over subexponentially long times. G. Huang, arXiv:2612.03140v2 (14 December 2026), Theorem 1.1 (p. 4), and Y. Wu and X. Yuan, arXiv:2611.24652v1 (18 November 2026), Theorem 1.1 (p. 4): perturbed Benjamin–Ono and modified Korteweg–de Vries equations without external parameters, tori on sparse sets of modes for sets of actions of positive measure.

*The question.* J. Bourgain (Publ. Math. IHÉS S88 (1998), 11–21, p. 20) writes: "One of the applications of the present work we believe is to produce new examples of NLS in which (inf. dimensional) invariant tori fill a part of phase space of positive Gibbs measure, hence failing ergodicity properties." Our measures are no Gibbs measures. M. Johansson, G. Kopidakis and S. Aubry (arXiv:1007.1912v1; Europhys. Lett. 91 (2010), 50001) give numerical arguments that in the random discrete nonlinear Schrödinger equation (with linear coupling) tori appear "with a finite probability for a given initial condition with sufficiently small norm" (abstract). S. Fishman, Y. Krivolapov and A. Soffer (arXiv:1108.2956v1, p. 18) list the question "Are there KAM tori?" among the open problems for that equation. W. De Roeck, L. Giacomin, A. Hannani and F. Huveneers (arXiv:2502.02344v1, p. 2) remark that existing mathematical works "may apply only to a restricted set of initial conditions". J. Bourgain and W.-M. Wang (arXiv:0805.4632v1, 29 May 2008, p. 2) write on the random nonlinear Schrödinger equation on \(\mathbb Z^d\): "Given an initial condition \(u(0)\) in \(\ell^2(\mathbb Z^d)\), one of the central questions is whether \(u(t)\) remains localized for all \(t\)". They answer it "for appropriate initial conditions", by solutions with finitely many basic frequencies. S. Aubry (arXiv:2212.05771v1, 12 December 2022; a physical argument, we have read only the abstract) gives arguments that in such models small wave packets may generate quasi-periodic solutions, with a probability which "goes to unity at amplitude zero". For systems without linear coupling Corollary 1 is an answer for all times and for most data with a power law \(M>d/r\) (with respect to the measure \(\mathbf m\)), if the coupling or the amplitude is small. That some decay is needed is suggested by D. Basko (arXiv:1005.5033v3, p. 22): for data without decay in an infinite chain the initial conditions for which "the chaotic dynamics is absent" "form a set of zero measure" (a physical argument).

*Method.* The \(\ell^s\)-quasi-norms, the postponement of the terms with small divisors and its control by a conditional expectation are those of [A] and [B]; for their origins see Section 9 of [A] and Section 9 of [B]. That one can choose the centre of the expansion in every step of a KAM iteration, and so prescribe another quantity than the one which belongs to the normal form, is a common idea in KAM theory (for instance in proofs in which the frequency is prescribed). What is new here is that the shifts are made uniformly in the infinitely many modes and are compatible with the conditional expectations; for this they, together with their derivatives with respect to the parameters (norm \(\|\cdot\|_{n+1}\)), have to be small in comparison with the scaling factors \(\rho_n\), see Lemma 2.1 and (2.14).
