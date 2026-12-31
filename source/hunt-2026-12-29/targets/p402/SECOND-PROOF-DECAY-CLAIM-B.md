*Written on 30 December 2026 by the AI agent that wrote `SECOND-PROOF-DECAY.md`: another proof of Claim B there, without oscillatory integrals. The coordinating AI agent read it and found no gap. Another AI agent, who had no part in writing the text, audited it together with `SECOND-PROOF-DECAY.md` on 31 December 2026 (`AUDIT-SECOND-PROOF-DECAY.md`; verdict: proof VALID, statement VALID WITH MINOR FIXES). Corrected on 31 December 2026 after the audit (`AUDIT-SECOND-PROOF-DECAY.md`): the constant C in the statement depends on μ, too; it is said for which groups Lemma 6.3 of the main file is used; a reference to O. Khalil was added. sha256 of the audited version: 1ae023b97ff9b2212ee205484596f5ce36aeb20cf11829e39c78df3ee8dd5bc3. No human has checked it. sha256 of the original file: f63a2d855a3de2c7ca681a6a9d4ba9834e8144b6434c72366c448a000a38985f.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. Apart from the corrections after the audit the content is unchanged.*

# A second proof of Claim B (exponent (δ−1)/(δ+7), without oscillatory integrals)

This file supplements `SECOND-PROOF-DECAY.md` (called the main file below) and is not needed there. Notation, normalisation (1.6) and Lemmas 1.1-1.5 are those of
the main file, Section 1; the chain lemma is Lemma 6.3 there (with (6.2), (6.3)); it is proved in the main file, 6.4, for every $`\Gamma`$ as in Section 0 there: the proof uses only Section 1 and (6.2), (6.3), not the assumption (6.1) made in 6.3-6.7.

**Statement.** Let $`1<\delta<2`$ and let $`\Gamma`$ be convex cocompact with $`\delta_\Gamma=\delta`$, $`\infty\notin\Lambda`$. Then the left side of (0.1) is at most
$`C\,T^{-(\delta-1)/(\delta+7)}(\log(2+T))^{1/4}`$, with $`C`$ depending on $`\Gamma,\mu,U,c_1`$ only.

**Idea.** The phase of the decomposed integral is $`N\,\mathrm{Re}(\beta_{xx'}u)`$, where $`u`$ is the (blown up) position in the limit set and
$`\beta_{xx'}`$ the derivative of $`\gamma_x\gamma_{x'}`$. For most $`x`$ the numbers $`\beta_{xx'}`$ have $`L^2`$-dimension $`\delta`$, and
$`\delta+\delta>2`$ implies decay. (O. Khalil, arXiv:2404.09424v2, Section 1.1, describes this strategy in $`ℝ^d`$ for measures of dimension greater than $`d/2`$.)

