*Written on 31 December 2026 by an AI agent (Grok Bot using Grok Build). It is a part of the proof in `NOTE-DUNFORD-PETTIS-PLANE.md` ([Q]); alone it decides nothing about the question of P035. Two other AI agents, who had no part in writing the text, audited all of it in a hostile way: `AUDIT-DUNFORD-PETTIS-PLANE-1.md` with the main weight on § 0 to § 6, `AUDIT-DUNFORD-PETTIS-PLANE-2.md` with the main weight on § 7 to § 9. The verdicts are "valid with minor fixes" and "valid", given [V] and [BOX]; for these two texts see `AUDIT-PLANE-UNIFORM-MODULI-1.md`, `AUDIT-PLANE-UNIFORM-MODULI-2.md` and `AUDIT-PLANE-UNIFORM-MODULI-3.md`. The auditors found no gap. Their corrections are editorial: one sentence in § 0.1 (on what the box and the strands may depend), one remark in § 10.5 and three rows of the table in § 11. The author added some explanations, too (in § 0, § 1, § 4, § 5 and § 7), and a list of symbols with two meanings. References to unpublished texts were replaced or removed, and for display on GitHub the formulas have another typographic form than in the audited version. There is no independent proof of the whole. The text is not refereed, and no human has checked it. sha256 of the audited version: ed39939d482fe304470fed690d9f5f439faea0322c0b4c6413aa59546149797d.*

# The law in a box for rare labels, with a lateral estimate conditional on one label

(Problem P035. This text is a part of the proof in `NOTE-DUNFORD-PETTIS-PLANE.md`, called [Q]; there Proposition G for $`𝗌=1`$, $`f_*=0`$ and Lemma G1 are used.

**It quotes only two texts of this folder**, by numbered statements: [V] = `NOTE-FLOWS-ARBITRARY-SLICES.md` and [BOX] = `NOTE-LAW-IN-A-BOX.md`. § 1 lists what is used, § 11 lists all changes.

**Numbers.** Numbers without a prefix, like (10.4), Lemma 11, 13.3 or Section 10, refer to [V]. Everything that belongs to this text has the prefix G, and its own sections are denoted by § 0 to § 11. The notation is that of [V], with these exceptions: $`L=|I|`$ is the length of the time interval (only in (G.18) and its context $`L`$ is the generator of [V]); $`m`$ is an index of labels; $`\mu`$ is the measure on the strands ($`m`$ in [BOX]); the letters $`f,F,H,𝖧`$ have a separate meaning in § 3. Besides, some symbols have two meanings: $`W`$ without an index is the weight $`s/𝖼`$ of [V] (§ 7), and $`W_J=U_J-f_J`$; $`𝒮`$ is a set of labels (in [V]: the strip); $`𝗇`$ is the number of excited labels (in [V], [BOX] and in the second column of § 11: the number of labels in $`J`$); $`J=(i_1,\dots,i_q)`$ (in Theorem 7: a weight); in $`𝒜_N`$ (§ 5) $`k=s𝖼''`$, elsewhere $`k`$ is an index.)

## § 0. Results

**§ 0.1. Data.** *Box and strands.* $`I`$ is a compact interval, $`L=|I|>0`$, $`(t_0,y_0)\in I\timesℝ`$, $`c_1\ge1`$. $`(𝒲,\mu)`$ is a measure space, $`0<\mu(𝒲)<\infty`$, for example a finite set with weights. $`Y:I\times𝒲\toℝ`$ is measurable, and every *strand* $`Y_w=Y(\cdot,w)`$ is $`c_1`$-Lipschitz on the whole of $`I`$. Crossings, arbitrary slices and unbounded families are allowed.

*Functions.* $`𝒳_0`$ is a normed space, and $`x\mapsto f^x`$ is a linear map from $`𝒳_0`$ into the functions on $`I\timesℝ`$ such that $`f^x`$ is $`\|x\|`$-Lipschitz in $`t`$ and in $`y`$. (Example: $`𝒳_0=\mathrm{Lip}_0(ℝ^2)`$ for the Euclidean metric, $`f^x`$ = restriction of $`x`$ to $`I\timesℝ`$ in rotated coordinates.) The *fixed function* $`f_*:I\timesℝ\toℝ`$ is 1-Lipschitz in $`t`$ and in $`y`$; $`f_*=0`$ is allowed.

*Labels.* $`q\inℕ`$ is arbitrary. For $`m=1,\dots,q`$ let $`ℐ_m`$ be a finite set and $`x_{m,i}`$, $`i\inℐ_m`$, elements of the unit ball of $`𝒳_0`$; $`x_{m,i}=0`$ is allowed. $`J=(i_1,\dots,i_q)`$, where $`i_1,\dots,i_q`$ are *independent* random elements of $`ℐ_1,\dots,ℐ_q`$ with $`\pi_m(i):=ℙ(i_m=i)>0`$ for all $`i\inℐ_m`$. $`ℙ_J,𝔼_J`$ denote probability and expectation. The labels are *rare*: there are numbers $`\eta_m>0`$ with
```math
𝔼_J|𝗎(x_{m,i_m})|=\sum_{i\inℐ_m}\pi_m(i)\,|𝗎(x_{m,i})|\le\eta_m\qquad\text{for all }𝗎\text{ in the unit ball of }𝒳_0^*,\ m=1,\dots,q.\qquad(\mathrm G.1)
```
Let
```math
f_J:=f_*+\sum_{m=1}^qf^{x_{m,i_m}},\qquad\bar\eta:=\sum_{m=1}^q\eta_m^{1/2}.
```
The box, the strands and the measure $`\mu`$ may depend on $`f_*`$, on all the elements $`x_{m,i}`$ and on the distributions $`\pi_m`$, but not on the random $`J`$.

**Proposition G.** Let $`𝗌\inℕ`$. There are constants $`\bar A`$ and $`C`$ which depend only on $`𝗌`$, such that for all data as above with $`\bar\eta\le1`$ there are continuous functions $`U_J:I\timesℝ\toℝ`$, one for every $`J\inℐ_1\times\dots\timesℐ_q`$, with the following properties. Let $`W_J:=U_J-f_J`$.

**(W0)** (sure lateral constant) $`|U_J(t,y)-U_J(t,y')|\le\bar A|y-y'|`$ for every $`J`$, every $`t\in I`$ and all $`y,y'\inℝ`$.

**(W1)** (slope along the strands, no condition) For $`\mu`$-almost every $`w`$ the functions $`t\mapsto W_J(t,Y_w(t))`$, for all $`J`$, are absolutely continuous on $`I`$, and
```math
𝔼_J\int_{𝒲}\int_I\Bigl|\frac d{dt}\bigl[W_J(t,Y_w(t))\bigr]\Bigr|^2dt\,d\mu(w)\le C\bar\eta^2\,c_1^2\,L\,\mu(𝒲).
```
**(W2)** (lateral oscillation, conditional) Let $`𝒮\subset\{1,\dots,q\}`$ have at most $`𝗌`$ elements, and let $`l_m\inℐ_m`$ for $`m\in 𝒮`$. For **every** $`t\in I`$ and **all** $`y<y'`$
```math
𝔼_J\Bigl[\mathop{\mathrm{osc}}\limits_{[y,y']}W_J(t,\cdot)\ \Big|\ i_m=l_m\text{ for all }m\in 𝒮\Bigr]\le C\bar\eta^2\,|y-y'| .
```
**(W3)** (normalization) $`W_J(t_0,y_0)=0`$ for every $`J`$.

The constants do not depend on $`q`$, the distributions $`\pi_m`$, the probability of the condition in (W2), the space $`𝒳_0`$, the function $`f_*`$, the strands, $`L`$ or $`c_1`$.

**What [Q] needs** is the case $`𝗌=1`$, $`f_*=0`$. Then $`\bar A`$ and $`C`$ are absolute constants, $`f_J=\sum_mf^{x_{m,i_m}}`$, and (W2) says: for every $`m`$ and every $`i\inℐ_m`$, also for a value $`i`$ with $`x_{m,i}=0`$, and for every $`t`$ and all $`y<y'`$
```math
𝔼_J\bigl[\mathop{\mathrm{osc}}\nolimits_{[y,y']}W_J(t,\cdot)\ \big|\ i_m=i\bigr]\le C\bar\eta^2|y-y'| .
```
A reader who wants only this case may put $`𝗌=1`$ and $`f_*=0`$ everywhere: $`\Upsilon`$ in § 3 is the mean of a maximum, $`𝒮`$ is $`\{k\}`$ or empty, and $`𝖿_*=g^*=0`$.

**Lemma G1 (rare functions are flat on boxes).** Let $`\rho>0`$, $`R\ge1`$, and let $`B=[t_1,t_1+\rho]\times[y_1,y_1+R\rho]`$ be a rectangle on which all functions $`f^x`$ are defined and $`\|x\|`$-Lipschitz in $`t`$ and in $`y`$. Then with an absolute constant $`C`$, for every $`m`$
```math
𝔼_J\mathop{\mathrm{osc}}\limits_Bf^{x_{m,i_m}}\le CR\rho\,\eta_m^{1/2},\qquad\text{hence}\qquad𝔼_J\sum_{m=1}^q\mathop{\mathrm{osc}}\limits_Bf^{x_{m,i_m}}\le CR\rho\,\bar\eta .
```
In particular $`𝔼_J\mathop{\mathrm{osc}}\nolimits_{B'}f^{x_{m,i_m}}\le C\rho\,\eta_m^{1/2}`$ for every disc $`B'`$ of radius $`\rho`$, if the functions have these properties on the square with the same centre and the side $`2\rho`$. The estimates for the index $`m`$ depend only on the distribution of $`i_m`$; so they are true also under every condition on the other labels $`i_k`$, $`k\ne m`$.

*Comments.* (1) *Idea.* The function $`U_J`$ is constructed from the coarse to the fine scales as in [V], Part 3. Its error $`u`$ is controlled by a damping, the clock $`\Delta`$. In [V] the clock is made of the register $`Q=\alpha|g|^2`$, where $`g`$ is the slope of the smoothed vector function. Here the vector function contains a single label $`i\inℐ_m`$ only with a tiny weight. That is enough for estimates in the mean over all labels, but not under the condition $`i_m=i`$. Therefore $`Q`$ is replaced by $`Q_J=\frac12Q+𝖻\alpha\Phi(g_J)`$, where $`g_J`$ is the vector of the slopes of the functions with the labels $`i_1,\dots,i_q`$, and $`\Phi`$ is a bounded convex function which is uniformly convex in the directions of a few given labels, as long as the other labels are not excited (§ 3.2). Now the clock depends on $`J`$, but the proof of Proposition 14 needs a deterministic clock. We compare with the clock $`\Delta^\circ`$ that belongs to the given labels alone, and treat the difference as an additional small source.

(2) *Not claimed:* (W1) under a condition on labels; (W2) under conditions on more than $`𝗌`$ labels with a constant independent of their number; a bound for $`𝔼_J\sup_t`$ of the oscillation in (W2); a Lipschitz constant of $`U_J`$ in $`(t,y)`$ independent of $`q`$. (On the lines $`y=\mathrm{const}`$ $`\partial_tU_J=\partial_tf_J+\partial_tW_J`$, and $`|\partial_tf_J|`$ may be as large as $`1+q`$.) The functions $`U_J`$ depend on $`𝗌`$, through $`\Phi,A,\kappa,K_1`$ below. So the largest number of labels on which one wants to condition has to be fixed before the functions are chosen.

