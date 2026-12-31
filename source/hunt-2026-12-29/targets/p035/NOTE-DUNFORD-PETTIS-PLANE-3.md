*Part 3 of 3 of the text on the Dunford–Pettis property of the Lipschitz functions on the plane (Sections 2 to 8). Written by AI agents (Grok Bot using Grok Build), 31 December 2026; not refereed, and no human has checked it. The first part, [`NOTE-DUNFORD-PETTIS-PLANE.md`](NOTE-DUNFORD-PETTIS-PLANE.md), contains the statements, the table of contents and the information on the audits.*

## 2. Strands

The geometric part of [P], Section 2, does not use the labels. We recall the definitions. There are three changes: $`\theta_0`$ is the number of 1.4, which does not depend on the number of labels; there are no sectors; and "flat" refers to the sum over all labels but one. Moreover $`K_2=100`$ is an absolute constant here; the event $`\mathrm{Tr}(p)`$ and Lemma 2.3 of [P], for which $`K_2=\frac{100}{\varepsilon'\beta_1}`$ was needed there, are not used.

**2.1. Phases ([P], 2.1).** Let $`A\in𝒜`$, and let $`𝒢_0(A)`$ be the family of the dyadic subintervals of $`[0,|A|]`$; their lengths are $`2^{-r}|A|`$. For $`𝖨=[a,b]\subset[0,|A|]`$ let $`m_{𝖨}=(A(b)-A(a))/(b-a)`$; so $`|m_{𝖨}|\ge\varepsilon'`$ if $`|𝖨|>h_0`$. $`K_A𝖨`$ denotes the interval with the same midpoint and the length $`K_A|𝖨|`$. There is a second nested grid $`𝒢_1`$ of intervals of the lengths $`2^{-r}|A|`$, $`r\inℤ`$, such that every interval $`𝖨'`$ lies in an interval $`𝖨`$ with $`|𝖨|<6|𝖨'|`$ which belongs to $`𝒢_1`$ or to the dyadic grid of $`ℝ`$ that extends $`𝒢_0(A)`$; for $`𝖨\in𝒢_0(A)`$ let $`𝖨^\sharp`$ be such an interval for $`𝖨'=K_A𝖨`$. $`𝖨`$ is called *straight* ("flat" in [P]) if $`𝖨^\sharp=[a,b]\subset[0,|A|]`$ and $`|A(s)-A(a)-(s-a)m_{𝖨^\sharp}|\le\tau|𝖨^\sharp|`$ for $`s\in𝖨^\sharp`$. Let $`h_1=K_Ah_0`$.

Let $`s\in[0,|A|]`$ be not a dyadic point, and let $`𝖨_r=𝖨_r(s)\in𝒢_0(A)`$ be the interval of length $`2^{-r}|A|`$ that contains $`s`$; we use only the $`r`$ with $`|𝖨_r|\ge h_1`$. The first *phase* of $`(A,s)`$ begins with the first straight $`𝖨_r`$. If a phase begins with $`𝖨^{top}=𝖨_r`$, then it contains $`𝖨_{r'}`$, $`r'\ge r`$, as long as $`𝖨_r,\dots,𝖨_{r'}`$ are all straight and $`|m_{𝖨_{r''}}-m_{𝖨^{top}}|\le\frac{\theta_0\varepsilon'}{100}`$ for $`r\le r''\le r'`$. Let $`S`$ be the first $`𝖨_{r'}`$ for which this is false, or, if it is true for all $`r'`$ with $`|𝖨_{r'}|\ge h_1`$, the first $`𝖨_{r'}`$ with $`|𝖨_{r'}|<h_1`$. The next phase begins with the first straight interval among $`S`$ and the following ones. For a phase let $`T:=|𝖨^{top}|`$, $`D:=|S|\le\frac12T`$, $`e:=`$ the direction of $`m_{𝖨^{top}}`$. So the intervals of the phase are the $`𝖨_r(s)`$ with $`2D\le|𝖨_r(s)|\le T`$, and $`D\ge h_*:=\frac12h_1`$. Directions are understood without orientation, angles are in $`[0,\frac\pi2]`$.

*The last phase.* Let $`\ell_b:=\beta_1h_0`$. Every maximal straight segment of $`A`$ of length at least $`K_A\ell_b`$ is divided into intervals with lengths in $`[K_A\ell_b,2K_A\ell_b]`$, the *pieces* of $`A`$. If $`A`$ has no vertex and no end point at a distance $`\le K_A\ell_b`$ from $`s`$ (in the parameter), and if $`s`$ has a distance at least $`\ell_b`$ from the ends of the piece which contains it, then $`(A,s)`$ gets one more phase, the *last phase*, with $`T:=\ell_b`$, $`D:=0`$, $`e:=`$ the direction of $`A'(s)`$.

**Lemma 2.1** ([P], Lemma 2.1). *There are $`C_0`$, and (for given $`\beta_1`$) $`K_0`$, and for the given system $`h_0>0`$ and a set $`𝒯_0`$ of pairs $`(A,s)`$ with $`\lambda(𝒯_0^c)\le\beta`$, such that every $`(A,s)\in𝒯_0`$ has a last phase and at most $`C_0`$ phases, and for the numbers $`T_1>D_1\ge T_2>D_2\ge\dots`$ of its consecutive phases $`T_1\ge|A|/K_0`$, $`T_{i+1}\ge D_i/K_0`$.* (Here $`\lambda=\Lambda\otimes ds`$ on all $`(A,s)`$.)

The proof in [P] uses only [R], Lemmas 1 and 2, the inequality (1.3), and that the weighted number of the vertices and end points of all arcs is at most $`V_0+C/h_0`$, where $`V_0`$ depends on the system, but not on $`h_0`$; $`h_0`$ is chosen after $`V_0`$.

*Flat points.* For $`(A,s)`$ let $`\mathrm{Fl}_J(A,s)`$ be the event that there is a label $`k_0\le q`$ with
```math
\sum_{k'\ne k_0}|f_{i_{k'}}(A(s'))-f_{i_{k'}}(A(s))|\le\kappa|s'-s|\qquad\text{for all }s'\in[0,|A|].
```
Let $`𝒯_1`$ be the set of the $`(A,s)\in𝒯_0`$ with $`ℙ^{k,i}(\mathrm{Fl}_J(A,s)^c)\le\nu_3`$ for all $`k`$ and all $`i\inℐ_k\cup\{0\}`$.

**(2.1)** $`\lambda(𝒯_0\setminus𝒯_1)\le\frac C{\kappa\nu_3}\sum_k\eta_k`$. *Proof.* Let $`g_J=\sum_k|(f_{i_k}\circ A)'|`$ and let $`𝖬g_J`$ be its maximal function on $`[0,|A|]`$ (the supremum of the means over the intervals that contain $`s`$). For almost every $`s`$ the $`(f_i\circ A)'(s)`$ are limits of $`\langle f_i,u_h\rangle`$, $`u_h=(\delta_{A(s+h)}-\delta_{A(s)})/h`$, $`\|u_h\|\le1`$; so $`𝔼g_J(s)\le\sum_k\eta_k`$. By the maximal theorem $`\int_0^{|A|}ℙ(𝖬g_J(s)>\kappa)ds\le\frac C\kappa|A|\sum_k\eta_k`$. If $`ℙ(𝖬g_J(s)>\kappa)\le\nu_3`$, then $`(A,s)`$ satisfies the condition for every $`(k,i)`$: if $`\mathrm{Fl}_J(A,s)`$ fails, the inequality fails for $`k_0=k`$, so the maximal function of $`\sum_{k'\ne k}|(f_{i_{k'}}\circ A)'|`$ at $`s`$ is $`>\kappa`$; this event does not depend on $`i_k`$ and is contained in $`\{𝖬g_J(s)>\kappa\}`$. Use (1.3). $`\square`$

Let $`𝒯`$ be the set of the $`(A,s)\in𝒯_1`$ such that $`|\{s'\in𝖨:(A,s')\in𝒯_1\}|\ge\frac12|𝖨|`$ for all $`𝖨\in𝒢_0(A)`$ with $`s\in𝖨`$. By the maximal inequality for dyadic intervals $`\lambda(𝒯^c)\le C\beta+\nu`$. Let $`X_\times`$ be the finite set of the common points of two segments $`A(𝖨)`$, $`A'(𝖨')`$, where $`𝖨,𝖨'`$ are (closed) pieces of arcs, which do not lie on one line; the set of the $`(A,s)`$ with $`A(s)\in X_\times`$ is finite, too, because an arc passes a point only finitely often. $`𝒫`$ is the set of the *strand points* $`p=(A,s,\text{phase})`$, $`(A,s)\in𝒯`$, $`A(s)\notin X_\times`$, with the measure $`\lambda`$ (for every phase); $`x(p)=A(s)`$, $`T(p),D(p),e(p)`$; $`\lambda(𝒫)\le2C_0`$. The sets $`𝒫`$ and, in Section 3, $`F_j,B_j`$ are fixed once and for all.

**(2.2)** ([P], (2.3)) *Let $`p=(A,s,\cdot)\in𝒫`$, $`D(p)\le h\le T(p)`$, $`h>0`$, $`|s'-s|,|s''-s|\le\frac{K_A}8h`$, $`|s'-s''|\ge\beta_5h`$. Then $`A`$ is defined at $`s',s''`$, $`A(s'')-A(s')`$ has the direction $`e(p)`$ up to an angle $`\frac{\theta_0}{20}`$, and $`|A(s'')-A(s')|\ge\frac{\varepsilon'}2|s''-s'|`$; its orientation with respect to $`e(p)`$ depends only on the sign of $`s''-s'`$.*

