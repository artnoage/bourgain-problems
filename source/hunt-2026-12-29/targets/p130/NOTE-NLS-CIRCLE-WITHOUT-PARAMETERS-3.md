*Part 3 of 5 of the note on the nonlinear Schrödinger equation on the circle (Section 5). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md), contains the theorems, the conventions, the table of contents and the information on the audits.*

## 5. Numbers, modes, and the initial Hamiltonian

### 5.1 Numbers

Let $`q=10^8`$, $`p=4q`$ (this is the exponent in (3.7); it does not occur again), $`M\ge M_0=10^{15}`$, $`\mu=10^{-3}`$, $`g=10^{-4}`$. Given $`A\in(0,1)`$ let $`m_0`$ be the largest integer with $`A\le2^{-0.99m_0-2}`$; so

```math
2^{-0.99m_0-3}\le A\le2^{-0.99m_0-2}. \qquad(5.1)
```

"$`m_0`$ large" means $`m_0\ge m_*(f,M)`$, i.e. $`A\le A_*(f,M)`$. For $`n\ge0`$ let $`m_{n+1}=\lceil(1+\mu)m_n\rceil`$, $`\Delta_n=m_{n+1}-m_n`$ (so $`\Delta_n\ge\mu m_n`$), and

```math
\chi_n=2^{-(1-\mu/8)m_n},\quad K_n=2^{m_n/(2M)},\quad Y_n=2^{3m_n/q},\quad\delta_n=2^{-n-7},\quad\sigma_n=\tfrac12+2^{-n-1},\quad Q_n=2^{\frac12\max(\mu m_0,\,m_n-m_{n-1})}\ (m_{-1}:=m_0).
```

Then $`\sigma_n-\sigma_{n+1}=32\delta_n`$, and for all constants $`C_1=C_1(f,M)`$

```math
(C_12^nm_n)^{C_1}\,Y_n^{100}\le\Upsilon_n:=2^{10^{-5}m_n}\qquad(n\ge0),\quad\text{if }m_0\text{ is large}. \qquad(5.2)
```

This is used a bounded number of times. Note that $`\Upsilon_n\le2^{0.01\Delta_n}`$.

### 5.2 Modes

$`m_0`$ is assumed to be large. Let $`a_j=A\langle j\rangle^{-M}`$, $`j\inℤ_N`$. For $`n\ge0`$ we define the sets of *active*, *dynamic* and *close* modes

```math
𝒜_n=\{a_j\ge2^{-0.99m_n}\},\qquad\Lambda_n=\{\langle j\rangle\le Y_n\},\qquad\Lambda_n^{\rm c}=\{a_j\ge2^{-(1.2+g)m_n}\langle j\rangle^{-q}\},
```

$`\Lambda_n^{\rm f}=\Lambda_n\setminus\Lambda_n^{\rm c}`$, $`S_n=ℤ_N\setminus\Lambda_n`$, all as subsets of $`ℤ_N`$. For $`j\in\Lambda_n^{\rm c}`$ we have $`\langle j\rangle^{M-q}\le2^{1.21m_n}`$, hence

```math
\langle j\rangle\le2^{1.3m_n/M}\le Y_n^{1/8},\qquad\langle j\rangle^q\le2^{2\cdot10^{-7}m_n}\qquad(j\in\Lambda_n^{\rm c}). \qquad(5.3)
```

So $`𝒜_n\subset\Lambda_n^{\rm c}\subset\Lambda_n`$. All these sets are nondecreasing in $`n`$; $`𝒜_0=\emptyset`$ by (5.1). For $`i\inℤ_N`$ let $`\nu(i)=\min\{n:i\in\Lambda_n\}`$. *Units:*

```math
u_n(w)=\max\{2^{-1.2m_n}w^{-q},\,2^{-2.4m_n}\},\qquad𝔲_{n,j}=\begin{cases}2^{-(1.2+2g)m_n}\langle j\rangle^{-q}&(j\in\Lambda_n^{\rm c})\\u_n(\langle j\rangle)&(j\in\Lambda_n^{\rm f}),\end{cases}
```

```math
𝔲_n^-=2^{-2.4m_n},\quad𝔲_n^+=2^{-1.2m_n},\quad𝔲_{n,*}=2^{-(1.2+2g)m_n},\quad p_{n,i}=2^{-0.9m_n}\langle i\rangle^{-q/2}\ (i\in S_n).
```

The two numbers in the definition of $`u_n`$ are equal at $`w=2^{1.2m_n/q}=Y_n^{0.4}`$. As $`Y_n^{-q/2}=2^{-1.5m_n}`$, we have

```math
p_{n,i}=2^{-2.4m_n}\Bigl(\frac{\langle i\rangle}{Y_n}\Bigr)^{-q/2}\le2^{-2.4m_n}\qquad(i\in S_n). \qquad(5.4)
```

If $`n'<n`$, then

```math
\sum_{i\in\Lambda_n\setminus\Lambda_{n'}}2\Bigl(\frac{e^2(𝔲_{n,i}+3a_i)}{p_{n',i}}\Bigr)^s\le\frac14 . \qquad(5.5)
```