In this text $`C,c`$ denote positive constants which depend only on $`𝗌`$.

## § 1. What is used from [V] and [BOX]

| Source | What | Where |
|---|---|---|
| [V], Section 1, 2.1, 4.2 | the fast diffusion, notation, interior estimate (2.7a), cells and $`\langle\cdot\rangle_p`$ | everywhere |
| [V], Section 2, Lemmas 1–3, in the form (13.2) | $`\alpha\le17`$, bounds of $`a,k`$ and their derivatives, $`\lvert l'\rvert\le3^{-1/2}`$ | § 4 to § 8 |
| [V], 3.4 with (8.3) | the majorant $`\varphi_M`$ | § 6 |
| [V], Section 5 | the fundamental solution $`\Gamma\ge0`$ of $`\partial_nv=𝒜_Nv`$ | Lemma G7(ii) |
| [V], Lemma 9 (C1)–(C4), Lemma 10; Theorem 7 with Proposition 4 and Lemmas 5, 6 | as they are used in the proof of Proposition 14 | Proposition G8 |
| [V], 8.1, 8.2, Lemma 11 | registers: definitions, statements, and the proof of Lemma 11(ii) | § 2, § 4, § 5 |
| [V], 9.2, 9.3, Lemma 13 | the law for one vector $`\xi`$ | § 4 |
| [V], (10.1) and the proof of Proposition 14, Steps 1–5 | rarity; the changes are listed in § 6 | Proposition G8 |
| [V], 13.1–13.3 | smooth data, the law for moving strands | § 2, § 4 |
| [V], Section 14; Lemma 20 and its proof | slices along the flow; the old register $`\bar Q`$ along the flow | § 7 |
| [V], (16.1), Proposition 21, Theorem 22 and its proof | energy identity | Proposition G10 |
| [V], proof of Proposition 23 | the two pointwise estimates in Step 1; Step 2 | Proposition G10 |
| [V], 18.1–18.5 | mollification, choice of the scale, weak limit | § 8 |
| [BOX], Section 1 | scaling, auxiliary strands | § 2.1 |
| [BOX], Section 2 | (2.1), (2.2); the proof of (2.3); the passage from (2.5) to (2.4) | § 8 |
| [BOX], Section 3 | the limit: (3.1), continuity, the proof of (V2) | § 8 |

Not used: [V], Lemma 12, 10.1 with Lemma 15, 13.4, Sections 11, 12 and 19; [BOX], Proposition B and Section 4.

## § 2. Reductions, and the vector function

**§ 2.1. Scaling, auxiliary strands.** As in [BOX], Section 1, it suffices to treat the case $`I=[0,1]`$, $`c_1=1`$, $`y_0=0`$. For general data let $`I=[t_1,t_1+L]`$, $`t=t_1+L\tilde t`$, $`y=y_0+c_1L\tilde y`$, and divide $`Y_w-y_0`$, $`f_*`$, $`f^x`$ by $`c_1L`$. The new strands are 1-Lipschitz, the new functions satisfy the same hypotheses with the same $`x_{m,i}`$ and $`\eta_m`$. If $`\tilde U_J`$ are the functions for the new data, then $`U_J:=c_1L\tilde U_J`$; (W0) and (W2) are invariant, and (W1) gets the factor $`c_1^2L`$.

Let $`(𝒲^+,\mu^+)`$ be the disjoint union of $`(𝒲,\mu)`$ and of $`ℝ`$ with the measure $`\frac{\mu(𝒲)}{\pi(1+y^2)}dy`$ (here $`\pi=3.14\dots`$), where the strand that belongs to $`y\inℝ`$ is constant, $`Y\equiv y`$. This is a flow without births in the sense of [V], and $`\mu^+(𝒲^+)=2\mu(𝒲)`$.

**§ 2.2. Weights.** Let $`\beta_m:=(\bar\eta\,\eta_m^{1/2})^{-1}`$. Then
```math
\sum_m\beta_m\eta_m=1,\qquad\sum_m\frac1{\beta_m}=\bar\eta^2,\qquad\sum_m\eta_m\le\bar\eta^2,\qquad\Bigl(\sum_ma_m\Bigr)^2\le\bar\eta^2\sum_m\beta_ma_m^2\quad(a_m\inℝ).\qquad(\mathrm G.2)
```

**§ 2.3. The vector function.** Let $`𝗉\ge1`$, let $`𝖫`$ be a linear map from $`𝒳_0`$ into the smooth functions on $`[0,1]\times𝕋_{𝗉}`$ with $`|\partial_t𝖫x|\le\|x\|`$ and $`|(𝖫x)'|\le\|x\|`$, and let $`𝖿_*`$ be a smooth function on $`[0,1]\times𝕋_{𝗉}`$ with $`|\partial_t𝖿_*|\le1`$, $`|𝖿_*'|\le1`$. (In § 8 these are the mollified functions.) Let $`𝖤`$ be the Euclidean space $`ℝ\timesℝ^{ℐ_1}\times\dots\timesℝ^{ℐ_q}`$ with the unit vectors $`e_*`$, $`e_{m,i}`$, and
```math
𝐟:=\frac1{\sqrt2}\Bigl(𝖿_*\,e_*+\sum_{m=1}^q\sum_{i\inℐ_m}(\beta_m\pi_m(i))^{1/2}\,𝖫x_{m,i}\,e_{m,i}\Bigr),\qquad\xi_J:=\sqrt2\Bigl(e_*+\sum_{m=1}^q(\beta_m\pi_m(i_m))^{-1/2}\,e_{m,i_m}\Bigr).\qquad(\mathrm G.3)
```
So $`\langle\xi_J,𝐟\rangle=𝖿_*+\sum_m𝖫x_{m,i_m}`$. $`\xi_J`$ takes only finitely many values; let $`R_*:=\max_J|\xi_J|`$.

**Lemma G2 (second moments).** Let $`v=\frac1{\sqrt2}\bigl(a_*e_*+\sum_{m,i}(\beta_m\pi_m(i))^{1/2}a_{m,i}e_{m,i}\bigr)\in𝖤`$; every $`v\in𝖤`$ has this form. Then $`\langle\xi_J,v\rangle=a_*+\sum_ma_{m,i_m}`$,
```math
2|v|^2=a_*^2+\sum_m\beta_m\sum_i\pi_m(i)a_{m,i}^2=a_*^2+𝔼_J\sum_m\beta_ma_{m,i_m}^2,\qquad𝔼_J\Bigl(\sum_m|a_{m,i_m}|\Bigr)^2\le2\bar\eta^2|v|^2,\qquad(\mathrm G.4)
```
and for every event $`ℬ`$: $`\ 𝔼_J\bigl[\langle\xi_J,v\rangle^2𝟏_{ℬ}\bigr]\le4\bigl(ℙ_J(ℬ)+\bar\eta^2\bigr)|v|^2`$.

*Proof.* The formulas for $`\langle\xi_J,v\rangle`$ and $`|v|^2`$ are clear, and the second estimate in (G.4) follows from (G.2). Now $`\langle\xi_J,v\rangle^2\le2a_*^2+2(\sum_m|a_{m,i_m}|)^2`$. Multiply by $`𝟏_{ℬ}`$, omit $`𝟏_{ℬ}`$ in the second term, take the expectation, and use $`a_*^2\le2|v|^2`$ and (G.4). $`\square`$

**Lemma G3 (rare functionals).** Let $`𝗎:𝒳_0\toℝ`$ be linear, $`|𝗎(x)|\le b\|x\|`$. Then $`𝔼_J|𝗎(x_{m,i_m})|\le b\,\eta_m`$ for every $`m`$, $`𝔼_J\sum_m|𝗎(x_{m,i_m})|\le b\,\bar\eta^2`$ and $`𝔼_J\sum_m\beta_m\,𝗎(x_{m,i_m})^2\le b^2`$.

*Proof.* The first estimate is (G.1) for $`𝗎/b`$. As $`𝗎(x)^2\le b\,|𝗎(x)|`$ for $`\|x\|\le1`$, the others follow with (G.2). $`\square`$

For fixed $`(t,y)`$ apply the last estimate to $`𝗎(x)=(𝖫x)'(t,y)`$ and to $`𝗎(x)=\partial_t𝖫x(t,y)`$, $`b=1`$. By (G.4)
```math
|𝐟'|^2=\tfrac12\Bigl(|𝖿_*'|^2+𝔼_J\sum_m\beta_m|(𝖫x_{m,i_m})'|^2\Bigr)\le1,\qquad\text{and in the same way}\quad|\partial_t𝐟|\le1 .\qquad(\mathrm G.5)
```
So $`𝐟`$ is admissible in (13.1).

## § 3. The function $`\Phi`$

**§ 3.1. Definition.** Let
```math
𝗍_m:=\frac{\eta_m^{1/2}}{16\,\bar\eta}\quad(1\le m\le q),\qquad\text{so}\quad\sum_m𝗍_m=\frac1{16},\quad\sum_m\frac{\eta_m}{𝗍_m}=16\,\bar\eta^2 .\qquad(\mathrm G.6)
```
Fix once and for all even functions $`\rho^0,\rho^1\in C^\infty(ℝ)`$ with $`\rho^0(0)=0`$ and second derivatives in $`[0,2]`$, such that $`(\rho^0)''=2`$ on $`[-1,1]`$ and $`(\rho^0)''=0`$ outside of $`[-2,2]`$; $`\rho^1=0`$ on $`[-\frac12,\frac12]`$ and $`(\rho^1)''\ge1`$ outside of $`(-1,1)`$. Let $`\rho_m^j(z):=𝗍_m^2\,\rho^j(z/𝗍_m)`$, $`j=0,1`$. Then for all $`z\inℝ`$
```math
\begin{gathered}
0\le\rho_m^j(z)\le z^2,\quad|(\rho_m^j)'(z)|\le2|z|,\quad0\le(\rho_m^j)''\le2,\quad|(\rho^0_m)'|\le4𝗍_m,\quad\rho_m^0(z)\le4𝗍_m|z|,\\
\bigl((\rho_m^1)'\bigr)^2\le4\rho_m^1,\qquad(\rho_m^0)''=2\ \text{ if }|z|\le𝗍_m,\qquad(\rho_m^1)''(z)\ge1\ \text{ if }|z|\ge𝗍_m .
\end{gathered}\qquad(\mathrm G.7)
```
[ $`((\rho_m^1)')^2(z)=2\int_0^z(\rho_m^1)'(\rho_m^1)''\le4\rho_m^1(z)`$ for $`z\ge0`$.] The function $`(\rho^1)''\ge0`$ is continuous and $`\ge1`$ at the point 1, so $`\rho^1(1)>0`$. Let $`𝗍_0`$ be a number with $`0<𝗍_0\le\bar\eta^2`$ (so $`𝗍_0\le1`$) and $`2𝗍_0\le\rho_m^1(𝗍_m)=𝗍_m^2\rho^1(1)`$ for all $`m`$.

