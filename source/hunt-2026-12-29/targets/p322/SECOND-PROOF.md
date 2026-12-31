*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the two statements and the theorem (G), which is the theorem of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`. It did not see the note, the paper or the reports in this folder. Another AI agent, who had no part in writing the text, audited it on 31 December 2026 (`AUDIT-SECOND-PROOF.md`; verdict: VALID). Corrected on 31 December 2026 after the audit (`AUDIT-SECOND-PROOF.md`): it is said where (G) comes from and where each part of it is used (Sections 0 and 9), the remark on the edges in Section 6 and a step in Section 8.3 were made more exact, and Section 9 now treats the energies |E<sub>0</sub>| ≥ 2+|λ|, too. The verdict assumes the theorem (G). sha256 of the audited version: bba40783132d3b702127c908045444a99281f749ffe8b33d57222534278fd512. sha256 of the original file: 77d9185b6110b1be952279403e3533e2db5afe232dec11530d57300fab0f1e54. The proofs are unrefereed and have not been checked by a human.*

*Display version of 31 December 2026: the formulas are written in the form that GitHub shows without damage. Apart from the corrections after the audit the content is unchanged.*

# Two eigenvalues in a short interval, and Poisson statistics, for the one-dimensional Bernoulli-Anderson model at small coupling

Blind proof from the statement alone. 30 December 2026.

## Verdicts

* **(1) two-eigenvalue estimate: RECONSTRUCTED**, for **all** intervals $`I\subsetℝ`$ with $`0<|I|<1/2`$, the edges $`\pm(2+|\lambda|)`$ included, with $`\beta=1/2`$ and even without the factor $`|\Omega|`$ in the second term (Theorem 1).
* **(2) Poisson statistics: RECONSTRUCTED**, for every $`0<|\lambda|\le\lambda_0`$ and every $`E_0`$ in the open interval $`(-2-|\lambda|,2+|\lambda|)`$, so that $`\lambda_1(\gamma)=\lambda_0`$ is admissible for every $`\gamma\in(0,2)`$ (Theorem 2). arXiv:2610.21268 is not used and was not opened.

Both theorems are proved *given* the theorem (G) below; everything else is proved here or is standard textbook material.

## 0. Setting and results

**Model.** $`(Hu)_j=u_{j+1}+u_{j-1}+\lambda V_ju_j`$ on $`\ell^2(ℤ)`$, $`\lambda\ne0`$ real, $`V_j`$ independent, $`V_j=\pm1`$ with probability $`\frac12`$ each. For a box $`\Omega`$ (a finite interval of $`ℤ`$ with $`|\Omega|`$ sites) $`H_\Omega`$ is the restriction with zero boundary conditions. $`N(E)`$ is the integrated density of states. $`𝕋=ℝ/\piℤ`$ is the space of directions, $`A_v(z)=\begin{pmatrix}z-\lambda v&-1\\1&0\end{pmatrix}`$ for $`v=\pm1`$, $`A_\pm=A_{\pm1}`$, and $`\nu_E`$ is the probability measure on $`𝕋`$ with $`\nu_E=\frac12A_+(E)_*\nu_E+\frac12A_-(E)_*\nu_E`$. Let $`\Sigma=[-2-|\lambda|,2+|\lambda|]`$.

**(G) (given; contained in Theorems 1 and 3 of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`).** $`\nu_E`$ exists, is unique and has no atoms (this is used only for $`0<|\lambda|\le\lambda_0`$ and $`E\in\Sigma`$). There are absolute constants $`\lambda_0\in(0,1/2)`$ and $`C_*`$ such that for $`0<|\lambda|\le\lambda_0`$ and $`E\in\Sigma`$ the measure $`\nu_E`$ has a density $`f_E`$ with respect to $`d\theta`$ and $`\|f_E\|_{L^2},\|f_E\|_{L^4}\le|\lambda|^{-C_*}`$; moreover $`N\in C^1(ℝ)`$.

**Asked for.** (1) For $`0<|\lambda|\le\lambda_0`$ there are $`C`$ and $`\beta>0`$ depending on $`\lambda`$ such that $`𝐏(H_\Omega\text{ has at least two eigenvalues in }I)\le C|\Omega|^2|I|^2+C|\Omega|\log^2(|\Omega|+1/|I|)\,|I|^{1+\beta}`$ for all boxes $`\Omega`$ and all intervals $`I\subsetℝ`$ with $`0<|I|<1/2`$. (2) For every $`\gamma\in(0,2)`$ there is $`\lambda_1(\gamma)>0`$ such that for $`0<|\lambda|<\lambda_1(\gamma)`$ and $`E_0\in[-2+\gamma,2-\gamma]`$ we have $`N'(E_0)>0`$ and Poisson statistics at $`E_0`$, as in Theorem 2(b).

**Theorem 1.** Let $`0<|\lambda|\le\lambda_0`$. There is $`C=C(\lambda)`$ such that for every box $`\Omega`$ and every interval $`I\subsetℝ`$ with $`0<|I|<1/2`$
```math
𝐏\big(H_\Omega\text{ has at least two eigenvalues in }I\big)\ \le\ C\,|\Omega|^2|I|^2+C\,\log^2(1/|I|)\,|I|^{3/2}.
```
As $`|\Omega|\ge1`$ and $`\log(1/|I|)\le\log(|\Omega|+1/|I|)`$, this contains the estimate asked for, with $`\beta=1/2`$, for all intervals of the real line; in particular it contains the version for $`I\subset[-2+\gamma,2-\gamma]`$.

**Theorem 2.** Let $`0<|\lambda|\le\lambda_0`$ and $`|E_0|<2+|\lambda|`$. Then

(a) $`f_{E_0}>0`$ almost everywhere on $`𝕋`$, and $`N'(E_0)>0`$;

(b) if $`E_{1,n}<\dots<E_{n,n}`$ are the eigenvalues of $`H`$ on $`\{1,\dots,n\}`$, then $`\xi_n=\sum_j\delta_{n(E_{j,n}-E_0)}`$ converges in law (as a random measure, in the vague topology), as $`n\to\infty`$, to the Poisson process on $`ℝ`$ with intensity $`N'(E_0)\,dx`$.

**Idea.** Let $`\theta^L_j(E)`$, $`\theta^R_j(E)`$ be the directions at the bond $`(j,j+1)`$ of the solutions satisfying the left, respectively the right, boundary condition. They move monotonically in $`E`$, in opposite senses. If $`H_\Omega`$ has two eigenvalues in $`I`$, then *for every* $`j`$ one of the two directions moves by at least $`\pi/2`$ (half of the circle $`𝕋`$) while $`E`$ runs through $`I`$. At the left end of the box it is the right direction that moves, at the right end it is the left direction. At the first $`j`$ at which the left direction moves, two events occur which concern disjoint parts of the potential (up to one site), and each of them has a probability of the size of a one-eigenvalue (Wegner) estimate. This replaces the usual use of a density of the site law.

## 1. Conventions and elementary facts

**1.1.** $`V`$ and $`-V`$ have the same law, so we assume $`\lambda>0`$. $`C,c,K,\dots`$ denote positive constants which depend only on $`\lambda`$ (through $`\lambda`$, $`\lambda_0`$, $`C_*`$ and $`\max N'`$), never on boxes, sites, intervals or energies; they may change from line to line. For an interval $`\Lambda\subsetℤ`$ (finite, half-infinite or $`ℤ`$) let $`H_\Lambda`$ be the restriction with zero boundary conditions and $`G_\Lambda(i,j;z)=\langle\delta_i,(H_\Lambda-z)^{-1}\delta_j\rangle`$, $`G=G_{ℤ}`$. We have $`\mathrm{spec}\,H_\Lambda\subset\Sigma`$, and $`\mathrm{spec}\,H_\Lambda\subset(-2-\lambda,2+\lambda)`$ if $`\Lambda`$ is finite, because the adjacency matrix of a finite path has norm $`<2`$. By translation invariance of the law every box may be taken to be $`[1,n]=\{1,\dots,n\}`$.

**1.2. Transfer matrices.** $`A_j(z)=A_{V_j}(z)`$. For a sequence $`u`$ put $`𝐮_j=(u_{j+1},u_j)^T`$. The equation $`u_{j+1}+u_{j-1}+\lambda V_ju_j=zu_j`$ at the site $`j`$ is equivalent to $`𝐮_j=A_j(z)𝐮_{j-1}`$. Let $`e_\theta=(\cos\theta,\sin\theta)^T`$ and let $`[x]\in𝕋`$ be the direction of $`x\inℝ^2\setminus\{0\}`$, so $`x=\pm|x|e_{[x]}`$. A matrix $`g\in SL_2(ℝ)`$ acts on $`𝕋`$ by $`g[x]=[gx]`$, with derivative $`|ge_\theta|^{-2}`$ at $`\theta`$. From $`|\det(x,y)|=|x||y||\sin([x]-[y])|`$ and $`\det(gx,gy)=\det(x,y)`$,
```math
|\sin([gx]-[gy])|=\frac{|x||y|}{|gx||gy|}\,|\sin([x]-[y])|.\qquad(1.1)
```
Since $`|\sin\alpha|\ge\frac2\pi|\alpha|`$ for $`|\alpha|\le\frac\pi2`$, the set $`\{\theta\in𝕋:|\sin(\theta-\theta_1)|\le\rho\}`$ is contained in an arc of length $`\pi\rho`$.

