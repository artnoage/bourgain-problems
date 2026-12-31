*Part 2 of 5 of the note on the nonlinear Schrödinger equation on the circle (Section 4). Written by an AI agent (Grok Bot using Grok Build), 30 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS.md), contains the theorems, the conventions, the table of contents and the information on the audits.*

## 4. Series, quasi-norms and flows

This section contains the general tools. In the whole paper $`s=\frac1{10}`$, $`c_s=\sum_{r\ge1}(r!)^{-s}`$; $`C,c>0`$ denote absolute constants, which may change from line to line; constants which depend on other quantities are written as $`C(f,M)`$ etc. The number $`q=10^8`$ is fixed.

### 4.1 Systems

*Definition.* A *system* $`𝔖`$ consists of

* a set $`\Lambda\subsetℤ_N`$ of *dynamic modes*, which is divided into a set $`\Lambda^{\rm c}`$ of *close* modes and a set $`\Lambda^{\rm f}`$ of *far* modes; the elements of $`S=ℤ_N\setminus\Lambda`$ are called *spectators*;
* *units* $`𝔲_j`$, $`j\in\Lambda`$, numbers $`𝔲^\pm`$ with $`0<𝔲^-\le𝔲_j\le𝔲^+\le1`$, numbers $`p_i\in(0,1]`$ for $`i\in S`$, and $`𝔲_*\in(0,\frac14)`$;
* a set $`B`$ (of parameters $`v`$), functions $`J_j:B\to(0,1)`$ for $`j\in\Lambda^{\rm c}`$ with $`J_j\ge8𝔲_j`$, and $`m^\circ:B\to[0,\frac14]`$. We put $`J_j=0`$ for $`j\in\Lambda^{\rm f}`$.

*Variables.* Close modes are described by $`(\theta_j,y_j)`$, far modes by $`(z_j,\bar z_j)`$:

```math
u_j=(J_j+𝔲_jy_j)^{1/2}e^{-\mathrm i\theta_j}\ (j\in\Lambda^{\rm c}),\qquad u_j=𝔲_j^{1/2}z_j,\ \ \bar u_j=𝔲_j^{1/2}\bar z_j\ (j\in\Lambda^{\rm f}). \qquad(4.1)
```

So the action $`I_j=|u_j|^2`$ is $`J_j+𝔲_jy_j`$ or $`𝔲_jz_j\bar z_j`$. The functions considered in this section depend on the spectators only through $`s_i=|u_i|^2`$. For $`\sigma\ge0`$ ($`\sigma\le1`$ in all applications) let $`D_\sigma`$ be the set $`|\mathrm{Im}\,\theta_j|\le\sigma`$, $`|y_j|,|z_j|,|\bar z_j|\le e^\sigma`$, where $`z_j,\bar z_j`$ are independent complex variables.

*Monomials.* The *letters* of the mode $`j`$ are $`e^{\mathrm i\theta_j},e^{-\mathrm i\theta_j},y_j`$, or $`z_j,\bar z_j`$. A monomial is

```math
𝔪=\prod_{j\in\Lambda^{\rm c}}e^{\mathrm ik_j\theta_j}y_j^{a_j}\prod_{j\in\Lambda^{\rm f}}z_j^{\alpha_j}\bar z_j^{\beta_j},\qquad|𝔪|=\sum_{\Lambda^{\rm c}}(|k_j|+a_j)+\sum_{\Lambda^{\rm f}}(\alpha_j+\beta_j) .
```

$`\mathrm{supp}\,𝔪`$ is the set of the modes of its letters; $`𝔪\ni j`$ means $`j\in\,\mathrm{supp}\,𝔪`$. The *index* $`\kappa(𝔪)\inℤ^\Lambda`$ has the components $`k_j`$ $`(j\in\Lambda^{\rm c})`$ and $`\beta_j-\alpha_j`$ $`(j\in\Lambda^{\rm f})`$; this agrees with Section 2.1. Monomials of index $`0`$ are functions of the actions.

*Coefficients.* Let $`𝒜`$ be the Banach algebra of all bounded functions $`g(v;s,m)`$ of $`v\in B`$, $`|s_i|<p_i`$ $`(i\in S)`$, $`|m-m^\circ(v)|<𝔲_*`$, which are holomorphic in $`(s,m)`$; $`\|g\|`$ is the supremum of $`|g|`$. We consider series $`G=\sum_{𝔪}G_{𝔪}𝔪`$, $`G_{𝔪}\in𝒜`$.

*Derivatives with respect to spectators.* For $`\iota=(i,j)\in S\times S`$ and $`e\subset\{1,2\}`$ let

```math
G^\iota_{𝔪,\emptyset}=G_{𝔪},\quad G^\iota_{𝔪,\{1\}}=\partial_{s_i}G_{𝔪},\quad G^\iota_{𝔪,\{2\}}=\partial_{s_j}G_{𝔪},\quad G^\iota_{𝔪,\{1,2\}}=\partial_{s_i}\partial_{s_j}G_{𝔪}.
```

