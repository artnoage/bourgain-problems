*Written on 30 December 2026 by an AI agent (Grok Bot using Grok Build). It is a part of the proof in `NOTE-PLANE-UNIFORM-MODULI.md`; alone it decides nothing about the question of P035. Another AI agent, who had no part in writing the text, audited it in a hostile way (`AUDIT-PLANE-UNIFORM-MODULI-3.md`). The verdict is "valid with minor fixes"; no gap and no mathematical error was found. The audit takes Sections 1 to 12 of `NOTE-FLOWS-ARBITRARY-SLICES.md` as given; two other AI agents audited these sections (`AUDIT-PLANE-UNIFORM-MODULI-1.md`, `AUDIT-PLANE-UNIFORM-MODULI-2.md`). The fixes are made in this version: a reference in the heading, a reference in comment (2), and a superfluous condition in the first sentence of Section 2. The report contains second derivations of (2.4) and of the limit in Section 3. After the audit the author added four short explanations, which the report does not cover: on the condition $`c_1\ge1`$ (Section 1), and in Section 2 a simpler reason why [V] applies to the functions $`f^x`$, a sentence on the letter $`U_J`$ and one on periodicity. No statement was changed. References to unpublished texts were replaced or removed, and for display on GitHub the formulas have another typographic form than in the audited version. There is no independent proof of the whole. The text is not refereed, and no human has checked it. sha256 of the audited version: afe2c815c1151981f3fe14efaed7940a1f21e0a30537bc058216da3df92ae843.*

# The law in a box (labels): a continuous version without gaps

(Problem P035. This is a supplement to the text `NOTE-FLOWS-ARBITRARY-SLICES.md`, called [V]; its numbering and notation are used, except that $`L=|I|`$, $`m`$ and $`W_J`$ have the meaning given below, and $`J`$ is the set $`𝖩`$ of [V]. Used from [V]: Lemma 15 in the form (13.5), Proposition 23 with its proof, and the construction in 18.1–18.5. Everything else is proved here. Proposition B is used in `NOTE-PLANE-UNIFORM-MODULI.md`, called [P]. The labels (V0) to (V3) are names of properties and have nothing to do with the text [V].)

## 0. Statement

**Data.** $`I`$ is a compact interval, $`L=|I|>0`$, $`(t_0,y_0)\in I\timesℝ`$, $`c_1\ge1`$. $`(𝒲,m)`$ is a measure space, $`0<m(𝒲)<\infty`$, and $`Y:I\times𝒲\toℝ`$ is measurable, such that every strand $`Y_w=Y(\cdot,w)`$ is $`c_1`$-Lipschitz. All strands live during the whole of $`I`$. Nothing else is assumed: crossings are allowed, the slices are arbitrary, and the strands need not stay in a bounded set.

*Labels:* $`𝒳_0`$ is a normed space, $`x_1,\dots,x_{𝖭}`$ are elements of its unit ball with the first modulus $`M_F`$ ([V], 10.1); $`x\mapsto f^x`$ is a linear map from $`𝒳_0`$ into the functions on $`I\timesℝ`$ such that $`f^x`$ is $`\|x\|`$-Lipschitz in $`t`$ and in $`y`$; $`f_i:=f^{x_i}`$. (Example: $`𝒳_0=\mathrm{Lip}_0(ℝ^2)`$ for the *Euclidean* metric, $`f^x`$ = restriction of $`x`$ to $`I\timesℝ`$ in rotated coordinates. For the metric $`|t-t'|+|y-y'|`$ a rotation costs a factor: apply everything to $`f^x/\sqrt2`$; then $`A`$ becomes $`\sqrt2A`$.) $`J`$ is a uniformly distributed random subset of $`\{1,\dots,𝖭\}`$ with $`𝗇\le𝖭`$ elements, $`f_J=\sum_{i\in J}f_i`$.

**Proposition B.** For every $`𝖺\inℕ`$ there is $`A=A(𝖺)`$, and for all $`𝗇\inℕ`$ and $`M_F`$ there is $`C'=C'(𝖺,𝗇,M_F)`$, such that for all data as above there are *continuous* functions $`U_J:I\timesℝ\toℝ`$, one for every $`J`$, with the following properties. Let $`W_J:=U_J-f_J`$.

**(V0)** $`|U_J(t,y)-U_J(t,y')|\le A|y-y'|`$ for every $`J`$, every $`t\in I`$ and all $`y,y'\inℝ`$.

