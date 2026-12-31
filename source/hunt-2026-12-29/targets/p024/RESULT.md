# P024: sine approximations of the triangular matrix with nonnegative coefficients, bounded by 1 on the whole line, need (log n)<sup>3−o(1)</sup> frequencies

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. The content is unchanged.*

29 December 2026. Partial result. The order of $`S(d)`$ is **not** determined here (see Section 5). The proofs were generated using Grok Bot using
Grok Build. An independent audit by another agent (`AUDIT.md` in this folder) found no gap; its corrections are included in this text. No human has
checked the proofs.

What is proved: for approximants that are sine sums with nonnegative coefficients and bounded by $`1`$ on the whole line (Bourgain's 1983 sums and the
random construction of Kashin, Malykhin and Ryutin are sums of this kind), the exponent is exactly $`3`$ for the number of frequencies, i.e. exactly
$`1/3`$ for the analogue of $`S(d)`$, up to a factor $`d^{o(1)}`$. The method is that of X. Hu, arXiv:2612.02554v3, Part I (sine sums with coefficients $`1`$);
the new part is the version with weights and real frequencies, and the application to the triangular matrix. The proof below is self-contained: it does
not use the correctness of Hu's preprint. Every lemma taken from it is proved again here.

## 0. Statements

All logarithms are natural. $`C,c>0`$ are absolute constants which may change from line to line. For $`n\ge1`$ put
```math
ℒ=ℒ(n)=\log(2n),\qquad \omega_C(n)=\exp\!\big(C\sqrt{ℒ}\,[\log(2+ℒ)]^{3/2}\big)=n^{o(1)} .
```
For a finite set $`F\subset(0,\infty)`$ and real coefficients $`(c_a)_{a\in F}`$ let
```math
T(x)=\sum_{a\in F}c_a\sin(ax),\quad M=\sup_{x\inℝ}|T(x)|,\quad \Sigma^+=\sum_a\max(c_a,0),\quad \Sigma^-=\sum_a\max(-c_a,0).
```

**Theorem 1.** There is an absolute constant $`C`$ such that, whenever $`|F|=n\ge1`$,
```math
(\Sigma^+)^3\le n\,M^2\,(M+\Sigma^-)\,\omega_C(n).
```
In particular, if all $`c_a\ge0`$, then
```math
\sum_{a\in F}c_a\le n^{1/3}\,\omega_C(n)\,\sup_{ℝ}|T| .
```

The proof is needed only for $`\Sigma^-\le c_*\Sigma^+`$ with a small absolute constant $`c_*\in(0,1)`$, and Section 2 assumes this. If $`\Sigma^->c_*\Sigma^+`$,
then the trivial bound (2.1) gives $`(\Sigma^+)^3\le2nM^2\Sigma^+\le\frac2{c_*}nM^2(M+\Sigma^-)`$, which is the claim for large $`C`$. For the same reason the
theorem says nothing new when $`\Sigma^-`$ is a fixed fraction of $`\Sigma^+`$.

For $`c_a=1`$, $`F\subsetℕ`$, this is Hu's Theorem I.1.1 ($`M\ge n^{2/3-o(1)}`$). The trivial bound is
$`\Sigma^+\le\sqrt{2n}\,M`$ (Cauchy–Schwarz and Parseval).

**Definition.** For an integer $`d\ge1`$ let $`S_+(d)`$ be the supremum of $`\mu\log N`$ over all $`N\ge2`$, $`\mu\in(0,1]`$
for which there are $`F\subset(0,\infty)`$ with $`|F|\le d`$, coefficients $`c_a\ge0`$ and $`h>0`$ such that
```math
|T|\le1\ \text{ on }ℝ,\qquad T(hs)\ge\mu\quad(s=1,\dots,N).\qquad(0.1)
```

For such $`T`$ the matrix $`B=(T(h(j-i)))_{1\le i,j\le N+1}`$ is antisymmetric, has rank at most $`2|F|`$, entries of
modulus at most $`1`$, and entries $`\ge\mu`$ above the diagonal. If $`N\ge2n+1`$, the $`n\times n`$ matrix
$`A_{ij}=\frac12\big(1+T(h(2j+1-2i))\big)`$ has rank at most $`2|F|+1`$ and satisfies
$`|A_{ij}-𝟏_{i\le j}|\le\varepsilon:=\frac{1-\mu}2`$ (note that $`2j+1-2i`$ is odd, hence never $`0`$, and is positive
exactly when $`i\le j`$). So $`T`$ gives an $`\varepsilon`$-approximation of the triangular matrix $`\Delta_n`$, and
$`\mu=1-2\varepsilon`$.

**Theorem 2.** $`\;c\,d^{1/3}\le S_+(d)\le d^{1/3}\,\omega_C(d)`$ for every $`d\ge1`$. Consequently,
if (0.1) holds with $`n=|F|`$ and $`Y=\mu\log N`$, then
```math
n\ \ge\ c\,Y^3\exp\!\big(-C\sqrt{\Lambda}\,[\log(2+\Lambda)]^{3/2}\big),\qquad\Lambda=\log(2+Y).
```

The upper bound is uniform in $`\mu`$, that is, in $`\varepsilon<\frac12`$.
The lower bound for $`S_+`$ is the known random construction; its short proof is included.

**Corollary 3.** Let $`K\ge2`$, $`D_K(x)=\sum_{k=1}^K\frac{\sin kx}k`$, and let
$`Q(x)=\alpha_0+\sum_{a\in F}(\alpha_a\cos ax+\beta_a\sin ax)`$ with $`F\subsetℕ`$, $`|F|=n`$, $`\alpha_a\inℝ`$ and
$`\beta_a\ge0`$. If $`\sup_x|Q(x)-D_K(x)|\le\frac12`$, then
$`n\ge c(\log K)^3\exp(-C\sqrt\Lambda[\log(2+\Lambda)]^{3/2})`$ with $`\Lambda=\log(2+\log K)`$.

Kashin, Malykhin and Ryutin (Proc. Steklov Inst. Math. 303 (2018), 140–153, Section 5) approximate $`D_K`$ in $`L_\infty`$
by $`O(\log^3K)`$ harmonics with random selectors, so with nonnegative sine coefficients. Their Proposition 5 (pp. 146-147) shows that
independent random coefficients $`\eta_k`$ of mean $`1`$ with $`𝔼\eta_k^4\le C\delta_k^{-3}`$, $`\delta_k=P(\eta_k\ne0)`$, cannot do better in expectation. An earlier limit for
random selection is Theorem 2 of Bourgain (1983), as quoted by Hu, pp. 3-4. They conjecture that the trigonometric width $`d^T_n`$ of the skew octahedron, which
allows arbitrary coefficients and is measured on a grid, does not tend to $`0`$ when $`n=o(\log^3N)`$. Corollary 3 covers every deterministic
approximant with nonnegative sine coefficients, up to the factor $`(\log K)^{o(1)}`$, for the norm on the whole circle. The conjecture itself
(arbitrary coefficients, grid norm) stays open.

**Corollary 4 (dual form).** For every $`F\subsetℕ`$ with $`|F|=n`$ there is a real Borel measure $`\nu`$ on $`[0,1]`$ with
$`\|\nu\|\le n^{1/3}\omega_C(n)`$ and $`\int\sin(2\pi at)\,d\nu(t)\ge1`$ for all $`a\in F`$.