*Proof.* For $`\langle i\rangle>Y_{n'}`$ we have $`a_i/p_{n',i}\le2^{0.9m_{n'}}\langle i\rangle^{-M+q/2}\le\langle i\rangle^{-M/2}`$, so the part with $`a_i`$ contributes at most $`C\sum_{\langle i\rangle\ge2}\langle i\rangle^{-Ms/2}`$, which is negligible. Moreover $`2^{-1.2m_n}\langle i\rangle^{-q}/p_{n',i}\le2^{-0.3m_n}`$, and $`2^{-2.4m_n}/p_{n',i}\le2^{-2.4m_n+0.9m_{n'}+1.5m_n}=2^{-0.9(m_n-m_{n'})}\le2^{-0.4\mu m_n}`$, since $`m_n-m_{n'}\ge m_n-m_{n-1}\ge\frac\mu2m_n`$. The number of the $`i`$ is at most $`3Y_n\le2^{4\cdot10^{-8}m_n}`$, and $`2^{-0.04\mu m_n}=2^{-4\cdot10^{-5}m_n}`$. ∎

### 5.3 Boxes, systems, the given point

*Data.* Up to the end of Section 9 angles $`\vartheta=(\vartheta_j)\in𝕋^{ℤ_N}`$ are fixed. Let

```math
𝒱=\prod_{j\inℤ_N}(a_j^-,a_j^+),\qquad a_j^-=\tfrac12\Bigl(1-\frac{A^{1/2}}{\langle j\rangle}\Bigr)a_j,\quad a_j^+=\Bigl(1+\frac{A^{1/2}}{\langle j\rangle}\Bigr)a_j,\qquad\text{so}\ \ (a_j^-,a_j^+)\subset(\tfrac14a_j,2a_j),
```

and let $`v`$ be uniformly distributed in $`𝒱`$; $`ℙ,𝔼`$ refer to this distribution. Let $`𝗆(v)=\sum_jv_j`$; for $`m_0`$ large $`𝗆(v)\le CA\le\frac14`$.

*Boxes.* Let $`b_{n,j}=\frac12(a_j^+-a_j^-)2^{-i}`$, where $`i\ge0`$ is the smallest integer such that this number is $`\le2^{-m_n}`$; note that $`\frac14a_j\le\frac12(a_j^+-a_j^-)\le\frac12a_j`$. Divide $`(a_j^-,a_j^+)`$ into $`2^i`$ intervals of length $`2b_{n,j}`$; the products of these intervals are the *boxes of generation* $`n`$. We have

```math
b_{n,j}\le\min(2^{-m_n},a_j);\qquad b_{n,j}\ge\tfrac122^{-m_n}\ \text{ if }a_j\ge2\cdot2^{-m_n},\ \text{ in particular for }j\in𝒜_n. \qquad(5.6)
```

The boxes of generation $`n+1`$ refine those of generation $`n`$. For almost every $`v`$ let $`B_n(v)`$ be the box of generation $`n`$ which contains $`v`$. Let $`c(B)`$ be the centre of the box $`B`$.

*The given point.* In the construction there will be a function $`u^{(n)}:B_n\toℂ^{ℤ_N}`$ for every box $`B_n`$ that is considered. Its components are written as

```math
u_j^{(n)}(v)=J_j^{(n)}(v)^{1/2}e^{-\mathrm i\theta_j^{(n)}(v)},\qquad J_j^{(0)}(v)=v_j,\quad\theta_j^{(0)}(v)=\vartheta_j .
```

We shall have for all $`j\inℤ_N`$ and $`v\in B_n`$

```math
|J_j^{(n)}(v)-v_j|\le\tfrac1{20}v_j,\qquad\sum_jJ_j^{(n)}(v)=𝗆(v). \qquad(5.7)
```

*The system* $`𝔖_n=𝔖_n(B_n)`$ consists of $`\Lambda_n=\Lambda_n^{\rm c}\cup\Lambda_n^{\rm f}`$, the units and the numbers $`p_{n,i}`$ of Section 5.2, the set $`B_n`$, the functions $`J_j=J_j^{(n)}`$ for $`j\in\Lambda_n^{\rm c}`$, and $`m^\circ=𝗆`$. By (5.7) $`0.2a_j\le J_j^{(n)}\le2.1a_j`$, so $`J_j^{(n)}\ge8𝔲_{n,j}`$ for $`j\in\Lambda_n^{\rm c}`$ if $`2^{gm_0}\ge40`$. The quasi-norms with respect to $`𝔖_n`$ are denoted by $`[\![\cdot]\!]_{n,\sigma}`$. If $`B\subset B_n`$, then the restriction to $`v\in B`$ does not increase them. In the system $`𝔖_n`$ the given point $`u^{(n)}(v)`$ has the coordinates $`y_j=0,\theta_j=\theta_j^{(n)}(v)`$ $`(j\in\Lambda_n^{\rm c})`$ and, by definition of $`\Lambda_n^{\rm c}`$,