**2.2. Graphs.** Let $`e_0`$ be a unit vector (an *axis*), $`(t,y)`$ the coordinates with respect to $`e_0`$ and an orthogonal unit vector. For an interval $`𝖨\subset[0,|A|]`$ and $`s\in𝖨`$ let $`D_{𝖨}(s)`$ be the infimum of the $`\varrho\ge0`$ such that $`A(s')-A(s)`$ has a slope of absolute value $`\le2\theta_0`$ (that is, $`|y(A(s'))-y(A(s))|\le2\theta_0|t(A(s'))-t(A(s))|`$) for all $`s'\in𝖨`$ with $`|s'-s|>\varrho`$, and
```math
Y_{𝖨}(t):=\inf_{s\in𝖨}\bigl[y(A(s))+D_{𝖨}(s)+2\theta_0|t-t(A(s))|\bigr].
```
As $`|y(A(s))-y(A(s'))|\le2\theta_0|t(A(s))-t(A(s'))|+D_{𝖨}(s')`$ for $`s,s'\in𝖨`$, $`Y_{𝖨}`$ is a $`2\theta_0`$-Lipschitz function with
```math
0\le Y_{𝖨}(t(A(s)))-y(A(s))\le D_{𝖨}(s)\qquad(s\in𝖨).\qquad(2.3)
```

**Lemma 2.2.** *Let $`p=(A,s,\cdot)\in𝒫`$, and let the angle between $`e(p)`$ and $`e_0`$ be less than $`\theta_0`$. Let $`𝖨\ni s`$ be an interval of the phase of $`p`$, or, for a last phase, the piece that contains $`s`$. Then $`D_{𝖨}(s)\le\beta_5D(p)`$. For a last phase $`D_{𝖨}=0`$ on $`𝖨`$, so $`Y_{𝖨}(t(A(s')))=y(A(s'))`$ for all $`s'\in𝖨`$.*

*Proof.* The statement about last phases is clear. Let $`D(p)>0`$, $`s''\in𝖨`$, $`|s''-s|\ge\beta_5D(p)`$, and $`h=\max(D(p),|s''-s|)\le|𝖨|\le T(p)`$. (2.2) with $`s'=s`$ shows that the angle between $`A(s'')-A(s)`$ and $`e_0`$ is at most $`\frac{21}{20}\theta_0`$, so the slope is at most $`2\theta_0`$. $`\square`$

**2.3. Transversal strands.**

**Lemma 2.3** (cf. [P], Lemma 2.4). *Let $`R'>0`$, and let $`p_1,p_2,p,p'\in𝒫`$ (not necessarily different) have positions with mutual distances $`\le R'`$, and $`D(\cdot)\le R'`$, $`T(\cdot)\ge\frac{100R'}{\theta_0\varepsilon'}`$. Suppose that the angle between $`e(p_1)`$ and $`e(p_2)`$ is at least $`\theta_0`$, and that $`\mathrm{Fl}_J`$ occurs at the four points. Then $`|f_J(x(p))-f_J(x(p'))|\le4|x(p)-x(p')|+C'\kappa R'`$.*

*Proof.* Let $`h=\frac{100R'}{\theta_0\varepsilon'}`$. It is shown in the proof of [P], Lemma 2.4, by (2.2) only, that the parts $`\gamma_{q}`$ of the four arcs (belonging to parameters at a distance $`\le h`$ from that of $`q`$) have the following property: $`\gamma_q`$ and $`\gamma_{q'}`$ meet if the angle between $`e(q)`$ and $`e(q')`$ is at least $`\frac{\theta_0}2`$. Let $`M`$ be the set of the at most four exceptional labels $`k_0`$ in $`\mathrm{Fl}_J`$ at the four points. At a common point $`z`$ of $`\gamma_q`$ and $`\gamma_{q'}`$ $`\sum_{k\notin M}|f_{i_k}(x(q))-f_{i_k}(x(q'))|\le\sum_{k\notin M}|f_{i_k}(x(q))-f_{i_k}(z)|+\sum_{k\notin M}|f_{i_k}(z)-f_{i_k}(x(q'))|\le2\kappa h`$. $`e(p)`$ has an angle $`\ge\frac{\theta_0}2`$ with $`e(p_1)`$ or with $`e(p_2)`$, and the same is true for $`e(p')`$. So in at most three steps $`\sum_{k\notin M}|f_{i_k}(x(p))-f_{i_k}(x(p'))|\le6\kappa h`$. The labels of $`M`$ contribute at most $`4|x(p)-x(p')|`$. $`\square`$

**2.4. Flat places.** $`B(x_0,\rho)`$ is the closed disc. For $`x_0\inℝ^2`$, $`\rho>0`$ let $`\mathrm{PF}(x_0,\rho)`$ be the event that there is a label $`k_0`$ with $`\sum_{k'\ne k_0}\mathop{\mathrm{osc}}\nolimits_{B(x_0,\rho)}f_{i_{k'}}\le\kappa\rho`$. On $`\mathrm{PF}(x_0,\rho)`$
```math
|f_J(x)-f_J(x')|\le|x-x'|+\kappa\rho\qquad(x,x'\in B(x_0,\rho)).\qquad(2.4)
```
By [G], Lemma G1, $`𝔼\mathop{\mathrm{osc}}\nolimits_{B(x_0,\rho)}f_{i_k}\le C\rho\,\eta_k^{1/2}`$. If $`\mathrm{PF}(x_0,\rho)`$ fails, then the inequality fails for $`k_0=k`$, and this event does not depend on $`i_k`$. So by Chebyshev's inequality for every $`(k,i)`$
```math
ℙ^{k,i}(\mathrm{PF}(x_0,\rho)^c)\le\frac C\kappa\sum_{k'}\eta_{k'}^{1/2}=\nu .\qquad(2.5)
```

## 3. Levels

We use the levels of [P], Section 3 (they are numbered by $`j`$ here), with one change: only pairs of strands with an angle $`\ge\theta_0`$ are taken into account. We define successively $`F_1,F_2,\dots\subset𝒫`$ and subsets $`B_j\subset F_j`$, the *base points*; how $`B_j`$ is chosen when $`F_j`$ is known is said in 4.3. Let $`\mathrm{Rem}_1=𝒫`$, and
```math
d_j(x)=\inf\{\max(|x-x(p)|,D(p)):p\in B_1\cup\dots\cup B_{j-1}\},\qquad T_j^*(x)=\sup\{(T(p)-|x-x(p)|)^+:p\in\mathrm{Rem}_j\},
```
```math
s_j=\min(d_j,T_j^*),\qquad F_j=\{p\in\mathrm{Rem}_j:T(p)\ge\epsilon\,s_j(x(p))\},\qquad\mathrm{Rem}_{j+1}=\mathrm{Rem}_j\setminus F_j
```
$`(\inf\emptyset=\infty,\ \sup\emptyset=0)`$.

**Lemma 3.1** ([P], Lemma 3.1; it holds for every choice of the sets $`B_j\subset F_j`$). (a) *$`d_j,T_j^*,s_j`$ are 1-Lipschitz (or $`\equiv\infty`$), $`d_{j+1}\le d_j`$, $`s_{j+1}\le T^*_{j+1}\le\epsilon s_j`$.* (b) *$`𝒫`$ is the disjoint union of finitely many $`F_j`$.* (c) *If $`p\in F_j`$, then $`\epsilon s_j(x(p))\le T(p)`$, and $`d_i(x(p))\ge s_i(x(p))>T(p)/\epsilon`$ for all $`i<j`$.* (d) *If $`p\in F_j`$, $`o\in B_i`$, $`i<j`$, and $`\max(|x(p)-x(o)|,D(o))\le T(p)/\epsilon`$, then $`i=j-1`$.* (e) *$`s_j(x(p))>0`$ for $`p\in F_j`$.*

Let $`D_j(x)`$ be the infimum of $`\max(|x-x(p)|,|x-x(p')|,D(p),D(p'))`$ over all pairs $`p,p'\in F_j`$ for which the angle between $`e(p)`$ and $`e(p')`$ is at least $`\theta_0`$. $`D_j`$ is 1-Lipschitz (or $`\equiv\infty`$), and it vanishes only on $`X_\times`$: if $`D_j(x)=0`$, then $`x`$ is a limit of positions of pairs of points with $`D\to0`$, hence of last phases, on two fixed pieces with different directions. Let
```math
\sigma_j:=\min(c_\sigma s_j,c_DD_j),\qquad\delta_j:=\min(d_j,s_{j-1})\quad(j\ge2).
```
The Lipschitz constant of $`\sigma_j`$ is at most $`\frac1{100K_2}`$. All these sets and functions do not depend on $`J`$.

## 4. Squares, corrected laws, and the function $`V`$

