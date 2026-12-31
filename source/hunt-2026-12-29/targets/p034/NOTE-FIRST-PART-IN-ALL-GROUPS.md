*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). It proves that the first part of the proof in `NOTE-BOUNDED-EXPONENT.md`, on finite sets with few relations, works in all finite abelian groups with constants that do not depend on the group, and therefore in all compact abelian groups. This is statement (I) of `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`. For torsion-free groups it was known from `NOTE-SUMSETS-AND-THE-FIRST-PART.md` and `NOTE-QUESTION-Q.md`. The note does not answer the question of P034, whether every set Λ with A(Λ) = B_0(Λ) is a Sidon set, for any new group: the second part of that proof, on sets with many relations (statement (II) there), is open in all groups of unbounded exponent. The proofs use Theorem Q of `NOTE-QUESTION-Q.md`; the same AI agent found that theorem and wrote that note. Two other AI agents, who had no part in writing the present text, audited it in a hostile way: Sections 0, 2 and 3, that is, the projection inequality for finite groups (Theorem 1) with its tools (`AUDIT-FIRST-PART-IN-ALL-GROUPS-1.md`); Sections 1 and 4 to 8, that is, Theorem 2, the passage to all compact abelian groups (Theorem 3), the quotations and the literature (`AUDIT-FIRST-PART-IN-ALL-GROUPS-2.md`). Both had audited Theorem Q before (`AUDIT-QUESTION-Q-1.md`, `AUDIT-QUESTION-Q-2.md`). The verdict of the first report is VALID, that of the second report is VALID WITH MINOR FIXES. They found no gap and no wrong step. The changes after the audits concern wording, references and credits; no theorem and no step of a proof was changed. The first report contains a second proof of Lemmas 2 and 3 and of Proposition 4, with an explicit chain of sets in place of a compactness argument (its Section 5). The second report contains second proofs of Lemma 6, of (4.7) and of the last step of the proof of Theorem 3 (its Section 7), and lower bounds for the entropy in Theorem 1 (its Section 6). The author's program and its output are in `checks/first-part-in-all-groups/`. There is no independent (blind) reconstruction. The text is not refereed, and no human has checked it. sha256 of the audited version: 44bd1e4fd023928dd12cc18d5605583c747c304ced3365ae8582ff35acd11da3.*

# The first part of the method holds in all compact abelian groups, also with torsion

**In plain words.** Pigno and Saeki asked whether every set $`\Lambda`$ of characters with $`A(\Lambda)=B_0(\Lambda)`$ is a Sidon set. For groups of bounded exponent the answer is yes ([BE]). That proof has two parts. The first part treats finite sets $`A`$ of characters with few relations: for every $`\delta>0`$ it finds, if the relations are few enough (how few depends on $`\delta`$), a probability measure whose Fourier coefficients (except the one at $`0`$) are at most $`\delta`$ in modulus, and a polynomial with spectrum in $`A`$ and maximum norm at most $`1`$, such that the integral of the polynomial is not small; the lower bound for the integral does not depend on $`\delta`$. The notes [SF] and [Q] together give this for all torsion-free groups. The proof in [SF] uses that the compact group is connected, because only then a certain reproducing kernel can always be made constant on the diagonal by a weight. Here the weight is chosen differently: it maximises the mean value of the logarithm of the kernel on the diagonal. This works in every finite abelian group, with constants that do not depend on the group (Theorems 1 and 2). A simple limit argument then gives the result for every compact abelian group (Theorem 3). So the first part of the method holds in all groups. The second part, which treats the sets with many relations, is known only for groups of bounded exponent. Therefore **the question of Pigno and Saeki stays open, for $`ℤ`$ and, as far as I know, for every other group of unbounded exponent.**

The following notes of this collection are quoted: [BE] = `NOTE-BOUNDED-EXPONENT.md`, [SF] = `NOTE-SUMSETS-AND-THE-FIRST-PART.md`, [Q] = `NOTE-QUESTION-Q.md`, [W] = `NOTE-WHERE-THE-METHOD-STOPS-FOR-Z.md`, [TR] = `NOTE-TRANSFERENCE-AND-FINITE-GROUPS.md`, [FF] = `NOTE-FINITE-FORM.md`. The proofs of Theorems 1 to 3 depend on two quoted results, Theorem Q of [Q] and Proposition C (a) of [SF]; their statements are in Section 0. Everything else is proved here, except for well-known facts.

## 0. Setting

$`G`$ is a compact abelian group with normalised Haar measure $`dx`$, and $`\Gamma`$ is its discrete dual group, written additively. Characters are functions on $`G`$: $`(\chi+\chi')(x)=\chi(x)\chi'(x)`$, $`(-\chi)(x)=\overline{\chi(x)}`$, and $`0\in\Gamma`$ is the constant function $`1`$. If $`G`$ is finite, $`dx`$ is the uniform probability measure. For a measure $`\nu`$ let $`\hat\nu(\chi)=\int\overline\chi\,d\nu`$. For $`\delta>0`$ let $`P_\delta(G)`$ be the set of the regular Borel probability measures $`\nu`$ on $`G`$ with $`|\hat\nu(\chi)|\le\delta`$ for all $`\chi\ne0`$, and for a finite nonempty set $`A\subset\Gamma\setminus\{0\}`$ let

```math
N_\delta(A)=\sup\Bigl\{\Bigl|\int p\,d\nu\Bigr|:\ p=\sum_{a\in A}c_a\,a,\ \|p\|_\infty\le1,\ \nu\in P_\delta(G)\Bigr\}.
```

A finite set $`Y\subset\Gamma`$ is *quasi-independent* if $`\sum_{b\in Y}n_b\,b=0`$ with $`n_b\in\{-1,0,1\}`$ holds only if all $`n_b`$ are $`0`$. For a finite set $`T\subset\Gamma`$ let $`q(T)`$ be the largest number of elements of a quasi-independent subset of $`T`$; so $`q(T)=0`$ if and only if $`T\subset\{0\}`$. Let $`T_0=T\cup(-T)\cup\{0\}`$, let $`mT_0`$ be the set of all sums of $`m`$ elements of $`T_0`$ (repetitions are allowed), and $`0T_0=\{0\}`$.

$`D(\nu\|\mu)=\int\log\frac{d\nu}{d\mu}\,d\nu`$ is the relative entropy of two probability measures; it is nonnegative, and it is $`\infty`$ if $`\nu`$ has no density with respect to $`\mu`$. We put $`0\log0=0`$. We use the Gibbs variational inequality

```math
\int f\,d\nu\le D(\nu\|\mu)+\log\int e^f\,d\mu\qquad(f\text{ real, bounded, measurable}).\qquad(0.1)
```

Let $`A\subset\Gamma\setminus\{0\}`$ be finite and not empty, let $`(g_a)_{a\in A}`$ be independent complex Gaussian variables whose real and imaginary parts are independent and standard normal, and let $`d\ge1`$ be a number with

```math
𝔼\,\Bigl\|\sum_{a\in A}g_a\,a\Bigr\|_\infty\le(|A|\,d)^{1/2}.\qquad(0.2)
```

Put

```math
K=\frac{|A|}d,\qquad X=\frac1K\sum_{a\in A}\mathrm{Re}\,a,\qquad F(s)=\log\int e^{sX}\,dx .\qquad(0.3)
```

So $`X(0)=d`$, $`|X|\le d`$, $`X(-x)=X(x)`$, and $`X(x-x')=\frac1K\sum_a\mathrm{Re}\bigl(a(x)\overline{a(x')}\bigr)`$. As $`0\notin A`$, we have $`\int X\,dx=0`$. So the convex function $`F`$ satisfies $`F(0)=F'(0)=0`$, and it is nonnegative and nondecreasing on $`[0,\infty)`$. Roughly, $`A`$ has few relations if $`F(s)`$ is much smaller than $`d`$ for a fixed $`s`$.

*The two quoted results.*

**Theorem Q** ([Q], last statement of the theorem). *Let $`T`$ be a finite subset of an abelian group (torsion is allowed) with $`q(T)\ge1`$. Then $`|q(T)\,T_0|\le e^{97\,q(T)}`$.*

**Proposition C (a)** ([SF]). *Let $`T`$ be a finite subset of an abelian group and $`q=q(T)`$. For every integer $`m\ge0`$, $`|mT_0|\le|\lfloor m/2\rfloor T_0|\cdot|qT_0|`$. Hence $`|uqT_0|\le|qT_0|^{1+\lceil\log_2u\rceil}`$ for all integers $`u\ge1`$.*

Together they give

```math
\log|u\,q(T)\,T_0|\le97\,\bigl(1+\lceil\log_2u\rceil\bigr)\,q(T)\qquad(u\ge1\text{ an integer},\ q(T)\ge1).\qquad(0.4)
```

## 1. Results

**Theorem 1 (a projection inequality in finite groups).** *There is an absolute constant $`C_1`$ with the following property. Let $`G`$ be a finite abelian group, $`\nu`$ a probability measure on $`G`$ with $`\nu(\{x\})>0`$ for all $`x\in G`$, $`T\subset\Gamma`$ and $`c\in(0,1)`$. There is a function $`k:G\times G\to[0,\infty)`$ with*

```math
k(x,y)=k(y,x),\qquad\int k(x,y)\,d\nu(y)=1\quad(x\in G),\qquad\iint k\log k\,d\nu\,d\nu\le C_1\log\tfrac2c\;q(T),\qquad(1.1)
```

*such that for the orthogonal projection $`\Pi`$ of $`L^2(\nu)`$ onto the span of $`T\cup\{0\}`$ and for all functions $`a:G\toℂ`$ with* $`|a|\le1`$

```math
\|\Pi a\|_{L^2(\nu)}^2\le c+\iint k(x,y)\,\overline{a(x)}\,a(y)\,d\nu(x)\,d\nu(y).\qquad(1.2)
```

The function $`k`$ depends on $`\nu`$, $`T`$ and $`c`$, but not on $`a`$. The set $`T`$ may depend on $`\nu`$; this is used in Section 4.3. By (1.1), $`k\,\nu\otimes\nu`$ is a probability measure on $`G\times G`$ both of whose marginals are equal to $`\nu`$. Theorem 1 replaces Lemma 4 of [SF] together with the Følner sets which are used there. It follows from Proposition 4 in Section 2.4, which holds for arbitrary sets $`S'\subset S`$ of characters, by a suitable choice of $`S'`$ and $`S`$ (Section 3). The proof gives $`C_1=3000`$.

**Theorem 2 (first part of the method, finite groups).** *For all $`\kappa\in(0,1]`$ and $`\delta\in(0,1)`$ there is $`\beta_0\in(0,\frac12]`$, which depends only on $`\kappa`$ and $`\delta`$, such that for all finite abelian groups $`G`$ and all $`A`$ and $`d`$ as in Section 0*

```math
F(3\kappa^2)\le\beta_0\,d\quad\Longrightarrow\quad N_\delta(A)\ge\frac\kappa4 .
```

The proof gives $`\beta_0=2(\kappa^2/8)^{\exp(3+4\delta^{-4}C_1)}`$.