```math
|z_j|^2=J_j^{(n)}/𝔲_{n,j}\le2.1\cdot2^{-gm_n}\quad(j\in\Lambda_n^{\rm f}),\qquad s_i=J_i^{(n)}\le\tfrac12p_{n,i}\quad(i\in S_n). \qquad(5.8)
```

**Lemma 5.1 (from $`𝔖_n`$ to $`𝔖_{n+1}`$).** *Let $`m_0`$ be large, let $`B_{n+1}\subset B_n`$ be boxes of generation $`n+1,n`$, let (5.7) hold for $`J^{(n)}`$ and $`J^{(n+1)}`$ on $`B_{n+1}`$, and $`|J_j^{(n+1)}-J_j^{(n)}|\le2^{-0.5m_n}𝔲_{n,j}`$ for $`j\in\Lambda_n^{\rm c}`$. Then for every series $`G`$ with respect to $`𝔖_n`$ (restricted to $`B_{n+1}`$) and* $`0\le\sigma\le1`$

```math
[\![G]\!]_{n+1,\sigma}\le2^{0.28\Delta_n}[\![G]\!]_{n,\sigma}.
```

*Proof.* We apply Lemma 4.5. (ii) is (5.5) with $`n+1,n`$; note that $`p_{n+1,i}\le p_{n,i}`$. For (i) see (4.8): for $`j\in\Lambda_n^{\rm c}`$ $`\varrho=2^{-(1.2+2g)\Delta_n}`$ and $`|\alpha|\le2^{-0.5m_n}`$; for $`j\in\Lambda_n^{\rm f}\cap\Lambda_{n+1}^{\rm f}`$ $`\varrho\le1`$; for $`j\in\Lambda_n^{\rm f}\cap\Lambda_{n+1}^{\rm c}`$ $`J_j^{(n+1)}/𝔲_{n,j}\le2.1\cdot2^{-gm_n}`$ and $`𝔲_{n+1,j}/J_j^{(n+1)}\le5\cdot2^{-gm_{n+1}}`$. So (i) holds for $`m_0`$ large. The numbers $`𝔲_{n,j}/𝔲_{n+1,j}`$ are at most $`2^{(1.2+2g)\Delta_n}`$, $`2^{2.4\Delta_n}`$ and $`2^{1.2\Delta_n+2gm_{n+1}}`$ in the three cases (in the third case $`\langle j\rangle\le Y_{n+1}^{1/8}\le Y_n^{0.4}`$ by (5.3), so that $`u_n(\langle j\rangle)=2^{-1.2m_n}\langle j\rangle^{-q}`$), and $`𝔲_n^+/𝔲_{n+1}^+=2^{1.2\Delta_n}`$. As $`2gm_{n+1}\le0.21\Delta_n`$, $`L^s\le2^{0.24\Delta_n+0.021\Delta_n}`$. The factor $`C(1+\#𝒩)\le C(1+3Y_{n+1})`$ is at most $`\Upsilon_n\le2^{0.01\Delta_n}`$. ∎

*Remark.* The product of the factors $`2^{0.28\Delta_n}`$ over all $`n`$ is not bounded. This loss is compensated in Section 8.3 by the probability of a resonance.

### 5.4 Mixed systems

For $`l\ge1`$ we want to consider terms which contain non-diagonally modes of $`\Lambda_l\setminus\Lambda_{l-1}`$ already at the generations $`n'<l`$. For this purpose we introduce for $`0\le n'\le l`$ systems $`𝔖_{n',l}(B)`$, $`B\subset B_{n'}`$, with the set of dynamic modes $`\Lambda_l`$, and with $`𝔖_{l,l}=𝔖_l`$. First we extend $`u_{n'}`$: for $`i\in S_{n'}`$ let $`u_{n'}[i]=2^{-2.4m_{\nu(i)}}`$, and for $`i\in\Lambda_{n'}`$ let $`u_{n'}[i]=u_{n'}(\langle i\rangle)`$. Let $`\psi_l(w)=0`$ for $`w\le Y_l^{1/8}`$, $`\psi_l(w)=1`$ for $`w\ge Y_l^{1/4}`$, and let $`\psi_l`$ be an affine function of $`\log w`$ between these points. The system $`𝔖_{n',l}`$ has

* the close modes $`\Lambda_{n'}^{\rm c}`$ with the functions $`J_j^{(n')}`$ and the units $`𝔲_{n',j}`$; all other modes of $`\Lambda_l`$ are far, with the units $`u_{n'}[i]^{1-\psi_l(\langle i\rangle)}\,u_l(\langle i\rangle)^{\psi_l(\langle i\rangle)}`$;
* $`𝔲^-=𝔲_l^-=2^{-2.4m_l}`$, $`𝔲^+=𝔲_{n'}^+`$, $`𝔲_*=𝔲_{n',*}`$, $`p_i=p_{l,i}`$ $`(i\in S_l)`$, $`m^\circ=𝗆`$.

