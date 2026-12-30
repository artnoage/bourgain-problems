*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement of the claim (Theorem 1 of `RESULT.md` for couplings of degree at least four, that is r = 1, with M > d) and the open literature. It did not see `RESULT.md`, and its method is different: the final frequencies are the parameters, the iteration is organised by trees with coefficients that do not depend on the frequencies, and Proposition 4.2 bounds the products of the small divisors along all trees at once. The coordinating AI agent read the text line by line, Appendix A included, and found no gap. It is unrefereed, and no human has checked it. The programs are in `checks/independent-proof`. sha256 of the original file: 118b56c1cec21d7bb0b58de3d7f569866b4c526027ad7875f0439df5f0cb0bc7; only a few phrases about the order that the agent was given are changed here.*

# Invariant tori of full dimension with polynomially decaying actions for random lattice oscillators: the claim is true for every M > d

(proof written from the statement alone, 30 December 2026)

## 0. Result

**Setting.** $d\ge1$, $J=\mathbb Z^d$; $|\cdot|$ is the Euclidean norm (any norm with $|j|\ge1$ for $j\in\mathbb Z^d\setminus\{0\}$ can be used);
$\langle x\rangle:=\max(1,|x|)$; $R\ge1$, $D\ge4$; $\mathbb T=\mathbb R/2\pi\mathbb Z$. The $v_j$ $(j\in J)$ are independent and uniform on $[0,1]$; $P_x$ $(x\in J)$ is a real
valued polynomial in $z_k,\bar z_k$, $|k-x|\le R$, all of whose monomials have degree between $4$ and $D$ and coefficients of modulus $\le1$. The system is
$$ i\dot z_j=v_jz_j+\varepsilon\,\frac{\partial P}{\partial\bar z_j},\qquad j\in J,\qquad P=\sum_xP_x .\tag{0.1}$$
(For each $j$ only the finitely many $x$ with $|x-j|\le R$ contribute.) No gauge invariance is assumed.

**Theorem 1.** Let $M>d$. There are $\varepsilon_0>0$, $C<\infty$ and a function $p(\varepsilon)\to0$ $(\varepsilon\to0)$, all depending only on $(d,R,D,M)$, such that for every
family $(P_x)$ as above and every $0<\varepsilon\le\varepsilon_0$ there is a Borel set $\mathcal V\subset[0,1]^J$ with $\mathbb P(v\in\mathcal V)\ge1-p(\varepsilon)$ and the
following property. (One can take $p(\varepsilon)=C\varepsilon^\kappa$, $\kappa=\min\{\frac1{20},\frac{M-d}{10}\}$.) For every $v\in\mathcal V$ there are $\omega\in[0,1]^J$ and a continuous injective map $K:\mathbb T^J\to\mathbb C^J$ (product topologies) with

1. for every $\theta\in\mathbb T^J$ the curve $t\mapsto K(\theta+t\omega)$ is a solution of (0.1);
2. $\langle k,\omega\rangle\ne0$ for every finitely supported $k\in\mathbb Z^J\setminus\{0\}$;
3. $|\omega_j-v_j|\le C\varepsilon\langle j\rangle^{-M}$ for all $j$;
4. $|K_j(\theta)-\langle j\rangle^{-M/2}e^{-i\theta_j}|\le C\varepsilon^{1/2}\langle j\rangle^{-M/2}$ for all $j$ and $\theta$; hence $|K_j(\theta)|^2=\langle j\rangle^{-M}(1+O(\varepsilon^{1/2}))$
   uniformly in $j$ and $\theta$.

This is the Claim that was to be proved or disproved, for all $M>d$, in all dimensions, without gauge invariance.

