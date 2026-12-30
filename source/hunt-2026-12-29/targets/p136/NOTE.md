*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). The audits `AUDIT-1.md` and `AUDIT-2.md` in this folder are about this text (sha256 of the original file: 1bde2bbd61562f0625e8d7171fa010f4d72efde262a2d5375d86897c72cface4; it is unchanged below this paragraph). Read it together with `CORRECTIONS.md`: none of the corrections changes a theorem except where a statement becomes stronger. The proof is unrefereed and has not been checked by a human.*

# Actions of small solutions of perturbed cubic NLS on the circle: stability for all entire data, instability for data in a fixed strip

**Problem.** Bourgain (1997) asked for a counterpart of the convex Nekhoroshev theorem for Hamiltonian PDE. Pöschel (Nonlinearity 12 (1999), Remark 3) proved one for data that are very close to finite dimensional subspaces and wrote: "It is an open question, however, whether the result extends to general analytic initial data." We study this question for the cubic NLS on the circle with a perturbation of higher order, for **all** small data of a class and **without external parameters**.

**Answer in short.** For general (possibly non-local) analytic Hamiltonian perturbations the answer is

* **no** for data analytic in a fixed strip: there is one real analytic, gauge and translation invariant perturbation $F$ of order six such that for every $a>0$ there are $M=M(a)$ and, for all small $\varepsilon$, data with $|u_n(0)|\le C\varepsilon e^{-a|n|}$ for which $|u_4|^2$ changes by at least $\varepsilon^2/20$ within a time $\varepsilon^{-M}$ (Theorem 3);
* **yes** for all entire data and all powers of $1/\varepsilon$, and for data in a strip of width $a$ up to times $\varepsilon^{-M}$ with $M$ growing like a constant times $e^{a}$ (Theorem 1). This holds for every perturbation in the class, in particular for all local analytic nonlinearities.

So in this class the exact borderline for "all powers of $1/\varepsilon$" lies between a fixed strip and entire functions, and the largest admissible $M$ for width $a$ is between $c\,e^{a}$ and $C e^{20a}$.
For local nonlinearities we do not know whether instability occurs; see the last sections.

---

## 0. Setting and results

### 0.1 Setting

$u=(u_n)_{n\in\mathbb Z}$ are the Fourier coefficients of $u(x)=\sum u_ne^{inx}$, $\langle n\rangle^2=1+n^2$, $\|u\|_1^2=\sum\langle n\rangle^2|u_n|^2$ (the norm of $H^1(\mathbb T)$). The equations of motion are $i\dot u_n=\partial H/\partial\bar u_n$ with

$$H=H_\lambda+F,\qquad H_\lambda=\Lambda+\frac\lambda2\sum_{n_1+n_2=m_1+m_2}u_{n_1}u_{n_2}\bar u_{m_1}\bar u_{m_2},\qquad \Lambda=\sum_n n^2|u_n|^2,\qquad \lambda\in\mathbb R\setminus\{0\}. \tag{0.1}$$

For $F=0$ this is $iu_t=-u_{xx}+\lambda|u|^2u$.

**The class $\mathcal P(C_0)$ of perturbations.** $F=\sum_{j\ge3}F_{2j}$ is real valued,
$$F_{2j}=\sum_{n,m\in\mathbb Z^j,\ \sum n_i=\sum m_i} f_{n,m}\,u_{n_1}\cdots u_{n_j}\bar u_{m_1}\cdots\bar u_{m_j},\qquad |f_{n,m}|\le C_0^{\,j}. \tag{0.2}$$
These are the gauge and translation invariant analytic perturbations of order $\ge6$ with "bounded coefficients". $H^1(\mathbb T)$ is an algebra, hence $X_F$ is analytic from a ball of $H^1$ to $H^1$ and $\|X_F(u)\|_1=O(\|u\|_1^5)$. The class contains the local equations
$$iu_t=-u_{xx}+\lambda|u|^2u+\varphi(|u|^2)u,\qquad \varphi(z)=\sum_{k\ge2}\varphi_kz^k \text{ real analytic near }0. \tag{0.3}$$
$F$ is called *even* if $f_{-n,-m}=f_{n,m}$; then the odd functions (Dirichlet conditions on $[0,\pi]$) form an invariant space.

$I_n=|u_n|^2$ are the actions. Small means $\|u(0)\|_1\le\varepsilon$; then $\sum\langle n\rangle^2 I_n(0)\le\varepsilon^2$.

**What is trivial.** After one step of the normal form with respect to $\Lambda$ (whose divisors are integers) the actions move with speed $O(\varepsilon^6)$. So for every datum in $H^1$ they change by $o(\varepsilon^2)$ for $|t|\ll\varepsilon^{-4}$, and nothing about convexity is used. Everything beyond $|t|\sim\varepsilon^{-4}$ is non-trivial.

### 0.2 Stability

**Theorem 1.** *Let $N\ge1$ be an integer, $A=6\sqrt5\,N$, and let $H$ be as above with $F\in\mathcal P(C_0)$. There are $\varepsilon_0,c>0$ and $C$, depending only on $N,\lambda,C_0$, such that the following holds for every $u(0)$ with $\|u(0)\|_1\le\varepsilon\le\varepsilon_0$ and every integer $L\ge1$. Put*
$$\kappa_L=\varepsilon^{-2}\Big(\sum_{|n|>L}I_n(0)^2\Big)^{1/2},\qquad \tau_L=\varepsilon^{-2}\sum_{|n|>L}\langle n\rangle^2I_n(0),\qquad r_0=\max\big(\kappa_L,\ C\varepsilon^{2/3}\big).$$
*If $A^{2L+1}r_0\le c$, then for all $|t|\le c\,r_0^{2N+2}\,\varepsilon^{-2N-4}$*
$$\sum_n\langle n\rangle^2\,|I_n(t)-I_n(0)|\ \le\ C\varepsilon^2\big(L^{5/2}A^{2L+1}r_0+\tau_L+\varepsilon^2\big). \tag{0.4}$$

**Corollary 1.1 (strip).** *Let $|u_n(0)|\le K_0\,\varepsilon e^{-a|n|}$ with $a>\log(6\sqrt5N)$. For every $M<2N+4$ there are $\delta>0$ and $C$ (depending on $M,N,a,K_0,\lambda,C_0$) with*
$$\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}\qquad\text{for }|t|\le\varepsilon^{-M},\ 0<\varepsilon\le\varepsilon_0 .$$

**Corollary 1.2 (all entire data, all powers).** *Let $(K_a)_{a>0}$ be any family of numbers. If $|u_n(0)|\le K_a\,\varepsilon e^{-a|n|}$ for all $a>0$ and $n$, then for every $M$ there are $\delta>0$, $C$, $\varepsilon_0>0$ with $\sum\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}$ for $|t|\le\varepsilon^{-M}$, $\varepsilon\le\varepsilon_0$.*

The condition in Corollary 1.2 describes exactly the bounded subsets of the space of entire functions (multiplied by $\varepsilon$); for example $|u_n(0)|\le\varepsilon e^{-|n|g(|n|)}$ with $g\to\infty$ arbitrarily slowly.

**Corollary 1.3 (odd data, Dirichlet conditions).** *If $F$ is even and $u(0)$ is odd, then Theorem 1 holds with $A^{2L+1}$ replaced by $A^{L}$, and Corollary 1.1 holds under the weaker condition $a>\frac12\log(6\sqrt5N)$.*

The next result needs no decay at all beyond $H^1$, but it only reaches the first non-trivial time scale.

**Theorem 2.** *Let $F\in\mathcal P(C_0)$, $0\le s<2$, $S<\infty$. Then*
$$\sup_{\|u(0)\|_1\le\varepsilon}\ \sup_{|t|\le S\varepsilon^{-4}}\ \varepsilon^{-2}\sum_n\langle n\rangle^s|I_n(t)-I_n(0)|\ \longrightarrow\ 0\qquad(\varepsilon\to0).$$
*Consequently there is a function $S(\varepsilon)\to\infty$ such that this holds with $S=S(\varepsilon)$.*

### 0.3 Instability

**Theorem 3.** *Let $\lambda\ne0$. There are $C_0$ and one perturbation $F\in\mathcal P(C_0)$ with the following property. For every $a>0$ there are $M,C,\varepsilon_0$ such that for every $0<\varepsilon\le\varepsilon_0$ there is a solution $u(t)$ of the system with Hamiltonian $H_\lambda+F$ with*
$$\sum_n|u_n(0)|\,e^{a|n|}\le C\varepsilon \qquad\text{and}\qquad \big||u_4(T)|^2-|u_4(0)|^2\big|\ge\tfrac1{20}\varepsilon^2\quad\text{for some }0<T\le\varepsilon^{-M}. \tag{0.5}$$
*One can take $M\le C_1e^{20a}$ with an absolute constant $C_1$.*

The perturbation is explicit: $H_\lambda+F=(\Lambda+Z_4+P)\circ\Phi^{-1}$, where $\Phi$ is the standard normal form map of the cubic NLS, $Z_4=\lambda(\sum I_n)^2-\frac\lambda2\sum I_n^2$ and $P$ is a series of resonant monomials of degree $\ge18$ written down in (4.1)–(4.3).

Theorems 1 and 3 concern the same class of perturbations and the same class of data. Together they give, for the supremum $M_c(a)$ of all $M$ such that *for all $F\in\bigcup_{C_0}\mathcal P(C_0)$ and all data with $\sum|u_n(0)|e^{a|n|}\le\varepsilon$ one has $\sup_{|t|\le\varepsilon^{-M}}\sum\langle n\rangle^2|I_n(t)-I_n(0)|=o(\varepsilon^2)$*:
$$c\,e^{a}\ \le\ M_c(a)\ \le\ C\,e^{20a}\qquad(a\ge a_0). \tag{0.6}$$

**Conventions.** $\{G,K\}=-i\sum_n(\partial_{u_n}G\,\partial_{\bar u_n}K-\partial_{\bar u_n}G\,\partial_{u_n}K)$, so $\dot G=\{G,H\}$. With $u_n=\sqrt{I_n}e^{-i\theta_n}$ the equations are $\dot\theta_n=\partial H/\partial I_n$, $\dot I_n=-\partial H/\partial\theta_n$. $\mathcal M=\sum|u_n|^2$. For integer vectors $k$ with finite support $|k|_1=\sum|k_n|$, $|k|=(\sum k_n^2)^{1/2}$, and
$$\mathcal R=\Big\{k\in\mathbb Z^{(\mathbb Z)}:\ \sum k_n=\sum nk_n=\sum n^2k_n=0\Big\},\qquad \mathcal R_K=\{k\in\mathcal R:|k|_1\le K\}.$$

---

## 1. Preliminaries used for all theorems

$C$ denotes constants depending only on $N,\lambda,C_0$ (and on $S,s$ in Section 3); they may change from line to line.

### 1.1 Polynomials with bounded coefficients

For $d\ge1$ let $\mathcal P_d$ be the space of all $P(u)=\sum c(n,m)\,u_{n_1}\cdots u_{n_d}\bar u_{m_1}\cdots\bar u_{m_d}$, the sum over $(n,m)\in\mathbb Z^d\times\mathbb Z^d$ with $\sum n_i=\sum m_i$, and $|P|:=\sup|c|<\infty$. Symmetrizing in $n$ and in $m$ does not increase $|P|$.