By (5.3) $`\psi_l(\langle j\rangle)=0`$ for $`j\in\Lambda_l^{\rm c}`$. The numbers $`u_{n'}[i]`$ are nonincreasing in $`n'`$, because $`u_{n'}(w)`$ is so, and $`u_n(\langle i\rangle)=2^{-2.4m_n}`$ for $`n=\nu(i)\ge1`$ (as $`\langle i\rangle>Y_{n-1}\geq Y_n^{0.4}`$). The flat quasi-norms with respect to $`𝔖_{n',l}`$ are denoted by $`[\![\cdot]\!]^\flat_{n',l,\sigma}`$ and $`\langle\cdot\rangle^\flat_{n',l,\sigma}`$.

**Lemma 5.2.** *Let $`m_0`$ be large, $`0\le n'<l`$, let (5.7) hold on $`B_{n'}`$, and $`B\subset B_{n'}`$.*

*(a) If $`F`$ is a series with respect to $`𝔖_{n'}(B)`$, whose monomials satisfy (2.2), then $`\langle F\rangle^\flat_{n',l,\sigma}\le(C(q)/\delta)^{C(q)}[\![F]\!]_{n',\sigma+\delta}`$ for $`0\le\sigma<\sigma+\delta\le1`$.*

*(b) In the situation of Lemma 5.1 with $`n=n'`$, $`[\![G]\!]^\flat_{n'+1,l,\sigma}\le[\![G]\!]^\flat_{n',l,\sigma}`$ for every series $`G`$ with respect to $`𝔖_{n',l}(B_{n'+1})`$ and $`0\le\sigma\le1`$. Moreover $`[\![G]\!]_{l,\sigma}\le[\![G]\!]_{l,l,\sigma}^\flat`$.*

*Proof.* (a) We apply Lemma 4.6(a) to $`𝔖=𝔖_{n'}(B)`$, $`\widetilde{𝔖}=𝔖_{n',l}(B)`$. In (ii) the numbers are $`u_{n'}[i]^{1-\psi_l}u_l^{\psi_l}\le2^{-2.4m_{\nu(i)}}`$ for $`i\in\Lambda_l\setminus\Lambda_{n'}`$, and $`2^{-2.4m_{\nu(i)}}/p_{n',i}\le2^{-0.9(m_{\nu(i)}-m_{n'})}`$, as $`\langle i\rangle\le Y_{\nu(i)}`$. As in the proof of (5.5) the sum over the $`i`$ with $`\nu(i)=\nu`$ is at most $`2^{-3\cdot10^{-5}m_\nu}`$, and the sum over $`\nu>n'`$ is $`\le\frac14`$. It remains to prove (4.9). For $`j\in\Lambda_{n'}^{\rm f}`$ we have $`R_j=2^{-\psi_l(w)\phi(w)}`$, $`w=\langle j\rangle`$, $`\phi(w)=\log_2(u_{n'}(w)/u_l(w))`$. For $`w\le Y_{n'}`$ the function $`\phi`$ is $`\ge0`$, at most $`2.4m_l`$, nondecreasing, and its derivative with respect to $`\log_2w`$ is at most $`q`$; this follows from the definition of $`u_n(w)`$, since the number $`Y_n^{0.4}`$, where the two terms in the maximum are equal, increases with $`n`$. The derivative of $`\psi_l`$ with respect to $`\log_2w`$ is $`8q/(3m_l)`$ between $`Y_l^{1/8}`$ and $`Y_l^{1/4}`$. So $`\psi_l\phi`$ is nondecreasing with derivative at most $`2.4\cdot\frac83q+q\le8q`$, and (4.9) with $`C_L=1`$, $`C_R=8q`$ follows for $`j,j'\in\Lambda^{\rm f}_{n'}`$. Let $`j'\in\Lambda_{n'}^{\rm c}`$. If $`w\le Y_l^{1/8}`$, $`R_j=1`$. If $`w>Y_l^{1/8}`$, then by (5.3) $`r\ge w/\langle j'\rangle\ge2^{(3/(8q)-1.3/M)m_l}`$, so $`r^{8q}\ge2^{2.4m_l}\ge R_j^{-1}`$. If $`j\in\Lambda^{\rm c}_{n'}`$, $`R_j=1`$.

(b) We apply the last statement of Lemma 4.5. The units do not increase from $`n'`$ to $`n'+1`$. For the modes in $`\Lambda_{n'+1}^{\rm c}`$ the function $`\psi_l`$ vanishes, and (i) is verified as in the proof of Lemma 5.1. The last inequality is clear, because $`𝔖_{l,l}=𝔖_l`$ and $`𝔲(A)\ge𝔲^-`$. ∎

*Polar coordinates.* Let $`𝔖_n^{\rm a}(B)`$, $`B\subset B_n`$, be the system with the dynamic modes $`\Lambda_n`$, which are all close, with the functions $`J_j^{(n)}`$, $`j\in\Lambda_n`$, the units