**1.3. Reflection.** Let $`S=\begin{pmatrix}0&1\\1&0\end{pmatrix}`$. Then $`SA_v(z)S=A_v(z)^{-1}`$. Hence $`\nu_E^*:=S_*\nu_E`$ is stationary for the fair choice between $`A_+(E)^{-1}`$ and $`A_-(E)^{-1}`$; its density is $`f_E(\frac\pi2-\theta)`$. By Hölder's inequality and (G), for every arc $`B\subset𝕋`$ and every $`E\in\Sigma`$,
```math
\nu_E(B)\le C|B|^{3/4},\qquad \nu^*_E(B)\le C|B|^{3/4}.\qquad(1.2)
```

**1.4. Density of states.** $`N(E)=𝐄\langle\delta_0,1_{(-\infty,E]}(H)\delta_0\rangle`$, so $`𝐄\langle\delta_j,g(H)\delta_j\rangle=\int g(E)N'(E)\,dE`$ for bounded Borel $`g`$ and all $`j`$. $`N'`$ is continuous and vanishes outside $`\Sigma`$, so $`D:=\max N'<\infty`$ and
```math
𝐄\,\mathrm{Im}\,G(j,j;x+i\eta)=\int\frac{\eta\,N'(E)\,dE}{(E-x)^2+\eta^2}\le\pi D\qquad(x\inℝ,\ \eta>0).\qquad(1.3)
```

## 2. Contraction

**Lemma 1.** There are $`s\in(0,1]`$, $`C`$, $`c>0`$ such that for all $`E\in\Sigma`$, all unit vectors $`x\inℝ^2`$ and all $`m\ge0`$
```math
𝐄|A_m(E)\cdots A_1(E)x|^{-s}\le Ce^{-cm},\qquad 𝐄|A_1(E)^{-1}\cdots A_m(E)^{-1}x|^{-s}\le Ce^{-cm}.\qquad(2.1)
```
Let $`T`$ be one of these two products and let $`x,y`$ be random unit vectors such that the pair $`(x,y)`$ is independent of $`V_1,\dots,V_m`$. Then
```math
𝐏\big(|\sin([Tx]-[Ty])|\ge\rho\big)\le C\rho^{-s/2}e^{-cm}\qquad(\rho>0).\qquad(2.2)
```
(The same holds, of course, for products over any $`m`$ consecutive sites.)

*Proof.* *Step 1: positivity of the Lyapunov exponent.* Fix $`E\in\Sigma`$, write $`\nu,f,A_v`$ for $`\nu_E,f_E,A_v(E)`$, and let $`\gamma(E)=\frac12\sum_v\int\log|A_ve_\theta|\,d\nu(\theta)`$. The measure $`(A_v^{-1})_*\nu`$ has the density $`g_v(\theta)=f(A_v\theta)|A_ve_\theta|^{-2}`$. Since $`f\in L^2`$, $`\int|\log f|\,d\nu=\int f|\log f|\,d\theta<\infty`$; by stationarity $`\frac12\sum_v\int|\log f(A_v\theta)|\,d\nu(\theta)=\int|\log f|\,d\nu<\infty`$ and $`\frac12\sum_v\int\log f(A_v\theta)\,d\nu(\theta)=\int\log f\,d\nu`$. Therefore, with $`\log t\le t-1`$,
```math
-2\gamma(E)=\frac12\sum_v\int\log\frac{g_v}{f}\,d\nu\ \le\ \frac12\sum_v\Big(\int_{\{f>0\}}g_v\,d\theta-1\Big)\le0 .
```
If $`\gamma(E)=0`$, equality holds everywhere, so for $`v=\pm1`$ we get $`g_v=f`$ a.e. on $`\{f>0\}`$ and $`\int_{\{f>0\}}g_v=1`$, that is, $`g_v=f`$ a.e. Then $`\nu`$ is invariant under $`A_+^{-1}`$ and $`A_-^{-1}`$, hence under
```math
A_+A_-^{-1}=\begin{pmatrix}1&-2\lambda\\0&1\end{pmatrix},\qquad(2.3)
```
whose powers move every point of $`𝕋`$ to the direction $`0=[(1,0)^T]`$. By Poincaré's recurrence theorem $`\nu=\delta_0`$, which is impossible since $`\nu`$ has no atoms. So $`\gamma(E)>0`$.

*Step 2: uniformity in the direction.* Let $`(𝒦h)(\theta)=\frac12\sum_vh(A_v\theta)`$ and $`ℒ(\theta)=\frac12\sum_v\log|A_ve_\theta|`$. As $`[A_{i}\cdots A_1e_\theta]`$ is independent of $`A_{i+1}`$, $`\frac1m𝐄\log|A_m\cdots A_1e_\theta|=\frac1m\sum_{i=0}^{m-1}(𝒦^iℒ)(\theta)`$. This converges to $`\intℒ\,d\nu=\gamma(E)`$ uniformly in $`\theta`$: otherwise there are $`\epsilon_0>0`$, $`m_k\to\infty`$ and $`\theta_k`$ such that the probability measures $`\pi_k(h)=\frac1{m_k}\sum_{i<m_k}(𝒦^ih)(\theta_k)`$ satisfy $`|\pi_k(ℒ)-\gamma(E)|\ge\epsilon_0`$; but $`𝒦`$ maps $`C(𝕋)`$ into itself and $`\pi_k(𝒦h)-\pi_k(h)=\frac1{m_k}\big[(𝒦^{m_k}h)(\theta_k)-h(\theta_k)\big]\to0`$ for $`h\in C(𝕋)`$, so every weak limit point of $`(\pi_k)`$ is a stationary measure, hence equal to $`\nu`$, a contradiction.

*Step 3: uniformity in the energy.* By Steps 1 and 2 for every $`E\in\Sigma`$ there is $`m(E)`$ with $`\min_\theta𝐄\log|A_{m(E)}(E)\cdots A_1(E)e_\theta|\ge1`$. The function $`(E',\theta)\mapsto𝐄\log|A_{m(E)}(E')\cdots A_1(E')e_\theta|`$ is continuous, so its minimum over $`\theta`$ is $`\ge\frac12`$ for $`E'`$ in a neighbourhood of $`E`$. Finitely many of these neighbourhoods cover $`\Sigma`$. Let $`m_0`$ be a common multiple of the corresponding numbers $`m(E)`$. Conditioning successively on blocks of factors we get $`𝐄\log|A_{m_0}(E)\cdots A_1(E)e_\theta|\ge\frac12`$ for all $`E\in\Sigma`$ and all $`\theta`$.

*Step 4: negative moments.* Let $`a=\max\{\|A_v(E)\|:E\in\Sigma,v=\pm1\}`$ and $`X=\log|A_{m_0}(E)\cdots A_1(E)e_\theta|`$. As $`\|g^{-1}\|=\|g\|`$ in $`SL_2(ℝ)`$, $`|X|\le b:=m_0\log a`$. From $`e^{-sX}\le1-sX+\frac{s^2}2X^2e^{s|X|}`$ we get $`𝐄e^{-sX}\le1-\frac s2+\frac{s^2}2b^2e^b\le1-\frac s4\le e^{-s/4}`$ if $`s\in(0,1]`$ is small enough. Conditioning successively, $`𝐄|A_{km_0}\cdots A_1e_\theta|^{-s}\le e^{-ks/4}`$, and at most $`m_0-1`$ further factors change $`|\cdot|^{-s}`$ by a factor at most $`a^{sm_0}`$. This is the first half of (2.1).

*Step 5.* $`A_1^{-1}\cdots A_m^{-1}=SA_1\cdots A_mS`$, $`S`$ is orthogonal, and $`(V_1,\dots,V_m)`$ has the same law as $`(V_m,\dots,V_1)`$; so the second half of (2.1) follows from the first. By (1.1), $`|\sin([Tx]-[Ty])|\le|Tx|^{-1}|Ty|^{-1}`$; by the Cauchy-Schwarz inequality and (2.1), conditionally on $`(x,y)`$, $`𝐄|\sin([Tx]-[Ty])|^{s/2}\le(𝐄|Tx|^{-s})^{1/2}(𝐄|Ty|^{-s})^{1/2}\le Ce^{-cm}`$, and Chebyshev's inequality gives (2.2). ∎

## 3. Phases

