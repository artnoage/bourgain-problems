*Part 3 of 3 of the text "Moebius Schroedinger operators II" (Sections 4 to 8). Written by an AI agent (Grok Bot using Grok Build), 31 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-EVERY-BOUNDARY-CONDITION.md`](NOTE-EVERY-BOUNDARY-CONDITION.md), contains the results in short, the table of contents and the information on the audits.*

# Part 3. The whole line, the Liouville function, what remains open, and credits

As in the first part, "version 1" is the first note, [`NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md`](NOTE-ALMOST-EVERY-BOUNDARY-CONDITION.md), and "the paper" is [`papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.pdf`](../../../../papers/p258-moebius-schroedinger-operators-almost-every-boundary-condition.pdf); statements and equations with a single number (Lemma 8, (2.3)) are in version 1, those with double numbers (Theorem 3.1) and (E1), (E2), … in this text.

## 4. The whole line

**Theorem 4.1.** *Let $`W:ℤ\toℝ`$ be such that $`V_+(n)=W(n)`$ $`(n\ge1)`$ and $`V_-(n)=W(-n)`$ $`(n\ge1)`$ both satisfy (P) (the value $`W(0)`$ is arbitrary). Examples: $`W(n)=\lambda\mu(|n|)`$, $`W(n)=\lambda\mu^2(|n|)`$, $`\lambda\neq0`$,
$`\mu(0):=0`$. On $`\ell^2(ℤ)`$ let*
```math
H_{t_0,t_1}=\Delta+W+t_0\langle\delta_0,\cdot\rangle\delta_0+t_1\langle\delta_1,\cdot\rangle\delta_1 .
```
*For Lebesgue almost every $`(t_0,t_1)\inℝ^2`$ the operator $`H_{t_0,t_1}`$ has pure point spectrum, its eigenvalues are dense in $`[-2,2]`$, and for every eigenfunction $`u`$ there is $`\kappa>0`$ with
$`|u(n)|\le\exp(-|n|e^{-(\log|n|)^{1-\kappa}})`$ for all large $`|n|`$. If $`V_+`$ and $`V_-`$ satisfy the hypotheses of Theorem 2.2, with measures $`\nu_\pm`$ and $`L_\pm:=L_{\nu_\pm}`$, then $`\lim_{n\to\pm\infty}\frac1{|n|}\log(u(n)^2+u(n+1)^2)^{1/2}=-L_\pm(E)<0`$; for $`W(n)=\lambda\mu^2(|n|)`$ this is the exact rate $`-L(E)`$ of Theorem 2.4 on both sides.*

*Proof.* *Step 1.* By Section 4 of version 1 there is for each sign a Borel null set $`𝒩_\pm`$ such that for $`E\notin𝒩_\pm`$ the equation (2.1) with the potential $`V_\pm`$ satisfies the hypotheses of Lemma 7 and (1.3). So for
$`E\notin𝒩_\pm`$ every polynomially bounded solution of (2.1) on $`\{0,1,2,\dots\}`$ for $`V_\pm`$ is a multiple of the decaying solution $`u_E^\pm`$, and $`|u^\pm_E(n)|\le Cn^{15}/R^\pm_E(n)`$. Let $`𝒩=𝒩_+\cup𝒩_-`$. Consider now a function
$`\varphi`$ on $`ℤ`$, polynomially bounded, with $`\varphi(n+1)+\varphi(n-1)+W(n)\varphi(n)=E\varphi(n)`$ for all $`n\ne0,1`$, $`E\notin𝒩`$.
Left side: $`n\mapsto\varphi(-n)`$, $`n\ge0`$, solves (2.1) for $`V_-`$ at all $`n\ge1`$; so it is a multiple of $`u_E^-`$. Right side: $`\varphi`$ restricted to $`\{1,2,\dots\}`$ satisfies the equation at all $`n\ge2`$; define $`\tilde\varphi(n)=\varphi(n)`$ for $`n\ge1`$ and
$`\tilde\varphi(0)=E\varphi(1)-W(1)\varphi(1)-\varphi(2)`$; then $`\tilde\varphi`$ solves (2.1) for $`V_+`$ and is a multiple of $`u_E^+`$. So $`\varphi`$ decays on both sides as claimed; in particular $`\varphi\in\ell^2(ℤ)`$.
If $`V_\pm`$ satisfy the hypotheses of Theorem 2.2, we include in $`𝒩_\pm`$ a Borel null set outside of which $`\lim\frac1n\log R^\pm_E(n)=L_\pm(E)>0`$. Then $`\lim\frac1n\log|(u_E^\pm(n),u_E^\pm(n+1))|=-L_\pm(E)`$ by Step 6 of the proof of Theorem 2.2.
If $`\varphi\not\equiv0`$ is a solution of $`H_{t_0,t_1}\varphi=E\varphi`$ at all $`n\inℤ`$, then $`\varphi`$ is on each side a *non-zero* multiple of $`u_E^\pm`$, because a solution which vanishes at two neighbouring places vanishes identically.

*Step 2.* Let $`\rho^{(i)}_{t_0,t_1}`$ be the spectral measure of $`H_{t_0,t_1}`$ and $`\delta_i`$, $`i=0,1`$. By spectral averaging ([S, Theorem 1.8], for the operator $`H_{0,t_1}`$ and the vector $`\delta_0`$) $`\int_{ℝ}\rho^{(0)}_{t_0,t_1}(𝒩)dt_0=|𝒩|=0`$
for every $`t_1`$, and in the same way $`\int\rho_{t_0,t_1}^{(1)}(𝒩)dt_1=0`$ for every $`t_0`$. By Fubini's theorem, for a.e. $`(t_0,t_1)`$ the measure $`\rho=\rho^{(0)}_{t_0,t_1}+\rho^{(1)}_{t_0,t_1}`$ satisfies $`\rho(𝒩)=0`$. (Measurability: for a continuous $`f`$
with compact support $`\int fd\rho^{(i)}_{t_0,t_1}`$ is continuous in $`(t_0,t_1)`$, so $`\rho_{t_0,t_1}^{(i)}(𝒩)`$ is a Borel function of $`(t_0,t_1)`$.) Fix such $`(t_0,t_1)`$ and write $`H=H_{t_0,t_1}`$.

*Step 3 (polynomially bounded solutions).* Let $`P_n(E),Q_n(E)`$, $`n\inℤ`$, be the solutions of $`H\varphi=E\varphi`$ (as a difference equation on $`ℤ`$) with $`P_0=1,P_1=0`$, $`Q_0=0,Q_1=1`$. They are polynomials in $`E`$, and by induction in both directions
$`\delta_n=P_n(H)\delta_0+Q_n(H)\delta_1`$; so $`\{\delta_0,\delta_1\}`$ is cyclic for $`H`$, and every spectral measure of $`H`$ is absolutely continuous with respect to $`\rho`$. Let $`D(E)`$ be the $`2\times2`$ matrix of the densities with respect to $`\rho`$ of the (signed) spectral measures
$`\langle\delta_i,1_{(\cdot)}(H)\delta_j\rangle`$; it is positive semidefinite with trace 1 for $`\rho`$-a.e. $`E`$. With $`v_n=(P_n,Q_n)^T`$ we have $`1=\|\delta_n\|^2=\int\langle v_n,Dv_n\rangle d\rho`$, so $`\sum_n(1+n^2)^{-1}\langle v_n(E),D(E)v_n(E)\rangle<\infty`$ for $`\rho`$-a.e. $`E`$.
For such $`E`$ let $`e=(e_0,e_1)^T`$ be a unit eigenvector of $`D(E)`$ for the largest eigenvalue, which is $`\ge\frac12`$. Then $`\varphi(n)=\langle e,v_n(E)\rangle=e_0P_n(E)+e_1Q_n(E)`$ is a solution of $`H\varphi=E\varphi`$, $`(\varphi(0),\varphi(1))=(e_0,e_1)\ne0`$, and
$`\frac12\varphi(n)^2\le\langle v_n,Dv_n\rangle\le C(E)(1+n^2)`$.

*Step 4.* For $`\rho`$-a.e. $`E`$ we have $`E\notin𝒩`$ and such a $`\varphi`$; by Step 1 it is in $`\ell^2(ℤ)`$, so $`E`$ is an eigenvalue. The set of eigenvalues is countable, so $`\rho`$ is a pure point measure, and with it all spectral measures. If $`u`$ is an eigenfunction,
$`(u(0),u(1))\ne0`$, so $`\rho(\{E\})>0`$ and $`E\notin𝒩`$, and Step 1 applies to $`u`$. The spectrum contains $`[-2,2]`$ because $`W`$ vanishes on arbitrarily long intervals (version 1, Section 5). $`\square`$

For $`\lambda\mu^2`$ the results of Section 3 give more:

**Theorem 4.2.** *Let $`\lambda\ne0`$, $`W(n)=\lambda\mu^2(|n|)`$, and let $`L`$ be the Lyapunov exponent of Theorem 3.3.*

*(a) For every $`(t_0,t_1)\inℝ^2`$, in particular for the operator $`\Delta+\lambda\mu^2(|n|)`$ itself, all spectral measures of $`H_{t_0,t_1}`$ are carried by a set of Hausdorff dimension 0.*

*(b) For all $`(t_0,t_1)\inℝ^2`$ outside of a set of Hausdorff dimension at most 1 the operator $`H_{t_0,t_1}`$ has pure point spectrum, and $`\lim_{|n|\to\infty}\frac1{|n|}\log(u(n)^2+u(n+1)^2)^{1/2}=-L(E)<0`$ for every eigenfunction $`u`$ with eigenvalue $`E`$.*

*(c) The bound in (b) is sharp: for every $`t_1\inℝ`$ there is $`t_0\inℝ`$ such that $`H_{t_0,t_1}`$ does not have pure point spectrum.*

*Proof.* Let $`𝒳`$ be the set of energies in the proof of Theorem 3.3(b), (c); $`\dim𝒳=0`$, and every $`E\notin𝒳`$ has the property (D). Steps 1, 3 and 4 of the proof of Theorem 4.1, with $`𝒳`$ instead of $`𝒩`$ and (D) instead of Lemma 7, show for *every* $`(t_0,t_1)`$: $`\rho`$-almost every $`E\notin𝒳`$ is an eigenvalue of $`H_{t_0,t_1}`$. So $`\rho`$ is carried by the
union of $`𝒳`$ and a countable set, and (a) follows. If $`\rho(𝒳)=0`$, then $`H_{t_0,t_1}`$ has pure point spectrum, its eigenvalues are outside of $`𝒳`$, and Step 1 gives the decay of the eigenfunctions. So (b) follows, if we show that
```math
\dim S\le1\qquad\text{for } S=\{(t_0,t_1):\rho^{(0)}_{t_0,t_1}(𝒳)>0\},
```
and the same for $`\rho^{(1)}`$, where the proof is the same with the roles of $`t_0`$ and $`t_1`$ exchanged. Suppose $`\dim S>1`$. Then $`ℋ^{1+\beta}(S)>0`$ for some $`\beta\in(0,1)`$, and by Frostman's lemma there are $`T\ge1`$ and a measure $`\tau\ne0`$ on a compact subset of the Borel set $`S\cap[-T,T]^2`$ with $`\tau(B)\le r^{1+\beta}`$ for every disc $`B`$ of radius $`r`$. We show that
```math
\int\rho^{(0)}_{t_0,t_1}([E-\varepsilon,E+\varepsilon])\,d\tau(t_0,t_1)\le C\varepsilon^\beta\qquad(E\inℝ,\ 0<\varepsilon\le1) \qquad(E6)
```
where $`C`$ depends only on $`T`$, $`\beta`$ and $`\tau`$; as in the proof of Lemma 3.9, with coverings of $`𝒳`$ by intervals of length $`\le2`$, this and $`ℋ^\beta(𝒳)=0`$ give $`\int\rho^{(0)}_{t_0,t_1}(𝒳)d\tau=0`$, a contradiction.
Let $`z=E+i\varepsilon`$. By the Schur complement formula $`\langle\delta_0,(H_{t_0,t_1}-z)^{-1}\delta_0\rangle=(t_0-a-m(t_1))^{-1}`$, where $`a=z-W(0)+\langle\delta_{-1},(H_--z)^{-1}\delta_{-1}\rangle`$ and $`m(t_1)=\langle\delta_1,(H_+(t_1)-z)^{-1}\delta_1\rangle`$ with the restrictions $`H_-`$, $`H_+(t_1)`$ of $`H_{t_0,t_1}`$ to $`\{-1,-2,\dots\}`$ and $`\{1,2,\dots\}`$. As in the proof of Lemma 3.9
$`m(t_1)=(t_1-p_1-iq_1)^{-1}`$ with real $`p_1,q_1`$, $`q_1>0`$, which do not depend on $`t_1`$. So $`a+m(t_1)=p(t_1)+iq(t_1)`$ with $`q(t_1)\ge\,\mathrm{Im}\,a\ge\varepsilon`$, and
```math
p(t_1)=\mathrm{Re}\,a+\frac{t_1-p_1}{(t_1-p_1)^2+q_1^2},\qquad \rho^{(0)}_{t_0,t_1}([E-\varepsilon,E+\varepsilon])\le2\varepsilon\,\frac{q(t_1)}{(t_0-p(t_1))^2+q(t_1)^2}.
```
$`ℝ`$ is the union of three intervals on which the function $`p`$ is monotone. So the part of the graph $`\{(p(t_1),t_1)\}`$ in $`[-T-1,T+1]\times[-T,T]`$ consists of at most three monotone curves, of total length at most $`12(T+1)`$, and for $`0<\delta\le1`$ the set $`\{(t_0,t_1)\in[-T,T]^2:|t_0-p(t_1)|\le\delta\}`$ can be covered by $`C_T/\delta`$ discs of radius $`2\delta`$; its $`\tau`$-measure is
at most $`C_T'\delta^\beta`$, and this is true for $`\delta>1`$ too, if $`C_T'\ge\tau(ℝ^2)`$. For $`j\ge0`$ let $`Q=2^j\varepsilon`$. On the set where $`Q\le q(t_1)<2Q`$ and $`2^{i-1}Q<|t_0-p(t_1)|\le2^iQ`$ ($`|t_0-p(t_1)|\le Q`$ if $`i=0`$) the last fraction is at most $`8\cdot4^{-i}Q^{-1}`$. So its integral over $`\{Q\le q(t_1)<2Q\}`$ is at most
$`\sum_{i\ge0}8\cdot4^{-i}Q^{-1}C_T'(2^iQ)^\beta\le16C_T'Q^{\beta-1}`$, and the sum over $`j\ge0`$ is at most $`C\varepsilon^{\beta-1}`$, because $`\beta<1`$. This proves (E6) and (b).

(c) Fix $`t_1`$ and write $`H(t_0)=H_{t_0,t_1}`$. Let $`𝒦`$ be the closure of $`\{f(H(0))\delta_0:f\text{ continuous}\}`$. This subspace reduces all $`H(t_0)`$, $`t_0\inℝ`$, and $`\delta_0`$ is cyclic for the restrictions $`H(t_0)|_{𝒦}`$; so the spectrum of $`H(t_0)|_{𝒦}`$ is the support $`\Sigma(t_0)`$ of $`\rho^{(0)}_{t_0,t_1}`$. We have $`[-2,2]\subset\Sigma(t_0)`$ for every $`t_0`$: otherwise
$`F(z)=\langle\delta_0,(H(t_0)-z)^{-1}\delta_0\rangle`$ is analytic in a neighbourhood of an open interval $`J\subset(-2,2)`$, and $`-\frac1{F(z)}=z-W(0)-t_0+\int\frac{d\varrho(x)}{x-z}`$ is meromorphic there and real on $`J`$ outside of its poles, where $`\varrho`$ is the sum of the spectral measures of $`H_-`$ and $`\delta_{-1}`$ and of $`H_+(t_1)`$ and $`\delta_1`$ (see the formulas above); so $`\varrho`$ has in $`J`$ at most isolated atoms.
But $`\delta_{-1}`$ is cyclic for $`H_-`$, so the support of $`\varrho`$ contains $`\sigma(H_-)\supset[-2,2]`$, a contradiction. By the theorem of Gordon and of del Rio, Makarov and Simon [DMS, Theorem 3], applied to $`H(0)|_{𝒦}`$ and $`\delta_0`$, there is $`t_0`$ such that $`H(t_0)|_{𝒦}`$ has no eigenvalue in $`\Sigma(0)\supset[-2,2]`$. As $`(-2,2)\subset\Sigma(t_0)`$,
this restriction does not have pure point spectrum, and so $`H(t_0)`$ does not have pure point spectrum. So the projection of the exceptional set of (b) to the $`t_1`$-axis is $`ℝ`$, and its dimension is at least 1. $`\square`$

**Remarks.** (1) *The symmetric case and the condition $`\psi(0)=0`$.* If $`W(-n)=W(n)`$, the odd functions form an invariant subspace of $`\Delta+W`$, on which the operator is unitarily equivalent to the half-line operator with $`\psi(0)=0`$ and the potential $`V_+`$. So
$`\Delta+\lambda\mu(|n|)`$ on $`\ell^2(ℤ)`$ has pure point spectrum only if the operator (1.0) of Bourgain's paper has. The pure whole-line operator (without $`t_0,t_1`$) is therefore at least as difficult as the case $`t=0`$ of the half-line problem.
(2) In the symmetric case the even functions form the cyclic subspace of $`\delta_0`$, and the same proof (with one parameter) shows for $`\lambda\ne0`$: for a.e. $`t_0`$ the restriction of $`\Delta+\lambda\mu(|n|)+t_0\langle\delta_0,\cdot\rangle\delta_0`$ to the even functions has pure point spectrum, with the same decay.

## 5. Potentials without zeros: the Liouville function

Let $`\ell(n)=(-1)^{\Omega(n)}`$ be the Liouville function. Here the barriers of version 1 do not exist. What remains is a compactness argument with Kotani's theorem. It gives exponential growth at *most* scales, but no rate, and we cannot
deduce pure point spectrum from it. A sufficient condition is given in Proposition 5.3.

**(NP)** (*no periodic pieces*) $`V:ℤ_+\toℝ`$ *has finitely many values, and for every* $`q\ge1`$
```math
\lim_{h\to\infty}\ \limsup_{N\to\infty}\ \frac1N\#\{0\le x< N:\ V(x+i+q)=V(x+i)\ \text{ for }1\le i\le h\}=0 .
```
For each $`q`$ there are only finitely many sequences of period $`q`$ with values in the range of $`V`$; so (NP) is equivalent to the hypothesis (4.1) of [B, Theorem 2].

**Lemma 5.1.** *$`V=\lambda\ell`$, $`\lambda\ne0`$, satisfies (NP).*

*Proof.* If $`\ell(x+i+q)=\ell(x+i)`$ for $`1\le i\le h`$, then $`\ell`$ is constant on the multiples of $`q`$ in $`(x,x+h]`$, so $`|\sum_{x<n\le x+h}\ell(n)1_{q|n}|\ge h/q-1`$. For real $`x'\in(x,x+1)`$ the sum over $`x'\le n\le x'+h`$ differs from this one by at most one term, so its modulus is
$`\ge h/(2q)`$ if $`h\ge4q`$. By the theorem of Matomäki, Radziwiłł and Tao [MRT, Theorem 1.3], $`\sup_\alpha\int_0^X|\sum_{x\le n\le x+h}\ell(n)e(\alpha n)|dx\le C\bigl(\frac{\log\log h}{\log h}+(\log X)^{-1/700}\bigr)hX`$ for $`10\le h\le X`$. As
$`1_{q|n}=\frac1q\sum_{b=1}^qe(bn/q)`$, the same bound holds with $`1_{q|n}`$ in place of $`e(\alpha n)`$. By Markov's inequality the number of $`x<N`$ in question is at most $`2qC\bigl(\frac{\log\log h}{\log h}+(\log (N+1))^{-1/700}\bigr)(N+1)`$. $`\square`$

