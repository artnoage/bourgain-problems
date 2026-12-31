*Part 4 of 7 of the note on the nonlinear Schrödinger equation with Dirichlet boundary conditions (Section 5). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md), contains the theorem, the conventions, the table of contents and the information on the audits.*

## 5. Numbers, modes, and the initial Hamiltonian

### 5.1 Numbers

Let $`q=10^8`$, $`p=4q`$ (this is the exponent in (3.16); it does not occur again), $`M\ge M_0=10^{15}`$, $`\mu=10^{-3}`$, $`g=10^{-4}`$. Given $`A\in(0,1)`$ let $`m_0`$ be the largest integer with $`A\le2^{-0.99m_0-2}`$; so

```math
2^{-0.99m_0-3}\le A\le2^{-0.99m_0-2}. \qquad(5.1)
```

"$`m_0`$ large" means $`m_0\ge m_*(f,M)`$, i.e. $`A\le A_*(f,M)`$; in particular $`m_0\ge M^2`$. For $`n\ge0`$ let $`m_{n+1}=\lceil(1+\mu)m_n\rceil`$, $`\Delta_n=m_{n+1}-m_n`$ (so $`\Delta_n\ge\mu m_n`$), and

```math
\begin{gathered}\chi_n=2^{-(1-\mu/8)m_n},\quad K_n=2^{m_n/(2M)},\quad Y_n=2^{3m_n/q},\\ \delta_n=2^{-n-7},\quad\sigma_n=\tfrac12+2^{-n-1},\quad Q_n=2^{\frac1{20}\max(\mu m_0,\,m_n-m_{n-1})}\ (m_{-1}:=m_0).\end{gathered}
```

Then $`\sigma_n-\sigma_{n+1}=32\delta_n`$, and for all constants $`C_1=C_1(f,M)`$

```math
(C_12^nm_n)^{C_1}\,Y_n^{30}\le\Upsilon_n:=2^{10^{-6}m_n}\qquad(n\ge0),\quad\text{if }m_0\text{ is large}. \qquad(5.2)
```

This is used a bounded number of times. Note that $`\Upsilon_n\le2^{0.001\Delta_n}`$. The quasi-norms will be compared with powers $`2^{-sS}`$, $`s=\frac1{10}`$. *The following functions of $`x\ge m_0`$ will be used:*

```math
\begin{gathered}S_*(x)=\max(0.6m_0+1.1x,\ 1.4x),\\ S_V(x)=1.59998x+0.98m_0,\qquad S_E(x)=2S_*(x)-1.08x.\end{gathered} \qquad(5.3)
```

Let $`n_2=\min\{n:m_n\ge2.1m_0\}`$.

### 5.2 Modes

$`m_0`$ is assumed to be large. Let $`a_j=A|j|^{-M}`$, $`1\le|j|\le N`$. For $`n\ge0`$ we define the sets of *active* modes, $`𝒜_n\subset𝒜_n'\subsetℕ_N`$, and the sets of *dynamic* and *close* modes,

```math
\begin{gathered}𝒜_n=\{j\ge1:a_j\ge2^{-0.99m_n}\},\quad𝒜_n'=\{j\ge1:a_j\ge2\cdot2^{-m_n}\},\\ \Lambda_n=\{|j|\le Y_n\},\quad\Lambda_n^{\rm c}=\{a_j\ge2^{-(1.01+g)m_n}|j|^{-q}\},\end{gathered}
```

$`\Lambda_n^{\rm f}=\Lambda_n\setminus\Lambda_n^{\rm c}`$, $`S_n=\{i\inℕ_N:i>Y_n\}`$; all modes $`j`$ satisfy $`1\le|j|\le N`$. For $`j\in\Lambda_n^{\rm c}`$ we have $`|j|^{M-q}\le2^{1.0101m_n}`$, hence

```math
|j|\le2^{1.1m_n/M}\le Y_n^{1/16},\qquad|j|^q\le2^{2\cdot10^{-7}m_n}\qquad(j\in\Lambda_n^{\rm c}). \qquad(5.4)
```

So $`𝒜_n\subset\Lambda_n^{\rm c}\subset\Lambda_n`$. All these sets are nondecreasing in $`n`$; $`𝒜_0=\emptyset`$ by (5.1). For $`i\inℕ_N`$ let $`\nu(i)=\min\{n:i\in\Lambda_n\}`$. *Units:*

```math
u_n(w)=\max\{2^{-1.01m_n}w^{-q},\,2^{-1.6m_n}\},\qquad𝔲_{n,j}=\begin{cases}2^{-(1.01+2g)m_n}|j|^{-q}&(j\in\Lambda_n^{\rm c})\\u_n(|j|)&(j\in\Lambda_n^{\rm f}),\end{cases}
```

```math
𝔲_n^-=2^{-1.6m_n},\quad𝔲_n^+=2^{-1.01m_n},\quad𝔲_{n,*}=2^{-(1.01+2g)m_n},\quad p_{n,i}=2^{-0.1m_n}i^{-q/2}\ (i\in S_n).
```

The two numbers in the definition of $`u_n`$ are equal at $`w=2^{0.59m_n/q}=Y_n^{0.59/3}`$, and $`0.196<0.59/3<0.197`$. As $`Y_n^{-q/2}=2^{-1.5m_n}`$, we have

```math
p_{n,i}=2^{-1.6m_n}\Bigl(\frac i{Y_n}\Bigr)^{-q/2}\le2^{-1.6m_n}\qquad(i\in S_n). \qquad(5.5)
```

If $`n'<n`$, then

```math
\sum_{i\in S_{n'}\setminus S_n}4\Bigl(\frac{e^2(𝔲_{n,i}+2a_i)}{p_{n',i}}\Bigr)^s\le\frac14 . \qquad(5.6)
```

*Proof.* For $`i>Y_{n'}`$ we have $`a_i/p_{n',i}\le2^{0.1m_{n'}}i^{-M+q/2}\le i^{-M/2}`$, so the part with $`a_i`$ contributes at most $`C\sum_{i\ge2}i^{-Ms/2}`$, which is negligible. Moreover $`2^{-1.01m_n}i^{-q}/p_{n',i}\le2^{-0.9m_n}`$, and $`2^{-1.6m_n}/p_{n',i}\le2^{-1.6m_n+0.1m_{n'}+1.5m_n}=2^{-0.1(m_n-m_{n'})}\le2^{-0.05\mu m_n}`$, since $`m_n-m_{n'}\ge m_n-m_{n-1}\ge\frac\mu2m_n`$. The number of the $`i`$ is at most $`Y_n=2^{3\cdot10^{-8}m_n}`$, and $`2^{-0.005\mu m_n}=2^{-5\cdot10^{-6}m_n}`$. ∎

### 5.3 Boxes, systems, the given point