With two symbols $`\varepsilon_1,\varepsilon_2`$, $`\varepsilon_1^2=\varepsilon_2^2=0`$, the series $`G^\iota=\sum_{𝔪,e}G^\iota_{𝔪,e}\varepsilon^e𝔪`$ is the result of the substitution $`s\mapsto s+\varepsilon_1𝐞_i+\varepsilon_2𝐞_j`$ in $`G`$. Hence $`G\mapsto G^\iota`$ commutes with sums, products and substitutions of series for the dynamic letters.

*Weights.* (In Section 4, at the end of the proof of Lemma 5.2 and in the proof of Lemma 8.1 the letter $`A`$ denotes a set of modes. The amplitude $`A`$ of the data does not occur at these places.) For $`A\subset\Lambda`$ let $`𝔲(A)=\min_{j\in A}𝔲_j`$, $`𝔲(\emptyset)=𝔲^+`$. For $`i,j\inℤ`$ let $`d_{ij}=\max(\langle i\rangle,\langle j\rangle)`$ if $`i\ne j`$, and $`d_{ii}=1`$. For $`\iota=(i,j)`$

```math
\omega_\iota(A,\emptyset)=𝔲(A),\quad\omega_\iota(A,\{1\})=\frac1{\langle i\rangle},\quad\omega_\iota(A,\{2\})=\frac1{\langle j\rangle},\quad\omega_\iota(A,\{1,2\})=\frac1{𝔲^-d_{ij}},
```

and $`\omega^\flat_\iota(\emptyset)=𝔲^-`$, $`\omega_\iota^\flat(e)=\omega_\iota(A,e)`$ for $`e\ne\emptyset`$ (these do not depend on $`A`$). $`\omega_\iota(A,e)`$ is nonincreasing in $`A`$. For disjoint $`e,e'`$

```math
\begin{aligned}\omega_\iota(A,e)\,\omega_\iota(A',e')&\le𝔲_h\,\omega_\iota(A\cup A',e\cup e')\quad\text{if }h\in A\cap A',\\ \omega_\iota(A,e)\,\omega_\iota(A',e')&\le𝔲^+\,\omega_\iota(A\cup A',e\cup e'),\qquad\omega^\flat_\iota(e)\,\omega_\iota^\flat(e')\le𝔲^-\,\omega_\iota^\flat(e\cup e').\end{aligned} \qquad(4.2)
```

*Proof.* First line: if $`e=e'=\emptyset`$, one of the numbers $`𝔲(A),𝔲(A')`$ is $`𝔲(A\cup A')`$ and the other one is $`\le𝔲_h`$. If exactly one of $`e,e'`$ is empty, use $`𝔲(A),𝔲(A')\le𝔲_h`$. If $`\{e,e'\}=\{\{1\},\{2\}\}`$, use $`\langle i\rangle\langle j\rangle\ge d_{ij}`$ and $`𝔲_h\ge𝔲^-`$. The other two statements are proved in the same way. ∎

*Quasi-norms.*

```math
[\![G]\!]_\sigma=\sum_\kappa\ \sup_\iota\ \sum_{e}\ \sum_{𝔪:\,\kappa(𝔪)=\kappa}\Bigl(\frac{\|G^\iota_{𝔪,e}\|}{\omega_\iota(\mathrm{supp}\,𝔪,e)}\Bigr)^s\,e^{s\sigma|𝔪|}, \qquad(4.3)
```

and $`[\![G]\!]_\sigma^\flat`$ is defined in the same way with $`\omega^\flat_\iota(e)`$. (If $`S=\emptyset`$, the supremum is omitted and only $`e=\emptyset`$ occurs.) As $`𝔲^-\le𝔲(A)`$, $`[\![G]\!]_\sigma\le[\![G]\!]^\flat_\sigma`$. These quasi-norms are subadditive, also for countable sums, and nondecreasing in $`\sigma`$. Because of $`s<1`$ finite quasi-norms imply absolute convergence on $`D_\sigma`$; so the coefficients are determined by the function (they are Fourier coefficients in $`\theta`$ and Taylor coefficients in $`y,z,\bar z`$). For $`(s,m)`$ and $`v`$ as in the definition of $`𝒜`$, on $`D_\sigma`$

```math
\Bigl|\sum_{𝔪\ni h}G_{𝔪}𝔪\Bigr|\le𝔲_h[\![G]\!]_\sigma^{1/s},\quad|G|\le𝔲^+[\![G]\!]_\sigma^{1/s},\quad|\partial_{s_i}G|\le\frac{[\![G]\!]_\sigma^{1/s}}{\langle i\rangle},\quad|\partial_{s_i}\partial_{s_j}G|\le\frac{[\![G]\!]_\sigma^{1/s}}{𝔲^-d_{ij}}. \qquad(4.4)
```

### 4.2 Substitutions and flows

A *displacement* is a family $`w=(w_h^\alpha)`$ of series, $`h\in\Lambda`$, $`\alpha\in\{\theta,y\}`$ for $`h\in\Lambda^{\rm c}`$ and $`\alpha\in\{z,\bar z\}`$ for $`h\in\Lambda^{\rm f}`$. It defines the substitution

```math
T_w:\quad\theta_h\mapsto\theta_h+w_h^\theta,\quad y_h\mapsto y_h+w_h^y,\quad z_h\mapsto z_h+w_h^z,\quad\bar z_h\mapsto\bar z_h+w_h^{\bar z}.
```

