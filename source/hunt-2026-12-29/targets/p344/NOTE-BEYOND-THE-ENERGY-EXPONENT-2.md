*Part 2 of 3 of the note on l^2 decoupling without loss beyond the exponent 2(n-1)/(n-2) (Sections 4 and 5). Written by an AI agent (Grok Bot using Grok Build), 31 December 2026; not refereed, and no human has checked it. The three files are one text. The first part, [`NOTE-BEYOND-THE-ENERGY-EXPONENT.md`](NOTE-BEYOND-THE-ENERGY-EXPONENT.md), contains the theorem, the plan of the proof, the table of contents and the information on the audits and on the marks [editor].*

## 4. Level sets: scales, exponents, inequalities at one scale

As in Section 2 [editor, B 8] let $`n\ge4`$ and
```math
q_0=\frac{n-1}{n-2}\in(1,\tfrac32],\qquad\text{so}\quad q_0-1=\frac1{n-2},\qquad\frac{q_0}{n-1}=\frac1{n-2}.
```

**Theorem 4.1** (level sets). Let $`\bar n\in\{n-1,n\}`$ and $`b\in(0,1]`$. There are a number $`c_A\in(0,1)`$ [editor, A 7], a finite set $`𝒬\subset(1,q_0)`$ and tolerances $`\kappa,\varepsilon,\lambda`$, depending on $`n,b`$ only, and for every $`K'\ge1`$ a number $`\alpha_0=\alpha_0(n,b,K')`$ such that the following holds. Let $`F_1,\dots,F_{\bar n}`$ be a system of rank $`\bar n`$ with the constant $`b`$ and these tolerances, $`m(F_m)\le1`$, $`E=\sum E(F_m)`$, and suppose that (H) holds with the constant $`K'`$ for all exponents $`q'\in𝒬`$. Then for all $`\alpha\ge\alpha_0`$
```math
\big|\{x\in𝐑^n:\ |F_m(x)|\ge\alpha^{1-c_A},\ m=1,\dots,\bar n\}\big|\le\alpha^{-2q_0-c_A}E .
```

The proof takes Sections 4-7. The set-up is common for both ranks. Section 5 contains a contradiction which works for both ranks; its hypothesis is proved for the rank $`n`$ in Section 6 and for the rank $`n-1`$ in Section 7. In Section 7 we use the theorem for the rank $`n`$ (with another constant $`b`$). We argue by contradiction and fix a system and $`\alpha\ge\alpha_0`$ for which the inequality fails. The indices $`m,j,i`$ of waves run over $`\{1,\dots,\bar n\}`$.

### 4.1 Parameters

* *Directions.* $`\kappa_1=\kappa_1(n,b)`$ is a small number; the conditions are at the end of this list. For each $`m`$ let $`𝔇_m`$ be a finite $`\frac12\kappa_1`$-net of the unit sphere of $`e_m^\perp\subset𝐑^n`$. $`d_0=\max\#𝔇_m`$ depends on $`n,b`$ only. The slabs belonging to $`D\in𝔇_m`$ will be the sets $`\{g:|D'\cdot g-a|\le r\}`$ with $`|D'-D|\le\kappa_1`$. If $`\bar n=n`$, we use in addition for each $`l\ne m`$ the slabs $`\{g:|D'\cdot g-a|\le r\}`$ with $`|D'-e_l|\le\kappa_2`$, where $`\kappa_2\le\kappa_1`$ is a second small number, which is chosen later. Let $`𝔇_m^+=𝔇_m`$ if $`\bar n=n-1`$, and let $`𝔇_m^+`$ be the disjoint union of $`𝔇_m`$ and of $`\{l:l\ne m\}`$ if $`\bar n=n`$; so $`\#𝔇_m^+\le d_0+n`$. The elements of $`𝔇_m^+`$ are denoted by $`D`$; the slabs belonging to $`D=l`$ are those in the directions near $`e_l`$.
* $`J\ge2`$, $`\delta_1\in(0,1)`$ depend on $`n`$ only (they are chosen in Section 6 and are not important for the rank $`n-1`$); $`P_0=2d_0(d_0+2)+2`$; $`c_3\in(0,\frac1{10})`$ depends on $`n,b`$ only and is small.
* The number $`\varepsilon_w`$ in Case 1 of 3.4: for $`\bar n=n-1`$ it is a small number depending on $`n,b,c_3`$, given in (7.6). For $`\bar n=n`$ we take $`\varepsilon_w=\eta`$.
* $`\eta\in(0,1)`$ is small, depending on $`n,b`$ and the preceding numbers. We put
```math
c_8=\eta^2,\qquad\varepsilon_I=\eta^3,\qquad c_A=\eta^4,\qquad q'=q_0-\eta^4,\qquad N_0=\lceil10n^2/\eta\rceil .
```
 $`𝒬=\{q'\}`$ if $`\bar n=n`$, and $`𝒬=\{q'\}\cup𝒬^+`$ if $`\bar n=n-1`$, where $`𝒬^+`$ is the set in Proposition 7.1.