*Data.* Up to the end of Section 9 angles $`\vartheta=(\vartheta_j)\in𝕋^N`$ are fixed. Let

```math
𝒱=\prod_{j=1}^N(a_j^-,a_j^+),\qquad a_j^-=\tfrac12\Bigl(1-\frac{A^{1/2}}j\Bigr)a_j,\quad a_j^+=\Bigl(1+\frac{A^{1/2}}j\Bigr)a_j,\qquad\text{so}\ \ (a_j^-,a_j^+)\subset(\tfrac14a_j,2a_j),
```

and let $`v`$ be uniformly distributed in $`𝒱`$; $`ℙ,𝔼`$ refer to this distribution. The number $`v_j`$ is the action $`I_j=|q_j|^2`$ of the data. Let $`𝗆(v)=\sum_jv_j`$; for $`m_0`$ large $`𝗆(v)\le CA\le\frac14`$.

*Boxes.* Let $`b_{n,j}=\frac12(a_j^+-a_j^-)2^{-i}`$, where $`i\ge0`$ is the smallest integer such that this number is $`\le2^{-m_n}`$; note that $`\frac14a_j\le\frac12(a_j^+-a_j^-)\le\frac12a_j`$ if $`A`$ is small. Divide $`(a_j^-,a_j^+)`$ into $`2^i`$ intervals of length $`2b_{n,j}`$; the products of these intervals are the *boxes of generation* $`n`$. We have

```math
b_{n,j}\le\min(2^{-m_n},a_j);\qquad b_{n,j}\ge\tfrac122^{-m_n}\ \text{ for }j\in𝒜_n'. \qquad(5.7)
```

The boxes of generation $`n+1`$ refine those of generation $`n`$. For almost every $`v`$ let $`B_n(v)`$ be the box of generation $`n`$ which contains $`v`$. Let $`c(B)`$ be the centre of the box $`B`$.

*The given point.* In the construction there will be a function $`u^{(n)}`$ on $`B_n`$ for every box $`B_n`$ that is considered, whose values are odd points. Its components are written as

```math
\begin{gathered}u_{j}^{(n)}(v)=J_j^{(n)}(v)^{1/2}e^{-\mathrm i\theta_j^{(n)}(v)}\quad(1\le|j|\le N),\\ J_j^{(0)}(v)=\tfrac12v_{|j|},\quad\theta_j^{(0)}(v)=\vartheta_j+\tfrac\pi2,\quad\theta_{-j}^{(0)}=\theta^{(0)}_j+\pi\quad(j\ge1).\end{gathered}
```

(This is (2.1) with $`q_j=v_j^{1/2}e^{-\mathrm i\vartheta_j}`$.) We shall have for all $`j\ge1`$ and $`v\in B_n`$

```math
J^{(n)}_{-j}=J^{(n)}_j,\qquad|2J_j^{(n)}(v)-v_j|\le\tfrac1{20}v_j,\qquad\sum_{j\ge1}2J_j^{(n)}(v)=𝗆(v). \qquad(5.8)
```

*The system* $`𝔖_n=𝔖_n(B_n)`$ consists of $`\Lambda_n=\Lambda_n^{\rm c}\cup\Lambda_n^{\rm f}`$, the units and the numbers $`p_{n,i}`$ of Section 5.2, the set $`B_n`$, the functions $`J_j=J_j^{(n)}`$ for $`j\in\Lambda_n^{\rm c}`$, and $`m^\circ=𝗆`$. By (5.8) $`0.1a_j\le J_j^{(n)}\le1.1a_j`$, so $`J_j^{(n)}\ge8𝔲_{n,j}`$ for $`j\in\Lambda_n^{\rm c}`$ if $`2^{gm_0}\ge80`$. The quasi-norms with respect to $`𝔖_n`$ are denoted by $`[\![\cdot]\!]_{n,\sigma}`$. If $`B\subset B_n`$, then the restriction to $`v\in B`$ does not increase them. In the system $`𝔖_n`$ the given point $`u^{(n)}(v)`$ has the coordinates $`y_j=0,\theta_j=\theta_j^{(n)}(v)`$ $`(j\in\Lambda_n^{\rm c})`$ and, by definition of $`\Lambda_n^{\rm c}`$,

```math
|z_j|^2=J_j^{(n)}/𝔲_{n,j}\le1.1\cdot2^{-gm_n}\quad(j\in\Lambda_n^{\rm f}),\qquad s_i=2J_i^{(n)}\le\tfrac12p_{n,i}\quad(i\in S_n). \qquad(5.9)
```

**Lemma 5.1 (from $`𝔖_n`$ to $`𝔖_{n+1}`$).** *Let $`m_0`$ be large, let $`B_{n+1}\subset B_n`$ be boxes of generation $`n+1,n`$, let (5.8) hold for $`J^{(n)}`$ and $`J^{(n+1)}`$ on $`B_{n+1}`$, and $`|J_j^{(n+1)}-J_j^{(n)}|\le2^{-0.2m_n}𝔲_{n,j}`$ for $`j\in\Lambda_n^{\rm c}`$. Then for every series $`G`$ with respect to $`𝔖_n`$ (restricted to $`B_{n+1}`$) and* $`0\le\sigma\le1`$

```math
[\![G]\!]_{n+1,\sigma}\le2^{0.17\Delta_n}[\![G]\!]_{n,\sigma}.
```

*Proof.* We apply Lemma 4.5. (ii) is (5.6) with $`n+1,n`$; note that $`p_{n+1,i}\le p_{n,i}`$. For (i) see (4.9): for $`j\in\Lambda_n^{\rm c}`$ $`\varrho=2^{-(1.01+2g)\Delta_n}`$ and $`|\alpha|\le2^{-0.2m_n}`$; for $`j\in\Lambda_n^{\rm f}\cap\Lambda_{n+1}^{\rm f}`$ $`\varrho\le1`$; for $`j\in\Lambda_n^{\rm f}\cap\Lambda_{n+1}^{\rm c}`$ $`J_j^{(n+1)}/𝔲_{n,j}\le1.1\cdot2^{-gm_n}`$ and $`𝔲_{n+1,j}/J_j^{(n+1)}\le10\cdot2^{-gm_{n+1}}`$. So (i) holds for $`m_0`$ large. The numbers $`𝔲_{n,j}/𝔲_{n+1,j}`$ are at most $`2^{(1.01+2g)\Delta_n}`$, $`2^{1.6\Delta_n}`$ and $`2^{1.01\Delta_n+2gm_{n+1}}`$ in the three cases (in the third case $`|j|\le Y_{n+1}^{1/16}\le Y_n^{0.19}`$ by (5.4), so that $`u_n(|j|)=2^{-1.01m_n}|j|^{-q}`$), and $`𝔲_n^+/𝔲_{n+1}^+=2^{1.01\Delta_n}`$. As $`2gm_{n+1}\le0.21\Delta_n`$, $`L^s\le2^{0.16\Delta_n}`$. The factor $`C(1+\#𝒩)\le C(1+Y_{n+1})`$ is at most $`\Upsilon_n\le2^{0.001\Delta_n}`$. ∎

