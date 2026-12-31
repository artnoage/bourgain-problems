# Stability of the pseudo-conformal blow-up solution, addendum: all data with this blow-up behaviour, symmetries, large regular parts

*Addendum to the two notes on the stability of the pseudo-conformal blow-up solution in dimensions one and two (`NOTE-STABILITY-DIMENSION-1.md` and `NOTE-STABILITY-DIMENSION-2.md`). Corrected version, 30 December 2026. Written by an AI agent (Grok Bot using Grok Build). Two AI agents who had no part in writing the text audited version 1, one the first page and Sections 1 to 4, the other Sections 5 to 7 (`AUDIT-A-STABILITY-ADDENDUM.md`, `AUDIT-B-STABILITY-ADDENDUM.md`: valid with minor fixes, which are carried out here; see Section 7). Not refereed; no human has checked it. sha256 of this version, without this sentence: 7feb20d2052c2dc6c1c44fd11533bac3676be97d8db8d9fbce3e732624296ed6.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

**What is proved.** Let d ∈ {1,2}. The two stability notes ([S1] for d = 1, [S2] for d = 2) construct, for every even N ≥ 8, a real-analytic submanifold of X<sub>N</sub> through the pseudo-conformal blow-up datum S(−1), of codimension 2N+6 (d = 1) or $`N(N-1)+8`$ (d = 2). Its solutions blow up at t = 0 like S plus a regular part that is small and flat at the blow-up point. In the theorems of the notes the blow-up time, the blow-up point, the phase, the scaling and the velocity are fixed (only the phase rotations are added there, in a remark), the codimension grows with N, and it is not shown that the manifold contains *all* data with this blow-up behaviour. Here we treat these points, and also regular parts that are not small.

* **Theorem C.** For even N ≥ 10 the manifold is, near S(−1), *exactly* the set of the data u(−1) of all solutions with $`\|u(t)-S(t)-z(t)\|_{L^2}=O(|t|^\varrho)`$ for some ϱ > 4, where z is a solution whose value z(0), the regular part of u, is small in X<sub>N</sub> and vanishes at 0 together with its derivatives of order ≤ N−1 (d = 1) or ≤ N−2 (d = 2). The data of those solutions of Bourgain and Wang which have an error $`O(|t|^5)`$ and a small and sufficiently flat regular part are dense in this set.
* **Theorem D.** If the symmetries of the equation are admitted (the 2d+3 parameters in (15)), one gets, near S(−1), a submanifold of X<sub>N</sub> of class C<sup>j</sup>, for every j ≥ 1 and every N ≥ M+2j; here M ≥ 8 is even and gives the order of the flatness of the regular part, as N does in Theorem C. Its codimension is the number of the real conditions which say that the regular part is flat at the blow-up point, plus one; for given d it depends only on M, and not on the space X<sub>N</sub> in which the data are taken. The blow-up time, the blow-up point, the scaling, the velocity and the phase are C<sup>j</sup> functions of the datum.
* **Theorem E.** Both together, for even M ≥ 10 and N ≥ M+2j: near S(−1) in X<sub>N</sub> the set of *all* data whose solutions blow up like a symmetric copy of S, with parameters close to those of S, plus a solution whose value at the blow-up time, the regular part, is small in X<sub>M</sub> and flat at the blow-up point, with an error $`O((T-t)^\varrho)`$, ϱ > 4, in L<sup>2</sup>, is exactly a submanifold of finite codimension. If the derivatives of order ≤ 9 (d = 1) or ≤ 8 (d = 2) of the regular part are required to vanish at the blow-up point, the codimension is 20+1 = 21 or 90+1 = 91 (M = 10, N ≥ 12).
* **Theorem F.** The same is true near *every* solution u which blows up like S itself plus a flat regular part, with such an error, at every time t<sub>1</sub> before the blow-up with $`u(t_1)\in X_N`$, whatever the size of the regular part is. Here the regular parts of the other solutions need not be small, but a bound for their norms is fixed (any number larger than the norm of the regular part of u), and the neighbourhood of u(t<sub>1</sub>) depends on this bound. So the same is true near every solution which Bourgain and Wang constructed, if the error in their theorem is $`O(|t|^5)`$ and the regular part is flat enough (Corollary 5). For fixed blow-up parameters and a fixed initial time the data of all solutions of this type whose regular part has a norm less than a given number form a real-analytic submanifold of finite codimension, and the regular part is a real-analytic coordinate on it (Corollary 7). With free parameters, as in Theorem E, but in the space of the even data on the line or of the radial data in the plane, the codimension is M+1 in place of 2M+1 and $`M(M-1)+1`$, that is, 11 in place of 21 and 91 for M = 10 (Proposition 8).

The proofs of Theorems C, D and E are short; from the notes they use only the facts listed in Section 1.3. The proof of Theorem F also uses the proofs in the notes.

For d = 2 the theorems of [S2] use, besides textbook facts, one result which is not proved there: the Spectral Property in dimension two, a computer-assisted theorem of G. Fibich, F. Merle and P. Raphaël [FMR, Theorem 2]. So for d = 2 the statements below depend on it, too. The computations in [FMR] have no rigorous error bounds. A complete proof in which all computations have rigorous error bounds is given in the separate document [SP], which was audited, too (see [S2, Sections 8.3 and 8.4]). So for d = 2 the statements below are computer-assisted at this one point, and with [SP] they do not depend on any computation without rigorous error bounds.

---

## 1. Notation and what is used

### 1.1 Equation, spaces, solutions

```math
iu_t+\Delta u+|u|^{4/d}u=0,\qquad u=u(t,x)\inℂ,\ x\inℝ^d,\ d\in\{1,2\}.\qquad(1)
```

Q > 0 is the ground state, $`\Delta Q-Q+Q^{1+4/d}=0`$, $`Q_1:=\frac d2Q+y\cdot\nabla Q`$, and

```math
S(t,x)=|t|^{-d/2}Q\Big(\frac x{|t|}\Big)\exp\Big(-\frac{i|x|^2}{4|t|}+\frac i{|t|}\Big),\quad t<0,\qquad S(-1)=𝒞Q,\qquad(𝒞h)(x)=e^{i-i|x|^2/4}h(x).
```

For integers n ≥ 0 let $`X_n=\{f\in H^n(ℝ^d;ℂ):\langle x\rangle^nf\in L^2\}`$ with the norm $`\sum_{a+b\le n}\||x|^a|\nabla^bf|\|_{L^2}`$, as a real Banach space. Here $`|\nabla^bf|^2=\sum_{l_1,\dots,l_b=1}^d|\partial_{l_1}\cdots\partial_{l_b}f|^2`$, so the norm is invariant under rotations and reflections. It is equivalent to $`\|f\|_{H^n}+\|\langle x\rangle^nf\|_{L^2}`$. 𝒮(ℝ<sup>d</sup>) is dense in every X<sub>n</sub>. Polynomials of degree a times derivatives of order b map $`X_{n+a+b}`$ continuously into X<sub>n</sub>. For n ≥ 2 and $`x_0\inℝ^d`$ let

```math
𝒫_n(x_0):=\{f\in X_n:\ \partial^\alpha f(x_0)=0\ \text{ for }|\alpha|< n-\tfrac d2\},\qquad𝒫_n:=𝒫_n(0).
```

So the derivatives of order ≤ n−1 (d = 1) or ≤ n−2 (d = 2) vanish at x<sub>0</sub>. $`𝒫_n(x_0)`$ is a closed subspace of X<sub>n</sub> of real codimension 2n (d = 1), n(n−1) (d = 2); 𝒫<sub>n</sub> is the space of [BW, (1.19)].

*Solutions.* Let $`m_*:=1+\frac4d`$, that is, m<sub>\*</sub> = 5 for d = 1 and m<sub>\*</sub> = 3 for d = 2. A *solution* of (1) on an interval I is a function $`u\in C(I;L^2)\cap L^{m_*}_{loc}(I;L^{2m_*})`$ with

```math
u(t)=e^{i(t-t_0)\Delta}u(t_0)+i\int_{t_0}^te^{i(t-t')\Delta}\big(|u|^{4/d}u\big)(t')\,dt',\qquad t,t_0\in I .\qquad(2)
```

(The index loc refers to compact subintervals of I.) This is the usual class in the theory of (1) for data in L<sup>2</sup>. As $`\||u|^{4/d}u\|_{L^2}=\|u\|_{L^{2m_*}}^{m_*}`$, the integral converges in L<sup>2</sup>. If $`u\in C(I;H^2)`$ satisfies (1) in the sense of distributions, then u is a solution, since $`H^2\subset L^2\cap L^\infty`$. We use the Strichartz estimates

```math
\|e^{is\Delta}g\|_{L^{m_*}(ℝ;L^{2m_*})}\le C\|g\|_{L^2},\qquad\Big\|\int_{s_0}^se^{i(s-s')\Delta}h(s')\,ds'\Big\|_{L^{m_*}(J;L^{2m_*})}\le C\|h\|_{L^1(J;L^2)}\quad(s_0\in J);\qquad(3)
```

the second one follows from the first one and Minkowski's inequality.

*Uniqueness.* A solution on I is determined by its value at one time. Let u<sub>1</sub>, u<sub>2</sub> be solutions on I, $`u_1(t_0)=u_2(t_0)`$, and let J ⊂ I be a compact interval with t<sub>0</sub> ∈ J. By (2), (3) and Hölder's inequality $`𝖷:=\|u_1-u_2\|_{L^{m_*}(J;L^{2m_*})}`$ satisfies $`𝖷\le C(\|u_1\|_{L^{m_*}(J;L^{2m_*})}+\|u_2\|_{L^{m_*}(J;L^{2m_*})})^{4/d}\,𝖷`$. If J is short, the factor is ≤ ½; so 𝖷 = 0 and $`u_1=u_2`$ on J. Hence the closed set $`\{t\in I:u_1(t)=u_2(t)\}`$ is open in I.

*Solutions with values in X<sub>n</sub>, n ≥ 2.* X<sub>n</sub> is an algebra, e<sup>itΔ</sup> is a strongly continuous group on X<sub>n</sub>, and the nonlinearity is a polynomial in u, ū. So for a datum in X<sub>n</sub> there is a solution with values in X<sub>n</sub> on a short interval, and as long as such solutions exist, they are real-analytic functions of the datum. In particular there are ε<sub>0</sub> > 0 and C, depending only on n and d, such that for $`z^*\in X_n`$, $`\|z^*\|_{X_n}<\varepsilon_0`$, there is a solution $`z=z[z^*]\in C([-1,0];X_n)`$ with $`z(0)=z^*`$, and $`\|z(t)\|_{X_n}\le C\|z^*\|_{X_n}`$. (In Theorem C ε<sub>0</sub> is this number for n = M.) For $`z^*\in X_n`$ of any size the same is true on an interval [−δ,0], where δ > 0 depends only on n, d and a bound for $`\|z^*\|_{X_n}`$.

*Persistence of regularity.* Let u be a solution on an interval I, and let $`u(t_0)\in X_n`$ for some t<sub>0</sub> ∈ I, n ≥ 2. Then $`u\in C(I;X_n)`$. This is standard: by uniqueness u is equal to the solution with values in X<sub>n</sub> as long as the latter exists, and this solution can be continued as long as its norm in X<sub>n</sub> stays bounded. Suppose that it exists on $`[t_0,t_2)`$, t<sub>2</sub> ∈ I, and choose $`t_3\in[t_0,t_2)`$ such that $`\|u\|_{L^{m_*}((t_3,t_2);L^{2m_*})}`$ is small. As $`|\nabla(|u|^{4/d}u)|\le C|u|^{4/d}|\nabla u|`$, (3) and Hölder's inequality give $`\|\nabla u\|_{L^{m_*}(J;L^{2m_*})}\le C\|\nabla u(t_3)\|_{L^2}+\frac12\|\nabla u\|_{L^{m_*}(J;L^{2m_*})}`$ for $`J=[t_3,t_4]`$, $`t_3<t_4<t_2`$. The left side is finite, because $`u\in C(J;H^2)`$ and $`H^1(ℝ^d)\subset L^{2m_*}(ℝ^d)`$; so it is $`\le2C\|\nabla u(t_3)\|_{L^2}`$ for all t<sub>4</sub>, and $`u\in L^{m_*}((t_3,t_2);W^{1,2m_*})\subset L^{4/d}((t_3,t_2);L^\infty)`$. Since $`\||u|^{4/d}u\|_{X_n}\le C\|u\|_{L^\infty}^{4/d}\|u\|_{X_n}`$, Gronwall's lemma shows that $`\|u(t)\|_{X_n}`$ is bounded for $`t_3\le t<t_2`$. Times before t<sub>0</sub> are treated in the same way.

*Submanifolds.* A C<sup>j</sup> submanifold of codimension m of a real Banach space X is a subset ℳ such that every p ∈ ℳ has an open neighbourhood V with $`ℳ\cap V=\{p+f+G(f):f\in U\}`$, where X = Y⊕Z with closed subspaces, $`\dim_{ℝ}Z=m`$, U ⊂ Y is open, 0 ∈ U, $`G\in C^j(U;Z)`$, G(0) = 0. It is called real-analytic if these maps G are real-analytic (this is the definition in the notes). By the implicit function theorem the zero set of a C<sup>j</sup> (real-analytic) map from an open subset of X to ℝ<sup>m</sup> whose derivative is surjective at every zero is a C<sup>j</sup> (real-analytic) submanifold of codimension m.

### 1.2 The variables (τ,y)

For a function r(t,x), t < 0, put $`\tau=\frac1{|t|}-1\ (>-1)`$ and

```math
r^\sharp(\tau,y):=e^{-i-i\tau}|t|^{d/2}\,r(t,|t|y)\,e^{i|t||y|^2/4} .\qquad(4)
```

This is linear in r, and $`\|r^\sharp(\tau)\|_{L^2}=\|r(t)\|_{L^2}`$, $`\|r^\sharp(\tau)\|_{L^\infty}=|t|^{d/2}\|r(t)\|_{L^\infty}`$. Moreover S<sup>♯</sup> = Q. Let

```math
A_0=i(\Delta-1),\quad A=A_0+i𝖵,\quad𝖵g=(1+\tfrac2d)Q^{4/d}g+\tfrac2dQ^{4/d}\bar g,\quad F(\eta)=|Q+\eta|^{4/d}(Q+\eta)-Q^{1+4/d}-𝖵\eta .
```

A function $`u\in C(I;X_2)`$ solves (1) if and only if $`e^{i\tau}u^\sharp`$ solves (1) in the variables (τ,y) (pseudo-conformal invariance). So if u, z are solutions with values in X<sub>2</sub> and $`\eta=(u-S)^\sharp`$, ζ = z<sup>♯</sup>, then η and ζ are continuous in τ with values in H<sup>2</sup>, continuously differentiable with values in L<sup>2</sup>, and

```math
\eta_\tau=A\eta+iF(\eta),\qquad\zeta_\tau=A_0\zeta+i|\zeta|^{4/d}\zeta .\qquad(5)
```

F(η) is a sum of terms $`cQ^{1+4/d-m}\cdot(m\text{ factors }\eta\text{ or }\bar\eta)`$, $`2\le m\le1+\frac4d`$; the term with $`m=1+\frac4d`$ is $`|\eta|^{4/d}\eta`$.

*In L<sup>2</sup>.* For fixed t the map $`r(t)\mapsto r^\sharp(\tau)`$ is a unitary operator ♯<sub>t</sub> in $`L^2(ℝ^d)`$. For $`r_0\in X_2`$ the function $`\rho(t)=e^{i(t-t_1)\Delta}r_0`$ satisfies $`(\rho^\sharp)_\tau=A_0\rho^\sharp`$ (this is (5) without the nonlinear term). So

```math
\sharp_t\,e^{i(t-t_1)\Delta}=e^{(\tau-\tau_1)A_0}\,\sharp_{t_1},\qquad\tau_1=\frac1{|t_1|}-1,\qquad(6)
```

on X<sub>2</sub>, and by density on L<sup>2</sup>. Moreover $`dt=|t|^2d\tau`$, $`|t|^2(|v|^{4/d}v)^\sharp=|v^\sharp|^{4/d}v^\sharp`$, and $`\|r^\sharp(\tau)\|_{L^{2m_*}}^{m_*}\,d\tau=\|r(t)\|_{L^{2m_*}}^{m_*}\,dt`$.

### 1.3 What is used from the notes

Throughout, **M ≥ 8 is an even integer**; it plays the role of N in the notes. Let c := 2M+6, $`q:=\frac M2`$ for d = 1, and $`c:=M(M-1)+8`$, $`q:=\frac M2-1`$ for d = 2. The references are to Theorems A and B of [S1] (d = 1) and [S2] (d = 2) with N = M. For d = 1 all facts in the following list are proved in [S1]. For d = 2 they are proved in [S2] from the Spectral Property, which is used there at one place only (in the proof of [S2, Corollary 1.2]) and is proved with rigorous error bounds in [SP].

Some letters have more than one meaning; each meaning is given where it is used first. In particular q is the number above and, in the proof of Lemma 1, the function u−S; a is a number in Lemma 1 and a vector in (15); w is a vector in (15), the function $`(\tilde u-u)^\sharp`$ in the proof of Theorem C(b), the remainder of the solutions of [BW] in Theorem C(d) and in Corollary 5, and a part of η in the proof of Proposition 6 for d = 2.

* **(N1)** There are a closed subspace $`Y_0\subset X_M`$ of codimension c, a complement Z<sub>0</sub> of Y<sub>0</sub>, an open neighbourhood U of 0 in Y<sub>0</sub> and a real-analytic map $`G:U\to Z_0`$, G(0) = 0, DG(0) = 0, such that $`ℳ:=\{𝒞(Q+f+G(f)):f\in U\}`$ is the manifold of Theorem B. (Theorem A, part 3.)
* **(N2)** For u<sub>0</sub> ∈ ℳ the solution u of (1) with $`u(-1)=u_0`$ exists on [−1,0), $`u\in C([-1,0);X_M)`$, and

  $`\displaystyle u(t)-S(t)\to z^*\ \text{ in }X_q\ (t\to0^-),\qquad z^*=z^*(u_0)\in𝒫_M .\qquad(7)`$

  The map $`u_0\mapsto z^*(u_0)`$ is a homeomorphism of ℳ onto an open neighbourhood of 0 in 𝒫<sub>M</sub>, and $`z^*(S(-1))=0`$. (Theorem A, part 3, and Theorem B, parts 1 and 4. In the notation of the notes $`u_0=𝒞(Q+f+\Psi(f))`$, f ∈ B<sub>r</sub>; z<sup>\*</sup> is the image of f under an isomorphism of Y<sub>0</sub> onto 𝒫<sub>M</sub>, and $`f=\beta^{-1}(\pi(𝒞^{-1}u_0-Q))`$ with the projection π and the diffeomorphism β in the proof of Theorem A, part 3. So u<sub>0</sub> and z<sup>\*</sup> are continuous functions of each other.)
* **(N3)** Let u<sub>0</sub> ∈ ℳ and $`\epsilon:=\|z^*(u_0)\|_{X_M}`$. Then $`\sup_{-1\le t<0}\|u(t)-S(t)\|_{X_2}\le C\epsilon`$, and $`\eta=(u-S)^\sharp`$ satisfies

  $`\displaystyle \|\eta(\tau)\|_{L^\infty}\le C\epsilon\langle\tau\rangle^{-d/2},\quad\|e^{-|y|/4}\eta(\tau)\|_{L^\infty}\le C\epsilon\langle\tau\rangle^{-\kappa},\quad\kappa=\tfrac M2+\tfrac34\ (d=1),\ \ \kappa=\tfrac M2+\tfrac12\ (d=2).`$

  (Theorem A, part 1, and Theorem B, part 1. The norm of f there is at most Cϵ, because f ↦ z<sup>\*</sup> is the restriction of an isomorphism; so $`\|u_0-S(-1)\|_{X_M}=\|𝒞(f+\Psi(f))\|_{X_M}\le C\epsilon`$, too.)
* **(N4)** $`U(\tau)=e^{\tau A}`$ is a group of real-linear operators on $`L^2(ℝ^d;ℂ)`$. Let P<sub>0</sub> be the projection onto the generalised kernel N<sub>0</sub> of A which is used in the notes, and $`P_c=1-P_0`$. Then U commutes with P<sub>0</sub>, and for τ ∈ ℝ

  $`\displaystyle \|U(\tau)P_c\|_{L^2\to L^2}\le C,\qquad\|U(\tau)P_0\|_{L^2\to L^2}\le C\langle\tau\rangle^3,\qquad\|P_0g\|_{L^2}\le C\int e^{-|y|/2}|g|\,dy .`$

  (For d = 1: [S1, Lemma 1.1, (2.10) and Proposition 2.3]. By the parts 1, 2 and 4 of this proposition $`U(\tau)P_c=𝒢e^{-i\tau(1+k^2)}ℱ`$, because for f ∈ H<sup>2</sup> the function $`g(\tau)=𝒢[e^{-i\tau(1+k^2)}ℱf]`$ satisfies g<sub>τ</sub> = Ag, $`g(0)=P_cf`$. For d = 2: [S2, Section 1.4] (Lemma 1.5, the decay of ρ stated before (1.11), and (1.12) with the lines after it) and [S2, Lemma 1.6] with m = 0.) Moreover $`Q\le Ce^{-|y|}`$.
