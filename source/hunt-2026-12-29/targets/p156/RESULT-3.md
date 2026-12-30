*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` ([R1]) and `RESULT-2.md` ([R2]) in this folder; the sha256 values of [R1] and [R2] in the text belong to the versions before editorial corrections. Two other AI agents, who had no part in writing it, audited it: `AUDIT-RESULT-3-A.md` (Sections 0 to 4, with a second proof of the main part of Proposition KZ) and `AUDIT-RESULT-3-B.md` (Sections 5 to 11). They found no error in the proofs. Their remarks, on one lower bound for N₀, on the wording and on credits to the literature, are made in this version. It is not refereed, and no human has checked it. sha256 of the version that was audited: bb96d9aac3db02c5329fbf13d7555ceaa4204f158807380a11fe6305f8cbc5cb.*

# P156, third part. The operators on $\mathbb Z^2$ with two phases (the model of Bourgain, Goldstein and Schlag, Acta Math. 188 (2002))

[R1] denotes the first part, `RESULT.md` (sha256 `fd7660e21275d487e21c434a93f4735c938aa4b4a8af8b5b36c9db1eebc77434`), [R2] the second part, `RESULT-2.md` (sha256 `dcb4515d82daebd112c6230e90d5aa9329ff699a9c55d1866a377d3e66565293`). In [R2] the lattice is $\mathbb Z$. The present text treats a lattice with two dimensions. Lemmas of [R2] which concern functions and algebraic curves only are quoted with their full statements, and their proofs are not repeated. Everything that concerns the operators or the counting of integer points is proved here. A list is in 0.5.

## 0. Results

### 0.1 Setting

$\mathbb T=\mathbb R/\mathbb Z$, $\|t\|$ is the distance of $t\in\mathbb R$ to $\mathbb Z$. Let $\omega_1,\omega_2\in\mathbb R$ and
$$T^n(x,y)=(x+n_1\omega_1,\;y+n_2\omega_2),\qquad n=(n_1,n_2)\in\mathbb Z^2,\ (x,y)\in\mathbb T^2 .\tag{0.1}$$
We assume

* **(T)** there are $c_\omega\in(0,\frac12]$ and $A\ge1$ with $\|k\omega_i\|\ge c_\omega|k|^{-A}$ for $i=1,2$ and all integers $k\ne0$.

Every $A$ is allowed, and there is no condition on the pair ($\omega_1=\omega_2$ is allowed). Let $v:\mathbb T^2\to\mathbb R$ be real analytic and not constant, $\lambda>0$, and
$$(H(z)\psi)(n)=\sum_{|m_1-n_1|+|m_2-n_2|=1}\psi(m)+\lambda v(T^nz)\,\psi(n)\quad\text{on }\ell^2(\mathbb Z^2),\qquad z\in\mathbb T^2 .$$
$H_\Lambda(z)$ is the restriction to a finite set $\Lambda\subset\mathbb Z^2$ (Dirichlet conditions). For every $z$ the normalized counting measures of the eigenvalues of $H_{[0,L)^2}(z)$ converge weakly, as $L\to\infty$, to a probability measure $\mathsf n$ which does not depend on $z$ (see 10.2). The integrated density of states (IDS) is $k(E)=\mathsf n((-\infty,E])$.

### 0.2 The hypothesis on $v$

It is the same as in [R2, 0.2]. The function $v$ is extended to a holomorphic function on a neighbourhood of $\mathbb R^2$ in $\mathbb C^2$, and $\mathcal O_{z_*}$ is the ring of convergent power series at $z_*$ in two complex variables.

**Definition.** *$v$ is algebraic at the level $e\in\mathbb R$ if there are a point $z_*\in\mathbb R^2$ with $v(z_*)=e$ and a nonconstant polynomial $Q\in\mathbb C[x,y]$ such that the germs of $v-e$ and $Q$ at $z_*$ have a common factor in $\mathcal O_{z_*}$ which is not a unit. Otherwise $v$ is non-algebraic at the level $e$. $v$ satisfies* **(H)** *if it is non-algebraic at every level $e\in\mathbb R$.*

By [R2, Proposition 1] we have: *(i) a nonconstant trigonometric polynomial $v$ is non-algebraic at the level $e$ if and only if $\{v=e\}\subset\mathbb R^2$ contains no segment of positive length; (iii) if a nonconstant real analytic $v$ on $\mathbb T^2$ is not of the form $u(ax+by)$ with $(a,b)\in\mathbb Z^2$ and a function $u$ on $\mathbb T$, then $\{v=e\}$ contains a segment for finitely many $e$ only.*

*Example.* $v=\cos2\pi x+a\cos2\pi y+b\cos2\pi(x+y)$ with $ab\ne0$ and pairwise different numbers $1,|a|,|b|$ is not constant on any segment, so it satisfies (H). Indeed, by [R2, Proposition 1(ii)] it suffices to consider lines $\{(x_0+pt,y_0+qt)\}$ with $(p,q)\in\mathbb Z^2$ primitive. On such a line the three terms are functions of $t$ with the frequencies $|p|,|q|,|p+q|$ and the amplitudes $1,|a|,|b|$. If $v$ is constant on the line, then the terms with any given frequency $\ne0$ must cancel each other; so no nonzero frequency occurs only once. If $p,q,p+q\ne0$, this forces $|p|=|q|=|p+q|$, which is impossible. If one of the three numbers is $0$, then the other two frequencies are equal, and the amplitudes of these two terms would have to be equal, which is excluded. ($v=f(x)+g(y)$ is not an interesting example here: then $H(z)$ is the sum of two commuting operators, each of which acts in one coordinate only.)

### 0.3 Theorems

**Theorem 1Z.** *Let $v:\mathbb T^2\to\mathbb R$ be real analytic and not constant, let $\omega_1,\omega_2$ satisfy (T), and let $\mathcal K\subset\mathbb R$ be a compact set such that $v$ is non-algebraic at every level $e\in\mathcal K$. For every $\varepsilon>0$ there is $\lambda_0=\lambda_0(v,A,c_\omega,\mathcal K,\varepsilon)$ such that for every $\lambda\ge\lambda_0$ there is $C=C(v,A,c_\omega,\mathcal K,\varepsilon,\lambda)$ with*
$$|k(E)-k(E')|\le C\exp\Big(-\Big(\log\frac1{|E-E'|}\Big)^{1-\varepsilon}\Big)\qquad\text{for all }E\in\lambda\mathcal K,\ E'\in\mathbb R,\ 0<|E-E'|\le\tfrac12 .$$
*If $v$ satisfies (H), then this holds for all $E,E'\in\mathbb R$ with $0<|E-E'|\le\frac12$, with $\lambda_0=\lambda_0(v,A,c_\omega,\varepsilon)$.*

**Corollary Z.** *Let $v$ be a nonconstant real trigonometric polynomial on $\mathbb T^2$ and let $\omega_1,\omega_2$ satisfy (T).*

*(1) If $v$ is not constant on any segment, then for every $\varepsilon>0$ and $\lambda\ge\lambda_0(v,A,c_\omega,\varepsilon)$ the IDS has the modulus of continuity $C\exp(-(\log\frac1h)^{1-\varepsilon})$ on $\mathbb R$.*

*(2) If $v$ is not of the form $u(ax+by)$, $(a,b)\in\mathbb Z^2$, then there is a finite set $\{e_1,\dots,e_J\}$, depending on $v$ only, such that for all $\varepsilon,\varrho>0$ and $\lambda\ge\lambda_0(v,A,c_\omega,\varepsilon,\varrho)$ the same modulus, with $C=C(v,A,c_\omega,\varepsilon,\varrho,\lambda)$, holds at all energies $E=\lambda e$ with $\min_i|e-e_i|\ge\varrho$ (for these $E$ and all $E'\in\mathbb R$, $h=|E-E'|\le\frac12$).*

For $v$ that is not of the form $f(x)+g(y)$ the best exponent known before is, as far as I know, $\frac1{16}-\varepsilon$, for almost every $(\omega_1,\omega_2)$, if $v$ is not constant on any line segment (Liu; see 11.3). For trigonometric polynomials this hypothesis is the same as (H); for general real analytic $v$ it is weaker than (H).

**Theorem 2Z.** *In the situation of Theorem 1Z, for $\lambda\ge\lambda_0$ and all $N\ge N_0(v,A,c_\omega,\mathcal K,\varepsilon)$, uniformly in $y\in\mathbb T$ and in $E\in\lambda\mathcal K$ ("good" is defined in 3.2):*

* *(large deviations) $\operatorname{mes}\{x\in\mathbb T:\text{the box }[0,N)^2\text{ is not }(N,\tfrac14)\text{-good at }(x,y)\}\le\lambda^{-N^{1-\varepsilon}}$;*
* *(counting) for every $z\in\mathbb T^2$ at most $N^{\varepsilon}$ of the boxes $j+[0,D)^2$, $j\in[0,N]^2\cap\mathbb Z^2$, with $D=D(N)=O((\log N)^6)$, are not $(D,1)$-good at $z$.*

### 0.4 Idea of the proof

The scheme is that of [R1] and [R2]: at most $N^{\varepsilon'}$ bad boxes of polylogarithmic size in **every** box of size $N$ give a large deviation estimate with an exponent $1-O(\varepsilon')$ (Schur complement and an estimate of Cartan type in one variable), and the modulus of continuity follows; the bound for the number of bad boxes comes from the fact that no piece of the curve of bad points is close to an algebraic curve of bounded degree; and this fact is carried from scale to scale by the extension lemma (Proposition CZ), starting from the level curves of $v$ (Lemma 13). Two things are different on $\mathbb Z^2$.

*Counting (Section 4).* $T^jz$ minus an integer vector is an affine function of the integer point $a_j=(j_1,m_j,j_2,l_j)\in\mathbb Z^4$. If many points $T^jz$, $j\in[0,N]^2$, lie near a curve $x=\xi(s)$, $s=y$, then the points $a_j$ lie near a *three*-dimensional set, with the parameters $j_1,j_2,s$. We show in three steps that they lie on one, two and three "independent" hypersurfaces of bounded degree, so that the points $T^jz$ lie on an algebraic curve of bounded degree. The parametrizations of surfaces of high degree which one would expect here are avoided: for fixed $s$ all functions in question are polynomials in $j_1/N,j_2/N$ of bounded degree, and it suffices to expand the determinants in the single variable $s$ (Lemma 15Z).

*Regions (Section 1).* On $\mathbb Z$ the sets to be considered are intervals. On $\mathbb Z^2$ a neighbourhood of the bad boxes can have a complicated shape. We fix a grid of mesh $N^{1-4\varepsilon'}$ in $[0,N)^2$ and use all unions of its cells. There are at most $2^{N^{8\varepsilon'}}$ of them, which is negligible. Locally, at a smaller scale $D$, such a union looks like a box that is cut by at most one vertical and one horizontal line; so it is again a union of cells of the grid of the scale $D$, if the box is placed suitably (Lemma L). This replaces the "elementary regions" of Bourgain, Goldstein and Schlag.

### 0.5 List of the parts: quoted, changed, new

| Here | In [R2] | Status |
|---|---|---|
| Section 1: regions, Lemma L | – (intervals) | **new** |
| Lemmas 1Z, 2Z | Lemmas 1, 2 | changed: regions in $\mathbb Z^2$, the walk in Lemma 2Z is projected to one coordinate |
| Lemmas 3Z, 4Z, 7Z | Lemmas 3, 4, 7 | changed: constants only |
| Lemmas 5, 8, 13, 14 | the same | quoted with statements (Section 2) |
| Lemma 14b, Lemma 15Z | (Lemmas 14, 15) | **new** |
| Proposition KZ, Lemma 16Z | Proposition K, Lemma 16 | **new** (Lemma 16Z: as Lemma 16) |
| Lemma 9Z | Lemma 9 | changed: Proposition KZ in place of K |
| Lemma 10Z, Proposition AZ | Lemma 10, Proposition A | changed: regions |
| Lemmas 11Z, 12Z, Proposition BZ | Lemmas 11, 12, Proposition B | changed: regions |
| Propositions CZ, DZ | Propositions C, D | changed: regions; $T^w$ is a translation, which makes Step 6 simpler |
| Proposition EZ | Proposition E | changed: Proposition KZ is applied to each region separately |
| Proposition FZ | Proposition F | unchanged |
| Lemma 17Z, end of the proof | Lemma 17, 10.2 | changed: boundary terms on $\mathbb Z^2$ |

The letter Z marks the versions for $\mathbb Z^2$.

### 0.6 Conventions

$\log$ is the natural logarithm, $\lambda\ge e$, and exponentials are written in base $\lambda$. For $n\in\mathbb Z^2$ (or $\mathbb R^2$) $|n|=\max(|n_1|,|n_2|)$; $\operatorname{dist}$ and $\operatorname{diam}$ in $\mathbb Z^2$ refer to this norm. $q\sim q'$ means that $q,q'\in\mathbb Z^2$ are neighbours: $|q_1-q_1'|+|q_2-q_2'|=1$. For $a\le b$ in $\mathbb Z$ we write $[a,b)$ for $[a,b)\cap\mathbb Z$ if a subset of $\mathbb Z$ or $\mathbb Z^2$ is meant; a *box* of side $N$ is a set $w+[0,N)^2$, $w\in\mathbb Z^2$. $\Delta$ is the hopping term, $\|\Delta\|\le4$. $|\Lambda|$ is the number of elements of a finite set, $|\mathcal E|$ is also the Lebesgue measure of $\mathcal E\subset\mathbb R$.

$e_0=\|v\|_\infty+1$; energies are $E=\lambda e$ with $e\in\mathcal K$, and we assume $\mathcal K\subset[-e_0,e_0]$ (energies with $|e|>e_0$ are trivial, see 10.2). **All statements are uniform in $e\in\mathcal K$.** Let $\rho_v>0$ be such that $v$ is holomorphic on a neighbourhood of $\{|\operatorname{Im}x|\le\rho_v,|\operatorname{Im}y|\le\rho_v\}/\mathbb Z^2$, and $C_v:=\max(1,\sup(|v|+|\partial_xv|+|\partial_yv|))$, the supremum over this set. For $z=(x,y)\in\mathbb C^2$ put $|z|=|x|+|y|$; $T^nz$ and $H_\Lambda(z)$ are defined by the same formulas for $|\operatorname{Im}x|,|\operatorname{Im}y|\le\rho_v$. (All complex points used below satisfy $|\operatorname{Im}x|,|\operatorname{Im}y|\le\frac12\min(\rho_v,\rho_1)$ with $\rho_1$ from Lemma 8.) $\|\cdot\|$ is the operator norm, $\|\cdot\|_2$ the Hilbert–Schmidt norm. $G_\Lambda(z)=(H_\Lambda(z)-E)^{-1}$; if $E\in\operatorname{spec}H_\Lambda(z)$ we write $\|G_\Lambda(z)\|=\|G_\Lambda(z)\|_2=\infty$. For a polynomial $Q\in\mathbb C[y,x]$ and $z_0=(x_0,y_0)\in\mathbb C^2$, $\|Q\|_{z_0}$ is the maximal modulus of the coefficients of $Q(y_0+Y,x_0+X)$ as a polynomial in $(Y,X)$.

$C,c$ denote positive constants that depend only on $v,A,c_\omega,\mathcal K,\varepsilon$ (and on the integers $d_1,d_2,d,\dots$ below, which are functions of $\varepsilon$); they may change from line to line. "$N$ large", "$q$ large", "$\lambda$ large" mean: larger than such a constant. They never depend on $e$, $z$, or on the scale under consideration, except in Section 8, where this is said.

## 1. Regions and linear algebra on $\mathbb Z^2$

### 1.1 Grids and regions [new]

Fix $\varepsilon'\in(0,\frac1{120}]$ (it is chosen in 3.1) and put $g_N=\lceil N^{1-4\varepsilon'}\rceil$ for integers $N\ge2$. For every $N\ge2$ fix integers
$$0=t_0<t_1<\dots<t_k=N\quad\text{with}\quad g_N\le t_{i+1}-t_i\le2g_N,\qquad\text{so } k\le N/g_N\le N^{4\varepsilon'}$$
(write $N=kg_N+r$, $0\le r<g_N$; take $k-1$ intervals of length $g_N$ and one of length $g_N+r$). The $k^2$ sets $[t_i,t_{i+1})\times[t_j,t_{j+1})\subset\mathbb Z^2$ are called *$N$-cells*. $\mathcal R_N$ is the family of all nonempty unions of $N$-cells. So $[0,N)^2\in\mathcal R_N$ and
$$|\mathcal R_N|\le2^{N^{8\varepsilon'}}.\tag{1.1}$$

A finite set $\Lambda\subset\mathbb Z^2$ is called *$g$-granular* if there are integers $a_0<\dots<a_\mu$ and $a_0'<\dots<a'_{\mu'}$ with $a_{i+1}-a_i\ge g$, $a'_{j+1}-a'_j\ge g$ such that $\Lambda$ is a union of sets $[a_i,a_{i+1})\times[a_j',a_{j+1}')$. The elements of $\mathcal R_N$ are $g_N$-granular.

For $Q\subset\Lambda\subset\mathbb Z^2$ let $\partial_\Lambda Q$ be the set of the *boundary pairs* of $Q$ in $\Lambda$, i.e. of all $(q,q')$ with $q\in Q$, $q'\in\Lambda\setminus Q$, $q\sim q'$. Clearly $|\partial_\Lambda Q|\le4|Q|$.

**Lemma L (local structure).** *Let $D\ge4$ with $8g_D\le D$, and let $\Lambda\subset\mathbb Z^2$ be $g$-granular with $g\ge2D$. For every $m\in\Lambda$ there are $w\in\mathbb Z^2$ and $\Lambda''\in\mathcal R_D$ such that $m\in w+[0,D)^2$ and the set*
$$Q:=\Lambda\cap(w+[0,D)^2)$$
*is equal to $w+\Lambda''$. We have $m\in Q$, $|\partial_\Lambda Q|\le4D$, and $|m-q|\ge D/4$ for all $(q,q')\in\partial_\Lambda Q$.*

*Proof.* Let $\Lambda$ be a union of cells of the grid $(a_i),(a_j')$. Let $h=\lfloor D/2\rfloor$, and let $0=t_0<\dots<t_k=D$ be the grid of the scale $D$. We choose $w_1$. The interval $[m_1-h,m_1-h+D)$ contains at most one of the numbers $a_i$. If it contains none, let $w_1=m_1-h$. If it contains $a_i$, then $0\le a_i-(m_1-h)<D$; let $t_j$ be the largest of the numbers $t_0,\dots,t_k$ with $t_j\le a_i-(m_1-h)$ (so $j<k$), and let $w_1=a_i-t_j$. Then $0\le w_1-(m_1-h)<2g_D$. In both cases
$$\tfrac D4\le h-2g_D+1\le m_1-w_1\le h,\qquad(w_1+D-1)-m_1\ge D-1-h\ge\tfrac D4,\tag{1.2}$$
because $h\ge\frac{D-1}2$ and $2g_D\le\frac D4$. In particular $m_1\in I_1:=[w_1,w_1+D)$. In the first case $I_1$ contains none of the $a_i$. In the second case $a_i=w_1+t_j\in I_1$, and no other $a_{i'}$ lies in $I_1$, because $|a_{i'}-a_i|\ge2D$; here $I_1$ is the union of $w_1+[0,t_j)$ (empty if $j=0$) and $w_1+[t_j,D)$. So in both cases $I_1$ is the union of at most two intervals, each of which is contained in one of the intervals $(-\infty,a_0)$, $[a_i,a_{i+1})$, $[a_\mu,\infty)$, and each of which is $w_1$ plus a union of intervals $[t_i,t_{i+1})$. Choose $w_2$ in the same way for the second coordinate. Then the box $w+[0,D)^2$ is the union of at most four rectangles, each of which is $w$ plus a union of $D$-cells and is contained in $\Lambda$ or disjoint from $\Lambda$. So $Q=w+\Lambda''$ with $\Lambda''\in\mathcal R_D$ ($Q\ne\emptyset$ as $m\in Q$). If $(q,q')\in\partial_\Lambda Q$, then $q'\notin w+[0,D)^2$; so $q$ lies in the first or last column or row of the box, there are at most $4D$ such pairs, and $|m-q|\ge\frac D4$ by (1.2). $\square$

**Lemma L′ (envelopes).** *Let $\Lambda'\in\mathcal R_N$, and let $V\subset\Lambda'$ be contained in the union of $K$ $N$-cells. There are pairwise disjoint sets $U_1,\dots,U_p\in\mathcal R_N$, $U_i\subset\Lambda'$ ($p\ge0$), such that $U_1\cup\dots\cup U_p$ contains $V$ and all $N$-cells in $\Lambda'$ which have distance $\le g_N$ from $V$, $\operatorname{dist}(q',V)>g_N$ for all $(q,q')\in\partial_{\Lambda'}U_i$, $i\le p$, and $\sum_i(\operatorname{diam}U_i+2)\le36Kg_N$.*

*Proof.* Let $\mathcal W$ be the set of all $N$-cells which are contained in $\Lambda'$ and have distance $\le g_N$ from $V$. Two cells are called adjacent if they contain points $q,q'$ with $q\sim q'$; let $U_1,\dots,U_p$ be the unions of the connected components of the graph defined in this way on $\mathcal W$. If $(q,q')\in\partial_{\Lambda'}U_i$, then the cell of $q'$ is contained in $\Lambda'$ and does not belong to $\mathcal W$ (otherwise it would be adjacent to a cell in $U_i$ and lie in the same component); so $\operatorname{dist}(q',V)>g_N$. If $m_1\in[t_i,t_{i+1})$, then an interval $[t_{i'},t_{i'+1})$ with distance $\le g_N$ from $m_1$ has $|i'-i|\le1$, because $t_{i+2}-m_1>t_{i+2}-t_{i+1}\ge g_N$ and $m_1-(t_{i-1}-1)>t_i-t_{i-1}\ge g_N$. So $|\mathcal W|\le9K$. The diameter of a cell is $\le2g_N-1$, so a component with $\nu$ cells has diameter $\le\nu(2g_N-1)+(\nu-1)$, and $\operatorname{diam}U_i+2\le\nu(2g_N+2)\le4\nu g_N$. $\square$

*Small cells.* If $2D\le g_N$, we divide each of the intervals $[t_i,t_{i+1})$ of the grid of the scale $N$ into intervals of lengths in $[2D,4D]$ (once and for all, for every pair $(N,D)$). The products of two of these intervals are called *small cells*. Every union of small cells is $2D$-granular. A box of side $D$ meets at most four small cells, and a small cell has at most $16D^2$ elements.

### 1.2 Resolvent identities

If $Q\subset\Lambda$ are finite subsets of $\mathbb Z^2$, $E\notin\operatorname{spec}H_Q$ and $(H_\Lambda-E)\psi=f$ on $\Lambda$, then $(H_Q-E)(\psi|_Q)=f|_Q-\sum_{(q,q')\in\partial_\Lambda Q}\psi(q')\delta_q$, so
$$\psi(m)=\sum_{n\in Q}G_Q(m,n)f(n)-\sum_{(q,q')\in\partial_\Lambda Q}G_Q(m,q)\psi(q')\qquad(m\in Q).\tag{1.3}$$

**Lemma 1Z** [changed: R2, Lemma 1]**.** *Let $\beta\in(0,1)$, $\gamma\ge\frac14$, $D\ge4$ with $16De^{-D/16}\le1$, and let $\Lambda\subset\mathbb Z^2$ be finite. Suppose that every $m\in\Lambda$ lies in a set $Q\subset\Lambda$ with $|\partial_\Lambda Q|\le4D$, $\|G_Q\|\le2\lambda^{D^\beta}$, and $|m-q|\ge\frac D4$, $|G_Q(m,q)|\le2\lambda^{-\gamma|m-q|}$ for all $(q,q')\in\partial_\Lambda Q$. Then $E\notin\operatorname{spec}H_\Lambda$ and $\|G_\Lambda\|\le4|\Lambda|\lambda^{D^\beta}$.*

*Proof.* Let $(H_\Lambda-E)\psi=f$ with $f=0$ or $f=\delta_n$. By (1.3), $|\psi(m)|\le2\lambda^{D^\beta}\|f\|_\infty+4D\cdot2\lambda^{-D/16}\|\psi\|_\infty\le2\lambda^{D^\beta}\|f\|_\infty+\frac12\|\psi\|_\infty$. So $\|\psi\|_\infty\le4\lambda^{D^\beta}\|f\|_\infty$. With $f=0$ this gives invertibility, with $f=\delta_n$ it gives $|G_\Lambda(m,n)|\le4\lambda^{D^\beta}$, and $\|G_\Lambda\|\le|\Lambda|\max|G_\Lambda(m,n)|$. $\square$

**Lemma 2Z (decay)** [changed: R2, Lemma 2]**.** *Let $V\subset\Lambda\subset\mathbb Z^2$ be finite sets, $U_1,\dots,U_p\subset\Lambda$ pairwise disjoint ($p\ge0$), $1\le D<\ell$, $\gamma'\in(0,1]$, $h\ge1$, $\vartheta:=\frac h{\ell-D}<\gamma'$. Assume*

*(i) for every $m\in\Lambda$ with $\operatorname{dist}(m,V)\ge D$ (for every $m\in\Lambda$ if $V=\emptyset$; $\operatorname{dist}(\cdot,\emptyset)=\infty$) there is $Q\subset\Lambda$ with $m\in Q$, $\operatorname{diam}Q<D$, $E\notin\operatorname{spec}H_Q$ and $|\partial_\Lambda Q|\,|G_Q(m,q)|\le\lambda^{-\gamma'|m-q'|}$ for all $(q,q')\in\partial_\Lambda Q$;*

*(ii) every $m\in\Lambda$ with $\operatorname{dist}(m,V)<D$ lies in one of the $U_i$; $\operatorname{dist}(q',V)>\ell$ for all $(q,q')\in\partial_\Lambda U_i$, $i\le p$; and $4|U_i|\,\|G_{U_i}\|\le\lambda^h$, $\|G_\Lambda\|\le\lambda^h$.*

*Then for all $m,n\in\Lambda$*
$$|G_\Lambda(m,n)|\le\lambda^{-(\gamma'-\vartheta)|m-n|+\mathcal S+D+2h},\qquad\mathcal S:=\sum_{i\le p}(\operatorname{diam}U_i+2).$$

*Proof.* Fix $n$ and put $u(m)=|G_\Lambda(m,n)|\le\lambda^h$. Let $\operatorname{dist}(m,V)\ge D$ (or $V=\emptyset$) and $n\notin Q=Q(m)$. Then (1.3) with $f=\delta_n$ gives $u(m)\le\max\lambda^{-\gamma'|m-q'|}u(q')$, the maximum over $(q,q')\in\partial_\Lambda Q$ ($u(m)=0$ if there are none): a *free step* from $m$ to $q'$. Let $\operatorname{dist}(m,V)<D$, $m\in U_i$, $n\notin U_i$. Then (1.3) for $U_i$ gives $u(m)\le|\partial_\Lambda U_i|\,\|G_{U_i}\|\max u(q')\le\lambda^h\max u(q')$, the maximum over $(q,q')\in\partial_\Lambda U_i$: a *crossing* of $U_i$ from $m$ to $q'$; here $\operatorname{dist}(q',V)>\ell$. Start at $m$ and follow the maxima. The walk stops at the first point $m_*$ for which $n\in Q(m_*)$, resp. $n\in U_i\ni m_*$. Let $g$ be the sum of the lengths $|m'-q'|$ of the free steps up to a certain time and $\nu$ the number of crossings. After a crossing the distance to $V$ is $>\ell$, before a crossing it is $<D$; so between two crossings the free steps have total length $>\ell-D$. Hence $(\nu-1)(\ell-D)\le g$, i.e. $\nu h\le h+\vartheta g$, and at each time
$$u(m)\le\lambda^{-\gamma'g+\nu h}u(\text{current point})\le\lambda^{-(\gamma'-\vartheta)g+h}\,\lambda^h .$$
If the walk does not stop (or meets an empty maximum), then $u(m)=0$, because there are no two consecutive crossings and so $g\to\infty$. Suppose that it stops at $m_*$. Choose the coordinate $i_0\in\{1,2\}$ with $|m_{i_0}-n_{i_0}|=|m-n|$ and project everything to this coordinate. The projections of the steps of the walk and of the segment from $m_*$ to $n$ cover the interval between $m_{i_0}$ and $n_{i_0}$. The projection of a free step has length at most the length of the step. The projection of a crossing of $U_i$ is contained in the interval $[\min-1,\max+1]$, where $\min,\max$ are taken over the $i_0$-th coordinates of the points of $U_i$; its length is $\le\operatorname{diam}U_i+2$, and it does not depend on how often $U_i$ is crossed. The segment from $m_*$ to $n$ has length $<D$, or $m_*,n\in U_i$ and its projection lies in the same interval of $U_i$. So $|m-n|\le g+\mathcal S+D$. As $0<\gamma'-\vartheta\le1$, the claim follows. $\square$

For $V\subset\Lambda$ let $R_V$ be the coordinate projection onto $\ell^2(V)$; operators on $\ell^2(\Lambda\setminus V)$ are extended by $0$. If $V=\Lambda$, then $G_{\Lambda\setminus V}:=0$ and $\det(H_{\Lambda\setminus V}-E):=1$.

**Lemma 3Z (Schur complement)** [changed: R2, Lemma 3, constants]**.** *Let $\emptyset\ne V\subset\Lambda$, $E\notin\operatorname{spec}H_{\Lambda\setminus V}$, $G'=G_{\Lambda\setminus V}$, $g=\max(1,\|G'\|)$. Let*
$$S=R_V(H_\Lambda-E)R_V-R_V\Delta G'\Delta R_V,\qquad \varphi=\det S .$$
*(a) $\det(H_\Lambda-E)=\det(H_{\Lambda\setminus V}-E)\,\varphi$; so $\varphi=0$ iff $E\in\operatorname{spec}H_\Lambda$. (b) $\|S\|\le s_0:=\lambda(C_v+e_0)+4+16g$, $|\varphi|\le s_0^{|V|}$. (c) If $E\notin\operatorname{spec}H_\Lambda$, then $|\varphi|\ge\|G_\Lambda\|^{-|V|}$. (d) If $\|G_\Lambda\|\ge50g^2$ (possibly $=\infty$), then $|\varphi|\le50g^2|V|\,s_0^{|V|-1}\|G_\Lambda\|^{-1}$.*

*Proof.* Block elimination gives (a), and $R_VG_\Lambda R_V=S^{-1}$ if $\varphi\ne0$; this gives (c), since $|\varphi|^{-1}=|\det S^{-1}|\le\|S^{-1}\|^{|V|}$. (b): $\|\Delta\|\le4$. (d): Let $\varphi\ne0$ (otherwise there is nothing to prove). The blocks of $G_\Lambda$ are $S^{-1}$, $-S^{-1}BG'$, $-G'B^{\mathsf T}S^{-1}$, $G'+G'B^{\mathsf T}S^{-1}BG'$ with $B=R_V\Delta R_{\Lambda\setminus V}$, $\|B\|\le4$; so $\|G_\Lambda\|\le g+(1+4g)^2\|S^{-1}\|\le25g^2(1+\|S^{-1}\|)$. If $\|G_\Lambda\|\ge50g^2$, then $\|S^{-1}\|\ge1$ and $\|S^{-1}\|\ge\|G_\Lambda\|/(50g^2)$. The entries of the adjugate of $S$ are minors of size $|V|-1$, at most $s_0^{|V|-1}$ by Hadamard's inequality, so $\|S^{-1}\|\le|V|s_0^{|V|-1}/|\varphi|$. $\square$

**Lemma 4Z (perturbation)** [changed: R2, Lemma 4]**.** *$\|H_Q(z)-H_Q(z')\|\le\lambda C_v|z-z'|$ for all finite $Q\subset\mathbb Z^2$. If $M,M'$ are matrices, $M$ is invertible and $\|M^{-1}\|\|M'-M\|\le\frac12$, then $M'$ is invertible, $\|M'^{-1}\|\le2\|M^{-1}\|$ and $\|M'^{-1}-M^{-1}\|_2\le2\|M^{-1}\|\,\|M^{-1}\|_2\,\|M'-M\|$.*

*Proof.* $T^nz-T^nz'=z-z'$. The rest is the Neumann series and $M'^{-1}-M^{-1}=-M'^{-1}(M'-M)M^{-1}$. $\square$

## 2. Analytic functions and algebraic curves

### 2.1 Lemmas quoted from [R2]

Their proofs are in [R2] at the places given; they do not involve any operator or any map $T$.

**Lemma 5** [R2, 2.1]**.** *Let $K\ge100$, $a>0$, and let $f$ be holomorphic in $\{|w-w_1|<\rho\}$ with $|f|\le e^a$ and $|f(w_1)|\ge e^{-a}$. Then for every $t>2a$ the set $\{|w-w_1|\le\rho/K:|f(w)|\le e^{-t}\}$ is contained in a union of at most $\frac{4a}{\log K}$ discs of radius $\rho\exp\big(-\frac{(t-2a)\log K}{4a}\big)$.*

From now on $\mathcal K\subset[-e_0,e_0]$ is a compact set of levels at which $v$ is non-algebraic.

**Lemma 8 (roots)** [R2, 2.3]**.** *There are $\rho_1\in(0,\rho_v)$, $M\in\mathbb N$, $C_R\ge1$ depending on $v,\mathcal K$ only such that for every $e\in\mathcal K$ and every $y\in\mathbb R$ the function $v(\cdot,y)-e$ has at most $M$ zeros $\zeta_1(e,y),\zeta_2(e,y),\dots$ (with multiplicity) in $\{|\operatorname{Im}x|\le\rho_1\}/\mathbb Z$, and*
$$|v(x,y)-e|\ge C_R^{-1}\min\big(1,\min_i|x-\zeta_i(e,y)|^M\big)\quad\text{for }|\operatorname{Im}x|\le\rho_1/2$$
*($|\cdot|$ is the distance in $\mathbb C/\mathbb Z$, and the inner minimum is $1$ if there are no zeros).*

**Lemma 13 (uniform finite intersection)** [R2, 2.3]**.** *Let $d\in\mathbb N$. There are $\eta_1\in(0,1)$ with $\eta_1\le\frac12\min(\rho_v,\rho_1)$, $r_1\in\mathbb N$, $C_1\ge1$, depending on $v,\mathcal K,d$ only, such that for all $z_0=(x_0,y_0)\in\mathbb R^2$, all $e\in\mathcal K$, all $Q\in\mathbb C[y,x]$ with $\deg Q\le d$, $\|Q\|_{z_0}=1$, and all $\delta\in(0,1]$ the set*
$$\big\{y\in\mathbb R:|y-y_0|\le\eta_1,\ \exists x\in\mathbb C:\ |x-x_0|\le\eta_1,\ |v(x,y)-e|\le\delta,\ |Q(y,x)|\le\delta\big\}$$
*has measure at most $C_1\delta^{1/r_1}$.*

**Lemma 14 (branches)** [R2, 4.1]**.** *Let $\bar r\in\mathbb N$. Let $P\in\mathbb R[s,w]$, $P\not\equiv0$, $\deg P\le\mathcal D$ with $\mathcal D\ge2$, let $I\subset\mathbb R$ be a bounded interval, $B_0\ge1$, $0<t_0\le|I|$. There are*

* *at most $C(\bar r)\mathcal D^5(1+\log\frac{|I|}{t_0})$ pairs $(I',\xi)$, where $I'\subset I$ is an interval with $|I'|\ge t_0/4$ and $\xi:I'\to[-B_0,B_0]$ is real analytic with*
$$|\xi^{(r)}|\le C(\bar r)B_0|I'|^{-r}\ \text{ on }I'\quad(0\le r\le\bar r),\qquad P_0(s,\xi(s))=0\ \text{ on }I'\tag{2.1}$$
*for an irreducible factor $P_0\in\mathbb R[s,w]$ of $P$ with $\deg_wP_0\ge1$;*
* *a set $I_{exc}\subset I$ which is a union of at most $C(\bar r)\mathcal D^5$ intervals of length $\le t_0$ (single points are allowed),*

*such that for every $(s,w)$ with $s\in I\setminus I_{exc}$, $|w|\le B_0$, $P(s,w)=0$ there is one of the pairs with $s\in I'$ and $w=\xi(s)$.*

*Moreover, if $P_0\in\mathbb R[s,w]$ is irreducible, $\deg P_0\le\mathcal D$, $\deg_wP_0\ge1$, $\xi$ is real analytic on an interval $I'$ with $P_0(s,\xi(s))=0$ on $I'$, and $F\in\mathbb R[s,w]$ has degree $\le\mathcal D'$, $\mathcal D'\ge1$, then either $F(s,\xi(s))=0$ for all $s\in I'$, or $F(s,\xi(s))$ has at most $(\mathcal D+\mathcal D')^2$ zeros in $I'$.*

(In [R2] the last statement is formulated for $\xi,P_0$ as in (2.1); its proof uses only what is said here.)

### 2.2 Rational functions on a branch [new]

**Lemma 14b.** *Let $\bar r,\bar m\in\mathbb N$ and $\mathcal D\ge2$, $B_0\ge1$. Let $I'$ be a bounded interval, $\xi:I'\to\mathbb R$ real analytic, and $P_0\in\mathbb R[s,w]$ irreducible with $\deg P_0\le\mathcal D$, $\deg_wP_0\ge1$, $P_0(s,\xi(s))=0$ on $I'$. For $1\le i\le\bar m$ let $A_i,B_i\in\mathbb R[s,w]$ have degree $\le\mathcal D$, $B_i(s,\xi(s))\not\equiv0$ on $I'$, and $\phi_i(s)=\frac{A_i(s,\xi(s))}{B_i(s,\xi(s))}$. Let $0<t_0\le|I'|$. There are at most $C\mathcal D^2(1+\log\frac{|I'|}{t_0})$ intervals $J\subset I'$ with $|J|\ge t_0/4$ and a set $I'_{exc}\subset I'$, a union of at most $C\mathcal D^2$ intervals of length $\le t_0$ (points are allowed), $C=C(\bar r,\bar m)$, such that*

* *on every $J$ all $\phi_i$ are analytic and $|\phi_i^{(r)}|\le CB_0|J|^{-r}$ for $0\le r\le\bar r$, $1\le i\le\bar m$;*
* *every $s\in I'\setminus I'_{exc}$ with $|\phi_i(s)|\le B_0$ for all $i$ lies in one of the $J$.*

*Proof.* Let $W=\partial_wP_0$. As $P_0$ is irreducible, it does not divide $W\ne0$, so $W(s,\xi(s))\not\equiv0$ (last statement of Lemma 14 and its proof: $P_0$ and $W$ have no common factor). For $F\in\mathbb R[s,w]$ put $\mathcal LF=W\,\partial_sF-\partial_sP_0\,\partial_wF$; then $\frac d{ds}F(s,\xi(s))=\frac{\mathcal LF}W(s,\xi(s))$ where $W\ne0$, since $\xi'=-\partial_sP_0/W$. By induction on $r$ there are $V_{i,r}\in\mathbb R[s,w]$ of degree $\le C(r)\mathcal D$ with
$$\phi_i^{(r)}(s)=\frac{V_{i,r}}{W^{2r}B_i^{r+1}}(s,\xi(s)):\qquad V_{i,0}=A_i,\quad V_{i,r+1}=W\,B_i\,\mathcal LV_{i,r}-2r\,V_{i,r}B_i\,\mathcal LW-(r+1)V_{i,r}W\,\mathcal LB_i .$$
Remove from $I'$ its end points, the zeros of $W(s,\xi(s))$ and of $B_i(s,\xi(s))$, and the zeros of those of the functions $V_{i,r}(s,\xi(s))$ ($1\le r\le\bar r+1$) and $(A_i\mp B_0B_i)(s,\xi(s))$ which do not vanish identically. By the last statement of Lemma 14 these are at most $C\mathcal D^2$ points. On each of the remaining open intervals $I_2$ and for each $i$ we have $|\phi_i|\le B_0$ on $I_2$ or $|\phi_i|>B_0$ on $I_2$, and each $\phi_i^{(r)}$, $1\le r\le\bar r+1$, is everywhere positive, everywhere negative or identically zero. We keep the $I_2$ on which $|\phi_i|\le B_0$ for all $i$. There $|\phi_i^{(r)}(s)|\le C_rB_0\operatorname{dist}(s,\partial I_2)^{-r}$ for $0\le r\le\bar r$; this is shown by induction on $r$ as in the proof of Lemma 14: if it holds for $r-1$ and $h=\operatorname{dist}(s,\partial I_2)$, then $|\phi_i^{(r)}|\ge|\phi_i^{(r)}(s)|$ on $[s,s+\frac h2]$ or on $[s-\frac h2,s]$, because $\phi_i^{(r)}$ is monotone and of constant sign, so $\frac h2|\phi_i^{(r)}(s)|\le2C_{r-1}B_0(\frac h2)^{-(r-1)}$.

Let $I_2=(\alpha,\alpha')$ be one of these intervals and $\mu=\alpha'-\alpha$. For $k=1,2,\dots$ as long as $2^{-k}\mu>t_0/2$ take $J=[\alpha+2^{-k-1}\mu,\alpha+2^{-k}\mu]$ and $J=[\alpha'-2^{-k}\mu,\alpha'-2^{-k-1}\mu]$. Then $\operatorname{dist}(\cdot,\partial I_2)\ge|J|=2^{-k-1}\mu\ge t_0/4$ on $J$, which gives the estimate. The rest of $I_2$ consists of at most two intervals of length $\le t_0$, or of one such interval; these and all removed points form $I'_{exc}$. $\square$

### 2.3 Determinants with one smooth parameter [new; R2, Lemma 15 with $g=1$ is the case $p=1$]

**Lemma 15Z.** *Let $n_0,p\in\mathbb N$, let $J$ be an interval, $0<|J|<\infty$, and let $\mathcal C_{ab}\in C^{n_0}(J)$, $1\le a\le n_0$, $1\le b\le p$, with $|\mathcal C_{ab}^{(r)}|\le A_a|J|^{-r}$ on $J$ for $0\le r\le n_0$. Let $s_1,\dots,s_{n_0}$ lie in a subinterval of $J$ of length $\le\varrho|J|$, $0<\varrho\le1$, and let $\theta_{ib}\in\mathbb R$, $|\theta_{ib}|\le1$ ($1\le i\le n_0$, $1\le b\le p$). Then*
$$\Big|\det\Big(\sum_{b=1}^p\mathcal C_{ab}(s_i)\,\theta_{ib}\Big)_{a,i\le n_0}\Big|\le C(n_0,p)\Big(\prod_aA_a\Big)\varrho^{\mathcal G},\qquad\mathcal G=\sum_{i=0}^{n_0-1}\Big\lfloor\frac ip\Big\rfloor\ge n_0\Big(\frac{n_0}{2p}-1\Big).$$

*Proof.* Taylor's formula at $s_1$: $\mathcal C_{ab}(s_i)=\sum_{0\le r<n_0}c_{abr}\sigma_i^r+\mathcal R_{abi}$, $\sigma_i=(s_i-s_1)/|J|$, $|c_{abr}|\le A_a$, $|\mathcal R_{abi}|\le A_a\varrho^{n_0}$. So the row with the number $a$ of the matrix is
$$\sum_{b\le p}\sum_{r<n_0}c_{abr}\,(\theta_{ib}\sigma_i^r)_{i\le n_0}+O(pA_a\varrho^{n_0}).$$
Expand the determinant multilinearly in the rows. A term in which two rows contain the same pair $(b,r)$ vanishes, because these rows are proportional. In every other term the rows without remainder contain different pairs $(b,r)$. As every $r$ occurs in at most $p$ pairs, the product of the factors $|\sigma_i|^r\le\varrho^r$ of $k$ such rows is $\le\varrho^{\sum_{i<k}\lfloor i/p\rfloor}$, and each of the other $n_0-k$ rows contributes $\varrho^{n_0}$, where $n_0\ge\lfloor i/p\rfloor$ for all $i<n_0$. So every term is $\le C\prod_aA_a\,\varrho^{\mathcal G}$. Finally $\lfloor\frac ip\rfloor\ge\frac{i-p+1}p$ gives $\mathcal G\ge\frac{n_0(n_0-1)}{2p}-\frac{n_0(p-1)}p\ge n_0(\frac{n_0}{2p}-1)$. $\square$

## 3. Parameters, good boxes, and the statements to be proved

### 3.1 Parameters [changed: R2, 3.1]

Fix $v$, $\omega_1,\omega_2$ with (T) (with constants $c_\omega,A$), $\mathcal K$, and $\varepsilon\in(0,\frac12]$. Put
$$\varepsilon'=\min\big(\tfrac\varepsilon{12},\tfrac1{120}\big),\quad\beta=1-6\varepsilon'\ (\ge\tfrac{19}{20}),\quad\sigma=1-9\varepsilon'\ (\ge\tfrac{37}{40}),\quad A_1=2A+4,$$
$$\kappa=\varepsilon'/8,\qquad d_1=\lceil48/\kappa\rceil,\qquad d_2=d_3=\lceil100/\kappa\rceil,\qquad d=2d_2^3 .$$
For real $q\ge1$ and integers $N\ge2$ put
$$b(q)=\lceil q^6\rceil,\quad q(N)=2A_1\log N,\quad D(N)=b(q(N)),\quad D_1(N)=\lceil(10D(N))^{1/\sigma}\rceil,\quad\Phi(q)=6D_1(b(q))\ (q>1),$$
$$\gamma_N=\tfrac14(1+N^{-1/2})\in(\tfrac14,\tfrac12],\qquad\rho_N=\lambda^{-5D(N)-2}.$$
All these functions are nondecreasing in $N$, resp. $q$ (except $\gamma_N,\rho_N$, which are nonincreasing), and $D(N),D_1(N),\Phi(q)$ are polylogarithmic in $N$, resp. in $q$. Let $D_*$ be a constant, depending on $\varepsilon'$ only, such that for all $D\ge D_*$
$$8g_D\le D,\qquad D^\beta\le\tfrac14D,\qquad16De^{-D/16}\le1,\qquad D^{1/4}\ge16+4\log(8D).$$
Then for $N$ large (recall $\lambda\ge e$)
$$D(N)\ge D_*,\quad D_1(N)\le N^{\varepsilon'/8},\quad g_N\ge2\sqrt N\ge2D_1(N),\quad N\le\lambda^{D(N)/40}.\tag{3.1}$$

### 3.2 Good boxes [changed: regions; R2, 3.2]

Let $s>0$. $z$ is called *$(N,s)$-good* (at the energy $E=\lambda e$) if for every $\Lambda'\in\mathcal R_N$

* (G1) $\|G_{\Lambda'}(z)\|_2<s\lambda^{N^\beta}$;
* (G2) $|G_{\Lambda'}(z)(m,n)|<s\lambda^{-\gamma_N|m-n|}$ for all $m,n\in\Lambda'$ with $|m-n|\ge N/10$.

Otherwise $z$ is *$(N,s)$-bad*. If (G1), (G2) hold for a single $\Lambda'$, we say that $z$ is *$(N,s)$-good for $\Lambda'$*. Since $H_{w+\Lambda'}(z)$ is a translate of $H_{\Lambda'}(T^wz)$, we say that *the box $w+[0,N)^2$ is $(N,s)$-good at $z$* if $T^wz$ is $(N,s)$-good; this gives the estimates for all sets $w+\Lambda'$, $\Lambda'\in\mathcal R_N$. The property is 1-periodic in $\operatorname{Re}x$ and $\operatorname{Re}y$. An $(N,s)$-good point is $(N,s')$-good for $s'\ge s$. At a good point $E\notin\operatorname{spec}H_{\Lambda'}$ for the finitely many $\Lambda'\in\mathcal R_N$, so these $G_{\Lambda'}$ are continuous nearby; as all inequalities are strict, the set of good points is open and the set of bad points is closed. In the same way the sets $\{\|G_{\Lambda'}(z)\|_2\ge t\}$ are closed.

**Lemma 7Z (stability)** [changed: R2, Lemma 7; no growth of $T^j$]**.** *Let $N$ and $\lambda$ be large, $s\in[\frac14,1]$, $\Lambda'\in\mathcal R_N$, and let $z\in\mathbb C^2$ with $|\operatorname{Im}x|,|\operatorname{Im}y|\le\rho_v/2$ be $(N,s)$-good for $\Lambda'$. If $|z'-z|\le\lambda^{-5N}$, then $z'$ is $(N,2s)$-good for $\Lambda'$. The same holds if $z'=z$ and $v$ is replaced by a function $\tilde v$ with $|\tilde v-v|\le\lambda^{-10N}$ at the points $T^kz$, $k\in[0,N)^2$ (in either direction: from $v$ to $\tilde v$ and from $\tilde v$ to $v$).*

*Proof.* By Lemma 4Z the perturbation of the matrix has norm $\le\lambda C_v\lambda^{-5N}\le\lambda^{-4N}$, resp. $\le\lambda^{1-10N}$, and $\|G_{\Lambda'}\|_2\le\lambda^{N^\beta}\le\lambda^N$. So the change of $G_{\Lambda'}$ has Hilbert–Schmidt norm $\le2\lambda^{2N-4N}<\frac14\lambda^{-N}\le s\lambda^{-\gamma_N|m-n|}$, and also $<s\lambda^{N^\beta}$. $\square$

*How Lemma L is used.* Let $D\ge D_*$, let $\Lambda$ be $2D$-granular and $m\in\Lambda$, let $w$ and $Q=\Lambda\cap(w+[0,D)^2)=w+\Lambda''$ be as in Lemma L, and suppose that the box $w+[0,D)^2$ is $(D,2)$-good at $z$. Then
$$\|G_Q(z)\|\le2\lambda^{D^\beta},\qquad|m-q|\ge\tfrac D4,\quad|G_Q(z)(m,q)|\le2\lambda^{-\gamma_D|m-q|}\quad\text{for }(q,q')\in\partial_\Lambda Q,\qquad|\partial_\Lambda Q|\le4D.\tag{3.2}$$
So $Q$ is as required in Lemma 1Z with $\gamma=\gamma_D$. Moreover $|m-q'|\le|m-q|+1$ and $|m-q'|\ge\frac D4$ (since $q'$ lies outside the box and $q$ inside), hence by the choice of $D_*$
$$|\partial_\Lambda Q|\,|G_Q(z)(m,q)|\le8D\,\lambda^{-\gamma_D(|m-q'|-1)}\le\lambda^{-(\gamma_D-D^{-3/4})|m-q'|},\tag{3.3}$$
because $D^{-3/4}|m-q'|\ge\frac14D^{1/4}\ge4+\log(8D)\ge\gamma_D+\log_\lambda(8D)$. So $Q$ is as required in condition (i) of Lemma 2Z with $\gamma'=\gamma_D-D^{-3/4}$.

### 3.3 The statements [as R2, 3.3, with the new notion of "good"]

Fix $\lambda$. For integers $N\ge2$ and real $q\ge1$ consider the following statements.

**C(N)**: *for all $z\in\mathbb R^2$ and $e\in\mathcal K$: $\#\{j\in[0,N]^2:T^jz\text{ is }(D(N),1)\text{-bad}\}\le N^{\varepsilon'}$* (here $[0,N]^2\subset\mathbb Z^2$).

**LDT(N)**: *for all $(x_0,y)\in\mathbb R^2$ and $e\in\mathcal K$: the set $\{x\in\mathbb C:|x-x_0|\le\rho_N,\ (x,y)\text{ is }(N,\frac14)\text{-bad}\}$ is contained in a union of finitely many discs with sum of radii $\le\lambda^{-N^\sigma}$.*

A **$q$-datum** (at energy $\lambda e$) is a triple $(z_0,\mathcal E,Q)$ with $z_0=(x_0,y_0)\in\mathbb R^2$, $\mathcal E\subset\mathbb R$ compact, $Q\in\mathbb C[y,x]$, such that

* (D1) $\deg Q\le d$ and $\|Q\|_{z_0}=1$;
* (D2) $|y-y_0|\le\lambda^{-q^{1/3}}$ for $y\in\mathcal E$, and $|\mathcal E|\ge\lambda^{-q}$;
* (D3) for every $y\in\mathcal E$ there is $x\in\mathbb C$ with $|x-x_0|\le\lambda^{-q^{1/3}}$ such that $(x,y)$ is $(b(q),\frac14)$-bad and $|Q(y,x)|\le\lambda^{-q^3}$.

**P(q)**: *there is no $q$-datum at any energy $\lambda e$, $e\in\mathcal K$.*

The proof consists of the following five propositions.

**Proposition AZ.** *There is $a'=a'(v,A,c_\omega,\mathcal K,\varepsilon)>0$ such that for $\lambda$ large C(N) and LDT(N) hold for all large $N\le\lambda^{a'}$.*

**Proposition BZ.** *For $N,\lambda$ large: C(N) and LDT($D_1(N)$) imply LDT(N).*

**Proposition CZ (extension lemma).** *For $q,\lambda$ large: $\Phi(q)<q$, and C($b(q)$), LDT($D_1(b(q))$) and P($\Phi(q)$) imply P(q).*

**Proposition DZ (base lemma).** *There is $q_D=q_D(v,A,c_\omega,\mathcal K,\varepsilon)$ such that for every $q_{\max}\ge q_D$ there is $\lambda_D(q_{\max})$ (depending also on $v,A,c_\omega,\mathcal K,\varepsilon$) such that P(q) holds for all $q\in[q_D,q_{\max}]$ and $\lambda\ge\lambda_D(q_{\max})$.*

**Proposition EZ (counting).** *For $N,\lambda$ large with $N\ge\lambda^{a'}$: LDT($D(N)$) and P($q(N)$) imply C(N).*

Section 10 combines them. The hypothesis on $v$ is used in Lemmas 8 and 13 only, i.e. in Propositions AZ and DZ. The Diophantine condition (T) is used in Proposition KZ (separation of the points $x+j_1\omega_1$ and of the points $y+j_2\omega_2$); in Section 10 we only need that $\omega_1,\omega_2$ are irrational.

## 4. Counting visits of an orbit to a set: Proposition KZ [new]

### 4.1 Statement

Let $\bar n=\binom{d_2+4}4$ and $C_4=8C(\bar n)$ with the constant $C(\bar r)\ge1$ of Lemma 14 for $\bar r=\bar n$. For $N\ge2$ put
$$\mathcal D=\lceil(\log N)^{60}\rceil,\qquad t_0=\tfrac12c_\omega N^{-A}.$$

**Proposition KZ.** *There are $C_3\ge1$, depending on $\varepsilon,A$ only, and $N_3$, depending on $\varepsilon,A,c_\omega$ only, such that the following holds for all $N\ge N_3$. Let $0<\delta_1\le1$ and $0<\delta\le(\delta_1/N)^{C_3}$. Let $\mathfrak B\subset\mathbb R^2$ be a set that is invariant under translations by $\mathbb Z^2$, and let $P\in\mathbb R[s,w]$, $\deg P\le\mathcal D$, be such that*

* *(K1) for every $(X,s)\in\mathfrak B\cap[0,1)^2$ the polynomial $P(s,\cdot)$ is not $0$, and there is $X''\in\mathbb R$ with $|X''-X|\le\delta$ and $P(s,X'')=0$;*
* *(K2) if $I''\subset[0,1]$ is an interval with $|I''|\ge2t_0$, $\xi:I''\to[-2,2]$ is real analytic, $P(s,\xi(s))=0$ and $|\xi'(s)|\le C_4/t_0$ for $s\in I''$, and if $B\in\mathbb R[s,w]$ has degree $\le d$ and maximal modulus of the coefficients equal to $1$, then $|B(s,\xi(s))|>2\delta_1$ for some $s\in I''$.*

*Then $\#\{j\in[0,N]^2:T^jz\in\mathfrak B\}\le N^{\varepsilon'/2}$ for every $z\in\mathbb R^2$.*

The rest of this section is the proof. The constants $C,c$ depend on $\varepsilon$, $A$, $c_\omega$ only, and $N$ is large. In exponents of $N$ only constants occur which depend on $\varepsilon$ and $A$. We may assume $\mathfrak B\ne\emptyset$; then $P\not\equiv0$.

*Constants.* Let $h=2d_1d_2$, $C_6=d_3\bar n+1$ and $C_3=\max(A+1,\,2h+2+hC_6)$. All the numbers $\mathsf d,n_1,n_2,n_3$ below are $\le\bar n$. So $C_3\ge C_6\ge\max(\mathsf d+1,\,d_1n_1+1,\,d_2n_2+1,\,d_3n_3+1)$. This and $C_3\ge A+1$, $C_3\ge2h+2+hC_6$ is all that will be used.

### 4.2 Integer points

Let $z=(x,y)$ and $\mathfrak N=\{j\in[0,N]^2:T^jz\in\mathfrak B\}$. If we add integers to $x,y,\omega_1,\omega_2$, then $T^jz$ changes by an element of $\mathbb Z^2$ only. So we may assume $x,y,\omega_1,\omega_2\in[0,1)$. For $j=(j_1,j_2)\in[0,N]^2$ write
$$X_j=x+j_1\omega_1-m_j\in[0,1),\qquad s_j=y+j_2\omega_2-l_j\in[0,1),\qquad m_j,l_j\in\mathbb Z,\qquad a_j=(j_1,m_j,j_2,l_j)\in\mathbb Z^4 .$$
Then $|a_j|\le N+1$. $X_j$ depends on $j_1$ only and $s_j$ on $j_2$ only, and by (T)
$$|X_i-X_j|\ge c_\omega N^{-A}=2t_0\ \text{ if }i_1\ne j_1,\qquad|s_i-s_j|\ge2t_0\ \text{ if }i_2\ne j_2.\tag{4.1}$$
As $C_3\ge A+1$, we have $\delta\le N^{-A-1}<t_0$ for large $N$.

Let $j\in\mathfrak N$. By periodicity $(X_j,s_j)\in\mathfrak B\cap[0,1)^2$. By (K1) there is $X_j''$ with $|X_j''-X_j|\le\delta$, $P(s_j,X_j'')=0$. *For every $s$ there are at most $\mathcal D$ indices $j\in\mathfrak N$ with $s_j=s$*: they have different $j_1$, so by (4.1) the numbers $X_j''$ are different zeros of $P(s,\cdot)\ne0$. Apply Lemma 14 to $P$ with $I=[0,1]$, $B_0=2$, $t_0$ as above and $\bar r=\bar n$. By (4.1) an interval of length $\le t_0$ contains at most one of the numbers $s_j$. So $s_j\in I_{exc}$ for at most $C\mathcal D^6$ of the $j\in\mathfrak N$, and there are at most $C\mathcal D^5\log N$ pairs. If there are no pairs, then $|\mathfrak N|\le C\mathcal D^6$ and we are done. Otherwise there is a pair $(I',\xi)$, with an irreducible factor $P_0$ of $P$, such that the set $\mathfrak N_1$ of all $j\in\mathfrak N$ with
$$s_j\in I',\qquad|X_j-\xi(s_j)|\le\delta\tag{4.2}$$
satisfies
$$|\mathfrak N|\le\mathcal D^7(1+|\mathfrak N_1|).\tag{4.3}$$
If $i\ne j$ are in $\mathfrak N_1$, then $s_i\ne s_j$, because $s_i=s_j$ implies $i_2=j_2$, $i_1\ne j_1$ and $2t_0\le|X_i-X_j|\le2\delta$. So by (4.1)
$$|s_i-s_j|\ge2t_0\qquad(i,j\in\mathfrak N_1,\ i\ne j).\tag{4.4}$$
We may assume $|I'|\ge t_0$, since otherwise $|\mathfrak N_1|\le1$. The same remark applies to each of the smaller intervals below; it will not be repeated. By (2.1)
$$|\xi^{(r)}|\le C|I'|^{-r}\quad\text{on }I'\qquad(0\le r\le\bar n).\tag{4.5}$$

**Lemma 16Z** [as R2, Lemma 16]**.** *Let $B\in\mathbb R[s,w]$ have degree $\le d$ and maximal modulus of the coefficients equal to $1$. Then $\#\{j\in\mathfrak N_1:|B(s_j,X_j)|\le\delta_1\}\le\mathcal D^3$.*

*Proof.* For these $j$ we have $|B(s_j,\xi(s_j))|\le\delta_1+C\delta\le2\delta_1$. By the last statement of Lemma 14, applied to $F=B-2\delta_1$ and $F=B+2\delta_1$, the set $\{s\in I':|B(s,\xi(s))|\le2\delta_1\}$ is a union of at most $2(\mathcal D+d)^2+1\le\mathcal D^3$ intervals (or points); if $B-2\delta_1$ or $B+2\delta_1$ vanishes identically on the graph of $\xi$, it is $I'$ itself. If there were more than $\mathcal D^3$ such $j$, one of these intervals, $I''$, would contain two different points $s_i,s_j$, so $|I''|\ge2t_0$ by (4.4). On $I''$ we have $P(s,\xi(s))=0$ and $|\xi'|\le2C(\bar n)|I'|^{-1}\le C_4/t_0$. This contradicts (K2). $\square$

*Coordinates.* Let
$$\Psi(u_1,u_2,s,w)=(u_1,\ x+u_1\omega_1-w,\ u_2,\ y+u_2\omega_2-s).$$
This is an affine isomorphism of $\mathbb R^4$, and $a_j=\Psi(j_1,j_2,s_j,X_j)$. For $B\in\mathbb C[a]=\mathbb C[a_1,\dots,a_4]$ put $B^*=B\circ\Psi\in\mathbb C[u_1,u_2,s,w]$. The map $B\mapsto B^*$ is an isomorphism of rings that preserves the degree, and
$$B^*(j_1,j_2,s_j,X_j)=B(a_j).\tag{4.6}$$
For $\alpha\in\mathbb N_0^4$ let $\mu_\alpha(a)=a^\alpha$. We use the variables $t=(t_1,t_2)=u/N$ and put $t_j=j/N\in[0,1]^2$. Then
$$\mu_\alpha^*(Nt,s,w)=\sum_{\mathsf b\in\mathbb N_0^2,\,|\mathsf b|_1\le|\alpha|_1}c_{\alpha\mathsf b}(s,w)\,t^{\mathsf b},\tag{4.7}$$
where $|\cdot|_1$ is the sum of the components and $c_{\alpha\mathsf b}\in\mathbb R[s,w]$ has degree $\le|\alpha|_1$ and coefficients of modulus $\le CN^{|\alpha|_1}$ (for bounded $|\alpha|_1$).

*The idea.* For every fixed $(s,w)$ the functions (4.7) belong to the space of polynomials of degree $\le|\alpha|_1$ in the *two* variables $t$, while there are many more monomials in *four* variables. So determinants of monomials at many points $a_j$ are small if the $s_j$ lie in a short interval, by Lemma 15Z.

### 4.3 The first hypersurface

Divide $I'$ into at most $2N^\kappa$ intervals of length $\le|I'|N^{-\kappa}$. One of them contains $s_j$ for all $j$ in a set $\mathfrak N_2\subset\mathfrak N_1$ with $|\mathfrak N_2|\ge\frac12N^{-\kappa}|\mathfrak N_1|$. Let
$$n_1=\binom{d_1+4}4,\qquad p_1=\binom{d_1+2}2,\qquad\frac{n_1}{2p_1}=\frac{(d_1+3)(d_1+4)}{24}.$$

*Claim 1: $\det\big(\mu_\alpha(a_{j^{(i)}})\big)_{|\alpha|_1\le d_1,\,i\le n_1}=0$ for all $j^{(1)},\dots,j^{(n_1)}\in\mathfrak N_2$.* By (4.7), (4.2) for $j\in\mathfrak N_1$
$$\mu_\alpha(a_j)=\sum_{|\mathsf b|_1\le d_1}c_{\alpha\mathsf b}(s_j,X_j)\,t_j^{\mathsf b}=\sum_{|\mathsf b|_1\le d_1}c_{\alpha\mathsf b}(s_j,\xi(s_j))\,t_j^{\mathsf b}+O(N^{d_1}\delta).$$
By (4.5) the derivatives of order $r\le n_1$ of $s\mapsto c_{\alpha\mathsf b}(s,\xi(s))$ on $I'$ are $\le CN^{|\alpha|_1}|I'|^{-r}$. By Lemma 15Z with $n_0=n_1$, $p=p_1$, $J=I'$, $\varrho=N^{-\kappa}$ the determinant is
$$\le CN^{\sum|\alpha|_1-\kappa\mathcal G}+CN^{d_1n_1}\delta,\qquad\mathcal G\ge n_1\Big(\frac{(d_1+3)(d_1+4)}{24}-1\Big)\ge\frac{n_1d_1^2}{24}.$$
Here $\sum|\alpha|_1\le d_1n_1$ and $\kappa\mathcal G\ge2d_1n_1$, because $\kappa d_1\ge48$; and $N^{d_1n_1}\delta\le N^{d_1n_1-C_3}\le N^{-1}$. So for large $N$ the determinant is an integer of modulus $<1$. This proves Claim 1.

So the vectors $(\mu_\alpha(a_j))_{|\alpha|_1\le d_1}$, $j\in\mathfrak N_2$, span a proper subspace of $\mathbb Q^{n_1}$, and there is $0\ne\Pi_0\in\mathbb Q[a]$ of degree $\le d_1$ with $\Pi_0(a_j)=0$ for all $j\in\mathfrak N_2$. We may assume $\mathfrak N_2\ne\emptyset$. One of the irreducible factors of $\Pi_0$ over $\mathbb Q$, call it $\Pi_1$, vanishes at $a_j$ for all $j$ in a set $\mathfrak N_3\subset\mathfrak N_2$ with
$$|\mathfrak N_3|\ge\frac{|\mathfrak N_2|}{d_1}\ge\frac{|\mathfrak N_1|}{2d_1N^\kappa}.\tag{4.8}$$
Let $e_1=\deg\Pi_1\in[1,d_1]$. Choose a real constant $c_1\ne0$ such that in
$$f(t;s,w):=c_1\Pi_1^*(Nt,s,w)=\sum_{\gamma\in\mathbb N_0^2,\,|\gamma|_1\le e_1}a_\gamma(s,w)\,t^\gamma,\qquad a_\gamma\in\mathbb R[s,w],\ \deg a_\gamma\le e_1,$$
the largest modulus of all coefficients of all $a_\gamma$ is $1$; let it be attained in $a_{\gamma_0}$. By Lemma 16Z with $B=a_{\gamma_0}$ the set $\mathfrak N_4:=\{j\in\mathfrak N_3:|a_{\gamma_0}(s_j,X_j)|>\delta_1\}$ satisfies
$$|\mathfrak N_3|\le|\mathfrak N_4|+\mathcal D^3.\tag{4.9}$$
By (4.6) $f(t_j;s_j,X_j)=0$ for $j\in\mathfrak N_3$.

### 4.4 The second hypersurface

*Reduction of monomials.* Let $\mathcal P_k$ be the space of real polynomials of degree $\le k$ in $t=(t_1,t_2)$. Let $\mathsf d=\dim\mathcal P_{d_2-e_1}=\binom{d_2-e_1+2}2$. For every $(s,w)$ let $F(s,w)$ be the matrix with the rows $\mathsf b_1$ ($|\mathsf b_1|_1\le d_2-e_1$) and the columns $\mathsf b$ ($|\mathsf b|_1\le d_2$) whose row $\mathsf b_1$ consists of the coefficients of $t^{\mathsf b_1}f(t;s,w)\in\mathcal P_{d_2}$. Its entries are $0$ or one of the $a_\gamma(s,w)$. For a set $\mathcal I$ of $\mathsf d$ columns let $\mathsf m_{\mathcal I}\in\mathbb R[s,w]$ be the corresponding $\mathsf d\times\mathsf d$ minor. It has degree $\le C$ and coefficients $\le C$. *There is $c_3=c_3(\varepsilon)\in(0,1]$ with*
$$\max_{\mathcal I}|\mathsf m_{\mathcal I}(s,w)|\ge c_3\max_\gamma|a_\gamma(s,w)|^{\mathsf d} .$$
Indeed, both sides are homogeneous of degree $\mathsf d$ in the vector $(a_\gamma)_\gamma$; if $\max_\gamma|a_\gamma|=1$, then multiplication by $f\ne0$ is injective, so $F$ has rank $\mathsf d$ and the left side is positive; and it is a continuous function on the compact set $\{\max_\gamma|a_\gamma|=1\}$. (There are at most $d_1$ values of $e_1$.)

For $j\in\mathfrak N_4$ let $\mathcal I_j$ be a set $\mathcal I$ for which $|\mathsf m_{\mathcal I}(s_j,X_j)|$ is maximal. There is a set $\mathcal I$ such that $\mathfrak N_4':=\{j\in\mathfrak N_4:\mathcal I_j=\mathcal I\}$ satisfies $|\mathfrak N_4|\le C|\mathfrak N_4'|$. Fix it, and let $\mathcal I^c$ be the set of the other columns,
$$p_2:=\#\mathcal I^c=\binom{d_2+2}2-\binom{d_2-e_1+2}2=\sum_{i=0}^{e_1-1}(d_2-i+1).$$
For $j\in\mathfrak N_4'$ we have $|\mathsf m_{\mathcal I}(s_j,X_j)|\ge c_3\delta_1^{\mathsf d}$, and $\sum_{\mathsf b}F(s_j,X_j)_{\mathsf b_1\mathsf b}\,t_j^{\mathsf b}=t_j^{\mathsf b_1}f(t_j;s_j,X_j)=0$ for all $\mathsf b_1$. By Cramer's rule
$$t_j^{\mathsf b}=\sum_{\mathsf b'\in\mathcal I^c}r_{\mathsf b\mathsf b'}(s_j,X_j)\,t_j^{\mathsf b'}\quad(\mathsf b\in\mathcal I),\qquad r_{\mathsf b\mathsf b'}=\pm\frac{\mathsf m_{(\mathcal I\setminus\{\mathsf b\})\cup\{\mathsf b'\}}}{\mathsf m_{\mathcal I}},\qquad|r_{\mathsf b\mathsf b'}(s_j,X_j)|\le1 .$$
Inserting this into (4.7) we get for $|\alpha|_1\le d_2$ and $j\in\mathfrak N_4'$
$$\mu_\alpha(a_j)=\sum_{\mathsf b'\in\mathcal I^c}\Big(c_{\alpha\mathsf b'}+\sum_{\mathsf b\in\mathcal I}c_{\alpha\mathsf b}\,r_{\mathsf b\mathsf b'}\Big)(s_j,X_j)\;t_j^{\mathsf b'} .\tag{4.10}$$

*Replacing $X_j$ by $\xi(s_j)$.* The values of $\mathsf m_{\mathcal I}$ and of the other minors at $(s_j,X_j)$ and at $(s_j,\xi(s_j))$ differ by at most $C\delta$. As $C_3\ge\mathsf d+1$, we have $C\delta\le\frac12c_3\delta_1^{\mathsf d}$, so $|\mathsf m_{\mathcal I}(s_j,\xi(s_j))|\ge\frac12c_3\delta_1^{\mathsf d}$, and
$$|r_{\mathsf b\mathsf b'}(s_j,\xi(s_j))-r_{\mathsf b\mathsf b'}(s_j,X_j)|\le C\delta\delta_1^{-\mathsf d}\le CN^{-C_3}\qquad(j\in\mathfrak N_4').\tag{4.11}$$
Hence the functions $\phi_{\mathsf b\mathsf b'}(s):=r_{\mathsf b\mathsf b'}(s,\xi(s))$ satisfy $|\phi_{\mathsf b\mathsf b'}(s_j)|\le2$ for $j\in\mathfrak N_4'$. We may assume $\mathfrak N_4'\ne\emptyset$; so $\mathsf m_{\mathcal I}(s,\xi(s))\not\equiv0$ on $I'$. Apply Lemma 14b to $\xi$, $P_0$, $I'$ and the functions $\phi_{\mathsf b\mathsf b'}$, with $\bar r=\bar n$, $B_0=2$ and the same $t_0$. There are at most $C\mathcal D^2\log N$ intervals $J$, and by (4.4) $s_j\in I'_{exc}$ for at most $C\mathcal D^2$ of the $j\in\mathfrak N_4'$. So there is an interval $J\subset I'$, $|J|\ge t_0/4$, such that $\mathfrak N_5:=\{j\in\mathfrak N_4':s_j\in J\}$ satisfies
$$|\mathfrak N_4|\le\mathcal D^3(1+|\mathfrak N_5|),\tag{4.12}$$
and
$$|\phi_{\mathsf b\mathsf b'}^{(k)}|\le C|J|^{-k},\qquad|\xi^{(k)}|\le C|J|^{-k}\qquad\text{on }J\quad(0\le k\le\bar n).\tag{4.13}$$
(If there are no intervals $J$, then $|\mathfrak N_4|\le C\mathcal D^2$, and (4.12) holds with $\mathfrak N_5=\emptyset$; the proof is finished then.) Divide $J$ into at most $2N^\kappa$ intervals of length $\le|J|N^{-\kappa}$; one of them contains $s_j$ for all $j$ in a set $\mathfrak N_6\subset\mathfrak N_5$ with
$$|\mathfrak N_6|\ge\tfrac12N^{-\kappa}|\mathfrak N_5|.\tag{4.14}$$

*The determinants.* The multiples of $\Pi_1$ in the space $\mathbb Q[a]_{\le d_2}$ of polynomials of degree $\le d_2$ form a subspace of dimension $\binom{d_2-e_1+4}4$. Let $\mathcal A$ be a set of multi-indices $\alpha$, $|\alpha|_1\le d_2$, such that the classes of the monomials $\mu_\alpha$, $\alpha\in\mathcal A$, form a basis of the quotient space;
$$n_2:=\#\mathcal A=\binom{d_2+4}4-\binom{d_2-e_1+4}4=\sum_{i=0}^{e_1-1}\binom{d_2-i+3}3\le\bar n .$$
For $m\ge0$ we have $\binom{m+3}3=\frac{(m+3)(m+2)}6(m+1)\ge\frac{m^2}6(m+1)$. As $d_1\le\frac{48}\kappa+1\le\frac12d_2$, all $m=d_2-i$, $i<e_1$, are $\ge\frac12d_2$. So
$$n_2\ge\tfrac{d_2^2}{24}\,p_2.\tag{4.15}$$

*Claim 2: $\det\big(\mu_\alpha(a_{j^{(i)}})\big)_{\alpha\in\mathcal A,\,i\le n_2}=0$ for all $j^{(1)},\dots,j^{(n_2)}\in\mathfrak N_6$.* By (4.10), (4.11) and (4.2) for $j\in\mathfrak N_6$
$$\mu_\alpha(a_j)=\sum_{\mathsf b'\in\mathcal I^c}\mathcal C_{\alpha\mathsf b'}(s_j)\,t_j^{\mathsf b'}+O(N^{d_2-C_3}),\qquad\mathcal C_{\alpha\mathsf b'}(s)=c_{\alpha\mathsf b'}(s,\xi(s))+\sum_{\mathsf b\in\mathcal I}c_{\alpha\mathsf b}(s,\xi(s))\,\phi_{\mathsf b\mathsf b'}(s),$$
and $|\mathcal C_{\alpha\mathsf b'}^{(k)}|\le CN^{|\alpha|_1}|J|^{-k}$ on $J$ for $k\le\bar n$ by (4.13). By Lemma 15Z with $n_0=n_2$, $p=p_2$, $\varrho=N^{-\kappa}$ the determinant is
$$\le CN^{\sum_{\mathcal A}|\alpha|_1-\kappa\mathcal G}+CN^{d_2n_2-C_3},\qquad\mathcal G\ge n_2\Big(\frac{n_2}{2p_2}-1\Big)\ge n_2\Big(\frac{d_2^2}{48}-1\Big)$$
by (4.15). Here $\sum_{\mathcal A}|\alpha|_1\le d_2n_2$, and $\kappa\mathcal G\ge n_2(\frac{100}{48}d_2-1)\ge2d_2n_2$, because $\kappa d_2\ge100$ and $d_2\ge12$; and $d_2n_2-C_3\le-1$. So for large $N$ the determinant is an integer of modulus $<1$. This proves Claim 2.

Hence there is a nonzero linear combination $\Pi_2\in\mathbb Q[a]$ of the monomials $\mu_\alpha$, $\alpha\in\mathcal A$, with $\Pi_2(a_j)=0$ for all $j\in\mathfrak N_6$; $\deg\Pi_2\le d_2$. By the choice of $\mathcal A$, $\Pi_1$ does not divide $\Pi_2$. As $\Pi_1$ is irreducible over $\mathbb Q$, $\Pi_1$ and $\Pi_2$ are coprime in $\mathbb Q[a]$, hence in $\mathbb C[a]$ (a common factor exists if and only if the linear system $\Pi_1U=\Pi_2U_2$, $\deg U_2<\deg\Pi_1$, has a solution with $U_2\ne0$, and this does not depend on the field).

### 4.5 The integer points as functions of $s$

$\Pi_1^*$ and $\Pi_2^*$ are coprime in $\mathbb R[u_1,u_2,s,w]$. For $i\in\{1,2\}$ let $i'=3-i$ and let $R_i\in\mathbb R[u_i,s,w]$ be

* the resultant of $\Pi_1^*,\Pi_2^*$ with respect to $u_{i'}$, if both polynomials have positive degree in $u_{i'}$;
* otherwise one of the two polynomials which does not contain $u_{i'}$.

Then $R_i\ne0$ (Gauss' lemma), $\deg R_i\le2d_1d_2$ (Sylvester's determinant), and $R_i(j_i,s_j,X_j)=0$ for $j\in\mathfrak N_6$ by (4.6). Write
$$R_i(u,s,w)=\sum_{k=0}^ha_{i,k}(s,w)u^k,\qquad\deg a_{i,k}\le h=2d_1d_2\le d,$$
where we multiply $R_i$ by a real constant such that the largest modulus of all coefficients of $a_{i,0},\dots,a_{i,h}$ is $1$; let it be attained in $a_{i,k_i}$. By Lemma 16Z the set $\mathfrak N_7$ of all $j\in\mathfrak N_6$ with $|a_{i,k_i}(s_j,X_j)|>\delta_1$ for $i=1$ and $i=2$ satisfies
$$|\mathfrak N_6|\le|\mathfrak N_7|+2\mathcal D^3.\tag{4.16}$$
Assume $\mathfrak N_7\ne\emptyset$. Let $i\in\{1,2\}$. Then $R_i$ contains the variable $u_i$, since otherwise $a_{i,k_i}=R_i$ would vanish at all points $(s_j,X_j)$, $j\in\mathfrak N_6$. For $j\in\mathfrak N_7$ let $F_j^{(i)}(u)=R_i(u,s_j,\xi(s_j))$. As $R_i(j_i,s_j,X_j)=0$ and $|\partial_wR_i|\le CN^h$ for $0\le u\le N$, $0\le s\le1$, $|w|\le2$, we have $|F_j^{(i)}(j_i)|\le\eta:=N^{h+1}\delta$; and the coefficient of $u^{k_i}$ in $F_j^{(i)}$ is at least $\delta_1-C\delta\ge\frac12\delta_1$ in modulus. Put $\delta_2=N^{-C_6}$.

*There is $u_j^{(i)}\in[j_i,j_i+\delta_2]$ with $|F_j^{(i)}(u_j^{(i)})|=2\eta$.* Otherwise $|F_j^{(i)}|<2\eta$ on $[j_i,j_i+\delta_2]$. Then the coefficients of the polynomial $\vartheta\mapsto F_j^{(i)}(j_i+\delta_2\vartheta)$ of degree $\le h$ are $\le C\eta$ (norms on a finite dimensional space are equivalent), so the coefficients of $F_j^{(i)}$ are
$$\le C\eta\,\delta_2^{-h}(1+N)^h\le CN^{h+1+hC_6+h-C_3}\delta_1<\tfrac12\delta_1,$$
since $C_3\ge2h+2+hC_6$, a contradiction. In the same way $2\eta<\frac12\delta_1$.

Let
$$P^{(i)}=G_+G_-,\qquad G_\pm(s,u)=\operatorname{Res}_w\big(P_0(s,w),\,R_i(u,s,w)\mp2\eta\big)\in\mathbb R[s,u]$$
(if $\deg_wR_i=0$, put $G_\pm=R_i\mp2\eta$). $G_\pm(s_j,u_j^{(i)})=0$ for one of the signs, because $w=\xi(s_j)$ is a common zero. *$G_\pm\not\equiv0$:* $P_0$ is irreducible in $\mathbb R[u,s,w]$ with positive degree in $w$. If $G_\pm\equiv0$, then $P_0$ divides $R_i\mp2\eta$, or $R_i\mp2\eta=0$; in both cases $R_i(u,s,\xi(s))=\pm2\eta$ for all $u\in\mathbb R$, $s\in I'$, so $|a_{i,k}(s,\xi(s))|\le2\eta$ for all $k$ and $s\in I'$, in contradiction to $|a_{i,k_i}(s_j,\xi(s_j))|\ge\frac12\delta_1>2\eta$ for $j\in\mathfrak N_7$. The degree of $P^{(i)}$ is $\le2(\mathcal D+h)^2\le\mathcal D^3$.

Apply Lemma 14 to $P^{(1)}$ (with $u$ in the role of $w$ and $\mathcal D^3$ in the role of $\mathcal D$), $I=J$, $B_0=2N$, the same $t_0$ and $\bar r=\bar n$. By (4.4) $s_j\in I_{exc}$ for at most $C\mathcal D^{15}$ of the $j\in\mathfrak N_7$, and there are at most $C\mathcal D^{15}\log N$ pairs. (We may assume $|J|\ge t_0$, see the remark after (4.4); the same for $J_1$ below.) If there are no pairs, then $|\mathfrak N_7|\le C\mathcal D^{15}$. Otherwise, since $\nu_1(s_j)=u_j^{(1)}$ for the $j$ that belong to a pair $(J_1,\nu_1)$, there is a pair $(J_1,\nu_1)$, $J_1\subset J$, such that $\mathfrak N_8:=\{j\in\mathfrak N_7:s_j\in J_1,|j_1-\nu_1(s_j)|\le\delta_2\}$ satisfies $|\mathfrak N_7|\le\mathcal D^{17}(1+|\mathfrak N_8|)$. Then apply Lemma 14 in the same way to $P^{(2)}$ and $I=J_1$. We obtain a pair $(J_2,\nu_2)$, $J_2\subset J_1$, such that $\mathfrak N_9:=\{j\in\mathfrak N_8:s_j\in J_2,|j_2-\nu_2(s_j)|\le\delta_2\}$ satisfies
$$|\mathfrak N_7|\le\mathcal D^{35}(1+|\mathfrak N_9|).\tag{4.17}$$
(If at one of the two steps there are no pairs, (4.17) holds with $\mathfrak N_9=\emptyset$, and the proof is finished.) On $J_2$ we have, since $J_2\subset J_1\subset J\subset I'$,
$$|\nu_i^{(k)}|\le CN|J_2|^{-k}\ (i=1,2),\qquad|\xi^{(k)}|\le C|J_2|^{-k}\qquad(0\le k\le\bar n).\tag{4.18}$$
Divide $J_2$ into at most $2N^\kappa$ intervals of length $\le|J_2|N^{-\kappa}$; one of them contains $s_j$ for all $j$ in a set $\mathfrak N_{10}\subset\mathfrak N_9$ with
$$|\mathfrak N_{10}|\ge\tfrac12N^{-\kappa}|\mathfrak N_9|.\tag{4.19}$$

### 4.6 The third hypersurface and the end of the proof

We use two standard facts on (closed, not necessarily irreducible) algebraic subsets of $\mathbb C^n$. The degree of an irreducible algebraic set $W$ of dimension $k$ is the number of points in the intersection with a generic affine subspace of dimension $n-k$; the degree of an arbitrary algebraic set is the sum of the degrees of its irreducible components.

* (F1) If $W$ is irreducible and $F\in\mathbb C[a]$ does not vanish identically on $W$, then all irreducible components of $W\cap\{F=0\}$ have dimension $\dim W-1$, and $\deg(W\cap\{F=0\})\le\deg W\cdot\deg F$ (a case of Bezout's theorem; see 11.3).
* (F2) If $\Gamma\subset\mathbb C^4$ is irreducible of dimension $\le1$ and $\pi:\mathbb C^4\to\mathbb C^2$ is linear and surjective, then $\pi(\Gamma)$ is contained in the zero set of a nonzero polynomial of degree $\le\deg\Gamma$.

*Proof of (F2).* If $\pi(\Gamma)$ is a point, take a line through this point ($\deg\Gamma\ge1$). Otherwise $\Gamma$ is a curve and the closure $\Gamma'$ of $\pi(\Gamma)$ is an irreducible plane curve, of degree $D'$ say, and $\Gamma'\setminus\pi(\Gamma)$ is finite. A generic line $\ell\subset\mathbb C^2$ meets $\Gamma'$ in $D'$ different points, all in $\pi(\Gamma)$. $\pi^{-1}(\ell)$ is a hyperplane that does not contain $\Gamma$, so by (F1) it meets $\Gamma$ in at most $\deg\Gamma$ points. Hence $D'\le\deg\Gamma$. $\square$

By (F1), applied to the irreducible components (over $\mathbb C$) of $\{\Pi_1=0\}$, on none of which $\Pi_2$ vanishes identically because $\Pi_1,\Pi_2$ are coprime in $\mathbb C[a]$, the set $\{\Pi_1=\Pi_2=0\}\subset\mathbb C^4$ is a finite union of irreducible algebraic sets of dimension $2$ with sum of degrees $\le d_1d_2$. So there are at most $d_1d_2$ of them, and one of them, $W$, contains $a_j$ for all $j$ in a set $\mathfrak N_{11}\subset\mathfrak N_{10}$ with
$$|\mathfrak N_{11}|\ge\frac{|\mathfrak N_{10}|}{d_1d_2}.\tag{4.20}$$

Let $\mathcal A_3$ be a set of multi-indices $\alpha$, $|\alpha|_1\le d_3$, such that the restrictions $\mu_\alpha|_W$, $\alpha\in\mathcal A_3$, form a basis of the space of the restrictions to $W$ of all polynomials in $\mathbb C[a]$ of degree $\le d_3$. Since $\dim W=2$, two of the four coordinate functions are algebraically independent on $W$, and all monomials of degree $\le d_3$ in these two functions are linearly independent. So
$$n_3:=\#\mathcal A_3\ge\binom{d_3+2}2,\qquad n_3\le\bar n .$$

*Claim 3: $\det\big(\mu_\alpha(a_{j^{(i)}})\big)_{\alpha\in\mathcal A_3,\,i\le n_3}=0$ for all $j^{(1)},\dots,j^{(n_3)}\in\mathfrak N_{11}$.* For $j\in\mathfrak N_{11}$ we have $a_j=\Psi(\nu_1(s_j),\nu_2(s_j),s_j,\xi(s_j))+O(\delta_2+\delta)$. By (4.18) the functions $\mathcal C_\alpha(s)=\mu_\alpha(\Psi(\nu_1(s),\nu_2(s),s,\xi(s)))$ satisfy $|\mathcal C_\alpha^{(k)}|\le CN^{|\alpha|_1}|J_2|^{-k}$ on $J_2$ for $k\le\bar n$. By Lemma 15Z with $p=1$, $n_0=n_3$, $\varrho=N^{-\kappa}$ the determinant is
$$\le CN^{\sum_{\mathcal A_3}|\alpha|_1-\kappa n_3(n_3-1)/2}+CN^{d_3n_3}(\delta_2+\delta).$$
Here $\sum_{\mathcal A_3}|\alpha|_1\le d_3n_3$ and $\kappa\frac{n_3-1}2\ge\frac\kappa4(d_3^2+3d_3)\ge25d_3$, and $N^{d_3n_3}(\delta_2+\delta)\le2N^{d_3n_3-C_6}\le2N^{-1}$. So for large $N$ the determinant is an integer of modulus $<1$. This proves Claim 3.

Hence there is a nonzero linear combination $\Pi_3\in\mathbb Q[a]$ of the monomials $\mu_\alpha$, $\alpha\in\mathcal A_3$, with $\Pi_3(a_j)=0$ for all $j\in\mathfrak N_{11}$, and $\Pi_3$ does not vanish identically on $W$. By (F1) $Y=W\cap\{\Pi_3=0\}$ is a finite union of irreducible algebraic sets of dimension $1$ with sum of degrees $\le d_1d_2d_3$. In the coordinates $(u_1,u_2,s,w)$ (which are affine coordinates on $\mathbb C^4$ by means of $\Psi$) let $\pi(u_1,u_2,s,w)=(s,w)$. By (F2) there is a nonzero polynomial $B_3\in\mathbb C[s,w]$ of degree $\le d_1d_2d_3\le d$ which vanishes on $\pi(\Psi^{-1}(Y))$ ($\Psi$ is an affine isomorphism, so $\Psi^{-1}$ does not change degrees), in particular at the real points $(s_j,X_j)$, $j\in\mathfrak N_{11}$. The polynomials formed by the real parts and by the imaginary parts of the coefficients of $B_3$ vanish at these points too, and one of them is not $0$. By Lemma 16Z, applied to this polynomial divided by a coefficient of maximal modulus,
$$|\mathfrak N_{11}|\le\mathcal D^3 .$$

Now collect (4.20), (4.19), (4.17), (4.16), (4.14), (4.12), (4.9), (4.8), (4.3). For large $N$:
$$|\mathfrak N_{10}|\le\mathcal D^4,\quad|\mathfrak N_9|\le N^\kappa\mathcal D^5,\quad|\mathfrak N_7|\le N^\kappa\mathcal D^{41},\quad|\mathfrak N_6|\le N^\kappa\mathcal D^{42},\quad|\mathfrak N_5|\le N^{2\kappa}\mathcal D^{43},$$
$$|\mathfrak N_4|\le N^{2\kappa}\mathcal D^{47},\quad|\mathfrak N_3|\le N^{2\kappa}\mathcal D^{48},\quad|\mathfrak N_1|\le N^{3\kappa}\mathcal D^{49},\quad|\mathfrak N|\le N^{3\kappa}\mathcal D^{57}\le N^{4\kappa}=N^{\varepsilon'/2},$$
since $\mathcal D$ is polylogarithmic in $N$ and $\kappa=\varepsilon'/8$. (If one of the sets is empty, the estimates for the sets before it are also true.) This proves Proposition KZ. $\square$

*Remarks.* 1. The proof uses that $a_j$ is an affine function of $(j_1,j_2,s_j,X_j)$, that for each coordinate the orbit points are separated by a power of $N$, and nothing else on $\omega_1,\omega_2$. The set $\mathfrak B$ enters through (K1), (K2) and the invariance under $\mathbb Z^2$ only.

2. *The words "$P(s,\cdot)$ is not $0$" in (K1) cannot be omitted* (in [R2, Proposition K] $P\not\equiv0$ is enough). For $\mathfrak B=\{(X,s):s\in s_0+\mathbb Z\}$ and $P=s-s_0$ the rest of (K1) is trivial and (K2) is empty, but for $z=(x,s_0)$ there are $N+1$ visits.

3. *The degree $d$ in (K2) has to grow with $1/\varepsilon$.* Let $\omega_1=\omega_2=\omega:=\sqrt2-1$, $z=0$, $k\ge2$. For $j_2\ge1$ let $s=j_2\omega-l\in[0,1)$ and $\bar s=-j_2(1+\sqrt2)-l$ its conjugate; so $|\bar s+2\sqrt2j_2|\le1$. Then $s^k=p+q\sqrt2$ with $p,q\in\mathbb Z$, $q=(s^k-\bar s^k)/(2\sqrt2)$, and $(-1)^{k+1}q\ge0$. As $\sqrt2=1+\omega$, we have $(-1)^{k+1}s^k\equiv j_1\omega$ modulo $1$ with $j_1=|q|$, and $j_1\le N$ if $j_2\le c_kN^{1/k}$. So the curve $\{((-1)^{k+1}s^k,s):0\le s<1\}$ (modulo $\mathbb Z^2$), which is algebraic of degree $k$, is visited at least $c_kN^{1/k}-1$ times. (These examples were found by an AI agent who checked an earlier version; I checked the identities for $k\le5$, $N\le10^6$ in exact arithmetic.)

## 5. The first scales; Proposition AZ

In this section Proposition KZ is applied to a neighbourhood of a level curve of $v$. Let $C_3,C_4$ be the constants of Proposition KZ and $\eta_1,r_1,C_1$ those of Lemma 13 for $d=2d_2^3$. All of them depend on $v,A,c_\omega,\mathcal K,\varepsilon$ only.

**Lemma 9Z (resonant sites)** [changed: R2, Lemma 9]**.** *There are $C_*\ge1$ and $N_1$ depending on $v,A,c_\omega,\mathcal K,\varepsilon$ only such that*
$$\#\{j\in[0,N]^2:|v(T^jz)-e|\le N^{-C_*}\}\le N^{\varepsilon'/2}\qquad\text{for all }N\ge N_1,\ z\in\mathbb R^2,\ e\in\mathcal K .$$

*Proof.* Put
$$A_2=r_1(A+1),\quad C_*=M\big(C_3(A_2+1)+1\big),\quad\delta_0=N^{-C_*},\quad\delta_1=N^{-A_2},\quad\delta=3M(3C_R\delta_0)^{1/M},$$
$\mathfrak B=\{z\in\mathbb R^2:|v(z)-e|\le\delta_0\}$. Then $\delta=CN^{-C_3(A_2+1)-1}\le(\delta_1/N)^{C_3}$ for large $N$, and $\delta_0\le\delta_1$.

*The polynomial.* There is a real polynomial $p(s,w)$ of degree $\le C\log(1/\delta_0)$ with $|p(s,w)-v(w,s)|\le\delta_0$ for real $|s|\le1$, $|w|\le3$. (Truncate the Fourier series of $v$ at $|n|\le C\log(1/\delta_0)$; the rest is $\le\delta_0/2$ because $|\hat v(n)|\le Ce^{-c|n|}$. Replace the exponentials $e^{2\pi i(n_1w+n_2s)}$, whose arguments are $\le\Theta=C\log(1/\delta_0)$, by their Taylor polynomials of degree $L=C'\log(1/\delta_0)$; for $L\ge e^2\Theta$ the error is $\le\Theta^{L+1}/(L+1)!\le(e\Theta/(L+1))^{L+1}\le e^{-L}$. The result is real, because $\hat v(-n)=\overline{\hat v(n)}$.) Put
$$P(s,w)=(p(s,w)-e)^2-4\delta_0^2 .$$
Its degree is $\le C\log N\le\mathcal D$.

*(K1).* Let $(X,s)\in\mathfrak B\cap[0,1)^2$. Then $|p(s,X)-e|\le2\delta_0$, so $P(s,X)\le0$. By Lemma 8 the $X'\in[X,X+\delta]$ with $|v(X',s)-e|\le3\delta_0$ lie in at most $M$ intervals of length $2(3C_R\delta_0)^{1/M}$ (for large $N$ each zero modulo $1$ gives at most one interval). So there is $X'\in[X,X+\delta]$ with $|v(X',s)-e|>3\delta_0$, and so $P(s,X')>0$. Hence $P(s,\cdot)\ne0$ has a zero in $[X,X+\delta]$.

*(K2).* Let $I'',\xi$ be as in (K2) and suppose that $B$ has degree $\le d$, maximal coefficient $1$, and $|B(s,\xi(s))|\le2\delta_1$ on $I''$. As $P(s,\xi(s))=0$, we have $|p(s,\xi(s))-e|=2\delta_0$ and $|v(\xi(s),s)-e|\le3\delta_0$ on $I''$. Let $\ell=\eta_1t_0/C_4$. Choose $y_0$ with $[y_0,y_0+\ell]\subset I''$ and put $x_0=\xi(y_0)$, $z_0=(x_0,y_0)$, $Q(y,x)=B(y,x)/\|B\|_{z_0}$. As $|z_0|\le3$, $\|B\|_{z_0}\ge c$. For $y\in[y_0,y_0+\ell]$ and $x=\xi(y)$ we have $|y-y_0|\le\eta_1$, $|x-x_0|\le\ell C_4/t_0=\eta_1$, $|v(x,y)-e|\le3\delta_0\le3\delta_1$, $|Q(y,x)|\le C\delta_1$. So Lemma 13 (with $C\delta_1\le1$ in the role of $\delta$, $N$ large) gives $\ell\le C_1(C\delta_1)^{1/r_1}\le CN^{-A-1}$. But $\ell\ge cN^{-A}$. This is a contradiction for large $N$.

So Proposition KZ applies and gives the claim. $\square$

**Lemma 10Z** [changed: R2, Lemma 10; regions]**.** *Let $0<c_0\le\frac1{16M}$ and $a_0=c_0/C_*$; let $b$ be large, $b\le\lambda^{a_0}$, and $\lambda\ge\lambda(v,A,c_\omega,\mathcal K,\varepsilon,c_0)$. Let $z_0\in\mathbb R^2$, $e\in\mathcal K$, and let $V_0$ be the set of all $k\in[0,b)^2$ with $|v(T^kz_0)-e|\le\lambda^{-c_0}$. Then $|V_0|\le b^{\varepsilon'/2}$. Let $z\in\mathbb C^2$ with $|z-z_0|\le\lambda^{-2c_0}$, and for $\Lambda'\in\mathcal R_b$ let $V=V_0\cap\Lambda'$.*

*(a) $|v(T^kz)-e|\ge\frac12\lambda^{-c_0}$ for $k\in[0,b)^2\setminus V_0$, and $\|G_{\Lambda'\setminus V}(z)\|\le4\lambda^{-1+c_0}\le1$.*

*(b) If $V\ne\emptyset$, then the matrix $S$ of Lemma 3Z is $S=\operatorname{diag}(\lambda(v(T^kz)-e))_{k\in V}+K$ with $\|K\|\le5$, and $\varphi=\varphi_{\Lambda'}=\det S$ is holomorphic in $\{|z-z_0|<\lambda^{-2c_0}\}$ and satisfies $|\varphi|\le\lambda^{2|V|}$ there.*

*(c) If $z$ is $(b,\frac14)$-bad, then $\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{b^\beta}$ for some $\Lambda'\in\mathcal R_b$. For every $\Lambda'\in\mathcal R_b$ with $\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{b^\beta}$ (whether $z$ is bad or not) we have $V\ne\emptyset$ and $|\varphi_{\Lambda'}(z)|\le\lambda^{-b^\beta/2}$.*

*Proof.* $\lambda^{-c_0}\le b^{-C_*}$, so Lemma 9Z gives $|V_0|\le b^{\varepsilon'/2}$.

(a) $T^kz-T^kz_0=z-z_0$, so $|v(T^kz)-e|\ge\lambda^{-c_0}-C_v\lambda^{-2c_0}\ge\frac12\lambda^{-c_0}$. The operator $H_{\Lambda'\setminus V}-E$ is a diagonal matrix with entries of modulus $\ge\frac12\lambda^{1-c_0}$ plus a matrix of norm $\le4$. (b) By (a) $G_{\Lambda'\setminus V}$, and so $S$, is holomorphic. $K=R_V\Delta R_V-R_V\Delta G_{\Lambda'\setminus V}\Delta R_V$, $\|K\|\le4+16\cdot4\lambda^{-1+c_0}\le5$; $\|S\|\le\lambda(C_v+e_0)+5\le\lambda^2$.

(c) Suppose $\|G_{\Lambda''}(z)\|_2<\frac18\lambda^{b^\beta}$ for all $\Lambda''\in\mathcal R_b$. Then (G1) holds with $s=\frac14$. Let $\Lambda'\in\mathcal R_b$. $V=V_0\cap\Lambda'$ is contained in at most $b^{\varepsilon'/2}$ $b$-cells; let $U_1,\dots,U_p$ be as in Lemma L′ (with $N=b$). Apply Lemma 2Z with $\Lambda=\Lambda'$, $V$, $U_i$, $D=1$, $\ell=g_b$, $h=2b^\beta$, $\gamma'=1-2c_0$. Condition (i) holds with $Q=\{m\}$ for $m\in\Lambda'\setminus V$: $4|v(T^mz)-e|^{-1}\lambda^{-1}\le8\lambda^{-1+c_0}\le\lambda^{-(1-2c_0)}$. Condition (ii) holds by Lemma L′ and because $4|U_i|\,\|G_{U_i}\|\le\frac12b^2\lambda^{b^\beta}\le\lambda^h$. Here $\vartheta=\frac{2b^\beta}{g_b-1}\le4b^{-2\varepsilon'}$ and $\mathcal S+D+2h\le36b^{\varepsilon'/2}g_b+1+4b^\beta\le Cb^{1-3\varepsilon'}$. So for $|m-n|\ge b/10$ we get $|G_{\Lambda'}(m,n)|\le\lambda^{-(1-2c_0-Cb^{-2\varepsilon'})|m-n|}<\frac14\lambda^{-\gamma_b|m-n|}$, as $1-2c_0\ge\frac78$ and $\gamma_b\le\frac12$. So $z$ is $(b,\frac14)$-good. This proves the first claim. Now let $\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{b^\beta}$; then $\|G_{\Lambda'}(z)\|\ge\lambda^{b^\beta}/(8b)$, so $V\ne\emptyset$ by (a), and Lemma 3Z(d) with $g=1$, $s_0\le\lambda^2$ gives $|\varphi|\le50\,b\,\lambda^{2b^{\varepsilon'/2}}\,8b\,\lambda^{-b^\beta}\le\lambda^{-b^\beta/2}$, as $b$ is large. $\square$

**Proof of Proposition AZ** [changed: R2, Section 5]**.** Let $c_0=\frac1{16M}$, $a_0=c_0/C_*$, $a'=a_0/2$, $N\le\lambda^{a'}$, $N$ and $\lambda$ large; then $2N\le\lambda^{a_0}$, i.e. $\lambda^{-c_0}\le(2N)^{-C_*}$.

*C(N).* Let $D=D(N)$. If $|v(T^kz)-e|>\lambda^{-c_0}$ for all $k$ in a box $w+[0,D)^2$, then this box is $(D,1)$-good: for $\Lambda'\in\mathcal R_D$ the Neumann series gives $|G_{w+\Lambda'}(m,n)|\le(4\lambda^{-1+c_0})^{|m-n|+1}$ (the diagonal part has entries of modulus $\ge\lambda^{1-c_0}$, there are at most $4^k$ paths with $k$ steps from $m$ to $n$, and none if $k<|m-n|$), and $4\lambda^{-1+c_0}\le\lambda^{-3/4}$; so also $\|G_{w+\Lambda'}\|_2\le D^2\lambda^{-3/4}<\lambda^{D^\beta}$. So every bad box $j+[0,D)^2$, $j\in[0,N]^2$, contains one of the sites $k\in[0,2N]^2$ with $|v(T^kz)-e|\le\lambda^{-c_0}$. By Lemma 9Z there are at most $(2N)^{\varepsilon'/2}$ such sites, and each of them lies in $D^2$ boxes. So there are at most $D(N)^2(2N)^{\varepsilon'/2}\le N^{\varepsilon'}$ such $j$.

*LDT(N).* Fix $(x_0,y)\in\mathbb R^2$ and apply Lemma 10Z with $b=N$, $z_0=(x_0,y)$ and points $(x,y)$ with the same $y$. Let $\varrho=C_R^{1/M}\lambda^{-4c_0}$. For $k\in V_0$ the $x$ near $x_0$ for which $x+k_1\omega_1$ has distance $<\varrho$ from a zero of $v(\cdot,y+k_2\omega_2)-e$ lie in at most $M$ discs of radius $\varrho$. These at most $MN^{\varepsilon'/2}$ discs do not cover $\{|x-x_0|\le\lambda^{-3c_0}\}$, since $MN^{\varepsilon'/2}\varrho^2<\lambda^{-6c_0}$ (as $N\le\lambda^{c_0}$). So there is $x_1$ with $|x_1-x_0|\le\lambda^{-3c_0}$ and, by Lemma 8, $|v(T^k(x_1,y))-e|\ge\lambda^{-4Mc_0}=\lambda^{-1/4}$ for all $k\in V_0$. For every $\Lambda'\in\mathcal R_N$ with $V\ne\emptyset$ the smallest singular value of $S$ at $x_1$ is $\ge\lambda^{3/4}-5\ge1$, so $|\varphi_{\Lambda'}(x_1,y)|\ge1$. By Lemma 5, applied to $\varphi_{\Lambda'}(\cdot,y)$ with $w_1=x_1$, $\rho=\frac12\lambda^{-2c_0}$, $K=\lambda^{c_0/2}\ge100$, $a=2N^{\varepsilon'/2}\log\lambda$, $t=\frac12N^\beta\log\lambda>2a$ (the disc $|x-x_1|<\rho$ lies in $|x-x_0|<\lambda^{-2c_0}$), the set of $x$ with $|x-x_1|\le\frac12\lambda^{-2.5c_0}$ and $|\varphi_{\Lambda'}(x,y)|\le\lambda^{-N^\beta/2}$ is covered by at most $\frac{16}{c_0}N^{\varepsilon'/2}$ discs of radius $\le\lambda^{-cN^{\beta-\varepsilon'/2}}$, $c=c_0/64$. The disc $|x-x_1|\le\frac12\lambda^{-2.5c_0}$ contains $\{|x-x_0|\le\rho_N\}$, because $\lambda^{-3c_0}+\rho_N\le\frac12\lambda^{-2.5c_0}$. By Lemma 10Z(c) the $x$ with $|x-x_0|\le\rho_N$ for which $(x,y)$ is $(N,\frac14)$-bad lie in the union of these sets over all $\Lambda'\in\mathcal R_N$. By (1.1) the sum of all radii is $\le2^{N^{8\varepsilon'}}\cdot\frac{16}{c_0}N^{\varepsilon'/2}\lambda^{-cN^{\beta-\varepsilon'/2}}\le\lambda^{-N^\sigma}$, because $8\varepsilon'<\sigma<\beta-\varepsilon'/2$ and $N$ is large. $\square$

## 6. The structure near a real centre; Proposition BZ

**Lemma 11Z** [changed: R2, Lemma 11; regions]**.** *Let $N,\lambda$ be large and suppose that C(N) holds. Let $z_0\in\mathbb R^2$, $e\in\mathcal K$, $D=D(N)$. For every $\Lambda'\in\mathcal R_N$ there is a set $V=V(\Lambda')\subset\Lambda'$ (depending on $z_0,e$), a union of at most $16N^{\varepsilon'}$ small cells (for the pair $(N,D)$, see 1.1), so $|V|\le256N^{\varepsilon'}D^2$, such that the following holds for all $z\in\mathbb C^2$ with $|z-z_0|\le\lambda^{-5D}$.*

*(a) $\|G_{\Lambda'\setminus V}(z)\|\le\lambda^D$. If $V\ne\emptyset$, then $\varphi_{\Lambda'}(z)=\det S$ (Lemma 3Z) is holomorphic in $\{|z-z_0|<\lambda^{-5D}\}$ and $|\varphi_{\Lambda'}|\le\lambda^{2D|V|}$ there.*

*(b) If $z$ is $(N,\frac14)$-bad, then there is $\Lambda'\in\mathcal R_N$ with $\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{N^\beta}$. For every $\Lambda'\in\mathcal R_N$ with $\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{N^\beta}$ (whether $z$ is bad or not) we have $V(\Lambda')\ne\emptyset$ and $|\varphi_{\Lambda'}(z)|\le\lambda^{-N^\beta/2}$.*

*(c) Let $D\le D_2\le\sqrt N$. If all boxes $w+[0,D_2)^2$, $w\in[-D_2,N]^2$, are $(D_2,2)$-good at $z$, then $\|G_{\Lambda'}(z)\|\le\lambda^{D_2}$ and, if $V\ne\emptyset$, $|\varphi_{\Lambda'}(z)|\ge\lambda^{-D_2|V|}$ for every $\Lambda'\in\mathcal R_N$.*

*Proof.* Let $\mathcal J$ be the set of all $j\in[-D,N]^2$ for which $T^jz_0$ is $(D,1)$-bad. As $[-D,N]^2$ is contained in the union of the four sets $w+[0,N]^2$, $w\in\{-D,0\}^2$, C(N), applied at the points $T^wz_0$, gives $|\mathcal J|\le4N^{\varepsilon'}$. Let $V(\Lambda')$ be the union of all small cells which are contained in $\Lambda'$ and meet one of the boxes $j+[0,D)^2$, $j\in\mathcal J$. A box of side $D$ meets at most four small cells, and a small cell has at most $16D^2$ elements. This gives the bounds for $V$. Note that $\Lambda'$ is a union of small cells and that

(6.1) *if $m\in\Lambda'\setminus V$ and $w\in\mathbb Z^2$, $m\in w+[0,D)^2$, then $T^wz$ is $(D,2)$-good.*

Indeed, $w\in[-D,N]^2$; if $T^wz_0$ were $(D,1)$-bad, then $w\in\mathcal J$ and the small cell of $m$ would be contained in $V$. So $T^wz_0$ is $(D,1)$-good, and $|T^wz-T^wz_0|=|z-z_0|\le\lambda^{-5D}$; use Lemma 7Z.

(a) $\Lambda'\setminus V$ is a union of small cells, so it is $2D$-granular. By Lemma L, (6.1) and (3.2) every $m\in\Lambda'\setminus V$ lies in a set $Q$ as required in Lemma 1Z (with $\gamma=\gamma_D$). So $\|G_{\Lambda'\setminus V}(z)\|\le4N^2\lambda^{D^\beta}\le\lambda^D$ by (3.1) and the choice of $D_*$. Hence $S$ is holomorphic in $z$, and by Lemma 3Z(b) $\|S\|\le\lambda(C_v+e_0)+4+16\lambda^D\le\lambda^{2D}$.

(b) Suppose $\|G_{\Lambda''}(z)\|_2<\frac18\lambda^{N^\beta}$ for all $\Lambda''\in\mathcal R_N$. Then (G1) holds with $s=\frac14$. Let $\Lambda'\in\mathcal R_N$. $V=V(\Lambda')$ is contained in at most $16N^{\varepsilon'}$ $N$-cells, because every small cell lies in an $N$-cell. Let $U_1,\dots,U_p$ be as in Lemma L′. We apply Lemma 2Z with $\Lambda=\Lambda'$, $V$, $U_i$, $D$, $\ell=g_N$, $h=2N^\beta$, $\gamma'=\gamma_D-D^{-3/4}$. Condition (i): $\Lambda'$ is $g_N$-granular and $g_N\ge2D$. Let $m\in\Lambda'\setminus V$ and let $Q=\Lambda'\cap(w+[0,D)^2)$ be the set of Lemma L. By (6.1) $T^wz$ is $(D,2)$-good, so (3.3) is condition (i). Condition (ii): $\{m\in\Lambda':\operatorname{dist}(m,V)<D\}$ is contained in the union of the $U_i$, because by construction this union contains all $N$-cells in $\Lambda'$ with distance $\le g_N$ from $V$; the rest is Lemma L′ and $4|U_i|\,\|G_{U_i}\|\le\frac12N^2\lambda^{N^\beta}\le\lambda^h$. Here
$$\vartheta=\frac{2N^\beta}{g_N-D}\le4N^{-2\varepsilon'},\qquad\mathcal S+D+2h\le36\cdot16N^{\varepsilon'}g_N+D+4N^\beta\le CN^{1-3\varepsilon'}.$$
So Lemma 2Z gives for $m,n\in\Lambda'$, $|m-n|\ge N/10$
$$|G_{\Lambda'}(m,n)|\le\lambda^{-(\gamma_D-D^{-3/4}-CN^{-2\varepsilon'})|m-n|}.$$
Since $D=D(N)$ is polylogarithmic in $N$ and $\ge D_*$, $\gamma_D-\gamma_N-D^{-3/4}-CN^{-2\varepsilon'}\ge\frac14D^{-1/2}-D^{-3/4}-CN^{-2\varepsilon'}\ge\frac18D^{-1/2}$ (with another $C$, because $\gamma_N=\frac14+\frac14N^{-1/2}$), and $\frac18D^{-1/2}\frac N{10}>\log_\lambda4$. So (G2) holds with $s=\frac14$, and $z$ is $(N,\frac14)$-good. This proves the first claim.

Now let $\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{N^\beta}$, so $\|G_{\Lambda'}(z)\|\ge\lambda^{N^\beta}/(8N)>50\lambda^{2D}$. By (a) $V\ne\emptyset$. Lemma 3Z(d) with $g\le\lambda^D$ gives $|\varphi_{\Lambda'}|\le50\lambda^{2D}|V|\lambda^{2D|V|}8N\lambda^{-N^\beta}\le\lambda^{-N^\beta/2}$, because $D|V|\le256N^{\varepsilon'}D^3$ and $N$ is large.

(c) By (3.1) $g_N\ge2\sqrt N\ge2D_2$. So every $m\in\Lambda'$ lies in a set $Q=\Lambda'\cap(w+[0,D_2)^2)$ as in Lemma L (at the scale $D_2$), with $w\in[-D_2,N]^2$. By (3.2) and Lemma 1Z $\|G_{\Lambda'}(z)\|\le4N^2\lambda^{D_2^\beta}\le\lambda^{D_2}$; then use Lemma 3Z(c). $\square$

**Lemma 12Z** [changed: R2, Lemma 12]**.** *Let $N,\lambda$ be large, $D=D(N)$, $D_1=D_1(N)$, and suppose that LDT($D_1$) holds. Let $z_0=(x_0,y_0)\in\mathbb R^2$. The set of all $x\in\mathbb C$, $|x-x_0|\le\lambda^{-5D-1}$, for which at least one of the boxes $w+[0,D_1)^2$, $w\in[-D_1,N]^2$, is $(D_1,\frac14)$-bad at $(x,y_0)$ is contained in a union of discs with sum of radii $\le\lambda^{-9D}$.*

*Proof.* $T^w(x,y_0)=(x+w_1\omega_1,y_0+w_2\omega_2)$. So for each $w$ the set in question is a translate of a set as in LDT($D_1$), as long as $|x-x_0|\le\rho_{D_1}$; and $\rho_{D_1}=\lambda^{-5D(D_1)-2}\ge\lambda^{-5D-1}$ since $D(D_1(N))\le D(N)-1$ for large $N$. There are at most $4N^2$ points $w$, so the sum of all radii is $\le4N^2\lambda^{-D_1^\sigma}\le4N^2\lambda^{-10D}\le\lambda^{-9D}$. $\square$

**Proof of Proposition BZ** [changed: R2, Section 6]**.** Let $(x_0,y)\in\mathbb R^2$, $z_0=(x_0,y)$, $D=D(N)$, $D_1=D_1(N)$. By Lemma 12Z, since $\lambda^{-9D}<\lambda^{-5D-3}$, there is $x_1$ with $|x_1-x_0|\le\lambda^{-5D-3}$ such that all boxes $w+[0,D_1)^2$, $w\in[-D_1,N]^2$, are $(D_1,\frac14)$-good at $(x_1,y)$. By Lemma 11Z(c) with $D_2=D_1\le\sqrt N$, $|\varphi_{\Lambda'}(x_1,y)|\ge\lambda^{-D_1|V(\Lambda')|}$ for all $\Lambda'\in\mathcal R_N$ with $V(\Lambda')\ne\emptyset$. Put $H=512N^{\varepsilon'}D^2D_1$; then $\lambda^{-H}\le|\varphi_{\Lambda'}(x_1,y)|$ and $|\varphi_{\Lambda'}(\cdot,y)|\le\lambda^H$ on $|x-x_0|<\lambda^{-5D}$. Apply Lemma 5 to $\varphi_{\Lambda'}(\cdot,y)$ with $w_1=x_1$, $\rho=\frac12\lambda^{-5D}$, $K=\lambda\ge100$, $a=H\log\lambda$, $t=\frac12N^\beta\log\lambda$ ($>2a$, see below): the set of $x$ with $|x-x_1|\le\frac12\lambda^{-5D-1}$ and $|\varphi_{\Lambda'}(x,y)|\le\lambda^{-N^\beta/2}$ is covered by at most $4H$ discs of radius $\le\lambda^{-(\frac12N^\beta-2H)/(4H)}$. For large $N$ we have $H\le\frac1{40}N^{2\varepsilon'}$, because $D$ and $D_1$ are polylogarithmic in $N$; so $(\frac12N^\beta-2H)/(4H)\ge N^{\beta-2\varepsilon'}=N^{\sigma+\varepsilon'}$. The $x$ with $|x-x_0|\le\rho_N=\lambda^{-5D-2}$ satisfy $|x-x_1|\le\frac12\lambda^{-5D-1}$, and by Lemma 11Z(b) those for which $(x,y)$ is $(N,\frac14)$-bad lie in the union of these sets over all $\Lambda'\in\mathcal R_N$. By (1.1) the sum of the radii is $\le2^{N^{8\varepsilon'}}\cdot4H\lambda^{-N^{\sigma+\varepsilon'}}\le\lambda^{-N^\sigma}$ for large $N$, since $8\varepsilon'<\sigma$. $\square$

## 7. The extension lemma: proof of Proposition CZ [changed: R2, Section 7]

Let $q$ be large, $b=b(q)$, $D=D(b)$, $D_1=D_1(b)$, $q'=\Phi(q)=6D_1$, $b'=b(q')$. Since $D,D_1,q',b'$ are polylogarithmic in $q$, we have for large $q$: $q'<q$, $D_*\le b'\le\sqrt b$ (so $g_b\ge2b'$ by (3.1)), and
$$5D+3\le5D_1+2\le q^{1/3},\qquad(6D_1)^{1/3}\le5D.\tag{7.1}$$
(The last inequality holds since $D_1\le(10D)^{40/37}+1$.) Suppose C($b$) and LDT($D_1$) hold and that there is a $q$-datum $(z_0,\mathcal E,Q)$, $z_0=(x_0,y_0)$, at the energy $\lambda e$. We construct a $q'$-datum at the same energy.

**Step 1.** We use Lemma 11Z with $N=b$ and centre $z_0$. All points $(x,y)$ in (D3) satisfy $|z-z_0|\le2\lambda^{-q^{1/3}}\le\lambda^{-5D}$. So by Lemma 11Z(b) each $y\in\mathcal E$ belongs to one of the sets
$$\mathcal E_{\Lambda'}=\{y\in\mathcal E:\exists x\in\mathbb C,\ |x-x_0|\le\lambda^{-q^{1/3}},\ \|G_{\Lambda'}(x,y)\|_2\ge\tfrac18\lambda^{b^\beta},\ |Q(y,x)|\le\lambda^{-q^3}\},\qquad\Lambda'\in\mathcal R_b.$$
They are compact (projections of compact sets, see 3.2), and there are at most $2^{b^{8\varepsilon'}}$ of them, where $b^{8\varepsilon'}\le(2q^6)^{1/15}\le2q^{2/5}$. So for large $q$ there is $\Lambda'$ with $|\mathcal E_{\Lambda'}|\ge2^{-2q^{2/5}}\lambda^{-q}\ge\lambda^{-\frac32q}$. Fix it and put $\mathcal E_1=\mathcal E_{\Lambda'}$, $V=V(\Lambda')$, $\varphi=\varphi_{\Lambda'}$. Then $V\ne\emptyset$.

**Step 2 (zeros of $\varphi$).** Let $\rho'=\frac12\lambda^{-5D}$. In $\{|x-x_0|<\rho',|y-y_0|<\rho'\}$ $\varphi$ is holomorphic and $|\varphi|\le\lambda^{2D|V|}$. The set of radii $r$ for which the circle $|x-x_0|=r$ meets a disc of radius $r'$ has measure $\le2r'$. So by Lemma 12Z (with $N=b$; note $\frac{\rho'}{4\lambda}=\frac18\lambda^{-5D-1}$ and $2\lambda^{-9D}<\frac{\rho'}{8\lambda}$) there is $r_x\in[\frac{\rho'}{8\lambda},\frac{\rho'}{4\lambda}]$ such that all boxes $w+[0,D_1)^2$, $w\in[-D_1,b]^2$, are $(D_1,\frac14)$-good at $(x,y_0)$ whenever $|x-x_0|=r_x$. Put $r_y=\lambda^{-5D_1}$. By Lemma 7Z these boxes are $(D_1,\frac12)$-good at $(x,y)$ for $|x-x_0|=r_x$, $|y-y_0|\le r_y$, $y\in\mathbb C$. As $r_x+r_y\le\lambda^{-5D}$ and $D\le D_1\le\sqrt b$, Lemma 11Z(c) gives
$$|\varphi(x,y)|\ge\lambda^{-D_1|V|}\qquad(|x-x_0|=r_x,\ |y-y_0|\le r_y).\tag{7.2}$$
Therefore the number $n$ of zeros of $\varphi(\cdot,y)$ in $\{|x-x_0|<r_x\}$ (with multiplicity) does not depend on $y$, $|y-y_0|\le r_y$. Let $\zeta_1(y),\dots,\zeta_n(y)$ be these zeros. The power sums $\sum_i(\zeta_i(y)-x_0)^k=\frac1{2\pi i}\oint_{|x-x_0|=r_x}(x-x_0)^k\frac{\partial_x\varphi}{\varphi}dx$ are holomorphic in $y$, and so are all symmetric polynomials of the $\zeta_i(y)$. Jensen's formula in the disc of radius $\rho'/2$ around a point $x_1$ with $|x_1-x_0|=r_x$ gives $n\log\frac{\rho'/2}{2r_x}\le(2D|V|+D_1|V|)\log\lambda$; as $\frac{\rho'}{4r_x}\ge\lambda$ and $2D\le D_1$,
$$n\le2D_1|V|\le512\,b^{\varepsilon'}D^2D_1\le q^{1/4}\tag{7.3}$$
for large $q$, because $b^{\varepsilon'}\le(2q^6)^{1/120}\le2q^{1/20}$. In particular
$$R(y):=\prod_{i=1}^nQ(y,\zeta_i(y))\quad\text{is holomorphic in }|y-y_0|<r_y,\qquad|R(y)|\le c_d^{\,n},\ c_d=(d+1)^2 .$$

**Step 3 ($R$ is small on $\mathcal E_1$).** Let $y\in\mathcal E_1$ and let $x$ be as in the definition of $\mathcal E_{\Lambda'}$. By (7.1), and as $D_1\ge10D$, $|x-x_0|<r_x$ and $|y-y_0|<r_y$. By Lemma 11Z(b) $|\varphi(x,y)|\le\lambda^{-b^\beta/2}$. Let $B(\cdot)$ be the Blaschke product of the disc $|x-x_0|<r_x$ with the zeros $\zeta_i(y)$. $\varphi(\cdot,y)/B$ has no zeros in the disc and modulus $\ge\lambda^{-D_1|V|}$ on the circle, hence also in the disc. So
$$\lambda^{-b^\beta/2}\ge|\varphi(x,y)|\ge\lambda^{-D_1|V|}\prod_{i=1}^n\frac{|x-\zeta_i(y)|}{2r_x}.$$
Consequently $n\ge1$ and there is $i$ with $|x-\zeta_i(y)|\le2r_x\lambda^{-(b^\beta/2-D_1|V|)/n}\le\lambda^{-b^\beta/(4n)}\le\lambda^{-q^4}$, since $b^\beta\ge q^{5.7}$. Then $|Q(y,\zeta_i(y))|\le\lambda^{-q^3}+C\lambda^{-q^4}$ and, by (7.3),
$$|R(y)|\le c_d^{\,n}(1+C)\lambda^{-q^3}\le\lambda^{-q^3/2}\qquad(y\in\mathcal E_1).$$

**Step 4 (extension).** *Claim: $|R(y)|\le\lambda^{-q^2/20}$ for all $y\in\mathbb C$ with $|y-y_0|\le\frac{r_y}{4\lambda}$.* Suppose $|R(y_1)|>\lambda^{-q^2/20}$ for such a $y_1$. Apply Lemma 5 to $R$ with $w_1=y_1$, $\rho=r_y/2$, $K=\lambda$, $a=\frac{q^2}{20}\log\lambda$ (note $c_d^{\,n}\le\lambda^{q^2/20}$), $t=\frac{q^3}2\log\lambda>2a$. The set $\mathcal E_1$ is contained in $\{|y-y_1|\le\frac{r_y}{2\lambda}\}$ by (7.1). So it is covered by at most $\frac{q^2}5$ discs of radius $\le\lambda^{-(\frac{q^3}2-\frac{q^2}{10})/(\frac{q^2}5)}=\lambda^{-\frac52q+\frac12}$, and $|\mathcal E_1|\le\frac{2q^2}5\lambda^{-\frac52q+\frac12}<\lambda^{-\frac32q}$ for large $q$, a contradiction.

**Step 5 (descent to a smaller box).** Let $J=\{y\in\mathbb R:|y-y_0|\le\frac{r_y}{4\lambda}\}$. For $y\in J$ there is $i$ with $|Q(y,\zeta_i(y))|\le\lambda^{-q^2/(20n)}\le\lambda^{-q^{3/2}}$. Since $\varphi(\zeta_i(y),y)=0$, $E\in\operatorname{spec}H_{\Lambda'}(\zeta_i(y),y)$ by Lemma 3Z(a). $\Lambda'$ is $g_b$-granular and $g_b\ge2b'$. So by Lemma L (at the scale $b'$), (3.2) and Lemma 1Z not all boxes $w+[0,b')^2$, $w\in[-b',b]^2$, are $(b',2)$-good at $(\zeta_i(y),y)$. So $J$ is the union of the at most $4b^2$ compact sets
$$J_w=\{y\in J:\exists x\in\mathbb C,\ |x-x_0|\le r_x,\ |Q(y,x)|\le\lambda^{-q^{3/2}},\ T^w(x,y)\text{ is }(b',\tfrac14)\text{-bad}\},\quad w\in[-b',b]^2,$$
and there is $w$ with $|J_w|\ge|J|/(4b^2)$.

**Step 6 (the new datum).** Let $z_0'=(x_0',y_0')=T^wz_0\in\mathbb R^2$, $\mathcal E'=J_w+w_2\omega_2$, and $Q'(y',x')=Q(y'-w_2\omega_2,x'-w_1\omega_1)$. As $T^w$ is a translation, $Q'(y_0'+Y,x_0'+X)=Q(y_0+Y,x_0+X)$, so $\|Q'\|_{z_0'}=\|Q\|_{z_0}=1$, and (D1) holds for $Q'$. We have $|\mathcal E'|\ge\frac{r_y}{8\lambda b^2}\ge\lambda^{-6D_1}=\lambda^{-q'}$ by (3.1), and for $y'\in\mathcal E'$ by (7.1) $|y'-y_0'|\le r_y\le\lambda^{-q'^{1/3}}$; this is (D2). If $y'=y+w_2\omega_2\in\mathcal E'$, take $x$ from the definition of $J_w$ and $x'=x+w_1\omega_1$. Then $(x',y')=T^w(x,y)$ is $(b(q'),\frac14)$-bad, $|x'-x_0'|=|x-x_0|\le r_x\le\lambda^{-5D}\le\lambda^{-q'^{1/3}}$ by (7.1), and $|Q'(y',x')|=|Q(y,x)|\le\lambda^{-q^{3/2}}\le\lambda^{-q'^3}$ for large $q$, because $q'$ is polylogarithmic in $q$. So $(z_0',\mathcal E',Q')$ is a $q'$-datum. This contradicts P($q'$) and proves Proposition CZ. $\square$

## 8. The base lemma: proof of Proposition DZ [changed: R2, Section 8]

In this section $q$ stays in a bounded interval $[q_D,q_{\max}]$, so $b=b(q)$ is bounded, and $\lambda\to\infty$. "$\lambda$ large" means here: larger than a constant that depends on $v,A,c_\omega,\mathcal K,\varepsilon$ **and** $q_{\max}$. All constants $C,c$ are independent of $q_{\max}$. In particular $2^{b^2}\le\lambda^{c_0}$ for any constant $c_0>0$ fixed below.

Let $\eta_1,r_1,C_1$ be the constants of Lemma 13 for $d=2d_2^3$, and $c_0=\frac1{20Mr_1}$. So
$$c_0\le\tfrac1{16M},\qquad5Mc_0\le\tfrac14,\qquad8Mc_0\le\tfrac1{2r_1}.\tag{8.1}$$
Let $q\in[q_D,q_{\max}]$, $b=b(q)$, and suppose that $(z_0,\mathcal E,Q)$, $z_0=(x_0,y_0)$, is a $q$-datum at the energy $\lambda e$, $e\in\mathcal K$. We derive a contradiction if $q_D$ is large (depending on $v,A,c_\omega,\mathcal K,\varepsilon$) and $\lambda$ is large.

**Step 1.** We apply Lemma 10Z with $z_0$, $b$, $c_0$ (if $q_D$ is large, then $b\ge b(q_D)$ is as large as Lemma 10Z requires, and $b\le\lambda^{a_0}$ for large $\lambda$). The points $z=(x,y)$ in (D3) satisfy $|z-z_0|\le2\lambda^{-q^{1/3}}\le\lambda^{-2c_0}$. As in Section 7, Step 1, but with Lemma 10Z(c) in place of Lemma 11Z(b), there are $\Lambda'\in\mathcal R_b$ with $V=V_0\cap\Lambda'\ne\emptyset$, and a compact set $\mathcal E_1\subset\mathcal E$ with $|\mathcal E_1|\ge|\mathcal R_b|^{-1}\lambda^{-q}\ge\lambda^{-q-1}$ such that for every $y\in\mathcal E_1$ there is $x$ with $|x-x_0|\le\lambda^{-q^{1/3}}$, $|\varphi(x,y)|\le\lambda^{-b^\beta/2}$ and $|Q(y,x)|\le\lambda^{-q^3}$; here $\varphi=\varphi_{\Lambda'}$ is as in Lemma 10Z(b), and $|V|\le b^{\varepsilon'/2}$.

**Step 2 (the circle).** For $k\in V$ the $x$ near $x_0$ for which $x+k_1\omega_1$ has distance $<\lambda^{-4c_0}$ from a zero of $v(\cdot,y_0+k_2\omega_2)-e$ lie in at most $M$ discs of radius $\lambda^{-4c_0}$ (Lemma 8). There are at most $Mb^2$ such discs, and the circles around $x_0$ meeting them have radii in a set of measure $\le2Mb^2\lambda^{-4c_0}<\frac12\lambda^{-3c_0}$; so there is $r_x\in[\frac12\lambda^{-3c_0},\lambda^{-3c_0}]$ such that the circle $|x-x_0|=r_x$ meets none of them (as $r_x<\frac12$, the disc $|x-x_0|\le r_x$ is embedded in $\mathbb C/\mathbb Z$). Put $r_y=\lambda^{-5Mc_0}$. All $z=(x,y)\in\mathbb C^2$ with $|x-x_0|\le r_x$, $|y-y_0|\le r_y$ satisfy $|z-z_0|<\lambda^{-2c_0}$, so Lemma 10Z applies. For $|x-x_0|=r_x$, $|y-y_0|\le r_y$ and $k\in V$ Lemma 8, applied at $T^k(x,y_0)$, gives
$$|v(T^k(x,y))-e|\ge C_R^{-1}\lambda^{-4Mc_0}-C_v\lambda^{-5Mc_0}\ge\lambda^{-5Mc_0}\ge\lambda^{-1/4}.$$
So for $0\le\theta\le1$ the matrix $\operatorname{diag}(\lambda(v(T^k(x,y))-e))_{k\in V}+\theta K$ has smallest singular value $\ge\lambda^{3/4}-5\ge1$. Hence $|\varphi|\ge1$ for $|x-x_0|=r_x$, $|y-y_0|\le r_y$; the number $n$ of zeros of $\varphi(\cdot,y)$ in $|x-x_0|<r_x$ does not depend on $y$, and it is the same as for $\theta=0$, $y=y_0$:
$$n=\sum_{k\in V}\#\{|x-x_0|<r_x:v(x+k_1\omega_1,y_0+k_2\omega_2)=e\}\le M|V|\le Mb^{\varepsilon'/2}\le q^{1/4}\tag{8.2}$$
(with multiplicity; $b^{\varepsilon'/2}\le(2q^6)^{1/240}$ and $q_D$ is large). Let $\zeta_1(y),\dots,\zeta_n(y)$ be the zeros of $\varphi(\cdot,y)$ in $|x-x_0|<r_x$. As in Section 7, $R(y)=\prod_{i\le n}Q(y,\zeta_i(y))$ is holomorphic in $|y-y_0|<r_y$, and $|R|\le(d+1)^{2n}\le\lambda$.

**Step 3 ($R$ is small on $\mathcal E_1$).** Let $y\in\mathcal E_1$ and $x$ as in Step 1; $|x-x_0|<r_x$, $|y-y_0|<r_y$. As in Section 7, Step 3 (now $|\varphi|\ge1$ on the circle), $\lambda^{-b^\beta/2}\ge\prod_i\frac{|x-\zeta_i(y)|}{2r_x}$. So $n\ge1$ and $|x-\zeta_i(y)|\le\lambda^{-b^\beta/(2n)}\le\lambda^{-q^4}$ for some $i$, as $b^\beta\ge q^{5.7}$. Hence $|R(y)|\le(d+1)^{2n}(1+C)\lambda^{-q^3}\le\lambda^{-q^3/2}$ on $\mathcal E_1$.

**Step 4 (extension).** *Claim: $|R(y)|\le\lambda^{-q}$ for $y\in\mathbb C$, $|y-y_0|\le\frac14r_y\lambda^{-c_0}$.* Suppose $|R(y_1)|>\lambda^{-q}$ for such a $y_1$. Apply Lemma 5 to $R$ with $w_1=y_1$, $\rho=r_y/2$, $K=\lambda^{c_0}\ge100$, $a=q\log\lambda$, $t=\frac12q^3\log\lambda>2a$. By (D2) $\mathcal E_1$ lies in $\{|y-y_0|\le\lambda^{-q^{1/3}}\}\subset\{|y-y_1|\le\frac12r_y\lambda^{-c_0}\}$, because $5Mc_0+c_0<1<q^{1/3}$. So
$$\lambda^{-q-1}\le|\mathcal E_1|\le\frac{8q}{c_0}\lambda^{-(\frac12q^3-2q)\frac{c_0}{4q}}=\frac{8q}{c_0}\lambda^{-(\frac{q^2}8-\frac12)c_0} .$$
If $q_D$ is large, then $(\frac{q^2}8-\frac12)c_0\ge3q$ for all $q\ge q_D$, and this is a contradiction for large $\lambda$.

**Step 5 (a level curve of $v$ would be almost algebraic).** Let $I_0=\{y\in\mathbb R:|y-y_0|\le\frac14r_y\lambda^{-c_0}\}$; $|I_0|\ge\lambda^{-7Mc_0}$. By the claim $n\ge1$ (for $n=0$ we would have $R\equiv1$), by (8.2) $n\le q^{1/4}$, and for every $y\in I_0$ there is $x$ (one of the $\zeta_i(y)$) with
$$|x-x_0|\le r_x,\qquad\varphi(x,y)=0,\qquad|Q(y,x)|\le\lambda^{-q/n}\le\lambda^{-2}.$$
As $\varphi(x,y)=0$, the matrix $S$ is singular, so by Lemma 10Z(b) $\lambda|v(T^k(x,y))-e|\le\|K\|\le5$ for some $k\in V$. So $I_0$ is the union of the at most $b^2$ compact sets
$$I_{0,k}=\{y\in I_0:\exists x\in\mathbb C,\ |x-x_0|\le r_x,\ |Q(y,x)|\le\lambda^{-2},\ |v(T^k(x,y))-e|\le5/\lambda\},\quad k\in V,$$
and there is $k$ with $|I_{0,k}|\ge|I_0|/b^2\ge\lambda^{-8Mc_0}$. Fix it, and let $z_0'=(x_0',y_0')=T^kz_0$ and $Q'(y',x')=Q(y'-k_2\omega_2,x'-k_1\omega_1)$ as in Section 7, Step 6; so $\deg Q'\le d$, $\|Q'\|_{z_0'}=1$. For $y\in I_{0,k}$, $x$ as in the definition and $(x',y')=T^k(x,y)$ we have
$$|y'-y_0'|\le r_y\le\eta_1,\quad|x'-x_0'|\le r_x\le\eta_1,\quad|v(x',y')-e|\le\tfrac5\lambda,\quad|Q'(y',x')|\le\lambda^{-2}\le\tfrac5\lambda .$$
By Lemma 13 with $\delta=5/\lambda$
$$\lambda^{-8Mc_0}\le|I_{0,k}|\le C_1(5/\lambda)^{1/r_1}.$$
By (8.1) $\lambda^{-8Mc_0}\ge\lambda^{-1/(2r_1)}$. This is a contradiction for large $\lambda$. So there is no $q$-datum, and Proposition DZ is proved. $\square$

## 9. The other scales: proof of Proposition EZ [changed: R2, Section 9]

Let $N,\lambda$ be large, $N\ge\lambda^{a'}$, $q=q(N)=2A_1\log N$, $D=D(N)=b(q)$, and assume LDT(D) and P(q). Then
$$\log\lambda\le\tfrac1{a'}\log N,\qquad N\le\lambda^q,\qquad D^\sigma\ge q^{6\sigma}\ge q^{5.5}.\tag{9.1}$$
Let $e\in\mathcal K$. *We apply Proposition KZ separately for every $\Lambda''\in\mathcal R_D$*, with
$$\mathfrak B=\mathfrak B_{\Lambda''}=\{z\in\mathbb R^2:z\text{ is not }(D,1)\text{-good for }\Lambda''\},\qquad\delta=\lambda^{-\frac12D^\sigma},\qquad\delta_1=\lambda^{-2q^3}.$$
$\mathfrak B$ is invariant under $\mathbb Z^2$. By (9.1) $(\delta_1/N)^{C_3}\ge\lambda^{-C_3(2q^3+q)}\ge\delta$. We may assume $\omega_1,\omega_2\in[0,1)$ (adding integers to $\omega_1,\omega_2$ does not change $v\circ T^k$).

*Polynomial approximation.* Since $v$ is analytic, $|\hat v(n)|\le Ce^{-c|n|}$, $n\in\mathbb Z^2$. Truncate the Fourier series of $v$ at $|n|\le C_2D\log\lambda$ and replace the exponentials $e^{2\pi i(n_1t+n_2t')}$ by Taylor polynomials of degree $\lceil C_2'D^2\log\lambda\rceil$ in $n_1t+n_2t'$. For suitable constants $C_2,C_2'$ this gives a real polynomial $\tilde v$ of degree $\le CD^2\log\lambda$ with $|\tilde v(t,t')-v(t,t')|\le\lambda^{-10D}$ for real $|t|,|t'|\le D+2$: the omitted terms of the series are $\le C\lambda^{-cC_2D}$, the arguments of the exponentials are $\le\Theta:=CD^2\log\lambda$, and the error of the Taylor polynomials was estimated in the proof of Lemma 9Z. For $|s|\le1$, $|X|\le2$, $k\in[0,D)^2$ we have $|X+k_1\omega_1|\le D+2$ and $|s+k_2\omega_2|\le D+2$.

The conditions that $(X,s)$ is $(D,\frac12)$-good for $\Lambda''$, for the potential $\tilde v$, are finitely many inequalities $P_i(s,X)>0$ with real polynomials $P_i$: with $\mathsf M=\lambda\operatorname{diag}(\tilde v(X+k_1\omega_1,\,s+k_2\omega_2))_{k\in\Lambda''}+R_{\Lambda''}\Delta R_{\Lambda''}-E$ they are
$$\tfrac14\lambda^{2D^\beta}(\det\mathsf M)^2-\|\operatorname{adj}\mathsf M\|_2^2>0,\qquad\tfrac14\lambda^{-2\gamma_D|m-n|}(\det\mathsf M)^2-(\operatorname{adj}\mathsf M)_{mn}^2>0$$
for $m,n\in\Lambda''$, $|m-n|\ge D/10$. (If $\det\mathsf M=0$, the first inequality fails.) There are at most $1+D^4$ of them, of degree $\le CD^4\log\lambda$. Let $P=\prod_iP_i$. By (9.1) $\deg P\le CD^8\log\lambda\le C(\log N)^{49}\le\mathcal D=\lceil(\log N)^{60}\rceil$. By Lemma 7Z, for $|s|\le1$, $|X|\le2$:
$$\begin{aligned}&(X,s)\in\mathfrak B_{\Lambda''}\ \Rightarrow\ P_i(s,X)\le0\text{ for some }i;\\&P_i(s,X)\le0\text{ for some }i\ \Rightarrow\ (X,s)\text{ is }(D,\tfrac14)\text{-bad}.\end{aligned}\tag{9.2}$$
By LDT(D), covering $[-2,2]$ by at most $4\rho_D^{-1}$ discs of radius $\rho_D$ with real centres, for every real $s$
$$|\{X\in[-2,2]:(X,s)\text{ is }(D,\tfrac14)\text{-bad}\}|\le4\lambda^{5D(D)+2}\cdot2\lambda^{-D^\sigma}<\delta,\tag{9.3}$$
where $D(D)$ is the function $D(\cdot)$ of 3.1 at the integer $D$; it is polylogarithmic in $D$, so $5D(D)+2+\log_\lambda8<\frac12D^\sigma$.

*(K1).* Let $(X,s)\in\mathfrak B_{\Lambda''}\cap[0,1)^2$. By (9.2) $P_i(s,X)\le0$ for some $i$. By (9.3) and (9.2) there is $X'\in[X,X+\delta]$ with $P_{i'}(s,X')>0$ for all $i'$. So $P(s,\cdot)\ne0$, and $P_i(s,\cdot)$, hence $P(s,\cdot)$, has a zero in $[X,X+\delta]$.

*(K2).* Let $I'',\xi$ be as in (K2) and suppose that $B$ has degree $\le d$, maximal coefficient $1$, and $|B(s,\xi(s))|\le2\delta_1$ on $I''$. For every $s\in I''$ we have $P(s,\xi(s))=0$, so by (9.2) $(\xi(s),s)$ is $(D,\frac14)$-bad. Let $\ell_1=N^{-2A-2}\lambda^{-q^{1/3}}$; for $N$ large $\ell_1\le t_0$. Take $y_0$ with $\mathcal E:=[y_0,y_0+\ell_1]\subset I''$, $x_0=\xi(y_0)$, $z_0=(x_0,y_0)$ and $Q(y,x)=B(y,x)/\|B\|_{z_0}$. We claim that $(z_0,\mathcal E,Q)$ is a $q$-datum. (D1) is clear; moreover $\|B\|_{z_0}\ge c$, because $|z_0|\le3$. (D2): $\ell_1\le\lambda^{-q^{1/3}}$, and $\ell_1\ge\lambda^{-(2A+2)\log N-q^{1/3}}\ge\lambda^{-q}$, because $(2A+2)\log N\le\frac q2$ ($A_1=2A+4$, $\lambda\ge e$) and $q^{1/3}\le\frac q2$. (D3): let $y\in\mathcal E$ and $x=\xi(y)$. Then $(x,y)$ is $(b(q),\frac14)$-bad; $|x-x_0|\le\ell_1C_4/t_0\le\lambda^{-q^{1/3}}$; and $|Q(y,x)|\le C\delta_1\le\lambda^{-q^3}$. This contradicts P(q).

So Proposition KZ applies: $\#\{j\in[0,N]^2:T^jz\in\mathfrak B_{\Lambda''}\}\le N^{\varepsilon'/2}$ for all $z\in\mathbb R^2$ and all $\Lambda''\in\mathcal R_D$. A point is $(D,1)$-bad if and only if it lies in one of the sets $\mathfrak B_{\Lambda''}$. By (1.1) and $D^{8\varepsilon'}\le(2q^6)^{1/15}\le C(\log N)^{2/5}$
$$\#\{j\in[0,N]^2:T^jz\text{ is }(D,1)\text{-bad}\}\le2^{D^{8\varepsilon'}}N^{\varepsilon'/2}\le N^{\varepsilon'}$$
for large $N$. This is C(N). $\square$

## 10. End of the proof of Theorems 1Z and 2Z

### 10.1 The induction

**Proposition FZ** [unchanged: R2, 10.1]**.** *There are $N_0,\lambda_0$ depending on $v,A,c_\omega,\mathcal K,\varepsilon$ only such that C(N) and LDT(N) hold for all $N\ge N_0$ and $\lambda\ge\lambda_0$.*

*Proof.* Let $N_0$ be larger than the thresholds for $N$ in Propositions AZ, BZ, EZ. Choose $q_*\ge q_D$ so large that Proposition CZ holds for all $q\ge q_*$ and that
$$D_1(b(q_*))\ge N_0,\qquad\Phi(q_*)\ge q_D .$$
Take $\lambda_0\ge\lambda_D(q_*)$ so large that Propositions AZ, BZ, CZ, EZ apply for $\lambda\ge\lambda_0$, and that for $N>\lambda_0^{a'}$ we have $q(N)\ge q_*$, $D(N)<N$ and $D_1(N)<N$. For $q\ge q_*$ we have $D_1(b(q))\le\Phi(q)<q\le b(q)$. So for $N>\lambda_0^{a'}$ we have $N>D(N)=b(q(N))\ge b(q_*)\ge D_1(b(q_*))\ge N_0$; in particular $\lambda_0^{a'}\ge N_0$. Let $\lambda\ge\lambda_0$. We prove C(N) and LDT(N) by induction on $N\ge N_0$. For $N\le\lambda^{a'}$ this is Proposition AZ. Let $N>\lambda^{a'}$ and suppose C($N'$), LDT($N'$) for all $N_0\le N'<N$.

*P(q(N)) holds.* Put $q_0=q(N)\ge q_*$ and $q_{i+1}=\Phi(q_i)$ as long as $q_i\ge q_*$. As $\Phi(q)<q$ and $\Phi$ has integer values, there is a first index $i_*\ge1$ with $q_{i_*}<q_*$, and $q_{i_*}=\Phi(q_{i_*-1})\ge\Phi(q_*)\ge q_D$. So P($q_{i_*}$) holds by Proposition DZ with $q_{\max}=q_*$. For $i<i_*$ we have $N_0\le D_1(b(q_*))\le D_1(b(q_i))\le b(q_i)\le b(q_0)=D(N)<N$. So C($b(q_i)$) and LDT($D_1(b(q_i))$) hold by the induction hypothesis, and Proposition CZ gives successively P($q_{i_*-1}$), …, P($q_0$).

Since $N_0\le D(N)<N$, LDT($D(N)$) holds, and Proposition EZ gives C(N). Since $N_0\le D_1(N)<N$, LDT($D_1(N)$) holds, and Proposition BZ gives LDT(N). $\square$

*Proof of Theorem 2Z.* By Proposition FZ, C(N) and LDT(N) hold for $N\ge N_0$, $\lambda\ge\lambda_0$. The parameters $\beta,\sigma,\gamma_N$ were defined for $\varepsilon\le\frac12$; for $\varepsilon>\frac12$ the word "good" is meant with the parameters of $\varepsilon=\frac12$, and the theorem for $\varepsilon$ follows from the theorem for $\frac12$. So let $\varepsilon\le\frac12$. The counting statement is C(N). For real $y$ cover $[0,1]$ by at most $\rho_N^{-1}$ intervals of length $2\rho_N$; by LDT(N) (the trace of a disc on $\mathbb R$ has length at most twice the radius)
$$\operatorname{mes}\{x\in\mathbb T:(x,y)\text{ is }(N,\tfrac14)\text{-bad}\}\le2\rho_N^{-1}\lambda^{-N^\sigma}=2\lambda^{5D(N)+2-N^\sigma}\le\lambda^{-N^\sigma/2}\le\lambda^{-N^{1-\varepsilon}}\tag{10.1}$$
for $N\ge N_0$ (increase $N_0$ if necessary), since $\sigma=1-9\varepsilon'>1-\varepsilon$. (If $\mathcal K\not\subset[-e_0,e_0]$, note that for $|e|>e_0$ all $|v-e|\ge1$, and for large $\lambda$ all boxes are good by the Neumann series, as in the proof of Proposition AZ.) $\square$

### 10.2 The integrated density of states [changed: R2, 10.2]

*Equidistribution.* For every $z\in\mathbb T^2$, $L^{-2}\sum_{j\in[0,L)^2}f(T^jz)\to\int_{\mathbb T^2}f$ for all $f\in C(\mathbb T^2)$. It suffices to take $f(x,y)=e^{2\pi i(ax+by)}$, $(a,b)\in\mathbb Z^2\setminus\{0\}$; then the sum is $f(z)\sum_{j_1<L}e^{2\pi iaj_1\omega_1}\sum_{j_2<L}e^{2\pi ibj_2\omega_2}$, and one of the two factors is bounded, because $\omega_1,\omega_2$ are irrational. Hence $\limsup_LL^{-2}\#\{j\in[0,L)^2:T^jz\in\mathcal F\}\le\operatorname{mes}\mathcal F$ for closed $\mathcal F\subset\mathbb T^2$.

*Existence of the IDS.* Let $\mathsf n_{L,z}$ be the normalized counting measure of the eigenvalues of $H_{[0,L)^2}(z)$. For a polynomial $f$, $\int f\,d\mathsf n_{L,z}=L^{-2}\sum_{j\in[0,L)^2}\langle\delta_0,f(H(T^jz))\delta_0\rangle+O_f(\frac1L)$, and $z\mapsto\langle\delta_0,f(H(z))\delta_0\rangle$ is continuous on $\mathbb T^2$. So $\mathsf n_{L,z}$ converges weakly to a probability measure $\mathsf n$ independent of $z$.

We increase $N_0$ once more, if necessary, so that (10.1) holds and $N_0\ge115$. Then $64N^2\lambda^{-N/8}\le\frac12$ for all $N\ge N_0$ and $\lambda\ge e$. $\lambda_0$ is not changed.

**Lemma 17Z** [changed: R2, Lemma 17; boundary terms]**.** *Let $\lambda\ge\lambda_0$, $N\ge N_0$, $E\in\lambda\mathcal K$ and $J_N=(E-\lambda^{-4N},E+\lambda^{-4N})$. Then $\mathsf n(J_N)\le2\lambda^{-N^\sigma/2}$.*

*Proof.* Fix $z\in\mathbb R^2$ and $L>N$, and let $\psi$ run through an orthonormal basis of eigenvectors of $H_{[0,L)^2}(z)$, with eigenvalues $E_\psi$. For $m\in[0,L)^2$ let $Q_m=w(m)+[0,N)^2$, $w(m)=m-(\lfloor\frac N2\rfloor,\lfloor\frac N2\rfloor)$, and let $\mathcal M$ be the set of those $m$ for which $Q_m$ is not contained in $[0,L)^2$ or $T^{w(m)}z$ is $(N,\frac14)$-bad (at the energy $E$). Let $E_\psi\in J_N$ and $m\in[0,L)^2\setminus\mathcal M$. As $|E_\psi-E|\le\lambda^{-4N}$ and $\|(H_{Q_m}(z)-E)^{-1}\|\le\lambda^{N^\beta}$, Lemma 4Z shows that $E_\psi$ is not an eigenvalue of $H_{Q_m}(z)$ and that $\|(H_{Q_m}(z)-E_\psi)^{-1}-(H_{Q_m}(z)-E)^{-1}\|_2\le2\lambda^{2N^\beta-4N}\le\lambda^{-N}$. For the boundary pairs $(q,q')$ of $Q_m$ in $[0,L)^2$ we have $|m-q|\ge\frac N2-1\ge\frac N4$, so $|(H_{Q_m}(z)-E_\psi)^{-1}(m,q)|\le2\lambda^{-N/16}$ by (G2). There are at most $4N$ boundary pairs, so (1.3) with $f=0$ and the Cauchy–Schwarz inequality give
$$|\psi(m)|^2\le16N\lambda^{-N/8}\sum_{(q,q')\in\partial Q_m}|\psi(q')|^2 .$$
A given $q'$ occurs here for at most $4N$ values of $m$: there are four choices of $q\sim q'$, and then $q$ lies in the first or last column (or row) of $Q_m$ which is next to $q'$, so one coordinate of $m$ is determined and there are at most $N$ possibilities for the other one. So $\sum_{m\notin\mathcal M}|\psi(m)|^2\le64N^2\lambda^{-N/8}\le\frac12$, i.e. $\sum_{m\in\mathcal M}|\psi(m)|^2\ge\frac12$. Summing over all $\psi$ with $E_\psi\in J_N$ and using $\sum_\psi|\psi(m)|^2=1$ we get
$$\tfrac12\#\{\psi:E_\psi\in J_N\}\le|\mathcal M|\le2NL+\#\{w\in[0,L)^2:T^wz\text{ is }(N,\tfrac14)\text{-bad}\}.$$
Divide by $L^2$ and let $L\to\infty$. The set of bad points is closed (see 3.2) and has measure $\le\lambda^{-N^\sigma/2}$ in $\mathbb T^2$ by (10.1) and Fubini. So by equidistribution $\mathsf n(J_N)\le\liminf_L\mathsf n_{L,z}(J_N)\le2\lambda^{-N^\sigma/2}$. $\square$

*Proof of Theorem 1Z.* The case $\varepsilon>\frac12$ follows from $\varepsilon=\frac12$. All spectra lie in $[-\lambda\|v\|_\infty-4,\lambda\|v\|_\infty+4]$. We may assume $\lambda_0\ge5$; then this interval is contained in $(-\lambda e_0+\frac12,\lambda e_0-\frac12)$.

Let $E\in\lambda\mathcal K$, $E'\in\mathbb R$, $0<h=|E-E'|\le\frac12$. If $|E|>\lambda e_0$, then the interval between $E$ and $E'$ contains no point of the spectra, and $k(E)=k(E')$. So let $|E|\le\lambda e_0$; we may replace $\mathcal K$ by $\mathcal K\cap[-e_0,e_0]$. If $2h\le\lambda^{-4N_0}$, let $N\ge N_0$ be maximal with $2h\le\lambda^{-4N}$. Then $N+1>\frac{\log(1/(2h))}{4\log\lambda}$, the interval between $E$ and $E'$ (including both end points) lies in $J_N$, and by Lemma 17Z $|k(E')-k(E)|\le\mathsf n(J_N)\le2\lambda^{-N^\sigma/2}\le2\exp(-c_\lambda(\log\frac1h)^\sigma)\le C\exp(-(\log\frac1h)^{1-\varepsilon})$, since $\sigma>1-\varepsilon$. For $2h>\lambda^{-4N_0}$ the inequality holds with a suitable $C$.

If $v$ satisfies (H), take $\mathcal K=[-e_0,e_0]$. The inequality is symmetric in $E,E'$, so it is proved if one of the two energies belongs to $\lambda\mathcal K$. If neither does, then the interval between them contains no point of the spectra, because $|E-E'|\le\frac12<2\lambda e_0$, and $k(E)=k(E')$. $\square$

*Proof of Corollary Z.* (1) By [R2, Proposition 1(i)] $v$ satisfies (H). (2) By [R2, Proposition 1(iii),(i)] $v$ is non-algebraic at all levels except finitely many, $e_1,\dots,e_J$. Apply Theorem 1Z with $\mathcal K=\{e\in[-e_0,e_0]:\min_i|e-e_i|\ge\varrho\}$. For $|e|>e_0$ there is nothing to prove, as above. $\square$

## 11. Scope, sources, novelty, numerical tests

### 11.1 What this does and does not settle

*Settled.* For the operators of 0.1 on $\ell^2(\mathbb Z^2)$, for any two Diophantine numbers $\omega_1,\omega_2$ (any exponent $A$, no joint condition), and for every real analytic $v$ on $\mathbb T^2$ that satisfies (H): the IDS has the modulus of continuity $C\exp(-(\log\frac1h)^{1-\varepsilon})$ for $\lambda\ge\lambda_0(v,A,c_\omega,\varepsilon)$, and at every energy the large deviation estimate for the Green's functions of boxes of side $N$ holds with the exponent $1-\varepsilon$. For trigonometric polynomials (H) means: $v$ is not constant on any segment. For all other trigonometric polynomials that are not of the form $u(ax+by)$ the same is proved at all energies $\lambda e$ with $e$ at a distance $\ge\varrho$ from a finite set.

*Not settled.*

1. *Energies near a level at which $v$ is constant on a segment.* The segment lies on a line $\{ax+by=c\}$ with $(a,b)\in\mathbb Z^2$ primitive ([R2, Proposition 1(ii)]). If $ab=0$, e.g. $v(x,0)=e_*$ for all $x$, then for $z=(x,0)$ and $E=\lambda e_*$ a whole row of sites is resonant. If no other site near this row is resonant, then for fixed even $D$ and $\lambda\to\infty$ the Green's function of a box $[0,D)^2$ on this row tends to that of the free Laplacian on $[0,D)$, which does not decay; for odd $D$ the free Laplacian on $[0,D)$ has the eigenvalue $0$, and the Green's function is at least of the order $\lambda$ on the row. In both cases all boxes of side $D$ along the row are bad for large $\lambda$, and the counting statement C(N) is false for the first scales. Such energies need another method. If $ab\ne0$, one would need a Diophantine condition on the pair $(\omega_1,\omega_2)$ (for $\omega_1=\omega_2$ and $a=-b$ a whole diagonal of sites is resonant) and second order perturbation theory as in the supplement to [R2]; I have not carried this out.
2. *Real analytic $v$ which are equal to a constant on a branch, at a real point, of an irreducible complex algebraic curve that is not a real line*, as in [R2, 11.1].
3. *Potentials $v=u(ax+by)$.* Then $v(T^nz)=u(X+n_1a\omega_1+n_2b\omega_2)$, $X=ax+by$, is a potential with one phase, and every level set of $v$ consists of lines. This is a different model; see 11.3.
4. *Lattices $\mathbb Z^d$ and tori $\mathbb T^b$ of higher dimension.* Proposition KZ is a statement about curves in $\mathbb T^2$.
5. *Localization.* Theorem 2Z is a statement at a fixed energy. Nothing is claimed about eigenfunctions.
6. *Hölder continuity, and $\lambda_0$ independent of $\varepsilon$*: as in [R1, 11.1].
7. The constants are not effective: Lemmas 8 and 13 use compactness.

### 11.2 What is new and what is due to others

Papers are quoted by the numbers of 11.3.

*Due to others.*

* The model, the first large deviation estimate for it and Anderson localization: Bourgain, Goldstein and Schlag [2]. Regularity of the IDS of this model: Schlag (Comm. Math. Phys. 223 (2001), 47–65) and Bourgain (GAFA 17 (2007), 682–706); I know these two papers only through other sources, see 11.3. Explicit exponents: Liu [1].
* The scheme "a sublinear bound for the number of bad boxes in every box $\Rightarrow$ large deviation estimate (Schur complement and an estimate of Cartan type) $\Rightarrow$ modulus of continuity": [2], Schlag, Bourgain; Liu [1] in general and with explicit exponents (there a bound $N^{1-\delta}$ for the number of bad boxes gives the exponent $\delta^2-\varepsilon$ for the model considered here). In [2] and [1] "elementary regions" are used where the present text uses the class $\mathcal R_N$; the property of regions that is proved in Lemma L replaces the "width" in [1, Section 2].
* Bounds for the number of orbit points $T^nz$, $n\in[0,N]^2$, near a curve: [2, Lemma 3.3] gives $N^{1-\delta_0}$ for semialgebraic sets with small sections, under an arithmetic condition on $(\omega_1,\omega_2)$ that excludes a set of measure $\le N^{-c}$ at the scale $N$; the proof considers triangles of small diameter and small area with vertices in the orbit. Bourgain and Kachkovskiy [3, Theorem 5.1] prove the bound $N^{3/4+3\delta}$ for $\omega_1=\omega_2=\omega$ with $\|k\omega\|\ge c|k|^{-1-\delta}$ and semialgebraic sets that contain no long segment. Liu [1, Lemma 8.10] uses this for two Diophantine numbers; it is the source of his exponent $\frac1{16}$. It is the direct predecessor of Proposition KZ.
* The determinant method: Bombieri and Pila; versions with several parameters and with auxiliary hypersurfaces that are successively independent: Pila, Pila and Wilkie, Heath-Brown, Marmon and others. I know it from [4].
* From [R1], [R2]: the structure of the whole proof, Lemmas 5–14, the integer points and the exact vanishing of a resultant at the orbit points, the extension lemma, the hypothesis (H) (whose origin is described in [R2, 11.2]).
* Another AI agent of this project proposed to treat this model, with the remark that the orbit points near a curve are again integer points near a curve on a torus.

*New, to my knowledge.* (i) Theorems 1Z, 2Z and Corollary Z. (ii) Proposition KZ: a two-parameter orbit visits a set which is close to a curve, but nowhere close to an algebraic curve of bounded degree, at most $N^{\varepsilon'/2}$ times. Its proof uses three "independent" hypersurfaces in $\mathbb Z^4$, and all determinants are expanded in one variable only (Lemma 15Z), so that no parametrization of surfaces is needed. (iii) The use of all unions of cells of one grid at each scale, with the envelopes of Lemma L′, in place of elementary regions of many shapes. (iv) The combination with [R2]: the base lemma and the extension lemma for regions in $\mathbb Z^2$.

### 11.3 Sources read, and the previous state of the art

*The model of this text.* "Exponent $s$" means the modulus of continuity $\exp(-c(\log\frac1h)^s)$.

[1] W. Liu, *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*, Anal. PDE 15 (2022), no. 8, 2061–2108 (published version read; in arXiv:2007.00578v1 the numbers are those in brackets). Theorem 3.28 [3.21]: if $v$ is not constant on any line segment and $\|k\omega_i\|\ge\tau|k|^{-\kappa}$, $i=1,2$, with $1\le\kappa<\frac{13}{12}$, then for $\lambda>\lambda_0(\varepsilon,\kappa,\tau,v)$ the IDS has the exponent $(\frac{13}4-3\kappa)^2-\varepsilon$. Corollary 3.29 [3.22]: $\frac1{16}-\varepsilon$ for almost every $(\omega_1,\omega_2)$, $\lambda>\lambda_0(\varepsilon,\omega,v)$. The introduction (p. 2063) says that no explicit exponent was known for lattices of dimension $>1$.
[2] J. Bourgain, M. Goldstein, W. Schlag, *Anderson localization for Schrödinger operators on $\mathbb Z^2$ with quasi-periodic potential*, Acta Math. 188 (2002), 41–86 (read: introduction, Section 3, Section 4 up to Proposition 4.6, Theorem 6.2). Hypothesis (4.2): $v$ is not constant on any horizontal and on any vertical line. Proposition 4.6: for every $(\omega_1,\omega_2)$ in a set of full measure and $\lambda\ge\lambda_0(v,\omega)$, a large deviation estimate $\exp(-N^\varrho)$ with some $\varrho\in(0,1)$ which is not specified. Theorem 6.2: localization outside a set of $(\omega_1,\omega_2)$ of small measure. No statement on the IDS.
* Schlag, Comm. Math. Phys. 223 (2001): not openly available. According to the abstract and to the introductions of L. Ge, J. You, X. Zhao (arXiv:2009.08004v1) and H. Cao, Y. Shi, Z. Zhang (arXiv:2603.07180v2) it proves for this model a modulus of continuity with some exponent $s\in(0,1)$; no source that I have seen gives its value. The same holds for Bourgain, GAFA 17 (2007).
[3] J. Bourgain, I. Kachkovskiy, *Anderson localization for two interacting quasiperiodic particles*, GAFA 29 (2019), 3–43; arXiv:1811.09692v2 read (main results; an auditor of this text also read Theorem 5.1 with its proof). Theorem 2.2 and Remark 2.4(2): localization for $\omega_1=\omega_2$ and $v$ not constant on any segment. No statement on the IDS.
* For potentials with *one* phase on $\mathbb Z^d$, $v(\theta+n\cdot\omega)$, exponents $1-\varepsilon$ ([1, Theorem 3.16]) and Hölder continuity (Ge, You and Zhao; Cao, Shi and Zhang, papers quoted above) are known. They do not concern the model of this text.
* S. Jitomirskaya, W. Liu, Y. Shi, *Anderson localization for multi-frequency quasi-periodic operators on $\mathbb Z^d$*, GAFA 30 (2020), 457–481; arXiv:1908.03805v1 (added after the audits, read by an auditor). It contains the model of this text (Example 0 with $d=2$) and proves, for frequencies outside a set of small measure, a large deviation estimate with an exponent in $(0,1)$ that is not specified (Theorem 4.1) and localization (Theorem 1.1), if $v$ is not constant on any horizontal and on any vertical line. No statement on the IDS.

*Comparison.* For separable potentials $f(x)+g(y)$ the operator is a sum of two commuting one-dimensional ones and the IDS is the convolution of the two one-dimensional IDS; so it is Hölder continuous for large $\lambda$, because $k_f$ is (Lyapunov exponents are positive at all energies for large $\lambda$ by Sorets and Spencer, and positivity implies Hölder continuity: Goldstein and Schlag, Ann. of Math. 154 (2001), for strongly Diophantine frequencies; R. Han, W. Schlag, arXiv:2511.07607v2, Theorem 1.1, for all Diophantine ones). Apart from this case I found no exponent larger than $\frac1{16}$ for a potential on $\mathbb Z^2$ that depends on both phases (searches in arXiv, zbMATH Open, Hexagon and with a web search engine on 30 December 2026). Theorem 1Z improves the exponent to $1-\varepsilon$ and holds for all Diophantine $\omega_1,\omega_2$, not only for exponents $\kappa<\frac{13}{12}$ or almost all $\omega$. For trigonometric polynomials the hypothesis on $v$ is the same as in [1]; for general real analytic $v$ it is stronger. The threshold $\lambda_0$ depends on $\varepsilon$ in [1] too. Theorem 3.28 of [1] also allows, in place of the hopping term, self-adjoint long-range hopping with exponentially decaying coefficients; here only nearest-neighbour hopping is treated.

*Methods.* [4] T. F. Bloom, J. D. Lichtman, *The Bombieri–Pila determinant method*, arXiv:2312.12890v3; Essential Number Theory 4 (2025), 327–348.
[5] For (F1) in 4.6: J. S. Milne, *Algebraic Geometry*, version 6.10 (11 November 2024), on the author's page, Theorem 3.42, p. 76 (all components of $W\cap\{F=0\}$ have codimension $1$ in $W$); J. Heintz, *Definability and fast quantifier elimination in algebraically closed fields*, Theor. Comput. Sci. 24 (1983), 239–277, Theorem 1, p. 251 (Bezout's inequality $\deg(V\cap W)\le\deg V\cdot\deg W$), read in L. M. Pardo, D. Sebastián, arXiv:2012.15296v2, Definition 3, Proposition 2.9 vi) and Theorem 2.14.

### 11.4 Numerical tests (not part of the proof)

* `checks/part-3/visits3.py`: for $v=\cos2\pi x+a\cos2\pi y+b\cos2\pi(x+y)$ with three pairs $(a,b)$ and three pairs $(\omega_1,\omega_2)$, one of them with $\omega_1=\omega_2$, and $N\in\{30,100,300\}$, start points and levels were chosen such that three visits $v(T^{n_i}z)=e$, $n_i\in[0,N]^2$, are forced (there are three parameters $x,y,e$). In 41925 solved cases the total number of $n\in[0,N]^2$ with $|v(T^nz)-e|\le N^{-2}$ was at most $9$, with $N^{-3}$ at most $5$, with $N^{-4}$ at most $4$ (the last threshold is $\max(N^{-4},10^{-10})$). This is consistent with Lemma 9Z.
* Before the audits two other AI agents checked all proofs of Sections 0–10; their remarks on the wording and on the order of the constants are worked in. Their tests with small parameters (Lemma L in $5\cdot10^5$ positions; the walk of Lemma 2Z; the recursion and the covering in Lemma 14b; the exponent $\mathcal G$ in Lemma 15Z, which is attained for random data; the determinants of Claims 1 and 2 for small degrees; the resultants $R_i$ in all cases; the dimension $n_3$ and the degree of $B_3$ for several surfaces; all inequalities between the exponents and between $\kappa,d_1,d_2,d_3$ in exact arithmetic; visits to $\cos2\pi x+2\cos2\pi y=e$ from all points with two forced visits) found no failure. They test single steps; the scales $N\ge N_0$ of the proof are far beyond any computation.