**Corollary 5 (rank of circulant matrices).** Let $`N'\ge8`$, $`\mu\in(0,1]`$, $`F\subset\{1,\dots,\lfloor N'/4\rfloor\}`$, $`c_a>0`$ for $`a\in F`$, and
$`T(s)=\sum_{a\in F}c_a\sin(2\pi as/N')`$. Let $`B=(T(j-i))_{i,j\inℤ/N'}`$, a real circulant matrix. If $`|B_{ij}|\le1`$ for all $`i,j`$ and
$`T(s)\ge\mu`$ for $`1\le s\le N'/4`$, then
```math
\mathrm{rank}\,B=2|F|\ \ge\ c\,Y^3\exp\!\big(-C\sqrt\Lambda[\log(2+\Lambda)]^{3/2}\big),\qquad Y=\mu\log N',\ \Lambda=\log(2+Y).
```
The rows and columns with index in $`\{0,\dots,\lfloor N'/4\rfloor-1\}`$ carry the sign pattern of the triangular matrix with margin $`\mu`$. Here
the bound $`1`$ is needed only on the entries of $`B`$.

## 1. Elementary facts

**(1.1)** $`\big|\sum_{k=1}^m\frac{\sin k\theta}k\big|\le1+\pi<5`$ for all $`m\ge1`$, $`\theta\inℝ`$.
*Proof.* We may take $`0<\theta\le\pi`$. Let $`q=\lfloor1/\theta\rfloor`$. The terms with $`k\le q`$ contribute at most
$`q\theta\le1`$. By Abel summation the terms with $`k>q`$ contribute at most
$`\frac1{q+1}\max_r|\sum_{k=q+1}^r\sin k\theta|\le\frac{1}{(q+1)\sin(\theta/2)}\le\theta\cdot\frac\pi\theta=\pi`$, because
$`q+1>1/\theta`$ and $`\sin(\theta/2)\ge\theta/\pi`$. $`\square`$

**(1.2)** $`|D_K(x)-\frac{\pi-x}2|\le\frac{\pi}{(K+1)x}`$ for $`0<x\le\pi`$: the series $`\sum_{k\ge1}\frac{\sin kx}{k}`$ equals
$`\frac{\pi-x}2`$ on $`(0,2\pi)`$, and the tail is bounded by $`\frac1{(K+1)\sin(x/2)}`$ as in (1.1).

**Lemma 1 (integer frequencies suffice).** If Theorem 1 holds for all finite $`F\subsetℕ`$ with
$`T(t)=\sum c_a\sin(2\pi at)`$ and $`M=\max_{t\in[0,1]}|T(t)|`$, then it holds, with the same constants, for all finite
$`F\subset(0,\infty)`$.

*Proof.* Let $`F=\{\omega_1<\dots<\omega_n\}`$ and $`\varepsilon>0`$. There are arbitrarily large integers $`Q`$ such that every
$`Q\omega_k/2\pi`$ is within $`\varepsilon`$ of an integer $`a_k`$. (Dirichlet: for every integer $`N'`$ some $`1\le q\le N'^n`$ has all
$`\|q\omega_k/2\pi\|\le1/N'`$. If these $`q`$ stay bounded as $`N'\to\infty`$, one $`q`$ makes every $`q\omega_k/2\pi`$ an integer, and all its
multiples work.) For $`Q`$ large the $`a_k`$ are distinct and positive. For $`t\in[0,1]`$, $`|\sin(2\pi a_kt)-\sin(Q\omega_kt)|\le2\pi\varepsilon`$, so
$`\max_t|\sum c_k\sin(2\pi a_kt)|\le\sup_{ℝ}|T|+2\pi\varepsilon\sum|c_k|`$. Apply the integer case and let
$`\varepsilon\to0`$; $`n`$ and $`\Sigma^\pm`$ do not change. $`\square`$

## 2. Proof of Theorem 1 for integer frequencies

### 2.0 Setting

$`F\subsetℕ`$, $`|F|=n`$, $`T(t)=\sum_{a\in F}c_a\sin(2\pi at)`$, $`M=\max|T|`$. We may delete zero coefficients (this only
lowers $`n`$) and assume $`\Sigma^+>0`$. Let $`F^\pm=\{a\in F:\pm c_a>0\}`$ and $`M_*=M+\Sigma^-`$. Assume $`\Sigma^-\le c_*\Sigma^+`$ with
$`c_*<1`$ to be fixed in 2.6.

**(2.1)** $`\sum c_a^2=2\int_0^1T^2\le2M^2`$, hence $`\Sigma^+\le\sqrt n(\sum c_a^2)^{1/2}\le\sqrt{2n}\,M`$. Also
$`M\le\Sigma^++\Sigma^-\le2\Sigma^+`$ and $`M_*\le\Sigma^++2\Sigma^-\le3\Sigma^+`$.

**(2.2)** $`D:=\sup_{u>0}\sum_{a\in F^+,\,u\le a\le2u}c_a\le\frac52M_*`$.
*Proof.* $`\int_0^\infty2\pi u\,e^{-2\pi ut}\sin(2\pi at)\,dt=\frac{au}{a^2+u^2}\in(0,\frac12]`$, and this is $`\ge\frac25`$ when
$`u\le a\le2u`$. Integrating the $`1`$-periodic function $`T`$ against the probability density $`2\pi ue^{-2\pi ut}`$ gives
$`\sum_{a\in F}c_a\frac{au}{a^2+u^2}\le M`$, so $`\frac25\sum_{a\in F^+,u\le a\le2u}c_a\le M+\frac12\Sigma^-\le M_*`$. $`\square`$

**The operator.** Let $`c(a)=c_a`$ for $`a\in F`$ and $`c(a)=0`$ for other integers. On $`\ell^2(ℤ)`$ let
```math
𝒯(x,y)=c(y-x)-c(x-y),\qquad(𝒯g)(x)=\sum_{a\in F}c_a\big(g(x+a)-g(x-a)\big).
```
In Fourier space $`𝒯`$ is multiplication by $`\sum c_a(e^{2\pi iat}-e^{-2\pi iat})=2iT(t)`$, so $`\|𝒯\|=2M`$.

**Cost.** Let $`E`$ be a finite set. A kernel $`K:E\times E\toℂ`$ has cost at most $`B`$ if
$`K(x,y)=\int g_\theta(x)h_\theta(y)\,d\nu(\theta)`$ with $`|g_\theta|,|h_\theta|\le1`$ measurable in $`\theta`$ and $`\nu`$ a complex
measure with $`\|\nu\|\le B`$. Costs add under sums and multiply under pointwise products; taking real parts does not
increase cost; $`|K|\le B`$. If $`E\subsetℤ`$ and $`f\ge0`$ is supported on $`E`$ with $`\|f\|_2=1`$, then
```math
\Big|\sum_{x,y\in E}𝒯(x,y)f(x)f(y)K(x,y)\Big|\le\int\|𝒯\|\,\|g_\theta f\|_2\|h_\theta f\|_2\,d|\nu|(\theta)\le2MB.\qquad(2.3)
```

### 2.1 The subset-sum law and the capped weight