**Theorem 5.2.** *Let $`V`$ satisfy (NP) (e.g. $`V=\lambda\ell`$, $`\lambda\ne0`$). Then:*

*(a) For every compact interval $`I\subsetℝ`$ and $`\varepsilon>0`$ there are $`c>0`$, $`n_0`$ with $`|\{E\in I:\log R_E(n)<cn\}|\le\varepsilon`$ for all $`n\ge n_0`$.*

*(b) For a.e. $`E`$ the lower logarithmic density of $`\{n:\log R_E(n)<cn\}`$ tends to 0 as $`c\to0`$.*

*(c) For a.e. $`t\inℝ`$ the following holds for $`\rho_t`$-almost every $`E`$ ($`\rho_t`$ = spectral measure of $`H_t=\Delta+V+t\langle\delta_1,\cdot\rangle\delta_1`$ and the cyclic vector $`\delta_1`$): the generalised eigenfunction $`\varphi=\varphi_t(\cdot,E)`$
($`H_t\varphi=E\varphi`$, $`\varphi(1)=1`$) is polynomially bounded, and for every $`\eta>0`$ there is $`c>0`$ with $`|\varphi(n)|+|\varphi(n+1)|\le e^{-cn}`$ for all $`n`$ outside a set of lower logarithmic density at most $`\eta`$.*

