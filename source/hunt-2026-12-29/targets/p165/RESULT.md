# P165 - Invariant dynamics of the defocusing NLS on the line beyond the quintic power

30 December 2026. Partial result: a new range of powers, 5 < p <= 21/4, also 1 < p < 3, and the limit is a measure preserving flow.

The proofs were generated using Grok Bot using Grok Build. They are unrefereed and have not been checked by a human. An independent AI agent audited this text (`AUDIT.md`:
Theorems A, B, C and D valid). The additions proposed there as F1 to F6 are made in this version; nothing else was changed.

*Added on 30 December 2026.* `RESULT-LARGER-P.md` in this folder continues this note: convergence, uniqueness and the flow for all powers 1 < p <= 6, and this flow is the only invariant dynamics. It uses lemmas of this note, but not Theorem B.

*Added on 30 December 2026.* The paper `papers/p165-gibbs-dynamics-nls-line.pdf` contains these proofs in more detail. It also corrects the credit: Bourgain's paper of 2000 (Comm. Math. Phys. 210, 605-620), which was not read when this note was written, proves uniqueness and continuous dependence for all powers 1 < p <= 3, not only for p = 3. So for 1 < p < 3 only the rate in Theorem A is new, and no novelty is claimed for Theorem D if p <= 3. Section 8 below says more than that and is superseded by Section 1.4 of the paper.

BS = B. Bringmann, G. Staffilani, *Invariant Gibbs measures for the one-dimensional quintic nonlinear Schroedinger equation in
infinite volume*, arXiv:2505.22478v2 (22 Dec 2026). All references "BS ..." are to this version, read in full from the PDF.

---

## 0. Statements

**Setting (as in BS).** For $L\in 2^{\mathbb N_0}$ let $\mathbb T_L=\mathbb R/2\pi L\mathbb Z$, $\mathbb Z_L=L^{-1}\mathbb Z$, let $g_L$ be the law of
$\varphi=(2\pi L)^{-1/2}\sum_{n\in\mathbb Z_L}\langle n\rangle^{-1}g_n e^{inx}$ with $g_n$ independent standard complex Gaussians (real and
imaginary parts independent with variance 1), $\langle n\rangle^2=1+n^2$, and let
$d\mu_L=Z_L^{-1}\exp(-\frac1{p+1}\int_{\mathbb T_L}|\varphi|^{p+1}dx)\,dg_L$. $\mu$ is the weak limit of $\mu_L$ (BS Lemma 3.15). The equation is
$$ i\partial_tu+\partial_x^2u=|u|^{p-1}u. \tag{NLS}$$
"Solution" always means: a continuous function that solves (NLS) in the sense of space-time distributions. $u_L$ is the global
$2\pi L$-periodic solution with $u_L(0)=\varphi_L$, $\mathrm{Law}(\varphi_L)=\mu_L$. It exists almost surely, is unique, and $\mathrm{Law}(u_L(t))=\mu_L$ for all $t$
(Lemma 0 below).

