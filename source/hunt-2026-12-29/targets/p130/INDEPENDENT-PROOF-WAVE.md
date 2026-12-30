*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement of the claim and the open literature. It did not see `NOTE-WAVE-RANDOM-POTENTIAL.md` or the reports on it. The claim is Theorem 1 of that note for the cubic equation, V_1 = 0 and M large depending on K, with the actions prescribed up to a factor 1+o(1). The proof is different: it needs no normal form, and terms with small divisors are kept and controlled by a conditional expectation on small cells of the parameters, an idea of Tong and Li that both proofs use. Two other AI agents, started by the author, read an earlier version, and their remarks are worked in. The coordinating AI agent then read this text line by line and found no gap. It is unrefereed, and no human has checked it. sha256 of the original file: 76b3f4d090e976781b43905a894845c64403c9089e46540f65893b409448eeaa; only three phrases about the order that the agent was given are changed here. The second part is `INDEPENDENT-PROOF-WAVE-ANALYTIC.md`.*

# Full-dimensional invariant tori with polynomially decaying actions for the 1D cubic wave equation with a random potential

**Verdict: proved.** The full claim is proved below. The proof has not been refereed.

---

## 1. Result

**Setting.** On $0<x<\pi$, with Dirichlet conditions and $y$ real,

$$ y_{tt}-y_{xx}+V(x)y+\mu y^3=0 ,\qquad V=V_v(x)=-2\sum_{i\ge 1}v_i\cos(2ix), \tag{1.1}$$

with $v_i$ independent and uniform on $[-\kappa_i,\kappa_i]$. $\lambda_j(V)^2$ ($\lambda_j>0$) and $\psi_j$ are the Dirichlet eigenvalues and the real normalised eigenfunctions of $-d^2/dx^2+V$. For a sequence $(I_j)$ of actions put $a_j=(2I_j/\lambda_j)^{1/2}$. $\mathbb T^{\mathbb N}$ carries the product topology.

> **Claim** (the statement which was to be proved or disproved). Let $\kappa_i\ge c_0i^{-K}$ with $K>1$, $c_0>0$, and let $\sum_i\kappa_i$ be smaller than a small absolute constant. There is $M=M(K)<\infty$ such that for every sequence with $j^{-M}/2\le I_j\le j^{-M}$ and all small $\mu$ (depending on $K,c_0,M$), with probability at least $1-o(1)$ as $\mu\to0$, there are a continuous injective map $(Y,Z):\mathbb T^{\mathbb N}\to H^1_0(0,\pi)\times L^2(0,\pi)$ and rationally independent $\omega_j=\lambda_j(V)+o(1)$, uniformly in $j$, such that (i) for every $\theta$ the function $y(t)=Y(\theta+t\omega)$ is a solution of (1.1) with $y_t(t)=Z(\theta+t\omega)$; (ii) the $j$-th action of the torus is $I_j(1+o(1))$, uniformly in $j$; (iii) the Fourier coefficient of $\theta\mapsto\langle\psi_j,Y(\theta)\rangle$ at $e^{-i\theta_j}$ is $\frac{a_j}2(1+o(1))$, uniformly in $j$.

> **Theorem 1.** There is an absolute constant $r_*>0$ (here $r_*=1/2560$) with the following property. Let $K>1$, $c_0>0$, $\kappa_i\ge c_0 i^{-K}$ for all $i\ge1$, $\sum_i\kappa_i\le r_*$, and let $M\ge 10^9(K+1)$. There is $\mu_0=\mu_0(K,c_0)>0$ such that for every $0<\mu\le\mu_0$ and **every** sequence with $0<I_j\le j^{-M}$ $(j\ge1)$ there is an event $G$ with
> $$P(G)\ \ge\ 1-\mu^{1/6000},$$
> and for every $v\in G$ there are frequencies $\omega=(\omega_j)_{j\ge1}$ and a continuous injective map $(Y,Z):\mathbb T^{\mathbb N}\to H^1_0(0,\pi)\times L^2(0,\pi)$ such that
>
> * (0) $|\omega_j-\lambda_j(V)|\le \mu^{1/40}/j$ for all $j$, and the $\omega_j$ are rationally independent;
> * (i) for every $\theta\in\mathbb T^{\mathbb N}$, $y(t)=Y(\theta+t\omega)$, $t\in\mathbb R$, is a solution of (1.1) in $C(\mathbb R;H^1_0)\cap C^1(\mathbb R;L^2)$ and $y_t(t)=Z(\theta+t\omega)$;
> * (ii) the $j$-th action $\frac1{2\pi}\oint\int_0^\pi z\,dy\,dx:=\frac1{2\pi}\int_0^{2\pi}\langle Z,\partial_{\theta_j}Y\rangle_{L^2}\,d\theta_j$ over the $j$-th basic cycle of the torus (the other angles are fixed and arbitrary) is **equal** to $I_j$, for every $j$;
> * (iii) the Fourier coefficient of $\theta\mapsto\langle\psi_j,Y(\theta)\rangle$ at $e^{-i\theta_j}$ is $\frac{a_j}2(1+\vartheta_j)$ with $|\vartheta_j|\le\mu^{1/40}$ for all $j$;
> * (iv) with an absolute constant $C$, $\|(Y,Z)(\theta)-(Y,Z)(\theta')\|_{H^1_0\times L^2}\le C\sum_j(jI_j)^{1/2}|\theta_j-\theta'_j|$ for all $\theta,\theta'\in\mathbb R^{\mathbb N}$, and the difference between $(Y,Z)$ and the torus of the linear equation with the same actions is at most $C\mu^{1/40}\sum_j I_j^{1/2}$ in $H^1_0\times L^2$, uniformly on $\mathbb T^{\mathbb N}$.

By (iv) the curves $\theta_j\mapsto Y(\theta)\in H^1_0$ are Lipschitz, so the derivative in (ii) exists for almost every $\theta_j$ and is bounded.

> **Corollary 2** (almost every potential, all small $\mu$). Let $K,c_0,(\kappa_i),M$ be as in Theorem 1 and fix a sequence $0<I_j\le j^{-M}$. For almost every $v\in\prod_i[-\kappa_i,\kappa_i]$ there is $\mu_1(v)>0$ such that for **every** $0<\mu\le\mu_1(v)$ the statements (0)–(iv) of Theorem 1 hold with $c(\mu)I_j$ in place of $I_j$ (also in $a_j$) and with $2\mu^{1/40}$ in place of $\mu^{1/40}$, where the number $c(\mu)$ depends on $\mu$ only and $1\le c(\mu)\le1+\mu^{1/13000}$.

Corollary 2 is a short consequence of Theorem 1, of the Borel–Cantelli lemma and of the homogeneity of the nonlinearity; see Section 10.5.

In particular the Claim holds with $M(K)=10^9(K+1)$: only the upper bound $I_j\le j^{-M}$ is used, so the sequences with $j^{-M}/2\le I_j\le j^{-M}$ are covered. No attempt was made to optimise $M$, $\mu_0$ or the exponents $1/40$, $1/6000$. The event $G$ depends on the sequence $(I_j)$ and on $\mu$; $\mu_0$ and the bound for $P(G)$ do not depend on the sequence.

**Idea of the proof.** The torus is found by a KAM iteration in the complex coordinates $z_j$, uniformly for the systems with $N$ modes, $N\to\infty$. Two points make polynomial decay sufficient.

1. *Quasi-norms with a small exponent.* Fourier coefficients are measured in $\ell^s$ with a tiny absolute exponent $s$. If $M s\gg1$, a torus with $|z_j|\sim j^{-M/2}$ has finite $\ell^s$ size, with room for a polynomial weight. A small divisor $\ge 2^{-H}$ then costs only the factor $2^{sH}$.
2. *Small divisors are not excluded but postponed.* At scale $H$ all Fourier modes whose divisor is $<2^{-H}$ are left in the perturbation. One such failure has probability $\le 2^{-H/4}$, uniformly in the mode, and this gain is **not** raised to the power $s$. Hence, on average over small cells of the parameter space, the total $\ell^s$ size of the postponed terms is $\le2^{-H/4}$, which is much smaller than any power $2^{-CsH}$ needed by the iteration. No Diophantine condition is imposed on the frequency of the torus.

**Conventions.** $C$ denotes absolute constants $\ge1$, which may differ at each occurrence; dependence on other quantities is always displayed. $\log_2$ is the logarithm to base 2. "$H_0$ large" means: larger than a constant which depends only on $K$ and $c_0$; $H_0$ is a multiple of $\log_2(1/\mu)$, see (6.2). Such lower bounds for $H_0$ are imposed finitely many times, and they never depend on the number $N$ of modes, on the mode index $j$, on the iteration step or on the sequence $(I_j)$. The letter $K$ is always the exponent in $\kappa_i\ge c_0i^{-K}$; Fourier indices are denoted by $k$. Some letters denote several objects, which the context separates: $P(\cdot)$ is the probability, $P$ without argument the perturbation (3.3), and $P_a,P_{\le1},P_{\ge2}$ are projections; $D$ is a parameter domain, $Df$ a derivative and $D_i$ a series in Section 8.4; $A_j$ are amplitudes, but $A,B$ in Section 4.3 are series; $Y$ is the map of Theorem 1, the function in (3.1), and a series in (5.3); $\eta_{jl}$ are coefficients (Section 2) and $\eta$ is a number (Section 9); $[[\cdot]]$ is the norm (4.5) of Hamiltonians and $[\![\cdot]\!]$ the norm (9.4) of maps.

**Reductions.** Since $j^{-M}\le j^{-M_1}$ for $M\ge M_1$, we may and do assume that $M=M_1(K)$, the number defined in (6.1), which is $\le10^9(K+1)$. Replacing $y$ by $\mu^{-1/2}y$ we obtain the equation

$$ y_{tt}-y_{xx}+V(x)y+y^3=0, \tag{1.2}$$

for which the prescribed actions are $\mu I_j$. We put

$$ A_j:=(\mu I_j)^{1/2},\qquad 0<A_j\le \mu^{1/2}j^{-M/2}. \tag{1.3}$$

---
## 2. The linear operator

Let $\varphi_j(x)=\sqrt{2/\pi}\,\sin jx$, $j\ge1$. A direct computation gives, for $V_v=-2\sum_i v_i\cos 2ix$,

$$ \int_0^\pi\varphi_j V_v\varphi_l\,dx=W(v)_{jl}:=v_{(j+l)/2}-v_{|j-l|/2},\qquad v_a:=0\ \text{ if } a\notin\{1,2,3,\dots\}. \tag{2.1}$$

The right side makes sense for every $v\in\ell^\infty(\mathbb N;\mathbb C)$, and $|W(v)_{jl}|\le2|v|_\infty$, $W(v)_{jj}=v_j$. Put $r_*:=1/2560$. For $l\ne j$,

$$ |l^2-j^2|\ge3,\qquad \sum_{l\ge1,\,l\ne j}\frac1{|l^2-j^2|}\le2 . \tag{2.2}$$

(For $l<j$: $\sum_{l<j}\frac1{(j-l)(j+l)}\le\frac{1+\ln j}{j}\le1$; for $l>j$: $\sum_{n\ge1}\frac1{n(n+2j)}\le\sum_n\frac1{n(n+2)}=\frac34$.)

**Lemma 2.1.** For $v\in\ell^\infty(\mathbb N;\mathbb C)$, $|v|_\infty\le4r_*$, and $j\ge1$ there are $\Lambda_j(v)\in\mathbb C$ and $(\eta_{jl}(v))_{l\ge1}$ with $\eta_{jj}=1$ such that:

* (a) $l^2\eta_{jl}+\sum_{l'}W(v)_{ll'}\eta_{jl'}=\Lambda_j\eta_{jl}$ for all $l\ge1$; $\ |\Lambda_j-j^2|\le4|v|_\infty$; $\ |\eta_{jl}|\le 5|v|_\infty/|j^2-l^2|$ for $l\neq j$.
* (b) $\Lambda_j$ and $\eta_{jl}$ are continuous on $\{|v|_\infty\le4r_*\}\subset\ell^\infty$ and are analytic functions of $\zeta$ when $v$ depends analytically on finitely many complex parameters $\zeta$ and stays in this ball.
* (c) If $|v|_\infty\le 2r_*$, $d\in\ell^\infty(\mathbb N;\mathbb C)$, $|d|_\infty\le1$, then $\big|\frac{d}{d\zeta}\Lambda_j(v+\zeta d)|_{\zeta=0}-d_j\big|\le\frac1{16}$.
* (d) If $v$ is real and $\sum_i|v_i|\le r_*$, then $\Lambda_j(v)=\lambda_j(V_v)^2$ and $\psi_j=c_j\sum_l\eta_{jl}\varphi_l$, $c_j=(\sum_l\eta_{jl}^2)^{-1/2}$, is a real normalised eigenfunction for $\lambda_j(V_v)^2$. The $\psi_j$ form an orthonormal basis of $L^2(0,\pi)$ and $\psi_j\in H^2\cap H^1_0$.

*Proof.* Fix $j$, let $\varrho=|v|_\infty\le4r_*=1/640$, and consider on $\mathcal X=\{(\Lambda,\eta):|\Lambda-j^2|\le\frac12,\ \eta=(\eta_l)_{l\ne j},\ |\eta|_1:=\sum|\eta_l|\le1\}$ the map $(\Lambda,\eta)\mapsto(\Lambda',\eta')$,
$$ \Lambda'=j^2+W_{jj}+\sum_{l'\ne j}W_{jl'}\eta_{l'},\qquad \eta'_l=-\frac{W_{lj}+\sum_{l'\neq j}W_{ll'}\eta_{l'}}{l^2-\Lambda}.$$
By (2.2), $|l^2-\Lambda|\ge\frac56|l^2-j^2|$. Hence $|\Lambda'-j^2|\le4\varrho\le\frac12$, $|\eta'_l|\le 4\varrho\cdot\frac65/|l^2-j^2|\le5\varrho/|l^2-j^2|$ and $|\eta'|_1\le10\varrho\le1$. For two elements of $\mathcal X$,
$$|\Lambda'-\tilde\Lambda'|\le2\varrho|\eta-\tilde\eta|_1,\qquad |\eta'-\tilde\eta'|_1\le\sum_{l\ne j}\Big(\frac{6}{5}\,\frac{2\varrho|\eta-\tilde\eta|_1}{|l^2-j^2|}+\frac{36}{25}\,\frac{4\varrho|\Lambda-\tilde\Lambda|}{|l^2-j^2|^2}\Big)\le5\varrho|\eta-\tilde\eta|_1+4\varrho|\Lambda-\tilde\Lambda| .$$
So the map is a contraction with constant $7\varrho\le\frac12$ in the metric $|\Lambda-\tilde\Lambda|+|\eta-\tilde\eta|_1$. Its fixed point gives (a). The map depends Lipschitz continuously on $v\in\ell^\infty$, uniformly on $\mathcal X$, which gives continuity; the iterates starting from $(j^2,0)$ are analytic in the parameters and converge uniformly, which gives (b).