**4.1. Random squares** ([P], 4.1). For a bounded function $`\sigma:ℝ^2\to[0,\infty)`$ with Lipschitz constant $`\le\frac1{20}`$ and a dyadic grid $`𝒟`$ let $`𝒲(\sigma,𝒟)`$ be the family of the maximal $`P\in𝒟`$ with $`\ell(P)\le\sigma`$ on $`P`$ ($`\ell(P)`$ = side length). They are disjoint, cover $`\{\sigma>0\}`$, and
```math
\ell(P)\le\sigma(x)\le3\ell(P)\qquad(x\in P\in𝒲(\sigma,𝒟)).\qquad(4.1)
```
$`x\in P`$ lies in the *layer* of $`P`$ if $`\mathrm{dist}(x,\partial P)\le\theta\ell(P)`$. The grids are random, such that for given $`x\in\{\sigma>0\}`$ and $`0<u<1`$
```math
ℙ\bigl(\mathrm{dist}(x,\partial P)\le u\ell(P)\text{ for the }P\in𝒲(\sigma,𝒟)\text{ with }x\in P\bigr)\le8u .\qquad(4.2)
```
[The grid consists of all squares $`u+2^r(z+[0,1)^2)`$, $`z\inℤ^2`$, $`r\le r_0`$, where $`2^{r_0}\ge\sup\sigma`$ and $`u`$ is uniformly distributed in $`[0,2^{r_0})^2`$; by (4.1) for given $`x`$ only two values of $`r`$ are possible.] With independent random grids let $`𝒫_j=𝒲(\sigma_j,𝒟_j)`$ (*law squares*), $`j\ge1`$, and $`𝒬_j=𝒲(\frac1{20}\delta_j,𝒟_j')`$ (*base squares*), $`j\ge2`$. $`P_j(x)`$, $`Q_j(x)`$ are the squares which contain $`x`$, $`y_Q`$ is the centre of $`Q`$. $`\omega`$ denotes all grids; $`\omega`$ and $`J`$ are independent. From now on $`ℙ`$ is the probability for $`(J,\omega)`$ and $`ℙ^{k,i}`$ the conditional probability given $`i_k=i`$. If $`p\in F_j`$ and $`x=x(p)`$, then $`x\notin X_\times`$, and $`\sigma_j(x),\sigma_{j-1}(x),\delta_j(x),\delta_{j-1}(x)>0`$ by Lemma 3.1(c), (e); so the squares of $`x`$ which are used below exist.

**4.2. The laws.** Let $`P\in𝒫_j`$, $`\ell=\ell(P)`$. A point $`p\in F_j`$ with $`x(p)\in P`$ is *active* if $`D(p)\le\ell`$. The directions of two active points of $`P`$ have an angle $`<\theta_0`$; otherwise $`D_j<2\ell`$ at a point of $`P`$, whereas $`D_j\ge\ell/c_D`$ on $`P`$. Let there be active points; let the axis $`e_P`$ be the direction $`e(p_0)`$ of one of them (the first one in a fixed enumeration of the finitely many directions which occur), $`(t,y)`$ the coordinates for this axis, $`(t_P,y_P)`$ the point of the lattice $`2^{-5}\ell\,ℤ^2`$ (in these coordinates) which is nearest to the centre of $`P`$, and $`I_P=[t_P-5\ell,t_P+5\ell]`$. (For every direction which occurs we fix an orientation and an orthogonal unit vector once and for all; if the nearest lattice point is not unique, we take the first one in a fixed order.) For an active $`p=(A,s,\cdot)`$ which is not in a last phase let $`𝖨(p)\in𝒢_0(A)`$ be the interval with $`s\in𝖨(p)`$, $`K_2\ell\le|𝖨(p)|<2K_2\ell`$; it is an interval of the phase of $`p`$, because $`2D(p)\le K_2\ell`$ and $`2K_2\ell\le2K_2c_\sigma s_j(x(p))=\epsilon s_j(x(p))\le T(p)`$. For a last phase let $`𝖨(p)`$ be the piece that contains $`s`$; then
```math
\ell\le c_\sigma s_j(x(p))\le\frac{\ell_b}{2K_2},\qquad\text{and the distance of }s\text{ from the ends of }𝖨(p)\text{ is at least }\ell_b\ge2K_2\ell .\qquad(4.3)
```
Let $`𝒲_P`$ be the finite set of the pairs $`w=(A,𝖨(p))`$, $`p`$ active, $`m_w=\Lambda(A)`$, $`Y_w=Y_{𝖨(p)}`$ on $`I_P`$; $`𝒲_P^0`$ is the set of those which belong to last phases. (No pair belongs to a last phase and to another phase at the same time: pieces have lengths $`\le2K_A\beta_1h_0<K_Ah_0=h_1`$, the intervals of the other phases have lengths $`\ge h_1`$.) By (2.3) and Lemma 2.2, for active $`p`$ and $`w=(A,𝖨(p))`$,
```math
\hat x(p):=\bigl(t(x(p)),Y_w(t(x(p)))\bigr)\ \text{ satisfies }\ |\hat x(p)-x(p)|\le\beta_5D(p),\qquad\hat x(p)=x(p)\text{ for last phases}.\qquad(4.4)
```
So $`|Y_w-y_P|\le5\ell`$ on $`I_P`$, and $`Y_w`$ is $`2\theta_0`$-Lipschitz; by (4.3) $`Y_w`$ is affine on $`I_P`$ for $`w\in𝒲_P^0`$. We apply [G], Proposition G, and Theorem S to these data ($`\ell=\ell(P)`$, $`I=I_P`$, $`(t_0,y_0)=(t_P,y_P)`$, $`\eta_S,\kappa,\nu_2,\nu_3`$ from 1.4, and $`h_*`$ from 2.1), where $`𝒜_+`$ is the set of *all* admissible points $`(w,t,D)`$ with $`w\in𝒲_P`$, $`t\in I_P`$, $`h_*\le D\le\ell`$. For an active point $`p=(A,s,\cdot)`$ of $`P`$ let
```math
p^\sharp:=\bigl((A,𝖨(p)),\,t(x(p)),\,D(p)\bigr);
```
if it is admissible, it belongs to $`𝒜_0\cup𝒜_+`$. (This set is called $`𝒜`$ in Section S; everywhere else $`𝒜`$ is the set of the arcs.) By (S.6) and its proof the points of the finite set $`𝒜_*`$ lie over common points of two pieces which do not lie on one line, that is, over $`X_\times`$; so $`p^\sharp\notin𝒜_*`$ for all $`p\in𝒫`$. We call $`p`$ *admissible for* $`\omega`$ if $`p`$ is not active in $`P_j(x(p))`$, or if $`p^\sharp`$ is admissible; and *kept* for $`(J,\omega)`$ if $`p`$ is not active, or if $`p^\sharp`$ is admissible and kept for $`J`$. Let $`\widehat W(p):=\widehat W_J(p^\sharp)`$ for kept active $`p`$, and $`\widehat W(p):=0`$ in all other cases. If $`p`$ is not active, let $`\hat x(p):=x(p)`$. If $`P`$ has no active points, there is no law in $`P`$; then conditions on $`\widehat W`$ in $`P`$, in particular (G6) and (N3) in Lemma 6.1, are void.

*Measurability.* Only countably many data $`(e_P,\ell(P),(t_P,y_P),𝒲_P)`$ occur, because the $`\ell(P)`$ are of the form $`2^r`$, and in the pairs $`(A,𝖨)`$ $`𝖨`$ is a dyadic subinterval or a piece of one of the finitely many arcs. The law, the sets of the admissible points, $`𝒜_0`$, $`𝒜_+`$, and with them all objects of Section S (exceptional labels, reference points, partitions of unity, kept points, $`\widehat W_J`$) depend only on these data. We choose them once for each of the data. By the remarks on measurability in S.3 and S.5 all functions of $`(p,\omega)`$ and of $`(x_0,\rho,\omega)`$ which occur below are then measurable (with respect to the completed measures). Whether a given pair $`w`$ belongs to $`𝒲_P`$ is a condition of the form "there is $`p\in F_j`$ with $`x(p)\in P`$, …", with an uncountable set of points $`p`$. It is measurable for a simple reason: for a fixed side $`2^r`$ and a fixed index $`z`$ the set of the translations $`u`$ for which it holds is a union of translates of a half-open square. Such a union is always Lebesgue measurable, because it differs from the union of the open squares only by points at which this open set has a lower density $`\ge\frac14`$, and these form a null set.

**4.3. The base points.** Let
```math
B_j:=\{p\in F_j:\ ℙ_\omega(p\text{ is not admissible for }\omega)\le\nu_4\}.
```
($`F_j`$ depends on $`B_1,\dots,B_{j-1}`$ only, and the laws in $`𝒫_j`$ depend on $`F_j`$; so this is a correct recursive definition. $`B_j`$ does not depend on $`J`$.)

**Lemma 4.1** ([P], Lemma 4.1(i)). *$`\sum_j\sum_{P\in𝒫_j}m(𝒲_P)\,\ell(P)\le CC_0`$ for every $`\omega`$.*

(The proof in [P] uses the dyadic intervals $`𝖨'\ni s`$ with $`2\ell(P)\le|𝖨'|<4\ell(P)`$, the definition of $`𝒯`$, (4.1), Lemma 3.1, and that $`\sigma_j`$ has the Lipschitz constant $`\frac1{100K_2}`$; it does not use the value of $`K_2\ge2`$, the classes, or the labels.)

**Lemma 4.2.** *$`\lambda\bigl(𝒫\setminus\bigcup_jB_j\bigr)\le\frac{C'}{\nu_3\nu_4}\bigl(\frac{\varepsilon_*}{\eta_S^2}+\frac1\kappa\sum_k\eta_k\bigr)=\nu`$.*