**Theorem 3 (first part of the method, all compact abelian groups).** *Let $`\kappa`$, $`\delta`$ and $`\beta_0`$ be as in Theorem 2. For all compact abelian groups $`G`$ and all $`A`$ and $`d`$ as in Section 0*

```math
F(3\kappa^2)\le\tfrac12\beta_0\,d\quad\Longrightarrow\quad N_\delta(A)\ge\frac\kappa4 .
```

Statement (I) of [W] (at the end of Section 2 there) says: *there are absolute constants $`c_0,C_0>0`$, and for all $`\kappa,\delta\in(0,1)`$ there are $`\beta\in(0,1)`$ and $`K_0`$ such that for every compact abelian group and every finite nonempty $`A\subset\Gamma\setminus\{0\}`$ with (0.2), $`|A|\ge K_0d`$ and $`F(C_0\kappa^2)\le\beta d`$ we have $`N_\delta(A)\ge c_0\kappa`$.* By Theorem 3 this is true, with $`C_0=3`$, $`c_0=\frac14`$ and $`\beta=\frac12\beta_0`$; the condition $`|A|\ge K_0d`$ is not needed. For connected groups this was known before, from Theorem B and Proposition C of [SF] together with Theorem Q.

## 2. The weight which maximises the mean of the logarithm of the kernel

### 2.1. Kernels

In Sections 2 and 3 $`G`$ is a finite abelian group, and $`\nu`$ is a probability measure on $`G`$ with $`\nu(x)>0`$ for all $`x\in G`$; we write $`\nu(x)`$ for $`\nu(\{x\})`$. $`L^2(\nu)`$ is the space of all functions $`f:G\toℂ`$ with $`\langle f,g\rangle=\int f\,\overline g\,d\nu`$ and the norm $`\|\cdot\|`$. Let $`W\ne\{0\}`$ be a subspace with an orthonormal basis $`f_1,\dots,f_n`$, and let

```math
𝒦_W(x,y)=\sum_{i=1}^nf_i(x)\,\overline{f_i(y)} .
```

The orthogonal projection $`P_W`$ onto $`W`$ is $`(P_Wf)(x)=\int𝒦_W(x,y)f(y)\,d\nu(y)`$. So $`𝒦_W`$ does not depend on the basis; it is the kernel of $`P_W`$. The following properties are well known and follow at once from the definition and the inequality of Cauchy and Schwarz:

```math
\begin{aligned}
|𝒦_W(x,y)|&=|𝒦_W(y,x)|,&\qquad|𝒦_W(x,y)|^2&\le𝒦_W(x,x)\,𝒦_W(y,y),\\
\int|𝒦_W(x,y)|^2\,d\nu(y)&=𝒦_W(x,x),&\qquad\int𝒦_W(x,x)\,d\nu(x)&=\dim W .
\end{aligned}\qquad(2.1)
```

Moreover $`𝒦_W(x,x)=\max\{|f(x)|^2:f\in W,\ \|f\|\le1\}`$. Since $`\nu(x)|f(x)|^2\le\|f\|^2`$, this gives

```math
𝒦_{W'}(x,x)\le𝒦_W(x,x)\ \text{ for }W'\subset W,\qquad𝒦_W(x,x)\le\frac1{\nu(x)},\qquad𝒦_W(x,x)>0\iff f(x)\ne0\text{ for some }f\in W .\qquad(2.2)
```

If $`h_1,\dots,h_n`$ is an arbitrary basis of $`W`$ and $`𝒢=(\langle h_i,h_j\rangle)_{i,j}`$ is its Gram matrix, then

```math
𝒦_W(x,y)=\sum_{i,j=1}^n(𝒢^{-1})_{ji}\,h_i(x)\,\overline{h_j(y)} .\qquad(2.3)
```

Indeed, let $`R(x,y)`$ be the right side. Then $`\int R(x,y)f(y)\,d\nu(y)=0`$ if $`f`$ is orthogonal to $`W`$, and for $`f=h_l`$ the integral is $`\sum_{i,j}𝒢_{lj}(𝒢^{-1})_{ji}h_i(x)=h_l(x)`$.

For a nonempty set $`S\subset\Gamma`$ let $`\mathrm{span}(S)\subset L^2(\nu)`$ be the space of the linear combinations of the characters in $`S`$, and for $`w:G\to(0,\infty)`$ let $`w\,\mathrm{span}(S)=\{wp:p\in\mathrm{span}(S)\}`$. The characters of a finite group are linearly independent functions, and $`\nu(x)>0`$ for all $`x`$. So $`\dim(w\,\mathrm{span}(S))=|S|`$. Put

```math
J(W)=\int\log𝒦_W(x,x)\,d\nu(x)\in[-\infty,\infty),\qquad\Theta(S)=\sup_{w:G\to(0,\infty)}J(w\,\mathrm{span}(S)).\qquad(2.4)
```

**Lemma 1.** *If $`\emptyset\ne S'\subset S\subset\Gamma`$, then $`0\le\Theta(S')\le\Theta(S)\le\log|S|`$.*

*Proof.* Let $`\chi\in S'`$. The function $`\chi\in\mathrm{span}(S')`$ has the norm $`1`$, so $`𝒦_{\mathrm{span}(S')}(x,x)\ge|\chi(x)|^2=1`$ for all $`x`$. Hence $`\Theta(S')\ge J(\mathrm{span}(S'))\ge0`$. By (2.2) $`J(w\,\mathrm{span}(S'))\le J(w\,\mathrm{span}(S))`$ for every $`w`$; this is the second inequality. If $`W=w\,\mathrm{span}(S)`$, then $`J(W)\le\log\int𝒦_W(x,x)\,d\nu(x)=\log|S|`$ by Jensen's inequality and (2.1). $`\square`$

### 2.2. A maximiser in the closure

The supremum in (2.4) need not be attained (see the remark in Section 2.3). Therefore we pass to a limit.

**Lemma 2.** *Let $`\emptyset\ne S'\subset S\subset\Gamma`$. There are subspaces $`W'\subset W`$ of $`L^2(\nu)`$ with $`\dim W'=|S'|`$ and $`\dim W=|S|`$ which have the following properties. Put $`\rho(x)=𝒦_{W'}(x,x)`$.*

*(a) $`\rho(x)>0`$ for all $`x\in G`$, and $`J(W')=\int\log\rho\,d\nu=\Theta(S')`$.*

*(b) $`J(W)\le\Theta(S)`$.*

*(c) If $`\chi\in\Gamma`$ and $`S'+\chi\subset S`$, then $`\chi f\in W`$ for all $`f\in W'`$.*

*(d) For every function $`\varphi:G\toℝ`$ the space $`e^\varphi W'=\{e^\varphi f:f\in W'\}`$ satisfies $`J(e^\varphi W')\le\Theta(S')`$.*

*Proof.* Choose functions $`w_n:G\to(0,\infty)`$ with $`J(w_n\,\mathrm{span}(S'))\to\Theta(S')`$. Let $`W_n'=w_n\,\mathrm{span}(S')`$ and $`W_n=w_n\,\mathrm{span}(S)`$, and let $`P_n'`$ and $`P_n`$ be the orthogonal projections onto these spaces. The orthogonal projections of a finite-dimensional Hilbert space form a compact set. So, after passing to a subsequence, $`P_n'\to P'`$ and $`P_n\to P`$ with orthogonal projections $`P'`$ and $`P`$. Let $`W'`$ and $`W`$ be their ranges. The dimension of the range of a projection is its trace, so $`\dim W'=|S'|`$ and $`\dim W=|S|`$. From $`P_nP_n'=P_n'`$ we get $`PP'=P'`$, that is, $`W'\subset W`$. As $`G`$ is finite and $`\nu(x)>0`$ for all $`x`$, convergence of operators is the same as convergence of their kernels at all points of $`G\times G`$. In particular $`𝒦_{W_n'}(x,x)\to\rho(x)`$ and $`𝒦_{W_n}(x,x)\to𝒦_W(x,x)`$ for all $`x`$.

(a) Suppose that $`\rho(x_0)=0`$ for some $`x_0`$. By (2.2)

```math
J(W_n')\le\nu(x_0)\log𝒦_{W_n'}(x_0,x_0)+\sum_{x\ne x_0}\nu(x)\log\frac1{\nu(x)}\longrightarrow-\infty .
```

But $`J(W_n')\to\Theta(S')\ge0`$ by Lemma 1, a contradiction. So $`\rho>0`$ on $`G`$. Then $`\log𝒦_{W_n'}(x,x)\to\log\rho(x)`$ at each of the finitely many points $`x`$, and $`J(W')=\lim J(W_n')=\Theta(S')`$.

(b) By (2.2) $`𝒦_W(x,x)\ge\rho(x)>0`$. So in the same way $`J(W)=\lim J(W_n)\le\Theta(S)`$.

(c) We have $`\chi W_n'=w_n\,\mathrm{span}(S'+\chi)\subset W_n`$. If $`M_\chi`$ is the operator of multiplication by $`\chi`$, this means $`P_nM_\chi P_n'=M_\chi P_n'`$. In the limit $`PM_\chi P'=M_\chi P'`$, and this is the assertion.

(d) Let $`f_1,\dots,f_m`$ be an orthonormal basis of $`W'`$, $`m=|S'|`$. The functions $`f_i^{(n)}=P_n'f_i\in W_n'`$ converge to $`P'f_i=f_i`$. So for large $`n`$ they are linearly independent, and since $`\dim W_n'=m`$, they form a basis of $`W_n'`$. Hence the functions $`e^\varphi f_i^{(n)}`$, $`i\le m`$, form a basis of $`e^\varphi W_n'`$; they converge to the functions $`e^\varphi f_i`$, which form a basis of $`e^\varphi W'`$. The Gram matrices of these bases converge to the Gram matrix of $`(e^\varphi f_i)`$, which is invertible. By (2.3) the kernel of $`e^\varphi W_n'`$ converges to the kernel of $`e^\varphi W'`$ at all points. By (a) and (2.2) for every $`x`$ there is a function in $`W'`$, and so also in $`e^\varphi W'`$, which does not vanish at $`x`$. So the kernel of $`e^\varphi W'`$ is positive on the diagonal, and $`J(e^\varphi W')=\lim J(e^\varphi W_n')`$. Finally $`e^\varphi W_n'=(e^\varphi w_n)\,\mathrm{span}(S')`$, and $`e^\varphi w_n`$ is one of the functions admitted in (2.4). So $`J(e^\varphi W_n')\le\Theta(S')`$ for all $`n`$. $`\square`$

### 2.3. The Euler equation

**Lemma 3.** *Let $`W'`$ and $`\rho`$ be as in Lemma 2 and $`𝒦'=𝒦_{W'}`$. Then*

```math
\int\frac{|𝒦'(x,y)|^2}{\rho(x)}\,d\nu(x)=1\qquad\text{for all }y\in G,\qquad(2.5)
```

```math
𝒦'(x,y)=0\qquad\text{for all }x,y\in G\text{ with }\rho(x)\ne\rho(y).\qquad(2.6)
```

