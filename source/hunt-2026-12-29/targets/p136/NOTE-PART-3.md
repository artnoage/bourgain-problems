# Part 3. In the class $\mathcal P$ the power $\varepsilon^{-4}$ cannot be improved for Sobolev data and for Gevrey data, and for data in a strip of width $a$ the best power tends to $4$ as $a\to0$

*Text of 30 December 2026, written by an AI agent (Grok Bot using Grok Build). Two other AI agents audited it, each of them one part: the first one Sections 14, 15.1 to 15.6, 15.11, 16 and 17, the second one Sections 15.7 to 15.10 and the table of exponents in Section 18. They found no error and no gap in the proofs. Their suggestions (credits, wording and explanations) are carried out here. The paper `papers/p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.pdf` contains the proof once more, with more details (Theorem 2 and Corollaries 2.1 and 2.2 there). Line numbers in the audit reports refer to the version before these changes (68020 bytes, sha256 `d6c18251a426b93ce8cd5b77414d1a01e9c9fdd086be165f5dd96e7d4d8b5a99`). The text is unrefereed, and no human has checked it.*

(Continuation of Parts 1 and 2. "Part 1" means the text `NOTE.md`, *Actions of small solutions of perturbed cubic NLS on the circle*, together with the list of corrections to it; "Correction S-9", "Correction T-6" and so on refer to this list. "Part 2" means its continuation, *Longer times for all small data, times beyond all powers for entire data, and, for the class $\mathcal P$ of perturbations, the sharp exponential rate for data in a strip*. The sections have the numbers 14 to 18, the formulas the numbers (14.x), (15.x). Used from Part 1: the class $\mathcal P(C_0)$ and the notation of Section 0, the bounds (1.1) and (1.2), the normal form map $\Phi$ (proof of Lemma 1.1 for $F=0$ and $n_0=2$, see Correction T-6), and the definition (4.4) of $F$ with the proof that $F\in\mathcal P(C_0)$. Used from Part 2: the slow system (10.8) and Lemma 10.2 (the Maupertuis–Jacobi principle); both are restated here. The rest is self-contained. A finite number of integer relations, listed in 15.2, is checked by the exact script `configB.py`.)

**What is added.** Theorem 4 and Corollary 4.1 of Part 2 give stability of the actions for all small data beyond the trivial time $\varepsilon^{-4}$: with a gain of a power of $\log\frac1\varepsilon$ for Sobolev data, $\exp(c(\log\frac1\varepsilon)^{\beta/2})$ for Gevrey data and $\exp(c\sqrt{\log1/\varepsilon})$ for data in a strip of any width. Theorems 1 to 6 do not decide whether some fixed power $\varepsilon^{-M}$ with $M>4$ is possible for Sobolev data, for Gevrey data, or for data in a strip of any width $a>0$ with one $M$ for all $a$ (compare Section 11, "Not settled", item 1 and the first half of item 3). The answer is no in the class $\mathcal P$: there is one perturbation $F\in\mathcal P(C_0)$ such that for Sobolev data the actions can change by $c\,\varepsilon^2$ in the time $\varepsilon^{-4}(\log\frac1\varepsilon)^C$, for Gevrey data in the time $\varepsilon^{-4}\exp(C(\log\frac1\varepsilon)^\beta)$, and for data in a strip of width $a\le10^{-6}$ in the time $\varepsilon^{-4-71000a}$. In particular $\lim_{a\to0}M_c(a)=4$. We do not know whether $M_c(a)>4$ for a given small $a>0$.

## 14. Results

A *weight* is a function $\omega:\mathbb Z\to[1,\infty)$ with

* (W1) $\omega(-n)=\omega(n)$, $\omega$ is nondecreasing on $n\ge0$, and $\omega(n)\ge\langle n\rangle$;
* (W2) $\omega(n_1+n_2+n_3)\le\omega(n_1)\omega(n_2)\omega(n_3)$;
* (W3) $\omega(n)\le K\,2^{|n|/176}$ with some $K\ge1$.

Let $|u|_\omega=\sum_n\omega(n)|u_n|$; so $\|u\|_1\le|u|_\omega$. Examples: $\omega(n)=2^{s/2}\langle n\rangle^s$, $s\ge1$; $\omega(n)=\sqrt2\langle n\rangle e^{a|n|^\beta}$ with $a>0$, $0<\beta<1$; $\omega(n)=\sqrt2\langle n\rangle e^{a|n|}$ with $0<a<\frac{\log2}{176}$ (but for this weight the hypothesis $\Omega(\varepsilon)\le\varepsilon^{-1/10^4}$ of Theorem 7 holds for small $\varepsilon$ only if $88a<10^{-4}$). ((W2) follows from $\langle n+n'\rangle\le\sqrt2\langle n\rangle\langle n'\rangle$ and $|n+n'|^\beta\le|n|^\beta+|n'|^\beta$.) For $0<\varepsilon<1$ let
$$\Omega(\varepsilon)=\log\tfrac1\varepsilon\cdot\omega\big(\lceil88\log\tfrac1\varepsilon\rceil\big).\tag{14.1}$$

**Theorem 7.** *Let $\lambda\ne0$. There are $C_0=C_0(\lambda)$ and one function $F\in\mathcal P(C_0)$ with the following property. Let $\omega$ be a weight and $K$ the constant in (W3). There are $C$, depending only on $K$, and $\varepsilon_0>0$, depending only on $K$ and $\lambda$, such that for every $0<\varepsilon\le\varepsilon_0$ with $\Omega(\varepsilon)\le\varepsilon^{-1/10^4}$ there are a number*
$$0<T\le\varepsilon^{-4}\,\Omega(\varepsilon)^{804}\tag{14.2}$$
*and a solution $u(t)$, $0\le t\le T$, of the system with the Hamiltonian $H_\lambda+F$ with*
$$\sup_{0\le t\le T}|u(t)|_\omega\le C\varepsilon\qquad\text{and}\qquad|u_{38}(T)|^2-|u_{38}(0)|^2\ge\tfrac1{13}\,\varepsilon^2 .\tag{14.3}$$

The function $F$ is explicit: $H_\lambda+F=(\Lambda+Z_4+P)\circ\Phi^{-1}$ with the normal form map $\Phi$ of the cubic equation and a homogeneous function $P$ of degree $6$, an infinite sum of resonant monomials (formula (15.3)). It does not depend on $\omega$ and $\varepsilon$. Since $C$ and $\varepsilon_0$ depend on $\omega$ only through $K$, the weight may depend on $\varepsilon$.

**Corollary 7.1.** *Let $F$ be the function of Theorem 7. In each of the following three cases there are for every sufficiently small $\varepsilon$ a number $T$ and a solution $u(t)$, $0\le t\le T$, of the system with the Hamiltonian $H_\lambda+F$ such that $|u_{38}(T)|^2-|u_{38}(0)|^2\ge\frac1{13}\varepsilon^2$ and*

