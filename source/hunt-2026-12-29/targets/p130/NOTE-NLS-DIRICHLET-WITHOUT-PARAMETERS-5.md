*Part 5 of 7 of the note on the nonlinear Schrödinger equation with Dirichlet boundary conditions (Section 6). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.md), contains the theorem, the conventions, the table of contents and the information on the audits.*

## 6. One step

Let $`\gamma=\frac1{25}`$. "$`m_0`$ large" may from now on also depend on the constants of the previous sections. We write $`\partial_j=\partial_{I_j}`$ $`(j\inℕ_N)`$ for functions of the actions; for spectators $`I_i=s_i`$. Recall that $`\partial_\kappa=(\kappa\cdot z)^{-1}\sum_j\kappa_j\partial_j`$ for quadruples $`\kappa`$.

### 6.1 Neutral, weak and strong terms, the inductive statement

*Definition.* Let $`𝗄\inℤ^{\Lambda_n}`$ satisfy (2.5), and let $`\kappa=\kappa(𝗄)`$ be its folded index. $`𝗄`$ is called *neutral* if $`\kappa=0`$; *weak at* $`n`$ if $`\kappa\ne0`$, $`D=\sum j^2\kappa_j=0`$, $`\mathrm{supp}\,\kappa\cap𝒜_n=\emptyset`$, and [$`|\kappa|\ge6`$ or $`n<n_2`$]; and *strong at* $`n`$ in all other cases. If $`𝗄`$ is strong at $`n`$, then it is strong at $`n+1`$. If $`𝗄`$ is weak, then $`|\kappa|\ge4`$, and if $`|\kappa|=4`$, then $`\kappa`$ is a quadruple. These properties depend only on $`\kappa`$, so they are invariant under $`𝖲`$.

*Convention.* A series with respect to $`𝔖_n(B)`$ has coefficients depending on $`v\in B`$, because the actions of the close modes are expanded at $`J_j^{(n)}(v)`$. All series below are the expansions of *one* holomorphic function of $`(u;m)`$, which does not depend on $`v\in B`$, and which is real if $`\bar u`$ is the complex conjugate of $`u`$ and $`m`$ is real. All their monomials satisfy (2.5) (except for $`V^{(l)*}`$ in Lemma 5.6(d) and its transforms in the proof of Lemma 6.2, where (2.5) is not needed), and the functions are invariant under $`𝖲`$. If $`G`$ is a series all of whose monomials are neutral, then its value at an odd point depends only on the actions $`(I_j)_{j\ge1}`$ and on $`m`$; we denote this function of $`(I,m)`$ by $`\langle\!\langle G\rangle\!\rangle`$.

*Statement* $`(𝒮_n)`$ for a box $`B_n`$ of generation $`n`$, contained in boxes $`B_{n-1}\subset\dots\subset B_0`$ of the generations $`n-1,\dots,0`$. The statements $`(𝒮_{n'})`$ hold for the boxes $`B_{n'}`$ $`(n'<n)`$, and these boxes are good (see the definition below), $`F_{n'}`$ $`(n'<n)`$ is the function (6.12) for the pair $`B_{n'}\supset B_{n'+1}`$, $`\Phi_{n'}=\varphi^1_{F_{n'}}`$, the estimates (6.13), (6.14) and the formulas (6.15) hold for these $`n'`$, and the following is true.

*(The given point.)* For $`v\in B_n`$ and $`m=𝗆(v)`$ the points $`u^{(n'+1)}(v)=\Phi_{n'}^{-1}(u^{(n')}(v))`$, $`n'<n`$, are defined, where $`u^{(0)}`$ is the point of Section 5.3. They are odd. For $`1\le h\le N`$

```math
|J_h^{(n'+1)}(v)-J_h^{(n')}(v)|\le2^{-0.3m_{n'}}\,𝔲^{\rm a}_{n',h},\qquad|\theta_h^{(n'+1)}(v)-\theta_h^{(n')}(v)|\le2^{-0.3m_{n'}}\qquad(n'< n). \qquad(6.1)
```

*(Its derivatives.)* The derivatives with respect to $`v`$, including the dependence via $`m=𝗆(v)`$, are $`\frac{d}{dv_i}=𝐗_i+𝐗_*`$ on $`I_h^{(n)}:=2J_h^{(n)},\theta_h^{(n)}`$ (the vectors $`𝐗_i=𝐗_i^{(n)}`$, $`𝐗_*=𝐗_*^{(n)}`$ are defined recursively in Section 6.6), where for $`i\inℕ_N\cup\{*\}`$, with $`\langle*\rangle:=1`$, $`\delta_{*h}:=0`$, $`\eta_n:=\sum_{n'<n}2^{-0.3m_{n'}}`$,

```math
|𝐗_iI_h^{(n)}-\delta_{ih}|\le\frac{\eta_n}{h^2\langle i\rangle},\qquad|𝐗_i\theta^{(n)}_h|\le\frac{\eta_n}{𝔲_{n,h}^{\rm a}\langle i\rangle}\qquad(1\le h\le N). \qquad(6.2)
```

*(The Hamiltonian.)* At odd points $`H_0\circ\Phi_0\circ\dots\circ\Phi_{n-1}=H_n`$, where $`H_n=h_n+R_n+W_n+T_n+\sum_{l>n}V^{(l)}_{(n)}`$ and

```math
h_n=h_0+\sum_{n'< n}e_{n'},\qquad e_{n'}=\langle\!\langle T_{n'}+[E_{n'}]_{\rm neutral}\rangle\!\rangle,\qquad[\![E_{n'}]\!]_{n',\sigma_{n'+1}}\le2^{-s\,S_E(m_{n'})}, \qquad(6.3)
```

$`E_{n'}`$ is a series with respect to $`𝔖_{n'}(B_{n'+1})`$; $`R_n`$, $`W_n`$ and $`T_n`$ are series with respect to $`𝔖_n(B_n)`$; all monomials of $`R_n`$ are strong at $`n`$, all monomials of $`W_n`$ are weak at $`n`$, and all monomials of $`T_n`$ are neutral; $`r_n:=[\![R_n]\!]_{n,\sigma_n}<\infty`$, $`T_0=0`$, $`T_n=[V^{(n)}_{(n)}]_{\rm neutral}`$ for $`n\ge1`$, and

```math
[\![W_n]\!]_{n,\sigma_n}\le2^{-s(S_*(m_n)+0.02m_n)},\qquad[\![T_n]\!]_{n,\sigma_n}\le2\cdot2^{-s\,S_V(m_n)}; \qquad(6.4)
```

$`V^{(l)}_{(n)}`$ is a series with respect to $`𝔖_{n,l}(B_n)`$, all its indices $`𝗄`$ satisfy $`\mathrm{supp}\,𝗄\subset\Lambda_l`$, $`\mathrm{supp}\,𝗄\not\subset\Lambda_{l-1}`$, and

```math
[\![V_{(n)}^{(l)}]\!]^\flat_{n,l,\sigma_n}\le2^{-s\,S_V(m_l)}\prod_{n'< n}(1+2^{-0.035m_{n'}})\le2\cdot2^{-s\,S_V(m_l)}. \qquad(6.5)
```