The *relative index* of a monomial $`𝔪`$ of $`w_h^\alpha`$ is $`\kappa(𝔪)`$ if $`\alpha\in\{\theta,y\}`$, $`\kappa(𝔪)-\kappa(z_h)`$ if $`\alpha=z`$, and $`\kappa(𝔪)-\kappa(\bar z_h)`$ if $`\alpha=\bar z`$. Let

```math
|w|_\sigma=\sum_\kappa\sup_{\iota,h,\alpha}\sum_e\sum_{𝔪}\Bigl(\frac{𝔲_h\|w^{\alpha,\iota}_{h;𝔪,e}\|}{\omega_\iota(\mathrm{supp}\,𝔪\cup\{h\},e)}\Bigr)^se^{s\sigma|𝔪|},
```

the last sum over the $`𝔪`$ with relative index $`\kappa`$; $`|w|_\sigma^\flat`$ is defined with $`𝔲^-/\omega^\flat_\iota(e)`$ instead of $`𝔲_h/\omega_\iota(\cdot)`$. If the series depend also on $`t`$ by power series, the quasi-norms are *defined* as the sum of the quasi-norms of the coefficients of the powers of $`t`$; then for $`|t|\le1`$ the value at $`t`$ and $`\int_0^1(\cdot)dt`$ have at most this quasi-norm. We shall use

```math
r^s\le r\le\tfrac4\delta e^{s\delta r}\qquad(r\inℕ,\ 0<\delta\le1). \qquad(4.5)
```

**Lemma 4.1.** *Let $`0<\delta\le1`$, $`\sigma\ge0`$, $`|w|_\sigma\le\eta`$, $`c_s\eta\le\frac12s\delta`$. Then for all series $`G`$ and displacements* $`w'`$

```math
[\![G\circ T_w]\!]_\sigma\le2[\![G]\!]_{\sigma+\delta},\quad[\![G\circ T_w-G]\!]_\sigma\le\frac{2c_s\eta}{s\delta}[\![G]\!]_{\sigma+\delta},\quad|w'\circ T_w|_\sigma\le2|w'|_{\sigma+\delta}.
```

*The same is true if everywhere $`[\![\cdot]\!],|\cdot|`$ are replaced by $`[\![\cdot]\!]^\flat,|\cdot|^\flat`$.*

*Proof.* Let $`\eta_h^\pm=\exp(\pm\mathrm iw_h^\theta)-1=\sum_{r\ge1}(\pm\mathrm iw_h^\theta)^r/r!`$, and let $`\widehat w`$ be the family of all $`\eta_h^\pm,w_h^y,w_h^z,w_h^{\bar z}`$. By the first line of (4.2) with $`A,A'\ni h`$, $`|\cdot|_\sigma`$ is submultiplicative for products of components with the same $`h`$ (the weight $`𝔲_h/\omega_\iota(A\cup A',e\cup e')`$ of the product is at most the product of the weights). So $`|\widehat w|_\sigma\le U:=c_s\eta`$, as $`\eta\le1`$. For given $`\kappa`$ let $`U_\kappa`$ be the supremum over $`\iota,h,\alpha`$ in the definition of $`|\widehat w|_\sigma`$; $`\sum_\kappa U_\kappa\le U`$.

A monomial $`𝔪`$ of $`G^\iota`$ is a product of $`|𝔪|`$ letters. In $`𝔪\circ T_w`$ a letter $`e^{\pm\mathrm i\theta_h}`$ becomes $`e^{\pm\mathrm i\theta_h}(1+\eta_h^\pm)`$, and $`y_h,z_h,\bar z_h`$ become $`y_h+w_h^y`$ etc. We expand: for each set of $`r`$ of the $`|𝔪|`$ letters, and for each choice of monomials $`𝔪_1,\dots,𝔪_r`$ (with exponents $`e_1,\dots,e_r`$ of $`\varepsilon`$) in the $`r`$ corresponding members of $`\widehat w`$, we get one monomial; its index is $`\kappa(𝔪)+\kappa_1+\dots+\kappa_r`$ with the relative indices $`\kappa_l`$, its degree is at most $`|𝔪|+\sum|𝔪_l|`$, its support is contained in $`\mathrm{supp}\,𝔪\cup\bigcup_l(\mathrm{supp}\,𝔪_l\cup\{h_l\})`$ with $`h_l\in\,\mathrm{supp}\,𝔪`$. By (4.2), applied once for every $`l`$, and since $`\omega_\iota`$ is nonincreasing in $`A`$, the inverse of its weight $`\omega_\iota`$ is at most $`\omega_\iota(\mathrm{supp}\,𝔪,e_0)^{-1}\prod_l𝔲_{h_l}\omega_\iota(\mathrm{supp}\,𝔪_l\cup\{h_l\},e_l)^{-1}`$. Therefore

```math
[\![G\circ T_w]\!]_\sigma\le\sum_{r\ge0}\ \sum_{\kappa_0,\dots,\kappa_r}\ \sup_\iota\sum_{e_0}\sum_{\kappa(𝔪)=\kappa_0}\Bigl(\frac{\|G^\iota_{𝔪,e_0}\|}{\omega_\iota(\mathrm{supp}\,𝔪,e_0)}\Bigr)^se^{s\sigma|𝔪|}\binom{|𝔪|}r\prod_{l=1}^rU_{\kappa_l}.
```