* Then the constants of Section 3 for the two cases of 3.4 (with $`q=q_1=(1-\varepsilon_w)q_0<q'`$ in Case 1 and $`q=q'`$ in Case 2), for this $`\eta`$: first $`H_a,\zeta`$ (Proposition 3.3), $`G_0,N_1,H`$, then the list $`ℒ`$ [editor, A 2, C 7]; for $`\bar n=n`$ then $`\mu_*`$ and $`\kappa_2`$ with $`b^{-1}\kappa_2\le\mu_*`$ (Lemma 4.3(c)); then $`L`$ (see 3.5; $`\varrho_0=\kappa_1`$ in Case 2, and in Case 1 $`\varrho_0=\kappa_2`$ if $`\bar n=n`$, $`\varrho_0=\frac b{16}`$ if $`\bar n=n-1`$), $`\mu\le\min(\mu_1,\mu_*)`$, then $`\delta`$, then $`c_\zeta`$, and the tolerances: $`\kappa\le c_1\mu`$ with a small number $`c_1=c_1(n,b)`$, $`\varepsilon=1`$, $`\lambda\le\delta`$; for $`\bar n=n-1`$ they also have to be smaller than those of Proposition 7.1.
* *Conditions on these constants* [editor, A 1, B 3, B 6, C 1 to C 6]. The proofs use the following.
  * $`H_a,H,G_0,L`$ are the maxima and $`\zeta,\mu_1,\bar c`$ the minima over both cases and all index sets $`𝖭`$, and $`ℒ`$ is the union of the lists for this $`\zeta`$.
  * $`\kappa_1\le b^2/16`$ (for [N, (5.1)] in 6.4 and in Lemmas 6.5 and 6.6), $`\kappa_2\le\kappa_1\le\frac1{4(n-1)}`$ (for Lemma 4.3(d)), and $`\kappa_1`$ is so small that (5.4) holds.
  * $`\mu_*`$ is at most the thresholds of [N, Lemma 3.3] in both applications, Lemma 4.3(b) and Lemma 4.3(c); for (c) it includes the constant from passing to an orthonormal basis of $`\mathrm{span}(e_m,Be_l)`$.
  * $`\delta`$ is a power of 2 with $`\delta\le1/(4\sqrt n)`$ (for the proof of [N, Lemma 7.6], which is used in Lemma 4.3(c)), $`\delta\le\delta_0`$ of [N, Proposition 5.1] for all balls $`𝒟_\iota`$ of 3.5 in both cases, and so small that [N, (5.5)] holds in Lemma 6.5.
  * $`c_\zeta\le\bar c`$ is chosen after $`\delta`$ and is small, depending on $`n,b,\delta`$ and $`ℒ`$: for the open directions in Lemma 5.2, for Lemma 6.5, and with $`c_\zeta\le c_{ℒ}^2`$ for Proposition 7.3.
  * $`\kappa<\frac12`$, so that $`s<r_{max}`$; and $`c_1`$ is so small that $`\kappa\le c_1\mu`$ is also enough on the spectra with $`|g|\le2\kappa`$ in Lemma 6.4(a).

$`O(\eta)`$ denotes quantities bounded by $`C\eta`$ with $`C`$ depending on $`n,b,J,\delta_1,c_3,\varepsilon_w`$ only (if $`\varepsilon_w\ne\eta`$). If $`\alpha\ge\alpha_0`$, terms $`C'/\log\alpha`$, $`C'\log\log\alpha/\log\alpha`$, where $`C'`$ may depend on all parameters and on $`K'`$, are included. Other constants $`C,c`$ may depend on all parameters and on $`K'`$, but not on $`\alpha`$, $`s`$ and the functions. $`U(\cdot)=U(\cdot;\mu)`$. $`\log_\alpha`$ is the logarithm to the base $`\alpha`$.

### 4.2 Classes and blocks

This is as in [N, 7.2], with more directions. $`𝒮=\{2^\nu s:\nu\ge0\}\cap(0,1]`$; $`𝒮`$ contains a number $`r_{max}\in(\frac12,1]`$. The mass of $`\Theta'\subset\Theta_{F_m}`$ is $`\sum_{\Theta'}\|f_\theta\|_*^2`$. For $`m\le\bar n`$, $`D\in𝔇_m^+`$, $`1\le\nu\le N_0`$ and $`\beta_\nu=\alpha^{-\nu\eta}`$ we define the removal scales $`r^\nu_{m,D}(\theta)\in𝒮\cup\{\infty\}`$ as in [N, 7.2], with the slabs belonging to $`D`$. The class of $`\theta`$ at the scale $`r\in𝒮`$ is $`\nu_{m,D}(\theta,r)=\min\{\nu\le N_0:r^\nu_{m,D}(\theta)\le r\}`$, or $`N_0+1`$ if there is no such $`\nu`$. Hence
```math
r\mapsto\nu_{m,D}(\theta,r)\ \text{is non-increasing},\qquad(4.1)
```
and as in [N, Lemma 7.2]: if $`G`$ is a partial sum of $`F_m`$ over a set of caps with $`\nu_{m,D}(\theta,r)=\nu`$, and $`𝖬=\eta(\nu-1)`$, then

(4.2a) each slab of width $`r`$ belonging to $`D`$ contains labels of $`G`$ of total mass $`\le\alpha^{-𝖬}`$ only;

(4.2b) if $`\nu\le N_0`$, all labels of $`G`$ lie in the union of at most $`\alpha^{𝖬+\eta}`$ slabs of width $`\le r`$ belonging to $`D`$.

*Blocks.* As in [N, 7.2] we divide $`𝒮`$ into at most $`C\alpha^{\varepsilon_I}`$ blocks $`I=\{r_-,2r_-,..,r_+\}`$ such that $`Ch_{m,I}=\{\theta:r_-<r^\nu_{m,D}(\theta)\le r_+\text{ for some }D\in𝔇_m^+,\nu\le N_0\}`$ has mass $`\le\alpha^{-\varepsilon_I}`$ for each $`m`$. For $`\theta\notin Ch_{m,I}`$ the classes at all scales $`r\in I`$ are the same. Each $`\theta`$ lies in at most $`C`$ of the sets $`Ch_{m,I}`$. Let $`𝒯\subset𝒮`$ be the set of the end points $`r_\pm`$ of all blocks; $`\#𝒯\le C\alpha^{\varepsilon_I}`$, $`s,r_{max}\in𝒯`$. If $`r<\bar r`$ are consecutive elements of $`𝒯`$, then either $`\bar r=2r`$, or $`r=r_-`$, $`\bar r=r_+`$ for one block (a *genuine* block).

### 4.3 The sets $`𝒰`$, $`𝒰_2`$, $`𝒰'`$