**Idea of the proof.** (a) The *final* frequency vector $\omega$ is the parameter: we look for $v=\omega+U(\omega)$. Then all small divisors are $\langle k,\omega\rangle$ with
one fixed $\omega$, and the KAM scheme is an algebraic scheme for formal power series in $\varepsilon$, whose terms are indexed by trees: a tree has nodes (one for each factor
$P_x$), edges (Poisson brackets) and "marked" connected subsets $\alpha$ of nodes, one for each small divisor $\langle k_\alpha,\omega\rangle$. The KAM step number $\nu$ treats
the orders $2^\nu\le n<2^{\nu+1}$. The divisors are never estimated in the analytic part; the scheme gives bounds of the coefficients which are independent of $\omega$
(Section 3). (b) A union bound gives $|\langle k_\alpha,\omega\rangle|\ge\varepsilon^{\kappa}\langle x\rangle^{-d-\kappa}e^{-C|\alpha|}$, and the factor $e^{-C|\alpha|}$ is really attained in an
infinite system. It costs a factor $e^{C}$ per node *in every dyadic scale*, i.e. a power $\langle x\rangle^{C'}$ at a node $x$. (This alone would give the claim for $M>M_0(d,R,D)$.)
For all $M>d$ one has to show that bad divisors do not occur in many scales on top of each other. This is the probabilistic Proposition 4.2: with probability close to 1, for all trees at once,
the product of all factors $e^{-C|\alpha|}$ can be replaced by $\prod_{\rm nodes}\varepsilon^{\kappa}\langle x(v)\rangle^{-\kappa}$ with arbitrarily small $\kappa$. Its proof finds, inside a hypothetical bad tree, a large linearly
independent family of vectors $k_\alpha$, for which the events "$\langle k_\alpha,\omega\rangle$ is small" have at most the product probability. (c) The law of $v=\omega+U(\omega)$ is compared with the uniform law by a
change of variables in finite volume (Section 6).

**Conventions.** $C$ denotes constants $\ge1$ which depend only on $(d,R,D,M)$ and may change from line to line; in Section 4 they depend only on $(d,R,D)$ if nothing else is
said. Constants never depend on the family $(P_x)$, on the volume $\Lambda$, on the site, on the KAM step, on the scale, on $\varepsilon$ or on $\omega$.
$\log$ is the natural logarithm, $\log^+=\max(\log,0)$. $B(x,s)=\{j\in J:|j-x|\le s\}$, $K_R=\#B(0,R)$. $e_j$ is the $j$-th unit vector of $\mathbb Z^J$. For $k\in\mathbb Z^J$ with finite
support $|k|_1=\sum|k_j|$. Note that $\langle x\rangle$ is 1-Lipschitz and
$$\langle x\rangle\le(1+|x-x'|)\,\langle x'\rangle.\tag{0.2}$$

## 1. Coordinates, finite volume, the algebra

**1.1 Amplitudes.** $a_j:=\langle j\rangle^{-M/2}\in(0,1]$. By (0.2), $a_x^2\le(1+2R)^Ma_{x'}^2$ if $|x-x'|\le2R$.

**1.2 Finite volume.** Let $\Lambda\subset J$ be finite and $\Lambda^\circ:=\{x\in J:B(x,R)\subset\Lambda\}$. We consider first
$H_\Lambda=\sum_{j\in\Lambda}v_j|z_j|^2+\varepsilon\sum_{x\in\Lambda^\circ}P_x$. If $B(j,R)\subset\Lambda^\circ$, the equation $i\dot z_j=\partial H_\Lambda/\partial\bar z_j$ is the $j$-th equation of (0.1).

**1.3 Coordinates.** Put $v_j=\omega_j+u_j$ and, for $|y_j|<1$,
$$z_j=a_j(1+y_j)^{1/2}e^{-i\theta_j},\qquad \bar z_j=a_j(1+y_j)^{1/2}e^{i\theta_j}.\tag{1.1}$$
For functions $f,g$ of $\theta=(\theta_j)_{j\in\Lambda},y=(y_j)_{j\in\Lambda},u=(u_j)_{j\in\Lambda}$ let
$$\{f,g\}=\sum_{j\in\Lambda}a_j^{-2}\bigl(\partial_{\theta_j}f\,\partial_{y_j}g-\partial_{y_j}f\,\partial_{\theta_j}g\bigr).$$
This is a Poisson bracket (antisymmetric, Leibniz rule, Jacobi identity); functions of $u$ alone are Casimir functions. For a polynomial $H$ in $z,\bar z$ one has, as an algebraic identity,
$$\{z_j,H\}=-i\,\partial H/\partial\bar z_j .\tag{1.2}$$
(With $s=1+y_j$: $\partial_{\theta_j}z_j=-iz_j$, $\partial_{y_j}z_j=z_j/2s$, $\partial_{y_j}H=(z_jH_{z_j}+\bar z_jH_{\bar z_j})/2s$, $\partial_{\theta_j}H=-iz_jH_{z_j}+i\bar z_jH_{\bar z_j}$, so
$\{z_j,H\}=a_j^{-2}\frac{z_j}{2s}\bigl(-iz_jH_{z_j}-i\bar z_jH_{\bar z_j}+iz_jH_{z_j}-i\bar z_jH_{\bar z_j}\bigr)=-i\frac{|z_j|^2}{a_j^2s}H_{\bar z_j}$.)

We treat the $u_j$ as variables of the same kind as the $y_j$. "Degree" always means the total degree in $(y,u)$. Let
$$N=\sum_{j\in\Lambda}\omega_ja_j^2y_j,\qquad Q=\sum_{j\in\Lambda}u_ja_j^2y_j .$$
Then $\sum_{j\in\Lambda}(\omega_j+u_j)|z_j|^2=N+Q+(\text{a function of }u)$.

**1.4 The algebra.** Let $\mathfrak B=\mathfrak B_\Lambda$ be the algebra of finite sums $f=\sum_{k\in\mathbb Z^\Lambda}f_k(y,u)e^{i\langle k,\theta\rangle}$, where $f_k(y,u)=\sum_{m,q}f_{k,m,q}y^mu^q$ is a
power series which is polynomial in $u$ and has $\sum_{m}|f_{k,m,q}|r^{|m|}<\infty$ for all $r<1$. It is closed under products, derivatives and brackets. $\mathfrak B[[\zeta]]$
is the algebra of formal power series in one variable $\zeta$ with coefficients in $\mathfrak B$; at the end we put $\zeta=\varepsilon$. We write $f=O(\zeta^n)$ if the coefficients of
$\zeta^0,\dots,\zeta^{n-1}$ vanish. $\mathcal U\subset\mathfrak B$ is the space of functions of $u$ alone, and $f\equiv g$ means $f-g\in\mathcal U[[\zeta]]$.

Let $b:J\to[1,\infty)$ be a function with
$$b_x\le\Gamma b_{x'}\quad\text{if }|x-x'|\le2R,\qquad\Gamma:=(1+2R)^{M+1}.\tag{1.3}$$
We shall use $b\equiv1$ and $b_x=\varepsilon^{-\kappa}\langle x\rangle^{d+\kappa}$, $0<\kappa\le1$, $0<\varepsilon\le1$; both satisfy (1.3) by (0.2), because $M>d$. Also $a_x^2\le\Gamma a_{x'}^2$ for $|x-x'|\le2R$. For $0<r\le\frac12$ and
$f(y,u)=\sum f_{m,q}y^mu^q$ let
$$\|f\|_r=\sum_{m,q}|f_{m,q}|\,r^{|m|}\prod_j(r/b_j)^{q_j}.$$
Then $\|fg\|_r\le\|f\|_r\|g\|_r$, and for $0<r'<r$
$$\sum_j\|\partial_{y_j}f\|_{r'}\le\frac{\|f\|_r}{r-r'},\qquad\sum_jb_j^{-1}\|\partial_{u_j}f\|_{r'}\le\frac{\|f\|_r}{r-r'},\tag{1.4}$$
because $n r'^{\,n-1}\le(r^n-r'^{\,n})/(r-r')$ for $n=|m|+|q|$.

**1.5 The perturbation.** For $x\in J$ let $\mathcal K_x:=\{k\in\mathbb Z^J:\operatorname{supp}k\subset B(x,R),|k|_1\le D\}$. By (1.1) a monomial $z^\alpha\bar z^\beta$ is
$\prod_ja_j^{\alpha_j+\beta_j}(1+y_j)^{(\alpha_j+\beta_j)/2}\,e^{i\langle\beta-\alpha,\theta\rangle}$. Hence $P_x=\sum_{k\in\mathcal K_x}P_{x,k}(y)e^{i\langle k,\theta\rangle}$, where $P_{x,k}$ depends only on
$y_j$, $j\in B(x,R)$. Since $\|(1+y_j)^{1/2}\|_{1/2}=2-(1-\frac12)^{1/2}\le2$, since $a_j\le1$ and $a_j^2\le\Gamma a_x^2$ on $B(x,R)$, and since every monomial has at least four factors,
$$\|P_{x,k}\|_{1/2}\le C_0a_x^4,\qquad C_0=C_0(d,R,D,M).\tag{1.5}$$

## 2. Trees and norms

**Definition 2.1.** A *tree* $T$ is a finite graph-theoretic tree with node set $V(T)\ne\emptyset$ and edge set $E(T)$, with maps $x:V(T)\to J$ (position), $k:V(T)\to\mathbb Z^J$, $s:E(T)\to\{0,1,2,\dots\}$
(step), and with a finite set $\mathcal D(T)$ of *marks* $(\nu,\iota,\alpha)$, where $\nu\in\{0,1,\dots\}$, $\iota\in\{0,1\}$, $\emptyset\ne\alpha\subset V(T)$, such that

* (T1) $k(v)\in\mathcal K_{x(v)}$ for every node $v$ and $|x(v)-x(v')|\le2R$ for every edge $\{v,v'\}$.

Trees which differ only by the names of the nodes are identified. Notation: $|T|=\#V(T)$; for $\alpha\subset V(T)$: $k_\alpha=\sum_{v\in\alpha}k(v)$, $S(\alpha)=\bigcup_{v\in\alpha}B(x(v),R)$; $k_T=k_{V(T)}$, $S(T)=S(V(T))$.
Thus $\operatorname{supp}k_\alpha\subset S(\alpha)$. For $\nu\ge0$ the *$\nu$-constituents* of $T$ are the node sets of the connected components of the graph $(V(T),\{e:s(e)<\nu\})$. The tree is *admissible* if for every mark $(\nu,\iota,\alpha)$

* (T2) $k_\alpha\ne0$; $2^\nu\le|\alpha|<2^{\nu+1}$; $\alpha$ is a union of $\nu$-constituents, and $\alpha$ is connected by the edges $e\subset\alpha$ with $s(e)\le\nu$;
* (T3) if $(\nu,\iota,\alpha')$ is another mark with the same $\nu$ and $\iota$, then $\alpha\cap\alpha'=\emptyset$;
* (T4) for every $\nu'\ge0$ at most $4|\alpha|2^{-\nu'}$ edges $e\subset\alpha$ have $s(e)=\nu'$.

$T$ is *of level $\nu$* if it is admissible, $s(e)<\nu$ for all edges, $\nu'<\nu$ for all marks $(\nu',\iota,\alpha)$, and for every $\nu'$ at most $4|T|2^{-\nu'}$ edges of $T$ have step $\nu'$.
Trees of level $0$ are single nodes without marks. A tree of level $\nu$ is also of level $\nu+1$.

**2.2 Weights.** For $\alpha\subset V(T)$ put $a_*(\alpha)=\min_{v\in\alpha}a_{x(v)}$, $b_*(\alpha)=\min_{v\in\alpha}b_{x(v)}$, $b^*(\alpha)=\max_{v\in\alpha}b_{x(v)}$ and $a_*(T)=a_*(V(T))$ etc. Let
$$W(T)=\frac{a_*(T)^2}{b^*(T)}\prod_{v\in V(T)}a_{x(v)}^2b_{x(v)}\prod_{(\nu,\iota,\alpha)\in\mathcal D(T)}\frac1{b_*(\alpha)} .$$
For a single node at $x$ without marks $W=a_x^4$.

**2.3 Families.** Fix a finite $\Lambda$ and $\omega\in\mathbb R^\Lambda$ with $\langle k,\omega\rangle\ne0$ for $k\in\mathbb Z^\Lambda\setminus\{0\}$. From now on we consider only trees with $k_\alpha\ne0$ for all marks. For a tree with $x(V(T))\subset\Lambda^\circ$ let
$$\mathrm d_T(\omega)=\prod_{(\nu,\iota,\alpha)\in\mathcal D(T)}\frac1{i\langle k_\alpha,\omega\rangle}.$$
A *family* $f$ assigns to every tree $T$ with $x(V(T))\subset\Lambda^\circ$ a function $\hat f_T(y,u)$ (with $\hat f_T\ne0$ for only finitely many $T$ of each size), which is polynomial in $u$ and a power series in $y$ as in 1.4, depends only on $y_j,u_j$ with $j\in S(T)$, and does **not depend on $\omega$**. It represents
$$\sum_T\zeta^{|T|}f_T\in\mathfrak B[[\zeta]],\qquad f_T:=\mathrm d_T(\omega)\hat f_T(y,u)e^{i\langle k_T,\theta\rangle}.$$
We denote this series again by $f$. Write $T\ni x$ if $x\in x(V(T))$. For $\beta>0$, $0<r\le\frac12$ let
$$|f|_{\beta,r}=\sup_{x}\sum_{T\ni x}\beta^{|T|}\frac{\|\hat f_T\|_r}{W(T)},\qquad|f|^\sharp_{\beta,r}=\sup_x\sum_{T\ni x}\beta^{|T|}\frac{\|\hat f_T\|_r}{W(T)b_*(T)} .$$

**2.4 Joining trees.** Let $T,T'$ be trees, $v\in V(T)$, $v'\in V(T')$, $|x(v)-x(v')|\le2R$. Joining $T$ and $T'$ by the new edge $\{v,v'\}$ with step $\nu$ we get a tree $T''$ with $V(T'')=V(T)\sqcup V(T')$ and $\mathcal D(T'')=\mathcal D(T)\sqcup\mathcal D(T')$. Clearly $\mathrm d_{T''}=\mathrm d_T\mathrm d_{T'}$, $k_{T''}=k_T+k_{T'}$.

**Lemma 2.2.** In this situation let $j\in B(x(v),R)\cap B(x(v'),R)$. Then
$$W(T)W(T')b_*(T')\le\Gamma^2a_j^2W(T''),\qquad b_jW(T)W(T')\le\Gamma^2a_j^2W(T'').$$

*Proof.* Since $a_*(T'')=\min(a_*(T),a_*(T'))$ and $b^*(T'')=\max(b^*(T),b^*(T'))$,
$$\frac{W(T)W(T')}{W(T'')}=\frac{\max(a_*(T)^2,a_*(T')^2)}{\min(b^*(T),b^*(T'))}.$$
Here $a_*(T)^2\le a_{x(v)}^2\le\Gamma a_j^2$ and $a_*(T')^2\le\Gamma a_j^2$. Moreover $b_*(T')\le b^*(T')$ and $b_*(T')\le b_{x(v')}\le\Gamma b_{x(v)}\le\Gamma b^*(T)$, so $b_*(T')\le\Gamma\min(b^*(T),b^*(T'))$; and $b_j\le\Gamma b_{x(v)}\le\Gamma b^*(T)$, $b_j\le\Gamma b^*(T')$. $\square$

**2.5 Operations.** Let $f,F,E$ be families and $\nu\ge0$. Assume that $E$ has only trees with $k_T=0$ and that every $\hat E_T$ is linear in $y$, $\hat E_T=\sum_jy_jE_{T,j}(u)$. Put $M_T(j)=\#\{v\in V(T):|x(v)-j|\le R\}$; it is $\geq1$ iff $j\in S(T)$. We define three families.

(Trees are isomorphism classes. We fix one representative with named nodes for each class; the sums below run over the representatives $T,T'$ and over all pairs of nodes $v\in V(T)$, $v'\in V(T')$, and $T''$ is the class of the joined tree.)

*Bracket* $\{f,F\}$: $\widehat{\{f,F\}}_{T''}$ is the sum, over all $(T,T',v,v')$ for which joining $T,T'$ by $\{v,v'\}$ with step $\nu$ gives $T''$, of
$$\sum_{j\in B(x(v),R)\cap B(x(v'),R)}a_j^{-2}\Bigl(\frac{ik(v)_j}{M_{T'}(j)}\hat f_T\,\partial_{y_j}\hat F_{T'}-\frac{ik(v')_j}{M_T(j)}\hat F_{T'}\,\partial_{y_j}\hat f_T\Bigr).$$

*The derivation* $D_Ef$: in the same way with $\displaystyle\sum_ja_j^{-2}\frac1{M_T(j)M_{T'}(j)}\,(\partial_{y_j}\hat E_{T'})(\partial_{u_j}\hat f_T)$.

*The bracket with $Q$*: $\widehat{\{Q,F\}}_T:=-i\sum_ju_j(k_T)_j\hat F_T$ (same tree).

These families represent the functions $\{f,F\}$, $D_Ef:=\sum_ja_j^{-2}(\partial_{y_j}E)(\partial_{u_j}f)$ and $\{Q,F\}$. Indeed $\partial_{\theta_j}f_T=i\sum_vk(v)_jf_T$, where $k(v)_j\ne0$ only if $|x(v)-j|\le R$; $\partial_{y_j}F_{T'}=0$ if $j\notin S(T')$, and otherwise $\partial_{y_j}F_{T'}$ is distributed in $M_{T'}(j)$ equal parts among the nodes $v'$ with $|x(v')-j|\le R$; the same holds for $\partial_{u_j}$. Finally $\partial_{\theta_j}Q=0$ and $\partial_{y_j}Q=a_j^2u_j$, so $\{Q,F\}=-\sum_ju_j\partial_{\theta_j}F$. Two nodes $v,v'$ which are within distance $R$ of the same $j$ satisfy $|x(v)-x(v')|\le2R$, so (T1) holds.

**Lemma 2.3.** Let $0<r'<r\le r_1\le\frac12$, $0<\beta'<\beta\le\beta_1$ and
$$\mathfrak p=\frac1{r-r'}+\frac1{\log(\beta/\beta')},\qquad\mathfrak q=\frac1{r_1-r'}+\frac1{\log(\beta_1/\beta')}.$$
Then
$$|\{f,F\}|_{\beta',r'}\le C\mathfrak p\mathfrak q\,|f|_{\beta,r}|F|^\sharp_{\beta_1,r_1},\qquad|D_Ef|_{\beta',r'}\le C\mathfrak p\mathfrak q\,|f|_{\beta,r}|E|_{\beta_1,r_1},\qquad|\{Q,F\}|_{\beta',r'}\le C\mathfrak q\,|F|^\sharp_{\beta_1,r_1}.$$

*Proof.* We use $n(\beta'/\beta)^n\le1/\log(\beta/\beta')$ for $n\ge0$, and that $j\in S(T)$ implies $T\ni x'$ for some $x'\in B(j,R)$. Put $K_T(j)=\sum_v|k(v)_j|$; then $K_T(j)\le\sum_lK_T(l)\le D|T|$. By Lemma 2.2 the sum over $v,v'$ of the norms $\|\cdot\|_{r'}$ of the contributions of a pair $T,T'$ to the bracket, divided by $W(T'')$, is at most
$$\Gamma^2\sum_j\Bigl[K_T(j)\frac{\|\hat f_T\|_{r'}}{W(T)}\cdot\frac{\|\partial_{y_j}\hat F_{T'}\|_{r'}}{W(T')b_*(T')}+\frac{\|\partial_{y_j}\hat f_T\|_{r'}}{W(T)}\cdot K_{T'}(j)\frac{\|\hat F_{T'}\|_{r'}}{W(T')b_*(T')}\Bigr],$$
where $j$ runs through $S(T)\cap S(T')$. We multiply by $\beta'^{|T|+|T'|}$ and sum over all pairs with $T\ni x$ or $T'\ni x$. For the pairs with $T\ni x$ the first term gives at most
$$\Gamma^2\sum_{T\ni x}\beta'^{|T|}\frac{\|\hat f_T\|_{r'}}{W(T)}\,D|T|\cdot\sup_j\sum_{x'\in B(j,R)}\sum_{T'\ni x'}\beta'^{|T'|}\frac{\|\partial_{y_j}\hat F_{T'}\|_{r'}}{W(T')b_*(T')}\le\Gamma^2DK_R\,\frac{|f|_{\beta,r}}{\log(\beta/\beta')}\cdot\frac{|F|^\sharp_{\beta_1,r_1}}{r_1-r'},$$
and the second at most
$$\Gamma^2\sum_{T\ni x}\beta'^{|T|}\sum_j\frac{\|\partial_{y_j}\hat f_T\|_{r'}}{W(T)}\cdot\sup_j\sum_{x'\in B(j,R)}\sum_{T'\ni x'}\beta'^{|T'|}D|T'|\frac{\|\hat F_{T'}\|_{r'}}{W(T')b_*(T')}\le\Gamma^2DK_R\,\frac{|f|_{\beta,r}}{r-r'}\cdot\frac{|F|^\sharp_{\beta_1,r_1}}{\log(\beta_1/\beta')}.$$
For the pairs with $T'\ni x$ the roles of the two sums are exchanged (sum over $T'\ni x$ outside, $\sup_j\sum_{T:j\in S(T)}$ inside), with the same two bounds. This proves the first inequality. For $D_Ef$ the second inequality of Lemma 2.2 gives the bound
$$\Gamma^2\sum_j\frac{b_j^{-1}\|\partial_{u_j}\hat f_T\|_{r'}}{W(T)}\cdot\frac{\|\partial_{y_j}\hat E_{T'}\|_{r'}}{W(T')}$$
for a pair $T,T'$, and by (1.4) both sums of pairs are at most $\Gamma^2K_R(r-r')^{-1}(r_1-r')^{-1}|f|_{\beta,r}|E|_{\beta_1,r_1}$. For the last inequality, $\|\sum_ju_j(k_T)_j\hat F_T\|_{r'}\le\sum_{j}b_j^{-1}|(k_T)_j|\,\|\hat F_T\|_{r'}$, and $b_*(T)\le\Gamma b_j$ for $j\in S(T)$; so $\|\widehat{\{Q,F\}}_T\|_{r'}/W(T)\le\Gamma D|T|\,\|\hat F_T\|_{r'}/(W(T)b_*(T))$. $\square$

**2.6 Rooted trees.** Let $j\in\Lambda$. A *rooted tree* at $j$ is a tree with one distinguished node $o$ (the root) with $x(o)=j$ and $k(o)=k_o$, where $k_o\in\{0,e_j,-e_j\}$ is given; the root is not contained in any mark, and it is not counted in $|T|:=\#V(T)-1$, which may be $0$. Admissibility is defined by (T2)-(T4) as before. (The root is counted in $k_T$, $S(T)$ and $M_T$.) Given $w_o>0$ let
$$W_o(T)=w_o\prod_{v\ne o}a_{x(v)}^2b_{x(v)}\prod_{(\nu,\iota,\alpha)\in\mathcal D(T)}\frac1{b_*(\alpha)},\qquad|f|^o_{\beta,r}=\sum_T\beta^{|T|}\frac{\|\hat f_T\|_r}{W_o(T)}$$
for families $f$ indexed by rooted trees at $j$ (with fixed $k_o$, and with $x(v)\in\Lambda^\circ$ for all $v\ne o$; only $j\in\Lambda$ is required for the root). If a rooted tree $T$ is joined to a tree $T'$ by an edge $\{v,v'\}$, $v\in V(T)$ ($v=o$ is allowed), and $l\in B(x(v),R)\cap B(x(v'),R)$ (so $l\in\Lambda$, because $x(v')\in\Lambda^\circ$), then
$$\frac{W_o(T)W(T')}{W_o(T'')}=\frac{a_*(T')^2}{b^*(T')},\quad\text{so}\quad W_o(T)W(T')b_*(T')\le\Gamma a_l^2W_o(T''),\quad b_lW_o(T)W(T')\le\Gamma^2a_l^2W_o(T'').$$
Hence, if $f$ is a rooted family and $F,E$ are families, the first two inequalities of Lemma 2.3 hold with $|f|_{\beta,r}$ and $|\cdot|_{\beta',r'}$ replaced by $|f|^o_{\beta,r}$ and $|\cdot|^o_{\beta',r'}$: only the pairs "$T\ni x$" occur, and $D|T|$ is replaced by $D(|T|+1)$, where $(n+1)(\beta'/\beta)^n\le1+1/\log(\beta/\beta')\le2\mathfrak p$ since $\mathfrak p\geq 1/(r-r')\ge2$.

## 3. The formal scheme

In this section $\Lambda$ is a fixed finite set, $\omega\in\mathbb R^\Lambda$ with $\langle k,\omega\rangle\ne0$ for all $k\in\mathbb Z^\Lambda\setminus\{0\}$, and $\omega\cdot\partial_\theta=\sum_{j\in\Lambda}\omega_j\partial_{\theta_j}$.

**3.1 Notation.** For a family $f$: $[f]_i$ is the part of degree $i$ in $(y,u)$; $f_{[\nu]}$ the part with $2^\nu\le|T|<2^{\nu+1}$; $\langle f\rangle$ the part with $k_T=0$; $f^{\ne}=f-\langle f\rangle$; $\langle f\rangle_y$ and $\langle f\rangle_{uy}$ are the parts of $\langle f\rangle$ which consist of the monomials $y_j$, respectively $u_ly_j$. These operations do not increase norms. If $f=f^{\ne}=f_{[\nu]}$, $\iota\in\{0,1\}$, and if no tree of $f$ has a mark $(\nu,\iota,\cdot)$, let $F=\mathcal L_\iota^{-1}f$ (for the given $\nu$) be the family $\hat F_{T^\iota}:=\hat f_T$, where $T^\iota$ is $T$ with the additional mark $(\nu,\iota,V(T))$. Then $F_{T^\iota}=f_T/(i\langle k_T,\omega\rangle)$, and since $\{N,F\}=-\omega\cdot\partial_\theta F$ and $W(T^\iota)\,b_*(T)=W(T)$,
$$\{N,\mathcal L_\iota^{-1}f\}=-f,\qquad|\mathcal L_\iota^{-1}f|^\sharp_{\beta,r}=|f|_{\beta,r}.\tag{3.1}$$

**3.2 One step.** Let $\nu\ge0$ and let $H\equiv N+Q+G+P$, where

* (I1) $P=O(\zeta^{2^\nu})$ has only terms of degree $\le1$;
* (I2) $G=O(\zeta)$ has only terms of degree $\ge2$, and $\langle G\rangle_{uy}=O(\zeta^{2^\nu})$;
* (I3) $G,P$ are represented by families supported by trees of level $\nu$, and by trees with $|T|\ge2^\nu$ in the case of $P$.

Define successively (all brackets and derivations $D$ with edges of step $\nu$)
$$\begin{aligned}
R_0&=([P]_0)^{\ne}_{[\nu]}, & F^0&=\mathcal L_0^{-1}R_0,\\
E_1^*&=\bigl([P]_1+\{Q,F^0\}+[\{G,F^0\}]_1\bigr)_{[\nu]}, & E_1&=\langle E_1^*\rangle_y,\\
R_1&=\bigl(E_1^*-[D_{E_1}G]_1\bigr)^{\ne}_{[\nu]}, & F^1&=\mathcal L_1^{-1}R_1,\qquad F=F^0+F^1,\\
E_2&=\bigl(\langle G+\{G,F\}-D_{E_1}G\rangle_{uy}\bigr)_{[\nu]}, & E&=E_1+E_2,
\end{aligned}\tag{3.2}$$
$$\mathcal Xf=\{f,F\}-D_Ef,\qquad H^+=\exp(\mathcal X)H=\sum_{p\ge0}\frac1{p!}\mathcal X^pH.\tag{3.3}$$
(The trees of $R_0$ have only marks with index $<\nu$, those of $R_1$ in addition at most one mark $(\nu,0,\cdot)$; so $\mathcal L_0^{-1}R_0$ and $\mathcal L_1^{-1}R_1$ are defined.) $F^0$ has degree $0$, $F^1$ degree $1$; $E_1=\sum_je_jy_j$ and $E_2=\sum_{j,l}e_{jl}u_ly_j$ with $e_j,e_{jl}\in\mathbb C[[\zeta]]$; and $F,E=O(\zeta^{2^\nu})$. So $\mathcal X$ maps $O(\zeta^n)$ into $O(\zeta^{n+2^\nu})$ and $\exp(\mathcal X)$ is well defined on $\mathfrak B[[\zeta]]$. $D_E=\sum_jc_j(u)\partial_{u_j}$ with $c_j=a_j^{-2}\partial_{y_j}E\in\mathcal U[[\zeta]]$, hence $D_E$ is a derivation of the product and also of the bracket (the $c_j$ are Casimir functions). By the Jacobi identity the same is true for $\mathcal X$. Therefore *$\exp(\mathcal X)$ is an automorphism of the algebra $\mathfrak B[[\zeta]]$ and of the bracket, and it maps $\mathcal U[[\zeta]]$ into itself.*

**Lemma 3.1.** $H^+$ satisfies (I1) and (I2) with $\nu+1$ instead of $\nu$: the terms of degree $\le1$ of $H^+-N-Q$ are $O(\zeta^{2^{\nu+1}})$ modulo $\mathcal U[[\zeta]]$, and its terms $u_ly_j$ with $k=0$ are $O(\zeta^{2^{\nu+1}})$.

*Proof.* Write $f\approx g$ if $f-g\in\mathcal U[[\zeta]]+O(\zeta^{2^{\nu+1}})$. Since $\mathcal X^2=O(\zeta^{2^{\nu+1}})$ and $\mathcal XP=O(\zeta^{2^{\nu+1}})$, we have $H^+\approx H+\mathcal X(N+Q+G)$. Here $\{N,F\}=-R_0-R_1$, $D_EN=0$, and $D_EQ=\sum_ja_j^{-2}(\partial_{y_j}E)a_j^2y_j=E$ because $E$ is linear in $y$. Hence
$$H^+\approx N+Q+G+P-R_0-R_1+\{Q,F\}+\{G,F\}-E-D_EG.$$
The bracket of terms of degrees $m,n$ has degree $m+n-1$; $D_{E_1}$ lowers the degree by one, $D_{E_2}$ preserves it.

*Degree 0.* Only $[P]_0-R_0\approx\langle[P]_0\rangle$ occurs, and this is constant, so $\approx0$.

*Degree 1.* We get $[P]_1-R_1+\{Q,F^0\}+[\{G,F^0\}]_1-E_1-[D_{E_1}G]_1\approx\langle E_1^*\rangle-E_1-\langle[D_{E_1}G]_1\rangle$. The part $\langle E_1^*\rangle-E_1$ consists of monomials $u_l$, so it is $\approx0$. Modulo monomials $u_l$ we have $\langle[D_{E_1}G]_1\rangle=\sum_ja_j^{-2}e_j\,\partial_{u_j}\langle G\rangle_{uy}=O(\zeta^{2^\nu+2^\nu})$ by (I2). So the sum is $\approx0$.

*Terms $u_ly_j$ with $k=0$.* $\{Q,F\}$ has only trees with $k_T\ne0$. So these terms are $\langle G+\{G,F\}-D_{E_1}G\rangle_{uy}-E_2-\langle D_{E_2}G\rangle_{uy}\approx-\langle D_{E_2}G\rangle_{uy}$, by the definition of $E_2$ and because $\langle G\rangle_{uy},F,E_1$ are $O(\zeta^{2^\nu})$. Finally $\langle D_{E_2}G\rangle_{uy}=\sum_ja_j^{-2}\bigl(\sum_le_{jl}u_l\bigr)\partial_{u_j}\langle G\rangle_{uy}=O(\zeta^{2^\nu+2^\nu})$. $\square$

By (3.3), $\{N,F\}=-R_0-R_1$ and $D_EQ=E$,
$$H^+-N-Q\equiv\sum_{p\ge0}\frac{\mathcal X^p(G+P)}{p!}+\sum_{p\ge1}\frac{\mathcal X^{p-1}(\{Q,F\}-E-R_0-R_1)}{p!}.\tag{3.4}$$
We read the right side as a family, by means of 2.5 (step $\nu$ for all new edges), and drop from it all monomials which belong to $\mathcal U$ (those with $k_T=0$ and without a factor $y_j$). Let $G^+$ be its part of degree $\ge2$, and $P^+$ its part of degree $\le1$, where in $P^+$ we also drop all trees with $|T|<2^{\nu+1}$. By Lemma 3.1 this does not change the function modulo $\mathcal U[[\zeta]]$: $H^+\equiv N+Q+G^++P^+$.

**Lemma 3.2.** $G^+$ and $P^+$ are supported by trees of level $\nu+1$; so (I1)-(I3) hold for $H^+$ with $\nu+1$.

*Proof.* Call a tree $T$ a *$\nu$-block* if $2^\nu\le|T|<2^{\nu+1}$ and if it is obtained from trees of level $\nu$ by at most three joinings with step $\nu$ and by adding at most one mark $(\nu,0,\alpha)$ and at most one mark $(\nu,1,\alpha)$, where each $\alpha$ is the node set of a tree occurring in this construction, $k_\alpha\ne0$, $2^\nu\le|\alpha|<2^{\nu+1}$. The trees of the families $R_0,F^0,E_1^*,E_1,R_1,F^1,E_2$ in (3.2) and of $\{Q,F\}$ in (3.4) are $\nu$-blocks; the number of joinings and the possible new marks are

| family | joinings $\le$ | new marks |
|---|---|---|
| $R_0$; $F^0$ | 0 ; 0 | none ; $(\nu,0)$ |
| $E_1^*$, $E_1$ | 1 | at most $(\nu,0)$ |
| $R_1$ | 2 | at most $(\nu,0)$ |
| $F^1$ | 2 | at most $(\nu,0)$, and $(\nu,1)$ |
| $\{Q,F\}$ | as $F$ | as $F$ |
| $E_2$ | 3 | at most $(\nu,0)$ and $(\nu,1)$ |

A tree in (3.4) arises from a tree $T_0$, which is of level $\nu$ or a $\nu$-block, by $p\ge0$ joinings with step $\nu$ to $\nu$-blocks $T_1,\dots,T_p$. Let $T$ be such a tree. Its $\nu'$-constituents for $\nu'\le\nu$ are those of the trees of level $\nu$ from which it is built, since all other edges have step $\nu$; its $\nu$-constituents are the node sets of these trees of level $\nu$. So (T2)-(T4) for marks with index $<\nu$ are inherited. A mark $(\nu,\iota,\alpha)$ satisfies (T2) by construction, and (T3) because each $\nu$-block contains at most one such mark for each $\iota$, and $T_0$, if it is of level $\nu$, contains none. (T4) for this $\alpha$: for $\nu'<\nu$ the numbers of edges of step $\nu'$ add up over the trees of level $\nu$ which form $\alpha$; and there are at most $3\le4|\alpha|2^{-\nu}$ edges of step $\nu$. Finally, the number of edges of step $\nu'<\nu$ in $T$ is at most $4|T|2^{-\nu'}$ by additivity; the number of edges of step $\nu$ is at most $4p\le4|T|2^{-\nu}$ if $T_0$ is of level $\nu$, and at most $3+4p\le4(p+1)\le4|T|2^{-\nu}$ if $T_0$ is a $\nu$-block. $\square$

**3.3 Estimates.** Let $\delta_\nu=\frac18(1+\nu)^{-2}$, $\varsigma_\nu=\exp(-2^\nu\delta_\nu/8)$, $r_0=\frac12$, $r_{\nu+1}=r_\nu-\delta_\nu$, $\beta_{\nu+1}=\beta_\nu e^{-\delta_\nu}$, with $\beta_0\in(0,1]$ to be chosen. Since $\sum\delta_\nu<\frac14$, $r_\nu>\frac14$ and $\beta_\nu>\beta_\infty:=e^{-1/4}\beta_0$.

**Lemma 3.3.** There is $C_1=C_1(d,R,D,M)$ such that the following holds for every $\nu\geq0$, every $\beta_0\in(0,1]$ and every $b$ with (1.3). If $G,P$ satisfy (I1)-(I3), $|G+P|_{\beta_\nu,r_\nu}\le\eta\le1$ and $C_1\delta_\nu^{-8}\varsigma_\nu\eta\le1$, then
$$|G^++P^+|_{\beta_{\nu+1},r_{\nu+1}}\le(1+C_1\delta_\nu^{-8}\varsigma_\nu)\,\eta,\qquad|\exp(\mathcal X)f-f|^o_{\beta_{\nu+1},r_{\nu+1}}\le C_1\delta_\nu^{-8}\varsigma_\nu\eta\,|f|^o_{\beta_\nu,r_\nu}$$
for every rooted family $f$ with $|f|^o_{\beta_\nu,r_\nu}<\infty$.

*Proof.* Write $\delta=\delta_\nu$, $\varsigma=\varsigma_\nu$, and $|\cdot|_{(i)}$ for the norm with $\beta=\beta_\nu e^{-i\delta/8}$, $r=r_\nu-i\delta/8$, $0\le i\le8$; similarly for $|\cdot|^\sharp$, $|\cdot|^o$. For families with trees $|T|\ge2^\nu$ only, $|f|_{(i+1)}\le\varsigma|f|_{(i)}$. From one level to the next one Lemma 2.3 holds with $\mathfrak p,\mathfrak q\le16/\delta$. Using (3.1) and $\eta\le1$ we get successively
$$|F^0|^\sharp_{(1)}=|R_0|_{(1)}\le\varsigma\eta;\quad|E_1^*|_{(2)}\le C\delta^{-2}\varsigma\eta;\quad|F^1|^\sharp_{(3)}=|R_1|_{(3)}\le C\delta^{-4}\varsigma\eta;\quad|E_2|_{(4)}+|\{Q,F\}|_{(4)}\le C\delta^{-6}\varsigma\eta .$$
So $\varphi:=|F|^\sharp_{(4)}+|E|_{(4)}\le C\delta^{-6}\varsigma\eta$, and $g:=\{Q,F\}-E-R_0-R_1$ has $|g|_{(4)}\le C\delta^{-6}\varsigma\eta$. To estimate $\mathcal X^pf$ we divide the passage from level $5$ to level $8$ into $p$ equal parts and apply Lemma 2.3 (or its rooted version in 2.6) $p$ times with $(\beta_1,r_1)$ at level $4$; then $\mathfrak p\le6p/\delta$, but $\mathfrak q\le16/\delta$ in all steps. Hence
$$|\mathcal X^pf|_{(8)}\le(Cp\,\delta^{-2}\varphi)^p|f|_{(5)}\le p!\,(eC\delta^{-2}\varphi)^p|f|_{(5)},$$
and the same with $|\cdot|^o$. If $eC\delta^{-2}\varphi\le\frac12$, which follows from $C_1\delta^{-8}\varsigma\eta\le1$ with $C_1$ large, the sums over $p\ge1$ of $|\mathcal X^pf|_{(8)}/p!$ and of $|\mathcal X^{p-1}g|_{(8)}/p!$ are at most $2eC\delta^{-2}\varphi|f|_{(5)}$ and $2|g|_{(5)}$. This gives both claims. $\square$

**3.4 The number of marks.** Let $\hat f^{[q]}_T$ be the part of $\hat f_T$ of degree $q$ in $u$. We say that a family is of type I if $\hat f_T^{[q]}\ne0$ implies $\#\mathcal D(T)\le|T|-1+q$, and of type II if it implies $\#\mathcal D(T)\le|T|+q$.

**Lemma 3.4.** If $G,P$ are of type I, then $R_0,R_1,E,G^+,P^+$ are of type I and $F$ is of type II. If moreover $f$ is a rooted family of type I (recall that the root is not counted in $|T|$), then $D_Ef$ is of type I.

*Proof.* $\mathcal L^{-1}_\iota$ adds one mark and changes type I into type II. If $f$ is of type I and $F$ of type II, then $\{f,F\}$ is of type I, because the bracket does not change the total degree in $u$ and $(|T|-1+q)+(|T'|+q')=|T''|-1+(q+q')$. $\{Q,F\}$ is of type I if $F$ is of type II: the tree is the same and the degree in $u$ increases by one. If $f,E$ are of type I, so is $D_Ef$: $(|T|-1+q)+(|T'|-1+q')=|T''|-1+(q+q'-1)$. The claim follows by going through (3.2) and (3.4). (The same calculation shows that the inequalities are equalities.) $\square$

**3.5 The iteration.** Start with $H^{(0)}=N+Q+\zeta\sum_{x\in\Lambda^\circ}P_x$, where $P_x$ is written in the variables $\theta,y$ as in 1.5. The corresponding families are supported by single nodes ($x(v)=x$, $k(v)=k\in\mathcal K_x$, $\hat f_T=P_{x,k}$ or parts of it, $W(T)=a_x^4$); (I1)-(I3) hold for $\nu=0$, the families are of type I, and by (1.5) $|G^{(0)}+P^{(0)}|_{\beta_0,1/2}\le C_0(\#\mathcal K_0)\beta_0=:\eta_0$. The product $C_\Pi:=\prod_\nu(1+C_1\delta_\nu^{-8}\varsigma_\nu)$ is finite. $C_1$ and $C_\Pi$ do not depend on $\beta_0$, since only quotients $\beta/\beta'$ enter Lemma 2.3. We fix $\beta_0=\beta_0(d,R,D,M)$ so small that $C_\Pi\eta_0\le1$ and $C_1C_\Pi\eta_0\sup_\nu\delta_\nu^{-8}\varsigma_\nu\le1$. Then the step can be repeated for ever: we get $H^{(\nu)}\equiv N+Q+G^{(\nu)}+P^{(\nu)}$, $\mathcal X_\nu$, $H^{(\nu+1)}=\exp(\mathcal X_\nu)H^{(\nu)}$, with $|G^{(\nu)}+P^{(\nu)}|_{\beta_\nu,r_\nu}\le C_\Pi\eta_0$ for all $\nu$. The families, but not the norms, are independent of the function $b$; the same $\beta_0$ works for every $b$ with (1.3).

Let $\Phi_\nu=\exp(\mathcal X_{\nu-1})\cdots\exp(\mathcal X_0)$. Since $\exp(\mathcal X_\nu)-1$ maps $\mathfrak B[[\zeta]]$ into $O(\zeta^{2^\nu})$, the limit $\Phi=\lim\Phi_\nu$ exists coefficientwise; $\Phi$ is a homomorphism of the algebra $\mathfrak B[[\zeta]]$ and of the bracket, $\Phi\,\mathcal U[[\zeta]]\subset\mathcal U[[\zeta]]$, and
$$\Phi H^{(0)}\equiv N+Q+G^{(\infty)},\qquad\text{all terms of }G^{(\infty)}\text{ have degree}\ge2.\tag{3.5}$$

**Proposition 3.5.** There are $\beta_\infty>0$, $C_2<\infty$, depending only on $(d,R,D,M)$, and for every $j\in J$ sets $\mathcal T^z_j,\mathcal T^u_j$ of admissible rooted trees at $j$ with $|T|\ge1$ and numbers $c_T\in\mathbb C$, which depend on the polynomials $P_x$ but not on $\Lambda,\omega,b$, such that for every finite $\Lambda\ni j$ and every $\omega\in\mathbb R^\Lambda$ with $\langle k,\omega\rangle\ne0$ $(k\in\mathbb Z^\Lambda\setminus\{0\})$ the formal series
$$K_j^\Lambda=a_je^{-i\theta_j}+\sum_{T\in\mathcal T_j^z(\Lambda)}\zeta^{|T|}c_T\,\mathrm d'_T(\omega)\,e^{i\langle k_T,\theta\rangle},\qquad U_j^\Lambda=\sum_{T\in\mathcal T_j^u(\Lambda)}\zeta^{|T|}c_T\,\mathrm d'_T(\omega),\qquad\mathrm d'_T(\omega)=\prod_{(\nu,\iota,\alpha)\in\mathcal D(T)}\frac1{\langle k_\alpha,\omega\rangle},$$
where $\mathcal T_j(\Lambda)$ is the set of $T\in\mathcal T_j$ with $x(v)\in\Lambda^\circ$ for all $v\ne o$, have the following properties.

1. $\omega\cdot\partial_\theta K_j^\Lambda=-i(\omega_j+U^\Lambda_j)K^\Lambda_j-i\zeta\sum_{x\in\Lambda^\circ}\dfrac{\partial P_x}{\partial\bar z_j}(K^\Lambda,\overline{K^\Lambda})$ for all $j\in\Lambda$, as an identity of formal power series in $\zeta$ whose coefficients are trigonometric polynomials; here $\overline{K^\Lambda}$ is the series with complex conjugate values for real $\theta,\zeta$. $U_j^\Lambda$ has real coefficients.
2. For every $b$ with (1.3)
$$\sum_{T\in\mathcal T_j^z}\beta_\infty^{|T|}|c_T|\frac{\prod_{(\nu,\iota,\alpha)\in\mathcal D(T)}b_*(\alpha)}{\prod_{v\ne o}a_{x(v)}^2b_{x(v)}}\le C_2\,a_j,\qquad\sum_{T\in\mathcal T_j^u}\beta_\infty^{|T|}|c_T|\frac{\prod_{(\nu,\iota,\alpha)\in\mathcal D(T)}b_*(\alpha)}{\prod_{v\ne o}a_{x(v)}^2b_{x(v)}}\le\frac{C_2}{b_j}.$$
3. For $T\in\mathcal T_j^u$: $\#\mathcal D(T)\le|T|-1$. For every $n$ the number of $T\in\mathcal T_j^z\cup\mathcal T_j^u$ with $|T|=n$ is finite and bounded by a constant $C(n;d,R,D)$.

*Proof.* Let $|_0$ denote the restriction to $y=0,u=0$, and $K_j:=(\Phi z_j)|_0$, $\tilde K_j:=(\Phi\bar z_j)|_0$, $U_j:=(\Phi u_j)|_0$, where $z_j,\bar z_j,u_j\in\mathfrak B$ are the functions in 1.3. *Identity 1.* For $f\in\mathfrak B$ we have $\Phi\{f,H^{(0)}\}=\{\Phi f,\Phi H^{(0)}\}$. By (3.5) $\partial_{\theta_l}(\Phi H^{(0)})|_0=0$ and $\partial_{y_l}(\Phi H^{(0)})|_0=\omega_la_l^2$. Hence
$$\bigl(\Phi\{f,H^{(0)}\}\bigr)|_0=\omega\cdot\partial_\theta\,(\Phi f)|_0 .\tag{3.6}$$
Take $f=z_j$. By (1.2), $\{z_j,H^{(0)}\}=-i(\omega_j+u_j)z_j-i\zeta\sum_x\partial P_x/\partial\bar z_j$, a polynomial in $u,z,\bar z$. Since $\Phi$ is a homomorphism, (3.6) becomes the identity in 1, with $\tilde K$ instead of $\overline K$. For real $\omega$ all functions $F,E$ of all steps are real for real arguments: $P_x$ is real; if $f$ is real with $\langle f\rangle=0$, then $\overline{\mathcal L^{-1}f}$ solves the same equation $\omega\cdot\partial_\theta F=f$, $\langle F\rangle=0$, and so equals $\mathcal L^{-1}f$; the other operations in (3.2) preserve reality. So $\Phi$ commutes with complex conjugation, $\tilde K=\overline K$ and $U$ is real.

*Trees.* $z_j$ is the rooted family with the only tree $\{o\}$, $k_o=-e_j$, $\hat f=a_j(1+y_j)^{1/2}$. With $w_o=a_j$ its norm $|\cdot|^o_{\beta_0,1/2}$ is $\le2$. $u_j$ is the rooted family $\{o\}$ with $k_o=0$, $\hat f=u_j$; with $w_o=1/b_j$ its norm is $\frac12$. We apply successively $\exp(\mathcal X_\nu)$ by means of 2.5 and 2.6; for $u_j$ we use $\mathcal Xf=-D_Ef$, which is correct as $\{f,F\}=0$ for $f\in\mathcal U[[\zeta]]$. As in Lemma 3.2 all trees which occur are admissible: new edges have step $\nu$, new marks are contained in $\nu$-blocks, and the root lies in no $\nu$-block. By Lemma 3.3 the norms $|\cdot|^o_{\beta_\nu,r_\nu}$ of $\Phi_\nu z_j$ and $\Phi_\nu u_j$ are at most $2C_\Pi$. Since $\exp(\mathcal X_\nu)f-f$ contains only trees with $|T|\ge2^\nu$, the function $\hat f_T$ in $\Phi_\nu z_j$ or $\Phi_\nu u_j$ does not change any more as soon as $2^\nu>|T|$; this is $\hat f_T$ in $\Phi z_j$ or $\Phi u_j$. Let $c_T$ be its value at $y=0,u=0$ multiplied by the factors $1/i$ of $\mathrm d_T$, and let $\mathcal T_j^z$, $\mathcal T_j^u$ be the sets of all $T$, $|T|\ge1$, with $c_T\ne0$ which occur in this way for some $\Lambda$. The coefficient $\hat f_T$ is computed from the $P_{x(v)}$, $v\in V(T)$, by a finite recursion which involves only subtrees of $T$; so $c_T$ does not depend on $\Lambda$, nor on $\omega$ or $b$. *Bound 2.* Every finite set of trees occurs in some $\Lambda$ and is final for some $\nu$. Since $\beta_\nu>\beta_\infty$, the sums in 2 over any finite set of trees are therefore at most $2C_\Pi a_j$ and $2C_\Pi/b_j$. Taking the supremum over all finite sets we get 2 with $C_2=2C_\Pi$. *Number of marks.* The rooted family $u_j$ is of type I ($|T|=0$, $q=1$, no mark). By Lemma 3.4 all $\Phi_\nu u_j$ are of type I; at $u=0$ only $q=0$ remains. Finally an edge of step $\nu$ or a mark of index $\nu$ is created only together with a $\nu$-block, so $2^\nu\le|T|$; hence the number of possible $T$ with $|T|=n$ is finite, and bounded independently of $j$. $\square$

(The algebra of this section was also checked by a computer calculation, see 7.5.)

## 4. Products of small divisors

In this section $\omega=(\omega_j)_{j\in J}$ are independent and uniform on $[0,1]$, $0<\kappa\le1$, $0<\varepsilon<1$ and
$$b_x=\varepsilon^{-\kappa}\langle x\rangle^{d+\kappa}\ \ (\ge1).$$
Constants $C,C_3,C_4,\dots$ depend only on $(d,R,D)$, constants $C_\kappa$ also on $\kappa$. Let $S(\alpha),k_\alpha,b_*(\alpha)$ be as in Section 2.

**Definition 4.1.** A *hierarchy* $\mathfrak h$ is a finite forest with node set $V$, with maps $x,k,s$ as in Definition 2.1 which satisfy (T1), and with a finite set $\mathcal D_\nu$ of subsets $\alpha\subset V$ for every $\nu\ge0$, such that for each $\nu$ the sets in $\mathcal D_\nu$ are pairwise disjoint and satisfy (T2) and (T4). For $\alpha\in\mathcal D_\nu$ let
$$\lambda(\alpha)=\log^+\frac1{b_*(\alpha)\,|\langle k_\alpha,\omega\rangle|}\in[0,\infty].$$

*If $T$ is an admissible tree or rooted tree and $\iota\in\{0,1\}$, we get a hierarchy by deleting the root (if there is one) and putting $\mathcal D_\nu=\{\alpha:(\nu,\iota,\alpha)\in\mathcal D(T)\}$.* (The root is in no $\alpha$; the $\nu$-constituents which do not contain the root remain connected components when the root is deleted.)

**Proposition 4.2.** There is a function $p_1(\varepsilon)=p_1(\varepsilon;d,R,D,\kappa)$, $p_1(\varepsilon)\to0$ as $\varepsilon\to0$, such that with probability at least $1-p_1(\varepsilon)$ the inequality
$$\sum_{\nu\ge0}\sum_{\alpha\in\mathcal D_\nu}\lambda(\alpha)\le\kappa\sum_{v\in V}\Bigl(\log\frac1\varepsilon+\log\langle x(v)\rangle\Bigr)\tag{4.1}$$
holds for all hierarchies $\mathfrak h$ simultaneously. (Hierarchies which differ only by the names of the nodes are identified; so there are only countably many, and this is an event.)

The rest of the section is the proof.

**4.1 Preliminaries.** *(a) Linearly independent vectors.* Let $k^{(1)},\dots,k^{(m)}\in\mathbb Z^J$ be finitely supported and linearly independent, and $\delta_1,\dots,\delta_m>0$. Then
$$\mathbb P\bigl(|\langle k^{(i)},\omega\rangle|\le\delta_i,\ i=1,\dots,m\bigr)\le\prod_{i=1}^m2\delta_i.\tag{4.2}$$
For there is a set $I$ of $m$ sites such that $\det(k^{(i)}_j)_{i\le m,j\in I}$ is a nonzero integer. For fixed $\omega_j$, $j\notin I$, the map $\omega_I\mapsto(\langle k^{(i)},\omega\rangle)_i$ is affine with a determinant of modulus $\ge1$, so the preimage of a box of volume $\prod2\delta_i$ has volume $\le\prod2\delta_i$.

*(b) $k$-trees.* A *$k$-tree* is a finite tree with maps $x,k$ which satisfy (T1) (no steps, no marks); we denote it, like its node set, by $\alpha$. The number of $k$-trees with $n$ nodes which have a node at a given position is at most $C_3^n$: there are at most $4^n$ rooted plane trees with $n$ nodes, at most $\#B(0,2R)$ possible displacements along an edge, and at most $\#\mathcal K_0$ possible vectors $k(v)$ for a given $x(v)$. Each $\alpha\in\mathcal D_\nu$ in a hierarchy is a $k$-tree (it is connected by (T2)).

*(c) All scales.* Let $C_4=1+\log C_3$. With probability at least $1-C_\kappa\varepsilon^\kappa$,
$$\lambda(\alpha)\le C_4|\alpha|\quad\text{for every }k\text{-tree }\alpha\text{ with }k_\alpha\ne0.\tag{4.3}$$
For if $x$ is the position of a node of $\alpha$ at which $\langle x(v)\rangle$ is minimal, $\lambda(\alpha)>C_4n$ implies $|\langle k_\alpha,\omega\rangle|<\varepsilon^\kappa\langle x\rangle^{-d-\kappa}e^{-C_4n}$, and by (4.2) the probability that this happens for some $\alpha$ is at most $\sum_x\sum_nC_3^n\,2\varepsilon^\kappa\langle x\rangle^{-d-\kappa}e^{-C_4n}\le C_\kappa\varepsilon^\kappa$.

**4.2 Parameters and blocks of scales.** Let
$$\vartheta=\frac{\kappa}{500d},\qquad\vartheta_1=\frac{\kappa}{200d}.$$
We shall choose, in this order, $c_1\in(0,1)$ depending on $\vartheta$; $\varrho\in(0,\frac1{32d}]$ depending on $\kappa,c_1$; an integer $h\ge1$ depending on $\vartheta$; $c_0\in(0,\frac1{32d}]$ depending on $\vartheta_1,\varrho,h$; all depend also on $(d,R,D)$. Finally there is an integer $\nu_*$, which is assumed to be larger than a number $\nu_0$ depending on $(d,R,D,\kappa)$; "for $\nu_*$ large" refers to such conditions. At the end $\nu_*$ will be proportional to $\kappa\log(1/\varepsilon)$. Define
$$N_0=\nu_*,\quad N_{i+1}=\lceil(1+\varrho)N_i\rceil,\quad\ell_i=N_{i+1}-N_i,\quad\rho_i=2^{N_i/(8d)}\qquad(i\ge0).$$
For $\nu_*$ large, $\varrho N_i\le\ell_i\le2\varrho N_i$ and $N_{i+1}\le2N_i$. The scales $\nu$ with $N_i\le\nu<N_{i+1}$ form the *block* $i$. A node $v$ is *$i$-near* if $\langle x(v)\rangle\le\rho_i$ and *$i$-far* otherwise; a site $j$ is *$i$-far* if $\langle j\rangle>3\rho_i$. For a set $\alpha$ of nodes with $2^\nu\le|\alpha|<2^{\nu+1}$, $\nu$ in block $i$, let

* $m(\alpha)$ be the number of $i$-far nodes in $\alpha$,
* $k_\alpha^{\rm f}$ be the restriction of $k_\alpha$ to the $i$-far sites, and $w(\alpha)=\#\operatorname{supp}k_\alpha^{\rm f}$.

We note: (i) there are at most $C\rho_i^d=C2^{N_i/8}$ sites which are not $i$-far. (ii) If $j$ is $i$-far and $|x(v)-j|\le R$, then $\langle x(v)\rangle\ge3\rho_i-R>2\rho_i$ for $\nu_*$ large; so $w(\alpha)\le K_Rm(\alpha)$. (iii) If a node $v$ is $i$-far, then $N_i<8d\log_2\langle x(v)\rangle$; hence
$$\sum_{i:\,v\ i\text{-far}}\ell_i\le16d\log_2\langle x(v)\rangle,\tag{4.4}$$
because the sum is at most $N_{i_0+1}\le2N_{i_0}$ for the largest such $i_0$. In the same way $\ell_i\le2\varrho N_i\le16d\varrho\log_2\langle j\rangle$ if the site $j$ is $i$-far.

**4.3 One divisor in a large scale.**

**Lemma 4.3.** There are constants $C_5$ and $C_6\ge eK_R$ such that for $\nu_*$ large, with probability at least $1-C_\kappa\exp(-\frac12 2^{\nu_*/4})$, the following holds for all $i\ge0$, all $\nu$ in block $i$ and all $k$-trees $\alpha$ with $2^\nu\le|\alpha|<2^{\nu+1}$ and $k_\alpha\ne0$: with $m=m(\alpha)$, $w=w(\alpha)$,
$$\lambda(\alpha)\le\vartheta m+2^{\nu/4}+C_5\,w\log\frac{C_6m}w\qquad(\text{the last term is }0\text{ if }w=0).\tag{4.5}$$

*Proof.* Fix $i,\nu,m,w$. We count the vectors $k_\alpha$ which can occur. *The part $k_\alpha-k_\alpha^{\rm f}$* is an integer vector on at most $C2^{\nu/8}$ sites with $|\cdot|_1\le D2^{\nu+1}$; for $\nu_*$ large there are at most $\exp(\frac142^{\nu/4})$ such vectors.

*The part $k_\alpha^{\rm f}$*, $w\ge1$. Let $Y_1,\dots,Y_c$ be those connected components of the subgraph of $\alpha$ induced by its $i$-far nodes which contain a node with $\langle x(v)\rangle>2\rho_i$. By (ii) only nodes in $\bigcup Y_l$ contribute to $k^{\rm f}_\alpha$. So $\operatorname{supp}k^{\rm f}_\alpha\subset\bigcup_lS(Y_l)$ and $|k_\alpha^{\rm f}|_1\le Dm$.

*Case I: $\alpha$ contains an $i$-near node.* Since $\alpha$ is connected, each $Y_l$ contains a node $y_l$ adjacent to an $i$-near node; so $\langle x(y_l)\rangle\le\rho_i+2R$. As $Y_l$ also contains a node with $\langle x(v)\rangle>2\rho_i$, $|Y_l|\ge(\rho_i-2R)/2R\ge\rho_i/4R$, hence $c\le c_{\max}:=4Rm/\rho_i$. For each $l$ take a walk in the tree $Y_l$ which starts at $y_l$ and visits all nodes in $2|Y_l|-2$ steps; write the nodes of these walks one after the other: $v_1,\dots,v_L$, $L\le2m$. For $j\in\operatorname{supp}k^{\rm f}_\alpha$ let $t(j)$ be the smallest $t$ with $|x(v_t)-j|\le R$, and enumerate $\operatorname{supp}k^{\rm f}_\alpha=\{j_1,\dots,j_w\}$ such that $t(j_1)\le\dots\le t(j_w)$; put $t(j_0)=1$ and $j_0=x(v_1)$. The set $\operatorname{supp}k_\alpha^{\rm f}$ is determined by the following data.

* The number $c$, the times at which the walks start, and the positions $x(y_l)$. The number of possibilities is at most $\sum_{1\le c\le c_{\max}}\binom{2m}c(C\rho_i^d)^c\le e^{\varpi_im}$ with $\varpi_i:=\frac{4R}{\rho_i}(1+\log(C\rho_i^{d+1}))$. (Use $\binom{2m}c\le(2em/c)^c$ and that $(A/c)^c$ increases for $c<A/e$.)
* The times $t(j_q)$: at most $\binom{2m+w}w\le(e(2m+w)/w)^w$ possibilities.
* The points $j_q$. Let $g_q=t(j_q)-t(j_{q-1})$. If $t(j_{q-1})$ and $t(j_q)$ belong to the same walk, then $|j_q-j_{q-1}|\le2R+2Rg_q$; otherwise $|j_q-x(y_l)|\le R+2Rg_q$ for the walk $l$ to which $t(j_q)$ belongs. So the number of possibilities is at most $\prod_qC(1+g_q)^d\le C^w(1+2m/w)^{dw}$, by the inequality of the arithmetic and geometric means.

Given the support, there are at most $2^w\binom{Dm}w\le(2eDm/w)^w$ vectors $k^{\rm f}_\alpha$. Since $w\le K_Rm$, the number of possible $k^{\rm f}_\alpha$ is at most $\exp(\varpi_im+C_5w\log(C_6m/w))$ with suitable $C_5$, $C_6\ge eK_R$.

*Case II: all nodes of $\alpha$ are $i$-far.* Let $v_1$ be a node with minimal $\langle x(v_1)\rangle$ and $x=x(v_1)$. We use one walk through $\alpha$, starting at $v_1$. For given $x$ the number of possible $k_\alpha^{\rm f}$ is at most $\exp(C_5w\log(C_6m/w))$.

Let $t_0$ be the right side of (4.5). $\lambda(\alpha)>t_0$ implies $|\langle k_\alpha,\omega\rangle|<b_*(\alpha)^{-1}e^{-t_0}$, where $b_*(\alpha)\ge1$ and $b_*(\alpha)^{-1}=\varepsilon^\kappa\langle x\rangle^{-d-\kappa}$ in Case II. By (4.2), if $\nu_*$ is so large that $\varpi_i\le\vartheta$ for all $i$, the probability that (4.5) is violated for some $\alpha$ with the given $\nu,m,w$ is at most
$$\exp\bigl(\tfrac142^{\nu/4}+\varpi_im+C_5w\log\tfrac{C_6m}w\bigr)\cdot2e^{-t_0}\bigl(1+\textstyle\sum_x\varepsilon^\kappa\langle x\rangle^{-d-\kappa}\bigr)\le C_\kappa\exp(-\tfrac342^{\nu/4}).$$
(For $w=0$ the same holds, with $k^{\rm f}_\alpha=0$.) There are at most $C4^\nu$ pairs $(m,w)$; summing over them and over $\nu\ge\nu_*$ we get the claim. $\square$

Since $\tau\log(C_6/\tau)\le C_6/e$ for $\tau>0$, (4.5) implies, with $C_7=1+C_5C_6/e$,
$$\lambda(\alpha)\le C_7\,(m(\alpha)+2^{\nu/4}).\tag{4.6}$$

**4.4 Serious sets.** From now on let $\omega$ be such that (4.3) and (4.5) hold, and let $\mathfrak h$ be a hierarchy. We call $\alpha\in\mathcal D_\nu$, $\nu$ in block $i$, *serious* if
$$m(\alpha)\ge2^{(1-c_0)\nu}\quad\text{and}\quad\lambda(\alpha)>2\vartheta m(\alpha)+2^{\nu/4}.$$
If $\alpha$ is not serious, then
$$\lambda(\alpha)\le2C_72^{-c_0\nu}|\alpha|+3\vartheta\,m(\alpha).\tag{4.7}$$
Indeed, if the first condition fails, use (4.6) and $2^{\nu/4}\le2^{(1-c_0)\nu}\le2^{-c_0\nu}|\alpha|$; if only the second fails, $\lambda(\alpha)\le2\vartheta m(\alpha)+2^{\nu/4}\le3\vartheta m(\alpha)$, as $2^{\nu/4}\le\vartheta2^{\nu/2}\le\vartheta m(\alpha)$ for $\nu_*$ large. If $\alpha$ is serious, then by (4.5) $\vartheta m<C_5w\log(C_6m/w)$. The function $\tau\log(C_6/\tau)$ is increasing on $(0,C_6/e]$ and $w/m\le K_R\le C_6/e$; hence there is $c_1=c_1(\vartheta;d,R,D)\in(0,1)$ with
$$w(\alpha)\ge c_1m(\alpha),\qquad2\vartheta m(\alpha)<\lambda(\alpha)\le2C_7m(\alpha)\qquad(\alpha\text{ serious}).\tag{4.8}$$

*Nested or disjoint.* Let $\alpha'\in\mathcal D_{\nu'}$, $\alpha\in\mathcal D_\nu$, $\nu'<\nu$. By (T2) $\alpha'$ is connected by edges of step $\le\nu'<\nu$, so it is contained in a $\nu$-constituent; $\alpha$ is a union of $\nu$-constituents. So $\alpha'\subset\alpha$ or $\alpha'\cap\alpha=\emptyset$. For $\nu'=\nu$ the sets are disjoint or equal. Let $\mathcal S_i$ be the set of all serious $\alpha\in\bigcup_{N_i\le\nu<N_{i+1}}\mathcal D_\nu$ and $\mathcal S_i^{\max}$ the set of its maximal elements with respect to inclusion. The sets in $\mathcal S_i^{\max}$ are pairwise disjoint, and every $\alpha\in\mathcal S_i$ is contained in exactly one $A\in\mathcal S_i^{\max}$.

*Constituents.* Every $\nu$-constituent with $\nu\ge N_i$ is a union of $N_i$-constituents; so every $\alpha\in\mathcal D_\nu$ with $\nu$ in block $i$ is a union of $N_i$-constituents. For $A\in\mathcal S_i^{\max}$ and a site $j$ let $n_A(j)$ be the number of $N_i$-constituents $\xi\subset A$ with $j\in S(\xi)$. An $i$-far site $j$ is *shared in $A$* if $n_A(j)\ge2$. A set $\alpha\in\mathcal S_i$, $\alpha\subset A\in\mathcal S_i^{\max}$, is *crowded* if at least half of the sites of $\operatorname{supp}k_\alpha^{\rm f}$ are shared in $A$, otherwise it is *free*.

**4.5 Crowded sets.** Let $A\in\mathcal S^{\max}_i$ and $\nu$ in block $i$. By (4.8), since the sets in $\mathcal D_\nu$ are disjoint unions of $N_i$-constituents,
$$\sum_{\alpha\in\mathcal D_\nu,\,\alpha\subset A\text{ crowded}}\lambda(\alpha)\le\frac{2C_7}{c_1}\sum_\alpha w(\alpha)\le\frac{4C_7}{c_1}\sum_\alpha\#\{j\in S(\alpha):j\text{ shared in }A\}\le\frac{4C_7}{c_1}\sum_{j\text{ shared in }A}n_A(j)\le\frac{8C_7}{c_1}\sum_{j\ i\text{-far}}(n_A(j)-1)^+ .$$
Let $n_i(j)$ be the number of all $N_i$-constituents $\xi$ of $\mathfrak h$ with $j\in S(\xi)$. Each $A\in\mathcal S^{\max}_i$ is connected by edges of step $<N_{i+1}$, so it lies in one $N_{i+1}$-constituent. If $\Xi$ is an $N_{i+1}$-constituent with $j\in S(\Xi)$ and $n_\Xi(j)$ is the number of $N_i$-constituents $\xi\subset\Xi$ with $j\in S(\xi)$, then $\sum_{A\subset\Xi}(n_A(j)-1)^+\le n_\Xi(j)-1$, because the $A$'s are disjoint. Summing over $\Xi$ we get $\sum_{A\in\mathcal S_i^{\max}}(n_A(j)-1)^+\le n_i(j)-n_{i+1}(j)$. Therefore the sum of $\lambda(\alpha)$ over all crowded $\alpha$ of all blocks is at most
$$\frac{8C_7}{c_1}\sum_i\ell_i\sum_{j\ i\text{-far}}(n_i(j)-n_{i+1}(j))\le\frac{8C_7}{c_1}\sum_j16d\varrho\,\log_2\langle j\rangle\;n_0(j)\le\frac{128\,d\,C_7K_R\,\varrho}{c_1}\sum_{v\in V}\bigl(\log_2\langle x(v)\rangle+\log_2(1+R)\bigr),$$
where we used that $n_i(j)$ is nonincreasing in $i$, the bound for $\ell_i$ after (4.4), and $n_0(j)\le\#\{v:|x(v)-j|\le R\}$. *We choose $\varrho\le\frac1{32d}$ such that $128\,d\,C_7K_R\,\varrho\,c_1^{-1}(1+\log_2(1+R))\le\kappa/8$.* Then
$$\sum_{\text{crowded }\alpha}\lambda(\alpha)\le\frac\kappa8\sum_{v\in V}(1+\log_2\langle x(v)\rangle).\tag{4.9}$$

**4.6 Free sets.** *We choose*
$$h=\Bigl\lceil\log_2\frac{8C_7}\vartheta\Bigr\rceil,\qquad c_0=\min\Bigl\{\frac1{32d},\ \frac{\vartheta_1\varrho}{8h(C_8+3)}\Bigr\},$$
where $C_8=C_8(d,R,D)$ is the constant which appears in the counting argument (c) below; it does not depend on $\vartheta,\vartheta_1,c_1,\varrho,h,c_0$.

**Lemma 4.4.** Consider the inequality
$$\sum_{\alpha\in\mathcal S_i,\ \alpha\subset A,\ \alpha\text{ free}}\lambda(\alpha)\le\vartheta_1\,\ell_i\,m(A).\tag{4.10}$$
For $\nu_*$ large, the probability that (4.5) holds (for all $\alpha$ as in Lemma 4.3) and that (4.10) is violated for some hierarchy, some $i\ge0$ and some $A\in\mathcal S_i^{\max}$ is at most $C_\kappa\exp(-2^{\nu_*/2})$.

*Proof.* Suppose that (4.5) holds and that (4.10) is violated for some $\mathfrak h,i,A$. Let $\mathcal A$ be the set of free $\alpha\in\mathcal S_i$ with $\alpha\subset A$, and $n:=m(A)$.

*(a) Selection of a subfamily.* For integers $\sigma\ge0$ let $\mathcal A_\sigma=\{\alpha\in\mathcal A:2^\sigma\le m(\alpha)<2^{\sigma+1}\}$. If $\alpha\in\mathcal A_\sigma\cap\mathcal D_\nu$, then $2^{(1-c_0)\nu}\le m(\alpha)<2^{\sigma+1}$ and $2^\sigma\le m(\alpha)\le|\alpha|<2^{\nu+1}$. So $\sigma-1<\nu<(\sigma+1)/(1-c_0)$ and $\sigma\le\nu<N_{i+1}\le2N_i$. The number of such integers $\nu$ is at most
$$\frac{\sigma+1}{1-c_0}-(\sigma-1)+1\le2c_0(\sigma+1)+3\le5c_0N_i ,$$
if $c_0\nu_*\ge4$. Hence for every $\sigma$ with $\mathcal A_\sigma\ne\emptyset$ there is a $\nu_\sigma$ such that $\mathcal A'_\sigma:=\mathcal A_\sigma\cap\mathcal D_{\nu_\sigma}$ satisfies $\sum_{\mathcal A'_\sigma}\lambda\ge(5c_0N_i)^{-1}\sum_{\mathcal A_\sigma}\lambda$. Moreover there is a residue class $\sigma_0$ modulo $h$ such that $\mathcal A':=\bigcup_{\sigma\equiv\sigma_0}\mathcal A'_\sigma$ satisfies
$$\sum_{\alpha\in\mathcal A'}\lambda(\alpha)\ge\frac1{5c_0hN_i}\sum_{\alpha\in\mathcal A}\lambda(\alpha)>\frac{\vartheta_1\ell_in}{5c_0hN_i}\ge\frac{\vartheta_1\varrho}{5c_0h}\,n .\tag{4.11}$$
The sets of one $\mathcal A'_\sigma$ are pairwise disjoint. Now we go through the $\sigma\equiv\sigma_0$ in decreasing order. When we come to $\sigma$, we choose for every $\alpha\in\mathcal A'_\sigma$ which has not been deleted before a site
$$j_\alpha\in\operatorname{supp}k^{\rm f}_\alpha\quad\text{which is not shared in }A;$$
it exists since $\alpha$ is free and $w(\alpha)>0$. Then we delete all $\alpha'\in\bigcup_{\sigma'<\sigma}\mathcal A'_{\sigma'}$ with $j_\alpha\in S(\alpha')$. As $j_\alpha$ is not shared, $j_\alpha\in S(\xi)$ for exactly one $N_i$-constituent $\xi\subset A$; every $\alpha'\in\mathcal A'_{\sigma'}$ is a union of $N_i$-constituents; so $j_\alpha\in S(\alpha')$ if and only if $\xi\subset\alpha'$, and this happens for at most one $\alpha'\in\mathcal A'_{\sigma'}$. By (4.8) the sum of $\lambda(\alpha')$ over the sets deleted because of $\alpha$ is at most
$$\sum_{\sigma'\le\sigma-h}2C_72^{\sigma'+1}\le8C_72^{\sigma-h}\le\vartheta2^\sigma\le\vartheta m(\alpha)\le\tfrac12\lambda(\alpha).$$
Let $\mathcal I$ be the set of all $\alpha\in\mathcal A'$ which are not deleted. Then $\sum_{\mathcal A'}\lambda\le\frac32\sum_{\mathcal I}\lambda$, and by (4.11) and the choice of $c_0$
$$\sum_{\alpha\in\mathcal I}\lambda(\alpha)\ge\frac{2\vartheta_1\varrho}{15c_0h}\,n\ge(C_8+3)\,n .\tag{4.12}$$

*(b) Independence.* The vectors $k_\alpha$, $\alpha\in\mathcal I$, are linearly independent. For let $\alpha\ne\alpha'$ be in $\mathcal I$, $\alpha\in\mathcal A'_\sigma,\alpha'\in\mathcal A'_{\sigma'}$, and suppose $k_{\alpha}(j_{\alpha'})\ne0$. Then $j_{\alpha'}\in S(\alpha)$. If $\sigma<\sigma'$, $\alpha$ would have been deleted. If $\sigma=\sigma'$, then $\alpha\cap\alpha'=\emptyset$ and the only constituent $\xi\subset A$ with $j_{\alpha'}\in S(\xi)$ is contained in $\alpha'$, a contradiction. So $\sigma>\sigma'$. Therefore the square matrix $(k_\alpha(j_{\alpha'}))_{\alpha,\alpha'\in\mathcal I}$ is triangular if $\mathcal I$ is ordered by $\sigma$, and its diagonal elements $k_\alpha(j_\alpha)$ are not $0$.

*(c) Counting.* We bound the number of families $(k_\alpha,l_\alpha)_{\alpha\in\mathcal I}$, $l_\alpha:=\lfloor\lambda(\alpha)\rfloor$, which can occur for given $i$ and $n$. All bounds below hold for $\nu_*$ large. Let $A\in\mathcal D_{\nu_A}$. As $A$ is serious, $n\ge2^{(1-c_0)\nu_A}\ge2^{(1-c_0)N_i}$; with $\nu_A<N_{i+1}\le2N_i$ and $N_{i+1}\le(1+\varrho)N_i+1$ this gives
$$|A|<2^{\nu_A+1}\le2^{1+2c_0N_i}\,n,\qquad n\le|A|<2^{\nu_A+1}\le2^{(1+\varrho)N_i+1}.\tag{4.13}$$
The sets of $\mathcal A'_\sigma$ are disjoint subsets of $A$ with $m(\alpha)\ge2^\sigma$, so $\#\mathcal A'_\sigma\le n2^{-\sigma}$; and $2^{\sigma+1}>2^{(1-c_0)N_i}$ if $\mathcal A'_\sigma\ne\emptyset$. Hence, using (4.13),
$$\#\mathcal I\le4n\,2^{-(1-c_0)N_i}\le8\cdot2^{(\varrho+c_0)N_i}.\tag{4.14}$$
By (T4) for $A$ the number of edges $e\subset A$ with $s(e)\ge N_i$ is at most $\sum_{\nu'\ge N_i}4|A|2^{-\nu'}=8|A|2^{-N_i}\le e_i:=16\cdot2^{-(1-2c_0)N_i}n$. The $N_i$-constituents contained in $A$ are the connected components of $A$ after deletion of these edges.

Let $Y_1,\dots,Y_c$ be the components of the subgraph of $A$ induced by the $i$-far nodes which contain a node with $\langle x(v)\rangle>2\rho_i$. As in the proof of Lemma 4.3, $k^{\rm f}_\alpha$ is, for every $\alpha\subset A$, the restriction of $\sum_{v\in\alpha\cap\bigcup Y_l}k(v)$ to the $i$-far sites.

*Case I: $A$ contains an $i$-near node.* Then $c\le4Rn/\rho_i$ and each $Y_l$ has a node $y_l$ with $\langle x(y_l)\rangle\le\rho_i+2R$. *Case II: all nodes of $A$ are $i$-far.* Then $|A|=n$, and $c=1$, $Y_1=A$ (some $k^{\rm f}_\alpha$ is not $0$); in this case let $\alpha_1$ be a fixed element of $\mathcal I$ and $x$ the position of a node of $\alpha_1$ with minimal $\langle x(v)\rangle$. We count the families as ordered lists, in Case II with $\alpha_1$ as the first member. For every isomorphism class of $(Y_1,\dots,Y_c)$ we fix one representative, so that its nodes and edges have names. The list is determined by the following data.

1. The $k$-trees $Y_1,\dots,Y_c$. In Case I there are at most $n\,2^{2n}\,(C\rho_i^d)^{4Rn/\rho_i}C_3^n\le e^{Cn}$ possibilities (number $c$, sizes, positions of the $y_l$, $k$-trees). In Case II there are at most $C_3^n$ possibilities for given $x$.
2. The set of the edges of $\bigcup Y_l$ which have step $\ge N_i$: at most $(n+1)^{\lfloor e_i\rfloor}\le e^n$ possibilities, since $e_i\log(n+1)\le16\cdot2^{-(1-2c_0)N_i}\,3N_i\,n\le n$. After deletion of these edges $\bigcup Y_l$ falls into at most $c+e_i$ connected pieces. Each piece is contained in one $N_i$-constituent; so for every $\alpha\in\mathcal I$ the set $\alpha\cap\bigcup Y_l$ is a union of pieces.
3. The number $\#\mathcal I\le n$, and for each $\alpha\in\mathcal I$ the set of the pieces contained in $\alpha$: at most $n2^{(c+e_i)\#\mathcal I}$ possibilities. By (4.14) and $\varrho+c_0\le\frac1{16d}$, $\frac{4Rn}{\rho_i}\#\mathcal I\le32R\,2^{(\varrho+c_0-\frac1{8d})N_i}n\le n$ and $e_i\#\mathcal I\le n$; in Case II $c\,\#\mathcal I=\#\mathcal I\le n$. So there are at most $e^{3n}$ possibilities. Data 1-3 determine all $k^{\rm f}_\alpha$.
4. The vectors $k_\alpha-k_\alpha^{\rm f}$, $\alpha\in\mathcal I$: integer vectors on at most $C2^{N_i/8}$ sites with $|\cdot|_1\le D|\alpha|\le D2^{2N_i}$. There are at most $\exp(CN_i2^{N_i/8}\#\mathcal I)\le e^n$ possibilities, by the first inequality in (4.14).
5. The integers $l_\alpha\in[0,2C_72^{2N_i}]$: at most $(3C_72^{2N_i})^{\#\mathcal I}\le e^n$ possibilities.

Altogether there are at most $e^{C_8n}$ families (in Case II: for each $x$), with $C_8=C_8(d,R,D)$.

*(d) Conclusion.* For $\alpha\in\mathcal I$, $|\langle k_\alpha,\omega\rangle|\le b_*(\alpha)^{-1}e^{-l_\alpha}$, where $b_*(\alpha)^{-1}\le1$, and $b_*(\alpha_1)^{-1}=\varepsilon^\kappa\langle x\rangle^{-d-\kappa}$ in Case II. By (b), (4.2) and (4.12) the probability that this holds for a given family is at most
$$2^{\#\mathcal I}e^{-\sum_{\mathcal I}l_\alpha}\le(2e)^{\#\mathcal I}e^{-(C_8+3)n}\le e^{-(C_8+2)n},$$
in Case II with the additional factor $\varepsilon^\kappa\langle x\rangle^{-d-\kappa}$. We sum over the families, over $x\in J$ in Case II, over the integers $n\ge2^{(1-c_0)N_i}\ge2^{N_i/2}$ and over $i\ge0$. The result is at most $C_\kappa\sum_i\sum_{n\ge2^{N_i/2}}e^{-2n}\le C_\kappa\exp(-2^{\nu_*/2})$. $\square$

**4.7 Proof of Proposition 4.2.** For given $\varepsilon$ let $\nu_*=\lfloor\kappa\log(1/\varepsilon)/(2C_4)\rfloor$. This tends to $\infty$ as $\varepsilon\to0$, so all conditions "$\nu_*$ large" are satisfied for $\varepsilon\le\varepsilon_1(d,R,D,\kappa)$. Let $\omega$ be such that (4.3), (4.5) and (4.10) hold; by 4.1(c), Lemma 4.3 and Lemma 4.4 the probability of the complement is at most $p_1(\varepsilon)=C_\kappa\bigl(\varepsilon^\kappa+\exp(-\frac122^{\nu_*/4})+\exp(-2^{\nu_*/2})\bigr)\to0$ (for $\varepsilon>\varepsilon_1$ put $p_1(\varepsilon)=1$). Let $\mathfrak h$ be a hierarchy. Then:

* scales $\nu<\nu_*$: by (4.3) and since the sets of $\mathcal D_\nu$ are disjoint, $\sum_{\nu<\nu_*}\sum_{\alpha\in\mathcal D_\nu}\lambda(\alpha)\le C_4\nu_*\#V\le\frac\kappa2\log\frac1\varepsilon\,\#V$;
* scales $\nu\ge\nu_*$, sets which are not serious: by (4.7), the disjointness, and (4.4) their sum is at most $\sum_{\nu\ge\nu_*}2C_72^{-c_0\nu}\,\#V+3\vartheta\sum_v16d\log_2\langle x(v)\rangle\le\#V+\frac{48}{500}\kappa\sum_v\log_2\langle x(v)\rangle$ for $\nu_*$ large;
* crowded sets: (4.9);
* free sets: by (4.10), the disjointness of the $A\in\mathcal S^{\max}_i$, and (4.4) their sum is at most $\vartheta_1\sum_i\ell_i\#\{v:v\ i\text{-far}\}\le16d\,\vartheta_1\sum_v\log_2\langle x(v)\rangle=\frac{16}{200}\kappa\sum_v\log_2\langle x(v)\rangle$.

Since $\log_2s=\log s/\log2\le\frac32\log s$ for $s\geq1$ and $\frac32(\frac{48}{500}+\frac18+\frac{16}{200})<\frac12$, the total sum is at most $(\frac\kappa2\log\frac1\varepsilon+2)\#V+\frac\kappa2\sum_v\log\langle x(v)\rangle$, which is at most the right side of (4.1) if $\kappa\log(1/\varepsilon)\ge4$. $\square$

*Remark (the simple case of large $M$).* The bound (4.3) alone gives a loss of $e^{C_4}$ per node in every scale. The point of 4.3-4.6 is that for the nodes at $x$ only the scales $\nu\lesssim16d\log_2\langle x\rangle$ matter, and that in these scales the average loss per node and scale is as small as we want.

## 5. Good frequencies and their tori

From now on $M>d$ is fixed and
$$\kappa:=\min\Bigl\{\frac1{20},\frac{M-d}{10}\Bigr\},\qquad b_x:=\varepsilon^{-\kappa}\langle x\rangle^{d+\kappa},\qquad q:=M-d-5\kappa\ge\frac{M-d}2,\qquad n_1:=\Bigl\lceil\frac{d+1}q\Bigr\rceil+1 .$$
Constants $C$ depend on $(d,R,D,M)$. "For small $\varepsilon$" means for $0<\varepsilon\le\varepsilon_2(d,R,D,M)$; the finitely many conditions of this kind are independent of $j,T,N,\omega$. For $n\ge1$ let $\mathcal K_j^{(n)}$ be the set of all $k\in\mathbb Z^J\setminus\{0\}$ with $\operatorname{supp}k\subset B(j,(2n+1)R)$, $|k|_1\le Dn$. If $T$ is a rooted tree at $j$ with $|T|\le n$, then $|x(v)-j|\le2Rn$ for all its nodes, and $k_\alpha\in\mathcal K^{(n)}_j$ for its marks.

**5.1 The good set.** Fix numbers $\gamma_k>0$ ($k\in\mathbb Z^J\setminus\{0\}$ finitely supported; this set is countable) with $\sum_k\gamma_k\le1$. Let $\mathcal G=\mathcal G_\varepsilon$ be the set of all $\omega\in[0,1]^J$ with

* (G1) $|\langle k,\omega\rangle|\ge\varepsilon\gamma_k$ for all finitely supported $k\in\mathbb Z^J\setminus\{0\}$;
* (G2) (4.1) holds for all hierarchies;
* (G3) $|\langle k,\omega\rangle|\ge\varepsilon^\kappa\langle j\rangle^{-d-\kappa}$ for all $j\in J$, $k\in\mathcal K_j^{(n_1)}$, and $\displaystyle\sum_{j\in J}\sum_{k\in\mathcal K_j^{(n_1)}}\Bigl(\frac{\varepsilon\langle j\rangle^{-M}}{|\langle k,\omega\rangle|}\Bigr)^2\le\varepsilon$.

**Lemma 5.1.** $\mathbb P(\mathcal G)\ge1-p_2(\varepsilon)$ with $p_2(\varepsilon)\to0$, $p_2$ depending only on $(d,R,D,M)$.

*Proof.* (G1) fails with probability at most $2\varepsilon$ by (4.2), (G2) with probability at most $p_1(\varepsilon)$. The first part of (G3) fails with probability at most $\sum_j\#\mathcal K_j^{(n_1)}2\varepsilon^\kappa\langle j\rangle^{-d-\kappa}\le C\varepsilon^\kappa$. If $X=\langle k,\omega\rangle$, then $\mathbb P(|X|\le s)\le2s$, so for $\delta\in(0,1]$ we have $\mathbb E(X^{-2}1_{|X|\ge\delta})\le\int_0^{\delta^{-2}}2\tau^{-1/2}d\tau=4/\delta$. With $\delta=\varepsilon^\kappa\langle j\rangle^{-d-\kappa}$ the expectation of the double sum in (G3), restricted to the event that the first part holds, is at most $C\sum_j\varepsilon^2\langle j\rangle^{-2M}\varepsilon^{-\kappa}\langle j\rangle^{d+\kappa}\le C\varepsilon^{2-\kappa}$, because $2M-d-\kappa>d$. So the double sum is $>\varepsilon$ with probability at most $C\varepsilon^{1-\kappa}$. $\square$

*Finite volume.* Let $\Lambda_N=B(0,N)$, and let $\mathcal G_N\subset[0,1]^{\Lambda_N}$ be defined by the same conditions, restricted to $k\in\mathbb Z^{\Lambda_N}$, to hierarchies with $x(v)\in\Lambda_N^\circ$ for all $v$, and to $j\in\Lambda_N$. On the set where (G1) holds, each $\lambda(\alpha)$ is a continuous function of $\omega$; hence $\mathcal G_N$ is compact. If $\omega\in\mathcal G$, then $(\omega_j)_{j\in\Lambda_N}\in\mathcal G_N$. So the Lebesgue measure of $\mathcal G_N$ is at least $1-p_2(\varepsilon)$.

**5.2 Bounds for the terms.** For $T\in\mathcal T^z_j\cup\mathcal T^u_j$ put
$$g_T:=\beta_\infty^{|T|}|c_T|\frac{\prod_{(\nu,\iota,\alpha)\in\mathcal D(T)}b_*(\alpha)}{\prod_{v\ne o}a_{x(v)}^2b_{x(v)}},\qquad\mathfrak w_T:=\prod_{v\ne o}\beta_\infty^{-1}\varepsilon^{1-5\kappa}\langle x(v)\rangle^{-q}.$$
By Proposition 3.5, $\sum_{T\in\mathcal T_j^z}g_T\le C_2a_j$ and $\sum_{T\in\mathcal T_j^u}g_T\le C_2/b_j$. Let $\omega\in\mathcal G_N$ and $T\in\mathcal T_j(\Lambda_N)$, or $\omega\in\mathcal G$. For each mark, $|\langle k_\alpha,\omega\rangle|^{-1}\le b_*(\alpha)e^{\lambda(\alpha)}$. Applying (G2) to the two hierarchies of $T$ ($\iota=0,1$) we get $\prod_\alpha e^{\lambda(\alpha)}\le\prod_{v\ne o}\varepsilon^{-2\kappa}\langle x(v)\rangle^{2\kappa}$, and since $\varepsilon a_x^2b_x=\varepsilon^{1-\kappa}\langle x\rangle^{-(M-d-\kappa)}$,
$$\varepsilon^{|T|}|c_T|\,|\mathrm d'_T(\omega)|\le g_T\prod_{v\ne o}\beta_\infty^{-1}\varepsilon^{1-3\kappa}\langle x(v)\rangle^{-(M-d-3\kappa)}\le g_T\,\mathfrak w_T.\tag{5.1}$$
As $1-5\kappa\ge\frac34$, for small $\varepsilon$ and all $T$ with $|T|=n\ge1$
$$D(1+n)^2(1+2Rn)^{d+1}\,\mathfrak w_T\le D(1+n)^2(1+2Rn)^{d+1}(\beta_\infty^{-1}\varepsilon^{1/4})^n\varepsilon^{n/2}\le\varepsilon^{n/2}.\tag{5.2}$$
So the series
$$K_j(\theta)=a_je^{-i\theta_j}+\sum_{T\in\mathcal T_j^z}\varepsilon^{|T|}c_T\,\mathrm d'_T(\omega)e^{i\langle k_T,\theta\rangle},\qquad U_j=\sum_{T\in\mathcal T_j^u}\varepsilon^{|T|}c_T\,\mathrm d'_T(\omega)\qquad(\omega\in\mathcal G)\tag{5.3}$$
converge absolutely, even with the additional factors $(1+|T|)^2$ ($U_j$ is real by Proposition 3.5.1), and the same holds, with the same bounds, for the series $K_j^{\Lambda_N},U_j^{\Lambda_N}$ at $\zeta=\varepsilon$ if $\omega\in\mathcal G_N$.

**Proposition 5.2.** Let $\varepsilon$ be small.

1. $|U_j(\omega)|\le C\varepsilon\langle j\rangle^{-M}$ for $\omega\in\mathcal G$, $j\in J$; and $\sum_{T}\varepsilon^{|T|}|c_T\,\mathrm d'_T(\omega)|\le C\varepsilon\langle j\rangle^{-M}$ for $\omega\in\mathcal G_N$, where $T$ runs through $\mathcal T_j^u(\Lambda_N)$.
2. Let $\omega\in\mathcal G$ and $v:=\omega+U(\omega)$. Then the map $K$ in (5.3) is continuous and injective, $t\mapsto K(\theta+t\omega)$ solves (0.1) for every $\theta\in\mathbb T^J$, and $|K_j(\theta)-a_je^{-i\theta_j}|\le C\varepsilon^{1/2}a_j$.

*Proof.* *1.* Let $T\in\mathcal T_j^u$. If $|T|=1$, $T$ has no mark by Proposition 3.5.3, and the sum of these terms is at most $C\varepsilon\sup\{a_{x}^2:|x-j|\le2R\}\le C\varepsilon a_j^2$ by Proposition 3.5.2 with $b\equiv1$. If $|T|\ge2$, at least two nodes $v\ne o$ satisfy $|x(v)-j|\le4R$, since $T$ is connected. So by the first inequality in (5.1) the sum of these terms is, for small $\varepsilon$, at most
$$\frac{C_2}{b_j}\,C\varepsilon^{2(1-3\kappa)}\langle j\rangle^{-2(M-d-3\kappa)}=C\varepsilon^{2-5\kappa}\langle j\rangle^{-(2M-d-5\kappa)}\le C\varepsilon\langle j\rangle^{-M}.$$

*2.* The last bound follows from (5.1), (5.2). *Equation.* First let $\Lambda=\Lambda_N$; the restriction of $\omega$ is in $\mathcal G_N$. All series in Proposition 3.5.1 converge absolutely at $\zeta=\varepsilon$ in the norm "sum of the moduli of the Fourier coefficients", which is submultiplicative; for the left side note that $|\langle k_T,\omega\rangle|\le|k_T|_1\le D|T|+1$. So the identity between the coefficients of all powers of $\zeta$ implies the identity for $\zeta=\varepsilon$. Now let $N\to\infty$. For fixed $j$ all $x$ with $|x-j|\le R$ belong to $\Lambda_N^\circ$ for large $N$, and $K_l^{\Lambda_N}\to K_l$, $\omega\cdot\partial_\theta K_l^{\Lambda_N}\to\omega\cdot\partial_\theta K_l$, $U_j^{\Lambda_N}\to U_j$ in the same norm, for each $l$. Hence
$$\omega\cdot\partial_\theta K_j=-iv_jK_j-i\varepsilon\sum_{|x-j|\le R}\frac{\partial P_x}{\partial\bar z_j}(K,\overline K),$$
where the left side is the series (5.3) differentiated term by term. Since $\frac{d}{dt}e^{i\langle k,\theta+t\omega\rangle}=i\langle k,\omega\rangle e^{i\langle k,\theta+t\omega\rangle}$ and the differentiated series converges uniformly, $\frac d{dt}K_j(\theta+t\omega)=(\omega\cdot\partial_\theta K_j)(\theta+t\omega)$. This is (0.1).

*Continuity.* Each $K_j$ is a uniformly convergent series of continuous functions of finitely many $\theta_l$.

*Injectivity.* Let $\mathrm{dist}$ be the distance in $\mathbb T$, and $\Delta:=\sup_l\mathrm{dist}(\theta_l,\theta'_l)$. Write $K_j(\theta)=a_je^{-i\theta_j}(1+\chi_j(\theta))$, $\chi_j(\theta)=a_j^{-1}\sum_T\varepsilon^{|T|}c_T\mathrm d'_T(\omega)e^{i\langle k_T+e_j,\theta\rangle}$; here $|k_T+e_j|_1\le D|T|$, as $k(o)=-e_j$. By (5.1), (5.2), $|\chi_j|\le C\varepsilon^{1/2}$ and $|\chi_j(\theta)-\chi_j(\theta')|\le C\varepsilon^{1/2}\Delta$. If $K(\theta)=K(\theta')$, then $(e^{-i\theta_j}-e^{-i\theta'_j})(1+\chi_j(\theta))=e^{-i\theta'_j}(\chi_j(\theta')-\chi_j(\theta))$, hence $\frac2\pi\mathrm{dist}(\theta_j,\theta'_j)\cdot\frac12\le C\varepsilon^{1/2}\Delta$ for all $j$, so $\Delta\le C\varepsilon^{1/2}\Delta$ and $\Delta=0$ for small $\varepsilon$. $\square$

## 6. The law of $v=\omega+U(\omega)$; end of the proof of Theorem 1

For $N\in\mathbb N$ and $j\in\Lambda_N$ let
$$V_N(\omega)_j=\omega_j+U_j^{(N)}(\omega),\qquad U_j^{(N)}(\omega)=\sum_{T\in\mathcal T_j^u(\Lambda_N),\,|T|\le N}\varepsilon^{|T|}c_T\,\mathrm d'_T(\omega),\qquad\omega\in\mathcal G_N .$$
This is a finite sum of rational functions, whose denominators do not vanish on $\mathcal G_N$; so it is defined and smooth in an open neighbourhood $O_N$ of the compact set $\mathcal G_N$ in $\mathbb R^{\Lambda_N}$. It is real valued: the condition $|T|\le N$ is a truncation in powers of $\zeta$, so $U_j^{(N)}(\omega)$ is real by Proposition 3.5.1 for all $\omega\in O_N$ with $\langle k,\omega\rangle\ne0$ for all $k\in\mathbb Z^{\Lambda_N}\setminus\{0\}$; these $\omega$ are dense in $O_N$, and $U^{(N)}_j$ is continuous. Thus $V_N:O_N\to\mathbb R^{\Lambda_N}$.

**Lemma 6.1.** For small $\varepsilon$ and all $N$, $V_N$ is injective on $\mathcal G_N$.

*Proof.* Let $\omega,\omega'\in\mathcal G_N$ and $\eta=\max_j|\omega_j-\omega_j'|$. Let $T\in\mathcal T^u_j(\Lambda_N)$, let $\alpha_1,\dots,\alpha_p$ be the sets in its marks (enumerated with multiplicity), and $X_i=\langle k_{\alpha_i},\omega\rangle$, $X_i'=\langle k_{\alpha_i},\omega'\rangle$. Then
$$\Bigl|\prod_i\frac1{X_i}-\prod_i\frac1{X'_i}\Bigr|\le\sum_{s=1}^p\prod_{i<s}\frac1{|X'_i|}\cdot\frac{|X_s-X_s'|}{|X_sX'_s|}\cdot\prod_{i>s}\frac1{|X_i|},\qquad|X_s-X'_s|\le D|T|\eta .$$
We have $|X_i|^{-1}\le b_*(\alpha_i)e^{\lambda(\alpha_i)(\omega)}$, similarly for $X'_i$, and only the factor $b_*(\alpha_s)$ occurs twice. As $\lambda\ge0$, (G2) for $\omega$ and for $\omega'$ and for $\iota=0,1$ gives the bound $\prod_{v\ne o}\varepsilon^{-4\kappa}\langle x(v)\rangle^{4\kappa}$ for the product of all exponentials. Moreover $b_*(\alpha_s)\le(1+2R|T|)^{d+1}b_j$, because $\alpha_s$ contains a node within distance $2R|T|$ of $j$. Since $p<|T|$,
$$\varepsilon^{|T|}|c_T|\,|\mathrm d'_T(\omega)-\mathrm d'_T(\omega')|\le\eta\,D|T|^2(1+2R|T|)^{d+1}\,b_jg_T\,\mathfrak w_T\le\eta\,b_jg_T\,\varepsilon^{|T|/2}\tag{6.1}$$
by (5.2). The terms with $|T|=1$ do not depend on $\omega$. Summing over $T$ we get $|U_j^{(N)}(\omega)-U_j^{(N)}(\omega')|\le C_2\varepsilon\eta\le\frac12\eta$ for all $j$. So $V_N(\omega)=V_N(\omega')$ implies $\eta\le\frac12\eta$, $\eta=0$. $\square$

**Lemma 6.2.** There is $p_3(\varepsilon)\to0$, depending only on $(d,R,D,M)$, such that for small $\varepsilon$, all $N$ and all $\omega\in\mathcal G_N$
$$\sum_{j,l\in\Lambda_N}\Bigl|\frac{\partial U_j^{(N)}}{\partial\omega_l}(\omega)\Bigr|\le p_3(\varepsilon),\qquad\text{and hence}\qquad|\det DV_N(\omega)-1|\le e^{p_3(\varepsilon)}-1 .$$

*Proof.* With the notation above, $\sum_l|\partial_{\omega_l}\mathrm d'_T|\le\sum_{i=1}^p|k_{\alpha_i}|_1|X_i|^{-1}|\mathrm d'_T|\le D|T|\sum_{i=1}^p|X_i|^{-1}|\mathrm d'_T|$. Trees without marks ($p=0$), in particular those with $|T|=1$, give nothing; so let $p\ge1$.

*(a) $n=|T|\ge n_1$.* As in the proof of Lemma 6.1 (with $\omega'=\omega$) the contribution of $T$ is at most $Dn^2(1+2Rn)^{d+1}b_jg_T\mathfrak w_T$. We need decay in $j$. If $n\le\langle j\rangle/4R$, then $\langle x(v)\rangle\ge\langle j\rangle-2Rn\ge\langle j\rangle/2$ for all $v$, so $\mathfrak w_T\le(2^q\beta_\infty^{-1}\varepsilon^{3/4})^n\langle j\rangle^{-qn}$, where $qn\ge qn_1\ge d+1$. If $n>\langle j\rangle/4R$, then $\mathfrak w_T\le(\beta_\infty^{-1}\varepsilon^{3/4})^n$ and $\varepsilon^{n/4}\le\varepsilon^{\langle j\rangle/16R}$. For small $\varepsilon$ we have $Dn^2(1+2Rn)^{d+1}(2^q\beta_\infty^{-1}\varepsilon^{1/4})^n\le1$ for all $n\geq1$. So the contribution of $T$ is at most $b_jg_T\,\varepsilon^{1/4}(\langle j\rangle^{-d-1}+\varepsilon^{\langle j\rangle/16R})$. Since $\sum_{T\in\mathcal T_j^u}b_jg_T\le C_2$, the sum over $T$ and $j$ is at most $C\varepsilon^{1/4}$.

*(b) $2\le n=|T|<n_1$.* Here we use Proposition 3.5.2 with $b\equiv1$: $|c_T|\le C_2\beta_\infty^{-n}\prod_{v\ne o}a_{x(v)}^2\le Ca_j^{2n}$, because $|x(v)-j|\le2Rn_1$. The number of such $T$ for given $j$ is at most $C$, and $p\le n-1$ by Proposition 3.5.3. Let $Y=\max_i|X_i|^{-1}$. Since $|X_i|\le|k_{\alpha_i}|_1\le Dn_1$, $Dn_1Y\ge1$, and so $|X_i|^{-1}|\mathrm d'_T|\le Y^{p+1}\le(Dn_1Y)^n$. Hence the contribution of $T$ is at most $C(\varepsilon a_j^2Y)^n$. By the first part of (G3), $\varepsilon a_j^2Y\le\varepsilon^{1-\kappa}\langle j\rangle^{-(M-d-\kappa)}\le1$. As $n\ge2$, the contribution is at most
$$C(\varepsilon a_j^2Y)^2\le C\sum_{k\in\mathcal K_j^{(n_1)}}\Bigl(\frac{\varepsilon\langle j\rangle^{-M}}{|\langle k,\omega\rangle|}\Bigr)^2$$
(the sum over those $k$ which are supported in $\Lambda_N$). By the second part of (G3) the sum over $T$ and $j$ is at most $C\varepsilon$.

This proves the first claim. For a matrix $L=(L_{jl})_{j,l\in\Lambda_N}$ we have $\det(1+L)=\sum_{S\subset\Lambda_N}\det(L_{jl})_{j,l\in S}$ and $|\det(L_{jl})_{j,l\in S}|\le\prod_{j\in S}\sum_l|L_{jl}|$, so $|\det(1+L)-1|\le\prod_j(1+\sum_l|L_{jl}|)-1\le\exp(\sum_{j,l}|L_{jl}|)-1$. $\square$

**6.3 The measure of the image.** Let $\mathcal G_N^\flat=\{\omega\in\mathcal G_N:V_N(\omega)\in[0,1]^{\Lambda_N}\}$, a compact set. By Proposition 5.2.1, $|V_N(\omega)_j-\omega_j|\le C\varepsilon\langle j\rangle^{-M}$. So for $\omega\in\mathcal G_N\setminus\mathcal G_N^\flat$ there is a $j$ such that $\omega_j$ has distance $\le C\varepsilon\langle j\rangle^{-M}$ from $\{0,1\}$. This has probability at most $\sum_j2C\varepsilon\langle j\rangle^{-M}\le C\varepsilon$, since $M>d$. Therefore $\operatorname{Leb}(\mathcal G_N^\flat)\ge1-p_2(\varepsilon)-C\varepsilon$.

For small $\varepsilon$, $\det DV_N\ne0$ on $\mathcal G_N$. By the inverse function theorem and compactness, $\mathcal G^\flat_N$ is a finite disjoint union of Borel sets each of which has a neighbourhood on which $V_N$ is a diffeomorphism onto its image. The images of these sets are disjoint by Lemma 6.1. So the change of variables formula gives
$$\operatorname{Leb}\bigl(V_N(\mathcal G_N^\flat)\bigr)=\int_{\mathcal G_N^\flat}|\det DV_N|\,d\omega\ge(2-e^{p_3(\varepsilon)})(1-p_2(\varepsilon)-C\varepsilon)=:1-p(\varepsilon),\qquad p(\varepsilon)\to0 .$$

**6.4 The limit $N\to\infty$.** Let $\mathcal V_N=\{v\in[0,1]^J:(v_j)_{j\in\Lambda_N}\in V_N(\mathcal G^\flat_N)\}$, a closed set with $\mathbb P(\mathcal V_N)\ge1-p(\varepsilon)$ for the uniform product measure, and
$$\mathcal V=\limsup_{N\to\infty}\mathcal V_N=\bigcap_{N'}\bigcup_{N\ge N'}\mathcal V_N .$$
$\mathcal V$ is a Borel set and $\mathbb P(\mathcal V)\ge\limsup_N\mathbb P(\mathcal V_N)\ge1-p(\varepsilon)$.

Let $v\in\mathcal V$. There are $N_1<N_2<\dots$ and $\omega^{(r)}\in\mathcal G_{N_r}$ with $v_j=\omega^{(r)}_j+U_j^{(N_r)}(\omega^{(r)})$ for $j\in\Lambda_{N_r}$. Passing to a subsequence we may assume that $\omega_j^{(r)}\to\omega_j\in[0,1]$ for every $j\in J$.

*$\omega\in\mathcal G$.* For fixed $k$ the inequality (G1) involves finitely many coordinates and holds for $\omega^{(r)}$ if $r$ is large; so it holds for $\omega$. In particular $\langle k,\omega\rangle\ne0$ for all $k$, and all $\lambda(\alpha)$ and $|\langle k,\omega\rangle|^{-1}$ are continuous at $\omega$. So (4.1) for a fixed hierarchy, the first part of (G3) for fixed $j,k$, and the second part of (G3) for every finite partial sum pass to the limit.

*$v=\omega+U(\omega)$.* Fix $j$. For every $n$ there are only finitely many $T\in\mathcal T_j^u$ with $|T|\le n$; they belong to $\mathcal T_j^u(\Lambda_{N_r})$ for large $r$, and $\mathrm d'_T(\omega^{(r)})\to\mathrm d'_T(\omega)$. By (5.1), (5.2) the sums of the terms with $|T|>n$ are at most $C_2b_j^{-1}\varepsilon^{n/2}$, for all $r$ and for $\omega$. Hence $U_j^{(N_r)}(\omega^{(r)})\to U_j(\omega)$ and $v_j=\omega_j+U_j(\omega)$.

By Proposition 5.2, (G1) and $a_j=\langle j\rangle^{-M/2}$, all assertions of Theorem 1 hold for this $v$, with the torus $K$ of (5.3). $\blacksquare$

## 7. Remarks

**7.1 What this does and does not settle.**

* The Claim is proved for all $M>d$, all $d\ge1$, all finite ranges $R$ and degrees $D$, without gauge invariance. In addition $\omega_j-v_j=O(\varepsilon\langle j\rangle^{-M})$, the relative error of the amplitudes is $O(\varepsilon^{1/2})$, and the exceptional probability is $O(\varepsilon^\kappa)$ with $\kappa=\min\{\frac1{20},\frac{M-d}{10}\}$: in the proof $p_1(\varepsilon)=O(\varepsilon^\kappa)$ (the other two terms in 4.7 are smaller than every power of $\varepsilon$, because $2^{\nu_*}$ is of the order of a positive power of $1/\varepsilon$), $p_2=O(\varepsilon^\kappa)$, $p_3=O(\varepsilon^{1/4})$, so $p(\varepsilon)=O(\varepsilon^\kappa)$. Hence the weaker versions which were also asked for are contained in Theorem 1.
* Of the numbers $a_j$ the proof uses only $a_x^2\le\Gamma a_{x'}^2$ for $|x-x'|\le2R$ and $a_j^2\le\langle j\rangle^{-M}$. So the same proof applies to every such profile of actions $a_j^2$ (for example $a_j^2=A_j\langle j\rangle^{-M}$ with $A_j$ between two positive constants, after an obvious change of constants); this is a remark and not used.
* Not settled: $M\le d$, actions without decay, infinite range couplings, couplings of degree 2 (linear hopping), other distributions of the $v_j$. The restriction $M>d$ is used in three places: $\varepsilon a_x^2b_x\le1$ (one divisor $\langle x\rangle^{-d-\kappa}$ per node), $\sum_j\varepsilon\langle j\rangle^{-M}<\infty$ (6.3), and $2M-\kappa>2d$ in Lemma 5.1.
* Nothing is claimed about the measure (in phase space) of the union of the tori, or about the stability of the tori.

**7.2 Uniformity.** The points where a constant could depend on something it must not depend on:

* *Site and volume:* the norms are suprema over sites of sums over trees through the site; Lemma 2.3 only uses $K_R$, $D$, $\Gamma$.
* *KAM step:* the losses in step $\nu$ are powers of $(1+\nu)$, compensated by $\varsigma_\nu=\exp(-2^\nu/(64(1+\nu)^2))$ (the resulting $\beta_\infty$ and $\varepsilon_0$ are absurdly small; nothing was optimised); the factor $p^p/p!$ in Lemma 3.3 appears only once because $F$ and $E$ are always estimated at level 4.
* *Small divisors* do not occur in Sections 2 and 3: the coefficients $c_T$ do not depend on $\omega$.
* *Entropy:* the constant $C_8$ in 4.6 must not depend on $c_0$, because $c_0$ is chosen after $C_8$. The numbers of possibilities in the items 2-5 of (c) are at most $e^{6n}$ as soon as $\nu_*$ is larger than a number depending on all parameters; and $\nu_*\to\infty$ as $\varepsilon\to0$.

**7.3 Steps which I regard as delicate.**

1. Property (T4) and its proof in Lemma 3.2: in the step $\nu$ only $O(|T|2^{-\nu})$ edges are created. This needs that every new edge belongs to a cluster $F$ or $E$ with at least $2^\nu$ nodes. For this reason the averages $\langle G\rangle_{uy}$ are removed by $E_2$; otherwise the equation for the shift $E_1$ would be an implicit one, with arbitrarily many edges in one step.
2. The selection of the family $\mathcal I$ in 4.6(a) and the counting in 4.6(c), in particular that the entropy is $e^{O(n)}$ with $n$ the number of *far* nodes, not the number $|A|$ of all nodes, which can be larger.
3. The telescoping sum in 4.5, which takes care of sites which are visited many times.
4. For $M$ close to $d$: the number of marks is $\le|T|-1$ in $U_j$ (Lemma 3.4), and small trees in Lemma 6.2 must be treated by the expectation in (G3), not by the worst case bound.

If one is content with $M\ge M_0(d,R,D)$, the steps 2-4 are not needed: see Appendix A.

**7.4 What is due to others.** The question is from J. Bourgain, *Recent progress on quasi-periodic lattice Schrödinger operators and Hamiltonian partial differential equations*, Russian Math. Surveys 59:2 (2004), 231-246, Section 3 (quoted here from the statement that was given to me; I have not seen the text). It is repeated in J. Bourgain, *Nonlinear Schrödinger equation with a random potential*, Illinois J. Math. 50 (2006), 183-188 ("the case of polynomial decay rate remains open"; read in the web text of doi 10.1215/ijm/1258059474), and as Problem 1 in X. Yuan, *KAM theorems and open problems for infinite dimensional Hamiltonian with short range*, arXiv:1212.4559 (2012). The earlier results for faster decay are due to J. Fröhlich, T. Spencer, C. E. Wayne, J. Stat. Phys. 42 (1986), 247-274, and J. Pöschel, Comm. Math. Phys. 127 (1990), 351-393 (known to me from that statement and from the introduction of arXiv:1212.4559). For a different model, the quintic NLS on the circle with a random Fourier multiplier, tori with polynomially decaying actions $|j|^{-M}$, $M>4$, are announced in Z. Tong, Y. Li, arXiv:2610.22072v4 (20 December 2026, unrefereed; I have read the introduction only); that paper mentions for lattices only a result with site dependent coupling strengths (arXiv:2508.13501). I have found no paper which treats the question answered here; this was a short search and not a complete one.

The general ideas - quadratically convergent KAM schemes, counterterms with a fixed final frequency, spatial structure, counting of small divisors along trees - are classical. No theorem from the literature is used in the proof except textbook facts (inverse function theorem, change of variables, Fatou's lemma, the number of plane trees). In particular no step rests on an unrefereed text. The organisation of the scheme by trees with an $\omega$-independent bound (Section 3), Proposition 4.2 and its proof, and the comparison of the laws of $v$ and $\omega$ in Section 6 were found for this proof.

**7.5 Computer checks (not a part of the proof).** (a) The formal scheme of Section 3 (formulas (3.2), (3.3)) was carried out in exact arithmetic modulo the prime 998244353: (i) three sites in a chain, a non gauge invariant interaction with terms of degree 4, 5 and 6, steps $\nu=0,1$, orders $\le3$; (ii) two sites, a non gauge invariant interaction of degree 4, steps $\nu=0,1,2$, orders $\le7$; (iii) three sites in a chain, the same interaction as in (ii), steps $\nu=0,1,2$, orders $\le5$. In all cases all terms of degree $\le1$ of the transformed Hamiltonian vanish up to these orders (Lemma 3.1), and identity 1 of Proposition 3.5 holds up to these orders for all sites. (b) In example (ii) the coefficient of $\zeta^n$ in $U_j$ is, for $n\le4$, a sum of functions of $\omega$ which are homogeneous of degrees between $-(n-1)$ and $0$, in accordance with Proposition 3.5.3. (c) Properties (T2), (T3), (T4) and the number of marks (Lemmas 3.2, 3.4) were tested on about 440000 random trees with up to 140 nodes which were generated by the rules (3.2), (3.4), steps $\nu=0,\dots,4$. No violation was found. (d) Two agents, who saw only this text, checked it line by line (one Sections 0-3, 6.1, 6.2, the other Sections 4-6). They found no error; their corrections (one missing limit argument in Proposition 3.5, the remark that $V_N$ is real valued, and small inaccuracies) are included. They also repeated the tests (a)-(c) with their own programs, among them an implementation of the scheme with explicit trees, and tested the combinatorial steps of Section 4 on random and adversarial hierarchies. This is no substitute for an independent referee. The scripts are `check_scheme.py`, `check_scheme3.py`, `check_scheme4.py`, `pole_order.py`, `check_trees.py`.

## Appendix A. A short proof for large $M$ (independent of 4.2-4.7)

This appendix proves Theorem 1 for $M\ge M_0(d,R,D)$ by a short deterministic argument instead of Proposition 4.2. It is logically not needed, but it gives the theorem for large $M$ without the more delicate parts of Section 4. $\lambda(\alpha)$ and hierarchies are defined as in Definition 4.1.

**Proposition A.1.** There is $C_9=C_9(d,R,D)$ such that for $0<\kappa\le1$, with probability at least $1-C_\kappa\varepsilon^\kappa$, for all hierarchies
$$\sum_{\nu\ge0}\sum_{\alpha\in\mathcal D_\nu}\lambda(\alpha)\le C_9\sum_{v\in V}(1+\log\langle x(v)\rangle).\tag{A.1}$$

*Proof.* For a finite set $\alpha$ of nodes let $\mu_\alpha(x)$ be the number of $v\in\alpha$ with $x(v)=x$, and $X(\alpha)=\{x:\mu_\alpha(x)\ge1\}$.

*Step 1.* With probability at least $1-C_\kappa\varepsilon^\kappa$ we have, for every $k$-tree $\alpha$ with $k_\alpha\ne0$,
$$\lambda(\alpha)\le C\sum_{x\in X(\alpha)}(1+\log\mu_\alpha(x)).\tag{A.2}$$
$X=X(\alpha)$ is connected in the graph on $J$ with edges $|x-x'|\le2R$; there are at most $C^p$ such sets with $p$ elements which contain a given point. Let $S=\bigcup_{x\in X}B(x,R)$. For $0\ne k\in\mathbb Z^S$ put $t(X,k)=C'p+2\sum_{j\in S}\log(1+|k_j|)$. By (4.2) the probability that $|\langle k,\omega\rangle|<(\min_Xb_x)^{-1}e^{-t(X,k)}$ for some $X,k$ is at most $\sum_{x_0}2\varepsilon^\kappa\langle x_0\rangle^{-d-\kappa}\sum_pC^pe^{-C'p}\bigl(\sum_{l\in\mathbb Z}(1+|l|)^{-2}\bigr)^{K_Rp}\le C_\kappa\varepsilon^\kappa$ if $C'$ is large. Otherwise $\lambda(\alpha)\le t(X,k_\alpha)$. Since $|(k_\alpha)_j|\le D\sum_{|x-j|\le R}\mu_\alpha(x)\le DK_R\max_{|x-j|\le R}\mu_\alpha(x)$, this implies (A.2).

*Step 2.* For $\mu:J\to\{0,1,2,\dots\}$ with finite support and $|\mu|=\sum\mu(x)$ let $\Psi(\mu)=\log\bigl(|\mu|!/\prod_x\mu(x)!\bigr)\ge0$. Then

* (i) $\Psi(\mu+\mu')\ge\Psi(\mu)+\Psi(\mu')$, because $\prod_x\binom{\mu(x)+\mu'(x)}{\mu(x)}\le\binom{|\mu|+|\mu'|}{|\mu|}$;
* (ii) there is $c>0$ such that, if $\mu=\mu_1+\mu_2$ and $\frac14|\mu|\le|\mu_1|\le\frac34|\mu|$, then $\Psi(\mu)-\Psi(\mu_1)-\Psi(\mu_2)\ge c\sum_{x:\mu(x)\ge1}(1+\log\mu(x))-\log(|\mu|+1)$;
* (iii) $\Psi(\mu)\le\sum_x\mu(x)\log(1/p(x))$ for every probability distribution $p>0$ on $J$, by the multinomial theorem; with $p(x)=c\langle x\rangle^{-d-1}$ this gives $\Psi(\mu)\le\sum_x\mu(x)(C+(d+1)\log\langle x\rangle)$.

For (ii) let $n=|\mu|$, $n_1=|\mu_1|$, $p=n_1/n\in[\frac14,\frac34]$. The left side is the logarithm of
$$\frac{\binom n{n_1}p^{n_1}(1-p)^{n-n_1}}{\prod_x\binom{\mu(x)}{\mu_1(x)}p^{\mu_1(x)}(1-p)^{\mu(x)-\mu_1(x)}} .$$
The numerator is at least $1/(n+1)$, since $n_1=np$ is the most probable value of the binomial distribution with parameters $n,p$. A binomial probability with parameters $m\ge1$, $p$ is at most $\max(p,1-p)\le\frac34$ (condition on the first $m-1$ trials) and at most $C m^{-1/2}$ (its characteristic function has modulus $\le e^{-cmt^2}$ on $[-\pi,\pi]$). As $\log\max(\frac43,m^{1/2}/C)\ge c(1+\log m)$ for all $m\ge1$, (ii) follows.

*Step 3.* Let $\omega$ be such that (A.2) holds, and let $\mathfrak h$ be a hierarchy. We consider only the sets in $\mathcal D^{\rm ev}=\bigcup_{\nu\text{ even}}\mathcal D_\nu$; odd $\nu$ are treated in the same way. Two such sets are nested or disjoint (see 4.4; this uses only (T2)). For $\alpha\in\mathcal D_\nu$, $\nu$ even, let $\alpha_1,\alpha_2,\dots$ be the maximal elements among the sets of $\mathcal D^{\rm ev}$ properly contained in $\alpha$. They belong to scales $\le\nu-2$, so $|\alpha_i|<2^{\nu-1}\le\frac12|\alpha|$. If $|\alpha|\ge2$, then $\alpha$ is the disjoint union of the $\alpha_i$ and of single nodes, that is, of parts of size $\le\frac12|\alpha|$, and these parts can be collected in two groups, each of size between $\frac14|\alpha|$ and $\frac34|\alpha|$. (If there is a part of size $\ge\frac14|\alpha|$ it is one of the groups; otherwise we add parts until the size $\frac14|\alpha|$ is reached.) Since $\Psi=0$ for a single node, (i), (ii) and (A.2) give
$$\lambda(\alpha)\le C\Bigl(\Psi(\mu_\alpha)-\sum_i\Psi(\mu_{\alpha_i})+\log(|\alpha|+1)\Bigr),$$
and this is trivially true also for $|\alpha|=1$. We sum over all $\alpha\in\mathcal D^{\rm ev}$. The terms $\Psi$ telescope: only the maximal elements $\alpha$ of $\mathcal D^{\rm ev}$ remain, and by (i) the sum is at most $C\Psi(\mu_V)$, which is estimated by (iii). Finally $\#\mathcal D_\nu\le2^{-\nu}\#V$, so $\sum_\alpha\log(|\alpha|+1)\le\sum_\nu(\nu+1)2^{-\nu}\#V\le C\,\#V$. $\square$

**Corollary A.2.** Theorem 1 holds for all $M\ge M_0:=2d+2+4C_9$.

*Proof.* We repeat Sections 5 and 6 with $\kappa=\frac1{20}$, with (A.1) instead of (4.1) in (G2), without (G3), and with $q:=M-d-\kappa-4C_9\ge d+1$, $\mathfrak w_T:=\prod_{v\ne o}\beta_\infty^{-1}e^{4C_9}\varepsilon^{1-\kappa}\langle x(v)\rangle^{-q}$. For the two hierarchies of a tree $T$ we have $\prod_\alpha e^{\lambda(\alpha)}\le\prod_{v\ne o}e^{2C_9}\langle x(v)\rangle^{2C_9}$. So (5.1) (with the middle term $g_T\prod_{v\neq o}\beta_\infty^{-1}e^{2C_9}\varepsilon^{1-\kappa}\langle x(v)\rangle^{-(M-d-\kappa-2C_9)}$), (5.2), (6.1) and Proposition 5.2 hold as before; in the proof of Proposition 5.2.1 the terms with $|T|\ge2$ are at most $Cb_j^{-1}\varepsilon^{2(1-\kappa)}\langle j\rangle^{-2(M-d-\kappa-2C_9)}=C\varepsilon^{2-\kappa}\langle j\rangle^{-(2M-d-\kappa-4C_9)}\le C\varepsilon\langle j\rangle^{-M}$, because $M\ge d+\kappa+4C_9$. In Lemma 6.2 part (a) applies to all $|T|\ge2$, as $q\ge d+1$, and part (b) is not needed. The rest of Section 6 is unchanged. $\square$