```math
𝔲^{\rm a}_{n,j}=𝔲_{n,j}\ (j\in\Lambda_n^{\rm c}),\qquad𝔲_{n,j}^{\rm a}=\tfrac1{50}a_j\ (j\in\Lambda_n^{\rm f}),
```

$`𝔲^-`$ the minimum of these numbers and of $`𝔲_n^-`$, and $`𝔲_n^+,𝔲_{n,*},p_{n,i},𝗆`$ as in $`𝔖_n`$. For $`j\in S_n`$ we put $`𝔲^{\rm a}_{n,j}=\frac1{50}a_j`$, too. Then $`𝔲_{n,j}^{\rm a}\le\frac1{50}a_j`$ for all $`j`$, and these numbers are nonincreasing in $`n`$. The quasi-norms are denoted by $`[\![\cdot]\!]^{\rm a}_{n,\sigma}`$, $`|\cdot|^{\rm a}_{n,\sigma}`$.

**Lemma 5.3.** *Let $`m_0`$ be large, let (5.7) hold on $`B_n`$, and $`B\subset B_n`$. If $`F`$ is a series with respect to $`𝔖_n(B)`$, whose monomials satisfy (2.2), then $`[\![F]\!]^{\rm a}_{n,\sigma}\le(C(M)/\delta)^{C(M)}2^{2sgm_n}[\![F]\!]_{n,\sigma+\delta}`$ for $`0\le\sigma<\sigma+\delta\le1`$.*

*Proof.* We apply Lemma 4.6(b) with $`R_j=𝔲^{\rm a}_{n,j}/𝔲_{n,j}`$, $`C_L=2^{2gm_n}`$, $`C_R=M`$. For $`j\in\Lambda_n^{\rm f}`$ we have $`R_j\le\frac1{50}2^{-gm_n}`$ and $`0.2a_j\le J_j^{(n)}\le2.1a_j`$. As a function of $`w=\langle j\rangle`$ the number $`R_j=Aw^{-M}/(50u_n(w))`$ is nonincreasing, and its logarithm has a derivative $`\ge-M`$ with respect to $`\log w`$. This proves (4.9) for $`j,j'\in\Lambda_n^{\rm f}`$. Let $`j\in\Lambda_n^{\rm f}`$, $`j'\in\Lambda_n^{\rm c}`$, $`w'=\langle j'\rangle\ge w/r`$. Then $`A\ge2^{-(1.2+g)m_n}w'^{M-q}`$, $`u_n(w)\le2^{-1.2m_n}`$, and by (5.3) $`R_j\ge\frac1{50}2^{-gm_n}(w'/w)^Mw'^{-q}\ge2^{-2gm_n}r^{-M}`$. For $`j\in\Lambda_n^{\rm c}`$ $`R_j=1`$. ∎

### 5.5 The initial Hamiltonian

Let $`H_0=K\circ\Xi`$, a function of $`(u;m)`$. By (3.7) $`H_0=𝒩+e_0(m)+P'`$, where $`e_0(m)`$ consists of the terms of degree $`0`$; they are not changed by $`\Xi`$, because brackets of terms of degree $`\ge4`$ have degree $`\ge6`$. So by Lemma 2.1 $`e_0(m)=bm^2+O(m^3)`$ (for $`|m|<1`$). We decompose $`P'`$ according to the index of the monomials:

```math
H_0=h_0+𝖯_0+\sum_{l\ge1}V^{(l)},
```

$`h_0=𝒩+e_0(m)+`$ the terms with $`k(\lambda)=0`$; $`𝖯_0`$ consists of the terms with $`k(\lambda)\ne0`$, $`\mathrm{supp}\,k(\lambda)\subset\Lambda_0`$; $`V^{(l)}`$ consists of the terms with $`k(\lambda)\neq0`$, $`\mathrm{supp}\,k(\lambda)\subset\Lambda_l`$, $`\mathrm{supp}\,k(\lambda)\not\subset\Lambda_{l-1}`$, i.e. $`Y_{l-1}<w_1(k(\lambda))\le Y_l`$. As all modes are in $`ℤ_N`$, only finitely many $`V^{(l)}`$ are different from $`0`$. $`h_0`$ is a function of the actions $`I_j`$ and of $`m`$.

*Sums over monomials.* In the form of Section 3.1 $`P'=\sum_r\sum_{(𝔫_1,\dots,𝔫_r)}\widetilde P'(\lambda)X_{𝔫_1}\cdots X_{𝔫_r}`$, the sum over ordered $`r`$-tuples. If $`\lambda=\lambda'+\{(i,+),(i,-)\}`$, the number of orderings of $`\lambda`$ is $`r(r-1)/t^2`$ times that of $`\lambda'`$, $`t`$ the multiplicity of $`(i,\pm)`$ in $`\lambda`$ (assumed to be equal). Hence *the derivative $`\partial_{I_i}`$ of the terms of $`P'`$ which contain the mode $`i`$ only through $`I_i`$ is dominated termwise by*