Fix $`n\ge1`$. For $`z\inℂ`$ let $`u=u(z)`$ and $`w=w(z)`$ be the solutions on $`\{0,\dots,n+1\}`$ (equation at the sites $`1,\dots,n`$) with
```math
u_0=0,\ u_1=1;\qquad w_{n+1}=0,\ w_n=1 .
```
For real $`E`$ let $`\theta^L_j(E)=[𝐮_j(E)]`$, $`\theta^R_j(E)=[𝐰_j(E)]`$, $`0\le j\le n`$. Note that $`\theta^L_j(E)`$ is a function of $`E,V_1,\dots,V_j`$, and $`\theta^R_j(E)`$ is a function of $`E,V_{j+1},\dots,V_n`$. Let $`\hat\theta^{L}_j,\hat\theta^R_j:ℝ\toℝ`$ be continuous lifts, and for an interval $`J`$ let $`\mathrm{osc}_J\,\theta_j^{L}`$, $`\mathrm{osc}_J\,\theta^R_j`$ be the lengths of the intervals $`\hat\theta_j^L(J)`$, $`\hat\theta_j^R(J)`$ (they may exceed $`\pi`$).

**Lemma 2.**
(i) $`u_{j+1}(z)=\det(z-H_{[1,j]})`$ for $`0\le j\le n`$ (empty determinant $`=1`$). Hence $`|𝐮_j(x+i\eta)|\ge|𝐮_j(x)|`$ for real $`x,\eta`$.
(ii) A real $`E`$ is an eigenvalue of $`H_{[1,n]}`$ iff $`\theta^L_j(E)=\theta^R_j(E)`$ for one $`j\in\{0,\dots,n\}`$, iff this holds for all $`j\in\{0,\dots,n\}`$.
(iii) $`\displaystyle\frac{d\hat\theta^L_j}{dE}=-\frac{\sum_{i=1}^ju_i^2}{|𝐮_j|^2}`$, $`\displaystyle\frac{d\hat\theta^R_j}{dE}=\frac{\sum_{i=j+1}^nw_i^2}{|𝐰_j|^2}`$.
(iv) If $`\mathrm{Im}\,z>0`$ and $`1\le j\le n`$, then $`\mathrm{Im}(u_{j+1}\overline{u_j})=\mathrm{Im}z\sum_{i=1}^j|u_i|^2>0`$.
(v) If $`\tilde u`$ denotes the solution $`u`$ for the reflected potential $`\tilde V_i=V_{n+1-i}`$, then $`𝐰_j=S\tilde{𝐮}_{n-j}`$, so $`\theta_j^R=S\tilde\theta^L_{n-j}`$.

*Proof.* (i) Both sides satisfy the recursion $`y_{j+1}=(z-\lambda V_j)y_j-y_{j-1}`$ with the same initial values. The eigenvalues $`p`$ of $`H_{[1,j]}`$ are real and $`|x+i\eta-p|\ge|x-p|`$. (ii) If $`𝐮_j=\varrho𝐰_j`$ for one $`j`$, then for all $`j`$, so $`u=\varrho w`$ satisfies both boundary conditions; conversely an eigenfunction, extended by $`0`$ to $`0`$ and $`n+1`$, is a multiple of $`u`$ and of $`w`$. (iii) With $`\dot{}=d/dE`$, $`\dfrac{d\hat\theta^L_j}{dE}=\dfrac{W_j}{|𝐮_j|^2}`$, $`W_j=u_{j+1}\dot u_j-\dot u_{j+1}u_j`$. Inserting $`u_{j+1}=(E-\lambda V_j)u_j-u_{j-1}`$ and $`\dot u_{j+1}=(E-\lambda V_j)\dot u_j-\dot u_{j-1}+u_j`$ gives $`W_j=W_{j-1}-u_j^2`$, and $`W_0=0`$. For $`w`$ the same recursion holds and $`W_n=0`$, so $`W_j=\sum_{i=j+1}^nw_i^2`$. (iv) $`u_{j+1}\overline{u_j}=(z-\lambda V_j)|u_j|^2-u_{j-1}\overline{u_j}`$, so $`\mathrm{Im}(u_{j+1}\overline{u_j})=\mathrm{Im}z|u_j|^2+\mathrm{Im}(u_j\overline{u_{j-1}})`$, and $`\mathrm{Im}(u_1\overline{u_0})=0`$, $`u_1=1`$. (v) $`i\mapsto w_{n+1-i}`$ solves the equation for $`\tilde V`$ with the initial values of $`\tilde u`$, so $`w_i=\tilde u_{n+1-i}`$ and $`𝐰_j=(\tilde u_{n-j},\tilde u_{n+1-j})^T=S\tilde{𝐮}_{n-j}`$. ∎

**Lemma 3 (two eigenvalues).** If $`H_{[1,n]}`$ has at least two eigenvalues in an interval $`I`$, then for **every** $`j\in\{0,\dots,n\}`$
```math
\mathrm{osc}_I\,\theta^L_j\ge\frac\pi2\quad\text{or}\quad\mathrm{osc}_I\,\theta^R_j\ge\frac\pi2 .
```
*Proof.* Let $`E_1<E_2`$ be eigenvalues in $`I`$ (the eigenvalues are simple). By Lemma 2(iii) the function $`\Theta=\hat\theta^R_j-\hat\theta^L_j`$ is strictly increasing (the first sum contains $`u_1^2=1`$ if $`j\ge1`$, the second contains $`w_n^2=1`$ if $`j\le n-1`$), and by Lemma 2(ii) $`\Theta(E_1),\Theta(E_2)\in\piℤ`$. Hence $`\pi\le\Theta(E_2)-\Theta(E_1)=[\hat\theta^R_j(E_2)-\hat\theta_j^R(E_1)]+[\hat\theta^L_j(E_1)-\hat\theta_j^L(E_2)]`$, a sum of two non-negative numbers. ∎

**Lemma 4 (distortion).** Let $`0<\epsilon<1`$, $`R=24/\epsilon`$, $`E_0\inℝ`$, $`\delta>0`$, $`0\le j\le n`$. If $`\mathrm{osc}_{[E_0-\delta,E_0+\delta]}\,\theta^L_j\ge\frac\pi2`$, then the complement in $`𝕋`$ of $`\{\theta_j^L(E):|E-E_0|\le R\delta\}`$ is contained in an arc of length $`2\epsilon`$. The same is true for $`\theta^R_j`$.

*Proof.* By Lemma 2(v) it suffices to consider $`\theta^L_j`$, and $`j\ge1`$ since $`\theta^L_0`$ is constant. The set $`\{\theta_j^L(E):|E-E_0|\le R\delta\}`$ is compact and connected; if its complement (an open arc) had length $`>2\epsilon`$, there would be $`\theta_1`$ such that $`\mathrm{dist}(\hat\theta_j^L(E)-\theta_1,\piℤ)\ge\epsilon`$ for all $`E\in I':=[E_0-R\delta,E_0+R\delta]`$. Consider the rational function
```math
F(z)=\frac{u_{j+1}(z)\cos\theta_1+u_j(z)\sin\theta_1}{-u_{j+1}(z)\sin\theta_1+u_j(z)\cos\theta_1},\qquad F(E)=\cot(\hat\theta_j^L(E)-\theta_1)\ \text{ for real }E .
```
By Lemma 2(iv) $`u_{j+1}/u_j`$ maps $`ℍ=\{\mathrm{Im}z>0\}`$ into $`ℍ`$, and $`F`$ is obtained from it by a real Möbius transformation of determinant $`1`$; so $`F(ℍ)\subsetℍ`$, and $`F`$ is real on $`ℝ`$. Consequently $`F(z)=\alpha+\beta z+\sum_k\frac{r_k}{p_k-z}`$ (finite sum) with $`\alpha,p_k\inℝ`$, $`\beta\ge0`$, $`r_k>0`$. On $`I'`$ we have $`|F|\le\cot\epsilon\le1/\epsilon`$, so no $`p_k`$ lies in $`I'`$. Let $`|t-E_0|\le\delta`$, $`|y-E_0|\le\frac12R\delta`$. Since $`R\ge2`$, $`|p_k-t|\ge(R-1)\delta\ge\frac12(\frac R2+1)\delta\ge\frac12|t-y|`$, so $`|p_k-y|\le3|p_k-t|`$ and therefore
```math
F'(t)=\beta+\sum_k\frac{r_k}{(p_k-t)^2}\le9\Big(\beta+\sum_k\frac{r_k}{(p_k-y)^2}\Big)=9F'(y).
```
Taking the mean over $`y`$, $`F'(t)\le\frac9{R\delta}\int_{|y-E_0|\le R\delta/2}F'(y)\,dy\le\frac9{R\delta}\cdot\frac2\epsilon`$. As $`|d\hat\theta_j^L/dE|=F'/(1+F^2)\le F'`$, we get $`\mathrm{osc}_{[E_0-\delta,E_0+\delta]}\,\theta_j^L\le2\delta\cdot\frac{18}{R\delta\epsilon}=\frac{36}{24}<\frac\pi2`$, a contradiction. ∎

## 4. Local spectral measures

**Lemma 5 (any site).** There are $`C,K_1`$ such that for all $`x\in\Sigma`$, $`0<\eta\le\frac12`$, every box or half-line $`\Lambda`$ with $`|\Lambda|\ge K_1\log(1/\eta)`$ and every $`j\in\Lambda`$
```math
𝐄|G_\Lambda(j,j;x+i\eta)|\le C\eta^{-1/4}.
```
*Proof.* First let $`\Lambda=[1,n]`$ be a box; we use the notation of Section 3. By reflection we may assume $`n-j\ge j-1`$, so $`n-j\ge\frac{n-1}2\ge K\log(1/\eta)`$, where $`K`$ is as large as we want if $`K_1`$ is large. Let $`F(z)=G_{[1,n]}(j,j;z)`$, a non-constant rational function that maps $`ℍ`$ into $`ℍ`$ and is real on $`ℝ`$ off its poles; put $`|F|=\infty`$ at the poles.