* **(N5)** P<sub>0</sub> = 0 on Y<sub>0</sub> ([S1, (4.8)], [S2, (4.5)]), and N<sub>0</sub> contains the 2d+3 linearly independent functions ([S1, Lemma 1.1], [S2, Lemma 1.5])

  $`\displaystyle iQ,\quad iy_lQ,\quad i|y|^2Q,\quad\partial_lQ,\quad Q_1\qquad(1\le l\le d).\qquad(8)`$

  So the real span of these functions has the intersection {0} with Y<sub>0</sub>.

---

## 2. The manifold is the set of all data with this blow-up behaviour

*Definition.* Let M ≥ 10 be even, t<sub>1</sub> < 0 and $`z^*\in𝒫_M`$. A solution u of (1) on [t<sub>1</sub>,0) is *of Bourgain–Wang type with the regular part z<sup>\*</sup>* if, with $`z=z[z^*]`$,

```math
\|u(t)-S(t)-z(t)\|_{L^2}=O(|t|^\varrho)\quad(t\to0^-)\qquad\text{for some }\varrho>4 .\qquad(9)
```

Then $`u(t)-S(t)\to z^*`$ in L<sup>2</sup>, so z<sup>\*</sup> is determined by u.

**Theorem C.** *Let d ∈ {1,2}, let M ≥ 10 be even, and put b := κ−1, that is, $`b=\frac M2-\frac14`$ for d = 1 and $`b=\frac M2-\frac12`$ for d = 2 (so b > 4). There are $`\varepsilon\in(0,\varepsilon_0)`$ and C with the following properties. Let $`z^*\in𝒫_M`$, $`\|z^*\|_{X_M}<\varepsilon`$, and $`z=z[z^*]`$.*

*(a) There is exactly one u<sub>0</sub> ∈ ℳ with $`z^*(u_0)=z^*`$, and the solution u of (1) with $`u(-1)=u_0`$ satisfies*

```math
\|u(t)-S(t)-z(t)\|_{L^2}\le C\|z^*\|_{X_M}|t|^b,\qquad\|u(t)-S(t)-z(t)\|_{X_2}\le C\|z^*\|_{X_M}\qquad(-1\le t<0).\qquad(10)
```

*(b) Let 0 < δ ≤ 1, and let ũ be a solution of (1) on [−δ,0) which is of Bourgain–Wang type with the regular part z<sup>\*</sup>. Then ũ = u on [−δ,0), where u is the solution in (a). In particular ũ extends to [−1,0), and the extension has its datum ũ(−1) in ℳ.*

*(c) So $`ℳ_\varepsilon:=\{u_0\inℳ:\|z^*(u_0)\|_{X_M}<\varepsilon\}`$, an open part of ℳ which contains S(−1), is exactly the set of the data ũ(−1) of all solutions ũ of (1) on [−1,0) which are of Bourgain–Wang type with a regular part $`z^*\in𝒫_M`$, $`\|z^*\|_{X_M}<\varepsilon`$.*

*(d) (The solutions of Bourgain and Wang.) Let B ≥ 5 be an integer, and let B<sub>1</sub> ≥ M be an integer that belongs to B in [BW, Theorem 1′] (these numbers are called A and A<sub>1</sub> there; with B<sub>1</sub> every larger integer has the same property). For $`\varphi\in𝒫_{B_1}`$, $`\|\varphi\|_{X_M}<\varepsilon`$, let $`u^\varphi=S+z[\varphi]+w`$, $`\|w(t)\|_{X_B}\le|t|^B`$, be the solution near t = 0 which is constructed there. Then u<sup>φ</sup> extends to [−1,0) and $`u^\varphi(-1)\inℳ_\varepsilon`$. The set of these data u<sup>φ</sup>(−1) is dense in ℳ<sub>ε</sub>.*

**Lemma 1.** *Let 0 < δ ≤ 1, let u be a solution of (1) on [−δ,0) and z a solution on [−δ,0], and let $`u(t)-S(t)\to z(0)`$ in L<sup>2</sup> for t → 0<sup>−</sup>. Suppose that with κ from (N3) and with numbers K ≥ 1, a ≥ 0*

```math
\|\eta(\tau)\|_{L^\infty}\le K\langle\tau\rangle^{-d/2},\qquad\|e^{-|y|/4}\eta(\tau)\|_{L^\infty}\le a\langle\tau\rangle^{-\kappa}\qquad\text{for }\eta=(u-S)^\sharp,\ \tau\ge\tfrac1\delta-1,
```

*and $`\|z(t)\|_{L^\infty}\le K`$ for −δ ≤ t ≤ 0. Then $`\|u(t)-S(t)-z(t)\|_{L^2}\le C(K)\,a\,|t|^{\kappa-1}`$ for −δ ≤ t < 0, where C(K) depends only on K and M.*

*Proof.* We have $`\langle\tau\rangle\le1+\tau=|t|^{-1}\le\sqrt2\langle\tau\rangle`$. Let q := u−S, g := q−z, and

```math
N_1:=|S+q|^{4/d}(S+q)-|S|^{4/d}S-|q|^{4/d}q,\qquad N_2:=|q|^{4/d}q-|z|^{4/d}z .
```

By (4) $`\|q(t)\|_{L^\infty}=|t|^{-d/2}\|\eta(\tau)\|_{L^\infty}\le CK`$, and so $`|N_2|\le C(K)|g|`$. N<sub>1</sub> is a sum of products of $`1+\frac4d`$ factors $`S,\bar S,q,\bar q`$ in which both S (or S̄) and q (or q̄) occur; so $`|N_1|\le C(|S|^{4/d}|q|+|S||q|^{4/d})`$. With $`y=x/|t|`$ we have $`|S|=|t|^{-d/2}Q(y)`$, $`|q|=|t|^{-d/2}|\eta(\tau,y)|`$, and since $`\frac d2(1+\frac4d)=\frac d2+2`$,

```math
\|N_1(t)\|_{L^2}\le C|t|^{-2}\big\|Q^{4/d}|\eta(\tau)|+Q|\eta(\tau)|^{4/d}\big\|_{L^2}\le C(K)|t|^{-2}\|e^{-|y|/4}\eta(\tau)\|_{L^\infty}\le C(K)\,a\,|t|^{\kappa-2},
```

because $`Q\le Ce^{-|y|}`$ and |η| ≤ K. The functions u, S and z satisfy (2). So for $`-\delta\le t<t'<0`$

```math
g(t)=e^{i(t-t')\Delta}g(t')-i\int_t^{t'}e^{i(t-s)\Delta}(N_1+N_2)(s)\,ds,\qquad\|g(t)\|_{L^2}\le\|g(t')\|_{L^2}+C(K)\int_t^{t'}\big(\|g(s)\|_{L^2}+a|s|^{\kappa-2}\big)ds .
```

Let t′ → 0<sup>−</sup>. By assumption $`\|g(t')\|_{L^2}\to0`$, and κ > 1; so $`\|g(t)\|_{L^2}\le C(K)\int_t^0\|g(s)\|_{L^2}ds+C(K)\,a\,|t|^{\kappa-1}`$, and Gronwall's lemma gives the claim. □

**Proof of (a).** The first claim is (N2), if ε is small. By (N3) and (7) the assumptions of Lemma 1 hold for δ = 1 with a constant K and $`a=C\|z^*\|_{X_M}`$, since $`\|z(t)\|_{L^\infty}\le C\|z(t)\|_{X_M}\le C\|z^*\|_{X_M}`$. This is the first estimate in (10). The second one follows from (N3) and $`\|z(t)\|_{X_M}\le C\|z^*\|_{X_M}`$. (The argument in Lemma 1 is taken from [P1, Proposition 9.1(a)], where d = 1 and z<sup>\*</sup> is small.) □

**Proof of (b).** Let $`\eta_1=(u-S)^\sharp`$, $`w:=(\tilde u-u)^\sharp`$, and for $`\tau\ge\tau_0:=\frac1\delta-1`$ let

```math
𝗒(\tau):=\|w(\tau)\|_{L^2},\qquad𝗒_*(\tau):=\sup_{s\ge\tau}𝗒(s),\qquad𝗆(\tau):=\sup_{s\ge\tau}\langle s\rangle^{b'}𝗒(s),\qquad b':=\min(\varrho,b)>4 .
```

In this proof the constants may depend on ũ. By (9) and (10) 𝗆(τ) < ∞ for large τ, and $`𝗒_*(s)\le𝗆(\tau)\langle s\rangle^{-b'}`$ for s ≥ τ.

*Step 1: the equation for w.* Let $`G_w:=F(\eta_1+w)-F(\eta_1)`$. For $`\tau,\sigma\ge\tau_0`$ we have in L<sup>2</sup>

```math
w(\tau)=e^{(\tau-\sigma)A_0}w(\sigma)+\int_\sigma^\tau e^{(\tau-s)A_0}i(𝖵w+G_w)(s)\,ds,\qquad w(\tau)=U(\tau-\sigma)w(\sigma)+\int_\sigma^\tau U(\tau-s)iG_w(s)\,ds .\qquad(11)
```

Indeed, let $`r=\tilde u-u`$ and $`h=i(|\tilde u|^{4/d}\tilde u-|u|^{4/d}u)\in L^1_{loc}([-\delta,0);L^2)`$. By (2) $`r(t)=e^{i(t-t_1)\Delta}r(t_1)+\int_{t_1}^te^{i(t-t')\Delta}h(t')dt'`$. Apply ♯<sub>t</sub> and use (6). As $`\tilde u^\sharp=Q+\eta_1+w`$ and $`u^\sharp=Q+\eta_1`$, the last line of Section 1.2 gives $`|t'|^2h^\sharp=i(𝖵w+G_w)`$, and we get the first formula. Since $`i𝖵=A-A_0`$ is bounded in L<sup>2</sup>, the second one is equivalent to it.

*Step 2: local bounds.* For large τ we have $`\|w\|_{L^{m_*}([\tau,\tau+1];L^{2m_*})}\le C𝗒_*(\tau)`$. To see this let $`𝖷(\rho):=\|w\|_{L^{m_*}([\tau,\tau+\rho];L^{2m_*})}`$, 0 ≤ ρ ≤ 1. Since Q+η<sub>1</sub> is bounded, $`|𝖵w+G_w|\le C(|w|+|w|^{m_*})`$. So by (11), solved forward from τ, and by (3) $`𝖷(\rho)\le C_1(𝗒_*(\tau)+𝖷(\rho)^{m_*})`$, where C<sub>1</sub> does not depend on τ and ρ. If $`0<(2C_1)^{m_*}𝗒_*(\tau)^{4/d}<1`$, then $`𝖷(\rho)=2C_1𝗒_*(\tau)`$ is impossible. 𝖷 is finite and continuous with 𝖷(0) = 0, since $`\tilde u-u\in L^{m_*}_{loc}(L^{2m_*})`$ (see the end of Section 1.2). So we get $`𝖷(1)<2C_1𝗒_*(\tau)`$. (If $`𝗒_*(\tau)=0`$, then w = 0 on [τ,∞).)

By Hölder's inequality $`\||w|^m\|_{L^2}\le\|w\|_{L^2}^{m-\nu}\|w\|_{L^{2m_*}}^\nu`$ for $`1\le m\le m_*`$, with $`\nu=\frac{(m-1)m_*}{m_*-1}\le m`$. So for large τ

```math
\int_\tau^{\tau+1}\||w|^m\|_{L^2}\,ds\le C𝗒_*(\tau)^m\qquad(1\le m\le m_*).\qquad(12)
```

*Step 3: the source terms.* G<sub>w</sub> is a sum of terms $`cQ^{1+4/d-m}\cdot(m`$ factors $`\eta_1,\overline{\eta_1},w,\bar w)`$, $`2\le m\le1+\frac4d`$, with at least one factor w or w̄.

* The terms with $`m\le\frac4d`$ and at least one factor η<sub>1</sub> are bounded by $`Ce^{-|y|/2}\langle s\rangle^{-\kappa}|w|^{m'}`$ with 1 ≤ m′ < m, by (N3).
* The terms with $`m\le\frac4d`$ and without η<sub>1</sub> are bounded by C|w|<sup>m</sup>, m ≥ 2.
* The terms with $`m=1+\frac4d`$ are bounded by $`C(|\eta_1|^{4/d}|w|+|w|^{m_*})`$, and by (N3) $`\||\eta_1|^{4/d}w\|_{L^2}\le C\langle s\rangle^{-2}𝗒`$, $`\int e^{-|y|/2}|\eta_1|^{4/d}|w|dy\le C\langle s\rangle^{-\kappa}𝗒`$.

By (N4) $`\|P_0g\|_{L^2}\le C\int e^{-|y|/2}|g|dy\le C\|g\|_{L^2}`$. So with (12), κ > 2 and $`𝗒_*(\tau)\to0`$ we get for large τ

```math
\int_\tau^{\tau+1}\|P_ciG_w\|_{L^2}ds\le C\big(\langle\tau\rangle^{-2}+𝗒_*(\tau)\big)𝗒_*(\tau),\qquad\int_\tau^{\tau+1}\|P_0iG_w\|_{L^2}ds\le C\big(\langle\tau\rangle^{-\kappa}+𝗒_*(\tau)\big)𝗒_*(\tau).\qquad(13)
```

*Step 4: conclusion.* In the second formula of (11) let σ → ∞; by (N4) $`\|U(\tau-\sigma)w(\sigma)\|_{L^2}\le C\langle\sigma-\tau\rangle^3\langle\sigma\rangle^{-b'}\to0`$. With (N4) and (13), for large τ,

```math
𝗒(\tau)\le C\sum_{k=0}^\infty\Big[\langle\tau+k\rangle^{-2}+𝗒_*(\tau+k)+\langle k+1\rangle^3\big(\langle\tau+k\rangle^{-\kappa}+𝗒_*(\tau+k)\big)\Big]𝗒_*(\tau+k) .
```

We insert $`𝗒_*(\tau+k)\le𝗆(\tau)\langle\tau+k\rangle^{-b'}`$ and use $`\sum_{k\ge0}\langle k+1\rangle^3\langle\tau+k\rangle^{-p}\le C_p\tau^{4-p}`$ for p > 4, τ ≥ 1. Then we multiply by ⟨τ⟩<sup>b′</sup>. The right side of the resulting inequality is non-increasing in τ, so we may take the supremum over all later times on the left side:

```math
𝗆(\tau)\le C\big[\tau^{-1}+\tau^{4-\kappa}+𝗆(\tau)\,\tau^{4-b'}\big]\,𝗆(\tau) .
```

𝗆 is non-increasing, κ > 4 and b′ > 4. So the bracket tends to 0, and 𝗆(τ) = 0 for large τ, i.e. ũ = u near t = 0. By the uniqueness of solutions ũ = u on [−δ,0). □

**Proof of (c).** By (a) every $`u_0\inℳ_\varepsilon`$ is the datum of a solution of Bourgain–Wang type, with ϱ = b. The converse is (b) with δ = 1. ℳ<sub>ε</sub> is open in ℳ by (N2). □

**Proof of (d).** In [BW, (1.23)–(1.25)] the solution is $`u=\tilde R+z_\varphi+w`$, $`w\in C([-\delta,0];X_B)`$, $`\|w(t)\|_{X_B}\le|t|^B`$ for |t| → 0, where z<sub>φ</sub> solves (1) with $`z_\varphi(0)=\varphi`$ and R̃ is S up to a constant phase factor (the sign of the phase in [BW, (1.8)] has to be changed; with this correction $`\tilde R(t,x)=t^{-d/2}e^{i(|x|^2-4)/(4t)}Q(x/t)`$). As (1) and the space $`𝒫_{B_1}`$ are invariant under multiplication by constant phases, we may write S in place of R̃. Since $`𝒫_{B_1}\subset𝒫_M`$ and B ≥ 5, u<sup>φ</sup> is of Bourgain–Wang type with the regular part φ, and (b) gives the first claim.

*Density.* By (N2) it is enough to show that $`𝒫_{B_1}`$ is dense in 𝒫<sub>M</sub> in the norm of X<sub>M</sub>. We have $`C_c^\infty(ℝ^d\setminus\{0\})\subset𝒫_{B_1}`$. Let ℓ be a continuous real-linear functional on X<sub>M</sub> which vanishes on $`C_c^\infty(ℝ^d\setminus\{0\})`$. By the theorem of Hahn and Banach it suffices to show ℓ = 0 on 𝒫<sub>M</sub>. It is enough to consider ℓ on real functions (the restriction to i times real functions is treated in the same way), and there we extend ℓ to a complex-linear functional. It is a distribution with support in {0}, so $`\ell(f)=\sum_{|\alpha|\le m}c_\alpha\partial^\alpha f(0)`$ for $`f\in C_c^\infty`$. Let $`\chi\in C_c^\infty`$ be equal to 1 near 0. For f ∈ 𝒮 we get $`|\sum_\alpha c_\alpha\partial^\alpha f(0)|=|\ell(\chi f)|\le C\|\chi f\|_{X_M}\le C\|f\|_{H^M}`$, and therefore $`\int|\sum_\alpha c_\alpha(i\xi)^\alpha|^2\langle\xi\rangle^{-2M}d\xi<\infty`$. So c<sub>α</sub> = 0 for $`|\alpha|\ge M-\frac d2`$. Since C<sub>c</sub><sup>∞</sup> is dense in X<sub>M</sub> and $`f\mapsto\partial^\alpha f(0)`$, $`|\alpha|<M-\frac d2`$, is continuous on X<sub>M</sub>, the formula holds for all f ∈ X<sub>M</sub>, and ℓ = 0 on 𝒫<sub>M</sub>. □

---

## 3. All symmetries

In this section M ≥ 8.

### 3.1 The codimension does not depend on the space of the data

**Proposition 2.** *For every integer N ≥ M the set ℳ∩X<sub>N</sub> is a real-analytic submanifold of X<sub>N</sub> of codimension c, i.e. 2M+6 for d = 1, $`M(M-1)+8`$ for d = 2. It contains S(−1).*

*Proof.* Let π be the (bounded) projection of X<sub>M</sub> onto Y<sub>0</sub> along Z<sub>0</sub>, $`V_0:=\{h\in X_M:\pi h\in U\}`$, and

```math
\Lambda:V_0\to Z_0,\qquad\Lambda(h):=(1-\pi)h-G(\pi h).\qquad(14)
```

Λ is real-analytic, and $`\{h\in V_0:\Lambda(h)=0\}=\{f+G(f):f\in U\}`$. For h ∈ V<sub>0</sub> the derivative $`D\Lambda(h):X_M\to Z_0`$ is surjective, since it is the identity on Z<sub>0</sub>. The inclusion $`X_N\subset X_M`$ is linear and continuous, so the restriction Λ<sub>N</sub> of Λ to $`V_0\cap X_N`$ is real-analytic. $`D\Lambda_N(h)X_N`$ is dense in $`D\Lambda(h)X_M=Z_0`$, because X<sub>N</sub> is dense in X<sub>M</sub>; being a subspace of a finite-dimensional space it is equal to Z<sub>0</sub>. So by the implicit function theorem $`\{h\in V_0\cap X_N:\Lambda_N(h)=0\}`$ is a real-analytic submanifold of codimension $`\dim Z_0=c`$. Since $`Q\in𝒮(ℝ^d)`$ and 𝒞 is an isomorphism of X<sub>N</sub> and of X<sub>M</sub>, ℳ∩X<sub>N</sub> is the image of this submanifold under $`h\mapsto𝒞(Q+h)`$. □

For $`u_0\inℳ\cap X_N`$ the solution has the properties (N2), (N3), with the spaces and the order of flatness that belong to M. For N > M we do not claim that $`z^*\in X_N`$.

### 3.2 The action of the symmetries

For $`p=(\theta,\mu,a,w,\beta)\inℝ\times(0,\infty)\timesℝ^d\timesℝ^d\timesℝ`$ let

```math
(𝖦_pk)(x):=e^{i\theta+iw\cdot x+i\beta|x|^2}\mu^{d/2}\,k(\mu(x-a)),\qquad p_0:=(0,1,0,0,0),\quad𝖦_{p_0}=1.\qquad(15)
```

These are 2d+3 real parameters. The operators (15) form a group; products and inverses are given by real-analytic maps of the parameters, $`𝖦_p𝖦_{p'}=𝖦_{p\circ p'}`$, $`𝖦_p^{-1}=𝖦_{\iota(p)}`$. 𝖦<sub>p</sub> is unitary in L<sup>2</sup>, and it is an isomorphism of every X<sub>n</sub>. For p in a compact set the norms of 𝖦<sub>p</sub> and $`𝖦_p^{-1}`$ on X<sub>n</sub> are bounded, and $`p\mapsto𝖦_pk\in X_n`$ is continuous for every k ∈ X<sub>n</sub> (clear for k ∈ 𝒮; use density).