Let $`1<\delta<2`$. Let $`N`$ be large and put
```math
\tau=N^{-1},\qquad\sigma=N^{-(1+\delta)/2}\le\tau,\qquad T=N^{(7+\delta)/2},\qquad\text{so that }T\tau^2\sigma=N,\quad T\tau^2\sigma^2=N\sigma=N^{-(\delta-1)/2}.\qquad\text{(S1)}
```
We use Lemma 6.3 with $`m=2`$ and write $`(x,x')`$ for $`(x_1,x_2)`$. For $`y\in Y`$ let $`G_y`$ be the set of $`(x,x')\in X^2`$ for which
$`((x,x'),y)`$ is active. For $`(x,x')\in G_y`$ put $`p=\gamma_{x'}y\ (=P_1)`$ and
```math
\beta_{xx'}=\beta_{xx'y}=\tau^{-2}\,h(\gamma_xp)\,\gamma_x'(p)\,\gamma_{x'}'(y).\qquad\text{(S2)}
```
By (6.3)
```math
|y-w_{x'}|\ge\varepsilon_0,\quad|p-w_x|\ge\varepsilon_0,\quad|p-x'|<2\tau,\quad C^{-1}\le|\beta_{xx'}|\le C_4 .\qquad\text{(S3)}
```
Let $`\nu_y`$ be the image of $`\sigma^{-\delta}\pi_y\mu`$ under $`z\mapsto(z-y)/\sigma`$. By Lemma 1.2, $`\nu_y`$ is a measure on the closed ball
$`\bar B(0,2)`$ with
```math
\nu_y(B(u,r))\le Cr^\delta\quad(u\inℂ,\ r>0),\qquad\nu_y(ℂ)\le C.\qquad\text{(S4)}
```
For a finite measure $`\nu`$ on $`ℂ`$ put $`\hat\nu(\xi)=\int e^{i\,\mathrm{Re}(\xi u)}d\nu(u)`$, $`\xi\inℂ`$. Since
$`T h(P_0)(\gamma_x\gamma_{x'})'(y)(z-y)=N\beta_{xx'}(z-y)/\sigma`$, Lemma 6.3 and (S1) give
```math
\Big|\int e^{iT\varphi}g\,d\mu\Big|\le C\tau^{2\delta}\sigma^\delta\sum_{y\in Y}\sum_{(x,x')\in G_y}|\hat\nu_y(N\beta_{xx'y})|+CN^{-(\delta-1)/2}.\qquad\text{(S5)}
```

**Proposition S1.** For every $`y\in Y`$,
$`\displaystyle\sum_{(x,x')\in G_y}|\hat\nu_y(N\beta_{xx'y})|^2\le C\,\tau^{-2\delta}\,N^{1-\delta}(\log N)^{1/2}.`$

*Proposition S1 implies the statement.* By Cauchy-Schwarz and $`\#G_y\le\#X^2\le C\tau^{-2\delta}`$, the inner sum in (S5) is at most
$`C\tau^{-2\delta}N^{-(\delta-1)/2}(\log N)^{1/4}`$. Since $`\#Y\le C\sigma^{-\delta}`$, (S5) gives
$`|\int e^{iT\varphi}g\,d\mu|\le CN^{-(\delta-1)/2}(\log N)^{1/4}`$, and $`N=T^{2/(7+\delta)}`$. This holds for all $`T\ge T_0(\Gamma,\mu,U,c_1)`$; for
$`1\le T\le T_0`$ the integral is bounded by $`c_1\mu(\Lambda)`$. $`\square`$

The heart of the matter is the following estimate, which says that for most $`x`$ the numbers $`\beta_{xx'}`$ ($`x'`$ varying) are as spread
out as a set of dimension $`\delta`$ in the plane.

**Lemma S2 (energy).** For $`y\in Y`$ and $`N^{-1}\le s\le1`$,
```math
\#\{(x,x',x'')\in X^3:\ (x,x'),(x,x'')\in G_y,\ |\beta_{xx'}-\beta_{xx''}|\le s\}\le C\,\tau^{-3\delta}s^\delta\log(2/s).
```