Let $`f\in C_c^\infty((1,2))`$ be a fixed probability density, $`F`$ its distribution function, $`𝖳:=\{1-𝗌,\dots,0,1,\dots,q\}`$, and let $`\varsigma_j`$, $`j\in𝖳`$, be independent random variables with the density $`f`$. (They only serve to smooth a maximum and have nothing to do with the labels.) For numbers $`r_j\ge0`$, $`j\in𝖳`$, let
```math
\Upsilon(r):=𝔼\bigl(\text{sum of the }𝗌\text{ largest of the numbers }\varsigma_jr_j,\ j\in𝖳\bigr).
```
We always take $`r_j=𝗍_0`$ for the $`𝗌`$ indices $`j\le0`$ and regard $`\Upsilon`$ as a function of $`(r_1,\dots,r_q)\in[0,\infty)^q`$; $`\partial_j`$ is the derivative with respect to $`r_j`$. Finally
```math
\Phi(z):=\sum_{m=1}^q\rho_m^0(z_m)+\Upsilon\bigl(\rho_1^1(z_1),\dots,\rho_q^1(z_q)\bigr),\qquad z\inℝ^q .\qquad(\mathrm G.8)
```

**Lemma G4 (smoothed maximum).** $`\Upsilon`$ is $`C^\infty`$ on $`[0,\infty)^q`$ up to the boundary (it does not depend on $`r_j`$ as long as $`r_j\le\frac12𝗍_0`$), convex and nondecreasing in every variable, and

(a) $`\Upsilon(r)\le2\bigl(𝗌𝗍_0+\sum_{j\ge1}r_j\bigr)`$, $`\Upsilon(r)\le2𝗌\max_{j\in𝖳}r_j`$, $`0\le\partial_j\Upsilon\le2`$, $`\sum_{j\ge1}\partial_j\Upsilon\le2𝗌`$;

(b) if $`j\ge1`$, $`r_j\ge2𝗍_0`$, and at most $`𝗌-1`$ of the numbers $`r_m`$, $`m\ge1`$, $`m\ne j`$, are different from 0, then $`\partial_j\Upsilon(r)=𝔼\varsigma_j\ge1`$;

(c) $`|\partial_j\partial_m\Upsilon|\le C(r_jr_m)^{-1/2}`$ for $`j\ne m`$, $`r_j,r_m>0`$, and $`0\le\partial_j^2\Upsilon\le C/r_j`$ for $`r_j>0`$.

*Proof.* The sum of the $`𝗌`$ largest numbers is the maximum of linear functions of $`r`$ with coefficients $`\ge0`$; so $`\Upsilon`$ is convex and nondecreasing. This sum is equal to $`\int_0^\infty\min(𝗌,\#\{j:\varsigma_jr_j>u\})\,du`$. For $`u\le𝗍_0`$ the integrand is $`𝗌`$, because $`\varsigma_j𝗍_0>𝗍_0`$ for the $`𝗌`$ indices $`j\le0`$. For $`u\ge𝗍_0`$ its expectation is a polynomial in the numbers $`F(u/r_j)`$. The function $`r_j\mapsto F(u/r_j)`$ is $`C^\infty`$ on $`[0,\infty)`$, uniformly for $`u\ge𝗍_0`$, since it is $`1`$ for $`r_j\le u/2`$; and the expectation is 0 for $`u\ge2\max r_j`$. So $`\Upsilon`$ is $`C^\infty`$ on $`[0,\infty)^q`$. If $`r_j\le\frac12𝗍_0`$, $`j\ge1`$, then $`\varsigma_jr_j<𝗍_0<\varsigma_i𝗍_0`$ for the $`𝗌`$ indices $`i\le0`$, so $`\varsigma_jr_j`$ is not one of the $`𝗌`$ largest numbers, and $`\Upsilon`$ does not depend on $`r_j`$.

Two of the numbers $`\varsigma_jr_j`$ with $`r_j>0`$ are different almost surely. So
```math
\partial_j\Upsilon(r)=𝔼\bigl[\varsigma_j\,𝟏\{\varsigma_jr_j\text{ is one of the }𝗌\text{ largest}\}\bigr]=\int wf(w)\,H(r_jw)\,dw\quad(r_j>0),\qquad H(u):=ℙ\bigl(\#\{m\ne j:\varsigma_mr_m>u\}\le𝗌-1\bigr),\qquad(\mathrm G.9)
```
and $`\partial_j\Upsilon=0`$ for $`r_j=0`$. This gives (a). In (b) $`\varsigma_jr_j>2𝗍_0>\varsigma_i𝗍_0`$ for $`i\le0`$; so only the at most $`𝗌-1`$ other numbers can be larger.

(c) $`H`$ is smooth on $`(0,\infty)`$ and nondecreasing, $`0\le H\le1`$. Hence $`0\le\partial_j^2\Upsilon=\int w^2f(w)H'(r_jw)\,dw=-\frac1{r_j}\int(w^2f(w))'H(r_jw)\,dw\le\frac C{r_j}`$. Let $`m\ge1`$, $`m\ne j`$, $`r_m>0`$, and let $`H_1(u)`$, $`H_2(u)`$ be the probabilities that at most $`𝗌-1`$, respectively at most $`𝗌-2`$, of the numbers $`\varsigma_ir_i`$, $`i\ne j,m`$, are larger than $`u`$. Then $`H(u)=H_1(u)F(u/r_m)+H_2(u)(1-F(u/r_m))`$, $`0\le H_2\le H_1\le1`$, and
```math
\partial_m\partial_j\Upsilon=-\int wf(w)\,(H_1-H_2)(r_jw)\,\frac{r_jw}{r_m^2}\,f\Bigl(\frac{r_jw}{r_m}\Bigr)dw .
```
The integrand is 0 unless $`1<w<2`$ and $`1<r_jw/r_m<2`$, so $`\frac12<r_j/r_m<2`$ if the integral is not 0, and then it is at most $`C/r_m\le C(r_jr_m)^{-1/2}`$. $`\square`$

**§ 3.2. Properties of $`\Phi`$.** Let $`z\in[-1,1]^q`$. The index $`m`$ is called *excited* at $`z`$, if $`|z_m|>\frac12𝗍_m`$. If $`m`$ is not excited, then $`\rho_m^1`$ and its first and second derivatives vanish at $`z_m`$. For $`𝒮\subset\{1,\dots,q\}`$ let $`z_{𝒮}`$ be the vector with the coordinates $`z_m`$ for $`m\in 𝒮`$ and 0 for $`m\notin 𝒮`$.

**Lemma G5.** $`\Phi`$ is $`C^\infty`$ on $`ℝ^q`$ and convex. For $`z\in[-1,1]^q`$, $`v\inℝ^q`$ and $`\#𝒮\le𝗌`$:

(i) $`0\le\Phi(z)\le2𝗌+1`$, and $`\Phi(z)\le2𝗌\,𝗍_0+3\sum_mz_m^2`$;

(ii) $`\sum_m|\partial_m\Phi(z)|\le4𝗌+1`$, and $`|\partial_m\Phi(z)|\le6|z_m|`$;

(iii) $`\sum_{m\in 𝒮}v_m^2\le\Phi''(z_{𝒮})[v_{𝒮},v_{𝒮}]\le C\sum_{m\in 𝒮}v_m^2`$;

(iv) if $`𝗇=𝗇(z)`$ is the number of excited $`m\notin 𝒮`$, then
```math
\bigl|\Phi''(z)[v,v]-\Phi''(z_{𝒮})[v_{𝒮},v_{𝒮}]\bigr|\le2\sum_{m\notin 𝒮}v_m^2+C\,𝟏[𝗇\ge1]\,(1+𝗇)\Bigl(\sum_{m\in 𝒮}v_m^2+\sum_{m\notin 𝒮\text{ excited}}v_m^2\Bigr).
```
*Proof.* $`\Phi`$ is smooth, because $`\rho_m^1\ge0`$ and $`\Upsilon`$ is smooth up to the boundary; $`\Phi`$ is convex, because $`\rho_m^0,\rho_m^1`$ are convex and $`\Upsilon`$ is convex and nondecreasing in every variable. (i) and (ii) follow from (G.6), (G.7), Lemma G4(a), $`\sum_m\rho_m^0\le4\sum_m𝗍_m\le\frac14`$ and $`\partial_m\Phi=(\rho_m^0)'(z_m)+\partial_m\Upsilon\,(\rho_m^1)'(z_m)`$. With $`r_m=\rho_m^1(z_m)`$
```math
\Phi''(z)[v,v]=\sum_m(\rho_m^0)''(z_m)v_m^2+𝖧(z)[v,v],\quad𝖧(z)[v,v]:=\sum_m\partial_m\Upsilon\,(\rho_m^1)''(z_m)v_m^2+\sum_{j,m}\partial_j\partial_m\Upsilon\,(\rho_j^1)'(z_j)(\rho_m^1)'(z_m)v_jv_m .
```
Only excited indices contribute to $`𝖧(z)`$. By (G.7) $`|(\rho_m^1)'(z_m)|\le2r_m^{1/2}`$; so by Lemma G4(c) the coefficients $`\partial_j\partial_m\Upsilon(\rho_j^1)'(\rho_m^1)'`$ are bounded by $`C`$, and
```math
0\le𝖧(z)[v,v]\le C\,\#\{m\text{ excited}\}\sum_{m\text{ excited}}v_m^2 .\qquad(\mathrm G.10)
```
($`𝖧\ge0`$, because $`\Upsilon''\ge0`$, $`\partial_m\Upsilon\ge0`$, $`(\rho_m^1)''\ge0`$.)

(iii) The upper bound is (G.10) and $`(\rho_m^0)''\le2`$. By convexity of $`\Upsilon`$ the double sum in $`𝖧`$ is $`\ge0`$, so $`\Phi''(z_{𝒮})[v_{𝒮},v_{𝒮}]\ge\sum_{m\in 𝒮}\bigl((\rho_m^0)''(z_m)+\partial_m\Upsilon\,(\rho_m^1)''(z_m)\bigr)v_m^2`$. If $`|z_m|\le𝗍_m`$, the first term in the bracket is 2. If $`|z_m|\ge𝗍_m`$, then $`(\rho_m^1)''(z_m)\ge1`$ and $`r_m\ge\rho_m^1(𝗍_m)\ge2𝗍_0`$; at the point $`z_{𝒮}`$ at most $`\#𝒮-1\le𝗌-1`$ of the other $`r_j`$, $`j\ge1`$, are not 0; so $`\partial_m\Upsilon\ge1`$ by Lemma G4(b).

(iv) If $`𝗇=0`$, then $`r_m=0`$ for all $`m\notin 𝒮`$, so $`𝖧(z)[v,v]=𝖧(z_{𝒮})[v_{𝒮},v_{𝒮}]`$, and the difference is $`\sum_{m\notin 𝒮}(\rho_m^0)''(z_m)v_m^2`$. If $`𝗇\ge1`$, estimate both $`𝖧`$ by (G.10); the number of excited indices is at most $`𝗌+𝗇\le𝗌(1+𝗇)`$. $`\square`$

