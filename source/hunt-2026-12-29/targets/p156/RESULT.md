*Working note of 30 December 2026 by an AI agent (Grok Bot using Grok Build). Two independent AI agents audited this text and divided it: `AUDIT-1.md` (Sections 0 to 6) and `AUDIT-2.md` (Sections 7 to 11). The sha256 of the original file is fd7660e21275d487e21c434a93f4735c938aa4b4a8af8b5b36c9db1eebc77434. Only this heading with the list of corrections was added. The proof is unrefereed and has not been checked by a human.*

**Corrections after the audits.** Both reports find the theorems and the proof correct. The following remarks concern the text, the credit and the comparison with the literature.

1. *Section 0.2 and Section 11.1, "target (A), (B), (B′) of the task".* These names belong to an internal list and can be ignored: (A) is the exponent ½ − ε′, (B) is Hölder continuity, (B′) is the exponent 1 − ε for almost every ω.
2. *Section 0.3.* Write: "A bound N^δ with small δ for the number of bad blocks gives a large deviation estimate with exponent 1 − O(δ) (here N^{ε′} gives 1 − 7ε′), and then the modulus exp(−(log 1/h)^{1−O(δ)})." The exponent 1 − δ − is not proved by this argument.
3. *Section 11.2, the theorem of Liu [1].* By Theorem 2.3 of [1] (Theorem 2.7 in the published paper) a bound N^{1−δ} gives the exponent δ²/b − ε, where b is the dimension of the phase variable in which Cartan's estimate is used; here b = 1 and δ = ½, which gives the exponent ¼ of Section 11.3. It does not give δ −.
4. *Section 11.3, comparison.* In [1, Theorem 3.19] (Theorem 3.25 in the published paper) the threshold λ₀(v) depends neither on ω nor on ε. Theorem 1 needs λ ≥ λ₀(v,ω,ε), so it does not contain that result: for λ between λ₀(v) and λ₀(v,ω,ε), [1] remains the best result. The remark after it (Remark 7, published Remark 3.26) says that ¼ can be improved to ⅓, and that 1/30 was obtained by K. Tao, Electron. J. Differential Equations 2019, no. 81, Theorem 1.1. The exponent 1/18 of [1] is for potentials v(x,y) on **T**², not for the model of this note.
5. *Section 11.3, reference [3].* Version 1 (22 June 2026): σ < 1/(24d), for a set of ω of positive measure. Version 2 (4 October 2026): all ω in a vector Diophantine class, with exponents in (0,1) that are not specified.
6. *Section 11.2, the determinant method.* The version with two parameters used in 8.3 goes back to J. Pila (Ann. Inst. Fourier 55 (2005), 1501–1516) and to Pila and A. J. Wilkie (Duke Math. J. 133 (2006), 591–616); see also O. Marmon (J. Math. Sci. 171 (2010), 736–744). Bourgain, Goldstein and Schlag (Acta Math. 188 (2002), Lemma 3.3) used small triangles near an algebraic curve to bound the number of resonant sites for an operator on **Z**². Earlier sublinear bounds for the skew-shift: Theorems 3.1 and 4.1 of W. Liu, M. Powell and X. Wang, arXiv:2411.00176.
7. *Section 10, Remark 1, "for most v, F_v = ∅".* This is not proved. What is easy to prove: if v is a trigonometric polynomial, then F_v ≠ ∅ if and only if v − ∫v is odd about some point p, and F_v is then the set of all 2p − 2x_* with such p and v(x_*) = ∫v (`AUDIT-2.md`, finding F6).
8. *Section 11.4.* The program `visits.py` uses the linearised curve with λ = 8, e = 0.3, and cuts the poles of R off smoothly. Its result only suggests that the counting statement is far from sharp.
9. *Lemma 6.* Let η₀ = min(½, c′/(4C′)); the step μ ≤ 2η ≤ 1 uses η₀ ≤ ½.
10. *Small points.* Section 0.1: H_Λ is used for arbitrary finite sets Λ. Section 3.1: Φ(q) is defined for q > 1. Section 3.3: for large λ the statement P(q) is false for all q with q^{8/3} < (d²+3d)/2, so q_D has to grow with d. Lemma 10: the lower bound for b depends on v and ε only. Theorem 2 for ε > ½ follows from the case ε = ½. Section 8.4: if Lemma 14 gives no pairs for P^{(2)}, the bound for 𝔑₄ is trivial. The letter κ has two meanings (3.1 and 9.2).
11. *The exceptional set F_v.* The supplement `RESULT-1F.md` proves Theorems 1 and 2 also for ω ∈ F_v, that is, for every nonconstant real analytic v and every Diophantine ω. So item 3 of the list in Section 11.1 is settled, and the hypothesis ω ∉ F_v is needed only inside Section 7 (Lemma 13).

---

# P156. The integrated density of states of the skew-shift Schrödinger operator at large coupling

## 0. Results

### 0.1 Setting

$\mathbb T=\mathbb R/\mathbb Z$; $\|t\|$ is the distance of $t\in\mathbb R$ to $\mathbb Z$. For an irrational $\omega$ let
$$T(x,y)=(x+y,\;y+\omega),\qquad T^k(x,y)=(x_k,y_k),\quad x_k=x+ky+\tfrac{k(k-1)}2\omega,\quad y_k=y+k\omega .$$
Let $v:\mathbb T\to\mathbb R$ be real analytic and not constant, $\lambda>0$, and
$$(H(z)\psi)(k)=\psi(k+1)+\psi(k-1)+\lambda v(x_k)\psi(k)\quad\text{on }\ell^2(\mathbb Z),\qquad z=(x,y)\in\mathbb T^2 .$$
$H_\Lambda(z)$ is the restriction to an interval $\Lambda\subset\mathbb Z$ (Dirichlet conditions). The integrated density of states (IDS) is
$k(E)=\lim_{L\to\infty}\frac1L\#\{\text{eigenvalues of }H_{[0,L-1]}(z)\text{ in }(-\infty,E]\}$; for $\lambda\ge\lambda_0$ the limit exists for all $E$ and does not depend on $z$ (see 9.2).

$\omega$ is called *Diophantine* if there are $c_\omega>0$ and $A\ge1$ with $\|n\omega\|\ge c_\omega|n|^{-A}$ for all integers $n\ne0$. Every $A$ is allowed.

*The exceptional set.* $F_v\subset\mathbb T$ is the set of all $\omega$ for which there is a point $x_*\in\mathbb T$ such that the function
$$Y\longmapsto \frac1{v(x_*+Y)-v(x_*)}+\frac1{v(x_*+\omega-Y)-v(x_*)}\tag{0.1}$$
is constant. Section 10 proves: **$F_v$ is finite for every nonconstant real analytic $v$, and $F_{\cos(2\pi x)}=\{0\}$.** So for the cosine no Diophantine $\omega$ is excluded. (In general $F_v$ can contain Diophantine numbers, e.g. $\omega=-2x_*$ with $\cos2\pi x_*=-\frac58$ for $v=\sin2\pi x+\frac45\sin4\pi x$: $e^{2\pi i\omega}$ is algebraic and not a root of unity, and Baker's theorem applies.)

### 0.2 Theorems

**Theorem 1.** *Let $v:\mathbb T\to\mathbb R$ be real analytic and nonconstant and let $\omega\notin F_v$ be Diophantine. For every $\varepsilon>0$ there is $\lambda_0=\lambda_0(v,\omega,\varepsilon)$ such that for every $\lambda\ge\lambda_0$ there is $C=C(v,\omega,\varepsilon,\lambda)$ with*
$$|k(E)-k(E')|\le C\exp\Big(-\Big(\log\frac1{|E-E'|}\Big)^{1-\varepsilon}\Big)\qquad\text{for all }E,E'\in\mathbb R,\ 0<|E-E'|\le\tfrac12 .$$

