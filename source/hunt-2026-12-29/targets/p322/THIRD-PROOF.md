*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build) that was given only the two statements and the theorem (G), which is the theorem of `papers/p183-lipschitz-density-of-states-anderson-bernoulli.pdf`. It is the second of two independent proofs from the statement alone (the first is `SECOND-PROOF.md`). Its author did not see the note, the paper, the reports or the other proof in this folder. This text was not audited. sha256 of the original file: e59e96e76c3e535a05f97223062d786b6fe6ba507f94a4c504c3292095801f5d; only names of files are changed here. The proofs are unrefereed and have not been checked by a human.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# Two close eigenvalues and Poisson statistics for the one-dimensional Bernoulli-Anderson model at small disorder

30 December 2026. Independent proof from the statement alone: apart from the task and a file of rules no internal file of the
project was opened, and Y. Han, arXiv:2610.21268, was neither used nor opened.

**Verdict.** (1): RECONSTRUCTED, for all boxes and all intervals of the real line (edges included), in a stronger form (Theorem 1).
(2): RECONSTRUCTED, in a stronger form: for every $`0<|\lambda|\le\lambda_0`$ and every E<sub>0</sub> in the open interval
$`(-2-|\lambda|,2+|\lambda|)`$ (Theorem 2). Both are proved from the given theorem (G) below, which is not proved here.

## 0. Setting and results

$`(Hu)_j=u_{j+1}+u_{j-1}+\lambda V_ju_j`$ on $`\ell^2(ℤ)`$, $`V_j=\pm1`$ independent and fair, $`\lambda\inℝ\setminus\{0\}`$.
H<sub>Ω</sub> is the restriction to a box Ω (a finite interval of ℤ with $`|\Omega|\ge1`$ sites) with zero boundary conditions, and
$`N_\Omega(I)`$ is the number of eigenvalues of H<sub>Ω</sub> in I. $`N(E)=\lim_n\frac1n𝐄 N_{[1,n]}((-\infty,E])`$ is the integrated density
of states. Let
```math
A_v(e)=\begin{pmatrix}e-\lambda v&-1\\1&0\end{pmatrix}\ (v=\pm1),\qquad E_*:=2+|\lambda| ,
```
and let ν<sub>E</sub> be the unique probability measure on the projective line $`ℙ^1`$ with
$`\nu_E=\frac12\big(A_+(E)_*\nu_E+A_-(E)_*\nu_E\big)`$. 𝐏, 𝐄 denote probability and expectation, |B| the Lebesgue measure of B.

**Given theorem (G).** *There are absolute constants $`\lambda_0\in(0,1/2)`$ and C<sub>\*</sub> such that for $`0<|\lambda|\le\lambda_0`$ and
$`|E|\le E_*`$ the measure ν<sub>E</sub> (which exists, is unique and has no atoms) has a density f<sub>E</sub> with respect to dθ on $`ℝ/\piℤ`$ with
$`\|f_E\|_{L^2},\|f_E\|_{L^4}\le|\lambda|^{-C_*}`$; $`E\mapsto f_E`$ is continuous into L<sup>2</sup>; N is continuously differentiable on ℝ.*

**Theorem 1.** *Let $`0<|\lambda|\le\lambda_0`$. There is $`C=C(\lambda)`$ such that for every box Ω, every interval
$`I\subsetℝ`$ with $`0<|I|<1/2`$ and every integer m ≥ 2*
```math
𝐏\big(H_\Omega\text{ has at least }m\text{ eigenvalues in }I\big)\ \le\ \Big(C\big(|\Omega||I|+|I|^{3/4}\big)\Big)^m .\qquad(0.1)
```

For m = 2 the right side is at most $`2C^2|\Omega|^2|I|^2+2C^2|I|^{3/2}`$. Since $`|\Omega|\ge1`$ and $`\log(|\Omega|+1/|I|)\ge\log3>1`$, this is at most
$`2C^2|\Omega|^2|I|^2+2C^2|\Omega|\log^2(|\Omega|+1/|I|)\,|I|^{1+\beta}`$ with $`\beta=\frac12`$. **This is statement (1), for all intervals of the
line**; in (0.1) the second term has neither the factor |Ω| nor the logarithm. (For m = 2 only Steps 1 and 2 of Section 5 are needed.)