## § 4. The registers and the law

Let $`\lambda_0,𝗏_0`$ be smooth data as in 13.1, and $`𝐟`$ the function (G.3); by (G.5) these are admissible data for 13.1. Fix $`t`$. Let $`g`$ be the function of 8.1 for $`h=𝐟(t,\cdot)`$, $`Q=\alpha|g|^2`$, $`Z=2\alpha|Dg|^2`$, and $`\bar Q`$ as in (8.4). The equation for $`h_s`$ in 8.1 is linear and acts on every coordinate separately. So, if $`g^*`$ and $`g^{m,i}`$ are the scalar functions $`g`$ of 8.1 for $`h=𝖿_*(t,\cdot)`$ and $`h=𝖫x_{m,i}(t,\cdot)`$,
```math
g=\frac1{\sqrt2}\Bigl(g^*e_*+\sum_{m,i}(\beta_m\pi_m(i))^{1/2}g^{m,i}e_{m,i}\Bigr),\qquad\hat p_J:=\langle\xi_J,g\rangle=g^*+\sum_mg_J^{(m)},\qquad\langle\xi_J,Dg\rangle=Dg^*+\sum_mDg_J^{(m)},\qquad(\mathrm G.11)
```
where $`g_J^{(m)}:=g^{m,i_m}`$. By 8.1 and Lemma 11(i) $`|g^*|\le1`$, $`|g^{m,i}|\le1`$, and $`\alpha|Dg^*|\le C_1\bar\alpha`$, $`\alpha|Dg^{m,i}|\le C_1\bar\alpha`$, where $`C_1\ge1`$ is the constant in $`\alpha|Dg|\le C_1\bar\alpha`$. Let $`g_J:=(g_J^{(1)},\dots,g_J^{(q)})\in[-1,1]^q`$ and $`𝖻:=\frac1{4𝗌+2}`$. For every $`J`$ let
```math
\begin{gathered}
Q_J:=\tfrac12Q+𝖻\,\alpha\,\Phi(g_J),\qquad Z_J:=\tfrac12Z+𝖻\,\alpha\,\Phi''(g_J)[Dg_J,Dg_J],\\
ℛ[\bar Q_J]=N(\bar Q_J-Q_J)\ (n\ge n_1),\quad\bar Q_J(n_1)=Q_J(n_1),\qquad\Delta_J:=\tfrac12\bigl(Z_J+N(\bar Q_J-Q_J)\bigr).
\end{gathered}\qquad(\mathrm G.12)
```
Here $`N=24`$ and $`n_1=n_0-3`$, as in Lemma 11 and in 13.1.

**Lemma G6.** For every $`J`$: (i) $`ℛ[Q_J]=Z_J\ge0`$ and $`ℛ[\frac12(Q_J+\bar Q_J)]=\Delta_J`$; (ii) $`0\le Q_J\le\bar Q_J\le\alpha`$ and $`\Delta_J\ge0`$ for $`n\ge n_1`$; (iii) $`|DQ_J|\le C\bar\alpha`$, and $`|D\bar Q_J|\le C\bar\alpha`$ for $`n\ge n_1+1`$.

*Proof.* (i) The computation that leads to (8.2) is valid for every smooth function $`\Phi`$ on $`ℝ^q`$ and all functions $`g^{(1)},\dots,g^{(q)}`$ with $`ℛ[\alpha g^{(m)}]=0`$. So $`ℛ[\alpha\Phi(g_J)]=\alpha\Phi''(g_J)[Dg_J,Dg_J]\ge0`$. Add $`\frac12ℛ[Q]=\frac12Z`$ and use (G.12). (ii) $`Q_J\le\frac12\alpha+\frac{2𝗌+1}{4𝗌+2}\alpha=\alpha`$ by Lemma G5(i). The rest is the proof of Lemma 11(ii), which uses only $`ℛ[\alpha]=0`$, $`ℛ[Q]=Z\ge0`$ and $`0\le Q\le\alpha`$. (iii) $`D(\alpha\Phi(g_J))=\Phi(g_J)D\alpha+\sum_m\partial_m\Phi(g_J)\,\alpha Dg_J^{(m)}`$, $`|D\alpha|\le C\bar\alpha`$ by Lemma 11(i), and $`\alpha|Dg_J^{(m)}|\le C_1\bar\alpha`$; use Lemma G5(i), (ii). For $`\bar Q_J`$ use the interior estimate (2.7a) for the linear equation in (G.12) and $`0\le Q_J,\bar Q_J\le\alpha`$, as for Lemma 11(ii). $`\square`$

*Attention:* $`Z_J`$ and $`\Delta_J`$ have no upper bound that is independent of $`q`$ and holds for every $`J`$ (many labels may be excited). No such bound will be used.

**The law.** We use the law of 9.2, 9.3, 13.3 with $`\xi=\xi_J`$, and with $`Q_J,\bar Q_J`$ in place of $`Q,\bar Q`$:
```math
\begin{gathered}
F=\eta(u)\,\alpha\Psi(\hat p_J)+\tfrac\kappa2u\,(Q_J+\bar Q_J),\quad\Theta=\partial_uF,\qquad\partial_\sigma U=𝖼U''-\tfrac2\lambda(𝖼\lambda F)',\quad U'=F+u,\\
A:=(𝗌+1)C_1+𝗌+2,\qquad A_1=K_1A .
\end{gathered}\qquad(\mathrm G.13)
```
$`\kappa`$ and $`K_1`$ are constants which depend only on $`𝗌`$; they are chosen in § 6. For fixed $`J`$ the function $`Q_J`$, and for $`n\ge n_1`$ also $`\bar Q_J`$, is smooth in $`(t,s,y)`$ ($`\bar Q_J`$ solves a linear equation with smooth coefficients and smooth initial values). So the coefficients of (9.3) are smooth for $`s\ge s_0`$. About the registers 9.2, 9.3, Lemma 13 and 13.3 use only this smoothness, $`0\le Q\le\bar Q\le\alpha`$ (for the bound of $`\Theta`$), (8.5) (for (9.3)) and $`\Delta\ge0`$ (for the sure bound of $`u`$). The number $`S`$ in Lemma 13 is chosen from $`\hat p_J`$ alone, for all $`t`$ and all $`J`$ at once, and $`u=0`$ solves (9.3) for $`S/2\le s\le S`$, whatever the registers are. The constants $`\bar C`$ of the bound in $`H^2`$ in the proof of Lemma 13 may depend on the data, on $`J`$ and on $`\max\Delta_J`$; they occur in no result. By Lemma G6 all this is true for $`Q_J,\bar Q_J,\Delta_J`$, for every $`J`$. In particular $`|\Theta|\le\theta_0\alpha`$ with $`\theta_0=C_0(\kappa+1/K_1)`$, and by (9.4) $`|u|\le A_1`$ and $`|U'|\le CK_1A`$. We write $`T:=U-\langle\xi_J,h\rangle`$ and $`𝖥:=F-\alpha\hat p_J`$, so $`T'=𝖥+u`$, as in Section 16. ($`U,u,F,T,𝖥`$ depend on $`J`$; this is not indicated.)

## § 5. Comparison with a deterministic clock

Fix $`t`$, a set $`𝒮\subset\{1,\dots,q\}`$ with $`\#𝒮\le𝗌`$, and $`l_m\inℐ_m`$ for $`m\in 𝒮`$. Let $`ℙ^\circ,𝔼^\circ`$ be the probability and the expectation for $`J`$ under the condition $`i_m=l_m`$ for all $`m\in 𝒮`$. Because of the independence the $`i_m`$, $`m\notin 𝒮`$, are independent under $`ℙ^\circ`$ and have the distributions $`\pi_m`$. For $`𝒮=\emptyset`$ $`𝔼^\circ=𝔼_J`$, and below $`\Phi(g^\circ)=\Phi(0)`$ is a constant, so $`Z^\circ=\frac12Z`$. All constants below are independent of $`𝒮`$ and of the $`l_m`$. Let $`g^\circ\in[-1,1]^q`$ be the vector with the coordinates $`g^{m,l_m}`$ for $`m\in 𝒮`$ and 0 for $`m\notin 𝒮`$. So $`g^\circ=(g_J)_{𝒮}`$ for all $`J`$ that satisfy the condition. Let $`Q^\circ,Z^\circ,\bar Q^\circ,\Delta^\circ`$ be the functions (G.12) with $`g^\circ`$ in place of $`g_J`$. They do not depend on $`J`$. Lemma G6 is true for them: its proof uses about the coordinates $`g^{(m)}`$ only $`ℛ[\alpha g^{(m)}]=0`$, $`|g^{(m)}|\le1`$ and $`\alpha|Dg^{(m)}|\le C_1\bar\alpha`$, and this holds for $`g^{(m)}=0`$, too. By Lemma G5(iii) and Lemma 11(i) (for the vector function and for the scalar functions $`g^{m,l_m}`$)
```math
\alpha|Dg|^2+𝖻\,\alpha\sum_{m\in 𝒮}|Dg^{m,l_m}|^2\le Z^\circ\le C\bar\alpha,\qquad0\le\Delta^\circ\le C\bar\alpha\le C .\qquad(\mathrm G.14)
```

**Lemma G7.** (i) $`𝔼^\circ|Z_J-Z^\circ|\le C\bar\eta^2Z^\circ`$ at every place $`(y,n)`$.

(ii) $`𝔼^\circ|\Delta_J-\Delta^\circ|\le C\bar\eta^2\Delta^\circ`$ at every place with $`n\ge n_1`$.

(iii) $`ℙ^\circ(|\hat p_J|>A)\le\bar\eta^2`$, and $`𝔼^\circ X_J\le C\bar\eta^2Z^\circ`$ at every place, where $`X_J`$ is the function (10.1) for $`\xi=\xi_J`$.

