*Added on 31 December 2026: a preprint of Z. Wan and K. Yang, arXiv:2612.48329v1 (30 December 2026, unrefereed), proves the ℓ² inequality with a constant for all n ≥ 3 and the whole subcritical range. It contains the results of this note for n ≥ 3; its proof is different. See [our check](../../lit-checks/P344.md).*

*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. This is a second proof, by another AI agent, of Theorem 1 in Part I of `NOTE-ALL-DIMENSIONS.md`. It does not use that note, nor `NOTE-DIMENSION-3.md`, which has the same author as this text. The two proofs for all dimensions were developed in parallel from the same outline (heat flow and induction on the rank, after Kailong Yang and Ziming Wang); so this is not a blind reconstruction. Two other AI agents, who had no part in writing it, divided the text between themselves and audited it in a hostile way: Sections 1 to 5 and 8 (`AUDIT-SECOND-PROOF-A.md`), Sections 6 and 7 (`AUDIT-SECOND-PROOF-B.md`). They found no gap in a proof. Section 4 of the first report also contains a second proof of Proposition 4.7, without compactness. The text is not refereed, and no human has checked it. sha256 of the version that was audited: 79b8388501a432e5447449f42267b692971a96ed89801d9c9459791aff41ac32.*

*Changes after the audits. The AI agent that prepared the publication carried out the corrections of the two reports and marked them in the text: [editor, A 1] stands for finding 1 of report A, [editor, B 1] for finding 1 of report B, and [editor] alone marks a further change by this agent. The auditors have not seen the changed version. Theorem 1 is unchanged. In the proofs, the definition of a system of waves now says that the labels may depend on the wave (2.3); Lemma 4.5 has the constant of (4.8) as a parameter, which the proof of Proposition 4.7 needs; there is one threshold for the parameter of the enriched waves (after Lemma 4.1); and a condition on the size of the windows that was used is stated (7.1). In Sections 1 and 8 the credits, the list of what is new and the comparison with the published notes are corrected.*

# Loss-free $\ell^2$ decoupling for the paraboloid in $\mathbf R^n$, $n\ge3$, for $2\le p<\frac{2(n-1)}{n-2}$

Working paper for problem P344, 30 December 2026, by the author of `NOTE-DIMENSION-3.md` (which treats $n=3$, $p<4$).

**Status.** Complete proof, written by one author and audited in two parts (see above); *not* refereed. Theorem 1 is also proved in Part I of `NOTE-ALL-DIMENSIONS.md`, in another way (Section 8). The present text uses neither of the two notes. For $n=3$ it gives another proof of the range $2\le p<4$, without the $L^4$ theorem of Lai and Xu. For $n\ge4$ the range
$\frac{2(n-1)}{n-2}\le p<\frac{2(n+1)}{n-1}$ is not treated here (Section 8). A small part at its left end is treated, for every $n\ge4$, in the continuation `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`. [editor, A 3; this paragraph and the line above it are also adapted to the published notes]

**Plan.** Section 1: statement. Section 2: reduction to multilinear inequalities for systems of $r$ transversal waves, $1\le r\le n$; a recursion in $r$ (Proposition 2.3) and the top rank $r=n$ (Theorem 2.4). Section 3: heat flow tools.
Section 4: the energy of a product of caloric functions; the new point is that a direction which is bad for *all* waves can be charged to *any prescribed* wave (Proposition 4.7). Section 5: windows, trees of label cubes, and the gain for light waves.
Section 6: proof of the recursion. Section 7: the top rank: classification of the caps by the masses of label slabs, a stopping time, one inequality before and $n$ inequalities after the stopping time; an elementary count shows that they cannot all be sharp if $p<\frac{2(n-1)}{n-2}$.
Section 8: scope and credits.

## 1. Statement

$e(t)=e^{2\pi it}$, $\hat f(z)=\int f(x)e(-x\cdot z)\,dx$. Let $n\ge3$. For $c\in[0,1]^{n-1}$, $L\ge1$, $A_0>0$, $0<\rho\le1$ let
$$\theta(c)=\{(\xi,\eta)\in\mathbf R^{n-1}\times\mathbf R:\ |\xi-c|\le L\rho,\ |\eta-|\xi|^2|\le A_0\rho^2\}.$$

**Theorem 1.** Let $n\ge3$, $2\le p<\frac{2(n-1)}{n-2}$, $L\ge1$, $A_0>0$. There is a constant $C=C(n,p,L,A_0)$ such that for all $0<\rho\le1$, all finite $\rho$-separated sets $\Theta\subset[0,1]^{n-1}$ and all Schwartz functions $f_c$ on $\mathbf R^n$ with
$\operatorname{supp}\hat f_c\subset\theta(c)$,
$$\Big\|\sum_{c\in\Theta}f_c\Big\|_{L^p(\mathbf R^n)}\le C\Big(\sum_{c\in\Theta}\|f_c\|_{L^p(\mathbf R^n)}^2\Big)^{1/2}.$$

With $\rho=\delta^{1/2}$ this is inequality (3) of Bourgain and Demeter (arXiv:1403.5335v3) for the paraboloid in $\mathbf R^n$ with a constant in place of $C_\varepsilon\delta^{-\varepsilon}$. For the subcritical range $2\le p<\frac{2(n+1)}{n-1}$ they write (Section 1): "It is reasonable to hope that in the subcritical regime (3) one may be able to replace $\delta^{-\epsilon}$ by a constant $C_{p,n}$ independent of $\delta$. This is indeed known when $n=2$ and $p\le4$, but seems to be in general an extremely difficult question." [editor, A 11] For $n=3$ the two exponents
$\frac{2(n-1)}{n-2}$ and $\frac{2(n+1)}{n-1}$ are both equal to 4, so Theorem 1 covers the whole range. For $n=4$ it covers $p<3$ (the critical exponent is $\frac{10}3$), for $n=5$ it covers $p<\frac83$ (critical: 3). In all dimensions $\frac{2n}{n-1}<\frac{2(n-1)}{n-2}$. So Theorem 1 goes beyond the range $2\le p\le\frac{2n}{n-1}$, in which (3) follows, with the loss, from the multilinear
restriction theorem and the Bourgain-Guth method (Bourgain; see the introduction of the paper of Bourgain and Demeter).