**Lemma 3.** *Let n ≥ 0, j ≥ 1. The map $`(p,k)\mapsto𝖦_pk`$ from $`(ℝ\times(0,\infty)\timesℝ^{2d+1})\times X_{n+2j}`$ to X<sub>n</sub> is of class C<sup>j</sup>.*

*Proof.* For k ∈ 𝒮 and each parameter p<sub>i</sub> we have $`\partial_{p_i}𝖦_pk=𝖦_p𝖣_{i,p}k`$, where 𝖣<sub>i,p</sub> is one of the operators

```math
i,\qquad\frac{d}{2\mu}+\frac1\mu\,y\cdot\nabla,\qquad-\mu\,\partial_l,\qquad i\Big(a_l+\frac{y_l}\mu\Big),\qquad i\Big|a+\frac y\mu\Big|^2 .\qquad(16)
```

So $`𝖣_{i,p}=\sum_\nu c_{i\nu}(p)𝖣_\nu`$ is a finite sum with real-analytic functions c<sub>iν</sub> and with fixed operators 𝖣<sub>ν</sub> that are bounded from X<sub>m+2</sub> to X<sub>m</sub> for every m ≥ 0. By density and by the uniform bounds for 𝖦<sub>p</sub>, for $`k\in X_{m+2}`$ the function $`p\mapsto𝖦_pk\in X_m`$ is C<sup>1</sup> with the derivatives $`𝖦_p𝖣_{i,p}k`$, and

```math
\|𝖦_p-𝖦_{p'}\|_{ℒ(X_{m+2},X_m)}\le C|p-p'|\qquad(17)
```

locally uniformly in p, p′. Let $`E(p,k)=𝖦_pk`$.

*Step 1: $`p\mapsto𝖦_p\inℒ(X_{m+2j},X_m)`$ is of class C<sup>j−1</sup>.* For j = 1 this is (17). If it holds for j−1 ≥ 1 (and all m), then $`𝖦_p𝖣_{i,p}=\sum_\nu c_{i\nu}(p)𝖦_p𝖣_\nu`$ is a C<sup>j−2</sup> function of p with values in $`ℒ(X_{m+2j},X_m)`$, because $`𝖣_\nu\inℒ(X_{m+2j},X_{m+2j-2})`$; it is continuous, and $`𝖦_{p'}-𝖦_p`$ is its line integral (this holds after application to each k); so it is the derivative of p ↦ 𝖦<sub>p</sub> in the operator norm.

*Step 2: $`E\in C^j(\,\cdot\times X_{n+2j};X_n)`$.* For j = 0 E is continuous on ·×X<sub>n</sub>, by the uniform bounds and the strong continuity. Let j ≥ 1, and assume the statement for j−1 (and all n). The partial derivatives of E are $`\partial_{p_i}E(p,k)=\sum_\nu c_{i\nu}(p)E(p,𝖣_\nu k)`$, which is C<sup>j−1</sup> by assumption, since $`𝖣_\nu:X_{n+2j}\to X_{n+2(j-1)}`$ is linear and bounded, and $`D_kE(p,k)=𝖦_p\inℒ(X_{n+2j},X_n)`$, which is C<sup>j−1</sup> by Step 1. A map with continuous partial derivatives of class C<sup>j−1</sup> is of class C<sup>j</sup>. □

**Lemma 4 (the solutions).** *There is a neighbourhood 𝖯 of p<sub>0</sub> such that for $`p=(\theta,\mu,a,w,\beta)\in𝖯`$ the following holds. Put*

```math
T:=\frac1{\mu^2-4\beta}-1,\qquad\nu:=\frac\mu{\mu^2-4\beta},\qquad x_0:=2w(1+T)+a\,(1+4\beta(1+T)),\qquad(18)
```

*and for −1 ≤ t ≤ T, with s = 1+t and $`g=1+4\beta s\ (\ge\frac12)`$,*

```math
t':=-1+\frac{\mu^2s}g,\qquad p(t):=\Big(\theta-\frac{|w|^2s}g,\ \frac\mu g,\ 2ws+ag,\ \frac wg,\ \frac\beta g\Big).\qquad(19)
```

*(i) t ↦ t′ is an increasing bijection of [−1,T] onto [−1,0], $`|t'|=(\mu^2-4\beta)(T-t)/g`$, and p(−1) = p. If u is a solution of (1) on [−1,0), then $`\tilde u(t):=𝖦_{p(t)}u(t')`$ is the solution of (1) on [−1,T) with $`\tilde u(-1)=𝖦_pu(-1)`$, and every solution on [−1,T) is obtained in this way. For n ≥ 2 we have $`\tilde u\in C([-1,T);X_n)`$ if and only if $`u\in C([-1,0);X_n)`$. The same is true for the closed intervals [−1,0] and [−1,T].*

*(ii) For u = S one gets the solution $`\tilde S_p(t):=𝖦_{p(t)}S(t')`$ with the datum $`𝖦_pS(-1)`$, and with real functions $`\gamma_0(t),\gamma_2(t)`$ and* $`\gamma_1(t)\inℝ^d`$

```math
\tilde S_p(t,x)=\lambda(t)^{-d/2}Q\Big(\frac{x-x(t)}{\lambda(t)}\Big)e^{i(\gamma_0(t)+\gamma_1(t)\cdot x+\gamma_2(t)|x|^2)},\quad\lambda(t)=\frac{T-t}\nu,\quad x(t)=2w(1+t)+a(1+4\beta(1+t)).\qquad(20)
```

*(iii) Let u<sub>0</sub> ∈ ℳ, and let u, z<sup>\*</sup> be as in (N2). The solution $`\tilde u\in C([-1,T);X_M)`$ with the datum $`\tilde u(-1)=𝖦_pu_0`$ blows up at the time T at the point $`x_0=x(T)`$: for t → T<sup>−</sup>*

```math
\tilde u(t)-\tilde S_p(t)\to\tilde z^*:=𝖦_{p(T)}z^*\ \text{ in }X_q,\qquad\tilde z^*\in𝒫_M(x_0),\qquad(21)
```

```math
|\tilde u(t,x)|^2dx\rightharpoonup\|Q\|_{L^2}^2\,\delta_{x_0}+|\tilde z^*(x)|^2dx,\qquad(T-t)\|\nabla\tilde u(t)\|_{L^2}\to\nu\|\nabla Q\|_{L^2}\qquad(22)
```

*(⇀ means weak convergence of measures, tested with bounded continuous functions).*

*Proof.* (i) Let 𝖯 be so small that μ<sup>2</sup>−4β is close to 1 and $`1+4\beta s\ge\frac12`$ for $`0\le s\le1+T`$. Put b<sub>1</sub> = 4β. The following transformations map solutions of (1) with values in X<sub>2</sub> (as functions of s and x) to such solutions, and they are invertible; the last column is their action on the values at s = 0. They do the same for the linear equation $`iU_s+\Delta U=0`$.

| solution U(s,x) is replaced by | value at s = 0 |
|---|---|
| $`\mu^{d/2}U(\mu^2s,\mu(x-a))`$ | $`\mu^{d/2}U(0,\mu(x-a))`$ |
| $`(1+b_1s)^{-d/2}U\big(\frac s{1+b_1s},\frac x{1+b_1s}\big)e^{ib_1\lvert x\rvert^2/(4(1+b_1s))}`$ | $`e^{ib_1\lvert x\rvert^2/4}U(0,x)`$ |
| $`e^{i\theta+iw\cdot x-i\lvert w\rvert^2s}U(s,x-2ws)`$ | $`e^{i\theta+iw\cdot x}U(0,x)`$ |

(For the second line, the pseudo-conformal transformation, insert it into (1); for b<sub>1</sub> = −1 the computation is in Section 0.1 of the notes, and for other b<sub>1</sub> it is the same.) Apply them one after the other to $`U(s,x)=u(s-1,x)`$. With $`g=1+b_1s`$ the result is

```math
\tilde u(t,x)=e^{i\theta+iw\cdot x-i|w|^2s}g^{-d/2}e^{\frac{ib_1|x-2ws|^2}{4g}}\mu^{d/2}\,u\Big(t',\,\mu\Big(\frac{x-2ws}g-a\Big)\Big),
```

and this is $`𝖦_{p(t)}u(t')`$ (expand $`|x-2ws|^2`$). $`\frac{dt'}{dt}=\frac{\mu^2}{g^2}>0`$ and $`-t'=\frac{1-(\mu^2-b_1)s}g=\frac{(\mu^2-b_1)(T-t)}g`$. As p(t) is continuous and 𝖦<sub>p</sub> is strongly continuous and locally bounded on X<sub>n</sub>, n ≥ 0, we have $`\tilde u\in C([-1,T);X_n)`$ if and only if $`u\in C([-1,0);X_n)`$, and in the same way for closed intervals. This proves (i) for solutions with values in X<sub>2</sub>. For the linear equation we obtain, for $`-1\le t_0,t\le T`$,

```math
𝖦_{p(t)}\,e^{i(t'-t_0')\Delta}=e^{i(t-t_0)\Delta}\,𝖦_{p(t_0)}\qquad(23)
```

on X<sub>2</sub>, and by density on L<sup>2</sup>. Now let u be any solution of (1) on [−1,0), and let $`\mu(t)=\frac\mu g`$ be the second component of p(t). Then $`\frac{dt'}{dt}=\mu(t)^2`$, and $`|𝖦_{p(t)}k|^{4/d}\,𝖦_{p(t)}k=\mu(t)^2\,𝖦_{p(t)}(|k|^{4/d}k)`$. So we obtain (2) for ũ if we apply 𝖦<sub>p(t)</sub> to (2) for u at the times t′, t<sub>0</sub>′. The norm of 𝖦<sub>p(t)</sub> in $`L^{2m_*}`$ is locally bounded in t; so ũ is a solution. The inverse transformation has the same properties.

(ii) This is (i) for u = S, with $`\lambda(t)=|t'|g/\mu=(T-t)/\nu`$.

(iii) $`\tilde u(t)-\tilde S_p(t)=𝖦_{p(t)}(u(t')-S(t'))\to𝖦_{p(T)}z^*`$ in X<sub>q</sub> by (7), the uniform bounds and the strong continuity. 𝖦<sub>p(T)</sub> maps 𝒫<sub>M</sub> onto $`𝒫_M(x_0)`$, because its translation parameter is $`x(T)=x_0`$. (22) follows as in the notes: $`\tilde u=\tilde S_p+\tilde z^*+o(1)`$ in L<sup>2</sup>, $`|\tilde S_p(t)|^2dx\rightharpoonup\|Q\|_{L^2}^2\delta_{x_0}`$, $`\int|\tilde S_p(t)\tilde z^*|dx\to0`$; and, with $`x=x(t)+\lambda(t)y`$, the argument of S(t′) is |t′|y, so its phase is $`\frac1{|t'|}-\frac14|t'||y|^2`$, and the gradient of the whole phase in (20) with respect to x is bounded by $`C(1+|y|)`$, uniformly in t; so $`\lambda(t)\|\nabla\tilde S_p(t)\|_{L^2}\to\|\nabla Q\|_{L^2}`$, while $`\|\nabla(\tilde u-\tilde S_p)(t)\|_{L^2}`$ is bounded. □

*The parameters.* Let $`v:=2w+4\beta a`$ be the velocity of x(t). The 2d+3 numbers $`(T,\nu,x_0,v,\theta)`$ determine p:

```math
\mu=\frac\nu{1+T},\qquad4\beta=\mu^2-\frac1{1+T},\qquad a=x_0-(1+T)v,\qquad w=\tfrac12(v-4\beta a).\qquad(24)
```

So near p<sub>0</sub> one may use the blow-up time, the scaling, the blow-up point, the velocity and the phase as parameters in place of p.

### 3.3 The manifold

**Theorem D.** *Let d ∈ {1,2}, let M ≥ 8 be even, and let j ≥ 1 and N ≥ M+2j be integers. There are an open neighbourhood P ⊂ 𝖯 of p<sub>0</sub> and an open neighbourhood 𝒱 of S(−1) in X<sub>N</sub> such that*

```math
ℳ^{\mathrm{sym}}:=𝒱\cap\bigcup_{p\in P}𝖦_pℳ
```

*is a C<sup>j</sup> submanifold of X<sub>N</sub> of codimension $`c-(2d+3)`$, that is,*

```math
2M+1\ \ (d=1),\qquad M(M-1)+1\ \ (d=2),
```

*and it contains S(−1). For every $`u_0\inℳ^{\mathrm{sym}}`$ there is exactly one $`p=p(u_0)\in P`$ with $`u_0\in𝖦_pℳ`$, and p(·) is the restriction of a C<sup>j</sup> map 𝒱 → P. So the solution with the datum $`u_0\inℳ^{\mathrm{sym}}`$ at t = −1 blows up as described in Lemma 4(iii), and its blow-up time T, blow-up point x<sub>0</sub>, scaling ν, velocity and phase are C<sup>j</sup> functions of u<sub>0</sub>. The same is true, with the same P, for every smaller open neighbourhood 𝒱.*

For M = 8 the codimension is 17 (d = 1) and 57 (d = 2), and N ≥ 8+2j.

*Proof.* Let $`\Lambda'(k):=\Lambda(𝒞^{-1}k-Q)`$ with Λ from (14); Λ′ is real-analytic on the open neighbourhood $`V':=𝒞(Q+V_0)`$ of S(−1) in X<sub>M</sub>, and $`ℳ=\{k\in V':\Lambda'(k)=0\}`$. Its derivative at S(−1) is $`\ell:=(1-\pi)𝒞^{-1}`$, since DG(0) = 0. For p near p<sub>0</sub> and k ∈ X<sub>N</sub> near S(−1) put

```math
H(p,k):=\Lambda'(𝖦_p^{-1}k)\in Z_0 .
```

By Lemma 3 (with n = M) and $`𝖦_p^{-1}=𝖦_{\iota(p)}`$ the map H is C<sup>j</sup>, and $`H(p_0,S(-1))=0`$.

*The derivative in p.* Since $`𝖦_p𝖦_p^{-1}=1`$, $`\partial_{p_i}(𝖦_p^{-1}S(-1))|_{p_0}=-𝖣_iS(-1)`$ with the operators $`𝖣_i=𝖣_{i,p_0}`$ from (16), i.e. i, $`\frac d2+x\cdot\nabla`$, −∂<sub>l</sub>, ix<sub>l</sub>, i|x|<sup>2</sup>. We have $`𝒞^{-1}\partial_l𝒞=\partial_l-\frac i2x_l`$. So the functions $`e_i:=𝒞^{-1}𝖣_i𝒞Q`$ are

```math
iQ,\qquad Q_1-\tfrac i2|y|^2Q,\qquad-\partial_lQ+\tfrac i2y_lQ,\qquad iy_lQ,\qquad i|y|^2Q,
```

and their real span E is the span of (8); $`\dim E=2d+3`$. Hence $`\partial_pH(p_0,S(-1))`$ maps the i-th unit vector to $`-(1-\pi)e_i`$. As $`E\cap Y_0=\{0\}`$, these vectors are linearly independent. Let $`E':=(1-\pi)E\subset Z_0`$, $`Z_0=E'\oplus Z'`$, with the projections π′, π″ onto E′ and Z′; $`\dim Z'=c-(2d+3)`$.

*Elimination of p.* $`\partial_p(\pi'H)(p_0,S(-1))`$ is an isomorphism of $`ℝ^{2d+3}`$ onto E′. By the implicit function theorem there are open neighbourhoods P of p<sub>0</sub> and 𝒱 of S(−1) in X<sub>N</sub>, and a C<sup>j</sup> map 𝗉: 𝒱 → P, such that for $`(p,k)\in P\times𝒱`$ we have $`\pi'H(p,k)=0`$ if and only if p = 𝗉(k). (P, 𝒱 are taken so small that P ⊂ 𝖯 and $`𝖦_p^{-1}k\in V'`$.) Put $`H''(k):=\pi''H(𝗉(k),k)\in Z'`$. For k ∈ 𝒱:

```math
k\in\bigcup_{p\in P}𝖦_pℳ\iff H(p,k)=0\text{ for some }p\in P\iff H''(k)=0,
```

and then p = 𝗉(k) is the only possibility. H″ is C<sup>j</sup>, and

```math
DH''(S(-1))h=\pi''\partial_pH(p_0,S(-1))D𝗉(S(-1))h+\pi''\ell h=\pi''\ell h,\qquad h\in X_N,
```

because the range of $`\partial_pH(p_0,S(-1))`$ is E′. $`\ell:X_M\to Z_0`$ is surjective and X<sub>N</sub> is dense in X<sub>M</sub>; so $`\ell X_N=Z_0`$, as in the proof of Proposition 2, and $`DH''(S(-1)):X_N\to Z'`$ is surjective. If 𝒱 is small, DH″(k) is surjective for all k ∈ 𝒱, and by the implicit function theorem $`\{k\in𝒱:H''(k)=0\}=ℳ^{\mathrm{sym}}`$ is a C<sup>j</sup> submanifold of codimension dim Z′. The statements on the blow-up and on the parameters are Lemma 4 and (18). If 𝒱<sub>1</sub> ⊂ 𝒱 is an open neighbourhood of S(−1), then $`𝒱_1\cap\bigcup_{p\in P}𝖦_pℳ=ℳ^{\mathrm{sym}}\cap𝒱_1`$ is an open part of ℳ<sup>sym</sup>, and 𝗉 can be restricted to 𝒱<sub>1</sub>; this is the last claim. □

*The tangent space, and the meaning of "plus one".* The tangent space of ℳ<sup>sym</sup> at S(−1) is $`\{k\in X_N:\pi''\ell k=0\}=X_N\cap𝒞(Y_0\oplus E)`$. In the notes Y<sub>0</sub> is defined by P<sub>0</sub>h = 0 and by 2M or M(M−1) further real linear conditions ([S1, (4.8)], [S2, (4.5)]), which correspond to the flatness of the regular part, and all functions in N<sub>0</sub> satisfy them ([S1, after (4.7)], [S2, proof of Proposition 4.3, Step 4(i)]). So $`h\in Y_0\oplus E`$ if and only if h satisfies these further conditions and P<sub>0</sub>h ∈ E. Moreover $`N_0=E\oplusℝ\rho`$ with a real function ρ, $`\int Q\rho\,dy\ne0`$ ([S1, proof of Lemma 1.1], [S2, (1.11)]), and $`\mathrm{Re}\int Q\bar e\,dy=0`$ for e ∈ E, since $`\int QQ_1=\int Q\,\partial_lQ=0`$. As iQ ∈ N<sub>0</sub> and P<sub>0</sub> is the projection along the functions g with $`\mathrm{Im}\int g\bar n\,dy=0`$ for all n ∈ N<sub>0</sub> ([S1, after (4.9)], [S2, (1.12)]), we have $`\mathrm{Re}\int Q\bar h\,dy=\mathrm{Re}\int Q\,\overline{P_0h}\,dy`$. Hence P<sub>0</sub>h ∈ E if and only if $`\mathrm{Re}\int Q\bar h\,dy=0`$, and for k = 𝒞h this is $`\mathrm{Re}\int S(-1)\,\bar k\,dx=0`$: the derivative of the mass $`\|\cdot\|_{L^2}^2`$ at S(−1) in the direction k is zero. So to first order the one condition besides the flatness is the equation $`\|u_0\|_{L^2}=\|Q\|_{L^2}`$ for the mass of the datum u<sub>0</sub>. It is necessary because of the conservation of mass, which gives $`\|u_0\|_{L^2}^2=\|Q\|_{L^2}^2+\|\tilde z^*\|_{L^2}^2`$ for $`u_0\inℳ^{\mathrm{sym}}`$ (see Section 6); the last term is of second order in $`u_0-S(-1)`$.

---

## 4. All data with this blow-up behaviour, up to symmetries

Let M ≥ 10 be even and ε > 0. We say that $`u_0\in L^2(ℝ^d)`$ has the property 𝖡(M,ε) if there are p ∈ 𝖯 with $`|p-p_0|<\varepsilon`$ (Euclidean norm in $`ℝ^{2d+3}`$) and, with T, x<sub>0</sub> from (18), a function $`\tilde z^*\in𝒫_M(x_0)`$ with $`\|\tilde z^*\|_{X_M}<\varepsilon`$, such that the solution ũ of (1) with $`\tilde u(-1)=u_0`$ exists on [−1,T) and

```math
\|\tilde u(t)-\tilde S_p(t)-\tilde z(t)\|_{L^2}=O((T-t)^\varrho)\quad(t\to T^-)\qquad\text{for some }\varrho>4,\qquad(25)
```

where $`\tilde z\in C([-1,T];X_M)`$ is the solution of (1) with $`\tilde z(T)=\tilde z^*`$; by Section 1.1 and Lemma 4(i) it exists if ε is small, and we only consider such ε. In words: ũ blows up at a time T near 0 and at a point x<sub>0</sub> near 0 like a copy of S with a scaling, a velocity and a phase close to those of S, plus a solution whose value at the blow-up time is small in X<sub>M</sub> and flat at the blow-up point.

