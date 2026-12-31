# Part 2. Longer times for all small data, times beyond all powers for entire data, and, for the class $\mathcal P$ of perturbations, the sharp exponential rate for data in a strip

*Text of 30 December 2026, written by an AI agent (Grok Bot using Grok Build). Two other AI agents audited it, each of them one part: the first one Theorems 4 and 5 with their corollaries and Sections 8 and 9, the second one Theorem 6, Corollary 6.1 and Section 10. They found no error in the theorems and their proofs, and their corrections are carried out here. The remark on an independent proof in Section 12 and the references to Part 3 were added after the audits. Theorem 4 and Corollary 4.1 are also proved, in the same way but with more details, in the paper `papers/p136-almost-optimal-stability-times-perturbed-cubic-nls-circle.pdf` (Theorem 1 and Corollary 1.1 there). Line numbers in the audit reports refer to the version before the corrections (115328 bytes, sha256 `8095373b7a70ff7352dc7d952d6891290f00a7a35e28a48f76721431489442df`). The text is unrefereed, and no human has checked it.*

(Continuation of Part 1. "Part 1" means the text `NOTE.md`, *Actions of small solutions of perturbed cubic NLS on the circle*, together with the list of corrections to it; "Correction S-4", "Correction T-1" and so on refer to this list. "Part 3" means the continuation of the present text, which contains Theorem 7. From Part 1 the notation, Section 1, Lemma 2.1 and formulas (2.2), (2.4) are used, and Correction S-4. The proof of Theorem 6 follows Section 4 of Part 1 and is written out completely. The sections of this part have the numbers 7 to 13, its formulas the numbers (7.x), (8.x), (9.x), (10.x); numbers (0.x), (1.x), (2.x), (4.x) refer to Part 1. Corollary 4.1 belongs to Theorem 4, not to Section 4 of Part 1.)

**What is added to Part 1.** In Part 1 stability beyond the trivial time $\varepsilon^{-4}$ was proved for all $H^1$ data only by a compactness argument, without a rate (Theorem 2), and up to powers $\varepsilon^{-M}$, $M>4$, only for wide strips (Theorem 1). Now:

* Theorem 4 gives explicit times beyond $\varepsilon^{-4}$ for **all** small data (the powers of the logarithm are to be read with a small constant factor): $\varepsilon^{-4}(\log\frac1\varepsilon)^{3}$ in $H^1$ for the $\ell^2$ norm of the change of the actions; for the norm with the weight $\langle n\rangle^2$ the times are $\varepsilon^{-4}(\log\frac1\varepsilon)^{6/7}$ in $H^1$, $\varepsilon^{-4}(\log\frac1\varepsilon)^{s-1/2}$ in $H^s$, $\varepsilon^{-4}\exp(c(\log\frac1\varepsilon)^{\beta/2})$ for Gevrey data, and $\varepsilon^{-4}\exp(c\sqrt{\log1/\varepsilon})$ for data in a strip of any width $a>0$.
* Theorem 5 is a version of Theorem 1 which is uniform in the number of normal form steps. It gives explicit times beyond all powers of $1/\varepsilon$ for all entire data.
* Theorem 6 is an instability theorem. It shows that the exponential rate in Theorem 1 is sharp for the class of perturbations considered: the largest admissible power $M_c(a)$ for data in a strip of width $a$ satisfies $\lim_{a\to\infty}\frac1a\log M_c(a)=1$. (Part 1 gave $ce^a\le M_c(a)\le Ce^{20a}$.)

Theorems 4 and 5 hold for every perturbation $F$ in the class $\mathcal P(C_0)$, in particular for all local analytic nonlinearities (0.3), without parameters and without exclusion of resonant data. The perturbation in Theorem 6 belongs to the same class but is not local.

## 7. Results

Let $H=H_\lambda+F$ with $\lambda\ne0$ and $F\in\mathcal P(C_0)$, as in (0.1), (0.2), and $I_n=|u_n|^2$.

**Theorem 4.** *(a) (All data in $H^1$, all times.) For every $\delta\in(0,1)$ there are $C,\varepsilon_0>0$, depending only on $\delta,\lambda,C_0$, such that for every solution with $\|u(0)\|_1\le\varepsilon\le\varepsilon_0$ and **every** $t\in\mathbb R$*
$$\Big(\sum_n|I_n(t)-I_n(0)|^2\Big)^{1/2}\le C\varepsilon^2\Big(\frac{\varepsilon^4|t|}{(\log\frac1\varepsilon)^{3}}+\varepsilon^{1-\delta}\Big),\tag{7.1}$$
$$\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2\Big(\frac{\varepsilon^4|t|}{(\log\frac1\varepsilon)^{6/7}}+\varepsilon^{1-\delta}\Big).\tag{7.2}$$

*(b) (Dependence on the decay of the data.) There are $c,C,\varepsilon_0>0$, depending only on $\lambda,C_0$, such that the following holds for every solution with $\|u(0)\|_1\le\varepsilon\le\varepsilon_0$. Put*
$$w(x)=\varepsilon^{-2}\sum_{|n|>x}\langle n\rangle^2I_n(0)\in[0,1],\qquad \ell=\log\tfrac1\varepsilon .$$
*Then*
$$\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2\big(w(c\ell)+\varepsilon^{2/9}\big)\qquad\text{for}\qquad|t|\le\frac{c\,\varepsilon^{-4}\sqrt{\ell}}{w(c\sqrt\ell)+w(c\ell)^{1/2}+\varepsilon^{1/9}} .\tag{7.3}$$

**Corollary 4.1.** *Let $K_0\ge1$ and $\|u(0)\|_1\le\varepsilon\le\varepsilon_0$. The numbers $c,\delta,C,\varepsilon_0>0$ depend only on $\lambda,C_0,K_0$ and on $a$, $\beta$, $s$, respectively.*

1. *(Strip of any width.) If $|u_n(0)|\le K_0\varepsilon e^{-a|n|}$, $a>0$, then*
$$\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^{2+\delta}\qquad\text{for}\qquad|t|\le\varepsilon^{-4}\exp\big(c\sqrt{\log\tfrac1\varepsilon}\big).$$
2. *(Gevrey data.) If $|u_n(0)|\le K_0\varepsilon e^{-a|n|^\beta}$, $a>0$, $0<\beta<1$, then*
$$\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2e^{-c(\log1/\varepsilon)^{\beta}}\qquad\text{for}\qquad|t|\le\varepsilon^{-4}\exp\big(c(\log\tfrac1\varepsilon)^{\beta/2}\big).$$
3. *(Sobolev data.) If $\|u(0)\|_s\le K_0\varepsilon$, $s>1$, then*
$$\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2(\log\tfrac1\varepsilon)^{-2(s-1)}\qquad\text{for}\qquad|t|\le c\,\varepsilon^{-4}(\log\tfrac1\varepsilon)^{s-\frac12}.$$

Part (a) contains Theorem 2, with the full weight $\langle n\rangle^2$ and with an explicit rate: every $S(\varepsilon)=o((\log\frac1\varepsilon)^{6/7})$ is admissible there. The estimate (7.1) has content for $\varepsilon^{-3-\delta}\lesssim|t|\lesssim\varepsilon^{-4}(\log\frac1\varepsilon)^3$. For shorter times the trivial bound $C\varepsilon^2(\varepsilon^2+\varepsilon^4|t|)$ is better, for longer times the trivial bound $C\varepsilon^2$, which follows from $\|u(t)\|_1\le2\varepsilon$. In this window (7.1) improves the trivial bounds for all data. The same holds for (7.2) with the exponent $\frac67$ instead of $3$. In 3. the estimate (7.1) gives a longer time if $s<\frac72$, but only for the $\ell^2$ norm of the change of the actions. For $s<\frac{19}{14}$ also (7.2) gives a longer time, with $o(\varepsilon^2)$ instead of the rate in 3.

The second result concerns wide strips and entire data. It is a version of Theorem 1 in which no constant depends on the number $N$ of normal form steps; so $N$ may tend to infinity with $1/\varepsilon$. The price is a shorter time and a stronger lower bound for $r_0$: for fixed $N$ Theorem 1 is better. (For $N=1$ the time $\varepsilon^{-3}$ is trivial; the theorem goes beyond $\varepsilon^{-4}$ for $N\ge3$.)

**Theorem 5.** *There are $C,\varepsilon_0>0$, depending only on $\lambda,C_0$, with the following property. Let $\|u(0)\|_1\le\varepsilon\le\varepsilon_0$. Let $N$ be an integer with $1\le N\le\varepsilon^{-1/30}$, put $A=6\sqrt5N$, let $\mathcal J\subset\mathbb Z$ be a finite set with $s\ge1$ elements, and let $r_0$ be a number with*
$$r_0\ge\varepsilon^{1/3},\qquad r_0\ge\varepsilon^{-2}\Big(\sum_{n\notin\mathcal J}I_n(0)^2\Big)^{1/2},\qquad A^sr_0\le\tfrac12 .\tag{7.4}$$
*Then for all $|t|\le\varepsilon^{-N-2}$*
$$\Big(\sum_n|I_n(t)-I_n(0)|^2\Big)^{1/2}\le6\,\varepsilon^2A^sr_0,\qquad\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le C\varepsilon^2\big(w_{\mathcal J}A^sr_0+\tau_{\mathcal J}+\varepsilon^2\big),\tag{7.5}$$
*where $w_{\mathcal J}=\big(\sum_{n\in\mathcal J}\langle n\rangle^4\big)^{1/2}$ and $\tau_{\mathcal J}=\varepsilon^{-2}\sum_{n\notin\mathcal J}\langle n\rangle^2I_n(0)$.*

**Corollary 5.1 (entire data: times beyond all powers).** *Let $g_0>0$, $K_0\ge1$, $\delta\in(0,1)$, and $L_0=\max(5,\lceil1/\delta\rceil)$. There is $\varepsilon_0>0$, depending only on $\delta,g_0,K_0,\lambda,C_0$, such that the following holds for every nondecreasing function $g:[0,\infty)\to[g_0,\infty)$. Let $\|u(0)\|_1\le\varepsilon\le\varepsilon_0$ and*
$$|u_n(0)|\le K_0\,\varepsilon\,e^{-|n|g(|n|)}\quad(n\in\mathbb Z),\qquad L=L_g(\varepsilon):=\max\big\{l\in\mathbb N:\ 2l\,g(l)<\tfrac13\log\tfrac1\varepsilon\big\}\ \ge L_0 ,\qquad N=\Big\lfloor\tfrac1{14}e^{(1-\delta)g(L_g(\varepsilon))}\Big\rfloor\ge1 .$$
*Then*
$$\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|\le\varepsilon^{2+\delta/8}\qquad\text{for}\qquad|t|\le\varepsilon^{-N-2}.\tag{7.6}$$

The condition $L_g(\varepsilon)\ge L_0$ means $\varepsilon<\exp(-6L_0g(L_0))$; so this condition depends on $g$ only through $g(L_0)$. The condition $N\ge1$ means $g(L_g(\varepsilon))\ge(\log14)/(1-\delta)$. If $g(x)\to\infty$, then $N\to\infty$ as $\varepsilon\to0$, so the time in (7.6) is longer than every power of $1/\varepsilon$.

*The corollary contains Corollary 1.2.* Let $|u_n(0)|\le K_a\varepsilon e^{-a|n|}$ for all $a>0$. Then $\|u(0)\|_1\le C_*\varepsilon$ with $C_*=C_*(K_1)\ge1$. We replace $\varepsilon$ by $C_*\varepsilon$, so that $\|u(0)\|_1\le\varepsilon$; this changes only constants, because $M$ in Corollary 1.2 is arbitrary and $N\to\infty$. Put $\varphi(m)=\min\{m^2,\sup_{a>0}(am-\log K_a)\}$ for $m\ge1$, fix $g_0>0$, and let $g(x)=\max\{g_0,\inf_{m\ge\max(x,1)}\varphi(m)/m\}$, $K_0=\max(1,K_{g_0})$. Then $g$ is nondecreasing, $|u_n(0)|\le K_0\varepsilon e^{-|n|g(|n|)}$, and $g\to\infty$, because $\varphi(m)/m\ge\min(m,a-\frac1m\log K_a)$ for every $a$.

*Examples* (for small $\varepsilon$ and $\|u(0)\|_1\le\varepsilon$; $\delta>0$ is arbitrary, $c>0$ depends on the other parameters):

* $g\equiv a$, i.e. $|u_n(0)|\le K_0\varepsilon e^{-a|n|}$, with $e^{(1-\delta)a}\ge14$: $|t|\le\varepsilon^{-2-\lfloor e^{(1-\delta)a}/14\rfloor}$, with one $\varepsilon_0$ for all these $a<\log(1/\varepsilon)/(6L_0)$. (For one fixed $a$ Corollary 1.1 gives a larger power; new is the uniformity in $a$.)
* $|u_n(0)|\le\varepsilon(e+|n|)^{-b|n|}$, $b>0$: $|t|\le\exp\big((\log\frac1\varepsilon)^{1+(1-\delta)b}\big)$.
* $|u_n(0)|\le\varepsilon e^{-|n|^{1+\beta}}$, $\beta>0$: $|t|\le\exp\exp\big(c(\log\frac1\varepsilon)^{\beta/(1+\beta)}\big)$.

The third example is the periodic analogue of Corollary 1.4 of Bambusi [B] (there the weighted norm of the data is only bounded, not small; see the remark in 9.6). New are the functions $g$ with $g(k)=o(\log k)$, and the second example for small $b$. (Remark 1.8 of [B] needs $g(k)/\log k\to\infty$. For Dirichlet conditions Theorem 1.1 of [B] can be applied directly to the second example if $b$ is large, with $\mathcal J=\{1,\dots,n\}$: for $b>8$ if $\|u(0)\|_1$ is comparable to $\varepsilon$ (then $2b\,n\log n\approx\log\frac1\varepsilon$), and for $b>24$ without this assumption (then $\frac{2b}3n\log n\approx\log\frac1{\|u(0)\|_1}$). It also gives a time $\exp((\log\frac1\varepsilon)^{1+\mu})$ with some $\mu>0$.)

**Corollary 5.2 (data near a subspace of finite dimension).** *For every $s\ge1$ there are $C,\varepsilon_0>0$, depending only on $s,\lambda,C_0$, such that for every $\mathcal J\subset\mathbb Z$ with $s$ elements and all data with $\|u(0)\|_1\le\varepsilon\le\varepsilon_0$, $\big(\sum_{n\notin\mathcal J}I_n(0)^2\big)^{1/2}\le\varepsilon^{7/3}$*
$$\Big(\sum_n|I_n(t)-I_n(0)|^2\Big)^{1/2}\le C\varepsilon^{2+3/10}\qquad\text{for}\qquad|t|\le\exp\big(\varepsilon^{-1/(30s)}\big).$$

Corollary 5.2 is the known type of result (Bambusi, Pöschel); it is stated here only to show that Theorem 5 connects the finite dimensional theorem of Nekhoroshev, with a stability exponent proportional to $1/s$, with the powers $\varepsilon^{-ce^a}$ which are natural for data in a strip. The numbers $\frac13,\frac1{30},\frac18,\frac29$ are not optimized.

The third result concerns the instability for data in a strip and improves Theorem 3. Let $M_c(a)$ be the number defined before (0.6): the supremum of all $M$ such that for all $F\in\bigcup_{C_0}\mathcal P(C_0)$ and all data with $\sum|u_n(0)|e^{a|n|}\le\varepsilon$ the actions change by $o(\varepsilon^2)$ up to $|t|\le\varepsilon^{-M}$. Part 1 gives $c\,e^a\le M_c(a)\le Ce^{20a}$.

**Theorem 6 (the exponential rate of Theorem 1 is sharp in the class $\mathcal P$).** *Let $\lambda\ne0$ and $\delta\in(0,1)$. There are a number $C_0$ and one function $F\in\mathcal P(C_0)$, depending only on $\lambda$ and $\delta$, and numbers $C_1,c_1>0$ and $\nu_1\in\mathbb N$, depending only on $\delta$, with the following property. For every $a>0$ there are $M\le C_1e^{(1+\delta)a}$, $C(a)$ and $\varepsilon_0(a)>0$ (the last two may also depend on $\delta$ and $\lambda$) such that for every $0<\varepsilon\le\varepsilon_0(a)$ there is a solution $u(t)$ of the system with the Hamiltonian $H_\lambda+F$ with*
$$\sum_n|u_n(0)|\,e^{a|n|}\le C(a)\,\varepsilon\qquad\text{and}\qquad|u_{\nu_1}(T)|^2-|u_{\nu_1}(0)|^2\ge c_1\varepsilon^2\quad\text{for some }0<T\le\varepsilon^{-M}.\tag{7.7}$$

**Corollary 6.1.** *$\displaystyle\frac{e^a}{3\sqrt5}\le M_c(a)\le C_\delta\,e^{(1+\delta)a}$ for all $a>0$ and $\delta\in(0,1)$, and therefore $\displaystyle\lim_{a\to\infty}\frac{\log M_c(a)}a=1$.*