Let $`J_0=2J+2P_0+2`$. For $`m\le\bar n`$ let $`𝔉_m`$ be the family of the partial sums of $`F_m`$ over the sets
```math
\{\theta\in\Theta_{F_m}\setminus(Ch_{m,I_1}\cup\dots\cup Ch_{m,I_k}):\ \nu_{m,D}(\theta,r_i)=\nu_{i,D}\ (i\le J_0,\ D\in𝔇_m^+)\},\qquad0\le k\le J_0,\ r_i\in𝒯 .\qquad(4.3)
```
There are at most $`C\alpha^{2J_0\varepsilon_I}`$ of them. Let $`𝒩_1`$ be the set of the $`x`$ for which $`|F_{m,\Theta'}(x)|\ge8^{-J_0-1}\alpha^{1-c_A}`$ for some $`m`$ and some intersection $`\Theta'=Ch_{m,I_1}\cap\dots\cap Ch_{m,I_k}`$, $`1\le k\le J_0`$ ($`F_{m,\Theta'}`$ is the partial sum), and let $`𝒩_2`$ be the set of the $`x`$ with $`ℳ|U(G)|^2(x)\ge\alpha^{2+c_8}`$ for some $`G\in\bigcup𝔉_m\cup\{F_1,..,F_{\bar n}\}`$. By (H), as $`m(F_{m,\Theta'})\le\alpha^{-\varepsilon_I}`$, as each $`\theta`$ belongs to at most $`C`$ sets $`Ch_{m,I}`$ (so that the sum of the energies of all these intersections is $`\le CE`$), and since the maximal function is bounded in $`L^{q'}`$,
```math
|𝒩_1|\le C\alpha^{-2q'(1-c_A)-(q'-1)\varepsilon_I}E,\qquad|𝒩_2|\le C\alpha^{2J_0\varepsilon_I-q'(2+c_8)}E.
```
As $`q'\ge q_0-\eta^4`$, both are $`\le\alpha^{-2q_0-2c_A}E`$ for small $`\eta`$ and $`\alpha\ge\alpha_0`$.

Let $`𝒰_0`$ be a bounded part of the set in Theorem 4.1 with $`|𝒰_0|\ge\frac12\alpha^{-2q_0-c_A}E`$ and let
```math
𝒰=\bigcup_{x\in𝒰_0\setminus𝒩_2}\{x':|x'-x|<\alpha^{-c_8}\}.
```
The components of $`F_m`$ have their spectra in balls of radius $`\kappa\le1`$; so $`|F_m(x')-F_m(x)|\le C|x'-x|\,(ℳ|F_m|^2(x))^{1/2}`$ up to a unimodular factor of each component, for $`|x'-x|\le1`$. Hence $`|F_m|\ge\frac12\alpha^{1-c_A}`$ on $`𝒰`$ for all $`m`$ (note $`1+\frac{c_8}2-c_8<1-c_A`$). $`𝒰`$ is bounded, and $`|𝒰|\ge\frac14\alpha^{-2q_0-c_A}E`$.

*Exponents.* For $`r\in𝒮`$ and $`x\in𝒰`$ let $`B(x,\frac1r)`$ be the ball and
```math
𝖼(r,x)=\min\big(10,\,-\log_\alpha\big(|𝒰\cap B(x,\tfrac1r)|/|B(x,\tfrac1r)|\big)\big)\in[0,10].
```
By the construction of $`𝒰`$, $`𝖼(r_{max},x)=O(\eta)`$. Moreover $`𝖼(r/2,x)\le𝖼(r,x)+C/\log\alpha`$.

*Choice of the scales.* Consider the thresholds
```math
\frac kJc_3\ \ (k=1,\dots,J),\qquad\frac k{P_0}q_0\ \ (k=1,\dots,P_0).\qquad(4.4)
```
For a threshold $`𝗍`$ and $`x\in𝒰`$ let $`r_{𝗍}(x)`$ be the largest $`r\in𝒯`$ with $`𝖼(r,x)\ge𝗍`$, or $`r_{𝗍}(x)=s`$ if there is no such $`r`$, and let $`\bar r_{𝗍}(x)`$ be the next larger element of $`𝒯`$; it exists because $`𝖼(r_{max},x)<𝗍`$. So $`𝖼(r,x)<𝗍`$ for all $`r\in𝒯`$, $`r\ge\bar r_{𝗍}(x)`$. Together with $`r_{max}`$ and $`s`$ these are $`J_0`$ scales (not necessarily different). We call them the *chosen* scales of $`x`$.

*Choice of the partial sums.* Let $`x\in𝒰\setminus(𝒩_1\cup𝒩_2)`$ and let $`I_1,..,I_k`$ be the genuine blocks among the intervals $`[r_{𝗍}(x),\bar r_{𝗍}(x)]`$. By inclusion-exclusion the partial sum of $`F_m`$ over $`\theta\notin\bigcup Ch_{m,I_i}`$ is at $`x`$ at least $`\frac12\alpha^{1-c_A}-2^{J_0}8^{-J_0-1}\alpha^{1-c_A}\ge\frac14\alpha^{1-c_A}`$ in absolute value. It is the sum of at most $`C`$ functions of $`𝔉_m`$ (fix also the classes at the chosen scales of $`x`$). So there is $`G_m\in𝔉_m`$ with $`|G_m(x)|\ge c\,\alpha^{1-c_A}`$. For the chosen scales $`r`$ put
```math
𝗑_m(r,x)=\min\big(10n^2,\,2-\log_\alpha(w_r*|U(G_m)|^2(x))\big).
```
As $`x\notin𝒩_2`$, $`𝗑_m(r,x)\ge-O(\eta)`$.

*Pigeonholing.* The number of possible chosen scales, blocks and partial sums $`G_1,\dots,G_{\bar n}`$ is at most $`C\alpha^{2nJ_0\varepsilon_I}`$, and the exponents $`𝖼(r,x),𝗑_m(r,x)`$ at the chosen scales can be divided into $`C(\log\alpha)^{(n+1)J_0}`$ classes, in each of which they vary by at most $`1/\log\alpha`$. So there is a set $`𝒰_2\subset𝒰\setminus(𝒩_1\cup𝒩_2)`$ with $`|𝒰_2|\ge\alpha^{-3nJ_0\varepsilon_I}|𝒰|`$, on which the chosen scales and $`G_1,\dots,G_{\bar n}`$ are constant and these exponents are constant up to $`1/\log\alpha`$. We denote the constants by $`𝖼(r)`$, $`𝗑_m(r)`$; we take $`𝖼(r)`$ as the upper end of its class, so that $`𝖼(r,x)\le𝖼(r)\le𝖼(r,x)+\frac1{\log\alpha}`$ for $`x\in𝒰_2`$. For a chosen scale $`r`$ let $`Z_r`$ be the set of the $`x\in𝒰_2`$ with $`|𝒰_2\cap B(x,\frac1r)|<\alpha^{-7nJ_0\varepsilon_I}|𝒰\cap B(x,\frac1r)|`$. Covering $`Z_r`$ by balls $`B(z,\frac1r)`$, $`z\in Z_r`$, of bounded overlap we see $`|Z_r|\le C\alpha^{-7nJ_0\varepsilon_I}|𝒰|\le C\alpha^{-4nJ_0\varepsilon_I}|𝒰_2|`$. Let $`𝒰'=𝒰_2\setminus\bigcup_rZ_r`$. So we have:

