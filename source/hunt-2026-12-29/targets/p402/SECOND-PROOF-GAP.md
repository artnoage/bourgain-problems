*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the statement ("the improvement of the essential spectral gap over the Patterson-Sullivan gap depends only on a lower bound for the dimension of the limit set") and the open literature. It is an independent second proof of Theorem 1 and of Corollary 1 of `papers/p402-uniform-fractal-uncertainty-kleinian-groups.pdf`, by a different route. The coordinating AI agent read it line by line and found no gap. No human has checked it. sha256 of the original file: 42bbe854cd7a18c4775aeceaad58480e562e20fae0bb4ac1c8c5a3fbc8a068e3; only the lines "Verdict" and "Checks" are reworded here.*

# P402: an essential spectral gap for convex cocompact hyperbolic 3-manifolds that depends only on the critical exponent

**Verdict.** The claim is true, for all torsion-free non-elementary convex cocompact groups, Zariski dense or not.

---

## 0. Results

"Group" means in this text: a torsion-free, non-elementary, convex cocompact discrete subgroup $\Gamma\subset PSL_2(\mathbb C)$ with critical exponent $\delta=\delta_\Gamma\in(0,2)$; $\Lambda=\Lambda_\Gamma\subset\widehat{\mathbb C}=S^2$ is its limit set, $M=\Gamma\backslash\mathbb H^3$. Resonances are the poles of the meromorphic continuation of $(-\Delta_M-s(2-s))^{-1}$.

**Theorem A.** For every $\delta_0\in(0,1)$ there is $\varepsilon=\varepsilon(\delta_0)>0$, depending only on $\delta_0$, such that for every group $\Gamma$ with $\delta_\Gamma\ge\delta_0$ the manifold $M$ has only finitely many resonances in $\{\operatorname{Re}s>\delta_\Gamma-\varepsilon\}$.

**Theorem B (fractal uncertainty principle).** For every $\delta_0\in(0,1)$ there is $\varepsilon_1=\varepsilon_1(\delta_0)>0$ such that for every group with $\delta_\Gamma\ge\delta_0$ the set $\Lambda_\Gamma\subset S^2$ satisfies the estimate of [DZ, Definition 1.1] with the exponent $1-\delta_\Gamma+\varepsilon_1$.