*Proof.* Let $`N`$ be large. Only points $`x',x''`$ of $`X^y=\{x'\in X:\rho_{x'}(y)\ne0\}`$ occur in the triples; for these
$`|\gamma_{x'}y-x'|<2\tau`$ and $`C^{-1}\tau\le|\gamma_{x'}'(y)|\le C\tau`$. Fix $`x',x''\in X^y`$ and put $`p=\gamma_{x'}y`$, $`q=\gamma_{x''}y`$, $`\varrho=|p-q|`$; suppose $`\varrho>0`$. Let $`x`$ be such that the triple is counted.
By (1.1), $`\gamma_x'(p)/\gamma_x'(q)=\big(\frac{q-w_x}{p-w_x}\big)^2`$, so
```math
\frac{\beta_{xx'}}{\beta_{xx''}}=\frac{h(\gamma_xp)}{h(\gamma_xq)}\Big(\frac{q-w_x}{p-w_x}\Big)^2\omega^{-2},\qquad \omega^2:=\frac{\gamma_{x''}'(y)}{\gamma_{x'}'(y)} .
```
Here $`\omega`$ **does not depend on** $`x`$, and $`C^{-1}\le|\omega|\le C`$ by (6.3). By (S3) the left side is $`1+O(s)`$. By (1.2) and (S3),
$`|\gamma_xp-\gamma_xq|\le C\tau\varrho`$, so by (6.2) and $`|h(\gamma_xp)|,|h(\gamma_xq)|\ge1/c_1`$ the quotient of the values of $`h`$ is
$`1+O(\tau\varrho)`$. Hence $`v=\frac{q-w_x}{\omega(p-w_x)}`$ satisfies $`|v^2-1|\le C(s+\tau\varrho)`$. Since
$`\max(|v-1|,|v+1|)\ge1`$, we get $`\min(|v-1|,|v+1|)\le C(s+\tau\varrho)`$, i.e. for a suitable sign
```math
1+\frac{q-p}{p-w_x}=\frac{q-w_x}{p-w_x}=\pm\omega+O(s+\tau\varrho),\qquad\text{so}\qquad \frac1{p-w_x}=\frac{\pm\omega-1}{q-p}+O\Big(\frac s\varrho+\tau\Big).
```
If $`x_1,x_2`$ are two such $`x`$ with the same sign, then
$`|w_{x_1}-w_{x_2}|=|p-w_{x_1}||p-w_{x_2}|\big|\frac1{p-w_{x_1}}-\frac1{p-w_{x_2}}\big|\le C(\frac s\varrho+\tau)`$. So the points $`w_x`$ lie in two sets of
diameter $`\le C(\frac s\varrho+\tau)`$, and by Lemma 1.3 the number of $`x`$ is at most $`C\tau^{-\delta}(\frac s\varrho+\tau)^\delta`$. It is also at
most $`\#X\le C\tau^{-\delta}`$. So for given $`(x',x'')`$ (also if $`\varrho=0`$) the number of $`x`$ is at most
```math
C\tau^{-\delta}\big(\min(1,s/\varrho)^\delta+\tau^\delta\big),\qquad \varrho=|\gamma_{x'}y-\gamma_{x''}y| .
```
Now fix $`x'\in X^y`$. As $`|\gamma_{x'}y-x'|<2\tau`$ and $`|\gamma_{x''}y-x''|<2\tau`$, for $`t\ge\tau`$ the number of $`x''\in X^y`$ with
$`\varrho\le t`$ is at most $`\#\{x''\in X:|x'-x''|\le t+4\tau\}\le C(t/\tau)^\delta`$ by Lemma 1.3. Summing $`\min(1,s/\varrho)^\delta`$ over the $`x''`$ with
$`\varrho\le s`$ (recall $`s\ge\tau`$) and over the dyadic ranges $`2^js<\varrho\le2^{j+1}s`$, $`0\le j\le C\log(2/s)`$, we get
```math
\sum_{x''}\min(1,s/\varrho)^\delta\le C(s/\tau)^\delta+\sum_jC\,2^{-j\delta}(2^{j+1}s/\tau)^\delta\le C\tau^{-\delta}s^\delta\log(2/s),
```
while $`\sum_{x''}\tau^\delta\le C\le C\tau^{-\delta}s^\delta`$. Multiplying by $`C\tau^{-\delta}`$ and summing over the at most $`C\tau^{-\delta}`$ points
$`x'`$ proves the lemma. $`\square`$

*Proof of Proposition S1.* Fix $`y`$, write $`\nu=\nu_y`$ and $`X_x=\{x':(x,x')\in G_y\}`$.