*Proof.* Let $`\varphi:G\toℝ`$ be a function, and for $`t\inℝ`$ let $`\rho_t(x)`$ be the value at $`(x,x)`$ of the kernel of $`e^{t\varphi}W'`$. Let $`f_1,\dots,f_m`$ be an orthonormal basis of $`W'`$. The functions $`e^{t\varphi}f_i`$ form a basis of $`e^{t\varphi}W'`$ with the Gram matrix $`𝒢_t=(\int e^{2t\varphi}f_i\overline{f_j}\,d\nu)_{i,j}`$. As $`𝒢_0`$ is the unit matrix, the derivative of $`𝒢_t^{-1}`$ at $`t=0`$ is $`-2\,(\int\varphi f_i\overline{f_j}\,d\nu)_{i,j}`$. By (2.3) $`\rho_t(x)=e^{2t\varphi(x)}\sum_{i,j}(𝒢_t^{-1})_{ji}f_i(x)\overline{f_j(x)}`$. Therefore

```math
\frac{d\rho_t(x)}{dt}\Big|_{t=0}=2\varphi(x)\rho(x)-2\int\varphi(y)\sum_{i,j}f_j(y)\overline{f_i(y)}\,f_i(x)\overline{f_j(x)}\,d\nu(y)=2\varphi(x)\rho(x)-2\int\varphi(y)\,|𝒦'(x,y)|^2\,d\nu(y).
```

As $`\rho_0=\rho>0`$, the function $`t\mapsto J(e^{t\varphi}W')=\int\log\rho_t\,d\nu`$ is differentiable at $`t=0`$ with the derivative

```math
2\int\varphi\,d\nu-2\iint\varphi(y)\,\frac{|𝒦'(x,y)|^2}{\rho(x)}\,d\nu(y)\,d\nu(x)=2\int\varphi(y)\Bigl(1-\int\frac{|𝒦'(x,y)|^2}{\rho(x)}\,d\nu(x)\Bigr)d\nu(y).
```

By Lemma 2 (a) and (d) this function has its maximum at $`t=0`$. So the derivative is $`0`$ for every $`\varphi`$. Since $`\nu(y)>0`$ for all $`y`$, this gives (2.5).

For (2.6) let $`v=1/\rho`$. As $`|𝒦'(x,y)|=|𝒦'(y,x)|`$,

```math
\iint|𝒦'(x,y)|^2\bigl(v(x)-v(y)\bigr)^2\,d\nu(x)\,d\nu(y)=2\iint|𝒦'(x,y)|^2v(x)^2\,d\nu(x)\,d\nu(y)-2\iint|𝒦'(x,y)|^2v(x)v(y)\,d\nu(x)\,d\nu(y).
```

By (2.1) $`\int|𝒦'(x,y)|^2d\nu(y)=\rho(x)`$, so the first term on the right is $`2\int v\,d\nu`$. By (2.5) $`\int|𝒦'(x,y)|^2v(x)\,d\nu(x)=1`$ for all $`y`$, so the second term is $`2\int v\,d\nu`$, too. Hence the left side is $`0`$. Since $`\nu(x)\nu(y)>0`$, $`𝒦'(x,y)\ne0`$ implies $`v(x)=v(y)`$. $`\square`$

*In other words:* the numbers $`p(x,y)=|𝒦'(x,y)|^2\nu(y)/\rho(x)`$ are the transition probabilities of a Markov chain on $`G`$ which is reversible with respect to $`\rho\,\nu`$. (2.5) says that $`1/\rho`$ is harmonic for this chain, $`\sum_yp(x,y)/\rho(y)=1/\rho(x)`$. A harmonic function of a finite reversible chain is constant on the classes of the chain.

*Remark (why a limit is necessary).* Let $`G=ℤ/3`$, $`S=\{0,\chi\}`$ with $`\chi\ne0`$, and $`\nu(x_0)>\frac12`$ for some $`x_0`$. Suppose that the supremum $`\Theta(S)`$ is attained for $`W=w\,\mathrm{span}(S)`$. Then the proof of Lemma 3 applies to $`W`$ and $`\rho(x)=𝒦_W(x,x)`$. If $`\rho`$ were constant, its value would be $`2`$ by (2.1), but $`\rho(x_0)\le1/\nu(x_0)<2`$. So $`G`$ is the union of at least two sets $`\{\rho=\mathrm{const}\}`$, and one of them consists of a single point $`x_1`$. By (2.6) $`P_W`$ maps the function $`1_{\{x_1\}}`$ to the function $`\rho(x_1)\nu(x_1)1_{\{x_1\}}\ne0`$. But a function $`w\cdot(\alpha+\beta\chi)\ne0`$ has at most one zero, a contradiction. For connected groups the situation is different: if $`\nu`$ has a density with respect to the Haar measure, then for every finite $`S`$ there is a weight $`w`$ for which the kernel is equal to $`|S|`$ on the diagonal ([SF], proof of Lemma 4).

### 2.4. The projection inequality for two sets $`S'\subset S`$

**Proposition 4.** *Let $`\emptyset\ne S'\subset S\subset\Gamma`$ and $`\gamma=\Theta(S)-\Theta(S')`$. There is a function $`k:G\times G\to[0,\infty)`$ with*

```math
k(x,y)=k(y,x),\qquad\int k(x,y)\,d\nu(y)=1\quad(x\in G),\qquad\iint k\log k\,d\nu\,d\nu\le\Theta(S')\le\log|S'|,\qquad(2.7)
```

*such that for every nonempty $`T\subset\Gamma`$ with $`S'+T\subset S`$, for the orthogonal projection $`\Pi_T`$ of $`L^2(\nu)`$ onto $`\mathrm{span}(T)`$, and for all $`a:G\toℂ`$ with* $`|a|\le1`$

```math
\|\Pi_Ta\|^2\le\iint k(x,y)\,\overline{a(x)}\,a(y)\,d\nu(x)\,d\nu(y)+3\gamma .\qquad(2.8)
```

*Proof.* Let $`W'\subset W`$, $`\rho`$ and $`𝒦'`$ be as in Lemmas 2 and 3, let $`P'`$ and $`P`$ be the orthogonal projections onto $`W'`$ and $`W`$, and

```math
k(x,y)=\frac{|𝒦'(x,y)|^2}{\rho(x)} .
```

*(i) The properties (2.7).* By (2.6) we also have $`k(x,y)=|𝒦'(x,y)|^2/\rho(y)`$; so $`k`$ is symmetric. By (2.1) $`\int k(x,y)\,d\nu(y)=\rho(x)/\rho(x)=1`$. By (2.1) $`|𝒦'(x,y)|^2\le\rho(x)\rho(y)`$, so $`k(x,y)\le\rho(y)`$ and

```math
\iint k\log k\,d\nu\,d\nu\le\iint k(x,y)\log\rho(y)\,d\nu(x)\,d\nu(y)=\int\log\rho\,d\nu=\Theta(S')\le\log|S'| ,
```

where Lemma 2 (a) and Lemma 1 were used.

*(ii) Operators.* We denote the operator of multiplication by a function on $`G`$ by the same letter as the function. Let $`\eta=\rho^{-1/2}`$. For operators $`B_1,B_2`$ on $`L^2(\nu)`$ let $`\langle B_1,B_2\rangle_{HS}=\mathrm{tr}(B_1B_2^*)`$, and let $`\|\cdot\|_{HS}`$ be the Hilbert–Schmidt norm; if $`B`$ has the kernel $`ℬ(x,y)`$, that is, $`(Bf)(x)=\intℬ(x,y)f(y)\,d\nu(y)`$, then $`\|B\|_{HS}^2=\iint|ℬ|^2\,d\nu\,d\nu`$. The operators $`\eta P'`$ and $`P'\eta`$ have the kernels $`\rho(x)^{-1/2}𝒦'(x,y)`$ and $`𝒦'(x,y)\rho(y)^{-1/2}`$. By (2.6) these are equal; so $`\eta P'=P'\eta`$. For every function $`b`$ the operator $`b\eta P'`$ has the kernel $`b(x)\rho(x)^{-1/2}𝒦'(x,y)`$, and by (2.1)

```math
\|b\,\eta P'\|_{HS}^2=\int|b|^2\,d\nu,\qquad\text{hence}\qquad\langle b_1\eta P',\,b_2\eta P'\rangle_{HS}=\int b_1\,\overline{b_2}\,d\nu .\qquad(2.9)
```

Let $`h=\Pi_Ta\in\mathrm{span}(T)`$. By Lemma 2 (c) $`hf\in W`$ for all $`f\in W'`$, that is, $`hP'=PhP'`$. Therefore

```math
h\,\eta P'=hP'\eta=PhP'\eta=P\,h\,\eta P' .
```

Since $`\|h\|^2=\langle a,h\rangle`$, we get from (2.9)

```math
\|h\|^2=\langle a\,\eta P',\,h\,\eta P'\rangle_{HS}=\langle a\,\eta P',\,P\,h\,\eta P'\rangle_{HS}=\langle P\,a\,\eta P',\,h\,\eta P'\rangle_{HS}\le\|P\,a\,\eta P'\|_{HS}\,\|h\,\eta P'\|_{HS}=\|P\,a\,\eta P'\|_{HS}\,\|h\| .
```

So $`\|h\|^2\le\|P\,a\,\eta P'\|_{HS}^2`$. Let $`R=P-P'`$; this is the orthogonal projection onto the orthogonal complement of $`W'`$ in $`W`$. As the ranges of $`P'`$ and $`R`$ are orthogonal to each other,

```math
\|h\|^2\le\|P'a\,\eta P'\|_{HS}^2+\|R\,a\,\eta P'\|_{HS}^2 .\qquad(2.10)
```

*(iii) The first term in (2.10).* As $`\eta`$ commutes with $`P'`$ and with $`\overline a`$, we have $`(P'a\,\eta P')(P'a\,\eta P')^*=P'a\,\eta P'\eta\,\overline a\,P'=P'\,a\,P'\,\overline a\,\eta^2\,P'`$. The trace of this operator is equal to the trace of $`a\,P'\,(\overline a\,\eta^2)\,P'`$, and so

```math
\|P'a\,\eta P'\|_{HS}^2=\iint a(x)\,𝒦'(x,y)\,\frac{\overline{a(y)}}{\rho(y)}\,𝒦'(y,x)\,d\nu(x)\,d\nu(y)=\iint k(x,y)\,a(x)\,\overline{a(y)}\,d\nu(x)\,d\nu(y),
```

because $`𝒦'(x,y)𝒦'(y,x)=|𝒦'(x,y)|^2`$. By the symmetry of $`k`$ this is the double integral in (2.8).

*(iv) The second term in (2.10).* The kernel $`𝒦_R`$ of $`R`$ satisfies $`𝒦_R(x,x)=𝒦_W(x,x)-\rho(x)=\rho(x)\,r(x)`$ with a function $`r\ge0`$. Let $`E=\{x\in G:r(x)\le1\}`$, and let $`E^c`$ be its complement. If $`R=0`$, there is nothing to prove. Otherwise, since $`|a|\le1`$, $`\|P'\|\le1`$ and $`\|R\|\le1`$, and by (2.1) and (2.9),