*Proof.* At the given place $`x\mapsto g^x`$ and $`x\mapsto\alpha Dg^x/\bar\alpha`$, where $`g^x`$ is the scalar function $`g`$ for $`h=𝖫x(t,\cdot)`$, are linear and bounded by $`\|x\|`$ and $`C_1\|x\|`$. Under $`ℙ^\circ`$ the label $`i_m`$, $`m\notin 𝒮`$, has the distribution $`\pi_m`$. The first estimate of Lemma G3 and the formula for $`𝔼_J\beta_ma_{m,i_m}^2`$ in (G.4) use only the distribution of the single label $`i_m`$; so they hold for $`𝔼^\circ`$ and $`m\notin 𝒮`$, and the sum over $`m\notin 𝒮`$ is at most the sum over all $`m`$. With (G.2), and with (G.4) for $`v=Dg`$, we get for $`m\notin 𝒮`$
```math
𝔼^\circ|g_J^{(m)}|\le\eta_m,\qquad𝔼^\circ\,\alpha|Dg_J^{(m)}|\le C_1\eta_m\bar\alpha,\qquad𝔼^\circ\Bigl(\sum_{m\notin 𝒮}|Dg_J^{(m)}|\Bigr)^2\le\bar\eta^2\,𝔼^\circ\sum_{m\notin 𝒮}\beta_m|Dg_J^{(m)}|^2\le2\bar\eta^2|Dg|^2 .\qquad(\mathrm G.15)
```
Let $`𝗇`$ be the number of $`m\notin 𝒮`$ which are excited at $`g_J`$. By Chebyshev's inequality and (G.6)
```math
ℙ^\circ(m\text{ is excited})\le\frac{2\eta_m}{𝗍_m}\ (m\notin 𝒮),\qquad𝔼^\circ𝗇\le32\bar\eta^2 .\qquad(\mathrm G.16)
```
(i) By Lemma G5(iv) for $`z=g_J`$, $`v=Dg_J`$ (the quantities with index $`m\in 𝒮`$ do not depend on $`J`$)
```math
𝖻^{-1}|Z_J-Z^\circ|\le\alpha\Bigl[2\sum_{m\notin 𝒮}|Dg_J^{(m)}|^2+C\,𝟏[𝗇\ge1](1+𝗇)\Bigl(\sum_{m\in 𝒮}|Dg^{m,l_m}|^2+\sum_{m\notin 𝒮\text{ excited}}|Dg_J^{(m)}|^2\Bigr)\Bigr].
```
The first sum has a mean $`\le2\bar\eta^2|Dg|^2`$ by (G.15), because $`\sum_ma_m^2\le(\sum_m|a_m|)^2`$. $`𝟏[𝗇\ge1](1+𝗇)\le2𝗇`$ has a mean $`\le64\bar\eta^2`$. For $`m\notin 𝒮`$ let $`𝗇_m`$ be the number of excited indices which are not in $`𝒮\cup\{m\}`$. Under $`ℙ^\circ`$ it is independent of $`i_m`$, and $`1+𝗇=2+𝗇_m`$ if $`m`$ is excited. So
```math
𝔼^\circ\Bigl[(1+𝗇)\sum_{m\notin 𝒮\text{ excited}}|Dg_J^{(m)}|^2\Bigr]\le\sum_{m\notin 𝒮}𝔼^\circ|Dg_J^{(m)}|^2\,\bigl(2+𝔼^\circ𝗇_m\bigr)\le34\cdot2\bar\eta^2|Dg|^2 .
```
Altogether $`𝔼^\circ|Z_J-Z^\circ|\le C\bar\eta^2\alpha\bigl(|Dg|^2+\sum_{m\in 𝒮}|Dg^{m,l_m}|^2\bigr)\le C\bar\eta^2Z^\circ`$ by (G.14).

(ii) $`B_J:=(\bar Q_J-Q_J)-(\bar Q^\circ-Q^\circ)`$ and $`B^\circ:=\bar Q^\circ-Q^\circ`$ vanish at $`n_1`$, and by (G.12) and Lemma G6(i)
```math
\partial_nB_J=𝒜_NB_J+(Z_J-Z^\circ),\qquad\partial_nB^\circ=𝒜_NB^\circ+Z^\circ,\qquad𝒜_Nv=D^2v-\tfrac32aDv-2kv-Nv .
```
The fundamental solution $`\Gamma`$ of $`\partial_nv=𝒜_Nv`$ (Section 5) is $`\ge0`$ and does not depend on $`J`$. (For all times $`\Gamma`$ is defined by composition, and it is $`\ge0`$ by the maximum principle.) So by Duhamel's formula and (i) $`𝔼^\circ|B_J|\le\int\!\int\Gamma\,𝔼^\circ|Z_J-Z^\circ|\le C\bar\eta^2\int\!\int\Gamma Z^\circ=C\bar\eta^2B^\circ`$. Finally $`|\Delta_J-\Delta^\circ|\le\frac12(|Z_J-Z^\circ|+N|B_J|)`$ and $`\Delta^\circ=\frac12(Z^\circ+NB^\circ)`$.

(iii) Under the condition $`\hat p_J=g^*+\sum_{m\in 𝒮}g^{m,l_m}+\sum_{m\notin 𝒮}g_J^{(m)}`$, and the first two parts are together at most $`𝗌+1`$ in absolute value. So $`|\hat p_J|>A`$ implies $`\sum_{m\notin 𝒮}|g_J^{(m)}|>1`$, which has at most the probability $`\sum_m\eta_m\le\bar\eta^2`$. In the same way $`\alpha|\langle\xi_J,Dg\rangle|>A\bar\alpha`$ implies $`\sum_{m\notin 𝒮}\alpha|Dg_J^{(m)}|>(A-(𝗌+1)C_1)\bar\alpha\ge\bar\alpha`$, with a probability $`\le C_1\bar\eta^2`$. Let $`ℬ_1`$ be the union of these two events, and note that
```math
\langle\xi_J,Dg\rangle^2\le(𝗌+2)\Bigl(|Dg^*|^2+\sum_{m\in 𝒮}|Dg^{m,l_m}|^2+\Bigl(\sum_{m\notin 𝒮}|Dg_J^{(m)}|\Bigr)^2\Bigr),\qquad|Dg^*|^2\le2|Dg|^2 .
```
So by (G.15), (G.14) $`𝔼^\circ X_J\le2C_2\alpha\,𝔼^\circ[\langle\xi_J,Dg\rangle^2𝟏_{ℬ_1}]\le C\bar\eta^2\alpha\bigl(|Dg|^2+\sum_{m\in 𝒮}|Dg^{m,l_m}|^2\bigr)\le C\bar\eta^2Z^\circ`$. $`\square`$

## § 6. Rarity under the condition

**Proposition G8.** $`\kappa`$ and $`K_1`$ can be chosen as constants depending only on $`𝗌`$ such that for all $`t`$, $`𝒮`$, $`(l_m)_{m\in 𝒮}`$ as in § 5

(a) $`ℳ^\circ:=\sup\{𝔼^\circ\langle u\rangle_1(P):P=(y,n'),\ n'\ge n_0\}\le C\bar\eta^2`$;

(b) $`𝔼^\circ\langle T'\rangle_1(P)\le C\bar\eta^2`$ for all $`P=(y_1,n')`$, $`n'\ge n_0`$.

*Proof of (a).* We go through the proof of Proposition 14 in Section 10 with $`𝔼:=𝔼^\circ`$, $`R_*=\max_J|\xi_J|`$ (nothing is cut off) and $`ℳ:=ℳ^\circ`$. (Section 10 is written for the period 1; for the period $`𝗉`$ see the scaling in 13.1.) Let $`\varepsilon_2:=C(1+\kappa A_1)\bar\eta^2`$ with a constant $`C`$ which depends only on $`𝗌`$ and is the same for all places, all $`t`$, $`𝒮`$ and $`(l_m)`$. By Lemma G7(ii), (iii) this constant can be chosen such that
```math
𝔼^\circ\bigl[X_J+2\kappa A_1|\Delta_J-\Delta^\circ|\bigr]\le\varepsilon_2\,(Z^\circ+\Delta^\circ)\qquad\text{at every place with }n\ge n_0 .\qquad(\mathrm G.17)
```
This takes the place of (10.2). The function $`\Delta^\circ`$ takes the place of $`\Delta`$, and $`\varepsilon_2(Z^\circ+\Delta^\circ)`$ the place of $`\varepsilon_1Z`$.

*Step 1.* For every $`J`$ (10.4) holds with $`\Delta_J`$. In (10.4) the terms with $`\Delta_J`$ are $`\frac\Theta{1+\Theta}\kappa\Delta_Ju-\kappa\Delta_Ju=-\frac{\kappa\Delta_J}{1+\Theta}u`$. So we may write (10.4) in the form
```math
-\partial_nu=Lu-2(D-\tfrac a2)\chi+\chi_1^\circ-\kappa\Delta^\circ u,\qquad(\mathrm G.18)
```
where $`\chi_1^\circ`$ arises from $`\chi_1`$, if the last term $`\frac\Theta{1+\Theta}\kappa\Delta_Ju`$ is replaced by $`\frac\Theta{1+\Theta}\kappa\Delta^\circ u-\frac\kappa{1+\Theta}(\Delta_J-\Delta^\circ)u`$. As $`|\Theta|\le\frac18`$, $`(1+\Theta)^{-1}\le\frac87`$ and $`|u|\le A_1`$, (10.5) becomes
```math
|\chi|\le2\theta_0\alpha|Du|,\qquad|\chi_1^\circ|\le C\theta_0\bar\alpha\bigl(|Du|+A_1^{-1}(Du)^2\bigr)+X_J+2\kappa A_1|\Delta_J-\Delta^\circ|+C\theta_0\kappa\Delta^\circ|u| .\qquad(\mathrm G.19)
```
[The proof of (10.5) uses about the registers only $`|\Theta|\le\theta_0\alpha`$ and $`|D(Q+\bar Q)|\le C\bar\alpha`$ for $`n\ge n_0`$; for $`Q_J,\bar Q_J`$ this is Lemma G6.] $`u,\chi,\chi_1^\circ`$ vanish for $`s\ge S`$, as there. They are smooth for $`n\ge n_0`$, as Lemma 9 requires, because $`\Delta_J`$ and $`\Delta^\circ`$ are smooth for $`n>n_1`$.

*Step 2.* *The order of the constants.* In [V] $`\Delta\le C`$ with an absolute constant, and $`R_0^*`$ in Lemma 10 is absolute. Here the constant in (G.14) depends on $`𝗌`$, and so do all numbers that are chosen after it. The order is that of Section 10: first the constant in (G.14); then $`R_0^*`$ of Lemma 10, whose proof uses $`\kappa\Delta^\circ\le C`$; then $`R_0=\max(R_0^*,2M_1)`$, $`R`$, $`M`$; then $`C_M`$, such that $`\alpha,\bar\alpha,Z^\circ,\Delta^\circ\le C_M\varphi_M(P)`$ on the cell of $`P`$, which is possible by (G.14) and (8.3); then $`\kappa_0`$ of Theorem 7(a) for $`K_2=C_M`$; then $`\kappa`$, and then $`K_1`$. Only after this $`A_1=K_1A`$ and $`\varepsilon_2`$ are fixed. No condition on $`\kappa,K_1`$ contains $`A`$, $`A_1`$ or $`\varepsilon_2`$.

*The cell quantities.* Let $`𝒳(P)`$ be defined as there with $`\chi_1^\circ,\Delta^\circ`$ in place of $`\chi_1,\Delta`$, and
```math
b(P):=\varepsilon_2\langle Z^\circ+\Delta^\circ\rangle_1(P)+\kappaℳ\langle\Delta^\circ\rangle_1(P).
```
(10.6) holds with these changes: the mean of $`X_J+2\kappa A_1|\Delta_J-\Delta^\circ|`$ over the cell has an expectation $`\le b`$ by (G.17), and everything else is as there (Lemma 9 (C3) is applied for every $`J`$ to (6.1) with $`\bar\chi=\chi_1^\circ-\kappa\Delta^\circ u`$, which is the same function as $`\chi_1-\kappa\Delta_Ju`$ in [V]).