**(V1)** For $`m`$-almost every $`w`$ the functions $`t\mapsto W_J(t,Y_w(t))`$, for all $`J`$, are absolutely continuous on $`I`$, and
```math
𝔼_J\int_{𝒲}\int_I\Bigl|\frac d{dt}\bigl[W_J(t,Y_w(t))\bigr]\Bigr|^2dt\,dm(w)\le C'c_1^2\,𝖭^{-𝖺}\,L\,m(𝒲).
```
**(V1′)** The same is true on the lines $`y=\mathrm{const}`$: for almost every $`y\inℝ`$ the functions $`W_J(\cdot,y)`$ are absolutely continuous on $`I`$, and $`\displaystyle𝔼_J\int_{|y-y_0|\le KL}\int_I|\partial_tW_J(t,y)|^2dt\,dy\le C'(c_1+K)^3𝖭^{-𝖺}L^2`$ for every $`K\ge0`$.

**(V2)** For **every** $`t\in I`$ and **all** $`y<y'`$
```math
𝔼_J|W_J(t,y)-W_J(t,y')|\le𝔼_J\mathop{\mathrm{osc}}\limits_{[y,y']}W_J(t,\cdot)\le C'𝖭^{-𝖺}\,|y-y'| .
```
**(V3)** $`W_J(t_0,y_0)=0`$ for every $`J`$, and for every $`K\ge0`$
```math
𝔼_J\,\sup\bigl\{|W_J(t,y)|:\ t\in I,\ |y-y_0|\le KL\bigr\}\le C'(c_1+K)\,𝖭^{-𝖺}\,L .
```
Since $`ℙ(i\in J)=𝗇/𝖭`$, all estimates hold also conditionally on $`i\in J`$, for every $`i`$, with $`𝖭^{-𝖺+1}`$ in place of $`𝖭^{-𝖺}`$. $`A`$ does not depend on $`c_1`$.

*Comments.* (1) In (V2) and (V3) the place is arbitrary: far from all strands, or near light strands only. (V3) needs no strands in the window $`|y-y_0|\le KL`$, and no constant depends on relative masses. The reason is a trick: the law is run for the given strands *and* for auxiliary strands $`Y\equiv y`$, $`y\inℝ`$, of total mass $`m(𝒲)`$. This costs a factor 2 in (V1). The enlarged flow has no gaps, so McShane's formula in [V], 18.5, leaves no freedom.

(2) For several laws one adds the expectations. In the notation of [P], Theorem 1.2: (L1) = (V0), (L2) = (V1), (L3) = (V2), and (L4) follows from (V3).

(3) *Not claimed:* a bound for $`\frac d{dt}W_J`$ along one given curve, or along light strands relative to their own mass. (V2), (V3) hold there, but (V1) is a mean over all strands. For light subfamilies see Remark 1. (V2) is an estimate for every *fixed* $`t`$: nothing is claimed for $`𝔼_J\sup_t`$ of the oscillation over a short interval, see Remark 3. And $`U_J`$ is $`A`$-Lipschitz only in $`y`$: on the lines $`y=\mathrm{const}`$ we have $`\partial_tU_J=\partial_tf_J+\partial_tW_J`$, where $`|\partial_tf_J|`$ may be as large as $`𝗇`$. So $`U_J`$ is not a Lipschitz function of $`(t,y)`$ with a constant independent of $`𝗇`$; for this one has to truncate along the strands, as in [V], Section 19.

## 1. Reductions

*Scaling.* It suffices to treat $`I=[0,1]`$, $`c_1=1`$, $`y_0=0`$. In general let $`I=[t_1,t_1+L]`$, $`t=t_1+L\tilde t`$, $`y=y_0+c_1L\tilde y`$, $`\tilde Y_w(\tilde t)=(Y_w(t)-y_0)/(c_1L)`$, $`\tilde f^x(\tilde t,\tilde y)=f^x(t,y)/(c_1L)`$. Then $`\tilde Y_w`$ is 1-Lipschitz, and $`\tilde f^x`$ is $`\|x\|`$-Lipschitz in $`\tilde y`$ and $`\|x\|/c_1`$-Lipschitz in $`\tilde t`$ (here $`c_1\ge1`$ is used; if $`c_1<1`$, replace $`c_1`$ by $`1`$). Let $`U_J(t,y):=c_1L\,\tilde U_J(\tilde t,\tilde y)`$. (V0) and (V2) are invariant. (V1) gets the factor $`c_1^2L`$. (V1′) with $`K`$ follows from the case $`K/c_1`$ with the factor $`c_1^2\cdot L\cdot c_1L`$, and $`c_1^3(1+K/c_1)^2\le(c_1+K)^3`$ (in the normalized case we shall prove (V1′) with $`(1+K)^2`$). (V3) with $`K`$ follows from the case $`K/c_1`$: $`c_1L(1+K/c_1)=(c_1+K)L`$.

