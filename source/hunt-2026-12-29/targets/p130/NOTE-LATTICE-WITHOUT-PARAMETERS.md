*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` and `NOTE-GIVEN-DATUM.md` in this folder. Two other AI agents, who had no part in writing it, audited it (`AUDIT-LATTICE-A.md`: Sections 0, 1, 2, 3.1 and 4 to 7; `AUDIT-LATTICE-B.md`: Sections 3 and 4.1) and found no mathematical error. Their corrections are made in this version. They concern Section 7 (several papers are added, one of which limits a claim of novelty, and what could not be verified about one article is left out), the words "\(\varepsilon\) small", which were missing in Lemma 3, and wording and explanations; no theorem has changed. It is not refereed, and no human has checked it. sha256 of the version that was audited: 0a529255305656983dbcd6d4c07400460bae88bc4eee06729b20b13577f0c18c.*

# Lattice systems without random parameters: tori of full dimension through most initial data of polynomial decay, and the critical power

## 0. Summary

In [A] and [D] the frequencies of the linear part are random, and the statements are made for most of their values. Here *the system is fixed and contains no parameters at all*:

\[ H=\sum_{j\in\mathbb Z^d}\bigl(V_j|q_j|^2+\tfrac12b_j|q_j|^4\bigr)+P(q,\bar q),\qquad\mathrm i\dot q_j=\partial H/\partial\bar q_j, \]

with *arbitrary* real numbers \(V_j\) (for instance \(V_j=0\) for all \(j\), when the linear part is completely resonant), \(1\le|b_j|\le b_*\), and a polynomial coupling \(P\) of finite range which contains only terms of degree at least \(2r+2\ge5\).

* **Theorem 1.** Let \(M>\frac{2d}{r-1}\) and \(q_j^0=A^{1/2}w_j^{-M/2}x_j\), \(w_j=\max(1,|j|)\), with independent standard complex Gaussian variables \(x_j\) (or \(x_j\) uniformly distributed on an annulus). For small \(A\) the solution with the initial value \(q^0\) lies, with probability at least \(1-CA^c\), on an invariant torus of full dimension. It is almost periodic in time, and the sum over all sites \(j\) of \(\sup_t\bigl||q_j(t)|^2/|q_j^0|^2-1\bigr|\) is at most \(A^c\). The constants do not depend on \(V\).
* **Theorem 2** is a general version for independent actions in given intervals.
* **Proposition 1.** The power \(\frac{2d}{r-1}\) is sharp in Theorem 1 for integers \(r\ge2\): for \(V=0\), \(b_j=1\) and a special \(P\), if \(0<M\le\frac{2d}{r-1}\), then almost surely there are infinitely many pairs of neighbouring sites whose relative phase is locked for all times, and the solution lies on no torus of the kind described in Theorem 1. For \(r=1\) (quartic coupling) this happens for every \(M>0\).

The idea is simple. The parameters are the initial actions themselves: we expand the fixed Hamiltonian at the point \(|q_j|^2=\xi_j\), and \(b_j\xi_j\) plays the part of the random frequency. Different values of \(\xi\) give different coordinates for one and the same system. Therefore a KAM theorem which provides, for most values of the parameter, an invariant torus *through a prescribed point* (here: the point with the actions \(\xi_j\) and with given angles), as Theorem 3 of [D], is at once a statement on most points of the phase space. No estimate of the union of the tori is needed. What has to be done is to choose the scales at every site such that the coupling, the twist and the small divisors, all of which tend to zero for \(|j|\to\infty\), are in the right order.

**Conventions.** [A] is `RESULT.md` with its list `CORRECTIONS.md`, [B] is `NOTE-NLS-RANDOM-POTENTIAL.md`, [D] is `NOTE-GIVEN-DATUM.md`; all are in this folder. The proof uses Theorem 3 of [D] and Section 2 of [A] (the quasi-norms of Sections 2.2, 2.3 and Lemmas 1, 2); both are quoted in Section 3. Everything else is proved here. \(C\) denotes constants which may change from line to line. Some letters have two meanings: \(K\) is the embedding of the torus in Theorems 1, 2 and in Sections 2.3, 3.10, 4, but the order of the normal form in Sections 3.3–3.9; \(S\) is the sum in (1.3) in Section 2, a translation in Sections 3.9, 3.10, and a function in Section 5; \(b_j\) is the coefficient in (1.1), but \(a_k,b_k\) with quasi-norms (Sections 3.7, 3.9, 3.10) are the components of a transformation; \(\mu_j\) is a number, but \(\mu\) without index is a multi-index; \(n_j\) is the number of the parts of an edge in Section 3.3, but the exponent \(a_j+a_j'\) in the proof of Lemma 1(a); \(G\) is the number in (3.2), but a series or a function in Lemma 1(b), in (3.11), in (3.13) and in the part (H2), (H3) of Section 3.9; \(X\), with or without an index, has different meanings in Sections 3.4, 3.5, 4.1, 4.2 and 5; \(\delta\) is a loss of width in Sections 3.4, 3.7 and 3.9 and has other meanings in Sections 4.2 and 5; in Section 5 \(a,b\) are the two components of a solution at a pair of sites; and \(e^\gamma\) as an index of \(|||\cdot|||\) is the family \((e_k^\gamma)\), not a power of Euler's number.

## 1. Setting and results

### 1.1 The systems

Let \(J=\mathbb Z^d\), \(d\ge1\), \(|j|=\max_a|j_a|\), \(w_j=\max(1,|j|)\), \(B(x,R)=\{j\in J:|j-x|\le R\}\). Let \(2r\in\{3,4,5,\dots\}\), \(R,D\in\mathbb N\), \(D\ge2r+2\), \(b_*\ge1\). As in [A] and [D] let \(\mathcal P=\mathcal P(d,r,R,D)\) be the set of the formal sums \(P=\sum_{x\in J}P_x\), where \(P_x\) is a real valued polynomial in \(q_j,\bar q_j\), \(j\in B(x,R)\), of degree at most \(D\), without terms of degree less than \(2r+2\), and with coefficients of modulus at most \(1\). Let \(V,b\in\mathbb R^J\), \(V\) arbitrary, \(1\le|b_j|\le b_*\) for all \(j\). The system is

\[ \mathrm i\,\dot q_j=V_jq_j+b_j|q_j|^2q_j+\frac{\partial P}{\partial\bar q_j}(q,\bar q)\qquad(j\in J). \tag{1.1}\]

A solution is a function with values in \(\mathbb C^J\) whose components are \(C^1\) and satisfy (1.1). There is no linear coupling between the sites.

*The normalisation is no restriction for small data.* If only \(b_0\le|b_j|\le b_1\) with \(b_0>0\), and if the coefficients of \(P\) are bounded by \(c_P\), let \(0<\lambda\le\min(1,b_0/c_P)\), \(q=\lambda\tilde q\), \(\tilde t=b_0\lambda^2t\). The system for \(\tilde q(\tilde t)\) has the form (1.1) with \(V_j/(b_0\lambda^2)\), \(b_j/b_0\) and \(\sum_n\lambda^{n-4}b_0^{-1}P^{(n)}\) in place of \(V_j\), \(b_j\), \(P\), where \(P^{(n)}\) is the part of degree \(n\ge5\). As the results are uniform in \(V\), nothing is lost.

*Example.* \(d=1\), \(V=0\), \(b_j=1\), \(P=\frac19\sum_j|q_{j+1}-q_j|^6\) (\(r=2\)): a translation invariant chain of anharmonic oscillators.

### 1.2 Most initial data

\(\mathbb T=\mathbb R/2\pi\mathbb Z\); \(\mathbb T^J\) and \(\mathbb C^J\) carry the product topology; \(\mathbb Z^J_{\rm fin}\) is the set of the finitely supported \(l\in\mathbb Z^J\), \(|l|=\sum_j|l_j|\). Let \(x_j\) (\(j\in J\)) be independent complex random variables, which are either

* (G) all standard complex Gaussian variables (with the density \(\pi^{-1}e^{-|x|^2}\)), or
* (U) all uniformly distributed with respect to the area on the annulus \(\frac12\le|x|^2\le1\).

Let \(\mathbf m\) be the law of \(x=(x_j)\) on \(\mathbb C^J\). For \(A,M>0\) let

\[ q_j^0=A^{1/2}w_j^{-M/2}x_j\qquad(j\in J). \tag{1.2}\]

**Theorem 1.** *Let \(d,r,R,D,b_*\) be as above and \(M>\frac{2d}{r-1}\). There are \(C\ge1\) and \(c,A_0\in(0,1)\), which depend only on \(d,r,R,D,b_*,M\), with the following property. Let \(V\in\mathbb R^J\), \(1\le|b_j|\le b_*\), \(P\in\mathcal P\) and \(0<A\le A_0\). For all \(x\) outside of a set of \(\mathbf m\)-measure at most \(CA^c\) we have \(q_j^0\ne0\) for all \(j\), and there are \(\omega\in\mathbb R^J\), \(\mathsf x\in\mathbb T^J\) and functions \(g_j:\mathbb T^J\to\mathbb C\), for which the map*

\[ K:\mathbb T^J\to\mathbb C^J,\qquad K_j(\theta)=|q_j^0|\,e^{-\mathrm i\theta_j}\bigl(1+g_j(\theta)\bigr), \]

*satisfies:*

*(i) for every \(\theta\in\mathbb T^J\) the function \(t\mapsto K(\theta+t\omega)\), \(t\in\mathbb R\), is a solution of (1.1), and \(K(\mathsf x)=q^0\). So \(q(t)=K(\mathsf x+t\omega)\) is the solution with the initial value \(q^0\); it is the only one among the functions which are bounded in \(j\), locally uniformly in \(t\);*

*(ii) \(l\cdot\omega\ne0\) for all \(l\in\mathbb Z^J_{\rm fin}\setminus\{0\}\), and*

\[ \sum_{j\in J}\frac{\bigl|\omega_j-V_j-b_j|q_j^0|^2\bigr|}{|q_j^0|^2}\le A^c; \]

*(iii) \(g_j(\theta)=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}\), \(l\in\mathbb Z^J_{\rm fin}\), with \(\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le A^c\), and*

\[ \sum_{j\in J}\ \sup_{\theta\in\mathbb T^J}\Bigl|\frac{|K_j(\theta)|^2}{|q_j^0|^2}-1\Bigr|\le A^c; \]

*(iv) \(K\) is continuous and injective. So \(K(\mathbb T^J)\) is a compact invariant set which is homeomorphic to \(\mathbb T^J\), and each orbit in it is dense in it;*

*(v) every component of \(t\mapsto K(\theta+t\omega)\) is an almost periodic function. If \(\sup_j|V_j|<\infty\), it extends to a bounded holomorphic function in a strip \(|\mathrm{Im}\,t|<a\), where \(a>0\) depends only on \(\sup_j|V_j|\) and \(b_*\).*

*Comments.* 1. If \(q^0\) is a datum as in the theorem, then for every weight \(\varrho_j\ge0\)

\[ \Bigl|\sum_j\varrho_j|q_j(t)|^2-\sum_j\varrho_j|q_j^0|^2\Bigr|\le A^c\sum_j\varrho_j|q_j^0|^2\qquad\text{for all }t\in\mathbb R, \]

whenever the last sum is finite. So there is no transport to infinity, although neither disorder nor a non-resonant linear part is assumed: the frequencies are detuned by the amplitudes only.

2. By the lemma of Borel and Cantelli the statement holds for \(\mathbf m\)-almost every \(x\) and all amplitudes \(A=2^{-i}\) with \(i\ge i_0(x)\).

3. If \(r>3\), then powers \(M\in(\frac{2d}{r-1},d]\) are admitted. For these \(\sum_j|q_j^0|^2=\infty\) almost surely.

### 1.3 Independent actions in given intervals

For every \(j\in J\) let an interval \([\xi_j^-,\xi_j^+]\) be given, \(\xi_j^+=\xi_j^-+\Delta_j\), \(0<\Delta_j\le\xi_j^-\). Let

\[ \overline\xi_j=\sup_{i\in J}2^{-|i-j|}\xi_i^+,\qquad\underline\xi_j=\inf_{i\in J}2^{|i-j|}\Delta_i . \]

So \(\underline\xi_j\le\Delta_j\le\xi_j^-<\xi_j^+\le\overline\xi_j\). Let \(\kappa\in(0,\frac14]\), \(0<\varsigma<r-1\), \(0<\varepsilon\le1\), and assume

\[ \sum_{j\in J}\Bigl(\frac{\overline\xi_j^{\,r+1}}{\underline\xi_j^{\,2+\varsigma}}\Bigr)^{\frac12-\kappa}\le\varepsilon . \tag{1.3}\]

(In particular \(0<\underline\xi_j\), \(\overline\xi_j<\infty\).) Let \(\xi_j\) \((j\in J)\) be independent real random variables. The law of \(\xi_j\) has a density \(\rho_j\) on \([\xi_j^-,\xi_j^+]\), and with a constant \(C_2\ge0\)

\[ \rho_j(x)\le e^{C_2|x-x'|/\Delta_j}\rho_j(x')\qquad(x,x'\in[\xi_j^-,\xi_j^+]). \tag{1.4}\]

For the uniform distribution \(C_2=0\). \(\mathbb P\) is the law of \(\xi=(\xi_j)\). Put

\[ \mu_j=\Bigl(\frac{\overline\xi_j^{\,r+1}}{\underline\xi_j^{\,2}}\Bigr)^{\frac{1-\kappa}2}. \tag{1.5}\]

**Theorem 2.** *Let \(d,r,R,D,b_*,\kappa,\varsigma,C_2\) be given. There are \(C\ge1\) and \(\varepsilon_0\in(0,1)\), which depend only on these numbers, with the following property. Let \(0<\varepsilon\le\varepsilon_0\), \(V\in\mathbb R^J\), \(1\le|b_j|\le b_*\), \(P\in\mathcal P\), let (1.3), (1.4) be satisfied, and let \(\theta^0\in\mathbb R^J\). There is a Borel set \(\mathcal G\subset\prod_j[\xi_j^-,\xi_j^+]\) with \(\mathbb P(\mathcal G)\ge1-C\varepsilon^{\kappa/200}\), such that for every \(\xi\in\mathcal G\) the initial value*

\[ q_j^0=\xi_j^{1/2}e^{-\mathrm i\theta_j^0}\qquad(j\in J) \]

*has the properties (i)–(v) of Theorem 1, where the estimates in (ii) and (iii) are replaced by*

\[ |\omega_j-V_j-b_j\xi_j|\le C\mu_j\underline\xi_j,\qquad\sup_\theta\bigl||K_j(\theta)|^2-\xi_j\bigr|\le\mu_j\underline\xi_j,\qquad\sum_l|g_{j,l}|e^{|l|/2}\le C\varepsilon^{\kappa/5}\qquad(j\in J). \tag{1.6}\]

*Moreover \(\sum_j\mu_j\le\varepsilon\).*

As \(\underline\xi_j\le\xi_j\), the relative errors in the first two estimates are at most \(C\mu_j\) and \(\mu_j\), and their sums over \(j\) are at most \(C\varepsilon\). The number \(\mu_j\) is, up to the small loss in the exponent, the square root of the ratio of the coupling \(\overline\xi_j^{\,r+1}\) to the energy \(\underline\xi_j^{\,2}\) of the twist at the site \(j\). It is the size of the relative width of the resonances at this site, and its sum over \(j\) bounds their total probability.

### 1.4 The critical power

**Proposition 1.** *Let \(r\ge1\) be an integer, \(J_0=\{i\in\mathbb Z^d:i_1\text{ even}\}\), \(i'=i+e_1\) with the first unit vector \(e_1\), \(V_j=0\), \(b_j=1\) for all \(j\), and*

\[ P(q,\bar q)=2^{-r}\sum_{i\in J_0}\bigl(|q_i|^2+|q_{i'}|^2\bigr)^r\bigl(q_i\bar q_{i'}+\bar q_iq_{i'}\bigr). \tag{1.7}\]

*Let \(0<M\le\frac{2d}{r-1}\) (any \(M>0\), if \(r=1\)), let \(A>0\), and let \(q^0\) be given by (1.2) with (G) or (U). Then the following is true for \(\mathbf m\)-almost every \(x\).*

*(a) There are infinitely many \(i\in J_0\) for which the solution with the initial value \(q^0\) satisfies \(\mathrm{Re}\,(q_i(t)\bar q_{i'}(t))<0\) for all \(t\in\mathbb R\).*

*(b) There are no \(\omega\in\mathbb R^J\), \(\mathsf x\in\mathbb T^J\), \(g_j:\mathbb T^J\to\mathbb C\) with \(\sup|g_j|<1\) and \(\omega_i\ne\omega_{i'}\) \((i\in J_0)\), such that this solution is \(q_j(t)=|q_j^0|e^{-\mathrm i(\mathsf x_j+t\omega_j)}(1+g_j(\mathsf x+t\omega))\) for all \(j\in J\) and \(t\in\mathbb R\).*

\(P\) belongs to \(\mathcal P(d,r,1,2r+2)\) (with the obvious extension of the definition to \(r=1\)). For \(r\ge2\) and \(M>\frac{2d}{r-1}\) Theorem 1 applies to this system. So in the class of all systems (1.1) the power \(\frac{2d}{r-1}\) in Theorem 1 cannot be replaced by a smaller one, if \(r\ge2\) is an integer, and the condition \(r>1\) cannot be omitted. The system of Proposition 1 consists of uncoupled pairs of sites and is integrable. The proposition does not say that its solutions are not almost periodic. It says that infinitely many pairs perform librations and not rotations, so that the solution does not lie on a torus which is a small deformation of an unperturbed torus \(\{|q_j|^2=\text{const}\}\). (The proof of (b) works without change if the factors \(|q_j^0|\) in (b) are replaced by arbitrary numbers \(r_j>0\).)

## 2. Theorem 2 implies Theorem 1

### 2.1 Exponents and cells

Let \(M>\frac{2d}{r-1}\). In this section \(C\) depends only on \(d,r,R,D,b_*,M\). For small \(\kappa>0\) the number \(\varsigma=2\kappa\) satisfies \(\varsigma<r-1\) and

\[ M(r-1-\varsigma)(\tfrac12-\kappa)>d,\qquad(2+\varsigma)(\tfrac12-\kappa)=(1+\kappa)(1-2\kappa)<1 . \tag{2.1}\]

We fix such a \(\kappa\in(0,\frac14]\), depending only on \(d,r,M\), and put

\[ \gamma=(r-1-\varsigma)(\tfrac12-\kappa)>0,\qquad\varepsilon=A^{\gamma/2},\qquad a_j=Aw_j^{-M}. \]

Let \(u_j=|x_j|^2\) and \(x_j=u_j^{1/2}e^{-\mathrm i\theta^0_j}\). The \(u_j\), \(\theta_j^0\) \((j\in J)\) are independent, the \(\theta_j^0\) are uniformly distributed on \(\mathbb T\), and \(u_j\) has the density \(e^{-u}\) on \((0,\infty)\) in the case (G), and is uniformly distributed on \([\frac12,1]\) in the case (U). We have \(q_j^0=\xi_j^{1/2}e^{-\mathrm i\theta_j^0}\) with \(\xi_j=a_ju_j\).

*Cells.* In the case (G) divide \((0,\infty)\) into the intervals \([2^{-k-1},2^{-k}]\), \(k\ge0\), and \([k,k+1]\), \(k\ge1\). In the case (U) there is only the interval \([\frac12,1]\). Let \([c_j^-,c_j^+]\) be the interval which contains \(u_j\) (it is unique with probability one). In all cases

\[ c_j^+-c_j^-\le c_j^-,\qquad c_j^+-c_j^-\le1,\qquad c_j^+\le2u_j,\qquad c_j^+-c_j^-\ge\tfrac12\min(1,u_j). \]

Put \(\xi_j^\pm=a_jc_j^\pm\), \(\Delta_j=\xi_j^+-\xi_j^-\); then \(\Delta_j\le\xi_j^-\). Given the cells of all sites, the \(\xi_j\) are independent, and \(\xi_j\) has a density on \([\xi_j^-,\xi_j^+]\) which is constant in the case (U) and proportional to \(e^{-x/a_j}\) in the case (G). As \(1/a_j\le1/\Delta_j\), (1.4) holds with \(C_2=1\).

### 2.2 The probability of (1.3)

Let \(S\) be the left hand side of (1.3) for these intervals, a random variable with values in \([0,\infty]\). *We claim that \(\mathbb E\,S\le CA^\gamma\).*

As \(w_j\le w_i+|i-j|\le(1+|i-j|)w_i\), we have \(a_i\le(1+|i-j|)^Ma_j\le C2^{|i-j|/2}a_j\) for all \(i,j\). Let

\[ U_j=\sup_{i\in J}2^{-|i-j|/2}(1+u_i),\qquad U_j'=\sup_{i\in J}2^{-|i-j|/2}(1+u_i^{-1}). \]

Then

\[ \overline\xi_j=\sup_i2^{-|i-j|}a_ic_i^+\le Ca_jU_j,\qquad\underline\xi_j=\inf_i2^{|i-j|}a_i(c_i^+-c_i^-)\ge C^{-1}a_j\inf_i2^{|i-j|/2}\min(1,u_i)\ge\frac{a_j}{CU_j'} . \]

Therefore the term with the index \(j\) in \(S\) is at most \(Ca_j^\gamma U_j^{(r+1)(1/2-\kappa)}U_j'^{\,(2+\varsigma)(1/2-\kappa)}\). By (2.1) there is \(p>1\) with \(p(2+\varsigma)(\frac12-\kappa)<1\). For \(0<\beta<1\) and \(\beta'>0\) we have

\[ \mathbb E\,U_j'^{\,\beta}\le\sum_i2^{-\beta|i-j|/2}\,\mathbb E(1+u_i^{-1})^\beta\le C(\beta),\qquad\mathbb E\,U_j^{\beta'}\le\sum_i2^{-\beta'|i-j|/2}\,\mathbb E(1+u_i)^{\beta'}\le C(\beta'), \]

because the density of \(u_i\) is bounded and \(u_i\) has all moments. Hölder's inequality with the exponents \(p\) and \(p/(p-1)\) gives \(\mathbb E S\le C\sum_ja_j^\gamma=CA^\gamma\sum_jw_j^{-M\gamma}\le CA^\gamma\), since \(M\gamma>d\) by (2.1). This proves the claim. By Markov's inequality

\[ \mathbb P(S>\varepsilon)\le CA^{\gamma/2}. \tag{2.2}\]

### 2.3 Measurability

Let \(0<A<1\), \(c\in(0,1)\) with \(A^c\le\frac1{10}\), and let \(\mathcal A\) be the set of all \(x\in\mathbb C^J\) with \(x_j\ne0\) for all \(j\) and \(\sup_j|q_j^0|\le1\), for which there are \(\omega\in\mathbb R^J\), \(\mathsf x\in\mathbb T^J\), \(g=(g_{j,l})\) such that \(K(\mathsf x)=q^0\), \(t\mapsto K(\theta+t\omega)\) is a solution of (1.1) for all \(\theta\in\mathbb T^J\), \(l\cdot\omega\ne0\) for \(l\ne0\), and the inequalities in (ii) and (iii) of Theorem 1 hold. *\(\mathcal A\) is measurable with respect to the completion of \(\mathbf m\).* Indeed, for \(g\) we take the countable product over \(j\) of the separable Banach spaces with the norms \(\sum_l|g_{j,l}|e^{|l|/2}\). By continuity it is sufficient to demand the integrated equations for a countable dense set of \((\theta,t)\), and to take the suprema in (iii) over a countable dense set. So all conditions define a Borel set in the Polish space of all \((x,\omega,\mathsf x,g)\). \(\mathcal A\) is its projection, hence an analytic set, and therefore measurable with respect to the completion of every Borel probability measure on \(\mathbb C^J\).

*For \(x\in\mathcal A\) all assertions (i)–(v) of Theorem 1 are true.* This is shown in Section 4.2, where only the properties which define \(\mathcal A\) are used for the uniqueness in (i) and for (iv), (v).

### 2.4 Conclusion

Let \(A\) be so small that \(\varepsilon=A^{\gamma/2}\le\varepsilon_0\), with the number \(\varepsilon_0\) of Theorem 2 for \(\kappa,\varsigma\) and \(C_2=1\). Let the cells be such that \(S\le\varepsilon\), and let \(\theta^0\) be given. By Theorem 2 the point \(q^0\) has, with the conditional probability at least \(1-C\varepsilon^{\kappa/200}\), the properties (i)–(v) with (1.6). In (ii) and (iii) the sums are at most \(C\sum_j\mu_j\le C\varepsilon\), and \(\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le C\varepsilon^{\kappa/5}\). Let \(c=\min(\frac12,\gamma\kappa/400)\). For small \(A\) we have \(A^c\le\frac1{10}\), \(C\varepsilon^{\kappa/5}\le A^c\) and \(C\varepsilon\le A^c\). Moreover \(|q_j^0|^2\le\overline\xi_j\le1\) (see (3.1)). So \(x\in\mathcal A\). (The set \(\mathcal G\) of Theorem 2 depends on the cells and on \(\theta^0\), but no measurability in these variables is needed. \(\mathcal A\) is one fixed set; it differs from a Borel set by a null set. The conditional law of \(x\) for given cells and given \(\theta^0\) is the product law of Section 2.1, which is defined for every sequence of cells.) By Fubini's theorem, first for given cells and given \(\theta^0\), and by (2.2)

\[ \mathbf m(\mathcal A^c)\le CA^{\gamma/2}+C\varepsilon^{\kappa/200}\le CA^c. \]

This is Theorem 1. ∎

## 3. The lattice in a finite volume

In this section and in the next one the assumptions of Theorem 2 hold. \(C\) denotes constants which depend only on \(d,r,R,D,b_*,\kappa,\varsigma,C_2\), and "\(\varepsilon\) small" means \(0<\varepsilon\le\varepsilon_0\) with \(\varepsilon_0\) depending only on these numbers.

### 3.1 The scales

For \(j\in J\) let

\[ e_j=\overline\xi_j^{\,r+1}\,\underline\xi_j^{-2},\qquad\mu_j=e_j^{(1-\kappa)/2},\qquad\nu_j=\mu_j\,\underline\xi_j,\qquad I_j=e_j^{\kappa/4}\,\nu_j . \]

*We have*

\[ 0<\underline\xi_j\le\Delta_j\le\xi_j^-<\xi_j^+\le\overline\xi_j\le1,\qquad e_j\le\varepsilon^2,\qquad e_j\le\underline\xi_j^{\,\varsigma},\qquad\sum_je_j^{\frac12-\kappa}\le\varepsilon,\qquad\sum_j\mu_j\le\varepsilon . \tag{3.1}\]

Indeed, by (1.3) every number \(\overline\xi_j^{\,r+1}/\underline\xi_j^{\,2+\varsigma}\) is at most \(\varepsilon^{1/(1/2-\kappa)}\le\varepsilon^2\le1\). So \(\overline\xi_j^{\,r+1}\le\underline\xi_j^{\,2+\varsigma}\le\overline\xi_j^{\,2+\varsigma}\), and since \(r+1>2+\varsigma\), this is possible only for \(\overline\xi_j\le1\). Then \(e_j=\underline\xi_j^{\,\varsigma}\,\overline\xi_j^{\,r+1}/\underline\xi_j^{\,2+\varsigma}\) gives the next three statements, and \(\mu_j=e_j^{1/2-\kappa}e_j^{\kappa/2}\le e_j^{1/2-\kappa}\) the last one. In particular \(\mu_j,\nu_j,I_j\le\varepsilon\le1\), and \(e_j,\mu_j,\nu_j,I_j\to0\) for \(|j|\to\infty\).

By definition \(\overline\xi_i\le2^{|i-j|}\overline\xi_j\) and \(\underline\xi_i\le2^{|i-j|}\underline\xi_j\). So the quotients of neighbouring members of each of the sequences \(\overline\xi,\underline\xi,e,\mu,\nu,I\) are bounded: with a number \(G\) which depends only on \(r\)

\[ h_i\le G^{|i-j|}h_j\qquad\text{for }h=\overline\xi,\underline\xi,e,\mu,\nu,I,\quad i,j\in J. \tag{3.2}\]

*The order of the scales.* As \(\mu_j^2=e_j^{1-\kappa}\),

\[ \overline\xi_j^{\,r+1}=e_j\,\underline\xi_j^{\,2}=e_j\mu_j^{-2}\nu_j^2=e_j^{\kappa}\nu_j^2=e_j^{3\kappa/4}\,\nu_jI_j,\qquad I_j=e_j^{\kappa/4}\nu_j. \tag{3.3}\]

\(\nu_j\) will be the lower bound for the divisors at the site \(j\), and \(I_j\) the unit of the action variable. The first formula says that the coupling at the site \(j\), divided by \(I_j\), is smaller than the divisors by the factor \(e_j^{3\kappa/4}\). The second one says the same, with the factor \(e_j^{\kappa/4}\), for the twist term \(\frac12b_jI_j^2y_j^2\). And the probability that a divisor at the site \(j\) is smaller than \(\nu_j\) will be at most of the order \(\nu_j/\underline\xi_j=\mu_j\), which has a small sum.

### 3.2 Coordinates

Let \(\Lambda=\Lambda_N=\{j\in J:|j|\le N\}\), \(P^{(N)}=\sum_{x:B(x,R)\subset\Lambda}P_x\) and \(H^{(N)}=\sum_{j\in\Lambda}(V_j|q_j|^2+\frac12b_j|q_j|^4)+P^{(N)}\) on \(\mathbb C^\Lambda\). The parameters are the numbers

\[ v_j=b_j\xi_j\in b_j[\xi_j^-,\xi_j^+]\qquad(j\in\Lambda). \]

Let \(\mathcal Q_N\) be the box of all these \(v\). Its edges have the lengths \(|b_j|\Delta_j\ge\underline\xi_j\). For given \(v\) we introduce coordinates \((\theta,y)\) by

\[ q_j=(\xi_j+I_jy_j)^{1/2}e^{-\mathrm i\theta_j}\qquad(j\in\Lambda),\qquad\xi_j=v_j/b_j . \tag{3.4}\]

As \(I_j\le\varepsilon\,\xi_j^-\), this makes sense for \(|y_j|\le e^2\) if \(\varepsilon\) is small. With \(\mathcal J_j=|q_j|^2\) the equations \(\mathrm i\dot q_j=\partial H^{(N)}/\partial\bar q_j\) are \(\dot\theta_j=\partial H^{(N)}/\partial\mathcal J_j\), \(\dot{\mathcal J}_j=-\partial H^{(N)}/\partial\theta_j\). So in the coordinates (3.4) they are

\[ \dot\theta_k=I_k^{-1}\partial_{y_k}H,\qquad\dot y_k=-I_k^{-1}\partial_{\theta_k}H\qquad(k\in\Lambda), \tag{3.5}\]

where \(H\) is \(H^{(N)}\) as a function of \((\theta,y)\). Up to a constant (a function of \(v\)) we have, by \(\frac12b_j(\xi_j+I_jy_j)^2=\frac12b_j\xi_j^2+v_jI_jy_j+\frac12b_jI_j^2y_j^2\),

\[ H_*=N_0+P_*,\qquad N_0=\sum_{j\in\Lambda}(V_j+v_j)I_jy_j,\qquad P_*=\tfrac12\sum_{j\in\Lambda}b_jI_j^2y_j^2+P^{(N)}. \]

*The given point.* Let \(\theta^0\) be as in Theorem 2. For every \(v\in\mathcal Q_N\) the point with the components \(q_j^0=\xi_j^{1/2}e^{-\mathrm i\theta_j^0}\), \(j\in\Lambda\), has the coordinates \((\theta^0,0)\).

For all \(v\) we consider the same Hamiltonian system, but in coordinates which depend on \(v\). The parameter \(v\) says where the origin \(y=0\) lies. So a torus through the point \((\theta^0,0)\) for most \(v\) is the same as a torus through most of the points with the angles \(\theta^0\).

### 3.3 Boxes of the parameters

Let \(s=\frac1{10}\), \(L_1=\max(2R,D)\), let \(K\) be the smallest integer with

\[ \frac{(K+1)\kappa}{40}\ge\frac2\varsigma+12, \tag{3.6}\]

\(L=KL_1\), and let \(\beta_1\in(0,\frac12]\) be such that \(L\beta_1\le1\) and \(L\beta_1^se^{2s}\le\frac12\). Let \(\tau_j=|b_j|\Delta_j/(2n_j)\), where \(n_j\) is the smallest positive integer for which \(\tau_j\le\beta_1\nu_j\). As \(\frac12|b_j|\Delta_j\ge\frac12\underline\xi_j\ge\beta_1\nu_j\), we have

\[ \tfrac12\beta_1\nu_j\le\tau_j\le\beta_1\nu_j. \tag{3.7}\]

Let \(m_0=\lfloor\frac\kappa{10}\log_2\frac1\varepsilon\rfloor\) and \(g_{0,j}=2^{-m_0}/\tau_j\). Then \(\varepsilon^{\kappa/10}\le2^{-m_0}\le2\varepsilon^{\kappa/10}\), and, since \(\tau_j\le\nu_j\le\varepsilon\),

\[ g_{0,j}\ge1,\qquad g_{0,j}\le C\varepsilon^{\kappa/10}\nu_j^{-1}\le C\nu_j^{-1},\qquad g_{0,i}/g_{0,j}=\tau_j/\tau_i\le2G^{|i-j|}. \tag{3.8}\]

Divide each edge \(b_j[\xi_j^-,\xi_j^+]\) of \(\mathcal Q_N\) into \(n_j\) intervals of the length \(2\tau_j\). The products of these intervals are boxes \(B_0\subset\mathcal Q_N\). (The points which belong to more than one box form a null set; they are removed from all sets of good parameters.) On a box \(B_0\) with the centre \(v^0\) we write, with \(\xi_j^0=v_j^0/b_j\),

\[ v_j=v_j^0+\tau_j\eta_j,\qquad\xi_j=\xi_j^0+b_j^{-1}\tau_j\eta_j,\qquad\eta\in[-1,1]^\Lambda. \tag{3.9}\]

The numbers \(K,L,\beta_1,m_0\) and \(e_j,\mu_j,\nu_j,I_j,\tau_j,n_j\) depend only on the intervals \([\xi_i^-,\xi_i^+]\), \(i\in J\), on \(\varepsilon\), on \(|b_j|\) and on \(r,R,D,\kappa,\varsigma\). They depend neither on \(N\) nor on \(v\) nor on \(\theta^0\). From now on \(\varepsilon\) is small in the sense explained at the beginning of this section.

### 3.4 Functions of finite range

We use series in \((\theta,y,\eta)\). For \(\lambda=(l,m,\alpha)\in\mathbb Z^\Lambda\times\mathbb N_0^\Lambda\times\mathbb N_0^\Lambda\) let \(e_\lambda=e^{\mathrm il\cdot\theta}y^m\eta^\alpha\), \(|\lambda|=|l|+|m|+|\alpha|\), \(\operatorname{supp}\lambda=\{j:(l_j,m_j,\alpha_j)\ne0\}\), and \(\lambda\ni k\) means \(k\in\operatorname{supp}\lambda\). For \(\ell\in\mathbb N\) let \(\mathcal F_\ell\) be the set of the series \(F=\sum_\lambda F_\lambda e_\lambda\) such that \(|l|\le\ell\) and \(\operatorname{diam}\operatorname{supp}\lambda\le\ell\) if \(F_\lambda\ne0\). For a family \(h=(h_k)_{k\in\Lambda}\) of positive numbers and \(0\le\sigma\le2\) let

\[ N_{k,\sigma}(F)=I_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^se^{s\sigma|\lambda|},\qquad|||F|||_{h,\sigma}=\sup_{k\in\Lambda}h_k^{-s}N_{k,\sigma}(F). \]

We use only the families \(h=\nu e^\gamma=(\nu_ke_k^\gamma)\) and \(h=e^\gamma=(e_k^\gamma)\) with \(0\le\gamma\le\gamma_*\), where \(\gamma_*\) depends only on \(\kappa\) and \(K\) (one can take \(\gamma_*=(K^2+K+1)\kappa/4\)). By (3.2) they satisfy \(h_i\le C^{|i-j|}h_j\). As \(e_k\le1\), \(|||F|||_{h,\sigma}\) does not increase if \(\gamma\) is made smaller.

**Lemma 1.** *(a) Let \(\varepsilon\) be small. On every box \(B_0\), with (3.9), \(P_*\in\mathcal F_{L_1}\) and \(|||P_*|||_{\nu e^{\kappa/4},2}\le C\).*

*(b) Let \(F\in\mathcal F_\ell\), \(G\in\mathcal F_{\ell'}\), \(0<\delta\le1\), \(\delta\le\sigma\le2\). Then \(\{F,G\}\in\mathcal F_{\ell+\ell'}\), and \(|||\{F,G\}|||_{hh',\sigma-\delta}\le C'\delta^{-2}|||F|||_{h,\sigma}|||G|||_{h',\sigma}\), where \(C'\) depends only on \(d,\ell,\ell'\) and on the constants \(C\) in \(h_i\le C^{|i-j|}h_j\), \(h_i'\le C^{|i-j|}h_j'\).*

Here \(\{F,G\}=\sum_kI_k^{-1}(\partial_{\theta_k}F\,\partial_{y_k}G-\partial_{y_k}F\,\partial_{\theta_k}G)\), as in [A] and [D].

*Proof.* (a) Let \(k\in\Lambda\). The term \(\frac12b_kI_k^2y_k^2\) contributes at most \(I_k^{-s}(b_*I_k^2)^se^{4s}\le CI_k^s=C(\nu_ke_k^{\kappa/4})^s\) to \(N_{k,2}(P_*)\). To the part \(P^{(N)}\) only the \(P_x\) with \(|x-k|\le R\) contribute, and they contain only the variables \(q_j\) with \(|j-k|\le2R\). A monomial \(q^a\bar q^{a'}\) of \(P_x\) becomes, with \(n=a+a'\), \(2r+2\le|n|\le D\),

\[ \prod_j(\xi_j^0)^{n_j/2}\cdot e^{-\mathrm i(a-a')\cdot\theta}\cdot\prod_j(1+X_j)^{n_j/2},\qquad X_j=\frac{\tau_j}{b_j\xi_j^0}\,\eta_j+\frac{I_j}{\xi_j^0}\,y_j . \]

By (3.2) and \(\overline\xi_k\le1\) the first factor is at most \((2^{2R}\overline\xi_k)^{|n|/2}\le C\overline\xi_k^{\,r+1}=Ce_k^{3\kappa/4}\nu_kI_k\), see (3.3). The two coefficients of \(X_j\) have at most the modulus \(\nu_j/\underline\xi_j=\mu_j\le\varepsilon\). So for small \(\varepsilon\) the sum of their \(s\)-th powers, multiplied by \(e^{2s}\), is at most \(\frac12\), and the binomial series of \((1+X_j)^{n_j/2}\) has a sum of the \(s\)-th powers of its coefficients, weighted with \(e^{2s|\cdot|}\), which is at most \(\sum_{q\ge0}|\binom{n_j/2}q|^s2^{-q}\le C\). The number of the monomials and of the \(x\) is bounded. So \(P^{(N)}\) contributes at most \(C(\nu_ke_k^{3\kappa/4})^s\). The assertion on the range is clear.

(b) We have \(\{F,G\}=\sum_kI_k^{-1}\sum_{\lambda\ni k,\,\mu\ni k}\mathrm i(l_km_k'-m_kl_k')F_\lambda G_\mu\,y_k^{-1}e_{\lambda+\mu}\) with \(\lambda=(l,m,\alpha)\), \(\mu=(l',m',\alpha')\) (only terms with \(m_k+m_k'\ge1\) occur). The support of such a monomial is contained in \(\operatorname{supp}\lambda\cup\operatorname{supp}\mu\), and both sets contain \(k\); so its diameter is at most \(\ell+\ell'\). If it contains \(i\), then \(i\in\operatorname{supp}\lambda\), and then \(|i-k|\le\ell\), or \(i\in\operatorname{supp}\mu\), and then \(|i-k|\le\ell'\). As \(|l_km_k'-m_kl_k'|\le|\lambda||\mu|\) and \(n^s\le n\le\frac4\delta e^{s\delta n}\) for \(n\in\mathbb N\),

\[ N_{i,\sigma-\delta}(\{F,G\})\le\Bigl(\frac4\delta\Bigr)^2\Bigl[N_{i,\sigma}(F)\sum_{k:|k-i|\le\ell}N_{k,\sigma}(G)+N_{i,\sigma}(G)\sum_{k:|k-i|\le\ell'}N_{k,\sigma}(F)\Bigr]. \]

Now use \(h_k\le C^{|k-i|}h_i\) and the same for \(h'\). ∎

### 3.5 The first exclusion of parameters

For \(l\in\mathbb Z^\Lambda\setminus\{0\}\) let \(\nu(l)=\max_{j\in\operatorname{supp}l}\nu_j\), and let \(\mathcal G_N^1\) be the union of the boxes \(B_0\) for whose centre \(v^0\)

\[ |l\cdot(V+v^0)|\ge\nu(l)\qquad\text{for all }l\in\mathbb Z^\Lambda\setminus\{0\}\text{ with }|l|\le L,\ \operatorname{diam}\operatorname{supp}l\le L. \tag{3.10}\]

*We have \(\mathbb P(v\notin\mathcal G_N^1)\le C\varepsilon\).* Indeed, if (3.10) fails for the box of \(v\) and for \(l\), then \(|l\cdot(V+v)|\le\nu(l)+|l|\max_{\operatorname{supp}l}\tau_j\le(1+L\beta_1)\nu(l)\le2\nu(l)\). Let \(j\in\operatorname{supp}l\) be such that \(\nu(l)=\nu_j\), and fix all \(v_i\) with \(i\ne j\). The \(v_j\) in question lie in an interval of length at most \(4\nu_j\). By (1.4) \(\rho_j\le e^{C_2}/\Delta_j\), so the density of \(v_j=b_j\xi_j\) is at most \(e^{C_2}/(|b_j|\Delta_j)\le e^{C_2}/\underline\xi_j\). Therefore this event has a probability of at most \(4e^{C_2}\nu_j/\underline\xi_j=4e^{C_2}\mu_j\). The number of the \(l\) in (3.10) with \(j\in\operatorname{supp}l\) is bounded by a constant. So the probability is at most \(C\sum_j\mu_j\le C\varepsilon\).

**Lemma 2.** *Let \(B_0\subset\mathcal G^1_N\), \(0\le\sigma\le2\), and let \(Y\in\mathcal F_L\) contain only monomials with \(l\ne0\), \(|||Y|||_{\nu e^\gamma,\sigma}<\infty\). Then \(F=\sum_\lambda Y_\lambda e_\lambda/(\mathrm il\cdot(V+v))\), with (3.9), belongs to \(\mathcal F_L\), \(\sum_j(V_j+v_j)\partial_{\theta_j}F=Y\), and \(|||F|||_{e^\gamma,\sigma}\le C|||Y|||_{\nu e^\gamma,\sigma}\).*

*Proof.* \(l\cdot(V+v)=l\cdot(V+v^0)(1+X)\) with \(X=\sum_jl_j\tau_j\eta_j/(l\cdot(V+v^0))\). For \(j\in\operatorname{supp}l\) we have \(\tau_j\le\beta_1\nu_j\le\beta_1|l\cdot(V+v^0)|\), so the sum of the \(s\)-th powers of the coefficients of \(X\), multiplied by \(e^{s\sigma}\), is at most \(\sum_j|l_j|^s\beta_1^se^{2s}\le L\beta_1^se^{2s}\le\frac12\). Expanding \(1/(1+X)\) we see that \(e_\lambda/(l\cdot(V+v))\) is a series of monomials with the same \(l\), \(m\) and the same support as \(\lambda\), whose coefficients have a weighted \(\ell^s\)-sum of at most \(2|l\cdot(V+v^0)|^{-s}e^{s\sigma|\lambda|}\). If \(k\in\operatorname{supp}\lambda\) and \(j\in\operatorname{supp}l\), then \(|j-k|\le L\) and \(|l\cdot(V+v^0)|^{-1}\le\nu_j^{-1}\le C\nu_k^{-1}\). ∎

### 3.6 The normal form of finite order

Let \(\varphi_F^t\) be the flow of (3.5) for the Hamiltonian \(F\) (\(\eta\) is a parameter), and \(\mathrm{ad}_FG=\{G,F\}\). Wherever the flow is defined for \(0\le t\le1\), Taylor's formula in \(t\) gives

\[ G\circ\varphi_F^1=\sum_{n=0}^K\frac1{n!}\mathrm{ad}_F^nG+\int_0^1\frac{(1-t)^K}{K!}\,(\mathrm{ad}_F^{K+1}G)\circ\varphi_F^t\,dt. \tag{3.11}\]

**Lemma 3.** *Let \(\varepsilon\) be small, and let \(B_0\subset\mathcal G^1_N\). There are \(L'\) (depending only on \(K,L_1\); one can take \(L'=(K^2+K+1)L_1\)) and real \(F,Z,T',T''\in\mathcal F_{L'}\) such that \(Z\) contains only monomials with \(l=0\),*

\[ |||F|||_{e^{\kappa/4},3/2}\le C,\quad|||Z|||_{\nu e^{\kappa/4},3/2}\le C,\quad|||T'|||_{\nu e^{(K+1)\kappa/4},3/2}\le C,\quad|||T''|||_{\nu e^{(K+1)\kappa/4},3/2}\le C, \]

*and, wherever \(\varphi_F^t\), \(0\le t\le1\), is defined,*

\[ H_*\circ\varphi_F^1=N_0+Z+T'+\int_0^1\frac{(1-t)^K}{K!}\,T''\circ\varphi_F^t\,dt. \]

*Proof.* For \(p=1,\dots,K\) we define recursively

\[ Y^{(p)}=\sum_{n\ge2}\frac1{n!}\sum_{p_1+\dots+p_n=p}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}N_0+\sum_{n\ge0}\frac1{n!}\sum_{p_1+\dots+p_n=p-1}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}P_*, \]

\(p_i\ge1\) (finite sums in which only \(F^{(p')}\) with \(p'<p\) occur; \(Y^{(1)}=P_*\)); \(Z^{(p)}\) is the part of \(Y^{(p)}\) with \(l=0\), and \(F^{(p)}\) is the solution of \(\sum_j(V_j+v_j)\partial_{\theta_j}F^{(p)}=Y^{(p)}-Z^{(p)}\) given by Lemma 2. Then \(\mathrm{ad}_{F^{(p)}}N_0=\{N_0,F^{(p)}\}=-\sum_j(V_j+v_j)\partial_{\theta_j}F^{(p)}=Z^{(p)}-Y^{(p)}\).

*Claim: \(Y^{(p)},Z^{(p)},F^{(p)}\in\mathcal F_{pL_1}\), \(|||Y^{(p)}|||_{\nu e^{p\kappa/4},\sigma}\le C\) and \(|||F^{(p)}|||_{e^{p\kappa/4},\sigma}\le C\) for some \(\sigma=\sigma^{(p)}\in[\frac74,2]\).* For \(p=1\) this is Lemma 1(a) and Lemma 2. Let \(p\ge2\), and let the claim be true for smaller indices. In the first sum the innermost term is \(\mathrm{ad}_{F^{(p_n)}}N_0=Z^{(p_n)}-Y^{(p_n)}\) with the family \(\nu e^{p_n\kappa/4}\) and the range \(p_nL_1\). By Lemma 1(b) every further operator \(\mathrm{ad}_{F^{(p_i)}}\) multiplies the family by \(e^{p_i\kappa/4}\) and adds \(p_iL_1\) to the range. So the terms of the first sum have the family \(\nu e^{p\kappa/4}\) and the range \(pL_1\). In the second sum we start with \(P_*\), the family \(\nu e^{\kappa/4}\) and the range \(L_1\), and obtain the same result. The number of brackets is bounded in terms of \(K\), so the losses in \(\sigma\) can be fixed in advance such that all \(\sigma^{(p)}\ge\frac74\). Lemma 2 (note \(pL_1\le L\)) gives the estimate of \(F^{(p)}\).

Let \(F=\sum_{p\le K}F^{(p)}\), \(Z=\sum_{p\le K}Z^{(p)}\); the estimates for \(F\) and \(Z\) follow. Apply (3.11) to \(G=N_0+P_*=H_*\), and put \(T''=\mathrm{ad}_F^{K+1}(N_0+P_*)\). In the finite sum insert \(F=\sum F^{(p)}\), and call \(p_1+\dots+p_n\), respectively \(p_1+\dots+p_n+1\), the order of \(\frac1{n!}\mathrm{ad}_{F^{(p_1)}}\cdots\mathrm{ad}_{F^{(p_n)}}N_0\), respectively of the same expression with \(P_*\). The term of order \(0\) is \(N_0\). For \(1\le p\le K\) all terms of order \(p\) occur (they have \(n\le p\)), and their sum is \(Y^{(p)}+\mathrm{ad}_{F^{(p)}}N_0=Z^{(p)}\). Let \(T'\) be the sum of the remaining terms, which have orders \(p>K\); there are finitely many, and by the computation above a term of order \(p\) has the family \(\nu e^{p\kappa/4}\). In \(T''\) all orders are at least \(K+1\) and at most \(K(K+1)+1\). This gives the bounds for \(T',T''\). Everything is real, since \(N_0\), \(P_*\) are real and the solution in Lemma 2 is real for real \(Y\). ∎

### 3.7 Weighted quasi-norms

We quote what we need from [A], Sections 2.2–2.4 (there \(I_j\le1\) is assumed; this is true by (3.1)). Let \(p,q:\Lambda\to(0,\infty)\). The weight generated by \(p\) and \(q\) is the function \(W(\mathsf A)=\max_{j\in\mathsf A}p_j\cdot\max_{j\in\mathsf A}q_j\) of the non-empty sets \(\mathsf A\subset\Lambda\), with the relative weights \(W_k(\mathsf A)=W(\mathsf A\cup\{k\})/W(\{k\})\ge1\), \(k\in\Lambda\), \(\mathsf A\subset\Lambda\). \(W\) and \(W_k\) are nondecreasing in \(\mathsf A\). \(W(\lambda)\), \(W_k(\lambda)\) stand for the values at \(\operatorname{supp}\lambda\). Let

\[ [F]_{W,\sigma}=\sum_{\lambda\ne0}|F_\lambda|^sW(\lambda)e^{s\sigma|\lambda|},\quad\langle F\rangle_{W,k,\sigma}=I_k^{-s}\sum_{\lambda\ni k}|F_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|},\quad|f|_{W,k,\sigma}=\sum_\lambda|f_\lambda|^sW_k(\lambda)e^{s\sigma|\lambda|}. \]

If the coefficients are power series in \(t\), these expressions contain also the sum over the powers of \(t\). For \(|t|\le1\) the value at \(t\) has at most this quasi-norm, and so has \(\int_0^1\psi(t)F(t)\,dt\), if \(|\psi|\le1\). \(|\cdot|_{W,k,\sigma}\) is submultiplicative. Since \(s<1\), \(\sum x_i\le(\sum x_i^s)^{1/s}\) for \(x_i\ge0\). \(D_\sigma\) is the set of the \((\theta,y,\eta)\) with \(|\mathrm{Im}\,\theta_j|\le\sigma\), \(|y_j|,|\eta_j|\le e^\sigma\). There are absolute constants \(c_1\in(0,1)\) and \(C\) with the following properties, for every weight \(W\) which is generated by two functions.

* *([A], Lemma 1.)* Let \(0<\delta\le1\), \(\sigma\ge0\), let \(T(\theta,y,\eta)=(\theta+a,y+b,\eta)\) with \(|a_k|_{W,k,\sigma},|b_k|_{W,k,\sigma}\le c_1\delta\) for all \(k\). Then for all \(\mu=(l,m,\alpha)\) and \(j\)

\[ [e_\mu\circ T]_{W,\sigma}\le W(\mu)e^{s(\sigma+\delta/4)|\mu|}\ (\mu\ne0),\qquad|e_\mu\circ T|_{W,j,\sigma}\le W_j(\mu)e^{s(\sigma+\delta/4)|\mu|}. \tag{3.12}\]

* *([A], Lemma 2.)* If \(0<\delta\le1\), \(\sigma\ge0\) and \(\sup_k\langle F\rangle_{W,k,\sigma+\delta}\le c_1\delta^2\), then for \(|t|\le1\) the flow \(\varphi_F^t=(\theta+a(t),y+b(t),\eta)\) is defined on \(D_\sigma\), with values in \(D_{\sigma+\delta}\), and

\[ |a_k|_{W,k,\sigma},|b_k|_{W,k,\sigma}\le C\delta^{-1}\langle F\rangle_{W,k,\sigma+\delta},\qquad[G\circ\varphi_F^t]_{W,\sigma}\le[G]_{W,\sigma+\delta}. \tag{3.13}\]

If \(F\) is real, \(\varphi_F^t\) maps real points to real points.

*Two weights.* From now on let \(W\) be the weight generated by \(p_j=I_j^{-s}\) and \(q_j=g_{0,j}^2\), i.e.

\[ W(\mathsf A)=\max_{j\in\mathsf A}I_j^{-s}\cdot\max_{j\in\mathsf A}g_{0,j}^2,\qquad W_k(\mathsf A)=\max_{j\in\mathsf A\cup\{k\}}\Bigl(\frac{I_k}{I_j}\Bigr)^s\cdot\max_{j\in\mathsf A\cup\{k\}}\frac{g_{0,j}^2}{g_{0,k}^2}, \]

and let \(W^\flat\) be the weight generated by \(I_j^{-s/2}\) and \(1\), so that \(W_k^\flat(\mathsf A)=\max_{j\in\mathsf A\cup\{k\}}(I_k/I_j)^{s/2}\le W_k(\mathsf A)\).

*For \(U\in\mathcal F_{L'}\) and \(0\le\sigma\le2\)*

\[ \langle U\rangle_{W,k,\sigma}\le Ch_k^s\,|||U|||_{h,\sigma},\qquad[U]_{W,\sigma}\le C\,|||U|||_{h,\sigma}\sum_{k\in\Lambda}g_{0,k}^2h_k^s . \tag{3.14}\]

Indeed, if \(U_\lambda\ne0\) and \(\lambda\ni k\), then \(\operatorname{supp}\lambda\) has at most the diameter \(L'\), and by (3.2), (3.8) \(W_k(\lambda)\le C\) and \(W(\lambda)\le CI_k^{-s}g_{0,k}^2\).

*From series in \(\eta\) to functions of \(v\).* For \(f\in C^1(B_0)\) let \(\|f\|_0=\sup_{B_0}|f|+2^{-m_0}\sum_i\sup_{B_0}|\partial_{v_i}f|\). Let \(f=\sum_\alpha f_\alpha\eta^\alpha\), and let \(\eta\) be given by (3.9). Then \(\partial_{v_i}=\tau_i^{-1}\partial_{\eta_i}=2^{m_0}g_{0,i}\partial_{\eta_i}\). With \(g_0(\alpha)=\max_{\operatorname{supp}\alpha}g_{0,i}\), \(g_0(0)=1\), it follows that

\[ \|f\|_0\le\sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha),\qquad\sum_i\sup_{B_0}|\partial_{v_i}f|\le2^{m_0}\sum_\alpha|f_\alpha||\alpha|g_0(\alpha). \tag{3.15}\]

We have \(g_0(\alpha)\le g_{0,k}W_k(\alpha)^{1/2}\) for every \(k\). Hence, by \(1+n\le4e^{n/4}\),

\[ \sum_\alpha|f_\alpha|(1+|\alpha|)g_0(\alpha)\le4g_{0,k}\bigl(|f|_{W,k,\frac14}\bigr)^{1/s}\qquad(k\in\Lambda). \tag{3.16}\]

### 3.8 The theorem on tori through a given point

We quote Theorem 3 of [D] in the case \(p_j=1\) (the numbers \(p_j\) there are weights which are needed only for partial differential equations). Let \(g_0(l)=\max_{\operatorname{supp}l}g_{0,j}\), \(g_0(0)=1\), and for a series \(F=\sum_{l,m}F_{l,m}(v)e^{\mathrm il\cdot\theta}y^m\) with coefficients in \(C^1(B_0)\)

\[ [\![F]\!]=\sum_lg_0(l)\sup_{k\in\Lambda}\ \sum_{m:(l,m)\ni k}I_k^{-s}W_k^\flat(l,m)\,\|F_{l,m}\|_0^s\,e^{s|(l,m)|}. \]

(This is \([\![F]\!]_{0,1}\) in [D], (2.2).)

**Theorem D** ([D], Theorem 3). *There is an absolute constant \(m_*\) with the following property. Let \(\Lambda\) be finite, \(I_j>0\), \(m_0\in\mathbb N\), \(m_0\ge m_*\), \(0<\tau_j\le2^{-m_0}\), \(v^0\in\mathbb R^\Lambda\), \(g_{0,j}=2^{-m_0}/\tau_j\), \(B_0=\prod_{j\in\Lambda}[v_j^0-\tau_j,v_j^0+\tau_j]\). Let*

\[ H_0=\sum_{j\in\Lambda}\omega_j^{(0)}(v)I_jy_j+R_0+Q_0,\qquad\omega_j^{(0)}(v)=\mathsf e_j+v_j+\zeta_j(v),\quad\mathsf e_j\in\mathbb R, \]

*be a real series in \((\theta,y)\) with coefficients in \(C^1(B_0)\), \(R_0\) of degree \(\le1\) in \(y\) and without constant term, \(Q_0\) with monomials of degree \(\ge2\) in \(y\) only, let \(\theta^*:B_0\to\mathbb R^\Lambda\) be \(C^1\), and assume*

* *(H1) \(\sum_i\sup_{B_0}|\partial_{v_i}\zeta_j|\le\frac14\) for all \(j\);*
* *(H2) \([\![R_0]\!]\le2^{-m_0/2}\);*
* *(H3) \([\![Q_0]\!]\le2^{-0.4m_0}\);*
* *(H4) \(\tau_j\sum_i\sup_{B_0}|\partial_{v_i}\theta^*_j|\le\frac1{16}\) for all \(j\).*

*Then there is a Borel set \(\mathbf G\subset B_0\), whose complement in \(B_0\) has at most the probability \(2^{-0.07m_0}\) with respect to the uniform distribution on \(B_0\), and for \(v\in\mathbf G\) there are \(\omega,z,\mathsf x^*\in\mathbb R^\Lambda\) and real analytic maps \(\mathsf a,\mathsf b:\mathbb T^\Lambda\to\mathbb R^\Lambda\), such that with \(\mathbf K(\theta)=(\theta+\mathsf a(\theta),z+\mathsf b(\theta))\):*

*(a) for every \(\theta\in\mathbb T^\Lambda\) the function \(t\mapsto\mathbf K(\theta+t\omega)\) is a solution of the equations (3.5) of \(H_0\) at the parameter value \(v\);*

*(b) \(\mathbf K(\mathsf x^*)=(\theta^*(v),0)\);*

*(c) \(\sum_lW_k^\flat(l)|\mathsf a_{k,l}|^se^{s|l|/2}\le2^{-0.2m_0}\), \(\sum_lW_k^\flat(l)|\mathsf b_{k,l}|^se^{s|l|/2}\le2^{-0.2m_0}\) and \(|z_k|\le2^{-2.6m_0}\) for all \(k\);*

*(d) \(|\omega_j-\omega_j^{(0)}(v)|\le3\cdot2^{-5m_0}\) for all \(j\), and \(\omega\) is a Borel function of \(v\in\mathbf G\). There are integers \(m_0<m_1<m_2<\dots\), which depend only on \(m_0\), such that for the uniform distribution on \(B_0\) the set \(\{v\in\mathbf G:|l\cdot\omega(v)|\le2^{-2m_n}\}\) has at most the probability \(8\cdot2^{-m_n}\), if \(l\in\mathbb Z^\Lambda\setminus\{0\}\) and \(n\ge0\) satisfy \(|l|\le2^{m_n}\) and \(2^{-m_n}\le\min_{\operatorname{supp}l}\tau_j\).*

(In [D] the supremum over \(k\) in (c) stands inside the sum over \(l\); so (c) is a consequence of the statement there. The estimate of \(\mathsf x^*-\theta^*\) and part (e) of that theorem are not needed here.)

### 3.9 Application of Theorem D

Let \(B_0\subset\mathcal G_N^1\), and let \(F,Z,T',T''\) be as in Lemma 3. By (3.14) \(\langle F\rangle_{W,k,3/2}\le Ce_k^{\kappa s/4}\le C\varepsilon^{\kappa s/2}\), so for small \(\varepsilon\) (3.13) can be applied with \(\sigma=\frac{11}8\), \(\delta=\frac18\). We write \(\varphi_F^{1}=(\theta+a,y+b,\eta)\), \(\varphi_F^{-1}=(\theta+\tilde a,y+\tilde b,\eta)\); then

\[ |a_k|_{W,k,\frac{11}8},\ |b_k|_{W,k,\frac{11}8},\ |\tilde a_k|_{W,k,\frac{11}8},\ |\tilde b_k|_{W,k,\frac{11}8}\le Ce_k^{\kappa s/4}\le C\varepsilon^{\kappa s/2} . \tag{3.17}\]

*The given point.* For \(\eta\in[-1,1]^\Lambda\) let

\[ (\theta^*(\eta),y^*(\eta))=\varphi_F^{-1}(\theta^0,0,\eta),\quad\text{i.e. }\ \theta^*=\theta^0+\tilde a(\theta^0,0,\eta),\ y^*=\tilde b(\theta^0,0,\eta),\qquad S(\theta,y,\eta)=(\theta,y+y^*(\eta),\eta). \]

As \(\theta^0\) is real, (3.17) shows \(|\theta_k^*-\theta_k^0|_{W,k,\frac{11}8},\ |y_k^*|_{W,k,\frac{11}8}\le Ce_k^{\kappa s/4}\). Let

\[ T=T'+\int_0^1\frac{(1-t)^K}{K!}T''\circ\varphi_F^tdt,\qquad H_0=H_*\circ\varphi_F^1\circ S=N_0\circ S+Z\circ S+T\circ S, \]

without the monomials in \(\eta\) only. By (3.12) (with \(\sigma=\frac54\), \(\delta=\frac12\)), (3.13), (3.14), Lemma 3 and \(g_{0,k}^2\le C\nu_k^{-2}\), \(\nu_k\le1\),

\[ [T\circ S]_{W,\frac54}\le[T]_{W,\frac{11}8}\le[T']_{W,\frac32}+[T'']_{W,\frac32}\le C\sum_k\nu_k^{-2}\bigl(\nu_ke_k^{(K+1)\kappa/4}\bigr)^s\le C\sum_k\nu_k^{-2}e_k^{(K+1)\kappa/40} . \]

By (3.1) \(\nu_k=e_k^{(1-\kappa)/2}\underline\xi_k\ge e_k^{1/2+1/\varsigma}\), i.e. \(\nu_k^{-2}\le e_k^{-1-2/\varsigma}\). With (3.6) and (3.1) we obtain

\[ [T\circ S]_{W,\frac54}\le C\sum_ke_k^{11}\le C\varepsilon^{20}. \tag{3.18}\]

\(N_0\circ S\) is \(\sum_j(V_j+v_j)I_jy_j\) up to a function of \(\eta\). \(Z\circ S=Z(y+y^*(\eta),\eta)\) does not depend on \(\theta\); its part of degree one in \(y\) is \(\sum_j\zeta_jI_jy_j\) with \(\zeta_j(\eta)=I_j^{-1}(\partial_{y_j}Z)(y^*(\eta),\eta)\). So \(H_0\) has the form required in Theorem D, with \(\mathsf e_j=V_j\),

\[ \omega_j^{(0)}=V_j+v_j+\zeta_j,\quad R_0=(T\circ S)_{\le1}\text{ (without monomials in }\eta\text{ only)},\quad Q_0=(Z\circ S)_{\ge2}+(T\circ S)_{\ge2}; \]

the indices denote the parts of degree \(\le1\) and \(\ge2\) in \(y\). We verify the hypotheses for small \(\varepsilon\). \(0<\tau_j\le2^{-m_0}\) is contained in (3.8), and \(m_0\) is large if \(\varepsilon\) is small.

*(H1).* Differentiation with respect to \(y_j\) multiplies a coefficient by \(m_j\le|\lambda|\) and does not enlarge the support. So (3.12) (with \(\sigma=\delta=1\), and then \(y=0\)) and (3.14) give

\[ |\zeta_j|_{W,j,1}\le C\langle Z\rangle_{W,j,\frac32}\le C(\nu_je_j^{\kappa/4})^s,\qquad|\zeta_j(\eta)|\le C\nu_je_j^{\kappa/4}\quad(\eta\in[-1,1]^\Lambda). \tag{3.19}\]

By (3.15), (3.16) and (3.7) \(\sum_i\sup|\partial_{v_i}\zeta_j|\le C2^{m_0}g_{0,j}\nu_je_j^{\kappa/4}=C\tau_j^{-1}\nu_je_j^{\kappa/4}\le Ce_j^{\kappa/4}\le C\varepsilon^{\kappa/2}\le\frac14\).

*(H2), (H3).* Let \(G\) be a series in \((\theta,y,\eta)\). By (3.15) \(\|G_{l,m}\|_0^s\le C\sum_\alpha|G_{l,m,\alpha}|^sg_0(\alpha)^se^{s|\alpha|/4}\). For \(k\in\operatorname{supp}(l,m)\) we have \(I_k^{-s}W_k^\flat(l,m)=\max_{\operatorname{supp}(l,m)}(I_kI_j)^{-s/2}\le\max_{\operatorname{supp}(l,m)}I_j^{-s}\), and \(g_0(l)g_0(\alpha)^s\le\max_{\operatorname{supp}\lambda}g_{0,j}^2\) for \(\lambda=(l,m,\alpha)\). Hence \([\![G]\!]\le C[G]_{W,\frac54}\). With (3.18) this gives \([\![R_0]\!]\le C\varepsilon^{20}\le\varepsilon^{\kappa/20}\le2^{-m_0/2}\), and the contribution of \(T\circ S\) to \([\![Q_0]\!]\) is at most \(C\varepsilon^{20}\).

\((Z\circ S)_{\ge2}\) contains only monomials with \(l=0\). Let \(k\in\operatorname{supp}m\). Since \(S\) replaces \(y_j\) by \(y_j+y_j^*(\eta)\), the monomials \(y^m\eta^\alpha\) of \(Z\circ S\) come only from monomials \(e_\mu\) of \(Z\) with \(k\in\operatorname{supp}\mu\). As \(W_k^\flat(m)g_0(\alpha)^s\le g_{0,k}^sW_k(m,\alpha)\), (3.12) (with \(\sigma=\delta=1\)) and (3.14) show

\[ [\![(Z\circ S)_{\ge2}]\!]\le C\sup_kg_{0,k}^s\langle Z\rangle_{W,k,\frac32}\le C\sup_k\bigl(g_{0,k}\nu_ke_k^{\kappa/4}\bigr)^s\le C\bigl(\varepsilon^{\kappa/10}\varepsilon^{\kappa/2}\bigr)^s=C\varepsilon^{0.06\kappa}, \]

by the second estimate in (3.8) and \(e_k\le\varepsilon^2\). As \(2^{-0.4m_0}\ge\varepsilon^{0.04\kappa}\), (H3) holds.

*(H4).* We have \(\tau_j2^{m_0}=g_{0,j}^{-1}\). By (3.15), (3.16) and the estimate of \(\theta^*\) above \(\tau_j\sum_i\sup|\partial_{v_i}\theta_j^*|\le g_{0,j}^{-1}\cdot Cg_{0,j}e_j^{\kappa/4}\le C\varepsilon^{\kappa/2}\le\frac1{16}\).

So for every box \(B_0\subset\mathcal G_N^1\) Theorem D provides a set \(\mathbf G(B_0)\). Let \(\mathcal G_N'\) be the union of these sets, and for \(v\in\mathcal G_N'\) let \(\omega^{(N)}(v)=\omega\), \(\mathbf K\), \(z\), \(\mathsf x^{(N)}=\mathsf x^*\) be the objects of Theorem D.

*The law of \(v\) in the small boxes.* The coordinate \(\xi_j\) varies in \(B_0\) by at most \(2\tau_j/|b_j|\le2\beta_1\nu_j\le\nu_j\), and \(\nu_j/\Delta_j\le\mu_j\). So by (1.4) the conditional law of \(v\) under the condition \(v\in B_0\) has, with respect to the uniform distribution on \(B_0\), a density which is at most \(\prod_je^{C_2\mu_j}\le e^{C_2\varepsilon}\le2\) for small \(\varepsilon\), *independently of the number of sites*. Therefore

\[ \mathbb P(v\in\mathcal G_N^1\setminus\mathcal G_N')\le2\cdot2^{-0.07m_0}\le4\varepsilon^{0.007\kappa}. \]

*Non-resonance.* Let \(m_n\) be the integers of Theorem D(d). For each \(l\in\mathbb Z^J_{\rm fin}\setminus\{0\}\) choose \(n_l\in\mathbb N_0\) such that

\[ |l|\le2^{m_{n_l}},\qquad2^{-m_{n_l}}\le\min_{\operatorname{supp}l}\tau_j,\qquad\sum_l8\cdot2^{-m_{n_l}}\le\varepsilon, \]

and put \(t_l=2^{-2m_{n_l}}>0\). These choices do not depend on \(N\) and \(v\). Let \(\mathcal G_N\) be the set of the \(v\in\mathcal G_N'\) with \(|l\cdot\omega^{(N)}(v)|>t_l\) for all \(l\ne0\) with \(\operatorname{supp}l\subset\Lambda_N\). By Theorem D(d), the remark on the density and Section 3.5

\[ \mathbb P(v\notin\mathcal G_N)\le C\varepsilon+4\varepsilon^{0.007\kappa}+2\varepsilon\le C\varepsilon^{\kappa/200}. \tag{3.20}\]

### 3.10 The torus through the given point

Let \(v\in\mathcal G_N\); all functions are taken at this parameter value. \(\varphi_F^1\) and \(S\) preserve \(\sum_kI_kdy_k\wedge d\theta_k\). So by Theorem D(a) \(t\mapsto\varphi_F^1\circ S\circ\mathbf K(\theta+t\omega^{(N)})\) is a solution of the equations of \(H_*\) for every \(\theta\), and by Theorem D(b)

\[ \varphi_F^1\circ S\circ\mathbf K(\mathsf x^{(N)})=\varphi_F^1(\theta^*,y^*)=(\theta^0,0). \tag{3.21}\]

(For real \(\theta\) the point \(S\circ\mathbf K(\theta)\) is real and, by the estimate below, its \(y\)-components have modulus at most \(1\). So it lies in \(D_{11/8}\), where \(\varphi_F^1\) is defined by (3.13).)

For functions \(f\) of \(\theta\) let \(|f|^\flat_k=\sum_lW_k^\flat(l)|f_l|^se^{s|l|/2}\). By Theorem D(c), the estimate of \(y^*\) and \(2^{-0.2m_0}\le2\varepsilon^{\kappa/50}\)

\[ |\mathsf a_k|^\flat_k,\ |z_k+y_k^*+\mathsf b_k|^\flat_k\le C\varepsilon^{\kappa/50}. \]

For \(\eta\in[-1,1]^\Lambda\) the quasi-norms of the functions \(a_k(\cdot,\cdot,\eta)\), \(b_k(\cdot,\cdot,\eta)\) of \((\theta,y)\) with the weight \(W^\flat\) are not larger than those in (3.17), because \(W_k^\flat\le W_k\). By (3.12) for the weight \(W^\flat\) (with \(\sigma=\delta=\frac12\), the substitution \((\theta,y)\mapsto(\theta+\mathsf a(\theta),y+z+y^*+\mathsf b(\theta))\), and then \(y=0\)) we have \(\varphi_F^1\circ S\circ\mathbf K(\theta)=(\theta+\hat a(\theta),\hat b(\theta))\) with

\[ |\hat a_k|^\flat_k,\ |\hat b_k|^\flat_k\le C\varepsilon^{\kappa/50}. \]

In the original variables (3.4) the solutions are \(K^{(N)}(\theta+t\omega^{(N)})\) with

\[ K_k^{(N)}(\theta)=(\xi_k+I_k\hat b_k)^{1/2}e^{-\mathrm i(\theta_k+\hat a_k)}=:\xi_k^{1/2}e^{-\mathrm i\theta_k}\bigl(1+g_k^{(N)}(\theta)\bigr), \]

where \(\xi_k=v_k/b_k\) with the coefficient \(b_k\) of (1.1), and \(I_k/\xi_k\le1\). As \(|\cdot|^\flat_k\) is submultiplicative, the power series of \((1+x)^{1/2}\) and \(e^x\) give the first of the following statements; the second one is (3.21), and the third one follows from Theorem D(d) and (3.19):

\[ |g_k^{(N)}|_k^\flat\le C\varepsilon^{\kappa/50},\qquad K_k^{(N)}(\mathsf x^{(N)})=\xi_k^{1/2}e^{-\mathrm i\theta_k^0},\qquad|\omega_k^{(N)}-V_k-v_k|\le1\qquad(k\in\Lambda_N). \tag{3.22}\]

Moreover \(|\hat b_k(\theta)|\le(|\hat b_k|_k^\flat)^{1/s}\le1\) for real \(\theta\), hence

\[ \bigl||K_k^{(N)}(\theta)|^2-\xi_k\bigr|\le I_k\le\mu_k\underline\xi_k\qquad(k\in\Lambda_N,\ \theta\in\mathbb T^{\Lambda_N}). \tag{3.23}\]

## 4. Infinite volume: proof of Theorem 2

### 4.1 The limit

For \(\xi\in\prod_{j\in J}[\xi_j^-,\xi_j^+]\) let \(v|_N=(b_j\xi_j)_{j\in\Lambda_N}\), and let \(\mathcal G\) be the set of all \(\xi\) with \(v|_N\in\mathcal G_N\) for infinitely many \(N\). It is a Borel set, and by (3.20) \(\mathbb P(\mathcal G)\ge\limsup_N\mathbb P(v|_N\in\mathcal G_N)\ge1-C\varepsilon^{\kappa/200}\).

Fix \(\xi\in\mathcal G\). For the \(N\) with \(v|_N\in\mathcal G_N\) we regard \(g_j^{(N)}\) as functions on \(\mathbb T^J\), with the coefficients \(g^{(N)}_{j,l}\), \(l\in\mathbb Z^J_{\rm fin}\) (zero if \(\operatorname{supp}l\not\subset\Lambda_N\)), and \(\mathsf x^{(N)}\), \(\omega^{(N)}\) as points of \(\mathbb T^J\) and \(\mathbb R^J\) (with the components \(0\) outside of \(\Lambda_N\)). For \(l\in\mathbb Z^J_{\rm fin}\) let \(W_j^\flat(l)=\max_{i\in\operatorname{supp}l\cup\{j\}}(I_j/I_i)^{s/2}\). By (3.22) and a diagonal argument there is a sequence \(N_1<N_2<\dots\) of such \(N\), along which

\[ g_{j,l}^{(N)}\to g_{j,l},\qquad\omega_j^{(N)}\to\omega_j,\qquad\mathsf x_j^{(N)}\to\mathsf x_j\ \text{ in }\mathbb T\qquad\text{for all }j\in J,\ l\in\mathbb Z^J_{\rm fin}. \]

By Fatou's lemma

\[ \sum_l|g_{j,l}|^s\,W_j^\flat(l)\,e^{s|l|/2}\le C\varepsilon^{\kappa/50}\qquad(j\in J). \tag{4.1}\]

Let \(j\in J\) and \(X>0\). The set \(\mathcal L_X=\{l:W_j^\flat(l)e^{s|l|/4}\le X\}\) is finite, since \(W_j^\flat(l)\ge(I_j/I_i)^{s/2}\) for \(i\in\operatorname{supp}l\), and \(I_i\to0\) for \(|i|\to\infty\) by (3.1). By \(\sum x_l\le(\sum x_l^s)^{1/s}\) and (3.22)

\[ \sum_{l\notin\mathcal L_X}|g_{j,l}^{(N)}|e^{|l|/4}\le\Bigl(\sum_{l\notin\mathcal L_X}|g_{j,l}^{(N)}|^se^{s|l|/4}\Bigr)^{1/s}\le\Bigl(\frac{C\varepsilon^{\kappa/50}}X\Bigr)^{1/s} \]

uniformly in \(N\), and the same is true for \(g_{j,l}\). Hence \(g_j^{(N_i)}\to g_j:=\sum_lg_{j,l}e^{\mathrm il\cdot\theta}\) uniformly on \(\mathbb T^J\), and \(g_j\) is continuous. Put \(K_j(\theta)=\xi_j^{1/2}e^{-\mathrm i\theta_j}(1+g_j(\theta))\).

### 4.2 Proof of Theorem 2

*Estimate of \(g\) and of \(|K_j|^2\).* From (4.1), \(W_j^\flat\ge1\) and \(\sum x_l\le(\sum x_l^s)^{1/s}\), \(1/s=10\), we get \(\sum_l|g_{j,l}|e^{|l|/2}\le C\varepsilon^{\kappa/5}\). The second estimate in (1.6) is the limit of (3.23).

*(i)* If \(B(j,2R)\subset\Lambda_N\), the \(j\)-th equation of \(H^{(N)}\) is the \(j\)-th equation of (1.1). For \(\theta\in\mathbb T^J\) and large \(i\) the functions \(K^{(N_i)}(\theta+t\omega^{(N_i)})\) satisfy it, and

\[ |g_j^{(N_i)}(\theta+t\omega^{(N_i)})-g_j(\theta+t\omega)|\le\sup_{\mathbb T^J}|g_j^{(N_i)}-g_j|+|g_j(\theta+t\omega^{(N_i)})-g_j(\theta+t\omega)|\to0 \]

locally uniformly in \(t\), because the Fourier series of \(g_j\) converges absolutely and \(\omega^{(N_i)}\to\omega\) componentwise. So \(K_j^{(N_i)}(\theta+t\omega^{(N_i)})\to K_j(\theta+t\omega)\) locally uniformly in \(t\) for every \(j\), and one can pass to the limit in the integrated equations, whose right hand sides are polynomials in finitely many variables. Hence \(t\mapsto K(\theta+t\omega)\) is a solution. By the uniform convergence of the \(g_j^{(N_i)}\), \(\mathsf x^{(N_i)}\to\mathsf x\) and (3.22)

\[ K_j(\mathsf x)=\lim_iK_j^{(N_i)}(\mathsf x^{(N_i)})=\xi_j^{1/2}e^{-\mathrm i\theta_j^0}=q_j^0\qquad(j\in J). \]

*Uniqueness.* Let \(q,q'\) be two solutions of (1.1) on an interval \([-\tau,\tau]\) with \(q(0)=q'(0)\) and \(|q_j(t)|,|q_j'(t)|\le X\) for all \(j,t\). The functions \(p_j=e^{\mathrm iV_jt}q_j\) satisfy \(\mathrm i\dot p_j=e^{\mathrm iV_jt}(b_j|q_j|^2q_j+\partial P/\partial\bar q_j(q,\bar q))\), and the same is true for \(p_j'=e^{\mathrm iV_jt}q_j'\). The bracket is a polynomial whose degree, number of variables and coefficients are bounded independently of \(j\). So \(u(t)=\sup_j|p_j(t)-p_j'(t)|=\sup_j|q_j(t)-q_j'(t)|\le2X\) satisfies \(u(t)\le C(X)\,\bigl|\int_0^tu(t')\,dt'\bigr|\), hence \(u=0\). The solution \(K(\mathsf x+t\omega)\) is bounded in \(j\) and \(t\), because \(|q_j^0|\le1\) and \(|g_j|\le1\).

*(ii)* For \(l\ne0\) \(|l\cdot\omega|=\lim|l\cdot\omega^{(N_i)}|\ge t_l>0\). For the first estimate in (1.6) let \(q(t)=K(\mathsf x+t\omega)\) and \(\mathcal J_j(t)=|q_j(t)|^2\). By the second estimate in (1.6), \(\mu_j\le\varepsilon\) and (3.1), \(\frac12\xi_j\le\mathcal J_j\le2\xi_j\) for all \(j\) and \(t\). As \(|g_j|<1\), we can write \(q_j(t)=\mathcal J_j(t)^{1/2}e^{-\mathrm i\phi_j(t)}\) with the continuous function \(\phi_j(t)=\mathsf x_j+t\omega_j-\arg(1+g_j(\mathsf x+t\omega))\), \(|\arg|\le\frac\pi2\). So \(\omega_j=\lim_{t\to\infty}\phi_j(t)/t\). On the other hand, by (1.1),

\[ \dot\phi_j=\frac{\mathrm{Re}(\bar q_j\,\mathrm i\dot q_j)}{|q_j|^2}=V_j+b_j\mathcal J_j+\mathcal J_j^{-1}\,\mathrm{Re}\Bigl(\bar q_j\frac{\partial P}{\partial\bar q_j}\Bigr). \]

\(\bar q_j\,\partial P/\partial\bar q_j\) is a sum of a bounded number of monomials of degree at least \(2r+2\) (and at most \(D\)) in the \(q_i,\bar q_i\) with \(|i-j|\le2R\), with bounded coefficients, and for these \(i\) we have \(|q_i|^2\le2\xi_i\le2^{2R+1}\overline\xi_j\). As \(\overline\xi_j\le1\), it is bounded by \(C\overline\xi_j^{\,r+1}\), and by \(\mathcal J_j\ge\frac12\xi_j\ge\frac12\underline\xi_j\)

\[ |\dot\phi_j-V_j-b_j\xi_j|\le b_*\mu_j\underline\xi_j+C\,\overline\xi_j^{\,r+1}\underline\xi_j^{-1}=b_*\mu_j\underline\xi_j+Ce_j\underline\xi_j\le C\mu_j\underline\xi_j . \]

Taking the mean over \([0,t]\) and letting \(t\to\infty\) we obtain the first estimate in (1.6).

*(iv)* and *(v)*. Here we use only (i), (ii), \(0<|q_j^0|\le1\), and \(\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le\delta\) with \(\delta=\frac1{10}\). Then \(|g_j|\le\frac1{10}\), and \(K_j\) is continuous. Let \(K(\theta)=K(\theta')\), and let \(d_j\in[0,\pi]\) be the distance of \(\theta_j-\theta_j'\) to \(2\pi\mathbb Z\). From \(e^{-\mathrm i(\theta_j-\theta_j')}=(1+g_j(\theta'))/(1+g_j(\theta))\) and \(|l|\le e^{|l|/2}\)

\[ \tfrac2\pi d_j\le|e^{-\mathrm i(\theta_j-\theta'_j)}-1|\le\tfrac{10}9|g_j(\theta)-g_j(\theta')|\le\tfrac{10}9\sum_l|g_{j,l}||l|\,\sup_id_i\le\tfrac19\sup_id_i . \]

So \(\sup_jd_j\le\frac\pi{18}\sup_id_i\), i.e. \(\theta=\theta'\). As \(\mathbb T^J\) is compact, \(K\) is a homeomorphism onto its image. Since \(l\cdot\omega\ne0\) for \(l\ne0\), \(\{\theta+t\omega:t\in\mathbb R\}\) is dense in \(\mathbb T^J\) by Kronecker's theorem (applied to finitely many coordinates). The image is invariant by (i). This is (iv).

\(K_j(\theta+t\omega)=|q_j^0|e^{-\mathrm i(\theta_j+t\omega_j)}\sum_l(\delta_{l,0}+g_{j,l})e^{\mathrm il\cdot\theta}e^{\mathrm itl\cdot\omega}\) is an absolutely and uniformly convergent series of exponentials \(e^{\mathrm i\lambda t}\), \(\lambda\in\mathbb R\), hence almost periodic. If \(\sup_j|V_j|=:v_*<\infty\), then by (ii) and \(|q_j^0|\le1\) \(|\omega_j|\le\omega_*:=v_*+b_*+1\) for all \(j\) (this is true for the sum in (ii) of Theorem 1, which is at most \(1\), as well as for (1.6) with small \(\varepsilon\)). So \(|e^{\mathrm itl\cdot\omega}|\le e^{|l||\mathrm{Im}\,t|\omega_*}\le e^{|l|/2}\) for \(|\mathrm{Im}\,t|\le1/(2\omega_*)\), and the series defines a bounded holomorphic function in this strip. This is (v).

*Sum of the \(\mu_j\).* See (3.1). Theorem 2 is proved. ∎

*Remark.* Only the following properties of \(K\) are used for the uniqueness in (i), and for (iv) and (v): \(0<|q_j^0|\le1\) for all \(j\), \(\sup_j\sum_l|g_{j,l}|e^{|l|/2}\le\frac1{10}\), \(l\cdot\omega\ne0\) for \(l\ne0\), \(|\omega_j-V_j|\le b_*+1\), and that \(t\mapsto K(\theta+t\omega)\) is a solution for every \(\theta\). For \(x\in\mathcal A\) (Section 2.3) all of them are given.

## 5. The critical power: proof of Proposition 1

*One pair.* Let \(i\in J_0\), \(a=q_i\), \(b=q_{i'}\), \(\mathcal N=|a|^2+|b|^2\). The equations (1.1) for \(a,b\) are the Hamiltonian equations of

\[ \mathsf H=\tfrac12|a|^4+\tfrac12|b|^4+2^{-r}\mathcal N^r(a\bar b+\bar ab). \]

\(\mathsf H\) and \(\mathcal N\) are constant along the solutions (\(\mathsf H\) is invariant under \((a,b)\mapsto e^{\mathrm i\phi}(a,b)\)). So the solution exists for all times. Let \(\mathcal N>0\), \(S=(|a|^2-|b|^2)/\mathcal N\), \(X=2\,\mathrm{Re}(a\bar b)/\mathcal N\). As \(|a|^4+|b|^4=\frac12\mathcal N^2(1+S^2)\),

\[ \frac{4\,\mathsf H}{\mathcal N^2}=1+S^2+4\delta X,\qquad\delta=2^{-r}\mathcal N^{r-1}. \]

Hence \(S^2+4\delta X\) is constant in time. *If \(S^2+4\delta X<0\) for the initial value, then \(4\delta X(t)\le S(t)^2+4\delta X(t)<0\), i.e. \(\mathrm{Re}(a(t)\bar b(t))<0\), for all \(t\in\mathbb R\).*

*The probability of this event.* Let \(t_i=Aw_i^{-M}\), \(u=|x_i|^2\), \(u'=|x_{i'}|^2\), and let \(\phi\) be the argument of \(q_i^0\bar q_{i'}^0\). Then \(|q_i^0|^2=t_iu\), \(|q_{i'}^0|^2=t_{i'}u'\), the variables \(u,u',\phi\) are independent, \(\phi\) is uniformly distributed on \(\mathbb T\), and the density of \(u\) and of \(u'\) is at least \(e^{-1}\) on \([\frac12,1]\) in both cases (G) and (U). As \(w_{i'}/w_i\to1\), we have \(\rho_i:=t_i/t_{i'}\in[0.9,1.1]\) for \(|i|\ge i_0\), and \(t_i\to0\). Let \(|i|\ge i_0\), \(t_i\le1\), \(\delta_i=2^{-r}(t_i/2)^{r-1}\le\frac12\), and let \(E_i\) be the event

\[ u\in[0.6,0.8],\qquad|u'-\rho_iu|\le\tfrac1{40}\delta_i^{1/2},\qquad\cos\phi\le-\tfrac12 . \]

If \(E_i\) occurs, then \(\mathcal N\ge t_iu\ge\frac12t_i\), so \(\delta\ge\delta_i\), and

\[ |S|=\frac{t_{i'}|\rho_iu-u'|}{\mathcal N}\le\frac{t_{i'}|\rho_iu-u'|}{t_{i'}\rho_iu}\le\frac{\delta_i^{1/2}}{40\cdot0.54}\le\tfrac1{20}\delta_i^{1/2} . \]

As \(X=(1-S^2)^{1/2}\cos\phi\le-\frac12\cdot\frac{9}{10}\), it follows that \(S^2+4\delta X\le\frac1{400}\delta_i-1.8\,\delta<0\). For given \(u\in[0.6,0.8]\) the values of \(u'\) in question form an interval of the length \(\frac1{20}\delta_i^{1/2}\) which is contained in \([\frac12,1]\), because \(\rho_iu\in[0.54,0.88]\) and \(\frac1{40}\delta_i^{1/2}<0.02\). Therefore

\[ \mathbb P(E_i)\ge\frac{0.2}e\cdot\frac{\delta_i^{1/2}}{20\,e}\cdot\frac13\ge c\,\delta_i^{1/2}=c\,2^{-r+\frac12}A^{(r-1)/2}w_i^{-M(r-1)/2} \]

with an absolute constant \(c>0\). As \(M(r-1)/2\le d\), \(\sum_{i\in J_0}\mathbb P(E_i)=\infty\). The events \(E_i\), \(i\in J_0\), are independent, since the pairs \(\{i,i'\}\) are disjoint. By the second lemma of Borel and Cantelli almost surely infinitely many of them occur. This proves (a).

*(b)* Let \(x\) be such that (a) holds, and assume that there are \(\omega,\mathsf x,g\) as in (b). Let \(i\in J_0\) be as in (a). As \(q_j(t)\) is continuous, \(\psi_j(t)=1+g_j(\mathsf x+t\omega)\) is a continuous function of \(t\) with values in the half plane \(\mathrm{Re}>0\) (\(x_j\ne0\) almost surely), so \(\arg\psi_j(t)\in(-\frac\pi2,\frac\pi2)\) is continuous. Hence

\[ -(\mathsf x_i-\mathsf x_{i'})-t(\omega_i-\omega_{i'})+\arg\psi_i(t)-\arg\psi_{i'}(t) \]

is a continuous choice of the argument of \(q_i(t)\bar q_{i'}(t)\) on \(\mathbb R\) (with representatives \(\mathsf x_j\in\mathbb R\)). It is unbounded, because \(\omega_i\ne\omega_{i'}\). But \(q_i(t)\bar q_{i'}(t)\) stays in the half plane \(\mathrm{Re}<0\), so every continuous choice of its argument stays in an interval of length \(\pi\). This is a contradiction. ∎

## 6. What this does and does not settle

*Relation to the question of 2004.* The remark of J. Bourgain (Russian Math. Surveys 59 (2004), Section 3, p. 243) that for lattice systems "the problem is apparently open under the assumption of polynomial decay" concerns systems with random frequencies \(V_j\). It is the subject of [A]. Here the class of systems is different: \(V\) is arbitrary and fixed, but the on-site nonlinearity \(\frac12b_j|q_j|^4\) with \(|b_j|\ge1\) is required, and the coupling is of order at least \(5\). So Theorem 1 is not a stronger form of the results of [A] and [D], but a complement: with the on-site nonlinearity polynomial decay is possible, for most initial data, without any randomness in the system, and even if all sites have the same linear frequency.

*What is proved is exactly this:*

1. *The system is fixed, the data are random.* For given \(V,b,P\) the set of good data has a measure of at least \(1-CA^c\), with constants which do not depend on \(V\). It depends on \(V,b,P\) and \(A\). We do not say that the exceptional set has measure zero for fixed \(A\). "Most" refers to the measure \(\mathbf m\), a product measure on data with a polynomial rate of decay; it is in general not invariant under the flow, and the laws of \(q^0\) for different \(A\) are mutually singular (law of large numbers). Nothing is said about Gibbs measures. Other independent data can be treated with Theorem 2, if one can divide the range of each \(|q_j^0|^2\) into intervals with (1.4) and control the sum (1.3). Data with finite support are not covered; they form a null set.

2. *The critical power.* The condition \(M>\frac{2d}{r-1}\) is sharp for the class of all systems (1.1) and integers \(r\ge2\), in the sense of Proposition 1. For non-integer \(r\) we have no negative result. For other \(V\) the critical power may be smaller, for \(r<3\) even for almost every \(V\in[0,1]^J\): [D] (Corollary 1) can be applied to (1.1), after a scaling of the amplitude, if the on-site terms are regarded as a part of the coupling. The degree of the coupling is then \(4\), i.e. \(r=1\) in [D], and the condition is \(M>d\). This is weaker than \(M>\frac{2d}{r-1}\) for \(r<3\). (The condition \(M>\frac dr\) of [D] is for systems without on-site terms, in which all nonlinear terms have at least the degree \(2r+2\).) For \(M\le\frac{2d}{r-1}\) we do not show that the solutions are not almost periodic. The solutions of the system in Proposition 1 consist of independent motions of the pairs, and it is plausible that also in general tori with librations at some pairs of sites can be found. This is not done here.

3. *The order of the coupling.* For \(r=1\), i.e. for couplings of degree \(4\), the assertion of Theorem 1 is false in general, for every \(M>0\) (Proposition 1). If \(V\) is non-resonant to a high order on sets of bounded diameter, one can try to remove the terms of low order of \(P\) by a Birkhoff normal form, so that a coupling of higher order remains, apart from integrable terms such as \(|q_i|^2|q_j|^2\), which change the twist and require a condition of non-degeneracy. We have not carried this out and claim nothing.

4. *The on-site nonlinearity.* The condition \(|b_j|\ge1\) cannot simply be dropped: if \(V=0\) and \(b=0\), then the frequencies are determined by \(P\) alone, and for \(P=0\) all solutions are constant, so that the assertion of Theorem 1 is false. The signs of the \(b_j\) are arbitrary; no convexity is used.

5. *No linear coupling*, and hence no statement on the discrete nonlinear Schrödinger equation with hopping. *Added later on 30 December 2026:* for some fixed potentials, among them the one of the Maryland model, small hopping is treated in `NOTE-MARYLAND-MODEL.md`.

6. *Points, not actions.* The torus passes through the given point \(q^0\), and \(|K_j(\theta)|^2\) is close to \(|q_j^0|^2\) on the whole torus. The actions of the torus (the integrals of the canonical one-form over the basic cycles) are not prescribed, and we do not compute them. Nothing is said about the regularity of the family of the tori.

7. *No stability.* We prove nothing on the solutions with initial values near \(q^0\) which do not lie on tori.

8. *Constants.* No attempt was made to find good constants. \(A_0\) is extremely small and \(c\) is small; the proof of Theorem D in [D] requires \(m_*\ge33497\).

## 7. What is due to others

Only texts which we have read are quoted, at the places which are named; for the first one see the remark there. The references which were added after the audit were read by one of the auditors of this text or of [D], at the places which are named.

*Lattices without external parameters.*

* H. Cong, Z. Liu, Z. Zhang and J. Zhao, *The Existence of Full Dimensional KAM Tori for Infinite Dimensional Hamiltonian Systems Without External Parameters*, J. Stat. Phys. 193 (2026), article 132 (doi 10.1007/s10955-026-03701-3), consider \(\sum_jV_jI_j+\sum_jI_j^2+P\) on \(\mathbb Z^d\) with a coupling of short range, and tori of full dimension with \(I_j\sim e^{-\ln^\sigma|j|}\), \(\sigma>1\). From the abstract: "We prove that, for any fixed potential V, there are plenty of full-dimensional KAM tori in infinite-dimensional Hamiltonian systems with short-range interactions." (The article is not openly available. Its abstract, its list of references and its appendix were compared with the page of the publisher; the form of the integrable part, which is given here, and the exact hypotheses on the coupling could not be compared.) Among the results for a coupling of the same strength at all sites this is the closest to ours. New here are: the polynomial rate of decay for such couplings and its critical value, and tori through given points, so that the union of the tori has nearly full measure with respect to the law of the data (1.2).
* L. Corsi, G. Gentile and M. Procesi, arXiv:2404.09025v1, Theorem 2.6 (p. 6), and R. Bottini and L. Corsi, arXiv:2612.20670v1 (13 December 2026), Theorem 2.21 (p. 13), consider infinitely many rotators with a twist condition and without external parameters, with frequencies in \(\ell^{q,\infty}\), i.e. of polynomial decay. In the second paper the set of the initial actions of the tori has asymptotically full measure if the unperturbed part is quadratic (their (2.31)). By the condition (2.9) in the first paper, and by the weights in the norms of the second one, the coupling decreases fast with the index of the site; a coupling of finite range with the same strength at all sites is not admitted. The tori are parametrised by their frequencies or unperturbed actions, not by points of the phase space.
* Z. Tong and Y. Li, arXiv:2508.13501v3 (31 March 2026), Theorem 3.1 (p. 13), consider chains \(x_n''+V'(x_n)=\varepsilon_nW'(x_{n+1}-x_n)-\varepsilon_{n-1}W'(x_n-x_{n-1})\) without external parameters and obtain almost periodic solutions on tori of full dimension with prescribed Diophantine frequencies. The actions may decay like a power (p. 15: \(\xi_n>\langle n\rangle^{-\varsigma-2}\)). The constants \(\varepsilon_n\) have to be small and to decrease rapidly with \(n\) (their example is \(\varepsilon_n\sim qe^{-R|n|}\)).
* Y. Wu and X. Yuan, arXiv:1810.03135v1 (7 October 2018), Theorem 1.1 and Corollary 1.2 (p. 4): tori of full dimension with prescribed frequencies for chains of short range "in the absence of exterior parameters" (p. 3), with actions which decrease super-exponentially. D. Dolgopyat, B. Fayad and J. Paradela, arXiv:2605.15928v1 (15 May 2026), Theorem A (p. 5): tori of full dimension for weakly interacting particles without external parameters, with exponentially decreasing masses.
* L. Chierchia and P. Perfetti, *Second order Hamiltonian equations on \(\mathbb T^\infty\) and almost-periodic solutions*, J. Differential Equations 116 (1995), 172–201 (doi 10.1006/jdeq.1995.1033; read in the preprint mp_arc 93-25, Sections 1 and 6): infinitely many coupled rotators on \(\mathbb Z^d\) without external parameters. Couplings of finite range with the same strength at all sites are admitted, and no smallness is needed. Theorem 6.1 there gives uncountably many maximal almost periodic solutions. Their frequencies, and hence their actions, grow very rapidly with \(|i|\). So the regime is opposite to the one of Theorem 1, but this is an older result on tori of full dimension for a lattice without parameters.
* W. De Roeck and F. Huveneers, arXiv:1305.5127v2 (20 November 2014), introduction: in chains without disorder the energies of the sites play the part of random frequencies. They prove slow transport, not tori, but the idea is the same.
* J. Pöschel, Commun. Math. Phys. 127 (1990), 351–393, remarks in Section 4, without details, that for a lattice of identical rotators with nearest neighbour couplings, where the initial actions take the place of the random frequencies, there are tori localised like \(e^{-\log^\gamma|i|}\) which fill a set of positive measure.

*Partial differential equations without external parameters.* J. Bernier, B. Grébert and T. Robert, arXiv:2412.11845v2 (nonlinear Schrödinger equations on the circle; tori of infinite dimension arbitrarily close to most of the finite dimensional ones), J. Bernier and M. Procesi, arXiv:2610.26044v1 (tori of full dimension for such equations, with reference actions \(\xi\) which decrease super-exponentially), Y. Wu and X. Yuan, arXiv:2611.24652v1 (modified Korteweg–de Vries equation), and G. Huang, arXiv:2612.03140v2 (Benjamin–Ono equation; a family of tori whose parameters fill a set of positive product measure). In all these papers the amplitudes modulate the frequencies, as here. In the last two the tori are carried by a sparse sequence of modes.

*Tori through most points of the phase space.* The first result of this type for a partial differential equation which is not integrable is due to L. Biasco, L. Corsi, G. Gentile and M. Procesi, arXiv:2412.02648v2 (quintic Schrödinger equation on the circle with random convolution potentials and random data of Gevrey regularity), see Section 7 of [D].

*Method.* That the initial actions can serve as parameters, if the frequencies depend on them in a non-degenerate way, is one of the basic ideas of KAM theory, and so is the estimate of the measure of the resonances by the square root of the perturbation. The \(\ell^s\)-quasi-norms, the postponement of the terms with small divisors and the choice of the centre of the expansion in every step are taken from [A] and [D]; for their origins see Section 9 of [A] and Section 7 of [D]. The normal form of finite order in Section 3.6 is the one of [A] and [D], with other scales.