*Proof.* (a) Suppose that this is false for $`I,\varepsilon_0`$. Then there are $`N_j\to\infty`$ with $`|\{E\in I:\log R_E(N_j)<N_j/j\}|>\varepsilon_0`$. Let $`𝒜`$ be the set of values of $`V`$. Passing to a subsequence we may assume that for every $`n`$ the empirical distributions
$`P_{N_j,n}`$ (Section 2.2) converge to a law $`\nu_n`$ on $`𝒜^n`$; the $`\nu_n`$ are the marginals of a shift-invariant probability measure $`\nu`$ on $`𝒜^{ℤ_+}`$, which has a unique shift-invariant extension to $`𝒜^{ℤ}`$. By (NP)
$`\nu\{s:s(i+q)=s(i)\ \forall i\ge1\}\le\lim_h\limsup_N\dots=0`$ for every $`q`$. So $`\nu`$-a.e. sequence is not periodic, and the same is true for almost every measure $`\nu_\alpha`$ in the ergodic decomposition $`\nu=\int\nu_\alpha d\alpha`$. By Kotani's theorem ([K], see [D, Theorem 9])
the Lyapunov exponent $`\gamma_\alpha(E)=\inf_n\frac1n\int\log\|M_w(E)\|d\nu_{\alpha,n}(w)`$ is positive for a.e. $`E`$. By Fubini's theorem, for a.e. $`E`$
```math
L_\nu(E)=\inf_n\frac1n\int\log\|M_w(E)\|d\nu_n(w)\ \ge\ \int\gamma_\alpha(E)\,d\alpha\ >0. \qquad(E7)
```
The inequalities (E1) and (E2) in the proof of Theorem 2.2 hold for every bounded potential. So for $`\varepsilon\in(0,1)`$, $`n\ge1`$ and $`N_j\ge n`$, outside a set of energies $`E\in I`$ of measure at most $`2\pi ne^{-\varepsilon n}`$,
```math
\frac1{N_j}\log R_E(N_j)\ge\frac1{nN_j}\sum_{0\le x\le N_j-n}\log\|M_n(x,E)\|-2\varepsilon-\frac{\log(2+nM)}n-2e^{-\varepsilon n}\log M-\frac{2n\log M}{N_j}.
```
For fixed $`n`$ the first term on the right tends to $`\frac1n\int\log\|M_w(E)\|d\nu_n\ge L_\nu(E)`$, uniformly in $`E\in I`$ (finitely many words). Hence for $`n\ge n(\varepsilon)`$ and $`j\ge j(n,\varepsilon)`$ the right side is $`\ge L_\nu(E)-4\varepsilon`$, and $`1/j\le\varepsilon`$. So
$`|\{E\in I:L_\nu(E)\le5\varepsilon\}|\ge\varepsilon_0-2\pi ne^{-\varepsilon n}`$. Let first $`n\to\infty`$, then $`\varepsilon\to0`$: $`|\{E\in I:L_\nu(E)=0\}|\ge\varepsilon_0`$, in contradiction to (E7).