(4.5a) $`|𝒰|\le\alpha^{\eta/2}|𝒰'|`$ and $`E\le\alpha^{2q_0+O(\eta^2)}|𝒰'|`$;

(4.5b) $`|G_m|\ge c\,\alpha^{1-c_A}`$ and $`ℳ|U(G_m)|^2\le\alpha^{2+c_8}`$ on $`𝒰_2`$;

(4.5c) for $`x\in𝒰'`$ and each chosen scale $`r`$: $`|𝒰\cap B(x,\frac1r)|\le C\alpha^{-𝖼(r)}|B(x,\frac1r)|`$, and if $`𝖼(r)\le9`$ then $`|𝒰_2\cap B(x,\frac1r)|\ge\alpha^{-𝖼(r)-O(\eta^2)}|B(x,\frac1r)|`$;

(4.5d) for $`x\in𝒰_2`$ and each chosen scale: $`w_r*|U(G_m)|^2(x)\le C\alpha^{2-𝗑_m(r)}`$, with $`\ge c\,\alpha^{2-𝗑_m(r)}`$ if $`𝗑_m(r)\le9n^2`$.

From now on the chosen scales, $`G_1,\dots,G_{\bar n}`$ and the exponents are fixed. For a chosen scale $`r`$ and $`D\in𝔇_m^+`$ let $`𝖬_{m,D}(r)=\eta(\nu-1)`$, where $`\nu`$ is the common class $`\nu_{m,D}(\theta,r)`$ of the caps of $`G_m`$. For $`D=l`$ we write $`𝖬_{ml}`$. By (4.1) and the removal of the sets $`Ch`$:
```math
𝖬_{m,D}(r)\le𝖬_{m,D}(r')\ \text{ for chosen scales }r\ge r';\qquad𝖬_{m,D}(\bar r_{𝗍})=𝖬_{m,D}(r_{𝗍})\ \text{ if }[r_{𝗍},\bar r_{𝗍}]\text{ is a genuine block}.\qquad(4.6)
```

### 4.4 Inequalities at one scale

Lemma 4.3(a) and Lemma 4.5(a) hold for both ranks. The rest of 4.4 is needed only for $`\bar n=n`$, and we assume $`\bar n=n`$ there. For a chosen scale $`r`$ we write $`𝖷=\sum_m𝗑_m`$, $`𝖷_l=𝖷-𝗑_l`$, $`𝖽=(n-1)𝖼-𝖷`$ and
```math
𝖦_l=𝖷_l-(n-2)𝖼 .
```
Then
```math
𝖦_l=𝖼-𝖽-𝗑_l,\qquad\sum_{l=1}^n𝖦_l=𝖼-(n-1)𝖽,\qquad\sum_{l\ne m}𝖦_l=𝗑_m-(n-2)𝖽.\qquad(4.7)
```

**Lemma 4.2** (linear algebra, $`\bar n=n`$). Let $`m\ne l`$ and $`𝗉=\frac{1-\eta}{n-2}`$. For the $`n-1`$ indices $`j\ne l`$ let $`N_j=𝐑e_j`$ if $`j\ne m`$ and $`N_m=\mathrm{span}(e_m,Be_l)`$. There are $`a_0,c_0',C_0'>0`$, depending on $`n,b,\eta`$ only, and a symmetric matrix $`A`$ with $`a_0\le A\le1`$ such that (ii) of [N, Lemma 3.3] holds for these $`n-1`$ subspaces, the weights $`𝗉_j=𝗉`$ and the constants $`c_0',C_0'`$. The angle between $`e_m`$ and $`Be_l`$ is $`\ge c_0'`$.

*Proof.* By [N, Lemma 2.5(c)] $`e_l\cdot Be_l\ge b/4`$ for all systems of rank $`n`$ with the constant $`b`$. So $`Be_l\notin𝐑e_m`$. The set of the pairs $`(𝐯,B)`$ is compact; by [N, Lemma 3.6] it is enough to verify [N, (3.3)] for $`E_j=N_j^\perp`$, that is, to show for each subspace $`Z\ne0`$, $`d=\dim Z`$,
```math
\sum_{j\ne l,m}\dim(Z\cap e_j^\perp)+\dim(Z\cap E_m)\le(n-2)d.
```
Let $`a'`$ be the number of the $`j\ne l`$ with $`Z\not\subset e_j^\perp`$. The left side is $`(n-1)d-a'-g`$ with $`g=\dim(Z\cap e_m^\perp)-\dim(Z\cap E_m)\ge0`$. So the claim is $`d\le a'+g`$. $`Z`$ is contained in the span of $`e_l`$ and of the $`a'`$ vectors $`e_j`$; so $`d\le a'+1`$, and if $`d=a'+1`$, then $`Z`$ is equal to this span and contains $`e_l`$. But $`e_l\in e_m^\perp`$, and $`e_l\notin E_m`$ because $`e_l\cdot Be_l>0`$. So $`g\ge1`$ in this case. $`\square`$

**Lemma 4.3.** Let $`r`$ be a chosen scale.

(a) $`𝖼(r)\le q'𝗑_m(r)+O(\eta)`$ for all $`m\le\bar n`$ (for $`\bar n\in\{n-1,n\}`$).

Let now $`\bar n=n`$. (b) If $`𝖼(r)\le9`$, then $`𝖽(r)\ge-O(\eta)`$.

(c) If $`𝖼(r)\le9`$, then $`𝖬_{ml}(r)\ge𝖦_l(r)-O(\eta)`$ for all $`m\ne l`$.

(d) If $`C_m=1`$, then $`𝗑_m(r)\le\sum_{l\ne m}𝖬_{ml}(r)+O(\eta)`$.

*Proof.* Let $`T=r^{-2}`$, $`u_m=|U(G_m)|^2`$.