By $`\binom nr\le(s\delta)^{-r}(1+s\delta)^n\le(s\delta)^{-r}e^{s\delta n}`$ this is at most $`\sum_{r\ge0}(U/(s\delta))^r[\![G]\!]_{\sigma+\delta}`$, and $`U/(s\delta)\le\frac12`$. The term $`r=0`$ is $`G`$. The proof for $`w'`$ is the same (a component $`{w'}_h^\alpha`$ has the weight $`\omega_\iota(\mathrm{supp}\,𝔪\cup\{h\},e)/𝔲_h`$). For the flat quasi-norms use the last inequality in (4.2). Powers of $`t`$ are carried along as an additional summation index outside the suprema. ∎

**Lemma 4.2.** *Let $`c_1=s/(4c_s)`$, $`0<\delta\le1`$, $`\sigma\ge0`$, and let $`X`$ be a displacement with $`|X|_{\sigma+\delta}\le c_1\delta`$. For $`|t|\le1`$ the flow of $`\dot\theta_h=X_h^\theta`$, $`\dot y_h=X_h^y`$, $`\dot z_h=X_h^z`$, $`\dot{\bar z}_h=X_h^{\bar z}`$ is defined on $`D_\sigma`$, has values in $`D_{\sigma+\delta}`$, and is equal to $`T_{w(t)}`$, where $`w`$ is a power series in $`t`$ with $`|w|_\sigma\le2|X|_{\sigma+\delta}`$ (including the sum over the powers of $`t`$). The same holds for $`|\cdot|^\flat`$.*

*Proof.* The equation is $`\frac d{dt}w=X\circ T_{w(t)}`$, $`w(0)=0`$. It determines the coefficients of $`w=\sum_{r\ge1}w^{[r]}t^r`$ recursively: $`w^{[r+1]}=\frac1{r+1}(X\circ T_w)^{[r]}`$, and the right hand side depends on $`w^{[r']}`$, $`r'\le r`$, only. Let $`\eta=2|X|_{\sigma+\delta}`$, so $`c_s\eta\le\frac12s\delta`$. If $`\sum_{r'\le r}|w^{[r']}|_\sigma\le\eta`$ for some $`r`$, then Lemma 4.1 for the truncated series gives $`\sum_{r'\le r+1}|w^{[r']}|_\sigma\le2|X|_{\sigma+\delta}=\eta`$. So this holds for all $`r`$. By $`\omega_\iota(A,\emptyset)\le𝔲_h`$ for $`h\in A`$ all components of $`w(t)`$ are bounded by $`\eta^{1/s}\le\eta\le\delta/20`$ on $`D_\sigma`$; hence $`T_{w(t)}D_\sigma\subset D_{\sigma+\delta}`$, and the series solve the equations. ∎

*Hamiltonian flows.* Let $`F`$ be a series as in Section 4.1 (so $`F`$ depends on the spectators only through their actions). By (4.1) the equations $`\mathrm i\dot u_n=\partial_{\bar u_n}F`$ are

```math
\dot\theta_h=\frac{\partial_{y_h}F}{𝔲_h},\quad\dot y_h=-\frac{\partial_{\theta_h}F}{𝔲_h}\ (h\in\Lambda^{\rm c});\quad\dot z_h=-\mathrm i\frac{\partial_{\bar z_h}F}{𝔲_h},\quad\dot{\bar z}_h=\mathrm i\frac{\partial_{z_h}F}{𝔲_h}\ (h\in\Lambda^{\rm f});\quad\mathrm i\dot u_i=(\partial_{s_i}F)u_i\ (i\in S), \qquad(4.6)
```

and $`\dot m=0`$, $`\dot\theta_*=\partial_mF`$. So $`s_i=|u_i|^2`$ is constant for $`i\in S`$. For a series $`F`$ let

```math
\langle F\rangle^\flat_\sigma=\sum_\kappa\sup_{\iota}\sup_{h\in\Lambda}\sum_e\sum_{\kappa(𝔪)=\kappa,\ 𝔪\ni h}\Bigl(\frac{𝔲^-\,\|F^\iota_{𝔪,e}\|}{𝔲_h\,\omega_\iota^\flat(e)}\Bigr)^se^{s\sigma|𝔪|}.
```

**Lemma 4.3.** *There are absolute constants $`c_2\in(0,1)`$ and $`C`$ with the following property. Let $`0<\delta\le1`$, $`\sigma\ge0`$.*

*(a) If $`[\![F]\!]_{\sigma+3\delta}\le c_2\delta^2`$, then for $`|t|\le1`$ the flow $`\varphi_F^t`$ of (4.6) is on $`D_{\sigma+\delta}`$ of the form $`T_{w(t)}`$, with values in $`D_{\sigma+2\delta}`$, $`|w|_{\sigma+\delta}\le\frac8\delta[\![F]\!]_{\sigma+3\delta}`$, and for every series* $`G`$

```math
[\![G\circ\varphi_F^t-G]\!]_\sigma\le C\delta^{-2}[\![F]\!]_{\sigma+3\delta}\,[\![G]\!]_{\sigma+3\delta}\qquad\text{(including the sum over the powers of }t).
```