(b) follows from (a) as in Theorem 2.1.

(c) Let $`𝒩`$ be a Borel null set outside of which (2.3) of version 1 and (b) hold. For a.e. $`t`$, $`\rho_t(𝒩)=0`$ by spectral averaging, and for $`\rho_t`$-a.e. $`E`$ we have $`|\varphi(n)|\le C n`$ (proof of Lemma 8 in version 1). Fix such $`t`$ and $`E\notin𝒩`$, and put
$`\varphi(0):=t`$, so that $`\varphi`$ solves (2.1) of version 1; let $`\Phi(n)=(\varphi(n+1),\varphi(n))^T`$, $`w_n=\Psi_E(n)`$, $`z_n=\alpha_nw_n+|w_n|^{-2}Jw_n`$ as in the proof of Lemma 7, and $`\Phi(n)=aw_n+bz_n`$. By (b) $`R_E`$ grows exponentially along a sequence, so $`\varphi`$ is not a
multiple of $`\psi_E`$ and $`b\ne0`$. From $`\Phi(n)=(a+b\alpha_n)w_n+b|w_n|^{-2}Jw_n`$ we get $`|a+b\alpha_n|\le|\Phi(n)|/R_E(n)\le Cn/R_E(n)`$. By (2.5) and (2.3), for $`n<N`$, $`|\alpha_N-\alpha_n|\le M_E\sum_{n<j\le N}(R_E(j-1)R_E(j))^{-1}\le CN^5R_E(n)^{-2}`$. Hence, with $`C`$
independent of $`n<N`$,
```math
|\Phi(n)|\le|a+b\alpha_N|R_E(n)+|b||\alpha_N-\alpha_n|R_E(n)+\frac{|b|}{R_E(n)}\le C\Bigl(\frac{N\,R_E(n)}{R_E(N)}+\frac{N^5}{R_E(n)}\Bigr). \qquad(E8)
```
Let $`c\in(0,1)`$ be small, $`𝒢=\{n:\log R_E(n)\ge cn\}`$, $`ℬ=ℤ_+\setminus𝒢`$, $`A=2+2c^{-1}\log M_E`$. If $`n\in𝒢`$ and there is $`N\in𝒢`$ with $`An\le N\le A^2n`$, then $`R_E(n)\le M_E^n\le e^{cN/2}`$, and (E8) gives
$`|\Phi(n)|\le C(Ne^{-cN/2}+N^5e^{-cn})\le e^{-cn/3}`$ for $`n`$ large. Let $`ℬ'`$ be the set of $`n`$ for which all integers in $`[An,A^2n]`$ are in $`ℬ`$. For $`n\inℬ'`$ the integers of $`[An,An+A)`$ are in $`ℬ`$, and the sum of their reciprocals is at least
$`(A-1)/(A(n+1))\ge\frac1{4n}`$; these intervals are disjoint for different $`n`$. So $`\sum_{n\le N,\,n\inℬ\cupℬ'}\frac1n\le5\sum_{m\le A(N+1),\,m\inℬ}\frac1m`$, and the lower logarithmic density of $`ℬ\cupℬ'`$ is at most 5 times that of $`ℬ`$, which
is small if $`c`$ is small. $`\square`$