**Theorem E.** *Let d ∈ {1,2}, let M ≥ 10 be even, and let j ≥ 1 and N ≥ M+2j be integers. There are ε > 0 and an open neighbourhood 𝒱 of S(−1) in X<sub>N</sub> with the following properties.*

1. *The set $`ℬ:=\{u_0\in𝒱:u_0\text{ has the property }𝖡(M,\varepsilon)\}`$ is a C<sup>j</sup> submanifold of X<sub>N</sub> of codimension exactly*

   $`\displaystyle 2M+1\ \ (d=1),\qquad M(M-1)+1\ \ (d=2).`$

   *It is the set ℳ<sup>sym</sup> of Theorem D for this 𝒱; in particular the parameters $`T,x_0,\nu,v,\theta`$ in 𝖡(M,ε) are unique and are C<sup>j</sup> functions of u<sub>0</sub> ∈ ℬ.*
2. *ℬ is locally invariant under the flow of (1) and under the symmetries: if u<sub>0</sub> ∈ ℬ and ũ is the solution with $`\tilde u(-1)=u_0`$, there is δ > 0 such that $`\tilde u(t_1)\inℬ`$ for $`|t_1+1|<\delta`$ and $`𝖦_{p'}u_0\inℬ`$ for $`|p'-p_0|<\delta`$. If 𝒱 is an open ball in X<sub>N</sub> with the centre S(−1), then ℬ is invariant under the maps $`u_0\mapsto u_0(R^{-1}\,\cdot\,)`$, R ∈ O(d).* (*𝒱 may be replaced by every smaller open neighbourhood of S(−1), so it can be chosen as an open ball.*)

For M = 10, j = 1 and N ≥ 12 the codimension is 21 for d = 1 and 91 for d = 2. The number of real conditions in $`\tilde z^*\in𝒫_M(x_0)`$ is 2M or M(M−1); so the codimension is this number plus one.

*Proof.* **1.** Let P and 𝒱<sub>0</sub> be the neighbourhoods of Theorem D, and let ε<sub>C</sub> be the number ε of Theorem C. Choose ε > 0 so small that $`\{|p-p_0|<\varepsilon\}\subset P`$ and $`\|𝖦_{p(T)}^{-1}\tilde z^*\|_{X_M}<\varepsilon_C`$ whenever $`|p-p_0|<\varepsilon`$, $`\|\tilde z^*\|_{X_M}<\varepsilon`$.

*Step 1: if $`u_0\in L^2`$ has the property 𝖡(M,ε) with p, then $`u_0\in𝖦_pℳ`$.* By Lemma 4(i) there is a solution u on [−1,0) with $`\tilde u(t)=𝖦_{p(t)}u(t')`$, $`u(-1)=𝖦_p^{-1}u_0`$, and $`\tilde z(t)=𝖦_{p(t)}z(t')`$, where $`z=z[z^*]`$, $`z^*:=𝖦_{p(T)}^{-1}\tilde z^*\in𝒫_M`$, $`\|z^*\|_{X_M}<\varepsilon_C`$. So $`(\tilde u-\tilde S_p-\tilde z)(t)=𝖦_{p(t)}(u-S-z)(t')`$. T−t and |t′| are comparable, and 𝖦<sub>p(t)</sub> is unitary in L<sup>2</sup>. By (25) u is of Bourgain–Wang type with the regular part z<sup>\*</sup>, and Theorem C(b) with δ = 1 gives $`𝖦_p^{-1}u_0=u(-1)\inℳ`$.

*Step 2: if 𝒱 ⊂ 𝒱<sub>0</sub> is small enough, then every $`u_0\in𝒱\cap\bigcup_{p\in P}𝖦_pℳ`$ has the property 𝖡(M,ε).* Let $`p=𝗉(u_0)`$ and $`k:=𝖦_p^{-1}u_0\inℳ`$. If $`u_0\to S(-1)`$ in X<sub>N</sub>, then p → p<sub>0</sub> and k → S(−1) in X<sub>M</sub>, so $`z^*(k)\to0`$ in X<sub>M</sub> by (N2), and $`\tilde z^*:=𝖦_{p(T)}z^*(k)\to0`$ in X<sub>M</sub>. So if 𝒱 is small, $`|p-p_0|<\varepsilon`$, $`\|z^*(k)\|_{X_M}<\varepsilon_C`$ and $`\|\tilde z^*\|_{X_M}<\varepsilon`$. The solution u with the datum k satisfies (10) with $`z=z[z^*(k)]`$. By Lemma 4 the solution with the datum u<sub>0</sub> is $`\tilde u(t)=𝖦_{p(t)}u(t')`$, $`\tilde z(t)=𝖦_{p(t)}z(t')`$, and $`(\tilde u-\tilde S_p-\tilde z)(t)=𝖦_{p(t)}(u-S-z)(t')`$ is $`O((T-t)^b)`$ in L<sup>2</sup>, b > 4. This is (25).

By Steps 1 and 2 $`ℬ=𝒱\cap\bigcup_{p\in P}𝖦_pℳ`$, and Theorem D applies. The uniqueness of the parameters also follows from Step 1 and Theorem D.

**2.** *The operators 𝖦<sub>p′</sub>.* $`u_0\in𝖦_pℳ`$ implies $`𝖦_{p'}u_0\in𝖦_{p'\circ p}ℳ`$. For p′ near p<sub>0</sub> we have p′∘p ∈ P, and $`𝖦_{p'}u_0\in𝒱`$ by strong continuity.

*Time translations.* Let u<sub>0</sub> ∈ ℬ have the property 𝖡(M,ε) with p and z̃<sup>\*</sup>, and let h ∈ ℝ be small. By the local theory in X<sub>N</sub> there is δ > 0 such that the solution ũ exists on $`[-1-\delta,T)`$ and is in $`C([-1-\delta,-1+\delta];X_N)`$, and S̃<sub>p</sub> and z̃ also exist on $`[-1-\delta,T)`$ and $`[-1-\delta,T]`$. Consider $`\hat u(t):=\tilde u(t+h)`$, $`-1\le t<T-h`$, with the datum $`\tilde u(-1+h)`$, which is in 𝒱 for small h. For t<sub>1</sub> < 0 near −1

```math
S(t_1)=𝖦_{𝗊(t_1)}S(-1),\qquad𝗊(t_1)=\Big(\frac1{|t_1|}-1,\ \frac1{|t_1|},\ 0,\ 0,\ \frac14\Big(\frac1{|t_1|^2}-\frac1{|t_1|}\Big)\Big).
```

The formulas in Lemma 4 also hold for t slightly smaller than −1. So $`\tilde S_p(-1+h)=𝖦_{p(-1+h)}S(t'(-1+h))=𝖦_{\hat p}S(-1)`$ with $`\hat p:=p(-1+h)\circ𝗊(t'(-1+h))\to p`$ for h → 0, and by uniqueness $`\tilde S_p(t+h)=\tilde S_{\hat p}(t)`$. Comparing the blow-up time and the blow-up point we see that $`T(\hat p)=T(p)-h`$, $`x_0(\hat p)=x_0(p)`$. Therefore û satisfies (25) with p̂, $`\tilde z(\cdot+h)`$ and the same z̃<sup>\*</sup>, and $`|\hat p-p_0|<\varepsilon`$ for small h. So $`\tilde u(-1+h)\inℬ`$.

*Rotations and reflections.* Let R ∈ O(d) and $`(Rf)(x)=f(R^{-1}x)`$. Then $`R𝖦_{(\theta,\mu,a,w,\beta)}=𝖦_{(\theta,\mu,Ra,Rw,\beta)}R`$, $`RS(t)=S(t)`$, so $`R\tilde S_p=\tilde S_{p'}`$ with $`p'=(\theta,\mu,Ra,Rw,\beta)`$, $`|p'-p_0|=|p-p_0|`$, and $`R𝒫_M(x_0)=𝒫_M(Rx_0)`$. The norms in 𝖡(M,ε) and the norm of X<sub>N</sub> are invariant. □

*Remark on the choices of ε, 𝒱 and j.* Near S(−1) the set ℬ does not depend on them. For if u<sub>0</sub> ∈ ℬ tends to S(−1) in X<sub>N</sub>, then p → p<sub>0</sub> and $`\tilde z^*\to0`$ in X<sub>M</sub> (Step 2 in the proof of part 1). So for every other number ε′ for which Theorem E holds, u<sub>0</sub> also has the property 𝖡(M,ε′), if it is close enough to S(−1), and the sets which belong to two choices coincide in a neighbourhood of S(−1). As in Section 5.6, it is not excluded that arbitrarily close to S(−1) there are data with (25) whose parameters are not close to p<sub>0</sub> or whose regular parts are not small in X<sub>M</sub>.

---

## 5. Large regular parts: every solution of Bourgain and Wang

In Theorems C, D and E the regular part is small. The solutions of [BW, Theorem 1′] have regular parts $`\varphi\in𝒫_{B_1}`$ of any size; they exist on [−δ,0), where δ depends on ‖φ‖. In this section we show that near each of them, if φ is flat enough, the picture is the same. The construction of the solutions needs no new idea: for t close to 0, that is for large τ, the nonlinear terms in the fixed point argument of the notes gain a factor $`\langle\tau\rangle^{-1/2}`$, and this replaces the smallness of the data. One step is new: the transversality of the symmetry directions in the proof of Theorem F(c). In Theorem D it follows from (N5), because S(−1) is explicit; here it is derived from the behaviour of the linearised flow for t → 0<sup>−</sup>. In this section we use estimates and proofs from the notes ([S1, Sections 2–5], [S2, Sections 1–7]), and not only the facts (N1)–(N5).

M, c, q, κ, Y<sub>0</sub>, Z<sub>0</sub> are as in Section 1.3, and π is the projection of X<sub>M</sub> onto Y<sub>0</sub> along Z<sub>0</sub>. The formulas (4), (5) and (6) make sense and are true for all t < 0, $`\tau=\frac1{|t|}-1>-1`$.

### 5.1 The theorem

*Symmetries for a general initial time.* Let t<sub>1</sub> < 0 and $`L:=|t_1|`$. For $`p=(\theta,\mu,a,w,\beta)`$ near p<sub>0</sub> put

```math
T:=t_1+\frac L{\mu^2-4\beta L},\qquad\nu:=\frac\mu{\mu^2-4\beta L},\qquad x_0:=2w(T-t_1)+a\,(1+4\beta(T-t_1)),\qquad(26)
```

and for $`t_1\le t\le T`$, with $`s:=t-t_1`$ and $`g:=1+4\beta s`$, let p(t) be as in (19), $`t':=t_1+\frac{\mu^2s}g`$, $`\tilde S_p(t):=𝖦_{p(t)}S(t')`$. For t<sub>1</sub> = −1 these are the formulas of Lemma 4. Since (1) is autonomous, Lemma 4(i) and its proof hold for every t<sub>1</sub> < 0 in place of −1: the three transformations there, applied to $`U_0(s,x)=u(t_1+s,x)`$, give $`𝖦_{p(t)}u(t')`$, and $`|t'|=\frac1g\big(L-(\mu^2-4\beta L)s\big)=(\mu^2-4\beta L)(T-t)/g`$. The neighbourhood $`𝖯_{t_1}`$ of p<sub>0</sub> to which p has to belong depends on t<sub>1</sub>: μ and $`\mu^2-4\beta L`$ have to be close to 1, and then g ≥ ½ for $`t_1\le t\le T`$. In particular S̃<sub>p</sub> is a solution of (1) which blows up at the time T at the point x<sub>0</sub>, and it has the form (20) with 1+t replaced by t−t<sub>1</sub>.

**Theorem F.** *Let d ∈ {1,2}, let M ≥ 10 be even, and b = κ−1 as in Theorem C.*

*(a) For every $`z^*\in𝒫_M`$ there is a solution of Bourgain–Wang type with the regular part z<sup>\*</sup>, and two such solutions agree on the intersection of their intervals. If $`\|z^*\|_{X_M}<R`$, this solution u exists on [−δ,0) with $`\delta=\delta(R)>0`$, it is in $`C([-\delta,0);X_M)`$, and with* $`z=z[z^*]`$

```math
\|u(t)-S(t)-z(t)\|_{L^2}\le C(R)|t|^b,\qquad\|u(t)-S(t)-z(t)\|_{X_2}\le C(R)\qquad(-\delta\le t<0).\qquad(27)
```

*Every solution of Bourgain–Wang type on an interval [t<sub>1</sub>,0) with a regular part in 𝒫<sub>M</sub> is in $`C([t_1,0);X_M)`$.*

*(b) Let t<sub>1</sub> < 0, let N ≥ M be an integer, and let u be a solution of (1) on [t<sub>1</sub>,0) of Bourgain–Wang type with the regular part $`z^*_0\in𝒫_M`$ and with $`u(t_1)\in X_N`$ (for N = M this is no restriction). For every $`R>\|z_0^*\|_{X_M}`$ there is an open neighbourhood 𝒱 of u(t<sub>1</sub>) in X<sub>N</sub> such that the following set 𝒜 is a real-analytic submanifold of X<sub>N</sub> of codimension c, that is, 2M+6 for d = 1 and $`M(M-1)+8`$ for d = 2: 𝒜 is the set of all k ∈ 𝒱 for which the solution ũ of (1) with $`\tilde u(t_1)=k`$ exists on [t<sub>1</sub>,0) and is of Bourgain–Wang type with a regular part $`z^*\in𝒫_M`$, $`\|z^*\|_{X_M}<R`$. The map k ↦ z<sup>\*</sup> is the restriction to 𝒜 of a real-analytic map 𝒱 → 𝒫<sub>M</sub>; in particular $`z^*\to z_0^*`$ in X<sub>M</sub> if $`k\to u(t_1)`$.*

*(c) Let u and z<sub>0</sub><sup>\*</sup> be as in (b), and let N ≥ M+2j with an integer j ≥ 1. For every $`R>\|z_0^*\|_{X_M}`$ and every sufficiently small ε > 0 (depending on R) there is an open neighbourhood 𝒱 of u(t<sub>1</sub>) in X<sub>N</sub> such that the following set ℬ<sub>u</sub> is a C<sup>j</sup> submanifold of X<sub>N</sub> of codimension $`c-(2d+3)`$, that is, 2M+1 for d = 1 and $`M(M-1)+1`$ for d = 2: ℬ<sub>u</sub> is the set of all k ∈ 𝒱 for which there are p, $`|p-p_0|<\varepsilon`$, and, with T, x<sub>0</sub> from (26), $`\tilde z^*\in𝒫_M(x_0)`$, $`\|\tilde z^*\|_{X_M}<R`$, such that the solution ũ of (1) with $`\tilde u(t_1)=k`$ exists on [t<sub>1</sub>,T) and*

```math
\|\tilde u(t)-\tilde S_p(t)-\tilde z(t)\|_{L^2}=O((T-t)^\varrho)\quad(t\to T^-)\qquad\text{for some }\varrho>4,\qquad(28)
```

*where z̃ is the solution of (1) near the time T with $`\tilde z(T)=\tilde z^*`$. p and z̃<sup>\*</sup> are determined by k ∈ ℬ<sub>u</sub>. p, and with it the blow-up time T, the blow-up point x<sub>0</sub>, the scaling ν, the velocity and the phase, are C<sup>j</sup> functions of k ∈ ℬ<sub>u</sub>, and $`\tilde z^*\in X_M`$ is a continuous function of k, with the value z<sub>0</sub><sup>\*</sup> at $`k=u(t_1)`$.*

*In (b) and (c) 𝒱 may be replaced by every smaller open neighbourhood of u(t<sub>1</sub>).*

For u = S, t<sub>1</sub> = −1 (c) extends part 1 of Theorem E: there the regular part is small, here its norm is only bounded by a given number R, on which 𝒱 depends. In (b) and (c) it is not assumed that the regular part is close to z<sub>0</sub><sup>\*</sup>; this is a conclusion.

**Corollary 5.** *Let $`10\le M\le N\le M'`$ be integers, M and M′ even, and let u be a solution of Bourgain–Wang type on [t<sub>1</sub>,0) with a regular part $`z_0^*\in𝒫_{M'}`$. Then $`u(t_1)\in X_{M'}\subset X_N`$. So (b) holds for u, and if N ≥ M+2j, (c) holds, too.*

*In particular this is true for the solutions of Bourgain and Wang: let B ≥ 5, let B<sub>1</sub> ≥ M′ be an integer that belongs to B in [BW, Theorem 1′], let $`\varphi\in𝒫_{B_1}`$ be arbitrary, let $`u=u^\varphi=S+z[\varphi]+w`$ be the solution on [−δ,0) that is constructed there, $`z_0^*=\varphi`$ and $`t_1\in[-\delta,0)`$.*

*Proof.* As $`𝒫_{M'}\subset𝒫_M`$, the first statement follows from the last sentence of (a) with M′ in place of M. As in the proof of Theorem C(d), [BW, Theorem 1′] gives $`\|w(t)\|_{X_B}\le|t|^B`$ for t → 0<sup>−</sup>, and B ≥ 5. So (9) holds for u<sup>φ</sup> with ϱ = 5, and $`\varphi\in𝒫_{B_1}\subset𝒫_{M'}`$. □

With M = 10, N = M′ = 12, j = 1 all solutions of [BW, Theorem 1′] with B ≥ 5 and B<sub>1</sub> ≥ 12 are covered. So each of them is stable in the following conditional sense: the data at the time t<sub>1</sub> which lie on a certain submanifold of X<sub>12</sub> of finite codimension and are close to $`u^\varphi(t_1)`$ in X<sub>12</sub> lead to a blow-up of the same kind, that is, to (28), and the parameters and the regular part change continuously; and all data near $`u^\varphi(t_1)`$ with the property (28), with nearby parameters and with a flat regular part whose norm is bounded by a given number, are on the submanifold. Without the restriction to a submanifold one cannot expect stability: for d = 2, t<sub>1</sub> = −1 and small radial regular parts that vanish to high order at 0, F. Merle, P. Raphaël and J. Szeftel found a continuous curve of data through u<sup>φ</sup>(−1), in the space $`\{v\in H^1:xv\in L^2\}`$, such that the solutions on one side of u<sup>φ</sup>(−1) are global and scatter, and those on the other side blow up with the log–log speed [MRS, Theorem 1.2].

### 5.2 Solutions with a large regular part near the blow-up time

Let $`𝒫_M^R:=\{z^*\in𝒫_M:\|z^*\|_{X_M}<R\}`$. In this subsection M ≥ 8.

**Proposition 6.** *For every R > 0 there are $`\delta_0=\delta_0(R)\in(0,\frac12]`$ and C(R) such that the following holds for every $`\delta\in(0,\delta_0]`$, with $`\tau_0:=\frac1\delta-1\ (\ge1)`$.*

*(i) For $`z^*\in𝒫_M^R`$ there is a solution $`u=u[z^*]\in C([-\delta,0);X_M)`$ of (1) with $`u(t)-S(t)\to z^*`$ in X<sub>q</sub> for t → 0<sup>−</sup>, $`\|u(t)-S(t)\|_{X_2}\le C(R)`$ for −δ ≤ t < 0, and with* $`\eta=(u-S)^\sharp`$

```math
\|\eta(\tau)\|_{L^\infty}\le C(R)\langle\tau\rangle^{-d/2},\qquad\|e^{-|y|/4}\eta(\tau)\|_{L^\infty}\le C(R)\langle\tau\rangle^{-\kappa}\qquad(\tau\ge\tau_0).\qquad(29)
```

*(ii) The map $`\Theta_\delta:𝒫_M^R\to X_M`$, $`\Theta_\delta(z^*):=u[z^*](-\delta)`$, is real-analytic. There are an open set $`V_1\subset X_M`$ and real-analytic maps $`\Lambda_1:V_1\to Z_0`$, $`𝖹_1:V_1\to𝒫_M^R`$ such that DΛ<sub>1</sub>(k) is surjective for all k ∈ V<sub>1</sub>, $`\Theta_\delta(𝒫^R_M)=\{k\in V_1:\Lambda_1(k)=0\}`$, $`𝖹_1(\Theta_\delta(z^*))=z^*`$ for all $`z^*\in𝒫_M^R`$ (so Θ<sub>δ</sub> is a homeomorphism onto its image), and the kernel of $`D\Lambda_1(\Theta_\delta(z^*))`$ is the range of $`D\Theta_\delta(z^*)`$ for all $`z^*\in𝒫_M^R`$.*

*(iii) Let $`z^*\in𝒫_M^R`$, h ∈ 𝒫<sub>M</sub> and $`V(t):=D_{z^*}u[z^*](t)\,h\in X_M`$, −δ ≤ t < 0. Then $`P_0V^\sharp(\tau)\to0`$ for τ → ∞.*