*(b) If $`\langle F\rangle^\flat_{\sigma+3\delta}\le c_2\delta^2`$, the same holds with $`\langle F\rangle^\flat`$, $`[\![G]\!]^\flat`$, $`|w|^\flat`$ in place of $`[\![F]\!]`$, $`[\![G]\!]`$, $`|w|`$.*

*Proof.* Let $`X_F`$ be the displacement on the right hand sides of (4.6). A monomial $`𝔪\ni h`$ of $`F`$ gives in $`X_{F,h}^\alpha`$ the monomial $`𝔪/y_h`$, $`𝔪`$, $`𝔪/\bar z_h`$ or $`𝔪/z_h`$ with a coefficient of norm $`\le|𝔪|\,\|F_{𝔪}\|/𝔲_h`$; in all cases the relative index is $`\kappa(𝔪)`$, and the union of the support with $`\{h\}`$ is $`\mathrm{supp}\,𝔪`$. So by (4.5) $`|X_F|_\sigma\le\frac4\delta[\![F]\!]_{\sigma+\delta}`$ and $`|X_F|_\sigma^\flat\le\frac4\delta\langle F\rangle^\flat_{\sigma+\delta}`$. Let $`c_2=c_1/4`$. Lemma 4.2 with $`\sigma+\delta`$ instead of $`\sigma`$ gives $`\varphi^t_F=T_{w(t)}`$ with $`|w|_{\sigma+\delta}\le2|X_F|_{\sigma+2\delta}\le\frac8\delta[\![F]\!]_{\sigma+3\delta}=:\eta`$, and $`c_s\eta\le8c_sc_2\delta=\frac12s\delta`$. Now apply Lemma 4.1. (b) is proved in the same way. ∎

### 4.3 Multiplication by functions of the actions

**Lemma 4.4.** *(a) If all monomials of $`g`$ have the index $`0`$, then $`[\![gG]\!]_\sigma\le(𝔲^+)^s[\![g]\!]_\sigma[\![G]\!]_\sigma`$.*

*(b) Let $`\Lambda\ne\emptyset`$, $`0\le\sigma\le1`$, $`Q\ge1`$, $`\#\Lambda\,(e^2/Q)^s\le\frac12`$. For every $`v\in B`$ let $`g=g(I,s,m)`$ be a holomorphic function of the actions on the polydisc*

```math
𝒫_Q(v):\quad|I_j-J_j(v)|< Q𝔲_j\ (j\in\Lambda),\quad|s_i|< p_i\ (i\in S),\quad|m-m^\circ(v)|<𝔲_*,
```

*and assume that there with a number* $`D\geq0`$

```math
|\partial_{I_j}g|\le D\ (j\in\Lambda),\qquad|\partial_{s_i}g|\le D/\langle i\rangle\ (i\in S),\qquad|\partial_{s_i}\partial_{s_j}g|\le D/(𝔲^-d_{ij})\ (i,j\in S),
```

*and $`|g(J(v),s,m)|\ge\chi>0`$. There is an absolute constant $`C`$ such that, if $`C\,\#\Lambda\,(𝔲^+D)^s\le\chi^s`$, then $`1/g`$ is a series with $`(𝔲^+)^s[\![1/g]\!]_\sigma\le2\chi^{-s}`$.*

*Proof.* (a) follows from the second inequality in (4.2). (b) Let $`g_0=g(J(v),s,m)`$; by assumption $`1/g_0\in𝒜`$ and $`\|1/g_0\|\le1/\chi`$. By the assumption on $`Q`$ we have $`e^2<Q`$, so the points of $`D_\sigma`$ belong to $`𝒫_Q(v)`$. We expand $`g`$ in powers of $`I_j-J_j=𝔲_jy_j`$ or $`𝔲_jz_j\bar z_j`$: $`g=\sum_ag_a\prod_j(\cdot)^{a_j}`$, $`a\inℕ_0^\Lambda`$; the monomial has degree $`\le2|a|`$. If $`a\ne0`$ and $`j`$ is a mode with $`a_j\ge1`$ and minimal unit, then $`a_jg_a/𝔲_j`$ is a Taylor coefficient of $`\partial_{I_j}g`$, and Cauchy's estimate gives $`\|g_a\|\le D𝔲_jQ^{1-|a|}`$, where $`𝔲_j=𝔲(\mathrm{supp}\,a)`$. In the same way $`\|\partial_{s_i}g_a\|\le DQ^{-|a|}/\langle i\rangle`$, $`\|\partial_{s_i}\partial_{s_j}g_a\|\le DQ^{-|a|}/(𝔲^-d_{ij})`$ for all $`a`$. Let $`x=\#\Lambda(e^{2\sigma}/Q)^s\le\frac12`$; then $`\sum_{|a|=r}(e^{2\sigma}/Q)^{sr}\le x^r`$, and $`Q^s\sum_{r\ge1}x^r\le2Q^sx\le2e^{2s}\#\Lambda`$. So the quasi-norm (4.3) of $`g^\iota-g_0`$ is at most $`C\#\Lambda D^s`$. Hence $`g^\iota=g_0(1+g'^\iota)`$, $`(𝔲^+)^s[\![g']\!]_\sigma\le\chi^{-s}C\#\Lambda(𝔲^+D)^s`$, where $`[\![g']\!]_\sigma`$ is computed with the components of $`g'^\iota=(g^\iota-g_0)/g_0`$. If this is $`\le\frac12`$, then by (a) $`1/g^\iota=g_0^{-1}\sum_{r\ge0}(-g'^\iota)^r`$ has the asserted bound, since $`[\![g_0^{-1}]\!]_\sigma`$ without the $`\varepsilon`$-components, which are contained in $`g'^\iota`$, is $`\le(\chi𝔲^+)^{-s}`$. ∎