(a) As $`𝖼\le10`$, we may assume $`𝗑_m\le9n^2`$. Let $`\{x_i\}`$ be a maximal $`\frac1r`$-separated subset of $`𝒰'`$. By (4.5c), $`|𝒰'|\le C\alpha^{-𝖼}\sum_i|B(x_i,\frac1{2r})|`$, and on these disjoint balls $`w_r*u_m\ge cw_r*u_m(x_i)\ge c\alpha^{2-𝗑_m}`$. So by (H) and (4.5a)
```math
\alpha^{𝖼+q'(2-𝗑_m)}|𝒰'|\le C\int(w_r*u_m)^{q'}\le C\int u_m^{q'}\le CE\le\alpha^{2q_0+O(\eta)}|𝒰'| .
```

(b) Apply [N, Lemma 3.3] with $`A=1`$, $`\tau=T`$, $`𝗉_m=w_*=\frac{1-\eta}{n-1}`$, $`N_m=𝐑e_m`$ to $`v_m(\sigma)=P_\sigma u_m`$, $`m=1,..,n`$, as in [N, Lemma 7.3]. At a point $`x\in𝒰'`$ we get with (4.5b)-(4.5d) $`\alpha^{-𝖼-O(\eta)+2nw_*}\le C\prod_m\alpha^{w_*(2-𝗑_m)}`$. So $`𝖼\ge w_*𝖷-O(\eta)`$; as $`|𝖷|\le10n^3`$, this is (b). In particular $`𝖷\le9n`$.

(c) If the common class of the caps of $`G_m`$ for $`D=l`$ is $`N_0+1`$, then $`𝖬_{ml}\ge10n^2`$, and (c) follows from (b). Otherwise by (4.2b) the labels of $`G_m`$ lie in the union of $`N_{𝗌}\le\alpha^{𝖬_{ml}+\eta}`$ slabs $`𝗌=\{|D'\cdot g-a|\le r\}`$, $`|D'-e_l|\le\kappa_2`$. As in the proof of [N, Lemma 7.6], assign to each window $`h`$ of $`G_m`$ at the scale $`R=r`$ one of these slabs which contains a label in $`\Theta_h`$, let $`U_{𝗌}`$ be the sum of the $`U_h`$ over the windows to which $`𝗌`$ is assigned, and let $`\hat U_{𝗌}`$ have the components $`\ell(g(D))^jU_{𝗌}`$, $`j\ge0`$, $`\ell(g)=(D'\cdot g-a)/(C_2r)`$. It is shown there that $`v=\sum_{𝗌}|\hat U_{𝗌}|^2`$ satisfies
```math
W_r*v\le CW_r*u_m,\qquad\partial_mv=\mu\sum_\ell\partial_\ell H_\ell+s^2J,\qquad Be_l\cdot\nabla v=b^{-1}\kappa_2\sum_\ell\partial_\ell H'_\ell+rJ'
```
with $`|H_\ell|,|H'_\ell|,|J|,|J'|\le Cv`$. On $`𝒰_2`$, $`v\ge\sum_{𝗌}|U_{𝗌}|^2\ge N_{𝗌}^{-1}u_m\ge\alpha^{2-𝖬_{ml}-O(\eta)}`$. Now apply [N, Lemma 3.3] with $`\tau=T`$, the matrix $`A`$ and the subspaces of Lemma 4.2 and $`𝒜=\nabla\cdot A\nabla`$ to the functions $`e^{\sigma𝒜}u_j`$, $`j\ne l,m`$, and $`e^{\sigma𝒜}v`$. Its hypothesis (i) holds, and the lemma can be applied, if $`\mu`$ and $`b^{-1}\kappa_2`$ are at most $`\mu_*`$, a number depending on $`n,b,\eta,H`$. At $`x\in𝒰'`$ we get
```math
\alpha^{-𝖼-O(\eta)}\,\alpha^{𝗉(2(n-1)-𝖬_{ml})}\le C\prod_{j\ne l}\alpha^{𝗉(2-𝗑_j)},
```
i.e. $`𝖼\ge𝗉(𝖷_l-𝖬_{ml})-O(\eta)`$, which is (c).

(d) This is [N, Lemma 7.4]: if one of the classes is $`N_0+1`$, the right side is $`\ge10n^2`$. Otherwise by (4.2b) the labels of $`G_m`$ lie in $`\alpha^{\sum_l𝖬_{ml}+O(\eta)}`$ sets, each contained in the intersection of $`n-1`$ slabs $`\{|D'_l\cdot g-a_l|\le r\}`$, $`|D'_l-e_l|\le\kappa_2`$, $`l\ne m`$. The difference $`x`$ of two labels in such a set is orthogonal to $`𝐯`$, so by [N, Lemma 2.5(a)] with $`C_m=1`$, $`|x|\le2\sum_{l\ne m}|x_l|\le C(r+\kappa_2|x|)`$, and $`|x|\le Cr`$ if $`\kappa_1`$ is small. So $`G_m`$ has at most $`\alpha^{\sum_l𝖬_{ml}+O(\eta)}`$ windows $`h`$ at the scale $`r`$, and as in [N, Lemma 7.4] $`u_m(x)\le\alpha^{\sum_l𝖬_{ml}+O(\eta)}\,W_r*u_m(x)`$. Take $`x\in𝒰_2`$. $`\square`$

**Definition.** A chosen scale $`r`$ with $`𝖼(r)\le9`$ is *closing for* $`l`$ if
```math
\sum_{m\ne l}𝖬_{ml}(r)\ge(n-1)𝖦_l(r)+\delta_1c_3 .\qquad(4.8)
```

**Lemma 4.4** (rigidity, $`\bar n=n`$). Let $`r`$ be a chosen scale with $`𝖼(r)\le9`$ which is not closing for any $`l`$. Then
```math
|𝖬_{ml}-𝖦_l|\le\delta_1c_3+O(\eta)\ (m\ne l),\qquad|𝖽|\le2\delta_1c_3+O(\eta),\qquad\Big|\sum_l𝖦_l-𝖼\Big|\le2n\delta_1c_3+O(\eta).
```

*Proof.* $`\sum_{m\ne l}(𝖬_{ml}-𝖦_l)<\delta_1c_3`$, and each term is $`\ge-O(\eta)`$ by Lemma 4.3(c). This gives the first inequality. Take $`m`$ with $`C_m=1`$. By Lemma 4.3(d) and (4.7), $`𝗑_m\le\sum_{l\ne m}𝖦_l+(n-1)\delta_1c_3+O(\eta)=𝗑_m-(n-2)𝖽+(n-1)\delta_1c_3+O(\eta)`$, so $`𝖽\le2\delta_1c_3+O(\eta)`$. With Lemma 4.3(b) and (4.7) we get the rest. $`\square`$