*Auxiliary strands.* Let $`𝒲^+:=𝒲\sqcupℝ`$, with $`m^+=m`$ on $`𝒲`$, $`dm^+=\frac{m(𝒲)}{\pi(1+y^2)}\,dy`$ on $`ℝ`$, and with the strand $`Y_y(t):=y`$ for $`y\inℝ`$. This is a flow without births in the sense of [V], and $`m^+(𝒲^+)=2m(𝒲)`$.

*Exponent.* Let $`\hat{𝖺}:=3𝖺`$, and let $`A_0:=1+C_1(\hat{𝖺}+1)`$ be the number of Lemma 15 for the exponent $`\hat{𝖺}`$. The law is used with the truncation level $`A_0`$ (in [V]: $`A`$), and $`A:=CA_0`$ is the number $`A_2`$ of [V], 18.2. $`C'`$ may change from line to line.

## 2. Smooth data

Let $`\varepsilon>0`$ be small. (For labels $`R_*=(𝗇𝖭)^{1/2}=|\xi_J|`$ in [V], 18.2, so no $`J`$ is cut off.) Take the smooth data of [V], 18.1, for the flow $`(𝒲^+,m^+)`$. The map $`x\mapsto(f^x)^\varepsilon`$ is linear and does not increase the Lipschitz constants, so the data satisfy (13.1), and (13.5) holds with $`\hat{𝖺}`$. (The functions $`f_i-f_i(t_1,y_0)`$ lie in the unit ball of $`\mathrm{Lip}_0(𝒮)`$, and they have the first modulus $`M_F`$ there: if $`u`$ is a functional of norm $`\le1`$ on $`\mathrm{Lip}_0(𝒮)`$, then $`x\mapsto u(f^x-f^x(t_1,y_0))`$ is a functional of norm $`\le1`$ on $`𝒳_0`$. So [V] applies literally.) Choose $`s_0`$ as in 18.2 and moreover so small that
```math
l(t,y,n_0)\le\varepsilon\qquad\text{for all }t,y .\qquad(2.1)
```
This is possible: $`l(\cdot,n_0)=(s_0𝖼_{s_0})^{1/2}`$, $`𝖼_s\to\lambda_0^{-1/2}`$ uniformly for $`s\to0`$, and $`\lambda_0\ge m^+(𝒲^+)/𝗉>0`$. Let $`T_J=U_J-\langle\xi_J,h\rangle`$ be the function $`T`$ of [V], Section 16, for $`\xi_J`$. (In this formula $`U_J`$ is the law of [V] for the smooth data, not the function $`U_J`$ of the Proposition.) We do not choose a good scale $`n_*`$, but take the mean over the finest unit of $`n`$:
```math
T_J^\varepsilon(t,y):=\int_{n_0}^{n_0+1}T_J(t,y,n)\,dn .\qquad(2.2)
```

**(a) The function (2.2) can replace $`T(\cdot,n_*)`$ in [V], 18.2–18.5.** $`f^\varepsilon_J+T^\varepsilon_J`$ is $`A`$-Lipschitz in $`y`$, because this holds for every $`n\in[n_0,n_0+1]`$ before taking the mean. For $`w\in𝒲^+`$, $`|Y_w(0)|\le1/\varepsilon`$, and $`|z|\le\varepsilon`$
```math
\frac d{dt}\bigl[T_J^\varepsilon(t,Y_w^\varepsilon(t)+z)\bigr]=\int_{n_0}^{n_0+1}\bigl(𝖣_tT_J+(\dot Y_w^\varepsilon-𝗏)T_J'\bigr)(t,Y^\varepsilon_w(t)+z,n)\,dn,\qquad|\dot Y_w^\varepsilon-𝗏|\le2 .
```
Square, use the Cauchy–Schwarz inequality in $`n`$, and integrate. Since $`\sum_j\int\varrho_\varepsilon(y-j𝗉-Y_w^\varepsilon(t))\,dm^+(w)\le\lambda_0\le2\lambda_s`$ for $`s\in[s_0,es_0]`$ (the integral is over the $`w`$ with $`|Y_w(0)|\le1/\varepsilon`$), both estimates (17.1) give
```math
𝔼_J\int_0^1\!\!\int_{|Y_w(0)|\le1/\varepsilon}\int\varrho_\varepsilon(z)\Bigl|\frac d{dt}\bigl[T_J^\varepsilon(t,Y_w^\varepsilon(t)+z)\bigr]\Bigr|^2dz\,dm^+(w)\,dt\le C'𝖭^{-\hat{𝖺}}\,m(𝒲),\qquad(2.3)
```
that is (18.1). Nothing else about $`T(\cdot,n_*)`$ is used in 18.3–18.5.