Let $`n\ge2`$ and $`p\in[n^{-2},\frac12]`$. Let $`(\xi_a)_{a\in F^+}`$ be independent with $`P(\xi_a=1)=p`$, $`P(\xi_a=0)=1-p`$. Let $`P`$
be the law of $`X=\sum_{a\in F^+}a\xi_a`$ on $`ℤ`$, $`E=\{x:P(x)>0\}`$ (finite), $`f=\sqrt P`$. Only positive coefficients enter
$`P`$. For $`a\in F^+`$ let $`P_{-a}`$ be the law of $`\sum_{b\in F^+\setminus\{a\}}b\xi_b`$. Then
$`P(x)=(1-p)P_{-a}(x)+pP_{-a}(x-a)`$, so
```math
P(x)\ge(1-p)P_{-a}(x),\qquad P(x+a)\ge p\,P_{-a}(x).\qquad(2.4)
```
Put
```math
W(x,y)=\min\{f(x)f(y),\ \sqrt p\,P(x)\}\qquad(x,y\inℤ).
```
$`W(x,y)=0`$ unless $`x,y\in E`$. By (2.4) both entries of the minimum for $`y=x+a`$ are at least $`\sqrt p(1-p)P_{-a}(x)`$
(use $`\sqrt{1-p}\ge1-p`$). Summing over $`x`$,
```math
\sum_xW(x,x+a)\ge\sqrt p(1-p)\ge\tfrac12\sqrt p\quad(a\in F^+),\qquad(2.5)
```
```math
0\le W(x,y)\le\sqrt p\,P(x),\qquad\sum_xW(x,x+b)\le\sqrt p\quad(b\inℤ).\qquad(2.6)
```
On $`E\times E`$ we have $`W(x,y)=f(x)f(y)G(x,y)`$ with $`G(x,y)=\min\{1,\sqrt p\,f(x)/f(y)\}`$.

**Lemma 2.1** (Hu, Lemma I.2.2). $`G`$ has cost at most $`C_1ℒ`$ on $`E\times E`$.

*Proof.* Each value of $`(\xi_a)`$ has probability at least $`p^{|F^+|}\ge p^n`$, so $`p^n\le P(x)\le1`$ on $`E`$ and
$`|\log f(x)-\log f(y)|<Q:=1+n\log(1/p)`$. Let $`g(s)=\min\{1,\sqrt p\,e^s\}`$ on $`[-Q,Q]`$, reflect it about $`s=Q`$ to
$`[-Q,3Q]`$, and extend it $`4Q`$-periodically to $`\tilde g`$. Then $`\tilde g`$ is continuous, $`0<\tilde g\le1`$, its variation over a
period is $`2(g(Q)-g(-Q))\le2`$, and the variation of $`\tilde g'`$ over a period is $`4`$ (with $`\eta=\sqrt pe^{-Q}`$: two monotone
pieces of size $`1-\eta`$, two jumps of size $`1`$ at the corners, one jump of size $`2\eta`$ at $`s\equiv-Q`$). Integrating by
parts once or twice, the Fourier coefficients satisfy $`|\hat g_0|\le1`$ and
$`|\hat g_k|\le\min\{\frac1{\pi|k|},\frac{4Q}{\pi^2k^2}\}`$ for $`k\ne0`$. Hence $`\sum_k|\hat g_k|\le C(1+\log Q)`$. Since
$`p\ge n^{-2}`$, $`Q\le1+2n\log n\le(2n)^2`$, so this is at most $`C_1ℒ`$. Finally
$`G(x,y)=\tilde g(\log f(x)-\log f(y))=\sum_k\hat g_ke^{2\pi ik\log f(x)/4Q}e^{-2\pi ik\log f(y)/4Q}`$. $`\square`$

### 2.2 Multiscale observables

Here $`P`$ may be any finitely supported probability on $`ℤ`$. For $`R>0`$ let
$`\gamma_R(v)=(2\pi)^{-1/2}R^{-1}e^{-v^2/2R^2}`$, $`p_R(w)=\sum_xP(x)\gamma_R(w-x)`$, $`\sigma_R=\frac{\sqrt3}2R`$. Since
$`(R/2)^2+\sigma_R^2=R^2`$, we have $`p_R=\gamma_{\sigma_R}*p_{R/2}`$. Define the probability density (in $`v`$)
```math
r_R(w,v)=\frac{p_{R/2}(v)\gamma_{\sigma_R}(w-v)}{p_R(w)},\quad s_R(w)=\int\sin\!\big(\tfrac{w-v}R\big)r_R(w,v)\,dv,\quad u_R(x)=\int\gamma_R(w-x)s_R(w)\,dw .
```
Then $`|u_R|\le1`$, and
```math
|u_R(x+t)-u_R(x)|\le|t|\,\|\gamma_R'\|_1=\sqrt{2/\pi}\,\tfrac{|t|}R\le\tfrac{|t|}R\qquad(x,t\inℝ).\qquad(2.7)
```

*One atom.* Completing the square,
```math
\gamma_{R/2}(v-x)\gamma_{\sigma_R}(w-v)=\gamma_R(w-x)\,g_{R,x}(w,v),\qquad(2.8)
```
where $`g_{R,x}(w,\cdot)`$ is the normal density with mean $`\frac{3x+w}4`$ and variance $`\frac{3R^2}{16}`$. Under it $`\frac{w-v}R`$ is
normal with mean $`\frac{3(w-x)}{4R}`$ and variance $`\frac3{16}`$, so
```math
\int\sin\!\big(\tfrac{w-v}R\big)g_{R,x}(w,v)\,dv=b\big(\tfrac{w-x}R\big),\qquad b(t)=e^{-3/32}\sin\tfrac{3t}4 .\qquad(2.9)
```
For a standard normal $`Z`$ put $`m(t)=𝔼\,b(Z+t)=e^{-3/8}\sin\frac{3t}4`$. This is odd and strictly increasing on $`[0,1]`$.

Let $`J\ge0`$ be an integer, $`R_j=2^j`$ for $`-1\le j\le J`$, and $`e_j(x)=\sup_{|t|\le1}|u_{R_j}(x+tR_j)-m(t)|`$. Let
$`H(P)=\sum_xP(x)\log\frac1{P(x)}`$.

**Lemma 2.2** (Hu, Lemma I.4.1). If $`P(x)>0`$ then $`\sum_{j=0}^Je_j(x)^2\le2e\log\frac1{P(x)}`$. Hence
$`\sum_{j=0}^J𝔼\,e_j(X)^2\le2e\,H(P)`$ for $`X\sim P`$.

*Proof.* Let $`L_R(x)=\int\gamma_R(w-x)\log\frac{\gamma_R(w-x)}{p_R(w)}\,dw`$. The logarithm grows at most linearly in $`|w|`$, so the
integral converges. $`L_R(x)\ge0`$ as a relative entropy, and $`L_R(x)\le\log\frac1{P(x)}`$ because $`p_R(w)\ge P(x)\gamma_R(w-x)`$.
Dividing (2.8) by the definition of $`r_R`$,
```math
\log\frac{g_{R,x}(w,v)}{r_R(w,v)}=\log\frac{\gamma_{R/2}(v-x)}{p_{R/2}(v)}-\log\frac{\gamma_R(w-x)}{p_R(w)} .
```
Integrate against the joint density (2.8), whose marginals are $`\gamma_{R/2}(v-x)`$ and $`\gamma_R(w-x)`$:
```math
\int\gamma_R(w-x)\,D_{KL}\big(g_{R,x}(w,\cdot)\,\|\,r_R(w,\cdot)\big)\,dw=L_{R/2}(x)-L_R(x).
```
Pinsker's inequality gives $`|\int\varphi(g-r)|^2\le2D_{KL}(g\|r)`$ for $`|\varphi|\le1`$. With
$`\varphi(v)=\sin\frac{w-v}R`$, (2.9), and $`w=x+RZ`$,
```math
𝔼\,|s_R(x+RZ)-b(Z)|^2\le2\big(L_{R/2}(x)-L_R(x)\big).
```
By the change of variables $`Z+t\to Z`$, $`u_R(x+tR)-m(t)=𝔼\big[(s_R(x+RZ)-b(Z))e^{tZ-t^2/2}\big]`$. As
$`𝔼\,e^{2tZ-t^2}=e^{t^2}\le e`$ for $`|t|\le1`$, Cauchy–Schwarz gives $`e_j(x)^2\le2e\,(L_{R_{j-1}}(x)-L_{R_j}(x))`$. The sum over
$`j=0,\dots,J`$ telescopes to at most $`2eL_{1/2}(x)\le2e\log\frac1{P(x)}`$. $`\square`$