**Lemma 4.5** (thresholds). (a) Let $`\bar n\in\{n-1,n\}`$. Then $`𝖼(s)\ge2-O(\eta)`$. So $`𝖼(r_{𝗍})\ge𝗍>𝖼(\bar r_{𝗍})-\frac1{\log\alpha}`$ for all thresholds $`𝗍`$. If $`[r_{𝗍},\bar r_{𝗍}]`$ is not a genuine block, then $`𝖼(r_{𝗍})\le𝖼(\bar r_{𝗍})+O(\eta)`$.

(b) Let $`\bar n=n`$. If $`[r_{𝗍},\bar r_{𝗍}]`$ is a genuine block, then $`𝖼(r_{𝗍})\le q'\sum_{l\ne m}𝖬_{ml}(\bar r_{𝗍})+O(\eta)`$ for every $`m`$ with $`C_m=1`$.

*Proof.* (a) Let $`𝖼(s)\le9`$, $`x\in𝒰'`$, $`u_1=|U(G_1)|^2`$. By [N, (3.1)] and [N, Lemma 3.5(b)] $`w_s*u_1\le C`$, and by (4.5b), (4.5c)
```math
\alpha^{-𝖼(s)-O(\eta)}\,\alpha^{2-2c_A}\le\frac C{|B(x,\frac1s)|}\int_{B(x,1/s)}u_1\le C\,w_s*u_1(x)\le C .
```
So $`𝖼(s)\ge2-O(\eta)`$, and all thresholds are $`\le q_0\le\frac32`$. Therefore the case in the definition of $`r_{𝗍}(x)`$ in which there is no $`r\in𝒯`$ with $`𝖼(r,x)\ge𝗍`$ does not occur for $`x\in𝒰'`$. If $`[r_{𝗍},\bar r_{𝗍}]`$ is not a genuine block, then $`\bar r_{𝗍}=2r_{𝗍}`$; use $`𝖼(r/2,x)\le𝖼(r,x)+C/\log\alpha`$. (b) Combine Lemma 4.3(a), (d) and (4.6). $`\square`$

## 5. A wave that is almost extremal at all scales

In this section $`\bar n\in\{n-1,n\}`$, and we are in the situation of Section 4: the inequality of Theorem 4.1 fails for the system $`F_1,\dots,F_{\bar n}`$ and a number $`\alpha\ge\alpha_0`$. By Lemma 4.3(a) $`𝖼(r)\le q'𝗑_m(r)+O(\eta)`$ for each wave $`m`$ and each chosen scale. We show that for a wave of index $`i`$ with $`C_i=1`$ this cannot be almost an equality at all scales.

**Proposition 5.1.** Let $`C_6\ge1`$ be a constant depending on $`n`$ only. If $`c_3`$ is small enough, depending on $`n,b`$, and then $`\eta`$ is small enough, the following is impossible: there are an index $`i\le\bar n`$ with $`C_i=1`$ and a chosen scale $`r_*\ge r_{𝗍}`$, $`𝗍=q_0/P_0`$, such that $`𝖼(r_*)\le4c_3`$ and
```math
q'𝗑_i(r)\le𝖼(r)+C_6c_3\quad\text{for all chosen scales }r\le r_*\text{ with }𝖼(r)\le q_0+\tfrac1{10}.\qquad(5.1)
```

For the rank $`n`$ the assumption (5.1) is proved in Section 6, for the rank $`n-1`$ in Section 7. The proof of Proposition 5.1 uses only the wave $`i`$. Assume that $`i`$ and $`r_*`$ are as in the proposition. $`C_7,C_7'`$ denote constants depending on $`n,b`$ only. For $`D\in𝔇_i`$ we write $`𝖬_D(r)=𝖬_{i,D}(r)`$.

### 5.1 Intervals without crossing

*Windows.* Let $`\chi`$ be as in [N, 5.2], $`s\le r\le1`$. Let $`f`$ be a function whose component $`f^\omega`$ has its spectrum in $`\{|w^\omega|\le Cr^2,\ |g^\omega|\le1\}`$ (with the functions $`g^\omega,w^\omega`$ of a wave of index $`i`$), and let $`f_h=\chi(\frac{g(D)-h}r)f`$, $`h\in r𝐙^n`$. As $`C_i=1`$, by [N, Lemma 2.5(b)] the spectrum of $`f_h^\omega`$ is contained in a ball of radius $`Cr`$. So for given $`\omega`$ and $`h`$ at most $`C`$ of the functions $`\chi(\frac{D-𝖺}r)f_h^\omega`$, $`𝖺\in r𝐙^n`$, are not 0, and for given $`\omega,𝖺`$ at most $`C`$ windows $`h`$ matter. By [N, Lemma 2.2(c)]
```math
\sum_{h\in r𝐙^n}|f_h|^2\le CW_r*|f|^2 .\qquad(5.2)
```
In particular this holds for $`f=G_i`$ and $`f=U(G_i)`$, because $`|w^\omega|\le\varepsilon s^2\le r^2`$ and $`|g^\omega|\le\kappa`$ on their spectra; for $`G^\flat`$ in Section 6 one has $`|g^\omega|\le2\kappa`$ [editor, A 4; new is the condition $`|g^\omega|\le1`$, which Lemma 2.5(b) of [N] needs].

*Levels.* Let $`A_6=A_6(n,b)\ge2`$ be a large number and
```math
K_\nu=A_6^{\nu+1}c_3\qquad(0\le\nu\le d_0+1).
```
We take $`c_3`$ so small that $`K_{d_0+1}\le\frac1{100d_0}`$.

**Lemma 5.2.** Let $`r_b\le r_a\le r_*`$ be chosen scales, $`𝖼(r_a)\le q_0+\frac1{10}`$, and suppose that there are no $`D\in𝔇_i`$ and $`\nu\in\{0,..,d_0+1\}`$ with $`𝖬_D(r_a)<K_\nu\le𝖬_D(r_b)`$. Then $`𝖼(r_b)\le𝖼(r_a)+C_7c_3`$.

