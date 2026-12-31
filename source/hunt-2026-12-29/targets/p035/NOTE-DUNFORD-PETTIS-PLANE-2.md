*Part 2 of 3 of the text on the Dunford–Pettis property of the Lipschitz functions on the plane (Section S). Written by AI agents (Grok Bot using Grok Build), 31 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-DUNFORD-PETTIS-PLANE.md`](NOTE-DUNFORD-PETTIS-PLANE.md), contains the statements, the table of contents and the information on the audits.*

## S. The corrected law in one law square

**Purpose.** Proposition G gives, for a random choice $`J`$ of labels, a function $`W_J`$ whose slope is small along most strands. "Most" refers to a measure on the strands which does not depend on $`J`$. If one fixes one label $`(k,i)`$ of $`J`$, the exceptional strands may be exactly the strands which belong to this label. Here $`W_J`$ is replaced by a function $`\widehat W_J`$ on the strand points, for which *every* point of a set $`𝒜`$ of admissible points (see S.0), outside of a finite set $`𝒜_*`$, is good with high probability *conditionally on every single label*. The price is a slope of the order $`\bar A\theta_0`$ along the strands, where $`\theta_0`$ is the bound for the angles between the strands; $`\theta_0`$ is at our disposal.

### S.0. Setting

**Labels.** In this section $`(t,y)`$ are orthogonal coordinates in $`ℝ^2`$. For $`k=1,\dots,q`$ let $`ℐ_k\not\ni0`$ be a finite set and $`f_{k,i}=f^{x_{k,i}}`$, $`i\inℐ_k`$, where the $`x_{k,i}`$ are elements of the unit ball of a normed space $`𝒳_0`$ and $`x\mapsto f^x`$ is a linear map into the functions of $`(t,y)`$ such that $`f^x`$ is $`\|x\|`$-Lipschitz (for the Euclidean metric); $`x_{k,0}:=0`$, $`f_{k,0}:=0`$. (In the application $`𝒳_0=\mathrm{Lip}_0(ℝ^2)`$ and $`f^x=x`$, written in the coordinates $`(t,y)`$; $`f_{k,i}=f_i`$.) Let $`i_1,\dots,i_q`$ be independent random elements of $`ℐ_k\cup\{0\}`$, all values with positive probability,
```math
ℙ(i_k=0)=\tfrac12,\qquad𝔼|𝗎(x_{k,i_k})|\le\eta_k\quad\text{for all }𝗎\text{ in the unit ball of }𝒳_0^* .\qquad(\mathrm S.1)
```
$`J=(i_1,\dots,i_q)`$, $`f_J=\sum_kf_{k,i_k}`$, $`ℙ^{k,i}=ℙ(\,\cdot\,|\,i_k=i)`$, $`𝔼^{k,i}`$ the expectation. $`J\setminus k`$ is $`J`$ with $`i_k`$ replaced by $`0`$ (the label $`k`$ is switched off). Under $`ℙ^{k,i}`$ the other labels are independent and have the same distributions as under $`ℙ`$. So for every function $`\varphi\ge0`$ of $`J`$
```math
𝔼^{k,i}\varphi(J\setminus k)=𝔼^{k,0}\varphi(J)\le2\,𝔼\varphi(J).\qquad(\mathrm S.2)
```

**Box and strands.** $`0<\theta_0\le\frac1{100}`$, $`\ell>0`$. $`I`$ is a compact interval of length $`10\ell`$, $`(t_0,y_0)\in I\timesℝ`$. $`𝒲`$ is a non-empty finite set, $`m_w>0`$, $`Y_w:I\toℝ`$ is $`2\theta_0`$-Lipschitz and $`|Y_w-y_0|\le5\ell`$ on $`I`$ $`(w\in𝒲)`$. For $`w`$ in a subset $`𝒲^0`$ the function $`Y_w`$ is affine. We use the norm $`\|(t,y)\|:=|y|+\theta_0|t|`$ on $`ℝ^2`$ besides the Euclidean norm; $`\|x\|\le(1+\theta_0)|x|`$.

**The law.** We suppose $`\sum_k\eta_k^{1/2}\le1`$. Let $`W_J:I\timesℝ\toℝ`$ be the functions of [G], Proposition G, for these data (with $`𝗌=1`$, $`f_*=0`$, $`c_1=1`$, $`L=10\ell`$, and with the finite measure space $`(𝒲,m)`$), and $`U_J=f_J+W_J`$. With an absolute constant $`\bar A\ge1`$ and with $`\varepsilon_*:=C\bigl(\sum_k\eta_k^{1/2}\bigr)^2`$

* (W0) $`|U_J(t,y)-U_J(t,y')|\le\bar A|y-y'|`$ for all $`J,t,y,y'`$;
* (W1) $`𝔼\sum_wm_w\int_I|\partial_tW_J(t,Y_w(t))|^2dt\le\varepsilon_*\ell\,m(𝒲)`$;
* (W2) $`𝔼^{k,i}\mathop{\mathrm{osc}}\nolimits_{[y,y']}W_J(t,\cdot)\le\varepsilon_*|y-y'|`$ for all $`k`$, all $`i\inℐ_k\cup\{0\}`$, all $`t\in I`$ and $`y<y'`$;
* (W3) $`W_J(t_0,y_0)=0`$ for all $`J`$.

These are (W0)–(W3) of [G]; the index sets there are $`ℐ_k\cup\{0\}`$, and the number $`\bar\eta`$ there is $`\sum_k\eta_k^{1/2}`$. The functions $`W_J`$ are defined for every $`J`$; they are continuous on $`I\timesℝ`$, and for all $`J`$ and all $`w\in𝒲`$ the function $`t\mapsto W_J(t,Y_w(t))`$ is absolutely continuous on $`I`$. By (S.2) (W2) also holds with $`W_{J\setminus k}`$ in place of $`W_J`$ on the left side.

**Points.** A *point* is a triple $`p=(w,t,D)`$, $`w\in𝒲`$, $`t\in I`$, $`0\le D\le\ell`$. We write $`w(p),t(p),D(p)`$, and $`\hat x(p)=(t,Y_w(t))`$ for its position. Let $`0<\eta_S\le\theta_0`$, $`0<\kappa\le\frac12`$. For a point $`p=(w,t,D)`$

* $`𝖲_J(p)`$ is the event that $`|W_J(t',Y_w(t'))-W_J(t,Y_w(t))|\le\eta_S\max(|t'-t|,D)`$ for all $`t'\in I`$; $`𝖲_{J\setminus k}(p)`$ is the same condition for the function $`W_{J\setminus k}`$, it does not depend on $`i_k`$;
* $`𝖥_J(p)`$ is the event that there is one label $`k_0`$ with $`\sum_{k'\ne k_0}|f_{k',i_{k'}}(t',Y_w(t'))-f_{k',i_{k'}}(t,Y_w(t))|\le\kappa\max(|t'-t|,D)`$ for all $`t'\in I`$.

On $`𝖥_J(p)`$
```math
|f_J(t',Y_w(t'))-f_J(t,Y_w(t))|\le2\max(|t'-t|,D)\qquad(t'\in I).\qquad(\mathrm S.3)
```
Let $`0<\nu_3\le\frac12\nu_2\le\frac14`$. The point $`p`$ is called *admissible* if
```math
ℙ(𝖲_J(p)^c)\le\nu_3,\qquadℙ^{k,i}(𝖥_J(p)^c)\le\nu_3\quad\text{for all }k\text{ and all }i\inℐ_k\cup\{0\}.\qquad(\mathrm S.4)
```
Let $`h_*>0`$, let $`𝒜_0`$ be the set of all admissible points $`(w,t,0)`$, $`w\in𝒲^0`$, and let $`𝒜_+`$ be some set of admissible points with $`D(p)\ge h_*`$, which for every $`w`$ is a Borel set in the variables $`(t,D)`$ (for example the set of all admissible points with $`D(p)\ge h_*`$). $`𝒜:=𝒜_0\cup𝒜_+`$.

**Theorem S.** *There is an absolute constant $`C_*`$ such that with $`\hat A:=C_*(\bar A+1)`$ the following holds. There are a finite set $`𝒜_*\subset𝒜_0`$, for every $`J`$ a set of kept points in $`𝒜\setminus𝒜_*`$ (the others are called discarded), and numbers $`\widehat W_J(p)`$ for the kept points, such that:*

**(S1)** *$`ℙ^{k,i}(p\text{ is discarded})\le C_*(\nu_2+\nu_3\nu_2^{-2})`$ for every $`p\in𝒜\setminus𝒜_*`$, every $`k`$ and every $`i\inℐ_k\cup\{0\}`$.*

**(S2)** *If $`p,p'`$ are kept for $`J`$ and $`R\ge\max(|\hat x(p)-\hat x(p')|,D(p),D(p'))`$, then*
```math
\bigl|f_J(\hat x(p))+\widehat W_J(p)-f_J(\hat x(p'))-\widehat W_J(p')\bigr|\le\hat AR .
```
**(S3)** *For every $`J`$ and $`w\in𝒲^0`$ the set of the $`t`$ for which $`(w,t,0)`$ is kept is a union of $`q+1`$ Borel sets $`𝖳_0,\dots,𝖳_q`$ such that $`|\widehat W_J(w,t,0)-\widehat W_J(w,t',0)|\le(\eta_S+\hat A\theta_0)|t-t'|`$ for $`t,t'\in𝖳_r`$, $`0\le r\le q`$.*

**(S4)** *Let $`0<\eta\le1`$ and $`\eta_S\le c\,\eta`$, $`c>0`$ absolute. For every $`p\in𝒜\setminus𝒜_*`$ and all $`(k,i)`$: $`ℙ^{k,i}(p\text{ is kept and }|\widehat W_J(p)|>\eta\ell)\le C_*(\nu_3\nu_2^{-2}+\varepsilon_*/\eta)`$.*

**(S5)** *Let $`0<\eta,\theta_3\le1`$ and $`\eta_S\le c\,\theta_0\eta`$, $`c>0`$ absolute, $`c\le\frac16`$. Let $`x_*=(t_*,y_*)\in I\timesℝ`$, $`0<\rho\le\ell`$, let $`𝒜(x_*,\rho)`$ be the set of all $`p\in𝒜\setminus𝒜_*`$ with $`|\hat x(p)-x_*|\le\rho`$ and $`D(p)\le\rho`$, and let $`E\subset𝒜(x_*,\rho)`$ be a finite set which does not depend on $`J`$. Let $`𝒩`$ be the event that there is a number $`v`$ with*
```math
|\widehat W_J(e)-v|\le\eta\rho\quad\text{for all kept }e\in E,\qquad|\widehat W_J(p)-v|\le\hat A\max(D(p),\theta_3\rho)+\eta\rho\quad\text{for all kept }p\in𝒜(x_*,\rho).
```
*Then for all* $`(k,i)`$
```math
ℙ^{k,i}(𝒩^c)\le C_*\Bigl((\#E+\theta_3^{-3})\frac{\nu_3}{\nu_2^2}+\frac{\varepsilon_*}\eta+\frac1\eta\sum_k\eta_k^{1/2}\Bigr).
```

*Comment.* For fixed $`\theta_0,\eta,\eta_S,\theta_3,\kappa,\#E`$ one can first choose $`\nu_2`$, then $`\nu_3`$, and then the $`\eta_k`$ such that all these probabilities are as small as one likes. None of the numbers depends on $`q`$. The assertions (S1) and (S4) hold for every single point $`p\in𝒜\setminus𝒜_*`$; (S2), (S3) are statements about all kept points, for every $`J`$, without exceptional events. In the proof $`C`$ denotes absolute constants. (Section 8 of the report `AUDIT-DUNFORD-PETTIS-PLANE-6.md` contains a second derivation of Lemma S1 and of (S1) to (S4), with other tools.)

**Lemma S0 (how many points are admissible).** *There are measurable sets $`E_w\subset I`$, $`w\in𝒲`$, with*
```math
\sum_wm_w|E_w|\le\frac C{\nu_3}\Bigl(\frac{\varepsilon_*}{\eta_S^2}+\frac1\kappa\sum_k\eta_k\Bigr)\ell\,m(𝒲),
```
*such that every point $`(w,t,D)`$ which is not admissible satisfies $`[t-\frac D4,t+\frac D4]\cap I\subset E_w`$.*

*Proof.* For an integrable function $`g`$ on $`I`$ let $`𝖬g(t)`$ be the supremum of the means of $`|g|`$ over the intervals $`I'\subset I`$ which contain $`t`$. Let $`g_{J,w}(t)=\partial_t[W_J(t,Y_w(t))]`$, $`g^{𝖿}_{J,w}=\sum_k|\partial_t[f_{k,i_k}(t,Y_w(t))]|`$, and let $`E_w`$ be the set of all $`t''\in I`$ with $`ℙ(𝖬g_{J,w}(t'')\ge\frac45\eta_S)>\nu_3`$ or $`ℙ(𝖬g^{𝖿}_{J,w}(t'')\ge\frac45\kappa)>\nu_3`$. By Chebyshev's inequality and the maximal theorem
```math
\nu_3|E_w|\le𝔼\,|\{𝖬g_{J,w}\ge\tfrac45\eta_S\}|+𝔼\,|\{𝖬g^{𝖿}_{J,w}\ge\tfrac45\kappa\}|\le\frac C{\eta_S^2}𝔼\int_I|g_{J,w}|^2+\frac C\kappa\,𝔼\int_Ig^{𝖿}_{J,w}.
```
For almost every $`t`$ $`\partial_t[f_{k,i}(t,Y_w(t))]`$ is a limit of values $`𝗎(x_{k,i})`$ with functionals $`𝗎`$ of norm $`\le1+2\theta_0`$ which do not depend on $`(k,i)`$ (difference quotients); so $`𝔼g^{𝖿}_{J,w}(t)\le2\sum_k\eta_k`$ by (S.1). With (W1) this gives the estimate. Now let $`[t-\frac D4,t+\frac D4]\cap I\not\subset E_w`$, and let $`t''`$ be a point of this set outside of $`E_w`$. If $`𝖲_J(w,t,D)`$ fails, there is $`t'`$ with $`\int_{[t,t']}|g_{J,w}|>\eta_S\Delta`$, $`\Delta=\max(|t'-t|,D)`$. The smallest interval that contains $`t,t',t''`$ has length at most $`\frac54\Delta`$; so $`𝖬g_{J,w}(t'')\ge\frac45\eta_S`$. (If $`D=0`$, then $`t''=t`$.) Hence $`ℙ(𝖲_J(p)^c)\le\nu_3`$. Let $`(k,i)`$ be given. If $`𝖥_J(p)`$ fails, then it fails with $`k_0=k`$, so $`\int_{[t,t']}\sum_{k'\ne k}|\partial_t[f_{k',i_{k'}}(t,Y_w(t))]|>\kappa\Delta`$ for some $`t'`$, and as before the maximal function of this sum is at least $`\frac45\kappa`$ at $`t''`$. This last event does not depend on $`i_k`$, and it is contained in $`\{𝖬g^{𝖿}_{J,w}(t'')\ge\frac45\kappa\}`$. So $`ℙ^{k,i}(𝖥_J(p)^c)\leℙ(𝖬g^{𝖿}_{J,w}(t'')\ge\frac45\kappa)\le\nu_3`$. $`\square`$

### S.1. Exceptional labels of a point

For $`i\inℐ_k`$ let $`𝒩_{k,i}:=\{p\in𝒜:ℙ^{k,i}(𝖲_J(p)^c)>\nu_2\}`$, $`𝒩_{k,0}:=\emptyset`$, $`ℋ_{k,i}:=𝒜\setminus𝒩_{k,i}`$, and
```math
K_p(J):=\{k:p\in𝒩_{k,i_k}\}.
```
These sets do not depend on $`J`$, except for $`K_p(J)`$. By (S.2) and (S.4) $`ℙ^{k,0}(𝖲_J(p)^c)\le2\nu_3\le\nu_2`$ for $`p\in𝒜`$; so
```math
ℙ^{k,i}(𝖲_J(p)^c)\le\nu_2\quad(p\inℋ_{k,i}),\qquadℙ^{k,i}(𝖲_{J\setminus k}(p)^c)\le2\nu_3\quad(p\in𝒜)\qquad(\mathrm S.5)
```
for all $`i\inℐ_k\cup\{0\}`$.

**Lemma S1 (Bessel's inequality).** *$`ℙ^{k,i}(K_p(J)\not\subset\{k\})\le4\nu_3/\nu_2^2`$ for all $`p\in𝒜`$ and all $`(k,i)`$.*

*Proof.* Let $`\varphi`$ be the indicator function of $`𝖲_J(p)^c`$ and $`\varphi_{k'}:=𝔼[\varphi|i_{k'}]-𝔼\varphi`$. As the $`i_{k'}`$ are independent, the $`\varphi_{k'}`$ are orthogonal in $`L^2(ℙ)`$, and $`𝔼\varphi\varphi_{k'}=𝔼\varphi_{k'}^2`$. So $`\sum_{k'}𝔼\varphi_{k'}^2\le𝔼\varphi^2\le\nu_3`$. If $`k'\in K_p(J)`$, then $`\varphi_{k'}>\nu_2-\nu_3\ge\frac12\nu_2`$. So $`\sum_{k'}ℙ(k'\in K_p(J))\le4\nu_3/\nu_2^2`$. For $`k'\ne k`$ the event $`k'\in K_p(J)`$ does not depend on $`i_k`$. $`\square`$

### S.2. Reference points and interpolation

Fix $`k`$ and $`i\inℐ_k`$, and let $`ℋ=ℋ_{k,i}`$. For $`x\in I\timesℝ`$ let
```math
d(x)=d_{k,i}(x):=\inf\{\max(\|x-\hat x(z)\|,D(z)):z\inℋ\}\qquad(\inf\emptyset=\infty).
```
If $`ℋ\ne\emptyset`$, $`d`$ is 1-Lipschitz for $`\|\cdot\|`$. We fix a countable set $`ℋ'\subsetℋ`$ such that $`\{(\hat x(z),D(z)):z\inℋ'\}`$ is dense in $`\{(\hat x(z),D(z)):z\inℋ\}`$, and an enumeration of $`ℋ'`$.

**(S.6)** *There are only finitely many $`p\in𝒩_{k,i}\cap𝒜_0`$ with $`d(\hat x(p))=0`$.* Let $`p=(w,t,0)`$ be such a point. There are $`z_n\inℋ`$ with $`\hat x(z_n)\to\hat x(p)`$ and $`D(z_n)\to0`$; so $`D(z_n)=0`$ for large $`n`$, and we may assume $`z_n=(w',t_n,0)`$ with one $`w'\in𝒲^0`$, $`t_n\to t`$, $`Y_{w'}(t)=Y_w(t)`$. *If $`Y_{w'}=Y_w`$ on* $`I`$, then the events $`𝖲_J(w,t_n,0)`$ and $`𝖲_J(z_n)`$ are equal; and if $`𝖲_J(w,t,0)`$ fails, then $`𝖲_J(w,t_n,0)`$ fails for all large $`n`$, because $`W_J(\cdot,Y_w)`$ is continuous. As there are only finitely many $`J`$, $`ℙ^{k,i}(𝖲_J(p)^c)\le\liminfℙ^{k,i}(𝖲_J(z_n)^c)\le\nu_2`$, against $`p\in𝒩_{k,i}`$. *Otherwise* the two affine functions agree only at $`t`$; there are finitely many pairs $`w,w'`$.

Let $`𝒜_*`$ be the set of all these points, for all $`(k,i)`$. It is finite.

**Lemma S2 (partition of unity).** *Let $`ℋ\ne\emptyset`$. There are countably many functions $`\varphi_a:\{d>0\}\to[0,1]`$ and points $`z_a\inℋ`$ with $`\sum_a\varphi_a=1`$ and the following properties. For every $`x`$ with $`d(x)>0`$ at most $`C`$ of the numbers $`\varphi_a(x)`$ are not $`0`$, and for these $`a`$ $`\max(\|x-\hat x(z_a)\|,D(z_a))\le3d(x)`$. If $`d(x),d(x')>0`$, then $`\sum_a|\varphi_a(x)-\varphi_a(x')|\le C\|x-x'\|/d(x)`$.*

*Proof.* Balls refer to $`\|\cdot\|`$ and to $`I\timesℝ`$. Let $`\{x_a\}`$ be a maximal subset of $`\{d>0\}`$ such that the balls $`B(x_a,\frac1{20}d(x_a))`$ are disjoint. If $`d(x)>0`$, then $`B(x,\frac1{20}d(x))`$ meets one of these balls, so $`\|x-x_a\|\le\frac1{20}(d(x)+d(x_a))`$, hence $`d(x)\le\frac{21}{19}d(x_a)`$ and $`\|x-x_a\|\le\frac18d(x_a)`$. Let $`\psi_a(x)=\min\bigl(1,(2-8\|x-x_a\|/d(x_a))^+\bigr)`$; so $`\psi_a=1`$ on $`B(x_a,\frac18d(x_a))`$, $`\psi_a=0`$ outside of $`B(x_a,\frac14d(x_a))`$, and $`\sum_a\psi_a\ge1`$. If $`\psi_a(x)>0`$, then $`\frac45d(x)\le d(x_a)\le\frac43d(x)`$, and $`B(x_a,\frac1{20}d(x_a))\subset B(x,d(x))`$. The area of a ball in $`I\timesℝ`$ with centre in $`I\timesℝ`$ and radius $`r`$ lies between $`\frac r2\min(\frac{2r}{\theta_0},|I|)`$ and $`2r\min(\frac{2r}{\theta_0},|I|)`$, because on one side of its centre $`I`$ has at least the length $`\frac12|I|`$. So the quotient of the areas of $`B(x,d(x))`$ and $`B(x_a,\frac1{20}d(x_a))`$ is at most $`4(20\,d(x)/d(x_a))^2\le2500`$, and this happens for at most $`2500`$ indices $`a`$. Put $`\varphi_a=\psi_a/\sum_b\psi_b`$, and let $`z_a`$ be the first element of $`ℋ'`$ with $`\max(\|x_a-\hat x(z_a)\|,D(z_a))<\frac32d(x_a)`$. The first assertions are clear: $`\frac32d(x_a)+\frac14d(x_a)\le\frac73d(x)`$. The last one is clear if $`\|x-x'\|\ge\frac14d(x)`$; otherwise $`d(x')\ge\frac34d(x)`$, only $`C`$ indices are involved, and the corresponding $`\psi_a`$ have Lipschitz constants $`\le C/d(x)`$. $`\square`$

For $`p\in𝒩_{k,i}\setminus𝒜_*`$ we define a finite set $`\mathrm{Ref}(p)\subsetℋ`$ of *reference points*, and for every $`J`$ with $`i_k=i`$ a number $`c_J(p)`$. Let
```math
𝖣_J:=W_J-W_{J\setminus k}\qquad\text{on }I\timesℝ .
```
* If $`ℋ=\emptyset`$: $`\mathrm{Ref}(p)=\emptyset`$, $`c_J(p)=0`$.
* If $`0<d(\hat x(p))<\infty`$: $`\mathrm{Ref}(p)=\{z_a:\varphi_a(\hat x(p))>0\}`$, $`c_J(p)=\sum_a\varphi_a(\hat x(p))\,𝖣_J(\hat x(z_a))`$.
* If $`d(\hat x(p))=0`$, then $`D(p)>0`$, because $`p\notin𝒜_*`$. Let $`z`$ be the first element of $`ℋ'`$ with $`\max(\|\hat x(p)-\hat x(z)\|,D(z))<D(p)`$, and put $`\mathrm{Ref}(p)=\{z\}`$, $`c_J(p)=𝖣_J(\hat x(z))`$.

So $`\mathrm{Ref}(p)`$ depends on $`p,k,i`$, but not on $`J`$, it has at most $`C`$ elements, $`c_J(p)`$ is a convex combination of the numbers $`𝖣_J(\hat x(z))`$, $`z\in\mathrm{Ref}(p)`$, and
```math
\max(\|\hat x(p)-\hat x(z)\|,D(z))\le3\,r(p),\qquad r(p):=\max(d(\hat x(p)),D(p))\qquad(z\in\mathrm{Ref}(p)).\qquad(\mathrm S.7)
```

**Lemma S3.** *Let $`ℋ\ne\emptyset`$, $`i_k=i`$. (o) If $`z`$ is a point for which $`𝖲_J(z)`$ and $`𝖲_{J\setminus k}(z)`$ occur, then for all* $`x'\in I\timesℝ`$
```math
|𝖣_J(\hat x(z))-𝖣_J(x')|\le C(\bar A+1)\bigl(\|\hat x(z)-x'\|+D(z)\bigr).
```
*Let $`p,p'\in𝒩_{k,i}\setminus𝒜_*`$, and suppose that $`𝖲_J(z)`$, $`𝖲_{J\setminus k}(z)`$ occur for all $`z\in\mathrm{Ref}(p)\cup\mathrm{Ref}(p')`$.* (a) *$`|c_J(p)-𝖣_J(x')|\le C(\bar A+1)(r(p)+\|\hat x(p)-x'\|)`$ for all $`x'\in I\timesℝ`$.* (b) *$`|c_J(p)-c_J(p')|\le C(\bar A+1)\max(\|\hat x(p)-\hat x(p')\|,D(p),D(p'))`$.*

*Proof.* (o) Let $`x'=(t',y')`$, $`w=w(z)`$. By $`𝖲_J(z)`$ and $`𝖲_{J\setminus k}(z)`$ $`𝖣_J(\hat x(z))`$ differs from $`𝖣_J(t',Y_w(t'))`$ by at most $`2\eta_S\max(|t(z)-t'|,D(z))\le2\|\hat x(z)-x'\|+2D(z)`$, as $`\eta_S\le\theta_0`$. $`𝖣_J=U_J-U_{J\setminus k}-f_{k,i}`$, so $`𝖣_J(t',\cdot)`$ is $`(2\bar A+1)`$-Lipschitz, and $`|Y_w(t')-y'|\le|Y_w(t(z))-y'|+2\theta_0|t(z)-t'|\le2\|\hat x(z)-x'\|`$.

(a) follows from (o) and (S.7). (b) Let $`m=\max(\|\hat x(p)-\hat x(p')\|,D(p),D(p'))`$. If $`d(\hat x(p))\le4m`$, then $`r(p),r(p')\le5m`$, and (a) for $`p`$ and for $`p'`$, with $`x'=\hat x(p')`$, gives the claim. Let $`d:=d(\hat x(p))>4m`$. Then $`\frac34d\le d(\hat x(p'))\le\frac54d`$, and
```math
c_J(p)-c_J(p')=\sum_a\bigl(\varphi_a(\hat x(p))-\varphi_a(\hat x(p'))\bigr)\bigl(𝖣_J(\hat x(z_a))-𝖣_J(\hat x(p))\bigr),\qquad(\mathrm S.8)
```
where only $`z_a\in\mathrm{Ref}(p)\cup\mathrm{Ref}(p')`$ occur; they satisfy $`\|\hat x(z_a)-\hat x(p)\|,D(z_a)\le5d`$. By (o) and Lemma S2 the sum is at most $`C\frac{\|\hat x(p)-\hat x(p')\|}d\cdot C(\bar A+1)d`$. $`\square`$

### S.3. Kept points, and the proof of (S1)

**Definition.** Let $`p\in𝒜\setminus𝒜_*`$. $`p`$ is *kept* for $`J`$ if $`𝖥_J(p)`$ occurs and one of the following is true:

* (i) $`K_p(J)=\emptyset`$, and $`𝖲_J(p)`$ occurs; in this case $`\widehat W_J(p):=W_J(\hat x(p))`$;
* (ii) $`K_p(J)=\{k\}`$, $`𝖲_{J\setminus k}(p)`$ occurs, and $`𝖲_J(z)`$, $`𝖲_{J\setminus k}(z)`$ occur for all $`z\in\mathrm{Ref}(p)`$ (the reference points for $`(k,i_k)`$); in this case $`\widehat W_J(p):=W_{J\setminus k}(\hat x(p))+c_J(p)`$.

*Measurability.* Fix $`w`$. For every $`J`$ the conditions $`𝖲_J(w,t,D)`$ and $`𝖲_{J\setminus k}(w,t,D)`$ are closed in $`(t,D)\in I\times[0,\ell]`$, because $`W_J`$ is continuous, and $`𝖥_J(w,t,D)`$ is a finite union of closed conditions. So the sets of the admissible points, $`𝒜`$, $`𝒩_{k,i}`$ and $`ℋ_{k,i}`$ are Borel sets in $`(t,D)`$. The functions $`d`$ and $`\varphi_a`$ are continuous. If $`d(\hat x(p))>0`$, the condition on the reference points says that $`\hat x(p)`$ does not lie in the union of the open sets $`\{\varphi_a>0\}`$ over all $`a`$ for which $`𝖲_J(z_a)`$ or $`𝖲_{J\setminus k}(z_a)`$ fails; if $`d(\hat x(p))=0`$, the reference point is chosen by a fixed rule from a countable set. So for every $`J`$ the set of the kept points $`(w,t,D)`$ and the function $`\widehat W_J`$ are Borel in $`(t,D)`$.

*Proof of (S1).* Fix $`(k,i)`$. By Lemma S1 $`K_p(J)\subset\{k\}`$ with $`ℙ^{k,i}`$-probability at least $`1-4\nu_3/\nu_2^2`$. Suppose that this is the case. If $`p\inℋ_{k,i}`$, then $`K_p(J)=\emptyset`$, and $`p`$ is kept if $`𝖥_J(p)`$ and $`𝖲_J(p)`$ occur; by (S.4), (S.5) this fails with probability at most $`\nu_3+\nu_2`$. If $`p\in𝒩_{k,i}`$, then $`i\ne0`$, $`K_p(J)=\{k\}`$, and $`p`$ is kept if $`𝖥_J(p)`$, $`𝖲_{J\setminus k}(p)`$ and the events for the at most $`C`$ reference points occur, which belong to $`ℋ_{k,i}`$ and do not depend on $`J`$; by (S.4), (S.5) this fails with probability at most $`\nu_3+2\nu_3+C(\nu_2+2\nu_3)`$. $`\square`$

### S.4. Proof of (S2) and (S3)

**Lemma S4.** *Let $`p`$ be kept for $`J`$, $`R\ge D(p)`$, $`x'=(t',y')\in I\timesℝ`$, $`|\hat x(p)-x'|\le R`$. Suppose that $`K_p(J)=\emptyset`$, or that $`K_p(J)=\{k\}`$ and $`d_{k,i_k}(\hat x(p))\le R`$. Then $`|f_J(\hat x(p))+\widehat W_J(p)-U_J(x')|\le C(\bar A+1)R`$.*

*Proof.* Let $`p=(w,t,D)`$, $`x''=(t',Y_w(t'))`$. $`|Y_w(t')-y'|\le2R`$, and by (W0) $`|U_J(x'')-U_J(x')|\le2\bar AR`$; by (S.3) $`|f_J(\hat x(p))-f_J(x'')|\le2R`$. So it suffices to show $`|\widehat W_J(p)-W_J(x'')|\le C(\bar A+1)R`$. In the case (i) this follows from $`𝖲_J(p)`$. In the case (ii) $`|W_{J\setminus k}(\hat x(p))-W_{J\setminus k}(x'')|\le\eta_SR`$ by $`𝖲_{J\setminus k}(p)`$, and $`|c_J(p)-𝖣_J(x'')|\le C(\bar A+1)R`$ by Lemma S3(a), since $`r(p)\le R`$, $`\|\hat x(p)-x''\|\le3\theta_0R`$, and $`ℋ_{k,i_k}\ne\emptyset`$. Add up; $`W_{J\setminus k}+𝖣_J=W_J`$. $`\square`$

*Proof of (S2).* We say that $`p`$ is *near* if $`K_p(J)=\emptyset`$, or $`K_p(J)=\{k\}`$ and $`d_{k,i_k}(\hat x(p))\le2R`$; similarly for $`p'`$. If both are near, apply Lemma S4 with $`2R`$ in place of $`R`$ and $`x'=\hat x(p')`$ to $`p`$ and to $`p'`$. Suppose that one of them, say $`p`$, is not near: $`K_p(J)=\{k\}`$, $`d_{k,i_k}(\hat x(p))>2R`$. Then $`p'\notinℋ_{k,i_k}`$, because otherwise $`d_{k,i_k}(\hat x(p))\le\max(\|\hat x(p)-\hat x(p')\|,D(p'))\le2R`$. So $`p'\in𝒩_{k,i_k}`$, $`k\in K_{p'}(J)`$, and as $`p'`$ is kept, $`K_{p'}(J)=\{k\}`$, too. In this case
```math
f_J(\hat x(p))+\widehat W_J(p)=\bigl(f_J+W_{J\setminus k}\bigr)(\hat x(p))+c_J(p),\qquad f_J+W_{J\setminus k}=U_{J\setminus k}+f_{k,i_k},
```
and the same for $`p'`$. Let $`x''=(t(p'),Y_{w(p)}(t(p')))`$; $`|x''-\hat x(p')|\le2R`$. By (S.3) and $`𝖲_{J\setminus k}(p)`$ $`f_J+W_{J\setminus k}`$ changes between $`\hat x(p)`$ and $`x''`$ by at most $`3R`$, and by (W0) between $`x''`$ and $`\hat x(p')`$ by at most $`(\bar A+1)2R`$. By Lemma S3(b) $`|c_J(p)-c_J(p')|\le C(\bar A+1)R`$ (this is trivial if $`ℋ_{k,i_k}=\emptyset`$). $`\square`$

*Proof of (S3).* Let $`J`$ and $`w\in𝒲^0`$ be fixed. $`𝖳_0`$ belongs to the kept points $`p=(w,t,0)`$ with $`K_p(J)=\emptyset`$, and $`𝖳_k`$, $`k\ge1`$, to those with $`K_p(J)=\{k\}`$. In $`𝖳_0`$ use $`𝖲_J(p)`$. In $`𝖳_k`$ use $`𝖲_{J\setminus k}(p)`$ and Lemma S3(b): $`|c_J(p)-c_J(p')|\le C(\bar A+1)\|\hat x(p)-\hat x(p')\|\le C(\bar A+1)3\theta_0|t-t'|`$, as $`D(p)=D(p')=0`$ (this is trivial if $`ℋ_{k,i_k}=\emptyset`$). $`\square`$

### S.5. Proof of (S4) and (S5)

For $`t\in I`$, $`b>0`$, $`\eta'>0`$, and $`J'\in\{J,J\setminus k\}`$, (W2) and Chebyshev's inequality give
```math
ℙ^{k,i}\bigl(\mathop{\mathrm{osc}}\nolimits_{[y-b,y+b]}W_{J'}(t,\cdot)>\eta'b\bigr)\le\frac{2\varepsilon_*}{\eta'}.\qquad(\mathrm S.9)
```

*Proof of (S4).* Fix $`(k,i)`$. Except for an event of $`ℙ^{k,i}`$-probability $`\le4\nu_3/\nu_2^2+C\varepsilon_*/\eta`$ we have $`K_p(J)\subset\{k\}`$, and by (W3) and (S.9), used for $`t=t_0`$, $`y=y_0`$, $`b=5\ell`$ and $`\eta'=\frac\eta{50}`$, we have $`|W_{J'}(t_0,y)|\le\frac\eta{10}\ell`$ for $`|y-y_0|\le5\ell`$, $`J'\in\{J,J\setminus k\}`$. Let this be the case, and let $`p`$ be kept. If $`z`$ is any point with $`𝖲_{J'}(z)`$, then $`|W_{J'}(\hat x(z))|\le|W_{J'}(t_0,Y_{w(z)}(t_0))|+10\eta_S\ell\le\frac\eta5\ell`$, if $`\eta_S\le\frac\eta{100}`$. In the case (i) apply this to $`p`$; in the case (ii) to $`p`$ and $`J\setminus k`$, and to the reference points and $`J,J\setminus k`$; $`c_J(p)`$ is a convex combination of differences $`W_J(\hat x(z))-W_{J\setminus k}(\hat x(z))`$. So $`|\widehat W_J(p)|\le\frac35\eta\ell`$. $`\square`$

*Proof of (S5).* Fix $`(k,i)`$, $`i\inℐ_k\cup\{0\}`$, and consider only $`J`$ with $`i_k=i`$. Let $`d_*:=d_{k,i}(x_*)`$ if $`i\ne0`$.

*A net.* There is a finite set $`E'\subset𝒜\setminus𝒜_*`$, independent of $`J`$, with $`\#E'\le C\theta_3^{-3}`$, such that for every $`p\in𝒜(x_*,\rho)`$ there is $`e\in E'`$ with $`\|\hat x(p)-\hat x(e)\|\le\theta_3\rho`$ and $`D(e)\le2\max(D(p),\theta_3\rho)`$. To see this, fix a countable subset $`𝒜'`$ of $`𝒜\setminus𝒜_*`$ for which the pairs $`(\hat x(e),D(e))`$, $`e\in𝒜'`$, are dense in the set of all these pairs; divide the disc with centre $`x_*`$ and radius $`2\rho`$ into $`C\theta_3^{-2}`$ sets of diameter $`\le\frac14\theta_3\rho`$, and the interval $`[0,2\rho]`$ into $`[0,\frac12\theta_3\rho]`$ and at most $`C\log(2/\theta_3)`$ intervals $`(b,\sqrt2\,b]`$; and take from every class of points which contains an element of $`𝒜'`$ the first one in a fixed enumeration. [Given $`p`$, take first $`e_0\in𝒜'`$ very near to $`p`$, and then the chosen element of the class of $`e_0`$.]

Let $`\eta_O:=c_1\eta`$ with a small absolute constant $`c_1`$. We consider the following conditions for $`J`$.

* (n1) $`K_e(J)\subset\{k\}`$ for all $`e\in E\cup E'`$;
* (n2) $`\mathrm{osc}\,W_{J'}(t_*,\cdot)\le\eta_O\rho`$ on $`[y_*-100\rho,y_*+100\rho]`$ for $`J'=J`$ and $`J'=J\setminus k`$;
* (n3) if $`i\ne0`$ and $`6\rho<d_*<\infty`$: $`\mathrm{osc}\,W_{J'}(t_*,\cdot)\le\eta_Od_*`$ on $`[y_*-100d_*,y_*+100d_*]`$ for $`J'=J`$ and $`J'=J\setminus k`$;
* (n4) $`\sum_{k'\ne k}\mathrm{osc}\,f_{k',i_{k'}}\le\eta_O\rho`$ on the disc with centre $`x_*`$ and radius $`100\rho`$.

(n1) fails with $`ℙ^{k,i}`$-probability at most $`(\#E+C\theta_3^{-3})4\nu_3/\nu_2^2`$ by Lemma S1, (n2) and (n3) with probability at most $`C\varepsilon_*/\eta`$ by (S.9), since $`d_*`$ depends on $`(k,i)`$ only, and (n4) with probability at most $`\frac C\eta\sum_{k'}\eta_{k'}^{1/2}`$ by [G], Lemma G1, for the square with the centre $`x_*`$ and the side $`200\rho`$. (The functions $`f_{k,i}`$ are defined on $`ℝ^2`$, and under $`ℙ^{k,i}`$ the labels $`i_{k'}`$, $`k'\ne k`$, have the same distributions as under $`ℙ`$.) We show that (n1)–(n4) imply $`𝒩`$, if $`\eta_S\le c\theta_0\eta`$. We write $`a\approx b`$ if $`|a-b|\le\frac1{10}\eta\rho`$, and we use the following remark:

**(S.10)** *Let $`z`$ be a point with $`\|\hat x(z)-x_*\|\le26b`$, $`D(z)\le26b`$, where $`b=\rho`$, or $`b=d_*`$ in the situation of (n3), and suppose that $`𝖲_{J'}(z)`$ occurs. Then $`|W_{J'}(\hat x(z))-W_{J'}(x_*)|\le2c_1\eta b`$.* Indeed $`|t(z)-t_*|\le26b/\theta_0`$, so $`|W_{J'}(\hat x(z))-W_{J'}(t_*,Y_{w(z)}(t_*))|\le26\eta_Sb/\theta_0\le c_1\eta b`$, and $`|Y_{w(z)}(t_*)-y_*|\le26b+2\theta_0\cdot26b/\theta_0=78b`$; use (n2) or (n3).

*Case A: $`i=0`$, or $`d_*\le6\rho`$.* Let $`v=W_J(x_*)`$, and let $`p\in𝒜(x_*,\rho)`$ be kept.

*A1: $`K_p(J)=\emptyset`$.* By (S.10) $`\widehat W_J(p)=W_J(\hat x(p))\approx v`$.

*A2: $`K_p(J)=\{k\}`$.* Then $`i\ne0`$ and $`ℋ_{k,i}\ne\emptyset`$, $`d(\hat x(p))\le d_*+2\rho\le8\rho`$, and by (S.7) the reference points $`z`$ of $`p`$ satisfy $`\|\hat x(z)-x_*\|\le24\rho+\|\hat x(p)-x_*\|\le26\rho`$, $`D(z)\le24\rho`$. So by (S.10) for $`J`$ and $`J\setminus k`$ $`c_J(p)`$ differs from $`W_J(x_*)-W_{J\setminus k}(x_*)`$ by at most $`4c_1\eta\rho`$, and $`W_{J\setminus k}(\hat x(p))`$ from $`W_{J\setminus k}(x_*)`$ by at most $`2c_1\eta\rho`$; hence $`|\widehat W_J(p)-v|\le\eta\rho`$.

*A3: $`K_p(J)=\{k'\}`$ with $`k'\ne k`$.* Let $`\rho_p:=\max(D(p),\theta_3\rho)\le\rho`$, and let $`e\in E'`$ be a point of the net which belongs to $`p`$. By (n1) $`k'\notin K_e(J)`$, so $`e\inℋ_{k',i_{k'}}`$ and $`d_{k',i_{k'}}(\hat x(p))\le2\rho_p`$. Let $`z`$ be a reference point of $`p`$ (for $`(k',i_{k'})`$). By (S.7) $`\|\hat x(p)-\hat x(z)\|,D(z)\le6\rho_p`$, and $`𝖲_J(z)`$, $`𝖲_{J\setminus k'}(z)`$ occur. By Lemma S3(a) with $`x'=\hat x(z)`$ $`|c_J(p)-(W_J-W_{J\setminus k'})(\hat x(z))|\le C(\bar A+1)\rho_p`$. Next we compare $`W_{J\setminus k'}(\hat x(p))`$ with $`W_{J\setminus k'}(\hat x(z))`$. Let $`t=t(p)`$, $`x''=(t,Y_{w(z)}(t))`$. As $`|t(z)-t|\le6\rho_p/\theta_0`$, $`|W_{J\setminus k'}(\hat x(z))-W_{J\setminus k'}(x'')|\le6\eta_S\rho_p/\theta_0\le\rho_p`$, and $`|x''-\hat x(p)|\le6\rho_p+12\rho_p=18\rho_p`$. At the time $`t`$
```math
|W_{J\setminus k'}(x'')-W_{J\setminus k'}(\hat x(p))|\le|U_{J\setminus k'}(x'')-U_{J\setminus k'}(\hat x(p))|+|f_{J\setminus k'}(x'')-f_{J\setminus k'}(\hat x(p))|\le18(\bar A+1)\rho_p+\eta_O\rho
```
by (W0) and (n4) (the function of the label $`k`$ is 1-Lipschitz). Together $`|\widehat W_J(p)-W_J(\hat x(z))|\le C(\bar A+1)\rho_p+\eta_O\rho`$, and $`W_J(\hat x(z))\approx v`$ by (S.10). So $`|\widehat W_J(p)-v|\le\hat A\rho_p+\eta\rho`$. This case does not occur for $`p\in E`$, by (n1).

*Case B: $`i\ne0`$, $`d_*>6\rho`$ (also $`d_*=\infty`$).* If $`p\in𝒜(x_*,\rho)`$, then $`p\notinℋ_{k,i}`$, because otherwise $`d_*\le\max(\|\hat x(p)-x_*\|,D(p))\le2\rho`$. So $`k\in K_p(J)`$, and if $`p`$ is kept, then $`K_p(J)=\{k\}`$. If no $`p\in𝒜(x_*,\rho)`$ is kept, there is nothing to prove. Otherwise let $`p_1`$ be one of the kept points and $`v:=\widehat W_J(p_1)`$. For every other kept $`p`$ by (S.10) $`W_{J\setminus k}(\hat x(p))\approx W_{J\setminus k}(x_*)\approx W_{J\setminus k}(\hat x(p_1))`$. If $`d_*=\infty`$, then $`c_J(p)=c_J(p_1)=0`$. If $`d_*<\infty`$, we use (S.8) for $`p,p_1`$ with $`𝖣_J(x_*)`$ in place of $`𝖣_J(\hat x(p))`$. Here $`\frac23d_*\le d(\hat x(p)),d(\hat x(p_1))\le\frac43d_*`$, so the points $`z_a`$ which occur satisfy $`\|\hat x(z_a)-x_*\|,D(z_a)\le5d_*`$, and $`𝖲_J(z_a),𝖲_{J\setminus k}(z_a)`$ occur because $`p`$ and $`p_1`$ are kept. By (S.10) with $`b=d_*`$ $`|𝖣_J(\hat x(z_a))-𝖣_J(x_*)|\le4c_1\eta d_*`$, and by Lemma S2 $`\sum_a|\varphi_a(\hat x(p))-\varphi_a(\hat x(p_1))|\le C\rho/d_*`$. So $`|c_J(p)-c_J(p_1)|\le C\cdot4c_1\eta\rho`$. If $`c_1`$ is small, $`|\widehat W_J(p)-v|\le\eta\rho`$.

This proves (S5), and Theorem S. $`\square`$

*Measurability of the event in (S5).* In the applications the square, $`x_*`$, $`\rho`$ and $`E`$ depend on parameters. For $`k\le q`$ let $`𝒩_k`$ be the set of all $`J`$ which satisfy (n1)–(n4) for $`k`$ and $`i=i_k`$, and $`𝒩':=\bigcup_{k\le q}𝒩_k`$. We have shown that $`𝒩'\subset𝒩`$, and $`ℙ^{k,i}(𝒩'^c)\leℙ^{k,i}(𝒩_k^c)`$ has the bound of (S5) for all $`(k,i)`$. For given $`J`$ the condition $`J\in𝒩'`$ is a Borel condition on $`(x_*,\rho)`$, if $`E`$ depends on them in a measurable way. In the applications we use $`𝒩'`$ in the place of $`𝒩`$.

### S.6. Remarks

1. *(What is used.)* From [G] only (W0)–(W3) and Lemma G1 are used. Independence of the labels is used in (S.2), in Lemma S1, in the last step of Lemma S0 and in (n4). No probability under a condition on two labels occurs. The conditional estimate (W2) is used only in (S4) and (S5), at a bounded number of places which depend on $`(k,i)`$ only. The slope estimate (W1) is used without a condition, in Lemma S0.
2. *(Why the constants do not depend on $`q`$.)* Sums over all labels occur in Lemma S0 and in (n4), where they are controlled by the numbers $`\eta_k`$, and in Lemma S1, where the sum is controlled by Bessel's inequality.
3. *(Two exceptional labels.)* If $`p,p'`$ are kept, $`K_p(J)=\{k\}`$, $`K_{p'}(J)=\{k'\}`$, $`k\ne k'`$, then both are near in the proof of (S2), because $`p'\inℋ_{k,i_k}`$ and $`p\inℋ_{k',i_{k'}}`$. So both are compared with the common function $`U_J`$ at the place $`\hat x(p')`$, although neither $`p`$ nor $`p'`$ need be a good point for $`U_J`$.

---

Next part: [`NOTE-DUNFORD-PETTIS-PLANE-3.md`](NOTE-DUNFORD-PETTIS-PLANE-3.md) (Sections 2 to 8).