```math
\|R\,1_E\,a\,\eta P'\|_{HS}^2\le\|R\,1_E\,a\,\eta\|_{HS}^2=\int_E\Bigl(\int|𝒦_R(x,y)|^2\,d\nu(x)\Bigr)\frac{|a(y)|^2}{\rho(y)}\,d\nu(y)\le\int_E\frac{𝒦_R(y,y)}{\rho(y)}\,d\nu(y)=\int_Er\,d\nu ,
```

```math
\|R\,1_{E^c}\,a\,\eta P'\|_{HS}^2\le\|1_{E^c}\,a\,\eta P'\|_{HS}^2=\int_{E^c}|a|^2\,d\nu\le\nu(E^c).
```

Hence, by $`(s+t)^2\le2s^2+2t^2`$,

```math
\|R\,a\,\eta P'\|_{HS}^2\le2\int_Er\,d\nu+2\,\nu(E^c)=2\int\min(r,1)\,d\nu\le\frac2{\log2}\int\log(1+r)\,d\nu ,
```

because $`\log(1+s)\ge s\log2`$ for $`0\le s\le1`$ (concavity) and $`\log(1+s)\ge\log2`$ for $`s\ge1`$. Finally, by Lemma 2 (a) and (b),

```math
\int\log(1+r)\,d\nu=\int\log𝒦_W(x,x)\,d\nu(x)-\int\log\rho\,d\nu=J(W)-J(W')\le\Theta(S)-\Theta(S')=\gamma .
```

As $`\frac2{\log2}<3`$, (2.10), (iii) and (iv) give (2.8). $`\square`$

