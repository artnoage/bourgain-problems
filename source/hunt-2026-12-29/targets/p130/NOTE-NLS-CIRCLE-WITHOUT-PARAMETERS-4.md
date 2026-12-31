*Part 4 of 5 of the note on the nonlinear Schrödinger equation on the circle (Sections 6 to 8). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md), contains the theorems, the conventions, the table of contents and the information on the audits.*

## 6. One step

Let $`\kappa=\frac1{25}`$ (this number has nothing to do with the indices $`\kappa(𝔪)`$ of Section 4). "$`m_0`$ large" may from now on also depend on the constants of the previous sections. We write $`\partial_j=\partial_{I_j}`$ $`(j\inℤ_N)`$; for spectators $`I_i=s_i`$.

### 6.1 Strong and weak terms, the inductive statement

*Definition.* Let $`k\inℤ^{ℤ_N}`$, $`k\ne0`$, $`\mathrm{supp}\,k\subset\Lambda_n`$, satisfy (2.2). $`k`$ is called *strong at* $`n`$ if $`D(k)\ne0`$ or $`\mathrm{supp}\,k\cap𝒜_n\ne\emptyset`$, and *weak at* $`n`$ otherwise. If $`k`$ is strong at $`n`$, then it is strong at $`n+1`$. If $`k`$ is weak, then $`D(k)=0`$ and so $`|k|\ge6`$ by Lemma 3.2.

*Convention.* A series with respect to $`𝔖_n(B)`$ has coefficients depending on $`v\in B`$, because the actions of the close modes are expanded at $`J_j^{(n)}(v)`$. All series below are the expansions of *one* holomorphic function of $`(u;m)`$, which does not depend on $`v\in B`$, and which is real if $`\bar u`$ is the complex conjugate of $`u`$ and $`m`$ is real. All their monomials satisfy (2.2).

*Statement* $`(𝒮_n)`$ for a box $`B_n`$ of generation $`n`$, contained in boxes $`B_{n-1}\subset\dots\subset B_0`$ of the generations $`n-1,\dots,0`$. The boxes $`B_0,\dots,B_{n-1}`$ are good (see the definition below), $`F_{n'}`$ $`(n'<n)`$ is the function (6.10) for the pair $`B_{n'}\supset B_{n'+1}`$, $`\Phi_{n'}=\varphi^1_{F_{n'}}`$, the estimates (6.12), (6.13) and the formulas (6.14) hold for these $`n'`$, and the following is true.

*(The given point.)* For $`v\in B_n`$ and $`m=𝗆(v)`$ the points $`u^{(n'+1)}(v)=\Phi_{n'}^{-1}(u^{(n')}(v))`$, $`n'<n`$, are defined, where $`u^{(0)}_j=v_j^{1/2}e^{-\mathrm i\vartheta_j}`$. For all $`h\inℤ_N`$

```math
|J_h^{(n'+1)}(v)-J_h^{(n')}(v)|\le2^{-0.7m_{n'}}\,𝔲^{\rm a}_{n',h},\qquad|\theta_h^{(n'+1)}(v)-\theta_h^{(n')}(v)|\le2^{-0.7m_{n'}}\qquad(n'< n). \qquad(6.1)
```

*(Its derivatives.)* The derivatives with respect to $`v`$, including the dependence via $`m=𝗆(v)`$, are $`\frac{d}{dv_i}=𝐗_i+𝐗_*`$ on $`J_h^{(n)},\theta_h^{(n)}`$ (the vectors $`𝐗_i=𝐗_i^{(n)}`$, $`𝐗_*=𝐗_*^{(n)}`$ are defined recursively in Section 6.5), where for $`i\inℤ_N\cup\{*\}`$, with $`\langle*\rangle:=1`$, $`\delta_{*h}:=0`$, $`\eta_n:=\sum_{n'<n}2^{-0.7m_{n'}}`$,

```math
|𝐗_iJ_h^{(n)}-\delta_{ih}|\le\frac{\eta_n}{\langle h\rangle^2\langle i\rangle},\qquad|𝐗_i\theta^{(n)}_h|\le\frac{\eta_n}{𝔲_{n,h}^{\rm a}\langle i\rangle}\qquad(h\inℤ_N). \qquad(6.2)
```

*(The Hamiltonian.)* $`H_n:=H_0\circ\Phi_0\circ\dots\circ\Phi_{n-1}=h_n+R_n+W_n+\sum_{l>n}V^{(l)}_{(n)}`$, where

```math
h_n=h_0+\sum_{n'< n}e_{n'},\qquad[\![e_{n'}]\!]_{n',\sigma_{n'+1}}\le2^{-0.2448m_{n'}},\ \ e_{n'}\text{ is a series with respect to }𝔖_{n'}(B_{n'+1})\text{ with monomials of index }0; \qquad(6.3)
```

$`R_n`$ and $`W_n`$ are series with respect to $`𝔖_n(B_n)`$; all monomials of $`R_n`$ are strong at $`n`$, all monomials of $`W_n`$ are weak at $`n`$, $`r_n:=[\![R_n]\!]_{n,\sigma_n}<\infty`$, and

```math
[\![W_n]\!]_{n,\sigma_n}\le2^{-0.1752m_n}; \qquad(6.4)
```

$`V^{(l)}_{(n)}`$ is a series with respect to $`𝔖_{n,l}(B_n)`$, all its indices $`k`$ satisfy $`\mathrm{supp}\,k\subset\Lambda_l`$, $`\mathrm{supp}\,k\not\subset\Lambda_{l-1}`$, and

```math
[\![V_{(n)}^{(l)}]\!]^\flat_{n,l,\sigma_n}\le2^{-0.239m_l}\prod_{n'< n}(1+2^{-0.07m_{n'}})\le2\cdot2^{-0.239m_l}. \qquad(6.5)
```

(6.1) implies (5.7): $`J_h^{(0)}=v_h`$, $`𝔲_{n',h}^{\rm a}\le\frac1{50}a_h\le\frac4{50}v_h`$, and the maps $`\Phi_{n'}`$ preserve $`\sum_h|u_h|^2`$.

*Definition.* $`B_n`$ is *good* if $`r_n\le2^{-0.1725m_n}`$.

$`(𝒮_0)`$ holds with $`R_0+W_0=𝖯_0`$, and by Lemma 5.5(a), (c) all boxes of generation $`0`$ are good.

**Proposition 6.1.** *Let $`m_0\ge m_*(f,M)`$. Let $`(𝒮_n)`$ hold for a good box $`B_n`$, and let $`B_{n+1}\subset B_n`$ be a box of generation $`n+1`$. Then there is a function $`F_n`$, constructed below, such that all assertions of $`(𝒮_{n+1})`$ hold for $`B_{n+1}`$, except possibly (6.4).*

(6.4) for $`n+1`$ will be proved in Section 8. The rest of this section is the proof of Proposition 6.1.

### 6.2 The function $`h_n`$

**Lemma 6.2.** *Let $`(𝒮_n)`$ hold for $`B_n`$ and $`v\in B_n`$.*

*(a) For $`n'<n`$ all points of $`𝒫_{Q_n}(v)`$ (with respect to $`𝔖_n`$) satisfy*

```math
|I_j-J_j^{(n')}(v)|\le\tfrac12𝔲_{n',j}\ (j\in\Lambda_{n'}^{\rm c}),\quad|I_j|\le\tfrac12𝔲_{n',j}\ (j\in\Lambda^{\rm f}_{n'}),\quad|s_i|\le\tfrac12p_{n',i}\ (i\in S_{n'}),\quad|m-𝗆(v)|\le\tfrac12𝔲_{n',*}.
```

*(b) $`h_n`$ is holomorphic on $`𝒫_{Q_n}(v)`$, and there*

```math
|\partial_i\partial_jh_n+b\,\delta_{ij}|\le\frac{A^\kappa}{d_{ij}},\qquad|\partial_jh_n-j^2|+|\partial_m\partial_jh_n|\le\frac{A^\kappa}{\langle j\rangle},\qquad|\partial_m^2h_n-2b|\le A^\kappa\qquad(i,j\inℤ_N); \qquad(6.6)
```

```math
|\partial_h\partial_i\partial_jh_n|\le\frac1{𝔲_n^-\,d_{ij}}\qquad(h\in\Lambda_n,\ i,j\in S_n). \qquad(6.7)
```