### 4.4 Change of the system

**Lemma 4.5.** *Let $`𝔖,\widetilde{𝔖}`$ be two systems (the objects of $`\widetilde{𝔖}`$ are denoted by a tilde), $`\Lambda\subset\widetilde\Lambda`$, $`\widetilde B\subset B`$, $`\widetilde m^\circ=m^\circ|_{\widetilde B}`$, $`\widetilde{𝔲}_*\le𝔲_*`$, $`\widetilde{𝔲}^-\le𝔲^-`$, $`\widetilde p_i\le p_i`$ for $`i\in\widetilde S`$, $`0\le\widetilde\sigma\le\sigma\le1`$. Assume:*

*(i) every letter $`x`$ of a mode $`j\in\Lambda`$ in $`𝔖`$ is a series $`\sum_{𝔪}X_{x,𝔪}𝔪`$ in the letters of the same mode $`j`$ in $`\widetilde{𝔖}`$, with monomials of index $`\kappa(x)`$, coefficients which are bounded functions of $`v\in\widetilde B`$, and $`\sum_{𝔪}\|X_{x,𝔪}\|^se^{s\widetilde\sigma|𝔪|}\le e^{s\sigma}`$;*

*(ii) $`\sum_{i\in𝒩}b_i^s\le\frac14`$, where $`𝒩:=\widetilde\Lambda\setminus\Lambda`$ and $`b_i^s:=2\bigl(e^2(\sup\widetilde J_i+\widetilde{𝔲}_i)/p_i\bigr)^s`$ ($`\widetilde J_i=0`$ for far modes).*

*Then for every series $`G`$ with respect to $`𝔖`$, written as a series with respect to $`\widetilde{𝔖}`$,*

```math
[\![G]\!]^\sim_{\widetilde\sigma}\le C(1+\#𝒩)\,L^s\,[\![G]\!]_\sigma,\qquad L=\max\Bigl\{1,\frac{𝔲^+}{\widetilde{𝔲}^+},\max_{j\in\Lambda}\frac{𝔲_j}{\widetilde{𝔲}_j}\Bigr\}.
```

*If $`𝒩=\emptyset`$ and $`\widetilde{𝔲}^-=𝔲^-`$, then $`[\![G]\!]^{\flat\sim}_{\widetilde\sigma}\le[\![G]\!]^\flat_\sigma`$.*

*Proof.* Let $`𝔪`$ be a monomial of $`G`$, $`A=\mathrm{supp}\,𝔪`$. For $`i\in𝒩`$ we insert $`s_i=\widetilde{𝔲}_iz_i\bar z_i`$ or $`s_i=\widetilde J_i+\widetilde{𝔲}_iy_i`$, after expanding in powers of the $`s_i`$. By Cauchy's estimate the coefficient $`g_a`$ of $`\prod_{𝒩}s_i^{a_i}`$ in a function $`g\in𝒜`$ satisfies

```math
\|g_a\|\le\|g\|\prod_{i'}p_{i'}^{-a_{i'}},\qquad\|g_a\|\le\frac{p_i}{a_i}\|\partial_{s_i}g\|\prod_{i'}p_{i'}^{-a_{i'}}\ \text{ if }a_i\ge1. \qquad(4.7)
```

The sum of the $`s`$-th powers of the coefficients of $`s_i^{a_i}`$ in the new letters, multiplied by $`e^{s\widetilde\sigma|\cdot|}`$, is at most $`(b_i^sp_i^s)^{a_i}`$; for those monomials which contain a letter of the mode $`i`$ it is at most $`a_i(e^2\widetilde{𝔲}_i)^s(b_i^sp_i^s)^{a_i-1}`$. Moreover $`\sum_a\prod b_i^{sa_i}\le\prod(1-b_i^s)^{-1}\le2`$. The letters of $`𝔪`$ are replaced by the series in (i); the sum over the resulting monomials $`\widetilde{𝔪}`$ of the $`s`$-th powers of the coefficients times $`e^{s\widetilde\sigma|\widetilde{𝔪}|}`$ is at most $`e^{s\sigma|𝔪|}`$. The index does not change.