(6.1) implies (5.8): $`2J_h^{(0)}=v_h`$, $`𝔲_{n',h}^{\rm a}\le\frac1{100}a_h\le\frac1{25}v_h`$, and the maps $`\Phi_{n'}`$ preserve $`\sum_n|u_n|^2`$ and the odd points.

*Definition.* $`B_n`$ is *good* if $`r_n\le2^{-s(S_*(m_n)-0.03m_n)}`$.

By Lemma 5.6(a), (c) $`(𝒮_0)`$ holds with $`R_0+W_0=𝖯_0`$, and all boxes of generation $`0`$ are good ($`S_*(m_0)=1.7m_0`$).

**Proposition 6.1.** *Let $`m_0\ge m_*(f,M)`$. Let $`(𝒮_n)`$ hold for a good box $`B_n`$, and let $`B_{n+1}\subset B_n`$ be a box of generation $`n+1`$. Then there is a function $`F_n`$, constructed below, such that all assertions of $`(𝒮_{n+1})`$ hold for $`B_{n+1}`$, except possibly the first estimate in (6.4).*

This estimate for $`n+1`$ will be proved in Section 8. The rest of this section is the proof of Proposition 6.1. We shall use the following inequalities; $`x\ge m_0`$.

```math
\begin{gathered}S_E(x)\ge\max(1.6x+0.12x,\,1.6x+0.24m_0,\,2.32m_0),\\ S_*(x)-1.032x\ge0.368x,\quad S_V(x)\ge S_*(x)+0.18x .\end{gathered} \qquad(6.6)
```

($`S_E(x)=\max(1.2m_0+1.12x,1.72x)`$, so $`S_E(x)-1.6x=\max(1.2m_0-0.48x,0.12x)\ge0.24m_0`$ and $`S_E(x)\geq S_E(m_0)`$. For $`x\le2m_0`$ $`S_*(x)-1.032x=0.6m_0+0.068x\ge0.368x`$, and $`S_V-S_*=0.38m_0+0.49998x\ge0.18x`$; for $`x\ge2m_0`$ the assertions are clear.)

### 6.2 The terms $`T_l`$

**Lemma 6.2.** *Let $`(𝒮_n)`$ hold for $`B_n`$, and $`1\le l\le n`$. Then $`T_l=T_l^*+T_l^{**}`$ with series with respect to $`𝔖_l(B_l)`$, such that $`[\![T_l^{**}]\!]_{l,\sigma_l}\le2^{-s(1.603m_l+0.98m_0)}`$, and $`t_l:=\langle\!\langle T_l^*\rangle\!\rangle`$ has the following properties. If $`m_l\le100m_0`$, then $`T_l^*=0`$. Otherwise let $`n^\circ=\max\{n':m_{n'}\le\frac1{100}m_l\}`$ and $`\zeta=2^{-0.1m_l}`$. On the domain*

```math
\begin{gathered}|I_j-2J_j^{(n^\circ)}(v)|\le𝔲_{n^\circ,j}\ (j\in\Lambda_{n^\circ,+}^{\rm c}),\quad|I_j|\le𝔲_{n^\circ,j}\ (j\in\Lambda_{n^\circ,+}^{\rm f}),\\ |s_i|\le\tfrac12p_{n^\circ,i}\ (i\in S_{n^\circ}),\quad|m-𝗆(v)|\le\tfrac12𝔲_{n^\circ,*}\end{gathered} \qquad(6.7)
```

*($`v\in B_l`$) $`t_l`$ is holomorphic, and for all* $`i,j\inℕ_N`$

```math
|\partial_i\partial_jt_l|\le\frac{\tau A^{0.36}}{d_{ij}},\qquad\tau=1\text{ if }i\text{ or }j\in(Y_{l-1},Y_l],\quad\tau=\zeta^{1/2}\text{ otherwise}.
```

*Proof.* Let $`n_*=0`$ if $`m_l\le100m_0`$, and $`n_*=n^\circ+1`$ otherwise; so $`m_{n'}\geq\frac1{100}m_l`$ for $`n'\ge n_*`$, and $`n_*\le l`$. We have $`V^{(l)}_{(l)}=V_{(n_*)}^{(l)}+\sum_{n_*\le n'<l}(V^{(l)}_{(n'+1)}-V^{(l)}_{(n')})`$, and we define $`T_l^{**}`$ as the neutral part of the sum. By (6.14), (6.5) and Lemma 5.2(b) $`[\![T_l^{**}]\!]_{l,\sigma_l}\le\sum_{n'\ge n_*}2\cdot2^{-0.036m_{n'}-sS_V(m_l)}\le2^{-s(0.0035m_l+S_V(m_l))}`$. $`T_l^*=[V^{(l)}_{(n_*)}]_{\rm neutral}`$ is $`0`$ if $`n_*=0`$, because the monomials of $`V^{(l)}`$ are not neutral.

Let $`m_l>100m_0`$. The functions $`F_{n'}`$, $`n'\le n^\circ`$, are series with respect to $`𝔖_{n'}(B_{n'+1})`$; they contain only letters of modes in $`\Lambda_{n'}\subset\Lambda_{n^\circ}`$, and they depend on the modes $`\pm i`$, $`i>Y_{n^\circ}`$, only through $`s_i`$. So the maps $`\Phi_{n'}`$ multiply $`u_i`$ and $`u_{-i}`$ by the same phase factor and leave $`s_i`$, $`|u_{\pm i}|^2`$ and $`u_i\bar u_{-i}`$ unchanged. In the monomials of $`V^{(l)}\circ\Phi_0\circ\dots\circ\Phi_{n^\circ}`$ the components $`𝗄_{\pm i}`$, $`i>Y_{n^\circ}`$, of the index are therefore the same as in the monomials of $`V^{(l)}`$ from which they arise, and mirrored pairs of these modes remain mirrored pairs, because $`u_i`$ and $`u_{-i}`$ get the same phase factor. Only powers of the $`s_j`$ can be added. Hence, at odd points, $`[V^{(l)}_{(n_*)}]_{\rm neutral}`$ is equal to the neutral part of $`V^{(l)*}\circ\Phi_0\circ\dots\circ\Phi_{n^\circ}`$ with the function $`V^{(l)*}`$ of Lemma 5.6(d), and

```math
t_l=\langle\!\langle[V^{(l)*}\circ\Phi_0\circ\dots\circ\Phi_{n^\circ}]_{\rm neutral}\rangle\!\rangle .
```