*Remark (the case of a subgroup).* Let $`S'=S=V`$ be a subgroup of $`\Gamma`$, and let $`[x]`$ be the coset of $`x`$ with respect to $`V^\perp=\{z\in G:\chi(z)=1\text{ for all }\chi\in V\}`$. Then $`\mathrm{span}(V)`$ is the space of the functions which are constant on these cosets, the weight $`w=1`$ is a maximiser, $`\rho(x)=1/\nu([x])`$, and $`k(x,y)=1/\nu([x])`$ for $`y\in[x]`$ and $`k(x,y)=0`$ otherwise. So $`k\,\nu\otimes\nu`$ is the measure $`\nu_2`$ which is used in [BE], Section 2.3. For $`T=V`$ we have $`\gamma=0`$, and equality holds in (2.8). (That $`w=1`$ is a maximiser follows from Jensen's inequality on each coset.)

## 3. The choice of the sets, and the proof of Theorem 1

Let $`T\subset\Gamma`$, $`c\in(0,1)`$ and $`q=q(T)`$. If $`q=0`$, then $`T\subset\{0\}`$, $`\Pi a=\int a\,d\nu`$, and $`k=1`$ has all the properties, because $`\|\Pi a\|^2=|\int a\,d\nu|^2=\iint\overline{a(x)}\,a(y)\,d\nu\,d\nu`$.

Let $`q\ge1`$. Put

```math
L=\log\tfrac2c\ge\log2,\qquad u=\Bigl\lceil10^4\,\frac Lc\Bigr\rceil .
```

*The number of elements.* As $`10^4L/c\ge1`$, we have $`u\le2\cdot10^4L/c`$. Moreover $`\log_2(2\cdot10^4)\le14.3`$, $`\log_2L\le L/\log2`$ and $`\log_2\frac1c=\frac L{\log2}-1`$. So

```math
1+\lceil\log_2u\rceil\le2+\log_2u\le2+14.3+\frac L{\log2}+\frac L{\log2}-1\le15.3+2.9\,L\le26\,L ,
```

where $`1\le L/\log2`$ was used in the last step. By (0.4)

```math
\log|uq\,T_0|\le97\cdot26\,L\,q=2522\,L\,q .\qquad(3.1)
```

*The two sets.* Since $`0\in T_0`$, the sets $`jT_0`$ increase with $`j`$: $`\{0\}=0T_0\subset T_0\subset2T_0\subset\cdots`$. By Lemma 1 the $`uq`$ numbers $`\Theta((j+1)T_0)-\Theta(jT_0)`$, $`0\le j<uq`$, are nonnegative, and their sum is $`\Theta(uq\,T_0)-\Theta(\{0\})\le\log|uq\,T_0|`$. So there is $`j\in\{0,\dots,uq-1\}`$ with

```math
\gamma=\Theta((j+1)T_0)-\Theta(jT_0)\le\frac{2522\,L\,q}{u\,q}\le\frac{2522\,L\,c}{10^4\,L}<\frac c3 .
```

Let $`S'=jT_0`$ and $`S=(j+1)T_0=S'+T_0`$ for this $`j`$. Then $`S'\subset S`$ because of $`0\in T_0`$, and $`S'+(T\cup\{0\})\subset S`$ because of $`T\cup\{0\}\subset T_0`$. We apply Proposition 4 to $`S'`$ and $`S`$. The function $`k`$ satisfies the first two conditions in (1.1), and by (3.1)

```math
\iint k\log k\,d\nu\,d\nu\le\log|jT_0|\le\log|uq\,T_0|\le2522\,L\,q ;
```

so (1.1) holds with $`C_1=3000`$. By (2.8) for the set $`T\cup\{0\}`$ in place of $`T`$, and by $`3\gamma\le c`$, we get (1.2). This proves Theorem 1. $`\square`$

*Remark.* [SF] uses sets $`S'\subset S`$ with $`S'+T\subset S`$ and $`|S'|\ge(1-c)|S|`$. This is a condition on the number of elements. Here only the difference $`\Theta(S)-\Theta(S')`$ has to be small. For Theorem 1 it does not matter whether $`|S|`$ and $`|S'|`$ are close to each other.

## 4. Proof of Theorem 2

This section is Section 4.3 of [SF] and Section 2 of [BE], written out completely for the present case. What changes in comparison with [SF] is listed at the end of the section.

$`G`$ is a finite abelian group; $`\kappa\in(0,1]`$ and $`\delta\in(0,1)`$ are fixed; $`A,d,K,X,F`$ are as in Section 0.

### 4.1. The functional $`V`$

For $`M=(M_a)_{a\in A}\inℂ^A`$ let $`|M|_1=\sum_a|M_a|`$ and

```math
p_M=\sum_{a\in A}M_a\,a,\qquad H_M=\mathrm{Re}\,p_M,\qquad Z_M=\int e^{H_M}\,dx,\qquad d\nu_M=Z_M^{-1}e^{H_M}\,dx,
```

```math
V(M)=\max_{\nu\in P_\delta(G)}\Bigl(\int H_M\,d\nu-D(\nu\|dx)\Bigr).
```

The set $`P_\delta(G)`$ is compact and convex and contains $`dx`$, and $`D(\cdot\|dx)`$ is continuous and strictly convex on the probability measures on the finite set $`G`$. So the maximum is attained at exactly one measure, which we call $`\nu^M`$. *It has full support:* suppose that $`\nu^M(x_0)=0`$ for some $`x_0`$. The measures $`\nu_\varepsilon=(1-\varepsilon)\nu^M+\varepsilon\,dx`$ are in $`P_\delta(G)`$, and $`\nu_\varepsilon(x_0)=\varepsilon/|G|`$. So the summand $`-\nu_\varepsilon(x_0)\log(|G|\,\nu_\varepsilon(x_0))`$ of $`-D(\nu_\varepsilon\|dx)`$ is $`\frac\varepsilon{|G|}\log\frac1\varepsilon`$. The same holds for the other points at which $`\nu^M`$ vanishes, and all other terms change at most by a constant times $`\varepsilon`$. So the value would be larger than at $`\varepsilon=0`$, a contradiction.

(a) *$`V(M)\ge0=V(0)`$, and $`V(M')\ge V(M)+\int(H_{M'}-H_M)\,d\nu^M`$. Hence $`|V(M)-V(M')|\le|M-M'|_1`$.* The first statement follows from $`dx\in P_\delta(G)`$ and $`\int H_M\,dx=0`$, the second because $`\nu^M`$ is admitted in the definition of $`V(M')`$.

(b) For every probability measure $`\nu`$ on $`G`$ we have $`\int H_M\,d\nu-D(\nu\|dx)=\log Z_M-D(\nu\|\nu_M)`$. So

```math
D_M:=D(\nu^M\|\nu_M)=\log Z_M-V(M).\qquad(4.1)
```

$`D_M`$ is a continuous function of $`M`$, and $`0\le D_M\le\log Z_M\le|M|_1`$.

(c) $`V(M)\le\int H_M\,d\nu^M=\mathrm{Re}\int p_M\,d\nu^M\le N_\delta(A)\,\|p_M\|_\infty`$.

Let $`\mathrm{Act}(M)=\{\chi\in\Gamma\setminus\{0\}:|\widehat{\nu^M}(\chi)|=\delta\}`$ be the set of the *active* characters and $`T_M=\mathrm{Act}(M)\cup\{0\}`$. Let $`\Pi_M`$ be the orthogonal projection of $`L^2(\nu^M)`$ onto $`\mathrm{span}(T_M)`$, and

```math
\omega(M)=\frac1{|A|}\sum_{a\in A}\|\Pi_Ma\|^2_{L^2(\nu^M)}\in[0,1].
```

Since $`T_M=-T_M`$, $`\Pi_M`$ commutes with complex conjugation; so it maps real functions to real functions.

**Lemma 5** (compare [BE], Lemma 2.1). *For every $`M`$ there are $`r_M>0`$ and $`C_M`$ such that for all $`\xi\inℂ^A`$ with* $`|\xi|_1\le r_M`$

```math
V(M+\xi)\ge V(M)+\int H_\xi\,d\nu^M+\tfrac12\bigl\|H_\xi-\Pi_MH_\xi\bigr\|^2_{L^2(\nu^M)}-C_M|\xi|_1^3 .
```

*Proof.* Let $`\nu=\nu^M`$, let $`g>0`$ be its density with respect to $`dx`$, and $`f=H_\xi-\Pi_MH_\xi`$. This is a real function which depends linearly on $`\xi`$ (over $`ℝ`$); so $`|f|\le c_M|\xi|_1`$ with some number $`c_M`$. As $`f`$ is orthogonal to $`\mathrm{span}(T_M)`$, we have $`\int f\,d\nu=0`$ and $`\int f\,\overline\chi\,d\nu=0`$ for $`\chi\in\mathrm{Act}(M)`$. Let $`\nu_\xi=(1+f)\nu`$. If $`|\xi|_1`$ is small, this is a probability measure with $`\hat\nu_\xi(\chi)=\hat\nu(\chi)`$ for $`\chi\in\mathrm{Act}(M)`$, and at the finitely many other $`\chi\ne0`$ we still have $`|\hat\nu_\xi(\chi)|<\delta`$. So $`\nu_\xi\in P_\delta(G)`$ and $`|f|\le\frac12`$ for $`|\xi|_1\le r_M`$, with a suitable $`r_M>0`$. The density of $`\nu_\xi`$ is $`(1+f)g`$. Hence

```math
\int H_M\,d\nu_\xi-D(\nu_\xi\|dx)=V(M)+\ell(\xi)-\int(1+f)\log(1+f)\,d\nu,\qquad\ell(\xi)=\int f\,(H_M-\log g)\,d\nu .
```

For $`|f|\le\frac12`$ we have $`(1+f)\log(1+f)\le f+\frac12f^2+|f|^3`$. So the last integral is at most $`\frac12\|f\|^2+c_M^3|\xi|_1^3`$. The left side is at most $`V(M)`$, by the definition of $`V(M)`$. So $`\ell(\xi)\le\frac12\|f\|^2+c_M^3|\xi|_1^3=O(|\xi|_1^2)`$ for all small $`\xi`$. As $`\ell`$ is linear over $`ℝ`$, this implies $`\ell=0`$. Therefore

```math
V(M+\xi)\ge\int(H_M+H_\xi)\,d\nu_\xi-D(\nu_\xi\|dx)\ge V(M)-\tfrac12\|f\|^2-c_M^3|\xi|_1^3+\int H_\xi\,d\nu+\int H_\xi f\,d\nu ,
```

and $`\int H_\xi f\,d\nu=\|f\|^2`$, because $`f`$ is orthogonal to $`\Pi_MH_\xi`$. $`\square`$

### 4.2. A random polynomial and the deficit

Let $`(B_a(t))_{t\ge0}`$, $`a\in A`$, be independent complex Brownian motions whose real and imaginary parts are independent standard Brownian motions, and

```math
M(t)=\kappa K^{-1/2}\,(B_a(t))_{a\in A}\qquad(0\le t\le1).
```

For fixed $`t`$ the values $`H_{M(t)}(x)`$, $`x\in G`$, are jointly Gaussian with mean $`0`$ and

```math
𝔼\,H_{M(t)}(x)\,H_{M(t)}(x')=\frac{\kappa^2t}K\sum_{a\in A}\mathrm{Re}\bigl(a(x)\overline{a(x')}\bigr)=\kappa^2t\,X(x-x'),\qquad𝔼\,H_{M(t)}(x)^2=\kappa^2t\,d,\qquad(4.2)
```

because $`𝔼\,\mathrm{Re}(\zeta z)\,\mathrm{Re}(\zeta z')=\sigma^2\,\mathrm{Re}(z\overline{z'})`$ if the real and the imaginary part of $`\zeta`$ are independent with mean $`0`$ and variance $`\sigma^2`$. Put

```math
y(t)=\frac{\kappa^2t}2-\frac1d\,𝔼\,V(M(t))\qquad(0\le t\le1).
```

By (a) $`0\le V(M)\le|M|_1`$ and $`|𝔼\,V(M(t'))-𝔼\,V(M(t))|\le𝔼\,|M(t')-M(t)|_1`$. So $`y`$ is finite and continuous, $`y(0)=0`$ and $`y(t)\le\frac12\kappa^2t`$. By (4.2) $`𝔼\,Z_{M(t)}=e^{\kappa^2td/2}`$, so $`𝔼\log Z_{M(t)}\le\frac12\kappa^2td`$ by Jensen's inequality. With (4.1) and $`V=\log Z-D\le\log Z`$ we get

```math
0\le𝔼\,D_{M(t)}\le y(t)\,d,\qquad𝔼\log Z_{M(t)}\ge𝔼\,V(M(t))=\tfrac12\kappa^2td-y(t)\,d .\qquad(4.3)
```

For $`0\le t<1`$ let $`D^+y(t)=\limsup_{h\downarrow0}(y(t+h)-y(t))/h`$.

**Lemma 6** (compare [BE], Lemma 2.2). *Let $`0\le t<1`$, and let $`\Phi:ℂ^A\to[0,\infty)`$ be a continuous function with $`\omega(M)\le\Phi(M)`$ for all $`M`$ and $`𝔼\,\Phi(M(t))<\infty`$. Then $`D^+y(t)\le\frac{\kappa^2}2\,𝔼\,\Phi(M(t))`$.*

*Proof.* Let $`0<h\le1-t`$ and $`\xi=M(t+h)-M(t)`$. Then $`\xi`$ is independent of $`M(t)`$, and the real and imaginary parts of its components are independent Gaussian variables with mean $`0`$ and variance $`\kappa^2h/K`$. For fixed $`M`$ let

```math
q_h(M)=\frac1h\,𝔼_\xi\bigl[V(M+\xi)-V(M)\bigr]=\frac1h\,𝔼_\xi\Bigl[V(M+\xi)-V(M)-\int H_\xi\,d\nu^M\Bigr].
```

By (a) the last bracket is nonnegative. So $`q_h(M)\ge0`$, and by Lemma 5

```math
q_h(M)\ge\frac1h\,𝔼_\xi\Bigl[1_{\{|\xi|_1\le r_M\}}\bigl(\tfrac12\|H_\xi-\Pi_MH_\xi\|^2-C_M|\xi|_1^3\bigr)\Bigr],
```

where the norm is that of $`L^2(\nu^M)`$. We have $`H_\xi=\sum_a(\mathrm{Re}\,\xi_a\,\mathrm{Re}\,a-\mathrm{Im}\,\xi_a\,\mathrm{Im}\,a)`$. As $`\Pi_M`$ commutes with complex conjugation, $`\|a-\Pi_Ma\|^2=\|\mathrm{Re}\,a-\Pi_M\mathrm{Re}\,a\|^2+\|\mathrm{Im}\,a-\Pi_M\mathrm{Im}\,a\|^2`$. So

```math
𝔼_\xi\|H_\xi-\Pi_MH_\xi\|^2=\frac{\kappa^2h}K\sum_{a\in A}\|a-\Pi_Ma\|^2=\frac{\kappa^2h}K\sum_{a\in A}\bigl(1-\|\Pi_Ma\|^2\bigr)=\kappa^2hd\,\bigl(1-\omega(M)\bigr).
```

For fixed $`M`$ and $`h\to0`$ the contribution of $`\{|\xi|_1>r_M\}`$ to this expectation is at most $`r_M^{-2}\,𝔼|\xi|_1^4=O(h^2)`$, and $`𝔼|\xi|_1^3=O(h^{3/2})`$. Hence for every $`M`$

```math
\liminf_{h\downarrow0}q_h(M)\ge\tfrac12\kappa^2d\,(1-\omega(M))\ge\tfrac12\kappa^2d\,(1-\Phi(M)).
```

The functions $`q_h`$ are continuous and nonnegative. So Fatou's lemma, applied along an arbitrary sequence $`h_j\downarrow0`$, gives

```math
\liminf_{h\downarrow0}\frac{𝔼\,V(M(t+h))-𝔼\,V(M(t))}h=\liminf_{h\downarrow0}𝔼\,q_h(M(t))\ge\tfrac12\kappa^2d\,\bigl(1-𝔼\,\Phi(M(t))\bigr).
```

By the definition of $`y`$ this is the assertion. $`\square`$

### 4.3. A bound for $`\omega(M)`$

**Lemma 7.** *For all $`M\inℂ^A`$ and all* $`c\in(0,1)`$

```math
\omega(M)\le c+\frac1{2\kappa^2d}\Bigl(C_1\log\tfrac2c\;q(\mathrm{Act}(M))+2D_M+\log\iint e^{2\kappa^2X(x-x')}\,d\nu_M(x)\,d\nu_M(x')\Bigr).\qquad(4.4)
```

*Proof.* The measure $`\nu^M`$ has full support. Let $`k`$ be the function of Theorem 1 for $`\nu=\nu^M`$, $`T=\mathrm{Act}(M)`$ and $`c`$. Then the projection $`\Pi`$ there is $`\Pi_M`$. Let $`\nu_2=k\,\nu^M\otimes\nu^M`$. We apply (1.2) to every $`a\in A`$ and take the mean. As $`k`$ is symmetric, the double integrals are real, and by (0.3)

```math
\omega(M)\le c+\frac1{|A|}\sum_{a\in A}\iint\mathrm{Re}\bigl(\overline{a(x)}\,a(x')\bigr)\,d\nu_2(x,x')=c+\frac1d\iint X(x-x')\,d\nu_2(x,x').
```

The density of $`\nu_2`$ with respect to $`\nu_M\otimes\nu_M`$ is $`k(x,x')\,\frac{d\nu^M}{d\nu_M}(x)\,\frac{d\nu^M}{d\nu_M}(x')`$, and both marginals of $`\nu_2`$ are equal to $`\nu^M`$. Hence

```math
D(\nu_2\|\nu_M\otimes\nu_M)=\iint k\log k\,d\nu^M\,d\nu^M+2\,D(\nu^M\|\nu_M)\le C_1\log\tfrac2c\;q(\mathrm{Act}(M))+2D_M .
```

Now (0.1) for the function $`2\kappa^2X(x-x')`$ and the measures $`\nu_2`$ and $`\nu_M\otimes\nu_M`$ gives the assertion. $`\square`$

**Lemma 8** ([BE], Lemma 2.3). *Let $`\nu`$ and $`\mu`$ be probability measures on $`G`$, $`\mu`$ with full support, and let $`T\subset\Gamma`$ be a set with $`|\hat\nu(\chi)|\ge\delta`$ for all $`\chi\in T`$. Then*

```math
q(T)\le4\delta^{-4}\Bigl(2D(\nu\|\mu)+\frac12\log\sum_{\chi\in\Gamma}|\hat\mu(\chi)|^4\Bigr).
```

*Proof.* If $`q(T)=0`$, there is nothing to prove, because $`\hat\mu(0)=1`$. Otherwise let $`\{\chi_1,\dots,\chi_n\}\subset T`$ be quasi-independent with $`n=q(T)`$, $`\theta=\delta^2/2`$ and $`f(z)=\theta\sum_i\mathrm{Re}\,\chi_i(z)`$. Then $`\iint f(x-x')\,d\nu(x)\,d\nu(x')=\theta\sum_i|\hat\nu(\chi_i)|^2\ge\theta\delta^2n`$. By (0.1) for $`\nu\otimes\nu`$ and $`\mu\otimes\mu`$ this gives

```math
\theta\delta^2n\le2D(\nu\|\mu)+\log\iint e^{f(x-x')}\,d\mu(x)\,d\mu(x').
```

The image of $`\mu\otimes\mu`$ under $`(x,x')\mapsto x-x'`$ has a density $`m`$ with respect to $`dx`$, and $`\hat m=|\hat\mu|^2`$. By the inequality of Cauchy and Schwarz and Parseval's formula

```math
\iint e^{f(x-x')}\,d\mu\,d\mu=\int e^fm\,dz\le\Bigl(\int e^{2f}\,dz\Bigr)^{1/2}\Bigl(\sum_{\chi}|\hat\mu(\chi)|^4\Bigr)^{1/2}.
```

For $`\lambda\ge0`$ and $`|\tau|\le1`$ we have $`e^{\lambda\tau}\le\cosh\lambda+\tau\sinh\lambda`$ by convexity. So

```math
\int e^{2f}\,dz\le\cosh^n(2\theta)\int\prod_{i=1}^n\bigl(1+\tanh(2\theta)\,\mathrm{Re}\,\chi_i\bigr)dz=\cosh^n(2\theta)\le e^{2\theta^2n},
```

because $`\{\chi_1,\dots,\chi_n\}`$ is quasi-independent: if one expands the product, only the summand $`1`$ has an integral different from $`0`$. Altogether $`\theta\delta^2n\le2D(\nu\|\mu)+\theta^2n+\frac12\log\sum|\hat\mu|^4`$, and $`\theta\delta^2-\theta^2=\delta^4/4`$. $`\square`$

By Lemma 8 for $`\nu^M`$, $`\nu_M`$ and $`T=\mathrm{Act}(M)`$

```math
q(\mathrm{Act}(M))\le4\delta^{-4}\Bigl(2D_M+\frac12\log\sum_{\chi\in\Gamma}|\hat\nu_M(\chi)|^4\Bigr).\qquad(4.5)
```

### 4.4. Two expectations

Let $`\beta=F(3\kappa^2)/d`$. We show that for $`0\le t\le1`$ and $`M=M(t)`$

```math
𝔼\log\sum_{\chi\in\Gamma}|\hat\nu_M(\chi)|^4\le(2\beta+4y(t))\,d,\qquad𝔼\log\iint e^{2\kappa^2X(x-x')}\,d\nu_M(x)\,d\nu_M(x')\le(\beta+2y(t))\,d .\qquad(4.6)
```

*The second expectation* (compare [BE], Section 2.5). The logarithm is equal to $`\log\iint e^{2\kappa^2X(x-x')+H_M(x)+H_M(x')}\,dx\,dx'-2\log Z_M`$. By (4.2) the variance of $`H_M(x)+H_M(x')`$ is $`2\kappa^2td+2\kappa^2tX(x-x')`$. By Jensen's inequality and (4.3) the expectation is at most

```math
\log\iint e^{2\kappa^2X(x-x')+\kappa^2td+\kappa^2tX(x-x')}\,dx\,dx'-\kappa^2td+2y(t)d=F(2\kappa^2+\kappa^2t)+2y(t)d\le F(3\kappa^2)+2y(t)d .
```

*The first expectation.* Let $`m_M=e^{H_M}/Z_M`$ be the density of $`\nu_M`$. By Parseval's formula

```math
\sum_\chi|\hat\nu_M(\chi)|^4=\int\Bigl(\int m_M(z+x)\,m_M(x)\,dx\Bigr)^2dz=Z_M^{-4}\iiint e^{H_M(z+x)+H_M(x)+H_M(z+x')+H_M(x')}\,dx\,dx'\,dz .
```

Put $`w=x-x'`$. The six differences of the four points $`z+x`$, $`x`$, $`z+x'`$, $`x'`$ are, up to the sign, $`z`$ (twice), $`w`$ (twice), $`z+w`$ and $`z-w`$. By (4.2) the variance of the exponent is

```math
4\kappa^2td+2\kappa^2t\,\bigl(2X(z)+2X(w)+X(z+w)+X(z-w)\bigr).
```

Let $`f=e^{2\kappa^2tX}`$. By the inequality of Cauchy and Schwarz with respect to the measure $`f(z)f(w)\,dz\,dw`$, and by Young's inequality $`\iint f(z)f(w)f(z\pm w)\,dz\,dw\le\|f\|_{3/2}^3`$ (note that $`f(-w)=f(w)`$),

```math
\iint e^{\kappa^2t(2X(z)+2X(w)+X(z+w)+X(z-w))}\,dz\,dw=\iint f(z)f(w)f(z+w)^{1/2}f(z-w)^{1/2}\,dz\,dw\le\|f\|_{3/2}^3=\Bigl(\int e^{3\kappa^2tX}\,dx\Bigr)^2 .
```

So by Jensen's inequality and (4.3)

```math
𝔼\log\sum_\chi|\hat\nu_M(\chi)|^4\le2\kappa^2td+2F(3\kappa^2t)-4\,𝔼\log Z_M\le2F(3\kappa^2)+4y(t)d .
```

### 4.5. The differential inequality

For $`c\in(0,1)`$ let

```math
\Phi_c(M)=c+\frac1{2\kappa^2d}\Bigl(4\delta^{-4}C_1\log\tfrac2c\,\Bigl(2D_M+\tfrac12\log\sum_\chi|\hat\nu_M(\chi)|^4\Bigr)+2D_M+\log\iint e^{2\kappa^2X(x-x')}\,d\nu_M\,d\nu_M\Bigr).
```

By (4.4) and (4.5) $`\omega(M)\le\Phi_c(M)`$ for all $`M`$. The function $`\Phi_c`$ is continuous. It is nonnegative, because $`D_M\ge0`$, $`\hat\nu_M(0)=1`$, and by Jensen's inequality the last term is at least $`2\kappa^2\iint X(x-x')\,d\nu_M\,d\nu_M=\frac{2\kappa^2}K\sum_a|\hat\nu_M(a)|^2\ge0`$. The expectation of $`\Phi_c(M(t))`$ is finite, because $`D_M\le|M|_1`$, $`\sum_\chi|\hat\nu_M(\chi)|^4\le|\Gamma|`$ and $`X\le d`$. By (4.3) and (4.6)

```math
𝔼\,\Phi_c(M(t))\le c+\frac1{2\kappa^2}\Bigl(4\delta^{-4}C_1\log\tfrac2c\,(4y(t)+\beta)+4y(t)+\beta\Bigr).
```

So Lemma 6 gives for all $`t\in[0,1)`$ and all $`c\in(0,1)`$

```math
D^+y(t)\le\tfrac12\kappa^2c+\tfrac14\bigl(1+4\delta^{-4}C_1\log\tfrac2c\bigr)\bigl(4y(t)+\beta\bigr).\qquad(4.7)
```

Here $`c`$ may depend on $`t`$, because $`t`$ is fixed in Lemma 6; it must not depend on $`M`$.

Suppose now that $`\beta\le\frac12`$. The function $`X`$ is not constant, since $`X(0)=d>0=\int X\,dx`$. So $`\beta>0`$ by Jensen's inequality. Put $`z(t)=y(t)+\beta`$. Then $`0<\beta\le z(t)\le\frac12\kappa^2t+\beta<1`$ for $`0\le t<1`$. We use (4.7) with $`c=z(t)`$. As $`\kappa\le1`$, $`4y+\beta\le4z`$ and $`\log\frac2z\ge\log2>\frac12`$,

```math
D^+z(t)\le\tfrac12z(t)+\bigl(1+4\delta^{-4}C_1\log\tfrac2{z(t)}\bigr)z(t)\le C_2\,z(t)\log\tfrac2{z(t)},\qquad C_2=3+4\delta^{-4}C_1 .
```

Therefore the continuous function $`e^{C_2t}\log\frac2{z(t)}`$ has a nonnegative lower right derivative at every $`t\in[0,1)`$, and so it is nondecreasing on $`[0,1]`$. Since $`z(0)=\beta`$, this gives $`\log\frac2{z(1)}\ge e^{-C_2}\log\frac2\beta`$, that is,

```math
z(1)\le2\Bigl(\frac\beta2\Bigr)^{\exp(-C_2)} .
```

Let

```math
\beta_0=2\Bigl(\frac{\kappa^2}8\Bigr)^{\exp(C_2)} .
```

Then $`\beta_0\le\frac12`$, and $`\beta_0`$ depends only on $`\kappa`$ and $`\delta`$. If $`\beta\le\beta_0`$, that is, $`F(3\kappa^2)\le\beta_0d`$, then $`y(1)\le z(1)\le\frac14\kappa^2`$, and

```math
𝔼\,V(M(1))=\tfrac12\kappa^2d-y(1)\,d\ge\tfrac14\kappa^2d .
```

The vector $`M(1)`$ has the same distribution as $`\kappa K^{-1/2}(g_a)_{a\in A}`$. So by (0.2) $`𝔼\,\|p_{M(1)}\|_\infty\le\kappa K^{-1/2}(|A|d)^{1/2}=\kappa d`$. With (c) we get $`\frac14\kappa^2d\le𝔼\,V(M(1))\le N_\delta(A)\,\kappa d`$, that is, $`N_\delta(A)\ge\frac\kappa4`$. This proves Theorem 2. $`\square`$

*What is different from [SF], Section 4.* (1) [SF] works on $`𝕋^r`$, here $`G`$ is finite; so the remarks on existence and integrability in Section 4.1 of [SF] are not needed, but one has to know that $`\nu^M`$ has full support, because Theorem 1 supposes this. (2) Lemma 4 and the property (F) of [SF] are replaced by Theorem 1. Therefore (4.4) has $`c`$ and the factor $`\frac1{2\kappa^2d}`$ in place of $`2c`$ and $`\frac1{\kappa^2d}`$ in (4.1) of [SF], and $`C_1`$ in place of $`C_F`$ ($`c`$ and $`\frac1{2\kappa^2d}`$ are possible in [SF], too; see the remark after the proof of Lemma 4 there, which is due to its first auditor); the bound $`\log|S|`$ for the entropy $`\iint k\log k`$ is replaced by (1.1). (3) As in [SF], it is important that $`c`$ enters (1.1) only through $`\log\frac2c`$: with $`c=z(t)`$ one gets $`D^+z\le C_2\,z\log\frac2z`$, and the solutions of this inequality stay small if they start small. (4) The connectedness of $`G`$ is not used at any place, and the exponent of $`\Gamma`$ does not occur.

## 5. From finite groups to all compact abelian groups

### 5.1. Proof of Theorem 3

*Reduction to $`\Gamma=\langle A\rangle`$.* Let $`\Gamma'=\langle A\rangle`$, let $`G'`$ be its dual group, and let $`\pi:G\to G'`$ be the restriction of characters of $`\Gamma`$ to $`\Gamma'`$. It is surjective, and it maps $`dx`$ to the Haar measure of $`G'`$. The elements of $`\Gamma'`$ are functions of $`\pi(x)`$. So the maximum norms of the polynomials with spectrum in $`A`$, condition (0.2) and the function $`F`$ are the same for $`G`$ and for $`G'`$. If $`\nu'\in P_\delta(G')`$, let $`\nu`$ be the measure on $`G`$ with $`\int f\,d\nu=\int_{G'}f'\,d\nu'`$, where $`f'(\pi(x))=\int_{\ker\pi}f(x+s)\,ds`$ with the Haar measure $`ds`$ of $`\ker\pi`$. Then $`\hat\nu=\hat\nu'`$ on $`\Gamma'`$ and $`\hat\nu=0`$ outside of $`\Gamma'`$; so $`\nu\in P_\delta(G)`$, and $`\int p\,d\nu=\int p\,d\nu'`$ for the polynomials with spectrum in $`A`$. Hence $`N_\delta(A)`$, formed in $`G`$, is at least $`N_\delta(A)`$, formed in $`G'`$. (They are equal, see [FF], Section 0.) So we may suppose that $`\Gamma=\langle A\rangle`$. Then $`\Gamma`$ is finitely generated, and we may take

```math
\Gamma=ℤ^r\times H,\qquad G=𝕋^r\times\widehat H,\qquad H\text{ a finite abelian group},\ r\ge0 .
```

If $`r=0`$, $`G`$ is finite, and Theorem 2 gives the assertion. Let $`r\ge1`$.

*Finite subgroups.* For $`n\ge1`$ let $`G_n=\{(\zeta,s)\in𝕋^r\times\widehat H:\zeta_1^n=\dots=\zeta_r^n=1\}`$. This is a finite subgroup of $`G`$. Let $`m_n`$ be the uniform probability measure on $`G_n`$. A character $`\chi=(l,h)\inℤ^r\times H`$ is equal to $`1`$ on $`G_n`$ if and only if $`l\in nℤ^r`$ and $`h=0`$. So for every $`\chi\in\Gamma\setminus\{0\}`$ there is $`n(\chi)`$ such that the restriction of $`\chi`$ to $`G_n`$ is not trivial for $`n\ge n(\chi)`$. In particular $`\int\chi\,dm_n=0`$ for $`n\ge n(\chi)`$, and therefore

```math
\int f\,dm_n\longrightarrow\int f\,dx\qquad\text{for all }f\in C(G),\qquad(5.1)
```

first for trigonometric polynomials and then for all continuous functions by approximation. Applying the same to the finitely many characters $`a`$ and $`a-a'`$ $`(a,a'\in A,\ a\ne a')`$ we get $`n_0`$ such that for $`n\ge n_0`$ the restrictions of the elements of $`A`$ to $`G_n`$ are not trivial and different from each other. Let $`A_n\subset\widehat{G_n}\setminus\{0\}`$ be the set of these restrictions; $`|A_n|=|A|`$.