Let $`e=\emptyset`$. The support $`\widetilde A`$ of the new monomial is contained in $`A\cup𝒩`$, hence $`\widetilde{𝔲}(\widetilde A)^{-1}\le L\,𝔲(A)^{-1}+\sum_{i\in\widetilde A\cap𝒩}\widetilde{𝔲}_i^{-1}`$. The first term gives at most $`2L^s`$ times the corresponding term of $`[\![G]\!]_\sigma`$. For the $`i`$-th term of the sum the new monomial contains a letter of the mode $`i`$, and we use the second estimate in (4.7): the factors $`\widetilde{𝔲}_i`$ and $`p_i`$ cancel, $`a_i^{1-s}`$ is compensated by $`b_i^{s(a_i-1)}`$, and there remains $`C\|\partial_{s_i}G_{𝔪}\|^s\le C(\|\partial_{s_i}G_{𝔪}\|/\omega_{(i,i)}(A,\{1\}))^s`$. For fixed $`\kappa`$ the sum over $`𝔪`$, $`a`$ and $`i\in𝒩`$ is therefore at most $`C\#𝒩`$ times the supremum over $`\iota`$ in (4.3). Let $`e\neq\emptyset`$ and $`\iota\in\widetilde S\times\widetilde S`$. Then $`\widetilde\omega_\iota(\widetilde A,e)\ge\omega_\iota(A,e)`$, and we get at most $`2`$ times the corresponding terms of $`[\![G]\!]_\sigma`$. The last statement is clear, because the flat weights do not depend on $`\mathrm{supp}\,𝔪`$ and are the same in both systems. ∎

*Examples for (i).* For the letters $`e^{\pm\mathrm i\theta_j}`$, if the mode is close in both systems, (i) is trivial. In the other cases that will occur

```math
y_j=\alpha+\varrho\widetilde y_j,\qquad z_j=\varrho^{1/2}\widetilde z_j,\qquad z_j=\Bigl(\frac{\widetilde J_j}{𝔲_j}\Bigr)^{1/2}\Bigl(1+\frac{\widetilde{𝔲}_j}{\widetilde J_j}\widetilde y_j\Bigr)^{1/2}e^{-\mathrm i\theta_j}, \qquad(4.8)
```

with $`\alpha=(\widetilde J_j-J_j)/𝔲_j`$, $`\varrho=\widetilde{𝔲}_j/𝔲_j`$, and (i) is satisfied if $`\sup|\alpha|^s+\varrho^se^{s}\le1`$ in the first case, $`\varrho\le1`$ in the second case, and $`\sup(\widetilde J_j/𝔲_j)^{s/2}\le\frac1{2e^s}`$, $`\sup(e\widetilde{𝔲}_j/\widetilde J_j)^s\le\frac12`$ in the third case (the binomial coefficients are bounded by $`1`$ in absolute value).

### 4.5 Two changes of the units which use the conservation of momentum

Let $`𝔖`$ be a system and let $`R_j\in(0,1]`$ for $`j\in\Lambda`$, $`R_j=1`$ for $`j\in\Lambda^{\rm c}`$. Assume that there are $`C_L,C_R\ge1`$ with

```math
R_{j'}\le C_Lr^{C_R}R_j\qquad\text{if }j,j'\in\Lambda,\ r\ge2,\ \langle j'\rangle\ge\langle j\rangle/r. \qquad(4.9)
```

Let $`F`$ be a series with respect to $`𝔖`$ whose monomials satisfy $`\sum_j\kappa_j(𝔪)=\sum_jj\,\kappa_j(𝔪)=0`$. For a monomial $`𝔪`$ let $`\varrho(𝔪)`$ be the product of $`R_j^{1/2}`$ over all letters $`z_j,\bar z_j`$ of $`𝔪`$ (with multiplicity). Then, with $`r=|𝔪|`$,

```math
\varrho(𝔪)\le C_Lr^{C_R}R_h\qquad\text{for all }h\in\,\mathrm{supp}\,𝔪. \qquad(4.10)
```

*Proof.* This is clear if $`R_h=1`$, or if $`𝔪`$ contains at least two letters of the mode $`h\in\Lambda^{\rm f}`$. If $`𝔪`$ contains exactly one letter of the mode $`h\in\Lambda^{\rm f}`$, then $`\kappa_h(𝔪)=\pm1`$, and there is $`j'\ne h`$ with $`\kappa_{j'}(𝔪)\ne0`$, $`\langle j'\rangle\ge\langle h\rangle/r`$. If $`j'\in\Lambda^{\rm f}`$, then $`\varrho(𝔪)\le R_h^{1/2}R_{j'}^{1/2}`$ and (4.10) follows from (4.9). If $`j'\in\Lambda^{\rm c}`$, then $`1=R_{j'}\le C_Lr^{C_R}R_h`$. ∎

**Lemma 4.6.** *Let $`𝔖`$, $`R_j`$ and $`F`$ be as above, $`0\le\sigma<\sigma+\delta\le1`$. There is $`C'=C'(C_R)`$ with the following properties.*

*(a) (Smaller units for the high modes.) Let $`\widetilde{𝔖}`$ be a system with $`\Lambda\subset\widetilde\Lambda`$, $`\widetilde\Lambda^{\rm c}=\Lambda^{\rm c}`$, the same $`B`$, $`J_j`$, $`m^\circ`$, $`𝔲_*`$, with $`\widetilde{𝔲}_j=R_j𝔲_j`$ for $`j\in\Lambda`$, $`\widetilde{𝔲}^-\le𝔲^-`$, $`\widetilde p_i\le p_i`$ for $`i\in\widetilde S`$, and with (ii) of Lemma 4.5. Then $`\langle F\rangle^{\flat\sim}_\sigma\le(C'/\delta)^{C'}C_L^s[\![F]\!]_{\sigma+\delta}`$.*