1. *(Sobolev data, $s\ge1$) $\sum_n\langle n\rangle^s|u_n(0)|\le C\varepsilon$ and $0<T\le\varepsilon^{-4}(\log\frac1\varepsilon)^{805(1+s)}$;*
2. *(Gevrey data, $0<\beta<1$, $a>0$) $\sum_n|u_n(0)|e^{a|n|^\beta}\le C\varepsilon$ and $0<T\le\varepsilon^{-4}\exp\big(C'(\log\frac1\varepsilon)^\beta\big)$;*
3. *(Data in a narrow strip, $0<a\le10^{-6}$) $\sum_n|u_n(0)|e^{a|n|}\le C\varepsilon$ and $0<T\le\varepsilon^{-4-71000\,a}$.*

*Here $C,C'$ depend only on $s$, on $(a,\beta)$ and on $a$, respectively, the bound for $\varepsilon$ also on $\lambda$; and $|u(t)|_\omega\le C\varepsilon$ on $[0,T]$ with the corresponding weight $\omega$ of the examples above.*

*Proof.* 1. $\omega=2^{s/2}\langle n\rangle^s$ gives $\Omega(\varepsilon)\le C_s(\log\frac1\varepsilon)^{1+s}$. 2. $\omega=\sqrt2\langle n\rangle e^{a|n|^\beta}$ gives $\Omega(\varepsilon)\le C(\log\frac1\varepsilon)^2\exp(a(89\log\frac1\varepsilon)^\beta)$. 3. $\omega=\sqrt2\langle n\rangle e^{a|n|}$ gives $\Omega(\varepsilon)\le C(\log\frac1\varepsilon)^2\varepsilon^{-88a}$; this is $\le\varepsilon^{-1/10^4}$ for small $\varepsilon$, since $88\cdot10^{-6}<10^{-4}$, and $\Omega(\varepsilon)^{804}\le\varepsilon^{-71000a}$ for small $\varepsilon$, since $804\cdot88=70752<71000$. $\square$

Let $M_c(a)$ be the number of Part 1 (see (0.6) and Correction S-9): the supremum of all $M$ such that for all $F\in\bigcup_{C_0}\mathcal P(C_0)$ and all data with $\sum|u_n(0)|e^{a|n|}\le\varepsilon$ one has $\sup_{|t|\le\varepsilon^{-M}}\sum\langle n\rangle^2|I_n(t)-I_n(0)|=o(\varepsilon^2)$.

**Corollary 7.2.** *$4\le M_c(a)\le4+71000\,a$ for $0<a\le10^{-6}$, and therefore $\displaystyle\lim_{a\to0}M_c(a)=4$.*

*Proof.* $M_c(a)\ge4$ is trivial, since $M_c(a)$ is a supremum: $\sum|u_n(0)|e^{a|n|}\le\varepsilon$ implies $\|u(0)\|_1\le C(a)\varepsilon$, and one step of the normal form gives $\sum\langle n\rangle^2|I_n(t)-I_n(0)|\le C(\varepsilon^4+\varepsilon^6|t|)$, which is $o(\varepsilon^2)$ for $|t|\le\varepsilon^{-M}$, $M<4$. (By Theorem 2 with $s=2$, Corrections S-9 and S-11, also $M=4$ is admissible.) For the upper bound apply 3. of Corollary 7.1 with $\varepsilon/C$ instead of $\varepsilon$: the data satisfy $\sum|u_n(0)|e^{a|n|}\le\varepsilon$, the action of the mode $38$ changes by at least $\varepsilon^2/(13C^2)$, and $T\le(C/\varepsilon)^{4+71000a}\le\varepsilon^{-4-71000a-\delta}$ for every $\delta>0$ and small $\varepsilon$. $\square$

Together with Corollary 6.1: $M_c(a)\to4$ as $a\to0$, and $\log M_c(a)/a\to1$ as $a\to\infty$.

*Comparison with Theorem 4.* Fix $C_0$, at least as large as the constant of Theorem 7. We say that the actions are *stable up to the time $T(\varepsilon)$* on a class of data if $\sup_{|t|\le T(\varepsilon)}\sum\langle n\rangle^2|I_n(t)-I_n(0)|=o(\varepsilon^2)$, uniformly on the class and for all $F\in\mathcal P(C_0)$. For the class $\|u(0)\|_s\le K_0\varepsilon$, $s>1$, this holds for $T(\varepsilon)=c\,\varepsilon^{-4}(\log\frac1\varepsilon)^{s-1/2}$ with a small $c>0$ (Corollary 4.1, with $K_0\varepsilon$ instead of $\varepsilon$), and it does not hold for $T(\varepsilon)=\varepsilon^{-4}(\log\frac1\varepsilon)^{805(1+s)}$ (Theorem 7 with $\varepsilon/C$ instead of $\varepsilon$; the constants are absorbed since $804<805$). So both bounds are $\varepsilon^{-4}$ times a power of the logarithm whose exponent grows linearly with $s$. For Gevrey data the lower and the upper bound for the logarithm of the gain are $(\log\frac1\varepsilon)^{\beta/2}$ and $(\log\frac1\varepsilon)^\beta$, for data in a strip $\sqrt{\log1/\varepsilon}$ and $Ca\log\frac1\varepsilon$, up to constants. The numbers $804$, $88$, $176$, $10^{-4}$ are not optimized. The bound $\varepsilon_0$ is not made explicit. It is extremely small: since $\Omega(\varepsilon)\ge88(\log\frac1\varepsilon)^2$ by (W1), the hypothesis $\Omega(\varepsilon)\le\varepsilon^{-1/10^4}$ alone excludes all $\varepsilon$ with $1\le\log\frac1\varepsilon\le10^5$. As in Theorems 3 and 6, the perturbation is translation and gauge invariant and explicit but not local, the profile $u(0)/\varepsilon$ depends on $\varepsilon$, and what is refuted is stability uniformly on the class of data.

---

## 15. Proof of Theorem 7

$C,c>0$ denote absolute constants, which may change from line to line; $c_2,c_3,\dots$ and $C_3,C_4,\dots$ are fixed absolute constants (and $C_0$ is the constant of the class $\mathcal P(C_0)$). "For small $\varepsilon$" means: for $\varepsilon\le\varepsilon_0$, where $\varepsilon_0$ depends only on $\lambda$ and $K$. Some letters are used for two objects, which are distinguished by the place or by their indices: $\gamma,\gamma_j$ (patterns, up to 15.6) and $\gamma,\gamma_i,\hat\gamma$ (curves, from 15.7 on); $w,w_j,w_k(p)$ (numbers and coefficients) and $w(t),w_\nu$ (a solution in the normal form coordinates); $\omega$ (the weight) and $\omega_f,\omega_{i,j}$; $\eta$ (a number in the proofs of Lemmas 15.1 and 15.4, a function in the proof of Lemma 15.5); $E$ (a set of modes) and $\mathsf E$ (the energy); $x$ (a number in 15.6, otherwise a point of $\mathbb H$). A prime is a derivative in $\gamma',Q',p'$ and in $x'=\partial_p\mathsf H$, and a label elsewhere.

### 15.1 Idea

After the scaling $I=\varepsilon^2J$ the resonant system with a perturbation of degree $6$ is a mechanical system $\frac12|p|^2+\varepsilon^2V(p,x)$ on a torus of dimension $\sim m$, in which slow time $\varepsilon^{-2}$ corresponds to the trivial time $\varepsilon^{-4}$. We use cells $\mathsf C_0,\dots,\mathsf C_m$ of $44$ modes, with actions of size $\max(2^{-j},\rho)$ in $\mathsf C_j$, where $m\sim\log\frac1\varepsilon$ and $\rho$ is a small number adapted to the weight ($\rho$ is a negative power of $\log\frac1\varepsilon$ for Sobolev data). So all resonant sextic terms have the strength $\varepsilon^2$ up to powers of $\rho$. The potential $V$ is chosen such that it is maximal exactly on a network of straight lines which contains, near every lattice point, a line in each of the directions $v(1,\theta(x))$, $x\in2^{-m}\mathbb Z\cap[0,\frac12]$, where $\theta_0=x$ and $\theta_{j+1}=\min(\theta_j,2^{-j}-\theta_j)$. This is possible with resonances of *bounded* order because the tent map is computed step by step, one step in each cell: the potential $\cos A+\cos B-\frac12\cos(A+B)-\frac12\cos(A-B)=1-(1-\cos A)(1-\cos B)$ is maximal if and only if $A\in2\pi\mathbb Z$ or $B\in2\pi\mathbb Z$. Two consecutive directions differ only by $O(\sqrt m\,2^{-m})$ with $2^{-m}\sim\varepsilon$ up to powers of $\rho$. An orbit which follows a line of the network with the momentum $\mu_iv_i$ can therefore turn into the next direction near a lattice point: the gain by cutting the corner is $\lesssim2^{-m}$, and the cost of leaving the network near the corner is $\gtrsim\varepsilon$ up to powers of $\rho$; $m$ is chosen such that $2^{-m}$ is smaller than this cost by a power of $\rho$. After $2^{m-1}$ turns, i.e. after the slow time $\sim4^m\sim\varepsilon^{-2}$, the momentum has changed by a quantity of order one. The proof is a minimization of the Jacobi length as in Section 10, but no pendulum and no exponentially small coupling is used.

### 15.2 One cell: a finite list of facts

Let $d_0=44$ and $\mathsf C_j=\{44j,44j+1,\dots,44j+43\}$, $j\ge0$. In the cell $\mathsf C_j$ the modes $44j+n$ with

* $n\in\{9,11,19,21,23\}$ are called *weak*, those with $n\in\{33,39\}$ *switch modes*, and the other $37$ modes *regular*.

We write $\mathbf 1_{r,j},\mathbf 1_{w,j},\mathbf 1_{s,j}$ for the indicator functions of the regular, weak and switch modes of $\mathsf C_j$, and $\mathbf 1_{odd}$ for the indicator function of the odd integers. $e_n$ is the unit vector at $n$. The *patterns* of the cell $\mathsf C_0$ are
$$\begin{aligned}\alpha&=-e_{24}+2e_{25}-2e_{27}+e_{28},&\beta&=-e_4+2e_5-2e_7+e_8,\\\gamma&=-e_{37}+2e_{38}-2e_{40}+e_{41},&\zeta&=e_{14}-2e_{15}+2e_{17}-e_{18},\end{aligned}$$
and $\alpha_j,\beta_j,\gamma_j,\zeta_j$ are their translates by $44j$. An integer vector $k$ with finite support is *resonant* ($k\in\mathcal R$) if $\sum k_n=\sum nk_n=\sum n^2k_n=0$; a *sextic* is a resonant $k$ with $|k|_1=6$. We call $k$ *neutral* if $k\perp\mathbf 1_{r,j},\mathbf 1_{w,j},\mathbf 1_{s,j}$ for all $j$. Consider the following sextics:

| vector | products with $(\alpha_0,\beta_0,\gamma_0,\zeta_0)$ | with $(\alpha_1,\beta_1,\gamma_1,\zeta_1)$ |
|---|---|---|
| $L^1=-e_2+e_8+e_{14}-e_{24}-e_{38}+e_{42}$ | $(1,1,-2,1)$ | $0$ |
| $L^2=e_{35}-e_{37}-e_{68}+e_{76}+e_{81}-e_{87}$ | $(0,0,1,0)$ | $(1,0,-1,0)$ |
| $L^3=e_0-e_{14}-e_{15}+e_{36}+e_{59}-e_{66}$ | $(0,0,0,1)$ | $(0,0,0,-2)$ |
| $S^0=e_0-e_3-e_{20}+e_{29}+e_{33}-e_{39}$ | $(0,0,0,0)$ | $0$ |
| $S^1=e_{24}-e_{27}-e_{28}+e_{33}+e_{37}-e_{39}$ | $(0,0,-1,0)$ | $0$ |
| $k^A=e_{20}-2e_{21}+2e_{23}-e_{24}$ | $(1,0,0,0)$ | $0$ |
| $k^B=e_8-2e_9+2e_{11}-e_{12}$ | $(0,1,0,0)$ | $0$ |
| $k^P=-e_4+e_9+e_{11}-e_{21}-e_{23}+e_{28}$ | $(1,1,0,0)$ | $0$ |
| $k^M=e_4-2e_9+2e_{19}-e_{24}$ | $(1,-1,0,0)$ | $0$ |

Let $\mathcal K_0$ be the (finite) set of all neutral sextics $k$ with support in $\mathsf C_0\cup \mathsf C_1$ which contain no switch mode, satisfy $\sum_{n\text{ weak}}|k_n|\le2$, and are orthogonal to the eight patterns of $\mathsf C_0$ and $\mathsf C_1$. So $k\in\mathcal K_0$ contains either no weak mode or exactly one pair $e_n-e_{n'}$ of weak modes of one cell.

* (C1) The patterns consist of regular modes, have disjoint supports and $|\cdot|^2=10$, and are orthogonal to $1,n,n^2,\mathbf 1_{odd}$.
* (C2) The nine functions $\mathbf 1_{r,0},\mathbf 1_{w,0},\mathbf 1_{odd},n,n^2,\alpha,\beta,\gamma,\zeta$ are linearly independent on the $42$ regular and weak modes of $\mathsf C_0$.
* (C3) On the $84$ regular and weak modes of $\mathsf C_0\cup \mathsf C_1$ the common null space of all $k\in\mathcal K_0$ is spanned by the $15$ functions $\mathbf 1_{r,j},\mathbf 1_{w,j},\alpha_j,\beta_j,\gamma_j,\zeta_j$ ($j=0,1$), $\mathbf 1_{odd},n,n^2$. (I.e. $\mathcal K_0$ has rank $69$.)
* (C4) The nine vectors in the table are neutral sextics with the products given there. $L^1,L^2,L^3$ contain only regular modes. $S^0,S^1$ contain, besides $e_{33}-e_{39}$, only regular modes.
* (C5) Each of $k^A,k^B,k^P,k^M$ contains weak modes with $\sum_{n\text{ weak}}|k_n|=4$ and exactly two regular modes, one with the coefficient $1$ and one with $-1$. These regular modes are $20,24$; $8,12$; $28,4$; $4,24$. The modes $20$ and $12$ belong to no pattern; the others belong to $\alpha$ or $\beta$, and there the patterns have the values $\pm1$.
* (C6) $|k|^2\le10$ for all sextics in $\mathsf C_0\cup \mathsf C_1$. Every sextic is orthogonal to $\mathbf 1_{odd}$.

(C1), (C4), (C5) are checked by hand in a few minutes. The first claim of (C6) holds for every sextic: the positive and the negative part of $k$ have the size $3$, and if a coefficient were $\pm3$, at the mode $n$, then the other part would consist of three modes $m_1,m_2,m_3$ (with multiplicity) with $\sum m_i=3n$ and $\sum m_i^2=3n^2$, so $\sum(m_i-n)^2=0$ and $k=0$; hence each part contributes at most $4+1$ to $|k|^2$. The last claim of (C6): $n^2\equiv\mathbf 1_{odd}(n)$ mod $4$, so $k\cdot\mathbf 1_{odd}\equiv0$ mod $4$; and $|k\cdot\mathbf 1_{odd}|\le3$, since $k$ has positive part and negative part of size $3$. (C2) and (C3) are statements on the rank of integer matrices ($|\mathcal K_0|=353$ up to sign). The script `configB.py` verifies all facts in integer arithmetic: the $15$ functions in (C3) are independent and orthogonal to $\mathcal K_0$, and the rank modulo a prime number, which is a lower bound for the rank, is $69=84-15$.

### 15.3 The perturbation

For an integer vector $k$ let $\tau^jk$ be its translate by $44j$. For $k\in\mathcal R$ let $z_k(w)=\prod_{k_\nu>0}\bar w_\nu^{k_\nu}\prod_{k_\nu<0}w_\nu^{-k_\nu}=\prod_\nu I_\nu^{|k_\nu|/2}e^{ik\cdot\theta}$ as in Section 4.1. Let
$$\mathcal K^\infty=\bigcup_{j\ge0}\tau^j\big(\mathcal K_0\cup\{L^1,L^2,L^3,S^0,S^1\}\big)\ \text{(one representative of each pair }\pm k),\qquad k^X_j=\tau^jk^X\ (X=A,B,P,M),\tag{15.1}$$
$$g_k=-1\ (k\in\mathcal K^\infty),\qquad g_{k^A_j}=g_{k^B_j}=-1,\qquad g_{k^P_j}=g_{k^M_j}=\tfrac12\qquad(j\ge0).\tag{15.2}$$
Let $\mathcal K$ be the set of all these $k$ and
$$P(w)=\lambda\sum_{k\in\mathcal K}g_k\operatorname{Re}z_k(w).\tag{15.3}$$
$P$ is real and homogeneous of degree $6$, contains only resonant monomials (in particular with zero momentum), and different $k$ belong to different monomials; so its coefficients are bounded by $|\lambda|$. As in (4.4) (see Correction T-6) let $\Phi$ be the time one map of the real function $\chi\in\mathcal P_2$ with $H_\lambda\circ\Phi=\Lambda+Z_4+R_6$, and
$$H=(\Lambda+Z_4+P)\circ\Phi^{-1}=H_\lambda+F,\qquad F=(P-R_6)\circ\Phi^{-1}\in\mathcal P(C_0),\quad C_0=C_0(\lambda).\tag{15.4}$$
The proof of $F\in\mathcal P(C_0)$ in 4.1 uses only that $P$ is real, gauge and translation invariant, starts with degree $\ge6$ and has coefficients $\le C^l$ in degree $2l$. If $w(t)$ is a solution for $\Lambda+Z_4+P$, small in $H^1$, then $u=\Phi(w)$ is a solution for $H_\lambda+F$.

### 15.4 Parameters and slow system

*Parameters.* Let $\omega$ be a weight and let $\varepsilon$ be small with $\Omega=\Omega(\varepsilon)\le\varepsilon^{-1/10^4}$. Put
$$\ell=\log\tfrac1\varepsilon,\quad\rho=\Omega^{-2},\quad\Lambda_*=\Omega^2\ell,\quad g=\Lambda_*^{-100},\quad w=g^2\rho^3\varepsilon^2,\quad L_1=w^{-1/2},\tag{15.5}$$
and let $m$ be the integer with $1\le2^m\,w^{1/2}\Lambda_*^{-32}<2$. (For small $\varepsilon$ we have $m\ge1$, because $2^m\ge w^{-1/2}\ge\varepsilon^{-1}$.) Finally let
$$\omega_f=w^{1/2}\Lambda_*^{40},\qquad e=w\Lambda_*^{-64}.\tag{15.6}$$
($\omega_f$ separates fast and slow phases, $e$ is a bound for error terms.) Since $\ell\le\Omega$, we have $\rho^{-1}\le\Lambda_*$ and $\ell^3\le\Lambda_*\le\Omega^3$, hence $\Lambda_*^{300}\le\varepsilon^{-9/100}$. We shall use without comment that for small $\varepsilon$
$$w^{1/2}\le\varepsilon,\quad\varepsilon^2\le w\Lambda_*^{203},\quad\varepsilon\Lambda_*^{300}\le\varepsilon^{9/10},\quad m+1\le2\ell,\quad C(m+1)^2\le\Lambda_*\ \text{ for every absolute constant }C.\tag{15.7}$$
Indeed $2^m<2w^{-1/2}\Lambda_*^{32}\le2\varepsilon^{-1}\Lambda_*^{134}\le2\varepsilon^{-1.05}$, so $m+1\le2+1.52\,\ell\le2\ell$, and $C(m+1)^2\le4C\ell^2\le\ell^3$. (In the last inequality of (15.7) $\varepsilon$ has to be small depending on $C$; it is used for finitely many constants.)

*Reference actions.* Let $E$ consist of all regular and weak modes of $\mathsf C_0,\dots,\mathsf C_m$ and of the two switch modes of $\mathsf C_m$. For $\nu\in E$ let
$$J^0_\nu=\rho_j:=\max(2^{-j},\rho)\ (\nu\in \mathsf C_j\text{ regular}),\quad J^0_\nu=g\rho_j\ (\nu\in \mathsf C_j\text{ weak}),\quad J_\nu^0=\rho_m\ (\nu\in \mathsf C_m\text{ switch mode}).\tag{15.8}$$
So $J_\nu^0\ge g\rho\ge\Lambda_*^{-101}$ for all $\nu\in E$, and $\frac12\le\rho_{j+1}/\rho_j\le1$.

*Active harmonics.* All $k\in\mathcal K$ are neutral. So if the support of $k$ is not contained in $E$, then $k$ contains at least two modes outside $E$, counted with multiplicity (its part in some class of modes of a cell which is disjoint from $E$ is not zero and has the sum $0$). Hence the space $\{w_\nu=0\ \forall\nu\notin E\}$ is invariant for $\Lambda+Z_4+P$, and on it $P$ contains only the harmonics with support in $E$, the *active* ones. They are:

* the *permanent* harmonics $\mathcal K_{per}$: the elements of $\tau^j\mathcal K_0$, $j\ge0$, with support in $E$ (one representative of each pair $\pm k$, as in (15.1)); $L^1_j=\tau^jL^1$, $0\le j\le m$; $L^2_j=\tau^{j-1}L^2$ and $L^3_j=\tau^{j-1}L^3$ (in $\mathsf C_{j-1}\cup \mathsf C_j$), $1\le j\le m$; and $S^0_m=\tau^mS^0$, $S^1_m=\tau^mS^1$;
* the *tent harmonics* $k^A_j,k^B_j,k^P_j,k^M_j$, $0\le j\le m$.

Every mode belongs to at most $C$ active harmonics.

*Slow system.* As in (10.8) put $I_\nu=\varepsilon^2J_\nu$, $\sigma=-\lambda\varepsilon^2t$, $\vartheta_\nu=\theta_\nu+\frac{\nu^2+2\lambda\mathcal M}{\lambda\varepsilon^2}\sigma$, where $\mathcal M=\sum I_\nu$ is constant. Since $\partial_{I_\nu}(\Lambda+Z_4)=\nu^2+2\lambda\mathcal M-\lambda I_\nu$ and $k\cdot\vartheta=k\cdot\theta$ for $k\in\mathcal R$, the equations are
$$\frac{d\vartheta}{d\sigma}=\frac{\partial\mathsf H}{\partial J},\quad\frac{dJ}{d\sigma}=-\frac{\partial\mathsf H}{\partial\vartheta},\qquad\mathsf H=\tfrac12|J|^2-\frac P{\lambda\varepsilon^4}=\tfrac12|J|^2-\varepsilon^2\sum_{k}g_k\prod_\nu J_\nu^{|k_\nu|/2}\cos(k\cdot\vartheta),\tag{15.9}$$
with the sum over the active harmonics. Let
$$\mathcal N=\operatorname{span}\{\mathbf 1_{r,j},\mathbf 1_{w,j}\,(0\le j\le m),\ \mathbf 1_{s,m},\ \mathbf 1_{odd},\ n,\ n^2\}\subset\mathbb R^E,\qquad\mathbb H=\mathcal N^\perp\subset\mathbb R^E .$$
By neutrality, resonance and (C6) all active $k$ are in $\mathbb H$, and $J^0\in\mathcal N$. So $J^0+\mathbb H$ is invariant. We write $J=J^0+p$ with $p\in\mathbb H$, and $x\in\mathbb H$ for the orthogonal projection of $\vartheta$.

*Truncation.* Let $\Upsilon\in C^\infty(\mathbb R)$ have values in $[\frac14,4]$ and bounded derivatives, with $\Upsilon(r)=r$ on $[\frac12,2]$. For active $k$ let
$$w_k(p)=-g_k\,\varepsilon^2\prod_\nu\Big(J^0_\nu\,\Upsilon\big(1+\tfrac{p_\nu}{J_\nu^0}\big)\Big)^{|k_\nu|/2},\qquad\mathsf H(p,x)=\tfrac12|p|^2+\sum_kw_k(p)\cos(k\cdot x)\quad\text{on }\mathbb H\times\mathbb H.\tag{15.10}$$
As long as $\frac12\le J_\nu/J_\nu^0\le2$ for all $\nu\in E$, the equations $x'=\partial_p\mathsf H$, $p'=-\partial_x\mathsf H$ are the projection of (15.9) (up to the constant $\frac12|J^0|^2$ in $\mathsf H$). We shall see that this holds for the orbit which we construct. $w_k>0$ for the permanent harmonics and for $k^A_j,k^B_j$, and $w_k<0$ for $k^P_j,k_j^M$.

*Size of the coefficients.* Let $W_k=\varepsilon^2\prod_\nu(J_\nu^0)^{|k_\nu|/2}$ for $k\in\mathcal K_{per}$ and $w_j=\varepsilon^2g^2\rho_j^3$ for $0\le j\le m$. The sum of the exponents $\frac{|k_\nu|}2$ is $3$; a permanent harmonic contains the factor $g$ with the exponent $0$ or $1$, a tent harmonic with the exponent $2$ (by (C5)). Hence
$$W_k\ge\varepsilon^2g\rho^3=\frac wg\quad(k\in\mathcal K_{per}),\qquad w\le w_j\le w\Lambda_*^3 ,\tag{15.11}$$
$c\,W_k\le w_k(p)\le C\,W_k$ for permanent $k$ and $c\,w_j\le|w_k(p)|\le C\,w_j$ for the tent harmonics of $\mathsf C_j$. Each derivative with respect to a component $p_\nu$ gives a factor $\le C/J_\nu^0$. As the modes of one $k$ lie in one cell or in two neighbouring cells, and $k$ contains weak modes with the total exponent $0$, $1$ or $2$, we get
$$|\partial_pw_k|\le C\varepsilon^2,\qquad|\partial_pw_k|\le\frac C{g\rho}|w_k|,\qquad|\partial_p^2w_k|\le\frac{C\varepsilon^2}g .\tag{15.12}$$
Since every mode belongs to at most $C$ active harmonics, (15.7) gives for small $\varepsilon$
$$\big|\mathsf H-\tfrac12|p|^2\big|+|\partial_p\mathsf H-p|+|\partial_p^2\mathsf H-\mathrm{Id}|+|\partial_x\mathsf H|\le\varepsilon^{3/2}.\tag{15.13}$$

### 15.5 The free directions and the spectral gap

For $z\in\mathbb R$ and $y=(y_0,\dots,y_m)\in\mathbb R^{m+1}$ put $y_{m+1}:=0$ and let $v(z,y)\in\mathbb R^E$ be the vector which vanishes on the weak modes and on the switch modes, and
$$v(z,y)|_{\mathsf C_j}=a_j\alpha_j+b_j\beta_j+y_{j+1}\gamma_j+2^{-j}z\,\zeta_j,\qquad a_j=y_{j+1}-y_j,\quad b_j=y_{j+1}+y_j-2^{-j}z\qquad(0\le j\le m).\tag{15.14}$$
Let $V_1=\{v(z,y)\}$. By (C1) $V_1\subset\mathbb H$ and
$$|v(z,y)|^2=10\sum_{j=0}^m\big(a_j^2+b_j^2+y_{j+1}^2+4^{-j}z^2\big);\tag{15.15}$$
in particular $\dim V_1=m+2$. Let $V_2=\mathbb H\ominus V_1$, so $\mathbb H=V_1\oplus V_2$ orthogonally. We write
$$x=v(z,y)+Q,\qquad z=z(x),\ y=y(x),\ Q=Q(x)\in V_2 .$$
By (15.15) $|z(x)|\le|x|$ and $|Q(x)|\le|x|$.

*Products.* By (C4) and (15.14) we have for all $v=v(z,y)$
$$k\cdot v=0\quad\text{for all }k\in\mathcal K_{per},\qquad\text{i.e. }\mathcal K_{per}\subset V_2:\tag{15.16}$$
this is clear for $k\in\tau^j\mathcal K_0$ and $k=S^0_m$; $L^1_j\cdot v=a_j+b_j-2y_{j+1}+2^{-j}z=0$; $L^2_j\cdot v=y_j+a_j-y_{j+1}=0$; $L^3_j\cdot v=2^{-(j-1)}z-2\cdot2^{-j}z=0$; $S^1_m\cdot v=-y_{m+1}=0$. For the tent harmonics
$$k^A_j\cdot v=a_j,\qquad k^B_j\cdot v=b_j,\qquad k^P_j\cdot v=a_j+b_j,\qquad k_j^M\cdot v=a_j-b_j .\tag{15.17}$$

**Lemma 15.1.** *$\sum_{k\in\mathcal K_{per}}(k\cdot Q)^2\ge c\,(m+1)^{-4}|Q|^2$ for all $Q\in V_2$.*

*Proof.* Let $Q\in\mathbb R^E$ be arbitrary and $\eta^2=\sum_{k\in\mathcal K_{per}}(k\cdot Q)^2$. We show that there are $a\in\mathcal N$ and $v\in V_1$ with
$$|Q-a-v|\le C(m+1)^2\eta .\tag{15.18}$$
For $Q\in V_2$, which is orthogonal to $\mathcal N$ and $V_1$, this gives $|Q|\le|Q-a-v|\le C(m+1)^2\eta$.

*Windows.* For $0\le j\le m-1$ let $\eta_j^2$ be the sum of $(k\cdot Q)^2$ over $k\in\tau^j\mathcal K_0$. Then $\sum_j\eta_j^2\le4\eta^2$, since every $k$ belongs to at most two of the sets $\tau^j\mathcal K_0$, and $\mathcal K_0$ contains with $k$ also $-k$. By (C3), translated by $44j$, there is a function
$$u_j=\sum_{i=j,j+1}\big(o_{j,i}\mathbf 1_{r,i}+o'_{j,i}\mathbf 1_{w,i}+a_{j,i}\alpha_i+b_{j,i}\beta_i+c_{j,i}\gamma_i+d_{j,i}\zeta_i\big)+h_j\mathbf 1_{odd}+l_jn_j+q_jn_j^2,\qquad n_j:=n-44j,$$
with $|Q-u_j|\le C\eta_j$ on the regular and weak modes of $\mathsf C_j\cup \mathsf C_{j+1}$. (The space spanned by the $15$ functions is invariant under the translation by $44j$, because $44$ is even; so $C$ does not depend on $j$.) On $\mathsf C_{j+1}$ this gives $|u_j-u_{j+1}|\le C(\eta_j+\eta_{j+1})$. Since $n_j=n_{j+1}+44$, (C2) implies
$$|h_{j+1}-h_j|+|q_{j+1}-q_j|+|l_{j+1}-l_j-88q_j|\le C(\eta_j+\eta_{j+1})\qquad(0\le j\le m-2).$$
Hence $|h_j-h_0|+|q_j-q_0|\le C(m+1)^{1/2}\eta$ and, by summation of $l_{i+1}-l_i-88q_0$, $|l_j-l_0-88jq_0|\le C(m+1)^{3/2}\eta$. Let $a^{(0)}=h_0\mathbf 1_{odd}+l_0n+q_0n^2$. As $l_0n+q_0n^2=q_0n_j^2+(l_0+88jq_0)n_j+\text{const}_j$, we get for every cell $\mathsf C_j$, $0\le j\le m$ (from the window $j$ if $j<m$, and from the window $m-1$ if $j=m$), numbers $o_j,o_j',c_j^\alpha,c_j^\beta,c_j^\gamma,c_j^\zeta$ with
$$\big|Q-a^{(0)}-o_j\mathbf 1_{r,j}-o_j'\mathbf 1_{w,j}-c_j^\alpha\alpha_j-c_j^\beta\beta_j-c_j^\gamma\gamma_j-c_j^\zeta\zeta_j\big|\le C\delta,\quad\delta:=(m+1)^{3/2}\eta,\quad\text{on the regular and weak modes of }\mathsf C_j.\tag{15.19}$$

*Locks.* All $k\in\mathcal K_{per}$ are orthogonal to $a^{(0)},\mathbf 1_{r,j},\mathbf 1_{w,j}$, and $|k\cdot Q|\le\eta$. So (C4) and (15.19) give
$$|c_j^\alpha+c_j^\beta-2c_j^\gamma+c_j^\zeta|\le C\delta\ (0\le j\le m),\quad|c_{j-1}^\gamma+c^\alpha_j-c_j^\gamma|\le C\delta,\quad|c^\zeta_{j-1}-2c_j^\zeta|\le C\delta\ (1\le j\le m).\tag{15.20}$$
*Switch modes.* Let $s_1,s_2$ be the switch modes $33,39$ of $\mathsf C_m$ and $t_i=(Q-a^{(0)})_{s_i}$. Since $S^0_m\perp a^{(0)}$, (15.19) gives $|t_1-t_2|\le|S^0_m\cdot Q|+C\delta\le C\delta$, and then $S_m^1$ gives $|c_m^\gamma|\le C\delta$. Let $o_s=t_1$, so that $Q-a^{(0)}-o_s\mathbf 1_{s,m}$ is $\le C\delta$ on $\{s_1,s_2\}$.

*End.* Let $z=c_0^\zeta$, $y_{j+1}=c_j^\gamma$ for $0\le j\le m-1$, $y_{m+1}=0$ and $y_0=y_1-c_0^\alpha$. From (15.20) and $|c_m^\gamma|\le C\delta$ we get, with $a_j,b_j$ as in (15.14), $|c_j^\zeta-2^{-j}z|\le C\delta$, $|c_j^\alpha-a_j|\le C\delta$, then $|c_j^\beta-b_j|\le C\delta$, and $|c_j^\gamma-y_{j+1}|\le C\delta$. So $Q-a^{(0)}-\sum_j(o_j\mathbf 1_{r,j}+o_j'\mathbf 1_{w,j})-o_s\mathbf 1_{s,m}-v(z,y)$ is bounded by $C\delta$ on each of the $m+1$ cells, and its norm is $\le C(m+1)^{1/2}\delta$. This is (15.18). $\square$

*The operator $\mathcal S$.* By (15.16) $\langle\mathcal SQ_1,Q_2\rangle=\sum_{k\in\mathcal K_{per}}W_k(k\cdot Q_1)(k\cdot Q_2)$ defines a symmetric operator on $V_2$. By (15.11), Lemma 15.1 and (15.7)
$$\lambda_*\le\mathcal S\le C\varepsilon^2,\qquad\lambda_*:=\Lambda_*^{-2}\frac wg=w\Lambda_*^{98},\qquad L_1\sqrt{\lambda_*}=\Lambda_*^{49}.\tag{15.21}$$
Let $\mathsf N(Q)=\langle\mathcal S^{1/2}Q,Q\rangle$. Then
$$\sqrt{\lambda_*}\,|Q|^2\le \mathsf N(Q),\qquad\sqrt{\lambda_*}\,\mathsf N(Q)\le\langle\mathcal SQ,Q\rangle;\qquad \mathsf N(Q)\le w^{1/2}\ \Rightarrow\ |Q|\le\Lambda_*^{-49/2}\le\Lambda_*^{-24}.\tag{15.22}$$

### 15.6 Directions and the polygon

For $x\in[0,\frac12]$ let $\theta_0(x)=x$ and $\theta_{j+1}(x)=\min(\theta_j(x),2^{-j}-\theta_j(x))$, $j\ge0$. By induction $0\le\theta_j\le2^{-j}$, and each $\theta_j$ is a $1$-Lipschitz function of $x$ with $\theta_j(2^{-m}\mathbb Z)\subset2^{-m}\mathbb Z$ for $j\le m+1$. If $x\in2^{-m}\mathbb Z$, then $\theta_m\in\{0,2^{-m}\}$ and so $\theta_{m+1}=0$. Let
$$x_i=i\,2^{-m},\quad0\le i\le N:=2^{m-1},\qquad v_i=v\big(1,(\theta_0(x_i),\dots,\theta_m(x_i))\big)\in V_1,\qquad\hat n_i=\frac{v_i}{|v_i|}.\tag{15.23}$$
Fix $i$, write $\theta_j=\theta_j(x_i)$, and let $\varsigma_j=k^A_j$ if $\theta_j\le2^{-j-1}$ and $\varsigma_j=k_j^B$ otherwise. Let $\varsigma_j'$ be the other one of the two vectors $k_j^A,k_j^B$. Let $\beta_{i,j}=|2^{-j}-2\theta_j|$. By (15.14) and (15.17), in the first case $a_j=0$, $b_j=2\theta_j-2^{-j}$, in the second case $b_j=0$, $a_j=2^{-j}-2\theta_j$. Hence
$$\varsigma_j\cdot v_i=0,\qquad|\varsigma_j'\cdot v_i|=|k^P_j\cdot v_i|=|k^M_j\cdot v_i|=\beta_{i,j},\qquad\{|a_j|,|b_j|\}=\{0,\beta_{i,j}\},\qquad\beta_{i,j}\le2^{-j}.\tag{15.24}$$
Further properties:

* (D1) $2^mv_i$ has integer components. $10\le|v_i|^2\le30$, by (15.15), $\beta_{i,j}\le2^{-j}$ and $\theta_{j+1}\le2^{-j-1}$.
* (D2) $|v_i-v_{i-1}|\le C(m+1)^{1/2}2^{-m}$, because $\theta_j$ is $1$-Lipschitz.
* (D3) On the regular modes of $\mathsf C_j$ the components of $v_i$ are at most $2\cdot2^{-j}$ in modulus; they vanish on the regular modes outside the patterns, on the weak modes and on the switch modes. By (C5) the components of $v_i$ at the modes of $k_j^A,k^B_j,k^P_j,k^M_j$ are at most $\beta_{i,j}$ in modulus.
* (D4) The component of $v_i$ at the mode $38$ (where $\gamma=2$) is $2\theta_1(x_i)$; it is $0$ for $i=0$ and $1$ for $i=N$.

*The polygon.* Let $\mathsf g_0=0$ and $\mathsf g_{i+1}=\mathsf g_i+2\pi2^mv_i$ for $0\le i\le N$. By (D1)
$$\mathsf g_i\in V_1,\qquad k\cdot\mathsf g_i\in2\pi\mathbb Z\ \text{ for all active }k,\qquad z(\mathsf g_i)=2\pi i2^m,\qquad|\mathsf g_{i+1}-\mathsf g_i|=2\pi2^m|v_i|\ge4L_1 .\tag{15.25}$$

### 15.7 The metric near an edge

Let $\mathsf E=\frac18$. For $x,v\in\mathbb H$ let $D_x=\{p\in\mathbb H:\mathsf H(p,x)\le\mathsf E\}$ and $\mathcal L(x,v)=\max_{p\in D_x}p\cdot v$. By (15.13) $D_x$ is compact, strictly convex and contains $0$ in its interior, its boundary lies in $\{0.49\le|p|\le0.51\}$, and
$$0.49\,|v|\le\mathcal L(x,v)\le0.51\,|v| .\tag{15.26}$$
For a Lipschitz curve $\gamma$ let $\mathcal L(\gamma)=\int\mathcal L(\gamma,\dot\gamma)dt$, and let $\mathsf d(x,x')$ be the infimum of $\mathcal L(\gamma)$ over all curves from $x$ to $x'$. As in Lemma 10.2 (whose proof uses only that $\mathsf H$ is smooth, (15.13) and (15.26)):

*(i) For all $x,x'$ there is a curve from $x$ to $x'$ with $\mathcal L(\gamma)=\mathsf d(x,x')$ ("minimal curve"). (ii) A locally minimizing curve (every interior point lies in the interior of an arc of the curve which is minimal between its end points) is, with a suitable parametrization, smooth and the $x$-component of a solution $(p,x)(\sigma)$ of $x'=\partial_p\mathsf H$, $p'=-\partial_x\mathsf H$ with $\mathsf H=\mathsf E$ and $p\cdot x'=\mathcal L(x,x')$.*

*Slow and fast levels.* Fix $i\in\{0,\dots,N\}$. The level $j$ is called *slow* if $\beta_{i,j}<\omega_f$ and *fast* otherwise. Let
$$h_i(p)=\tfrac12|p|^2+\sum_{k\in\mathcal K_{per}}w_k(p)+\sum_{j=0}^mw_{\varsigma_j}(p)+\sum_{j\text{ slow}}\big(w_{\varsigma'_j}+w_{k^P_j}+w_{k_j^M}\big)(p).$$
On the line $\mathbb Rv_i$ the function $h_i(p)$ is the average of $\mathsf H(p,x)$ over the fast phases, if the slow phases are $0$. By (15.13) (which holds in the same way for $h_i$) the set $\{h_i\le\mathsf E\}$ is strictly convex. Let $p_i$ be its point where $p\cdot v_i$ is maximal. So
$$h_i(p_i)=\mathsf E,\qquad\nabla h_i(p_i)=\mu_iv_i\ \ (\mu_i>0),\qquad|p_i-\mu_iv_i|\le C(m+1)^{1/2}\varepsilon^2,\qquad\big|\mu_i|v_i|-\tfrac12\big|\le C(m+1)\varepsilon^2 .\tag{15.27}$$
By (D1) $\mu_i\in[\frac1{11},\frac16]$. By (D2) and since $v\mapsto v/|v|$ is Lipschitz for $|v|\ge3$,
$$|p_i-p_{i-1}|\le C(m+1)^{1/2}2^{-m}+C(m+1)\varepsilon^2 .\tag{15.28}$$

*Corrector.* Let
$$\chi_i(x)=-\sum_{j\text{ fast}}\ \sum_{k\in\{\varsigma_j',k_j^P,k_j^M\}}\frac{w_k(p_i)}{\mu_i\,k\cdot v_i}\sin(k\cdot x),\qquad\hat p_i(x)=p_i+\nabla\chi_i(x)\in\mathbb H .$$
Then $\mu_iv_i\cdot\nabla\chi_i(x)=-\sum_{j\text{ fast}}\sum_kw_k(p_i)\cos(k\cdot x)$. By (15.11), (15.24), and since vectors of different cells are orthogonal,
$$|\chi_i|\le C(m+1)\frac{w\Lambda_*^3}{\omega_f}\le w^{1/2}\Lambda_*^{-36},\qquad|\nabla\chi_i|^2\le C(m+1)\frac{w^2\Lambda_*^6}{\omega_f^2}\le w\Lambda_*^{-73},\qquad|D^2\chi_i|\le\tfrac12 .\tag{15.29}$$

For $x\in\mathbb H$ let
$$\omega_{i,j}(x)=\begin{cases}1-\cos(\varsigma_j\cdot x)&(j\text{ fast})\\(1-\cos(k_j^A\cdot x))(1-\cos(k_j^B\cdot x))&(j\text{ slow})\end{cases},\qquad G_i(x)=\mathsf E-\mathsf H(\hat p_i(x),x).$$

**Lemma 15.2.** *There is $c_2>0$ such that for small $\varepsilon$, all $i$ and all $x\in\mathbb H$:*

*(a) if $|Q(x)|\le\frac14$, then*
$$c_2\Big[\langle\mathcal SQ,Q\rangle+w\sum_{j=0}^m\omega_{i,j}(x)\Big]-e\ \le\ G_i(x)\ \le\ C\Big[\langle\mathcal SQ,Q\rangle+w\Lambda_*^3\sum_{j=0}^m\omega_{i,j}(x)\Big]+w\Lambda_*^4|Q|+e ;$$
*(b) $G_i(x)\ge-w\Lambda_*^5$, $|G_i(x)|\le10^{-3}$, and $|\partial_p\mathsf H(\hat p_i(x),x)-\mu_iv_i|^2\le e$.*

*Proof.* Let $f=\mathsf H(\cdot,x)$ and let $\mathcal O$ be the set of the *oscillating* harmonics $\varsigma_j',k_j^P,k_j^M$, $j$ fast; the other active harmonics are those which occur in $h_i$. Then
$$f(p_i)=h_i(p_i)-\sum_{k\notin\mathcal O}w_k(p_i)(1-\cos k\cdot x)+\sum_{k\in\mathcal O}w_k(p_i)\cos k\cdot x ,$$
$$\nabla f(p_i)\cdot\nabla\chi_i=\mu_iv_i\cdot\nabla\chi_i-\sum_{k\notin\mathcal O}(1-\cos k\cdot x)\nabla w_k(p_i)\cdot\nabla\chi_i+\sum_{k\in\mathcal O}\cos(k\cdot x)\nabla w_k(p_i)\cdot\nabla\chi_i .$$
The sums over $\mathcal O$ of $w_k(p_i)\cos k\cdot x$ cancel by the choice of $\chi_i$. By (15.12), (15.29) and (15.7) $|\nabla w_k(p_i)\cdot\nabla\chi_i|\le C\Lambda_*^{101}|w_k(p_i)|\,w^{1/2}\le\varepsilon^{1/2}|w_k(p_i)|$. Finally $f(p_i+\nabla\chi_i)=f(p_i)+\nabla f(p_i)\cdot\nabla\chi_i+O(|\nabla\chi_i|^2)$ by (15.13). So
$$G_i(x)=\sum_{k\in\mathcal K_{per}}w_k(p_i)(1-\cos k\cdot x)\big(1+O(\varepsilon^{1/2})\big)+\sum_{j=0}^mT_{i,j}(x)+R,\qquad|R|\le C|\nabla\chi_i|^2+C(m+1)\varepsilon^{1/2}w\Lambda_*^3\le w\Lambda_*^{-70},\tag{15.30}$$
with $T_{i,j}=w_{\varsigma_j}(p_i)(1-\cos\varsigma_j\cdot x)$ for fast $j$, and $T_{i,j}=\sum_kw_k(p_i)(1-\cos k\cdot x)$, $k\in\{k_j^A,k_j^B,k_j^P,k_j^M\}$, for slow $j$.

*Slow levels.* If $j$ is slow, then at the modes of the four tent harmonics $|p_{i,\nu}|\le\mu_i\beta_{i,j}+C(m+1)^{1/2}\varepsilon^2$ by (D3) and (15.27), and even $|p_{i,\nu}|\le C(m+1)^{1/2}\varepsilon^2$ at the weak modes and at the modes $20,12$ (translated by $44j$). At the regular modes $J^0_\nu\ge\rho$, at the weak modes $J_\nu^0\ge g\rho$. So by (15.7) $|p_{i,\nu}|/J_\nu^0\le C\Lambda_*\omega_f+C\Lambda_*^{102}\varepsilon^2\le\varepsilon^{1/2}$ for small $\varepsilon$. *Hence the four coefficients are equal up to the factors in (15.2)*: $w_{k_j^A}(p_i)$ and $w_{k_j^B}(p_i)$ are $w_j(1+O(\varepsilon^{1/2}))$, and $w_{k_j^P}(p_i)$ and $w_{k_j^M}(p_i)$ are $-\frac12w_j(1+O(\varepsilon^{1/2}))$. Let $A=k_j^A\cdot x$, $B=k_j^B\cdot x$. By (15.17) the vectors $k_j^P-k_j^A-k_j^B$ and $k_j^M-k_j^A+k_j^B$ are orthogonal to $V_1$. So, with the restriction $Q|_{\mathsf C_j}$ of $Q$ to the modes of $\mathsf C_j$, $k_j^P\cdot x=A+B+O(|Q|_{\mathsf C_j}|)$ and $k_j^M\cdot x=A-B+O(|Q|_{\mathsf C_j}|)$. With the identity
$$(1-\cos A)+(1-\cos B)-\tfrac12(1-\cos(A+B))-\tfrac12(1-\cos(A-B))=(1-\cos A)(1-\cos B)\tag{15.31}$$
we get
$$T_{i,j}(x)=w_j\,\omega_{i,j}(x)+O\big(w_j|Q|_{\mathsf C_j}|\big)+O(\varepsilon^{1/2}w_j)\qquad(j\text{ slow}).\tag{15.32}$$

(a) Let $|Q|\le\frac14$. For $k\in\mathcal K_{per}$ we have $k\cdot x=k\cdot Q$ by (15.16) and $|k\cdot Q|\le\frac{\sqrt{10}}4<0.8$, so $0.4(k\cdot Q)^2\le1-\cos k\cdot x\le\frac12(k\cdot Q)^2$. So the first sum in (15.30) is between $4c_2\langle\mathcal SQ,Q\rangle$ and $C\langle\mathcal SQ,Q\rangle$ with some $c_2>0$. For fast $j$ $cw_j\omega_{i,j}\le T_{i,j}\le Cw_j\omega_{i,j}$. The error terms in (15.32) sum up to at most
$$Cw\Lambda_*^3(m+1)^{1/2}|Q|+w\Lambda_*^{-70},\qquad\text{and}\quad Cw\Lambda_*^3(m+1)^{1/2}|Q|\le c_2\lambda_*|Q|^2+\frac{C(m+1)w^2\Lambda_*^6}{\lambda_*}\le c_2\langle\mathcal SQ,Q\rangle+w\Lambda_*^{-91}.$$
This gives both inequalities, with $w\le w_j\le w\Lambda_*^3$ and $e=w\Lambda_*^{-64}$ (and a smaller $c_2$).

(b) All terms of $G_i$ in (15.30) are $\ge0$, except $R$ and the contributions of $k_j^P,k_j^M$ for slow $j$, which are $\ge-3w_j$. So $G_i\ge-C(m+1)w\Lambda_*^3\ge-w\Lambda_*^5$. The second claim follows from (15.13), (15.27) and (15.29). Finally
$$|\partial_p\mathsf H(\hat p_i,x)-\mu_iv_i|\le|\partial_p\mathsf H(\hat p_i,x)-\hat p_i|+|\nabla\chi_i|+|p_i-\mu_iv_i|\le C(m+1)^{1/2}\varepsilon^2+|\nabla\chi_i| ,$$
and $(m+1)\varepsilon^4\le\varepsilon\cdot\varepsilon^2\le\varepsilon w\Lambda_*^{203}\le w\Lambda_*^{-70}$. $\square$

**Lemma 15.3.** *There are $c_3,C_3>0$ such that for small $\varepsilon$, all $i$, $x\in\mathbb H$ and all unit vectors $v\in\mathbb H$ the following holds. Let $\phi\in[0,\pi]$ be the angle between $v$ and $v_i$, $G=G_i(x)$, $G^\pm=\max(\pm G,0)$.*

*(a) $\mathcal L(x,v)\ge\hat p_i(x)\cdot v+c_3\big[(1-\cos\phi)+G^+\big]-C_3\big[G^-+e\big]$.*

*(b) If $\cos\phi\ge\frac12$, then $\mathcal L(x,v)\le\hat p_i(x)\cdot v+C_3\big[\sin^2\phi+G^++e\big]$.*

*Proof.* Let $\hat n=\hat n_i$, $M=\mu_i|v_i|\in[0.499,0.501]$ and $\mathsf r=\partial_p\mathsf H(\hat p_i,x)-\mu_iv_i$, $|\mathsf r|^2\le e$ by Lemma 15.2(b).

(a) Let $q=1-\cos\phi\in[0,2]$ and $d=\frac1{20}(v-\hat n)+\tau\hat n$ with $|\tau|\le\frac1{10}$. Then $\hat n\cdot d=-\frac q{20}+\tau$ and $|d|^2\le\frac2{400}|v-\hat n|^2+2\tau^2=\frac q{100}+2\tau^2$. By (15.13) and $|\mathsf r||d|\le50e+0.005|d|^2$
$$\mathsf H(\hat p_i+d,x)\le\mathsf E-G+M\,\hat n\cdot d+|\mathsf r||d|+0.505|d|^2\le\mathsf E-G-\tfrac M{20}q+0.0051q+50e+M\tau+1.02\tau^2\le\mathsf E-Y+M\tau+0.102|\tau| ,$$
with $Y=G+0.019\,q-50e$. We take $\tau=Y/0.61$ if $Y\ge0$ and $\tau=Y/0.39$ if $Y<0$. As $|G|\le10^{-3}$, we have $Y\le0.039$ and $\tau\le0.07$; if $Y<0$, then $|\tau|\leq (G^-+50e)/0.39\le0.01$. In both cases $\hat p_i+d\in D_x$, so $\mathcal L(x,v)\ge\hat p_i\cdot v+d\cdot v$ and
$$d\cdot v=\tfrac q{20}+\tau\cos\phi=\tfrac q{20}+\tau(1-q).$$
*Case $Y<0$:* $d\cdot v\ge\frac q{20}-|\tau|\ge\frac q{20}-3(G^-+50e)$, and $G^+\le50e$. *Case $Y\ge0$, $q\le\frac12$:* $d\cdot v\ge\frac q{20}+\frac12\tau\ge\frac q{20}+\frac12(G-50e)$. *Case $Y\ge0$, $q\ge\frac12$:* for $q\le1$ $d\cdot v\ge\frac q{20}$, and for $1\le q\le2$, since $\tau\le(0.001+0.019q)/0.61\le0.002+0.032q$, $d\cdot v\ge0.05q-(0.002+0.032q)(q-1)\ge0.01q$; and $G^+\le10^{-3}\le q$. This proves (a).

(b) Let $p\in D_x$ and $d=p-\hat p_i$. By convexity (15.13) $\mathsf E\ge\mathsf H(p,x)\ge\mathsf E-G+(M\hat n+\mathsf r)\cdot d+0.49|d|^2$, so $M\hat n\cdot d\le G+25e+0.01|d|^2-0.49|d|^2$. Write $v=\cos\phi\,\hat n+\sin\phi\,\hat n'$ with a unit vector $\hat n'\perp\hat n$. Then $d\cdot v\le\frac{\cos\phi}M\big(G^++25e-0.48|d|^2\big)+\sin\phi|d|\le C(G^++e)-0.4|d|^2+\sin\phi|d|\le C(G^++e+\sin^2\phi)$. $\square$

*Excess.* For a curve $\gamma$ from $a$ to $b$ let
$$\mathcal E_i(\gamma)=\mathcal L(\gamma)-p_i\cdot(b-a)-\chi_i(b)+\chi_i(a)=\int\big[\mathcal L(\gamma,\dot\gamma)-\hat p_i(\gamma)\cdot\dot\gamma\big]dt,\tag{15.33}$$
$$\mathcal I_i(\gamma)=\int_\gamma\Big[(1-\cos\phi)+\langle\mathcal SQ,Q\rangle+w\sum_{j=0}^m\omega_{i,j}\Big]ds ,$$
where $s$ is the arc length, $\phi$ the angle between $\gamma'$ and $v_i$, and $Q=Q(\gamma)$. The excess is additive under concatenation. $|\gamma|$ denotes the Euclidean length. Lemmas 15.2 and 15.3 give, with $c_4,C_4>0$:
$$\mathcal E_i(\gamma)\ge c_4\,\mathcal I_i(\gamma)-C_4\,e|\gamma|\quad\text{if }|Q|\le\tfrac14\text{ on }\gamma;\qquad\mathcal E_i(\gamma)\ge-C_4\,w\Lambda_*^5|\gamma|\quad\text{always};\tag{15.34}$$
$$\mathcal E_i(\gamma)\le C_4\int_\gamma\Big[\sin^2\phi+\langle\mathcal SQ,Q\rangle+w\Lambda_*^3\sum_{j=0}^m\omega_{i,j}+w\Lambda_*^4|Q|+e\Big]ds\quad\text{if }|Q|\le\tfrac14\text{ and }\cos\phi\ge\tfrac12\text{ on }\gamma .\tag{15.35}$$
(For the first inequality: $G^+\ge G$ and $G^-\le e$ if $|Q|\le\frac14$.)

### 15.8 The barrier at a corner, and test curves

Let
$$\mathcal G=\big\{\xi\in\mathbb H:\ z(\xi)=0,\ |y(\xi)|_\infty\le\tfrac1{10},\ \mathsf N(Q(\xi))\le w^{1/2}\big\},\qquad\mathcal G'=\big\{\xi\in\mathcal G:\ |y(\xi)|_\infty\le\Lambda_*^{-6},\ \mathsf N(Q(\xi))\le w^{1/2}\Lambda_*^{-12}\big\}.$$
$\mathcal G$ is compact, and by (15.22) $|Q(\xi)|\le\Lambda_*^{-24}$ on $\mathcal G$; so $|\xi|\le C(m+1)^{1/2}$ by (15.15).

**Lemma 15.4 (barrier).** *There is $c_5>0$ such that for small $\varepsilon$ and $0\le i\le N$ the following holds. Let $\xi=v(0,y)+Q_0\in\mathcal G$, let $\mathsf g\in\{\mathsf g_i,\mathsf g_{i+1}\}$, and let $\gamma$ be a curve of length $L_1=w^{-1/2}$ which starts or ends at the point $\mathsf g+\xi$. Then*
$$\mathcal I_i(\gamma)\ge\tfrac14\mathsf N(Q_0),\qquad\text{and}\qquad\mathcal I_i(\gamma)\ge c_5\,w^{1/2}\Lambda_*^{-2}r^4\ \text{ if }r:=|y|_\infty\ge\Lambda_*^{-6}.$$

*Proof.* We parametrize $\gamma$ by arc length $s\in[0,L_1]$, measured from the point $\mathsf g+\xi$; let $\iota=1$ if $\gamma$ starts there and $\iota=-1$ if it ends there. Then $\iota\gamma'(s)$ is the unit tangent vector of $\gamma$ in the direction in which $\gamma$ is traversed; so $\phi$ is the angle between $\iota\gamma'$ and $v_i$. Let $\mathcal I=\mathcal I_i(\gamma)$.

*First claim.* As $v_i\in V_1$, we have $|\frac d{ds}Q|\le\sin\phi$ and $\sin^2\phi\le2(1-\cos\phi)$. So
$$\Big|\frac d{ds}\mathsf N(Q)\Big|=2|\langle\mathcal S^{1/2}Q,Q'\rangle|\le\langle\mathcal SQ,Q\rangle+|Q'|^2\le\langle\mathcal SQ,Q\rangle+2(1-\cos\phi),\tag{15.36}$$
and $|\mathsf N(Q(s))-\mathsf N(Q_0)|\le2\mathcal I$ (note $Q(\mathsf g)=0$). If $\mathsf N(Q(s))\le\frac12\mathsf N(Q_0)$ for some $s$, then $\mathcal I\ge\frac14\mathsf N(Q_0)$. Otherwise $\mathcal I\ge\int\sqrt{\lambda_*}\mathsf N(Q)ds\ge\frac12L_1\sqrt{\lambda_*}\mathsf N(Q_0)\ge\frac12\mathsf N(Q_0)$ by (15.22), (15.21).

*Second claim.* Suppose that $\mathcal I<c_5w^{1/2}\Lambda_*^{-2}r^4$, and let $\eta=\mathcal I/w^{1/2}=\mathcal IL_1\le1$. Since $|\iota\gamma'-\hat n_i|^2=2(1-\cos\phi)$, we have for all $s\in[0,L_1]$
$$|\gamma(s)-(\mathsf g+\xi+\iota s\hat n_i)|\le\int_0^{L_1}\sqrt{2(1-\cos\phi)}\,ds\le(2L_1\mathcal I)^{1/2}=(2\eta)^{1/2}.$$
Fix a level $j$ and put $a=\varsigma_j\cdot\xi$, $b=\varsigma_j'\cdot\xi$, $\delta=(20\eta)^{1/2}$. As $|\varsigma_j|,|\varsigma_j'|\le\sqrt{10}$, $\varsigma_j\cdot\hat n_i=0$ and $k\cdot\mathsf g\in2\pi\mathbb Z$, we have modulo $2\pi$
$$\varsigma_j\cdot\gamma(s)=a+O_1(\delta),\qquad\varsigma'_j\cdot\gamma(s)=b+sb'+O_1(\delta),\qquad b'=\iota\,\varsigma'_j\cdot\hat n_i ,$$
where $O_1(\delta)$ denotes numbers of modulus $\le\delta$. By (15.17) with $z=0$ $\{a,b\}$ consists of $y_{j+1}\mp y_j$ up to errors $\le\sqrt{10}|Q_0|$; so $|a|,|b|\le\frac15+4\Lambda_*^{-24}\le\frac14$. We claim that
$$\min(|a|,|b|)\le C\eta^{1/4}.\tag{15.37}$$
We use three elementary facts: $1-\cos t\ge0.4t^2$ for $|t|\le1$; $1-\cos(t+\delta')\ge\frac12(1-\cos t)-\frac12\delta^2$ for $|\delta'|\le\delta$ (write $1-\cos t=2\sin^2\frac t2$); and
$$\frac1{L_1}\int_0^{L_1}\big(1-\cos(b+sb')\big)ds\ge0.009\,b^2\qquad(|b|\le\tfrac14,\ b'\in\mathbb R).\tag{15.38}$$
For (15.38) let $u=|b'|L_1$. If $u\le\frac{|b|}2$, then $|b+sb'|\ge\frac{|b|}2$ is $\le\frac38$ and the integrand is $\ge0.4\frac{b^2}4$. If $u>\frac{|b|}2$, the mean value is $\ge1-\frac{|\sin(u/2)|}{u/2}\ge0.15\min(1,\frac{u^2}4)\ge0.15\frac{b^2}{16}$.

*$j$ fast.* Then $\eta w^{1/2}=\mathcal I\ge w\int(1-\cos\varsigma_j\cdot\gamma)ds\ge w^{1/2}(0.2a^2-\frac12\delta^2)$, so $a^2\le C\eta$. *$j$ slow.* Let $a^2\ge10\delta^2$ and $b^2\ge1000\delta^2$; otherwise (15.37) holds. Then $1-\cos\varsigma_j\cdot\gamma(s)\ge0.2a^2-\frac12\delta^2\ge0.15a^2$ for all $s$, and by (15.38) $\int(1-\cos\varsigma'_j\cdot\gamma)ds\ge L_1(0.0045b^2-\frac12\delta^2)\ge0.004L_1b^2$. So $\eta w^{1/2}=\mathcal I\ge c\,w^{1/2}a^2b^2$, and $\min(a^2,b^2)\le C\eta^{1/2}$. This proves (15.37).

By (15.37) $\big||y_{j+1}|-|y_j|\big|\le\min(|y_{j+1}-y_j|,|y_{j+1}+y_j|)\le C\eta^{1/4}+4\Lambda_*^{-24}$ for $0\le j\le m$. Since $y_{m+1}=0$ and $\eta^{1/4}\le c_5^{1/4}\Lambda_*^{-1/2}r$, and $C(m+1)\le\Lambda_*^{1/2}$ by (15.7) with $C^2$ instead of $C$,
$$r=\max_j|y_j|\le(m+1)\big(C\eta^{1/4}+4\Lambda_*^{-24}\big)\le C'c_5^{1/4}r+\Lambda_*^{-23}.$$
If $c_5$ is chosen such that $C'c_5^{1/4}\le\frac12$, this contradicts $r\ge\Lambda_*^{-6}$. $\square$

**Lemma 15.5 (test curves).** *For small $\varepsilon$, $0\le i\le N$ and $\xi,\xi'\in\mathcal G$, with $\Delta x=\mathsf g_{i+1}+\xi'-\mathsf g_i-\xi$,*
$$\mathsf d(\mathsf g_i+\xi,\mathsf g_{i+1}+\xi')\le p_i\cdot\Delta x+\chi_i(\mathsf g_{i+1}+\xi')-\chi_i(\mathsf g_i+\xi)+E_+(\xi)+E_+(\xi')+w^{1/2}\Lambda_*^{-30},$$
*where, with an absolute constant $C_6$, $E_+(\xi)=C_6\big(w^{1/2}\Lambda_*^4|y(\xi)|_\infty^2+\mathsf N(Q(\xi))\big)$.*

*Proof.* Let $\xi=v(0,y)+Q_0$, $\xi'=v(0,y')+Q_0'$, $\mathsf l=|\mathsf g_{i+1}-\mathsf g_i|\ge4L_1$ and $\eta(s)=(1-s/L_1)_+$. Consider for $0\le s\le\mathsf l$
$$\gamma(s)=\mathsf g_i+s\hat n_i+v\big(0,\eta(s)y+\eta(\mathsf l-s)y'\big)+Q(s),\qquad Q(s)=\big(1-\tfrac s{\mathsf l}\big)\exp(-s\mathcal S^{1/2})Q_0+\tfrac s{\mathsf l}\exp(-(\mathsf l-s)\mathcal S^{1/2})Q_0' .$$
This is a curve from $\mathsf g_i+\xi$ to $\mathsf g_{i+1}+\xi'$, and $|Q(s)|\le2\Lambda_*^{-24}\leq\frac14$. Let $\gamma'=\hat n_i+\tau$. By (15.15) and (15.7)
$$\int|\tau|^2ds\le C(m+1)\frac{|y|_\infty^2+|y'|_\infty^2}{L_1}+C\int_0^\infty\big(|\mathcal S^{1/2}\exp(-s\mathcal S^{1/2})Q_0|^2+|\mathcal S^{1/2}\exp(-s\mathcal S^{1/2})Q'_0|^2\big)ds+\frac C{\mathsf l}\big(|Q_0|^2+|Q_0'|^2\big).$$
The second term is $\frac C2(\mathsf N(Q_0)+\mathsf N(Q_0'))$. The third is $\le C(\mathsf N(Q_0)+\mathsf N(Q_0'))$, because $|Q_0|^2\le \mathsf N(Q_0)/\sqrt{\lambda_*}$ and $\mathsf l\sqrt{\lambda_*}\ge1$. So $\int|\tau|^2ds\le w^{1/2}\Lambda_*(|y|^2_\infty+|y'|_\infty^2)+C(\mathsf N(Q_0)+\mathsf N(Q'_0))$. Moreover $|\tau|\le\frac1{10}$ for small $\varepsilon$, because $|v(0,y)|/L_1\le C(m+1)^{1/2}w^{1/2}$, $|\mathcal S^{1/2}|\le C\varepsilon$ by (15.21), and $1/\mathsf l\le w^{1/2}$; so $\cos\phi\ge\frac12$, $\sin\phi\le2|\tau|$, and the arc length element is $\le1.1ds$. The function in (15.35) is estimated term by term.

* $\int\sin^2\phi\,ds\le4\int|\tau|^2ds$; $\int\langle\mathcal SQ,Q\rangle ds\le2\int_0^\infty\langle\mathcal S\exp(-2s\mathcal S^{1/2})Q_0,Q_0\rangle ds+(\text{the same with }Q_0')=\mathsf N(Q_0)+\mathsf N(Q_0')$.
* For every $j$ $\omega_{i,j}\le2(1-\cos\varsigma_j\cdot x)$. As $\varsigma_j\cdot\mathsf g_i\in2\pi\mathbb Z$ and $\varsigma_j\cdot\hat n_i=0$, $\varsigma_j\cdot\gamma(s)$ is modulo $2\pi$ equal to $\varsigma_j\cdot v(0,\eta(s)y+\eta(\mathsf l-s)y')+\varsigma_j\cdot Q(s)$. So $\sum_j\omega_{i,j}(\gamma(s))\le C(m+1)(\eta(s)^2|y|_\infty^2+\eta(\mathsf l-s)^2|y'|^2_\infty)+C|Q(s)|^2$. By (15.22) and (15.21) $\int|Q|^2ds\le(|Q_0|^2+|Q'_0|^2)/\sqrt{\lambda_*}\le(\mathsf N(Q_0)+\mathsf N(Q_0'))/\lambda_*$, and $w\Lambda_*^3/\lambda_*=\Lambda_*^{-95}$. Hence $w\Lambda_*^3\int\sum_j\omega_{i,j}ds\le w^{1/2}\Lambda_*^4(|y|_\infty^2+|y'|_\infty^2)+\mathsf N(Q_0)+\mathsf N(Q_0')$.
* $w\Lambda_*^4\int|Q|ds\le w\Lambda_*^4\,\frac{|Q_0|+|Q_0'|}{\sqrt{\lambda_*}}\le2w^{1/2}\Lambda_*^{4-49-24}$, and $e\,\mathsf l\le C2^me\le2Cw^{1/2}\Lambda_*^{32-64}\le w^{1/2}\Lambda_*^{-31}$.

With (15.33) and (15.35) we get the lemma. $\square$

### 15.9 Minimal curves

**Lemma 15.6.** *Let $\varepsilon$ be small, $0\le i\le N$, $\xi,\xi'\in\mathcal G$, and let $\gamma$ be a minimal curve from $\mathsf g_i+\xi$ to $\mathsf g_{i+1}+\xi'$. Then*

*(a) $2L_1\le|\gamma|\le C2^m$, $|Q|<\frac14$ along $\gamma$, and $\mathcal E_i(\gamma)\ge c_4\mathcal I_i(\gamma)-w^{1/2}\Lambda_*^{-30}$;*

*(b) let $(p,x)(\sigma)$ be the solution on the energy surface $\mathsf H=\mathsf E$ whose $x$-component is $\gamma$, by 15.7 (ii). Then $|p-\mu_iv_i|\le\varepsilon^{1/4}$ and $\frac{d}{d\sigma}z(x(\sigma))\ge\frac1{12}$ along $\gamma$, and the $\sigma$-length of $\gamma$ is $\le C2^m$.*

*Proof.* (a) By (15.26) $|\gamma|\le\frac{0.51}{0.49}|\Delta x|\le C2^m$, and $|\gamma|\ge|\Delta x|\ge4L_1-C(m+1)^{1/2}\ge2L_1$. So $C_4e|\gamma|\le w^{1/2}\Lambda_*^{-31}$. By Lemma 15.5 and the definition (15.33)
$$\mathcal E_i(\gamma)\le E_+(\xi)+E_+(\xi')+w^{1/2}\Lambda_*^{-30}\le w^{1/2}\Lambda_*^5 .\tag{15.39}$$
Suppose that $|Q|\ge\frac14$ somewhere on $\gamma$, and let $x^1$ be the first such point. Then $\mathsf N(Q(x^1))\ge\frac1{16}\sqrt{\lambda_*}=\frac1{16}w^{1/2}\Lambda_*^{49}$. On the arc $\gamma^1$ before $x^1$ (15.34) and (15.36) give $\mathcal E_i(\gamma^1)\ge\frac{c_4}2\big(\mathsf N(Q(x^1))-\mathsf N(Q(\xi))\big)-w^{1/2}\ge c\,w^{1/2}\Lambda_*^{49}$. The rest of $\gamma$ has excess $\ge-C_4w\Lambda_*^5|\gamma|\ge-Cw\Lambda_*^52^m\ge-w^{1/2}\Lambda_*^{38}$. This contradicts (15.39). So $|Q|<\frac14$, and the last claim is (15.34).

(b) Let $\hat p=\hat p_i(x)$. By Lemma 15.2(a) $\mathsf H(\hat p,x)\le\mathsf E+e=\mathsf H(p,x)+e$, and by (15.13) $(p-\hat p)\cdot x'=(p-\hat p)\cdot\partial_p\mathsf H(p,x)\ge\mathsf H(p,x)-\mathsf H(\hat p,x)+0.49|p-\hat p|^2\ge0.49|p-\hat p|^2-e$. As $p\cdot x'=\mathcal L(x,x')$, integration over $\gamma$ gives with (15.33)
$$0.49\int_\gamma|p-\hat p|^2d\sigma\le\mathcal E_i(\gamma)+e\,\sigma(\gamma),\tag{15.40}$$
where $\sigma(\gamma)$ is the $\sigma$-length. By (15.13) $|p|\in[0.49,0.51]$ and $|x'-p|\le\varepsilon^{3/2}$; so $|x'|\in[0.48,0.52]$ and $\sigma(\gamma)\le3|\gamma|\le C2^m$, $\sigma(\gamma)\ge1$. The right side of (15.40) is therefore $\le2w^{1/2}\Lambda_*^5$. The function $|p-\hat p|$ is $\le2$ and has a Lipschitz constant $\le1$ in $\sigma$, because $|p'|=|\partial_x\mathsf H|\le\varepsilon^{3/2}$ and $|D^2\chi_i|\le\frac12$. If a function $f\ge0$ has the Lipschitz constant $1$ and the maximum $M\le2$ on an interval of length $\ge1$, then $f\ge\frac M2$ on an interval of length $\ge\frac M4$, so $\int f^2\ge\frac{M^3}{16}$. Hence $\max|p-\hat p|^3\le16\int|p-\hat p|^2d\sigma\le Cw^{1/2}\Lambda_*^5\le C\varepsilon\Lambda_*^5$, and with $|\hat p-\mu_iv_i|\le|\nabla\chi_i|+C(m+1)^{1/2}\varepsilon^2\le2\varepsilon$ we get $|p-\mu_iv_i|\le\frac12\varepsilon^{1/4}$. So $|x'-\mu_iv_i|\le\varepsilon^{1/4}$, and as $z(v_i)=1$ and $|z(\cdot)|\le|\cdot|$, $\frac d{d\sigma}z(x)\ge\mu_i-\varepsilon^{1/4}\ge\frac1{12}$, since $\mu_i\ge\frac1{11}$. $\square$

### 15.10 The chain of edges

For $(\xi_1,\dots,\xi_N)\in\mathcal G^N$ and $\xi_0=\xi_{N+1}=0$ let
$$\mathcal F_*(\xi_1,\dots,\xi_N)=\sum_{i=0}^N\mathsf d(\mathsf g_i+\xi_i,\mathsf g_{i+1}+\xi_{i+1}).$$
$\mathcal F_*$ is continuous and $\mathcal G$ is compact. Let $(\xi_i)$ be a minimum, and let $\gamma_i$ be a minimal curve from $\mathsf g_i+\xi_i$ to $\mathsf g_{i+1}+\xi_{i+1}$, $0\le i\le N$.

**Step 1: the minimum is attained in the interior.** *For $1\le i\le N$ we have $|y(\xi_i)|_\infty<\frac1{10}$ and $\mathsf N(Q(\xi_i))<w^{1/2}$.*

Suppose that this fails for some $i_0$. Call an index $i\in\{1,\dots,N\}$ *bad* if $\xi_i\notin\mathcal G'$. Then $i_0$ is bad. Let $\{i_-,\dots,i_+\}$ be the maximal interval of bad indices containing $i_0$, and $n=i_+-i_-+1$. So $\xi_{i_--1},\xi_{i_++1}\in\mathcal G'$ (they may be the end points $\xi_0=0$ or $\xi_{N+1}=0$). We compare $(\xi_i)$ with $(\xi_i^*)$, where $\xi_i^*=0$ for $i_-\le i\le i_+$ and $\xi_i^*=\xi_i$ otherwise. Only the edges $i_--1\le i\le i_+$ change; their number is $n+1\le2n$.

*Lower bound for the old sum.* By Lemma 15.6(a) and (15.33)
$$\mathsf d(\mathsf g_i+\xi_i,\mathsf g_{i+1}+\xi_{i+1})\ge p_i\cdot(\mathsf g_{i+1}-\mathsf g_i+\xi_{i+1}-\xi_i)-2\sup|\chi_i|+c_4\mathcal I_i(\gamma_i)-w^{1/2}\Lambda_*^{-30}.$$
By Lemma 15.6(a) $\gamma_i$ contains two disjoint arcs of length $L_1$ at its ends. If the index $i$ (resp. $i+1$) is bad, we apply Lemma 15.4, always with the functional $\mathcal I_i$ of this edge, with $\mathsf g=\mathsf g_i$ to the arc at the beginning (resp. with $\mathsf g=\mathsf g_{i+1}$ to the arc at the end). This gives for the integral $\mathcal I_i$ over this arc the lower bound $\min(\frac14w^{1/2}\Lambda_*^{-12},c_5w^{1/2}\Lambda_*^{-2-24})$, and for the index $i_0$ the bound $\min(\frac14w^{1/2},10^{-4}c_5w^{1/2}\Lambda_*^{-2})$. Every bad index of the interval is an end of two of the edges. So
$$c_4\sum_{i=i_--1}^{i_+}\mathcal I_i(\gamma_i)\ge2w^{1/2}\Lambda_*^{-3}+2(n-1)w^{1/2}\Lambda_*^{-27}.$$

*Upper bound for the new sum.* By Lemma 15.5, with $E_+(\xi_i^*)=0$ for $i_-\le i\le i_+$ and $E_+(\xi)\le2C_6w^{1/2}\Lambda_*^{4-12}\le w^{1/2}\Lambda_*^{-7}$ for $\xi\in\mathcal G'$,
$$\sum_{i=i_--1}^{i_+}\mathsf d(\mathsf g_i+\xi_i^*,\mathsf g_{i+1}+\xi_{i+1}^*)\le\sum_{i=i_--1}^{i_+}\Big[p_i\cdot(\mathsf g_{i+1}-\mathsf g_i+\xi^*_{i+1}-\xi^*_i)+2\sup|\chi_i|\Big]+2w^{1/2}\Lambda_*^{-7}+(n+1)w^{1/2}\Lambda_*^{-30}.$$

*Comparison.* By summation by parts $\sum_{i=i_--1}^{i_+}p_i\cdot\big[(\xi_{i+1}-\xi_{i+1}^*)-(\xi_i-\xi_i^*)\big]=\sum_{i=i_-}^{i_+}(p_{i-1}-p_i)\cdot\xi_i$. By (15.28), $|\xi_i|\le C(m+1)^{1/2}$ and (15.7)
$$|(p_{i-1}-p_i)\cdot\xi_i|\le C(m+1)2^{-m}+C(m+1)^{3/2}\varepsilon^2\le\Lambda_*2^{-m}+\Lambda_*\varepsilon^2\le2w^{1/2}\Lambda_*^{-31},$$
since $2^{-m}\le w^{1/2}\Lambda_*^{-32}$ and $\varepsilon^2\le\varepsilon\,w^{1/2}\Lambda_*^{102}\le w^{1/2}\Lambda_*^{-32}$. With $\sup|\chi_i|\le w^{1/2}\Lambda_*^{-36}$ the old sum minus the new sum is at least
$$w^{1/2}\Big[2\Lambda_*^{-3}+2(n-1)\Lambda_*^{-27}-2\Lambda_*^{-7}-2n\Lambda_*^{-31}-2(n+1)\Lambda_*^{-30}-4(n+1)\Lambda_*^{-36}\Big]>0$$
for small $\varepsilon$. This contradicts the choice of $(\xi_i)$.

**Step 2: the concatenation is an orbit.** Let $1\le i\le N$ and let $\hat\gamma$ be the concatenation of $\gamma_{i-1}$ and $\gamma_i$. By Lemma 15.6(b) the function $z$ is strictly increasing along $\hat\gamma$ ($z(\mathsf g_i+\xi_i)=z(\mathsf g_i)=2\pi i2^m$). So $\mathsf g_i+\xi_i$ is the only point of $\hat\gamma$ in the section $\{z=z(\mathsf g_i)\}$. Let $\gamma^*$ be a curve with the same end points which is uniformly close to $\hat\gamma$ (that is, for suitable parametrizations on $[0,1]$ the distance of $\gamma^*(t)$ and $\hat\gamma(t)$ is $\le\delta$ for all $t$, with a small $\delta>0$). As $z(\mathsf g_{i-1})<z(\mathsf g_i)<z(\mathsf g_{i+1})$, it contains a point $x^*$ with $z(x^*)=z(\mathsf g_i)$, and by compactness $x^*$ is close to $\mathsf g_i+\xi_i$. By Step 1 $x^*-\mathsf g_i\in\mathcal G$ if $\gamma^*$ is close enough to $\hat\gamma$. Since $(\xi_i)$ is a minimum of $\mathcal F_*$,
$$\mathcal L(\gamma^*)\ge\mathsf d(\mathsf g_{i-1}+\xi_{i-1},x^*)+\mathsf d(x^*,\mathsf g_{i+1}+\xi_{i+1})\ge\mathcal L(\gamma_{i-1})+\mathcal L(\gamma_i)=\mathcal L(\hat\gamma).$$
So $\hat\gamma$ is minimal among all curves with the same end points which are uniformly close to it. In particular it is minimal between any two of its points which are close to each other. Indeed, by Lemma 15.6(b) the arc of $\hat\gamma$ between two of its points $a,b$ has the $\sigma$-length $\le12|z(a)-z(b)|\le12|a-b|$, hence, as $|x'|\le0.52$, Euclidean length $\le6.3|a-b|$; by (15.26) a curve from $a$ to $b$ on which $\mathcal L$ is smaller than on this arc has Euclidean length $\le\frac{0.51}{0.49}\cdot6.3|a-b|\le6.6|a-b|$; so the modified curve is uniformly close to $\hat\gamma$ if $|a-b|$ is small. Hence the concatenation $\Gamma$ of $\gamma_0,\dots,\gamma_N$ is locally minimizing, and by 15.7 (ii) it is the $x$-component of a solution $(p,x)(\sigma)$, $0\le\sigma\le\sigma_1$, of $x'=\partial_p\mathsf H$, $p'=-\partial_x\mathsf H$ with $\mathsf H=\mathsf E$. (The momentum $p$ is determined by $x$ and the direction of $x'$; so on $\gamma_i$ it is the function of Lemma 15.6(b).)

### 15.11 Conclusion

*The truncation is inactive.* On $\gamma_i$ we have $J=J^0+\mu_iv_i+O(\varepsilon^{1/4})$ by Lemma 15.6(b). On the regular modes of $\mathsf C_j$ $|\mu_iv_{i,\nu}|\le\frac16\cdot2\cdot2^{-j}\le\frac13J_\nu^0$ by (D3); on the weak modes and the switch modes $v_i=0$. Since $\varepsilon^{1/4}\le\varepsilon^{1/8}\Lambda_*^{-101}\le\varepsilon^{1/8}J^0_\nu$ for all $\nu\in E$, by (15.7),
$$0.6\,J_\nu^0\le J_\nu\le1.4\,J_\nu^0\qquad(\nu\in E,\ 0\le\sigma\le\sigma_1).\tag{15.41}$$
These values lie in the interior of the region where $\Upsilon(r)=r$. So the truncated and the original Hamiltonian coincide near the orbit, and $(p,x)$ is a solution of the projected system (15.9). Integrating the equation for the component of $\vartheta$ in $\mathcal N$, whose right side is a known function of $\sigma$, we get a solution of (15.9) on $[0,\sigma_1]$ with $J_\nu>0$ on $E$.

*Direction of time.* $\mathsf H$ in (15.9) is an even function of $\vartheta$; so $(J(-\sigma),-\vartheta(-\sigma))$, $-\sigma_1\le\sigma\le0$, is a solution, too. As $\sigma=-\lambda\varepsilon^2t$, we use the first solution if $\lambda<0$ and the second one if $\lambda>0$. In both cases we get a solution $w(t)$, $0\le t\le T:=\sigma_1/(|\lambda|\varepsilon^2)$, of the system with the Hamiltonian $\Lambda+Z_4+P$ with $|w_\nu|^2=\varepsilon^2J_\nu$ for $\nu\in E$, $w_\nu=0$ for $\nu\notin E$, whose actions at the time $t$ are those of the orbit of 15.10 at the parameter $|\lambda|\varepsilon^2t$ (for $\lambda>0$ the angles have the opposite sign). So $J$ at $t=0$ belongs to the initial point of $\gamma_0$, and $J$ at $t=T$ belongs to the end point of $\gamma_N$.

*Change of the action.* The mode $38$ is a regular mode of $\mathsf C_0$ with $J^0_{38}=1$. By (D4) $J_{38}=1+O(\varepsilon^{1/4})$ at $t=0$ and $J_{38}=1+\mu_N+O(\varepsilon^{1/4})$ at $t=T$, with $\mu_N\ge\frac1{11}$. So $|w_{38}(T)|^2-|w_{38}(0)|^2\ge\frac1{12}\varepsilon^2$.

*Time.* By Lemma 15.6(b) and (15.7), since $N+1\le2^m$,
$$\sigma_1\le C\,4^m\le4C\,w^{-1}\Lambda_*^{64}=4C\,g^{-2}\rho^{-3}\varepsilon^{-2}\Lambda_*^{64}\le4C\,\varepsilon^{-2}\Lambda_*^{267},\qquad T=\frac{\sigma_1}{|\lambda|\varepsilon^2}\le\varepsilon^{-4}\Lambda_*^{268}\le\varepsilon^{-4}\Omega^{804}.$$

*The weighted norm.* By (15.41) and (15.8) $|w_\nu(t)|\le1.2\,\varepsilon\,\rho_j^{1/2}\le1.2\,\varepsilon(2^{-j/2}+\rho^{1/2})$ for $\nu\in \mathsf C_j\cap E$, $0\le t\le T$. For $\nu\in \mathsf C_j$ we have $\nu\le44(j+1)\leq 44(m+1)\le88\,\ell$, so by (W1), (W3) $\omega(\nu)\le K2^{(j+1)/4}$ and $\omega(\nu)\le\omega(\lceil88\ell\rceil)=\Omega/\ell$. Therefore
$$|w(t)|_\omega\le1.2\,\varepsilon\cdot44\Big[\sum_{j\ge0}K2^{(j+1)/4-j/2}+(m+1)\rho^{1/2}\frac\Omega\ell\Big]\le C(1+K)\,\varepsilon\qquad(0\le t\le T),$$
because $\rho^{1/2}=\Omega^{-1}$ and $m+1\le2\ell$.

*Return to $u$.* Let $u=\Phi(w)$. As $\|w(t)\|_1\le|w(t)|_\omega\le C(1+K)\varepsilon$, this is a solution for $H_\lambda+F$ on $[0,T]$ for small $\varepsilon$. $\Phi$ is the time one map of $X_\chi$ with $\chi\in\mathcal P_2$. By (1.1) $|(X_\chi(w))_n|\le2|\chi|\sum_{n_1+n_2-n_3=n}|w_{n_1}||w_{n_2}||w_{n_3}|$, and (W1), (W2) give $|X_\chi(w)|_\omega\le2|\chi||w|_\omega^3$. So $|u(t)-w(t)|_\omega\le C(K,\lambda)\varepsilon^3$ and $|u(t)|_\omega\le2C(1+K)\varepsilon$ for small $\varepsilon$. Finally $\big||u_{38}|^2-|w_{38}|^2\big|\le C(K,\lambda)\varepsilon^4$, and $|u_{38}(T)|^2-|u_{38}(0)|^2\ge\frac1{12}\varepsilon^2-C(K,\lambda)\varepsilon^4\ge\frac1{13}\varepsilon^2$. This proves Theorem 7. $\square$

---

## 16. What this settles and what remains open

**Settled in the class $\mathcal P$** (gauge and translation invariant analytic perturbations of order six with bounded coefficients; statements which are uniform on classes of small data, without parameters and without exclusion of resonant data):

1. *The question of a fixed power $M>4$* (Section 11 of Part 2, "Not settled", item 1 and the first half of item 3). No $M>4$ is admissible for all strips at the same time, none for Gevrey data and none for Sobolev data. For data with $\sum\langle n\rangle^s|u_n(0)|\lesssim\varepsilon$, $s>1$, the actions are stable up to the time $c\,\varepsilon^{-4}(\log\frac1\varepsilon)^{s-1/2}$ (Corollary 4.1), and in general not up to the time $\varepsilon^{-4}(\log\frac1\varepsilon)^{805(1+s)}$ (Corollary 7.1). In this sense a gain by a power of the logarithm, as in Theorem 4, is of the right form for Sobolev data; the right power is not known.
2. *The picture for data in a strip.* $M_c(a)\to4$ as $a\to0$ (Corollary 7.2), $\log M_c(a)/a\to1$ as $a\to\infty$ (Corollary 6.1), and all powers are admissible for entire data (Theorems 1 and 5).

**Not settled.**

1. *Local nonlinearities.* The perturbation of Theorem 7 is not local. For the equations (0.3) the stability results of Parts 1 and 2 hold, but we do not know whether they are close to optimal.
2. *The exact size of the gain.* For Sobolev data the exponents $s-\frac12$ and $805(1+s)$ of the logarithm are far apart. For Gevrey data there remains the gap between $(\log\frac1\varepsilon)^{\beta/2}$ and $(\log\frac1\varepsilon)^\beta$ in the exponent, for narrow strips the gap between $\varepsilon^{-4}\exp(c\sqrt{\log1/\varepsilon})$ and $\varepsilon^{-4-Ca}$. In particular we do not know whether $M_c(a)>4$ for every $a>0$. (For $e^a>6\sqrt5$ this follows from Theorem 1.)
3. *A fixed profile.* The unstable data depend on $\varepsilon$ not only through a factor. (For data $\varepsilon v_0$ with one fixed profile $v_0$ see now `NOTE-PART-4-3.md`, Theorems 9 and 9′.)

**What is trivial.** Changes of the actions by $o(\varepsilon^2)$ for times $\ll\varepsilon^{-4}$. Also the inequality $M_c(a)\ge4$ is trivial. The point of Theorem 7 is that the trivial time is optimal up to the factor $\Omega(\varepsilon)^{804}$. This factor is $\varepsilon^{-o(1)}$ for Sobolev data and for Gevrey data, and at most $\varepsilon^{-71000a}$ for data in a strip of width $a\le10^{-6}$ (for small $\varepsilon$).

*Without the cubic term* ($\lambda=0$) the trivial time is reached by a local equation and with four modes: for $iu_t+u_{xx}=\pm\nu|u|^4u$ on the circle B. Grébert and L. Thomann (Ann. Inst. H. Poincaré C Anal. Non Linéaire 29 (2012), 455–477; arXiv:1111.6827v1, Theorem 1.3) construct solutions in which the actions of four modes change by a fixed amount within a time of order $\nu^{-1}$; for data of size $\varepsilon$ this is the time $\varepsilon^{-4}$. For $\lambda\ne0$ the quartic part $Z_4$, a definite quadratic form in the actions up to a function of the mass, stops this simple exchange. Theorem 7 says that for the class $\mathcal P$ and uniformly over the data this gains at most the factor $\Omega(\varepsilon)^{804}$.

## 17. What is new and what is due to others

*Due to others:* the question, the normal form, and the general variational method (Maupertuis–Jacobi principle, minimization of the length over a chain of sections, comparison of the gain at a corner with a barrier), which is standard for instability in finite dimension. The sources of the method are named in Section 12 of Part 2, and Section 13 there says what was read. For Theorem 7 the following works are the closest ones.

* *Geodesics and sections.* V. Kaloshin, M. Levi, M. Saprykina (Comm. Pure Appl. Math. 67 (2014), 748–775; arXiv:1104.0580v1, Section 2.2) treat a lattice of pendula in this way: orbits as geodesics of the Jacobi metric, a broken geodesic with corners in prescribed sections, an interior minimum of its length. V. Kaloshin and M. Levi (Bull. Amer. Math. Soc. 45 (2008), 409–427) use an action functional and a barrier function. Both papers name U. Bessi (Nonlinear Anal. 26 (1996), 1115–1135) and J. Mather as the origin of the variational approach. M. Berti, L. Biasco and P. Bolle (J. Math. Pures Appl. 82 (2003), 613–664) obtain the optimal diffusion time for a priori unstable systems.
* *Geodesics along a network of lines.* Metrics which are small along a network of straight lines, and geodesics which change from one of these lines to another one, go back to an example of G. A. Hedlund (Ann. of Math. 33 (1932), 719–739; not read). See V. Bangert (Ergodic Theory Dynam. Systems 10 (1990), 263–286; read: Section 5) for the minimal geodesics of such metrics on the three-dimensional torus, and M. Levi (ibid. 17 (1997), 187–203; read: the abstract) for the shadowing property of the geodesic flow of such a metric.
* *Many degrees of freedom.* J. Bourgain and V. Kaloshin (J. Funct. Anal. 229 (2005), 1–61; known to us through its abstract and through Section 1 of A. Bounemoura, Int. Math. Res. Not. IMRN 2012, no. 3, 685–716, arXiv:1006.2296v2) gave examples of perturbations of size $\varepsilon$ of quasi-convex integrable systems without long-time stability as soon as the dimension is as large as $\log\frac1\varepsilon$. In these examples the time of drift is even linear in $\frac1\varepsilon$, or $\varepsilon^{-1-c}$ for every $c>0$ in one of the analytic examples. So in finite dimension it was known that the trivial time is optimal up to such factors when there are about $\log\frac1\varepsilon$ degrees of freedom. Theorem 7 is a statement of this kind for one fixed perturbation of the cubic NLS in the class $\mathcal P$, with about $\log\frac1\varepsilon$ excited modes and the trivial time $\varepsilon^{-4}$. It fits the expectation, quoted in Section 12 of Part 2, that long-time stability for all small data should not extend to infinite dimension. See also J. Bourgain, J. Anal. Math. 80 (2000), 1–35, and Ergodic Theory Dynam. Systems 24 (2004), 1331–1357 (both not read), and, for smaller perturbations and polynomial times, the paper of Bounemoura.
* *Hamiltonian PDEs with constructed frequencies.* B. Yu and Y. Li (arXiv:2610.29307v1, October 2026; see also Section 12 of Part 2) prove stability times for Gevrey and logarithmic ultra-differentiable data and construct two fixed analytic non-local Hamiltonian equations on the circle with solutions of finite support whose norm is amplified, along a sequence $\varepsilon_n\to0$, in a time with a logarithm of the same order. There the linear frequencies are non-resonant and are constructed together with the nonlinear terms, and the times are beyond all powers of $\frac1\varepsilon$; here the linear and the quartic part are those of the cubic NLS, and the time is close to the trivial time $\varepsilon^{-4}$.

*New, to our knowledge:* Theorem 7 and its corollaries. The main points of the proof are (i) resonances of bounded order (sextics) in a chain of $\sim\log\frac1\varepsilon$ cells whose potential is maximal exactly on a network of lines, in which the directions are given by an iterated tent map, so that more than $\frac1\varepsilon$ directions ($2^{m-1}+1$) are available with a loss of only powers of $\rho$ in all forces (that geodesics can follow a network of lines is not new, see above; new is the way in which the network is produced); (ii) the identity (15.31), which realizes one step of the tent map by four sextics, together with the choice of the tent harmonics such that the four amplitudes agree at the corners; (iii) the use of weak modes, by which the forces that fix the network are stronger than the forces of the tents by a large power of $\Lambda_*$, although all coefficients of the perturbation are of order one; this is the reason why one perturbation $F$ works for all $\varepsilon$ and all weights.

## 18. Exact claims, the computer-assisted part, and delicate steps

*Claims.* Theorem 7, Corollary 7.1, Corollary 7.2. The proof of Theorem 7 uses from Part 1: Section 0, (1.1), (1.2), the construction of $\Phi$ in the proof of Lemma 1.1 (Correction T-6), and the definition (4.4) with the proof of $F\in\mathcal P(C_0)$ in 4.1. It uses from Part 2 only the slow variables of (10.8) and Lemma 10.2 (both restated, in 15.4 and 15.7). It does not use Theorems 1 to 6; these theorems and their corollaries are quoted only for comparison (introduction, Sections 14 and 16). The lower bound in Corollary 7.2 needs one step of the normal form.

*Computer-assisted part.* (C1)–(C6) in 15.2; `configB.py` (standard library, integer arithmetic, a few seconds with the argument `fast`; without it, it also prints a floating point illustration of Lemma 15.1 and of (15.24)). Everything else is by hand. The script `illustration_network.py` (numpy and scipy) is not used in the proof. It minimizes the Jacobi length numerically in the reduced model on $V_1$ ($Q=0$, equal and constant coefficients) for small $m$ and shows the orbit which turns from each direction $v_i$ into the next one near $\mathsf g_i$.

*Delicate steps.*

1. *Only one property of the harmonics which are not supported in $E$ is used:* by neutrality such a harmonic contains at least two modes outside $E$, counted with multiplicity (15.4). In particular $S^0,S^1$ act only in the last cell, because only there the switch modes are excited; this is what gives $y_{m+1}=0$.
2. *Exponents of $g$* (15.11): $0$ or $1$ for the permanent harmonics, exactly $2$ for the four tent harmonics. The bounds (15.12) for the derivatives with respect to the small actions of the weak modes.
3. *Lemma 15.1:* the summation over the windows (the linear terms $l_j$ must be compared after the shift by $44$), and the end of the chain ($S^0_m,S^1_m$).
4. *(15.24) and (15.32):* for every direction one of the phases $A,B$ is constant along the edge, and the other three phases of the level have the same speed $\beta_{i,j}$. For slow levels the four amplitudes must agree up to $O(\varepsilon^{1/2})$; this holds because the components of $v_i$ at all modes of the tent harmonics are bounded by $\beta_{i,j}$ (D3). For fast levels no agreement is needed, since the three oscillating terms are removed by $\chi_i$.
5. *Lemma 15.2:* the error terms linear in $|Q|$ (the phases of $k^P_j$ and $k^M_j$ are $A\pm B$ only up to $O(|Q|)$) are absorbed by $\lambda_*|Q|^2$. Here $g\ll1$, i.e. $\lambda_*\gg w$, is needed. The same is used for the confinement $|Q|<\frac14$ in Lemma 15.6(a), and in (15.22), which makes $Q$ small on $\mathcal G$ (Lemmas 15.4 and 15.5).
6. *Lemma 15.4:* the deviation from the straight line is controlled by $\mathcal I$ itself; the argument from $y_{m+1}=0$ down to $y_0$; (15.38) covers all speeds $b'$, so that no lower bound for the speed of the slow phases is needed.
7. *Step 1 in 15.10:* all bad corners of one block are replaced at the same time. If only $\xi_{i_0}$ were replaced, the upper bound for the new sum would contain $E_+(\xi_{i_0\pm1})$ of bad neighbours, which can be as large as $C_6w^{1/2}(\Lambda_*^4/100+1)$. This is much more than the barrier $w^{1/2}\Lambda_*^{-3}$ at $i_0$. The bound (15.28) for $|p_i-p_{i-1}|$ holds although $h_i$ and $h_{i-1}$ contain different terms.
8. *Uniformity:* all constants are absolute; $\varepsilon_0$ depends only on $K$ and $\lambda$. The choice of the exponents is summarized here:

| quantity | size | used for |
|---|---|---|
| $g$ | $\Lambda_*^{-100}$ | stiffness of $Q$: $\lambda_*=w\Lambda_*^{98}$ |
| $2^{-m}$ | $\sim w^{1/2}\Lambda_*^{-32}$ | corner gain $\le2w^{1/2}\Lambda_*^{-31}$ |
| $\omega_f$ | $w^{1/2}\Lambda_*^{40}$ | $\lvert\chi_i\rvert\le w^{1/2}\Lambda_*^{-36}$, $\lvert\nabla\chi_i\rvert^2\le w\Lambda_*^{-73}$ |
| $e$ | $w\Lambda_*^{-64}$ | $e\,2^m\le2w^{1/2}\Lambda_*^{-32}$ |
| $c_4\,\cdot$ barrier on $\partial\mathcal G$ | $\ge w^{1/2}\Lambda_*^{-3}$ | against $E_+$ of the two good neighbours $\le2w^{1/2}\Lambda_*^{-7}$ |
| $c_4\,\cdot$ barrier outside $\mathcal G'$ | $\ge w^{1/2}\Lambda_*^{-27}$ | against all other errors per corner $\le10\,w^{1/2}\Lambda_*^{-30}$ |