*Proof.* (a) Let $`n\ge1`$, $`t=m_n-m_{n'}\ge m_n-m_{n-1}\ge\frac\mu2m_n`$. Then $`Q_n\le2^{t/2}`$ and $`Q_n\le2^{\mu m_n}`$. For all $`j\in\Lambda_{n'}`$ we have $`𝔲_{n,j}\le2^{-1.2t}𝔲_{n',j}`$; this is clear from the definition of $`𝔲_{n,j}`$ and $`u_n`$. So $`Q_n𝔲_{n,j}\le2^{-0.7t}𝔲_{n',j}`$. For $`j\in\Lambda_{n'}^{\rm c}`$ (6.1) gives $`|J_j^{(n)}-J_j^{(n')}|\le2\cdot2^{-0.7m_{n'}}𝔲_{n',j}`$. For $`j\in\Lambda_{n'}^{\rm f}`$ $`J_j^{(n)}\le2.1a_j\le2.1\cdot2^{-gm_{n'}}𝔲_{n',j}`$. For $`i\in\Lambda_n\setminus\Lambda_{n'}`$ the proof of (5.5) gives $`2.1a_i+Q_n𝔲_{n,i}\le(2.1\langle i\rangle^{-M/2}+2^{\mu m_n-0.3m_n}+2^{t/2-0.9t})p_{n',i}\le\frac12p_{n',i}`$. For $`i\in S_n`$ $`p_{n,i}=2^{-0.9t}p_{n',i}`$, and $`𝔲_{n,*}\le2^{-1.2t}𝔲_{n',*}`$.

(b) $`𝒫_{Q_n}(v)\subset𝒬`$ by (5.12), and Lemma 5.4 applies to $`h_0`$ ($`\beta(m)=b+O(m)`$, $`|m|\le CA+𝔲_{n,*}`$). Let $`n'<n`$, $`e=e_{n'}`$, $`\varepsilon=2^{-2.448m_{n'}}`$, and let $`𝔲_j=𝔲_{n',j}`$, $`𝔲^-=𝔲_{n'}^-`$ etc. be the numbers of $`𝔖_{n'}`$. $`e`$ is a power series in $`y_j`$ and $`z_j\bar z_j`$, i.e. in the actions; by (4.3) with $`\sigma_{n'+1}>0`$, as in (4.4),

```math
\Bigl|\sum_{𝔪\ni i,j}e_{𝔪}𝔪\Bigr|\le\min(𝔲_i,𝔲_j)\varepsilon\ (i,j\in\Lambda_{n'}),\quad|\partial_{s_i}e|\le\frac\varepsilon{\langle i\rangle},\quad|\partial_{s_i}\partial_{s_j}e|\le\frac\varepsilon{𝔲^-d_{ij}}\ (i,j\in S_{n'})
```