*Reduction of (ii) to an estimate.* Let $`u=u[z^*]`$ and η be as in (i). We shall show: there is an isomorphism 𝔣 of 𝒫<sub>M</sub> onto Y<sub>0</sub> (which does not depend on R, δ) such that for $`z^*\in𝒫_M^R`$

```math
U(-\tau_0)\eta(\tau_0)=𝔣z^*+ℰ(z^*),\qquad\|ℰ(z^*)\|_{X_M}+\|Dℰ(z^*)\|_{ℒ(𝒫_M,X_M)}\le C(R)\langle\tau_0\rangle^{-1/2},\qquad(30)
```

with a real-analytic map $`ℰ:𝒫_M^R\to X_M`$. (30) implies (ii), if δ<sub>0</sub>(R) is small enough: Let $`D_R:=𝔣(𝒫_M^R)`$, a convex open subset of Y<sub>0</sub>, $`ℰ_1:=ℰ\circ𝔣^{-1}`$ and $`\beta(f):=f+\piℰ_1(f)`$, f ∈ D<sub>R</sub>. For small δ we have $`\|D(\piℰ_1)\|\le\frac12`$ on D<sub>R</sub>. So β is injective and Dβ(f) is an isomorphism of Y<sub>0</sub> for f ∈ D<sub>R</sub>; hence β is a real-analytic diffeomorphism of D<sub>R</sub> onto an open set $`U_R\subset Y_0`$. With $`G_R:=(1-\pi)ℰ_1\circ\beta^{-1}:U_R\to Z_0`$

```math
\{f+ℰ_1(f):f\in D_R\}=\{f'+G_R(f'):f'\in U_R\}=\{h\in X_M:\pi h\in U_R,\ (1-\pi)h-G_R(\pi h)=0\}.
```

The derivative of $`h\mapsto(1-\pi)h-G_R(\pi h)`$ is the identity on Z<sub>0</sub>, so it is surjective; its kernel at $`f'+G_R(f')`$ is $`\{\phi+DG_R(f')\phi:\phi\in Y_0\}`$, and this is the range of the derivative of $`f\mapsto f+ℰ_1(f)`$ at $`f=\beta^{-1}(f')`$, because Dβ(f) is an isomorphism. Moreover $`f=\beta^{-1}(\pi(f+ℰ_1(f)))`$. Finally $`\Theta_\delta(z^*)=S(-\delta)+𝒞_\delta U(\tau_0)\big[𝔣z^*+ℰ(z^*)\big]`$, where 𝒞<sub>δ</sub> is the inverse of the map r ↦ r<sup>♯</sup> at the time t = −δ; 𝒞<sub>δ</sub> and U(τ<sub>0</sub>) are isomorphisms of X<sub>M</sub> (for U see the proof of [S2, Lemma 6.1]; the argument is the same for d = 1). So (ii) holds with $`V_1:=\{k\in X_M:\pi h_k\in U_R\}`$, $`\Lambda_1(k):=(1-\pi)h_k-G_R(\pi h_k)`$ and $`𝖹_1(k):=𝔣^{-1}\beta^{-1}(\pi h_k)`$, where $`h_k:=U(-\tau_0)𝒞_\delta^{-1}(k-S(-\delta))`$.

*Proof of Proposition 6 for d = 1.* We use the notation of [S1, Sections 2.6 and 4] with N = M, but we write 𝗑 = (h,n) for the pairs which are called z there. By [S1, (4.11), (5.6)] there is an isomorphism $`ℑ:𝒫_M\toℍ_0`$, the inverse of the map $`h_\infty\mapsto z^*`$. Let $`𝒵_{\tau_0}`$ be the Banach space of all continuous $`𝗑=(h,n):[\tau_0,\infty)\toℍ\times N_0`$ with $`\|𝗑\|:=\sup_{\tau\ge\tau_0}|𝗑(\tau)|_\tau<\infty`$. The integrals in [S1, (4.1)] run over [τ,∞). So [S1, Lemma 4.1] and its proof give with constants independent of τ<sub>0</sub>, for τ ≥ τ<sub>0</sub> and $`(h,n)=𝒩_m(𝗑_1,\dots,𝗑_m)`$,

```math
\|h(\tau)\|_{ℬ_{\langle\tau\rangle}}\le C\langle\tau\rangle^{-1/2}\prod_j\|𝗑_j\|,\qquad|n(\tau)|\le C\langle\tau\rangle^{4-2\kappa}\prod_j\|𝗑_j\|,\qquad\|𝒩_m(𝗑_1,\dots,𝗑_m)\|\le C\langle\tau_0\rangle^{-1/2}\prod_j\|𝗑_j\| .\qquad(31)
```

By [S1, Lemma 2.6 (B2)] there is K = K(R) with $`\|\iota(ℑz^*)\|\le\frac12K`$ for $`z^*\in𝒫_M^R`$. If δ is small, then $`\|𝒩(𝗑)\|\le\frac12K`$ and $`\|D𝒩(𝗑)\|\le\frac12`$ for ‖𝗑‖ < 2K by (31). So the right side of the equation $`𝗑=\iota(ℑz^*)+𝒩(𝗑)`$ maps the ball ‖𝗑‖ ≤ K into itself, and it is a contraction in the ball ‖𝗑‖ < 2K. Hence there is exactly one solution $`𝗑=𝗑[z^*]`$ with ‖𝗑‖ < 2K, and $`\|𝗑[z^*]\|\le K`$. As 𝒩 is a polynomial and $`1-D𝒩(𝗑)`$ is invertible, it is a real-analytic function of z<sup>\*</sup> by the implicit function theorem, and $`\|D𝗑[z^*]\|\le C`$.

(i) By [S1, Lemma 4.3(a)] $`\eta(\tau):=\eta_\tau[𝗑(\tau)]\in C([\tau_0,\infty);X_M)`$ solves (5). (The lemma is stated for τ<sub>0</sub> = 0 and needs no smallness; in its proof the integral equation is differentiated with respect to τ, and this is possible on [τ<sub>0</sub>,∞), too.) Let u be the solution of (1) with $`(u-S)^\sharp=\eta`$. (29) is [S1, Proposition 2.9(a),(d)]. The proof of $`\|u(t)-S(t)\|_{X_{M/2}}\le C`$, $`u(t)-S(t)\to z^*`$ in X<sub>M/2</sub> in [S1, Section 5] (Step 1 and part 1, for $`|t|\le\frac12`$) uses only the bound for $`|𝗑(\tau)|_\tau`$ and $`h(\tau)\to h_\infty=ℑz^*`$ in X<sub>M</sub>, which follows from (31) and [S1, (2.13)].

(ii) Since $`U(\tau)𝒢[h]=𝒢[e^{-i\tau(1+k^2)}h]`$, we get (30) with 𝔣 := 𝒢ℑ, an isomorphism of 𝒫<sub>M</sub> onto $`Y_0=𝒢(ℍ_0)`$, and

```math
ℰ(z^*)=𝒢[h(\tau_0)-ℑz^*]+U(-\tau_0)n(\tau_0),\qquad(h(\tau_0)-ℑz^*,\,n(\tau_0))=𝒩(𝗑[z^*])(\tau_0) .
```

By (31), [S1, (2.13) and Lemma 2.5(c)] the first term is $`\le C(R)\langle\tau_0\rangle^{-1/2}`$ in X<sub>M</sub>. As $`\|U(-\tau_0)|_{N_0}\|\le C\langle\tau_0\rangle^3`$, the second one is $`\le C(R)\langle\tau_0\rangle^{7-2\kappa}`$, and $`2\kappa=M+\frac32\ge\frac{19}2`$. The derivatives with respect to z<sup>\*</sup> are estimated in the same way.

(iii) For every τ ≥ τ<sub>0</sub> the map $`𝗑\mapsto\eta_\tau[𝗑(\tau)]`$ from $`𝒵_{\tau_0}`$ to X<sub>M</sub> is linear and bounded, by [S1, (2.13), Lemmas 2.4(c) and 2.5(c)]. So $`\eta(\tau)\in X_M`$ is a real-analytic function of z<sup>\*</sup>, and $`V^\sharp(\tau)=D_{z^*}\eta(\tau)h=\eta_\tau[𝗑'(\tau)]`$ with $`𝗑'=(h',n')=D𝗑[z^*]h\in𝒵_{\tau_0}`$. As $`P_0𝒢=0`$, we get $`P_0V^\sharp(\tau)=n'(\tau)=O(\langle\tau\rangle^{-\kappa})`$. □

*Proof of Proposition 6 for d = 2.* We use the notation of [S2, Sections 5–7] with N = M. So $`\lambda=(1+\tau)^{-1}`$ and T = ⟨τ⟩ in this proof; the weight $`e^{-\langle y\rangle/8}`$, which is called ϱ there, is denoted by 𝖾. Let $`T_0:=\langle\tau_0\rangle`$; so $`\delta\le\sqrt2T_0^{-1}`$.

*Step 1: the regular part.* Let 𝒵<sub>δ</sub> be the space of all $`z\in C([-\delta,0];X_M)`$ with $`\|z\|_{𝒵_\delta}:=\sup_{-\delta\le t\le0}\|z(t)\|_{[|t|]}<\infty`$. In the proof of [S2, Lemma 5.2] the integral (5.2) runs over an interval of the length |t| ≤ δ; so $`\|z_r[z]\|_{𝒵_\delta}\le C\delta\|z\|_{𝒵_\delta}^3`$, and the same holds for the trilinear form that belongs to z<sub>r</sub>. By [S2, Lemma 5.1(a),(d)] $`\|e^{it\Delta}z^*\|_{𝒵_\delta}\le C_1\|z^*\|_{X_M}`$, where C<sub>1</sub> does not depend on δ. So for small δ and every $`z^*\in𝒫_M^R`$ the map $`z\mapsto e^{it\Delta}z^*+z_r[z]`$ is a contraction with the constant ½ in the ball $`\|z\|_{𝒵_\delta}\le2C_1R`$. Its fixed point is the solution $`z=z[z^*]`$ of Section 1.1, and $`\|z\|_{𝒵_\delta}\le2C_1\|z^*\|_{X_M}`$. By the implicit function theorem $`z[z^*]\in𝒵_\delta`$ is a real-analytic function of $`z^*\in𝒫_M^R`$, and its derivative $`(1-Dz_r[z])^{-1}e^{it\Delta}`$ is bounded by 2C<sub>1</sub>. [S2, Lemmas 5.3 and 5.4] are homogeneous statements for fixed τ, and ζ[z\](τ), ζ<sub>r</sub>(τ) depend only on z(t′), $`-\lambda\le t'\le0`$. If we put $`z(t):=z(-\delta)`$ for $`-1\le t\le-\delta`$, then z ∈ 𝒵 with the same norm, because $`\|\cdot\|_{[s]}`$ is decreasing in s. So they hold for z ∈ 𝒵<sub>δ</sub> and τ ≥ τ<sub>0</sub>, with the additional factors $`\|z\|_{𝒵_\delta}`$ and $`\|z\|^3_{𝒵_\delta}`$ (or $`\prod\|z_i\|_{𝒵_\delta}`$ for the trilinear form).

*Step 2: the space for w.* Let $`\kappa_1:=M-3`$, so $`\kappa_1\ge\kappa+\frac12`$ and κ<sub>1</sub> ≥ 5, since M ≥ 8. Let $`𝕎_{\tau_0}`$ be the space of all $`w\in C([\tau_0,\infty);X_M)`$ with

```math
\|w\|_{𝕎_{\tau_0}}:=\sup_{\tau\ge\tau_0}\Big(T^{M+\frac12}\|P_cw(\tau)\|_{H^M}+T^{\frac12}\big\||y|^MP_cw(\tau)\big\|_{L^2}+T^{\kappa_1}|P_0w(\tau)|\Big)<\infty .
```

[S2, Lemma 6.1] holds on [τ<sub>0</sub>,∞) with this norm, and with constants which do not depend on τ<sub>0</sub>: all integrals in its proof run over subsets of [τ,∞); for the part in N<sub>0</sub> we have $`|P_0ℐ[𝖲](\tau)|\le CBT^{3-M}=CBT^{-\kappa_1}`$, and the uniqueness needs κ<sub>1</sub> > 3.

*Step 3: the source terms.* Let $`𝖲[g,z,w]`$ be the sum of multilinear expressions in [S2, Section 6.3 and the proof of Proposition 6.3], and let $`\|g\|_{X_M}+\|z\|_{𝒵_\delta}+\|w\|_{𝕎_{\tau_0}}\le K`$, K ≥ 1. *Claim: $`𝖲[g,z,0]`$ satisfies the assumptions [S2, (6.5)] of Lemma 6.1 with B = C(K); every multilinear expression with at least one factor w satisfies them with $`B=C(K)T_0^{-1/2}\|w\|_{𝕎_{\tau_0}}`$.* (Here and below different factors w may be different elements of the ball of radius K, and ‖w‖ is the norm of any one of them, which we may choose; so the claim also bounds the derivative with respect to w.) The bounds before [S2, Lemma 6.2] hold, because $`\kappa_1\ge\kappa\ge\frac M2`$, with C(K) in place of Cγ. The first part of the claim is contained in the proof of Lemma 6.2: the expressions without w are 𝖲<sub>1</sub>, $`Q(U𝒲g+\zeta_r)^2`$, ϖζ<sup>2</sup>, ϖ<sup>2</sup>ζ and ϖ<sup>3</sup> (with complex conjugates in some places), see the steps (1), (2), (5), (6), (7) there. In these steps γ ≤ 1 is used only to replace higher powers of γ by γ<sup>2</sup>; and $`\|g\|_{X_N}\le1`$ in [S2, Lemma 3.2 and Proposition 3.3] is only a normalisation, because U𝒲g and ϖ are linear in g. As in the proof of [S2, Proposition 6.3], $`𝖲[g,z,w]\in C([\tau_0,\infty);X_M)`$. For the second part let $`w_c=P_cw`$, n = P<sub>0</sub>w.

* *Terms of 𝖲<sub>2</sub>.* They are $`Qa_1a_2`$ (with complex conjugates in some places), $`a_1\in\{w_c,n\}`$, $`a_2\in\{U𝒲g,\zeta_r,w_c,n\}`$, and belong to 𝖲<sub>a</sub>. We have $`\|𝖾a_1\|_{H^M}\le CT^{-\kappa_1}\|w\|`$, and [S2, (6.10)] for a<sub>2</sub>. So $`\|𝖾^{-1}Qa_1a_2\|_{H^M}\le C\|𝖾a_1\|_{H^M}\|𝖾a_2\|_{H^M}`$ has in $`L^2((\tau,\infty))`$ the norm $`\le C(K)\|w\|T^{-\kappa_1-\frac M2}`$, and $`\kappa_1+\frac M2=\frac{3M}2-3\ge M+1`$. Moreover $`\||y|^MQa_1a_2\|_{L^2}+|P_0(Qa_1a_2)|\le C\|𝖾a_1\|_{L^\infty}\|𝖾a_2\|_{L^\infty}\le C(K)\|w\|T^{-\kappa_1-\kappa}`$, and $`\kappa_1+\kappa=\frac{3M}2-\frac52\ge M+\frac32`$.
* *Terms of 𝖲<sub>3</sub> with n.* They belong to 𝖲<sub>a</sub>, and as in step (3) there $`\|𝖾^{-1}nu_1u_2\|_{H^M}\le C|n|\,\|𝖾u_1\|_{H^M}\|𝖾u_2\|_{H^M}\le C(K)\|w\|T^{-\kappa_1-M}`$. Since κ<sub>1</sub> ≥ 5, all conditions hold with the additional factor $`T^{-1/2}`$.
* *Terms of 𝖲<sub>3</sub> with w<sub>c</sub> and without n.* These are $`w_cu_1u_2`$, $`u_i\in\{\zeta,\varpi,w_c\}`$; they belong to 𝖲<sub>b</sub>, and we have to show $`\|w_cu_1u_2\|_{H^M}\le C(K)\|w\|T^{-M-2}`$. If one of the u<sub>i</sub> is ϖ or w<sub>c</sub>, then the norm is $`\le C(K)\|w_c\|_{H^M}T^{-\frac M2}\le C(K)\|w\|T^{-M-\frac12-\frac M2}`$, because H<sup>M</sup> is an algebra. For w<sub>c</sub> ζζ consider $`\nabla^{b_1}w_c\nabla^{b_2}\zeta\nabla^{b_3}\zeta`$ with $`b_1+b_2+b_3\le M`$, $`b_2\ge b_3`$. By [S2, (5.5)] $`|\nabla^b\zeta|\le C(K)\lambda`$ for b ≤ M−2. So if $`b_2\le M-2`$, the L<sup>2</sup>-norm is $`\le C(K)\lambda^2\|w_c\|_{H^M}\le C(K)\|w\|T^{-M-\frac52}`$. If $`b_2\ge M-1`$, then $`b_1,b_3\le1`$, and by (5.5) $`|\nabla^{b_2}\zeta|\le C(K)\lambda\langle\lambda y\rangle^2+R_{b_2}`$, $`\|R_{b_2}\|_{L^2}\le C(K)\lambda^{M-1}`$. The term with $`R_{b_2}`$ is $`\le C\|w_c\|_{H^M}\cdot C(K)\lambda\cdot\lambda^{M-1}`$ in L<sup>2</sup>. The other one is $`\le C(K)\lambda^2\|\langle\lambda y\rangle^2\nabla^{b_1}w_c\|_{L^2}`$. By Hölder's inequality $`\||y|^pw_c\|_{L^2}\le\|w_c\|_{L^2}^{1-p/M}\||y|^Mw_c\|_{L^2}^{p/M}\le\|w\|T^{p-M-\frac12}`$ for 0 ≤ p ≤ M, and an integration by parts gives

  $`\displaystyle \||y|^2\nabla w_c\|_{L^2}^2\le2\||y|^4w_c\|_{L^2}\|\Delta w_c\|_{L^2}+16\||y|w_c\|_{L^2}^2\le C\|w\|^2T^{4-2M-1} .`$

  So $`\|\langle\lambda y\rangle^2\nabla^{b_1}w_c\|_{L^2}\le C\|w\|T^{-M-\frac12}`$, and this term is $`\le C(K)\|w\|T^{-M-\frac52}`$, too. For the weighted norm put the weight on w<sub>c</sub>: $`\||y|^Mw_cu_1u_2\|_{L^2}\le C(K)\|w\|T^{-\frac12-2}`$. Finally $`|P_0(w_cu_1u_2)|\le C\|w_c\|_{L^2}\|𝖾u_1\|_{L^\infty}\|𝖾u_2\|_{L^2}\le C(K)\|w\|T^{-M-\frac12-M}`$.

*Step 4: the solution.* Let $`𝔗:𝔽_M\to𝒫_M`$ be the isomorphism [S2, (5.4)], and $`g:=𝔗^{-1}z^*`$, $`z:=z[z^*]`$ for $`z^*\in𝒫_M^R`$. By Steps 2 and 3 there is $`K_1=K_1(R)\ge1`$ with $`\|ℐ[𝖲[g,z,0]]\|_{𝕎_{\tau_0}}\le K_1`$, and for small δ the map $`w\mapstoℐ[𝖲[g,z,w]]`$ has a derivative with norm ≤ ½ in the ball $`\|w\|_{𝕎_{\tau_0}}<3K_1`$. It maps the ball $`\|w\|_{𝕎_{\tau_0}}\le2K_1`$ into itself. So it has exactly one fixed point $`w=w[z^*]`$ in this ball, and no other fixed point with $`\|w\|_{𝕎_{\tau_0}}<3K_1`$. By the implicit function theorem w[z<sup>\*</sup>] is a real-analytic function of $`z^*\in𝒫_M^R`$. With $`𝖩(g,z,w):=ℐ[𝖲[g,z,w]]`$ its derivative is $`(1-\partial_w𝖩)^{-1}\big(\partial_g𝖩\,𝔗^{-1}+\partial_z𝖩\,Dz[z^*]\big)`$, and this is ≤ C(R).

(i) By [S2, Section 6.1] $`\eta:=\zeta+\varpi+w=U(\tau)𝒲g+\zeta_r+w\in C([\tau_0,\infty);X_M)`$ solves (5). Let u be the solution of (1) with $`(u-S)^\sharp=\eta`$. (29) follows from the bounds before [S2, Lemma 6.2] and (6.10) there. The estimates (i)–(iv) in the proof of part 1 of [S2, Theorem B] (Section 7.2) are linear in (ϖ,w) and hold for λ ≤ ½; in the last one κ is replaced by κ<sub>1</sub> ≥ κ. They give $`\|u(t)-S(t)-z(t)\|_{X_q}\le C(R)|t|`$ for −δ ≤ t < 0 ($`q=\frac M2-1`$). Since $`z(t)\to z^*`$ in X<sub>M</sub>, $`\|z(t)\|_{X_M}\le C(R)`$ and q ≥ 3, the other statements in (i) follow.