**Lemma 2.3** (Hu, Lemma I.4.2). For every integer $`a`$ (of either sign)
```math
\sum_{x\inℤ}f(x)f(x+a)\exp\Big(\tfrac18\sum_{j=0}^J|u_{R_j}(x+a)-u_{R_j}(x)|^2\Big)\le1 .
```

*Proof.* Let $`q_R(w,v)=r_R(w-a,v-a)`$, $`\rho_R(w)=\int\sqrt{r_R(w,v)q_R(w,v)}\,dv\in(0,1]`$ and
$`Z_R(w)=\frac18|s_R(w)-s_R(w-a)|^2\in[0,\frac12]`$. The function $`v\mapsto\sin\frac{w-v}R`$ has mean $`s_R(w)`$ under $`r_R(w,\cdot)`$ and,
after the substitution $`v\to v+a`$, mean $`s_R(w-a)`$ under $`q_R(w,\cdot)`$. So, by Cauchy–Schwarz,
```math
|s_R(w)-s_R(w-a)|^2\le\Big(\int|\sqrt{r_R}-\sqrt{q_R}|\,(\sqrt{r_R}+\sqrt{q_R})\,dv\Big)^2\le(2-2\rho_R)(2+2\rho_R)=4(1-\rho_R^2)\le-8\log\rho_R,
```
that is, $`\rho_R(w)\le e^{-Z_R(w)}`$. Let $`H_R(w)=\sqrt{p_R(w)p_R(w-a)}`$. The factor $`\gamma_{\sigma_R}(w-v)`$ occurs in both $`r_R(w,v)`$
and $`q_R(w,v)`$, so $`\rho_RH_R=\gamma_{\sigma_R}*H_{R/2}`$ and therefore
```math
H_R\ge e^{Z_R}\,(\gamma_{\sigma_R}*H_{R/2}).
```
For bounded measurable $`V`$, Fubini (with $`\gamma_{\sigma_R}`$ even) and Jensen give
```math
\int H_Re^V\ge\int H_{R/2}\,\big(\gamma_{\sigma_R}*e^{V+Z_R}\big)\ge\int H_{R/2}\exp\big(\gamma_{\sigma_R}*(V+Z_R)\big).
```
Start with $`V_J=0`$ and $`\int H_{R_J}\le1`$ (Cauchy–Schwarz), and put $`V_{j-1}=\gamma_{\sigma_{R_j}}*(V_j+Z_{R_j})`$ for $`j=J,\dots,0`$.
This gives $`\int H_{1/2}e^{V_{-1}}\le1`$. With $`H_0(y)=\sqrt{P(y)P(y-a)}`$, Cauchy–Schwarz for sums gives
$`H_{1/2}\ge\gamma_{1/2}*H_0`$, and Jensen once more gives $`\sum_yH_0(y)\exp((\gamma_{1/2}*V_{-1})(y))\le1`$. In $`\gamma_{1/2}*V_{-1}`$ the
function $`Z_{R_j}`$ is convolved with Gaussians of total variance
$`\frac14+\sum_{k=0}^j\sigma_{R_k}^2=R_{-1}^2+\sum_{k=0}^j(R_k^2-R_{k-1}^2)=R_j^2`$, so $`\gamma_{1/2}*V_{-1}=\sum_{j=0}^J\gamma_{R_j}*Z_{R_j}`$. By
convexity of the square,
$`(\gamma_R*Z_R)(y)\ge\frac18\big|\int\gamma_R(w-y)(s_R(w)-s_R(w-a))\,dw\big|^2=\frac18|u_R(y)-u_R(y-a)|^2`$. Put $`y=x+a`$. $`\square`$

### 2.3 The directional test

For $`a\in F^+`$ let $`j(a)=\lceil\log_2a\rceil\ge0`$, so $`a/2^{j(a)}\in(\frac12,1]`$, and let $`J=\max_{a\in F^+}j(a)`$. Let
$`j_1>j_2>\dots>j_{m}`$ be the distinct values of $`j(a)`$, $`a\in F^+`$; thus $`1\le m\le n`$. For $`x,y\inℤ`$ put
```math
d_i(x,y)=u_{R_{j_i}}(y)-u_{R_{j_i}}(x),\quad S_i(d)=\sum_{k< i}d_k^2,\quad \Phi(d)=\sum_{i=1}^{m}d_i^3e^{-\beta S_i(d)},\qquad\beta\ge1.
```

*(i) $`|\Phi(d)|\le9`$.* Put $`\Phi_{m+1}=0`$ and $`\Phi_i=d_i^3+e^{-\beta d_i^2}\Phi_{i+1}`$; then $`\Phi(d)=\Phi_1`$. As $`|d_i|\le2`$ and
$`v\mapsto1-e^{-\beta v}`$ is concave on $`[0,4]`$,
$`|d_i|^3\le2d_i^2\le\frac8{1-e^{-4\beta}}(1-e^{-\beta d_i^2})\le9(1-e^{-\beta d_i^2})`$. So $`|\Phi_{i+1}|\le9`$ implies
$`|\Phi_i|\le9`$.

*(ii) Large steps fix the sign.* If $`|d_i|\ge c_1`$ and $`9e^{-\beta c_1^2}\le\frac12c_1^3`$, then
$`\mathrm{sgn}(d_i)\Phi_i\ge|d_i|^3-9e^{-\beta d_i^2}\ge\frac12|d_i|^3`$.

**Lemma 2.4** (weighted form of Hu, Lemma I.5.1). There are absolute constants $`\beta\ge1`$, $`c_0\in(0,1)`$, $`C_0`$ and, for each
$`a\in F^+`$, a set $`ℰ_a\subset E`$ such that
```math
\Phi(d(x,x+a))\ge c_0,\quad\Phi(d(x,x-a))\le-c_0\qquad(x\in E\setminusℰ_a),
```
```math
\sum_{a\in F^+}c_a\,P(ℰ_a)\le C_0\,D\,H(P).
```

*Proof.* Let $`c_1=\frac12m(\frac12)>0`$ and fix $`\beta\ge1`$ with $`9e^{-\beta c_1^2}\le\frac12c_1^3`$. Let
$`b_0=\frac12e^{-\beta/3}c_1^3`$, let $`k_1\ge1`$ be an integer with $`\sum_{\ell>k_1}2^{-3\ell}<\frac12b_0`$, and let
$`0<\varepsilon_0<\frac12\min\{c_1,m(2^{-k_1-1})\}`$. Define
```math
ℰ_a=\{x\in E:\ e_{j(a)+\ell}(x)>\varepsilon_0\text{ for some }0\le\ell\le k_1\text{ with }j(a)+\ell\le J\}.
```
Let $`x\in E\setminusℰ_a`$, $`\sigma\in\{1,-1\}`$, $`j=j(a)=j_i`$, $`v=a/2^j\in(\frac12,1]`$, $`d=d(x,x+\sigma a)`$.

* *Scale $`j`$.* As $`m`$ is odd and $`m(0)=0`$, $`|\sigma d_i-m(v)|\le2e_j(x)\le2\varepsilon_0<c_1`$, so
  $`\sigma d_i\ge m(\frac12)-c_1=c_1`$.
* *Coarser scales, $`k<i`$.* Put $`\ell=j_k-j\ge1`$; different $`k`$ have different $`\ell`$. By (2.7), $`|d_k|\le a/2^{j_k}\le2^{-\ell}`$. So
  $`S_i(d)\le\sum_{\ell\ge1}4^{-\ell}=\frac13`$, and by (ii) $`\sigma e^{-\beta S_i}\Phi_i\ge e^{-\beta/3}\cdot\frac12c_1^3=b_0`$.