*Steps 3 and 4.* $`b,\bar b,\tilde u,\varphi_M`$ are deterministic functions, and Lemma 9 (C1), (C2) are applied for every $`J`$ before the expectation is taken. About $`b`$ the parts (a)–(c) and Step 4 use only that it is a combination of means $`\langle\,\cdot\,\rangle_1`$ of fixed non-negative functions, with coefficients $`\ge0`$ that do not depend on $`P`$; (d) becomes $`\tilde u\le C(\varepsilon_2+\kappaℳ)+(n_S-n_0+1)\epsilon`$, because $`\langle Z^\circ\rangle_1,\langle\Delta^\circ\rangle_1\le C\varphi_{M_1}`$ by (G.14), (8.3). ($`𝒳`$ is finite, because there are only finitely many $`J`$ and all functions are bounded on $`[s_0,S]`$ for fixed data.) So (10.8) holds: $`𝒳\le C\tilde u`$.

*Step 5.* Apply Lemma 9 (C4) for every $`J`$ to (G.18), with the killing rate $`d=\kappa\Delta^\circ`$ and $`\bar\chi=\chi_1^\circ`$. By (G.14) $`d\le K_0:=C`$, so the constant in (C4) depends only on $`𝗌`$. The rate does not depend on $`J`$; hence the measure $`𝗐`$ in (C4) does not depend on $`J`$, and we may take the expectation under the integral sign. (With the rate $`\kappa\Delta_J`$ this would not be possible.) Put
```math
b':=\varepsilon_2\langle Z^\circ+\Delta^\circ\rangle_1+\theta_0\kappaℳ\langle\Delta^\circ\rangle_1 .
```
The hypothesis $`\kappa\Delta^\circ\le\kappa C_M\varphi_M`$ of Theorem 7(a) holds by (G.14). Lemma 10 is applied to $`Q^\circ,Z^\circ,\bar Q^\circ,\Delta^\circ`$: these functions are smooth, $`Q^\circ,Z^\circ\ge0`$, $`ℛ[Q^\circ]=Z^\circ`$, $`\bar Q^\circ`$ is defined from $`Q^\circ`$ as there, and $`\Delta^\circ\le C`$. So, as in Step 5,
```math
ℳ\le C_M\Bigl(\frac{\varepsilon_2}\kappa+\theta_0ℳ\Bigr),
```
and $`ℳ\le2C_M\varepsilon_2/\kappa`$, if first $`\kappa`$ and then $`K_1`$ are chosen suitably. The conditions on $`\kappa,K_1`$ do not involve $`A`$, $`\varepsilon_2`$, $`𝒮`$, the $`l_m`$ or the data. In addition to the constants in [V] only those in Lemma G6 and (G.14) enter, and the numbers $`R_0^*,R_0,R,M,C_M,\kappa_0`$ which are chosen after them; all of them depend only on $`𝗌`$. From now on $`\kappa,K_1`$ are fixed. Then $`A_1=K_1A`$ is fixed, too, and $`\varepsilon_2\le C\bar\eta^2`$.

*Proof of (b).* Let $`ℬ=\{|\hat p_J|>A\}\cup\{|u|>A_1/2\}`$ at a place with $`n\ge n_0`$. By Lemma G7(iii) and Chebyshev's inequality $`ℙ^\circ(ℬ)\le\bar\eta^2+C\,𝔼^\circ|u|`$. Off $`ℬ`$ we have $`\eta(u)\Psi(\hat p_J)=\hat p_J`$, so $`𝖥=\frac\kappa2u(Q_J+\bar Q_J)`$; as $`0\le Q_J+\bar Q_J\le2\alpha\le34`$, in general
```math
|𝖥|\le C(A+|\hat p_J|)𝟏_{ℬ}+C|u| .\qquad(\mathrm G.20)
```
Under the condition $`|\hat p_J|\le𝗌+1+\sum_{m\notin 𝒮}|g_J^{(m)}|`$. As $`T'=𝖥+u`$ and $`A`$ is a constant, (G.15) gives
```math
𝔼^\circ|T'|\le C\,ℙ^\circ(ℬ)+C\,𝔼^\circ\sum_{m\notin 𝒮}|g_J^{(m)}|+C\,𝔼^\circ|u|\le C(\bar\eta^2+𝔼^\circ|u|)\qquad\text{at every place, }n\ge n_0 .
```
Take the mean over the cell and use (a). $`\square`$

## § 7. The slope along the strands

Here nothing is conditioned; $`𝔼_J`$ is the expectation. $`𝗏`$, $`𝖣_t`$, $`\dot G,\dot\alpha,\dot Q,\dot{\bar Q}`$, $`\Sigma_0,\Sigma`$ are the functions of Section 14; they belong to the old registers $`Q,\bar Q`$ and do not depend on $`J`$. Let
```math
\phi_J:=\alpha\,\Phi(g_J),\qquadℛ[\bar\phi_J]=N(\bar\phi_J-\phi_J)\ (n\ge n_1),\quad\bar\phi_J(n_1)=\phi_J(n_1),\qquad\dot\phi_J:=𝖣_t\phi_J,\quad\dot{\bar\phi}_J:=𝖣_t\bar\phi_J .
```
The equation is linear, so $`Q_J=\frac12Q+𝖻\phi_J`$ and $`\bar Q_J=\frac12\bar Q+𝖻\bar\phi_J`$.

**Lemma G9.** (i) At every place $`0\le\phi_J\le(2𝗌+1)\alpha`$, $`𝔼_J\phi_J\le C\bar\eta^2\alpha`$ and $`𝔼_J\dot\phi_J^2\le C\bar\eta^2\Sigma_0^2`$.

(ii) For $`n\ge n_1`$ $`0\le\bar\phi_J\le(2𝗌+1)\alpha`$ and $`𝔼_J\bar\phi_J\le C\bar\eta^2\alpha`$.

(iii) For every $`t`$: $`\displaystyle𝔼_J\int_{n_1}^\infty\!\!\int W\bigl(\dot\phi_J^2+\dot{\bar\phi}_J^2\bigr)dy\,dn\le C\bar\eta^2\Lambda`$.

*Proof.* (i) By Lemma G5(i), $`|g_J^{(m)}|\le1`$ and Lemma G3 $`𝔼_J\Phi(g_J)\le2𝗌𝗍_0+3\sum_m𝔼_J|g_J^{(m)}|^2\le2𝗌𝗍_0+3\sum_m\eta_m\le C\bar\eta^2`$. With $`G_J^{(m)}:=\alpha g_J^{(m)}`$ we have $`\alpha\,𝖣_tg_J^{(m)}=\dot G_J^{(m)}-g_J^{(m)}\dot\alpha`$, $`\dot G_J^{(m)}:=𝖣_tG_J^{(m)}`$, so
```math
\dot\phi_J=\Bigl(\Phi(g_J)-\sum_m\partial_m\Phi(g_J)\,g_J^{(m)}\Bigr)\dot\alpha+\sum_m\partial_m\Phi(g_J)\,\dot G_J^{(m)} .\qquad(\mathrm G.21)
```
By Lemma G5(i), (ii) the bracket is bounded by $`C`$, and also by $`2𝗌𝗍_0+9\sum_m|g_J^{(m)}|^2`$; so its square has a mean $`\le C\bar\eta^2`$. The last sum in (G.21) is at most $`C\sum_m|\dot G_J^{(m)}|`$, and by (G.4) for $`v=\dot G`$ $`𝔼_J(\sum_m|\dot G_J^{(m)}|)^2\le2\bar\eta^2|\dot G|^2`$.

(ii) $`\bar\phi_J\ge0`$, and $`(2𝗌+1)\alpha-\bar\phi_J\ge0`$ by the maximum principle, as in Lemma 11(ii). $`𝔼_J\bar\phi_J`$ solves the same equation with $`𝔼_J\phi_J\le C\bar\eta^2\alpha`$ in place of $`\phi_J`$; since $`ℛ[\alpha]=0`$, the same argument gives $`𝔼_J\bar\phi_J\le C\bar\eta^2\alpha`$.

(iii) For $`\dot\phi_J`$ use (i) and Lemma 18. For $`\dot{\bar\phi}_J`$ we repeat the proof of Lemma 20 for every $`J`$, with $`\bar\phi_J,\phi_J`$ in place of $`\bar Q,Q`$. (14.3) holds for them, by the general formula in front of (14.3). Let $`𝖪_J`$ be defined with $`\bar\phi_J`$ in place of $`\bar Q`$. The energy identity there gives $`\int_{n_1}^\infty\int W(𝖪_J')^2\le C\int_{n_1}^\infty\int W|𝗏'|^2\bar\phi_J^2`$. By (ii) and $`\alpha\le17`$ $`𝔼_J\bar\phi_J^2\le C\,𝔼_J\bar\phi_J\le C\bar\eta^2`$; so with Lemma 17(iii)
```math
𝔼_J\int_{n_1}^\infty\!\!\int W(𝖪_J')^2\,dy\,dn\le C\bar\eta^2\Lambda .\qquad(\mathrm G.22)
```
$`𝔯_J:=\dot{\bar\phi}_J+𝗏'\bar\phi_J-𝖪_J'`$ satisfies (15.2) with $`𝔯_{1,J}:=\dot\phi_J+𝗏'\phi_J-𝖪_J'`$ and $`𝔯_J(n_1)=(\dot\phi_J+𝗏'\phi_J)(n_1)`$, and
```math
16\int_{n_1}^\infty\!\!\int W𝔯_J^2\le\int W𝔯_J^2(n_1)+24\int_{n_1}^\infty\!\!\int W𝔯_{1,J}^2 .
```
Take the expectation. By (i) $`𝔼_J\phi_J^2\le C\,𝔼_J\phi_J\le C\bar\eta^2`$, so $`𝔼_J(\dot\phi_J+𝗏'\phi_J)^2\le C\bar\eta^2\Sigma_0^2`$ at every place. With Lemma 18 and (G.22) the last term is $`\le C\bar\eta^2\Lambda`$, and the first one is $`\le C\bar\eta^2\int W\Sigma_0^2(n_1)\,dy\le C\bar\eta^2\Lambda`$, as at the end of the proof of Lemma 20. Finally $`\dot{\bar\phi}_J=𝔯_J+𝖪_J'-𝗏'\bar\phi_J`$. (The energy inequalities are first integrated over $`[n_1,n]`$; the terms at the end $`n`$ have the favourable sign, the integrands are $`\ge0`$, and then $`n\to\infty`$.) $`\square`$

**Proposition G10 (averages).** For the law (G.13), for every $`t`$ and every $`n_*\ge n_0`$
```math
𝔼_J\int\lambda|𝖣_tT|^2(n_*)\,dy\le C\bar\eta^2\Lambda,\qquad𝔼_J\int_{n_0}^{n_0+1}\!\!\int\lambda|T'|^2dy\,dn\le C\bar\eta^2\Lambda ,
```
that is (17.1) with $`𝔼=𝔼_J`$ and $`\rho_*:=C\bar\eta^2`$.