(ii) $`𝔣:=𝒲𝔗^{-1}`$ is an isomorphism of 𝒫<sub>M</sub> onto $`Y_0=𝒲(𝔽_M)`$ [S2, Proposition 4.3], and $`U(-\tau_0)\eta(\tau_0)=𝒲g+ℰ(z^*)`$, $`ℰ(z^*):=U(-\tau_0)w(\tau_0)+U(-\tau_0)\zeta_r(\tau_0)`$. We show

```math
\|U(-\tau_0)w(\tau_0)\|_{X_M}\le CT_0^{-1/2}\|w\|_{𝕎_{\tau_0}},\qquad\|U(-\tau_0)\zeta_r(\tau_0)\|_{X_M}\le CT_0^{-1/2}\prod_{i=1}^3\|z_i\|_{𝒵_\delta},\qquad(32)
```

the first one for all $`w\in𝕎_{\tau_0}`$, and the second one for the trilinear form $`(z_1,z_2,z_3)\mapsto\zeta_r`$. As both expressions are multilinear, and w[z<sup>\*</sup>], z[z<sup>\*</sup>] are real-analytic with bounded derivatives, (32) implies (30).

*First estimate in (32).* $`|U(-\tau_0)P_0w(\tau_0)|\le CT_0^{3-\kappa_1}\|w\|\le CT_0^{-2}\|w\|`$. Let $`v(\sigma):=U(\sigma-\tau_0)P_cw(\tau_0)`$, $`0\le\sigma\le\tau_0`$, and $`M_1:=\sup_\sigma\||y|^Mv(\sigma)\|_{L^2}`$. By [S2, Lemma 1.6] $`\|v(\sigma)\|_{H^M}\le CT_0^{-M-\frac12}\|w\|`$, and by [S2, (6.8)] with G = 0

```math
M_1\le T_0^{-\frac12}\|w\|+CT_0\Big(M_1^{1-\frac1M}\big(T_0^{-M-\frac12}\|w\|\big)^{\frac1M}+T_0^{-M-\frac12}\|w\|\Big)\le CT_0^{-\frac12}\|w\|+CM_1^{1-\frac1M}\big(T_0^{-\frac12}\|w\|\big)^{\frac1M} .
```

So $`M_1\le CT_0^{-1/2}\|w\|`$, and with σ = 0 the first estimate follows. (This is the step "the limit τ<sub>1</sub> → ∞" in the proof of [S2, Lemma 6.1].)

*Second estimate in (32).* We write it for $`z_1=z_2=z_3=z`$, $`\|z\|_{𝒵_\delta}=1`$; the proof for the trilinear form is the same. Let $`\vartheta(s):=U_0(s-\tau_0)\zeta_r(\tau_0)`$, $`0\le s\le\tau_0`$. By [S2, Section 5.2] ϑ = ζ[Z] with the solution $`Z(t):=e^{i(t+\delta)\Delta}z_r(-\delta)`$ of the free equation, that is, with $`G=|z|^2z`$,

```math
Z(-\lambda)=i\int_0^{-\delta}e^{i(-\lambda-t')\Delta}G(t')\,dt',\qquad\delta\le\lambda\le1 .
```

So $`\|Z(-\lambda)\|_{X_M}\le C\delta`$, and in particular $`\|\vartheta(0)\|_{X_M}\le C\delta`$. *Local decay:* $`\|𝖾\vartheta(s)\|_{H^M}\le C\delta\langle s\rangle^{-M}`$ for $`0\le s\le\tau_0`$. For s ≤ 1 this is clear. For s ≥ 1, $`\lambda=(1+s)^{-1}\le\frac12`$, the points $`t'\in[-\delta,0]`$ satisfy $`-\lambda\le t'\le0`$ and $`|-\lambda-t'|\le\lambda`$. So by the claim in the proof of [S2, Lemma 5.4] $`|\nabla^bZ(-\lambda,x)|\le C\delta\lambda^{M-1-b}`$ for b ≤ M−2, $`|x|\le\frac14\sqrt\lambda`$. As in the last step of that proof (now the interval of integration has the length δ in place of λ, so that $`\|Z(-\lambda)\|_{H^M}\le C\delta`$ and $`\|\nabla_y^M[Z(-\lambda,\lambda y)]\|_{L^2_y}=\lambda^{M-1}\|\nabla^MZ(-\lambda)\|_{L^2}\le C\delta\lambda^{M-1}`$), $`\|e^{-\langle y\rangle/16}Z(-\lambda,\lambda\,\cdot)\|_{H^M}\le C\delta\lambda^{M-1}`$, and $`\|𝖾\vartheta(s)\|_{H^M}\le C\delta\lambda^M`$.

By $`\frac d{ds}U(-s)\vartheta(s)=-U(-s)i𝖵\vartheta(s)`$

```math
U(-\tau_0)\zeta_r(\tau_0)=\vartheta(0)-\int_0^{\tau_0}U(-s)\,i𝖵\vartheta(s)\,ds .
```

The N<sub>0</sub>-part of the integral is $`\le C\int_0^\infty\langle s\rangle^3\delta\langle s\rangle^{-M}ds\le C\delta`$. Let $`v(\sigma):=-\int_\sigma^{\tau_0}U(\sigma-s)P_ci𝖵\vartheta(s)ds`$, $`0\le\sigma\le\tau_0`$; we need v(0). By [S2, (2.8)], applied to i𝖵ϑ extended by 0 to s > τ<sub>0</sub>, $`\|v(\sigma)\|_{H^M}\le C\big(\int_\sigma^{\tau_0}\|𝖾\vartheta\|_{H^M}^2ds\big)^{1/2}\le C\delta\langle\sigma\rangle^{-M+\frac12}`$. We have $`v(\tau_0)=0`$, $`\partial_\sigma v=Av+P_ci𝖵\vartheta`$ and $`\||y|^MP_ci𝖵\vartheta(\sigma)\|_{L^2}\le C\|𝖾\vartheta(\sigma)\|_{L^2}\le C\delta\langle\sigma\rangle^{-M}`$, so by [S2, (6.7)] and the first inequality in [S2, (6.8)], with $`G=P_ci𝖵\vartheta`$, $`M_1:=\sup_\sigma\||y|^Mv(\sigma)\|_{L^2}`$ satisfies

```math
M_1\le C\int_0^{\tau_0}\Big(M_1^{1-\frac1M}\big(\delta\langle s\rangle^{-M+\frac12}\big)^{\frac1M}+\delta\langle s\rangle^{-M+\frac12}\Big)ds\le CM_1^{1-\frac1M}\big(\delta T_0^{\frac12}\big)^{\frac1M}+C\delta .
```

So $`M_1\le C\delta T_0^{1/2}\le CT_0^{-1/2}`$. This proves (32).

(iii) For every τ ≥ τ<sub>0</sub> $`\eta(\tau)\in X_M`$ is a real-analytic function of $`z^*\in𝒫_M^R`$, because $`z\mapsto\zeta_r(\tau)`$ and w ↦ w(τ) are continuous polynomial maps of 𝒵<sub>δ</sub> and $`𝕎_{\tau_0}`$ into X<sub>M</sub>. We have $`V^\sharp(\tau)=D_{z^*}\eta(\tau)h=U(\tau)𝒲𝔗^{-1}h+\zeta_r'(\tau)+w'(\tau)`$, where $`w'=Dw[z^*]h\in𝕎_{\tau_0}`$, and ζ<sub>r</sub>′ is a sum of three values of the trilinear form in Step 1 with the arguments $`z,z,Dz[z^*]h`$. P<sub>0</sub> commutes with U(τ) and vanishes on Y<sub>0</sub>, so the first term does not contribute. By [S2, Lemma 5.4] $`|P_0\zeta_r'(\tau)|\le C\|𝖾\zeta_r'(\tau)\|_{L^2}=O(T^{-M-1})`$, and $`|P_0w'(\tau)|=O(T^{-\kappa_1})`$. □

### 5.3 Proof of Theorem F

**(a)** Let $`z^*\in𝒫_M^R`$ and $`u=u[z^*]`$ as in Proposition 6, $`z=z[z^*]`$, with $`\delta\le\delta_0(R)`$ so small that z exists on [−δ,0]. By Section 1.1 $`\|z(t)\|_{X_M}\le C(R)`$. So by Proposition 6(i) the assumptions of Lemma 1 are satisfied with numbers K, a which depend only on R, and we get the first estimate in (27); the second one is clear. In particular u is of Bourgain–Wang type with the regular part z<sup>\*</sup>. Let ũ be another solution of this type with the same z<sup>\*</sup>. The proof of Theorem C(b) uses only large τ, (N4), the bounds (29) for $`\eta_1=(u-S)^\sharp`$, (27) and (9). It shows ũ = u near t = 0, and so ũ = u where both are defined. In particular $`\tilde u(t)\in X_M`$ for t < 0 near 0, and by persistence of regularity (Section 1.1) $`\tilde u(t)\in X_M`$ depends continuously on t in the whole interval on which ũ is defined.

**(b)** By persistence of regularity $`u\in C([t_1,0);X_N)`$, and $`X_N\subset X_M`$. Let $`\delta\le\min(\delta_0(R),|t_1|)`$ be as in (a), for the given R. By (a) $`u=u[z_0^*]`$ on [−δ,0). For k in a small open ball $`𝒱_M\subset X_M`$ with the centre u(t<sub>1</sub>) the solution of (1) with the value k at t<sub>1</sub> exists in $`C([t_1,-\delta];X_M)`$; let Φ(k) be its value at −δ. Since the nonlinearity is a polynomial in u, ū, and since one can also solve from −δ to t<sub>1</sub>, Φ is a real-analytic diffeomorphism of 𝒱<sub>M</sub> onto an open neighbourhood of u(−δ), if 𝒱<sub>M</sub> is small.

Let k ∈ 𝒱<sub>M</sub>. The solution ũ with $`\tilde u(t_1)=k`$ exists on [t<sub>1</sub>,0) and is of Bourgain–Wang type with a regular part $`z^*\in𝒫_M^R`$ if and only if $`\Phi(k)=\Theta_\delta(z^*)`$: "only if" by (a), and if $`\Phi(k)=\Theta_\delta(z^*)`$, then u[z<sup>\*</sup>] continues ũ. By Proposition 6(ii) the set of these k is $`\{k\in𝒱_M:\Phi(k)\in V_1,\ \Lambda_1(\Phi(k))=0\}`$. If the ball 𝒱<sub>M</sub> is small enough, then $`\Phi(𝒱_M)\subset V_1`$, because $`\Phi(u(t_1))=\Theta_\delta(z_0^*)\in V_1`$, and with $`\Lambda_2:=\Lambda_1\circ\Phi:𝒱_M\to Z_0`$

```math
𝒜_M:=\{k\in𝒱_M:\Lambda_2(k)=0\}\qquad(33)
```

is the set of all k ∈ 𝒱<sub>M</sub> for which ũ exists on [t<sub>1</sub>,0) and is of Bourgain–Wang type with a regular part $`z^*\in𝒫_M^R`$. On 𝒜<sub>M</sub> we have $`z^*=𝖹_1(\Phi(k))`$, and $`𝖹_1\circ\Phi:𝒱_M\to𝒫_M`$ is real-analytic with the value z<sub>0</sub><sup>\*</sup> at u(t<sub>1</sub>). Λ<sub>2</sub> is real-analytic, and DΛ<sub>2</sub>(k) is surjective for all k ∈ 𝒱<sub>M</sub>. Let $`𝒱:=𝒱_M\cap X_N`$ (or a smaller open neighbourhood). As in the proof of Proposition 2, $`D\Lambda_2(k)X_N=Z_0`$ for k ∈ 𝒱, since X<sub>N</sub> is dense in X<sub>M</sub>. So $`𝒜=𝒜_M\cap𝒱`$ is a real-analytic submanifold of X<sub>N</sub> of codimension $`\dim Z_0=c`$.

**(c)** Let 𝖣<sub>i</sub>, $`1\le i\le2d+3`$, be the operators i, $`\frac d2+x\cdot\nabla`$, −∂<sub>l</sub>, ix<sub>l</sub>, i|x|<sup>2</sup>, so that $`\partial_{p_i}𝖦_pk|_{p=p_0}=𝖣_ik`$. As $`p(T)\to p_0`$ for p → p<sub>0</sub>, there are a neighbourhood $`𝖯'\subset𝖯_{t_1}`$ of p<sub>0</sub> and a number C<sub>𝖦</sub> ≥ 1, which depend only on t<sub>1</sub> and M, such that $`\|𝖦_{p(T)}^{-1}\|_{ℒ(X_M)}\le C_{𝖦}`$ for p ∈ 𝖯′. Let 𝒱<sub>M</sub>, Λ<sub>2</sub>, 𝒜<sub>M</sub> be as in (33), but for $`R':=C_{𝖦}R`$ in place of R (and with a number δ that belongs to R′).

*Step 1: transversality. The 2d+3 vectors $`D\Lambda_2(u(t_1))\,𝖣_iu(t_1)\in Z_0`$ are linearly independent.* Let $`\phi:=\sum_i\gamma_i𝖣_iu(t_1)\ (\in X_{N-2}\subset X_M)`$, $`\gamma=(\theta,\mu_1,a,w,\beta)\inℝ^{2d+3}`$, and $`D\Lambda_2(u(t_1))\phi=0`$. We have to show γ = 0.

For $`t\in[t_1,0)`$ let $`V(t)\in X_M`$ be the derivative at u(t<sub>1</sub>) in the direction ϕ of the map which takes the value of a solution at t<sub>1</sub> to its value at t. By assumption $`D\Lambda_1(u(-\delta))V(-\delta)=0`$. So by Proposition 6(ii) there is h ∈ 𝒫<sub>M</sub> with $`V(-\delta)=D\Theta_\delta(z_0^*)h`$, and applying the derivative of the flow from −δ to t we get $`V(t)=D_{z^*}u[z_0^*](t)h`$ for −δ ≤ t < 0. By Proposition 6(iii)

```math
P_0V^\sharp(\tau)\to0\qquad(\tau\to\infty).\qquad(34)
```

On the other hand let $`p_\epsilon:=p_0+\epsilon\gamma`$. By Lemma 3 $`\epsilon\mapsto𝖦_{p_\epsilon}u(t_1)\in X_M`$ is C<sup>1</sup> with the derivative ϕ at ϵ = 0. By Lemma 4(i) (for t<sub>1</sub> in place of −1) the solution with this initial value is $`𝖦_{p_\epsilon(t)}u(t'_\epsilon)`$, where p<sub>ϵ</sub>(t), t′<sub>ϵ</sub> belong to p<sub>ϵ</sub>. Hence for $`t_1\le t<0`$

```math
V(t)=\frac d{d\epsilon}\Big|_{\epsilon=0}𝖦_{p_\epsilon(t)}u(t'_\epsilon)=𝖫_tu(t),\qquad𝖫_t:=\sum_i\gamma_i(t)\,𝖣_i+\sigma(t)\,\partial_t,\qquad(35)
```

```math
(\gamma_i(t))=(\theta,\ \mu_1-4\beta s,\ a+2sw,\ w,\ \beta),\qquad\sigma(t)=2\mu_1s-4\beta s^2,\qquad s=t-t_1 .
```

Here we write $`𝖦_{p_\epsilon(t)}u(t'_\epsilon)-u(t)=(𝖦_{p_\epsilon(t)}-1)u(t)+𝖦_{p_\epsilon(t)}(u(t'_\epsilon)-u(t))`$. The first term is treated with Lemma 3. In the second one $`\epsilon^{-1}(u(t'_\epsilon)-u(t))\to\sigma(t)\partial_tu(t)`$ in X<sub>N−2</sub>, because $`u\in C^1([t_1,0);X_{N-2})`$ by (1), and $`𝖦_{p_\epsilon(t)}\to1`$ strongly on X<sub>N−2</sub>. As N−2 ≥ M, these are also limits in X<sub>M</sub>. We insert u = S+f, f := u−S.

*The part of S.* (35) holds for S in place of u, too. So $`𝖫_tS(t)`$ is the derivative with respect to ϵ of a family of solutions of (1) which is equal to S for ϵ = 0, and by (5) $`(𝖫_tS)^\sharp`$ is a solution of $`\partial_\tau\phi=A\phi`$, because F has no linear terms. At t = t<sub>1</sub>, $`\tau=\tau_1:=\frac1L-1`$, its value is $`e:=\sum_i\gamma_i(𝖣_iS(t_1))^\sharp`$, and the functions $`(𝖣_iS(t_1))^\sharp`$ are

```math
iQ,\qquad Q_1-\tfrac{iL}2|y|^2Q,\qquad-\tfrac1L\partial_lQ+\tfrac i2y_lQ,\qquad iLy_lQ,\qquad iL^2|y|^2Q .
```

They are linearly independent elements of N<sub>0</sub>, see (8). So $`(𝖫_tS)^\sharp(\tau)=U(\tau-\tau_1)e`$, and since A is nilpotent on N<sub>0</sub>, this is a polynomial in τ with values in N<sub>0</sub> which is equal to e at τ = τ<sub>1</sub>.

*The part of f.* We show $`P_0(𝖫_tf)^\sharp(\tau)\to0`$. By the formula for P<sub>0</sub> in the notes ([S1, (2.10)], [S2, (1.12)]) it is enough to show $`\omega((𝖫_tf)^\sharp,m)\to0`$ for every m ∈ N<sub>0</sub>, where $`\omega(f_1,f_2)=\mathrm{Im}\int f_1\overline{f_2}`$. Let m<sub>t</sub> be the function with $`(m_t)^\sharp=m`$ at the time t, that is, $`m_t(x)=e^{i+i\tau}|t|^{-d/2}m(y)e^{-i|t||y|^2/4}`$, $`y=x/|t|`$. By (4) $`\omega((𝖫_tf)^\sharp,m)=\omega(𝖫_tf,m_t)`$. Since m and its derivatives are $`O(e^{-|y|/2})`$, $`|\nabla_x^{b'}m_t(x)|\le C|t|^{-b'-\frac d2}\langle y\rangle^{b'}e^{-|y|/2}`$ for b′ ≤ 2, −δ ≤ t < 0. With η = f<sup>♯</sup>, $`|f(t,x)|=|t|^{-d/2}|\eta(\tau,y)|`$, we get for a′, b′ ≤ 2

```math
\int|x|^{a'}|f(t,x)|\,|\nabla_x^{b'}m_t(x)|\,dx\le C|t|^{a'-b'}\int\langle y\rangle^{4}e^{-|y|/2}|\eta(\tau,y)|\,dy\le C|t|^{-2}\|e^{-|y|/4}\eta(\tau)\|_{L^\infty} .\qquad(36)
```

In $`\omega(𝖣_if,m_t)`$ we move the derivatives to m<sub>t</sub>; so $`|\omega(𝖣_if,m_t)|`$ is bounded by the right side of (36). By (1) $`\partial_tf=i\Delta f+i(|u|^{4/d}u-|S|^{4/d}S)`$, and $`\big||u|^{4/d}u-|S|^{4/d}S\big|\le C(|S|^{4/d}+|f|^{4/d})|f|\le C(R)|t|^{-2}|f|`$, because |S| and |f| are $`\le C(R)|t|^{-d/2}`$. Here we use (36) with a′ = b′ = 0, where the power $`|t|^{a'-b'}`$ in the middle is 1. So $`|\omega(\partial_tf,m_t)|\le C(R)|t|^{-2}\|e^{-|y|/4}\eta(\tau)\|_{L^\infty}`$. The coefficients of 𝖫<sub>t</sub> are bounded. By (29) $`|\omega((𝖫_tf)^\sharp,m)|\le C|t|^{-2}\langle\tau\rangle^{-\kappa}\to0`$, since κ > 2.

Together with (34) $`U(\tau-\tau_1)e=P_0(𝖫_tS)^\sharp=P_0V^\sharp-P_0(𝖫_tf)^\sharp\to0`$ for τ → ∞. A polynomial which tends to 0 is 0. So e = 0 and γ = 0.

*Step 2: the manifold.* For (p,k) near $`(p_0,u(t_1))`$ in $`ℝ^{2d+3}\times X_N`$ let $`H(p,k):=\Lambda_2(𝖦_p^{-1}k)\in Z_0`$. By Lemma 3 H is C<sup>j</sup>, $`H(p_0,u(t_1))=0`$, and $`\partial_{p_i}H(p_0,u(t_1))=-D\Lambda_2(u(t_1))𝖣_iu(t_1)`$. By Step 1 these vectors are linearly independent, and $`D\Lambda_2(u(t_1))X_N=Z_0`$. Now the part "Elimination of p" in the proof of Theorem D applies word for word, with Λ<sub>2</sub>, $`D\Lambda_2(u(t_1))`$, 𝒱<sub>M</sub>, u(t<sub>1</sub>), 𝒜<sub>M</sub> in place of Λ′, ℓ, V′, S(−1), ℳ, and with the span of the vectors $`D\Lambda_2(u(t_1))𝖣_iu(t_1)`$ as E′; P is chosen as a subset of 𝖯′. So there are open neighbourhoods P of p<sub>0</sub> and 𝒱<sub>0</sub> of u(t<sub>1</sub>) in X<sub>N</sub> and a C<sup>j</sup> map $`𝗉:𝒱_0\to P`$ such that for every open 𝒱 ⊂ 𝒱<sub>0</sub> with $`u(t_1)\in𝒱`$ the set $`𝒱\cap\bigcup_{p\in P}𝖦_p𝒜_M`$ is a C<sup>j</sup> submanifold of X<sub>N</sub> of codimension $`c-(2d+3)`$, and for k in this set p = 𝗉(k) is the only p ∈ P with $`k\in𝖦_p𝒜_M`$.