**(b) The lateral slope at every place.** For all $`t\in[0,1]`$ and all $`y<y'`$
```math
𝔼_J\bigl|T_J^\varepsilon(t,y)-T_J^\varepsilon(t,y')\bigr|\le C'𝖭^{-\hat{𝖺}-1}\bigl(|y-y'|+2\varepsilon\bigr).\qquad(2.4)
```
*Proof.* Fix $`t`$. The function $`T_J(t,\cdot,n)`$ is $`𝗉`$-periodic; cells are taken on the covering line, $`y,y'\inℝ`$. Let $`ℬ`$ be the event $`\{|\hat p_J|>A_0\}\cup\{|u|>\frac12K_1A_0\}`$ at a place. By [V], proof of Proposition 23, $`|𝖥|\le C(A_0+|\hat p_J|)𝟏_{ℬ}+C|u|`$. As $`|\hat p_J|\le𝗇`$ and $`T_J'=𝖥+u`$, we have $`|T_J'|\le C'𝟏_{ℬ}+C|u|`$, and $`ℙ_J(ℬ)\le C'𝖭^{-\hat{𝖺}-2}+C\,𝔼_J|u|`$ by (13.5) and Chebyshev's inequality. Take the mean over a cell and use (13.5) again:
```math
𝔼_J\langle T_J'\rangle_1(P)\le C'𝖭^{-\hat{𝖺}-1}\qquad\text{for all }P=(y_1,n'),\ n'\ge n_0 .\qquad(2.5)
```
Let $`z\in[y,y']`$, $`n_0\le n\le n_0+1`$. The point $`(z,n)`$ lies in the cell $`𝒵(y_1,n_0)`$ if and only if $`\vartheta_{n_0}(y_1,z)\le1`$. These $`y_1`$ form a set of $`\vartheta_{n_0}`$-length 2, and by (2.1) they lie in $`[y-\varepsilon,y'+\varepsilon]`$. On this cell $`l(z,n_0)\le2\,l(y_1,n_0)`$, because $`|D\log\,l|=|l'|\le3^{-1/2}`$ and $`e^{1/\sqrt3}<2`$. By Fubini's theorem and (2.5)
```math
\begin{aligned}
𝔼_J\int_{n_0}^{n_0+1}\!\!\int_y^{y'}|T_J'|\,dz\,dn&\le\frac12\int_{y-\varepsilon}^{y'+\varepsilon}\frac{dy_1}{l(y_1,n_0)}\ 𝔼_J\!\iint_{𝒵(y_1,n_0)}|T_J'|\,dz\,dn\\
&\le\int_{y-\varepsilon}^{y'+\varepsilon}𝔼_J\langle T_J'\rangle_1(y_1,n_0)\,dy_1\le C'𝖭^{-\hat{𝖺}-1}(|y-y'|+2\varepsilon),
\end{aligned}
```
and the first member is at least the left side of (2.4). $`\square`$

## 3. The limit: proof of (V0), (V1), (V1′), (V2)