* The terms $`d_k^3e^{-\beta S_k}`$ with $`\ell>k_1`$ add up to less than $`\frac12b_0`$ in absolute value. For $`1\le\ell\le k_1`$ we have
  $`a/2^{j_k}=2^{-\ell}v\in(2^{-k_1-1},1]`$ and $`|\sigma d_k-m(2^{-\ell}v)|\le2e_{j_k}(x)\le2\varepsilon_0`$, so
  $`\sigma d_k\ge m(2^{-k_1-1})-2\varepsilon_0>0`$ and these terms have the sign $`\sigma`$.

Since $`\Phi(d)=\sum_{k<i}d_k^3e^{-\beta S_k}+e^{-\beta S_i}\Phi_i`$, we get $`\sigma\Phi(d)\ge\frac12b_0=:c_0`$.

For the second claim, each set $`\{a:j(a)=s\}`$ lies in $`[2^{s-1},2^s]`$, so its $`c`$-mass is at most $`D`$. By the union bound,
Markov's inequality and Lemma 2.2,
```math
\sum_{a\in F^+}c_aP(ℰ_a)\le\sum_{\ell=0}^{k_1}\sum_{r=0}^JP(e_r(X)>\varepsilon_0)\!\!\sum_{a\in F^+:j(a)=r-\ell}\!\!c_a \le(k_1+1)D\,\varepsilon_0^{-2}\sum_{r=0}^J𝔼\,e_r(X)^2\le\frac{2e(k_1+1)}{\varepsilon_0^2}\,D\,H(P).\qquad\square
```

### 2.4 A cheap kernel close to Φ

From now on $`\beta`$ is the constant of Lemma 2.4, and constants may depend on it.

**Lemma 2.5** (Hu, Lemma I.6.1). There are absolute $`C_5,n_1`$ and a sequence $`\epsilon_n\to0`$ such that the following holds for
$`n\ge n_1`$, $`R:=64ℒ`$. Let $`E`$ be a finite set, $`1\le m\le n`$, $`u:E\to[-1,1]^m`$ any map, $`d=d(x,y)=u(y)-u(x)`$. There is a
real kernel $`\tilde\Phi`$ on $`E\times E`$ of cost at most $`B_n:=\exp(C_5\sqrt{ℒ}[\log(2+ℒ)]^{3/2})`$ with
$`|\tilde\Phi(x,y)-\Phi(d)|\le\epsilon_n`$ whenever $`\sum_id_i^2\le R`$.

*Proof.* We call $`\{(x,y):\sum d_i^2\le R\}`$ the ball. $`n_1`$ is chosen so that $`R`$ is as large as needed.

*Step 1: a polynomial in $`S_i`$.* Let $`\Lambda=\sum_{i=1}^{𝐍}\zeta'_i`$ with independent fair signs $`\zeta'_i`$ and
$`𝐍`$ an independent Poisson variable of mean $`\beta R/2`$. For $`0\le t\le R`$ write $`\cos\theta=1-2t/R`$. Then
$`𝔼\cos(\Lambda\theta)=𝔼(\cos\theta)^{𝐍}=e^{\frac{\beta R}2(\cos\theta-1)}=e^{-\beta t}`$, so
$`e^{-\beta t}=𝔼\,T_{|\Lambda|}(1-2t/R)`$ with Chebyshev polynomials $`T_k`$. Let
$`m_0=\lceil\sqrt{10\beta R\log R}\rceil`$ and $`P_0(t)=𝔼\big[T_{|\Lambda|}(1-2t/R)𝟏_{|\Lambda|\le m_0}\big]=\sum_{r=0}^{m_0}\kappa_rt^r`$.
As $`\cosh s-1\le s^2`$ for $`|s|\le1`$, $`𝔼\,e^{s\Lambda}\le e^{\beta Rs^2/2}`$; with $`s=m_0/(\beta R)\le1`$ this gives
```math
\sup_{0\le t\le R}|e^{-\beta t}-P_0(t)|\le P(|\Lambda|>m_0)\le2e^{-m_0^2/(2\beta R)}\le2R^{-5}\le R^{-4}.
```
The polynomial $`1-2t/R`$ has coefficient sum (in absolute value) at most $`3`$, and $`T_{k+1}(q)=2qT_k(q)-T_{k-1}(q)`$, so by induction
$`T_k(1-2t/R)`$ has coefficient sum at most $`7^k`$. Hence $`\sum_r|\kappa_r|\le7^{m_0}`$. On the ball $`S_i\in[0,R]`$ and
$`\sum|d_i|^3\le2\sum d_i^2\le2R`$, so $`|\Phi(d)-\sum_id_i^3P_0(S_i)|\le2R^{-3}`$.

*Step 2: the order $`k<i`$.* For $`1\le i,k\le m`$ the condition $`k<i`$ says that $`i-k`$ modulo $`2m`$ lies in $`\{1,\dots,m-1\}`$. Hence
$`𝟏_{k<i}=\sum_{\ell=0}^{2m-1}b_\ell\chi_\ell(i)\overline{\chi_\ell(k)}`$, $`\chi_\ell(k)=e^{2\pi i\ell k/2m}`$, with
$`|b_0|\le\frac12`$ and $`|b_\ell|\le\frac1{2m\sin(\pi\ell/2m)}\le\frac1{2\min(\ell,2m-\ell)}`$ for $`\ell\ne0`$. So
$`A_1:=\sum_\ell|b_\ell|\le2+\log m\le3ℒ\le R`$. Expanding every factor of $`S_i^r=\prod_{v=1}^r\big(\sum_k𝟏_{k<i}d_k^2\big)`$,
```math
\sum_id_i^3S_i^r=\sum_{\ell\in\{0,\dots,2m-1\}^r}\Big(\prod_{v}b_{\ell_v}\Big)\,Y_{3,\theta^{(\ell)}}\prod_{v=1}^rY_{2,\lambda^{(\ell_v)}},\qquad Y_{q,w}:=\sum_{k=1}^mw_kd_k^q,
```
with weights of modulus at most $`1`$. The absolute values of the coefficients add up to at most $`A_1^r`$.

*Step 3: each factor $`Y_{q,w}`$, $`q\in\{2,3\}`$, $`|w_k|\le1`$.* Splitting $`w`$ into positive and negative parts of its real and
imaginary parts, we may assume $`w_k\in[0,1]`$ at the price of a factor $`4`$ in cost and error. Let $`\zeta_1,\dots,\zeta_m`$ be independent,
$`|\zeta_k|\le2`$, $`𝔼\zeta_k=0`$, $`𝔼\zeta_k^q=w_k`$: for $`q=2`$ take $`\zeta_k=\pm\sqrt{w_k}`$ with probabilities $`\frac12`$; for $`q=3`$ take
$`\zeta_k=(w_k/2)^{1/3}\eta_k`$ with $`\eta_k=-1,2`$ with probabilities $`\frac23,\frac13`$ (then $`𝔼\eta_k=0`$, $`𝔼\eta_k^3=2`$). Let
$`Z_d=\sum_k\zeta_kd_k`$. Every mixed term in $`𝔼 Z_d^q`$, $`q\le3`$, contains a factor $`𝔼\zeta_k=0`$, so
$`𝔼 Z_d^q=Y_{q,w}`$. A centred variable bounded by $`2`$ has $`𝔼 e^{sY}\le\cosh2s\le e^{2s^2}`$, so on the ball
$`𝔼 e^{sZ_d}\le e^{2s^2R}`$ and $`P(|Z_d|>t)\le2e^{-t^2/8R}`$.

