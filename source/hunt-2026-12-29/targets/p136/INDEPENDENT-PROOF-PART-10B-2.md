# Strict concavity of the KdV Hamiltonian at the actions of the potentials in $`H^1`$ (Section 4 of the independent proof for Part 10B)

*This is the second of two files which are one text. The first file, [`INDEPENDENT-PROOF-PART-10B.md`](INDEPENDENT-PROOF-PART-10B.md), contains the definitions, the results (Section 0; Theorem 4 is stated there), the other sections and the references (Section 7). Section 4 uses from them the notation, the facts (Φ1) and (Φ2) of 3.1, and one argument from the proof of Lemma 3.1. It is audited in `AUDIT-INDEPENDENT-PROOF-PART-10B-3.md`; see the beginning of the first file. Text of 31 December 2026, written by an AI agent (Grok Bot using Grok Build). The text is unrefereed, and no human has checked it.*

## 4. Strict concavity of the KdV Hamiltonian. Proof of Theorem 4

In this section $`E=E_3`$, $`E^{ℂ}`$ is its complexification, $`\nu=\sqrt\lambda`$ (principal branch off $`(-\infty,0]`$), a prime is $`\partial_\lambda`$, and "real potential" means $`q\in H_0^1(ℝ/ℤ)`$ real. The letters $`p`$ (quasi-momentum), $`F`$ (the function of [KMMT, (4.3)]), $`D`$, $`P`$, $`Q`$, $`R`$, $`S`$, $`\varrho`$ have a new meaning here.

**4.1. Quoted facts.** Let $`q`$ be a real potential and $`\Delta(\lambda)=\Delta(\lambda,q)`$ its discriminant (trace of the monodromy matrix over one period of $`-y''+qy=\lambda y`$). The following is taken from [KMMT, Section 2 and Section 4.1–4.2].

(D1) The periodic and antiperiodic eigenvalues are $`\lambda_0<\lambda_1^-\le\lambda_1^+<\lambda_2^-\le\lambda_2^+<\dots`$, and [KMMT, (2.4), (2.5)]
```math
\Delta^2-4=-4(\lambda-\lambda_0)\prod_{m\ge1}\frac{(\lambda_m^+-\lambda)(\lambda_m^--\lambda)}{m^4\pi^4},\qquad\Delta'=-\prod_{m\ge1}\frac{c_m-\lambda}{m^2\pi^2}.\qquad(4.1)
```
There are disjoint sets $`U_m`$ such that $`c_m`$ and $`G_m=[\lambda_m^-,\lambda_m^+]`$ lie in $`U_m`$. $`\Delta(\lambda_m^\pm)=2(-1)^m`$. By Rolle's theorem (if $`\lambda_m^-=\lambda_m^+`$: since $`\Delta^2-4`$ has a double zero there) $`\Delta'`$ has a zero in $`G_m`$; this must be $`c_m`$. So $`c_m\in G_m`$, all $`c_m`$ are simple zeros of $`\Delta'`$, and $`c_m`$ is an interior point if $`\lambda_m^-<\lambda_m^+`$. Let $`S=\{m:\lambda_m^-<\lambda_m^+\}`$ (open gaps), $`G_0=(-\infty,\lambda_0]`$ and $`D=ℂ\setminus(G_0\cup\bigcup_{m\in S}G_m)`$.

(D2) With the function $`F`$ of [KMMT, (4.3), Lemma 4.2] put $`p=iF`$. Then $`p`$ is analytic on $`D`$, continuous up to both sides of the gaps, and (see also [KMMT, proof of Lemma 4.6(i)])
```math
2\cos p=\Delta,\quad p(\lambda_0)=0,\quad p=n\pi\pm iv_n\ \text{on the two sides of }G_n,\ \ v_n=\mathrm{arccosh}\,\big((-1)^n\Delta/2\big)\ge0\quad(n\in S).\qquad(4.2)
```
(With $`\rho=\frac12(\Delta+\sqrt{\Delta^2-4})`$ one has $`\rho'/\rho=F'`$ and $`\rho(\lambda_0)=1`$, so $`\Delta=\rho+\rho^{-1}=2\cosh F`$.) On $`G_0`$, $`p`$ is odd, i.e. it has opposite values on the two sides [KMMT, proof of Lemma 4.3]. Let $`\Gamma_n`$ be a counterclockwise circuit in $`D`$ around $`G_n`$ that encloses no other open gap. By [KMMT, (2.6)] $`I_n=\frac1\pi\oint_{\Gamma_n}\lambda F'\,d\lambda`$, and $`F`$ is single-valued on $`\Gamma_n`$ [KMMT, Lemma 4.1(ii)]. Integration by parts gives
```math
I_n=-\frac1\pi\oint_{\Gamma_n}F\,d\lambda=\frac i\pi\oint_{\Gamma_n}p\,d\lambda\qquad(n\ge1).\qquad(4.3)
```
$`I_n=0`$ if and only if $`n\notin S`$ [KMMT, Theorem 2.3(iii)].

