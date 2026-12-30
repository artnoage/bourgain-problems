*Written on 29 and 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement, the open literature and the public repository as it was before the paper on this problem was added to it. It is a fourth independent proof of the theorem of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`, with the Lipschitz constant C|lambda|^(-8/3). This text was not audited. No human has checked it. sha256 of the original file: 6bb101cbeb5ab5e944f6bcdcf297e0678ce843a1216e51410fde2d4639056e7d; only names of files are changed here.*

# The integrated density of states of the Anderson–Bernoulli model at small disorder is Lipschitz

## 0. Result and plan

$\Delta u(n)=u(n+1)+u(n-1)$ on $\ell^2(\mathbb Z)$, $H_\lambda=\Delta+\lambda V$, $V=(v_n)$ i.i.d. with $\mathbb P(v_n=\pm1)=\frac12$, $\lambda\in\mathbb R$. The integrated density of states is $N_\lambda(E)=\mathbb E\langle\delta_0,1_{(-\infty,E]}(H_\lambda)\delta_0\rangle$; $dN_\lambda$ is a probability measure. (With a diagonal term in $\Delta$ the energy is only shifted.)

> **Theorem 1.** There are absolute constants $\lambda_0>0$ and $C$ such that for every real $\lambda$ with $0<|\lambda|\le\lambda_0$
> $$|N_\lambda(E)-N_\lambda(E')|\le C|\lambda|^{-8/3}\,|E-E'|\qquad\text{for all }E,E'\in\mathbb R .$$
> So $dN_\lambda$ is absolutely continuous with a density bounded by $C|\lambda|^{-8/3}$.

All energies (band edges included) and all $\lambda$ in the interval are covered; there is no exceptional set and no arithmetic condition. The proof also shows that for these $\lambda$ and every $|E|\le2+|\lambda|$ the stationary (Furstenberg) measure of the transfer matrices on the projective line is absolutely continuous with a density in $L^4$ (Theorem 2 and the remark after its proof in 6.1).

**Constants.** $\lambda_0$ is absolute but it is not computed. The exponent $8/3$ is not optimised.

**External input.** One deep theorem is used: the uniform spectral gap in $\ell^2$ of Breuillard (Theorem B in 3.2), for $2\times2$ matrices. It says that non-amenable subgroups of $GL_2(\mathbb C)$ are *uniformly* non-amenable, whatever their entries are. Everything else is proved below or is textbook material (van der Corput's lemma, Jensen's formula and Mahler's measure, resultants, the Azuma–Hoeffding inequality, Poisson summation, strong resolvent convergence).

**Plan of the proof.**

1. *(Sections 1, 2)* Let $\mu$ be the law of the transfer matrix in suitable coordinates, $T^*$ its action on measures of the projective line $\mathbb T$, and $\nu_q=(1-q)\sum_kq^kT^{*k}\rho_0$, $q<1$, the "killed" version of the stationary measure. Spectral averaging in a random box shows that the density of states is at most $C\lambda^{-2/3}\sup_q\|d\nu_q/d\theta\|_{L^2}^2$. So Theorem 1 follows from $\|d\nu_q/d\theta\|_{L^2}\le C\lambda^{-1}$, uniformly in $q$ and $E$ (Theorem 2).
2. *(Section 3)* By Theorem B a product of $n$ letters has no atom larger than $e^{-2c_2n}$ with an absolute $c_2>0$, for *all* parameters, also when the two transfer matrices satisfy relations. By elimination theory and Liouville's inequality this implies *visibility at a polynomial scale*: every ball of radius $e^{-2n^{12}}$ in the group has probability at most $e^{-c_2n}$. On the other hand a letter has norm at most $e^{C_1\lambda^{1/3}}$. For small $\lambda$ the entropy produced is therefore much larger than what is needed to fill a one-dimensional set.
3. *(Section 4)* At scales $\ge\exp(-\lambda^{-1/2000})$ the measure $\nu_q$ has density at most $\lambda^{-1}$.
4. *(Sections 5–8)* Induction over the scales $e^{-N}$. Suppose that $\nu_q$ is under control (in $L^4$) down to the scale $e^{-N}$. The entropy surplus $\ge\frac25c_2n$, $n=N^{1/16}$, of the first $n$ letters is invisible at first, but it cannot be hidden at all scales: following the path of a product through $I\approx\log N$ stages, there is a stage at which the product, given its position in a coarse cell of the group, is spread over many fine cells (Proposition 7.4). A further factor $H$ with $\|H\|^2\approx e^{0.96j}$ transports this "branching" to the frequency $e^N$ of $\nu_q$, and turns it into cancellation (Section 8). This gives $\|\Delta_N\nu_q\|_{L^2}\le e^{-N^{1/80}}$, which is summable. The $L^2$-bounds for the Littlewood–Paley pieces are turned into the $L^4$-control at the scale $e^{-N}$, needed for the next step, by a stopping-time argument (Proposition 6.1).
## 1. Conventions and elementary facts

**1.1 Constants.** $C\ge 1\ge c>0$ denote absolute constants which may change from line to line; numbered constants $C_1,c_2,\dots$ are fixed. "For $\lambda$ small" means: for $0<\lambda\le\lambda_0$, where $\lambda_0$ is an absolute constant; the number of such requirements is finite. Intervals of $\mathbb T$ may be closed or open. $\log$ is the natural logarithm. $|A|$ is Lebesgue measure.

**1.2 The projective line.** $\mathbb T=\mathbb R/\pi\mathbb Z$ with distance $|\cdot|\le\pi/2$, $B(x,r)=\{y:|y-x|\le r\}$, $B(A,r)=\{y:\mathrm{dist}(y,A)\le r\}$, $e_\theta=(\cos\theta,\sin\theta)$. For $g\in SL_2(\mathbb R)$, $g\theta\in\mathbb T$ is the direction of $ge_\theta$; $\|g\|$ is the operator norm, $\|g\|=\|g^{-1}\|\ge1$. Then
$$g'(\theta)=|ge_\theta|^{-2},\qquad |\sin(g\theta-g\varphi)|=\frac{|\sin(\theta-\varphi)|}{|ge_\theta||ge_\varphi|}. \tag{1.1}$$
$\beta(g)\in\mathbb T$ is the direction which $g$ contracts most, $|ge_{\beta(g)}|=\|g\|^{-1}$, and $\alpha(g)=g(\beta(g)+\pi/2)$ is the image of the direction which is expanded most (if $\|g\|=1$, take any measurable choice of $\beta(g)$ and define $\alpha(g)$ by this formula; then (1.1), (1.2), (1.4)–(1.6) and the first part of (1.3) remain true, while $\alpha(g^{-1})=\beta(g)$ is claimed and used only for $\|g\|>1$). With $\alpha=\alpha(g)$, $\beta=\beta(g)$,
$$|ge_\theta|^2=\|g\|^2\sin^2(\theta-\beta)+\|g\|^{-2}\cos^2(\theta-\beta),\qquad g\theta=\alpha-\arctan\big(\|g\|^{-2}\cot(\theta-\beta)\big), \tag{1.2}$$
$$|g\theta-\alpha(g)|\le \|g\|^{-2}/|\sin(\theta-\beta(g))|,\qquad \alpha(g^{-1})=\beta(g),\quad \beta(g^{-1})=\alpha(g). \tag{1.3}$$
(Second formula in (1.2): $g$ maps the oriented orthogonal frame $(e_{\beta+\pi/2},e_{\beta+\pi})$ to $(\|g\|e_\alpha,\|g\|^{-1}e_{\alpha+\pi/2})$ up to a common sign.)

*Products.* For $g,h\in SL_2(\mathbb R)$
$$|\sin(\alpha(gh)-\alpha(g))|\le\frac{\|h\|}{\|g\|\|gh\|},\qquad |\sin(\beta(gh)-\beta(h))|\le\frac{\|g\|}{\|h\|\|gh\|}, \tag{1.4}$$
$$\Big|\|gh\|^2-\|g\|^2\|h\|^2\sin^2(\beta(g)-\alpha(h))\Big|\le \frac{\|g\|^2}{\|h\|^2}+\frac{\|h\|^2}{\|g\|^2}+1. \tag{1.5}$$
Proof of (1.4): let $|e|=1$, $|ghe|=\|gh\|$, $y=he/|he|$. The component of $gy$ orthogonal to $e_{\alpha(g)}$ is at most $\|g\|^{-1}$, and $|gy|\ge\|gh\|/\|h\|$. The second inequality is the first one for $h^{-1}g^{-1}$. Proof of (1.5): $\|gh\|^2+\|gh\|^{-2}=\mathrm{tr}(g^Tg\,hh^T)$ equals $\|g\|^2\|h\|^2\sin^2+(\|g\|^2\|h\|^{-2}+\|g\|^{-2}\|h\|^2)\cos^2+\|g\|^{-2}\|h\|^{-2}\sin^2$ at the angle $\beta(g)-\alpha(h)$, by the spectral decompositions of $g^Tg$ and $hh^T$.

*Derivatives of $W^{-1}$.* By (1.2), (1.3)
$$(W^{-1})'(x)=|W^{-1}e_x|^{-2}=\big(\|W\|^{2}\sin^2(x-\alpha(W))+\|W\|^{-2}\cos^2(x-\alpha(W))\big)^{-1}. \tag{1.6}$$

**1.3 Fourier series.** For a finite measure (or integrable function) $\nu$ on $\mathbb T$ put $\hat\nu(k)=\int e^{2ik\theta}d\nu(\theta)$, $k\in\mathbb Z$; a density is $\frac1\pi\sum_k\hat\nu(k)e^{-2ik\theta}$ and $\|f\|_{L^2(\mathbb T)}^2=\frac1\pi\sum|\hat f(k)|^2$. $m=d\theta/\pi$ is the uniform law. On the circle $\zeta=e^{2i\theta}$ the map $\theta\mapsto g\theta$ becomes
$$e^{2ig\theta}=u\,\frac{\zeta-w}{1-\bar w\zeta},\qquad |u|=1,\quad |w|=\frac{\|g\|^2-1}{\|g\|^2+1}, \tag{1.7}$$
(for $g=\mathrm{diag}(\kappa^{-1/2},\kappa^{1/2})$ the map is $\tan\theta\mapsto\kappa\tan\theta$, that is $\zeta\mapsto(\zeta+\varrho)/(1+\varrho\zeta)$ with $\varrho=\frac{1-\kappa}{1+\kappa}$, $\kappa=\|g\|^{-2}$; rotations multiply $\zeta$ by constants). Since the right side is analytic in the unit disc, for $k\ge0$
$$\widehat{g_*m}(k)=\Big(u\frac{\zeta-w}{1-\bar w\zeta}\Big)^k\Big|_{\zeta=0},\qquad |\widehat{g_*m}(k)|=|w|^{|k|}\quad(k\in\mathbb Z). \tag{1.8}$$

## 2. The model, coordinates, and reduction to the killed walk

**2.1 Symmetries.** Replacing $V$ by $-V$ we may take $\lambda>0$. Conjugation by $u_n\mapsto(-1)^nu_n$ turns $H_\lambda$ into $-(\Delta-\lambda V)$, so the measure $dN_\lambda=\mathbb E\langle\delta_0,1_\cdot(H_\lambda)\delta_0\rangle$ is invariant under $E\mapsto-E$. The spectrum lies in $[-2-\lambda,2+\lambda]$. $dN_\lambda$ has no atoms: if $P=1_{\{E\}}(H_\lambda)$ and $\chi_L$ is the restriction to $\{1,\dots,L\}$, then $0\le\chi_LP\chi_L\le1$ has rank $\le2$ (a solution of $H_\lambda u=Eu$ is determined by two consecutive values), so $L\,dN_\lambda(\{E\})=\mathbb E\,\mathrm{tr}\,\chi_LP\chi_L\le2$ for every $L$. Hence it suffices to show $dN_\lambda(I)\le C(\lambda)|I|$ for short open intervals $I\subset[0,2+\lambda]$. From now on $0\le E\le2+\lambda$.

**2.2 Coordinates.** The transfer matrices are $(u_{n+1},u_n)^T=\mathsf g_{v_n}(u_n,u_{n-1})^T$, $\mathsf g_\pm=\begin{pmatrix}E\mp\lambda&-1\\1&0\end{pmatrix}$. Put
$$s=s_E=\max\Big(\sqrt{\tfrac{|2-E|}{2+E}},\ \lambda^{2/3}\Big)\in[\lambda^{2/3},1],\qquad \sigma=\lambda/s\in[\lambda,\lambda^{1/3}],\qquad S=S_E=\begin{pmatrix}s^{1/2}&0\\0&s^{-1/2}\end{pmatrix}\frac1{\sqrt2}\begin{pmatrix}1&1\\-1&1\end{pmatrix}\in SL_2(\mathbb R).$$
A direct computation gives for $a\in\mathbb R$: $S\begin{pmatrix}a&-1\\1&0\end{pmatrix}S^{-1}=\frac12\begin{pmatrix}a&-s(a+2)\\ s^{-1}(2-a)&a\end{pmatrix}$. So $g_\pm:=S\mathsf g_\pm S^{-1}$ satisfy
$$g_\pm=(1\mp\sigma n)g_0,\quad g_0=\frac12\begin{pmatrix}E&-s(E+2)\\ s^{-1}(2-E)&E\end{pmatrix},\quad n=\frac12\begin{pmatrix}s\\-1\end{pmatrix}(1\ \ s),\quad n^2=0,\ \|n\|=\tfrac{1+s^2}2\le1. \tag{2.1}$$
With $J=\mathrm{diag}(1,-1)$ (the isometry $\theta\mapsto-\theta$ of $\mathbb T$) we have
$$Jg_\pm J=g_\pm^{-1}. \tag{2.2}$$
Let $x_*\in\mathbb T$ be the direction of $(s,-1)$; $ne_{x_*}=0$, and with $e_x^\perp=(-\sin x,\cos x)$
$$\langle e_x^\perp,ne_x\rangle=-V(x),\qquad V(x)=\tfrac{1+s^2}2\sin^2(x-x_*). \tag{2.3}$$
If $s=\sqrt{(2-E)/(2+E)}$ (so $E\le2$), then $g_0=R_\kappa$ is the rotation by $\kappa=2\arctan s\in[s,2s]$, $E=2\cos\kappa$. In all other cases ($E>2$, or $E\le 2$ and $s=\lambda^{2/3}$) we have $s\le\lambda^{1/2}$ and, because $|2-E|\le(2+E)s^2$ always, $\|g_0^{\pm1}-1\|\le Cs$. Therefore, with an absolute constant $C_1$,
$$\|g_\pm\|=\|g_\pm^{-1}\|\le e^{\epsilon},\qquad \epsilon:=C_1\lambda^{1/3},\qquad\qquad \|S\|=\|S^{-1}\|=s^{-1/2}\le\lambda^{-1/3}. \tag{2.4}$$
We take $\lambda$ so small that $\epsilon\le1/100$.

**2.3 The walk.** $\mu=\frac12(\delta_{g_+}+\delta_{g_-})$; $g_1,g_2,\dots$ are i.i.d. with law $\mu$, $\mathcal F_m=\sigma(g_1,\dots,g_m)$, $W_m=g_1g_2\cdots g_m$, $W_0=1$. For a probability $\rho$ on $\mathbb T$ let $T^*\rho=\mathbb E\,(g_1)_*\rho$, so $T^{*m}\rho=\mathbb E(W_m)_*\rho$. *Killed measures:* fix $A\in SL_2(\mathbb R)$ with $\|A\|\le2$, put $\rho_0=A_*m$ (its density is between $\frac1{4\pi}$ and $\frac4\pi$) and for $0<q<1$
$$\nu_q=(1-q)\sum_{k\ge0}q^kT^{*k}\rho_0,\qquad \nu_q=qT^*\nu_q+(1-q)\rho_0. \tag{2.5}$$
If $\tau\in\{0,1,\dots,\infty\}$ is a stopping time for $(\mathcal F_m)$ and $\varphi$ is bounded and measurable, then
$$\int\varphi\,d\nu_q=\mathbb E\Big[1_{\tau<\infty}q^\tau\!\int\!\varphi(W_\tau\theta)\,d\nu_q(\theta)\Big]+\mathbb E\sum_{0\le k<\tau}(1-q)q^k\!\int\!\varphi(W_k\theta)\,d\rho_0(\theta). \tag{2.6}$$
Indeed $q^m\int\varphi(W_m\theta)d\nu_q+\sum_{k<m}(1-q)q^k\int\varphi(W_k\theta)d\rho_0$ is a bounded martingale by (2.5); stop it at $\tau\wedge m$ and let $m\to\infty$ ($q<1$).

**2.4 Main estimate.**

> **Theorem 2.** There are absolute constants $\lambda_0>0$ and $C$ such that for $0<\lambda\le\lambda_0$, $0\le E\le2+\lambda$, every $A$ with $\|A\|\le2$ and every $q\in(0,1)$ the measure $\nu_q$ has a density in $L^2(\mathbb T)$ with $\|d\nu_q/d\theta\|_{L^2}\le C\lambda^{-1}$.

The constant does not depend on $q$, $E$, $A$, $\lambda$. The theorem is proved in Sections 3–8.

**2.5 Theorem 2 implies Theorem 1.** Fix $E_0\in[0,2+\lambda]$. The map $E\mapsto S_E$ is continuous, so there is an open interval $I_0\ni E_0$ with $\|S_ES_{E_0}^{-1}\|\le2$ for $E\in I_0\cap[0,2+\lambda]$. Let $\mathsf r_0=(S_{E_0}^{-1})_*m$ (a law on $\mathbb T$ which does not depend on $E$), and let $I\subset I_0\cap[0,2+\lambda]$ be an open interval.

*Box operators.* Let $M_1,M_2$ be independent with $\mathbb P(M_i=k)=(1-q)q^k$, $k\ge0$, let $\varphi_1$ have law $\mathsf r_0$ and $\varphi_2$ have law $J'_*\mathsf r_0$, where $J'=\begin{pmatrix}0&1\\1&0\end{pmatrix}$, all independent and independent of $V$. Let $H_\Lambda$ be the operator on $\ell^2(\{-M_1,\dots,M_2\})$ given by $(H_\Lambda u)_j=u_{j+1}+u_{j-1}+\lambda v_ju_j$ with $u_{M_2+1}:=\cot(\varphi_2)u_{M_2}$, $u_{-M_1-1}:=\tan(\varphi_1)u_{-M_1}$ (almost surely these numbers are finite). It is a real symmetric Jacobi matrix. If $q\to1$ then $M_1,M_2\to\infty$ in probability, and for boxes growing to $\mathbb Z$ we have $H_\Lambda u=H_\lambda u$ eventually for each finitely supported $u$; hence $H_\Lambda\to H_\lambda$ in the strong resolvent sense and the measures $D_q(\cdot)=\mathbb E\langle\delta_0,1_{\cdot}(H_\Lambda)\delta_0\rangle$ converge weakly to $dN_\lambda=\mathbb E\langle\delta_0,1_\cdot(H_\lambda)\delta_0\rangle$. So $dN_\lambda(I)\le\liminf_{q\to1}D_q(I)$.

*Spectral averaging.* For real $E$ let $Y_-\in\mathbb T$ be the direction of $(u_0,u_{-1})$ for the solution on the left which satisfies the left boundary condition, and $Y_+$ the direction of $(u_1,u_0)$ for the solution on the right with the right boundary condition:
$$Y_-=\mathsf g_{v_{-1}}\cdots\mathsf g_{v_{-M_1}}\varphi_1,\qquad Y_+=\mathsf g_{v_1}^{-1}\cdots\mathsf g_{v_{M_2}}^{-1}\varphi_2 .$$
Put $r_-(E)=u_{-1}/u_0=\tan Y_-$, $r_+(E)=u_1/u_0=\cot Y_+$, $F(E)=E-\lambda v_0-r_+(E)-r_-(E)$. These are rational functions of $E$. $E$ is an eigenvalue of $H_\Lambda$ with an eigenvector $u$, $u_0\neq0$, iff $r_\pm(E)$ are finite and $F(E)=0$. Moreover, wherever $r_+$ is finite, $-r_+'(E)=\sum_{j=1}^{M_2}|u_j/u_0|^2$: normalise $u_0=1$, let dots denote $\partial_E$, differentiate the equation at the sites $1\le j\le M_2$, multiply by $u_j$ and subtract $\dot u_j$ times the equation; with $w_j=\dot u_{j+1}u_j-u_{j+1}\dot u_j$ one gets $w_j-w_{j-1}=u_j^2$, where $w_{M_2}=0$ by the boundary condition and $w_0=\dot u_1=r_+'$. The same holds for $r_-$. Hence $F'\ge1$ off the poles and $F'(E)=\|u\|^2/|u_0|^2$ at an eigenvalue, so that
$$\langle\delta_0,1_I(H_\Lambda)\delta_0\rangle=\sum_{E\in I,\,F(E)=0}\frac1{F'(E)}\le\liminf_{\varepsilon\to0}\frac1{2\varepsilon}\int_I1_{|F(E)|<\varepsilon}\,dE .$$
By Fatou $D_q(I)\le\liminf_{\varepsilon\to0}\frac1{2\varepsilon}\int_I\mathbb P(|F(E)|<\varepsilon)dE$. For fixed $E$ the variables $Y_-,Y_+,v_0$ are independent. The law of $Y_-$ is $\mathsf n_{q,E}=(1-q)\sum_kq^k\mathsf m^{*k}*\mathsf r_0$, $\mathsf m=\frac12(\delta_{\mathsf g_+}+\delta_{\mathsf g_-})$. Since $\mathsf g_\pm^{-1}=J'\mathsf g_\pm J'$ and $J'\theta=\frac\pi2-\theta$, the variable $\frac\pi2-Y_+$ has the same law $\mathsf n_{q,E}$; so $r_+=\tan(\frac\pi2-Y_+)$ and $r_-=\tan Y_-$ are independent with the same law. If $\mathsf n_{q,E}$ has the density $f$, the density of its image under $\tan$ is $\rho(\tan\theta)=f(\theta)\cos^2\theta$ and $\|\rho\|_{L^2(\mathbb R)}^2=\int f^2\cos^2\theta\,d\theta\le\|f\|_2^2$. Therefore $\mathbb P(|F(E)|<\varepsilon)\le2\varepsilon\sup_x(\rho*\rho)(x)\le2\varepsilon\|f\|_2^2$, and
$$D_q(I)\le|I|\,\sup_{E\in I}\|d\mathsf n_{q,E}/d\theta\|_{L^2}^2 .$$
Finally $\mathsf n_{q,E}=(S_E^{-1})_*\nu_q$ with $\rho_0=(S_ES_{E_0}^{-1})_*m$, i.e. $A=S_ES_{E_0}^{-1}$, $\|A\|\le2$; a change of coordinates by $S_E^{-1}$ changes $\|\cdot\|_{L^2}^2$ by at most the factor $\|S_E\|^2\le\lambda^{-2/3}$. So Theorem 2 gives $dN_\lambda(I)\le C\lambda^{-2-2/3}|I|$ for every open interval $I\subset I_0\cap[0,2+\lambda]$. By compactness this holds for all short open intervals $I\subset[0,2+\lambda]$, and by 2.1 $N_\lambda$ is Lipschitz on $\mathbb R$ with constant $C\lambda^{-8/3}$. $\square$
## 3. Uniform non-amenability, norm growth, visibility

**3.1 An elementary lemma.** Let $\pi$ be a unitary representation of a group containing $g_+,g_-$, and $P=\frac12(\pi(g_+)+\pi(g_-))$. Put $u=g_+g_-^{-1}$, $v=g_+^{-1}g_-$, $v'=g_+^{-1}vg_+$.

> **Lemma 3.1.** If $0<\kappa\le1$ and $\max(\|\pi(v)f-f\|,\|\pi(v')f-f\|)\ge\kappa\|f\|$ for all $f$, then $\|P^2\|^2\le1-\kappa^2/16$.

*Proof.* Since $\pi(g_-)=\pi(g_+)\pi(v)$, the parallelogram law gives $\|Pf\|^2=\|f\|^2-\frac14\|\pi(v)f-f\|^2$. Let $\|f\|=1$, $\omega=\|\pi(v)f-f\|$. If $\omega\ge\kappa/2$, then $\|P^2f\|^2\le\|Pf\|^2\le1-\kappa^2/16$. If $\omega<\kappa/2$, then $\kappa\le\|\pi(v')f-f\|=\|\pi(v)\pi(g_+)f-\pi(g_+)f\|$. The vector $h=Pf$ satisfies $\|h-\pi(g_+)f\|\le\omega/2$, so $\|\pi(v)h-h\|\ge\kappa-\omega\ge\kappa/2$ and $\|P^2f\|^2=\|h\|^2-\frac14\|\pi(v)h-h\|^2\le1-\kappa^2/16$. $\square$

In the coordinates of the transfer matrices
$$\mathsf g_+\mathsf g_-^{-1}=\begin{pmatrix}1&-2\lambda\\0&1\end{pmatrix},\qquad \mathsf g_+^{-1}\mathsf g_-=\begin{pmatrix}1&0\\-2\lambda&1\end{pmatrix},\qquad g_+vg_+^{-1}=u^{-1}. \tag{3.1}$$
These identities hold for all complex $(\lambda,E)$.

**3.2 The input from the theory of linear groups.**

> **Theorem B** (E. Breuillard, *Heights on $SL_2$ and free subgroups*, Corollary 1.5 "Strong uniform spectral gap in $\ell^2$"). For every $d\ge2$ there is $\varepsilon=\varepsilon(d)>0$ with the following property. If $F$ is a finite subset of $GL_d(\mathbb C)$ containing the identity and generating a non-amenable subgroup, if $\Gamma$ is a countable subgroup of $GL_d(\mathbb C)$ containing $F$ and $f\in\ell^2(\Gamma)$, then there is $\gamma\in F$ such that $\sum_{x\in\Gamma}|f(\gamma^{-1}x)-f(x)|^2\ge\varepsilon\sum_{x\in\Gamma}|f(x)|^2$.

The essential point is that $\varepsilon$ does not depend on $F$. For $d=2$ the cited paper contains a complete proof (via the height gap theorem and the uniform Tits alternative).

> **Lemma 3.2.** There is an absolute constant $c_2\in(0,\frac1{100}]$ such that for all $(\lambda_*,E_*)\in\mathbb C^2$ with $\lambda_*\ne0$ and all $n\ge2$: the law $\mathsf m_*^{*n}$ of a product of $n$ independent matrices $\mathsf g_\pm(\lambda_*,E_*)=\begin{pmatrix}E_*\mp\lambda_*&-1\\1&0\end{pmatrix}$ (each sign with probability $\frac12$) satisfies $\sup_g\mathsf m_*^{*n}(\{g\})\le e^{-2c_2n}$.

*Proof.* Let $\Gamma=\langle\mathsf g_+,\mathsf g_-\rangle\subset SL_2(\mathbb C)$ and let $\pi$ be the left regular representation on $\ell^2(\Gamma)$. By (3.1) $\langle v,v'\rangle=g_+^{-1}\langle u^{-1},v\rangle g_+$, and $u,v$ are non-trivial upper and lower unipotent matrices, so the Zariski closure of $\langle u,v\rangle$ contains the upper and the lower unipotent group and is $SL_2(\mathbb C)$. A virtually solvable group has a Zariski closure whose identity component is solvable; so $\langle v,v'\rangle$ is not virtually solvable, and by the Tits alternative it is not amenable. Theorem B with $F=\{1,v,v'\}$, $d=2$, gives the hypothesis of Lemma 3.1 with $\kappa=\min(1,\sqrt{\varepsilon(2)})$. Hence $\|\pi(\mathsf m_*)^n\|\le(1-\kappa^2/16)^{\lfloor n/2\rfloor/2}\le(1-\kappa^2/16)^{n/6}$ for $n\ge2$, and $\mathsf m_*^{*n}(\{g\})=\langle\pi(\mathsf m_*)^n\delta_1,\delta_g\rangle$. $\square$

**3.3 Norm growth.**

> **Lemma 3.3.** With $c_3=1/40000$, for $0<\lambda\le1$, $0\le E\le2+\lambda$, all $m\ge0$ and $h\in SL_2(\mathbb R)$
> $$\mathbb E\int_{\mathbb T}|W_m^{-1}e_\theta|^{-1}d\theta\le2\pi e^{-c_3\lambda^2m},\qquad \mathbb E\|W_m^{-1}h\|^{-1}\le2\|h\|e^{-c_3\lambda^2m},\qquad \mathbb P(\|W_m\|^2\le e^x)\le2e^{x/2-c_3\lambda^2m}\quad(x\in\mathbb R).$$

*Proof.* Let $\pi(g)f(\theta)=|g^{-1}e_\theta|^{-1}f(g^{-1}\theta)$, a unitary representation of $SL_2(\mathbb R)$ on $L^2(\mathbb T)$ by (1.1), and $P=\mathbb E\pi(g_1)$. Then $\mathbb E\int|W_m^{-1}e_\theta|^{-1}d\theta=\langle P^m1,1\rangle\le\pi\|P^m\|$. The hypothesis of Lemma 3.1 holds with $\kappa=\lambda/24$: writing $\tilde f=\pi(g_+)f$ and using (3.1), we have to show $\max(\|\pi(v)\tilde f-\tilde f\|,\|\pi(u^{-1})\tilde f-\tilde f\|)\ge\frac\lambda{24}\|\tilde f\|$, and since $\pi(S)$ is unitary we may do so in the coordinates (3.1). Let $\|\tilde f\|=1$, let $\omega$ be the maximum and $m_f=|\tilde f|^2d\theta$, a probability measure. As $|\pi(g)\tilde f|^2d\theta=g_*m_f$, we get $|m_f(g^{-1}B)-m_f(B)|\le2\omega$ for $g\in\{v,u^{-1}\}$ and all Borel $B$. The matrix $u^{-1}$ acts on $\cot\theta$ as the translation by $2\lambda$. Let $j=\lceil2/\lambda\rceil\le3/\lambda$. The three sets $\{|\cot\theta+2\lambda ij|\le1\}$, $i=-1,0,1$, are disjoint, so $3m_f(|\cot\theta|\le1)-4\omega j\le1$ and $m_f(|\cot\theta|\le1)\le\frac13+\frac{4\omega}\lambda$. In the same way, since $v$ acts on $\tan\theta$ as the translation by $-2\lambda$, $m_f(|\tan\theta|\le1)\le\frac13+\frac{4\omega}\lambda$. The two sets cover $\mathbb T$, so $\frac{8\omega}\lambda\ge\frac13$. Lemma 3.1 gives $\|P^2\|\le1-\lambda^2/18432$, hence $\|P^m\|\le2e^{-c_3\lambda^2m}$. This is the first inequality. For the second one substitute $\theta=h\varphi$: $\int|W^{-1}he_\varphi|^{-1}d\varphi=\int|h^{-1}e_\theta|^{-1}|W^{-1}e_\theta|^{-1}d\theta\le\|h\|\int|W^{-1}e_\theta|^{-1}d\theta$ (here $|he_\varphi|=|h^{-1}e_\theta|^{-1}$), while the left side is at least $\pi\|W^{-1}h\|^{-1}$. The third one is the second one with $h=1$ and Chebyshev's inequality. $\square$

In particular every stopping time of the form $\inf\{m:\|W_m\|^2\ge e^x\}$ is almost surely finite.

**3.4 The stationary measure.**

> **Lemma 3.4.** (i) There is exactly one probability measure $\nu_1$ with $T^*\nu_1=\nu_1$; it has no atoms, and $\nu_q\to\nu_1$ weakly as $q\to1$. (ii) Almost surely $\|W_m\|\to\infty$ and $\alpha(W_m)$ converges to a random point $\alpha_\infty$ with law $\nu_1$. (iii) If $\tau$ is a stopping time, then on $\{\tau<\infty\}$ we have $\alpha_\infty=W_\tau\alpha'_\infty$, where $\alpha'_\infty$ is independent of $\mathcal F_\tau$ and has law $\nu_1$.

*Proof.* $T^*\nu_q-\nu_q=(1-q)(T^*\nu_q-\rho_0)\to0$, so every weak limit point of $\nu_q$, $q\to1$, is stationary. Let $\nu$ be stationary. If $\nu$ had atoms, let $M$ be the finite set of atoms of maximal mass $a$. For $x\in M$, $a=\frac12\nu(\{g_+^{-1}x\})+\frac12\nu(\{g_-^{-1}x\})$ forces $g_\pm^{-1}x\in M$; so $M$ is a finite set invariant under $\langle g_+,g_-\rangle$. A non-trivial unipotent element has only one finite orbit on $\mathbb T$, its fixed point; by (3.1) the fixed points of $u$ and $v$ are different. Contradiction. By Lemma 3.3 and Borel–Cantelli $\|W_m\|\to\infty$ a.s. For $\varphi\in C(\mathbb T)$, $\int\varphi(W_m\theta)d\nu(\theta)$ is a bounded martingale; so a.s. $(W_m)_*\nu$ converges weakly to a random measure. By (1.3), $\nu\{\theta:|W_m\theta-\alpha(W_m)|>\varepsilon\}\le\nu\{|\sin(\theta-\beta(W_m))|<\|W_m\|^{-2}/\varepsilon\}\to0$, because $\sup_y\nu(B(y,r))\to0$ as $r\to0$. So the limit is $\delta_{\alpha_\infty}$ with $\alpha_\infty=\lim\alpha(W_m)$, and $\nu=\mathbb E(W_m)_*\nu=\mathbb E\delta_{\alpha_\infty}$. Since $\alpha_\infty$ does not depend on $\nu$, uniqueness follows, and with it $\nu_q\to\nu_1$. For fixed $\tau=m$, $(W_{m+k})_*\nu=(W_m)_*(g_{m+1}\cdots g_{m+k})_*\nu\to\delta_{W_m\alpha_\infty'}$ where $\alpha_\infty'$ is the variable $\alpha_\infty$ of the shifted sequence; the general case follows by summation over $\{\tau=m\}$. $\square$

**3.5 Visibility at a polynomial scale.**

> **Lemma 3.5.** There is an absolute constant $C_2$ such that for $0<\lambda\le\frac12$, $0\le E\le2+\lambda$, $n\ge C_2\log(2/\lambda)$ and every real $2\times2$ matrix $g$
> $$\mathbb P(\|W_n-g\|\le e^{-2n^{12}})\le e^{-c_2n}.$$

*Proof.* Since $W_n=S\mathsf W_nS^{-1}$, $\mathsf W_n=\mathsf g_{v_1}\cdots\mathsf g_{v_n}$ and $\|S\|\|S^{-1}\|e^{-2n^{12}}\le\lambda^{-2/3}e^{-2n^{12}}\le r:=e^{-n^{12}}$, it suffices to bound $\mathbb P(\|\mathsf W_n-g\|\le r)$. Below $n\ge n_0$, $n_0$ a large absolute constant; this is ensured by the choice of $C_2$. For $w\in\{\pm\}^n$ let $\mathsf M_w(x,y)$ be the product $\prod_i\begin{pmatrix}y\mp x&-1\\1&0\end{pmatrix}$ with the signs $w_i$. Let $B$ be the set of $w$ with $\|\mathsf M_w(\lambda,E)-g\|\le r$ and suppose $|B|\ge1$; fix $w_0\in B$. We shall show:

(*) *there is $(\lambda_*,E_*)\in\mathbb C^2$ with $\lambda_*\ne0$ and $\mathsf M_w(\lambda_*,E_*)=\mathsf M_{w_0}(\lambda_*,E_*)$ for all $w\in B$.*

By Lemma 3.2 this gives $2^{-n}|B|\le\mathsf m_*^{*n}(\{\mathsf M_{w_0}(\lambda_*,E_*)\})\le e^{-2c_2n}$, which is the claim.

*Preparation.* For a polynomial $f$ with integer coefficients let $L(f)$ be the sum of the absolute values of the coefficients and $M(f)$ its Mahler measure. For $f\in\mathbb Z[x,y]\setminus\{0\}$: $1\le M(f)\le L(f)$, $M(fh)=M(f)M(h)$, and $L(f)\le2^{\deg_xf+\deg_yf}M(f)$ (all standard: Jensen's formula in each variable). Let $\mathcal F\subset\mathbb Z[x,y]$ be the set of the non-zero entries of $\mathsf M_w-\mathsf M_{w_0}$, $w\in B$. If $\mathcal F=\emptyset$, (*) holds with $(\lambda,E)$. Each $f\in\mathcal F$ has total degree $\le n$, $L(f)\le2\cdot4^n\le8^n$, and $|f(\lambda,E)|\le2r$. Let $h\in\mathbb Z[x,y]$ be the greatest common divisor of $\mathcal F$, $f=hk_f$ with $k_f\in\mathbb Z[x,y]$ (Gauss' lemma; $h$ is taken primitive, so the $k_f$ have no common factor of positive degree). By the properties of $M$, $L(h),L(k_f)\le4^nM(f)\le32^n$. Put $r_1=\sqrt{2r}$. As $|h(\lambda,E)k_f(\lambda,E)|\le2r$, either $|h(\lambda,E)|\le r_1$ or $|k_f(\lambda,E)|\le r_1$ for all $f\in\mathcal F$.

*Case 1: $|h(\lambda,E)|\le r_1<1$.* Then $h$ is not constant. Let $d\in[1,n]$ be its total degree and $h_d$ its homogeneous part of degree $d$. The polynomial $h_d(1,y)\neq0$ has degree $\le d$, so $h_d(1,b)\ne0$ for some $b\in\{0,\dots,d\}$. The polynomial $p(t)=h(\lambda+t,E+bt)$ has degree $d$ and the leading coefficient $h_d(1,b)\in\mathbb Z\setminus\{0\}$; so the product of the absolute values of its zeros is $\le|p(0)|\le r_1$, and some zero satisfies $|t_0|\le r_1^{1/n}\le2e^{-n^{11}/2}<\lambda$ (as $n\ge C_2\log(2/\lambda)$). The point $(\lambda_*,E_*)=(\lambda+t_0,E+bt_0)$ is a zero of $h$, hence of all $f\in\mathcal F$, and $\lambda_*\neq0$. This is (*).

*Case 2: $|k_f(\lambda,E)|\le r_1$ for all $f\in\mathcal F$.* No $k_f$ is constant. Choose $f_1,\dots,f_M\in\mathcal F$, $M\le\frac{(n+1)(n+2)}2\le3n^2$, such that $k_i:=k_{f_i}$ span the $\mathbb Q$-space generated by all $k_f$; then $k_1,\dots,k_M$ have no common factor of positive degree. $k_1$ has at most $n$ irreducible factors $p_j$ of positive degree. For each $j$, $\sum_{i=1}^Ma^ik_i$ modulo $p_j$ is a polynomial in $a$ of degree $\le M$, not identically zero, over the integral domain $\mathbb Q[x,y]/(p_j)$, so it vanishes for at most $M$ integers $a$. Hence there is $a\in\{0,\dots,nM\}$ such that $K=\sum_ia^ik_i$ is coprime to $k_1$. We have $K\ne0$, $\deg K\le n$, $L(K)\le M(nM)^M32^n\le e^{n^3}$ and $|K(\lambda,E)|\le e^{n^3}r_1<1$; so $K$ is not constant.

*Resultants.* For the coprime non-constant polynomials $k_1,K$ there are $R\in\mathbb Z[x]\setminus\{0\}$ and $A,B\in\mathbb Z[x,y]$ with $R=Ak_1+BK$, all of total degree $\le4n^2$, with $L(R),L(A),L(B)\le(2n)!\,(e^{n^3})^{2n}\le e^{3n^4}$: if $k_1$ or $K$ does not depend on $y$, take it as $R$; otherwise $R$ is the resultant with respect to $y$, which is $\neq0$ because $k_1,K$ are coprime in $\mathbb Q(x)[y]$. Since $0\le\lambda\le1$, $0\le E\le3$, $|R(\lambda)|\le2e^{3n^4}3^{4n^2}e^{n^3}r_1\le e^{-n^{12}/3}<1$. So $R$ is not constant, its leading coefficient is a non-zero integer, its degree is $\le4n^2$, and it has a zero $\lambda_*$ with $|\lambda-\lambda_*|\le e^{-n^{12}/(12n^2)}=e^{-n^{10}/12}<\lambda$. In particular $\lambda_*\ne0$. In the same way (exchanging $x$ and $y$) there is $R'\in\mathbb Z[y]$ with the same bounds and a zero $E_*$ of $R'$ with $|E-E_*|\le e^{-n^{10}/12}$.

*Liouville's inequality.* $\lambda_*,E_*$ are algebraic numbers of degrees $d_1,d_2\le4n^2$ whose minimal polynomials over $\mathbb Z$ have Mahler measure $\le e^{3n^4}$. Let $D=[\mathbb Q(\lambda_*,E_*):\mathbb Q]\le16n^4$. If $k\in\mathbb Z[x,y]$ has total degree $\le n$ and $k(\lambda_*,E_*)\neq0$, then
$$|k(\lambda_*,E_*)|\ge L(k)^{-D}(e^{3n^4})^{-nD/d_1}(e^{3n^4})^{-nD/d_2}.$$
(Let $a_1,a_2$ be the leading coefficients of the minimal polynomials. The number $a_1^{nD/d_1}a_2^{nD/d_2}\prod_\iota k(\iota\lambda_*,\iota E_*)$, the product being over the $D$ embeddings of $\mathbb Q(\lambda_*,E_*)$, is a non-zero rational integer; estimate all factors except the one of the identity by $L(k)\max(1,|\iota\lambda_*|)^n\max(1,|\iota E_*|)^n$.) For $k=k_i$ the right side is at least $e^{-200n^9}$ for $n\ge n_0$. On the other hand $|k_i(\lambda_*,E_*)|\le|k_i(\lambda,E)|+n4^{n}L(k_i)\cdot2e^{-n^{10}/12}\le r_1+e^{Cn-n^{10}/12}<e^{-200n^9}$ for $n\ge n_0$. Hence $k_i(\lambda_*,E_*)=0$ for $i=1,\dots,M$, so $k_f(\lambda_*,E_*)=0$ and $f(\lambda_*,E_*)=0$ for all $f\in\mathcal F$. This is (*). $\square$
## 4. Regularity at the initial scales

Put $c_5=\frac1{2000}$ and $N_0=\lfloor\lambda^{-c_5}\rfloor$.

> **Proposition 4.1.** For $\lambda$ small, every $q\in(0,1]$ and every interval $J\subset\mathbb T$ with $|J|\ge e^{-N_0}$: $\nu_q(J)\le\lambda^{-1}|J|$.

By Lemma 3.4 it suffices to treat $q<1$ (weak convergence; enlarge $J$ slightly: the proof gives the constant $\frac12\lambda^{-1}$ for $|J|\le \pi/2$).

**4.1 An empty window of frequencies.** Put $p=\lfloor\sigma^{-0.54}\rfloor$, $\varrho=\sigma^{0.01}$, $K=\lfloor\sigma^{-0.05}\rfloor$, $\varepsilon_w=\exp(-\sigma^{-0.003})$.

> **Lemma 4.2.** For $\lambda$ small, $q\in(0,1)$ and all integers $k$ with $\sigma^{-0.8}\le|k|\le\sigma^{-0.9}$: $|\hat\nu_q(k)|\le\varepsilon_w$.

> **Lemma 4.3.** For every $c_7>0$ the following holds if $\lambda$ is small. Let $U\in SL_2(\mathbb R)$, $\|U\|\le2$, $y\in\mathbb T$, let $n_1,\dots,n_p$ be real matrices with $\|n_i\|\le2$, $\varsigma_1,\dots,\varsigma_p$ independent random signs, and let $X$ be the direction of $U\prod_{i=1}^p(1+\varsigma_i\sigma n_i)e_y$. Suppose $V_i:=|\langle e_y^\perp,n_ie_y\rangle|\ge c_7\varrho^2$ for at least $p/4$ indices $i$. Then $|\mathbb Ee^{2ikX}|\le\exp(-\sigma^{-0.09})$ for all integers $k$ with $\frac12\sigma^{-0.8}\le|k|\le2\sigma^{-0.9}$.

*Proof.* For functions $f=\sum_{A\subset\{1..p\}}f_A\varsigma_A$ of the signs, $\varsigma_A=\prod_{i\in A}\varsigma_i$, let $|||f|||=\sum_A|f_A|$; this norm is submultiplicative. Identify $\mathbb R^2$ with $\mathbb C$ by $z(a,b)=a+ib$. Then
$$z\Big(U\prod_i(1+\varsigma_i\sigma n_i)e_y\Big)=z(Ue_y)(1+Q),\qquad Q=\sum_{A\ne\emptyset}q_A\varsigma_A,\quad |q_A|\le\frac{\|U\|(2\sigma)^{|A|}}{|Ue_y|}\le4(2\sigma)^{|A|}.$$
Let $Q_1=\sum_iq_{\{i\}}\varsigma_i$. Since $\sigma p\le\sigma^{0.46}$ is small, $|||Q|||\le4(e^{2\sigma p}-1)\le16\sigma p\le\frac14$, $|||Q-Q_1|||\le16(\sigma p)^2$ and $|||\log(1+Q)-Q|||\le|||Q|||^2$. Now $X=\arg z(Ue_y)+\mathrm{Im}\log(1+Q)$ modulo $\pi$, so
$$2kX=\mathrm{const}+\sum_ic_i\varsigma_i+\Theta,\qquad c_i=2k\,\mathrm{Im}\,q_{\{i\}},\qquad|||\Theta|||\le2|k|\cdot272(\sigma p)^2\le1088\,\sigma^{0.02}\le1 .$$
Because $\mathrm{Im}(z(b)/z(a))=\det(a,b)/|a|^2$ and $\det(Ue_y,Un_ie_y)=\det(e_y,n_ie_y)=\langle e_y^\perp,n_ie_y\rangle$, we have $\frac14\sigma V_i\le|\mathrm{Im}\,q_{\{i\}}|\le4\sigma V_i$. Hence $|c_i|\le32\sigma^{0.1}\le1$ for all $i$, and $|c_i|\ge\frac{c_7}4\sigma^{0.22}$ for $i$ in a set $\mathcal G$ with $|\mathcal G|\ge p/4$. Write $e^{i\Theta}=\sum_Ab_A\varsigma_A$ with $\sum|b_A|\le e$. Then
$$|\mathbb Ee^{2ikX}|\le\sum_A|b_A|\Big|\mathbb E\,\varsigma_Ae^{i\sum c_i\varsigma_i}\Big|=\sum_A|b_A|\prod_{i\in A}|\sin c_i|\prod_{i\notin A}|\cos c_i| .$$
If $|A\cap\mathcal G|\ge p/8$, the product is $\le(32\sigma^{0.1})^{p/8}\le e^{-p/8}$. Otherwise $|\mathcal G\setminus A|\ge p/8$ and the product is $\le\exp(-\frac14\cdot\frac p8\cdot\frac{c_7^2}{16}\sigma^{0.44})\le\exp(-c\,c_7^2\sigma^{-0.1})$. $\square$

*Proof of Lemma 4.2.* It suffices to treat $k>0$. With $\varsigma_i=\mp1$ when $g_i=g_\pm$,
$$W_j=M_jg_0^j,\qquad M_j=\prod_{i=1}^j(1+\varsigma_i\sigma n_i),\qquad n_i=g_0^{i-1}ng_0^{-(i-1)}. \tag{4.1}$$
By (2.3) and $\det(e_y,n_ie_y)=\det(g_0^{-(i-1)}e_y,ng_0^{-(i-1)}e_y)$
$$|\langle e_y^\perp,n_ie_y\rangle|=|g_0^{-(i-1)}e_y|^2\,V(g_0^{-(i-1)}y),\qquad \tfrac2{\pi^2}|x-x_*|^2\le V(x)\le|x-x_*|^2. \tag{4.2}$$
Let $c_6>0$ be a small absolute constant, fixed below.

*Case I: $s\ge c_6\sigma^{0.55}$.* If $g_0$ were not a rotation, then $s\le\lambda^{1/2}$, $\sigma=\lambda/s\ge\lambda^{1/2}$ and $c_6\sigma^{0.55}\ge c_6\lambda^{0.275}>s$. So $g_0=R_\kappa$ with $s\le\kappa=2\arctan s\le\pi/2$. Let $x\in\mathbb T$ and $y=g_0^px$. Then $W_px$ is the direction of $M_pe_y$, $\|n_i\|\le1$ and $V_i=V(y-(i-1)\kappa)$. Put $d=\frac{c_6}{100}\varrho$ and $j_0=\lceil3d/\kappa\rceil$. Then $3d\le j_0\kappa\le3d+\frac\pi2\le\pi-3d$, so for no $i$ both $y-(i-1)\kappa$ and $y-(i+j_0-1)\kappa$ lie in $B(x_*,d)$. Moreover $j_0\le1+\frac{3d}{c_6\sigma^{0.55}}=1+\frac3{100}\sigma^{-0.54}\le p/8$. Dividing $\{1,\dots,p\}$ into blocks of length $2j_0$ we see that at least $\frac12(p-2j_0)\ge p/4$ indices satisfy $|y-(i-1)\kappa-x_*|>d$, i.e. $V_i\ge\frac2{\pi^2}d^2$. Lemma 4.3 ($U=1$) gives $|\mathbb Ee^{2ikW_px}|\le\exp(-\sigma^{-0.09})$ for all $x$. By (2.6) with $\tau=p$
$$|\hat\nu_q(k)|\le\exp(-\sigma^{-0.09})+\sup_{j<p}|\mathbb E\widehat{(W_jA)_*m}(k)| .$$
For $j<p$, $\|W_jA\|\le2(1+\sigma)^p\le4$, so by (1.8) the last term is $\le(15/17)^k\le e^{-k/10}$. This proves the claim in case I.

*Case II: $s<c_6\sigma^{0.55}$.* Then $ps\le c_6\varrho$ and $\|g_0^{\pm1}-1\|\le Cs$, so $\|g_0^j-1\|\le C|j|s$ and $|g_0^jy-y|\le C_9|j|s$ for $|j|s\le1$. Let $i_0=\lceil8\varrho/s\rceil$, so $8\varrho\le i_0s\le9\varrho$ and
$$\sigma^2i_0\le9\varrho\lambda^2/s^3\le9\varrho \tag{4.3}$$
since $s\ge\lambda^{2/3}$. For $|j|\le i_0+p$ we have $\|g_0^{j}\|\le1.1$ and $\|n_j\|\le2$.

(a) *For $j\le i_0+p$: $\mathbb P(\|W_j\|>2)\le\exp(-\sigma^{-0.004})$.* Let $|e|=1$ and $v_j=M_j^Te$; then $v_j=(1+\varsigma_j\sigma n_j^T)v_{j-1}$, $|v_j|^2=|v_{j-1}|^2(1+2\varsigma_j\sigma a+\sigma^2b)$ with $\mathcal F_{j-1}$-measurable $|a|\le2$, $|b|\le4$. For $h\ge1$, $\mathbb E[(1+2\varsigma_j\sigma a+\sigma^2b)^h|\mathcal F_{j-1}]\le e^{4h\sigma^2}\cosh(2h\sigma a)\le e^{12h^2\sigma^2}$. So $\mathbb E|v_j|^{2h}\le e^{12h^2\sigma^2j}\le e^{120h^2\varrho}$ by (4.3) (note $\sigma^2p\le\varrho$). With $h=\varrho^{-1/2}=\sigma^{-0.005}$, $\mathbb P(|v_j|^2>\frac32)\le e^{120}(3/2)^{-h}$. Using $e=(1,0),(0,1)$ we get $\|M_j\|\le\sqrt3$, $\|W_j\|\le1.1\sqrt3<2$ outside an event of probability $\le2e^{120}(3/2)^{-h}$.

(b) *If $|y-x_*|\le2\varrho$, then $\mathbb P(|W_{i_0}y-x_*|\le2\varrho)\le\exp(-\sigma^{-0.02})$.* $W_{i_0}y$ has the law of $y_{i_0}$, where $y_0=y$, $y_j=g_jy_{j-1}$. For $|x-x_*|\le50\varrho$ the rotation $g_0$ displaces $x$ by an amount in $[s,3s]$: indeed $x_*=\frac\pi2+\arctan s$, and since $|2-E|\le(2+E)s^2$, $g_0-1=s\begin{pmatrix}0&-2\\ \vartheta&0\end{pmatrix}+O(s^2)$ with $|\vartheta|\le3$; the displacement of $x$ is $\langle e_x^\perp,(g_0-1)e_x\rangle+O(s^2)=2s\sin^2x+\vartheta s\cos^2x+O(s^2)$. The matrix $1+\varsigma\sigma n$ displaces $x$ by $\arctan\frac{-\varsigma\sigma V(x)}{1+\varsigma\sigma\langle e_x,ne_x\rangle}=-\varsigma\sigma V(x)+O(\sigma^2V(x))$. So, with $x_j=g_0y_{j-1}$, on lifts to $\mathbb R$ near $x_*$: $y_j-y_{j-1}=d_j-\varsigma_j\sigma V(x_j)+r_j$, where $d_j\in[s,3s]$, $|r_j|\le C\sigma^2V(x_j)$ as long as $|y_{j-1}-x_*|\le40\varrho$. Let $\theta$ be the first $j$ with $|y_j-x_*|>40\varrho$. For $l\le\theta$, $V(x_l)\le(41\varrho)^2$; so $\sum_{l\le i_0\wedge\theta}|r_l|\le Ci_0\sigma^2\varrho^2\le C\varrho^3\le\varrho/2$, and by the Azuma–Hoeffding inequality and (4.3) the martingale $\sum_{l\le j\wedge\theta}\varsigma_l\sigma V(x_l)$ stays below $\varrho/2$ in absolute value for all $j\le i_0$, except with probability $\le2\exp(-c\varrho^2/(i_0\sigma^2\varrho^4))\le2\exp(-c\varrho^{-3})=2\exp(-c\sigma^{-0.03})$. Outside this event, for $j\le i_0\wedge\theta$, $sj-\varrho\le y_j-y_0\le3sj+\varrho$, so $y_j-x_*\in[-3\varrho,30\varrho]$; hence $\theta>i_0$ and $y_{i_0}-x_*\ge-2\varrho+8\varrho-\varrho=5\varrho$.

(c) *A partition of unity.* Let $F(x)=c_K\cos^{2K}x$ with $\int_{\mathbb T}F=1$, $c_K\le CK^{1/2}$. Since $\cos^{2K}x\le e^{-Kx^2}$ on $[-\frac\pi2,\frac\pi2]$ and $K\varrho^2\ge\frac12\sigma^{-0.03}$, $\int_{|x|\ge\varrho/4}F\le\exp(-\sigma^{-0.02})$. Put $\chi_2=1_{B(x_*,\varrho)}*F$, $\chi_1=1-\chi_2$. These are trigonometric polynomials $\sum_{|l|\le K}a_le^{2ilx}$ with $|a_l|\le1$, $0\le\chi_i\le1$, $\chi_1\le\exp(-\sigma^{-0.02})$ on $B(x_*,\frac34\varrho)$ and $\chi_2\le\exp(-\sigma^{-0.02})$ outside $B(x_*,\frac54\varrho)$.

(d) *Conclusion.* We estimate $\int e^{2ikx}\chi_1d\nu_q$ by (2.6) with $\tau=p$, and $\int e^{2ikx}\chi_2d\nu_q$ by (2.6) with $\tau=i_0+p$. The killed terms are $\le\sup_{j<i_0+p}\sum_l|a_l||\mathbb E\widehat{(W_jA)_*m}(k+l)|\le(2K+1)(\mathbb P(\|W_j\|>2)+(15/17)^{k-K})\le CK\exp(-\sigma^{-0.004})$ by (a) and (1.8).

First main term: fix $x$, $y=g_0^px$, so $W_px=M_py$, and $|M_py-y|\le10\sigma p\le\varrho/8$ for all signs. If $|y-x_*|\le\varrho/2$, then $\chi_1(W_px)\le\exp(-\sigma^{-0.02})$. If $|y-x_*|>\varrho/2$, then $|g_0^{-(i-1)}y-y|\le C_9ps\le C_9c_6\varrho\le\varrho/4$ for $i\le p$ by the choice of $c_6$; so by (4.2) $V_i\ge c\varrho^2$ for all $i\le p$, and Lemma 4.3 for the frequencies $k+l$, $|l|\le K$, gives $|\mathbb Ee^{2ikW_px}\chi_1(W_px)|\le(2K+1)\exp(-\sigma^{-0.09})$.

Second main term: write $W_{i_0+p}=UW'$, $U=W_{i_0}$, $W'=g_{i_0+1}\cdots g_{i_0+p}$; fix $x$ and $y=g_0^px$, so $W'x=M'y$ with $M'$ distributed as $M_p$. The event $\|U\|>2$ is covered by (a). Let $\|U\|\le2$. If $|y-x_*|\le2\varrho$, then by (b) $|Uy-x_*|>2\varrho$ outside an event of probability $\le\exp(-\sigma^{-0.02})$, and then $|UM'y-Uy|\le4\cdot10\sigma p\le\varrho/2$, so $\chi_2(UW'x)\le\exp(-\sigma^{-0.02})$. If $|y-x_*|>2\varrho$, then again $V_i\ge c\varrho^2$ for all $i\le p$, and Lemma 4.3 with this $U$ (conditionally on $U$) gives the bound $(2K+1)\exp(-\sigma^{-0.09})$.

Altogether $|\hat\nu_q(k)|\le CK\exp(-\sigma^{-0.004})\le\varepsilon_w$ for $\lambda$ small. $\square$

**4.2 The low-frequency part is almost invariant.** Let $k_1=\lfloor\sigma^{-0.85}\rfloor$, and let $\rho_*(\theta)=\frac1\pi\sum_{|k|\le k_1}\hat\nu_q(k)e^{-2ik\theta}$; $\|\rho_*\|_\infty\le k_1$ and $\int\rho_*=1$. We identify measures with densities where convenient.

> **Lemma 4.4.** $\rho_*=qT^*\rho_*+(1-q)\rho_0+\mathbf e$ with $\int\mathbf e=0$ and $\|\mathbf e\|_\infty\le\varepsilon_w^{1/2}$.

*Proof.* For $g=g_\pm$ and $k\ge1$ expand $e^{2ikg\theta}=\sum_{l\ge0}c_{kl}(g)e^{2il\theta}$ by (1.7), where $|w|\le\frac12(e^{2\epsilon}-1)\le2\epsilon\le\frac1{50}$. Obviously $|c_{kl}|\le1$. On $|\zeta|=2$ the modulus of (1.7) is at most $\frac{2+|w|}{1-2|w|}\le2e^{5|w|}$, on $|\zeta|=\frac12$ it is at most $\frac{1/2+|w|}{1-|w|/2}\le\frac12e^{3|w|}$. Cauchy's estimates give $|c_{kl}(g)|\le2^{-|k-l|}e^{10\epsilon k}\le2^{-|k-l|+0.15k}$. By (2.5), for $1\le k\le k_1$, $\hat{\mathbf e}(k)=q\,\mathbb E\sum_{l>k_1}c_{kl}(g_1)\hat\nu_q(l)$; the terms with $l\le\sigma^{-0.9}$ are at most $\varepsilon_w$ each by Lemma 4.2, the others are exponentially small in $l$ (as $\sigma^{-0.9}\ge4k_1$): $|\hat{\mathbf e}(k)|\le\sigma^{-0.9}\varepsilon_w+2^{-k_1}$. For $k>k_1$, $\hat{\mathbf e}(k)=-q\,\mathbb E\sum_{0\le l\le k_1}c_{kl}(g_1)\hat\nu_q(l)-(1-q)\hat\rho_0(k)$, where $|\hat\rho_0(k)|\le(3/5)^k$ by (1.8). If $k\le2k_1$, the terms with $l\ge\sigma^{-0.8}$ are at most $\varepsilon_w$ each, and the terms with $l<\sigma^{-0.8}\le k_1/4$ are $\le2^{-0.6k}$; if $k>2k_1$, all terms are $\le2^{-k/2+0.15k}$. Summation over $k$ gives $\|\mathbf e\|_\infty\le\frac2\pi\sum_{k\ge1}|\hat{\mathbf e}(k)|\le C(\sigma^{-1.8}\varepsilon_w+2^{-k_1/4})\le\varepsilon_w^{1/2}$. Finally $\hat{\mathbf e}(0)=1-q-(1-q)=0$. $\square$

**4.3 Proof of Proposition 4.1.** For $h\in SL_2(\mathbb R)$ put $D(h)=\int\cos^2(h^{-1}\theta)\,(d\nu_q(\theta)-\rho_*(\theta)d\theta)$ and $\mathrm{err}(h)=\int\cos^2(h^{-1}\theta)\mathbf e(\theta)d\theta$. From (2.5) and Lemma 4.4, $D(h)=q\,\mathbb ED(g_1^{-1}h)-\mathrm{err}(h)$. Hence $q^mD(W_m^{-1}h)-\sum_{i<m}q^i\mathrm{err}(W_i^{-1}h)$ is a martingale, and as $D$ is bounded and $q<1$, for each stopping time $\tau$
$$D(h)=\mathbb E\big[1_{\tau<\infty}q^\tau D(W_\tau^{-1}h)\big]-\mathbb E\sum_{i<\tau}q^i\,\mathrm{err}(W_i^{-1}h). \tag{4.4}$$
(The sum converges absolutely, see (ii).) Let $\Lambda_1=\sigma^{-0.8}$ and $\tau=\inf\{m\ge0:\|W_m^{-1}h\|^2\le\Lambda_1\}$.

(i) *If $\|h'\|^2\le\Lambda_1$, then $|D(h')|\le\exp(-\frac12\sigma^{-0.05})$.* We have $\cos^2\phi=\frac12+\frac12\mathrm{Re}\,e^{2i\phi}$ and, by (1.7), $e^{2ih'^{-1}\theta}=u\big(-w+(1-|w|^2)\sum_{l\ge1}\bar w^{l-1}e^{2il\theta}\big)$. Only the frequencies $l>k_1$ contribute to $D(h')$, so $|D(h')|\le\frac12(1-|w|^2)\sum_{l>k_1}|w|^{l-1}\le|w|^{k_1}$, and $1-|w|=\frac2{\|h'\|^2+1}\ge\Lambda_1^{-1}$.

(ii) *$|\mathrm{err}(h')|\le C\varepsilon_w^{1/2}\|h'\|^{-1}$ for all $h'$.* For $\|h'\|=1$ this is Lemma 4.4. Let $\|h'\|>1$. As $\int\mathbf e=0$, we may subtract a constant from $\cos^2$. By (1.2) $h'^{-1}\theta=\beta(h')-\arctan(\|h'\|^{-2}\cot(\theta-\alpha(h')))$, so $|\cos^2(h'^{-1}\theta)-\cos^2\beta(h')|\le\min(1,\|h'\|^{-2}|\cot(\theta-\alpha(h'))|)$, whose integral is $\le C\|h'\|^{-2}(1+\log\|h'\|)$.

By Lemma 3.3, $\mathbb E\sum_i\|W_i^{-1}h\|^{-1}\le C\lambda^{-2}\|h\|$. So (4.4) gives
$$|D(h)|\le\exp(-\tfrac12\sigma^{-0.05})+C\lambda^{-2}\varepsilon_w^{1/2}\|h\|. \tag{4.5}$$
Let $J$ be an interval with centre $x_0$, $e^{-N_0}\le|J|\le\pi/2$, $a=\cot(|J|/2)\ge1$, and $h=R_{x_0}\mathrm{diag}(a^{1/2},a^{-1/2})$. Then $J=h[-\frac\pi4,\frac\pi4]$, so $1_J\le2\cos^2(h^{-1}\theta)$, and $\int\cos^2(h^{-1}\theta)d\theta=\int\frac{\cos^2\varphi\,d\varphi}{a\cos^2\varphi+a^{-1}\sin^2\varphi}\le\frac\pi a\le\pi|J|$. Hence
$$\nu_q(J)\le2\pi k_1|J|+2|D(h)|\le2\pi\sigma^{-0.85}|J|+2\exp(-\tfrac12\sigma^{-0.05})+C\lambda^{-2}\exp(-\tfrac12\sigma^{-0.003})|J|^{-1/2}.$$
Since $\lambda\le\sigma\le\lambda^{1/3}$, $\sigma^{-0.05}\ge\lambda^{-1/60}$, $\sigma^{-0.003}\ge\lambda^{-2c_5}\ge N_0^2$ and $|J|\ge e^{-N_0}$, the last two terms are at most $|J|$ and $\nu_q(J)\le(2\pi\lambda^{-0.85}+1)|J|\le\frac12\lambda^{-1}|J|$ for $\lambda$ small. If $|J|>\pi/2$, then $\nu_q(J)\le1\le\frac12\lambda^{-1}|J|$. $\square$

*Remark.* The only property of the initial scale used later is: $\nu_q$ has density at most $\lambda^{-1}$ at all scales $\ge e^{-N_0}$ with $N_0$ equal to a (small) power of $1/\lambda$.
## 5. First consequences: directions of products, uniform large deviations

> **Lemma 5.1** (direction $\alpha$, no loss from the choice of the time). For $\lambda$ small, every Borel set $A\subset\mathbb T$ and $x\ge0$
> $$\mathbb P\big(\exists m\ge0:\ \|W_m\|^2\ge e^x,\ \alpha(W_m)\in A\big)\le2\,\nu_1\big(B(A,8\lambda^{-1}e^{-x})\big).$$

*Proof.* Let $\tau$ be the first such $m$. By Lemma 3.4, on $\{\tau<\infty\}$ $\alpha_\infty=W_\tau\alpha_\infty'$ with $\alpha'_\infty\sim\nu_1$ independent of $\mathcal F_\tau$. Let $t_0=\lambda/(2\pi)$. The set $\{\theta:|\sin(\theta-\beta(W_\tau))|<t_0\}$ is contained in an interval of length $\pi t_0=\lambda/2$, so by Proposition 4.1 (applicable since $\lambda/2\ge e^{-N_0}$ for $\lambda$ small) its $\nu_1$-measure is at most $\frac12$. If $\alpha_\infty'$ is not in this set, (1.3) gives $|\alpha_\infty-\alpha(W_\tau)|\le e^{-x}/t_0\le8\lambda^{-1}e^{-x}$. Hence $\nu_1(B(A,8\lambda^{-1}e^{-x}))=\mathbb P(\alpha_\infty\in B(A,8\lambda^{-1}e^{-x}))\ge\frac12\mathbb P(\tau<\infty)$. $\square$

> **Lemma 5.2** (direction $\beta$). For fixed $m$, on the event $\|W_m\|>1$ the pair $(\|W_m\|,\beta(W_m))$ has the law of $(\|W_m\|,-\alpha(W_m))$. Consequently, for $\lambda$ small, every stopping time $\tau$, integer $m'\ge0$, Borel set $A$ and $x\ge0$
> $$\mathbb P\big(\tau\le m',\ \|W_\tau\|^2\ge e^x,\ \beta(W_\tau)\in A\big)\le2(m'+1)\,\nu_1\big(B(-A,8\lambda^{-1}e^{-x})\big).$$

*Proof.* $\beta(W_m)=\alpha(W_m^{-1})$ and by (2.2) $W_m^{-1}=J(g_mg_{m-1}\cdots g_1)J$, where $g_m\cdots g_1$ has the law of $W_m$; also $\alpha(JgJ)=-\alpha(g)$. If $x>0$, sum Lemma 5.1 over $m\le m'$. If $x=0$, the right side of the inequality is at least $2$ for $A\ne\emptyset$, because $8\lambda^{-1}>\pi$. $\square$

> **Lemma 5.3** (uniform large deviations). For $\lambda$ small there is $\kappa'\in(0,\frac1{100})$ such that for all $x\in\mathbb T$ and $m\ge0$: $\mathbb E|W_m^{-1}e_x|^{-2\kappa'}\le3e^{-\lambda^{16}m}$. In particular $\mathbb P\big((W_m^{-1})'(x)\ge\frac1{16}\big)\le4e^{-\lambda^{16}m}$.

*Proof.* Let $b=\lceil\lambda^{-5}\rceil$, $y=c_3\lambda^2b\ge c_3\lambda^{-3}$. We claim $\mathbb E\log|W_b^{-1}e_x|\ge1$ for all $x$. Always $|\log|W_b^{-1}e_x||\le\epsilon b\le b$. By Lemma 3.3 $\mathbb P(\|W_b\|^2<e^y)\le2e^{-y/2}$. Let $\Omega_1=\{\|W_b\|^2\ge e^y\}$ and $Z=|\sin(x-\alpha(W_b))|$. By (1.6) $|W_b^{-1}e_x|\ge\|W_b\|Z$. For $r\geq e^{-N_0/2}$ Lemma 5.1 and Proposition 4.1 give $\mathbb P(\Omega_1,Z\le r)\le2\nu_1(B(x,\frac\pi2r+8\lambda^{-1}e^{-y}))\le C\lambda^{-1}(r+\lambda^{-1}e^{-y})\le C\lambda^{-1}(r+e^{-N_0})$. Hence $\mathbb E[1_{\Omega_1}1_{Z\ge e^{-N_0/2}}\log\frac1Z]\le\int_0^{N_0/2}\min(1,C\lambda^{-1}(e^{-z}+e^{-N_0}))dz\le C\log\frac1\lambda$, and $\mathbb P(\Omega_1,Z<e^{-N_0/2})\le C\lambda^{-1}e^{-N_0/2}$. So
$$\mathbb E\log|W_b^{-1}e_x|\ge\tfrac y2\big(1-2e^{-y/2}-C\lambda^{-1}e^{-N_0/2}\big)-C\log\tfrac1\lambda-b\big(2e^{-y/2}+C\lambda^{-1}e^{-N_0/2}\big)\ge1$$
for $\lambda$ small. Put $\kappa'=1/(6b^2)$. With $z=2\kappa'\log|W_b^{-1}e_x|$, $|z|\le2\kappa'b\le1$ and $e^{-z}\le1-z+z^2$, so $\mathbb E|W_b^{-1}e_x|^{-2\kappa'}\le1-2\kappa'+4\kappa'^2b^2\le1-\kappa'\le e^{-\kappa'}$. For $m=jb+i$, $0\le i<b$, write $W_{jb}=B_1\cdots B_j$ with i.i.d. blocks; $|W_{jb}^{-1}e_x|=\prod_{l\le j}|B_l^{-1}e_{x_{l-1}}|$, $x_0=x$, $x_l=B_l^{-1}x_{l-1}$. Conditioning successively, $\mathbb E|W_{jb}^{-1}e_x|^{-2\kappa'}\le e^{-\kappa'j}$; the remaining $i$ letters cost at most the factor $e^{2\kappa'\epsilon b}\le\frac54$, and $j\ge\frac mb-1$. Since $\kappa'/b=1/(6b^3)\ge\lambda^{16}$, the first claim follows; the second one is Chebyshev's inequality ($16^{\kappa'}\cdot3\le4$). $\square$

## 6. The induction over scales

**6.1 Littlewood–Paley pieces.** Let $\phi:[0,\infty)\to[0,1]$ be a fixed $C^\infty$ function, $\phi=1$ on $[0,1]$, $\phi=0$ on $[e,\infty)$. For a finite measure $\nu$ and an integer $k\ge0$ let
$$P_k\nu(x)=\frac1\pi\sum_j\phi(|j|e^{-k})\hat\nu(j)e^{-2ijx},\qquad\Delta_k\nu=P_k\nu-P_{k-1}\nu=\Psi_k*\nu .$$
The frequencies of $\Delta_k$ satisfy $e^{k-1}\le|j|\le e^{k+1}$. By Poisson's summation formula the kernels of $P_k$, $\Delta_k$ and $e^{-k}\frac d{dx}\Delta_k$ are bounded by $C_K e^k(1+e^k|x|)^{-K}$ for every $K$. For $M\ge0$ let $\nu^{(M)}(x)=e^M\nu(B(x,e^{-M}))$ be the density at scale $e^{-M}$. Since $e^k(1+e^k|x|)^{-4}\le C\sum_{l=0}^ke^{-3l}\,e^{k-l}1_{|x|\le e^{l-k}}+Ce^{-3k}$,
$$\int e^k(1+e^k|x-y|)^{-4}d\nu(y)\le C\sum_{l=0}^ke^{-3l}\nu^{(k-l)}(x)+Ce^{-3k}\nu(\mathbb T). \tag{6.1}$$

Put $\omega(k)=k^{1/80}$. For $N\ge N_0$ consider the statements

* $\mathbf H(N)$: $\|\Delta_k\nu_q\|_{L^2}\le e^{-\omega(k)}$ for all $q\in(0,1)$ and all integers $k$, $N_0\le k<N$.
* $\mathbf R(N)$: $\int_{\mathbb T}(\nu_q^{(M)})^4d\theta\le(C_*/\lambda)^4$ for all $q\in(0,1]$ and all integers $0\le M\le N$.

> **Proposition 6.1.** There is an absolute constant $C_*$ such that for $\lambda$ small and all $N\ge N_0$: $\mathbf H(N)\Rightarrow\mathbf R(N)$.

> **Proposition 6.2.** For $\lambda$ small and all $N\ge N_0$: $\mathbf R(N)\Rightarrow\|\Delta_N\nu_q\|_{L^2}\le e^{-\omega(N)}$ for all $q\in(0,1)$.

*Proof of Theorem 2.* $\mathbf H(N_0)$ is empty. By the two propositions $\mathbf H(N)\Rightarrow\mathbf H(N+1)$ for all $N\ge N_0$, so $\mathbf H(N)$ holds for all $N$. By Proposition 4.1 and the kernel bound $\|P_{N_0}\nu_q\|_\infty\le C\lambda^{-1}$. Hence $\|P_N\nu_q\|_{L^2}\le C\lambda^{-1}+\sum_{k>N_0}e^{-\omega(k)}\le C\lambda^{-1}$ for all $N$, and $\nu_q$ has a density with $\|\cdot\|_{L^2}\le C\lambda^{-1}$. $\square$

(*Remark.* $\mathbf R(N)$ holds for all $N$, so by Fatou's lemma the densities of $\nu_q$, $q<1$, and of $\nu_1$ are even in $L^4$ with norm at most $C_*\lambda^{-1}$. This is not needed for Theorem 1.)

It remains to prove the two propositions. We shall use freely that polynomials in $N$ and $1/\lambda$ are harmless: since $N\ge N_0\ge\frac12\lambda^{-c_5}$, for every $C$ and every $c>0$ we have for $\lambda$ small
$$(N/\lambda)^{C}\le e^{cN^{c}}\qquad\text{for all }N\ge N_0. \tag{6.2}$$

**6.2 Proof of Proposition 6.1.** Assume $\mathbf H(N)$. Fix $q\in(0,1)$ and put $\bar\nu=\nu_1+\nu_q$. By weak convergence $\|\Delta_k\nu_1\|_2\le e^{-\omega(k)}$, so $\|\Delta_k\bar\nu\|_2\le2e^{-\omega(k)}$ for $N_0\le k<N$. It suffices to prove the bound for $M\le N-1$, with $C_*$ replaced by $C_*/3$, because $\nu^{(N)}\le e\,\nu^{(N-1)}$; and for $q<1$, because $\nu_q^{(M)}\to\nu_1^{(M)}$ pointwise as $q\to1$ ($\nu_1$ has no atoms).

*Maximal functions.* Let $\mathcal M_k(x)=\sup_y|\Delta_k\bar\nu(y)|(1+e^k|x-y|)^{-2}$. Then
$$\|\mathcal M_k\|_2\le C\|\Delta_k\bar\nu\|_2. \tag{6.3}$$
Indeed let $f=\Delta_k\bar\nu$, $r=e^{-k}$; $\|f'\|_2\le2e^{k+1}\|f\|_2$. For an interval $I'$ of length $r$, $\sup_{I'}|f|^2\le\frac2r\int_{I'}|f|^2+2r\int_{I'}|f'|^2$. Cover $\mathbb T$ by the intervals $x+[ir,(i+1)r]$, $|i|\le Ce^k$; then $\mathcal M_k(x)^2\le C\sum_i(1+|i|)^{-4}\int_{x+[ir,(i+1)r]}(\frac1r|f|^2+r|f'|^2)$, and integration over $x$ gives (6.3).

Let $F_k(x)=c(\sin(m_kx)/\sin x)^4$, $m_k=\lfloor e^k/2\rfloor+1$, $\int F_k=1$ (Jackson's kernel). Its frequencies satisfy $|j|\le2(m_k-1)\le e^k$, $F_k\ge ce^k$ on $B(0,e^{-k})$ and $F_k(x)\le Ce^k(1+e^k|x|)^{-4}$. So for $N_0\le k\le N-1$
$$\bar\nu^{(k)}(x)\le CF_k*\bar\nu(x)=C\,F_k*P_k\bar\nu(x)\le C\Big(\lambda^{-1}+\sum_{N_0<l\le k}\mathcal M_l(x)\Big), \tag{6.4}$$
because $\|P_{N_0}\bar\nu\|_\infty\le C\lambda^{-1}$ and $|F_k*\Delta_l\bar\nu(x)|\le\mathcal M_l(x)\int F_k(y)(1+e^l|y|)^2dy\le C\mathcal M_l(x)$ for $l\le k$. For $k\le N_0$, $\bar\nu^{(k)}\le C\lambda^{-1}$ by Proposition 4.1. Moreover, by the Cauchy–Schwarz inequality $\bar\nu(B(x,e^{-k}))\le Ce^{-k}F_k*P_k\bar\nu(x)\le Ce^{-k}\|F_k\|_2\|P_k\bar\nu\|_2\le Ce^{-k/2}\lambda^{-1}$ for $N_0\le k\le N-1$ (by $\mathbf H(N)$ and the bound for $P_{N_0}\bar\nu$); together with Proposition 4.1 for the larger scales this gives
$$\nu_1(B(x,r))\le C\lambda^{-1}r^{1/2}\qquad(e^{-(N-1)}\le r\le1). \tag{6.5}$$

*Stopping scales.* Fix $M$ with $N_0<M\le N-1$ and let $k(x)=\min\{l\in(N_0,M]:\mathcal M_l(x)>\lambda^{-1}l^{-2}\}$ ($=\infty$ if there is no such $l$). By (6.4)
$$\bar\nu^{(k)}(x)\le C\lambda^{-1}\qquad\text{for all integers }0\le k<\min(k(x),M+1). \tag{6.6}$$
For each integer $k\ge0$ let $\mathcal D_k$ be a partition of $\mathbb T$ into equal half-open intervals of length in $[\frac12e^{-k},e^{-k}]$; $x_J$ is the centre of $J$. Let $\mathbf B_k=\sup_{q\in(0,1)}e^{3k}\sum_{J\in\mathcal D_k}\nu_q(J)^4$. Then $\int(\nu_q^{(k)})^4\le C\mathbf B_k$. We show by induction on $M$ that $\mathbf B_M\le C\lambda^{-4}$ for $0\le M\le N-1$; for $M\le N_0$ this is Proposition 4.1. Let $N_0<M\le N-1$ and suppose it is known for smaller values.

The $J\in\mathcal D_M$ with $k(x_J)=\infty$ satisfy $\nu_q(J)\le C\lambda^{-1}e^{-M}$ and contribute at most $C\lambda^{-4}$ to $e^{3M}\sum_J\nu_q(J)^4$. For $k\in(N_0,M]$ let $\mathcal I_k$ be the set of all $I\in\mathcal D_k$ which contain a centre $x_J$, $J\in\mathcal D_M$, with $k(x_J)=k$. On such an $I$ we have $\mathcal M_k\ge\frac14\lambda^{-1}k^{-2}$, so by (6.3)
$$\sum_{I\in\mathcal I_k}|I|\le16\lambda^2k^4\|\mathcal M_k\|_2^2\le C\lambda^2k^4e^{-2\omega(k)}. \tag{6.7}$$

> **Lemma 6.3.** For $N_0<k\le M$, $I\in\mathcal I_k$ and $\mathcal J=\{J\in\mathcal D_M:x_J\in I,\ k(x_J)=k\}$: $e^{3M}\sum_{J\in\mathcal J}\nu_q(J)^4\le\lambda^{-30}k\,(1+\max_{M'<M}\mathbf B_{M'})\,|I|.$

Given the lemma, (6.7) yields $\mathbf B_M\le C\lambda^{-4}+(1+\max_{M'<M}\mathbf B_{M'})\sum_{k>N_0}C\lambda^{-28}k^5e^{-2\omega(k)}$. By (6.2) the last sum is $\le\frac12$ for $\lambda$ small; so the bound $\mathbf B_{M'}\le2C\lambda^{-4}+1$ for $M'<M$ implies the same bound for $M$. This proves Proposition 6.1.

*Proof of Lemma 6.3.* Let $J\in\mathcal J$. By (6.6), $\bar\nu(B(x_J,r))\le C\lambda^{-1}r$ for $e^{-k+1}\le r\le1$. If $M<k+4$, then $\nu_q(J)\le\bar\nu(B(x_J,e^{-k+1}))\le C\lambda^{-1}e^{-M}$ and $\#\mathcal J\le C$, and the claim is clear. Let $M\ge k+4$. For $J\in\mathcal J$ let
$$T_J=\inf\{m\ge0:|W_m^{-1}J|\ge e^k|J|\}.$$
Then $T_J\ge1$, and if $T_J=m<\infty$, then $e^k|J|\le|W_m^{-1}J|\le2e^k|J|\le2e^{-4}$. By (2.6) with $\varphi=1_J$, $\nu_q(J)\le a_J+b_J$,
$$a_J=\mathbb E[1_{T_J<\infty}\,\nu_q(W_{T_J}^{-1}J)],\qquad b_J=\mathbb E\sum_{m<T_J}(1-q)q^m\rho_0(W_m^{-1}J).$$

*The killed part $b_J$.* We claim: if $|W^{-1}J|<e^k|J|$, then $|W^{-1}J|\le Ce^k|J|\,|W^{-1}B(x_J,e^{-k})|$. There is $x\in J$ with $(W^{-1})'(x)=|W^{-1}J|/|J|<e^k$; let $r=\frac12e^{-k}$, so $B(x,r)\subset B(x_J,e^{-k})$, and let $a=\|W\|^2$, $\alpha=\alpha(W)$, $\delta=|x-\alpha|$. If $\delta\ge r/2$, then $|\sin(y-\alpha)|\le C|\sin(x-\alpha)|$ for $y\in B(x,r)$, and (1.6) gives $(W^{-1})'(y)\ge c(W^{-1})'(x)$ there; so $|W^{-1}B(x,r)|\ge cr(W^{-1})'(x)$. If $\delta<r/2$, then $B(\alpha,r/2)\subset B(x,r)$, and since $(W^{-1})'\ge a/2$ on $B(\alpha,1/a)$, $|W^{-1}B(x,r)|\ge\min(1,ar/2)$; now $(W^{-1})'(x)\le\min(a,e^k)$ gives again $(W^{-1})'(x)\le Ce^k|W^{-1}B(x,r)|$. This proves the claim. The density of $\rho_0$ lies between $\frac1{4\pi}$ and $\frac4\pi$, hence
$$b_J\le Ce^k|J|\sum_{m\ge0}(1-q)q^m\,\mathbb E\rho_0(W_m^{-1}B(x_J,e^{-k}))=Ce^k|J|\,\nu_q(B(x_J,e^{-k}))\le C\lambda^{-1}|J| .$$
So $e^{3M}\sum_{J\in\mathcal J}b_J^4\le C\lambda^{-4}|I|$.

*The main part $a_J$.* If $T_J=m<\infty$, then $(W_m^{-1})'(x)\ge e^k$ for some $x\in J$; by (1.6) $\|W_m\|^2\ge e^k$ and $|\sin(x-\alpha(W_m))|\le e^{-k/2}/\|W_m\|\le e^{-k}$. So
$$T_J=m\ \Rightarrow\ \|W_m\|^2\ge e^k,\quad\alpha(W_m)\in B(x_J,2e^{-k}). \tag{6.8}$$
By Lemma 5.1 and (6.6), $\mathbb P(T_J<\infty)\le2\nu_1(B(x_J,10\lambda^{-1}e^{-k}))\le C\lambda^{-2}e^{-k}$. By Hölder's inequality
$$a_J^4\le(C\lambda^{-2}e^{-k})^3\sum_{m}\mathbb E\big[1_{T_J=m}\nu_q(W_m^{-1}J)^4\big].$$
For fixed $m$ and a fixed realisation the arcs $W_m^{-1}J$ with $J\in\mathcal J$, $T_J=m$, are disjoint and have lengths between $\frac12e^{-(M-k)}$ and $2e^{-(M-k)}$. Hence each of them is covered by at most $6$ intervals of $\mathcal D_{M-k}$, and each interval of $\mathcal D_{M-k}$ meets at most $4$ of them. So $\sum_{J:T_J=m}\nu_q(W_m^{-1}J)^4\le Ce^{-3(M-k)}\mathbf B_{M-k}$, and
$$e^{3M}\sum_{J\in\mathcal J}a_J^4\le C\lambda^{-6}\,\mathbf B_{M-k}\sum_{m\ge1}\pi_m,\qquad\pi_m=\mathbb P(\exists J\in\mathcal J:T_J=m).$$
It remains to show
$$\sum_{m\ge1}\pi_m\le\lambda^{-23}k\,e^{-k}. \tag{6.9}$$

(i) *All $m$.* By (6.8), Lemma 5.1 and (6.6) (used at one of the points $x_J\in I$) $\pi_m\le2\nu_1(B(x_J,12\lambda^{-1}e^{-k}))\le C\lambda^{-2}e^{-k}$. So $\sum_{m\le m_1}\pi_m\le C\lambda^{-22}ke^{-k}$ for $m_1=\lceil\lambda^{-20}k\rceil$.

(ii) *Large $m$, union bound.* Let $T_J=m$ and let $x_1,x_2$ be the end points of $J$. By (1.1) $\sin|W_m^{-1}J|=\sin|J|\,|W_m^{-1}e_{x_1}|^{-1}|W_m^{-1}e_{x_2}|^{-1}$, and $\sin|W_m^{-1}J|\ge\frac12e^k|J|\ge\sin|J|$; so $(W_m^{-1})'(x_i)\ge1$ for one $i$. By Lemma 5.3, $\pi_m\le8\,\#\mathcal J\,e^{-\lambda^{16}m}\le32e^{M-\lambda^{16}m}$. Hence $\sum_{m\ge m_2}\pi_m\le e^{-M}$ for $m_2=\lceil\lambda^{-20}M\rceil$; and if $M\le10k$, also $\sum_{m>m_1}\pi_m\le e^{-k}$. In the latter case (6.9) is proved.

(iii) *$M>10k$ and $m_1<m<m_2$.* Let $m'=\lfloor m/2\rfloor$, $W_m=W_{m'}G$, $a_0=\|W_{m'}\|^2$, $\beta_0=\beta(W_{m'})$. By Lemma 3.3, $\mathbb P(a_0<e^{c_3\lambda^2m/4})\le4e^{-c_3\lambda^2m/4}$. Let $a_0\ge e^{c_3\lambda^2m/4}$ and let $T_J=m$, $J\in\mathcal J$. Since $m'<T_J$ there is $x\in J$ with $(W_{m'}^{-1})'(x)<e^k$, i.e. $a_0\sin^2(x-\alpha(W_{m'}))+a_0^{-1}>e^{-k}$; as $a_0^{-1}\le\frac12e^{-k}$, $|\sin(x-\alpha(W_{m'}))|\ge(2a_0e^k)^{-1/2}$, and (1.3) for $W_{m'}^{-1}$ gives $|W_{m'}^{-1}x-\beta_0|\le(2e^k/a_0)^{1/2}$. The arc $J_0=W_{m'}^{-1}J$ contains $W_{m'}^{-1}x$ and $|J_0|<e^k|J|\le e^{k-M}$. Therefore
$$J_0\subset B(\beta_0,r_m),\qquad r_m=(2e^k)^{1/2}e^{-c_3\lambda^2m/8}+e^{k-M}.$$
Moreover $|G^{-1}J_0|=|W_m^{-1}J|\ge e^k|J|>|J_0|$, so $(G^{-1})'(y)\ge1$ for some $y\in J_0$. Now $G$ is independent of $\mathcal F_{m'}$ and distributed as $W_{m-m'}$, $m-m'\ge m/2$. By Lemma 5.3, $\mathbb P((G^{-1})'(\beta_0)\ge\frac1{16}|\mathcal F_{m'})\le4e^{-\lambda^{16}m/2}$. If $(G^{-1})'(\beta_0)<\frac1{16}$ and $(G^{-1})'(y)\ge1$, then with $a=\|G\|^2$, $\alpha=\alpha(G)$, (1.6) gives $a\sin^2(\beta_0-\alpha)\ge15$ and $a\sin^2(y-\alpha)\le1$; hence $|\sin(\beta_0-y)|\ge(\sqrt{15}-1)a^{-1/2}\ge2a^{-1/2}$, so that $a^{-1/2}\le\frac12r_m$, $|\sin(\beta_0-\alpha)|\le\frac32r_m$, that is $\|G\|^2\ge4r_m^{-2}$ and $\alpha(G)\in B(\beta_0,3r_m)$. By Lemma 5.1 and (6.5) (note $e^{-(N-1)}\le r_m\le\lambda$) this has conditional probability at most $2\nu_1(B(\beta_0,3r_m+2\lambda^{-1}r_m^2))\le C\lambda^{-1}r_m^{1/2}$. Altogether, for $m_1<m<m_2$,
$$\pi_m\le4e^{-c_3\lambda^2m/4}+4e^{-\lambda^{16}m/2}+C\lambda^{-1}\big(e^{k/4-c_3\lambda^2m/16}+e^{-0.45M}\big).$$
Summing over $m_1<m<m_2$ and using $m_1\ge\lambda^{-20}k$, $m_2\le2\lambda^{-20}M$, $M>10k$, $k>N_0$, we get at most $e^{-2k}+C\lambda^{-21}Me^{-0.45M}\le e^{-k}$. This proves (6.9), Lemma 6.3 and Proposition 6.1. $\square$
## 7. Proof of Proposition 6.2, first part: accounting of entropy

**7.1 Parameters.** Let $N\ge N_0$ and assume $\mathbf R(N)$. Fix $q\in(0,1)$, $\bar\nu=\nu_1+\nu_q$. Put
$$n=\lfloor N^{1/16}\rfloor,\qquad t=N^{1/64},\qquad t_1=t^2=N^{1/32},\qquad \eta=\tfrac1{1000},\qquad m_*=\lceil\lambda^{-3}N\rceil,$$
$$L_0=\tfrac{c_2n}{100},\quad j_0=N-L_0,\quad a_i=\eta j_i,\quad j_{i+1}=j_i-a_i,\quad L_i=N-j_i,\quad I=\min\{i:j_i\le\tfrac{c_2n}{100}\},\quad r=\frac{c_2n}{4I},$$
where $c_2$ is the constant of Lemmas 3.2 and 3.5. So $L_{i+1}=L_i+a_i$, $j_i\ge\frac{c_2n}{200}$ for $i\le I$, and $2500\le I\le C\log N$. By (6.2), for $\lambda$ small and all $N\ge N_0$, polynomials in $N/\lambda$ are at most $e^{t/1000}$, $tI\le t_1/100$, and $t_1\le r/10^5$, $t_1\le j_i/10^5$ for $i\le I$. These facts are used without mention.

*Words.* A word of size $x>0$ is the product $G=h_1\cdots h_\tau$ of i.i.d. matrices of law $\mu$, stopped at $\tau=\inf\{m:\|h_1\cdots h_m\|^2\ge e^x\}$; $|G|:=\tau$ is the number of its letters. By (2.4) $e^x\le\|G\|^2<e^{x+1}$, and by Lemma 3.3 $\mathbb P(|G|>m_*)\le2e^{x/2-c_3N/\lambda}\le e^{-4N}$ for $x\le N$.

> **Lemma 7.1.** (a) For $e^{-N}\le\varrho\le1$, $y\in\mathbb T$, $\nu\in\{\nu_1,\nu_q\}$: $\nu(B(y,\varrho))\le e^{t/100}\varrho^{3/4}$. (b) Let $G$ be a word of size $x\in[1,N]$. For $e^{-x}\le\varrho\le1$ and $y\in\mathbb T$, $\mathbb P(|\alpha(G)-y|\le\varrho)\le e^{t/100}\varrho^{3/4}$, and the function $y\mapsto\varrho^{-1}\mathbb P(|\alpha(G)-y|\le\varrho)$ has $L^2(\mathbb T)$-norm at most $e^{t/100}$. The same holds for $\beta(G)$.

*Proof.* (a) If $4\varrho\le1$, then $\nu(B(y,\varrho))^4\le\frac1{2\varrho}\int_{B(y,\varrho)}\nu(B(y',2\varrho))^4dy'\le C\varrho^3\lambda^{-4}$ by $\mathbf R(N)$, so that $\nu(B(y,\varrho))\le C\lambda^{-1}\varrho^{3/4}$; for $4\varrho>1$ this is trivial. This is (a), with a constant which is only a power of $1/\lambda$. (b) By Lemma 5.1 $\mathbb P(|\alpha(G)-y|\le\varrho)\le2\nu_1(B(y,9\lambda^{-1}\varrho))$, and by Lemma 5.2 $\mathbb P(|\beta(G)-y|\le\varrho)\le2(m_*+1)\nu_1(B(-y,9\lambda^{-1}\varrho))+e^{-4N}$. Insert the bound $C\lambda^{-1}\varrho^{3/4}$ from the proof of (a), with $9\lambda^{-1}\varrho$ in place of $\varrho$, for the first claim, and $\mathbf R(N)$ for the $L^2$-norm; the factors which appear are polynomials in $N/\lambda$, hence at most $e^{t/100}$ (if $9\lambda^{-1}\varrho>\frac14$, both claims are trivial). $\square$

For $A>0$ and $e^{-N}\le\varrho_*\le1$ let $X_A(\varrho_*)=\{x\in\mathbb T:\ \bar\nu(B(x,\varrho))>e^{At}\varrho\text{ for some }\varrho\in[\varrho_*,1]\}$ and $X_A=X_A(e^{-N})$. These sets are open, because $\bar\nu$ has no atoms (Lemma 3.4(i) for $\nu_1$, (2.5) for $\nu_q$).

> **Lemma 7.2.** For $A\in\{\frac32,2\}$: $\bar\nu(X_A)\le e^{-2At}$ and $|X_A|\le e^{-2At}$. Moreover $B(X_2(\varrho_*),8\lambda^{-1}\varrho_*)\subset X_{3/2}$ for $e^{-N}\le\varrho_*\le1$.

*Proof.* If $x\in X_A$, there is an integer $M\in[0,N]$ with $\bar\nu^{(M)}(x)>e^{At-1}$. Let $Y_M$ be the set of these $x$ for given $M$. By $\mathbf R(N)$ $|Y_M|\le Ce^{-4At}\lambda^{-4}$. If $J\in\mathcal D_M$ meets $Y_M$, then $g(y)=\bar\nu(B(y,2e^{-M}))$ satisfies $g(y)\ge\max(\bar\nu(J),e^{At-1-M})$ for all $y\in J$. Hence $\bar\nu(Y_M)\le\sum_J|J|^{-1}\int_Jg\,(g/e^{At-1-M})^3dy\le Ce^{4M-3At}\int g^4\le Ce^{-3At}\lambda^{-4}$. Sum over $M\le N$. For the second claim let $\bar\nu(B(x,\varrho))>e^{2t}\varrho$, $\varrho\in[\varrho_*,1]$, $|x-x'|\le8\lambda^{-1}\varrho_*$ and $\varrho'=\varrho+8\lambda^{-1}\varrho_*\le9\lambda^{-1}\varrho$. Then $\bar\nu(B(x',\varrho'))>e^{2t}\frac\lambda9\varrho'\ge e^{3t/2}\varrho'$; as $\bar\nu(\mathbb T)=2$ this forces $\varrho'\le1$. $\square$

**7.2 The path.** Let $Y_0$ be a word of size $L_0$ and $G_i$, $0\le i<I$, words of size $a_i$, all independent, and $Y_{i+1}=Y_iG_i$. We realise them by consecutive blocks of the sequence $g_1,g_2,\dots$; so $Y_i=W_{\tau_i}$ with stopping times $\tau_0<\tau_1<\dots<\tau_I$, and $G_i$ is independent of $\mathcal G_i:=\mathcal F_{\tau_i}$. Let $\ell_i=\log\|Y_i\|^2$. Clearly $\ell_i\le L_i+i+1$.

> **Lemma 7.3.** Outside an event $\Omega_0^c$ of probability $\le e^{-t/2}$ we have $\ell_i\ge L_i-t_1$ for all $i\le I$ and $\tau_I\le(I+1)m_*$.

*Proof.* $\|gh\|\ge\|h\||ge_{\alpha(h)}|\ge\|g\|\|h\||\sin(\beta(g)-\alpha(h))|$ by (1.2). By Lemma 7.1(b), conditionally on $\mathcal G_i$, $|\sin(\beta(Y_i)-\alpha(G_i))|\le e^{-t}$ has probability $\le e^{t/100}(2e^{-t})^{3/4}\le e^{-0.7t}$; otherwise $\ell_{i+1}\ge\ell_i+a_i-2t$. The bound for $\tau_I$ was noted above. $\square$

**7.3 Partitions of the group.** For $F\in SL_2(\mathbb R)$, $\delta>0$ let $\mathfrak B(F,\delta)=\{F\exp(\delta U):U\in\mathfrak{sl}_2(\mathbb R),|U|\le1\}$, $|U|$ the operator norm. There is an absolute $\delta_*\in(0,\frac1{10})$ such that for all radii below $\delta_*$:

* (P1) $W\in\mathfrak B(F,\delta)\Leftrightarrow F\in\mathfrak B(W,\delta)$; then $e^{-\delta}\|F\|\le\|W\|\le e^\delta\|F\|$; $W\in\mathfrak B(F,\delta)$, $W'\in\mathfrak B(W,\delta')$ imply $W'\in\mathfrak B(F,2(\delta+\delta'))$; and $F\exp(\delta U')\in\mathfrak B(F\exp(\delta U),2\delta|U-U'|)$ for $|U|,|U'|\le1$.
* (P2) If $W\in\mathfrak B(F,\delta)$, then $WG^{-1}\in\mathfrak B(FG^{-1},\delta\|G\|^2)$, because $\exp(\delta U)G^{-1}=G^{-1}\exp(\delta GUG^{-1})$.
* (P3) For each $\delta$ there is a countable Borel partition $\mathcal P_\delta$ of $SL_2(\mathbb R)$ such that every cell $Q$ is contained in $\mathfrak B(F_Q,\delta)$ for some $F_Q$, every $\mathfrak B(F,\varrho'\delta)$ with $\varrho'\ge1$ meets at most $C\varrho'^3$ cells, and at most $C\delta^{-3}e^\ell$ cells meet $\{\|W\|^2\le e^\ell\}$, $\ell\ge0$.

(P1) follows from the smoothness of $(X,X')\mapsto\log(e^{-X}e^{X'})$ near $0$, which vanishes for $X=X'$. For (P3) take a maximal family of disjoint sets $\mathfrak B(F_k,\delta/8)$; the sets $\mathfrak B(F_k,\delta/2)$ cover; put $Q_k=\mathfrak B(F_k,\delta/2)\setminus\bigcup_{l<k}\mathfrak B(F_l,\delta/2)$. Haar measure is left invariant, $\mathrm{vol}\,\mathfrak B(F,\delta)\asymp\delta^3$ and $\mathrm{vol}\{\|W\|^2\le e^\ell\}\le Ce^\ell$; the counting statements follow by comparing volumes.

Let $P_i$ be the law of $Y_i$ on $SL_2(\mathbb R)$, $\delta_i=e^{-j_i}$, $\delta_i^+=e^{-j_i+2a_i}$. For $W\in SL_2(\mathbb R)$ let $Q_i(W)$, $Q_i^+(W)$ be the cells of $\mathcal P_{\delta_i}$ and $\mathcal P_{\delta_i^+}$ containing $W$, and
$$V_i=-\log P_i(Q_i(Y_i)),\qquad V_i^+=-\log P_i(Q_i^+(Y_i)).$$
These are functions of $Y_i$. All random matrices here have countably many values, so there are no questions of measurability.

> **Proposition 7.4.** For $\lambda$ small and $N\ge N_0$:
> (a) $V_0\ge\frac12c_2n$ always;
> (b) $V_I\le\ell_I+3j_I+t$ outside an event of probability $\le e^{-t/2}$;
> (c) for each $i<I$, $V_{i+1}\ge V_i^++(\ell_{i+1}-\ell_i)-5t$ outside an event of probability $\le4e^{-t/2}$;
> (d) outside an event of probability $\le e^{-t/3}$ there is $i<I$ with $V_i-V_i^+\ge r$.

*Proof of (d) from (a)–(c).* On the good events, adding (c) for $i=0,\dots,I-1$,
$$V_I-\ell_I\ge V_0-\ell_0-\sum_{i<I}(V_i-V_i^+)-5tI .$$
With (a), (b), $\ell_0\le L_0+1=\frac{c_2n}{100}+1$ and $3j_I\le\frac{3c_2n}{100}$ we get $\sum_{i<I}(V_i-V_i^+)\ge c_2n(\frac12-\frac1{100}-\frac3{100})-1-t-5tI\ge\frac14c_2n=Ir$.

*Proof of (a).* Here $\lambda$ has to be small: we need $\epsilon=C_1\lambda^{1/3}\le c_2/200$. Then $\|W_m\|^2\le e^{2\epsilon m}<e^{L_0}$ for $m<n$, so $\tau_0\ge n$. Let $Q\in\mathcal P_{\delta_0}$ and $n\le m\le m_*$. On $\{\tau_0=m,W_m\in Q\}$ the matrix $G=g_{n+1}\cdots g_m=W_n^{-1}W_m$ satisfies $\|G\|\le e^{\epsilon n}e^{(L_0+1)/2}\le e^{L_0+1}$, and $\|W_m-F_Q\|\le4\delta_0\|W_m\|$; hence $\|W_n-F_QG^{-1}\|\le4\delta_0e^{(L_0+1)/2}e^{L_0+1}\le e^{-N/2}\le e^{-2n^{12}}$, because $j_0=N-L_0$ and $N\ge n^{16}$. As $G$ is independent of $W_n$, Lemma 3.5 gives $\mathbb P(\tau_0=m,W_m\in Q)\le e^{-c_2n}$ (its hypothesis $n\ge C_2\log(2/\lambda)$ holds for $\lambda$ small since $n\ge\frac12N_0^{1/16}-1$). Summing over $m\le m_*$ and adding $\mathbb P(\tau_0>m_*)\le e^{-4N}$ we get $P_0(Q)\le e^{-c_2n/2}$.

*Proof of (b).* For an integer $\ell\ge0$, at most $C\delta_I^{-3}e^{\ell+1}$ cells of $\mathcal P_{\delta_I}$ meet $\{\|W\|^2\le e^{\ell+1}\}$. So $\mathbb P(\ell\le\ell_I<\ell+1,\ V_I>\ell_I+3j_I+t)\le Ce^{3j_I+\ell+1}e^{-\ell-3j_I-t}$. Sum over $0\le\ell\le2N$.

*Proof of (c).* Write $Y=Y_i$, $G=G_i$, $Y'=Y_{i+1}=YG$, $a=a_i$. For $Q\in\mathcal P_{\delta_i^+}$ and $Z\in\mathcal P_{\delta_{i+1}}$ put $p(Q,Z)=\sup_{W\in Q}\mathbb P(WG\in Z)$ and $\ell(Q)=\log\|F_Q\|^2$. By independence
$$\mathbb P(Y\in Q,Y'\in Z)\le P_i(Q)\,p(Q,Z). \tag{7.1}$$
If $W\in Q$, $W'=WG\in Z$, then $W=W'G^{-1}\in\mathfrak B(F_ZG^{-1},\delta_{i+1}\|G\|^2)$ by (P2), and
$$\delta_{i+1}\|G\|^2\le e^{-j_i+a}e^{a+1}=e\,\delta_i^+. \tag{7.2}$$
*Call $Z$ good if it contains a matrix $z$ with $-\beta(z)\notin X_2(e^{-a})$*; fix such a $z=z_Z$ and put $\ell(Z)=\log\|z\|^2$.

*Claim: for good $Z$, $\ \Sigma(Z):=\sum_{Q}e^{\ell(Z)-\ell(Q)}p(Q,Z)\le e^{3t}$, the sum over the $Q\in\mathcal P_{\delta_i^+}$ with $P_i(Q)>0$.* For an integer $\ell\ge0$ let $\mathcal Q_\ell$ be the set of these $Q$ with $p(Q,Z)>0$ and $\ell\le\ell(Q)<\ell+1$. For each value of $G$, by (7.2) and (P3), there are at most $C$ cells $Q$ such that $WG\in Z$ for some $W\in Q$. If there is one in $\mathcal Q_\ell$, then, as $zG^{-1}$ and $W$ both lie in $\mathfrak B(F_ZG^{-1},e\delta_i^+)$, $\|zG^{-1}\|^2\le e^{\ell+3}$; on the other hand $\|zG^{-1}\|\ge\|G\||ze_{\beta(G)}|\ge\|G\|\|z\||\sin(\beta(G)-\beta(z))|$, since $\alpha(G^{-1})=\beta(G)$. So
$$\sum_{Q\in\mathcal Q_\ell}p(Q,Z)\le\mathbb E\,\#\{Q\in\mathcal Q_\ell:\exists W\in Q,\ WG\in Z\}\le C\,\mathbb P\big(|\sin(\beta(G)-\beta(z))|\le\varrho_\ell\big),\qquad\varrho_\ell=e^{(\ell+3-a-\ell(Z))/2}.$$
If $\mathcal Q_\ell\ne\emptyset$, then $\ell(Z)\le\ell(Q)+a+3$ for some $Q\in\mathcal Q_\ell$ (norms are submultiplicative), so
$$\ell(Z)-\ell-a\le4\qquad\text{and}\qquad\varrho_\ell\ge e^{-a-1/2}. \tag{7.3}$$
By Lemma 5.2 (as in Lemma 7.1) the last probability is at most $2(m_*+1)\nu_1(B(-\beta(z),2\varrho_\ell+8\lambda^{-1}e^{-a}))+e^{-4N}$. Here the radius is between $e^{-a}$ and $16\lambda^{-1}\varrho_\ell$. Because $-\beta(z)\notin X_2(e^{-a})$, the $\nu_1$-measure is at most $16\lambda^{-1}e^{2t}\varrho_\ell$ (trivially so if the radius exceeds $1$). Hence, using (7.3),
$$\sum_{Q\in\mathcal Q_\ell}e^{\ell(Z)-\ell(Q)}p(Q,Z)\le e^{2.5t}e^{\ell(Z)-\ell}e^{(\ell+3-a-\ell(Z))/2}=e^{2.5t}e^{(\ell(Z)-\ell-a+3)/2}\le e^{2.5t+4}.$$
There are at most $CN$ relevant values of $\ell$ (as $P_i(Q)>0$). This proves the claim. (No lower bound for $\ell(Z)-\ell(Q)$ is needed.)

Let $\pi(Q|Z)=\mathbb P(Y\in Q\,|\,Y'\in Z)$ and $\tilde\pi(Q|Z)=e^{-3t}e^{\ell(Z)-\ell(Q)}p(Q,Z)$. For good $Z$, $\sum_Q\tilde\pi(Q|Z)\le1$, so
$$\mathbb P\big(\pi(Q_i^+(Y)|Z)<e^{-t}\tilde\pi(Q_i^+(Y)|Z)\ \big|\ Y'\in Z\big)=\sum_{Q:\pi<e^{-t}\tilde\pi}\pi(Q|Z)\le e^{-t}.$$
If $Y\in Q$, $Y'\in Z$, $Z$ is good and $\pi(Q|Z)\ge e^{-t}\tilde\pi(Q|Z)$, then by (7.1)
$$P_{i+1}(Z)=\frac{\mathbb P(Y\in Q,Y'\in Z)}{\pi(Q|Z)}\le\frac{P_i(Q)\,p(Q,Z)}{e^{-4t}e^{\ell(Z)-\ell(Q)}p(Q,Z)}=e^{4t}e^{-(\ell(Z)-\ell(Q))}P_i(Q),$$
that is, $V_{i+1}\ge V_i^++\ell(Z)-\ell(Q)-4t\ge V_i^++\ell_{i+1}-\ell_i-5t$. It remains to bound the probability that the cell of $Y'$ is not good. In this case $\beta(Y_{i+1})\in-X_2(e^{-a})$. On $\Omega_0$ we have $\ell_{i+1}\ge L_{i+1}-t_1\ge L_0+a_i-t_1\ge a_i$ and $\tau_{i+1}\le(I+1)m_*$. So by Lemmas 5.2 and 7.2 this probability is at most
$$e^{-t/2}+2((I+1)m_*+1)\,\nu_1\big(B(X_2(e^{-a}),8\lambda^{-1}e^{-a})\big)\le e^{-t/2}+e^{t/10}\bar\nu(X_{3/2})\le2e^{-t/2}.\qquad\square$$

*Meaning.* $V_i-\ell_i$ is the entropy of $Y_i$ at resolution $\delta_i$ in excess of the entropy which is "used up" by the one-dimensional limit set. It starts at $\ge\frac25c_2n$, it must be $\le3j_I+t$ at the end, and by (c) it can only decrease if at some scale the conditional law of $Y_i$ in a coarse cell of size $\delta_i^+$ is spread over many fine cells of size $\delta_i$. Such a "branching" is what the next section exploits.
## 8. Proof of Proposition 6.2, second part: the gain from a branching

We keep the assumptions and notation of Section 7. Let $\chi:\mathbb R\to[0,1]$ be smooth and even, $\chi=0$ on $[-1,1]$, $\chi=1$ outside $[-2,2]$, monotone on $[1,2]$.

**8.1 Decomposition of $\nu_q$.** Let $i^*$ be the first $i<I$ with $V_i-V_i^+\ge r$, $i^*=\infty$ if there is none. The event $\{i^*=i\}$ belongs to $\mathcal G_i$. If $i^*=i<\infty$ we let $Y_i$ be followed by $H=H_1H_2\cdots H_8$, where the $H_l$ are independent words of size $b_i/8$, $b_i=0.96j_i$, independent of $\mathcal G_i$ (they are realised by the letters after $\tau_i$). Let $|H|$ be the number of letters of $H$. The number $\boldsymbol\tau=\tau_i+|H|$ on $\{i^*=i\}$, $\boldsymbol\tau=\tau_I$ on $\{i^*=\infty\}$, is an a.s. finite stopping time. Apply (2.6) with $\boldsymbol\tau$ and $\varphi=\Psi_N(x-\cdot)$:
$$\Delta_N\nu_q=\Delta_N\mathcal N+\mathbb E\sum_{k<\boldsymbol\tau}(1-q)q^k\Delta_N\big((W_k)_*\rho_0\big),\qquad\mathcal N=\mathbb E\big[q^{\boldsymbol\tau}(W_{\boldsymbol\tau})_*\nu_q\big]\le\nu_q .$$

*Killed part.* Let $k<\boldsymbol\tau$. If $k<\tau_0$, $\|W_k\|^2<e^{L_0}$; if $\tau_l\le k<\tau_{l+1}$, $\|W_k\|^2\le e^{L_l+l+1+a_l}=e^{N-j_{l+1}+l+1}$; and if $W_k$ ends inside $H$, $\|W_k\|^2\le e^{L_i+i+1}e^{b_i+8}=e^{N-0.04j_i+i+9}$. As $j_l\ge\frac{c_2n}{200}$, in all cases $\|W_k\|^2\le e^{N-c_2n/10^4}$. By (1.8), for $|j|\ge e^{N-1}$, $|\widehat{(W_kA)_*m}(j)|\le\exp(-|j|/\|W_kA\|^2)\le\exp(-\frac1{12}e^{c_2n/10^4})$. Hence the killed part has $L^2$-norm $\le Ce^{N/2}\exp(-\frac1{12}e^{c_2n/10^4})\le e^{-N}$.

*Good and bad part of $\mathcal N$.* For $Q\in\mathcal P_{\delta_i^+}$ let $F_Q$ be as in (P3) and put
$$w_0(Q,H)=\chi\big(e^t\sin(\beta(F_Q)-\alpha(H_1))\big)\prod_{l=1}^7\chi\big(e^t\sin(\beta(H_l)-\alpha(H_{l+1}))\big),\qquad w_2(H,z)=\chi\big(e^t\sin(z-\beta(H_8))\big).$$
Let $\mu_i$ be the measure $\mu_i(B)=\mathbb E[1_{i^*=i}1_{\ell_i\ge L_i-t_1}q^{\tau_i}1_{Y_i\in B}]$ on $SL_2(\mathbb R)$, so $\mu_i\le P_i$, and
$$\mathcal N_i=\sum_{Q\in\mathcal P_{\delta_i^+}}\mathbb E_H\int_Q\int w_0(Q,H)w_2(H,z)\,q^{|H|}\,\delta_{WHz}\;d\nu_q(z)\,d\mu_i(W),\qquad\mathcal N=\sum_{i<I}\mathcal N_i+\mathcal N_{bad}.$$
Then $0\le\mathcal N_{bad}\le\nu_q$, and its mass is at most $\mathbb P(i^*=\infty)+\mathbb P(\Omega_0^c)$ plus the probability that one of the $9$ cut-offs is not $1$. In each cut-off one of the two angles is independent of the other one and has the law of $\alpha(H_{l})$, or $\nu_q$; so by Lemma 7.1 this probability is $\le9e^{t/100}(4e^{-t})^{3/4}$. By Proposition 7.4(d) $\mathcal N_{bad}(\mathbb T)\le e^{-t/4}$. The function $f=\int|\Psi_N(\cdot-y)|d\mathcal N_{bad}(y)$ satisfies $\|f\|_1\le Ce^{-t/4}$ and, by (6.1) and $\mathbf R(N)$, $\|f\|_4\le C\lambda^{-1}$. By Hölder $\|\Delta_N\mathcal N_{bad}\|_2\le\|f\|_1^{1/3}\|f\|_4^{2/3}\le e^{-t/13}$.

So Proposition 6.2 follows from

> **Proposition 8.1.** $\|\Delta_N\mathcal N_i\|_{L^2}\le e^{-t/2}$ for each $i<I$.

Indeed then $\|\Delta_N\nu_q\|_2\le Ie^{-t/2}+e^{-t/13}+e^{-N}\le e^{-t/14}\le e^{-N^{1/80}}$ for $\lambda$ small.

From now on $i$ is fixed; $j=j_i$, $a=a_i=\frac j{1000}$, $b=b_i=0.96j$, $L=L_i=N-j$, $\delta=\delta_i=e^{-j}$, $\delta^+=\delta_i^+=e^{-j+2a}$. Note $r\le j/50$. The branching enters only through

> **(8.1)** *For $W\in SL_2(\mathbb R)$, $Q\in\mathcal P_{\delta^+}$ and $\varrho'\ge1$ with $\varrho'\delta\le\delta_*$: $\ \mu_i(Q\cap\mathfrak B(W,\varrho'\delta))\le C\varrho'^3e^{-r}P_i(Q)$.*

Indeed, $\mathfrak B(W,\varrho'\delta)$ meets at most $C\varrho'^3$ cells $Q'\in\mathcal P_\delta$. If $\mu_i(Q\cap Q')>0$, then $V_i-V_i^+\ge r$ for a value of $Y_i$ in $Q\cap Q'$, which means $P_i(Q')\le e^{-r}P_i(Q)$; so $\mu_i(Q\cap Q')\le e^{-r}P_i(Q)$.

**8.2 Linearisation.** For $W\in Q\subset\mathfrak B(F_Q,\delta^+)$ write $W=F_Q\exp(\delta^+U_W)$, $|U_W|\le1$. For $U\in\mathfrak{sl}_2(\mathbb R)$ let $\Lambda_x(U)=\langle e_x^\perp,Ue_x\rangle$, a linear function of $U$ with $|\Lambda_x(U)|\le|U|$. Put $M=F_QH$ and
$$\widetilde X=\alpha(M)-\|M\|^{-2}\cot(z-\beta(H_8))+\frac{\|H\|^2}{\|M\|^2}\,\delta^+\Lambda_{\alpha(H_1)}(U_W),\qquad\widetilde H^2=\prod_{l=1}^8\|H_l\|^2\prod_{l=1}^7\sin^2(\beta(H_l)-\alpha(H_{l+1})).$$

> **Lemma 8.2.** Let $\mu_i(Q)>0$, $W\in Q$, $w_0(Q,H)>0$. Then
> (a) $e^{b-24t}\le\|H\|^2\le e^{b+8}$, $\ |\,\|H\|^2/\widetilde H^2-1|\le e^{-b/8+6t}$, $\ e^{L+b-\frac32t_1}\le\|M\|^2\le e^{L+b+\frac32t_1}$;
> (b) if $w_2(H,z)>0$, then $|WHz-\widetilde X|\le e^{-N-0.07j}$ and $|\widetilde X-\alpha(M)|\le e^{-L-b+2t_1}$;
> (c) $\|WH\|^2\ge e^{L+b-\frac32t_1}$ and $|\alpha(WH)-\alpha(M)|\le\varrho_\sharp:=e^{-L-b+3t_1}$.

*Proof.* Let $F=F_Q$. Since $\mu_i(Q)>0$, $\|F\|^2$ is between $e^{L-1.1t_1}$ and $e^{L+1.1t_1}$. Put $K_l=H_1\cdots H_l$. By induction on $l$
$$\|K_l\|^2\ge e^{lb/8-3lt},\qquad|\beta(K_l)-\beta(H_l)|\le e^{-b/8+2t}:$$
if this holds for $l$, then $|\sin(\beta(K_l)-\alpha(H_{l+1}))|\ge e^{-t}-e^{-b/8+2t}\ge\frac12e^{-t}$, so $\|K_{l+1}\|\ge\frac12e^{-t}\|K_l\|\|H_{l+1}\|$ (see the proof of Lemma 7.3), and by (1.4) $|\sin(\beta(K_{l+1})-\beta(H_{l+1}))|\le2e^t\|H_{l+1}\|^{-2}$. This gives the bounds for $\|H\|$. By (1.5), $\|K_{l+1}\|^2=\|K_l\|^2\|H_{l+1}\|^2\big(\sin^2(\beta(H_l)-\alpha(H_{l+1}))+O(e^{-b/8+2t})\big)$, where $\sin^2\ge e^{-2t}$; multiplying the seven relations we get the statement on $\widetilde H^2$. By (1.4)
$$|\alpha(H)-\alpha(H_1)|\le\tfrac\pi2\frac{\|H_2\cdots H_8\|}{\|H_1\|\|H\|}\le e^{-b/8+14t}. \tag{8.2}$$
So $|\sin(\beta(F)-\alpha(H))|\ge\frac12e^{-t}$, $\|M\|\ge\frac12e^{-t}\|F\|\|H\|$, which proves (a), and by (1.4) $|\beta(M)-\beta(H)|\le\pi e^t\|H\|^{-2}$; hence $|\beta(M)-\beta(H_8)|\le e^{-b/8+3t}$.

(b) Let $y=Hz$. As $|\sin(z-\beta(H))|\ge\frac12e^{-t}$, (1.3) gives $|y-\alpha(H)|\le e^{-b+26t}$. In the $4\delta^+$-neighbourhood of $y$ we have $|\sin(\cdot-\beta(F))|\ge\frac14e^{-t}$, so $F'=|Fe_\cdot|^{-2}\le16e^{2t}\|F\|^{-2}$ and $|F''|\le2|Fe_\cdot|^{-3}\|F\|\le Ce^{3t}\|F\|^{-2}$. Since $\exp(\delta^+U)y=y+\delta^+\Lambda_y(U)+O((\delta^+)^2)$,
$$WHz=Fy+F'(y)\,\delta^+\Lambda_y(U_W)+O\big(e^{3t}\|F\|^{-2}(\delta^+)^2\big).$$
We compare the errors with $e^{-N}=e^{-L-j}$, using $\|F\|^{-2}\le e^{-L+1.1t_1}$.
1. $e^N\cdot e^{3t}\|F\|^{-2}(\delta^+)^2\le e^{-j+4a+2t_1}$.
2. $\|H\||Fe_{\alpha(H)}|\le\|M\|\le\|H\||Fe_{\alpha(H)}|+\|H\|^{-1}\|F\|$ (write a unit vector in the basis of the singular vectors of $H$), so $F'(\alpha(H))=\frac{\|H\|^2}{\|M\|^2}(1+O(e^t\|H\|^{-2}))$; with $|F'(y)-F'(\alpha(H))|\le Ce^{3t}\|F\|^{-2}e^{-b+26t}$ the replacement of $F'(y)$ by $\|H\|^2/\|M\|^2$ costs, after multiplication by $\delta^+e^N$, at most $e^{2a-b+2t_1}$.
3. By (8.2), $|y-\alpha(H_1)|\le e^{-b/8+15t}$, and $\|H\|^2/\|M\|^2\le4e^{2t}\|F\|^{-2}$; so replacing $\Lambda_y$ by $\Lambda_{\alpha(H_1)}$ costs at most $e^{-N}e^{2a-b/8+2t_1}$, and $\frac b8-2a=0.118j$.
4. $Fy=Mz=\alpha(M)-\arctan(\|M\|^{-2}\cot(z-\beta(M)))$. Here $|\sin(z-\beta(M))|\ge\frac12e^{-t}$ and $|\cot(z-\beta(M))-\cot(z-\beta(H_8))|\le2e^{2t}e^{-b/8+3t}$. So replacing $Mz$ by the first two terms of $\widetilde X$ costs at most $\|M\|^{-2}e^{-b/8+6t}+8e^{3t}\|M\|^{-6}\le e^{-N}(e^{j-b-b/8+2t_1}+e^{-j})$, and $j-b-\frac b8=-0.08j$.

Since $t_1\le j/10^5$ the sum of all errors is $\le e^{-N-0.07j}$. Finally $|\widetilde X-\alpha(M)|\le e^{-L-b+\frac32t_1+t}+4e^{2t}e^{-L+1.1t_1}e^{-j+2a}\le e^{-L-b+2t_1}$, as $j-2a-b=0.038j$.

(c) $\|WH\|\ge\|H\||We_{\alpha(H)}|=\|H\||F\exp(\delta^+U_W)e_{\alpha(H)}|\ge\frac18e^{-t}\|F\|\|H\|$ gives the first claim. Take $z_0=\beta(H_8)+\frac\pi2$. By (b) $|WHz_0-\alpha(M)|\le\frac12\varrho_\sharp$. By (1.4) $\beta(WH)$ is close to $\beta(H)$ and to $\beta(H_8)$, so $|\sin(z_0-\beta(WH))|\ge\frac12$ and by (1.3) $|WHz_0-\alpha(WH)|\le2\|WH\|^{-2}\le\frac12\varrho_\sharp$. $\square$

**8.3 Reduction to a mean value over $H$.** All sums over $Q$ are over the $Q\in\mathcal P_{\delta^+}$ with $\mu_i(Q)>0$. We have $\Delta_N\mathcal N_i=\sum_Q\mathbb E_Hf_{Q,H}$ with $f_{Q,H}(x)=q^{|H|}w_0(Q,H)\int_Q\int\Psi_N(x-WHz)w_2(H,z)d\nu_q(z)d\mu_i(W)$. Let $\tilde f_{Q,H}$ be the same expression with $\widetilde X$ instead of $WHz$. Put $f_0(x)=\int e^N(1+e^N|x-y|)^{-4}d\nu_q(y)$; by (6.1) and $\mathbf R(N)$, $\|f_0\|_4\le C\lambda^{-1}$. Recall $\mathcal N_i\le\nu_q$.

* *On $X_2$*: $|\Delta_N\mathcal N_i|\le Cf_0$ and $\|1_{X_2}f_0\|_2\le|X_2|^{1/4}\|f_0\|_4\le e^{-0.9t}$ by Lemma 7.2.
* *Replacing $f$ by $\tilde f$*: by Lemma 8.2(b), $|\Psi_N(x-WHz)-\Psi_N(x-\widetilde X)|\le Ce^{-0.07j}e^N(1+e^N|x-WHz|)^{-4}$. So $\sum_Q\mathbb E_H|f_{Q,H}-\tilde f_{Q,H}|\le Ce^{-0.07j}f_0$, with $L^2$-norm $\le e^{-0.06j}$.
* *Tails*: if $|x-\alpha(M)|>\varrho_\sharp$, then $|x-\widetilde X|\ge\frac12\varrho_\sharp$ and $|\Psi_N(x-\widetilde X)|\le C(e^N\varrho_\sharp)^{-1}e^N(1+e^N|x-WHz|)^{-4}$, where $e^N\varrho_\sharp\ge e^{j-b}=e^{0.04j}$. So $\sum_Q\mathbb E_H1_{|x-\alpha(M)|>\varrho_\sharp}|\tilde f_{Q,H}(x)|\le Ce^{-0.04j}f_0(x)$, with $L^2$-norm $\le e^{-0.03j}$.

There remains $g(x)=\sum_Q\mathbb E_H1_{|x-\alpha(F_QH)|\le\varrho_\sharp}\tilde f_{Q,H}(x)$ for $x\notin X_2$. By Cauchy–Schwarz
$$|g(x)|^2\le\mathcal K(x)\sum_QP_i(Q)^{-1}\mathbb E_H|\tilde f_{Q,H}(x)|^2,\qquad\mathcal K(x)=\sum_QP_i(Q)\,\mathbb P_H\big(w_0(Q,H)>0,\ |x-\alpha(F_QH)|\le\varrho_\sharp\big).$$
By Lemma 8.2(c), with $Y_i$ followed by an independent $H$ (so that $Y_iH$ is one of the $W_m$), and by Lemma 5.1,
$$\mathcal K(x)\le\mathbb P\big(\|Y_iH\|^2\ge e^{L+b-\frac32t_1},\ |x-\alpha(Y_iH)|\le2\varrho_\sharp\big)\le2\nu_1(B(x,3\varrho_\sharp))\le6e^{2t}\varrho_\sharp\qquad(x\notin X_2).$$
Hence
$$\int_{\mathbb T\setminus X_2}|g|^2\le6e^{2t}\varrho_\sharp\sum_QP_i(Q)^{-1}\,\mathbb E_H\|\tilde f_{Q,H}\|^2_{L^2(\mathbb T)}. \tag{8.3}$$

*Plancherel.* Let $\psi(u)=\phi(u)-\phi(eu)$, supported in $[e^{-1},e]$, so $\Psi_N(x)=\frac1\pi\sum_{k}\psi(|k|e^{-N})e^{-2ikx}=\sum_{l\in\mathbb Z}\Psi_N^{\mathbb R}(x+\pi l)$ with $\Psi^{\mathbb R}_N(x)=\frac1\pi\int_{\mathbb R}\psi(|\xi|e^{-N})e^{-2i\xi x}d\xi$. By Lemma 8.2(b) $\widetilde X$ varies in an arc of length $\le\frac14$ around $\alpha(M)$, which we lift to $\mathbb R$. The terms $l\ne0$ contribute at most $C\mu_i(Q)e^{-2N}$ on the fundamental interval centred at $\alpha(M)$. Hence $\|\tilde f_{Q,H}\|_{L^2(\mathbb T)}^2\le2\|\tilde f^{\mathbb R}_{Q,H}\|^2_{L^2(\mathbb R)}+Ce^{-4N}\mu_i(Q)^2$, and by Plancherel's theorem with the substitution $\tau=2\xi\|M\|^{-2}$
$$\|\tilde f^{\mathbb R}_{Q,H}\|_{L^2(\mathbb R)}^2=\frac{q^{2|H|}w_0^2\|M\|^2}{2\pi}\int_{\mathbb R}\psi\big(\tfrac12|\tau|\|M\|^2e^{-N}\big)^2\,|\Xi_{H_8}(\tau)|^2\,|\Phi_Q(\tau\|H\|^2\delta^+,H_1)|^2\,d\tau,$$
$$\Xi_{H_8}(\tau)=\int e^{-i\tau\cot(z-\beta(H_8))}w_2(H,z)\,d\nu_q(z),\qquad\Phi_Q(\zeta,H_1)=\int_Qe^{i\zeta\Lambda_{\alpha(H_1)}(U_W)}d\mu_i(W).$$
By Lemma 8.2(a) the factor $\psi$ vanishes unless $|\tau|\in[\tau_-,\tau_+]$, $\tau_\pm=e^{j-b\pm2t_1}$. All factors are non-negative; so we may bound $q^{2|H|}\psi^2\le1_{[\tau_-,\tau_+]}(|\tau|)$ and $\|M\|^2\le e^{L+b+\frac32t_1}$. Since $\varrho_\sharp e^{L+b+\frac32t_1}=e^{4.5t_1}$, (8.3) becomes
$$\int_{\mathbb T\setminus X_2}|g|^2\le e^{5t_1}\sum_QP_i(Q)^{-1}\mathcal Y_Q+e^{-3N},\qquad\mathcal Y_Q=\int_{\tau_-\le|\tau|\le\tau_+}\mathbb E_H\Big[w_0^2\,|\Xi_{H_8}(\tau)|^2\,|\Phi_Q(\tau\|H\|^2\delta^+,H_1)|^2\Big]d\tau. \tag{8.4}$$

> **Lemma 8.3.** $\mathcal Y_Q\le e^{-r/70}P_i(Q)^2$ for every $Q$ with $\mu_i(Q)>0$.

As $\sum_QP_i(Q)\le1$ and $t_1\le r/10^5$, the lemma gives $\int_{\mathbb T\setminus X_2}|g|^2\le e^{-r/80}$, and Proposition 8.1 follows (all four contributions are $\le\frac14e^{-t/2}$).

**8.4 Proof of Lemma 8.3.**

*Step 1: $\int_{|\tau|\le\tau_+}|\Xi_{H_8}(\tau)|^2d\tau\le e^{t_1}$ for every $H_8$.* For a finite measure $m'$ on $\mathbb R$ and $T>0$, $\int_{|\tau|\le T}|\int e^{i\tau v}dm'(v)|^2d\tau\le CT^2\int_{\mathbb R}m'([v-\frac1T,v+\frac1T])^2dv$ (compare with the Fourier transform $2\sin(\tau/T)/\tau$ of $1_{[-1/T,1/T]}$ and use Plancherel). Take $T=\tau_+$ and for $m'$ the image of $w_2\nu_q$ under $z\mapsto-\cot(z-\beta(H_8))$, which lives on $|v|\le e^t$. With $v=-\cot(z-\beta(H_8))$, $dv=(1+v^2)dz$, the preimage of $[v-\frac1T,v+\frac1T]$ is contained in $B(z,\frac2T)$. So the integral is $\le CT^2e^{2t}\int_{\mathbb T}\nu_q(B(z,\frac2T))^2dz\le Ce^{2t}\lambda^{-2}$ by $\mathbf R(N)$.

*Step 2: replacing $\|H\|^2$ by $\widetilde H^2$.* Since $|\Lambda_x(U)|\le1$ for $|U|\le1$, $\big||\Phi_Q(\zeta,H_1)|^2-|\Phi_Q(\zeta',H_1)|^2\big|\le2|\zeta-\zeta'|\mu_i(Q)^2$. For $|\tau|\le\tau_+$ and $w_0>0$, $|\tau|\delta^+\big|\|H\|^2-\widetilde H^2\big|\le e^{j-b+2t_1}e^{-j+2a}e^{b+9}e^{-b/8+6t}\le e^{-0.1j}$. By Step 1 the replacement changes $\mathcal Y_Q$ by at most $e^{-0.1j+2t_1}P_i(Q)^2\le\frac12e^{-r/70}P_i(Q)^2$.

*Step 3.* By Step 1 it now suffices to show: for fixed $\tau$, $\tau_-\le|\tau|\le\tau_+$, and fixed $H_8$,
$$\mathbb E_{H_1,\dots,H_7}\big[w_0^2\,|\Phi_Q(\tau\widetilde H^2\delta^+,H_1)|^2\big]\le e^{-r/65}P_i(Q)^2. \tag{8.5}$$
Write $\alpha_l=\alpha(H_l)$, $\beta_l=\beta(H_l)$. The left side is
$$\int_Q\int_Qd\mu_i(W)d\mu_i(W')\;\mathbb E_{H_1..H_7}\big[w_0^2e^{i\Theta}\big],\qquad\Theta=\tau\delta^+\widetilde H^2\Lambda_{\alpha_1}(V),\quad V=U_W-U_{W'} .$$

(3a) *Pairs with $|V|\le e^{-2a+r/10}$.* By (P1) $W\in\mathfrak B(W',2\delta^+|V|)\subset\mathfrak B(W',2e^{r/10}\delta)$. By (8.1) the $\mu_i\otimes\mu_i$-measure of these pairs is at most $Ce^{3r/10}e^{-r}P_i(Q)\mu_i(Q)\le Ce^{-0.7r}P_i(Q)^2$.

(3b) *Pairs with $|V|>e^{-2a+r/10}$, and $H_1$ with $|\Lambda_{\alpha_1}(V)|<e^{-r/20}|V|$.* For $V=\begin{pmatrix}v_1&v_2\\v_3&-v_1\end{pmatrix}$ we have $\Lambda_x(V)=B+A\cos(2x+x_0)$ with $B=\frac{v_3-v_2}2$, $A^2=v_1^2+(\frac{v_2+v_3}2)^2$, $A^2+B^2\ge\frac12|V|^2$. For $\varepsilon\le\frac1{10}$ the set $\{x:|\Lambda_x(V)|<\varepsilon|V|\}$ is contained in at most two arcs of length $C\varepsilon^{1/2}$ (it is empty if $|A|<\frac14|V|$). By Lemma 7.1 the probability of this event is $\le2e^{t/100}(Ce^{-r/40})^{3/4}\le e^{-r/60}$.

(3c) *The main case.* Fix $W,W'$ with $|V|>e^{-2a+r/10}$, and a sign $\varsigma\in\{1,-1\}$, and let $\mathbf 1$ be the indicator of the event $|\Lambda_{\alpha_1}(V)|\ge e^{-r/20}|V|$, $\varsigma\tau\Lambda_{\alpha_1}(V)>0$ (an event for $H_1$). If $w_0\mathbf 1>0$, then $\varsigma\Theta>0$ and
$$e^{u_-}\le|\Theta|\le e^{u_+},\qquad u_-=\tfrac r{20}-3t_1,\quad u_+=2a+3t_1, \tag{8.6}$$
because $|\tau|\delta^+\widetilde H^2$ lies between $e^{2a-2t_1-25t}$ and $e^{2a+2t_1+9}$ and $e^{-r/20}e^{-2a+r/10}\le|\Lambda_{\alpha_1}(V)|\le2$. Let $\varphi_0\in C_c^\infty((-1,1))$ with $\sum_{u\in\mathbb Z}\varphi_0(\cdot-u)=1$. Then $w_0^2\mathbf 1e^{i\Theta}=\sum_uw_0^2\mathbf 1\,h_u(\log|\Theta|)$ with $h_u(x)=e^{i\varsigma e^x}\varphi_0(x-u)$, where $u$ runs over the integers in $[u_--1,u_++1]$.

> **Lemma 8.4.** (i) For $u\ge2$, $h_u(x)=\int_{\mathbb R}\hat h_u(\sigma')e^{i\sigma'x}d\sigma'$ with $\int|\hat h_u|\le Ce^{u/2}$ and $\int_{|\sigma'|\notin[e^{u-2},e^{u+2}]}|\hat h_u|\le Ce^{-u}$. (ii) For $|\sigma'|\ge1$ the function $k(x)=|\sin x|^{2i\sigma'}\chi(e^t\sin x)^2$ on $\mathbb T$ satisfies $\sup_{m\in\mathbb Z}|\int_{\mathbb T}k(x)e^{2imx}dx|\le C|\sigma'|^{-1/2}$ and $|k'|\le Ce^t|\sigma'|$.

*Proof.* (i) $2\pi\hat h_u(\sigma')=\int e^{i(\varsigma e^x-\sigma'x)}\varphi_0(x-u)dx$. The second derivative of the phase has modulus $e^x\ge e^{u-1}$ on the support; van der Corput's lemma gives $|\hat h_u|\le Ce^{-u/2}$. If $|\sigma'|\notin[e^{u-2},e^{u+2}]$, the first derivative has modulus $\ge c(e^u+|\sigma'|)$, the higher ones are $\le Ce^u$, and three integrations by parts give $|\hat h_u(\sigma')|\le C(e^u+|\sigma'|)^{-3}$. (ii) On $(0,\pi)$ the phase $2\sigma'\log\sin x+2mx$ has the second derivative $-2\sigma'/\sin^2x$, of modulus $\ge2|\sigma'|$, and the amplitude $\chi(e^t\sin x)^2$ has total variation $\le4$; use van der Corput's lemma. The bound for $k'$ is clear since $|\cot x|\le e^t$ on the support. $\square$

By Lemma 8.4(i)
$$\big|\mathbb E[w_0^2\mathbf 1h_u(\log|\Theta|)]\big|\le Ce^{-u}+Ce^{u/2}\sup_{e^{u-2}\le|\sigma'|\le e^{u+2}}|\mathcal X_{\sigma'}|,\qquad\mathcal X_{\sigma'}=\mathbb E_{H_1..H_7}\big[w_0^2\,\mathbf 1\,|\Theta|^{i\sigma'}\big]. \tag{8.7}$$
Fix $\sigma'$, $e^{u-2}\le|\sigma'|\le e^{u+2}$, and let $k$ be the kernel of Lemma 8.4(ii). Since $|\Theta|=|\tau\delta^+|\prod_l\|H_l\|^2\prod_{l\le7}\sin^2(\beta_l-\alpha_{l+1})\,|\Lambda_{\alpha_1}(V)|$ is a product and so is $w_0^2$,
$$w_0^2\mathbf 1|\Theta|^{i\sigma'}=\big[A_1(H_1,H_2)\big]\,k(\beta_2-\alpha_3)\,\big[A_2(H_3,H_4)\big]\,k(\beta_4-\alpha_5)\,\big[A_3(H_5,H_6,H_7)\big],\qquad|A_1|,|A_2|,|A_3|\le1 .$$
($A_1$ contains $\chi(e^t\sin(\beta(F_Q)-\alpha_1))^2$, $\mathbf 1$, $|\Lambda_{\alpha_1}(V)|^{i\sigma'}$, $\|H_1\|^{2i\sigma'}$, $\|H_2\|^{2i\sigma'}$ and $k(\beta_1-\alpha_2)$; $A_2$ contains $\|H_3\|^{2i\sigma'}\|H_4\|^{2i\sigma'}k(\beta_3-\alpha_4)$; $A_3$ the rest, with $H_8$ fixed.) Let $\mathbf A$ be the complex measure $\mathbf A(B)=\mathbb E[A_1(H_1,H_2)1_{\beta_2\in B}]$ on $\mathbb T$, $\mathbf B(B)=\mathbb E[A_2(H_3,H_4)1_{(\alpha_3,\beta_4)\in B}]$ on $\mathbb T^2$, $\mathbf C(B)=\mathbb E[A_3(H_5,H_6,H_7)1_{\alpha_5\in B}]$. By independence of $H_1,\dots,H_7$
$$\mathcal X_{\sigma'}=\int\!\!\int\!\!\int k(y_1-y_2)\,k(y_3-y_4)\,d\mathbf A(y_1)\,d\mathbf B(y_2,y_3)\,d\mathbf C(y_4),$$
and $|\mathbf A|\le\mathrm{law}(\beta_2)$, $|\mathbf B|\le\mathrm{law}(\alpha_3)\otimes\mathrm{law}(\beta_4)$, $|\mathbf C|\le\mathrm{law}(\alpha_5)$. Let $r_0=e^{-3u-6}$. Then $r_0\ge e^{-3u_+-9}\ge e^{-6a-10t_1}\ge e^{-b/8}$. Replace the three measures by their averages over translations by at most $r_0$ in each variable. As $|k'|\le Ce^{t+u}$, this changes $\mathcal X_{\sigma'}$ by at most $Cr_0e^{t+u}\le Ce^{t-2u}$. The averaged measures have densities $\mathbf A_0,\mathbf B_0,\mathbf C_0$ with
$$|\mathbf A_0(y)|\le\tfrac1{2r_0}\mathbb P(|\beta_2-y|\le r_0),\quad|\mathbf B_0(y,y')|\le\tfrac1{4r_0^2}\mathbb P(|\alpha_3-y|\le r_0)\mathbb P(|\beta_4-y'|\le r_0),\quad|\mathbf C_0(y)|\le\tfrac1{2r_0}\mathbb P(|\alpha_5-y|\le r_0),$$
so by Lemma 7.1(b) their $L^2$-norms are at most $e^{t/50}$. Since $k$ is even, by Lemma 8.4(ii) and Parseval
$$|\mathcal X_{\sigma'}|\le\int\!\!\int|k*\mathbf A_0(y_2)||\mathbf B_0(y_2,y_3)||k*\mathbf C_0(y_3)|+Ce^{t-2u}\le\|k*\mathbf A_0\|_2\|\mathbf B_0\|_{L^2(\mathbb T^2)}\|k*\mathbf C_0\|_2+Ce^{t-2u}\le C|\sigma'|^{-1}e^{t/10}+Ce^{t-2u}\le Ce^{t-u}.$$
Inserting this into (8.7) we get $|\mathbb E[w_0^2\mathbf 1h_u(\log|\Theta|)]|\le Ce^{t-u/2}$. *(The loss $e^{u/2}$ in the passage to the variable $\sigma'$ is beaten because there are two independent junctions, each of which gains $|\sigma'|^{-1/2}$.)* Summing over $u\ge u_--1$ and over the two signs $\varsigma$ we obtain in case (3c) at most $Ce^{t-u_-/2}\le Ce^{t+\frac32t_1-r/40}\le e^{-r/50}$.

Collecting (3a)–(3c), the left side of (8.5) is at most $\big(Ce^{-0.7r}+e^{-r/60}+e^{-r/50}\big)P_i(Q)^2\le e^{-r/65}P_i(Q)^2$. This proves (8.5). With Steps 1 and 2, $\mathcal Y_Q\le(e^{t_1-r/65}+\frac12e^{-r/70})P_i(Q)^2\le e^{-r/70}P_i(Q)^2$. This completes the proof of Lemma 8.3, of Proposition 6.2, and of Theorems 2 and 1. $\blacksquare$
## 9. Comments

**9.1 What is settled.** Theorem 1 gives the full statement in question: an absolute $\lambda_0>0$, all real $\lambda$ with $0<|\lambda|\le\lambda_0$, all energies, with $C(\lambda)=C|\lambda|^{-8/3}$. In particular all weaker statements (energies $|E|\le2-\gamma$; an exceptional set of $\lambda$; a logarithmic loss; a density in $L^q$, $q<\infty$) hold as well.

**9.2 What is not settled.** (a) No numerical value of $\lambda_0$ is given. The proof needs $C_1\lambda^{1/3}\le c_2/200$, where $c_2$ comes from Theorem B, and many inequalities of the type (6.2) which hold only for extremely small $\lambda$. (b) Nothing is said about $\lambda$ of order one. (c) Continuity or smoothness of the density of states is not proved; the decay obtained for the part of $\nu_q$ at the frequency $K=e^N$ is only $\exp(-(\log K)^{1/80})$. (d) The power $|\lambda|^{-8/3}$ is not claimed to be sharp. (e) Only the symmetric Bernoulli law is treated. The symmetry was used in 2.1 and in (2.2), (4.1).

**9.3 What is due to others.** (Versions as read by me.)

* *The question.* J. Bourgain, *An application of group expansion to the Anderson–Bernoulli model*, arXiv:1307.6867v1 (25 July 2013), writes in the introduction: "It is believed that in fact for $\lambda\to0$, $\mathcal N(E)$ becomes arbitrarily smooth and in particular $\frac{d\mathcal N(E)}{dE}$ is bounded for $|\lambda|$ small enough." The theorem of that paper gives $C^k$-smoothness on $]-2+\delta,2-\delta[$ for algebraic $\lambda$, $|\lambda|<\lambda_0(C,k)$, of degree less than $C$ with coefficients of the minimal polynomial at most $|\lambda|^{-C}$, having a conjugate of modulus at least $1$. Theorem 1 answers the second part of the quoted sentence (boundedness), without condition on $\lambda$ and including the band edges; the first part (smoothness) remains open.
* *Hölder bounds.* J. Bourgain, *On the Furstenberg measure and density of states for the Anderson–Bernoulli model at small disorder*, arXiv:1101.2148v1 (11 January 2011): for $\delta_0<|E|<2-\delta_0$ the integrated density of states is Hölder with an exponent tending to $1$ as $\lambda\to0$. E. Hart, B. Virág, arXiv:1506.06385v1 (21 June 2015), theorem in Section 1.2 ("The Result"), for bounded single-site laws of mean $0$ and variance $1$ and the coupling $\sigma$: Hölder exponent $1-460c_0^3\sigma/\gamma$ on $(-2+\gamma,-\gamma)\cup(\gamma,2-\gamma)$, where $c_0$ bounds the support. These results are not used.
* *Uniform non-amenability.* E. Breuillard, *Heights on $SL_2$ and free subgroups*. I read the author's version dated 20 November 2007 on his web page; the paper appeared in the volume *Geometry, Rigidity, and Group Actions* (Chicago, 2011), which I have not seen. Theorem B is Corollary 1.5 there. Corollary 1.11 of the same paper ("weak diophantine property") is a statement of the type of Lemma 3.5 for balls around the identity, with a threshold depending on the generators, deduced from the uniform Tits alternative by an effective Nullstellensatz. Lemma 3.5 is a version with arbitrary centres and an explicit threshold in $\lambda$; its proof is an elementary variant (resultants and Liouville's inequality) of that idea.
* *Reduction to one scale.* That absolute continuity of a Furstenberg measure follows from a summable bound for the part of the measure at frequency $e^N$ is the starting point of S. Kittle, *Absolutely continuous Furstenberg measures*, arXiv:2305.05757v4 (23 June 2025); I read only the abstract of that paper and the description in the next item.
* *Branching.* J. Paik, Y. Shmalo, *Absolute continuity of Furstenberg measures and barycentric subdivision*, arXiv:2612.37168v1 (22 December 2026), announce that the Furstenberg measure of a finitely supported, exponentially separated $\mu$ is absolutely continuous if the random walk entropy exceeds twice the Lyapunov exponent. The announcement gives an outline of the proof of this theorem and refers for the full proof to a preprint on Zenodo, which I did not open. The following ideas of Sections 7 and 8 are taken from this outline: to follow the information $V$ of a prefix with respect to cells in the group whose size is adapted to the scale $e^{-N}$; the "reverse information inequality", of which Proposition 7.4(c) is a version; to stop at the first prefix that branches; and to use the letters after it to convert the branching into a gain in $L^2$ by the Cauchy–Schwarz inequality and Plancherel's theorem. All proofs here are my own and complete. What is different: there is no separation hypothesis (visibility at a polynomial scale suffices, because the stages are geometric, $j_{i+1}=(1-\eta)j_i$, and start with only $N^{1/16}$ letters); the errors are $e^{O(t)}$ with $t=N^{1/64}$, since the regularity of $\nu_1$ at all scales $\ge e^{-N}$ is part of the induction; the correlation between the point $\alpha(H)$ and the size $\|H\|$ is removed by the two junction kernels of 8.4 instead of renewal or spectral gap theorems; everything is uniform in $\lambda$, $E$ and $q$; and the result is a bound in $L^2$ and $L^4$ instead of $L^1$.
* *Higher integrability from self-similarity* (Proposition 6.1): compare S. Kittle, C. Kogler, arXiv:2611.17277v1 (12 November 2026), where self-similarity and a reverse Hölder criterion are used to show that absolutely continuous self-similar measures have densities in some $L^p$, $p>1$. The proof of Proposition 6.1 is different and is given in full.
* *Spectral averaging* in the form of 2.5 is a variant of well known arguments; it is proved in full.

No theorem of an unrefereed preprint is used in the proof.

**9.4 Dependence on $\lambda$.** Powers of $1/\lambda$ are lost at each step and are always absorbed by (6.2), because the induction starts at $N_0=\lfloor\lambda^{-1/2000}\rfloor$. The final constant comes only from scales $\ge e^{-N_0}$ (Proposition 4.1) and from the change of coordinates ($\|S_E\|^2\le\lambda^{-2/3}$).

**9.5 Delicate steps** (a referee should look here first).

1. Lemma 3.5: the constants are uniform in $(\lambda,E)$, and the auxiliary parameter $\lambda_*$ must be different from $0$ (it is: $|\lambda-\lambda_*|<\lambda$).
2. Lemma 4.2, case II (energies near the band edge, $s$ small): the point must leave the zone where the noise vanishes before the matrices grow; this uses $s\ge\lambda^{2/3}$ in (4.3).
3. (6.9): the events $\{T_J=m\}$ for different $J$ are treated simultaneously, which gives $\sum_m\pi_m\lesssim e^{-k}$ up to powers of $k$ and $1/\lambda$; a union bound over $J$ would lose $e^{M-k}$. This is where the uniform large deviation estimate of Lemma 5.3 is needed.
4. Proposition 7.4(c): the coarse cells have the size $e^{-j_i+2a_i}$ (not $e^{-j_i+a_i}$), because of the conjugation by $G$ in (P2); the weight $e^{\ell(Z)-\ell(Q)}$ makes the number of possible predecessors bounded on each norm layer, and the only input on the random walk is the regularity of $\nu_1$ at the single point $-\beta(z)$.
5. Section 8: $H$ must be so short that the frequency $\tau\approx e^{j-b}$ in $\Xi$ stays below $e^N$ (then Step 1 uses only $\mathbf R(N)$), and so long that the linearisation errors are $\le e^{-N-0.07j}$; $b=0.96j$ does both. In $\mathcal K(x)$ the product $F_QH$ is compared with $Y_iH$, where $H$ is independent of $Y_i$ whatever $i^*$ is.
6. Lemma 8.3: after Mellin transform in $\log|\Theta|$ one loses $e^{u/2}$; one junction gains $e^{-u/2}$ and would not suffice; two independent junctions gain $e^{-u}$.

## 10. Sources, files opened, state of checking

**10.1 Sources.** *Quoted theorem (the only one that is not proved here and is not textbook material):* Theorem B = Corollary 1.5 of E. Breuillard, *Heights on $SL_2$ and free subgroups*, author's version of 20 November 2007 (https://www.imo.universite-paris-saclay.fr/~emmanuel.breuillard/GL2PaperQI8.pdf). Its hypotheses are: $d\ge2$, $F\subset GL_d(\mathbb C)$ finite, $1\in F$, $\langle F\rangle$ non-amenable, $\Gamma\supset F$ a countable subgroup of $GL_d(\mathbb C)$; it is used once, in Lemma 3.2, with $d=2$ and $F=\{1,v,v'\}$. The printed version was not seen.

*Textbook facts used without a reference:* the Tits alternative for linear groups in characteristic $0$; Jensen's formula and the elementary properties of Mahler's measure; Gauss' lemma and resultants; Liouville's inequality (proved in 3.5); van der Corput's lemma; the Azuma–Hoeffding inequality; Poisson's summation formula and Plancherel's theorem; strong resolvent convergence.

*Read, no theorem used:* arXiv:1101.2148v1 and arXiv:1307.6867v1 (Bourgain; complete); arXiv:2612.37168v1 (Paik–Shmalo announcement; complete; it is the source of the idea of Sections 7 and 8, see 9.3; the full papers on Zenodo to which it refers were not opened); arXiv:2611.17277v1 (Kittle–Kogler; complete); arXiv:1506.06385v1 (Hart–Virág; abstract and introduction); arXiv:0804.1395v1 (Breuillard, *A strong Tits alternative*; introduction and applications); arXiv:2305.05757v4 (Kittle; abstract only); arXiv:0911.3022v1 (Breuillard–Gamburd; only abstract and Theorem 2.2, in the excerpt of a web search). arXiv:1308.4562 was downloaded but not read. The only two web searches concerned Breuillard's theorem. I made no search of the literature for Theorem 1; what I read of the texts above does not contain it.

**10.2 Other files.** Of the project's working files, which are not public, the author opened only the general working rules, and no file on this problem. In the public repository the author read the problem cards p183, p263 and p311, the lines which mention p183 in the README, in the status files and in the git log, and the first 700 of the 813 lines of `papers/p311-gap-window-anderson-bernoulli.tex` (unrefereed, not used). So the proof was found without project notes on the question, but not without the literature in 10.1.

**10.3 State of checking.** I reread the whole text once, line by line, and found no gap. Four checking agents, which were given only this text (version of 30 December 2026, 04:19 UTC), were stopped before they had finished; their notes after a first pass report no fatal error, only small inaccuracies (the convention for $\|g\|=1$, "$\lambda$ small" in Lemma 5.1, a constant in the proof of Lemma 7.1), which are corrected. Nobody else has checked the proof.

*Numerical sanity checks (not part of the proof).* The identities (2.1)–(2.3) and (1.8) were confirmed in floating point. In Lemma 8.4(ii), $\sup_m|\hat k(m)|\,|\sigma'|^{1/2}\le1.95$ in all $15$ cases with $t\in\{2,4,6\}$ and $\sigma'\in\{1,10,\dots,10^4\}$. For Lemma 8.2(b), six random samples with $j=1000$ and $1500$ gave $|WHz-\widetilde X|=e^{-N-\theta j}$ with $\theta$ between $0.058$ and $0.075$; one of them lies below the exponent $0.07$ of the lemma, and in the nine samples with $j\le300$ the error was not always small (for $\lambda=0.2$, $E=1.99$ and $j=100,200$ it exceeded $e^{-N}$). This does not contradict the lemma, which assumes $t_1\le j/10^5$, but these sizes of $j$ are far from its range and the test is only a weak confirmation.