**Corollary (second factorial moment, as in Minami's inequality).** *For $`0<|\lambda|\le\lambda_0`$ there is $`C'=C'(\lambda)`$ such that for all boxes and all intervals with
$`0<|I|<1/2`$: $`\ 𝐄\big[N_\Omega(I)(N_\Omega(I)-1)\big]\le C'\big(|\Omega||I|+|I|^{3/4}\big)^2`$.*

**Theorem 2.** *Let $`0<|\lambda|\le\lambda_0`$ and $`|E_0|<2+|\lambda|`$. Then $`N'(E_0)>0`$, and if $`E_{1,n}<\dots<E_{n,n}`$ are the eigenvalues
of $`H_{\{1,\dots,n\}}`$, then $`\sum_j\delta_{n(E_{j,n}-E_0)}`$ converges in law, as n → ∞, to the Poisson process on ℝ
with intensity $`N'(E_0)\,dx`$.*

**This contains statement (2), with $`\lambda_1(\gamma)=\lambda_0`$ for every $`\gamma\in(0,2)`$.** Convergence in law is meant for
random elements of the space of locally finite measures on ℝ with the vague topology; equivalently
$`𝐄 e^{-\xi_n(\phi)}\to𝐄 e^{-\xi(\phi)}`$ for all continuous ϕ ≥ 0 with compact support. (This criterion is standard. In our case it is also clear
directly: $`𝐄\xi_n(U)`$ is bounded for every bounded U, see (8.3), so the laws of the ξ<sub>n</sub> are tight, and the Laplace functional determines the law of a
random measure.)

The smallness of λ cannot be dropped: by Proposition 16 in Section 9, statement (1) for all intervals is false for every $`|\lambda|>\frac14`$.

*Idea.* Follow the direction $`x_k(e)`$ of the solution started at the left end of the box when e runs through I, and let
ℓ<sub>k</sub> be the length of the arc it runs through; let $`\ell_k^+`$ be the same for solutions started at the right end. Left and right
directions turn in opposite senses, and two eigenvalues in I force $`\ell_k+\ell_k^+\ge\pi`$ at *every* site k. Stop at the first k with
$`\ell_k\ge\pi/2`$. Then $`\ell_{k-1}<\pi/2`$, so $`\ell^+_{k-1}>\pi/2`$, and this second event depends only on signs that have not been used, except
for one common sign. So the probability is at most twice the square of the probability of *one* long arc. That probability is estimated in Section 3
by an exact counting formula; this uses only that ν<sub>E</sub> has a density whose L<sup>2</sup> and L<sup>4</sup> norms are bounded uniformly in $`|E|\le E_*`$. No localization
theorem is used.

## 1. Phases: deterministic facts

In this section $`V_1,V_2,\dots`$ are arbitrary given signs.

**1.1. Directions.** A direction $`x=ℝ(p,q)^T\inℙ^1`$ is described by $`t(x)=p/q\inℝ\cup\{\infty\}`$ and by
$`\varphi(x)\inℝ/\piℤ`$ with $`t=\tan\varphi`$. If $`x=ℝ(\cos\theta,\sin\theta)^T`$ then $`\varphi=\frac\pi2-\theta`$; hence
densities with respect to dθ and dφ have the same L<sup>p</sup> norms, and (G) may be used in the coordinate φ.
$`|x-y|\in[0,\frac\pi2]`$ is the distance in $`ℝ/\piℤ`$, and $`d(x,y):=|\sin(\varphi(x)-\varphi(y))|`$, so
$`\frac2\pi|x-y|\le d(x,y)\le|x-y|`$. Let
```math
w:=ℝ(1,0)^T\ (t=\infty,\ \varphi=\tfrac\pi2),\qquad z:=ℝ(0,1)^T\ (t=0,\ \varphi=0).
```

If $`u_{j+1}+u_{j-1}+\lambda V_ju_j=eu_j`$ then $`(u_{j+1},u_j)^T=A_{V_j}(e)(u_j,u_{j-1})^T`$. In the coordinate t the matrix $`A_v(e)`$
acts as
```math
t\mapsto e-\lambda v-\frac1t,\qquad(1.1)
```
that is, as $`\varphi\mapsto\varphi+\frac\pi2`$ followed by the shift $`t\mapsto t+(e-\lambda v)`$.

**1.2. Lifts.** For $`s\inℝ`$ let $`\tau_s:ℝ\toℝ`$ be the increasing homeomorphism that fixes every point of
$`\frac\pi2+\piℤ`$ and satisfies $`\tan\tau_s(\varphi)=\tan\varphi+s`$ elsewhere (each interval between neighbouring fixed points is
mapped onto itself). Put
```math
\tilde A_v(e)\varphi:=\tau_{e-\lambda v}\big(\varphi+\tfrac\pi2\big).
```
This is a lift of the action of $`A_v(e)`$ to ℝ; it is a real-analytic function of $`(e,\varphi)`$, and

* (L1) $`\tilde A_v(e)`$ is an increasing homeomorphism of ℝ and commutes with $`\varphi\mapsto\varphi+\pi`$;
* (L2) $`\partial_e\big(\tilde A_v(e)\varphi\big)=\cos^2(\tilde A_v(e)\varphi)\in[0,1]`$. Hence
  $`0\le\tilde A_v(e')\varphi-\tilde A_v(e)\varphi\le e'-e`$ for $`e\le e'`$.

For $`0\le i\le k`$ let $`M_{i,k}(e)=A_{V_k}(e)\cdots A_{V_{i+1}}(e)`$, with the lift
$`\tilde M_{i,k}(e)=\tilde A_{V_k}(e)\cdots\tilde A_{V_{i+1}}(e)`$ ($`M_{i,i}=1`$).

*Left phases.* Given a direction x<sub>0</sub> with a lift $`\varphi_0\inℝ`$, put $`x_k(e)=M_{0,k}(e)x_0`$ and
$`\Phi_k(e)=\tilde M_{0,k}(e)\varphi_0`$. By (L1), (L2) Φ<sub>k</sub> is a smooth nondecreasing function of e. For an interval I with end points
a < b put
```math
\ell_k(I)=\ell_k(I;x_0):=\Phi_k(b)-\Phi_k(a)\ge0 ,\qquad \ell_0(I)=0.
```

*Right phases.* Given n and a direction y<sub>n</sub> with lift ψ<sub>n</sub>, put for $`0\le k\le n`$: $`y_k(e)=M_{k,n}(e)^{-1}y_n`$ and
$`\Psi_k(e)=\tilde M_{k,n}(e)^{-1}\psi_n`$. This is continuous and nonincreasing in e. Put
$`\ell_k^+(I)=\ell^+_k(I;y_n):=\Psi_k(a)-\Psi_k(b)\ge0`$, so $`\ell^+_n(I)=0`$.

These lengths do not depend on the choice of the lifts. $`\ell_k(I)`$ depends only on $`V_1,\dots,V_k`$ (and x<sub>0</sub>), and $`\ell_k^+(I)`$ only on
$`V_{k+1},\dots,V_n`$ (and y<sub>n</sub>).

**1.3. Eigenvalues.** Let $`x_0=w`$ and $`y_n=z`$. A number e is an eigenvalue of $`H_{[1,n]}`$ iff the solution with $`u_0=0,u_1=1`$ has
$`u_{n+1}=0`$, i.e. iff $`x_n(e)=z`$, i.e. iff $`x_k(e)=y_k(e)`$ for one (equivalently, for every) $`k\in\{0,\dots,n\}`$, i.e. iff
$`\Phi_k(e)-\Psi_k(e)\in\piℤ`$.

**Lemma 1.** *Let $`x_0=w`$, $`y_n=z`$.*
*(a) If $`H_{[1,n]}`$ has at least m ≥ 1 eigenvalues in the interval I, then $`\ell_k(I)+\ell^+_k(I)\ge(m-1)\pi`$ for every $`k=0,1,\dots,n`$.*
*(b) For $`E_1<E_2`$ the number of eigenvalues of $`H_{[1,n]}`$ in $`(E_1,E_2]`$ is
$`\#\big((\Phi_n(E_1),\Phi_n(E_2)]\cap\piℤ\big)`$.*

*Proof.* (a) $`\Phi_k-\Psi_k`$ is nondecreasing and has values in πℤ at the eigenvalues. It has different values at different
eigenvalues $`e_1<e_2`$: otherwise it would be constant on $`[e_1,e_2]`$, and every point of $`[e_1,e_2]`$ would be an eigenvalue. So over I
it increases by at least $`(m-1)\pi`$, and this increase is $`\ell_k(I)+\ell_k^+(I)`$.
(b) $`\Phi_1(e)=\tau_{e-\lambda V_1}(\pi)`$ is strictly increasing in e since $`\tan\Phi_1(e)=e-\lambda V_1`$; by (L1), (L2) and induction
Φ<sub>n</sub> is strictly increasing and continuous. So $`e\mapsto\Phi_n(e)`$ is a bijection of $`(E_1,E_2]`$ onto $`(\Phi_n(E_1),\Phi_n(E_2)]`$, and e
is an eigenvalue iff $`\Phi_n(e)\in\piℤ`$. □

**1.4. Counting by sites.** For $`E_1<E_2`$, directions $`x_0,\xi`$ and k ≥ 1 put
```math
𝒩_k(x_0,\xi;E_1,E_2):=\#\Big(\big(\Phi_k(E_1),\Phi_k(E_2)\big]\cap(\hat\xi+\piℤ)\Big),
```
where $`\hat\xi\inℝ`$ is a lift of ξ (the choice of the lifts does not matter), and $`𝒩_0:=0`$. By Lemma 1(b)
$`𝒩_n(w,z;E_1,E_2)=N_{[1,n]}((E_1,E_2])`$.

**Lemma 2.** *Let $`\eta:=E_2-E_1\in(0,\pi)`$, let $`\xi_j:=M_{j,k}(E_1)^{-1}\xi`$ for $`0\le j\le k`$, and let $`\mathrm{arc}_j`$ be the image in
$`ℝ/\piℤ`$ of the interval $`\big(\tilde A_{V_j}(E_1)\Phi_{j-1}(E_2),\ \tilde A_{V_j}(E_2)\Phi_{j-1}(E_2)\big]`$, $`1\le j\le k`$. Then*
```math
𝒩_k(x_0,\xi;E_1,E_2)=\sum_{j=1}^k𝟏\{\xi_j\in\mathrm{arc}_j\}.\qquad(1.2)
```
*$`\mathrm{arc}_j`$ has length at most η and its upper end point is $`x_j(E_2)`$; it depends only on $`x_0,V_1,\dots,V_j`$, while ξ<sub>j</sub> depends
only on $`\xi,V_{j+1},\dots,V_k`$. In the coordinate t: $`\mathrm{arc}_j=\{t:\ t_j-\eta<t\le t_j\}`$ with $`t_j=t(x_j(E_2))`$ if $`t_j\ne\infty`$, and
$`\mathrm{arc}_j=\emptyset`$ if $`t_j=\infty`$.*

*Proof.* Put $`\Phi^{(j)}:=\tilde M_{j,k}(E_1)\tilde M_{0,j}(E_2)\varphi_0`$, $`0\le j\le k`$ (energy E<sub>2</sub> at the first j sites, E<sub>1</sub> at the
others). Then $`\Phi^{(0)}=\Phi_k(E_1)`$, $`\Phi^{(k)}=\Phi_k(E_2)`$, and
```math
\Phi^{(j-1)}=\tilde M_{j,k}(E_1)\,\tilde A_{V_j}(E_1)\Phi_{j-1}(E_2)\ \le\ \tilde M_{j,k}(E_1)\,\tilde A_{V_j}(E_2)\Phi_{j-1}(E_2)=\Phi^{(j)} .
```
So $`(\Phi_k(E_1),\Phi_k(E_2)]`$ is the disjoint union of the intervals $`(\Phi^{(j-1)},\Phi^{(j)}]`$. Apply the increasing bijection
$`\tilde M_{j,k}(E_1)^{-1}`$, which commutes with the translation by π: the number of points of $`\hat\xi+\piℤ`$ in
$`(\Phi^{(j-1)},\Phi^{(j)}]`$ is the number of points of $`\hat\xi_j+\piℤ`$, $`\hat\xi_j=\tilde M_{j,k}(E_1)^{-1}\hat\xi`$, in
$`(\tilde A_{V_j}(E_1)\Phi_{j-1}(E_2),\tilde A_{V_j}(E_2)\Phi_{j-1}(E_2)]`$. By (L2) this interval has length at most η < π, so the number
is $`𝟏\{\xi_j\in\mathrm{arc}_j\}`$. The last statement is (1.1): the two end points are, in the coordinate t,
$`E_i-\lambda V_j-1/t(x_{j-1}(E_2))`$, $`i=1,2`$. (If $`t(x_{j-1}(E_2))=0`$, both end points of the interval are the same point of $`\frac\pi2+\piℤ`$ and the arc is empty;
otherwise both lie strictly between two neighbouring points of $`\frac\pi2+\piℤ`$.) □

Three consequences of (1.2):

* (1.3) if $`\xi_{j}=M_{j,k}(E_1)^{-1}\xi_k`$ for j ≤ k, then $`𝒩_j(x_0,\xi_j;E_1,E_2)\le𝒩_k(x_0,\xi_k;E_1,E_2)`$ for j ≤ k;
* (1.4) for $`k=k_1+k_2`$: $`𝒩_{k}(x_0,\xi;E_1,E_2)=𝒩_{k_1}(x_0,\xi_{k_1};E_1,E_2)+𝒩'_{k_2}(x_{k_1}(E_2),\xi;E_1,E_2)`$, where
  𝒩′ is formed with the signs $`V_{k_1+1},\dots,V_{k_1+k_2}`$ (split the sum (1.2) at $`j=k_1`$);
* (1.5) $`|𝒩_k(x_0,\xi;E_1,E_2)-𝒩_k(x_0,\xi';E_1,E_2)|\le1`$ and $`|𝒩_k(x_0,\xi;E_1,E_2)-𝒩_k(x_0',\xi;E_1,E_2)|\le1`$.
  (The numbers of points of two translates of πℤ in the same interval $`(\alpha,\beta]`$ differ by at most one. For the second
  inequality choose lifts $`\varphi_0\le\varphi_0'<\varphi_0+\pi`$; then $`\Phi_k(E_i)\le\Phi_k'(E_i)<\Phi_k(E_i)+\pi`$, and
  $`𝒩_k=F(\Phi_k(E_2))-F(\Phi_k(E_1))`$ with $`F(s)=\lfloor(s-\hat\xi)/\pi\rfloor`$, where $`F(\Phi'_k(E_i))-F(\Phi_k(E_i))\in\{0,1\}`$.)

**1.5. A long arc becomes almost a full turn when the energy interval is enlarged.**

**Lemma 3.** *Let $`c,\delta\in(0,\pi)`$ and $`\hat C>\max\{1,\frac{18}c\cot\frac\delta2\}`$. Let a < b, $`h=b-a`$, $`\bar e=\frac{a+b}2`$. If
$`\ell_k([a,b];x_0)\ge c`$, then $`\ell_k([\bar e-\hat Ch,\bar e+\hat Ch];x_0)\ge\pi-\delta`$.*

*Proof.* Put $`\hat I=[\bar e-\hat Ch,\bar e+\hat Ch]`$ and suppose that $`\ell_k(\hat I)<\pi-\delta`$. Then $`\Phi_k(\hat I)`$ is an interval of
length less than π−δ, so there is φ<sub>\*</sub> with $`\Phi_k(e)\in[\varphi_*+\frac\delta2,\varphi_*+\pi-\frac\delta2]`$ for all
$`e\in\hat I`$. Let
```math
m(e):=-\cot(\Phi_k(e)-\varphi_*)=\frac{t_k(e)\sin\varphi_*+\cos\varphi_*}{-t_k(e)\cos\varphi_*+\sin\varphi_*},\qquad t_k(e)=t(x_k(e)).
```
On Î the function m is finite and $`|m|\le\cot\frac\delta2`$.

*Claim: $`m(e)=\alpha+\beta e+\sum_{i=1}^r\frac{\rho_i}{p_i-e}`$ with $`\alpha,p_i\inℝ`$, β ≥ 0, $`\rho_i>0`$.* The number $`t_k(e)`$ is
obtained from $`t_0=t(x_0)\inℝ\cup\{\infty\}`$ by $`t_j=e-\lambda V_j-1/t_{j-1}`$; it is the quotient of the two components of $`M_{0,k}(e)(p_0,q_0)^T`$, which are real
polynomials in e without common zeros, since $`\det M_{0,k}=1`$. So m is a rational function with real coefficients
(it is not identically ∞, because it is finite on Î). Let $`ℂ^+`$ be the open upper half plane and
$`K=ℂ^+\cupℝ\cup\{\infty\}`$. If $`\mathrm{Im}\,e>0`$ and $`t_{j-1}\in K`$, then $`-1/t_{j-1}\in K`$ and $`t_j\in K`$; so $`t_k(e)\in K`$, and
$`m(e)\in K`$, because the matrix $`\begin{pmatrix}\sin\varphi_*&\cos\varphi_*\\-\cos\varphi_*&\sin\varphi_*\end{pmatrix}`$ is real with determinant
1\. If m is constant the claim is trivial. Otherwise $`m(ℂ^+)`$ is an open subset of the Riemann sphere contained in K, hence in
the interior $`ℂ^+`$ of K. So m has no pole in $`ℂ^+`$, and by symmetry none in the lower half plane. At a real pole p of
order r we have $`m(e)=c_0(e-p)^{-r}(1+o(1))`$, $`c_0\inℝ\setminus\{0\}`$, and $`\mathrm{Im}\,m\ge0`$ on $`e=p+\epsilon e^{i\vartheta}`$, $`0<\vartheta<\pi`$, gives
$`-c_0\sin(r\vartheta)\ge0`$ for all $`\vartheta\in(0,\pi)`$; so r = 1 and $`c_0<0`$. In the same way, if $`m(e)=c_0e^r(1+o(1))`$ at infinity with
r ≥ 1, then r = 1 and $`c_0>0`$. Subtracting the principal parts we get a constant. This proves the claim.

Since m is finite on Î, $`|p_i-\bar e|>\hat Ch`$ for all i. Let $`e\in[a,b]`$ and $`|e'-\bar e|\le\frac12\hat Ch`$. Then
$`|p_i-e|\ge|p_i-\bar e|-\frac h2\ge\frac12|p_i-\bar e|`$ and $`|p_i-e'|\le\frac32|p_i-\bar e|`$, so
$`(p_i-e)^{-2}\le9(p_i-e')^{-2}`$ and therefore $`m'(e)\le9m'(e')`$, where $`m'(e)=\beta+\sum_i\rho_i(p_i-e)^{-2}\ge0`$. Integrating over e′ we get
```math
\hat Ch\cdot m'(e)\le9\int_{|e'-\bar e|\le\hat Ch/2}m'(e')\,de'\le9\cdot2\cot\tfrac\delta2 .
```
On Î we have $`m'=(1+m^2)\Phi_k'\ge\Phi_k'`$. Hence
$`c\le\Phi_k(b)-\Phi_k(a)\le h\sup_{[a,b]}m'\le\frac{18}{\hat C}\cot\frac\delta2<c`$, a contradiction. □

**1.6. Reflection.** Let σ be the map $`ℝ(p,q)^T\mapstoℝ(q,p)^T`$, i.e. $`t\mapsto1/t`$, $`\varphi\mapsto\frac\pi2-\varphi`$. It is an
isometry of $`ℙ^1`$ which reverses the orientation, $`\sigma w=z`$, and $`\sigma A_v(e)^{-1}\sigma=A_v(e)`$, because
$`A_v(e)^{-1}=\begin{pmatrix}0&1\\-1&e-\lambda v\end{pmatrix}`$. The same is true for the lifts: if $`\tilde\sigma(\varphi)=\frac\pi2-\varphi`$ on ℝ, then
$`\tilde\sigma\circ\tilde A_v(e)^{-1}\circ\tilde\sigma=\tilde A_v(e)`$, because $`\tau_{-s}(-\varphi)=-\tau_s(\varphi)`$.

**Lemma 4.** *Fix n and let $`V'_j:=V_{n+1-j}`$, $`1\le j\le n`$. Quantities formed with V′ are marked by a prime.*
*(a) $`\sigma M_{k,n}(e)^{-1}\sigma=M'_{0,n-k}(e)`$, hence $`\ell^+_k(I;y_n)=\ell'_{n-k}(I;\sigma y_n)`$ for $`0\le k\le n`$.*
*(b) $`𝒩_n(x_0,\xi;E_1,E_2)=𝒩_n'(\sigma\xi,\sigma x_0;E_1,E_2)`$.*

*Proof.* (a) $`\sigma A_{V_{k+1}}^{-1}\cdots A_{V_n}^{-1}\sigma=A_{V_{k+1}}\cdots A_{V_n}=A_{V'_{n-k}}\cdots A_{V'_1}`$. So
$`\sigma y_k(e)=M'_{0,n-k}(e)\sigma y_n`$, and the isometry σ preserves lengths of rotation.
(b) As in (a), for the lifts and with k = 0, $`\Phi'_n(e)=\frac\pi2-\tilde M_{0,n}(e)^{-1}\hat\xi`$ are phases for the left boundary condition σξ and the signs V′. The point
$`\frac\pi2-\varphi_0-i\pi`$ ($`i\inℤ`$) lies in $`(\Phi_n'(E_1),\Phi_n'(E_2)]`$ iff
$`\tilde M_{0,n}(E_2)^{-1}\hat\xi\le\varphi_0+i\pi<\tilde M_{0,n}(E_1)^{-1}\hat\xi`$, i.e. iff $`\Phi_n(E_1)+i\pi<\hat\xi\le\Phi_n(E_2)+i\pi`$. The number of
such i is $`𝒩_n(x_0,\xi;E_1,E_2)`$. □

Let $`\nu_E^+:=\sigma_*\nu_E`$. By $`\sigma A_v^{-1}\sigma=A_v`$ it is the unique probability measure with
$`\nu_E^+=\frac12\sum_v(A_v(E)^{-1})_*\nu_E^+`$. It has the density $`f_E^+:=f_E\circ\sigma`$, with the same L<sup>p</sup> norms as f<sub>E</sub>.

## 2. Contraction and non-concentration

From now on λ with $`0<|\lambda|\le\lambda_0`$ is fixed, and $`D:=\max(1,|\lambda|^{-C_*})`$. The constants $`C_2,C_3,\dots`$ and ρ, and constants
C which may change from line to line, depend only on λ. For $`|e|\le E_*`$ we have $`|e-\lambda v|\le2+2|\lambda|\le3`$, so
$`\|A_v(e)\|=\|A_v(e)^{-1}\|\le\sqrt{11}<4`$.

For a direction x let x̂ be a unit vector in x. For $`g\in SL_2(ℝ)`$ the derivative of the action of g on $`ℙ^1`$ at
x (with respect to φ) is $`\|g\hat x\|^{-2}`$, and since $`d(x,y)=|\det(\hat x,\hat y)|`$,
```math
d(gx,gy)=\frac{d(x,y)}{\|g\hat x\|\,\|g\hat y\|}.\qquad(2.1)
```

**Lemma 5.** *For $`|E|\le E_*`$ we have $`\gamma(E):=\int G_E\,d\nu_E>0`$, where $`G_E(x)=\frac12\sum_{v=\pm1}\log\|A_v(E)\hat x\|`$.*

*Proof.* Write $`f=f_E,\nu=\nu_E,A_v=A_v(E)`$. The measure $`(A_v^{-1})_*\nu`$ has the density
$`h_v(x)=f(A_vx)\|A_v\hat x\|^{-2}`$. Since $`(A_v)_*\nu\le2\nu`$, we have $`f(A_vx)>0`$ for ν-almost every x and
$`\int|\log f(A_vx)|\,d\nu(x)\le2\int|\log f|\,d\nu=2\int f|\log f|\,d\varphi<\infty`$, because $`f|\log f|\le1+f^2`$. By Jensen's
inequality for the probability measure $`\nu=f\,d\varphi`$,
```math
\int\log\frac{h_v}f\,d\nu\ \le\ \log\int_{\{f>0\}}\frac{h_v}f\,f\,d\varphi\ \le\ \log1=0 .\qquad(2.2)
```
Average over v. By stationarity $`\frac12\sum_v\int\log f(A_vx)\,d\nu(x)=\int\log f\,d\nu`$, so the left sides of (2.2) have the average
$`-2\gamma(E)`$. Hence $`\gamma(E)\ge0`$, and if $`\gamma(E)=0`$ then there is equality in (2.2) for both v. By strict concavity of the
logarithm $`h_v/f`$ is then ν-almost everywhere equal to a constant, the constant is 1, and since $`\int h_v=\int f=1`$ we get
$`h_v=f`$ almost everywhere. So ν is invariant under A<sub>+</sub> and A<sub>−</sub>, hence under $`A_+A_-^{-1}`$, which acts by $`t\mapsto t-2\lambda`$ (see
(1.1)). Then all sets $`\{t\in[2|\lambda|i,2|\lambda|(i+1))\}`$, $`i\inℤ`$, have the same ν-measure, which must be 0. So ν is the
point mass at t = ∞, a contradiction. □

**Lemma 6 (uniform contraction).** *There are $`\rho\in(0,1)`$ and $`C_2\ge1`$ such that for all $`|E|\le E_*`$, all N ≥ 0 and all*
$`x,y\inℙ^1`$
```math
𝐏\Big(|M_{0,N}(E)x-M_{0,N}(E)y|>\tfrac\pi2\rho^N\Big)\le C_2\rho^{N/2}.\qquad(2.3)
```
*For $`0\le j\le k`$ the same holds with $`M_{j,k}(E)^{-1}`$ in place of $`M_{0,N}(E)`$ and $`N=k-j`$.*

*Proof.* Let $`x_i=M_{0,i}(E)x`$. Then $`\log\|M_{0,N}(E)\hat x\|=\sum_{i=0}^{N-1}\log\|A_{V_{i+1}}(E)\hat x_i\|`$, so
$`\frac1N𝐄\log\|M_{0,N}(E)\hat x\|=\int G_E\,d\bar\mu_{N,x}`$, where $`\bar\mu_{N,x}`$ is the average of the laws of $`x_0,\dots,x_{N-1}`$. If
$`N_i\to\infty`$, then for any directions $`x^{(i)}`$ every weak limit of $`\bar\mu_{N_i,x^{(i)}}`$ is stationary (one step of the chain changes $`\bar\mu_{N,x}`$ by at most 2/N in total variation, and
the transition operator preserves continuous functions), hence equal to ν<sub>E</sub>. Since
G<sub>E</sub> is continuous, it follows that $`\inf_x\frac1N𝐄\log\|M_{0,N}(E)\hat x\|\to\gamma(E)>0`$. So there is $`N(E)\ge1`$ with
$`\inf_x𝐄\log\|M_{0,N(E)}(E)\hat x\|\ge1`$. For fixed N the function $`(E',x)\mapsto𝐄\log\|M_{0,N}(E')\hat x\|`$ is continuous, so
$`\inf_x𝐄\log\|M_{0,N(E)}(E')\hat x\|\ge\frac12`$ for all E′ in a neighbourhood of E. By compactness of $`[-E_*,E_*]`$ there is a
finite set $`ℳ\subsetℕ`$ such that for every $`E'\in[-E_*,E_*]`$ there is $`N'\inℳ`$ with
$`\inf_x𝐄\log\|M_{0,N'}(E')\hat x\|\ge\frac12`$. Let $`\bar N=\maxℳ`$ and $`𝖻=\bar N\log4`$, so
$`|\log\|M_{0,N'}(E')\hat x\||\le𝖻`$. From $`e^{-s}\le1-s+\frac{s^2}2e^{|s|}`$ with $`s=2\kappa\log\|M_{0,N'}(E')\hat x\|`$,
```math
\sup_x𝐄\|M_{0,N'}(E')\hat x\|^{-2\kappa}\le1-\kappa+2\kappa^2𝖻^2e^{2\kappa𝖻}=:\rho_1<1,
```
if $`\kappa\in(0,\frac12]`$ is chosen small enough, depending on 𝖻 only. By (2.1) and the Cauchy-Schwarz inequality
$`𝐄\,d(M_{0,N'}(E')x,M_{0,N'}(E')y)^\kappa\le\rho_1d(x,y)^\kappa`$ for all x, y. Write $`N=qN'+r`$, $`0\le r<N'`$. Since the factors are independent and
$`d(A_vx,A_vy)\le16\,d(x,y)`$, iteration gives
$`𝐄\,d(M_{0,N}(E')x,M_{0,N}(E')y)^\kappa\le16^{\bar N}\rho_1^{q}\le C_2\rho^N`$ with $`\rho=\rho_1^{1/\bar N}`$, $`C_2=16^{\bar N}/\rho_1`$. By
Markov's inequality $`𝐏(d(M_{0,N}x,M_{0,N}y)>\rho^N)\le C_2\rho^{(1-\kappa)N}\le C_2\rho^{N/2}`$; and $`|x-y|\le\frac\pi2d(x,y)`$. This is (2.3).
Finally $`M_{j,k}(E)^{-1}=\sigma A_{V_{j+1}}(E)\cdots A_{V_k}(E)\sigma`$ has the same law as $`\sigma M_{0,k-j}(E)\sigma`$, and σ is an isometry. □

**Lemma 7 (non-concentration).** *Let $`|E|,|E'|\le E_*`$ and r > 0.*
*(a) $`\nu_E(B)\le D|B|^{1/2}`$ for all Borel sets $`B\subsetℙ^1`$, and $`\nu_E(B)\le D|B|^{3/4}`$; the same for $`\nu_E^+`$.*
*(b) For all N ≥ 0 and $`x,p\inℙ^1`$: $`𝐏(|M_{0,N}(E)x-p|\le r)\le D(2r+\pi\rho^N)^{3/4}+C_2\rho^{N/2}`$. For $`0\le j\le k`$ the same
holds with $`M_{j,k}(E)^{-1}`$ in place of $`M_{0,N}(E)`$ and $`N=k-j`$.*
*(c) If $`\xi\sim\nu_E^+`$ and $`\zeta\sim\nu_{E'}`$ are independent, then $`𝐏(|\xi-\zeta|\le r)\le2D^2r`$.*
*(d) Let Y be a random direction and $`\kappa:=\sup_p𝐏(|Y-p|\le r)`$. If ζ is independent of Y and has the law ν<sub>E</sub> or $`\nu_E^+`$, then
$`𝐏(|Y-\zeta|\le r)\le D(2r)^{3/4}\kappa^{1/4}`$.*

*Proof.* (a) is Hölder's inequality. (b) Let $`\zeta_0\sim\nu_E`$ be independent of the signs. Then $`\zeta_N:=M_{0,N}(E)\zeta_0\sim\nu_E`$, and by
(2.3), applied conditionally on ζ<sub>0</sub>, $`|\zeta_N-M_{0,N}(E)x|\le\frac\pi2\rho^N`$ outside an event of probability at most $`C_2\rho^{N/2}`$. So the
probability in (b) is at most $`\nu_E(\{\zeta:|\zeta-p|\le r+\frac\pi2\rho^N\})+C_2\rho^{N/2}`$; use (a). For the inverse matrices use $`\nu_E^+`$ in the same way.
(c) $`\iint𝟏\{|s|\le r\}f_E^+(y+s)f_{E'}(y)\,dy\,ds\le2r\|f_E^+\|_2\|f_{E'}\|_2`$.
(d) The function $`g(p)=𝐏(|Y-p|\le r)`$ satisfies $`0\le g\le\kappa`$ and $`\int g\,dp\le2r`$. If f is the density of ζ, the probability is
$`\int gf\,dp\le\|f\|_4\big(\int g\cdot g^{1/3}\,dp\big)^{3/4}\le D(2r\,\kappa^{1/3})^{3/4}`$. □

For $`0<\eta\le\frac12`$ let
```math
m_0(\eta):=\Big\lceil\frac{8\log(1/\eta)}{\log(1/\rho)}\Big\rceil\le C\log\frac1\eta,\qquad\text{so that }\rho^{N/2}\le\eta^4\text{ and }\rho^N\le\eta^8\text{ for }N\ge m_0(\eta).\qquad(2.4)
```

**Consequence of (b) and (d).** *There is C<sub>3</sub> with the following property. Let $`0<\eta\le\frac12`$, $`|E|,|E'|\le E_*`$, $`x\inℙ^1`$. For $`0\le N<m_0(\eta)`$ let Y<sub>N</sub> be a random
direction with the law of $`M_{0,N}(E)x`$ or with the law of $`M_{0,N}(E)^{-1}x`$, and let ζ<sub>N</sub> be independent of Y<sub>N</sub>, with law $`\nu_{E'}`$ or $`\nu_{E'}^+`$. Then*
```math
\sum_{0\le N< m_0(\eta)}𝐏(|Y_N-\zeta_N|\le2\eta)\le C_3\,\eta^{3/4}.\qquad(2.5)
```
Indeed, by (b) with $`r=2\eta`$ the number κ of (d) for Y<sub>N</sub> is at most $`C(\eta^{3/4}+\rho^{N/2})`$, so the N-th term is at most
$`C\eta^{3/4}(\eta^{3/16}+\rho^{N/8})`$, and $`m_0(\eta)\eta^{3/16}\le C`$, $`\sum_N\rho^{N/8}\le C`$.

## 3. One long arc

**Lemma 8.** *There is C<sub>4</sub> such that for $`-E_*\le E_1<E_2\le E_*`$ with $`\eta:=E_2-E_1\le\frac12`$, all n ≥ 1 and all directions x<sub>0</sub>: if
$`\xi_n\sim\nu_{E_1}^+`$ is independent of $`V_1,\dots,V_n`$, then*
```math
𝐄\,𝒩_n(x_0,\xi_n;E_1,E_2)\le C_4\big(n\eta+\eta^{3/4}\big).
```

*Proof.* Put $`\xi_j=M_{j,n}(E_1)^{-1}\xi_n`$. Since $`\xi_{j-1}=A_{V_j}(E_1)^{-1}\xi_j`$ and $`\nu_{E_1}^+`$ is stationary for the matrices $`A_v(E_1)^{-1}`$, we have
$`\xi_j\sim\nu_{E_1}^+`$ for all $`0\le j\le n`$; and ξ<sub>j</sub> is independent of $`(V_1,\dots,V_j)`$, hence of $`\mathrm{arc}_j`$ and $`x_j(E_2)`$. By Lemma 2
$`𝐄𝒩_n=\sum_{j=1}^n𝐏(\xi_j\in\mathrm{arc}_j)`$. Since $`\mathrm{arc}_j`$ has length at most η and end point
$`x_j(E_2)=M_{0,j}(E_2)x_0`$, $`\xi_j\in\mathrm{arc}_j`$ implies $`|\xi_j-x_j(E_2)|\le\eta`$.

*Indices $`j<m_0(\eta)`$.* By (2.5) they contribute at most $`C_3\eta^{3/4}`$.

*Indices $`j\ge m_0(\eta)`$.* Let $`\zeta_0\sim\nu_{E_2}`$ be independent of all other variables and $`\zeta_j=M_{0,j}(E_2)\zeta_0\sim\nu_{E_2}`$, which is independent of
ξ<sub>j</sub>. By (2.3), (2.4) $`|\zeta_j-x_j(E_2)|\le\frac\pi2\rho^j\le\eta`$ outside an event of probability at most $`C_2\eta^4`$. So Lemma 7(c) gives
$`𝐏(\xi_j\in\mathrm{arc}_j)\le𝐏(|\xi_j-\zeta_j|\le2\eta)+C_2\eta^4\le(4D^2+C_2)\eta`$. □

**Proposition 9 (one long arc).** *There are $`\hat C\ge1`$ and C<sub>5</sub> with the following property. Let $`I=[a,b]`$, $`h=b-a`$, $`\bar e=\frac{a+b}2`$, and
assume that $`\hat I:=[\bar e-\hat Ch,\bar e+\hat Ch]\subset[-E_*,E_*]`$ and $`2\hat Ch\le\frac12`$. Then for all n ≥ 1 and all* $`x_0\inℙ^1`$
```math
𝐏\Big(\max_{0\le k\le n}\ell_k(I;x_0)\ge\frac\pi2\Big)\le C_5\big(nh+h^{3/4}\big).
```

*Proof.* Let $`\delta:=\frac1{4D^2}`$, so $`\nu^+_E(B)\le\frac12`$ whenever $`|B|\le\delta`$, $`|E|\le E_*`$, by Lemma 7(a). Let Ĉ be the constant of Lemma 3 for
$`c=\frac\pi2`$ and this δ (say $`\hat C=2+12\cot\frac\delta2`$). Let $`E_1<E_2`$ be the end points of Î, $`\eta=2\hat Ch`$, let $`\xi_n\sim\nu_{E_1}^+`$ be
independent of the signs, and $`\xi_k=M_{k,n}(E_1)^{-1}\xi_n`$. As in the last proof $`\xi_k\sim\nu_{E_1}^+`$ is independent of
$`ℱ_k:=\sigma(V_1,\dots,V_k)`$.

Let κ<sub>1</sub> be the smallest k ≤ n with $`\ell_k(I;x_0)\ge\frac\pi2`$ ($`\kappa_1=\infty`$ if there is none). The event $`\{\kappa_1=k\}`$ is in $`ℱ_k`$. On this event
$`\ell_k(\hat I;x_0)\ge\pi-\delta`$ by Lemma 3, so the interval $`(\Phi_k(E_1),\Phi_k(E_2)]`$ has length at least π−δ, and the set of directions ξ
with $`𝒩_k(x_0,\xi;E_1,E_2)=0`$ is empty or an arc of length at most δ; it is $`ℱ_k`$-measurable. Hence
$`𝐏(𝒩_k(x_0,\xi_k;E_1,E_2)\ge1\,|\,ℱ_k)\ge\frac12`$ on $`\{\kappa_1=k\}`$. By (1.3)
$`𝒩_n(x_0,\xi_n;E_1,E_2)\ge𝒩_k(x_0,\xi_k;E_1,E_2)`$. Therefore
```math
𝐄\,𝒩_n(x_0,\xi_n;E_1,E_2)\ \ge\ \sum_{k=1}^n𝐏\big(\kappa_1=k,\ 𝒩_k(x_0,\xi_k;E_1,E_2)\ge1\big)\ \ge\ \tfrac12\,𝐏(\kappa_1<\infty).
```
By Lemma 8 the left side is at most $`C_4(2\hat Cnh+(2\hat Ch)^{3/4})\le2\hat CC_4(nh+h^{3/4})`$. □

*Remark.* Lemma 3 is what makes the argument work at all energies: the support of $`\nu_E^+`$ may be small (at $`E=E_*`$ it is contained in a short arc), so a
long arc need not have positive $`\nu_E^+`$-measure; but the arc belonging to the enlarged interval Î has a complement of length at most δ.

## 4. The edges of the spectrum

**Lemma 10.** *There is C<sub>6</sub> such that for all n ≥ 1, m ≥ 1 and* $`0<\epsilon\le1`$
```math
𝐏\big(N_{[1,n]}([E_*-\epsilon,E_*])\ge m\big)\le(C_6n\epsilon^2)^m .
```
*The same holds for $`[-E_*,-E_*+\epsilon]`$.*

*Proof.* The unitary operator $`(Uu)_j=(-1)^ju_j`$ gives $`UH_VU^{-1}=-H_{-V}`$, and −V has the same law as V; so it suffices to treat the upper edge. For
the same reason we may assume λ > 0 (replace $`(\lambda,V)`$ by $`(-\lambda,-V)`$). It suffices to consider $`\epsilon<\min(\lambda^2,\frac1{16})`$ (otherwise the right side is
at least 1 if C<sub>6</sub> is large, depending on λ). Let $`L=\lfloor\frac12\epsilon^{-1/2}\rfloor\ge2`$ and $`B_i=\{(i-1)L+1,\dots,iL\}`$, $`i\inℤ`$. Call B<sub>i</sub> *good* if $`B_i\subset[1,n]`$ and
$`V_j=1`$ for all $`j\in B_i`$. For $`u\inℝ^n`$, extended by 0 to ℤ, let $`S_i(u)=\sum_{j\in B_i}u_j^2`$ and
```math
Q(u):=\langle u,(E_*-H_{[1,n]})u\rangle=\sum_{j\inℤ}(u_{j+1}-u_j)^2+2\lambda\!\!\sum_{1\le j\le n,\,V_j=-1}\!\!u_j^2\ \ge\ \sum_iQ_i(u),
```
```math
Q_i(u):=\sum_{j,j+1\in B_i}(u_{j+1}-u_j)^2+2\lambda\!\!\sum_{j\in B_i\cap[1,n],\,V_j=-1}\!\!u_j^2 .
```

(α) *If B<sub>i</sub> is not good and $`S_i(u)>0`$, then $`Q_i(u)>\epsilon S_i(u)`$.* Suppose $`Q_i(u)\le\epsilon S_i(u)`$ and let $`𝗆=\max_{B_i}|u_j|>0`$. Then
$`S_i(u)\le L𝗆^2`$, and for $`j,j'\in B_i`$ we have $`|u_j-u_{j'}|\le(LQ_i(u))^{1/2}\le L\epsilon^{1/2}𝗆\le\frac12𝗆`$, so $`|u_j|\ge\frac12𝗆`$ on B<sub>i</sub>. Hence
$`B_i\subset[1,n]`$; and if $`V_j=-1`$ for some $`j\in B_i`$, then $`2\lambda\cdot\frac14𝗆^2\le Q_i(u)\le\epsilon L𝗆^2\le\frac12\epsilon^{1/2}𝗆^2`$, i.e.
$`\lambda\le\epsilon^{1/2}`$, which is excluded. So B<sub>i</sub> is good.

(β) *If $`\sum_{j\in B_i}u_j=0`$ and $`S_i(u)>0`$, then $`Q_i(u)>\epsilon S_i(u)`$.* The form $`\sum_{j,j+1\in B_i}(u_{j+1}-u_j)^2`$ on $`ℝ^{B_i}`$ has the eigenvalues
$`4\sin^2\frac{\pi s}{2L}`$, $`s=0,\dots,L-1`$, and its kernel consists of the constants. So
$`Q_i(u)\ge4\sin^2(\frac\pi{2L})S_i(u)\ge4L^{-2}S_i(u)\ge16\epsilon S_i(u)`$.

Suppose that $`H_{[1,n]}`$ has at least m eigenvalues in $`[E_*-\epsilon,E_*]`$. Then $`Q(u)\le\epsilon\|u\|^2`$ on a subspace of dimension m. If there were fewer than m
good blocks, this subspace would contain some u ≠ 0 with $`\sum_{B_i}u_j=0`$ for every good B<sub>i</sub>, and (α), (β) would give
$`Q(u)\ge\sum_iQ_i(u)>\epsilon\sum_iS_i(u)=\epsilon\|u\|^2`$ (blocks with $`S_i(u)=0`$ have $`Q_i(u)\ge0`$, and some $`S_i(u)`$ is positive), a contradiction. So there are at least m good blocks. At most n blocks are contained in $`[1,n]`$, and each of
them is good with probability $`2^{-L}`$, independently of the others. So the probability is at most $`\binom nm2^{-Lm}\le(n2^{-L})^m`$, and
$`2^{-L}\le2\cdot2^{-\frac12\epsilon^{-1/2}}\le C_6\epsilon^2`$. □

## 5. Proof of Theorem 1

**Step 1: reductions.** By translation invariance let $`\Omega=[1,n]`$. Let $`h=|I|<\frac12`$ and $`X=nh+h^{3/4}`$. The eigenvalues of H<sub>Ω</sub> are simple and lie in
$`[-E_*,E_*]`$. So we may replace I by the closure of $`I\cap[-E_*,E_*]`$ (if this set has at most one point, the probability is 0 since m ≥ 2); this does not make the event
smaller and does not increase h and X. So let $`I=[a,b]\subset[-E_*,E_*]`$, $`h=b-a`$. Let Ĉ be the constant of Proposition 9.

If $`2\hat Ch>\frac12`$, then $`X\ge h^{3/4}\ge h>(4\hat C)^{-1}`$, and (0.1) is trivial if $`C\ge4\hat C`$. Let $`2\hat Ch\le\frac12`$. If
$`\hat I\not\subset[-E_*,E_*]`$, then $`I\subset[E_*-2\hat Ch,E_*]`$ or $`I\subset[-E_*,-E_*+2\hat Ch]`$, and by Lemma 10 the probability is at most
$`(C_6n(2\hat Ch)^2)^m\le(4C_6\hat C^2X)^m`$. So let $`\hat I\subset[-E_*,E_*]`$ from now on. For r ≥ 0 let
```math
q_r:=\sup_{x\inℙ^1}𝐏\Big(\max_{0\le k\le n}\ell_k(I;x)\ge r\pi\Big),\qquad\text{so that}\quad q_{1/2}\le C_5X\quad\text{by Proposition 9.}\qquad(5.1)
```
We shall use the following remark. *If the event 𝒜 depends only on $`V_1,\dots,V_k`$ and the event ℬ only on $`V_k,V_{k+1},\dots,V_n`$, then
$`𝐏(𝒜\capℬ)\le2\,𝐏(𝒜)\,𝐏(ℬ)`$.* Indeed, given V<sub>k</sub> they are independent, and
$`𝐏(ℬ|V_k=v)\le2𝐏(ℬ)`$ for $`v=\pm1`$.

**Step 2: from many eigenvalues to two independent long arcs.** Take $`x_0=w`$, $`y_n=z`$ and write $`\ell_k=\ell_k(I;w)`$, $`\ell_k^+=\ell_k^+(I;z)`$. Let F<sub>m</sub> be the event that
$`H_{[1,n]}`$ has at least m eigenvalues in I. By Lemma 1(a), on F<sub>m</sub>
```math
\ell_k+\ell_k^+\ge(m-1)\pi\qquad\text{for all }k=0,1,\dots,n.\qquad(5.2)
```
Let $`k^*:=\min\{k\le n:\ell_k\ge\frac\pi2\}`$ ($`k^*=\infty`$ if there is no such k). Since $`\ell_n^+=0`$, we have $`\ell_n\ge(m-1)\pi\ge\pi`$ on F<sub>m</sub>, so $`k^*<\infty`$ on F<sub>m</sub>; as $`\ell_0=0`$, $`k^*\ge1`$ and $`\ell_{k^*-1}<\frac\pi2`$. By (5.2)
$`\ell^+_{k^*-1}>(m-\frac32)\pi`$. Therefore
```math
𝐏(F_m)\le\sum_{k=1}^n𝐏\big(k^*=k,\ \ell^+_{k-1}\ge(m-\tfrac32)\pi\big).
```
The event $`\{k^*=k\}`$ depends only on $`V_1,\dots,V_k`$ and $`\{\ell_{k-1}^+\ge(m-\frac32)\pi\}`$ only on $`V_k,\dots,V_n`$. By Lemma 4(a)
$`\ell_{k-1}^+(I;z)=\ell'_{n-k+1}(I;w)`$ for the reflected signs V′, which have the same law as V; so the second event has probability at most $`q_{m-3/2}`$. By the remark
```math
𝐏(F_m)\le2\sum_{k=1}^n𝐏(k^*=k)\,q_{m-3/2}\le2\,q_{1/2}\,q_{m-3/2}.\qquad(5.3)
```
**For m = 2 this is $`𝐏(F_2)\le2q_{1/2}^2\le2C_5^2X^2`$, and the proof is complete.**

**Step 3 (only for m ≥ 3): $`q_{r+1}\le2q_{1/2}q_r`$ for all r ≥ 0.** Fix $`x\inℙ^1`$, write $`\ell_k=\ell_k(I;x)`$ with phases Φ<sub>k</sub>, and let
$`\kappa_1=\min\{k\le n:\ell_k\ge\frac\pi2\}`$ (∞ if there is no such k). Suppose $`\ell_k\ge(r+1)\pi`$ for some k ≤ n. Then $`j:=\kappa_1\le k`$ exists, j ≥ 1, and $`\ell_{j-1}<\frac\pi2`$, so
$`\Phi_{j-1}(b)<\Phi_{j-1}(a)+\pi`$. Apply $`\tilde M_{j-1,k}(b)`$, which is increasing and commutes with the translation by π:
```math
\ell_k=\tilde M_{j-1,k}(b)\Phi_{j-1}(b)-\tilde M_{j-1,k}(a)\Phi_{j-1}(a)\le\pi+\ell^{[j]}_k,\qquad \ell^{[j]}_k:=\tilde M_{j-1,k}(b)\Phi_{j-1}(a)-\tilde M_{j-1,k}(a)\Phi_{j-1}(a).
```
$`\ell_k^{[j]}`$ is the length of rotation over I for the signs $`V_j,\dots,V_k`$ and the initial direction $`x_{j-1}(a)`$. So the event
$`\{\max_k\ell_k\ge(r+1)\pi\}`$ is contained in the union over $`1\le j\le n`$ of $`\{\kappa_1=j\}\capℬ_j`$, $`ℬ_j=\{\max_{j\le k\le n}\ell_k^{[j]}\ge r\pi\}`$. Conditionally on
$`V_1,\dots,V_{j-1}`$, the direction $`x_{j-1}(a)`$ is fixed (it is the same for all energies in I), $`\{\kappa_1=j\}`$ depends only on V<sub>j</sub>, and $`ℬ_j`$ depends only on the
$`n-j+1\le n`$ signs $`V_j,\dots,V_n`$ and has conditional probability at most q<sub>r</sub>. By the remark (used conditionally) $`𝐏(\kappa_1=j,ℬ_j)\le2q_r𝐏(\kappa_1=j)`$. Sum over j.

So $`q_{m-3/2}\le(2q_{1/2})^{m-2}q_{1/2}`$, and (5.3) gives $`𝐏(F_m)\le\frac12(2q_{1/2})^m\le(2C_5X)^m`$. This proves Theorem 1 with
$`C=\max(4\hat C,4C_6\hat C^2,2C_5)`$. $`\blacksquare`$

**Proof of the Corollary.** Let K be the constant of Theorem 1, $`n=|\Omega|`$, $`h=|I|`$, $`X=nh+h^{3/4}`$ and $`N=N_\Omega(I)`$. Then $`N(N-1)=\sum_{m=2}^N2(m-1)`$. If
$`KX\le\frac12`$, then $`𝐄N(N-1)=2\sum_{m\ge2}(m-1)𝐏(N\ge m)\le2\sum_{m\ge2}(m-1)(KX)^m=2(KX)^2(1-KX)^{-2}\le8K^2X^2`$. Let $`KX>\frac12`$, and let $`h_1>0`$ be such that
$`K(h_1+h_1^{3/4})=\frac14`$. If $`h\ge h_1`$, then $`N(N-1)\le n^2\le h_1^{-2}X^2`$. If $`h<h_1`$, let $`n_1\ge1`$ be the largest integer with $`K(n_1h+h^{3/4})\le\frac12`$. Then $`n>n_1`$ and
$`K(n_1+1)h>\frac12-\frac14`$, so $`n_1\ge\frac12(n_1+1)>\frac1{8Kh}`$. Divide Ω into $`p=\lceil n/n_1\rceil\le2n/n_1\le16Knh`$ boxes Λ<sub>i</sub> with at most n<sub>1</sub> sites. H<sub>Ω</sub> is
obtained from $`\bigoplus_iH_{\Lambda_i}`$ by adding p−1 operators $`|\delta_k\rangle\langle\delta_{k+1}|+|\delta_{k+1}\rangle\langle\delta_k|`$, each of which is a sum of a nonnegative and a
nonpositive operator of rank one; adding such a rank one operator changes the number of eigenvalues in an interval by at most one. So $`N\le\sum_{i=1}^p(N_{\Lambda_i}(I)+2)`$ and
$`𝐄N^2\le p\sum_i𝐄(N_{\Lambda_i}(I)+2)^2`$. By the first case $`𝐄N_{\Lambda_i}(I)(N_{\Lambda_i}(I)-1)\le2`$, and $`(s+2)^2\le10+4s(s-1)`$ for integers s ≥ 0; so
$`𝐄N(N-1)\le𝐄N^2\le18p^2\le18(16Knh)^2`$. So $`C'=\max(4608K^2,h_1^{-2})`$ is sufficient in all cases. $`\blacksquare`$

## 6. The density of states: a formula, and positivity

Let $`g_E(t)=f_E(\varphi)\cos^2\varphi`$ and $`g_E^+(t)=f_E^+(\varphi)\cos^2\varphi`$, $`t=\tan\varphi`$. These are the densities of ν<sub>E</sub> and $`\nu_E^+`$ with
respect to dt on ℝ, because $`d\varphi=\cos^2\varphi\,dt`$. If $`g(t)=f(\varphi)\cos^2\varphi`$, then $`\int g^2dt=\int f^2\cos^2\varphi\,d\varphi\le\int f^2d\varphi`$; applying this to differences we see from (G) that the maps
$`E\mapsto g_E`$, $`E\mapsto g_E^+`$ are continuous from $`[-E_*,E_*]`$ into $`L^2(ℝ,dt)`$.

**Proposition 11.** *(a) Let $`-E_*\le E_1<E_2\le E_*`$ and $`\eta=E_2-E_1<\pi`$. Let T and T<sup>+</sup> be independent real random variables with densities
$`g_{E_2}`$ and $`g_{E_1}^+`$. Then $`N(E_2)-N(E_1)=𝐏(T-\eta<T^+\le T)`$.*
*(b) For* $`|E|\le E_*`$
```math
N'(E)=\int_{ℝ}g_E^+(t)\,g_E(t)\,dt=\int_0^\pi f_E^+(\varphi)f_E(\varphi)\cos^2\varphi\,d\varphi .
```

*Proof.* (a) By Lemma 1(b) and Lemma 2, with $`x_0=w`$ and ξ = z,
```math
𝐄\,N_{[1,n]}((E_1,E_2])=\sum_{j=1}^n𝐏\big(z_{j}\in(A_{V_j}(E_1)x_{j-1},A_{V_j}(E_2)x_{j-1}]\big),
```
where $`z_j=M_{j,n}(E_1)^{-1}z`$ and $`x_{j-1}=M_{0,j-1}(E_2)w`$, and $`z_j,V_j,x_{j-1}`$ are independent. (Here and below $`(A_v(E_1)x,A_v(E_2)x]`$ denotes the arc
of Lemma 2.) By Lemma 6 (compare with stationary directions) the law of
z<sub>j</sub> tends to $`\nu_{E_1}^+`$ as $`n-j\to\infty`$ and the law of $`x_{j-1}`$ tends to $`\nu_{E_2}`$ as j → ∞. The boundary of the set
$`\{(\xi,v,x):\xi\in(A_v(E_1)x,A_v(E_2)x]\}`$ is contained in $`\{\xi=A_v(E_1)x\}\cup\{\xi=A_v(E_2)x\}`$ (the arc has length at most η < π, and its end points
depend continuously on x), which is a null set for the product of $`\nu_{E_1}^+`$, the fair law of v and $`\nu_{E_2}`$, since $`\nu_{E_1}^+`$ has no atoms. So the
j-th probability converges to
```math
q:=𝐏\big(\xi\in(A_v(E_1)\zeta,A_v(E_2)\zeta]\big),\qquad\xi\sim\nu_{E_1}^+,\ \zeta\sim\nu_{E_2},\ v\text{ fair, independent},
```
as j → ∞ and $`n-j\to\infty`$: for every ϵ > 0 all terms except a number of them bounded independently of n are within ϵ of q. Dividing by n and letting
n → ∞ we get $`N(E_2)-N(E_1)=q`$. In the coordinate t put
$`T:=t(A_v(E_2)\zeta)=E_2-\lambda v-1/t(\zeta)`$. By stationarity T has the law $`\nu_{E_2}`$. Further $`t(A_v(E_1)\zeta)=T-\eta`$, so the arc is
$`\{T-\eta<t\le T\}`$.

(b) By (a), $`N(E_2)-N(E_1)=\int_0^\eta\big(\int_{ℝ}g_{E_1}^+(t-r)g_{E_2}(t)\,dt\big)dr`$. Let $`E_1\le E\le E_2`$ and $`E_1,E_2\to E`$. Since
$`E\mapsto g_E,g_E^+`$ and the translations are continuous in $`L^2(ℝ)`$, the inner integral tends to $`\int g_E^+g_E\,dt`$, uniformly in $`r\in(0,\eta)`$. (For $`|E|=E_*`$ this
gives the one-sided derivative, which is $`N'(E)`$ because N is C<sup>1</sup>.) □

**Proposition 12.** *Let $`|E|<2+|\lambda|`$. Then $`f_E>0`$ almost everywhere. Consequently $`N'(E)>0`$ for all E in the open interval
$`(-2-|\lambda|,2+|\lambda|)`$.*

*Proof.* The second statement follows from the first one and Proposition 11(b), because $`f_E^+=f_E\circ\sigma`$. Let $`f=f_E`$, $`A_v=A_v(E)`$, and
$`S=\{f>0\}`$. All relations between sets are meant up to null sets; diffeomorphisms preserve null sets.

*Step 1: $`A_+S=A_-S=S`$.* By stationarity $`f(x)=\frac12\sum_vf(A_v^{-1}x)\|A_v^{-1}\hat x\|^{-2}`$, so $`S=A_+S\cup A_-S`$; in particular $`A_vS\subset S`$.
We use the following remark. *If $`h\in SL_2(ℝ)`$, $`|\mathrm{tr}\,h|<2`$ and $`hS\subset S`$, then $`hS=S`$.* Indeed h is conjugate to a rotation, so it
preserves a finite measure 𝗆 on $`ℙ^1`$ with a positive continuous density, and $`𝗆(S\setminus hS)=𝗆(S)-𝗆(hS)=0`$.

Since $`\min_v|E-\lambda v|=\big||E|-|\lambda|\big|<2`$, there is v with $`|\tau|<2`$, $`\tau:=E-\lambda v=\mathrm{tr}A_v`$. So $`A_vS=S`$. Let
$`\tau':=E+\lambda v=\mathrm{tr}A_{-v}=\tau+2\lambda v`$. If $`|\tau'|<2`$, then also $`A_{-v}S=S`$. Suppose $`|\tau'|\ge2`$, and put
$`h:=A_v^{-1}A_{-v}A_v^{-1}`$. Then $`hS=A_v^{-1}A_{-v}S\subset A_v^{-1}S=S`$. Since
```math
A_{-v}A_v^{-1}=\begin{pmatrix}1&2\lambda v\\0&1\end{pmatrix},\qquad A_v^{-1}=\begin{pmatrix}0&1\\-1&\tau\end{pmatrix},
```
we have $`\mathrm{tr}\,h=\mathrm{tr}(A_{-v}A_v^{-1}A_v^{-1})=\tau-2\lambda v=\tau'-4\lambda v`$. If $`\tau'\ge2`$, then $`2\lambda v=\tau'-\tau>0`$, so
$`\mathrm{tr}\,h<\tau<2`$ and $`\mathrm{tr}\,h\ge2-4|\lambda|>0`$. If $`\tau'\le-2`$, then $`2\lambda v<0`$, so $`\mathrm{tr}\,h>\tau>-2`$ and
$`\mathrm{tr}\,h\le-2+4|\lambda|<0`$. In both cases $`|\mathrm{tr}\,h|<2`$, so $`hS=S`$ by the remark, and $`A_{-v}S=A_vhA_vS=S`$.

*Step 2.* Let ℋ be the set of all $`g\in SL_2(ℝ)`$ with $`gS=S`$. This is a group, it is closed (if $`g_i\to g`$ then $`|g_iS\,\triangle\,gS|\to0`$; approximate $`𝟏_S`$ in L<sup>1</sup> by continuous functions), and it
contains A<sub>+</sub> and A<sub>−</sub>. *Claim: $`ℋ=SL_2(ℝ)`$.*

*ℋ is not discrete.* (This is the argument of Shimizu's lemma.) ℋ contains $`P:=A_+A_-^{-1}=\begin{pmatrix}1&s\\0&1\end{pmatrix}`$ with $`s=-2\lambda`$,
$`0<|s|<1`$. Put $`B_0=A_+`$, $`B_{i+1}=B_iPB_i^{-1}`$, $`B_i=\begin{pmatrix}a_i&b_i\\c_i&d_i\end{pmatrix}`$. Then
```math
B_{i+1}=\begin{pmatrix}1-a_ic_is&a_i^2s\\-c_i^2s&1+a_ic_is\end{pmatrix}.
```
$`c_0=1`$ and $`|c_{i+1}s|=|c_is|^2`$, so $`c_i\ne0`$, $`|c_is|\le|s|<1`$ and $`c_i\to0`$. $`|a_{i+1}|\le1+|s||a_i|`$, so $`(a_i)`$ is bounded; hence $`a_ic_is\to0`$, $`a_i\to1`$, $`d_i\to1`$,
$`b_i\to s`$. So $`B_iP^{-1}\to1`$, and $`B_iP^{-1}\ne1`$ because $`c_i\ne0`$.

*ℋ is everything.* Let $`𝔥=\{X\in{𝔰𝔩}_2(ℝ):e^{rX}\inℋ\ \forall r\inℝ\}`$. Since ℋ is a closed group, 𝔥 is a
linear subspace, because $`e^{r(X+Y)}=\lim_i(e^{rX/i}e^{rY/i})^i`$, and $`g𝔥g^{-1}=𝔥`$ for $`g\inℋ`$. Moreover $`𝔥\ne0`$: write
$`B_iP^{-1}=e^{Y_i}`$ with $`0\ne Y_i\to0`$ and let X be a limit point of $`Y_i/|Y_i|`$; then for every r the matrix $`e^{rX}`$ is a limit point of
$`(e^{Y_i})^{\lfloor r/|Y_i|\rfloor}\inℋ`$. First suppose that some
$`X=\begin{pmatrix}\alpha&\beta\\\gamma&-\alpha\end{pmatrix}\in𝔥`$ has γ ≠ 0. With $`𝖾=\begin{pmatrix}0&1\\0&0\end{pmatrix}`$ we have
$`P^iXP^{-i}=X+is[𝖾,X]+\frac{i^2s^2}2[𝖾,[𝖾,X]]\in𝔥`$ for $`i=0,1,2`$, so 𝔥 contains
```math
[𝖾,X]=\begin{pmatrix}\gamma&-2\alpha\\0&-\gamma\end{pmatrix}\quad\text{and}\quad[𝖾,[𝖾,X]]=\begin{pmatrix}0&-2\gamma\\0&0\end{pmatrix}.
```
These two matrices and X span $`{𝔰𝔩}_2(ℝ)`$. So $`ℋ\supset\exp({𝔰𝔩}_2(ℝ))`$, which contains a neighbourhood of 1; since $`SL_2(ℝ)`$ is
connected, $`ℋ=SL_2(ℝ)`$. Now suppose that γ = 0 for all
$`X\in𝔥`$, i.e. that $`𝐞_1=(1,0)^T`$ is an eigenvector of every $`X\in𝔥`$. Then for $`g\inℋ`$ and $`X\in𝔥`$ also
$`gXg^{-1}\in𝔥`$, so $`g^{-1}𝐞_1`$ is an eigenvector of X. Choose v with $`E-\lambda v\ne0`$ and take $`g=1,A_v,A_v^2`$: the vectors
$`𝐞_1`$, $`A_v^{-1}𝐞_1=(0,-1)^T`$, $`A_v^{-2}𝐞_1=-(1,E-\lambda v)^T`$ are eigenvectors of X in three different directions. So X is a multiple of the
identity, and $`\mathrm{tr}X=0`$ gives X = 0. This contradicts $`𝔥\ne0`$, and the claim is proved.

*Step 3.* S is invariant under all rotations of $`ℝ/\piℤ`$, so all Fourier coefficients of $`𝟏_S`$ except the one of order 0 vanish, and
$`|S|\in\{0,\pi\}`$. Since $`\int_Sf=1`$, $`|S|=\pi`$. □

## 7. Changing the boundary condition, and cutting a box

**Lemma 13.** *There is C<sub>7</sub> with the following property. Let $`-E_*\le E_1<E_2\le E_*`$, $`\eta=E_2-E_1\le\frac12`$ and $`k\ge2m_0(\eta)`$. Let $`x_0,x_0',\xi,\xi'`$ be
directions which may be random, but such that $`(x_0,x_0',\xi,\xi')`$ is independent of $`(V_1,\dots,V_k)`$. Then*
```math
𝐏\big(𝒩_k(x_0,\xi;E_1,E_2)\ne𝒩_k(x_0,\xi';E_1,E_2)\big)\le C_7\eta^{3/4},\qquad 𝐏\big(𝒩_k(x_0,\xi;E_1,E_2)\ne𝒩_k(x_0',\xi;E_1,E_2)\big)\le C_7\eta^{3/4}.
```

*Proof.* Conditioning on $`(x_0,x'_0,\xi,\xi')`$ we may assume that these directions are not random. The second inequality follows from the first one by Lemma 4(b),
since the reflected signs have the same law. We prove the first one. Put $`m_0=m_0(\eta)`$, $`\xi_j=M_{j,k}(E_1)^{-1}\xi`$, $`\xi'_j=M_{j,k}(E_1)^{-1}\xi'`$. By (1.2)
the event in question is contained in the union over $`1\le j\le k`$ of the events $`\{𝟏\{\xi_j\in\mathrm{arc}_j\}\ne𝟏\{\xi_j'\in\mathrm{arc}_j\}\}`$.
Recall that $`\mathrm{arc}_j`$ and $`x_j(E_2)`$ depend on $`V_1,\dots,V_j`$ only and $`\xi_j,\xi_j'`$ on $`V_{j+1},\dots,V_k`$ only.

*Indices $`j>k-m_0`$.* Then $`j\ge m_0`$. Let $`\zeta_0\sim\nu_{E_2}`$ be independent of the signs and $`\zeta_j=M_{0,j}(E_2)\zeta_0\sim\nu_{E_2}`$. By (2.3), (2.4)
$`|\zeta_j-x_j(E_2)|\le\eta`$ outside an event of probability at most $`C_2\eta^4`$, so
$`𝐏(\xi_j\in\mathrm{arc}_j)\le𝐏(|\xi_j-\zeta_j|\le2\eta)+C_2\eta^4`$. Here ζ<sub>j</sub> is independent of $`\xi_j=M_{j,k}(E_1)^{-1}\xi`$, and k−j runs through
$`0,\dots,m_0-1`$. By (2.5) the sum over these j is at most $`C_3\eta^{3/4}+C_2m_0\eta^4\le C\eta^{3/4}`$. The same holds for $`\xi_j'`$.

*Indices $`j\le k-m_0`$.* Let $`N=k-j\ge m_0`$. By Lemma 6 $`|\xi_j-\xi'_j|\le\frac\pi2\rho^N`$ outside an event of probability at most $`C_2\rho^{N/2}`$. If
$`|\xi_j-\xi_j'|\le\frac\pi2\rho^N`$ and exactly one of the two directions is in $`\mathrm{arc}_j`$, then the shorter arc between them contains an end point of $`\mathrm{arc}_j`$; so
ξ<sub>j</sub> has distance at most $`\frac\pi2\rho^N`$ from one of the two end points of $`\mathrm{arc}_j`$. The end points are independent of ξ<sub>j</sub>; so by Lemma 7(b), applied to $`M_{j,k}(E_1)^{-1}`$, this has probability at most
$`2D(2\pi\rho^N)^{3/4}+2C_2\rho^{N/2}\le C\rho^{N/2}`$. The sum of these bounds over $`N\ge m_0`$ is at most $`C\rho^{m_0/2}\le C\eta^4`$. □

**Lemma 14 (cutting).** *Let $`E_1,E_2,\eta`$ be as in Lemma 13, $`I=(E_1,E_2]`$ and $`k_1,k_2\ge2m_0(\eta)`$. Then*
```math
𝒟:=N_{[1,k_1+k_2]}(I)-N_{[1,k_1]}(I)-N_{[k_1+1,k_1+k_2]}(I)
```
*satisfies $`|𝒟|\le2`$ and $`𝐏(𝒟\ne0)\le2C_7\eta^{3/4}`$.*

*Proof.* By Lemma 1(b) and (1.4), $`N_{[1,k_1+k_2]}(I)=𝒩_{k_1}(w,z_{k_1};E_1,E_2)+𝒩'_{k_2}(x_{k_1}(E_2),z;E_1,E_2)`$, where
$`z_{k_1}=M_{k_1,k_1+k_2}(E_1)^{-1}z`$ is independent of $`V_1,\dots,V_{k_1}`$, $`x_{k_1}(E_2)=M_{0,k_1}(E_2)w`$ is independent of
$`V_{k_1+1},\dots,V_{k_1+k_2}`$, and 𝒩′ is formed with these last signs. On the other hand $`N_{[1,k_1]}(I)=𝒩_{k_1}(w,z;E_1,E_2)`$ and
$`N_{[k_1+1,k_1+k_2]}(I)=𝒩'_{k_2}(w,z;E_1,E_2)`$. Use (1.5) for the first statement and Lemma 13 for the second one. □

**Corollary 15.** *Let $`E_1,E_2,\eta,I`$ be as in Lemma 14 and $`L\ge2m_0(\eta)`$. Then
$`\big|𝐄N_{[1,L]}(I)-L\,(N(E_2)-N(E_1))\big|\le4C_7\eta^{3/4}`$.*

*Proof.* Let $`ℰ(L)=𝐄N_{[1,L]}(I)`$. By Lemma 14 $`|ℰ(2L')-2ℰ(L')|\le4C_7\eta^{3/4}`$ for all $`L'\ge2m_0(\eta)`$. Take $`L'=2^iL`$, divide by $`2^{i+1}`$ and sum over
i ≥ 0: $`|ℰ(L)-\lim_i2^{-i}ℰ(2^iL)|\le4C_7\eta^{3/4}`$. The limit is $`L(N(E_2)-N(E_1))`$ by the definition of N. □

## 8. Proof of Theorem 2

Let $`|E_0|<E_*`$. $`N'(E_0)>0`$ is Proposition 12. Let $`\xi_n=\sum_j\delta_{n(E_{j,n}-E_0)}`$. For a bounded interval $`J=(\alpha,\beta]`$ put
$`J_n=(E_0+\frac\alpha n,E_0+\frac\beta n]`$, so $`\xi_n(J)=N_{[1,n]}(J_n)`$. We always take n so large that $`J_n\subset[-E_*,E_*]`$ and $`|J_n|=|J|/n<\frac12`$ for the finitely many
intervals J under consideration. C<sub>J</sub> denotes constants which may depend on λ and |J|.

*Blocks.* Let $`r=\lfloor n^{1/3}\rfloor`$, and divide $`\{1,\dots,n\}`$ into r consecutive boxes $`\Lambda_1,\dots,\Lambda_r`$ with
$`|\Lambda_i|\in\{\lfloor n/r\rfloor,\lceil n/r\rceil\}`$. For large n: $`2m_0(|J|/n)\le|\Lambda_i|\le2n^{2/3}`$, since $`m_0(|J|/n)=O(\log n)`$. The numbers
$`N_{\Lambda_i}(\cdot)`$, $`i=1,\dots,r`$, are independent.

(i) Cut off Λ<sub>r</sub>, then $`\Lambda_{r-1}`$, and so on. By Lemma 14 (r−1 times)
```math
𝐏\Big(N_{[1,n]}(J_n)\ne\sum_{i=1}^rN_{\Lambda_i}(J_n)\Big)\le2C_7\,r\,(|J|/n)^{3/4}\le C_J\,n^{\frac13-\frac34}\longrightarrow0.\qquad(8.1)
```

(ii) By Corollary 15, translation invariance and the differentiability of N at E<sub>0</sub>
```math
\sum_{i=1}^r𝐄N_{\Lambda_i}(J_n)=n\Big(N\big(E_0+\tfrac\beta n\big)-N\big(E_0+\tfrac\alpha n\big)\Big)+O\big(r(|J|/n)^{3/4}\big)\longrightarrow N'(E_0)|J| ,\qquad(8.2)
```
```math
\max_i𝐄N_{\Lambda_i}(J_n)\le C_J\big(n^{-1/3}+n^{-3/4}\big)\longrightarrow0 ,\qquad𝐄\xi_n(J)\le C_J .\qquad(8.3)
```
(For (8.3) use Corollary 15 again, for the last bound with L = n; $`N(E_0+\frac\beta n)-N(E_0+\frac\alpha n)=O(\frac1n)`$ since N is differentiable at E<sub>0</sub>.)

(iii) By the Corollary of Theorem 1, and since $`s\le s(s-1)`$ for integers s ≥ 2,
```math
\sum_{i=1}^r𝐄\big[N_{\Lambda_i}(J_n);\,N_{\Lambda_i}(J_n)\ge2\big]\le\sum_{i=1}^rC'\Big(|\Lambda_i|\frac{|J|}n+\Big(\frac{|J|}n\Big)^{3/4}\Big)^2\le C_J\,n^{\frac13}\big(n^{-1/3}+n^{-3/4}\big)^2\longrightarrow0.\qquad(8.4)
```
(One can also avoid the Corollary: with $`r=\lfloor n^{2/3}\rfloor`$ blocks the errors in (8.1)-(8.3) still tend to 0, and by Theorem 1 for m = 2 and $`N_{\Lambda_i}\le|\Lambda_i|`$ the left
side of (8.4) is at most $`C_Jn(n^{-2/3}+n^{-3/4})^2\to0`$.)

*Step functions.* Let $`g=\sum_{s=1}^qc_s𝟏_{J^{(s)}}`$ with $`c_s\ge0`$ and disjoint bounded intervals $`J^{(s)}=(\alpha_s,\beta_s]`$, and let $`U=(\alpha,\beta]`$ be a bounded
interval which contains them. Put $`X_i=\sum_sc_sN_{\Lambda_i}(J_n^{(s)})`$. If $`N_{\Lambda_i}(U_n)\le1`$, then
$`1-e^{-X_i}=\sum_s(1-e^{-c_s})N_{\Lambda_i}(J^{(s)}_n)`$; in general both sides are in $`[0,N_{\Lambda_i}(U_n)]`$. So
```math
\Big|𝐄(1-e^{-X_i})-\sum_s(1-e^{-c_s})𝐄N_{\Lambda_i}(J^{(s)}_n)\Big|\le𝐄\big[N_{\Lambda_i}(U_n);N_{\Lambda_i}(U_n)\ge2\big].
```
By (8.2) and (8.4) $`\sum_i𝐄(1-e^{-X_i})\to\Theta:=N'(E_0)\sum_s(1-e^{-c_s})|J^{(s)}|`$, and $`\max_i𝐄(1-e^{-X_i})\to0`$ by (8.3). By independence
$`𝐄e^{-\sum_iX_i}=\prod_i(1-p_i)\to e^{-\Theta}`$, where $`p_i=𝐄(1-e^{-X_i})`$, because $`\sum_ip_i\to\Theta`$ and $`\sum_ip_i^2\le\max_ip_i\sum_ip_i\to0`$. By (8.1) $`\xi_n(g)=\sum_iX_i`$ with probability tending to 1. Hence
```math
𝐄e^{-\xi_n(g)}\longrightarrow\exp\Big(-N'(E_0)\int_{ℝ}(1-e^{-g(x)})\,dx\Big)=𝐄e^{-\xi(g)},\qquad(8.5)
```
where ξ is the Poisson process with intensity $`N'(E_0)dx`$.

*Continuous functions.* Let ϕ ≥ 0 be continuous with support in $`U=(\alpha,\beta]`$ and let ϵ > 0. There is a step function g ≥ 0 as above with
$`|\phi-g|\le\epsilon𝟏_U`$. Then $`|𝐄e^{-\xi_n(\phi)}-𝐄e^{-\xi_n(g)}|\le\epsilon\,𝐄\xi_n(U)\le\epsilon C_U`$ by (8.3), and the same holds for ξ. So
$`𝐄e^{-\xi_n(\phi)}\to𝐄e^{-\xi(\phi)}`$. This is the convergence in law of ξ<sub>n</sub> to ξ. $`\blacksquare`$

(Since (8.5) holds for all $`c_s\ge0`$, one also sees directly that $`(\xi_n(J^{(1)}),\dots,\xi_n(J^{(q)}))`$ converges in law to independent Poisson variables with means
$`N'(E_0)|J^{(s)}|`$.)

## 9. What this does and does not settle

1. *Settled, given (G).* Statement (1) for all $`0<|\lambda|\le\lambda_0`$, all boxes and all intervals $`I\subsetℝ`$ with $`0<|I|<1/2`$, edges included, with $`\beta=\frac12`$;
the original version for $`I\subset[-2+\gamma,2-\gamma]`$ is a special case, with constants that do not depend on γ. (For $`I\subset[-2,2]`$ Section 4 is not
needed: if $`\hat I\not\subset[-E_*,E_*]`$, then $`\hat C|I|>|\lambda|`$ and (0.1) is trivial for $`C\ge\hat C/|\lambda|`$.) Statement (2) with $`\lambda_1(\gamma)=\lambda_0`$, and
for every E<sub>0</sub> in the open interval $`(-2-|\lambda|,2+|\lambda|)`$.
2. *Not proved here: (G).* Theorems 1 and 2 rest on it. Theorem 1 uses from (G) the existence, uniqueness and absence of atoms of ν<sub>E</sub> and the bounds
$`\sup_{|E|\le E_*}(\|f_E\|_{L^2}+\|f_E\|_{L^4})<\infty`$. Theorem 2 uses in addition that $`E\mapsto f_E`$ is continuous into L<sup>2</sup> (only in Proposition 11(b), which also proves that N is
differentiable in the open spectrum). No localization theorem and no Wegner or Minami estimate from the literature is used.
3. *Other exponents.* If L<sup>4</sup> is replaced by L<sup>p</sup>, $`2\le p<\infty`$, uniformly in $`|E|\le E_*`$, then Lemma 7(a), (b), (d) hold with $`D|B|^{1-1/p}`$, $`D(2r+\pi\rho^N)^{1-1/p}`$ and
$`D(2r)^{1-1/p}\kappa^{1/p}`$, and the same proofs give Theorem 1, its Corollary and Lemmas 13, 14 with $`1-\frac1p`$ in place of the exponent $`\frac34`$. For p > 2 this is (1) with
$`\beta=1-\frac2p`$; for p = 2 it gives no β > 0. Section 8, with the Corollary in (8.4), works for all p ≥ 2, because $`n^{\frac13-\frac12}\to0`$ and
$`n^{\frac13}(n^{-1/3}+n^{-1/2})^2\to0`$ (the variant in brackets after (8.4) needs p > 3). So of the regularity statements in (G) Theorem 2 needs only the uniform L<sup>2</sup> bound and the continuity of
$`E\mapsto f_E`$ into L<sup>2</sup>.
4. *Constants.* C(λ) is not explicit, because ρ comes from a compactness argument (Lemma 6). Nothing is claimed about λ → 0.
5. *Sharpness.* The order $`|\Omega|^2|I|^2`$ of the first term cannot be improved: by Theorem 2, for $`|E_0|<E_*`$, x > 0 and $`\mu=N'(E_0)x`$ we have
$`𝐏(N_{[1,n]}((E_0,E_0+\frac xn])\ge2)\to1-(1+\mu)e^{-\mu}>0`$, which is $`\sim\frac12\mu^2`$ as x → 0. I do not claim that the term $`|I|^{3/2}`$ is optimal. It comes
from the sites at distance $`O(\log(1/|I|))`$ from the ends of the box.
6. *The edges.* For $`|E_0|=2+|\lambda|`$ Lemma 10 gives $`𝐏(\xi_n([-R,R])\ge1)\le C_6R^2/n\to0`$ for every R, so there the point process converges to the empty one, in accordance with
$`N'(\pm E_*)=0`$.
7. *Not treated:* $`|\lambda|>\lambda_0`$ (Proposition 16 only shows that for $`|\lambda|>\frac14`$ statement (1) cannot hold for all intervals); the joint law of the processes at two different energies; centres of localization.
8. *Numerical checks (not part of the proof).* The scripts `checks/third-proof-check1.py` to `checks/third-proof-check4.py` tested in floating-point arithmetic, for small boxes, Lemma 1(a), the
identity (1.2), Lemma 3, the inequality (5.3), Step 3 of Section 5, the inequality "number of eigenvalues ≤ number of good blocks" of Lemma 10, the splitting $`e^{-\alpha b}`$ in
Proposition 16, and by simulation the formula of Proposition 11(a). No discrepancy was found.

**Proposition 16 (for $`|\lambda|>\frac14`$ statement (1) does not hold for all intervals).** *Let $`|\lambda|>\frac14`$. For all $`C,\beta\ge0`$ there are a box Ω and an interval I with $`0<|I|<\frac12`$ such that*
```math
𝐏(N_\Omega(I)\ge2)>C|\Omega|^2|I|^2+C|\Omega|\log^2(|\Omega|+1/|I|)\,|I|^{1+\beta}.
```

*Proof.* We may assume $`\lambda>\frac14`$. For a ≥ 1 let K<sub>a</sub> be the operator on $`\ell^2(\{1,2,\dots\})`$ with zero boundary condition at 0 and with the signs $`V_j=1`$ for j ≤ a, $`V_j=-1`$ for
j > a. Its essential spectrum is $`[-2-\lambda,2-\lambda]`$, and $`e_a:=\sup\mathrm{spec}(K_a)\ge\lambda+2\cos\frac\pi{a+1}`$ (test function $`\sin\frac{\pi j}{a+1}`$ on $`[1,a]`$). Since
$`1+\lambda>\frac54=\cosh(\log2)`$, we can fix a such that $`e:=e_a`$ satisfies $`e>2-\lambda`$ and $`\frac{e+\lambda}2>\frac54`$. Then e is an eigenvalue; let ψ be a normalized
eigenvector. With $`e+\lambda=2\cosh\alpha`$, $`\alpha>\log2`$, the equation for j > a and $`\psi\in\ell^2`$ give $`\psi_j=\psi_ae^{-\alpha(j-a)}`$ for j ≥ a.

For b ≥ 1 let $`\Omega=[1,2a+b]`$ and consider the sign sequence on Ω with $`V=-1`$ on $`[a+1,a+b]`$ and V = 1 elsewhere. Let $`u=\psi|_\Omega`$ and $`u'_j=u_{2a+b+1-j}`$. Then
$`((H_\Omega-e)u)_j=2\lambda\psi_j𝟏\{j>a+b\}-\psi_{2a+b+1}𝟏\{j=2a+b\}`$, so $`\|(H_\Omega-e)u\|\le C_ae^{-\alpha b}`$ with C<sub>a</sub> independent of b; H<sub>Ω</sub> commutes with the reflection
$`j\mapsto2a+b+1-j`$, so the same holds for u′. As b → ∞, $`\|u\|=\|u'\|\to1`$ and $`\langle u,u'\rangle\to0`$. So for large b we have $`\|(H_\Omega-e)g\|\le2C_ae^{-\alpha b}\|g\|`$ for all g in the
two-dimensional span of u, u′. Hence H<sub>Ω</sub> has at least two eigenvalues in $`I:=[e-3C_ae^{-\alpha b},e+3C_ae^{-\alpha b}]`$ (otherwise some g ≠ 0 in the span would be orthogonal to all
eigenvectors with eigenvalues in I). Therefore $`𝐏(N_\Omega(I)\ge2)\ge2^{-2a-b}`$, while the right side of the asserted inequality is at most $`C''b^3e^{-\alpha b}=o(2^{-b})`$ as b → ∞,
with C″ independent of b. □

In this proof $`e>\frac52-|\lambda|`$, which is at least 2 if $`|\lambda|\le\frac12`$; so for these λ nothing is said about the version for $`I\subset[-2+\gamma,2-\gamma]`$.

*Remark (a necessary condition for (G)).* Let $`0<|\lambda|\le\lambda_0`$. Then the same example, inserted into (0.1) with m = 2, gives $`\alpha\le\frac23\log2`$ for all large a, and for
a → ∞ we get $`1+|\lambda|\le\cosh(\frac23\log2)`$, i.e. $`|\lambda|<0.109`$. This also follows directly from Lemma 7(a): if A is the matrix $`A_v(E_*)`$ with trace
$`2+2|\lambda|=2\cosh\alpha_*`$, then $`\nu_{E_*}\ge2^{-n}(A^n)_*\nu_{E_*}`$ gives mass at least $`c2^{-n}`$ to a ball of radius $`C'e^{-2\alpha_*n}`$ around the attracting fixed point of A. So
in (G) necessarily $`\lambda_0<0.109`$.

## 10. What is new and what is due to others

The following three papers were read (on arXiv, 30 December 2026) after the proof was complete, only for this section; nothing from them is used.

* J. Bourgain, *On eigenvalue spacings for the 1-D Anderson model with singular site distribution*, arXiv:1308.4905v1 (22 August 2013). Proposition 4, formula (1.14), is
  the estimate $`C|\Omega|^2|I|^2+C|\Omega|\log^2(|\Omega|+\frac1{|I|})|I|^{1+\beta}`$ for site distributions that are Hölder regular with exponent β. In the last section ("Comments on the
  Bernoulli case") he says that one could conjecture the analogue of Proposition 4 for the Bernoulli model in one dimension at small disorder. Theorem 1 is such an
  analogue, conditional on (G).
* J. Bourgain, *On the local eigenvalue spacings for certain Anderson-Bernoulli Hamiltonians*, arXiv:1308.4562v1 (21 August 2013). For the Bernoulli model with small λ that
  satisfies the algebraic conditions (1.3), (1.4) of that paper, and energies in $`[-2+\delta_0,2-\delta_0]`$, Proposition 5 gives (as printed) the bound
  $`CN^2\delta^2+C\delta\log(N+\frac1\delta)`$ for two eigenvalues in $`[E_0-\delta,E_0+\delta]`$ if $`\log\frac1\delta<c\sqrt N`$, and Proposition 2 gives Poisson statistics; after Proposition 2 he says that one could conjecture this
  for all sufficiently small λ. The proof there uses localization and a bounded density of ν<sub>E</sub>.
* F. Klopp, *Inverse tunneling estimates and applications to the study of spectral statistics of random operators on the real line*, arXiv:1101.0900v4 (22 January 2012).
  Theorem 1.1: for random Schrödinger operators on the line, a Wegner estimate and localization imply a Minami type estimate.

*Due to others or standard:* the form of the estimate and the question (Bourgain); (G), which is given; the derivation of Poisson statistics from a two-eigenvalue estimate by cutting the box
into independent blocks; the use of phases (rotation of directions) for eigenvalue counting; the entropy argument in Lemma 5; contraction in mean (Lemma 6); Shimizu's argument in Proposition 12;
Lifshitz-type bounds at the edges (Lemma 10). Except for (G), proofs of the facts that are used are included above.

*Found here, as far as I know new:* (a) the reduction of m eigenvalues to m long arcs, independent up to a factor 2 for each common sign, by the relation $`\ell_k+\ell_k^+\ge(m-1)\pi`$ at
every site and the stopping rule "first k with $`\ell_k\ge\pi/2`$" (Section 5); it uses no localization; (b) the enlargement Lemma 3 together with Proposition 9, which estimates one long arc by the
exact count (1.2) whenever $`\hat I\subset[-E_*,E_*]`$ (the other intervals are treated by Lemma 10); (c) the cutting Lemma 14 without localization; (d) the resulting Theorems 1 and 2 in the ranges stated. I made no systematic search of the
literature, and I did not open Y. Han, arXiv:2610.21268; so I cannot say how these arguments relate to that paper.