```math
\sum_rr^2\sum_{(𝔫_1,\dots,𝔫_{r-2})}|\widetilde P'(\lambda'+i^\pm)|\,|X_{𝔫_1}\cdots X_{𝔫_{r-2}}|,\qquad\lambda'=\{𝔫_1,\dots,𝔫_{r-2}\},\ i^\pm:=\{(i,+),(i,-)\}, \qquad(5.9)
```

and similarly for higher derivatives (with $`r^4`$, $`r^6`$ for two and three derivatives). For $`i\ne j`$ we have

```math
\frac{\langle i\rangle}{V_2(\lambda'+i^\pm)}\le\prod_{𝔠\in\lambda'}\langle𝔠\rangle,\qquad\frac{d_{ij}}{V_2(\lambda'+i^\pm+j^\pm)}\le\prod_{𝔠\in\lambda'}\langle𝔠\rangle . \qquad(5.10)
```

*Proof of (5.10).* We prove the second inequality; the first one is easier (use $`V_2\ge V_1`$). Let $`\lambda=\lambda'+i^\pm+j^\pm`$, $`\langle i\rangle=d_{ij}`$. If $`\lambda'`$ contains a letter $`𝔠`$ with $`\langle𝔠\rangle\ge\langle i\rangle`$, the assertion is clear, because $`V_2\ge1`$. Otherwise $`i`$ is a simple pair of $`\lambda`$, and we can take $`i_1(\lambda)=i`$ (if $`\langle j\rangle=\langle i\rangle`$ and $`j`$ is a simple pair, the two are the pairs $`i_1,i_2`$ in some order). If $`j=i_2(\lambda)`$, then $`v_2(\lambda)`$ is attained in $`\lambda'`$ or is $`1`$. If $`j\ne i_2(\lambda)`$, then either $`j`$ is not a simple pair, so $`j`$ is a mode of $`\lambda'`$, or $`i_2(\lambda)`$ is a mode of $`\lambda'`$ with $`\langle i_2(\lambda)\rangle\ge\langle j\rangle`$; in both cases $`v_2(\lambda)\le\max_{\lambda'}\langle𝔠\rangle`$. So $`d_{ij}/V_2(\lambda)\le v_2(\lambda)\le\prod_{\lambda'}\langle𝔠\rangle`$. ∎

*Amplitudes.* In the systems $`𝔖_n(B_n)`$ and $`𝔖_{n',l}(B)`$, if (5.7) holds, let $`\alpha(𝔫)=e\,𝔲_j^{1/2}`$ if $`𝔫=(j,\pm)`$ belongs to a far mode, $`\alpha(𝔫)=C_\alpha a_j^{1/2}`$ if $`j`$ is close, $`\alpha(𝔫)=p_i^{1/2}`$ if $`i`$ is a spectator. With a suitable absolute constant $`C_\alpha`$ the series of $`X_{𝔫}`$ in the letters has the property that the sum of the $`s`$-th powers of its coefficients times $`e^{s|𝔪|}`$ is at most $`\alpha(𝔫)^s`$ (dynamic modes), and $`|s_i|\le\alpha(𝔫)^2`$ (spectators). For $`m_0`$ large

```math
\alpha(𝔫)\le A^{1/4}\langle𝔫\rangle^{-q/6},\qquad\sum_{𝔫}\bigl(C_0\langle𝔫\rangle^2\alpha(𝔫)\bigr)^s\le A^{1/50} . \qquad(5.11)
```

Indeed, for close modes this is clear. For $`i\in S_n`$ $`p_{n,i}\le2^{-0.9m_n}\langle i\rangle^{-q/2}`$. For far modes in $`𝔖_n`$ we have $`2^{-1.2m_n}\langle j\rangle^{-q}`$ or $`2^{-2.4m_n}\le2^{-1.4m_n}\langle j\rangle^{-q/3}`$ $`(\langle j\rangle\le Y_n)`$, and in $`𝔖_{n',l}`$ the units are at most $`𝔲_{n',j}`$ or $`2^{-2.4m_{\nu(j)}}\le2^{-1.4m_{\nu(j)}}\langle j\rangle^{-q/3}`$. In the same way we see that *the polydiscs $`𝒫_{Q_n}(v)`$ of Lemma 4.4 for $`𝔖_n`$, $`v\in B_n`$, are contained in*

```math
𝒬=\{(I,m)\inℂ^{ℤ_N}\timesℂ:\ |I_i|\le A^{1/2}\langle i\rangle^{-q/3},\ |m|<\tfrac12\}. \qquad(5.12)
```

**Lemma 5.4.** *Let $`m_0`$ be large. On $`𝒬`$ we have for all* $`h,i,j\inℤ_N`$

```math
\begin{aligned}|\partial_{I_i}\partial_{I_j}h_0+\beta(m)\delta_{ij}|&\le A^{1/3}/d_{ij},&|\partial_{I_j}h_0-j^2|&\le A^{1/3}/\langle j\rangle,&|\partial_m\partial_{I_j}h_0|&\le A^{1/3}/\langle j\rangle,\\|\partial_{I_h}\partial_{I_i}\partial_{I_j}h_0|&\le C(f)\langle h\rangle^2/d_{ij},&|\partial_m^2h_0-2b|&\le C(f)|m|+A^{1/3}.\end{aligned}
```