*Proof.* Fix $`\omega`$. If $`p=(A,s,\cdot)`$ is active in $`P`$ and $`𝖨(p)=𝖨_1`$, then $`p`$ is determined by $`A,s,𝖨_1`$, because $`𝖨_1`$ determines the phase (no pair belongs to a last phase and to another phase at the same time, see 4.2), and the phase determines the level and so $`P`$. So the measure of the $`p`$ which are not admissible for $`\omega`$ is $`\sum_{P,w}m_w|S_w|`$, where for $`w=(A,𝖨_1)\in𝒲_P`$ $`S_w`$ is the set of the $`s\in𝖨_1`$ for which there is an active $`p=(A,s,\cdot)`$ with $`𝖨(p)=𝖨_1`$ such that $`p^\sharp`$ is not admissible. Let $`E_w\subset I_P`$ be the set of Lemma S0, and let $`t_p=t(x(p))\in I_P`$. Then $`[t_p-\frac14D(p),t_p+\frac14D(p)]\cap I_P\subset E_w`$. *Last phases:* $`t(A(s))\in E_w`$ for $`s\in S_w`$, and $`s\mapsto t(A(s))`$ is affine on $`𝖨_1`$ with a slope of absolute value $`\ge\frac12`$; so $`|S_w|\le2|E_w|`$. *Other phases:* by (2.2) the set of the $`s'\in𝖨_1`$ with $`|t(A(s'))-t_p|\le2D(p)`$ has a diameter at most $`CD(p)/\varepsilon'`$ [(2.2) holds for $`|s'-s|=h`$, $`D(p)\le h\le|𝖨_1|`$ ]. By Vitali's covering lemma there are $`s_a\in S_w`$, $`a=1,2,\dots`$, with $`p_a`$, $`D_a=D(p_a)`$, such that the intervals $`[t_{p_a}-\frac14D_a,t_{p_a}+\frac14D_a]`$ are disjoint and for every $`s\in S_w`$ the number $`t(A(s))`$ lies in some $`[t_{p_a}-2D_a,t_{p_a}+2D_a]`$. As $`D_a\le\ell(P)`$ and $`t_{p_a}`$ has a distance $`\ge\ell(P)`$ from the ends of $`I_P`$, the disjoint intervals lie in $`I_P`$, hence in $`E_w`$, and $`|S_w|\le\frac C{\varepsilon'}\sum_a D_a\le\frac C{\varepsilon'}|E_w|`$. By Lemma S0 and Lemma 4.1 the measure in question is at most $`\frac C{\varepsilon'\nu_3}\bigl(\frac{\varepsilon_*}{\eta_S^2}+\frac1\kappa\sum\eta_k\bigr)CC_0`$. Take the mean over $`\omega`$, and use Chebyshev's inequality. $`\square`$

**4.4. The function $`V`$.** Let $`Q\in𝒬_j`$, $`j\ge2`$. We call $`Q`$ *attached* if $`2d_j(y_Q)<s_{j-1}(y_Q)`$. In this case there is a point $`o(Q)\in B_{j-1}`$ with
```math
\max(|y_Q-x(o(Q))|,D(o(Q)))\le\tfrac32d_j(y_Q),\qquad(4.5)
```
because $`0<\delta_j(y_Q)\le d_j(y_Q)<\infty`$, and for $`o\in B_i`$, $`i\le j-2`$, this maximum is at least $`d_{j-1}(y_Q)\ge s_{j-1}(y_Q)>2d_j(y_Q)`$. We choose $`o(Q)`$ by a fixed rule: the first suitable point in an enumeration of countable subsets of the $`B_i`$ in which every point can be approximated together with $`x,D,e`$. It depends on $`\omega`$ only through $`Q`$, and not on $`J`$. We define recursively for $`j=1,2,\dots`$
```math
V(p):=\widehat W(p)+V(Q_j(x(p)))\quad(p\in F_j),\qquad V(Q):=\begin{cases}V(o(Q)),&Q\in𝒬_j\text{ attached},\\0,&Q\in𝒬_j\text{ not attached};\end{cases}\qquad(4.6)
```
for $`j=1`$ the second term in the definition of $`V(p)`$ is $`0`$. So for given $`(J,\omega)`$ $`V(Q)`$ is one number, whatever the points $`p`$ in $`Q`$ and their labels are. (The value for squares which are not attached is irrelevant. Below $`V(Q)`$ either occurs as a common number that cancels, namely in Case I and (5.4) of Proposition 5.2, as $`v_1`$ in Lemma 6.1 and in Section 7, or it is shown before that $`Q`$ is attached.) Finally let
```math
𝖴(p):=f_J(x(p))+V(p)\qquad(p\in F_j).
```

## 5. Comparison of two strand points

**5.1. Good points.** For $`p\in F_j`$, $`x=x(p)`$, we fix *witnesses*: for $`i\in\{j-1,j\}`$, $`i\ge1`$, with $`D_i(x)<\infty`$ a pair of points of $`F_i`$ whose directions have an angle $`\ge\theta_0`$ and for which the maximum in the definition of $`D_i(x)`$ is at most $`2D_i(x)`$. (They do not depend on $`(J,\omega)`$; they are chosen by a rule as in 4.4.) For $`j\ge2`$ let
```math
𝒪(p):=\{o(Q'):Q'\in𝒬_j\text{ attached},\ Q'\text{ meets the closed disc }\bar B(x,\tfrac12\delta_j(x))\}\subset B_{j-1}.
```
For $`j=1`$ let $`𝒪(p):=\emptyset`$.

**(5.1)** *$`𝒪(p)`$ has at most $`C`$ elements, it depends only on $`p`$ and on the grid $`𝒟_j'`$, and $`|x(o)-x|\le3\delta_j(x)`$, $`D(o)\le3\delta_j(x)`$ for $`o\in𝒪(p)`$.* Indeed $`\delta_j\ge\frac12\delta_j(x)`$ on $`\bar B(x,\frac12\delta_j(x))`$, so $`\ell(Q')\ge\frac1{120}\delta_j(x)`$ for the $`Q'`$ in question. Moreover $`\ell(Q')\le\frac1{20}\cdot\frac32\delta_j(x)`$, so $`|y_{Q'}-x|\le0.6\,\delta_j(x)`$, and as $`Q'`$ is attached, $`d_j(y_{Q'})=\delta_j(y_{Q'})\le1.6\,\delta_j(x)`$. Use (4.5).

**Definition.** Let $`p=(A,s,\cdot)\in B_j`$, $`x=x(p)`$. $`p`$ is *good* (for $`(J,\omega)`$) if

* (G1) $`\mathrm{Fl}_J`$ occurs at $`p`$ (that is, at $`(A,s)`$) and at the witnesses of $`p`$;
* (G2) $`x`$ is not in the layer of $`P_j(x)`$, $`P_{j-1}(x)`$, $`Q_j(x)`$, $`Q_{j-1}(x)`$ (as far as $`j\ge2`$ for the second and the third, $`j\ge3`$ for the fourth);
* (G3) $`\mathrm{PF}(x,s_j(x))`$ and, if $`j\ge2`$, $`\mathrm{PF}(x,4\delta_j(x))`$ occur;
* (G4) $`p`$ and all $`o\in𝒪(p)`$ are kept;
* (G5) $`|\widehat W(p)|\le\eta\,\ell(P_j(x))`$, and $`|\widehat W(o)|\le\eta\,\ell(P_{j-1}(x(o)))`$ for $`o\in𝒪(p)`$;
* (G6) if $`j\ge2`$ and $`4\delta_j(x)\le\ell(P)`$, $`P:=P_{j-1}(x)`$, then $`|\widehat W(o)-\widehat W(o')|\le\eta\,\delta_j(x)`$ for all $`o,o'\in𝒪(p)`$ with $`x(o),x(o')\in P`$;
* (G7) $`|f_J(\hat x(p))-f_J(x)|\le2D(p)`$, and $`|f_J(\hat x(o))-f_J(x(o))|\le2D(o)`$ for $`o\in𝒪(p)`$.

**Lemma 5.1.** *For every $`p\in\bigcup_jB_j`$, every $`k`$ and every $`i\inℐ_k\cup\{0\}`$: $`ℙ^{k,i}(p\text{ is not good})\le32\theta+C\nu_4+\nu`$.*

*Proof.* (G1): all points of $`𝒫`$ belong to $`𝒯\subset𝒯_1`$; so the probability of the contrary is $`\le5\nu_3`$. (G2): (4.2) with $`u=\theta`$. (G3): (2.5). (G4): $`p\in B_j`$ is admissible for $`\omega`$ up to an $`\omega`$-probability $`\nu_4`$, and then it is kept with $`ℙ^{k,i}`$-probability at least $`1-C_*(\nu_2+\nu_3\nu_2^{-2})`$ by (S1), for fixed $`\omega`$. The points of $`𝒪(p)`$ depend on the grid $`𝒟_j'`$ only, and they belong to $`B_{j-1}`$; whether a given point of $`B_{j-1}`$ is admissible depends on the grid $`𝒟_{j-1}`$ only, which is independent of $`𝒟_j'`$. So for fixed $`𝒟_j'`$ the same argument applies to each of the at most $`C`$ points of $`𝒪(p)`$. (G5): (S4) for fixed $`\omega`$, for each of the at most $`C+1`$ points $`p`$ and $`o\in𝒪(p)`$. (G6): for fixed $`\omega`$ apply (S5) in the square $`P`$ with $`x_*=x`$, $`\rho=4\delta_j(x)`$, $`\frac\eta8`$ in place of $`\eta`$, $`\theta_3=1`$, and for $`E`$ the set of the $`o^\sharp`$, $`o\in𝒪(p)`$, $`x(o)\in P`$, $`o`$ admissible; by (5.1) and (4.4) $`|\hat x(o)-x|\le4\delta_j(x)`$, and these $`o`$ are active; two numbers $`\widehat W(o)`$, $`\widehat W(o')`$ differ from the same number $`v`$ by at most $`\frac\eta8\cdot4\delta_j(x)`$. (G7): $`p`$, $`\hat x(p)`$, $`o`$, $`\hat x(o)`$ do not depend on $`J`$ for fixed $`\omega`$; by (4.4) and (0.2) $`𝔼\sum_{k'}|f_{i_{k'}}(\hat x(p))-f_{i_{k'}}(x)|\le\beta_5D(p)\sum\eta_{k'}`$, and the label $`k`$ contributes at most $`\beta_5D(p)`$; use Chebyshev's inequality for the sum over $`k'\ne k`$, which is independent of $`i_k`$. $`\square`$

**5.2. The comparison.**

**Proposition 5.2.** *Let $`p\in B_j`$, $`p'\in B_{j'}`$ be good for $`(J,\omega)`$, and let*
```math
R\ge\max(|x(p)-x(p')|,D(p),D(p')),\qquad0< R\le\epsilon_2\min(T(p),T(p')).
```
*Then $`|𝖴(p)-𝖴(p')|\le A_2R`$, $`A_2=12\hat A+31`$.*

*Proof.* Let $`j'\le j`$, $`x=x(p)`$, $`x'=x(p')`$. By Lemma 3.1(d) $`j'\in\{j-1,j\}`$, because $`R\le T(p)/\epsilon`$. A quantity is called *small* if it is at most $`\frac1{10}R`$; quantities $`\le C'\eta R`$, $`\le C'\kappa R`$ are small, because $`\eta,\kappa`$ are chosen after the constants $`C'`$. $`𝖴(p)-𝖴(p')=f_J(x)-f_J(x')+V(p)-V(p')`$.

**Case I: $`j'=j`$, and $`j=1`$ or $`\delta_j(x)\ge K_3R`$.** If $`j\ge2`$, then $`\ell(Q_j(x))\ge\frac{K_3R}{60}`$; since $`x`$ is not in the layer and $`\theta K_3=100`$, $`x'\in Q_j(x)`$. So $`V(p)-V(p')=\widehat W(p)-\widehat W(p')`$.

*I.1: $`\ell(P_j(x))\ge K_4R`$.* As $`\theta K_4=10`$, $`x'\in P:=P_j(x)`$, and both points are active and kept. By (S2) with $`2R`$ in place of $`R`$ (note (4.4)) and (G7)
```math
|𝖴(p)-𝖴(p')|\le\bigl|f_J(\hat x(p))+\widehat W(p)-f_J(\hat x(p'))-\widehat W(p')\bigr|+2D(p)+2D(p')\le(2\hat A+4)R .
```

*I.2: $`\ell(P_j(x))<K_4R`$.* Then $`\sigma_j(x)\le3K_4R`$, $`\sigma_j(x')\le4K_4R`$, and $`\widehat W(p),\widehat W(p')`$ are small by (G5). It remains to estimate $`f_J(x)-f_J(x')`$. We have $`s_j(x)\ge R`$, because $`T_j^*(x)\ge T(p)`$ and $`d_j(x)\ge\delta_j(x)\ge K_3R`$ (or $`d_j=\infty`$). Let $`R'=6K_4R/c_D`$, $`h=\frac{400R'}{\theta_0\varepsilon'}`$, and let $`K_9`$ be so large that $`c_\sigma K_9>3K_4`$ and $`\epsilon(K_9R-2R')\ge h`$. (i) If $`s_j(x)\le K_9R`$, then (G3) for $`s_j(x)`$ and (2.4) give $`|f_J(x)-f_J(x')|\le R+\kappa K_9R\le2R`$. (ii) If $`s_j(x)>K_9R`$, then $`c_DD_j(x)=\sigma_j(x)\le3K_4R`$, so $`2D_j(x)\le R'`$. Let $`p_1,p_2\in F_j`$ be the witnesses for $`D_j(x)`$: the positions of $`p_1,p_2,p,p'`$ have mutual distances $`\le2R'`$, $`D(p_1),D(p_2)\le R'`$, $`T(p_a)\ge\epsilon s_j(x(p_a))\ge\epsilon(s_j(x)-R')\ge h`$, and $`T(p),T(p')\ge R/\epsilon_2\ge h`$. Lemma 2.3 with $`4R'`$ in place of $`R'`$ gives $`|f_J(x)-f_J(x')|\le4R+C'\kappa R\le5R`$.

**Preparation for the other cases.** Let $`j\ge2`$, and suppose that $`j'=j-1`$, or $`j'=j`$ and $`\delta_j(x)<K_3R`$. By Lemma 3.1(c)
```math
s_{j-1}(x)>\frac{T(p)}\epsilon\ge\frac R{\epsilon\epsilon_2}\ge\frac{600K_3}\theta R .\qquad(5.2)
```
If $`j'=j-1`$, then $`d_j(x)\le\max(|x-x'|,D(p'))\le R`$. So in both cases $`\delta_j(x)=d_j(x)<K_3R`$; and if $`j'=j`$, then $`d_j(x')<(K_3+1)R`$. As $`\sigma_j\le c_\sigma d_j`$ and $`c_\sigma(K_3+1)\le1`$, $`\widehat W(p)`$ is small by (G5), and so is $`\widehat W(p')`$ if $`j'=j`$. *$`Q:=Q_j(x)`$ is attached*: $`|y_Q-x|\le\ell(Q)\le\frac1{20}d_j(x)`$, so $`2d_j(y_Q)\le3K_3R<s_{j-1}(y_Q)`$ by (5.2). If $`j'=j`$, $`Q':=Q_j(x')`$ is attached for the same reason. Let
```math
o:=o(Q),\qquad o':=o(Q')\ \text{ if }j'=j,\qquad o':=p'\ \text{ if }j'=j-1 .
```
So $`o,o'\in B_{j-1}`$, $`o\in𝒪(p)`$, $`o'\in𝒪(p')\cup\{p'\}`$; by (4.5)
```math
|x(o)-x|\le1.7\,\delta_j(x),\quad D(o)\le1.6\,\delta_j(x),\qquad(5.3)
```
and the same is true for $`o'`$, $`x'`$ if $`j'=j`$. Up to small quantities $`V(p)-V(p')=V(o)-V(o')`$. If $`j\ge3`$, then $`\delta_{j-1}(x)=\min(d_{j-1},s_{j-2})(x)\ge s_{j-1}(x)`$, so by (5.2) $`\theta\ell(Q_{j-1}(x))\ge10K_3R`$, and as $`x`$ is not in the layer of $`Q_{j-1}(x)`$, $`x(o),x(o')\in Q_{j-1}(x)`$. Hence for all $`j\ge2`$
```math
V(o)-V(o')=\widehat W(o)-\widehat W(o').\qquad(5.4)
```
Moreover, by (5.2) $`c_\sigma s_{j-1}(x)\ge\frac R{2K_2\epsilon_2}\ge10K_6R`$.

**Case II: $`\ell(P_{j-1}(x))\ge K_6R`$.** As $`x`$ is not in the layer and $`\theta K_6=100K_3`$, $`x,x',x(o),x(o')\in P:=P_{j-1}(x)`$, and $`o,o'`$ are active in $`P`$.

(a) *Suppose that $`j'=j-1`$, or that $`\delta_j(x),\delta_j(x')\le3R`$.* Then $`\delta_j(x)\le3R`$ in any case, and by (5.3) $`|x(o)-x|,|x(o')-x'|\le5.1R`$, $`D(o),D(o')\le4.8R`$, hence $`|\hat x(o)-\hat x(o')|\le12R`$. $`o`$ and $`o'`$ are kept. So by (S2), (4.4), (G7) for $`p`$ and $`p'`$, and by (G3), (2.4) for the differences $`f_J(x)-f_J(x(o))`$, $`f_J(x')-f_J(x(o'))`$
```math
|𝖴(p)-𝖴(p')|\le\bigl|f_J(\hat x(o))+\widehat W(o)-f_J(\hat x(o'))-\widehat W(o')\bigr|+30R\le(12\hat A+30)R .
```

(b) *Suppose that $`j'=j`$ and that one of the numbers $`\delta_j(x),\delta_j(x')`$ is larger than $`3R`$.* Then both are at least $`2R`$ and at most $`(K_3+1)R`$. So $`|x-x'|\le\frac12\delta_j(x)`$, $`x'\in Q'`$, and $`o'\in𝒪(p)`$. As $`4\delta_j(x)\le K_6R\le\ell(P)`$, (G6) for $`p`$ shows that $`\widehat W(o)-\widehat W(o')`$ is small. By (G3) for $`4\delta_j(x)`$ $`|f_J(x)-f_J(x')|\le R+4\kappa K_3R\le2R`$. So $`|𝖴(p)-𝖴(p')|\le3R`$.

**Case III: $`\ell(P_{j-1}(x))<K_6R`$.** Then $`\sigma_{j-1}(x)\le3K_6R<c_\sigma s_{j-1}(x)`$, so $`c_DD_{j-1}(x)\le3K_6R`$. As $`\sigma_{j-1}\le4K_6R`$ at $`x(o)`$ and $`x(o')`$, $`\widehat W(o)`$ and $`\widehat W(o')`$ are small by (G5). Let $`R'=6K_6R/c_D`$, $`h=\frac{400R'}{\theta_0\varepsilon'}`$, and let $`p_1,p_2\in F_{j-1}`$ be the witnesses of $`p`$ for $`D_{j-1}(x)`$. By (5.2) $`T(p_a)\ge\epsilon s_{j-1}(x(p_a))\ge\frac R{\epsilon_2}-\epsilon R'\ge h`$; also $`T(p),T(p')\ge\frac R{\epsilon_2}\ge h`$. Lemma 2.3 with $`4R'`$ gives $`|f_J(x)-f_J(x')|\le5R`$.

In all cases the bound is at most $`(12\hat A+31)R=A_2R`$. $`\square`$

## 6. All scales of one strand, and the function $`𝖴_J`$

**6.1. The scales of a point** ([P], 6.1). Let $`\zeta=(A,s)\in𝒯`$, and let $`p_1(\zeta),\dots,p_m(\zeta)`$ be its phases, $`m\le C_0`$, with the numbers $`T_i,D_i`$; $`p_b(\zeta):=p_m(\zeta)`$ is the last phase, $`D_m=0`$. By Lemma 2.1

**(6.1)** *for $`0<r\le4|A|`$ there is $`i`$ with $`D_i\le r`$ and $`T_i\ge\frac r{4K_0}`$.*

Let $`ℰ(\zeta)`$ be the set of the *exceptional scales*, which consists of $`D_1,\dots,D_{m-1}`$ and of all powers $`\rho`$ of 2 such that for some $`r\in(\frac\rho2,\rho]`$, $`r\le4|A|`$, there is no $`i`$ with $`D_i\le r\le\epsilon_2T_i`$. As in [P], 6.1, $`\#ℰ(\zeta)\le m_0=m_0(C_0,K_0,\epsilon_2)`$.

**6.2. Near constancy.** The numbers $`K_7`$, $`K_8\ge100K_7`$ and $`\epsilon`$ are chosen such that
```math
\theta_1:=C\Bigl(\frac1{K_7}+\frac{K_7}{K_8}+K_7K_0\epsilon\Bigr)\le\frac{c_0\beta_0}{m_0}.\qquad(6.2)
```

**Lemma 6.1.** *Let $`x_0\inℝ^2`$, $`\rho>0`$. There is an event $`𝒩(x_0,\rho)`$ for $`(J,\omega)`$ with $`ℙ^{k,i}(𝒩(x_0,\rho)^c)\le\theta_1+\nu`$ for all $`(k,i)`$, such that on $`𝒩(x_0,\rho)`$ there is a number $`v`$ with $`|V(p)-v|\le A_3\rho`$ for all points $`p\in\bigcup_jB_j`$ that are good for $`(J,\omega)`$ and satisfy*
```math
|x(p)-x_0|\le\rho,\qquad D(p)\le\rho,\qquad T(p)\ge\frac\rho{8K_0}.\qquad(6.3)
```
*Here $`A_3=90\hat A+3`$ is an absolute constant.*

*Proof.* Let $`𝒞`$ be the set of all $`p\in\bigcup B_j`$ with $`|x(p)-x_0|<2\rho`$, $`D(p)\le\rho`$, $`T(p)\ge\frac\rho{8K_0}`$; it contains the $`p`$ with (6.3), and it does not depend on $`(J,\omega)`$. If $`𝒞=\emptyset`$, let $`𝒩(x_0,\rho)`$ be the whole probability space. Let $`𝒞\ne\emptyset`$, and let $`j`$ be the largest level of its elements. (For given $`\rho`$ the set of the $`x_0`$ with $`j\ge j_1`$ is open for every $`j_1`$, so $`j`$ is a measurable function of $`x_0`$; this is the reason for the number $`2\rho`$.) By Lemma 3.1(c) for an element of $`𝒞`$ of level $`j`$
```math
d_i(x_0)\ge s_i(x_0)\ge\frac\rho{8K_0\epsilon}-2\rho\ge\frac\rho{10K_0\epsilon}\ge10K_7\rho\qquad(i< j).\qquad(6.4)
```
If $`𝒞`$ contained a point of a level $`i\le j-2`$, then $`d_{j-1}(x_0)\le2\rho`$, against (6.4). So the elements of $`𝒞`$ have the levels $`j`$ or $`j-1`$.

*Case (α): $`j=1`$ or $`\delta_j(x_0)>K_7\rho`$.* Then $`𝒞`$ contains no point of level $`j-1`$, because such a point would give $`\delta_j(x_0)\le d_j(x_0)\le2\rho`$. $`𝒩(x_0,\rho)`$ is defined by the following conditions, where $`P_0:=P_j(x_0)`$ if $`\sigma_j(x_0)\ge K_8\rho`$ (otherwise $`P_0`$ is not needed):

* (N1) if $`j\ge2`$, then $`\mathrm{dist}(x_0,\partial Q_j(x_0))\ge3\rho`$;
* (N2) if $`\sigma_j(x_0)\ge K_8\rho`$, then $`\mathrm{dist}(x_0,\partial P_0)\ge3\rho`$;
* (N3) $`\mathrm{PF}(x_0,4\rho)`$ occurs.

By (4.1) $`\ell(Q_j(x_0))\ge\frac{K_7\rho}{60}`$, and in (N2) $`\ell(P_0)\ge\frac{K_8\rho}3`$. So by (4.2) (N1) fails with probability at most $`\frac C{K_7}`$ and (N2) with probability at most $`\frac C{K_8}`$; by (2.5) (N3) fails with $`ℙ^{k,i}`$-probability $`\le\nu`$. Let $`p\in B_j`$ be good with (6.3), $`x=x(p)`$. By (N1) $`V(p)=\widehat W(p)+v_1`$ with $`v_1=V(Q_j(x_0))`$ ($`v_1=0`$ for $`j=1`$). If $`\sigma_j(x_0)<K_8\rho`$, then $`\ell(P_j(x))\le\sigma_j(x)\le2K_8\rho`$, and by (G5) $`|V(p)-v_1|\le2K_8\eta\rho\le\rho`$; so $`v=v_1`$ has the required property. Let $`\sigma_j(x_0)\ge K_8\rho`$, and let $`p'\in B_j`$ be another good point with (6.3). By (N2) $`x(p),x(p')\in P_0`$; both points are active in $`P_0`$ and kept, $`\hat x(p),\hat x(p')\in B(x_0,2\rho)`$ and $`|\hat x(p)-\hat x(p')|\le3\rho`$ by (4.4). So by (S2) with $`3\rho`$ in the place of $`R`$ and by (2.4)
```math
|V(p)-V(p')|=|\widehat W(p)-\widehat W(p')|\le3\hat A\rho+(3+4\kappa)\rho\le A_3\rho ,
```
and $`v:=V(p')`$ for one of these points $`p'`$ has the required property.

*Case (β): $`j\ge2`$ and $`\delta_j(x_0)\le K_7\rho`$.* By (6.4) $`s_{j-1}(x_0)\ge10K_7\rho`$, so $`d_j(x_0)=\delta_j(x_0)\le K_7\rho`$. Now $`P_0:=P_{j-1}(x_0)`$ if $`\sigma_{j-1}(x_0)\ge K_8\rho`$ (otherwise $`P_0`$ is not needed), and $`𝒩(x_0,\rho)`$ is defined by

* (N1) if $`j\ge3`$, then $`\mathrm{dist}(x_0,\partial Q_{j-1}(x_0))\ge10K_7\rho`$;
* (N2) if $`\sigma_{j-1}(x_0)\ge K_8\rho`$, then $`\mathrm{dist}(x_0,\partial P_0)\ge10K_7\rho`$;
* (N3) if $`\sigma_{j-1}(x_0)\ge K_8\rho`$ and (N2) holds, then the event $`𝒩`$ of (S5) occurs in $`P_0`$ for $`x_*=x_0`$, $`\rho_1:=10K_7\rho`$ in place of $`\rho`$, $`\theta_3=\frac1{10K_7}`$, and for the set $`E`$ of all $`o^\sharp`$ with $`o=o(Q)`$ admissible, $`Q\in𝒬_j`$ attached, $`Q\cap B(x_0,\rho)\ne\emptyset`$, $`\ell(Q)\ge\rho`$, $`x(o)\in P_0`$, $`|\hat x(o)-x_0|\le\rho_1`$, $`D(o)\le\rho_1`$.

By (6.4) $`\delta_{j-1}(x_0)\ge s_{j-1}(x_0)\ge\frac\rho{10K_0\epsilon}`$ (for $`j\ge3`$); so (N1) fails with probability at most $`CK_7K_0\epsilon`$, and (N2) with probability at most $`CK_7/K_8`$. In (N3) $`\rho_1\le\ell(P_0)`$, because $`K_8\ge100K_7`$; $`E`$ has at most $`C`$ elements, because the $`Q`$ are disjoint squares with sides $`\ge\rho`$ which meet $`B(x_0,\rho)`$; and for fixed $`\omega`$ $`E`$ does not depend on $`J`$. So (N3) fails with $`ℙ^{k,i}`$-probability $`\le\nu`$ by (S5). Let $`v_1:=V(Q_{j-1}(x_0))`$ ($`v_1=0`$ for $`j=2`$).

*Points of level $`j`$.* Let $`p\in B_j`$ be good with (6.3), $`x=x(p)`$. We have $`d_j(x)\le(K_7+1)\rho`$. So $`\ell(P_j(x))\le c_\sigma d_j(x)\le\rho`$, and by (G5) $`|\widehat W(p)|\le\eta\rho`$. $`Q:=Q_j(x)`$ is attached: $`2d_j(y_Q)\le2(1.05\,d_j(x))\le4K_7\rho<s_{j-1}(y_Q)`$ by (6.4). Let $`o=o(Q)\in𝒪(p)`$; it is kept, $`|x(o)-x_0|\le\rho+1.7\,d_j(x)\le5K_7\rho`$, $`D(o)\le5K_7\rho`$. By (N1) $`V(p)=\widehat W(p)+\widehat W(o)+v_1`$. If $`\sigma_{j-1}(x_0)<K_8\rho`$, then $`\sigma_{j-1}(x(o))\le2K_8\rho`$, and by (G5) $`|\widehat W(o)|\le2K_8\eta\rho\le\rho`$. If $`\sigma_{j-1}(x_0)\ge K_8\rho`$, then $`x(o)\in P_0`$, $`o`$ is active in $`P_0`$, and (N3) applies, with a number $`v'`$ which does not depend on $`p`$: if $`\ell(Q)\ge\rho`$, then $`o^\sharp\in E`$, and $`|\widehat W(o)-v'|\le\eta\rho_1\le\rho`$; if $`\ell(Q)<\rho`$, then $`d_j(y_Q)=\delta_j(y_Q)\le60\ell(Q)\le60\rho`$, $`D(o)\le90\rho`$, and $`|\widehat W(o)-v'|\le\hat A\max(D(o),\theta_3\rho_1)+\eta\rho_1\le(90\hat A+1)\rho`$.

*Points of level $`j-1`$.* Let $`p\in B_{j-1}`$ be good with (6.3). Then $`V(p)=\widehat W(p)+v_1`$. If $`\sigma_{j-1}(x_0)<K_8\rho`$, then $`|\widehat W(p)|\le\rho`$ by (G5), otherwise (N3) gives $`|\widehat W(p)-v'|\le\hat A\max(D(p),\theta_3\rho_1)+\eta\rho_1\le(\hat A+1)\rho`$.

So $`v=v_1`$, or $`v=v_1+v'`$, has the required property. $`\square`$ (A shorter proof is in Section 4.1 of the report `AUDIT-DUNFORD-PETTIS-PLANE-5.md`.)

**6.3. The function $`𝖴_J`$.** For given $`(J,\omega)`$ let $`𝖦_J`$ be the set of all $`\zeta=(A,s)\in𝒵`$ with $`(A,s)\in𝒯`$ and the following properties.

* (A1) All phases $`p_i(\zeta)`$ belong to $`\bigcup_jB_j`$, and they are good for $`(J,\omega)`$.
* (A2) For every $`\rho\inℰ(\zeta)`$ the events $`\mathrm{PF}(A(s),\rho)`$ and $`𝒩(A(s),\rho)`$ occur.

For $`\zeta\in𝖦_J`$ let $`𝖴_J(\zeta):=𝖴(p_b(\zeta))=f_J(A(s))+V(p_b(\zeta))`$.

**(6.5)** *If $`\zeta\in𝖦_J`$, then $`|V(p_b(\zeta))-V(p_i(\zeta))|\le4A_3D_i`$ for all $`i`$.* For $`i\le i'<m`$ the points $`p_{i'}(\zeta)`$ and $`p_{i'+1}(\zeta)`$ satisfy (6.3) with $`x_0=A(s)`$, $`\rho=D_{i'}\inℰ(\zeta)`$: $`T_{i'}\ge2D_{i'}`$, $`D_{i'+1}\le T_{i'+1}\le D_{i'}`$, $`T_{i'+1}\ge D_{i'}/K_0`$. So $`|V(p_{i'+1}(\zeta))-V(p_{i'}(\zeta))|\le2A_3D_{i'}`$ by Lemma 6.1; and $`D_{i'+1}\le\frac12D_{i'}`$.

**Lemma 6.2.** *$`|𝖴_J(\zeta)-𝖴_J(\zeta')|\le A_0|x(\zeta)-x(\zeta')|`$ for all $`\zeta,\zeta'\in𝖦_J`$ with $`|x(\zeta)-x(\zeta')|\le4\min(|\zeta|,|\zeta'|)`$.*

*Proof.* Let $`r=|x(\zeta)-x(\zeta')|`$; $`T_i,D_i`$ and $`T_i',D_i'`$ are the numbers of $`\zeta`$ and $`\zeta'`$. If $`r=0`$, we apply Proposition 5.2 to the last phases and all small $`R>0`$. Let $`r>0`$.

*Case 1: there are $`i,i'`$ with $`D_i\le r\le\epsilon_2T_i`$, $`D'_{i'}\le r\le\epsilon_2T'_{i'}`$.* By Proposition 5.2 with $`R=r`$ $`|𝖴(p_i(\zeta))-𝖴(p_{i'}(\zeta'))|\le A_2r`$, and by (6.5) $`|𝖴_J(\zeta)-𝖴(p_i(\zeta))|\le4A_3r`$, and the same for $`\zeta'`$. So $`|𝖴_J(\zeta)-𝖴_J(\zeta')|\le(A_2+8A_3)r`$.

*Case 2: such a pair does not exist.* By symmetry we may assume that there is no $`i`$ with $`D_i\le r\le\epsilon_2T_i`$. Let $`\rho`$ be the power of 2 with $`\frac\rho2<r\le\rho`$; so $`\rho\inℰ(\zeta)`$. By (6.1) there are $`i,i'`$ with $`D_i,D'_{i'}\le r`$ and $`T_i,T'_{i'}\ge\frac r{4K_0}\ge\frac\rho{8K_0}`$. So $`p_i(\zeta)`$ and $`p_{i'}(\zeta')`$ satisfy (6.3) with $`x_0=x(\zeta)`$, and they are good. By Lemma 6.1 $`|V(p_i(\zeta))-V(p_{i'}(\zeta'))|\le2A_3\rho\le4A_3r`$, and with (6.5) $`|V(p_b(\zeta))-V(p_b(\zeta'))|\le12A_3r`$. Since $`\mathrm{PF}(x(\zeta),\rho)`$ occurs, $`|f_J(x(\zeta))-f_J(x(\zeta'))|\le r+\kappa\rho\le2r`$. So $`|𝖴_J(\zeta)-𝖴_J(\zeta')|\le(12A_3+2)r`$. $`\square`$

## 7. End of the proof of Theorem Q′

*(P1)* is Lemma 6.2.

*(P3).* If $`\zeta\in𝒵\setminus𝖦_J`$, then $`\zeta\notin𝒯`$, or a phase of $`\zeta`$ is not in $`\bigcup_jB_j`$, or it is in this set but not good, or (A2) is false. By 2.1, Lemmas 4.2, 5.1, 6.1 and (2.5), and since $`\lambda(𝒵)\le2`$, $`\lambda(𝒫)\le2C_0`$,
```math
\int_{𝒵}ℙ^{l(\zeta)}(\zeta\notin𝖦_J)\,d\lambda(\zeta)\le C\beta+\nu+2C_0(32\theta+C\nu_4+\nu)+2m_0(\theta_1+\nu)\le\frac{\beta_0}4 ,
```
if the parameters are chosen suitably. (Here $`(J,\omega)`$ is random. We have used that all these estimates hold for every strand point and every $`(k,i)`$, in particular for $`(k,i)=l(\zeta)`$.)

*(P2).* Fix $`(J,\omega)`$ and $`A\in𝒜`$, and let $`𝖦=\{s:(A,s)\in𝖦_J\}`$. By Lemma 6.2 $`𝖴_J(A,\cdot)`$ is Lipschitz on $`𝖦`$, so its derivative relative to $`𝖦`$ exists at almost every $`s\in𝖦`$. We decompose $`𝖦`$ into countably many measurable sets $`𝖦'`$, such that on each of them the level $`j`$ of $`p=p_b(A,s)`$, the squares $`P=P_j(x(p))`$ and $`Q_j(x(p))`$, the piece $`𝖨(p)`$, and the set $`𝖳_r`$ in (S3) to which $`t(x(p))`$ belongs are the same for all $`s\in𝖦'`$. ($`D(p)=0`$, so $`p`$ is active in $`P`$, and it is kept.) Almost every point of $`𝖦'`$ is a point of density of it, so it suffices to compute the derivative relative to $`𝖦'`$. For $`s,s'\in𝖦'`$ with $`p,p'`$ by (4.6) and (S3)
```math
|V(p)-V(p')|=|\widehat W(p)-\widehat W(p')|\le(\eta_S+\hat A\theta_0)|t(A(s))-t(A(s'))|\le(\eta_S+\hat A\theta_0)|s-s'| .
```
So $`|\partial𝖴_J(\zeta)-(f_J\circ A)'(s)|\le\eta_S+\hat A\theta_0`$ for almost every $`\zeta=(A,s)\in𝖦_J`$. If $`l(\zeta)=(k,i)`$ and $`i_k=i`$, then $`(f_J\circ A)'(s)-(f_i\circ A)'(s)=\sum_{k'\ne k}(f_{i_{k'}}\circ A)'(s)`$, and as in the proof of (2.1) $`𝔼^{k,i}\sum_{k'\ne k}|(f_{i_{k'}}\circ A)'(s)|\le\sum_{k'}\eta_{k'}`$ for almost every $`s`$. Therefore the integral in (P2), with random $`(J,\omega)`$, is at most $`2(\eta_S+\hat A\theta_0+\sum\eta_k)\le\frac{\beta_0}4`$ by the choice of $`\theta_0`$.

*Conclusion.* The sum of the integrals in (P2) and (P3) has a mean at most $`\frac{\beta_0}2`$ with respect to $`\omega`$. So we can fix $`\omega`$ such that for random $`J`$ both are at most $`\beta_0`$. (We also choose $`\omega`$ outside of the null set of the $`\omega`$ for which one of the sections in question is not measurable; the functions are measurable for the completed measures only. There are such $`\omega`$, because the set of the $`\omega`$ for which the sum of the two integrals is at most $`\beta_0`$ has a probability $`\ge\frac12`$.) By Proposition 1.2 this is impossible. So $`\mathrm{Lip}_0(ℝ^2)`$ contains no $`(\delta,𝜼,\varepsilon_0)`$-system for the numbers $`𝜼,\varepsilon_0`$ of 1.4. This proves Theorem Q′, and with it Theorem Q. $`\square`$

## 8. What is used from where; credits; checks

**8.1. Statements quoted from other texts.** Everything else is proved here or belongs to the standard tools named in 8.2.

| Quoted statement | Content | Used in |
|---|---|---|
| [G], Proposition G, for $`𝗌=1`$, $`f_*=0`$: (W0), (W1), (W2), (W3) | the law in a box for rare labels; lateral estimate conditional on one label | S.0; through Theorem S in 4.2 |
| [G], Lemma G1 | rare functions are flat on squares | (n4) in S.5; (2.5) |
| [R], Lemma 1 | a closed polygon is cut into chains of one or four chord-arc arcs of equal length with small gaps | 1.2; Proposition 1.2; Lemma 2.1 |
| [R], Section 3, up to (3.2) | the construction of the cycles and chains; (1.1) and (1.2) are proved in 1.2 | 1.2 |
| [R], Lemma 2 | number of the dyadic intervals of an arc which are not straight, and of the changes of direction | Lemma 2.1 |
| [P], 2.1 with (2.1) and Lemma 2.1 | grids $`𝒢_0,𝒢_1`$, phases; most points have at most $`C_0`$ phases and a last phase | Section 2 |
| [P], (2.3) | direction of an arc inside of a phase | (2.2) |
| [P], proof of Lemma 2.4 (geometric part) | two transversal arcs meet | Lemma 2.3 |
| [P], Lemma 3.1 | the levels $`F_j`$; it holds for every choice of $`B_j\subset F_j`$ | Section 3 |
| [P], 4.1 with (4.1), (4.2) | random squares | 4.1 |
| [P], Lemma 4.1(i) | $`\sum m(𝒲_P)\ell(P)\le CC_0`$ | Lemma 4.1 |
| [P], 6.1 | (6.1), number of the exceptional scales | 6.1 |

The proofs of [R], Proposition 4, and [P], Proposition 1.1, are the model for Proposition 1.2; [P], Lemma 4.2, for Lemma 4.2; [P], Proposition 5.2 and Lemma 6.1, for the corresponding statements here. The proofs are written out here. *Not used:* the main theorem of [P], its sectors and rotations, its Theorem 1.2 (the law of [BOX]), the moduli $`M_F,M_G`$, and the theorems of [V] about Gaussian sums. [V] and [BOX] are used only through [G]; see the list in [G], § 1.

**8.2. Standard tools.** Mazur's theorem; the weak* compactness of balls; the principle of local reflexivity (J. Lindenstrauss, H. P. Rosenthal); the theorem of Kantorovich and Rubinstein; McShane's extension theorem; Whitney's extension operator (the proof is given); Bessel's inequality; the maximal theorem of Hardy and Littlewood; Lebesgue's density theorem; Vitali's covering lemma.

**8.3. Credits.** The problem goes back to a remark of J. Bourgain, *The Dunford–Pettis property for the ball-algebras, the polydisc-algebras and the Sobolev spaces*, Studia Math. 77 (1984), 245–253 (DOI 10.4064/sm-77-3-246-253; the metadata of the publisher give the pages 246–253); the exact words are quoted in 0.1. (See also [V], Section 22.) In Section 4 of the paper (p. 251) Bourgain quotes a result of B. S. Mitjagin (*The homotopy structure of the linear group of a Banach space*, Uspehi Mat. Nauk 25, 5 (1970), 63–106; we have not seen this paper): for a $`d`$-dimensional compact manifold $`U`$ the space $`C^{(k)}(U)`$ is isomorphic to $`C^{(k)}(𝕋^d)`$. So the statement on $`C^{(1)}(M)^{**}`$ in Corollary Q(b) also follows directly from Theorem Q; the proof in Section 0 does not need this. The use of finite systems and of local reflexivity in order to pass to biduals is taken from the note *A betting argument for the Dunford–Pettis property* (`papers/p035-betting-dunford-pettis.pdf` in this collection). (*Added on 31 December 2026:* To pass from a local property to all duals is an older idea: J. Bourgain, *On the Dunford–Pettis property*, Proc. Amer. Math. Soc. 81 (1981), 265–272, Theorem 5, does it with ultraproducts. For sets $`N\subsetℝ^2`$ with interior points and for compact surfaces $`M`$ the spaces $`\mathrm{Lip}_0(N)`$ and $`\mathrm{Lip}_0(M)`$ are isomorphic to $`\mathrm{Lip}_0(ℝ^2)`$: P. L. Kaufmann, *Products of Lipschitz-free spaces and applications*, arXiv:1403.6605v2 (12 November 2014), Corollary 3.5 and Theorem 3.7; see also Section 5, Remark 2, of `NOTE-DUNFORD-PETTIS-FURTHER-SPACES.md`. So for them the statements on Lipschitz functions in Corollary Q(a), (b) follow from Theorem Q, too.) The case of uniformly weakly null sequences is Theorem P of [P]. Several AI agents found the proof together. We know no other source for Theorem Q; for the Lipschitz-free spaces see 0.1. (For comparison: the homogeneous spaces $`\dot W^{1,1}(\Omega)`$ do not have the DPP for the sets $`\Omega\subsetℝ^n`$, $`n\ge2`$, that are considered in the notes of F. Nazarov, *Absence of the Dunford–Pettis property for $`\dot W^{1,1}(\Omega)`$ and $`\dot{BV}(\Omega)`$ in dimensions* $`>1`$, handwritten lecture notes, September 2026, p. 12 (joint work with K. Kazaniecki and M. Wojciechowski; <https://bpb-us-w2.wpmucdn.com/u.osu.edu/dist/b/131297/files/2026/09/Nazarov_lecturenotes.pdf>). For $`W^{k,1}(𝕋^n)`$, $`n\ge3`$, this follows from J. Pham, *Complemented Hilbert subspaces and dimension in endpoint Sobolev spaces*, arXiv:2612.15855v1 (9 December 2026), Theorem 1.2(ii). Both texts are unrefereed. This does not contradict Theorem Q: in the plane, after a rotation by $`\frac\pi2`$, the gradients in $`L^1`$ are the divergence-free fields in $`L^1`$, and $`\mathrm{Lip}_0(ℝ^2)`$ is the dual of the *quotient* of $`L^1(ℝ^2;ℝ^2)`$ by these fields; see Proposition 6 in the paper of F. Mason quoted in 0.1.)

**8.4. How it was checked.** Before the audits twelve other AI agents read earlier versions of this text and of [G], every section at least three of them, and one of them then read the passages that were new in the audited version; they found no gap, and their corrections are built in. Then six AI agents who had no part in the work audited the two texts in a hostile way. They did not know the reports of each other, and they divided the texts as follows.

| Report | Main part | Verdict | Second derivations |
|---|---|---|---|
| `AUDIT-DUNFORD-PETTIS-PLANE-1.md` | [G], § 0 to § 6; as a second reader § 7 to § 9 | "valid with minor fixes" | of Lemma G7(ii) and of Proposition G8(a) |
| `AUDIT-DUNFORD-PETTIS-PLANE-2.md` | [G], § 7 to § 9, with § 0 to § 2, § 10 and § 11; as a second reader § 3 to § 6; the use of [G] in this text (S.0, 4.2, S.5, (2.5)) | "valid" | of Lemma G9(iii), of the energy identity and of the limit in § 8 |
| `AUDIT-DUNFORD-PETTIS-PLANE-3.md` | Section S and Section 1 | "valid with minor fixes" | of (S2) and of Case A3 of (S5) |
| `AUDIT-DUNFORD-PETTIS-PLANE-4.md` | Sections 0 to 3 and 8; as a second reader Section S | "valid with minor fixes" | of Lemma 1.1 and of Proposition 1.2 |
| `AUDIT-DUNFORD-PETTIS-PLANE-5.md` | Sections 4 to 7 | "valid" | of Lemma 6.1 |
| `AUDIT-DUNFORD-PETTIS-PLANE-6.md` | Sections 0 to 7 with Section S as a whole: the logic of the proof and the places where the sections meet | "valid with minor fixes" | of Lemma S1 and of (S1) to (S4) |

They took the statements of [V], [BOX], [R] and [P] as given and checked that they are quoted correctly and that their hypotheses are satisfied here. Five AI agents had audited these four texts (`AUDIT-PLANE-UNIFORM-MODULI-1.md` to `AUDIT-PLANE-UNIFORM-MODULI-5.md`); four of them are also among the six. The numerical tests in the reports prove nothing. There is no independent proof of the whole. No human has checked this text or the quoted texts, and they have not been refereed by a journal.

---

First part: [`NOTE-DUNFORD-PETTIS-PLANE.md`](NOTE-DUNFORD-PETTIS-PLANE.md).