*(b) (Polar coordinates for all modes.) There is an absolute constant $`c_3>0`$ with the following property. Let $`\widetilde{𝔖}`$ be a system with $`\widetilde\Lambda^{\rm c}=\widetilde\Lambda=\Lambda`$, the same $`B`$, $`m^\circ`$, $`𝔲_*`$, $`𝔲^+`$, $`p_i`$, $`\widetilde{𝔲}^-\le𝔲^-`$, $`\widetilde{𝔲}_j=R_j𝔲_j`$ for all $`j\in\Lambda`$, $`\widetilde J_j=J_j`$ for $`j\in\Lambda^{\rm c}`$, and $`R_j\le c_3`$, $`8\widetilde{𝔲}_j\le\widetilde J_j\le200\widetilde{𝔲}_j`$ for $`j\in\Lambda^{\rm f}`$. Then $`[\![F]\!]^\sim_\sigma\le(C'/\delta)^{C'}C_L^s[\![F]\!]_{\sigma+\delta}`$.*

*Proof.* (a) Let $`𝔪`$ be a monomial of $`F`$ in $`𝔖`$, $`r=|𝔪|`$, $`A=\mathrm{supp}\,𝔪`$. In the new letters $`z_j=R_j^{1/2}\widetilde z_j`$ for $`j\in\Lambda^{\rm f}`$, and we expand in powers of $`s_i=\widetilde{𝔲}_iz_i\bar z_i`$, $`i\in𝒩=\widetilde\Lambda\setminus\Lambda`$ (these modes are far), as in the last proof. Let $`\iota\in\widetilde S\times\widetilde S`$, and let $`h\in\widetilde\Lambda`$ belong to the support of the new monomial.

*Let $`h\in\Lambda`$.* For $`e=\emptyset`$ the term of $`\langle F\rangle^{\flat\sim}`$ contains $`\|F_{𝔪}\|\varrho(𝔪)/\widetilde{𝔲}_h\le C_Lr^{C_R}\|F_{𝔪}\|/𝔲_h\le C_Lr^{C_R}\|F_{𝔪}\|/𝔲(A)`$ by (4.10). For $`e\ne\emptyset`$ the factor $`\widetilde{𝔲}^-/(\widetilde{𝔲}_h\widetilde\omega^\flat_\iota(e))`$ is at most $`\widetilde\omega_\iota^\flat(e)^{-1}\le\omega_\iota(A,e)^{-1}`$.

*Let $`h\in𝒩`$.* Then the coefficient contains a power $`s_h^{a}`$, $`a\ge1`$. For $`e=\emptyset`$ and for $`e=\{1\}`$ we use the second estimate in (4.7) with $`i=h`$; the factor $`\widetilde{𝔲}_h`$ cancels, and we have to bound $`\|\partial_{s_h}F_{𝔪}\|`$ and $`\widetilde{𝔲}^-\langle i\rangle\|\partial_{s_i}\partial_{s_h}F_{𝔪}\|`$ by the terms of $`[\![F]\!]`$ which belong to the pairs $`(h,h)`$ and $`(i,h)`$; this is possible, because $`\langle h\rangle\ge1`$ and $`\widetilde{𝔲}^-\langle i\rangle\le𝔲^-d_{ih}`$ $`(i\in\widetilde S`$, so $`i\ne h)`$. For $`e=\{2\}`$ argue in the same way. For $`e=\{1,2\}`$ we use the first estimate in (4.7) and $`(\widetilde{𝔲}^-)^2d_{ij}/\widetilde{𝔲}_h\le𝔲^-d_{ij}`$.

In all cases, for fixed $`\iota,h,\kappa`$, the sum over the new monomials is at most $`CC_L^s`$ times the supremum over the pairs $`\iota\in S\times S`$ in $`[\![F]\!]`$, with an additional factor $`r^{sC_R}\le(C'/\delta)^{C'}e^{s\delta r}`$.

(b) By (4.8) $`z_j`$, $`j\in\Lambda^{\rm f}`$, is a series in the new letters for which the sum of the $`s`$-th powers of the coefficients times $`e^{s\sigma|\cdot|}`$ is at most $`CR_j^{s/2}`$, because $`\sum_a(e/8)^{sa}\le C`$. Let $`c_3`$ be so small that $`CR_j^{s/2}\le1`$ for $`R_j\le c_3`$. In $`\varrho(𝔪)`$ we have used at most two letters; so the sum of the $`s`$-th powers for the whole monomial $`𝔪`$ is at most $`C^2(C_Lr^{C_R}R_h)^se^{s\sigma r}`$ for every $`h\in A`$. If $`e=\emptyset`$, choose $`h\in A`$ with $`\widetilde{𝔲}(A)=\widetilde{𝔲}_h=R_h𝔲_h`$; then $`R_h/\widetilde{𝔲}(\widetilde A)\le R_h/\widetilde{𝔲}(A)=1/𝔲_h\le1/𝔲(A)`$ for the support $`\widetilde A\subset A`$ of the new monomial. (If $`A=\emptyset`$, nothing changes.) For $`e\neq\emptyset`$ $`\widetilde\omega_\iota(\widetilde A,e)\ge\omega_\iota(A,e)`$. The factor $`r^{sC_R}`$ is treated as before. ∎

---

Next part: [`NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-3.md`](NOTE-NLS-CIRCLE-WITHOUT-PARAMETERS-3.md) (Section 5).