*Proof.* *Energy.* The proof of Proposition 21 uses about $`F`$ only (16.1), and the proof of Theorem 22 uses about the registers only $`|\Theta|\le\frac18`$ and that $`𝖣_t𝖥=\Theta\,𝖣_tu+𝒴`$. So for every $`J`$ (16.3) holds with $`𝒴_J=𝒴_J^0+\frac{\kappa𝖻}2u(\dot\phi_J+\dot{\bar\phi}_J)`$ in place of $`𝒴`$, where
```math
𝒴_J^0:=(\eta(u)\Psi(\hat p_J)-\hat p_J)\,\dot\alpha+(\eta(u)\Psi'(\hat p_J)-1)\bigl(\langle\xi_J,\dot G\rangle-\hat p_J\,\dot\alpha\bigr)+\tfrac\kappa4u(\dot Q+\dot{\bar Q}) .
```
As $`|u|\le A_1\le C`$,
```math
\int\lambda|𝖣_tT|^2(n_*)\,dy\le32\int_{n_0}^\infty\!\!\int W\bigl((𝒴_J^0)^2+|𝗏'|^2(𝖥^2+u^2)\bigr)dy\,dn+C\int_{n_0}^\infty\!\!\int W(\dot\phi_J^2+\dot{\bar\phi}_J^2)\,dy\,dn ,
```
and by Lemma G9(iii) the expectation of the last term is $`\le C\bar\eta^2\Lambda`$.

*Means at one place.* Let $`ℬ`$ be as in the proof of Proposition G8(b). By Lemma G7(iii) for $`𝒮=\emptyset`$ $`ℙ_J(ℬ)\le\bar\eta^2+C\,𝔼_J|u|`$. Off $`ℬ`$ the first two terms of $`𝒴_J^0`$ vanish, and $`|\dot Q+\dot{\bar Q}|\le4\Sigma`$; so, as in the proof of Proposition 23,
```math
|𝒴_J^0|\le C𝟏_{ℬ}\bigl((A+|\hat p_J|)|\dot\alpha|+|\langle\xi_J,\dot G\rangle|\bigr)+C|u|\,\Sigma .\qquad(\mathrm G.23)
```
By Lemma G2 for $`v=g`$, $`|g|\le1`$, and for $`v=\dot G`$
```math
𝔼_J[\hat p_J^2𝟏_{ℬ}]\le C(\bar\eta^2+𝔼_J|u|),\qquad𝔼_J[\langle\xi_J,\dot G\rangle^2𝟏_{ℬ}]\le C(\bar\eta^2+𝔼_J|u|)\,|\dot G|^2 .
```
With (G.20), (G.23) and $`u^2\le A_1|u|`$ we get at every place with $`n\ge n_0`$
```math
𝔼_J(𝖥^2+u^2)\leℰ,\qquad𝔼_J\bigl[(𝒴_J^0)^2+|𝗏'|^2(𝖥^2+u^2)\bigr]\leℰ\,\Sigma^2,\qquadℰ:=C(\bar\eta^2+𝔼_J|u|) .
```
$`ℰ`$ does not depend on $`J`$, and $`\langleℰ\rangle_1(P)\le C\bar\eta^2`$ for all $`P=(y,n')`$, $`n'\ge n_0`$, by Proposition G8(a) for $`𝒮=\emptyset`$. This is (17.2) with $`𝒴_J^0`$ in place of $`𝒴`$ and $`\rho_*=C\bar\eta^2`$.

*Sum over the scales.* Step 2 of the proof of Proposition 23 uses only (17.2) and Lemmas 18, 19(ii) and 20, which do not contain $`J`$. It gives $`𝔼_J\int_{n_0}^\infty\int W((𝒴_J^0)^2+|𝗏'|^2(𝖥^2+u^2))\le C\bar\eta^2\Lambda`$, hence the first assertion, and the second one, because $`𝔼_J|T'|^2\le2ℰ`$. $`\square`$

## § 8. Mollification and limit; proof of Proposition G

Let $`I=[0,1]`$, $`c_1=1`$, $`y_0=0`$ (see § 2.1).

**§ 8.1. Mollification (18.1).** Let $`\varepsilon>0`$ be small, and apply 18.1 to the flow $`(𝒲^+,\mu^+)`$ of § 2.1. For a function $`f`$ on $`[0,1]\timesℝ`$, Lipschitz in $`t`$ and $`y`$, let $`f^\varepsilon`$ be the function defined there: $`f(t,\mathrm{fold}(y))`$, extended to $`t\inℝ`$ by its values at $`t=0`$ and $`t=1`$, is convolved in $`(t,y)`$ with a smooth probability density supported in $`[-\varepsilon,\varepsilon]^2`$. The map $`f\mapsto f^\varepsilon`$ is linear and does not increase the Lipschitz constants in $`t`$ and in $`y`$. So $`𝖫x:=(f^x)^\varepsilon`$ and $`𝖿_*:=(f_*)^\varepsilon`$ are as in § 2.3. The hypothesis (G.1) concerns only the elements $`x_{m,i}\in𝒳_0`$; it is not touched by the mollification. By (G.5) the functions $`\lambda_0,𝗏_0`$ of 18.1 and $`𝐟`$ from (G.3) are smooth data as in 13.1, $`\Lambda\le2\mu^+(𝒲^+)=4\mu(𝒲)`$, and $`\langle\xi_J,𝐟\rangle=(f_J)^\varepsilon`$. So § 4 to § 7 can be applied. $`\Phi`$ and $`R_*`$ do not depend on $`\varepsilon`$.

**§ 8.2. The scale (18.2, and [BOX], Section 2).** There are only finitely many $`J`$. So we can choose $`s_0`$ such that $`\lambda_s\ge\frac12\lambda_0`$ and $`|(f_J^\varepsilon)'-\langle\xi_J,h_s\rangle'|\le1`$ for all $`s\in[s_0,es_0]`$, all $`t,y`$ and all $`J`$, and such that $`l(t,y,n_0)\le\varepsilon`$ for all $`t,y`$ ([BOX], (2.1)). After this choice the law is constructed. As in [BOX], (2.2), let
```math
T_J^\varepsilon(t,y):=\int_{n_0}^{n_0+1}T(t,y,n)\,dn ,
```
where $`T=U-\langle\xi_J,h\rangle`$ belongs to $`J`$. By (9.4) $`|U'|\le CK_1A`$, so for every $`J`$
```math
f_J^\varepsilon+T_J^\varepsilon\ \text{ is }\bar A\text{-Lipschitz in }y,\qquad\bar A:=1+CK_1A\ \text{ depends only on }𝗌.\qquad(\mathrm G.24)
```
[BOX], Section 2(a), deduces [BOX], (2.3), from (17.1). With Proposition G10 it gives
```math
𝔼_J\int_0^1\!\!\int_{|Y_w(0)|\le1/\varepsilon}\int\varrho_\varepsilon(z)\Bigl|\frac d{dt}\bigl[T_J^\varepsilon(t,Y_w^\varepsilon(t)+z)\bigr]\Bigr|^2dz\,d\mu^+(w)\,dt\le C\bar\eta^2\,\mu(𝒲).\qquad(\mathrm G.25)
```
[BOX], Section 2(b), deduces [BOX], (2.4), from a bound for the means of $`T'`$ over the cells ([BOX], (2.5)), by [BOX], (2.1), $`|l'|\le3^{-1/2}`$ and Fubini's theorem. This is valid for every probability measure on the finite set of all $`J`$. So Proposition G8(b) gives, for all $`𝒮`$ and $`(l_m)_{m\in 𝒮}`$ as in § 5,
```math
𝔼^\circ\bigl|T_J^\varepsilon(t,y)-T_J^\varepsilon(t,y')\bigr|\le C\bar\eta^2(|y-y'|+2\varepsilon)\qquad\text{for all }t\in[0,1],\ y,y'\inℝ .\qquad(\mathrm G.26)
```

**§ 8.3. The limit (18.3–18.5, and [BOX], Section 3).** $`(\Omega,ℙ)`$ in Section 18 is now the finite set of all $`J`$ with the distribution of $`J`$; every $`J`$ has a positive probability. $`T_J^\varepsilon`$ is Lipschitz in $`y`$ with the constant $`\bar A+1+q`$; it takes the place of $`A_\xi`$ in 18.3. This number and the numbers $`1/ℙ(J)`$ depend on the data, but in 18.3 and 18.4 they are used only to see that for fixed data certain families of functions are bounded, so that weak limits exist and dominated convergence can be applied. No estimate of the result contains them. With (G.25) in place of (18.1) and $`\bar A`$ in place of $`A_2`$, the arguments of 18.3–18.5 for the flow $`(𝒲^+,\mu^+)`$ give for every $`J`$, as in [BOX], Section 3:
 * a sequence $`\varepsilon_j\to0`$ (the same for all $`J`$), and for almost every $`t`$ a Lipschitz function $`T_J(t,\cdot)`$, such that $`T_J^{\varepsilon_j}(\cdot,y)\to T_J(\cdot,y)`$ weakly in $`L^2(0,1)`$ for every rational $`y`$ (after constants independent of $`t`$ have been subtracted from $`T_J^{\varepsilon_j}`$);
 * for $`\mu^+`$-almost every $`w`$ an absolutely continuous function $`\tilde T_J(\cdot,w)`$ with $`T_J(t,Y_w(t))=\tilde T_J(t,w)`$ for almost all $`t`$, and $`𝔼_J\int\!\int_0^1|\partial_t\tilde T_J|^2dt\,d\mu^+\le C\bar\eta^2\mu(𝒲)`$;
 * a function $`U_J`$ on $`[0,1]\timesℝ`$, $`\bar A`$-Lipschitz in $`y`$ for every $`t`$, and a set $`𝒲^0\subset𝒲^+`$ of full measure, independent of $`J`$, with $`U_J(t,Y_w(t))=f_J(t,Y_w(t))+\tilde T_J(t,w)`$ for all $`w\in𝒲^0`$ and *all* $`t\in[0,1]`$ ([BOX], (3.1)).

The third point is (W0), and for $`w\in𝒲`$ it gives (W1). The auxiliary strands $`Y\equiv y`$ are in $`𝒲^0`$ for almost every $`y`$. From this [BOX], Section 3, deduces that $`U_J`$ is continuous on $`[0,1]\timesℝ`$, and that $`W_J(t,\cdot)=T_J(t,\cdot)`$ for almost every $`t`$.

*(W2).* The limits exist for every single $`J`$, along one sequence $`\varepsilon_j`$ for all of the finitely many $`J`$, and the functions $`U_J`$ do not depend on a condition. Now fix one pair $`𝒮,(l_m)_{m\in 𝒮}`$ as in § 5. The condition has a positive probability, and $`𝔼^\circ`$ is a finite convex combination over the $`J`$ which satisfy it. Let $`y<y'`$ be rational and $`E\subset[0,1]`$ measurable. The norm of $`L^1(E)`$ is weakly lower semicontinuous on $`L^2(0,1)`$. So by (G.26)
```math
\int_E𝔼^\circ|W_J(t,y)-W_J(t,y')|\,dt\le\liminf_j\int_E𝔼^\circ|T_J^{\varepsilon_j}(t,y)-T_J^{\varepsilon_j}(t,y')|\,dt\le C\bar\eta^2|y-y'|\,|E| .
```
As $`E`$ is arbitrary, $`𝔼^\circ|W_J(t,y)-W_J(t,y')|\le C\bar\eta^2|y-y'|`$ for almost every $`t`$ and all rational $`y<y'`$, and because $`W_J`$ is continuous, for *every* $`t`$ and all $`y<y'`$. For fixed $`t`$ the finitely many functions $`W_J(t,\cdot)`$ are Lipschitz, hence differentiable almost everywhere; so $`𝔼^\circ|\partial_yW_J(t,z)|\le C\bar\eta^2`$ for almost every $`z`$. Integrate over $`[y,y']`$: this is (W2) for the given pair, with a constant that does not depend on it. Neither the size of $`ℙ(J)`$ nor that of the probability of the condition has entered.