in the domain $`|I_j-J_j|\le𝔲_j`$, $`|s_i|<p_i`$, $`|m-𝗆|<𝔲_*`$ (where $`J_j=0`$ for far modes). By (a) and Cauchy's estimates we have on $`𝒫_{Q_n}(v)`$: $`|\partial_i\partial_je|\le C\min(𝔲_i,𝔲_j)\varepsilon/(𝔲_i𝔲_j)\le C\varepsilon/𝔲^-`$ for $`i,j\in\Lambda_{n'}`$; $`|\partial_i\partial_je|\le C\varepsilon/(𝔲^-\langle j\rangle)`$ for $`i\in\Lambda_{n'}`$, $`j\in S_{n'}`$; $`\le\varepsilon/(𝔲^-d_{ij})`$ for $`i,j\in S_{n'}`$. Since $`\varepsilon/𝔲^-=2^{-0.048m_{n'}}`$ and $`d_{ij}\le Y_{n'}`$ for $`i,j\in\Lambda_{n'}`$, all these numbers are at most $`2^{-0.047m_{n'}}/d_{ij}`$. In the same way $`|\partial_je|\le C\varepsilon`$ or $`\varepsilon/\langle j\rangle`$, $`|\partial_m\partial_je|\le C\varepsilon/𝔲_*`$ or $`C\varepsilon/(\langle j\rangle𝔲_*)`$, $`|\partial_m^2e|\le C𝔲^+\varepsilon/𝔲_*^2`$, which are all $`\le2^{-1.2m_{n'}}/\langle j\rangle`$ and $`\leq 2^{-1.2m_{n'}}`$, respectively. As $`\sum_{n'\ge0}2^{-0.047m_{n'}}\le2\cdot2^{-0.047m_0}\le\frac14A^{\kappa}`$, (6.6) follows.

(6.7): by Lemma 5.4 $`|\partial_h\partial_i\partial_jh_0|\le C(f)Y_n^2/d_{ij}`$. Let $`i,j\in S_n`$. If $`h\in\Lambda_{n'}`$, then $`|\partial_h\partial_i\partial_je|\le C\varepsilon/(𝔲_h𝔲^-d_{ij})\le C2^{2.352m_{n'}}/d_{ij}`$. If $`h\in\Lambda_n\setminus\Lambda_{n'}`$, then $`p_{n',h}\ge2^{-0.9m_{n'}}Y_n^{-q/2}=2^{-0.9m_{n'}-1.5m_n}`$, and $`|\partial_h\partial_i\partial_je|\le C\varepsilon/(p_{n',h}𝔲^-d_{ij})\le C2^{0.852m_{n'}+1.5m_n}/d_{ij}`$. The sum over $`n'<n`$ is at most $`\frac12\,2^{2.4m_n}/d_{ij}`$. ∎

### 6.3 Small divisors and the definition of $`F_n`$

Let $`\Omega_j^{(n)}(v)=\partial_jh_n(J^{(n)}(v),𝗆(v))`$, $`v\in B_n`$, $`j\inℤ_N`$ (the point $`I=J^{(n)}(v)`$, $`m=𝗆(v)`$ belongs to $`𝒫_{Q_n}(v)`$ by (5.8)). Let $`𝗐_n=\min\{\langle j\rangle:j\inℤ,\ a_j<2^{-0.99m_n}\}`$; so $`𝒜_n=\{j\inℤ_N:\langle j\rangle<𝗐_n\}`$. By (5.1) $`𝗐_n^M\ge2^{0.99(m_n-m_0)-3}`$, while $`K_{n+1}\le2^{(0.5005m_n+1)/M}`$. Hence

```math
K_{n+1}/𝗐_n\le2^{(m_0+4)/M},\qquad A^\kappa K_{n+1}/𝗐_n\le A^{\kappa/2}, \qquad(6.8)
```

because $`M\ge10^{15}`$.

**Lemma 6.3.** *Let $`(𝒮_n)`$ hold for $`B_n`$, let $`B_{n+1}\subset B_n`$ be a box of generation $`n+1`$ with centre $`c`$, and let $`k\inℤ^{ℤ_N}\setminus\{0\}`$, $`|k|\le K_{n+1}`$.*

*(a) $`|k\cdot\Omega^{(n)}(v)-k\cdot\Omega^{(n)}(v')|\le\frac14\chi_{n+1}`$ for $`v,v'\in B_{n+1}`$.*

*(b) If $`\mathrm{supp}\,k\subset\Lambda_n`$ and $`|k\cdot\Omega^{(n)}(c)|\ge\chi_{n+1}`$, then the function $`g_k=\sum_jk_j\partial_jh_n`$ satisfies the assumptions of Lemma 4.4(b) for the system $`𝔖_n(B_{n+1})`$ with $`Q=Q_n`$, $`D=(|b|+1)K_{n+1}`$, $`\chi=\frac12\chi_{n+1}`$. So $`(𝔲_n^+)^s[\![1/g_k]\!]_{n,1}\le4\chi_{n+1}^{-s}`$.*

*(c) If $`D(k)\neq0`$ and $`\mathrm{supp}\,k\cap𝒜_n=\emptyset`$, then $`|k\cdot\Omega^{(n)}(v)|\ge\frac12`$ for all $`v\in B_n`$.*

*Proof.* (a) By (6.6) and (6.2)

```math
\Bigl|\frac{d\Omega_j^{(n)}}{dv_i}\Bigr|=\Bigl|\sum_h\partial_h\partial_jh_n\,(𝐗_i+𝐗_*)J_h^{(n)}+\partial_m\partial_jh_n\Bigr|\le C(f). \qquad(6.9)
```

By (5.6) $`\sum_ib_{n+1,i}\le\sum_i\min(2^{-m_{n+1}},A\langle i\rangle^{-M})\le C2^{-m_{n+1}(1-1.1/M)}`$. So the difference is at most $`C(f)K_{n+1}2^{-m_{n+1}(1-1.1/M)}\le2^{-(1-2/M)m_{n+1}+C}`$, which is much smaller than $`\chi_{n+1}=2^{-(1-\mu/8)m_{n+1}}`$.

(b) The estimates of the derivatives on $`𝒫_{Q_n}(v)`$ follow from (6.6) (for $`j\in\Lambda_n`$; and for $`i\in S_n`$, where $`d_{hi}=\langle i\rangle`$ for all $`h\in\,\mathrm{supp}\,k\subset\Lambda_n`$) and (6.7). In the point $`(J(v),s,m)`$ of Lemma 4.4 the actions of the far modes are $`0`$, and $`|s_i|<p_{n,i}`$, $`|m-𝗆(v)|<𝔲_{n,*}`$, and $`|\partial_mg_k|\le A^\kappa K_{n+1}\le D`$ by (6.6). So the difference between $`g_k`$ at this point and $`k\cdot\Omega^{(n)}(v)`$ is at most

```math
D\Bigl(\sum_{j\in\Lambda_n^{\rm f}}2.1a_j+\sum_{i\in S_n}\frac{2p_{n,i}}{\langle i\rangle}+𝔲_{n,*}\Bigr)\le CD\,2^{-1.2m_n}\le\tfrac14\chi_{n+1},
```

as $`D\le C(f)2^{m_n/M}`$ and $`\chi_{n+1}\ge2^{-1.001m_n-1}`$. With (a) we get $`|g_k|\ge\frac12\chi_{n+1}`$ there. Finally $`\#\Lambda_n(e^2/Q_n)^s\le3Y_n\,e^{0.2}2^{-\frac s4\mu m_n}\le\frac12`$ and $`C\#\Lambda_n(𝔲_n^+D)^s\le CY_n2^{-0.119m_n}\le(\frac12\chi_{n+1})^s`$.

(c) By (6.6) $`|k\cdot\Omega^{(n)}(v)-D(k)|\le\sum_j|k_j|A^\kappa/\langle j\rangle\le K_{n+1}A^\kappa/𝗐_n\le\frac12`$, and $`D(k)`$ is an integer. ∎

*The decision.* Let $`𝒩(B_{n+1})`$ be the set of all $`k`$ which are strong at $`n`$, with $`|k|\le K_{n+1}`$ and $`|k\cdot\Omega^{(n)}(c(B_{n+1}))|\ge\chi_{n+1}`$. Let $`Y_{(n)}=\sum_{k\in𝒩(B_{n+1})}R_{n,k}`$, where $`R_{n,k}`$ is the sum of the monomials of $`R_n`$ with index $`k`$, and

```math
F_n=\sum_{k\in𝒩(B_{n+1})}\frac{R_{n,k}}{\mathrm i\,k\cdot\partial_Ih_n(I,m)},\qquad\text{so}\quad\{h_n,F_n\}=-Y_{(n)}. \qquad(6.10)
```

(For functions $`h(I)`$ and $`G`$ of index $`k`$ $`\{h,G\}=-\sum\partial_jh\,\partial_{\theta_j}G=-\mathrm i(k\cdot\partial_Ih)G`$.) $`F_n`$ is real, has only monomials with (2.2), and depends on the box $`B_{n+1}`$, but not on $`v\in B_{n+1}`$. By Lemma 4.4(a) and Lemma 6.3(b), if $`B_n`$ is good,

```math
[\![F_n]\!]_{n,\sigma_n}\le4\chi_{n+1}^{-s}r_n\le2^{-0.0724m_n}, \qquad(6.11)
```

since $`s(1-\frac\mu8)m_{n+1}\le0.10009m_n+1`$.

### 6.4 The new Hamiltonian

Let $`\varphi^t=\varphi_{F_n}^t`$, $`\Phi_n=\varphi^1`$. By (6.11) and Lemma 4.3(a) with $`\sigma=\sigma_n-4\delta_n`$, $`\delta=\delta_n`$, the flow is defined for $`|t|\le1`$ on $`D_{\sigma_n-3\delta_n}`$ with values in $`D_{\sigma_n-2\delta_n}`$, and this is a domain where $`h_n`$ is holomorphic (its points belong to $`𝒫_{Q_n}(v)`$, as $`e^2<Q_n`$). There

```math
h_n\circ\Phi_n=h_n+\int_0^1\{h_n,F_n\}\circ\varphi^t\,dt=h_n-Y_{(n)}-\int_0^1(Y_{(n)}\circ\varphi^t-Y_{(n)})\,dt.
```

Hence $`H_{n+1}=H_n\circ\Phi_n=h_n+(R_n-Y_{(n)})+W_n+E_n+\sum_{l>n}V_{(n)}^{(l)}\circ\Phi_n`$ with

```math
E_n=\bigl[(R_n+W_n)\circ\Phi_n-(R_n+W_n)\bigr]-\int_0^1\bigl(Y_{(n)}\circ\varphi^t-Y_{(n)}\bigr)dt .
```

By Lemma 4.3(a), (6.11), (6.4) and (5.2)

```math
[\![E_n]\!]_{n,\sigma_n-4\delta_n}\le C\delta_n^{-2}\,2^{-0.0724m_n}\bigl(2r_n+[\![W_n]\!]_{n,\sigma_n}\bigr)\le2^{-0.2448m_n}. \qquad(6.12)
```

Let $`e_n`$ be the part of $`E_n`$ with index $`0`$, $`h_{n+1}=h_n+e_n`$. This gives (6.3) for $`n+1`$.

*The terms $`V`$.* Let $`l>n`$ and $`V^{(l)}_{(n+1)}=V^{(l)}_{(n)}\circ\Phi_n`$. We consider $`F_n`$ and $`V_{(n)}^{(l)}`$ as series with respect to $`𝔖_{n,l}(B_{n+1})`$. (For $`\sigma\le1`$ the domain $`D_\sigma`$ of $`𝔖_{n,l}(B_{n+1})`$ is contained in the domain $`D_\sigma`$ of $`𝔖_n(B_{n+1})`$, because the units do not increase, and $`e^2`$ times the unit of a mode $`i\in\Lambda_l\setminus\Lambda_n`$ is less than $`p_{n,i}`$ by (ii) in Lemma 4.5. So the flow of $`F_n`$ is the same map in both systems.) By Lemma 5.2(a), (6.11) and (5.2) $`\langle F_n\rangle^\flat_{n,l,\sigma_n-\delta_n}\le2^{-0.0723m_n}`$, and Lemma 4.3(b) gives

```math
[\![V^{(l)}_{(n+1)}-V^{(l)}_{(n)}]\!]^\flat_{n,l,\sigma_n-4\delta_n}\le2^{-0.07m_n}[\![V_{(n)}^{(l)}]\!]^\flat_{n,l,\sigma_n}.
```

The indices of $`F_n`$ have their support in $`\Lambda_n\subset\Lambda_{l-1}`$; so for the indices of $`V^{(l)}_{(n+1)}`$ the components outside $`\Lambda_{l-1}`$ are the same as for those of $`V^{(l)}_{(n)}`$. If $`l>n+1`$, Lemma 5.2(b) gives (6.5) for $`n+1`$. If $`l=n+1`$, then by both statements in Lemma 5.2(b)

```math
[\![V_{(n+1)}^{(n+1)}]\!]_{n+1,\sigma_{n+1}}\le2\cdot2^{-0.239m_{n+1}}\le2^{-0.2385m_{n+1}}, \qquad(6.13)
```

and all indices of $`V_{(n+1)}^{(n+1)}`$ are different from $`0`$. (Lemma 5.2(b) and Lemma 5.1 need the estimate of $`J^{(n+1)}-J^{(n)}`$ on $`B_{n+1}`$; this is (6.1), which will be proved in Section 6.5 independently of the present arguments.)

*New strong and weak terms.* Let $`R_{n+1}`$ and $`W_{n+1}`$ be the strong and the weak part (at $`n+1`$) of

```math
(R_n-Y_{(n)})+W_n+(E_n-e_n)+V^{(n+1)}_{(n+1)},
```

written as a series with respect to $`𝔖_{n+1}(B_{n+1})`$. By (i), (ii) in Lemma 4.5 the domain $`D_{\sigma_{n+1}}`$ of $`𝔖_{n+1}(B_{n+1})`$ is contained in the domain $`D_{\sigma_{n+1}}`$ of $`𝔖_n(B_{n+1})`$. Lemma 5.1 shows that $`r_{n+1}<\infty`$. So the part "The Hamiltonian" of $`(𝒮_{n+1})`$, except for (6.4), is proved. We note that by definition

```math
R_{n+1}=(R_n-Y_{(n)})+\bigl[W_n+(E_n-e_n)+V_{(n+1)}^{(n+1)}\bigr]_{\text{strong at }n+1},\qquad W_{n+1}=\bigl[W_n+(E_n-e_n)+V_{(n+1)}^{(n+1)}\bigr]_{\text{weak at }n+1}. \qquad(6.14)
```

### 6.5 The given point

We use the polar system $`𝔖_n^{\rm a}(B_{n+1})`$ of Section 5.4, and write $`𝔲_h=𝔲_{n,h}^{\rm a}`$ for $`h\inℤ_N`$. By Lemma 5.3, (6.11) and (5.2) $`[\![F_n]\!]_{n,\sigma_n-\delta_n}^{\rm a}\le2^{-0.0723m_n}`$. By Lemma 4.3(a) the flow $`\varphi_{F_n}^{-1}`$ is $`T_w`$ with $`|w|^{\rm a}_{n,\sigma_n-3\delta_n}\le2^{-0.0722m_n}`$. For real $`\theta`$ and $`y=0`$ the point with these coordinates lies in $`D_0`$; so by uniqueness $`\Phi_n^{-1}(u^{(n)}(v))`$ is defined and has the coordinates $`y_h=w_h^y`$, $`\theta_h=\theta_h^{(n)}(v)+w_h^\theta`$ $`(h\in\Lambda_n)`$, where $`w`$ is evaluated at $`y=0`$, $`\theta_h=\theta_h^{(n)}(v)`$, $`s_i=J_i^{(n)}(v)`$, $`m=𝗆(v)`$. For $`i\in S_n`$ by (4.6) $`J_i^{(n+1)}=J_i^{(n)}`$ and $`\theta_i^{(n+1)}=\theta_i^{(n)}+w_i^\theta`$, $`w_i^\theta=-\int_0^1(\partial_{s_i}F_n)\circ\varphi^{-t}_{F_n}dt`$.

Let $`\varepsilon=2^{-0.72m_n}`$. For $`\iota=(i,j)`$ let $`\widetilde w=w+\varepsilon_2\partial_{s_j}w`$. In $`F_n^\iota\circ T_{\widetilde w}`$ the coefficient of $`\varepsilon_1`$ is $`(\partial_{s_i}F_n)\circ T_w`$, and the coefficient of $`\varepsilon_1\varepsilon_2`$ is $`\partial_{s_j}[(\partial_{s_i}F_n)\circ T_w]`$. The proof of Lemma 4.1 applies to $`\widetilde w`$, because omitting components makes the sums smaller. From the definition of $`|w|`$, and for $`w_i^\theta`$, $`i\in S_n`$, from (4.3) and Lemma 4.1 (for $`F_n^\iota\circ T_{\widetilde w}`$), we get on $`D_{\sigma_n-4\delta_n}`$, for $`h,l\in\Lambda_n`$, $`i,j\in S_n`$,

```math
\begin{aligned}𝔲_h\Bigl|\sum_{𝔪\ni l}w^\alpha_{h;𝔪}𝔪\Bigr|&\le\min(𝔲_h,𝔲_l)\,\varepsilon,&𝔲_h|w_h^\alpha|&\le𝔲_h\varepsilon,&𝔲_h|\partial_{s_i}w_h^\alpha|&\le\varepsilon/\langle i\rangle,\\|w_i^\theta|&\le\varepsilon/\langle i\rangle,&&&|\partial_{s_j}w_i^\theta|&\le\varepsilon/(𝔲^{\rm a-}_nd_{ij}),\end{aligned} \qquad(6.15)
```

where $`\alpha\in\{\theta,y\}`$ and $`𝔲_n^{\rm a-}`$ is the number $`𝔲^-`$ of $`𝔖_n^{\rm a}`$. (6.1) for $`n'=n`$ follows.

*Derivatives.* Let $`𝐗_i^{(0)}`$ be the vector with $`𝐗_iJ_h^{(0)}=\delta_{ih}`$, $`𝐗_i\theta_h^{(0)}=0`$, $`i\inℤ_N\cup\{*\}`$. Let $`𝐗_i^{(n+1)}=D\Phi_n^{-1}𝐗_i^{(n)}`$ for $`i\inℤ_N`$ and $`𝐗_*^{(n+1)}=D\Phi_n^{-1}𝐗_*^{(n)}+\partial_m\Phi_n^{-1}`$, in the coordinates $`(I,\theta)`$ and at the point $`u^{(n)}(v)`$, $`m=𝗆(v)`$. By the chain rule and $`\partial_{v_i}𝗆=1`$ we have $`\frac d{dv_i}=𝐗_i+𝐗_*`$. Let $`\Delta=D\Phi_n^{-1}-1`$, with the entries $`\Delta^{JJ}_{hl}=\partial J_h^{(n+1)}/\partial I_l-\delta_{hl}`$ etc. By (6.15) and Cauchy's estimates (radius $`\ge c\,\delta_n`$ in $`\theta_l`$, and $`𝔲_l`$ in $`I_l`$), with $`\varepsilon'=C\delta_n^{-1}\varepsilon`$:

* $`h,l\in\Lambda_n`$: $`|\Delta_{hl}^{JJ}|\le\varepsilon'`$, $`|\Delta_{hl}^{J\theta}|\le𝔲_l\varepsilon'`$, $`|\Delta_{hl}^{\theta J}|\le\varepsilon'/𝔲_h`$, $`|\Delta_{hl}^{\theta\theta}|\le\varepsilon'𝔲_l/𝔲_h`$;
* $`h\in\Lambda_n`$, $`l\in S_n`$: $`|\Delta_{hl}^{JJ}|\le\varepsilon'/\langle l\rangle`$, $`|\Delta_{hl}^{\theta J}|\le\varepsilon'/(𝔲_h\langle l\rangle)`$, and $`\Delta^{J\theta}_{hl}=\Delta_{hl}^{\theta\theta}=0`$;
* $`h\in S_n`$, $`l\in\Lambda_n`$: $`\Delta^{J\cdot}_{hl}=0`$, $`|\Delta_{hl}^{\theta J}|\le\varepsilon'/(𝔲_l\langle h\rangle)`$, $`|\Delta_{hl}^{\theta\theta}|\le\varepsilon'/\langle h\rangle`$;
* $`h,l\in S_n`$: $`\Delta_{hl}^{J\cdot}=\Delta_{hl}^{\theta\theta}=0`$, $`|\Delta_{hl}^{\theta J}|\le\varepsilon'/(𝔲_n^{\rm a-}d_{hl})`$;
* $`|\partial_mJ_h^{(n+1)}|\le𝔲_h\varepsilon'/𝔲_{n,*}\leq 2^{2gm_n}\varepsilon'`$ for $`h\in\Lambda_n`$, $`=0`$ for $`h\in S_n`$; $`|\partial_m\theta_h^{(n+1)}|\le\varepsilon'/𝔲_{n,*}\le2^{2gm_n}\varepsilon'/𝔲_h`$ (we use $`𝔲_h\le𝔲_n^+`$, which is true for all $`h\inℤ_N`$: for modes that are not close, $`a_h<2^{-(1.2+g)m_n}`$).

For $`l\in\Lambda_n`$, $`h\in S_n`$ we have $`𝔲_l\ge𝔲_h`$ and $`𝔲_n^{\rm a-}\ge𝔲_h\langle h\rangle/Y_n`$, because $`𝔲_l=\frac1{50}a_l`$ for far modes, $`𝔲_l\ge2^{-2.4m_n}`$ for close ones, and $`a_h\langle h\rangle\le AY_n^{1-M}`$. So the third and the fourth line imply $`|\Delta_{hl}^{\theta J}|\le Y_n\varepsilon'/(𝔲_h\langle l\rangle)`$ for $`h\in S_n`$, $`l\inℤ_N`$ (if $`h\ne l`$, $`d_{hl}\ge\langle l\rangle`$; if $`h=l`$, $`d_{hh}=1`$), and $`|\Delta_{hl}^{\theta\theta}|\le\varepsilon'𝔲_l/𝔲_h`$. As $`\langle l\rangle\le Y_n`$ for $`l\in\Lambda_n`$, we have in all cases

```math
|\Delta^{JJ}_{hl}|\le\frac{Y_n^3\varepsilon'}{\langle h\rangle^2\langle l\rangle},\quad|\Delta_{hl}^{J\theta}|\le\frac{Y_n^2\,𝔲_l\varepsilon'}{\langle h\rangle^2}𝟏_{l\in\Lambda_n},\quad|\Delta_{hl}^{\theta J}|\le\frac{Y_n\varepsilon'}{𝔲_h\langle l\rangle},\quad|\Delta_{hl}^{\theta\theta}|\le\frac{𝔲_l\varepsilon'}{𝔲_h}𝟏_{l\in\Lambda_n}.
```

Now let (6.2) hold for $`n`$; note $`\eta_n\le1`$. Then for $`i\inℤ_N\cup\{*\}`$

```math
\sum_l\frac{|𝐗_iJ_l^{(n)}|}{\langle l\rangle}\le\frac1{\langle i\rangle}+\sum_l\frac1{\langle l\rangle^3\langle i\rangle}\le\frac C{\langle i\rangle},\qquad\sum_{l\in\Lambda_n}𝔲_l|𝐗_i\theta_l^{(n)}|\le\frac{3Y_n}{\langle i\rangle},
```

and therefore $`|(\Delta𝐗_i^{(n)})^J_h|\le CY_n^4\varepsilon'/(\langle h\rangle^2\langle i\rangle)`$, $`|(\Delta𝐗_i^{(n)})^\theta_h|\le CY_n\varepsilon'/(𝔲_h\langle i\rangle)`$. The terms $`\partial_m\Phi_n^{-1}`$ for $`i=*`$ have the bounds $`Y_n^22^{2gm_n}\varepsilon'/\langle h\rangle^2`$ and $`2^{2gm_n}\varepsilon'/𝔲_h`$. Since $`CY_n^42^{2gm_n}\varepsilon'\le2^{-0.7m_n}`$ and $`𝔲_{n+1,h}^{\rm a}\le𝔲_{n,h}^{\rm a}`$, (6.2) holds for $`n+1`$. This completes the proof of Proposition 6.1. ∎

*Remark (the angle $`\theta_*`$).* $`\Phi_n`$ adds to $`\theta_*`$ the function $`\int_0^1(\partial_mF_n)\circ\varphi^tdt`$, which for $`m=𝗆(v)`$ is bounded by $`C𝔲_n^+\varepsilon/𝔲_{n,*}\le2^{-0.7m_n}`$ on the real points with $`|y_h|\le1`$ $`(h\in\Lambda_n)`$ of $`𝔖_n^{\rm a}(B_{n+1})`$, with the same bound for the derivatives with respect to the angles.

## 7. The probability of small divisors

In this section $`B_n`$ is a box of generation $`n`$ for which $`(𝒮_n)`$ holds, and $`v`$ is uniformly distributed in $`B_n`$. Let also $`\Omega_*^{(n)}(v)=\partial_mh_n(J^{(n)}(v),𝗆(v))`$.

**Lemma 7.1.** *Let $`m_0\ge m_*(f,M)`$, $`k\inℤ^{ℤ_N}`$, $`\sum_jk_j=0`$, $`\mathrm{supp}\,k\cap𝒜_n\ne\emptyset`$, $`|k|\le K_{n+1}`$. Then for all* $`\chi>0`$

```math
ℙ\bigl(|k\cdot\Omega^{(n)}(v)|\le\chi\ \big|\ v\in B_n\bigr)\le\frac{16}{|b|}\,2^{m_n}\chi .
```

*Proof.* Let $`i`$ be a mode in $`\mathrm{supp}\,k\cap𝒜_n`$ for which $`|k_i|\langle i\rangle^{1/2}`$ is maximal. So $`|k_j|\le|k_i|(\langle i\rangle/\langle j\rangle)^{1/2}`$ for $`j\in𝒜_n`$, and for every mode $`i'`$

```math
\sum_{j\in𝒜_n\setminus\{i'\}}\frac{|k_j|}{d_{i'j}}\le\sum_j\frac{|k_i|\langle i\rangle^{1/2}}{\langle j\rangle^{1/2}\max(\langle i'\rangle,\langle j\rangle)}\le C|k_i|\Bigl(\frac{\langle i\rangle}{\langle i'\rangle}\Bigr)^{1/2},\quad\sum_{j\in𝒜_n}\frac{|k_j|}{\langle j\rangle}\le C|k_i|\langle i\rangle^{1/2},\quad\sum_{j\notin𝒜_n}\frac{|k_j|}{\langle j\rangle}\le\frac{K_{n+1}}{𝗐_n}. \qquad(7.1)
```

*Choice of a direction.* (1) Let $`𝒜_n\neℤ_N`$ and $`𝗐_n\ge32K_{n+1}`$. Then $`N\ge𝗐_n`$, and more than $`K_{n+1}`$ modes $`j`$ satisfy $`\frac12𝗐_n\le\langle j\rangle<𝗐_n`$; all of them are active. So there is $`i'\in𝒜_n`$ with $`k_{i'}=0`$, $`\langle i'\rangle\ge\frac12\langle i\rangle`$.

(2) Let $`𝒜_n=ℤ_N`$. We claim that there is $`i'\inℤ_N\setminus\{i\}`$ with $`\langle i'\rangle\ge\frac1{100}\langle i\rangle`$ and [$`k_ik_{i'}\le0`$ or $`|k_{i'}|\le\frac12|k_i|`$]. Assume the contrary, and let $`k_i>0`$. Then $`k_j>\frac12k_i`$ for all $`j`$ with $`\langle j\rangle\ge\frac1{100}\langle i\rangle`$. If $`\langle i\rangle\le100`$, these are all modes, and $`\sum k_j>0`$, a contradiction. If $`\langle i\rangle>100`$, there are at least $`1.96\langle i\rangle`$ modes with $`\frac1{100}\langle i\rangle\le\langle j\rangle\le\langle i\rangle`$, and so $`\sum_{\langle j\rangle\ge\langle i\rangle/100}k_j\ge0.98k_i\langle i\rangle`$, while

```math
\sum_{\langle j\rangle<\langle i\rangle/100}|k_j|\le k_i\langle i\rangle^{1/2}\bigl(3+4(\langle i\rangle/100)^{1/2}\bigr)\le0.7\,k_i\langle i\rangle,
```

again a contradiction to $`\sum k_j=0`$.

In the cases (1), (2) let $`\partial_\sharp=\frac d{dv_i}-\frac d{dv_{i'}}`$. Note that $`|k_i-k_{i'}|\ge\frac12|k_i|\ge\frac12`$ and $`|k_{i'}|\le|k_i-k_{i'}|`$.

(3) Let $`𝒜_n\neℤ_N`$ and $`𝗐_n<32K_{n+1}`$. By the inequalities before (6.8) $`0.99(m_n-m_0)-3\le0.5005m_n+1+5M`$, so $`m_n\le2.03m_0+11M`$ and $`K_{n+1}\le2^{1.02m_0/M+7}`$; hence $`A^\kappa K_{n+1}\le A^{\kappa/2}`$. In this case let $`\partial_\sharp=\frac d{dv_i}`$.

*The derivative.* By (6.6) $`\sum_h|\partial_h\partial_jh_n|\langle h\rangle^{-2}\le C(f)\langle j\rangle^{-1}`$. In the cases (1), (2) the parts $`𝐗_*`$ and $`\partial_m`$ of the derivatives cancel, and (6.2), (6.6) give

```math
\begin{aligned}\partial_\sharp(k\cdot\Omega^{(n)})&=\sum_{j,h}k_j\,\partial_h\partial_jh_n\,(𝐗_i-𝐗_{i'})J_h^{(n)}\\&=-b(k_i-k_{i'})+O\Bigl(A^\kappa\sum_j|k_j|\Bigl(\frac1{d_{ij}}+\frac1{d_{i'j}}\Bigr)+C(f)\,\eta_n\Bigl(\frac1{\langle i\rangle}+\frac1{\langle i'\rangle}\Bigr)\sum_j\frac{|k_j|}{\langle j\rangle}\Bigr).\end{aligned}
```

By (7.1), (6.8), $`\langle i'\rangle\ge\frac1{100}\langle i\rangle`$ and $`\eta_n\le2\cdot2^{-0.7m_0}\le A^\kappa`$ the error is at most $`C(f)A^{\kappa}(|k_i|+|k_{i'}|+K_{n+1}/𝗐_n)\le C(f)A^{\kappa/2}|k_i-k_{i'}|`$. In the case (3)

```math
\partial_\sharp(k\cdot\Omega^{(n)})=\sum_jk_j\Bigl(\sum_h\partial_h\partial_jh_n\,(𝐗_i+𝐗_*)J_h^{(n)}+\partial_m\partial_jh_n\Bigr)=-bk_i+O\bigl(C(f)A^\kappa K_{n+1}\bigr).
```

So $`|\partial_\sharp(k\cdot\Omega^{(n)})|\ge\frac14|b|`$ on $`B_n`$ in all cases, if $`m_0`$ is large.

*The measure.* On every line in the direction of $`\partial_\sharp`$ the function $`k\cdot\Omega^{(n)}`$ is monotone in $`B_n`$, and $`\{|k\cdot\Omega^{(n)}|\le\chi\}`$ is an interval of length at most $`8\chi/|b|`$ (length measured by $`v_i`$). By (5.6) $`b_{n,i},b_{n,i'}\ge\frac122^{-m_n}`$, as $`i,i'`$ are active. In case (3) the conditional probability is at most $`\frac{8\chi}{|b|}\cdot\frac1{2b_{n,i}}\le\frac8{|b|}2^{m_n}\chi`$. In the cases (1), (2) we use the coordinates $`v_i`$ and $`v_i+v_{i'}`$; the second one varies in an interval of length $`2b_{n,i}+2b_{n,i'}`$. So the conditional probability is at most $`\frac{8\chi}{|b|}\cdot\frac{2b_{n,i}+2b_{n,i'}}{4b_{n,i}b_{n,i'}}\le\frac{16}{|b|}2^{m_n}\chi`$. ∎

For the frequencies of the solutions in the original variables we shall need a variant without the assumption $`\sum k_j=0`$.

**Lemma 7.2.** *Let $`m_0\ge m_*(f,M)`$, $`k\inℤ^{ℤ_N}\setminus\{0\}`$, $`\mathrm{supp}\,k\subset𝒜_n`$, and assume that there is $`i'\in𝒜_n\setminus\,\mathrm{supp}\,k`$ with $`\langle i'\rangle\ge\max_{j\in\,\mathrm{supp}\,k}\langle j\rangle`$. Then for all* $`\chi>0`$

```math
ℙ\Bigl(\Bigl|\sum_jk_j\bigl(\Omega_j^{(n)}(v)+\Omega_*^{(n)}(v)\bigr)\Bigr|\le\chi\ \Big|\ v\in B_n\Bigr)\le\frac{16}{|b|}2^{m_n}\chi.
```

*Proof.* Let $`i`$ be as in the last proof, $`p=\sum_jk_j`$, and $`G=k\cdot\Omega^{(n)}+p\,\Omega_*^{(n)}`$. By (7.1) $`\sum_j|k_j|/\langle j\rangle\le C|k_i|\langle i\rangle^{1/2}`$ and $`\sum_j|k_j|(d_{ij}^{-1}+d_{i'j}^{-1})\le C|k_i|`$.

*Case 1: $`|p|\le A^{\kappa/2}|k_i|\langle i\rangle^{1/2}`$.* Let $`\partial_\sharp=\frac d{dv_i}-\frac d{dv_{i'}}`$. As above $`\partial_\sharp(k\cdot\Omega^{(n)})=-bk_i+O(C(f)A^\kappa|k_i|)`$. Moreover by (6.6), (6.2) $`|\partial_\sharp\Omega_*^{(n)}|=|\sum_h\partial_m\partial_hh_n(𝐗_i-𝐗_{i'})J_h^{(n)}|\le CA^\kappa/\langle i\rangle`$, and $`|p|A^\kappa/\langle i\rangle\le A^\kappa|k_i|`$. So $`|\partial_\sharp G|\ge\frac12|b|`$.

*Case 2: $`|p|>A^{\kappa/2}|k_i|\langle i\rangle^{1/2}`$.* Let $`\partial_\sharp=\frac d{dv_{i'}}`$. By (6.6), (6.2)

```math
|\partial_\sharp(k\cdot\Omega^{(n)})|\le C(f)A^\kappa\sum_j\frac{|k_j|}{\langle j\rangle}\le C(f)A^\kappa|k_i|\langle i\rangle^{1/2}\le C(f)A^{\kappa/2}|p|,
```

since $`k_{i'}=0`$, $`d_{i'j}\ge\langle j\rangle`$, and $`\eta_n\le A^\kappa`$. On the other hand $`\partial_\sharp\Omega_*^{(n)}=\partial_m^2h_n+\sum_h\partial_m\partial_hh_n(𝐗_{i'}+𝐗_*)J_h^{(n)}=2b+O(CA^\kappa)`$. So $`|\partial_\sharp G|\ge|b||p|\ge|b|`$.

The measure is estimated as in the last proof. ∎

*Remark.* The assumption $`\langle i'\rangle\ge\max\langle j\rangle`$ in Lemma 7.2 can be dropped (`AUDIT-NLS-CIRCLE-3.md`, Section 3.3). We do not need this.

## 8. The weak terms and the good set

### 8.1 A piece of an old generation in the system $`𝔖_n`$

**Lemma 8.1.** *Let $`m_0\ge m_*(f,M)`$, $`0\le n'<n`$, and let (6.1) hold on the box $`B_n`$. Let $`𝖯`$ be a series with respect to $`𝔖_{n'}(B_n)`$, whose monomials satisfy (2.2), with $`[\![𝖯]\!]_{n',\sigma+\delta}\le2^{-0.2385m_{n'}}`$, $`0\le\sigma<\sigma+\delta\le1`$, $`\delta\ge\delta_{n'}`$. Let $`𝖯_w`$ be the sum of those monomials of $`𝖯`$ whose index is weak at $`n-1`$. Then $`[\![𝖯_w]\!]_{n,\sigma}\le2^{-0.1753m_n}`$.*

*Proof.* Let $`x=m_n`$, $`x^-=m_{n-1}`$, $`x'=m_{n'}`$; so $`x'\le x^-`$ and $`x^-\ge0.999x-1`$. Let

```math
G=\max(0,\,0.495x^--0.6x').
```

We change directly from $`𝔖_{n'}(B_n)`$ to $`𝔖_n(B_n)`$ and follow the proof of Lemma 4.5. Its assumptions (i), (ii) (with $`\widetilde\sigma=\sigma`$) are verified as in the proof of Lemma 5.1, since $`|J_j^{(n)}-J_j^{(n')}|\le2\cdot2^{-0.7x'}𝔲_{n',j}`$ for $`j\in\Lambda_{n'}^{\rm c}`$ by (6.1), and by (5.5). Let $`𝔪`$ be a monomial of $`𝖯_w`$, $`k`$ its index, $`r=|𝔪|`$, $`A=\mathrm{supp}\,𝔪\subset\Lambda_{n'}`$, $`\varrho_j=𝔲_{n,j}/𝔲_{n',j}`$ for $`j\in\Lambda_{n'}`$.

*The $`k`$-letters.* For every $`j\in\,\mathrm{supp}\,k`$ the monomial contains at least $`|k_j|`$ letters $`e^{\pm\mathrm i\theta_j}`$, respectively $`z_j`$ or $`\bar z_j`$. We choose $`|k_j|`$ of them for every $`j`$ and call them $`k`$-letters; there are $`|k|\ge6`$ of them. For a $`k`$-letter $`𝔵`$ of the mode $`j`$ let $`\alpha(𝔵)`$ be the number such that the sum in (i) of Lemma 4.5 is at most $`\alpha(𝔵)^se^{s\sigma}`$. By (4.8) we can take $`\alpha=1`$ if $`j\in\Lambda_{n'}^{\rm c}`$, $`\alpha=\varrho_j^{1/2}`$ if $`j\in\Lambda_{n'}^{\rm f}\cap\Lambda_n^{\rm f}`$, and $`\alpha=C(a_j/𝔲_{n',j})^{1/2}`$ if $`j\in\Lambda_{n'}^{\rm f}\cap\Lambda_n^{\rm c}`$. In all cases

```math
\alpha(𝔵)\le C\,2^{-G+10^{-4}x}. \qquad(8.1)
```

In fact $`a_j<2^{-0.99x^-}`$, because $`j\notin𝒜_{n-1}`$. In the first case $`a_j\ge2^{-(1.2+g)x'}\langle j\rangle^{-q}\ge2^{-(1.2+g+2\cdot10^{-7})x'}`$ by (5.3), so $`0.495x^--0.6x'\le10^{-4}x'`$ and $`G\le10^{-4}x`$. In the second case $`\varrho_j\le2^{-1.2(x-x')}`$ and $`0.6(x-x')\ge G`$. In the third case $`a_j\le𝔲_{n',j}`$, and $`𝔲_{n',j}\ge2^{-1.2x'}\langle j\rangle^{-q}\ge2^{-1.2x'-2\cdot10^{-7}x}`$ by (5.3) (for $`\Lambda_n^{\rm c}`$).

*The weights.* Let $`\widetilde{𝔪}`$ be one of the monomials which arise from $`𝔪`$, $`\widetilde A`$ its support. For $`e\ne\emptyset`$ the weights do not decrease, and we have the gain (8.1) for six letters. Let $`e=\emptyset`$, and let $`h\in\widetilde A`$ be a mode with minimal unit, $`𝔲_n(\widetilde A)=𝔲_{n,h}`$.

(1) *$`h\notin\Lambda_{n'}`$.* As in the proof of Lemma 4.5 the factor $`𝔲_{n,h}`$ cancels, if we use the bound of $`\partial_{s_h}𝖯_{𝔪}`$. So nothing is lost, and we have the gain for six letters.

(2) *$`h\in\Lambda_{n'}\setminus\,\mathrm{supp}\,k`$.* The letters of the mode $`h`$ in $`𝔪`$ form a power of $`y_h`$ or of $`z_h\bar z_h`$, and $`y_h=\alpha+\varrho_h\widetilde y_h`$, $`z_h\bar z_h=\varrho_h\widetilde z_h\widetilde{\bar z}_h`$ or $`z_h\bar z_h=J_h^{(n)}/𝔲_{n',h}+\varrho_h\widetilde y_h`$. Since $`\widetilde{𝔪}`$ contains a letter of the mode $`h`$, there is a factor $`\varrho_h`$ (up to $`Cr`$), which compensates $`𝔲_{n,h}^{-1}=\varrho_h^{-1}𝔲_{n',h}^{-1}\le\varrho_h^{-1}𝔲_{n'}(A)^{-1}`$. Again we have the gain for six letters.

(3) *$`h\in\,\mathrm{supp}\,k\cap\Lambda_n^{\rm c}`$.* By (5.3) $`𝔲_{n,h}^{-1}\le2^{1.20021x}`$, while $`𝔲_{n'}(A)^{-1}\ge(𝔲_{n'}^+)^{-1}=2^{1.2x'}`$. So we lose at most $`2^{1.20021x-1.2x'}`$, and have the gain for six letters.

(4) *$`h\in\,\mathrm{supp}\,k\cap\Lambda_n^{\rm f}`$.* Then $`h\in\Lambda_{n'}^{\rm f}`$. If $`|k_h|\ge2`$, two $`k`$-letters of the mode $`h`$ give $`\varrho_h`$, which compensates the loss, and there are four other $`k`$-letters. Let $`|k_h|=1`$. By $`\sum_jjk_j=0`$ there is $`h'\in\,\mathrm{supp}\,k\setminus\{h\}`$ with $`\langle h'\rangle\ge\langle h\rangle/r`$. If $`h'\in\Lambda_n^{\rm f}`$, then $`\varrho_{h'}\le r^q\varrho_h`$; this follows from the properties of the function $`\log_2(u_{n'}(w)/u_n(w))`$, which was considered in the proof of Lemma 5.2 (it is nondecreasing, and its derivative with respect to $`\log_2w`$ is at most $`q`$). So the $`k`$-letters of the modes $`h,h'`$ give at most $`(\varrho_h\varrho_{h'})^{1/2}\le r^{q/2}\varrho_h`$, and there are at least four other $`k`$-letters. If $`h'\in\Lambda_n^{\rm c}`$, then $`\langle h\rangle^q\le r^q\langle h'\rangle^q\le r^q2^{2\cdot10^{-7}x}`$, $`𝔲_{n,h}^{-1}\le2^{1.2x}\langle h\rangle^q\le r^q2^{1.20001x}`$, and we have the same situation as in (3) with the additional factor $`r^q`$.

*Conclusion.* The coefficients of $`𝖯`$, divided by their weights, are at most $`2^{-2.385x'}`$. So the coefficients of the new monomials, divided by their weights, are at most $`C(q)r^{q}`$ times

```math
2^{-2.385x'-4G+0.0006x}\quad\text{or}\quad2^{-2.385x'+1.20021x-1.2x'-6G+0.0006x}.
```

If $`x'\le0.825x^-`$, then $`G=0.495x^--0.6x'`$, $`-2.385x'-4G=-1.98x^-+0.015x'`$ and $`-3.585x'-6G=-2.97x^-+0.015x'`$. If $`x'>0.825x^-`$, then $`-2.385x'\le-1.9676x^-`$ and $`-3.585x'\le-2.9576x^-`$. So in both cases

```math
-2.385x'-4G\le-1.9676x^-,\qquad-3.585x'-6G\le-2.9576x^- ,
```

and the two numbers above are at most $`2^{-1.965x+2}`$ and $`2^{1.20081x-2.95464x+3}=2^{-1.75383x+3}`$. In terms of the quasi-norms (sums of $`s`$-th powers, the factor $`1+\#(\Lambda_n\setminus\Lambda_{n'})\le4Y_n`$ from the sum in case (1), and $`r^{C(q)}\le(C(q)/\delta)^{C(q)}e^{s\delta r}`$) we obtain $`[\![𝖯_w]\!]_{n,\sigma}\le(C(q)/\delta)^{C(q)}Y_n\,2^{-0.175383x}\le2^{-0.1753x}`$ by (5.2). ∎

### 8.2 Proof of (6.4) and the new strong terms

Let $`(𝒮_n)`$ hold for the good box $`B_n`$, and let $`B_{n+1}\subset B_n`$. Let $`E'_{n'}=E_{n'}-e_{n'}`$ $`(0\le n'\le n)`$ and $`𝖵_{n'}=V^{(n')}_{(n')}`$ $`(1\le n'\le n+1)`$. $`E'_{n'}`$ is a series with respect to $`𝔖_{n'}(B_{n'+1})`$ with $`[\![E'_{n'}]\!]_{n',\sigma_{n'}-4\delta_{n'}}\le2^{-0.2448m_{n'}}`$ by (6.12), and $`𝖵_{n'}`$ is a series with respect to $`𝔖_{n'}(B_{n'})`$ with $`[\![𝖵_{n'}]\!]_{n',\sigma_{n'}}\le2^{-0.2385m_{n'}}`$ by (6.13). By (6.14), and since weak indices at $`n+1`$ are weak at all generations $`\le n+1`$ (at which their support is contained in the set of dynamic modes),

```math
W_{n+1}=\Bigl[𝖯_0+\sum_{n'\le n}E'_{n'}+\sum_{1\le n'\le n+1}𝖵_{n'}\Bigr]_{\text{weak at }n+1},\qquad W_n=\Bigl[𝖯_0+\sum_{n'< n}E'_{n'}+\sum_{1\le n'\le n}𝖵_{n'}\Bigr]_{\text{weak at }n}.
```

We apply Lemma 8.1 with $`n+1`$ in place of $`n`$ to $`E'_{n'}`$, $`n'\le n`$, and to $`𝖵_{n'}`$, $`1\le n'\le n`$, with $`\sigma=\sigma_{n+1}`$; here $`\sigma_{n'}-4\delta_{n'}-\sigma_{n+1}\ge28\delta_{n'}`$. For $`𝖯_0`$ we use Lemma 5.5(b). Hence the norms in $`𝔖_{n+1}`$, at $`\sigma_{n+1}`$, of $`W_{n+1}`$ and of the part $`[W_n]_{\text{strong at }n+1}`$ (whose monomials are weak at $`n`$) are at most $`2^{-0.1765m_{n+1}}+(2n+1)2^{-0.1753m_{n+1}}+2^{-0.2385m_{n+1}}\le2^{-0.1752m_{n+1}-1}`$. This proves (6.4) for $`n+1`$; for $`n=0`$ (6.4) follows from Lemma 5.5(a). *So Proposition 6.1 holds including (6.4): if $`(𝒮_n)`$ holds for a good box $`B_n`$, then $`(𝒮_{n+1})`$ holds for all boxes $`B_{n+1}\subset B_n`$.*

Moreover $`[\![E_n']\!]_{n+1,\sigma_{n+1}}\le2^{0.28\Delta_n-0.2448m_n}\le2^{-0.2m_{n+1}}`$ by Lemma 5.1. Therefore

```math
\bigl[\!\bigl[\,[W_n+E'_n+𝖵_{n+1}]_{\text{strong at }n+1}\bigr]\!\bigr]_{n+1,\sigma_{n+1}}\le2^{-0.1752m_{n+1}}. \qquad(8.2)
```

### 8.3 The good set

Let $`𝒢_n\subset𝒱`$ be the set of all $`v`$ (outside the boundaries of the boxes) such that $`B_0(v),\dots,B_n(v)`$ are good; more precisely: $`B_0(v)`$ is good, so that $`(𝒮_1)`$ holds for $`B_1(v)`$; this box is good, and so on. $`𝒢_n`$ is a union of boxes of generation $`n`$. For $`v\in𝒢_{n-1}`$ the number $`r_n=r_n(B_n(v))`$ is defined. Let $`𝒢=\bigcap_n𝒢_n`$.

**Proposition 8.2.** *Let $`m_0\ge m_*(f,M)`$. For all angles $`\vartheta\in𝕋^{ℤ_N}`$ and all* $`n\ge1`$

```math
ℙ(𝒢_{n-1}\setminus𝒢_n)\le2\cdot2^{-0.0027m_n},\qquadℙ(𝒱\setminus𝒢)\le A^{0.002}.
```

*Proof.* Let $`B_n`$ be a box of generation $`n`$ in $`𝒢_n`$, and $`v\in B_n`$. For the first term in (6.14) we have to consider the indices $`k`$ with $`|k|>K_{n+1}`$, and the *resonant* ones, $`|k|\le K_{n+1}`$, $`|k\cdot\Omega^{(n)}(c)|<\chi_{n+1}`$, $`c=c(B_{n+1}(v))`$. A monomial of index $`k`$ has degree $`\ge|k|`$. By Lemma 5.1 and (8.2)

```math
r_{n+1}\le2^{0.28\Delta_n}\Bigl(e^{-32s\delta_nK_{n+1}}r_n+\sum_{k\text{ resonant}}[\![R_{n,k}]\!]_{n,\sigma_n}\Bigr)+2^{-0.1752m_{n+1}}.
```

The quasi-norms $`[\![R_{n,k}]\!]_{n,\sigma_n}`$, whose sum is $`r_n`$, are formed in $`𝔖_n(B_n)`$ (with the supremum over all $`v\in B_n`$); so they are the same for all $`v\in B_n`$. By Lemma 6.3(c) an index which is strong at $`n`$ can be resonant only if $`\mathrm{supp}\,k\cap𝒜_n\ne\emptyset`$; then by Lemma 6.3(a) $`|k\cdot\Omega^{(n)}(v)|\le2\chi_{n+1}`$, and by Lemma 7.1 the conditional probability of this, given $`B_n`$, is at most $`\frac{32}{|b|}2^{m_n}\chi_{n+1}`$. Because of $`\mu m_n\le\Delta_n`$ we have $`m_n-(1-\frac\mu8)m_{n+1}\le-\Delta_n+\frac18(1+\mu)\Delta_n`$, and $`\delta_nK_{n+1}\ge m_{n+1}`$ for $`m_0`$ large. Hence

```math
𝔼\bigl[r_{n+1}\,\big|\,B_n\bigr]\le2^{-0.59\Delta_n}r_n+2^{-0.1752m_{n+1}}.
```

So $`x_n:=𝔼[𝟏_{𝒢_{n-1}}r_n]`$ ($`𝒢_{-1}:=𝒱`$) satisfies $`x_{n+1}\le2^{-0.59\Delta_n}x_n+2^{-0.1752m_{n+1}}`$, $`x_0\le2^{-0.1769m_0}`$, and by induction $`x_n\le2\cdot2^{-0.1752m_n}`$, since $`2^{-0.59\Delta_n}\cdot2\cdot2^{-0.1752m_n}\le2^{-0.1752m_{n+1}}`$. By Chebyshev's inequality $`ℙ(𝒢_{n-1}\setminus𝒢_n)\le2^{0.1725m_n}x_n`$. As $`m_n\ge(1+n\mu)m_0`$, the sum over $`n\ge1`$ is at most $`4\cdot2^{-0.0027m_0}\le A^{0.002}`$; note that $`𝒢_0=𝒱`$ up to a null set. ∎

**Lemma 8.3.** *The set $`𝔅_n=\{(v,\vartheta):v\in𝒢_{n-1}\setminus𝒢_n\text{ for the angles }\vartheta\}\subset𝒱\times𝕋^{ℤ_N}`$ is (up to a null set) a Borel set, which depends only on the coordinates $`v_j,\vartheta_j`$ with $`\langle j\rangle\le Y_n`$.*

*Proof.* In a direction $`j`$ with $`\frac12a_j\le2^{-m_{n'}}`$ there is only one interval of generation $`n'`$. So the box $`B_n(v)`$ and all boxes $`B_{n'}(v)`$, $`n'<n`$, are determined by the $`v_j`$ with $`\langle j\rangle\le2^{m_n/M}\le Y_n`$. The function $`F_{n'}`$ of $`(u;m)`$ is determined by $`H_0`$ and by the sets $`𝒩(B_{n''+1})`$, $`n''\le n'`$. These sets are determined by the numbers $`k\cdot\Omega^{(n'')}(c)`$, where $`c`$ is the centre of $`B_{n''+1}`$, i.e. by $`J^{(n'')}(c)`$; by (4.6) this point depends on $`\vartheta_j`$, $`j\in\Lambda_{n''-1}`$, only ($`\Lambda_{-1}:=\emptyset`$). In the same way $`r_n(B_n)`$ depends on $`B_n`$ and $`\vartheta_j`$, $`j\in\Lambda_{n-1}`$, only. Now fix the boxes $`B_0\supset\dots\supset B_n`$ and one of the finitely many possible choices $`𝒩_0,\dots,𝒩_{n-1}`$ of the sets $`𝒩(B_{n'+1})`$, $`n'<n`$. Let $`𝐓_0=𝕋^{ℤ_N}`$, and for $`n'<n`$ let $`𝐓_{n'+1}`$ be the set of the $`\vartheta\in𝐓_{n'}`$ for which $`B_{n'}`$ is good and $`𝒩(B_{n'+1})=𝒩_{n'}`$. On $`𝐓_{n'}`$ the point $`u^{(n')}(v)`$, the numbers $`k\cdot\Omega^{(n')}(c)`$ and the coefficients of $`R_{n'}`$ are continuous functions of $`\vartheta`$, and $`r_{n'}`$ is a supremum of sums of such functions with values in $`[0,\infty)`$, i.e. a lower semicontinuous function. (On $`𝐓_{n'}`$ all choices are fixed, and by the recursion of Section 6 and Lemmas 4.1–4.5 the coefficients in $`𝔖_{n'}`$ are uniformly convergent series of products of earlier coefficients and of the functions $`J^{(i)}(v)`$, $`i\le n'`$; so they are continuous in $`\vartheta`$ by induction.) So $`𝐓_{n'+1}`$ is a Borel set, and $`𝔅_n`$ is a finite union of Borel sets. ∎

---

Next part: [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-5.md) (Sections 9 to 13).