*(a) Real energies in $`\Sigma`$.* We claim that for $`E\in\Sigma`$
```math
𝐏(|F(E)|\ge\kappa)\le C\kappa^{-3/4}\qquad(0<\kappa\le1/\eta).\qquad(4.1)
```
For real $`E`$ outside the spectrum, $`F(E)=\dfrac{u_jw_j}{u_jw_{j+1}-u_{j+1}w_j}`$, and $`|u_jw_{j+1}-u_{j+1}w_j|=|𝐮_j||𝐰_j||\sin(\theta_j^L(E)-\theta_j^R(E))|`$. So $`|F(E)|\ge\kappa`$ implies $`|\sin(\theta_j^L(E)-\theta_j^R(E))|\le1/\kappa`$. This is also true at every eigenvalue $`E`$ of $`H_{[1,n]}`$ (pole of $`F`$ or not), since there the sine is $`0`$ by Lemma 2(ii). Let $`y`$ be a random unit vector with $`[y]\sim\nu_E^*`$, independent of $`V`$, and $`\tilde\theta=[A_{j+1}(E)^{-1}\cdots A_n(E)^{-1}y]`$. Then $`\tilde\theta\sim\nu_E^*`$, $`\tilde\theta`$ is independent of $`\theta^L_j(E)`$, and $`\theta_j^R(E)=[A_{j+1}(E)^{-1}\cdots A_n(E)^{-1}(0,1)^T]`$. For $`1\le\kappa\le1/\eta`$ we get from (2.2), (1.2) and 1.2
```math
𝐏(|F(E)|\ge\kappa)\le𝐏\big(|\sin(\tilde\theta-\theta_j^R(E))|\ge\tfrac1\kappa\big)+𝐏\big(|\sin(\tilde\theta-\theta_j^L(E))|\le\tfrac2\kappa\big)\le C\eta^{-s/2}e^{-cK\log(1/\eta)}+C\kappa^{-3/4},
```
and the first term is $`\le C\eta\le C\kappa^{-3/4}`$ if $`cK\ge\frac32`$. For $`\kappa<1`$, (4.1) is trivial.

*(b) Real energies outside $`\Sigma`$.* Let $`E>2+\lambda=:E_e`$. All poles $`p_k`$ of $`F(z)=\sum_k\frac{r_k}{p_k-z}`$ ($`r_k>0`$) are $`<E_e`$, so $`|F(E)|=\sum_k\frac{r_k}{E-p_k}\le\sum_k\frac{r_k}{E_e-p_k}=|F(E_e)|`$, and (4.1) for $`E_e`$ implies (4.1) for $`E`$. The case $`E<-2-\lambda`$ is the same. So (4.1) holds for all $`E\inℝ`$.

*(c) From real to complex energies.* For $`z=x+i\eta`$ let $`\omega_z(dE)=\frac1\pi\frac{\eta\,dE}{(E-x)^2+\eta^2}`$. For $`\kappa>0`$ and $`\zeta\inℍ`$ let $`h_\kappa(\zeta)=\omega_\zeta(\{t\inℝ:|t|\ge\kappa\})`$. Then $`1-h_\kappa(\zeta)`$ is $`\frac1\pi`$ times the angle under which the segment $`[-\kappa,\kappa]`$ is seen from $`\zeta`$; so $`h_\kappa(\zeta)\ge\frac12`$ if $`|\zeta|\ge\kappa`$ (Thales), $`h_\kappa(\zeta)\to1`$ as $`|\zeta|\to\infty`$, and $`h_\kappa`$ extends continuously to $`ℝ\setminus\{\pm\kappa\}`$ by $`1_{\{|t|\ge\kappa\}}`$. Therefore the function $`h_\kappa\circ F`$, which is bounded and harmonic in $`ℍ`$, has the boundary values $`1_{\{|F(E)|\ge\kappa\}}`$ at all $`E\inℝ`$, poles included, except at the finitely many $`E`$ with $`F(E)=\pm\kappa`$. By the Poisson formula for bounded harmonic functions,
```math
\tfrac12\,1_{\{|F(z)|\ge\kappa\}}\le h_\kappa(F(z))=\int\omega_z(dE)\,1_{\{|F(E)|\ge\kappa\}}.\qquad(4.2)
```
Taking expectations and using (4.1) for all real $`E`$, $`𝐏(|F(z)|\ge\kappa)\le C\kappa^{-3/4}`$ for $`0<\kappa\le1/\eta`$. Since $`|F(z)|\le1/\eta`$, $`𝐄|F(z)|=\int_0^{1/\eta}𝐏(|F(z)|\ge\kappa)\,d\kappa\le C\eta^{-1/4}`$.

*(d) Half-lines.* By reflection let $`\Lambda=[1,\infty)`$. By the resolvent identity $`|G_{[1,n]}(j,j;z)-G_\Lambda(j,j;z)|=|G_{[1,n]}(j,n;z)G_\Lambda(n+1,j;z)|\le\eta^{-1}|G_\Lambda(n+1,j;z)|\to0`$ as $`n\to\infty`$; use Fatou's lemma. ∎

**Lemma 6 (sites far from the ends).** There are $`C,c>0`$ such that for all $`x\in\Sigma`$, $`0<\eta\le\frac12`$, $`z=x+i\eta`$, every box or half-line $`\Lambda`$ and every $`j\in\Lambda`$, with $`d=\mathrm{dist}(j,ℤ\setminus\Lambda)`$,
```math
𝐄|G_\Lambda(j,j;z)-G(j,j;z)|\le C\eta^{-2}e^{-cd}.
```
*Proof.* By the resolvent identity $`G_\Lambda(j,j;z)-G(j,j;z)=\sum_{(a,a')}G_\Lambda(j,a;z)G(a',j;z)`$, where $`(a,a')`$ runs through the at most two pairs of neighbours with $`a\in\Lambda`$, $`a'\notin\Lambda`$. Here $`|G|,|G_\Lambda|\le1/\eta`$, so the absolute value of a summand is at most $`\eta^{-1}\eta^{-(1-s)}|G_\Lambda(j,a;z)|^s`$. By reflection and translation it suffices to consider $`a=1`$, $`\Lambda=[1,n]`$ or $`[1,\infty)`$; then $`d\le j`$. For $`1\le i\le j`$, $`G_\Lambda(i,j;z)=G_\Lambda(1,j;z)u_i(z)`$, since both sides solve the equation at the sites $`1,\dots,j-1`$, vanish at $`i=0`$ and agree at $`i=1`$. Hence, for $`j\ge2`$, $`|G_\Lambda(1,j;z)||𝐮_{j-1}(z)|\le\|(H_\Lambda-z)^{-1}\delta_j\|\le1/\eta`$, and this also holds for $`j=1`$, $`𝐮_0=(1,0)^T`$. By Lemma 2(i) and (2.1), $`𝐄|G_\Lambda(1,j;z)|^s\le\eta^{-s}𝐄|𝐮_{j-1}(x)|^{-s}\le C\eta^{-s}e^{-c(j-1)}`$, because $`𝐮_{j-1}(x)=A_{j-1}(x)\cdots A_1(x)(1,0)^T`$. Altogether we get $`C\eta^{-2}e^{-cd}`$. ∎

**Corollary 7.** Let $`H_+=H_{[1,\infty)}`$ and let $`\mu_j`$ be the spectral measure of $`H_+`$ and $`\delta_j`$. For all $`x\in\Sigma`$, $`0<\eta\le\frac12`$, $`M\ge1`$
```math
\sum_{j=1}^M𝐄\,\mu_j([x-\eta,x+\eta])\le C\big(M\eta+\log(1/\eta)\,\eta^{3/4}\big).
```
*Proof.* On $`[x-\eta,x+\eta]`$ we have $`1\le\frac{2\eta^2}{(E-x)^2+\eta^2}`$, so $`\mu_j([x-\eta,x+\eta])\le2\eta\,\mathrm{Im}\,G_{[1,\infty)}(j,j;x+i\eta)`$. For $`j\le K\log(1/\eta)`$ use Lemma 5: the expectation is $`\le C\eta^{3/4}`$. For $`j>K\log(1/\eta)`$ with $`cK\ge2`$ use Lemma 6 and (1.3): the expectation is $`\le2\eta(\pi D+C)`$. ∎

## 5. The first passage estimate