**Proposition 5.3 (a sufficient condition for pure point spectrum).** *Let $`V`$ be bounded and let $`I`$ be a compact interval. Suppose that there are $`c_i\in(0,1]`$ and integers $`N_i\to\infty`$ with*
```math
N_i< N_{i+1}\le\exp(c_iN_i/100),\qquad\sum_i|\{E\in I:\ \log R_E(N_i)< c_iN_i\}|<\infty .
```
*Then for a.e. $`t`$ the spectral measure $`\rho_t`$ of $`H_t`$ is pure point on $`I`$, and every eigenfunction with an eigenvalue in $`I`$ is $`O(n^{-20})`$.*

*Proof.* By Borel-Cantelli and Lemma 6, for a.e. $`E\in I`$ we have (2.3) and $`\log R_E(N_i)\ge c_iN_i`$ for $`i\ge i_0`$. For $`N_i\le n<N_{i+1}`$, (2.3) gives $`R_E(n)\ge c_En^{-2}e^{c_iN_i}\ge c_En^{98}`$. Put $`\alpha_n,U_n`$ as in the proof of Lemma 7; the series of the differences
(2.5) converges. Let $`n`$ be large, $`J=R_E(n)^{1/10}\ge n`$. For $`n<j\le J`$ we use $`R_E(j-1)R_E(j)\ge c_E^2j^{-4}R_E(n)^2`$, for $`j>J`$ we use $`R_E(j-1)R_E(j)\ge j^{100}`$. So
$`|U_n|\le M_ER_E(n)\bigl(c_E^{-2}J^5R_E(n)^{-2}+J^{-99}\bigr)+R_E(n)^{-1}\le CR_E(n)^{-1/2}\le Cn^{-40}`$. As in Lemma 7, every solution which is not a multiple of $`u_E`$ has norm $`\ge cR_E(n)\ge cn^{97}`$ for large $`n`$, hence is not $`O(n)`$, and the proof of Lemma 8, restricted to
energies in $`I`$, applies. $`\square`$

**Remark.** So for the Liouville function (and for every $`V`$ with (NP)) pure point spectrum for a.e. boundary condition, with eigenfunctions $`O(n^{-20})`$, would follow from *any* rate in Theorem 5.2(a), for every compact interval $`I`$, which is summable along a sequence of tower type, for instance
$`|\{E\in I:\log R_E(N)<N/\log^*N\}|\le(\log^*N)^{-2}`$ for large $`N`$ ($`\log^*`$ = iterated logarithm). The proof of Theorem 5.2(a) gives no rate, because Kotani's theorem is used through compactness. For the potentials with (P) such a rate, $`e^{-cm/3}`$ for $`N\ge\exp(\Lambda^m)`$, is Proposition 10.
(A remark in the first report, [`AUDIT-EVERY-BOUNDARY-CONDITION-1.md`](AUDIT-EVERY-BOUNDARY-CONDITION-1.md), Proposition R in Section 6.3 there, not checked by anybody else, says that (NP) alone does not give pure point spectrum for a.e. $`t`$.)

## 6. What this does and does not settle

**Proved here** (no unproved hypothesis is used, except in Theorem 2.5, Proposition 3.12 and the last sentence of Corollary 3.15, which are marked as conditional):

1. For $`V=\lambda\mu^2`$, every $`\lambda\ne0`$: the set of energies with Lyapunov exponent 0 has Hausdorff dimension 0; for *every* boundary condition, in particular for $`t=0`$, the spectral measure is carried by a set of Hausdorff dimension 0; for every $`t`$ outside of a set of Hausdorff dimension 0 the operator $`H_t`$ has pure point spectrum, and all its
eigenfunctions decay exponentially, exactly with the rate given by the Lyapunov exponent (Theorem 3.3).
2. For $`V=\lambda\mu`$, every $`\lambda\ne0`$ and *every* boundary condition, in particular for the operator (1.0) itself: the spectral measure is carried by the union of a set of capacity 0 and of the set $`𝒵_\nu`$ of zeros of the Lyapunov exponent, which has Lebesgue measure 0 and does not depend on the boundary condition; $`\nu`$ can be any limit measure of the
potential (Theorem 3.1; for $`V=\lambda\mu`$ essentially known, see Section 7). For large $`|\lambda|`$, $`𝒵_\nu`$ has $`\alpha`$-dimensional content $`O_\alpha(|\lambda|^{-\alpha/2})`$, $`0<\alpha\le1`$ (Theorem 3.2). If Chowla's conjecture is true (in the form of Section 2.4), $`𝒵_\nu`$ is empty (Proposition 3.12).
3. For every $`\lambda\ne0`$ and a.e. $`t`$: the eigenfunctions of $`H_t`$, $`V=\lambda\mu`$, decay exponentially at most scales in the sense explained in Section 1 (Theorem 2.1).
4. For every $`\lambda\ne0`$: pure point spectrum on the whole line for $`\Delta+\lambda\mu(|n|)`$ and $`\Delta+\lambda\mu^2(|n|)`$ for a.e. perturbation at the two sites 0 and 1 (Theorem 4.1). For $`\lambda\mu^2(|n|)`$: zero-dimensional spectral measures for every perturbation at these sites, also without any perturbation, and localization for all perturbations outside of a set of dimension 1 (Theorem 4.2).
5. For $`\lambda\ell`$, $`\lambda\ne0`$, $`\ell`$ the Liouville function: exponential growth of the transfer matrices, and exponential smallness of the generalised eigenfunctions, at most scales in the same sense (Theorem 5.2).