*Remark.* The product of the factors $`2^{0.17\Delta_n}`$ over all $`n`$ is not bounded. This loss is compensated in Section 8.3 by the probability of a resonance.

### 5.4 Mixed systems

For $`l\ge1`$ we want to consider terms which contain non-diagonally modes of $`\Lambda_l\setminus\Lambda_{l-1}`$ already at the generations $`n'<l`$. For this purpose we introduce for $`0\le n'\le l`$ systems $`𝔖_{n',l}(B)`$, $`B\subset B_{n'}`$, with the set of dynamic modes $`\Lambda_l`$, and with $`𝔖_{l,l}=𝔖_l`$. First we extend $`u_{n'}`$: for $`i\in S_{n'}`$ let $`u_{n'}[i]=2^{-1.6m_{\nu(i)}}`$, and for $`1\le i\le Y_{n'}`$ let $`u_{n'}[i]=u_{n'}(i)`$. Let $`\psi_l(w)=0`$ for $`w\le Y_l^{1/16}`$, $`\psi_l(w)=1`$ for $`w\ge Y_l^{1/8}`$, and let $`\psi_l`$ be an affine function of $`\log w`$ between these points. The system $`𝔖_{n',l}`$ has

* the close modes $`\Lambda_{n'}^{\rm c}`$ with the functions $`J_j^{(n')}`$ and the units $`𝔲_{n',j}`$; all other modes $`\pm i`$ of $`\Lambda_l`$, $`i\ge1`$, are far, with the units $`u_{n'}[i]^{1-\psi_l(i)}\,u_l(i)^{\psi_l(i)}`$;
* $`𝔲^-=𝔲_l^-=2^{-1.6m_l}`$, $`𝔲^+=𝔲_{n'}^+`$, $`𝔲_*=𝔲_{n',*}`$, $`p_i=p_{l,i}`$ $`(i\in S_l)`$, $`m^\circ=𝗆`$.

By (5.4) $`\psi_l(|j|)=0`$ for $`j\in\Lambda_l^{\rm c}`$. The numbers $`u_{n'}[i]`$ are nonincreasing in $`n'`$, because $`u_{n'}(w)`$ is so, and $`u_n(i)=2^{-1.6m_n}`$ for $`n=\nu(i)\ge1`$ (as $`i>Y_{n-1}\geq Y_n^{0.2}`$). The flat quasi-norms with respect to $`𝔖_{n',l}`$ are denoted by $`[\![\cdot]\!]^\flat_{n',l,\sigma}`$ and $`\langle\cdot\rangle^\flat_{n',l,\sigma}`$.

**Lemma 5.2.** *Let $`m_0`$ be large, $`0\le n'\le l`$, let (5.8) hold for $`J^{(n')}`$ on $`B_{n'}`$, and $`B\subset B_{n'}`$.*

*(a) If $`F`$ is a series with respect to $`𝔖_{n'}(B)`$, whose monomials satisfy (2.5), then $`\langle F\rangle^\flat_{n',l,\sigma}\le(C(q)/\delta)^{C(q)}[\![F]\!]_{n',\sigma+\delta}`$ for $`0\le\sigma<\sigma+\delta\le1`$.*

*(b) In the situation of Lemma 5.1 with $`n=n'<l`$, $`[\![G]\!]^\flat_{n'+1,l,\sigma}\le[\![G]\!]^\flat_{n',l,\sigma}`$ for every series $`G`$ with respect to $`𝔖_{n',l}(B_{n'+1})`$ and $`0\le\sigma\le1`$; the same is true for the quasi-norms $`[\![\cdot]\!]^\sharp`$. Moreover $`[\![G]\!]_{l,\sigma}\le[\![G]\!]_{l,l,\sigma}^\flat`$.*

*Proof.* (a) For $`n'=l`$ see the definitions ($`𝔲^-\le𝔲(A)\le𝔲_h`$ for $`h\in A`$). Let $`n'<l`$. We apply Lemma 4.6(a) to $`𝔖=𝔖_{n'}(B)`$, $`\widetilde{𝔖}=𝔖_{n',l}(B)`$. In (ii) the numbers are $`u_{n'}[i]^{1-\psi_l}u_l(i)^{\psi_l}\le2^{-1.6m_{\nu(i)}}`$ for $`i\in S_{n'}\setminus S_l`$, and $`2^{-1.6m_{\nu(i)}}/p_{n',i}\le2^{-0.1(m_{\nu(i)}-m_{n'})}`$, as $`i\le Y_{\nu(i)}`$. As in the proof of (5.6) the sum over the $`i`$ with $`\nu(i)=\nu`$ is at most $`2^{-4\cdot10^{-6}m_\nu}`$, and the sum over $`\nu>n'`$ is $`\le\frac14`$. *Proof of (4.12):* let $`i\in S_l`$, $`h\in S_{n'}\setminus S_l`$, so $`h\le Y_l<i`$. If $`i\ge2h`$, then $`d_{ih}=i`$, because $`(i/2)^8\ge i`$. If $`i<2h`$, then $`𝔲_l^-i\le2Y_l2^{-1.6(m_l-m_{n'})}𝔲_{n'}^-\le𝔲_{n'}^-`$, as $`m_l-m_{n'}\ge\frac\mu2m_l`$. In the same way $`𝔲_l^-h^8\le𝔲_{n'}^-`$. It remains to prove (4.10). For $`j\in\Lambda_{n'}^{\rm f}`$ we have $`R_j=2^{-\psi_l(w)\phi(w)}`$, $`w=|j|`$, $`\phi(w)=\log_2(u_{n'}(w)/u_l(w))`$. For $`w\le Y_{n'}`$ the function $`\phi`$ is $`\ge0`$, at most $`1.6m_l`$, nondecreasing, and its derivative with respect to $`\log_2w`$ is at most $`q`$; this follows from the definition of $`u_n(w)`$, since the number $`2^{0.59m_n/q}`$, where the two terms in the maximum are equal, increases with $`n`$. The derivative of $`\psi_l`$ with respect to $`\log_2w`$ is $`16q/(3m_l)`$ between $`Y_l^{1/16}`$ and $`Y_l^{1/8}`$. So $`\psi_l\phi`$ is nondecreasing with derivative at most $`1.6\cdot\frac{16}3q+q\le10q`$, and (4.10) with $`C_L=1`$, $`C_R=10q`$ follows for $`j,j'\in\Lambda^{\rm f}_{n'}`$. Let $`j'\in\Lambda_{n'}^{\rm c}`$. If $`w\le Y_l^{1/16}`$, $`R_j=1`$. If $`w>Y_l^{1/16}`$, then by (5.4) $`r\ge w/|j'|\ge2^{(3/(16q)-1.1/M)m_l}`$, so $`r^{10q}\ge2^{1.6m_l}\ge R_j^{-1}`$. If $`j\in\Lambda^{\rm c}_{n'}`$, $`R_j=1`$.