*Proof.* Let $`T_a=r_a^{-2}`$, $`T_b=r_b^{-2}`$. If $`T_b<\alpha^{2\eta}T_a`$, then $`w_{r_b}\ge c(r_b/r_a)^nw_{r_a}`$ gives $`𝗑_i(r_b)\le𝗑_i(r_a)+O(\eta)`$, and the claim follows from Lemma 4.3(a) and (5.1). So let $`T_b\ge\alpha^{2\eta}T_a`$.

*Open and closed directions.* As $`\#𝔇_i\le d_0`$, one of the $`d_0+1`$ intervals $`[K_\nu,K_{\nu+1})`$, $`0\le\nu\le d_0`$, contains none of the numbers $`𝖬_D(r_a)`$. Let $`K=K_\nu`$, $`K^+=K_{\nu+1}=A_6K`$. We call $`D\in𝔇_i`$ open if $`𝖬_D(r_a)<K`$, and closed if $`𝖬_D(r_a)\ge K^+`$. By hypothesis $`𝖬_D(r_b)<K`$ for the open $`D`$. So by (4.2b) for each open $`D`$ all labels of $`G_i`$ lie in the union of at most $`\alpha^{K+\eta}`$ slabs of width $`\le r_b`$ belonging to $`D`$.

*Cells.* Let $`h`$ run over the points of $`r_b𝐙^n`$ with $`\chi(\frac{g(D)-h}{r_b})G_i\ne0`$. For each such $`h`$ choose a label $`g_{\theta(h)}`$ of $`G_i`$ with $`|g_{\theta(h)}-h|_\infty\le2r_b`$, and for each open $`D`$ one of the slabs above containing it. The set of the $`h`$ with a given choice of the slabs is called a cell $`𝔷`$; there are $`N_{𝔷}\le\alpha^{d_0(K+\eta)}`$ cells. Let $`𝖺_{𝔷}(g)=\sum_{h\in𝔷}\chi(\frac{g-h}{r_b})`$ and
```math
\tilde G=\big(𝖺_{𝔷}(g(D))G_i\big)_{𝔷},\qquad\tilde u=|U(\tilde G)|^2=\sum_{𝔷}|𝖺_{𝔷}(g(D))U(G_i)|^2 .
```
For each cap $`\theta`$ only $`C`$ points $`h`$ matter. So $`\tilde G`$ is a wave of index $`i`$ with values in $`\ell^2(𝔷)\otimes L^2(\Omega)`$ with the same labels (see [N, 2.2]), with mass $`\le C`$ and energy $`\le CE`$, and the masses of its caps are $`\le C\|f_\theta\|_*^2`$. ("Light" and [N, Proposition 5.1] are stated for mass $`\le1`$; divide $`\tilde G`$ by a constant [editor, A 7].) We have with $`u_i=|U(G_i)|^2`$
```math
u_i\le N_{𝔷}\tilde u,\qquad w_{r_b}*\tilde u\le C\,w_{r_b}*u_i .\qquad(5.3)
```
The first inequality is Cauchy-Schwarz, as $`\sum_{𝔷}𝖺_{𝔷}(g(D))U(G_i)=U(G_i)`$. For the second one let $`U_h=\chi(\frac{g(D)-h}{r_b})U(G_i)`$ and let $`J_{T_b}\approx w_{r_b}`$ be as in [N, 3.1] (with the exponent $`H_a`$), with a Fourier transform supported in $`\{|\zeta|\le Cr_b\}`$. For fixed $`\omega`$ the spectra of $`U_h^\omega,U_{h'}^\omega`$ have a distance $`\geq C'r_b`$ if $`|h-h'|\ge C''r_b`$. So $`J_{T_b}*|\sum_{h\in𝔷}U_h|^2\le C\sum_{h\in𝔷}J_{T_b}*|U_h|^2`$; sum over $`𝔷`$ and use (5.2).

*The flow.* We apply Proposition 3.3 in Case 2 with $`𝖭=\{i\}`$, $`q=q'`$, with the function $`\tilde u`$ in the place of $`u_i`$, the sets $`𝒰''=\{x\in𝒰':ℳ\tilde u(x)\le\alpha^3\}\subset𝒰`$ and
```math
𝖼^a=𝖼(r_a),\qquad x^a=𝗑_i(r_a)+d_0K+C\eta,\qquad x^b=\min(𝗑_i(r_b),10).
```
By (H) $`\int\tilde u^{q'}\le CE`$, so $`|𝒰'\setminus𝒰''|\le C\alpha^{-3q'}E\le\frac12|𝒰'|`$ by (4.5a), since $`3q'>2q_0`$. (3.2) holds for $`\tilde u`$ by [N, Lemma 3.4], and (3.7)-(3.9) follow from (4.5a)-(4.5d), (5.3) and (5.1).

*Condition (3.10).* Here $`V=e_i^\perp`$. Let $`D^\iota\in V`$ be the unit vector in (3.12), with $`\varrho_0=\kappa_1`$, and let $`D_\iota\in𝔇_i`$ with $`|D^\iota-D_\iota|\le\frac12\kappa_1`$. As $`C_i=1`$, $`D^\iota\cdot𝐯=D^\iota\cdot(𝐯-e_i)`$ and $`|𝐯-e_i|^2=|𝐯|^2-1\le(1-\frac1n)|𝐯|^2`$; so the component of $`D^\iota`$ orthogonal to $`𝐯`$ has length $`\ge n^{-1/2}`$ and $`D^\iota\cdot BD^\iota\ge b/n`$. If $`\kappa_1`$ is small, depending on $`n,b`$, we get
```math
D'\cdot BD\ge\frac b{2n}|D_V|\ \text{ for }D\in𝒟_\iota,\ |D'-D_\iota|\le2\kappa_1,\qquad\text{and (5.1) of [N] for }𝒟_\iota .\qquad(5.4)
```
*Let $`D_\iota`$ be open.* On the spectrum of $`𝖺_{𝔷}(g(D))U(G_i)`$ we have $`|D'\cdot g-a|\le Cr_b`$ with some $`a`$ and some $`D'`$, $`|D'-D_\iota|\le\kappa_1`$, which depend on $`𝔷`$ only. If $`R𝒟_\iota`$ contained a frequency $`z-z'`$ of $`|𝖺_{𝔷}(g(D))U(G_i)|^2`$, then $`Cr_b\ge|D'\cdot(g-g')|=|D'\cdot B(z-z')|\ge cR`$ by (5.4). For $`R\ge t_b^{-1/2}=c_\zeta^{-1/2}r_b`$ this is impossible if $`c_\zeta`$ is small. So $`(M_\iota)_R*\tilde u=0`$ for these $`R`$.