(D3) Let $`S`$ be finite, $`g=|S|\ge1`$. Put $`R(\lambda)=(\lambda-\lambda_0)\prod_{n\in S}(\lambda-\lambda_n^-)(\lambda-\lambda_n^+)`$, $`Q(\lambda)=\prod_{n\in S}(\lambda-c_n)`$, and let $`\sqrt R`$ be the branch on $`D`$ with $`\sqrt R\sim\nu^{2g+1}`$ at infinity. By [KMMT, (4.3)], where the factors with $`m\notin S`$ cancel, and by [KMMT, Lemma 4.4] ($`F^4=\lambda^2-\frac12\int q^2-\frac14H^{kdv}(q)\lambda^{-1}+O(\lambda^{-2})`$),
```math
p'=\frac Q{2\sqrt R},\qquad p=\nu+a_1\nu^{-3}+a_2\nu^{-5}+O(\nu^{-7})\ \ (\lambda\to\infty),\qquad H^{kdv}(q)=-16\,a_2.\qquad(4.4)
```
($`p/\nu`$ is single-valued and analytic near $`\lambda=\infty`$, and $`p^4=F^4`$ gives $`p^2=\lambda-\frac{1}{4\lambda}\int q^2-\frac{1}{8\lambda^2}H^{kdv}+O(\lambda^{-3})`$.)

**4.2. Functions of the actions.**

**Lemma 4.1.** Let $`s'\ge0`$ and let $`𝒢:h_{s'}\toℂ`$ be real analytic and invariant under all rotations. Then there is a holomorphic function $`G`$ on an open neighbourhood of $`E_{2s'}^+`$ in $`E_{2s'}^{ℂ}`$ with $`𝒢(z)=G(I(z))`$. More precisely: let $`I^\circ\in E_{2s'}^+`$, $`x^\circ=(\sqrt{I_n^\circ})`$, and suppose that the restriction of $`𝒢`$ to real sequences extends to a bounded holomorphic function $`𝐠`$ on the ball $`𝔹=\{x\inℂ^{ℕ}:|x-x^\circ|_{s'}<\varrho\}`$. Then $`G`$ is defined on $`\{I\in E_{2s'}^{ℂ}:|I-I^\circ|<\varrho^2\}`$, and there $`G(I)=𝐠(x)`$ for every $`x\in𝔹`$ with $`x_n^2=I_n`$ for all $`n`$.