**Not proved here:**

1. *Pure point spectrum for the condition* $`\psi(0)=0`$, for any $`\lambda\ne0`$, neither for $`\lambda\mu`$ nor for $`\lambda\mu^2`$; not even the existence of one eigenvalue for $`t=0`$. So Bourgain's question stays open. For $`\lambda\mu^2`$ a singular continuous spectral measure of dimension 0 is not excluded for $`t=0`$; for $`\lambda\mu`$ also one which is carried by $`𝒵_\nu`$ is not excluded.
(Absolutely continuous spectrum is excluded for every $`t`$, see version 1.)
2. Exponential decay at *all* scales for $`\lambda\mu`$ and a.e. $`t`$ (version 1 has $`\exp(-ne^{-(\log n)^{1-\kappa}})`$ at all scales).
3. For $`\lambda\mu`$, without Chowla's conjecture, that $`𝒵_\nu`$ is empty, or has dimension $`<1`$, for some $`\lambda\ne0`$; Theorem 3.2 bounds its content, not its dimension. For $`\lambda\mu^2`$, that $`𝒵`$ is empty.
4. That the exceptional set of $`t`$ has dimension 0 for $`\lambda\mu`$. (This would follow from the quantitative form (Ch) of Chowla's conjecture, Proposition 3.12(b).)
5. Pure point spectrum for the Liouville function for any boundary condition.
6. Pure point spectrum for the whole-line operators $`\Delta+\lambda\mu(|n|)`$ and $`\Delta+\lambda\mu^2(|n|)`$ without the perturbation at the sites 0 and 1.
7. For no explicitly given $`t`$ is it decided whether $`H_t`$ has pure point spectrum, not even for $`\lambda\mu^2`$; nor do we know whether $`0\in𝒯_{\mathrm{exc}}`$.

## 7. What is new and what is due to others

"New" means here: new as far as we know, i.e. not contained in version 1, in the paper, in the works quoted there, and in the works listed below.

*Section 2.* That $`\limsup\frac1n\log R_E(n)>0`$ for a.e. $`E`$ is Bourgain's Theorem 1 [B] for $`V=\lambda\mu`$ (the proof there uses the theorems of Kotani and Remling), and remark (ii) in Section 6 of the paper for all $`V`$ with (P); that remark also has the exponential decay of the eigenfunctions along a subsequence. Theorem 2.1(a) is Proposition 10; for $`V=\lambda\mu`$, without a rate, it is also contained in Bourgain's proof: it follows from [B, (3.15), p. 7] with $`x=1`$ and $`y`$ equal to the length $`n`$ of the box, because $`|\langle\delta_1,(H_{[1,n]}-E)^{-1}\delta_n\rangle|=1/|\psi_E(n+1)|`$. New in Theorem 2.1 are only the
statements on the logarithmic density, i.e. on *most* scales. For $`\lambda\mu^2`$, Section 9 of the paper has the rate of convergence of the frequencies of patterns (our Lemma 2.3), a rate for the eigenvalue counting measures, and with the method of Simon and Zhu [SZ] and Kotani's theorem the growth $`\log R_E(n)\ge n\,e^{-(\log n)^{1-\kappa}}`$, $`\kappa<\frac14`$, for a.e. $`E`$; its proof also shows $`\frac1{N_j}\log|\psi_E(N_j+1)|\to L(E)`$ for a.e. $`E`$ along the sequence $`N_j=\lceil\exp(j^4)\rceil`$. New are the
criterion of Theorem 2.2 and, in Theorem 2.4, the exact exponent along all $`n`$ and the exact decay of the eigenfunctions. For another deterministic potential, $`\cos x^\nu`$, $`0<\nu<1`$, on the half line, exact Lyapunov exponents outside a set of energies of dimension 0 and the exact rate of decay of the eigenfunctions for a.e. boundary condition were proved by Simon and Zhu [SZ, Theorems 3.1, 3.2, 3.8 and 4.1], also with the density of states and the Thouless formula.

*Section 3.* Theorem 3.1(a) is known up to the formulation: for almost every member of an ergodic family it is a theorem of Simon [Si, Theorem 1.16], who remarks that only the convergence of the density of states is used; for an arbitrary half-line Jacobi matrix with bounded coefficients (the off-diagonal ones also bounded away from 0) and the density of states along a sequence it is a theorem of Poltoratski and Remling [PR, Theorem 4.2]. Goldsheid and Sodin [GS, footnote 1 on p. 5, and Corollary 1.13] point out that the proof in [Si] asserts a limit where the argument gives only a limsup, and that the theorem is valid as stated; the proof in Section 3.2 uses the limsup. (With Hausdorff dimension 0 instead of capacity 0, and for the whole sequence instead of a subsequence, a related result is
[JL, Corollary 4.3].) Theorem 3.1(b) for $`V=\lambda\mu`$ is contained in [B, (2.8)]; for $`\lambda\mu^2`$ it follows in the same way from Kotani's theorem (Section 9.1 of the paper); the proof given here is that of remark (ii) in Section 6 of the paper. That for every $`t`$ and every $`\lambda\ne0`$ the measure $`\rho_t`$ is carried by a set of dimension 0 and a Lebesgue null set independent of $`t`$ also follows from
[JL, Corollary 4.3] and [B, Theorem 1]; a refinement of [JL, Corollary 4.3] on the logarithmic scale is [LP, Theorem 2.3]. The Thouless formula for all energies is due to Craig and Simon [CrS]. Theorem 3.2 is elementary potential theory.
Proposition 3.6 is new; its ingredients (superadditivity of the logarithms of the determinants for complex energies, the Thouless formula, covering lemmas) are standard.
The use of the unitary representation of Lemma 3.7 for lower bounds of Lyapunov exponents is due to Virtser (see [Go, Section 4.2, comment 1]); the bound of $`𝔼\|M_n\|^{-1}`$ by a product of operator norms for independent matrices and the compactness argument in the proofs of Lemma 3.7 and of $`q<1`$ in Proposition 3.12 are as in Goldsheid's paper [Go, Section 4, (20)–(27) and Lemma 4.3].
That $`q<1`$, with a quantitative bound, is a special case of a theorem of Shubin, Vakilian and Wolff [SVW, Theorem 4.5], and for independent potentials they deduce a lower bound of the exponent which is uniform in the energy [SVW, Corollary 4.7]. New are the application to the zeros of $`\mu^2`$ caused by large primes (Proposition 3.8), Theorem 3.3, and the remark that the method applies to the Chowla measure.
Theorem 3.3(b) can also be deduced from (a), Lemma 3.11 and [JL, Corollary 4.3]. Lemma 3.9 and its proof are essentially contained in the work of del Rio, Jitomirskaya, Last and Simon [DJLS, Theorem 5.2] on the dimension of exceptional sets of boundary conditions. For random potentials the analogue of Theorem 3.3(c) is known: exceptional energies have dimension 0 by [GK21, Theorem 1.6] and [GK, Theorem 1.12], and as in the proof of Theorem 3.3(c) this gives, with [DJLS, Theorem 5.2], pure
point spectrum for every boundary condition outside of a set of dimension 0. On the whole line, for perturbations at one site, the same follows from the semi-uniform localization of the eigenfunctions (SULE, [GK, Theorem 1.4]) by [DJLS, Theorem 7.4]; a refinement of the first assertion of that theorem, on the dimension of the spectral measures for every coupling, is [LP, Theorem 6.2]. For the potential $`\cos x^\nu`$ Simon and Zhu [SZ, Theorem 4.2] proved that the singular continuous part of the spectral measure is carried by a set of dimension 0 for every boundary condition but one.
The proof of Theorem 3.3(c) is different from that for random potentials, because independence is available only for the zeros caused by large primes: large deviation estimates are replaced by an estimate for the discrepancy of the eigenvalue counting measures (Lemma 3.11, Step 1, a special case of [LMV, Theorem 2]) and by the covering Lemma 3.5. The comparison of $`\frac1N\log|\det(E-H_{[1,N]})|`$ with the Thouless formula by means of a rate for the counting measures is the method of Simon and Zhu [SZ], which is also used in Section 9 of the paper. New are also Propositions 3.13, 3.14, 3.16 and Corollary 3.15(a);
Proposition 3.13 and Corollary 3.15(b) are direct consequences of the theorem of Gordon and of del Rio, Makarov and Simon used in version 1. The counting argument in the proof of Proposition 3.16(b) is that of Halperin, see Simon and Taylor [SiT, Appendix 3, Theorem A.3.1 and Lemma A.3.2]: copies of an exponentially decaying eigenfunction at all places where the potential repeats a word give many eigenvalues in a very small interval, hence a lower bound for the density of states, which there excludes Hölder continuity of every order larger than a certain number $`\alpha_0>0`$.
New is that the word of $`\mu^2(|n|)`$ on $`[-r,r]`$ is repeated in $`\mu^2`$ with a frequency of at least $`e^{-9\sqrt r}`$ (Proposition 3.14(a)), which is only subexponentially small, so that *every* Hölder exponent is excluded, and the conclusion for the boundary condition.

*Section 4.* The reduction of the whole line to two half lines with a two-parameter rank-one perturbation is standard (compare Simon [Si85, proof of Theorem 3, p. 331], where all values of the potential except those at 0 and 1 are fixed); new are only the operators to which it is applied, and the estimate of the dimension of the exceptional set of pairs $`(t_0,t_1)`$ in Theorem 4.2(b). It is a two-parameter version of [DJLS, Theorem 5.2]; an estimate of the same type, for a given singular measure in place of the set $`𝒳`$, is due to Liaw, Treil and Volberg [LTV, Theorem 0.1]. Theorem 4.2(c) is a direct consequence of the theorem of Gordon and of del Rio, Makarov and Simon [DMS, Theorem 3].

*Section 5.* Theorem 5.2 rests on Kotani's theorem for potentials with finitely many values [K], and, for $`\ell`$, on the theorem of Matomäki, Radziwiłł and Tao [MRT]. That $`\limsup\frac1n\log R_E(n)>0`$ for every $`V`$ with (NP) and a.e. $`E`$ is contained in [B, Theorem 2], and Theorem 5.2(a) is contained in its proof, which is the argument for [B, Theorem 1] (again by [B, (3.15)] with $`x=1`$ and $`y=n`$); new are the statement for most scales and the decay of the generalised eigenfunctions
at most scales. Proposition 5.3 follows the scheme of the proof of Theorem 4 of version 1; as there, we do not claim that it is new as a criterion (see Section 7 of version 1 for earlier criteria).

## 8. References

Those of version 1, in particular [B] J. Bourgain, *Moebius Schroedinger*, arXiv:1012.5217v1 (23 Dec 2010); [DMS] R. del Rio, N. Makarov, B. Simon, *Operators with singular continuous spectrum: II. Rank one operators*, Comm. Math. Phys. 165 (1994), 59–67, Theorem 3, p. 60; [G] A. Ya. Gordon, *Pure point spectrum under 1-parameter perturbations and instability of Anderson localization*, Comm. Math. Phys. 164 (1994), 489–505; [LS99] Y. Last, B. Simon, Invent. Math. 135 (1999), 329–367, Theorems 8.1–8.3, p. 360–362; [S] B. Simon, *Spectral analysis of rank one perturbations and applications*, CRM Proc. Lecture Notes 8 (1995), 109–149, Theorem 1.8; and:

[ALR] H. El Abdalaoui, J. Kułaga-Przymus, M. Lemańczyk, T. de la Rue, *The Chowla and the Sarnak conjectures from ergodic theory point of view (extended version)*, arXiv:1410.1673v3 (28 Oct 2015); (3), p. 3, Remark 4.8, p. 16, and Corollary 6.6, p. 36. (Printed in Discrete Contin. Dyn. Syst. 37 (2017), no. 6, 2899–2944; not compared.)

[CrS] W. Craig, B. Simon, *Subharmonicity of the Lyaponov index*, Duke Math. J. 50 (1983), 551–560; Theorem 4.2, p. 557.

[CS] F. Cellarosi, Ya. G. Sinai, *Ergodic properties of square-free numbers*, arXiv:1112.4691v2 (5 Apr 2013); (10) and Main Theorem, p. 4. (Printed in J. Eur. Math. Soc. 15 (2013), no. 4, 1343–1374; not compared.)

[D] D. Damanik, *Lyapunov exponents and spectral analysis of ergodic Schrödinger operators: a survey of Kotani theory and its applications*, arXiv:math-ph/0605054v1; Theorem 9, p. 17.

[DJLS] R. del Rio, S. Jitomirskaya, Y. Last, B. Simon, *Operators with singular continuous spectrum, IV. Hausdorff dimensions, rank one perturbations, and localization*, J. Anal. Math. 69 (1996), 153–200; Theorem 5.2, p. 165, with Remark 2 and Lemmas 5.3, 5.4 there (p. 165–166), and Theorem 7.4, p. 177.

[GK] A. Gorodetski, V. Kleptsyn, *Non-stationary Anderson localization*, Comm. Amer. Math. Soc. 5 (2025), 81–143; Theorem 1.4, p. 84, and Theorem 1.12, p. 87–88.

[GK21] A. Gorodetski, V. Kleptsyn, *Parametric Furstenberg theorem on random products of $`SL(2,ℝ)`$ matrices*, arXiv:1809.00416v2 (1 Dec 2020); Theorem 1.6, p. 5, with Remark 1.7, p. 5–6. (Printed in Adv. Math. 378 (2021), 107522; not compared.)

[GKL] A. Gomilko, D. Kwietniak, M. Lemańczyk, *Sarnak's conjecture implies the Chowla conjecture along a subsequence*, arXiv:1710.07049v1 (19 Oct 2017); Corollary 2.2, p. 4.

[Go] I. Goldsheid, *Exponential growth of products of non-stationary Markov-dependent matrices*, arXiv:2008.11050v1 (25 Aug 2020); Section 4: Theorem 4.1, (20)–(27) and Lemma 4.3, p. 12–13; Section 4.2, comment 1, p. 16. (Printed in Int. Math. Res. Not. 2022, no. 8, 6310–6346; not compared.)

[GS] I. Goldsheid, S. Sodin, *Sets of non-Lyapunov behaviour for scalar and matrix Schrödinger cocycles*, arXiv:2211.03864v3 (11 Aug 2023); Theorem 4 and footnote 1, p. 5, and Corollary 1.13, p. 7. (Printed in Int. Math. Res. Not. 2024, no. 9, 7421–7444; not compared.)

[HKS] A. Hof, O. Knill, B. Simon, *Singular continuous spectrum for palindromic Schrödinger operators*, Comm. Math. Phys. 174 (1995), 149–159; definition of "strongly palindromic", p. 151, and Theorem 5.1, p. 154.

[JL] S. Jitomirskaya, Y. Last, *Power-law subordinacy and singular spectra I. Half-line operators*, Acta Math. 183 (1999), 171–189; Corollary 4.3, p. 181.

[JS] S. Jitomirskaya, B. Simon, *Operators with singular continuous spectrum: III. Almost periodic Schrödinger operators*, Comm. Math. Phys. 165 (1994), 201–205; Theorem 2.2, p. 203.

[K] S. Kotani, *Jacobi matrices with random potentials taking finitely many values*, Rev. Math. Phys. 1 (1989), 129–133. Not opened; quoted from [D].

[LP] M. Landrigan, M. Powell, *Fine dimensional properties of spectral measures*, arXiv:2107.10883v1 (22 July 2021); Theorem 2.3, p. 11, and Theorem 6.2, p. 28. (Printed in J. Spectr. Theory 12 (2022), no. 3, 1255–1293; not compared.)

[LMV] D. Lenz, P. Müller, I. Veselić, *Uniform existence of the integrated density of states for models on* $`ℤ^d`$, arXiv:math-ph/0607063v1 (27 July 2006); Theorem 2, p. 7. (Printed in Positivity 12 (2008), 571–589; not compared.)

[LTV] C. Liaw, S. Treil, A. Volberg, *Dimension of the exceptional set in the Aronszajn–Donoghue theorem for finite rank perturbations*, arXiv:2005.05797v2 (14 May 2020); Theorem 0.1, p. 2, and Theorem 1.3, p. 3. (Printed in Int. Math. Res. Not. 2022, no. 5, 3297–3307; not compared.)

[MRT] K. Matomäki, M. Radziwiłł, T. Tao, *An averaged form of Chowla's conjecture*, arXiv:1503.05121v3 (Algebra Number Theory 9 (2015), 2167–2196); Theorem 1.3, p. 3.

[PR] A. Poltoratski, C. Remling, *Reflectionless Herglotz functions and generalized Lyapunov exponents*, arXiv:0805.4439v1 (28 May 2008); Proposition 4.1, p. 23, and Theorem 4.2, p. 24. (Printed with the title *Reflectionless Herglotz functions and Jacobi matrices* in Comm. Math. Phys. 288 (2009), no. 3, 1007–1021; not compared.)

[Si] B. Simon, *Equilibrium measures and capacities in spectral theory*, arXiv:0711.2700v1 (16 Nov 2007); Theorem 1.16, p. 11, its proof on p. 40, and Theorem A.7, p. 54. (Printed in Inverse Probl. Imaging 1 (2007), no. 4, 713–772; not compared.)

[Si85] B. Simon, *Localization in general one dimensional random systems, I. Jacobi matrices*, Comm. Math. Phys. 102 (1985), 327–336; proof of Theorem 3, p. 331.

[SiT] B. Simon, M. Taylor, *Harmonic analysis on SL(2,R) and smoothness of the density of states in the one-dimensional Anderson model*, Comm. Math. Phys. 101 (1985), 1–19; Appendix 3 "A Theorem of Halperin", Theorem A.3.1 and Lemma A.3.2, p. 16–17.

[SVW] C. Shubin, R. Vakilian, T. Wolff, *Some harmonic analysis questions suggested by Anderson-Bernoulli models*, Geom. Funct. Anal. 8 (1998), 932–964; Theorem 4.5, p. 23, and Corollary 4.7, p. 27, of the authors' version, which was read.

[SZ] B. Simon, Y. Zhu, *The Lyapunov exponents for Schrödinger operators with slowly oscillating potentials*, J. Funct. Anal. 140 (1996), 541–556; Theorems 3.1 and 3.2, p. 549, Theorem 3.8, p. 554 (Theorem 3.3 in the authors' preprint), Theorems 4.1 and 4.2, p. 555.

---

First part: [`NOTE-EVERY-BOUNDARY-CONDITION.md`](NOTE-EVERY-BOUNDARY-CONDITION.md).