By (a) we may apply [V], 18.3–18.5, to the flow $`(𝒲^+,m^+)`$ and the functions (2.2). (Constants independent of $`t`$ are subtracted from $`T_J^\varepsilon`$ there, so that $`T_J^\varepsilon(0,0)=0`$. This does not change (2.4); the normalization at $`(t_0,0)`$ follows in Section 4.) The result is, for every $`J`$:
 * a sequence $`\varepsilon_j\to0`$, and for almost every $`t`$ a Lipschitz function $`T_J(t,\cdot)`$, such that $`T_J^{\varepsilon_j}(\cdot,y)\to T_J(\cdot,y)`$ weakly in $`L^2(0,1)`$ for every rational $`y`$;
 * for $`m^+`$-almost every $`w`$ an absolutely continuous function $`\tilde T_J(\cdot,w)`$, measurable in $`(t,w)`$, with $`T_J(t,Y_w(t))=\tilde T_J(t,w)`$ for almost all $`t`$, and $`𝔼_J\int\!\int_0^1|\partial_t\tilde T_J|^2dt\,dm^+\le C'𝖭^{-\hat{𝖺}}m(𝒲)`$;
 * a function $`U_J`$ on $`[0,1]\timesℝ`$, $`A`$-Lipschitz in $`y`$ for every $`t`$, and a set $`𝒲^0\subset𝒲^+`$ of full measure (the intersection of the sets in 18.5 for the finitely many $`J`$) with
```math
U_J(t,Y_w(t))=f_J(t,Y_w(t))+\tilde T_J(t,w)\qquad\text{for all }w\in𝒲^0\text{ and \emph{all} }t\in[0,1].\qquad(3.1)
```
This is (V0), and (3.1) for $`w\in𝒲\cap𝒲^0`$ is (V1). The auxiliary strand $`Y\equiv y`$ belongs to $`𝒲^0`$ for almost every $`y\inℝ`$; so (3.1) says for almost every $`y`$: $`W_J(\cdot,y)=\tilde T_J(\cdot,y)`$ is absolutely continuous on $`[0,1]`$, and
```math
𝔼_J\int_{ℝ}\int_0^1|\partial_tW_J(t,y)|^2dt\,\frac{dy}{1+y^2}\le C'𝖭^{-\hat{𝖺}} .\qquad(3.2)
```
This is (V1′).

*Continuity.* Let $`(t_k,y_k)\to(t,y)`$ and $`\delta>0`$. Choose an auxiliary strand $`Y\equiv z`$ in $`𝒲^0`$ with $`|z-y|<\delta`$. Then $`|U_J(t_k,y_k)-U_J(t,y)|\le A|y_k-z|+|U_J(t_k,z)-U_J(t,z)|+A|z-y|`$, and the upper limit is $`\le2A\delta`$. So $`U_J`$ and $`W_J`$ are continuous on $`[0,1]\timesℝ`$.