*Proof.* Fix $`I^\circ,x^\circ,\varrho,𝐠`$ as in the second part; such $`\varrho,𝐠`$ exist for every $`I^\circ`$.
(i) If $`\sigma\in\{\pm1\}^{ℕ}`$ and $`x,\sigma x\in𝔹`$, then $`𝐠(\sigma x)=𝐠(x)`$. Indeed $`𝔹\cap\sigma𝔹`$ is open, convex, and contains with $`x`$ also $`\mathrm{Re}\,x`$, since $`x^\circ`$ is real. The holomorphic function $`𝐠(\sigma\,\cdot)-𝐠`$ vanishes at the real points of this set, because $`\sigma`$ is a rotation. Hence $`\zeta\mapsto(𝐠(\sigma\,\cdot)-𝐠)(\mathrm{Re}\,x+\zeta\,\mathrm{Im}\,x)`$ vanishes for real $`\zeta`$ near 0, and so at $`\zeta=i`$.
(ii) Let $`|I-I^\circ|<\varrho^2`$ and choose $`x_n`$ with $`x_n^2=I_n`$, $`\mathrm{Re}\,x_n\ge0`$. As $`x_n^\circ\ge0`$, $`|x_n-x_n^\circ|\le|x_n+x_n^\circ|`$, so $`|x_n-x_n^\circ|^2\le|I_n-I_n^\circ|`$ and $`x\in𝔹`$. Put $`G(I)=𝐠(x)`$. By (i) every other $`x\in𝔹`$ with the same squares gives the same value.
(iii) $`G`$ is continuous: if $`I^j\to I`$, let $`x`$ be as in (ii) and choose $`y^j`$ with $`(y_n^j)^2=I_n^j`$ and $`|y_n^j-x_n|\le|y_n^j+x_n|`$. Then $`|y^j-x|_{s'}^2\le|I^j-I|\to0`$, so $`G(I^j)=𝐠(y^j)\to𝐠(x)`$.
(iv) $`G`$ is holomorphic in each variable $`I_n`$: near a value $`I_n\ne0`$ use a holomorphic branch of the root; an isolated point $`I_n=0`$ is removable by continuity. By Osgood's lemma $`G`$ is holomorphic in finitely many variables. For $`k\in E^{ℂ}_{2s'}`$ with truncations $`k^N`$, the functions $`\zeta\mapsto G(I+\zeta k^N)`$ are holomorphic near 0, uniformly bounded, and converge pointwise to $`G(I+\zeta k)`$. So the limit is holomorphic. Thus $`G`$ is continuous and holomorphic on complex lines, i.e. holomorphic.
(v) Two such functions $`G,\tilde G`$, belonging to two centres $`I^\circ,\tilde I^\circ`$, agree on the intersection $`𝒩`$ of their balls. $`𝒩`$ is convex, and with $`I`$ it contains $`I^+=((\mathrm{Re}\,I_n)_+)\in E_{2s'}^+`$. On $`E_{2s'}^+\cap𝒩`$ both functions are equal to $`𝒢((\sqrt{I_n}))`$. For fixed $`N`$ the function $`G-\tilde G`$ on $`\{t\inℂ^N:I^++\sum_{n\le N}t_n𝐞_n\in𝒩\}`$, a convex open set ($`𝐞_n`$ the unit sequences), vanishes for small $`t\in[0,\infty)^N`$, hence everywhere. For large $`N`$ this set contains the point $`t_n=I_n-I_n^+`$, $`n\le N`$; let $`N\to\infty`$ to get $`G(I)=\tilde G(I)`$.
Finally $`G(I(z))=𝒢((|z_n|))=𝒢(z)`$. ∎

**Lemma 4.2.** (a) For every $`\lambda\inℂ`$ the function $`z\mapsto\Delta(\lambda,\Phi^{-1}(z))`$ on $`h_{3/2}`$ is invariant under all rotations. So $`\Delta(\lambda,q)=\Delta(\lambda;I(q))`$ is a function of the actions.
(b) Every $`I^\circ\in E^+`$ has a ball $`𝔹_E=\{I\in E^{ℂ}:|I-I^\circ|_E<r\}`$ such that $`\Delta(\lambda;I)`$ is holomorphic on $`ℂ\times𝔹_E`$, and with a constant $`C`$
```math
|\Delta(\lambda;I)-2\cos\nu|\le C\,|\lambda|^{-1}e^{|\mathrm{Im}\,\nu|}\qquad(|\lambda|\ge1,\ I\in𝔹_E).\qquad(4.5)
```
(c) $`H^{kdv}\circ\Phi^{-1}=H\circ I`$ on $`h_{3/2}`$ with a function $`H`$ that is holomorphic on an open neighbourhood of $`E^+`$ in $`E^{ℂ}`$ and real at the real points of it.

*Proof.* (a) Let first $`q\in H_0^\infty`$. Let $`𝖬(x)`$ be the fundamental matrix of $`(y,y')'=\begin{pmatrix}0&1\\q-\lambda&0\end{pmatrix}(y,y')`$, $`𝖬(0)=1`$. Variation of constants gives $`\nabla_q\Delta(\lambda)=g_\lambda`$, where $`g_\lambda(x)`$ is the entry $`(1,2)`$ of $`N(x)=𝖬(x)𝖬(1)𝖬(x)^{-1}`$. $`N`$ has period 1 and satisfies $`N'=\Big[\begin{pmatrix}0&1\\q-\lambda&0\end{pmatrix},N\Big]`$, and this gives
```math
-g_\lambda'''+4qg_\lambda'+2q'g_\lambda=4\lambda g_\lambda'\qquad(\text{here }'=\partial_x).
```
The operator $`-\partial^3+4q\partial+2q'=-\partial^3+2(q\partial+\partial q)`$ is skew-symmetric. So $`4\lambda\int g_\lambda'g_\mu=-\int g_\lambda\,4\mu g_\mu'=4\mu\int g_\lambda'g_\mu`$, and $`\int g_\lambda\partial_xg_\mu=0`$ for $`\lambda\ne\mu`$, hence for all $`\lambda,\mu`$ by continuity. By [KMMT, Lemma 4.2(i)] $`F`$ is analytic in $`(\lambda,q)`$ for $`\lambda`$ near $`\Gamma_n`$, if $`\Gamma_n`$ goes around $`U_n`$ outside all the sets $`U_m`$ (these can be kept fixed for potentials near a given one); differentiate (4.3) and $`2\cosh F=\Delta`$: $`\nabla I_n=-\frac1\pi\oint_{\Gamma_n}g_\lambda\,(2\sinh F(\lambda))^{-1}d\lambda`$. Hence $`d_q\Delta(\mu)[\partial_x\nabla I_n]=\int g_\mu\,\partial_x\nabla I_n\,dx=0`$ for all $`\mu\inℂ`$, $`n\ge1`$. By continuity (Φ2) this holds for all $`q\in H_0^0`$. Now let $`z\in h_{3/2}`$, $`\xi`$ with finite support, $`q(r)=\Phi^{-1}(R^\xi_rz)`$. As in the proof of Lemma 3.1, $`q(r)`$ is a $`C^1`$ curve in $`H_0^1`$ with $`q'(r)=\sum\xi_n\partial_x\nabla I_n(q(r))`$. So $`\Delta(\mu,q(r))`$ is constant. Thus $`\Delta(\mu,\Phi^{-1}(z))`$ is invariant under rotations of finitely many coordinates, and by continuity under all rotations.
(b) $`\Phi^{-1}:h_{3/2}\to H_0^1`$ is real analytic. Its restriction to real sequences extends to a bounded holomorphic map from a ball $`\{x\inℂ^{ℕ}:|x-x^\circ|_{3/2}<\varrho\}`$, $`x^\circ=(\sqrt{I_n^\circ})`$, into the complexification of $`H_0^1`$. $`\Delta(\lambda,q)`$ is an entire function of $`(\lambda,q)\inℂ\times L^2`$. So Lemma 4.1 applies for each $`\lambda`$, with $`r=\varrho^2`$ independent of $`\lambda`$; steps (iii), (iv) of its proof, with $`\lambda`$ as an additional variable, show that $`\Delta(\lambda;I)`$ is holomorphic in $`(\lambda,I)`$. The Picard iteration for $`y_1,y_2`$ gives $`\Delta=2\cos\nu+\sum_{k\ge1}\Delta_k`$,
```math
\Delta_k=\nu^{-k}\int_{0\le t_1\le\dots\le t_k\le1}\sin\nu(1-t_k+t_1)\prod_{i=1}^{k-1}\sin\nu(t_{i+1}-t_i)\prod_{i=1}^kq(t_i)\,dt .
```
$`\Delta_1=\nu^{-1}\sin\nu\int_0^1q=0`$, and $`|\Delta_k|\le|\nu|^{-k}e^{|\mathrm{Im}\,\nu|}\|q\|_{L^1}^k/k!`$, because $`|\sin\nu t|\le e^{|\mathrm{Im}\,\nu|t}`$ for $`t\ge0`$ and the arguments add up to $`\nu`$. Since $`\|q\|_{L^1}`$ is bounded on the ball, (4.5) follows.
(c) By [KMMT, Theorem 2.2(iii)] $`H^{kdv}\circ\Phi^{-1}`$ depends on the actions alone, so it is invariant under rotations. It is real analytic on $`h_{3/2}`$, since $`\Phi^{-1}:h_{3/2}\to H_0^1`$ is real analytic and $`H^{kdv}`$ is a continuous polynomial on $`H_0^1`$. Apply Lemma 4.1. In its proof $`𝐠`$ is now real at real points, so $`𝐠(\bar x)=\overline{𝐠(x)}`$, and $`H(\bar I)=\overline{H(I)}`$. ∎

By (Φ1) with $`m=1`$, $`E^+=E_3^+`$ is the set of the actions of all real potentials in $`H^1_0`$. This and Lemma 4.2(c) prove the first statement of Theorem 4.

**4.3. Proposition 4.3 (finitely many open gaps).** *Let $`S\subsetℕ`$ be finite and not empty, $`I_n>0`$ for $`n\in S`$, $`I_n=0`$ for $`n\notin S`$, and let $`h`$ be a real sequence with $`h_n=0`$ for $`n\notin S`$. Let $`q`$ be a real potential with the actions $`I`$, and $`\dot\Delta(\lambda)=\frac d{d\tau}\Delta(\lambda;I+\tau h)|_{\tau=0}`$. There are numbers $`r_n`$, $`n\in S`$, that depend only on $`I`$, with*
```math
d^2H(I)[h,h]=4\sum_{n\in S}r_n\frac{\dot\Delta(c_n)^2}{\Delta(c_n)^2-4},\qquad r_n\le-12\,m_n,\qquad(4.6)
```
```math
m_n=\frac{\int_{G_n}(\lambda-c_n)^2\sigma_n\,d\lambda}{\int_{G_n}\sigma_n\,d\lambda}>0,\qquad\sigma_n(\lambda)=\frac{|\Delta'(\lambda)|}{|\lambda-c_n|\sqrt{\Delta(\lambda)^2-4}} .
```

*Proof. Step 1: dependence on $`\tau`$.* For real $`\tau`$ near 0 let $`q_\tau=\Phi^{-1}\big((\sqrt{I_n+\tau h_n})_n\big)`$, a smooth real potential with actions $`I+\tau h`$. Its open gaps are those with $`n\in S`$. By Lemma 4.2(b) its discriminant $`\Delta(\lambda;I+\tau h)`$ is analytic in $`(\lambda,\tau)`$. By (4.1) the edges $`\lambda_0(\tau)`$, $`\lambda_n^\pm(\tau)`$, $`n\in S`$, are simple zeros of $`\Delta^2-4`$, and the $`c_n(\tau)`$ are simple zeros of $`\Delta'`$; they are continuous in $`\tau`$ (as in 4.4(a) below). So these numbers and the coefficients of $`R`$ and $`Q`$ are real analytic in $`\tau`$. By (4.4) $`p(\lambda,\tau)=\int_{\lambda_0(\tau)}^\lambda\frac Q{2\sqrt R}`$; this also defines $`p`$ for complex $`\tau`$ near 0. The integrals $`\oint_{\Gamma_n}QR^{-1/2}d\lambda`$, the numbers $`p-n\pi`$ at the edges of $`G_n`$, and the constant term of $`p`$ at infinity ($`p'`$ is $`\nu^{-1}`$ times a power series in $`1/\lambda`$) are analytic in $`\tau`$ and vanish for real $`\tau`$, hence also for complex $`\tau`$ near 0. It follows:

(1) $`p`$ is analytic in $`(\lambda,\tau)`$ for $`\lambda`$ in compact subsets of $`D`$ and $`\tau`$ near 0, and also up to each side of the open intervals $`\mathrm{int}\,G_n`$, where $`p=n\pi\pm iv_n(\lambda,\tau)`$.

(2) Near an edge $`e(\tau)`$ of $`G_n`$ (or of $`G_0`$; then put $`n=0`$) $`p=n\pi+(\lambda-e(\tau))^{1/2}a(\lambda,\tau)`$ with $`a`$ analytic near $`(e(0),0)`$ and $`a(e(0),0)\ne0`$.

(3) $`p/\nu`$ is analytic in $`(1/\lambda,\tau)`$ near $`(0,0)`$, the coefficients in (4.4) are analytic in $`\tau`$, and (4.4) may be differentiated term by term with respect to $`\tau`$.

Let a dot be $`\partial_\tau`$ at $`\tau=0`$, with $`\lambda`$ fixed. Then $`\dot p`$ is analytic on $`D`$, odd across $`G_0`$, $`\dot p=\pm i\dot v_n`$ on the two sides of $`\mathrm{int}\,G_n`$, $`\dot p=O(|\lambda-e|^{-1/2})`$ at the edges, and
```math
\dot p=\dot a_1\nu^{-3}+\dot a_2\nu^{-5}+O(\nu^{-7}),\qquad\oint_{\Gamma_n}\dot p\,d\lambda=-i\pi h_n\quad(n\in S),\qquad(4.7)
```
the last formula by (4.3) for $`I+\tau h`$.

*Step 2: the quasi-energy.* On the sides of $`G_n`$, $`n\in S`$, and of $`G_0`$, $`R<0`$ and $`\sqrt R=\pm i|R|^{1/2}`$ with opposite signs on the two sides; $`\sqrt R`$ is real on the rest of the real axis. There is exactly one real polynomial $`P`$ of degree $`g+1`$ with leading coefficient 6 and
```math
\int_{G_n}P\,|R|^{-1/2}d\lambda=0\quad(n\in S),\qquad P/\sqrt R=6\nu+O(\nu^{-3})\quad(\lambda\to\infty).\qquad(4.8)
```
Indeed the second condition fixes the coefficient of $`\lambda^g`$. The first one is a system of $`g`$ linear equations for the remaining $`g`$ coefficients. It is uniquely solvable: a real polynomial of degree at most $`g-1`$ with $`\int_{G_n}P|R|^{-1/2}=0`$ for all $`n\in S`$ has a zero in each of the $`g`$ intervals $`G_n`$, so it is 0. The coefficients of $`P`$ are real analytic in $`\tau`$, because $`\int_{G_n}\lambda^k|R|^{-1/2}d\lambda=\pm\frac i2\oint_{\Gamma_n}\lambda^kR^{-1/2}d\lambda`$.
Let $`W(\lambda)=\int_{\lambda_0}^\lambda P/\sqrt R`$. By (4.8) this is single-valued on $`D`$, real on the bands, and equal to $`\alpha_n\pm iw_n`$ on the two sides of $`G_n`$ with a real constant $`\alpha_n`$ and a real function $`w_n`$, $`w_n=0`$ at both edges. $`W`$ is odd across $`G_0`$. So $`W/\nu`$ is single-valued near $`\infty`$, $`W`$ has only odd powers of $`\nu`$ in its expansion, and by (4.8)
```math
W=4\nu^3+O(\nu^{-1}).\qquad(4.9)
```
Its dependence on $`\tau`$ is as in (1)–(3): near an edge $`W=\alpha_n(\tau)+(\lambda-e(\tau))^{1/2}A(\lambda,\tau)`$ ($`\alpha_0=0`$) with $`A`$ analytic, and $`\dot W=O(\nu^{-1})`$ at infinity.

*Step 3: the first derivative.* The function $`W\dot p`$ takes the same values on both sides of $`G_0`$ and is bounded near $`\lambda_0`$ by (2). So it is analytic on $`ℂ\setminus\bigcup_{n\in S}G_n`$. By (4.7), (4.9) it is $`4\dot a_1+4\dot a_2\lambda^{-1}+O(\lambda^{-2})`$ at infinity. In the same way $`(W-\alpha_n)\dot p`$ is analytic near $`G_n`$. Therefore
```math
8\pi i\,\dot a_2=\oint_{|\lambda|=\varrho}W\dot p\,d\lambda=\sum_{n\in S}\oint_{\Gamma_n}W\dot p\,d\lambda=\sum_{n\in S}\alpha_n\oint_{\Gamma_n}\dot p\,d\lambda=-i\pi\sum_{n\in S}\alpha_nh_n .
```
Since $`H(I+\tau h)=H^{kdv}(q_\tau)=-16a_2(\tau)`$, we get $`\frac d{d\tau}H(I+\tau h)=2\sum_{n\in S}\alpha_n(\tau)h_n`$ at $`\tau=0`$, and by the same argument at every real $`\tau`$ near 0. Hence
```math
d^2H(I)[h,h]=2\sum_{n\in S}\dot\alpha_nh_n.\qquad(4.10)
```

*Step 4: the second derivative.* Let $`V=W'/p'=2P/Q`$, a real rational function. Its poles are among the points $`c_n\in\mathrm{int}\,G_n`$, $`n\in S`$, and
```math
V(\lambda)=12\lambda+b+\sum_{n\in S}\frac{r_n}{\lambda-c_n},\qquad b,r_n\inℝ.\qquad(4.11)
```
Put $`Y=\dot W-V\dot p`$. At infinity $`Y=O(\nu^{-1})`$, so $`Y\dot p=O(\lambda^{-2})`$. At an edge $`e`$ of $`G_n`$, (2) and its analogue for $`W`$ give
```math
\dot p=-\tfrac12\dot e\,(\lambda-e)^{-1/2}a+O(|\lambda-e|^{1/2}),\quad\dot W=\dot\alpha_n-\tfrac12\dot e\,(\lambda-e)^{-1/2}A+O(|\lambda-e|^{1/2}),\quad V=\frac Aa+O(|\lambda-e|),
```
so $`Y-\dot\alpha_n=O(|\lambda-e|^{1/2})`$; in the same way $`Y=O(|\lambda-\lambda_0|^{1/2})`$ at $`\lambda_0`$. Therefore $`Y\dot p`$ is bounded near $`\lambda_0`$, and it takes equal values on both sides of $`G_0`$ ($`\dot W`$ and $`\dot p`$ are odd across $`G_0`$); so it is analytic across $`G_0`$. On the two sides of $`G_n`$, $`Y-\dot\alpha_n=\pm i(\dot w_n-V\dot v_n)`$ and $`\dot p=\pm i\dot v_n`$. So $`(Y-\dot\alpha_n)\dot p`$ takes equal values on both sides, it is bounded near the edges, and near $`G_n`$ it is analytic except for a possible simple pole at $`c_n`$ with the residue $`-r_n\dot p(c_n)^2=r_n\dot v_n(c_n)^2`$. Hence
```math
0=\lim_{\varrho\to\infty}\oint_{|\lambda|=\varrho}Y\dot p\,d\lambda=\sum_{n\in S}\oint_{\Gamma_n}Y\dot p\,d\lambda=\sum_{n\in S}\Big(\dot\alpha_n\,(-i\pi h_n)+2\pi i\,r_n\dot v_n(c_n)^2\Big).
```
With (4.10): $`d^2H(I)[h,h]=4\sum_{n\in S}r_n\dot v_n(c_n)^2`$. From $`2\cosh v_n=(-1)^n\Delta`$ we get $`\dot v_n^2=\dot\Delta^2/(\Delta^2-4)`$. This is the first part of (4.6).

*Step 5: the sign of $`r_n`$.* For $`n\in S`$, $`\int_{G_n}Q|R|^{-1/2}d\lambda=0`$, since $`p`$ has the same value $`n\pi`$ at both edges. Let $`\mu\inℝ`$. By this and (4.8) $`\int_{G_n}(2P-\mu Q)|R|^{-1/2}d\lambda=0`$ for every $`n\in S`$, so the real polynomial $`2P-\mu Q`$ of degree $`g+1`$ has a zero in the interior of each of the $`g`$ intervals $`G_n`$. Then its last zero is real too. So $`V(\lambda)=\mu`$ has no solution with $`\mathrm{Im}\,\lambda>0`$, for any real $`\mu`$. As $`V\sim12\lambda`$ at infinity, $`\mathrm{Im}\,V>0`$ in the upper half plane. Taking $`\lambda=c_n+i\eta`$, $`\eta\downarrow0`$, in (4.11) we see that $`r_n\le0`$.
Now $`v_n>0`$ in $`\mathrm{int}\,G_n`$, $`v_n=0`$ at the edges, and $`c_n`$ is the only zero of $`\Delta'`$ in $`G_n`$. So $`v_n'=-(\lambda-c_n)\sigma_n`$ with the positive function $`\sigma_n`$ of the proposition. $`\int_{G_n}v_n'=0`$ gives $`\int_{G_n}(\lambda-c_n)\sigma_n=0`$. $`w_n'=Vv_n'`$ and $`w_n=0`$ at both edges give $`\int_{G_n}V(\lambda)(\lambda-c_n)\sigma_nd\lambda=0`$. Insert (4.11) and use
```math
\frac1{\lambda-c_m}=\frac1{c_n-c_m}-\frac{\lambda-c_n}{(c_n-c_m)(\lambda-c_m)}\qquad(m\ne n):
```
```math
r_n\int_{G_n}\sigma_nd\lambda=-12\int_{G_n}(\lambda-c_n)^2\sigma_nd\lambda+\sum_{m\in S,m\ne n}r_m\int_{G_n}\frac{(\lambda-c_n)^2\sigma_n}{(c_n-c_m)(\lambda-c_m)}d\lambda .
```
For $`\lambda\in G_n`$ both $`c_n-c_m`$ and $`\lambda-c_m`$ have the same sign, and $`r_m\le0`$. So the last sum is $`\le0`$, and $`r_n\le-12m_n`$. ∎

**4.4. The general case.** Let $`I\in E^+`$, $`h\in E`$ real, $`h_n=0`$ whenever $`I_n=0`$, $`h\ne0`$. Let $`q=\Phi^{-1}((\sqrt{I_n})_n)`$, a real potential with the actions $`I`$, $`\Delta(\lambda)=\Delta(\lambda;I)`$, $`\dot\Delta(\lambda)=\frac d{d\tau}\Delta(\lambda;I+\tau h)|_{\tau=0}`$, and let $`\lambda_n^\pm`$, $`c_n`$, $`G_n`$, $`S=\{n:I_n>0\}\ne\emptyset`$ belong to $`q`$. For $`N\ge1`$ let $`I^N,h^N`$ be the truncations of $`I,h`$ to $`n\le N`$, $`S_N=S\cap[1,N]`$, $`q^N=\Phi^{-1}((\sqrt{I_n^N})_n)`$. An upper index $`N`$ marks the quantities of $`q^N`$ and $`h^N`$. $`I^N\to I`$, $`h^N\to h`$ in $`E`$ and $`q^N\to q`$ in $`H^1_0`$. $`N`$ is so large that $`S_N\ne\emptyset`$.

*(a) Convergence.* Let $`𝔹_E`$ be the ball of Lemma 4.2(b) for $`I^\circ=I`$. For a small $`\kappa>0`$ and large $`N`$ the points $`I^N+\tau h^N`$, $`|\tau|\le\kappa`$, and $`I+\tau h`$ form a subset of a compact set in $`𝔹_E`$. So $`\Delta(\lambda;I^N+\tau h^N)\to\Delta(\lambda;I+\tau h)`$ uniformly for $`|\tau|\le\kappa`$ and $`\lambda`$ in compact sets. By Cauchy's formulas $`\Delta^N\to\Delta`$, $`(\Delta^N)'\to\Delta'`$, $`\dot\Delta^N\to\dot\Delta`$ uniformly on compact subsets of $`ℂ`$. By the min–max principle $`|\lambda_n^{\pm,N}-\lambda_n^\pm|\le\|q^N-q\|_\infty\to0`$. Every limit point of $`(c_n^N)_N`$ is a zero of $`\Delta'`$ in $`G_n`$, so $`c_n^N\to c_n`$.

*(b) Passage to the limit.* Let $`n\in S`$. Put $`\chi=\Delta'/(\lambda-c_n)`$, $`\psi=(\Delta^2-4)/((\lambda-\lambda_n^-)(\lambda_n^+-\lambda))`$. By (4.1) both are analytic near $`G_n`$, $`\chi\ne0`$ and $`\psi>0`$ on $`G_n`$. By (a) and the maximum principle $`\chi^N\to\chi`$, $`\psi^N\to\psi`$ uniformly near $`G_n`$. With $`\lambda=\frac12(\lambda_n^-+\lambda_n^+)+\frac12(\lambda_n^+-\lambda_n^-)\cos\phi`$, $`0\le\phi\le\pi`$, one has $`\sigma_n|d\lambda|=|\chi|\psi^{-1/2}d\phi`$. So $`m_n^N\to m_n>0`$. $`d^2H`$ is continuous near $`I`$ by Lemma 4.2(c). Apply (4.6) to $`I^N,h^N`$, keep only the terms with $`n\le n_0`$ (all terms have the same sign), let $`N\to\infty`$ and then $`n_0\to\infty`$:
```math
-d^2H(I)[h,h]\ \ge\ 48\sum_{n\in S}m_n\,\frac{\dot\Delta(c_n)^2}{\Delta(c_n)^2-4}\ \ge0 .\qquad(4.12)
```

*(c) The equality case.* Suppose that $`d^2H(I)[h,h]\ge0`$. By (4.12) $`\dot\Delta(c_n)=0`$ for all $`n\in S`$. The same is true for $`n\notin S`$: fix $`N`$ and let $`\tau`$ be real and small (depending on $`N`$). Then $`I^N+\tau h^N\in E^+`$ has the support $`S_N`$, so its $`n`$-th gap is closed. Its double eigenvalue $`c_n^N(\tau)`$ is a simple zero of the $`\lambda`$-derivative of the discriminant, so it is analytic in $`\tau`$, and $`\Delta(c_n^N(\tau);I^N+\tau h^N)=2(-1)^n`$. Differentiate at $`\tau=0`$: $`\dot\Delta^N(c_n^N)=0`$. Let $`N\to\infty`$.
So the entire function $`\dot\Delta`$ vanishes at all zeros of $`\Delta'`$, and these are simple. Hence $`\Psi=\dot\Delta/\Delta'`$ is entire. By (4.5) and Cauchy's formula in $`\tau`$, $`|\dot\Delta(\lambda)|\le C|\lambda|^{-1}e^{|\mathrm{Im}\,\nu|}`$ for $`|\lambda|\ge1`$. Apply Cauchy's formula to $`\Delta-2\cos\nu`$ on the circle $`|\lambda'-\lambda|=|\lambda|^{1/2}`$, $`|\lambda|\ge4`$: there $`|\lambda'|\ge|\lambda|/2`$, and $`\big||\mathrm{Im}\sqrt{\lambda'}|-|\mathrm{Im}\sqrt\lambda|\big|\le1`$, because one of the two roots $`\sqrt{\lambda'}`$ satisfies $`|\sqrt{\lambda'}+\sqrt\lambda|\ge|\sqrt\lambda|`$, and then $`|\sqrt{\lambda'}-\sqrt\lambda|\le1`$. So
```math
\Delta'(\lambda)=-\frac{\sin\nu}\nu+O\big(|\nu|^{-3}e^{|\mathrm{Im}\,\nu|}\big).
```
The function $`|\sin\nu|e^{-|\mathrm{Im}\,\nu|}`$ has period $`\pi`$, is positive outside $`\piℤ`$, and tends to $`\frac12`$ as $`|\mathrm{Im}\,\nu|\to\infty`$. So it has a positive lower bound on the circles $`|\nu|=\pi(k+\frac12)`$, $`k\inℕ`$, which stay at a distance $`\ge\frac\pi2`$ from $`\piℤ`$. On these circles, for large $`k`$, $`|\Delta'(\lambda)|\ge c|\nu|^{-1}e^{|\mathrm{Im}\,\nu|}`$, so $`|\Psi(\lambda)|\le C|\nu|^{-1}`$. By the maximum principle $`\Psi=0`$, that is, $`\dot\Delta=0`$.
Let $`n\in S`$, and let $`\Gamma_n`$ be a circle, symmetric to the real axis, that has $`G_n`$ in its interior and all other periodic eigenvalues $`\lambda_0,\lambda_m^\pm`$, $`m\ne n`$, in its exterior. By (a), for large $`N`$ it has the same properties for $`q^N`$. From (4.7) and $`2\cos p=\Delta`$, $`|\dot p|=|\dot\Delta|\,|\Delta^2-4|^{-1/2}`$, and therefore
```math
\pi|h_n|\le\oint_{\Gamma_n}|\dot\Delta^N|\,|(\Delta^N)^2-4|^{-1/2}|d\lambda|\ \longrightarrow\ \oint_{\Gamma_n}|\dot\Delta|\,|\Delta^2-4|^{-1/2}|d\lambda|=0\qquad(N\to\infty).
```
So $`h_n=0`$ for $`n\in S`$, and $`h_n=0`$ for $`n\notin S`$ by assumption: $`h=0`$, a contradiction. Hence $`d^2H(I)[h,h]<0`$. ∎

Other derivations of three steps are in Section 4 of the third audit report [A3] (`AUDIT-INDEPENDENT-PROOF-PART-10B-3.md`): the first part of (4.6) without the function $`Y`$ (4.1 there), the bound $`r_n\le-12m_n`$ in one line (4.2), and the equality case (c) without truncation (4.3).