Fix a smooth $`4`$-periodic $`\psi_q`$ with $`\psi_q(s)=s^q`$ for $`|s|\le1`$ and $`|\psi_q|\le8`$; its Fourier coefficients have
$`\sum_k|\hat\psi_q(k)|\le C_\psi`$. Let $`U=R^2`$ and define on all of $`E\times E`$
```math
𝒴_{q,w}(x,y)=𝔼_\zeta\,U^q\psi_q(Z_d/U).
```
For fixed $`\zeta`$ and $`k`$, $`e^{i\pi kZ_d/2U}=e^{-\frac{i\pi k}{2U}\sum\zeta_lu_l(x)}\,e^{\frac{i\pi k}{2U}\sum\zeta_lu_l(y)}`$ has cost $`1`$, so
$`𝒴_{q,w}`$ has cost at most $`C_\psi U^q`$. On the ball
```math
|Y_{q,w}-𝒴_{q,w}|\le𝔼\big[(|Z_d|^q+8U^q)𝟏_{|Z_d|>U}\big]\le18U^qe^{-U^2/8R}+2q\int_U^\infty t^{q-1}e^{-t^2/8R}dt\le e^{-R^3/32}
```
for $`R`$ large, because $`U^2/R=R^3`$.

*Combination.* Let $`\tilde\Phi`$ be the real part of
$`\sum_r\kappa_r\sum_\ell(\prod b_{\ell_v})\,𝒴_{3,\theta^{(\ell)}}\prod_v𝒴_{2,\lambda^{(\ell_v)}}`$, where $`𝒴`$ includes the
four-way splitting. On the ball every $`|Y|\le2R`$ and every $`|𝒴|\le3R`$, so replacing the $`r+1\le m_0+1`$ factors one after another
changes each product by at most $`(m_0+1)(3R)^{m_0}4e^{-R^3/32}`$. Altogether
```math
|\tilde\Phi-\Phi(d)|\le\epsilon_n:=2R^{-3}+4(m_0+1)\,(21R^2)^{m_0}e^{-R^3/32}\to0,
```
since $`m_0\log R=O(\sqrt R(\log R)^{3/2})`$. The cost of $`\tilde\Phi`$ is at most
$`7^{m_0}\cdot4C_\psi R^6\,(4C_\psi R^4A_1+1)^{m_0}\le\exp(C(m_0+1)\log R)\le B_n`$. $`\square`$

### 2.5 The bilinear form

Apply Lemma 2.5 with $`u(x)=(u_{R_{j_1}}(x),\dots,u_{R_{j_m}}(x))`$, $`x\in E`$. Let
```math
I=\sum_{x,y\in E}𝒯(x,y)W(x,y)\Phi(d(x,y)),\qquad\tilde I=\sum_{x,y\in E}𝒯(x,y)W(x,y)\tilde\Phi(x,y).
```

*Upper bound for $`\tilde I`$.* $`W=f(x)f(y)G`$, so (2.3), Lemma 2.1 and Lemma 2.5 give
$`|\tilde I|\le2C_1ℒ\,B_n\,M.`$

*Lower bound for $`I`$.* By the definition of $`𝒯`$,
```math
I=\sum_{a\in F}c_a\,g(a),\qquad g(a)=\sum_{x\in E}\big[W(x,x+a)\Phi(d(x,x+a))-W(x,x-a)\Phi(d(x,x-a))\big].
```
For $`a\in F^-`$, $`|\Phi|\le9`$ and (2.6) give $`|g(a)|\le18\sqrt p`$. For $`a\in F^+`$ and $`x\notinℰ_a`$ the summand is at least
$`c_0W(x,x+a)`$ by Lemma 2.4 and $`W\ge0`$. For $`x\inℰ_a`$ it is at least
$`-18\sqrt pP(x)\ge c_0W(x,x+a)-19\sqrt p\,P(x)`$. With (2.5) and Lemma 2.4,
```math
I\ge\sqrt p\,\Big[\tfrac{c_0}2\Sigma^+-19C_0\,D\,H(P)-18\,\Sigma^-\Big].\qquad(2.10)
```

*Comparison.* $`|I-\tilde I|\le\sum_{a\in F}|c_a|\sum_{\sigma=\pm1}\sum_xW(x,x+\sigma a)\,|\Phi-\tilde\Phi|(x,x+\sigma a)`$, over $`x,x+\sigma a\in E`$. The part where
$`\sum_id_i^2\le R`$ is at most $`\epsilon_n\sqrt p`$ for each $`(a,\sigma)`$, by (2.6). On the rest $`|\Phi-\tilde\Phi|\le9+B_n`$ and
$`W(x,x+\sigma a)\le f(x)f(x+\sigma a)`$. Since $`\{j_1,\dots,j_m\}\subset\{0,\dots,J\}`$, Lemma 2.3 (with the integer $`\sigma a`$) gives
$`\sum_{x:\sum d_i^2>R}f(x)f(x+\sigma a)\le e^{-R/8}=(2n)^{-8}`$. As $`\sqrt p\ge1/n`$ and $`\Sigma^++\Sigma^-\le2\Sigma^+`$,
```math
|I-\tilde I|\le4\Sigma^+\sqrt p\,\big[\epsilon_n+n(9+B_n)(2n)^{-8}\big]\le\tfrac{c_0}{16}\sqrt p\,\Sigma^+\qquad(n\ge n_2).\qquad(2.11)
```

### 2.6 Choice of p and conclusion

$`X`$ is a function of $`(\xi_a)_{a\in F^+}`$, so
$`H(P)\le n\big(p\log\frac1p+(1-p)\log\frac1{1-p}\big)\le np\log\frac ep`$. Let
```math
c_*=\frac{c_0}{144},\qquad c_3=\min\Big\{1,\frac{c_0}{1140\,C_0}\Big\},\qquad p=\frac{c_3\,\Sigma^+}{M_*\,n\,ℒ}.
```
By (2.1), $`\frac13\le\Sigma^+/M_*\le\Sigma^+/M\le\sqrt{2n}`$, so $`\frac{c_3}{3nℒ}\le p\le\frac{\sqrt2}{\sqrt n\,ℒ}`$. For $`n\ge n_3`$
this lies in $`[n^{-2},\frac12]`$ and $`\log\frac ep\le3ℒ`$. By (2.2)
```math
19C_0D\,H(P)\le19C_0\cdot\tfrac52M_*\cdot np\cdot3ℒ=\tfrac{285}2C_0c_3\Sigma^+\le\tfrac{c_0}8\Sigma^+,\qquad18\Sigma^-\le\tfrac{c_0}8\Sigma^+ .
```
So (2.10) gives $`I\ge\frac{c_0}4\sqrt p\,\Sigma^+`$, and (2.11) gives $`\tilde I\ge\frac{c_0}8\sqrt p\,\Sigma^+`$. Together with the upper bound for
$`\tilde I`$, $`\sqrt p\,\Sigma^+\le\frac{16C_1}{c_0}ℒ B_nM`$. Squaring and inserting p,
```math
(\Sigma^+)^3\le C\,n\,M^2M_*\,ℒ^3B_n^2\le n\,M^2M_*\,\omega_C(n)\qquad(n\ge n_0).
```
For $`n<n_0`$, (2.1) gives $`(\Sigma^+)^3\le(2n)^{3/2}M^3\le\sqrt{8n_0}\;n\,M^2M_*`$, which is of the required form after enlarging $`C`$.
With Lemma 1 this proves Theorem 1. $`\square`$

## 3. Proof of Theorem 2 and the corollaries