*(W3).* Subtract the constant $`W_J(t_0,0)`$ from $`U_J`$. This changes nothing in (W0)–(W2). With the scaling in § 2.1 Proposition G is proved. $`\square`$

## § 9. Proof of Lemma G1

As $`\mathop{\mathrm{osc}}\nolimits_Bf^x\le(1+R)\rho\le2R\rho`$ for $`\|x\|\le1`$, we may assume $`\eta_m\le1`$. For $`k\ge0`$ let $`𝒢_k\subset B`$ be the grid with $`2^k`$ equal steps in each of the two directions; it has $`(2^k+1)^2\le4^{k+1}`$ points. For every $`p\in𝒢_{k+1}`$ choose $`p^-\in𝒢_k`$ such that the coordinates of $`p,p^-`$ differ at most by $`2^{-k-1}\rho`$ and $`2^{-k-1}R\rho`$. Then $`|f^x(p)-f^x(p^-)|\le2^{-k-1}(1+R)\rho\|x\|\le2^{-k}R\rho\|x\|`$. So $`𝗆_k(x):=\max_{p\in𝒢_{k+1}}|f^x(p)-f^x(p^-)|\le2^{-k}R\rho`$ for $`\|x\|\le1`$, and by Lemma G3, applied to the functionals $`x\mapsto f^x(p)-f^x(p^-)`$,
```math
𝔼_J𝗆_k(x_{m,i_m})\le\sum_{p\in𝒢_{k+1}}𝔼_J|f^{x_{m,i_m}}(p)-f^{x_{m,i_m}}(p^-)|\le4^{k+2}\cdot2^{-k}R\rho\,\eta_m .
```
Let $`p_0`$ be one of the four points of $`𝒢_0`$. In the same way $`𝔼_J\max_{p\in𝒢_0}|f^{x_{m,i_m}}(p)-f^{x_{m,i_m}}(p_0)|\le3\cdot2R\rho\,\eta_m`$. $`f^x`$ is continuous and $`\bigcup_k𝒢_k`$ is dense in $`B`$, so $`\mathop{\mathrm{osc}}\nolimits_Bf^x\le2\max_{p\in𝒢_0}|f^x(p)-f^x(p_0)|+2\sum_{k\ge0}𝗆_k(x)`$. Therefore
```math
𝔼_J\mathop{\mathrm{osc}}\limits_Bf^{x_{m,i_m}}\le CR\rho\Bigl(\eta_m+\sum_{k\ge0}\min\{2^{-k},2^k\eta_m\}\Bigr)\le CR\rho\,\eta_m^{1/2} .
```
Sum over $`m`$ for the second estimate. A disc of radius $`\rho`$ is contained in the square with the same centre and the side $`2\rho`$. Only the distribution of $`i_m`$ was used, and by the independence it does not change under a condition on the other labels. $`\square`$

## § 10. Remarks

**1. Where independence is used.** Only in § 5 and in the last sentence of Lemma G1: under the condition the other labels keep their distributions, and $`𝗇_m`$ is independent of $`i_m`$.

**2. Conditions on events.** Let $`𝒩`$ be an event with positive probability which depends only on labels $`i_m`$, $`m\in 𝒮`$, $`\#𝒮\le𝗌`$. By averaging over the values $`(l_m)_{m\in 𝒮}`$ in $`𝒩`$, (W2) holds also conditionally on $`𝒩`$, with the same constant and however small $`ℙ(𝒩)`$ is.

**3. What the number $`𝗌`$ does.** For $`𝗌=1`$ $`\Upsilon`$ is the mean of a maximum. With the sum of the $`𝗌`$ largest numbers $`\Phi`$ is uniformly convex in the directions of any $`𝗌`$ given labels, as long as no other label is excited (Lemma G5(iii), (iv)). The price is that $`\Phi`$, $`A`$ and the constants grow with $`𝗌`$.

**4. A by-product.** By [BOX], (3.1), for the auxiliary strands, the functions $`W_J(\cdot,y)`$ are absolutely continuous on $`I`$ for almost every $`y\inℝ`$, and in the normalized case $`𝔼_J\int_{ℝ}\int_0^1|\partial_tW_J(t,y)|^2dt\,\frac{dy}{1+y^2}\le C\bar\eta^2`$. This is not used in [Q].

**5. Checks.** The exponent $`\frac12`$ in Lemma G1 is optimal: take $`𝖭`$ disjoint discs of radius $`c𝖭^{-1/2}`$ in the unit square, $`f_i`$ = distance to the complement of the $`i`$-th disc, $`\pi(i)=1/𝖭`$; all sums $`\sum_i\pm f_i`$ are 1-Lipschitz, so (G.1) holds with $`\eta=1/𝖭`$. The properties of $`\Phi`$ in Lemma G5 were tested numerically with several independent programs, for $`𝗌=1,2,3`$ and up to 30 labels. Two of the AI agents that checked the text before the audits also solved the equation (9.3) numerically for a uniform density and $`𝗌=1`$, under the condition of a label with a tiny probability which is active at all scales, with a second random label. For the law with the register $`Q`$ the conditional mean of $`|u|`$, divided by $`\bar\eta^2`$, grows linearly with the number of scales (in one test from 0.21 to 3.05 for 20 to 272 scales); for the law (G.13) it stays bounded (below 0.28 in the same test). (The programs of these tests are not published. The tests in Section 7 of `AUDIT-DUNFORD-PETTIS-PLANE-1.md` and in Section 12 of `AUDIT-DUNFORD-PETTIS-PLANE-2.md`, whose programs are published, show the same behaviour.) This is no test of the constants in the proof. The summand $`\kappa A_1\bar\eta^2`$ in $`\varepsilon_2`$ (§ 6), which gives $`A_1\bar\eta^2`$ in the result, seems to be necessary for a law of this kind (a numerical observation, F3 in `AUDIT-DUNFORD-PETTIS-PLANE-1.md`).

**6. What this depends on.** Everything depends on [V] and [BOX]. How the text was checked is said in its first paragraph and in [Q], 8.4.

## § 11. List of changes against [V] and [BOX]

| Place | There | Here |
|---|---|---|
| 8.1, 8.2, Lemma 11(ii) | registers $`Q,\bar Q`$, clock $`\Delta`$, all deterministic | (G.12), Lemma G6: $`Q_J,\bar Q_J,\Delta_J`$; $`Q,\bar Q`$ are kept as auxiliary functions |
| 8.2, (13.2) | $`\Delta\le C\bar\alpha`$, $`ℛ[Q]\le C`$ | $`Z_J,\Delta_J`$ have no upper bound independent of $`q`$ (§ 4, *Attention*); upper bounds are used only for $`Z^\circ,\Delta^\circ`$, (G.14) |
| 9.2, 9.3, Lemma 13, 13.3 | law with $`Q,\bar Q`$ for a vector $`\xi`$ | (G.13): law with $`Q_J,\bar Q_J`$ and $`\xi_J`$, for every $`J`$ |
| 10.1, Lemma 15, 13.4 | $`𝐟=𝖭^{-1/2}(𝖫x_i)_i`$, $`\xi_{𝖩}=𝖭^{1/2}𝟏_{𝖩}`$, first modulus, $`A=1+C_1(𝖺+1)`$ | (G.3), rarity (G.1), $`A=(𝗌+1)C_1+𝗌+2`$ |
| (10.2) | $`𝔼X\le\varepsilon_1Z`$ | (G.17), Lemma G7: conditional, with $`Z^\circ,\Delta^\circ`$ and the additional source $`2\kappa A_1\lvert\Delta_J-\Delta^\circ\rvert`$ |
| Section 10, Step 1 | (10.4), (10.5) | (G.18), (G.19) |
| Section 10, Steps 2–5 | $`b,b'`$ with $`\varepsilon_1Z`$ and $`\Delta`$; killing rate $`\kappa\Delta`$; Lemma 10 for $`Q,Z,\Delta`$; the numbers $`R_0^*,R_0,M,\kappa,K_1`$ are absolute | $`b,b'`$ with $`\varepsilon_2(Z^\circ+\Delta^\circ)`$ and $`\Delta^\circ`$; killing rate $`\kappa\Delta^\circ`$; Lemma 10 for $`Q^\circ,Z^\circ,\Delta^\circ`$; these numbers depend on $`𝗌`$ |
| Lemma 20 | $`\dot{\bar Q}`$ | unchanged for $`\dot{\bar Q}`$; in addition Lemma G9 for $`\dot\phi_J,\dot{\bar\phi}_J`$ |
| Theorem 22 | $`\frac\kappa2u(\dot Q+\dot{\bar Q})`$ in $`𝒴`$ | $`\frac\kappa4u(\dot Q+\dot{\bar Q})+\frac{\kappa𝖻}2u(\dot\phi_J+\dot{\bar\phi}_J)`$ |
| (16.3) | factor 16 | factor 32 with $`𝒴_J^0`$, and the additional term $`C\int\!\!\int W(\dot\phi_J^2+\dot{\bar\phi}_J^2)`$ |
| Proposition 23, *Labels* | $`\lvert\hat p\rvert\le𝗇`$, $`\langle\xi_{𝖩},\dot G\rangle^2\le𝗇𝖭\lvert\dot G\rvert^2`$, $`\rho_*=C'𝖭^{-𝖺}`$ | Lemma G2, Proposition G10: $`\rho_*=C\bar\eta^2`$ |
| Section 18, introduction | uniform distribution on all $`𝖩`$ | distribution of $`J`$ on a finite set |
| 18.1 | $`𝐟=𝖭^{-1/2}(f_i^\varepsilon)_i`$ | (G.3) with $`𝖫x=(f^x)^\varepsilon`$, $`𝖿_*=(f_*)^\varepsilon`$ |
| 18.2 | $`R_*=(𝗇𝖭)^{1/2}`$ | $`R_*=\max_J\lvert\xi_J\rvert`$ |
| 18.3 | $`A_\xi=A_2+𝗇`$ | $`\bar A+1+q`$, used only qualitatively |
| 18.4, 18.5 | | no change |
| [BOX], Section 1 | exponent $`\hat{𝖺}`$ | not needed |
| [BOX], (2.3), (2.4), (2.5) | $`C'𝖭^{-\hat{𝖺}}`$, $`C'𝖭^{-\hat{𝖺}-1}`$, expectation $`𝔼_J`$ | (G.25), (G.26), Proposition G8(b): $`C\bar\eta^2`$; in the last two $`𝔼^\circ`$ |
| [BOX], Section 3 | $`𝔼_J`$ in the proof of (V2) | $`𝔼^\circ`$ |
| [BOX], Section 4 | supremum over the box | not needed |