(b) We apply the last statement of Lemma 4.5 and Lemma 4.7(b). The units do not increase from $`n'`$ to $`n'+1`$. For the modes in $`\Lambda_{n'+1}^{\rm c}`$ the function $`\psi_l`$ vanishes, and (i) is verified as in the proof of Lemma 5.1. The last inequality is clear, because $`𝔖_{l,l}=𝔖_l`$ and $`𝔲(A)\ge𝔲^-`$. ∎

*Polar coordinates.* Let $`𝔖_n^{\rm a}(B)`$, $`B\subset B_n`$, be the system with the dynamic modes $`\Lambda_n`$, which are all close, with the functions $`J_j^{(n)}`$, $`j\in\Lambda_n`$, the units

```math
𝔲^{\rm a}_{n,j}=𝔲_{n,j}\ (j\in\Lambda_n^{\rm c}),\qquad𝔲_{n,j}^{\rm a}=\tfrac1{100}a_j\ (j\in\Lambda_n^{\rm f}),
```

$`𝔲^-`$ the minimum of these numbers and of $`𝔲_n^-`$, and $`𝔲_n^+,𝔲_{n,*},p_{n,i},𝗆`$ as in $`𝔖_n`$. For $`j\in S_n`$ we put $`𝔲^{\rm a}_{n,j}=\frac1{100}a_j`$, too. Then $`𝔲_{n,j}^{\rm a}\le\frac1{100}a_j`$ for all $`j`$, and these numbers are nonincreasing in $`n`$. The quasi-norms are denoted by $`[\![\cdot]\!]^{\rm a}_{n,\sigma}`$, $`|\cdot|^{\rm a}_{n,\sigma}`$.

**Lemma 5.3.** *Let $`m_0`$ be large, let (5.8) hold on $`B_n`$, and $`B\subset B_n`$. If $`F`$ is a series with respect to $`𝔖_n(B)`$, whose monomials satisfy (2.5), then $`[\![F]\!]^{\rm a}_{n,\sigma}\le(C(M)/\delta)^{C(M)}2^{2sgm_n}[\![F]\!]_{n,\sigma+\delta}`$ for $`0\le\sigma<\sigma+\delta\le1`$.*

*Proof.* We apply Lemma 4.6(b) with $`R_j=𝔲^{\rm a}_{n,j}/𝔲_{n,j}`$, $`C_L=2^{2gm_n}`$, $`C_R=M`$. For $`j\in\Lambda_n^{\rm f}`$ we have $`R_j\le\frac1{100}2^{-gm_n}`$ and $`0.1a_j\le J_j^{(n)}\le1.1a_j`$. As a function of $`w=|j|`$ the number $`R_j=Aw^{-M}/(100u_n(w))`$ is nonincreasing, and its logarithm has a derivative $`\ge-M`$ with respect to $`\log w`$. This proves (4.10) for $`j,j'\in\Lambda_n^{\rm f}`$. Let $`j\in\Lambda_n^{\rm f}`$, $`j'\in\Lambda_n^{\rm c}`$, $`w'=|j'|\ge w/r`$. Then $`A\ge2^{-(1.01+g)m_n}w'^{M-q}`$, $`u_n(w)\le2^{-1.01m_n}`$, and by (5.4) $`R_j\ge\frac1{100}2^{-gm_n}(w'/w)^Mw'^{-q}\ge2^{-2gm_n}r^{-M}`$. For $`j\in\Lambda_n^{\rm c}`$ $`R_j=1`$. ∎

### 5.5 The initial Hamiltonian

Let $`H_0`$ be the restriction of the function $`K\circ\Xi`$ in (3.16) to the points $`u`$ with $`u_0=0`$ and $`u_n=0`$ for $`|n|>N`$. So $`H_0=\sum_{1\le|n|\le N}n^2|u_n|^2+e_0(m)+P'`$, where $`e_0(m)`$ consists of the terms of degree $`0`$; they are not changed by $`\Xi`$, because brackets of terms of degree $`\ge4`$ have degree $`\ge6`$. So by Lemma 2.1 $`e_0(m)=bm^2+O(m^3)`$ for $`|m|<1`$. By (2.4) we may replace $`H_0`$ by another $`𝖲`$-invariant function which has the same values at the odd points. For $`\lambda`$ with the index $`k=k(\lambda)`$ let $`\kappa(\lambda)`$ be its folded index, $`\kappa_j=k_j+k_{-j}`$ $`(j\ge1)`$. Note that by (2.5) and $`n^2=(-n)^2`$

```math
\sum_{j\ge1}\kappa_j(\lambda)=0,\qquad D(\lambda)=\sum_{j\ge1}j^2\kappa_j(\lambda). \qquad(5.10)
```

*First replacement.* If $`\kappa(\lambda)=0`$, then at an odd point $`X^\lambda=\pm\prod_{j\ge1}(\frac12I_j)^{t_j}`$, where $`t_j`$ is the number of the letters $`(j,+),(-j,+)`$ in $`\lambda`$. We replace $`X^\lambda`$ by this function of the actions $`I_j=|u_j|^2+|u_{-j}|^2`$.

*Second replacement.* If $`\kappa(\lambda)\ne0`$, let $`l=l(\lambda)`$ be the smallest number $`\ge0`$ with $`\mathrm{supp}\,k(\lambda)\subset\Lambda_l`$. For $`i\in S_l`$ the letters of the modes $`\pm i`$ occur in $`X^\lambda`$ only in powers of $`|u_i|^2`$ and $`|u_{-i}|^2`$; both are replaced by $`\frac12s_i=\frac12I_i`$.

The new functions are $`𝖲`$-invariant and commute with $`\sum|u_n|^2`$ and $`\sum n|u_n|^2`$, and the indices $`k`$ of the second kind have not been changed. The new function is again denoted by $`H_0`$, and we write

```math
H_0=h_0+𝖯_0+\sum_{l\ge1}V^{(l)},
```