**Upper bound in Theorem 2.** Let (0.1) hold with $`n=|F|\le d`$. By (0.1) and (1.1)
```math
\mu\log N\le\sum_{s=1}^N\frac{T(hs)}s=\sum_{a\in F}c_a\sum_{s=1}^N\frac{\sin(ahs)}s\le5\sum_{a\in F}c_a .
```
Theorem 1 with $`\Sigma^-=0`$, $`M\le1`$ gives $`\sum c_a\le n^{1/3}\omega_C(n)`$, so $`\mu\log N\le d^{1/3}\omega_C(d)`$ with a larger $`C`$.

*Equivalent form.* Let $`Y=\mu\log N\le n^{1/3}\omega_C(n)`$. If $`n\ge Y^3`$ there is nothing to prove. Otherwise $`2n\le2Y^3\le(2+Y)^4`$ (for $`Y\ge2`$ because
$`2Y^3\le Y^4`$, for $`Y<2`$ because $`2Y^3<16`$), so $`ℒ(n)\le4\Lambda`$, $`\omega_C(n)^3\le\exp(C'\sqrt\Lambda[\log(2+\Lambda)]^{3/2})`$, and
$`n\ge Y^3\omega_C(n)^{-3}`$ gives the claim.

**Lower bound in Theorem 2** (Bourgain; Kashin–Malykhin–Ryutin). Let $`K`$ be large, $`\lambda=\log K`$, $`k_0=\lceil160(\lambda+2)^2\rceil<K`$, and let
$`\xi_k`$, $`k_0<k\le K`$, be independent, $`P(\xi_k=1)=k_0/k=1-P(\xi_k=0)`$. Put
```math
T_1(x)=\sum_{k\le k_0}\frac{\sin kx}k+\frac1{k_0}\sum_{k_0< k\le K}\xi_k\sin kx=D_K(x)+V(x),\qquad V(x)=\frac1{k_0}\sum_{k_0< k\le K}\big(\xi_k-\tfrac{k_0}k\big)\sin kx .
```
For fixed $`x`$ the terms of $`V(x)`$ are independent, centred, bounded by $`1/k_0`$, and the sum of their variances is at most
$`\frac1{k_0}\sum_{k\le K}\frac1k\le\frac{1+\lambda}{k_0}`$. Bernstein's inequality gives
$`P(|V(x)|>\frac14)\le2\exp\big(-\frac{1/16}{2(1+\lambda+1/12)/k_0}\big)\le2\exp\big(-\frac{k_0}{32(\lambda+2)}\big)\le2e^{-10}K^{-5}`$. Also
$`|V'|\le\frac1{k_0}\sum_{k\le K}k\le K^2`$, so a grid of $`26K^2`$ equally spaced points on the circle shows that $`\sup|V|\le\frac12`$ with
probability at least $`\frac34`$. The number of frequencies is $`k_0+\sum\xi_k`$, and $`𝔼\sum\xi_k\le k_0(1+\lambda)`$; by Markov's inequality it is
at most $`k_0(3+2\lambda)\le C(1+\lambda)^3`$ with probability at least $`\frac12`$. Fix an outcome with both properties. By (1.1) $`|T_1|\le6`$. By (1.2), for
$`8\pi/K\le x\le1`$, $`T_1(x)\ge\frac{\pi-1}2-\frac18-\frac12>0.42`$. So $`T=T_1/6`$ satisfies (0.1) with $`\mu=0.07`$, $`h=8\pi/K`$,
$`N=\lfloor K/8\pi\rfloor`$, with nonnegative coefficients and at most $`C(1+\log K)^3`$ frequencies. Choosing $`K`$ as large as $`d`$ permits gives
$`S_+(d)\ge cd^{1/3}`$ for $`d\ge d_0`$. For $`d<d_0`$ use $`S_+(d)\ge S_+(1)\ge\sin(1)\log2`$ ($`T=\sin x`$, $`h=1`$, $`N=2`$). $`\square`$

**Corollary 3.** $`D_K`$ is odd, so $`T_2(x)=\frac12(Q(x)-Q(-x))=\sum\beta_a\sin ax`$ also satisfies $`|T_2-D_K|\le\frac12`$. As above, $`|T_2|\le6`$ and
$`T_2\ge0.42`$ on $`[8\pi/K,1]`$. For $`K\ge K_0`$ apply Theorem 2 to $`T_2/6`$ with $`\mu=0.07`$, $`N=\lfloor K/8\pi\rfloor`$. For $`2\le K<K_0`$ the claim says only
$`n\ge c'`$, and $`n\ge1`$: since $`D_K`$ is odd, a constant is at distance at least $`\max D_K\ge D_K(1)>\frac12`$ from it. For $`K\ge5`$ this follows from
(1.2). For $`K=2,3,4`$ the values are $`1.29\ldots`$, $`1.34\ldots`$ and $`1.15\ldots`$. $`\square`$

**Corollary 4.** Let $`\lambda=n^{1/3}\omega_C(n)`$. The set
$`𝒞=\{(\int\sin(2\pi at)d\nu(t))_{a\in F}:\|\nu\|\le\lambda\}\subsetℝ^F`$ is convex, symmetric and compact (weak-$`*`$ compactness). If it did not
meet $`\{y:y_a\ge1\ \forall a\}`$, a vector $`c\inℝ^F`$ would separate strictly:
$`\max_{𝒞}\langle c,\cdot\rangle<\inf_{y\ge1}\langle c,y\rangle`$. The infimum is finite, so $`c\ge0`$ and it equals $`\sum c_a`$; the maximum equals
$`\lambda\max_t|\sum c_a\sin2\pi at|`$. This contradicts Theorem 1. $`\square`$

**Corollary 5.** *Grid and circle.* Let $`T_0(t)=\sum_{a\in F}c_a\sin2\pi at`$, so $`T(s)=T_0(s/N')`$ and $`T_0`$ has frequencies in
$`[-N'/4,N'/4]`$. For real $`D>0`$ let $`K_D(t)=\sum_{k\inℤ}(1-|k|/D)_+e^{2\pi ikt}`$. By Poisson summation
$`K_D(t)=\sum_{m\inℤ}D\big(\frac{\sin\pi D(t+m)}{\pi D(t+m)}\big)^2\ge0`$. If $`D\le N'`$, then $`\frac1{N'}\sum_{s=0}^{N'-1}K_D(t-s/N')=1`$, because
only the frequency $`k=0`$ survives. Let $`D_1=N'/4`$, $`D_2=3N'/4`$ and $`V=\frac{D_2K_{D_2}-D_1K_{D_1}}{D_2-D_1}`$. Then $`\hat V(k)=1`$ for
$`|k|\le N'/4`$, $`\hat V(k)=0`$ for $`|k|\ge3N'/4`$, and $`\frac1{N'}\sum_s|V(t-s/N')|\le\frac{D_2+D_1}{D_2-D_1}=2`$. We have
```math
\frac1{N'}\sum_{s=0}^{N'-1}T_0(s/N')V(t-s/N')=\sum_k\hat V(k)e^{2\pi ikt}\sum_{l\inℤ}\hat T_0(k+lN')=T_0(t),
```
since $`\hat V(k)\ne0`$ forces $`|k|<3N'/4`$, hence $`|k+lN'|>N'/4`$ for $`l\ne0`$. So $`\sup|T_0|\le2\max_s|T(s)|\le2`$.