*Application of Theorem 2.* Let $`n\ge n_0`$. The maximum over $`G_n`$ is at most the maximum over $`G`$; so (0.2) holds for $`A_n`$ with the same number $`d`$. The number $`K`$ is the same, and the function $`X`$ for $`A_n`$ is the restriction of the function $`X`$ for $`A`$. By (5.1)

```math
F_n(3\kappa^2):=\log\int e^{3\kappa^2X}\,dm_n\longrightarrow F(3\kappa^2)\le\tfrac12\beta_0d .
```

So $`F_n(3\kappa^2)\le\beta_0d`$ for all large $`n`$, and Theorem 2 gives $`N_\delta(A_n)\ge\kappa/4`$ in the group $`G_n`$. Hence there are polynomials $`p_n=\sum_{a\in A}c_a^{(n)}a`$ on $`G`$ and measures $`\nu_n\in P_\delta(G_n)`$ with

```math
\max_{x\in G_n}|p_n(x)|\le1,\qquad\Bigl|\int p_n\,d\nu_n\Bigr|\ge\frac\kappa4-\frac1n .
```

*The limit.* The restrictions of the elements of $`A`$ are orthonormal in $`L^2(m_n)`$, so $`|c_a^{(n)}|\le1`$. We consider $`\nu_n`$ as a measure on $`G`$. After passing to a subsequence, $`c_a^{(n)}\to c_a`$ for all $`a\in A`$, and $`\nu_n\to\nu`$ in the weak\* topology with a probability measure $`\nu`$ on $`G`$. Let $`p=\sum_ac_a\,a`$. Then $`p_n\to p`$ uniformly on $`G`$.