**Proposition 8.** Let $`R\ge2`$ be a number depending only on $`\lambda`$. Let $`E_0\in\Sigma`$, $`\delta>0`$, $`2(R+1)\delta\le\frac12`$. For $`j\ge1`$ let
```math
J_j=\{\theta_j^L(E):|E-E_0|\le R\delta\}\subset𝕋
```
(determined by $`V_1,\dots,V_j`$) and $`\tau=\min\{j\ge1:\nu_{E_0}^*(J_j)\ge\frac34\}`$. Then for every $`n\ge1`$
```math
𝐏(\tau\le n)\le C\big(n\delta+\log(1/\delta)\,\delta^{3/4}\big).
```
*Proof.* Let $`L=\lceil K\log(1/\delta)\rceil`$ and $`M=n+L`$, $`K`$ to be chosen. Let $`y`$ be a random unit vector with $`[y]\sim\nu_{E_0}^*`$, independent of $`V`$. Let $`\phi`$ be the solution at the energy $`E_0`$ on $`\{0,\dots,M+1\}`$ with $`𝝋_M=y`$, that is, $`𝝋_j=A_{j+1}(E_0)^{-1}\cdots A_M(E_0)^{-1}y`$. Let $`1\le j\le n`$. The vector $`𝝋_j`$ is independent of $`V_1,\dots,V_j`$; by stationarity $`[𝝋_j]\sim\nu^*_{E_0}`$; and by (2.1)
```math
𝐏(|𝝋_j|<1/\delta)\le\delta^{-s}\,𝐄|𝝋_j|^{-s}\le C\delta^{-s}e^{-cL}\le\tfrac14
```
if $`K`$ is large. On $`\{\tau=j\}`$, an event determined by $`V_1,\dots,V_j`$, we have $`\nu^*_{E_0}(J_j)\ge\frac34`$. Hence
```math
𝐏(𝒜_j)\ge\tfrac12\,𝐏(\tau=j),\qquad 𝒜_j:=\{\tau=j,\ [𝝋_j]\in J_j,\ |𝝋_j|\ge1/\delta\}.\qquad(5.1)
```
On $`𝒜_j`$ there are $`E`$ with $`|E-E_0|\le R\delta`$ and $`\varrho\ne0`$ such that $`𝐮_j(E)=\varrho𝝋_j`$, that is, $`u_{j+1}(E)=\varrho\phi_{j+1}`$ and $`u_j(E)=\varrho\phi_j`$. Define $`\psi\in\ell^2([1,\infty))`$ by
```math
\psi_i=u_i(E)\ (1\le i\le j),\qquad\psi_i=\varrho\phi_i\ (j< i\le M),\qquad\psi_i=0\ (i>M).
```
Because the two pieces agree at $`j`$ and at $`j+1`$, $`((H_+-E_0)\psi)_i`$ equals $`(E-E_0)\psi_i`$ for $`1\le i\le j`$, $`0`$ for $`j<i<M`$, $`-\varrho\phi_{M+1}`$ for $`i=M`$, $`\varrho\phi_M`$ for $`i=M+1`$, and $`0`$ for $`i>M+1`$. Moreover $`|\varrho||𝝋_M|=|\varrho|\le\delta|\varrho||𝝋_j|=\delta(\psi_{j+1}^2+\psi_j^2)^{1/2}\le\delta\|\psi\|`$. So
```math
\|(H_+-E_0)\psi\|\le(R+1)\delta\,\|\psi\|,\qquad\mathrm{supp}\,\psi\subset[1,M].
```
Let $`\eta=2(R+1)\delta`$ and $`I''=[E_0-\eta,E_0+\eta]`$. Then $`\|1_{ℝ\setminus I''}(H_+)\psi\|\le\frac12\|\psi\|`$, so $`\langle\psi,1_{I''}(H_+)\psi\rangle\ge\frac34\|\psi\|^2`$ and
```math
Y:=\sum_{i=1}^M\mu_i(I'')=\mathrm{tr}\big(1_{[1,M]}1_{I''}(H_+)1_{[1,M]}\big)\ge\tfrac34\qquad\text{on }𝒜_j .
```
The events $`𝒜_1,\dots,𝒜_n`$ are disjoint. By (5.1), Chebyshev's inequality and Corollary 7
```math
\tfrac12𝐏(\tau\le n)\le\sum_{j=1}^n𝐏(𝒜_j)\le𝐏(Y\ge\tfrac34)\le\tfrac43𝐄Y\le C\big((n+L)\eta+\log(1/\eta)\eta^{3/4}\big)\le C\big(n\delta+\log(1/\delta)\delta^{3/4}\big).\ ∎
```

## 6. Proof of Theorem 1

Let $`\Omega=[1,n]`$, $`\delta=|I|`$. If $`I\cap\Sigma=\emptyset`$ there is no eigenvalue in $`I`$. Otherwise choose $`E_0\in I\cap\Sigma`$; then $`I\subset[E_0-\delta,E_0+\delta]`$. Choose $`\epsilon\in(0,1)`$, depending only on $`\lambda`$, so small that by (1.2) every arc of length $`2\epsilon`$ has $`\nu_{E}`$-measure and $`\nu_{E}^*`$-measure at most $`\frac14`$ for all $`E\in\Sigma`$, and let $`R=24/\epsilon`$. If $`2(R+1)\delta>\frac12`$ the asserted bound is trivial for $`C`$ large. So let $`2(R+1)\delta\le\frac12`$. Let $`J_j`$, $`\tau`$ be as in Proposition 8, and
```math
J_j^R=\{\theta_j^R(E):|E-E_0|\le R\delta\},\qquadℬ_j=\{\nu_{E_0}(J_j^R)\ge\tfrac34\}\qquad(0\le j\le n-1);
```
$`ℬ_j`$ is determined by $`V_{j+1},\dots,V_n`$. Let $`ℰ`$ be the event that $`H_\Omega`$ has at least two eigenvalues in $`I`$. By Lemmas 3 and 4 and the choice of $`\epsilon`$, on $`ℰ`$:

* for every $`1\le j\le n-1`$ we have $`\nu_{E_0}^*(J_j)\ge\frac34`$ or $`ℬ_j`$ occurs;
* $`\nu_{E_0}^*(J_n)\ge\frac34`$, because $`\theta_n^R`$ is constant, and $`ℬ_0`$ occurs, because $`\theta_0^L`$ is constant.

So on $`ℰ`$ we have $`\tau\le n`$, and $`ℬ_{\tau-1}`$ occurs: for $`\tau\ge2`$ because $`\nu_{E_0}^*(J_{\tau-1})<\frac34`$, for $`\tau=1`$ by the second item. The event $`\{\tau=j\}`$ is determined by $`V_1,\dots,V_j`$ and $`ℬ_{j-1}`$ by $`V_j,\dots,V_n`$; they are independent conditionally on $`V_j`$, and $`𝐏(ℬ_{j-1}|V_j=v)\le2𝐏(ℬ_{j-1})`$ for $`v=\pm1`$. Hence
```math
𝐏(ℰ)\le\sum_{j=1}^n𝐏(\tau=j,ℬ_{j-1})\le2\sum_{j=1}^n𝐏(\tau=j)\,𝐏(ℬ_{j-1})\le2\,𝐏(\tau\le n)\max_{0\le i< n}𝐏(ℬ_i).\qquad(6.1)
```
By Lemma 2(v) $`\nu_{E_0}(J_i^R)=\nu_{E_0}^*(\tilde J_{n-i})`$, where $`\tilde J`$ belongs to the reflected potential, which has the same law; so $`𝐏(ℬ_i)=𝐏(\nu^*_{E_0}(J_{n-i})\ge\frac34)\le𝐏(\tau\le n)`$. With Proposition 8,
```math
𝐏(ℰ)\le2\,𝐏(\tau\le n)^2\le C\big(n\delta+\log(1/\delta)\,\delta^{3/4}\big)^2\le C\big(n^2\delta^2+\log^2(1/\delta)\,\delta^{3/2}\big).\ ∎
```

*Remark (edges).* Nothing changes at the edges: $`E_0`$ is any point of the non-empty set $`I\cap\Sigma`$; Lemma 1 and (1.2) are uniform on the closed interval $`\Sigma`$; the law of anything at energies outside $`\Sigma`$ is needed only in (4.1), part (b) (Lemmas 2-4 are deterministic and hold at all real energies); and no lower bound for $`f_E`$ is used. (There is none at the edges: for $`E=2+\lambda`$ the maps $`x\mapsto E-\lambda v-1/x`$ of the coordinate $`x=\cot\theta`$ send $`[1,2+2\lambda]`$ into itself, so $`\nu_E`$ lives on this set.) This is why the events are defined through Lemma 4 and not through the condition $`\mathrm{osc}\ge\pi/2`$ alone.

## 7. Proof of Theorem 2(a)

Let $`\lambda\in(0,\lambda_0]`$, $`|E_0|<2+\lambda`$, $`A_\pm=A_\pm(E_0)`$, $`f=f_{E_0}`$, $`f^*(\theta)=f(\frac\pi2-\theta)`$ (the density of $`\nu_{E_0}^*`$).