In particular, for $v=\cos(2\pi x)$ this holds for **every** Diophantine $\omega$. With $\varepsilon=\frac14$ it contains the exponent $\frac12-\varepsilon'$ for all $\varepsilon'>0$, with $\lambda_0=\lambda_0(v,\omega)$ (target (A) of the task). It is target (B') of the task for all Diophantine $\omega\notin F_v$ instead of almost all $\omega$; but note that $\lambda_0$ depends on $\varepsilon$. In other words: there are $\lambda_1(v,\omega)$ and a function $\varepsilon(\lambda)=\varepsilon(\lambda;v,\omega)\to0$ $(\lambda\to\infty)$ such that for every $\lambda\ge\lambda_1$ the IDS has the modulus of continuity $C_\lambda\exp(-(\log\frac1h)^{1-\varepsilon(\lambda)})$. Hölder continuity (target (B)) is not proved.

The proof gives a large deviation estimate and a counting statement which may be of independent use. "Good" is defined in 3.2; roughly, the block $[0,N-1]$ is good at $z$ if $\|(H_{[0,N-1]}(z)-E)^{-1}\|\le\lambda^{N^\beta}$, with a fixed $\beta=\beta(\varepsilon)\in(1-\varepsilon,1)$, and the kernel decays like $\lambda^{-|m-n|/4}$ for $|m-n|\ge N/10$.

**Theorem 2.** *In the situation of Theorem 1, for $\lambda\ge\lambda_0$ and all $N\ge N_0(v,\omega,\varepsilon)$, uniformly in $y\in\mathbb T$ and in $E\in\mathbb R$ with $|E|\le\lambda(\|v\|_\infty+1)$:*

* *(large deviations) $\operatorname{mes}\{x\in\mathbb T:\text{the block }[0,N-1]\text{ is not }(N,\tfrac14)\text{-good at }(x,y)\}\le\lambda^{-N^{1-\varepsilon}}$;*
* *(counting) for every $z\in\mathbb T^2$ at most $N^{\varepsilon}$ of the blocks $[j,j+D-1]$, $0\le j\le N$, of length $D=D(N)=O((\log N)^6)$ are not $(D,1)$-good at $z$.*

### 0.3 Idea of the proof

A sublinear bound $N^{\delta}$ for the number of bad blocks of polylogarithmic length on orbits of length $N$ gives, by a Schur complement and a Cartan estimate in $x$, a large deviation estimate with exponent $1-\delta-$, and then the modulus $\exp(-(\log1/h)^{1-\delta-})$. So one needs the bound $N^{\varepsilon}$ for **every** orbit. The set of bad points is an extremely thin neighbourhood of semialgebraic curves of polylogarithmic degree. The orbit points correspond to *integer* points: $T^jz=(x+jy+\frac{j(j-1)}2\omega-m,\;y+j\omega-l)$, $(j,l,m)\in\mathbb Z^3$. The determinant method of Bombieri and Pila puts a proportion $\ge N^{-\varepsilon/2}$ of the visits on one algebraic surface of degree $\le d_1(\varepsilon)$, and an elimination shows: if there were more than $N^{\varepsilon}$ visits, a piece of the curve of bad points, of length $\ge N^{-C}$, would be extremely close to an *algebraic curve of bounded degree $d(\varepsilon)$*. This is excluded in two steps. *Extension lemma:* if a very short piece of the curve of bad points is almost algebraic, then a much longer piece of the curve of bad points at a much smaller scale is almost algebraic, with the same degree. *Base lemma:* at the scale $\lambda^{-c}$ the curve is explicitly known to second order, $x=x_*+\lambda^{-2}R(x_*,y)/v'(x_*)+\dots$ (at regular energies) with $R$ the function (0.1); this function is periodic and not constant, hence not algebraic.

### 0.4 Conventions

$\log$ is the natural logarithm, $\lambda\ge e$, and all exponentials are written in base $\lambda$. Energies are $E=\lambda e$ with $|e|\le e_0:=\|v\|_\infty+1$; **all statements are uniform in such $e$**. $v$ is extended to a holomorphic function on a neighbourhood of $\{|\operatorname{Im}x|\le\rho_v\}/\mathbb Z$ and $C_v:=\max(1,\sup_{|\operatorname{Im}x|\le\rho_v}(|v|+|v'|))$. For $z=(x,y)\in\mathbb C^2$ put $|z|=|x|+|y|$; $x_k,y_k,T^kz,H_\Lambda(z)$ are defined by the same formulas as long as $|\operatorname{Im}x_k|\le\rho_v$ for $k\in\Lambda$. (All complex points used below satisfy even $|\operatorname{Im}x_k|\le\frac12\min(\rho_v,\rho_1)$, $\rho_1$ from Lemma 8: they have a distance $\le\lambda^{-c}$ from a real point in Lemma 10 and Section 7, and $\le\lambda^{-5D}$ with $k\le N\le\lambda^{D}$ in Lemmas 11, 12 and Section 6.) $|\Lambda|$ is the number of elements of a finite set, $|\mathcal E|$ is also the Lebesgue measure of a set $\mathcal E\subset\mathbb R$. $\|\cdot\|$ is the operator norm and $\|\cdot\|_2$ the Hilbert–Schmidt norm of matrices. $\Delta$ is the hopping term. "Interval" in $\mathbb Z$ means a set of consecutive integers. $G_\Lambda(z)=(H_\Lambda(z)-E)^{-1}$; if $E\in\operatorname{spec}H_\Lambda(z)$ we write $\|G_\Lambda(z)\|=\|G_\Lambda(z)\|_2=\infty$.

$C,c$ denote positive constants that depend only on $v,\omega,\varepsilon$ (and on the integers $d_1,d,\dots$ below, which are functions of $v,\omega,\varepsilon$); they may change from line to line. "$N$ large", "$q$ large", "$\lambda$ large" mean: larger than such a constant. They never depend on $e$, $z$, or on the scale under consideration, except in Section 7, where this is said.

## 1. Linear algebra on intervals

Let $\Lambda\subset\mathbb Z$ be a finite interval and $Q\subset\Lambda$ an interval. A *boundary pair* of $Q$ in $\Lambda$ is a pair $(q,q')$ with $q\in Q$, $q'\in\Lambda\setminus Q$, $|q-q'|=1$; there are at most two. If $E\notin\operatorname{spec}H_Q$ and $(H_\Lambda-E)\psi=f$ on $\Lambda$, then $(H_Q-E)(\psi|_Q)=f|_Q-\sum_{(q,q')}\psi(q')\delta_q$, so
$$\psi(m)=\sum_{n\in Q}G_Q(m,n)f(n)-\sum_{(q,q')}G_Q(m,q)\psi(q')\qquad(m\in Q).\tag{1.1}$$

**Lemma 1.** *Let $\beta\in(0,1)$, $D\ge4$, $\gamma\ge\frac14$, $\lambda^{D/16}\ge8$, $|\Lambda|\ge D$, and suppose that every interval $Q\subset\Lambda$ with $|Q|=D$ satisfies $\|G_Q\|\le2\lambda^{D^\beta}$ and $|G_Q(m,n)|\le2\lambda^{-\gamma|m-n|}$ for $|m-n|\ge D/10$. Then $E\notin\operatorname{spec}H_\Lambda$ and $\|G_\Lambda\|\le4|\Lambda|\lambda^{D^\beta}$.*

*Proof.* Every $m\in\Lambda$ lies in an interval $Q\subset\Lambda$, $|Q|=D$, such that $|m-q|\ge D/4$ for all boundary pairs $(q,q')$ of $Q$ in $\Lambda$ (in the central position the distances from $m$ to the ends of $Q$ are $\lfloor\frac D2\rfloor$ and $\lceil\frac D2\rceil-1\ge\frac D4$; if this $Q$ is not contained in $\Lambda$, shift it until it touches the end of $\Lambda$, where there is then no boundary pair). Let $(H_\Lambda-E)\psi=f$ with $f=0$ or $f=\delta_n$. By (1.1), $|\psi(m)|\le2\lambda^{D^\beta}\|f\|_\infty+2\cdot2\lambda^{-D/16}\|\psi\|_\infty\le2\lambda^{D^\beta}\|f\|_\infty+\frac12\|\psi\|_\infty$. So $\|\psi\|_\infty\le4\lambda^{D^\beta}\|f\|_\infty$. With $f=0$ this gives invertibility, with $f=\delta_n$ it gives $|G_\Lambda(m,n)|\le4\lambda^{D^\beta}$, and $\|G_\Lambda\|\le|\Lambda|\max|G_\Lambda(m,n)|$. $\square$

**Lemma 2 (decay).** *Let $V\subset\Lambda$ be a union of at most $p$ intervals, $1\le D<\ell$ integers, $\gamma'\in(0,1]$, $T\ge1$, $\lambda\ge2$, $\tau:=\frac{T+1}{\ell-D}<\gamma'$, $V^+:=\{m\in\Lambda:\operatorname{dist}(m,V)\le\ell\}$. Assume*

*(i) for every $m\in\Lambda$ with $\operatorname{dist}(m,V)\ge D$ (for every $m\in\Lambda$ if $V=\emptyset$) there is an interval $Q\subset\Lambda$ with $m\in Q$, $|Q|\le D$, $E\notin\operatorname{spec}H_Q$ and $2|G_Q(m,q)|\le\lambda^{-\gamma'|m-q'|}$ for each boundary pair $(q,q')$ of $Q$ in $\Lambda$;*

*(ii) $\|G_U\|\le\lambda^T$ for $U=\Lambda$ and for every connected component $U$ of $V^+$.*

*Then $|G_\Lambda(m,n)|\le\lambda^{-(\gamma'-\tau)|m-n|+2|V^+|+D+p+2T+1}$ for all $m,n\in\Lambda$.*

*Proof.* Fix $n$ and put $u(m)=|G_\Lambda(m,n)|\le\lambda^T$. If $\operatorname{dist}(m,V)\ge D$ and $n\notin Q=Q(m)$, then (1.1) gives $u(m)\le\max\lambda^{-\gamma'|m-q'|}u(q')$, the maximum over the boundary pairs ($u(m)=0$ if there are none): a *free step* from $m$ to $q'$. If $\operatorname{dist}(m,V)<D$, let $U$ be the component of $V^+$ containing $m$. If $n\notin U$, then (1.1) for $U$ gives $u(m)\le2\lambda^T\max u(q')\le\lambda^{T+1}\max u(q')$: a *crossing* from $m$ to $q'$; here $\operatorname{dist}(q',V)>\ell$. Start at $m$ and follow the maxima. The walk stops at the first point $m_*$ for which $n\in Q(m_*)$, resp. $n\in U$. Let $g$ be the total length of the free steps, $\nu$ the number of crossings. After a crossing the distance to $V$ is $>\ell$, before a crossing it is $<D$; so between two crossings the free steps have total length $\ge\ell-D$. Hence $(\nu-1)(\ell-D)\le g$, i.e. $\nu(T+1)\le T+1+\tau g$, and at each time of the walk
$$u(m)\le\lambda^{-\gamma'g+\nu(T+1)}u(\text{current point})\le\lambda^{-(\gamma'-\tau)g+T+1}\,\lambda^{T}.$$
If the walk does not stop (or meets an empty maximum), then $u(m)=0$, because there are no two consecutive crossings and so $g\to\infty$. If it stops at $m_*$, then the segments of the walk together with the segment from $m_*$ to $n$ cover the segment from $m$ to $n$. The segments of crossings lie in the union of the convex hulls of the sets $U\cup\{q'\}$, of total length $\le|V^+|+p$, and $|m_*-n|\le\max(D,|V^+|)$. So $g\ge|m-n|-2|V^+|-p-D$, and the claim follows, as $\gamma'-\tau\le1$. $\square$

For $V\subset\Lambda$ let $R_V$ be the coordinate projection onto $\ell^2(V)$; operators on $\ell^2(\Lambda\setminus V)$ are extended by $0$. If $V=\Lambda$, then $G_{\Lambda\setminus V}:=0$ and $\det(H_{\Lambda\setminus V}-E):=1$.

**Lemma 3 (Schur complement).** *Let $\emptyset\ne V\subset\Lambda$, $E\notin\operatorname{spec}H_{\Lambda\setminus V}$, $G'=G_{\Lambda\setminus V}$, $g=\max(1,\|G'\|)$. Let*
$$S=R_V(H_\Lambda-E)R_V-R_V\Delta G'\Delta R_V,\qquad \varphi=\det S .$$
*(a) $\det(H_\Lambda-E)=\det(H_{\Lambda\setminus V}-E)\,\varphi$; so $\varphi=0$ iff $E\in\operatorname{spec}H_\Lambda$. (b) $\|S\|\le s_0:=\lambda(C_v+e_0)+2+4g$, $|\varphi|\le s_0^{|V|}$. (c) If $E\notin\operatorname{spec}H_\Lambda$, then $|\varphi|\ge\|G_\Lambda\|^{-|V|}$. (d) If $\|G_\Lambda\|\ge18g^2$ (possibly $=\infty$), then $|\varphi|\le18g^2|V|\,s_0^{|V|-1}\|G_\Lambda\|^{-1}$.*

*Proof.* Block elimination gives (a), and $R_VG_\Lambda R_V=S^{-1}$ if $\varphi\neq0$; this gives (c), since $|\varphi|^{-1}=|\det S^{-1}|\le\|S^{-1}\|^{|V|}$. (b): $\|\Delta\|\le2$. (d): Let $\varphi\ne0$. The blocks of $G_\Lambda$ are $S^{-1}$, $-S^{-1}BG'$, $-G'B^{\mathsf T}S^{-1}$, $G'+G'B^{\mathsf T}S^{-1}BG'$ with $B=R_V\Delta R_{\Lambda\setminus V}$, $\|B\|\le2$; so $\|G_\Lambda\|\le g+(1+2g)^2\|S^{-1}\|\le9g^2(1+\|S^{-1}\|)$. If $\|G_\Lambda\|\ge18g^2$, then $\|S^{-1}\|\ge1$ and $\|S^{-1}\|\ge\|G_\Lambda\|/(18g^2)$. The entries of the adjugate of $S$ are minors of size $|V|-1$, at most $s_0^{|V|-1}$ by Hadamard's inequality, so $\|S^{-1}\|\le|V|s_0^{|V|-1}/|\varphi|$. $\square$

**Lemma 4 (perturbation).** *Let $z,z'\in\mathbb C^2$, $Q\subset[0,B]$. Then $\|H_Q(z)-H_Q(z')\|\le\lambda C_v(B+1)|z-z'|$. If $M,M'$ are matrices, $M$ is invertible and $\|M^{-1}\|\|M'-M\|\le\frac12$, then $M'$ is invertible, $\|M'^{-1}\|\le2\|M^{-1}\|$ and $\|M'^{-1}-M^{-1}\|_2\le2\|M^{-1}\|\,\|M^{-1}\|_2\,\|M'-M\|$.*

*Proof.* $x_k-x_k'=(x-x')+k(y-y')$. The rest is the Neumann series and $M'^{-1}-M^{-1}=-M'^{-1}(M'-M)M^{-1}$. $\square$

## 2. Analytic functions and functions of finite order of vanishing

**Lemma 5.** *Let $K\ge100$, $a>0$, and let $f$ be holomorphic in $\{|w-w_1|<\rho\}$ with $|f|\le e^a$ and $|f(w_1)|\ge e^{-a}$. Then for every $t>2a$ the set $\{|w-w_1|\le\rho/K:|f(w)|\le e^{-t}\}$ is contained in a union of at most $\frac{4a}{\log K}$ discs of radius $\rho\exp\big(-\frac{(t-2a)\log K}{4a}\big)$.*

*Proof.* Let $\rho'=\rho/\sqrt K$ and let $\zeta_1,\dots,\zeta_n$ be the zeros of $f$ in $\{|w-w_1|<\rho'\}$ with multiplicity. Jensen's formula on circles of radius tending to $\rho$ gives $n\log(\rho/\rho')\le2a$, i.e. $n\le4a/\log K$. Let $B(w)=\prod_i\frac{\rho'(w-\zeta_i)}{\rho'^2-(w-w_1)\overline{(\zeta_i-w_1)}}$. Then $|B|\le1$ in the disc, $|B|\to1$ at its boundary, so $g=f/B$ is holomorphic and zero-free in $\{|w-w_1|<\rho'\}$, $|g|\le e^a$, $|g(w_1)|\ge e^{-a}$. The function $a-\log|g|\ge0$ is harmonic with value $\le2a$ at $w_1$, so by Harnack's inequality it is $\le\frac{1+1/10}{1-1/10}\,2a\le3a$ for $|w-w_1|\le\rho/K=\rho'/\sqrt K\le\rho'/10$. There $|g|\ge e^{-2a}$, and $|B(w)|\ge\prod_i\frac{|w-\zeta_i|}{2\rho'}\ge\prod_i\frac{|w-\zeta_i|}\rho$. If $|f(w)|\le e^{-t}$, then $\prod_i(|w-\zeta_i|/\rho)\le e^{-(t-2a)}<1$, so $n\ge1$ and $|w-\zeta_i|\le\rho e^{-(t-2a)/n}$ for some $i$. $\square$

The point of Lemma 5 is that for $K$ equal to a power of $\lambda$ and $a=H\log\lambda$ the bounds for the number of discs and for the exponent of the radius contain no factor $\log\lambda$.

**Lemma 6.** *Let $r_0\ge1$, $c'>0$, $C'\ge1$. There are $\eta_0>0$, $C''$ depending on $r_0,c',C'$ only such that: if $0<\eta\le\eta_0$, $f\in C^{r_0+1}([-\eta,\eta],\mathbb C)$, $|f^{(r)}|\le C'$ for $r\le r_0+1$ and $\max_{0\le r\le r_0}|f^{(r)}(0)|\ge c'$, then $|\{t\in[-\eta,\eta]:|f(t)|\le\delta\}|\le C''\delta^{1/r_0}$ for all $\delta>0$.*

*Proof.* Let $\mu>0$ be the measure of the compact set $\{|f|\le\delta\}$. It contains points $t_0<\dots<t_{r_0}$ with $t_{i+1}-t_i\ge\mu/(r_0+1)$ (choose them greedily from the left). For $r\le r_0$ the divided difference $\sum_{i\le r}f(t_i)\prod_{j\ne i,j\le r}(t_i-t_j)^{-1}$ equals $\frac1{r!}(\operatorname{Re}f^{(r)}(\tau)+i\operatorname{Im}f^{(r)}(\tau'))$ with $\tau,\tau'\in[-\eta,\eta]$, and its modulus is $\le(r_0+1)\delta((r_0+1)/\mu)^{r}$. So $|f^{(r)}(0)|\le C(r_0)\delta\mu^{-r_0}+2C'\eta$ (as $\mu\le2\eta\le1$). If $2C'\eta_0\le c'/2$, then $c'/2\le C(r_0)\delta\mu^{-r_0}$. $\square$

## 3. Parameters, good blocks, and the statements to be proved

### 3.1 Parameters

Fix $v$, a Diophantine $\omega\notin F_v$ with constants $c_\omega,A$, and $\varepsilon\in(0,\frac12]$. Put
$$\varepsilon'=\min\big(\tfrac\varepsilon{10},\tfrac1{40}\big),\quad \beta=1-4\varepsilon'\ (\ge\tfrac9{10}),\quad \sigma=1-7\varepsilon'\ (\ge\tfrac{33}{40}),\quad A_1=2A+4,$$
$$\kappa=\varepsilon'/8,\qquad d_1=\lceil36/\kappa^2\rceil,\qquad d=4d_1^2 .$$
For real $q\ge1$ and integers $N\ge2$ put
$$b(q)=\lceil q^6\rceil,\quad q(N)=2A_1\log N,\quad D(N)=b(q(N)),\quad D_1(N)=\lceil(10D(N))^{1/\sigma}\rceil,\quad \Phi(q)=6D_1(b(q)),$$
$$\gamma_N=\tfrac14(1+N^{-1/2})\in(\tfrac14,\tfrac12],\qquad \rho_N=\lambda^{-5D(N)-2}.$$
All these functions are nondecreasing in $N$, resp. $q$ (except $\gamma_N,\rho_N$, which are nonincreasing), and $D(N),D_1(N),\Phi(q)$ are polylogarithmic in $N$, resp. in $q$. So for $N$ large (recall $\lambda\ge e$)
$$D(N)\ge 10^4,\quad D_1(N)\le N^{\varepsilon'/8},\quad N\le\lambda^{D(N)/20}.\tag{3.1}$$

### 3.2 Good blocks

Let $s>0$. The block of length $N$ at $z$ is called *$(N,s)$-good* (at energy $E=\lambda e$), or: $z$ is $(N,s)$-good, if

* (G1) $\|G_{\Lambda'}(z)\|_2<s\lambda^{N^\beta}$ for every interval $\Lambda'\subset[0,N-1]$ with $|\Lambda'|\ge\sqrt N$;
* (G2) $|G_{[0,N-1]}(z)(m,n)|<s\lambda^{-\gamma_N|m-n|}$ for all $m,n\in[0,N-1]$ with $|m-n|\ge N/10$.

Otherwise $z$ is *$(N,s)$-bad*. Since $H_{[j,j+N-1]}(z)$ is a translate of $H_{[0,N-1]}(T^jz)$, "the block $[j,j+N-1]$ is $(N,s)$-good at $z$" means that $T^jz$ is $(N,s)$-good. The property is 1-periodic in $\operatorname{Re}x$ and in $\operatorname{Re} y$ (replacing $y$ by $y+1$ changes $x_k$ by $k$). An $(N,s)$-good point is $(N,s')$-good for $s'\ge s$. At a good point $E\notin\operatorname{spec}H_{\Lambda'}$ for the finitely many $\Lambda'$ in (G1), so these $G_{\Lambda'}$ are continuous nearby; as all inequalities are strict, the set of good points is open and the set of bad points is closed. In the same way the sets $\{\|G_{\Lambda'}(z)\|_2\ge t\}$ are closed. (In (G1) short intervals $\Lambda'$ are deliberately not included: for a single site the bad set would be the algebraic curve $x=\mathrm{const}$.)

**Lemma 7 (stability).** *Let $N$ and $\lambda$ be large, $s\in[\frac14,1]$, $0\le j\le\lambda^{N/10}$, $z\in\mathbb C^2$ with $|\operatorname{Im}x_{j+k}|\le\rho_v/2$ for $0\le k<N$. If $T^jz$ is $(N,s)$-good and $|z'-z|\le\lambda^{-5N}$, then $T^jz'$ is $(N,2s)$-good. The same holds if $z'=z$ and $v$ is replaced by a function $\tilde v$ with $|\tilde v-v|\le\lambda^{-10N}$ at the points $x_k(T^jz)$, $0\le k<N$ (in either direction: from $v$ to $\tilde v$ and from $\tilde v$ to $v$).*

*Proof.* We have $|x_{j+k}(z')-x_{j+k}(z)|\le(1+j+k)\lambda^{-5N}\le\rho_v/2$, so we stay in the strip. By Lemma 4 the perturbation of the matrices has norm $\le\lambda C_v(\lambda^{N/10}+N+1)\lambda^{-5N}\le\lambda^{-4N}$, resp. $\le\lambda^{1-10N}$, and $\|G_{\Lambda'}\|_2\le\lambda^{N^\beta}\le\lambda^{N}$. So the change of $G_{\Lambda'}$ has Hilbert–Schmidt norm $\le2\lambda^{2N-4N}<\frac14\lambda^{-N}\le s\lambda^{-\gamma_N|m-n|}$, and also $<s\lambda^{N^\beta}$. $\square$

### 3.3 The statements

Fix $\lambda$. For integers $N\ge2$ and real $q\ge1$ consider the following statements.

**C(N)**: *for all $z\in\mathbb R^2$ and $|e|\le e_0$: $\#\{0\le j\le N:T^jz\text{ is }(D(N),1)\text{-bad}\}\le N^{\varepsilon'}$.*

**LDT(N)**: *for all $(x_0,y)\in\mathbb R^2$ and $|e|\le e_0$: the set $\{x\in\mathbb C:|x-x_0|\le\rho_N,\ (x,y)\text{ is }(N,\frac14)\text{-bad}\}$ is contained in a union of finitely many discs with sum of radii $\le\lambda^{-N^\sigma}$.*

For a polynomial $Q\in\mathbb C[y,x]$ and $z_0=(x_0,y_0)\in\mathbb C^2$ let $\|Q\|_{z_0}$ be the maximal modulus of the coefficients of $Q(y_0+Y,x_0+X)$ as a polynomial in $(Y,X)$. A **$q$-datum** (at energy $\lambda e$) is a triple $(z_0,\mathcal E,Q)$ with $z_0=(x_0,y_0)\in\mathbb R^2$, $\mathcal E\subset\mathbb R$ compact, $Q\in\mathbb C[y,x]$, such that

* (D1) $\deg Q\le d$ and $\|Q\|_{z_0}=1$;
* (D2) $|y-y_0|\le\lambda^{-q^{1/3}}$ for $y\in\mathcal E$, and $|\mathcal E|\ge\lambda^{-q}$;
* (D3) for every $y\in\mathcal E$ there is $x\in\mathbb C$ with $|x-x_0|\le\lambda^{-q^{1/3}}$ such that $(x,y)$ is $(b(q),\frac14)$-bad and $|Q(y,x)|\le\lambda^{-q^3}$.

**P(q)**: *there is no $q$-datum at any energy $\lambda e$, $|e|\le e_0$.*

In words: no piece (of $y$-measure $\lambda^{-q}$) of the set of bad points of the scale $b(q)=q^6$ is $\lambda^{-q^3}$-close to an algebraic curve of degree $\le d$. (For small $q$ this is false: if $q^{8/3}\le d$, take $Q=(y-y_0)^d$.)

The proof consists of the following five propositions. "Large" is explained in 0.4.

**Proposition A.** *There is $a'=a'(v,\omega)>0$ such that for $\lambda$ large C(N) and LDT(N) hold for all large $N\le\lambda^{a'}$.*

**Proposition B.** *For $N,\lambda$ large: C(N) and LDT($D_1(N)$) imply LDT(N).*

**Proposition C (extension lemma).** *For $q,\lambda$ large: $\Phi(q)<q$, and C($b(q)$), LDT($D_1(b(q))$) and P($\Phi(q)$) imply P(q).*

**Proposition D (base lemma).** *There is $q_D=q_D(v,\omega,\varepsilon)$ such that for every $q_{\max}\ge q_D$ there is $\lambda_D(q_{\max})$ (depending also on $v,\omega,\varepsilon$) such that P(q) holds for all $q\in[q_D,q_{\max}]$ and $\lambda\ge\lambda_D(q_{\max})$.*

**Proposition E (counting).** *For $N,\lambda$ large with $N\ge\lambda^{a'}$: LDT($D(N)$) and P($q(N)$) imply C(N).*

Section 9 combines them. Only Proposition D uses $\omega\notin F_v$. The Diophantine condition is used in Propositions A, D (three resonances, Lemma 9) and E (separation of the points $y+j\omega$).

## 4. Singular sites; Proposition A

**Lemma 8 (roots).** *There are $\rho_1\in(0,\rho_v)$, $M\in\mathbb N$, $C_R\ge1$ depending on $v$ only such that for every $e\in[-e_0,e_0]$ the function $v-e$ has at most $M$ zeros $\zeta_1(e),\zeta_2(e),\dots$ (with multiplicity) in $\{|\operatorname{Im}x|\le\rho_1\}/\mathbb Z$, and*
$$|v(x)-e|\ge C_R^{-1}\min\big(1,\min_i|x-\zeta_i(e)|^M\big)\quad\text{for }|\operatorname{Im}x|\le\rho_1/2$$
*($|\cdot|$ is the distance in $\mathbb C/\mathbb Z$, and the inner minimum is $1$ if there are no zeros).*

*Proof.* Fix $\rho_1<\rho_v$. If the number of zeros were unbounded, there would be $e_n\to e_*$ with more than $n$ zeros of $v-e_n$ in the compact set $\{|\operatorname{Im}x|\le\rho_1\}/\mathbb Z$. Choose $\rho_2\in(\rho_1,\rho_v)$ such that $v-e_*\ne0$ for $|\operatorname{Im}x|=\rho_2$. By Hurwitz's theorem the number of zeros of $v-e_n$ in $\{|\operatorname{Im}x|\le\rho_2\}/\mathbb Z$ is constant for large $n$, a contradiction. If the lower bound were false, there would be $e_n\to e_*$ and $x_n\to x_*$ with $|v(x_n)-e_n|<\frac1n\min(1,\min_i|x_n-\zeta_i(e_n)|^M)$. Then $v(x_*)=e_*$; let $m$ be the multiplicity of this zero. By Hurwitz's theorem $v-e_n=g_n\prod_{i\le m}(x-\zeta_i(e_n))$ on a small disc around $x_*$ contained in $\{|\operatorname{Im}x|<\rho_1\}$, with $|g_n|\ge c>0$ there for large $n$, and $m\le M$. So $|v(x_n)-e_n|\ge c\min_i|x_n-\zeta_i(e_n)|^m\ge c\min(1,\min_i|x_n-\zeta_i(e_n)|^M)$, a contradiction. $\square$

**Lemma 9 (three resonances).** *Let $0<c_0\le1$, $a_0=\frac{c_0}{8MA}$. If $\lambda\ge\lambda(v,\omega,c_0)$ and $1\le B\le\lambda^{a_0}$, then $\#\{0\le k\le B:|v(x_k)-e|\le\lambda^{-c_0}\}\le2M$ for all $z\in\mathbb R^2$, $|e|\le e_0$.*

*Proof.* Such a $k$ satisfies $|x_k-\zeta_i(e)|\le\eta:=(C_R\lambda^{-c_0})^{1/M}$ for some $i$. If there are more than $2M$ of them, then three, $k_1<k_2<k_3$, belong to the same $i$: $x_{k_j}=\zeta_i+n_j+\theta_j$, $n_j\in\mathbb Z$, $|\theta_j|\le\eta$. Let $\alpha_1=k_2-k_3$, $\alpha_2=k_3-k_1$, $\alpha_3=k_1-k_2$. Then $\sum\alpha_j=0$, $\sum\alpha_jk_j=0$, $\sum\alpha_jk_j^2=-P$ with $P=(k_2-k_1)(k_3-k_2)(k_3-k_1)$. So $\sum\alpha_jx_{k_j}=-\frac P2\omega$, and on the other hand $\sum\alpha_jx_{k_j}=\sum\alpha_jn_j+\sum\alpha_j\theta_j$. The integer $P$ is even (two of the $k_j$ have the same parity), $1\le\frac P2\le B^3$. Hence $c_\omega B^{-3A}\le\|\frac P2\omega\|\le\sum|\alpha_j|\eta\le2B\eta$, i.e. $B^{3A+1}\ge\frac{c_\omega}2C_R^{-1/M}\lambda^{c_0/M}$. But $B^{3A+1}\le B^{4A}\le\lambda^{c_0/(2M)}$, a contradiction for large $\lambda$. $\square$

**Lemma 10.** *Let $0<c_0\le\frac1{16M}$ and $a_0$ as in Lemma 9; let $b$ be large, $b\le\lambda^{a_0}$, and $\lambda\ge\lambda(v,\omega,c_0)$. Let $z_0=(x_0,y_0)\in\mathbb R^2$, $|e|\le e_0$, and let $V_0$ be the set of all $k\in[0,b-1]$ with $|v(x_k(z_0))-e|\le\lambda^{-c_0}$; so $|V_0|\le2M$. Let $z=(x,y)\in\mathbb C^2$ with $|x-x_0|+b|y-y_0|\le\lambda^{-2c_0}$, and for intervals $\Lambda'\subset[0,b-1]$ let $V=V_0\cap\Lambda'$.*

*(a) $|v(x_k)-e|\ge\frac12\lambda^{-c_0}$ for $k\in[0,b-1]\setminus V_0$, and $\|G_{\Lambda'\setminus V}(z)\|\le4\lambda^{-1+c_0}\le1$.*

*(b) If $V\ne\emptyset$, then the matrix $S$ of Lemma 3 is $S=\operatorname{diag}(\lambda(v(x_k)-e))_{k\in V}+K$ with $\|K\|\le3$, and $\varphi=\varphi_{\Lambda'}=\det S$ is holomorphic in $\{|x-x_0|+b|y-y_0|<\lambda^{-2c_0}\}$ and satisfies $|\varphi|\le\lambda^{3M}$ there.*

*(c) If $z$ is $(b,\frac14)$-bad, then $\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{b^\beta}$ for some interval $\Lambda'\subset[0,b-1]$ with $|\Lambda'|\ge\sqrt b$. For every such $\Lambda'$ we have $V\ne\emptyset$ and $|\varphi_{\Lambda'}(z)|\le\lambda^{-b^\beta/2}$.*

*Proof.* (a) $|x_k(z)-x_k(z_0)|\le\lambda^{-2c_0}$, so $|v(x_k)-e|\ge\lambda^{-c_0}-C_v\lambda^{-2c_0}\ge\frac12\lambda^{-c_0}$. The operator $H_{\Lambda'\setminus V}-E$ is a diagonal matrix with entries of modulus $\ge\frac12\lambda^{1-c_0}$ plus a matrix of norm $\le2$. (b) By (a) $G_{\Lambda'\setminus V}$, and so $S$, is holomorphic. $K=R_V\Delta R_V-R_V\Delta G_{\Lambda'\setminus V}\Delta R_V$, $\|K\|\le2+4\cdot4\lambda^{-1+c_0}\le3$; $|\varphi|\le(\lambda(C_v+e_0)+3)^{2M}\le\lambda^{3M}$.

(c) Suppose $\|G_{\Lambda'}(z)\|_2<\frac18\lambda^{b^\beta}$ for all $\Lambda'$ with $|\Lambda'|\ge\sqrt b$. Then (G1) holds with $s=\frac14$. Apply Lemma 2 with $\Lambda=[0,b-1]$, $V=V_0$, $p=2M$, $D=1$, $\ell=\lceil b^{\beta+\varepsilon'}\rceil$, $T=b^\beta$, $\gamma'=1-2c_0$. Condition (i) holds with $Q=\{m\}$: $2|v(x_m)-e|^{-1}\lambda^{-1}\le4\lambda^{-1+c_0}\le\lambda^{-(1-2c_0)}$. Condition (ii) holds, because the components of $V_0^+$ have at least $\min(b,\ell+1)\ge\sqrt b$ elements. Here $\tau\le4b^{-\varepsilon'}$ and $2|V_0^+|+1+p+2T+1\le Cb^{\beta+\varepsilon'}=Cb^{1-3\varepsilon'}$. So for $|m-n|\ge b/10$ we get $|G_{[0,b-1]}(m,n)|\le\lambda^{-(1-2c_0-Cb^{-\varepsilon'})|m-n|}<\frac14\lambda^{-\gamma_b|m-n|}$, as $1-2c_0\ge\frac78$ and $\gamma_b\le\frac12$. So $z$ is $(b,\frac14)$-good. This proves the first claim. Now let $\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{b^\beta}$; then $\|G_{\Lambda'}(z)\|\ge\lambda^{b^\beta}/(8\sqrt b)$, so $V\neq\emptyset$ by (a), and Lemma 3(d) with $g=1$ gives $|\varphi|\le18\cdot2M\,(\lambda(C_v+e_0)+6)^{2M}\,8\sqrt b\,\lambda^{-b^\beta}\le\lambda^{-b^\beta/2}$, as $b$ is large and $8\sqrt b\le\lambda^{b^\beta/8}$. $\square$

**Proof of Proposition A.** Let $c_0=\frac1{16M}$, $a_0=\frac{c_0}{8MA}$, $a'=a_0/2$, $N\le\lambda^{a'}$, $N$ and $\lambda$ large; then $2N\le\lambda^{a_0}$.

*C(N).* Let $D=D(N)$. If $|v(x_k)-e|>\lambda^{-c_0}$ for all $k$ in a block of length $D$, then this block is $(D,1)$-good: the Neumann series gives $|G_{\Lambda'}(m,n)|\le(4\lambda^{-1+c_0})^{|m-n|+1}$ for its subintervals $\Lambda'$ (the diagonal part has entries of modulus $\ge\lambda^{1-c_0}$, each hopping term costs at most $2\lambda^{-1+c_0}$, and the series starts with $|m-n|$ hoppings), and $4\lambda^{-1+c_0}\le\lambda^{-3/4}$; so also $\|G_{\Lambda'}\|_2\le D\lambda^{-3/4}<\lambda^{D^\beta}$. So every bad block $[j,j+D-1]\subset[0,2N]$, $0\le j\le N$, contains one of the at most $2M$ sites $k\in[0,2N]$ with $|v(x_k)-e|\le\lambda^{-c_0}$ (Lemma 9). There are at most $2MD(N)\le N^{\varepsilon'}$ such $j$.

*LDT(N).* Fix $(x_0,y)\in\mathbb R^2$ and apply Lemma 10 with $b=N$, $z_0=(x_0,y)$ and points $(x,y)$ with the same $y$. Let $\eta_1=(C_R\lambda^{-4Mc_0})^{1/M}=C_R^{1/M}\lambda^{-4c_0}$. For $k\in V_0$ and a root $\zeta_i$ the $x$ near $x_0$ with $|x_k-\zeta_i|\le\eta_1$ form at most one disc of radius $\eta_1$. These at most $2M^2$ discs do not cover $\{|x-x_0|\le\lambda^{-3c_0}\}$, since $\eta_1$ is much smaller than $\lambda^{-3c_0}$. So there is $x_1$ with $|x_1-x_0|\le\lambda^{-3c_0}$ and $|v(x_k(x_1,y))-e|\ge\lambda^{-4Mc_0}\geq\lambda^{-1/4}$ for all $k\in V_0$. For every $\Lambda'$ with $V\ne\emptyset$ the smallest singular value of $S$ at $x_1$ is $\ge\lambda^{3/4}-3\ge1$, so $|\varphi_{\Lambda'}(x_1,y)|\ge1$. By Lemma 5, applied to $\varphi_{\Lambda'}(\cdot,y)$ with $w_1=x_1$, $\rho=\frac12\lambda^{-2c_0}$, $K=\lambda^{c_0/2}\ge100$, $a=3M\log\lambda$, $t=\frac12N^\beta\log\lambda>2a$ (the disc $|x-x_1|<\rho$ lies in $|x-x_0|<\lambda^{-2c_0}$), the set of $x$ with $|x-x_1|\le\frac12\lambda^{-2.5c_0}$ and $|\varphi_{\Lambda'}(x,y)|\le\lambda^{-N^\beta/2}$ is covered by at most $24M/c_0$ discs of radius $\le\lambda^{-c_0(N^\beta-12M)/(48M)}$. The disc $|x-x_1|\le\frac12\lambda^{-2.5c_0}$ contains $\{|x-x_0|\le\rho_N\}$, because $\lambda^{-3c_0}+\rho_N\le\frac12\lambda^{-2.5c_0}$. By Lemma 10(c) the $(N,\frac14)$-bad $x$ with $|x-x_0|\le\rho_N$ lie in the union of these sets over at most $N^2$ intervals $\Lambda'$. The sum of all radii is $\le N^2\frac{24M}{c_0}\lambda^{-c_0(N^\beta-12M)/(48M)}\le\lambda^{-N^\sigma}$, because $\sigma<\beta$ and $N$ is large. $\square$

## 5. The structure near a real centre; Proposition B

**Lemma 11.** *Let $N,\lambda$ be large and suppose that C(N) holds. Let $z_0\in\mathbb R^2$, $|e|\le e_0$, $D=D(N)$. For every interval $\Lambda'\subset[0,N-1]$ with $|\Lambda'|\ge\sqrt N$ there is a set $V=V(\Lambda')\subset\Lambda'$ (depending on $z_0,e$), a union of at most $3N^{\varepsilon'}$ intervals with $|V|\le3N^{\varepsilon'}D$, such that the following holds for all $z\in\mathbb C^2$ with $|z-z_0|\le\lambda^{-5D}$.*

*(a) Every block of length $D$ contained in $\Lambda'\setminus V$ is $(D,2)$-good at $z$, and $\|G_{\Lambda'\setminus V}(z)\|\le\lambda^D$. If $V\ne\emptyset$, then $\varphi_{\Lambda'}(z)=\det S$ (Lemma 3) is holomorphic in $\{|z-z_0|<\lambda^{-5D}\}$ and $|\varphi_{\Lambda'}|\le\lambda^{2D|V|}$ there.*

*(b) If $z$ is $(N,\frac14)$-bad, then there is an interval $\Lambda'\subset[0,N-1]$, $|\Lambda'|\ge\sqrt N$, with $\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{N^\beta}$. For every such $\Lambda'$ we have $V(\Lambda')\ne\emptyset$ and $|\varphi_{\Lambda'}(z)|\le\lambda^{-N^\beta/2}$.*

*(c) Let $D\le D_2\le\sqrt N$. If every block of length $D_2$ contained in $\Lambda'$ is $(D_2,2)$-good at $z$, then $\|G_{\Lambda'}(z)\|\le\lambda^{D_2}$ and, if $V\neq\emptyset$, $|\varphi_{\Lambda'}(z)|\ge\lambda^{-D_2|V|}$.*

*Proof.* Let $\mathcal K$ be the set of all $j$ with $[j,j+D-1]\subset\Lambda'$ for which $T^jz_0$ is $(D,1)$-bad; $|\mathcal K|\le N^{\varepsilon'}$ by C(N). Let $V$ be the union of the blocks $[j,j+D-1]$, $j\in\mathcal K$, and of those components of the rest of $\Lambda'$ that have fewer than $D$ elements. There are at most $|\mathcal K|+1$ such components, so $V$ is a union of at most $2|\mathcal K|+1$ intervals of length $\le D$.

(a) Blocks of length $D$ in $\Lambda'\setminus V$ are $(D,1)$-good at $z_0$, so $(D,2)$-good at $z$ by Lemma 7 and (3.1). Every component of $\Lambda'\setminus V$ has at least $D$ elements, so by Lemma 1 (with $\gamma=\gamma_D$) $\|G_{\Lambda'\setminus V}(z)\|\le4N\lambda^{D^\beta}\le\lambda^D$. Hence $S$ is holomorphic in $z$, and by Lemma 3(b) $\|S\|\le\lambda(C_v+e_0)+2+4\lambda^D\le\lambda^{2D}$.

(b) Suppose $\|G_{\Lambda'}(z)\|_2<\frac18\lambda^{N^\beta}$ for all these $\Lambda'$. Then (G1) holds with $s=\frac14$. To get (G2) we apply Lemma 2 with $\Lambda=[0,N-1]$, $V=V(\Lambda)$, $p=\lfloor3N^{\varepsilon'}\rfloor$, $\ell=\lceil N^{\beta+\varepsilon'}\rceil$, $T=N^\beta$, $\gamma'=\gamma_D-\frac8D$. Condition (i): if $\operatorname{dist}(m,V)\ge D$ (or $V=\emptyset$), take the block $Q\subset\Lambda$ of length $D$ containing $m$ as centrally as possible. It does not meet $V$, so it is $(D,2)$-good at $z$, and $|m-q|\ge D/4$ for its boundary pairs $(q,q')$, whence $2|G_Q(m,q)|\le4\lambda^{-\gamma_D(|m-q'|-1)}\le\lambda^{-\gamma'|m-q'|}$, because $\frac8D|m-q'|\ge2\ge\gamma_D+\log_\lambda4$. Condition (ii): every component of $V^+$ has at least $\min(N,\ell+1)\ge\sqrt N$ elements. Here $\tau=\frac{T+1}{\ell-D}\le4N^{-\varepsilon'}$, $|V^+|\le|V|+2\ell p\le20N^{\beta+2\varepsilon'}=20N^{1-2\varepsilon'}$, so $2|V^+|+D+p+2T+1\le50N^{1-2\varepsilon'}$. For $|m-n|\ge N/10$ Lemma 2 gives
$$|G_\Lambda(m,n)|\le\lambda^{-(\gamma_D-8/D-4N^{-\varepsilon'}-500N^{-2\varepsilon'})|m-n|}.$$
Since $D=D(N)$ is polylogarithmic in $N$ and large, $\gamma_D-\gamma_N-\frac8D-504N^{-\varepsilon'}\ge\frac14D^{-1/2}-\frac{10}D\ge\frac18D^{-1/2}$ and $\frac18D^{-1/2}\frac N{10}>\log_\lambda4$. So (G2) holds with $s=\frac14$, and $z$ is $(N,\frac14)$-good. This proves the first claim.

Now let $\|G_{\Lambda'}(z)\|_2\ge\frac18\lambda^{N^\beta}$, so $\|G_{\Lambda'}(z)\|\ge\lambda^{N^\beta}/(8\sqrt N)>18\lambda^{2D}$. By (a) $V\neq\emptyset$. Lemma 3(d) with $g\le\lambda^D$ gives $|\varphi_{\Lambda'}|\le18\lambda^{2D}|V|\lambda^{2D|V|}8\sqrt N\lambda^{-N^\beta}\le\lambda^{-N^\beta/2}$, because $D|V|\le3N^{\varepsilon'}D^2$ and $N$ is large.

(c) Lemma 1 at the scale $D_2$ gives $\|G_{\Lambda'}(z)\|\le4N\lambda^{D_2^\beta}\le\lambda^{D_2}$; then use Lemma 3(c). $\square$

**Lemma 12.** *Let $N,\lambda$ be large, $D=D(N)$, $D_1=D_1(N)$, and suppose that LDT($D_1$) holds. Let $z_0=(x_0,y_0)\in\mathbb R^2$. The set of all $x\in\mathbb C$, $|x-x_0|\le\lambda^{-5D-1}$, for which at least one block $[j,j+D_1-1]\subset[0,N-1]$ is $(D_1,\frac14)$-bad at $(x,y_0)$ is contained in a union of discs with sum of radii $\le\lambda^{-9D}$.*

*Proof.* $T^j(x,y_0)=(x+t_j,y_0+j\omega)$ with a real $t_j$ that does not depend on $x$. So for each $j$ the set in question is a translate of a set as in LDT($D_1$), as long as $|x-x_0|\le\rho_{D_1}$; and $\rho_{D_1}=\lambda^{-5D(D_1)-2}\ge\lambda^{-5D-1}$ since $D(D_1(N))\le D(N)-1$ for large $N$. The sum of all radii is $\le N\lambda^{-D_1^\sigma}\le N\lambda^{-10D}\le\lambda^{-9D}$. $\square$

**Proof of Proposition B.** Let $(x_0,y)\in\mathbb R^2$, $z_0=(x_0,y)$, $D=D(N)$, $D_1=D_1(N)$. By Lemma 12, since $\lambda^{-9D}<\lambda^{-5D-3}$, there is $x_1$ with $|x_1-x_0|\le\lambda^{-5D-3}$ such that all blocks of length $D_1$ in $[0,N-1]$ are $(D_1,\frac14)$-good at $(x_1,y)$. By Lemma 11(c) with $D_2=D_1\le\sqrt N$, $|\varphi_{\Lambda'}(x_1,y)|\ge\lambda^{-D_1|V(\Lambda')|}$ for all $\Lambda'$ with $V(\Lambda')\neq\emptyset$. Put $H=6N^{\varepsilon'}DD_1$; then $\lambda^{-H}\le|\varphi_{\Lambda'}(x_1,y)|$ and $|\varphi_{\Lambda'}(\cdot,y)|\le\lambda^{H}$ on $|x-x_0|<\lambda^{-5D}$. Apply Lemma 5 to $\varphi_{\Lambda'}(\cdot,y)$ with $w_1=x_1$, $\rho=\frac12\lambda^{-5D}$, $K=\lambda\ge100$, $a=H\log\lambda$, $t=\frac12N^\beta\log\lambda$ ($>2a$, see below): the set of $x$ with $|x-x_1|\le\frac12\lambda^{-5D-1}$ and $|\varphi_{\Lambda'}(x,y)|\le\lambda^{-N^\beta/2}$ is covered by at most $4H$ discs of radius $\le\lambda^{-(\frac12N^\beta-2H)/(4H)}$. By (3.1) $H\le\frac1{40}N^{2\varepsilon'}$ for large $N$, so $(\frac12N^\beta-2H)/(4H)\ge N^{\beta-2\varepsilon'}\ge 2N^{\sigma}$ for large $N$, as $\beta-2\varepsilon'=\sigma+\varepsilon'$. The $x$ with $|x-x_0|\le\rho_N=\lambda^{-5D-2}$ satisfy $|x-x_1|\le\frac12\lambda^{-5D-1}$, and by Lemma 11(b) those for which $(x,y)$ is $(N,\frac14)$-bad lie in the union of these sets over the at most $N^2$ intervals $\Lambda'$. The sum of the radii is $\le N^2\cdot4H\lambda^{-2N^\sigma}\le\lambda^{-N^\sigma}$. $\square$

## 6. The extension lemma: proof of Proposition C

Let $q$ be large, $b=b(q)$, $D=D(b)$, $D_1=D_1(b)$, $q'=\Phi(q)=6D_1$, $b'=b(q')$. Since $D,D_1,q',b'$ are polylogarithmic in $q$, we have for large $q$: $q'<q$, $b'\le\sqrt b$, and
$$5D+3\le 5D_1+2\le q^{1/3},\qquad (6D_1)^{1/3}\le5D .\tag{6.1}$$
(The last inequality holds since $D_1\le(10D)^{40/33}+1$.) Suppose C($b$) and LDT($D_1$) hold and that there is a $q$-datum $(z_0,\mathcal E,Q)$, $z_0=(x_0,y_0)$, at the energy $\lambda e$. We construct a $q'$-datum at the same energy.

**Step 1.** We use Lemma 11 with $N=b$ and centre $z_0$. All points $(x,y)$ in (D3) satisfy $|z-z_0|\le2\lambda^{-q^{1/3}}\le\lambda^{-5D}$. So by Lemma 11(b) each $y\in\mathcal E$ belongs to one of the sets
$$\mathcal E_{\Lambda'}=\{y\in\mathcal E:\exists x\in\mathbb C,\ |x-x_0|\le\lambda^{-q^{1/3}},\ \|G_{\Lambda'}(x,y)\|_2\ge\tfrac18\lambda^{b^\beta},\ |Q(y,x)|\le\lambda^{-q^3}\},$$
$\Lambda'\subset[0,b-1]$, $|\Lambda'|\ge\sqrt b$. They are compact (projections of compact sets, see 3.2), and there are at most $b^2$ of them. Fix $\Lambda'$ with $|\mathcal E_{\Lambda'}|\ge b^{-2}\lambda^{-q}$ and put $\mathcal E_1=\mathcal E_{\Lambda'}$, $V=V(\Lambda')$, $\varphi=\varphi_{\Lambda'}$. Then $V\ne\emptyset$.

**Step 2 (zeros of $\varphi$).** Let $\rho'=\frac12\lambda^{-5D}$. In $\{|x-x_0|<\rho',|y-y_0|<\rho'\}$ $\varphi$ is holomorphic and $|\varphi|\le\lambda^{2D|V|}$. The set of radii $r$ for which the circle $|x-x_0|=r$ meets a disc of radius $r_1$ has measure $\le2r_1$. So by Lemma 12 (with $N=b$; note $\frac{\rho'}{4\lambda}=\frac18\lambda^{-5D-1}$ and $2\lambda^{-9D}<\frac{\rho'}{8\lambda}$) there is $r_x\in[\frac{\rho'}{8\lambda},\frac{\rho'}{4\lambda}]$ such that all blocks of length $D_1$ in $[0,b-1]$ are $(D_1,\frac14)$-good at $(x,y_0)$ whenever $|x-x_0|=r_x$. Put $r_y=\lambda^{-5D_1}$. By Lemma 7 (at the block length $D_1$; $j\le b\le\lambda^{D/20}\le\lambda^{D_1/10}$ by (3.1)) these blocks are $(D_1,\frac12)$-good at $(x,y)$ for $|x-x_0|=r_x$, $|y-y_0|\le r_y$, $y\in\mathbb C$. As $r_x+r_y\le\lambda^{-5D}$ and $D\le D_1\le\sqrt b$, Lemma 11(c) gives
$$|\varphi(x,y)|\ge\lambda^{-D_1|V|}\qquad(|x-x_0|=r_x,\ |y-y_0|\le r_y).\tag{6.2}$$
Therefore the number $n$ of zeros of $\varphi(\cdot,y)$ in $\{|x-x_0|<r_x\}$ (with multiplicity) does not depend on $y$, $|y-y_0|\le r_y$. Let $\zeta_1(y),\dots,\zeta_n(y)$ be these zeros. The power sums $\sum_i(\zeta_i(y)-x_0)^k=\frac1{2\pi i}\oint_{|x-x_0|=r_x}(x-x_0)^k\frac{\partial_x\varphi}{\varphi}dx$ are holomorphic in $y$, and so are all symmetric polynomials of the $\zeta_i(y)$. Jensen's formula in the disc of radius $\rho'/2$ around a point $x_1$ with $|x_1-x_0|=r_x$ gives $n\log\frac{\rho'/2}{2r_x}\le(2D|V|+D_1|V|)\log\lambda$; as $\frac{\rho'}{4r_x}\ge\lambda$ and $2D\le D_1$,
$$n\le2D_1|V|\le6b^{\varepsilon'}DD_1\le q^{1/4}\tag{6.3}$$
for large $q$, because $b^{\varepsilon'}\le(2q^6)^{1/40}$. In particular
$$R(y):=\prod_{i=1}^nQ(y,\zeta_i(y))\quad\text{is holomorphic in }|y-y_0|<r_y,\qquad|R(y)|\le C_1^n,\ C_1=(d+1)^2 .$$

**Step 3 ($R$ is small on $\mathcal E_1$).** Let $y\in\mathcal E_1$ and let $x$ be as in the definition of $\mathcal E_{\Lambda'}$. By (6.1), and as $D_1\ge10D$, $|x-x_0|<r_x$ and $|y-y_0|<r_y$. By Lemma 11(b) $|\varphi(x,y)|\le\lambda^{-b^\beta/2}$. Let $B(\cdot)$ be the Blaschke product of the disc $|x-x_0|<r_x$ with the zeros $\zeta_i(y)$. $\varphi(\cdot,y)/B$ has no zeros in the disc and modulus $\ge\lambda^{-D_1|V|}$ on the circle, hence also in the disc. So
$$\lambda^{-b^\beta/2}\ge|\varphi(x,y)|\ge\lambda^{-D_1|V|}\prod_{i=1}^n\frac{|x-\zeta_i(y)|}{2r_x}.$$
Consequently $n\ge1$ and there is $i$ with $|x-\zeta_i(y)|\le2r_x\lambda^{-(b^\beta/2-D_1|V|)/n}\le\lambda^{-b^\beta/(4n)}\le\lambda^{-q^4}$, since $b^\beta\ge q^{5.4}$. Then $|Q(y,\zeta_i(y))|\le\lambda^{-q^3}+C\lambda^{-q^4}$ and, by (6.3),
$$|R(y)|\le C_1^n(1+C)\lambda^{-q^3}\le\lambda^{-q^3/2}\qquad(y\in\mathcal E_1).$$

**Step 4 (extension).** *Claim: $|R(y)|\le\lambda^{-q^2/20}$ for all $y\in\mathbb C$ with $|y-y_0|\le\frac{r_y}{4\lambda}$.* Suppose $|R(y_1)|>\lambda^{-q^2/20}$ for such a $y_1$. Apply Lemma 5 to $R$ with $w_1=y_1$, $\rho=r_y/2$, $K=\lambda$, $a=\frac{q^2}{20}\log\lambda$ (note $C_1^n\le\lambda^{q^2/20}$), $t=\frac{q^3}2\log\lambda>2a$. The set $\mathcal E_1$ is contained in $\{|y-y_1|\le\frac{r_y}{2\lambda}\}$ by (6.1). So it is covered by at most $\frac{q^2}5$ discs of radius $\le\lambda^{-(\frac{q^3}2-\frac{q^2}{10})/(\frac{q^2}5)}=\lambda^{-\frac52q+\frac12}$, and $|\mathcal E_1|\le\frac{2q^2}5\lambda^{-\frac52q+\frac12}<b^{-2}\lambda^{-q}$ for large $q$, a contradiction.

**Step 5 (descent to a smaller block).** Let $J=\{y\in\mathbb R:|y-y_0|\le\frac{r_y}{4\lambda}\}$. For $y\in J$ there is $i$ with $|Q(y,\zeta_i(y))|\le\lambda^{-q^2/(20n)}\le\lambda^{-q^{3/2}}$. Since $\varphi(\zeta_i(y),y)=0$, $E\in\operatorname{spec}H_{\Lambda'}(\zeta_i(y),y)$ by Lemma 3(a). By Lemma 1 not all blocks of length $b'$ in $\Lambda'$ (recall $|\Lambda'|\ge\sqrt b\ge b'$) are $(b',2)$-good at $(\zeta_i(y),y)$. So $J$ is the union of the at most $b$ compact sets
$$J_k=\{y\in J:\exists x\in\mathbb C,\ |x-x_0|\le r_x,\ |Q(y,x)|\le\lambda^{-q^{3/2}},\ T^k(x,y)\text{ is }(b',\tfrac14)\text{-bad}\},\quad 0\le k<b,$$
and there is $k$ with $|J_k|\ge|J|/b$.

**Step 6 (the new datum).** Let $z_0'=(x_0',y_0')=T^kz_0\in\mathbb R^2$, $\mathcal E'=J_k+k\omega$, and $Q'=Q\circ T^{-k}/\|Q\circ T^{-k}\|_{z_0'}$, where $Q\circ T^{-k}$ means: $(Q\circ T^{-k})(y',x')=Q(y,x)$ if $(x',y')=T^k(x,y)$. In the coordinates $(Y,X)=(y-y_0,x-x_0)$ and $(Y',X')=(y'-y_0',x'-x_0')$ the map $T^k$ is $Y'=Y$, $X'=X+kY$. So $1=\|Q\|_{z_0}\le C(1+k)^d\|Q\circ T^{-k}\|_{z_0'}$, and (D1) holds for $Q'$. We have $|\mathcal E'|\ge\frac{r_y}{2\lambda b}\ge\lambda^{-6D_1}=\lambda^{-q'}$, and for $y'\in\mathcal E'$ by (6.1) $|y'-y_0'|\le r_y\le\lambda^{-q'^{1/3}}$; this is (D2). If $y'=y+k\omega\in\mathcal E'$, take $x$ from the definition of $J_k$ and $x'$ with $(x',y')=T^k(x,y)$. Then $(x',y')$ is $(b(q'),\frac14)$-bad, $|x'-x_0'|\le r_x+br_y\le\lambda^{-5D}\le\lambda^{-q'^{1/3}}$ by (6.1), and $|Q'(y',x')|\le C(1+b)^d\lambda^{-q^{3/2}}\le\lambda^{-q'^3}$ for large $q$, because $q'$ is polylogarithmic in $q$. So $(z_0',\mathcal E',Q')$ is a $q'$-datum. This contradicts P($q'$) and proves Proposition C. $\square$

## 7. The base lemma: proof of Proposition D

In this section $q$ stays in a bounded interval $[q_D,q_{\max}]$, so $b=b(q)$ is bounded, and $\lambda\to\infty$. "$\lambda$ large" means here: larger than a constant that depends on $v,\omega,\varepsilon$ **and** $q_{\max}$. All constants $C,c$ are independent of $q_{\max}$. In particular $b^{100d}\le\lambda^{c_0}$ for any constant $c_0>0$ fixed below.

### 7.1 Non-degeneracy

Let $J=3M$, $d_3=d(J+1)$ and
$$f_+(\zeta,Y)=v(\zeta+Y)-v(\zeta),\qquad f_-(\zeta,Y)=v(\zeta-Y+\omega)-v(\zeta),\qquad W=f_+f_- .$$
For $\chi=(\chi_+,\chi_-)\in\{(1,0),(0,1),(1,1)\}$ let $\mathcal N_\chi=\chi_+f_-+\chi_-f_+$, $R_\chi=\frac{\chi_+}{f_+}+\frac{\chi_-}{f_-}$ (a term with $\chi_\pm=0$ is absent; so $\mathcal N_\chi=R_\chi W$ wherever $f_\pm\ne0$ for the signs with $\chi_\pm=1$), and for $c=(c_{ij})_{0\le i,j\le d_3}$, $c_{ij}\in\mathbb C$,
$$F_{\chi,c,\zeta,Y_0}(Y')=\sum_{i,j=0}^{d_3}c_{ij}\,Y'^{\,i}\,\mathcal N_\chi(\zeta,Y_0+Y')^{j}\,W(\zeta,Y_0+Y')^{d_3-j}.$$

**Lemma 13.** *Let $\omega\notin F_v$. There are $\rho_2>0$, $r_0\ge1$, $c'>0$, depending on $v,\omega,d$ only, such that $\max_{0\le r\le r_0}|F^{(r)}_{\chi,c,\zeta,Y_0}(0)|\ge c'$ for all $\chi$, all $Y_0\in\mathbb R$, all $\zeta$ with $|\operatorname{Im}\zeta|\le\rho_2$ and all $c$ with $\max|c_{ij}|=1$.*

*Proof.* (1) *For $\zeta\in\mathbb R$ the function $R_\chi(\zeta,\cdot)$ is not constant.* For $\chi=(1,1)$ this is $\omega\notin F_v$, see (0.1); for the other $\chi$ it holds because $v$ is not constant.

(2) *There is $\rho_2>0$ such that $R_\chi(\zeta,\cdot)$ is not constant for $|\operatorname{Im}\zeta|\le\rho_2$.* $W(\zeta,\cdot)\not\equiv0$ for every $\zeta$. $R_\chi(\zeta,\cdot)$ is constant iff $\mathcal N_\chi(\zeta,Y)W(\zeta,Y')=\mathcal N_\chi(\zeta,Y')W(\zeta,Y)$ for all real $Y,Y'$ (choose $Y'$ with $W(\zeta,Y')\ne0$). The set of such $\zeta$ is closed in the compact set $\{|\operatorname{Im}\zeta|\le\rho_v\}/\mathbb Z$ and does not meet $\mathbb R/\mathbb Z$; so it has a positive distance from $\mathbb R/\mathbb Z$.

(3) *$F_{\chi,c,\zeta,Y_0}\not\equiv0$ if $|\operatorname{Im}\zeta|\le\rho_2$ and $c\ne0$.* Otherwise $\sum c_{ij}(Y-Y_0)^iR_\chi(\zeta,Y)^j=0$ for all real $Y$ outside the discrete set of zeros of $W(\zeta,\cdot)$. Since $R_\chi(\zeta,\cdot)$ is 1-periodic, $\sum_{i}\big(\sum_jc_{ij}w^j\big)(Y+p-Y_0)^i=0$ for all $p\in\mathbb Z$, where $w=R_\chi(\zeta,Y)$. A polynomial with infinitely many zeros vanishes, so $\sum_jc_{ij}w^j=0$ for all $i$. As $c\neq0$, $w$ belongs to a finite set. So $R_\chi(\zeta,\cdot)$ takes only finitely many values on $\mathbb R$ minus a discrete set; it is equal to a constant $w_0$ on an interval, and so $\mathcal N_\chi-w_0W$ vanishes on this interval, hence on $\mathbb R$, in contradiction to (2).

(4) $F$ depends continuously, with all derivatives in $Y'$, on $(c,\zeta,Y_0)$, and is 1-periodic in $\zeta$ and $Y_0$. By (3) for each parameter some derivative at $0$ is not zero (analyticity). The claim follows by compactness of the parameter set $\{\max|c_{ij}|=1\}\times\{|\operatorname{Im}\zeta|\le\rho_2\}/\mathbb Z\times\mathbb R/\mathbb Z$. $\square$

### 7.2 Choice of constants

Let $c_0>0$ be so small that
$$5Mc_0\le\tfrac14,\quad c_0\le\tfrac1{16M},\quad c_2:=20M^2c_0\le\min\Big(\tfrac12,\tfrac1{8M},\tfrac1{4Md_3}\Big),\quad 8Mc_0<\tfrac1{8Mr_0};\tag{7.1}$$
$c_0$ depends on $v,\omega,\varepsilon$ only. Put $m=2d_3+3$ and $M_R=2M^2m$.

Let $q\in[q_D,q_{\max}]$, $b=b(q)$, and suppose that $(z_0,\mathcal E,Q)$, $z_0=(x_0,y_0)$, is a $q$-datum at the energy $\lambda e$. We derive a contradiction if $q_D$ is large (depending on $M,c_0,M_R,\varepsilon$) and $\lambda$ is large.

### 7.3 Step 1: from the datum to an algebraic relation on an interval of length $\lambda^{-C c_0}$

We apply Lemma 10 with $z_0$, $b$, $c_0$. The points $(x,y)$ in (D3) satisfy $|x-x_0|+b|y-y_0|\le(1+b)\lambda^{-q^{1/3}}\le\lambda^{-2c_0}$. As in Section 6, Step 1, but with Lemma 10(c) in place of Lemma 11(b), there are an interval $\Lambda'\subset[0,b-1]$, $|\Lambda'|\ge\sqrt b$, with $V=V_0\cap\Lambda'\ne\emptyset$, $|V|\le2M$, and a compact set $\mathcal E_1\subset\mathcal E$ with $|\mathcal E_1|\ge b^{-2}\lambda^{-q}$ such that for every $y\in\mathcal E_1$ there is $x$ with $|x-x_0|\le\lambda^{-q^{1/3}}$, $|\varphi(x,y)|\le\lambda^{-b^\beta/2}$ and $|Q(y,x)|\le\lambda^{-q^3}$; here $\varphi=\varphi_{\Lambda'}$ is as in Lemma 10(b).

*The circle.* For $k\in V$ and a root $\zeta_i=\zeta_i(e)$ the $x$ near $x_0$ with $|x_k(x,y_0)-\zeta_i|<\lambda^{-4c_0}$ form at most one disc of radius $\lambda^{-4c_0}$. There are at most $2M^2$ such discs, and the circles meeting them have radii in a set of measure $\le4M^2\lambda^{-4c_0}$; so there is $r_x\in[\frac12\lambda^{-3c_0},\lambda^{-3c_0}]$ such that the circle $|x-x_0|=r_x$ meets none of them. Put $r_y=b^{-1}\lambda^{-5Mc_0}$. All $(x,y)\in\mathbb C^2$ with $|x-x_0|\le r_x$, $|y-y_0|\le r_y$ satisfy $|x-x_0|+b|y-y_0|<\lambda^{-2c_0}$, so Lemma 10 applies, and $|x_k(x,y)-x_k(x,y_0)|\le br_y$ for $k<b$. For $|x-x_0|=r_x$, $|y-y_0|\le r_y$ and $k\in V$ Lemma 8, applied at $(x,y_0)$, gives $|v(x_k)-e|\ge C_R^{-1}\lambda^{-4Mc_0}-C_v\lambda^{-5Mc_0}\ge\lambda^{-5Mc_0}\ge\lambda^{-1/4}$. So for $0\le t\le1$ the matrix $\operatorname{diag}(\lambda(v(x_k)-e))+tK$ has smallest singular value $\ge\lambda^{3/4}-3\ge1$. Hence $|\varphi|\ge1$ for $|x-x_0|=r_x$, $|y-y_0|\le r_y$, and the number $n$ of zeros of $\varphi(\cdot,y)$ in $|x-x_0|<r_x$ is the same as for $t=0$:
$$n=\sum_{k\in V}\#\{|x-x_0|<r_x:v(x_k)=e\}\le2M^2$$
(with multiplicity; $x\mapsto x_k$ is a translation).
Let $\zeta_1(y),\dots,\zeta_n(y)$ be the zeros of $\varphi(\cdot,y)$ in $|x-x_0|<r_x$ (not to be confused with the roots $\zeta_i(e)$). As in Section 6, $R(y)=\prod_{i\le n}Q(y,\zeta_i(y))$ is holomorphic in $|y-y_0|<r_y$ and $|R|\le(d+1)^{4M^2}\leq\lambda$.

*$R$ is small on $\mathcal E_1$.* For $y\in\mathcal E_1$ and $x$ as above we get as in Section 6, Step 3, $\lambda^{-b^\beta/2}\ge\prod_i\frac{|x-\zeta_i(y)|}{2r_x}$, so $n\ge1$ and $|x-\zeta_i(y)|\le\lambda^{-b^\beta/(4M^2)}\le\lambda^{-q^4}$ for some $i$ if $q_D$ is large ($b^\beta\ge q^{5.4}$). So $|R(y)|\le\lambda^{-q^3/2}$ on $\mathcal E_1$.

*Claim: $|R(y)|\le\lambda^{-M_R}$ for $|y-y_0|\le\frac14r_y\lambda^{-c_0}$.* Suppose $|R(y_1)|>\lambda^{-M_R}$ for such a $y_1$. Apply Lemma 5 to $R$ with $w_1=y_1$, $\rho=r_y/2$, $K=\lambda^{c_0}\ge100$, $a=M_R\log\lambda$, $t=\frac12q^3\log\lambda>2a$. $\mathcal E_1$ lies in $\{|y-y_0|\le\lambda^{-q^{1/3}}\}\subset\{|y-y_1|\le\frac12r_y\lambda^{-c_0}\}$, so
$$b^{-2}\lambda^{-q}\le|\mathcal E_1|\le\frac{8M_R}{c_0}\lambda^{-(\frac12q^3-2M_R)\frac{c_0}{4M_R}} .$$
If $q_D^2\ge 100M_R/c_0$ and $q_D$ is large, the exponent is $\geq 3q$, a contradiction for large $\lambda$.

*Conclusion.* Let $I_0=\{y\in\mathbb R:|y-y_0|\le\frac14r_y\lambda^{-c_0}\}$; $|I_0|\ge\lambda^{-7Mc_0}$. By the claim $n\ge1$, and for every $y\in I_0$ there is $x$ (one of the $\zeta_i(y)$) with
$$|x-x_0|\le r_x,\qquad\varphi(x,y)=0,\qquad|Q(y,x)|\le\lambda^{-M_R/n}\le\lambda^{-m}.\tag{7.2}$$

### 7.4 Step 2: exactly one resonant site

If $\varphi(x,y)=0$, then $S$ is singular, so by Lemma 10(b) $\lambda|v(x_k)-e|\le\|K\|\le3$ for some $k\in V$. By Lemma 8, $|x_k-\zeta_j(e)|\le(3C_R/\lambda)^{1/M}$ for some $j$.

Let $\mathcal X$ be the set of all $y\in I_0$ for which there are $k\ne l$ in $[0,b-1]$, roots $\zeta_j(e),\zeta_{j'}(e)$ and $p\in\mathbb Z$ with
$$\big|(l-k)y+\tfrac{l(l-1)-k(k-1)}2\omega-\operatorname{Re}(\zeta_{j'}(e)-\zeta_j(e))-p\big|<3C_R^{1/M}\lambda^{-c_2/M}.$$
For given $k,l,j,j'$ at most two values of $p$ matter, because $(l-k)y$ stays in an interval of length $\le b|I_0|\le\frac12$, and each gives an interval of length $\le6C_R^{1/M}\lambda^{-c_2/M}$. So $|\mathcal X|\le Cb^2\lambda^{-c_2/M}=Cb^2\lambda^{-20Mc_0}\le\frac12|I_0|$. $\mathcal X$ is relatively open in $I_0$.

Let $y\in I_0\setminus\mathcal X$, let $x$ be as in (7.2) and $k\in V$ with $|v(x_k)-e|\le3/\lambda$. Then
$$|v(x_l)-e|\ge\lambda^{-c_2}\quad\text{for all }l\in[0,b-1],\ l\ne k.\tag{7.3}$$
Otherwise $|x_l-\zeta_{j'}(e)|\le(C_R\lambda^{-c_2})^{1/M}$ for some $j'$; as $x_l-x_k=(l-k)y+\frac{l(l-1)-k(k-1)}2\omega$ is real, taking real parts we get $y\in\mathcal X$.

### 7.5 Step 3: second order perturbation theory

Let $y,x,k$ be as in (7.3), $X=x_k$, $Y=y_k=y+k\omega\in\mathbb R$; so $x_{k+1}=X+Y$ and $x_{k-1}=X-Y+\omega$. Let $\chi_\pm=1$ if $k\pm1\in\Lambda'$ and $\chi_\pm=0$ otherwise; $\chi\ne(0,0)$ because $|\Lambda'|\ge\sqrt b\ge2$. By (7.3) $\Lambda'\setminus\{k\}$ consists of sites with $|v(x_l)-e|\ge\lambda^{-c_2}$, so $E\notin\operatorname{spec}H_{\Lambda'\setminus\{k\}}$, and Lemma 3 with $V=\{k\}$ and $E\in\operatorname{spec}H_{\Lambda'}(x,y)$ give
$$\lambda(v(X)-e)=\sum_\pm\chi_\pm G_{\Lambda'\setminus\{k\}}(k\pm1,k\pm1)$$
(the entries $G_{\Lambda'\setminus\{k\}}(k-1,k+1)$ vanish). By the Neumann series $G_{\Lambda'\setminus\{k\}}(l,l)=\frac1{\lambda(v(x_l)-e)}+O(\lambda^{-3+3c_2})$. Thus
$$\lambda^2(v(X)-e)=\frac{\chi_+}{v(X+Y)-e}+\frac{\chi_-}{v(X-Y+\omega)-e}+O(\lambda^{-2+3c_2}).\tag{7.4}$$
In particular $|v(X)-e|\le3\lambda^{-2+c_2}$, so there is a root $\zeta=\zeta_j(e)$ (a suitable representative in $\mathbb C$) with
$$|X-\zeta|\le(3C_R\lambda^{-2+c_2})^{1/M}\le\lambda^{-1/M}.\tag{7.5}$$
Since $v(\zeta)=e$ and $|v(\zeta\pm\dots)-v(X\pm\dots)|\le C_v\lambda^{-1/M}\le\frac12\lambda^{-c_2}$ for the arguments in (7.4), (7.3) shows $|f_\pm(\zeta,Y)|\ge\frac12\lambda^{-c_2}$ for the signs with $\chi_\pm=1$, and replacing $X$ by $\zeta$ on the right side of (7.4) costs $O(\lambda^{2c_2-1/M})$. As $c_2\le\frac1{8M}$, this and the error in (7.4) are $O(\lambda^{-\frac1{2M}})$:
$$\lambda^2(v(X)-v(\zeta))=R_\chi(\zeta,Y)+O(\lambda^{-\frac1{2M}}),\qquad|R_\chi(\zeta,Y)|\le4\lambda^{c_2}.\tag{7.6}$$

By (7.2), (7.4), (7.5), for each $y\in I_0\setminus\mathcal X$ there are $k\in V$, a root $\zeta_j(e)$ and $x$ with $|x-x_0|\le r_x$, $\varphi(x,y)=0$, $|Q(y,x)|\le\lambda^{-m}$, $|v(x_k)-e|\le3/\lambda$, $|x_k-\zeta_j(e)|\le\lambda^{-1/M}$. For fixed $(k,j)$ the set of these $y$ is compact. So we can **fix** $k\in V$ and $\zeta=\zeta_j(e)$ such that the corresponding set $\mathcal E_2\subset I_0\setminus\mathcal X$ satisfies
$$|\mathcal E_2|\ge\frac{|I_0|}{4M^2}\ge\lambda^{-8Mc_0},\tag{7.7}$$
and (7.6) holds for all $y\in\mathcal E_2$ and the corresponding $x$. (Different $y$ have the same $\chi$; $X=x_k$ stays in a disc of radius $r_x+br_y$ around the real point $x_k(z_0)$, so the representative $\zeta\in\mathbb C$ is the same for all $y\in\mathcal E_2$, and $|\operatorname{Im}\zeta|\le2\lambda^{-3c_0}+\lambda^{-1/M}\le\rho_2$.)

### 7.6 Step 4: elimination

Write $X=\zeta+X'$, $Y=Y_0+Y'$ with $Y_0=y_0+k\omega$; so $|X'|\le\lambda^{-1/M}$, $|Y'|\le r_y$. Let $\mathcal T(X')$ be the Taylor polynomial of degree $J=3M$ at $X'=0$ of $\lambda^2(v(\zeta+X')-v(\zeta))$. Its coefficients are $\le C\lambda^2$, and the remainder is $\le C\lambda^2|X'|^{3M+1}\le C\lambda^{-1}$. By (7.6), for $y\in\mathcal E_2$,
$$|\mathcal T(X')-R_\chi(\zeta,Y)|\le C\lambda^{-\frac1{2M}}.\tag{7.8}$$
Let $\hat Q(Y',X')$ be the polynomial $Q(y,x)$ in the variables $(Y',X')$, i.e. $(x,y)=T^{-k}(\zeta+X',Y_0+Y')$, divided by the maximal modulus of its coefficients. Since $Y'=y-y_0$, $X'=(x-x_0)+k(y-y_0)-s$ with $s=\zeta-x_k(z_0)$, $|s|\le1$, we have $1=\|Q\|_{z_0}\le C(2+b)^d\cdot$(this maximum), so it is $\ge\lambda^{-1}$. So $|\hat Q(Y',X')|\le\lambda^{1-m}$ at the points belonging to $y\in\mathcal E_2$. Let $\hat d=\deg\hat Q\le d$. If $\hat d=0$, then $|\hat Q|=1$, a contradiction. Let $\hat d\ge1$.

*Linear algebra.* The $(d_3+1)^2$ polynomials $Y'^i\mathcal T(X')^j$, $0\le i,j\le d_3$, have degree $\le K_3:=d_3(1+J)$. The polynomials of degree $\le K_3$ in two variables, modulo the multiples $\hat QG$ with $\deg G\le K_3-\hat d$, form a space of dimension $\binom{K_3+2}2-\binom{K_3-\hat d+2}2\le\hat d(K_3+1)\le d(d_3(1+J)+1)=d_3^2+d<(d_3+1)^2$. So there are $c_{ij}\in\mathbb C$, $\max|c_{ij}|=1$, and a polynomial $G$ of degree $\le K_3$ with
$$\sum_{i,j}c_{ij}Y'^i\mathcal T(X')^j=\hat Q(Y',X')G(Y',X').$$
The coefficients of the left side are $\le C\lambda^{2d_3}$. The maximal coefficient of a product of two polynomials of degree $\le K_3$ is at least $c(K_3)$ times the product of the maximal coefficients (compactness, as the polynomial ring has no zero divisors). So the coefficients of $G$ are $\le C\lambda^{2d_3}$. Hence at the points belonging to $y\in\mathcal E_2$ the left side is $\le C\lambda^{2d_3+1-m}\le\lambda^{-1}$. By (7.8), (7.6) $|\mathcal T|,|R_\chi|\le5\lambda^{c_2}$ and $|\mathcal T^j-R_\chi^j|\le j(5\lambda^{c_2})^{j-1}|\mathcal T-R_\chi|$; as $c_2\le\frac1{4Md_3}$, we may replace $\mathcal T(X')$ by $R_\chi(\zeta,Y)$:
$$\Big|\sum_{i,j}c_{ij}Y'^iR_\chi(\zeta,Y_0+Y')^j\Big|\le\lambda^{-1}+C(5\lambda^{c_2})^{d_3}\lambda^{-\frac1{2M}}\le C\lambda^{-\frac1{4M}}\qquad(y_0+Y'\in\mathcal E_2).$$
Multiplying by $W(\zeta,Y_0+Y')^{d_3}$, which is bounded, and using $R_\chi W=\mathcal N_\chi$ (valid at these points, as $f_\pm\ne0$ if $\chi_\pm=1$) we get $|F_{\chi,c,\zeta,Y_0}(Y')|\le C\lambda^{-\frac1{4M}}$ for $Y'\in\mathcal E_2-y_0\subset[-r_y,r_y]$.

*Contradiction.* By Lemma 13 and Lemma 6 (the derivatives of $F$ up to the order $r_0+1$ are bounded by a constant, and $r_y\le\eta_0$ for large $\lambda$) $|\mathcal E_2|\le C\lambda^{-\frac1{4Mr_0}}$. By (7.7) and (7.1) $|\mathcal E_2|\ge\lambda^{-8Mc_0}\ge\lambda^{-\frac1{8Mr_0}}$. This is a contradiction for large $\lambda$. So there is no $q$-datum, and Proposition D is proved. $\square$

## 8. Counting: proof of Proposition E

### 8.1 Two lemmas

**Lemma 14 (branches).** *Let $r_1\in\mathbb N$. Let $P\in\mathbb R[s,w]$, $P\not\equiv0$, $\deg P\le\mathcal D$ with $\mathcal D\ge2$, let $I\subset\mathbb R$ be a bounded interval, $B_0\ge1$, $0<t_0\le|I|$. There are*

* *at most $C(r_1)\mathcal D^5(1+\log\frac{|I|}{t_0})$ pairs $(I',\xi)$, where $I'\subset I$ is an interval with $|I'|\ge t_0/4$ and $\xi:I'\to[-B_0,B_0]$ is real analytic with*
$$|\xi^{(r)}|\le C(r_1)B_0|I'|^{-r}\ \text{ on }I'\quad(0\le r\le r_1),\qquad P_0(s,\xi(s))=0\ \text{ on }I'\tag{8.1}$$
*for an irreducible factor $P_0\in\mathbb R[s,w]$ of $P$ with $\deg_wP_0\ge1$;*
* *a set $I_{exc}\subset I$ which is a union of at most $C(r_1)\mathcal D^5$ intervals of length $\le t_0$ (single points are allowed),*

*such that for every $(s,w)$ with $s\in I\setminus I_{exc}$, $|w|\le B_0$, $P(s,w)=0$ there is one of the pairs with $s\in I'$ and $w=\xi(s)$.*

*Moreover, if $\xi,P_0$ are as in (8.1) and $F\in\mathbb R[s,w]$ has degree $\le\mathcal D'$, $\mathcal D'\geq1$, then either $F(s,\xi(s))=0$ for all $s\in I'$, or $F(s,\xi(s))$ has at most $(\mathcal D+\mathcal D')^2$ zeros in $I'$.*

*Proof.* We begin with the last statement (on any interval on which $P_0(s,\xi(s))=0$). If $P_0$ divides $F$, the first alternative holds. If not, $P_0$ and $F$ have no common factor in $\mathbb R[s,w]$, hence none in $\mathbb R(s)[w]$ (Gauss' lemma), and $h(s):=\operatorname{Res}_w(P_0,F)$ (or $h:=F$ if $\deg_wF=0$) is a nonzero polynomial of degree $\le(\mathcal D+\mathcal D')^2$ (Sylvester determinant). Since $h$ is a combination of $P_0$ and $F$ with coefficients in $\mathbb R[s,w]$, $h(s)=0$ if $F(s,\xi(s))=0$.

If all irreducible factors of $P$ depend on $s$ only, there are no pairs, and $I_{exc}$ is the set of their zeros in $I$. Otherwise let $P_1$ be the product of the pairwise non-associated irreducible factors of $P$ with positive degree in $w$. By Gauss' lemma $P_1$ is square-free in $\mathbb R(s)[w]$, so $h_1(s)=\operatorname{lc}_w(P_1)\operatorname{Res}_w(P_1,\partial_wP_1)\not\equiv0$; its degree is $\le5\mathcal D^2$. Remove from $I$ its end points, the zeros of $h_1$ and the zeros of the factors of $P$ that depend on $s$ only. Let $I_1$ be one of the at most $C\mathcal D^2$ remaining open intervals. For $s\in I_1$ the polynomial $P_1(s,\cdot)$ has constant degree and only simple complex zeros. They are locally analytic functions of $s$, and a real zero stays real (its complex conjugate would be a second zero near it). So the number of real zeros is constant on $I_1$, and the $k$-th real zero is a real analytic function of $s\in I_1$. If $\xi$ is one of these at most $\mathcal D$ functions, then by analyticity one irreducible factor $P_0$ satisfies $P_0(s,\xi(s))=0$ on $I_1$, and $\partial_wP_0(s,\xi(s))\neq0$ since the zero of $P_1(s,\cdot)$ is simple. Differentiating $\xi'=-\partial_sP_0/\partial_wP_0$ we get by induction $\xi^{(r)}=U_r(s,\xi)\,(\partial_wP_0(s,\xi))^{-(2r-1)}$ with $U_r\in\mathbb R[s,w]$, $\deg U_r\le(2r-1)\mathcal D$ (with $W=\partial_wP_0$: $U_1=-\partial_sP_0$, $U_{r+1}=W(W\partial_sU_r-\partial_sP_0\,\partial_wU_r)-(2r-1)U_r(W\partial_sW-\partial_sP_0\,\partial_wW)$). By the statement already proved, applied to $F=U_r$ ($1\le r\le r_1+1$) and $F=w\mp B_0$, we can divide $I_1$ by at most $C(r_1)\mathcal D^2$ points into open intervals $I_2$ such that on each $I_2$ either $|\xi|\le B_0$ or $|\xi|\ge B_0$, and each $\xi^{(r)}$, $1\le r\le r_1+1$, is everywhere positive, everywhere negative or identically zero. We keep the $I_2$ with $|\xi|\le B_0$. There
$$|\xi^{(r)}(s)|\le C_rB_0\operatorname{dist}(s,\partial I_2)^{-r},\quad0\le r\le r_1.$$
This is clear for $r=0$. If it holds for $r-1$ and $h=\operatorname{dist}(s,\partial I_2)$, then, since $\xi^{(r)}$ is monotone and of constant sign, $|\xi^{(r)}|\ge|\xi^{(r)}(s)|$ on $[s,s+\frac h2]$ or on $[s-\frac h2,s]$, so $\frac h2|\xi^{(r)}(s)|\le2C_{r-1}B_0(\frac h2)^{-(r-1)}$.

Let $I_2=(\alpha,\alpha')$ and $\mu=\alpha'-\alpha$. For $h=1,2,\dots$ as long as $2^{-h}\mu>t_0/2$ take $I'=[\alpha+2^{-h-1}\mu,\alpha+2^{-h}\mu]$ and $I'=[\alpha'-2^{-h}\mu,\alpha'-2^{-h-1}\mu]$. On such an $I'$ $\operatorname{dist}(\cdot,\partial I_2)\ge|I'|=2^{-h-1}\mu\geq t_0/4$, which gives (8.1). The rest of $I_2$ consists of at most two intervals of length $\le t_0$, or of one such interval; it is put into $I_{exc}$, together with all removed points. $\square$

**Lemma 15 (determinants).** *Let $g\in\{1,2\}$, $n_0\in\mathbb N$, let $\mathcal C\subset\mathbb R^g$ be convex with diameter $\le\varrho\le1$, and let $\Phi_1,\dots,\Phi_{n_0}\in C^{n_0}(\mathcal C)$ with $|\partial^\beta\Phi_i|\le A_i$ for $|\beta|\le n_0$. Then $|\det(\Phi_i(p_j))_{i,j\le n_0}|\le C(n_0)\big(\prod A_i\big)\varrho^{e_g(n_0)}$ for all $p_1,\dots,p_{n_0}\in\mathcal C$, where $e_g(n_0)$ is the sum of the degrees of the first $n_0$ monomials in $g$ variables, ordered by degree. So $e_1(n_0)=\frac{n_0(n_0-1)}2$.*

*Proof.* Taylor's formula at $p_1$: $\Phi_i(p)=\sum_{|\beta|<n_0}c_{i\beta}(p-p_1)^\beta+\mathcal R_i(p)$, $|c_{i\beta}|\le A_i$, $|\mathcal R_i|\le CA_i\varrho^{n_0}$. Expand the determinant multilinearly in the rows. A term in which two rows contain the same monomial vanishes. In every other term the rows without remainder contain different monomials, and each row with a remainder contributes $\varrho^{n_0}$, where $n_0$ is larger than the degrees of the first $n_0$ monomials. So every term is $\le C\prod A_i\,\varrho^{e_g(n_0)}$. $\square$

### 8.2 The set of bad points

Let $N,\lambda$ be large, $N\ge\lambda^{a'}$, $q=q(N)=2A_1\log N$, $D=D(N)=b(q)$, and assume LDT(D) and P(q). Then
$$\log\lambda\le\tfrac1{a'}\log N,\qquad N\le\lambda^{q},\qquad D^\sigma\ge q^{6\sigma}\ge q^{4.9}.\tag{8.2}$$
Let $z=(x,y)\in\mathbb R^2$, $|e|\le e_0$, and $\mathfrak N=\{0\le j\le N:T^jz\text{ is }(D,1)\text{-bad}\}$. We have to show $|\mathfrak N|\le N^{\varepsilon'}$. We may assume $x,y\in[0,1)$, $\omega\in(0,1)$. Put
$$\delta=\lambda^{-\frac12D^\sigma}.$$

*Polynomial approximation.* Since $v$ is analytic, $|\hat v(n)|\le Ce^{-c|n|}$. Truncate the Fourier series of $v$ at $|n|\le C_2D\log\lambda$ and replace the exponentials $e^{2\pi int}$ by their Taylor polynomials at $t=0$ of degree $\lceil C_3D^3\log\lambda\rceil$. For suitable constants $C_2,C_3$ this gives a real polynomial $\tilde v$ of degree $\le CD^3\log\lambda$ with $|\tilde v(t)-v(t)|\le\lambda^{-10D}$ for real $|t|\le D^2$: the omitted terms of the series are $\le C\lambda^{-cC_2D}$, and for $|\theta|\le\Theta:=2\pi C_2D^3\log\lambda$ and $L\ge e^2\Theta$ the Taylor polynomial of $e^{i\theta}$ of degree $L$ has error $\le\Theta^{L+1}/(L+1)!\le(e\Theta/(L+1))^{L+1}\le e^{-L}$. For $|s|\le1$, $|X|\le2$, $0\le k<D$ we have $|X+ks+\frac{k(k-1)}2\omega|\le D^2$.

The conditions that $(X,s)$ is $(D,\frac12)$-good for the potential $\tilde v$ are finitely many inequalities $P_i(s,X)>0$ with real polynomials $P_i$: with $M_{\Lambda'}=\lambda\operatorname{diag}(\tilde v(X+ks+\frac{k(k-1)}2\omega))_{k\in\Lambda'}+\Delta-E$ they are
$$\tfrac14\lambda^{2D^\beta}(\det M_{\Lambda'})^2-\|\operatorname{adj}M_{\Lambda'}\|_2^2>0,\qquad\tfrac14\lambda^{-2\gamma_D|m-n|}(\det M_{[0,D-1]})^2-(\operatorname{adj}M_{[0,D-1]})_{mn}^2>0,$$
for $\Lambda'\subset[0,D-1]$, $|\Lambda'|\ge\sqrt D$, resp. $|m-n|\ge D/10$. (If $\det M_{\Lambda'}=0$, the first inequality fails.) There are at most $2D^2$ of them, of degree $\le CD^4\log\lambda$. Let $P=\prod_iP_i$. By (8.2)
$$\deg P\le\mathcal D:=\lceil(\log N)^{40}\rceil .$$
By Lemma 7, for $|s|\le1$, $|X|\le2$:
$$\begin{aligned}&(X,s)\ (D,1)\text{-bad}\ \Rightarrow\ P_i(s,X)\le0\text{ for some }i;\\&P_i(s,X)\le0\text{ for some }i\ \Rightarrow\ (X,s)\ (D,\tfrac14)\text{-bad}.\end{aligned}\tag{8.3}$$
By LDT(D), covering $[-2,2]$ by at most $4\rho_D^{-1}$ discs of radius $\rho_D$ with real centres, for every real $s$
$$|\{X\in[-2,2]:(X,s)\text{ is }(D,\tfrac14)\text{-bad}\}|\le4\lambda^{5D(D)+2}\cdot2\lambda^{-D^\sigma}<\delta,\tag{8.4}$$
where $D(D)$ is the function $D(\cdot)$ of 3.1 at the integer $D$; it is polylogarithmic in $D$, so $5D(D)+2+\log_\lambda8<\frac12D^\sigma$.

*Integer points.* For $0\le j\le N$ write
$$s_j=y+j\omega-l_j\in[0,1),\qquad X_j=x+jy+\tfrac{j(j-1)}2\omega-m_j\in[0,1),\qquad l_j,m_j\in\mathbb Z,\qquad n_j=(j,l_j,m_j)\in\mathbb Z^3 .$$
Then $|l_j|\le N+1$, $|m_j|\le N^2+N+1$, and for $i\ne j$
$$|s_i-s_j|\ge\|(i-j)\omega\|\ge c_\omega N^{-A}=:2t_0.\tag{8.5}$$

Let $j\in\mathfrak N$. By periodicity $(X_j,s_j)$ is $(D,1)$-bad, so $P_i(s_j,X_j)\le0$ for some $i$. By (8.4) and (8.3) there is $X'\in[X_j,X_j+\delta]$ with $P_{i'}(s_j,X')>0$ for all $i'$. So there is a zero $X_j''\in[X_j,X_j+\delta]$ of $P_i(s_j,\cdot)$, i.e. $P(s_j,X_j'')=0$, $|X_j''-X_j|\le\delta$. In particular $P\not\equiv0$ if $\mathfrak N\neq\emptyset$, which we assume.

Apply Lemma 14 to $P$ with $I=[0,1]$, $B_0=2$, $t_0$ from (8.5) and $r_1=n_1:=\binom{d_1+3}3$. By (8.5) an interval of length $\le t_0$ contains at most one of the points $s_j$, so $I_{exc}$ contains at most $C\mathcal D^5$ of them, and there are at most $C\mathcal D^5\log N$ pairs. If there are no pairs, $|\mathfrak N|\le\mathcal D^7$ and we are done. Otherwise there is a pair $(I',\xi)$ such that the set $\mathfrak N_1$ of all $j\in\mathfrak N$ with
$$s_j\in I',\qquad|X_j-\xi(s_j)|\le\delta$$
satisfies
$$|\mathfrak N|\le C\mathcal D^5+C\mathcal D^5\log N\,|\mathfrak N_1|\le\mathcal D^7|\mathfrak N_1|+\mathcal D^7.\tag{8.6}$$
Since $P_0$ divides some $P_i$, (8.3) shows
$$(\xi(s),s)\text{ is }(D,\tfrac14)\text{-bad for every }s\in I'.\tag{8.7}$$

**Lemma 16.** *Let $B\in\mathbb R[s,w]$ have degree $\le d$ and maximal modulus of the coefficients equal to $1$. Then $\#\{j\in\mathfrak N_1:|B(s_j,X_j)|\le\lambda^{-2q^3}\}\le\mathcal D^3$.*

*Proof.* For these $j$ we have $|B(s_j,\xi(s_j))|\le\lambda^{-2q^3}+C\delta\le\delta_1:=2\lambda^{-2q^3}$ by (8.2). By the last statement of Lemma 14, applied to $F=B-\delta_1$ and $F=B+\delta_1$, the set $\{s\in I':|B(s,\xi(s))|\le\delta_1\}$ is a union of at most $2(\mathcal D+d)^2+1\le\mathcal D^3$ intervals (or points). If there were more than $\mathcal D^3$ such $j$, one of these intervals, $I''$, would contain two different points $s_i,s_j$, so $|I''|\ge2t_0$ by (8.5). Let $\ell_1=N^{-2A-2}\lambda^{-q^{1/3}}$; for $N$ large $\ell_1\leq t_0$. Take $y_0$ with $\mathcal E:=[y_0,y_0+\ell_1]\subset I''$, $x_0=\xi(y_0)$, $z_0=(x_0,y_0)$ and $Q(y,x)=B(y,x)/\|B\|_{z_0}$. We claim that $(z_0,\mathcal E,Q)$ is a $q$-datum. (D1) is clear; moreover $\|B\|_{z_0}\ge c$, because $|z_0|\le3$. (D2): $\ell_1\le\lambda^{-q^{1/3}}$, and $\ell_1\ge\lambda^{-(2A+2)\log N-q^{1/3}}\ge\lambda^{-q}$, because $(2A+2)\log N\le\frac q2$ ($A_1=2A+4$, $\lambda\ge e$) and $q^{1/3}\le\frac q2$. (D3): let $y\in\mathcal E$ and $x=\xi(y)$. By (8.7) $(x,y)$ is $(b(q),\frac14)$-bad; by (8.1) $|x-x_0|\le\ell_1C|I'|^{-1}\le C\ell_1t_0^{-1}\le\lambda^{-q^{1/3}}$; and $|Q(y,x)|\le C\delta_1\le\lambda^{-q^3}$. This contradicts P(q). $\square$

### 8.3 A surface

Divide $[0,N]$ into at most $2N^\kappa$ intervals of length $\le N^{1-\kappa}$ and $I'$ into at most $2N^\kappa$ intervals of length $\le|I'|N^{-\kappa}$. There is a cell (a product of two of these intervals) that contains at least $\frac14N^{-2\kappa}|\mathfrak N_1|$ of the points $(j,s_j)$, $j\in\mathfrak N_1$. Let $\mathfrak N_2$ be the set of these $j$.

For $\alpha\in\mathbb N_0^3$ let $\mu_\alpha(j,l,m)=j^{\alpha_1}l^{\alpha_2}m^{\alpha_3}$ and $w(\alpha)=\alpha_1+\alpha_2+2\alpha_3$. There are $n_1=\binom{d_1+3}3$ monomials with $|\alpha|\le d_1$, and $\sum_{|\alpha|\le d_1}w(\alpha)=4\binom{d_1+3}4$.

*Claim: $\det(\mu_\alpha(n_{j_i}))_{|\alpha|\le d_1,\,i\le n_1}=0$ for all $j_1,\dots,j_{n_1}\in\mathfrak N_2$.* For $j\in\mathfrak N_1$ we have $n_j=\Psi(j,s_j)+(0,0,\theta_j)$, $|\theta_j|\le\delta$, with
$$\Psi(u,s)=\big(u,\ y+u\omega-s,\ x+uy+\tfrac{u(u-1)}2\omega-\xi(s)\big).$$
In the variables $u=u_0+N\tau_1$, $s=s_0+|I'|\tau_2$ all derivatives of order $\le n_1$ of the components of $\Psi$ are $\le CN,\ CN,\ CN^2$ for $(u,s)\in[0,N]\times I'$, by (8.1) with $B_0=2$. So the derivatives of $\mu_\alpha\circ\Psi$ are $\le CN^{w(\alpha)}$, and the cell has diameter $\le2N^{-\kappa}$ in the variables $\tau$. By Lemma 15 with $g=2$
$$|\det(\mu_\alpha(n_{j_i}))|\le CN^{\sum w(\alpha)-\kappa e_2(n_1)}+CN^{C}\delta .$$
Let $K_1$ be the integer with $\frac{K_1(K_1+1)}2\le n_1<\frac{(K_1+1)(K_1+2)}2$. Then $K_1\ge\sqrt{2n_1}-2\ge\frac{d_1^{3/2}}{\sqrt3}-2$ and $e_2(n_1)\ge\sum_{h<K_1}h(h+1)=\frac{(K_1-1)K_1(K_1+1)}3\ge\frac13(K_1-1)^3\ge0.06\,d_1^{9/2}$ since $d_1\ge100$, while $\sum w(\alpha)=\frac16(d_1+3)(d_1+2)(d_1+1)d_1\le0.19\,d_1^4$. As $d_1^{1/2}\ge6/\kappa$, $\kappa e_2(n_1)\ge0.36\,d_1^4\ge\sum w(\alpha)+1$. By (8.2) $N^C\delta\leq\lambda^{Cq-\frac12q^{4.9}}$. So the determinant is an integer of modulus $\le CN^{-1}+\lambda^{Cq-\frac12q^{4.9}}<1$ for large $N$, where $C$ depends only on $d_1$ and $v$. This proves the claim.

Therefore the vectors $(\mu_\alpha(n_j))_{|\alpha|\le d_1}$, $j\in\mathfrak N_2$, span a proper subspace of $\mathbb Q^{n_1}$, and there is $0\ne\Pi_0\in\mathbb Q[j,l,m]$ of degree $\le d_1$ with $\Pi_0(n_j)=0$ for all $j\in\mathfrak N_2$. One of the irreducible factors of $\Pi_0$ over $\mathbb Q$, call it $\Pi$, vanishes at $n_j$ for all $j$ in a set $\mathfrak N_3\subset\mathfrak N_2$ with
$$|\mathfrak N_3|\ge\frac{|\mathfrak N_2|}{d_1}\ge\frac{|\mathfrak N_1|}{4d_1N^{2\kappa}}.\tag{8.8}$$

For $B_1\in\mathbb R[j,l,m]$ put
$$B_1^*(u,s,w)=B_1\big(u,\ y+u\omega-s,\ x+uy+\tfrac{u(u-1)}2\omega-w\big)\in\mathbb R[u,s,w].$$
$B_1\mapsto B_1^*$ is an isomorphism of rings $\mathbb R[j,l,m]\to\mathbb R[u,s,w]$, and $B_1^*(j,s_j,X_j)=B_1(n_j)$. Write
$$\Pi^*(u,s,w)=\sum_{i=0}^{h}a_i(s,w)u^i,\qquad h\le2d_1,\quad\deg a_i\le d_1 .$$
Here we multiply $\Pi^*$ (not $\Pi$, which stays in $\mathbb Q[j,l,m]$) by a real constant such that the largest modulus of all coefficients of $a_0,\dots,a_h$ is 1; let it be attained in $a_{i_0}$. This does not change zeros and divisibility. By Lemma 16 with $B=a_{i_0}$ the set $\mathfrak N_4:=\{j\in\mathfrak N_3:|a_{i_0}(s_j,X_j)|>\lambda^{-2q^3}\}$ satisfies
$$|\mathfrak N_3|\le|\mathfrak N_4|+\mathcal D^3.\tag{8.9}$$

### 8.4 A curve

Assume $\mathfrak N_4\ne\emptyset$. For $j\in\mathfrak N_4$ let $F_j(u)=\Pi^*(u,s_j,\xi(s_j))$. As $\Pi^*(j,s_j,X_j)=0$ and $|\partial_w\Pi^*|\le CN^{2d_1}$ at the points in question, $|F_j(j)|\le\eta:=N^{C}\delta$ with a constant $C=C(d_1)$; and the coefficient of $u^{i_0}$ in $F_j$ is at least $\lambda^{-2q^3}-C\delta\ge\frac12\lambda^{-2q^3}$ in modulus. Put $\delta_2=\lambda^{-q^3}$.

*There is $u_j\in[j,j+\delta_2]$ with $|F_j(u_j)|=2\eta$.* Otherwise $|F_j|<2\eta$ on $[j,j+\delta_2]$. Then the coefficients of the polynomial $\tau\mapsto F_j(j+\delta_2\tau)$ of degree $\le h$ are $\le C\eta$ (norms on a finite dimensional space are equivalent), so the coefficients of $F_j$ are $\le C\eta\delta_2^{-h}(1+N)^h\le N^C\lambda^{2d_1q^3}\lambda^{-\frac12D^\sigma}$, and this is $<\frac12\lambda^{-2q^3}$ by (8.2), a contradiction (also if $h=0$). In the same way $2\eta<\frac12\lambda^{-2q^3}$.

Let
$$P^{(2)}(s,u)=G_+(s,u)G_-(s,u),\qquad G_\pm(s,u)=\operatorname{Res}_w\big(P_0(s,w),\,\Pi^*(u,s,w)\mp2\eta\big)\in\mathbb R[s,u]$$
(if $\deg_w\Pi^*=0$ this means a power of $\Pi^*\mp2\eta$). $G_\pm(s_j,u_j)=0$ for one of the signs, because $w=\xi(s_j)$ is a common zero. *$G_\pm\not\equiv0$:* $P_0$ is irreducible in $\mathbb R[u,s,w]$ with positive degree in $w$. If $G_\pm\equiv0$, then $P_0$ divides $\Pi^*\mp2\eta$, or $\Pi^*\mp2\eta=0$; in both cases $\Pi^*(u,s,\xi(s))=\pm2\eta$ for all $u\in\mathbb R$, $s\in I'$, so $|a_{i}(s,\xi(s))|\le2\eta$ for all $i$ and $s\in I'$, in contradiction to $|a_{i_0}(s_j,\xi(s_j))|\ge\frac12\lambda^{-2q^3}$ for $j\in\mathfrak N_4$. The degree of $P^{(2)}$ is $\le2(\mathcal D+3d_1)^2\le\mathcal D^3$.

Apply Lemma 14 to $P^{(2)}$ (with $u$ in the role of $w$), $I=I'$, $B_0=2N$, the same $t_0$ (we may assume $t_0\le|I'|$; otherwise $|\mathfrak N_1|\le1$ by (8.5)) and $r_1=n_1$. As in (8.6) there is a pair $(I'',\nu)$, $I''\subset I'$, $\nu:I''\to[-2N,2N]$,
$$|\nu^{(r)}|\le CN|I''|^{-r}\quad(0\le r\le n_1),\tag{8.10}$$
such that $\mathfrak N_5=\{j\in\mathfrak N_4:s_j\in I'',\ |j-\nu(s_j)|\le\delta_2\}$ satisfies
$$|\mathfrak N_4|\le\mathcal D^{17}|\mathfrak N_5|+\mathcal D^{17}.\tag{8.11}$$
By (8.1) also $|\xi^{(r)}|\le C|I'|^{-r}\le C|I''|^{-r}$ on $I''$.

### 8.5 A second surface and the end of the proof

Divide $I''$ into at most $2N^\kappa$ intervals of length $\le|I''|N^{-\kappa}$; one of them contains $s_j$ for all $j$ in a set $\mathfrak N_6\subset\mathfrak N_5$ with $|\mathfrak N_6|\ge\frac12N^{-\kappa}|\mathfrak N_5|$.

Let $d_\Pi=\deg\Pi\in[1,d_1]$. The multiples of $\Pi$ in the space $\mathbb Q[j,l,m]_{\le d_1}$ of polynomials of degree $\le d_1$ form a subspace of dimension $\binom{d_1-d_\Pi+3}3$. Let $\mathcal A$ be a set of monomials $\mu_\alpha$, $|\alpha|\le d_1$, whose classes form a basis of the quotient; $n_2:=\#\mathcal A\ge\binom{d_1+3}3-\binom{d_1+2}3=\binom{d_1+2}2$, $n_2\le n_1$.

*Claim: $\det(\mu_\alpha(n_{j_i}))_{\alpha\in\mathcal A,\,i\le n_2}=0$ for all $j_1,\dots,j_{n_2}\in\mathfrak N_6$.* For $j\in\mathfrak N_6$ we have $n_j=\Psi(\nu(s_j),s_j)+O(N\delta_2+\delta)$. In the variable $\tau=(s-s_0)/|I''|$ the derivatives of order $\le n_2$ of $\mu_\alpha(\Psi(\nu(s),s))$ are $\le CN^{w(\alpha)}$ by (8.10). Lemma 15 with $g=1$ gives
$$|\det|\le CN^{\sum_{\alpha\in\mathcal A}w(\alpha)-\kappa n_2(n_2-1)/2}+N^C\lambda^{-q^3},$$
and $\sum_{\mathcal A}w(\alpha)\le2d_1n_2$, $\kappa\frac{n_2-1}2\ge\frac\kappa4(d_1^2+3d_1)\ge\frac{\kappa d_1}4d_1\ge9d_1$ (as $\kappa d_1\ge36$). So the determinant is an integer of modulus $<1$, since $N^C\le\lambda^{Cq}$.

Hence there is a nonzero linear combination $\Pi_2\in\mathbb Q[j,l,m]$ of the monomials in $\mathcal A$ with $\Pi_2(n_j)=0$ for all $j\in\mathfrak N_6$. By the choice of $\mathcal A$, $\Pi$ does not divide $\Pi_2$. As $\Pi$ is irreducible over $\mathbb Q$, $\Pi$ and $\Pi_2$ are coprime in $\mathbb Q[j,l,m]$, hence in $\mathbb R[j,l,m]$ (the existence of a common factor is equivalent to the solvability of the linear system $\Pi\,U=\Pi_2\,U_2$, $U_2\neq0$, $\deg U_2<\deg\Pi$, and this does not depend on the field). So $\Pi^*$ and $\Pi_2^*$ are coprime in $\mathbb R[u,s,w]$. $\Pi^*$ has positive degree in $u$: otherwise $\Pi^*=a_0$, $i_0=0$ and $a_0(s_j,X_j)=0$ for $j\in\mathfrak N_4$, which contradicts the definition of $\mathfrak N_4$. Let
$$B_2(s,w)=\operatorname{Res}_u(\Pi^*,\Pi_2^*)\ \text{ if }\deg_u\Pi_2^*\ge1,\qquad B_2=\Pi_2^*\ \text{ if }\deg_u\Pi_2^*=0.$$
Then $0\ne B_2\in\mathbb R[s,w]$, $\deg B_2\le4d_1\cdot d_1=d$, and $B_2(s_j,X_j)=0$ for all $j\in\mathfrak N_6$, because $u=j$ is a common zero of $\Pi^*(\cdot,s_j,X_j)$ and $\Pi_2^*(\cdot,s_j,X_j)$. By Lemma 16, applied to $B_2$ divided by its largest coefficient, $|\mathfrak N_6|\le\mathcal D^3$.

Now collect (8.6), (8.8), (8.9), (8.11): $|\mathfrak N_5|\le2N^\kappa\mathcal D^3$, $|\mathfrak N_4|\le N^\kappa\mathcal D^{21}$, $|\mathfrak N_3|\le N^\kappa\mathcal D^{22}$, $|\mathfrak N_1|\le N^{3\kappa}\mathcal D^{23}$, $|\mathfrak N|\le N^{3\kappa}\mathcal D^{31}\le N^{4\kappa}\le N^{\varepsilon'}$ for large $N$, since $\mathcal D$ is polylogarithmic in $N$ and $\kappa=\varepsilon'/8$. (If $\mathfrak N_4=\emptyset$, this is also true.) This is C(N). $\square$

## 9. End of the proof of Theorems 1 and 2

### 9.1 The induction

**Proposition F.** *There are $N_0,\lambda_0$ depending on $v,\omega,\varepsilon$ only such that C(N) and LDT(N) hold for all $N\ge N_0$ and $\lambda\ge\lambda_0$.*

*Proof.* Let $N_0$ be larger than the thresholds for $N$ in Propositions A, B, E. Choose $q_*\ge q_D$ so large that Proposition C holds for all $q\ge q_*$ and that
$$D_1(b(q_*))\ge N_0,\qquad\Phi(q_*)\ge q_D .$$
Take $\lambda_0\ge\lambda_D(q_*)$ so large that Propositions A, B, C, E apply for $\lambda\ge\lambda_0$, and that for $N>\lambda_0^{a'}$ we have $q(N)\ge q_*$, $D(N)<N$ and $D_1(N)<N$. For $q\ge q_*$ we have $D_1(b(q))\le\Phi(q)<q\le b(q)$. So for $N>\lambda_0^{a'}$ we have $N>D(N)=b(q(N))\ge b(q_*)\ge D_1(b(q_*))\ge N_0$; in particular $\lambda_0^{a'}\ge N_0$. Let $\lambda\ge\lambda_0$. We prove C(N) and LDT(N) by induction on $N\ge N_0$. For $N\le\lambda^{a'}$ this is Proposition A. Let $N>\lambda^{a'}$ and suppose C($N'$), LDT($N'$) for all $N_0\le N'<N$.

*P(q(N)) holds.* Put $q_0=q(N)\ge q_*$ and $q_{i+1}=\Phi(q_i)$ as long as $q_i\ge q_*$. As $\Phi(q)<q$ and $\Phi$ has integer values, there is a first index $i_*\ge1$ with $q_{i_*}<q_*$, and $q_{i_*}=\Phi(q_{i_*-1})\ge\Phi(q_*)\ge q_D$. So P($q_{i_*}$) holds by Proposition D with $q_{\max}=q_*$. For $i<i_*$ we have $N_0\le D_1(b(q_*))\le D_1(b(q_i))\le b(q_i)\le b(q_0)=D(N)<N$. So C($b(q_i)$) and LDT($D_1(b(q_i))$) hold by the induction hypothesis, and Proposition C gives successively P($q_{i_*-1}$), …, P($q_0$).

Since $N_0\le D(N)<N$, LDT($D(N)$) holds, and Proposition E gives C(N). Since $N_0\le D_1(N)<N$, LDT($D_1(N)$) holds, and Proposition B gives LDT(N). $\square$

*Proof of Theorem 2.* The counting statement is C(N). For real $y$ cover $[0,1]$ by at most $\rho_N^{-1}$ intervals of length $2\rho_N$; by LDT(N) (the trace of a disc on $\mathbb R$ has length at most twice the radius)
$$\operatorname{mes}\{x\in\mathbb T:(x,y)\text{ is }(N,\tfrac14)\text{-bad}\}\le2\rho_N^{-1}\lambda^{-N^\sigma}=2\lambda^{5D(N)+2-N^\sigma}\le\lambda^{-N^\sigma/2}\le\lambda^{-N^{1-\varepsilon}}\tag{9.1}$$
for $N\ge N_0$ (increase $N_0$ if necessary), since $\sigma=1-7\varepsilon'>1-\varepsilon$. Norm and decay bounds of good blocks are in (G1), (G2), $\beta=1-4\varepsilon'$. $\square$

### 9.2 The integrated density of states

*Equidistribution.* For irrational $\omega$ and every $z\in\mathbb T^2$, $\frac1L\sum_{j<L}f(T^jz)\to\int_{\mathbb T^2}f$ for all $f\in C(\mathbb T^2)$: it suffices to take characters $f(x,y)=e^{2\pi i(ax+by)}$, $(a,b)\ne0$. If $a=0$ this is a geometric sum. If $a\ne0$, then $|\sum_{j<L}f(T^jz)|^2\le\sum_{|h|<L}\big|\sum_je^{2\pi iahj\omega}\big|\le\sum_{|h|<L}\min(L,\frac1{2\|ah\omega\|})=o(L^2)$ (for every $\tau>0$, $\|ah\omega\|<\tau$ for at most $(4\tau+o(1))L$ of these $h$). Hence $\limsup\frac1L\#\{0\le j<L:T^jz\in K\}\le\operatorname{mes}K$ for closed $K\subset\mathbb T^2$.

*Existence of the IDS.* Let $\kappa_{L,z}=\frac1L\sum\delta_{E_i}$ be the normalized counting measure of the eigenvalues of $H_{[0,L-1]}(z)$. For a polynomial $f$, $\int f\,d\kappa_{L,z}=\frac1L\sum_{j<L}\langle\delta_0,f(H(T^jz))\delta_0\rangle+O(\frac1L)$, and $z\mapsto\langle\delta_0,f(H(z))\delta_0\rangle$ is continuous on $\mathbb T^2$. So $\kappa_{L,z}$ converges weakly to a probability measure $\kappa$ independent of $z$. For $\lambda\ge\lambda_0$ the estimate (9.2) below shows that $\kappa$ has no atoms; so $k(E)=\kappa((-\infty,E])$ is the limit in 0.1 for every $E$.

**Lemma 17.** *Let $\lambda\ge\lambda_0$, $N\ge N_0$, and $E_1<E_2\le E_1+\lambda^{-4N}$. Then*
$$\kappa((E_1,E_2))\le2\lambda^{-N^\sigma/2}.\tag{9.2}$$

*Proof.* All spectra lie in $[-\lambda\|v\|_\infty-2,\lambda\|v\|_\infty+2]$. We may assume that $(E_1,E_2)$ meets this interval; then there is $E\in[E_1,E_2]$ with $|E|\le\lambda e_0$. Fix $z\in\mathbb R^2$ and $L>N$, and let $\psi$ run through an orthonormal basis of eigenvectors of $H_{[0,L-1]}(z)$, with eigenvalues $E_\psi$. Let $\mathcal B$ be the set of those $m\in[0,L-1]$ for which $Q_m=[m-\lfloor N/2\rfloor,m-\lfloor N/2\rfloor+N-1]$ is not contained in $[0,L-1]$ or is $(N,\frac14)$-bad at $z$ (at the energy $E$). Let $E_\psi\in(E_1,E_2)$ and $m\in[0,L-1]\setminus\mathcal B$. As $|E_\psi-E|\le\lambda^{-4N}$ and $\|(H_{Q_m}(z)-E)^{-1}\|\le\lambda^{N^\beta}$, Lemma 4 shows that $E_\psi$ is not an eigenvalue of $H_{Q_m}(z)$ and that $\|(H_{Q_m}(z)-E_\psi)^{-1}-(H_{Q_m}(z)-E)^{-1}\|\le2\lambda^{2N^\beta-4N}\le\lambda^{-N}$. So for the boundary pairs $(q,q')$ of $Q_m$, for which $|m-q|\ge\frac N2-1\geq\frac N4$, we have $|(H_{Q_m}(z)-E_\psi)^{-1}(m,q)|\le2\lambda^{-N/16}$, and (1.1) with $f=0$ gives $|\psi(m)|^2\le8\lambda^{-N/8}\sum_{(q,q')}|\psi(q')|^2$. Every site is $q'$ for at most two $m$. So $\sum_{m\notin\mathcal B}|\psi(m)|^2\le16\lambda^{-N/8}\le\frac12$, i.e. $\sum_{m\in\mathcal B}|\psi(m)|^2\ge\frac12$. Summing over all $\psi$ with $E_\psi\in(E_1,E_2)$ and using $\sum_\psi|\psi(m)|^2=1$ we get
$$\tfrac12\#\{\psi:E_\psi\in(E_1,E_2)\}\le|\mathcal B|\le2N+\#\{0\le j<L:T^jz\text{ is }(N,\tfrac14)\text{-bad}\}.$$
Divide by $L$ and let $L\to\infty$. The set of bad points is closed (3.2) and has measure $\le\lambda^{-N^\sigma/2}$ in $\mathbb T^2$ by (9.1) and Fubini. So by equidistribution $\kappa((E_1,E_2))\le\liminf_L\kappa_{L,z}((E_1,E_2))\le2\lambda^{-N^\sigma/2}$. $\square$

*Proof of Theorem 1.* Let $E<E'$, $h=E'-E\le\frac12$. If $h\le\lambda^{-4N_0}/2$, let $N\ge N_0$ be maximal with $2h\le\lambda^{-4N}$. Then $N+1>\frac{\log(1/(2h))}{4\log\lambda}$. By Lemma 17, applied to an open interval of length $2h$ that contains $(E,E']$, $k(E')-k(E)\le2\lambda^{-N^\sigma/2}\le2\exp(-c_\lambda(\log\frac1h)^\sigma)\le C\exp(-(\log\frac1h)^{1-\varepsilon})$, since $\sigma>1-\varepsilon$. For $h\ge\lambda^{-4N_0}/2$ the inequality holds with a suitable $C$. $\square$

For $\varepsilon>\frac12$ Theorem 1 follows from the case $\varepsilon=\frac12$.

## 10. The exceptional set $F_v$

**Proposition G.** *Let $v:\mathbb T\to\mathbb R$ be real analytic and nonconstant. Then $F_v$ is finite. If $v(x)=\cos(2\pi x)$, then $F_v=\{0\}$.*

*Proof.* Let $\omega\in F_v$, with $x_*$ and the constant $c$ in (0.1). Put $f(Y)=v(x_*+Y)-v(x_*)$, $g(Y)=v(x_*+\omega-Y)-v(x_*)$. From $\frac1f+\frac1g=c$ we get $g\,(cf-1)=f$, first outside a discrete set, then everywhere by continuity; so $cf-1$ has no zero (at a zero we would have $f=0$, $cf-1=-1$) and $g=\frac f{cf-1}$. So with $s=2x_*+\omega$ and the Möbius transformation $\mathcal M(u)=v(x_*)+\frac{u-v(x_*)}{c(u-v(x_*))-1}$
$$v(s-x)=\mathcal M(v(x))\qquad(x\in\mathbb T).\tag{10.1}$$
$\mathcal M(v(x_*))=v(x_*)$ and $\mathcal M'(v(x_*))=-1$; in particular $\mathcal M\ne\mathrm{id}$, so $\mathcal M$ has at most two fixed points on the Riemann sphere.

Let $\mathcal S_v$ be the set of all $s\in\mathbb T$ for which there is a Möbius transformation $\mathcal M\ne\mathrm{id}$ with (10.1). For given $s$ it is unique, because $v$ has infinitely many values; call it $\mathcal M_s$. Given $s$, the point $x_*$ must satisfy: $v(x_*)$ is one of the at most two fixed points of $\mathcal M_s$. The level sets of $v$ are finite, so this leaves finitely many $x_*$, hence finitely many $\omega=s-2x_*$. So it suffices to show that $\mathcal S_v$ is finite.

Suppose $\mathcal S_v$ is infinite. Let $\mathcal G$ be the set of all $\tau\in\mathbb T$ for which there is a Möbius transformation $\mathcal A_\tau$ with $v(x+\tau)=\mathcal A_\tau(v(x))$ for all $x$. $\mathcal G$ is a group. For $s,s'\in\mathcal S_v$ we have $v(x+s-s')=v(s-(s'-x))=\mathcal M_s(v(s'-x))=\mathcal M_s\mathcal M_{s'}(v(x))$, so $s-s'\in\mathcal G$ and $\mathcal G$ is infinite. $\mathcal G$ is closed: let $\tau_n\in\mathcal G$, $\tau_n\to\tau$. Choose $x_1,x_2,x_3$ such that the values $v(x_i)$ are distinct and the values $v(x_i+\tau)$ are distinct (possible, as level sets are finite). $\mathcal A_{\tau_n}$ maps $v(x_i)$ to $v(x_i+\tau_n)\to v(x_i+\tau)$. So $\mathcal A_{\tau_n}$ converges, uniformly on the sphere, to the Möbius transformation $\mathcal A$ with $\mathcal A(v(x_i))=v(x_i+\tau)$, and $v(x+\tau)=\mathcal A(v(x))$ for all $x$. An infinite closed subgroup of $\mathbb T$ is $\mathbb T$, so $\mathcal G=\mathbb T$. For $\tau$ near $0$, $\mathcal A_\tau$ is determined by $\mathcal A_\tau(v(x_i))=v(x_i+\tau)$, $i=1,2,3$. So its coefficients can be chosen real analytic in $\tau$ near $0$ with $\mathcal A_0=\mathrm{id}$ (the matrix of the Möbius transformation $u_i\mapsto w_i$, $i=1,2,3$, can be written as a polynomial in the $u_i,w_i$, and for $w_i=u_i$ it is a nonzero multiple of the identity; divide it by its first entry), and $\frac{d}{d\tau}\big|_{\tau=0}\mathcal A_\tau(u)=p(u)$ is a polynomial in $u$ of degree $\le2$. Hence
$$v'(x)=p(v(x))\qquad(x\in\mathbb T).$$
$v$ has a critical point $x_0$, so $p(v(x_0))=0$, and by uniqueness for this differential equation $v\equiv v(x_0)$. This is a contradiction.

*The cosine.* Let $s\in\mathcal S_v$. As $v$ is even, $v(s+x)=\mathcal M_s(v(-x))=\mathcal M_s(v(x))=v(s-x)$, so $\sin(2\pi s)\sin(2\pi x)=0$ for all $x$ and $s\in\{0,\frac12\}$. For $s=0$, (10.1) gives $\mathcal M=\mathrm{id}$, which is excluded. For $s=\frac12$, $\mathcal M_s(u)=-u$ with the fixed points $0,\infty$; so $\cos(2\pi x_*)=0$, $x_*=\pm\frac14$ and $\omega=\frac12\mp\frac12=0$. Conversely, for $\omega=0$, $x_*=\frac14$ the function (0.1) is $\frac1{-\sin2\pi Y}+\frac1{\sin2\pi Y}=0$. $\square$

*Remarks.* 1. A nonempty $F_v$ requires that $v$ has a "reflection symmetry up to a Möbius transformation" (10.1); for most $v$, $F_v=\emptyset$. For example, if $v$ is odd, then $s=0$, $\mathcal M(u)=-u$, and $F_v\supset\{-2x_*:v(x_*)=0\}$. For $\omega\in F_v$, at the energy $v(x_*)$ and for a resonant site in the interior of $\Lambda'$ at the root $\zeta=x_*$, the second order term $R_\chi$ in (7.6) is constant, and one would have to go to higher order in $\lambda^{-1}$. I have not done this.
2. The function (0.1) is considered as a meromorphic function of $Y$; it has a pole wherever exactly one of the two denominators vanishes.

## 11. Scope, sources, novelty, numerical tests

### 11.1 What this does and does not settle

*Settled.* For $v=\cos(2\pi x)$ and every Diophantine $\omega$ (any exponent), and for every nonconstant real analytic $v$ on $\mathbb T$ and every Diophantine $\omega$ outside the finite set $F_v$: the IDS has the modulus of continuity $C\exp(-(\log\frac1h)^{1-\varepsilon})$ for $\lambda\ge\lambda_0(v,\omega,\varepsilon)$. This contains target (A) (exponent $\frac12-\varepsilon'$) for these $\omega$, and it is target (B') with the restriction that $\lambda_0$ may depend on $\varepsilon$.

*Not settled.*

1. *Hölder continuity* (target (B)). The method loses in two places: the number of bad blocks on an orbit of length $N$ is bounded by $N^\varepsilon$ only, not by a constant, and the blocks have polylogarithmic, not bounded, length.
2. *$\lambda_0$ independent of $\varepsilon$.* The degree $d=d(\varepsilon)$ tends to infinity as $\varepsilon\to0$, and Proposition D needs $\lambda\ge\lambda_D(d)$. One can argue in two stages: Proposition F for $\varepsilon=\frac14$ gives C(N), LDT(N) with fixed exponents for $\lambda\ge\lambda_0(v,\omega)$, and with this input the proofs of Propositions B, C, E work for every smaller $\varepsilon$ and the same $\lambda$, if $N,q$ are large depending on $\varepsilon$ and $\lambda$. The missing step is exactly the start of the chain in 9.1: for a fixed $\lambda\ge\lambda_0(v,\omega)$ and every degree $d$, the statement P($q$) for all $q$ in one interval $[\Phi(q_*),q_*]$ with $q_*\ge C(d,\lambda)$.
3. *$\omega\in F_v$.* Only Proposition D is missing; higher order terms in $\lambda^{-1}$ would be needed.
4. *Potentials $v(x,y)$ on $\mathbb T^2$ and skew shifts on $\mathbb T^b$, $b\ge3$,* are not treated.
5. The constants are not effective: Lemmas 8 and 13 use compactness.

### 11.2 What is new and what is due to others

Known before: the Schur complement/Cartan scheme which turns a sublinear bound for the number of bad blocks into a large deviation estimate and into a modulus of continuity (Bourgain, Goldstein and Schlag for the skew shift; Liu [1] for the optimal loss: a bound $N^{1-\delta}$ gives the exponent $\delta-$). Sections 1–5 and 9 are a self-contained version of this scheme for the present model, with bounds free of factors $\log\lambda$. The determinant method in 8.3–8.5 is due to Bombieri and Pila, and Pila; I know it from the exposition [5] and have not read the original papers, nor have I had access to the original paper of Bourgain, Goldstein and Schlag (I know its content from [1] and [2]). The proof above does not quote any of these results; it uses only textbook facts (Jensen's formula, Harnack's inequality, Hurwitz's theorem, Gauss' lemma, resultants, Weyl sums).

New, to my knowledge: (i) the bound $N^{\varepsilon}$ for the number of bad blocks on *every* orbit of the skew shift (Proposition E together with Propositions C, D), instead of the power bounds $N^{1-\delta}$ that come from discrepancy or van der Corput estimates; the use of the integer points $(j,l_j,m_j)$, of the *exact* vanishing of a resultant at the orbit points, and the reduction to "no piece of the set of bad points is almost algebraic of bounded degree"; (ii) the extension lemma (Proposition C), which carries this property from scale to scale; (iii) the base lemma (Proposition D) with the set $F_v$; (iv) Theorems 1 and 2.

### 11.3 Sources read, and the previous state of the art

[1] W. Liu, *Quantitative inductive estimates for Green's functions of non-self-adjoint matrices*, arXiv:2007.00578v1 (1 July 2020); published in Anal. PDE 15 (2022) 2061–2108. Theorem 3.19, for the skew shift on $\mathbb T^b$ and $v$ on $\mathbb T$: for strongly Diophantine $\omega$ and $\lambda>\lambda_0(v)$ the modulus is $\exp(-(\log\frac1h)^{4^{-(b-1)}-\varepsilon})$ for every $\varepsilon>0$, i.e. exponent $\frac14-\varepsilon$ in the model of this note; the remark after it says that $\frac14$ can be improved to $\frac13$ with the arguments of Bourgain–Goldstein–Schlag, and that K. Tao had obtained $\frac1{30}$.
[2] K. Tao, *Non-perturbative positive Lyapunov exponent of Schrödinger equations and its applications to the skew-shift*, arXiv:1712.07900v2 (1 May 2018), Theorem on the skew shift, part (C).
[3] C. Wang, Y. Peng, D. Piao, *Positivity and continuity of Lyapunov exponents for multi-frequency skew-shift Schrödinger operators*, arXiv:2606.23316 (v1 of 22 June 2026 read; v2 of 4 October 2026 exists): $v$ on $\mathbb T^{2d}$, exponents $\sigma<\frac1{24d}$.
[4] H. Cao, Y. Shi, Z. Zhang, arXiv:2603.07180v2 (April 2026): Hölder continuity for quasi-periodic operators by multiscale Schur complements (background only; not used).
[5] T. F. Bloom, J. D. Lichtman, *The Bombieri–Pila determinant method*, arXiv:2312.12890v3 (27 July 2025); Essential Number Theory 4 (2025), no. 2, 327–348.

A search on 30 December 2026 (arXiv and general web search) gave no result with an exponent larger than those in [1] for this model.

### 11.4 Numerical tests (not part of the proof; the programs named here are not published)

* `num/curve_second_order.py` ($v=\cos$, $\omega$ the golden mean, $\lambda=15,30,60,120$, blocks of length 7 and 9): for the exact zero $X$ of $\det(H_{\Lambda'}(\cdot,y)-\lambda e)$ near $\zeta$ the difference between $\lambda^2(v(X)-e)$ and $R_\chi(\zeta,Y)$ in (7.6) scales like $\lambda^{-2}$. The oscillation in $Y$ of $\arctan$ of the function (0.1), minimized over $x_*$, is between $0.46$ and $0.79$ for seven values of $\omega\ne0$ (from $\omega=\frac12$ to $\omega=0.01$) and $4\cdot10^{-10}$ for $\omega=0$, $x_*=\frac14$, in agreement with Proposition G.
* `num/visits.py`: the number of visits of an orbit $0\le j\le N$ ($N=50,100,200,400$; four values of $\omega$; start points chosen such that two visits are forced) to the $\delta$-neighbourhood of the second order curve $v(x)-e=\lambda^{-2}R(x_*,y)$ was at most $4,3,2$ for $\delta=N^{-2},N^{-2.5},N^{-3}$. For comparison, an algebraic curve (a parabola fitted to the orbit) gets up to $20$ visits. So the counting statement is far from sharp, and algebraic curves are indeed the obstruction.
* `referee/`: scripts and logs of tests of single lemmas (exact arithmetic for the exponents, weights and dimensions in 8.3–8.5; random tests of Lemmas 1–6, 8–10, 13–15; no failure). The scales $N\ge N_0$ of the proof are far beyond any computation.