**Theorem C (decay of the correlations, on average).** Assume $\infty\notin\Lambda$ and let $\mu$ be the Patterson–Sullivan measure of $\Gamma$ on $\Lambda\subset\mathbb C$, i.e. the probability measure with (3.6). For every $\delta_0\in(0,1)$ there is $\varepsilon_0=\varepsilon_0(\delta_0)>0$ such that for every group with $\delta_\Gamma\ge\delta_0$ and all $c_1\in(0,1]$, $C_a\ge1$ there is $C=C(\Gamma,\delta_0,c_1,C_a)$ with
$$\int_\Lambda\Big|\int_\Lambda\Big|\frac{x+u-y}{x'+u-y}\Big|^{2i/h}a(x,y)\overline{a(x',y)}\,d\mu(y)\Big|^2d\mu(x')\le C\,h^{\varepsilon_0}\qquad(0<h<1,\ x\in\Lambda,\ u\in\mathbb C,\ |u|\le1)\tag{0.1}$$
for every Borel function $a$ on $\Lambda\times\Lambda$ with $|a|\le C_a$, $|a(x,y)-a(x,y')|\le C_a|y-y'|$ and $a(x,y)=0$ whenever $|x+u-y|<2c_1$.

**Corollary D.** There is an absolute constant $\varepsilon_{\rm D}>0$ such that for every group with $\delta_\Gamma\le1+\varepsilon_{\rm D}$ the manifold $M$ has only finitely many resonances in $\{\operatorname{Re}s>1-\varepsilon_{\rm D}\}$, i.e. a gap beyond the unitarity axis $\operatorname{Re}s=1$. Limit sets that contain round circles are included, for instance free products $\Gamma_1*\langle g\rangle$ of a cocompact Fuchsian group and a suitable cyclic group (Section 6). For limit sets with a round circle Zhongkai Tao (arXiv:2403.19550v2, Appendix A) calls the existence of such a gap an open problem.

C implies B (Section 6, as in [BD, §4]), B implies A by [DZ, Theorem 3], and D follows from A with $\delta_0=\frac12$ and [DZ, (1.2)].

**What is new in the proof.** In [BD] the gap comes from the decay of $\int e^{i\varphi/h}g\,d\mu$ for all $C^2$ phases $\varphi$ with $\nabla\varphi\ne0$. In $\mathbb C$ this decay is false for Fuchsian groups, and near them it is not uniform in $\delta$ (Li–Naud–Pan, arXiv:1902.01103, Remark 1.2(1)); so this route is closed. Three things replace it.

1. *A dichotomy without geometry.* In the scheme of [BD] one needs cancellation in $\sum e^{i\operatorname{Re}(\eta\zeta_1(b_1)\cdots\zeta_k(b_k))}$ with complex numbers $\zeta_j(b_j)$, derivatives of group elements. A letter $b$ is called *flat* (relative to its neighbours) if the direction $\arg\zeta(b)$ is shared, up to $\tau^{0.97}$, by a proportion $\ge\tau^\lambda$ of all letters. If a word has many non-flat letters, the sum-product theorem in $\mathbb C$ gives decay. If it has many flat letters, the sum is a superposition of few *real* multiplicative sums, and the sum-product theorem in $\mathbb R$ gives decay unless one *total direction* $S$ is orthogonal, $|\cos S|\le\tau^{0.9}$.
2. *The direction lemma* (Lemma 4.3): the total direction is orthogonal only with probability $\le\tau^{\varepsilon_5}$, $\varepsilon_5=\varepsilon_5(\delta_0)$, for **every** group. This is where circles enter; the proof is elementary (three points determine a circle, two circles through three common points coincide).
3. *A sum-product estimate in $\mathbb C$ under a weak hypothesis* (Proposition 2.1): no mass $>N^{-\lambda}$ near lines through $0$ at the single scale $N^{-\varepsilon_\ast}$, with $\varepsilon_\ast$ independent of $\lambda$. It follows from a theorem of W. He.

---

## 1. Quoted results

**(Q1)** [DZ] S. Dyatlov, J. Zahl, *Spectral gaps, additive energy, and a fractal uncertainty principle*, GAFA 26 (2016); read in arXiv:1504.06589v3. For $n=3$: $R(\lambda)=(-\Delta-1-\lambda^2)^{-1}$, so $s=1-i\lambda$, $\operatorname{Re}s=1+\operatorname{Im}\lambda$. For $\chi\in C_0^\infty(\{(y,y')\in S^2\times S^2:y\ne y'\})$ put
$$\mathcal B_\chi(h)v(y)=(2\pi h)^{-1}\int_{S^2}|y-y'|^{2i/h}\chi(y,y')v(y')\,dy'$$
($|y-y'|$ is the distance in $\mathbb R^3$). *Definition 1.1:* $\Lambda_\Gamma$ satisfies the fractal uncertainty principle with exponent $\beta>0$ if for each $\epsilon>0$ there is $\rho\in(0,1)$ such that for all $C_1,\chi$ one has $\|1_{\Lambda(C_1h^\rho)}\mathcal B_\chi(h)1_{\Lambda(C_1h^\rho)}\|_{L^2\to L^2}\le Ch^{\beta-\epsilon}$, $0<h<1$, with $C=C(C_1,\chi,\epsilon)$; here $\Lambda(\alpha)$ is the $\alpha$-neighbourhood of $\Lambda$ in $S^2$. *Theorem 3:* then, for each $\epsilon>0$, $R(\lambda)$ has only finitely many poles in $\{\operatorname{Im}\lambda>-\beta+\epsilon\}$ (and satisfies the bound (1.3) there). *(1.2):* for every convex cocompact quotient $R(\lambda)$ has only finitely many poles in $\{\operatorname{Im}\lambda\ge-\max(0,1-\delta)\}$.

**(Q2)** [BD] J. Bourgain, S. Dyatlov, *Fourier dimension and spectral gaps for hyperbolic surfaces*, GAFA 27 (2017); read in arXiv:1704.02909v2, Proposition 3.2 (a consequence of Bourgain, J. Anal. Math. 112 (2010), Lemma 8.43). *For $\kappa_1>0$ there are $k\in\mathbb N$, $\varepsilon_R>0$ depending only on $\kappa_1$ such that: let $C_0>0$, $\mu_1,\dots,\mu_k$ Borel measures on $[C_0^{-1},C_0]$ with $\mu_j(\mathbb R)\le C_0$, $|\eta|\ge1$, and suppose $\mu_j\times\mu_j(\{|x-y|\le\sigma\})\le C_0\sigma^{\kappa_1}$ for all $\sigma\in[C_0|\eta|^{-1},C_0^{-1}|\eta|^{-\varepsilon_R}]$ and all $j$. Then $|\int e^{2\pi i\eta x_1\cdots x_k}d\mu_1\cdots d\mu_k|\le C_1|\eta|^{-\varepsilon_R}$, $C_1=C_1(C_0,\kappa_1)$.* (One may assume $\varepsilon_R<1$: with a smaller $\varepsilon_R$ the hypothesis gets stronger and the conclusion weaker.)

**(Q3)** [He] W. He, *Discretized sum-product estimates in matrix algebras*, J. Anal. Math. 139 (2019); read in arXiv:1611.09639v2, Theorem 3, here for $n=2$. $\mathcal N_\rho(A)$ is the least number of closed balls of radius $\rho$ that cover $A$. *Given $\kappa>0$ and $\sigma<2$ there is $\epsilon>0$ such that for $t>0$ sufficiently small: let $A\subset\operatorname{End}(\mathbb R^2)$, $X\subset\mathbb R^2$ satisfy (i) $A\subset B(0,t^{-\epsilon})$; (ii) $\mathcal N_\rho(A)\ge t^\epsilon\rho^{-\kappa}$ for all $\rho\ge t$; (iii) for every line $W\subset\mathbb R^2$ through $0$ there are $a\in A$, $w\in W\cap B(0,1)$ with $d(aw,W)\ge t^\epsilon$; (iv) $X\subset B(0,t^{-\epsilon})$; (v) $\mathcal N_\rho(X)\ge t^\epsilon\rho^{-\kappa}$ for all $\rho\ge t$; (vi) $\mathcal N_t(X)\le t^{-\sigma-\epsilon}$. Then $\mathcal N_t(X+X)+\max_{a\in A}\mathcal N_t(X+aX)\ge t^{-\epsilon}\mathcal N_t(X)$.* (If it holds with $\epsilon$ then also with every smaller $\epsilon$.)

**(Q4)** Balog–Szemerédi–Gowers; read in T. Tao, *Product set estimates for non-commutative groups*, Combinatorica 28 (2008), arXiv:math/0601431v3, Theorem 5.2. *If $A,B$ are finite non-empty subsets of an abelian group with $\#\{(a,b,a',b')\in(A\times B)^2:a+b=a'+b'\}\ge|A|^{3/2}|B|^{3/2}/K$, there are $A_1\subset A$, $B_1\subset B$ with $|A_1|\ge|A|/(8\sqrt2K)$, $|B_1|\ge|B|/(8K)$, $|A_1+B_1|\le CK^8|A|^{1/2}|B|^{1/2}$.*

**(Q5)** Ruzsa's triangle inequality $|V||U-W|\le|U-V||V-W|$ and the Plünnecke–Ruzsa inequality "$|A+B|\le\alpha|A|\Rightarrow|kB-lB|\le\alpha^{k+l}|A|$ if $k+l>1$" for finite subsets of abelian groups; read in G. Petridis, Combinatorica 32 (2012), arXiv:1101.3507v3, (3) and Theorem 1.2.

**(Q6)** Patterson, Sullivan: for a convex cocompact group $\Gamma$ of isometries of $\mathbb H^3$ there is a probability measure $\mu_S$ on $\Lambda$ with $\int f\,d\mu_S=\int f(gz)|g'(z)|_S^\delta d\mu_S(z)$ for $g\in\Gamma$ and bounded Borel $f$, where $|g'(z)|_S=|g'(z)|\frac{1+|z|^2}{1+|gz|^2}$ is the derivative in the spherical metric; read in J. Li, F. Naud, W. Pan, Duke Math. J. 170 (2021), arXiv:1902.01103v1, §2.2. (That $\mu_S$ is Ahlfors–David regular is due to Sullivan; a short proof is included in Lemma 3.1.)

All analytic inputs (Q1)–(Q5) are refereed.

---

## 2. A sum-product estimate in $\mathbb C$ with a weak non-concentration hypothesis

**Proposition 2.1.** Let $\kappa\in(0,1)$. There is $\varepsilon_\ast=\varepsilon_\ast(\kappa)\in(0,1)$ such that for every $\lambda\in(0,1)$ there are $k\in\mathbb N$, $\varepsilon\in(0,1)$ and $N_0$, depending only on $\kappa,\lambda$, with the following property. Let $N\ge N_0$ and let $\nu_1,\dots,\nu_k$ be Borel measures on $\mathbb C$ of mass $\le1$ with

* (S0) $\operatorname{supp}\nu_j\subset\{N^{-\varepsilon}\le|z|\le N^\varepsilon\}$,
* (S1) $\nu_j(B(w,r))\le N^\varepsilon r^\kappa$ for all $w\in\mathbb C$, $N^{-1}\le r\le1$,
* (S2) $\nu_j(\{z:|\operatorname{Im}(e^{-i\alpha}z)|\le N^{-\varepsilon_\ast}\})\le N^{-\lambda}$ for all $\alpha\in\mathbb R$.

Then $\big|\int e^{i\operatorname{Re}(\xi z_1\cdots z_k)}d\nu_1(z_1)\cdots d\nu_k(z_k)\big|\le N^{-\varepsilon}$ for all $\xi\in\mathbb C$ with $N^{1-\varepsilon}\le|\xi|\le N^{1+\varepsilon}$.

The point is that $\varepsilon_\ast$ does not depend on $\lambda$. (In the known statements for the algebra $\mathbb C$, e.g. He–de Saxcé, arXiv:2204.11453, the main part of the measure gives mass $\le N^{\epsilon}r^{\kappa}$ to the $r$-neighbourhoods of *all* affine lines, for all $r\in[N^{-1},1]$, with $\epsilon=\epsilon(\kappa)$.)

**Constants of this section.** $\sigma:=2-\kappa/2$; $\varepsilon_H\in(0,\frac14)$ is the constant $\epsilon$ of (Q3) for $\kappa,\sigma$; $\varepsilon_\ast:=\varepsilon_H/2$; $\varepsilon_2:=c_2\min(\varepsilon_H,\lambda,\kappa)$ with an absolute constant $c_2\in(0,\frac1{100})$ fixed at the end of the proof of Lemma 2.2; $s:=\lceil2/\varepsilon_2\rceil$, $k:=s+2$. $C$ is an absolute constant that may change from line to line, $K:=N^{\varepsilon_2}$, and $\mathcal N:=\mathcal N_{1/N}$. "$N$ large" means $N\ge N_0(\kappa,\lambda)$; in particular $C(\log N)^2\le K^{1/2}$ and $2\le N^{2\varepsilon}$. ($c_2=1/2200$ would do.)

Let $\mathcal Q$ be the partition of $\mathbb C$ into half-open squares of side $1/N$. For a finite measure $\rho$ put $M(\rho)=\sum_{Q\in\mathcal Q}\rho(Q)^2$. $M^{1/2}$ is an $\ell^2$-norm, so it satisfies the triangle inequality (also for integrals of measures), and $M(\rho)^{1/2}\le\rho(\mathbb C)$.

**Lemma 2.2 (flattening).** Let $\nu,\rho$ be measures of mass $\le1$; let $\nu$ satisfy (S0) and (S1) with $\varepsilon_2$ in the place of $\varepsilon$, and (S2); let $\operatorname{supp}\rho\subset B(0,K)$, $\rho(B(w,r))\le Kr^\kappa$ for $N^{-1}\le r\le1$, and $M(\rho)\ge N^{-\sigma}$. Let $\rho'$ be the image of $\nu\otimes\nu\otimes\rho\otimes\rho$ under $(a,a',z,z')\mapsto az-a'z'$. If $N$ is large then $M(\rho')\le K^{-1}M(\rho)$.

*Proof.* Write $M=M(\rho)$ and suppose $M(\rho')>K^{-1}M$.

*(i) Level sets.* For $0\le i\le i_1:=\lceil12\log_2N\rceil$ let $\mathcal Q_i=\{Q:2^{-i-1}<\rho(Q)\le2^{-i}\}$, $\rho_i=\rho|_{\bigcup\mathcal Q_i}$, $\rho_\infty=\rho-\sum\rho_i$. At most $N^3$ squares meet $B(0,K)$, so $\rho_\infty(\mathbb C)\le N^{-9}$. For $a,a'\in\operatorname{supp}\nu$ let $T_{a,a'}(\theta,\theta')$ be the image of $\theta\otimes\theta'$ under $(z,z')\mapsto az-a'z'$. Then $\rho'=\iint T_{a,a'}(\rho,\rho)d\nu(a)d\nu(a')$, so
$$M(\rho')^{1/2}\le\sum_{i,i'\le i_1}\iint M(T_{a,a'}(\rho_i,\rho_{i'}))^{1/2}d\nu d\nu+2N^{-9}.$$
As $M(\rho')^{1/2}>K^{-1/2}M^{1/2}\ge K^{-1/2}N^{-1}$ and the number of pairs $(i,i')$ is $\le C(\log N)^2$, there is a pair $(i,i')$, fixed from now on, with
$$\iint M(T_{a,a'}(\rho_i,\rho_{i'}))^{1/2}d\nu(a)d\nu(a')\ge K^{-1}M^{1/2}.\tag{2.1}$$
Let $X,X'$ be the sets of centres of the squares in $\mathcal Q_i,\mathcal Q_{i'}$. Then
$$2^{-i}|X|\le2,\quad2^{-2i}|X|\le4M,\quad2^{-i'}|X'|\le2,\quad2^{-2i'}|X'|\le4M.\tag{2.2}$$

*(ii) Energies.* $M(T_{a,a'}(\rho_i,\rho_{i'}))$ is the $(\rho_i\otimes\rho_{i'})^{\otimes2}$-mass of $\{az_1-a'z_1'\text{ and }az_2-a'z_2'\text{ lie in the same square}\}$. Replacing points by centres of squares,
$$M(T_{a,a'}(\rho_i,\rho_{i'}))\le2^{-2i-2i'}\mathcal E(a,a'),\quad\mathcal E(a,a'):=\#\{(x_1,x_2,x_1',x_2')\in X^2\times X'^2:|a(x_1-x_2)-a'(x_1'-x_2')|\le6K/N\}.$$
Given three of the four points there are $\le CK^4$ choices for the fourth, so $\mathcal E\le CK^4|X|^2|X'|$ and $\mathcal E\le CK^4|X||X'|^2$. In particular $M(T_{a,a'}(\rho_i,\rho_{i'}))\le CK^4M$ by (2.2). Let $\mathcal G$ be the (Borel) set of $(a,a')$ with $M(T_{a,a'}(\rho_i,\rho_{i'}))\ge K^{-2}M/4$; (2.1) gives $(\nu\otimes\nu)(\mathcal G)\ge K^{-C}$. For $(a,a')\in\mathcal G$ we have $2^{-2i-2i'}\mathcal E(a,a')\ge K^{-2}M/4$. Insert the first upper bound for $\mathcal E$ and (2.2): $2^{-i}|X|\ge K^{-C}$ and $2^{-2i'}|X'|\ge K^{-C}M$; the second one gives $2^{-i'}|X'|\ge K^{-C}$, $2^{-2i}|X|\ge K^{-C}M$. Since $|X|=(2^{-i}|X|)^2/(2^{-2i}|X|)$, and the same for $X'$,
$$K^{-C}/M\le|X|,|X'|\le K^C/M.\tag{2.3}$$
Finally $\mathcal E(a,a')\ge2^{2i+2i'}K^{-2}M/4\ge K^{-2}M|X|^2|X'|^2/64$ (as $2^i\ge|X|/2$, $2^{i'}\ge|X'|/2$), hence by (2.3)
$$\mathcal E(a,a')\ge K^{-C}|X|^{3/2}|X'|^{3/2}\qquad((a,a')\in\mathcal G).\tag{2.4}$$

*(iii) Balog–Szemerédi–Gowers.* Let $(a,a')\in\mathcal G$, $L=(K/N)\mathbb Z^2$, and for $w\in\mathbb C$ let $[w]\in L$ be a nearest point (ties broken by a fixed rule), so $|w-[w]|\le K/N$. Put $U=\{[ax]:x\in X\}$, $U'=\{[a'x']:x'\in X'\}$. As $|a|,|a'|\ge K^{-1}$, the maps $x\mapsto[ax]$, $x'\mapsto[a'x']$ are at most $CK^4$-to-one. If a quadruple is counted in $\mathcal E(a,a')$ then $[ax_1]-[ax_2]-[a'x_1']+[a'x_2']$ is one of at most $C$ elements of $L$. So for some $v\in L$ there are $\ge K^{-C}\mathcal E(a,a')$ quadruples $(u_1,u_2,u_1',u_2')\in U^2\times U'^2$ with $(u_1-u_1')-(u_2-u_2')=v$. With $f(w)=\#\{(u,u')\in U\times U':u-u'=w\}$ this number is $\sum_wf(w+v)f(w)\le\sum_wf(w)^2$. So the energy of $U$ and $-U'$ is $\ge K^{-C}|U|^{3/2}|U'|^{3/2}$, and (Q4) gives $U_1\subset U$, $U_1'\subset U'$ with $|U_1|\ge K^{-C}|U|$, $|U_1'|\ge K^{-C}|U'|$, $|U_1-U_1'|\le K^C|U|^{1/2}|U'|^{1/2}$. Let $X_{a,a'}=\{x\in X:[ax]\in U_1\}$, $X'_{a,a'}=\{x'\in X':[a'x']\in U'_1\}$. Then
$$|X_{a,a'}|\ge K^{-C}|X|,\quad|X'_{a,a'}|\ge K^{-C}|X'|,\quad\mathcal N(aX_{a,a'}-a'X'_{a,a'})\le K^C/M.\tag{2.5}$$
We choose $U_1,U_1'$ as functions of the two maps $x\mapsto[ax]$, $x'\mapsto[a'x']$ only; so for fixed $a$ the sets $X_{a,a'},X'_{a,a'}$ are Borel functions of $a'$ with finitely many values.

*(iv) Removing $a'$.* Fix $a_0$ such that $\mathcal A=\{a':(a_0,a')\in\mathcal G\}$ has $\nu(\mathcal A)\ge K^{-C}$, and write $X_{a'},X'_{a'}$ for $X_{a_0,a'},X'_{a_0,a'}$. By Cauchy–Schwarz on $X\times X'$,
$$\int_{\mathcal A}\int_{\mathcal A}|X_{a'}\cap X_{a''}||X'_{a'}\cap X'_{a''}|\,d\nu(a')d\nu(a'')\ge\frac{\big(\int_{\mathcal A}|X_{a'}||X'_{a'}|d\nu(a')\big)^2}{|X||X'|}\ge K^{-C}|X||X'|.$$
So there are $a_1\in\mathcal A$ and $\mathcal A_1\subset\mathcal A$ with $\nu(\mathcal A_1)\ge K^{-C}$ and $|X_{a'}\cap X_{a_1}|\ge K^{-C}|X|$, $|X'_{a'}\cap X'_{a_1}|\ge K^{-C}|X'|$ for $a'\in\mathcal A_1$.

For finite $V,W\subset\mathbb C$ with $K^{-C}/M\le\mathcal N(V),\mathcal N(W)\le K^C/M$ write $V\sim W$ if $\mathcal N(V-W)\le K^C/M$. Rounding to $N^{-1}\mathbb Z^2$ and (Q5) show that $\sim$ is transitive (with a larger $C$); $V\sim W$ is inherited by subsets with $\mathcal N\ge K^{-C}/M$. All sets below are dilates, by factors of modulus in $[K^{-2},K^2]$, of subsets of $X$ or $X'$ with $\ge K^{-C}/M$ elements, so they are in the allowed range. Let $Y=X'_{a_1}$ and $a'\in\mathcal A_1$. By (2.5), $a_0X_{a_1}\sim a_1Y$ and $a_0X_{a'}\sim a'X'_{a'}$. Restrict the first relation to $a_0(X_{a'}\cap X_{a_1})$ and the second to $a_0(X_{a'}\cap X_{a_1})$ and $a'(X'_{a'}\cap Y)$; transitivity gives $a_1Y\sim a'(X'_{a'}\cap Y)$. Also $a_1Y\sim a_1Y$ (through $a_0X_{a_1}$), hence $a'Y\sim a'Y$, hence $a'Y\sim a'(X'_{a'}\cap Y)$. Together: $a_1Y\sim a'Y$. With $X_\ast:=a_1Y$ and $b=a'/a_1$ this reads $X_\ast\sim bX_\ast$; and $X_\ast\sim X_\ast$. By Plünnecke–Ruzsa (with $B=-A$) $\mathcal N(X_\ast+X_\ast)\le K^C/M$, so $bX_\ast\sim-bX_\ast$, and $X_\ast\sim bX_\ast\sim-bX_\ast$. Therefore
$$\mathcal N(X_\ast+X_\ast)+\max_{b\in A}\mathcal N(X_\ast+bX_\ast)\le K^{C}\mathcal N(X_\ast),\qquad A:=\{a'/a_1:a'\in\mathcal A_1\}.\tag{2.6}$$

*(v) Contradiction with (Q3)*, applied with $t=1/N$, $A\subset\mathbb C\subset\operatorname{End}(\mathbb R^2)$ acting by multiplication, and $X=X_\ast$. (i), (iv) hold as $|a'/a_1|\le K^2$, $X_\ast\subset B(0,CK^2)$. (ii): let $n_r$ balls of radius $r\ge1/N$ in $\operatorname{End}(\mathbb R^2)$ cover $A$. Then $n_r$ discs of radius $2r$ in $\mathbb C$ cover $A$ and $n_r$ discs of radius $2Kr$ cover $\mathcal A_1$, so $K^{-C}\le\nu(\mathcal A_1)\le n_rK(2Kr)^\kappa$ (if $2Kr\le1$; otherwise $r^{-\kappa}\le2K$ and there is nothing to prove). (iii): for $W=e^{i\vartheta}\mathbb R$ and a unit vector $w\in W$ one has $d(bw,W)=|\operatorname{Im}b|$. If $|\operatorname{Im}b|<N^{-\varepsilon_H}$ for all $b\in A$, then with $\alpha=\arg a_1$ every $a'\in\mathcal A_1$ satisfies $|\operatorname{Im}(e^{-i\alpha}a')|\le KN^{-\varepsilon_H}\le N^{-\varepsilon_\ast}$, so $\nu(\mathcal A_1)\le N^{-\lambda}$ by (S2); this contradicts $\nu(\mathcal A_1)\ge K^{-C}$ if $C\varepsilon_2<\lambda$. (v): $\rho(\bigcup_{x\in Y}Q_x)\ge|Y|2^{-i'-1}\ge K^{-C}$, where $Q_x$ is the square with centre $x$; if $n_r$ discs of radius $r\ge1/N$ cover $X_\ast=a_1Y$ then $n_r$ discs of radius $2Kr$ cover $\bigcup_{x\in Y}Q_x$, hence $n_r\ge K^{-C}r^{-\kappa}$ as in (ii). (vi): $\mathcal N(X_\ast)\le K^C/M\le K^CN^\sigma$. So all hypotheses hold if $C\varepsilon_2<\varepsilon_H$ and $C\varepsilon_2<\lambda$, and (Q3) contradicts (2.6) if $C\varepsilon_2<\varepsilon_H$ and $N$ is large. This fixes $c_2$. $\square$

*Proof of Proposition 2.1.* Let $\varepsilon:=\min\{\varepsilon_2/(4(k+1)),\ \kappa2^{-s-5}\}$.

*Step 1 (one measure).* Assume first $\nu_1=\dots=\nu_k=\nu$. Put $\rho_0=\nu$ and $\rho_{j+1}=\rho_j'$ in the notation of Lemma 2.2. By induction, for $j\le s$ and $N$ large: $\operatorname{supp}\rho_j\subset B(0,N^{(3j+1)\varepsilon})\subset B(0,K)$, and $\rho_j(B(w,r))\le N^{(2j+1)\varepsilon}r^\kappa\le Kr^\kappa$ for $N^{-1}\le r\le1$ (indeed $\rho_{j+1}(B(w,r))\le\sup_{w'}\rho_j(B(w',N^\varepsilon r))$, because $\{z:|az-a'z'-w|\le r\}$ is a disc of radius $r/|a|$; if $N^\varepsilon r>1$ use that the mass is $\le1$). Since $M(\rho_0)\le1$, Lemma 2.2 shows that there is $j_\ast\le s$ with $M(\rho_{j_\ast})<N^{-\sigma}$. Let $\theta=\rho_{j_\ast}$, $\hat\theta(\zeta)=\int e^{i\operatorname{Re}(\zeta z)}d\theta(z)$.

*Step 2 (decay of one more convolution).* Claim: $I(\xi):=\int\hat\theta(a\xi)d\nu(a)$ satisfies $|I(\xi)|\le N^{-\kappa/8}$ for $N^{1-\varepsilon_2}\le|\xi|\le N^{1+\varepsilon_2}$. Let $R=N^{1+2\varepsilon_2}$, so $|\xi z|\le R$ on $\operatorname{supp}\theta$. Let $\varphi$ be a fixed Schwartz function on $\mathbb C$ whose Fourier transform equals $1$ on the unit disc. The function $f(a)=\hat\theta(a\xi)$ satisfies $f=f*R^2\varphi(R\,\cdot)$, so $|f(a)|^2\le C\int|f(v)|^2R^2|\varphi(R(a-v))|dv$ and
$$|I(\xi)|^2\le\int|f|^2d\nu\le C\int|f(v)|^2W(v)dv,\qquad W(v)=R^2\int|\varphi(R(a-v))|d\nu(a).$$
By (S1) and $R\ge N$, $W(v)\le CR^2\sum_{l\ge0}2^{-20l}\nu(B(v,2^l/N))\le CKR^2N^{-\kappa}$, and $\int_{|v|\ge2K}W\le N^{-10}$. Hence, with $R_1=2K|\xi|\ge N$,
$$|I(\xi)|^2\le CKR^2N^{-\kappa}|\xi|^{-2}\int_{|\zeta|\le R_1}|\hat\theta(\zeta)|^2d\zeta+CN^{-10}.$$
Moreover $\int_{|\zeta|\le R_1}|\hat\theta|^2\le e\int|\hat\theta(\zeta)|^2e^{-|\zeta|^2/R_1^2}d\zeta=e\pi R_1^2\iint e^{-R_1^2|z-z'|^2/4}d\theta d\theta\le CR_1^2M(\theta)$. So $|I(\xi)|^2\le CK^{7}N^{2-\kappa-\sigma}+CN^{-10}=CK^7N^{-\kappa/2}+CN^{-10}\le N^{-\kappa/4}$.

*Step 3 (positivity).* Let $\nu^{(i)}$ be the image of $\nu^{\otimes i}$ under multiplication. For $j\ge1$, $\hat\rho_j(\zeta)=|H_{j-1}(\zeta)|^2$ with $H_{j-1}(\zeta)=\int\hat\rho_{j-1}(a\zeta)d\nu(a)$. As $\nu^{(i)}$ has mass $\le1$, Cauchy–Schwarz gives
$$\int\hat\rho_j(b\xi)d\nu^{(i)}(b)\ge\Big|\int H_{j-1}(b\xi)d\nu^{(i)}(b)\Big|^2=\Big|\int\hat\rho_{j-1}(b\xi)d\nu^{(i+1)}(b)\Big|^2.$$
Iterating from $(i,j)=(1,j_\ast)$ to $(j_\ast+1,0)$ we get $|I(\xi)|\ge|\widehat{\nu^{(j_\ast+2)}}(\xi)|^{2^{j_\ast}}$ (for $j_\ast=0$ this is an identity). So $|\widehat{\nu^{(j_\ast+2)}}(\xi)|\le N^{-\kappa2^{-s-3}}$ for $N^{1-\varepsilon_2}\le|\xi|\le N^{1+\varepsilon_2}$. Finally $\widehat{\nu^{(k)}}(\xi)=\int\widehat{\nu^{(j_\ast+2)}}(b\xi)d\nu^{(k-j_\ast-2)}(b)$ with $N^{-k\varepsilon}\le|b|\le N^{k\varepsilon}$, and $(k+1)\varepsilon\le\varepsilon_2$; so $|\widehat{\nu^{(k)}}(\xi)|\le N^{-\kappa2^{-s-3}}$ for $N^{1-\varepsilon}\le|\xi|\le N^{1+\varepsilon}$.

*Step 4 (different measures), as in [BD, proof of Prop. 3.2].* $F(\nu_1,\dots,\nu_k)=\int e^{i\operatorname{Re}(\xi z_1\cdots z_k)}d\nu_1\cdots d\nu_k$ is symmetric and multilinear. For $t\in[0,1]^k$ the measure $\nu_t=k^{-1}\sum t_j\nu_j$ satisfies (S0)–(S2) with the same constants, so $|F(\nu_t,\dots,\nu_t)|\le N^{-\kappa2^{-s-3}}$. This is a polynomial in $t$ of degree $\le k$ whose coefficient at $t_1\cdots t_k$ is $k^{-k}k!F(\nu_1,\dots,\nu_k)$. Hence $|F(\nu_1,\dots,\nu_k)|\le C_kN^{-\kappa2^{-s-3}}\le N^{-\varepsilon}$ for large $N$. $\square$

---

## 3. The group, the Patterson–Sullivan measure and the transfer operator

**Convention.** From here on $\delta_0\in(0,1)$ and a group $\Gamma$ with $\delta=\delta_\Gamma\ge\delta_0$ are fixed. $C$ denotes constants $\ge1$, and $\tau_0>0$ a constant, which may change from line to line and which depend only on $\Gamma$ (with the normalisation below), on $\delta_0$, on an upper bound $n_{\max}$ for the length of the words that occur (later $n_{\max}=n_b$ is a function of $\delta_0$ only), in Sections 4.4 and 5 also on $c_1,C_a$, and in Section 6 on $\chi,C_1,\rho$. They never depend on $\tau,h,x,x',u$ or on the words. $\tau$ is always in $(0,\tau_0]$.

### 3.1 Normalisation

$\Lambda\ne\widehat{\mathbb C}$ (otherwise $M$ is compact and $\delta=2$). Conjugating by a rotation of $S^2$ we may assume $\infty\notin\Lambda$. All $g\in\Gamma\setminus\{1\}$ are loxodromic with fixed points in $\Lambda$, so $\Gamma$ acts freely and properly discontinuously on $\widehat{\mathbb C}\setminus\Lambda\ni\infty$; hence there is $R_0\ge1$ with $\Lambda\cup\{g(\infty):g\in\Gamma\setminus\{1\}\}\subset B(0,R_0)$. For $g\in\Gamma\setminus\{1\}$ put $q_g=g(\infty)$, $p_g=g^{-1}(\infty)$; there is a unique $c_g\in\mathbb C^\ast$ with
$$g(z)=q_g-\frac{c_g}{z-p_g},\qquad g'(z)=\frac{c_g}{(z-p_g)^2},\qquad g(z)-g(w)=\frac{c_g(z-w)}{(z-p_g)(w-p_g)}.\tag{3.1}$$
One checks
$$p_{g^{-1}}=q_g,\quad q_{g^{-1}}=p_g,\quad c_{g^{-1}}=c_g,\tag{3.2}$$
$$q_{gg'}=q_g-\frac{c_g}{q_{g'}-p_g},\quad p_{gg'}=p_{g'}-\frac{c_{g'}}{p_g-q_{g'}},\quad c_{gg'}=\frac{c_gc_{g'}}{(q_{g'}-p_g)^2}\qquad(g,g',gg'\ne1).\tag{3.3}$$
On $\mathbb H^3=\mathbb C\times(0,\infty)$ the element $g$ acts by
$$g(z,t)=\Big(q_g-\frac{c_g\overline{(z-p_g)}}{|z-p_g|^2+t^2},\ \frac{|c_g|t}{|z-p_g|^2+t^2}\Big).\tag{3.4}$$
Note $|c_g|=|q_g-g(\xi')||\xi'-p_g|\le4R_0^2$ for any $\xi'\in\Lambda$. Fix $o=(z_0,t_0)$ in the convex hull $\operatorname{hull}(\Lambda)\subset\mathbb H^3$. By (3.4) and $\cosh d((z,t),(z',t'))=1+\frac{|z-z'|^2+(t-t')^2}{2tt'}$: the height of $g(o)$ is in $[C^{-1}|c_g|,C|c_g|]$, its horizontal distance from $q_g$ is $\le C|c_g|$, and
$$C^{-1}e^{-d(o,go)}\le|c_g|\le Ce^{-d(o,go)}.\tag{3.5}$$
Since $\Gamma\backslash\operatorname{hull}(\Lambda)$ is compact, there is $D_1$ such that every point of $\operatorname{hull}(\Lambda)$ has distance $\le D_1$ from $\Gamma o$.

**The measure.** With $\mu_S$ from (Q6), $\mu:=\mathrm{const}\cdot(1+|z|^2)^\delta\mu_S$ is a probability measure on $\Lambda$ with
$$\mu(gE)=\int_E|g'|^\delta d\mu\qquad(g\in\Gamma,\ E\subset\Lambda\text{ Borel}),\tag{3.6}$$
by the formula for $|g'|_S$ in (Q6).

**Lemma 3.1.** There is $A_0\ge1$, depending only on $\Gamma$, such that with
$$S_\tau:=\{g\in\Gamma\setminus\{1\}:A_0^{-1}\tau\le|c_g|\le A_0\tau\}$$
the following holds for $0<\tau\le\tau_0$.

* (a) $\operatorname{dist}(q_g,\Lambda),\operatorname{dist}(p_g,\Lambda)\le A_0|c_g|$ for all $g\in\Gamma\setminus\{1\}$.
* (b) For every $\xi\in\Lambda$ there is $g\in S_\tau$ with $|\xi-q_g|\le A_0\tau$.
* (c) $\mu(B(w,r))\le Cr^\delta$ for $w\in\mathbb C$, $r>0$, and $\mu(B(\xi,r))\ge C^{-1}r^\delta$ for $\xi\in\Lambda$, $0<r\le1$.
* (d) For every $A\ge1$ there is $C_A$ (depending on $\Gamma,A$) with $\#\{g\in\Gamma\setminus\{1\}:A^{-1}\tau\le|c_g|\le A\tau,\ |q_g-w|\le r\}\le C_A(r/\tau)^\delta$ for $w\in\mathbb C$, $r\ge\tau$; the same holds with $p_g$ instead of $q_g$.
* (e) Every $b\in S_\tau$ can be written $b=b'b''$ with $b',b''\in S_{\sqrt\tau}$ and $|q_{b''}-p_{b'}|\ge A_0^{-1}$.

*Proof.* (a) Choose $\xi'\in\Lambda$ with $|\xi'-p_g|\ge\operatorname{diam}(\Lambda)/2$. Then $g(\xi')\in\Lambda$ and $|g(\xi')-q_g|=|c_g|/|\xi'-p_g|\le C|c_g|$. For $p_g$ use (3.2).

(b) Choose $\xi'\in\Lambda$ with $|\xi-\xi'|\ge\operatorname{diam}(\Lambda)/2$. The geodesic with end points $\xi,\xi'$ lies in $\operatorname{hull}(\Lambda)$ and contains, for small $\tau$, a point $(\zeta,\tau)$ with $|\zeta-\xi|\le\tau$. Take $g\in\Gamma$ with $d(go,(\zeta,\tau))\le D_1$. Then $go$ has height in $[e^{-D_1}\tau,e^{D_1}\tau]$ and horizontal distance $\le C\tau$ from $\zeta$; so $|c_g|\in[C^{-1}\tau,C\tau]$ and $|q_g-\xi|\le C\tau$, with $C$ independent of $A_0$.

(c) *Upper bound.* It suffices to treat $w=\xi\in\Lambda$, $r\le\tau_0$. Take $g$ from (b) with $\tau=r$. If $v\in B(\xi,r)\cap\Lambda$ then $|v-q_g|\le Cr$, so $|g^{-1}v-p_g|=|c_g|/|v-q_g|\ge C^{-1}$ by (3.1), and $|g'|\le Cr$ on $g^{-1}(B(\xi,r)\cap\Lambda)$. So $\mu(B(\xi,r))\le(Cr)^\delta$ by (3.6). *Lower bound.* By the upper bound there is $r_1=r_1(\Gamma)>0$ with $\mu(B(w,r_1))\le\frac12$ for all $w$. Take $g$ from (b) with $\tau=\epsilon r$. For $z\in E:=\Lambda\setminus B(p_g,r_1)$ we have $|gz-\xi|\le|c_g|/r_1+A_0\tau\le r$ if $\epsilon$ is small, and $|g'(z)|\ge|c_g|/(4R_0^2)$. Hence $\mu(B(\xi,r))\ge\int_E|g'|^\delta d\mu\ge C^{-1}r^\delta$.

(d) For fixed $w'$, all $g$ with $A^{-1}\tau\le|c_g|\le A\tau$, $|q_g-w'|\le C\tau$ satisfy $d(go,(w',\tau))\le C_A$ by the remarks before (3.5); by discreteness their number is $\le C_A$. By (a), each disc $B(q_g,C_A\tau)$ contains a disc $B(\xi_g,\tau)$ with $\xi_g\in\Lambda$, of measure $\ge C^{-1}\tau^\delta$, and these discs overlap at most $C_A$ times. So $\#\cdot\tau^\delta\le C_A\mu(B(w,r+C_A\tau))\le C_Ar^\delta$. For $p_g$ use (3.2).

(e) The segment $[o,bo]$ lies in $\operatorname{hull}(\Lambda)$; let $m$ be its midpoint, $b'\in\Gamma$ with $d(b'o,m)\le D_1$, $b''=b'^{-1}b$. Then $d(o,b'o)$ and $d(o,b''o)=d(b'o,bo)$ are $\frac12d(o,bo)+O(D_1)$, so by (3.5) $|c_{b'}|,|c_{b''}|\in[C^{-1}|c_b|^{1/2},C|c_b|^{1/2}]$ with $C$ independent of $A_0$; this is in $[A_0^{-1}\sqrt\tau,A_0\sqrt\tau]$ if $A_0\ge C^2$. By (3.3) $|q_{b''}-p_{b'}|^2=|c_{b'}c_{b''}|/|c_b|\ge C^{-2}$. $\square$

We write $\#$ for the counting measure. By (d), since $\delta\ge\delta_0$,
$$\tau^\delta\#\{g\in S_\tau:|q_g-w|\le r\}\le Cr^{\delta_0},\quad\tau^\delta\#\{g\in S_\tau:|p_g-w|\le r\}\le Cr^{\delta_0}\quad(w\in\mathbb C,\ \tau\le r\le1),\qquad\#S_\tau\le C\tau^{-\delta}.\tag{3.7}$$

### 3.2 Transfer operator and words

For $g\in S_\tau$ fix a point $x_g\in\Lambda$ with $|x_g-q_g|\le C\tau$ (Lemma 3.1(a)). Let $\psi(w)=\min(1,\max(0,2-|w|))$ and, for $w\in\Lambda$, $\chi_g(w)=\psi(\frac{w-q_g}{A_0\tau})/\sum_{g'\in S_\tau}\psi(\frac{w-q_{g'}}{A_0\tau})$. By Lemma 3.1(b),(d) the denominator is in $[1,C]$; so $\sum_{g\in S_\tau}\chi_g=1$ on $\Lambda$ and $|\chi_g(w)-\chi_g(w')|\le C\tau^{-1}|w-w'|$. Put
$$w_g(z)=\chi_g(gz)|g'(z)|^\delta\quad(z\in\Lambda),\qquad c_0:=\frac1{8A_0^2}.$$
If $w_g(z)\ne0$ then $|gz-q_g|\le2A_0\tau$, so $|z-p_g|=|c_g|/|gz-q_g|\ge4c_0$. Together with (3.1) this gives
$$w_g(z)\ne0\Rightarrow|z-p_g|\ge4c_0;\qquad0\le w_g\le C\tau^\delta;\qquad|w_g(z)-w_g(z')|\le C\tau^\delta|z-z'|\quad(z,z'\in\Lambda).\tag{3.8}$$
By (3.6), for bounded Borel $f$ on $\Lambda$: $\int f\,d\mu=\sum_g\int\chi_gf\,d\mu=\sum_{g\in S_\tau}\int w_g(z)f(gz)d\mu(z)$. Iterating,
$$\int f\,d\mu=\sum_{\mathbf g\in S_\tau^l}\int W(\mathbf g;z)f(\mathbf gz)\,d\mu(z),\qquad W(\mathbf g;z)=\prod_{j=1}^lw_{g_j}(g_{j+1}\cdots g_lz),\tag{3.9}$$
where $\mathbf g=(g_1,\dots,g_l)$ and $\mathbf gz=g_1g_2\cdots g_lz$. A word $\mathbf g\in S_\tau^l$ is **admissible** if $|x_{g_{j+1}}-p_{g_j}|\ge2c_0$ for $1\le j<l$. We use the same letter for a word and for its product in $\Gamma$.

**Lemma 3.2.** Let $\mathbf g=(g_1,\dots,g_l)$ be admissible, $l\le n_{\max}$, with product $g$.

* (a) If $|z|\le R_0$, $|z-p_{g_l}|\ge c_0$, $z_{l+1}=z$, $z_j=g_jz_{j+1}$, then $|z_j-x_{g_j}|\le C\tau$ and $|z_{j+1}-p_{g_j}|\ge c_0$ for $1\le j\le l$.
* (b) $C^{-1}\tau^l\le|c_g|\le C\tau^l$, $|q_g-q_{g_1}|\le C\tau$, $|p_g-p_{g_l}|\le C\tau$. If $(\mathbf g,\mathbf g')$ is an admissible word, then $|q_{g'}-p_g|\ge c_0$.
* (c) At most $C$ admissible words of length $l$ have the same product. For $w\in\mathbb C$, $\tau^l\le r\le1$: $\tau^{l\delta}\#\{\mathbf g\text{ admissible of length }l:|q_g-w|\le r\}\le Cr^\delta$, and the same with $p_g$. There are $\le C\tau^{-l\delta}$ admissible words of length $l$.
* (d) Put $X_{\mathbf g}:=g_1\cdots g_{l-1}(x_{g_l})\in\Lambda$. Then $|X_{\mathbf g}-q_g|\le C\tau^l$, and $|g(v)-X_{\mathbf g}|\le C\tau^l$ if $|v|\le R_0$, $|v-p_{g_l}|\ge c_0$.
* (e) For $z\in\Lambda$ and arbitrary $\mathbf g\in S_\tau^l$, $W(\mathbf g;z)$ and $\prod_{j<l}w_{g_j}(x_{g_{j+1}})\cdot w_{g_l}(z)$ vanish unless $\mathbf g$ is admissible and $|z-p_{g_l}|\ge4c_0$, and they differ by at most $C\tau^{l\delta+1}$.

*Proof.* (a) If $|z_{j+1}-p_{g_j}|\ge c_0$ then $|z_j-q_{g_j}|\le C\tau$, so $|z_j-x_{g_j}|\le C\tau$ and $|z_j-p_{g_{j-1}}|\ge2c_0-C\tau\ge c_0$. Start with $j=l$.

(b) By induction with (3.3): write $g=g_1g'$, $g'=g_2\cdots g_l$; $q_{g'}$ is within $C\tau$ of $x_{g_2}$, so $c_0\le|q_{g'}-p_{g_1}|\le2R_0$ (in particular $g_1g'\ne1$, because $q_{g'}\ne p_{g_1}$). For $p_g$ write $g=g''g_l$; $p_{g''}$ is within $C\tau$ of $p_{g_{l-1}}$, so $|p_{g''}-q_{g_l}|\ge c_0$. The last claim is the same computation.

(c) If $g_1\cdots g_l=g$ then $|q_{g_1}-q_g|\le C\tau$, which leaves $\le C$ possibilities for $g_1\in S_\tau$ (Lemma 3.1(d) with $r=C\tau$); then $g_2\cdots g_l=g_1^{-1}g$ is known, and one continues. Combine this with (b) and Lemma 3.1(d) for the scale $\tau^l$.

(d) For $l=1$ clear. For $l\ge2$ let $e=g_1\cdots g_{l-1}$; apply (3.1) to $e$ and the points $x_{g_l}$, $q_{g_l}$, $g_l(v)$, which are within $C\tau$ of each other and at distance $\ge c_0/2$ from $p_e$; and $|c_e|\le C\tau^{l-1}$.

(e) If one of the two quantities is $\ne0$ then (3.8) and the argument in (a) show that $\mathbf g$ is admissible and $|z-p_{g_l}|\ge4c_0$. In this case (a) gives $|z_{j+1}-x_{g_{j+1}}|\le C\tau$ and (3.8) shows that corresponding factors differ by $\le C\tau^{\delta+1}$. $\square$

---

## 4. Contact elements: three geometric lemmas

### 4.1 Notation

For $w\in\mathbb C^\ast$ let $\langle w\rangle\in\mathbb R/\pi\mathbb Z$ be the class of $\arg w$, and $\|\theta\|=\operatorname{dist}(\theta,\pi\mathbb Z)\in[0,\frac\pi2]$ for $\theta\in\mathbb R/\pi\mathbb Z$. Note $\langle ww'\rangle=\langle w\rangle+\langle w'\rangle$, $\langle w\rangle=\langle-w\rangle$, $2\langle w\rangle=\langle w^2\rangle$. Since $|\operatorname{Im}w|/|w|=\sin\|\langle w\rangle\|$,
$$\tfrac2\pi\|\langle w\rangle\|\le\frac{|\operatorname{Im}w|}{|w|}\le\|\langle w\rangle\|;\qquad\|\langle w\rangle-\langle w'\rangle\|\le\pi\frac{|w-w'|}{|w|}\ \text{ if }|w-w'|\le\tfrac12|w|.\tag{4.1}$$
A map $M(w)=A-\frac{B}{w-P}$ with $T^{-1}\le|B|\le T$ is called *$T$-tame with pole $P$*. For such maps
$$M'(w)=\frac B{(w-P)^2},\qquad M(z)-M(w)=\frac{B(z-w)}{(z-P)(w-P)},\tag{4.2}$$
$$(M(z)-M(w))^2=M'(z)M'(w)(z-w)^2,\qquad\frac{M(z_1)-M(z_2)}{(M(z_1)-M(p))(M(z_2)-M(p))}=\frac1{M'(p)}\cdot\frac{z_1-z_2}{(z_1-p)(z_2-p)}.\tag{4.3}$$

*Geometric meaning (not used in the proofs).* $M^{-1}(\mathbb R\cup\infty)$ is a circle $Q$ through $P$; its tangent direction at $w\in Q$ is $\theta_Q(w)=-\langle M'(w)\rangle$. A *contact element* is a pair (point, direction). There is a circle tangent to $(p,\mathsf g)$ and to $(z,\mathsf h)$ iff $\mathsf g+\mathsf h=2\langle z-p\rangle$ (the angles between a chord and the two tangents at its end points are equal).

### 4.2 The contact lemma

**Lemma 4.1.** Let $\gamma\in(0,1]$, $D\ge1$. There are $c_\ast=c_\ast(\gamma)\ge1$ (one can take $c_\ast=15/\gamma$) and $C_\ast=C_\ast(\gamma,D)\ge1$ such that the following holds. Let $(I,\mathbb P)$, $(L,\mathbb Q)$ be measure spaces of mass $\le D$, let $i\mapsto(p_i,\mathsf g_i)$ and $l\mapsto(z_l,\mathsf h_l)$ be measurable maps into $B(0,D)\times\mathbb R/\pi\mathbb Z$, $0<e\le1$, and
$$\mathbb P(|p_i-w|\le r)\le Dr^\gamma,\quad\mathbb Q(|z_l-w|\le r)\le Dr^\gamma\qquad(w\in\mathbb C,\ e\le r\le1).\tag{4.4}$$
Let $\mathcal G\subset I\times L$ be measurable with $(\mathbb P\otimes\mathbb Q)(\mathcal G)\ge\rho$, $0<\rho\le1$, and
$$|z_l-p_i|\ge D^{-1},\qquad\|\mathsf g_i+\mathsf h_l-2\langle z_l-p_i\rangle\|\le e\qquad((i,l)\in\mathcal G).\tag{4.5}$$
Put $\Upsilon=C_\ast\rho^{-c_\ast}$ and assume $\Upsilon e\le1$. Then there are a $\Upsilon$-tame map $M$ with a pole $P\in B(0,D)$, $\beta\in\mathbb R/\pi\mathbb Z$, and measurable $I'\subset I$, $L'\subset L$ with

* (i) $(\mathbb P\otimes\mathbb Q)(\mathcal G\cap(I'\times L'))\ge\Upsilon^{-1}$, and every $i\in I'$ has a partner $l\in L'$, $(i,l)\in\mathcal G$;
* (ii) for $i\in I'$: $|p_i-P|\ge\Upsilon^{-1}$, $|\operatorname{Im}M(p_i)|\le\Upsilon e$, $\|\mathsf g_i+\langle M'(p_i)\rangle-\beta\|\le\Upsilon e$;
* (iii) for $l\in L'$: $|z_l-P|\ge\Upsilon^{-1}$, $|\operatorname{Im}M(z_l)|\le\Upsilon e$, $\|\mathsf h_l+\langle M'(z_l)\rangle+\beta\|\le\Upsilon e$.

In words: if many pairs of contact elements have a common tangent circle, then many of the points lie on one circle $Q$, and the contact elements make a constant angle $\beta$ (resp. $-\beta$) with $Q$.

*Proof.* In this proof $c,C$ depend on $\gamma,D$ only; every quantity below that is called $r_1,r_2,r_3,\rho_1$ is $\ge c\rho^{3/\gamma}$; so it exceeds $e$ if $C_\ast,c_\ast$ are large. Let $\mathcal G_l=\{i:(i,l)\in\mathcal G\}$, $\mathcal G^i=\{l:(i,l)\in\mathcal G\}$. By Hölder $\int\mathbb P(\mathcal G_l)^3d\mathbb Q(l)\ge\rho^3D^{-2}$, i.e.
$$\iint_{I^2}\Big(\int_{L(i_1,i_2)}\mathbb P(\mathcal G_l)d\mathbb Q(l)\Big)d\mathbb P(i_1)d\mathbb P(i_2)\ge\rho^3D^{-2},\qquad L(i_1,i_2)=\{l:i_1,i_2\in\mathcal G_l\}.$$
Pairs with $|p_{i_1}-p_{i_2}|<r_1$ contribute $\le D^4r_1^\gamma=\frac12\rho^3D^{-2}$ if $r_1^\gamma=\frac12\rho^3D^{-6}$. So there are $i_1,i_2$ with $|p_{i_1}-p_{i_2}|\ge r_1$ and $\int_{L(i_1,i_2)}\mathbb P(\mathcal G_l)d\mathbb Q(l)\ge\frac12\rho^3D^{-4}$. Write $p_1,p_2,\mathsf g_1,\mathsf g_2$ for $p_{i_1},p_{i_2},\mathsf g_{i_1},\mathsf g_{i_2}$.

*The circle.* For $l\in L(i_1,i_2)$ subtract the two relations (4.5): $\|2\langle\frac{z_l-p_1}{z_l-p_2}\rangle-(\mathsf g_1-\mathsf g_2)\|\le2e$. Hence $\|\langle\frac{z_l-p_1}{z_l-p_2}\rangle-\vartheta\|\le e$ for one of the two $\vartheta\in\mathbb R/\pi\mathbb Z$ with $2\vartheta=\mathsf g_1-\mathsf g_2$. For one of these two choices, fixed from now on, the set $L'$ of the $l\in L(i_1,i_2)$ for which this holds satisfies $\int_{L'}\mathbb P(\mathcal G_l)d\mathbb Q(l)\ge\rho_1:=\frac14\rho^3D^{-4}$. Put
$$M(w)=e^{-i\vartheta}\frac{w-p_1}{w-p_2}=e^{-i\vartheta}-\frac{e^{-i\vartheta}(p_1-p_2)}{w-p_2},\qquad P=p_2,\qquad|B|=|p_1-p_2|\in[r_1,2D].$$
($e^{-i\vartheta}$ is defined up to sign, which is irrelevant.)

*Proof of (iii).* Let $l\in L'$. $|z_l-P|\ge D^{-1}$, $|M(z_l)|\le2D^2$ and $\|\langle M(z_l)\rangle\|\le e$, so $|\operatorname{Im}M(z_l)|\le2D^2e$. Further $\langle M'(z_l)\rangle=-\vartheta+\langle p_1-p_2\rangle-2\langle z_l-p_2\rangle$ by (4.2) and $\mathsf h_l=2\langle z_l-p_2\rangle-\mathsf g_2+O(e)$ by (4.5), so $\mathsf h_l+\langle M'(z_l)\rangle=-\beta+O(e)$ with $\beta:=\mathsf g_2+\vartheta-\langle p_1-p_2\rangle$.

*The set $I'$.* Let $r_2^\gamma=\rho_1/(4D^2)$ and $I'=\{i:|p_i-P|\ge r_2,\ \mathbb Q(\mathcal G^i\cap L')\ge\rho_1/(4D)\}$. Since $\int\mathbb Q(\mathcal G^i\cap L')d\mathbb P(i)=\int_{L'}\mathbb P(\mathcal G_l)d\mathbb Q(l)\ge\rho_1$, we get $(\mathbb P\otimes\mathbb Q)(\mathcal G\cap(I'\times L'))\ge\rho_1-\frac14\rho_1-D^2r_2^\gamma=\frac12\rho_1$. This is (i).

*Proof of (ii).* Let $i\in I'$ and $r_3^\gamma=\rho_1/(16D^2)$. As $2Dr_3^\gamma<\rho_1/(4D)$ there are $l_1,l_2,l_3\in\mathcal G^i\cap L'$ with $|z_{l_a}-z_{l_b}|\ge r_3$ for $a\ne b$. Put $\mathsf p=M(p_i)=s+it$, $\mathsf z_a=M(z_{l_a})=x_a+iy_a$, $|y_a|\le Ce$, $\mathsf g'=\mathsf g_i+\langle M'(p_i)\rangle$. By (4.3), (4.5), (iii)
$$2\langle\mathsf z_a-\mathsf p\rangle=\langle M'(z_{l_a})\rangle+\langle M'(p_i)\rangle+2\langle z_{l_a}-p_i\rangle=\mathsf g'-\beta+O(e)\qquad(a=1,2,3).$$
So each $\langle\mathsf z_a-\mathsf p\rangle$ is within $O(e)$ of one of two values that differ by $\frac\pi2$; two of the three, say $a=1,2$, belong to the same value, and $\|\langle(\mathsf z_1-\mathsf p)\overline{(\mathsf z_2-\mathsf p)}\rangle\|\le Ce$. By (4.1), and since $|\mathsf z_a|,|\mathsf p|\le C/r_2$,
$$Cr_2^{-2}e\ge|\operatorname{Im}(\mathsf z_1-\mathsf p)\overline{(\mathsf z_2-\mathsf p)}|=|t(x_1-x_2)+y_1(x_2-s)-y_2(x_1-s)|.$$
By (4.2) $|\mathsf z_1-\mathsf z_2|\ge r_1r_3/(4D^2)$, so $|x_1-x_2|\ge r_1r_3/(8D^2)$ and $|t|\le Cr_1^{-1}r_2^{-2}r_3^{-1}e\le\Upsilon e$. By (4.2) also $|\mathsf z_1-\mathsf p|\ge r_1D^{-1}/(4D^2)$; since the imaginary part of $\mathsf z_1-\mathsf p$ is $\le Cr_1^{-1}r_2^{-2}r_3^{-1}e$, (4.1) gives $\|2\langle\mathsf z_1-\mathsf p\rangle\|\le Cr_1^{-2}r_2^{-2}r_3^{-1}e$ and $\|\mathsf g'-\beta\|\le\Upsilon e$. $\square$

### 4.3 The angle lemma

Geometrically: if many $b\in S_\tau$ have $b(\infty)$ close to a circle $Q_1$ and $b^{-1}(\infty)$ close to a circle $Q_2$, and if $b(Q_2)$ crosses $Q_1$ near $b(\infty)$ under one and the same angle $\beta$, then $\beta\approx0$.

**Lemma 4.2.** There are $c_3=c_3(\delta_0)\ge1$ and $C$ such that the following holds for $0<\tau\le\tau_0$, $0<\rho\le1$; put $\Upsilon=C\rho^{-c_3}$ and assume $\Upsilon\tau^{0.1}\le1$. Let $M_1,M_2$ be $\rho^{-1}$-tame with poles $P_1,P_2\in B(0,\rho^{-1})$, let $\beta\in\mathbb R/\pi\mathbb Z$ and $\mathcal B\subset S_\tau$, $\tau^\delta\#\mathcal B\ge\rho$, such that for all $b\in\mathcal B$
$$|q_b-P_1|\ge\rho,\quad|p_b-P_2|\ge\rho,\quad|\operatorname{Im}M_1(q_b)|\le\tau^{0.85},\quad|\operatorname{Im}M_2(p_b)|\le\tau^{0.85},\tag{4.6}$$
$$\|\langle c_b\rangle+\langle M_1'(q_b)\rangle+\langle M_2'(p_b)\rangle-\beta\|\le\tau^{0.85}.\tag{4.7}$$
Then $\|\beta\|\le\Upsilon\tau^{0.35}$.

*Proof.* In the proof $\Upsilon$ denotes numbers of the form $C\rho^{-c}$, $c=c(\delta_0)$, which may be enlarged a bounded number of times. For $b\in\mathcal B$ fix $b=b'b''$ as in Lemma 3.1(e). Let $I=L=S_{\sqrt\tau}$ with $\mathbb P=\mathbb Q=\tau^{\delta/2}\#$, $p_{b'}$ and $z_{b''}:=q_{b''}$ as points, and $\mathcal G=\{(b',b''):b\in\mathcal B\}$; $(\mathbb P\otimes\mathbb Q)(\mathcal G)=\tau^\delta\#\mathcal B\ge\rho$ because $b\mapsto(b',b'')$ is injective. By (3.7) for the scale $\sqrt\tau$, (4.4) holds with $\gamma=\delta_0$ for $\sqrt\tau\le r\le1$. By (3.3)
$$q_b=q_{b'}-\frac{c_{b'}}{q_{b''}-p_{b'}},\quad p_b=p_{b''}-\frac{c_{b''}}{p_{b'}-q_{b''}},\quad c_b=\frac{c_{b'}c_{b''}}{(q_{b''}-p_{b'})^2},\tag{4.8}$$
so $|q_b-q_{b'}|,|p_b-p_{b''}|\le C\sqrt\tau$. Define the directions
$$\mathsf g_{b'}=\langle c_{b'}\rangle+\langle M_1'(q_{b'})\rangle,\qquad\mathsf h_{b''}=\langle c_{b''}\rangle+\langle M_2'(p_{b''})\rangle-\beta$$
(and $0$ if $|q_{b'}-P_1|<\rho/2$, resp. $|p_{b''}-P_2|<\rho/2$, which does not happen for pairs in $\mathcal G$). By (4.2), (4.1), $\langle M_1'\rangle$ changes by $\le\Upsilon\sqrt\tau$ between $q_b$ and $q_{b'}$, and similarly for $M_2'$. So (4.7), (4.8) give (4.5) for $\mathcal G$ with $e=\Upsilon\sqrt\tau$. Lemma 4.1 yields $M,P,\beta_0,I',L'$ with
$$|\operatorname{Im}M(p_{b'})|,\ |\operatorname{Im}M(q_{b''})|\le\Upsilon\sqrt\tau,\quad\|\mathsf g_{b'}+\langle M'(p_{b'})\rangle-\beta_0\|\le\Upsilon\sqrt\tau,\quad\|\mathsf h_{b''}+\langle M'(q_{b''})\rangle+\beta_0\|\le\Upsilon\sqrt\tau\tag{4.9}$$
for $b'\in I'$, $b''\in L'$, and with $(\mathbb P\otimes\mathbb Q)(\mathcal G\cap(I'\times L'))\ge\Upsilon^{-1}$.

*Claim 1: $\|\beta_0\|\le\Upsilon\tau^{0.35}$.* Choose $b'\in I'$ with $\mathbb Q\{b''\in L':(b',b'')\in\mathcal G\}\ge\Upsilon^{-1}$ and in this set $b''_1,b''_2$ with $|q_{b''_1}-q_{b''_2}|\ge\Upsilon^{-1}$ (possible by (4.4)). Let $b_a=b'b''_a\in\mathcal B$, $q_a=q_{b_a}=b'(q_{b''_a})$. By (3.1)
$$q_1-q_2=c_{b'}\frac{q_{b''_1}-q_{b''_2}}{(q_{b''_1}-p_{b'})(q_{b''_2}-p_{b'})},\qquad|q_1-q_2|\ge\Upsilon^{-1}\sqrt\tau.\tag{4.10}$$
By (4.2) $M_1(q_1)-M_1(q_2)=M_1'(q_{b'})(q_1-q_2)(1+O(\Upsilon\sqrt\tau))$. The left side has imaginary part $\le2\tau^{0.85}$ by (4.6) and modulus $\ge\Upsilon^{-1}\sqrt\tau$. So by (4.1) $\|\langle M_1'(q_{b'})\rangle+\langle q_1-q_2\rangle\|\le\Upsilon\tau^{0.35}$, i.e. by (4.10) and the second identity in (4.3)
$$\Big\|\langle M_1'(q_{b'})\rangle+\langle c_{b'}\rangle+\langle M'(p_{b'})\rangle+\Big\langle\frac{\mathsf z_1-\mathsf z_2}{(\mathsf z_1-\mathsf p)(\mathsf z_2-\mathsf p)}\Big\rangle\Big\|\le\Upsilon\tau^{0.35},\qquad\mathsf z_a=M(q_{b''_a}),\ \mathsf p=M(p_{b'}).$$
The numbers $\mathsf z_1,\mathsf z_2,\mathsf p$ have imaginary parts $\le\Upsilon\sqrt\tau$ and mutual distances $\ge\Upsilon^{-1}$, so the last bracket is $O(\Upsilon\sqrt\tau)$. Hence $\|\mathsf g_{b'}+\langle M'(p_{b'})\rangle\|\le\Upsilon\tau^{0.35}$, and Claim 1 follows from (4.9).

*Claim 2: $\|\beta-\beta_0\|\le\Upsilon\tau^{0.35}$.* Choose $b''\in L'$ with $\mathbb P\{b'\in I':(b',b'')\in\mathcal G\}\ge\Upsilon^{-1}$ and $b'_1,b'_2$ in this set with $|p_{b'_1}-p_{b'_2}|\ge\Upsilon^{-1}$. With $p_a=p_{b'_ab''}=b''^{-1}(p_{b'_a})$ and (3.2), $p_1-p_2=c_{b''}\frac{p_{b'_1}-p_{b'_2}}{(p_{b'_1}-q_{b''})(p_{b'_2}-q_{b''})}$. The same computation with $M_2$ instead of $M_1$ gives $\|\langle M_2'(p_{b''})\rangle+\langle c_{b''}\rangle+\langle M'(q_{b''})\rangle\|\le\Upsilon\tau^{0.35}$, that is $\|\mathsf h_{b''}+\beta+\langle M'(q_{b''})\rangle\|\le\Upsilon\tau^{0.35}$. Compare with (4.9). $\square$

*Remark.* The proof uses that $q_b,p_b$ are known with a precision $\tau^{0.85}$ much better than $\sqrt\tau$: the points $q_1,q_2$ in Claim 1 have distance about $\sqrt\tau$. (With an iteration over the scales $\tau^{1/2},\tau^{1/4},\dots$ any precision $\tau^\theta$, $\theta>0$, would do; we do not need this.)

### 4.4 The direction lemma

Fix $n\in\mathbb N$, $n\le n_{\max}$, and $c_1\in(0,1]$. For $X,u\in\mathbb C$ with $|X|\le R_0+1$, $|u|\le1$ let $\mathcal D=\mathcal D(X,u)$ be the set of all $(x',\mathbf g,z,\tilde z)\in\Lambda\times S_\tau^n\times\Lambda\times\Lambda$ such that $\mathbf g$ is admissible, $|z-p_{g_n}|,|\tilde z-p_{g_n}|\ge c_0$, $z\ne\tilde z$ and, with $y=\mathbf gz$, $\tilde y=\mathbf g\tilde z$, $X'=x'+u$,
$$X\ne X',\quad|y-X|\ge c_1,\quad|y-X'|\ge c_1,\quad\Big\|\Big\langle\frac{(X-X')(y-\tilde y)}{(y-X)(y-X')}\Big\rangle-\frac\pi2\Big\|\le\tau^{0.87}.\tag{4.11}$$
(The last condition says that $y-\tilde y$ is orthogonal, up to $\tau^{0.87}$, to the circle through $X,X',y$.)

**Lemma 4.3.** There is $\varepsilon_5=\varepsilon_5(\delta_0,n)>0$, depending only on $\delta_0$ and $n$, such that for $0<\tau\le\tau_0$ and all $X,u$ as above
$$\big(\mu\otimes(\tau^\delta\#)^{\otimes n}\otimes\mu\otimes\mu\big)(\mathcal D)\le\tau^{\varepsilon_5}.$$

*Proof.* Suppose the measure is $>\rho:=\tau^{\varepsilon_5}$. In this proof $\Upsilon$ denotes quantities of the form $C\rho^{-c}$ with $c$ depending only on $\delta_0,n$; it may change from line to line, a number of times bounded in terms of $n$. If $\varepsilon_5=\varepsilon_5(\delta_0,n)$ is small enough and $\tau\le\tau_0$, then all these $\Upsilon$ are $\le\tau^{-0.01}$; we fix such an $\varepsilon_5$ and derive a contradiction.

For $1\le j\le n$ let $\mathcal Y_j$ be the set of all $Y_j=(g_j,\dots,g_n,z,\tilde z)$ with $(g_j,\dots,g_n)$ admissible, $|z-p_{g_n}|,|\tilde z-p_{g_n}|\ge c_0$, $z\ne\tilde z$; let $\mathbb Q_j=(\tau^\delta\#)^{\otimes(n-j+1)}\otimes\mu\otimes\mu$ on $\mathcal Y_j$ (mass $\le C$). Put $z_{n+1}=z$, $z_i=g_iz_{i+1}$ ($i\le n$), $\tilde z_i$ analogously, and
$$\Theta_j(Y_j)=\langle z_j-\tilde z_j\rangle\in\mathbb R/\pi\mathbb Z.$$
By Lemma 3.2(a), $z_i,\tilde z_i$ are within $C\tau$ of $x_{g_i}$ for $i\le n$; so by (3.7) the law of $z_j$ under $\mathbb Q_j$ gives mass $\le Cr^{\delta_0}$ to discs of radius $r\in[\tau,1]$. By (3.1)
$$\Theta_j=\langle c_{g_j}\rangle+\Theta_{j+1}-\langle(z_{j+1}-p_{g_j})(\tilde z_{j+1}-p_{g_j})\rangle=\langle c_{g_j}\rangle+\Theta_{j+1}-2\langle z_{j+1}-p_{g_j}\rangle+O(\tau)\qquad(j<n).\tag{4.12}$$

*Property $(\mathbf P_j)$ for $1\le j\le n$:* there are a $\Upsilon$-tame $M_j$ with pole $P_j\in B(0,C)$, $\beta_j\in\mathbb R/\pi\mathbb Z$ with $\|\beta_j-\frac\pi2\|\le\Upsilon\tau^{0.35}$, and a set $\mathcal Y_j^\ast\subset\mathcal Y_j$ with $\mathbb Q_j(\mathcal Y_j^\ast)\ge\Upsilon^{-1}$ such that for all $Y_j\in\mathcal Y_j^\ast$
$$|z_j-P_j|\ge\Upsilon^{-1},\quad|\operatorname{Im}M_j(z_j)|\le\Upsilon\tau^{0.87},\quad\|\Theta_j+\langle M_j'(z_j)\rangle-\beta_j\|\le\Upsilon\tau^{0.87}.$$
(In words: many $z_j$ lie close to one circle $M_j^{-1}(\mathbb R\cup\infty)$, and $z_j-\tilde z_j$ is orthogonal to it up to $\Upsilon\tau^{0.35}$.)

*Step 0: $(\mathbf P_1)$.* For $Y\in\mathcal Y_1$ let $\mathcal D^Y=\{x':(x',Y)\in\mathcal D\}$. By Cauchy–Schwarz $\iint\mathbb Q_1\{Y:x'_1,x'_2\in\mathcal D^Y\}d\mu(x'_1)d\mu(x_2')\ge\rho^2/C$. Pairs for which two of the points $X$, $X_1'=x_1'+u$, $X_2'=x_2'+u$ are closer than $\Upsilon^{-1}$ contribute less than half of this (Lemma 3.1(c)). So there are such points, with mutual distances $\ge\Upsilon^{-1}$, for which $\mathcal Y_1^\ast:=\{Y:x_1',x_2'\in\mathcal D^Y\}$ has $\mathbb Q_1(\mathcal Y_1^\ast)\ge\Upsilon^{-1}$. Let $Y\in\mathcal Y_1^\ast$, $y=z_1$. Subtracting the two conditions (4.11) we get $\|\langle M_1(y)\rangle\|\le2\tau^{0.87}$ for
$$M_1(w)=\frac{(X-X_1')(w-X_2')}{(w-X_1')(X-X_2')},\qquad\text{pole }P_1=X_1',\quad|y-P_1|\ge c_1.$$
$M_1$ is $\Upsilon$-tame and $|M_1(y)|\le\Upsilon$, so $|\operatorname{Im}M_1(y)|\le\Upsilon\tau^{0.87}$. A direct computation gives
$$M_1(y)-1=\frac{(y-X)(X_2'-X_1')}{(y-X_1')(X-X_2')},\qquad\frac{M_1'(y)}{M_1(y)-1}=\frac{X-X_1'}{(y-X)(y-X_1')}.\tag{4.13}$$
Since $|M_1(y)-1|\ge\Upsilon^{-1}$ we have $\|\langle M_1(y)-1\rangle\|\le\Upsilon\tau^{0.87}$, so (4.11) for $X_1'$ reads $\|\langle M_1'(y)\rangle+\Theta_1-\frac\pi2\|\le\Upsilon\tau^{0.87}$. This is $(\mathbf P_1)$ with $\beta_1=\frac\pi2$.

*Step $j\to j+1$ for $j<n$.* Assume $(\mathbf P_j)$. Write $Y_j=(g,Y')$ with $g=g_j$, $Y'\in\mathcal Y_{j+1}$. As $|z_j-q_g|\le C\tau$, on $\mathcal Y_j^\ast$ we may replace $\langle M_j'(z_j)\rangle$ by $\langle M_j'(q_g)\rangle$ with an error $\Upsilon\tau$. By (4.12), for $(g,Y')\in\mathcal Y_j^\ast$
$$\big\|\underbrace{[\langle c_g\rangle+\langle M_j'(q_g)\rangle]}_{=:\,\mathsf g_g}+\underbrace{[\Theta_{j+1}(Y')-\beta_j]}_{=:\,\mathsf h_{Y'}}-2\langle z_{j+1}-p_g\rangle\big\|\le\Upsilon\tau^{0.87},\qquad|z_{j+1}-p_g|\ge c_0.$$
(For the letters $g$ with $|q_g-P_j|<\Upsilon^{-1}/2$, which do not occur in $\mathcal Y_j^\ast$, define $\mathsf g_g$ arbitrarily.) Apply Lemma 4.1 with $I=S_\tau$, $\mathbb P=\tau^\delta\#$ and the contact elements $(p_g,\mathsf g_g)$; $L=\mathcal Y_{j+1}$, $\mathbb Q=\mathbb Q_{j+1}$ and the contact elements $(z_{j+1},\mathsf h_{Y'})$; $\gamma=\delta_0$, $\mathcal G=\mathcal Y_j^\ast$, $\Upsilon^{-1}$ in the place of $\rho$, and $e=\Upsilon\tau^{0.87}\ge\tau$. We get $M_{j+1}:=M$, $P_{j+1}:=P$, $\beta$, $I'\subset S_\tau$, $L'\subset\mathcal Y_{j+1}$.

The set $\mathcal B=I'$ satisfies the hypotheses of Lemma 4.2 with $M_j,M_{j+1}$ in the place of $M_1,M_2$, with the angle $\beta$ and with $\Upsilon^{-1}$ in the place of $\rho$: $\tau^\delta\#I'\ge\Upsilon^{-1}$ by Lemma 4.1(i); $|q_g-P_j|\ge\Upsilon^{-1}$ and $|\operatorname{Im}M_j(q_g)|\le\Upsilon\tau^{0.87}$, because $g$ has a partner $Y'$ with $(g,Y')\in\mathcal Y_j^\ast$ and $|z_j-q_g|\le C\tau$; the statements on $p_g$ and (4.7) are Lemma 4.1(ii); and $\Upsilon\tau^{0.87}\le\tau^{0.85}$. So $\|\beta\|\le\Upsilon\tau^{0.35}$.

By Lemma 4.1(iii), for $Y'\in L'$: $|z_{j+1}-P_{j+1}|\ge\Upsilon^{-1}$, $|\operatorname{Im}M_{j+1}(z_{j+1})|\le\Upsilon\tau^{0.87}$, $\|\Theta_{j+1}-\beta_j+\langle M_{j+1}'(z_{j+1})\rangle+\beta\|\le\Upsilon\tau^{0.87}$; and $\mathbb Q_{j+1}(L')\ge\Upsilon^{-1}$. This is $(\mathbf P_{j+1})$ with $\mathcal Y_{j+1}^\ast=L'$ and $\beta_{j+1}=\beta_j-\beta$.

*Last step.* Assume $(\mathbf P_n)$; $Y_n=(g,z,\tilde z)$, $z_n=gz$, and by (3.1) $\Theta_n=\langle c_g\rangle+\langle\frac{z-\tilde z}{(z-p_g)(\tilde z-p_g)}\rangle$. By Cauchy–Schwarz in $\tilde z$ (as in Step 0) there are $z,\tilde z_1,\tilde z_2\in\Lambda$ with mutual distances $\ge\Upsilon^{-1}$ such that $\mathcal B=\{g\in S_\tau:(g,z,\tilde z_1),(g,z,\tilde z_2)\in\mathcal Y_n^\ast\}$ has $\tau^\delta\#\mathcal B\ge\Upsilon^{-1}$. For $g\in\mathcal B$ subtract the two conditions on $\Theta_n$ (the point $z_n=gz$ is the same): with
$$M_{n+1}(w)=\frac{(z-\tilde z_1)(w-\tilde z_2)}{(w-\tilde z_1)(z-\tilde z_2)}$$
we get $\|\langle M_{n+1}(p_g)\rangle\|\le\Upsilon\tau^{0.87}$, hence $|\operatorname{Im}M_{n+1}(p_g)|\le\Upsilon\tau^{0.87}$, and by (4.13) (with $z,\tilde z_1,\tilde z_2,p_g$ for $X,X_1',X_2',y$) $\langle\frac{z-\tilde z_1}{(p_g-z)(p_g-\tilde z_1)}\rangle=\langle M_{n+1}'(p_g)\rangle+O(\Upsilon\tau^{0.87})$. So the condition on $\Theta_n$ becomes
$$\|\langle c_g\rangle+\langle M_n'(q_g)\rangle+\langle M_{n+1}'(p_g)\rangle-\beta_n\|\le\Upsilon\tau^{0.87}\le\tau^{0.85}\qquad(g\in\mathcal B),$$
and Lemma 4.2 (with $M_n,M_{n+1}$) gives $\|\beta_n\|\le\Upsilon\tau^{0.35}$. But $\|\beta_n-\frac\pi2\|\le\Upsilon\tau^{0.35}$. For small $\tau$ this is a contradiction. $\square$

---

## 5. Proof of Theorem C

### 5.1 Parameters

Let $\delta_0\in(0,1)$, $\kappa_1=\delta_0/4$, $\kappa=\delta_0/8$. The following numbers are chosen one after the other; **each depends only on the previous ones, hence only on $\delta_0$**.

* (P1) $k_R\in\mathbb N$, $\varepsilon_R\in(0,1)$: the constants of (Q2) for $\kappa_1$.
* (P2) $\lambda=\varepsilon_R/(100k_R)$.
* (P3) $\varepsilon_\ast=\varepsilon_\ast(\kappa)$ from Proposition 2.1; $n_2=\lceil1/\varepsilon_\ast\rceil$, $n_1=n_2+1$, $n_0=3n_1-1$ (so $n_0\ge5$, $n_0\ge n_2+2$).
* (P4) $\lambda'=\lambda/(2n_2+2)$; $k_C,\varepsilon_C$: the constants $k,\varepsilon$ of Proposition 2.1 for $(\kappa,\lambda')$.
* (P5) $m=k_R+n_0k_C+n_1$, $M_0=n_0+3m$, $n_a=M_0+n_0$, $n_b=n_a+n_2$; $n_{\max}=n_b$.
* (P6) $\varepsilon_5=\varepsilon_5(\delta_0,n_b)$ from Lemma 4.3.
* (P7) $\varepsilon_6=\min(\varepsilon_C/4,1/500)$, $\varepsilon_7=\min(\varepsilon_C,0.03\,\varepsilon_R)$.

Given $h$ let $\tau=h^{1/(n_b+0.95)}$, i.e. $h=\tau^{n_b+0.95}$, and
$$N:=h^{-1}\tau^{n_a}=\tau^{-(n_2+0.95)}.$$
The left side of (0.1) is $\le C_a^4$, so it suffices to prove (0.1) for $\tau\le\tau_0$.

### 5.2 Reduction to sums over words

Fix $x,u,a$; put $X=x+u$, and $X'=x'+u$ for $x'\in\Lambda$. Let
$$\varphi(y)=2\log|y-X|-2\log|y-X'|,\qquad\varphi'(y):=\frac2{y-X}-\frac2{y-X'}=\frac{2(X-X')}{(y-X)(y-X')},$$
so $\varphi(y)-\varphi(\tilde y)=\operatorname{Re}[\varphi'(y)(y-\tilde y)]+O(|y-\tilde y|^2)$ if the segment $[y,\tilde y]$ has distance $\ge c_1/2$ from $X$ and $X'$. The inner integral in (0.1) is $\mathcal K(x')=\int F\,d\mu$, $F(y)=e^{i\varphi(y)/h}a(x,y)\overline{a(x',y)}$.

*Flat and non-flat triples.* For an admissible $(c,b,d)\in S_\tau^3$ let
$$\zeta_{c,d}(b)=(cb)'(x_d)=\frac{c_{cb}}{(x_d-p_{cb})^2},\qquad|\zeta_{c,d}(b)|\in[C^{-1}\tau^2,C\tau^2]\ \text{ (Lemma 3.2)}.$$
Let $\mathcal J$ be a partition of $\mathbb R/2\pi\mathbb Z$ into $\lceil2\pi\tau^{-0.97}\rceil$ half-open arcs of equal length ($\le\tau^{0.97}$). An arc $J\in\mathcal J$ is *popular for $(c,d)$* if $\#\{b\in S_\tau:(c,b,d)\text{ admissible},\arg\zeta_{c,d}(b)\in J\}\ge\tau^{\lambda-\delta}$. Since $\#S_\tau\le C\tau^{-\delta}$,
$$\text{for each }(c,d)\text{ there are at most }C\tau^{-\lambda}\text{ popular arcs}.\tag{5.1}$$
The triple $(c,b,d)$ is **flat** if $\arg\zeta_{c,d}(b)$ lies in an arc that is popular for $(c,d)$, otherwise **non-flat**.

*Types.* The $j$-th block ($1\le j\le m$) of an admissible word of length $\ge M_0$ is $(c_j,b_j,d_j)=(g_{n_0+3j-2},g_{n_0+3j-1},g_{n_0+3j})$. The type $\omega\in\{\mathsf F,\mathsf N\}^m$ of the word records which blocks are flat ($\mathsf F$) or non-flat ($\mathsf N$); it depends on the first $M_0$ letters only. For each type we choose a length $n(\omega)\in\{n_a,n_b\}$ below. By (3.9) with $l=M_0$, and by (3.9) with $l=n(\omega)-M_0$ applied to the function $z\mapsto\sum_{\mathbf g\text{ of type }\omega}W(\mathbf g;z)F(\mathbf gz)$ (note $W(\mathbf g;\mathbf g'z)W(\mathbf g';z)=W(\mathbf g\mathbf g';z)$, and $W=0$ for non-admissible words),
$$\mathcal K=\sum_\omega\mathcal K_\omega,\qquad\mathcal K_\omega(x')=\sum_{\mathbf g\in S_\tau^{n(\omega)},\text{ type }\omega}\int W(\mathbf g;z)F(\mathbf gz)d\mu(z).$$
Let $n=n(\omega)$, $W_0(\mathbf g)=\prod_{j<n}w_{g_j}(x_{g_{j+1}})$. By Lemma 3.2(c),(e) and $|\mathbf gz-x_{g_1}|\le C\tau$ we may replace $W(\mathbf g;z)F(\mathbf gz)$ by $W_0(\mathbf g)w_{g_n}(z)e^{i\varphi(\mathbf gz)/h}a(x,x_{g_1})\overline{a(x',x_{g_1})}$ with a total error $\le C\tau$. The weights $\tau^\delta W_0(\mathbf g)$ have total mass $\le C$; the Cauchy–Schwarz inequality gives
$$|\mathcal K_\omega(x')|^2\le C\iint|E_\omega(x';z,\tilde z)|d\mu(z)d\mu(\tilde z)+C\tau^2,\tag{5.2}$$
$$E_\omega(x';z,\tilde z)=\sum_{\mathbf g\in S_\tau^n,\text{ type }\omega}w(\mathbf g)\,e^{i\Delta(\mathbf g)},\quad\Delta(\mathbf g)=\frac{\varphi(\mathbf gz)-\varphi(\mathbf g\tilde z)}h,\quad w(\mathbf g)=\tau^{-\delta}W_0(\mathbf g)|a(x,x_{g_1})a(x',x_{g_1})|^2w_{g_n}(z)w_{g_n}(\tilde z).\tag{5.3}$$
Here $0\le w(\mathbf g)\le C\tau^{n\delta}$, so $\sum_{\mathbf g}w(\mathbf g)\le C$. If $w(\mathbf g)\ne0$ then $\mathbf g$ is admissible, $|z-p_{g_n}|,|\tilde z-p_{g_n}|\ge4c_0$, and $y:=\mathbf gz$, $\tilde y:=\mathbf g\tilde z$ satisfy
$$|y-X|,|y-X'|\ge c_1,\quad C^{-1}\tau^n|z-\tilde z|\le|y-\tilde y|\le C\tau^n|z-\tilde z|,\quad C^{-1}|x-x'|\le|\varphi'(y)|\le C|x-x'|,\tag{5.4}$$
$$\Delta(\mathbf g)=h^{-1}\operatorname{Re}[\varphi'(y)(y-\tilde y)]+O(h^{-1}\tau^{2n}),\qquad\varphi'(y)=\varphi'(v)(1+O(|y-v|))\text{ if }|y-v|\le c_1/2.\tag{5.5}$$
By Lemma 3.1(c) the sets $\{|x-x'|<\tau^{\varepsilon_6}\}$ and $\{|z-\tilde z|<\tau^{\varepsilon_6}\}$ contribute at most $C\tau^{\varepsilon_6\delta_0}$ to $\int|\mathcal K_\omega|^2d\mu(x')$. So Theorem C follows, with $\varepsilon_0=\min(\varepsilon_8,\varepsilon_6\delta_0,1)/(n_b+1)$, from the following claim (there are $2^m$ types).

> **Claim.** There is $\varepsilon_8=\varepsilon_8(\delta_0)>0$ such that for every type $\omega$
> $$\iiint_{|x-x'|\ge\tau^{\varepsilon_6},\,|z-\tilde z|\ge\tau^{\varepsilon_6}}|E_\omega(x';z,\tilde z)|\,d\mu(x')d\mu(z)d\mu(\tilde z)\le C\tau^{\varepsilon_8}.\tag{5.6}$$

*Case (a):* $\omega$ has fewer than $k_R$ flat blocks; we take $n(\omega)=n_a$. *Case (b):* $\omega$ has at least $k_R$ flat blocks; we take $n(\omega)=n_b$.

### 5.3 The derivatives are not concentrated near points

This is the analogue of [BD, Lemma 2.16].

**Lemma 5.1.** Let $l_1,l_2,l_3\ge1$, $l_1+l_2+l_3\le n_{\max}$, and let $\mathbf a$ be an admissible word of length $l_1$. For words $\mathbf b,\mathbf d$ of lengths $l_2,l_3$ such that $(\mathbf a,\mathbf b,\mathbf d)$ is admissible put $\hat\zeta_{\mathbf a,\mathbf d}(\mathbf b)=\tau^{-(l_1+l_2)}(\mathbf{ab})'(X_{\mathbf d})$. Then $|\hat\zeta_{\mathbf a,\mathbf d}(\mathbf b)|\in[C^{-1},C]$, and
$$A_\sigma(\mathbf a,\mathbf d):=\tau^{2l_2\delta}\#\{(\mathbf b,\tilde{\mathbf b}):|\hat\zeta_{\mathbf a,\mathbf d}(\mathbf b)-\hat\zeta_{\mathbf a,\mathbf d}(\tilde{\mathbf b})|\le\sigma\}$$
(pairs for which $(\mathbf a,\mathbf b,\mathbf d)$ and $(\mathbf a,\tilde{\mathbf b},\mathbf d)$ are admissible) satisfies $\tau^{l_3\delta}\sum_{\mathbf d}A_\sigma(\mathbf a,\mathbf d)\le C\sigma^{\delta_0/2}$ for $\sigma_{\min}:=\tau^{2\min(l_2,l_3)}\le\sigma\le1$.

*Proof.* $(\mathbf{ab})'(X_{\mathbf d})=c_{\mathbf{ab}}/(X_{\mathbf d}-p_{\mathbf{ab}})^2$, and Lemma 3.2(b),(d) give the first claim. Let $p=p_{\mathbf{ab}}$, $\tilde p=p_{\mathbf a\tilde{\mathbf b}}$. By (3.3) and Lemma 3.2(b), $p_{\mathbf{ab}}=p_{\mathbf b}+O(\tau^{l_2})$; so by Lemma 3.2(c) for fixed $\tilde{\mathbf b}$ at most $C\tau^{-l_2\delta}\sigma^{\delta/2}$ words $\mathbf b$ satisfy $|p-\tilde p|\le\sigma^{1/2}$. These pairs contribute $\le C\sigma^{\delta/2}$. Let $|p-\tilde p|>\sigma^{1/2}$ and $|\hat\zeta_{\mathbf a,\mathbf d}(\mathbf b)-\hat\zeta_{\mathbf a,\mathbf d}(\tilde{\mathbf b})|\le\sigma$. Then $s^2=1+O(\sigma)$ for $s=\varkappa\frac{X_{\mathbf d}-\tilde p}{X_{\mathbf d}-p}=\varkappa\big(1+\frac{p-\tilde p}{X_{\mathbf d}-p}\big)$, $\varkappa^2=c_{\mathbf{ab}}/c_{\mathbf a\tilde{\mathbf b}}$, $|\varkappa|\in[C^{-1},C]$; so $s=\pm1+O(\sigma)$. If $\mathbf d,\mathbf d_1$ belong to the same sign, then $|p-\tilde p|\big|\frac1{X_{\mathbf d}-p}-\frac1{X_{\mathbf d_1}-p}\big|\le C\sigma$ and $|X_{\mathbf d}-X_{\mathbf d_1}|\le C\sigma/|p-\tilde p|\le C\sigma^{1/2}$. So all these $X_{\mathbf d}$ lie in two discs of radius $C\sigma^{1/2}$, and by Lemma 3.2(c),(d) there are at most $C\tau^{-l_3\delta}\sigma^{\delta/2}$ such $\mathbf d$. $\square$

Call $(\mathbf a,\mathbf d)$ **regular** if $A_\sigma(\mathbf a,\mathbf d)\le2\sigma^{\kappa_1}$ for all $\sigma\in[\sigma_{\min},\tau^{\varepsilon_7}]$. Chebyshev's inequality for dyadic $\sigma$ (recall $\kappa_1=\delta_0/4$) gives for every $\mathbf a$
$$\tau^{l_3\delta}\#\{\mathbf d:(\mathbf a,\mathbf d)\text{ not regular}\}\le C\tau^{\varepsilon_7\delta_0/4}.\tag{5.7}$$

### 5.4 Case (a): many non-flat blocks

Here $n=n_a$; write $k=k_C$. Among the first $m-n_1=k_R+n_0k_C$ blocks at least $n_0k_C+1$ are non-flat; so we can fix (depending on $\omega$ only) non-flat blocks $j_1<\dots<j_k\le m-n_1$ with $j_{i+1}-j_i\ge n_0$. We cut the word:
$$\mathbf g=\mathbf a_0\mathbf b_1\mathbf a_1\mathbf b_2\cdots\mathbf b_k\mathbf a_k,$$
where $\mathbf b_i$ consists of the $n_0=3n_1-1$ letters that begin with the *middle* letter of block $j_i$; so $\mathbf b_i$ ends with the last letter of block $j_i+n_1-1$. Then $|\mathbf a_0|\ge n_0$, $|\mathbf a_i|\ge3(n_0-n_1)+1\ge n_0$ for $1\le i<k$, $|\mathbf a_k|\ge n_a-M_0=n_0$ ($|\cdot|$ = length of a word).

*Product structure.* Fix $\mathbf A=(\mathbf a_0,\dots,\mathbf a_k)$ and $z,\tilde z$. The conditions "admissible, of type $\omega$" on $\mathbf g$ are: conditions on $\mathbf A$, and for each $i$ a condition $\mathbf b_i\in\mathcal B_i$, where $\mathcal B_i$ depends only on the last letter $c$ of $\mathbf a_{i-1}$ and the first letter of $\mathbf a_i$: admissibility; the triple $(c,b_{i,1},b_{i,2})$ (block $j_i$) is non-flat; the blocks $j_i+1,\dots,j_i+n_1-1$, formed by the letters $b_{i,3},\dots,b_{i,n_0}$, have the types prescribed by $\omega$. Likewise $w(\mathbf g)=w_{\mathbf A}\prod_iw_i(\mathbf b_i)$ with $0\le w_i\le C\tau^{n_0\delta}$, $0\le w_{\mathbf A}\le C\tau^{(n-kn_0)\delta}$.

*The phase.* Let $\mathbf e_i=\mathbf a_{i-1}\mathbf b_i$ for $1\le i\le k$, $\mathbf e_{k+1}=\mathbf a_k$, $y_i=\mathbf e_i\mathbf e_{i+1}\cdots\mathbf e_{k+1}z$ (so $y_1=y$), and $\tilde y_i$ the same with $\tilde z$. By Lemma 3.2(a),(d) $y_{i+1},\tilde y_{i+1}$ are within $C\tau^{n_0}$ of $X_{\mathbf a_i}$ for $1\le i\le k$, so by (3.1) $y_i-\tilde y_i=\mathbf e_i'(X_{\mathbf a_i})(y_{i+1}-\tilde y_{i+1})(1+O(\tau^{n_0}))$. Hence
$$y-\tilde y=\prod_{i=1}^k(\mathbf a_{i-1}\mathbf b_i)'(X_{\mathbf a_i})\cdot(\mathbf a_kz-\mathbf a_k\tilde z)\,(1+O(\tau^{n_0})),\qquad\varphi'(y)=\varphi'(X_{\mathbf a_0})(1+O(\tau^{n_0})).$$
With $\hat\zeta_i(\mathbf b_i):=\hat\zeta_{\mathbf a_{i-1},\mathbf a_i}(\mathbf b_i)$ and $\eta:=h^{-1}\tau^{\sum_{i\le k}(|\mathbf a_{i-1}|+n_0)}\varphi'(X_{\mathbf a_0})(\mathbf a_kz-\mathbf a_k\tilde z)$, which depends on $\mathbf A,z,\tilde z,x,x'$ but not on the $\mathbf b_i$, we get from (5.4), (5.5)
$$\Delta(\mathbf g)=\operatorname{Re}\big[\eta\,\hat\zeta_1(\mathbf b_1)\cdots\hat\zeta_k(\mathbf b_k)\big]+O(\tau),\qquad C^{-1}N|x-x'||z-\tilde z|\le|\eta|\le CN;\tag{5.8}$$
the error is $O(N\tau^{n_0}+h^{-1}\tau^{2n_a})=O(N\tau^{n_0}+N\tau^{n_a})=O(\tau)$ because $n_0\ge n_2+2$.

*Application of Proposition 2.1.* Let $\nu_i=C_2^{-1}\sum_{\mathbf b\in\mathcal B_i}w_i(\mathbf b)\delta_{\hat\zeta_i(\mathbf b)}$, with $C_2$ (a constant $C$) such that the mass is $\le1$. We verify (S0)–(S2) for $\kappa$, $\lambda'$, $\varepsilon=\varepsilon_C$, provided $(\mathbf a_{i-1},\mathbf a_i)$ is regular.

(S0) is clear, $|\hat\zeta_i|\in[C^{-1},C]$.

(S1) Here $l_2=n_0$, $l_3=|\mathbf a_i|\ge n_0$, so $\sigma_{\min}\le\tau^{2n_0}\le N^{-1}$. For $N^{-1}\le r\le\frac12\tau^{\varepsilon_7}$: $\nu_i(B(w,r))^2\le(\nu_i\otimes\nu_i)(|z_1-z_2|\le2r)\le CA_{2r}(\mathbf a_{i-1},\mathbf a_i)\le Cr^{\kappa_1}$, so $\nu_i(B(w,r))\le Cr^{\kappa_1/2}=Cr^\kappa\le N^{\varepsilon_C}r^\kappa$. For $\frac12\tau^{\varepsilon_7}\le r\le1$: $N^{\varepsilon_C}r^\kappa\ge\tau^{-\varepsilon_C}(\tau^{\varepsilon_7}/2)^\kappa\ge1$.

(S2) Write $\mathbf a_{i-1}=\mathbf a^-c$, $\mathbf b_i=(b,d,\mathbf b^+)$ with letters $c,b,d$, and $v=(d\mathbf b^+)(X_{\mathbf a_i})$, which is within $C\tau$ of $x_d$; $cbv$ is within $C\tau$ of $x_c$. By the chain rule
$$(\mathbf a_{i-1}\mathbf b_i)'(X_{\mathbf a_i})=(\mathbf a^-)'(cbv)\,(cb)'(v)\,(d\mathbf b^+)'(X_{\mathbf a_i})=(\mathbf a^-)'(x_c)\,\zeta_{c,d}(b)\,(d\mathbf b^+)'(X_{\mathbf a_i})\,(1+O(\tau)).\tag{5.9}$$
Suppose $|\operatorname{Im}(e^{-i\alpha}\hat\zeta_i(\mathbf b_i))|\le N^{-\varepsilon_\ast}$. Then $\arg\hat\zeta_i(\mathbf b_i)$ is within $CN^{-\varepsilon_\ast}\le C\tau$ of $\alpha$ or $\alpha+\pi$ (note $(n_2+0.95)\varepsilon_\ast\ge1$). So for fixed $(d,\mathbf b^+)$, by (5.9), $\arg\zeta_{c,d}(b)$ lies in two arcs of length $C\tau$, hence in at most four arcs $J\in\mathcal J$; none of them is popular for $(c,d)$, because $(c,b,d)$ is non-flat. So there are at most $4\tau^{\lambda-\delta}$ such letters $b$, and
$$\nu_i\{z:|\operatorname{Im}(e^{-i\alpha}z)|\le N^{-\varepsilon_\ast}\}\le C\tau^{n_0\delta}\cdot\tau^{-(n_0-1)\delta}\cdot4\tau^{\lambda-\delta}=C\tau^\lambda\le\tau^{\lambda/2}\le N^{-\lambda'}.$$

If $|x-x'|,|z-\tilde z|\ge\tau^{\varepsilon_6}$, then $N^{1-\varepsilon_C}\le|\eta|\le N^{1+\varepsilon_C}$ by (5.8) and $2\varepsilon_6<\varepsilon_C$. So Proposition 2.1 bounds the sum over $(\mathbf b_1,\dots,\mathbf b_k)$ by $C(N^{-\varepsilon_C}+\tau)$ whenever all pairs $(\mathbf a_{i-1},\mathbf a_i)$ are regular. By (5.7) the other $\mathbf A$ contribute at most $C\tau^{\varepsilon_7\delta_0/4}$. Altogether
$$|E_\omega(x';z,\tilde z)|\le C(\tau^{\varepsilon_C}+\tau+\tau^{\varepsilon_7\delta_0/4})\qquad\text{in case (a), if }|x-x'|,|z-\tilde z|\ge\tau^{\varepsilon_6}.\tag{5.10}$$

### 5.5 Case (b): many flat blocks

Here $n=n_b$; write $k=k_R$. Let $\mathcal I$ be the set of the first $k$ flat blocks of $\omega$, and let $\mathbf A$ be the collection of all letters of $\mathbf g$ except the middle letters $b_j$, $j\in\mathcal I$. For fixed $\mathbf A$ the conditions on $\mathbf g$ are conditions on $\mathbf A$ and, for each $j\in\mathcal I$: $(c_j,b_j,d_j)$ is admissible and flat. Also $w(\mathbf g)=w_{\mathbf A}\prod_{j\in\mathcal I}w_j(b_j)$, $w_j(b)=\tau^{-\delta}w_{c_j}(x_b)w_b(x_{d_j})\le C\tau^\delta$, $w_{\mathbf A}\le C\tau^{(n-k)\delta}$.

*The phase.* Cut $\mathbf g$ into syllables $e_1e_2\cdots e_r$: for $j\in\mathcal I$ the two letters $c_jb_j$ form one syllable, every other letter is a syllable. The last syllable is $g_n$. As before, with $y_i=e_i\cdots e_rz$: for $i<r$, $y_{i+1},\tilde y_{i+1}$ are within $C\tau$ of $x_f$, $f$ the first letter of $e_{i+1}$ (never a free letter $b_j$), so $y_i-\tilde y_i=e_i'(x_f)(y_{i+1}-\tilde y_{i+1})(1+O(\tau))$; for $e_i=c_jb_j$ we have $f=d_j$ and $e_i'(x_f)=\zeta_{c_j,d_j}(b_j)$; for the other $i<r$ the number $e_i'(x_f)$ depends on $\mathbf A$ only, and $y_r-\tilde y_r=g_nz-g_n\tilde z$ depends on $\mathbf A,z,\tilde z$. Since $\varphi'(y)=\varphi'(x_{g_1})(1+O(\tau))$, there is $\eta=\eta(\mathbf A,z,\tilde z,x,x')$ such that, with $\hat\zeta_j(b)=\tau^{-2}\zeta_{c_j,d_j}(b)$,
$$h^{-1}\varphi'(y)(y-\tilde y)=\eta\prod_{j\in\mathcal I}\hat\zeta_j(b_j)\,(1+O(\tau)),\qquad C^{-1}\tau^{-0.95}|x-x'||z-\tilde z|\le|\eta|\le C\tau^{-0.95},\tag{5.11}$$
$$\Delta(\mathbf g)=\operatorname{Re}\Big[\eta\prod_{j\in\mathcal I}\hat\zeta_j(b_j)\Big]+O(\tau^{0.05})\tag{5.12}$$
(note $h^{-1}\tau^{n_b}=\tau^{-0.95}$ and $h^{-1}\tau^{2n_b}\le\tau$).

*Classes.* Fix $\mathbf A$. For $j\in\mathcal I$ the flat letters for $(c_j,d_j)$ are divided into at most $C\tau^{-\lambda}$ classes according to the popular arc $J\ni\arg\zeta_{c_j,d_j}(b)$, see (5.1). Fix a class $J_j$ for every $j\in\mathcal I$ and let $\alpha_j$ be the midpoint of $J_j$. On these classes $\hat\zeta_j(b)=r_j(b)e^{i\alpha_j}(1+O(\tau^{0.97}))$, $r_j(b)=|\hat\zeta_j(b)|\in[C^{-1},C]$, so by (5.12)
$$\Delta(\mathbf g)=2\pi\eta'\prod_{j\in\mathcal I}r_j(b_j)+O(\tau^{0.02}),\qquad2\pi\eta'=|\eta|\cos S,\quad S:=\arg\eta+\sum_{j\in\mathcal I}\alpha_j.\tag{5.13}$$
($S$ is the total direction mentioned in Section 0.)

*(b1) Classes with $|\cos S|\ge\tau^{0.9}$.* Assume $|x-x'|,|z-\tilde z|\ge\tau^{\varepsilon_6}$ and that all $(c_j,d_j)$, $j\in\mathcal I$, are regular (Lemma 5.1 with $l_1=l_2=l_3=1$, $\sigma_{\min}=\tau^2$, $X_{d}=x_d$). Then $\tau^{-0.04}\le|\eta'|\le C\tau^{-0.95}$. Let $\mu_j$ be the image of the weights $w_j(b)$, $b$ in the class $J_j$, under $r_j$; a measure on $[C_0^{-1},C_0]$ of mass $\le C_0$. Here $C_0$ is a constant $C$ which is also larger than the constant in front of $\sigma^{\kappa_1}$ below (that constant does not depend on $C_0$, and a larger $C_0$ only shrinks the range of $\sigma$). For $b,\tilde b$ in the class $|\hat\zeta_j(b)-\hat\zeta_j(\tilde b)|\le|r_j(b)-r_j(\tilde b)|+C\tau^{0.97}$. If $C_0|\eta'|^{-1}\le\sigma\le C_0^{-1}|\eta'|^{-\varepsilon_R}$, then $\sigma\ge C^{-1}\tau^{0.95}$ and $2\sigma\le2\tau^{0.04\varepsilon_R}\le\tau^{\varepsilon_7}$; hence
$$\mu_j\times\mu_j(\{|r-\tilde r|\le\sigma\})\le CA_{2\sigma}(c_j,d_j)\le C\sigma^{\kappa_1}.$$
So (Q2) applies and bounds the sum of $\prod w_j(b_j)e^{2\pi i\eta'\prod r_j(b_j)}$ over the $b_j$ in the classes $J_j$ by $C|\eta'|^{-\varepsilon_R}\le C\tau^{0.04\varepsilon_R}$ (this bound does not refer to the mass of the classes). There are $\le C\tau^{-\lambda k_R}=C\tau^{-0.01\varepsilon_R}$ choices of $(J_j)_{j\in\mathcal I}$. Together with the error in (5.13) and with (5.7) for the non-regular $(c_j,d_j)$, all classes (b1) and all $\mathbf A$ contribute at most $C(\tau^{0.03\varepsilon_R}+\tau^{0.02}+\tau^{\varepsilon_7\delta_0/4})$ to $E_\omega$.

*(b2) Classes with $|\cos S|<\tau^{0.9}$.* We bound the sum by the sum of the weights $w(\mathbf g)\le C\tau^{n\delta}$. By (5.11), for every $\mathbf g$ in such a class
$$\langle\varphi'(y)(y-\tilde y)\rangle=\Big\langle\frac{(X-X')(y-\tilde y)}{(y-X)(y-X')}\Big\rangle=\langle\eta\rangle+\sum_{j\in\mathcal I}\langle e^{i\alpha_j}\rangle+O(\tau^{0.97}),$$
which is within $\tau^{0.87}$ of $\frac\pi2$. By (5.4), if $w(\mathbf g)\ne0$ (and $X\ne X'$, $z\ne\tilde z$), then $(x',\mathbf g,z,\tilde z)\in\mathcal D(X,u)$, the set of Lemma 4.3.

Altogether, in case (b), if $|x-x'|,|z-\tilde z|\ge\tau^{\varepsilon_6}$,
$$|E_\omega(x';z,\tilde z)|\le C(\tau^{0.03\varepsilon_R}+\tau^{0.02}+\tau^{\varepsilon_7\delta_0/4})+C\tau^{n_b\delta}\#\{\mathbf g\in S_\tau^{n_b}:(x',\mathbf g,z,\tilde z)\in\mathcal D(X,u)\}.\tag{5.14}$$
By Lemma 4.3 the integral of the last term over $x',z,\tilde z$ is $\le C\tau^{\varepsilon_5}$.

(5.10) and (5.14) prove the Claim with $\varepsilon_8=\min(0.02,\ \varepsilon_C,\ 0.03\varepsilon_R,\ \varepsilon_7\delta_0/4,\ \varepsilon_5)$, and Theorem C is proved. $\square$

---

## 6. Proof of Theorems B and A

**Theorem B.** Let $\Gamma$ be a group with $\delta=\delta_\Gamma\ge\delta_0$, $\infty\notin\Lambda$ (Section 3.1; the rotation of $S^2$ does not change the statement). Let $\varepsilon_1=\varepsilon_0(\delta_0)/4$.

*Transfer to $\mathbb C$.* Let $\Sigma:\mathbb C\to S^2$ be the inverse stereographic projection, $|\Sigma(w)-\Sigma(w')|^2=\frac{4|w-w'|^2}{(1+|w|^2)(1+|w'|^2)}$, with area element $\frac{4\,dw}{(1+|w|^2)^2}$. For $\chi\in C_0^\infty(\{y\ne y'\})$ the norm of $1_{\Lambda(C_1h^\rho)}\mathcal B_\chi(h)1_{\Lambda(C_1h^\rho)}$ is, for small $h$, at most the norm of $1_{\Lambda(H)}\mathcal B1_{\Lambda(H)}$, where $\Lambda(H):=\{w\in\mathbb C:\operatorname{dist}(w,\Lambda)\le H\}$, $H=C_3h^\rho$ (use the unitary map $v\mapsto\frac2{1+|w|^2}v(\Sigma(w))$ of $L^2(S^2)$ onto $L^2(\mathbb C)$; the factors $2^{2i/h}$ and $(1+|w|^2)^{-i/h}$, $(1+|w'|^2)^{-i/h}$ are unimodular and are removed by multiplication from the left and from the right), and
$$\mathcal Bf(w)=(2\pi h)^{-1}\int_{\mathbb C}|w-w'|^{2i/h}G(w,w')f(w')dw',$$
with $G(w,w')=\frac{4\chi(\Sigma(w),\Sigma(w'))}{(1+|w|^2)(1+|w'|^2)}$, which is smooth with bounded derivatives on $B(0,R_0+1)^2$ and vanishes for $|w-w'|<2c_1$, for some $c_1=c_1(\chi)\in(0,1]$ (as $|\Sigma(w)-\Sigma(w')|\le2|w-w'|$). So we have to show, for small $h$ (for the other $h<1$ the estimate is trivial),
$$\|1_{\Lambda(H)}\mathcal B1_{\Lambda(H)}\|_{L^2(\mathbb C)\to L^2(\mathbb C)}\le Ch^{\rho(2-\delta)-1+\varepsilon_1}=Ch^{(1-\delta+\varepsilon_1)-(1-\rho)(2-\delta)}.\tag{6.1}$$

*The operators $B_{t,s}$.* For $|t|,|s|\le2H\le\frac12$ let $B_{t,s}:L^2(\Lambda,\mu)\to L^2(\Lambda,\mu)$,
$$B_{t,s}g(\xi)=\int_\Lambda|\xi+t-\xi'-s|^{2i/h}G(\xi+t,\xi'+s)g(\xi')d\mu(\xi').$$
$B_{t,s}B_{t,s}^\ast$ has the kernel $\mathcal K(x,x')=\int|\frac{x+u-y}{x'+u-y}|^{2i/h}a(x,y)\overline{a(x',y)}d\mu(y)$ with $u=t-s$, $a(x,y)=G(x+t,y+s)$, and $a(x,y)=0$ if $|x+u-y|<2c_1$. By Schur's test, the Cauchy–Schwarz inequality and Theorem C,
$$\|B_{t,s}\|^2\le\sup_{x\in\Lambda}\int|\mathcal K(x,x')|d\mu(x')\le Ch^{\varepsilon_0/2},\qquad\|B_{t,s}\|\le Ch^{\varepsilon_1},$$
uniformly in $t,s$.

*From $\mu$ to Lebesgue measure* (as in [BD, Prop. 4.3]). Let $F(w)=H^{-\delta}\mu(B(w,2H))$. By Lemma 3.1(c), $C^{-1}\le F\le C$ on $\Lambda(H)$. Let $f\in L^2(\mathbb C)$ be supported in $\Lambda(H)$, $q=f/F$ on $\Lambda(H)$, $q=0$ elsewhere, $q_s(\xi)=q(\xi+s)$. As $f(w')=H^{-\delta}\int1_{|w'-\xi'|\le2H}q(w')d\mu(\xi')$,
$$(\mathcal Bf)(\xi+t)=(2\pi h)^{-1}H^{-\delta}\int_{|s|\le2H}(B_{t,s}q_s)(\xi)\,ds,\qquad\int_{\Lambda(H)}|\mathcal Bf|^2\le C\int F|\mathcal Bf|^2=CH^{-\delta}\int_{|t|\le2H}\|(\mathcal Bf)(\cdot+t)\|_{L^2(\mu)}^2dt,$$
$$\int_{|s|\le2H}\|q_s\|_{L^2(\mu)}^2ds=\int|q(w)|^2\mu(B(w,2H))dw=H^\delta\int F|q|^2\le CH^\delta\|f\|_2^2.$$
By Minkowski and Cauchy–Schwarz $\|(\mathcal Bf)(\cdot+t)\|_{L^2(\mu)}^2\le Ch^{-2}H^{-2\delta}h^{2\varepsilon_1}H^2\cdot H^\delta\|f\|_2^2$, hence $\int_{\Lambda(H)}|\mathcal Bf|^2\le CH^{4-2\delta}h^{-2+2\varepsilon_1}\|f\|_2^2$. This is (6.1). Since $(1-\rho)(2-\delta)\to0$ as $\rho\to1$, this is the estimate of [DZ, Definition 1.1] with exponent $1-\delta+\varepsilon_1$. $\square$

**Theorem A.** Let $\varepsilon=\varepsilon_1/2$. If $\delta<1+\varepsilon_1$, then $\beta:=1-\delta+\varepsilon_1>0$ and [DZ, Theorem 3] shows that $R(\lambda)$ has only finitely many poles in $\{\operatorname{Im}\lambda>-\beta+\varepsilon\}$; since $\operatorname{Re}s=1+\operatorname{Im}\lambda$ this is $\{\operatorname{Re}s>\delta-\varepsilon\}$. If $\delta\ge1+\varepsilon_1$, then $\delta-\varepsilon>1$ and there are only finitely many resonances in $\{\operatorname{Re}s\ge1\}$ by [DZ, (1.2)]. $\square$

In the first case one also has the polynomial resolvent bound [DZ, (1.3)] in the strip.

**Corollary D.** Let $\varepsilon(\frac12)$ be the constant of Theorem A for $\delta_0=\frac12$ and $\varepsilon_{\rm D}=\min(\frac12,\varepsilon(\frac12)/2)$. If $\delta<1-\varepsilon_{\rm D}$, then $\{\operatorname{Re}s>1-\varepsilon_{\rm D}\}\subset\{\operatorname{Re}s\ge\delta\}$ contains only finitely many resonances by [DZ, (1.2)]. If $1-\varepsilon_{\rm D}\le\delta\le1+\varepsilon_{\rm D}$, then $\delta\ge\frac12$ and $\delta-\varepsilon(\frac12)\le1-\varepsilon_{\rm D}$, and Theorem A applies. $\square$

*Example.* Let $\Gamma_1$ be a torsion-free cocompact Fuchsian group whose limit set is a round circle in $\mathbb C$, let $p,q$ be points inside the circle that are not equivalent under $\Gamma_1$, and $g(z)=q-c/(z-p)$ with $|c|$ small; $g$ maps the exterior of $B(p,|c|^{1/2})$ onto the interior of $B(q,|c|^{1/2})$, and for small $|c|$ all $\Gamma_1$-translates of these two discs are disjoint. By Klein's combination theorem $\Gamma=\langle\Gamma_1,g\rangle=\Gamma_1*\langle g\rangle$ is discrete, torsion-free and convex cocompact, and $\Lambda_\Gamma$ contains the circle and further points. Comparing Poincaré series (sums over alternating words) one sees that $\delta_\Gamma\to1$ as $|c|\to0$, and that $\delta_\Gamma>1$, because the series of $\Gamma_1$ diverges at its exponent $1$. So Corollary D covers groups with $\delta_\Gamma>1$ whose limit set contains a round circle.

---

## 7. Which constant depends on what

* **Only on $\delta_0$:** $\kappa_1,\kappa$; $k_R,\varepsilon_R$ ((Q2)); $\lambda$; $\varepsilon_H,\varepsilon_\ast$ ((Q3)); $n_0,n_1,n_2$; $\lambda'$; $k_C,\varepsilon_C$ (Prop. 2.1); the word lengths $m,M_0,n_a,n_b$; the exponents $c_\ast$ in Lemma 4.1 (used with $\gamma=\delta_0$), $c_3$ in Lemma 4.2, $\varepsilon_5$ in Lemma 4.3; $\varepsilon_6,\varepsilon_7,\varepsilon_8,\varepsilon_0,\varepsilon_1,\varepsilon$. In Lemma 4.3 the exponent of $\Upsilon=C\rho^{-c}$ grows with each of the $n_b$ steps, but $n_b$ is already fixed by $\delta_0$.
* **On $\Gamma$ (and $c_1,C_a,\chi$):** $R_0,D_1,A_0,c_0$, the regularity constants of $\mu$, all constants $C$, and the threshold $\tau_0$, i.e. $h_0$ (these also depend on $\delta_0$, which is fixed first). They enter only as factors $C$ or as conditions "$\tau\le\tau_0$"; e.g. a loss $C^{n_b}$ is again a constant.
* The critical exponent $\delta$ itself appears in $\tau^\delta\#S_\tau\le C$; all gains are expressed by $\delta_0$ through $r^\delta\le r^{\delta_0}$, $r\le1$.
* No constant measures how much of $\mu$ is near circles. If for some $\Gamma$ a large part of $\mu$ is near circles at some scales, this only changes which types $\omega$ carry the mass.

## 8. Test on the critical examples

* **$\Lambda$ in a round circle $Q$ (Fuchsian groups).** Then $\arg(cb)'(x_d)=\theta_Q(cb\,x_d)-\theta_Q(x_d)$ mod $\pi$, and $cb\,x_d$ is within $C\tau$ of $x_c$; so for given $(c,d)$ the directions of all $\zeta_{c,d}(b)$ agree mod $\pi$ up to $C\tau$. Up to a small mass all triples are flat, and case (b) carries the sum. For $X,X',y,\tilde y\in Q$ (i.e. $u=0$) one has $\langle\varphi'(y)(y-\tilde y)\rangle=O(|y-\tilde y|)$: there is no bad set. For $\Lambda=Q$, $\delta=1$, Fourier decay of $\mu$ fails (take a phase that is constant on $Q$), but Theorem C holds. (For $u\ne0$ it can happen that $X'=x'+u$ is the mirror image of $X=x+u$ in $Q$; then $\varphi$ is constant on $Q$ and there is no decay for this one $x'$. So the average over $x'$ in (0.1) is needed even here.)
* **Two circles that meet at a right angle.** For $y,\tilde y\in i\mathbb R$ and $X'=-X\in\mathbb R$ the phase $\varphi$ is constant; so there can be pairs $(x,x')$ without decay from this part of $\mu$. Lemma 4.3 says that such $x'$ are rare for given $x$; this is why Theorem C is an average over $x'$ (which suffices for Schur's test). If a word changes from a circle to an orthogonal one, the total direction is only approximately orthogonal, up to an error whose distribution is not concentrated at $0$; the proof shows this in the form of Lemma 4.2, where a letter $b\in S_\tau$ would have to be close to both circles with precision $\tau^{0.85}\ll\tau^{1/2}$. (Heuristically, and in numerical experiments with up to $32$ generators that turn $\mathbb R$ by a right angle: the total direction of about half of the words is orthogonal up to one contraction factor, so the decay starts one generation later. This costs a factor in $C(\Gamma)$, not in the exponent.)
* **A Fuchsian subgroup $\Gamma_1\subset\Gamma$ with $\delta_{\Gamma_1}=\delta_\Gamma-\kappa_0$, $\kappa_0$ tiny.** Then a proportion $\approx\tau^{\kappa_0l}$ of the words of length $l$ stays in $\Gamma_1$, which is more than the gain one is after; typical words mix flat and non-flat blocks in all possible ways. The proof does not have to know which case occurs: types and classes are summed trivially ($2^m$ types, $C\tau^{-\lambda k_R}$ classes), and the gain $\tau^{0.04\varepsilon_R}$ in each class was fixed before $\lambda$.

I also checked the algebraic identities (3.3), (4.3), (4.13) numerically, and simulated the probability in Lemma 4.3 for Schottky groups generated by real Möbius maps and by maps that turn $\mathbb R$ by a right angle: $\mathbb P(|\cos S|<\epsilon)$ decays like a power of $\epsilon$ in all examples, while $\mathbb P(|\sin S|<\epsilon)$ need not. This is no part of the proof.

## 9. What this does and does not settle; credits; delicate steps

**Settled.** The claim, i.e. the exact analogue in $\mathbb H^3$ of [BD, Theorem 1], for all torsion-free non-elementary convex cocompact $\Gamma\subset PSL_2(\mathbb C)$: the gain over the line $\operatorname{Re}s=\delta_\Gamma$ depends only on a lower bound for $\delta_\Gamma$. In particular for all quasi-Fuchsian groups with $\delta_\Gamma$ close to $1$ the gap $\operatorname{Re}s>\delta_\Gamma-\varepsilon$ holds with one $\varepsilon$. Corollary D settles the question whether there is a gap beyond $\operatorname{Re}s=1$ when the limit set contains a round circle, but only for $\delta_\Gamma\le1+\varepsilon_{\rm D}$.

**Not settled.** (i) A uniform exponent of Fourier decay for $\mu$: it cannot exist without a further hypothesis (Fuchsian groups; Li–Naud–Pan point out that Zariski dense groups can approach them). (ii) A gap beyond the line $\operatorname{Re}s=1$ for $\delta_\Gamma>1+\varepsilon_{\rm D}$: there Theorem A says nothing new. (iii) Explicit or good values of $\varepsilon(\delta_0)$: the proof gives an extremely small, in principle computable number if the constants in (Q2), (Q3) are. (iv) Dimensions $\ge4$: the direction lemma would have to be replaced by a statement on spheres of all dimensions and on the non-commutative rotation parts; I did not try.

**Due to others.** The scheme (transfer operators, blocks $\mathbf a_j,\mathbf b_j$, linearisation, box dimension estimate, passage from $\mu$ to Lebesgue measure) is that of Bourgain and Dyatlov; the reduction of the gap to the uncertainty principle is Theorem 3 of Dyatlov and Zahl; the sum-product input is due to Bourgain (for $\mathbb R$; for $\mathbb C$ Bourgain–Gamburd) and in the form needed here to W. He; the derivation of exponential sum bounds from it follows Bourgain–Glibichuk–Konyagin, Bourgain, and He–de Saxcé. That the complex sum-product theorem should be used for $\mathbb H^3$ was suggested in [BD, §1.1] and carried out for Zariski dense Schottky groups, with constants depending on $\Gamma$, by Li, Naud and Pan (Duke Math. J. 170 (2021)).

**Related results that are not used.** (a) *One group at a time.* That some gain $\varepsilon(\Gamma)>0$ exists for each single group is known: for Zariski dense groups see Li–Naud–Pan (loc. cit., Schottky groups in $\mathbb H^3$), Backus–Leng–Tao (Anal. PDE 18 (2025), read in arXiv:2302.11708v3) and, for $\delta_\Gamma\le1$, Baker–Khalil–Sahlsten (arXiv:2407.16699v3); for all non-elementary convex cocompact groups, Zariski dense or not, and in all dimensions, it is Theorem 1.1 of Q. Peng and P. Wu, preprint of 29 December 2026 (doi:10.5281/zenodo.25736469, unrefereed; I saw it only after this proof was written, and read its introduction and Section 6). The gain there is bounded below by powers of the regularity constant of $\mu$ and of a constant that measures the spread of $\Lambda$ (their Theorem 1.3), so it is not uniform in the sense of Theorem A. Their Section 6 shows, with a theorem of Guillarmou and Naud, that the gain is at most $3\delta_\Gamma$ for certain Zariski dense groups with $\delta_\Gamma\to0$; so necessarily $\varepsilon(\delta_0)\to0$ as $\delta_0\to0$, and the lower bound $\delta_0$ cannot be omitted in Theorem A. (b) *Beyond $\operatorname{Re}s=1$.* For limit sets without round circles see Zhongkai Tao (loc. cit., Theorem A.1); for quasi-Fuchsian groups Jin–Zhang–Zhang (arXiv:2601.19663v1, Theorem 1.3) give an explicit strip whose width depends on the constants of the quasi-circle. Corollary D gives one strip for all groups with $\delta_\Gamma\le1+\varepsilon_{\rm D}$.

**New here,** as far as I know: the flat/non-flat dichotomy defined by popular directions, Proposition 2.1 in the form with $\varepsilon_\ast$ independent of $\lambda$, the contact, angle and direction lemmas, Theorems A–C and Corollary D.

**Steps I regard as delicate** (for the referee).
1. The order of the quantifiers in Proposition 2.1: $\varepsilon_\ast$ depends on $\kappa$ only, $k$ and $\varepsilon$ also on $\lambda$. It rests on (Q3), hypothesis (iii), being required only at the one scale $t^{\epsilon}$.
2. The order (P1)–(P7), in particular that $\lambda$ is fixed by the *real* theorem before $k_C$, $n_0$, $m$ are chosen.
3. The product structure in 5.4 and 5.5: the types of all blocks, except the ones that contain the free letters, are functions of $\mathbf A$ only; in 5.4 the free word $\mathbf b_i$ starts with the middle letter of its non-flat block.
4. Lemma 4.2: a letter $b\in S_\tau$ is cut in the middle, and the two halves are compared at distance $\sqrt\tau$; this needs the precision $\tau^{0.85}$ of the hypotheses.
5. Lemma 4.3 is applied to words of length $n_b$; its exponent $\varepsilon_5$ depends on $n_b$, and nothing that was chosen before depends on $\varepsilon_5$.

**Checks.** Four AI agents that saw only this text (not human referees) checked it line by line. Three read one part each of the first version, with the verdicts: Section 2 correct; Sections 3 and 4 correct; Sections 0, 1, 5, 6, 7 correct after minor fixes. The fourth read the whole of a later version: correct. None found an error or a gap in a proof. One of them found that the example after Corollary D was wrong in a draft ("$p\ne q$" instead of "not equivalent under $\Gamma_1$"); this is corrected, and the fourth agent read the corrected text. All remarks are incorporated. Nobody has read the text after the last edits, which concern wording, notation and references, not the argument. The quoted theorems (Q1)–(Q6) were compared with their sources, not proved again. No human referee has seen the text.