* (1.1) Let $\tilde u=\sum|u_n|e^{inx}$. Then $|P(u)|\le|P|\,\frac1{2\pi}\int|\tilde u|^{2d}dx\le C_d|P|\|u\|_1^{2d}$, and $|\partial_{\bar u_l}P|$ is at most $d|P|$ times the $l$-th Fourier coefficient of $\tilde u^d\bar{\tilde u}^{d-1}$. Hence $\|X_P(u)\|_1\le C_d|P|\|u\|_1^{2d-1}$, because $H^1(\mathbb T)$ is an algebra. For $|w|_a:=\sum|w_n|e^{a|n|}$, $a\ge0$, we get in the same way $|X_P(w)|_a\le d|P||w|_a^{2d-1}$, since $|l|\le\sum|n_i|+\sum|m_i|$ for the remaining indices.
* (1.2) If $P\in\mathcal P_d$, $P'\in\mathcal P_{d'}$, then $\{P,P'\}\in\mathcal P_{d+d'-1}$ and $|\{P,P'\}|\le2dd'|P||P'|$: in $\sum_l\partial_{u_l}P\,\partial_{\bar u_l}P'$ the contracted index $l$ is determined by the other indices of its monomial (momentum).
* (1.3) For a monomial, $\{u_{n_1}\cdots\bar u_{m_d},\Lambda\}=-i\big(\sum n_i^2-\sum m_i^2\big)u_{n_1}\cdots\bar u_{m_d}$. A monomial is *resonant* if $\sum n_i^2=\sum m_i^2$.

With $u_n=\sqrt{I_n}e^{-i\theta_n}$ a monomial equals $\prod\sqrt{I_{n_i}}\prod\sqrt{I_{m_i}}\;e^{i\kappa\cdot\theta}$ with the *harmonic* $\kappa=\sum_i(e_{m_i}-e_{n_i})$, $|\kappa|_1\le2d$; for resonant monomials $\kappa\in\mathcal R$. If $f$ has harmonic $\kappa$ (i.e. $f=f_0(I)e^{i\kappa\cdot\theta}$) and $G=G(I)$, then
$$\{f,G\}=i\,(\kappa\cdot\partial_IG)\,f. \tag{1.4}$$

### 1.2 Normal form of the linear flow

**Lemma 1.1.** *Let $n_0\ge2$, $H=H_\lambda+F$, $F\in\mathcal P(C_0)$. There is a real analytic symplectic map $\Phi$ from a ball of $H^1$ into $H^1$, commuting with gauge rotations and translations, with $\|\Phi^{\pm1}(w)-w\|_1\le C\|w\|_1^3$ and*
$$H\circ\Phi=\Lambda+Z_4+Z_6+\dots+Z_{2n_0}+R,\qquad Z_4=\lambda\mathcal M^2-\frac\lambda2\sum_n|w_n|^4 .$$
*Here $Z_{2j}\in\mathcal P_j$ is real and contains only resonant monomials, and $|R(w)|\le C\|w\|_1^{2n_0+2}$, $\|X_R(w)\|_1\le C\|w\|_1^{2n_0+1}$. The constants depend on $n_0,\lambda,C_0$.*

*Proof.* This is the classical procedure; the divisors in (1.3) are integers. Suppose that $H^{(j)}=\Lambda+Z_4+\dots+Z_{2j-2}+P_{2j}+O(2j+2)$ with $P_{2j}\in\mathcal P_j$. Let $\chi_j\in\mathcal P_j$ have the coefficients $ic/(\sum n_i^2-\sum m_i^2)$ on the non-resonant monomials of $P_{2j}$ with coefficients $c$, and $0$ on the resonant ones. Then $\chi_j$ is real, $|\chi_j|\le|P_{2j}|$ and $\{\Lambda,\chi_j\}=Z_{2j}-P_{2j}$, where $Z_{2j}$ is the resonant part of $P_{2j}$. The time one map $\Phi_j$ of $X_{\chi_j}$ is analytic on a small ball of $H^1$, and $\Phi_j(w)-w=O(\|w\|_1^{2j-1})$ by (1.1). We have $\Lambda\circ\Phi_j-\Lambda=\int_0^1(Z_{2j}-P_{2j})\circ\Phi_j^\tau d\tau$, and $X_{G\circ\Phi_j}=(D\Phi_j)^{-1}X_G\circ\Phi_j$ for the other terms. So $H^{(j)}\circ\Phi_j-\Lambda$ has a vector field which is analytic from a ball of $H^1$ to $H^1$. Its Taylor series is given by the Lie series, whose terms are in the classes $\mathcal P_l$ by (1.2), and the terms of degree $\le2j$ are $Z_4+\dots+Z_{2j}$. After the steps $j=2,\dots,n_0$ the remainder $R$ has an analytic bounded vector field on a ball whose Taylor series starts with degree $2n_0+1$; this gives the estimates (Schwarz lemma). Finally $n_1+n_2=m_1+m_2$, $n_1^2+n_2^2=m_1^2+m_2^2$ imply $\{n_1,n_2\}=\{m_1,m_2\}$, and the resonant part of the quartic term is $\frac\lambda2(2\mathcal M^2-\sum|w_n|^4)$. $\square$

### 1.3 Scaling

Let $\|u(0)\|_1\le\varepsilon$ with $\varepsilon$ small. $\mathcal M$ and $H$ are conserved and $|H-\Lambda|\le C\|u\|_1^4$ near $0$. So $\|u(t)\|_1^2\le\varepsilon^2+C(\varepsilon^4+\|u(t)\|_1^4)$ as long as $\|u(t)\|_1$ is small, and by continuity $\|u(t)\|_1\le2\varepsilon$ for all $t$; in particular solutions are global.

Fix $N\ge0$ and apply Lemma 1.1 with $n_0=N+3$. Write $u=\Phi(\varepsilon v)$, $\eta=\varepsilon^2$, $J_n=|v_n|^2$. Then $\|v(t)\|_1\le3$ for all $t$, and $v$ satisfies the Hamiltonian equations with
$$\varepsilon^{-2}(H\circ\Phi)(\varepsilon v)=\Lambda(v)+\eta\,h(v)+\eta^{N+3}R_\varepsilon(v),\qquad h=h_0+\sum_{j=1}^{N+1}\eta^jh_j,\quad h_0=\lambda\mathcal M^2-\frac\lambda2\sum_nJ_n^2, \tag{1.5}$$
$h_j=Z_{2j+4}\in\mathcal P_{j+2}$ resonant, and $|R_\varepsilon|+\|X_{R_\varepsilon}\|_1\le C$ on $\{\|v\|_1\le4\}$. Moreover
$$\sum\langle n\rangle^2\big|\varepsilon^{-2}|u_n|^2-|v_n|^2\big|\le\varepsilon^{-2}\|u-\varepsilon v\|_1\big(\|u\|_1+\|\varepsilon v\|_1\big)\le C\varepsilon^2. \tag{1.6}$$

*Differentiation along solutions.* Let $G$ be a $C^1$ function on an open subset of $H^1$ that is invariant under $v_n\mapsto e^{-in^2\tau}v_n$. Then along solutions
$$\tfrac{d}{dt}G(v(t))=\{G,\ \eta h+\eta^{N+3}R_\varepsilon\}(v(t)), \tag{1.7}$$
because $w_n(t)=e^{in^2t}v_n(t)$ is $C^1$ in $H^1$ and $G(v(t))=G(w(t))$. (For data in $H^3$ everything is classical; the general case follows by density.) The same holds for $G=\Lambda$, which is $C^1$ on $H^1$. Since $h$ is resonant, $\{\Lambda,h\}=0$, and so
$$|\Lambda(v(t))-\Lambda(v(0))|\le C|t|\eta^{N+3}. \tag{1.8}$$
From (1.8) and the conservation of (1.5) we get $|h(v(t))-h(v(0))|\le C(1+|t|)\eta^{N+2}$. As $\mathcal M$ is conserved exactly and $|h_j|\le C$, this gives with $|J|^2=\sum J_n^2$
$$\big||J(t)|^2-|J(0)|^2\big|\le C\big(\eta+|t|\eta^{N+2}\big). \tag{1.9}$$
This is the only place where convexity enters: $h_0$ is, up to a function of the conserved mass, a definite quadratic form in the actions.

---

## 2. Proof of Theorem 1

Let $K=6N$ and $A=\sqrt5K$. The set $\mathcal R_K$ is infinite, but only the restrictions of its elements to $[-L,L]$ will matter.

### 2.1 A geometric lemma

**Lemma 2.1.** *Let $J\in\ell^2(\mathbb Z)$ be real, $L\ge1$ and $r_0>0$ with $r_0^2\ge\sum_{|n|>L}J_n^2$. There are $J^*\in\mathbb R^{\mathbb Z}$ supported in $[-L,L]$ and $r\in[r_0,A^{2L+1}r_0]$ such that $|J-J^*|\le r$, $|J^*|\le|J|$, and for every $k\in\mathcal R_K$*
$$\text{either}\quad k\cdot J^*=0\quad\text{or}\quad|k\cdot J^*|>2Kr .$$

*Proof.* We construct $J^{(i)}$ supported in $[-L,L]$, numbers $r_i$ and subspaces $S_i\subset\mathbb R^{[-L,L]}$ with $\dim S_i=i$, $J^{(i)}\perp S_i$ and $|J-J^{(i)}|\le r_i$. Start with $J^{(0)}=J1_{[-L,L]}$, $S_0=0$ and $r_0$. Given step $i$, stop if the alternative holds for $(J^{(i)},r_i)$. Otherwise there is $k\in\mathcal R_K$ with $0<|k\cdot J^{(i)}|\le2Kr_i$. Let $k'$ be the restriction of $k$ to $[-L,L]$, so $k'\cdot J^{(i)}=k\cdot J^{(i)}\ne0$; hence $k'\notin S_i$, as $J^{(i)}\perp S_i$. Let $k''\neq0$ be the component of $k'$ orthogonal to $S_i$, $d_{i+1}=|k''|\le|k|_1\le K$, and
$$S_{i+1}=S_i\oplus\mathbb Rk'',\qquad J^{(i+1)}=J^{(i)}-\frac{k''\cdot J^{(i)}}{|k''|^2}k'' .$$
Then $J^{(i+1)}\perp S_{i+1}$, and $k''\cdot J^{(i)}=k'\cdot J^{(i)}$ gives $|J^{(i+1)}-J^{(i)}|\le2Kr_i/d_{i+1}$. The vectors $J-J^{(0)}$, $J^{(1)}-J^{(0)}$, $J^{(2)}-J^{(1)},\dots$ are pairwise orthogonal. So we may take $r_{i+1}^2=r_i^2(1+4K^2/d_{i+1}^2)\le5K^2r_i^2/d_{i+1}^2$. Consequently $r_i\le(\sqrt5K)^ir_0/(d_1\cdots d_i)$. The product $d_1\cdots d_i$ is the square root of the Gram determinant of $i$ linearly independent integer vectors, so it is $\ge1$. The construction stops after at most $2L+1$ steps. $\square$

### 2.2 The rational class

Fix $v(0)$, and put $J(0)=(|v_n(0)|^2)$. By (1.6), $(\sum_{|n|>L}J_n(0)^2)^{1/2}\le\kappa_L+C\varepsilon^2\le2r_0$. Apply Lemma 2.1 to $J(0)$ with $2r_0$; we obtain $J^*$ and $r$ with $2r_0\le r\le2A^{2L+1}r_0$. We assume $r\le1$; this is the condition $A^{2L+1}r_0\le c$. Let
$$\mathcal U=\big\{v\in H^1:\ \|v\|_1<4,\ |J(v)-J^*|<\tfrac32r\big\},\qquad \mathcal R^*=\{k\in\mathcal R_K:k\cdot J^*\ne0\}.$$
For $v\in\mathcal U$ and $k\in\mathcal R^*$ we have
$$|k\cdot J(v)|\ \ge\ 2Kr-K\cdot\tfrac32r=\tfrac12Kr. \tag{2.1}$$

For $d\ge1$, $q\ge0$ let $\mathcal F(d,q)$ be the space of finite sums of functions on $\mathcal U$ of the form
$$G(v)=\sum_{(n,m)}c(n,m)\,\frac{v_{n_1}\cdots v_{n_d}\bar v_{m_1}\cdots\bar v_{m_d}}{\prod_{i=1}^{q}k^{(i)}(n,m)\cdot J(v)},\qquad \sup|c|<\infty,\quad k^{(i)}(n,m)\in\mathcal R^*,$$
where the sum is over $(n,m)\in\mathbb Z^d\times\mathbb Z^d$ with $\sum n_i=\sum m_i$ and $\sum n_i^2=\sum m_i^2$. All constructions below use a number of operations which depends on $N$ only, and "bounded" refers to bounds of the coefficients by constants $C$.

* (2.2) For $G\in\mathcal F(d,q)$ with bounded coefficients: $|G|\le Cr^{-q}$ and $\|X_G\|_1\le Cr^{-q}$ if $q=0$, $\|X_G\|_1\le Cr^{-q-1}$ if $q\ge1$. The derivative of the monomials is estimated by (1.1). The derivative of a denominator gives $-k^{(i)}_l v_l/(k^{(i)}\cdot J)$ times the corresponding term, and $\big(\sum_l\langle l\rangle^2|k_l^{(i)}v_l|^2\big)^{1/2}\le K\|v\|_1$, so that the sum over $(n,m)$ converges in $H^1$.
* (2.3) $\{\mathcal F(d,q),\mathcal F(d',q')\}\subset\mathcal F(d+d'-1,q+q')+\mathcal F(d+d',q+q'+1)$; the second term is absent if $q=q'=0$. Indeed, if both derivatives fall on monomials we argue as in (1.2): the contracted index is determined by momentum, so the denominators are functions of the new multi-index, and the resonance relation is preserved. If one derivative falls on a denominator $k\cdot J$ of $G$ and the other one on a monomial of $G'$, we get the product of the two terms, divided by $k\cdot J$, times $\pm\sum_lk_l(\#\{i:n'_i=l\}-\#\{i:m'_i=l\})$, which is bounded by $2Kd'$. The terms where both derivatives fall on denominators cancel, since functions of $J$ commute.

All elements of $\mathcal F(d,q)$ are invariant under the flow of $\Lambda$. By (1.4), if $f$ has harmonic $\kappa$,
$$\{f,h_0\}=-i\lambda(\kappa\cdot J)f\quad(\kappa\in\mathcal R),\qquad \{f,Q\}=i(\kappa\cdot J^*)f,\qquad Q:=J^*\cdot J(v)=\sum_nJ^*_nJ_n. \tag{2.4}$$

For $j\ge1$ let $\mathfrak F_j$ be the sum of the $\mathcal F(d,q)$ with $d\le3j$, $q\le2(j-1)$, and $\mathfrak X_j$ the sum of those with $d\le3j$, $q\le2j-1$. From (2.3):
$$\{\mathfrak X_i,\mathfrak F_j\}\subset\mathfrak F_{i+j},\qquad\{\mathfrak X_i,\mathfrak X_j\}\subset\mathfrak X_{i+j}, \tag{2.5}$$
because $(2i-1)+2(j-1)+1=2(i+j-1)$ and $(2i-1)+(2j-1)+1=2(i+j)-1$. Also $h_j\in\mathcal F(j+2,0)\subset\mathfrak F_j$ for $j\ge1$.

### 2.3 An approximate integral

**Lemma 2.2.** *There are $Q_j\in\mathfrak X_j$, $1\le j\le N$, with bounded coefficients, such that $\widetilde Q=Q+\sum_{j=1}^N\eta^jQ_j$ satisfies on $\mathcal U$, if $\eta\le r^2$,*
$$|\widetilde Q-Q|\le C\eta/r,\qquad |\{\widetilde Q,h\}|\le C\eta^{N+1}r^{-2N},\qquad |\{\widetilde Q,R_\varepsilon\}|\le C .$$

*Proof.* We work with formal power series in $\eta$. Let $\mathrm{ad}_\chi G=\{G,\chi\}$. We construct $\chi_j\in\mathfrak X_j$, $j=1,\dots,N$, such that
$$e^{\eta^N\mathrm{ad}_{\chi_N}}\cdots e^{\eta\,\mathrm{ad}_{\chi_1}}h=h_0+\sum_{j=1}^N\eta^jY_j+O(\eta^{N+1}),\qquad Y_j\in\mathfrak F_j,\quad \{Y_j,Q\}=0. \tag{2.6}$$
Suppose this is achieved up to order $j-1$, and let $G_j\in\mathfrak F_j$ be the coefficient of $\eta^j$ at this stage. Its terms have harmonics $\kappa\in\mathcal R$ with $|\kappa|_1\le2\cdot3j\le K$. Let $Y_j$ consist of the terms with $\kappa\cdot J^*=0$; then $\{Y_j,Q\}=0$ by (2.4). For the others $\kappa\in\mathcal R^*$, and we put $\chi_j=\sum_\kappa\frac{i}{\lambda\,\kappa\cdot J}G_{j,\kappa}\in\mathfrak X_j$. By (2.4) $\{h_0,\chi_j\}=i\lambda\sum(\kappa\cdot J)\chi_{j,\kappa}=Y_j-G_j$. By (2.5) all new terms of order $\eta^i$, $i>j$, are in $\mathfrak F_i$: for the brackets of $\chi_j$ with $h_0$ note that $\{h_0,\chi_j\}=Y_j-G_j\in\mathfrak F_j$. This proves (2.6).

Let $T$ be the product of exponentials in (2.6), an automorphism of the Poisson algebra of formal power series. Since $\{Q,h_0\}=0$, we have $\{Q,Th\}=O(\eta^{N+1})$, hence $\{T^{-1}Q,h\}=O(\eta^{N+1})$ formally. Here $T^{-1}Q=Q+\sum_{j\ge1}\eta^jQ_j$ with $Q_j\in\mathfrak X_j$: by (2.4) $\{Q,\chi_j\}$ is obtained from $\chi_j$ by multiplying the coefficients with $-i\kappa\cdot J^*$, which is bounded, and then we use (2.5). Let $\widetilde Q$ be the truncation at order $N$. In $\{\widetilde Q,h\}$ the coefficients of $\eta^i$ with $i\le N$ are the same as in $\{T^{-1}Q,h\}$, so they vanish. The remaining terms are $\eta^{i}\{Q_j,h_{i-j}\}$ with $N+1\le i\le2N+1$, $0\le j\le N$ (with $Q_0=Q$) and $i-j\ge1$. They are in $\mathfrak F_i$ for $j\ge1$, bounded by $C\eta^ir^{-2(i-1)}\le C\eta^{N+1}r^{-2N}$; for $j=0$ they are bounded by $C\eta^{N+1}$. Next $|\eta^jQ_j|\le C\eta^jr^{-(2j-1)}\le C\eta/r$. Finally $\|X_{\eta^jQ_j}\|_1\le C\eta^jr^{-2j}\le C$, which gives the last claim. $\square$

### 2.4 Confinement

Let $T_*$ be the largest time such that $v(t)\in\mathcal U$ for $|t|<T_*$. For these times (1.7) and Lemma 2.2 give
$$|Q(t)-Q(0)|\le2C\frac\eta r+C|t|\big(\eta\cdot\eta^{N+1}r^{-2N}+\eta^{N+3}\big)\le C'\Big(\frac\eta r+|t|\eta^{N+2}r^{-2N}\Big).$$
With (1.9) we obtain
$$|J(t)-J^*|^2=|J(t)|^2-2Q(t)+|J^*|^2\le|J(0)-J^*|^2+C''\Big(\eta+\frac\eta r+|t|\eta^{N+2}r^{-2N}\Big). \tag{2.7}$$
Here $|J(0)-J^*|^2\le r^2$. Since $r\ge2r_0\ge2C\varepsilon^{2/3}=2C\eta^{1/3}$ with a large constant $C$, we have $\eta\le r^2$ and $C''(\eta+\eta/r)\le\frac14r^2$. If $|t|\le c\,r_0^{2N+2}\eta^{-N-2}$ with $c$ small, then also $C''|t|\eta^{N+2}r^{-2N}\le\frac14r^2$. So $|J(t)-J^*|^2\le\frac32r^2<\frac94r^2$, and by continuity $T_*\ge c\,r_0^{2N+2}\eta^{-N-2}=c\,r_0^{2N+2}\varepsilon^{-2N-4}$.

### 2.5 The weighted sum

For these times $|J(t)-J(0)|\le\frac52r$, hence $\sum_{|n|\le L}\langle n\rangle^2|J_n(t)-J_n(0)|\le CL^{5/2}r$. By (1.8), $|\Lambda(v(t))-\Lambda(v(0))|\le C|t|\eta^{N+3}\le C\eta$, and $\mathcal M(v)$ is conserved. Hence
$$\sum_{|n|>L}\langle n\rangle^2J_n(t)\le\sum_{|n|>L}\langle n\rangle^2J_n(0)+C\eta+CL^{5/2}r,$$
and the sum over all $n$ of $\langle n\rangle^2|J_n(t)-J_n(0)|$ is at most $2\sum_{|n|>L}\langle n\rangle^2J_n(0)+C\eta+CL^{5/2}r$. With (1.6) at the times $0$ and $t$, and $r\le2A^{2L+1}r_0$, we get (0.4). Theorem 1 is proved. $\square$

### 2.6 Corollaries

*Corollary 1.1.* We may assume $M>4$. (Replace $\varepsilon$ by a multiple of $\varepsilon$, so that $\|u(0)\|_1\le\varepsilon$.) Let $\vartheta\in(0,\frac23)$ and $L=\lceil\vartheta\log(1/\varepsilon)/(2a)\rceil$. Then $\kappa_L\le Ce^{-2aL}\le C\varepsilon^\vartheta$ and $\tau_L\le CL^2e^{-2aL}\le C\varepsilon^{\vartheta}\log^2(1/\varepsilon)$. We apply Theorem 1 with $r_0$ replaced by the larger number $C\varepsilon^\vartheta$; the proof allows this, since only the lower bounds $r_0\ge\kappa_L$, $r_0\ge C\varepsilon^{2/3}$ were used. Now $A^{2L+1}r_0\le C\varepsilon^{\vartheta(1-\log A/a)}$, a positive power of $\varepsilon$ because $a>\log A$. The time is $c\,\varepsilon^{-(2N+4)+(2N+2)\vartheta}\ge\varepsilon^{-M}$ if $\vartheta$ is small and $\varepsilon\le\varepsilon_0$. $\square$

*Corollary 1.2.* Given $M$, take $N$ with $M<2N+4$, then $a>\log(6\sqrt5N)$, and apply Corollary 1.1. $\square$

*Corollary 1.3.* For odd $u$ also $w=\Phi^{-1}(u)$ is odd, since for even $F$ all generating functions $\chi_j$ are even. Then $J_{-n}=J_n$, $J_0=0$, and $k\cdot J=\sum_{n\ge1}k^s_nJ_n$ with the integer vector $k^s_n=k_n+k_{-n}$, $|k^s|\le|k|_1\le K$. We use Lemma 2.1 in $\ell^2(\{1,2,\dots\})$ with the vectors $k^s$ instead of $k$; there are at most $L$ steps, and $r\le A^Lr_0$. The symmetric extension of $J^*$ to $\mathbb Z$ is then used in $Q$; as $|J|^2_{\ell^2(\mathbb Z)}=2|J|^2_{\ell^2(\mathbb N)}$, the rest of the proof is unchanged. The condition becomes $\vartheta(1-\frac{\log A}{2a})>0$. $\square$

---

## 3. Proof of Theorem 2

We use the setting of 1.3 with $N=0$, so $h=h_0+\eta h_1$, $h_1=Z_6\in\mathcal P_3$, and the remainder in (1.5) is $\eta^3R_\varepsilon$. For a sequence $x=(x_n)$ let $|x|_{(s)}=\sum\langle n\rangle^s|x_n|$.

Suppose that the first claim is false. Then there are $\delta>0$, $\varepsilon_j\to0$, solutions $u^j$ with $\|u^j(0)\|_1\le\varepsilon_j$ and times $|t_j|\le S\varepsilon_j^{-4}$ with $|I(u^j(t_j))-I(u^j(0))|_{(s)}\ge\delta\varepsilon_j^2$. Let $v^j$ be the corresponding solutions of (1.5) with $\eta_j=\varepsilon_j^2$, and put
$$x^j(\sigma)=J(v^j(t)),\qquad \sigma=\eta_j^2t\in[-S,S].$$

**Step 1 (compactness).** Decompose $h_1=\sum_\kappa h_1^\kappa$ into harmonics $\kappa\in\mathcal R$, $|\kappa|_1\le6$. For $\|v\|_1\le3$
$$\sum_\kappa\Big(\sum_n\langle n\rangle|\kappa_n|\Big)|h_1^\kappa(v)|\le C, \tag{3.1}$$
because the left side is bounded by $C\sum_{(n,m)}\langle n_1\rangle|v_{n_1}v_{n_2}v_{n_3}v_{m_1}v_{m_2}v_{m_3}|$ (sum over $n_1+n_2+n_3=m_1+m_2+m_3$) $\le C\|\langle\cdot\rangle v\|_{\ell^2}\,\|v\|_{\ell^2}\|v\|_{\ell^1}^4$. As $\{J_n,h_0\}=0$ and $\{J_n,h_1^\kappa\}=-i\kappa_nh_1^\kappa$, (1.7) gives
$$\frac{dx^j}{d\sigma}=\sum_\kappa g^j_\kappa(\sigma)\,\kappa+\eta_j\{J,R_{\varepsilon_j}\},\qquad g_\kappa^j=-ih_1^\kappa(v^j). \tag{3.2}$$
The last term is $O(\eta_j)$ in $|\cdot|_{(1)}$. By (3.1) the functions $x^j:[-S,S]\to\ell^1$ are Lipschitz with a common constant in the norm $|\cdot|_{(1)}$, and $|x^j(\sigma)|_{(2)}\le9$. The set $\{|x|_{(2)}\le9\}$ is relatively compact for the norm $|\cdot|_{(s)}$, $s<2$. By interpolation between $|\cdot|_{(1)}$ and $|\cdot|_{(2)}$ the $x^j$ are equicontinuous in $|\cdot|_{(s)}$. By Arzelà–Ascoli a subsequence converges uniformly on $[-S,S]$ in $|\cdot|_{(s)}$ to a function $x$, which is Lipschitz with respect to $|\cdot|_{(1)}$. In particular it is differentiable a.e. with values in $\ell^1$ (each component is Lipschitz, and (3.3) below gives the derivative).

**Step 2 (limit equation).** Only countably many $\kappa$ occur, and $|g_\kappa^j|\le C$. Passing to a subsequence, $g^j_\kappa\rightharpoonup\xi_\kappa$ weakly-$*$ in $L^\infty(-S,S)$ for every $\kappa$. The tails are uniformly small: by (3.1) the sum over the $\kappa$ whose support is not contained in $[-B,B]$ of $|\kappa|_1|g_\kappa^j|$ is at most $C/B$, and only finitely many $\kappa$ remain for given $B$. So we can pass to the limit in the integrated form of (3.2):
$$x(\sigma_2)-x(\sigma_1)=\int_{\sigma_1}^{\sigma_2}\sum_\kappa\xi_\kappa(\sigma)\kappa\,d\sigma,\qquad\text{i.e. } x'(\sigma)=\sum_\kappa\xi_\kappa(\sigma)\,\kappa\ \text{ for a.e. }\sigma, \tag{3.3}$$
with $\sum_\kappa|\kappa|_1|\xi_\kappa(\sigma)|\le C$ for a.e. $\sigma$.

**Step 3 (non-resonant harmonics average out).** By (1.7) and (1.4) along $v^j$
$$\frac{d}{d\sigma}h_1^\kappa=\eta_j^{-2}\{h_1^\kappa,\eta_jh_0+\eta_j^2h_1+\eta_j^3R_{\varepsilon_j}\}=-\frac{i\lambda}{\eta_j}(\kappa\cdot x^j)\,h_1^\kappa+O(1).$$
Multiply by $\eta_j\phi$, $\phi\in C_c^1(-S,S)$, and integrate: $\int\phi\,(\kappa\cdot x^j)\,h_1^\kappa(v^j)\,d\sigma=O(\eta_j)$. As $\kappa\cdot x^j\to\kappa\cdot x$ uniformly, $\int\phi\,(\kappa\cdot x)\,\xi_\kappa\,d\sigma=0$ for all $\phi$. Hence
$$\xi_\kappa(\sigma)=0\quad\text{for a.e. }\sigma\text{ with }\kappa\cdot x(\sigma)\ne0. \tag{3.4}$$

**Step 4 (convexity).** The function $\kappa\cdot x(\sigma)$ is Lipschitz, so its derivative $\kappa\cdot x'(\sigma)$ vanishes for almost every $\sigma$ in the set $\{\kappa\cdot x=0\}$. The set of $\kappa$ is countable. So for almost every $\sigma$ we have, for all $\kappa$ simultaneously: $\xi_\kappa(\sigma)=0$ or $\kappa\cdot x'(\sigma)=0$. Therefore, by (3.3),
$$|x'(\sigma)|_{\ell^2}^2=\sum_\kappa\xi_\kappa(\sigma)\ \kappa\cdot x'(\sigma)=0\qquad\text{for a.e. }\sigma,$$
and $x$ is constant. Then $|x^j(\sigma_j)-x^j(0)|_{(s)}\to0$ for $\sigma_j=\eta_j^2t_j$, and with (1.6) we get a contradiction. This proves the first claim.

For the second claim let $\omega(S,\varepsilon)$ be the left side of the first claim. For every integer $p$ there is $\varepsilon_p$, decreasing in $p$ and tending to $0$, with $\omega(p,\varepsilon)\le1/p$ for $\varepsilon\le\varepsilon_p$; put $S(\varepsilon)=p$ for $\varepsilon_{p+1}<\varepsilon\le\varepsilon_p$. $\square$

*Remark.* For data $u(0)=\varepsilon v_0$ with $v_0$ in a fixed compact subset of $H^1$ one can take $s=2$. The low modes are controlled by the theorem, and the sum over $|n|>B$ is controlled by the conservation of $\mathcal M$ and (1.8) as in 2.5.

---

## 4. Proof of Theorem 3

**Idea.** On suitable invariant subspaces the system with Hamiltonian $\Lambda+Z_4+P$ is, in a slow time and with rescaled actions, a Hamiltonian system $\frac12|J|^2-\mathsf W$ with $\sim m$ degrees of freedom, where $m\sim\log(1/\varepsilon)$. Its potential $\mathsf W\ge0$ consists of a pendulum with separatrix splitting produced by a very small coupling, and of many "locks" $\sin^2(k_i\cdot\vartheta)$ which confine all but two of the remaining directions. The point of the construction is that the two free directions $U$ are spread over the whole chain of modes with *geometrically decreasing amplitudes*, in the same way as the size of analytic data. In these two directions the actions can move along a circle of fixed size, starting from low modes, while the coupling acts only on the *last* modes of the chain, where the phases move slowly: the relevant frequency is $\kappa=B^{-m}$, a power of $\varepsilon$, whereas the frequency of the pendulum is $\sqrt\mu\gg\kappa$. So the splitting is a power of $\varepsilon$ and not exponentially small, and an Arnold diffusion orbit along the circle can be found by a variational method in a time which is a power of $1/\varepsilon$.

### 4.1 The perturbation

*Modes.* Fix $B\ge2$ and $m\ge4$. The *chain* consists of the frequencies $2n+2$, $0\le n\le5m+4$; we write $n=5j+c$ with $0\le j\le m$, $0\le c\le4$. The *pendulum frequencies* are $1,3,5,7$. For a polynomial $p(x)=\sum p_nx^n$ of degree $\le5m+4$ let $[p]$ be the vector with the entry $p_n$ at the chain frequency $2n+2$. Define
$$\begin{aligned}&k_P=(-1,3,-3,1)\ \text{ at the frequencies }1,3,5,7;\\ &k_i=[x^i(x-1)^3(Bx^5-1)],\quad 0\le i\le5m-4\quad\text{(locks)};\\ &Y_a=[x^{5m+a-1}(x-1)^3],\quad a=1,2\quad\text{(couplings, in the last block }j=m).\end{aligned}\tag{4.1}$$
All these vectors are in $\mathcal R$: a polynomial divisible by $(x-1)^3$ satisfies $\sum p_nn^r=0$ for $r=0,1,2$, and the frequencies are affine functions of $n$. We have $|k_P|_1=|Y_a|_1=8$, $|k_P|^2=20$, $|k_i|_1=8(B+1)$.

For $k\in\mathcal R$ put $z_k(w)=\prod_{k_\nu>0}\bar w_\nu^{k_\nu}\prod_{k_\nu<0}w_\nu^{-k_\nu}$; so $z_k=\prod I_\nu^{|k_\nu|/2}e^{ik\cdot\theta}$. Let
$$\mathcal W_{B,m}=(\operatorname{Im}z_{k_P})^2\Big(1+b_{B,m}\sum_{a=1,2}\operatorname{Re}(z_{Y_a}^2)\Big)+\sum_{i=0}^{5m-4}(\operatorname{Im}z_{k_i})^2,\qquad b_{B,m}=B^{-\beta m},\ \beta=\beta_1B, \tag{4.2}$$
where $\beta_1$ is an absolute integer constant which is fixed in 4.4, and
$$P(w)=\lambda\sum_{B\ge2}\ \sum_{m=2^i,\,i\ge B}|w_{s(B,m)}|^2\,\mathcal W_{B,m}(w),\qquad s(B,m)=m+2B+1. \tag{4.3}$$

The *switch frequencies* $s(B,m)$ are odd, $\ge9$, and pairwise distinct: if $2^i+2B=2^{i'}+2B'$ with $i<i'$, then $2B\ge2^{i'}-2^i+4\ge2^i+4>2i$, contradicting $B\le i$. So a monomial of $P$ determines $(B,m)$ and the term of (4.2) from which it comes. Hence all coefficients of $P$ are bounded by $|\lambda|$. $P$ is real, contains only resonant monomials with zero momentum, and starts with degree $18$. So $P$ is analytic on a ball of $H^1$ with $X_P$ analytic from this ball to $H^1$.

*Definition of $F$.* Let $\Phi$ be the map of Lemma 1.1 for $H_\lambda$ with $n_0=2$: it is the time one map of one $\chi\in\mathcal P_2$, and $H_\lambda\circ\Phi=\Lambda+Z_4+R_6$. Put
$$H:=(\Lambda+Z_4+P)\circ\Phi^{-1}=H_\lambda+F,\qquad F=(P-R_6)\circ\Phi^{-1}. \tag{4.4}$$
$F\in\mathcal P(C_0)$ for some $C_0=C_0(\lambda)$. Indeed, if $G_{2j}\in\mathcal P_j$, the part of degree $2(j+k)$ of $G_{2j}\circ\Phi^{\pm1}$ is $\frac{(\pm1)^k}{k!}\mathrm{ad}_\chi^kG_{2j}$, and by (1.2) its coefficients are at most $\frac1{k!}\prod_{i=0}^{k-1}4(j+i)|\chi|\cdot|G_{2j}|\le2^j(8|\chi|)^k|G_{2j}|$. Applied to $R_6$ (that is, to the quartic part of $H_\lambda$ and to $\{\Lambda,\chi\}$) and then to $P-R_6$ this gives coefficients bounded by $C_0^l$ in degree $2l$.

If $w(t)$ is a solution of the system with Hamiltonian $\Lambda+Z_4+P$, small in $H^1$, then $u=\Phi(w)$ is a solution for $H_\lambda+F$.

### 4.2 The slow system

Let $a>0$ be given. **From now on $B$ is fixed**,
$$B=\max(2,\lfloor e^{20a}\rfloor+1),\qquad a'=\tfrac1{20}\log B>a, \tag{4.5}$$
$m=2^i$, $i\ge B$, is a large parameter and $\kappa=B^{-m}$. "$m\ge m_0$" means: $m$ is sufficiently large depending on $B$ (and $\lambda$). $C,c>0$ are absolute constants, and $D$ denotes positive numbers bounded by an absolute constant times $B$; $C,c,D$ may change from line to line.

Let $s=s(B,m)$ and $\mathcal A=\{1,3,5,7\}\cup\{2,4,\dots,10m+10\}\cup\{s\}$. The space $\{w_\nu=0\ \forall\nu\notin\mathcal A\}$ is invariant: the other switch frequencies are not in $\mathcal A$, so all terms of (4.3) with $(B',m')\ne(B,m)$ vanish there to second order. On this space $P=\lambda|w_s|^2\mathcal W_{B,m}(w)$, and $I_s$ is constant. We introduce
$$I_\nu=\varepsilon^2J_\nu,\qquad\sigma=-\lambda\varepsilon^2t,\qquad\vartheta_\nu=\theta_\nu+\frac{\nu^2+2\lambda\mathcal M}{\lambda\varepsilon^2}\,\sigma,\qquad\mathsf W=\frac{P}{\lambda\varepsilon^4}.$$
Since $\partial_{I_\nu}(\Lambda+Z_4)=\nu^2+2\lambda\mathcal M-\lambda I_\nu$, the equations $\dot\theta=\partial_I(\cdot)$, $\dot I=-\partial_\theta(\cdot)$ become
$$\frac{d\vartheta}{d\sigma}=\frac{\partial\mathsf H}{\partial J},\quad\frac{dJ}{d\sigma}=-\frac{\partial\mathsf H}{\partial\vartheta},\qquad\mathsf H=\tfrac12|J|^2-\mathsf W(J,\vartheta), \tag{4.6}$$
where we used $k\cdot\vartheta=k\cdot\theta$ for $k\in\mathcal R$. With $g:=J_s$ (constant) and $m_k(J)=\prod_\nu J_\nu^{|k_\nu|}$,
$$\mathsf W=g\,\varepsilon^{14}m_{k_P}(J)\sin^2(k_P\cdot\vartheta)\Big[1+b\,\varepsilon^{16}\sum_{a}m_{Y_a}(J)\cos(2Y_a\cdot\vartheta)\Big]+g\,\varepsilon^{16B+14}\sum_im_{k_i}(J)\sin^2(k_i\cdot\vartheta), \tag{4.7}$$
$b=b_{B,m}$. For both signs of $\lambda$ we have $\mathsf W\ge0$ in the relevant region. (For $\lambda>0$ the slow time runs backwards; this will not matter.) From now on $J,\vartheta$ denote the components with frequencies in $\mathcal A\setminus\{s\}$, and $g$ is a parameter.

### 4.3 Linear algebra of the chain

For $y\in\mathbb R^5$ let $E_y$ be the chain vector $E_y(5j+c)=B^{-j}y_c$. Let $\mathcal Q$ be the space of chain vectors $(q(n))_n$, $q$ a polynomial of degree $\le2$. Put
$$y^{(1)}=(-1,3,-3,1,0),\quad y^{(2)}=(0,-1,3,-3,1),\quad V=\operatorname{span}\{k_i\},\quad U=\{E_y:\ y\in\operatorname{span}(y^{(1)},y^{(2)})\}.$$
Note that $\operatorname{span}(y^{(1)},y^{(2)})$ is the orthogonal complement of $\mathcal T=\operatorname{span}\{(1)_c,(c)_c,(c^2)_c\}$ in $\mathbb R^5$.

**Lemma 4.1.** *(a) The $k_i$ are linearly independent, $V\perp U$, and $V\oplus U$ is the orthogonal complement of $\mathcal Q\oplus\{E_y:y\in\mathcal T\}$ in the chain space $\mathbb R^{5m+5}$. In particular $Y_1,Y_2\in V\oplus U$ and $E_{(1,1,1,1,1)}\perp V\oplus U$.*
*(b) $\kappa^{46}|Q|^2\le\sum_i(k_i\cdot Q)^2\le64(B+1)^2|Q|^2$ for $Q\in V$.*
*(c) For $X=E_y\in U$: $|X|=\sigma_m|y|$ with $1\le\sigma_m^2=\sum_{j=0}^mB^{-2j}\le\frac43$, and $Y_a\cdot X=\kappa\,y^{(a)}\cdot y$. The map $X\mapsto(Y_1\cdot X,Y_2\cdot X)$ from $U$ to $\mathbb R^2$ is bijective, and its inverse has norm $\le C/\kappa$.*

*Proof.* (a) With the shift $(\mathsf Sx)_n=x_{n+1}$ we have $[x^ip(x)]\cdot x=(p(\mathsf S)x)_i$. So $x\perp V$ iff $(\mathsf S-1)^3(B\mathsf S^5-1)x=0$, a linear recurrence of order $8$ on $5m+5$ indices, whose solution space has dimension $8$. It contains $\mathcal Q$ and all $E_y$, $y\in\mathbb R^5$, because $B\mathsf S^5E_y=E_y$; since $1$ is not a root of $Bx^5-1$, the sum of these spaces is direct and has dimension $3+5$. So $V^\perp=\mathcal Q\oplus\{E_y\}$, $\dim V=5m-3$, and the $5m-3$ vectors $k_i$ are independent. In particular $U\subset V^\perp$. For $y\perp\mathcal T$ we have $E_y\cdot E_{y'}=\sigma_m^2y\cdot y'=0$ for $y'\in\mathcal T$, and $E_y\cdot(q(n))=\sum_jB^{-j}\sum_cy_cq(5j+c)=0$ for quadratic $q$. So $V\oplus U$ is orthogonal to $\mathcal Q\oplus E_{\mathcal T}$, and the dimensions add up: $(5m-3)+2+6=5m+5$. Finally $Y_a\perp\mathcal Q$, and $Y_a\cdot E_{y'}=\kappa\,y^{(a)}\cdot y'=0$ for $y'\in\mathcal T$.

(b) The Gram matrix $\Gamma=(k_i\cdot k_{i'})$ is an integer positive definite matrix, so $\det\Gamma\ge1$. The matrix with rows $k_i$ has row and column sums of absolute values $\le8(B+1)$, so the eigenvalues of $\Gamma$ are $\le64(B+1)^2$. The smallest eigenvalue is therefore at least $(8(B+1))^{-2(5m-4)}\ge(8(B+1))^{-10m}\ge\kappa^{46}$, since $\log(8(B+1))/\log B\le4.6$ for $B\ge2$. For $Q=\sum c_ik_i$ we have $\sum(k_i\cdot Q)^2=|\Gamma c|^2$ and $|Q|^2=c\cdot\Gamma c$.

(c) The first claims are immediate. The Gram matrix of $y^{(1)},y^{(2)}$ is $\begin{pmatrix}20&-15\\-15&20\end{pmatrix}$ with eigenvalues $5,35$; so $\sum_a(y^{(a)}\cdot y)^2\ge5|y|^2$ on $\operatorname{span}(y^{(1)},y^{(2)})$. $\square$

### 4.4 Parameters

* $R=\frac1{16}$, $\mathsf E=\frac12R^2$; $g=B^{-s/10}=\kappa^{1/10}B^{-(2B+1)/10}$.
* Given a small $\varepsilon$ we choose $m=2^i$ with $m\,\frac{\log B}{80}\le\log\frac1\varepsilon\le m\,\frac{\log B}{40}$, i.e. $\kappa^{1/40}\le\varepsilon\le\kappa^{1/80}$. This is possible because the quotient of the two bounds for $m$ is $2$; and $m\to\infty$ as $\varepsilon\to0$.
* $\mu=g\varepsilon^{14}$; so $\kappa^{1/2}\le\mu\le\kappa^{1/4}$ for $m\ge m_0$.
* $\epsilon_0=b\,\varepsilon^{16}\kappa^8$ with $b=\kappa^\beta$; so $\kappa^{\beta+9}\le\epsilon_0\le\kappa^{\beta+8}$.
* $r_1=\pi/(16(B+1))$, and $c_*=\kappa^{D_*}$, where $D_*\ge3$ is an absolute integer times $B$, fixed in (4.11).
* $\beta=\beta_1B$, where the absolute integer $\beta_1$ is so large that $\beta\ge2D_*+20$; $\rho_Q^2=24\,\epsilon_0\sqrt\mu/c_*$. Then for $m\ge m_0$
$$\epsilon_0\le\kappa^{20},\qquad \rho_Q^2\le\kappa^{20}c_*,\qquad\epsilon_0\sqrt\mu\le\rho_Q^2. \tag{4.8}$$
* $\ell=\kappa^{-M_1}$ with $M_1=D$, and $N_0=\lceil(c_6\kappa\epsilon_0\sqrt\mu)^{-1}\rceil$, $\delta_e=\pi/N_0$; the absolute constant $c_6$ and the number $M_1$ are fixed in 4.10.

### 4.5 Reduction and truncation

Let $J^0$ be equal to $1$ at the pendulum frequencies and to $E_{(1,1,1,1,1)}$ on the chain, i.e. $J^0=B^{-j}\in[\kappa,1]$ at the index $5j+c$. Let $\mathbb H=V\oplus U\oplus\mathbb Rk_P$. By Lemma 4.1 $J^0\perp\mathbb H$. In (4.7) $\vartheta$ enters only through $k\cdot\vartheta$ with $k\in\mathbb H$; so $dJ/d\sigma\in\mathbb H$, and the affine space $J^0+\mathbb H$ is invariant. Write $J=J^0+p$, $p\in\mathbb H$, and let $x$ be the orthogonal projection of $\vartheta$ to $\mathbb H$. Then $\frac12|J|^2=\frac12|J^0|^2+\frac12|p|^2$ and
$$\frac{dx}{d\sigma}=\partial_p\mathsf H,\qquad\frac{dp}{d\sigma}=-\partial_x\mathsf H,\qquad\mathsf H(p,x)=\tfrac12|p|^2-\mathsf W(J^0+p,x)\quad\text{on }\mathbb H\times\mathbb H . \tag{4.9}$$
We use the coordinates
$$x=Q+X+\tfrac{q}{20}k_P,\quad p=p_V+p_U+\varpi k_P,\qquad Q,p_V\in V,\ X,p_U\in U,\ q,\varpi\in\mathbb R .$$
So $q=k_P\cdot x$, $p\cdot v=p_V\cdot\dot Q+p_U\cdot\dot X+\varpi\dot q$ for $v=(\dot Q,\dot X,\dot q)$, $|p|^2=|p_V|^2+|p_U|^2+20\varpi^2$, $|v|^2=|\dot Q|^2+|\dot X|^2+\dot q^2/20$. At the pendulum frequencies $J=(1-\varpi,1+3\varpi,1-3\varpi,1+\varpi)$, hence $m_{k_P}(J)=(1-\varpi^2)(1-9\varpi^2)^3$.

*Truncation.* Let $\Upsilon\in C^\infty(\mathbb R,[\frac14,4])$, $\Upsilon(r)=r$ on $[\frac12,2]$, with bounded derivatives. In (4.7) we replace $J_\nu$ by $J^0_\nu\Upsilon(J_\nu/J^0_\nu)$ and keep the names $\mathsf W,\mathsf H$. We shall see in 4.11 that the orbit which we construct stays in the region where the truncation has no effect. We write
$$\mathsf W=\mathsf W_P+\mathsf W_L,\quad \mathsf W_P=\mu\,m_P(\varpi)\Big(1+\epsilon_0\sum_{a}A_a(p)\cos2\psi_a(x)\Big)\sin^2q,\quad \mathsf W_L=\sum_iw_i(p)\sin^2(k_i\cdot Q), \tag{4.10}$$
where $m_P=m_{k_P}(J)$ depends only on $\varpi$, $A_a=\kappa^{-8}m_{Y_a}(J)$ and $w_i=g\varepsilon^{16B+14}m_{k_i}(J)$ depend only on $p_V+p_U$, and $\psi_a=Y_a\cdot(Q+X)$. For $m\ge m_0$ we have the following bounds.

* (W1) $4^{-8}\le m_P,A_a\le4^8$, $|\partial_pA_a|\le C\kappa^{-1}$, $|\partial_p^2A_a|\le C\kappa^{-2}$, $2\cdot4^8\epsilon_0\le\frac12$. So $\frac12 4^{-8}\mu\sin^2q\le\mathsf W_P\le2\cdot4^8\mu\sin^2q$ and $\mathsf W\ge0$.
* (W2) $\sum_i(w_i+|\partial_pw_i|+|\partial_p^2w_i|)\le\kappa^{1/100}\mu$. Indeed on the support of $k_i$ the numbers $J^0_\nu$ differ at most by a factor $B^2$, and each derivative costs at most $C_B/J^0_\nu$; as $|k_i|_1\ge24$, $m_{k_i}$ and its derivatives of order $\le2$ are bounded by a constant $C_B$. So the sum is at most $5m\,C_B\,g\varepsilon^{46}\le5mC_B\kappa^{32/80}\mu$.
* (W3) Consequently $\mathsf W,|\partial_p\mathsf W|,|\partial_p^2\mathsf W|\le C\mu$, and $\frac12\le\partial_p^2\mathsf H(\cdot,x)\le\frac32$ as quadratic forms. Also $\mathsf W_L\le\mu|Q|^2$ by Lemma 4.1(b) and (W2), and $|\partial_x\mathsf W|\le1$.
* (W4) $w_i\ge g\varepsilon^{16B+14}(\kappa/4)^{8(B+1)}\ge\kappa^D$. For $|Q|\le r_1$ we have $|k_i\cdot Q|\le\frac\pi2$, hence $\sin^2(k_i\cdot Q)\ge\frac4{\pi^2}(k_i\cdot Q)^2$, and Lemma 4.1(b) gives
$$\mathsf W_L(p,x)\ge c_*^2|Q|^2\qquad(|Q|\le r_1) \tag{4.11}$$
for all $p$, if $D_*$ is chosen suitably, $D_*=D$.

*Values of $A_a$ on the circle.* Let $e\in U$ be a unit vector, $Re=E_y$ with $\sigma_m|y|=R$. Then $J^0+Re$ has the chain components $J^0_\nu(1+y_c)$, $|y_c|\le\frac1{16}$. So $A_a(Re)=\prod_c(1+y_c)^{|y^{(a)}_c|}\in[0.59,1.63]$, and $|A_a(Re+p')-A_a(Re)|\le C\kappa^{-1}|p'|$ for $p'\in V\oplus U$. Put
$$f_e=-\sum_aA_a(Re)\in[-3.26,-1.18].$$

### 4.6 The Jacobi metric

For $x,v\in\mathbb H$ let
$$D_x=\{p\in\mathbb H:\mathsf H(p,x)\le\mathsf E\},\qquad\mathcal L(x,v)=\max_{p\in D_x}p\cdot v.$$
$D_x$ is compact and strictly convex by (W3), and contains $0$ in its interior. We have
$$\{|p|\le(R^2+2\inf_{p'}\mathsf W(p',x))^{1/2}\}\subset D_x\subset\{|p|\le2R\},\qquad R|v|\le\mathcal L(x,v)\le2R|v|. \tag{4.12}$$
For a Lipschitz curve $\gamma:[t_1,t_2]\to\mathbb H$ let $\mathcal L(\gamma)=\int\mathcal L(\gamma,\dot\gamma)dt$; it does not depend on the (oriented) parametrization. Let $d(x,x')$ be the infimum of $\mathcal L(\gamma)$ over the curves from $x$ to $x'$. ("Curve" always means Lipschitz curve. $\mathcal L$ and $d$ are in general not symmetric.)

**Lemma 4.2.** *(i) For all $x,x'$ there is a curve from $x$ to $x'$ of minimal length. (ii) If a curve is locally minimizing (every interior point has a neighbouring arc around it which is minimal between its end points), then with a suitable parametrization it is smooth and it is the $x$-component of a solution $(p,x)(\sigma)$ of (4.9) with $\mathsf H=\mathsf E$, and $p\cdot x'=\mathcal L(x,x')$.*

*Proof.* This is the Maupertuis–Jacobi principle. $\partial D_x=\{\mathsf H(\cdot,x)=\mathsf E\}$ is a smooth hypersurface with positive curvature, depending smoothly on $x$, and $0$ is an interior point of $D_x$. So $\mathcal L$ is a smooth Finsler metric with strongly convex indicatrices, complete by (4.12); this gives (i) and the smoothness in (ii). The geodesics are the projections of the orbits of the dual norm $\mathcal L^*(x,p)=\inf\{r>0:p/r\in D_x\}$ on $\{\mathcal L^*=1\}=\{\mathsf H=\mathsf E\}$. Two Hamiltonians which have the same regular energy surface have the same orbits on it up to parametrization, and here $\partial_p\mathcal L^*$ and $\partial_p\mathsf H$ are both outer normals of $D_x$. $\square$

*Excess.* Let $e\in U$ be a unit vector. Since $|Re|=R$, $Re\in D_x$ for all $x$ and $\mathcal L(x,v)\ge Re\cdot v$. For a curve $\gamma$ from $x$ to $x'$ let
$$\mathcal E_e(\gamma)=\mathcal L(\gamma)-R\,e\cdot(X(x')-X(x))\ \ge\ 0 .$$
The excess is additive under concatenation. Let $\Pi_j=\{Q=0,\ q=\pi j\}$, $j\in\mathbb Z$. For $x\in\Pi_j$ we have $\mathsf W(\cdot,x)=0$ and $\mathcal L(x,v)=R|v|$.

For $Q\in V$, $v^\circ\in V\oplus U$ let $\varphi_Q(p_\perp)=\frac12|p_\perp|^2-\mathsf W_L(p_\perp,Q)$ on $V\oplus U$ and $\mathcal L^\circ(Q,v^\circ)=\max\{p_\perp\cdot v^\circ:\varphi_Q(p_\perp)\le\mathsf E\}$. As $\mathsf W_L$ does not depend on $\varpi$, this is $\mathcal L(x^\circ,v^\circ)$ for all $x^\circ=(Q,X,\pi j)$.

**Lemma 4.3.** *Let $m\ge m_0$, $x=(Q,X,q)$, $v=(v^\circ,\dot q)$ with $v^\circ=(\dot Q,\dot X)$, and let $e\in U$ be a unit vector.*

*(a) $\mathcal L(x,v)-Re\cdot v\ge c\mu\sin^2q\,|v|$, and if $|Q|\le r_1$, then $\mathcal L(x,v)-Re\cdot v\ge c\,c_*^2(|Q|^2+\sin^2q)|v|$.*

*(b) If $|Q|+|q-\pi j|\le\delta\le2$, there are a curve from $x$ to $\Pi_j$ and a curve from $\Pi_j$ to $x$ with excess $\mathcal E_e\le C\delta^2$ and with displacement of $X$ equal to $e$.*

*(c) $\mathcal L(x,v)\ge\mathcal L^\circ(Q,v^\circ)+c\mu\sin^2q\,|v^\circ|$.*

*(d) If $v^\circ\ne0$, then $\mathcal L(x,v)\le\mathcal L^\circ(Q,v^\circ)+C\big(\mu\sin^2q\,|v^\circ|+\dot q^2/|v^\circ|\big)$.*

*Proof.* (a) By (4.12) $\mathcal L(x,v)\ge(R^2+2\inf_p\mathsf W)^{1/2}|v|\ge(R+c\inf_p\mathsf W)|v|$, and we use (W1), (4.11) and $c_*^2\le\mu$.

(b) Take the straight path from $x$ to $(0,X+e,\pi j)$. On it $\mathsf W\le C\mu\delta^2$ by (W1), (W3), and $|v|^2\le1+2\delta^2$ for the unit time parametrization. So $\mathcal L(x,v)\le(R^2+C\mu\delta^2)^{1/2}|v|\le R+C\delta^2$, while $Re\cdot v=R$. The other curve is the straight path from $(0,X-e,\pi j)$ to $x$.

(c) Let $p^\circ$ be the maximizer for $\mathcal L^\circ(Q,v^\circ)$; $\varphi_Q(p^\circ)=\mathsf E$, $|p^\circ|\le2R$. Let $\tau=c'\mu\sin^2q$ and $p=(1+\tau)p^\circ$. Then $\mathsf H(p,x)=\varphi_Q(p)-\mathsf W_P(p,x)\le\mathsf E+C\tau-\frac124^{-8}\mu\sin^2q\le\mathsf E$ for a small absolute constant $c'$. So $\mathcal L(x,v)\ge p\cdot v=(1+\tau)\mathcal L^\circ(Q,v^\circ)$, and $\mathcal L^\circ(Q,v^\circ)\ge R|v^\circ|$.

(d) Let $p=p_\perp+\varpi k_P\in D_x$. Then $\varphi_Q(p_\perp)+10\varpi^2\le\mathsf E+C\mu\sin^2q$. The function $\varphi_Q$ is convex, and at the maximizer $p^\circ$ we have $\nabla\varphi_Q(p^\circ)=\frac{|\nabla\varphi_Q(p^\circ)|}{|v^\circ|}v^\circ$. Here $|\nabla\varphi_Q(p^\circ)|\le3R$, and $\ge R/4$, because $\mathsf E\le\varphi_Q(p^\circ)-\varphi_Q(0)\le\nabla\varphi_Q(p^\circ)\cdot p^\circ$ and $|p^\circ|\le2R$. So $v^\circ\cdot(p_\perp-p^\circ)\le\frac{|v^\circ|}{|\nabla\varphi_Q(p^\circ)|}(\varphi_Q(p_\perp)-\mathsf E)\le C|v^\circ|\mu\sin^2q-c|v^\circ|\varpi^2$, and
$$p\cdot v=p_\perp\cdot v^\circ+\varpi\dot q\le\mathcal L^\circ(Q,v^\circ)+C|v^\circ|\mu\sin^2q-c|v^\circ|\varpi^2+\varpi\dot q,$$
which gives (d). $\square$

### 4.7 Lower bounds by subsolutions

*The pendulum function.* For $|f|\le4$ let $\varpi_f(q)\ge0$ be the solution of
$$10\,\varpi^2=\mu\,m_P(\varpi)(1+\epsilon_0f)\sin^2q,\qquad 0\le\varpi\le\tfrac16 . \tag{4.13}$$
On $[0,\frac16]$ the truncation is inactive and $m_P(\varpi)=(1-\varpi^2)(1-9\varpi^2)^3$ is decreasing, so the solution exists and is unique. With the smooth inverse function $\varrho(z)=z/\sqrt{10}+O(z^3)$ of $\varpi\mapsto\sqrt{10}\,\varpi\,m_P(\varpi)^{-1/2}$ we have $\varpi_f(q)=\varrho\big(\sqrt{(1+\epsilon_0f)\mu}\,|\sin q|\big)$. Let
$$\mathcal S_f(q)=\int_0^q\varpi_f,\qquad S(f)=\int_0^\pi\varpi_f=2\int_{\pi/2}^\pi\varpi_f .$$
$\mathcal S_f$ is $C^1$ and increasing, and for $m\ge m_0$
$$c\sqrt\mu|\sin q|\le\varpi_f(q)\le C\sqrt\mu|\sin q|,\qquad 0.3\,\epsilon_0\sqrt\mu\,(f'-f)\le S(f')-S(f)\le0.35\,\epsilon_0\sqrt\mu\,(f'-f)\quad(f\le f'), \tag{4.14}$$
because $\frac{dS}{df}=\int_0^\pi\varrho'(\cdot)\frac{\epsilon_0\sqrt\mu\sin q}{2\sqrt{1+\epsilon_0f}}dq=\frac{\epsilon_0\sqrt\mu}{\sqrt{10}}(1+O(\mu+\epsilon_0))$.

*The lock function.* $\mathcal C(Q)=\frac12c_*\min(|Q|,r_1)^2$; it is Lipschitz, and $|\nabla\mathcal C|\le c_*|Q|1_{|Q|<r_1}\le\kappa^2$ almost everywhere.

**Lemma 4.4.** *Let $m\ge m_0$, let $e\in U$ be a unit vector, and let $\gamma:[t_1,t_2]\to\mathbb H$ be a curve. Let $f\in[-4,4]$ be such that $f=-4$, or*
$$\sum_aA_a(Re)\cos2\psi_a\ge f+10^{-3}\quad\text{along }\gamma .$$
*Then $\mathcal E_e(\gamma)\ge|\mathcal S_f(q(t_2))-\mathcal S_f(q(t_1))|+|\mathcal C(Q(t_2))-\mathcal C(Q(t_1))|$.*

*Proof.* Let $\varsigma,\varsigma'\in\{\pm1\}$ be the signs of the two differences. At a point $x$ of $\gamma$ with $|Q|\neq r_1$ let $p=Re+\varsigma\varpi_f(q)k_P+\varsigma'\nabla\mathcal C(Q)$. The three terms are orthogonal. Since $|A_a(p)-A_a(Re)|\le C\kappa^{-1}\kappa^2$, we have $\sum_aA_a(p)\cos2\psi_a\ge f$; for $f=-4$ this holds because $A_a(Re)\le1.63$. By (4.13) and (4.11)
$$\mathsf W(p,x)\ge\mu m_P(\varpi_f)(1+\epsilon_0f)\sin^2q+c_*^2|Q|^21_{|Q|<r_1}\ge10\varpi_f^2+\tfrac12|\nabla\mathcal C(Q)|^2,$$
so $\mathsf H(p,x)\le\frac12R^2=\mathsf E$, i.e. $p\in D_x$. Therefore $\mathcal L(\gamma,\dot\gamma)\ge p\cdot\dot\gamma=Re\cdot\dot X+\varsigma\frac d{dt}\mathcal S_f(q)+\varsigma'\frac d{dt}\mathcal C(Q)$ at almost all such times. At almost all times with $|Q|=r_1$ we have $\frac d{dt}|Q|^2=0$, and the same inequality holds with $p=Re+\varsigma\varpi_fk_P$. Integrate. $\square$

### 4.8 Upper bounds by test curves

For a point $g=(Q_0,X_0,\pi(l+\frac12))$, $l\in\mathbb Z$, and a unit vector $e\in U$ let
$$S_e^+(g)=\inf\{\mathcal E_e(\gamma):\gamma\text{ from }g\text{ to }\Pi_{l+1}\},\qquad S^-_e(g)=\inf\{\mathcal E_e(\gamma):\gamma\text{ from }\Pi_l\text{ to }g\}.$$

**Lemma 4.5.** *Let $m\ge m_0$, $|Q_0|\le\rho_Q$, $f^*\in[-4,4]$ and $\varrho_*\ge R$ be such that*
$$\sum_aA_a(Re)\cos2\psi_a\le f^*-10^{-3}\quad\text{at all points with }|Q|\le|Q_0|,\ X=X_0+\tau e,\ 0\le\tau\le\varrho_*. \tag{4.15}$$
*Then $S_e^+(g)\le\frac12S(f^*)+C|Q_0|^2+Ce^{-c\sqrt\mu\varrho_*}$. The same holds for $S_e^-(g)$ if (4.15) holds for $-\varrho_*\le\tau\le0$. In particular*
$$S_e^\pm(g)\le\tfrac12S(4)+C|Q_0|^2 . \tag{4.16}$$

*Proof.* Let $q(\sigma)$, $\sigma\ge0$, be the solution of $q'=20\varpi-\mu m_P'(\varpi)(1+\epsilon_0f^*)\sin^2q$ with $\varpi=\varpi_{f^*}(q)$, $q(0)=\pi(l+\frac12)$. As $m_P'\le0$ on $[0,\frac16]$, $q'\ge20\varpi_{f^*}(q)\ge c\sqrt\mu|\sin q|$; so $q$ increases to $\pi(l+1)$ and $\pi(l+1)-q(\sigma)\le2e^{-c\sqrt\mu\sigma}$. Consider the curve
$$x(\sigma)=\big((1-\sigma)_+Q_0,\ X_0+R\sigma e,\ q(\sigma)\big),\qquad0\le\sigma\le\varrho_*/R .$$
Let $p^*=Re+\varpi_{f^*}(q)k_P$, and $v_0=(0,Re,q')$. Then $v_0$ is the gradient at $p^*$ of $\mathsf H_*(p)=\frac12|p|^2-\mu m_P(\varpi)(1+\epsilon_0f^*)\sin^2q$, and $\mathsf H_*(p^*)=\mathsf E$ by (4.13). We claim
$$\mathcal L(x,x')\le p^*\cdot v_0+3|Q_0|^21_{\sigma\le1}. \tag{4.17}$$
Let $p\in D_x$ and $\mathsf H_1(p)=\frac12|p|^2-\mathsf W_P(p,x)$. Then $\mathsf H_1(p)\le\mathsf E+\mathsf W_L(p,x)\le\mathsf E+\mu|Q|^2$. Moreover
$$\mathsf H_1-\mathsf H_*=\mu m_P(\varpi)\epsilon_0\Big[f^*-\sum_aA_a(p)\cos2\psi_a(x)\Big]\sin^2q,$$
so by (4.15) $\mathsf H_1(p^*)=\mathsf E+\Delta$ with $\Delta\ge c\mu\epsilon_0\sin^2q$, and $\partial_p\mathsf H_1(p^*)=v_0+\zeta$ with $|\zeta|\le C\kappa^{-1}\mu\epsilon_0\sin^2q$. The Hessian of $\mathsf H_1$ is $\ge\frac12$ by (W1). Hence
$$v_0\cdot(p-p^*)\le\mathsf H_1(p)-\mathsf H_1(p^*)-\tfrac14|p-p^*|^2+|\zeta||p-p^*|\le\mu|Q|^2-\Delta-\tfrac14|p-p^*|^2+|\zeta||p-p^*| .$$
Since $p^*\perp V$, also $p\cdot Q'\le|Q'||p-p^*|$. Adding, and using $(|\zeta|+|Q'|)y-\frac14y^2\le2|\zeta|^2+2|Q'|^2$, we get $p\cdot x'\le p^*\cdot v_0+\mu|Q|^2-\Delta+2|\zeta|^2+2|Q'|^2$. Here $2|\zeta|^2\le C\kappa^{-2}\mu\epsilon_0\cdot\mu\epsilon_0\sin^2q\le\Delta$ by (4.8), and $|Q|,|Q'|\le|Q_0|1_{\sigma\le1}$. This proves (4.17).

By (4.17) the excess of the curve is at most $\int\varpi_{f^*}(q)q'd\sigma+3|Q_0|^2\le\frac12S(f^*)+3|Q_0|^2$. Its end point has $Q=0$ and distance $\le2e^{-c\sqrt\mu\varrho_*/R}$ from $\Pi_{l+1}$, and we use Lemma 4.3(b). For $S_e^-$ we use the curve $\big((1+\sigma)_+Q_0,X_0+R\sigma e,q(\sigma)\big)$, $-\varrho_*/R\le\sigma\le0$, with the same differential equation for $q$; now $q(\sigma)\to\pi l$ as $\sigma\to-\infty$. Finally (4.15) holds for $f^*=4$ and all $\varrho_*$, because $2\cdot1.63\le4-10^{-3}$. $\square$

### 4.9 The minimal excess functions

**Lemma 4.6 (confinement).** *Let $m\ge m_0$ and let $C_3$ be an absolute constant. Let $\gamma$ be a curve from $x_1$ to $x_2$ such that one of the following holds:*

*(A) $q(x_1)=\pi(l+\frac12)$, $|Q(x_1)|\le\rho_Q$, $x_2\in\Pi_{l+1}$ and $\mathcal E_e(\gamma)\le\frac12S(4)+C_3\rho_Q^2$;*

*(A') $x_1\in\Pi_l$, $q(x_2)=\pi(l+\frac12)$, $|Q(x_2)|\le\rho_Q$ and $\mathcal E_e(\gamma)\le\frac12S(4)+C_3\rho_Q^2$;*

*(B) $q(x_1)=\pi(l+\frac12)$, $q(x_2)=\pi(l+\frac32)$, $|Q(x_1)|,|Q(x_2)|\le\rho_Q$ and $\mathcal E_e(\gamma)\le S(4)+C_3\rho_Q^2$.*

*Then along $\gamma$ we have $|Q|\le\kappa^9$, and $q$ stays in the interval between $q(x_1)$ and $q(x_2)$ enlarged by $0.1$ on both sides.*

*Proof.* Let $x$ be a point of $\gamma$. We apply Lemma 4.4 with $f=-4$ to the two arcs of $\gamma$ before and after $x$. Let $h=\mathcal S_{-4}(q(x))$, $h_i=\mathcal S_{-4}(q(x_i))$; in the cases (A), (A') $h_2-h_1=\frac12S(-4)$, in the case (B) $h_2-h_1=S(-4)$. We have $|h-h_1|+|h_2-h|=h_2-h_1+2\operatorname{dist}(h,[h_1,h_2])$, and $\mathcal C(Q(x_i))\le\frac12c_*\rho_Q^2$. By (4.14) $S(4)-S(-4)\le2.8\,\epsilon_0\sqrt\mu\le2.8\rho_Q^2$. So
$$2\operatorname{dist}(h,[h_1,h_2])+2\mathcal C(Q(x))\le C\rho_Q^2 .$$
By (4.8) $\min(|Q(x)|,r_1)^2\le C\rho_Q^2/c_*\le C\kappa^{20}$, hence $|Q(x)|\le\kappa^9$. If $q(x)$ were at distance $>0.1$ from the interval, then $\operatorname{dist}(h,[h_1,h_2])\ge c\sqrt\mu\ge c\kappa^{1/4}$ by (4.14), a contradiction to $\rho_Q^2\le\kappa^{20}$. $\square$

In particular, under (A) or (B) a point $x$ of $\gamma$ with $|\sin q|\le\frac12$ satisfies $|q-\pi(l+1)|\le2|\sin q|$; under (A') $|q-\pi l|\le2|\sin q|$.

**Lemma 4.7.** *Let $m\ge m_0$. There is $D$ such that the following holds for points $g,g'$ with $q(g)=\pi(l+\frac12)$, $q(g')=\pi(l+\frac32)$, $|Q(g)|,|Q(g')|\le\rho_Q$.*

*(a) For every $H\ge\kappa^{-D}$ there is a curve from $g$ to $\Pi_{l+1}$ with $\mathcal E_e\le S^+_e(g)+\kappa^{-D}/H$ and with displacement of $X$ at most $H$. The same holds for $S_e^-(g)$ and curves from $\Pi_l$ to $g$.*

*(b) If $e,e'\in U$ are unit vectors and $|e-e'|\le\kappa^{2D}$, then $|S^\pm_e(g)-S^\pm_{e'}(g)|\le2\kappa^{-D}|e-e'|^{1/2}$.*

*(c) Let $X(g')-X(g)=\ell'e$ with $\frac12\ell\le\ell'\le2\ell$, $\ell=\kappa^{-M_1}$, $M_1\geq 3D$. Then*
$$|d(g,g')-R\ell'-S_e^+(g)-S_e^-(g')|\le\kappa^{-D-1}\ell^{-1/3},$$
*and every curve $\gamma$ of minimal length from $g$ to $g'$ satisfies $\mathcal E_e(\gamma)\le S(4)+C_3\rho_Q^2$ with an absolute constant $C_3$, provided that $M_1$ is so large that $\kappa^{-D-1}\ell^{-1/3}\le\rho_Q^2$.*

*Proof.* (a) Let $0<\delta'\le\rho_Q^2$ and let $\gamma$ be a curve from $g$ to $\Pi_{l+1}$ with $\mathcal E_e(\gamma)\le S_e^+(g)+\delta'$. By (4.16) it is of type (A), so Lemma 4.6 applies. Let $\delta_1\le\frac12$ and let $x$ be the first point on $\gamma$ with $|Q|^2+\sin^2q\le\delta_1^2$. By Lemma 4.3(a) the arc before $x$ has length at most $\mathcal E_e(\gamma)/(c\,c_*^2\delta_1^2)\le c_*^{-2}\delta_1^{-2}$. At $x$ we have $|Q|+|q-\pi(l+1)|\le3\delta_1$. We replace the rest of $\gamma$ by the curve of Lemma 4.3(b). The new curve has excess $\le S_e^+(g)+\delta'+C\delta_1^2$ and displacement at most $c_*^{-2}\delta_1^{-2}+1$. Take $\delta_1^2=2c_*^{-2}/H$ and $\delta'$ small.

(b) For the curve $\gamma$ of (a) we have $S^+_{e'}(g)\le\mathcal E_{e'}(\gamma)\le\mathcal E_e(\gamma)+R|e-e'|H\le S_e^+(g)+\kappa^{-D}/H+|e-e'|H$. Take $H=|e-e'|^{-1/2}$ and exchange $e$ and $e'$.

(c) *Upper bound.* Let $H=\ell^{1/3}$. Take the curves of (a) for $S_e^+(g)$ and $S_e^-(g')$, with end point $(0,X(g)+\Delta_1,\pi(l+1))$ and initial point $(0,X(g')+\Delta_2,\pi(l+1))$, $|\Delta_i|\le H$, and join these points by a straight segment in $\Pi_{l+1}$. On $\Pi_{l+1}$ the metric is $R|v|$. With $\Delta=\Delta_2-\Delta_1$ the excess of the segment is $R\big(|\ell'e+\Delta|-e\cdot(\ell'e+\Delta)\big)\le R|\Delta|^2/\ell'\le H^2/\ell$. In total $\mathcal E_e\le S^+_e(g)+S_e^-(g')+2\kappa^{-D}/H+H^2/\ell$. With (4.16) we get the bound for $\mathcal E_e(\gamma)$ of a minimal curve.

*Lower bound.* Let $\gamma$ be a minimal curve from $g$ to $g'$. It is of type (B), its length is at least $\ell'$, and $\mathcal E_e(\gamma)\le1$. By Lemma 4.3(a) there is a point $x$ on $\gamma$ with $|Q|^2+\sin^2q\le\kappa^{-D}/\ell$, and there $|Q|+|q-\pi(l+1)|\le3(\kappa^{-D}/\ell)^{1/2}$. By Lemma 4.3(b) we can go from $x$ to $\Pi_{l+1}$ and from $\Pi_{l+1}$ to $x$ with excess $\le C\kappa^{-D}/\ell$. So $S_e^+(g)+S^-_e(g')\le\mathcal E_e(\gamma)+C\kappa^{-D}/\ell$. $\square$

The next lemma is the heart of the matter: the total cost of crossing from $\Pi_l$ to $\Pi_{l+1}$ depends on the place $X$ of the crossing through the coupling, with an amplitude $\sim\epsilon_0\sqrt\mu$, although $X$ is not constrained. Let
$$\Theta(X)=\sum_{a=1,2}(1+\cos2\psi_a(0,X)),\qquad\mathcal X=\{X\in U:\ 2\psi_a(0,X)\in\pi+2\pi\mathbb Z,\ a=1,2\}=\{\Theta=0\}.$$

**Lemma 4.8.** *There is an absolute constant $c_4>0$ such that for $m\ge m_0$ the following holds. Let $X^\circ\in\mathcal X$, $g^\circ=(0,X^\circ,\pi(l+\frac12))$, and $g=(Q_0,X_0,\pi(l+\frac12))$ with $|Q_0|\le\rho_Q$ and*
$$|Q_0|\ge\tfrac12\rho_Q\qquad\text{or}\qquad\Theta(X_0)\ge0.1 .$$
*Then $S_e^\pm(g)\ge S_e^\pm(g^\circ)+c_4\epsilon_0\sqrt\mu$ for every unit vector $e\in U$.*

*Proof.* We treat $S^+_e$; the proof for $S_e^-$ is the same with the direction of the curves reversed.

*Upper bound for $g^\circ$.* On the ray $X=X^\circ+\tau e$, $Q=0$, we have $|2\psi_a-2\psi_a(X^\circ)|=2|Y_a\cdot\tau e|\le2\sqrt{20}\,\kappa\tau$. So for $0\le\tau\le\varrho_*:=\kappa^{-1}/500$ we have $1+\cos2\psi_a\le2\cdot10^{-4}$ and $\sum A_a(Re)\cos2\psi_a\le f_e+10^{-3}$. Lemma 4.5 with $f^*=f_e+10^{-2}$ gives
$$S^+_e(g^\circ)\le\tfrac12S(f_e+0.01)+Ce^{-c\sqrt\mu/\kappa}. \tag{4.18}$$

*Case 1: $|Q_0|\ge\frac12\rho_Q$.* Lemma 4.4 with $f=-4$ gives $S_e^+(g)\ge\frac12S(-4)+\mathcal C(Q_0)\ge\frac12S(-4)+\frac18c_*\rho_Q^2=\frac12S(-4)+3\epsilon_0\sqrt\mu$. By (4.16) $S^+_e(g^\circ)\le\frac12S(4)\le\frac12S(-4)+1.4\,\epsilon_0\sqrt\mu$.

*Case 2: $\Theta(X_0)\ge0.1$.* Let $0<\delta'\le\rho_Q^2$ and let $\gamma=(y,q)$, $y=(Q,X)$, be a curve from $g$ to $\Pi_{l+1}$ with $\mathcal E_e(\gamma)\le S_e^+(g)+\delta'$. It is of type (A) in Lemma 4.6. Let $\Lambda(t)=\int_0^t|\dot y|$ and $\mathsf d(t)=|q(t)-\pi(l+1)|\le\frac\pi2+0.1$, so $|\sin q|\ge\frac12\mathsf d$ along $\gamma$.

*Claim.* Let $t_1$ be a time with $\mathsf d(t_1)^2\ge\delta'$, $\mathsf d(t_1)>0$, and let $t_2>t_1$ be the first time with $\mathsf d(t_2)=\frac12\mathsf d(t_1)$. Then $\Lambda(t_2)-\Lambda(t_1)\le C_5/\mu$, with an absolute constant $C_5$.

Suppose that this is false. Define $\tilde\gamma$ as follows. It agrees with $\gamma$ up to $t_1$. For $t\ge t_1$ it has the same component $y(t)$, while $\tilde q$ is an affine function of $\Lambda$ which goes from $q(t_1)$ to $\pi(l+1)$ while $\Lambda$ increases by $1$ (note $C_5/\mu>1$), and $\tilde q=\pi(l+1)$ afterwards. Then $\tilde\gamma$ is also a curve from $g$ to $\Pi_{l+1}$ with the same end point. By Lemma 4.3(d), with $\delta=\mathsf d(t_1)$,
$$\int_{t\ge t_1}\mathcal L(\tilde\gamma,\dot{\tilde\gamma})\le\int_{t\ge t_1}\mathcal L^\circ(Q,\dot y)\,dt+C\delta^2 .$$
(At times with $\dot y=0$ also $\dot{\tilde q}=0$.) On the other hand $\mathsf d\ge\frac12\delta$ on $[t_1,t_2]$, and Lemma 4.3(c) gives
$$\int_{t\ge t_1}\mathcal L(\gamma,\dot\gamma)\ge\int_{t\ge t_1}\mathcal L^\circ(Q,\dot y)\,dt+c\mu\,\frac{\delta^2}{16}\,\frac{C_5}\mu .$$
So $\mathcal E_e(\tilde\gamma)\le\mathcal E_e(\gamma)-(cC_5/16-C)\delta^2\le\mathcal E_e(\gamma)-2\delta^2$ if $C_5$ is large. But $\mathcal E_e(\tilde\gamma)\ge S_e^+(g)\ge\mathcal E_e(\gamma)-\delta'\ge\mathcal E_e(\gamma)-\delta^2$, a contradiction. This proves the claim.

Let $n=\lfloor c_8\mu/\kappa\rfloor$, where $c_8$ is a small absolute constant. Applying the claim at most $n$ times we find a time $t^*$ with
$$\Lambda(t^*)\le nC_5/\mu\le c_8C_5/\kappa,\qquad\mathsf d(t^*)\le\max(2^{1-n},\sqrt{\delta'}) .$$
For $t\le t^*$ we have $|2Y_a\cdot(X(t)-X_0)|\le2\sqrt{20}\,c_8C_5\le0.005$ if $c_8$ is small, and $|2Y_a\cdot Q(t)|\le C\kappa^9\le0.001$ by Lemma 4.6. So $\sum_a(1+\cos2\psi_a)\ge0.1-0.012$ and
$$\sum_aA_a(Re)\cos2\psi_a=f_e+\sum_aA_a(Re)(1+\cos2\psi_a)\ge f_e+0.59\cdot0.088\ge f_e+0.041+10^{-3}\qquad(t\le t^*).$$
Lemma 4.4 on $[0,t^*]$ with $f=f_e+0.04$, and $\mathcal E_e\ge0$ on the rest, give
$$\mathcal E_e(\gamma)\ge\mathcal S_f(q(t^*))-\mathcal S_f(\pi(l+\tfrac12))\ge\tfrac12S(f)-C\sqrt\mu\,\mathsf d(t^*)^2 .$$
Let $\delta'\to0$: $S_e^+(g)\ge\frac12S(f_e+0.04)-C\sqrt\mu\,4^{-n}$. With (4.18) and (4.14)
$$S_e^+(g)-S_e^+(g^\circ)\ge\tfrac12\cdot0.3\cdot0.03\,\epsilon_0\sqrt\mu-C\sqrt\mu\,4^{-n}-Ce^{-c\sqrt\mu/\kappa}\ge0.004\,\epsilon_0\sqrt\mu .$$
The last step holds for $m\ge m_0$, because $\mu/\kappa\ge\kappa^{-1/2}$ and $\sqrt\mu/\kappa\ge\kappa^{-3/4}$, whereas $\epsilon_0\sqrt\mu\ge\kappa^{\beta+10}$: here we use that the pendulum is much faster than the phases $\psi_a$. $\square$

### 4.10 A chain of crossings

*Directions and gates.* Let $e_0\in U$ be a unit vector (fixed in 4.11), $e_0^\perp\in U$ a unit vector orthogonal to it, and
$$e(\alpha)=\cos\alpha\,e_0+\sin\alpha\,e_0^\perp,\qquad\alpha_l=l\delta_e,\ 0\le l\le N_0,\qquad\alpha_{N_0}=\pi .$$
By Lemma 4.1(c) $\mathcal X$ is a translate of a lattice in $U$, and every point of $U$ has distance $\le C/\kappa$ from $\mathcal X$. Choose $X^\circ_0\in\mathcal X$, let $\hat X_0=X_0^\circ$, $\hat X_{l+1}=\hat X_l+\ell e(\alpha_l)$, and let $X_l^\circ\in\mathcal X$ with $|X_l^\circ-\hat X_l|\le C/\kappa$. Let $g_l^\circ=(0,X_l^\circ,\pi(l+\frac12))$, $0\le l\le N_0$, and
$$G_l=\big\{(Q,X,\pi(l+\tfrac12)):\ |Q|\le\rho_Q,\ |2Y_a\cdot(X-X_l^\circ)|\le1\ (a=1,2)\big\},\quad1\le l\le N_0-1;\qquad G_0=\{g_0^\circ\},\ G_{N_0}=\{g_{N_0}^\circ\}.$$
For $g_l\in G_l$ we have $|X(g_l)-X_l^\circ|\le C/\kappa$ by Lemma 4.1(c). So, if $\kappa\ell$ is large,
$$X(g_{l+1})-X(g_l)=\ell_le_l,\quad\ell_l\in[\tfrac12\ell,2\ell],\quad|e_l-e(\alpha_l)|\le\frac C{\kappa\ell},\qquad|e_l-e_{l-1}|\le\delta_e+\frac C{\kappa\ell}. \tag{4.19}$$
Let $(g_l)$ be a minimum of the continuous function $\mathcal A(g_1,\dots,g_{N_0-1})=\sum_{l=0}^{N_0-1}d(g_l,g_{l+1})$ on the compact set $\prod G_l$, with $g_0=g_0^\circ$, $g_{N_0}=g_{N_0}^\circ$, and let $\gamma_l$ be a curve of minimal length from $g_l$ to $g_{l+1}$.

**Step 1: the minimum is attained in the interior.** *For $1\le l\le N_0-1$ we have $|Q(g_l)|<\frac12\rho_Q$ and $\Theta(X(g_l))<0.1$; in particular $|2Y_a\cdot(X(g_l)-X^\circ_l)|<\frac12$.*

Suppose that this fails for some $l$. We replace $g_l$ by $g_l^\circ$. By Lemma 4.7(c) and (b), and since the directions $e_{l-1},e_l$ change by at most $C/(\kappa\ell)$, the sum $\mathcal A$ decreases by at least
$$\big[S_{e_{l-1}}^-(g_l)-S_{e_{l-1}}^-(g_l^\circ)\big]+\big[S_{e_l}^+(g_l)-S_{e_l}^+(g_l^\circ)\big]-R\,|\Delta\mathfrak l|-\mathrm{err},\qquad\mathrm{err}\le C\kappa^{-D-1}\ell^{-1/3}+C\kappa^{-D}(\kappa\ell)^{-1/2},$$
where $\Delta\mathfrak l$ is the difference of the values of $\mathfrak l(X)=|X-X(g_{l-1})|+|X(g_{l+1})-X|$ at $X(g_l)$ and $X_l^\circ$. The gradient of $\mathfrak l$ on the segment between these points is a difference of two unit vectors as in (4.19), so $|\Delta\mathfrak l|\le(\delta_e+\frac C{\kappa\ell})\frac C\kappa\le C'c_6\epsilon_0\sqrt\mu+\frac{C'}{\kappa^2\ell}$. By Lemma 4.8 the two brackets are $\ge c_4\epsilon_0\sqrt\mu$ each. We choose the absolute constant $c_6$ such that $RC'c_6\le\frac12c_4$, and then $M_1=D$ so large that all terms with negative powers of $\ell$ together are $\le\frac12c_4\epsilon_0\sqrt\mu$ and at the same time the conditions of Lemma 4.7(c) and (4.19) hold; this is possible because $\epsilon_0\sqrt\mu,\rho_Q^2\ge\kappa^{\beta+10}$. Then $\mathcal A$ decreases, a contradiction. For the last claim, $\varphi_a=2Y_a\cdot(X(g_l)-X_l^\circ)\in[-1,1]$ satisfies $1-\cos\varphi_a\le\Theta(X(g_l))<0.1$, so $|\varphi_a|<\frac12$.

**Step 2: crossing points.** *Let $1\le l\le N_0-1$. All points of $\gamma_{l-1}$ and of $\gamma_l$ with $q=\pi(l+\frac12)$ are in the relative interior of $G_l$.*

Let $g'$ be such a point on $\gamma_l$ (for $\gamma_{l-1}$ the argument is symmetric). Let $\gamma'$ be the arc of $\gamma_l$ from $g_l$ to $g'$. By Lemma 4.7(c) $\mathcal E_{e_l}(\gamma_l)\le S(4)+C_3\rho_Q^2$, and by Lemma 4.4 the excess of the arc from $g'$ to $g_{l+1}$ is at least $S(-4)$. So $\mathcal E_{e_l}(\gamma')\le2.8\,\epsilon_0\sqrt\mu+C_3\rho_Q^2\le C\rho_Q^2$. By Lemma 4.4, applied to the parts of $\gamma'$, $|\mathcal S_{-4}(q)-\mathcal S_{-4}(\pi(l+\frac12))|\le C\rho_Q^2$ along $\gamma'$. By (4.14) and $\rho_Q^2\le\kappa^{20}$ this implies $|q-\pi(l+\frac12)|\le0.1$ along $\gamma'$, so $\sin^2q\ge\frac12$. Now Lemma 4.3(a) shows that the length of $\gamma'$ is at most $C\rho_Q^2/\mu\le\frac14\rho_Q$, since $\rho_Q\le\kappa^{10}$, $\mu\ge\kappa^{1/2}$. With Step 1 we get $|Q(g')|<\rho_Q$ and $|2Y_a\cdot(X(g')-X_l^\circ)|<\frac12+C\kappa<1$.

**Step 3: the concatenation is an orbit.** Let $1\le l\le N_0-1$ and let $\hat\gamma$ be the concatenation of $\gamma_{l-1}$ and $\gamma_l$. Let $\gamma'$ be a curve from $g_{l-1}$ to $g_{l+1}$ which is uniformly close to $\hat\gamma$. As $q(g_{l-1})<\pi(l+\frac12)<q(g_{l+1})$, there is a point $g''$ on $\gamma'$ with $q(g'')=\pi(l+\frac12)$. By Step 2 and compactness $g''\in G_l$ if $\gamma'$ is close enough to $\hat\gamma$. Hence
$$\mathcal L(\gamma')\ge d(g_{l-1},g'')+d(g'',g_{l+1})\ge d(g_{l-1},g_l)+d(g_l,g_{l+1})=\mathcal L(\hat\gamma),$$
because $(g_l)$ is a minimum of $\mathcal A$. So $\hat\gamma$ is minimal among all nearby curves with the same end points, in particular it is minimal between any two of its points which are close to each other. Therefore the concatenation $\Gamma$ of $\gamma_0,\dots,\gamma_{N_0-1}$ is locally minimizing. By Lemma 4.2, $\Gamma$ is the $x$-component of a solution $(p(\sigma),x(\sigma))$, $0\le\sigma\le\sigma_1$, of the truncated system (4.9) with $\mathsf H=\mathsf E$.

### 4.11 Conclusion

*Bounds along the orbit.* Let $0\le l\le N_0-1$ and consider the arc $\gamma_l$ of $\Gamma$. Let $\hat p=Re_l+\varpi_{-4}(q)k_P$; by the proof of Lemma 4.4 $\hat p\in D_x$, i.e. $\mathsf H(\hat p,x)\le\mathsf E=\mathsf H(p,x)$. Since $x'=\partial_p\mathsf H(p,x)$ and the Hessian of $\mathsf H(\cdot,x)$ is $\ge\frac12$, we have $(p-\hat p)\cdot x'\ge\frac14|p-\hat p|^2$. As $p\cdot x'=\mathcal L(x,x')$, integration over $\gamma_l$ gives, with Lemma 4.7(c) and (4.14),
$$\frac14\int_{\gamma_l}|p-\hat p|^2d\sigma\le\mathcal L(\gamma_l)-Re_l\cdot\big(X(g_{l+1})-X(g_l)\big)-S(-4)=\mathcal E_{e_l}(\gamma_l)-S(-4)\le C\rho_Q^2\le C\kappa^{20}.$$
The function $\mathsf h=(|p_V|^2+|p_U-Re_l|^2)^{1/2}\le|p-\hat p|$ is $\le1$ and has Lipschitz constant $\le1$ in $\sigma$, because $|\partial_x\mathsf W|\le1$. The $\sigma$-length of $\gamma_l$ is at least $1$, since $|x'|\le1$ and the length of $\gamma_l$ is at least $\frac12\ell$. Hence $(\max\mathsf h)^3\le C\int\mathsf h^2\le C\kappa^{20}$, and so
$$|p_V|\le\kappa^6,\qquad|p_U-Re_l|\le\kappa^6\qquad\text{on }\gamma_l. \tag{4.20}$$
From $\mathsf H=\mathsf E$ we get $10\varpi^2=\frac12R^2-\frac12|p_U|^2-\frac12|p_V|^2+\mathsf W\le C\kappa^6+C\mu$, so $|\varpi|\le C\sqrt\mu\le0.1$.

*The truncation is inactive.* On $\gamma_l$ the chain components of $J=J^0+p$ are $J^0_\nu(1+y_c)+O(\kappa^6)$ with $|y_c|\le\frac1{16}$ and $J_\nu^0\ge\kappa$, and the pendulum components are in $[0.7,1.3]$. So $J_\nu/J_\nu^0\in[\frac12,2]$ along the whole orbit, and $(p,x)$ is a solution of the original system (4.9). Adding the constants and solving the trivial equations for the remaining angles, we obtain a solution of (4.6), i.e. a solution $w$ of the system with Hamiltonian $\Lambda+Z_4+P$, with $|w_\nu|^2=\varepsilon^2J_\nu$ for $\nu\in\mathcal A\setminus\{s\}$, $|w_s|^2=\varepsilon^2g$, and $w_\nu=0$ otherwise.

*Change of the action of the mode $4$.* The frequency $4=2n+2$ belongs to $n=1$, i.e. $j=0$, $c=1$. Let $y^*$ be the orthogonal projection of $(0,1,0,0,0)$ to $\operatorname{span}(y^{(1)},y^{(2)})=\mathcal T^\perp$. With the orthonormal polynomials $\frac1{\sqrt5},\frac{c-2}{\sqrt{10}},\frac{(c-2)^2-2}{\sqrt{14}}$ on $\{0,\dots,4\}$ we get $|y^*|^2=1-\frac15-\frac1{10}-\frac1{14}=\frac{22}{35}$, and $y^*_1=|y^*|^2$. We choose $e_0=E_y$ with $y=y^*/(\sigma_m|y^*|)$, a unit vector; then $y_1=|y^*|/\sigma_m\ge(\frac{22}{35}\cdot\frac34)^{1/2}\ge0.68$. By (4.20) and (4.19), $p_U=Re_0+O(\kappa^6+\frac1{\kappa\ell})$ at $\sigma=0$ and $p_U=Re(\pi-\delta_e)+O(\kappa^6+\frac1{\kappa\ell})=-Re_0+O(\kappa)$ at $\sigma=\sigma_1$. Therefore
$$J_4(0)-J_4(\sigma_1)\ge2R\cdot0.68-O(\kappa)\ge0.08 .$$

*Time.* By convexity $\mathsf E\le\mathsf H(p,x)-\mathsf H(0,x)\le x'\cdot p$ and $|p|\le2R$, so $|x'|\ge R/4$. The length of $\gamma_l$ is at most $\mathcal L(\gamma_l)/R\le(R\ell_l+1)/R\le3\ell$. So $\sigma_1\le12N_0\ell/R\le\kappa^{-(\beta+M_1+13)}$, where we used $N_0\le2(c_6\kappa\epsilon_0\sqrt\mu)^{-1}\le\kappa^{-\beta-12}$. As $\varepsilon\le\kappa^{1/80}$, i.e. $\kappa^{-1}\le\varepsilon^{-80}$, the corresponding time is
$$T=\frac{\sigma_1}{|\lambda|\varepsilon^2}\le\varepsilon^{-M},\qquad M=80(\beta+M_1+13)+3 .$$
$\beta$ and $M_1$ are bounded by an absolute constant times $B\le e^{20a}+2$, so $M\le C_1e^{20a}$.

*Data.* Let $w(0)$ be the state of the orbit at $\sigma=0$ if $\lambda<0$ and at $\sigma=\sigma_1$ if $\lambda>0$; recall $\sigma=-\lambda\varepsilon^2t+$const. In both cases $J_\nu\le2J_\nu^0$. For the chain frequencies $\nu=10j+2c+2\le10j+10$ we have $J_\nu^0=B^{-j}\le B\cdot B^{-\nu/10}$; for $\nu\le7$, $J_\nu^0=1\le B\cdot B^{-\nu/10}$; and $J_s=g=B^{-s/10}$. Since $B^{-\nu/20}=e^{-a'\nu}$, we have $|w_\nu(0)|\le2\sqrt B\,\varepsilon e^{-a'\nu}$ and $|w(0)|_a=\sum|w_\nu(0)|e^{a|\nu|}\le C(a)\varepsilon$, because $a<a'$. Let $u=\Phi(w)$; this is a solution for the Hamiltonian $H_\lambda+F$, since $w(t)$ stays in a ball of radius $C(a)\varepsilon$ of $H^1$. $\Phi$ is the time one map of $\chi\in\mathcal P_2$, and by (1.1) $|X_\chi(w)|_a\le C|w|_a^3$; so $|u(0)|_a\le2C(a)\varepsilon$. Finally $\big||u_4|^2-|w_4|^2\big|\le C(a)\varepsilon^4$ at the times $0$ and $T$, and $\big||w_4(T)|^2-|w_4(0)|^2\big|\ge0.08\,\varepsilon^2$. This gives (0.5) for all $\varepsilon\le\varepsilon_0(a)$, and Theorem 3 is proved. $\square$

### 4.12 Consequence for the abstract framework of Pöschel and Bambusi

Pöschel derives his theorem from a statement on abstract Hamiltonians
$$\mathcal H=\tfrac1\epsilon\langle\alpha,I\rangle+\tfrac12\langle AI,I\rangle+\epsilon\,\mathcal F(z,\epsilon)+S(z,\epsilon)$$
on a space of sequences $z=(z_k)_{k\ge1}$ with norm $\sum k^{2p}|z_k|^2$ (his "Assumptions A and B": $\alpha_k\sim k^2$, $T_0\alpha\in2\pi\mathbb Z^\infty$, $A$ diagonal and positive definite with respect to $|I|_q$, $X_{\mathcal F}$ real analytic and uniformly bounded on a ball, $S$ an integral which commutes with each constituent of $\mathcal H$). His Lemma 3.4 gives exponentially long stability for the data with $\|z-\pi_Kz\|_q\le\epsilon^{1/4}$, $|K|=n$ fixed.

**Corollary 4.9.** *In this framework stability over all power times fails for general analytic data: take $p=1$, $q=0$, $\alpha_k=k^2$, $A=-\lambda\,\mathrm{Id}$ with $\lambda<0$, $S=\lambda(\sum I_k)^2$ and $\epsilon\mathcal F(z,\epsilon)=\epsilon^{-2}P(\sqrt\epsilon z)$ with $P$ from (4.3). Then Assumptions A and B hold, $X_{\mathcal F}=O(\epsilon^6)$, and for every $a>0$ there are $M,C$ such that for all small $\epsilon$ there is a solution with $|z_k(0)|\le Ce^{-ak}$ and $|I_4(T)-I_4(0)|\ge0.08$ for some $0<T\le\epsilon^{-M}$.*

This is what was proved in 4.2–4.11 (all modes in $\mathcal A$ are $\ge1$, $P$ is gauge invariant and has degree $\ge18$); the map $\Phi$ is not needed here. (Pöschel's actions are $\frac12|z_k|^2$; this only changes constants.)

---

## 5. What this does and does not settle

**Settled (for the class $\mathcal P$ of gauge and translation invariant analytic perturbations of order six with bounded coefficients, no parameters, no exclusion of resonant data):**

1. For all bounded sets of entire data and every $M$ the actions are stable in the norm $\sum\langle n\rangle^2|\cdot|$ up to $|t|\le\varepsilon^{-M}$ (form (a) of the question).
2. For data analytic in a fixed strip this is false for general perturbations, even for one single low mode, hence also in the weak topology mentioned by Bourgain (form (b) of the question).
3. For a strip of width $a$ the largest admissible power lies between $c\,e^a$ and $Ce^{20a}$ ($a\ge a_0$).
4. For all $H^1$ data the actions do not change to leading order up to $|t|\le S\varepsilon^{-4}$, for every fixed $S$.

**Not settled:**

1. *Local nonlinearities.* The perturbation in Theorem 3 is non-local. For the equations (0.3), i.e. for Pöschel's original equation, Theorems 1 and 2 apply, but we do not prove instability for data in a fixed strip. So for local equations the question whether every power is admissible for a *fixed* strip remains open. Theorem 3 shows that a positive answer could not be based only on analyticity, the gauge and translation invariance, the size of the perturbation and convexity, i.e. on the ingredients of the known proofs.
2. *Narrow strips and Sobolev data beyond $\varepsilon^{-4}$.* For $a\le\log(6\sqrt5)$ and for data in $H^s$ we only have Theorem 2, that is, times $S\varepsilon^{-4}$ (and a non-quantitative $S(\varepsilon)\to\infty$). We do not know whether some power $M>4$ is admissible for every $a>0$. By Theorem 3 there is an absolute constant $M_0$ such that no $M\ge M_0$ is admissible for all $a>0$.
3. The constants in the exponents are not optimized. The unstable solutions of Theorem 3 are special; nothing is said about generic data.
4. The norms: Theorem 1 controls $\sum\langle n\rangle^2|I_n(t)-I_n(0)|$; stronger (analytic or high Sobolev) norms are not considered.

**What is trivial.** Times $|t|\ll\varepsilon^{-4}$, by the size of the perturbation after one normal form step. For $F=0$ (cubic NLS) the actions are almost constant for all times by integrability.

## 6. What is new and what is due to others

*Due to others.*
* The question is Bourgain's; Pöschel formulated it for general analytic data (Remark 3 in [P]).
* Exponentially long stability for data close to finite dimensional subspaces: Bambusi [B], Pöschel [P] (following Niederman and Lochak). Bambusi's Remark 1.8 in [B] states stability for longer times than any power of $1/\varepsilon$ for data with weights $e^{kg(k)}$ where $g(k)/\log k\to\infty$; Theorem 1 covers all entire data ($g\to\infty$ arbitrarily slowly) and, with a finite power, data in fixed wide strips.
* For *generic* small data stability for all power times is known: rational normal forms, Bernier–Faou–Grébert [BFG]. The rational functions of the class $\mathcal F(d,q)$ in Section 2.2 are of the same type; here they are used near an arbitrary, possibly completely resonant, action, and only to construct one approximate integral $J^*\cdot J$.
* That the energy (convexity) and the approximate conservation of the linear form $J^*\cdot J$ confine the actions is the classical mechanism of the convex Nekhoroshev theorem. The iterative projection in Lemma 2.1 is a variant of the usual geometry of resonances.
* Instability of quasi-convex systems with $d\sim\log(1/\varepsilon)$ degrees of freedom: Bourgain and Kaloshin, J. Funct. Anal. 229 (2005), 1–61. We could read only the abstract. Bernier–Camps [BC] and Camps [C] remark that this work strongly suggests that a Nekhoroshev theorem for all data fails in infinite dimension. Theorem 3 confirms this for perturbations of the cubic NLS and shows how it depends on the decay of the data.
* Arnold diffusion by minimization of the Jacobi length between sections and the use of a cheap, slowly varying coupling are standard ideas in finite dimension; we have given complete proofs.

*New, to our knowledge.* Theorem 1 with its corollaries (all entire data for all powers; the relation between the power $M$ and the width of the strip; no smallness of tails required), Theorem 2 with its compactness proof, Theorem 3 and Corollary 4.9, and the conclusion (0.6).

*Search.* On 30 December 2026 we searched arXiv, OpenAlex, Hexagon and the web for results on this question (Zenodo did not answer automatic queries on that day). We found results for generic data or with external parameters, and results near finite dimensional tori, but none which decides the question for all analytic data.

## References (what was read)

* [P] J. Pöschel, *On Nekhoroshev estimates for a nonlinear Schrödinger equation and a theorem by Bambusi*, Nonlinearity 12 (1999), 1587–1600, doi:10.1088/0951-7715/12/6/310. Read: complete text; used: Theorem 1.1, Remark 3, Assumptions A and B, Lemma 3.4 (only for comparison).
* [B] D. Bambusi, *Nekhoroshev theorem for small amplitude solutions in nonlinear Schrödinger equations*, preprint mp_arc 98-153 (March 1998), published in Math. Z. 230 (1999), 345–387. Read: the preprint; used: Theorem 1.1, Corollary 1.4, Remarks 1.5 and 1.8 (only for comparison).
* [BFG] J. Bernier, E. Faou, B. Grébert, *Rational normal forms and stability of small solutions to nonlinear Schrödinger equations*, arXiv:1812.11414. Read: abstract, introduction and statements.
* [BC] J. Bernier, N. Camps, *Long time stability for cubic nonlinear Schrödinger equations on non-rectangular flat tori*, arXiv:2402.04122 (v2, June 2025). Read: introduction and remarks.
* [C] N. Camps, *Stability results for the nonlinear Schrödinger equation on Diophantine tori*, Journées EDP 2024, doi:10.5802/jedp.684. Read: the remarks on Nekhoroshev's theorem.
* J. Bourgain, V. Kaloshin, *On diffusion in high-dimensional Hamiltonian systems*, J. Funct. Anal. 229 (2005), 1–61, doi:10.1016/j.jfa.2004.09.006. Read: abstract only.

No theorem of these papers is used in the proofs. The proofs use only standard facts: $H^1(\mathbb T)$ is an algebra, local existence for semilinear equations, Arzelà–Ascoli, and the Maupertuis–Jacobi principle for a smooth, uniformly convex energy surface.