*Conclusion.* $`T_0/2`$, written in the variable $`x=2\pi t`$, satisfies (0.1) with margin $`\mu/2`$, $`h=2\pi/N'`$ and $`N=\lfloor N'/4\rfloor\ge2`$. For
$`N'\ge8`$ we have $`\lfloor N'/4\rfloor\ge N'^{1/4}`$, so Theorem 2 gives the bound for $`|F|`$ with $`Y`$ replaced by $`\frac\mu8\log N'`$, and the constants
absorb the change. The eigenvalues of $`B`$ are $`N'\hat T_0(k)`$, which are nonzero exactly at the $`2|F|`$ distinct residues $`\pm a`$, $`a\in F`$
($`0<a<N'/2`$), so $`\mathrm{rank}\,B=2|F|`$. $`\square`$

## 4. Where signs are used

The functional of Section 2.5 is $`\sum_ac_ag(a)`$ with $`g(a)=\int\sin(2\pi at)d\nu(t)`$ for one measure $`\nu`$. The proof gives
$`c\sqrt p\le g(a)`$ for most $`a\in F^+`$ and $`|g(a)|\le18\sqrt p`$ for all $`a`$, but no asymptotic formula for $`g(a)`$. If the negative coefficients have
total mass comparable with $`\Sigma^+`$, they can cancel the main term. This is why the proof assumes $`\Sigma^-\le c_*\Sigma^+`$, and why the factor
$`M+\Sigma^-`$ appears (it enters through (2.2)). For arbitrary signs we know only $`\sum c_a\le\sqrt{2n}M`$. Up to constants, the question how large
$`|\sum c_a|/M`$ can be for real $`c_a`$ is a problem of Harald Bohr (1951) on the largest partial coefficient sum $`\varphi(N)`$ of an $`N`$-term exponential
polynomial with sup norm at most $`1`$; the known bounds are $`N^{1/3}\ll\varphi(N)\le\sqrt N`$, the lower one due to Bourgain (1983) (see Hu's preprint, Part I, p. 3).

## 5. What this does and does not settle

**Settled.** For approximants of $`\Delta_n`$ of the form (0.1) (Toeplitz, bounded on the whole line, nonnegative sine coefficients) the number of
frequencies is $`((1-2\varepsilon)\log n)^{3-o(1)}`$ at least, uniformly in $`\varepsilon<\frac12`$, and $`O(\log^3n)`$ is attained for the fixed value
$`\varepsilon=0.465`$ of Section 3. Precisely: if an approximant of the form (0.1) with $`|F|\le d'`$ is inserted in the reduction of Section 6
($`\mathrm{rank}_\varepsilon(\Delta_n)\le d-1\Rightarrow S(d)\ge2\frac{1-2\varepsilon}{1+2\varepsilon}\log n`$, with $`d-1\ge2d'+1`$, $`1-2\varepsilon=\mu`$ and
$`n\le N`$), the resulting lower bound for $`S(d)`$ is at most $`2\mu\log N\le2d'^{1/3}\omega_C(d')\le d^{1/3}\omega_{C'}(d)`$. So approximants of the form (0.1) with $`O(d)`$ frequencies
(the random construction of Section 3 is of this form) cannot give $`S(d)\ge d^{1/3+\eta}`$ for any fixed $`\eta>0`$ and all
large $`d`$ through this reduction, whatever the frequencies and weights. A better exponent needs other approximants: with negative sine coefficients, or
bounded only on the range the matrix sees, or not Toeplitz, or with a rank much smaller than the number of frequencies (frequencies that differ by
a multiple of $`2\pi/h`$ coincide on the grid $`hℤ`$, so the rank can be smaller).

**Not settled.**

1. The order of $`S(d)`$. The known bounds $`\frac1{10}d^{1/3}\le S(d)\le\pi\sqrt d+5`$ are not improved. By the reduction an upper bound
   for $`S(d)`$ needs a lower bound for $`\mathrm{rank}_\varepsilon(\Delta_n)`$ over *all* matrices, uniformly in $`\varepsilon<\frac12`$. The best
   such bound remains of order $`((1-2\varepsilon)\log n)^2`$.
2. Toeplitz approximants with arbitrary signs (the problem of Bohr mentioned in Section 4), hence the full conjecture of Kashin, Malykhin and Ryutin.
3. Toeplitz matrices bounded by $`1`$ only on the range $`|i-j|<n`$ that the matrix sees. Condition (0.1) asks for $`|T|\le1`$ on $`ℝ`$; Corollary 5
   covers the circulant case with frequencies at most a quarter of the size. On an integer grid the sign condition needs such a restriction to mean
   anything: $`-\sin(as)=\sin((2\pi-a)s)`$ for integers $`s`$, so with unrestricted frequencies the grid version contains the signed problem (item 2).
4. The factor $`\omega_C`$, which is subpolynomial but not logarithmic.

**Checks made.** Every step of Hu's Part I that is used here was derived again while writing this file; the differences are the weights $`c_a`$, the
set $`F^-`$, the choice of p, and explicit handling of constants. Numerical tests of Lemmas 2.2 and 2.3, of the bounds
(2.5) and (2.6) and of the inequality $`\sup|T_0|\le2\max_s|T(s)|`$ in Corollary 5 on small examples were sanity checks; they are not part of the proof.

## 6. Sources

* X. Hu, *Power Improvements: Maxima of Sine Sums, the Circle and Divisor Problems, and Point-to-Point Geodesic Counting on Translation Surfaces*,
  arXiv:2612.02554v3 (23 December 2026), Part I, pp. 3–26. Read in full (Part I). Unrefereed preprint, AI-assisted with a human author who states that he
  has examined Part I in detail and takes responsibility. No formal proof or independent check found. Theorem I.1.1, verbatim: "There exist absolute constants
  $`c,C>0`$ such that, for every positive integer $`N`$, $`m_{\sin}(N)\ge cN^{2/3}\exp(-C\sqrt L\,[\log(2+L)]^{3/2})`$", with $`L=\log(2N)`$.
* B. S. Kashin, Yu. V. Malykhin, K. S. Ryutin, *Kolmogorov Width and Approximate Rank*, Proc. Steklov Inst. Math. 303 (2018), 140–153 (refereed). Read:
  Sections 1–5. Section 5, verbatim: "We conjecture that in this case a good approximation is impossible in principle, i.e., the width
  $`d^T_n(\widetilde B^N_1,\ell^N_\infty)`$ does not tend to zero if $`n=o(\log^3N)`$." (Notation restored from a text extraction of the authors' PDF.)
* N. Alon, T. Lee, A. Shraibman, S. Vempala, *The approximate rank of a matrix and its algorithmic applications*, STOC 2013, 675–684 (refereed), end of
  Section 2: the bounds $`\Omega(\log^2n)`$ and $`O(\log^3n/\varepsilon^2)`$ for the triangular matrix.
* J. Bourgain, *Sur les sommes de sinus*, Publ. Math. Orsay 83-01 (1983), exposé 3: not read by us directly; used only through the quotation on the
  problem sheet of P024 and through Hu's introduction. Nothing in the proofs depends on it.
* The reduction used in Section 5: if a matrix $`A`$ of rank at most $`d-1`$ satisfies $`|A_{ij}-𝟏_{i\le j}|\le\varepsilon<\frac12`$ for $`1\le i,j\le n`$, then
  $`S(d)\ge2\frac{1-2\varepsilon}{1+2\varepsilon}\log n`$. Proof: the rows of $`(2A-J)/(1+2\varepsilon)`$, $`J`$ the all-ones matrix, lie in the unit ball of a subspace of
  $`\ell_\infty^n`$ of dimension at most $`d`$, and the coordinate $`j`$ separates the first $`j`$ rows from the others by $`2(1-2\varepsilon)/(1+2\varepsilon)`$. The two-sided
  relation $`T(d-1)\le S(d)\le4T(d+1)`$ is on the problem sheet of P024.