*Proof.* The terms $`-\frac12\beta(m)\sum I_n^2`$ contribute to $`\partial_{I_i}\partial_{I_j}h_0`$ exactly $`-\beta\delta_{ij}`$, and to the other quantities in the first line at most $`CA^{1/2}\langle j\rangle^{-q/3}`$. The other terms have degree $`\ge6`$ in $`u`$. By (5.9), (3.7), (5.10) and $`|X_{𝔠}|\le A^{1/4}\langle𝔠\rangle^{-q/6}`$ their contribution to the second derivative is at most $`d_{ij}^{-1}\sum_{r\ge6}r^4C_0^r(\sum_{𝔠}\langle𝔠\rangle A^{1/4}\langle𝔠\rangle^{-q/6})^{r-4}\le C(f)A^{1/2}/d_{ij}`$, also for $`i=j`$ (where $`d_{ij}=1`$). The first derivative and its $`m`$-derivative (Cauchy's estimate) are treated in the same way. For the third derivatives we use (5.10) with $`\lambda'+h^\pm`$ in place of $`\lambda'`$; $`r-6\ge0`$ letters remain. The last estimate is clear. ∎

**Lemma 5.5.** *Let $`m_0`$ be large.*

*(a) $`[\![𝖯_0]\!]_{0,1}\le2^{-0.1769m_0}`$.*

*(b) For $`n\ge1`$ let $`𝖯_{0,n}`$ be the sum of the terms of $`𝖯_0`$ with $`D(\lambda)=0`$ and $`\mathrm{supp}\,k(\lambda)\cap𝒜_{n-1}=\emptyset`$. In every system $`𝔖_n(B_n)`$ with (5.7) $`[\![𝖯_{0,n}]\!]_{n,1}\le2^{-0.1765m_n}`$.*

*(c) For $`l\ge1`$ $`[\![V^{(l)}]\!]^\flat_{0,l,1}\le2^{-0.239m_l}`$.*

*Proof.* We shall estimate the coefficients of the monomials $`𝔪`$ which arise from one monomial $`X^\lambda`$. Since each quasi-norm is at most the sum over all ordered tuples of the $`s`$-th powers, and since $`|\widetilde P'(\lambda)|\le C_0^{|\lambda|}`$, the sum over all letters of $`\lambda`$ which are not used for the estimate is bounded because of (5.11). The number of choices for the (at most six) letters which are used is at most $`C Y_n^6`$ if they are dynamic; for spectators we use $`\sum_{i\in S_n}(\langle i\rangle/Y_n)^{-qs/4}\le CY_n`$ and (5.4). Factors $`C(f,M)r^{C(q)}`$, $`r=|\lambda|`$, and $`Y_n^{10}`$ are allowed, by (5.11) and (5.2). (In part (c) $`n`$ has to be replaced by $`l`$ in these statements.) We write $`\lesssim`$ for inequalities up to such factors.

*(a), (b).* Let $`x=m_n`$, $`x^-=m_{n-1}`$ for $`n\ge1`$, and $`n=0`$, $`x=x^-=m_0`$ in case (a). Let $`k=k(\lambda)`$. For the letters $`𝔫`$ of $`\lambda`$ with modes in $`\mathrm{supp}\,k`$ — in case (a) for all letters — we have $`\alpha(𝔫)\lesssim2^{-0.495x^-}`$: for far modes and spectators $`\alpha(𝔫)\lesssim2^{-0.6x}`$, and close modes are not active at the generation $`n-1`$ (respectively $`0`$). In case (b) $`|k|\ge6`$ by Lemma 3.2; in case (a) $`|\lambda|\ge6`$, $`|k|\ge4`$.

*$`e=\emptyset`$.* Let $`h`$ be a mode of minimal unit in $`\mathrm{supp}\,𝔪`$. We have to bound the coefficient of $`𝔪`$ divided by $`𝔲_h`$.

(1) *$`h\notin\,\mathrm{supp}\,k`$.* The letters of mode $`h`$ come from a power $`I_h^t`$, and $`𝔪`$ contains a letter of mode $`h`$; so the coefficient contains a factor $`\lesssim𝔲_h`$, and the at least four letters with modes in $`\mathrm{supp}\,k`$ give $`\lesssim2^{-1.98x^-}`$.

(2) *$`h\in\,\mathrm{supp}\,k`$ is close.* By (5.3) $`𝔲_h^{-1}\le2^{1.20021x}`$. There are at least six letters with $`\alpha\lesssim2^{-0.495x^-}`$. So we get $`\lesssim2^{-2.97x^-+1.20021x}`$.

(3) *$`h\in\,\mathrm{supp}\,k`$ is far.* If $`|k_h|\ge2`$, two letters of mode $`h`$ give $`\lesssim𝔲_h`$, and at least four other ones give $`2^{-1.98x^-}`$. If $`|k_h|=1`$, then by conservation of momentum there is $`j'\in\,\mathrm{supp}\,k`$, $`j'\neq h`$, with $`\langle j'\rangle\ge\langle h\rangle/r`$. If $`j'`$ is far, then $`𝔲_{j'}\le r^q𝔲_h`$ by the definition of $`u_n`$, so $`\alpha`$ of the letters of $`h`$ and $`j'`$ give together $`\lesssim𝔲_h`$, and at least four other letters give $`2^{-1.98x^-}`$. If $`j'`$ is close, then $`\langle h\rangle\le r2^{1.3x/M}`$, $`𝔲_h^{-1}\le2^{1.2x}\langle h\rangle^q\lesssim2^{1.20021x}`$, and we have the same bound as in (2).

For $`n\ge1`$ $`x^-\ge0.999x-1`$; so $`2^{-2.97x^-+1.20021x}\lesssim2^{-1.7668x}`$, and for $`n=0`$ it is $`2^{-1.76979m_0}`$. The other bounds are smaller.

*$`e\ne\emptyset`$.* If $`e=\{1\}`$, $`\iota=(i,j)`$, then by (5.9), (5.10) the derivative $`\partial_{s_i}X^\lambda`$, multiplied by $`\langle i\rangle`$, is bounded by the remaining letters $`𝔠\in\lambda'`$ with $`\langle𝔠\rangle\alpha(𝔠)`$ in place of $`\alpha(𝔠)`$, uniformly in $`i`$. As $`i`$ is a spectator, the at least four letters with modes in $`\mathrm{supp}\,k`$ are among them, which gives $`\lesssim2^{-1.98x^-}`$. The case $`e=\{1,2\}`$ is the same with the additional factor $`𝔲_n^-`$. Taking the $`s`$-th powers and using (5.2) we get (a) and (b).

*(c).* Let $`x=m_l`$, $`k=k(\lambda)`$, $`w=w_1(k)\in(Y_{l-1},Y_l]`$, $`r=|\lambda|`$. Let $`𝔫_1`$ be a letter of $`\lambda`$ with a mode in $`\mathrm{supp}\,k`$, $`\langle𝔫_1\rangle=w`$, and let $`𝔫_2`$ be a second letter with a mode in $`\mathrm{supp}\,k`$ and $`w_2:=\langle𝔫_2\rangle\ge w/r`$ (conservation of momentum). For $`w'\ge Y_l^{0.4}`$, $`w'\leq Y_l`$, the unit of $`𝔖_{0,l}`$ is $`u_l(w')=2^{-2.4x}`$. So $`\alpha(𝔫_1)\lesssim2^{-1.2x}`$, and $`\alpha(𝔫_2)\lesssim2^{-1.2x}`$ if $`w_2\ge Y_l^{0.4}`$. If $`w_2<Y_l^{0.4}`$, then $`r\ge Y_{l-1}Y_l^{-0.4}\ge Y_l^{1/2}`$, $`r^q\ge2^{1.5x}`$, and $`\alpha(𝔫_2)\le1\lesssim2^{-1.2x}`$. Together: $`\alpha(𝔫_1)\alpha(𝔫_2)\lesssim2^{-2.4x}`$.

If $`e\ne\emptyset`$, this is sufficient: as above, the quantity $`\langle i\rangle\|\partial_{s_i}X^\lambda\|`$, or $`𝔲_l^-d_{ij}\|\partial_{s_i}\partial_{s_j}X^\lambda\|`$, is $`\lesssim2^{-2.4x}`$.

Let $`e=\emptyset`$; we have to show that the coefficients are $`\lesssim2^{-4.8x}`$, because $`\omega^\flat_\iota(\emptyset)=2^{-2.4x}`$. Let $`w_4=w_4(\lambda)`$. Besides $`𝔫_1,𝔫_2`$ there are at least two letters $`𝔠`$ of $`\lambda`$ with $`\langle𝔠\rangle\ge w_4`$. By (3.7) $`|\widetilde P'(\lambda)|\le C_0^r\min\{1,(8rw_4)^{4q}w^{-2q}\}\lesssim\min\{1,w_4^{4q}2^{-6m_{l-1}}\}`$.

If $`w_4\ge Y_l^{0.4}`$, these two letters have $`\alpha\lesssim2^{-1.2x}`$ (they are far, or spectators, for which we use (5.4)); total $`\lesssim2^{-4.8x}`$. If $`Y_l^{1/4}\le w_4<Y_l^{0.4}`$, they have $`\alpha\lesssim2^{-0.6x}w_4^{-q/2}`$, and we get $`\lesssim2^{-2.4x-1.2x}w_4^{3q}2^{-6m_{l-1}}\le2^{-6m_{l-1}}`$, since $`w_4^{3q}\le2^{3.6x}`$. If $`w_4<Y_l^{1/4}`$, then $`w_4^{4q}\le2^{3x}`$, and we get $`\lesssim2^{-2.4x+3x-6m_{l-1}}\le2^{-5.3x}`$. ∎

---

Next part: [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-4.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-4.md) (Sections 6 to 8).