**7.1. $`f>0`$ almost everywhere.** Let $`P=\{f>0\}`$. Set relations are understood up to Lebesgue null sets; $`SL_2(ℝ)`$ preserves null sets. By stationarity $`f`$ is the mean of the densities of $`(A_+)_*\nu_{E_0}`$ and $`(A_-)_*\nu_{E_0}`$, so $`P=A_+P\cup A_-P`$. Let
```math
𝒮=\{g\in SL_2(ℝ):gP\subset P\},\qquad𝒢=\{g\in SL_2(ℝ):gP=P\}.
```
$`𝒮`$ is a semigroup, $`𝒢`$ is a group, $`𝒢\subset𝒮`$, and $`A_+,A_-\in𝒮`$. $`𝒢`$ is closed: if $`g_k\to g`$, then $`1_{g_kP}=1_P\circ g_k^{-1}\to1_P\circ g^{-1}`$ in $`L^1(𝕋)`$ (approximate $`1_P`$ in $`L^1`$ by continuous functions; the Jacobians are uniformly bounded).

*(i) An element of $`𝒮`$ with $`|\mathrm{tr}\,g|<2`$ lies in $`𝒢`$.* Such a $`g`$ is conjugate to a rotation, so it preserves a finite measure $`m`$ on $`𝕋`$ equivalent to Lebesgue measure; $`gP\subset P`$ and $`m(gP)=m(P)`$ give $`gP=P`$.

*(ii) $`A_+,A_-\in𝒢`$.* Suppose first $`-2+3\lambda<E_0<2+\lambda`$. Then $`\mathrm{tr}\,A_+=E_0-\lambda\in(-2,2)`$, so $`A_+\in𝒢`$ by (i). By (2.3), $`A_-A_+^{-1}=\begin{pmatrix}1&2\lambda\\0&1\end{pmatrix}`$, hence
```math
g_1:=A_+^{-1}A_-A_+^{-1}=\begin{pmatrix}0&1\\-1&E_0-\lambda\end{pmatrix}\begin{pmatrix}1&2\lambda\\0&1\end{pmatrix}=\begin{pmatrix}0&1\\-1&E_0-3\lambda\end{pmatrix}\in𝒮,
```
and $`\mathrm{tr}\,g_1=E_0-3\lambda\in(-2,2)`$. By (i) $`g_1\in𝒢`$, so $`A_-=A_+g_1A_+\in𝒢`$. If $`-2-\lambda<E_0<2-3\lambda`$, exchange the roles of $`A_+`$ and $`A_-`$ (that is, replace $`\lambda`$ by $`-\lambda`$ in the computation: $`\mathrm{tr}\,A_-=E_0+\lambda`$, $`\mathrm{tr}\,A_-^{-1}A_+A_-^{-1}=E_0+3\lambda`$). As $`-2+3\lambda<2-3\lambda`$, the two cases cover $`(-2-\lambda,2+\lambda)`$.

*(iii) $`𝒢`$ contains all $`U_\sigma=\begin{pmatrix}1&\sigma\\0&1\end{pmatrix}`$, $`\sigma\inℝ`$.* Let $`t=-2\lambda`$, so $`0<|t|<1`$, and $`U_t=A_+A_-^{-1}\in𝒢`$. Let $`B_0=A_+`$, $`B_{k+1}=B_kU_tB_k^{-1}\in𝒢`$. If $`(a_k,c_k)^T`$ is the first column of $`B_k`$, then
```math
B_{k+1}=1+t\begin{pmatrix}a_k\\c_k\end{pmatrix}(-c_k,\ a_k)=\begin{pmatrix}1-ta_kc_k&ta_k^2\\-tc_k^2&1+ta_kc_k\end{pmatrix},\qquad a_{k+1}=1-ta_kc_k,\quad c_{k+1}=-tc_k^2,\quad c_0=1 .
```
So $`|tc_k|=|t|^{2^k}`$; thus $`c_k\ne0`$, $`c_k\to0`$, $`(a_k)`$ is bounded ($`|a_{k+1}|\le1+|t||a_k|`$) and $`a_k\to1`$. Put $`\epsilon_k=-2t^2c_k`$. In $`B_{k+2}-U_t`$ the upper right entry is $`t(a_{k+1}^2-1)=-t^2a_kc_k(a_{k+1}+1)=\epsilon_k(1+o(1))`$, and the other entries are $`O(|c_{k+1}|)=O(c_k^2)=o(\epsilon_k)`$. Hence $`D_k:=U_t^{-1}B_{k+2}=1+\epsilon_k(𝐧+o(1))\in𝒢`$, where $`𝐧=\begin{pmatrix}0&1\\0&0\end{pmatrix}=U_t^{-1}𝐧`$. For $`\sigma\inℝ`$ let $`m_k`$ be the integer part of $`\sigma/\epsilon_k`$; then $`D_k^{m_k}=\exp(m_k\log D_k)\to\exp(\sigma𝐧)=U_\sigma`$, and $`U_\sigma\in𝒢`$ since $`𝒢`$ is closed.

*(iv) Conclusion.* In the coordinate $`\cot\theta\inℝ`$ ($`\theta\ne0`$) $`U_\sigma`$ is the translation by $`\sigma`$. So $`P`$, as a subset of $`ℝ`$, is invariant under every translation up to null sets, hence null or co-null. Since $`\nu_{E_0}(P)=1`$, $`P`$ is co-null. ∎

**7.2. $`N'(E_0)>0`$.** By 7.1 also $`f^*>0`$ a.e. Choose $`q>0`$ such that $`\{f\ge q\}\cap\{f^*\ge q\}`$ has Lebesgue measure at least $`0.9\pi`$, and put $`\epsilon_*=0.025\pi q`$. In this subsection constants may depend on $`q`$ and $`E_0`$, but not on $`\delta`$. Let $`0<\delta\le\frac18`$ and $`M=\lceil K\log(1/\delta)\rceil\ge3`$, where $`K`$ will be chosen after the constants $`Q`$, $`Q_1`$ below. Let $`y,y'`$ be random unit vectors with $`[y]\sim\nu_{E_0}^*`$, $`[y']\sim\nu_{E_0}`$, and $`y,y',V`$ independent. With all transfer matrices at the energy $`E_0`$ let
```math
\Phi_M=y,\ \ \Phi_{i-1}=A_i^{-1}\Phi_i\ (1\le i\le M);\qquad\Psi_{-M}=y',\ \ \Psi_i=A_i\Psi_{i-1}\ (-M< i\le0).
```
Then $`\theta^R:=[\Phi_0]\sim\nu_{E_0}^*`$, $`\theta^L:=[\Psi_0]\sim\nu_{E_0}`$. By (2.1), $`𝐄(|\Phi_i|/|\Phi_0|)^s\le Ce^{-ci}`$ for $`0\le i\le M`$, since $`\Phi_0=A_1^{-1}\cdots A_i^{-1}\Phi_i`$ and $`\Phi_i`$ is independent of $`V_1,\dots,V_i`$. With $`c'=c/(2s)`$ and
```math
𝒲^R=\{|\Phi_i|\le Qe^{-c'i}|\Phi_0|\ \ (0\le i\le M)\}
```
we get $`𝐏(𝒲^R)\ge1-\sum_{i\ge0}Q^{-s}e^{ci/2}Ce^{-ci}\ge1-\epsilon_*`$ if $`Q`$ is large enough; $`Q`$ depends neither on $`\delta`$ nor on $`K`$. Define $`𝒲^L=\{|\Psi_{-i}|\le Qe^{-c'i}|\Psi_0|\ (0\le i\le M)\}`$; in the same way $`𝐏(𝒲^L)\ge1-\epsilon_*`$. On $`𝒲^R`$ we have $`\sum_{i=0}^M|\Phi_i|^2\le Q_1|\Phi_0|^2`$ with $`Q_1=Q^2/(1-e^{-2c'})`$. Now choose $`K`$ so large that $`Qe^{-c'M}\le\delta`$ for all $`\delta\le\frac18`$; then $`|\Phi_M|\le\delta|\Phi_0|`$ on $`𝒲^R`$. The same bounds hold for $`\Psi`$ on $`𝒲^L`$.