*Step 1.* Let $`\psi\in C_c^\infty(ℂ)`$, $`\psi=1`$ on $`\bar B(0,2)`$. As $`\nu=\psi\nu`$, $`\hat\nu=(2\pi)^{-2}\hat\psi*\hat\nu`$ with a Schwartz
function $`\hat\psi`$, and by Cauchy-Schwarz $`|\hat\nu(\xi)|^2\le C\int(1+|\xi-\eta|)^{-10}|\hat\nu(\eta)|^2d\eta`$. Hence
```math
\sum_{x'\in X_x}|\hat\nu(N\beta_{xx'})|^2\le C\int_{ℂ}|\hat\nu(\eta)|^2K_x(\eta)\,d\eta,\qquad K_x(\eta)=\sum_{x'\in X_x}(1+|N\beta_{xx'}-\eta|)^{-10}.
```
If $`|\eta|>2C_4N`$, then $`|N\beta_{xx'}-\eta|\ge|\eta|/2`$ and $`K_x(\eta)\le C\,\#X\,|\eta|^{-10}`$; this part of the integral is
$`\le C\,\#X\,N^{-8}`$. On $`|\eta|\le2C_4N`$ we use Cauchy-Schwarz:
```math
\sum_{x'\in X_x}|\hat\nu(N\beta_{xx'})|^2\le C\Big(\int_{|\eta|\le2C_4N}|\hat\nu|^4d\eta\Big)^{1/2}\Big(\int K_x^2d\eta\Big)^{1/2}+C\,\#X\,N^{-8}.\qquad\text{(S6)}
```

*Step 2.* By (S4),
```math
\int_{|\eta|\le2C_4N}|\hat\nu|^4d\eta\le C\int|\hat\nu(\eta)|^2e^{-|\eta|^2/N^2}d\eta=C\pi N^2\iint e^{-N^2|u-u'|^2/4}d\nu(u)d\nu(u')\le CN^{2-\delta},\qquad\text{(S7)}
```
since $`\int e^{-N^2|u-u'|^2/4}d\nu(u')\le\sum_{j\ge0}e^{-j^2/4}\nu(B(u,(j+1)/N))\le CN^{-\delta}`$.

*Step 3.* From $`\int(1+|A-\eta|)^{-10}(1+|B-\eta|)^{-10}d\eta\le C(1+|A-B|)^{-10}`$ we get
$`\int K_x^2\le C\sum_{x',x''\in X_x}(1+N|\beta_{xx'}-\beta_{xx''}|)^{-10}`$. Splitting according to $`N|\beta_{xx'}-\beta_{xx''}|\le1`$ ($`j=0`$) or
$`\in(2^{j-1},2^j]`$ ($`j\ge1`$) and using Lemma S2 with $`s=2^j/N`$ for $`1\le2^j\le N`$, and the trivial bound $`(\#X)^3`$ for the triples with $`N|\beta_{xx'}-\beta_{xx''}|>N/2`$,
```math
\sum_{x\in X}\int K_x^2d\eta\le C\sum_{j\ge0}2^{-10j}\tau^{-3\delta}(2^j/N)^\delta\log(2N)+C\tau^{-3\delta}N^{-10}\le C\tau^{-3\delta}N^{-\delta}\log N.\qquad\text{(S8)}
```

*Step 4.* Sum (S6) over $`x\in X`$, and use $`\sum_x(\int K_x^2)^{1/2}\le(\#X)^{1/2}(\sum_x\int K_x^2)^{1/2}`$, (S7), (S8):
```math
\sum_{(x,x')\in G_y}|\hat\nu(N\beta_{xx'})|^2\le CN^{1-\delta/2}\,\tau^{-\delta/2}\,\tau^{-3\delta/2}N^{-\delta/2}(\log N)^{1/2}+C\tau^{-2\delta}N^{-8} \le C\tau^{-2\delta}N^{1-\delta}(\log N)^{1/2}.\qquad\square
```

*Remark.* $`\delta>1`$ is used in the choice of scales (S1) ($`\sigma\le\tau`$, and the error $`N^{-(\delta-1)/2}`$ is small) and at the end, where
$`N^{1-\delta}`$ is small. $`N`$ is a real parameter. All implied constants depend on $`\Gamma,\mu,U,c_1`$, all exponents only on $`\delta`$. No attempt was made to optimise the exponent.