*Step 3: this is the set ℬ<sub>u</sub>.* Let ε > 0 be small; how small, depends on P, 𝒱<sub>M</sub> and u. Let k ∈ 𝒱 have the property in (c) with p, z̃<sup>\*</sup>. As in Step 1 of the proof of Theorem E, $`\tilde u(t)=𝖦_{p(t)}u'(t')`$ with a solution u′ on [t<sub>1</sub>,0), $`u'(t_1)=𝖦_p^{-1}k`$, and u′ is of Bourgain–Wang type with the regular part $`z^*:=𝖦_{p(T)}^{-1}\tilde z^*\in𝒫_M`$, $`\|z^*\|_{X_M}<C_{𝖦}R=R'`$. (The solution $`𝖦_{p(t)}z[z^*](t')`$ is defined for t near T, and it is equal to z̃.) If ε and 𝒱 are small, then p ∈ P and $`𝖦_p^{-1}k\in𝒱_M`$. So $`𝖦_p^{-1}k\in𝒜_M`$.

Conversely, let k ∈ 𝒱, p ∈ P, $`k':=𝖦_p^{-1}k\in𝒜_M`$. Then p = 𝗉(k). Let u′ be the solution with $`u'(t_1)=k'`$, z<sup>\*</sup> its regular part, $`\tilde z^*:=𝖦_{p(T)}z^*\in𝒫_M(x_0)`$. If $`k\to u(t_1)`$ in X<sub>N</sub>, then p → p<sub>0</sub>, $`k'\to u(t_1)`$ in X<sub>M</sub>, and $`z^*\to z_0^*`$, $`\tilde z^*\to z_0^*`$ in X<sub>M</sub> by (b). So if 𝒱 is small (depending on ε), then $`|p-p_0|<\varepsilon`$ and $`\|\tilde z^*\|_{X_M}<R`$, since $`\|z_0^*\|_{X_M}<R`$. By Lemma 4(i) $`\tilde u(t)=𝖦_{p(t)}u'(t')`$, and (28) follows from (27) for u′, with ϱ = b. So k has the property in (c).

Therefore $`ℬ_u=𝒱\cap\bigcup_{p\in P}𝖦_p𝒜_M`$. The uniqueness of p, and the regularity of p = 𝗉(k), are in Step 2; $`\tilde z^*=𝖦_{p(T)}z^*(𝖦_p^{-1}k)`$ is determined by k and continuous. □

### 5.4 All solutions of this type: the regular part as parameter

**Corollary 7.** *Let d ∈ {1,2}, let M ≥ 10 be even and t<sub>1</sub> < 0. Let 𝒟 be the set of all $`z^*\in𝒫_M`$ for which there is a solution u of Bourgain–Wang type on [t<sub>1</sub>,0) with the regular part z<sup>\*</sup>, and let $`\Theta(z^*):=u(t_1)`$ for this solution; by Theorem F(a) it is unique, and $`\Theta(z^*)\in X_M`$. Then 𝒟 is an open subset of 𝒫<sub>M</sub>, 0 ∈ 𝒟, and $`\Theta:𝒟\to X_M`$ is injective and real-analytic. For R > 0 let $`𝒟_R:=\{z^*\in𝒟:\|z^*\|_{X_M}<R\}`$. So Θ(𝒟<sub>R</sub>) is the set of all $`k\in L^2(ℝ^d)`$ for which the solution ũ of (1) with $`\tilde u(t_1)=k`$ exists on [t<sub>1</sub>,0) and is of Bourgain–Wang type with a regular part $`z^*\in𝒫_M`$, $`\|z^*\|_{X_M}<R`$. This set is a real-analytic submanifold of X<sub>M</sub> of codimension c, and $`\Theta:𝒟_R\to\Theta(𝒟_R)`$ is a real-analytic diffeomorphism.*

*Proof.* u(t<sub>1</sub>) determines u, and u determines z<sup>\*</sup>; so Θ is injective. For z<sup>\*</sup> = 0 we have u = S.

*𝒟 is open and Θ is real-analytic.* Let $`z_0^*\in𝒟_R`$, and let δ, 𝒱<sub>M</sub>, Φ be as in the proof of Theorem F(b) for N = M and this R. Φ(𝒱<sub>M</sub>) is a neighbourhood of $`\Phi(\Theta(z_0^*))=\Theta_\delta(z_0^*)`$, and Θ<sub>δ</sub> is continuous. So for $`z^*\in𝒫_M`$ near z<sub>0</sub><sup>\*</sup> the solution with the value $`\Phi^{-1}(\Theta_\delta(z^*))`$ at t<sub>1</sub> is in $`C([t_1,-\delta];X_M)`$, and u[z<sup>\*</sup>] continues it. Hence z<sup>\*</sup> ∈ 𝒟 and $`\Theta(z^*)=\Phi^{-1}(\Theta_\delta(z^*))`$.

*The image.* Let $`k_0=\Theta(z_0^*)`$, $`z_0^*\in𝒟_R`$. By Theorem F(b) with N = M and this R there is an open neighbourhood 𝒱 of k<sub>0</sub> in X<sub>M</sub> such that $`\Theta(𝒟_R)\cap𝒱`$ is a real-analytic submanifold of codimension c, on which Θ<sup>−1</sup> is the restriction of a real-analytic map 𝒱 → 𝒫<sub>M</sub>. As $`k_0\in\Theta(𝒟_R)`$ is arbitrary, this proves the last statement. □

So the solutions of this type on [t<sub>1</sub>,0), regular parts of any size included, are parametrised by their regular parts, and for every R the data with $`\|z^*\|_{X_M}<R`$ form a submanifold of codimension c. For the union Θ(𝒟) of these submanifolds this is not claimed: we do not know whether data with larger and larger regular parts can accumulate at a point of Θ(𝒟).

### 5.5 Radial data

Let K = O(d) act on functions by $`(𝗌f)(x)=f(𝗌^{-1}x)`$, 𝗌 ∈ K; for d = 1 this is the reflection. For a space W on which K acts let W<sup>K</sup> be the subspace of the fixed vectors. So X<sub>n</sub><sup>K</sup> consists of the radial functions in X<sub>n</sub> (d = 2) or of the even ones (d = 1). In the proof below and in the remarks on it *radial* means *even* if d = 1.

**Proposition 8.** *Let u, z<sub>0</sub><sup>\*</sup>, N and j be as in Theorem F(c), and let $`u(t_1)\in X_N^K`$. For every $`R>\|z_0^*\|_{X_M}`$ and every sufficiently small ε > 0 there is an open neighbourhood 𝒱′ of u(t<sub>1</sub>) in X<sub>N</sub><sup>K</sup> such that the set of all k ∈ 𝒱′ with the property in Theorem F(c) is a C<sup>j</sup> submanifold of X<sub>N</sub><sup>K</sup> of codimension M+1.*

For M = 10 this is 11, for even data on the line and for radial data in the plane. Again it is the number of the flatness conditions plus one: for $`z^*\in X_M^K`$ the Taylor polynomial at 0 is a polynomial in |x|<sup>2</sup>, so the flatness consists of M/2 complex conditions, one for every even order ≤ M−2. For u = S, t<sub>1</sub> = −1 and small R this is the version of Theorem E for radial data. By the uniqueness of p the parameters a, w of a radial datum are 0; so the blow-up point is 0, and only the blow-up time, the scaling and the phase are free.

*Proof.* K acts on X<sub>N</sub> and X<sub>M</sub> by linear isometries, and the action is strongly continuous. We shall use averages with respect to the Haar measure of K (total mass 1). For closed K-invariant subspaces $`W_2\subset W_1`$ with $`\dim W_1/W_2<\infty`$ they give $`(W_1/W_2)^K=W_1^K/W_2^K`$. If Π is a bounded projection onto a K-invariant closed subspace, the average of $`𝗌\Pi𝗌^{-1}`$, 𝗌 ∈ K, is a bounded projection onto the same subspace which commutes with K.

*Step 1: the submanifold.* Let $`k_0:=u(t_1)`$. By uniqueness u(t) is radial for all t; so z<sub>0</sub><sup>\*</sup> is radial. Let 𝒱 in Theorem F(c) be an open ball with the centre k<sub>0</sub>. Then ℬ<sub>u</sub> is K-invariant: as in the proof of Theorem E, part 2, 𝗌 ∈ K maps a solution with (28), p, z̃<sup>\*</sup> to a solution with (28), $`p'=(\theta,\mu,𝗌a,𝗌w,\beta)`$, $`𝗌\tilde z^*`$, and $`\|𝗌\tilde z^*\|_{X_M}=\|\tilde z^*\|_{X_M}`$. Let T ⊂ X<sub>N</sub> be the tangent space of ℬ<sub>u</sub> at k<sub>0</sub> (in this proof T is not the blow-up time). It is closed, K-invariant and of finite codimension. Let π<sub>T</sub> be a bounded projection of X<sub>N</sub> onto T which commutes with K, and $`C_T:=\ker\pi_T`$. By the implicit function theorem there are balls T<sub>r</sub> ⊂ T and B′ ⊂ C<sub>T</sub> with the centre 0 and a C<sup>j</sup> map $`g:T_r\to B'`$ such that for f ∈ T<sub>r</sub>, v ∈ B′ we have $`k_0+f+v\inℬ_u`$ if and only if v = g(f). Since ℬ<sub>u</sub> is K-invariant, $`g(𝗌f)=𝗌g(f)`$ for 𝗌 ∈ K. So $`k_0+f+v`$, f ∈ T<sub>r</sub>, v ∈ B′, is a radial element of ℬ<sub>u</sub> if and only if f ∈ T<sup>K</sup> and v = g(f), and then $`v\in C_T^K`$. As $`X_N^K=T^K\oplus C_T^K`$, the radial elements of ℬ<sub>u</sub> near k<sub>0</sub> form a C<sup>j</sup> submanifold of X<sub>N</sub><sup>K</sup> of codimension $`\dim C_T^K=\dim(X_N/T)^K`$.

*Step 2: $`\dim(X_N/T)^K=\dim(X_M/T_M)^K-3`$, where $`T_M:=\ker D\Lambda_2(k_0)\subset X_M`$.* In this step and in Step 3 𝒱<sub>M</sub>, Φ, Λ<sub>2</sub>, 𝒜<sub>M</sub>, R′ ≥ R and δ (which belongs to R′) are as in the proof of Theorem F(c), and 𝒱<sub>M</sub> is an open ball with the centre k<sub>0</sub>. Then 𝒜<sub>M</sub> is K-invariant, as in Step 1, and T<sub>M</sub>, its tangent space at k<sub>0</sub>, is K-invariant. Let E<sub>u</sub> be the span of the 2d+3 vectors $`𝖣_ik_0`$. By Steps 1 and 2 in the proof of Theorem F(c) they are linearly independent, $`E_u\cap T_M=\{0\}`$, and $`T=X_N\cap(T_M\oplus E_u)`$. As X<sub>N</sub> is dense in X<sub>M</sub>, X<sub>N</sub>/T and $`X_M/(T_M\oplus E_u)`$ are isomorphic, and the isomorphism commutes with K. We have $`𝗌\,\partial_{a}k_0=\partial_{𝗌a}k_0`$ for the derivative $`\partial_a=\sum_la_l\partial_l`$, and $`𝗌\,(a\cdot x)k_0=(𝗌a\cdot x)k_0`$. So E<sub>u</sub><sup>K</sup> is the span of ik<sub>0</sub>, $`(\frac d2+x\cdot\nabla)k_0`$ and $`i|x|^2k_0`$, and $`\dim E_u^K=3`$.

*Step 3: $`\dim(X_M/T_M)^K=\dim(X_M/Y_0)^K`$.* For $`z^*\in𝒫_M^R`$ let 𝖱(z<sup>\*</sup>) be the range of $`D\Theta_\delta(z^*)`$. By uniqueness $`\Theta_\delta(𝗌z^*)=𝗌\Theta_\delta(z^*)`$, and the flow commutes with K. So 𝖱(z<sup>\*</sup>) is K-invariant for radial z<sup>\*</sup>. As $`\Lambda_2=\Lambda_1\circ\Phi`$, Proposition 6(ii) shows that DΦ(k<sub>0</sub>) maps T<sub>M</sub> onto $`𝖱(z_0^*)`$; so it induces an isomorphism of $`X_M/T_M`$ onto $`X_M/𝖱(z_0^*)`$, which commutes with K. With the notation in the reduction after Proposition 6, 𝖱(z<sup>\*</sup>) is the range of $`𝒞_\delta U(\tau_0)(1+Dℰ_1(𝔣z^*))`$ on Y<sub>0</sub>, and

```math
\Pi_{z^*}:=𝒞_\delta U(\tau_0)\,(1+Dℰ_1(f))\,D\beta(f)^{-1}\pi\,\big(𝒞_\delta U(\tau_0)\big)^{-1},\qquad f=𝔣z^*,
```

is a bounded projection onto 𝖱(z<sup>\*</sup>) which is continuous in z<sup>\*</sup> with respect to the operator norm. For $`z^*=rz_0^*`$, 0 ≤ r ≤ 1, let Π̅<sub>r</sub> be the average of $`𝗌\Pi_{z^*}𝗌^{-1}`$ over 𝗌 ∈ K. The restrictions of $`1-\overline\Pi_r`$ to X<sub>M</sub><sup>K</sup> are projections of the finite rank $`\dim(X_M/𝖱(rz_0^*))^K`$, and they are continuous in r; so this rank does not depend on r. For small z<sup>\*</sup> the solutions u[z<sup>\*</sup>] have their data at t = −1 in ℳ, near S(−1), by Theorem C(a), the uniqueness in Theorem F(a) and (N2). So 𝖱(0) is contained in the image of the tangent space 𝒞Y<sub>0</sub> of ℳ at S(−1) under the derivative of the flow from −1 to −δ, which is an isomorphism of X<sub>M</sub> and commutes with K, as 𝒞 does. Both spaces have the codimension c (Proposition 6(ii)), so they are equal. Therefore $`\dim(X_M/𝖱(z_0^*))^K=\dim(X_M/Y_0)^K`$. (There is a shorter way to find 𝖱(0), which needs neither Theorem C(a) nor (N2) nor the flow from −1 to −δ: the map ℰ in (30) has no terms of first order in z<sup>\*</sup>. In the notation of the proof of Proposition 6: for d = 1 𝒩 has only terms of degree ≥ 2 [S1, (4.3)], and 𝗑[0] = 0; for d = 2 ζ<sub>r</sub> is trilinear in z, $`𝖲[g,z,w]`$ has only terms of degree ≥ 2 [S2, proof of Proposition 6.3], and z[0] = 0, w[0] = 0. So Dℰ(0) = 0 and $`𝖱(0)=𝒞_\delta U(\tau_0)Y_0`$, and $`𝒞_\delta U(\tau_0)`$ is an isomorphism of X<sub>M</sub> which commutes with K.)

*Step 4: $`\dim(X_M/Y_0)^K=M+4`$.* For d = 2 this is the remark on radial data in [S2, Section 0.5]. For d = 1 the isomorphism $`f\mapsto(P_0f,ℱ_+[f],ℱ_-[f])`$ in [S1, (4.7)] respects the parity, and by [S1, (4.8)] an even function f is in Y<sub>0</sub> if and only if P<sub>0</sub>f = 0 and $`\partial_k^jℱ_+[f](0)=0`$ for $`j=1,3,\dots,M-1`$. The first condition consists of 4 real conditions, because N<sub>0</sub> has the four even basis elements iQ, Q<sub>1</sub>, iy<sup>2</sup>Q, ρ [S1, Lemma 1.1], and the second one of M independent real ones. By Steps 1 to 4 the codimension is $`M+4-3=M+1`$. □

The same proof with {0} in place of E<sub>u</sub> in Step 2 gives the result for fixed parameters: if N ≥ M and $`u(t_1)\in X_N^K`$, then the radial elements of the set 𝒜 in Theorem F(b) form near u(t<sub>1</sub>) a real-analytic submanifold of X<sub>N</sub><sup>K</sup> of codimension M+4. (Near S(−1) and for N = M this is noted in [S2, Section 0.5] for d = 2 and in [P1, Section 9.2] for d = 1.)

### 5.6 Remarks on Theorem F

* *What is not claimed.* Theorem F(b), (c) are local statements. It is not excluded that arbitrarily close to u(t<sub>1</sub>) there are other data with a blow-up of this kind, but with parameters that are not close to those of u, or with larger and larger regular parts. ε and 𝒱 depend on u, t<sub>1</sub>, M, N, j and R, and 𝒱 depends on ε.
* *Invariance.* As in the proof of Theorem E, part 2, one sees that ℬ<sub>u</sub> is locally invariant under the flow of (1) and under the operators 𝖦<sub>p′</sub> with p′ near p<sub>0</sub>. (For the flow use $`S(t)=𝖦_{𝗊(t)}S(t_1)`$, $`𝗊(t)=\big(\frac1{|t|}-\frac1L,\frac L{|t|},0,0,\frac14(\frac L{|t|^2}-\frac1{|t|})\big)`$, $`L=|t_1|`$. Here z̃ need not exist on the whole interval [t<sub>1</sub>,T], but (28) uses it only near the time T.)
* *What was known.* The solutions for all $`\varphi\in𝒫_{B_1}`$ are the theorem of Bourgain and Wang. They also note that w = w<sub>φ</sub> depends on φ in a Lipschitz way, as a map from $`𝒫_{B_1}`$ to X<sub>B</sub>, where B<sub>1</sub> is large compared with B [BW, (3.47)]. In Theorem F(a) z<sup>\*</sup> and the solution are in the same space X<sub>M</sub>; this, and the characterisation of the range of the linear map 𝔣 in the notes, make the statements on submanifolds possible.

---

## 6. Remarks