$`h_0(I,m)=\sum_{j\ge1}j^2I_j+e_0(m)+`$ the terms with $`\kappa(\lambda)=0`$; $`𝖯_0`$ and $`V^{(l)}`$ consist of the terms with $`\kappa(\lambda)\ne0`$ and $`l(\lambda)=0`$, $`l(\lambda)=l\geq1`$, respectively. So for the terms of $`V^{(l)}`$ the number $`w_1(k(\lambda))`$ is in $`(Y_{l-1},Y_l]`$. As all modes are $`\le N`$, only finitely many $`V^{(l)}`$ are different from $`0`$. All terms of $`𝖯_0`$ and $`V^{(l)}`$ have a degree $`\ge6`$, because the terms of degree $`4`$ of $`P'`$ are $`-\frac12\beta(m)\sum_n|u_n|^4`$, which become $`-\frac14\beta(m)\sum_{j\ge1}I_j^2`$ in $`h_0`$. *We emphasize that there are terms with $`k(\lambda)\neq0`$, $`\kappa(\lambda)=0`$; they contain pairs of letters $`u_j\bar u_{-j}`$ or* $`\bar u_ju_{-j}`$. Such a pair is called a *mirrored pair* of mode $`j\ge1`$; at odd points it is equal to $`-\frac12I_j`$. A pair $`|u_j|^2`$ or $`|u_{-j}|^2`$ is called a *true pair* of mode $`j\ge1`$.

*Derivatives.* $`P'=\sum_r\sum_{(𝔫_1,\dots,𝔫_r)}\widetilde P'(\lambda)X_{𝔫_1}\cdots X_{𝔫_r}`$, the sum over ordered $`r`$-tuples. A derivative with respect to $`I_i`$ (for the terms in $`h_0`$) or $`s_i`$ (for the other ones) removes a (true or mirrored) pair of mode $`i`$ from $`\lambda`$. If $`\lambda=\lambda'+\mathrm{pair}`$, the number of orderings of $`\lambda`$ is at most $`r^2`$ times that of $`\lambda'`$. Hence the derivative is dominated termwise by

```math
\sum_rr^3\sum_{(𝔫_1,\dots,𝔫_{r-2})}\ \sum_{\rm pairs}|\widetilde P'(\lambda'+\mathrm{pair})|\,|X_{𝔫_1}\cdots X_{𝔫_{r-2}}|,\qquad\lambda'=\{𝔫_1,\dots,𝔫_{r-2}\}, \qquad(5.11)
```

the inner sum over the at most four pairs of mode $`i`$; similarly for two and three derivatives (with $`r^6`$, $`r^9`$). (Here and below $`|X_{\pm i}|`$ stands for $`(\frac12|I_i|)^{1/2}`$, if the pairs of this mode have been replaced.)

**Lemma 5.4.** *Let $`\lambda`$ satisfy (2.5), $`r=|\lambda|\ge4`$. (A maximum over the empty set is $`1`$.)*

*(a) If $`\lambda=\lambda'+\mathrm{pair}`$ with a pair of mode $`i`$, then $`i/V_2(\lambda)\le r\max_{𝔠\in\lambda'}\langle𝔠\rangle`$; if the pair is mirrored, then $`2i\le r\max_{𝔠\in\lambda'}\langle𝔠\rangle`$.*

*(b) If $`\lambda=\lambda'+\mathrm{pair}+\mathrm{pair}'`$ with pairs of the modes $`i\neq j`$, then $`d_{ij}/V_2(\lambda)\le r^8\max_{𝔠\in\lambda'}\langle𝔠\rangle^8`$.*

*(c) Let $`\kappa`$ be a quadruple (3.17) and $`\lambda'`$ a multiset of $`r-2`$ letters. For $`j\in\,\mathrm{supp}\,\kappa`$ let $`c_j`$ be one of the following functions: $`c_j=\widetilde P'(\lambda'+\{(j,\pm)\})+\widetilde P'(\lambda'+\{(-j,\pm)\})`$ for all $`j\in\,\mathrm{supp}\,\kappa`$; or $`c_j=\widetilde P'(\lambda'+\text{mirrored pair of mode }j)`$; or $`|c_j|\le C_0^r`$ for all $`j`$, if $`\lambda'`$ contains a letter of one of the modes $`\pm j'`$, $`j'\in\,\mathrm{supp}\,\kappa`$. In all cases $`|\sum_j\kappa_jc_j|\le40C_0^r\,r^8\max_{𝔠\in\lambda'}\langle𝔠\rangle^8\,\kappa\cdot z`$.*

*Proof.* Let $`v=\max_{\lambda'}\langle𝔠\rangle`$. (a) If the pair is mirrored, the letters of $`\lambda'`$ have the momentum $`\pm2i`$ by (2.5), so $`2i\le(r-2)v`$. Let it be a true pair, and $`i>v`$ (otherwise there is nothing to prove). Then $`i`$ or $`-i`$ is the simple pair $`i_1(\lambda)`$, and $`i/V_2(\lambda)\le i/V_1(\lambda)\le v_1(\lambda)=v`$.

(b) Let $`i>j`$ (without restriction). If both pairs are mirrored, the momentum of $`\lambda'`$ is $`\pm2i\pm2j`$, so $`2|i-j|\le rv`$, and $`d_{ij}\le|i-j|^8`$. If only the pair of mode $`i`$ is mirrored, $`d_{ij}\le i\le rv`$. If only the pair of mode $`j`$ is mirrored, $`2j\le rv`$; if moreover $`i>rv`$, then $`\pm i`$ is the largest simple pair, $`v_1(\lambda)\le\max(j,v)\le rv`$, and $`d_{ij}/V_2(\lambda)\le i/V_1(\lambda)\le rv`$. Let both pairs be true, and $`i>v`$. Then $`\pm i=i_1(\lambda)`$. If $`j\le v`$, then $`v_1(\lambda)\le v`$. If $`j>v`$, then $`\pm j=i_2(\lambda)`$ and $`v_2(\lambda)\le v`$. In both cases $`i/V_2(\lambda)\le v`$.

(c) In the first case $`\lambda'`$ has zero charge and momentum, if one of the two terms is $`\ne0`$, i.e. it is diagonal in the sense of Section 3.4, and this is Lemma 3.11(b). In the other cases $`a(\kappa)\le rv`$ (use (a) for mirrored pairs), and the sum is at most $`4C_0^r\le8C_0^ra^4\kappa\cdot z`$ by Lemma 3.11(a). ∎

*Amplitudes.* In the systems $`𝔖_n(B_n)`$ and $`𝔖_{n',l}(B)`$, if (5.8) holds, let $`\alpha(𝔫)=100\,𝔲_j^{1/2}`$ if $`𝔫=(j,\pm)`$ belongs to a far mode, $`\alpha(𝔫)=C_\alpha a_j^{1/2}`$ if $`j`$ is close, $`\alpha(𝔫)=p_{|j|}^{1/2}`$ if $`|j|`$ is a spectator. With a suitable absolute constant $`C_\alpha`$ the series of $`X_{𝔫}`$ in the letters has the property that the sum of the $`s`$-th powers of its coefficients times $`e^{s|𝔪|}`$ is at most $`\alpha(𝔫)^s`$ (dynamic modes), and $`|s_i|\le\alpha(𝔫)^2`$ (spectators). If a pair of a dynamic mode $`i`$ has been replaced by $`\frac12I_i`$ (this occurs for $`𝖯_0`$ in $`𝔖_n`$, $`n\ge1`$), the same sum for $`\frac12I_i`$ is at most $`\alpha(𝔫)^{2s}`$, $`𝔫=(i,\pm)`$. For $`m_0`$ large