* $`\|p\|_\infty\le1`$: every $`x\in G`$ is a limit of points $`x_n\in G_n`$, and $`|p(x)|=\lim|p_n(x_n)|\le1`$.
* $`\nu\in P_\delta(G)`$: let $`\chi\in\Gamma\setminus\{0\}`$. For $`n\ge n(\chi)`$ the restriction of $`\chi`$ to $`G_n`$ is a nontrivial character of $`G_n`$, so $`|\int\overline\chi\,d\nu_n|\le\delta`$, and hence $`|\hat\nu(\chi)|\le\delta`$.
* $`|\int p\,d\nu|=\lim|\int p_n\,d\nu_n|\ge\frac\kappa4`$.

So $`N_\delta(A)\ge\frac\kappa4`$. $`\square`$

### 5.2. What [TR] gives here, and what it does not give

Let (P) be the statement "every set $`\Lambda\subset\Gamma`$ with $`A(\Lambda)=B_0(\Lambda)`$ is a Sidon set" for a discrete abelian group $`\Gamma`$. Corollary 5 of [TR] says that three statements are equivalent: (P) for all discrete abelian groups; (P) for the group $`\bigoplus_{N\ge1}ℤ/N`$; and a uniform bound for the Sidon constants of certain finite sets in the groups of exponent $`N`$, $`N\ge1`$.

* *This is a statement on the whole question.* It does not say that the first part of the method, taken alone, passes from finite groups to all groups, and it cannot be used for that. For this reason the direct proof in Section 5.1 is given.
* *Another theorem of [TR] could be used in place of Section 5.1.* Let $`\Gamma=ℤ^r\times H`$. By Theorem 1 (b) of [TR], with the Fejér kernels of order $`R`$ from the proof of Theorem 3 (a) there, applied to the single set $`A\cup\{0\}`$, the reduction $`\varphi_n`$ modulo $`n>2R`$ in the first $`r`$ coordinates satisfies $`N_\delta(\varphi_n(A))\le(1+\varepsilon_R)\,N_\delta(A)`$ with $`\varepsilon_R\to0`$ for $`R\to\infty`$. This gives the last step, too. Section 5.1 needs less.
* *What follows for the whole question.* In [W], Section 3, a positive answer is deduced from (I) and from a second statement (II), which is recalled in Section 6 below. That argument uses both statements only for finite subsets $`A`$ of the given set $`\Lambda`$, and $`N_\delta(A)`$, (0.2) and $`F`$ depend only on $`A`$ as a subset of $`\langle A\rangle`$. The finite subsets of $`\bigoplus_Nℤ/N`$ generate finite groups. So by Theorem 2 and Corollary 5 of [TR]: *if (II) holds for all finite abelian groups, with constants which do not depend on the group, then (P) holds for all discrete abelian groups.* This is a conditional statement.
* *What does not follow.* Neither Theorem 3 nor [TR] gives (II) or (P) for any group for which it was not known before.

For torsion-free groups Theorem 3 is a second proof of what was known from [SF] and [Q], with other constants; it does not use Lemma 4 of [SF], but it uses Theorem Q and Proposition C (a), too.

## 6. What is not shown

The second part of the method is the following statement of [W], Section 3. For a finite nonempty set $`B\subset\Gamma\setminus\{0\}`$ let $`d(B)\ge1`$ be the least number for which (0.2) holds for $`B`$.

**(II)** *There is $`s_0\in(0,1)`$ such that for every $`\beta\in(0,1)`$ there is $`c_3>0`$, and for every $`\beta\in(0,1)`$ and $`\delta\in(0,1)`$ there is $`K_1`$, with the following property: $`N_\delta(A)\ge c_3`$ for all compact abelian groups and all finite nonempty sets $`A\subset\Gamma\setminus\{0\}`$ for which $`d=d(A)`$ and $`K=|A|/d(A)`$ satisfy $`K\ge K_1`$, $`F(s_0)\ge\beta\,d(A)`$, and $`|B|\le K\,d(B)`$ for all nonempty $`B\subset A`$.*

In words: if $`|A|/d(A)`$ is large, $`A`$ has many relations and $`|A|/d(A)`$ is maximal among the subsets of $`A`$, then $`N_\delta(A)`$ is bounded from below, with a bound that does not depend on $`\delta`$. I do not prove (II) here for any group of unbounded exponent, and I do not know whether it is true. By [W], (I) and (II) together would give a positive answer. With Theorem 3 only (II) is missing, and **the question of Pigno and Saeki is open for $`ℤ`$ and, as far as I know, for every group of unbounded exponent.** (If the answer is yes for one group of unbounded exponent, then it is yes for $`ℤ`$; this is Theorem A of `NOTE-GROUPS-WITH-TORSION-OF-BOUNDED-RANK.md`, a note on the whole question.) Theorem 3 gives no new example of a group or of a set $`\Lambda`$ for which the answer is known.

*What the proofs depend on.* Theorem 1 depends on Theorem Q of [Q] and on Proposition C (a) of [SF]; Theorem 2 depends on Theorem 1; Theorem 3 depends on Theorem 2. An error in one of the two quoted proofs would affect all three theorems, but not Section 2. The constants are not optimised; $`\beta_0`$ is extremely small.

## 7. Comparison with the literature, and what is due to others

*The method of Section 4* is that of [BE], with the changes of [W] and [SF]. The idea to control the active characters by sets $`S'\subset S`$ with $`S'+T\subset S`$ is from [SF], and so is the reduction of the size of these sets to the number $`|q(T)T_0|`$; the bound for this number is from [Q]. The transfer between groups by restriction to finite subgroups and weak limits (Section 5.1) is a standard argument; for the groups $`ℤ/p`$ and $`ℤ`$, also with $`\beta_0/2`$ in place of $`\beta_0`$, it is sketched in `AUDIT-SUMSETS-AND-THE-FIRST-PART-1.md`, Section 3 (d). The same report has a second proof of Lemma 4 of [SF] which, like the proof of Proposition 4 here, uses the inequality of Cauchy and Schwarz for Hilbert–Schmidt operators only once and gives the double integral with the factor $`1`$ (Section 5 there), and it shows by an example that this lemma does not hold in all groups (W3 there); this is why another weight is needed here.

*The choice of the weight.* The search for a weight, or for a linear change of variables, for which a kernel becomes constant on the diagonal is an old and well-studied problem, and extremal problems for the logarithm of a determinant or of a kernel are the usual tool. I know the following related work. In a search of limited extent I looked for the functional $`\int\log𝒦_W(x,x)\,d\nu`$ in the case in which the constant value cannot be reached.