*(i) Quasi-modes.* Let $`𝒟=𝒲^L\cap𝒲^R\cap\{|\sin(\theta^L-\theta^R)|\le\delta\}`$. On $`𝒟`$ normalise $`\hat\Phi_i=\Phi_i/|\Phi_0|=(\varphi_{i+1},\varphi_i)^T`$, $`\hat\Psi_i=\pm\Psi_i/|\Psi_0|=(\psi_{i+1},\psi_i)^T`$, with the sign such that the angle between the unit vectors $`\hat\Phi_0,\hat\Psi_0`$ is $`\alpha\in[0,\frac\pi2]`$; then $`|\hat\Phi_0-\hat\Psi_0|=2\sin\frac\alpha2\le\sqrt2\sin\alpha\le\sqrt2\,\delta`$. Let $`\chi_i=\varphi_i`$ for $`1\le i\le M`$, $`\chi_i=\psi_i`$ for $`-M<i\le0`$, $`\chi_i=0`$ otherwise. The vector $`(H-E_0)\chi`$ vanishes except at the sites $`M+1,M,1,0,-M+1,-M`$, where it equals $`\varphi_M`$, $`-\varphi_{M+1}`$, $`\psi_0-\varphi_0`$, $`\varphi_1-\psi_1`$, $`-\psi_{-M}`$, $`\psi_{-M+1}`$. So
```math
\|(H-E_0)\chi\|^2\le|\hat\Phi_M|^2+|\hat\Phi_0-\hat\Psi_0|^2+|\hat\Psi_{-M}|^2\le4\delta^2,\qquad\|\chi\|^2\le2Q_1 .
```
As $`(\chi_1,\chi_0)`$ differs from the unit vector $`\hat\Phi_0`$ by $`|\psi_0-\varphi_0|\le\frac14`$, there is $`i\in\{0,1\}`$ with $`|\chi_i|\ge\frac12`$. Let $`J=[E_0-8\delta,E_0+8\delta]`$. Then $`\|1_{ℝ\setminus J}(H)\chi\|\le\frac{2\delta}{8\delta}=\frac14`$, so $`\frac14\le|\langle\delta_i,1_J(H)\chi\rangle|\le\|1_J(H)\delta_i\|\,\|\chi\|`$, and $`\langle\delta_i,1_J(H)\delta_i\rangle\ge\frac1{32Q_1}`$. Taking expectations, with 1.4,
```math
2\int_JN'(E)\,dE=\sum_{i\in\{0,1\}}𝐄\langle\delta_i,1_J(H)\delta_i\rangle\ge\frac{𝐏(𝒟)}{32Q_1}.\qquad(7.1)
```

*(ii) $`𝐏(𝒟)\ge c_1\delta`$ with $`c_1>0`$ independent of $`\delta`$.* The measure $`B\mapsto𝐏(\theta^R\in B,𝒲^R)`$ is $`\le\nu_{E_0}^*`$, so it has a density $`h^R`$, $`0\le h^R\le f^*`$, $`\int(f^*-h^R)\le\epsilon_*`$; similarly $`𝐏(\theta^L\in B,𝒲^L)=\int_Bh^L`$, $`0\le h^L\le f`$, $`\int(f-h^L)\le\epsilon_*`$. By Chebyshev's inequality $`\{f-h^L>\frac q2\}`$ and $`\{f^*-h^R>\frac q2\}`$ have measure at most $`2\epsilon_*/q=0.05\pi`$ each, so the set $`Z=\{h^L\ge\frac q2,h^R\ge\frac q2\}`$ has measure at least $`0.8\pi`$, and $`|Z\cap(Z-h)|\ge0.6\pi`$ for every $`h\in𝕋`$. The pair $`(\theta^R,1_{𝒲^R})`$ depends on $`V_1,\dots,V_M,y`$, and $`(\theta^L,1_{𝒲^L})`$ on $`V_{-M+1},\dots,V_0,y'`$; so they are independent and
```math
𝐏(𝒟)=\iint_{|\sin(\theta-\theta')|\le\delta}h^L(\theta)h^R(\theta')\,d\theta\,d\theta'\ge\frac{q^2}4\int_{-\delta}^\delta|Z\cap(Z-h)|\,dh\ge\frac{q^2}4\cdot2\delta\cdot0.6\pi .
```
From (7.1) the mean of $`N'`$ over $`J`$ is at least a positive constant independent of $`\delta`$. Let $`\delta\to0`$ and use the continuity of $`N'`$. ∎

## 8. Proof of Theorem 2(b)

Fix $`|E_0|<2+\lambda`$. (In this section $`f`$, $`f_\zeta`$ are test functions on $`ℝ`$; the densities $`f_E`$ do not occur.) For a box $`\Lambda`$ put $`\xi_\Lambda=\sum_{E\in\mathrm{spec}\,H_\Lambda}\delta_{n(E-E_0)}`$ (it depends on $`n`$), so $`\xi_n=\xi_{[1,n]}`$. Let $`\ell=\lfloor n^{2/5}\rfloor`$ and divide $`[1,n]`$ into $`m=\lfloor n/\ell\rfloor`$ consecutive boxes $`\Lambda_1,\dots,\Lambda_m`$ with $`\ell\le|\Lambda_p|<2\ell`$. The processes $`\xi_{\Lambda_1},\dots,\xi_{\Lambda_m}`$ are independent. For $`\zeta=\sigma+i\varsigma`$, $`\varsigma>0`$, let
```math
f_\zeta(x)=\mathrm{Im}\frac1{x-\zeta}=\frac\varsigma{(x-\sigma)^2+\varsigma^2},\qquad z_n=E_0+\zeta/n .
```
Then $`\xi_\Lambda(f_\zeta)=\frac1n\sum_{j\in\Lambda}\mathrm{Im}\,G_\Lambda(j,j;z_n)`$.

**8.1. Decoupling.** *For $`n\ge n(\zeta,E_0)`$ and every box $`\Lambda\subset[1,n]`$ with* $`|\Lambda|\ge\ell`$
```math
𝐄\Big|\xi_\Lambda(f_\zeta)-\frac1n\sum_{j\in\Lambda}\mathrm{Im}\,G(j,j;z_n)\Big|\le C_\zeta\big(|\Lambda|n^{-2}+n^{-3/4}\log n\big).\qquad(8.1)
```
Indeed, for large $`n`$ we have $`\mathrm{Re}\,z_n\in\Sigma`$, $`\eta_n:=\varsigma/n\le\frac12`$ and $`\ell\ge K_1\log(1/\eta_n)`$. For the sites $`j\in\Lambda`$ at distance $`\ge K\log n`$ from $`ℤ\setminus\Lambda`$, Lemma 6 gives $`𝐄|G_\Lambda(j,j;z_n)-G(j,j;z_n)|\le C\varsigma^{-2}n^{2-cK}\le n^{-1}`$ if $`cK\ge4`$ and $`n`$ is large. There are at most $`2K\log n+2`$ other sites in $`\Lambda`$, and for them $`𝐄|G_\Lambda(j,j;z_n)|\le C\eta_n^{-1/4}=C\varsigma^{-1/4}n^{1/4}`$ by Lemma 5 and $`𝐄\,\mathrm{Im}\,G(j,j;z_n)\le\pi D`$ by (1.3).

Apply (8.1) to $`[1,n]`$ and to $`\Lambda_1,\dots,\Lambda_m`$, $`m\le n/\ell`$:
```math
𝐄\Big|\xi_n(f_\zeta)-\sum_p\xi_{\Lambda_p}(f_\zeta)\Big|\le C_\zeta\Big(\frac2n+\Big(1+\frac n\ell\Big)n^{-3/4}\log n\Big)\longrightarrow0,\qquad(8.2)
```
since $`n^{1/4}\log n/\ell\to0`$. By (1.3) and the continuity of $`N'`$, $`\frac1n\sum_{j=1}^n𝐄\,\mathrm{Im}\,G(j,j;z_n)=\int\frac{\eta_nN'(E)\,dE}{(E-\mathrm{Re}z_n)^2+\eta_n^2}\to\pi N'(E_0)`$; so
```math
\sum_p𝐄\,\xi_{\Lambda_p}(f_\zeta)\longrightarrow\pi N'(E_0)=N'(E_0)\int_{ℝ}f_\zeta\,dx,\qquad\max_p𝐄\,\xi_{\Lambda_p}(f_\zeta)\le\frac{2\ell\,\pi D}n+o(1)\longrightarrow0 .\qquad(8.3)
```

**8.2. Extension to $`f\in C_c(ℝ)`$.** *For every $`f\in C_c(ℝ)`$ and $`\epsilon>0`$ there is a finite real linear combination $`g`$ of functions $`f_\zeta`$ with $`|f(x)-g(x)|\le\epsilon f_{\mathrm i}(x)`$ for all $`x`$, where $`f_{\mathrm i}(x)=1/(1+x^2)`$ is the function $`f_\zeta`$ with $`\zeta=\mathrm i=\sqrt{-1}`$.* Let $`\mathrm{supp}\,f\subset[-a,a]`$, $`a\ge1`$, and $`f^{(\varsigma)}(x)=\frac1\pi\int f(t)f_{t+i\varsigma}(x)\,dt`$ (Poisson integral). For $`|x|\le2a`$, $`f^{(\varsigma)}\to f`$ uniformly as $`\varsigma\to0`$; for $`|x|>2a`$, $`f(x)=0`$ and $`|f^{(\varsigma)}(x)|\le\frac{4\varsigma}{\pi x^2}\|f\|_{L^1}`$. So $`\sup_x(1+x^2)|f^{(\varsigma)}(x)-f(x)|\to0`$. For fixed $`\varsigma`$ the functions $`(1+x^2)f_{t+i\varsigma}(x)`$, $`|t|\le a`$, are bounded and Lipschitz continuous in $`t`$ uniformly in $`x\inℝ`$, so the Riemann sums of $`\frac1\pi\int f(t)f_{t+i\varsigma}(x)\,dt`$ converge uniformly in $`x`$ with the weight $`1+x^2`$.