```math
\alpha(𝔫)\le A^{1/4}\langle𝔫\rangle^{-q/6},\qquad\sum_{𝔫}\bigl(C_0\langle𝔫\rangle^{10}\alpha(𝔫)\bigr)^s\le A^{1/50} . \qquad(5.12)
```

Indeed, for close modes this is clear. For $`i\in S_n`$ $`p_{n,i}\le2^{-0.1m_n}Y_n^{-q/6}i^{-q/3}=2^{-0.6m_n}i^{-q/3}`$. For far modes in $`𝔖_n`$ we have $`2^{-1.01m_n}|j|^{-q}`$ or $`2^{-1.6m_n}\le2^{-0.6m_n}|j|^{-q/3}`$ $`(|j|\le Y_n)`$, and in $`𝔖_{n',l}`$ the units are at most $`𝔲_{n',j}`$ or $`2^{-1.6m_{\nu(j)}}\le2^{-0.6m_{\nu(j)}}|j|^{-q/3}`$. In the same way we see that *the polydiscs $`𝒫_{Q_n}(v)`$ of Lemma 4.4 for $`𝔖_n`$, $`v\in B_n`$, are contained in*

```math
𝒬=\{(I,m)\inℂ^{N}\timesℂ:\ |I_i|\le A^{1/2}i^{-q/3}\ (1\le i\le N),\ |m|<\tfrac12\}. \qquad(5.13)
```

**Lemma 5.5.** *Let $`m_0`$ be large. On $`𝒬`$ we have for all $`h,i,j\inℕ_N`$ and* $`\kappa\in𝒦_N`$

```math
\begin{aligned}|\partial_{I_i}\partial_{I_j}h_0+\tfrac12\beta(m)\delta_{ij}|&\le A^{1/3}/d_{ij},&|\partial_{I_j}h_0-j^2|&\le A^{1/3}/j,&|\partial_m\partial_{I_j}h_0|&\le A^{1/3}/j,\\|\partial_{I_h}\partial_{I_i}\partial_{I_j}h_0|&\le C(f)h^{16}/d_{ij},&|\partial_m^2h_0-2b|&\le C(f)|m|+A^{1/3},&&\\|\partial_\kappa\partial_{I_j}h_0|&\le C(f)j^8,&|\partial_\kappa\partial_{I_i}\partial_{I_j}h_0|&\le C(f)i^8j^8,&&\end{aligned}
```

*where $`\partial_\kappa=(\kappa\cdot z)^{-1}\sum_j\kappa_j\partial_{I_j}`$.*