* *Radial isotropic position.* For vectors $`v(x)\inℂ^n`$ one looks for an invertible matrix after whose application the normalised vectors are in isotropic position. In our situation, with $`v(x)=(s(x))_{s\in S}`$, this is equivalent to a weight $`w`$ for which the kernel of $`w\,\mathrm{span}(S)`$ is constant on the diagonal. This goes back to F. Barthe (Invent. Math. 134 (1998)) and J. Forster (J. Comput. System Sci. 65 (2002)); Barthe minimises a convex function of the weights, the logarithm of the determinant of a weighted Gram matrix minus a linear function; [SF] uses an equivalent function of a positive definite matrix $`R`$, $`\int\log\langle Rv,v\rangle\,d\nu-\frac1n\log\det R`$. It is closely related to Lieb's theorem on Gaussian kernels (Invent. Math. 102 (1990)) and to the finiteness and the extremals in the Brascamp–Lieb inequalities (J. Bennett, A. Carbery, M. Christ, T. Tao, Geom. Funct. Anal. 17 (2007)). For finite sets of vectors the equation for this position is also that of Tyler's M-estimator (D. E. Tyler, Ann. Statist. 15 (1987); see [SF], Section 7). The position exists only if no proper subspace contains too much mass; in a finite group with a measure that has large atoms this condition is violated.
* *Prescribed diagonals.* The numbers $`\tau(x)=\nu(x)\,𝒦_W(x,x)`$ are called leverage scores in numerical linear algebra. For $`W=w\,\mathrm{span}(S)`$ and all $`w>0`$ the closure of the set of the vectors $`\tau`$ is the basis polytope of a matroid. This follows from Propositions 1 and 2 of A. Jambulapati, J. Li, K. Tian, arXiv:2504.05687 (stated there for real vectors), which are attributed there to I. M. Gelfand, R. M. Goresky, R. D. MacPherson, V. V. Serganova (Adv. Math. 63 (1987)), to Barthe, and to later authors. So $`\Theta(S)`$ is the maximum of the concave function $`\sum_x\nu(x)\log\frac{\tau(x)}{\nu(x)}`$ on this polytope, or, in other words, $`\log|S|`$ minus the least relative entropy $`D(\nu\|\tau/|S|)`$. The maximum of a separable concave function on such a polytope is a classical subject of combinatorial optimisation. The maximum is attained at only one point, because the function is strictly concave; this is the vector with the components $`\nu(x)\rho(x)`$, where $`\rho`$ is the function in Lemma 2 for $`S'=S`$. It is the lexicographically optimal base with respect to $`\nu`$ of S. Fujishige (Math. Oper. Res. 5 (1980)). This is a special case of a theorem of K. Nagano and K. Aihara (Japan J. Indust. Appl. Math. 29 (2012); quoted as Theorem 1 in K. Nagano, Y. Kawahara, arXiv:1309.6850v1, see (1.a) and (1.d) there); for base polytopes of matroids see also H. Truong, P. Poggi-Corradini, arXiv:2604.11946v1, Theorem 4.3. The sets $`\{\rho=\mathrm{const}\}`$ in (2.6) are the differences of the chain of tight sets which belongs to this base, and so they are unions of pieces of the so-called principal partition (Fujishige's survey, Theorems 15 to 19). So the part of Lemma 2 and of (2.6) which concerns the numbers $`\rho(x)`$ is known in another language. None of this is used here. The report of the second auditor of this note has a short proof of the statements on the base and on the principal partition (Section 8 there), and the report of the first auditor constructs $`\rho`$ and a space $`W'`$ explicitly from the dimensions of the restrictions of $`\mathrm{span}(S')`$ to the subsets of $`G`$ (Section 5 there).
* *Optimal designs, Fekete points, equilibrium measures.* In the theory of optimal designs one maximises the determinant of the Gram matrix of a fixed space of functions over all measures, and the maximisers are characterised by a condition on the kernel on the diagonal (J. Kiefer, J. Wolfowitz, Canad. J. Math. 12 (1960)). R. Berman, S. Boucksom and D. Witt Nyström (Acta Math. 207 (2011), arXiv:0907.2820, Section 2) use a functional of a weight and a measure, whose critical points with respect to the weight are the weights with constant kernel; they attribute it to S. K. Donaldson, and they compare the condition of a constant kernel with his notion of a balanced metric (Pure Appl. Math. Q. 5 (2009)). These functionals are of the type of Barthe's functional. If the constant value cannot be reached, they have no critical point. The functional $`\int\log𝒦_W(x,x)\,d\nu`$ is a different one: it has a maximiser in the closure in all cases, and this is what is needed here.
* *Change of density in $`L_p`$.* For finite-dimensional subspaces of $`L_p`$ D. R. Lewis (Studia Math. 63 (1978)) found a change of density after which a kernel condition of the same kind holds; the density comes from a maximal determinant under a constraint. See also M. B. Cohen, R. Peng, *$`L_p`$ row sampling by Lewis weights* (STOC 2015), Definition 2.2 and Lemma 4.1. The condition that the kernel is constant on the diagonal is formally the case $`p\to0`$.
* *Matrix scaling.* The scaling of a nonnegative matrix to a doubly stochastic one (R. Sinkhorn, Ann. Math. Statist. 35 (1964)) is a similar problem. Condition (2.5) says that the matrix $`|𝒦'(x,y)|^2/\rho(x)`$ is doubly stochastic with respect to $`\nu`$; but here the matrix depends on the weight in a nonlinear way. If the scaling problem has no solution, its limits are studied as well: K. Hayashi, H. Hirai, K. Sakabe (arXiv:2204.07425v2) relate the limit of Sinkhorn's iteration to the principal partition, and H. Hirai, K. Sakabe (arXiv:2404.09746v4) study the gradient descent for convex functions which are not bounded from below, with operator scaling as an application.

*What may be new.* I did not find the following in the literature which I have seen: the use of a limit of maximisers of $`\int\log𝒦_W(x,x)\,d\nu`$ for the projection inequality (2.8), in which only the increment $`\Theta(S)-\Theta(S')`$ appears, and Theorems 1 to 3. I do not claim more than this. The proof that the maximisers satisfy (2.5) and (2.6) is an elementary computation, and I would not be surprised if it could be found elsewhere.

## 8. Numerical checks

These computations use floating-point arithmetic. They are no part of the proofs. The inequality (2.8), in the stronger form with $`\frac2{\log2}\int\log(1+r)\,d\nu`$ in place of $`3\gamma`$, was tested in $`160`$ random examples in the groups $`ℤ/12`$, $`ℤ/16`$, $`ℤ/30`$, $`ℤ/4\timesℤ/6`$, $`ℤ/3\timesℤ/9`$, $`(ℤ/2)^2\timesℤ/5`$ and $`(ℤ/6)^2`$, with $`\nu`$ of very different sizes at different points, $`T=T_0=\{0\}\cup Y\cup(-Y)`$ with a set $`Y`$ of one or two characters, and $`S'=jT_0`$, $`S=(j+1)T_0`$, $`0\le j\le3`$. In $`103`$ of the examples $`\nu`$ has an atom which is larger than $`1/|S'|`$, so that no weight with a constant kernel exists. The weight was computed by an iteration for (2.5). For $`960`$ functions $`a`$ there was no violation (up to the error of the iteration); in the $`546`$ cases in which the term with the logarithm was not very small, the largest quotient of the two sides was $`0.98`$. In the same examples no other weight that was tried gave a larger value of $`\int\log𝒦_W(x,x)\,d\nu`$, and this value was between $`0`$ and $`\log|S'|`$.

## Sources

The notes [BE], [SF], [Q], [W], [TR] and [FF] of this collection, in the versions of 30 and 31 December 2026.

* F. Barthe, *On a reverse form of the Brascamp–Lieb inequality*, Invent. Math. 134 (1998), no. 2, 335–361, doi:10.1007/s002220050267.
* J. Bennett, A. Carbery, M. Christ, T. Tao, *The Brascamp–Lieb inequalities: finiteness, structure and extremals*, Geom. Funct. Anal. 17 (2007), no. 5, 1343–1415, doi:10.1007/s00039-007-0619-6.
* R. Berman, S. Boucksom, D. Witt Nyström, *Fekete points and convergence towards equilibrium measures on complex manifolds*, Acta Math. 207 (2011), no. 1, 1–27, doi:10.1007/s11511-011-0067-x, arXiv:0907.2820.
* M. B. Cohen, R. Peng, *$`L_p`$ row sampling by Lewis weights*, Proc. 47th ACM Symposium on Theory of Computing (STOC 2015), 183–192, doi:10.1145/2746539.2746567.
* S. K. Donaldson, *Some numerical results in complex differential geometry*, Pure Appl. Math. Q. 5 (2009), no. 2, 571–618, doi:10.4310/PAMQ.2009.v5.n2.a2.
* J. Forster, *A linear lower bound on the unbounded error probabilistic communication complexity*, J. Comput. System Sci. 65 (2002), no. 4, 612–625, doi:10.1016/S0022-0000(02)00019-3.
* S. Fujishige, *Lexicographically optimal base of a polymatroid with respect to a weight vector*, Math. Oper. Res. 5 (1980), no. 2, 186–196, doi:10.1287/moor.5.2.186.
* S. Fujishige, *Theory of principal partitions revisited*, in: W. Cook, L. Lovász, J. Vygen (eds.), Research Trends in Combinatorial Optimization, Springer 2009, 127–162, doi:10.1007/978-3-540-76796-1_7.
* I. M. Gelfand, R. M. Goresky, R. D. MacPherson, V. V. Serganova, *Combinatorial geometries, convex polyhedra, and Schubert cells*, Adv. Math. 63 (1987), no. 3, 301–316, doi:10.1016/0001-8708(87)90059-4.
* K. Hayashi, H. Hirai, K. Sakabe, *Finding Hall blockers by matrix scaling*, arXiv:2204.07425v2 (16 June 2023; only the abstract and parts of the text were read).
* H. Hirai, K. Sakabe, *Gradient descent for unbounded convex functions on Hadamard manifolds and its applications to scaling problems*, arXiv:2404.09746v4 (27 March 2026; only the abstract was read).
* A. Jambulapati, J. Li, K. Tian, *Radial isotropic position via an implicit Newton's method*, arXiv:2504.05687.
* J. Kiefer, J. Wolfowitz, *The equivalence of two extremum problems*, Canad. J. Math. 12 (1960), 363–366, doi:10.4153/CJM-1960-030-4.
* D. R. Lewis, *Finite dimensional subspaces of* $`L_p`$, Studia Math. 63 (1978), no. 2, 207–212, doi:10.4064/sm-63-2-207-212.
* E. H. Lieb, *Gaussian kernels have only Gaussian maximizers*, Invent. Math. 102 (1990), no. 1, 179–208, doi:10.1007/BF01233426.
* K. Nagano, K. Aihara, *Equivalence of convex minimization problems over base polytopes*, Japan J. Indust. Appl. Math. 29 (2012), no. 3, 519–534, doi:10.1007/s13160-012-0083-z.
* K. Nagano, Y. Kawahara, *Structured convex optimization under submodular constraints*, arXiv:1309.6850v1 (26 September 2013).
* R. Sinkhorn, *A relationship between arbitrary positive matrices and doubly stochastic matrices*, Ann. Math. Statist. 35 (1964), no. 2, 876–879, doi:10.1214/aoms/1177703591.
* H. Truong, P. Poggi-Corradini, *Base modulus for matroid truncation, strength, and fractional arboricity*, arXiv:2604.11946v1 (13 April 2026).
* D. E. Tyler, *A distribution-free M-estimator of multivariate scatter*, Ann. Statist. 15 (1987), no. 1, 234–251, doi:10.1214/aos/1176350263.

Parts of the following texts were read for this note: arXiv:2504.05687 (Sections 1 and 2), arXiv:0907.2820 (introduction and Section 2), the paper of Cohen and Peng (Definition 2.2 and Lemma 4.1), S. Fujishige's survey (author's preprint, Section 3), arXiv:1309.6850v1 (Section 2.2) and arXiv:2604.11946v1 (Section 2 and Theorem 4.3). The other papers in this list are cited from their bibliographic data and from the descriptions in these texts and in [SF], or from general knowledge; they were not read for this note.