* **What this adds to the notes.** In the notes the codimension is exact for the manifold which is constructed there, but it is not claimed that this manifold contains all data with the same blow-up behaviour. Theorem C says that it does, locally, if the derivatives of order ≤ 9 (d = 1) or ≤ 8 (d = 2), or more of them, are required to vanish; Theorems E and F say the same of the manifolds which one gets if the symmetries are added or if the regular part is not small. So the codimension belongs to the blow-up behaviour (9) or (25) with the prescribed flatness, and not to the method. (It depends on the flatness: for $`z^*\in𝒫_{M'}`$, M′ > M, one gets a smaller set.) This is one way to make precise the remark of Bourgain and Wang [BW, p. 201] that there should be stability near the pseudo-conformal solution if the data are restricted to "appropriate finite codimensional spaces".
* **Only a rate in L<sup>2</sup> is assumed.** In (9), (25) and (28) nothing is said about derivatives of the difference or about its decay in x. That the data belong to X<sub>M</sub> is a conclusion in Theorem C, in Theorem F(a) and in Step 1 of the proof of Theorem E.
* **The flatness is an assumption.** (9) and (25) contain the condition that the regular part is flat at the blow-up point, as in [BW]. (In Theorems C and E it is also small. This is not assumed in [BW], and by Theorem F it is not needed.) Theorem E counts 2M or M(M−1) conditions for the flatness and *one* more. This is consistent with the conjecture, attributed to G. Perelman for d = 1 (see [S1, Section 6.2], [S2, Section 8.1]), that there is a manifold of codimension one of initial data with this blow-up behaviour. **This conjecture is not proved here**, and the theorems say nothing about regular parts that are not flat. (For d = 1 solutions with a regular part that is not flat are known: Y. Martel and I. Naumkin constructed solutions with $`u(t)-S(t)\to r^*`$ in L<sup>2</sup>, where $`r^*(x)=|x|+i\kappa_*x^2`$ near 0, see [S1, Section 6.5]. The theorem of [KS] has no flatness condition, see the item "Sets of data" below, but it does not describe the regular parts of the solutions.)
* **A condition besides the flatness is necessary.** Let $`u_0\inℳ^{\mathrm{sym}}`$. By conservation of mass and (22) $`\|u_0\|_{L^2}^2=\|Q\|_{L^2}^2+\|\tilde z^*\|_{L^2}^2`$. So $`\|u_0\|_{L^2}=\|Q\|_{L^2}`$ only if $`\tilde z^*=0`$, that is, $`\tilde u=\tilde S_p`$ by (N2). Data in H<sup>1</sup> with $`\|u_0\|_{L^2}<\|Q\|_{L^2}`$, for example $`(1-\epsilon)S(-1)`$, give global solutions (M. Weinstein, see [S1, Section 6.3]; this follows from the sharp Gagliardo–Nirenberg inequality and the conservation of mass and energy). This does not depend on the flatness: also without it the data with this blow-up behaviour do not fill a neighbourhood of S(−1). The argument gives only the inequality $`\|u_0\|_{L^2}\ge\|Q\|_{L^2}`$; that the additional condition is one equation is proved here only for flat regular parts (Theorem D; for its first order see the end of Section 3.3).
* **Uniqueness was known.** That a solution is determined by its regular part under a condition similar to (9) is known. For z<sup>\*</sup> = 0 no rate is needed: let $`\|u(t)-S(t)\|_{L^2}\to0`$ for t → 0<sup>−</sup>. Then u has the mass of Q, and it blows up at the time 0, because S(t) has a constant norm and tends weakly to 0, so that u(t) has no limit in L<sup>2</sup>. By the classification of the blow-up solutions with this mass (F. Merle for data in H<sup>1</sup>, see [D2, Theorem 4]; B. Dodson [D1, Theorem 5], [D2, Theorem 3] for data in L<sup>2</sup>) u is a soliton or a symmetric copy of S; the solitons exist for all times, so u is a copy of S with the blow-up time 0. Since $`|u|-|S|\to0`$ in L<sup>2</sup>, the scaling, the blow-up point and the velocity are those of S, and since u−S → 0, the phase is the same, too; so u = S. For z<sup>\*</sup> ≠ 0 all results that we know need a rate. For d = 2, for z<sup>\*</sup> of any size which is flat at 0 of a sufficiently high order (depending on A), and for the class $`\|u-S-z\|_{X_{A}}\le|t|^{A}`$, A a given integer, the uniqueness is attributed to [BW] in [MRS, Theorem 1.1]; [BW, Theorem 1′] itself states only the existence. [MRS, Proposition 4.3] is for d = 2 and small radial $`z^*\in H^{17}`$ whose derivatives of order ≤ 14 vanish at 0, with the rates |t|<sup>5</sup> in L<sup>2</sup> and |t|<sup>4</sup> in H<sup>1</sup>. [RSZ, Theorem 1.4] is for d = 1, 2, also for several blow-up points (if their scalings are close to each other or the points are far apart), and for z<sup>\*</sup> with small norms $`\|z^*\|_{H^{2m+2+d}}`$, m ≥ 10, and $`\|\langle x\rangle z^*\|_{H^1}`$, whose derivatives of order ≤ 2m vanish at the blow-up points, with the rates $`|t|^{4+\epsilon}`$ in L<sup>2</sup> and $`|t|^{3+\epsilon}`$ for the gradient, ϵ > 0; the authors write that "it would be very interesting to prove the uniqueness in the low asymptotic regime" [RSZ, Remark 1.3(iv)]. (Without a regular part, but for several blow-up points as in [RSZ], a rate |t|<sup>ϵ</sup>, ϵ > 0, in H<sup>1</sup> is enough [CSZ, Theorem 1.3].) The proofs in [MRS] and [RSZ] use a monotonicity formula. The short proof of Theorem C(b) uses the bounds (N4) for the linearised flow and the local decay (N3). It assumes only a rate in L<sup>2</sup>, and in Theorem F(a) z<sup>\*</sup> need not be small, in contrast to [MRS, Proposition 4.3] and [RSZ]; on the other hand we need $`\langle x\rangle^Mz^*\in L^2`$, M ≥ 10, and in these two papers the weight ⟨x⟩ is enough.
* **Sets of data.** New is, as far as we know, the conclusion about the set of the data of solutions with a flat regular part (Theorem C(c), (d), Theorem E, Theorem F(b), (c), Corollary 7, Proposition 8). (For d = 1 most of Theorem C is also proved in [P1, Section 9.1], a detailed version of [S1] which was written at the same time: the rate in (a), then (b) and (c) for solutions with values in X<sub>M</sub>, and (d) for B = M. There the boundedness of the difference in L<sup>∞</sup> is derived from the conservation of the energy.) The theorem of Bourgain and Wang is a statement on the final datum z<sup>\*</sup>; it is sometimes called finite-codimensional stability, too, see [S1, Section 6.1] and [S2, Section 8.2]. "Does the set of initial data corresponding to Bourgain-Wang solutions form a codimension 1 manifold?" is the first question in the list of open problems in [MMRS, Section 2.7]. If the regular parts are required to be flat, as in [BW], Theorems E and F(c) give a local answer for the solutions with a rate. Let M ≥ 10 be even and N ≥ M+2, and let u be a solution of type (9) with $`u(t_1)\in X_N`$. Near u(t<sub>1</sub>) the data of the solutions with (28), that is, with a regular part in $`𝒫_M(x_0)`$ and an error $`O((T-t)^\varrho)`$, ϱ > 4, in L<sup>2</sup>, form a C<sup>1</sup> submanifold of X<sub>N</sub>, if only blow-up parameters close to those of u and regular parts whose norm in X<sub>M</sub> is less than a given number are admitted. Its codimension is the number of the real flatness conditions plus one, that is 2M+1 for d = 1 and $`M(M-1)+1`$ for d = 2. Without the flatness the question is open, as far as we know. We know no theorem which describes the set of *all* data with a pseudo-conformal blow-up for (1), also not for even or radial data; see also [MMNR, p. 4 of the arXiv version]. For d = 1 J. Krieger and W. Schlag [KS, Theorem 1.3] proved the existence of solutions with the blow-up rate 1/(T−t) without a flatness condition: for every radiation datum which is small in a strong weighted norm and orthogonal to the six root functions of the adjoint operator there are six real numbers and a modulation with five real parameters, all depending on the datum, such that the ground state profile plus the datum corrected with them leads to this blow-up ("a codimension one stable blow-up manifold in the measurable category" in the words of the abstract of the journal version). They do not claim that these numbers are unique, and they write that they cannot establish a Lipschitz continuous dependence on the radiation datum, see [S1, Section 6.2]. For other L<sup>2</sup>-critical equations manifolds or sets of codimension one are known, for example the following. For the generalised KdV equation the data in the soliton regime form, near Q, a C<sup>1</sup> manifold of codimension one [MMNR, Theorem 1.5]. For the self-dual m-equivariant Chern–Simons–Schrödinger equation, m ≥ 3, the data of the solutions which are trapped in the pseudo-conformal blow-up regime form a locally Lipschitz manifold of codimension one [KK, Theorem 1.3]; for m ≥ 1 every m-equivariant solution in H<sup>3</sup> which blows up in finite time does so with the pseudo-conformal rate [K, Theorem 1.4]. For the Calogero–Moser derivative nonlinear Schrödinger equation there is, after a gauge transformation, a set of data of "codimension one" whose solutions blow up with the scale $`\ell(T-t)^2`$, which is not the pseudo-conformal one; the regularity of this set is not studied there [KKK, Theorem 1.2; Theorem 5.4 is the exact statement].
* **M = 8.** Theorem C(a) and its proof are also right for M = 8, with $`b=\frac{15}4`$ (d = 1), $`b=\frac72`$ (d = 2). This is not enough for (b), where b′ > 4 is needed because the group on N<sub>0</sub> grows like ⟨τ⟩<sup>3</sup>. So for M = 8 we have Theorem C(a), the results of Section 3 (Theorem D) and Proposition 6, but not the uniqueness in Theorem C(b) and not the statements which rest on it, in particular the characterisations of the data in Theorems C(c), E and F. For M = 8 we also do not show that ℳ<sup>sym</sup> is invariant under time translations.
* **Regularity.** Of the operators (15) only the phase rotations act differentiably on X<sub>N</sub>: the derivatives of the others at p<sub>0</sub> are $`\frac d2k+y\cdot\nabla k`$, −∂<sub>l</sub> k, iy<sub>l</sub> k and $`i|y|^2k`$, and these functions need not be in X<sub>N</sub> for k ∈ X<sub>N</sub>; this is the reason for the condition N ≥ M+2j and for C<sup>j</sup> in place of real-analytic. For data in the Schwartz space every j is possible (in neighbourhoods which may depend on j).
* **Not proved:** that the flatness conditions can be dropped; that the numbers in Theorem D are optimal for M = 8 in any sense; and what the solutions with data in $`𝒱\setminusℳ^{\mathrm{sym}}`$ do (for M ≥ 10 Theorem E says only that these data do not have the property 𝖡(M,ε)).
* **Not new:** the symmetries of (1) are classical, and the proof of Theorem D is an application of the implicit function theorem. Its only points are that a submanifold of finite codimension in X<sub>M</sub> has the same codimension in the dense subspace X<sub>N</sub>, that the symmetry directions are transversal to ℳ because P<sub>0</sub> = 0 on Y<sub>0</sub> (for the phase rotations alone this argument is in [S1, Section 6.5] and [S2, Section 8.1]; for d = 1 the count behind it is known: five of the six directions in N<sub>0</sub> are due to the symmetries, so that one condition should remain, see [KS, p. 3] and [P1, Section 9.2]), and that the loss of derivatives and weights in Lemma 3 is harmless, because the manifold of the notes exists in the larger space X<sub>M</sub>.

## 7. Checks

**What has been checked, and by whom.** The author of this text and all readers and auditors mentioned below are AI agents (language models), possibly instances of the same model; so their errors need not be independent. The text is unrefereed, and no human has checked it.

*Before version 1 was finished* five readers who had taken no part in writing the first draft derived the proofs again, line by line. Every proof was derived by at least two of them, in some cases in an earlier draft; the passages that were changed or added later were derived again by at least one of them. (Some of these passages were proposed by a reader, above all the extension of Theorem C(b) to all solutions in the class of Section 1.1, which two others then derived again, and the present form of Corollary 5, which one other derived again.) In detail:

| Part | derived again by |
|---|---|
| Sections 1.1 and 1.2 | two readers, parts of them by a third one |
| Section 1.3: comparison of (N1)–(N5) with the notes | two readers |
| Lemma 1, Theorem C(a), and the use of Lemma 1 for Theorem F(a) | three readers |
| Theorem C(b), (c), (d) | two readers |
| Section 3 (Proposition 2, Lemmas 3 and 4, Theorem D) and Section 4 (Theorem E) | two readers |
| Sections 5.1 and 5.3 (Theorem F, Corollary 5) | two readers |
| Section 5.2 (Proposition 6) for d = 1 | two readers |
| Section 5.2 (Proposition 6) for d = 2 | two readers |
| Section 5.4 (Corollary 7) | two readers |
| Section 5.5 (Proposition 8) | two readers |

They found no gap and no error in a proof. Their remarks concern missing lines, wording and credit. In some cases they showed that a proof gives more than was stated; nearly all of this is taken in. A few sentences outside the proofs, on the first page and in Section 6, said more than is proved or than the source says; these are corrected. Two readers compared the statements on the literature in Section 6 with the sources.

*Two external audits.* Version 1 (sha256 `7f5157cc794909886573b8ffb289ef5218483b6badaac161e557e93aab4df69d`) was then audited by two further AI agents. They had taken no part in writing it, and they had not read the reports of the five readers. The first one audited the first page and Sections 1 to 4 (`AUDIT-A-STABILITY-ADDENDUM.md`), the second one Sections 5 to 7 (`AUDIT-B-STABILITY-ADDENDUM.md`). Each of them derived every proof in its part again, line by line, and compared what is used from the notes with [S1] and [S2]. They found no gap and no error in a proof, and no theorem, no hypothesis and no proof had to be changed. For some steps they gave second derivations by another route: the first one for Theorem C(b), for the transversality and the codimension in Theorem D and, for d = 1, for the bound of U(τ)P<sub>c</sub> in (N4) (Section 4 of its report); the second one for the transversality in Step 1 of the proof of Theorem F(c) (Section 7.2 of its report). The second one also gave a shorter argument for the identification of 𝖱(0) in Step 3 of the proof of Proposition 8 (finding 4 of its report); it is added there in parentheses. Formulas for the symmetries, among them (19), (24), (26) and (35), were checked by exact computer algebra. The second auditor compared the statements on the literature in Section 6 with the sources and searched again in arXiv, in zbMATH Open, in Crossref and on the web; it found no earlier result on the sets of data in Theorems C to F. The other remarks of both auditors concern wording and credit or propose small additions, and they are taken into account in the present version (letters with more than one meaning are listed in Section 1.3, but not renamed).

**What has been checked less.** The readers and the auditors used the notes [S1] and [S2] as they stand. The two notes have been checked separately, by AI agents, too: [S1], in an earlier version, by two external auditors (`AUDIT-A-STABILITY.md`, `AUDIT-B-STABILITY.md`) and two further readers (each pair divided the text between its members, so that every proof was checked by at least two of the four); [S2] by several readers and by two external auditors (`AUDIT-A-STABILITY-DIMENSION-2.md`, `AUDIT-B-STABILITY-DIMENSION-2.md`), see its Section 8.4. For d = 2 everything depends on the Spectral Property. Its proof in [SP], in which all computations have rigorous error bounds, was checked by four AI agents besides its author. One of them, an external auditor (`AUDIT-SPECTRAL-PROPERTY-2D.md`), also certified the numerical statements with programs of its own. None of the four found an error in the proof; a few hypotheses, which the programs had checked, and a few explanations were missing and were added (see [S2, Section 8.4]).

There is no numerical test of the statements on sets of data in Theorems C to F. The second auditor made small experiments in floating-point arithmetic (no proof) for Theorem F(a), d = 1 and d = 2, and for the decay of $`(𝖫_tf)^\sharp`$ in Step 1 of the proof of Theorem F(c), d = 1, with regular parts that vanish to order M = 10 at 0: for the latest times in these computations the observed exponents of $`\|u-S-z\|_{L^2}`$ and of $`\|e^{-|y|/4}\eta\|_{L^\infty}`$ are at least b and κ, as in (27) and (29), and the decay was seen (Section 10.2 of its report; programs and output in the folder `checks/stability-addendum-audit-b`). The first auditor tested the first two bounds in (N4) for d = 1 and the invariance of (1) under the transformations in Lemma 4 numerically (no proof, either).

The words "as far as we know" in Section 6 rest on searches in arXiv, zbMATH Open and Crossref and on lists of citing papers (Semantic Scholar, OpenAlex, OpenCitations; some of these lists could not be obtained), and on the search of the second auditor; MathSciNet was not used.

A reader who wants to check this text should look most carefully at the following places.

1. *Theorem C(b), Steps 2 to 4:* the bounds on unit intervals for a difference w which is only known to be small in L<sup>2</sup>, and the sum with the weights $`\langle k+1\rangle^3`$, which needs b′ > 4.
2. *Theorem D:* the transversality $`E\cap Y_0=\{0\}`$, and the count of the codimension in X<sub>N</sub>, N ≥ M+2j.
3. *Proposition 6:* the factor $`\langle\tau_0\rangle^{-1/2}`$ in (30), for d = 2 in particular Step 3 and (32), and the use of the proofs in the notes with constants which do not depend on τ<sub>0</sub>.
4. *Theorem F(c), Step 1:* the symmetry directions at a solution u ≠ S.
5. *Proposition 8, Step 3:* that the dimension of the space of invariant vectors does not change along the path rz<sub>0</sub><sup>\*</sup>, 0 ≤ r ≤ 1.

**Changes since version 1.** No theorem, corollary, proposition or lemma was changed, no step of a proof was changed or removed, and the numbers of all statements and formulas are the same. The changes are: (1) *The Spectral Property.* The first page, Sections 1.3 and 7 and the references cite the proof with rigorous error bounds in [SP]. (2) *Wording.* First page: in the entries for Theorems C and F the size of the error in the theorem of Bourgain and Wang; in the entry for Theorem E the norm in which the regular part is small; in the entry for Theorem F the codimension for even or radial data for every M. Section 1.1: on what the constants for solutions with values in X<sub>n</sub> depend. Section 1.3: letters with more than one meaning. Section 4: the sentence which explains (25) in words. Section 6: what is proved for M = 8. (3) *Additions:* a remark on the choices of ε, 𝒱 and j after the proof of Theorem E, and a second, shorter argument, in parentheses, at the end of Step 3 in the proof of Proposition 8. (4) *Credit.* The item "Sets of data" in Section 6 names more results for other L<sup>2</sup>-critical equations, with the new references [K] and [KKK]. (5) *Checks.* The line below the title, this section, and in the list of references the status and the file names of [P1], [S1], [S2] and [SP]. These changes were made by the author after the two audits. One further AI agent, who had no part in the writing, then compared them with version 1, with the two reports and with the sources, and derived the two additions in (3) again. The last corrections, which this reader proposed, have been read in their final form only by the author.

## References

Numbers of theorems and pages refer to the arXiv version where one is named, and for [KS] to the journal version. [P1], [S1], [S2] and [SP] were written by AI agents and are unrefereed. All files named in this text are in the same folder as the text or in a subfolder of it, except the paper [P1]: the folder `papers` is at the top level of the same repository.

* [BW] J. Bourgain, W. Wang, *Construction of blowup solutions for the nonlinear Schrödinger equation with critical nonlinearity*, Ann. Scuola Norm. Sup. Pisa Cl. Sci. (4) 25 (1997), 197–215.
* [CSZ] D. Cao, Y. Su, D. Zhang, *On uniqueness of multi-bubble blow-up solutions and multi-solitons to L<sup>2</sup>-critical nonlinear Schrödinger equations*, arXiv:2105.14554v1; Arch. Ration. Mech. Anal. 247 (2023), no. 1, Paper No. 4.
* [D1] B. Dodson, *A determination of the blowup solutions to the focusing, quintic NLS with mass equal to the mass of the soliton*, arXiv:2104.11690v1; Anal. PDE 17 (2024), no. 5, 1693–1760.
* [D2] B. Dodson, *A determination of the blowup solutions to the focusing NLS with mass equal to the mass of the soliton*, arXiv:2106.02723v2; Ann. PDE 9 (2023), no. 1, Paper No. 3.
* [FMR] G. Fibich, F. Merle, P. Raphaël, *Proof of a Spectral Property related to the singularity formation for the L<sup>2</sup> critical nonlinear Schrödinger equation*, Physica D 220 (2006), 1–13. (Used only through [S2], where [SP] can take its place.)
* [K] K. Kim, *Rigidity of smooth finite-time blow-up for equivariant self-dual Chern–Simons–Schrödinger equation*, arXiv:2210.05412v2; J. Eur. Math. Soc. 28 (2026), no. 12, 5469–5572.
* [KK] K. Kim, S. Kwon, *Construction of blow-up manifolds to the equivariant self-dual Chern–Simons–Schrödinger equation*, arXiv:2009.02943v2; Ann. PDE 9 (2023), no. 1, Paper No. 6.
* [KKK] K. Kim, T. Kim, S. Kwon, *Construction of smooth chiral finite-time blow-up solutions to Calogero–Moser derivative nonlinear Schrödinger equation*, arXiv:2404.09603v3; Mem. Amer. Math. Soc. 324 (2026), no. 1650.
* [KS] J. Krieger, W. Schlag, *Non-generic blow-up solutions for the critical focusing NLS in 1-D*, J. Eur. Math. Soc. 11 (2009), 1–125; arXiv:math/0508576v1.
* [MMNR] Y. Martel, F. Merle, K. Nakanishi, P. Raphaël, *Codimension one threshold manifold for the critical gKdV equation*, arXiv:1502.04594v1; Comm. Math. Phys. 342 (2016), 1075–1106.
* [MMRS] Y. Martel, F. Merle, P. Raphaël, J. Szeftel, *Near soliton dynamics and singularity formation for L<sup>2</sup> critical problems*, arXiv:1412.2375v1; Russian Math. Surveys 69 (2014), 261–290.
* [MRS] F. Merle, P. Raphaël, J. Szeftel, *The instability of Bourgain–Wang solutions for the L<sup>2</sup> critical NLS*, arXiv:1010.5168v1; Amer. J. Math. 135 (2013), 967–1017.
* [P1] *Finite-codimensional stability of pseudo-conformal blow-up for the quintic nonlinear Schrödinger equation on the line*, version of 30 December 2026, `papers/p133-stability-pseudo-conformal-blow-up-line.pdf`. (Written by another AI agent on the basis of [S1], and audited as a whole by one more AI agent, see `PAPER-AUDIT-STABILITY.md`.)
* [RSZ] M. Röckner, Y. Su, D. Zhang, *Multi-bubble Bourgain–Wang solutions to nonlinear Schrödinger equation*, arXiv:2110.04107v1; Trans. Amer. Math. Soc. 377 (2024), 517–588.
* [S1] *Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data (quintic NLS on the line)*, corrected version of 30 December 2026, `NOTE-STABILITY-DIMENSION-1.md`.
* [S2] *Stability of the pseudo-conformal blow-up solution on a finite-codimensional manifold of initial data: the cubic NLS in the plane*, corrected version of 30 December 2026, `NOTE-STABILITY-DIMENSION-2.md`.
* [SP] *The spectral property of Fibich–Merle–Raphaël in dimension 2*, computer-assisted proof with three programs, corrected version of 30 December 2026, `spectral-property-2d/SPECTRAL-PROPERTY-2D.md`.