(c) $\Lambda_j=j^2+v_j+g_j(v)$ with $g_j=\sum_{l'\ne j}W_{jl'}\eta_{jl'}$, $|g_j|\le2\varrho\cdot5\varrho\cdot2=20\varrho^2$. For $|\zeta|<2r_*$ we have $|v+\zeta d|_\infty\le4r_*$, so $|g_j(v+\zeta d)|\le320r_*^2$ and Cauchy's estimate gives $|\frac{d}{d\zeta}g_j|_{\zeta=0}|\le160r_*=\frac1{16}$.

(d) $V_v$ is continuous with $|V_v|\le2\sum|v_i|\le2r_*$, the iterates above are real, and $u=\sum_l\eta_{jl}\varphi_l\in L^2$. By (a), $l^2\eta_{jl}=\Lambda_j\eta_{jl}-\langle\varphi_l,V_vu\rangle$ is square summable in $l$, so $u\in H^2\cap H^1_0$ and $-u''+V_vu=\Lambda_ju$. By the min–max principle $|\lambda_n^2-n^2|\le2r_*$ for all $n$. Since $|\Lambda_j-j^2|\le\frac12$ and $|n^2-j^2|\ge3$ for $n\ne j$, we get $\Lambda_j=\lambda_j^2$. The rest is standard. $\square$

We put $\lambda_j(v):=\Lambda_j(v)^{1/2}$ (principal branch), $c_j(v)=(\sum_l\eta_{jl}^2)^{-1/2}$ and $\psi_j(v)=c_j\sum_l\eta_{jl}\varphi_l$ also for complex $|v|_\infty\le4r_*$. By (a), $|\Lambda_j-j^2|\le\frac1{160}$ and $|\sum_{l\ne j}\eta_{jl}^2|\le(10\varrho)^2\le\frac1{4096}$. Hence these functions are analytic in the sense of (b), $|c_j|\le2$, and, since $|\lambda_j+j|\ge j$,

$$ |\lambda_j(v)-j|\le\frac1{160\,j},\qquad |\lambda_j(v)|\ge0.99\,j . \tag{2.3}$$

(No complex conjugation is used in the definition of $c_j$ and $\psi_j$.) For complex $|v|_\infty\le 4r_*$ let
$$\Omega_{j_1j_2j_3j_4}(v):=\int_0^\pi\psi_{j_1}\psi_{j_2}\psi_{j_3}\psi_{j_4}\,dx .$$

**Lemma 2.2.** There is an absolute constant $C_2$ with
$$\sum_{b\ge1}b^{1/2}\sup_{|v|_\infty\le4r_*}|\Omega_{b\,j_1j_2j_3}(v)|\le C_2\,(j_1j_2j_3)^{1/2}\qquad(j_1,j_2,j_3\ge1).$$

*Proof.* Put $e_{jj}=1$ and $e_{jl}=|j^2-l^2|^{-1}$ for $l\ne j$. By Lemma 2.1(a), $|\eta_{jl}|\le e_{jl}$ (as $5\varrho\le1$), and $e_{jl}=e_{lj}$. For all $j$
$$ \sum_{l\ge1}e_{jl}(l/j)^{1/2}\le5. \tag{2.4}$$
Indeed the terms $l\le j$ contribute at most $1+1$, and the terms $l=j+n$ at most $\sum_{n\ge1}\frac{(1+n/j)^{1/2}}{n(n+2j)}\le\sum_{n\ge1}\frac{(1+n)^{1/2}}{n(n+2)}\le\sum_n n^{-3/2}\le 3$.

The integral $\int_0^\pi\varphi_{b'}\varphi_{i'}\varphi_{j'}\varphi_{l'}dx$ is bounded by $\frac{4}{\pi^2}\cdot\pi\le2$ and vanishes unless $\pm b'\pm i'\pm j'\pm l'=0$ for some choice of the signs. So for given $(i',j',l')$ there are at most 8 admissible $b'$, and they satisfy $b'\le i'+j'+l'\le3i'j'l'$. Using $|c_j|\le2$ and (2.4) (first for the sum over $b$, with $e_{bb'}=e_{b'b}$, then for the sums over $i',j',l'$),
$$\sum_bb^{1/2}\sup_v|\Omega_{bj_1j_2j_3}|\le16\cdot2\sum_{i',j',l'}e_{j_1i'}e_{j_2j'}e_{j_3l'}\sum_{b'}\sum_bb^{1/2}e_{bb'}\le160\cdot8\sqrt3\sum_{i',j',l'}e_{j_1i'}e_{j_2j'}e_{j_3l'}(i'j'l')^{1/2}\le160\cdot8\sqrt3\cdot125\,(j_1j_2j_3)^{1/2},$$
where $b'$ runs over the admissible values only. $\square$

---
## 3. The systems with $N$ modes

Let $N\ge1$ and $v=(v_1,\dots,v_N)$, identified with $(v_1,\dots,v_N,0,0,\dots)$. For real $v$ in the box $\prod_{i\le N}[-\kappa_i,\kappa_i]$ consider the Galerkin system in the eigenbasis of $V_v$ (which depends on $N$),

$$ \ddot y_j+\lambda_j^2y_j+\int_0^\pi\psi_jY^3dx=0\quad(1\le j\le N),\qquad Y=\sum_{l\le N}y_l\psi_l . \tag{3.1}$$

With $p_j=\dot y_j$ it is the Hamiltonian system $\dot y_j=\partial_{p_j}H$, $\dot p_j=-\partial_{y_j}H$ of $H=\frac12\sum(p_j^2+\lambda_j^2y_j^2)+\frac14\int_0^\pi Y^4dx$. Introduce

$$ z_j=\Big(\frac{\lambda_j}2\Big)^{1/2}y_j+\frac{i}{(2\lambda_j)^{1/2}}\,p_j,\qquad y_j=\frac{z_j+\bar z_j}{(2\lambda_j)^{1/2}},\qquad p_j=\frac1i\Big(\frac{\lambda_j}2\Big)^{1/2}(z_j-\bar z_j). \tag{3.2}$$

Then $\sum_jdy_j\wedge dp_j=i\sum_jdz_j\wedge d\bar z_j$, the equations are $\dot z_j=-i\,\partial_{\bar z_j}H$, $\dot{\bar z}_j=i\,\partial_{z_j}H$, and

$$ H=\sum_{j\le N}\lambda_jz_j\bar z_j+P,\qquad P=\frac14\int_0^\pi\Big(\sum_{j\le N}(2\lambda_j)^{-1/2}(z_j+\bar z_j)\psi_j\Big)^4dx . \tag{3.3}$$

**Letters.** From now on $z=(z_j)$ and $\bar z=(\bar z_j)$ are treated as independent complex variables; the *real* phase space is $\{\bar z_j=\overline{z_j}\}$. Let $\mathfrak L=\{1,\dots,N\}\times\{+,-\}$. For a letter $\mathfrak a=(j,\sigma)$ write $[\mathfrak a]=j$, $\bar{\mathfrak a}=(j,-\sigma)$, $\chi(\mathfrak a)=\sigma e_j\in\mathbb Z^N$, and $z_{(j,+)}=z_j$, $z_{(j,-)}=\bar z_j$. So a point of the (complex) phase space is $\zeta=(\zeta_{\mathfrak a})\in\mathbb C^{\mathfrak L}$. We use the two norms

$$ |\zeta|_0=\sum_{\mathfrak a}|\zeta_{\mathfrak a}|\ \le\ |\zeta|_1=\sum_{\mathfrak a}[\mathfrak a]\,|\zeta_{\mathfrak a}| . \tag{3.4}$$

For a function $G(\zeta)$ let $X_G$ be its Hamiltonian vector field: $(X_G)_{(j,+)}=-i\,\partial_{(j,-)}G$, $(X_G)_{(j,-)}=i\,\partial_{(j,+)}G$. With

$$ \{F,G\}:=-i\sum_{j}\big(\partial_{(j,+)}F\,\partial_{(j,-)}G-\partial_{(j,-)}F\,\partial_{(j,+)}G\big) \tag{3.5}$$

one has $\frac{d}{dt}G=\{G,F\}$ along the flow $\Phi^t_F$ of $X_F$.

**The torus.** Let
$$ z_0(\theta)\in\mathbb C^{\mathfrak L},\qquad z_0(\theta)_{(j,\pm)}=A_je^{\mp i\theta_j},\quad \theta\in\mathbb T^N;\qquad T=z_0(\mathbb T^N);\qquad J_j:=z_j\bar z_j-A_j^2 . \tag{3.6}$$
By (3.2), $z_j=A_je^{-i\theta_j}$ means $y_j=(2/\lambda_j)^{1/2}A_j\cos\theta_j$, $p_j=-(2\lambda_j)^{1/2}A_j\sin\theta_j$, so
$$ \oint p_j\,dy_j=2\pi A_j^2=2\pi\,\mu I_j\quad\text{over }\theta_j\in[0,2\pi]. \tag{3.7}$$
$T$ does not depend on $v$ and is the torus of the linear equation with actions $A_j^2=\mu I_j$. For $\rho>0$ let
$$ \mathcal T_\rho:=\{z_0(\theta)+h:\ \theta\in\mathbb T^N,\ h\in\mathbb C^{\mathfrak L},\ |h|_0<\rho\}, $$
an open neighbourhood of $T$ in $\mathbb C^{\mathfrak L}$. For $\omega\in\mathbb C^N$ put $\langle\omega,J\rangle=\sum_j\omega_jJ_j$. Hamiltonians are considered modulo constants, so that by (3.3) $H=\langle\lambda,J\rangle+P$.

---
## 4. Majorants, quasi-norms, brackets and flows

Throughout this section $N$ is fixed, but **no constant depends on $N$**. $s$ is a number with $0<s\le\frac1{100}$ (fixed in (6.1)).

### 4.1 The basis $U_kJ^m$

For $k\in\mathbb Z^N$ let
$$U_k:=\prod_{k_j>0}z_j^{k_j}\prod_{k_j<0}\bar z_j^{\,|k_j|},\qquad J^m:=\prod_jJ_j^{m_j}\ (m\in\mathbb N_0^N),\qquad |k|_1=\sum_j|k_j|.$$
Every monomial in $(z,\bar z)$ is $U_k\prod_j(z_j\bar z_j)^{c_j}=U_k\prod_j(A_j^2+J_j)^{c_j}$, so every polynomial has a unique representation $\sum c_{k,m}U_kJ^m$. We have the rules

$$ U_kU_{k'}=U_{k+k'}\prod_{j:\,k_jk'_j<0}(A_j^2+J_j)^{\min(|k_j|,|k'_j|)}, \tag{4.1}$$
$$ \partial_{\mathfrak a}U_k=|k_j|\,U_{k-\chi(\mathfrak a)}\ \text{ if }\sigma k_j>0,\quad =0\text{ otherwise};\qquad \partial_{\mathfrak a}J_l=\delta_{jl}\,U_{-\chi(\mathfrak a)}\qquad(\mathfrak a=(j,\sigma)). \tag{4.2}$$

In particular products and derivatives of polynomials whose coefficients in this basis are $\ge0$ have again coefficients $\ge0$ in this basis, and $\partial_{\mathfrak a}(U_kJ^m)$ contains only terms $U_{k-\chi(\mathfrak a)}J^{m'}$. We call $|m|_1$ the $J$*-degree*. On $T$ we have $J=0$ and $U_k(z_0(\theta))=A^{|k|}e^{-ik\cdot\theta}$ with $A^{|k|}:=\prod_jA_j^{|k_j|}$.

Let $D$ be an open set of parameters $v\in\mathbb C^N$. We consider series
$$ G=\sum_{(k,m)\neq(0,0)}c_{k,m}(v)\,U_kJ^m,\qquad c_{k,m}:D\to\mathbb C\text{ bounded and analytic},\tag{4.3}$$
modulo constants. $P_aG$, $P_{\le1}G$, $P_{\ge2}G$ denote the parts of $J$-degree $a$, $\le1$, $\ge2$. The **majorant** of $G$ on $D$ is the series with constant coefficients
$$|G|=|G|_D:=\sum\sup_{v\in D}|c_{k,m}(v)|\,U_kJ^m .$$
A series with constant coefficients $\ge0$ is called *nonnegative*. For nonnegative $B$ and $G$ as in (4.3) we write $G\prec B$ if each coefficient of $|G|$ is at most the corresponding coefficient of $B$.

### 4.2 The quasi-norm

For a nonnegative $B$, letters $\mathfrak b,\mathfrak a_1,\dots,\mathfrak a_p$ and $k\in\mathbb Z^N$, let
$$ B[\mathfrak b;\mathfrak a_1\dots\mathfrak a_p]_k\in[0,\infty] $$
be the $k$-th Fourier coefficient (coefficient of $e^{-ik\cdot\theta}$) of $\partial_{\mathfrak b}\partial_{\mathfrak a_1}\cdots\partial_{\mathfrak a_p}B$ at $z_0(\theta)$; that is, $A^{|k|}$ times the coefficient of $U_kJ^0$ in $\partial_{\mathfrak b}\partial_{\mathfrak a_1}\cdots\partial_{\mathfrak a_p}B$. It is $\ge0$, and by (4.2):

$$ \text{a term }U_{k'}J^m\text{ of }B\text{ contributes to }B[\mathfrak b;\mathfrak a_1\dots\mathfrak a_p]_k\text{ only if }k'=k+\chi(\mathfrak b)+\sum_i\chi(\mathfrak a_i)\ \text{ and }\ |m|_1\le p+1. \tag{4.4}$$

A *weight* is a function $w(k)=\prod_j\xi_j^{-s|k_j|}$ on $\mathbb Z^N$ with numbers $0<\xi_j\le1$. Then $w\ge1$, $w(0)=1$, $w(k+k')\le w(k)w(k')$. For $G$ as in (4.3), a weight $w$ and $\rho>0$ let

$$ g_{p,k}(G;\rho):=\frac{\rho^{p-1}}{p!}\ \sup_{\mathfrak a_1,\dots,\mathfrak a_p}\ \sum_{\mathfrak b}\,[\mathfrak b]\ |G|[\mathfrak b;\mathfrak a_1\dots\mathfrak a_p]_k ,\qquad
[[G]]_{w,\rho}:=\sum_{p\ge0}\sum_{k\in\mathbb Z^N}w(k)\,g_{p,k}(G;\rho)^s . \tag{4.5}$$

We call the $g_{p,k}$ the *entries* of $G$. If it is necessary to indicate the parameter domain we write $[[G]]_{w,\rho;D}$. The entries with $p=0$ describe the vector field on $T$, those with $p=1$ its first derivative on $T$, etc.

**Lemma 4.1.** (a) If $G\prec B$ then $[[G]]_{w,\rho}\le[[B]]_{w,\rho}$. $[[\sum_iG_i]]\le\sum_i[[G_i]]$ for finite and countable sums. $[[cG]]=|c|^s[[G]]$. If $r_{k,m}(v)$ are analytic with $|r_{k,m}|\le R$, then $[[\sum r_{k,m}c_{k,m}U_kJ^m]]\le R^s[[G]]$; in particular $P_a$, $P_{\le1}$, $P_{\geq2}$ and the restriction to any set of indices $(k,m)$ do not increase $[[\cdot]]$.

(b) For $0<\rho'\le\rho$: $[[G]]_{w,\rho'}\le(\rho/\rho')^s[[G]]_{w,\rho}$. If $G=P_{\ge2}G$ then $[[G]]_{w,\rho'}\le[[G]]_{w,\rho}$. If $w'\le w$ then $[[G]]_{w',\rho}\le[[G]]_{w,\rho}$.

(c) If $G=\sum_jc_jJ_j$ then $j\,\sup_D|c_j|\le[[G]]_{w,\rho}^{1/s}$ for all $j$.

(d) Let $f=[[G]]_{w,\rho}<\infty$. For $v\in D$ the series $G$ and its termwise derivatives converge absolutely on $\mathcal T_\rho$, $G$ is analytic there, and with $\|B\|_{0\to1}:=\sup_{\mathfrak a}\sum_{\mathfrak b}[\mathfrak b]|B_{\mathfrak b\mathfrak a}|$ for matrices,
$$ |X_G(\zeta)|_1\le\rho f^{1/s}\ \ (\zeta\in\mathcal T_\rho),\qquad \|DX_G(\zeta)\|_{0\to1}\le f^{1/s}\ \ (\zeta\in\mathcal T_{\rho/2}). $$

*Proof.* (a) The coefficients of $\partial_{\mathfrak b}\partial_{\mathfrak a_1}\cdots(U_kJ^m)$ are $\ge0$, so the entries are monotone and countably subadditive in $|G|$; and $(\sum x_i)^s\le\sum x_i^s$. The sum $\sum_iG_i$ is meant coefficientwise. If $\sum_i[[G_i]]<\infty$, it converges absolutely and uniformly on $D$ (so the coefficients of the sum are again bounded and analytic), because every coefficient is controlled by an entry: for $m\ne0$ the coefficient $c_{k,m}$ contributes $\ge\sup_D|c_{k,m}|\,m!\,A^{|k|}A^m$ to $\sum_{k''}|G|[\mathfrak b;\mathfrak a_1\ldots\mathfrak a_p]_{k''}$ if $(\mathfrak b,\mathfrak a_1,\dots,\mathfrak a_p)$ contains $(j,+)$ exactly $m_j$ times; for $m=0$, $k_j\ne0$ it contributes $\sup_D|c_{k,0}|\,|k_j|A^{|k|}/A_j$ to an entry with $p=0$; and all $A_j>0$. The other statements are clear.

(b) The entries with $p\ge1$ do not increase when $\rho$ decreases, those with $p=0$ are multiplied by $\rho/\rho'$, and they vanish if $G=P_{\ge2}G$ by (4.4).

(c) $|G|[(j,-);(j,+)]_0\geq\sup|c_j|$, so $g_{1,0}(G;\rho)\ge j\sup|c_j|$, and $w(0)=1$.

(d) Let $\zeta=z_0(\theta)+h$, $|h|_0<\rho$, and $x_{(j,\pm)}=A_j+|h_{(j,\pm)}|$. Then $|\zeta_{\mathfrak a}|\le x_{\mathfrak a}$ and $|J_j(\zeta)|=|A_je^{-i\theta_j}h_{(j,-)}+A_je^{i\theta_j}h_{(j,+)}+h_{(j,+)}h_{(j,-)}|\le x_{(j,+)}x_{(j,-)}-A_j^2=J_j(x)$. So the absolute values of the terms of $G$ and of its termwise derivatives at $\zeta$ are bounded by the corresponding terms of $|G|$ at $x$. All Taylor coefficients of $U_kJ^m$ at the point $x^0=(A_{[\mathfrak a]})_{\mathfrak a}=z_0(0)$ are $\ge0$; hence
$$ \sum_{\mathfrak b}[\mathfrak b]\,\partial_{\mathfrak b}|G|(x)=\sum_{p}\frac1{p!}\sum_{\mathfrak a_1,\dots,\mathfrak a_p}|h_{\mathfrak a_1}|\cdots|h_{\mathfrak a_p}|\sum_k\sum_{\mathfrak b}[\mathfrak b]\,|G|[\mathfrak b;\mathfrak a_1\dots\mathfrak a_p]_k\le\sum_p|h|_0^p\,\rho^{1-p}\sum_kg_{p,k}(G;\rho)\le\rho\sum_{p,k}g_{p,k}\le\rho f^{1/s}, $$
because $\sum x_i\le(\sum x_i^s)^{1/s}$ and $w\ge1$. Moreover $|G|(x^0)=\sum_{k\ne0}|c_{k,0}|A^{|k|}\le\sum_{\mathfrak b}A_{[\mathfrak b]}\partial_{\mathfrak b}|G|(x^0)<\infty$ and $|G|(x)-|G|(x^0)=\int_0^1\sum_{\mathfrak b}|h_{\mathfrak b}|\partial_{\mathfrak b}|G|(x^0+\tau|h|)d\tau<\infty$. This proves absolute convergence and the first bound. The convergence is locally uniform, because for $h$ near a given $h^0$ one can use the common point with the coordinates $A_{[\mathfrak a]}+|h^0_{\mathfrak a}|+\epsilon$, $\epsilon>0$ small, in place of $x$. In the same way, for $|h|_0<\rho/2$,
$$\sum_{\mathfrak b}[\mathfrak b]\,\partial_{\mathfrak b}\partial_{\mathfrak a}|G|(x)\le\sum_p\frac{|h|_0^p}{p!}(p+1)!\,\rho^{-p}\sum_kg_{p+1,k}(G;\rho)\le\sum_p(p+1)2^{-p}\sum_kg_{p+1,k}\le f^{1/s}.\qquad\square$$

### 4.3 Brackets

For nonnegative $A,B$ let
$$ \langle A,B\rangle:=\sum_{\mathfrak c\in\mathfrak L}\partial_{\mathfrak c}A\;\partial_{\bar{\mathfrak c}}B , $$
a nonnegative series (modulo constants; its coefficients lie in $[0,\infty]$, and by (b) below they are finite if the quasi-norms of $A$ and $B$ are finite).

**Lemma 4.2.** (a) $\{A,B\}\prec\langle|A|,|B|\rangle$. (b) For nonnegative $A,B$ and $0<\rho'<\rho$
$$ [[\langle A,B\rangle]]_{w,\rho'}\le2\Big(\frac{\rho^2}{\rho'(\rho-\rho')}\Big)^s[[A]]_{w,\rho}[[B]]_{w,\rho}. $$

*Proof.* (a) By bilinearity it is enough to compare $\{\mathsf A,\mathsf B\}$ with $\langle\mathsf A,\mathsf B\rangle$ for $\mathsf A=U_kJ^m$, $\mathsf B=U_{k'}J^{m'}$. By (4.2), $\{J_j,U_{k'}\}=ik'_jU_{k'}$, $\{U_k,J_j\}=-ik_jU_k$, $\{J_j,J_l\}=0$. So
$$\{\mathsf A,\mathsf B\}=J^{m+m'}\{U_k,U_{k'}\}+i\sum_j(m_jk'_j-m'_jk_j)J^{m+m'-e_j}U_kU_{k'} .$$
On the other hand, by the Leibniz rule and $\sum_{\mathfrak c:[\mathfrak c]=j}z_{\bar{\mathfrak c}}\,\partial_{\bar{\mathfrak c}}U_{k'}=|k'_j|U_{k'}$,
$$\langle\mathsf A,\mathsf B\rangle=J^{m+m'}\sum_{\mathfrak c}\partial_{\mathfrak c}U_k\partial_{\bar{\mathfrak c}}U_{k'}+\sum_j(m_j|k'_j|+m'_j|k_j|)J^{m+m'-e_j}U_kU_{k'}+U_kU_{k'}\sum_{\mathfrak c}\partial_{\mathfrak c}J^m\,\partial_{\bar{\mathfrak c}}J^{m'} ,$$
with all products nonnegative in the basis. The coefficients of $\{U_k,U_{k'}\}$ are bounded by those of $\sum_{\mathfrak c}\partial_{\mathfrak c}U_k\partial_{\bar{\mathfrak c}}U_{k'}$ by (3.5) and the triangle inequality. This gives (a).

(b) Let $\alpha_{p,k}=g_{p,k}(A;\rho)$, $\beta_{p,k}=g_{p,k}(B;\rho)$, $\gamma_{p,k}=g_{p,k}(\langle A,B\rangle;\rho)$. By the Leibniz rule, $\partial_{\mathfrak b}\partial_{\mathfrak a_1}\cdots\partial_{\mathfrak a_p}\langle A,B\rangle$ is the sum over $S\subset\{1,\dots,p\}$ and $\mathfrak c$ of
$$ \big(\partial_{\mathfrak b}\partial_{\mathfrak a_S}\partial_{\mathfrak c}A\big)\big(\partial_{\mathfrak a_{S^c}}\partial_{\bar{\mathfrak c}}B\big)+\big(\partial_{\mathfrak a_S}\partial_{\mathfrak c}A\big)\big(\partial_{\mathfrak b}\partial_{\mathfrak a_{S^c}}\partial_{\bar{\mathfrak c}}B\big).$$
Fourier coefficients of products on $T$ are convolutions of nonnegative sequences. For $|S|=a$ the first term gives, for each pair $k_1+k_2=k$,
$$\sum_{\mathfrak c}\Big(\sum_{\mathfrak b}[\mathfrak b]A[\mathfrak b;\mathfrak a_S\mathfrak c]_{k_1}\Big)B[\bar{\mathfrak c};\mathfrak a_{S^c}]_{k_2}\le(a+1)!\,\rho^{-a}\alpha_{a+1,k_1}\cdot(p-a)!\,\rho^{1-p+a}\beta_{p-a,k_2},$$
where we took the supremum over $\mathfrak c$ in the first factor and used $1\le[\mathfrak c]$ in the second one. There are $\frac{p!}{a!(p-a)!}$ sets $S$ with $|S|=a$. The second term is treated in the same way with the roles of $A$ and $B$ exchanged. So
$$\gamma_{p,k}\le\sum_{a=0}^p\ \sum_{k_1+k_2=k}\big[(a+1)\,\alpha_{a+1,k_1}\beta_{p-a,k_2}+(p-a+1)\,\alpha_{a,k_1}\beta_{p-a+1,k_2}\big].$$
Let $x=\rho'/\rho$. Then $g_{p,k}(\langle A,B\rangle;\rho')=x^{p-1}\gamma_{p,k}$ and $(p+1)x^{p-1}\le x^{-1}(1+x+\dots+x^p)\le\frac1{x(1-x)}$. Taking the $s$-th power (subadditive), multiplying by $w(k)\le w(k_1)w(k_2)$ and summing over $p$ and $k$ we get (b), since $(p,a)\mapsto(a+1,p-a)$ and $(p,a)\mapsto(a,p-a+1)$ are injective. $\square$

If $A,B$ are as in (4.3) with finite $[[A]]_{w,\rho}$, $[[B]]_{w,\rho}$, then by Lemma 4.2 and the proof of Lemma 4.1(a) the coefficients of $\{A,B\}$ are series which converge absolutely and uniformly on $D$; so $\{A,B\}$ is again of the form (4.3).

For nonnegative $F,G$ let $L_FG:=\langle G,F\rangle$. For $\operatorname{ad}_FG:=\{G,F\}$ we have $\operatorname{ad}_F^lG\prec L_{|F|}^l|G|$.

**Lemma 4.3.** For nonnegative $F,G$ and $l\ge1$: $\ \big[\big[\tfrac1{l!}L_F^lG\big]\big]_{w,\rho/2}\le\big(3\,[[F]]_{w,\rho}\big)^l\,[[G]]_{w,\rho}.$

*Proof.* Let $\rho_i=\rho(1-\frac{i}{2l})$, $0\le i\le l$. Apply Lemma 4.2(b) from $\rho_i$ to $\rho_{i+1}$: the factor is at most $2\big(\rho^2/(\frac\rho2\cdot\frac\rho{2l})\big)^s=2(4l)^s$, and $[[F]]_{w,\rho_i}\le2^s[[F]]_{w,\rho}$ by Lemma 4.1(b). So $[[\frac1{l!}L_F^lG]]_{w,\rho/2}\le\big(\frac{(8l)^l}{l!}\big)^s(2[[F]]_{w,\rho})^l[[G]]_{w,\rho}$, and $\frac{(8l)^l}{l!}\le(8e)^l$, $2(8e)^s\le3$ for $s\le\frac1{100}$. $\square$

### 4.4 Flows

**Lemma 4.4.** Let $F$ be as in (4.3), $[[F]]_{w,\rho}\le\frac18$, and fix $v\in D$. For complex $|t|\le2$ the flow $\Phi^t_F$ is defined on $\mathcal T_{\rho/2}$ and analytic, and $|\Phi_F^t(\zeta)-\zeta|_1\le|t|\rho\,[[F]]_{w,\rho}^{1/s}$; so $\Phi_F^t(\mathcal T_{\rho/2})\subset\mathcal T_{3\rho/4}$. If $[[G]]_{w,\rho}<\infty$, or if $G=\langle\omega,J\rangle$ with $\omega\in\mathbb C^N$, then
$$ G\circ\Phi_F^1=\sum_{l\ge0}\frac1{l!}\operatorname{ad}_F^lG\qquad\text{on }\mathcal T_{\rho/2}. $$
In the first case the series on the right, computed formally in the basis $U_kJ^m$, converges coefficientwise absolutely and represents the function on the left (modulo a constant).

*Proof.* $[[F]]^{1/s}\le\frac18$, so $|X_F|_1\le\rho/8$ on $\mathcal T_\rho$ and $|t|\rho/8\le\rho/4$; this gives the first statements. For $\zeta\in\mathcal T_{\rho/2}$ the function $t\mapsto G(\Phi^t_F(\zeta))$ is analytic for $|t|<2$, and its $l$-th derivative at $0$ is $(\operatorname{ad}_F^lG)(\zeta)$. Taylor's formula at $t=1$ gives the identity. By Lemma 4.1(d) and Lemma 4.2(a) the formal bracket of two series with finite quasi-norm is the bracket of the functions (absolutely convergent double series), and by Lemma 4.3 the formal sum over $l$ converges absolutely. $\square$

Finally we note the reality condition: if
$$ c_{-k,m}(v)=\overline{c_{k,m}(\bar v)} \tag{4.6}$$
($D$ being invariant under conjugation), then $G$ is real on the real phase space for real $v$, and $\Phi_G^t$, $t\in\mathbb R$, preserves the real phase space. The bracket and the projections preserve (4.6).

---
## 5. One step of the iteration

Let $D\subset\mathbb C^N$ be open and invariant under conjugation, $w$ a weight, $0<\rho\le1$, $\Delta\ge1$. Let
$$ H=\langle\omega,J\rangle+E+Q,\qquad E=P_{\le1}E,\quad Q=P_{\ge2}Q,$$
with $\omega:D\to\mathbb C^N$ analytic and $E,Q$ as in (4.3). Let $\mathcal R\subset\mathcal K\subset\mathbb Z^N\setminus\{0\}$ and assume
$$ |k\cdot\omega(v)|\ge1/\Delta\qquad\text{for all }k\in\mathcal R,\ v\in D. \tag{5.1}$$
For a series $G$ let $G_k$ be the part of $G$ with index $k$, i.e. $G_k=\sum_mc_{k,m}U_kJ^m$. Since $\{\langle\omega,J\rangle,U_k\}=i(k\cdot\omega)U_k$ and $\{J_j,J_l\}=0$,
$$ \{\langle\omega,J\rangle,G_k\}=i(k\cdot\omega)\,G_k. \tag{5.2}$$

**Definitions.** Put $E^0=P_0E$ and
$$\begin{aligned}
F^0&:=\sum_{k\in\mathcal R}\frac{i}{k\cdot\omega}E^0_k,\qquad Y:=E+P_1\{Q,F^0\},\qquad F:=\sum_{k\in\mathcal R}\frac{i}{k\cdot\omega}Y_k,\\
W&:=\{E,F\}+\sum_{l\ge2}\frac1{l!}\operatorname{ad}_F^l(E+Q)-\sum_{l\ge2}\frac1{l!}\operatorname{ad}_F^{l-1}\sum_{k\in\mathcal R}Y_k .
\end{aligned}\tag{5.3}$$
Since $Y$ has $J$-degree $\le1$, $P_0Y=E^0$ and $Y_0=\sum_j\sigma_j(v)J_j$. So $P_0F=F^0$.

**Lemma 5.1.** $P_{\le1}\{Q,F\}=P_1\{Q,F^0\}$.

*Proof.* Let $|m|_1\ge2$. By the formula in the proof of Lemma 4.2(a) and by (4.1), $\{U_kJ^m,U_{k'}\}$ has only terms of $J$-degree $\ge|m|_1-1\ge1$, and $\{U_kJ^m,U_{k'}J_j\}=J_j\{U_kJ^m,U_{k'}\}+U_{k'}\{U_k,J_j\}J^m$ has only terms of $J$-degree $\ge2$. $\square$

**Majorants.** Let $\hat E=P_{\le1}\hat E$ and $\hat Q=P_{\ge2}\hat Q$ be nonnegative with $E\prec\hat E$, $Q\prec\hat Q$ on $D$. Put $\hat E^0=P_0\hat E$ and
$$\begin{aligned}
\hat F^0&:=\Delta\sum_{k\in\mathcal K}\hat E^0_k,\qquad \hat Y:=\hat E+P_1\langle\hat Q,\hat F^0\rangle,\qquad \hat F:=\Delta\sum_{k\in\mathcal K}\hat Y_k,\\
\hat W&:=\langle\hat E,\hat F\rangle+\sum_{l\ge2}\frac1{l!}L^l_{\hat F}(\hat E+\hat Q)+\sum_{l\ge2}\frac1{l!}L_{\hat F}^{l-1}\hat Y,\\
\hat E_+&:=\hat Y+P_{\le1}\hat W,\qquad \hat Q_+:=\hat Q+P_{\ge2}\langle\hat Q,\hat F\rangle+P_{\ge2}\hat W .
\end{aligned}\tag{5.4}$$

**Proposition 5.2.** Let $\varepsilon:=[[\hat E]]_{w,\rho}$ and assume
$$ [[\hat Q]]_{w,\rho}\le1,\qquad 2000\,\Delta^{4s}\varepsilon\le1. \tag{5.5}$$

(a) $Y\prec\hat Y$, $F\prec\hat F$, $W\prec\hat W$ on $D$, and
$$ [[\hat Y]]_{w,\rho/2}\le5\Delta^s\varepsilon,\qquad [[\hat F]]_{w,\rho/2}\le5\Delta^{2s}\varepsilon,\qquad [[\hat W]]_{w,\rho/4}\le1000\,\Delta^{4s}\varepsilon^2, $$
$$ [[\hat E_+]]_{w,\rho/4}\le6\Delta^s\varepsilon,\qquad [[\hat Q_+]]_{w,\rho/4}\le[[\hat Q]]_{w,\rho}+16\Delta^{2s}\varepsilon,\qquad j\,|\sigma_j|\le(5\Delta^s\varepsilon)^{1/s}\ \text{ on }D. $$

(b) For $v\in D$ the time-one map $\Phi=\Phi_F^1$ is defined on $\mathcal T_{\rho/4}$ with values in $\mathcal T_{3\rho/8}$, and there, modulo constants,
$$ H\circ\Phi=\langle\omega+\sigma,J\rangle+E_++Q_+,\qquad E_+:=\sum_{k\notin\mathcal R\cup\{0\}}Y_k+P_{\le1}W,\qquad Q_+:=Q+P_{\ge2}\{Q,F\}+P_{\ge2}W . \tag{5.6}$$
$E_+$ and $Q_+$ have $J$-degree $\le1$ and $\ge2$, and $E_+\prec\hat E_+$, $Q_+\prec\hat Q_+$ on $D$.

(c) If $\omega(\bar v)=\overline{\omega(v)}$ (so that $\omega$ is real for real $v$), $\mathcal R=-\mathcal R$ and $E,Q$ satisfy (4.6), then so do $F,E_+,Q_+$, and $\sigma(\bar v)=\overline{\sigma(v)}$.

*Proof.* (a) The relations $\prec$ follow from Lemma 4.2(a), from $|i/(k\cdot\omega)|\le\Delta$ on $D$ for $k\in\mathcal R$ and from $\mathcal R\subset\mathcal K$. By Lemma 4.1(a), $[[\hat F^0]]_{w,\rho}\le\Delta^s\varepsilon$. Lemma 4.2(b) with $\rho'=\rho/2$ has the constant $2\cdot4^s\le3$, so
$$[[\hat Y]]_{w,\rho/2}\le2^s\varepsilon+3\cdot1\cdot\Delta^s\varepsilon\le5\Delta^s\varepsilon,\qquad[[\hat F]]_{w,\rho/2}\le\Delta^s[[\hat Y]]_{w,\rho/2}\le5\Delta^{2s}\varepsilon .$$
Put $f=5\Delta^{2s}\varepsilon$; by (5.5), $3f\le\frac12$. From radius $\rho/2$ to $\rho/4$, using Lemmas 4.2(b), 4.3, $[[\hat E]]_{w,\rho/2}\le2^s\varepsilon$, $[[\hat Q]]_{w,\rho/2}\le1$ (Lemma 4.1(b)):
$$ [[\langle\hat E,\hat F\rangle]]\le3\cdot2^s\varepsilon f\le16\Delta^{2s}\varepsilon^2,\qquad \sum_{l\ge2}\Big[\Big[\frac1{l!}L^l_{\hat F}(\hat E+\hat Q)\Big]\Big]\le\sum_{l\ge2}(3f)^l(2^s\varepsilon+1)\le2(3f)^2\cdot\frac{11}{10}\le495\Delta^{4s}\varepsilon^2,$$
$$ \sum_{l\ge2}\Big[\Big[\frac1{l!}L^{l-1}_{\hat F}\hat Y\Big]\Big]\le\sum_{l\ge1}(3f)^l\,5\Delta^s\varepsilon\le30f\Delta^s\varepsilon\le150\Delta^{3s}\varepsilon^2 .$$
The sum is $\le1000\Delta^{4s}\varepsilon^2\le\frac12\varepsilon$. Hence $[[\hat E_+]]_{w,\rho/4}\le2^s5\Delta^s\varepsilon+\frac12\varepsilon\le6\Delta^s\varepsilon$ and $[[\hat Q_+]]_{w,\rho/4}\le[[\hat Q]]_{w,\rho}+3f+\frac12\varepsilon\le[[\hat Q]]_{w,\rho}+16\Delta^{2s}\varepsilon$. The bound for $\sigma$ is Lemma 4.1(c) for $Y_0$.

(b) $[[F]]_{w,\rho/2}\le f\le\frac18$, so Lemma 4.4 applies with $\rho/2$ in place of $\rho$. By (5.2), $\{\langle\omega,J\rangle,F\}=-\sum_{k\in\mathcal R}Y_k$. Hence on $\mathcal T_{\rho/4}$, modulo constants,
$$H\circ\Phi=\langle\omega,J\rangle-\sum_{k\in\mathcal R}Y_k-\sum_{l\ge2}\frac1{l!}\operatorname{ad}_F^{l-1}\sum_{k\in\mathcal R}Y_k+E+Q+\{E,F\}+\{Q,F\}+\sum_{l\ge2}\frac1{l!}\operatorname{ad}^l_F(E+Q).$$
By Lemma 5.1, $E+P_{\le1}\{Q,F\}=Y$, so the right side is $\langle\omega,J\rangle+\big(Y-\sum_{\mathcal R}Y_k\big)+Q+P_{\ge2}\{Q,F\}+W$. Here $Y_0=\langle\sigma,J\rangle$ is moved to the normal form. This is (5.6). The relations $\prec$ are clear from (a). The coefficients of $W,E_+,Q_+$ are infinite sums of analytic functions; on $D$ they are dominated termwise by the corresponding sums for $\hat W,\hat E_+,\hat Q_+$, which are finite by (a) and the proof of Lemma 4.1(a). So they converge uniformly on $D$ and are bounded and analytic.

(c) $\frac{i}{k\cdot\omega}$ changes into its complex conjugate under $(k,v)\to(-k,\bar v)$; the rest is clear. $\square$

*Remarks.* (1) $\langle\omega,J\rangle$ enters the estimates only through (5.1); in particular no bound for $\omega$ is used. (2) We may take $\hat E=|E|$, $\hat Q=|Q|$, $\mathcal K=\mathcal R$; so all estimates of (a) hold for $Y,F,W,E_+,Q_+$ themselves with $\varepsilon=[[E]]_{w,\rho}$ if $[[Q]]_{w,\rho}\le1$ and $2000\Delta^{4s}[[E]]_{w,\rho}\le1$. (3) $Q$ is *not* small. It is the reason for the triangular definition of $F$: the part $P_1\{Q,F^0\}$ of the linear term in $F$ is not of second order. (4) The bounds in (a) for $\hat Y,\hat F,\hat W,\hat E_+,\hat Q_+$ follow from (5.5) alone; $\omega,E,Q$ and $\mathcal R$ do not enter.

---
## 6. Scales, weights, cells

**Constants.** Fix
$$ \alpha:=(5/4)^{18}=55.51\ldots,\qquad s:=\frac1{4000\,\alpha},\qquad \nu:=\frac1{100(K+4)},\qquad M_1:=\max\Big(\frac8s,\ \frac{23040\,\alpha}{\nu}\Big). \tag{6.1}$$
$\alpha$ and $s$ are absolute; $M_1\le1.3\cdot10^{8}(K+4)\le10^9(K+1)$ as $K>1$. As explained in Section 1, $M=M_1$. The parameter $H_0$ is defined by
$$ H_0:=\frac1{640}\log_2\frac1\mu,\qquad\text{so that }\ 2^{-80H_0}=\mu^{1/8},\quad 2^{-160H_0}=\mu^{1/4}. \tag{6.2}$$
For $n\ge0$ and $0\le i\le18$ let
$$ H_n:=\alpha^nH_0,\qquad H_{n,i}:=(5/4)^iH_n\ (\text{so }H_{n,18}=H_{n+1,0}=H_{n+1}),\qquad \rho_{n,i}:=2^{-80H_{n,i}},$$
$$ L_n:=2^{\nu H_n},\qquad \Delta_n:=2\cdot2^{H_n},\qquad m_n:=\lceil2H_n\rceil,\quad m_{-1}:=0,\qquad \tau_n:=\frac{80\,\alpha H_n}{L_n-2}. \tag{6.3}$$
We always assume that $H_0$ is so large that $L_0\ge10$ and $H_0\ge10$. $L_n$ is the length up to which Fourier indices are treated individually at level $n$, $2^{-H_n}$ is the threshold for the small divisors, $2^{-m_n}$ the size of the parameter cells.

**Weights.** Put $\xi^{(0)}_j:=\mu^{1/4}j^{-M/4}$ and, for $n\ge0$, $0\le i\le18$,
$$ \xi^{(n,i)}_j:=\xi^{(n)}_j\cdot2^{i\tau_n}\cdot\begin{cases}2^{80\alpha iH_n}&j\ge L_n\\1&j<L_n\end{cases},\qquad \xi^{(n+1)}:=\xi^{(n,18)},\qquad w_{n,i}(k):=\prod_j\big(\xi_j^{(n,i)}\big)^{-s|k_j|},\quad w_n:=w_{n,0}. \tag{6.4}$$

**Lemma 6.1.** Let $H_0$ be large (depending on $K$).

(a) $\xi^{(n,i)}_j\le2\mu^{1/4}j^{-M/8}\le1$ for all $n,i,j$. So the $w_{n,i}$ are weights in the sense of Section 4.2; they do not increase when $(n,i)$ increases. The limits $\xi^\infty_j:=\lim_n\xi^{(n)}_j\le2\mu^{1/4}j^{-M/8}$ and $w_\infty(k):=\prod_j(\xi_j^\infty)^{-s|k_j|}\le w_{n,i}(k)$ exist and do not depend on $N$.

(b) If $k\in\mathbb Z^N$ satisfies $|k|_1\ge L_n-2$, or $k_j\ne0$ for some $j\ge L_n$, then $w_{n,i+1}(k)\le2^{-80\alpha sH_n}\,w_{n,i}(k)$ for $0\le i<18$.

*Proof.* (a) $\xi^{(n,i)}_j$ is at most $\xi_j^{(0)}\cdot2^{18\sum_n\tau_n}\cdot2^{1440\alpha\Sigma_j}$ with $\Sigma_j=\sum\{H_n:L_n\le j\}$. $L_n\le j$ means $H_n\le\nu^{-1}\log_2j$, and the $H_n$ form a geometric progression with ratio $\alpha>55$, so $\Sigma_j\le1.02\,\nu^{-1}\log_2j$. Hence the last factor is at most $j^{1469\alpha/\nu}\le j^{M/8}$. Finally $18\sum_n\tau_n\le1$ if $H_0$ is large depending on $\nu$, and $2\mu^{1/4}\le1$. (b) The left side is $w_{n,i}(k)2^{-s(\tau_n|k|_1+80\alpha H_n\sum_{j\ge L_n}|k_j|)}$ and $\tau_n(L_n-2)=80\alpha H_n$. $\square$

**Cells.** The probability space for $N$ modes is the box $\mathcal B_N=\prod_{i\le N}[-\kappa_i,\kappa_i)$ with normalised Lebesgue measure $P$ (the coordinates $v_i=\kappa_it_i$, $t\in[-1,1)^N$). For an integer $m\ge0$ divide $[-1,1)^N$ into $2^{mN}$ cubes of side $2^{1-m}$. The images in $\mathcal B_N$ of these cubes for $m=m_{n-1}$ are the **cells of level $n$**, $n\ge0$; the only cell of level $0$ is $\mathcal B_N$. A cell $\mathcal C$ of level $n$ is a box with half-sides
$$ \ell_i=\kappa_i2^{-m_{n-1}}\ \ (i\le N). \tag{6.5}$$
Since $m_n\ge m_{n-1}+1$, it is a disjoint union of cells $\mathcal C'$ of level $n+1$, its *sub-cells*, which have equal measure. For a cell $\mathcal C$ of level $n$ let
$$ \mathcal C_*:=\{v\in\mathbb C^N:\ |v-v'|_\infty<r_*2^{-m_{n-1}}\text{ for some }v'\in\mathcal C\}. \tag{6.6}$$
This set is convex, open, invariant under conjugation, and $\mathcal C'_*\subset\mathcal C_*$ for a sub-cell $\mathcal C'$. Since $|v'|_\infty\le\sum\kappa_i\le r_*$ on $\mathcal B_N$, $\mathcal C_*\subset\{|v|_\infty<2r_*\}$, so all results of Section 2 can be used on $\mathcal C_*$. Note that the neighbourhood in (6.6) is taken in the sup norm of $v$, not of $t$; it is much wider than the cell in the directions with small $\kappa_i$. $P(\cdot\,|\mathcal C)$ denotes normalised Lebesgue measure on $\mathcal C$.

**Lemma 6.2** (slicing). Let $\mathcal C\subset\mathbb R^N$ be a box with half-sides $\ell_i>0$, $f\in C^1(\overline{\mathcal C};\mathbb R)$, $d\in\{-1,0,1\}^N$, $S=\{i:d_i\ne0\}\neq\emptyset$, and $\sum_id_i\partial_if\ge R>0$ on $\mathcal C$. Then for all $c\in\mathbb R$, $u>0$
$$ P(|f-c|\le u\,|\,\mathcal C)\le\sum_{i\in S}\frac{u}{\ell_iR}. $$

*Proof.* Each line $\{e+td\}$ which meets the interior of the box $\mathcal C$ enters it through a face $\mathcal F_i$ orthogonal to a coordinate vector $e_i$ with $i\in S$ (the lines which enter through a point of two such faces cover only a null set). On $\{e+td:e\in\mathcal F_i,t\geq 0\}$ we have $dv=de\,dt$, because $|d_i|=1$. On each line the set $\{|f-c|\le u\}\cap\mathcal C$ has length at most $2u/R$. So its measure is at most $\sum_{i\in S}|\mathcal F_i|\,2u/R$, and $|\mathcal F_i|=|\mathcal C|/(2\ell_i)$. $\square$

**The start.** Let $E^{(0)}:=P_{\le1}P$, $Q^{(0)}:=P_{\ge2}P$ with $P$ from (3.3); $H=\langle\lambda,J\rangle+E^{(0)}+Q^{(0)}$ modulo constants. The coefficients are analytic on $(\mathcal B_N)_*$ and satisfy (4.6).

**Lemma 6.3.** There is an absolute constant $C_4$ with $[[P]]_{w_0,\rho_{0,0}}\le C_4\,\mu^{s/4}=C_42^{-160sH_0}$, for the parameter domain $(\mathcal B_N)_*$ and for all $N$. Therefore, if $H_0$ is large, $[[E^{(0)}]]_{w_0,\rho_{0,0}}\le2^{-40sH_0}$ and $[[Q^{(0)}]]_{w_0,\rho_{0,0}}\le\frac12$.

*Proof.* $P=\frac14\sum\beta_{[\mathfrak a_1][\mathfrak a_2][\mathfrak a_3][\mathfrak a_4]}z_{\mathfrak a_1}z_{\mathfrak a_2}z_{\mathfrak a_3}z_{\mathfrak a_4}$ with $\beta_{j_1j_2j_3j_4}=(16\lambda_{j_1}\lambda_{j_2}\lambda_{j_3}\lambda_{j_4})^{-1/2}\Omega_{j_1j_2j_3j_4}$, where the root is the product of the principal branches $(2\lambda_{j_i})^{-1/2}$. Let $\bar\beta=\sup|\beta|$ over $|v|_\infty<2r_*$. By (2.3) and Lemma 2.2, with an absolute constant $C_3$,
$$ \sum_{\mathfrak b}[\mathfrak b]\,\bar\beta_{[\mathfrak b]j_1j_2j_3}\le C_3\qquad\text{for all }j_1,j_2,j_3. \tag{6.7}$$
Every monomial is a nonnegative series in the basis $U_kJ^m$, hence $P\prec\hat P:=\frac14\sum\bar\beta_{[\mathfrak a_1]\ldots[\mathfrak a_4]}z_{\mathfrak a_1}\cdots z_{\mathfrak a_4}$. On $T$, $z_{\mathfrak a}=A_{[\mathfrak a]}e^{-i\chi(\mathfrak a)\cdot\theta}$. The coefficients $\bar\beta$ are symmetric; so for $p=0,1,2,3$ the derivative $\partial_{\mathfrak b}\partial_{\mathfrak a_1}\cdots\partial_{\mathfrak a_p}\hat P$ is $\frac{3!}{(3-p)!}$ times the sum of $\bar\beta\,z\cdots z$ over the remaining $3-p$ letters, and it vanishes for $p\ge4$. By (6.7), with $\varrho=\rho_{0,0}$,
$$ g_{p,k}(\hat P;\varrho)\le 6C_3\,\varrho^{p-1}\sum_{\chi(\mathfrak c_1)+\dots+\chi(\mathfrak c_{3-p})=k}A_{[\mathfrak c_1]}\cdots A_{[\mathfrak c_{3-p}]}.$$
Since $w_0(k)\le\prod_i(\xi^{(0)}_{[\mathfrak c_i]})^{-s}$ for each term, $\sum_kw_0(k)g_{p,k}^s\le(6C_3)^s\varrho^{s(p-1)}\mathfrak S^{3-p}$ with
$$\mathfrak S=\sum_{\mathfrak c}\big(A_{[\mathfrak c]}/\xi^{(0)}_{[\mathfrak c]}\big)^s\le2\sum_j\big(\mu^{1/4}j^{-M/4}\big)^s\le4\mu^{s/4},\qquad\text{because }sM/4\ge2 .$$
As $\varrho=\mu^{1/8}$, the four contributions are at most $(6C_3)^s$ times $64\mu^{\frac{3s}4-\frac s8}$, $16\mu^{\frac s2}$, $4\mu^{\frac s8+\frac s4}$, $\mu^{\frac s4}$. $\square$

---
## 7. Small divisors and their probability

Let $\mathcal C$ be a cell of level $n\ge0$ and let $\mathcal C=\mathcal C_n\subset\mathcal C_{n-1}\subset\dots\subset\mathcal C_0=\mathcal B_N$ be the cells of levels $n,n-1,\dots,0$ which contain it. In this section we assume that $\omega^{(n)}:\mathcal C_*\to\mathbb C^N$ has the form

$$ \omega^{(n)}=\lambda+\sum_{n'=0}^{n-1}\sigma^{(n')},\qquad\sigma^{(n')}\text{ analytic on }(\mathcal C_{n'+1})_*,\ \ \sigma^{(n')}(\bar v)=\overline{\sigma^{(n')}(v)},\ \ |\sigma_j^{(n')}|\le2^{-20H_{n'}}/j . \tag{7.1}$$

**Lemma 7.1.** Let $H_0$ be larger than an absolute constant, and let (7.1) hold.

(a) $|\omega_j^{(n)}-j|\le\frac1{100j}$ on $\mathcal C_*$.

(b) For real $v\in\mathcal C$ and $d\in\mathbb R^N$, $|d|_\infty\le1$: $\ 2\lambda_j(v)\,D\omega_j^{(n)}(v)[d]=d_j+\vartheta_j$ with $|\vartheta_j|\le\frac18$.

(c) Let $\mathcal C'$ be a sub-cell of $\mathcal C$, $v\in\mathcal C'$ and $v_0\in\mathcal C'_*$. Then $|\omega_j^{(n)}(v)-\omega_j^{(n)}(v_0)|\le2^{-2H_n}$.

*Proof.* (a) (2.3) and $\sum_{n'}2^{-20H_{n'}}\le2\cdot2^{-20H_0}$.

(b), (c) Let $u\in\mathcal C'_*$ for some sub-cell $\mathcal C'$ of $\mathcal C$, or $u\in\mathcal C$ real; let $d\in\mathbb C^N$, $|d|_\infty\le1$. In both cases $u$ has distance $<r_*2^{-m_n}\le\frac12r_*2^{-m_{n'}}$ from $\mathcal C\subset\mathcal C_{n'+1}$ for all $n'<n$, hence $u+\zeta d\in(\mathcal C_{n'+1})_*$ for $|\zeta|<\frac12r_*2^{-m_{n'}}$. Cauchy's estimate and $2^{m_{n'}}\le2^{2H_{n'}+1}$ give
$$|D\sigma_j^{(n')}(u)[d]|\le\frac{2\cdot2^{m_{n'}}}{r_*}\cdot\frac{2^{-20H_{n'}}}{j}\le\frac{4\cdot2^{-18H_{n'}}}{r_*\,j},\qquad\sum_{n'<n}|D\sigma^{(n')}_j(u)[d]|\le\frac{8\cdot2^{-18H_0}}{r_*\,j}\le\frac1{100j}.$$
By Lemma 2.1(c), $2\lambda_jD\lambda_j[d]=D\Lambda_j[d]=d_j+O(\frac1{16})$, where $O(\frac1{16})$ is a number of modulus $\le\frac1{16}$. With $|\lambda_j|\le1.01j$ this gives (b). With $|\lambda_j|\ge0.99j$ it gives $|D\omega_j^{(n)}(u)[d]|\le\frac{17/16}{1.98j}+\frac1{100j}\le\frac1j$ for all $u\in\mathcal C'_*$. In (c), $|v-v_0|_\infty\le2\kappa_{\max}2^{-m_n}+r_*2^{-m_n}\le3r_*2^{-m_n}$, and the segment from $v_0$ to $v$ lies in the convex set $\mathcal C'_*$. So the difference is at most $3r_*2^{-m_n}\le2^{-2H_n}$. $\square$

**Relevant indices.** Let
$$ \mathcal K_n:=\Big\{k\in\mathbb Z^N\setminus\{0\}:\ |k|_1\le L_n,\ \sum_{j\ge L_n}|k_j|\le2\Big\}. \tag{7.2}$$
For a sub-cell $\mathcal C'$ of $\mathcal C$ put
$$ \mathcal R(\mathcal C'):=\{k\in\mathcal K_n:\ |k\cdot\omega^{(n)}(v)|\ge2^{-H_n}\ \text{ for all }v\in\mathcal C'_*\}. \tag{7.3}$$
These are the indices which will be removed on $\mathcal C'$; the indices in $\mathcal K_n\setminus\mathcal R(\mathcal C')$ are **postponed**. $\mathcal R(\mathcal C')=-\mathcal R(\mathcal C')$.

We call $k\in\mathbb Z^N$ **low** (at level $n$) if $k_j=0$ for all $j\ge L_n$ and $|k|_1<L_n-2$. For low $k$ let
$$ \mathcal D(k):=\{\text{sub-cells }\mathcal C'\text{ of }\mathcal C:\ \text{there is }k'\in\mathcal K_n\setminus\mathcal R(\mathcal C')\text{ with }|k'-k|_1\le2\}. \tag{7.4}$$

**Proposition 7.2.** There is $H_*(K,c_0)$, independent of $N$ and $n$, such that for $H_0\ge H_*(K,c_0)$, under the assumption (7.1), for every low $k$ the proportion of sub-cells of $\mathcal C$ which belong to $\mathcal D(k)$ is at most $2^{-H_n/4}$.

*Proof.* Write $\omega=\omega^{(n)}$, $L=L_n\ge10$, $B:=8L^2$, $u_0:=2\cdot2^{-H_n}\le\frac12$.

*Step 0.* Let $\mathcal C'\in\mathcal D(k)$ with $k'$ as in (7.4). There is $v_0\in\mathcal C'_*$ with $|k'\cdot\omega(v_0)|<2^{-H_n}$. By Lemma 7.1(c), $|k'\cdot\omega(v)|\le2^{-H_n}+L2^{-2H_n}\le u_0$ for all $v\in\mathcal C'$ (note $\nu<1$). Hence the proportion in question is at most
$$ P\big(\{v\in\mathcal C:\ \exists\,k'\in\mathcal K_n,\ |k'-k|_1\le2,\ |k'\cdot\omega(v)|\le u_0\}\,\big|\,\mathcal C\big). \tag{7.5}$$
Write $k'=k+\delta$, $|\delta|_1\le2$.

If $k=0$, then $k'=\delta\in\{\pm e_i,\ \pm2e_i,\ \pm(e_i+e_j),\ \pm(e_i-e_j):i\ne j\}$ and $|k'\cdot\omega|\ge1-\frac2{100}>u_0$ by Lemma 7.1(a). So the event in (7.5) is empty. Let $k\ne0$ from now on.

*Step 1: all $j$ with $\delta_j\ne0$ are $<B$.* There are at most $(2B+1)^2$ such $\delta$. Fix one of them with $k'\neq0$, $|k'|_1\le L$. All $j$ with $k'_j\ne0$ are $<B$. Let $d_j=\operatorname{sgn}k'_j$ and $f=k'\cdot\omega$. By Lemma 7.1(b) and $\lambda_j\le j+\frac1{160}$,
$$ Df(v)[d]=\sum_jk'_j\frac{d_j+\vartheta_j}{2\lambda_j}\ge\frac7{16}\sum_j\frac{|k'_j|}{\lambda_j}\ge\frac{7}{16(B+1)}\ge\frac1{3B}\qquad(v\in\mathcal C). $$
Lemma 6.2, with $\ell_j=\kappa_j2^{-m_{n-1}}\ge c_0B^{-K}2^{-m_{n-1}}$ and at most $L$ indices in $S$, gives $P(|f|\le u_0|\mathcal C)\le L\cdot u_0\cdot3B\cdot c_0^{-1}B^K2^{m_{n-1}}$. Together these $\delta$ contribute at most
$$ 6c_0^{-1}\,L\,B^{K+1}(2B+1)^2\ 2^{m_{n-1}-H_n}. \tag{7.6}$$

*Step 2: $\delta_b\ne0$ for some $b\ge B$; let $b$ be the largest such index.* As $k$ is low, $|k\cdot\omega|\le(L-2)(L+\frac1{100})\le L^2$, and $\omega_b\ge8L^2-1$. If $\delta\in\{\pm e_b,\pm2e_b,\pm(e_b+e_j):j<b\}$, then $|k'\cdot\omega|\ge7L^2-1>u_0$. So only $\delta=\pm(e_b-e_j)$ with $j<b$ is left, and $|k'\cdot\omega|\le u_0$ is possible only if $\omega_b-\omega_j\le L^2+1$, hence $b-j\le L^2+2$. Then $j\ge7L^2-2\ge5L^2$, so $b$ and $j$ do not belong to $S:=\operatorname{supp}k\subset\{i<L\}$.

For such a pair put $d_i=\operatorname{sgn}k_i$; $d_b=d_j=0$. By Lemma 7.1(b), for $v\in\mathcal C$,
$$ D(k\cdot\omega)[d]\ge\frac7{16}\sum_i\frac{|k_i|}{\lambda_i}\ge\frac{7}{16(L+\frac1{160})}\ge\frac{0.43}{L},\qquad |D(\omega_b-\omega_j)[d]|\le\frac1{16}\Big(\frac1{\lambda_b}+\frac1{\lambda_j}\Big)\le\frac{1}{32L^2}\le\frac{0.01}L . $$
So $f=k\cdot\omega\pm(\omega_b-\omega_j)$ and also $f=k\cdot\omega$ satisfy $Df[d]\ge\frac1{3L}$ on $\mathcal C$. Moreover $\ell_i\ge c_0L^{-K}2^{-m_{n-1}}$ for $i\in S$, and $\#S\le L$.

*Step 2a: $j\le2^{H_n/3}$.* There are at most $2\cdot2^{H_n/3}(L^2+2)$ choices of $(b,j,\pm)$. For each of them Lemma 6.2 gives $P(|f|\le u_0|\mathcal C)\le L\cdot u_0\cdot3L\cdot c_0^{-1}L^K2^{m_{n-1}}$. Total:
$$ 12c_0^{-1}(L^2+2)L^{K+2}\ 2^{m_{n-1}-\frac23H_n}. \tag{7.7}$$

*Step 2b: $j>2^{H_n/3}$.* By Lemma 7.1(a), $|\omega_b-\omega_j-(b-j)|\le\frac1{50}2^{-H_n/3}$. So $|k'\cdot\omega|\le u_0$ implies $|k\cdot\omega+q|\le u_0+\frac1{50}2^{-H_n/3}\le2^{-H_n/3}$ for the integer $q=\pm(b-j)$, $1\le|q|\le L^2+2$. Hence all pairs $(b,j)$ of this kind together are covered by at most $2(L^2+2)$ events, and by Lemma 6.2 their total contribution is at most
$$ 2(L^2+2)\cdot L\cdot2^{-H_n/3}\cdot3L\cdot c_0^{-1}L^K2^{m_{n-1}}=6c_0^{-1}(L^2+2)L^{K+2}\ 2^{m_{n-1}-\frac13H_n}. \tag{7.8}$$

*Conclusion.* The sum of (7.6)–(7.8) is at most $C(K)c_0^{-1}L_n^{2K+7}2^{m_{n-1}-\frac13H_n}$. Here $L_n^{2K+7}=2^{(2K+7)\nu H_n}\le2^{H_n/50}$, and $m_{n-1}\le2H_{n-1}+1\le\frac{H_n}{27}+1$ (this is also true for $n=0$). Since $\frac13-\frac1{27}-\frac1{50}>\frac14+\frac1{50}$, the sum is $\le2^{-H_n/4}$ if $2C(K)c_0^{-1}\le2^{H_0/50}$. $\square$

---
## 8. The iteration

**Admissible cells.** A cell $\mathcal C$ of level $n$ together with a Hamiltonian
$$ H^{(n)}=\langle\omega^{(n)},J\rangle+E^{(n)}+Q^{(n)},\qquad E^{(n)}=P_{\le1}E^{(n)},\ Q^{(n)}=P_{\ge2}Q^{(n)}, $$
with coefficients analytic on $\mathcal C_*$ and satisfying (4.6), is called *admissible* if $\omega^{(n)}$ has the form (7.1) and
$$ [[E^{(n)}]]_{w_n,\rho_{n,0};\,\mathcal C_*}\le2^{-40sH_n},\qquad [[Q^{(n)}]]_{w_n,\rho_{n,0};\,\mathcal C_*}\le1-2^{-n-1}. \tag{8.1}$$
By Lemma 6.3, $\mathcal B_N$ with $H^{(0)}=H$, $\omega^{(0)}=\lambda$ is admissible ($n=0$).

> **Proposition 8.1.** Let $H_0\ge H_{**}(K,c_0)$ (independent of $N$ and $n$). Let $\mathcal C$, $H^{(n)}$ be admissible of level $n$. Then for all sub-cells $\mathcal C'$ of $\mathcal C$, except for a proportion $\le2^{-H_n/8}$, the following holds. There are series $F_{n,i}$, $0\le i<18$, with coefficients analytic on $\mathcal C'_*$ and satisfying (4.6), with
> $$ [[F_{n,i}]]_{w_{n,i},\,\rho_{n,i}/2;\,\mathcal C'_*}\le2^{-37sH_{n,i}}, \tag{8.2}$$
> such that for all $v\in\mathcal C'_*$, with $\Phi_{n,i}:=\Phi^1_{F_{n,i}}:\mathcal T_{\rho_{n,i}/4}\to\mathcal T_{3\rho_{n,i}/8}$,
> $$ H^{(n)}\circ\Phi_{n,0}\circ\Phi_{n,1}\circ\dots\circ\Phi_{n,17}=H^{(n+1)}\quad\text{on }\mathcal T_{\rho_{n,17}/4}\supset\mathcal T_{\rho_{n+1,0}}\ \text{(modulo a constant)},$$
> and $\mathcal C'$, $H^{(n+1)}$ is admissible of level $n+1$, with $\omega^{(n+1)}=\omega^{(n)}+\sigma^{(n)}$, $|\sigma_j^{(n)}|\le2^{-20H_n}/j$ on $\mathcal C'_*$.

*Proof.* In this proof "$H_0$ large" without further comment means: larger than an absolute constant (recall that $s,\alpha$ are absolute).

**8.1 Majorants on the parent cell.** Put $r_i:=4^{-i}\rho_{n,0}$ for $0\le i\le18$. Starting from $\hat E_0:=|E^{(n)}|_{\mathcal C_*}$, $\hat Q_0:=|Q^{(n)}|_{\mathcal C_*}$ define $\hat Y_i,\hat F_i,\hat E_{i+1},\hat Q_{i+1}$ for $0\le i<18$ by (5.4) with $\hat E=\hat E_i$, $\hat Q=\hat Q_i$, $\Delta=\Delta_n$, $\mathcal K=\mathcal K_n$. These series have constant coefficients and depend on $\mathcal C$ only. Let $x_i:=[[\hat E_i]]_{w_n,r_i}$. We claim that for $0\le i\le18$
$$ x_i\le(6\Delta_n^s)^i\,2^{-40sH_n},\qquad [[\hat Q_i]]_{w_n,r_i}\le1-2^{-n-2}. \tag{8.3}$$
Indeed, $\Delta_n^s=2^s2^{sH_n}$, so for $i\le17$ the bound (8.3) gives $2000\Delta_n^{4s}x_i\le2000\cdot2^{21s}6^{17}\,2^{(21-40)sH_n}\le1$ for $H_0$ large. So the bounds of Proposition 5.2(a) for the series with a hat hold with $(w,\rho)=(w_n,r_i)$, see Remark (4) after it; they give $x_{i+1}\le6\Delta_n^sx_i$ and
$$[[\hat Q_{i+1}]]_{w_n,r_{i+1}}\le[[\hat Q_i]]_{w_n,r_i}+16\Delta_n^{2s}x_i\le[[\hat Q_i]]_{w_n,r_i}+C2^{(19-40)sH_n}.$$
For $H_0$ large, $18\,C2^{-21sH_n}\le2^{-n-2}$ for all $n\ge0$, and (8.3) follows by induction. Also
$$ [[\hat Y_i]]_{w_n,r_i/2}\le5\Delta_n^sx_i\le C\,2^{(18-40)sH_n}\qquad(0\le i<18). \tag{8.4}$$

**8.2 The transformations on a sub-cell.** Let $\mathcal C'$ be any sub-cell of $\mathcal C$, $D:=\mathcal C'_*$, $\mathcal R:=\mathcal R(\mathcal C')$ from (7.3). Starting from the restrictions of $\omega^{(n)},E^{(n)},Q^{(n)}$ to $D$ we define for $i=0,\dots,17$ by (5.3), (5.6), with $\mathcal R$ and $D$ independent of $i$,
$$ (\omega^{(n,i)},E_i,Q_i)\ \longmapsto\ Y_i,\ F_{n,i},\ W_i,\qquad \omega^{(n,i+1)}=\omega^{(n,i)}+\sigma^{(n,i)},\ E_{i+1},\ Q_{i+1}. $$
We claim that this is possible and that on $D$
$$ E_i\prec\hat E_i,\quad Q_i\prec\hat Q_i,\quad Y_i\prec\hat Y_i,\qquad |k\cdot\omega^{(n,i)}|\ge1/\Delta_n\ \text{ for }k\in\mathcal R. \tag{8.5}$$
If this is true up to the index $i$, then by Lemma 4.1(c) and (8.4)
$$ j\,|\sigma^{(n,i')}_j|\le[[\hat Y_{i'}]]_{w_n,r_{i'}/2}^{1/s}\le C^{1/s}2^{-22H_n}\le\tfrac1{18}2^{-20H_n}\qquad(i'\le i) \tag{8.6}$$
for $H_0$ large. So for $k\in\mathcal R$, as $|k|_1\le L_n$, $|k\cdot\omega^{(n,i+1)}|\ge2^{-H_n}-L_n2^{-20H_n}\ge\frac12\,2^{-H_n}=1/\Delta_n$; and the relations $\prec$ for $i+1$ follow from Proposition 5.2, whose hypothesis (5.5) for $(\hat E_i,\hat Q_i)$ at $(w_n,r_i)$ was checked in 8.1. This proves the claim. Put $\sigma^{(n)}=\sum_{i<18}\sigma^{(n,i)}$; then $|\sigma^{(n)}_j|\le2^{-20H_n}/j$ on $D$.

**8.3 Good sub-cells.** For low $k$ (Section 7) let
$$ d_k:=w_n(k)\sum_{i=0}^{17}\sum_{p=0}^{1}g_{p,k}(\hat Y_i;r_i/2)^s . $$
$d_k$ depends on $\mathcal C$ only, and $\sum_kd_k\le\sum_i[[\hat Y_i]]_{w_n,r_i/2}\le1$ by (8.4) for $H_0$ large. By Proposition 7.2 (its assumption (7.1) is part of admissibility), the average over all sub-cells $\mathcal C'$ of $\mathcal C$ of
$$ \Sigma(\mathcal C'):=\sum_{k\text{ low}}d_k\,\mathbf 1[\mathcal C'\in\mathcal D(k)] $$
is at most $2^{-H_n/4}$. We call $\mathcal C'$ *good* if $\Sigma(\mathcal C')\le2^{-H_n/8}$. By Markov's inequality the proportion of sub-cells which are not good is at most $2^{-H_n/8}$.

**8.4 Estimates on a good sub-cell.** Let $\mathcal C'$ be good. We show by induction on $i$ that
$$ [[E_i]]_{w_{n,i},\rho_{n,i}}\le2^{-40sH_{n,i}}\qquad(0\le i\le18), \tag{8.7}$$
with parameter domain $D=\mathcal C'_*$. For $i=0$ this is (8.1). Let (8.7) hold for some $i\le17$, and write $\mathsf H=H_{n,i}\in[H_n,\alpha H_n]$, $\rho=\rho_{n,i}$, $\rho'=\rho_{n,i+1}$, $w=w_{n,i}$, $w'=w_{n,i+1}$. Then
$$ H_{n,i+1}=\tfrac54\mathsf H,\qquad \rho/\rho'=2^{20\mathsf H},\qquad\text{to be proved: }\ [[E_{i+1}]]_{w',\rho'}\le2^{-50s\mathsf H}. $$
We have $\rho_{n,i}\le r_i$ for $0\le i\le18$, because $(5/4)^i-1\ge i/4$ and so $\rho_{n,i}\le2^{-20iH_n}\rho_{n,0}$. Since $\rho\le r_i$, $w\le w_n$ and $Q_i=P_{\ge2}Q_i\prec\hat Q_i$, Lemma 4.1(b) gives $[[Q_i]]_{w,\rho}\le[[\hat Q_i]]_{w_n,r_i}\le1$. With $\varepsilon:=[[E_i]]_{w,\rho}\le2^{-40s\mathsf H}$ we have $2000\Delta_n^{4s}\varepsilon\le1$ for $H_0$ large. So Remark (2) after Proposition 5.2 gives
$$ [[Y_i]]_{w,\rho/2}\le5\Delta_n^s\varepsilon\le6\cdot2^{-39s\mathsf H},\qquad [[F_{n,i}]]_{w,\rho/2}\le5\Delta_n^{2s}\varepsilon\le6\cdot2^{-38s\mathsf H}\le 2^{-37s\mathsf H},\qquad [[W_i]]_{w,\rho/4}\le1000\Delta_n^{4s}\varepsilon^2\le1100\cdot2^{-76s\mathsf H}. \tag{8.8}$$
This contains (8.2). By (5.6),
$$ E_{i+1}=D_i+P_{\le1}W_i,\qquad D_i:=\sum_{k'\notin\mathcal R\cup\{0\}}(Y_i)_{k'} .$$

*(1) The term $W_i$.* As $\rho'\le\rho/4$, Lemma 4.1(b) gives $[[W_i]]_{w',\rho'}\le(\rho/\rho')^s[[W_i]]_{w,\rho/4}\le1100\cdot2^{-56s\mathsf H}$.

*(2) The entries of $D_i$ with $p\ge2$.* Passing from radius $\rho/2$ to $\rho'$ multiplies $g_{p,k}$ by $(2\rho'/\rho)^{p-1}\le2\rho'/\rho$. So their contribution to $[[D_i]]_{w',\rho'}$ is at most $(2\rho'/\rho)^s[[Y_i]]_{w,\rho/2}\le7\cdot2^{-59s\mathsf H}$.

*(3) The entries of $D_i$ with $p\le1$ and $k$ not low.* Then $|k|_1\ge L_n-2$ or $k_j\ne0$ for some $j\ge L_n$, and $w'(k)\le2^{-80\alpha sH_n}w(k)\le2^{-80s\mathsf H}w(k)$ by Lemma 6.1(b). Passing from radius $\rho/2$ to $\rho'$ multiplies the entries by at most $\rho/\rho'$. So their contribution is at most $2^{20s\mathsf H}\,2^{-80s\mathsf H}[[Y_i]]_{w,\rho/2}\le6\cdot2^{-99s\mathsf H}$.

*(4) The entries of $D_i$ with $p\le1$ and $k$ low.* By (4.4) the entry $g_{p,k}(D_i;\cdot)$ is built from the terms $(Y_i)_{k'}$ with $k'\notin\mathcal R\cup\{0\}$, $|k'-k|_1\le p+1\le2$. For such $k'$ we have $|k'|_1\le L_n$ and $\sum_{j\ge L_n}|k'_j|\le2$, that is $k'\in\mathcal K_n\setminus\mathcal R(\mathcal C')$. So $g_{p,k}(D_i;\cdot)=0$ unless $\mathcal C'\in\mathcal D(k)$. By (8.5), $D_i\prec\hat Y_i$. Passing from radius $r_i/2$ to $\rho'<r_i/2$ multiplies the entries with $p\le1$ by at most $1/\rho'=2^{80H_{n,i+1}}\le2^{80\alpha H_n}$. As $w'\le w_n$, the contribution of these entries to $[[D_i]]_{w',\rho'}$ is at most
$$ 2^{80\alpha sH_n}\sum_{k\text{ low}}d_k\mathbf 1[\mathcal C'\in\mathcal D(k)]\le2^{80\alpha sH_n-H_n/8}=2^{(\frac1{50}-\frac18)H_n}.$$

The required bound is $2^{-50s\mathsf H}$, and $50s\mathsf H\le50s\cdot\frac{4}{5}\alpha H_n=\frac{H_n}{100}$, because $\mathsf H=H_{n,i}\le\frac45H_{n+1}$ for $i\le17$. For $H_0$ larger than an absolute constant each of the four contributions is $\le\frac14\,2^{-50s\mathsf H}$: for (1)–(3) because $56,59,99>50$ and $s\mathsf H\ge sH_0$ is large, for (4) because $\frac1{50}-\frac18<-\frac1{100}$. This proves (8.7) for $i+1$.

**8.5 End of the proof.** For a good $\mathcal C'$ put $H^{(n+1)}:=\langle\omega^{(n,18)},J\rangle+E_{18}+Q_{18}$. By Proposition 5.2(b), $H^{(n)}\circ\Phi_{n,0}\circ\dots\circ\Phi_{n,17}=H^{(n+1)}$ modulo constants where the composition is defined; as $3\rho_{n,i+1}/8\le\rho_{n,i}/4$, it is defined on $\mathcal T_{\rho_{n,17}/4}$. (8.7) with $i=18$ is the first bound of (8.1) for $n+1$, since $w_{n,18}=w_{n+1}$, $\rho_{n,18}=\rho_{n+1,0}$, $H_{n,18}=H_{n+1}$. The second one is $[[Q_{18}]]_{w_{n+1},\rho_{n+1,0}}\le[[\hat Q_{18}]]_{w_n,r_{18}}\le1-2^{-n-2}$ (Lemma 4.1(b), $\rho_{n+1,0}\le r_{18}$). (7.1) for $n+1$ follows from (8.6), and (4.6) from Proposition 5.2(c). $\square$

**The good set.** We call $\mathcal B_N$ *selected*, and we call a cell of level $n+1$ *selected* if it is one of the good sub-cells obtained by Proposition 8.1 from a selected cell of level $n$; it is equipped with the Hamiltonian constructed there. So selected cells are admissible. Let $G_N\subset\mathcal B_N$ be the set of all $v$ which lie in a selected cell of level $n$ for every $n\ge0$, a countable intersection of finite unions of cells. Then
$$ P(\mathcal B_N\setminus G_N)\le\sum_{n\ge0}2^{-H_n/8}\le2\cdot2^{-H_0/8}. \tag{8.9}$$

---
## 9. The tori of the systems with $N$ modes

Fix $N$ and a real $v\in G_N$. We number all steps consecutively: for $l=18n+i$ ($0\le i<18$) write $H_{[l]}=H_{n,i}=(5/4)^lH_0$, $\rho_l=\rho_{n,i}=2^{-80H_{[l]}}$, $F_l=F_{n,i}$, $\Phi_l=\Phi_{n,i}$. By (8.2) and since $w_\infty\le w_{n,i}$,

$$ [[F_l]]_{w_\infty,\rho_l/2}\le\varepsilon_l:=2^{-37sH_{[l]}}. \tag{9.1}$$

Here the parameter domain is the one point $\{v\}$: the supremum over $D$ in the definition of $|G|$ is dropped, and the results of Section 4 used below hold with the same proofs. All maps below are considered for this $v$. For $l\ge0$ put
$$ \Psi_l:=\Phi_0\circ\Phi_1\circ\dots\circ\Phi_l:\ \mathcal T_{\rho_l/4}\to\mathcal T_{\rho_0}, \qquad H\circ\Psi_l=\langle\omega_{[l+1]},J\rangle+E_{[l+1]}+Q_{[l+1]}, \tag{9.2}$$
modulo constants, where the objects with index $[l]$ are those before the $l$-th step. By (8.7) and (8.6), $[[E_{[l]}]]_{w_\infty,\rho_l}\le2^{-40sH_{[l]}}$, $Q_{[l]}=P_{\ge2}Q_{[l]}$, and $\omega_{[l]}\to\omega^\infty$ with

$$ |\omega_j^\infty-\lambda_j(v)|\le2^{-19H_0}/j,\qquad |\omega^\infty_j-\omega^{(n)}_j|\le2^{-19H_n}/j. \tag{9.3}$$

**Fourier norm.** For a function $h:[0,1]\times\mathbb T^N\to\mathbb C^{\mathfrak L}$, $h(t,\theta)=\sum_kh_k(t)e^{-ik\cdot\theta}$, continuous in $t$ (functions of $\theta$ alone are regarded as constant in $t$), let
$$ [\![h]\!]:=\sum_kw_\infty(k)\,\sup_t|h_k(t)|_1^s ;\qquad\text{then}\quad \sup|h|_0\le\sup|h|_1\le[\![h]\!]^{1/s}. \tag{9.4}$$

**Lemma 9.1.** Let $[[F]]_{w_\infty,\rho}\le\frac18$ and let $h:\mathbb T^N\to\mathbb C^{\mathfrak L}$ satisfy $[\![h]\!]\le\frac14\rho^s$. Then $\Phi_F^1(z_0(\theta)+h(\theta))=z_0(\theta)+h(\theta)+h'(\theta)$ with $[\![h']\!]\le\rho^s[[F]]_{w_\infty,\rho}$.

*Proof.* Let first $g(t,\theta)$ satisfy $[\![g]\!]\le\rho^s/2$. Taylor's formula for $X_F$ at $z_0(\theta)$ gives
$$X_F(z_0+g)=\sum_p\frac1{p!}\sum_{\mathfrak a_1,\dots,\mathfrak a_p}\big(\partial_{\mathfrak a_1}\cdots\partial_{\mathfrak a_p}X_F\big)(z_0(\theta))\,g_{\mathfrak a_1}\cdots g_{\mathfrak a_p}.$$
The $k_0$-th Fourier coefficient of $\partial_{\mathfrak b}\partial_{\mathfrak a_1}\cdots\partial_{\mathfrak a_p}F(z_0(\theta))$ is at most $|F|[\mathfrak b;\mathfrak a_1\dots\mathfrak a_p]_{k_0}$ in absolute value. So the $k$-th Fourier coefficient of $X_F(z_0+g)$ has $|\cdot|_1$-norm at most
$$\sum_p\sum_{k_0+\dots+k_p=k}\rho^{1-p}g_{p,k_0}(F;\rho)\,\prod_{i=1}^p\sup_t|g_{k_i}(t)|_0 .$$
Taking $s$-th powers and using $w_\infty(k)\le\prod_iw_\infty(k_i)$ we get
$$ [\![X_F(z_0+g)]\!]\le\sum_p\rho^{s(1-p)}\Big(\sum_{k}w_\infty(k)g_{p,k}(F;\rho)^s\Big)[\![g]\!]^p\le\rho^s[[F]]_{w_\infty,\rho}. \tag{9.5}$$
Now consider the Picard iterates $g^0=h$, $g^{\iota+1}(t)=h+\int_0^tX_F(z_0+g^\iota)dt'$ for $0\leq t\le1$. By (9.5) and induction, $[\![g^{\iota}-h]\!]\le\rho^s[[F]]\le\frac18\rho^s$ and $[\![g^\iota]\!]\le\frac12\rho^s$, so $\sup|g^\iota|_0\le2^{-1/s}\rho<\rho/2$. By Lemma 4.1(d) $X_F$ is Lipschitz on this set with constant $\le\frac18$ in $|\cdot|_0$, so the iterates converge uniformly to $\Phi^t_F(z_0+h)-z_0$. The bound $[\![g^\iota-h]\!]\le\rho^s[[F]]$ is preserved in the limit (Fatou). $\square$

**Lemma 9.2.** Let $H_0$ be larger than an absolute constant. For $0\le l'\le l$ put $h_{l'}^l:=\Phi_{l'}\circ\dots\circ\Phi_l\circ z_0-z_0$. Then $[\![h^l_{l'}]\!]\le2(\rho_{l'}/2)^s\varepsilon_{l'}$. In particular $[\![\Psi_l\circ z_0-z_0]\!]\le2\rho_0^s\varepsilon_0\le1$.

*Proof.* Downward induction on $l'$, with $h^l_{l+1}:=0$. If the bound holds for $l'+1$ (or $l'=l$), then $[\![h_{l'+1}^l]\!]\le\frac14(\rho_{l'}/2)^s$ and Lemma 9.1 with $\rho=\rho_{l'}/2$ gives $[\![h^l_{l'}]\!]\le[\![h^l_{l'+1}]\!]+(\rho_{l'}/2)^s\varepsilon_{l'}$. So $[\![h^l_{l'}]\!]\le\sum_{l''\ge l'}(\rho_{l''}/2)^s\varepsilon_{l''}\le2(\rho_{l'}/2)^s\varepsilon_{l'}$, because $\varepsilon_{l''+1}/\varepsilon_{l''}=2^{-37sH_{[l'']}/4}\le\frac12$. $\square$

**Lemma 9.3.** Let $\eta:=2^{-36H_0}$ and let $H_0$ be larger than an absolute constant. For all $l$ and $\zeta\in\mathcal T_{\rho_{l+1}}$, $\|D\Psi_l(\zeta)-I\|_{0\to1}\le\eta$. Consequently $|D\Psi_l(\zeta)x|_1\le|x|_1+\eta|x|_0\le2|x|_1$ for all $x\in\mathbb C^{\mathfrak L}$.

*Proof.* Let $f_l:=\varepsilon_l^{1/s}=2^{-37H_{[l]}}$. If $\zeta\in\mathcal T_{\rho_l/8}$, then $\Phi^t_{F_l}(\zeta)\in\mathcal T_{\rho_l/4}$ for $0\le t\le1$ by Lemma 4.4, and there $\|DX_{F_l}\|_{0\to1}\le f_l$ by Lemma 4.1(d). Since $|\cdot|_0\le|\cdot|_1$, we have $\|B_1B_2\|_{0\to1}\le\|B_1\|_{0\to1}\|B_2\|_{0\to1}$, and Gronwall's inequality for $\frac d{dt}(D\Phi^t-I)=DX_{F_l}(\Phi^t)\,(I+(D\Phi^t-I))$ gives $\|D\Phi_l(\zeta)-I\|_{0\to1}\le e^{f_l}-1\le2f_l$.

Let $\zeta\in\mathcal T_{\rho_{l+1}}$. By Lemma 4.4, $|\Phi_{l'}(\zeta')-\zeta'|_1\le\rho_{l'}f_{l'}$, so for each $l'\le l$
$$ \Phi_{l'+1}\circ\dots\circ\Phi_l(\zeta)\in\mathcal T_{\rho_*},\qquad \rho_*\le\rho_{l+1}+\sum_{l''=l'+1}^l\rho_{l''}f_{l''}\le\rho_{l'}/8 .$$
By the chain rule $\|D\Psi_l(\zeta)-I\|_{0\to1}\le\prod_{l'\le l}(1+2f_{l'})-1\le4\sum_{l'}f_{l'}\le2^{-36H_0}$. $\square$

**The torus.** By Lemma 9.3, $|\Psi_{l+1}(z_0(\theta))-\Psi_l(z_0(\theta))|_1=|\Psi_l(\Phi_{l+1}(z_0(\theta)))-\Psi_l(z_0(\theta))|_1\le2|\Phi_{l+1}(z_0(\theta))-z_0(\theta)|_1\le2\rho_{l+1}f_{l+1}$ (the segment between the two points lies in $\mathcal T_{\rho_{l+1}}$). Hence
$$ u:=\lim_{l\to\infty}\Psi_l\circ z_0=:z_0+h:\ \mathbb T^N\to\mathbb C^{\mathfrak L}\tag{9.6}$$
exists uniformly; it is continuous and takes values in the real phase space. By Lemma 9.2 (and Fatou)
$$ \sum_{k\in\mathbb Z^N}w_\infty(k)|h_k|_1^s\le1 . \tag{9.7}$$
$\partial_{\theta_j}z_0(\theta)$ has only the two components $(j,\pm)$, of modulus $A_j$. Therefore $\partial_{\theta_j}(\Psi_l\circ z_0-z_0)=(D\Psi_l(z_0)-I)\partial_{\theta_j}z_0$ has $|\cdot|_1$-norm at most $2\eta A_j$. In the limit $l\to\infty$ we obtain
$$ |h(\theta)-h(\theta')|_1\le2\eta\sum_{j\le N}A_j|\theta_j-\theta'_j|\quad(\theta,\theta'\in\mathbb R^N),\qquad |h_k|_1\le\frac{2\eta A_j}{|k_j|}\ \text{ if }k_j\ne0. \tag{9.8}$$

**Proposition 9.4.** Let $v\in G_N$ and $u$ as above. For all $\theta\in\mathbb T^N$, $t\mapsto u(\theta+t\omega^\infty)$, $t\in\mathbb R$, is a solution of the Hamiltonian system of $H$ (i.e. of (3.1)), and $\int_0^{2\pi}\sum_{l\le N}p_l\,\partial_{\theta_j}y_l\,d\theta_j=2\pi\mu I_j$ on $u(\mathbb T^N)$ for all $j\le N$ and all values of the other angles.

*Proof.* Put $u_l(t)=\Psi_l(z_0(\theta+t\omega^\infty))$. As $\frac d{dt}z_0(\theta+t\omega^\infty)=X_{\langle\omega^\infty,J\rangle}(z_0(\theta+t\omega^\infty))$ and $\Psi_l$ is symplectic, that is $X_H\circ\Psi_l=D\Psi_l\,X_{H\circ\Psi_l}$, and as $X_{Q_{[l+1]}}=0$ on $T$ ($J$-degree $\ge2$),
$$ \dot u_l-X_H(u_l)=D\Psi_l\Big(X_{\langle\omega^\infty-\omega_{[l+1]},J\rangle}-X_{E_{[l+1]}}\Big)(z_0(\theta+t\omega^\infty)) .$$
By (9.2), Lemma 4.1(d) and Lemma 9.3 the right side has $|\cdot|_1$-norm at most $2\big(\sum_j2j|\omega_j^\infty-(\omega_{[l+1]})_j|A_j+\rho_{l+1}\big)\to0$ for $l\to\infty$, uniformly in $t$. $X_H$ is a polynomial vector field, and $u_l\to u(\theta+t\omega^\infty)$ uniformly. So $u(\theta+t\omega^\infty)$ satisfies the integrated equation.

The time-one map of a real Hamiltonian flow preserves $\oint\sum_lp_ldy_l$ over closed curves, since $\frac{d}{dt}\oint\sum p\,dy=-\oint dF=0$. So the integral over the curve $\theta_j\mapsto\Psi_l(z_0(\theta))$ is $2\pi\mu I_j$ by (3.7). For $l\to\infty$, $p\circ\Psi_l\circ z_0$ converges uniformly, and $\partial_{\theta_j}(y\circ\Psi_l\circ z_0)$ is bounded and converges as a distribution, hence weakly-* in $L^\infty(d\theta_j)$. So the integral passes to the limit. $\square$

**Rational independence.** Let $\mathbb Z^{(\infty)}$ be the set of all $k\in\mathbb Z^{\mathbb N}$ with finitely many $k_j\ne0$; $\mathbb Z^N\subset\mathbb Z^{(\infty)}$.

**Lemma 9.5.** There are numbers $\gamma_k>0$, $k\in\mathbb Z^{(\infty)}\setminus\{0\}$, which do not depend on $N$, such that
$$ G_N':=\{v\in G_N:\ |k\cdot\omega^\infty(v)|\ge\gamma_k\ \text{ for all }k\in\mathbb Z^N\setminus\{0\}\}\quad\text{satisfies}\quad P(\mathcal B_N\setminus G_N')\le3\cdot2^{-H_0/8}. $$

*Proof.* Let $k\in\mathbb Z^{(\infty)}\setminus\{0\}$, $j_k=\max\operatorname{supp}k$, $N\ge j_k$. Let $\mathcal C$ be a selected cell of level $n$, $d=\operatorname{sgn}k$. By Lemma 7.1(b), $D(k\cdot\omega^{(n)})[d]\ge\frac7{16}\sum|k_j|/\lambda_j\ge\frac1{3(j_k+1)}$ on $\mathcal C$. By Lemma 6.2 with $u=2|k|_12^{-19H_n}$,
$$P\big(|k\cdot\omega^{(n)}|\le u\,|\,\mathcal C\big)\le\sum_{i\in\operatorname{supp}k}\frac{3(j_k+1)\,u}{\kappa_i2^{-m_{n-1}}}=C_k\,2^{m_{n-1}-19H_n}\le C_k2^{-18H_n},\qquad C_k:=6|k|_1(j_k+1)\sum_{i\in\operatorname{supp}k}\kappa_i^{-1}.$$
Choose numbers $\varsigma_k>0$ with $\sum_k\varsigma_k\le1$, and $n=n(k)$ such that $C_k2^{-18H_{n(k)}}\le2^{-H_0/8}\varsigma_k$, and put $\gamma_k:=|k|_12^{-19H_{n(k)}}$. All this is independent of $N$. If $v\in G_N$ and $|k\cdot\omega^{(n)}(v)|>u$ for $n=n(k)$, then $|k\cdot\omega^\infty(v)|\ge u-|k|_12^{-19H_n}=\gamma_k$ by (9.3). So the exceptional set for $k$ has probability at most $2^{-H_0/8}\varsigma_k$. Sum over $k$ and use (8.9). (All sets are Borel sets, because on $G_N$ the $\omega_j^\infty$ are pointwise limits of the $\omega_j^{(n)}$, which are analytic on each selected cell.) $\square$

---
## 10. The limit $N\to\infty$; proof of Theorem 1

Let $H_0$ be so large that all previous results hold; this fixes $\mu_0(K,c_0)$ by (6.2). Let $\mathcal B=\prod_{i\ge1}[-\kappa_i,\kappa_i)$ with the product probability measure $P$. For $v\in\mathcal B$ let $v^N:=(v_1,\dots,v_N,0,0,\dots)$, which we also regard as an element of $\mathcal B_N$. Define

$$ G:=\{v\in\mathcal B:\ v^N\in G'_N\text{ for infinitely many }N\}, $$
a Borel set, as a limes superior of Borel sets. By Fatou's lemma for the indicator functions of the complements and by Lemma 9.5, and since $2^{-H_0/8}=\mu^{1/5120}$,
$$ P(G)\ge\limsup_{N\to\infty}P(v^N\in G'_N)\ge1-3\cdot2^{-H_0/8}\ge1-\mu^{1/6000}\qquad(\mu\text{ small}). $$

Fix $v\in G$ and write $V=V_v$, $\lambda_j=\lambda_j(v)$, $\psi_j=\psi_j(v)$; $\lambda_j^N=\lambda_j(v^N)$, $\psi_j^N=\psi_j(v^N)$, $V^N=V_{v^N}$. For the infinitely many $N$ with $v^N\in G_N'$ let $\omega^N=\omega^\infty(v^N)\in\mathbb R^N$ and $u^N=z_0^N+h^N$ be the objects of Section 9. All components with index $>N$ are put equal to $0$, and functions of $(\theta_1,\dots,\theta_N)$ are regarded as functions on $\mathbb T^{\mathbb N}$. On sequences $\zeta=(\zeta_{\mathfrak a})$, $\mathfrak a\in\mathbb N\times\{\pm\}$, we use $|\zeta|_1=\sum[\mathfrak a]|\zeta_{\mathfrak a}|$ and the energy norm $\|\zeta\|_e:=(\sum[\mathfrak a]|\zeta_{\mathfrak a}|^2)^{1/2}\le|\zeta|_1$.

**10.1 Compactness.** The set $\{|\zeta|_1\le1\}$ is compact for $\|\cdot\|_e$: it is closed under coordinatewise convergence, and $\sum_{[\mathfrak a]>j_0}[\mathfrak a]|\zeta_{\mathfrak a}|^2\le j_0^{-1}|\zeta|_1^2$. By (9.7), $|h_k^N|_1\le1$ for all $k\in\mathbb Z^{(\infty)}$ and
$$ \sum_{k:\,w_\infty(k)>\Lambda}|h^N_k|_1\le\Big(\sum_{k:\,w_\infty(k)>\Lambda}|h^N_k|_1^s\Big)^{1/s}\le\Lambda^{-1/s}, \tag{10.1}$$
where $w_\infty(k)=\prod_j(\xi_j^\infty)^{-s|k_j|}$ does not depend on $N$. As $\xi_j^\infty\le2\mu^{1/4}j^{-M/8}$ is $\leq \frac12$ and tends to $0$, the set $\{k\in\mathbb Z^{(\infty)}:w_\infty(k)\le\Lambda\}$ is finite for every $\Lambda$. By a diagonal argument there is a sequence $\mathcal N$ of values of $N\to\infty$ such that, along $\mathcal N$,
$$ h_k^N\to h_k\ \text{ in }\|\cdot\|_e\ \text{ for all }k\in\mathbb Z^{(\infty)},\qquad\omega_j^N\to\omega_j\ \text{ for all }j. $$
(The $\omega^N_j$ are bounded for fixed $j$ by (9.3), (2.3).) As $|\cdot|_1$ is lower semicontinuous for coordinatewise convergence, Fatou's lemma gives (9.7), and hence (10.1), also for the limits $h_k$. So $h:=\sum_kh_ke^{-ik\cdot\theta}$ converges absolutely, and $\sup_\theta\|h^N-h\|_e\le\sum_{k:\,w_\infty(k)\le\Lambda}\|h_k^N-h_k\|_e+2\Lambda^{-1/s}$ for every $\Lambda$, where the sum is finite. Hence $h^N\to h$ in $\|\cdot\|_e$, uniformly on $\mathbb T^{\mathbb N}$. Clearly $z_0^N\to z_0$ uniformly, where $z_0(\theta)_{(j,\pm)}=A_je^{\mp i\theta_j}$, $j\ge1$. So $u^N\to u:=z_0+h$ uniformly on $\mathbb T^{\mathbb N}$ in $\|\cdot\|_e$, and $u$ is continuous on $\mathbb T^{\mathbb N}$ (product topology) as a uniform limit of continuous functions of finitely many angles. By coordinatewise convergence, (9.8) holds for $h$:
$$ |h(\theta)-h(\theta')|_1\le2\eta\sum_{j\ge1}A_j|\theta_j-\theta_j'|,\qquad|h_k|_1\le2\eta A_j/|k_j|\ \text{ if }k_j\ne0;\qquad\eta=2^{-36H_0}=\mu^{9/160}. \tag{10.2}$$
Since $|v^N-v|_\infty\to0$, Lemma 2.1(b) gives $\lambda_j^N\to\lambda_j$ for all $j$, and (9.3) gives
$$ |\omega_j-\lambda_j|\le2^{-19H_0}/j=\mu^{19/640}/j\le\mu^{1/40}/j. $$
For $k\in\mathbb Z^{(\infty)}\setminus\{0\}$, $|k\cdot\omega|=\lim|k\cdot\omega^N|\ge\gamma_k>0$. So the $\omega_j$ are rationally independent. This is (0) of Theorem 1.

**10.2 The maps $Y,Z$.** According to (3.2) define for sequences with $\|\zeta\|_e<\infty$
$$ \mathcal S\zeta:=\Big(\sum_j\frac{\zeta_{(j,+)}+\zeta_{(j,-)}}{(2\lambda_j)^{1/2}}\,\psi_j,\ \ \sum_j\frac1i\Big(\frac{\lambda_j}2\Big)^{1/2}(\zeta_{(j,+)}-\zeta_{(j,-)})\,\psi_j\Big) , $$
and $\mathcal S^N$ in the same way with $\lambda_j^N,\psi_j^N$. For $f=\sum c_j\psi_j$ with $\sum j^2|c_j|^2<\infty$, $\int|f'|^2+V|f|^2=\sum\lambda_j^2|c_j|^2$, and $|V|\le1$. Hence $\mathcal S$ and all $\mathcal S^N$ are bounded from $\|\cdot\|_e$ to $H^1_0\times L^2$ with an absolute bound, and $\mathcal S$ is injective. Moreover $\mathcal S^N\zeta\to\mathcal S\zeta$ for each fixed $\zeta$: by Lemma 2.1, $\eta_{jl}(v^N)\to\eta_{jl}(v)$ with the majorant $|j^2-l^2|^{-1}$ ($l\neq j$), so $\psi_j^N\to\psi_j$ in $H^1_0$ for each $j$, and finite sequences are dense. As $u(\mathbb T^{\mathbb N})$ is compact in $\|\cdot\|_e$, $\mathcal S^Nu\to\mathcal Su$ uniformly on $\mathbb T^{\mathbb N}$, and then also $\mathcal S^Nu^N\to\mathcal Su$ uniformly. Put
$$ (Y^N,Z^N):=\mathcal S^Nu^N,\qquad(Y_1,Z_1):=\mathcal Su,\qquad (Y,Z):=\mu^{-1/2}(Y_1,Z_1). $$
$(Y,Z):\mathbb T^{\mathbb N}\to H^1_0\times L^2$ is continuous and real.

*Injectivity.* For $\theta,\theta'\in\mathbb T^{\mathbb N}$ choose representatives with $|\theta_j-\theta'_j|\le\pi$. Then $|z_0(\theta)-z_0(\theta')|_0=2\sum_jA_j|e^{-i\theta_j}-e^{-i\theta'_j}|\ge\frac4\pi\sum_jA_j|\theta_j-\theta'_j|$. By (10.2), $|h(\theta)-h(\theta')|_0\le2\eta\sum_jA_j|\theta_j-\theta_j'|$. As $\eta<\frac2\pi$ and $A_j>0$ for all $j$, $u(\theta)=u(\theta')$ implies $\theta=\theta'$. So $u$ and $(Y,Z)$ are injective.

**10.3 The equation.** Fix $\theta$ and let $y^N(t)=Y^N(\theta+t\omega^N)$, $y(t)=Y_1(\theta+t\omega)$, $z(t)=Z_1(\theta+t\omega)$. By Proposition 9.4, $y^N=\sum_{j\le N}y_j^N\psi_j^N$ solves (3.1) and $y^N_t=Z^N(\theta+t\omega^N)$. For fixed $t$, $\theta+t\omega^N\to\theta+t\omega$ in $\mathbb T^{\mathbb N}$, locally uniformly in $t$ for each component; since $\mathbb T^{\mathbb N}$ is compact and $Y_1,Z_1$ are (uniformly) continuous, along $\mathcal N$
$$ y^N\to y\ \text{ in }C([-t_0,t_0];H^1_0),\qquad y^N_t\to z\ \text{ in }C([-t_0,t_0];L^2)\qquad\text{for all }t_0>0. $$
So $y\in C^1(\mathbb R;L^2)$ and $y_t=z$. Let $\Pi^N$ be the orthogonal projection of $L^2$ onto the span of $\psi^N_1,\dots,\psi_N^N$. (3.1) means $y^N_{tt}-y^N_{xx}+V^Ny^N+\Pi^N\big((y^N)^3\big)=0$ in the sense of distributions. For $\chi\in C_c^\infty(\mathbb R\times(0,\pi))$,
$$ \iint\big(y^N\chi_{tt}+y_x^N\chi_x+V^Ny^N\chi\big)dx\,dt+\iint(y^N)^3\,\Pi^N\chi\,dx\,dt=0 . $$
$V^N\to V$ uniformly, $(y^N)^3\to y^3$ in $C([-t_0,t_0];L^2)$ because $H^1_0\subset L^\infty$, and $\|\chi-\Pi^N\chi\|_{L^2}\le(\lambda_{N+1}^N)^{-2}\|(-\partial_x^2+V^N)\chi\|_{L^2}\to0$, uniformly in $t$. In the limit, $y$ is a solution of (1.2) in the sense of distributions, $y\in C(\mathbb R;H^1_0)\cap C^1(\mathbb R;L^2)$. (Since $y^3\in C(\mathbb R;H^1_0)$ it is also the unique mild solution with its initial data.) So $\mu^{-1/2}y(t)=Y(\theta+t\omega)$ solves (1.1) with time derivative $Z(\theta+t\omega)$. This is (i).

**10.4 Actions and Fourier coefficients.** By (10.2) and the boundedness of $\mathcal S^N$, the functions $\theta_j\mapsto Y^N(\theta)\in H^1_0$ are Lipschitz, uniformly in $N$ and in the other angles, and so is $Y_1$. By Proposition 9.4 and the orthonormality of the $\psi_l^N$,
$$ \int_0^{2\pi}\int_0^\pi Z^N\,\partial_{\theta_j}Y^N\,dx\,d\theta_j=\int_0^{2\pi}\sum_{l\le N}p_l\partial_{\theta_j}y_l\,d\theta_j=2\pi\mu I_j\qquad(N\ge j). $$
$Z^N\to Z_1$ uniformly in $L^2(0,\pi)$; $\partial_{\theta_j}Y^N$ is bounded in $L^\infty(d\theta_j;H^1_0)$ and converges to $\partial_{\theta_j}Y_1$ as a distribution, hence weakly-* in $L^\infty(d\theta_j;L^2)$. So $\int_0^{2\pi}\int_0^\pi Z_1\partial_{\theta_j}Y_1dxd\theta_j=2\pi\mu I_j$. Dividing by $\mu$ (scaling of $Y$ and $Z$) we get (ii), with equality.

For (iii): $\langle\psi_j,Y_1(\theta)\rangle=(2\lambda_j)^{-1/2}(u_{(j,+)}+u_{(j,-)})$. The coefficient of $e^{-i\theta_j}=e^{-ie_j\cdot\theta}$ is $(2\lambda_j)^{-1/2}(A_j+(h_{e_j})_{(j,+)}+(h_{e_j})_{(j,-)})$, and by (10.2) with $k=e_j$ the last two terms are together at most $2\eta A_j$. After multiplication with $\mu^{-1/2}$ the coefficient of $\langle\psi_j,Y\rangle$ is $(2\lambda_j)^{-1/2}I_j^{1/2}(1+\vartheta_j)=\frac{a_j}2(1+\vartheta_j)$, $|\vartheta_j|\le2\eta\le\mu^{1/40}$.

For (iv): $P$ is even, i.e. invariant under $\zeta\mapsto-\zeta$; since $(U_kJ^m)(-\zeta)=(-1)^{|k|_1}(U_kJ^m)(\zeta)$, all series in the construction contain only indices with $|k|_1$ even, the maps $\Phi_l$ commute with $\zeta\mapsto-\zeta$, and $u^N(\theta+\pi(1,1,\dots))=-u^N(\theta)$. So $h_0=0$. From (10.2) with $\int h=0$ we get $\sup_\theta|h(\theta)|_1\le2\pi\eta\sum_jA_j$. Hence $\|(Y,Z)(\theta)-\mu^{-1/2}\mathcal Sz_0(\theta)\|_{H^1\times L^2}\le C\eta\sum_jI_j^{1/2}$, and $\mu^{-1/2}\mathcal Sz_0(\theta)=\big(\sum a_j\cos\theta_j\,\psi_j,-\sum\lambda_ja_j\sin\theta_j\,\psi_j\big)$ is the torus of the linear equation. Finally $\|z_0(\theta)-z_0(\theta')\|_e\le\sum_j(2j)^{1/2}A_j|\theta_j-\theta'_j|$; with (10.2) and the boundedness of $\mathcal S$ this gives the Lipschitz bound in (iv). This completes the proof of Theorem 1. $\square$

**10.5 Proof of Corollary 2.** Let $\mu_n:=n^{-12000}$ and let $G_n$ be the event of Theorem 1 for $\mu_n$ and the given sequence $(I_j)$ ($n$ large). The complements have probabilities $\le\mu_n^{1/6000}=n^{-2}$. So almost every $v$ belongs to $G_n$ for all $n\ge n(v)$. Fix such a $v$, let $n\ge n(v)$ be large, $\mu_{n+1}<\mu\le\mu_n$, and put $c=c(\mu):=\mu_n/\mu\in[1,(1+\frac1n)^{12000}]$. Then $c\le1+\frac Cn=1+C\mu_n^{1/12000}\le1+2C\mu^{1/12000}\le1+\mu^{1/13000}$ and $\mu_n^{1/40}\le2\mu^{1/40}$ for $n$ large. If $y$ solves (1.1) with $\mu_n$ in place of $\mu$, then $c^{1/2}y$ solves (1.1), because $\mu(c^{1/2}y)^3=c^{1/2}\mu_ny^3$. Hence, with $(Y,Z)$ and $\omega$ from Theorem 1 for $\mu_n$, the map $c^{1/2}(Y,Z)$ and the same $\omega$ have the properties (0), (i), (iv) for (1.1); the $j$-th action is $cI_j$, and the coefficient in (iii) is $c^{1/2}\frac{a_j}2(1+\vartheta_j)$, where $c^{1/2}a_j=(2cI_j/\lambda_j)^{1/2}$. $\square$

---
## 11. What this does and does not settle

**It settles** the Claim in full, with $M(K)=10^9(K+1)$, for the potentials $V_v=-2\sum v_i\cos2ix$ with $\kappa_i\ge c_0i^{-K}$, $\sum\kappa_i\le r_*=1/2560$. More precisely:

* Only the upper bound $0<I_j\le j^{-M}$ is used. So sequences with $j^{-M}/2\le I_j\le j^{-M}$, with $cj^{-M}\le I_j\le Cj^{-M}$ (replace $I_j$ by $I_j/C$ and $\mu$ by $C\mu$; then $C\mu\le\mu_0$ is needed and the error bounds contain $C\mu$), or with any faster decay, are covered. The actions of the torus are exactly the prescribed ones; the errors in the frequencies and in the first Fourier coefficients are $O(\mu^{1/40})$, uniformly in $j$; the exceptional probability is $\le\mu^{1/6000}$, uniformly in the sequence $(I_j)$.
* Corollary 2 gives, for a fixed sequence $(I_j)$, a statement for almost every fixed potential of the family and all small $\mu$; there the actions are the prescribed ones up to one common factor $c(\mu)\to1$. By scaling, this is a statement on small solutions of the fixed equation $y_{tt}-y_{xx}+V_vy+y^3=0$: for almost every $v$ and all $0<\varepsilon\le\varepsilon_0(v)$ it has a full-dimensional torus with the actions $\varepsilon\,c(\varepsilon)I_j$.
* The torus is a homeomorphic image of $\mathbb T^{\mathbb N}$ (a continuous injective map on a compact space). By (9.7) and Fatou's lemma its Fourier coefficients satisfy $\sum_kw_\infty(k)|h_k|_1^s\le1$, hence $\sum_k\prod_j(\xi_j^\infty)^{-|k_j|}|h_k|_1\le1$; so the Fourier series of $h$ converges absolutely for complex angles with $|\operatorname{Im}\theta_j|\le\log(1/\xi_j^\infty)$ for all $j$, and $\log(1/\xi_j^\infty)\ge\frac{M_1}8\log j+\frac14\log\frac1\mu-\log2$.

**It does not settle:**

* *Small $M$.* $10^9(K+1)$ is an artefact of the proof (of the tiny exponent $s$ and of $\nu=1/(100(K+4))$). Nothing is said about the optimal $M$, nor about a threshold below which such tori do not exist.
* *All tori for one potential.* The event $G$ in Theorem 1 depends on $\mu$ and on the sequence $(I_j)$, and so does the set of full measure in Corollary 2 on $(I_j)$. It is not proved that for almost every fixed $v$ the tori exist for all sequences $(I_j)$ at the same time, nor that for fixed $v$ the actions can be prescribed exactly for all small $\mu$.
* *A given potential.* No explicit arithmetic condition on $V$ or on $(\lambda_j(V))$ is shown to be sufficient; the potentials are only shown to be typical. No Diophantine property of $\omega$ is claimed, only rational independence.
* *Large potentials.* $\sum\kappa_i\le r_*$ is used in Section 2 (perturbation theory of the Dirichlet spectrum, uniform in the mode).
* *Other equations.* Periodic boundary conditions, higher dimension, other nonlinearities and derivative nonlinearities are not treated.
* *Dynamics near the torus.* Neither linear nor nonlinear stability, nor uniqueness, nor the size of the union of these tori is discussed. (For the systems with $N$ modes the normal form (9.2) is available with bounds independent of $N$, but we have not drawn conclusions for the limit.)
* $\mu_0$ is extremely small. The proof needs $H_0$ of the order $10^7$ (for instance in (8.6)), which means $\mu_0<2^{-10^9}$.

---
## 12. What is new and what is due to others

**No result from the literature is used in the proof** apart from textbook facts (contraction principle, Cauchy estimates, min–max principle, Gronwall, Fatou, Markov, Picard iteration). In particular nothing rests on an unrefereed text.

**The problem.** J. Bourgain, *Construction of approximative and almost periodic solutions of perturbed linear Schrödinger and wave equations* (read as preprint IHES/M/95/80, August 1995; the published version is Geom. Funct. Anal. 6 (1996), 201–230, which I did not consult) constructs in its Section 6 almost periodic solutions with a full set of frequencies for $u_{tt}-u_{xx}+Vu+\varepsilon f(u)=0$ with a typical potential, "a very rapidly decreasing sequence" of amplitudes, and says in the summary and in the closing remark that a less restrictive decay is desirable. X. Yuan, arXiv:1212.4559v1 (19 December 2012), states as Problem 1, and attributes to Kuksin and Bourgain, the question whether there are infinite-dimensional KAM tori with $I_j\approx|j|^{-M}$.

**Known results nearest to Theorem 1** (as far as I could find; a short search on the web and in the arXiv listing on 30 December 2026):

* H. Cong, X. Yuan, arXiv:1905.08398v1 (21 May 2019; published in Ann. Inst. H. Poincaré C, doi 10.1016/j.anihpc.2020.09.006), Theorem 1.4: the wave equation $u_{tt}=u_{xx}-V*u-u^3$ on $[0,\pi]$, Dirichlet conditions, with a *Fourier multiplier* $V*$. For a given nonresonant frequency there is a multiplier such that a full-dimensional torus with $I_n\sim\epsilon^2e^{-2rn^\theta}$, $0<\theta<1$, exists.
* Z. Tong, Y. Li, *What is the fate of full-dimensional tori with polynomial decay in nonlinear Schrödinger equations?*, arXiv:2610.22072v4 (20 December 2026; **unrefereed**), called [TL] below; I read the whole source. Theorem 1.2: for the *quintic Schrödinger equation on the circle with a random Fourier multiplier*, $M>4$, almost every multiplier and all small $\mu$ there is a full-dimensional torus with actions $\sim\langle j\rangle^{-M}$. Theorem 1.1: there is also a multiplier with a Diophantine property of Bourgain's type for which no forward trajectory stays near such a torus. According to the introduction of [TL], the slowest decay known before for that equation was $\exp(-c(\log|j|)^\sigma)$, $\sigma>2$ (H. Cong, 2024), the problem of polynomial decay was posed by Kuksin (2004) and Bourgain (2004), and Biasco, Massetti and Procesi (2023) constructed Sobolev almost periodic solutions with sparse sets of tangential modes; I have not read these papers.
* Y. Dong, W. Jian, X. Yuan, arXiv:2611.26634v1 (12 October 2026; unrefereed; I read the abstract and Theorem 1.1): the wave equation with a white-noise potential, tori of *finite* dimension.

I found no paper which contains the Claim, or polynomially decaying actions for a wave equation, or for a true (multiplicative) potential.

**Ideas taken from the literature.** The complex coordinates $z_j$ together with the quantities $J_j=|z_j|^2-I_j$ for tori with infinitely many small actions are used in the papers of Cong–Yuan and Tong–Li quoted above (according to [TL] the use of these coordinates goes back to Bourgain 2005). The following ideas are taken from [TL]. (1) Terms with small divisors are not excluded by a Diophantine condition; they are kept until a later scale, and the probabilities of these events are summed against the size of the terms. (2) The Hamiltonian is graded by the degree in $J$, and only $P_{\le1}$ has to be removed; the identity $P_{\le1}\{Q,F\}=P_1\{Q,F^0\}$ (Lemma 5.1) is the algebra of their triangular step. (3) The probability of a small divisor is estimated by slicing a product measure along the signs of the integer vector (Lemma 6.2), conditionally on what was used before. (4) The passage from a sequence $\mu_n$ with $\mu_n/\mu_{n+1}\to1$ to all small $\mu$ by homogeneity (Corollary 2). Theorem 1.1 of [TL] is a warning that a Diophantine condition alone cannot be expected to suffice.

**What is new here** (to my knowledge):

* The equation: a wave equation with a true potential. There is no conservation of momentum; the frequencies satisfy $\omega_b-\omega_j\to b-j$, so that one low combination $k\cdot\omega$ is close to infinitely many differences $\omega_b-\omega_j$ at the same time (this is dealt with in Step 2b of Proposition 7.2: one integer $q$ replaces all pairs with $b-j=q$); and the parameters $v_i$ have ranges $\kappa_i$ that decay, which enters only through low modes $i\lesssim L_n^2$.
* The $\ell^s$ quasi-norm $[[\cdot]]_{w,\rho}$ of the derivatives of the Hamiltonian on the torus, with $s$ an absolute constant, and its bracket inequality with a constant independent of $N$. All losses from small divisors and from shrinking of domains are then powers $2^{CsH}$, whereas the gain $2^{-H/4}$ from the probability of a small divisor is not raised to the power $s$. This replaces expansions into trees and the accounting of single divisors in [TL].
* Majorants on the parent cell (Section 8.1): the random set of removed indices enters the bounds only through the indicator functions $\mathbf 1[\mathcal C'\in\mathcal D(k)]$, so that one application of Markov's inequality per level is enough.
* Weights $w_{n,i}$ which are used up scale by scale (Lemma 6.1). At the scale $H$ essentially only modes $j\ge2^{\nu H}$ lose, and the total loss of the mode $j$ is $j^{C/\nu}$, a power of $j$.
* The frequencies are not prescribed and no counterterm is needed; since all transformations are symplectic and the torus is the image of $\{J=0\}$, the actions are exactly the prescribed ones.

---
## 13. Delicate steps, and how the proof was checked

The steps which I regard as delicate, and where a referee should look first:

1. *Lemma 4.2 (bracket inequality).* It needs that all coefficients in the basis $U_kJ^m$ of the products and derivatives occurring in $\langle A,B\rangle$ are nonnegative, that $|\{A,B\}|\prec\langle|A|,|B|\rangle$ in this basis (not only in the monomial basis), and that the entries are graded by the Fourier index of the *derivative* on the torus. The supremum over the parameters is taken inside all sums.
2. *Sections 8.1–8.4 (majorants on the parent cell, Markov).* $\hat Y_i$ and therefore $d_k$ must not depend on the sub-cell, while $\mathcal R(\mathcal C')$ does; $D_i\prec\hat Y_i$; and one set $\mathcal R(\mathcal C')$ is used in all 18 sub-steps of the level, although the frequencies move by $2^{-20H_n}$. The 18 sub-steps lead from $H_n$ to $H_{n+1}=\alpha H_n$; one needs $80\alpha s=\frac1{50}<\frac18$ in part (4) of 8.4, and in (8.3) the total loss $2^{21sH_n}$ of the 18 sub-steps must be small compared with the inverse $2^{40sH_n}$ of the initial size of $E^{(n)}$.
3. *Proposition 7.2.* The bound must be uniform in $N$ although there are infinitely many pairs of high modes $(b,j)$ with $\omega_b-\omega_j$ near a given integer. High pairs do not meet the support of the low index $k$, and only parameters $v_i$ with $i\lesssim L_n^2$ are used for the slicing; otherwise the factor $\kappa_i^{-1}\le c_0^{-1}i^K$ could not be controlled.
4. *Lemma 6.1.* The total loss of weight of the mode $j$ must be a fixed power of $j$, and at the same time every entry with an index that is not low must gain $2^{-80\alpha sH_n}$ in each sub-step. This fixes the size of $M$.
5. *Neighbourhoods $\mathcal C_*$ in the sup norm of $v$.* The derivative of $\omega^{(n)}$ in a direction $d$ with $|d|_\infty\le1$, uniformly in $N$, is obtained from Cauchy's estimate on neighbourhoods that are much wider than the cell in the directions with small $\kappa_i$ (Lemma 7.1). This is possible because Lemma 2.1 holds for all complex $v$ with $|v|_\infty\le4r_*$.
6. *The limit $N\to\infty$.* The bound (9.7) with the weight $w_\infty$, which does not depend on $N$, gives compactness in the energy norm; the good events for different $N$ are not nested, therefore $G$ is defined as a limes superior.

**Uniformity.** Constants called $C$ are absolute. The largeness conditions on $H_0$ depend on $K$ ($L_0\ge10$ in Section 6, Lemma 6.1), on $K,c_0$ (Proposition 7.2), or are absolute (all others). None depends on $N$, on the mode, on the level $n$ or on $(I_j)$: conditions of the form $2^{-aH_n}\cdot C\le1$ hold for all $n$ if they hold for $n=0$, and the condition with $2^{-n-2}$ in Section 8.1 holds for all $n$ because $H_n=\alpha^nH_0$.

**Checks.** After writing, every inequality was recomputed line by line. In addition the following identities and inequalities were tested numerically on random examples with a few modes (these tests are not part of the proof): formula (2.1), Lemmas 2.1 and 2.2 (truncated matrices); the bracket formula in the basis $U_kJ^m$, the coefficientwise domination of Lemma 4.2(a) and the inequality of Lemma 4.2(b); Lemma 5.1, rule (5.2) and the full identity (5.6) of Proposition 5.2(b), up to rounding errors of size $10^{-14}$. For two modes, three steps of (5.3), (5.6) and the composition of the flows as in Section 9 were computed numerically and compared with a direct integration of the Hamiltonian system: the defect of the invariance equation was $5\cdot10^{-3}$, $7\cdot10^{-5}$, $1.4\cdot10^{-8}$, $2.4\cdot10^{-12}$ after $0,1,2,3$ steps, and the actions agreed with the prescribed ones to $12$ decimals (this tests the algebra and the signs, not the estimates). All conditions "$H_0$ large" were also evaluated together, for the levels $n\le6$ and all sub-steps and for several $(K,c_0)$: they are compatible and hold from $H_0\approx5.2\cdot10^6$ on; the most restrictive one is (8.6). The explicit numerical inequalities of Sections 2–10 were recomputed with exact or 30-digit arithmetic.

Two agents (language models) started by me read a snapshot of this text without any other information (Corollary 2 and Section 10.5 were not yet contained in it), re-derived Sections 2–10 by hand and tested them with their own programs. Both found no gap. Their remarks on the wording have been taken into account; the only one which concerned a statement was an inaccurate formulation of the Lipschitz property in Theorem 1(iv), which is now an explicit bound. This does not replace refereeing.