Since $`𝐄\xi_n(f_{\mathrm i})`$ and $`\sum_p𝐄\xi_{\Lambda_p}(f_{\mathrm i})`$ are bounded by (8.2) and (8.3), it follows that (8.2) and (8.3) hold for all $`f\in C_c(ℝ)`$:
```math
𝐄\Big|\xi_n(f)-\sum_p\xi_{\Lambda_p}(f)\Big|\to0,\qquad\sum_p𝐄\,\xi_{\Lambda_p}(f)\to N'(E_0)\int f\,dx,\qquad\max_p𝐄\,\xi_{\Lambda_p}(|f|)\to0 .\qquad(8.4)
```

**8.3. Laplace functionals.** Let $`f\in C_c(ℝ)`$, $`f\ge0`$, $`\mathrm{supp}\,f\subset[-a,a]`$, and $`X_p=\xi_{\Lambda_p}([-a,a])`$. For points $`x_1,x_2,\dots`$ of $`\xi_{\Lambda_p}`$,
```math
0\le\sum_k(1-e^{-f(x_k)})-\Big(1-e^{-\sum_kf(x_k)}\Big)\le X_p1_{\{X_p\ge2\}} ,
```
because the middle expression is $`0`$ if at most one point lies in $`[-a,a]`$, and is at most $`\sum_k(1-e^{-f(x_k)})\le X_p`$ in general. Now $`X_p\le|\Lambda_p|<2\ell`$, and $`X_p\ge2`$ means that $`H_{\Lambda_p}`$ has two eigenvalues in $`[E_0-\frac an,E_0+\frac an]`$, an interval of length less than $`\frac12`$ for $`n>4a`$. For these $`n`$ Theorem 1 gives
```math
\sum_p𝐄[X_p;X_p\ge2]\le\frac n\ell\cdot2\ell\cdot C_a\Big(\frac{\ell^2}{n^2}+\frac{\log^2n}{n^{3/2}}\Big)\le C_a\Big(n^{-1/5}+n^{-1/2}\log^2n\Big)\to0 .
```
Put $`b_p=1-𝐄e^{-\xi_{\Lambda_p}(f)}`$. By (8.4), applied to $`1-e^{-f}\in C_c(ℝ)`$, $`\sum_pb_p\to N'(E_0)\int(1-e^{-f})\,dx`$, and $`0\le\max_pb_p\le\max_p𝐄\xi_{\Lambda_p}(f)\to0`$. By independence
```math
𝐄\exp\Big(-\sum_p\xi_{\Lambda_p}(f)\Big)=\prod_p(1-b_p)\longrightarrow\exp\Big(-N'(E_0)\int(1-e^{-f})\,dx\Big),
```
and by the first relation in (8.4) and $`|e^{-s}-e^{-t}|\le|s-t|`$ ($`s,t\ge0`$) the limit of $`𝐄e^{-\xi_n(f)}`$ is the same. The right-hand side is the Laplace functional of the Poisson process $`\xi`$ with intensity $`N'(E_0)dx`$. Convergence of the Laplace functionals for all $`0\le f\in C_c(ℝ)`$ is convergence in law of the point processes in the vague topology. (Applied to $`\sum_it_if_i`$ it gives convergence of the joint Laplace transforms, hence of the joint laws, of $`(\xi_n(f_1),\dots,\xi_n(f_k))`$. Since $`𝐄\xi_n(f)\to N'(E_0)\int f`$, one may squeeze indicator functions between continuous functions, and so for disjoint bounded intervals $`B_1,\dots,B_k`$ the vector $`(\xi_n(B_1),\dots,\xi_n(B_k))`$ converges in law to a vector of independent Poisson variables with means $`N'(E_0)|B_i|`$.) ∎

## 9. What this does and does not settle

* **Settled (given (G)):** the two-eigenvalue estimate for all $`0<|\lambda|\le\lambda_0`$, all boxes and all intervals $`I\subsetℝ`$, $`0<|I|<\frac12`$, with exponent $`\beta=\frac12`$ and a second term that does not grow with $`|\Omega|`$; positivity of the density of states in the whole open interval $`(-2-|\lambda|,2+|\lambda|)`$; Poisson statistics at every energy of this interval, with intensity $`N'(E_0)dx`$.
* **What is used of (G):** uniqueness of $`\nu_E`$ and absence of atoms; $`\sup_{E\in\Sigma}\|f_E\|_{L^4}<\infty`$ for the given $`\lambda`$; $`N\in C^1(ℝ)`$ (Theorem 1 uses only that $`N`$ is Lipschitz, in (1.3); the continuity of $`N'`$ is used only at the point $`E_0`$, in 7.2 and before (8.3)). The continuity of $`E\mapsto f_E`$ is not used. The exponent $`\frac34`$ in (1.2) is $`1-\frac14`$; with a bound in $`L^p`$, $`2<p<\infty`$, instead of $`L^4`$ the same proof gives the second term $`C\log^2(1/|I|)\,|I|^{2-2/p}`$. The case $`p=2`$ would not suffice for this argument.
* **Not settled:** (G) itself is taken as given. (It can only hold for $`\lambda_0<0.109`$: if $`E+\lambda=2\cosh\kappa>2`$, the attracting fixed point $`\theta_-`$ of $`A_-(E)`$ satisfies $`\nu_E(B_r(\theta_-))\ge cr^{\log2/(2\kappa)}`$ by stationarity, while an $`L^4`$ density gives $`\le Cr^{3/4}`$; so $`\kappa\le\frac23\log2`$, and at $`E=2+\lambda`$ this reads $`2+2\lambda\le2^{2/3}+2^{-2/3}<2.218`$.) The constants depend on $`\lambda`$ and are not controlled as $`\lambda\to0`$. Nothing is claimed for $`|\lambda|>\lambda_0`$. No claim is made that the second term in Theorem 1 is optimal, and no rate is given in Theorem 2(b). At the two edges $`E_0=\pm(2+|\lambda|)`$ Theorem 2 says nothing. There $`N'(E_0)=0`$, and $`\xi_n`$ converges to the empty process: at $`E_0=2+|\lambda|`$ take $`\zeta=-1+\mathrm i`$ in Section 8; then $`\mathrm{Re}\,z_n=E_0-\frac1n\in\Sigma`$, so (8.1) for $`\Lambda=[1,n]`$ and the limit before (8.3) hold with the same proofs, $`𝐄\,\xi_n(f_\zeta)\to\pi N'(E_0)=0`$, and $`f_\zeta`$ is bounded below by a positive constant on every bounded interval; at $`E_0=-2-|\lambda|`$ take $`\zeta=1+\mathrm i`$. For $`|E_0|>2+|\lambda|`$ there is no eigenvalue near $`E_0`$.

**Numerical checks (not part of the proof).** The deterministic statements, namely Lemma 3, the constant of Lemma 4, (4.2) and the first passage structure used in Section 6, were tested on random samples without any violation.

**Credits.** The estimate of Theorem 1 is the form proved by J. Bourgain for Hölder regular site laws (arXiv:1308.4905v1, 22 August 2013, Proposition 4, formula (1.14)); in Section 5 of that paper he writes that one could conjecture it for the Bernoulli model in one dimension at small disorder. For small $`\lambda`$ with certain algebraic properties and energies in $`[-2+\delta_0,2-\delta_0]`$ he proved the weaker bound $`CN^2\delta^2+C\delta\log(N+\frac1\delta)`$ for $`\Omega=[1,N]`$, $`I=[E_0-\delta,E_0+\delta]`$, $`\log\frac1\delta<c\sqrt N`$, and Poisson statistics (arXiv:1308.4562v1, 21 August 2013, Proposition 5, formula (4.14), and Proposition 2). He also says there that, roughly speaking, bounded densities of the $`\nu_E`$ and a density of states $`N'`$ of class $`C^1`$ suffice for his analysis (Section 1), and that one could conjecture the Poisson statistics for all small $`\lambda`$ (after Proposition 2). So, once (G) is available, part (2) is close to what his method gives; the proof here is a different one, needs only $`L^4`$ densities and a continuous $`N'`$, and covers all energies in the interior of $`\Sigma`$. That in dimension one a Wegner estimate and localization imply a Minami-type estimate, without a density of the site law, is due to F. Klopp (arXiv:1101.0900v4, 22 January 2012, Theorem 1.1, for Schrödinger operators on the line; in Section 1.1 he notes that for the Bernoulli-Anderson model it was the Wegner estimate that was missing). Its deterministic core (Theorem 2.1 there: two eigenvalues in $`[E-\varepsilon,E+\varepsilon]`$ on $`[0,\ell]`$ force one eigenvalue in a window larger by the factor $`\ell^4/\varepsilon_0`$ on each of two disjoint pieces) is close in spirit to Lemmas 3 and 4 here, which lose only a constant factor. These three papers were consulted only after the proof had been found, for these credits. The scheme of Section 8 (independent boxes, resolvents as test functions) is Minami's; Step 1 of Lemma 1 is Furstenberg's entropy argument, (4.2) is Löwner's lemma, and the iteration in 7.1(iii) is that of Shimizu and Leutbecher (these names are given from general knowledge; no source was consulted). The first passage argument (Proposition 8 and (6.1)), which gives the two-eigenvalue bound as the square of a one-eigenvalue bound, uniformly up to the edges, was found here; I do not know whether it is in the literature.