We consider the systems $`𝔖_{n',n^\circ}(B_{n'+1})`$, $`0\le n'\le n^\circ`$, and the quasi-norms $`[\![\cdot]\!]^\sharp`$ of Section 4.6 with $`\zeta=2^{-0.1m_l}`$, $`ℋ=(Y_{l-1},Y_l]\capℕ`$; the condition $`\zeta\le𝔲^-=2^{-1.6m_{n^\circ}}`$ is satisfied, as $`m_{n^\circ}\le\frac1{100}m_l`$. By (6.13) and Lemma 5.2(a) $`\langle F_{n'}\rangle^\flat_{n',n^\circ,\sigma_{n'}-\delta_{n'}}\le2^{-0.036m_{n'}}`$. Lemma 4.7(a) and Lemma 5.2(b), applied for $`n'=0,\dots,n^\circ`$, and Lemma 5.6(d) show that the quasi-norm of $`V^{(l)*}\circ\Phi_0\circ\dots\circ\Phi_{n^\circ}`$ with respect to $`𝔖_{n^\circ}(B_{n^\circ+1})`$ (at $`\sigma_{n^\circ}-4\delta_{n^\circ}`$) is at most $`2A^{1/27}`$. At odd points $`I_j=2J_j+2𝔲_jy_j`$ or $`2𝔲_jz_j\bar z_j`$; as $`\sigma_{n^\circ}-4\delta_{n^\circ}>\frac12`$, the points with (6.7), and those with a distance $`\le\frac14𝔲_{n^\circ,j}`$, $`\frac14p_{n^\circ,i}`$ from them, belong to the domain of convergence. Since $`(2A^{1/27})^{1/s}\le A^{0.365}`$, we get $`|\partial_i\partial_jt_l|\le\tau_0A^{0.365}/d_{ij}`$ for $`i,j\in S_{n^\circ}`$ ($`\tau_0=1`$ or $`\zeta`$), $`|\partial_it_l|\le\zeta^2/i`$ for $`i\in S_{n^\circ}`$, and $`|t_l|\le\zeta^3`$. By Cauchy's estimates for $`j\in\Lambda_{n^\circ}`$, $`i\in S_{n^\circ}`$ $`|\partial_i\partial_jt_l|\le C\zeta^2/(i\,𝔲^-)\le C\zeta/i`$, and for $`i,j\in\Lambda_{n^\circ}`$ $`|\partial_i\partial_jt_l|\le C\zeta^3/(𝔲^-)^2\le C\zeta`$; note that $`d_{ij}\le\max(i,j)`$, and $`\leq Y_{n^\circ}\leq\zeta^{-1/4}`$ in the last case. Since $`\zeta^{1/2}\le2^{-5m_0}`$, the assertion follows. ∎

*The splitting is necessary, because the general quasi-norms of Section 4 are not sufficient for the second derivatives of $`T_l`$ if $`m_l`$ is much larger than $`m_0`$: $`[\![T_l]\!]_{l,\sigma_l}\le2\cdot2^{-sS_V(m_l)}`$ gives only $`|\partial_i\partial_jT_l|\le C2^{1.6m_l-S_V(m_l)}/d_{ij}`$, and $`1.6x-S_V(x)=2\cdot10^{-5}x-0.98m_0`$.*

### 6.3 The function $`h_n`$

**Lemma 6.3.** *Let $`(𝒮_n)`$ hold for $`B_n`$ and $`v\in B_n`$, and let $`D_n=2^{0.004m_n}`$.*

*(a) For $`n'<n`$ all points of $`𝒫_{Q_n}(v)`$ (with respect to $`𝔖_n`$) satisfy*

```math
|I_j-2J_j^{(n')}(v)|\le𝔲_{n',j}\ (j\in\Lambda_{n',+}^{\rm c}),\quad|I_j|\le𝔲_{n',j}\ (j\in\Lambda^{\rm f}_{n',+}),\quad|s_i|\le\tfrac12p_{n',i}\ (i\in S_{n'}),\quad|m-𝗆(v)|\le\tfrac12𝔲_{n',*}.
```

*(b) $`h_n`$ is holomorphic on $`𝒫_{Q_n}(v)`$, and there*

```math
\Bigl|\partial_i\partial_jh_n+\frac b2\,\delta_{ij}\Bigr|\le\frac{A^\gamma}{d_{ij}},\qquad|\partial_jh_n-j^2|+|\partial_m\partial_jh_n|\le\frac{A^\gamma}j,\qquad|\partial_m^2h_n-2b|\le A^\gamma\qquad(i,j\inℕ_N); \qquad(6.8)
```

*moreover, for $`h\in\Lambda_{n,+}`$, $`i,j\in S_n`$ and $`\kappa\in𝒦_N`$ with* $`\mathrm{supp}\,\kappa\subset S_n`$

```math
|\partial_h\partial_i\partial_jh_n|\le\frac{D_n^{1/2}}{𝔲_n^-\,d_{ij}},\qquad|\partial_\kappa\partial_hh_n|\le D_n^{1/2},\qquad|\partial_\kappa\partial_h\partial_jh_n|\le\frac{D_n^{1/2}j^8}{𝔲_n^-}. \qquad(6.9)
```

*Proof.* (a) Let $`n\ge1`$, $`t=m_n-m_{n'}\ge m_n-m_{n-1}\ge\frac\mu2m_n`$; then $`Q_n\le2^{t/20}`$ and $`Q_n\leq2^{\mu m_n}`$. For all $`j\in\Lambda_{n'}`$ we have $`𝔲_{n,j}\le2^{-1.01t}𝔲_{n',j}`$; this is clear from the definition of $`𝔲_{n,j}`$ and $`u_n`$. So $`Q_n𝔲_{n,j}\le2^{-0.96t}𝔲_{n',j}`$. For $`j\in\Lambda_{n'}^{\rm c}`$ (6.1) gives $`|J_j^{(n)}-J_j^{(n')}|\le2\cdot2^{-0.3m_{n'}}𝔲_{n',j}`$. For $`j\in\Lambda_{n'}^{\rm f}`$ $`J_j^{(n)}\le1.1a_j\le1.1\cdot2^{-gm_{n'}}𝔲_{n',j}`$. For $`i\in\Lambda_{n}\cap S_{n'}`$ the proof of (5.6) gives $`2.2a_i+2Q_n𝔲_{n,i}\le(2.2i^{-M/2}+2^{1+\mu m_n-0.9m_n}+2^{1+t/20-0.1t})p_{n',i}\le\frac12p_{n',i}`$. For $`i\in S_n`$ $`p_{n,i}=2^{-0.1t}p_{n',i}`$, and $`𝔲_{n,*}\le2^{-1.01t}𝔲_{n',*}`$.

(b) $`𝒫_{Q_n}(v)\subset𝒬`$ by (5.13), and Lemma 5.5 applies to $`h_0`$ ($`\beta(m)=b+O(m)`$, $`|m|\le CA+𝔲_{n,*}`$). Let $`n'<n`$, and let $`G`$ be $`[E_{n'}]_{\rm neutral}`$, $`T_{n'}`$ or $`T_{n'}^{**}`$, with $`[\![G]\!]_{n',\sigma_{n'+1}}\le\varepsilon^s`$; so $`\varepsilon=2^{-S_E(m_{n'})}`$, $`2^{10-S_V(m_{n'})}`$ or $`2^{-1.603m_{n'}-0.98m_0}`$ in the three cases. Let $`𝔲_j=𝔲_{n',j}`$, $`𝔲^-=𝔲_{n'}^-`$ etc. be the numbers of $`𝔖_{n'}`$, and $`x'=m_{n'}`$, $`x=m_n`$. At odd points all monomials of $`G`$ are products of powers of $`y_j=(I_j-2J_j)/(2𝔲_j)`$ and $`z_j\bar z_j=I_j/(2𝔲_j)`$, up to the sign; by (4.4) (as in (4.5)), with $`\sigma_{n'+1}>\frac12`$,

```math
\Bigl|\sum_{𝔪\ni\pm i,\pm j}G_{𝔪}𝔪\Bigr|\le2\min(𝔲_i,𝔲_j)\varepsilon\ (i,j\in\Lambda_{n',+}),\quad|\partial_{\iota_1}G|\le\frac\varepsilon{\langle\iota_1\rangle},\quad|\partial_{\iota_1}\partial_{\iota_2}G|\le\frac\varepsilon{𝔲^-d_\iota}
```