**Theorem A.** *Let $1<p\le 21/4$. Let $\varphi_L,\varphi$ ($L\in2^{\mathbb N_0}$) be random continuous functions on one probability space with
$\mathrm{Law}(\varphi_L)=\mu_L$, $\mathrm{Law}(\varphi)=\mu$ and, for some $C\ge1,\eta>0$ and all $L$,*
$$ \mathbb P\big(\|\varphi-\varphi_L\|_{C^0([-L^\eta,L^\eta])}>L^{-\eta}\big)\le CL^{-\eta}. \tag{0.1}$$
*Then there is a random continuous function $u:\mathbb R\times\mathbb R\to\mathbb C$ such that for all $T\ge1$, $0\le\alpha<\frac12$ there are $C',\eta'>0$, depending only on
$p,\alpha,C,\eta,T$, with*
$$ \mathbb P\big(\|u-u_L\|_{C^0_tC^\alpha_x([-T,T]\times[-L^{\eta'},L^{\eta'}])}>L^{-\eta'}\big)\le C'L^{-\eta'}\qquad(L\in2^{\mathbb N_0}). \tag{0.2}$$
*In particular, almost surely $u_L\to u$ in $C^0_tC^\alpha_x([-T,T]\times I)$ for all $T$, $\alpha<\frac12$ and all compact intervals $I$. Almost surely
$u$ is a solution of (NLS) with $u(0)=\varphi$, and $\mathrm{Law}(u(t))=\mu$ for all $t\in\mathbb R$.*

For $3\le p\le5$ this is BS Theorem 1.1. The range $5<p\le 21/4$ is the main point. (BS exclude $1<p<3$ only "to avoid technical difficulties"; here these powers only need the Hoelder exponent $\gamma=\min(1,p-1)$ in Section 4.)
Couplings with (0.1) exist for every $p>1$ (BS Prop. 3.12).
The time $T$ is arbitrary, and it does not shrink.

The new ingredient is an estimate for *one* solution. Write $\Lambda=\log R$. The maximum of $|u_L|^{p-1}$ over $|x|\le R$ at a fixed time is at most of
order $\Lambda^{g}$, $g=\frac{2(p-1)}{p+3}$ (BS Theorem 1.3), and $g>1$ exactly for $p>5$; this is why the Gronwall argument of BS stops at $p=5$. The
next theorem says that the maximum over a long interval of space, *averaged over a short time*, is smaller than $\Lambda^{1}$.

**Theorem B.** *Let $5\le p\le 21/4$ and $T\ge1$. There are $C,R_0$, depending only on $p,T$, such that for all dyadic $R\ge R_0$ and all $L\in2^{\mathbb N_0}$,
$L\ge 4R^2$, the following holds with probability at least $1-CR^{-10}$: for every interval $J\subset[0,T]$ with $|J|\le(\log R)^{-3/4}$ and every
$x_0\in[-2R^2,2R^2]$,*
$$ \int_J\ \sup_{|x-x_0|\le \exp((\log R)^{1/4})}|u_L(t,x)|^{p-1}\,dt\ \le\ (\log R)^{-3/4}\,(\log R)^{1-\frac1{1000}} . \tag{0.3}$$

**Theorem C (criterion, all $p>1$).** *Let $p>1$. Suppose that for every $T\ge1$ there are $R_T\ge1$ and functions $\theta(R)\in(0,1]$, $D_0(R)\in[1,R]$, $\Gamma_0(R)\geq 0$ of the dyadic numbers $R\ge R_T$ with*
$$\frac{\log D_0}{\log\log R}\to\infty,\qquad \frac{\Gamma_0}{\log D_0}\to0,\qquad \frac{1+\Gamma_0}{\theta\log R}\to0\qquad(R\to\infty), \tag{0.4}$$
*and numbers $C_T,c_T>0$ such that for all dyadic $R\ge R_T$ and all $L\in2^{\mathbb N_0}$, $L\ge4R^2$, with probability at least $1-C_TR^{-c_T}$,*
$$\int_J\sup_{|x-x_0|\le D_0}|u_L|^{p-1}dt\le\Gamma_0\quad\text{for all intervals }J\subset[0,T],\ |J|\le\theta,\ \text{and all }|x_0|\le2R^2. \tag{0.5}$$
*Then the conclusion of Theorem A holds for this $p$, where $C',\eta'$ may depend also on the functions $\theta,D_0,\Gamma_0$ and on $C_T,c_T,R_T$.*

Theorem B gives (0.5) with $\theta=\Lambda^{-3/4}$, $D_0=\exp(\Lambda^{1/4})$, $\Gamma_0=\Lambda^{\frac14-\frac1{1000}}$, and (0.4) holds. So Theorems B and C give
Theorem A for $5\le p\le 21/4$. For $1<p<5$ the bound of BS for the maximum gives (0.5) (see Section 5).

**Theorem D (uniqueness of the limit; the limit is a measure preserving flow).** For $p>1$ and $\kappa\in(0,\frac14)$ let $\delta_p=\frac1{1000}\min(1,p-1)$ and let $\mathcal X_{p,\kappa}$ be the set of all $u\in C(\mathbb R\times\mathbb R;\mathbb C)$ such that
for every $T\ge1$ there are $A\ge1$ and a dyadic $R_1\ge4$ with the following properties.

* (X1) For $t,t'\in[-T,T]$, $x,y\in\mathbb R$, $|x-y|\le1$, $|t-t'|\le1$: $|u(t,x)|\le A\log(2+|x|)^{\frac12}$,
  $|u(t,x)-u(t,y)|\le A\log(2+|x|)^{\frac12}|x-y|^{\frac12-\delta_p}$ and $|u(t,x)-u(t',x)|\le A\log(2+|x|)^{\frac12}|t-t'|^{\frac15}$.
* (X2) For all dyadic $R\ge R_1$, all intervals $J\subset[-T,T]$ with $|J|\le(\log R)^{-3/4}$ and all $|x_0|\le2R^2$:
  $\displaystyle\int_J\sup_{|x-x_0|\le\exp((\log R)^{1/4})}|u(t,x)|^{p-1}dt\le(\log R)^{\frac14-\kappa}$.

*(D1) Let $p>1$ and $\kappa\in(0,\frac14)$. If $u_1,u_2\in\mathcal X_{p,\kappa}$ are solutions of (NLS) and $u_1(t_0)=u_2(t_0)$ for some $t_0\in\mathbb R$, then $u_1=u_2$.*

*Now let $1<p\le\frac{21}4$, and put $\kappa_p=\frac1{1000}$ if $p\ge5$, $\kappa_p=\min\{\frac1{1000},\frac{5-p}{2(p+3)}\}$ if $p<5$, $\mathcal X=\mathcal X_{p,\kappa_p}$. Then:*

* *(D2) There are a Borel set $\Sigma\subset C(\mathbb R;\mathbb C)$ with $\mu(\Sigma)=1$ and maps $S_t:\Sigma\to\Sigma$, $t\in\mathbb R$, such that $S_t\varphi$ is Borel in $\varphi$ and continuous in $t$ (hence jointly Borel), $S_0=\mathrm{id}$, $S_{t+s}=S_t\circ S_s$,
  $\mu(S_t^{-1}(E))=\mu(E)$ for all Borel $E\subset\Sigma$, and for each $\varphi\in\Sigma$ the function $(t,x)\mapsto(S_t\varphi)(x)$ is a solution of (NLS) in $\mathcal X$ (and by (D1) the only
  one with data $\varphi$ at $t=0$).*
* *(D3) For every coupling as in Theorem A the limit is $u(t)=S_t\varphi$ for all $t\in\mathbb R$, almost surely.*

So the limit of the periodic solutions depends only on $\varphi$, not on the coupling, and the limit dynamics are a measure preserving flow on
$(\Sigma,\mu)$, $\mu(\Sigma)=1$. (BS prove $\mathrm{Law}(u(t))=\mu$ for the limit; they do not discuss uniqueness of the limit in a class of functions or the flow property. See Section 8 for $p=3$.)

**Idea.** (1) The difference $w=u_L-u_{L/2}$ solves $iw_t+w_{xx}=aw+b\bar w$ with $a$ real. Only $b\bar w$ produces growth, and only at low frequency
(at high frequency it is non-resonant). A weight $e^{-\int\Theta dt}$, where $\Theta\ge2|b|$ varies in $x$ only at the scale $D_0$, absorbs the growth;
the price is $\exp(C(1+\Gamma_0)/\theta)$ per unit time instead of $\exp(\sup|b|)$. (2) For one solution: with probability $1-CR^{-10}$, at
all times the energy of any family of not too many cells is at most $C\Lambda$ (exponential moments by Brascamp-Lieb). A peak
with $|u|^{p-1}\gtrsim\Lambda^{1-}$ carries energy $\Lambda^{1/g-}$ and lives at least a certain time, so that during $J$ only few cells
of length $\ell=\Lambda^{-1/3}$ see such a peak. In each of these cells a localized interaction Morawetz estimate shows that the peaks are present
only during a small part of $J$.

**Conventions.** $C,c>0$ denote constants that may change from line to line and depend only on $p,T,\delta$ (and on $A_0$, which depends on these). "$R$ large" means
$R\ge R_0(p,T,\delta)$. $\Lambda=\log R$, $\mathcal L(x)=\log(R+|x|)$. $P_{\le N}$, $P_N$, $P_{>N}=1-P_{\le N}$ ($N$ dyadic) are the Littlewood-Paley operators of
BS (2.3)-(2.4): $P_{\le N}$ has symbol $\rho(\xi/N)$, $\rho\in C_c^\infty$ even, $0\le\rho\le1$, $\rho=1$ on $[-1,1]$, $\rho=0$ outside $[-\frac98,\frac98]$; $P_N=P_{\le N}-P_{\le N/2}$ for $N\ge2$, $P_1=P_{\le1}$. The kernel
$k_N$ of $P_{\le N}$ satisfies $|\partial_z^jk_N(z)|\le C_{D,j}N^{1+j}(1+N|z|)^{-D}$ for all $D$. We use freely that $\mathcal L(y)\le C\Lambda(1+|x-y|)$ if $|x|\le 4R^2$.

---

## 1. What is quoted; the periodic flow

(Q1) *BS Prop. 4.1* ($p>1$). For $T\ge1$, $R\ge10$, $\lambda>0$, $L\ge10$:
$\mathbb P\big(\|u_L\|_{C^0([-T,T]\times[-R,R])}>C(\log(T+R)+\lambda)^{\frac2{p+3}}+C(TR)^{-20}\lambda^{\frac12}\big)\le Ce^{-c\lambda}$.

(Q2) *BS Prop. 4.2* ($p>1$; $\alpha,\beta\in[0,1)$, $2\alpha+\beta<\frac12$). For $T\ge1$, $R\ge10$, $\lambda>0$, $L\ge10$:
$\mathbb P(\|u_L\|_{C^\alpha_tC^\beta_x([-T,T]\times[-R,R])}>C(\log(T+R)+\lambda)^{\frac12})\le Ce^{-c\lambda}$.

(Q3) *Brascamp-Lieb, BS Lemma 3.9* (from Brascamp-Lieb 1976, Thm 5.1). Let $A$ be a positive definite $n\times n$ matrix, $W:\mathbb R^n\to\mathbb R$ even and convex,
$d\nu\propto e^{-\langle\phi,A\phi\rangle-W(\phi)}d\phi$, $d\gamma\propto e^{-\langle\phi,A\phi\rangle}d\phi$. Then $\int|f|^qd\nu\le\int|f|^qd\gamma$ for all linear $f:\mathbb R^n\to\mathbb R$ and $q\ge1$.

(Q4) The measures $\mu_L$ have a weak limit $\mu$ on $C(\mathbb R)$ (locally uniform topology) (*BS Lemma 3.15*), and couplings with (0.1) exist (*BS Prop. 3.12*); both for $p>1$.

BS use for all $p>1$ that the $2\pi L$-periodic problem is globally well-posed for $\mu_L$-almost all data and that $\mu_L$ is invariant, with a reference to Bourgain (1994). Since the new powers are not
odd integers, here is a proof that covers all $p>1$.

**Lemma 0 (periodic flow).** *Let $p>1$ and $L\in2^{\mathbb N_0}$. (a) For $T>0$ and $\varphi\in C(\mathbb T_L)$ there is at most one solution $u\in C([-T,T]\times\mathbb T_L)$ of (NLS) with $u(0)=\varphi$.
(b) For $\mu_L$-almost every $\varphi$ there is a solution $u\in C(\mathbb R\times\mathbb T_L)$ with $u(0)=\varphi$, and if $\mathrm{Law}(\varphi)=\mu_L$, then $\mathrm{Law}(u(t))=\mu_L$ for all $t\in\mathbb R$.*

*Proof.* Let $f_p(z)=|z|^{p-1}z$; it is $C^1$ and $|f_p(z_1)-f_p(z_2)|\le p(|z_1|+|z_2|)^{p-1}|z_1-z_2|$. Constants in this proof may depend on $p,L,T$.

(a) Each Fourier coefficient of a solution is $C^1$ in $t$ and solves $i\partial_t\hat u(t,n)-n^2\hat u(t,n)=\widehat{f_p(u)}(t,n)$. So Duhamel's formula holds and
$\|(u_1-u_2)(t)\|_{L^2}\le C\sup(|u_1|+|u_2|)^{p-1}\big|\int_0^t\|(u_1-u_2)(s)\|_{L^2}ds\big|$; use Gronwall's inequality.

(b) *Galerkin flow.* Let $\Pi_M$ be the projection to the frequencies $|n|\le M$ and $\mathcal F_M$ its range. The equation $iv_t+v_{xx}=\Pi_Mf_p(v)$ on $\mathcal F_M$ is a Hamiltonian ODE with a $C^1$ vector field
and Hamiltonian $H(v)=\frac12\int|v_x|^2+\frac1{p+1}\int|v|^{p+1}$. It conserves $H$ and $\int|v|^2$, so the flow is global, and by Liouville's theorem it preserves the measure
$$d\mu^{(M)}\propto\exp\Big(-\tfrac12\int|v|^2-H(v)\Big)dv\quad\text{on }\mathcal F_M .$$
Let $\varphi\sim g_L$, $\mathsf P(\varphi)=\frac1{p+1}\int|\varphi|^{p+1}$, $\rho_M=e^{-\mathsf P(\Pi_M\varphi)}\in(0,1]$, $Z_M=\mathbb E\rho_M$. The law of $\Pi_M\varphi$ on $\mathcal F_M$ is $\propto\exp(-\frac12\int(|v|^2+|v_x|^2))dv$, so $\mu^{(M)}$ is the law of $\Pi_M\varphi$ under $Z_M^{-1}\rho_M\,d\mathbb P$.
As $\Pi_M\varphi\to\varphi$ in $L^{p+1}(\mathbb T_L)$ in probability, $\rho_M\to\rho:=e^{-\mathsf P(\varphi)}>0$ in probability and $Z_M\to Z:=\mathbb E\rho>0$. Let $v^{(M)}$ be the solution with $v^{(M)}(0)=\Pi_M\varphi$.

*Uniform bounds.* Let $r=48$, $\kappa=\frac1{50}$, let $v$ be the solution with $\mathrm{Law}(v(0))=\mu^{(M)}$, and $N\ge1$ dyadic. By invariance, (Q3) and the Gaussian computation $\mathbb E|P_N\varphi(x)|^2\le CN^{-1}$, for all $t,x$
$$\mathbb E|P_Nv(t,x)|^r\le CN^{-\frac r2},\qquad\mathbb E|\partial_x^2P_Nv(t,x)|^r\le CN^{\frac{3r}2},\qquad\mathbb E|v(t,x)|^{pr}\le C .$$
$\Pi_M$ and $P_N$ are bounded on $L^r(\mathbb T_L)$ uniformly in $M,N$. So $\partial_tP_Nv=i\partial_x^2P_Nv-iP_N\Pi_Mf_p(v)$ gives $\mathbb E\int_{-T}^T\!\int_{\mathbb T_L}|\partial_tP_Nv|^rdxdt\le CN^{\frac{3r}2}$. For fixed $x$ put
$m_x=\sup_{|t|\le T}|P_Nv(t,x)|$ and $d_x=(\int_{-T}^T|\partial_tP_Nv(t,x)|^rdt)^{1/r}$. Then $m_x^r\le C\int|P_Nv(t,x)|^rdt+C(\int|P_Nv(t,x)|^rdt)^{\frac{r-1}r}d_x$, so $\mathbb E\int m_x^rdx\le CN^{-\frac r2+2}$; and
$|P_Nv(t,x)-P_Nv(t',x)|\le\min(2m_x,|t-t'|^{1-\frac1r}d_x)\le C|t-t'|^{\kappa}m_x^{1-\kappa'}d_x^{\kappa'}$ with $\kappa'=\kappa/(1-\frac1r)<\frac1{48}$. By Hoelder's inequality the $C^\kappa$ norm in $t$ of $P_Nv(\cdot,x)$ has an $r$-th moment, integrated over $x$, of size at most
$CN^{(-\frac r2+2)(1-\kappa')+\frac{3r}2\kappa'}\le CN^{-\frac r2+4}$. Since $P_Nv=P_{\le4N}P_Nv$ and the kernel of $P_{\le4N}$ has norm $\le CN^{\frac1r}$ in $L^{r/(r-1)}$, we get
$\mathbb E\|P_Nv\|^r_{C^\kappa_tC^0_x([-T,T]\times\mathbb T_L)}\le CN^{-\frac r2+5}$. With $r=48$ the $r$-th root is $\le CN^{-\frac13}$, and $\|P_Nv\|_{C^0_tC^\kappa_x}\le CN^\kappa\|P_Nv\|_{C^0_{t,x}}$. Summing over $N$,
$$\sup_M\mathbb E\,[v]_*^r<\infty,\qquad[v]_*:=\|v\|_{C^\kappa_tC^0_x([-T,T]\times\mathbb T_L)}+\|v\|_{C^0_tC^\kappa_x([-T,T]\times\mathbb T_L)} .$$
Going back to $\varphi\sim g_L$: for $\epsilon,B>0$, $\mathbb P([v^{(M)}]_*>B)\le\mathbb P(\rho_M<\epsilon)+\epsilon^{-1}\mathbb E[\rho_M1_{[v^{(M)}]_*>B}]\le\mathbb P(\rho_M<\epsilon)+C\epsilon^{-1}B^{-r}$, so $\lim_{B\to\infty}\limsup_{M\to\infty}\mathbb P([v^{(M)}]_*>B)=0$.

*Convergence.* Let $M<M'$, $v=v^{(M)}$, $v'=v^{(M')}$ and assume $[v]_*,[v']_*\le B$. Then
$i(v-v')_t+(v-v')_{xx}=\Pi_{M'}(f_p(v)-f_p(v'))-(\Pi_{M'}-\Pi_M)f_p(v)$. As $\|f_p(v(t))\|_{C^\kappa}\le C_B$, we have $\|(1-\Pi_M)f_p(v(t))\|_{L^2}\le C_BM^{-\kappa/2}$, and Duhamel and Gronwall give
$$\sup_{|t|\le T}\|(v-v')(t)\|_{L^2}\le e^{C_BT}\big(\|(1-\Pi_M)\varphi\|_{L^2}+C_BTM^{-\kappa/2}\big).$$
A function that is small in $L^2(\mathbb T_L)$ and bounded in $C^\kappa$ is small in $C^0$. So $v^{(M)}$ is Cauchy in probability in $C([-T,T]\times\mathbb T_L)$, for each $T\in\mathbb N$, and along a subsequence $M_j$ it converges almost surely in all these
spaces to some $u\in C(\mathbb R\times\mathbb T_L)$. Then $u(0)=\varphi$, and $\Pi_{M_j}f_p(v^{(M_j)})\to f_p(u)$ in $C^0_tL^2_x$, so $u$ is a solution. This holds $g_L$-almost surely, hence $\mu_L$-almost surely.

*Invariance.* Let $\Phi:C(\mathbb T_L)\to\mathbb R$ be bounded and continuous. Invariance of $\mu^{(M)}$ means $\mathbb E[\rho_M\Phi(v^{(M)}(t))]=\mathbb E[\rho_M\Phi(\Pi_M\varphi)]$. For $M=M_j\to\infty$ dominated convergence gives
$\mathbb E[\rho\,\Phi(u(t))]=\mathbb E[\rho\,\Phi(\varphi)]$, i.e. $\int\Phi(u(t))d\mu_L=\int\Phi d\mu_L$. $\square$

*Remark.* The solution in (b) is an almost sure limit of continuous functions of $\varphi$. So $u=S(\varphi)$ with a Borel map $S$ on a Borel set of full $\mu_L$-measure. If $\mathrm{Law}(\varphi)=\mu_L$, then (a) and (b) give
$u(t_0+\cdot)=S(u(t_0))$ almost surely. Hence the law of the process $u$ is invariant under translations in time, as used in BS, Section 4.

---

## 2. The good event

Fix $p\in[5,\frac{21}4]$, $T\ge1$, $0<\delta\le\frac1{1000}$. $R$ is a large dyadic number, $L'\in2^{\mathbb N_0}$ with $L'\ge4R^2$, and $u$ is a $2\pi L'$-periodic solution with
$\mathrm{Law}(u(0))=\mu_{L'}$. Note $[-4R^2,4R^2]\subset(-\pi L',\pi L')$. **Parameters:**
$$\theta=\Lambda^{-3/4},\quad \ell=\Lambda^{-1/3},\quad K\in2^{\mathbb N}\cap(\tfrac12\Lambda^{7/10},\Lambda^{7/10}],\quad n_*=\lfloor\Lambda^{3/5}\rfloor,\quad D_0=\exp(\Lambda^{1/4}).$$
A *cell* is an interval $c=[m\ell,(m+1)\ell)$, $m\in\mathbb Z$; $c^*=[(m-1)\ell,(m+2)\ell)$, $c^{**}=[(m-2)\ell,(m+3)\ell)$. For a cell $c$ put
$$Y_c(t)=\int_{c^{**}}\Big(|\partial_xP_{\le K}u|^2+K^2|P_{>K}u|^2+|u|^{p+1}\Big)(t,x)\,dx .$$

**Lemma 1 (exponential moments).** *Let $p>1$. There are $\beta_0\in(0,1)$, $C_1$, depending only on $p$, such that for all $L'\ge1$ dyadic, $K\ge1$ dyadic and measurable
$\chi:\mathbb T_{L'}\to[0,1]$,*
$$\mathbb E_{\mu_{L'}}\exp(\beta_0Q)\le\exp(C_1K|\{\chi\ne0\}|),\qquad Q(\varphi)=\int_{\mathbb T_{L'}}\chi\big(|\partial_xP_{\le K}\varphi|^2+K^2|P_{>K}\varphi|^2+|\varphi|^{p+1}\big)dx .$$

*Proof.* Let $\beta_0=\min(\frac18,\frac1{2(p+1)})$. Let $\Pi_M$, $\mathcal F_M$ and $\mu^{(M)}$ be as in the proof of Lemma 0 (with $L=L'$). With $q(\varphi)=\int_{\mathbb T_{L'}}(|\varphi|^2+|\varphi_x|^2)dx$ the law of
$\Pi_M\varphi$, $\varphi\sim g_{L'}$, on $\mathcal F_M$ is $\propto e^{-q/2}d\varphi$, and $d\mu^{(M)}\propto\exp(-\frac12q-\frac1{p+1}\int|\varphi|^{p+1})d\varphi$. For $0\le s\le\beta_0$ let $d\nu_s\propto e^{sQ}d\mu^{(M)}$. Then $d\nu_s\propto e^{-\frac14q-W_s}d\varphi$ with
$$W_s=\Big[\tfrac14q-s\int\chi(|\partial_xP_{\le K}\varphi|^2+K^2|P_{>K}\varphi|^2)\Big]+\int\big(\tfrac1{p+1}-s\chi\big)|\varphi|^{p+1}.$$
The bracket is a quadratic form. The symbol of $P_{>K}$ vanishes for $|\xi|\le K$, so with $m=\rho(\xi/K)\in[0,1]$, $\xi^2m^2+K^2(1-m)^2\le\xi^2(m^2+(1-m)^2)\le\xi^2$; hence the bracket is
$\ge(\frac14-s)\int|\varphi_x|^2\ge0$, and it is convex and even. The second term is convex and even since $s\chi\le\frac1{p+1}$. By (Q3), for every real linear functional $f$ on
$\mathcal F_M$, $\mathbb E_{\nu_s}|f|^{r}\le\mathbb E_{\gamma}|f|^{r}$, $r\ge1$, where $\gamma\propto e^{-q/4}d\varphi$ is the law of $\sqrt2\,\Pi_M\varphi$, $\varphi\sim g_{L'}$. Apply this to the real and
imaginary parts of $\partial_xP_{\le K}\varphi(x)$, $P_{>K}\varphi(x)$ and $\varphi(x)$. Under $\gamma$,
$\mathbb E|\partial_xP_{\le K}\varphi(x)|^2\le\frac{C}{L'}\#\{n\in\mathbb Z_{L'}:|n|\le\frac98K\}\le CK$, $K^2\mathbb E|P_{>K}\varphi(x)|^2\le\frac{CK^2}{L'}\sum_{|n|\ge K}n^{-2}\le CK$ and $\mathbb E|\varphi(x)|^{p+1}\le C$.
So $\mathbb E_{\nu_s}Q\le CK|\{\chi\neq0\}|$ and
$$\log\mathbb E_{\mu^{(M)}}e^{\beta_0Q}=\int_0^{\beta_0}\mathbb E_{\nu_s}[Q]\,ds\le CK|\{\chi\ne0\}| .$$
Let $M\to\infty$. Under $g_{L'}$, $\Pi_M\varphi\to\varphi$ in $L^2\cap L^{p+1}(\mathbb T_{L'})$ in probability, so almost surely along a subsequence, and then $Q(\Pi_M\varphi)\to Q(\varphi)$ (for $M\ge2K$,
$P_{\le K}\Pi_M=P_{\le K}$). Now
$\mathbb E_{\mu^{(M)}}e^{\beta_0Q}=\mathbb E_{g_{L'}}[e^{\beta_0Q(\Pi_M\varphi)-\frac1{p+1}\int|\Pi_M\varphi|^{p+1}}]/\mathbb E_{g_{L'}}[e^{-\frac1{p+1}\int|\Pi_M\varphi|^{p+1}}]$; use Fatou's lemma in the numerator and dominated convergence in the
denominator. $\square$

**Definition (good event $\mathcal G_R(u)$).** $\mathcal G_R(u)$ is the event that the following three statements hold.

* (G1) $|u(t,x)|\le A_0\mathcal L(x)^{\frac2{p+3}}$ for all $(t,x)\in[0,T]\times\mathbb R$.
* (G2) For $t,t'\in[0,T]$, $x,y\in\mathbb R$, $|x-y|\le1$, $|t-t'|\le1$: $|u(t,x)-u(t,y)|\le A_0\mathcal L(x)^{\frac12}|x-y|^{\frac12-\delta}$, $|u(t,x)-u(t',x)|\le A_0\mathcal L(x)^{\frac12}|t-t'|^{\frac15}$.
* (G3) For all $t\in[0,T]$, all $x_0\in[-2R^2,2R^2]$ and every set $\mathcal C$ of at most $n_*$ cells contained in $[x_0-2D_0,x_0+2D_0]$: $\ \sum_{c\in\mathcal C}Y_c(t)\le A_0\Lambda$.

(G1), (G2) make sense for all $p>1$; (G3) is used only in Section 3. These events, and those in (0.3), (0.5), are measurable: each of the
conditions is a closed condition on $u\in C([0,T]\times\mathbb T_{L'})$. (G1) and (G2) imply for all $t\in[0,T]$, $x\in\mathbb R$ and dyadic $N\ge1$
$$|P_{>N}u(t,x)|\le CN^{-\frac12+\delta}\mathcal L(x)^{\frac12}: \tag{2.1}$$
since $\int k_N=1$, $P_{>N}u(x)=\int k_N(z)(u(x)-u(x-z))dz$; for $|z|\le1$ use (G2), for $|z|>1$ use $|u(x)|+|u(x-z)|\le C\mathcal L(x)^{\frac12}(1+|z|)$ and $|k_N(z)|\le CN(1+N|z|)^{-4}$.

**Lemma 2.** *Let $p>1$. If $A_0=A_0(p,T,\delta)$ is large enough, then (G1) and (G2) hold with probability at least $1-CR^{-10}$ for all large $R$, for every $2\pi L'$-periodic solution $u$ with $\mathrm{Law}(u(0))=\mu_{L'}$, $L'\ge 4R^2$. If
$p\in[5,\frac{21}4]$, then also $\mathbb P(\mathcal G_R(u))\ge1-CR^{-10}$.*

*Proof.* For (G1), (G2) apply (Q1), and (Q2) with $(\alpha,\beta)=(\frac15,0)$ and $(0,\frac12-\delta)$, on $[-T-1,T+1]\times[-2^kR,2^kR]$ with $\lambda=C'\log(2^kR)$, $k\ge0$, and sum over $k$; note $\log(T+1+2^kR)\le2\log(2^kR)$ and
$\log(2^{k}R)\le2\mathcal L(x)$ if $|x|\ge2^{k-1}R$ or $k=0$. For (G2) use the box with $k+1$ in place of $k$; it contains $x$ and $y$, and $\log(2^{k+1}R)\le2\log(2^kR)$. For (G3), fix first $t$ and $\mathcal C$, and let $\chi$ be the indicator of $\bigcup_{c\in\mathcal C}c^{**}\subset[-3R^2,3R^2]$, a set of measure $\le5\ell n_*$. Every point is in at most 5 of
the $c^{**}$, so $\sum_{\mathcal C}Y_c(t)\le5Q(u(t))$. As $\mathrm{Law}(u(t))=\mu_{L'}$, Lemma 1 gives
$$\mathbb P\Big(\sum_{c\in\mathcal C}Y_c(t)>\tfrac12A_0\Lambda\Big)\le\exp\Big(5C_1K\ell n_*-\tfrac{\beta_0A_0}{10}\Lambda\Big)\le\exp\Big(\Lambda-\tfrac{\beta_0A_0}{10}\Lambda\Big),$$
because $K\ell n_*\le\Lambda^{\frac7{10}-\frac13+\frac35}=\Lambda^{\frac{29}{30}}$. Union bound: every window $[x_0-2D_0,x_0+2D_0]$ is contained in a window $[jD_0-3D_0,jD_0+3D_0]$, $j\in\mathbb Z$, $|jD_0|\le2R^2+D_0$; there are at most $7R^2$ of them, each contains at most
$6D_0/\ell$ cells, hence at most $(6D_0/\ell+1)^{n_*}\le\exp(2\Lambda^{\frac35+\frac14})\le R$ sets $\mathcal C$; and we let $t$ run through the at most $TR^{200}+1$ points of $[0,T]\cap R^{-200}\mathbb Z$. If $A_0$ is large, (G3) with $\frac12A_0$ holds for all these times
with probability $\ge1-R^{-20}$. For arbitrary $t$, take a grid point $t'$ with $|t-t'|\le R^{-200}$. By (G2), $|u(t,x)-u(t',x)|\le A_0\mathcal L(x)^{1/2}R^{-40}$, so $\partial_xP_{\le K}u$, $KP_{>K}u$, $u$ change on $[-3R^2,3R^2]$ by at most $CK\Lambda R^{-40}$, while
they are bounded by $CK\Lambda$ there; so $|Y_c(t)-Y_c(t')|\le R^{-30}$ and the sum changes by at most 1. $\square$

---

## 3. One solution: proof of Theorem B

Throughout this section $p\in[5,\frac{21}4]$, we are on $\mathcal G_R(u)$, $v:=P_{\le K}u$, $V_1:=\Lambda^{1-\frac2{1000}}$, $A_1:=V_1^{1/(p-1)}$, $g=\frac{2(p-1)}{p+3}$. A quantity is $O(\Lambda^{-\infty})$ if it is $\le C_m\Lambda^{-m}$ for all $m$.
Since $K\ell\ge\frac12\Lambda^{11/30}$, for $x\in c^*\subset[-3R^2,3R^2]$ and $|f(y)|\le C\mathcal L(y)^C$ the part $|x-y|\ge\ell$ of $\int k_K(x-y)f(y)dy$ is $O(\Lambda^{-\infty})$; the same is true for the kernels $\partial_zk_K$, $|z|\,|k_K(z)|$ ("tails").
This is used for $f$ among $u,v,v_x$ and products of their powers; note $|v|\le C\mathcal L$, $|v_x|\le CK\mathcal L$ on $[0,T]\times\mathbb R$, and $K\le\mathcal L$.

**Lemma 3.** *$v$ solves $iv_t+v_{xx}=|v|^{p-1}v+F$ with $F=P_{\le K}(|u|^{p-1}u)-|v|^{p-1}v$. For $t\in[0,T]$ and cells $c$ with $c^{**}\subset[-3R^2,3R^2]$:*

(a) $\int_{c^*}(|v_x|^2+|v|^{p+1})dx\le C\,Y_c+O(\Lambda^{-\infty})$;
(b) $\|F\|_{L^2(c^*)}\le C\Lambda^gK^{-1}Y_c^{1/2}+O(\Lambda^{-\infty})$;
(c) $|v_t|\le L_1:=C_1'\Lambda^{l_1}$ *on* $[0,T]\times[-3R^2,3R^2]$, *where* $l_1:=\frac12+\frac7{10}(\frac32+\delta)$ *and* $C_1'\ge1$ *is a constant;*
(d) $|u-v|\le C\Lambda^{\frac12}K^{-\frac12+\delta}\le A_1$ *on* $[0,T]\times[-3R^2,3R^2]$.

*Proof.* The equation is clear; $v$ is smooth in $x$ and $v,v_x$ are $C^1$ in $t$. (a) By Hoelder $|v|^{p+1}\le C|k_K|*|u|^{p+1}$; integrate over $c^*$. (b) Write
$F=P_{\le K}(|u|^{p-1}u-|v|^{p-1}v)-P_{>K}(|v|^{p-1}v)$. By (G1) $|u|^{p-1}+|v|^{p-1}\le C\mathcal L^{g}$, thus the first term is bounded in $L^2(c^*)$ by
$C\Lambda^g\|P_{>K}u\|_{L^2(c^{**})}+O(\Lambda^{-\infty})\le C\Lambda^gK^{-1}Y_c^{1/2}+O(\Lambda^{-\infty})$. For $f=|v|^{p-1}v$ we have
$P_{>K}f(x)=\int k_K(z)(f(x)-f(x-z))dz$, $|f_x|\le p|v|^{p-1}|v_x|$, so by Minkowski's inequality
$\|P_{>K}f\|_{L^2(c^*)}\le\int_{|z|\le\ell}|z||k_K(z)|\sup_{0\le s\le1}\|f_x(\cdot-sz)\|_{L^2(c^*)}dz+O(\Lambda^{-\infty})\le CK^{-1}\Lambda^g\|v_x\|_{L^2(c^{**})}+O(\Lambda^{-\infty})$.
(c) $v_t=iv_{xx}-iP_{\le K}(|u|^{p-1}u)$. By (G1) the last term is $\le C\Lambda^{\frac{2p}{p+3}}$, and $\frac{2p}{p+3}<1.3<1.55\le l_1$. Since $P_N=P_NP_{>N/4}$ for $N\ge4$, (2.1) gives $|\partial_x^2P_Nu|\le CN^2N^{-\frac12+\delta}\Lambda^{\frac12}$ on $[-3R^2,3R^2]$; sum over $4\le N\le K$ and use
$|\partial_x^2P_{\le2}u|\le C\Lambda^{\frac12}$. (d) (2.1); the second inequality holds for large $R$ by E1 of Lemma 6. $\square$

**Lemma 4 (localized interaction Morawetz estimate).** *Let $c$ be a cell, $[t_1,t_2]$ a time interval, $v$ a solution of $iv_t+v_{xx}=|v|^{p-1}v+F$ on $[t_1,t_2]\times c^*$ such that $v,v_x$ are $C^1$ in $t$, $v$ is smooth in $x$ and $F$ is $C^1$ in $x$. With
$M=\int_{c^*}|v|^2$, $E=\int_{c^*}(|v_x|^2+|v|^{p+1})$,*
$$\int_{t_1}^{t_2}\!\!\int_c\Big((\partial_x|v|^2)^2+|v|^{p+3}\Big)dxdt\le C\sum_{i=1,2}(M^{\frac32}E^{\frac12})(t_i)+C\int_{t_1}^{t_2}\Big(\frac{ME}\ell+\frac{M^2}{\ell^3}+\Big(ME^{\frac12}+\frac{M^{\frac32}}\ell\Big)\|F\|_{L^2(c^*)}\Big)dt,$$
*with $C$ depending only on $p$.*

*Proof.* Let $\varrho=|v|^2$, $j=\mathrm{Im}(\bar vv_x)$, $\kappa=\frac{2(p-1)}{p+1}$. The equation gives
$$\varrho_t=-2j_x+2\,\mathrm{Im}(\bar vF),\qquad j_t=-\partial_x\mathcal T+G,\quad \mathcal T=2|v_x|^2-\tfrac12\varrho_{xx}+\tfrac{p-1}{p+1}|v|^{p+1},\quad G=2\,\mathrm{Re}(\bar v_xF)-\partial_x\mathrm{Re}(\bar vF).$$
Let $\zeta\in C_c^\infty(c^*)$, $0\le\zeta\le1$, $\zeta=1$ on $c$, $|\zeta^{(m)}|\le C\ell^{-m}$ ($m\le2$) and
$\mathcal M(t)=\iint\mathrm{sgn}(y-x)\,\zeta(x)\varrho(x)\,\zeta(y)j(y)\,dxdy$. Integration by parts ($\partial_y\mathrm{sgn}(y-x)=2\delta(x-y)$) gives
$$\frac{d}{dt}\mathcal M=\int\zeta^2(2\varrho\mathcal T-4j^2)dx+2\iint\mathrm{sgn}(y-x)\zeta'(x)j(x)\zeta(y)j(y)+\iint\mathrm{sgn}(y-x)\zeta(x)\varrho(x)\zeta'(y)\mathcal T(y)+\mathcal N,$$
$$\mathcal N=2\iint\mathrm{sgn}(y-x)\zeta(x)\mathrm{Im}(\bar vF)(x)\zeta(y)j(y)+\iint\mathrm{sgn}(y-x)\zeta(x)\varrho(x)\zeta(y)G(y).$$
As $4\varrho|v_x|^2=\varrho_x^2+4j^2$, we have $2\varrho\mathcal T-4j^2=\varrho_x^2-\varrho\varrho_{xx}+\kappa|v|^{p+3}$, so that
$$\int\zeta^2(2\varrho\mathcal T-4j^2)=\int\zeta^2(2\varrho_x^2+\kappa|v|^{p+3})-\tfrac12\int(\zeta^2)''\varrho^2 .$$
*Error terms.* Note $\int_{c^*}|v||v_x|\le M^{\frac12}E^{\frac12}$, $\int_{c^*}|\varrho_x|\le2M^{\frac12}E^{\frac12}$, $\sup_{c^*}\varrho\le C\ell^{-1}M+2M^{\frac12}E^{\frac12}$, thus
$\ell^{-2}\int_{c^*}\varrho^2\le C(\ell^{-3}M^2+\ell^{-2}M^{\frac32}E^{\frac12})\le C(\ell^{-3}M^2+\ell^{-1}ME)$. The second integral in $\frac d{dt}\mathcal M$ is $\le C\ell^{-1}ME$. In the third, the part of $\mathcal T$ without $\varrho_{yy}$ contributes at most
$C\ell^{-1}ME$, and
$-\frac12\int\mathrm{sgn}(y-x)\zeta'(y)\varrho_{yy}dy=\zeta'(x)\varrho_x(x)+\frac12\int\mathrm{sgn}(y-x)\zeta''(y)\varrho_ydy$, which contributes at most
$\int\zeta|\zeta'|\varrho|\varrho_x|+C\ell^{-2}M\cdot M^{\frac12}E^{\frac12}\le\frac12\int\zeta^2\varrho_x^2+C\ell^{-2}\int_{c^*}\varrho^2+C(\ell^{-3}M^2+\ell^{-1}ME)$. For $\mathcal N$, with $\|F\|=\|F\|_{L^2(c^*)}$: the first term is $\le2M^{\frac12}\|F\|\,M^{\frac12}E^{\frac12}$;
in the second, $\int\mathrm{sgn}(y-x)\zeta G\,dy=2\int\mathrm{sgn}(y-x)\zeta\,\mathrm{Re}(\bar v_yF)dy+2\zeta(x)\mathrm{Re}(\bar vF)(x)+\int\mathrm{sgn}(y-x)\zeta'\mathrm{Re}(\bar vF)dy$, which gives at most
$2ME^{\frac12}\|F\|+2\sup_{c^*}\varrho\,M^{\frac12}\|F\|+C\ell^{-1}M^{\frac32}\|F\|\le C(ME^{\frac12}+\ell^{-1}M^{\frac32})\|F\|$. Finally $|\mathcal M|\le M\cdot M^{\frac12}E^{\frac12}$. Integrate over $[t_1,t_2]$. $\square$

**Lemma 5 (peaks).** *Let $c$ be an interval of length $\ell$, $f\in C^1(\bar c)$, $\mathsf m=\max_{\bar c}|f|$, and $\ell\ge2\mathsf m^{-\frac{p-1}2}$. Then*
$$\text{(i)}\ \int_c(|f_x|^2+|f|^{p+1})\ge c_0\mathsf m^{\frac{p+3}2},\qquad\text{(ii)}\ \int_c\big((\partial_x|f|^2)^2+|f|^{p+3}\big)\ge c_0\mathsf m^{\frac{p+7}2},\qquad c_0=c_0(p)>0 .$$

*Proof.* Let $r=\mathsf m^{-(p-1)/2}\le\ell/2$ and let $I\subset\bar c$ be an interval of length $r$ with a maximum point of $|f|$ as an end point. If $|f|\ge\mathsf m/2$ on $I$, then $\int_I|f|^{p+1}\ge2^{-p-1}\mathsf m^{p+1}r$ and $\int_I|f|^{p+3}\ge2^{-p-3}\mathsf m^{p+3}r$. Otherwise $|f|$ drops from
$\mathsf m$ to $\mathsf m/2$ in $I$ and Cauchy-Schwarz gives $\int_I|f_x|^2\ge\mathsf m^2/(4r)$, $\int_I(\partial_x|f|^2)^2\ge(\frac34\mathsf m^2)^2/r$. $\square$

**Lemma 6 (exponents).** *Let $g=\frac{2(p-1)}{p+3}$, $v_1=1-\frac2{1000}$, $a_1=\frac{v_1}{p-1}$ (so $A_1=\Lambda^{a_1}$), $l_1=\frac12+\frac7{10}(\frac32+\delta)$ and $\sigma_*=\frac14-\frac2{1000}+\frac{9-p}2a_1$. For $5\le p\le\frac{21}4$ and
$0<\delta\le\frac1{1000}$ the following numbers are positive:*

| | quantity | value at $p=5$ | value at $p=21/4$ |
|---|---|---|---|
| E1 | $a_1-\frac12+\frac7{10}(\frac12-\delta)$ | .0988 | .0841 |
| E2 | $\frac35-\big(-\frac34+1+l_1-\frac{p+5}2a_1\big)$ | .0468 | .0027 |
| E3 | $l_1-a_1-\frac34$ | .5512 | .5658 |
| E4 | $\frac{v_1}2-\frac13$ | .1656 | .1656 |
| E5(i) | $\sigma_*-\big[-\frac{p-1}{2(p+1)}+\frac35\cdot\frac{p-5}{2(p+1)}+\frac{p+7}{2(p+1)}\big]$ | .0803 | .0362 |
| E5(ii) | $\sigma_*-\big[-\frac34+\frac2{3(p+1)}+\frac{p+3}{p+1}\big]$ | .0525 | .0116 |
| E5(iii) | $\sigma_*-\big[-\frac34+\frac{p+5}{3(p+1)}+\frac35\cdot\frac{p-3}{p+1}+\frac4{p+1}\big]$ | .0747 | .0356 |
| E5(iv) | $\sigma_*-\big[-\frac34+g-\frac7{10}-\frac{p-1}{3(p+1)}+\frac{p+3}{p+1}\big]$ | .0858 | .0146 |
| E5(v) | $\sigma_*-\big[-\frac34+g-\frac7{10}+\frac4{3(p+1)}+\frac35\cdot\frac{p-3}{p+1}+\frac4{p+1}\big]$ | .1081 | .0386 |

*Proof.* The values are for $\delta=\frac1{1000}$, rounded down; smaller $\delta$ increases E1 and E2, and E3 changes by less than $\frac1{1000}$. It remains to see that each quantity is monotone in $p\in[5,\frac{21}4]$. $a_1$, $\frac{p+5}2a_1=\frac{v_1}2(1+\frac6{p-1})$ and $\frac{9-p}2a_1=\frac{v_1}2(\frac8{p-1}-1)$ decrease,
the last one with derivative $-\frac{4v_1}{(p-1)^2}\le-.22$. So E1, E2 decrease, E3 increases and E4 is constant. The brackets in E5 are
$$\tfrac3{10}+\tfrac{11}{5(p+1)},\quad\tfrac14+\tfrac8{3(p+1)},\quad\tfrac{11}{60}+\tfrac{44}{15(p+1)},\quad-\tfrac{47}{60}+g+\tfrac8{3(p+1)},\quad-\tfrac{17}{20}+g+\tfrac{44}{15(p+1)};$$
as $g=2-\frac8{p+3}$ increases, their derivatives are $\ge-\frac{44}{15(p+1)^2}\ge-.09$. So E5(i)-(v) decrease. $\square$

**Proof of Theorem B.** Let $J\subset[0,T]$ be an interval with $|J|\le\theta$. As $\theta\le1\le T$, $J$ is contained in an interval of length $\theta$ in $[0,T]$, and the left side of (0.3) is monotone in $J$; so we may assume that $J$ is closed and $|J|=\theta$. Let $|x_0|\le2R^2$, $B=[x_0-D_0,x_0+D_0]$. Let $\mathcal C_J$ be the set of
cells $c$ that meet $B$ and for which $\sup_{t\in J,x\in\bar c}|v(t,x)|\ge A_1$. These cells are contained in $[x_0-2D_0,x_0+2D_0]$.

*Step 1: $\#\mathcal C_J<n_*$.* Suppose that $\mathcal C_J$ contains $n_*$ distinct cells $c_1,\dots,c_{n_*}$, and let $(t_i,x_i)\in J\times\bar c_i$ with $|v(t_i,x_i)|\ge A_1$. Put $\tau=A_1/(2L_1)$. By E3, $\tau\le\theta/2$ for $R$ large, so there is an interval $J^{(i)}\subset J$ of length $\tau$ with $t_i\in J^{(i)}$, and
$|v(t,x_i)|\ge A_1/2$ for $t\in J^{(i)}$ by Lemma 3(c). By E4, $\ell\ge2(A_1/2)^{-(p-1)/2}$ for $R$ large, so Lemma 5(i) and Lemma 3(a) give $Y_{c_i}(t)\ge cA_1^{(p+3)/2}$ for $t\in J^{(i)}$. With (G3),
$$n_*\,\tau\,cA_1^{\frac{p+3}2}\le\int_J\sum_{i=1}^{n_*}Y_{c_i}(t)dt\le\theta A_0\Lambda,\qquad\text{i.e.}\quad n_*\le C\Lambda^{-\frac34+1+l_1-\frac{p+5}2a_1},$$
which contradicts E2 for large $R$.

*Step 2: reduction to space-time integrals.* Since $\frac{p+7}2>p-1$, Lemma 5(ii) shows for every cell $c$ with $\mathsf m=\max_{\bar c}|v(t)|\ge A_1$: $\mathsf m^{p-1}\le A_1^{-\frac{9-p}2}\mathsf m^{\frac{p+7}2}\le CA_1^{-\frac{9-p}2}\int_c((\partial_x|v|^2)^2+|v|^{p+3})dx$. Hence
$$\int_J\sup_B|v|^{p-1}dt\le\theta V_1+CA_1^{-\frac{9-p}2}\sum_{c\in\mathcal C_J}\int_J\int_c\big((\partial_x|v|^2)^2+|v|^{p+3}\big)dxdt. \tag{3.1}$$

*Step 3: Morawetz.* Let $\hat Y_c=Y_c+\Lambda^{-10}$. By Lemma 3 and Hoelder, in the notation of Lemma 4 for the cell $c\in\mathcal C_J$,
$$E\le C\hat Y_c,\qquad M\le C\ell^{\frac{p-1}{p+1}}\hat Y_c^{\frac2{p+1}},\qquad\|F\|_{L^2(c^*)}\le C\Lambda^gK^{-1}\hat Y_c^{\frac12}.$$
By Step 1 and (G3), $\sum_{c\in\mathcal C_J}\hat Y_c(t)\le C\Lambda$ for every $t\in[0,T]$, so $\sum_{\mathcal C_J}\hat Y_c^q\le C\Lambda^q$ if $q\ge1$ and $\le Cn_*^{1-q}\Lambda^q$ if $0<q\le1$. Therefore, at every time,

* (i) $\sum M^{\frac32}E^{\frac12}\le C\ell^{\frac{3(p-1)}{2(p+1)}}\sum\hat Y_c^{\frac{p+7}{2(p+1)}}\le C\ell^{\frac{3(p-1)}{2(p+1)}}n_*^{\frac{p-5}{2(p+1)}}\Lambda^{\frac{p+7}{2(p+1)}}$ (here $\frac{p+7}{2(p+1)}\le1$ since $p\ge5$);
* (ii) $\sum\ell^{-1}ME\le C\ell^{-\frac2{p+1}}\Lambda^{\frac{p+3}{p+1}}$;
* (iii) $\sum\ell^{-3}M^2\le C\ell^{-\frac{p+5}{p+1}}n_*^{\frac{p-3}{p+1}}\Lambda^{\frac4{p+1}}$;
* (iv) $\sum ME^{\frac12}\|F\|\le C\Lambda^gK^{-1}\ell^{\frac{p-1}{p+1}}\Lambda^{\frac{p+3}{p+1}}$;
* (v) for each $c$, $\ell^{-1}M^{\frac32}\|F\|\le C\Lambda^gK^{-1}(M\hat Y_c+\ell^{-2}M^2)$; the sum of the first part is bounded as in (iv), the sum of the second by $C\Lambda^gK^{-1}\ell^{-\frac4{p+1}}n_*^{\frac{p-3}{p+1}}\Lambda^{\frac4{p+1}}$.

Apply Lemma 4 on $J$, sum over $c\in\mathcal C_J$, and use (i) at the two end points and (ii)-(v) integrated over $J$ (a factor $\theta=\Lambda^{-3/4}$). By E5 all these bounds, multiplied by $A_1^{-(9-p)/2}$, are $\le\Lambda^{\frac14-\frac2{1000}}=\theta V_1$ for large $R$. So (3.1) gives $\int_J\sup_B|v|^{p-1}dt\le C\theta V_1$.

*Step 4.* By Lemma 3(d), $|u|^{p-1}\le C(|v|^{p-1}+V_1)$ on $J\times B$. So $\int_J\sup_B|u|^{p-1}dt\le C\theta\Lambda^{1-\frac2{1000}}\le\theta\Lambda^{1-\frac1{1000}}$ for large $R$. With Lemma 2 this proves Theorem B. $\square$

---

## 4. Two solutions: the difference estimate

Let $p>1$, $\gamma:=\min(1,p-1)$, $0<\delta\le\frac\gamma{1000}$, $T>0$, $A_0\ge1$, and let $R$ be a large dyadic number. In this section $u_1,u_2\in C([0,T]\times\mathbb R)$ are two solutions of (NLS), periodic or not, such that for $i=1,2$, all
$t,t'\in[0,T]$, $x,y\in\mathbb R$ with $|x-y|\le1$, $|t-t'|\le1$,
$$|u_i(t,x)|\le A_0\mathcal L(x)^{\frac12},\quad|u_i(t,x)-u_i(t,y)|\le A_0\mathcal L(x)^{\frac12}|x-y|^{\frac12-\delta},\quad|u_i(t,x)-u_i(t',x)|\le A_0\mathcal L(x)^{\frac12}|t-t'|^{\frac15}. \tag{4.1}$$
Constants $C,c$ in this section depend only on $p,\delta,A_0$. Let $w=u_1-u_2$. As in BS (5.2)-(5.4),
$$iw_t+w_{xx}=aw+b\bar w,\qquad a=\int_0^1\tfrac{p+1}2|z_s|^{p-1}ds\in\mathbb R,\quad b=\int_0^1\tfrac{p-1}2|z_s|^{p-3}z_s^2ds,\quad z_s=u_2+sw. \tag{4.2}$$
The functions $z\mapsto|z|^{p-1},|z|^{p-3}z^2$ are homogeneous of degree $p-1>0$ and smooth on $\mathbb C\setminus\{0\}$, so $|q(z)-q(z')|\le C(|z|+|z'|)^{p-1-\gamma}|z-z'|^\gamma$ for both. So for $t,t'\in[0,T]$, $|t-t'|\le1$, $x,y\in\mathbb R$
$$|w|\le C\mathcal L(x),\quad|P_{>N}w|\le CN^{-\frac12+\delta}\mathcal L(x)^{\frac12},\quad|a|+|b|\le C\mathcal L(x)^p,\quad|b|\le p(|u_1|^{p-1}+|u_2|^{p-1}), \tag{4.3}$$
$$|a(t,x)-a(t,y)|+|b(t,x)-b(t,y)|\le C\log(R+|x|+|y|)^p|x-y|^{\gamma(\frac12-\delta)},\quad|b(t,x)-b(t',x)|\le C\mathcal L(x)^p|t-t'|^{\frac\gamma5} \tag{4.4}$$
(the second bound in (4.3) as (2.1); for $|x-y|>1$ the first bound in (4.4) follows from (4.3)). From (4.4), $P_{>N}a(x)=\int k_N(z)(a(x)-a(x-z))dz$ and the same for $b$:
$$|P_{>N}a|+|P_{>N}b|\le CN^{-\gamma(\frac12-\delta)}\mathcal L(x)^p. \tag{4.5}$$
For a function $f$ that grows at most like a power of $\log|x|$, $P_{\le N}f$ is smooth in $x$; if $f$ is one of $u_i$, $w$, then $P_{\le N}f$ is $C^1$ in $t\in[0,T]$, because its distributional time derivative, read off from the equation, is continuous on $[0,T]\times\mathbb R$.
All integrals below converge absolutely because of the weight:

**Weights.** $\sigma(x)=(1+x^2/R^2)^{-5}$. Then $|\sigma'|\le CR^{-1}\sigma$, $|\sigma''|\le CR^{-2}\sigma$, $\sigma(x)\le C(1+|x-y|/R)^{10}\sigma(y)$, $\int\sigma\mathcal L^m\le C_mR\Lambda^m$, $\int_{|x|>R^2}\sigma\mathcal L^m\le C_mR^{-7}$. We write $\|f\|_\varpi^2=\int|f|^2\varpi$.

**Lemma 7 (Schur).** *Let $\lambda>0$, $m\ge0$, $\varpi>0$ with $\varpi(x)\le C_0(1+\lambda|x-y|)^m\varpi(y)$, and $|k(z)|\le\lambda(1+\lambda|z|)^{-m-2}$. Then $\|k*f\|_\varpi\le4C_0^{1/2}\|f\|_\varpi$.*

*Proof.* The kernel $\varpi(x)^{1/2}|k(x-y)|\varpi(y)^{-1/2}\le C_0^{1/2}\lambda(1+\lambda|x-y|)^{-\frac m2-2}$ has $\sup_x\int dy$ and $\sup_y\int dx$ at most $2C_0^{1/2}$. $\square$

**Proposition 8.** *Let $p>1$, $0<\delta\le\frac{\gamma}{1000}$, $A_0\ge1$. There are $C_*,C_{**},R_0$, depending only on $p,\delta,A_0$, such that the following holds for all dyadic $R\ge R_0$, all $T>0$ and all pairs of solutions $u_1,u_2$ on $[0,T]\times\mathbb R$ with (4.1). Let
$\theta\in(0,1]$, $D_0\in[\Lambda^{C_*},R]$, $\Gamma_0\ge0$ with $C_{**}\Gamma_0\le\log D_0$ and assume that for $i=1,2$*
$$\int_J\sup_{|x-x_0|\le D_0}|u_i(t,x)|^{p-1}dt\le\Gamma_0\qquad\text{for all intervals }J\subset[0,T],|J|\le\theta,\text{ and all }|x_0|\le2R^2. \tag{4.6}$$
*Then*
$$\sup_{0\le t\le T}\|P_{\le R}w(t)\|_\sigma^2\le \exp\Big(C_{**}(T+1)\,\frac{1+\Gamma_0}\theta\Big)\Big(\|w(0)\|_\sigma^2+R^{-\gamma+7\delta}\Big).$$

*Proof.* Let $N$ be dyadic with $\frac12D_0^{1/2}<N\le D_0^{1/2}$. Split $w=w_l+w_h+w_>$, $w_l=P_{\le N}w$, $w_h=P_hw$, $P_h=P_{\le R}-P_{\le N}$, $w_>=P_{>R}w$. The Fourier support of $w_h$ is in $\{N\le|\xi|\le\frac98R\}$.

*(a) The weight.* We may assume $\Gamma_0>0$ (hypotheses and conclusion are stable under $\Gamma_0\downarrow0$). Partition $[0,T]$ into $m=\lceil T/\theta\rceil\le(T+1)/\theta$ intervals $J_k=[t_k,t_{k+1}]$ of equal length $\le\theta$. Let $\psi\in C_c^\infty(-1,1)$, $\psi\ge0$, $\int\psi=1$, $\psi_s=s^{-1}\psi(\cdot/s)$, and
$$\Theta(t,x)=2\int\psi_{D_0}(x-z)\sup\{|b(t,y)|:|y-z|\le D_0,|y|\le R^2\}dz\quad(\sup\emptyset=0),\qquad\phi(t,x)=\int_{t_k}^t\Theta(s,x)ds\ \ (t\in J_k).$$
(The supremum is a bounded upper semicontinuous function of $z$.) $\Theta$ is continuous in $t$, because $b$ is uniformly continuous on $[0,T]\times[-R^2,R^2]$, and smooth in $x$; $\Theta\ge2|b|$ for $|x|\le R^2$. The set in the supremum is empty unless $|z|\le2R^2$, so (4.3) and (4.6) give
$$0\le\phi\le\Gamma:=4p\Gamma_0,\qquad|\partial_x\phi|\le CD_0^{-1}\Gamma .$$
We choose $C_{**}$ such that $\Gamma\le\frac\gamma{100}\log D_0$; then $e^{\Gamma}\le D_0^{\gamma/100}\le2N^{\gamma/50}$. Let $\omega=\sigma e^{-\phi}$; $\sigma e^{-\Gamma}\le\omega\le\sigma$. For $R$ large, $|\omega_x|\le C(R^{-1}+\Gamma D_0^{-1})\omega\le CN^{-1}\omega$. Moreover
$$\omega(x)\le C(1+N|x-y|)^{11}\omega(y): \tag{4.7}$$
$|\phi(x)-\phi(y)|\le C$ if $|x-y|\le D_0/\Gamma$, and if $|x-y|>D_0/\Gamma$ (which is $\ge1$) then $e^{\Gamma}\le2N^{1/50}\le2(1+N|x-y|)$.
Consequently Lemma 7 applies to $\varpi=\sigma$ and all kernels $|k|\le C\lambda(1+\lambda|z|)^{-20}$ with $\lambda\ge R^{-1}$, and to $\varpi=\omega$ if $\lambda=N$.

*(b) Equations.* $P_{\le N}$ and $P_h$ commute with complex conjugation, so
$$i\partial_tw_l+\partial_x^2w_l=aw_l+b\bar w_l+g_l,\qquad i\partial_tw_h+\partial_x^2w_h=aw_h+b\bar w_h+g_h,$$
$g_l=[P_{\le N},a]w+[P_{\le N},b]\bar w$, $g_h=[P_h,a]w+[P_h,b]\bar w$. **Claim:**
$$\|g_l\|_\sigma+\|g_h\|_\sigma\le C\Lambda^pN^{-\gamma(\frac12-\delta)}(\|w_l\|_\sigma+\|w_h\|_\sigma)+CR^{-\frac\gamma2+3\delta}. \tag{4.8}$$
Let $N'\in\{N,R\}$ and $f\in\{w_l,w_h,w_>\}$. By (4.4), $|[P_{\le N'},a]f(x)|\le C\int|k_{N'}(x-y)|\log(R+|x|+|y|)^p|x-y|^{\gamma(\frac12-\delta)}|f(y)|dy$. For $|x|\le R^2$ the logarithm is $\le C\Lambda(1+|x-y|)$ and Lemma 7 (with $\lambda=N'$) gives
$\|1_{|x|\le R^2}[P_{\le N'},a]f\|_\sigma\le C\Lambda^pN'^{-\gamma(\frac12-\delta)}\|f\|_\sigma$; for $|x|>R^2$ we use $|[P_{\le N'},a]f|\le C\mathcal L^{p+1}$ and get $\le CR^{-3}$. This proves the claim for the parts $f=w_l,w_h$ (both $N'$) and, since $\|w_>\|_\sigma\le CR^{-\frac12+\delta}(R\Lambda)^{\frac12}$, also for $f=w_>$, $N'=R$. For
$f=w_>$, $N'=N$ we use frequency supports: $P_{\le N}w_>=0$ and $P_{\le N}((P_{\le R/8}a)w_>)=0$, because $(P_{\le R/8}a)w_>$ has Fourier support in $|\xi|\ge R-\frac9{64}R>\frac98N$ (these are tempered distributions, and $P_{\le R/8}a$ has compact Fourier support). So
$[P_{\le N},a]w_>=P_{\le N}((P_{>R/8}a)w_>)$, which by (4.3), (4.5) is bounded by $CR^{-\frac\gamma2-\frac12+2\delta}\mathcal L(x)^{p+1}$, with $\|\cdot\|_\sigma\le CR^{-\frac\gamma2+3\delta}$. The terms with $b,\bar w$ are the same. This proves (4.8).

*(c) Low frequencies.* With $\partial_t|w_l|^2=-2\partial_x\mathrm{Im}(\bar w_l\partial_xw_l)+2\mathrm{Im}(\bar w_l(b\bar w_l+g_l))$ and $\partial_t\omega=-\Theta\omega$,
$$\frac d{dt}\|w_l\|_\omega^2=-\int\Theta\omega|w_l|^2+2\int\omega_x\mathrm{Im}(\bar w_l\partial_xw_l)+2\,\mathrm{Im}\!\int\omega b\bar w_l^2+2\,\mathrm{Im}\!\int\omega\bar w_lg_l .$$
The third term is $\le\int\Theta\omega|w_l|^2+CR^{-6}$ (the region $|x|>R^2$ gives $CR^{-6}$). Since $\partial_xw_l=\partial_xP_{\le4N}w_l$, Lemma 7 with $\varpi=\omega$ gives $\|\partial_xw_l\|_\omega\le CN\|w_l\|_\omega$ and the second term is $\le CN^{-1}N\|w_l\|_\omega^2$. So
$$\frac d{dt}\|w_l\|_\omega^2\le C\|w_l\|_\omega^2+2\|w_l\|_\omega\|g_l\|_\sigma+CR^{-6}. \tag{4.9}$$

*(d) High frequencies.* In the same way, with $|\sigma'|\le CR^{-1}\sigma$ and $\|\partial_xw_h\|_\sigma\le CR\|w_h\|_\sigma$,
$$\frac d{dt}\|w_h\|_\sigma^2\le C\|w_h\|_\sigma^2+2\|w_h\|_\sigma\|g_h\|_\sigma+2\,\mathrm{Im}\!\int\sigma b\bar w_h^2 . \tag{4.10}$$
Extend $b$ to $t\in\mathbb R$ by $b(t)=b(0)$ for $t<0$ and $b(t)=b(T)$ for $t>T$. Let $s_0=\Lambda^{-10p/\gamma}$ and $b_\sharp(t,x)=\iint\psi_{s_0}(s)\psi_{s_0}(z)b(t-s,x-z)dsdz$. By (4.3), (4.4), $|b-b_\sharp|\le C\mathcal L^ps_0^{\gamma/5}\le C$ for $|x|\le R^2$, and
$|b_\sharp|+|\partial_tb_\sharp|+|\partial_xb_\sharp|+|\partial_x^2b_\sharp|\le Cs_0^{-2}\mathcal L^p\le C\Lambda^{C}(\mathcal L/\Lambda)^p$. Hence
$2\,\mathrm{Im}\int\sigma b\bar w_h^2\le2\,\mathrm{Im}\int\sigma b_\sharp\bar w_h^2+C\|w_h\|^2_\sigma+CR^{-6}$. Let $\mathcal K$ be the Fourier multiplier $-\xi^{-2}$, applied only to functions with Fourier support in $\{N\le|\xi|\le\frac98R\}$. Writing $\mathcal K=\sum_{N'\ge N\text{ dyadic}}\mathcal KP_{N'}$, where
$\partial_x^i\mathcal KP_{N'}$ has a kernel bounded by $C_DN'^{i-2}N'(1+N'|z|)^{-D}$, Lemma 7 gives for such $f$
$$\|\mathcal Kf\|_\sigma\le CN^{-2}\|f\|_\sigma,\qquad\|\partial_x\mathcal Kf\|_\sigma\le CN^{-1}\|f\|_\sigma. \tag{4.11}$$
Put $W=\mathcal K\bar w_h$, so $\partial_x^2W=\bar w_h$, $f_h=aw_h+b\bar w_h+g_h$, and
$$X(t)=\int\sigma b_\sharp\bar w_hW\,dx .$$
From $\partial_t\bar w_h=-i\partial_x^2\bar w_h+i\bar f_h$ we get $\partial_tW=-i\bar w_h+i\mathcal K\bar f_h$ ($f_h=P_h(aw+b\bar w)$ has the right Fourier support) and
$$\frac{dX}{dt}=-2i\int\sigma b_\sharp\bar w_h^2+\mathcal R,\quad\mathcal R=\int\sigma\partial_tb_\sharp\bar w_hW-i\int\big(2(\sigma b_\sharp)_xW_x+(\sigma b_\sharp)_{xx}W\big)\bar w_h+i\int\sigma b_\sharp\bar f_hW+i\int\sigma b_\sharp\bar w_h\mathcal K\bar f_h ,$$
where we integrated by parts twice in $-i\int\sigma b_\sharp W\partial_x^2\bar w_h$. By (4.11) and $\|f_h\|_\sigma\le C\Lambda^p\|w_h\|_\sigma+\|g_h\|_\sigma+CR^{-3}$,
$$|\mathcal R|\le C\Lambda^CN^{-1}(\|w_h\|_\sigma^2+\|g_h\|_\sigma^2)+CR^{-5},\qquad|X|\le C\Lambda^CN^{-2}\|w_h\|_\sigma^2+CR^{-5}. \tag{4.12}$$
On $|x|>R^2$ we use $|w_h|+|W|+|W_x|\le C\mathcal L$ and $|f_h|+|\mathcal K\bar f_h|\le C\mathcal L^{p+1}$, together with $\int_{|x|>R^2}\sigma\mathcal L^m\le C_mR^{-7}$; this gives the terms $CR^{-5}$.
Since $\mathrm{Re}(-2iz)=2\,\mathrm{Im}z$: $\ 2\,\mathrm{Im}\int\sigma b_\sharp\bar w_h^2=\frac d{dt}\mathrm{Re}X-\mathrm{Re}\,\mathcal R$.

*(e) Gronwall.* On $J_k$ let $\mathcal E_k(t)=\|w_l\|_\omega^2+\|w_h\|_\sigma^2-\mathrm{Re}X+R^{-\gamma+7\delta}$. If $C_*$ is large, then $C\Lambda^CN^{-\gamma/4}\le\frac14$ for all the constants above, and (4.12) gives
$$\tfrac12S^2\le\mathcal E_k\le2S^2,\qquad S^2:=\|w_l\|_\omega^2+\|w_h\|_\sigma^2+R^{-\gamma+7\delta}.$$
As $\|w_l\|_\sigma\le e^{\Gamma/2}\|w_l\|_\omega\le2N^{\gamma/100}\|w_l\|_\omega$, (4.8) gives $\|g_l\|_\sigma+\|g_h\|_\sigma\le CS$. Adding (4.9), (4.10) and the last identity, $\frac d{dt}\mathcal E_k\le CS^2\le C\mathcal E_k$. So $\mathcal E_k(t)\le e^{C\theta}\mathcal E_k(t_k)$ on $J_k$. At the time $t_{k+1}$ the new weight is $\omega=\sigma\le e^{\Gamma}\sigma e^{-\phi(t_{k+1})}$; so
$\mathcal E_{k+1}(t_{k+1})\le4e^\Gamma\mathcal E_k(t_{k+1})$. After at most $(T+1)/\theta$ steps, for all $k$ and $t\in J_k$, $\mathcal E_k(t)\le\exp(\frac{T+1}\theta(\Gamma+C))\mathcal E_0(0)$. Finally $\|P_{\le R}w\|_\sigma^2\le2\|w_l\|^2_\sigma+2\|w_h\|_\sigma^2\le4e^\Gamma\mathcal E_k$, and $\mathcal E_0(0)\le C(\|w(0)\|_\sigma^2+R^{-\gamma+7\delta})$ by Lemma 7. $\square$

---

## 5. Proof of Theorem C and of Theorem A

**Theorem C.** Let $p>1$, $\gamma=\min(1,p-1)$, and let $\varphi_L,\varphi$ be as in Theorem A with constants $C,\eta$. Since (0.1) with $\eta$ implies (0.1) with every smaller $\eta$, we may assume $\eta\le1$. Fix $T\ge1$, $\alpha\in[0,\frac12)$, let $\theta,D_0,\Gamma_0$ be the functions belonging to $T$, and
$\delta=\min(\frac\gamma{1000},\frac14(\frac12-\alpha))$. For large $L$ let $R$ be the largest dyadic number with $R\le L^{\eta/8}$. Then $8R^2\le L$ and $R^2\le(L/2)^\eta$. Let $w=u_L-u_{L/2}$ and
let $\mathcal A_L$ be the event that (G1), (G2), (0.5) hold for $u_L$ and $u_{L/2}$ and $\|\varphi_L-\varphi_{L/2}\|_{C^0([-R^2,R^2])}\le2(L/2)^{-\eta}$. By Lemma 2, (0.5) and (0.1), $\mathbb P(\mathcal A_L)\ge1-CL^{-\eta_2}$ for some $\eta_2>0$. On $\mathcal A_L$, (4.1) and (4.6) hold for $u_1=u_L$, $u_2=u_{L/2}$, and
$$\|w(0)\|_\sigma^2\le CR\cdot L^{-2\eta}+C\int_{|x|>R^2}\sigma\mathcal L^2dx\le CR^{-6}.$$
By (0.4) the hypotheses of Proposition 8 hold for large $R$ and the exponential factor is $\exp(C_{**}(T+1)\frac{1+\Gamma_0}{\theta})\le R^{\delta}$. Hence, for large $L$,
$$\sup_{0\le t\le T}\|P_{\le R}w(t)\|_\sigma^2\le R^{-\gamma+9\delta}. \tag{5.1}$$
Let $S$ be the largest dyadic number $\le R^{\gamma/8}$ and $I_S=[-S,S]$. For $|x|\le2S$, $j\in\{0,1\}$, by $\sigma(y)^{-1}\le C(1+|x-y|)^{10}$ and Cauchy-Schwarz $|\partial_x^jP_{\le S}w(x)|=|\partial_x^jP_{\le S}P_{\le R}w(x)|\le CS^{j+\frac12}\|P_{\le R}w\|_\sigma$, so
$\|P_{\le S}w(t)\|_{C^\alpha(I_S)}\le CS^{\alpha+\frac12}R^{-\frac\gamma2+5\delta}\le R^{-\frac\gamma4}$. For dyadic $N'>S$, $P_{N'}w=P_{N'}P_{>N'/4}w$ and (2.1) give $|\partial_x^jP_{N'}w|\le CN'^{j-\frac12+\delta}\Lambda^{\frac12}$ for $|x|\le2S$, so
$\sum_{N'>S}\|P_{N'}w\|_{C^\alpha(I_S)}\le CS^{\alpha-\frac12+\delta}\Lambda^{\frac12}$. Together, on $\mathcal A_L$,
$$\sup_{0\le t\le T}\|u_L(t)-u_{L/2}(t)\|_{C^\alpha([-L^{\eta'},L^{\eta'}])}\le L^{-2\eta'}\qquad(L\ge L_0) \tag{5.2}$$
for some $\eta'>0$. For negative times use that $\overline{u_L(-t,x)}$ is the solution with data $\overline{\varphi_L}$, whose law is again $\mu_L$, and that (0.1) is invariant under conjugation. So (5.2) holds with $\sup_{|t|\le T}$ on an event of probability $\ge1-CL^{-\eta_2}$.

Since $\sum_L L^{-\eta_2}<\infty$, by the Borel-Cantelli lemma, applied for $T\in\mathbb N$ and $\alpha=\alpha_k\uparrow\frac12$, there is one event of probability 1 on which $u_L$ converges in $C^0_tC^{\alpha}_x([-T,T]\times I)$ for all $T$, all $\alpha<\frac12$ and all compact $I$. Let $u$ be the limit there and
$u=0$ elsewhere. Summing (5.2) over $2L,4L,\dots$ gives (0.2) for $L\ge L_0$ after decreasing $\eta'$, and an increase of $C'$ takes care of $L<L_0$. By (0.1) and Borel-Cantelli, $u(0)=\lim\varphi_L=\varphi$ almost surely. As in BS: $|u_L|^{p-1}u_L\to|u|^{p-1}u$ locally uniformly, so $u$ is a solution of (NLS), and for a
bounded continuous $\Phi:C(\mathbb R)\to\mathbb R$, $\mathbb E\Phi(u(t))=\lim\mathbb E\Phi(u_L(t))=\lim\int\Phi d\mu_L=\int\Phi d\mu$, by Lemma 0 and (Q4). So $\mathrm{Law}(u(t))=\mu$. $\square$

**Theorem A.** Let $\theta=\Lambda^{-3/4}$, $D_0=\exp(\Lambda^{1/4})$, $\Gamma_0=\Lambda^{\frac14-\kappa_p}$ with $\kappa_p$ as in Theorem D. The three quotients in (0.4) are $\Lambda^{1/4}/\log\Lambda\to\infty$, $\Lambda^{-\kappa_p}\to0$, $\Lambda^{-1/4}+\Lambda^{-\kappa_p}\to0$. If $5\le p\le\frac{21}4$, (0.5) is Theorem B. If $1<p<5$, then on (G1)
$$\int_J\sup_{|x-x_0|\le D_0}|u_L|^{p-1}dt\le C\theta\Lambda^g=C\Lambda^{\frac14-(1-g)}\le\Lambda^{\frac14-\kappa_p}\quad(R\text{ large}),\qquad\text{because }1-g=\tfrac{5-p}{p+3}\ge2\kappa_p>0,$$
and (0.5) follows from Lemma 2. So Theorem A follows from Theorem C for all $1<p\le\frac{21}4$. $\square$

---

## 6. Proof of Theorem D

Let $\theta=\Lambda^{-3/4}$, $D_0=\exp(\Lambda^{1/4})$, $\delta_p=\frac{\gamma}{1000}$.

**(D1).** Let $p>1$, $\kappa\in(0,\frac14)$, $\Gamma_0=\Lambda^{\frac14-\kappa}$. The three quotients in (0.4) are $\Lambda^{1/4}/\log\Lambda\to\infty$, $\Lambda^{-\kappa}\to0$, $\Lambda^{-1/4}+\Lambda^{-\kappa}\to0$. Let $u_1,u_2\in\mathcal X_{p,\kappa}$ be solutions with $u_1(t_0)=u_2(t_0)$. The set $\mathcal X_{p,\kappa}$ and (NLS) are invariant under time translations and under $u\mapsto\overline{u(-t,x)}$; so it is enough to prove $u_1=u_2$ on $[0,T]$ if $u_1(0)=u_2(0)$ and $T\ge1$. Let $A$ and $R_1$ be constants for which (X1), (X2) hold for both functions on $[-T,T]$. As
$\log(2+|x|)\le\mathcal L(x)$ for $R\ge2$, (4.1) holds with $A_0=A$, $\delta=\delta_p$, for all dyadic $R\ge2$, and (X2) is (4.6) for all dyadic $R\ge R_1$. By (0.4) Proposition 8 applies for all large dyadic $R$, with an exponential factor $\le R^{\delta_p}$. Since $w(0)=0$,
$$\sup_{0\le t\le T}\|P_{\le R}w(t)\|_\sigma^2\le R^{-\gamma+8\delta_p}\qquad(R\ge R_2).$$
Let $N\ge1$ be dyadic, $R\ge2N$ and $|x|\le R$. As $P_{\le N}w=P_{\le N}P_{\le R}w$ and $\sigma(y)^{-1}\le C(1+|x-y|)^{10}$, Cauchy-Schwarz gives $|P_{\le N}w(t,x)|\le C_NR^{-\frac\gamma2+4\delta_p}$. For $R\to\infty$ this gives $P_{\le N}w(t,x)=0$ for all $t\in[0,T]$, $x\in\mathbb R$ and all dyadic $N$. So $w=0$ on $[0,T]\times\mathbb R$. $\square$

From now on $1<p\le\frac{21}4$, $\kappa=\kappa_p$, $\mathcal X=\mathcal X_{p,\kappa_p}$ and $\Gamma_0=\Lambda^{\frac14-\kappa_p}$, as in the proof of Theorem A.

**The limit is in $\mathcal X$.** Let $u$ be the limit in Theorem A. *Claim: almost surely $u\in\mathcal X$.* It suffices to consider one $T\in\mathbb N$. For $L\ge10$ the function $\tilde u_L(t)=u_L(t-T)$, $t\in[0,2T]$, is a solution with $\mathrm{Law}(\tilde u_L(0))=\mu_L$. So Lemma 2 (with $\delta=\delta_p$) and (0.5) (from Theorem B or
from (G1), as in the proof of Theorem A), both with $2T$ in place of $T$, show: for all large dyadic $R$ and all $L\ge4R^2$ the event $\mathcal B_{R,L}$ that
$$|u_L(t,x)|\le A_0\mathcal L(x)^{\frac12},\ \ |u_L(t,x)-u_L(t,y)|\le A_0\mathcal L(x)^{\frac12}|x-y|^{\frac12-\delta_p},\ \ |u_L(t,x)-u_L(t',x)|\le A_0\mathcal L(x)^{\frac12}|t-t'|^{\frac15},$$
$$\int_J\sup_{|x-x_0|\le D_0}|u_L|^{p-1}dt\le\Gamma_0\qquad(\text{all intervals }J\subset[-T,T],\ |J|\le\theta,\ |x_0|\le2R^2),$$
for all $t,t'\in[-T,T]$, $x,y\in\mathbb R$, $|x-y|\le1$, $|t-t'|\le1$, has probability $\ge1-CR^{-10}$. Let $\mathcal B_R$ be the same event for $u$. All these conditions are closed under locally uniform convergence. Hence $\limsup_{L\to\infty}\mathcal B_{R,L}\subset\mathcal B_R$ up to a null set and
$\mathbb P(\mathcal B_R)\ge\limsup_L\mathbb P(\mathcal B_{R,L})\ge1-CR^{-10}$. By Borel-Cantelli there is almost surely a random $R_1$ such that $\mathcal B_R$ holds for all dyadic $R\ge R_1$. This gives (X2), and (X1) with $A=A_0\sup_x(\log(R_1+|x|)/\log(2+|x|))^{1/2}<\infty$.

**(D2), (D3).** $C(\mathbb R)=C(\mathbb R;\mathbb C)$ and $C(\mathbb R\times\mathbb R;\mathbb C)$ with the topology of locally uniform convergence are Polish spaces. For fixed $T,A,R_1$ the set of all $u$ with (X1), (X2) is closed, so
$\mathcal X=\bigcap_{T\in\mathbb N}\bigcup_{A\in\mathbb N,R_1}(\dots)$ is a Borel set, and so is $\mathcal S:=\{u\in\mathcal X:u\text{ is a solution of (NLS)}\}$, because the set of solutions is closed. The map $r:\mathcal S\to C(\mathbb R)$, $r(u)=u(0)$, is continuous, and by (D1) it is injective. By the Lusin-Souslin theorem (an injective Borel map on a Borel subset of a Polish space
maps Borel sets to Borel sets) $\Sigma:=r(\mathcal S)$ is a Borel set and $r^{-1}:\Sigma\to\mathcal S$ is a Borel map. Put $S_t\varphi:=(r^{-1}\varphi)(t)$. This is a Borel map $\Sigma\to C(\mathbb R)$, and it is continuous in $t$. If $u\in\mathcal S$ and $s\in\mathbb R$, then $u(\cdot+s)\in\mathcal S$; so $S_s\varphi=u(s)\in\Sigma$ for $u=r^{-1}\varphi$, and
$r^{-1}(S_s\varphi)=u(\cdot+s)$, i.e. $S_tS_s\varphi=u(t+s)=S_{t+s}\varphi$. Now take a coupling as in Theorem A (it exists by (Q4)) with limit $u$. Almost surely $u\in\mathcal S$ and $u(0)=\varphi$, so $\varphi\in\Sigma$ and $u=r^{-1}(\varphi)$, i.e. $u(t)=S_t\varphi$ for all $t$. This is (D3), and it shows $\mu(\Sigma)=\mathbb P(\varphi\in\Sigma)=1$ and
$\mu(S_t^{-1}(E))=\mathbb P(S_t\varphi\in E)=\mathbb P(u(t)\in E)=\mu(E)$ for Borel $E\subset\Sigma$. $\square$

---

## 7. What this does and does not settle

* Settled for $5<p\le21/4$: the periodic solutions converge almost surely, locally uniformly, on every fixed time interval, for every coupling with (0.1); the law of the limit at every time is the Gibbs measure; the limit is given by a measure preserving flow on a set of full
  measure and is the only solution with these data in the class $\mathcal X$. So $p=5$ is not a threshold for the problem (BS, p. 4, state that beyond $p=5$ they know neither a proof nor an obstruction).
* Not settled: $p>21/4$, in particular the next odd power $p=7$. No obstruction is proved either. By Theorem C the problem for any $p>5$ is reduced to the one-solution estimate (0.5).
* The class $\mathcal X$ in Theorem D contains the averaged bound (X2). Uniqueness in the larger class given by (X1) alone is not claimed. (For $p<5$, (X2) follows from the pointwise bound $|u(t,x)|\le A\log(2+|x|)^{\frac2{p+3}}$, which the limit satisfies by (G1).)
* *Observation, not used and not proved here.* The number $21/4$ is not a natural threshold: with $\theta=\Lambda^{-a}$, $\ell=\Lambda^{-b}$, $K\approx\Lambda^k$, $n_*\approx\Lambda^\nu$ the exponent conditions of Section 3 form a linear program that is feasible for $p<5.35$. For larger $p$ the method, as it stands,
  loses in four places: the worst-case mass in the Morawetz estimate of one cell, the force of the high-frequency part on $v$ (Lemma 3(b)), the crude lower bound for the life-time of a peak (Step 1), and the factor $e^{C_1K|\{\chi\ne0\}|}$ of Lemma 1 (the ultraviolet
  part of the energy), which enters the union bound in Lemma 2.

## 8. New and not new

* From BS: Theorem 1.1 for $3\le p\le5$; the sup and Hoelder bounds (Q1), (Q2) and the coupling (Q4); the equation (4.2); the last step (Section 5 follows BS Section 6). From Bourgain (Comm. Math. Phys. 210 (2000), as described in BS): the strategy of comparing $u_L$ and
  $u_{L/2}$ and the use of the localized, frequency-truncated mass of $w$. Brascamp-Lieb (1976) for (Q3). Lemma 0 follows Bourgain's scheme for periodic Gibbs measures (truncation, invariance, uniform bounds, limit), without restriction on the power. The interaction Morawetz identity in one dimension is due to Colliander-Grillakis-Tzirakis and Planchon-Vega (2009); here only a localized version with a forcing term is
  used, and it is proved.
* New: Theorem B (time average of the maximum), Theorem C (criterion; the space-time weight $e^{-\phi}$ and the normal form for the high frequencies, which also remove the iteration in $R$ of BS Lemma 5.5), Theorem A for $5<p\le21/4$ (and for $1<p<3$, which BS expect "using minor modifications"), Theorem D.
* Known for $p>5$: weak solutions of (NLS) on the line whose law at every time is the Gibbs measure (Bourgain 2000, abstract; F. Cacciafesta, A.-S. de Suzzoni, Commun. Contemp. Math. 22 (2020), 1950012, arXiv:1512.02069v3, Theorem 1). Such methods give convergence in law of a subsequence
  (BS, Section 1.2), but not convergence of the whole sequence $u_L$, uniqueness, or a flow. New for $5<p\le21/4$ are the almost sure convergence of the whole sequence with a rate and for every coupling with (0.1), the uniqueness of the limit in $\mathcal X$, and the measure preserving flow.
* BS, Remark 1.5, refer to a formal proof in Lean by B. Bringmann (github.com/bbringmann/NLSInfiniteVolume, commit b7735c1). It contains BS Theorem 1.1 for $3\le p\le5$, BS Theorem 1.3 and the coupling for all $p>1$, and the periodic flow for $3\le p\le5$. Lemma 0 for $p>5$ is not covered there.
* Bourgain's paper of 2000 is not openly available and was not read. Its abstract says that it contains uniqueness for $p=3$; so no novelty is claimed for Theorem D at $p=3$.
* Literature search (29 and 30 December 2026; arXiv, hexagonmath.org, GitHub; see also Section 8 of `AUDIT.md`): no earlier or simultaneous result on convergence, uniqueness or a flow for $p>5$ was found.