*Let $`D_\iota`$ be closed.* For $`D\in𝒟_\iota`$ a slab $`\{|D\cdot g-a|\le r_a\}`$ is covered by $`C`$ slabs of width $`r_a`$ belonging to $`D_\iota`$. So by (4.2a) $`\tilde G`$ is $`(𝒟_\iota,\beta)`$-light at the scale $`r_a`$ with $`\beta=C\alpha^{-K^+}`$, and by [N, Proposition 5.1] (with $`q'`$ in the place of $`q`$) the sum over $`R`$ in Lemma 3.4 (with $`\gamma_i=q'`$) is $`\le\alpha^{-(q'-1)K^++O(\eta)}E`$.

As $`G(z)\le z(z/\Theta_0)^{-\kappa_0}`$ and $`\kappa_0=1-\frac{q'}2`$, we have $`G(f^2)f^{-q'}\le\Theta_0^{(2-q')/2}`$ for all $`f>0`$. So $`\Pi_i\le C\alpha^{(2-q')(x^b-x^a)-q'(2-x^b)}`$, and $`E\le\alpha^{2q_0+O(\eta)}|𝒰''|`$. Therefore (3.10) holds if
```math
(2-q')(x^b-x^a)-q'(2-x^b)-(q'-1)K^++2q_0\le2(x^b-x^a)+𝖼(r_a)-O(\eta),
```
that is, if $`q'x^a-𝖼(r_a)\le(q'-1)K^+-O(\eta)`$. By (5.1) the left side is at most $`C_6c_3+2d_0K+O(\eta)`$, and $`K\ge A_6c_3`$, $`K^+=A_6K`$, $`q'-1\ge\frac1n`$. So this is true if $`A_6`$ is large, depending on $`n,d_0`$.

*Conclusion.* (3.11) (Case 2) and (5.1) give
```math
(2-q')x^b\le2x^a-𝖼(r_a)+O(\eta)\le\Big(\frac2{q'}-1\Big)𝖼(r_a)+2C_6c_3+2d_0K_{d_0}+O(\eta).
```
As $`2-q'\ge\frac12`$, $`x^b\le\frac{𝖼(r_a)}{q'}+C_7'c_3`$. In particular $`x^b<10`$, so $`x^b=𝗑_i(r_b)`$, and Lemma 4.3(a) gives $`𝖼(r_b)\le q'𝗑_i(r_b)+O(\eta)\le𝖼(r_a)+C_7c_3`$. $`\square`$

Section 5 of `AUDIT-BEYOND-THE-ENERGY-EXPONENT-A.md` proves this lemma a second time, without the heat flow; with this proof Case 2 of Proposition 3.3 is not needed for Theorem 2 [editor].

### 5.2 Counting the crossings

Let $`\rho_k=r_{𝗍}`$, $`\bar\rho_k=\bar r_{𝗍}`$ for $`𝗍=\frac k{P_0}q_0`$, $`1\le k\le P_0`$. We take $`c_3`$ so small that $`4c_3<\frac{q_0}{P_0}`$ and $`5C_7c_3<\frac{q_0}{P_0}`$.

*$`r_*\ge\bar\rho_1`$.* By assumption $`r_*\ge\rho_1`$; and $`r_*\ne\rho_1`$ because $`𝖼(r_*)\le4c_3<\frac{q_0}{P_0}\le𝖼(\rho_1)`$. As $`r_*\in𝒯`$, $`r_*\ge\bar\rho_1`$. So Lemma 5.2 can be applied to all chosen scales $`r_b\le r_a\le\bar\rho_1`$.

*From $`\bar\rho_k`$ to $`\rho_k`$.* By Lemma 4.5 $`𝖼(\bar\rho_k)\le\frac k{P_0}q_0+O(\eta)\le q_0+\frac1{10}`$. If $`[\rho_k,\bar\rho_k]`$ is a genuine block, then $`𝖬_D(\rho_k)=𝖬_D(\bar\rho_k)`$ for all $`D\in𝔇_i`$ by (4.6), and Lemma 5.2 applies. Otherwise $`\bar\rho_k=2\rho_k`$ and $`𝖼(\rho_k)\le𝖼(\bar\rho_k)+O(\eta)`$. So
```math
\tfrac k{P_0}q_0\le𝖼(\rho_k)\le\tfrac k{P_0}q_0+C_7c_3+O(\eta)\qquad(1\le k\le P_0).\qquad(5.5)
```
*From $`\rho_k`$ to $`\bar\rho_{k+1}`$.* Let $`1\le k<P_0`$. By (5.5) $`𝖼(\rho_k)\le q_0`$ and $`\rho_{k+1}<\rho_k`$, so $`\bar\rho_{k+1}\le\rho_k`$. Suppose that there are no $`D\in𝔇_i`$, $`\nu\le d_0+1`$ with
```math
𝖬_D(\rho_k)< K_\nu\le𝖬_D(\bar\rho_{k+1}).\qquad(5.6)
```
Then Lemma 5.2 gives $`𝖼(\bar\rho_{k+1})\le𝖼(\rho_k)+C_7c_3`$. By the preceding step, $`𝖼(\rho_{k+1})\le𝖼(\bar\rho_{k+1})+C_7c_3+O(\eta)\le\frac k{P_0}q_0+4C_7c_3`$, a contradiction to (5.5) for $`k+1`$. So for each $`k<P_0`$ there are $`D,\nu`$ with (5.6). Since $`r\mapsto𝖬_D(r)`$ is monotone (4.6), a pair $`(D,\nu)`$ satisfies (5.6) for at most one $`k`$. Hence $`P_0-1\le d_0(d_0+2)`$. This contradicts $`P_0=2d_0(d_0+2)+2`$ and proves Proposition 5.1. $`\square`$

---

Next part: [`NOTE-BEYOND-THE-ENERGY-EXPONENT-3.md`](NOTE-BEYOND-THE-ENERGY-EXPONENT-3.md) (Sections 6 to 8).