for the directions $`\iota_1,\iota_2`$ of $`𝔖_{n'}`$, in the domain $`|I_j-2J_j|\le\frac32𝔲_j`$ (where $`J_j=0`$ for far modes), $`|s_i|<p_i`$, $`|m-𝗆|<𝔲_*`$. By (a) and Cauchy's estimates we have on $`𝒫_{Q_n}(v)`$ for $`g=\langle\!\langle G\rangle\!\rangle`$: $`|\partial_i\partial_jg|\le C\min(𝔲_i,𝔲_j)\varepsilon/(𝔲_i𝔲_j)\le C\varepsilon/𝔲^-`$ for $`i,j\in\Lambda_{n',+}`$; $`\le C\varepsilon/(𝔲^-j)`$ for $`i\in\Lambda_{n',+}`$, $`j\in S_{n'}`$; $`\le\varepsilon/(𝔲^-d_{ij})`$ for $`i,j\in S_{n'}`$. As $`d_{ij}\le Y_{n'}`$ in the first case, all these numbers are at most $`CY_{n'}2^{1.6x'}\varepsilon/d_{ij}`$. For $`G=[E_{n'}]_{\rm neutral}`$ this is by (6.6) at most $`2^{-0.23m_0}/d_{ij}`$, and at most $`2^{-0.11x'}/d_{ij}`$; so the sum over $`n'`$ is at most $`C2^{-0.22m_0}/d_{ij}`$ (there are at most $`C`$ numbers $`n'`$ with $`x'\le2.1m_0`$). For $`T_{n'}^{**}`$ we get $`2^{-0.98m_0-0.002x'}/d_{ij}`$, with the sum $`\leq 2^{-0.9m_0}/d_{ij}`$. For $`t_{n'}=\langle\!\langle T_{n'}^*\rangle\!\rangle`$ we use Lemma 6.2; the points of $`𝒫_{Q_n}(v)`$ satisfy (6.7) by (a) with $`n^\circ`$ in place of $`n'`$. As for given $`i,j`$ at most two of the intervals $`(Y_{l-1},Y_l]`$ contain $`i`$ or $`j`$, the sum is at most $`3A^{0.36}/d_{ij}`$. All these numbers are smaller than $`\frac18A^\gamma/d_{ij}`$, and the first estimate in (6.8) follows. For the other estimates in (6.8) we use the first two bounds of $`\varepsilon`$, which are both $`\le2^{-2.3m_0}`$ and $`\leq 2^{10-1.59998x'}`$: $`|\partial_jg|\le C\varepsilon`$ or $`\varepsilon/j`$, $`|\partial_m\partial_jg|\le C\varepsilon/𝔲_*`$ or $`C\varepsilon/(j𝔲_*)`$, $`|\partial_m^2g|\le C𝔲^+\varepsilon/𝔲_*^2`$, which are all $`\le2^{-0.5x'}/j`$ and $`\le2^{-0.5x'}`$, respectively.

(6.9): by Lemma 5.5 the contributions of $`h_0`$ are at most $`C(f)Y_n^{16}/d_{ij}`$, $`C(f)Y_n^8`$, $`C(f)Y_n^8j^8`$. For $`g`$ as above we use both estimates $`\varepsilon\le2^{10-1.59998x'}`$ and $`x'\le(x+1)/1.001`$. Let $`i,j\in S_n`$. If $`h\in\Lambda_{n'}`$, then $`|\partial_h\partial_i\partial_jg|\le C\varepsilon/(𝔲_h𝔲^-d_{ij})\le C2^{1.60002x'}/d_{ij}`$ and $`1.60002x'\le1.599x+2`$. If $`h\in\Lambda_n\setminus\Lambda_{n'}`$, then $`p_{n',h}\ge2^{-0.1x'}Y_n^{-q/2}=2^{-0.1x'-1.5x}`$, and $`|\partial_h\partial_i\partial_jg|\le C\varepsilon/(p_{n',h}𝔲^-d_{ij})\le C2^{0.10002x'+1.5x}/d_{ij}\le C2^{1.59993x}/d_{ij}`$. In the same way, with $`\iota_1=\kappa`$, $`d_{\kappa j}=j^{-8}`$: $`|\partial_\kappa\partial_hg|\le C\varepsilon/𝔲_h`$ or $`\varepsilon h^8/𝔲^-`$, both at most $`CY_n^82^{2\cdot10^{-5}x'}`$; and $`|\partial_\kappa\partial_h\partial_jg|\le C\varepsilon j^8/(𝔲^-𝔲_h)`$ or $`C\varepsilon j^8/(𝔲^-p_{n',h})`$, which are at most $`Cj^82^{1.59993x}`$ as before. The number of the $`n'`$ is at most $`\Upsilon_n`$ by (5.2). ∎

### 6.4 Small divisors and the definition of $`F_n`$

Let $`\Omega_j^{(n)}(v)=\partial_jh_n(I^{(n)}(v),𝗆(v))`$, $`I^{(n)}=2J^{(n)}`$, $`v\in B_n`$, $`1\le j\le N`$ (this point belongs to $`𝒫_{Q_n}(v)`$ by (5.9)). Let $`𝗐_n=\min\{j\ge1:a_j<2^{-0.99m_n}\}`$, where $`a_j=Aj^{-M}`$ also for $`j>N`$; so $`𝒜_n=\{j\inℕ_N:j<𝗐_n\}`$. By (5.1) $`𝗐_n^M\ge2^{0.99(m_n-m_0)-3}`$, while $`K_{n+1}\le2^{(0.5005m_n+1)/M}`$. Hence

```math
K_{n+1}/𝗐_n\le2^{(m_0+4)/M},\qquad A^\gamma K_{n+1}/𝗐_n\le A^{\gamma/2}, \qquad(6.10)
```

because $`M\ge10^{15}`$. For $`\kappa\inℤ^{ℕ_N}`$ let $`|\kappa|=\sum_j|\kappa_j|`$ and $`D(\kappa)=\sum_jj^2\kappa_j`$.

**Lemma 6.4.** *Let $`(𝒮_n)`$ hold for $`B_n`$, let $`B_{n+1}\subset B_n`$ be a box of generation $`n+1`$ with centre $`c`$, and let $`\kappa\inℤ^{ℕ_N}\setminus\{0\}`$, $`|\kappa|\le K_{n+1}`$.*

*(a) $`|\kappa\cdot\Omega^{(n)}(v)-\kappa\cdot\Omega^{(n)}(v')|\le\frac14\chi_{n+1}`$ for $`v,v'\in B_{n+1}`$.*

*(b) If $`\mathrm{supp}\,\kappa\subset\Lambda_n`$ and $`|\kappa\cdot\Omega^{(n)}(c)|\ge\chi_{n+1}`$, then the function $`g_\kappa=\sum_j\kappa_j\partial_jh_n`$ satisfies the assumptions of Lemma 4.4(b) for the system $`𝔖_n(B_{n+1})`$ with $`Q=Q_n`$, $`D=D_n`$, $`\chi=\frac12\chi_{n+1}`$. So $`(𝔲_n^+)^s[\![1/g_\kappa]\!]_{n,1}\le4\chi_{n+1}^{-s}`$.*

*(c) If $`D(\kappa)\neq0`$ and $`\mathrm{supp}\,\kappa\cap𝒜_n=\emptyset`$, then $`|\kappa\cdot\Omega^{(n)}(v)|\ge\frac12`$ for all $`v\in B_n`$.*

*Proof.* (a) By (6.8) and (6.2)

```math
\Bigl|\frac{d\Omega_j^{(n)}}{dv_i}\Bigr|=\Bigl|\sum_h\partial_h\partial_jh_n\,(𝐗_i+𝐗_*)I_h^{(n)}+\partial_m\partial_jh_n\Bigr|\le C(f).
```

By (5.7) $`\sum_ib_{n+1,i}\le\sum_i\min(2^{-m_{n+1}},Ai^{-M})\le C2^{-m_{n+1}(1-1.1/M)}`$. So the difference is at most $`C(f)K_{n+1}2^{-m_{n+1}(1-1.1/M)}\le2^{-(1-2/M)m_{n+1}+C}`$, which is much smaller than $`\chi_{n+1}=2^{-(1-\mu/8)m_{n+1}}`$.

(b) The estimates of the derivatives on $`𝒫_{Q_n}(v)`$ follow from (6.8) (for $`j\in\Lambda_{n,+}`$; and for $`i\in S_n`$, where $`1/d_{ih}\le 2Y_n/i`$ for all $`h\in\,\mathrm{supp}\,\kappa\subset\Lambda_n`$: if $`i\ge2h`$, then $`d_{ih}\geq i/2`$, and otherwise $`i\le2Y_n`$) and (6.9), because $`2K_{n+1}Y_n(|b|+1)\le D_n^{1/2}`$. In the point $`(2J(v),s,m)`$ of Lemma 4.4 the actions of the far modes are $`0`$, and $`|s_i|<p_{n,i}`$, $`|m-𝗆(v)|<𝔲_{n,*}`$, and $`|\partial_mg_\kappa|\le A^\gamma K_{n+1}\le D_n`$ by (6.8). So the difference between $`g_\kappa`$ at this point and $`\kappa\cdot\Omega^{(n)}(v)`$ is at most

```math
D_n\Bigl(\sum_{j\in\Lambda_{n,+}^{\rm f}}2.2a_j+\sum_{i\in S_n}\frac{2p_{n,i}}i+𝔲_{n,*}\Bigr)\le CD_n\,2^{-1.01m_n}\le\tfrac14\chi_{n+1},
```

as $`\chi_{n+1}\ge2^{-1.0009m_n-1}`$. With (a) we get $`|g_\kappa|\ge\frac12\chi_{n+1}`$ there. Finally $`\#\Lambda_n(10^5/Q_n)^s\le CY_n\,2^{-\frac s{40}\mu m_n}\le\frac12`$ and $`C\#\Lambda_n(𝔲_n^+D_n)^s\le CY_n2^{-0.1006m_n}\le(\frac12\chi_{n+1})^s`$.

(c) By (6.8) $`|\kappa\cdot\Omega^{(n)}(v)-D(\kappa)|\le\sum_j|\kappa_j|A^\gamma/j\le K_{n+1}A^\gamma/𝗐_n\le\frac12`$, and $`D(\kappa)`$ is an integer. ∎

**Lemma 6.5 (the resonances of the Dirichlet problem).** *Let $`(𝒮_n)`$ hold for $`B_n`$, $`n\ge n_2`$, and let $`\kappa`$ be a quadruple as in (3.17) with $`\mathrm{supp}\,\kappa\subset\Lambda_n`$, $`\mathrm{supp}\,\kappa\cap𝒜_n=\emptyset`$. Then for all* $`v\in B_n`$

```math
|\kappa\cdot\Omega^{(n)}(v)|\ge\frac{b^2}{25}A^2\,\kappa\cdot z\ge2\chi_{n+1}.
```

*Proof.* Let $`a=a(\kappa)`$, $`I=I^{(n)}(v)`$, $`m=𝗆(v)`$, so $`0.2a_j\le I_j\le2.2a_j`$ by (5.8). As the mode $`a`$ is not active and $`m_n\ge2.1m_0`$,

```math
a_a=Aa^{-M}<2^{-0.99m_n}\le2^{-2.079m_0},\qquad\text{so by (5.1)}\ \ a^M\ge2^{1.08m_0},\quad a\ge2^{1.08m_0/M}. \qquad(6.11)
```

So $`a`$ is larger than any given constant $`C(f,M)`$, if $`m_0`$ is large (recall $`m_0\geq M^2`$). In particular $`a\ge2`$, and the mode $`1`$ satisfies $`I_1\ge0.95v_1\ge0.45A`$. By Lemma 3.11(a) $`\kappa\cdot z\ge\frac12a^{-4}`$. *We call a number negligible, if its absolute value is $`\le2^{-0.01m_0}A^2\,\kappa\cdot z`$ for $`m_0`$ large.* Every number $`\le C(f,M)a_a`$ is negligible, because by (6.11) $`a_aa^4\le a_a^{1-4/M}\le2^{-2.07m_0}`$ and $`A^2\ge2^{-1.98m_0-6}`$; and so is every number $`\le C(f,M)A^2a^{1-M}`$ and every number $`\leq C(f,M)A^3\,\kappa\cdot z`$.

*The part $`h_0`$.* $`\sum_j\kappa_jj^2=0`$. The term $`-\frac14\beta(m)\sum I_j^2`$ contributes $`-\frac12\beta\,\kappa\cdot I`$, which is negligible, since $`I_j\le2.2a_a`$ for $`j\in\,\mathrm{supp}\,\kappa`$. For the other terms $`\lambda`$ with $`\kappa(\lambda)=0`$, $`r=|\lambda|\ge6`$, a pair of a mode $`j\in\,\mathrm{supp}\,\kappa`$ is removed by the differentiation.

(1) *$`r=6`$, $`k(\lambda)=0`$.* By Lemma 3.12 and (3.19) these terms are $`𝒵(I)+\frac14\hat b_6\sum I_j^3`$, and

```math
\partial_j𝒵=-\frac{\hat b^2}8\sum_{l\ne j}I_l^2\Bigl(\frac1{(j-l)^2}+\frac1{(j+l)^2}\Bigr)-\frac{\hat b^2}4I_j\sum_{l\neq j}I_l\Bigl(\frac1{(j-l)^2}+\frac1{(j+l)^2}\Bigr)-\frac{3\hat b^2}{32}\frac{I_j^2}{j^2}.
```

All terms except those of the first sum with $`l<a`$ are $`\le C(f)a_a`$. By (3.20) the remaining ones satisfy $`\sum_j\kappa_j\sum_{l<a}I_l^2G_l(j^2)\ge2I_1^2\,\kappa\cdot z`$. So we get a number $`\le-\frac{\hat b^2}4I_1^2\,\kappa\cdot z\le-\frac{b^2}{22}A^2\,\kappa\cdot z`$, up to negligible numbers.

(2) *$`k(\lambda)\ne0`$, and the removed pair is mirrored.* The mode of the pair is $`j\ge a`$, and by Lemma 5.4(a) the rest $`\lambda'`$ contains a letter of a mode $`\pm l`$ with $`l\ge2a/r`$. As $`\kappa(\lambda')=0`$, it contains two such letters. So $`|X^{\lambda'}|\le(CA)^{(r-2)/2}(2a/r)^{-M}`$. By (5.11) the sum over all these terms is $`\le C(f,M)A^2a^{1-M}`$, which is negligible. (The inequality (6.11) is indispensable here. For small $`a`$ these terms are not negligible, and the lower bound can be false: for $`\kappa=(2,9;6,7)`$, i.e. $`4+81=36+49`$, and data for which only the mode $`1`$ is large, $`\kappa\cdot\Omega=-(0.129116\,b^2+\frac34f_2)I_1^2+O(I_1^3)`$, and this vanishes to leading order for $`f_2\approx-0.1722\,b^2`$. The term with $`f_2`$ comes from $`-\frac34f_2I_1^2I_2`$, which belongs to (2).)

(3) *$`k(\lambda)\ne0`$, and the removed pair is true.* Then $`k'=k(\lambda')=k(\lambda)\neq0`$, $`\kappa(\lambda')=0`$, so $`k'_{-l}=-k'_l`$ for $`l\ge1`$, and by (2.5) $`\sum_{l\ge1}l\,k'_l=0`$. This is impossible if $`\sum_{l\ge1}|k'_l|\le2`$. Hence $`|\lambda'|\ge|k'|\ge6`$, $`r\ge8`$. By Lemma 5.4(c) the sum of these terms is at most $`C(f,M)A^3\,\kappa\cdot z`$.

(4) *$`k(\lambda)=0`$, $`r\ge8`$.* Again by Lemma 5.4(c) the sum is at most $`C(f,M)A^3\,\kappa\cdot z`$.

*The parts $`e_{n'}`$, $`n'<n`$.* Let $`\varepsilon=\max(2^{-S_E(m_{n'})},2^{10-S_V(m_{n'})})\le2^{-2.3m_0}`$ and $`\varepsilon\leq2^{10-1.59998m_{n'}}`$. If $`\mathrm{supp}\,\kappa\subset S_{n'}`$, then by (4.5) for the direction $`\kappa`$ $`|\sum_j\kappa_j\partial_je_{n'}|=\kappa\cdot z\,|\partial_\kappa e_{n'}|\le2\varepsilon\,\kappa\cdot z`$. Otherwise $`a\le Y_{n'}`$, and since $`|\partial_je_{n'}|\le C\varepsilon`$, as shown in the proof of Lemma 6.3, the sum is at most $`C\varepsilon\le CY_{n'}^4\varepsilon\,\kappa\cdot z`$. The sum over $`n'`$ of these numbers is at most $`2^{-2.2m_0}\kappa\cdot z`$, and so negligible.

Together: $`|\kappa\cdot\Omega^{(n)}(v)|\ge\frac{b^2}{25}A^2\kappa\cdot z\ge\frac{b^2}{50}A^2Y_n^{-4}\ge2^{-1.99m_0}Y_n^{-4}`$, as $`a\le Y_n`$. For $`m_n\ge2.1m_0`$ this is larger than $`2\chi_{n+1}\leq2^{1-1.0008m_n}`$. ∎

*The decision.* Let $`𝒩(B_{n+1})`$ be the set of all $`\kappa\ne0`$ with $`\mathrm{supp}\,\kappa\subset\Lambda_{n}`$ which are folded indices of indices strong at $`n`$, with $`|\kappa|\le K_{n+1}`$ and $`|\kappa\cdot\Omega^{(n)}(c(B_{n+1}))|\ge\chi_{n+1}`$. Let $`Y_{(n)}=\sum_{\kappa\in𝒩(B_{n+1})}R_{n,\kappa}`$, where $`R_{n,\kappa}`$ is the sum of the monomials of $`R_n`$ with folded index $`\kappa`$, and

```math
F_n=\sum_{\kappa\in𝒩(B_{n+1})}\frac{R_{n,\kappa}}{\mathrm i\,\kappa\cdot\partial_Ih_n(I,m)},\qquad\text{so}\quad\{h_n,F_n\}=-Y_{(n)}. \qquad(6.12)
```

($`h_n`$ is a function of the $`I_j=|u_j|^2+|u_{-j}|^2`$, so $`\partial_{\bar u_{\pm j}}h_n=(\partial_jh_n)u_{\pm j}`$, and for a monomial $`G`$ with the index $`𝗄`$ $`\{h_n,G\}=-\mathrm i(\kappa(𝗄)\cdot\partial_Ih_n)G`$, in the whole phase space.) $`F_n`$ is real, invariant under $`𝖲`$, has only monomials with (2.5), and depends on the box $`B_{n+1}`$, but not on $`v\in B_{n+1}`$. By Lemma 4.4(a) and Lemma 6.4(b), if $`B_n`$ is good,

```math
[\![F_n]\!]_{n,\sigma_n}\le4\chi_{n+1}^{-s}r_n\le2^{-s(S_*(m_n)-1.032m_n)}\le2^{-0.0368m_n}, \qquad(6.13)
```

since $`(1-\frac\mu8)m_{n+1}\le1.0009m_n+1`$, and by (6.6).

### 6.5 The new Hamiltonian

Let $`\varphi^t=\varphi_{F_n}^t`$, $`\Phi_n=\varphi^1`$. By (6.13) and Lemma 4.3(a) with $`\sigma=\sigma_n-4\delta_n`$, $`\delta=\delta_n`$, the flow is defined for $`|t|\le1`$ on $`D_{\sigma_n-3\delta_n}`$ with values in $`D_{\sigma_n-2\delta_n}`$, and this is a domain where $`h_n`$ is holomorphic (its points belong to $`𝒫_{Q_n}(v)`$, as $`2e^2<2Q_n`$). There

```math
h_n\circ\Phi_n=h_n+\int_0^1\{h_n,F_n\}\circ\varphi^t\,dt=h_n-Y_{(n)}-\int_0^1(Y_{(n)}\circ\varphi^t-Y_{(n)})\,dt.
```

Hence $`H_n\circ\Phi_n=h_n+(R_n-Y_{(n)})+W_n+T_n+E_n+\sum_{l>n}V_{(n)}^{(l)}\circ\Phi_n`$ with

```math
E_n=\bigl[(R_n+W_n+T_n)\circ\Phi_n-(R_n+W_n+T_n)\bigr]-\int_0^1\bigl(Y_{(n)}\circ\varphi^t-Y_{(n)}\bigr)dt .
```

By Lemma 4.3(a), (6.13), (6.4), (6.6) and (5.2)

```math
[\![E_n]\!]_{n,\sigma_n-4\delta_n}\le C\delta_n^{-2}\,2^{-s(S_*(m_n)-1.032m_n)}\bigl(2r_n+[\![W_n]\!]_{n,\sigma_n}+[\![T_n]\!]_{n,\sigma_n}\bigr)\le2^{-s\,S_E(m_n)}.
```

Let $`e_n=\langle\!\langle T_n+[E_n]_{\rm neutral}\rangle\!\rangle`$, $`h_{n+1}=h_n+e_n`$. We replace $`T_n+[E_n]_{\rm neutral}`$ by $`e_n(I,m)`$; this does not change the values at odd points. This gives (6.3) for $`n+1`$.

*The terms $`V`$.* Let $`l>n`$ and $`V^{(l)}_{(n+1)}=V^{(l)}_{(n)}\circ\Phi_n`$. We consider $`F_n`$ and $`V_{(n)}^{(l)}`$ as series with respect to $`𝔖_{n,l}(B_{n+1})`$. (For $`\sigma\le1`$ the domain $`D_\sigma`$ of $`𝔖_{n,l}(B_{n+1})`$ is contained in the domain $`D_\sigma`$ of $`𝔖_n(B_{n+1})`$, because the units do not increase, and $`2e^2`$ times the unit of a mode $`i`$, $`Y_n<i\le Y_l`$, is less than $`p_{n,i}`$ by (ii) in Lemma 4.5. So the flow of $`F_n`$ is the same map in both systems.) By Lemma 5.2(a), (6.13) and (5.2)

```math
\langle F_n\rangle^\flat_{n,l',\sigma_n-\delta_n}\le2^{-0.0365m_n}\quad(l'\ge n),
```

and Lemma 4.3(b) gives

```math
[\![V^{(l)}_{(n+1)}-V^{(l)}_{(n)}]\!]^\flat_{n,l,\sigma_n-4\delta_n}\le2^{-0.036m_n}[\![V_{(n)}^{(l)}]\!]^\flat_{n,l,\sigma_n}. \qquad(6.14)
```

The indices $`𝗄`$ of $`F_n`$ have their support in $`\Lambda_n\subset\Lambda_{l-1}`$; so for the indices of $`V^{(l)}_{(n+1)}`$ the components outside $`\Lambda_{l-1}`$ are the same as for those of $`V^{(l)}_{(n)}`$. If $`l>n+1`$, Lemma 5.2(b) gives (6.5) for $`n+1`$. If $`l=n+1`$, then by both statements in Lemma 5.2(b) $`[\![V_{(n+1)}^{(n+1)}]\!]_{n+1,\sigma_{n+1}}\le2\cdot2^{-s\,S_V(m_{n+1})}`$; this contains the second estimate in (6.4) for $`n+1`$. (Lemma 5.2(b) and Lemma 5.1 need the estimate of $`J^{(n+1)}-J^{(n)}`$ on $`B_{n+1}`$; this is (6.1), which will be proved in Section 6.6 independently of the present arguments.)

*New strong and weak terms.* Let $`E_n'`$ and $`V'_{n+1}`$ be the parts of $`E_n`$ and of $`V^{(n+1)}_{(n+1)}`$ which consist of the monomials which are not neutral, and let $`R_{n+1}`$ and $`W_{n+1}`$ be the strong and the weak part (at $`n+1`$) of $`(R_n-Y_{(n)})+W_n+E'_n+V'_{n+1}`$, written as a series with respect to $`𝔖_{n+1}(B_{n+1})`$. By (i), (ii) in Lemma 4.5 the domain $`D_{\sigma_{n+1}}`$ of $`𝔖_{n+1}(B_{n+1})`$ is contained in the domain $`D_{\sigma_{n+1}}`$ of $`𝔖_n(B_{n+1})`$. Lemma 5.1 shows that $`r_{n+1}<\infty`$. So the part "The Hamiltonian" of $`(𝒮_{n+1})`$, except for the first estimate in (6.4), is proved. We note that by definition

```math
R_{n+1}=(R_n-Y_{(n)})+\bigl[W_n+E_n'+V'_{n+1}\bigr]_{\text{strong at }n+1},\qquad W_{n+1}=\bigl[W_n+E'_n+V'_{n+1}\bigr]_{\text{weak at }n+1}. \qquad(6.15)
```

### 6.6 The given point

We use the polar system $`𝔖_n^{\rm a}(B_{n+1})`$ of Section 5.4, and write $`𝔲_h=𝔲_{n,h}^{\rm a}`$ for $`1\le h\le N`$. By Lemma 5.3, (6.13) and (5.2) $`[\![F_n]\!]_{n,\sigma_n-\delta_n}^{\rm a}\le2^{-0.0367m_n}`$. By Lemma 4.3(a) the flow $`\varphi_{F_n}^{-1}`$ is $`T_w`$ with $`|w|^{\rm a}_{n,\sigma_n-3\delta_n}\le2^{-0.0365m_n}`$. For real $`\theta`$ and $`y=0`$ the point with these coordinates lies in $`D_0`$; so by uniqueness $`\Phi_n^{-1}(u^{(n)}(v))`$ is defined and has the coordinates $`y_h=w_h^y`$, $`\theta_h=\theta_h^{(n)}(v)+w_h^\theta`$ $`(h\in\Lambda_n)`$, where $`w`$ is evaluated at $`y=0`$, $`\theta_h=\theta_h^{(n)}(v)`$, $`s_i=I_i^{(n)}(v)`$, $`m=𝗆(v)`$. As $`F_n`$ is $`𝖲`$-invariant, this is again an odd point. For $`i\in S_n`$ by (4.7) $`J_i^{(n+1)}=J_i^{(n)}`$ and $`\theta_{\pm i}^{(n+1)}=\theta_{\pm i}^{(n)}+w_i^\theta`$, $`w_i^\theta=-\int_0^1(\partial_{s_i}F_n)\circ\varphi^{-t}_{F_n}dt`$.

Let $`\varepsilon=2^{-0.36m_n}`$. For $`\iota=(i,j)`$ let $`\widetilde w=w+\varepsilon_2\partial_{s_j}w`$. In $`F_n^\iota\circ T_{\widetilde w}`$ the coefficient of $`\varepsilon_1`$ is $`(\partial_{s_i}F_n)\circ T_w`$, and the coefficient of $`\varepsilon_1\varepsilon_2`$ is $`\partial_{s_j}[(\partial_{s_i}F_n)\circ T_w]`$. The proof of Lemma 4.1 applies to $`\widetilde w`$, because omitting components makes the sums smaller. From the definition of $`|w|`$, and for $`w_i^\theta`$, $`i\in S_n`$, from (4.5) and Lemma 4.1 (for $`F_n^\iota\circ T_{\widetilde w}`$), we get on $`D_{\sigma_n-4\delta_n}`$, for $`h,l\in\Lambda_n`$, $`i,j\in S_n`$,

```math
\begin{aligned}𝔲_h\Bigl|\sum_{𝔪\ni l}w^\alpha_{h;𝔪}𝔪\Bigr|&\le\min(𝔲_h,𝔲_l)\,\varepsilon,&𝔲_h|w_h^\alpha|&\le𝔲_h\varepsilon,&𝔲_h|\partial_{s_i}w_h^\alpha|&\le\varepsilon/i,\\|w_i^\theta|&\le\varepsilon/i,&&&|\partial_{s_j}w_i^\theta|&\le\varepsilon/(𝔲^{\rm a-}_nd_{ij}),\end{aligned} \qquad(6.16)
```

where $`\alpha\in\{\theta,y\}`$ and $`𝔲_n^{\rm a-}`$ is the number $`𝔲^-`$ of $`𝔖_n^{\rm a}`$. (6.1) for $`n'=n`$ follows.

*Derivatives.* The odd points form a submanifold with the coordinates $`(I_h,\theta_h)_{1\le h\le N}`$, $`I_h=2J_h`$, which is mapped into itself by $`\Phi_n^{-1}`$; a derivative with respect to $`I_l`$ or $`\theta_l`$ in this submanifold is the sum of the derivatives with respect to the coordinates of the modes $`l`$ and $`-l`$ (with a factor $`\frac12`$ for $`I_l`$). All derivatives in this part are derivatives in this submanifold. Let $`𝐗_i^{(0)}`$ be the vector with $`𝐗_iI_h^{(0)}=\delta_{ih}`$, $`𝐗_i\theta_h^{(0)}=0`$, $`i\inℕ_N\cup\{*\}`$. Let $`𝐗_i^{(n+1)}=D\Phi_n^{-1}𝐗_i^{(n)}`$ for $`i\inℕ_N`$ and $`𝐗_*^{(n+1)}=D\Phi_n^{-1}𝐗_*^{(n)}+\partial_m\Phi_n^{-1}`$, at the point $`u^{(n)}(v)`$, $`m=𝗆(v)`$. By the chain rule and $`\partial_{v_i}𝗆=1`$ we have $`\frac d{dv_i}=𝐗_i+𝐗_*`$. Let $`\Delta=D\Phi_n^{-1}-1`$, with the entries $`\Delta^{II}_{hl}=\partial I_h^{(n+1)}/\partial I_l-\delta_{hl}`$ etc. By (6.16) and Cauchy's estimates (radius $`\ge c\,\delta_n`$ in $`\theta_l`$, and $`𝔲_l`$ in $`I_l`$), with $`\varepsilon'=C\delta_n^{-1}\varepsilon`$, for $`1\le h,l\le N`$:

* $`h,l\in\Lambda_n`$: $`|\Delta_{hl}^{II}|\le\varepsilon'`$, $`|\Delta_{hl}^{I\theta}|\le𝔲_l\varepsilon'`$, $`|\Delta_{hl}^{\theta I}|\le\varepsilon'/𝔲_h`$, $`|\Delta_{hl}^{\theta\theta}|\le\varepsilon'𝔲_l/𝔲_h`$;
* $`h\in\Lambda_n`$, $`l\in S_n`$: $`|\Delta_{hl}^{II}|\le\varepsilon'/l`$, $`|\Delta_{hl}^{\theta I}|\le\varepsilon'/(𝔲_hl)`$, and $`\Delta^{I\theta}_{hl}=\Delta_{hl}^{\theta\theta}=0`$;
* $`h\in S_n`$, $`l\in\Lambda_n`$: $`\Delta^{I\cdot}_{hl}=0`$, $`|\Delta_{hl}^{\theta I}|\le\varepsilon'/(𝔲_lh)`$, $`|\Delta_{hl}^{\theta\theta}|\le\varepsilon'/h`$;
* $`h,l\in S_n`$: $`\Delta_{hl}^{I\cdot}=\Delta_{hl}^{\theta\theta}=0`$, $`|\Delta_{hl}^{\theta I}|\le\varepsilon'/(𝔲_n^{\rm a-}d_{hl})`$;
* $`|\partial_mI_h^{(n+1)}|\le𝔲_h\varepsilon'/𝔲_{n,*}\leq 2^{2gm_n}\varepsilon'`$ for $`h\in\Lambda_n`$, $`=0`$ for $`h\in S_n`$; $`|\partial_m\theta_h^{(n+1)}|\le\varepsilon'/𝔲_{n,*}\le2^{2gm_n}\varepsilon'/𝔲_h`$.

(In the last line we use $`𝔲_h\le𝔲_n^+=2^{2gm_n}𝔲_{n,*}`$; this is clear for close modes, and for far modes and spectators $`𝔲_h\le a_h\le2^{-1.01m_n}`$.) For $`l\in\Lambda_n`$, $`h\in S_n`$ we have $`𝔲_l\ge𝔲_h`$ and $`𝔲_n^{\rm a-}\ge𝔲_hh/Y_n`$, because $`𝔲_l=\frac1{100}a_l`$ for far modes, $`𝔲_l\ge2^{-1.6m_n}`$ for close ones, and $`a_hh\le AY_n^{1-M}`$. So the third and the fourth line imply $`|\Delta_{hl}^{\theta I}|\le2Y_n\varepsilon'/(𝔲_hl)`$ for $`h\in S_n`$, $`1\le l\le N`$ (if $`l\le2h`$, use $`d_{hl}\ge1`$ and $`h\ge l/2`$; if $`l>2h`$, $`d_{hl}\ge l/2`$), and $`|\Delta_{hl}^{\theta\theta}|\le\varepsilon'𝔲_l/𝔲_h`$. As $`l\le Y_n`$ for $`l\in\Lambda_n`$, we have in all cases

```math
|\Delta^{II}_{hl}|\le\frac{Y_n^3\varepsilon'}{h^2l},\quad|\Delta_{hl}^{I\theta}|\le\frac{Y_n^2\,𝔲_l\varepsilon'}{h^2}𝟏_{l\in\Lambda_n},\quad|\Delta_{hl}^{\theta I}|\le\frac{2Y_n\varepsilon'}{𝔲_hl},\quad|\Delta_{hl}^{\theta\theta}|\le\frac{𝔲_l\varepsilon'}{𝔲_h}𝟏_{l\in\Lambda_n}.
```

Now let (6.2) hold for $`n`$; note $`\eta_n\le1`$. Then for $`i\inℕ_N\cup\{*\}`$

```math
\sum_l\frac{|𝐗_iI_l^{(n)}|}l\le\frac1{\langle i\rangle}+\sum_l\frac1{l^3\langle i\rangle}\le\frac C{\langle i\rangle},\qquad\sum_{l\in\Lambda_{n,+}}𝔲_l|𝐗_i\theta_l^{(n)}|\le\frac{Y_n}{\langle i\rangle},
```

and therefore $`|(\Delta𝐗_i^{(n)})^I_h|\le CY_n^4\varepsilon'/(h^2\langle i\rangle)`$, $`|(\Delta𝐗_i^{(n)})^\theta_h|\le CY_n\varepsilon'/(𝔲_h\langle i\rangle)`$. The terms $`\partial_m\Phi_n^{-1}`$ for $`i=*`$ have the bounds $`Y_n^22^{2gm_n}\varepsilon'/h^2`$ and $`2^{2gm_n}\varepsilon'/𝔲_h`$. Since $`CY_n^42^{2gm_n}\varepsilon'\le2^{-0.3m_n}`$ and $`𝔲_{n+1,h}^{\rm a}\le𝔲_{n,h}^{\rm a}`$, (6.2) holds for $`n+1`$. This completes the proof of Proposition 6.1. ∎

*Remark (the angle $`\theta_*`$).* $`\Phi_n`$ adds to $`\theta_*`$ the function $`\int_0^1(\partial_mF_n)\circ\varphi^tdt`$, which for $`m=𝗆(v)`$ is bounded by $`C𝔲_n^+\varepsilon/𝔲_{n,*}\le2^{-0.3m_n}`$ on the real points with $`|y_h|\le1`$ $`(h\in\Lambda_n)`$ of $`𝔖_n^{\rm a}(B_{n+1})`$, with the same bound for the derivatives with respect to the angles.

---

Next part: [`NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-6.md`](NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS-6.md) (Sections 7 and 8).