*(V2).* For almost every $`y`$ we have $`W_J(t,y)=\tilde T_J(t,y)=T_J(t,y)`$ for almost all $`t`$. By Fubini's theorem, for almost every $`t`$ this holds for almost all $`y`$, and then for all $`y`$, because both sides are continuous in $`y`$: $`W_J(t,\cdot)=T_J(t,\cdot)`$ for almost every $`t`$ and all $`J`$. Let $`y<y'`$ be rational and $`E\subset[0,1]`$ measurable. The norm of $`L^1(E)`$ is weakly lower semicontinuous on $`L^2(0,1)`$, so by (2.4)
```math
\int_E𝔼_J|W_J(t,y)-W_J(t,y')|\,dt\le\liminf_j\int_E𝔼_J|T_J^{\varepsilon_j}(t,y)-T_J^{\varepsilon_j}(t,y')|\,dt\le C'𝖭^{-\hat{𝖺}-1}|y-y'|\,|E| .
```
As $`E`$ is arbitrary, $`𝔼_J|W_J(t,y)-W_J(t,y')|\le C'𝖭^{-\hat{𝖺}-1}|y-y'|`$ for almost all $`t`$ and all rational $`y,y'`$, and by continuity of $`W_J`$ in $`(t,y)`$ for *every* $`t`$ and all $`y,y'`$. For fixed $`t`$ the functions $`W_J(t,\cdot)`$ are Lipschitz, hence differentiable almost everywhere, and we get $`𝔼_J|\partial_yW_J(t,z)|\le C'𝖭^{-\hat{𝖺}-1}`$ for almost every $`z`$. Integrate over $`[y,y']`$: this gives the estimate of the oscillation. $`\square`$

## 4. Proof of (V3)

Subtract the constant $`W_J(t_0,0)`$ from $`U_J`$. This changes nothing in (V0)–(V2). $`W_J`$ is $`(A+𝗇)`$-Lipschitz in $`y`$. For almost every $`z\inℝ`$ let $`\beta_J(z):=\bigl(\int_0^1|\partial_tW_J(t,z)|^2dt\bigr)^{1/2}`$, so $`|W_J(t,z)|\le|W_J(t_0,z)|+\beta_J(z)`$ for all $`t`$. Let $`K\ge0`$, $`R:=K+1`$, $`\delta:=𝖭^{-𝖺}\le1`$. For $`t\in[0,1]`$ and $`|y|\le K`$ compare $`W_J(t,y)`$ with the mean of $`W_J(t,\cdot)`$ over $`[y,y+\delta]\subset[-R,R]`$:
```math
\begin{aligned}
|W_J(t,y)|&\le(A+𝗇)\delta+\frac1\delta\int_y^{y+\delta}\bigl(|W_J(t_0,z)|+\beta_J(z)\bigr)dz\\
&\le(A+𝗇)\delta+\mathop{\mathrm{osc}}\limits_{[-R,R]}W_J(t_0,\cdot)+\delta^{-1/2}\Bigl(\int_{-R}^R\beta_J^2\,dz\Bigr)^{1/2}.
\end{aligned}
```
The right side does not depend on $`(t,y)`$. By (V2) and (3.2) its expectation is at most
```math
C'𝖭^{-𝖺}+C'𝖭^{-3𝖺-1}\cdot2R+𝖭^{𝖺/2}\bigl((1+R^2)\,C'𝖭^{-3𝖺}\bigr)^{1/2}\le C'(1+K)𝖭^{-𝖺}.\qquad\square
```

## 5. Remarks

**1. Light families, other weights.** The measure $`m`$ is arbitrary, so the user may change it before applying Proposition B. Let $`𝒲=𝒲_1\sqcup\dots\sqcup𝒲_{k_0}`$, $`m(𝒲_k)>0`$. For the measure $`\sum_km(𝒲_k)^{-1}m|_{𝒲_k}`$, whose total mass is $`k_0`$, the Proposition gives ONE family $`U_J`$ with (V0), (V2), (V3) and
```math
𝔼_J\int_{𝒲_k}\int_I\Bigl|\frac d{dt}\bigl[W_J(t,Y_w(t))\bigr]\Bigr|^2dt\,dm\le C'k_0\,c_1^2\,𝖭^{-𝖺}\,L\,m(𝒲_k)\qquad\text{for every }k .
```
So a very light subfamily has a small slope relative to its *own* mass. In the same way one may add further strands which shall be compared with the family; the cost is their mass. Even one single curve may get the mass $`m(𝒲)`$; then (V1) holds along this curve.

**2. Exponents.** The proof gives (V1), (V1′) with $`𝖭^{-3𝖺}`$ and (V2) with $`𝖭^{-3𝖺-1}`$; only (V3) has $`𝖭^{-𝖺}`$. $`A(𝖺)=C\bigl(1+C_1(3𝖺+1)\bigr)`$. In (V3) $`A`$ must grow with $`𝖺`$, at least like $`2𝖺-1`$ (observation of an AI agent that checked the text before the audit): let $`k`$ be the smallest integer $`>A`$, $`𝗇\ge k`$. Put into the box $`\binom{𝖭}k`$ disjoint balls of radius $`r=c𝖭^{-k/2}L`$, one for every set $`\tau`$ of $`k`$ labels, and let $`f_i`$ be the sum over all $`\tau\ni i`$ of the distance to the complement of the ball of $`\tau`$. (At most $`2k`$ labels are active on a pair of points, so there is a first modulus which depends only on $`k`$.) Every $`J`$ contains some $`\tau`$, and $`f_J`$ has the slope $`k`$ in the ball of $`\tau`$; so $`\sup|W_J-c_J|\ge c(k-A)r`$ for every $`J`$ and every constant $`c_J`$. For $`𝖭\to\infty`$ (V3) forces $`k\ge2𝖺`$, that is $`A\ge2𝖺-1`$.

**3. Small scales.** (V3) is an estimate at the scale $`L`$. For a ball $`B`$ of radius $`r`$ in the window it gives $`𝔼_J\mathop{\mathrm{osc}}\nolimits_BW_J\le2C'(c_1+K)𝖭^{-𝖺/2}r`$ if $`r\ge𝖭^{-𝖺/2}L`$, and nothing useful for $`r\ll𝖭^{-𝖺}L`$. At small scales one has (V2) for every fixed $`t`$, and (V1) along typical strands.

**4. What this depends on.** Everything depends on [V] (Theorem M for labels, its Lemma 15 and Proposition 23). The Gaussian version is not treated here.