The lower bound is Theorem 1 (with Correction S-9): if $e^a>6\sqrt5$, let $N\ge1$ be the largest integer with $6\sqrt5N<e^a$; then $M_c(a)\ge2N+4\ge e^a/(3\sqrt5)$. If $e^a\le6\sqrt5$, the bound is trivial: after one step of the normal form the actions move with speed $O(\varepsilon^6)$, so every $M<4$ is admissible, and $4>2\ge e^a/(3\sqrt5)$. For the upper bound we apply Theorem 6 with $\varepsilon/C(a)$ instead of $\varepsilon$: then $\sum|u_n(0)|e^{a|n|}\le\varepsilon$, the change of the action is $\ge c_1C(a)^{-2}\varepsilon^2$, and $T\le(C(a)/\varepsilon)^M\le\varepsilon^{-M-\delta'}$ for every $\delta'>0$ and small $\varepsilon$. So no $M'>M$ is admissible.

As in Theorem 3, the perturbation is explicit but not local, the profile $u(0)/\varepsilon$ depends on $\varepsilon$ (about $(2r+11)m$ modes are excited, $m\sim\log\frac1\varepsilon$, $r=\lceil9/\delta\rceil$), and what is refuted is stability *uniformly on the class of data*. See Corrections T-1 and T-14.

---

## 8. Proof of Theorem 4

### 8.1 Setting

We use Section 1 of Part 1 with $N=1$: $u=\Phi(\varepsilon v)$, $\eta=\varepsilon^2$, $J_n=|v_n|^2$, $\|v(t)\|_1\le3$ for all $t\in\mathbb R$, Hamiltonian
$$\Lambda+\eta h+\eta^4R_\varepsilon,\qquad h=h_0+\eta h_1+\eta^2h_2,\qquad h_0=\lambda\mathcal M^2-\tfrac\lambda2\sum J_n^2 ,$$
$h_1=Z_6\in\mathcal P_3$, $h_2=Z_8\in\mathcal P_4$ resonant, $|R_\varepsilon|+\|X_{R_\varepsilon}\|_1\le C$ on $\{\|v\|_1\le4\}$. The proof of (1.9), applied between two times $s,t$, gives
$$\big||J(t)|^2-|J(s)|^2\big|\le C(\eta+|t-s|\eta^3). \tag{8.1}$$
Constants $C,C_1,\dots$ depend only on $\lambda,C_0$, unless something else is said. $|\cdot|$ is the norm of $\ell^2(\mathbb Z)$. We take $t\ge0$; the case $t\le0$ is the same.

**The harmonics of $h_1$.** Let $\kappa\ne0$ be a harmonic of a resonant monomial $v_{n_1}v_{n_2}v_{n_3}\bar v_{m_1}\bar v_{m_2}\bar v_{m_3}$. Then no $n_i$ equals an $m_j$: otherwise the other four indices satisfy $n+n'=m+m'$, $n^2+n'^2=m^2+m'^2$, so $\{n,n'\}=\{m,m'\}$ and $\kappa=0$. Hence $|\kappa|_1=6$, and $\kappa$ determines the monomial up to the order of the factors. So $h_1=h_1^0(J)+\sum_{\kappa\in\mathcal R_6\setminus0}h_1^\kappa$, where $h_1^\kappa$ is a constant (bounded by $C$) times one monomial. Its six indices are called *the indices of $\kappa$* (with multiplicity). We always order them such that $|q_1|\ge|q_2|\ge\dots\ge|q_6|$. For $x\ge0$ and $L\ge1$ let
$$m_x(v)=\sum_{|n|>x}|v_n|^2,\qquad\theta_L(v)=\sum_{\kappa\in\mathcal R_6\setminus0,\ |q_1|>L}|h_1^\kappa(v)| .$$

**Lemma 8.1 (high harmonics).** *(i) Let $\kappa\in\mathcal R_6\setminus0$ and $x=|q_1|$. Then $x\ge1$, and either $|q_3|\ge x/8$, or $|q_2|>x/2$ and $|q_4|>0.24\sqrt x$.*

*(ii) For $\|v\|_1\le3$ and all $L\ge1$, $B\ge1$*
$$\theta_L(v)\le C\Big(m_{L/2}(v)\,m_{\sqrt L/5}(v)+m_{L/8}(v)^{3/2}\Big)\le CL^{-3},\qquad\sum_{\kappa:\ |q_1|>B}\langle q_1\rangle^2|h_1^\kappa(v)|\le\frac CB .\tag{8.2}$$

*Proof.* (i) We have $\sum\pm q_i=0$ and $\sum\pm q_i^2=0$ with the same three signs $+$ and three signs $-$. Let $b=|q_3|<x/8$. If $q_1,q_2$ had the same sign in these relations, then $x^2\le q_1^2+q_2^2\le3b^2<x^2$, a contradiction. So the signs are opposite, and $\alpha=q_1-q_2$, $\beta=q_1^2-q_2^2$ satisfy $|\alpha|\le4b<x/2$, $|\beta|\le2b^2$, and $\alpha\ne0$ because no index cancels. In particular $|q_2|>x/2$. From $2q_1=\alpha+\beta/\alpha$ we get $2x\le|\alpha|+2b^2/|\alpha|$. With $|\alpha|<x/2$ this gives $|\alpha|<4b^2/(3x)<b/6$, and with $|\alpha|\ge1$ it gives $b^2>\frac34x$. Finally $b\le|\alpha|+|q_4|+|q_5|+|q_6|\le\frac b6+3|q_4|$, so $|q_4|\ge\frac5{18}b>0.24\sqrt x$.

(ii) *If four of the six indices and all signs are fixed, there are at most two possibilities for the other two $(p,q)$:* if $p,q$ have opposite signs, then $p-q\neq0$ and $p^2-q^2$ are given; if they have equal signs, $p+q$ and $p^2+q^2$ are given. We also use $\sum_n|v_n|\le C\|v\|_1\le C$ and $|h_1^\kappa|\le C\prod|v_{q_i}|$.

First let $|q_3|\ge x/8$. For $|q_1|>L$ all of $|q_1|,|q_2|,|q_3|$ are $>L/8$. For fixed $q_4,q_5,q_6$ (and signs) each of $q_1,q_2,q_3$ determines the other two up to two possibilities. So the sum of $|v_{q_1}v_{q_2}v_{q_3}|$ over these triples is at most $\sup_{|n|>L/8}|v_n|\cdot\frac12\sum(|v_{q_1}|^2+|v_{q_2}|^2)\le2m_{L/8}^{1/2}m_{L/8}$. Then we sum over $q_4,q_5,q_6$.

Now let $|q_2|>x/2$ and $|q_4|>0.24\sqrt x$, so that for $|q_1|>L$ we have $|q_1|,|q_2|>L/2$ and $|q_3|,|q_4|>\sqrt L/5$. For fixed $q_5,q_6$ the pair $(q_1,q_2)$ determines $(q_3,q_4)$ up to two possibilities, and conversely. By the Cauchy–Schwarz inequality the sum of $|v_{q_1}v_{q_2}|\,|v_{q_3}v_{q_4}|$ over these quadruples is at most $2m_{L/2}\,m_{\sqrt L/5}$. Then we sum over $q_5,q_6$. This proves the first inequality in (8.2), and the second one follows from $m_x\le9x^{-2}$.

For the last claim let $c_n=\langle n\rangle|v_n|$, $\sum c_n^2\le9$. Since $\langle q_1\rangle\le C\langle q_2\rangle$ in both cases, $\langle q_1\rangle^2|v_{q_1}v_{q_2}|\le Cc_{q_1}c_{q_2}$. In the first case $\sup_{|n|>B/8}|v_n|\le C/B$, and $\sum c_{q_1}c_{q_2}\le C$ over the triples as above. In the second case the sum of $c_{q_1}c_{q_2}|v_{q_3}v_{q_4}|$ over the quadruples is at most $2\sum c_n^2\cdot m_{\sqrt B/5}\le C/B$. $\square$

*Remark.* For general $F\in\mathcal P(C_0)$ the exponent $3$ is optimal for a bound of $\theta_L$ by a power of $L$ which is uniform on the ball of $H^1$: the sextuples $(-x,0,0)\leftrightarrow(-(x-1),-(p+1),p)$ with $x=p^2+p+1$ are resonant, and there are $F$ for which their coefficients in $h_1$ are bounded below. (For $F=0$ all $h_1^\kappa$ vanish.) In the first case of (i), $|q_3|\ge x/8$, also $b:=|q_4|\ge x/48$; this is used only in a comment in Section 11. *Proof:* if $q_1,q_2,q_3$ have the same sign in the relations, then $x^2\le3b^2$. Otherwise the relations have the form $p=q+q'+s$, $p^2=q^2+q'^2+\beta$ with $\{p,q,q'\}=\{q_1,q_2,q_3\}$, $|s|\le3b$ and $|\beta|\le2b^2$, so $|(q+s)(q'+s)|=\frac12|\beta+s^2|\le\frac{11}2b^2$. If $b<x/48$, both factors have modulus at least $\frac x8-\frac x{16}=\frac x{16}$, and therefore $b\ge x/38$, a contradiction.

### 8.2 The geometric lemma and the iteration

**Lemma 8.2 (a point adapted to $J$).** *Let $A=6\sqrt5$. Let $J\in\ell^2(\mathbb Z)$ be real, $L\ge1$ an integer, $r_0>0$. There are $J^*\in\ell^2(\mathbb Z)$ with $J^*_n=J_n$ for $|n|>L$, $|J^*|\le|J|$, and $r\in[r_0,A^{2L+1}r_0]$ such that $|J-J^*|\le r$ and for every $\kappa\in\mathcal R_6$ with support in $[-L,L]$*
$$\text{either}\quad\kappa\cdot J^*=0\quad\text{or}\quad|\kappa\cdot J^*|>12r .$$

*Proof.* This is Lemma 2.1; now all vectors $\kappa$ are supported in $[-L,L]$ and we start with $J^{(0)}=J$. In detail: we construct $J^{(i)}$, $r^{(i)}$ and subspaces $S_i\subset\mathbb R^{[-L,L]}$, $\dim S_i=i$, $J^{(i)}\perp S_i$, $|J-J^{(i)}|\le r^{(i)}$, starting with $J^{(0)}=J$, $S_0=0$, $r^{(0)}=r_0$. If the alternative fails for $(J^{(i)},r^{(i)})$, there is $\kappa\in\mathcal R_6$ supported in $[-L,L]$ with $0<|\kappa\cdot J^{(i)}|\le12r^{(i)}$. Then $\kappa\notin S_i$. Let $\kappa''\ne0$ be the component of $\kappa$ orthogonal to $S_i$, $d_{i+1}=|\kappa''|\le6$, $S_{i+1}=S_i\oplus\mathbb R\kappa''$, $J^{(i+1)}=J^{(i)}-|\kappa''|^{-2}(\kappa''\cdot J^{(i)})\kappa''$. As $\kappa''\cdot J^{(i)}=\kappa\cdot J^{(i)}$, we get $|J^{(i+1)}-J^{(i)}|\le12r^{(i)}/d_{i+1}$. The differences $J^{(i+1)}-J^{(i)}$ are pairwise orthogonal, so $(r^{(i+1)})^2:=(r^{(i)})^2(1+144/d_{i+1}^2)\le180\,(r^{(i)})^2/d_{i+1}^2$ is admissible. Thus $r^{(i)}\le A^ir_0/(d_1\cdots d_i)$ with $A^2=180$, and $d_1\cdots d_i\ge1$ as the square root of a Gram determinant of $i$ linearly independent integer vectors. Since $\dim S_i=i$, the construction stops after at most $2L+1$ steps, and $|J^{(i)}|\le|J|$, since $J^{(i)}$ is the orthogonal projection of $J$ onto $S_i^\perp$. $\square$

**Proposition 8.3.** *There are $C_1,C_2\ge1$ and $\varepsilon_0>0$ such that for every solution with $\|u(0)\|_1\le\varepsilon\le\varepsilon_0$, every integer $L\ge1$, every $r_0\ge C_1\eta^{1/2}$ with $A^{2L+1}r_0\le1$ and all $t\ge0$*
$$|J(t)-J(0)|\ \le\ C_2\int_0^t\Big(\eta^2\,\theta_L(v(\tau))+\frac{\eta^3}{r_0^2}\Big)d\tau+3A^{2L+1}r_0 . \tag{8.3}$$

*Proof.* *One step.* Let $s\ge0$, and let $J^*,r$ be given by Lemma 8.2 for $J=J(v(s))$. Put
$$\mathcal U=\{v\in H^1:\|v\|_1<4,\ |J(v)-J^*|<\tfrac32r\},\qquad\mathcal N=\{\kappa\in\mathcal R_6:|\kappa\cdot J^*|>12r\}.$$
($\mathcal N$ also contains $\kappa$ with indices outside $[-L,L]$.) For $\kappa\in\mathcal N$ and $v\in\mathcal U$ we have $|\kappa\cdot(J(v)-J^*)|\le6\cdot\frac32r<\frac34|\kappa\cdot J^*|$, hence
$$|\kappa\cdot J(v)|\ge\tfrac14|\kappa\cdot J^*|\ge3r,\qquad\rho_\kappa(v):=\frac{\kappa\cdot J^*}{\kappa\cdot J(v)}\in[\tfrac47,4]. \tag{8.4}$$
Let $Q(v)=J^*\cdot J(v)=\sum_nJ^*_nJ_n$ and $Q_1=-\frac1\lambda\sum_{\kappa\in\mathcal N}\rho_\kappa h_1^\kappa$. By (2.4), $\{h_1^\kappa,h_0\}=-i\lambda(\kappa\cdot J)h_1^\kappa$ and $\{Q,h_1^\kappa\}=-i(\kappa\cdot J^*)h_1^\kappa$, while $h_0,Q,\rho_\kappa$ are functions of $J$ and commute. So
$$\{Q,h_1\}+\{Q_1,h_0\}=-i\sum_{\kappa\in\mathcal R_6\setminus\mathcal N}(\kappa\cdot J^*)\,h_1^\kappa=:\mathcal E_{\rm high}(v). \tag{8.5}$$
In $\mathcal E_{\rm high}$ the harmonic $\kappa=0$ and the harmonics supported in $[-L,L]$ do not occur, because $\kappa\cdot J^*=0$ for them (for $\kappa\ne0$ by Lemma 8.2). For the others $|\kappa\cdot J^*|\le12r$. Hence
$$|\mathcal E_{\rm high}(v)|\le12\,r\,\theta_L(v). \tag{8.6}$$
Next, $|Q_1|\le C$ by (1.1), since the coefficients of the monomials are bounded. The derivative of the coefficient is $\partial_{\bar v_l}\rho_\kappa=-\rho_\kappa\kappa_lv_l/(\kappa\cdot J)$, bounded by $C|\kappa_lv_l|/r$; with the estimate (2.2) we get $\|X_{Q_1}\|_1\le C/r$ (note $r\le1$). $Q_1$ is real analytic on $\mathcal U$ and invariant under the flow of $\Lambda$ (Correction S-4 in CORRECTIONS.md applies, with $\mathcal N$ and (8.4) instead of $\mathcal R^*$ and (2.1)). Also $\|X_Q\|_1\le C$. By (1.7), along the solution, as long as it is in $\mathcal U$,
$$\frac d{dt}(Q+\eta Q_1)=\eta^2\mathcal E_{\rm high}+\eta^3\big(\{Q,h_2\}+\{Q_1,h_1\}\big)+\eta^4\{Q_1,h_2\}+\eta^4\{Q+\eta Q_1,R_\varepsilon\}=\eta^2\mathcal E_{\rm high}+O(\eta^3/r).$$
Together with (8.1) and $|J-J^*|^2=|J|^2-2Q+|J^*|^2$ we obtain, as long as $v(\tau)\in\mathcal U$ for $s\le\tau\le t$,
$$|J(t)-J^*|^2\le r^2+C_3\eta+C_3\frac{\eta^3(t-s)}r+24\,r\,\eta^2\int_s^t\theta_L(v(\tau))d\tau. \tag{8.7}$$
We may assume $C_3\ge1$. Put $\omega=24\eta^2\theta_L(v)+C_3\eta^3r_0^{-2}$; along the solution this is a continuous function of the time, because by (8.2), applied with large $L$, the series $\theta_L$ converges uniformly on $\{\|v\|_1\le3\}$. As $1\ge r\ge r_0$, the last two terms of (8.7) are at most $r\int_s^t\omega$. Let $C_1=2C_3^{1/2}$, so that $C_3\eta\le\frac14r_0^2\le\frac14r^2$. As long as $\int_s^t\omega\le\frac r2$, (8.7) gives $|J(t)-J^*|^2\le\frac74r^2<\frac94r^2$. By continuity the solution stays in $\mathcal U$ during this time, and
$$|J(t)-J(s)|\le|J(t)-J^*|+|J^*-J(s)|\le\tfrac52r. \tag{8.8}$$

*Many steps.* Let $s_0=0$, and given $s_i$ let $r_i$ be the number $r$ of the step which starts at $s=s_i$, and $s_{i+1}>s_i$ the time with $\int_{s_i}^{s_{i+1}}\omega=\frac12r_i$; it exists, because $\omega\ge C_3\eta^3r_0^{-2}>0$. Since $\omega$ is bounded and $r_i\ge r_0$, there are only finitely many $s_i$ in $[0,t]$; let $s_m$ be the last one. (8.8) gives
$$|J(t)-J(0)|\le\sum_{i<m}\tfrac52r_i+\tfrac52r_m\le5\int_0^{t}\omega\,d\tau+\tfrac52A^{2L+1}r_0.$$
This is (8.3) with $C_2=\max(120,5C_3)$. $\square$

*Remark.* The point of the proof is that the force of a high harmonic $\kappa\notin\mathcal N$ enters (8.7) only with the factor $\kappa\cdot J^*$, $|\kappa\cdot J^*|\le12r$; the part with the factor $\kappa\cdot J$ is absorbed by the conservation of the energy (8.1). So in the sum over the steps the factor $A^{2L+1}$ does not multiply this force.

### 8.3 Proof of Theorem 4(a)

In this proof $C$ may depend on $\delta$. Let $\delta'\in(0,1)$, $L=\lfloor\delta'\log(1/\eta)/(8\log A)\rfloor-1$ and $r_0=C_1\eta^{1/2}L^{3/2}$. Then $A^{2L+1}\le\eta^{-\delta'/4}$ and $A^{2L+1}r_0\le C\eta^{1/2-\delta'/4}(\log\frac1\eta)^{3/2}\le C\eta^{(1-\delta')/2}$. For small $\varepsilon$ the hypotheses $L\ge1$, $r_0\ge C_1\eta^{1/2}$ and $A^{2L+1}r_0\le1$ of Proposition 8.3 hold. By (8.2), $\eta^2\theta_L+\eta^3r_0^{-2}\le C\eta^2L^{-3}$ for all times. So (8.3) gives
$$|J(t)-J(0)|\le C\frac{\eta^2t}{(\log\frac1\eta)^3}+C\eta^{(1-\delta')/2}.\tag{8.9}$$
By (1.6), i.e. $\sum\langle n\rangle^2|\varepsilon^{-2}|u_n|^2-J_n|\le C\varepsilon^2$ at the times $0$ and $t$, (8.9) with $\delta'=\delta$ gives (7.1).

*The weighted norm.* Since $\{J_n,h_0\}=0$, (1.7) gives $\frac d{dt}J_n=\eta^2\{J_n,h_1\}+\eta^3\{J_n,h_2\}+\eta^4\{J_n,R_\varepsilon\}$. For every $G$ with $\|X_G(v)\|_1\le C$ we have $\sum_n\langle n\rangle^2|\{J_n,G\}(v)|\le2\|v\|_1\|X_G(v)\|_1\le C$. Further $|\{J_n,h_1\}|\le\sum_\kappa|\kappa_n||h_1^\kappa|$, and $\kappa_n\ne0$ implies $|n|\le|q_1|$. So (8.2) gives $\sum_{|n|>B}\langle n\rangle^2|\{J_n,h_1\}(v)|\le6\sum_{|q_1|>B}\langle q_1\rangle^2|h_1^\kappa(v)|\le C/B$ and
$$\sum_{|n|>B}\langle n\rangle^2|J_n(t)-J_n(0)|\le C\eta^2t\,(B^{-1}+\eta)\qquad(B\ge1).$$
For $|n|\le B$ we use $\sum_{|n|\le B}\langle n\rangle^2|J_n(t)-J_n(0)|\le CB^{5/2}|J(t)-J(0)|$ and (8.9) with some $\delta'<\delta$. With $B=(\log\frac1\eta)^{6/7}$, i.e. $B^{5/2}(\log\frac1\eta)^{-3}=B^{-1}$, we obtain
$$\sum_n\langle n\rangle^2|J_n(t)-J_n(0)|\le C\frac{\eta^2t}{(\log\frac1\eta)^{6/7}}+C\eta^{(1-\delta)/2}$$
for small $\varepsilon$, and (7.2) follows with (1.6). $\square$

### 8.4 Proof of Theorem 4(b)

Let $L=\lfloor\log(1/\eta)/(16\log A)\rfloor-1$ and $r_0=\eta^{1/4}$. Then $A^{2L+1}r_0\le\eta^{1/8}$, and for small $\varepsilon$ Proposition 8.3 can be applied; moreover $L\ge25$. With $D(t)=\sup_{0\le\tau\le t}|J(\tau)-J(0)|$ we get
$$D(t)\le C_2\eta^2\int_0^t\theta_L(v(\tau))d\tau+C_2\eta^{5/2}t+3\eta^{1/8}.\tag{8.10}$$

*The tails.* Put $P=w(L/8)+\eta^{1/9}$ and $S=w(\sqrt L/5)+P^{1/2}$; so $\eta^{1/9}\le P\le2$ and $P\le2S$. By (1.6) $\sum_{|n|>x}\langle n\rangle^2J_n(0)\le w(x)+C\eta$. Hence $m_{L/8}(v(0))\le CL^{-2}P$ and $m_{\sqrt L/5}(v(0))\le CL^{-1}S$. The mass $\mathcal M(v)=\sum J_n$ is conserved exactly. Therefore, for $0\le\tau\le t$ and $x\ge1$,
$$m_x(v(\tau))=m_x(v(0))-\sum_{|n|\le x}\big(J_n(\tau)-J_n(0)\big)\le m_x(v(0))+(2x+1)^{1/2}D(t).\tag{8.11}$$
Let $t$ be such that $D(t)\le4L^{-5/2}P$. Then (8.11) gives $m_{L/8}(v(\tau))\le CL^{-2}P$ and $m_{\sqrt L/5}(v(\tau))\le C(L^{-1}S+L^{1/4}L^{-5/2}P)\le CL^{-1}S$, and with (8.2)
$$\theta_L(v(\tau))\le Cm_{L/8}\big(m_{\sqrt L/5}+m_{L/8}^{1/2}\big)\le C_4L^{-3}PS\qquad(0\le\tau\le t).$$
Let also $t\le t_1:=(C_2C_4)^{-1}\eta^{-2}L^{1/2}S^{-1}$. Then the first term on the right side of (8.10) is at most $L^{-5/2}P$. The second one is at most $C\eta^{1/2}L^{1/2}S^{-1}\le C\eta^{1/2-1/18}L^{1/2}$, since $S\ge\eta^{1/18}$, and the third one is $3\eta^{1/8}$. As $P\ge\eta^{1/9}$, the last two terms are together at most $L^{-5/2}P$ for small $\varepsilon$. So $D(t)\le2L^{-5/2}P$. Since $D$ is continuous and $D(0)=0$, we have proved
$$|J(t)-J(0)|\le2L^{-5/2}P\qquad\text{for all }0\le t\le t_1.$$

*The weighted sum.* It follows that $\sum_{|n|\le L/8}\langle n\rangle^2|J_n(t)-J_n(0)|\le CL^{5/2}D(t)\le CP$. By (1.8) with $N=1$, $|\Lambda(v(t))-\Lambda(v(0))|\le C\eta^4t\le C\eta$, and $\mathcal M$ is conserved. So
$$\sum_{|n|>L/8}\langle n\rangle^2J_n(t)\le\sum_{|n|>L/8}\langle n\rangle^2J_n(0)+C\eta+CP\le CP,$$
and altogether $\sum_n\langle n\rangle^2|J_n(t)-J_n(0)|\le CP$ for $0\le t\le t_1$. By (1.6) the same estimate holds for $\varepsilon^{-2}I_n$. Finally $L\ge c'\log\frac1\varepsilon$, so that $L/8\ge c\ell$ and $\sqrt L/5\ge c\sqrt\ell$ for a small absolute constant $c$; since $w$ is nonincreasing, $P\le w(c\ell)+\varepsilon^{2/9}$ and $S\le w(c\sqrt\ell)+w(c\ell)^{1/2}+\varepsilon^{1/9}$. This is (7.3). $\square$

*Proof of Corollary 4.1.* If $|u_n(0)|\le K_0\varepsilon e^{-a|n|^\beta}$ with $0<\beta\le1$, then $w(x)\le C e^{-a x^\beta}$ for $x\ge0$, with $C$ depending on $a,\beta,K_0$. For $\beta=1$ the denominator in (7.3) is at most $Ce^{-c'\sqrt\ell}$ and $w(c\ell)\le C\varepsilon^{ac}$. For $\beta<1$ the denominator is at most $Ce^{-c'\ell^{\beta/2}}$ and $w(c\ell)\le Ce^{-c'\ell^\beta}$. If $\|u(0)\|_s\le K_0\varepsilon$, then $w(x)\le K_0^2x^{-2(s-1)}$, so the denominator is at most $C\ell^{-(s-1)}$. The claims follow after a small change of the constants. $\square$

---

## 9. Proof of Theorem 5

In this section $C,C_1,C_2,\dots$ depend only on $\lambda,C_0$; in particular **not on $N$**. (They are not the constants of Section 8. The index of $Z_i\in\mathcal P_{i+1}$ counts the powers of $\eta$; in Part 1 and in Section 8 this function is called $Z_{2i+2}$.) The structure is that of Sections 1 and 2. We repeat the steps, because now the dependence on $N$ must be followed.

### 9.1 Normal form of the linear flow with explicit constants

Let $\mathcal P_d$, $|P|$ be as in Section 1.1. We regard $w$ and $\bar w$ as independent elements of $H^1$ (complexification); $B_\rho$ is the ball $\|w\|_1,\|\bar w\|_1<\rho$. Since $H^1(\mathbb T)$ is an algebra, there is an absolute constant $E_0\geq1$ such that for $P\in\mathcal P_d$ on $B_\rho$
$$|P|_{\sup}\le|P|(E_0\rho^2)^d,\quad\|X_P\|_1\le d|P|E_0^d\rho^{2d-1},\quad\|DX_P\|\le2d^2|P|E_0^d\rho^{2d-2},\tag{9.1}$$
and by (1.2), for $P\in\mathcal P_d$, $P'\in\mathcal P_{d'}$,
$$\{P,P'\}\in\mathcal P_{d+d'-1},\qquad|\{P,P'\}|\le2dd'|P||P'|.\tag{9.2}$$

With $\eta=\varepsilon^2$ we have $\varepsilon^{-2}H(\varepsilon w)=\Lambda(w)+\sum_{i\ge1}\eta^iP_i(w)$, where $P_i\in\mathcal P_{i+1}$ is the part of $H$ of degree $2i+2$, and $|P_i|\le C_1^i$.

**Lemma 9.1.** *There are $c_1,C>0$ such that for all integers $n_0\ge2$ and all $\varepsilon$ with $\eta n_0^3\le c_1$ there is a real analytic symplectic map $\Phi_\varepsilon:B_5\to B_6$, commuting with gauge rotations and translations, with $\|\Phi_\varepsilon^{\pm1}(w)-w\|_1\le C\eta$ on $B_5$, and*
$$\varepsilon^{-2}H(\varepsilon\Phi_\varepsilon(w))=\Lambda(w)+\sum_{i=1}^{n_0}\eta^iZ_i(w)+R(w),\tag{9.3}$$
*where $Z_i\in\mathcal P_{i+1}$ is real and resonant, $Z_1=\lambda\mathcal M^2-\frac\lambda2\sum|w_n|^4$, $|Z_i|\le C(Cn_0^3)^{i-1}$, $|Z_2|\le C$, and*
$$|R(w)|+\|X_R(w)\|_1\le(C\eta n_0^3)^{n_0+1}\qquad(w\in B_5).$$

*Proof.* *Formal part.* Consider formal power series $G=\sum_{i=1}^{n_0}\eta^iG_i$, $G_i\in\mathcal P_{i+1}$, modulo $\eta^{n_0+1}$, with $\langle G\rangle=\sum_i\varpi^i|G_i|$, $\varpi=1/(256C_1n_0^3)$. (9.2) gives $\langle\{G,G'\}\rangle\le2(n_0+1)^2\langle G\rangle\langle G'\rangle\le8n_0^2\langle G\rangle\langle G'\rangle$. Let $G^{(0)}=\sum_{i\le n_0}\eta^iP_i$; then $a_0:=\langle G^{(0)}\rangle\le2C_1\varpi$. We construct $\chi_j\in\mathcal P_{j+1}$ and
$$\Lambda+G^{(j)}=e^{\eta^j\mathrm{ad}_{\chi_j}}\big(\Lambda+G^{(j-1)}\big),\qquad\mathrm{ad}_\chi G=\{G,\chi\},\qquad j=1,\dots,n_0,$$
such that the terms of order $\le j$ in $G^{(j)}$ are resonant. As in Lemma 1.1 let $\chi_j$ solve $\{\Lambda,\chi_j\}=Z_j-G^{(j-1)}_j$, where $Z_j$ is the resonant part of $G_j^{(j-1)}$; the divisors are non-zero integers, so $|\chi_j|\le|G_j^{(j-1)}|$. Then
$$G^{(j)}=G^{(j-1)}+\eta^j\big(Z_j-G_j^{(j-1)}\big)+\sum_{l\ge1}\tfrac1{l!}\eta^{jl}\mathrm{ad}^l_{\chi_j}G^{(j-1)}+\sum_{l\ge2}\tfrac1{l!}\eta^{jl}\mathrm{ad}^{l-1}_{\chi_j}\big(Z_j-G_j^{(j-1)}\big).$$
The first two terms together have norm at most $a_{j-1}:=\langle G^{(j-1)}\rangle$, because $G_j^{(j-1)}$ is replaced by its resonant part. With $q_j=8n_0^2\varpi^j|\chi_j|\le8n_0^2a_{j-1}$ the two sums are bounded by $2(e^{q_j}-1)a_{j-1}$. If $a_{j-1}\le2a_0$, then $q_j\le32n_0^2C_1\varpi=1/(8n_0)$, so $a_j\le a_{j-1}(1+4q_j)\le a_{j-1}(1+\frac1{2n_0})$. By induction $a_j\le e^{1/2}a_0\le2a_0$ for all $j\le n_0$. Hence
$$|Z_i|,\ |\chi_i|,\ |G^{(j)}_i|\ \le\ 2a_0\varpi^{-i}\le4C_1(256C_1n_0^3)^{i-1}.\tag{9.4}$$
$\chi_1,\chi_2,Z_1,Z_2$ do not depend on $n_0$, so they are bounded by constants; $Z_1$ was computed in Lemma 1.1.

*The maps.* By (9.1) and (9.4), on $B_8$ we have $\|\eta^jX_{\chi_j}\|_1\le(j+1)C\eta(C\eta n_0^3)^{j-1}$ and $\|\eta^jDX_{\chi_j}\|\le(j+1)^2C\eta(C\eta n_0^3)^{j-1}$. If $c_1$ is small, the sums over $j$ are at most $C\eta\le1$. Let $8=\varrho_0\ge\varrho_1\ge\dots\ge\varrho_{n_0}\ge7$ with $\varrho_{j-1}-\varrho_j=\sup_{B_8}\|\eta^jX_{\chi_j}\|_1$. The flow $\Phi^{(j),\tau}$, $0\le\tau\le1$, of $\eta^jX_{\chi_j}$ maps $B_{\varrho_j}$ into $B_{\varrho_{j-1}}$. Let $\Phi^{(j)}$ be the time one map and $\Phi_\varepsilon=\Phi^{(1)}\circ\dots\circ\Phi^{(n_0)}$ on $B_7$. This gives the claims on $\Phi_\varepsilon$ and its inverse. Let $G^{[j]}=\varepsilon^{-2}H(\varepsilon\,\cdot)\circ\Phi^{(1)}\circ\dots\circ\Phi^{(j)}-\Lambda$ on $B_{\varrho_j}$. As $\Lambda\circ\Phi^{(j)}-\Lambda=\int_0^1\eta^j(Z_j-G_j^{(j-1)})\circ\Phi^{(j),\tau}d\tau$ and $X_{G\circ\Phi}=(D\Phi)^{-1}X_G\circ\Phi$, we obtain with $x_j=\sup_{B_{\varrho_j}}\|X_{G^{[j]}}\|_1$
$$x_j\le\big(1+2\sup\|\eta^jDX_{\chi_j}\|\big)\big(x_{j-1}+\sup\|\eta^jX_{Z_j-G_j^{(j-1)}}\|_1\big),\qquad x_0\le C\eta .$$
The sums over $j$ of the two suprema are $\le C\eta$; so $x_{n_0}\le C\eta$. All these functions are given by convergent power series, and $\eta^i$ marks the part of degree $2i+2$. So the terms of order $\le n_0$ of $G^{[n_0]}$ are $\sum\eta^iZ_i$.

*The remainder.* The unscaled objects do not depend on $\varepsilon$: $\Phi_\varepsilon(w)=\varepsilon^{-1}\Phi_{un}(\varepsilon w)$, where $\Phi_{un}$ is composed of the time one maps of the $X_{\chi_j}$, and $R(w)=\varepsilon^{-2}R_{un}(\varepsilon w)$, $X_R(w)=\varepsilon^{-1}X_{R_{un}}(\varepsilon w)$ with $R_{un}=H\circ\Phi_{un}-\Lambda-\sum_{i\le n_0}Z_i$. Let $\varepsilon_*$ be defined by $\eta_*:=\varepsilon_*^2=c_1n_0^{-3}$, and apply the estimates above with $\varepsilon_*$. By (9.1) and (9.4) also $\sum_i\eta_*^i\|X_{Z_i}\|_1\le C\eta_*$ on $B_7$. Hence $\|X_{R_{un}}\|_1\le C\varepsilon_*\eta_*$ on $B_{7\varepsilon_*}$. The Taylor series of $X_{R_{un}}$ at $0$ starts with terms of degree $2n_0+3$. By the Schwarz lemma, for $w\in B_5$ and $\varepsilon\le\varepsilon_*$
$$\|X_R(w)\|_1\le\varepsilon^{-1}C\varepsilon_*\eta_*(\varepsilon/\varepsilon_*)^{2n_0+3}=C\eta_*(\eta/\eta_*)^{n_0+1}\le C(\eta n_0^3/c_1)^{n_0+1},$$
and $|R(w)|\le2\int_0^1\|X_R(\tau w)\|_1\|w\|_1d\tau$. $\square$

### 9.2 Scaled equations

Let $\|u(0)\|_1\le\varepsilon\le\varepsilon_0$, $1\le N\le\varepsilon^{-1/30}$. Then $\|u(t)\|_1\le2\varepsilon$ for all $t$ (Section 1.3). We apply Lemma 9.1 with $n_0=N+2\le3N$; here $\eta n_0^3\le27\varepsilon^{2-1/10}\le c_1$. Put $u=\varepsilon\Phi_\varepsilon(v)$, $J_n=|v_n|^2$. Then $\|v(t)\|_1\le3$ for all $t$, and $v$ satisfies the equations with the Hamiltonian
$$\Lambda+\eta h+R,\qquad h=h_0+\sum_{j=1}^{N+1}\eta^jh_j,\qquad h_0=\lambda\mathcal M^2-\frac\lambda2|J|^2,\qquad h_j=Z_{j+1}\in\mathcal P_{j+2},$$
$$|h_1|\le C,\quad|h_j|\le(CN^3)^j,\qquad|R|+\|X_R\|_1\le\mathcal E:=(C_2\eta N^3)^{N+3}\quad\text{on }B_5.\tag{9.5}$$
As in (1.6),
$$\sum\langle n\rangle^2\big|\varepsilon^{-2}|u_n|^2-|v_n|^2\big|\le C\eta.\tag{9.6}$$
(1.7) holds with $\eta^{N+3}R_\varepsilon$ replaced by $R$. The vector field $X_\Lambda$ is not bounded on $H^1$, but $|\{\Lambda,R\}(v)|=\big|\sum_nn^2(\bar v_n\partial_{\bar v_n}R-v_n\partial_{v_n}R)\big|\le2\|v\|_1\|X_R(v)\|_1$. As $\{\Lambda,h\}=0$, we get $|\Lambda(v(t))-\Lambda(v(0))|\le C|t|\mathcal E$, then $|h(v(t))-h(v(0))|\le C(1+|t|)\mathcal E/\eta$ from the conservation of the energy. On $\|v\|_1\le3$ we have $\sum_{j\ge1}\eta^j|h_j(v)|\le C\eta+C(C\eta N^3)^2\le C\eta$, because $\eta N^6\le1$. As $\mathcal M$ is conserved,
$$\big||J(t)|^2-|J(0)|^2\big|\le C\eta+C(1+|t|)\mathcal E/\eta.\tag{9.7}$$

### 9.3 The point $J^*$ and the rational functions

Let $K=6N$, so $A=\sqrt5K$. Lemma 2.1 and its proof hold with the set $[-L,L]$ replaced by $\mathcal J$ and $2L+1$ by $s$. We apply it to $J(0)=J(v(0))$ and $2r_0$. This is allowed: by (9.6) and (7.4) $\big(\sum_{n\notin\mathcal J}J_n(0)^2\big)^{1/2}\le r_0+C\eta\le2r_0$. We obtain $J^*$, supported in $\mathcal J$, and $r$ with
$$2r_0\le r\le2A^sr_0\le1,\quad|J(0)-J^*|\le r,\quad|J^*|\le|J(0)|\le9,\quad k\cdot J^*=0\ \text{ or }\ |k\cdot J^*|>2Kr\ \text{ for all }k\in\mathcal R_K.\tag{9.8}$$
Let $\mathcal U=\{\|v\|_1<4,\ |J(v)-J^*|<\frac32r\}$ and $\mathcal R^*=\{k\in\mathcal R_K:k\cdot J^*\ne0\}$. On $\mathcal U$ we have $|k\cdot J(v)|\ge\frac12Kr$ for $k\in\mathcal R^*$, so
$$g_k(v):=\frac{Kr/2}{k\cdot J(v)}\in[-1,1]\qquad(k\in\mathcal R^*).$$

A *fraction of type $(d,q)$* is a function on $\mathcal U$ of the form
$$G=\sum_{(n,m)}c(n,m)\,v_{n_1}\cdots v_{n_d}\bar v_{m_1}\cdots\bar v_{m_d}\prod_{i=1}^{q(n,m)}g_{k^{(i)}(n,m)},\qquad k^{(i)}(n,m)\in\mathcal R^*,\quad q(n,m)\le q,$$
where the sum is over $(n,m)\in\mathbb Z^d\times\mathbb Z^d$ with $\sum n_i=\sum m_i$, $\sum n_i^2=\sum m_i^2$, and $[G]:=\sup|c|<\infty$. Let $E\ge1$ be an absolute constant such that for all $d\ge1$ and $\|v\|_1\le4$
$$\sum_{\sum n_i=\sum m_i}|v_{n_1}\cdots\bar v_{m_d}|\le E^d,\qquad\Big\|\Big(\sum_{\sum n_i=\sum m_i,\ m_1=l}|v_{n_1}\cdots v_{n_d}\bar v_{m_2}\cdots\bar v_{m_d}|\Big)_{l}\Big\|_1\le E^d ;$$
it exists because $H^1(\mathbb T)$ is an algebra. For a finite sum $G=\sum_\alpha G_\alpha$ of fractions of types $(d_\alpha,q_\alpha)$ with $d_\alpha\le d$, $q_\alpha\le q$ we write $G\in\mathcal G(d,q)$ and let $\|G\|_{d,q}$ be the infimum of $\sum_\alpha[G_\alpha]E^{d_\alpha}$ over all such representations. It does not increase when $d$ or $q$ increases. On $\mathcal U$ we have for $G\in\mathcal G(d,q)$ and $G'\in\mathcal G(d',q')$:
$$|G|\le\|G\|_{d,q},\qquad\|X_G\|_1\le\Big(d+\frac{8q}r\Big)\|G\|_{d,q},\tag{9.9}$$
$$\{G,G'\}\in\mathcal G(d+d',q+q'+1),\qquad\|\{G,G'\}\|_{d+d',q+q'+1}\le\Big(2dd'+\frac{4(qd'+q'd)}r\Big)\|G\|_{d,q}\,\|G'\|_{d',q'}.\tag{9.10}$$

*Proof of (9.9), (9.10).* It suffices to consider single fractions. The first estimate is clear. We have $\partial_{\bar v_l}g_k=-g_k^2\,\frac2{Kr}\,k_lv_l$, and $\big(\sum\langle l\rangle^2|k_lv_l|^2\big)^{1/2}\le K\|v\|_1\le4K$; so the derivative of one denominator contributes at most $\frac8r[G]E^d$ to $\|X_G\|_1$, and the derivatives of the monomials contribute at most $d[G]E^d$. For the bracket we distinguish three cases. (i) Both derivatives fall on monomials. There are $2dd'$ ways to contract one factor of the first with one factor of the second monomial. The contracted index is determined by the other indices (momentum), the resonance relation is preserved, and so each way gives a fraction of type $(d+d'-1,q+q')$ with coefficients at most $[G][G']$. (ii) One derivative falls on a denominator $g_k$ of $G$ and the other one on the monomial $\mathfrak m'$ of $G'$ with the indices $(n',m')$. Then
$$\{g_k,\mathfrak m'\}=\frac{2i\,\nu}{Kr}\,g_k^2\,\mathfrak m',\qquad\nu=\sum_lk_l\big(\#\{i:m_i'=l\}-\#\{i:n_i'=l\}\big),\qquad|\nu|\le2d'K .$$
So we get a fraction of type $(d+d',q+q'+1)$ with coefficients at most $\frac{4d'}r[G][G']$; there are at most $q$ denominators. The other case is symmetric. (iii) Functions of $J$ commute. $\square$

The regularity of these functions is discussed in Correction S-4 in CORRECTIONS.md. A fraction is the sum of its harmonic components $G_\kappa$ (restrict the sum to the $(n,m)$ with $\sum_i(e_{m_i}-e_{n_i})=\kappa$), and by (2.4)
$$\{G_\kappa,h_0\}=-i\lambda(\kappa\cdot J)G_\kappa,\qquad\{G_\kappa,Q\}=i(\kappa\cdot J^*)G_\kappa,\qquad Q:=J^*\cdot J(v).\tag{9.11}$$
The component $G_\kappa$ depends only on the function $G$: it is a Fourier coefficient of $\theta\mapsto G((e^{i\theta_n}v_n)_n)$, and $\mathcal U$ is invariant under these rotations. In every representation of $G\in\mathcal G(d,q)$ it is obtained by restricting the sums. So for numbers $b_\kappa$ with $|b_\kappa|\le b$ the sum $\sum_\kappa b_\kappa G_\kappa$ is well defined, and $\|\sum_\kappa b_\kappa G_\kappa\|_{d,q}\le b\,\|G\|_{d,q}$.

### 9.4 An approximate integral

**Lemma 9.2.** *There is a constant $c_2>0$ such that with $\varpi:=c_2r^2N^{-5}$ the following holds if $\eta\le\varpi$. There is a function $\widetilde Q$ on $\mathcal U$, invariant under the flow of $\Lambda$, with*
$$|\widetilde Q-Q|\le\frac\eta\varpi\,r,\qquad|\{\widetilde Q,h\}|\le C r^2\Big(\frac\eta\varpi\Big)^{N+1},\qquad\|X_{\widetilde Q}\|_1\le C .$$

*Proof.* We consider formal power series $G=\sum_{j=1}^N\eta^jG_j$ modulo $\eta^{N+1}$ and use
$$\langle G\rangle_0=\sum_j\varpi^j\|G_j\|_{3j,2j-2}\ \text{ if }G_j\in\mathcal G(3j,2j-2),\qquad\langle G\rangle_1=\sum_j\varpi^j\|G_j\|_{3j,2j-1}\ \text{ if }G_j\in\mathcal G(3j,2j-1).$$
By (9.10) a bracket with an element of $\mathcal G(3j,2j-1)$ maps $\mathcal G(3i,2i-2)$ into $\mathcal G(3(i+j),2(i+j)-2)$ and $\mathcal G(3i,2i-1)$ into $\mathcal G(3(i+j),2(i+j)-1)$. In all brackets below to which (9.10) is applied, one factor is in $\mathcal G(3j,2j-1)$, $j\le N$, and the other one is in $\mathcal G(3i,2i-1)$, $i\le N$, or it is some $h_{i}\in\mathcal G(i+2,0)$, $i\le N+1$. For them the factor in (9.10) is at most
$$\Gamma:=66N^2/r .\tag{9.12}$$
By (9.5) $\|h_j\|_{j+2,0}\le|h_j|E^{j+2}\le(C_3N^3)^j$ for $1\le j\le N+1$. We take $c_2\le\min(1,|\lambda|)/(704C_3)$; then
$$a_0:=\sum_{j=1}^{N+1}\varpi^j\|h_j\|_{j+2,0}\le2C_3N^3\varpi=2C_3c_2r^2N^{-2}.$$

*Step 1: normal form.* We construct $\chi_j\in\mathcal G(3j,2j-1)$, $j=1,\dots,N$, such that
$$e^{\eta^N\mathrm{ad}_{\chi_N}}\cdots e^{\eta\,\mathrm{ad}_{\chi_1}}h=h_0+\sum_{j=1}^N\eta^jY_j\ \ (\mathrm{mod}\ \eta^{N+1}),\qquad\{Y_j,Q\}=0.\tag{9.13}$$
Let $h_0+G^{(j-1)}$ be the result of the first $j-1$ steps, $G^{(0)}=\sum_{i\le N}\eta^ih_i$, where the terms of order $<j$ commute with $Q$ and the term of order $i$ is in $\mathcal G(3i,2i-2)$. The harmonics $\kappa\in\mathcal R$ of $G_j:=G^{(j-1)}_j$ satisfy $|\kappa|_1\le6j\le K$. Let $Y_j$ be the sum of the components with $\kappa\cdot J^*=0$; by (9.11) $\{Y_j,Q\}=0$. For the other components $\kappa\in\mathcal R^*$ and we put
$$\chi_j=\sum_{\kappa\in\mathcal R^*}\frac i{\lambda\,\kappa\cdot J}G_{j,\kappa}=\frac{2i}{\lambda Kr}\sum_{\kappa\in\mathcal R^*}g_\kappa G_{j,\kappa},\qquad\|\chi_j\|_{3j,2j-1}\le\frac{\|G_j\|_{3j,2j-2}}{3|\lambda|Nr},\qquad\{h_0,\chi_j\}=Y_j-G_j .$$
Let $q_j=\Gamma\varpi^j\|\chi_j\|_{3j,2j-1}$ and $a_j=\langle G^{(j)}\rangle_0$ for $j\ge1$; note $\langle G^{(0)}\rangle_0\le a_0$. As in the proof of Lemma 9.1 we get $a_j\le a_{j-1}(1+2(e^{q_j}-1))$; the new terms of order $i>j$ are in $\mathcal G(3i,2i-2)$, because $\{h_0,\chi_j\}=Y_j-G_j\in\mathcal G(3j,2j-2)$ and by (9.10). If $a_{j-1}\le2a_0$, then
$$q_j\le\frac{66N^2}r\cdot\frac{2a_0}{3|\lambda|Nr}=\frac{44N}{|\lambda|r^2}a_0\le\frac{88C_3c_2}{|\lambda|N}\le\frac1{8N},$$
so $a_j\le a_{j-1}(1+\frac1{2N})$. By induction $a_j\le2a_0$ for all $j\le N$, and $\sum_{j\le N}q_j\le\frac18$.

*Step 2: definition of $\widetilde Q$.* Let $T$ be the product of exponentials in (9.13), an automorphism of the Poisson algebra of formal power series in $\eta$ whose coefficients are functions on $\mathcal U$. Since $\{Q,Th\}=0$ modulo $\eta^{N+1}$, we have $\{T^{-1}Q,h\}=0$ modulo $\eta^{N+1}$. Let $\widetilde Q=Q+\sum_{j=1}^N\eta^jQ_j$ be the truncation of $T^{-1}Q$. Here $T^{-1}=e^{-\eta\,\mathrm{ad}_{\chi_1}}\cdots e^{-\eta^N\mathrm{ad}_{\chi_N}}$; put $Q^{(N+1)}=Q$, $Q^{(j)}=e^{-\eta^j\mathrm{ad}_{\chi_j}}Q^{(j+1)}$. By (9.11) $\{Q,\chi_j\}$ is obtained from $\chi_j$ by multiplying the components with $-i\kappa\cdot J^*$, and $|\kappa\cdot J^*|\le K|J^*|\le54N$. Hence, modulo $\eta^{N+1}$,
$$\langle Q^{(j)}-Q\rangle_1\le e^{q_j}\langle Q^{(j+1)}-Q\rangle_1+e^{q_j}\,54N\varpi^j\|\chi_j\|_{3j,2j-1} ,$$
$$\langle\widetilde Q-Q\rangle_1\le e^{1/8}\,54N\sum_j\varpi^j\|\chi_j\|_{3j,2j-1}=e^{1/8}\,54N\,\Gamma^{-1}\sum_jq_j\le\frac r{8N}.\tag{9.14}$$
Since $\eta\le\varpi$, this implies $|\widetilde Q-Q|\le\sum_j\eta^j\|Q_j\|_{3j,2j-1}\le\frac\eta\varpi\cdot\frac r{8N}$ on $\mathcal U$. By (9.9), and as $\|X_Q\|_1=\|(J^*_nv_n)\|_1\le36$,
$$\|X_{\widetilde Q}\|_1\le36+\sum_{j\le N}\eta^j\Big(3j+\frac{16j}r\Big)\|Q_j\|_{3j,2j-1}\le36+\frac{19N}r\cdot\frac r{8N}\le39 .$$

*Step 3: the error.* In $\{\widetilde Q,h\}$ the terms of order $\le N$ in $\eta$ vanish. The others are $\eta^i\{Q_j,h_{i-j}\}$ with $N+1\le i\le2N+1$, $0\le j\le N$, $1\le i-j\le N+1$, where $Q_0=Q$. Since $\eta^i\le(\eta/\varpi)^{N+1}\varpi^i$ for $i\geq N+1$, the sum of the terms with $j\ge1$ is bounded by
$$\Big(\frac\eta\varpi\Big)^{N+1}\Gamma\,\langle\widetilde Q-Q\rangle_1\,a_0\le\Big(\frac\eta\varpi\Big)^{N+1}\frac{66N^2}r\cdot\frac r{8N}\cdot\frac{2C_3c_2r^2}{N^2}\le C r^2\Big(\frac\eta\varpi\Big)^{N+1}.$$
For $j=0$ only $\eta^{N+1}\{Q,h_{N+1}\}$ occurs. The harmonics of $h_{N+1}$ satisfy $|\kappa\cdot J^*|\le2(N+3)\cdot9\le72N$, so this term is at most $72N\eta^{N+1}\|h_{N+1}\|_{N+3,0}\le72N(\eta/\varpi)^{N+1}a_0\le Cr^2(\eta/\varpi)^{N+1}$. $\square$

### 9.5 Confinement and end of the proof

Let $|t|\le\varepsilon^{-N-2}$ and suppose that $v(\tau)\in\mathcal U$ for all $\tau$ between $0$ and $t$. We have $r\ge2\varepsilon^{1/3}$ and $N\le\varepsilon^{-1/30}$, so
$$\frac\eta\varpi=\frac{\varepsilon^2N^5}{c_2r^2}\le\frac{\varepsilon^{2-1/6-2/3}}{4c_2}=C_5\,\varepsilon^{7/6}\le\varepsilon,\qquad C_5=\frac1{4c_2},\quad C_5\varepsilon^{1/6}\le1\qquad(\varepsilon\le\varepsilon_0).\tag{9.15}$$
We may take $c_2\le1/C_2$ with the constant $C_2$ of (9.5): this constant was fixed before Lemma 9.2, and Lemma 9.2 remains true if $c_2$ is replaced by a smaller number. Then $C_2\eta N^3\le\eta/\varpi$, so $\mathcal E\le(C_2\eta N^3)^2(\eta/\varpi)^{N+1}$. Since $|t|\le\varepsilon^{-N-2}$, (9.15) gives
$$|t|\,\eta\Big(\frac\eta\varpi\Big)^{N+1}\le\varepsilon^{-N}\varepsilon^{N+1}\big(C_5\varepsilon^{1/6}\big)^{N+1}\le\varepsilon,\qquad\frac{|t|\,\mathcal E}\eta\le(C_2N^3)^2\,|t|\,\eta\Big(\frac\eta\varpi\Big)^{N+1}\le C\varepsilon^{1-1/5}.\tag{9.16}$$
By (1.7) and Lemma 9.2,
$$|Q(t)-Q(0)|\le2\frac\eta\varpi r+|t|\sup_{\mathcal U}\big|\{\widetilde Q,\eta h+R\}\big|\le2\varepsilon r+C|t|\Big(\eta r^2\Big(\frac\eta\varpi\Big)^{N+1}+\mathcal E\Big)\le2\varepsilon r+C\varepsilon r^2+C\varepsilon^{2+4/5} .$$
With (9.7) and (9.16)
$$|J(t)-J^*|^2=|J(t)|^2-2Q(t)+|J^*|^2\le|J(0)-J^*|^2+C\big(\varepsilon^{4/5}+\varepsilon r+\varepsilon r^2\big)\le r^2+C\big(\varepsilon^{4/5}+\varepsilon r+\varepsilon r^2\big)\le\tfrac54r^2$$
for $\varepsilon\le\varepsilon_0$, because $r\ge2\varepsilon^{1/3}$. Since $\frac54<\frac94$ and $\|v(t)\|_1\le3$, a continuity argument shows that $v(t)\in\mathcal U$ for all $|t|\le\varepsilon^{-N-2}$. Hence $|J(t)-J(0)|\le(\sqrt{5/4}+1)r\le\frac52r\le5A^sr_0$. With (9.6) at the times $0$ and $t$ we obtain the first estimate in (7.5), since $2C\eta\le r_0$.

*The weighted sum.* $\sum_{n\in\mathcal J}\langle n\rangle^2|J_n(t)-J_n(0)|\le w_{\mathcal J}\cdot5A^sr_0$. By Section 9.2 and (9.16) $|\Lambda(v(t))-\Lambda(v(0))|\le C|t|\mathcal E\le C\eta$, and $\mathcal M(v)$ is conserved; so
$$\sum_{n\notin\mathcal J}\langle n\rangle^2J_n(t)\le\sum_{n\notin\mathcal J}\langle n\rangle^2J_n(0)+C\eta+5w_{\mathcal J}A^sr_0 .$$
Therefore $\sum_n\langle n\rangle^2|J_n(t)-J_n(0)|\le2\sum_{n\notin\mathcal J}\langle n\rangle^2J_n(0)+C\eta+10w_{\mathcal J}A^sr_0$. With (9.6) at the times $0$ and $t$ this gives the second estimate in (7.5). Theorem 5 is proved. $\square$

### 9.6 Proof of the corollaries

*Corollary 5.1.* Constants $C$ may now depend also on $\delta,g_0,K_0$, but not on $g$. By hypothesis $L=L_g(\varepsilon)\ge L_0$, and $L_0\ge5$, $L_0\ge1/\delta$. The function $l\mapsto l\,g(l)$ is increasing, so $L$ is well defined and $2(L+1)g(L+1)\ge\frac13\log\frac1\varepsilon$. For $n\ge L+1$ we have $ng(n)\ge(L+1)g(L+1)+(n-L-1)g_0$. Hence
$$\varepsilon^{-2}\Big(\sum_{|n|>L}I_n(0)^2\Big)^{1/2}\le CK_0^2e^{-2(L+1)g(L+1)}\le C_6\varepsilon^{1/3},\qquad\varepsilon^{-2}\sum_{|n|>L}\langle n\rangle^2I_n(0)\le CL^2\varepsilon^{1/3}.$$
We apply Theorem 5 with $\mathcal J=[-L,L]\cap\mathbb Z$, $s=2L+1$, $r_0=C_6\varepsilon^{1/3}$ ($C_6\ge1$) and $N=\lfloor\frac1{14}e^{(1-\delta)g(L)}\rfloor\ge1$. As $6\sqrt5<14$, $A=6\sqrt5N\le e^{(1-\delta)g(L)}$, and by the definition of $L$ and $L\ge1/\delta$
$$A^{2L+1}\le\exp\Big((1-\delta)\big(1+\tfrac1{2L}\big)\,2Lg(L)\Big)\le\exp\Big(\big(1-\tfrac\delta2\big)\tfrac13\log\tfrac1\varepsilon\Big)=\varepsilon^{-\frac13+\frac\delta6}.$$
So $A^sr_0\le C_6\varepsilon^{\delta/6}\le\frac12$ for $\varepsilon\le\varepsilon_0$. Moreover $N\le e^{g(L)}\le\varepsilon^{-1/(6L)}\le\varepsilon^{-1/30}$. Thus (7.5) holds for $|t|\le\varepsilon^{-N-2}$. Since $L\le\log(1/\varepsilon)/(6g_0)$ and $w_{\mathcal J}\le CL^{5/2}$, its right side is at most $C\varepsilon^2\big((\log\frac1\varepsilon)^{5/2}\varepsilon^{\delta/6}+(\log\frac1\varepsilon)^2\varepsilon^{1/3}+\varepsilon^2\big)\le\varepsilon^{2+\delta/8}$ for small $\varepsilon$. $\square$

*The examples.* If $g\equiv a\ge g_0$, then $L_g(\varepsilon)\ge L_0$ holds as soon as $2L_0a<\frac13\log\frac1\varepsilon$. If $g(n)=b\log(e+n)$, $g_0=b$, then $L_g(\varepsilon)\ge(\log\frac1\varepsilon)^{1-\delta}$ for small $\varepsilon$, and $e^{(1-\delta)g(L)}\ge(\log\frac1\varepsilon)^{(1-\delta)^2b}$. If $g(n)=\max(1,n^\beta)$, $g_0=1$, then $L_g(\varepsilon)\ge c(\log\frac1\varepsilon)^{1/(1+\beta)}$. Since $\varepsilon^{-N}=\exp(N\log\frac1\varepsilon)$ and $\delta$ is arbitrary, the stated times follow; constant factors are absorbed by a small change of $\delta$ or $c$.

*Remark (data without the factor $\varepsilon$).* Corollary 5.1 remains true if the condition on the data is replaced by $|u_n(0)|\le K_0e^{-|n|g(|n|)}$ and $\|u(0)\|_1\le\varepsilon$, with
$$L=\max\{l:\ 2l\,g(l)<\tfrac73\log\tfrac1\varepsilon\}\ge L_0,\qquad N=\Big\lfloor\tfrac1{14}e^{(1-\delta)g(L)/7}\Big\rfloor\ge1 .$$
Indeed the two tails are then at most $C\varepsilon^{-2}e^{-2(L+1)g(L+1)}\le C\varepsilon^{1/3}$ and $CL^2\varepsilon^{1/3}$; further $A^{2L+1}\le\exp(\frac17(1-\frac\delta2)2Lg(L))\le\varepsilon^{-\frac13+\frac\delta6}$ and $N\le e^{g(L)/7}\le\varepsilon^{-1/(6L)}\le\varepsilon^{-1/30}$. The rest is unchanged. With $g(n)=\max(1,cn^{\beta})$ this contains the class of data of Corollary 1.4 in [B], for periodic boundary conditions, with a time of the same form.

*Corollary 5.2.* Take $r_0=\varepsilon^{1/3}$ and $N=\lfloor\varepsilon^{-1/(30s)}\rfloor\le\varepsilon^{-1/30}$. Then $A^sr_0\le(6\sqrt5)^s\varepsilon^{-1/30+1/3}=(6\sqrt5)^s\varepsilon^{3/10}\le\frac12$ for $\varepsilon\le\varepsilon_0(s)$, and $\varepsilon^{-N}\ge\exp\big((\varepsilon^{-1/(30s)}-1)\log\frac1\varepsilon\big)\ge\exp(\varepsilon^{-1/(30s)})$ for small $\varepsilon$. $\square$

---

## 10. Proof of Theorem 6

**Idea.** In the proof of Theorem 3 the two free directions were spread over blocks of five modes on one side of the frequency axis, and all actions decreased by the factor $B^{-1}$ per block. Now almost all modes on both sides are arranged in one long chain, which loses almost a factor $B$ *per mode* ($B^r$ per block of $d=r+9$ modes). Up to constants and for $r\to\infty$ this is the largest loss which Theorem 1 allows for resonances of order $CB$, and it is the reason for the exponent $1$. A second free direction is necessary, since the actions cannot move along a line without changing the energy. It uses only one mode per block of $d$ modes, and it decreases only by $B^{-1}$ per block. So it is much larger than the size $e^{-2a|n|}$ which is allowed for the data. But at time $0$ the orbit has only a very small component in this direction (of size $\alpha_0$, a power of $\varepsilon$), and this component grows along the orbit up to size $1$.

### 10.1 Blocks, cells and stations

In Section 10 the integer $r\ge1$ is fixed, $d=r+9$, and $c,C>0$ denote constants which depend only on $r$. $\mathcal Q$ is the space of the functions $n\mapsto q(n)$ on $\mathbb Z$, $q$ a polynomial of degree $\le2$; an integer vector $k$ with finite support is in $\mathcal R$ if and only if $k\perp\mathcal Q$. $e_n$ is the unit vector at the frequency $n$. For $t\in\mathbb Z$ the block $[td,(t+1)d)$ is divided into

* the *cell* $I_t=\{td,\dots,td+r+2\}$, the *station* $S_t=\{td+r+3,\dots,td+r+6\}$, the *node* $\nu_t=td+r+7$, and the *reserve frequency* $s_t=td+r+8$.

*Cells.* The orthogonal complement of $\mathcal Q$ in $\mathbb R^{I_t}$ has dimension $r$ and a rational basis. By the Gram–Schmidt process it has a basis of $r$ pairwise orthogonal integer vectors $\eta_{t,1},\dots,\eta_{t,r}$. As $\mathcal Q$ is translation invariant, we can take the translates of one fixed family. So $\eta_{t,i}\in\mathcal R$ and $|\eta_{t,i}|_1\le C$. We number the cells in the order $I_0,I_{-1},I_1,I_{-2},I_2,\dots$: the cell number $u\ge1$ is $I_{t(u)}$ with $t(u)=\frac{u-1}2$ for odd $u$ and $t(u)=-\frac u2$ for even $u$. For $j=(u-1)r+i$ with $u\ge1$, $1\le i\le r$, let $\eta_j=\eta_{t(u),i}$. The vectors $\eta_1,\eta_2,\dots$ are pairwise orthogonal.

*Stations.* On a station we use the vectors $h=(1,1,1,2)$ and $\mathsf k=(-1,3,-3,1)$. $\mathsf k$ spans the orthogonal complement of $\mathcal Q$ in $\mathbb R^{S_t}$, and $\mathsf k\cdot h=1$. Hence:

*For every $t$ and every integer vector $z$ with finite support there is exactly one $T_tz\in\mathbb Z^{S_t}$ with $T_tz\perp h$ and $z-T_tz\in\mathcal R$. $T_t$ is linear, and $|T_tz|_1\le C|z|_1$ if the support of $z$ is contained in the blocks with the numbers $t-3,\dots,t+3$.* $\hfill(10.1)$

Indeed, let $n_0$ be the first element of $S_t$ and $M_j=\sum_nz_n(n-n_0)^j$. Since $l^2\equiv l$ mod $2$, $z_2'=\frac12(M_2-M_1)$ is an integer. The vector $z'=(M_0-z_1'-z_2',z_1',z_2',0)$ with $z'_1=M_1-2z'_2$ satisfies $z-z'\perp\mathcal Q$. The other vectors in $\mathbb Z^{S_t}$ with this property are $z'+l\,\mathsf k$, $l\in\mathbb Z$, and exactly one of them is orthogonal to $h$, namely that with $l=-z'\cdot h$. We extend $T_t$ to rational vectors by linearity.

With the help of $T_t$ we define the integer vectors $y_t$, $\mathbf f_i$ and $\zeta_{t,j}$. All of them are in $\mathcal R$, have $|\cdot|_1\le C$, and are *orthogonal to $h$ on every station*. (The auxiliary vectors $a_i,a_i^*$ are only in $h^\perp\subset\mathbb R^{S_0}$.)

* $y_t=e_{\nu_t}-T_te_{\nu_t}$, $t\ge1$ (this is $e_{\nu_t}$ plus the vector $(-4,11,-9,1)$ on $S_t$).
* Let $a_i=T_0e_{\nu_{i-2}}$, $i=0,1,2$. These three vectors are linearly independent, because their products with $q\in\mathcal Q$ are $q(\nu_{-2}),q(\nu_{-1}),q(\nu_0)$. So they are a basis of the space $h^\perp\subset\mathbb R^{S_0}$. Let $a_0^*,a_1^*,a_2^*$ be the dual basis of the same space, $a_i^*\cdot a_j=\delta_{ij}$. These vectors are rational; let $d_0\in\mathbb N$, depending only on $r$, be such that $d_0a_i^*\in\mathbb Z^{S_0}$. Put
$$\mathbf f_i=d_0(a_i^*-T_1a_i^*)\quad(i=0,1,2),\qquad\mathbf f_i=d_0\,y_{i-2}\quad(i\ge3).$$
* $\zeta_{t,j}=z_{t,j}-T_{t+1}z_{t,j}$, $t\ge1$, $j=1,2,3$, where $z_{t,1},z_{t,2},z_{t,3}$ is a basis of the lattice $\mathbb Z^{S_t}\cap h^\perp$ (translates of one fixed basis).

### 10.2 Linear algebra

Let $B\ge4$ and $m\ge5$ be integers and $\kappa=B^{-m}$.

*A sequence with vanishing moments.* Let $w_i=B^{-i}$ for $0\le i\le m-1$ and $w_i=0$ for all other $i\in\mathbb Z$, and
$$\xi_i=-w_i+3w_{i-1}-3w_{i-2}+w_{i-3} .$$
Since this is a third difference, $\sum_i\xi_iq(i)=0$ for $q\in\mathcal Q$. We have $\xi_i=0$ for $i<0$ and for $i>m+2$, $\xi_0=-1$, $\xi_1=3-\frac1B$, $\xi_2=-3+\frac3B-\frac1{B^2}$,
$$\xi_i=(1-\tfrac1B)^3B^{3-i}\ (3\le i\le m-1),\quad\xi_m=\frac{B^2-3B+3}{B^{m-1}},\quad\xi_{m+1}=\frac{B-3}{B^{m-1}},\quad\xi_{m+2}=\frac1{B^{m-1}} .$$
As $B\ge4$, this gives
$$\tfrac14B^{3-i}\le\xi_i\le B^{3-i}\qquad(3\le i\le m+2).\tag{10.2}$$
The sequence satisfies the $m+2$ equations $\mathsf r_i(\xi)=0$, $0\le i\le m+1$, where
$$\begin{aligned}&\mathsf r_0(\xi)=B\xi_1+(3B-1)\xi_0,\quad\mathsf r_1(\xi)=B\xi_2-\xi_1-3B\xi_0,\quad\mathsf r_2(\xi)=B\xi_3-\xi_2+B\xi_0,\\&\mathsf r_i(\xi)=B\xi_{i+1}-\xi_i\ (3\le i\le m-2),\quad\mathsf r_{m-1}(\xi)=B\xi_m-\xi_{m-1}-\xi_{m+2},\\&\mathsf r_m(\xi)=B\xi_{m+1}-\xi_m+3\xi_{m+2},\quad\mathsf r_{m+1}(\xi)=(B-3)\xi_{m+2}-\xi_{m+1}.\end{aligned}\tag{10.3}$$
Indeed $Bw_{i+1}-w_i$ is $B$ for $i=-1$, $-B^{-(m-1)}$ for $i=m-1$ and $0$ otherwise. If we take third differences and use $\xi_0=-1$, $\xi_{m+2}=B^{-(m-1)}$, we get (10.3). *Every solution of the equations (10.3) is a multiple of $\xi$:* the equations number $m+1,m,\dots,3$ determine $\xi_{m+1},\dots,\xi_3$ from $\xi_{m+2}$, and the first three give $\xi_2=B\xi_3+B\xi_0$, $\xi_1=B\xi_2-3B\xi_0$ and then $-(B-1)^3\xi_0=B^3\xi_3$.

*Locks, couplings, free directions.* Let $\mathsf r_i(\mathbf f)$, $0\le i\le m+1$, be the vector which we get from (10.3) if we replace the numbers $\xi_j$ by the vectors $\mathbf f_j$. Let
$$\mathcal K=\mathcal K_{B,m}=\{B\eta_{j+1}-\eta_j:1\le j\le2mr-1\}\cup\{\mathsf r_i(\mathbf f):0\le i\le m+1\}\cup\{\zeta_{t,j}:1\le t\le m-1,\ j=1,2,3\},$$
$$Y_1=\eta_{2mr},\qquad Y_2=y_m,\qquad E_1=\sum_{j=1}^{2mr}\frac{B^{-(j-1)}}{|\eta_j|^2}\,\eta_j,\qquad E_2=\sum_{i=0}^2\xi_ia_i+\sum_{t=1}^m\xi_{t+2}\,e_{\nu_t}.$$
All these vectors are supported in $\mathcal C=\bigcup_{-m\le t\le m-1}I_t\cup\bigcup_{0\le t\le m}S_t\cup\{\nu_1,\dots,\nu_m\}$. On $\mathcal C$ let
$$J^0=B^{-(u-1)r}\ \text{on the cell number }u\ (1\le u\le2m),\qquad J^0=B^{-2rt}h\ \text{on }S_t\ (0\le t\le m),\qquad J^0_{\nu_t}=0 .\tag{10.4}$$

**Lemma 10.1.** *Let $V=\operatorname{span}\mathcal K$ and $U=\operatorname{span}(E_1,E_2)$.*

*(a) The elements of $\mathcal K$ are linearly independent, $V\perp U$, $E_1\perp E_2$, $V\oplus U=V+\mathbb RY_1+\mathbb RY_2$, and $J^0\perp V\oplus U$.*

*(b) $Y_1\cdot E_1=B^{-(2mr-1)}$, $Y_2\cdot E_2=B^{-(m-1)}$, $Y_1\cdot E_2=Y_2\cdot E_1=0$, and $c\le|E_1|,|E_2|\le C$.*

*(c) On the cell number $u$ we have $|E_{1,n}|\le2B^{-(u-1)r}$ and $E_{2,n}=0$; on $S_0$ $|E_{2,n}|\le C$; $\frac14B^{-(t-1)}\le E_{2,\nu_t}=\xi_{t+2}\le B^{-(t-1)}$; all other components of $E_1,E_2$ vanish.*

*(d) $|k|_1\le CB$ for $k\in\mathcal K$, every $n$ belongs to the support of at most $C$ elements of $\mathcal K$, and $\sum_{k\in\mathcal K}(k\cdot Q)^2\ge\kappa^{C}|Q|^2$ for $Q\in V$.*

*Proof.* (a) Let $V_1$ be the span of the vectors $B\eta_{j+1}-\eta_j$ and $V_2$ the span of the $\mathsf r_i(\mathbf f)$ and $\zeta_{t,j}$. $V_1,E_1,Y_1$ live on the cells, and $V_2,E_2,Y_2$ on the other frequencies of $\mathcal C$.

*First chain.* The vectors $B\eta_{j+1}-\eta_j$ ($1\le j<2mr$) and $\eta_{2mr}=Y_1$ form a basis of $\operatorname{span}(\eta_1,\dots,\eta_{2mr})\ni E_1$. As $\eta_j\cdot E_1=B^{-(j-1)}$, we have $(B\eta_{j+1}-\eta_j)\cdot E_1=0$. So $V_1\oplus\mathbb RE_1=V_1+\mathbb RY_1$. $J^0$ is constant on every cell, hence orthogonal to all $\eta_j$.

*Second chain.* Let $\mathbb H_2$ be the space of all vectors $x$ on $S_0\cup\dots\cup S_m\cup\{\nu_1,\dots,\nu_m\}$ with $x\perp\mathcal Q$ and $x|_{S_t}\perp h$ for $0\le t\le m$. $\dim\mathbb H_2\ge4(m+1)+m-3-(m+1)=4m$. All $\mathsf r_i(\mathbf f),\zeta_{t,j}$ and $Y_2$ are in $\mathbb H_2$. Also $E_2\in\mathbb H_2$: for $q\in\mathcal Q$ we have $a_i\cdot q=q(\nu_{i-2})$, so $E_2\cdot q=\sum_i\xi_iq(\nu_{i-2})=0$, because $i\mapsto q(\nu_{i-2})$ is a quadratic polynomial. Next, $\mathbf f_i\cdot E_2=d_0\xi_i$ for $0\le i\le m+2$: $E_2$ vanishes on $S_t$, $t\ge1$, so for $i\le2$ the product is $d_0a_i^*\cdot\sum_j\xi_ja_j=d_0\xi_i$, and for $i\ge3$ it is $d_0E_{2,\nu_{i-2}}=d_0\xi_i$. Hence $\mathsf r_i(\mathbf f)\cdot E_2=d_0\mathsf r_i(\xi)=0$. Clearly $\zeta_{t,j}\cdot E_2=0$. So $E_2\perp V_2$.

*Claim: if $x\in\mathbb H_2$ and $x\perp V_2$, then $x\in\mathbb RE_2$.* Let $\mathsf P$ be the orthogonal projection of $\mathbb R^{S_t}$ onto $h^\perp$. As $\mathsf k\cdot h\ne0$, $h$ is not the restriction of an element of $\mathcal Q$; so $q\mapsto\mathsf P(q|_{S_t})$ is injective on $\mathcal Q$, and by dimension it is bijective from $\mathcal Q$ to $h^\perp\subset\mathbb R^{S_t}$. Let $q_t\in\mathcal Q$ be such that $x|_{S_t}=\mathsf P(q_t|_{S_t})$, $1\le t\le m$. For $1\le t\le m-1$
$$0=\zeta_{t,j}\cdot x=z_{t,j}\cdot q_t-T_{t+1}z_{t,j}\cdot q_{t+1}=z_{t,j}\cdot(q_t-q_{t+1}),$$
since $z_{t,j}-T_{t+1}z_{t,j}\perp\mathcal Q$. As the $z_{t,j}$ span $h^\perp$, $\mathsf P((q_t-q_{t+1})|_{S_t})=0$, so $q_t=q_{t+1}$. Hence there is one $q\in\mathcal Q$ with $x|_{S_t}=\mathsf P(q|_{S_t})$ for $1\le t\le m$. Let $x'=x-q$ on $S_0\cup\{\nu_1,\dots,\nu_m\}$. For $i\geq 3$ we get $\mathbf f_i\cdot x=d_0(x_{\nu_{i-2}}-T_{i-2}e_{\nu_{i-2}}\cdot q)=d_0x'_{\nu_{i-2}}$, and for $i\le2$ we get $\mathbf f_i\cdot x=d_0(a_i^*\cdot x-T_1a_i^*\cdot q)=d_0a_i^*\cdot x'|_{S_0}$. The equations $0=\mathsf r_i(\mathbf f)\cdot x=\mathsf r_i\big((\mathbf f_j\cdot x)_j\big)$ and the uniqueness in (10.3) show that there is $\tau\in\mathbb R$ with $\mathbf f_i\cdot x=d_0\tau\xi_i$ for all $i$. So $x_{\nu_t}=q(\nu_t)+\tau\xi_{t+2}$, and $\mathsf P(x'|_{S_0})=\tau\sum_{i\le2}\xi_ia_i$, i.e. $x|_{S_0}=\mathsf P(q|_{S_0})+\tau E_2|_{S_0}$. Therefore $x-\tau E_2$ is equal to $q$ at the nodes and to $\mathsf P(q|_{S_t})$ on the stations. But $x-\tau E_2\perp\mathcal Q$, so $0=(x-\tau E_2)\cdot q=\sum_tq(\nu_t)^2+\sum_t|\mathsf P(q|_{S_t})|^2$. Hence $q=0$ and $x=\tau E_2$. This proves the claim.

By the claim $\dim V_2\ge\dim\mathbb H_2-1\ge4m-1$. But $V_2$ is spanned by $(m+2)+3(m-1)=4m-1$ vectors. So they are linearly independent, $\dim\mathbb H_2=4m$ and $\mathbb H_2=V_2\oplus\mathbb RE_2$. As $Y_2\in\mathbb H_2$ and $Y_2\cdot E_2=\xi_{m+2}\ne0$, also $\mathbb H_2=V_2+\mathbb RY_2$. Finally $J^0$ is a multiple of $h$ on every station and $0$ at the nodes, so $J^0\perp\mathbb H_2$.

(b), (c) On the cell number $u$ we have $|E_{1,n}|\le\sum_{i=1}^rB^{-(u-1)r-(i-1)}\le\frac43B^{-(u-1)r}$, because $|\eta|_\infty\le|\eta|^2$ for an integer vector $\eta$. So $|E_1|\le C$, and $|E_1|\ge E_1\cdot\eta_1/|\eta_1|\ge c$. The rest follows from the definitions, from (10.2), and from $|E_2|\ge\xi_3\ge\frac14$.

(d) The first two claims are obvious. The Gram matrix $\Gamma$ of $\mathcal K$ is an integer positive definite matrix, so $\det\Gamma\ge1$. By the first two claims its eigenvalues are at most $CB^2$. The number of elements of $\mathcal K$ is at most $Cm$; so the smallest eigenvalue is at least $(CB^2)^{-Cm}\ge\kappa^{C'}$. For $Q=\sum c_kk$ we have $\sum_k(k\cdot Q)^2=|\Gamma c|^2\ge\kappa^{C'}c\cdot\Gamma c=\kappa^{C'}|Q|^2$. $\square$

### 10.3 The perturbation

For $k\in\mathcal R$ let $z_k(w)=\prod_{k_\nu>0}\bar w_\nu^{k_\nu}\prod_{k_\nu<0}w_\nu^{-k_\nu}$ as in Section 4.1; so $z_k=\prod_\nu I_\nu^{|k_\nu|/2}e^{ik\cdot\theta}$. Let $k_P$ be the vector $\mathsf k=(-1,3,-3,1)$ on the station $S_{-1}$. The numbers $\mathsf G=2\max(|Y_1|_1,|Y_2|_1)$ and $\mathsf j_b=\mathsf G-2|Y_b|_1\ge0$, $b=1,2$, depend only on $r$, because $Y_1$ and $Y_2$ are translates of fixed vectors. For integers $B\ge4$ and $m=2^i$, $i\ge B$, let $\mathcal K_{B,m},Y_1,Y_2$ be as in 10.2, let $s(B,m)$ be the reserve frequency of the block number $(i+B)^2+B$, and
$$\mathcal W_{B,m}=(\operatorname{Im}z_{k_P})^2\Big(1+\sum_{b=1,2}\beta_b\,|w_s|^{2\mathsf j_b}\operatorname{Re}(z_{Y_b}^4)\Big)+\sum_{k\in\mathcal K_{B,m}}\big(\operatorname{Im}(z_k^2)\big)^2,\qquad s=s(B,m),\tag{10.5}$$
$$P(w)=\lambda\sum_{B\ge4}\ \sum_{m=2^i,\,i\ge B}|w_{s(B,m)}|^2\,\mathcal W_{B,m}(w).\tag{10.6}$$
The numbers $\beta_b=\beta_b(B,m)\in(0,1]$ are fixed in 10.4, for all these pairs $(B,m)$, by a formula which contains only $B$, $m$ and $r$.

The number $(i+B)^2+B$ determines $i+B$ and $B$, since $B<2(i+B)+1$. So the frequencies $s(B,m)$ are pairwise distinct, and they occur in none of the vectors $k_P,Y_b,k$. Hence a monomial of $P$ determines $(B,m)$. For fixed $(B,m)$ the monomials $z_k^4,\bar z_k^4$ belonging to different $k$ are different, and $|z_k|^4$ can be the same for at most $C$ elements $k$ of $\mathcal K_{B,m}$, by Lemma 10.1(d). So all coefficients of $P$ are bounded by $C|\lambda|$. $P$ is real, contains only resonant monomials with zero momentum, and starts with degree $18$, since $|k_P|_1=8$ and $|k|_1\ge6$ for $0\ne k\in\mathcal R$. (*Proof of the last claim:* $|k|_1$ is even, because $\sum k_n=0$. The support of $k$ has at least four elements, by the Vandermonde determinant. If $|k|_1=4$, then $k=e_{n_1}+e_{n_2}-e_{n_3}-e_{n_4}$ with four different frequencies, $n_1+n_2=n_3+n_4$ and $n_1^2+n_2^2=n_3^2+n_4^2$; this implies $\{n_1,n_2\}=\{n_3,n_4\}$, a contradiction.)

*Definition of $F$.* We take $F$ as in (4.4) with the present $P$ (see also Correction T-6): $\Phi$ is the time one map of one real $\chi\in\mathcal P_2$, $H_\lambda\circ\Phi=\Lambda+Z_4+R_6$, and
$$H=(\Lambda+Z_4+P)\circ\Phi^{-1}=H_\lambda+F,\qquad F=(P-R_6)\circ\Phi^{-1}\in\mathcal P(C_0),\qquad C_0=C_0(\lambda,r).$$
The proof of $F\in\mathcal P(C_0)$ in 4.1 uses only the bound for the coefficients of $P$. If $w(t)$ is a solution for $\Lambda+Z_4+P$, small in $H^1$, then $u=\Phi(w)$ is a solution for $H_\lambda+F$. The function $F$ depends on $\lambda$ and $r$, not on $a$.

### 10.4 The slow system and the parameters

*Conventions.* $C,c>0$ depend only on $r$ (they may change from line to line). Let $a>0$ be given. From now on $B$ is fixed,
$$B=\max\big(4,\lfloor e^{ad/r}\rfloor+2\big),\qquad a'=\frac rd\log B>a.\tag{10.7}$$
$D$ denotes positive numbers which are bounded by $CB$ (they may change from line to line), and $C_B$ constants which depend on $r$ and $B$. $m=2^i$, $i\ge B$, is a large parameter and $\kappa=B^{-m}$. "$m\ge m_0$" means that $m$ is large enough, depending on $r,B,\lambda$ and on the other constants which have been fixed.

*The slow system.* Let $s=s(B,m)$ and let $\mathcal A=S_{-1}\cup\mathcal C\cup\{s\}$. The space $\{w_\nu=0\ \forall\nu\notin\mathcal A\}$ is invariant, since all terms of (10.6) with $(B',m')\ne(B,m)$ vanish there to second order. On this space $P=\lambda|w_s|^2\mathcal W_{B,m}$, and $I_s$ is constant. As in 4.2 we put $I_\nu=\varepsilon^2J_\nu$, $\sigma=-\lambda\varepsilon^2t$, $\vartheta_\nu=\theta_\nu+\frac{\nu^2+2\lambda\mathcal M}{\lambda\varepsilon^2}\sigma$ and get the equations
$$\frac{d\vartheta}{d\sigma}=\frac{\partial\mathsf H}{\partial J},\quad\frac{dJ}{d\sigma}=-\frac{\partial\mathsf H}{\partial\vartheta},\qquad\mathsf H=\tfrac12|J|^2-\mathsf W(J,\vartheta),\qquad\mathsf W=\frac P{\lambda\varepsilon^4}.\tag{10.8}$$
Put $\mathsf j=J_s$ (constant), $m_P(J)=\prod_\nu J_\nu^{|k_{P,\nu}|}$, $m_b(J)=\prod_\nu J_\nu^{2|Y_{b,\nu}|}$ and $m_k(J)=\prod_\nu J_\nu^{2|k_\nu|}$ for $k\in\mathcal K$. Then
$$\begin{aligned}\mathsf W={}&\mathsf j\,\varepsilon^{14}\,m_P(J)\sin^2(k_P\cdot\vartheta)\Big[1+\varepsilon^{2\mathsf G}\sum_{b=1,2}\beta_b\,\mathsf j^{\,\mathsf j_b}m_b(J)\cos(4Y_b\cdot\vartheta)\Big]\\&+\sum_{k\in\mathcal K}\mathsf j\,\varepsilon^{4|k|_1-2}\,m_k(J)\sin^2(2k\cdot\vartheta).\end{aligned}\tag{10.9}$$
From now on $J,\vartheta$ denote the components with frequencies in $\mathcal A\setminus\{s\}$.

*Parameters, first part.*

* $\mathsf j=e^{-2a'|s|}$. As $|s|\le C(\log m+B)^2$, we have $\kappa^{1/1000}\le\mathsf j\le1$ for $m\ge m_0$.
* Given a small $\varepsilon$ we choose $m=2^i$ with $\kappa^{1/40}\le\varepsilon\le\kappa^{1/80}$, i.e. $m\frac{\log B}{80}\le\log\frac1\varepsilon\le m\frac{\log B}{40}$. This is possible because the quotient of the two bounds for $m$ is $2$; and $m\to\infty$ as $\varepsilon\to0$.
* $\mu=\mathsf j\,\varepsilon^{14}$. So $\kappa^{2/5}\le\mu\le\kappa^{1/8}$.

*The arc.* Let $\hat e_i=E_i/|E_i|$, $e(\alpha)=\cos\alpha\,\hat e_1+\sin\alpha\,\hat e_2$, and
$$\alpha_0=\kappa^{2r-1},\qquad\alpha_1=\frac\pi4,\qquad\mathfrak E=\{e(\alpha):\tfrac12\alpha_0\le\alpha\le\tfrac\pi3\}.$$
We shall find an orbit along which the vector $J$ is close to $J^0+Re(\alpha)$ while $\alpha$ grows from $\alpha_0$ to $\alpha_1$. By Lemma 10.1(b),(c) we can fix $R=R(r)\in(0,\frac1{16}]$ such that for every unit vector $e\in U$ we have $|Re_n|\le\frac12J_n^0$ for all $n$ in the cells and in $S_0$. For $e=e(\alpha)$ the components of $J^0+Re$ are
$$\begin{aligned}&\in\big[\tfrac12B^{-(u-1)r},\tfrac32B^{-(u-1)r}\big]\ \text{on the cell number }u,\qquad\in[\tfrac12,3]\ \text{on }S_0,\\&=B^{-2rt}h\ \text{on }S_t\ (1\le t\le m),\qquad=R\sin\alpha\,\frac{\xi_{t+2}}{|E_2|}\ \text{at }\nu_t\ (1\le t\le m).\end{aligned}\tag{10.10}$$
For $\nu\in\mathcal C$ let $J_\nu^-$ and $J_\nu^+$ be the minimum and the maximum of $(J^0+Re)_\nu$ over $e\in\mathfrak E$; for $\nu\in S_{-1}$ let $J^\pm_\nu=1$. By (10.10) and (10.2), for $m\ge m_0$,
$$\kappa^{2r+1}\le J^-_\nu\le J^+_\nu\le3 .\tag{10.11}$$

*Parameters, second part.*

* $\beta=\beta_0B$ with an integer $\beta_0$ which depends only on $r$ and is fixed in (10.17). $\varsigma=\kappa^\beta\varepsilon^{2\mathsf G}$; this is the strength of the coupling. We have $\kappa^{\beta+C}\le\varsigma\le\kappa^\beta$.
* $\beta_b=\min\big\{1,\ \kappa^\beta\big(\mathsf j^{\,\mathsf j_b}m_b(J^0+Re(\alpha_1))\big)^{-1}\big\}$. This is the definition for *every* pair $(B,m)$ in (10.6), also for those with $m<m_0$; so $\beta_b\in(0,1]$ in all cases. For $m\ge m_0$ the minimum is the second number, because by (10.11), $\mathsf j\ge\kappa^{1/1000}$ and $|Y_b|_1\le C$ this number is $\le\kappa^{\beta-C}\le1$ if $\beta_0$ is large enough. $\beta_b$ depends only on $B,m$ and $r$ (and not on $a$), since $\mathsf j=B^{-2r|s(B,m)|/d}$ by (10.7).

So $\varepsilon^{2\mathsf G}\beta_b\,\mathsf j^{\,\mathsf j_b}m_b(J)=\varsigma\,m_b(J)/m_b(J^0+Re(\alpha_1))$.

### 10.5 Reduction and truncation

On $S_{-1}$ let $J^0=1$. Let $\mathbb H=V\oplus U\oplus\mathbb Rk_P$. By Lemma 10.1(a) and $k_P\cdot J^0=0$ we have $J^0\perp\mathbb H$, and the three summands are pairwise orthogonal. In (10.9) $\vartheta$ enters only through $k\cdot\vartheta$ with vectors $k\in\mathbb H$; here we use $Y_1,Y_2\in V\oplus U$. So $dJ/d\sigma\in\mathbb H$, and $J^0+\mathbb H$ is invariant. Write $J=J^0+p$, $p\in\mathbb H$, and let $x$ be the orthogonal projection of $\vartheta$ to $\mathbb H$. Then $\frac12|J|^2=\frac12|J^0|^2+\frac12|p|^2$ and
$$\frac{dx}{d\sigma}=\partial_p\mathsf H,\qquad\frac{dp}{d\sigma}=-\partial_x\mathsf H,\qquad\mathsf H(p,x)=\tfrac12|p|^2-\mathsf W(J^0+p,x)\quad\text{on }\mathbb H\times\mathbb H.\tag{10.12}$$
We use the coordinates
$$x=Q+X+\tfrac q{20}k_P,\qquad p=p_V+p_U+\varpi k_P,\qquad Q,p_V\in V,\ X,p_U\in U,\ q,\varpi\in\mathbb R.$$
So $q=k_P\cdot x$, $|p|^2=|p_V|^2+|p_U|^2+20\varpi^2$, and for $v=(\dot Q,\dot X,\dot q)$ we have $p\cdot v=p_V\cdot\dot Q+p_U\cdot\dot X+\varpi\dot q$ and $|v|^2=|\dot Q|^2+|\dot X|^2+\dot q^2/20$. On $S_{-1}$ $J=(1-\varpi,1+3\varpi,1-3\varpi,1+\varpi)$, hence $m_P=(1-\varpi^2)(1-9\varpi^2)^3$.

*Truncation.* For $\nu\in\mathcal A\setminus\{s\}$ let $\Upsilon_\nu\in C^\infty(\mathbb R)$ be a function with values in $[\frac14J_\nu^-,4J_\nu^+]$ and with
$$\Upsilon_\nu(y)=y\ \text{ for }\ \tfrac12J_\nu^-\le y\le2J_\nu^+,\qquad|\Upsilon_\nu'|\le C,\qquad|\Upsilon_\nu\Upsilon_\nu''|\le C.$$
In (10.9) we replace $J_\nu$ by $J_\nu^{tr}=\Upsilon_\nu(J_\nu)$ and keep the names $\mathsf W,\mathsf H$. We shall see in 10.10 that the orbit which we construct stays in the region where the truncation has no effect. We write
$$\mathsf W=\mathsf W_P+\mathsf W_L,\qquad\mathsf W_P=\mu\,m_P(\varpi)\Big(1+\varsigma\sum_{b=1,2}A_b(p)\cos\varphi_b(x)\Big)\sin^2q,\qquad\mathsf W_L=\sum_{k\in\mathcal K}w_k(p)\sin^2(2k\cdot Q),\tag{10.13}$$
$$A_b(p)=\frac{m_b(J^{tr})}{m_b(J^0+Re(\alpha_1))},\qquad\varphi_b(x)=4Y_b\cdot(Q+X),\qquad w_k(p)=\mathsf j\,\varepsilon^{4|k|_1-2}m_k(J^{tr}).$$
$A_b$ and $w_k$ depend only on $p_V+p_U$, and $m_P$ only on $\varpi$. Note $k\cdot x=k\cdot Q$ for $k\in\mathcal K$, since $\mathcal K\subset V$.

All exponents in $m_b$ and $m_k$ are $\ge2$. If $n_\nu\ge2$ and $\sum n_\nu\le CB$, then $\prod(J_\nu^{tr})^{n_\nu}$ and its derivatives with respect to $J$ of order one and two are bounded by $C_B$; this follows from $J_\nu^{tr}\le12$ and the properties of $\Upsilon_\nu$. (For $m_P$ the same holds, because $J^\pm_\nu=1$ on $S_{-1}$.) This gives the following bounds for $m\ge m_0$.

* (W1) $c\le m_P\le C$; $A_b\ge0$; $A_b,|\partial_pA_b|,|\partial_p^2A_b|\le\kappa^{-C}$; and $\varsigma\sum_bA_b\le\frac12$ if $\beta_0$ is large. So $c\mu\sin^2q\le\mathsf W_P\le C\mu\sin^2q$ and $\mathsf W\ge0$.
* (W2) $\sum_{k\in\mathcal K}(w_k+|\partial_pw_k|+|\partial^2_pw_k|)\le\kappa^{1/20}\mu$. Indeed $|k|_1\ge6$, so the sum is at most $Cm\,C_B\,\mathsf j\,\varepsilon^{22}=CmC_B\,\varepsilon^8\mu$, and $\varepsilon^8\le\kappa^{1/10}$.
* (W3) Consequently $\mathsf W,|\partial_p\mathsf W|,|\partial^2_p\mathsf W|\le C\mu$, and $\frac12\le\partial_p^2\mathsf H\le\frac32$ as quadratic forms. Also $\mathsf W_L\le4\max_{\mathcal K}|k|^2\sum_kw_k|Q|^2\le\mu|Q|^2$, and $|\partial_x\mathsf W|\le1$.
* (W4) By (10.11) $w_k\ge\mathsf j\,\varepsilon^{4|k|_1}(\frac14\kappa^{2r+1})^{2|k|_1}\ge\kappa^D$. Let $r_1=c/B$ with $2|k|r_1\le\frac\pi2$ for all $k\in\mathcal K$. For $|Q|\le r_1$ we have $\sin^2(2k\cdot Q)\ge\frac4{\pi^2}(2k\cdot Q)^2$, so Lemma 10.1(d) gives, with $c_*=\kappa^{D_*}$,
$$\mathsf W_L(p,x)\ge c_*^2|Q|^2\qquad(|Q|\le r_1,\ p\in\mathbb H)\tag{10.14}$$
if $D_*=D$ is large enough.

*The coupling on the arc.* For $e=e(\alpha)\in\mathfrak E$ the truncation is inactive at $p=Re$. By (10.10), and since $Y_2$ is supported in $S_m\cup\{\nu_m\}$ and has the entry $1$ at $\nu_m$, we have
$$A_1(Re)\in[c,C],\qquad A_2(Re)=\Big(\frac{\sin\alpha}{\sin\alpha_1}\Big)^2=2\sin^2\alpha.\tag{10.15}$$
Put
$$a_*(e)=\min\big(A_1(Re),A_2(Re)\big),\qquad a_{**}=\min_{\mathfrak E}a_*,\qquad f_e=-\sum_bA_b(Re),\qquad f_{\max}=4+\max_{e\in\mathfrak E}|f_e| .$$
So $f_{\max}\le C$, $c\sin^2\alpha\le a_*(e)\le C$, $A_2(Re)\le Ca_*(e)$ and $a_{**}\ge\kappa^{4r}$ for $m\ge m_0$. For $Q=0$ and $X=X_1\hat e_1+X_2\hat e_2$ we have by Lemma 10.1(b)
$$\varphi_b(0,X)=\kappa_bX_b,\qquad\kappa_1=\frac{4B^{-(2mr-1)}}{|E_1|}\in[c\kappa^{2r},CB\kappa^{2r}],\qquad\kappa_2=\frac{4B^{-(m-1)}}{|E_2|}\in[c\kappa,CB\kappa].\tag{10.16}$$

*Parameters, third part.* First $D_*$ is chosen such that (10.14) holds and such that
$$|A_b(p')-A_b(p)|\le\kappa^{-C}|p'-p|\ \text{ implies }\ |A_b(p')-A_b(p)|\le10^{-4}a_{**}\ \text{ for }|p'-p|\le c_* .$$
Then let $\rho_Q>0$ be given by $\rho_Q^2=8f_{\max}\,\varsigma\sqrt\mu/c_*$. Here $\varsigma\le\kappa^\beta$. So, given any finite number of constants $C$ and numbers $D$, we can choose $\beta_0$ (depending only on $r$) such that for every $B\ge4$ and all $m\ge m_0$
$$\varsigma\kappa^{-C}\le1,\qquad\rho_Q\le\kappa^{D}c_* .\tag{10.17}$$
In particular we use: $\beta_b\le1$, $\varsigma\sum_bA_b\le\frac12$, $\varsigma\mu\,\kappa^{-C}\le a_{**}$, $\varsigma\sqrt\mu\le\rho_Q^2\le\kappa^{10}c_*$, and $C\rho_Q^{2/3}\le\frac12\kappa^{2r+1}$. The remaining parameters are
$$\ell=\kappa^{-M_1},\qquad N_0=\Big\lceil\big(c_6\,\kappa_1a_{**}\,\varsigma\sqrt\mu\big)^{-1}\Big\rceil,\qquad\delta_e=\frac{\alpha_1-\alpha_0}{N_0},\tag{10.18}$$
with $c_6=c$ and $M_1=D$, which are fixed in 10.9 in this order. The order of all choices is: $r$; $R$; the function $D_*=D_*(B)\le CB$; the integer $\beta_0$ (one number for all $B$; then $F$ is fixed); $a$ and with it $B$; $c_4$ (Lemma 10.8), $c_6$, $M_1=M_1(B)\le CB$; $m_0$, which may also depend on $\lambda$. This is possible because all numbers $D$ are bounded by $CB$ with $C=C(r)$. It is the reason why $F$ does not depend on $a$, and it gives the bound for $M$ in 10.10.

### 10.6 The Jacobi metric

Let $\mathsf E=\frac12R^2$. For $x,v\in\mathbb H$ let
$$D_x=\{p\in\mathbb H:\mathsf H(p,x)\le\mathsf E\},\qquad\mathcal L(x,v)=\max_{p\in D_x}p\cdot v .$$
$D_x$ is compact and strictly convex by (W3), and contains $0$ in its interior. For $m\ge m_0$
$$\{|p|^2\le R^2+2\inf_{p'}\mathsf W(p',x)\}\subset D_x\subset\{|p|^2\le R^2+2\sup_{p'}\mathsf W(p',x)\}\subset\{|p|\le2R\},\qquad R|v|\le\mathcal L(x,v)\le2R|v|.\tag{10.19}$$
For a Lipschitz curve $\gamma:[t_1,t_2]\to\mathbb H$ let $\mathcal L(\gamma)=\int\mathcal L(\gamma,\dot\gamma)dt$; it does not depend on the (oriented) parametrization. Let $\mathsf d(x,x')$ be the infimum of $\mathcal L(\gamma)$ over the curves from $x$ to $x'$. "Curve" always means Lipschitz curve, "length" without addition means Euclidean length. $\mathcal L$ and $\mathsf d$ are in general not symmetric.

**Lemma 10.2.** *(i) For all $x,x'$ there is a curve from $x$ to $x'$ with $\mathcal L(\gamma)=\mathsf d(x,x')$ ("minimal curve"). (ii) If a curve is locally minimizing (every interior point has a neighbouring arc around it which is minimal between its end points), then with a suitable parametrization it is smooth and it is the $x$-component of a solution $(p,x)(\sigma)$ of (10.12) with $\mathsf H=\mathsf E$, and $p\cdot x'=\mathcal L(x,x')$.*

*Proof.* This is the Maupertuis–Jacobi principle. $\partial D_x=\{\mathsf H(\cdot,x)=\mathsf E\}$ is a smooth hypersurface with positive curvature, depending smoothly on $x$, and $0$ is an interior point of $D_x$. So $\mathcal L$ is a smooth Finsler metric with strongly convex indicatrices, complete by (10.19); this gives (i) and the smoothness in (ii). The geodesics are the projections of the orbits of the dual norm $\mathcal L^*(x,p)=\inf\{\tau>0:p/\tau\in D_x\}$ on $\{\mathcal L^*=1\}=\{\mathsf H=\mathsf E\}$. Two Hamiltonians which have the same regular energy surface have the same orbits on it up to parametrization, and here $\partial_p\mathcal L^*$ and $\partial_p\mathsf H$ are both outer normals of $D_x$. $\square$

*Excess.* For a unit vector $e\in U$ we have $|Re|=R$, so $Re\in D_x$ for all $x$ and $\mathcal L(x,v)\ge Re\cdot v$. For a curve $\gamma$ from $x$ to $x'$ let
$$\mathcal E_e(\gamma)=\mathcal L(\gamma)-R\,e\cdot(X(x')-X(x))\ \ge\ 0 .$$
The excess is additive under concatenation. Let $\Pi_j=\{Q=0,\ q=\pi j\}$, $j\in\mathbb Z$. For $x\in\Pi_j$ we have $\mathsf W(\cdot,x)=0$ and $\mathcal L(x,v)=R|v|$.

For $Q\in V$, $v^\circ\in V\oplus U$ let $\Phi_Q(p_\perp)=\frac12|p_\perp|^2-\mathsf W_L(p_\perp,Q)$ on $V\oplus U$ and $\mathcal L^\circ(Q,v^\circ)=\max\{p_\perp\cdot v^\circ:\Phi_Q(p_\perp)\le\mathsf E\}$. As $\mathsf W_L$ does not depend on $\varpi$, this is $\mathcal L(x^\circ,v^\circ)$ for all $x^\circ=(Q,X,\pi j)$.

**Lemma 10.3.** *Let $m\ge m_0$, $x=(Q,X,q)$, $v=(v^\circ,\dot q)$ with $v^\circ=(\dot Q,\dot X)$, and let $e\in U$ be a unit vector.*

*(a) $\mathcal L(x,v)-Re\cdot v\ge c\mu\sin^2q\,|v|$, and if $|Q|\le r_1$, then $\mathcal L(x,v)-Re\cdot v\ge c\,c_*^2(|Q|^2+\sin^2q)|v|$.*

*(b) If $|Q|+|q-\pi j|\le\delta\le2$, there are a curve from $x$ to $\Pi_j$ and a curve from $\Pi_j$ to $x$ with excess $\mathcal E_e\le C\delta^2$ and with displacement of $X$ equal to $e$.*

*(c) $\mathcal L(x,v)\ge\mathcal L^\circ(Q,v^\circ)+c\mu\sin^2q\,|v^\circ|$.*

*(d) If $v^\circ\ne0$, then $\mathcal L(x,v)\le\mathcal L^\circ(Q,v^\circ)+C\big(\mu\sin^2q\,|v^\circ|+\dot q^2/|v^\circ|\big)$.*

*Proof.* (a) By (10.19) $\mathcal L(x,v)\ge(R^2+2\inf_p\mathsf W)^{1/2}|v|\ge(R+c\inf_p\mathsf W)|v|$, and $Re\cdot v\le R|v|$. We use (W1), (10.14) and $c_*^2\le\mu$; the last inequality follows from (10.14) and (W3), which give $c_*^2|Q|^2\le\mathsf W_L\le\mu|Q|^2$ for $0<|Q|\le r_1$.

(b) Take the straight path from $x$ to $(0,X+e,\pi j)$, parametrized by $[0,1]$. On it $\mathsf W\le C\mu\delta^2$ by (W1), (W3), and $|v|^2\le1+2\delta^2$. By (10.19) $\mathcal L(x,v)\le(R^2+C\mu\delta^2)^{1/2}|v|\le R+C\delta^2$, while $Re\cdot v=R$. The other curve is the straight path from $(0,X-e,\pi j)$ to $x$.

(c) For $v^\circ=0$ this is trivial. Let $v^\circ\ne0$ and let $p^\circ$ be the maximizer for $\mathcal L^\circ(Q,v^\circ)$; $\Phi_Q(p^\circ)=\mathsf E$, $|p^\circ|\le2R$. Let $\tau=c'\mu\sin^2q$ and $p=(1+\tau)p^\circ$. Then $\mathsf H(p,x)=\Phi_Q(p)-\mathsf W_P(p,x)\le\mathsf E+C\tau-c\mu\sin^2q\le\mathsf E$ if $c'$ is small. So $\mathcal L(x,v)\ge p\cdot v=(1+\tau)\mathcal L^\circ(Q,v^\circ)$, and $\mathcal L^\circ(Q,v^\circ)\ge R|v^\circ|$.

(d) Let $p=p_\perp+\varpi k_P\in D_x$. Then $\Phi_Q(p_\perp)+10\varpi^2\le\mathsf E+C\mu\sin^2q$. The function $\Phi_Q$ is convex, and at the maximizer $p^\circ$ we have $\nabla\Phi_Q(p^\circ)=\frac{|\nabla\Phi_Q(p^\circ)|}{|v^\circ|}v^\circ$. Here $|\nabla\Phi_Q(p^\circ)|\ge R/4$, because $\mathsf E\le\Phi_Q(p^\circ)-\Phi_Q(0)\le\nabla\Phi_Q(p^\circ)\cdot p^\circ$ and $|p^\circ|\le2R$; also $|\nabla\Phi_Q(p^\circ)|\le3R$. So $v^\circ\cdot(p_\perp-p^\circ)\le\frac{|v^\circ|}{|\nabla\Phi_Q(p^\circ)|}(\Phi_Q(p_\perp)-\mathsf E)\le C|v^\circ|\mu\sin^2q-c|v^\circ|\varpi^2$, and
$$p\cdot v=p_\perp\cdot v^\circ+\varpi\dot q\le\mathcal L^\circ(Q,v^\circ)+C|v^\circ|\mu\sin^2q-c|v^\circ|\varpi^2+\varpi\dot q,$$
which gives (d). $\square$

### 10.7 Subsolutions and test curves

*The pendulum function.* For $|f|\le f_{\max}$ let $\varpi_f(q)\ge0$ be the solution of
$$10\,\varpi^2=\mu\,m_P(\varpi)(1+\varsigma f)\sin^2q,\qquad0\le\varpi\le\tfrac16.\tag{10.20}$$
On $[0,\frac16]$ the truncation is inactive and $m_P(\varpi)=(1-\varpi^2)(1-9\varpi^2)^3$ is decreasing, so for $m\ge m_0$ the solution exists and is unique. With the smooth inverse function $\varrho(z)=z/\sqrt{10}+O(z^3)$ of $\varpi\mapsto\sqrt{10}\,\varpi\,m_P(\varpi)^{-1/2}$ we have $\varpi_f(q)=\varrho\big(\sqrt{(1+\varsigma f)\mu}\,|\sin q|\big)$. Let
$$\mathcal S_f(q)=\int_0^q\varpi_f,\qquad S(f)=\int_0^\pi\varpi_f=2\int_{\pi/2}^\pi\varpi_f .$$
$\mathcal S_f$ is $C^1$ and increasing, and for $m\ge m_0$
$$c\sqrt\mu|\sin q|\le\varpi_f(q)\le C\sqrt\mu|\sin q|,\qquad0.3\,\varsigma\sqrt\mu\,(f'-f)\le S(f')-S(f)\le0.35\,\varsigma\sqrt\mu\,(f'-f)\quad(f\le f'),\tag{10.21}$$
because $\frac{dS}{df}=\int_0^\pi\varrho'(\cdot)\frac{\varsigma\sqrt\mu\sin q}{2\sqrt{1+\varsigma f}}dq=\frac{\varsigma\sqrt\mu}{\sqrt{10}}(1+O(\mu+\varsigma))$.

*The lock function.* $\mathcal C_*(Q)=\frac12c_*\min(|Q|,r_1)^2$; it is Lipschitz, and $|\nabla\mathcal C_*|=c_*|Q|1_{|Q|<r_1}\le c_*$ almost everywhere.

**Lemma 10.4.** *Let $m\ge m_0$, $e\in\mathfrak E$, and let $\gamma:[t_1,t_2]\to\mathbb H$ be a curve. Let $f\in[-f_{\max},f_{\max}]$ be such that $f=-f_{\max}$, or*
$$\sum_bA_b(Re)\cos\varphi_b\ge f+10^{-3}a_*(e)\quad\text{along }\gamma .$$
*Then $\mathcal E_e(\gamma)\ge|\mathcal S_f(q(t_2))-\mathcal S_f(q(t_1))|+|\mathcal C_*(Q(t_2))-\mathcal C_*(Q(t_1))|$.*

*Proof.* Let $\iota,\iota'\in\{\pm1\}$ be the signs of the two differences. At a point $x$ of $\gamma$ with $|Q|\ne r_1$ let $p=Re+\iota\varpi_f(q)k_P+\iota'\nabla\mathcal C_*(Q)$. The three terms are orthogonal, and $m_P(-\varpi)=m_P(\varpi)$. By the choice of $D_*$ we have $|A_b(p)-A_b(Re)|\le10^{-4}a_*(e)$. So $\sum_bA_b(p)\cos\varphi_b\ge f$; for $f=-f_{\max}$ this holds because $\sum_bA_b(Re)\le f_{\max}-4$. By (10.20) and (10.14)
$$\mathsf W(p,x)\ge\mu m_P(\varpi_f)(1+\varsigma f)\sin^2q+c_*^2|Q|^21_{|Q|<r_1}\ge10\varpi_f^2+\tfrac12|\nabla\mathcal C_*(Q)|^2,$$
so $\mathsf H(p,x)\le\frac12R^2=\mathsf E$, i.e. $p\in D_x$. Therefore $\mathcal L(\gamma,\dot\gamma)\ge p\cdot\dot\gamma=Re\cdot\dot X+\iota\frac d{dt}\mathcal S_f(q)+\iota'\frac d{dt}\mathcal C_*(Q)$ at almost all such times. At almost all times with $|Q|=r_1$ we have $\frac d{dt}|Q|^2=0$, and the same inequality holds with $p=Re+\iota\varpi_fk_P$. Integrate. $\square$

*Upper bounds.* For a point $\mathsf g=(Q_0,X_0,\pi(l+\frac12))$, $l\in\mathbb Z$, and a unit vector $e\in U$ let
$$S_e^+(\mathsf g)=\inf\{\mathcal E_e(\gamma):\gamma\text{ from }\mathsf g\text{ to }\Pi_{l+1}\},\qquad S_e^-(\mathsf g)=\inf\{\mathcal E_e(\gamma):\gamma\text{ from }\Pi_l\text{ to }\mathsf g\}.$$

**Lemma 10.5.** *Let $m\ge m_0$, $e\in\mathfrak E$, $|Q_0|\le\rho_Q$, $f^*\in[-f_{\max},f_{\max}]$ and $\varrho_*\ge R$ be such that*
$$\sum_bA_b(Re)\cos\varphi_b\le f^*-10^{-3}a_*(e)\quad\text{at all points with }|Q|\le|Q_0|,\ X=X_0+\tau e,\ 0\le\tau\le\varrho_* .\tag{10.22}$$
*Then $S_e^+(\mathsf g)\le\frac12S(f^*)+C|Q_0|^2+Ce^{-c\sqrt\mu\varrho_*}$. The same holds for $S_e^-(\mathsf g)$ if (10.22) holds for $-\varrho_*\le\tau\le0$. In particular*
$$S_e^\pm(\mathsf g)\le\tfrac12S(f_{\max})+C|Q_0|^2 .\tag{10.23}$$

*Proof.* Let $q(\sigma)$, $\sigma\ge0$, be the solution of $q'=20\varpi-\mu m_P'(\varpi)(1+\varsigma f^*)\sin^2q$ with $\varpi=\varpi_{f^*}(q)$, $q(0)=\pi(l+\frac12)$. As $m_P'\le0$ on $[0,\frac16]$, $q'\ge20\varpi_{f^*}(q)\ge c\sqrt\mu|\sin q|$; so $q$ increases to $\pi(l+1)$ and $\pi(l+1)-q(\sigma)\le2e^{-c\sqrt\mu\sigma}$. Consider the curve
$$x(\sigma)=\big((1-\sigma)_+Q_0,\ X_0+R\sigma e,\ q(\sigma)\big),\qquad0\le\sigma\le\varrho_*/R .$$
Let $p^*=Re+\varpi_{f^*}(q)k_P$ and $v_0=(0,Re,q')$. Then $v_0$ is the gradient at $p^*$ of $\mathsf H_*(p)=\frac12|p|^2-\mu m_P(\varpi)(1+\varsigma f^*)\sin^2q$, and $\mathsf H_*(p^*)=\mathsf E$ by (10.20). We claim
$$\mathcal L(x,x')\le p^*\cdot v_0+3|Q_0|^21_{\sigma\le1}.\tag{10.24}$$
Let $p\in D_x$ and $\mathsf H_1(p)=\frac12|p|^2-\mathsf W_P(p,x)$. Then $\mathsf H_1(p)\le\mathsf E+\mathsf W_L(p,x)\le\mathsf E+\mu|Q|^2$. Moreover
$$\mathsf H_1-\mathsf H_*=\mu m_P(\varpi)\varsigma\Big[f^*-\sum_bA_b(p)\cos\varphi_b(x)\Big]\sin^2q .$$
As $A_b(p^*)=A_b(Re)$, (10.22) gives $\mathsf H_1(p^*)=\mathsf E+\Delta$ with $\Delta\ge c\,a_*(e)\mu\varsigma\sin^2q$, and by (W1) $\partial_p\mathsf H_1(p^*)=v_0+\zeta$ with $|\zeta|\le\kappa^{-C}\mu\varsigma\sin^2q$. The Hessian of $\mathsf H_1$ is $\ge\frac12$. Hence
$$v_0\cdot(p-p^*)\le\mathsf H_1(p)-\mathsf H_1(p^*)-\tfrac14|p-p^*|^2+|\zeta||p-p^*|\le\mu|Q|^2-\Delta-\tfrac14|p-p^*|^2+|\zeta||p-p^*| .$$
Since $p^*\perp V$, also $p\cdot Q'\le|Q'||p-p^*|$. Adding, and using $(|\zeta|+|Q'|)y-\frac14y^2\le2|\zeta|^2+2|Q'|^2$, we get $p\cdot x'\le p^*\cdot v_0+\mu|Q|^2-\Delta+2|\zeta|^2+2|Q'|^2$. Here $2|\zeta|^2\le\kappa^{-C}\mu\varsigma\cdot\mu\varsigma\sin^2q\le\Delta$ by (10.17), and $|Q|,|Q'|\le|Q_0|1_{\sigma\le1}$. This proves (10.24).

By (10.24) the excess of the curve is at most $\int\varpi_{f^*}(q)q'd\sigma+3|Q_0|^2\le\frac12S(f^*)+3|Q_0|^2$. Its end point has $Q=0$ and distance $\le2e^{-c\sqrt\mu\varrho_*/R}$ from $\Pi_{l+1}$, and we use Lemma 10.3(b). For $S_e^-$ we use the curve $\big((1+\sigma)_+Q_0,X_0+R\sigma e,q(\sigma)\big)$, $-\varrho_*/R\le\sigma\le0$, with the same differential equation for $q$; now $q(\sigma)\to\pi l$ as $\sigma\to-\infty$. Finally (10.22) holds for $f^*=f_{\max}$ and all $\varrho_*$, because $\sum_bA_b(Re)\le f_{\max}-4$ and $a_*(e)\le A_2(Re)\le2$. $\square$

### 10.8 The minimal excess functions

Let $C_3=2C+1$, where $C$ is the constant of (10.23).

**Lemma 10.6 (confinement).** *Let $m\ge m_0$ and $e\in\mathfrak E$. Let $\gamma$ be a curve from $x_1$ to $x_2$ such that one of the following holds:*

*(A) $q(x_1)=\pi(l+\frac12)$, $|Q(x_1)|\le\rho_Q$, $x_2\in\Pi_{l+1}$ and $\mathcal E_e(\gamma)\le\frac12S(f_{\max})+C_3\rho_Q^2$;*

*(A') $x_1\in\Pi_l$, $q(x_2)=\pi(l+\frac12)$, $|Q(x_2)|\le\rho_Q$ and $\mathcal E_e(\gamma)\le\frac12S(f_{\max})+C_3\rho_Q^2$;*

*(B) $q(x_1)=\pi(l+\frac12)$, $q(x_2)=\pi(l+\frac32)$, $|Q(x_1)|,|Q(x_2)|\le\rho_Q$ and $\mathcal E_e(\gamma)\le S(f_{\max})+C_3\rho_Q^2$.*

*Then along $\gamma$ we have $|Q|\le\kappa^4<r_1$, and $q$ stays in the interval between $q(x_1)$ and $q(x_2)$ enlarged by $0.1$ on both sides.*

*Proof.* Let $x$ be a point of $\gamma$. We apply Lemma 10.4 with $f=-f_{\max}$ to the two arcs of $\gamma$ before and after $x$. Let $h=\mathcal S_{-f_{\max}}(q(x))$, $h_i=\mathcal S_{-f_{\max}}(q(x_i))$; in the cases (A), (A') $h_2-h_1=\frac12S(-f_{\max})$, in the case (B) $h_2-h_1=S(-f_{\max})$. We have $|h-h_1|+|h_2-h|=h_2-h_1+2\operatorname{dist}(h,[h_1,h_2])$, and $\mathcal C_*(Q(x_i))\le\frac12c_*\rho_Q^2$. By (10.21) $S(f_{\max})-S(-f_{\max})\le C\varsigma\sqrt\mu\le C\rho_Q^2$. So
$$2\operatorname{dist}(h,[h_1,h_2])+2\,\mathcal C_*(Q(x))\le C\rho_Q^2 .$$
Hence $\min(|Q(x)|,r_1)^2\le C\rho_Q^2/c_*\le C\kappa^{10}$, i.e. $|Q(x)|\le\kappa^4$. If $q(x)$ were at distance $>0.1$ from the interval, then $\operatorname{dist}(h,[h_1,h_2])\ge c\sqrt\mu\ge c\kappa^{1/5}$ by (10.21), a contradiction to $\rho_Q^2\le\kappa^{10}$. $\square$

In particular, under (A) or (B) a point $x$ of $\gamma$ with $|\sin q|\le\frac12$ satisfies $|q-\pi(l+1)|\le2|\sin q|$; under (A') $|q-\pi l|\le2|\sin q|$.

**Lemma 10.7.** *Let $D_1=2D_*+1$ and $m\ge m_0$. Let $\mathsf g,\mathsf g'$ be points with $q(\mathsf g)=\pi(l+\frac12)$, $q(\mathsf g')=\pi(l+\frac32)$, $|Q(\mathsf g)|,|Q(\mathsf g')|\le\rho_Q$, and let $e,e'\in\mathfrak E$.*

*(a) For every $\varrho\ge\kappa^{-D_1}$ there is a curve from $\mathsf g$ to $\Pi_{l+1}$ with $\mathcal E_e\le S^+_e(\mathsf g)+\kappa^{-D_1}/\varrho$ and with displacement of $X$ at most $\varrho$. The same holds for $S_e^-(\mathsf g)$ and curves from $\Pi_l$ to $\mathsf g$.*

*(b) If $|e-e'|\le\kappa^{2D_1}$, then $|S^\pm_e(\mathsf g)-S^\pm_{e'}(\mathsf g)|\le2\kappa^{-D_1}|e-e'|^{1/2}$.*

*(c) Let $X(\mathsf g')-X(\mathsf g)=\ell'e$ with $\frac12\ell\le\ell'\le2\ell$, where $\ell=\kappa^{-M_1}$, $M_1\ge3D_1$ and $\kappa^{-D_1-1}\ell^{-1/3}\le\rho_Q^2$. Then*
$$|\mathsf d(\mathsf g,\mathsf g')-R\ell'-S_e^+(\mathsf g)-S_e^-(\mathsf g')|\le\kappa^{-D_1-1}\ell^{-1/3},$$
*and every minimal curve $\gamma$ from $\mathsf g$ to $\mathsf g'$ satisfies $\mathcal E_e(\gamma)\le S(f_{\max})+C_3\rho_Q^2$.*

*Proof.* (a) Let $0<\delta'\le\rho_Q^2$ and let $\gamma$ be a curve from $\mathsf g$ to $\Pi_{l+1}$ with $\mathcal E_e(\gamma)\le S_e^+(\mathsf g)+\delta'$. By (10.23) it is of type (A), so Lemma 10.6 applies. Let $\delta_1\le\frac12$ and let $x$ be the first point on $\gamma$ with $|Q|^2+\sin^2q\le\delta_1^2$. By Lemma 10.3(a) the arc before $x$ has length at most $\mathcal E_e(\gamma)/(c\,c_*^2\delta_1^2)\le c_*^{-2}\delta_1^{-2}$, since $\mathcal E_e(\gamma)\le C\sqrt\mu$. At $x$ we have $|Q|+|q-\pi(l+1)|\le3\delta_1$. We replace the rest of $\gamma$ by the curve of Lemma 10.3(b). The new curve has excess $\le S_e^+(\mathsf g)+\delta'+C\delta_1^2$ and displacement at most $c_*^{-2}\delta_1^{-2}+1$. Take $\delta_1^2=2c_*^{-2}/\varrho$ and $\delta'$ small.

(b) For the curve $\gamma$ of (a) we have $S^+_{e'}(\mathsf g)\le\mathcal E_{e'}(\gamma)\le\mathcal E_e(\gamma)+R|e-e'|\varrho\le S_e^+(\mathsf g)+\kappa^{-D_1}/\varrho+|e-e'|\varrho$. Take $\varrho=|e-e'|^{-1/2}$ and exchange $e$ and $e'$.

(c) *Upper bound.* Let $\varrho=\ell^{1/3}$. Take the curves of (a) for $S_e^+(\mathsf g)$ and $S_e^-(\mathsf g')$, with end point $(0,X(\mathsf g)+\Delta_1,\pi(l+1))$ and initial point $(0,X(\mathsf g')+\Delta_2,\pi(l+1))$, $|\Delta_i|\le\varrho$, and join these points by a straight segment in $\Pi_{l+1}$. On $\Pi_{l+1}$ the metric is $R|v|$. With $\Delta=\Delta_2-\Delta_1$ the excess of the segment is $R\big(|\ell'e+\Delta|-e\cdot(\ell'e+\Delta)\big)\le R|\Delta|^2/\ell'\le\varrho^2/\ell$. In total $\mathcal E_e\le S^+_e(\mathsf g)+S_e^-(\mathsf g')+2\kappa^{-D_1}/\varrho+\varrho^2/\ell$. With (10.23) we get the bound for $\mathcal E_e(\gamma)$ of a minimal curve.

*Lower bound.* Let $\gamma$ be a minimal curve from $\mathsf g$ to $\mathsf g'$. It is of type (B), its length is at least $\ell'$, and $\mathcal E_e(\gamma)\le1$. By Lemma 10.3(a) there is a point $x$ on $\gamma$ with $|Q|^2+\sin^2q\le\kappa^{-D_1}/\ell$, and there $|Q|+|q-\pi(l+1)|\le3(\kappa^{-D_1}/\ell)^{1/2}$. By Lemma 10.3(b) we can go from $x$ to $\Pi_{l+1}$ and from $\Pi_{l+1}$ to $x$ with excess $\le C\kappa^{-D_1}/\ell$. So $S_e^+(\mathsf g)+S^-_e(\mathsf g')\le\mathcal E_e(\gamma)+C\kappa^{-D_1}/\ell$. $\square$

The next lemma is the heart of the matter: the cost of crossing from $\Pi_l$ to $\Pi_{l+1}$ depends on the place $X$ of the crossing. The dependence comes from the coupling, and its amplitude is at least of the order $a_*(e)\,\varsigma\sqrt\mu$. Let
$$\mathcal X=\{X\in U:\ \varphi_1(0,X),\varphi_2(0,X)\in\pi+2\pi\mathbb Z\}.$$
By (10.16) $\mathcal X$ is a translate of the rectangular lattice $\frac{2\pi}{\kappa_1}\mathbb Z\,\hat e_1+\frac{2\pi}{\kappa_2}\mathbb Z\,\hat e_2$.

**Lemma 10.8.** *There is an absolute constant $c_4>0$ such that for $m\ge m_0$ the following holds. Let $e\in\mathfrak E$, $X^\circ\in\mathcal X$, $\mathsf g^\circ=(0,X^\circ,\pi(l+\frac12))$, and $\mathsf g=(Q_0,X_0,\pi(l+\frac12))$ with $|Q_0|\le\rho_Q$ and*
$$|Q_0|\ge\tfrac12\rho_Q\qquad\text{or}\qquad\max_{b=1,2}\big(1+\cos\varphi_b(0,X_0)\big)\ge0.05 .$$
*Then $S_e^\pm(\mathsf g)\ge S_e^\pm(\mathsf g^\circ)+c_4\,a_*(e)\,\varsigma\sqrt\mu$.*

*Proof.* We treat $S_e^+$; the changes for $S_e^-$ are given at the end.

*Upper bound for $\mathsf g^\circ$.* Let $\varrho_*=\kappa^{-1/2}$. On the ray $Q=0$, $X=X^\circ+\tau e$, $0\le\tau\le\varrho_*$, we have $|\varphi_b-\varphi_b(0,X^\circ)|\le\kappa_b\varrho_*$, so $1+\cos\varphi_b\le\frac12\kappa_b^2\varrho_*^2$. By (10.16) $\kappa_1^2\varrho_*^2\le CB^2\kappa^{4r-1}\le CB^2\kappa\,\sin^2\alpha$ for $e=e(\alpha)\in\mathfrak E$, and $\kappa_2^2\varrho_*^2\le CB^2\kappa$. With $A_1(Re)\le C$, $\sin^2\alpha\le Ca_*(e)$ and $A_2(Re)\le Ca_*(e)$ we get
$$\sum_bA_b(Re)\cos\varphi_b=f_e+\sum_bA_b(Re)(1+\cos\varphi_b)\le f_e+CB^2\kappa\,a_*(e)\le f_e+10^{-3}a_*(e).$$
Lemma 10.5 with $f^*=f_e+2\cdot10^{-3}a_*(e)$ gives
$$S^+_e(\mathsf g^\circ)\le\tfrac12S\big(f_e+0.002\,a_*(e)\big)+Ce^{-c\sqrt\mu\,\kappa^{-1/2}} .\tag{10.25}$$

*Case 1: $|Q_0|\ge\frac12\rho_Q$.* Lemma 10.4 with $f=-f_{\max}$ gives
$$S_e^+(\mathsf g)\ge\tfrac12S(-f_{\max})+\mathcal C_*(Q_0)\ge\tfrac12S(-f_{\max})+\tfrac18c_*\rho_Q^2=\tfrac12S(-f_{\max})+f_{\max}\,\varsigma\sqrt\mu .$$
By (10.23) and (10.21) $S_e^+(\mathsf g^\circ)\le\frac12S(f_{\max})\le\frac12S(-f_{\max})+0.35f_{\max}\,\varsigma\sqrt\mu$. As $f_{\max}\ge4$ and $a_*(e)\le2$, the claim follows.

*Case 2: $1+\cos\varphi_b(0,X_0)\ge0.05$ for one $b$.* Let $0<\delta'\le\rho_Q^2$ and let $\gamma=(y,q)$, $y=(Q,X)$, be a curve from $\mathsf g$ to $\Pi_{l+1}$ with $\mathcal E_e(\gamma)\le S_e^+(\mathsf g)+\delta'$. It is of type (A) in Lemma 10.6. Let $\mathsf l(t)=\int_0^t|\dot y|$ and $\omega(t)=|q(t)-\pi(l+1)|\le\frac\pi2+0.1$, so $|\sin q|\ge\frac12\omega$ along $\gamma$.

*Claim.* Let $t_1$ be a time with $\omega(t_1)^2\ge\delta'$, and let $t_2>t_1$ be the first time with $\omega(t_2)=\frac12\omega(t_1)$. Then $\mathsf l(t_2)-\mathsf l(t_1)\le C_5/\mu$, with $C_5=C$.

Suppose that this is false. Define $\tilde\gamma$ as follows. It agrees with $\gamma$ up to $t_1$. For $t\ge t_1$ it has the same component $y(t)$, while $\tilde q$ is an affine function of $\mathsf l$ which goes from $q(t_1)$ to $\pi(l+1)$ while $\mathsf l$ increases by $1$ (note $C_5/\mu>1$), and $\tilde q=\pi(l+1)$ afterwards. Then $\tilde\gamma$ is also a curve from $\mathsf g$ to $\Pi_{l+1}$ with the same end point. By Lemma 10.3(d), with $\delta=\omega(t_1)$,
$$\int_{t\ge t_1}\mathcal L(\tilde\gamma,\dot{\tilde\gamma})\le\int_{t\ge t_1}\mathcal L^\circ(Q,\dot y)\,dt+C\delta^2 .$$
(At times with $\dot y=0$ also $\dot{\tilde q}=0$.) On the other hand $\omega\ge\frac12\delta$ on $[t_1,t_2]$, and Lemma 10.3(c) gives
$$\int_{t\ge t_1}\mathcal L(\gamma,\dot\gamma)\ge\int_{t\ge t_1}\mathcal L^\circ(Q,\dot y)\,dt+c\mu\,\frac{\delta^2}{16}\,\frac{C_5}\mu .$$
So $\mathcal E_e(\tilde\gamma)\le\mathcal E_e(\gamma)-(cC_5/16-C)\delta^2\le\mathcal E_e(\gamma)-2\delta^2$ if $C_5$ is large. But $\mathcal E_e(\tilde\gamma)\ge S_e^+(\mathsf g)\ge\mathcal E_e(\gamma)-\delta'\ge\mathcal E_e(\gamma)-\delta^2$, a contradiction. This proves the claim.

Let $n=\lfloor c_8\mu/(B\kappa)\rfloor$ with a small $c_8=c$. Applying the claim at most $n$ times we find a time $t^*$ with
$$\mathsf l(t^*)\le nC_5/\mu\le\frac{c_8C_5}{B\kappa},\qquad\omega(t^*)\le\max(2^{1-n},\sqrt{\delta'}) .$$
By (10.16) $\kappa_1,\kappa_2\le CB\kappa$. So for $t\le t^*$ we have $|\varphi_b(0,X(t))-\varphi_b(0,X_0)|\le\kappa_b\,\mathsf l(t^*)\le Cc_8C_5\le0.01$ if $c_8$ is small, and $|4Y_b\cdot Q(t)|\le C\kappa^4\le0.001$ by Lemma 10.6. Hence $1+\cos\varphi_b\ge0.05-0.011$ and
$$\sum_{b'}A_{b'}(Re)\cos\varphi_{b'}\ge f_e+0.03\,A_b(Re)\ge f_e+0.03\,a_*(e)\qquad(t\le t^*).$$
Lemma 10.4 on $[0,t^*]$ with $f=f_e+0.029\,a_*(e)$, and $\mathcal E_e\ge0$ on the rest, give
$$\mathcal E_e(\gamma)\ge\mathcal S_f(q(t^*))-\mathcal S_f(\pi(l+\tfrac12))\ge\tfrac12S(f)-C\sqrt\mu\,\omega(t^*)^2 .$$
Let $\delta'\to0$: $S_e^+(\mathsf g)\ge\frac12S\big(f_e+0.029\,a_*(e)\big)-C\sqrt\mu\,4^{-n}$. With (10.25) and (10.21)
$$S_e^+(\mathsf g)-S_e^+(\mathsf g^\circ)\ge\tfrac12\cdot0.3\cdot0.027\,a_*(e)\,\varsigma\sqrt\mu-C\sqrt\mu\,4^{-n}-Ce^{-c\sqrt\mu\,\kappa^{-1/2}}\ge0.003\,a_*(e)\,\varsigma\sqrt\mu .$$
The last step holds for $m\ge m_0$, because $\mu/\kappa\ge\kappa^{-3/5}$ and $\sqrt\mu\,\kappa^{-1/2}\ge\kappa^{-3/10}$, whereas $a_*(e)\varsigma\sqrt\mu\ge\kappa^{\beta+C}$: here we use that the pendulum is much faster than the phases $\varphi_b$.

*The function $S_e^-$.* The upper bound for $\mathsf g^\circ$ and Case 1 are the same. In Case 2 let $\gamma$ be a curve from $\Pi_l$ to $\mathsf g$ with $\mathcal E_e(\gamma)\le S_e^-(\mathsf g)+\delta'$, $\omega=|q-\pi l|$, $t_1$ a time with $\omega(t_1)^2\ge\delta'$, and $t_2<t_1$ the last time before $t_1$ with $\omega(t_2)=\frac12\omega(t_1)$. If $\mathsf l(t_1)-\mathsf l(t_2)>C_5/\mu$, let $\tilde q=\pi l$ as long as $\mathsf l\le\mathsf l(t_1)-1$ and let $\tilde q$ be affine in $\mathsf l$ from there to $q(t_1)$. Lemma 10.3(c),(d) are pointwise in $v$ and do not use a symmetry of $\mathcal L$, so the same estimates result. $\square$

### 10.9 A chain of crossings

*Directions and gates.* For $0\le l\le N_0$ let $e(\alpha_{(l)})$ be the direction with the angle $\alpha_{(l)}=\alpha_0+l\delta_e$; so $\alpha_{(0)}=\alpha_0$ and $\alpha_{(N_0)}=\alpha_1$. By (10.16) every point of $U$ has distance $\le C/\kappa_1$ from $\mathcal X$. Choose $X_0^\circ\in\mathcal X$, let $\hat X_0=X_0^\circ$, $\hat X_{l+1}=\hat X_l+\ell e(\alpha_{(l)})$, and let $X_l^\circ\in\mathcal X$ with $|X_l^\circ-\hat X_l|\le C/\kappa_1$. Let $\mathsf g_l^\circ=(0,X_l^\circ,\pi(l+\frac12))$, $0\le l\le N_0$, and
$$G_l=\big\{(Q,X,\pi(l+\tfrac12)):|Q|\le\rho_Q,\ |\varphi_b(0,X)-\varphi_b(0,X_l^\circ)|\le1\ (b=1,2)\big\}\ (1\le l\le N_0-1),\quad G_0=\{\mathsf g_0^\circ\},\ G_{N_0}=\{\mathsf g_{N_0}^\circ\}.$$
For $\mathsf g_l\in G_l$ we have $|X(\mathsf g_l)-X_l^\circ|\le C/\kappa_1$. So, if $\kappa_1\ell$ is large,
$$X(\mathsf g_{l+1})-X(\mathsf g_l)=\ell_le_l,\quad\ell_l\in[\tfrac12\ell,2\ell],\quad|e_l-e(\alpha_{(l)})|\le\frac C{\kappa_1\ell},\quad|e_l-e_{l-1}|\le\delta_e+\frac C{\kappa_1\ell},\tag{10.26}$$
with unit vectors $e_l$; and $e_l\in\mathfrak E$ if $C/(\kappa_1\ell)\le\frac14\alpha_0$. Let $(\mathsf g_l)$ be a minimum of the continuous function $\mathcal F_*(\mathsf g_1,\dots,\mathsf g_{N_0-1})=\sum_{l=0}^{N_0-1}\mathsf d(\mathsf g_l,\mathsf g_{l+1})$ on the compact set $\prod G_l$, with $\mathsf g_0=\mathsf g_0^\circ$, $\mathsf g_{N_0}=\mathsf g_{N_0}^\circ$, and let $\gamma_l$ be a minimal curve from $\mathsf g_l$ to $\mathsf g_{l+1}$.

*The choice of $M_1$.* Let $M_1=D$ be so large that for $m\ge m_0$: (i) $M_1\ge3D_1$; (ii) $C/(\kappa_1\ell)\le\min(\kappa^{2D_1},\frac14\alpha_0)$ and $\kappa_1\ell\geq C$; (iii) $\kappa^{-D_1-1}\ell^{-1/3}\le\rho_Q^2$; (iv) $C\kappa^{-D_1-1}\ell^{-1/3}+C\kappa^{-D_1}(\kappa_1\ell)^{-1/2}+C/(\kappa_1^2\ell)\le\frac12c_4a_{**}\varsigma\sqrt\mu$. This is possible, because $\kappa_1$, $\alpha_0$, $\rho_Q^2$ and $a_{**}\varsigma\sqrt\mu$ are $\ge\kappa^{\beta+C}$, and $\beta=D$.

**Step 1: the minimum is attained in the interior.** *For $1\le l\le N_0-1$ we have $|Q(\mathsf g_l)|<\frac12\rho_Q$ and $|\varphi_b(0,X(\mathsf g_l))-\varphi_b(0,X_l^\circ)|<\frac12$ for $b=1,2$.*

Suppose that this fails for some $l$. Then either $|Q(\mathsf g_l)|\ge\frac12\rho_Q$, or $|\varphi_b(0,X(\mathsf g_l))-\varphi_b(0,X_l^\circ)|\in[\frac12,1]$ for one $b$ and then $1+\cos\varphi_b(0,X(\mathsf g_l))\ge1-\cos\frac12>0.05$. In both cases Lemma 10.8 applies to $\mathsf g=\mathsf g_l$ and $\mathsf g^\circ=\mathsf g_l^\circ$. We replace $\mathsf g_l$ by $\mathsf g_l^\circ$. The directions $e_{l-1},e_l$ change by at most $C/(\kappa_1\ell)$, and the new directions are in $\mathfrak E$. By Lemma 10.7(c),(b) the sum $\mathcal F_*$ decreases by at least
$$\big[S_{e_{l-1}}^-(\mathsf g_l)-S_{e_{l-1}}^-(\mathsf g_l^\circ)\big]+\big[S_{e_l}^+(\mathsf g_l)-S_{e_l}^+(\mathsf g_l^\circ)\big]-R\,|\Delta\mathfrak l|-\mathrm{err},\qquad\mathrm{err}\le C\kappa^{-D_1-1}\ell^{-1/3}+C\kappa^{-D_1}(\kappa_1\ell)^{-1/2},$$
where $\Delta\mathfrak l$ is the difference of the values of $\mathfrak l(X)=|X-X(\mathsf g_{l-1})|+|X(\mathsf g_{l+1})-X|$ at $X(\mathsf g_l)$ and $X_l^\circ$. The conditions on $X$ in the definition of $G_l$ are convex, so the segment between these points satisfies them, and the gradient of $\mathfrak l$ on it is a difference of two unit vectors as in (10.26). So by (10.18)
$$|\Delta\mathfrak l|\le\Big(\delta_e+\frac C{\kappa_1\ell}\Big)\frac C{\kappa_1}\le C'c_6\,a_{**}\varsigma\sqrt\mu+\frac{C'}{\kappa_1^2\ell} .$$
By Lemma 10.8 each of the two brackets is $\ge c_4a_{**}\varsigma\sqrt\mu$. We choose $c_6=c$ such that $RC'c_6\le\frac12c_4$. By (iv) the terms with negative powers of $\ell$ together are $\le\frac12c_4a_{**}\varsigma\sqrt\mu$. So $\mathcal F_*$ decreases, a contradiction.

**Step 2: crossing points.** *Let $1\le l\le N_0-1$. All points of $\gamma_{l-1}$ and of $\gamma_l$ with $q=\pi(l+\frac12)$ are in the relative interior of $G_l$.*

Let $\mathsf g'$ be such a point on $\gamma_l$ (for $\gamma_{l-1}$ the argument is symmetric). Let $\gamma'$ be the arc of $\gamma_l$ from $\mathsf g_l$ to $\mathsf g'$. By Lemma 10.7(c) $\mathcal E_{e_l}(\gamma_l)\le S(f_{\max})+C_3\rho_Q^2$, and by Lemma 10.4 with $f=-f_{\max}$ the excess of the arc from $\mathsf g'$ to $\mathsf g_{l+1}$ is at least $S(-f_{\max})$. So $\mathcal E_{e_l}(\gamma')\le C\rho_Q^2$. By Lemma 10.4, applied to the parts of $\gamma'$, $|\mathcal S_{-f_{\max}}(q)-\mathcal S_{-f_{\max}}(\pi(l+\frac12))|\le C\rho_Q^2$ along $\gamma'$. By (10.21) and $\rho_Q^2\le\kappa^{10}$ this implies $|q-\pi(l+\frac12)|\le0.1$ along $\gamma'$, so $\sin^2q\ge\frac12$. Now Lemma 10.3(a) shows that the length of $\gamma'$ is at most $C\rho_Q^2/\mu\le\frac14\rho_Q$, since $\rho_Q\le\kappa^5$ and $\mu\ge\kappa^{2/5}$. With Step 1 we get $|Q(\mathsf g')|<\rho_Q$ and $|\varphi_b(0,X(\mathsf g'))-\varphi_b(0,X_l^\circ)|<\frac12+C\rho_Q<1$.

**Step 3: the concatenation is an orbit.** Let $1\le l\le N_0-1$ and let $\hat\gamma$ be the concatenation of $\gamma_{l-1}$ and $\gamma_l$. Let $\gamma'$ be a curve from $\mathsf g_{l-1}$ to $\mathsf g_{l+1}$ which is uniformly close to $\hat\gamma$. As $q(\mathsf g_{l-1})<\pi(l+\frac12)<q(\mathsf g_{l+1})$, there is a point $\mathsf g''$ on $\gamma'$ with $q(\mathsf g'')=\pi(l+\frac12)$. By Step 2 and compactness $\mathsf g''\in G_l$ if $\gamma'$ is close enough to $\hat\gamma$. Hence
$$\mathcal L(\gamma')\ge\mathsf d(\mathsf g_{l-1},\mathsf g'')+\mathsf d(\mathsf g'',\mathsf g_{l+1})\ge\mathsf d(\mathsf g_{l-1},\mathsf g_l)+\mathsf d(\mathsf g_l,\mathsf g_{l+1})=\mathcal L(\hat\gamma),$$
because $(\mathsf g_l)$ is a minimum of $\mathcal F_*$. So $\hat\gamma$ is minimal among all nearby curves with the same end points. In particular every sufficiently short arc of $\hat\gamma$ is minimal between its end points: by (10.19) a curve between the end points of an arc of length $\delta'$ on which $\mathcal L$ has a smaller value than on this arc has Euclidean length at most $2\delta'$; if the arc is replaced by this curve, the new curve is uniformly close to $\hat\gamma$ for small $\delta'$. Therefore the concatenation $\Gamma$ of $\gamma_0,\dots,\gamma_{N_0-1}$ is locally minimizing. By Lemma 10.2, $\Gamma$ is the $x$-component of a solution $(p(\sigma),x(\sigma))$, $0\le\sigma\le\sigma_1$, of the truncated system (10.12) with $\mathsf H=\mathsf E$.

### 10.10 Conclusion

*Bounds along the orbit.* Let $0\le l\le N_0-1$ and consider the arc $\gamma_l$ of $\Gamma$. Let $\hat p=Re_l+\varpi_{-f_{\max}}(q)k_P$; by the proof of Lemma 10.4 $\hat p\in D_x$, i.e. $\mathsf H(\hat p,x)\le\mathsf E=\mathsf H(p,x)$. Since $x'=\partial_p\mathsf H(p,x)$ and the Hessian of $\mathsf H(\cdot,x)$ is $\ge\frac12$, we have $(p-\hat p)\cdot x'\ge\frac14|p-\hat p|^2$. As $p\cdot x'=\mathcal L(x,x')$, integration over $\gamma_l$ gives, with Lemma 10.7(c) and (10.21),
$$\tfrac14\int_{\gamma_l}|p-\hat p|^2d\sigma\le\mathcal L(\gamma_l)-Re_l\cdot\big(X(\mathsf g_{l+1})-X(\mathsf g_l)\big)-S(-f_{\max})=\mathcal E_{e_l}(\gamma_l)-S(-f_{\max})\le C\rho_Q^2 .$$
The function $\Delta(\sigma)=(|p_V|^2+|p_U-Re_l|^2)^{1/2}\le|p-\hat p|$ is $\le1$ and has Lipschitz constant $\le1$ in $\sigma$, because $|p'|=|\partial_x\mathsf W|\le1$. The $\sigma$-length of $\gamma_l$ is at least $1$, since $|x'|\le1$ and the length of $\gamma_l$ is at least $\frac12\ell$. Hence $(\max\Delta)^3\le C\int\Delta^2\le C\rho_Q^2$, and so by (10.17)
$$|p_V|+|p_U-Re_l|\le C\rho_Q^{2/3}\le\tfrac12\kappa^{2r+1}\qquad\text{on }\gamma_l.\tag{10.27}$$
From $\mathsf H=\mathsf E$ we get $10\varpi^2=\frac12R^2-\frac12|p_U|^2-\frac12|p_V|^2+\mathsf W\le C\kappa^{2r+1}+C\mu$, so $|\varpi|\le0.1$.

*The truncation is inactive.* On $\gamma_l$ we have $J=J^0+Re_l+(p-Re_l)$ with $e_l\in\mathfrak E$. So for $\nu\in\mathcal C$ the definition of $J_\nu^\pm$, (10.27) and (10.11) give $\frac12J_\nu^-\le J_\nu\le2J_\nu^+$; and on $S_{-1}$ the components of $J$ are in $[0.7,1.3]$. Hence $(p,x)$ is a solution of the original system (10.12), without truncation, and all $J_\nu$ are positive. Adding the constants and solving the trivial equations for the remaining angles, we obtain a solution of (10.8), $0\le\sigma\le\sigma_1$.

*The direction of time.* $\mathsf H$ is an even function of $x$. So with $(p,x)(\sigma)$ also $(p(-\sigma),-x(-\sigma))$, $-\sigma_1\le\sigma\le0$, is a solution. As $\sigma=-\lambda\varepsilon^2t$, we use the first solution if $\lambda<0$ and the second one if $\lambda>0$. In both cases we get a solution $w(t)$, $0\le t\le T=\sigma_1/(|\lambda|\varepsilon^2)$, of the system with Hamiltonian $\Lambda+Z_4+P$ with $|w_\nu|^2=\varepsilon^2J_\nu$ for $\nu\in\mathcal A\setminus\{s\}$, $|w_s|^2=\varepsilon^2\mathsf j$, $w_\nu=0$ otherwise, *which starts with $J$ near $J^0+Re(\alpha_0)$ and ends with $J$ near $J^0+Re(\alpha_1)$.*

*Change of the action of the mode $\nu_1$.* $\nu_1=2r+16$. By (10.10), (10.26), (10.27) and (ii), at $t=0$ $J_{\nu_1}\le R\sin(2\alpha_0)\,\xi_3/|E_2|+\kappa^{2r+1}\leq C\alpha_0$, and at $t=T$ $J_{\nu_1}\ge R\sin(\tfrac{\pi}{5})\,\xi_3/|E_2|-\kappa^{2r+1}\ge2c_r$ with some $c_r>0$ depending only on $r$. So $J_{\nu_1}(T)-J_{\nu_1}(0)\ge c_r$ for $m\ge m_0$.

*Time.* By convexity $\mathsf E\le\mathsf H(p,x)-\mathsf H(0,x)\le x'\cdot p$ and $|p|\le2R$, so $|x'|\ge R/4$. The length of $\gamma_l$ is at most $\mathcal L(\gamma_l)/R\le(R\ell_l+1)/R\le3\ell$. So $\sigma_1\le12N_0\ell/R$. By (10.18) $N_0\le2(c_6\kappa_1a_{**}\varsigma\sqrt\mu)^{-1}\le\kappa^{-\beta-C}$. As $\kappa^{-1}\le\varepsilon^{-80}$, we get
$$T=\frac{\sigma_1}{|\lambda|\varepsilon^2}\le\varepsilon^{-M},\qquad M=80(\beta+M_1+C)+3 .$$
$\beta$ and $M_1$ are bounded by a constant which depends only on $r$ times $B\le e^{ad/r}+4$, so $M\le C_re^{ad/r}=C_re^{(1+9/r)a}$.

*Data.* At $t=0$ we have $J_\nu\le C(J^0+Re(\alpha_0))_\nu$ for all $\nu\in\mathcal A\setminus\{s\}$, by (10.10), (10.27), (10.11) and since the angle of $e_0$ is at most $2\alpha_0$. We claim
$$J_\nu\le C_B\,e^{-2a'|\nu|}=C_BB^{-2r|\nu|/d}\qquad(\nu\in\mathcal A,\ t=0).\tag{10.28}$$
For $\nu=s$ this is the definition of $\mathsf j$, and on $S_{-1}$ it is trivial. *Cells:* in the cell number $u$ we have $|\nu|\le(u+1)\frac d2$ (for odd $u$ it is $I_t$ with $t=\frac{u-1}2$ and $|\nu|\le(t+1)d$; for even $u$ it is $I_{-u/2}$ and $|\nu|\le\frac{ud}2$). So $B^{-2r|\nu|/d}\ge B^{-(u+1)r}=B^{-2r}B^{-(u-1)r}$. *Stations:* on $S_t$, $0\le t\le m$, $|\nu|\le(t+1)d$ and $B^{-2r|\nu|/d}\ge B^{-2r}B^{-2rt}$. *Nodes:* here the smallness of $\alpha_0$ is used. $J_{\nu_t}\le C\alpha_0B^{-(t-1)}=CB^{-(2r-1)m-t+1}$ and $B^{-2r|\nu_t|/d}\ge B^{-2r(t+1)}$. The quotient of these two numbers is at most
$$C\,B^{-(2r-1)m-t+1+2rt+2r}=C\,B^{2r+1-(2r-1)(m-t)}\le C\,B^{2r+1}\qquad(1\le t\le m).$$
This proves (10.28). Hence $|w_\nu(0)|\le C_B\,\varepsilon\,e^{-a'|\nu|}$ and $|w(0)|_a:=\sum|w_\nu(0)|e^{a|\nu|}\le C(a)\varepsilon$, because $a<a'$.

*Return to $u$.* For $0\le t\le T$ we have $J_\nu\le2J_\nu^+$ on $\mathcal C$, as we have seen above. By (10.10) and (10.2) this is $\le3B^{-(u-1)r}$ on the cell number $u$, $\le6B^{-2rt'}$ on $S_{t'}$ and $\le CB^{-(t'-1)}$ at $\nu_{t'}$. Moreover $J_\nu\le1.3$ on $S_{-1}$ and $J_s=\mathsf j=B^{-2r|s|/d}$. The frequencies in the cell number $u$, in $S_{t'}$ and $\nu_{t'}$ are $\le C(u+1)$ and $\le C(t'+1)$ in modulus. So $\sum_\nu\langle\nu\rangle^2|w_\nu(t)|^2\le C(a)\varepsilon^2$, i.e. $w(t)$ stays in a ball of radius $C(a)\varepsilon$ of $H^1$ (although it leaves the strip class). Let $u=\Phi(w)$; this is therefore a solution for the Hamiltonian $H_\lambda+F$ on $[0,T]$. $\Phi$ is the time one map of $\chi\in\mathcal P_2$, and by (1.1) $|X_\chi(w)|_a\le C|w|_a^3$; so $|u(0)|_a\le2C(a)\varepsilon$. Finally $\big||u_{\nu_1}|^2-|w_{\nu_1}|^2\big|\le C(a)\varepsilon^4$ at the times $0$ and $T$, and $|w_{\nu_1}(T)|^2-|w_{\nu_1}(0)|^2\ge(2c_r-C\alpha_0)\varepsilon^2\ge\frac32c_r\varepsilon^2$ for $m\ge m_0$, by the two bounds for $J_{\nu_1}$ above. So (7.7) holds with $c_1=c_r$ for small $\varepsilon$. This proves Theorem 6 for all $\varepsilon\le\varepsilon_0(a)$, with $r=\lceil9/\delta\rceil$. $\square$

---

## 11. What this does and does not settle

**Settled** (all small data of the class in question, no parameters, no exclusion of resonant data; items 1 to 3 for every $F$ in the class $\mathcal P(C_0)$, in particular for all local analytic nonlinearities $\varphi(|u|^2)u$ of (0.3)):

1. The trivial time $\varepsilon^{-4}$ is not the true time scale, for any data. For $H^1$ data the actions need at least the time $c\,\varepsilon^{-4}(\log\frac1\varepsilon)^{3}$ to change by an amount comparable to $\varepsilon^2$ in $\ell^2$, and at least $c\,\varepsilon^{-4}(\log\frac1\varepsilon)^{6/7}$ in the norm $\sum\langle n\rangle^2|\cdot|$ (Theorem 4(a), a quantitative version of Theorem 2). The estimates (7.1) and (7.2) say more than the trivial bounds for $\varepsilon^{-3-\delta}\lesssim|t|\lesssim\varepsilon^{-4}(\log\frac1\varepsilon)^3$ and for $\varepsilon^{-3-\delta}\lesssim|t|\lesssim\varepsilon^{-4}(\log\frac1\varepsilon)^{6/7}$, respectively; see the text after Corollary 4.1.
2. For data in $H^s$ the power of the logarithm grows with $s$. For Gevrey data and for data analytic in a strip of any width $a>0$ the gain over $\varepsilon^{-4}$ is larger than every power of $\log\frac1\varepsilon$ (Theorem 4(b), Corollary 4.1).
3. For entire data the time of stability is longer than all powers of $1/\varepsilon$, with an explicit rate given by the decay (Corollary 5.1). This goes beyond Theorem 1, and it holds in particular for all local nonlinearities.
4. For data in a strip of width $a$ the power $M_c(a)$ of $\frac1\varepsilon$, up to which stability holds uniformly for the class of data and for all perturbations of the class $\mathcal P$, grows exponentially with the exact rate $1$: $\log M_c(a)=a(1+o(1))$ as $a\to\infty$ (Theorem 1 and Theorem 6). So the statement of Theorem 1 cannot be improved in its exponential rate as long as only the properties of the class $\mathcal P$ are used.

**Not settled.**

1. *A fixed power $M>4$ for all strips, for Gevrey data or for Sobolev data.* The times in Corollary 4.1 are shorter than $\varepsilon^{-4-\delta}$ for every $\delta>0$. In the class $\mathcal P$ no $M>4$ is admissible for every $a>0$, none for Gevrey data and none for Sobolev data; this is proved in Part 3 (Theorem 7, Corollaries 7.1 and 7.2). For local nonlinearities the question is open. (For $\varphi(z)=O(z^3)$ in (0.3), i.e. without a quintic term, the power $6$ is possible for all these data: see now `NOTE-PART-5.md`, Theorem 11. With a quintic term the question remains open.) In terms of the number $M_c(a)$ of Part 1, Theorem 4 does not improve the bound $M_c(a)\ge4$ (Correction S-9) for narrow strips. This is the statement which now replaces item 2 of "Not settled" in Section 5 of Part 1: *for $a\le\log(6\sqrt5)$ and for data in $H^s$ we can prove stability only for the times of Theorem 4, not up to $\varepsilon^{-M}$ for any $M>4$.*

   The obstacle in our proof is the interaction of the tail with the geometric part. The number of modes which Lemma 8.2 can treat is at most a small multiple of $\log\frac1\varepsilon$, since each dimension costs a constant factor. For small $a$ there are many more modes with $J_n\ge\varepsilon$, and by Lemma 8.1 the only general bound for the relative speed with which they exchange mass (the speed divided by $|v_{q_1}v_{q_2}|$) is of the form $\eta^2|v_{q_3}v_{q_4}|$ with $|q_3|\ge|q_4|\gtrsim\sqrt{|q_1|}$ (in the first case of Lemma 8.1(i) even with $|q_4|\ge|q_1|/48$, see the remark after the lemma). Part 3 shows that this obstacle is real in the class $\mathcal P$: there solutions are constructed in which the number of excited modes is proportional to $\log\frac1\varepsilon$ and one action changes by $c\,\varepsilon^2$ within the time $\varepsilon^{-4}$ times a factor which depends on the decay of the data (Theorem 7).
2. *Local nonlinearities.* Theorems 1, 2, 4 and 5 hold for them. Whether the instability of Theorems 3 and 6 occurs for a local nonlinearity remains open. The perturbation in Theorem 6 is an explicit series of resonant monomials (10.6), composed with the normal form map of the cubic NLS; it is translation and gauge invariant, but not local.
3. *Narrow strips.* Theorem 6 says nothing new for small $a$: it only gives an upper bound for $M_c(a)$ which does not depend on $a$ for $a\le1$. By Corollary 7.2 in Part 3 $4\le M_c(a)\le4+71000\,a$ for $0<a\le10^{-6}$; we do not know whether $M_c(a)>4$ for small $a$. *A fixed analytic profile.* The unstable data of Theorem 6 depend on $\varepsilon$ not only through a factor (Correction T-1). (For data $\varepsilon v_0$ with one fixed profile $v_0$ see now `NOTE-PART-4-3.md`, Theorems 9 and 9′.)
4. The exponents $3$, $\frac67$, $s-\frac12$, $\frac\beta2$ of $\log\frac1\varepsilon$, the numbers $\frac13$, $\frac1{30}$ and the constants are not claimed to be optimal. Only the weight $\langle n\rangle^2$ is considered, no higher Sobolev or analytic norms.

**What is trivial.** Times $|t|\ll\varepsilon^{-4}$: after one step of the normal form with respect to $\Lambda$ the actions move with speed $O(\varepsilon^6)$ (Section 0.1).

## 12. What is new and what is due to others

*Due to others.* The question (Bourgain; Pöschel, Remark 3 in [P]); the normal form with respect to $\Lambda$; the mechanism that convexity (the energy) and an approximate integral $J^*\cdot J$ confine the actions near resonant points (Lochak, Niederman, Pöschel); exponentially long times near finite dimensional subspaces (Bambusi [B], Pöschel [P]) and times beyond all powers for data with $\sum_ke^{\beta k^\alpha}|u_k|^2<\infty$, $\alpha>1$ ([B], Corollary 1.4, Dirichlet conditions; Remark 1.8 there says that an analogue could be proved for the weights $e^{kg(k)}$ with $g(k)/\log k\to\infty$); optimizing the number of normal form steps as a function of $\varepsilon$ (Nekhoroshev); rational normal forms (Bernier–Faou–Grébert [BFG]) as an algebraic tool. For Theorem 6, as for Theorem 3, the variational method is not new, and instability in the presence of about $\log\frac1\varepsilon$ degrees of freedom was known in finite dimension:

* *Drifting orbits by minimization of an action.* This approach goes back to Bessi [Be1], [Be2] and Mather; for this attribution we follow [KL, p. 410] and [KLS, p. 4]. K. Zhang [Z] extended Bessi's result for three and four degrees of freedom to every larger number (quoted from [ZZ, Section 1]). Berti, Biasco and Bolle [BBB] find a drifting orbit as a local minimum of an action functional, with the optimal time for a priori unstable systems.
* *Geodesics and sections.* The scheme of 10.6 to 10.9 is that of Kaloshin, Levi and Saprykina [KLS, Section 2.2], who treat a lattice of pendula: the orbits on an energy surface are geodesics of the Jacobi metric; the length of a broken geodesic is minimized while its corners vary in prescribed sections; and "such an interior minimum corresponds to a true geodesic". Kaloshin and Levi [KL] had used an action functional and a barrier function in a similar way. In fixed finite dimension Yu and Li [YL3, Section 4.4], who follow Bessi and K. Zhang, round the end points of the pieces to a lattice, minimize over small balls around the lattice points, and exclude a minimum on the boundary of a ball by moving the end point to its centre; compare Step 1 of 10.9. The integer vectors $Ke_i-e_{i+1}$ in [YL3, Lemma 4.1] should be compared with the vectors $B\eta_{j+1}-\eta_j$ in 10.2.
* *A small coupling which depends on slow phases,* so that its effect is not exponentially small, is used by Berti and Bolle [BB, Section 1].
* *Many degrees of freedom.* Bourgain and Kaloshin [BK] give examples of perturbations of size $\varepsilon$ of quasi-convex systems without long-time stability "already when the dimension $2d$ of phase space becomes as large as $\log1/\varepsilon$". According to [Bm, Section 1] the actions drift there within a time of order $\varepsilon^{-1}$, or $\varepsilon^{-1-c}$ for every $c>0$ in one of the analytic examples. Bounemoura [Bm, Theorem 2.1] treats smaller perturbations; the time of drift is then a power of $\frac1\varepsilon$ whose exponent is proportional to the number of degrees of freedom. According to its review, the paper [Bou1] of Bourgain ends with an example of instability in a space of large finite dimension. For infinitely many weakly coupled pendula Giuliani and Guardia [GG] construct orbits which transfer energy along a prescribed path; they use Arnold's original approach and obtain no estimate of the time.

We could not read the full text of [BK] and [Bou1]. Therefore we do not claim that the mechanism is new, only the results which are listed below.

*Close results* (see also Correction S-13). The following results on perturbed integrable equations reach or exceed the time (size of the perturbation)$^{-1}$.

* Huang [Hu]: KdV with a Hamiltonian perturbation of size $\varepsilon$, data at a small distance $r_0$ from finite gap tori, which may be resonant. The actions change by $O(r_0^2+\varepsilon^{2\delta})$, $\delta<\frac14$, up to the time $T_0/\varepsilon$, and by $O(\varepsilon^{2\delta})$ up to the time $c\,\varepsilon^{-1}\log\frac1\varepsilon$ if $r_0\le C\varepsilon^\kappa$ with some $\kappa>\delta$. A uniform bound for a higher Sobolev norm along the solution is assumed.
* Kuksin [Ku, Theorem 2], as quoted in [Hu]: KdV, data with $I_j=0$ for $j>n$ and small $L^2$ norm. The actions change by $o(1)$ up to the time $\varepsilon^{-1}$, and also up to $\varepsilon^{-a}$ with some $a>1$.
* Kappeler and Montalto [KM]: KdV, data at distance at most $\varepsilon$ from finite gap tori whose frequencies satisfy Diophantine and Melnikov conditions; stability of the torus for times of order $\varepsilon^{-2}$.
* Bambusi and Gérard [BaG]: Benjamin–Ono equation with perturbations whose vector field is analytic on the energy space, data close to finite gap tori, which may be resonant; exponentially long times.

In these results the data are close to finite dimensional tori. For all data the question was regarded as open or as doubtful. Huang and Kuksin [HK, Problem 4.18] ask for a long-time stability result for perturbed KdV "that holds for all 'smooth' initial data". (For perturbations by analytic functionals, which need not be local, see now `NOTE-PART-6.md`.) In the introduction of [BCGW] a result "valid for any small initial condition" is called desirable and the approach by convexity "very tempting", but the article of Bourgain and Kaloshin is called "not very optimistic about its success in high dimension, let alone infinite dimension". According to [BC], after Theorem 1.3, that article "strongly suggests that such a result should not extend to the infinite dimensional setting". Theorem 4 is compatible with these remarks, because for data in $H^1$ its gain over the trivial time is only a power of $\log\frac1\varepsilon$; and in the class $\mathcal P$ stability for times beyond all powers does fail for data in a strip (Theorems 3 and 6). None of the papers named in this paragraph contains Theorem 4 or Corollary 5.1.

*New, to our knowledge.* 

* Theorem 4: for *all* $H^1$ data an explicit time beyond $\varepsilon^{-4}$. The proof is an iteration in time over changing resonant points $J^*$. In it the energy absorbs the part of the force of a high harmonic $\kappa$ which is proportional to $\kappa\cdot J$, and the rest is controlled by an arithmetic property of the resonant sextuples (Lemma 8.1). Corollary 4.1: gains which are larger than every power of $\log\frac1\varepsilon$ for Gevrey data and for data in strips of arbitrary width.
* Theorem 5 and Corollary 5.1: uniformity in the number of steps for all small data, and explicit times beyond all powers for all entire data. New compared with [B] are the functions $g$ with $g(k)=o(\log k)$, and one statement which shows how the time depends on $g$. (The data in Corollary 1.4 of [B] are the entire functions of finite order, see Remark 1.5 there; Theorem 1.1 and Remark 1.8 there reach $g(k)\ge C\log k$ with a large constant $C$.) For periodic boundary conditions [B] states, after Remark 1.3, that the technique applies, with the actions of the Zakharov–Shabat system; here the actions are $|u_n|^2$.

* Theorem 6 and Corollary 6.1: for the class $\mathcal P$, the exact exponential rate of the stability power for data in a strip. The variational mechanism itself is not new, see above. New compared with Theorem 3 of Part 1 are the two chains of resonances (one with the loss of a factor $B$ per mode on both sides of the axis, one with a single mode per block), and the observation that the second free direction may be much larger than the data allow, if the orbit starts with a component of size $\kappa^{2r-1}$ in it.

*Two comparisons for Theorem 6.* (i) B. Yu and Y. Li [YL2] construct two fixed analytic non-local Hamiltonian equations on the circle with solutions of finite support whose Gevrey or logarithmic norm is amplified, along a sequence $\varepsilon_n\to0$, on the time scale on which all small solutions are stable. There the linear frequencies are non-resonant, and the transfer is explicitly integrable in exactly invariant finite modules. Here the frequencies are $n^2$, the data are analytic in a strip, the statement concerns one action and every small $\varepsilon$, and the orbit comes from a minimization. Neither result contains the other. (ii) For exponentially decaying data and independently variable frequencies Bourgain [Bou2, (2.14)], as quoted in [YL2, Section 1.1] and [BCGW, p. 4], suggests the time $\exp(c\,\ell^2/\log\ell)$, $\ell=\log\frac1\varepsilon$, which is longer than every power of $\frac1\varepsilon$. Theorems 3 and 6 show that with the frequencies $n^2$ no such time holds for every perturbation in $\mathcal P$ and uniformly for all data of a fixed strip. The settings are different, so there is no contradiction.

For fixed $N$ Theorem 5 is weaker than Theorem 1. Corollary 5.2 is of the type of the known theorems in [B] and [P].

*An independent proof.* Another AI agent, which knew only the statements of Part 1, found independently a part of Theorem 4 (Theorems 3 and 4 in the text `INDEPENDENT-PROOF-1.md`, which belongs to Part 1): for all data in $H^1$ the bounds $C\varepsilon^2(1+\varepsilon^4|t|)/\log\frac1\varepsilon$ for $\sum_n|I_n(t)-I_n(0)|$ and $C\varepsilon^2(1+\varepsilon^4|t|)/(\log\frac1\varepsilon)^{5/44}$ for $\sum_n\langle n\rangle^2|I_n(t)-I_n(0)|$, and item 1 of Corollary 4.1. There, too, the resonant point is changed in the course of time. Theorem 4(a) gives larger exponents: $\frac67$ instead of $\frac5{44}$ by (7.2), and $\frac{12}5$ instead of $1$ by (7.1). For the latter apply the Cauchy–Schwarz inequality to the sum over $|n|\le N_1=\lceil(\log\frac1\varepsilon)^{6/5}\rceil$ and use $\sum_{|n|>N_1}(I_n(t)+I_n(0))\le5\varepsilon^2N_1^{-2}$.

## 13. References (what was read)

See the list in Part 1. For comparison the following papers are used here.

* [P] J. Pöschel, *On Nekhoroshev estimates for a nonlinear Schrödinger equation and a theorem by Bambusi*, Nonlinearity 12 (1999), 1587–1600, doi:10.1088/0951-7715/12/6/310.
* [B] D. Bambusi, *Nekhoroshev theorem for small amplitude solutions in nonlinear Schrödinger equations*, preprint mp_arc 98-153 (March 1998); Math. Z. 230 (1999), 345–387. Read: the preprint (Theorem 1.1, the text after Remark 1.3, Corollary 1.4 and Remarks 1.5 and 1.8 are quoted from it).
* [BFG] J. Bernier, E. Faou, B. Grébert, *Rational normal forms and stability of small solutions to nonlinear Schrödinger equations*, arXiv:1812.11414. Read: abstract, introduction and statements.
* [Hu] G. Huang, *Long-time stability of KdV actions near finite-gap tori under Hamiltonian perturbations*, arXiv:2610.34601v3 (17 December 2026). Read: abstract, Sections 1.1 to 1.3, Theorem 6.2.
* [Ku] S. B. Kuksin, *Three theorems on perturbed KdV*, in: W. Craig (ed.), Hamiltonian Dynamical Systems and Applications, Springer, 2008, 85–92, doi:10.1007/978-1-4020-6964-2_5. Not read; quoted from Section 1.3 of [Hu].
* [HK] G. Huang, S. Kuksin, *KdV equation under periodic boundary conditions and its perturbations*, arXiv:1309.1597v2. Read: Section 4.6.
* [KM] T. Kappeler, R. Montalto, *On the stability of periodic multi-solitons of the KdV equation*, arXiv:2009.02721v2, doi:10.1007/s00220-021-04089-9. Read: abstract and the informal statement of the results in Section 1; for the conditions on the frequencies see also Section 1.3 of [Hu].
* [BaG] D. Bambusi, P. Gérard, *A Nekhoroshev theorem for some perturbations of the Benjamin–Ono equation with initial data close to finite gap tori*, arXiv:2312.02833v1. Read: abstract, introduction and Theorem 2.2.
* [BCGW] J. Bernier, N. Camps, B. Grébert, Z. Wang, *Exponential stability of solutions to the Schrödinger–Poisson equation*, arXiv:2310.16476v2. Read: abstract and introduction.
* [BC] J. Bernier, N. Camps, see the list in Part 1; arXiv:2402.04122v2, doi:10.5802/jep.300.

On instability and on the variational method:

* [Be1] U. Bessi, *An approach to Arnold's diffusion through the calculus of variations*, Nonlinear Anal. 26 (1996), 1115–1135, doi:10.1016/0362-546X(94)00270-R. [Be2] U. Bessi, *Arnold's example with three rotators*, Nonlinearity 10 (1997), 763–781, doi:10.1088/0951-7715/10/3/010. Not read; quoted from [KL], [KLS], [ZZ] and [YL3].
* [Z] K. Zhang, *Speed of Arnold diffusion for analytic Hamiltonian systems*, Invent. Math. 186 (2011), 255–290, doi:10.1007/s00222-011-0319-6. Not read; quoted from [ZZ].
* [ZZ] J. Zhang, K. Zhang, *Improved stability for analytic quasi-convex nearly integrable systems and optimal speed of Arnold diffusion*, Nonlinearity 30 (2017), 2918–2929; arXiv:1701.06026v1 (21 January 2017). Read: Section 1 and the statement of Theorem 2.1.
* [BBB] M. Berti, L. Biasco, P. Bolle, *Drift in phase space: a new variational mechanism with optimal diffusion time*, J. Math. Pures Appl. 82 (2003), 613–664; arXiv:math/0205307v1 (29 May 2002). Read: Sections 1 and 2.
* [BB] M. Berti, P. Bolle, *Fast Arnold diffusion in systems with three time scales*, Discrete Contin. Dyn. Syst. 8 (2002), 795–811; arXiv:math/0103065v1 (10 March 2001). Read: the introduction.
* [KL] V. Kaloshin, M. Levi, *An example of Arnold diffusion for near-integrable Hamiltonians*, Bull. Amer. Math. Soc. 45 (2008), 409–427, doi:10.1090/S0273-0979-08-01211-1. Read: p. 409–415. See also V. Kaloshin, M. Levi, *Geometry of Arnold diffusion*, SIAM Rev. 50 (2008), 702–720, doi:10.1137/070703235; read: the abstract.
* [KLS] V. Kaloshin, M. Levi, M. Saprykina, *Arnold diffusion in a pendulum lattice*, Comm. Pure Appl. Math. 67 (2014), 748–775; arXiv:1104.0580v1 (4 April 2011). Read: Sections 1 and 2.
* [YL3] B. Yu, Y. Li, *The optimal Nekhoroshev time exponent $\frac{n-1}{2n(n-2)}$ at the classical radius*, arXiv:2612.23816v1 (15 December 2026). Read: Section 1, the beginning of Section 4, Lemma 4.1, Section 4.4.
* [YL2] B. Yu, Y. Li, *Effective stability and sharp logarithmic time scales for Hamiltonian PDEs on the circle*, arXiv:2610.29307v1 (21 October 2026). Read: abstract, Sections 1, 2, 3.1, 9.1, 9.3 and 11, Lemma 8.1, Theorem 9.1.
* [BK] J. Bourgain, V. Kaloshin, *On diffusion in high-dimensional Hamiltonian systems*, J. Funct. Anal. 229 (2005), 1–61, doi:10.1016/j.jfa.2004.09.006. Read: the abstract only.
* [Bou1] J. Bourgain, *On diffusion in high-dimensional Hamiltonian systems and PDE*, J. Anal. Math. 80 (2000), 1–35, doi:10.1007/BF02791532. Not read; we use the review Zbl 0964.35143.
* [Bou2] J. Bourgain, *Remarks on stability and diffusion in high-dimensional Hamiltonian systems and partial differential equations*, Ergodic Theory Dynam. Systems 24 (2004), 1331–1357, doi:10.1017/S0143385703000750. Read: the abstract only; formula (2.14) is quoted from [YL2] and [BCGW].
* [Bm] A. Bounemoura, *An example of instability in high-dimensional Hamiltonian systems*, Int. Math. Res. Not. IMRN 2012, no. 3, 685–716; arXiv:1006.2296v2 (8 November 2010). Read: Sections 1 and 2 and the beginning of Section 3.
* [GG] F. Giuliani, M. Guardia, *Arnold diffusion in Hamiltonian systems on infinite lattices*, Comm. Pure Appl. Math. 77 (2024), 3333–3426; arXiv:2204.10602v1 (22 April 2022). Read: Section 1.

No theorem of these papers is used in the proofs.