*Proof.* The terms $`-\frac14\beta(m)\sum I_j^2`$ contribute to $`\partial_{I_i}\partial_{I_j}h_0`$ exactly $`-\frac12\beta\delta_{ij}`$, to the other quantities in the first line at most $`CA^{1/2}j^{-q/3}`$, and to $`\partial_\kappa\partial_{I_j}h_0`$ at most $`C|\beta|a^4\le C|\beta|j^4`$ if $`j\in\,\mathrm{supp}\,\kappa`$, and $`0`$ otherwise. The other terms have degree $`\ge6`$ in $`u`$. By (5.11), (3.16), Lemma 5.4 and $`|X_{𝔠}|\le A^{1/4}\langle𝔠\rangle^{-q/6}`$ their contribution to the second derivative is at most $`d_{ij}^{-1}\sum_{r\ge6}r^{15}C_0^r(\sum_{𝔠}4\langle𝔠\rangle^8A^{1/4}\langle𝔠\rangle^{-q/6})^{r-4}\le C(f)A^{1/2}/d_{ij}`$, also for $`i=j`$ (where $`d_{ij}=1`$). The first derivative and its $`m`$-derivative (Cauchy's estimate) are treated in the same way. For the third derivatives we use Lemma 5.4(b) with $`\lambda'+`$ the pair of mode $`h`$ in place of $`\lambda'`$; $`r-6\ge0`$ letters remain. For the last line we use Lemma 5.4(c), where $`\lambda'`$ contains the pair of mode $`j`$, respectively the pairs of the modes $`i,j`$. (If $`\lambda'`$ contains no letter of a mode $`\pm j'`$, $`j'\in\,\mathrm{supp}\,\kappa`$, then the numbers of orderings are the same for the four modes of $`\kappa`$, and the two true pairs, or one of the two mirrored pairs, are taken together; otherwise the third case of (c) applies.) The estimate of $`\partial_m^2h_0`$ is clear. ∎

### 5.6 The sizes of the initial terms

**Lemma 5.6.** *Let $`m_0`$ be large.*

*(a) $`[\![𝖯_0]\!]_{0,1}\le2^{-1.95\,s\,m_0}`$.*

*(b) For $`n\ge1`$ let $`𝖯_{0,n}`$ be the sum of the terms of $`𝖯_0`$ with $`D(\lambda)=0`$, $`\mathrm{supp}\,\kappa(\lambda)\cap𝒜_{n-1}=\emptyset`$, and [$`|\kappa(\lambda)|\ge6`$ or $`n-1<n_2`$]. In every system $`𝔖_n(B_n)`$ with (5.8) $`[\![𝖯_{0,n}]\!]_{n,1}\le2^{-s(S_*(m_n)+0.03m_n)}`$.*

*(c) For $`l\ge1`$ $`[\![V^{(l)}]\!]^\flat_{0,l,1}\le2^{-s\,S_V(m_l)}`$.*

*(d) Let $`l>n^\circ\ge0`$, $`m_{n^\circ}\le\frac1{100}m_l`$, and let $`V^{(l)*}`$ be the sum of those terms $`\lambda`$ of $`V^{(l)}`$ for which $`\kappa_j(\lambda)=0`$ for all $`j>Y_{n^\circ}`$; in these terms the true pairs of the modes $`i>Y_{n^\circ}`$ are replaced by $`\frac12s_i`$ and the mirrored ones by $`-\frac12s_i`$. Then $`[\![V^{(l)*}]\!]^\sharp_{0,n^\circ,1}\le A^{1/27}`$, where $`[\![\cdot]\!]_{0,n^\circ}^\sharp`$ is the quasi-norm of Section 4.6 for $`𝔖=𝔖_{0,n^\circ}`$, $`\zeta=2^{-0.1m_l}`$, $`ℋ=(Y_{l-1},Y_l]\capℕ`$.*

*Proof.* We shall estimate the coefficients of the monomials $`𝔪`$ which arise from one monomial $`X^\lambda`$. Since each quasi-norm is at most the sum over all ordered tuples of the $`s`$-th powers, and since $`|\widetilde P'(\lambda)|\le C_0^{|\lambda|}`$, the sum over all letters of $`\lambda`$ which are not used for the estimate is bounded because of (5.12). In (a)–(c) the number of choices for the (at most six) letters which are used is at most $`CY_n^6`$ if they are dynamic; for spectators we use $`\sum_{i\in S_n}(i/Y_n)^{-qs/8}\le CY_n`$ and (5.5). Factors $`C(f,M)r^{C(q)}`$, $`r=|\lambda|`$, and $`Y_n^{20}`$ are allowed, by (5.12) and (5.2). (In part (c) $`n`$ has to be replaced by $`l`$ in these statements.) We write $`\lesssim`$ for inequalities up to such factors. All letters of $`\lambda`$ satisfy $`\alpha(𝔫)\lesssim2^{-0.495m_0}`$.

*Letters.* For every $`j\in\,\mathrm{supp}\,\kappa(\lambda)`$ the monomial $`\lambda`$ contains at least $`|\kappa_j|`$ letters of the modes $`\pm j`$ which belong to $`\mathrm{supp}\,k(\lambda)`$ and have the same sign; we choose $`|\kappa_j|`$ of them for every $`j`$ and call them *$`\kappa`$-letters*; there are $`|\kappa|`$ of them. If $`k(\lambda)\ne0`$, at least four letters of $`\lambda`$ have modes in $`\mathrm{supp}\,k(\lambda)`$ (by (2.5) $`|k|\ge4`$).

*(a).* Let $`x=m_0`$, $`k=k(\lambda)`$. *$`e=\emptyset`$.* Let $`h`$ be a mode of minimal unit in $`\mathrm{supp}\,𝔪`$. We have to bound the coefficient of $`𝔪`$ divided by $`𝔲_h`$.

(1) *$`h\notin\,\mathrm{supp}\,k`$.* The letters of mode $`h`$ come from a power of $`|u_h|^2`$, and $`𝔪`$ contains a letter of mode $`h`$; so the coefficient contains a factor $`\lesssim𝔲_h`$, and the four letters with modes in $`\mathrm{supp}\,k`$ give $`\lesssim2^{-1.98x}`$.

(2) *$`h\in\,\mathrm{supp}\,k`$ is close.* By (5.4) $`𝔲_h^{-1}\le2^{1.0102002x}`$. The at least six letters of $`\lambda`$ give $`\lesssim2^{-2.97x+1.0102002x}`$.

(3) *$`h\in\,\mathrm{supp}\,k`$ is far.* If $`\lambda`$ contains two letters of mode $`h`$, they give $`\lesssim𝔲_h`$, and at least four other ones give $`2^{-1.98x}`$. If it contains only one, then $`k_h=\pm1`$, and by conservation of momentum there is $`j'\in\,\mathrm{supp}\,k`$, $`j'\neq h`$, with $`|j'|\ge|h|/r`$. If $`j'`$ is far, then $`𝔲_{j'}\le r^q𝔲_h`$ by the definition of $`u_n`$, so $`\alpha`$ of the letters of $`h`$ and $`j'`$ give together $`\lesssim𝔲_h`$, and at least four other letters give $`2^{-1.98x}`$. If $`j'`$ is close, then $`|h|^q\le r^q2^{2\cdot10^{-7}x}`$ by (5.4), $`𝔲_h^{-1}\le2^{1.01x}|h|^q\lesssim2^{1.0102x}`$, and we have the same bound as in (2).

*$`e\ne\emptyset`$.* If $`e=\{1\}`$, then by (5.11), Lemma 5.4 the derivative $`\partial_{\iota_1}X^\lambda`$, multiplied by $`\langle\iota_1\rangle`$, is bounded by the remaining letters with an additional factor $`40r^{11}\max_{\lambda'}\langle𝔠\rangle^8`$, uniformly in $`\iota_1`$, also if $`\iota_1`$ is a quadruple. As $`\iota_1`$ consists of spectators, the at least four letters with modes in $`\mathrm{supp}\,k`$ are among the remaining ones, which gives $`\lesssim2^{-1.98x}`$. The case $`e=\{1,2\}`$ is the same with the additional factor $`𝔲_n^-`$ (if $`\iota_1`$ is a quadruple and $`\iota_2=j`$, then $`\lambda'`$ contains the pair of mode $`j`$, whence the factor $`j^8=1/d_{\iota}`$). This proves (a).

*(b).* Let $`x=m_n`$, $`x^-=m_{n-1}`$; so $`x^-\ge(x-1)/1.001`$. For $`\kappa`$-letters $`\alpha\lesssim2^{-0.495x^-}`$: for far modes and spectators $`\alpha\lesssim2^{-0.505x}`$, and close modes in $`\mathrm{supp}\,\kappa`$ are not in $`𝒜_{n-1}`$. If $`|\kappa|=2`$, then $`D\ne0`$. So $`|\kappa|\ge4`$.

*$`|\kappa|\ge6`$, $`e=\emptyset`$.* We argue as in (a) with (at least) six $`\kappa`$-letters. In case (1) no letter of mode $`h`$ is a $`\kappa`$-letter, and we get $`\lesssim2^{-2.97x^-}`$; in case (2) $`\lesssim2^{-2.97x^-+1.0102002x}`$; in case (3) at most two $`\kappa`$-letters are used for $`𝔲_h`$, and we get $`\lesssim2^{-1.98x^-}`$, or the bound of case (2). So the exponent is at most $`-1.95x`$, while $`S_*(x)+0.03x\le1.73x`$.

*$`|\kappa|=4`$, $`e=\emptyset`$.* Then $`x^-<2.1m_0`$, $`x\le2.103m_0`$. In case (1) the four $`\kappa`$-letters give $`\lesssim2^{-1.98x^-}`$; in case (2) the four $`\kappa`$-letters and two others give $`\lesssim2^{-1.98x^--0.99m_0+1.0102002x}`$; in case (3) at most two $`\kappa`$-letters are used for $`𝔲_h`$, and there are two other $`\kappa`$-letters and two further letters, which give $`\lesssim2^{-0.99x^--0.99m_0}`$, or we have the bound of case (2). So the exponent is at most $`-(0.99m_0+0.967x)+C`$. For $`m_0\le x\le2m_0`$ $`S_*(x)+0.03x=0.6m_0+1.13x\le0.99m_0+0.967x-0.06m_0`$, and for $`2m_0\le x\le2.103m_0`$ $`S_*(x)+0.03x=1.43x\le0.99m_0+0.967x-0.01m_0`$.

*$`e\neq\emptyset`$.* As in (a), all $`\kappa`$-letters remain, and we get $`\lesssim2^{-1.98x^-}`$, and $`1.98x^-\ge1.97x-2\ge S_*(x)+0.2x`$. This proves (b).

*(c).* Let $`x=m_l`$, $`x^-=m_{l-1}`$, $`k=k(\lambda)`$, $`w=w_1(k)\in(Y_{l-1},Y_l]`$, $`r=|\lambda|\geq6`$. Let $`𝔫_1`$ be a letter of $`\lambda`$ with a mode in $`\mathrm{supp}\,k`$, $`\langle𝔫_1\rangle=w`$, and let $`𝔫_2`$ be a second letter with a mode in $`\mathrm{supp}\,k`$ and $`w_2:=\langle𝔫_2\rangle\ge w/r`$ (conservation of momentum). For $`Y_l^{0.2}\le w'\le Y_l`$ the unit of $`𝔖_{0,l}`$ is $`u_l(w')=2^{-1.6x}`$. So $`\alpha(𝔫_1)\lesssim2^{-0.8x}`$, and $`\alpha(𝔫_2)\lesssim2^{-0.8x}`$ if $`w_2\ge Y_l^{0.2}`$. If $`w_2<Y_l^{0.2}`$, then $`r\ge Y_{l-1}Y_l^{-0.2}\ge Y_l^{1/2}`$, $`r^q\ge2^{1.5x}`$, and $`\alpha(𝔫_2)\le1\lesssim2^{-0.8x}`$. Together: $`\alpha(𝔫_1)\alpha(𝔫_2)\lesssim2^{-1.6x}`$.

If $`e=\{1\}`$, $`𝔫_1`$ and $`𝔫_2`$ remain, and at least two other letters; so $`\langle\iota_1\rangle\|\partial_{\iota_1}X^\lambda\|\lesssim2^{-1.6x-0.99m_0}`$. If $`e=\{1,2\}`$, $`𝔲_l^-d_\iota\|\partial_{\iota_1}\partial_{\iota_2}X^\lambda\|\lesssim2^{-3.2x}\le2^{-1.6x-0.99m_0}`$.

Let $`e=\emptyset`$; we have to show that the coefficients are $`\lesssim2^{-3.2x-0.99m_0}`$, because $`\omega^\flat_\iota(\emptyset)=2^{-1.6x}`$. Let $`w_4=w_4(\lambda)`$. Besides $`𝔫_1,𝔫_2`$ there are at least two letters $`𝔠`$ of $`\lambda`$ with $`\langle𝔠\rangle\ge w_4`$, and at least two further letters. By (3.16) $`|\widetilde P'(\lambda)|\le C_0^r\min\{1,(8rw_4)^{4q}w^{-2q}\}\lesssim\min\{1,w_4^{4q}2^{-6x^-}\}`$. If $`w_4\ge Y_l^{0.2}`$, the two letters have $`\alpha\lesssim2^{-0.8x}`$ (they are far, or spectators, for which we use (5.5)); total $`\lesssim2^{-3.2x-0.99m_0}`$. If $`Y_l^{1/8}\le w_4<Y_l^{0.2}`$, they have $`\alpha\lesssim2^{-0.5x}w_4^{-q/2}`$, and we get $`\lesssim2^{-1.6x-x}w_4^{3q}2^{-6x^-}\le2^{-0.8x-6x^-}`$, since $`w_4^{3q}\le2^{1.8x}`$. If $`w_4<Y_l^{1/8}`$, then $`w_4^{4q}\le2^{1.5x}`$, and we get $`\lesssim2^{-1.6x+1.5x-6x^-}`$. As $`x^-\ge0.998x`$ and $`m_0\le x`$, both are smaller than $`2^{-3.2x-0.99m_0}`$. This proves (c), since $`S_V(x)=1.59998x+0.98m_0`$. (The reserve $`2\cdot10^{-5}x+0.01m_0`$ becomes $`2\cdot10^{-6}x+10^{-3}m_0`$ in the $`s`$-th powers. It covers the one factor $`\Upsilon_l=2^{10^{-6}x}`$ which is used here; it would cover two of them, but not three.)

*(d).* In this part constants $`C`$ and powers of $`r`$, but no powers of $`Y_l`$, are allowed. By the definition of $`V^{(l)}`$ there is a letter $`𝔫`$ of $`\lambda`$ with a mode in $`\mathrm{supp}\,k`$ and $`\langle𝔫\rangle=w\in(Y_{l-1},Y_l]`$. As $`Y_{l-1}>Y_{n^\circ}`$, we have $`\kappa_w(\lambda)=0`$, so $`k_w=-k_{-w}\ne0`$, and $`\lambda`$ contains a mirrored pair of the mode $`i_0=w\inℋ`$. We consider two spectators $`i,j`$ of $`𝔖_{0,n^\circ}`$.

If two pairs of the modes $`i,j`$ are removed from $`\lambda`$ ($`e=\{1,2\}`$), then by Lemma 5.4(b) $`d_{ij}\|\partial_i\partial_jX^\lambda\|\le Cr^{C}C_0^r\max\langle𝔠\rangle^8\prod\alpha(𝔠)`$, the product over the $`r-4\ge2`$ remaining letters. By (5.12) the sum over $`\lambda'`$ of the $`s`$-th powers of the right hand sides is at most $`C(f)A^{2/50}`$, uniformly in $`i,j`$. If $`i,j\notinℋ`$, the letters of the mode $`i_0`$ have not been removed. For a letter $`𝔠`$ with $`\langle𝔠\rangle\ge Y_{l-1}/r`$ we have by (5.12)

```math
\langle𝔠\rangle^8\alpha(𝔠)\le A^{1/4}\langle𝔠\rangle^{8-q/12}\Bigl(\frac r{Y_{l-1}}\Bigr)^{q/12}\le r^{q/12}\,2^{-\frac14m_{l-1}}\,A^{1/4}\langle𝔠\rangle^{8-q/12},
```

and $`2^{-\frac14m_{l-1}}\le\zeta^2`$; so there is an additional factor $`\zeta`$. If $`e=\{1\}`$, then in all cases a letter $`𝔠`$ with $`\langle𝔠\rangle\ge Y_{l-1}/r`$ remains: either $`i_0`$, or, if the only mirrored pair of a mode in $`ℋ`$ has been removed, $`i=i_0`$, then Lemma 5.4(a) gives such a letter. So $`i\|\partial_iX^\lambda\|`$ has the additional factor $`\zeta^2`$. If $`e=\emptyset`$, we have the two letters of the mode $`i_0`$, and a factor $`\zeta^4`$. So $`[\![V^{(l)*}]\!]^\sharp_{0,n^\circ,1}\le C(f)A^{1/25}\le A^{1/27}`$. ∎

---

Next part: [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-5.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-5.md) (Section 6).