*From Theorem 1 to (3).* There $f_\theta$ is the Fourier restriction of $f$ to $\theta=\{(\xi,\eta):\xi\in C_\theta,\ |\eta-|\xi|^2|\le2\delta\}$, where $C_\theta$ runs over the cubes of side $\rho=\delta^{1/2}$ with centres in $\frac\rho2\mathbf Z^{n-1}\cap[-\frac12,\frac12]^{n-1}$, and $\hat f$ is supported in the union of the $\theta$. Let $N'=\lfloor1/\rho\rfloor$. The
cubes whose centres have all coordinates in $\frac\rho2(N'+2\mathbf Z)$ tile the union of all $C_\theta$, because in one variable the intervals of length $\rho$ with centres $\frac\rho2j$, $|j|\le N'$, have the union $[-\frac\rho2(N'+1),\frac\rho2(N'+1)]$, which is tiled by those with $j\equiv N'$ mod 2. So $f$ is the sum of the $f_\theta$ over this subfamily, whose centres
are $\rho$-separated. We may assume that $f_\theta\in L^p$; then $f_\theta$ is bounded together with all its derivatives. Let $\varphi$ be a Schwartz function with $\varphi(0)=1$ and $\hat\varphi\in C_c^\infty$. For small $\epsilon>0$ the functions $\varphi(\epsilon x)f_\theta(x)$ are Schwartz functions with spectrum in
$\{|\xi-c|\le\sqrt n\rho,\ |\eta-|\xi|^2|\le3\rho^2\}$, $c$ the centre of $C_\theta$. The map $(\xi,\eta)\mapsto(\xi+h,\eta+2h\cdot\xi+|h|^2)$, $h=(\frac12,\dots,\frac12)$, preserves $\eta-|\xi|^2$ and moves the centres into $[0,1]^{n-1}$. Apply Theorem 1 with $L=\sqrt n$, $A_0=3$ and let $\epsilon\to0$ (Fatou's lemma).

**Conventions.** From now on $n\ge3$, $2<p<\frac{2(n-1)}{n-2}$, $q=p/2$, $q'=q/(q-1)$. (For $p=2$ Theorem 1 is trivial, since every point lies in $O_L(1)$ caps.) So
$$1<q<\frac{n-1}{n-2}\le2,\qquad (r-1)\frac qr<1\quad(1\le r\le n-1).\tag{1.1}$$
Hilbert spaces are separable and of the form $L^2(\Omega)$; $|\cdot|$ is the norm of the Hilbert space, $\omega$ the variable of $\Omega$. "Component" means the scalar function $x\mapsto f(x)(\omega)$ for fixed $\omega$; $a(D)$ is the Fourier multiplier with symbol $a(z)$, and symbols may depend
on $\omega$. All dependence on $\omega$ is measurable. $P_t=e^{t\Delta}$ is the heat semigroup of $\mathbf R^n$, with kernel $p_t(y)=(4\pi t)^{-n/2}e^{-|y|^2/4t}$. $e_1,\dots,e_n$ is the standard basis. $C,c>0$ denote constants depending on $n,p$ only, unless something else is said.

## 2. Reduction to systems of transversal waves

### 2.1 The restricted inequality

Let $\Lambda=\Lambda(n,p,L,A_0)\ge1$ be a constant which is chosen at the end. $K=K(\rho)=K_{n,p,L,A_0}(\rho)$ is the smallest number such that
$$\int_{\mathbf R^n}\Big|\sum_{c\in\Theta}f_c\Big|^p\le K\,m^{q-1}E,\qquad m=\sum_c\|f_c\|_{L^\infty}^2,\quad E=\sum_c\|f_c\|_{L^2}^2 ,\tag{2.1}$$
for all Hilbert spaces, all finite $\Lambda\rho$-separated $\Theta\subset[0,1]^{n-1}$ and all $f_c\in L^2\cap L^\infty$ with values in the Hilbert space and $\operatorname{supp}\hat f_c\subset\theta(c)$. By Cauchy-Schwarz $K(\rho)\le(\max_\Theta\#\Theta)^q<\infty$.

**Lemma 2.1.** If $\sup_{0<\rho\le1}K(\rho)<\infty$ for every $p\in(2,\frac{2(n-1)}{n-2})$ and all $L,A_0$, then Theorem 1 holds.

*Proof.* Let $2<p<p_0<\frac{2(n-1)}{n-2}$ and let $\Lambda=\Lambda(n,p_0,2L,2A_0)$. Split $\Theta$ into $O(\Lambda^{n-1})$ sets which are $\Lambda\rho$-separated; it is enough to treat one of them. Let $a_c>0$, $\sum a_c^2=1$. Let $P_c$ be a smooth Fourier
projection equal to 1 on $\theta(c)$, with symbol supported in the cap with $2L,2A_0$; in the coordinates $(\xi-c)/\rho$, $(\eta-|c|^2-2c\cdot(\xi-c))/\rho^2$ the caps are one fixed set, so the kernels of $P_c$ are bounded in $L^1$. Consider $Tu=\sum_ca_cP_cu_c$ on functions on $\Theta\times\mathbf R^n$
with the measure $\nu=a_c^2\,dx$. If $|u|\le1_A$, then (2.1) for $p_0,2L,2A_0$, with $m\le C\sum a_c^2=C$ and $E\le C\nu(A)$, gives $\|Tu\|_{p_0}\le C\nu(A)^{1/p_0}$. Also $\|Tu\|_2\le C\|u\|_{L^2(\nu)}$. By interpolation $\|Tu\|_p\le C\|u\|_{L^p(\nu)}$ with $C$ independent of
$(a_c)$. Take $a_c=\|f_c\|_p/A$, $A^2=\sum\|f_c\|_p^2$ (drop the $c$ with $f_c=0$) and $u_c=f_c/a_c$: $\|\sum f_c\|_p^p\le C\sum a_c^{2-p}\|f_c\|_p^p=CA^p$. $\square$

### 2.2 Waves

Fix $0<s\le\kappa\le1$, $0<\varepsilon,\lambda\le1$, a symmetric $n\times n$ matrix $B$, an index $i\in\{1,\dots,n\}$ and $0<C_i\le1$. A **wave of index $i$** is a finite sum $F=\sum_{\theta\in\Theta_F}f_\theta$, $\Theta_F\subset\Theta$, $f_\theta\in L^2\cap L^\infty(\mathbf R^n;L^2(\Omega))$, together
with $\gamma^\omega\in\mathbf R^n$, $c^\omega\in\mathbf R$, such that with
$$g^\omega(z)=Bz+\gamma^\omega,\qquad w^\omega(z)=z_i/C_i+2\gamma^\omega\cdot z+z^TBz+c^\omega\qquad(z\in\mathbf R^n)$$
and with $\theta^\omega$ the Fourier support of the component $f_\theta(\cdot)(\omega)$:

* (W1) $|g^\omega(z)|\le\kappa$, $|w^\omega(z)|\le\varepsilon s^2$, $|z-z'|\le\kappa$ for $z,z'\in\bigcup_\theta\theta^\omega$;
* (W2) for each $\theta$ there is a *label* $g_\theta\in\mathbf R^n$ with $|g^\omega(z)-g_\theta|\le\lambda s$ for all $\omega$ and $z\in\theta^\omega$;
* (W3) $|z-z'|\ge s\operatorname{dist}(\theta,\theta')$ for $\theta\ne\theta'$, $z\in\theta^\omega$, $z'\in\theta'^\omega$, where $\operatorname{dist}(\theta,\theta')=|c_\theta-c_{\theta'}|/(\Lambda\rho)\ge1$;
* (W4) there are an invertible linear $T$ and $\zeta^\omega\in\mathbf R^n$ with $T\theta^\omega+\zeta^\omega\subset\theta(c_\theta)$.

For $z,z'\in\mathbf R^n$ and fixed $\omega$, writing $g=g^\omega(z)$, $g'=g^\omega(z')$ etc., the definitions give the *exact* identities
$$g-g'=B(z-z'),\qquad \big(e_i+C_i(g+g')\big)\cdot(z-z')=C_i(w-w').\tag{2.2}$$
($w^\omega$ is the quadratic polynomial with gradient $e_i/C_i+2g^\omega(z)$.) Since the $c_\theta$ are $\Lambda\rho$-separated points of $\mathbf R^{n-1}$, $\#\{\theta':\operatorname{dist}(\theta,\theta')\le x\}\le Cx^{n-1}$ for $x\ge1$.

*Norms.* For $f$ with components as above let $\tilde f(x,v)$ have the components $\int\hat f^\omega(z)e(z\cdot x+v\,w^\omega(z)/(\varepsilon s^2))\,dz$, and put
$$\|f\|_*=\sup_{x,v}(1+|v|)^{-n}|\tilde f(x,v)|\ \ge\|f\|_\infty,\qquad m(F)=\sum_\theta\|f_\theta\|_*^2,\qquad E(F)=\sum_\theta\|f_\theta\|_2^2=\int|F|^2 .$$
We call $m$ the mass and $E$ the energy. They are finite, because by (W1) the spectrum of each component lies in a ball of radius $\kappa$. The last equality holds because for fixed $\omega$ the sets $\theta^\omega$ are disjoint.

**Lemma 2.2.** (a) If $\|(a^\omega)^\vee\|\leq k$ (total variation of a measure) for all $\omega$, and $|(a^\omega)^\vee|$ is dominated by a fixed measure of total mass $k$, then $\|a(D)f\|_*\le k\|f\|_*$ and $\|a(D)f\|_2\le k\|f\|_2$.
(b) The same holds for $a^\omega(z)=A(g^\omega(z))$, if $A^\vee$ is a finite measure on $\mathbf R^n$, with $k$ its total variation; and for $a^\omega(z)=A(w^\omega(z)/(\varepsilon s^2))$, $A\in\mathcal S(\mathbf R)$, with $k=\int|A^\vee(v)|(1+|v|)^ndv$.
(c) Let $\varphi^{\omega}_a(z)=\varphi^{\omega,a}(z/b-a)$, $a\in\mathbf Z^n$, $b>0$, with $\varphi^{\omega,a}$ in a bounded subset of $C_c^\infty$ of a fixed ball. Then for bounded $G$ and every $M$
$$\sum_a|\varphi_a(D)G(x)|^2\le C_M\int b^n(1+b|y|)^{-M}|G(x-y)|^2dy .$$

*Proof.* (a) is Minkowski's inequality. (b) $A(Bz+\gamma)$ acts by $\int A^\vee(dy)\,e(-\gamma^\omega\cdot y)f(x-By)$ up to signs, and the phase is unimodular; a function of $w/(\varepsilon s^2)$ is a convolution in $v$, and $1+|v-v'|\le(1+|v|)(1+|v'|)$. (c) If $\varphi^{\omega,a}=\varphi$ does not depend on
$a$, the numbers $\varphi_a(D)G(x)$ are, up to phases, the Fourier coefficients of the periodisation of $y\mapsto\check\varphi(y)G(x-y/b)$; use Parseval and Cauchy-Schwarz. In general expand $\varphi^{\omega,a}$ in a Fourier series on a larger cube, times a fixed cutoff; the coefficients decay rapidly, and
the $k$-th exponential is a translation of $x$ by $O(|k|/b)$. $\square$

By (W4), a linear change of variables and multiplication of the components by the characters $e(\zeta^\omega\cdot x)$ (which does not change $|\cdot|$),
$$\int|F|^p\le K\,m(F)^{q-1}E(F)\qquad\text{for every wave }F.\tag{2.3}$$

If $F$ is a wave, then so are $\sum_\theta a_\theta f_\theta$, $|a_\theta|\le1$, in particular the partial sums $F_{\Theta'}=\sum_{\theta\in\Theta'}f_\theta$; and the functions $(a_\nu(D)F)_\nu$ with values in $\ell^2(\nu)\otimes L^2(\Omega)$, if
$\sum_\nu(\|a_\nu(D)f_\theta\|_*^2+\|a_\nu(D)f_\theta\|_2^2)<\infty$. The labels, $s$, $B$, $C_i$, $T$ do not change. (The new variable $\nu$ is a part of $\omega$.)

### 2.3 Systems of rank $r$

**Definition.** Let $1\le r\le n$ and $b\in(0,1]$. A *system of rank $r$* with the constant $b$ and the tolerances $(\kappa,\varepsilon,\lambda)$ consists of waves $F_1,\dots,F_r$, $F_i$ of index $i$, with the same $\Theta$, $s\le\kappa$, $B$, $T$ (the $\Omega_i,\Theta_{F_i},\gamma_i^\omega,c_i^\omega,\zeta_i^\omega$ and the labels $g_\theta=g_{i,\theta}$ may differ) [editor, B 1], which satisfy
(W1)-(W4) with these tolerances, such that with
$$\mathbf v=(C_1,\dots,C_r,0,\dots,0)\in\mathbf R^n,\qquad V=\operatorname{span}(e_{r+1},\dots,e_n):$$

* (S1) $C_i=1$ for at least $\min(r,2)$ indices $i\le r$;
* (S2) $B\mathbf v=0$, $Be_\iota=e_\iota$ for $\iota>r$, and $b|x|^2\le x^TBx\le b^{-1}|x|^2$ for all $x\perp\mathbf v$;
* (S3) $\gamma_i^\omega\perp\mathbf v$ and $g_{i,\theta}\perp\mathbf v$ for all $i,\omega,\theta$ [editor, B 1]. (So $g_i^\omega(z)\perp\mathbf v$ for all $z\in\mathbf R^n$.)

So $B\ge0$, $\|B\|\le b^{-1}$, and the kernel of $B$ is $\mathbf R\mathbf v$; $1\le|\mathbf v|\le\sqrt n$. $M_r(\kappa,\varepsilon,\lambda)$ is the supremum of $\int\prod_{i\le r}|F_i|^{p/r}dx\big/\sum_{i\le r}E(F_i)$ over these systems with $m(F_i)\le1$, for the constants $b=b_r$ which are fixed in Section 6 (they
depend on $n,p$ only). By Hoelder's inequality and (2.3) $M_r\le K<\infty$.

**Proposition 2.3** (recursion). There are $1=b_1\ge b_2\ge\dots\ge b_n>0$, depending on $n,p$ only, with the following properties.

(a) For all $\kappa,\varepsilon,\lambda\in(0,1]$ there is $\Lambda_0(n,p,L,A_0,\kappa,\varepsilon,\lambda)$ such that $K\le CM_1(\kappa,\varepsilon,\lambda)$ if $\Lambda\ge\Lambda_0$ and $\Lambda\rho\le1$.

(b) Let $1\le r<n$. For all $\kappa',\varepsilon',\lambda'\in(0,1]$ there are $\kappa,\varepsilon,\lambda\in(0,1]$ such that for every $\tau\in(0,1]$
$$M_r(\kappa,\varepsilon,\lambda)\le C_\tau+\tau K+C_\tau M_{r+1}(\kappa',\varepsilon',\lambda').$$
Here $\kappa,\varepsilon,\lambda$ depend on $n,p,\kappa',\varepsilon',\lambda'$ only, and $C_\tau$ on $n,p,\kappa',\varepsilon',\lambda',\tau$ only.

**Theorem 2.4** (top rank). There are $\kappa,\varepsilon,\lambda\in(0,1]$, depending on $n,p$ only, such that $M_n(\kappa,\varepsilon,\lambda)\le C_\tau+\tau K$ for every $\tau\in(0,1]$, with $C_\tau$ depending on $n,p,\tau$ only.

*Proof of Theorem 1 from 2.1, 2.3, 2.4.* Take the tolerances of rank $n$ from Theorem 2.4, then those of the ranks $n-1,\dots,1$ from Proposition 2.3(b), and $\Lambda=\Lambda_0$ from (a). All of them depend on $n,p,L,A_0$ only. If $\Lambda\rho>1$, then $\#\Theta\le C_\Lambda$ and $K(\rho)\le C$. Otherwise we combine the
$n+1$ inequalities, choosing the numbers $\tau$ successively so small that the total coefficient of $K$ on the right side is at most $\frac12$: $K\le C+\frac12K$. As $K<\infty$, $K\le2C$. Now apply Lemma 2.1. $\square$

The rest of the paper is the proof of Proposition 2.3 (Section 6) and of Theorem 2.4 (Section 7).

**Lemma 2.5.** Consider a system of rank $r$ with the constant $b$.

(a) If $x\perp\mathbf v$, $i\le r$, then $C_i|x_i|\le\sum_{j\ne i}|x_j|$.

(b) Let $z,z'\in\mathbf R^n$ and let $g,g',w,w'$ be the values for a component of $F_i$; suppose $|g|,|g'|\le1$. Then $|z-z'|\le C\big(|w-w'|+C_i^{-1}b^{-1}|g-g'|\big)$.

(c) Let $\kappa_1=b^2/16$. If $r\ge2$, $l\in\{1,\dots,n\}$ and $|D-e_l|,|D'-e_l|\le\kappa_1$, then $D\cdot BD'\ge b/4$. For all $D\in\mathbf R^n$, $D\cdot BD\ge|D_V|^2$, where $D_V$ is the component of $D$ in $V$.

*Proof.* (a) is $\sum_jC_jx_j=0$ with $C_j\le1$ (and no terms for $j>r$). (b) Write $z-z'=y+\tau\mathbf v/|\mathbf v|$, $y\perp\mathbf v$. Then $|g-g'|=|By|\ge b|y|$. Since $g,g'\perp\mathbf v$ and $e_i\cdot\mathbf v=C_i$, (2.2) reads
$\tau C_i/|\mathbf v|+(e_i+C_i(g+g'))\cdot y=C_i(w-w')$, so $|\tau|\le\sqrt n\,(|w-w'|+3C_i^{-1}|y|)$. (c) For $l>r$ we have $e_l\cdot Be_l=1$. Let $l\le r$. By (S1) there is $l'\ne l$ with $C_{l'}=1$, so $(e_l\cdot\mathbf v)^2/|\mathbf v|^2\le C_l^2/(C_l^2+1)\le\frac12$, the component of $e_l$ orthogonal to $\mathbf v$ has
length $\ge2^{-1/2}$, and $e_l\cdot Be_l\ge b/2$. Changing $e_l$ to $D,D'$ changes the form by at most $b^{-1}(2\kappa_1+\kappa_1^2)\le b/4$. The last statement holds since $B$ is the direct sum of a non-negative form on $\operatorname{span}(e_1,..,e_r)$ and the identity on $V$. $\square$

## 3. Tools

### 3.1 The heat kernel

For $f\ge0$ and $t>0$:

* (H1) $P_{t'}f\ge(t/t')^{n/2}P_tf$ for $t'\ge t$;
* (H2) $P_{t'}f(x+y)\ge c\,(t/t')^{n/2}P_tf(x)$ for $t'\ge2t$, $|y|\le4\sqrt{t'}$;
* (H3) $t|\nabla\log P_tf|^2\le2\log\big(2^{n/2}P_{2t}f/P_tf\big)$;
* (H4) $|\nabla p_t|\le Ct^{-1/2}p_{2t}$.

(H1), (H4) are obvious. (H2): $|x+y-z|^2\le2|x-z|^2+2|y|^2$, so $p_{t'}(x+y-z)\ge(4\pi t')^{-n/2}e^{-8}e^{-|x-z|^2/2t'}$, and $2t'\ge4t$. (H3): for the probability measure proportional to $p_t(x-z)f(z)dz$ one has $|\nabla\log P_tf|^2\le\mathbf E|x-z|^2/(4t^2)$ and
$P_{2t}f/P_tf=2^{-n/2}\mathbf E\,e^{|x-z|^2/(8t)}\ge2^{-n/2}e^{\mathbf E|x-z|^2/(8t)}$ by Jensen's inequality.

For $R>0$ and a number $H\ge n+10$ put $W_R(y)=R^n(1+R|y|)^{-H}$. Splitting into $|y|\sim2^k/R$ we get
$$W_R*f\le C_H\sum_{k\ge0}2^{-(H-n)k}P_{4^kR^{-2}}f\qquad(f\ge0).\tag{3.1}$$
$H$ is chosen in 6.2 (for the recursion) and in 7.1 (for the top rank), depending on $n,p$ only. Let $J$ be a function with $c(1+|y|)^{-H}\le J(y)\le C(1+|y|)^{-H}$ whose Fourier transform has compact support (for example $J=(1+|\cdot|^2)^{-H/2}*|\check\eta|^2$ with $0\ne\eta\in C_c^\infty$), and $J_t(y)=t^{-n/2}J(y/\sqrt t)$. So $J_t\ge c\,p_t$ and $J_t\approx W_R$ for $t=R^{-2}$. $\mathcal Mf$ denotes the Hardy-Littlewood maximal function of $|f|$; $\sup_tP_t|f|\le C\mathcal Mf$.

### 3.2 Sums of caloric functions

Let $u_1,\dots,u_N\ge0$ be bounded and integrable functions on $\mathbf R^n$, $u_j\not\equiv0$, $f_j=P_tu_j$, $S=\sum_jf_j$, $S_0=\sum_ju_j$.

**Lemma 3.1.** Let $1<\mathsf q\le2$ and $0<\gamma<1$. Then for each $j$
$$\int_0^\infty\!\!\int S^{\mathsf q}(f_j/S)^\gamma|\nabla\log f_j|^2dx\,dt\le C_{\mathsf q,\gamma}\int S_0^{\mathsf q}.$$

*Proof.* If $\mathsf G(X,Z)$ is smooth on $0<X\le Z$, then $(\partial_t-\Delta)\mathsf G(f_j,S)=-\sum_{m}\operatorname{Hess}\mathsf G(\partial_mf_j,\partial_mS)$. Take $\mathsf G=C_\gamma Z^{\mathsf q}-X^\gamma Z^{\mathsf q-\gamma}$, $0\le\mathsf G\le C_\gamma Z^{\mathsf q}$. With $u=dX/X$, $v=dZ/Z$, $\delta=\mathsf q-\gamma$,
$$\operatorname{Hess}\mathsf G=C_\gamma\mathsf q(\mathsf q-1)Z^{\mathsf q}v^2+X^\gamma Z^{\mathsf q-\gamma}\big[\gamma u^2+\delta v^2-(\gamma u+\delta v)^2\big]\ge\tfrac12\gamma(1-\gamma)X^\gamma Z^{\mathsf q-\gamma}u^2$$
for large $C_\gamma$, since $[\dots]\ge\frac12\gamma(1-\gamma)u^2-Cv^2$ and $X^\gamma Z^{\mathsf q-\gamma}\le Z^{\mathsf q}$. Integrate over $\mathbf R^n\times(t_1,t_2)$. The integration by parts is justified with a cutoff $\chi(x/\varrho)$: the error is at most $C\varrho^{-2}(t_2-t_1)\int S(t_1)^{\mathsf q}$, and
$\varrho\to\infty$; then let $t_1\to0$, $t_2\to\infty$. $\square$

### 3.3 A hitting lemma

**Lemma 3.2.** Let $0<t_-<t_*$ and let $\Psi\ge0$ be a smooth function on $[t_-,t_*]\times\mathbf R^n$ with $\sup_t\int\Psi(t,x)dx<\infty$ and $(\partial_t-\Delta)\Psi\ge-\mathsf E$, $\mathsf E\ge0$ measurable. Let $B_1,B_2,\dots$ be disjoint balls whose radii $\rho_l$ belong to $\{2^\nu\rho_0:\nu\in\mathbf Z\}$ for some $\rho_0>0$, let
$\tau_l=8\rho_l^2\in[t_-,t_*]$ and suppose $\Psi(\tau_l,\cdot)\ge\psi_0$ on $B_l$. Then
$$\psi_0\sum_l|B_l|\le C\Big(\int\Psi(t_*,x)\,dx+\int_{t_-}^{t_*}\!\!\int\mathsf E\,dx\,dt\Big).$$

*Proof.* We may assume that there are finitely many balls and that $\iint\mathsf E<\infty$. Let $\tau^{(1)}>\tau^{(2)}>\dots$ be the different values of $\tau_l$. We let $t$ decrease from $t_*$, start with the density $\mathsf w=1$, let it move by the heat flow, and at each time $\tau^{(\nu)}$ we remove the mass
which lies in the balls with $\tau_l=\tau^{(\nu)}$. So $\mathsf w(t_*)=1$, between two removal times $\mathsf w(t_1)=P_{t_2-t_1}\mathsf w(t_2^-)$ for $t_1<t_2$, and $\mathsf w(\tau_l^-)=\mathsf w(\tau_l)1_{(\bigcup B)^c}$, the union over the balls with this time; $0\le\mathsf w\le1$. Between two removal times
$\partial_t\mathsf w=-\Delta\mathsf w$ and $|\nabla\mathsf w(t)|\le C(t_2-t)^{-1/2}$. With a cutoff $\chi_\varrho=\chi(x/\varrho)$,
$$\frac d{dt}\int\mathsf w\Psi\chi_\varrho\ge-\int\mathsf w\,\mathsf E\,\chi_\varrho+\int\Psi\big(2\nabla\mathsf w\cdot\nabla\chi_\varrho+\mathsf w\Delta\chi_\varrho\big),$$
and the last integral tends to 0 in $L^1(dt)$ as $\varrho\to\infty$. Hence $\int\mathsf w(t_1)\Psi(t_1)\le\int\mathsf w(t_2^-)\Psi(t_2)+\int_{t_1}^{t_2}\!\int\mathsf w\,\mathsf E\,dx\,dt$. At a removal time
$\int\mathsf w(\tau^-)\Psi(\tau)\le\int\mathsf w(\tau)\Psi(\tau)-\psi_0\cdot(\text{removed mass})$. Adding up, $\psi_0Q\le\int\Psi(t_*)+\iint\mathsf E$, where $Q$ is the total removed mass.

Let $k_l=\mathsf w(\tau_l)1_{B_l}$ be the density removed at $B_l$, so $\sum_l\int k_l=Q$. Since the constant 1 is invariant under the heat flow, just before the removal at time $\tau_l$ we have $1=\mathsf w(\tau_l)+\sum_{m:\tau_m>\tau_l}P_{\tau_m-\tau_l}k_m$. Integrate over $B_l$ and sum:
$$\sum_l|B_l|=Q+\sum_m\sum_{l:\tau_l<\tau_m}\int_{B_l}P_{\tau_m-\tau_l}k_m .$$
If $\tau_l<\tau_m$ then $\rho_l\le\rho_m/2$, so $\frac34\tau_m\le\tau_m-\tau_l\le\tau_m$ and $p_{\tau_m-\tau_l}\le(4/3)^{n/2}p_{\tau_m}$. As the $B_l$ are disjoint, the sum over $l$ is at most $(4/3)^{n/2}\int P_{\tau_m}k_m=(4/3)^{n/2}\int k_m$. So $\sum|B_l|\le(1+(4/3)^{n/2})Q$. $\square$

### 3.4 A local inequality

**Lemma 3.3.** Let $\tau>0$, let $A$ be a symmetric matrix with $a_0\le A\le a_0^{-1}$, $\mathcal A=\nabla\cdot A\nabla$, let $v_1,\dots,v_M\ge0$ be bounded solutions of $\partial_\sigma v=\mathcal Av$ in $[0,\tau]\times\mathbf R^n$ with continuous initial values, positive for $\sigma>0$, let $0<\mathsf p_j\le C_0$ and let
$N_1,\dots,N_M$ be linear subspaces of $\mathbf R^n$, $\pi_j$ the orthogonal projection onto $N_j$. Suppose:

(i) for each $j$ and each vector $d$ of an orthonormal basis of $N_j$ there are bounded solutions $h_0,\dots,h_n$ of the same equation, continuous up to $\sigma=0$, with $|h_\ell|\le C_0v_j$ and $d\cdot\nabla v_j=\mu\sum_{\ell=1}^n\partial_\ell h_\ell+\tau^{-1/2}h_0$;

(ii) $\sum_j\mathsf p_j\,\xi_j\cdot A\xi_j-\big(\sum_j\mathsf p_j\xi_j\big)\cdot A\big(\sum_j\mathsf p_j\xi_j\big)\ge c_0\sum_j|\xi_j|^2-C_0\sum_j|\pi_j\xi_j|^2$ for all $\xi_1,\dots,\xi_M\in\mathbf R^n$.

If $\mu\le\mu_0(a_0,c_0,C_0,M,n)$, then for every $x\in\mathbf R^n$
$$e^{\tau\mathcal A}\Big(\prod_jv_j(0)^{\mathsf p_j}\Big)(x)\le C\prod_jv_j(\tau,x)^{\mathsf p_j},\qquad C=C(a_0,c_0,C_0,M,n).$$

*Proof.* Let $X_j=\nabla\log v_j$, $Y=\sum\mathsf p_jX_j$, $\mathsf V=\prod v_j^{\mathsf p_j}$, let $\varphi$ run over the finitely many quotients $h_\ell/v_j$ of (i), and $\Psi=\mathsf V(1-\eta\sum\varphi^2)$ with $\eta$ so small that $\frac12\mathsf V\le\Psi\le\mathsf V$. We have
$$(\partial_\sigma-\mathcal A)\mathsf V=\mathsf V\Big[\sum\mathsf p_jX_j\cdot AX_j-Y\cdot AY\Big],\qquad(\partial_\sigma-\mathcal A)\varphi=2X_j\cdot A\nabla\varphi\quad(\varphi=h_\ell/v_j),$$
hence $(\partial_\sigma-\mathcal A)\varphi^2=4\varphi X_j\cdot A\nabla\varphi-2\nabla\varphi\cdot A\nabla\varphi$, and, since $\nabla\mathsf V=\mathsf VY$ and $|\varphi|\le C_0$,
$$(\partial_\sigma-\mathcal A)\Psi\ge\mathsf V\Big[\tfrac12c_0\sum|X_j|^2-C_0\sum|\pi_jX_j|^2+\eta a_0\sum|\nabla\varphi|^2-C\eta\sum|X_j|^2\Big].$$
By (i), $d\cdot X_j=\mu\sum_\ell(\partial_\ell\varphi_\ell+\varphi_\ell X_{j\ell})+\tau^{-1/2}\varphi_0$, so $|\pi_jX_j|^2\le C\mu^2(\sum|\nabla\varphi|^2+|X_j|^2)+C\tau^{-1}$. Choose $\eta$ and then $\mu_0$ small. Then $(\partial_\sigma-\mathcal A)\Psi\ge-C\tau^{-1}\mathsf V\ge-2C\tau^{-1}\Psi$. Hence
$\sigma\mapsto e^{2C\sigma/\tau}e^{(\tau-\sigma)\mathcal A}\Psi(\sigma)(x)$ is non-decreasing on $(0,\tau)$. (Differentiate $\int k_{\tau-\sigma}(x-y)\Psi(\sigma,y)\chi(y/\varrho)dy$, $k$ the kernel of $e^{\cdot\mathcal A}$; $\Psi$ is bounded, and the terms with derivatives of $\chi$ tend to 0 for
$\varrho\to\infty$.) As $\sigma\to\tau$ it tends to $e^{2C}\Psi(\tau,x)\le C\mathsf V(\tau,x)$; as $\sigma\to0$, Fatou's lemma and $\Psi\ge\frac12\mathsf V$ give the lower bound $\frac12e^{\tau\mathcal A}(\mathsf V(0))(x)$. $\square$

### 3.5 Enriched waves

Let $\mu\in(0,1)$ and let $F$ be a wave of index $i$ with tolerance $\kappa\le c_1\mu$, where $c_1$ is a small constant depending on $n$ only. Let $\beta(v)=c(1+v^2)^{-n-1}$ be a probability density on $\mathbf R$. $U=U(F)=U(F;\mu)$ is the function with the components
$$\prod_{\ell\in W}\frac{g_\ell(D)}{\mu}\;e\Big(\frac{v\,w(D)}{\varepsilon s^2}\Big)F,\qquad W\text{ a finite word in }\{1,\dots,n\},\ v\in\mathbf R,$$
and $|U|^2$ is the sum over $W$ and the integral against $\beta(v)dv$. By Lemma 2.2(b), applied with a cutoff of $g$, each letter $g_\ell(D)/\mu$ has norm $\le\frac1{4\sqrt n}$, and $\|e(vw(D)/(\varepsilon s^2))f\|_*\le(1+|v|)^n\|f\|_*$. So $U$ is a wave with the same labels, $U=\sum_\theta u_\theta$ with
$\|u_\theta\|_*^2\le C\|f_\theta\|_*^2$, $E(U)\le CE(F)$. $F\mapsto U(F)$ is linear and commutes with the formation of partial sums. For $P:\mathbf R\to$ Hilbert space with spectrum in $[-1,1]$,
$$|P(0)|^2\le C\int|P|^2\beta,\qquad\int|P(v+h)|^2\beta(v)dv\le C(1+|h|)^{2n+2}\int|P|^2\beta .\tag{3.2}$$
Hence $|F|^2\le C|U|^2$.

**Lemma 3.4.** $u=|U|^2$ satisfies $\partial_iu=\mu\sum_{\ell=1}^n\partial_\ell H_\ell+s^2J$ with $|H_\ell|\le2u$ and $|J|\le Cu$.

*Proof.* Write $U=(U_{W,v})$. On the frequency side $\partial_i\langle U_{W,v},U_{W,v}\rangle$ has the factor $2\pi i(z_i-z_i')$, and by (2.2) $z_i-z_i'=-C_i(g+g')\cdot(z-z')+C_i(w-w')$. Hence
$$\partial_iu=-2C_i\mu\sum_\ell\partial_\ell\operatorname{Re}\sum_W\int\langle U_{\ell W,v},U_{W,v}\rangle\beta(v)dv+C_i\varepsilon s^2\sum_W\int\partial_v\langle U_{W,v},U_{W,v}\rangle\,\beta(v)dv .$$
$\sum_W|U_{\ell W,v}|^2\le\sum_W|U_{W,v}|^2$; in the last term integrate by parts in $v$ and use $|\beta'|\le C\beta$. $\square$

**Lemma 3.5.** Let $F$ be a wave with $m(F)\le1$ and spectra in a ball of radius $\kappa\le1$. (a) $|F(x)|^2\le C\,W_1*|F|^2(x)$. (b) For $0<\vartheta\le1$ and $t\ge\vartheta s^{-2}$, $\|P_t|F|^2\|_\infty\le C_\vartheta$.

*Proof.* (a) For fixed $\omega$ the function $F^\omega$ is, up to a character, reproduced by a fixed Schwartz kernel; use Cauchy-Schwarz and sum over $\omega$. (b) $|F|^2=\sum_{\theta,\theta'}\langle f_\theta,f_{\theta'}\rangle$, and for $\theta\ne\theta'$ the spectrum of $\langle f_\theta,f_{\theta'}\rangle$ lies in
$\{|\zeta|\ge s\operatorname{dist}(\theta,\theta')\}$ by (W3). $P_t$ acts on functions with spectrum in $\{|\zeta|\ge x\}$ with norm $\le Ce^{-ctx^2}$ on $L^\infty$. So $\|P_t|F|^2\|_\infty\le C\sum_{\theta,\theta'}e^{-c\vartheta\operatorname{dist}(\theta,\theta')^2}\|f_\theta\|_\infty\|f_{\theta'}\|_\infty\le C_\vartheta m(F)$, by the packing
bound after (2.2) and Schur's test ($\operatorname{dist}(\theta,\theta):=0$). $\square$

### 3.6 Linear algebra

**Lemma 3.6.** Let $\mathsf p_1,\dots,\mathsf p_M>0$ and let $\mathcal K$ be a compact set of $M$-tuples $(E_1,\dots,E_M)$ of linear subspaces of $\mathbf R^n$ (with fixed dimensions) such that for every tuple in $\mathcal K$
$$\sum_j\mathsf p_j\dim(E_j\cap Z)<\dim Z\qquad\text{for all linear subspaces }Z\ne0\text{ of }\mathbf R^n.\tag{3.3}$$
Then there are $a_0,c_0,C_0>0$, depending on $\mathcal K$ and the $\mathsf p_j$ only, such that for every tuple in $\mathcal K$ there is a symmetric matrix $A$ with $a_0\le A\le1$ for which (ii) in Lemma 3.3 holds with $N_j=E_j^\perp$ (Euclidean orthogonal complement).

*Proof.* Condition (3.3) is stable under small increases of the $\mathsf p_j$, as only finitely many values of dimensions occur; let $\mathsf p_j'=(1+\eta)\mathsf p_j$ satisfy it for one given tuple. Let $\iota_j$ be a matrix whose columns are an orthonormal basis of $E_j$, and
$$\Psi(A)=\log\det A-\sum_j\mathsf p_j'\log\det(\iota_j^TA\iota_j)\qquad(0<A\le1).$$
*$\Psi(A)\to-\infty$ if $\det A\to0$.* Otherwise there is a sequence with bounded $\Psi$, whose eigenvalues $\lambda_1\le\dots\le\lambda_n\le1$ satisfy $\lambda_1\to0$ and whose orthonormal eigenvectors converge to a basis $\mathsf z_1,\dots,\mathsf z_n$. Let $Z_k=\operatorname{span}(\mathsf z_1,..,\mathsf z_k)$ and $I_j=\{k:\dim(E_j\cap Z_k)>\dim(E_j\cap Z_{k-1})\}$. In
the coordinates with respect to $(\mathsf z_k)$, $E_j$ has a basis in echelon form with the leading coordinates $I_j$, so the corresponding minor of $\iota_j$ is not 0, and by the Cauchy-Binet formula $\det(\iota_j^TA\iota_j)\ge c\prod_{k\in I_j}\lambda_k$. With $a_k=1-\sum_j\mathsf p_j'1_{k\in I_j}$ and
$S_k=\sum_{i\le k}a_i=k-\sum_j\mathsf p_j'\dim(E_j\cap Z_k)\ge c>0$ we get by Abel summation
$$\Psi(A)\le\sum_ka_k\log\lambda_k+C=\sum_{k<n}S_k\log\frac{\lambda_k}{\lambda_{k+1}}+S_n\log\lambda_n+C\le c\log\lambda_1+C\to-\infty,$$
a contradiction. So $\Psi$ has a maximum on $\{0<A\le1\}$ at some $A$. As $A-\epsilon Y$ is admissible for $Y\ge0$ and small $\epsilon>0$, the derivative there gives $\operatorname{tr}\big[(A^{-1}-\sum_j\mathsf p_j'Q_j)Y\big]\ge0$, $Q_j=\iota_j(\iota_j^TA\iota_j)^{-1}\iota_j^T$. Hence $\sum_j\mathsf p_j'Q_j\le A^{-1}$. $\Pi_j:=Q_jA$ is the
projection to $E_j$ which is orthogonal for the inner product $\langle x,y\rangle_A=x\cdot Ay$, and $|\Pi_jy|_A^2=y\cdot AQ_jAy$. So $\sum_j\mathsf p_j|\Pi_jy|_A^2\le(1+\eta)^{-1}|y|_A^2$. If $\xi_j\in E_j$ and $y=\sum_j\mathsf p_j\xi_j$, then
$$|y|_A^2=\sum_j\mathsf p_j\langle\Pi_jy,\xi_j\rangle_A\le(1+\eta)^{-1/2}|y|_A\Big(\sum_j\mathsf p_j|\xi_j|_A^2\Big)^{1/2} .$$
So the quadratic form on the left side of (ii) is positive definite on $\{(\xi_j):\pi_j\xi_j=0\ \forall j\}$, and therefore it is $\ge c_0\sum|\xi_j|^2-C_0\sum|\pi_j\xi_j|^2$ on all $(\xi_j)$. With the same $A$ and with $c_0/2$, $2C_0$ this remains true for all tuples near the given one. Use the compactness of $\mathcal K$. $\square$

## 4. Products of caloric functions

### 4.1 Setting

In this section $1\le N\le n-1$ and $V=\operatorname{span}(e_{N+1},\dots,e_n)$; $\nabla_V$ is the gradient in the directions of $V$. Let $u_1,\dots,u_N\ge0$ be bounded and integrable smooth functions on $\mathbf R^n$ with bounded derivatives, $u_j\not\equiv0$, such that with $C_0,\mu,w_0>0$
$$\partial_ju_j=\mu\sum_{\ell=1}^n\partial_\ell H_{j\ell}+w_0J_j,\qquad|H_{j\ell}|\le C_0u_j,\ |J_j|\le C_0u_j\qquad(1\le j\le N),\tag{4.1}$$
$H_{j\ell},J_j$ smooth with bounded derivatives. So the direction $e_j$ is "good" for the function $u_j$, and the directions of $V$ are good for none of them. Let $f_j=P_tu_j$, $h_{j\ell}=P_tH_{j\ell}$, $S=\sum_jf_j$.

Let $w>0$ with
$$(N-1)w<1,\qquad q\le q_1:=Nw\le2,\qquad\kappa_0:=1-\frac q{q_1}\in[0,1),\tag{4.2}$$
$\Theta_0\in(0,\infty)$ and $G(z)=z(1+z/\Theta_0)^{-\kappa_0}$ for $z>0$. We consider
$$\Phi=G\Big(\prod_{j\le N}f_j^w\Big),\qquad D=\Big(t\sum_{j\le N}|\nabla\log f_j|^2\Big)^{1/2},\qquad\mathcal E(t_1)=\int_{t_1}^\infty\!\!\int\Phi D^2\,dx\,\frac{dt}t .$$
In the recursion we shall take $q_1=q$, so that $G(z)=z$. In Section 4 the constants $C,c$ depend on $n,N,w,q,C_0$ only, not on $\Theta_0,\mu,w_0$ or the functions; $C_\zeta$ etc. depend in addition on $\zeta$. The *$\Phi D^2$-measure* is the measure $\Phi D^2dx\frac{dt}t$ on
$(0,\infty)\times\mathbf R^n$.

*Properties of $G$.* $zG'(z)/G(z)=1-\kappa_0\frac{z/\Theta_0}{1+z/\Theta_0}\in[1-\kappa_0,1]$, $G$ is concave, $z^2|G''|\le CG$, and
$$G(\lambda z)\le\lambda^{1-\kappa_0}G(z)\ (0<\lambda\le1),\qquad G(\lambda z)\le\lambda G(z)\ (\lambda\ge1),\qquad G(z)\le\min\big(z,\Theta_0^{\kappa_0}z^{q/q_1}\big).\tag{4.3}$$
Hence $\Phi\le\Theta_0^{\kappa_0}\prod_jf_j^{q/N}\le\Theta_0^{\kappa_0}S^q(f_i/S)^\gamma$ for each $i$, with $\gamma=\min(\frac qN,\frac12)$, and similarly $\Phi\le S^{q_1}(f_i/S)^\gamma$. By Lemma 3.1, with $t_1$ as initial time,
$$\int\Phi(t_1)\,dx+\mathcal E(t_1)\le C\min\Big(\Theta_0^{\kappa_0}\int S(t_1)^q\,dx,\ \int S(t_1)^{q_1}dx\Big)\qquad(t_1\ge0).\tag{4.4}$$
In particular $\mathcal E(0)<\infty$.

### 4.2 The energy inequality

**Lemma 4.1.** There are $\mu_0,c_1',c_2,\eta>0$ and $C_3$ such that the following holds if $\mu\le\mu_0$. Let
$$\mathcal B=\{(t,x):\sqrt t\,|\nabla_V\log f_j|\ge c_1'D\ \text{ for all }j\le N\},\qquad\Psi=e^{C_3w_0^2t}\,\Phi\Big(1-\eta\sum_{j,\ell}(h_{j\ell}/f_j)^2\Big).$$
Then for $w_0^2t\le1$ we have $\frac12\Phi\le\Psi\le C\Phi$ and $(\partial_t-\Delta)\Psi\ge c_2\Phi D^2/t-C\,1_{\mathcal B}\,\Phi D^2/t$. Consequently, for $0\le t_1<t_2$ with $w_0^2t_2\le1$,
$$\int\Phi(t_1)dx+\mathcal E(t_1)\le C\Big(\int\Phi(t_2)dx+\mathcal E(t_2)+\iint_{\mathcal B,\,t_1\le t\le t_2}\Phi D^2dx\frac{dt}t\Big).\tag{4.5}$$

*Proof.* Let $X_j=\nabla\log f_j$, $z=\prod f_j^w$, and $\mathsf Q(\xi)=w\sum_j\xi_j^2-w^2(\sum_j\xi_j)^2$ for $\xi\in\mathbf R^N$. Since $G''\le0$,
$$(\partial_t-\Delta)\Phi=G'(z)(\partial_t-\Delta)z-G''(z)|\nabla z|^2\ge zG'(z)\sum_{m=1}^n\mathsf Q(X_{1m},\dots,X_{Nm}).$$
By $(N-1)w<1$ and the Cauchy-Schwarz inequality
$$\mathsf Q(\xi)\ge c\sum_j\xi_j^2-C\xi_{i_0}^2\qquad\text{for each }i_0\in\{1,\dots,N\}.\tag{4.6}$$
Let $\varphi$ run over the functions $h_{j\ell}/f_j$. As in the proof of Lemma 3.3,
$$(\partial_t-\Delta)\Big[\Phi\Big(1-\eta\sum\varphi^2\Big)\Big]\ge\Phi\Big[\Big(1-\eta\sum\varphi^2\Big)\frac{zG'(z)}{G(z)}\sum_m\mathsf Q(X_{1m},..,X_{Nm})+\eta\sum|\nabla\varphi|^2-C\eta\sum|X_j|^2\Big].$$
For $m\le N$ take $i_0=m$ in (4.6); by (4.1), $X_{mm}^2\le C\mu^2(\sum_\ell|\nabla\varphi_{m\ell}|^2+|X_m|^2)+Cw_0^2$. For the $m>N$: if $(t,x)\notin\mathcal B$, there is $i_0$ with $\sqrt t|\nabla_V\log f_{i_0}|<c_1'D$; use this $i_0$ for all $m>N$; the error is at most $Cc_1'^2D^2/t$. If
$(t,x)\in\mathcal B$, use $\mathsf Q(\xi)\ge-C\sum\xi_j^2$. Choosing $\eta$, then $\mu_0$ and $c_1'$ small, we get the lower bound $\Phi[2c_2D^2/t-Cw_0^2-C1_{\mathcal B}D^2/t]$. The factor $e^{C_3w_0^2t}\in[1,e^{C_3}]$ removes the term $Cw_0^2\Phi$ if $C_3$ is large. For (4.5) integrate over $t_1<t<t_2$
(with a cutoff $\chi(x/\varrho)$, $\varrho\to\infty$, as in Lemma 3.1; $\Phi(t)$ is integrable by (4.4). For $t_1=0$ use Fatou's lemma, as $\Phi(t)\to\Phi(0)$ pointwise). $\square$

From now on $\mu_0$ is the minimum of the number $\mu_0$ of Lemma 4.1 and of the threshold of Lemma 3.3 for $M=N$, $a_0=1$ and the constants which (4.6) gives in the proof of Lemma 4.4. [editor, A 2]

### 4.3 Comparison of scales

Let $\mathcal G=\sqrt\Phi\,\big(1,(e^{i\upsilon\log f_j})_{j\le N,\,\upsilon\in[0,1]}\big)$ with values in $\mathbf C\oplus L^2([0,1];\mathbf C^N)$; $|\mathcal G|^2=(N+1)\Phi$.

**Lemma 4.2.** (a) If $|\log f_j(t,x)-\log f_j(t',x')|\ge2$ for some $j$, then $|\mathcal G(t,x)-\mathcal G(t',x')|^2\ge\frac12\big(\Phi(t,x)+\Phi(t',x')\big)$. In general, $|\mathcal G(t,x)-\mathcal G(t',x')|^2\ge c\,\Phi(t,x)\min\big(1,|\log f_j(t,x)-\log f_j(t',x')|^2\big)$ for each $j$.

(b) For $k=0,1,2,\dots$ and $t_1\ge0$: $\displaystyle\int_{t_1}^\infty\!\int|\mathcal G(2^kt,x)-\mathcal G(t,x)|^2dx\frac{dt}t\le Ck^2\,\mathcal E(t_1/2).$

(c) For $R\ge1$, $|y|\le R$, $\varsigma\in\{1,\frac12\}$ and $t_1\ge0$: $\displaystyle\int_{t_1}^\infty\!\int|\mathcal G(\varsigma t,x+\sqrt ty)-\mathcal G(t,x)|^2dx\frac{dt}t\le C\log^2(4R)\,\mathcal E(t_1/4).$

*Proof.* (a) Let $\Phi_1,\Phi_2$ be the two values of $\Phi$ and $X$ the difference of the logarithms. $\int_0^1|\sqrt{\Phi_1}e^{i\upsilon X}-\sqrt{\Phi_2}|^2d\upsilon=\Phi_1+\Phi_2-2\sqrt{\Phi_1\Phi_2}\,\frac{\sin X}X\ge\frac12(\Phi_1+\Phi_2)$ if $|X|\ge2$. If $|X|\le2$, the distance of
$\sqrt{\Phi_1}$ from the ray in direction $e^{\pm i\upsilon X}$ is at least $\sqrt{\Phi_1}|\sin(\upsilon X)|\ge c\sqrt{\Phi_1}\,\upsilon|X|$.

(b) Let $e_0=\Phi\sum|\nabla\log f_j|^2=\Phi D^2/t$. By the properties of $G$, $|\nabla\mathcal G|^2\le Ce_0$ and $|(\partial_t-\Delta)\Phi|\le Ce_0$. We claim
$$\|\mathcal G(2t)-\mathcal G(t)\|_2^2\le C\Big(t\int e_0(t)dx+\int_{t/2}^{4t}\!\!\int e_0\,dx\,dt'\Big).\tag{4.7}$$
Let $G_0=\sqrt{\Phi(t)}$, $0\le\tau\le3t$. By the triangle inequality in $L^2(p_\tau(y)dy)$, $|\sqrt{P_\tau(G_0^2)}-G_0|^2(x)\le\int p_\tau(y)|G_0(x-y)-G_0(x)|^2dy$, so $\|\sqrt{P_\tau(G_0^2)}-G_0\|_2^2\le C\tau\|\nabla G_0\|_2^2$. By (H3) and (4.3), $e_0$ is bounded on
$[t,4t]\times\mathbf R^n$ (for each $j$, $\Phi\log(2^{n/2}f_j(2t)/f_j(t))$ is bounded, since $\Phi\le C_{\Theta_0,u}f_j^{\gamma}$ and $f_j(2t)$ is bounded), so Duhamel's formula holds for the bounded function $\Phi$ and $\|\Phi(t+\tau)-P_\tau\Phi(t)\|_1\le C\int_t^{4t}\!\int e_0$. With
$(\sqrt x-\sqrt y)^2\le|x-y|$ we see that $\|\sqrt{\Phi(t+\tau)}-\sqrt{\Phi(t)}\|_2^2$ is bounded by the right side of (4.7). Where $\Phi(4t)>4\Phi(t)$ we have
$|\mathcal G(2t)-\mathcal G(t)|^2\le C(\Phi(2t)+\Phi(t))\le C|\sqrt{\Phi(4t)}-\sqrt{\Phi(t)}|^2+C|\sqrt{\Phi(2t)}-\sqrt{\Phi(t)}|^2$. Now let $\Phi(4t,x)\le4\Phi(t,x)$. Then $z(4t,x)\le Cz(t,x)$ by (4.3), and by (H1), $f_j(4t,x)\le Cf_j(t,x)$ for all $j$. So $f_j(t',y)$ is comparable with
$f_j(t,x)$ on $\mathcal Q=\{|x-y|\le\sqrt t,\frac34t\le t'\le2t\}$: the upper bound follows from $p_{t'}(y-z)\le Cp_{4t}(x-z)$; for the lower bound note that the part $|z-x|>R_0\sqrt t$ of $\int p_t(x-z)u_j(z)dz$ is at most $Ce^{-cR_0^2}f_j(4t,x)\le\frac12f_j(t,x)$ for a large constant $R_0$. The
interior estimate for the caloric functions $\nabla f_j$ gives $|\Delta f_j(t',x)|^2\le Ct^{-1}\operatorname{avg}_{\mathcal Q}|\nabla f_j|^2$ for $t\le t'\le2t$. Hence $|\mathcal G(2t,x)-\mathcal G(t,x)|^2\le C\Phi(t,x)\sum|\log f_j(2t,x)-\log f_j(t,x)|^2\le Ct\operatorname{avg}_{\mathcal Q}e_0$. Integrate
in $x$; this proves (4.7). Integrating (4.7) against $dt/t$ over $t\ge t_1$ gives (b) for $k=1$; the general case follows from the triangle inequality in $L^2(dx\,dt/t)$.

(c) Go from time $\varsigma t$ to $t'=4^{\nu}t$, where $R\le2^\nu\le2R$, by $O(\log4R)$ doublings, using (b). At time $t'$ translate: $\|\mathcal G(t',\cdot+\sqrt ty)-\mathcal G(t')\|_2^2\le R^2t\|\nabla\mathcal G(t')\|_2^2\le Ct'\int e_0(t')$. Then go back to $t$, and use the triangle
inequality in $L^2(dx\,dt/t)$. $\square$

**Lemma 4.3** (fast growth is rare). There is $G_0\ge1$, and for every $\zeta>0$ there is $C_\zeta\ge1$, such that for every $t_1\ge0$, outside a subset of $\{t\ge t_1\}$ of $\Phi D^2$-measure $\le\zeta\mathcal E(t_1/2)$,
$$f_j(2^kt,x)\le C_\zeta2^{G_0k}f_j(t,x)\quad(k=0,1,2,\dots;\ j\le N),\qquad D(t,x)^2\le C_\zeta.\tag{4.8}$$

*Proof.* Suppose $f_i(2^kt,x)>A_12^{G_0k}f_i(t,x)$ for some $i$ and $k\ge1$. By (H1) for the other functions, $z(2^kt,x)/z(t,x)\ge A_1^w2^{(G_0-n(N-1)/2)wk}$, so by (4.3) $\varrho:=\Phi(2^kt,x)/\Phi(t,x)\ge A2^k$ with $A=A_1^{w(1-\kappa_0)}$, if $G_0$ is large. Again by (H1) and (4.3), for every $j$
$$\frac{f_j(2t,x)}{f_j(t,x)}\le C2^{Ck}\frac{f_j(2^kt,x)}{f_j(t,x)}\le C2^{Ck}\Big(\frac{z(2^kt,x)}{z(t,x)}\Big)^{1/w}\le C2^{Ck}\varrho^C .$$
So by (H3) $D^2\le C(k+\log\varrho)+C\le C'\varrho^{1/2}$, and if $A\ge4$
$$\Phi D^2\le C'\varrho^{-1/2}\Phi(2^kt,x)\le4C'(A2^k)^{-1/2}\big|\sqrt{\Phi(2^kt,x)}-\sqrt{\Phi(t,x)}\big|^2 .$$
By Lemma 4.2(b) the $\Phi D^2$-measure of all these points with $t\ge t_1$ is at most $C\sum_k(A2^k)^{-1/2}k^2\mathcal E(t_1/2)\le CA^{-1/2}\mathcal E(t_1/2)$. Take $A_1$ large. At the other points the first part of (4.8) holds, and the second one follows from (H3) (enlarge $C_\zeta$). $\square$

### 4.4 Growth in the directions of $V$ is rare

Let $d=\dim V=n-N$, $k(\upsilon)=c\,e^{-\sqrt{1+|\upsilon|^2}}$ a probability density on $V$, $k_T(\upsilon)=T^{-d/2}k(\upsilon/\sqrt T)$, and $k_T*_Vf(x)=\int_Vk_T(\upsilon)f(x-\upsilon)d\upsilon$.

**Lemma 4.4.** If $\mu\le\mu_0$, $w_0^2T\le1$, $t\ge0$ and $m\le N$, then for every $x$
$$P_T\Big[\prod_{j\ne m}f_j(t)^w\,(k_T*_Vf_m(t))^w\Big](x)\le C\prod_{j\ne m}f_j(t+T,x)^w\,\big(k_T*_Vf_m(t+T)(x)\big)^w .$$

*Proof.* Lemma 3.3 with $A=I$, $\tau=T$, $v_j(\sigma)=f_j(t+\sigma)$ for $j\ne m$, $v_m(\sigma)=k_T*_Vf_m(t+\sigma)$, $\mathsf p_j=w$, $N_j=\mathbf Re_j$ for $j\ne m$ and $N_m=\mathbf Re_m\oplus V$. (i) follows from (4.1) and $w_0\le T^{-1/2}$; for $d\in V$, $|d|=1$, we have $|d\cdot\nabla k_T|\le T^{-1/2}k_T$, so
$d\cdot\nabla v_m=T^{-1/2}h_0$ with $|h_0|\le v_m$. (ii) is (4.6), applied for each coordinate $m'$ of the vectors $\xi_j$, with $i_0=m'$ if $m'\le N$ and $i_0=m$ if $m'>N$. $\square$

**Lemma 4.5.** Let $m\le N$. For every $\zeta\in(0,1]$ and every $\mathsf C\ge1$ there is $H_*(\zeta,\mathsf C)$ such that the following holds for each power $H_1\ge H_*(\zeta,\mathsf C)$ of 2, with $K_1=\lceil C_*\log_2H_1\rceil$, $C_*$ depending on $n,N,w,q,C_0$ only. Let $\mathcal Z_m$ be the set of the $(t,x)$ which satisfy (4.8) with $\mathsf C$ in the place of $C_\zeta$, $w_0^2H_1t\le1$ and
$$\big|\{\upsilon\in V:|\upsilon|\le\sqrt T,\ f_m(t,x+\upsilon)\ge(T/t)^{1/2}f_m(t,x)\}\big|\ge\tfrac12|B_V(\sqrt T)|\quad\text{for }T=H_1t\text{ and for }T=2^{K_1-4}t .$$
Then for $t_1\ge0$ the $\Phi D^2$-measure of $\mathcal Z_m\cap\{t\ge t_1\}$ is at most $\zeta\,\mathcal E(t_1/2)$, if $\mu\le\mu_0$. [editor, A 1; new is the parameter $\mathsf C$, which stands in the proof where the audited version had $C_\zeta$]

*Proof.* Fix $t$, let $T_1=H_1t$ and let $B$ be a ball of radius $\sqrt{T_1}$ with centre $x_0$ which contains a point $x$ of $\mathcal Z=\{x:(t,x)\in\mathcal Z_m\}$. Let $\gamma_1=\frac12w(1-\kappa_0)$. The constants $C,c$ do not depend on $\zeta$ or $\mathsf C$.

*Step 1.* For $x'\in\mathcal Z$, the condition with $T=T_1$ gives $f_m(t,x')\le CH_1^{-1/2}\,k_{T_1}*_Vf_m(t)(x')$. Put $\tilde z=\prod_{j\ne m}f_j(t)^w(k_{T_1}*_Vf_m(t))^w$. By (4.3) $\Phi(t)\le CH_1^{-\gamma_1}G(\tilde z)$ on $\mathcal Z$. Since $G$ is concave and increasing, Jensen's inequality and Lemma 4.4 give
$$\operatorname*{avg}_B\Phi(t)1_{\mathcal Z}\le CP_{T_1}[\Phi(t)1_{\mathcal Z}](x_0)\le CH_1^{-\gamma_1}G\big(P_{T_1}\tilde z(x_0)\big)\le CH_1^{-\gamma_1}G\Big(\prod_{j\ne m}f_j(t+T_1,x_0)^w\big(k_{T_1}*_Vf_m(t+T_1)(x_0)\big)^w\Big).$$
By (H2) $f_j(t+T_1,x_0)\le Cf_j(4T_1,x)$, and $f_m(t+T_1,x_0-\upsilon)\le C2^{Ci}f_m(4^{i+1}T_1,x)$ for $|\upsilon|\le2^i\sqrt{T_1}$, $i\ge0$. Hence, with $f^\sharp:=\max_{i\ge1}e^{-2^{i-3}}f_m(4^iT_1,x)$,
$$\operatorname*{avg}_B\Phi(t)1_{\mathcal Z}\le CH_1^{-\gamma_1}\varrho_B,\qquad\varrho_B:=G\Big(\prod_{j\ne m}f_j(4T_1,x)^w\,(f^\sharp)^w\Big).\tag{4.9}$$

*Step 2.* We show: there are numbers $T',T''\in\{2^at:0\le a\le K_1\}$ and a set $Q_B$ such that
$$|B|\,\varrho_B\le C\,\frac{|B|}{|Q_B|}\int_{Q_B}|\mathcal G(T',y)-\mathcal G(T'',y)|^2dy,\tag{4.10}$$
where $Q_B$ is either the ball $|y-x|\le\sqrt{T_1}$ or the cylinder $\{|(y-x)_V|\le2\sqrt{T''},\ |(y-x)_{V^\perp}|\le\sqrt{T_1}\}$. Let $A_1$ be a large constant which does not depend on $\zeta$ or $\mathsf C$. Below, $H_1\ge H_*(\zeta,\mathsf C)$ is used without mention, and $y$ is a point with $|y-x|\le\sqrt{T_1}$ in the cases (a), (b).

(a) *$f^\sharp>e^{A_1}f_m(4T_1,x)$.* Let $i$ be the index of the maximum, so $f_m(4^iT_1,x)\ge e^{2^{i-3}}e^{A_1}f_m(4T_1,x)$ and $i\ge2$. By (4.8) and (H1) $f_m(4^iT_1,x)\le\mathsf C\,(4^iH_1)^{G_0}(4H_1)^{n/2}f_m(4T_1,x)$; so $2^i\le C\log H_1$. By (H2) $f_m(4^{i+1}T_1,y)\ge cf_m(4^iT_1,x)$ and
$f_m(T_1,y)\le Cf_m(4T_1,x)$. So these numbers differ by a factor $\ge e^2$, and by Lemma 4.2(a) $|\mathcal G(4^{i+1}T_1,y)-\mathcal G(T_1,y)|^2\ge\frac12\Phi(4^{i+1}T_1,y)$. By (H2) again, $\prod_jf_j(4^{i+1}T_1,y)^w\ge c4^{-Ci}e^{w2^{i-3}}\prod_{j\ne m}f_j(4T_1,x)^w(f^\sharp)^w$, and
$4^{-Ci}e^{w2^{i-3}}\ge c$. So $\Phi(4^{i+1}T_1,y)\ge c\varrho_B$, and (4.10) holds with the ball.

In the other cases $f^\sharp\le e^{A_1}f_m(4T_1,x)$, so $\varrho_B\le C\,\Phi(4T_1,x)$, where $C$ may depend on $A_1$.

(b) *There are $j\le N$ and $T\in\{2^a\cdot4T_1:a\ge1\}$, $T\le2^{K_1-2}t$, with $|\log f_j(T,x)-\log f_j(4T_1,x)|\ge A_1$.* Let $T_2$ be the smallest such $T$. All $\log f_{j'}$ change by less than $A_1$ from $4T_1$ to $T_2/2$. If $f_j(T_2,x)\ge e^{A_1}f_j(4T_1,x)$, then by (H2)
$f_j(4T_2,y)\ge cf_j(T_2,x)\ge ce^{A_1}f_j(T_1,y)$, and $f_{j'}(4T_2,y)\ge cf_{j'}(T_2/2,x)\ge ce^{-A_1}f_{j'}(4T_1,x)$ for all $j'$; so $|\mathcal G(4T_2,y)-\mathcal G(T_1,y)|^2\ge\frac12\Phi(4T_2,y)\ge c\,\Phi(4T_1,x)$. If $f_j(T_2,x)\le e^{-A_1}f_j(4T_1,x)$, then
$f_j(T_2/4,y)\le Cf_j(T_2,x)\le C'e^{-A_1}f_j(16T_1,y)$, and $|\mathcal G(16T_1,y)-\mathcal G(T_2/4,y)|^2\ge\frac12\Phi(16T_1,y)\ge c\,\Phi(4T_1,x)$. So (4.10) holds with the ball.

(c) *There are no such $j$ and $T$.* Let $T''=2^{K_1-4}t$ and let $\Upsilon$ be the set of the $\upsilon$ in the definition of $\mathcal Z_m$ for $T=T''$. Let $\upsilon\in\Upsilon$ and $|y-x-\upsilon|\le\sqrt{T_1}$. By (H2) and (4.8)
$$f_m(4T_1,y)\ge c(4H_1)^{-n/2}f_m(t,x+\upsilon)\ge c\,\mathsf C^{-1}(4H_1)^{-n/2-G_0}2^{(K_1-4)/2}f_m(4T_1,x)\ge e^{3A_1}f_m(4T_1,x),$$
if $C_*$ is large. On the other hand $f_m(T'',y)\le Cf_m(4T'',x)\le Ce^{A_1}f_m(4T_1,x)$. So $|\mathcal G(4T_1,y)-\mathcal G(T'',y)|^2\ge\frac12\Phi(T'',y)$, and since $f_{j}(T'',y)\ge cf_{j}(T''/2,x)\ge ce^{-A_1}f_{j}(4T_1,x)$ for all $j$, this is $\ge c\,\Phi(4T_1,x)$. The set of these $y$ is contained in the
cylinder and has measure $\ge c|Q_B|$, since $|\Upsilon|\ge\frac12|B_V(\sqrt{T''})|$. This proves (4.10).

*Step 3.* Cover $\mathbf R^n$ by balls $B$ of radius $\sqrt{T_1}$ with bounded overlap. For given $T',T''$ and a given type of $Q_B$ we have $\sum_B\frac{|B|}{|Q_B|}1_{Q_B}(y)\le C$, because the balls $B$ with $y\in Q_B$ lie in a translate of $CQ_B$. So by (4.9), (4.10)
$$\int\Phi(t)1_{\mathcal Z}dx\le CH_1^{-\gamma_1}\sum_{0\le a<a'\le K_1}\|\mathcal G(2^at)-\mathcal G(2^{a'}t)\|_2^2 .$$
On $\mathcal Z_m$, $D^2\le\mathsf C$. Integrate over $t\ge t_1$ and use Lemma 4.2(b): the $\Phi D^2$-measure is at most $C\,\mathsf C\,H_1^{-\gamma_1}K_1^4\,\mathcal E(t_1/2)\le\zeta\,\mathcal E(t_1/2)$, if $H_1\ge H_*(\zeta,\mathsf C)$. $\square$

### 4.5 Polynomials

**Lemma 4.6.** Let $\mathsf P$ be a polynomial on $V$ of degree $\le d_0$ and let $R\ge1$. (a) If $\mathsf P(0)=0$, then $\operatorname{avg}_{|\upsilon|\le R}\mathsf P^2\ge c(d_0)R^2|\nabla\mathsf P(0)|^2$. (b) If $\mathsf P\ge0$, $\mathsf P(0)=1$ and $|\nabla\mathsf P(0)|\ge a>0$, then $\mathsf P(\upsilon)\ge2R$ for at
least three quarters of the $\upsilon\in B_V(R)$, provided that $R\ge R(d_0,a)$.

*Proof.* (a) Scale to $R=1$; on the space of polynomials of degree $\le d_0$ all norms are equivalent. (b) Let $\mathsf p(\tau)=\mathsf P(\tau e)$, $e$ the unit vector in the direction of $-\nabla\mathsf P(0)$, and $\mathsf S=\sup_{B_V(R)}\mathsf P$. By scaling $|\mathsf p''|\le C\mathsf SR^{-2}$ on $[0,R/2]$. If $2/a\le R/2$, then
$0\le\mathsf p(2/a)\le1-2+C\mathsf SR^{-2}a^{-2}$, so $\mathsf S\ge ca^2R^2$. By the well-known sublevel estimate $|\{\upsilon\in B_V(R):|\mathsf P|\le\epsilon\mathsf S\}|\le C\epsilon^{1/d_0}|B_V(R)|$; take $\epsilon=2R/\mathsf S\le C/(a^2R)$. $\square$

### 4.6 Detection of a prescribed function

**Proposition 4.7.** Let $\zeta,\sigma_0\in(0,1]$. There are a finite list $\mathcal L$ of Schwartz functions $M$ on $\mathbf R^n$ with $\hat M\in C_c^\infty(\{\xi:\xi_V\ne0\})$ and constants $C_\zeta,H_1\ge1$, $c>0$, depending on $n,N,w,q,C_0,\zeta,\sigma_0$ only, such that the following holds if $\mu\le\mu_0$. Let $t_1\ge0$. Outside a subset of
$\{(t,x):t\ge t_1,\ w_0^2H_1t\le1\}$ of $\Phi D^2$-measure $\le\zeta\,\mathcal E(t_1/4)$ we have (4.8), and for *every* $j\le N$ with $\sqrt t\,|\nabla_V\log f_j(t,x)|\ge\sigma_0D(t,x)>0$ there is $M\in\mathcal L$ with
$$|M_t*u_j(x)|\ge c\,f_j(t,x)D(t,x),\qquad M_t(y)=t^{-n/2}M(y/\sqrt t).$$

(In Wang's Lemma 3.1, after Yang, *some* $j$ is detected, and no structure is needed. A prescribed $j$ can be undetected at points where $f_j$ looks like a non-negative polynomial such as $1+\upsilon^2$, $\upsilon\in V$. Without (4.1) such points can carry a fixed part of the energy, for example if
$u_j=(1+\upsilon^2)1_{|y'|<1,|\upsilon|<R}$, $R$ large, and $u_m=1_{B(0,1)}$ for $m\ne j$, for suitable $n,N,q$. Under (4.1) they do not, by Lemma 4.5.)

*Proof.* (a) *Averages.* By Lemma 4.2(b),(c), Chebyshev's inequality and $\sum_\nu(\nu+2)^{-2}<\infty$, outside a set of $\Phi D^2$-measure $\le\frac\zeta4\mathcal E(t_1/4)$ we have for all $R\in\{1,2,4,\dots\}$
$$\operatorname*{avg}_{y\in\mathbf R^n,|y|\le R}|\mathcal G(\tfrac t2,x+\sqrt ty)-\mathcal G(t,x)|^2+\operatorname*{avg}_{\upsilon\in V,|\upsilon|\le R}|\mathcal G(t,x+\sqrt t\upsilon)-\mathcal G(t,x)|^2\le C_\zeta\Phi D^2\log^4(4R).\tag{4.11}$$
By Lemma 4.3 we may also assume (4.8), up to a set of measure $\le\frac\zeta4\mathcal E(t_1/4)$.

(b) *Limits.* Let $M_1,M_2,\dots$ be a sequence of functions with $\hat M_\nu\in C_c^\infty(\{\xi_V\ne0\})$ which is dense in this space (for the convergence with supports in a fixed compact set). Consider a sequence of families $(u_j)$ as in 4.1 and of points $(t,x)$ with (4.8), (4.11), $D>0$, and a fixed $j$ with
$$\sqrt t|\nabla_V\log f_j|\ge\sigma_0D,\qquad|(M_{\nu'})_t*u_j(x)|<\nu^{-1}f_j(t,x)D\quad(\nu'\le\nu)\tag{4.12}$$
for the $\nu$-th member. Let $X(y)=\log\big(f_j(\frac t2,x+\sqrt ty)/f_j(t,x)\big)$ and $\mathsf H=(e^X-1)/D$. By (H2) and (4.8), $e^X\le C_\zeta(1+|y|)^{C}$, and by Lemma 4.2(a) $|\mathcal G(\frac t2,x+\sqrt ty)-\mathcal G(t,x)|^2\ge c\Phi(t,x)\min(1,X^2)$. So
$\mathsf H^2\le C_\zeta(1+|y|)^C\min(1,X^2)/D^2$, and by (4.11) $\int_{|y|\le R}\mathsf H^2\le C_\zeta R^C$ for $R\ge1$. Along a subsequence $\mathsf H\to\mathsf H^\infty$ weakly in $L^2_{loc}$ and $D\to D_\infty\in[0,C_\zeta]$. If $\hat M\in C_c^\infty(\{\xi_V\ne0\})$, then
$M_t*u_j(x)/(f_j(t,x)D)=\int\tilde M(y)\mathsf H(-y)dy$, where $\tilde M$ is $M$ with the heat flow of time $\frac12$ undone; note $\int\tilde M=0$. By (4.12) and the density, $\mathsf H^\infty$ has its spectrum in $\{\xi_V=0\}$. The functions $P_{1/2}\mathsf H=(f_j(t,x+\sqrt t\,\cdot)/f_j(t,x)-1)/D$ converge locally uniformly,
with their derivatives, to $\mathsf L=P_{1/2}\mathsf H^\infty$. So $\mathsf L(0)=0$, $|\nabla_V\mathsf L(0)|\ge\sigma_0$, and $\upsilon\mapsto\mathsf L(\upsilon)$, $\upsilon\in V$, is a polynomial of degree $\le d_0(\zeta)$, because $|\mathsf L(y)|\le C_\zeta(1+|y|)^{d_0}$ and the spectrum of $\mathsf L$ lies in $\{\xi_V=0\}$. The function
$$\mathsf P(\upsilon):=1+D_\infty\mathsf L(\upsilon)=\lim f_j(t,x+\sqrt t\upsilon)/f_j(t,x)\qquad(\upsilon\in V)$$
(locally uniform limit) is a non-negative polynomial with $\mathsf P(0)=1$ and $|\nabla\mathsf P(0)|\ge\sigma_0D_\infty$.

(c) *A lower bound for $D_\infty$.* Since $\min(1,\log^2x)\ge c\min(1,(x-1)^2)$ for $x>0$, Lemma 4.2(a) and the second average in (4.11), divided by $\Phi D^2$, give in the limit
$$\operatorname*{avg}_{|\upsilon|\le R}\min(D_\infty^{-2},\mathsf L(\upsilon)^2)\le C_\zeta\log^4(4R)\qquad(R=1,2,4,\dots).$$
If $C_\zeta(1+R)^{d_0}\le D_\infty^{-1}$ (all $R$, if $D_\infty=0$), the minimum is $\mathsf L^2$, and Lemma 4.6(a) gives $c\sigma_0^2R^2\le C_\zeta\log^4(4R)$. So such $R$ are bounded, and $D_\infty\ge D_0$ with $D_0=D_0(\zeta,\sigma_0)>0$.

(d) *Choice of $H_1$.* By (c) and Lemma 4.6(b) there is $R_0=R_0(\zeta,\sigma_0)$ such that for all these limits $\mathsf P(\upsilon)\ge2R$ on three quarters of $B_V(R)$, for every $R\ge R_0$. Take a power $H_1\ge\max(R_0^2,H_*(\zeta/2N,\mathsf C))$ of 2 in Lemma 4.5, where $\mathsf C$ is the constant of (4.8) in (a), with $2^{K_1-4}\ge R_0^2$ [editor, A 1]. We remove the sets $\mathcal Z_m$, $m\le N$, whose total
measure is $\le\frac\zeta2\mathcal E(t_1/2)$. We claim that for the remaining points a finite list exists. If not, there is a sequence as in (b), consisting of points which are not in any $\mathcal Z_m$. But for the limit, and hence for some member of the sequence, $f_j(t,x+\sqrt t\upsilon)\ge Rf_j(t,x)$ for at least half of the $\upsilon\in B_V(R)$, for the two
numbers $R=H_1^{1/2}$ and $R=2^{(K_1-4)/2}$. So this point is in $\mathcal Z_j$, a contradiction. $\square$

*Remark.* A second proof of Proposition 4.7, without compactness and with explicit functions $M$, is in Section 4 of `AUDIT-SECOND-PROOF-A.md`. [editor]

**Corollary 4.8.** Let $\mu\le\mu_0$. For every $\zeta\in(0,1]$ there are a finite list $\mathcal L$ and constants $C_\zeta,H_1$ as in Proposition 4.7 such that for $0\le t_1<t_2$, $w_0^2H_1t_2\le1$, every measurable function $j=j(t,x)\in\{1,\dots,N\}$ and every measurable set $\mathcal Y\subset(0,\infty)\times\mathbf R^n$
$$\int\Phi(t_1)dx+\mathcal E(t_1)\le C\Big(\int\Phi(t_2)dx+\mathcal E(t_2)+\iint_{\mathcal B\cap\mathcal Y}\Phi D^2dx\frac{dt}t\Big)+\zeta\,\mathcal E(t_1/4)+C_\zeta\sum_{M\in\mathcal L}\iint_{\mathcal B^*\setminus\mathcal Y}\Phi\,\frac{|M_t*u_{j}|^2}{f_{j}^2}\,dx\frac{dt}t,$$
where the double integrals are restricted to $t_1\le t\le t_2$, $\mathcal B^*$ is the set of the points of $\mathcal B$ which satisfy (4.8), and $C$ does not depend on $\zeta$.

*Proof.* Lemma 4.1 and Proposition 4.7 with $\sigma_0=c_1'$ and $\zeta/C$ instead of $\zeta$: on $\mathcal B$ the hypothesis of the detection holds for every $j$. $\square$

## 5. The square function estimate for light waves

### 5.1 Statement

In this section we consider one wave $F=F_i$ of a system of rank $r$ with the constant $b$, $m(F)\le1$, and $U=U(F;\mu)$, $u=|U|^2$ as in 3.5. Let $\mathcal D\subset\mathbf R^n$ be a closed ball with
$$|D|\le C_{\mathcal D},\qquad D\cdot BD'\ge c_{\mathcal D}>0\qquad(D,D'\in\mathcal D),\tag{5.1}$$
$M$ a Schwartz function with $\hat M\in C_c^\infty(\mathcal D)$, $M_R(y)=R^nM(Ry)$. For $\varrho\in[1,2)$ let $\mathcal R_\varrho=\{\varrho2^\nu\ge s:\nu\in\mathbf Z\}$.

**Definition.** Let $0<\beta\le1$, $r_+\ge s$. $F$ is *$(\mathcal D,\beta)$-light at scale $r_+$* if $\sum_{\theta:\,|D\cdot g_\theta-a|\le r_+}\|f_\theta\|_*^2\le\beta$ for all $D\in\mathcal D$ and $a\in\mathbf R$. (Since $m(F)\le1$, $F$ is always $(\mathcal D,1)$-light at every scale.)

**Proposition 5.1.** There is $\delta_0>0$ depending on $n,b,C_{\mathcal D},c_{\mathcal D}$ only, such that the following holds if $\delta\in(0,\delta_0]$ is a power of 2 and $\lambda\le\delta$. Let $F$ be $(\mathcal D,\beta)$-light at scale $r_+$. For $R\in\mathcal R_\varrho$ let $\Sigma_R:\mathbf R^n\to(0,\infty)$ be a measurable function with $\Sigma_R\ge W_R*u$. Then
$$\sum_{R\in\mathcal R_\varrho,\,R\le r_+}\int_{\mathbf R^n}\Sigma_R^{q-2}|M_R*u|^2dx\le C_\delta\,\beta^{q-1}\log^2(2/\beta)\,K\,E(F).$$
$C_\delta$ depends on $\delta,n,p,b,H,\mathcal D,M$ only.

The constants $C$ in this section depend on $n,p,b,H,C_{\mathcal D},c_{\mathcal D},M$, and $C_\delta$ also on $\delta$. They do not depend on $C_i$, $s$, $\varrho$ and the other data. By (5.1), $|D|\ge c$ on $\mathcal D$.

### 5.2 Windows and pairs

Let $\chi\in C_c^\infty((-1,1)^n)$ with $\sum_{h\in\mathbf Z^n}\chi(\cdot-h)=1$. Fix $R\in\mathcal R_\varrho$. For $h,\mathsf a\in\delta R\mathbf Z^n$ let
$$U_h=\chi\Big(\frac{g(D)-h}{\delta R}\Big)U,\qquad U_{h,\mathsf a}=\chi\Big(\frac{z-\mathsf a}{\delta R}\Big)(D)\,U_h,\qquad U_h^\sharp=(U_{h,\mathsf a})_{\mathsf a},\qquad(U_h^\sharp)^{\tau_0}=(U_{h,\mathsf a-\tau_0})_{\mathsf a}\ (\tau_0\in\delta R\mathbf Z^n).$$
The index $\mathsf a$ is a coordinate of the Hilbert space. Let $\Theta_h=\{\theta\in\Theta_F:|g_\theta-h|_\infty\le2\delta R\}$, $m_h=\sum_{\Theta_h}\|u_\theta\|_*^2$, $E_h=\sum_{\Theta_h}\|u_\theta\|_2^2$. By (W2) and $\lambda s\le\delta R$, only the $\theta\in\Theta_h$ contribute to $U_h$; windows with $m_h=0$ are dropped. By Lemma 2.2(b),(c),
$U_h^\sharp$ is a wave with mass $\le Cm_h$ and energy $\le CE_h$, so by (2.3)
$$\int|U_h^\sharp|^p\le CKm_h^{q-1}E_h.\tag{5.2}$$
For given $\omega$ and $\mathsf a$ at most $C$ windows $h$ matter, because $g^\omega=Bz+\gamma^\omega$, $\|B\|\le b^{-1}$. So by Lemma 2.2(c)
$$\sum_h|U_h^\sharp|^2\le C_\delta W_R*u,\qquad\sum_hm_h\le C,\qquad\sum_hE_h\le CE(F).\tag{5.3}$$

Let $\mathcal P_R$ be the set of the pairs $(h,l)$ of windows for which there are $\omega$ and $z,z'$ in the spectra of $U_h^\omega$, $U_l^\omega$ with $z-z'\in R\mathcal D$. The function $\langle U_{h,\mathsf a},U_{l,\mathsf a-\tau_0}\rangle$ has its spectrum in $|\zeta-\tau_0|\le2\sqrt n\delta R$. Hence
$$M_R*u=\sum_{(h,l)\in\mathcal P_R}\sum_{\tau_0}M_R*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle,\tag{5.4}$$
where $\tau_0$ runs over at most $C_\delta$ points of $\delta R\mathbf Z^n$; for all other pairs and shifts the convolution with $M_R$ vanishes. For $(h,l)\in\mathcal P_R$ and $z,z'$ as above, $g-g'=B(z-z')$. So $|g-g'|\le CR$ and $D\cdot(g-g')\ge c_{\mathcal D}R$ for all $D\in\mathcal D$, and if $\delta_0$ is small,
$$D\cdot(y-y')\ge\tfrac12c_{\mathcal D}R\qquad\text{for all }D\in\mathcal D\text{ and all labels }y\text{ of }\Theta_h,\ y'\text{ of }\Theta_l.\tag{5.5}$$
Each window occurs in at most $C_\delta$ pairs. If $\mathcal P_R\ne\emptyset$, then $R\le C\kappa$, because the spectra have diameter $\le\kappa$. So only finitely many $R$ matter.

### 5.3 The tree

Let $\mathfrak m=\sum_\theta\|u_\theta\|_*^2\delta_{g_\theta}$, $\mathfrak e=\sum_\theta\|u_\theta\|_2^2\delta_{g_\theta}$, so $\mathfrak m(\mathbf R^n)\le C$, $\mathfrak e(\mathbf R^n)\le CE(F)$. Let $L_0$ be a large and $L_1$ a small power of 2, depending on $n,b,C_{\mathcal D},c_{\mathcal D}$, and $\delta_0\le L_1/40$. Per coordinate use the five families of grids with end points
$\ell_0(2^{-k}\mathbf Z+\frac\iota5)$, $k\ge0$, $\iota\in\{0,..,4\}$, where $\ell_0\in\varrho2^{\mathbf Z}$ exceeds all sides in use. For fixed $\iota$ the grids are nested, and at each scale the end points of two different families have distance at least $\frac15$ of the scale, because $2^k$ is invertible modulo 5. Consider a pair $(h,l)\in\mathcal P_R$ and one coordinate. Each of the three
conditions "the labels of $\Theta_h$ lie in one interval of length $L_1R$", "those of $\Theta_l$ lie in one interval of length $L_1R$", "both lie in one interval of length $L_0R$" fails for at most one $\iota$, if $L_0$ is large. So the pairs of all scales split into finitely many *colours* (at most $C_\delta$) such that within one colour the following holds: a product of $n$ of the families is fixed;
the numbers $\log_2(R/\varrho)$ lie in one residue class modulo $\log_2(L_0/L_1)$; the cubes of side $L_0R$ are called the *parents* at scale $R$, their subcubes of side $L_1R$ the *children*, so the children are the parents of the next finer scale of the class; each pair is assigned to a parent $A$ with two children $A',A''$ which contain the labels of $\Theta_h$ and of $\Theta_l$; and the positions of $A',A''$ in $A$
depend only on the colour. We say that $A$ *carries a group* if a pair is assigned to it; there are at most $C_\delta$ such pairs. If $L_1$ is small, (5.5) implies for such $A$
$$D\cdot(y-y')\ge\tfrac14c_{\mathcal D}R\qquad\text{for }y\in A',\ y'\in A'',\ D\in\mathcal D;\tag{5.6}$$
in particular $A'\ne A''$. Let $\{A_+,A_-\}=\{A',A''\}$ with $\mathfrak m(A_+)\ge\mathfrak m(A_-)$ and $x_A=\mathfrak m(A_-)/(\mathfrak m(A_+)+\mathfrak m(A_-))\le\frac12$.

Let $Q_A$ be the product, over all parents $A_1\supsetneq A$ of the colour which carry a group and satisfy $A\subset A_{1,+}\cup A_{1,-}$, of the factors $1-x_{A_1}$ if $A\subset A_{1,+}$ and $x_{A_1}$ if $A\subset A_{1,-}$. The *layer* of $A$ is the number $\omega\in\{1,\frac12,\frac14,\dots\}$ with $\omega/2<Q_A\le\omega$.

**Lemma 5.2.** Fix a colour and a layer $\omega$; all sums are over the parents $A$ of this colour and layer which carry a group.

(a) For each scale $R$, $D\in\mathcal D$, $a\in\mathbf R$, $C_*\ge1$: the sum of $\mathfrak m(A)$ over the $A$ at scale $R$ with $|D\cdot g-a|\le C_*R$ for some $g\in A$ is at most $C(C_*)\,\omega$; it is also at most $C(C_*)\,\beta$ if $R\le r_+$ and $F$ is $(\mathcal D,\beta)$-light at scale $r_+$.

(b) Over all scales, $\sum_A\mathfrak m(A_-)\le C$, $\sum_A\mathfrak e(A_-)\le CE(F)$ and $\sum_Ax_A\mathfrak e(A_+)\le CE(F)$.

*Proof.* (a) These $A$ are disjoint and contained in a slab of width $CR$ in the direction $D$. If $R\le r_+$, this slab is covered by $C$ slabs of width $r_+$; as $\|u_\theta\|_*^2\le C\|f_\theta\|_*^2$, this gives the second bound. For the first one write $\mathfrak m(A)=\mathfrak m(A_0)\prod\mathfrak m(A_{\nu+1})/\mathfrak m(A_\nu)$ along the chain of parents from the root $A_0$ to $A$. If $A_\nu$ carries a group and
$A_{\nu+1}=(A_\nu)_\pm$, then $\mathfrak m(A_{\nu+1})/\mathfrak m(A_\nu)$ is the factor $1-x_{A_\nu}$ or $x_{A_\nu}$ of $Q_A$ times $\big(\mathfrak m(A_{\nu,+})+\mathfrak m(A_{\nu,-})\big)/\mathfrak m(A_\nu)\le1$. So $\mathfrak m(A)=Q_A\tilde{\mathfrak m}(A)$, where $\tilde{\mathfrak m}(A)$ is $\mathfrak m(A_0)$ times the product of the modified ratios. All ancestors
of the $A$ in question meet the slab $\{|D\cdot g-a|\le C_*R\}$. An ancestor $A_1$ at a scale $R_1\ge C'R$ carrying a group cannot have both $A_{1,+}$ and $A_{1,-}$ meeting it, by (5.6); so the sum of the modified ratios over the children of $A_1$ which meet the slab is $\le1$. In the last $O(1)$ generations it is $\le2$. Hence $\sum\tilde{\mathfrak m}(A)\le C\mathfrak m(\mathbf R^n)\le C$, and
$Q_A\le\omega$.

(b) Follow, for a given label $g$, the chain of parents containing $g$ from coarse to fine. If $g\in A_-$ with $A$ in the layer $\omega$, then all later products are $\le x_A\omega\le\omega/2$ and the chain has left the layer for ever. So this happens at most once, and integration against $\mathfrak m$ and $\mathfrak e$ gives the first two bounds. For the $A$ in the layer with $g\in A_+$, the product of the factors $1-x_A$ over
all of them but the last is $\ge\frac12$; hence $\sum x_A\le\log2+\frac12$. Integrate against $\mathfrak e$. $\square$

### 5.4 Long kernels

Let $A$ carry a group at scale $R$, fix $g_A\in A$, and let $\mathbf n_A=e_i+2C_ig_A$. If $\zeta=z-z'\in R\mathcal D$ is a frequency of $\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle$ for a pair of $A$, then $|g-g_A|,|g'-g_A|\le CR$ and by (2.2) $|\mathbf n_A\cdot\zeta|=C_i|(2g_A-g-g')\cdot\zeta+w-w'|\le C_5C_iR^2$ (as $s\le R$). Let $\psi\in C_c^\infty(\mathbf R)$, $\psi=1$ on $[-C_5,C_5]$,
$$\hat K_A(\zeta)=\hat M(\zeta/R)\,\psi\big(\mathbf n_A\cdot\zeta/(C_iR^2)\big),\qquad L_A=|K_A|.$$
Then $M_R*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle=K_A*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle$ for these pairs, and $\|L_A\|_1\le C$.

**Lemma 5.3.** $L_A*|U_h^\sharp|^2\le C_\delta W_R*|U_h^\sharp|^2$ for every window $h$ occurring in $A$, with $C_\delta$ independent of $C_i$.

*Proof.* $K_A(x)=\int M_R\big(x-\alpha\mathbf n_A/(C_iR^2)\big)\check\psi(\alpha)d\alpha$. So we need to bound $|U_{h,\mathsf a}(x-\alpha\mathbf n_A/(C_iR^2))|^2$. Fix $\omega$ (the variable of $F$), $\mathsf a$ and a word $W$, and consider the components of $U_{h,\mathsf a}$ with these data and all $v\in\mathbf R$. Their spectra lie in the set of the $z\in\bigcup_\theta\theta^\omega$ with $|z-\mathsf a|_\infty\le\delta R$, $|g(z)-h|_\infty\le\delta R$. Let $z_0$ be a point of this set, $g_0=g(z_0)$, $w_0=w(z_0)$, $\zeta=(z-z_0)/R$; so $|\zeta|\le C\delta$ on the spectra. The identity (2.2), in the form
$(e_i+2C_ig_0)\cdot(z-z_0)+C_i(z-z_0)^TB(z-z_0)=C_i(w-w_0)$, gives
$$\frac{\mathbf n_A\cdot(z-z_0)}{C_iR^2}=2\,\frac{g_A-g_0}R\cdot\zeta-\zeta^TB\zeta+\frac{w-w_0}{R^2}.$$
So the translation by $-\alpha\mathbf n_A/(C_iR^2)$ is, up to a unimodular constant, the composition of a multiplier $e(-\alpha(\dots))$ of a function of $\zeta$ with bounded derivatives, which may be multiplied by a cutoff and then has a kernel $\le C_\delta(1+|\alpha|)^CR^n(1+R|y|)^{-H-n-1}$, and of $e(-\alpha w/R^2)$, which replaces $v$ by $v-\alpha\varepsilon s^2/R^2$. By Cauchy-Schwarz, (3.2) and summation over
the components and $\mathsf a$, $|U_h^\sharp(x-\alpha\mathbf n_A/(C_iR^2))|^2\le C_\delta(1+|\alpha|)^C\int R^n(1+R|y|)^{-H-n-1}|U_h^\sharp(x-y)|^2dy$. Integrate against $|M_R|$ and $|\check\psi|$. $\square$

### 5.5 Weighted orthogonality

Fix a colour, a layer $\omega$, a scale $R$ and an *arbitrary* set $\mathcal Q$ of pairs of $\mathcal P_R$ which belong to this colour and layer. For a parent $A$ let $d_A$ be the sum of the $\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle$ over $\tau_0$ and over the pairs of $\mathcal Q$ assigned to $A$, and $a_A$ the sum of the $|U_h^\sharp|^2$ over the windows occurring in these pairs. So $|d_A|\le C_\delta a_A$. Let
$T_{\mathcal Q}=\sum_AK_A*d_A$. By (5.4), $M_R*u$ is the sum of the $T_{\mathcal Q}$ over all colours and layers, if $\mathcal Q$ is always the full set.

**Lemma 5.4.** Let $\omega^*=\omega$, or $\omega^*=\min(\omega,\beta)$ if $F$ is $(\mathcal D,\beta)$-light at a scale $r_+\ge R$. If $\Sigma_R\ge W_R*u$, then
$$\int\Sigma_R^{q-2}|T_{\mathcal Q}|^2dx\le C_\delta(\omega^*)^{q-1}\sum_A\mathfrak m(A)^{1-q}\int a_A^{q-2}|d_A|^2dx .$$

*Proof.* If $\hat K_A(\zeta)\ne0$ and $D=\zeta/R$, then $D\in\mathcal D$ and $|2D\cdot g_A+D_i/C_i|\le CR$. So by Lemma 5.2(a), Cauchy-Schwarz at each frequency and Plancherel, $\int|\sum_AK_A*b_A|^2\le C\sum_AY_A^{-1}\int|b_A|^2$ with $Y_A=\mathfrak m(A)/\omega^*$, for arbitrary $b_A\in L^2$. By Lemma 5.3, (5.3) and $W_R*W_R\le CW_R$,
$$\sum_AL_A*a_A\le C_\delta\sum_hW_R*|U_h^\sharp|^2\le C_\delta W_R*u\le C_\delta\Sigma_R .$$
For $v>0$ let $d_A=\frac{vY_A}{vY_A+a_A}d_A+\frac{a_A}{vY_A+a_A}d_A=:l_A+k_A$, and read $|k_A|^2/a_A$ as 0 where $a_A=0$ (there $d_A=0$). Then
$$\frac{|T_{\mathcal Q}|^2}{v+\Sigma_R}\le\frac2v\Big|\sum K_A*l_A\Big|^2+\frac2{\Sigma_R}\Big|\sum K_A*k_A\Big|^2,\qquad\Big|\sum K_A*k_A\Big|^2\le\Big(\sum L_A*a_A\Big)\Big(\sum L_A*\frac{|k_A|^2}{a_A}\Big).$$
Integration in $x$ gives $\int\frac{|T_{\mathcal Q}|^2}{v+\Sigma_R}\le C_\delta\sum_A\int\big(\frac{|l_A|^2}{vY_A}+\frac{|k_A|^2}{a_A}\big)\le C_\delta\sum_A\int\frac{|d_A|^2}{vY_A+a_A}$. Multiply by $v^{q-2}$ and integrate over $v\in(0,\infty)$; since $1<q<2$, $\int_0^\infty\frac{v^{q-2}dv}{v+a}=c_qa^{q-2}$ and $\int_0^\infty\frac{v^{q-2}dv}{vY+a}=c_qY^{1-q}a^{q-2}$. $\square$

### 5.6 The cost of a pair

Let $(h,l)$ be assigned to $A$. We now denote by $h$ the window of the pair with labels in $A_+$ and by $l$ the one with labels in $A_-$ (this may change the order in the pair). As $q<2$, $a_A^{q-2}|U_h^\sharp|^2|U_l^\sharp|^2\le|U_h^\sharp|^{p-2}|U_l^\sharp|^2$, and by Hoelder's inequality, (5.2) and $(q-1)/q=1/q'$
$$\mathfrak m(A)^{1-q}\!\int|U_h^\sharp|^{p-2}|U_l^\sharp|^2\le CK\Big(\frac{m_h}{\mathfrak m(A)}\Big)^{(q-1)/q'}X^{1/q'}E_l^{1/q},\qquad X:=\frac{m_l}{\mathfrak m(A)}E_h\le x_A\,\mathfrak e(A_+).\tag{5.7}$$
Since each $A$ has at most $C_\delta$ pairs, Hoelder's inequality and Lemma 5.2(b) give for each colour and layer, for the sum over all pairs of all scales,
$$\sum X\le C_\delta E(F),\qquad\sum E_l\le C_\delta E(F),\qquad\sum m_l\le C_\delta,\qquad\sum X^{1/q'}E_l^{1/q}\le C_\delta E(F).\tag{5.8}$$

*Proof of Proposition 5.1.* By Lemma 5.4, (5.7) and (5.8) the part $T_R^\omega$ of $M_R*u$ which belongs to a colour and a layer $\omega$ satisfies $\sum_{R\le r_+}\int\Sigma_R^{q-2}|T_R^\omega|^2\le C_\delta\min(\omega,\beta)^{q-1}KE(F)$. Sum over the finitely many colours and over the layers, with the weights $\eta_\omega=\min(1,\omega/\beta)^{(q-1)/2}$, $\sum_\omega\eta_\omega\le C\log(2/\beta)$: by Cauchy-Schwarz
the left side of the proposition is at most $C_\delta\log(2/\beta)\sum_\omega\eta_\omega^{-1}\min(\omega,\beta)^{q-1}KE(F)\le C_\delta\beta^{q-1}\log^2(2/\beta)KE(F)$. $\square$

## 6. Raising the rank: proof of Proposition 2.3

### 6.1 The first system

*Proof of Proposition 2.3(a).* Let $F=\sum f_c$ be as in (2.1). Let $A=A(n,L,A_0,\kappa)$ be large, $z=(-\eta/A^2,\xi/A)\in\mathbf R\times\mathbf R^{n-1}$, $C_1=1$, $\gamma=0$, $c=0$, $B=\operatorname{diag}(0,1,\dots,1)$. Then $g(z)=(0,\xi/A)$, $w(z)=(|\xi|^2-\eta)/A^2$, and (S1)-(S3) hold with $\mathbf v=e_1$, $b_1=1$. Let $s=\Lambda\rho/(2A)$ and
$g_c=(0,c/A)$. Since $\Lambda\rho\le1$ and $A\ge1/(2\kappa)$, $s\le\kappa$ [editor, B 4]. If $\Lambda$ is large, then $|w|\le A_0\rho^2/A^2\le\varepsilon s^2$, $|g-g_c|\le L\rho/A\le\lambda s$ and $|z-z'|\ge(|c-c'|-2L\rho)/A\ge s|c-c'|/(\Lambda\rho)$ on the caps, and the remaining parts of (W1)-(W4) are clear. In the coordinates $u=(\xi-c)/\rho$, $\tau_0=(\eta-|c|^2-2c\cdot(\xi-c))/\rho^2$ we have
$w/(\varepsilon s^2)=4(|u|^2-\tau_0)/(\varepsilon\Lambda^2)$, and the cap is contained in the box $|u|\le L$, $|\tau_0|\le L^2+A_0$. Take a smooth cutoff which is 1 on this box and is a fixed function of $u/L$ and $\tau_0/(L^2+A_0)$. If $\Lambda^2\ge4(L^2+A_0)/\varepsilon$, then the symbol $e(vw/(\varepsilon s^2))$ times this cutoff, as a function of $u/L$ and
$\tau_0/(L^2+A_0)$, has derivatives of order $j\le n$ bounded by $C(1+|v|)^j$. By Plancherel and the Cauchy-Schwarz inequality with the weight $(1+|x|/(1+|v|))^{n}$ its kernel has $L^1$ norm $\le C(1+|v|)^{n/2}$, where $C$ depends on $n$ only. Hence $\|f_c\|_*\le C\|f_c\|_\infty$, and by the definition of $M_1$ and homogeneity
$\int|F|^p\le M_1m(F)^{q-1}E(F)\le CM_1m^{q-1}E$. $\square$

From now on let $1\le r<n$ and suppose that $b_r$ is already chosen. We fix a system of rank $r$ with $m(F_i)\le1$; $E=\sum E(F_i)$, $V=\operatorname{span}(e_{r+1},\dots,e_n)$. By (S1) we may fix an index $i\le r$ with $C_i=1$; it keeps this meaning until the end of Section 6. The letters $k$ denote the other indices in $\{1,\dots,r\}$ (for $r=1$ there are none, and
all sums and products over $k$ are to be dropped). $R\le1$ always.

### 6.2 The energy argument

We use Section 4 with $N=r$, $w=q/r$, $u_j=|U(F_j;\mu)|^2$. (If some $F_j\equiv0$, there is nothing to prove; so let all $F_j\not\equiv0$ [editor, B 5].) By (1.1), $(r-1)w<1$; $q_1=q$ and $\kappa_0=0$, so $G(z)=z$, $\Phi=\prod_jf_j^{q/r}$. By Lemma 3.4, (4.1) holds with $w_0=s^2$ and an absolute constant $C_0$, if $\mu=\mu_0$ and $\kappa\le c_1\mu$. We have $\int\prod_j|F_j|^{p/r}\le C\int\Phi(0)$ and $\int S_0^q\le C\sum_j\int|U(F_j)|^p\le CKE$.
Apply Corollary 4.8 with $\zeta=\frac12$, $t_1=0$, $t_2=s^{-2}$, $j(t,x)=i$; the condition $H_1s^2\le1$ holds if $\kappa$ is small. The numbers $c_1'$, $C_\zeta$, $G_0$, $H_1$ and the list $\mathcal L$ depend on $n,p$ only. For $\nu\in(0,\frac1r)$ let $\mathcal Y$ be the set where $\min_jf_j<\nu S$.

By (4.4) and Lemma 3.5(b), $\int\Phi(t_2)+\mathcal E(t_2)\le C\int S(t_2)^q\le C\int S(t_2)\le CE$.

If $f_l<\nu S$ for some $l$, and $0<\gamma<\min(\frac qr,1)$, then $\Phi\le\nu^{q/r-\gamma}S^q(f_j/S)^\gamma$ for *each* $j$ (for $j=l$ from $\Phi\le S^q(f_l/S)^{q/r}$, for $j\ne l$ from $\Phi\le S^q(f_l/S)^{q/r}(f_j/S)^{q/r}$). So by Lemma 3.1 $\iint_{\mathcal Y}\Phi D^2dx\frac{dt}t\le C\nu^{q/r-\gamma}KE$.

Let $\Omega_t$ be the set of the $x$ for which (4.8) holds and $f_j(t,x)\ge\nu S(t,x)$ for all $j$. There $\Phi f_i^{-2}\le\nu^{-2}S^{q-2}$. As $\mathcal E(0)<\infty$, we have shown, with $\gamma_1=\gamma_1(n,p)>0$,
$$\int\prod_{j\le r}|F_j|^{p/r}dx\le(C+C\nu^{\gamma_1}K)E+C_\nu\sum_{M\in\mathcal L}\int_0^{s^{-2}}\!\!\int_{\Omega_t}S^{q-2}|M_t*u_i|^2dx\frac{dt}t .$$
Write $t=R^{-2}$, so $M_t=M_R$ in the notation of Section 5, and $\frac{dt}t=2\frac{dR}R$. Proposition 2.3(b) follows if for all $M\in\mathcal L$ and $\nu,\tau'\in(0,1)$, uniformly in $\varrho\in[1,2)$,
$$\sum_{R\in\mathcal R_\varrho}\int_{\Omega_t}S(t,x)^{q-2}|M_R*u_i|^2dx\le(\tau'K+C_{\nu,\tau'}M_{r+1})E\qquad(t=R^{-2}),\tag{6.1}$$
where $M_{r+1}$ belongs to the given tolerances. (Choose $\nu$ and then $\tau'$.) Fix $M$ and $\varrho$. After a finite smooth partition of $\hat M$ we may assume that $\hat M\in C_c^\infty(\mathcal D)$ for a closed ball $\mathcal D$ with
$$|D|\le C,\quad|D_V|\ge c,\quad D\cdot BD'\ge c\qquad(D,D'\in\mathcal D),\tag{6.2}$$
because $D\cdot BD\ge|D_V|^2$ (Lemma 2.5(c)) and $\|B\|\le b^{-1}$. We use Section 5 for the wave $F_i$, with $\beta=1$. Let $H\ge n+2G_0+1$. By (3.1) and (4.8), and by (5.3)
$$W_R*u_i\le Cf_i(t,\cdot)\le CS(t,\cdot),\qquad\sum_h|U_h^\sharp|^2\le C_\delta S(t,\cdot)\qquad\text{on }\Omega_t .\tag{6.3}$$
So $S^{q-2}\le C\Sigma_R^{q-2}$ on $\Omega_t$ for $\Sigma_R:=S(t,\cdot)+W_R*u_i$. $\delta\le\delta_0$ is a small constant, which will be chosen in 6.5 depending on $n,p,b_r$ and the tolerances of rank $r+1$. As in 5.6, $h$ denotes the window of a pair with labels in $A_+$ and $l$ the one with labels in $A_-$. By Lemma 5.4, (5.7), (5.8) (and the triangle inequality over the colours and layers) the
following pairs contribute at most $\frac{\tau'}2KE$ to (6.1), if $\omega_*$, then $\alpha_1$ and $1/Y$ are small enough, depending on $\delta,\tau'$ and $n,p,b_r$:

(a) the pairs in layers $\omega<\omega_*$ (cost $\le C_\delta\omega_*^{q-1}KE$);

(b) the pairs in layers $\omega\ge\omega_*$ with $m_h\le\alpha_1\mathfrak m(A)$ (cost $\le C_{\delta,\omega_*}\alpha_1^{(q-1)/q'}KE$);

(c) the pairs in layers $\omega\ge\omega_*$ with $E_l\ge YX$ or $X\ge YE_l$; here $X^{1/q'}E_l^{1/q}\le Y^{-1/q'}E_l$ or $\le Y^{-1/q}X$, so the cost is $\le C_{\delta,\omega_*}Y^{-\min(1/q,1/q')}KE$.

### 6.3 The retained pairs

Let $\mathcal P_R'$ be the set of the other pairs at the scale $R$. For them $\omega\ge\omega_*$, $m_h>\alpha_1\mathfrak m(A)$ and $Y^{-1}X<E_l<YX$, where $X=m_lE_h/\mathfrak m(A)$. Since $m_h,m_l\le\mathfrak m(A)$, this gives
$$\frac{E_l}{m_l}\le Y\frac{E_h}{m_h},\qquad\frac{m_l}{m_h}E_h\le\alpha_1^{-1}YE_l,\qquad m_l\le\alpha_1^{-1}m_h.\tag{6.4}$$
$C'$ denotes constants which may depend on $\delta,\omega_*,\alpha_1,Y$. Let $a_R=\sum_{\mathcal P_R'}m_l$, $e_R=\sum_{\mathcal P_R'}E_l$, $c_{hl}=\sqrt{m_hm_l}$, $V_h=|U_h^\sharp|/\sqrt{m_h}$, $V_l=|U_l^\sharp|/\sqrt{m_l}$. By (5.8), and since there are at most $C'$ colours and layers $\ge\omega_*$,
$$\sum_Ra_R\le C',\qquad\sum_Re_R\le C'E,\qquad\sum_{\mathcal P_R'}c_{hl}\le C'\sqrt{a_R}.\tag{6.5}$$
Let $T_R$ be the sum of the $K_A*\langle U_h^\sharp,(U_l^\sharp)^{\tau_0}\rangle$ (or of the $K_A*\langle U_l^\sharp,(U_h^\sharp)^{\tau_0}\rangle$, according to the order in the pair) over $\mathcal P_R'$ and $\tau_0$, and $T_R^0(x)$ the same sum of integrals over $y$, restricted to the $y$ with $V_h(x-y),V_l(x-y)\le H_0\sqrt{S(t,x)}$ ("kept").

*Discarded part.* On $\Omega_t$, by Cauchy-Schwarz, Lemma 5.3 and (6.3), $|T_R-T_R^0|^2\le C_\delta S\sum_{\mathcal P_R'}\int L_A(y)|U_l^\sharp(x-y)|^21_{disc}dy$, and on the discarded set $S^{q-1}\le H_0^{2-p}(V_h^{p-2}+V_l^{p-2})(x-y)$. By Hoelder's inequality, (5.2) and (6.4)
$$\int_{\Omega_t}S^{q-2}|T_R-T_R^0|^2\le C_\delta KH_0^{2-p}\sum_{\mathcal P_R'}\Big[\Big(\frac{m_l}{m_h}E_h\Big)^{1/q'}E_l^{1/q}+E_l\Big]\le C'KH_0^{2-p}e_R .$$
Moreover $|T_R^0|\le C_\delta H_0^2S\sum c_{hl}\le C'H_0^2S\sqrt{a_R}$ on $\Omega_t$.

*The other families.* For $k\ne i$, $k\le r$, we use windows of the same size for $U(F_k;\mu)$ at the scale $R$ and write $h_k$ for them; $U_{h_k,\mathsf a}$, $U_{h_k}^\sharp$, $m_{h_k}$, $E_{h_k}$ are defined with $U(F_k;\mu)$, and windows with $m_{h_k}=0$ are dropped. Let $J_t$ be as in 3.1, $t=R^{-2}$; $\hat J_t$ is supported in $\{|\zeta|\le CR\}$. For each $\omega$, the convolution with $J_t$ couples each $(h_k,\mathsf a)$ with at most $C_\delta$ others, so
$$f_k(t,\cdot)\le CJ_t*u_k\le C_{6}\sum_{h_k}m_{h_k}W_{h_k}^2,\qquad W_{h_k}^2:=m_{h_k}^{-1}J_t*|U_{h_k}^\sharp|^2,\qquad\int W_{h_k}^p\le CKE_{h_k}/m_{h_k},$$
$C_6=C_6(\delta)$. Let $\mathrm{Exc}=\mathrm{Exc}_R\subset\Omega_t$ be the set where $\sum_{h_k}m_{h_k}W_{h_k}^21_{\{W_{h_k}>H_1'\sqrt S\}}>\frac\nu{2C_{6}}S$ for some $k$. There $S^q\le C_{\nu,\delta}H_1'^{2-p}\sum_k\sum_{h_k}m_{h_k}W_{h_k}^p$, so $\int_{\rm Exc}S^q\le C_{\nu,\delta}H_1'^{2-p}KE$ and
$$\sum_R\int_{\rm Exc}S^{q-2}|T^0_R|^2\le C'H_0^4\sum_Ra_R\int_{\mathrm{Exc}_R}S^q\le C'C_{\nu,\delta}H_0^4H_1'^{2-p}KE .$$
Let $\mathsf p=\frac p{r+1}\le2$. On $\Omega_t\setminus\mathrm{Exc}$, since $f_k\ge\nu S$, the terms with $W_{h_k}\le H_1'\sqrt S$ have a sum $\ge\frac\nu{2C_{6}}S$, and so $1\le C_{\nu,\delta,H_1'}S^{-\mathsf p/2}\sum_{h_k}m_{h_k}W_{h_k}^{\mathsf p}$ for each $k$.
Also $|T_R^0(x)|^2\le C'\sqrt{a_R}\sum_{\mathcal P_R'}c_{hl}\int L_A(y)V_h^2V_l^2(x-y)1_{kept}dy$, and $V_h^2V_l^2\le(H_0^2S)^{2-\mathsf p}V_h^{\mathsf p}V_l^{\mathsf p}$ on the kept set. The total power of $S$ is $q-2+2-\mathsf p-(r-1)\frac{\mathsf p}2=0$. Hence (with $C''$ depending on $\delta,\nu,\omega_*,\alpha_1,Y,H_0,H_1'$)
$$\int_{\Omega_t\setminus\mathrm{Exc}}S^{q-2}|T_R^0|^2\le C''\sqrt{a_R}\sum_{\mathcal P_R'}c_{hl}\sum_{(h_k)_{k}}\Big(\prod_{k}m_{h_k}\Big)\sup_y\int V_h^{\mathsf p}(x-y)V_l^{\mathsf p}(x-y)\prod_{k}W_{h_k}^{\mathsf p}(x)dx .\tag{6.6}$$

**Lemma 6.1.** There is $b_{r+1}\in(0,b_r]$, depending on $n,p,b_r$ only, such that the following holds for the systems of rank $r+1$ with this constant, if $\delta,\kappa,\varepsilon,\lambda$ are small enough, depending on $n,p,b_r$ and the tolerances $\kappa',\varepsilon',\lambda'$ of rank $r+1$. For all windows $h,l$ of the family $i$ at a scale $R$ for which there are $\omega$ and $z,z'$ in the spectra
of $U_h^\omega,U_l^\omega$ with $z'-z\in R\mathcal D$ or $z-z'\in R\mathcal D$, all windows $h_k$ of the families $k$ at the same scale, and all $y$
$$\int V_h^{\mathsf p}(x-y)V_l^{\mathsf p}(x-y)\prod_{k}W_{h_k}^{\mathsf p}(x)dx\le C_\delta M_{r+1}(\kappa',\varepsilon',\lambda')\Big(\frac{E_h}{m_h}+\frac{E_l}{m_l}+\sum_{k}\frac{E_{h_k}}{m_{h_k}}\Big).$$

*Proof of (6.1) from Lemma 6.1.* By (6.4), $c_{hl}\big(\frac{E_h}{m_h}+\frac{E_l}{m_l}\big)=\sqrt{\tfrac{m_l}{m_h}E_h}\sqrt{E_h}+\sqrt{\tfrac{m_h}{m_l}E_l}\sqrt{E_l}\le C'\sqrt{E_hE_l}$, and $\sum_{\mathcal P_R'}\sqrt{E_hE_l}\le C_\delta(Ee_R)^{1/2}$; also $\sum_{h_k}m_{h_k}\le C$ and $\sum_{h_k}E_{h_k}\le CE$. So the sum of (6.6) over $R$ is at most
$$C''M_{r+1}\sum_R\big(\sqrt{a_Re_RE}+a_RE\big)\le C''M_{r+1}E .$$
Choose $H_0$ large, then $H_1'$ large, to make the coefficients of $KE$ in the discarded and exceptional parts small compared with $\tau'$. $\square$

### 6.4 Two principal windows and the others

It remains to prove Lemma 6.1. From now on the constants $C,c$ depend on $n,p,b_r$ only (not on $\delta$ or the tolerances), $C_\delta$ also on $\delta$; $\delta,\kappa,\varepsilon,\lambda$ are small. If windows as in the lemma exist, then $cR\le|z-z'|\le\kappa$, so
$$R\le C\kappa.\tag{6.7}$$

*1. Coordinates.* Take $\omega$, $z$, $z'$ as in the lemma and put $g_i=g^\omega(z)$, $g_{r+1}=g^\omega(z')$, so
$$g_{r+1}-g_i=RBd_0,\qquad d_0=(z'-z)/R,\quad|d_0|\le C,\ |(d_0)_V|\ge c.\tag{6.8}$$
($g_i$ and $g_{r+1}$ belong to the *same* family $i$; the window $l$ will get the new index $r+1$.) For each $k$ let $g_k$ be the label of some $\theta\in\Theta_{h_k}$. By (S3) all $g_\iota$, $\iota\le r+1$, are orthogonal to $\mathbf v$, and $|g_\iota|\le2\kappa$. By the definition of the windows, on the spectra of *all* components of $U_h$, $U_l$, $U_{h_k}$ the function $g^{\omega'}(\cdot)$ has distance
$\le C\delta R$ from $g_i$, $g_{r+1}$, $g_k$ respectively. Let $\mathbf n_\iota=e_\iota+2C_\iota g_\iota$ for $\iota\le r$, let $N_0$ be the $n\times n$ matrix with the rows $\mathbf n_1,..,\mathbf n_r,e_{r+1},..,e_n$, and
$$\mathcal U=N_0^{-1}\operatorname{diag}(1,..,R,..,1)\quad(\text{entry }R\text{ at the place }i),\qquad\mathbf n=\mathbf n_i/R^2 .\tag{6.9}$$
$N_0=1+O(\kappa)$, so $\|N_0^{-1}\|,\|\mathcal U\|\le2$. All constants are independent of $h,l,h_k,R,\omega$.

*2. The windows $h$, $l$.* The integral in the lemma does not change if $x$ is replaced by $x+v\mathbf n$; we average over $v\in[0,1]$. Let $\mathsf a\in\delta R\mathbf Z^n$. The identity (2.2) with $C_i=1$, which holds for all pairs of points of $\mathbf R^n$, gives for $z\in\mathbf R^n$
$$\mathbf n\cdot(z-\mathsf a)=\varsigma(z)-\frac{w(\mathsf a)}{R^2},\qquad\varsigma(z):=\frac{w(z)}{R^2}-\frac{\big((g(z)-g_i)+(g(\mathsf a)-g_i)\big)\cdot(z-\mathsf a)}{R^2}.\tag{6.10}$$
Hence $U_{h,\mathsf a}(x+v\mathbf n)$ is, up to a unimodular constant for each component, obtained from $U_{h,\mathsf a}(x)$ by the multiplier $e(v\varsigma(D))$. On the spectrum of $U_{h,\mathsf a}$ we have $|w|/R^2\le\varepsilon$ and $|z-\mathsf a|,|g(z)-g_i|,|g(\mathsf a)-g_i|\le C\delta R$, so $|\varsigma|\le C(\delta+\varepsilon)$. For the window $l$ the same formulas hold (with the same $g_i$ and
$\mathbf n$), now with $|g(z)-g_i|,|g(\mathsf a)-g_i|\le CR$, and again $|\varsigma|\le C(\delta+\varepsilon)$. The second part of $\varsigma$ is a smooth function of $(z-\mathsf a)/(\delta R)$ with bounded derivatives (it depends also on $\mathsf a$ and $\omega$); multiplied by a cutoff in $(z-\mathsf a)/(\delta R)$ it gives symbols as in the general form of Lemma 2.2(c). $e(vw/R^2)$ is a modulation as in
Lemma 2.2(b), as $\varepsilon s^2\le R^2$. By $\sup_{[0,1]}|P|^2\le2\int_0^1(|P|^2+|P'|^2)$,
$$\sup_{0\le v\le1}|U_h^\sharp(x+v\mathbf n)|^2\le C|U_h^\flat(x)|^2,\qquad\sup_{0\le v\le1}|U_l^\sharp(x+v\mathbf n)|^2\le C|U_l^\flat(x)|^2,$$
where $U_h^\flat$ has the components $e(v\varsigma(D))U_{h,\mathsf a}$ and $\varsigma(D)e(v\varsigma(D))U_{h,\mathsf a}$, $\mathsf a\in\delta R\mathbf Z^n$, $v\in[0,1]$. By Lemma 2.2, $U_h^\flat$ is a wave with mass $\le Cm_h$ and energy $\le CE_h$; similarly for $l$. If $z_1,z_2$ belong to the spectrum of the same component of $U_h^\flat$ or of $U_l^\flat$, then
$$|z_1-z_2|\le C\delta R,\qquad|\mathbf n\cdot(z_1-z_2)|\le C(\delta+\varepsilon).\tag{6.11}$$

*3. The windows $h_k$.* After taking the two suprema we have to bound $\int_0^1\prod_kW_{h_k}^{\mathsf p}(x+v\mathbf n)dv$. There are $r-1$ factors, and $(r-1)\frac{\mathsf p}2=\frac{r-1}{r+1}q\le1$, because $q<\frac{n-1}{n-2}\le\frac{r+1}{r-1}$ for $2\le r\le n-1$. So by Hoelder's inequality this is at most $\prod_k\big(\int_0^1W_{h_k}^2(x+v\mathbf n)dv\big)^{\mathsf p/2}$. Let $\Xi\ge1_{[0,1]}$ be a
Schwartz function on $\mathbf R$ with $\hat\Xi$ supported in $(-\delta,\delta)$ (its integral depends on $\delta$), and let $\varphi_\nu(z)=\varphi(\mathbf n\cdot z/\delta-\nu)$, $\nu\in\mathbf Z$, be a smooth partition of unity. As a function of $v$, $\varphi_\nu(D)U_{h_k,\mathsf a}(x+v\mathbf n)$ has frequencies in $\{|\cdot-\delta\nu|\le C\delta\}$, so the functions with $|\nu-\nu'|\ge C$ are orthogonal
with respect to $\Xi dv$. Hence
$$\int_0^1W^2_{h_k}(x+v\mathbf n)dv\le\frac C{m_{h_k}}\sum_{\nu,\mathsf a}\int\!\!\int|\varphi_\nu(D)U_{h_k,\mathsf a}(x+v\mathbf n-y')|^2J_t(y')dy'\,\Xi(v)dv=:\frac C{m_{h_k}}|U_{h_k}^\flat(x)|^2 ,$$
where the components of $U_{h_k}^\flat$ are indexed by $\nu,\mathsf a,y',v$ (and the old variables). For fixed $x,y',\mathsf a$ and $\theta$, the one-dimensional case of Lemma 2.2(c), applied in the variable $v$, bounds the sum over $\nu$ by an average over $v$ of the values without the $\varphi_\nu$. So the pieces of $U_{h_k}^\flat$ have $\|\cdot\|_*\le C_\delta\|u_\theta\|_*$ and $L^2$ norms
$\le C_\delta\|u_\theta\|_2$, and $U_{h_k}^\flat$ is a wave of index $k$ with mass $\le C_\delta m_{h_k}$, energy $\le C_\delta E_{h_k}$. (Here it is important that the $\nu$ are coordinates of the Hilbert space; as separate waves they would not have additive masses.) (6.11) holds for the components of $U_{h_k}^\flat$ too.

So the integral in the lemma is at most $C\int(m_h^{-1/2}|U_h^\flat|)^{\mathsf p}(m_l^{-1/2}|U_l^\flat|)^{\mathsf p}\prod_k(m_{h_k}^{-1/2}|U_{h_k}^\flat|)^{\mathsf p}$, where the first two functions are translated by $y$.

### 6.5 The new system

*1. The matrix $\Gamma$.* Let $B'=\mathcal U^TB\,\mathcal U$ and
$$\mathsf H_\iota=e_\iota\quad(\iota\le r),\qquad\mathsf H_{r+1}=e_i+2\,\mathcal U^TBd_0 .$$
For $x\in V$, $\mathcal Ux=N_0^{-1}x=x+O(\kappa|x|)$, and $B$ is the identity on $V$. So for small $\kappa$ the form $x^TB'x$ is $\ge\frac12|x|^2$ on $V$, and the $V$-component of $\mathsf H_{r+1}$ is $2(d_0)_V+O(\kappa)$, of length $\ge c$. Let $Z_0$ be the space of the $x\in\mathbf R^n$ with $\mathsf H_\iota\cdot x=0$ for all $\iota\le r+1$. It is a subspace of $V$ of dimension
$n-r-1$. Let $\Gamma$ be the $n\times n$ matrix with the columns $\gamma_1,\dots,\gamma_n$, where $\gamma_{r+2},\dots,\gamma_n$ is a $B'$-orthonormal basis of $Z_0$ and, for $\iota\le r+1$, $\gamma_\iota$ is the vector with
$$\mathsf H_{\iota'}\cdot\gamma_\iota=\delta_{\iota\iota'}\ (\iota'\le r+1),\qquad\gamma_\iota^TB'y=0\ \text{ for all }y\in Z_0.\tag{6.12}$$
It exists and is unique, because $B'$ is positive definite on $Z_0$. $\|\Gamma\|\le C$: for $\iota\le r+1$ there is a solution of the first part of (6.12) with $|x|\le C$ (take $x=e_\iota+x_V$ if $\iota\le r$ and $x=x_V$ if $\iota=r+1$, with $x_V$ a multiple of the $V$-component of $\mathsf H_{r+1}$), and subtracting its $B'$-orthogonal projection to $Z_0$ gives $\gamma_\iota$. If $x=\Gamma Z$, then
$$Z_\iota=\mathsf H_\iota\cdot x\quad(\iota\le r+1),\qquad Z_\iota=\gamma_\iota^TB'x\quad(\iota>r+1),\tag{6.13}$$
so $\|\Gamma^{-1}\|\le C$. By (6.12) $\Gamma^T\mathsf H_\iota=e_\iota$ for $\iota\le r+1$.

*2. The new coordinates.* Put
$$\mathsf P=R\,\mathcal U\,\Gamma,\qquad z=\mathsf PZ,\qquad g_{new}=\frac{\mathsf P^T(g-g_\iota)}{R^2}=\frac{\Gamma^T\mathcal U^T(g-g_\iota)}R,\qquad w_{new}=\frac w{R^2},\tag{6.14}$$
with $g_\iota=g_i,g_{r+1},g_k$ for the functions $U_h^\flat,U_l^\flat,U_{h_k}^\flat$, which get the new indices $\iota=i$, $r+1$, $k$. With $x'=\mathsf P^Tx$ we have $z\cdot x=Z\cdot x'$; so in terms of $x'$ the functions have the frequencies $Z$. We verify that they form a system of rank $r+1$, up to normalisation, with the constants
$$C_i^{new}=C_{r+1}^{new}=1,\qquad C_k^{new}=C_kR,\qquad\mathbf v^{new}=(C_1^{new},\dots,C_{r+1}^{new},0,\dots,0).$$

*Form of $g_{new},w_{new}$.* $g_{new}(Z)=B_{new}Z+const$ with $B_{new}=\Gamma^TB'\Gamma$. The function $w$ of a wave of index $\iota$ is the quadratic polynomial with gradient $e_\iota/C_\iota+2g(z)$. So the gradient of $w_{new}$ with respect to $Z$ is $2g_{new}+\mathsf P^T(e_{\iota_0}/C_{\iota_0}+2g_\iota)/R^2$ with $\iota_0=\iota$ for $\iota\le r$ and $\iota_0=i$ for $\iota=r+1$. Since
$N_0\,\mathcal U=\operatorname{diag}(..R..)$, we have $\mathcal U^T\mathbf n_k=e_k$, $\mathcal U^T\mathbf n_i=Re_i$ and $\mathcal U^T(e_i+2g_{r+1})=\mathcal U^T(\mathbf n_i+2RBd_0)=R\,\mathsf H_{r+1}$. So the second summand of the gradient is
$$\frac{R\,\Gamma^TR\,\mathsf H_\iota}{R^2}=e_\iota\ \ (\iota\in\{i,r+1\}),\qquad\frac{R\,\Gamma^Te_k}{C_kR^2}=\frac{e_k}{C_k^{new}}\ \ (\iota=k).$$
Therefore the new functions have the form required for waves of the indices $\iota$ with the constants $C_\iota^{new}$. (S1) holds, since $C_i^{new}=C_{r+1}^{new}=1$.

*(W1).* $|g_{new}|\le C\delta$. By (6.11), if $Z_1,Z_2$ belong to one component and $\Delta z=z_1-z_2$, then $\Delta Z=\Gamma^{-1}\mathcal U^{-1}\Delta z/R$; the $i$-th component of $\mathcal U^{-1}\Delta z/R$ is $\mathbf n_i\cdot\Delta z/R^2=\mathbf n\cdot\Delta z=O(\delta+\varepsilon)$, and the other components are $O(|\Delta z|/R)=O(\delta)$; so $|\Delta Z|\le C(\delta+\varepsilon)$. Let
$s'=\beta_0s/R$ with a small constant $\beta_0$. As $s\le R$, $s'\le\beta_0$. $|w_{new}|\le\varepsilon s^2/R^2=\varepsilon\beta_0^{-2}s'^2$. So (W1) and $s'\le\kappa'$ hold with the tolerances $\kappa',\varepsilon'$, if $\delta\le c\,\kappa'$, $\beta_0\le\min(\kappa',c)$ and $\varepsilon\le\min(\delta,\varepsilon'\beta_0^2)$.

*(W2).* With the labels $g_{new,\theta}=\mathsf P^T(g_\theta-g_\iota)/R^2$ the error is $\le C\lambda s/R=C\lambda\beta_0^{-1}s'\le\lambda's'$, if $\lambda\le c\beta_0\lambda'$. *(W3).* $|\Delta z|\le CR|\Delta Z|$, so $|\Delta Z|\ge s\operatorname{dist}(\theta,\theta')/(CR)\ge s'\operatorname{dist}(\theta,\theta')$ if $\beta_0\le c$. *(W4)* holds with $T_{new}=T\mathsf P$, the same for all families, and with the old
$\zeta^\omega$, because the spectra of the new pieces are contained in the old ones. *Norms.* $w_{new}/(\varepsilon's'^2)$ is $w/(\varepsilon s^2)$ times $\varepsilon/(\varepsilon'\beta_0^2)\le1$, so $\|\cdot\|_*$ does not increase.

*(S2).* By the choice of $\Gamma$, $e_{\iota'}^TB_{new}e_\iota=\gamma_{\iota'}^TB'\gamma_\iota=\delta_{\iota\iota'}$ if $\iota>r+1$; so $B_{new}e_\iota=e_\iota$ for $\iota>r+1$.

*The kernel.* Since $g_\iota\perp\mathbf v$, we have $\mathbf n_\iota\cdot\mathbf v=C_\iota$ for $\iota\le r$, so $N_0\mathbf v=\mathbf v$, and $x_0:=R\,\mathcal U^{-1}\mathbf v=R\operatorname{diag}(..R^{-1}..)\mathbf v$ is the vector with the components $C_kR$ at the places $k$, 1 at the place $i$ and 0 at the places $>r$. By (6.13) $Z=\Gamma^{-1}x_0$ has the components $Z_\iota=C_\iota^{new}$ for
$\iota\le r$, $Z_{r+1}=\mathsf H_{r+1}\cdot x_0=1+2d_0\cdot B\,\mathcal Ux_0=1+2R\,d_0\cdot B\mathbf v=1$, and $Z_\iota=\gamma_\iota^T\mathcal U^TB\,\mathcal Ux_0=0$ for $\iota>r+1$. So
$$\Gamma^{-1}\mathcal U^{-1}\mathbf v=R^{-1}\mathbf v^{new},\qquad\mathsf P\mathbf v^{new}=R^2\mathbf v,\qquad B_{new}\mathbf v^{new}=0.\tag{6.15}$$

*The bounds.* $\|B_{new}\|\le\|\Gamma\|^2\|\mathcal U\|^2\|B\|\le C$. Let $Z\perp\mathbf v^{new}$ and write $\mathcal U\Gamma Z=\tau\mathbf v+e$ with $e\perp\mathbf v$. Then $Z^TB_{new}Z=e^TBe\ge b_r|e|^2$. By (6.15) $Z=\tau R^{-1}\mathbf v^{new}+\Gamma^{-1}\mathcal U^{-1}e$, so $Z$ is the orthogonal projection of $\Gamma^{-1}\mathcal U^{-1}e$ to $(\mathbf v^{new})^\perp$.
By (6.9) $\mathcal U^{-1}e=\frac{\mathbf n_i\cdot e}Re_i+O(|e|)$. By (6.13), $\Gamma^{-1}e_i$ has the components $\delta_{\iota i}$ for $\iota\le r$, $1+2d_0\cdot B\,\mathcal Ue_i$ for $\iota=r+1$ and $\gamma_\iota^T\mathcal U^TB\,\mathcal Ue_i$ for $\iota>r+1$; as $\mathcal Ue_i=RN_0^{-1}e_i=O(R)$, we get $\Gamma^{-1}e_i=e_i+e_{r+1}+O(R)=\mathbf v^{new}+O(R)$. Therefore
$\Gamma^{-1}\mathcal U^{-1}e=\frac{\mathbf n_i\cdot e}R\mathbf v^{new}+O(|e|)$ and $|Z|\le C|e|$. So $Z^TB_{new}Z\ge c|Z|^2$. This proves (S2) with a constant $b_{r+1}\in(0,b_r]$ which depends on $n,p,b_r$ only.

*(S3).* The constant term of $g_{new}$ is $\mathsf P^T(\gamma^\omega-g_\iota)/R^2$, and by (6.15), for each vector $a\perp\mathbf v$, $\mathsf P^Ta\cdot\mathbf v^{new}=a\cdot\mathsf P\mathbf v^{new}=R^2a\cdot\mathbf v=0$. Apply this to $a=\gamma^\omega-g_\iota$ and to $a=g_\theta-g_\iota$.

*Conclusion.* The change of variables $x\mapsto x'$ multiplies the integral and all energies by the same Jacobian, and translations do not change the norms. So Lemma 6.1 follows from the definition of $M_{r+1}$, applied to $U_h^\flat/\sqrt{Cm_h}$, $U_l^\flat/\sqrt{Cm_l}$, $U_{h_k}^\flat/\sqrt{C_\delta m_{h_k}}$. This completes the proof of Lemma 6.1 and of Proposition 2.3. $\square$

*Order of the constants.* For $r=1,2,\dots,n-1$: $\mu$, $c_1'$, $\mathcal L$, $G_0$, $H_1$, $H$ depend on $n,p,r$; then the balls $\mathcal D$ and $b_{r+1}$, depending also on $b_r$. So $b_1,\dots,b_n$ depend on $n,p$ only. Given the tolerances of rank $r+1$ one chooses $\delta$, $\beta_0$, and then $\kappa,\varepsilon,\lambda$. For given $\tau$ one then chooses $\nu,\tau',\omega_*,(\alpha_1,Y),H_0,H_1'$ in this order.

## 7. The top rank

In this section $r=n$, $b=b_n$, and $F_1,\dots,F_n$ is a system of rank $n$ with $m(F_m)\le1$; $E=\sum E(F_m)$, $\mathbf v=(C_1,\dots,C_n)$. By (S1) at least two of the $C_m$ are equal to 1. All constants $C,c$ depend on $n,p$ only (in particular on $b_n$ and on all the parameters fixed in 7.1), if nothing else is said. $\log$ is the natural logarithm. $\alpha\ge\alpha_0$, where $\alpha_0$ depends
on $n,p$ and is as large as necessary.

**Theorem 7.1.** There are tolerances $\kappa,\varepsilon,\lambda$ and numbers $c_0,c_1>0$, $\alpha_0,C$, depending on $n,p$ only, such that for these systems and all $\alpha\ge\alpha_0$
$$\big|\{x\in\mathbf R^n:|F_m(x)|\ge\alpha^{1-c_0},\ m=1,\dots,n\}\big|\le C\alpha^{-p-c_1}(K+1)E .$$

*Proof of Theorem 2.4 from Theorem 7.1.* Let $a_+(x)=\max_m|F_m(x)|$, $a_-(x)=\min_m|F_m(x)|$ and let $A'\ge\alpha_0$ be a parameter.

* Where $a_+\le A'$: $\prod|F_m|^{p/n}\le a_+^p\le A'^{\,p-2}\sum|F_m|^2$. The integral is at most $A'^{\,p-2}E$.
* Where $a_+>A'$ and $a_-\le a_+^{1-c_0}$: $\prod|F_m|^{p/n}\le a_-^{p/n}a_+^{p-p/n}\le a_+^{p-pc_0/n}\le A'^{-pc_0/n}\sum|F_m|^p$. By (2.3) the integral is at most $A'^{-pc_0/n}KE$.
* Where $a_+>A'$ and $a_->a_+^{1-c_0}$: let $\alpha=2^\nu A'$, $\nu=0,1,\dots$ with $\alpha<a_+\le2\alpha$. Then $x$ is in the set of Theorem 7.1, and the integral is at most $\sum_\alpha(2\alpha)^pC\alpha^{-p-c_1}(K+1)E\le CA'^{-c_1}(K+1)E$.

Given $\tau$ we choose $A'$ so large that the sum of the coefficients of $K$ is $\le\tau$. $\square$

### 7.1 Parameters

*The weight $w$.* As $q<\frac{n-1}{n-2}$, we can fix $w=w(n,p)<\frac1{n-2}$ with $q_1:=(n-1)w>q$. So $q<q_1<\frac{n-1}{n-2}\le2$.

*Exponents.* Let $\eta\in(0,1)$ be a small number, depending on $n,p$ only, and
$$c_3=\eta,\quad\eta_0=\eta,\quad c_9=\eta^2,\quad\varepsilon'=\eta^3,\quad c_8=\eta^4,\quad\varepsilon_I=\eta^5,\quad c_0=\eta^6,\quad c_1=\eta^7,\quad C_1=4n^2,\quad N_0=\lceil C_1c_3/\varepsilon'\rceil .$$
$\eta$ is chosen such that a finite number of inequalities hold, in each of which one of these exponents (or $c_3$ compared with a positive number depending on $n,p$) dominates a multiple of the smaller ones. We write $O(\eta c_3)$ for quantities of absolute value $\le C\eta c_3$ with $C$ depending on $n,p$, but not on $\eta$; if $\alpha\ge\alpha_0$, this includes terms $C'/\log\alpha$ and
$C'\log\log\alpha/\log\alpha$, where $C'$ may depend on all parameters. Note that $c_9,\varepsilon',c_8,\varepsilon_I,c_0,\eta_0c_3$ are all $O(\eta c_3)$.
Some letters have a second meaning elsewhere: $C_1$ is also the coefficient $C_i$ for $i=1$, $c_1$ also the constant of 3.5, $\varepsilon'$ also a tolerance (2.3 and Section 6), and in 6.4 $N_0$ and $\mathcal U$ are matrices, while $\mathcal U$ is a set from 7.3 on. [editor, B 3]

*Further parameters.* We choose in this order, each depending on $n,p$ and the preceding ones only (recall that $b=b_n$ depends on $n,p$ only):

1. The constants of Section 4 for $N=n-1$ and the weight $w$, with a constant $C_0=C_0(n)$ in (4.1) and with $\zeta=\frac14$: $\mu_0$, $c_1'$, $G_0$, and the list $\mathcal L$ and $C_\zeta,H_1$ of Corollary 4.8. Then $H\ge n+2G_0+10$, so large that $2nc_{10}\le\eta c_9$ for $c_{10}:=2n(C_1c_3+2c_8)/(H-n)$.
2. $c_*\in(0,1)$ and a finite set of matrices $A$ (Lemma 7.5 below; add $A=1$), and $\mu_*\in(0,1)$ such that Lemma 3.3 can be applied in 7.4 if $\mu\le\mu_*$ and $b^{-1}\kappa_1\le\mu_*$. An index $m$ is called *tight* if $C_m\ge c_*$, and *far* if $C_m<c_*$. There are at most $n-2$ far indices.
3. $\kappa_1\in(0,b^2/16]$, a bound for the deviation of directions, with $b^{-1}\kappa_1\le\mu_*$ and as small as required in Lemma 7.4.
4. $L\ge1$ (Section 7.5), then $\mu\le\min(\mu_*,\mu_0/L)$, the parameter of the functions $U(F_m)=U(F_m;\mu)$, then $\delta$ (for the windows of Section 5; $\delta\le\delta_0$ for the finitely many balls $\mathcal D$ of 7.5, and $\delta\le1/(4\sqrt n)$ for the proof of Lemma 7.6 [editor, B 2]), and finally $\kappa\le c_1\mu$ ($c_1$ is here the constant of 3.5 [editor, B 3]) with $L^2H_1\kappa^2\le1$, $\varepsilon=1$ and $\lambda\le\delta$.

We write $U(\cdot)$ for $U(\cdot;\mu)$. For partial sums $G$ of $F_m$, $U(G)$ is the corresponding partial sum of $U(F_m)$. Recall $|G|^2\le C|U(G)|^2$, and Lemma 3.4: with $u=|U(G)|^2$
$$\partial_mu=\mu\sum_\ell\partial_\ell H_\ell+s^2J,\qquad|H_\ell|\le2u,\quad|J|\le C_0u .\tag{7.1}$$

### 7.2 Classification of the caps, blocks of scales

Let $\mathcal S=\{2^\nu s:\nu=0,1,2,\dots\}\cap(0,1]$. In this section the *mass* of a set $\Theta'\subset\Theta_{F_m}$ is $\sum_{\Theta'}\|f_\theta\|_*^2$. Let $l\ne m$ and $\beta_\nu=\alpha^{-\nu\varepsilon'}$, $\nu=0,\dots,N_0$.

*Removal scales.* Fix $m,l$ and $\nu\in\{1,\dots,N_0\}$. Start with $\Theta_{F_m}$ and go through the scales $r\in\mathcal S$ from the finest to the coarsest. At the scale $r$, as long as there is a slab $\{g:|D\cdot g-a|\le r\}$ with $|D-e_l|\le\kappa_1$, $a\in\mathbf R$, such that the remaining caps with labels in it have mass $\ge\beta_\nu$, remove these caps, and put $r^\nu_{ml}(\theta)=r$ for them. In total
at most $\beta_\nu^{-1}$ slabs are used. For the caps which are never removed let $r^\nu_{ml}(\theta)=\infty$. By construction, for $r\in\mathcal S$:
$$\text{each slab }\{|D\cdot g-a|\le r\},\ |D-e_l|\le\kappa_1,\text{ contains the labels of a subset of }\{\theta:r^\nu_{ml}(\theta)>r\}\text{ of mass}<\beta_\nu\text{ only.}\tag{7.2}$$

*Classes.* For $r\in\mathcal S$ let $\nu_{ml}(\theta,r)=\min\{\nu\le N_0:r^\nu_{ml}(\theta)\le r\}$, and $\nu_{ml}(\theta,r)=N_0+1$ if there is no such $\nu$.

*Blocks.* Divide $\mathcal S$ into intervals of consecutive scales $I=\{r_-,2r_-,\dots,r_+\}$ such that for each $m$ the set
$$Ch_{m,I}=\{\theta\in\Theta_{F_m}:\ r_-<r^\nu_{ml}(\theta)\le r_+\text{ for some }l\ne m,\ \nu\le N_0\}$$
has mass $\le\alpha^{-\varepsilon_I}$ (it is empty if $r_-=r_+$). Choose the blocks greedily, starting at the finest scale and each as long as possible. If a block cannot be prolonged, then for some $m,l,\nu$ the mass of $\{r_-<r_{ml}^\nu\le2r_+\}$ is at least $c\alpha^{-\varepsilon_I}$; the intervals $(r_-,2r_+]$ of different blocks are disjoint, and for each of the finitely many triples
$(m,l,\nu)$ the masses of $\{r^\nu_{ml}=r\}$, $r\in\mathcal S$, have sum $\le1$. So there are at most $C\alpha^{\varepsilon_I}$ blocks. If $\theta\notin Ch_{m,I}$, then $\nu_{ml}(\theta,r)$ is the same for all $r\in I$. So
$$F_m=\sum_{\mathbf c}F_m^{\mathbf c,I}+F_m^{Ch,I},\tag{7.3}$$
where $\mathbf c=(\mathbf c_l)_{l\ne m}\in\{1,\dots,N_0+1\}^{n-1}$ and $F_m^{\mathbf c,I}$ is the partial sum over the $\theta\notin Ch_{m,I}$ with $\nu_{ml}(\theta,r)=\mathbf c_l$ for $r\in I$, $l\ne m$; $F_m^{Ch,I}$ is the partial sum over $Ch_{m,I}$. Each $\theta$ is in at most $C$ of the sets $Ch_{m,I}$, so $\sum_IE(F_m^{Ch,I})\le CE$. For a class vector $\mathbf c$ let
$$M_{ml}=\varepsilon'(\mathbf c_l-1)\in[0,N_0\varepsilon'] .$$

**Lemma 7.2.** Let $G=F_m^{\mathbf c,I}$ and $l\ne m$.

(a) Every slab $\{|D\cdot g-a|\le r_+\}$ with $|D-e_l|\le\kappa_1$ contains the labels of caps of $G$ of total mass $\le\alpha^{-M_{ml}}$ only.

(b) If $\mathbf c_l\le N_0$, there are at most $\alpha^{M_{ml}+\varepsilon'}$ slabs $\{|D\cdot g-a|\le r_-\}$, $|D-e_l|\le\kappa_1$, such that every label of $G$ lies in one of them.

*Proof.* (a) is trivial for $\mathbf c_l=1$. If $\nu=\mathbf c_l-1\ge1$, then $r_{ml}^\nu(\theta)>r_+$ for the caps of $G$, and $\beta_\nu=\alpha^{-M_{ml}}$; use (7.2). (b) For $\nu=\mathbf c_l$ we have $r^\nu_{ml}(\theta)\le r_-$, so the labels lie in the slabs which were used for $(m,l,\nu)$, whose number is at most $\beta_\nu^{-1}$. $\square$

### 7.3 The stopping time

Let $\mathcal U$ be the set in Theorem 7.1, and let $\mathcal N$ be the set of the $x$ for which one of the following holds:

* $\mathcal M|U(F_m)|^2(x)\ge\alpha^{2+2c_0}$ for some $m$;
* $|F_m^{Ch,I}(x)|\ge\frac12\alpha^{1-c_0}$ for some $m,I$;
* $\mathcal M|U(F_m^{\mathbf c,I})|^2(x)\ge\alpha^{2+c_8}$ for some $m,\mathbf c,I$.

By (2.3) (note $m(F_m^{Ch,I})\le\alpha^{-\varepsilon_I}$ and $\int(\mathcal M|U(G)|^2)^q\le CK\,m(G)^{q-1}E(G)$)
$$|\mathcal N|\le C\big(\alpha^{-p-pc_0}+\alpha^{-p+pc_0-(q-1)\varepsilon_I}+\alpha^{\varepsilon_I-p-qc_8}\big)KE\le C\alpha^{-p-c_1}KE .\tag{7.4}$$

Let $x\in\mathcal U\setminus\mathcal N$. Let $t_0=4^{-\nu_0}s^{-2}$, $\nu_0\in\mathbf Z$, with $\alpha^{c_0}\le t_0<4\alpha^{c_0}$. By Lemma 3.5(a), (3.1) and (H1), with $4^{k_0}\le t_0<4^{k_0+1}$,
$$c\alpha^{2-2c_0}\le W_1*|U(F_m)|^2(x)\le C2^{nk_0}P_{t_0}|U(F_m)|^2(x)+C2^{-(H-n)k_0}\mathcal M|U(F_m)|^2(x),$$
and the last term is $\le C\alpha^{2+2c_0-(H-n)c_0/2}\le\alpha^{2-3c_0}$. So $P_{t_0}|U(F_m)|^2(x)\ge\alpha^{2-2nc_0}$ for all $m$. By Lemma 3.5(b), $t_0\le2^{-10}s^{-2}$. Let $T(x)$ be the first $t\in\{4t_0,16t_0,\dots\}$ with $\min_mP_t|U(F_m)|^2(x)<\alpha^{2-c_3}$. By Lemma 3.5(b) $T(x)\le2^{-8}s^{-2}$, and by (H1) and the choice
of $T(x)$
$$P_{T(x)}|U(F_m)|^2(x)\ge2^{-n}\alpha^{2-c_3}\ \ (m=1,\dots,n),\qquad P_{T(x)}|U(F_i)|^2(x)<\alpha^{2-c_3}\ \text{ for some }i.\tag{7.5}$$
$T(x)^{-1/2}\in\mathcal S$. Only finitely many numbers $T(x)$ occur. Choosing disjoint balls greedily, from the largest radius to the smallest, we find $x_\lambda\in\mathcal U\setminus\mathcal N$, $\lambda\in\{1,2,\dots\}$, such that with $T_\lambda=T(x_\lambda)$ the balls $B_\lambda=\{|x-x_\lambda|<\sqrt{T_\lambda}\}$ are disjoint and
$\mathcal U\setminus\mathcal N\subset\bigcup_\lambda2B_\lambda$. (The index $\lambda$ has nothing to do with the tolerance.)

Fix $\lambda$. Let $r=T_\lambda^{-1/2}$ and let $I$ be the block of $r$. By (7.3) and the definition of $\mathcal N$, for each $x\in(\mathcal U\setminus\mathcal N)\cap2B_\lambda$ and each $m$ there is $\mathbf c$ with $|F_m^{\mathbf c,I}(x)|\ge c\alpha^{1-c_0}$. We choose class vectors $\mathbf c^{(m)}=\mathbf c^{(m)}(\lambda)$, $m=1,\dots,n$, such that the set
$$\mathcal U_\lambda=\{x\in(\mathcal U\setminus\mathcal N)\cap2B_\lambda:\ |G_m(x)|\ge c\alpha^{1-c_0}\ \text{for all }m\},\qquad G_m:=F_m^{\mathbf c^{(m)},I},$$
satisfies $|(\mathcal U\setminus\mathcal N)\cap2B_\lambda|\le C|\mathcal U_\lambda|$. If $|\mathcal U_\lambda|=0$ we drop $\lambda$. So
$$|\mathcal U\setminus\mathcal N|\le C\sum_\lambda|\mathcal U_\lambda|.\tag{7.6}$$
Define $M_{ml}=M_{ml}(\lambda)$ as in 7.2 and the real numbers $\mathsf c$, $x_m$, $X$, $\mathsf d$ (depending on $\lambda$) by
$$|\mathcal U_\lambda|=\alpha^{-\mathsf c}|B_\lambda|,\qquad W_r*|U(G_m)|^2(x_\lambda)=\alpha^{2-x_m},\qquad X=\sum_mx_m,\qquad\mathsf d=(n-1)\mathsf c-X.$$

**The trivial bound.** By (7.5) and (H2) $\mathcal M|U(F_1)|^2\ge c\alpha^{2-c_3}$ on all $B_\lambda$. Hence $\sum_\lambda|B_\lambda|\le C\alpha^{-p+qc_3}KE$, and
$$\sum_{\lambda:\,\mathsf c(\lambda)\ge(q+1)c_3}|\mathcal U_\lambda|\le C\alpha^{-p-c_3}KE.\tag{7.7}$$
So from now on we only consider $\lambda$ with $\mathsf c<(q+1)c_3\le3c_3$. Since $x_\lambda\notin\mathcal N$ and $|\mathcal U_\lambda|\le2^n|B_\lambda|$,
$$x_m\ge-2c_8=-O(\eta c_3),\qquad\mathsf c\ge-O(\eta c_3).\tag{7.8}$$

### 7.4 Local inequalities before the stopping time

Let $w_*=\frac{1-\eta_0}{n-1}$. In this subsection $\lambda$ is fixed (with $\mathsf c<3c_3$), $r=T_\lambda^{-1/2}\in I$.

**Lemma 7.3.** (a) $\mathsf d\ge-O(\eta c_3)$. (b) $x_m\le C_1c_3$ for all $m$. (c) $\max(X,\mathsf d)\ge\frac12c_3-O(\eta c_3)$.

*Proof.* We apply Lemma 3.3 with $A=1$, $\tau=T_\lambda$, $\mathsf p_m=w_*$, $N_m=\mathbf Re_m$ $(m=1,\dots,n)$ to $v_m(\sigma)=P_\sigma|U(G_m^*)|^2$, where $G_m^*=G_m$ or $G_m^*=F_m$. (i) is (7.1), as $s^2\le T_\lambda^{-1/2}$. (ii) holds coordinate by coordinate: for $\xi\in\mathbf R^n$ and each $m$
$$w_*\sum_j\xi_j^2-w_*^2\Big(\sum_j\xi_j\Big)^2\ge c\sum_j\xi_j^2-C\xi_m^2,$$
because $(n-1)w_*<1$. On $\mathcal U_\lambda$ all $|U(G_m^*)|^2\ge c\alpha^{2-2c_0}$, and $\mathcal U_\lambda\subset2B_\lambda$. So
$$c\,\alpha^{-\mathsf c+nw_*(2-2c_0)}\le P_{T_\lambda}\Big(\prod_m|U(G_m^*)|^{2w_*}\Big)(x_\lambda)\le C\prod_m\big(P_{T_\lambda}|U(G_m^*)|^2(x_\lambda)\big)^{w_*}.\tag{7.9}$$
(a) Let $G_m^*=G_m$ for all $m$. As $p_{T_\lambda}\le CW_r$, (7.9) gives $\mathsf c\ge w_*X-O(\eta c_3)$. Therefore $X\le2(n-1)\mathsf c+O(\eta c_3)$ and $|X|\le Cc_3$, so $\mathsf c\ge\frac X{n-1}-O(\eta c_3)$. (b) By (7.8), $x_m\le X+O(\eta c_3)\le6(n-1)c_3+O(\eta c_3)\le C_1c_3$. (c) Let $i$ be an index as in (7.5) for $x=x_\lambda$, $G_i^*=F_i$ and $G_m^*=G_m$ for
$m\ne i$. Then $\mathsf c\ge w_*(X-x_i+c_3)-O(\eta c_3)$, so $\mathsf d\ge c_3-x_i-O(\eta c_3)$. If $x_i\le\frac12c_3$, then $\mathsf d\ge\frac12c_3-O(\eta c_3)$; otherwise $X\ge x_i-O(\eta c_3)\ge\frac12c_3-O(\eta c_3)$. $\square$

*Windows.* We use the windows of 5.2 for the wave $G_m$ (with $U(G_m)$) at the scale $R=r$; $U_h$, $U_{h,\mathsf a}$, $U_h^\sharp$ are defined with $U(G_m)$, and only windows for which $\Theta_h$ contains a cap of $G_m$ are used. Then $U(G_m)=\sum_hU_h$. By (5.3) and $W_r*W_r\le CW_r$
$$\sum_hW_r*|U_h^\sharp|^2\le CW_r*|U(G_m)|^2.\tag{7.10}$$

**Lemma 7.4** (tight indices). If $\kappa_1$ is small, depending on $n,b,c_*$, then $x_m\le\sum_{l\ne m}M_{ml}+O(\eta c_3)$ for every tight index $m$.

*Proof.* If $\mathbf c^{(m)}_l=N_0+1$ for some $l$, then $M_{ml}=N_0\varepsilon'\ge C_1c_3\ge x_m$. Otherwise by Lemma 7.2(b) the labels of $G_m$ lie in at most $\alpha^{\sum_l(M_{ml}+\varepsilon')}$ sets, each of which is contained in the intersection of $n-1$ slabs $\{|D_l\cdot g-a_l|\le r\}$, $|D_l-e_l|\le\kappa_1$, $l\ne m$. If $x$ is the difference of two labels in such a set,
then $|x_l|\le2r+\kappa_1|x|$ for $l\ne m$, and Lemma 2.5(a) gives $|x|\le(1+c_*^{-1})\sum_{l\ne m}|x_l|\le C(c_*)(r+\kappa_1|x|)$, so $|x|\le C(c_*)r$ if $\kappa_1$ is small. So the number $N$ of the windows $h$ is at most $C\alpha^{\sum_lM_{ml}+n\varepsilon'}$. By Lemma 2.5(b) the spectrum of each component of $U_h$ has diameter $\le Cr$; so for given $h,\omega$ there are at
most $C$ points $\mathsf a$ with $U_{h,\mathsf a}^\omega\ne0$, and $|U_h|^2\le C|U_h^\sharp|^2$. The spectrum of each component of $U_{h,\mathsf a}$ lies in a ball of radius $Cr$, so $|U_{h,\mathsf a}|^2\le CW_r*|U_{h,\mathsf a}|^2$. Let $x\in\mathcal U_\lambda$. As $|x-x_\lambda|\le2/r$, we get with (7.10)
$$c\alpha^{2-2c_0}\le|U(G_m)(x)|^2\le N\sum_h|U_h(x)|^2\le CN\sum_hW_r*|U_h^\sharp|^2(x)\le CN\,W_r*|U(G_m)|^2(x)\le C'N\,W_r*|U(G_m)|^2(x_\lambda)=C'N\alpha^{2-x_m}.$$
This is the claim. $\square$

**Lemma 7.5** (linear algebra for far indices). There is $c_*\in(0,1)$, depending on $n,b,\eta_0$ only, and there are $a_0,c_0',C_0'>0$ with the following property. Let $k$ be an index with $C_k<c_*$, and let $l_0$ be an index with $C_{l_0}=1$. Let
$$N_m=\mathbf Re_m\ (m\ne k),\qquad N'=\operatorname{span}\big(\{e_k\}\cup\{Be_l:l\ne k,l_0\}\big),\qquad N''=\operatorname{span}(e_k,Be_{l_0}).$$
Then $\dim N'=n-1$, $\dim N''=2$, the Gram determinants of the given spanning vectors are $\ge c_0'$, and there is a symmetric matrix $A$ with $a_0\le A\le1$ such that (ii) of Lemma 3.3 holds with the constants $c_0',C_0'$ for these $n+1$ subspaces, all with the weight $w_*$.

*Proof.* The set of the pairs $(\mathbf v,B)$ with $\mathbf v\in[0,1]^n$, at least two components equal to 1, $B$ symmetric, $B\mathbf v=0$ and $b|x|^2\le x^TBx\le b^{-1}|x|^2$ on $\mathbf v^\perp$ is compact. Consider first those with $C_k=0$. *Dimensions.* Let $a_ke_k+\sum_{l\ne k,l_0}a_lBe_l=0$. As $e_k\perp\mathbf v$, there is $y_0\perp\mathbf v$ with $By_0=e_k$,
and $e_k\cdot y_0=y_0^TBy_0>0$. So $a_ky_0+\sum_{l\ne k,l_0}a_le_l\in\mathbf R\mathbf v$. The $k$-th component gives $a_k=0$, then the $l_0$-th component shows that $\sum a_le_l=0$. In the same way, if $a_ke_k+a_{l_0}Be_{l_0}=0$, then $a_k=0$ and $a_{l_0}e_{l_0}\in\mathbf R\mathbf v$, so $a_{l_0}=0$, since $\mathbf v$ has two components equal to 1. So $N'$, $N''$ have
the dimensions $n-1$, $2$. Since $\mathbf v\perp e_k$ and $\mathbf v\perp Be_l$, $N'^\perp=\mathbf R\mathbf v$.

*The condition (3.3)* for $E_m=e_m^\perp$ $(m\ne k)$, $E'=N'^\perp$, $E''=N''^\perp$ and the weights $w_*$. Let $Z\ne0$ be a subspace, $d=\dim Z$, and let $a$ be the number of the $m\in\{1,\dots,n\}$ with $Z\not\subset e_m^\perp$. Then $\sum_{m=1}^n\dim(Z\cap e_m^\perp)=nd-a$. We claim
$$\sum_{m\ne k}\dim(Z\cap e_m^\perp)+\dim(Z\cap\mathbf R\mathbf v)+\dim(Z\cap E'')\le(n-1)d,$$
which means $\dim(Z\cap\mathbf R\mathbf v)+\dim(Z\cap E'')-\dim(Z\cap e_k^\perp)\le a-d$. $Z$ is contained in the coordinate subspace $Z^*$ of dimension $a$ spanned by the $e_m$ with $Z\not\subset e_m^\perp$, so $a\ge d$; and $E''\subset e_k^\perp$, so the left side is $\le\dim(Z\cap\mathbf R\mathbf v)\le1$. If $a\ge d+1$ or $\mathbf v\notin Z$, the claim holds. Let $a=d$
and $\mathbf v\in Z$. Then $Z=Z^*$ is a coordinate subspace, and $e_{l_0}\in Z$ because $C_{l_0}\ne0$. As $e_{l_0}\in e_k^\perp$ and $e_{l_0}\cdot Be_{l_0}>0$ ($e_{l_0}\notin\mathbf R\mathbf v$), $e_{l_0}$ is in $Z\cap e_k^\perp$, but not in $E''$. So $\dim(Z\cap E'')\le\dim(Z\cap e_k^\perp)-1$ and the left side is $\le0$. This proves the claim. Multiplication with $w_*=\frac{1-\eta_0}{n-1}$ gives (3.3).

*Small $C_k$.* $\dim N'=n-1$, $\dim N''=2$ and (3.3) are open conditions on $(\mathbf v,B)$: the dimension of an intersection is upper semicontinuous, and the unit spheres of the subspaces $Z$ form a compact set. So there is $c_*>0$ such that they hold for all $(\mathbf v,B)$ with $C_k\in[0,c_*]$. Apply Lemma 3.6 to this compact set. $\square$

**Lemma 7.6** (far indices). If $\mu,b^{-1}\kappa_1\le\mu_*$, where $\mu_*$ depends on $n,b,H$ and the constants of Lemma 7.5 only, then $x_k\le\sum_{l\ne k}M_{kl}+\mathsf d+O(\eta c_3)$ for every far index $k$.

*Proof.* As in Lemma 7.4 we may assume that $\mathbf c^{(k)}_l\le N_0$ for all $l\ne k$ (otherwise $M_{kl}\ge C_1c_3\ge x_k$ for some $l$; use Lemma 7.3(a)). Fix $l_0$ with $C_{l_0}=1$; $l_0\ne k$. For each $l\ne k$ take the at most $\alpha^{M_{kl}+\varepsilon'}$ slabs of Lemma 7.2(b), and assign to each window $h$ of $G_k$ one of them which contains a label of a cap of $G_k$ in $\Theta_h$. If the slab
$\mathsf s=\{|D\cdot g-a|\le r_-\}$ is assigned to $h$, then $|D\cdot g-a|\le2r$ in the window $h$. Let $\mathsf s$ run over the slabs for $l_0$, and let $\mathsf q$ run over the $(n-2)$-tuples of slabs for the $l\ne k,l_0$. Let $U_{\mathsf s}$, $U_{\mathsf q}$ be the sum of the $U_h$ over the windows to which $\mathsf s$, resp. the components of $\mathsf q$, are assigned. The number of the $\mathsf s$ and
$\mathsf q$ is
$$N_{\mathsf s}\le\alpha^{M_{kl_0}+\varepsilon'},\qquad N_{\mathsf q}\le\alpha^{\sum_{l\ne k,l_0}(M_{kl}+\varepsilon')},\qquad U(G_k)=\sum_{\mathsf s}U_{\mathsf s}=\sum_{\mathsf q}U_{\mathsf q}.$$
*Enrichment.* Let $C_2$ be a large constant, depending on $n$ and $H$ only. For a slab $\{|D\cdot g-a|\le r_-\}$ let $\ell(g)=(D\cdot g-a)/(C_2r)$. Let $\hat U_{\mathsf s}$ have the components $\ell(g(D))^jU_{\mathsf s}$, $j=0,1,2,\dots$, and let $\hat U_{\mathsf q}$ have the components $\prod_{l\ne k,l_0}\ell_l(g(D))^{j_l}U_{\mathsf q}$, $j_l=0,1,2,\dots$. In a window to which the slab is assigned, $|\ell|\le\frac2{C_2}$, and multiplied by a cutoff to the window
$\ell(g)^j$ is a function of $(g-h)/(\delta r)$ with derivatives bounded by those of a fixed function times $4^{-j}$, if $C_2$ is large. So $|\ell(g(D))^jU_{h,\mathsf a}|^2\le C4^{-j}W_r*|U_{h,\mathsf a}|^2$. The convolution with $J_{T_\lambda}$ (see 3.1; $W_r\approx J_{T_\lambda}$) couples, for each $\omega$, each $(h,\mathsf a)$ with at most $C$ others. With $W_r*W_r\le CW_r$ and (7.10) it follows that
$$\sum_{\mathsf s}W_r*|\hat U_{\mathsf s}|^2+\sum_{\mathsf q}W_r*|\hat U_{\mathsf q}|^2\le C\sum_hW_r*|U_h^\sharp|^2\le CW_r*|U(G_k)|^2.\tag{7.11}$$
*Structure.* The functions $\hat U_{\mathsf s}$, $\hat U_{\mathsf q}$ are of the form $U(G')$, where $G'$ is a wave of index $k$ with the same labels as $G_k$. So (7.1) holds for them, with $m=k$. Moreover $D\cdot(g-g')=BD\cdot(z-z')$ for frequencies $z,z'$ of the same component. So $BD\cdot\nabla|\hat U_{\mathsf s}|^2$ corresponds to the factor $2\pi iC_2r(\ell(g)-\ell(g'))$, and
$|BD\cdot\nabla|\hat U_{\mathsf s}|^2|\le Cr|\hat U_{\mathsf s}|^2$. Since $|Be_{l_0}-BD|\le b^{-1}\kappa_1$, we see that
$$Be_{l_0}\cdot\nabla\sum_{\mathsf s}|\hat U_{\mathsf s}|^2=b^{-1}\kappa_1\sum_{\ell=1}^n\partial_\ell H'_\ell+rJ',\qquad|H'_\ell|\le\sum_{\mathsf s}|\hat U_{\mathsf s}|^2,\quad|J'|\le C\sum_{\mathsf s}|\hat U_{\mathsf s}|^2,$$
and the same holds for $\sum_{\mathsf q}|\hat U_{\mathsf q}|^2$ and the vectors $Be_l$, $l\ne k,l_0$.

*Conclusion.* Let $A$ be the matrix of Lemma 7.5 for the given system and $\mathcal A=\nabla\cdot A\nabla$. We apply Lemma 3.3 with $\tau=T_\lambda$ to the $n+1$ functions $e^{\sigma\mathcal A}|U(G_m)|^2$ $(m\ne k)$, $e^{\sigma\mathcal A}\sum_{\mathsf q}|\hat U_{\mathsf q}|^2$ and $e^{\sigma\mathcal A}\sum_{\mathsf s}|\hat U_{\mathsf s}|^2$, with the subspaces $N_m,N',N''$ and all weights equal to $w_*$. Condition (i) holds with a
multiple of $\max(\mu,b^{-1}\kappa_1)$ in the place of $\mu$, since $\tau^{-1/2}=r\ge s^2$; the constant $C_0$ there depends on $n,b,H$ and the constants of Lemma 7.5 only. The kernel of $e^{T_\lambda\mathcal A}$ is $\ge cT_\lambda^{-n/2}$ on $|y|\le2\sqrt{T_\lambda}$, and it is $\le CW_r$. On $\mathcal U_\lambda$ we have $|U(G_m)|^2\ge c\alpha^{2-2c_0}$ and, by Cauchy-Schwarz, $\sum_{\mathsf s}|\hat U_{\mathsf s}|^2\ge N_{\mathsf s}^{-1}|U(G_k)|^2$, and similarly for
$\mathsf q$. So with (7.11)
$$c\,\alpha^{-\mathsf c}\,\alpha^{(n+1)w_*(2-2c_0)}(N_{\mathsf s}N_{\mathsf q})^{-w_*}\le C\,\alpha^{w_*\sum_{m\ne k}(2-x_m)}\,\alpha^{2w_*(2-x_k)},$$
that is $\mathsf c/w_*\ge X+x_k-\sum_{l\ne k}M_{kl}-O(\eta c_3)$. As $|\mathsf c|\le3c_3$, $\mathsf c/w_*=(n-1)\mathsf c+O(\eta_0c_3)$. $\square$

*Summary.* There are at most $n-2$ far indices. So Lemmas 7.3(a), 7.4 and 7.6 give
$$\sum_{l}\sum_{m\ne l}M_{ml}\ge X-(n-2)\,\mathsf d-O(\eta c_3).\tag{7.12}$$

### 7.5 The flow after the stopping time

*Classes of $\lambda$.* We divide the remaining $\lambda$ (those with $\mathsf c<3c_3$) into classes such that in one class the block $I$ and the class vectors $\mathbf c^{(1)},\dots,\mathbf c^{(n)}$ are fixed and each of the numbers $\mathsf c,x_1,\dots,x_n$ varies in an interval of length $1/\log\alpha$. By (7.8) and Lemma 7.3(b) these numbers are bounded, so for each block there
are at most $C(\log\alpha)^{n+1}$ classes. In one class the functions $G_m$ and the numbers $M_{ml}$ are fixed. We fix one $\lambda$ of the class and denote its numbers by $\mathsf c,x_m,X,\mathsf d$; for the other $\lambda$ of the class $\alpha^{\mathsf c},\alpha^{x_m}$ change only by bounded factors.

**Proposition 7.7.** Let $l\in\{1,\dots,n\}$, $X_l=\sum_{m\ne l}x_m$. If a class satisfies
$$(q-1)\sum_{m\ne l}M_{ml}\ge qX_l-(n-1)\mathsf c+(n-1)c_9,\tag{7.13}$$
then
$$\sum_{\lambda\text{ in the class}}|B_\lambda|\le C\alpha^{-p+\mathsf c-\frac34c_9}(K+1)E .$$

*Coordinates.* Let $l$ be fixed. We introduce coordinates $y$ by $x=\mathsf Ly$, $x_l=y_l$, $x_m=Ly_m$ $(m\ne l)$. We use Section 4 in the space of the $y$, with the $N=n-1$ functions $\tilde u_m(y)=u_m(\mathsf Ly)$, $u_m=|U(G_m)|^2$, $m\ne l$, and $V=\mathbf Re_l$. (The indices $m\neq l$ play the role of $1,\dots,N$. $G_m\not\equiv0$, because $|\mathcal U_\lambda|>0$ [editor, B 5].) $\Delta_y$ is the Laplacian in $y$,
$$f_m(t,\cdot)=e^{t\Delta_y}\tilde u_m,\quad S=\sum_{m\ne l}f_m,\quad\Phi=G\Big(\prod_{m\ne l}f_m^w\Big),\quad\Theta_0=\alpha^{2q_1-wX_l},\quad\kappa_0=1-\frac q{q_1},$$
and $D$, $\mathcal E$ are defined with the $y$-gradient and $dy$. $\int\tilde u_m\,dy=L^{-(n-1)}\int u_mdx$. By (7.1), $\partial_{y_m}\tilde u_m=L\mu\big(\sum_{\ell\ne l}L^{-1}\partial_{y_\ell}\tilde H_\ell+\partial_{y_l}\tilde H_l\big)+Ls^2\tilde J$. So (4.1) holds with $L\mu\le\mu_0$ in the place of $\mu$ and with $w_0=Ls^2$; (4.2) holds by the choice
of $w$. The constants of Section 4 do not depend on $L$. In what follows constants may depend on $L$.

*The choice of $L$ and lightness.* Let $M\in\mathcal L$, so $\hat M\in C_c^\infty$ is supported in $\{|\zeta|\le C_{\mathcal L},|\zeta_l|\ge c_{\mathcal L}\}$. In the coordinates $x$, $M_t*\tilde u_m$ is the function $M^{(L)}_R*u_m$, $R=t^{-1/2}$, with $\hat M^{(L)}(\zeta)=\hat M(\mathsf L\zeta)$. For $D\in\operatorname{supp}\hat M^{(L)}$ we have
$c_{\mathcal L}\le|D_l|\le C_{\mathcal L}$ and $|D_m|\le C_{\mathcal L}/L$ for $m\ne l$. We choose $L$ so large that $|D/D_l-e_l|\le\frac12\kappa_1$. After a finite partition we may assume that $\hat M^{(L)}\in C_c^\infty(\mathcal D)$ for a small ball $\mathcal D$ with $|D/D_l-e_l|\le\kappa_1$ on $\mathcal D$; by Lemma 2.5(c) (as $\kappa_1\le b^2/16$), $\mathcal D$ satisfies (5.1).
A slab $\{|D\cdot g-a|\le2^kr_+\}$, $D\in\mathcal D$, $k\ge0$, is covered by $C2^k$ slabs of width $r_+$ in the direction $D/D_l$. So by Lemma 7.2(a)
$$G_m\text{ is }(\mathcal D,\beta)\text{-light at scale }2^kr_+\text{ with }\beta=\min(1,C2^k\alpha^{-M_{ml}}).\tag{7.14}$$

**Lemma 7.8.** Suppose (7.13). Let $(t,y)$ be a point with $t>0$. Then there is $m\ne l$ with
$$\Phi\,f_m^{-q}\,\alpha^{-(q-1)M_{ml}}\le\Theta_0\,\alpha^{-p+\mathsf c-c_9}.$$

*Proof.* Let $f_m(t,y)=\alpha^{2-y_m}$, $Y=\sum_{m\ne l}y_m$, and let $\phi=\log_\alpha\Phi(t,y)$. If the claim is false for all $m\ne l$, then, as $p=2q$, $\phi+qy_m-(q-1)M_{ml}>2q_1-wX_l+\mathsf c-c_9$ for all $m\ne l$, and the sum over $m$ is
$$(n-1)\phi+qY-(q-1)\sum_{m\ne l}M_{ml}>(n-1)(2q_1-wX_l+\mathsf c-c_9).$$
We have $\prod f_m^w=\alpha^{2q_1-wY}$ and $(n-1)w=q_1$. By (4.3), $\phi\le2q_1-wY$ and $\phi\le\kappa_0(2q_1-wX_l)+\frac q{q_1}(2q_1-wY)$. If $Y\ge X_l$, the first bound gives $(n-1)\phi+qY\le2(n-1)q_1-(q_1-q)Y\le2(n-1)q_1-(q_1-q)X_l$. If $Y<X_l$, the second one gives
$(n-1)\phi+qY\le2(n-1)q_1-(q_1-q)X_l-qY+qY$, the same bound. Hence
$$-(q_1-q)X_l-(q-1)\sum_{m\ne l}M_{ml}>-q_1X_l+(n-1)(\mathsf c-c_9),$$
which contradicts (7.13). $\square$

**Lemma 7.9.** Suppose (7.13). Let $t_-=r_+^{-2}$ and $t_*=s^{-2}$. Then
$$\int\Phi(t_*)\,dy+\int_{t_-}^{t_*}\!\!\int\Phi D^2\,dy\frac{dt}t\le C\Theta_0\,\alpha^{-p+\mathsf c-c_9}\log^2\alpha\,(K+1)E .$$

*Proof.* Let $t^{(k)}=4^{-k}t_-$, $k=0,1,\dots$, and let $m(t,y)$ be the smallest index $m\ne l$ as in Lemma 7.8. Corollary 4.8 with $t_1=t^{(k)}$, $t_2=t_*$, $j(t,y)=m(t,y)$, $\mathcal Y=\emptyset$ gives, if $L^2s^4H_1s^{-2}\le1$ (which holds for small $\kappa$),
$$\mathcal E(t^{(k)})\le C\Big(\int\Phi(t_*)dy+\mathcal E(t_*)\Big)+\zeta\mathcal E(t^{(k+1)})+C_\zeta\sum_{M\in\mathcal L}\iint_{\mathcal B^*,\,t^{(k)}\le t\le t_*}\Phi f_{m(t,y)}^{-2}|M_t*\tilde u_{m(t,y)}|^2dy\frac{dt}t .\tag{7.15}$$
By Lemma 7.8 the last sum is at most
$$\Theta_0\,\alpha^{-p+\mathsf c-c_9}\sum_{M\in\mathcal L}\sum_{m\ne l}\alpha^{(q-1)M_{ml}}\iint_{\mathcal B^*,\,t^{(k)}\le t\le t_*}f_m^{q-2}|M_t*\tilde u_m|^2dy\frac{dt}t .$$
Let $R=t^{-1/2}$ and $\Sigma_R(x)=f_m(t,y)+W_R*u_m(x)$, $x=\mathsf Ly$, where the convolution is taken in $x$. As $|\mathsf Ly'|\ge|y'|$, (3.1) in the space of the $y$ shows $W_R*u_m(x)\le C\sum_{j\ge0}2^{-(H-n)j}f_m(4^jt,y)$, and by (4.8) this is $\le Cf_m(t,y)$ on $\mathcal B^*$, since $H\ge n+2G_0+1$. So $f_m^{q-2}\le C\Sigma_R^{q-2}$ on $\mathcal B^*$.
With $\frac{dt}t=2\frac{dR}R$, $s\le R\le2^kr_+$, (7.14) and Proposition 5.1 (integrated over $\varrho\in[1,2)$), the double integral is at most
$$CK\,E(G_m)\,\beta^{q-1}\log^2(2/\beta)\le CKE\,2^{k(q-1)}\alpha^{-(q-1)M_{ml}}\log^2\alpha .$$
Next, $\|S(t_*)\|_\infty\le C$: $e^{t\Delta_y}$ is, in the coordinates $x$, the composition of $P_t$ and of the heat flow of time $(L^2-1)t$ in the variables $x_m$, $m\ne l$; use Lemma 3.5(b). So by (4.4) and $1<q_1\le2$
$$\int\Phi(t_*)dy+\mathcal E(t_*)\le C\int S(t_*)^{q_1}dy\le C\int S(t_*)dy\le CE .$$
Moreover $E\le\Theta_0\alpha^{-p+\mathsf c-c_9}E$, because $2q_1-wX_l-2q+\mathsf c-c_9\ge2(q_1-q)-Cc_3>0$ for small $\eta$. So (7.15) reads
$$\mathcal E(t^{(k)})\le\zeta\mathcal E(t^{(k+1)})+C'_\zeta2^k\,\mathsf A,\qquad\mathsf A=\Theta_0\alpha^{-p+\mathsf c-c_9}\log^2\alpha\,(K+1)E .$$
As $\zeta=\frac14$, we can iterate. As $\mathcal E(t^{(k)})\le\mathcal E(0)<\infty$, we get $\mathcal E(t_-)\le\sum_k4^{-k}C'2^k\mathsf A\le C\mathsf A$. $\square$

*Proof of Proposition 7.7.* *Levels.* Let $\lambda$ be in the class and let $k_1\in\mathbf N$ be minimal with $2^{(H-n)k_1}\ge\alpha^{C_1c_3+2c_8}$. As $x_\lambda\notin\mathcal N$, (3.1) and (H1) give for $m\ne l$
$$\alpha^{2-x_m}\le CW_r*u_m(x_\lambda)\le C2^{nk_1}P_{4^{k_1}T_\lambda}u_m(x_\lambda)+C2^{-(H-n)k_1}\alpha^{2+c_8},$$
and by Lemma 7.3(b) the last term is at most half of the left side for large $\alpha$. So $P_{4^{k_1}T_\lambda}u_m(x_\lambda)\ge c2^{-nk_1}\alpha^{2-x_m}\ge\alpha^{2-x_m-c_{10}}$ with the number $c_{10}$ of 7.1. In particular $P_{4^{k_1}T_\lambda}u_m(x_\lambda)>\alpha$, and Lemma 3.5(b) shows
$8\cdot4^{k_1}T_\lambda\le s^{-2}=t_*$. Let $\rho_\lambda=2^{k_1}\sqrt{T_\lambda}$ and $\tau_\lambda=8\rho_\lambda^2\in[t_-,t_*]$. The kernel of $e^{t\Delta_y}$ in the coordinates $x$ is $\ge L^{-(n-1)}p_t$. So with $y_\lambda=\mathsf L^{-1}x_\lambda$ and (H2) (in the space of the $y$)
$$f_m(\tau_\lambda,y)\ge cf_m(\rho_\lambda^2,y_\lambda)\ge c'\alpha^{2-x_m-c_{10}}\qquad(|y-y_\lambda|<\rho_\lambda,\ m\ne l).$$
Therefore $\prod_{m\ne l}f_m^w\ge c\,\alpha^{-(n-1)wc_{10}}\Theta_0$ and, by the definition of $G$, $\Phi(\tau_\lambda,\cdot)\ge c\,\alpha^{-2nc_{10}}\Theta_0$ on $B'_\lambda:=\{y:|y-y_\lambda|<\rho_\lambda\}$.

*Hitting.* In the coordinates $y$, $B_\lambda$ is contained in $\{|y-y_\lambda|<\sqrt{T_\lambda}\}\subset B'_\lambda$. By Vitali's lemma (the radii are bounded) there is a subset $\Lambda$ of the class such that the $B'_\lambda$, $\lambda\in\Lambda$, are disjoint and every $B'_\lambda$ of the class is contained in some $5B'_{\lambda'}$, $\lambda'\in\Lambda$. As the $B_\lambda$ are disjoint, $\sum|B_\lambda|\le L^{n-1}5^n\sum_{\lambda\in\Lambda}|B'_\lambda|$
(with the measure $dy$ on the right). By Lemma 4.1 the function $\Psi$ there satisfies $(\partial_t-\Delta_y)\Psi\ge-C\Phi D^2/t$ and $\Psi\ge\frac12\Phi$ for $t\le t_*$. The radii $\rho_\lambda$ are of the form $2^\nu\rho_0$. So Lemma 3.2 and Lemma 7.9 give
$$c\,\alpha^{-2nc_{10}}\Theta_0\sum_{\lambda\in\Lambda}|B'_\lambda|\le C\Big(\int\Phi(t_*)dy+\int_{t_-}^{t_*}\!\!\int\Phi D^2dy\frac{dt}t\Big)\le C\Theta_0\,\alpha^{-p+\mathsf c-c_9}\log^2\alpha\,(K+1)E .$$
Since $2nc_{10}\le\frac18c_9$, this proves the proposition. $\square$

### 7.6 End of the proof of Theorem 7.1

**Lemma 7.10.** If $\eta$ is small enough and $\alpha\ge\alpha_0$, then for every $\lambda$ with $\mathsf c<3c_3$ there is $l\in\{1,\dots,n\}$ with (7.13).

*Proof.* If not, then $(q-1)\sum_{m\ne l}M_{ml}<qX_l-(n-1)\mathsf c+(n-1)c_9$ for all $l$. We sum over $l$. As $\sum_lX_l=(n-1)X$ and $(n-1)\mathsf c=X+\mathsf d$, (7.12) gives
$$(q-1)\big(X-(n-2)\mathsf d\big)-O(\eta c_3)<q(n-1)X-n(X+\mathsf d)+n(n-1)c_9,$$
that is
$$\big[(n-1)-q(n-2)\big]X+\big[n-(q-1)(n-2)\big]\mathsf d\le O(\eta c_3).$$
Both brackets are positive numbers depending on $n,p$ only, because $q<\frac{n-1}{n-2}$. By (7.8) and Lemma 7.3(a), $X,\mathsf d\ge-O(\eta c_3)$, and by Lemma 7.3(c) one of them is $\ge\frac12c_3-O(\eta c_3)$. This is a contradiction if $\eta$ is small. $\square$

By Lemma 7.10, applied to the fixed $\lambda$ of a class, Proposition 7.7 can be applied to every class with a suitable $l$. So for each class
$$\sum_{\lambda\text{ in the class}}|\mathcal U_\lambda|\le C\alpha^{-\mathsf c}\sum_{\lambda\text{ in the class}}|B_\lambda|\le C\alpha^{-p-\frac34c_9}(K+1)E .$$
There are at most $C\alpha^{\varepsilon_I}(\log\alpha)^{n+1}$ classes, and $\varepsilon_I\le\frac14c_9$. Together with (7.4), (7.6), (7.7) we get $|\mathcal U|\le C\alpha^{-p-c_1}(K+1)E$. This proves Theorem 7.1, hence Theorem 2.4 and Theorem 1. $\square$

## 8. What this does and does not settle

**Settled, if the proof is correct.** For every $n\ge3$ the $\ell^2$ decoupling inequality (3) of Bourgain and Demeter (arXiv:1403.5335v3) for the paraboloid in $\mathbf R^n$ holds without the factor $\delta^{-\varepsilon}$ for $2\le p<\frac{2(n-1)}{n-2}$. For $n=3$ this is the whole range below the critical exponent 4, and the proof does not use `NOTE-DIMENSION-3.md` [editor]. For
$n\ge4$ it is a part of the range asked for. The inequality holds for all $\rho$-separated sets of caps, and (2.1) for functions with values in a Hilbert space.

**Other proofs in this collection** [editor]. The same statement is Theorem 1 in Part I of `NOTE-ALL-DIMENSIONS.md`, by another AI agent; that text was finished a few hours earlier. For $n=3$ there is also the proof in `NOTE-DIMENSION-3.md`. Both proofs for all $n$ follow the same outline (heat flow and induction on the rank, after Kailong Yang and Z. Wang), and at the top rank both
remove heavy slabs of caps, divide the scales into blocks, and stop at the first time $t$ at which $P_t|U(F_m)|^2$ is smaller than $\alpha^{2-c_3}$ for some $m$, as in `NOTE-DIMENSION-3.md`. For the ranks $r<n$ the other text quotes the recursion from the paper `papers/p344-lossless-subcritical-decoupling-paraboloid.pdf`; here it is proved, with another
normalisation of the systems and with the detection of a prescribed wave. At the top rank the other text uses an $n$-linear local inequality and, for a wave that is cut into slabs, an $(n-1)$-linear one, and it bounds the volume of the balls by almost orthogonality and a maximal function; here there is, besides the $n$-linear inequality (Lemma 7.3), one
local inequality for each wave (Lemmas 7.4 and 7.6), and the volume of the balls is bounded by a heat flow for the product of $n-1$ of the waves (Proposition 7.7).

**Not settled.**

* *$n\ge4$ and $\frac{2(n-1)}{n-2}\le p<\frac{2(n+1)}{n-1}$.* The exponent $\frac{2(n-1)}{n-2}$ enters at two places which are independent of each other. (1) In the recursion, the step from rank $r$ to rank $r+1$ uses $(r-1)\frac qr<1$, that is $p<\frac{2r}{r-1}$, in (4.2) and Lemma 4.4; for $r=n-1$ this is $p<\frac{2(n-1)}{n-2}$. For $r$ transversal waves
in $\mathbf R^n$ this is the range in which the heat flow alone controls the product; beyond it one would have to use the curvature for $n-1$ transversal waves. (2) At the top rank, the first bracket at the end of the proof of Lemma 7.10 is $(n-1)-q(n-2)$, and the weight $w$ of 7.1 has to satisfy $\frac q{n-1}<w<\frac1{n-2}$. For larger $p$ the inequalities of
Section 7 do not contradict each other. This can be seen in the simplest example: all caps are present with equal coefficients and all waves are focused at one point $x_\lambda$. Then, up to small errors, $T_\lambda=\alpha^{2c_3/(n-1)}$, $x_m=c_3$, $\mathsf c=\frac n{n-1}c_3$, $M_{ml}=\frac{c_3}{n-1}$, so $\mathsf d=0$, there is equality in Lemma 7.4 and (7.12), and
(7.13) becomes $q-1\ge q(n-1)-n$, that is $q\le\frac{n-1}{n-2}$. For larger $q$ the method gives nothing for this example, although the inequality is true for it up to the critical exponent. So this is a limit of the method, not a sign that Theorem 1 fails. *With the loss $\exp(C(\log(3+\log\frac1\delta))^C)$ in place of a constant the inequality is proved in `NOTE-SMALL-LOSS-WHOLE-RANGE.md`: for $n=4,5,6$ and all $p<\frac{2(n+1)}{n-1}$, for $n\ge7$ in a part of this range [editor].* *Without loss it is proved, for every $n\ge4$, in a small part at the left end of this range in the continuation `NOTE-BEYOND-THE-ENERGY-EXPONENT.md`, by the same author [editor].*
* *The critical exponent.* Nothing is said about $p\ge\frac{2(n+1)}{n-1}$.
* *The size of the constant.* $C(n,p,L,A_0)$ is not explicit (Proposition 4.7 and Lemmas 3.6 and 7.5 are proved by compactness; for Proposition 4.7 this is not necessary, see Section 4 of `AUDIT-SECOND-PROOF-A.md` [editor, A 7]), and the proof gives no information about its growth as $p\to\frac{2(n-1)}{n-2}$. For $n=3$ it must tend to infinity as $p\to4$, because at $p=4$ a constant is false (Lai and Xu, arXiv:2612.26385v1, Theorem 1.1).
* *Other surfaces.* The exact quadratic identities (2.2) are used everywhere. Perturbations of the paraboloid and hyperbolic paraboloids are not treated.

**Dependence on other work.** The proof is self-contained apart from standard facts: Plancherel's theorem, the Hardy-Littlewood maximal theorem, Vitali's covering lemma, real interpolation, interior estimates for the heat equation, Duhamel's formula, the Cauchy-Binet formula, the sublevel estimate for polynomials, the equivalence of norms on polynomials of bounded degree, weak compactness in $L^2_{loc}$, the structure of functions of polynomial growth with spectrum in a linear subspace, and the inequalities of Jensen, Minkowski and Schur [editor, A 8]. It does not use `NOTE-DIMENSION-3.md`, `NOTE-ALL-DIMENSIONS.md`, the theorem of Lai and Xu, or any result with a loss [editor].

### What is due to others

* The restricted inequality with a sup-norm mass and an $L^2$ energy is the form used for $n=2$ by Guth, Maldague and Wang (arXiv:2009.07953v1, Theorem 1.2) and J. Du (arXiv:2612.14426v1, Theorem 1.2). Lemma 2.1 follows J. Du, loc. cit., Section 5. The idea to stop at each point at a scale at which the averages of the square function change
is also due to these papers (for the parabola, there at the critical exponent $p=6$). [editor, A 6]
* The monotonicity of averages of products under the heat flow (Lemmas 3.3, 4.1, 4.4): Bennett, Carbery and Tao (arXiv:math/0509262v1, Sections 3 and 4), Bennett, Carbery, Christ and Tao (arXiv:math/0505065v5), and before them Carlen, Lieb and Loss, as is said there. Condition (3.3) is the strict form of the finiteness criterion for localised Brascamp-Lieb
inequalities, Theorem 8.17 of arXiv:math/0505065v5 (Theorem 2.2 of Bennett, Carbery, Christ and Tao, arXiv:math/0505691v1); the proof of Lemma 3.6 uses the same linear algebra as Section 5 of arXiv:math/0505065v5 (Lemma 5.1, Proposition 5.2). [editor, A 9]
* The systems of rank $r$, the constants $M_r$ and the recursion, Lemma 3.1, the enriched waves of 3.5, the functional of Lemma 4.1, Lemmas 4.2 and 4.3 and the compactness argument in the proof of Proposition 4.7, the windows, the tree with five grids and its layers, Lemmas 5.2 to 5.4, the two truncations of 6.3 and the averages of 6.4 and 6.5 are adapted from Z. Wang, *Hexagon* 2612.09439v2, Sections 2 to 6, and from Kailong Yang, arXiv:2612.31158v1, Sections 5 and 6 (both for exponential sums on tori). [editor, A 4; the next two points give the places]
* From Yang: the systems of $r$ functions with $r$ approximate normals, the constants $M_r$ and the inequality $M_r\le C_\tau+\tau K+C_\tau M_{r+1}$ (Definitions 6.1 to 6.5, Proposition 6.7); the heat flow for the product, with a correction built from words in the labels (Section 6.2); the detection of a new frequency by compactness (Proposition 6.11); the convex function in the proof of Lemma 3.1 (Lemma 6.13); the layers of mass on a tree of cubes with five shifted grids (Lemma 6.15); the weighted square estimate (Lemmas 5.2 and 6.18); the averages along a line, the division of a window into slots and the change of variables which turn a pair of windows into a new normal (Section 6.7); the two truncations (Sections 6.6 and 6.8). [editor, A 4]
* From Wang, who carries this over to frequencies which satisfy the quadratic relation only up to an error: the error term $w$ and the separation $s$; the variable $v$, which controls the error, also under long translations (Section 3.1, (4.6) to (4.8)); the stopping at a time of the size $s^{-2}$ (Section 3.2); the form of the proof of the detection (Lemma 3.1); the separation and the error when the rank is raised (Section 5). [editor, A 4]
* The norm $\|\cdot\|_*$, the transfer to decoupling and the idea of two measures, mass and energy, on one tree are from an earlier text of this collection, the paper `papers/p344-lossless-subcritical-decoupling-paraboloid.pdf` (30 December 2026). Its Theorem B has the range $p<\frac{2n}{n-1}+\varepsilon_n$, $n\ge3$. [editor, A 10]

All sources of December 2026 are preprints without peer review.

### What is new here, as far as I know

(i) A second proof of Theorem 1 for $n\ge4$, by way of Theorem 2.4. The first proof is in `NOTE-ALL-DIMENSIONS.md` (30 December 2026); Theorem 2.7 there has the form of Theorem 2.4 here, for another class of systems. (ii) The normal form (S1)-(S3), in which a vector $\mathbf v$ spans the kernel of $B$ and is orthogonal to all labels, for all $n$ and $r$, and the proof that the recursion preserves it
exactly (Section 6.5). (iii) The detection of a prescribed wave (Lemmas 4.4, 4.5, Proposition 4.7), which allows one to charge the energy to the wave for which the charge is cheapest at the given point. (iv) The estimate for light waves in the form of Proposition 5.1: all $n$, all directions of a ball $\mathcal D$, gain $\beta^{q-1}\log^2(2/\beta)$. (v) At the top rank, the flow after the
stopping time with a choice of the charged wave that depends on the point (Lemmas 7.8, 7.9), and the count in Lemma 7.10. [editor, A 3 and A 5]

The following points are in earlier texts of this collection [editor, A 5]. From the paper on $n=3$, `papers/p344-lossless-decoupling-paraboloid-three-dimensions.pdf` (30 December 2026; it is the later version of `NOTE-DIMENSION-3.md`), are the hitting lemma (Lemma 4.2 there, Lemma 3.2 here), the classification of the caps by heavy slabs with blocks of scales (Section 10 there, 7.2 here), the heat flow that is stretched in one direction
(Proposition 7.1 there, 7.5 here), and a first form of (iv) (Lemma 6.1 there, for $n=3$, with the exponent $\frac{q-1}2$ in place of $q-1$). That paper also has an inequality at one point and one time (Lemma 8.1 there) and the remark that the labels lie in a plane and two of the three waves are tight (Definition 3.5 and Lemma 3.9 there).
Part I of `NOTE-ALL-DIMENSIONS.md` has special systems for all $n$ and all ranks in another normal form (2.3 and Section 3 there), an estimate for light waves for all $n$ with the gain $\beta^{q-1-\varepsilon'}$ (Proposition 7.1 there), and the classification with blocks (Section 8 there).

### Why no scale is lost

For the reader who looks for a hidden logarithm of $\rho$: scales are summed only

* in the integrals $\iint\Phi D^2dx\frac{dt}t$ of Section 4, which are bounded by $\int S_0^q$ or $\int S(t_*)^{q_1}$ (Lemma 3.1);
* in Proposition 5.1 and in 6.3, where the tree lemma (Lemma 5.2) makes the sums over all scales convergent by mass and energy;
* over at most $C\alpha^{\varepsilon_I}$ blocks of scales in Section 7, where the number of blocks is controlled by the mass, not by the number of scales, and is compensated by a power of the level $\alpha$;
* over the dyadic levels $\alpha$, where Theorem 7.1 gives the factor $\alpha^{-c_1}$.

The stopping time $T(x)$ in 7.3 depends on the point; the sum over its values is controlled by disjoint balls.

